"""Registros de auditoria (modelo) e porta de persistência.

O hash encadeado (SHA-256 do registro + hash anterior) detecta alteração ou
remoção isolada de um registro. Sozinho, não impede que alguém com controle
total do banco reescreva TODO o histórico e recalcule os hashes; por isso
gerar_ancora() exporta o último hash para ser guardado fora do sistema
(publicado ou assinado por terceiro), e verificar_com_ancora() confere o banco
contra ele.
"""

from __future__ import annotations

import hashlib
import json
from dataclasses import asdict, dataclass
from typing import Protocol

HASH_INICIAL = "0" * 64


@dataclass(frozen=True)
class RegistroAuditoria:
    execucao_id: str
    seq: int
    instante: float
    hora_simulada: str
    eleitor_id: str | None
    tipo: str
    estado_anterior: str | None
    estado_posterior: str | None
    justificativa: str
    politica_versao: str
    dados: dict
    hash_anterior: str
    hash: str

    @property
    def evento_id(self) -> str:
        return f"{self.execucao_id}:{self.seq:06d}"

    @property
    def dados_json(self) -> str:
        return json.dumps(self.dados, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def calcular_hash(execucao_id: str, seq: int, instante: float, eleitor_id: str | None, tipo: str,
                  anterior: str | None, posterior: str | None, justificativa: str,
                  politica_versao: str, dados_json: str, hash_anterior: str) -> str:
    canonico = json.dumps(
        [execucao_id, seq, round(instante, 6), eleitor_id, tipo, anterior, posterior,
         justificativa, politica_versao, dados_json, hash_anterior],
        ensure_ascii=False, separators=(",", ":"),
    )
    return hashlib.sha256(canonico.encode("utf-8")).hexdigest()


def verificar_cadeia(registros: list[RegistroAuditoria]) -> tuple[bool, str]:
    anterior = HASH_INICIAL
    for r in sorted(registros, key=lambda r: r.seq):
        if r.hash_anterior != anterior:
            return False, f"seq {r.seq}: hash_anterior não confere"
        esperado = calcular_hash(r.execucao_id, r.seq, r.instante, r.eleitor_id, r.tipo,
                                 r.estado_anterior, r.estado_posterior, r.justificativa,
                                 r.politica_versao, r.dados_json, r.hash_anterior)
        if esperado != r.hash:
            return False, f"seq {r.seq}: conteúdo alterado (hash difere)"
        anterior = r.hash
    return True, f"{len(registros)} registros íntegros"


@dataclass(frozen=True)
class RegistroEleitor:
    execucao_id: str
    eleitor_id: str
    apelido: str
    chegada: float
    classe: str
    fundamento: str
    origem: str
    acompanha: str | None


@dataclass(frozen=True)
class RegistroExecucao:
    execucao_id: str
    criada_em: str
    seed: int
    cenario: str
    politica: str
    politica_versao: str
    config_json: str


class ErroPersistencia(RuntimeError):
    """A auditoria falhou: o passo da simulação deve ser desfeito."""


class PortaAuditoria(Protocol):
    def registrar_execucao(self, execucao: RegistroExecucao) -> None: ...

    def gravar_lote(self, eleitores: list[RegistroEleitor], registros: list[RegistroAuditoria]) -> None: ...


class AuditoriaEmMemoria:
    """Implementação sem banco, usada na comparação de políticas e em testes."""

    def __init__(self) -> None:
        self.execucoes: list[RegistroExecucao] = []
        self.eleitores: list[RegistroEleitor] = []
        self.registros: list[RegistroAuditoria] = []

    def registrar_execucao(self, execucao: RegistroExecucao) -> None:
        self.execucoes.append(execucao)

    def gravar_lote(self, eleitores: list[RegistroEleitor], registros: list[RegistroAuditoria]) -> None:
        self.eleitores.extend(eleitores)
        self.registros.extend(registros)


def como_linha(r: RegistroAuditoria) -> dict:
    d = asdict(r)
    d["evento_id"] = r.evento_id
    d["dados_json"] = r.dados_json
    d.pop("dados")
    return d


# ------------------------------------------------------------------ âncora externa
# Fecha o limite descrito no topo do módulo: o último hash (e a contagem) sai do
# sistema num arquivo pequeno que pode ser publicado, enviado por e-mail ou
# assinado por terceiro. Quem reescrever o banco inteiro e recalcular os hashes
# produz uma cadeia íntegra, mas com um último hash diferente do ancorado.

VERSAO_ANCORA = 1


def gerar_ancora(registros: list[RegistroAuditoria], emitida_em: str) -> dict:
    """Resumo publicável da cadeia: execução, total de registros e último hash."""
    ordenados = sorted(registros, key=lambda r: r.seq)
    ultimo = ordenados[-1] if ordenados else None
    corpo = {
        "versao": VERSAO_ANCORA,
        "execucao_id": ultimo.execucao_id if ultimo else None,
        "total_registros": len(ordenados),
        "ultimo_seq": ultimo.seq if ultimo else None,
        "ultimo_hash": ultimo.hash if ultimo else HASH_INICIAL,
        "emitida_em": emitida_em,
    }
    corpo["impressao"] = _impressao(corpo)
    return corpo


def _impressao(corpo: dict) -> str:
    base = {k: v for k, v in corpo.items() if k != "impressao"}
    return hashlib.sha256(json.dumps(base, sort_keys=True, separators=(",", ":")).encode("utf-8")).hexdigest()


def verificar_com_ancora(registros: list[RegistroAuditoria], ancora: dict) -> tuple[bool, str]:
    """Confere a cadeia e depois confere que ela ainda contém o ponto ancorado.

    Registros acrescentados depois da âncora são aceitos (a cadeia cresce);
    qualquer reescrita até o ponto ancorado muda o hash daquele seq e é detectada.
    """
    try:
        if ancora.get("versao") != VERSAO_ANCORA:
            return False, f"âncora de versão desconhecida: {ancora.get('versao')!r}"
        if ancora.get("impressao") != _impressao(ancora):
            return False, "o arquivo da âncora foi editado (impressão não confere)"
    except AttributeError:
        return False, "âncora inválida: esperado um objeto JSON"
    ok, msg = verificar_cadeia(registros)
    if not ok:
        return False, msg
    total = ancora["total_registros"]
    if total == 0:
        return True, f"{msg}; âncora vazia (nada a comparar)"
    por_seq = {r.seq: r for r in registros}
    if registros and registros[0].execucao_id != ancora["execucao_id"]:
        return False, f"âncora é da execução {ancora['execucao_id']}, registros são de {registros[0].execucao_id}"
    alvo = por_seq.get(ancora["ultimo_seq"])
    if alvo is None or len(registros) < total:
        return False, f"histórico encurtado: a âncora registrou {total} registros, o banco tem {len(registros)}"
    if alvo.hash != ancora["ultimo_hash"]:
        return False, (f"seq {alvo.seq}: hash difere do ancorado — histórico reescrito "
                       "(a cadeia recalculada é coerente, mas não é a mesma)")
    extra = len(registros) - total
    return True, f"{msg}; confere com a âncora de {ancora['emitida_em']}" + (
        f" (+{extra} registros posteriores)" if extra else "")
