from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.enum.section import WD_SECTION
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.enum.style import WD_STYLE_TYPE
from docx.enum.text import WD_BREAK
from pathlib import Path

OUT = Path('/mnt/data/LSPR1M_Project/deliverables/Etude_Licence_Seuil_1M_USD_v1.0.docx')
NAVY='12243A'; TEAL='0B817B'; MINT='E3F1EE'; CORAL='D96557'; AMBER='E9B75C'; PAPER='F5F6F7'; WHITE='FFFFFF'; GREY='566575'; LIGHT='E8EDF1'

doc=Document()
sec=doc.sections[0]
sec.page_width=Inches(8.27); sec.page_height=Inches(11.69)
sec.top_margin=Inches(.72); sec.bottom_margin=Inches(.72); sec.left_margin=Inches(.78); sec.right_margin=Inches(.78)

# Base styles
styles=doc.styles
normal=styles['Normal']; normal.font.name='Inter'; normal.font.size=Pt(9.5); normal.font.color.rgb=RGBColor.from_string(NAVY)
normal.paragraph_format.space_after=Pt(5); normal.paragraph_format.line_spacing=1.12
for sty,size,color in [('Title',30,NAVY),('Subtitle',14,TEAL),('Heading 1',20,NAVY),('Heading 2',14,TEAL),('Heading 3',11,NAVY)]:
    s=styles[sty]; s.font.name='Inter'; s.font.size=Pt(size); s.font.bold=sty!='Subtitle'; s.font.color.rgb=RGBColor.from_string(color)
    s.paragraph_format.space_before=Pt(12 if sty.startswith('Heading') else 0); s.paragraph_format.space_after=Pt(6)
    if sty.startswith('Heading'): s.paragraph_format.keep_with_next=True
# Custom small style
if 'Small Note' not in styles:
    s=styles.add_style('Small Note', WD_STYLE_TYPE.PARAGRAPH); s.font.name='Inter'; s.font.size=Pt(8); s.font.italic=True; s.font.color.rgb=RGBColor.from_string(GREY); s.paragraph_format.space_after=Pt(4)
if 'Caption Teal' not in styles:
    s=styles.add_style('Caption Teal', WD_STYLE_TYPE.PARAGRAPH); s.font.name='Inter'; s.font.size=Pt(8); s.font.bold=True; s.font.color.rgb=RGBColor.from_string(TEAL); s.paragraph_format.space_after=Pt(3)

# XML helpers
def shade(cell, fill):
    tcPr=cell._tc.get_or_add_tcPr(); shd=tcPr.find(qn('w:shd'))
    if shd is None: shd=OxmlElement('w:shd'); tcPr.append(shd)
    shd.set(qn('w:fill'), fill)
def set_cell_margins(cell, top=90, start=110, bottom=90, end=110):
    tc=cell._tc; tcPr=tc.get_or_add_tcPr(); tcMar=tcPr.first_child_found_in('w:tcMar')
    if tcMar is None: tcMar=OxmlElement('w:tcMar'); tcPr.append(tcMar)
    for m,v in [('top',top),('start',start),('bottom',bottom),('end',end)]:
        node=tcMar.find(qn('w:'+m))
        if node is None: node=OxmlElement('w:'+m); tcMar.append(node)
        node.set(qn('w:w'),str(v)); node.set(qn('w:type'),'dxa')
def set_repeat_table_header(row):
    trPr=row._tr.get_or_add_trPr(); tblHeader=OxmlElement('w:tblHeader'); tblHeader.set(qn('w:val'),'true'); trPr.append(tblHeader)
def set_cell_text(cell, text, bold=False, color=NAVY, size=8.2):
    cell.text=''; p=cell.paragraphs[0]; p.paragraph_format.space_after=Pt(0); p.paragraph_format.line_spacing=1.0
    r=p.add_run(str(text)); r.bold=bold; r.font.name='Inter'; r.font.size=Pt(size); r.font.color.rgb=RGBColor.from_string(color)
    cell.vertical_alignment=WD_CELL_VERTICAL_ALIGNMENT.CENTER; set_cell_margins(cell)
def add_table(headers, rows, widths=None, font=8.1):
    t=doc.add_table(rows=1, cols=len(headers)); t.alignment=WD_TABLE_ALIGNMENT.CENTER; t.autofit=False
    t.style='Table Grid'
    for i,h in enumerate(headers):
        set_cell_text(t.rows[0].cells[i],h,True,WHITE,font); shade(t.rows[0].cells[i],NAVY)
    set_repeat_table_header(t.rows[0])
    for ri,row in enumerate(rows):
        cells=t.add_row().cells
        for ci,val in enumerate(row):
            set_cell_text(cells[ci],val,False,NAVY,font)
            if ri%2==0: shade(cells[ci],PAPER)
        for cell in cells: cell.vertical_alignment=WD_CELL_VERTICAL_ALIGNMENT.CENTER
    if widths:
        for row in t.rows:
            for i,w in enumerate(widths): row.cells[i].width=Inches(w)
    doc.add_paragraph().paragraph_format.space_after=Pt(0)
    return t

def p(text='', style=None, boldlead=None):
    para=doc.add_paragraph(style=style)
    if boldlead and text.startswith(boldlead):
        para.add_run(boldlead).bold=True; para.add_run(text[len(boldlead):])
    else: para.add_run(text)
    return para
def bullet(items, numbered=False):
    for x in items:
        para=doc.add_paragraph(style='List Number' if numbered else 'List Bullet')
        para.paragraph_format.space_after=Pt(2); para.paragraph_format.left_indent=Inches(.25)
        para.add_run(x)
def callout(label, text, color=TEAL, fill=MINT):
    t=doc.add_table(rows=1, cols=1); t.alignment=WD_TABLE_ALIGNMENT.CENTER
    c=t.cell(0,0); shade(c,fill); set_cell_margins(c,140,180,140,180)
    c.text=''; para=c.paragraphs[0]; para.paragraph_format.space_after=Pt(0)
    r=para.add_run(label.upper()+'  '); r.bold=True; r.font.name='Inter'; r.font.size=Pt(8); r.font.color.rgb=RGBColor.from_string(color)
    r=para.add_run(text); r.font.name='Inter'; r.font.size=Pt(9); r.font.color.rgb=RGBColor.from_string(NAVY)
    doc.add_paragraph().paragraph_format.space_after=Pt(0)
def heading(n, title):
    doc.add_heading(f'{n}. {title}', level=1)
def source_note(text): p(text, 'Small Note')
def page_field(paragraph):
    run=paragraph.add_run(); fldChar1=OxmlElement('w:fldChar'); fldChar1.set(qn('w:fldCharType'),'begin')
    instrText=OxmlElement('w:instrText'); instrText.set(qn('xml:space'),'preserve'); instrText.text=' PAGE '
    fldChar2=OxmlElement('w:fldChar'); fldChar2.set(qn('w:fldCharType'),'end')
    run._r.append(fldChar1); run._r.append(instrText); run._r.append(fldChar2)

# Header/footer
header=sec.header.paragraphs[0]; header.alignment=WD_ALIGN_PARAGRAPH.RIGHT
rr=header.add_run('RECHERCHE & STRATÉGIE DE LICENCE  /  LSPR-1M'); rr.font.name='Inter'; rr.font.size=Pt(7.5); rr.font.bold=True; rr.font.color.rgb=RGBColor.from_string(TEAL)
footer=sec.footer.paragraphs[0]; footer.alignment=WD_ALIGN_PARAGRAPH.CENTER
r=footer.add_run('Étude indépendante  •  Version 1.0  •  24 décembre 2026  |  '); r.font.name='Inter'; r.font.size=Pt(7); r.font.color.rgb=RGBColor.from_string(GREY)
page_field(footer)

# COVER
p('NOTE DE RECHERCHE • LICENCES LOGICIELLES • IA', 'Caption Teal')
para=doc.add_paragraph(); para.paragraph_format.space_before=Pt(46); para.paragraph_format.space_after=Pt(8)
r=para.add_run('Protéger la valeur\ncréée en open source'); r.font.name='Inter'; r.font.size=Pt(31); r.font.bold=True; r.font.color.rgb=RGBColor.from_string(NAVY)
p('Étude critique d’une licence à seuil de chiffre d’affaires de 1 million USD', 'Subtitle')
# visual divider
bar=doc.add_table(rows=1, cols=2); bar.autofit=False
bar.columns[0].width=Inches(2.1); bar.columns[1].width=Inches(4.8)
shade(bar.cell(0,0),TEAL); shade(bar.cell(0,1),NAVY)
for c in bar.rows[0].cells: c.text=' '; c.height=Inches(.12)
para=doc.add_paragraph(); para.paragraph_format.space_before=Pt(30)
r=para.add_run('QUESTION CENTRALE'); r.bold=True; r.font.size=Pt(8); r.font.color.rgb=RGBColor.from_string(TEAL)
p('Une licence conditionnant l’usage commercial gratuit à un seuil de 1 000 000 USD de chiffre d’affaires annuel peut-elle corriger l’asymétrie entre mainteneurs indépendants et grandes entreprises, sans détruire les avantages de l’ouverture du code ?')
para=doc.add_paragraph(); para.paragraph_format.space_before=Pt(25)
r=para.add_run('Périmètre de recherche'); r.bold=True; r.font.size=Pt(9); r.font.color.rgb=RGBColor.from_string(NAVY)
p('Logiciels publiés sur GitHub, licences permissives et copyleft, licences source-available, modèles d’IA à poids ouverts, économie des plateformes et gouvernance des contributions.')
para=doc.add_paragraph(); para.paragraph_format.space_before=Pt(30)
r=para.add_run('Version 1.0  |  24 décembre 2026\n'); r.bold=True; r.font.size=Pt(9); r.font.color.rgb=RGBColor.from_string(TEAL)
r=para.add_run('Document d’analyse stratégique — pas un avis juridique.'); r.font.size=Pt(8); r.font.italic=True; r.font.color.rgb=RGBColor.from_string(GREY)

# Executive abstract

doc.add_page_break()
doc.add_heading('Synthèse exécutive', level=1)
callout('Verdict central','L’idée répond à un problème réel de captation de valeur, mais elle n’est pas une amélioration universelle de MIT/Apache. C’est un autre compromis : une licence source-available à accès commercial conditionnel. Elle doit être nommée et vendue comme telle, jamais comme « open source » au sens de l’OSI.', CORAL, 'FCEBE8')
p('La proposition étudiée autorise gratuitement l’usage commercial d’un logiciel tant que le chiffre d’affaires annuel du bénéficiaire ne dépasse pas 1 000 000 USD, puis exige une licence commerciale au-delà. L’objectif est de laisser les individus, petites équipes et jeunes entreprises expérimenter et bâtir, tout en empêchant qu’un acteur déjà puissant transforme gratuitement un projet communautaire en avantage commercial durable, sans retour proportionné aux créateurs.')
p('Cette intuition est économiquement défendable : l’ouverture du code peut produire des externalités positives pour des utilisateurs qui ne financent pas nécessairement la maintenance. Les plateformes cloud, les services hébergés, les API, la distribution, les données, le capital et les coûts d’infrastructure permettent à certains acteurs de capter une partie de la valeur créée collectivement. Le rapport Linux Foundation de février 2026, fondé sur plus de 500 responsables IT, associe l’engagement contributif à un ROI déclaré/modélisé de 2 à 5 fois ; ce résultat soutient l’intérêt de contribuer, mais ne prouve pas qu’une licence à seuil captera mieux cette valeur [R17].')
p('Le cadre de référence impose toutefois une distinction non négociable : l’Open Source Definition exige l’accès aux usages pour tous les domaines d’activité, y compris commerciaux, sans discrimination de personnes ou de groupes. Une licence qui exclut ou soumet les organisations dépassant un seuil de revenus à une autorisation supplémentaire ne satisfait donc pas la définition de l’OSI. Elle n’est pas « open source », même si le dépôt est public, lisible, modifiable sous conditions et gratuit pour les petits acteurs [R1–R3].')
p('L’étude recommande de poursuivre le design de la licence comme une licence « source publique à seuil de revenu » (nom de travail : LSPR-1M), avec un seuil mesuré au niveau du groupe économique consolidé. Mais le seuil de 1 million USD est bas par rapport à l’exemple observé chez Mistral pour certains modèles : une licence Modified MIT prévoit un seuil de 20 millions USD de revenus consolidés mensuels. Ce précédent illustre une mécanique contractuelle comparable, pas une validation OSI ni une preuve de niveau optimal [R14].')
add_table(['Dimension','Conclusion','Conséquence'],[
('Qualification','Source-available / fair-source-like ; pas OSI open source.','Éviter « open source » et ne pas revendiquer une certification OSI.'),
('Équité économique','Peut réduire l’usage commercial gratuit par les très grands groupes.','Prévoir une redevance ou un prix publié, pas une négociation discrétionnaire opaque.'),
('Adoption','Moins simple que MIT/Apache/GPL ; friction pour les dépendances et achats.','Cibler les projets pour lesquels la capture commerciale est le risque majeur.'),
('Seuil 1M USD','Simple à expliquer, mais bas et brutal.','Tester des scénarios, intégrer groupe/affiliés, période glissante et délai de cure.'),
('Protection face à l’IA','Ne bloque pas à elle seule le scraping, la mémorisation, les poids de modèles ou la réimplémentation.','Séparer licence du code, licence des données et conditions d’entraînement IA.'),
('Recommandation','Pilote source-available à seuil, gouvernance indépendante, règles stables.','Publier le texte, le tarif, la méthode de calcul et la procédure de conformité avant adoption.')],[1.25,2.75,2.6],7.8)

# contents

doc.add_heading('Plan du rapport', level=1)
bullet([
'1. Mandat, question de recherche et méthode',
'2. Ce que les mots « open source » signifient réellement',
'3. Le problème économique : qui crée la valeur et qui la capte ?',
'4. Vérification des affirmations sur l’histoire des entreprises d’IA',
'5. Étude comparative des licences et modèles existants',
'6. Analyse du seuil de 1 million USD',
'7. Scénarios d’usage et tests de résistance',
'8. Analyse des risques juridiques, techniques et économiques',
'9. Architecture recommandée de la LSPR-1M',
'10. Projet de texte de licence : clauses à décider',
'11. Stratégie de déploiement sur GitHub et dans les écosystèmes',
'12. Gouvernance, indicateurs et plan de validation',
'13. Conclusions et décisions',
'Annexes : matrice comparative, glossaire, sources et checklist de lancement'])

# 1
heading('1','Mandat, question de recherche et méthode')
p('Mandat. Évaluer une licence personnalisée qui donne aux individus et aux organisations dont le chiffre d’affaires annuel consolidé ne dépasse pas 1 000 000 USD le droit d’utiliser commercialement, modifier et redistribuer un logiciel publié sur GitHub, tandis que les organisations dépassant le seuil doivent obtenir une licence commerciale pour certains usages. Le but déclaré est de limiter la captation de valeur par des entreprises dominantes, de préserver la capacité de financement des mainteneurs et de réduire les réactions défensives répétées des développeurs.')
p('Question principale. La licence à seuil est-elle un mécanisme proportionné, applicable et plus juste que MIT, Apache-2.0, GPL-3.0 ou AGPL-3.0 dans les scénarios où le principal risque est la commercialisation à grande échelle d’un projet maintenu par une petite équipe ?')
p('Questions secondaires. Le seuil discrimine-t-il les entreprises d’une manière incompatible avec les définitions de l’open source ? Quelle unité de calcul est pertinente : revenu du projet, chiffre d’affaires de l’entité, ou chiffre d’affaires consolidé du groupe ? Quelles formes de concurrence et de contournement subsistent ? Quelles interactions avec les modèles d’IA, les services hébergés, les forks, les dépendances et les contributions ?')
p('Méthode. Analyse documentaire de textes de référence (OSI, SPDX, GitHub, textes de licences), de déclarations de titulaires de licences, de conditions de modèles d’IA, de textes réglementaires européens et d’une étude économique publiée en 2026. La comparaison privilégie les textes officiels et les documents émanant des titulaires, tout en signalant leur intérêt commercial. Les dates de publication et le périmètre de chaque source sont distingués.')
callout('Limite méthodologique','Il n’existe pas, dans les sources publiques consultées, de base de données complète mesurant l’adoption, les revenus ou les taux de conformité des licences à seuil de revenus. Le « marché » est donc étudié par comparaison de modèles observables et par analyse de scénarios, pas par estimation chiffrée de part de marché ou de valeur totale.', AMBER, 'FFF5E2')
p('La présente étude ne remplace ni un avis d’avocat en propriété intellectuelle, ni une étude d’impact auprès de développeurs et d’acheteurs de logiciels. Le droit applicable dépend notamment de l’identité du titulaire, des territoires de diffusion, de l’acceptation contractuelle, de la chaîne de droits et de la nature exacte de l’objet licencié. Le projet doit être relu dans les juridictions pertinentes avant publication.')

# 2
heading('2','Ce que les mots « open source » signifient réellement')
doc.add_heading('2.1 Open source n’est pas synonyme de code visible', level=2)
p('Un dépôt GitHub public peut être consultable et forkable sans accorder automatiquement les permissions générales de copier, modifier, redistribuer ou exploiter commercialement le code. GitHub précise que, sans licence, le droit d’auteur par défaut continue de s’appliquer ; les autres utilisateurs peuvent voir et forker le dépôt selon les conditions de la plateforme, mais cela n’équivaut pas à une licence générale de réutilisation [R4, R21].')
p('L’OSI réserve le terme « open source » aux logiciels distribués sous une licence répondant à l’Open Source Definition (OSD). La liberté d’usage commercial est explicitement incluse ; la licence ne peut pas empêcher une personne d’utiliser le programme dans un domaine d’activité particulier, notamment une entreprise [R1, R2].')
add_table(['Catégorie','Code visible ?','Usage commercial libre ?','Reconnu comme open source OSI ?'],[
('Dépôt public sans licence','Oui','Non, sauf droits limités de la plateforme ou autre autorisation.','Non'),
('MIT / Apache-2.0','Oui','Oui, y compris vente et intégration propriétaire sous conditions de notice.','Oui'),
('GPL-3.0 / AGPL-3.0','Oui','Oui ; obligations de partage du code source correspondant dans certains cas.','Oui'),
('Licence à seuil de revenu','Oui','Oui sous seuil ; permission additionnelle ou licence payante au-dessus.','Non'),
('BUSL / Elastic License / Commons Clause','Oui','Limité selon production, concurrence ou vente.','Non pour les textes restrictifs'),
('FSL avec conversion différée','Oui','Droits initiaux limités ; bascule future vers MIT ou Apache-2.0 selon la version.','Pas open source avant la date de conversion')],[1.45,0.7,2.6,1.85],7.5)
doc.add_heading('2.2 Pourquoi la licence proposée n’est pas open source', level=2)
p('L’OSD comprend deux règles particulièrement pertinentes : pas de discrimination contre des personnes ou groupes (critère 5) et pas de discrimination par domaine d’activité (critère 6). L’OSI explique que l’usage commercial doit être permis et qu’une licence ne peut pas réserver le logiciel à des entreprises de petite taille [R1, R2]. Un seuil de revenus conditionnant l’usage commercial est donc incompatible avec la qualification OSI, même si le code est accessible et même si l’intention est de protéger les petits développeurs.')
p('Le critère d’évaluation est le contenu des permissions, pas la noblesse de l’intention. Une licence qui autorise une petite entreprise à exploiter un logiciel mais exige d’une entreprise plus grande une autorisation ou un paiement crée une distinction juridique entre bénéficiaires. La bonne qualification est « source-available », « public source » ou éventuellement « fair source » selon le modèle retenu. Le Linux Foundation insiste lui aussi sur le fait que source visible n’implique pas open source si des restrictions limitent l’usage [R18].')
doc.add_heading('2.3 L’IA a aussi une définition de l’open source', level=2)
p('L’Open Source AI Definition 1.0 de l’OSI demande notamment que l’utilisateur puisse utiliser un système d’IA à toute fin, l’étudier, le modifier et le partager sans demander d’autorisation ; la forme préférée pour modifier un système d’apprentissage automatique comprend les informations sur les données, le code et les paramètres pertinents. Une restriction de revenu appliquée aux poids, au code d’inférence ou au code d’entraînement empêcherait donc de revendiquer sans réserve le label « open-source AI » selon cette définition [R15].')
callout('Règle de communication','Ne pas écrire « notre licence est open source mais protège les gros acteurs ». Écrire : « notre licence publie le code et autorise gratuitement l’exploitation commerciale sous un seuil de revenus, avec une licence commerciale au-delà ; elle relève du source-available, pas de l’open source OSI ».', CORAL, 'FCEBE8')

# 3
heading('3','Le problème économique : qui crée la valeur et qui la capte ?')
doc.add_heading('3.1 La thèse du passager clandestin', level=2)
p('Un projet logiciel produit une valeur partagée : code, documentation, correctifs, tests, compatibilité, intégrations, réputation et confiance. Les coûts sont souvent concentrés sur un petit nombre de mainteneurs, alors que les bénéfices sont distribués à un nombre d’utilisateurs potentiellement beaucoup plus large. Le problème devient aigu lorsque des organisations tirent un avantage commercial substantiel sans financer la maintenance, la sécurité ou la feuille de route.')
p('Le rapport Linux Foundation publié le 24 février 2026, basé sur une enquête mondiale de plus de 500 responsables IT et un modèle économique, rapporte un retour de 2 à 5 fois pour l’engagement contributif et des coûts pouvant atteindre 3,5 millions USD pour des organisations qui maintiennent des forks et contournements privés. Ces nombres sont des résultats déclarés/modélisés par l’étude, non une loi générale ni une mesure causale universelle. Ils suggèrent néanmoins que la contribution amont peut être rationnelle et que la non-contribution a un coût organisationnel [R17].')
doc.add_heading('3.2 Pourquoi les grandes plateformes captent parfois davantage', level=2)
bullet([
'Capacité d’hébergement et distribution : une entreprise peut transformer un composant communautaire en service géré, avec une facturation récurrente et une intégration profonde à son cloud.',
'Accès aux clients et au capital : la visibilité, les canaux commerciaux, la conformité et les contrats d’entreprise peuvent devenir des avantages plus déterminants que la seule qualité du code.',
'Données et coûts d’infrastructure : dans l’IA, le calcul, l’accès aux données, l’évaluation, la distribution et l’accès aux utilisateurs ont un coût que de petits développeurs ne peuvent pas toujours assumer.',
'Asymétrie de négociation : un mainteneur isolé ne dispose pas nécessairement du temps, des ressources ou de l’expertise juridique pour négocier avec un groupe multinational.',
'Externalité de standardisation : la disponibilité gratuite favorise la diffusion, mais les revenus dérivés peuvent être captés par des services complémentaires plutôt que par le projet lui-même.'
])
doc.add_heading('3.3 Ce que la licence peut corriger — et ce qu’elle ne corrige pas', level=2)
add_table(['Problème','La licence à seuil peut-elle aider ?','Pourquoi'],[
('Usage commercial gratuit par un groupe au-dessus du seuil','Oui, partiellement.','Elle peut conditionner les droits du groupe à un contrat commercial.'),
('Absence de financement des mainteneurs','Oui, si le tarif et l’affectation sont crédibles.','L’obligation de négocier ne produit pas de revenu en soi.'),
('Service cloud concurrent construit autour du projet','Oui, si la définition de commercial use couvre le SaaS/managed service.','Les exceptions et la définition du service doivent être précises.'),
('Monopole du cloud ou de la distribution','Non, pas à elle seule.','La licence ne neutralise pas les effets de réseau, les données, le capital ni l’infrastructure.'),
('Fermeture des versions déjà distribuées sous MIT/Apache','Non rétroactivement, en principe.','Les droits déjà accordés sur les versions antérieures ne se récupèrent pas simplement.'),
('Entraînement d’un modèle IA sur le code','Incertain et partiel.','La portée contractuelle, le droit d’auteur, les exceptions TDM et le statut des poids varient selon les juridictions.'),
('Réimplémentation indépendante de la fonctionnalité','Non.','Les licences de code protègent l’expression protégée, pas automatiquement les idées, interfaces ou résultats fonctionnels.')],[1.8,1.45,3.3],7.6)
p('La licence agit sur les droits d’exploitation du logiciel protégé ; elle ne redistribue pas automatiquement les revenus du marché, ne crée pas de contribution obligatoire à un fonds commun et ne corrige pas toutes les formes de concentration. Il faut distinguer la protection juridique contre un usage non autorisé et la politique industrielle visant une concurrence plus équitable.')

# 4
heading('4','Vérification des affirmations sur l’histoire des entreprises d’IA')
callout('Correction factuelle importante','L’affirmation selon laquelle les grandes entreprises d’IA auraient toutes commencé avec de l’open source, puis se seraient retournées contre lui, est trop générale et n’est pas démontrée. Des trajectoires différentes doivent être étudiées séparément.', AMBER, 'FFF5E2')
doc.add_heading('4.1 OpenAI : origine non lucrative et ouverture de recherche, puis accès par API', level=2)
p('OpenAI s’est présentée à sa création, le 11 décembre 2015, comme une organisation de recherche en IA à but non lucratif, avec l’ambition de distribuer largement les bénéfices de l’IA. Ce statut et cet idéal d’ouverture ne signifient pas que ses logiciels et modèles ont été distribués sous une licence open source reconnue [R12]. En juin 2020, OpenAI a lancé une API commerciale donnant accès à ses modèles ; en septembre 2020, OpenAI a annoncé une licence de la technologie GPT-3 à Microsoft pour ses produits et services [R13]. Ces faits montrent une transition vers des canaux d’accès contrôlés et commerciaux, mais ce n’est pas la preuve que GPT-3 aurait été auparavant un logiciel open source au sens OSI.')
doc.add_heading('4.2 Meta Llama : poids accessibles, mais conditions propriétaires et seuil d’audience', level=2)
p('La Community License de Llama 3 inclut un seuil de 700 millions d’utilisateurs actifs mensuels pour les produits ou services du licencié et de ses affiliés : au-delà, une autorisation spécifique de Meta est requise. Elle contient également une restriction sur l’utilisation des matériaux Llama et de leurs résultats pour améliorer d’autres grands modèles, en plus d’une politique d’utilisation acceptable [R16]. Cela illustre la tension entre poids accessibles et liberté d’usage sans permission. Ce n’est pas équivalent à une licence OSI de logiciel libre, et le seuil n’est pas un seuil de chiffre d’affaires.')
doc.add_heading('4.3 Mistral : le précédent de seuil de revenus le plus proche', level=2)
p('Le 28 avril 2026, Mistral a annoncé Mistral Medium 3.5 comme modèle à poids ouverts sous Modified MIT. Le texte de licence disponible sur le dépôt du modèle interdit d’exercer les droits lorsque le chiffre d’affaires consolidé mondial mensuel de l’entreprise (ou de l’employeur) dépasse 20 millions USD pour le mois précédent, sauf obtention d’une licence commerciale ou usage d’un service hébergé Mistral. Le texte étend la restriction aux dérivés, modifications et œuvres combinées basées sur le modèle [R14]. La page d’aide Mistral, mise à jour le 12 août 2026, précise que la plupart de ses modèles ouverts sont sous Apache-2.0, mais que certains modèles sont soumis à Modified MIT et à ce seuil [R14].')
p('Ce précédent a deux implications. Premièrement, un seuil de revenus consolidés peut être intégré à une licence de modèle et rendu opérationnel. Deuxièmement, un tel modèle reste un régime à conditions, pas une preuve de conformité à la définition de l’open source. Il ne suffit pas de l’appeler « Modified MIT » pour qu’il conserve les libertés de la licence MIT standard.')
doc.add_heading('4.4 Conclusion historique', level=2)
p('La formulation rigoureuse est la suivante : plusieurs acteurs majeurs ont combiné recherche publique, publications scientifiques, poids accessibles, API contrôlées et licences à conditions, mais leurs trajectoires ne sont pas uniformes. OpenAI a commencé comme organisme non lucratif et a ensuite commercialisé l’accès à GPT-3 ; Meta a rendu certains poids disponibles sous une licence communautaire assortie de restrictions ; Mistral combine des modèles Apache-2.0 et des modèles sous Modified MIT à seuil. Il faut parler d’un continuum d’ouverture, pas d’un récit unique de « toutes les entreprises ont commencé open source puis ont fermé ».')

# 5
heading('5','Étude comparative des licences et modèles existants')
add_table(['Modèle','Libertés / mécanisme','Protection économique','Faiblesses pour votre objectif'],[
('MIT','Permissions très larges, y compris usage, modification, vente et redistribution ; notice requise.','Aucune barrière de revenus.','Très bonne adoption, mais aucune obligation de rémunérer le mainteneur.'),
('Apache-2.0','Permissions larges, clause de brevet explicite et obligations de notice.','Aucune barrière de revenus.','Très bonne compatibilité ; ne bloque pas l’exploitation commerciale d’un grand groupe.'),
('GPL-3.0','Copyleft lors de la distribution de versions dérivées ; usage commercial permis.','Limite certaines fermetures de dérivés distribués.','Ne résout pas toutes les formes de SaaS et ne prélève pas de redevance.'),
('AGPL-3.0','Copyleft avec offre du code source correspondant aux utilisateurs interagissant à distance avec une version modifiée.','Cible mieux la mise à disposition réseau d’une version modifiée.','Compatibilité et analyse de dérivés plus complexes ; pas de seuil de taille.'),
('BUSL-1.1','Source disponible ; autorise copie, modification, dérivés et redistribution, avec usage de production encadré par l’Additional Use Grant. Bascule vers une licence Open Source à la date prévue, au plus tard quatre ans.','Protège une zone de commercialisation pendant une période définie.','Pas open source avant conversion ; paramètres à documenter version par version.'),
('Elastic License 2.0','Autorise usage/modification/redistribution, mais interdit notamment de fournir le produit comme service géré, de contourner les clés ou de masquer les notices.','Cible le risque de service concurrent.','Restriction par type de service, pas par revenus ; pas OSI.'),
('SSPL-1.0','Source disponible avec obligations étendues pour certains fournisseurs de service.','Tente de forcer l’ouverture de la pile de service.','Non approuvée OSI ; portée et conformité difficiles à gérer.'),
('Commons Clause','Ajoute une condition interdisant de vendre le logiciel selon sa définition.','Réduit certaines reventes/monétisations.','La notion de valeur dérivant substantiellement du logiciel peut être débattue ; pas OSI.'),
('FSL 1.1','Fair Source ; conversion irrévocable vers Apache-2.0 ou MIT après deux ans selon variante.','Fenêtre temporelle de protection contre certaines formes de free-riding.','Protection temporaire, pas seuil de taille ou de revenus.'),
('Llama Community License','Poids diffusés avec seuil de 700M utilisateurs actifs mensuels et restrictions d’usage.','Contrôle d’audience et de certains usages IA.','Ne pas appeler open source OSI ; seuil d’audience non relié au revenu.'),
('Mistral Modified MIT','Certains modèles sous seuil de 20M USD de chiffre d’affaires mensuel consolidé ; commercial licence ou service hébergé au-dessus.','Condition de taille financière, très proche du concept proposé.','Seuil mensuel élevé par rapport à 1M annuel ; modèle de licence propriétaire pour poids.'),
('LSPR-1M proposée','Usage commercial libre jusqu’à 1M USD de revenus consolidés annuels ; contrat commercial au-dessus.','Cible l’entreprise et pas seulement le service concurrent.','Non OSI ; seuil bas, preuve de revenu, ambiguïtés et friction de compatibilité.')],[1.05,2.6,1.55,1.55],7.1)
source_note('Sources principales : MIT [R7], Apache-2.0 [R8], AGPL-3.0 [R9], BUSL [R10], Elastic [R11], Redis [R19], Commons Clause [R20], FSL [R21], Llama [R16], Mistral [R14].')
doc.add_heading('5.1 Leçons tirées des changements de licence', level=2)
p('Elastic a annoncé en janvier 2021 la sortie de ses portions de code Elasticsearch/Kibana sous Elastic License et SSPL plutôt que sous Apache-2.0. En août 2024, Elastic a annoncé l’ajout d’AGPLv3 comme option pour une partie du code, tandis que ses distributions continuent d’être sous Elastic License. Ce parcours montre que les changements de licence peuvent générer des forks, débats communautaires et stratégies multi-licences, et qu’une voie OSI peut être réintroduite pour certains composants [R11].')
p('Redis a annoncé en mars 2024 le passage des versions futures à RSALv2/SSPL au lieu de BSD. Son historique de licences indique qu’à partir de Redis 8, les utilisateurs peuvent choisir RSALv2, SSPLv1 ou AGPLv3 ; Redis explique que l’ajout d’AGPL répond aux réactions de la communauté et aux demandes de clarté open source [R19].')
p('HashiCorp a annoncé en août 2023 le passage des versions futures de plusieurs produits, dont Terraform, de MPL-2.0 à BUSL-1.1. L’entreprise a présenté ce choix comme un moyen de préserver la disponibilité du code tout en contrôlant sa commercialisation [R22]. Ces cas démontrent qu’une licence peut modifier l’équilibre producteur/plateformes, mais qu’une licence non-OSI peut également provoquer des forks et une perte de confiance.')
doc.add_heading('5.2 Ce que chaque famille optimise', level=2)
add_table(['Famille','Optimise principalement','Quand la choisir'],[
('Permissive (MIT / Apache)','Diffusion, simplicité, réutilisation maximale.','Librairie, outil, standard, projet visant adoption large et interopérabilité.'),
('Copyleft (GPL / AGPL)','Réciprocité sur les redistributions et, pour AGPL, certaines versions modifiées accessibles en réseau.','Logiciel central où l’on veut préserver les libertés des dérivés.'),
('Source-available à usage limité','Protection de modèle commercial ou de concurrence.','Produit commercial dont l’éditeur finance activement le développement et accepte la friction d’adoption.'),
('Source-available à conversion différée','Accès immédiat à la lecture et à certains usages, puis ouverture OSI future.','Éditeur souhaitant concilier fenêtre de protection et engagement d’ouverture dans le temps.'),
('Dual licensing / open core','Monétisation de droits supplémentaires ou de modules propriétaires.','Projet avec base communautaire forte et capacité de financer une offre commerciale distincte.')],[1.55,2.45,2.75],7.7)

# 6
heading('6','Analyse du seuil de 1 million USD')
doc.add_heading('6.1 Ce que représente réellement 1M USD par an', level=2)
p('Un seuil annuel de 1 000 000 USD correspond à environ 83 333 USD par mois ou 2 740 USD par jour en moyenne (calcul arithmétique simple, avant toute conversion monétaire). Pour une entreprise de logiciel, ce niveau peut être atteint relativement tôt : quelques contrats B2B, une petite équipe vendant des services ou un produit en croissance. Le seuil ne signifie donc pas « grande entreprise » dans tous les marchés et toutes les économies.')
p('Comparaison : le seuil Mistral documenté pour Mistral Medium 3.5 est de 20 000 000 USD par mois, soit 240 000 000 USD annualisés si le niveau mensuel se maintient. Le seuil proposé d’1M annuel est 240 fois inférieur à cet équivalent annuel. Cette comparaison ne dit pas que Mistral a calibré parfaitement son seuil ; elle indique seulement que 1M constitue une barrière beaucoup plus précoce [R14].')
doc.add_heading('6.2 Chiffre d’affaires, marge et capacité contributive', level=2)
p('Le chiffre d’affaires n’est pas le bénéfice. Une startup peut réaliser 1,2M USD de ventes tout en consommant plus en salaires, infrastructure, recherche et acquisition client. À l’inverse, une entreprise mature peut générer des marges très élevées avec un chiffre d’affaires inférieur. Le seuil de revenu mesure l’échelle de l’organisation, pas sa capacité financière réelle, son bénéfice, ni la valeur qu’elle tire du logiciel.')
add_table(['Mesure possible','Avantage','Inconvénient'],[
('Chiffre d’affaires consolidé global','Lisible, auditabilité meilleure pour les sociétés publiant des comptes ; agrège les filiales.','Peut pénaliser une entreprise à faible marge ou une activité sans lien avec le logiciel.'),
('Revenu produit/service utilisant le logiciel','Plus proche de la valeur générée par le projet.','Attribution difficile ; répartition artificielle entre offres, filiales et lignes de produits.'),
('Bénéfice net / EBITDA','Tient compte de la rentabilité.','Très volatil, comptabilité manipulable et peu comparable selon pays/secteurs.'),
('Utilisateurs actifs / volume / appels API','Pertinent pour certains modèles ou services numériques.','Mauvais proxy des revenus ; pénalise les outils gratuits et ignore les usages internes.'),
('Dépenses ou économies attribuables','Peut capter une partie de la valeur interne.','Très difficile à mesurer, audit intrusif et risque de litiges.')],[1.5,2.35,2.9],7.6)
doc.add_heading('6.3 Groupe consolidé ou entité juridique ?', level=2)
p('Un seuil calculé sur une seule filiale peut être contourné par un groupe qui loge l’usage dans une entité à faible chiffre d’affaires. Un seuil consolidé du groupe — société mère, filiales contrôlées et entités sous contrôle commun — réduit ce contournement. Il augmente cependant le nombre de petites entités capturées : une startup indépendante achetée par un grand groupe peut perdre son exemption même si son produit et ses revenus sont modestes.')
p('Recommandation de rédaction : définir une « Organisation » comme une personne morale et toutes les entités qu’elle contrôle, qui la contrôlent ou qui sont sous contrôle commun. Définir le contrôle par majorité de droits de vote, pouvoir de nommer la direction ou contrôle effectif documenté. Ne pas agrég er automatiquement des sociétés simplement partenaires, clientes ou fournisseurs. Prévoir une règle de changement de contrôle et une période de transition pour acquisition/fusion.')
doc.add_heading('6.4 Année fiscale, période glissante et seuil brutal', level=2)
p('Un seuil basé sur la dernière année fiscale complète est simple mais peut avoir un retard de plusieurs mois. Une période glissante de douze mois est plus réactive mais augmente le coût de calcul et de vérification. Le test sur un mois isolé crée un effet de falaise et peut varier selon saisonnalité. Le compromis proposé est de calculer le chiffre d’affaires consolidé sur les douze derniers mois clos, de publier une attestation annuelle, et de ne déclencher l’obligation commerciale que lorsque le dépassement est durable ou confirmé sur une période de mesure définie.')
p('La licence doit éviter que le droit de l’utilisateur change instantanément à minuit sans préavis. Une notification dans un délai défini, une période de grâce de 90 à 120 jours, une possibilité de négocier un tarif publié et une application prospective réduisent le risque de rupture des services critiques. La licence doit aussi préciser si les droits gratuits reviennent lorsque le groupe repasse sous le seuil.')
doc.add_heading('6.5 Recommandation de mesure', level=2)
callout('Paramètre proposé pour le pilote','1 000 000 USD de chiffre d’affaires brut mondial consolidé sur les douze mois précédents, agrégé au niveau de l’Organisation et de ses affiliés sous contrôle. Exclure les taxes collectées pour les administrations et les flux intra-groupe éliminés en consolidation. Convertir les devises au taux moyen annuel publié par une source désignée. Déclenchement après dépassement confirmé et délai de grâce.', TEAL, MINT)
p('Cette formule est plus anti-contournement qu’un revenu attribuable au seul logiciel, mais elle est moins proportionnée pour les sociétés diversifiées. Il faut le dire explicitement. Si la priorité est la proportionnalité, une alternative est de retenir le chiffre d’affaires de l’offre commerciale qui incorpore directement le logiciel, avec un mécanisme anti-évitement ciblé ; cette variante sera plus juste en théorie, mais plus coûteuse à prouver et à administrer.')

# 7
heading('7','Scénarios d’usage et tests de résistance')
p('Les scénarios ci-dessous sont illustratifs. Ils testent le comportement de la règle et non la situation d’entreprises réelles. Dans le modèle recommandé, le critère de revenus est consolidé au niveau du groupe et la licence commerciale est exigée uniquement lorsque l’usage est commercial et que le groupe dépasse durablement le seuil.')
add_table(['Profil / scénario','Revenu annuel consolidé','Résultat sous LSPR-1M','Commentaire'],[
('Développeur individuel, usage personnel','0 USD','Usage gratuit.','L’accès à l’étude et aux modifications doit rester ouvert.'),
('Consultant indépendant, activité commerciale','90 000 USD','Usage commercial gratuit.','Bon cas d’usage pour l’adoption et la prestation de services.'),
('Startup indépendante en croissance','750 000 USD','Usage commercial gratuit.','Bénéficie de la zone de lancement.'),
('Startup en croissance, revenus à 1,3M USD','1,3M USD','Licence commerciale après période de grâce.','Risque de couper l’élan au moment où la startup commence à réussir.'),
('Groupe diversifié, filiale produit générant 250k USD','200M USD groupe','Licence commerciale si usage couvert.','Règle anti-contournement, mais potentiellement disproportionnée.'),
('Grande entreprise qui utilise uniquement en interne','2B USD','Dépend de la définition de l’usage commercial.','Si l’usage interne business est exempt, le contournement est majeur ; s’il est inclus, la règle est large.'),
('Association non lucrative, dons 3M USD','3M USD','Exemption possible si activité non commerciale réelle.','Définir le statut et l’absence d’exploitation commerciale par des affiliés.'),
('Université avec revenus contractuels et recherche','80M USD de budget/revenus','Exemption recherche/enseignement limitée.','Le statut institutionnel seul ne doit pas ouvrir un tunnel d’exploitation commerciale.'),
('Grande plateforme IA forme un modèle à partir du code','Groupe > 1M USD','Potentiellement soumis si la clause IA le couvre.','Le droit de la licence sur les données/code et le statut des poids restent distincts.'),
('Petite filiale d’un hyperscaler','Filiale 100k USD ; groupe > 1B USD','Licence commerciale si agrégation groupe.','Empêche la création d’une filiale écran ; augmente le coût d’analyse de contrôle.'),
('Projet forké avant la montée du groupe au-dessus du seuil','Seuil dépassé après distribution','Droits des destinataires à traiter séparément.','La licence doit préserver les droits déjà accordés aux tiers.'),
('Réimplémentation indépendante à partir d’une API publique','Sans utilisation du code','Pas automatiquement couverte.','La licence ne protège pas les idées et comportements non protégés en tant que tels.')],[1.55,1.1,1.7,2.45],7.1)
doc.add_heading('7.1 Test du contournement par filiales', level=2)
p('Un seuil au niveau de la personne morale est fragile : un groupe peut faire créer une société à faible revenu qui porte les droits d’usage. L’agrégation des affiliés sous contrôle règle une partie du problème, mais exige de déterminer le contrôle et d’identifier la personne qui accepte le contrat. Les groupes peuvent aussi faire intervenir des prestataires, joint ventures ou distributeurs. Il faut une clause anti-contournement, sans étendre le contrôle à des tiers indépendants qui ne sont pas réellement sous l’autorité économique du bénéficiaire.')
doc.add_heading('7.2 Test de la croissance et du « cliff effect »', level=2)
p('Une entreprise qui passe de 990 000 à 1 010 000 USD peut perdre la gratuité pour l’ensemble de ses usages. Cela crée un coût marginal discontinu : le prochain euro de revenu peut déclencher un paiement important. Pour réduire cet effet, le contrat commercial peut être progressif, prévoir une période de grâce et appliquer les frais au-delà d’une bande plutôt que rendre le droit nul du jour au lendemain. Une licence qui offre seulement « gratuit avant le seuil, interdiction après » risque de décourager la croissance ou de pousser à des montages comptables.')
doc.add_heading('7.3 Test d’une entreprise à faible marge', level=2)
p('Une agence informatique réalisant 1,4M USD de chiffre d’affaires et 35k USD de bénéfice pourrait être traitée comme un grand groupe, alors qu’un service logiciel de 800k USD très rentable resterait sous le seuil. Le revenu consolidé est un proxy administratif, non un jugement moral. Si l’équité individuelle est centrale, prévoir une voie de licence réduite sur justificatifs peut corriger certains cas, mais réintroduit une négociation subjective. Il faut choisir entre simplicité/anti-évasion et proportionnalité fine.')
doc.add_heading('7.4 Test des usages internes', level=2)
p('Si l’organisation >1M USD peut utiliser gratuitement le logiciel tant qu’elle ne le revend pas comme service, elle peut l’intégrer à ses processus internes, ses produits et ses modèles, tout en commercialisant le résultat ailleurs. Si l’objectif est de limiter la captation commerciale à grande échelle, le « commercial use » doit couvrir la production, l’intégration à un produit ou service commercial, l’exploitation interne pour l’avantage économique, la mise à disposition de services hébergés et la distribution incorporée à une offre commerciale. Une exception pour l’étude, le test et la recherche non commerciale doit être étroite et définie.')

# 8
heading('8','Analyse des risques juridiques, techniques et économiques')
add_table(['Risque','Niveau','Mécanisme de risque','Réduction recommandée'],[
('Qualification trompeuse « open source »','Critique','La licence ne respecte pas l’OSD ; perte de confiance et contestation publique.','Nommer source-available ; expliquer clairement les restrictions.'),
('Ambiguïté du chiffre d’affaires','Critique','Différences de comptabilité, pays, consolidation, acquisition, devises et période.','Définitions détaillées, exemple de calcul, source FX et date d’arrêté.'),
('Seuil trop bas','Élevé','PME en croissance bloquées ; adoption commerciale freinée.','Pilote, test auprès d’entreprises, frais progressifs et clause de transition.'),
('Contournement par affiliés','Élevé','Entité écran, filiale, sous-traitant, joint venture.','Définition du contrôle, agrégation du groupe et anti-contournement.'),
('Friction de compatibilité','Élevé','Dépendances MIT/Apache/GPL et politiques d’achats hésitent.','Évaluer chaque dépendance ; séparer modules ; publier exception de compatibilité si possible.'),
('Incertitude sur les contributions','Élevé','Contributeurs détiennent des droits ; le mainteneur ne peut pas forcément relicencier seul.','CLA ou copyright assignment clair, DCO complété selon besoin.'),
('Droits antérieurs et forks','Élevé','Anciennes versions déjà distribuées restent utilisables sous l’ancien texte.','Établir une coupure par version ; conserver l’historique et les notices.'),
('Audit intrusif','Moyen à élevé','Contrôle des revenus exige informations confidentielles.','Attestation, audit indépendant limité, confidentialité, fréquence plafonnée.'),
('Prix commercial opaque','Élevé','Négociation discrétionnaire et pouvoir unilatéral du titulaire.','Tarifs publics, critères automatiques, non-exclusivité, recours.'),
('Capture par licence sans contribution','Élevé','L’entreprise peut payer mais ne restitue rien à la communauté.','Affectation transparente au maintien, fonds communautaire ou reporting.'),
('Entraînement IA','Élevé / incertain','Code réutilisé pour training ; portée sur poids et outputs litigieuse.','Clause dédiée, réserves TDM, preuves d’accès, conseil spécialisé ; ne pas promettre un contrôle total.'),
('Confiance de l’écosystème','Élevé','Mainteneurs, distributions et entreprises peuvent préférer une licence standard.','Consultation publique, gouvernance de stewardship, version stable et critères transparents.'),
('Droit transnational','Élevé','Propriété intellectuelle, contrats et clauses impératives varient.','Choix de loi et juridiction, revue locale multi-pays, traduction juridique contrôlée.')],[1.4,.75,2.25,2.45],7.0)
doc.add_heading('8.1 Droits d’auteur, brevet et chaîne de titularité', level=2)
p('Le titulaire ne peut concéder que les droits qu’il possède ou qu’il est autorisé à concéder. Dans un projet ouvert aux contributions, chaque contributeur peut rester titulaire de ses apports. Une licence de dépôt ne doit pas être confondue avec une cession de droits. Avant de changer la licence, il faut établir qui détient le copyright de chaque composant, quelles contributions ont été acceptées sous quelles conditions et si les contrats signés autorisent la relicence ou la double licence.')
p('Apache-2.0 illustre pourquoi les brevets méritent une clause distincte : elle contient une concession de licence de brevet par les contributeurs sur les revendications nécessaires à leurs contributions, ainsi qu’un mécanisme de terminaison en cas de litige en contrefaçon [R8]. Une licence personnalisée qui ne traite pas les brevets, les contributions, les marques et les composants tiers laisse des trous importants pour les acheteurs professionnels.')
doc.add_heading('8.2 Application de la licence et preuve d’acceptation', level=2)
p('Une licence logicielle est un ensemble de permissions et de conditions. L’applicabilité précise de certaines conditions contractuelles et leur effet au titre du droit d’auteur varient selon la juridiction. Il faut pouvoir prouver que l’utilisateur a reçu le texte, qu’il a exercé les droits en connaissance des conditions ou qu’un contrat distinct a été accepté, et que le titulaire possède les droits invoqués. Une simple mention dans le README ne résout pas toutes les questions de formation du contrat, surtout pour le scraping automatisé ou l’entraînement d’un modèle par un tiers qui n’a jamais interagi directement avec le dépôt.')
doc.add_heading('8.3 L’IA : limites réelles du contrôle par une licence de code', level=2)
bullet([
'Le droit d’auteur protège l’expression du code, pas nécessairement les idées, les méthodes, les fonctionnalités, les faits ou les comportements observables. Un concurrent peut parfois réimplémenter indépendamment une fonctionnalité sans copier le code protégé.',
'La collecte d’un dépôt public, l’usage de code pour entraîner ou évaluer un modèle, la mémorisation d’extraits et la génération d’un output sont des actes distincts. Les règles de text-and-data-mining, les exceptions et les opt-out varient suivant le droit applicable.',
'Une restriction de formation IA dans la licence peut exprimer une condition contractuelle pour les bénéficiaires soumis au texte, mais elle ne garantit pas la maîtrise de tous les modèles entraînés ailleurs ni des poids qui en résultent.',
'Le périmètre des « dérivés » d’un modèle entraîné sur du code et le statut juridique de ses paramètres ne sont pas automatiquement identiques au périmètre des dérivés logiciels classiques.',
'Pour un système d’IA prétendant être open source, l’OSI demande plus que les poids : informations sur les données, code de préparation et d’entraînement, code d’inférence et paramètres selon le contexte [R15].'
])
p('Conclusion : le seuil peut conditionner les droits sur le code source du projet, mais il ne constitue pas une barrière complète contre la concentration de l’IA. Il faut une stratégie plus large : gouvernance, financement, données avec conditions propres, contrôle de marque, standardisation ouverte, contribution et éventuellement clauses de training ciblées dont l’applicabilité sera testée par un juriste.')
doc.add_heading('8.4 Règlement européen sur l’IA : l’ouverture peut avoir un effet réglementaire, mais limité', level=2)
p('L’article 53 du règlement (UE) 2024/1689 impose aux fournisseurs de modèles d’IA à usage général plusieurs obligations, dont la documentation technique, certaines informations destinées aux intégrateurs, une politique de conformité au droit d’auteur et un résumé public suffisamment détaillé du contenu utilisé pour l’entraînement. Le paragraphe 2 prévoit une exemption limitée aux obligations de l’article 53, paragraphe 1, points a) et b), pour certains modèles publiés sous une licence libre et open source qui permet l’accès, l’usage, la modification et la distribution, et dont les paramètres, l’architecture et les informations d’utilisation sont publics. Cette exemption ne s’applique pas aux modèles à risque systémique [R23].')
p('Ce régime n’est pas une exemption générale à l’ensemble de l’AI Act. Il ne transforme pas non plus une licence source-available en licence open source. Une licence qui limite l’usage en fonction du chiffre d’affaires rendrait difficile, voire impossible selon l’interprétation retenue, de s’appuyer sur l’exemption réservée aux licences libres et open source. Les conséquences précises doivent être vérifiées par un conseil spécialisé en droit européen de l’IA ; le rapport ne conclut pas ici à une qualification réglementaire définitive.')

# 9
heading('9','Architecture recommandée de la LSPR-1M')
doc.add_heading('9.1 Nom et positionnement', level=2)
p('Nom de travail : « Licence de source publique à seuil de revenu — LSPR-1M ». Le nom est volontairement descriptif et ne contient pas « Open Source ». Avant adoption, vérifier la disponibilité du nom, l’absence de marque conflictuelle et la cohérence du nom anglais éventuel. La licence ne doit pas emprunter le nom MIT, Apache ou BUSL ; elle ne doit pas prétendre en être une version modifiée.')
doc.add_heading('9.2 Philosophie et promesse', level=2)
bullet([
'Le code peut être lu publiquement et étudié.',
'Les individus et petites organisations sous le seuil peuvent utiliser, modifier, intégrer, distribuer et commercialiser le logiciel dans les conditions de la licence.',
'Les organisations dépassant durablement le seuil doivent acquérir une licence commerciale pour les usages de production et d’exploitation commerciale définis.',
'Les conditions commerciales doivent être publiques, non exclusives et appliquées de façon uniforme.',
'Les droits accordés aux tiers avant une modification de situation ne doivent pas être révoqués rétroactivement.',
'Les changements de la licence doivent être prospectifs et versionnés ; aucune modification unilatérale ne doit réécrire les droits d’une version déjà publiée.'
])
doc.add_heading('9.3 Périmètre des droits sous le seuil', level=2)
p('Le texte doit accorder explicitement les droits de reproduire, exécuter, étudier, modifier, créer des dérivés, distribuer des copies source et binaires, intégrer le logiciel dans des produits et proposer des services commerciaux. Il doit préciser les obligations minimales de conserver les mentions de copyright, la licence et les changements substantiels. Si les dérivés doivent rester sous la même licence, le copyleft doit être décrit avec précision et limité aux éléments réellement couverts ; les œuvres séparées et interfaces doivent être traitées explicitement.')
doc.add_heading('9.4 Périmètre des usages au-dessus du seuil', level=2)
p('La licence doit choisir si les organisations au-dessus du seuil perdent tous les droits commerciaux ou seulement certains droits de production. Pour la mission annoncée, la recommandation est de conditionner les usages commerciaux de production : exploitation interne à des fins professionnelles, intégration dans une offre vendue, service hébergé, prestation gérée, distribution incorporée et entraînement commercial d’un modèle si la clause IA optionnelle est retenue. La lecture et l’étude du code peuvent rester autorisées, mais la frontière entre étude et exploitation doit être claire.')
doc.add_heading('9.5 Contrat commercial et justice pour le mainteneur', level=2)
p('Une simple obligation « contactez l’auteur » n’est pas suffisante. Sans tarif, formule ou délai de réponse, le titulaire a un pouvoir de veto et le licencié n’a aucune prévisibilité. Il faut publier une grille tarifaire ou une méthode de calcul avant l’adoption. La licence commerciale doit être non exclusive, disponible sur critères objectifs, sans clause qui empêche les clients de continuer à utiliser les copies valablement distribuées. Une partie clairement identifiée des recettes peut être affectée à la maintenance, à la sécurité, à la documentation et à un fonds communautaire, avec reporting annuel.')
callout('Décision structurante','Le seuil ne crée pas la justice à lui seul. Il ne devient un mécanisme de justice que si l’argent collecté revient de façon transparente à la maintenance et si les conditions commerciales ne deviennent pas une rente discrétionnaire du seul titulaire.', TEAL, MINT)

# 10
heading('10','Projet de texte de licence : clauses à décider')
p('Le texte autonome livré avec ce rapport est un projet de discussion v0.1, volontairement non prêt à publier. Il sert à faire apparaître les décisions juridiques. Les clauses ci-dessous constituent l’architecture minimale à finaliser.')
add_table(['Clause','Contenu minimal','Décision qui reste à valider'],[
('1. Objet et définitions','Logiciel couvert, documentation, modifications, version, titulaire, bénéficiaire.','Définir si les poids, données et matériaux IA sont exclus ou inclus.'),
('2. Concession sous seuil','Copier, exécuter, modifier, dériver, redistribuer, héberger et usage commercial sous 1M.','Définir si les services internes et SaaS sont couverts.'),
('3. Seuil organisationnel','Revenu annuel brut consolidé mondial, affiliation et contrôle.','Choisir 12 mois glissants ou dernier exercice clos.'),
('4. Usage commercial soumis','Production, intégration commerciale, service géré, distribution et éventuellement entraînement IA.','Énumérer les usages au lieu d’une formule vague.'),
('5. Licence commerciale','Tarif public, non-exclusif, critères d’éligibilité et calendrier.','Fixer le tarif et la part affectée à la maintenance.'),
('6. Déclaration et vérification','Attestation annuelle, audit indépendant limité, confidentialité.','Fixer fréquence, seuil d’écart et prise en charge des coûts.'),
('7. Dépassement du seuil','Notification, cure period, application prospective, retour sous seuil.','Fixer 90 ou 120 jours et règle d’acquisition.'),
('8. Redistribution','Conserver licence et notices ; préciser le statut des modifications.','Choisir copyleft ou licence séparée pour les dérivés.'),
('9. Brevets et contributions','Licence de brevet, droits sur contribution, pas de garantie de titularité universelle.','Aligner avec CLA/DCO et policy de contribution.'),
('10. IA et TDM','Autorisation/interdiction ciblée de training, réserves de droits, limites.','Revue spécialisée par pays et distinction code/données/poids.'),
('11. Marques, garanties, responsabilité','Pas de droit de marque ; exclusion de garanties selon droit impératif ; limites licites.','Adapter aux juridictions où le logiciel est distribué.'),
('12. Résiliation et règlement des litiges','Manquement, notification, remède, rétablissement, loi applicable.','Choisir droit et tribunal/arbitrage ; éviter clause inapplicable.')],[1.25,2.75,2.6],7.2)
doc.add_heading('10.1 La question du copyleft', level=2)
p('Si le projet souhaite que les modifications distribuées restent accessibles, il faut une obligation de réciprocité claire. Si le but principal est seulement de facturer les grandes entreprises, une clause de copyleft forte risque d’ajouter une complexité de compatibilité sans garantir une contribution financière. La décision doit être distincte du seuil de revenus : « qui peut utiliser ? » et « sous quelles conditions un dérivé doit-il être partagé ? » sont deux questions différentes.')
doc.add_heading('10.2 L’option IA', level=2)
p('Une clause IA peut définir le training d’un modèle généraliste à partir du code protégé comme un usage commercial soumis à licence au-dessus du seuil, tout en autorisant l’assistance au développement et l’usage ponctuel d’outils de codage par les petites structures. Mais il faut différencier entraînement, fine-tuning, évaluation, recherche, indexation, retrieval, génération de code et usage de l’API. Un interdit global pourrait nuire aux développeurs indépendants qui utilisent des assistants de programmation, alors qu’un interdit limité aux usages commerciaux de groupes au-dessus du seuil correspond mieux à la mission.')
p('La clause IA ne doit pas prétendre que le titulaire possède les poids de tout modèle qui a vu le code, ni que tout output est un dérivé. Elle doit se limiter aux actes et aux droits réellement couverts, inclure des réserves de droits text-and-data-mining là où elles sont disponibles et faire l’objet d’une analyse par juridiction.')

# 11
heading('11','Stratégie de déploiement sur GitHub et dans les écosystèmes')
doc.add_heading('11.1 Le fichier LICENSE et la présentation du dépôt', level=2)
p('GitHub identifie les licences par comparaison du fichier LICENSE avec une liste de textes connus via le projet Licensee ; les identifiants et résultats reconnus s’alignent sur SPDX. Une licence personnalisée qui n’est pas dans les listes connues peut ne pas être identifiée automatiquement, ou être affichée comme inconnue / non standard. GitHub indique qu’un titulaire peut demander l’ajout d’une licence au catalogue, mais cela ne vaut pas approbation OSI [R4, R5].')
p('La publication doit inclure à la racine un fichier LICENSE complet, non un simple lien vers une page commerciale. Le README doit afficher un résumé exact : « Source publique — LSPR-1M — usage commercial gratuit jusqu’à 1M USD de chiffre d’affaires annuel consolidé ; au-delà, licence commerciale requise. Cette licence n’est pas une licence open source OSI. » Ajouter un fichier LICENSE-FAQ.md avec au moins six cas concrets et un modèle d’attestation.')
doc.add_heading('11.2 SPDX et gestion de la licence personnalisée', level=2)
p('SPDX maintient une liste normalisée d’identifiants de licences courantes afin de faciliter l’identification et l’échange d’informations de licence. Une licence personnalisée peut être décrite dans les expressions SPDX avec une référence locale de type LicenseRef, mais cela ne la rend pas standardisée, approuvée ou compatible par magie [R6]. Il faut documenter l’identifiant souhaité et tester la reconnaissance avec GitHub Licensee, les scanners de dépendances, les SBOM et les outils de conformité d’entreprise avant d’annoncer un identifiant.')
doc.add_heading('11.3 Dépendances et compatibilité', level=2)
p('Une licence à seuil n’est pas automatiquement compatible avec MIT, Apache-2.0, GPL ou AGPL. Le problème n’est pas seulement le nom du fichier : il faut déterminer les droits de combiner, redistribuer et sublicencier les composants. Si le projet dépend de bibliothèques permissives, les obligations peuvent être simples ; s’il inclut ou dérive de code copyleft, il faut analyser la combinaison et les obligations correspondantes. Une entreprise utilisant des politiques internes qui autorisent seulement des licences OSI peut exclure le paquet même si la licence est techniquement simple.')
doc.add_heading('11.4 Plan de publication', level=2)
bullet([
'Publier d’abord un brouillon de licence et une FAQ, pas une version 1.0 irrévocable.',
'Indiquer clairement les droits sous le seuil, les limites au-dessus et la méthode de calcul du groupe.',
'Inclure un tableau de cas d’usage : développeur individuel, freelance, startup, grande entreprise, filiale, association, université, service hébergé, entraînement IA.',
'Publier les licences des dépendances, un SBOM et une politique de contribution.',
'Exécuter les outils de détection de licence et faire relire le dépôt par des responsables conformité externes.',
'Ne pas ajouter un logo ou un badge « Open Source » qui pourrait induire en erreur ; choisir une mention « Source-available / revenue-threshold license ».',
'Versionner le texte et archiver le hash du fichier LICENSE avec chaque release.'
])

# 12
heading('12','Gouvernance, indicateurs et plan de validation')
doc.add_heading('12.1 Gouvernance recommandée', level=2)
p('Le risque de captation ne doit pas être simplement déplacé des grandes plateformes vers un seul mainteneur. Si une licence à seuil laisse à un auteur unique le pouvoir de déterminer sans règle le prix, les exemptions et les changements, elle peut créer une dépendance arbitraire. Pour éviter cela, désigner un steward (personne morale, fondation ou comité) responsable du texte, de la grille commerciale, du traitement des demandes et de la publication d’un rapport annuel.')
bullet([
'Politique de changement : pas de révocation rétroactive des droits des versions déjà publiées ; toute modification s’applique aux versions futures.',
'Politique tarifaire : grille publique, non-exclusivité, délai maximal de réponse, justification des exceptions.',
'Fonds de maintenance : publier le montant collecté et l’affectation aux mainteneurs, à la sécurité, à la documentation et aux infrastructures.',
'Gouvernance des contributions : DCO/CLA adapté, reconnaissance des auteurs, processus de revue et politique de sécurité.',
'Voie de recours : mécanisme de correction d’une erreur de calcul, médiation et procédure de traitement des cas de groupe complexes.'
])
doc.add_heading('12.2 Indicateurs de réussite', level=2)
add_table(['Indicateur','Ce qu’il mesure','Signal d’alerte'],[
('Adoption nette','Téléchargements, installations, forks utiles, intégrations.','Chute significative après adoption de la licence.'),
('Contributions externes','PR acceptées, correctifs, documentation, sécurité.','Les entreprises et mainteneurs cessent de contribuer.'),
('Friction commerciale','Nombre de demandes, délai de réponse, refus, abandons.','Trop de négociations individuelles ou délais longs.'),
('Recettes affectées','Sommes licences et pourcentage revenant au projet.','Pas de revenu malgré des blocages ; ou recettes sans transparence.'),
('Coût de conformité','Temps de vérification du seuil et des affiliés.','Surcoût disproportionné pour petites structures.'),
('Forks communautaires','Forks durables, adoption de forks alternatifs.','Fragmentation qui ralentit les correctifs et la compatibilité.'),
('Concentration d’usage','Distribution des usages par taille d’organisation.','Licence qui ne touche que PME, tandis que grandes entreprises contournent.'),
('Qualité du logiciel','Vulnérabilités, délai de correctif, régressions.','Moins de retours de production et moins de contributions externes.')],[1.4,2.6,2.55],7.5)
doc.add_heading('12.3 Protocole de validation avant 1.0', level=2)
bullet([
'Entretiens semi-structurés avec au moins 10 mainteneurs individuels ou petites équipes ; 10 entreprises utilisatrices ; 5 responsables OSS/compliance ou juristes. Ce nombre est un objectif de recherche exploratoire, pas un échantillon statistiquement représentatif.',
'Faire tester le seuil 1M, 3M, 5M et 10M USD sur des profils de revenus réels anonymisés, y compris marges faibles et groupes consolidés.',
'Faire relire le texte par au moins deux juristes spécialisés dans des juridictions différentes (propriété intellectuelle/contrats) et un spécialiste des politiques open source.',
'Publier une consultation de 30 à 60 jours avec cas d’usage et questions précises, puis consigner les objections et modifications.',
'Effectuer des tests de compatibilité avec SPDX, GitHub Licensee, scans de dépendances et SBOM sur un dépôt de test.',
'Publier une version 1.0 uniquement après un rapport de validation, une grille tarifaire et une procédure de conformité opérationnelle.'
])

# 13
heading('13','Conclusions et décisions')
doc.add_heading('13.1 Réponse à la question centrale', level=2)
p('Oui, une licence à seuil peut être un instrument crédible pour réduire l’exploitation commerciale gratuite par des organisations très au-dessus d’un seuil de taille ; elle est plus ciblée qu’une licence permissive pour cet objectif précis. Non, elle n’est pas « meilleure » que MIT, Apache ou les licences copyleft dans l’absolu, et elle n’est pas open source OSI. Elle échange une partie de l’adoption, de l’interopérabilité et de la confiance de l’écosystème contre une possibilité de négocier la valeur auprès des grandes organisations.')
p('Le seuil de 1M USD est simple et facile à expliquer, mais il est bas, crée un effet de falaise et ne mesure ni profit ni valeur tirée du logiciel. Il faut au minimum mesurer le revenu consolidé du groupe pour résister aux filiales écrans, définir l’usage commercial et donner une période de grâce. Une variante fondée sur le revenu de la seule offre utilisant le logiciel serait plus proportionnée mais plus difficile à vérifier. Ces deux modèles ne peuvent pas être fusionnés sans coût : il faut choisir explicitement le compromis.')
doc.add_heading('13.2 Recommandation principale', level=2)
callout('Recommandation','Poursuivre une LSPR-1M comme licence source-available à seuil, dans un pilote contrôlé, et ne pas la présenter comme open source. Conditionner la gratuité au revenu annuel consolidé du groupe, appliquer la règle prospectivement, publier une grille commerciale non exclusive et consacrer une part transparente des recettes à la maintenance. Tester aussi un seuil plus élevé avant de figer 1M.', TEAL, MINT)
doc.add_heading('13.3 Quand ne pas choisir cette licence', level=2)
bullet([
'Si l’objectif prioritaire est une adoption maximale, des intégrations sans friction et une reconnaissance OSI : choisir MIT ou Apache-2.0.',
'Si l’objectif est de préserver le partage des modifications distribuées ou accessibles à distance sans seuil de revenus : étudier GPL-3.0 ou AGPL-3.0.',
'Si l’objectif est une fenêtre temporaire de protection suivie d’une ouverture certaine : étudier BUSL ou FSL, en comprenant leurs paramètres et conséquences.',
'Si le projet est une bibliothèque de base, un protocole ou un standard devant être intégré partout, la friction d’une licence personnalisée peut coûter plus de valeur qu’elle n’en protège.'
])
doc.add_heading('13.4 Décisions à prendre avant rédaction juridique finale', level=2)
add_table(['Décision','Option recommandée pour pilote','Pourquoi'],[
('Nom','LSPR-1M / licence source publique à seuil de revenu.','Éviter l’ambiguïté « open source ».'),
('Seuil','1M USD annuel consolidé, avec test de sensibilité à 3M/5M/10M.','Conserve la proposition tout en testant son caractère bas.'),
('Unité','Groupe économique sous contrôle.','Limiter les contournements par filiales.'),
('Période','12 mois glissants, attestation annuelle.','Réduire retard et volatilité mensuelle.'),
('Dépassement','Notification + 120 jours de cure.','Éviter une rupture opérationnelle brutale.'),
('Tarif','Grille publique et non exclusive.','Prévisibilité, égalité de traitement et confiance.'),
('IA','Annexe optionnelle spécifique aux usages d’entraînement commerciaux.','Éviter un interdit global nuisible à l’usage développeur.'),
('Versioning','Droits antérieurs préservés ; changement seulement prospectif.','Sécurité pour utilisateurs et forks.'),
('Gouvernance','Steward et rapport annuel d’affectation.','Éviter la concentration du pouvoir de licence.')],[1.1,2.8,2.65],7.5)

# Annex A

doc.add_heading('Annexe A — Matrice comparative détaillée', level=1)
add_table(['Critère','MIT / Apache','GPL / AGPL','BUSL / FSL','LSPR-1M'],[
('Usage commercial libre','Oui','Oui','Variable / limité initialement','Oui sous 1M ; autorisation au-dessus'),
('Label OSI','Oui','Oui','Non avant conversion (FSL/BUSL)','Non'),
('Obligation de partager dérivés','Non','Selon distribution / interaction réseau','Selon texte choisi','À décider séparément'),
('Protection contre le cloud free-riding','Faible','AGPL couvre certains cas modifiés en réseau','Restrictions ciblées selon grant','Possible si SaaS et usage interne couverts'),
('Seuil lié à la taille économique','Non','Non','Non dans le modèle de base','Oui'),
('Prévisibilité juridique pour acheteurs','Très élevée','Élevée mais obligations plus complexes','Moyenne','Faible à moyenne avant standardisation'),
('Compatibilité outillage','Très élevée','Élevée, avec vérification copyleft','Variable','À construire ; LicenseRef éventuel'),
('Charge administrative','Faible','Moyenne','Moyenne','Élevée : revenu, groupe, attestation, audit'),
('Rémunération directe du mainteneur','Non automatique','Non automatique','Contrat commercial possible','Possible si tarif et recouvrement organisés'),
('Risque d’effet de falaise','Aucun seuil','Aucun seuil','Date de conversion','Important sans phase de transition')],[1.65,1.35,1.25,1.35,1.4],7.3)

# Annex B glossary

doc.add_heading('Annexe B — Glossaire', level=1)
add_table(['Terme','Définition utilisée dans ce rapport'],[
('Open source (OSI)','Logiciel sous licence respectant les critères de l’Open Source Definition.'),
('Source-available','Code source publiquement consultable, mais soumis à des restrictions incompatibles avec la définition OSI.'),
('Fair Source','Famille ou mouvement de licences visant à rendre le code consultable et utilisable sous certaines restrictions, parfois avec conversion différée.'),
('Copyleft','Condition imposant, dans certains cas de distribution ou de mise à disposition, de conserver des droits et obligations équivalents pour les dérivés.'),
('Affilié','Entité contrôlant, contrôlée par ou sous contrôle commun avec une autre entité, selon une définition contractuelle.'),
('Revenu brut consolidé','Chiffre d’affaires mondial du groupe après élimination des flux intra-groupe, avant déduction des charges opérationnelles.'),
('Usage commercial','Usage en production ou dans une activité visant un avantage économique, selon la définition précise du contrat.'),
('TDM','Text and data mining : techniques automatisées d’analyse de textes et données.'),
('SBOM','Software Bill of Materials : inventaire des composants logiciels et métadonnées pertinentes.'),
('CLA / DCO','Contributor License Agreement / Developer Certificate of Origin : mécanismes documentant les droits et déclarations liés aux contributions.')],[1.5,5.15],7.8)

# Annex C source register

doc.add_heading('Annexe C — Références documentaires', level=1)
p('Les sources ci-dessous sont des documents primaires ou institutionnels, sauf indication contraire. Les documents émanant des entreprises décrivent leurs propres conditions et leurs justifications ; ils ne sont pas traités comme des évaluations indépendantes de leurs effets. Consultation effectuée le 24 décembre 2026.')
refs=[
('[R1]','Open Source Initiative, The Open Source Definition (Annotated), critères 5 et 6.','https://opensource.org/definition-annotated'),
('[R2]','Open Source Initiative, Frequently Asked Questions, usage commercial et restrictions de domaine.','https://opensource.org/faq'),
('[R3]','Open Source Initiative, The License Review Process, critères de revue des nouvelles licences.','https://opensource.org/review-process'),
('[R4]','GitHub Docs, Licensing a repository, droits par défaut, fichier LICENSE et affichage.','https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/licensing-a-repository'),
('[R5]','GitHub REST API / Licensee, méthode de détection des licences connues.','https://docs.github.com/en/rest/licenses/licenses'),
('[R6]','SPDX, License List, identifiants normalisés et but de la liste.','https://spdx.org/licenses/'),
('[R7]','Open Source Initiative, The MIT License, texte et identifiant SPDX MIT.','https://opensource.org/license/mit'),
('[R8]','Apache Software Foundation, Apache License 2.0, licence copyright et brevet.','https://www.apache.org/licenses/LICENSE-2.0.html'),
('[R9]','Open Source Initiative, GNU Affero General Public License v3, section 13.','https://opensource.org/license/agpl-3.0'),
('[R10]','MariaDB, Business Source License 1.1, termes et conversion au plus tard au 4e anniversaire.','https://mariadb.com/bsl11'),
('[R11]','Elastic, FAQ licence et annonce d’ajout d’AGPLv3 en 2024.','https://www.elastic.co/pricing/faq/licensing'),
('[R12]','OpenAI, Introducing OpenAI, 11 décembre 2015.','https://openai.com/index/introducing-openai/'),
('[R13]','OpenAI, OpenAI API, 11 juin 2020 ; GPT-3 technology licensed to Microsoft, 22 septembre 2020.','https://openai.com/index/openai-api/ ; https://openai.com/index/openai-licenses-gpt-3-technology-to-microsoft/'),
('[R14]','Mistral AI, licence Modified MIT de Mistral Medium 3.5 ; page d’aide publiée le 12 août 2026.','https://huggingface.co/mistralai/Mistral-Medium-3.5-128B/blob/main/LICENSE ; https://help.mistral.ai/en/articles/347393-under-which-license-are-mistral-s-open-models-available'),
('[R15]','Open Source Initiative, The Open Source AI Definition 1.0.','https://opensource.org/ai/open-source-ai-definition'),
('[R16]','Meta, Llama 3 Community License Agreement, version du 18 avril 2024.','https://github.com/meta-llama/llama3/blob/main/LICENSE'),
('[R17]','Linux Foundation, ROI for Open Source Software Contribution, communiqué du 24 février 2026.','https://www.linuxfoundation.org/press/new-linux-foundation-report-shows-active-open-source-contribution-delivers-2-5x-roi-while-passive-consumption-increases-costly-technical-debt'),
('[R18]','Linux Foundation, Open Source License Best Practices, distinction source-available / open source.','https://www.linuxfoundation.org/licensebestpractices'),
('[R19]','Redis, Licensing overview et chronologie RSALv2 / SSPL / AGPLv3.','https://redis.io/legal/licenses/'),
('[R20]','Commons Clause, texte de la condition de licence.','https://commonsclause.com/'),
('[R21]','FSL, Functional Source License, conversion après deux ans.','https://fsl.software/'),
('[R22]','HashiCorp, annonce de l’adoption de BUSL pour les versions futures, 10 août 2023.','https://www.hashicorp.com/en/blog/hashicorp-adopts-business-source-license'),
('[R23]','EUR-Lex, Règlement (UE) 2024/1689 (AI Act), version consolidée au 27 juillet 2026, article 53.','https://eur-lex.europa.eu/eli/reg/2024/1689'),
('[R24]','GitHub Terms of Service, licence accordée aux utilisateurs pour voir et forker le contenu public sur la plateforme.','https://docs.github.com/en/site-policy/github-terms/github-terms-of-service')]
for key,title,url in refs:
    para=doc.add_paragraph(); para.paragraph_format.space_after=Pt(3)
    r=para.add_run(key+' '); r.bold=True; r.font.color.rgb=RGBColor.from_string(TEAL)
    para.add_run(title+' ')
    rr=para.add_run(url); rr.font.size=Pt(7.5); rr.font.color.rgb=RGBColor.from_string(GREY)

# Annex D legal checklist

doc.add_heading('Annexe D — Checklist avant publication', level=1)
bullet([
'Le nom évite explicitement toute confusion avec une licence OSI existante.',
'La distinction source-available / open source est affichée dans le README et la documentation commerciale.',
'Le seuil précise devise, conversion, exercice, période glissante, chiffre d’affaires brut, taxes, intra-groupe, affiliés, acquisitions et contrôle.',
'La notion d’usage commercial couvre SaaS, internal use, distribution, intégration, revente, formation IA si souhaité.',
'Les droits en dessous du seuil sont accordés clairement : utilisation, copie, modification, redistribution, dérivés et brevets.',
'La licence commerciale au-dessus du seuil est assortie d’un prix ou d’une méthode de calcul publique.',
'Le dépassement déclenche notification, période de grâce, procédure de cure et régime prospectif.',
'Les droits de tiers et copies antérieures sont traités ; aucune rétroactivité indue n’est revendiquée.',
'Les contributions sont couvertes par un processus de titularité et de relicence explicite.',
'Les dépendances et leur compatibilité sont auditées ; le SBOM est disponible.',
'Les conditions d’IA/TDM sont rédigées séparément et relues dans plusieurs juridictions.',
'Les clauses de garantie, responsabilité, brevet, résiliation, loi applicable et règlement des litiges sont validées par avocat.',
'Le fichier LICENSE a été testé avec GitHub Licensee, SPDX/LicenseRef, SBOM et scanners de conformité.',
'Les sauvegardes du texte, de chaque release et des décisions sont versionnées avec empreintes cryptographiques.'
])

# finish
# keep headings together; set widow/orphan controls
for para in doc.paragraphs:
    pPr=para._p.get_or_add_pPr(); widow=OxmlElement('w:widowControl'); pPr.append(widow)

doc.core_properties.title='Protéger la valeur créée en open source — Étude d’une licence à seuil de 1M USD'
doc.core_properties.subject='Étude stratégique, juridique et économique d’une licence source-available à seuil de chiffre d’affaires'
doc.core_properties.author='Équipe de recherche — document préparé avec assistance IA'
doc.core_properties.keywords='Open Source, Source Available, Licence, GitHub, IA, Seuil de revenus'
doc.save(OUT)
print(OUT)
