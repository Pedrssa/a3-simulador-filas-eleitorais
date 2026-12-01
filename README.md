# A3 — Programação de Soluções Computacionais

## SEÇÃO 8-BIT — Simulador de Filas Eleitorais

Simulador acadêmico de **filas de prioridade** ambientado numa seção eleitoral brasileira, com animação
pixel art, exibição do código efetivamente executado, eventos aleatórios, auditoria SQL e comparação de
estratégias contra **starvation**. Trabalho da avaliação A3 de Programação de Soluções Computacionais.

> **Simulação acadêmica sem vínculo oficial com a Justiça Eleitoral.** Personagens e dados fictícios.
> Nenhum CPF, título, biometria ou voto é coletado; nenhuma escolha de voto é modelada ou registrada.


## Demonstração

![Demonstração animada do SEÇÃO 8-BIT: fila eleitoral, atendimento na urna, incidentes e código real instrumentado](docs/media/demo-secao8bit.gif)

**A cena e o código, lado a lado:** chegada de eleitores, prioridades, atendimento,
incidentes e acompanhamento das filas.

Reprodução visual em tempo acelerado do motor Python com o **mesmo Canvas do aplicativo**,
cenário `demo_7min`, seed `2026`. O painel exibe trechos reais dos pontos instrumentados;
a composição da prévia não é uma captura da interface Streamlit. Dados fictícios, sem áudio.
O GIF é uma prévia animada; para interagir, siga as instruções de execução abaixo.


## Requisitos

- Python 3.12 ou mais recente (desenvolvido e testado com 3.14.5 no Windows 11)
- Navegador moderno (Chrome, Edge ou Firefox)

## Instalação e execução

```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
# Linux/macOS:
source .venv/bin/activate

pip install -r requirements.txt        # versões diretas fixadas
# ou, para reproduzir exatamente o ambiente testado:
pip install -r requirements-lock.txt

streamlit run app.py                    # abre em http://localhost:8501
python -m pytest -q                     # suíte de testes: 166 passed, 1 skipped (o skip é tests/e2e)
python scripts/gerar_exemplos.py        # regenera sql/logs.sql e imprime a comparação de políticas
```

Só para desenvolvimento e verificação (não é preciso para usar o aplicativo):

```bash
pip install -r requirements-dev.txt     # playwright (tests/e2e) e python-docx (gerar_requisitos.py)
python -m playwright install chromium   # baixa o navegador usado pelos testes de ponta a ponta

python -m pytest tests/e2e -q           # navegador real: teclado, leitor de tela, hot reload
python -m pytest -q                     # com o playwright instalado o total vai a 170 passed
python scripts/gerar_requisitos.py      # regenera docs/especificacao_requisitos.docx
```

O banco de auditoria da interface fica em `dados/auditoria.sqlite3` (criado automaticamente).

## Como usar

A interface segue uma sequência didática em quatro visões (botões no topo):

| Visão | Para quê |
|---|---|
| **1 · Entenda a fila** | Fila comum (FIFO) × fila de prioridade com três pessoas, e um laboratório que roda a classe `FilaPrioridade` real: adicione pessoas, chame a próxima e veja o array da heap, a árvore e as posições que mudaram. |
| **2 · Ao vivo** | A seção eleitoral animada. Cartões em linguagem natural dizem quem foi chamado e por quê (ex.: "chegou depois de X, mas tem mais de 80 anos…") e quem é o próximo. Lista de quem espera, legenda permanente e selo **▼ PRÓXIMO** na cena. |
| **3 · Algoritmo** | Chave e política, heap física × ordem de atendimento, agenda de eventos (a outra heap), código em execução com a linha real, complexidades. |
| **4 · Resultados** | Métricas e SLA, starvation e comparação de políticas com a mesma carga, auditoria SQL (hash, exportação, validação) e documentos. Separa regra eleitoral real, hipótese acadêmica e laboratório. |

Controles principais (visões 2 e 3): **▶ Iniciar / ⏸ Pausar**, **⏭ Próxima chamada** (avança até a próxima
pessoa sair da fila e para), **⏭ 1 evento** e **⟳ Recomeçar demo** (`demo_7min`, seed 2026, regras eleitorais).
A barra lateral guarda a velocidade e, recolhidos, *Cenário e política*, *Provocar situações* e *Exibição*.
O **Modo apresentação** (topo, à direita) esconde a barra lateral e põe cena e explicação lado a lado para projetor.
A velocidade muda só o ritmo da tela: para a mesma seed e configuração, os resultados são os mesmos.

Roteiro completo da banca, com os cliques medidos em ensaio: [docs/roteiro_apresentacao.md](docs/roteiro_apresentacao.md).

## Estrutura

```
app.py                      ponto de entrada Streamlit (fino)
secao8bit/domain/           Eleitor, PerfilPrioridade, FilaPrioridade (heap), políticas, recursos, seção
secao8bit/application/      MotorSimulacao, carga reproduzível, agenda/relógio, métricas, rastreamento, cena,
                            explicações em linguagem natural (explicacao.py), laboratório FIFO × heap (didatica.py)
secao8bit/infrastructure/   RepositorioAuditoria (SQLite), exportador de logs.sql
secao8bit/ui/               sessão compartilhada, visões (visoes.py), conteúdo reutilizado (abas.py), componente da cena
assets/cena8bit/            Canvas + JavaScript (só apresentação)
sql/schema.sql, sql/logs.sql
tests/                      pytest: prioridade, fila e políticas, motor, auditoria, pendências,
                            coerência cena × heap, explicações, âncora e calibração, interface (AppTest)
tests/e2e/                  teclado, leitor de tela e hot reload em navegador real (Playwright; pulado sem ele)
docs/                       relatório, regras, UML, dicionário, requisitos, testes, roteiro, slides 3+7+10
presentation/               deck web complementar de 9 slides, roteiro, créditos e capturas da interface
```

## Documentação

- [Relatório técnico](docs/relatorio_tecnico.md)
- [Relatório técnico (DOCX)](docs/relatorio_tecnico.docx): o mesmo relatório em formato Word, gerado por `scripts/gerar_relatorio.py`
- [Regras eleitorais e rastreabilidade](docs/regras_eleitorais.md)
- [Matriz de requisitos do enunciado](docs/matriz_requisitos.md)
- [Especificação de requisitos (DOCX)](docs/especificacao_requisitos.docx): RF, RNF, regras de negócio e critérios de aceite; gerada por `scripts/gerar_requisitos.py`
- [Eventos e incidentes](docs/eventos.md)
- [UML e dicionário de classes](docs/dicionario_e_uml.md)
- [Diagrama de classes renderizado](docs/diagrama_de_classes.pdf) ([PNG](docs/diagrama_de_classes.png))
- [Testes e evidências](docs/testes.md)
- [Roteiro da apresentação (20 min)](docs/roteiro_apresentacao.md)
- [Falas por integrante (proposta, a confirmar)](docs/falas-por-integrante.md)
- [Slides da apresentação](docs/apresentacao_a3.html) — **deck canônico da avaliação**: versão animada (abra no navegador; setas ou clique nos pontos para navegar; as sequências de heap, retorno, barras e cadeia de hash rodam ao entrar no slide). [PDF estático](docs/apresentacao_a3.pdf) com o estado final de cada animação; há também o [PPTX](docs/apresentacao_a3.pptx). São 15–16 slides na estrutura **3 + 7 + 10** exigida pelo enunciado, para 20 minutos, incluindo o bloco de arguição individual. **É este deck que vai à banca.**
- [Apresentação em `presentation/`](presentation/index.html) — **material complementar**: deck web de **9 slides**, com narrativa própria para 13–15 minutos, painel interativo em JavaScript e 5 capturas reais da interface. Acompanha [roteiro](presentation/roteiro.md), [créditos e evidências](presentation/CREDITOS.md), [PDF](presentation/apresentacao_slides.pdf) e as imagens em `presentation/media/`.

  **Por que o canônico é o de `docs/apresentacao_a3.*`:** o enunciado exige 20 minutos na estrutura
  **3 min de problema + 7 min de demonstração + 10 min de arguição individual**, e só esse deck atende
  ao formato. O de `presentation/` não cabe nessa estrutura — tem 9 slides para 13–15 minutos e não traz
  bloco de arguição individual. A razão é de **estrutura e duração, não de qualidade**.

  O deck de `presentation/` **continua vivo, atualizado e não está obsoleto**: é a vitrine do projeto no
  repositório, a fonte das capturas reais da interface e do painel interativo, e serve de apoio visual e
  de divulgação.
- [Ferramentas usadas no desenvolvimento](docs/ferramentas.md)

## Integrantes

| Nome | RA |
| --- | --- |
| Brunno Otavyo de Jesus Aguiar | 12725192794 |
| Luis Eduardo Barbosa de Menezes Junior | 12723122413 |
| Murilo Ribeiro de Lima | 12723130019 |
| Pedro Henrique Martins Mattos Paranhos Barreiros | 1272319265 |
| Ricardo Henrique da Rocha Silva | 12723114666 |

## Versionamento

O desenvolvimento ocorre por **pull requests** (PRs) a partir de branches dedicadas, não por commits diretos em `main`.

**Fluxo de trabalho:**
1. Cada integrante cria uma branch para a sua área: `git checkout -b feat/secao8bit-prioridade`
2. Implementa a contribuição — mantendo testes e documentação alinhados com o código
3. Faz commits regulares com mensagens descritivas:
   ```bash
   git add secao8bit/domain/prioridade.py tests/test_prioridade.py docs/regras_eleitorais.md
   git commit -m "Classificação de prioridade conforme art. 129 da Res. 23.751/2026"
   ```
4. Abre um PR via `gh pr create --title '...' --body '...'` (ou no GitHub web)
5. A CI (testes e validações) roda automaticamente no PR
6. Após aprovação e CI verde, a branch é mergeada para `main`

Assim, a **arguição** pode rastrear a contribuição de cada um pelos commits e PRs. O enunciado pede contribuições reais distribuídas entre os integrantes; esse fluxo garante que cada pessoa possa explicar — e ter evidência — do que implementou.

`.venv/`, `dados/` (banco local) e `exports/` ficam fora do controle de versão (`.gitignore`).




