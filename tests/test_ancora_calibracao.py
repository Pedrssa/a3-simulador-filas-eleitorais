"""Pendências do slide 8: âncora externa do último hash e calibração das durações."""

import json
from dataclasses import replace

import pytest

from secao8bit.application.auditoria import calcular_hash, gerar_ancora, verificar_com_ancora
from secao8bit.application.calibracao import (
    MODELO_CSV, ErroCalibracao, ajustar_triangular, calibrar, ler_medicoes, mudancas,
)
from secao8bit.application.carga import GeradorCarga
from secao8bit.application.config import config_do_cenario
from secao8bit.application.motor import MotorSimulacao
from secao8bit.infrastructure.repositorio_sqlite import RepositorioAuditoria

EMITIDA = "2026-11-30T12:00:00+00:00"


@pytest.fixture
def execucao():
    repo = RepositorioAuditoria(":memory:")
    m = MotorSimulacao(config_do_cenario("normal"), repo)
    m.avancar_ate(30)
    return m, repo


def _reescrever_tudo(registros):
    """Atacante com controle total: altera o 1º registro e recalcula a cadeia inteira."""
    novos, anterior = [], "0" * 64
    for i, r in enumerate(registros):
        r = replace(r, justificativa=r.justificativa + " (adulterado)" if i == 0 else r.justificativa,
                    hash_anterior=anterior)
        h = calcular_hash(r.execucao_id, r.seq, r.instante, r.eleitor_id, r.tipo, r.estado_anterior,
                          r.estado_posterior, r.justificativa, r.politica_versao, r.dados_json, r.hash_anterior)
        r = replace(r, hash=h)
        novos.append(r)
        anterior = h
    return novos


def test_ancora_confere_com_o_banco_e_aceita_registros_posteriores(execucao):
    m, repo = execucao
    ancora = gerar_ancora(repo.registros(m.execucao_id), EMITIDA)
    ok, msg = verificar_com_ancora(repo.registros(m.execucao_id), ancora)
    assert ok, msg
    m.avancar_ate(45)
    ok, msg = verificar_com_ancora(repo.registros(m.execucao_id), ancora)
    assert ok and "posteriores" in msg


def test_ancora_detecta_reescrita_completa_que_a_cadeia_sozinha_aceita(execucao):
    m, repo = execucao
    originais = repo.registros(m.execucao_id)
    ancora = json.loads(json.dumps(gerar_ancora(originais, EMITIDA)))  # ida e volta pelo arquivo
    forjados = _reescrever_tudo(originais)
    from secao8bit.application.auditoria import verificar_cadeia
    assert verificar_cadeia(forjados)[0]  # o limite: a cadeia recalculada parece íntegra
    ok, msg = verificar_com_ancora(forjados, ancora)
    assert not ok and "reescrito" in msg


def test_ancora_detecta_historico_encurtado_e_ancora_editada(execucao):
    m, repo = execucao
    registros = repo.registros(m.execucao_id)
    ancora = gerar_ancora(registros, EMITIDA)
    assert not verificar_com_ancora(registros[:-3], ancora)[0]
    editada = dict(ancora, total_registros=ancora["total_registros"] - 3)
    ok, msg = verificar_com_ancora(registros, editada)
    assert not ok and "editado" in msg


def test_calibracao_le_csv_brasileiro_e_ajusta_triangular():
    medicoes = ler_medicoes(MODELO_CSV)
    assert medicoes["identificacao"] == [0.7, 0.9, 1.4, 0.6, 1.1]
    a, c, b = ajustar_triangular(medicoes["identificacao"])
    assert (a, b) == (0.6, 1.4) and a <= c <= b
    assert abs((a + c + b) / 3 - sum(medicoes["identificacao"]) / 5) < 1e-3  # média preservada


def test_calibracao_ignora_etapa_com_poucas_amostras_e_registra_a_fonte():
    cfg = config_do_cenario("normal")
    ajustes = calibrar(cfg, ler_medicoes("etapa,minutos\nvotacao,1\nvotacao,2\n" +
                                         "".join(f"habilitacao,{x}\n" for x in (0.4, 0.5, 0.6, 0.5, 0.7))))
    novos = mudancas(ajustes, "medições de teste.csv")
    assert "dur_votacao" not in novos and novos["dur_habilitacao"][0] == 0.4
    calibrada = cfg.com(**novos)
    assert "habilitacao (n=5)" in calibrada.fonte_duracoes
    assert "fonte_duracoes" in calibrada.como_dict()  # vai para config_json, logo para a auditoria
    d = GeradorCarga(calibrada).duracoes()
    assert 0.4 <= d["habilitacao"] <= 0.7


@pytest.mark.parametrize("texto, trecho", [
    ("", "vazio"),
    ("nome,tempo\nx,1\n", "colunas"),
    ("etapa,minutos\nfila_magica,1\n", "desconhecida"),
    ("etapa;minutos\nvotacao;abc\n", "inválido"),
    ("etapa;minutos\nvotacao;-2\n", "fora do intervalo"),
])
def test_calibracao_recusa_csv_invalido(texto, trecho):
    with pytest.raises(ErroCalibracao, match=trecho):
        ler_medicoes(texto)
