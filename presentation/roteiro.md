> ## 📌 Este é o roteiro do deck COMPLEMENTAR
>
> A apresentação **avaliada** pela banca é a de `docs/apresentacao_a3.html` / `.pptx` / `.pdf`, e o
> roteiro dela é [`docs/roteiro_apresentacao.md`](../docs/roteiro_apresentacao.md) — **esse é o roteiro
> canônico da avaliação A3**.
>
> O motivo é de formato: o enunciado exige 20 minutos na estrutura **3 min de problema + 7 min de
> demonstração + 10 min de arguição individual**, e só o deck de `docs/` atende a essa estrutura.
> O deck de `presentation/` tem 9 slides para 13–15 minutos e não traz bloco de arguição individual.
>
> Isso **não deprecia** este material: o deck de `presentation/` segue vivo e atualizado como vitrine
> do projeto, fonte das capturas reais da interface e do painel interativo, e apoio visual.
> Use este roteiro para esse deck; use o canônico para a apresentação da banca.

---

# Roteiro da apresentação web — SEÇÃO 8-BIT

**Avaliação A3 · Programação de Soluções Computacionais**
9 slides · `presentation/index.html` · duração-alvo **13 a 15 minutos** de fala corrida

> Este roteiro acompanha a **apresentação web** (`presentation/index.html`).
> Ele **não substitui** [`docs/roteiro_apresentacao.md`](../docs/roteiro_apresentacao.md), que é o roteiro
> dos 20 minutos exigidos pelo enunciado, com os cliques medidos dentro do aplicativo Streamlit.
> Use este aqui para a narrativa; use aquele para a demonstração ao vivo do simulador.

---

## Divisão por integrante

A divisão abaixo **espelha a que o grupo já documentou** em
`edge30-postmarketos/docs/falas-por-integrante.md` (mesma equipe, mesma ordem de fala) e foi
mapeada para os 9 slides desta apresentação.

| Bloco | Integrante | Slides | Tempo |
|---|---|---|---|
| Abertura e o problema | **Luis Eduardo** | 1–2 | ~3 min |
| Arquitetura e fluxo | **Murilo** | 3–4 | ~3 min |
| Demonstração interativa | **Ricardo Henrique** | 5 | ~2 min 30 |
| Registro, auditoria e starvation | **Pedro Henrique** | 6–7 | ~3 min 30 |
| Testes, limites e fecho | **Brunno Otavyo** | 8–9 | ~2 min 30 |

> **Atribuição ainda a definir:** quem opera o teclado durante o slide 5 (sugestão: a pessoa que
> **não** está falando, para o apresentador manter as mãos livres). Decidir no ensaio.

> **Regra de ouro:** o slide é apoio, não teleprompter. Os números na tela são ganchos —
> a explicação sai da sua boca.

---

## LUIS EDUARDO — Abertura e o problema (slides 1–2, ~3 min)

### Slide 1 — Capa (~1 min)

> "Bom dia. Nosso trabalho é um **simulador de filas de prioridade** ambientado numa seção eleitoral.
>
> Eu sou o Luis Eduardo, e comigo estão Brunno, Murilo, Pedro Henrique e Ricardo.
>
> Antes de tudo, uma ressalva que está no código, no README e em toda tela do aplicativo:
> isto é uma **simulação acadêmica, sem nenhum vínculo com a Justiça Eleitoral**. Nenhum CPF,
> título, biometria ou escolha de voto é coletado. O que vocês veem aí ao lado é o nosso motor
> Python rodando, renderizado no mesmo Canvas do aplicativo."

*Transição:* "Mas por que uma fila dá trabalho a ponto de virar um projeto inteiro?"

### Slide 2 — O problema e os requisitos (~2 min)

> "Uma seção eleitoral tem **uma única urna**. Todo mundo espera na mesma fila. Só que o art. 129
> da Resolução 23.751 manda algumas pessoas passarem à frente: idosos, gestantes, pessoas com
> deficiência, e por aí vai.
>
> Aplicando essa regra ao pé da letra, aparece um problema clássico de computação: se gente com
> preferência continua chegando, quem **não** tem preferência pode nunca ser chamado. Isso tem nome:
> **starvation**.
>
> Daí os quatro requisitos que a gente se impôs. Uma **fila de prioridade de verdade** — heap binária,
> não lista ordenada. Uma **regra rastreável**, em que cada classificação aponta o inciso que a
> justifica; não inventamos sistema de pontos. Uma **auditoria em SQL**, porque decisão sem prova
> não vale nada. E o quarto, que é o mais importante: **o voto fica de fora**. A gente registra que
> a pessoa votou, nunca em quem."

*Passa para o Murilo.*

---

## MURILO — Arquitetura e fluxo (slides 3–4, ~3 min)

### Slide 3 — Componentes e arquitetura (~1 min 30)

> "A arquitetura separa três responsabilidades que não podem se misturar: **quem decide**,
> **quem desenha** e **quem guarda a prova**.
>
> *(clique em **Domínio**)* A decisão mora aqui, e só aqui. `FilaPrioridade` é a heap,
> `PoliticaAtendimento` calcula a chave, `PerfilPrioridade` faz a classificação legal.
>
> *(clique em **MotorSimulacao**)* O motor coordena o tempo. Ele pergunta à política quem deve ser
> chamado — mas não escolhe.
>
> *(clique em **Cena 8-bit**)* E a cena, que é só Canvas e JavaScript, **não decide nada**. Tem teste
> verificando que ela mostra exatamente a ordem efetiva da heap.
>
> E tem um detalhe que costuma cair na arguição: **são duas heaps**. A agenda ordena eventos e decide
> *quando*; a fila ordena pessoas e decide *quem*."

*Transição:* "Vamos seguir uma pessoa do portão até o comprovante."

### Slide 4 — Fluxo do eleitor (~1 min 30)

> "São sete estados. Reparem numa coisa: a prioridade atua em **um só deles**.
>
> *(avance pelas etapas com o botão **Próxima etapa**)*
>
> Na chegada, a chave é calculada. Na fila, a heap mantém a invariante. E na **etapa 3** acontece a
> única consulta à fila — e só quando o posto de identificação está livre. Fora desse instante, a
> ordem da heap não importa para nada.
>
> Depois disso é procedimento: documento, biometria, cabine, comprovante. E duas decisões de projeto:
> quem chega sem documento com foto **sai e reentra no fim do grupo** quando volta, conforme o art. 131;
> e **não há preempção** — ninguém é interrompido na cabine para dar lugar a quem tem preferência."

*Passa para o Ricardo.*

---

## RICARDO HENRIQUE — Demonstração interativa (slide 5, ~2 min 30)

### Slide 5 — Monte uma fila (~2 min 30)

> "Esse painel é uma **simulação**, e está escrito lá em cima: é uma réplica em JavaScript da
> classificação do `prioridade.py`, feita para esta apresentação. O motor de verdade é Python.
>
> Já tem três pessoas na fila. Vou pôr mais uma.
>
> *(digite **8**, **5**, aperte **Confirmar**)*
>
> Oitenta e cinco anos. Olhem o que aconteceu: ela foi direto para o **topo** da fila, na frente de
> todo mundo que chegou antes. Classe zero — "mais de 80 anos", parágrafo 3º.
>
> *(aponte o array da heap)* E reparem: o **array interno não é a ordem de atendimento**. A heap só
> garante que cada pai tem chave menor ou igual à dos filhos. A ordem completa é uma cópia ordenada,
> feita só para exibir.
>
> *(clique **Chamar próximo**)*
>
> O painel da direita diz quem foi chamado, com que chave, quanto esperou e **quem ela ultrapassou**.
> Essa frase não é decorativa: no sistema real, ela é gerada a partir do mesmo registro gravado no
> banco — e tem teste conferindo isso.
>
> A apuração aí embaixo é de **atendimentos por classe**, não de votos. Voto não existe neste sistema."

*Transição:* "E é exatamente isso que o Pedro vai mostrar guardado em SQL."

---

## PEDRO HENRIQUE — Registro, auditoria e starvation (slides 6–7, ~3 min 30)

### Slide 6 — Registro e auditoria (~1 min 45)

> "Cada entrada e saída da fila vira uma linha de SQL com o estado da fila naquele instante.
>
> Três garantias. **Transação por lote**: `BEGIN IMMEDIATE` e `ROLLBACK` — se falhar no meio, nada entra,
> e a simulação continua íntegra. **Só consulta parametrizada**, nunca concatenação de string.
> E **hash encadeado** SHA-256: cada registro carrega o hash do anterior.
>
> *(aponte a captura)* Isso aí é a aplicação rodando: 'cadeia de hash, 89 registros íntegros', e a
> reimportação do `logs.sql` num banco vazio, com **zero violações de chave estrangeira**.
>
> E agora a parte honesta: o hash encadeado **não é mágica**. Ele detecta alteração ou remoção de um
> registro. Ele **não** impede quem controla todo o banco de reescrever o histórico inteiro e
> recalcular os hashes. Para fechar isso, a aba Auditoria gera uma **âncora**: um arquivo com o último
> hash, que a gente guarda fora do sistema. Se alguém reescrever o banco inteiro, a cadeia nova até
> fecha, mas o último hash não bate mais com o ancorado."

### Slide 7 — Starvation: o resultado medido (~1 min 45)

> "Essa tabela é o resultado do projeto, e foi gerada hoje, com a mesma carga nas quatro variantes.
>
> Com a **regra legal pura**: quem tem mais de 80 anos espera **2,3 minutos**. Quem não tem preferência
> nenhuma espera até **109 minutos**. A regra funciona exatamente como foi escrita — e o custo é esse.
>
> Testamos duas hipóteses de laboratório. O **aging** derruba a espera do grupo comum de 109 para 85
> minutos. Parece ótimo, até olhar a coluna do lado: a espera dos preferenciais **sobe de 47 para 85**.
> Não existe almoço grátis.
>
> E eu preciso ser muito claro: **aging e cotas não são procedimento eleitoral**. São hipóteses nossas,
> para discutir *fairness* em sala. A interface marca em laranja e escreve 'sem validade eleitoral'
> toda vez que estão ligadas.
>
> Um detalhe metodológico: quem **ainda está esperando** entra na estatística, com a espera observada
> até agora. Excluir essa gente deixaria o número bonito justamente quando há starvation."

*Passa para o Brunno.*

---

## BRUNNO OTAVYO — Testes, limites e fecho (slides 8–9, ~2 min 30)

### Slide 8 — Testes e evidências (~1 min 15)

> "**166 testes**, rodados hoje, em 13 segundos, mais 4 no navegador real.
>
> Mas o número que importa não é esse, é *o que* eles garantem. O `test_explicacao` confere que a frase
> que aparece na tela — 'fulano passou à frente de cicrano porque…' — **bate com o registro `SAIDA_FILA`
> gravado no banco**, nas três políticas. A explicação não pode inventar.
>
> E a captura ao lado é a prova do determinismo: mesma seed, mesmo cenário, **nono clique**, e a Iara
> aparece no mesmo instante, às 08:22, com a mesma justificativa. Isso foi reproduzido hoje, mais de
> duas semanas depois do ensaio original."

### Slide 9 — Limites e próximos passos (~1 min 15)

> "O que travou e como resolvemos. O **aging quebra a heap**: chave que depende do tempo não se reorganiza
> sozinha, então reconstruímos e refazemos o `heapify` antes de cada seleção. Os **reruns do Streamlit**
> duplicavam eventos: estado de sessão e uma restrição `UNIQUE`. O **hot reload** quebrava a sessão; agora
> ela é recriada no mesmo instante, porque a seed garante o mesmo estado. E 'mais de 80 anos' tem três
> leituras: em vez de escolher uma no escuro, dá para simular as três e a escolha fica na auditoria.
>
> Como tudo é simulação, o futuro também é: a previsão de chamada roda o resto do dia numa cópia do motor,
> com as chegadas já programadas, e bate com o que acontece. Teclado e leitor de tela têm testes no
> navegador. Fica para depois: ouvir a cena com o NVDA ligado e mais de uma urna por seção.
>
> Fechando: a heap responde **quem vai primeiro**, em O(log n). As métricas mostram **quanto custa** essa
> escolha. E a auditoria em SQL permite **conferir as duas coisas** — sem que o voto de ninguém chegue
> perto do sistema.
>
> Obrigado. Ficamos à disposição para as perguntas."

---

## Plano de contingência

| Falha | O que fazer |
|---|---|
| O GIF da capa não anima | Não é problema: é decorativo. A mensagem está no texto à esquerda. |
| A demonstração do slide 5 ficou confusa | **Reiniciar demonstração** devolve ao estado inicial (3 pessoas). |
| O projetor corta o rodapé | Tecle **F** para tela cheia; o rodapé de navegação some do PDF impresso. |
| Precisam do deck sem navegador interativo | Imprima em PDF (Ctrl+P, 297×167 mm) — o CSS de impressão já abre os 9 slides. |
| A banca quer ver o simulador de verdade | `streamlit run app.py` e siga [`docs/roteiro_apresentacao.md`](../docs/roteiro_apresentacao.md). |

---

## Atalhos durante a apresentação

| Tecla | Ação |
|---|---|
| **→** / **Espaço** / PageDown | Próximo slide |
| **←** / PageUp | Slide anterior |
| **Home** / **End** | Primeiro / último slide |
| **S** | Abre o sumário clicável |
| **F** | Tela cheia |
| **Esc** | Fecha o sumário; dentro do painel de simulação, devolve o foco à navegação |

Enquanto o foco estiver dentro do painel de simulação (teclado numérico, chips, botões), as setas
**não** trocam de slide — isso é proposital, para o apresentador não perder o slide ao digitar.
