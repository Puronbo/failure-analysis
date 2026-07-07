import os
from docx import Document
from docx.shared import Inches, Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.style import WD_STYLE_TYPE
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

def set_cell_shading(cell, color):
    shading_elm = OxmlElement('w:shd')
    shading_elm.set(qn('w:fill'), color)
    cell._tc.get_or_add_tcPr().append(shading_elm)

def add_table_from_lines(doc, lines, start_idx):
    table_lines = []
    idx = start_idx
    while idx < len(lines) and lines[idx].strip().startswith('|'):
        table_lines.append(lines[idx])
        idx += 1

    if len(table_lines) < 2:
        return idx

    headers = [c.strip() for c in table_lines[0].split('|')[1:-1]]
    rows = []
    for line in table_lines[2:]:
        row = [c.strip() for c in line.split('|')[1:-1]]
        if row:
            rows.append(row)

    if not rows:
        return idx

    num_cols = len(headers)
    table = doc.add_table(rows=1 + len(rows), cols=num_cols)
    table.style = 'Table Grid'
    table.alignment = WD_TABLE_ALIGNMENT.CENTER

    for i, header in enumerate(headers):
        cell = table.rows[0].cells[i]
        cell.text = header
        for paragraph in cell.paragraphs:
            paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
            for run in paragraph.runs:
                run.bold = True
                run.font.size = Pt(9)
                run.font.name = 'Calibri'
        set_cell_shading(cell, '4472C4')
        for paragraph in cell.paragraphs:
            for run in paragraph.runs:
                run.font.color.rgb = RGBColor(255, 255, 255)

    for row_idx, row_data in enumerate(rows):
        for col_idx, cell_text in enumerate(row_data):
            if col_idx < num_cols:
                cell = table.rows[row_idx + 1].cells[col_idx]
                cell.text = cell_text
                for paragraph in cell.paragraphs:
                    for run in paragraph.runs:
                        run.font.size = Pt(9)
                        run.font.name = 'Calibri'
                if row_idx % 2 == 0:
                    set_cell_shading(cell, 'E8F0FE')

    return idx

def convert_md_to_docx(md_path, docx_path, diagram_dir):
    with open(md_path, 'r', encoding='utf-8') as f:
        lines = f.readlines()

    doc = Document()

    style = doc.styles['Normal']
    font = style.font
    font.name = 'Calibri'
    font.size = Pt(11)

    for section in doc.sections:
        section.top_margin = Cm(2.54)
        section.bottom_margin = Cm(2.54)
        section.left_margin = Cm(2.54)
        section.right_margin = Cm(2.54)

    for i, line in enumerate(lines):
        line = line.rstrip('\n')

        if not line.strip():
            continue

        if line.startswith('# ') and not line.startswith('## '):
            text = line[2:].strip()
            p = doc.add_heading(text, level=0)
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            for run in p.runs:
                run.font.size = Pt(20)
                run.font.color.rgb = RGBColor(0, 51, 102)
            continue

        if line.startswith('## ') and not line.startswith('### '):
            text = line[3:].strip()
            p = doc.add_heading(text, level=1)
            for run in p.runs:
                run.font.size = Pt(16)
                run.font.color.rgb = RGBColor(0, 51, 102)
            continue

        if line.startswith('### ') and not line.startswith('#### '):
            text = line[4:].strip()
            p = doc.add_heading(text, level=2)
            for run in p.runs:
                run.font.size = Pt(13)
                run.font.color.rgb = RGBColor(0, 70, 130)
            continue

        if line.startswith('#### '):
            text = line[5:].strip()
            p = doc.add_heading(text, level=3)
            for run in p.runs:
                run.font.size = Pt(11)
                run.font.color.rgb = RGBColor(0, 90, 160)
            continue

        if line.strip() == '---':
            p = doc.add_paragraph()
            p.paragraph_format.space_before = Pt(6)
            p.paragraph_format.space_after = Pt(6)
            continue

        if line.strip().startswith('|') and i + 1 < len(lines) and lines[i + 1].strip().startswith('|---'):
            new_i = add_table_from_lines(doc, lines, i)
            i = new_i - 1
            continue

        if line.strip().startswith('|---') or line.strip().startswith('| ---'):
            continue

        if line.startswith('**Submitted by:') or line.startswith('**Student No.:') or line.startswith('**Course:') or line.startswith('**Instructor:') or line.startswith('**Date Submitted:'):
            text = line.replace('**', '').strip()
            p = doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            run = p.add_run(text)
            run.font.size = Pt(11)
            run.font.name = 'Calibri'
            continue

        if line.strip().startswith('![') and '](' in line:
            start = line.index('](') + 2
            end = line.index(')', start)
            img_path = line[start:end].strip()
            full_img_path = os.path.join(os.path.dirname(md_path), img_path)
            if os.path.exists(full_img_path):
                try:
                    doc.add_picture(full_img_path, width=Inches(5.5))
                    last_paragraph = doc.paragraphs[-1]
                    last_paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
                except:
                    p = doc.add_paragraph(f'[Image: {img_path}]')
                    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            else:
                p = doc.add_paragraph(f'[Image not found: {img_path}]')
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            continue

        if line.startswith('*Figure') or line.startswith('*Table'):
            text = line.strip().strip('*')
            p = doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            run = p.add_run(text)
            run.italic = True
            run.font.size = Pt(9)
            run.font.name = 'Calibri'
            run.font.color.rgb = RGBColor(100, 100, 100)
            continue

        text = line.strip()

        text = text.replace('**General Objective:**', '')
        text = text.replace('**Specific Objectives:**', '')
        text = text.replace('**General Objective:**', '')

        p = doc.add_paragraph()

        parts = []
        remaining = text
        while '**' in remaining:
            start = remaining.index('**')
            if start > 0:
                parts.append(('normal', remaining[:start]))
            end = remaining.index('**', start + 2)
            parts.append(('bold', remaining[start + 2:end]))
            remaining = remaining[end + 2:]
        if remaining:
            parts.append(('normal', remaining))

        if not parts:
            parts = [('normal', text)]

        for style_type, part_text in parts:
            if part_text.strip():
                run = p.add_run(part_text)
                run.font.size = Pt(11)
                run.font.name = 'Calibri'
                if style_type == 'bold':
                    run.bold = True

        p.paragraph_format.space_after = Pt(6)

    doc.save(docx_path)
    print(f"Word document saved: {docx_path}")

if __name__ == '__main__':
    md_path = r"C:\Users\Me\Documents\failure_analysis\Failure_Analysis_Original.md"
    docx_path = r"C:\Users\Me\Documents\failure_analysis\Failure_Analysis_Drive_Shaft.docx"
    diagram_dir = r"C:\Users\Me\Documents\failure_analysis\diagrams"
    convert_md_to_docx(md_path, docx_path, diagram_dir)
