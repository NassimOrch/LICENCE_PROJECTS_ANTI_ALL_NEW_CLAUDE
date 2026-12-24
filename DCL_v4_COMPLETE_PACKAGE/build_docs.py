from pathlib import Path
import subprocess
import re
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

ROOT = Path('/mnt/data/Open_Commons_Dynamic_License_v4')
REF = ROOT / 'reference.docx'
DOCS = [
    (ROOT/'research/Rapport_DCL_FR_v0.1.md', ROOT/'deliverables/Rapport_DCL_FR_v0.1.docx'),
    (ROOT/'research/Report_DCL_EN_v0.1.md', ROOT/'deliverables/Report_DCL_EN_v0.1.docx'),
    (ROOT/'deliverables/DCL_License_Draft_FR_v0.1.md', ROOT/'deliverables/DCL_License_Draft_FR_v0.1.docx'),
    (ROOT/'deliverables/DCL_License_Draft_EN_v0.1.md', ROOT/'deliverables/DCL_License_Draft_EN_v0.1.docx'),
    (ROOT/'deliverables/Specification_Fonction_DCL_FR_v0.1.md', ROOT/'deliverables/Specification_Fonction_DCL_FR_v0.1.docx'),
    (ROOT/'deliverables/DCL_Function_Spec_EN_v0.1.md', ROOT/'deliverables/DCL_Function_Spec_EN_v0.1.docx'),
    (ROOT/'deliverables/Design_System_DCL_FR_EN_v0.1.md', ROOT/'deliverables/Design_System_DCL_FR_EN_v0.1.docx'),
]
NAVY='12243A'; TEAL='0B817B'; MINT='E3F1EE'; PAPER='F5F6F7'; MUTED='607080'; WHITE='FFFFFF'; GRID='CAD3DA'
PAGE_W=Inches(8.27); PAGE_H=Inches(11.69); CONTENT_W=Inches(6.63)

def set_cell_shading(cell, fill):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = tcPr.find(qn('w:shd'))
    if shd is None:
        shd = OxmlElement('w:shd'); tcPr.append(shd)
    shd.set(qn('w:fill'), fill)

def set_cell_margins(cell, top=80, start=90, bottom=80, end=90):
    tc = cell._tc; tcPr = tc.get_or_add_tcPr()
    tcMar = tcPr.first_child_found_in('w:tcMar')
    if tcMar is None:
        tcMar = OxmlElement('w:tcMar'); tcPr.append(tcMar)
    for m, v in [('top',top),('start',start),('bottom',bottom),('end',end)]:
        node = tcMar.find(qn('w:'+m))
        if node is None:
            node = OxmlElement('w:'+m); tcMar.append(node)
        node.set(qn('w:w'), str(v)); node.set(qn('w:type'),'dxa')

def set_repeat_table_header(row):
    trPr = row._tr.get_or_add_trPr()
    tblHeader = OxmlElement('w:tblHeader'); tblHeader.set(qn('w:val'), 'true'); trPr.append(tblHeader)

def prevent_row_split(row):
    trPr = row._tr.get_or_add_trPr()
    cant = OxmlElement('w:cantSplit'); trPr.append(cant)

def set_table_borders(table):
    tblPr = table._tbl.tblPr
    borders = tblPr.first_child_found_in('w:tblBorders')
    if borders is None:
        borders = OxmlElement('w:tblBorders'); tblPr.append(borders)
    for edge in ('top','left','bottom','right','insideH','insideV'):
        tag='w:'+edge
        el=borders.find(qn(tag))
        if el is None:
            el=OxmlElement(tag); borders.append(el)
        el.set(qn('w:val'),'single'); el.set(qn('w:sz'),'4'); el.set(qn('w:space'),'0'); el.set(qn('w:color'),GRID)

def column_widths(n):
    # Widths in inches, tuned for a 6.63-inch text area.
    presets = {
        2:[3.315,3.315],
        3:[1.55,2.05,3.03],
        4:[0.78,1.05,3.65,1.15],
        5:[1.15,0.75,2.25,1.55,0.93],
    }
    vals=presets.get(n, [6.63/n]*n)
    # Normalize to fit content width.
    total=sum(vals); return [6.63*(v/total) for v in vals]

def style_docx(path: Path):
    doc=Document(path)
    for sec in doc.sections:
        sec.page_width=PAGE_W; sec.page_height=PAGE_H
        sec.top_margin=Inches(.72); sec.bottom_margin=Inches(.72)
        sec.left_margin=Inches(.82); sec.right_margin=Inches(.82)
        sec.header_distance=Inches(.32); sec.footer_distance=Inches(.35)
    # Apply editorial table system.
    for table in doc.tables:
        table.alignment=WD_TABLE_ALIGNMENT.CENTER
        table.autofit=False
        table.style='Table Grid'
        widths=column_widths(len(table.columns))
        # Keep cell widths, table grid and declared table width in sync.
        width_twips=[int(round(float(w)*1440)) for w in widths]
        grid=table._tbl.tblGrid
        grid_cols=grid.gridCol_lst
        for ci,twips in enumerate(width_twips):
            if ci < len(grid_cols):
                grid_cols[ci].set(qn('w:w'), str(twips))
            for cell in table.columns[ci].cells:
                cell.width=Inches(twips/1440)
        tblW=table._tbl.tblPr.find(qn('w:tblW'))
        if tblW is None:
            tblW=OxmlElement('w:tblW'); table._tbl.tblPr.append(tblW)
        tblW.set(qn('w:type'),'dxa'); tblW.set(qn('w:w'),str(sum(width_twips)))
        set_table_borders(table)
        if table.rows:
            set_repeat_table_header(table.rows[0])
        for ri,row in enumerate(table.rows):
            prevent_row_split(row)
            for ci,cell in enumerate(row.cells):
                cell.vertical_alignment=WD_CELL_VERTICAL_ALIGNMENT.CENTER
                set_cell_margins(cell)
                if ri==0:
                    set_cell_shading(cell,NAVY)
                elif ri%2==0:
                    set_cell_shading(cell,PAPER)
                else:
                    set_cell_shading(cell,WHITE)
                for p in cell.paragraphs:
                    p.paragraph_format.space_before=Pt(1)
                    p.paragraph_format.space_after=Pt(2)
                    p.paragraph_format.line_spacing=1.04
                    for run in p.runs:
                        run.font.name='Inter'; run.font.size=Pt(8.3)
                        run.font.color.rgb=RGBColor.from_string(WHITE if ri==0 else NAVY)
                        if ri==0: run.bold=True
        # avoid awkward empty borders and keep table headings together
    doc.save(path)

def cells(line):
    return [c.strip() for c in line.strip().strip('|').split('|')]

def markdown_tables_to_editorial_rows(text: str) -> str:
    # Pandoc/LibreOffice rendered pipe tables with missing cell text in this
    # reference template. Convert each matrix row into clearly labelled,
    # accessible editorial records; the companion XLSX retains true matrices.
    lines=text.splitlines()
    out=[]; i=0
    while i < len(lines):
        if (i+1 < len(lines) and lines[i].lstrip().startswith('|')
            and lines[i+1].lstrip().startswith('|')
            and re.fullmatch(r'\|?\s*:?-{2,}:?\s*(?:\|\s*:?-{2,}:?\s*)+\|?', lines[i+1].strip())):
            headers=cells(lines[i]); i += 2
            records=[]
            while i < len(lines) and lines[i].lstrip().startswith('|'):
                vals=cells(lines[i]); i += 1
                if len(vals) < len(headers): vals += ['']*(len(headers)-len(vals))
                vals=vals[:len(headers)]
                if not any(vals): continue
                records.append(vals)
            out.append('')
            for vals in records:
                lead = vals[0] if vals else ''
                if len(headers) == 2:
                    out.append(f'**{lead}** — {vals[1]}')
                else:
                    out.append(f'**{headers[0]} : {lead}**')
                    for h,v in zip(headers[1:], vals[1:]):
                        if v:
                            out.append(f'- **{h} :** {v}')
                out.append('')
        else:
            out.append(lines[i]); i += 1
    return '\n'.join(out)

TMP_MD=ROOT/'qa/pandoc_sources'; TMP_MD.mkdir(parents=True,exist_ok=True)
for src, out in DOCS:
    temp_src=TMP_MD/src.name
    temp_src.write_text(markdown_tables_to_editorial_rows(src.read_text(encoding='utf-8')),encoding='utf-8')
    cmd=['pandoc', str(temp_src), '--from=markdown+raw_tex', '--to=docx', '--reference-doc', str(REF), '--standalone', '-o', str(out)]
    subprocess.run(cmd, check=True)
    style_docx(out)
    print('built', out.name)
