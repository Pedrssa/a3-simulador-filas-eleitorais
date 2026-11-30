"""Calibração das durações de atendimento a partir de tempos observados.

Os cenários usam estimativas (distribuições triangulares escritas à mão). Este
módulo troca essas estimativas por valores ajustados a medições reais, por
exemplo cronometradas numa seção-piloto ou num ensaio de mesa.

Entrada: CSV com as colunas ``etapa`` e ``minutos`` (uma linha por medição).
Aceita vírgula ou ponto e vírgula como separador e vírgula decimal.

Ajuste da triangular (mínimo, moda, máximo) pelo método dos momentos:
mínimo e máximo observados; a média de uma triangular é (a + c + b) / 3, então
a moda estimada é c = 3·média − a − b, limitada ao intervalo [a, b].
"""

from __future__ import annotations

import csv
import io
from dataclasses import dataclass, fields
from statistics import fmean

from secao8bit.application.config import ConfiguracaoSimulacao, Tri

MINIMO_AMOSTRAS = 5

# etapa no CSV -> campo da configuração (todos os campos "dur_*" triangulares)
ETAPAS: dict[str, str] = {
    f.name.removeprefix("dur_"): f.name
    for f in fields(ConfiguracaoSimulacao) if f.name.startswith("dur_")
}

MODELO_CSV = (
    "etapa;minutos\n"
    "identificacao;0,7\nidentificacao;0,9\nidentificacao;1,4\nidentificacao;0,6\nidentificacao;1,1\n"
    "votacao;1,0\nvotacao;1,3\nvotacao;2,1\nvotacao;0,9\nvotacao;1,2\n"
)


class ErroCalibracao(ValueError):
    """CSV de medições inválido."""


@dataclass(frozen=True)
class AjusteEtapa:
    etapa: str
    campo: str
    n: int
    media: float
    estimativa: Tri
    ajustada: Tri | None  # None quando há menos de MINIMO_AMOSTRAS medições

    @property
    def aplicada(self) -> bool:
        return self.ajustada is not None


def ajustar_triangular(amostras: list[float]) -> Tri:
    a, b = min(amostras), max(amostras)
    if a == b:
        return (a, a, a)
    c = min(max(3 * fmean(amostras) - a - b, a), b)
    return (round(a, 3), round(c, 3), round(b, 3))


def ler_medicoes(texto: str) -> dict[str, list[float]]:
    texto = texto.lstrip("﻿").strip()
    if not texto:
        raise ErroCalibracao("arquivo vazio")
    separador = ";" if texto.splitlines()[0].count(";") >= 1 else ","
    leitor = csv.DictReader(io.StringIO(texto), delimiter=separador)
    cabecalho = {c.strip().lower() for c in (leitor.fieldnames or [])}
    if not {"etapa", "minutos"} <= cabecalho:
        raise ErroCalibracao("o CSV precisa das colunas 'etapa' e 'minutos'")
    medicoes: dict[str, list[float]] = {}
    for n, linha in enumerate(leitor, start=2):
        linha = {k.strip().lower(): (v or "").strip() for k, v in linha.items() if k}
        etapa = linha["etapa"].lower()
        if not etapa:
            continue
        if etapa not in ETAPAS:
            raise ErroCalibracao(f"linha {n}: etapa desconhecida '{etapa}' (válidas: {', '.join(sorted(ETAPAS))})")
        try:
            minutos = float(linha["minutos"].replace(",", "."))
        except ValueError:
            raise ErroCalibracao(f"linha {n}: minutos inválido '{linha['minutos']}'") from None
        if not 0 < minutos < 240:
            raise ErroCalibracao(f"linha {n}: {minutos} min fora do intervalo aceito (0 a 240)")
        medicoes.setdefault(etapa, []).append(minutos)
    if not medicoes:
        raise ErroCalibracao("nenhuma medição encontrada")
    return medicoes


def calibrar(config: ConfiguracaoSimulacao, medicoes: dict[str, list[float]]) -> list[AjusteEtapa]:
    ajustes = []
    for etapa, amostras in sorted(medicoes.items()):
        campo = ETAPAS[etapa]
        ajustes.append(AjusteEtapa(
            etapa, campo, len(amostras), round(fmean(amostras), 3), getattr(config, campo),
            ajustar_triangular(amostras) if len(amostras) >= MINIMO_AMOSTRAS else None))
    return ajustes


def mudancas(ajustes: list[AjusteEtapa], fonte: str) -> dict:
    """Campos para ``config.com(**...)``; vazio se nenhuma etapa teve amostras suficientes."""
    novos = {a.campo: a.ajustada for a in ajustes if a.aplicada}
    if novos:
        etapas = ", ".join(f"{a.etapa} (n={a.n})" for a in ajustes if a.aplicada)
        novos["fonte_duracoes"] = f"{fonte}: {etapas}"
    return novos
