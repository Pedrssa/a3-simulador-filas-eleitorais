*SEÇÃO 8-BIT — A3 · 16 slides*
Abrir `presentation/index.html`. Tecla *N* mostra a fala do slide, *S* o sumário, *F* tela cheia.
As falas abaixo são as mesmas que já mandei no grupo. O que mudou foi só o deck, que agora acompanha elas slide a slide.
Nos slides *10, 11 e 12* o slide não repete o conteúdo: ele só diz onde mostrar no simulador.

---

*LUIS EDUARDO — slides 1, 2 e 3*

*Slide 1 — Capa*
"Olá, pessoal. Somos Luis Eduardo, Murilo, Ricardo Henrique, Pedro Henrique e Brunno Otavyo. Nosso projeto é a Seção 8-Bit, um simulador acadêmico de filas de prioridade em uma seção eleitoral. Usamos personagens fictícios e simulamos apenas o atendimento."

*Slide 2 — O problema da fila*
"Em uma fila comum, quem chega primeiro é chamado primeiro. Na situação que a gente simulou, algumas pessoas têm preferência. Se continuarem chegando pessoas com prioridade, quem está no grupo comum pode ser adiado várias vezes. Esse problema é chamado de starvation."

*Slide 3 — Níveis e ordem de atendimento*
"O sistema compara primeiro o nível de prioridade. Dentro do mesmo nível, vale o horário de chegada. Se o horário empatar, a sequência de entrada desempata. É assim que uma pessoa com mais de 80 anos pode chegar depois e ser chamada antes."
_(apontar a tabela dos 4 níveis e o exemplo Ana / Bruno / Davi)_ → *passa pro Ricardo*

---

*RICARDO HENRIQUE — slides 4 e 5*

*Slide 4 — Heap binária*
"A gente usou uma heap binária para organizar a fila. Nela, cada pai tem uma chave menor ou igual à dos filhos. Isso garante que a pessoa com a melhor prioridade fique na raiz, pronta para ser chamada."
_(apontar a raiz, o Davi, e uma dupla pai/filho)_

*Slide 5 — Inserção na heap*
"Vou adicionar o Davi, que tem mais de 80 anos. Ele entra no fim do array e vai subindo enquanto tem prioridade sobre quem está acima. Quando chega à raiz, vira o próximo da fila. Inserir ou retirar a raiz custa O de log n, porque o ajuste percorre no máximo a altura da árvore."
_(fazer ao vivo: digitar *8*, *5*, Confirmar. Apontar o array interno mudando. Esse painel é ilustração — o simulador é no slide 13)_ → *passa pro Murilo*

---

*MURILO — slides 6, 7 e 8*

*Slide 6 — Arquitetura*
"O domínio guarda as regras de atendimento. O motor em Python controla o tempo e executa os eventos. A interface mostra o que aconteceu, e o banco guarda o histórico para conferência."
_(clicar nos blocos Domínio, MotorSimulação, Interface e SQLite enquanto fala)_

*Slide 7 — Duas heaps*
"A agenda de eventos indica quando algo acontece, como uma chegada ou a liberação de um posto. A fila de prioridade indica quem será chamado quando o posto estiver livre. Se alguém com prioridade chega enquanto a urna está ocupada, a pessoa que já está votando termina normalmente."

*Slide 8 — Retorno com documento*
"Se uma pessoa chega sem o documento necessário, ela pode sair para buscá-lo. Quando volta, mantém o grupo de prioridade e entra no fim desse grupo."
_(o slide já abre na etapa 4, Identificação)_ → *passa pro Pedro*

---

*PEDRO HENRIQUE — slides 9, 10, 11 e 12*

*Slide 9 — Starvation e políticas*
"Para estudar a espera prolongada, testamos duas políticas. O aging aumenta a prioridade conforme o tempo de espera. As cotas reservam oportunidades de atendimento para grupos que seriam adiados. As duas são experimentos do simulador, sem validade eleitoral."

*Slide 10 — Comparação dos resultados* ⟶ *MOSTRAR NO SIMULADOR*
"Usamos as mesmas chegadas para comparar as políticas. Na simulação de referência, a espera máxima do grupo comum chegou a 109 minutos com prioridade estrita e caiu para cerca de 85 com aging. Ao mesmo tempo, aumentou a espera dos grupos preferenciais."
📍 *Visão 4 · Resultados → aba Starvation e políticas → botão Rodar comparação.* A tabela do slide é só referência, se o app não abrir.

*Slide 11 — Espera observada* ⟶ *MOSTRAR NO SIMULADOR*
"A gente mede também o tempo de quem ainda está na fila. Se uma pessoa já esperou 40 minutos e ainda não foi chamada, esses 40 minutos entram como a espera observada até aquele ponto."
📍 *Visão 2 · Ao vivo → painel Quem está esperando.* Apontar alguém que ainda não foi chamado e ler o tempo.

*Slide 12 — Auditoria SQL* ⟶ *MOSTRAR NO SIMULADOR*
"Cada entrada e saída vira um registro em SQL. Dá para consultar quem foi chamado, qual chave foi usada e quem ficou esperando. Os registros são ligados por hashes, o que ajuda a identificar alterações no histórico."
📍 *Visão 4 · Resultados → aba Auditoria SQL.* Mostrar uma linha SAIDA_FILA, depois Verificar cadeia de hash e Validar importação. → *passa pro Murilo*

---

*SLIDE 13 — DEMONSTRAÇÃO AO VIVO*
Antes: `streamlit run app.py` → *http://localhost:8501*, F11, Modo apresentação ligado, *⟳ Recomeçar demo*.

*Murilo:* "No primeiro clique, o Ubiratã é chamado. No nono, a Iara passa à frente porque tem mais de 80 anos. No décimo segundo, a Xênia, que tem mobilidade reduzida, é chamada antes de uma doadora. A justificativa aparece no cartão."

*Ricardo Henrique:* "Na aba Algoritmo, à esquerda está o array interno da heap. À direita está a cópia ordenada que mostra a sequência de atendimento. Na aba Código em execução, dá para ver a chave usada na seleção."

*Pedro Henrique:* "Na aba Resultados, vou rodar a comparação com a mesma carga. Depois, na Auditoria, vou verificar a cadeia de hashes e validar a importação do histórico em um banco vazio."

⚠️ Pergunta da banca no meio dos cliques: anotar e responder no slide 16.
*Voltar ao deck, slide 14.* → *passa pro Brunno*

---

*BRUNNO OTAVYO — slides 14, 15 e 16*

*Slide 14 — Testes*
"Um dos testes confere se a pessoa chamada, a chave e a justificativa exibidas na tela correspondem ao registro gravado no banco. Com o mesmo cenário e a mesma semente, a demonstração também repete a sequência de eventos."

*Slide 15 — Limites do projeto*
"O projeto simula uma única urna e usa dados fictícios. Um desafio foi o aging: como a prioridade muda com o tempo, precisamos recalcular as chaves e reconstruir a heap antes da seleção. Também usamos o estado de sessão e uma restrição no banco para evitar registros duplicados quando o Streamlit reexecuta o código."

*Slide 16 — Arguição individual*
"Agora cada integrante pode explicar sua parte do projeto e mostrar onde ela funciona no código."
• Luis Eduardo — regras e classificação
• Ricardo Henrique — heap e políticas
• Murilo — motor de eventos
• Pedro Henrique — auditoria SQL
• Brunno Otavyo — interface, explicações e testes

---

*SE DER RUIM*
• Streamlit não abre → slides 10 e 12 têm a tabela e a captura de reserva; `python scripts/gerar_exemplos.py` imprime a comparação.
• Clicou demais na demo → *⟳ Recomeçar demo* e repetir: mesma seed, mesmo resultado.
• Ilustração do slide 5 embolou → *Reiniciar demonstração* volta às 3 pessoas iniciais.
• Projetor ruim → F para tela cheia, zoom do navegador em 90%.
