"""Gera docs/relatorio_tecnico.docx a partir de docs/relatorio_tecnico.md.

Uso: python scripts/gerar_relatorio.py [docs/relatorio_tecnico.md] [docs/relatorio_tecnico.docx]
(requer python-docx). O .docx e apenas a renderizacao do Markdown: nenhum texto e inventado aqui.
"""
import re
import sys
from datetime import date

from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Pt, RGBColor, Cm

AZUL = RGBColor(0x24, 0x3B, 0x80)
origem = sys.argv[1] if len(sys.argv) > 1 else "docs/relatorio_tecnico.md"
destino = sys.argv[2] if len(sys.argv) > 2 else "docs/relatorio_tecnico.docx"

linhas = open(origem, encoding="utf-8").read().replace("\r\n", "\n").split("\n")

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


def hiperlink(p, texto, url):
    rid = p.part.relate_to(
        url, "http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink",
        is_external=True)
    link = OxmlElement("w:hyperlink")
    link.set(qn("r:id"), rid)
    run = OxmlElement("w:r")
    rpr = OxmlElement("w:rPr")
    cor = OxmlElement("w:color")
    cor.set(qn("w:val"), "243B80")
    sub = OxmlElement("w:u")
    sub.set(qn("w:val"), "single")
    rpr.append(cor)
    rpr.append(sub)
    run.append(rpr)
    t = OxmlElement("w:t")
    t.text = texto
    run.append(t)
    link.append(run)
    p._p.append(link)


# ------------------------------------------------------- marcacao inline
INLINE = re.compile(
    r"`([^`]+)`"                      # codigo
    r"|\*\*([^*]+)\*\*"               # negrito
    r"|(?<!\*)\*([^*\n]+)\*(?!\*)"    # italico
    r"|\[([^\]]+)\]\(([^)]+)\)"       # link markdown
    r"|<(https?://[^>]+)>"            # autolink
)


def inline(p, texto, **estilo):
    pos = 0
    for m in INLINE.finditer(texto):
        if m.start() > pos:
            marcar(p, texto[pos:m.start()], **estilo)
        codigo, negrito, italico, rotulo, alvo, url = m.groups()
        if codigo is not None:
            marcar(p, codigo, mono=True, **estilo)
        elif negrito is not None:
            marcar(p, negrito, negrito=True, **estilo)
        elif italico is not None:
            marcar(p, italico, italico=True, **estilo)
        elif rotulo is not None:
            hiperlink(p, rotulo, alvo)
        else:
            hiperlink(p, url, url)
        pos = m.end()
    if pos < len(texto):
        marcar(p, texto[pos:], **estilo)
    return p


def marcar(p, texto, negrito=False, italico=False, mono=False, tam=None):
    r = p.add_run(texto)
    r.bold = negrito
    r.italic = italico
    if mono:
        r.font.name = "Consolas"
        r.font.size = Pt(9.5)
    if tam:
        r.font.size = Pt(tam)
    return r


def tabela(cabecalho, linhas_tab):
    t = doc.add_table(rows=1, cols=len(cabecalho))
    t.style = "Table Grid"
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    for i, h in enumerate(cabecalho):
        c = t.rows[0].cells[i]
        c.text = ""
        inline(c.paragraphs[0], h, negrito=True, tam=9.5)
        for r in c.paragraphs[0].runs:
            r.bold = True
            r.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
        sombrear(c, "243B80")
    for n, linha in enumerate(linhas_tab):
        cells = t.add_row().cells
        for i, v in enumerate(linha[:len(cabecalho)]):
            cells[i].text = ""
            inline(cells[i].paragraphs[0], v, tam=9.5)
            if n % 2:
                sombrear(cells[i], "F2F0EA")
    doc.add_paragraph()
    return t


def celulas(linha):
    return [c.strip() for c in linha.strip().strip("|").split("|")]


def separador(linha):
    return bool(re.fullmatch(r"\|[\s:|-]+\|", linha.strip()))


# ------------------------------------------------------- leitura do Markdown
titulo = next(l[2:].strip() for l in linhas if l.startswith("# "))
# o subtitulo (enunciado da disciplina) vai para a capa e nao se repete no corpo
pular = {next(n for n, l in enumerate(linhas) if l.startswith("# "))}
ini = next(n for n, l in enumerate(linhas[:6]) if l.startswith("*") and not l.startswith("**"))
fim = ini
while not linhas[fim].rstrip().endswith("*"):
    fim += 1
pular.update(range(ini, fim + 1))
subtitulo = " ".join(l.strip() for l in linhas[ini:fim + 1]).strip("*").strip()

secoes = [l[3:].strip() for l in linhas if l.startswith("## ")]
integrantes = []
for l in linhas:
    if l.startswith("|") and not separador(l):
        cs = celulas(l)
        if len(cs) == 2 and re.fullmatch(r"\d{10,11}", cs[1]):
            integrantes.append(cs)

# ------------------------------------------------------- capa
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
marcar(p, titulo, negrito=True, tam=20).font.color.rgb = AZUL
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
marcar(p, "A3 — Programação de Soluções Computacionais", tam=13)
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
inline(p, subtitulo, italico=True)
doc.add_paragraph()
tabela(["Integrante", "RA"], integrantes)
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
marcar(p, date.today().strftime("%d/%m/%Y"))

# ------------------------------------------------------- sumario
doc.add_page_break()
doc.add_heading("Sumário", 1)
for s in secoes:
    doc.add_paragraph(s, style="List Number")
doc.add_page_break()

# ------------------------------------------------------- corpo
i = 0
total = len(linhas)
tabelas = []
while i < total:
    linha = linhas[i]
    nua = linha.strip()
    if i in pular or not nua:
        i += 1
        continue
    if linha.startswith("### "):
        doc.add_heading(linha[4:].strip(), 2)
        i += 1
        continue
    if linha.startswith("## "):
        doc.add_heading(linha[3:].strip(), 1)
        i += 1
        continue
    if nua.startswith("```"):
        i += 1
        bloco = []
        while i < total and not linhas[i].strip().startswith("```"):
            bloco.append(linhas[i])
            i += 1
        i += 1
        p = doc.add_paragraph()
        p.paragraph_format.space_after = Pt(6)
        for n, l in enumerate(bloco):
            if n:
                p.runs[-1].add_break()
            marcar(p, l, mono=True)
        continue
    if linha.startswith("|"):
        bruto = []
        while i < total and linhas[i].startswith("|"):
            if not separador(linhas[i]):
                bruto.append(celulas(linhas[i]))
            i += 1
        if bruto:
            tabelas.append(tabela(bruto[0], bruto[1:]))
        continue
    m = re.match(r"(\d+)\.\s+(.*)", nua) if not nua.startswith("- ") else None
    if nua.startswith("- ") or m:
        estilo = "List Bullet" if nua.startswith("- ") else "List Number"
        texto = nua[2:] if nua.startswith("- ") else m.group(2)
        i += 1
        while i < total and linhas[i].startswith("  ") and linhas[i].strip():
            texto += " " + linhas[i].strip()
            i += 1
        inline(doc.add_paragraph(style=estilo), texto)
        continue
    texto = nua
    i += 1
    while i < total and linhas[i].strip() and not re.match(
            r"(#|\||```|- |\d+\.\s)", linhas[i].strip()):
        texto += " " + linhas[i].strip()
        i += 1
    inline(doc.add_paragraph(), texto)

doc.save(destino)
print("ok", destino, "| secoes:", len(secoes), "| tabelas:", len(tabelas) + 1)
