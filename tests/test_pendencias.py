"""Pendências do slide 9 fechadas: leitura dos 80 anos, projeção com o futuro e hot reload."""

from dataclasses import dataclass
from datetime import date

import pytest

from secao8bit.application.config import config_do_cenario
from secao8bit.application.motor import MotorSimulacao
from secao8bit.domain.prioridade import ClassePrioridade, LEITURAS_80, PerfilPrioridade, tem_precedencia_80
from secao8bit.infrastructure.repositorio_sqlite import RepositorioAuditoria
from secao8bit.ui import sessao as mod_sessao

ELEICAO = date(2026, 10, 4)
FAZ_80_HOJE = date(1946, 10, 4)
OITENTA_E_MESES = date(1946, 3, 10)


# ------------------------------------------------------------ "mais de 80 anos"
@pytest.mark.parametrize("nascimento, literal, inclusiva, restritiva", [
    (FAZ_80_HOJE, False, True, False),
    (date(1946, 10, 3), True, True, False),  # 80 anos e 1 dia
    (OITENTA_E_MESES, True, True, False),
    (date(1945, 10, 4), True, True, True),  # 81 anos completos hoje
    (date(1946, 10, 5), False, False, False),  # 79 anos
])
def test_tres_leituras_de_mais_de_80(nascimento, literal, inclusiva, restritiva):
    assert tem_precedencia_80(nascimento, ELEICAO, "literal") is literal
    assert tem_precedencia_80(nascimento, ELEICAO, "inclusiva") is inclusiva
    assert tem_precedencia_80(nascimento, ELEICAO, "81_completos") is restritiva


def test_leitura_muda_a_classe_e_aparece_no_fundamento():
    p = PerfilPrioridade(FAZ_80_HOJE)
    assert p.classificar(ELEICAO).classe is ClassePrioridade.PREFERENCIAL  # literal: tem 60+, não "mais de 80"
    inclusiva = p.classificar(ELEICAO, "inclusiva")
    assert inclusiva.classe is ClassePrioridade.MAIS_DE_80 and "leitura inclusiva" in inclusiva.texto
    assert PerfilPrioridade(OITENTA_E_MESES).classificar(ELEICAO, "81_completos").classe is ClassePrioridade.PREFERENCIAL
    with pytest.raises(ValueError):
        tem_precedencia_80(FAZ_80_HOJE, ELEICAO, "qualquer")
    assert set(LEITURAS_80) == {"literal", "inclusiva", "81_completos"}


@pytest.mark.parametrize("leitura, classe_esperada", [
    ("literal", ClassePrioridade.PREFERENCIAL), ("inclusiva", ClassePrioridade.MAIS_DE_80),
])
def test_motor_aplica_a_leitura_escolhida_e_audita(leitura, classe_esperada):
    m = MotorSimulacao(config_do_cenario("normal", leitura_mais_de_80=leitura))
    m.inserir_manual("aniversario_80")
    m.avancar_ate(m.agora + 0.001)
    e = next(x for x in m.secao.eleitores.values() if x.perfil.nascimento == FAZ_80_HOJE)
    assert e.classe is classe_esperada
    assert f'"leitura_mais_de_80": "{leitura}"' in m.repo.execucoes[0].config_json


def test_80_e_meses_gerado_tem_80_anos_completos():
    m = MotorSimulacao(config_do_cenario("normal"))
    antes = set(m.secao.eleitores)
    for _ in range(10):
        m.inserir_manual("80_e_meses")
    m.avancar_ate(m.agora + 0.001)
    novos = [e for k, e in m.secao.eleitores.items() if k not in antes and e.acompanha is None]
    assert len(novos) >= 10
    for e in novos:
        assert tem_precedencia_80(e.perfil.nascimento, ELEICAO, "inclusiva")
        assert not tem_precedencia_80(e.perfil.nascimento, ELEICAO, "81_completos")


# ------------------------------------------------------- projeção com o futuro
@pytest.mark.parametrize("cenario", ["demo_7min", "starvation", "aleatorio"])
@pytest.mark.parametrize("politica", ["eleitoral", "aging", "cotas"])
def test_previsao_com_chegadas_e_exatamente_o_que_acontece(cenario, politica):
    m = MotorSimulacao(config_do_cenario(cenario, politica=politica))
    m.avancar_ate(25)
    estado = (m.agora, m.estado.eventos_processados, len(m.log), len(m.secao.fila))
    previsto = m.prever_com_chegadas()
    assert (m.agora, m.estado.eventos_processados, len(m.log), len(m.secao.fila)) == estado  # nada mudou
    assert set(previsto) == {x.eleitor_id for x in m.secao.fila}
    m.executar_tudo()
    real = {}
    for r in m.log:
        if r.tipo == "SAIDA_FILA" and r.eleitor_id in previsto:
            real.setdefault(r.eleitor_id, r.instante)
    assert {k: v["instante"] for k, v in previsto.items()} == real
    ordem = sorted(previsto, key=lambda k: previsto[k]["ordem"])
    assert [real[k] for k in ordem] == sorted(real.values())


def test_previsao_conta_quem_ainda_vai_chegar_e_passar_a_frente():
    m = MotorSimulacao(config_do_cenario("starvation"))
    m.avancar_ate(30)
    previsto = m.prever_com_chegadas()
    assert any(p["passaram_a_frente"] > 0 for p in previsto.values())  # o fluxo preferencial ultrapassa comuns
    vazio = MotorSimulacao(config_do_cenario("normal"))
    assert vazio.prever_com_chegadas() == {}


def test_previsao_nao_grava_nada_no_banco():
    repo = RepositorioAuditoria(":memory:")
    m = MotorSimulacao(config_do_cenario("demo_7min"), repo)
    m.avancar_ate(20)
    antes = repo.total_eventos(m.execucao_id)
    m.prever_com_chegadas()
    assert repo.total_eventos(m.execucao_id) == antes


# ------------------------------------------------------------------ hot reload
@dataclass
class _SessaoAntiga:
    config: object
    repo: object
    motor: object
    velocidade: float = 1.0


# Depois de um hot reload, a sessão guardada é de uma classe com o MESMO módulo e nome,
# mas que não é mais a que está carregada. É exatamente isso que esta classe imita.
SessaoDeOutraVersao = _SessaoAntiga
SessaoDeOutraVersao.__module__, SessaoDeOutraVersao.__qualname__ = mod_sessao.__name__, "SessaoSimulacao"


def test_sessao_de_classe_antiga_e_detectada_e_migrada(tmp_path):
    cfg = config_do_cenario("demo_7min", seed=11, politica="aging", leitura_mais_de_80="inclusiva")
    repo = RepositorioAuditoria(tmp_path / "a.sqlite3")
    motor = MotorSimulacao(cfg, repo)
    motor.avancar_ate(17)
    antiga = SessaoDeOutraVersao(cfg, repo, motor)
    assert mod_sessao.sessao_desatualizada(antiga)
    nova, aviso = mod_sessao.migrar_sessao(antiga)
    assert not mod_sessao.sessao_desatualizada(nova)
    assert (nova.config.seed, nova.config.politica, nova.config.leitura_mais_de_80) == (11, "aging", "inclusiva")
    assert nova.motor.agora == pytest.approx(17) and nova.velocidade == 1.0
    assert nova.motor.estado.eventos_processados == motor.estado.eventos_processados  # determinismo
    assert "08:17" in aviso


def test_sessao_atual_nao_e_migrada_e_lixo_vira_demo():
    atual = mod_sessao.SessaoSimulacao.nova(config_do_cenario("normal"), ":memory:")
    assert not mod_sessao.sessao_desatualizada(atual)
    assert mod_sessao.sessao_desatualizada(object())
    nova, aviso = mod_sessao.migrar_sessao(object())
    assert nova.config.cenario == "demo_7min" and "não pôde ser migrada" in aviso
