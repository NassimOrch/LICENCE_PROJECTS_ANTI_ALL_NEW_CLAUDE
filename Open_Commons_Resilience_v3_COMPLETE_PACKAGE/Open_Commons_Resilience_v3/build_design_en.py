from runpy import run_path
from pathlib import Path
ns = run_path('/mnt/data/Open_Commons_Resilience_v3/build_documents.py')
init_doc = ns['init_doc']; add_cover = ns['add_cover']; add_table = ns['add_table']; add_callout = ns['add_callout']
NAVY=ns['NAVY']; TEAL=ns['TEAL']; MINT=ns['MINT']; CORAL=ns['CORAL']; AMBER=ns['AMBER']; PAPER=ns['PAPER']; WHITE=ns['WHITE']
out=Path('/mnt/data/Open_Commons_Resilience_v3/deliverables/Design_System_Open_Commons_Resilience_EN_v3.0.docx')
d=init_doc('EN','Open Commons Resilience — Editorial Design System')
add_cover(d, {'subtitle':'Editorial identity for a dynamic, accountable commons','edition':'DESIGN SYSTEM · VERSION 3.0 · 24 DECEMBER 2026'}, 'EN')
d.add_heading('Editorial design system',0)
d.add_heading('Art direction',1)
d.add_paragraph('Institutional, premium, editorial and research-oriented. The visual system should communicate digital governance, resilience, transparency and freedom without technology clichés or decorative noise. French and English editions share one identity; language may change typography and layout details when necessary, never the underlying visual language.')
add_table(d,['Token','HEX','Role'],[
('Midnight Navy','#12243A','Titles, structure, cover, deep backgrounds'),('Digital Teal','#0B817B','Navigation, links, structural accents'),('Soft Mint','#E3F1EE','Explanations, summaries, learning surfaces'),('Alert Coral','#D96557','Critical alerts only'),('Signal Amber','#E9B75C','Caution, pending validation'),('Paper White','#F5F6F7','Reading background and neutral space')],[1.4,1.2,3.5])
d.add_heading('Typography',1)
d.add_paragraph('Headings: Inter / Manrope, weights 600–750. Body: Inter or Source Sans 3, 9.5–11 pt in A4. Data: IBM Plex Mono or an available monospaced family, 8–9 pt. Any Arabic edition should use IBM Plex Sans Arabic for headings and Noto Sans Arabic for body text with genuine RTL composition. Embedded fonts must carry redistribution-compatible licenses.')
d.add_heading('A4 grid and rhythm',1)
d.add_paragraph('A4 portrait, 18–22 mm margins, one column for long-form arguments, two columns only for short comparisons. Target line length: 65–85 characters. Numbered headings, short paragraphs, tables limited to four columns. One main idea per page where content allows. Include pagination, running title and version in the footer.')
d.add_heading('Reusable components',1)
add_table(d,['Component','Purpose','Visual rule'],[
('Key takeaway','Evidence-backed conclusion','Mint + Teal heading; no more than one per page'),('Caution','Legal or operational limitation','Amber, with explicit scope'),('Critical alert','Blocking defect or high risk','Coral reserved for real severity, never decoration'),('Analysis','Argument, hypothesis, qualification','Navy/Teal, fine border'),('Table','Compare multiple regimes','Navy header, alternating Paper White rows'),('Practice sheet','Implementation steps','Clear numbering, owner, evidence and deadline'),('Reference','Verifiable source','Visible URL, date and evidence limitation')],[1.4,1.6,3.1])
d.add_heading('Page prototypes',1)
add_callout(d,'Cover','Navy panel, white title, light subtitle, amber date/version, research question below the panel.',NAVY,WHITE)
add_callout(d,'Analysis page','Navy chapter heading, Teal subheading, neutral body text, Mint or Amber callout according to function.',MINT,TEAL)
add_callout(d,'Decision page','Compact comparison table, written conclusion, limitations and verifiable actions.',PAPER,NAVY)
d.add_heading('Accessibility and quality assurance',1)
d.add_paragraph('Never use color as the sole carrier of meaning. Maintain text contrast, use descriptive links and semantic heading levels, repeat table headers, avoid oversized tables, verify selectable text in PDFs and inspect A4 print output. Every chart must identify its data and limitations. French and English editions must preserve section numbering and conceptual consistency.')
d.save(out)
print(out)
