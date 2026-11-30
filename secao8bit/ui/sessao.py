"""Sessão de simulação compartilhada por todas as abas.

O motor vive em st.session_state: reruns e trocas de aba reutilizam o mesmo
objeto, então nada é reiniciado nem processado duas vezes. O tempo simulado só
avança por ação explícita (avançar um evento) ou pelo relógio da interface
enquanto "rodando", proporcional ao tempo real decorrido.
"""

from __future__ import annotations

import sys
import time
from dataclasses import dataclass, field
from pathlib import Path

from secao8bit.application.auditoria import ErroPersistencia
from secao8bit.application.config import ConfiguracaoSimulacao, config_do_cenario
from secao8bit.application.motor import MotorSimulacao
from secao8bit.infrastructure.repositorio_sqlite import RepositorioAuditoria

RAIZ = Path(__file__).resolve().parents[2]
BANCO = RAIZ / "dados" / "auditoria.sqlite3"
TICK_S = 0.5
# minutos simulados por segundo real (exibidos como múltiplos do tempo real: 0,05 = 3×, 1 = 60×)
VELOCIDADES = [0.05, 0.1, 0.25, 0.5, 1.0, 2.0, 4.0, 8.0, 15.0]
MAX_ATRASO_S = 1.5  # se o navegador ficar parado, não "pula" mais que isso de tempo real


@dataclass
class SessaoSimulacao:
    config: ConfiguracaoSimulacao
    repo: RepositorioAuditoria
    motor: MotorSimulacao
    rodando: bool = False
    velocidade: float = 0.25  # minutos simulados por segundo real (15× o tempo real)
    ultimo_tick: float | None = None
    selecionado: str | None = None
    erro: str | None = None
    comparacao: dict = field(default_factory=dict)
    resultados: dict = field(default_factory=dict)  # resultados de botões, persistem entre ticks

    @classmethod
    def nova(cls, config: ConfiguracaoSimulacao, caminho_banco: Path | str | None = None) -> "SessaoSimulacao":
        repo = RepositorioAuditoria(BANCO if caminho_banco is None else caminho_banco)
        return cls(config=config, repo=repo, motor=MotorSimulacao(config, repo))

    def reiniciar(self, config: ConfiguracaoSimulacao | None = None) -> None:
        self.config = config or self.config
        self.motor = MotorSimulacao(self.config, self.repo)
        self.rodando, self.ultimo_tick, self.selecionado, self.erro = False, None, None, None

    def trocar_politica(self, nome: str, **params) -> bool:
        def acao():
            self.motor.trocar_politica(nome, **params)
            self.config = self.motor.config
            return True
        return self.executar(acao) is True

    def iniciar(self) -> None:
        self.rodando, self.ultimo_tick = True, time.monotonic()

    def pausar(self) -> None:
        self.rodando, self.ultimo_tick = False, None

    def avancar_um(self) -> None:
        self.pausar()
        self.executar(self.motor.passo)

    def avancar_ate_chamada(self, limite: int = 2000) -> bool:
        """Processa eventos até a próxima retirada da fila (SAIDA_FILA). Para o modo apresentação.

        Usa o mesmo `motor.passo` do botão de 1 evento: muda só onde a execução para, não o resultado.
        """
        self.pausar()
        inicio = len(self.motor.log)
        for _ in range(limite):
            if self.motor.concluida:
                return False
            self.executar(self.motor.passo)
            if self.erro:
                return False
            if any(r.tipo == "SAIDA_FILA" for r in self.motor.log[inicio:]):
                return True
        return False

    def carregar_demo(self) -> None:
        """Cenário conhecido da apresentação: demo_7min, seed 2026, regras eleitorais."""
        self.reiniciar(config_do_cenario("demo_7min").com(seed=2026, politica="eleitoral", politica_params={},
                                                          designar_substituto=False, tecnico_de_prontidao=False))

    def tick(self, agora_real: float | None = None) -> int:
        """Avança o tempo simulado proporcionalmente ao tempo real desde o último tick."""
        if not self.rodando:
            return 0
        agora_real = time.monotonic() if agora_real is None else agora_real
        decorrido = min(MAX_ATRASO_S, agora_real - (self.ultimo_tick or agora_real))
        self.ultimo_tick = agora_real
        if decorrido <= 0:
            return 0
        alvo = self.motor.agora + decorrido * self.velocidade
        n = self.executar(lambda: self.motor.avancar_ate(alvo)) or 0
        if self.motor.concluida:
            self.pausar()
        return n

    def executar(self, acao):
        try:
            self.erro = None
            return acao()
        except ErroPersistencia as exc:
            self.pausar()
            self.erro = str(self.motor.ultimo_erro or exc)
            return None


_CAMPOS_PRESERVADOS = ("seed", "politica", "politica_params", "designar_substituto", "tecnico_de_prontidao",
                       "leitura_mais_de_80", "fonte_duracoes")


def _classe_atual(obj) -> bool:
    """O objeto foi criado pela versão da classe que está carregada agora?"""
    tipo = type(obj)
    modulo = sys.modules.get(tipo.__module__)
    return modulo is not None and getattr(modulo, tipo.__qualname__, None) is tipo


def sessao_desatualizada(antiga) -> bool:
    """Hot reload: o Streamlit recarrega os módulos editados, mas a sessão guardada
    continua apontando para as classes do módulo anterior (campos novos não existem,
    isinstance falha). Detecta isso comparando com as classes carregadas agora."""
    try:
        m = antiga.motor
        objetos = (antiga, m, antiga.config, antiga.repo, m.estado, m.estado.secao, m.estado.politica)
        return not all(_classe_atual(o) for o in objetos)
    except AttributeError:
        return True


def _descarregar_pacote() -> None:
    for nome in [n for n in sys.modules if n == "secao8bit" or n.startswith("secao8bit.")]:
        del sys.modules[nome]


def migrar_sessao(antiga) -> tuple[SessaoSimulacao, str]:
    """Recria a sessão com as classes atuais no mesmo cenário, opções e instante simulado.

    A simulação é determinística pela seed, então reexecutar até o mesmo instante
    reproduz o mesmo estado. Ações manuais feitas antes do reload não são reaplicadas.
    """
    try:
        cfg_antiga = antiga.config
        cfg = config_do_cenario(cfg_antiga.cenario)
        mudancas = {c: getattr(cfg_antiga, c) for c in _CAMPOS_PRESERVADOS if hasattr(cfg_antiga, c)}
        if mudancas.get("fonte_duracoes", cfg.fonte_duracoes) != cfg.fonte_duracoes:
            mudancas.update({c: getattr(cfg_antiga, c) for c in vars(cfg) if c.startswith("dur_")})
        cfg = cfg.com(**mudancas)
        agora = float(antiga.motor.agora)
        caminho = getattr(antiga.repo, "caminho", None)
        velocidade = getattr(antiga, "velocidade", 0.25)
    except Exception:  # sessão irreconhecível: começa do zero
        nova = SessaoSimulacao.nova(config_do_cenario("demo_7min"))
        return nova, "O código foi atualizado; a sessão anterior não pôde ser migrada e a demonstração foi recarregada."
    try:
        antiga.repo.fechar()
    except Exception:
        pass
    nova = SessaoSimulacao.nova(cfg, caminho if caminho and caminho != ":memory:" else None)
    nova.velocidade = velocidade
    nova.executar(lambda: nova.motor.avancar_ate(agora))
    return nova, (f"O código foi atualizado; a simulação foi recriada no mesmo cenário e reexecutada até "
                  f"{nova.motor.hora()[:5]} (ações manuais anteriores não são reaplicadas).")


def obter_sessao(st) -> SessaoSimulacao:
    if "sessao" not in st.session_state:
        st.session_state["sessao"] = SessaoSimulacao.nova(config_do_cenario("demo_7min"))
    elif sessao_desatualizada(st.session_state["sessao"]):
        if not st.session_state.pop("_pacote_recarregado", False):
            # Parte do pacote ainda é da versão antiga (o Streamlit só descarrega o arquivo editado):
            # descarrega tudo e roda de novo, para que a migração use só classes novas.
            _descarregar_pacote()
            st.session_state["_pacote_recarregado"] = True
            st.rerun()
        st.session_state["sessao"], aviso = migrar_sessao(st.session_state["sessao"])
        st.toast(aviso)
    st.session_state.pop("_pacote_recarregado", None)
    return st.session_state["sessao"]

