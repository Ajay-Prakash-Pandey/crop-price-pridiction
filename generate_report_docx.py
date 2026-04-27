from pathlib import Path
import re

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt


BASE_DIR = Path(__file__).resolve().parent
SOURCE_MD = BASE_DIR / "Farmai_College_Project_Report.md"
OUTPUT_DOCX = BASE_DIR / "Farmai_Final_Year_Project_Report.docx"
FALLBACK_DOCX = BASE_DIR / "Farmai_Final_Year_Project_Report_Updated.docx"


def set_page_number_footer(section):
    footer = section.footer
    paragraph = footer.paragraphs[0]
    paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = paragraph.add_run()

    fld_char_begin = OxmlElement("w:fldChar")
    fld_char_begin.set(qn("w:fldCharType"), "begin")

    instr_text = OxmlElement("w:instrText")
    instr_text.set(qn("xml:space"), "preserve")
    instr_text.text = "PAGE"

    fld_char_end = OxmlElement("w:fldChar")
    fld_char_end.set(qn("w:fldCharType"), "end")

    run._r.append(fld_char_begin)
    run._r.append(instr_text)
    run._r.append(fld_char_end)


def add_toc_field(paragraph):
    run = paragraph.add_run()

    fld_char_begin = OxmlElement("w:fldChar")
    fld_char_begin.set(qn("w:fldCharType"), "begin")

    instr_text = OxmlElement("w:instrText")
    instr_text.set(qn("xml:space"), "preserve")
    instr_text.text = r'TOC \o "1-2" \h \z \u'

    fld_char_separate = OxmlElement("w:fldChar")
    fld_char_separate.set(qn("w:fldCharType"), "separate")

    text = OxmlElement("w:t")
    text.text = "Right-click and choose Update Field in Word to refresh the table of contents."

    fld_char_end = OxmlElement("w:fldChar")
    fld_char_end.set(qn("w:fldCharType"), "end")

    run._r.append(fld_char_begin)
    run._r.append(instr_text)
    run._r.append(fld_char_separate)
    run._r.append(text)
    run._r.append(fld_char_end)


def clean_inline_markdown(text: str) -> str:
    text = re.sub(r"\*\*(.*?)\*\*", r"\1", text)
    text = re.sub(r"`(.*?)`", r"\1", text)
    return text.strip()


def add_bullet(doc: Document, text: str):
    p = doc.add_paragraph(style="List Bullet")
    p.add_run(clean_inline_markdown(text))
    p.paragraph_format.space_after = Pt(4)


def add_numbered(doc: Document, text: str):
    p = doc.add_paragraph(style="List Number")
    p.add_run(clean_inline_markdown(text))
    p.paragraph_format.space_after = Pt(4)


def add_normal(doc: Document, text: str):
    p = doc.add_paragraph(clean_inline_markdown(text))
    p.paragraph_format.line_spacing = 1.5
    p.paragraph_format.space_after = Pt(6)
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY


def add_image(doc: Document, image_rel_path: str, caption: str):
    image_path = BASE_DIR / image_rel_path
    if image_path.exists():
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = p.add_run()
        run.add_picture(str(image_path), width=Inches(6.3))

    cap = doc.add_paragraph()
    cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = cap.add_run(clean_inline_markdown(caption))
    run.bold = True
    run.italic = True
    cap.paragraph_format.space_after = Pt(8)


def add_table(doc: Document, rows):
    headers = [clean_inline_markdown(cell) for cell in rows[0]]
    table = doc.add_table(rows=1, cols=len(headers))
    table.style = "Table Grid"
    hdr = table.rows[0].cells
    for i, cell_text in enumerate(headers):
        hdr[i].text = cell_text

    for row in rows[1:]:
        cells = table.add_row().cells
        for i, cell_text in enumerate(row):
            cells[i].text = clean_inline_markdown(cell_text)


def parse_markdown_tables(lines):
    blocks = []
    i = 0
    while i < len(lines):
        if lines[i].strip().startswith("|") and i + 1 < len(lines) and lines[i + 1].strip().startswith("|---"):
            table_lines = [lines[i].strip(), lines[i + 1].strip()]
            i += 2
            while i < len(lines) and lines[i].strip().startswith("|"):
                table_lines.append(lines[i].strip())
                i += 1
            blocks.append(("table", table_lines))
        else:
            blocks.append(("line", lines[i]))
            i += 1
    return blocks


def extract_cells(table_line: str):
    parts = [part.strip() for part in table_line.strip().strip("|").split("|")]
    return parts


def build_doc():
    text = SOURCE_MD.read_text(encoding="utf-8")
    lines = text.splitlines()

    doc = Document()
    normal = doc.styles["Normal"]
    normal.font.name = "Times New Roman"
    normal.font.size = Pt(12)

    for style_name in ["Title", "Heading 1", "Heading 2", "Heading 3"]:
        style = doc.styles[style_name]
        style.font.name = "Times New Roman"

    section = doc.sections[0]
    section.top_margin = Inches(1)
    section.bottom_margin = Inches(1)
    section.left_margin = Inches(1.25)
    section.right_margin = Inches(1)
    set_page_number_footer(section)

    blocks = parse_markdown_tables(lines)
    in_code_block = False
    code_lines = []
    skip_manual_toc = False

    for kind, content in blocks:
        if kind == "table":
            rows = [extract_cells(line) for line in content if not line.startswith("|---")]
            add_table(doc, rows)
            doc.add_paragraph("")
            continue

        line = content.rstrip()

        if line.startswith("```"):
            if not in_code_block:
                in_code_block = True
                code_lines = []
            else:
                p = doc.add_paragraph()
                p.style = "No Spacing"
                run = p.add_run("\n".join(code_lines))
                run.font.name = "Courier New"
                run.font.size = Pt(10)
                in_code_block = False
            continue

        if in_code_block:
            code_lines.append(line)
            continue

        if not line.strip():
            continue

        if line.strip() == "---":
            skip_manual_toc = False
            doc.add_page_break()
            continue

        if skip_manual_toc:
            continue

        if line.startswith("# "):
            p = doc.add_paragraph(style="Title")
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            run = p.add_run(clean_inline_markdown(line[2:]))
            run.bold = True
            run.font.size = Pt(20)
            continue

        if line.startswith("## "):
            heading_text = clean_inline_markdown(line[3:])
            p = doc.add_paragraph(style="Heading 1")
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            run = p.add_run(heading_text)
            run.bold = True
            run.font.size = Pt(15)
            if heading_text.lower() == "table of contents":
                toc_p = doc.add_paragraph()
                toc_p.alignment = WD_ALIGN_PARAGRAPH.LEFT
                add_toc_field(toc_p)
                skip_manual_toc = True
            continue

        if line.startswith("### "):
            p = doc.add_paragraph(style="Heading 2")
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            run = p.add_run(clean_inline_markdown(line[4:]))
            run.bold = True
            run.font.size = Pt(13)
            continue

        image_match = re.match(r"^\[\[IMAGE:(.+?)\|(.+?)\]\]$", line)
        if image_match:
            add_image(doc, image_match.group(1).strip(), image_match.group(2).strip())
            continue

        if re.match(r"^\d+\.\s", line):
            add_numbered(doc, line.split(".", 1)[1].strip())
            continue

        if line.startswith("- "):
            add_bullet(doc, line[2:])
            continue

        add_normal(doc, line)

    try:
        doc.save(OUTPUT_DOCX)
    except PermissionError:
        doc.save(FALLBACK_DOCX)


if __name__ == "__main__":
    build_doc()
    try:
        print(OUTPUT_DOCX)
    except Exception:
        print(FALLBACK_DOCX)
