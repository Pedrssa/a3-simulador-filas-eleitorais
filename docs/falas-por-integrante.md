# Falas por integrante — apresentação A3 (3 + 7 + 10)

> ## ⚠️ PROPOSTA — confirmar no ensaio
>
> **A atribuição de nomes deste documento NÃO foi decidida pelo grupo.** Ela é uma **proposta
> derivada** da única divisão nominal que já existe no repositório —
> [`presentation/roteiro.md`](../presentation/roteiro.md), que divide os 5 integrantes pelos 9 slides
> do deck web — mapeada para as 6 áreas anônimas ("Integrante 1" a "Integrante 6") da seção 4 de
> [`docs/roteiro_apresentacao.md`](roteiro_apresentacao.md).
>
> **Cada integrante deve confirmar ou trocar a sua área no ensaio.** Enquanto isso não acontecer,
> nada aqui está decidido. Onde a derivação não tem base escrita, está marcado **(a confirmar)** —
> não preenchemos por palpite.
>
> Lembrete do enunciado que vale para qualquer divisão final: cada integrante deve **ter feito
> alterações reais** na sua área (os próprios commits) e saber explicá-las.

Este documento **não altera** a minutagem nem o conteúdo técnico do roteiro canônico
([`docs/roteiro_apresentacao.md`](roteiro_apresentacao.md)). Ele só responde à pergunta que o roteiro
deixa aberta: **quem fala o quê**.

**Qual deck será usado já está decidido:** a apresentação avaliada é a de `docs/apresentacao_a3.html` /
`.pptx` / `.pdf`, porque só ela segue a estrutura 3 + 7 + 10 de 20 minutos com arguição individual
exigida pelo enunciado. O deck web de `presentation/` é **material complementar** — não está obsoleto e
segue como vitrine do projeto —, e aqui ele é citado apenas como **fonte da derivação** da divisão
nominal, não como o deck da banca. Essa decisão é sobre o deck; **não** decide quem fala o quê.

---

## Critério usado para derivar os nomes

O roteiro canônico divide a arguição em 6 áreas sem nomes. O deck web já tem uma divisão **nominal**.
O critério foi um só:

> **Quem já é responsável por um tema no deck web herda a área equivalente da arguição.**
> A equivalência é estabelecida pela coincidência entre o que a pessoa já fala em
> `presentation/roteiro.md` e as "Perguntas prováveis" que a seção 4 do roteiro canônico lista para
> cada área.

Nada foi atribuído por suposição de domínio técnico. Onde o deck web não cobre uma área, isso está
dito explicitamente em vez de resolvido.

### Rastreamento da derivação

| Integrante | Bloco no deck web | Trecho que sustenta a derivação | Área herdada |
|---|---|---|---|
| **Luis Eduardo** | Abertura e o problema (slides 1–2) | "o **art. 129** da Resolução 23.751 manda algumas pessoas passarem à frente: idosos, gestantes, pessoas com deficiência"; "Uma **regra rastreável**, em que cada classificação aponta o **inciso** que a justifica; não inventamos sistema de pontos" | Área 1 — Regras e classificação |
| **Murilo** | Arquitetura e fluxo (slides 3–4) | "*(clique em **MotorSimulacao**)* O motor coordena o tempo. Ele pergunta à política quem deve ser chamado — mas não escolhe"; "**são duas heaps**. A agenda ordena eventos e decide *quando*; a fila ordena pessoas e decide *quem*"; "na **etapa 3** acontece a única consulta à fila"; "**não há preempção**" | Área 3 — Motor de eventos (+ Área 4, ver abaixo) |
| **Ricardo Henrique** | Demonstração interativa (slide 5) | "o **array interno não é a ordem de atendimento**. A heap só garante que cada pai tem chave menor ou igual à dos filhos. A ordem completa é uma cópia ordenada, feita só para exibir"; "Classe zero — 'mais de 80 anos', parágrafo 3º" | Área 2 — Heap e políticas |
| **Pedro Henrique** | Registro, auditoria e starvation (slides 6–7) | "**Transação por lote**: `BEGIN IMMEDIATE` e `ROLLBACK`"; "**Só consulta parametrizada**, nunca concatenação de string"; "o hash encadeado **não é mágica** … Ele **não** impede quem controla todo o banco de reescrever o histórico inteiro" | Área 5 — Auditoria SQL |
| **Brunno Otavyo** | Testes, limites e fecho (slides 8–9) | "O `test_explicacao` confere que a frase que aparece na tela … **bate com o registro `SAIDA_FILA` gravado no banco**, nas três políticas. A explicação não pode inventar" | Área 6 — Interface, explicações e cena |

Cada uma dessas cinco linhas tem base textual direta. A sexta área, não.

---

## Como resolver 6 áreas com 5 integrantes

**Proposta: Murilo acumula a Área 3 (Motor de eventos) e a Área 4 (Incidentes e invariantes).**

Justificativa por afinidade temática:

- As duas áreas **compartilham o mesmo arquivo**. Pela seção 4 do roteiro canônico, a Área 3 é
  `application/motor.py` + `eventos.py` e a Área 4 é `motor.py` (incidentes) + `domain/secao.py` +
  `recursos.py`. Quem explica o laço de eventos do motor já está dentro do arquivo onde os
  incidentes são disparados.
- As perguntas se encadeiam: "onde a prioridade é aplicada" (Área 3) e "o que impede duas pessoas na
  urna" (Área 4) são as duas faces da mesma invariante de recurso único, e Murilo já fala no deck web
  que a prioridade atua em **um só** dos sete estados.
- Os pares alternativos são piores. **Auditoria e interface não têm afinidade** (uma é persistência
  em SQL, a outra é Canvas e Streamlit) e acumulá-las jogaria duas respostas longas na mesma pessoa.
  **Heap e regras eleitorais são correlatas** (a chave da heap é calculada a partir da classificação
  legal) e formam o segundo melhor par — ficam registradas abaixo como plano B.

**Ressalva de honestidade:** a Área 4 **não tem base** em `presentation/roteiro.md`. O deck web não
tem bloco sobre boca de urna, acionamento de polícia, falha de urna ou encerramento da fila — esses
assuntos só existem no roteiro canônico (seção 2, cliques 2, 10 e 15). Portanto a atribuição da
Área 4 a Murilo é uma **inferência por proximidade de arquivo, não uma herança** do deck web, e é
**(a confirmar)** com prioridade máxima no ensaio.

**Plano B, se Murilo não aceitar acumular:** Luis Eduardo acumula Áreas 1 + 2 (regras + heap, que são
correlatas pela chave de prioridade) e Ricardo Henrique assume a Área 4 sozinho — ele já é quem opera
a demonstração ao vivo, onde os incidentes aparecem na tela. Também **(a confirmar)**.

---

## Estrutura 3 + 7 + 10 — quem fala em cada bloco

Minutagem inalterada em relação ao roteiro canônico.

### Bloco 1 — O problema (3 min, visão 1 · Entenda a fila)

**Fala: Luis Eduardo.** Derivação direta: é o bloco "Abertura e o problema" dele no deck web, e o
conteúdo da seção 1 do roteiro canônico (art. 129, FIFO × prioridade, chave, starvation) é o mesmo
que ele já apresenta nos slides 1–2. Inclui a ressalva de abertura: simulação acadêmica, sem vínculo
com a Justiça Eleitoral, nenhum voto registrado.

### Bloco 2 — Demonstração (7 min, visões 2, 3 e 4)

Três apresentadores, seguindo a ordem da tabela da seção 2 do roteiro canônico:

| Trecho da demo | Fala | Base da derivação |
|---|---|---|
| 0:00–3:30 — visão **2 · Ao vivo**, do 1º ao 12º clique | **Murilo** | O trecho é o motor produzindo eventos e a fila sendo consultada; é o conteúdo dos slides 3–4 dele |
| 3:30–5:00 — visão **3 · Algoritmo** (heap: array × atendimento, código em execução) | **Ricardo Henrique** | É exatamente a explicação de array × ordem de atendimento que ele já faz no slide 5 |
| 5:00–7:00 — visão **4 · Resultados** (starvation e políticas, auditoria SQL) | **Pedro Henrique** | É o conteúdo dos slides 6–7 dele (starvation medido + cadeia de hash + reimportação) |

**Brunno Otavyo** fica sem trecho próprio nos 7 minutos, porque seu bloco no deck web (testes,
limites e fecho) não tem equivalente na demonstração ao vivo. Proposta **(a confirmar)**: ele opera o
teclado durante toda a demo e executa o plano de contingência da seção 3 do roteiro canônico
(⟳ Recomeçar demo, movimento reduzido, `python -m pytest -q` se o Streamlit não abrir), entrando com
a fala de testes e determinismo apenas se a banca perguntar ou se sobrar tempo no 15º clique.

### Bloco 3 — Arguição (10 min)

Tabela completa na seção seguinte. ~1 min 40 por área; Murilo fica com ~3 min 20 por acumular duas.

---

## Tabela nome → área da arguição → slides → tempo

| Integrante | Área da arguição | Arquivos da área | Slides no deck web | Tempo na arguição | Status |
|---|---|---|---|---|---|
| Luis Eduardo Barbosa de Menezes Junior | 1 — Regras e classificação | `domain/prioridade.py`, `docs/regras_eleitorais.md` | 1–2 | ~1 min 40 | Proposta — confirmar |
| Ricardo Henrique da Rocha Silva | 2 — Heap e políticas | `domain/fila.py`, `domain/politicas.py`, `application/didatica.py` | 5 | ~1 min 40 | Proposta — confirmar |
| Murilo Ribeiro de Lima | 3 — Motor de eventos | `application/motor.py`, `eventos.py` | 3–4 | ~1 min 40 | Proposta — confirmar |
| Murilo Ribeiro de Lima *(acumula)* | 4 — Incidentes e invariantes | `motor.py` (incidentes), `domain/secao.py`, `recursos.py` | — (sem bloco no deck web) | ~1 min 40 | **(a confirmar)** — sem base no deck web |
| Pedro Henrique Martins Mattos Paranhos Barreiros | 5 — Auditoria SQL | `infrastructure/*`, `application/auditoria.py`, `sql/schema.sql` | 6–7 | ~1 min 40 | Proposta — confirmar |
| Brunno Otavyo de Jesus Aguiar | 6 — Interface, explicações e cena | `ui/*`, `application/explicacao.py`, `cena.py`, `assets/cena8bit/cena.js` | 8–9 | ~1 min 40 | Proposta — confirmar |

**Sobreposição conhecida:** a pergunta "por que incluir quem ainda espera nas métricas?" está listada
na Área 6 (Brunno), mas é Pedro Henrique quem já responde isso no deck web ("quem **ainda está
esperando** entra na estatística, com a espera observada até agora"). Combinar no ensaio quem assume
essa pergunta — os dois devem saber a resposta.

---

## Perguntas prováveis por área

Todas as perguntas abaixo vêm da seção 4 de [`docs/roteiro_apresentacao.md`](roteiro_apresentacao.md);
as respostas são as "Respostas-chave" que o mesmo roteiro já documenta. Nada aqui é conteúdo novo —
**com uma exceção declarada: a Área 4**, para a qual o roteiro não tem respostas-chave e as respostas
foram escritas a partir do código, com a indicação de arquivo e teste em cada item.

### Área 1 — Regras e classificação (Luis Eduardo)

- Por que 80 anos exatos não é "mais de 80"?
- Por que não há ordem entre gestante e PcD?
- O que acontece com o doador com 121 dias? E com o acompanhante de um candidato?

Apoio: "mais de 80 anos" tem três leituras possíveis; em vez de escolher uma no escuro, dá para
simular as três e a escolha fica registrada na auditoria.

### Área 2 — Heap e políticas (Ricardo Henrique)

- Complexidade de inserir e extrair?
- Por que o array não é a ordem de atendimento?
- Por que o aging exige `reconstruir`? Por que as cotas são O(n)?

Respostas-chave do roteiro:

- **Inserir/extrair na heap**: O(log n), porque o elemento sobe ou desce no máximo a altura da
  árvore, ⌊log₂ n⌋. Uma lista ordenada custaria O(n) para inserir; uma lista comum, O(n) para achar
  o menor.
- **Array × ordem de atendimento**: a heap só garante que cada pai tem chave ≤ filhos (índices 2i+1
  e 2i+2). A ordem completa é uma cópia ordenada, O(n log n), feita só para exibir (visão 3).
- **Aging**: a chave depende do tempo; a heap só reorganiza em push/pop. Recalcular e aplicar
  `heapify` custa O(n) por chamada, aceitável para algumas centenas de pessoas.
- **Aging e cotas são legais?** Não. São hipóteses de laboratório para discutir starvation; a
  interface marca em laranja e escreve "sem validade eleitoral" sempre que estão ativas.

### Área 3 — Motor de eventos (Murilo)

- Diferença entre agenda e fila?
- Onde a prioridade é aplicada?
- Por que não há preempção? Como a velocidade não altera o resultado?

Respostas-chave do roteiro:

- **Agenda × fila**: são duas heaps diferentes. A agenda ordena *eventos* por (instante, tipo, seq) e
  decide quando algo acontece; a fila ordena *pessoas* pela chave da política e decide quem é chamado.
- **Não preempção**: interromper quem já está votando violaria o sigilo e o fluxo da norma, e só
  deslocaria a espera.

### Área 4 — Incidentes e invariantes (Murilo, acumulada — a confirmar)

- O que impede duas pessoas na urna?
- Por que a boca de urna não para a urna?
- O que acontece com a fila no encerramento?

O roteiro canônico **não** traz "respostas-chave" prontas para esta área — o deck web não tem bloco
sobre esses temas. As respostas abaixo são, por isso, a **única exceção** à regra "nada aqui é
conteúdo novo": foram escritas diretamente a partir do código (`application/motor.py` na parte de
incidentes, `domain/secao.py`, `domain/recursos.py`, `application/config.py`,
`application/eventos.py`) e cada uma indica onde é verificável. A **atribuição** desta área segue
**(a confirmar)**; só o conteúdo deixou de ser uma lacuna.

Apoio visual na demonstração: 2º clique (boca de urna e polícia acionada), 10º clique (discussão na
fila, polícia requisitada à porta) e 15º clique (falha de urna programada, com a indisponibilidade
aparecendo em *Resultados → Métricas e SLA*).

**Quais são os incidentes de verdade?** São os 13 do dicionário `TIPOS_INCIDENTE`
(`application/motor.py`), que é a mesma lista usada no teste parametrizado
`test_incidentes_manuais_nao_quebram_invariantes`: `grupo`, `aumento_movimento`, `secao_errada`,
`problema_documento`, `falha_biometria`, `auxilio`, `votacao_demorada`, `celular`, `impugnacao`,
`falha_urna`, `discussao`, `boca_de_urna` e `encerramento`. Eles não são todos da mesma natureza, e
vale dizer isso na banca: sete deles (`secao_errada` a `impugnacao`) são **ocorrências individuais** —
disparar manualmente apenas insere uma pessoa com aquela condição, pelo mapa `_OCORRENCIA_MANUAL`;
`grupo` e `aumento_movimento` só criam chegadas; `falha_urna`, `discussao` e `boca_de_urna` são
**incidentes de cena com etapas agendadas**; e `encerramento` é o único que vira um tipo de evento
próprio (`TipoEvento.ENCERRAMENTO`).

Respostas-chave (verificáveis no código):

- **O que impede duas pessoas na mesma urna?** Duas travas independentes. A primeira é o próprio
  recurso: `Urna` herda `RecursoAtendimento` (`domain/recursos.py`), que tem capacidade 1 — o método
  `reservar` levanta **`ErroRecurso`** ("já ocupado por …") se já houver ocupante, e também se a urna
  estiver interrompida; `liberar` levanta `ErroRecurso` se quem libera não é o ocupante. A segunda é a
  auditoria de estado: `SecaoEleitoral.verificar_invariantes` (`domain/secao.py`) levanta
  **`InvarianteViolada`** se houver mais de uma pessoa em `HABILITACAO`/`VOTANDO`, se a urna não
  registrar quem está votando, ou se a urna estiver ocupada sem ninguém votando. Essa verificação roda
  no fim de **todo** evento, em `_processar_proximo` (`application/motor.py`). Comprova:
  `test_invariantes_e_ninguem_duplicado`, que roda todos os cenários e políticas e exige
  `votando_simultaneo == 1`.
- **Por que duas travas, se uma já bastaria?** Porque elas pegam erros diferentes. `ErroRecurso`
  acusa quem chamou `reservar` errado; `InvarianteViolada` acusa um estado impossível, mesmo que
  nenhuma chamada individual tenha sido ilegal (por exemplo, pessoa em `VOTANDO` e urna livre).
  Honestidade: não há teste que afirme diretamente o `raise ErroRecurso` de reserva dupla — ele é
  verificado **indiretamente**, porque qualquer tentativa durante a suíte derrubaria os testes.
- **O que acontece com a fila quando a urna falha?** A fila **não é esvaziada nem reordenada**: ela só
  para de andar. `_inc_falha_urna` chama `urna.interromper(...)`, e um recurso interrompido deixa de
  ser `livre`, então `_tentar_urna` passa a devolver `False` e ninguém é habilitado. Quem já está
  votando **não é expulso** — a docstring de `RecursoAtendimento` diz isso, e é por isso que, se a
  urna estiver ocupada no instante da falha, o incidente fica guardado em `falha_urna_pendente` e só
  começa depois do `FIM_VOTACAO`, via `_falha_pendente`. Em paralelo, `_ocupar_presidente` interrompe
  o **posto de identificação** enquanto a Presidência religa a urna (art. 147, caput), salvo se a
  mitigação `designar_substituto` estiver ligada (art. 126, caput) — aí um mesário segue identificando.
  Comprova: `test_falha_de_urna_interrompe_e_restabelece_sem_voto_simultaneo`, que afirma
  `urna.ocupante is None` sempre que a urna está interrompida.
- **E se religar não resolve?** `_etapa_urna_religada` lê o parâmetro `persiste`: se resolve, a urna é
  restabelecida; se persiste, o motivo passa a "aguardando equipe técnica" (art. 147, § 1º), um
  personagem técnico entra na cena, `_etapa_tecnico_chega` troca a urna por uma de contingência
  (art. 147, § 1º, II; lacres do § 2º) e `_etapa_urna_restabelecida` marca `urna.em_contingencia`.
  O mesmo teste acima exige `em_contingencia` no fim do cenário `falha_urna`. **Limite declarado:**
  o código não modela falha **no meio** do voto — isso está escrito como simplificação no próprio
  `_inc_falha_urna`.
- **Por que a boca de urna não para a urna?** Porque ela não toca em nenhum recurso. `_inc_boca_de_urna`
  só mexe em `secao.apoio` (personagens de cena) e agenda etapas; não há `interromper` em urna nem no
  posto. E há dois casos distintos: manifestação individual e silenciosa é **permitida** (só
  observação) e tentativa de influenciar eleitores é **suspeita** — comunica-se a Presidência, aciona-se
  a polícia para avaliar, e o desfecho é sair do local ou ser conduzido à autoridade competente, **sem
  declaração de culpa nem prisão automática**. Base: regra R25 de
  [`docs/regras_eleitorais.md`](regras_eleitorais.md) (nota do TSE sobre boca de urna, Lei nº 9.504/1997);
  a polícia só aparece requisitada (art. 126, VIII; art. 181, § 1º) e não circula pela seção
  (art. 181, caput; art. 182). Comprova:
  `test_boca_de_urna_nao_interrompe_urna_nem_prende_automaticamente`, que verifica que a urna nunca
  está interrompida enquanto há manifestante e que as palavras "prisão"/"preso" não aparecem no log.
- **Como se dá o encerramento e o que acontece com quem está na fila?** `_ev_encerramento` faz três
  coisas: marca `recebendo_eleitores = False` e `encerrado = True`; percorre a ordem efetiva da fila e
  dá senha `n - posição`, de modo que **a última pessoa da fila recebe a senha 1**; e reconstrói a heap
  com a chave `(-senha,)`. Como a heap é de mínimo, a chamada passa a ser por **ordem decrescente de
  senha** (art. 160, §§ 2º–3º) — o que, na prática, **congela** a ordem que a fila tinha no instante do
  encerramento: a política de prioridade deixa de ser consultada (`_tentar_admitir` entra no ramo
  `regra = "senha"` e não chama `ao_atender`). Quem chega depois **não é admitido**: vira estado
  `NAO_ADMITIDO` com o registro `CHEGADA_NAO_ADMITIDA`. Comprova:
  `test_encerramento_distribui_senhas_e_recusa_quem_chega_depois`. Caso de borda também testado: quem
  saiu para buscar documento (art. 131) e não voltou antes do encerramento é `ENCAMINHADO` —
  `test_documento_sem_retorno_ate_o_encerramento_vira_encaminhado`.
- **Qual é a diferença entre a agenda e a fila, no que toca a incidentes?** Incidente é coisa da
  **agenda**, nunca da fila. Um incidente entra como `TipoEvento.INCIDENTE` e seus desdobramentos como
  `TipoEvento.ETAPA_INCIDENTE` (`application/eventos.py`), agendados pelo auxiliar `_etapa`; a fila de
  pessoas continua ordenada pela chave da política. Um incidente muda o **estado dos recursos** (urna
  ou posto interrompidos, Presidente ocupado) e assim muda *quando* a fila anda — mas não mexe nas
  chaves. O caso da discussão é o exemplo didático: `_inc_discussao` registra explicitamente que a
  chave na heap **não muda** (posição por regra, não por insistência). A **única** exceção é o
  encerramento, que é justamente o evento que reescreve as chaves da fila (`reconstruir` com a senha).

### Área 5 — Auditoria SQL (Pedro Henrique)

- Como funciona o rollback?
- Por que consultas parametrizadas?
- Como evitar duplicação em reruns?
- Qual é o limite do hash encadeado?

Respostas-chave do roteiro:

- **Hash encadeado**: detecta adulteração pontual; não impede a reescrita total por quem controla o
  banco (a âncora externa, baixada na aba Auditoria, fecha esse caso).

### Área 6 — Interface, explicações e cena (Brunno Otavyo)

- Como garantir que a explicação não inventa nada?
- Por que incluir quem ainda espera nas métricas?
- Como a animação garante que não decide nada?

Respostas-chave do roteiro:

- **A explicação é real?** Sim. `explicacao.py` só lê `motor.estado.ultima_chamada`, gravado no mesmo
  método que retira a pessoa da heap (`_tentar_admitir`). O teste
  `test_ultima_chamada_corresponde_ao_registro_de_auditoria` confere, nas três políticas, que a
  pessoa, a chave e os ultrapassados batem com o registro SQL `SAIDA_FILA`.
- **Censura nas métricas**: quem ainda espera tem espera ≥ espera observada; excluí-lo esconde o pior
  caso, justamente o de starvation.

---

## Pendências abertas

1. **Confirmação das cinco atribuições herdadas** — ninguém confirmou nada ainda.
2. **Área 4 (Incidentes e invariantes)** — não tem base no deck web; **decidir quem assume** (proposta:
   Murilo acumulando; plano B: Ricardo Henrique). As respostas-chave da área **já estão escritas**
   (seção "Perguntas prováveis por área", derivadas do código, com arquivo e teste em cada item); o que
   continua pendente é só a **atribuição**.
3. **Papel do Brunno nos 7 minutos de demonstração** — proposta de operar o teclado e a contingência,
   ainda a confirmar.
4. **Quem opera o teclado durante o slide 5** — pendência já registrada em
   [`presentation/roteiro.md`](../presentation/roteiro.md): *"quem opera o teclado durante o slide 5
   (sugestão: a pessoa que **não** está falando, para o apresentador manter as mãos livres). Decidir
   no ensaio."*
5. **Sobreposição da pergunta sobre métricas** entre as Áreas 5 e 6 (ver acima).
