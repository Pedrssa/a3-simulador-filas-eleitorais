"""Testes de ponta a ponta no navegador: teclado, leitor de tela e hot reload.

Sobem o app de verdade (`streamlit run app.py`) e o operam com Playwright.
Precisam do pacote `playwright` e de um navegador Chromium/Edge; sem eles, são pulados.

    python -m pip install playwright && python -m playwright install chromium
    python -m pytest tests/e2e -q
"""

from __future__ import annotations

import re
import socket
import subprocess
import sys
import time
from pathlib import Path

import pytest

sync_api = pytest.importorskip("playwright.sync_api")

RAIZ = Path(__file__).resolve().parents[2]
VENV = RAIZ / ".venv" / ("Scripts/python.exe" if sys.platform == "win32" else "bin/python")
PYTHON = str(VENV if VENV.exists() else sys.executable)

FOCO_JS = r"""() => {
  let e = document.activeElement, f = '';
  while (e && e.tagName === 'IFRAME') { f += '[iframe]'; try { e = e.contentDocument.activeElement } catch (x) { break } }
  if (!e) return '';
  const s = getComputedStyle(e);
  const visivel = s.outlineStyle !== 'none' || s.boxShadow !== 'none';
  return f + e.tagName + ' ' + (e.getAttribute('role') || '') + ' :: '
    + (e.getAttribute('aria-label') || e.innerText || e.value || '').trim().split(/\s+/).join(' ').slice(0, 60)
    + (visivel ? '' : ' [SEM FOCO VISÍVEL]');
}"""


def _porta_livre() -> int:
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


@pytest.fixture(scope="module")
def servidor(tmp_path_factory):
    porta = _porta_livre()
    proc = subprocess.Popen([PYTHON, "-m", "streamlit", "run", "app.py", "--server.headless", "true",
                             "--server.port", str(porta), "--server.fileWatcherType", "poll"],
                            cwd=RAIZ, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    url = f"http://localhost:{porta}"
    for _ in range(120):
        try:
            socket.create_connection(("127.0.0.1", porta), timeout=0.5).close()
            break
        except OSError:
            time.sleep(0.25)
    yield url
    proc.kill()


@pytest.fixture
def pagina(servidor):
    with sync_api.sync_playwright() as p:
        try:
            navegador = p.chromium.launch(channel="msedge")
        except Exception:
            navegador = p.chromium.launch()
        pg = navegador.new_page(viewport={"width": 1400, "height": 950})
        pg.goto(servidor)
        pg.wait_for_selector("text=SEÇÃO 8-BIT", timeout=60_000)
        pg.wait_for_timeout(2500)
        yield pg
        navegador.close()


def _foco(pg) -> str:
    return pg.evaluate(FOCO_JS) or ""


def _tab_ate(pg, padrao: str, limite: int = 90) -> str:
    vistos = []
    for _ in range(limite):
        pg.keyboard.press("Tab")
        pg.wait_for_timeout(40)
        f = _foco(pg)
        vistos.append(f)
        assert "[SEM FOCO VISÍVEL]" not in f or f.startswith("BODY"), f"foco invisível em: {f}"
        if re.search(padrao, f):
            return f
    raise AssertionError(f"o Tab não chegou em {padrao!r}; passou por: {vistos}")


def _sem_excecao(pg) -> None:
    assert pg.locator('[data-testid="stException"]').count() == 0, pg.locator('[data-testid="stException"]').first.inner_text()


def test_fluxo_completo_so_por_teclado(pagina):
    pg = pagina
    _tab_ate(pg, r"radio :: 1 · Entenda a fila")
    pg.keyboard.press("ArrowRight")
    assert "2 · Ao vivo" in _foco(pg)
    pg.keyboard.press("Enter")
    pg.wait_for_selector("text=Quem está esperando", timeout=20_000)
    _tab_ate(pg, "Próxima chamada")
    for _ in range(6):  # avança chamada a chamada até a fila crescer (demo_7min)
        pg.keyboard.press("Enter")
        pg.wait_for_timeout(1500)
        assert "Próxima chamada" in _foco(pg), "o foco se perdeu depois de acionar o botão"
    pg.wait_for_selector("text=/foi chamad/", timeout=20_000)
    pg.wait_for_selector("text=/chamada ≈/", timeout=20_000)  # previsão com o futuro simulado
    _tab_ate(pg, r"\[iframe\]CANVAS img")  # a cena também recebe foco
    _sem_excecao(pg)


def test_paineis_da_barra_lateral_abrem_pelo_teclado(pagina):
    pg = pagina
    _tab_ate(pg, "Calibrar durações")
    pg.keyboard.press("Enter")
    pg.wait_for_selector("text=Baixar modelo de CSV", timeout=10_000)
    _tab_ate(pg, "Baixar modelo de CSV")
    _tab_ate(pg, "Exibição")
    pg.keyboard.press("Enter")
    _tab_ate(pg, "Som 8 bits")
    _sem_excecao(pg)


def test_cena_e_interface_expostas_ao_leitor_de_tela(pagina):
    pg = pagina
    pg.get_by_role("radio", name="2 · Ao vivo").click()
    pg.wait_for_selector("text=Quem está esperando", timeout=20_000)
    pg.get_by_role("button", name=re.compile("Próxima chamada")).click()
    pg.wait_for_timeout(3000)
    cena = next(fr for fr in pg.frames if fr.locator("#tela").count())
    arvore = cena.locator("body").aria_snapshot()
    assert re.search(r'img "Animação da seção eleitoral simulada', arvore)
    for estacao in ("1 Fila", "2 Documento", "4 Cabine · urna", "5 Comprovante"):
        assert f'heading "{estacao}' in arvore, estacao
    assert "listitem" in arvore and "CHAMADO" in arvore  # narração do que aconteceu
    assert cena.locator("#narracao").get_attribute("aria-live") == "polite"
    pagina_toda = pg.locator("body").aria_snapshot()
    assert "keyboard_arrow" not in pagina_toda  # nomes de ícone não vazam para o leitor de tela


def test_hot_reload_nao_quebra_a_sessao(pagina):
    pg = pagina
    pg.get_by_role("radio", name="2 · Ao vivo").click()
    pg.get_by_role("button", name=re.compile("Próxima chamada")).click()
    pg.wait_for_selector("text=/foi chamad/", timeout=20_000)
    alvo = RAIZ / "secao8bit" / "application" / "motor.py"
    original = alvo.read_bytes()
    try:
        alvo.write_bytes(original + b"\n# hot reload de teste\n")
        pg.wait_for_timeout(2500)
        pg.locator("body").press("r")  # atalho de rerun do Streamlit
        pg.wait_for_selector("text=/código foi atualizado/", timeout=30_000)
        pg.wait_for_timeout(2000)
        _sem_excecao(pg)
        pg.get_by_role("button", name=re.compile("Próxima chamada")).click()
        pg.wait_for_timeout(2500)
        _sem_excecao(pg)
    finally:
        alvo.write_bytes(original)
