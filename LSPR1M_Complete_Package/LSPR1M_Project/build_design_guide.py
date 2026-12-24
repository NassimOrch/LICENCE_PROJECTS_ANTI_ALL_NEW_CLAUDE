from docx import Document
from docx.shared import Mm, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.enum.section import WD_SECTION
from docx.enum.style import WD_STYLE_TYPE
from pathlib import Path

OUT = Path('/mnt/data/LSPR1M_Project/deliverables/Charte_Graphique_Editoriale_LSPR1M_v1.0.docx')
C = {
 'navy':'12243A','teal':'0B817B','mint':'E3F1EE','coral':'D96557','amber':'E9B75C','paper':'F5F6F7',
 'ink':'263746','muted':'5E6B75','line':'D7DEE3','white':'FFFFFF','soft':'F0F3F5'
}

def shade(cell, fill):
    tcPr = cell._tc.get_or_add_tcPr(); shd = OxmlElement('w:shd'); shd.set(qn('w:fill'), fill); tcPr.append(shd)

def margins(cell, top=110, start=130, bottom=110, end=130):
    tc = cell._tc; tcPr = tc.get_or_add_tcPr(); tcMar = tcPr.first_child_found_in('w:tcMar')
    if tcMar is None:
        tcMar = OxmlElement('w:tcMar'); tcPr.append(tcMar)
    for m,v in [('top',top),('start',start),('bottom',bottom),('end',end)]:
        node = tcMar.find(qn('w:'+m))
        if node is None: node=OxmlElement('w:'+m); tcMar.append(node)
        node.set(qn('w:w'), str(v)); node.set(qn('w:type'),'dxa')

def set_cell_text(cell, text, color=C['ink'], bold=False, size=9, font='Source Sans 3'):
    cell.text=''; p=cell.paragraphs[0]; p.paragraph_format.space_after=Pt(0)
    r=p.add_run(text); r.bold=bold; r.font.name=font; r.font.size=Pt(size); r.font.color.rgb=RGBColor.from_string(color)
    r._element.rPr.rFonts.set(qn('w:eastAsia'),font)
    cell.vertical_alignment=WD_CELL_VERTICAL_ALIGNMENT.CENTER
    margins(cell)

def add_bottom_border(paragraph, color=C['line'], size='8'):
    pPr=paragraph._p.get_or_add_pPr(); borders=OxmlElement('w:pBdr'); bottom=OxmlElement('w:bottom')
    bottom.set(qn('w:val'),'single'); bottom.set(qn('w:sz'),size); bottom.set(qn('w:space'),'5'); bottom.set(qn('w:color'),color)
    borders.append(bottom); pPr.append(borders)

def set_repeat_table_header(row):
    trPr=row._tr.get_or_add_trPr(); tblHeader=OxmlElement('w:tblHeader'); tblHeader.set(qn('w:val'),'true'); trPr.append(tblHeader)

def add_page_field(p):
    r=p.add_run(); fld=OxmlElement('w:fldSimple'); fld.set(qn('w:instr'),'PAGE'); r._r.addnext(fld)

def add_label(doc, text):
    p=doc.add_paragraph(); p.paragraph_format.space_before=Pt(0); p.paragraph_format.space_after=Pt(5)
    r=p.add_run(text.upper()); r.bold=True; r.font.name='IBM Plex Mono'; r.font.size=Pt(7.5); r.font.color.rgb=RGBColor.from_string(C['teal']); return p

def add_title(doc, text, level=1):
    p=doc.add_paragraph(style=f'Heading {level}'); p.add_run(text); return p

def add_body(doc, text, boldlead=None):
    p=doc.add_paragraph(style='Body Text')
    if boldlead and text.startswith(boldlead):
        r=p.add_run(boldlead); r.bold=True; p.add_run(text[len(boldlead):])
    else: p.add_run(text)
    return p

def callout(doc, title, text, kind='mint'):
    fill={'mint':C['mint'],'warn':C['amber'],'alert':C['coral'],'navy':C['navy']}[kind]
    fg=C['white'] if kind in ('navy','alert') else C['navy']
    t=doc.add_table(rows=1, cols=1); t.alignment=WD_TABLE_ALIGNMENT.CENTER; t.autofit=False; t.columns[0].width=Mm(172)
    cell=t.cell(0,0); shade(cell,fill); margins(cell,150,190,150,190)
    p=cell.paragraphs[0]; p.paragraph_format.space_after=Pt(4)
    r=p.add_run(title.upper()); r.bold=True; r.font.name='Inter'; r.font.size=Pt(8); r.font.color.rgb=RGBColor.from_string(fg)
    p2=cell.add_paragraph(); p2.paragraph_format.space_after=Pt(0)
    rr=p2.add_run(text); rr.font.name='Source Sans 3'; rr.font.size=Pt(9); rr.font.color.rgb=RGBColor.from_string(fg)
    doc.add_paragraph().paragraph_format.space_after=Pt(1)

def table(doc, headers, rows, widths=None):
    t=doc.add_table(rows=1, cols=len(headers)); t.alignment=WD_TABLE_ALIGNMENT.CENTER; t.autofit=False
    if widths:
        for col,w in zip(t.columns,widths): col.width=Mm(w)
    for j,h in enumerate(headers):
        c=t.rows[0].cells[j]; shade(c,C['navy']); set_cell_text(c,h,color=C['white'],bold=True,size=8,font='Inter')
    set_repeat_table_header(t.rows[0])
    for i,row in enumerate(rows):
        cells=t.add_row().cells
        for j,val in enumerate(row):
            if i%2==1: shade(cells[j],C['paper'])
            set_cell_text(cells[j],str(val),size=8.2)
    doc.add_paragraph().paragraph_format.space_after=Pt(0)
    return t

D=Document(); sec=D.sections[0]
sec.page_width=Mm(210); sec.page_height=Mm(297); sec.top_margin=Mm(19); sec.bottom_margin=Mm(18); sec.left_margin=Mm(19); sec.right_margin=Mm(19)
sec.header_distance=Mm(9); sec.footer_distance=Mm(9)
styles=D.styles
normal=styles['Normal']; normal.font.name='Source Sans 3'; normal.font.size=Pt(9.5); normal.font.color.rgb=RGBColor.from_string(C['ink'])
normal.paragraph_format.space_after=Pt(5); normal.paragraph_format.line_spacing=1.12
for sname,size,color in [('Heading 1',22,C['navy']),('Heading 2',14,C['teal']),('Heading 3',10.5,C['navy'])]:
 st=styles[sname]; st.font.name='Inter'; st.font.size=Pt(size); st.font.bold=True; st.font.color.rgb=RGBColor.from_string(color); st.paragraph_format.space_before=Pt(9); st.paragraph_format.space_after=Pt(5); st.paragraph_format.keep_with_next=True
body=styles['Body Text']; body.font.name='Source Sans 3'; body.font.size=Pt(9.5); body.font.color.rgb=RGBColor.from_string(C['ink']); body.paragraph_format.space_after=Pt(5); body.paragraph_format.line_spacing=1.12
# header/footer
h=sec.header.paragraphs[0]; h.alignment=WD_ALIGN_PARAGRAPH.RIGHT
r=h.add_run('SYSTÈME ÉDITORIAL  /  LSPR-1M'); r.font.name='IBM Plex Mono'; r.font.size=Pt(7); r.font.color.rgb=RGBColor.from_string(C['teal']); add_bottom_border(h)
f=sec.footer.paragraphs[0]; f.alignment=WD_ALIGN_PARAGRAPH.CENTER
r=f.add_run('CHARTE GRAPHIQUE  •  VERSION 1.0  •  '); r.font.name='IBM Plex Mono'; r.font.size=Pt(7); r.font.color.rgb=RGBColor.from_string(C['muted']); add_page_field(f)

# COVER
p=D.add_paragraph(); p.paragraph_format.space_before=Pt(42); p.paragraph_format.space_after=Pt(10)
r=p.add_run('SYSTÈME DE DESIGN  /  01'); r.font.name='IBM Plex Mono'; r.font.size=Pt(9); r.font.color.rgb=RGBColor.from_string(C['teal']); r.bold=True
p=D.add_paragraph(); p.paragraph_format.space_before=Pt(28); p.paragraph_format.space_after=Pt(8)
r=p.add_run('Charte graphique\n& système éditorial'); r.font.name='Inter'; r.font.size=Pt(31); r.bold=True; r.font.color.rgb=RGBColor.from_string(C['navy'])
p=D.add_paragraph(); p.paragraph_format.space_after=Pt(20)
r=p.add_run('LSPR-1M  |  Protéger la valeur créée en source publique'); r.font.name='Source Sans 3'; r.font.size=Pt(13); r.font.color.rgb=RGBColor.from_string(C['muted'])
# strong brand band
band=D.add_table(rows=1,cols=3); band.autofit=False; band.alignment=WD_TABLE_ALIGNMENT.CENTER
for c,w,color in zip(band.rows[0].cells,[84,44,44],[C['navy'],C['teal'],C['mint']]):
 c.width=Mm(w); shade(c,color); margins(c,370,100,370,100); c.text=''
callout(D,'Principe directeur','Le design doit rendre les arguments, les arbitrages et les limites juridiques plus faciles à comprendre. Il ne doit jamais maquiller une incertitude ni transformer une hypothèse en certitude.','mint')
add_title(D,'Positionnement',2)
add_body(D,'Une publication institutionnelle, contemporaine et analytique : rigueur documentaire, hiérarchie nette, surfaces claires et accents colorés fonctionnels. Le ton visuel privilégie la confiance et la lisibilité plutôt que l’effet spectaculaire.')
add_body(D,'Cette charte s’applique aux rapports de recherche, notes de décision, propositions de licence, fiches pratiques et tableaux comparatifs produits dans la collection LSPR-1M.')
p=D.add_paragraph(); p.paragraph_format.space_before=Pt(22)
r=p.add_run('Version 1.0  •  24 décembre 2026  •  Format maître A4 portrait'); r.font.name='IBM Plex Mono'; r.font.size=Pt(8); r.font.color.rgb=RGBColor.from_string(C['muted'])

# PAGE 2 palette
D.add_page_break(); add_label(D,'02 / Couleurs'); add_title(D,'Palette institutionnelle',1)
add_body(D,'La palette combine une base froide et stable, un teal identitaire, des fonds très clairs et deux couleurs d’alerte réservées. Les couleurs portent une fonction constante : elles ne servent pas de décoration aléatoire.')
rows=[]
for name,hexv,role,use in [
 ('Midnight Navy','#12243A','Couleur principale','Titres, structure, couverture, en-têtes forts'),
 ('Digital Teal','#0B817B','Accent identitaire','Repères, sous-titres, liens, étapes, chiffres-clés'),
 ('Soft Mint','#E3F1EE','Surface explicative','Encadrés pédagogiques, notes, zones de contexte'),
 ('Alert Coral','#D96557','Alerte critique','Risque avéré, non-conformité, avertissement essentiel'),
 ('Signal Amber','#E9B75C','Vigilance','Hypothèse à valider, point d’attention, transition'),
 ('Paper White','#F5F6F7','Fond neutre','Pages, tableaux alternés, zones de respiration')]: rows.append((name,hexv,role,use))
table(D,['Couleur / HEX','Rôle','Usage recommandé'],[(f'{a}\n{b}',c,d) for a,b,c,d in rows],[45,42,85])
add_title(D,'Règles d’usage',2)
for s in [
 'Le Navy et le Teal forment l’identité ; le Navy domine les titres et les surfaces structurantes, le Teal marque les repères et les actions.',
 'Le Mint et le Paper White doivent rester majoritaires dans les pages intérieures. Les pages ne doivent pas être saturées de couleurs.',
 'Le Coral et l’Amber ne remplacent jamais un libellé : écrire aussi « Alerte », « Risque », « À valider » ou « Vigilance ».',
 'Sur les fonds foncés, utiliser du texte blanc. Vérifier les contrastes réels des petits textes et des éléments interactifs avant publication.'
]: add_body(D,s)
callout(D,'Règle de contraste','Ne jamais utiliser le texte blanc sur le jaune Amber pour les petits caractères. Préférer un texte Navy sur Amber, et réserver le Coral aux alertes courtes à fort contraste.','warn')

# PAGE 3 type
D.add_page_break(); add_label(D,'03 / Typographie'); add_title(D,'Système typographique',1)
add_body(D,'Trois familles, trois fonctions. La typographie principale reste stable dans toutes les déclinaisons ; les données et identifiants utilisent une fonte monospace pour se distinguer du texte courant.')
table(D,['Famille','Fonction','Règles'],[
 ('Inter / Manrope','Titres, chapitres, navigation','Graisses 600–750 ; titres courts ; chasse et interlignage généreux.'),
 ('Source Sans 3','Corps, tableaux, légendes','Graisses 400–600 ; lecture longue ; éviter les lignes trop longues.'),
 ('IBM Plex Mono','Codes, dates, références, chiffres techniques','Réservée aux métadonnées et identifiants ; ne pas l’utiliser pour les paragraphes.')
],[38,38,96])
add_title(D,'Échelle de référence A4',2)
table(D,['Token','Taille / interligne','Poids','Usage'],[
 ('Display','30 / 34 pt','700','Couverture, titre de publication'),
 ('H1','22 / 27 pt','700','Titre de partie'),
 ('H2','14 / 18 pt','650','Section'),
 ('H3','10,5 / 14 pt','650','Sous-section'),
 ('Body','9,5–10,5 / 13–15 pt','400','Texte principal'),
 ('Caption','8 / 10,5 pt','400–500','Légende et note'),
 ('Meta','7–8 / 10 pt','400','Date, version, code, pagination')
],[30,42,28,72])
add_title(D,'Langues et scripts',2)
add_body(D,'Pour les éditions arabes : IBM Plex Sans Arabic pour titres et navigation, Noto Sans Arabic pour le corps. La composition doit être réellement RTL : ordre des colonnes, numérotation, ponctuation, tableaux et sens des diagrammes sont vérifiés séparément. Éviter de mélanger les langues dans une seule ligne lorsque cela perturbe le sens de lecture.')
callout(D,'Licences de polices','Avant diffusion, vérifier les licences des familles choisies, leur disponibilité dans l’environnement de production et les droits d’incorporation dans PDF. Préférer des polices librement redistribuables et inclure les mentions requises.','mint')

# PAGE 4 grid
D.add_page_break(); add_label(D,'04 / Grille'); add_title(D,'Grille et règles de composition',1)
add_body(D,'Format maître : A4 portrait (210 × 297 mm). La grille est conçue pour les rapports longs et les documents d’analyse ; elle favorise les lignes de lecture courtes, les alignements cohérents et les marges respirantes.')
table(D,['Paramètre','Valeur de référence','Intention'],[
 ('Marge gauche / droite','19 mm','Confort de lecture et zone de reliure'),
 ('Marge haute / basse','19 / 18 mm','Respiration et stabilité du pied de page'),
 ('Grille','12 colonnes','Composition modulaire, pleine largeur ou 2 colonnes'),
 ('Gouttière','4 mm','Séparation discrète des colonnes'),
 ('Rythme d’espacement','Multiples de 4 pt','Cohérence verticale'),
 ('Largeur de texte','75–95 mm par colonne','Limiter la longueur des lignes'),
 ('Pied de page','Nom court + version + page','Navigation discrète et continue')
],[40,46,86])
add_title(D,'Règles éditoriales',2)
for s in [
 'Chaque page porte une idée ou une tâche principale : expliquer, comparer, décider, documenter ou appliquer.',
 'Les titres nomment le sujet ; éviter les intitulés vagues (« Divers », « Généralités », « Informations »).',
 'Placer les définitions et conditions avant les exceptions ; garder les avertissements près de l’action concernée.',
 'Ne pas séparer un titre du paragraphe qu’il introduit. Éviter les tableaux scindés lorsque les lignes sont longues.',
 'La pagination suit l’ordre du document ; les annexes adoptent une nomenclature distincte et explicite.'
]: add_body(D,s)
callout(D,'Respiration','L’espace blanc est un outil de compréhension. Une page qui semble « moins remplie » mais dont le contenu est hiérarchisé est préférable à une page dense dont chaque centimètre est utilisé.','mint')

# PAGE 5 components
D.add_page_break(); add_label(D,'05 / Composants'); add_title(D,'Bibliothèque de composants',1)
add_body(D,'Un composant est un motif éditorial avec une fonction claire. Le titre, la couleur, l’icône éventuelle et l’ordre interne restent constants d’un document à l’autre.')
table(D,['Composant','Traitement visuel','Quand l’utiliser'],[
 ('À retenir','Fond Mint, titre Teal, texte bref','Synthèse d’une idée ou règle centrale'),
 ('Attention','Fond Amber, libellé explicite','Risque, hypothèse, paramètre à valider'),
 ('Alerte','Accent Coral, icône + texte','Danger concret ou non-conformité critique'),
 ('Conseil pratique','Fond Paper White, filet Teal','Action directement applicable'),
 ('Analyse approfondie','Titre Navy, bordure fine, sous-parties','Argumentation, nuance ou raisonnement'),
 ('Recherche & références','Métadonnées Mono, URL / identifiant','Sources, méthode, traçabilité'),
 ('Exemple concret','Fond neutre, scénario structuré','Illustrer une règle par un cas d’usage'),
 ('Mythe ou réalité','Deux colonnes, verdict textuel','Corriger une idée répandue'),
 ('Point de vigilance','Amber léger + liste de vérification','Contrôle avant décision ou publication'),
 ('Tableau comparatif','En-tête Navy, alternance claire','Comparer selon des critères homogènes')
],[37,61,74])
add_title(D,'Règles transversales',2)
add_body(D,'Les encadrés ne doivent pas devenir des boîtes génériques. Limiter à un ou deux composants accentués par page. Un composant critique porte toujours un mot explicite et, si utile, un symbole reconnu. Les tableaux utilisent une unité de comparaison claire, des en-têtes compréhensibles et une source lorsqu’ils présentent des données externes.')

# PAGE 6 prototypes
D.add_page_break(); add_label(D,'06 / Prototypes'); add_title(D,'Gabarits prototypes',1)
add_body(D,'Les schémas ci-dessous décrivent les structures de référence. Les proportions sont indicatives ; elles doivent s’adapter au volume réel d’information, sans modifier arbitrairement la hiérarchie.')
add_title(D,'A. Couverture',2)
table(D,['Zone','Contenu / traitement'],[
 ('Bandeau supérieur','Nom de collection en IBM Plex Mono, petit corps, Teal.'),
 ('Zone titre','Titre fort Navy, 28–32 pt, deux ou trois lignes maximum.'),
 ('Sous-titre','Source Sans 3, 12–14 pt, expliquer l’angle ou le public.'),
 ('Motif de couverture','Composition vectorielle fonctionnelle, géométrique et sobre ; aucun visuel stock sans valeur informative.'),
 ('Pied de couverture','Version, date, organisation / auteur si nécessaire.')
],[42,130])
add_title(D,'B. Page d’analyse',2)
table(D,['Bloc','Contenu / traitement'],[
 ('Repère de section','Numéro + titre court + filet discret.'),
 ('Thèse de page','Phrase introductive exposant l’idée ou la conclusion.'),
 ('Corps principal','Une colonne ou deux selon le sujet ; paragraphes courts.'),
 ('Preuve / source','Référence au plus près de l’assertion, note ou cartouche.'),
 ('Conclusion locale','À retenir / conséquence / prochaine question.')
],[42,130])
add_title(D,'C. Tableau et fiche pratique',2)
table(D,['Format','Structure de lecture'],[
 ('Tableau comparatif','Critères communs en lignes ; options en colonnes ; différences explicites ; limites et sources.'),
 ('Fiche pratique','Objectif → prérequis → étapes numérotées → contrôle final → recours / source.'),
 ('Diagramme de processus','Début → actions → décisions → sorties ; libellés verbaux ; flèches orientées ; légende si nécessaire.'),
 ('Matrice de décision','Critères pondérés uniquement si la pondération est justifiée ; distinguer mesure et jugement.')
],[42,130])

# PAGE 7 imagery, accessibility
D.add_page_break(); add_label(D,'07 / Qualité'); add_title(D,'Illustrations, accessibilité et contrôle qualité',1)
add_title(D,'Langage visuel',2)
for s in [
 'Préférer les schémas originaux, les diagrammes de flux, les matrices et les pictogrammes simples. Toute illustration doit expliquer une relation, un mécanisme ou une comparaison.',
 'Conserver un même poids de trait, un même rayon de coin et un vocabulaire d’icônes cohérent. Ne pas mélanger des pictogrammes pleins, linéaires et photoréalistes.',
 'Les graphiques utilisent une légende explicite, des unités, une période, une source et un texte alternatif. Les couleurs ne suffisent pas à distinguer les séries.'
]: add_body(D,s)
add_title(D,'Accessibilité',2)
for s in [
 'Contraste des textes vérifié ; taille de corps adaptée à la lecture imprimée ; éviter les textes essentiels intégrés uniquement dans une image.',
 'Hiérarchie réelle de styles Word/PDF, ordre de lecture logique, tableaux simples avec en-têtes identifiables, textes alternatifs pour les illustrations informatives.',
 'Les liens ont un libellé descriptif ; les notes et références sont compréhensibles sans dépendre uniquement de la couleur.',
 'Pour une version arabe, effectuer une relecture RTL et un test d’extraction de texte dans le PDF.'
]: add_body(D,s)
add_title(D,'Contrôle qualité avant diffusion',2)
table(D,['Contrôle','Résultat attendu'],[
 ('Éditorial','Chaque page a une fonction ; affirmations, faits, hypothèses et recommandations sont distingués.'),
 ('Visuel','Pas de débordement, collision, ligne orpheline gênante ou tableau illisible.'),
 ('Sources','Les chiffres et assertions externes sont référencés et datés.'),
 ('Export','PDF non scanné, texte sélectionnable, polices incorporées quand possible.'),
 ('Impression','Marges, niveaux de gris, pagination et recto-verso testés.'),
 ('Accessibilité','Contrastes, ordre de lecture, titres, tableaux et textes alternatifs revus.')
],[38,134])
callout(D,'Garde-fou éditorial','Ne jamais présenter une proposition de licence comme validée juridiquement, une estimation comme une mesure observée, ni une analogie commerciale comme une preuve de causalité. La mise en page doit rendre ces nuances visibles.','navy')

# Metadata
D.core_properties.title='Charte graphique et système éditorial — LSPR-1M'
D.core_properties.subject='Direction artistique, design system, prototypes éditoriaux et règles de publication'
D.core_properties.author='Équipe de recherche et de conception — dossier LSPR-1M'
D.core_properties.keywords='design system, charte graphique, LSPR-1M, édition, A4'
D.save(OUT)
print(OUT)
