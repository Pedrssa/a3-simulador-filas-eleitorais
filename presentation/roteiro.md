# Roteiro da apresentação web — SEÇÃO 8-BIT

**Avaliação A3 · Programação de Soluções Computacionais**
**16 slides** · `presentation/index.html`

> As **falas são as que o grupo já distribuiu no WhatsApp** e não foram alteradas. O deck foi
> remontado para acompanhá-las slide a slide. O texto pronto para enviar está em
> [`roteiro-whatsapp.md`](roteiro-whatsapp.md); as mesmas falas aparecem dentro da apresentação,
> na tecla <kbd>N</kbd> (notas do apresentador).

---

## Mapa dos 16 slides

| # | Slide | Quem fala | Observação |
|---|---|---|---|
| 1 | Capa | Luis Eduardo | GIF do motor Python + equipe |
| 2 | O problema da fila | Luis Eduardo | starvation |
| 3 | Níveis e ordem de atendimento | Luis Eduardo | chave `(nível, chegada, seq)` + os 4 níveis |
| 4 | Heap binária | Ricardo Henrique | diagrama da árvore, invariante, custos |
| 5 | Inserção na heap | Ricardo Henrique | **painel interativo** — digite `8`, `5`, Confirmar |
| 6 | Arquitetura | Murilo | **diagrama clicável** |
| 7 | Duas heaps | Murilo | agenda × fila, sem preempção |
| 8 | Retorno com documento | Murilo | **etapas interativas**, abre na etapa 4 |
| 9 | Starvation e políticas | Pedro Henrique | aging e cotas, sem validade eleitoral |
| 10 | Comparação dos resultados | Pedro Henrique | 📍 **ponteiro** → visão 4 · Resultados |
| 11 | Espera observada | Pedro Henrique | 📍 **ponteiro** → visão 2 · Ao vivo |
| 12 | Auditoria SQL | Pedro Henrique | 📍 **ponteiro** → visão 4 · Auditoria SQL |
| 13 | **Demonstração ao vivo** | Murilo → Ricardo → Pedro | Streamlit |
| 14 | Testes | Brunno Otavyo | `test_explicacao`, determinismo |
| 15 | Limites do projeto | Brunno Otavyo | uma urna, aging, reruns |
| 16 | Arguição individual | Brunno Otavyo | quem responde o quê |

### Os slides-ponteiro (10, 11 e 12)

A partir do slide 10, o slide **não repete o conteúdo na tela**: ele mostra um cartão tracejado
dizendo **onde**, dentro do simulador, aquilo que está sendo falado aparece — e a explicação
acontece no aplicativo, não no slide. Isso evita dizer duas vezes a mesma coisa.

Esses slides mantêm, em letra menor, uma **tabela e uma captura de reserva**: use-as apenas se o
Streamlit não abrir.

---

## Divisão por integrante

| Integrante | Slides | Assunto |
|---|---|---|
| **Luis Eduardo** | 1–3 | abertura e regras |
| **Ricardo Henrique** | 4–5 (e a visão 3 na demo) | heap e algoritmo |
| **Murilo** | 6–8 (e abre a demo) | arquitetura e fluxo |
| **Pedro Henrique** | 9–12 (e a visão 4 na demo) | resultados e auditoria |
| **Brunno Otavyo** | 14–16 | testes, limites e fechamento |

**Passagens de fala:** slide 3 → Ricardo · slide 5 → Murilo · slide 8 → Pedro ·
slide 12 → Murilo (abre a demo) · dentro do slide 13: Murilo → Ricardo → Pedro ·
fim do slide 13 → Brunno.

---

## Demonstração ao vivo — slide 13

**Antes de a banca entrar:** `streamlit run app.py`, navegador em **http://localhost:8501**,
tela cheia (F11), **Modo apresentação** ligado. Cenário `demo_7min`, seed `2026`, carregado por
**⟳ Recomeçar demo**.

| Quem | Onde | Cliques |
|---|---|---|
| **Murilo** | visão 2 · Ao vivo | **⏭ Próxima chamada**: 1º (Ubiratã), 9º (Iara, mais de 80 anos), 12º (Xênia, mobilidade reduzida) |
| **Ricardo Henrique** | visão 3 · Algoritmo | aba *Heap agora: array × atendimento* · aba *Código em execução* (a chave da seleção) |
| **Pedro Henrique** | visão 4 · Resultados | aba *Starvation e políticas* → **Rodar comparação** · aba *Auditoria SQL* → **Verificar cadeia de hash** e **Validar importação** |

Momento extra, se sobrar tempo: o **15º clique** (09:05) mostra a falha de urna programada.
Pergunta da banca no meio dos cliques: anote e responda no **slide 16**.

---

## Plano de contingência

| Falha | O que fazer |
|---|---|
| O GIF da capa não anima | Não é problema: é decorativo. A mensagem está no texto à esquerda. |
| A ilustração do slide 5 embolou | **Reiniciar demonstração** devolve as 3 pessoas iniciais. |
| O Streamlit não abre na hora da demo | Fique nos slides 10 e 12: eles têm a tabela de referência e a captura da auditoria. `python scripts/gerar_exemplos.py` imprime a comparação e gera `sql/logs.sql`. |
| Alguém clicou demais durante a demo | **⟳ Recomeçar demo** e repita: mesma seed, mesmo resultado. |
| O projetor corta o rodapé | Tecle **F** para tela cheia; o rodapé some do PDF impresso. |
| Precisam do deck sem navegador interativo | Imprima em PDF (Ctrl+P, 297×167 mm) — o CSS de impressão abre os 16 slides. |

---

## Atalhos durante a apresentação

| Tecla | Ação |
|---|---|
| **→** / **Espaço** / PageDown | Próximo slide |
| **←** / PageUp | Slide anterior |
| **Home** / **End** | Primeiro / último slide |
| **S** | Abre o sumário clicável |
| **N** | Mostra/esconde a **fala do slide atual** |
| **F** | Tela cheia |
| **Esc** | Fecha o sumário; dentro do painel de simulação, devolve o foco à navegação |

Enquanto o foco estiver dentro do painel de simulação (slide 5), as setas **não** trocam de slide —
isso é proposital, para o apresentador não perder o slide ao digitar.

---

## Procedência dos números

Ver [`CREDITOS.md`](CREDITOS.md). Resumo: a tabela de referência do slide 10 é a execução de
**30/11/2026** de `python scripts/gerar_exemplos.py`, cenário `demo_7min`/seed `2026` — a mesma
registrada em `docs/relatorio_tecnico.md`. O cenário `starvation` (seed 7), que aparece no mesmo
relatório com outros números, **não** é o apresentado.

Os 16 slides foram montados **sobre a revisão visual de 30/11** (token `--ambar-texto`, corpos de
texto maiores, bordas dos avisos), e os fatos acompanham o estado atual do projeto: **166 testes**,
**âncora externa do hash** já implementada e varredura por teclado automatizada.
