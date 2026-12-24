from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.enum.section import WD_SECTION

NAVY='12243A'; TEAL='0B817B'; MUTED='607080'; MINT='E3F1EE'; PAPER='F5F6F7'
doc=Document()
sec=doc.sections[0]
sec.top_margin=Inches(.72); sec.bottom_margin=Inches(.72); sec.left_margin=Inches(.82); sec.right_margin=Inches(.82)
sec.header_distance=Inches(.32); sec.footer_distance=Inches(.35)

# Set Normal
styles=doc.styles
normal=styles['Normal']; normal.font.name='Inter'; normal.font.size=Pt(10.2); normal.font.color.rgb=RGBColor.from_string(NAVY)
normal._element.rPr.rFonts.set(qn('w:ascii'),'Inter'); normal._element.rPr.rFonts.set(qn('w:hAnsi'),'Inter')
normal.paragraph_format.space_after=Pt(6); normal.paragraph_format.line_spacing=1.12
for name,size,color in [('Title',30,NAVY),('Subtitle',14,TEAL),('Heading 1',18,NAVY),('Heading 2',13,TEAL),('Heading 3',11,NAVY)]:
    st=styles[name]; st.font.name='Inter'; st.font.size=Pt(size); st.font.bold=name!='Subtitle'; st.font.color.rgb=RGBColor.from_string(color)
    st._element.rPr.rFonts.set(qn('w:ascii'),'Inter'); st._element.rPr.rFonts.set(qn('w:hAnsi'),'Inter')
    st.paragraph_format.keep_with_next=True
    st.paragraph_format.space_before=Pt(14 if name.startswith('Heading') else 0); st.paragraph_format.space_after=Pt(6)
# Code styles
if 'Source Code' not in styles:
    cs=styles.add_style('Source Code',1)
else: cs=styles['Source Code']
cs.font.name='IBM Plex Mono'; cs.font.size=Pt(8); cs.font.color.rgb=RGBColor.from_string(TEAL)
cs._element.rPr.rFonts.set(qn('w:ascii'),'IBM Plex Mono'); cs._element.rPr.rFonts.set(qn('w:hAnsi'),'IBM Plex Mono')
cs.paragraph_format.left_indent=Inches(.2); cs.paragraph_format.space_after=Pt(3)

# Header
header=sec.header
p=header.paragraphs[0]; p.alignment=WD_ALIGN_PARAGRAPH.RIGHT
r=p.add_run('OPEN COMMONS RESILIENCE  /  DCL v0.1'); r.bold=True; r.font.name='Inter'; r.font.size=Pt(8); r.font.color.rgb=RGBColor.from_string(TEAL)
# Bottom border header
pPr=p._p.get_or_add_pPr(); pBdr=OxmlElement('w:pBdr'); bottom=OxmlElement('w:bottom'); bottom.set(qn('w:val'),'single'); bottom.set(qn('w:sz'),'8'); bottom.set(qn('w:space'),'4'); bottom.set(qn('w:color'),TEAL); pBdr.append(bottom); pPr.append(pBdr)
# Footer
footer=sec.footer
fp=footer.paragraphs[0]; fp.alignment=WD_ALIGN_PARAGRAPH.CENTER
rr=fp.add_run('RESEARCH DRAFT  •  24 DECEMBER 2026  •  PAGE '); rr.font.name='Inter'; rr.font.size=Pt(8); rr.font.color.rgb=RGBColor.from_string(MUTED)
fld=OxmlElement('w:fldSimple'); fld.set(qn('w:instr'),'PAGE'); fp._p.append(fld)
# Set table normal style
try:
    t=styles['Table Grid']; t.font.name='Inter'; t.font.size=Pt(8.5)
except Exception: pass
# Add a sample paragraph for theme recognition
p=doc.add_paragraph('DCL editorial reference',style='Title')
p=doc.add_paragraph('Midnight Navy · Digital Teal · Soft Mint · Alert Coral · Signal Amber · Paper White',style='Subtitle')
doc.add_page_break()
doc.add_heading('Editorial rules',level=1)
doc.add_paragraph('A4 portrait · generous margins · compact institutional typography · restrained colour · readable tables · visible source references.')
t=doc.add_table(rows=1,cols=3); t.alignment=WD_TABLE_ALIGNMENT.CENTER; t.style='Table Grid'
for c,txt,color in zip(t.rows[0].cells,['NAVY #12243A','TEAL #0B817B','MINT #E3F1EE'],[NAVY,TEAL,MINT]):
    c.text=txt; c.vertical_alignment=WD_CELL_VERTICAL_ALIGNMENT.CENTER
    tcPr=c._tc.get_or_add_tcPr(); shd=OxmlElement('w:shd'); shd.set(qn('w:fill'),color); tcPr.append(shd)
    for run in c.paragraphs[0].runs:
        run.bold=True; run.font.name='Inter'; run.font.size=Pt(9); run.font.color.rgb=RGBColor.from_string('FFFFFF' if color in [NAVY,TEAL] else NAVY)
doc.save('/mnt/data/Open_Commons_Dynamic_License_v4/reference.docx')
