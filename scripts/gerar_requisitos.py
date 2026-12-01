"""Gera docs/especificacao_requisitos.docx. Uso: python scripts/gerar_requisitos.py docs/especificacao_requisitos.docx (requer python-docx)."""
import sys
from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Pt, RGBColor, Cm

AZUL = RGBColor(0x24, 0x3B, 0x80)
destino = sys.argv[1]

doc = Document()
for s in doc.sections:
    s.left_margin = s.right_margin = Cm(2.2)
    s.top_margin = s.bottom_margin = Cm(2)
base = doc.styles["Normal"]
base.font.name = "Calibri"
base.font.size = Pt(10.5)
for nivel, tam in ((1, 15), (2, 12.5)):
    st = doc.styles[f"Heading {nivel}"]
    st.font.name = "Calibri"
    st.font.size = Pt(tam)
    st.font.color.rgb = AZUL


def sombrear(celula, cor):
    tc = celula._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), cor)
    tc.append(shd)


def tabela(cabecalho, linhas, larguras):
    t = doc.add_table(rows=1, cols=len(cabecalho))
    t.style = "Table Grid"
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    for i, h in enumerate(cabecalho):
        c = t.rows[0].cells[i]
        c.text = ""
        r = c.paragraphs[0].add_run(h)
        r.bold = True
        r.font.size = Pt(9.5)
        r.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
        sombrear(c, "243B80")
    for n, linha in enumerate(linhas):
        cells = t.add_row().cells
        for i, v in enumerate(linha):
            cells[i].text = ""
            r = cells[i].paragraphs[0].add_run(v)
            r.font.size = Pt(9.5)
            if n % 2:
                sombrear(cells[i], "F2F0EA")
    for linha in t.rows:
        for i, w in enumerate(larguras):
            linha.cells[i].width = Cm(w)
    doc.add_paragraph()


def para(texto, negrito_ini=None):
    p = doc.add_paragraph()
    if negrito_ini:
        p.add_run(negrito_ini).bold = True
    p.add_run(texto)
    return p


# ------------------------------------------------------------------ capa
t = doc.add_paragraph()
t.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = t.add_run("Especificação de Requisitos de Software")
r.bold = True
r.font.size = Pt(20)
r.font.color.rgb = AZUL
t = doc.add_paragraph()
t.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = t.add_run("SEÇÃO 8-BIT: Simulador de Filas de Prioridade numa Seção Eleitoral")
r.font.size = Pt(13)
t = doc.add_paragraph()
t.alignment = WD_ALIGN_PARAGRAPH.CENTER
t.add_run("A3 · Programação de Soluções Computacionais · versão 1.0 · 30/11/2026").italic = True

tabela(["Integrante", "RA"], [
    ["Brunno Otavyo de Jesus Aguiar", "12725192794"],
    ["Luis Eduardo Barbosa de Menezes Junior", "12723122413"],
    ["Murilo Ribeiro de Lima", "12723130019"],
    ["Pedro Henrique Martins Mattos Paranhos Barreiros", "1272319265"],
    ["Ricardo Henrique da Rocha Silva", "12723114666"],
], [11, 4])
para("Repositório: https://github.com/Pedrssa/a3-simulador-filas-eleitorais · "
     "Aplicação publicada: https://secao8bit-filas.streamlit.app")

# ------------------------------------------------------------------ 1
doc.add_heading("1. Introdução", 1)
doc.add_heading("1.1 Propósito", 2)
para("Este documento especifica o que o SEÇÃO 8-BIT deve fazer (requisitos funcionais), com que qualidade "
     "(requisitos não funcionais) e sob quais regras de negócio. Serve de referência para o desenvolvimento, "
     "os testes automatizados e a avaliação do projeto.")
doc.add_heading("1.2 Escopo", 2)
para("O sistema simula a fila de uma seção eleitoral brasileira com uma única urna. Algumas pessoas têm "
     "preferência legal (Res. TSE nº 23.751/2026, art. 129) e passam à frente; isso pode fazer quem não tem "
     "preferência esperar indefinidamente (starvation). O sistema implementa a fila de prioridade com uma heap "
     "binária, mede a espera e o cumprimento de metas (SLA), compara políticas de atendimento e registra cada "
     "decisão em auditoria SQL.")
para("votos e escolhas do eleitor, CPF, título, biometria real, apuração e qualquer integração "
     "com sistemas da Justiça Eleitoral. Todos os dados são fictícios.", "Fora do escopo: ")
doc.add_heading("1.3 Definições", 2)
tabela(["Termo", "Significado"], [
    ["Heap binária", "Árvore em array em que cada pai tem chave menor ou igual à dos filhos; insere e extrai em O(log n)."],
    ["Chave de atendimento", "Tupla (nível de prioridade, instante de chegada, sequência) que ordena a fila."],
    ["Starvation (inanição)", "Espera indefinida de quem tem menor prioridade enquanto chegam pessoas com prioridade maior."],
    ["SLA", "Meta de espera tolerada por grupo (hipótese do cenário, não prazo legal)."],
    ["Aging / Cotas", "Políticas de laboratório contra starvation; não são procedimento eleitoral."],
    ["Seed", "Semente aleatória: a mesma seed gera exatamente a mesma simulação."],
], [4, 12])

# ------------------------------------------------------------------ 2
doc.add_heading("2. Descrição geral", 1)
doc.add_heading("2.1 Usuários", 2)
tabela(["Usuário", "Necessidade"], [
    ["Estudante / avaliador", "Entender como a heap decide quem vai primeiro e conferir o custo dessa decisão."],
    ["Apresentador da equipe", "Conduzir a demonstração ao vivo com um cenário reproduzível."],
    ["Auditor", "Verificar, pelo registro SQL, que a ordem mostrada foi a ordem aplicada."],
], [4.5, 11.5])
doc.add_heading("2.2 Restrições", 2)
for item in ("Linguagem Python 3 com Programação Orientada a Objetos (exigência do enunciado da A3).",
             "Interface web em Streamlit; persistência em SQLite; scripts SQL legíveis e executáveis.",
             "Nenhum dado pessoal real e nenhum dado de voto.",
             "Regras eleitorais aplicadas pela leitura literal da norma, sem criar precedências que ela não cria."):
    doc.add_paragraph(item, style="List Bullet")
doc.add_heading("2.3 Premissas", 2)
para("Durações de atendimento, taxas de chegada, probabilidades de ocorrências e metas de SLA são hipóteses "
     "acadêmicas, configuráveis por cenário e calibráveis com tempos medidos.")

# ------------------------------------------------------------------ 3
doc.add_heading("3. Requisitos funcionais", 1)
tabela(["ID", "Requisito", "Prioridade"], [
    ["RF01", "Gerar a chegada de eleitores fictícios por cenário e seed (fluxos de Poisson, ondas e grupos).", "Alta"],
    ["RF02", "Classificar cada eleitor pelo art. 129: mais de 80 anos, preferencial (incisos I–XIV), doador com comprovante de até 120 dias ou comum, registrando o fundamento.", "Alta"],
    ["RF03", "Manter a fila de espera numa heap binária com chave (nível, chegada, sequência) e desempate estável.", "Alta"],
    ["RF04", "Chamar o próximo eleitor quando a mesa libera, sem interromper quem já está votando (não preemptivo).", "Alta"],
    ["RF05", "Simular o atendimento em etapas: identificação (Presidente), habilitação com a urna reservada, cabine e comprovante.", "Alta"],
    ["RF06", "Simular ocorrências: falha de urna, problema de documento, seção errada, biometria, celular, impugnação, discussão, boca de urna e encerramento às 17h com senhas.", "Média"],
    ["RF07", "Oferecer políticas de atendimento intercambiáveis: regra eleitoral (padrão) e, em modo laboratório, aging e cotas.", "Alta"],
    ["RF08", "Calcular métricas por grupo: espera média, máxima e p95, violações de SLA e starvation, incluindo quem ainda espera.", "Alta"],
    ["RF09", "Comparar as políticas sobre a mesma carga de chegadas.", "Média"],
    ["RF10", "Registrar em SQL cada entrada e saída da fila, com a chave, a posição efetiva e o estado da fila, numa transação com rollback.", "Alta"],
    ["RF11", "Encadear os registros por hash SHA-256, verificar a cadeia e exportar uma âncora externa do último hash.", "Média"],
    ["RF12", "Exportar schema.sql, logs.sql e métricas em CSV, e validar a reimportação num banco vazio.", "Alta"],
    ["RF13", "Exibir a seção em tempo real: cena animada, fila na ordem efetiva, selo do próximo chamado e explicação de cada chamada.", "Alta"],
    ["RF14", "Mostrar a heap por dentro: array interno, ordem de atendimento e laboratório de inserção e extração.", "Média"],
    ["RF15", "Permitir ao usuário iniciar, pausar, avançar evento a evento ou até a próxima chamada, inserir eleitores e disparar incidentes.", "Alta"],
    ["RF16", "Prever o horário de chamada de quem está na fila simulando o restante do dia numa cópia do motor.", "Baixa"],
], [1.6, 12, 2.4])

# ------------------------------------------------------------------ 4
doc.add_heading("4. Requisitos não funcionais", 1)
tabela(["ID", "Categoria", "Requisito"], [
    ["RNF01", "Desempenho", "Inserir e extrair da fila em O(log n); consultar o próximo em O(1)."],
    ["RNF02", "Reprodutibilidade", "Mesma seed e cenário produzem o mesmo log, independentemente da velocidade da animação."],
    ["RNF03", "Confiabilidade", "Falha na gravação da auditoria desfaz o passo inteiro; nada fica gravado pela metade."],
    ["RNF04", "Integridade", "Restrição UNIQUE(execucao_id, seq) impede duplicação; consultas sempre parametrizadas."],
    ["RNF05", "Privacidade", "Nenhum dado real e nenhum registro da escolha de voto."],
    ["RNF06", "Manutenibilidade", "Arquitetura em camadas (MVC); o domínio não depende da interface nem do banco."],
    ["RNF07", "Testabilidade", "Suíte automatizada (pytest) cobrindo regras, heap, motor, auditoria e interface."],
    ["RNF08", "Usabilidade", "Explicações em linguagem simples; modo apresentação para projetor."],
    ["RNF09", "Acessibilidade", "Contraste WCAG AA, navegação por teclado com foco visível e texto alternativo na cena."],
    ["RNF10", "Portabilidade", "Executa com pip install -r requirements.txt e streamlit run app.py, e é publicado no Streamlit Cloud."],
], [1.8, 3.2, 11])

# ------------------------------------------------------------------ 5
doc.add_heading("5. Regras de negócio", 1)
tabela(["ID", "Regra", "Fonte"], [
    ["RN01", "Uma única urna por seção; mesa com Presidente, 1º e 2º mesários e secretário.", "Res. 23.751/2026, art. 9º"],
    ["RN02", "Pessoas com mais de 80 anos têm precedência sobre todas as demais.", "art. 129, § 3º"],
    ["RN03", "Os incisos I–XIV formam uma única classe preferencial; entre eles vale a ordem de chegada.", "art. 129, §§ 2º–3º"],
    ["RN04", "60 anos conta a partir do dia do aniversário (igual ou superior).", "art. 129, § 2º, VI"],
    ["RN05", "Doadores de sangue com comprovante de até 120 dias votam após os demais beneficiados.", "art. 129, § 5º"],
    ["RN06", "Com várias condições, vale a classe mais favorável; não se somam pontos.", "art. 129 (interpretação)"],
    ["RN07", "O acompanhante de titular dos incisos VI–XV herda a preferência.", "art. 129, § 4º"],
    ["RN08", "Às 17h encerra o recebimento: senhas a partir do último da fila, chamada em ordem decrescente.", "art. 160"],
    ["RN09", "Aging e cotas são hipóteses de laboratório, sem validade eleitoral.", "decisão do projeto"],
], [1.6, 10.4, 4])

# ------------------------------------------------------------------ 6
doc.add_heading("6. Rastreabilidade e critérios de aceite", 1)
para("Cada requisito tem código e teste correspondentes no repositório. Critérios gerais de aceite:")
for item in ("Todos os testes automatizados passam (python -m pytest -q).",
             "Para cada eleitor, número de entradas na fila = número de saídas (sem duplicação).",
             "A ordem mostrada na tela coincide com o registro SAIDA_FILA da auditoria.",
             "logs.sql reimportado num banco vazio reproduz os dados linha a linha, sem violar chaves estrangeiras.",
             "A explicação de cada chamada cita a regra aplicada (ex.: § 3º para quem tem mais de 80 anos)."):
    doc.add_paragraph(item, style="List Bullet")
para("Detalhamento completo: docs/regras_eleitorais.md (regras com fonte, código e teste), "
     "docs/matriz_requisitos.md (enunciado × evidências) e docs/testes.md (evidências de execução).")

doc.save(destino)
print("ok", destino)
