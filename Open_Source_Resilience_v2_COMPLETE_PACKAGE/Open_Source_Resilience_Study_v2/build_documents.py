from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.enum.style import WD_STYLE_TYPE
from docx.enum.text import WD_BREAK
from pathlib import Path
import subprocess, shutil, os

ROOT=Path('/mnt/data/Open_Source_Resilience_Study_v2')
DESIGN={
 'navy':'12243A','teal':'0B817B','mint':'E3F1EE','coral':'D96557','amber':'E9B75C','paper':'F5F6F7','ink':'253241','white':'FFFFFF','muted':'5B6875'
}

def set_cell_shading(cell, fill):
    tcPr=cell._tc.get_or_add_tcPr(); shd=tcPr.find(qn('w:shd'))
    if shd is None: shd=OxmlElement('w:shd'); tcPr.append(shd)
    shd.set(qn('w:fill'), fill)

def set_cell_border(cell, **kwargs):
    tc=cell._tc; tcPr=tc.get_or_add_tcPr(); borders=tcPr.first_child_found_in('w:tcBorders')
    if borders is None: borders=OxmlElement('w:tcBorders'); tcPr.append(borders)
    for edge in ('top','left','bottom','right','insideH','insideV'):
        if edge in kwargs:
            tag='w:{}'.format(edge); element=borders.find(qn(tag))
            if element is None: element=OxmlElement(tag); borders.append(element)
            for key,val in kwargs[edge].items(): element.set(qn('w:'+key), str(val))

def set_repeat_table_header(row):
    trPr=row._tr.get_or_add_trPr(); tblHeader=OxmlElement('w:tblHeader'); tblHeader.set(qn('w:val'),'true'); trPr.append(tblHeader)

def set_run_font(run, name='Inter', size=None, color=None, bold=None):
    run.font.name=name
    rPr=run._element.get_or_add_rPr(); rFonts=rPr.rFonts
    if rFonts is None: rFonts=OxmlElement('w:rFonts'); rPr.append(rFonts)
    for attr in ('ascii','hAnsi','cs'): rFonts.set(qn('w:'+attr),name)
    if size: run.font.size=Pt(size)
    if color: run.font.color.rgb=RGBColor.from_string(color)
    if bold is not None: run.bold=bold

def add_field(paragraph, instr):
    r=paragraph.add_run(); fldChar1=OxmlElement('w:fldChar'); fldChar1.set(qn('w:fldCharType'),'begin')
    instrText=OxmlElement('w:instrText'); instrText.set(qn('xml:space'),'preserve'); instrText.text=instr
    fldChar2=OxmlElement('w:fldChar'); fldChar2.set(qn('w:fldCharType'),'end')
    r._r.append(fldChar1); r._r.append(instrText); r._r.append(fldChar2)

def make_reference_docx(path):
    d=Document(); sec=d.sections[0]
    sec.page_width=Inches(8.27); sec.page_height=Inches(11.69)
    sec.top_margin=Inches(.72); sec.bottom_margin=Inches(.72); sec.left_margin=Inches(.78); sec.right_margin=Inches(.78)
    sec.header_distance=Inches(.33); sec.footer_distance=Inches(.33)
    sec.different_first_page_header_footer=True
    styles=d.styles
    normal=styles['Normal']; normal.font.name='Inter'; normal.font.size=Pt(9.5); normal.font.color.rgb=RGBColor.from_string(DESIGN['ink'])
    normal.paragraph_format.space_after=Pt(6); normal.paragraph_format.line_spacing=1.15
    for sty_name,size,color,bold in [('Title',34,DESIGN['navy'],True),('Subtitle',16,DESIGN['teal'],False),('Heading 1',18,DESIGN['navy'],True),('Heading 2',13,DESIGN['teal'],True),('Heading 3',10.5,DESIGN['navy'],True)]:
        st=styles[sty_name]; st.font.name='Inter'; st.font.size=Pt(size); st.font.color.rgb=RGBColor.from_string(color); st.font.bold=bold
        st.paragraph_format.keep_with_next=True
        st.paragraph_format.space_before=Pt(16 if sty_name=='Heading 1' else 10 if sty_name=='Heading 2' else 7)
        st.paragraph_format.space_after=Pt(6 if sty_name!='Title' else 10)
    for name in ['List Bullet','List Number']:
        st=styles[name]; st.font.name='Inter'; st.font.size=Pt(9.3); st.paragraph_format.space_after=Pt(3)
    # Pandoc references these style IDs inside Word tables. Defining them is
    # essential: an undefined Compact paragraph / Table table style can make
    # LibreOffice flatten table content or paint only empty cell backgrounds.
    compact=styles.add_style('Compact', WD_STYLE_TYPE.PARAGRAPH)
    compact.font.name='Inter'; compact.font.size=Pt(8.3); compact.font.color.rgb=RGBColor.from_string(DESIGN['ink'])
    compact.paragraph_format.space_after=Pt(2); compact.paragraph_format.space_before=Pt(2); compact.paragraph_format.line_spacing=1.05
    table_style=styles.add_style('Table', WD_STYLE_TYPE.TABLE)
    table_style.style_id='Table'
    # header for body pages
    h=sec.header; p=h.paragraphs[0]; p.alignment=WD_ALIGN_PARAGRAPH.RIGHT
    r=p.add_run('OPEN SOURCE RESILIENCE  /  RECHERCHE & STRATÉGIE')
    set_run_font(r,size=7.5,color=DESIGN['muted'],bold=True)
    pPr=p._p.get_or_add_pPr(); pBdr=OxmlElement('w:pBdr'); bottom=OxmlElement('w:bottom'); bottom.set(qn('w:val'),'single'); bottom.set(qn('w:sz'),'12'); bottom.set(qn('w:space'),'4'); bottom.set(qn('w:color'),DESIGN['teal']); pBdr.append(bottom); pPr.append(pBdr)
    f=sec.footer; fp=f.paragraphs[0]; fp.alignment=WD_ALIGN_PARAGRAPH.CENTER
    rr=fp.add_run('OPEN SOURCE RESILIENCE  •  V2.0  •  '); set_run_font(rr,size=7.5,color=DESIGN['muted'])
    add_field(fp,'PAGE')
    # first page footer minimal
    ff=sec.first_page_footer.paragraphs[0]; ff.alignment=WD_ALIGN_PARAGRAPH.CENTER
    r=ff.add_run('ÉTUDE STRATÉGIQUE  |  24 DÉCEMBRE 2026'); set_run_font(r,size=8,color=DESIGN['muted'],bold=True)
    d.save(path)

def polish_docx(path, subtitle_color=DESIGN['teal']):
    d=Document(path)
    # page geometry and header/footer on generated document sections
    for sec in d.sections:
        sec.page_width=Inches(8.27); sec.page_height=Inches(11.69)
        sec.top_margin=Inches(.72); sec.bottom_margin=Inches(.72); sec.left_margin=Inches(.78); sec.right_margin=Inches(.78)
        sec.header_distance=Inches(.33); sec.footer_distance=Inches(.33); sec.different_first_page_header_footer=True
        if sec.header.paragraphs:
            p=sec.header.paragraphs[0]
            if not p.text:
                r=p.add_run('OPEN SOURCE RESILIENCE  /  RECHERCHE & STRATÉGIE'); set_run_font(r,size=7.5,color=DESIGN['muted'],bold=True)
            p.alignment=WD_ALIGN_PARAGRAPH.RIGHT
        if sec.footer.paragraphs:
            p=sec.footer.paragraphs[0]
            if not p.text:
                r=p.add_run('OPEN SOURCE RESILIENCE  •  V2.0  •  '); set_run_font(r,size=7.5,color=DESIGN['muted']); add_field(p,'PAGE')
            p.alignment=WD_ALIGN_PARAGRAPH.CENTER
    # Normalize all paragraphs and tables
    for p in d.paragraphs:
        p.paragraph_format.widow_control=True
        for run in p.runs:
            if run.font.name is None: set_run_font(run)
    for ti,table in enumerate(d.tables):
        table.alignment=WD_TABLE_ALIGNMENT.CENTER
        # Pandoc emits percentage-width tables with fixed grid widths; LibreOffice
        # can render those as empty shaded bands. Normalize to fixed A4 text width.
        table.autofit=False
        usable_width=Inches(6.71)
        col_count=len(table.columns)
        col_width=usable_width/col_count if col_count else usable_width
        tblPr=table._tbl.tblPr
        tblW=tblPr.find(qn('w:tblW'))
        if tblW is None:
            tblW=OxmlElement('w:tblW'); tblPr.append(tblW)
        tblW.set(qn('w:w'),str(int(6.71*1440))); tblW.set(qn('w:type'),'dxa')
        layout=tblPr.find(qn('w:tblLayout'))
        if layout is None:
            layout=OxmlElement('w:tblLayout'); tblPr.append(layout)
        layout.set(qn('w:type'),'fixed')
        grid=table._tbl.tblGrid
        for child in list(grid): grid.remove(child)
        for ci in range(col_count):
            gc=OxmlElement('w:gridCol'); gc.set(qn('w:w'),str(int(6.71*1440/col_count))); grid.append(gc)
        for row in table.rows:
            for cell in row.cells: cell.width=col_width
        for ri,row in enumerate(table.rows):
            for cell in row.cells:
                cell.vertical_alignment=WD_CELL_VERTICAL_ALIGNMENT.CENTER
                for p in cell.paragraphs:
                    p.paragraph_format.space_after=Pt(2); p.paragraph_format.space_before=Pt(2); p.paragraph_format.line_spacing=1.05
                    for r in p.runs:
                        set_run_font(r,size=8.0 if len(table.rows)>6 else 8.3,color=DESIGN['ink'])
                if ri==0:
                    set_cell_shading(cell,DESIGN['navy'])
                    for p in cell.paragraphs:
                        for r in p.runs: set_run_font(r,size=8.2,color=DESIGN['white'],bold=True)
                elif ri%2==0:
                    set_cell_shading(cell,'F0F4F5')
                set_cell_border(cell,bottom={'val':'single','sz':'4','color':'DCE4E7'})
            if ri==0: set_repeat_table_header(row)
    # Make title page visually strong: decorate title and subtitle
    if d.paragraphs:
        for p in d.paragraphs[:6]:
            if p.style.name=='Title':
                p.paragraph_format.space_before=Pt(80); p.paragraph_format.space_after=Pt(10)
                for r in p.runs: set_run_font(r,name='Inter Display',size=32,color=DESIGN['navy'],bold=True)
            elif p.style.name=='Subtitle':
                p.paragraph_format.space_after=Pt(22)
                for r in p.runs: set_run_font(r,name='Inter',size=15,color=DESIGN['teal'])
    # Give the long report a true cover and a separate contents page.
    if Path(path).name.startswith('Rapport_Open_Source_Resilience'):
        for para in d.paragraphs:
            if para.text.strip() == 'Sommaire':
                para.paragraph_format.page_break_before = True
            if para.text.strip() == '1. Résumé exécutif':
                para.paragraph_format.page_break_before = True
    d.save(path)

def convert_md(md_path, docx_path, ref_docx):
    cmd=['pandoc',str(md_path),'-o',str(docx_path),'--from=markdown+pipe_tables+smart','--reference-doc',str(ref_docx)]
    subprocess.run(cmd,check=True)
    polish_docx(docx_path)

if __name__=='__main__':
    ref=ROOT/'design'/'reference_style.docx'
    make_reference_docx(ref)
    files=[
      (ROOT/'deliverables'/'Rapport_Open_Source_Resilience_v2.0.md',ROOT/'deliverables'/'Rapport_Open_Source_Resilience_v2.0.docx'),
      (ROOT/'deliverables'/'Note_de_decision_v2.0.md',ROOT/'deliverables'/'Note_de_decision_v2.0.docx'),
      (ROOT/'deliverables'/'Blueprint_Gouvernance_Anti_Capture_v2.0.md',ROOT/'deliverables'/'Blueprint_Gouvernance_Anti_Capture_v2.0.docx'),
      (ROOT/'deliverables'/'Design_System_Open_Source_Resilience_v2.0.md',ROOT/'deliverables'/'Design_System_Open_Source_Resilience_v2.0.docx'),
    ]
    for md,docx in files:
        convert_md(md,docx,ref)
        print('built',docx)
