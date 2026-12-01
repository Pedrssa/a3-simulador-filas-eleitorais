# Créditos e procedência dos arquivos — `presentation/`

A apresentação abre **offline**, sem build e sem CDN. Tudo o que ela usa está nesta pasta.

> **Material complementar.** O deck canônico da avaliação A3 é `docs/apresentacao_a3.html` / `.pptx` /
> `.pdf` (estrutura 3 + 7 + 10, 20 min), com roteiro em `docs/roteiro_apresentacao.md`. A pasta
> `presentation/` é a vitrine do projeto e a fonte das capturas reais da interface.

## Fontes (`fonts/`)

| Arquivo | Família | Licença |
|---|---|---|
| `bricolage-latin.woff2`, `bricolage-latinext.woff2` | Bricolage Grotesque (variável, 400–800) | SIL Open Font License 1.1 |
| `atkinson-latin.woff2`, `atkinson-latinext.woff2` | Atkinson Hyperlegible Next (variável, 400–700) | SIL Open Font License 1.1 |

Subconjuntos `latin` e `latin-ext` baixados do Google Fonts em **30/11/2026** e empacotados
localmente. A OFL permite redistribuição; o uso aqui é acadêmico e sem modificação dos arquivos.

## Imagens (`media/`)

| Arquivo | O que é | Procedência |
|---|---|---|
| `demo-secao8bit.gif` | Prévia animada do motor Python, renderizada com o Canvas do próprio aplicativo | Cópia de `docs/media/demo-secao8bit.gif`, já existente no repositório |
| `cena-poster.png` | Quadro estático extraído do GIF acima, usado na versão impressa | Gerado a partir do GIF |
| `ui-visao2-ao-vivo.png` | Captura real da interface Streamlit, 9º clique em *Próxima chamada* | Capturada em 30/11/2026, 1366×768, `demo_7min`/seed 2026 |
| `ui-visao4-auditoria.png` | Captura real da aba de auditoria, com cadeia de hash e validação de importação | Capturada em 30/11/2026 |
| `ui-visao1.png`, `ui-visao3-algoritmo.png`, `ui-mobile.png` | Capturas adicionais da interface | Capturadas em 30/11/2026 (não usadas no deck; ficam como evidência) |

**Nenhuma captura é fabricada.** Todas saíram de `streamlit run app.py` nesta máquina.
O diagrama de arquitetura do slide 3 é um SVG **original**, escrito para esta apresentação.

## Dados numéricos

Todos os números do deck têm fonte em execução registrada:

- `166 passed, 1 skipped in 39.10s` — `python -m pytest -q` em 30/11/2026, sem o pacote `playwright`
  instalado (o skip é o módulo `tests/e2e`). Com `requirements-dev.txt` e o navegador: `170 passed in 158.38s`;
  `python -m pytest tests/e2e -q` isolado dá `4 passed in 49.96s`. Detalhes em `docs/testes.md`.
- Tabela de comparação de políticas (slide 7) — `python scripts/gerar_exemplos.py`, 30/11/2026,
  cenário `demo_7min`, seed `2026`.
- `540` eventos e `0` violações de FK — mesma execução de `gerar_exemplos.py`.
- SLA de 15/30/45 min — `secao8bit/application/config.py`. **Metas acadêmicas do grupo**,
  não metas oficiais da Justiça Eleitoral.

## Ressalva

Simulação acadêmica sem vínculo oficial com a Justiça Eleitoral. Personagens e dados fictícios.
Nenhum CPF, título, biometria ou voto é coletado; nenhuma escolha de voto é modelada ou registrada.
