"""Build the TheoLogica submission files from paper.md.

Run:  python submission/build.py      (needs pandoc, python-docx, LibreOffice)
Word file: single-spaced, 12-point, italics, no author name or metadata, as the journal's checklist asks.
"""
import re, shutil, subprocess, sys
from pathlib import Path
from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "submission"
FONT = "Times New Roman"


def style(doc):
    for s in doc.styles:
        if s.type in (1, 2):
            s.font.name = FONT
            rpr = s.element.get_or_add_rPr()
            f = rpr.find(qn("w:rFonts"))
            for k in ("ascii", "hAnsi", "cs", "eastAsia"):
                f.set(qn("w:" + k), FONT)
            for k in ("asciiTheme", "hAnsiTheme", "cstheme", "eastAsiaTheme"):
                f.attrib.pop(qn("w:" + k), None)
            if s.font.color is not None and s.name != "Hyperlink":
                s.font.color.rgb = RGBColor(0, 0, 0)
    for s in doc.styles:
        if s.type == 1:
            s.font.size = Pt(16 if s.name == "Title" else 12)
            s.paragraph_format.line_spacing = 1.0
    for sec in doc.sections:
        sec.page_width, sec.page_height = Cm(21), Cm(29.7)
        sec.left_margin = sec.right_margin = sec.top_margin = sec.bottom_margin = Cm(2.54)


def field(par, code):
    for kind in ("begin", None, "end"):
        run = par.add_run()
        if kind:
            e = OxmlElement("w:fldChar"); e.set(qn("w:fldCharType"), kind)
        else:
            e = OxmlElement("w:instrText"); e.text = code
        run._r.append(e)


def number_equations(doc, numbers):
    """Put each numbered display equation in a borderless row: blank, equation, number."""
    paras = [p for p in doc.paragraphs if p._p.find(qn("m:oMathPara")) is not None]
    assert len(paras) == len(numbers), (len(paras), numbers)
    for p, n in zip(paras, numbers):
        if not n:
            continue
        t = doc.add_table(rows=1, cols=3)
        t.autofit = False
        p._p.addprevious(t._tbl)
        for c, w in zip(t.rows[0].cells, (1.2, 13.5, 1.2)):
            c.width, c.vertical_alignment = Cm(w), 1
        for g, w in zip(t._tbl.tblGrid.findall(qn("w:gridCol")), (1.2, 13.5, 1.2)):
            g.set(qn("w:w"), str(int(Cm(w).twips)))
        t.cell(0, 1)._tc.replace(t.cell(0, 1).paragraphs[0]._p, p._p)
        q = t.cell(0, 2).paragraphs[0]
        q.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        q.add_run(n)


def finish(path, numbered=True, equations=()):
    doc = Document(path)
    style(doc)
    data_tables = list(doc.tables)
    number_equations(doc, equations)
    refs = False
    for p in doc.paragraphs:
        if p.style.name.startswith("Heading"):
            refs = p.text.strip() == "References"
            p.paragraph_format.space_before, p.paragraph_format.space_after = Pt(12), Pt(6)
            p.paragraph_format.keep_with_next = True
            for run in p.runs:
                run.font.bold, run.font.italic = True, p.style.name != "Heading 1"
        elif refs:
            p.paragraph_format.left_indent, p.paragraph_format.first_line_indent = Cm(1), Cm(-1)
            p.paragraph_format.space_after = Pt(4)
        elif "Caption" in p.style.name:
            p.paragraph_format.keep_with_next = True
    for t in data_tables:
        t.alignment = 1
        t.autofit = False
        for row in t.rows:
            for c, w in zip(row.cells, (4.3, 1.6, 1.6, 1.6, 3.4, 3.4)):
                c.width = Cm(w)
        for g, w in zip(t._tbl.tblGrid.findall(qn('w:gridCol')), (4.3, 1.6, 1.6, 1.6, 3.4, 3.4)):
            g.set(qn('w:w'), str(int(Cm(w).twips)))
        pr = t._tbl.tblPr
        b = OxmlElement("w:tblBorders")
        for side in ("top", "bottom", "insideH"):
            e = OxmlElement("w:" + side)
            for k, v in (("val", "single"), ("sz", "4"), ("space", "0"), ("color", "000000")):
                e.set(qn("w:" + k), v)
            b.append(e)
        pr.append(b)
        for row in t.rows:
            for c in row.cells:
                for p in c.paragraphs:
                    p.paragraph_format.space_before = p.paragraph_format.space_after = Pt(3)
    if numbered:
        p = doc.sections[0].footer.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        field(p, "PAGE")
    c = doc.core_properties
    c.author = c.last_modified_by = c.comments = c.keywords = ""
    doc.save(path)


def pandoc(text, out, title=None):
    args = ["pandoc", "-f", "markdown-implicit_figures", "-o", str(out)]
    if title:
        args += ["-M", "title=" + title]
    subprocess.run(args, input=text.encode("utf-8"), check=True)


def main():
    t = (ROOT / "paper.md").read_text(encoding="utf-8")
    if re.search(r"<!--|TO BE CONFIRMED|CHECK", t):
        sys.exit("paper.md still has open notes")
    title, body = re.match(r"# (.*?)\n(.*)", t, re.S).groups()
    body = re.sub(r"^#(#+) ", r"\1 ", body, flags=re.M)
    numbers = []

    def strip_number(m):
        n = re.search(r"\\qquad (\(\d\))\$\$$", m[0])
        numbers.append(n[1] if n else "")
        return re.sub(r"\\qquad \(\d\)\$\$$", "$$", m[0])

    body = re.sub(r"\$\$.*?\$\$", strip_number, body, flags=re.S)
    head, refs = body.split("# References\n")
    refs = re.sub(r"^- (.*)$", r"\1\n", refs, flags=re.M)
    refs = re.sub(r"(https?://\S+)", r"<\1>", refs)
    ms = OUT / "manuscript_anonymous.docx"
    pandoc(head + "# References\n" + refs, ms, title.replace("'", "\u2019"))
    finish(ms, equations=numbers)
    for name in ("title_page", "cover_letter"):
        pandoc((OUT / f"{name}.md").read_text(encoding="utf-8"), OUT / f"{name}.docx")
        finish(OUT / f"{name}.docx", numbered=False)
    shutil.copy(ROOT / "checks" / "symmetry_check.py", OUT / "supplement_symmetry_check.py")
    office = shutil.which("soffice") or r"C:\Program Files\LibreOffice\program\soffice.exe"
    subprocess.run([office, "--headless", "--convert-to", "pdf", "--outdir", str(OUT), str(ms)], check=True, capture_output=True)


if __name__ == "__main__":
    main()
