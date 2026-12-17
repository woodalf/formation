#!/usr/bin/env python3
"""Documents commerciaux Boussole de paix — 2027."""
from pathlib import Path
from docx import Document
from docx.shared import Pt, Cm, RGBColor, Emu
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

OUT = Path("/home/user/documents")
OUT.mkdir(exist_ok=True)

INK = RGBColor(0x1A, 0x17, 0x14)
COPPER = RGBColor(0xB5, 0x68, 0x3A)
FOREST = RGBColor(0x2C, 0x4A, 0x3E)
MUTED = RGBColor(0x4E, 0x46, 0x3C)


def set_run(run, size=11, bold=False, color=INK, italic=False, name="Calibri"):
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.italic = italic
    run.font.color.rgb = color
    run.font.name = name
    r = run._element
    rPr = r.get_or_add_rPr()
    rFonts = rPr.find(qn("w:rFonts"))
    if rFonts is None:
        rFonts = OxmlElement("w:rFonts")
        rPr.append(rFonts)
    rFonts.set(qn("w:ascii"), name)
    rFonts.set(qn("w:hAnsi"), name)
    rFonts.set(qn("w:eastAsia"), name)


def shade_cell(cell, hex_color):
    tc = cell._tePr if hasattr(cell, "_tePr") else cell._tc
    tcPr = tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:fill"), hex_color)
    shd.set(qn("w:val"), "clear")
    tcPr.append(shd)


def set_cell_border(cell):
    tc = cell._tc
    tcPr = tc.get_or_add_tcPr()
    tcBorders = OxmlElement("w:tcBorders")
    for edge in ("top", "left", "bottom", "right"):
        el = OxmlElement(f"w:{edge}")
        el.set(qn("w:val"), "single")
        el.set(qn("w:sz"), "4")
        el.set(qn("w:color"), "D5CBB8")
        tcBorders.append(el)
    tcPr.append(tcBorders)


def new_doc():
    d = Document()
    s = d.sections[0]
    s.top_margin = Cm(1.8)
    s.bottom_margin = Cm(1.8)
    s.left_margin = Cm(2.0)
    s.right_margin = Cm(2.0)
    normal = d.styles["Normal"]
    normal.font.name = "Calibri"
    normal.font.size = Pt(11)
    normal.font.color.rgb = INK
    return d


def header_footer(d, subtitle):
    h = d.sections[0].header
    p = h.paragraphs[0]
    r = p.add_run("Boussole de paix  ·  Formations 2027")
    set_run(r, 9, color=COPPER, italic=True)
    f = d.sections[0].footer
    p = f.paragraphs[0]
    r = p.add_run(subtitle + "  ·  document de travail, chiffres indicatifs")
    set_run(r, 8, color=MUTED)


def h1(d, text):
    p = d.add_paragraph()
    r = p.add_run(text)
    set_run(r, 26, True, FOREST, name="Georgia")
    p.paragraph_format.space_after = Pt(6)


def h2(d, text):
    p = d.add_paragraph()
    r = p.add_run(text)
    set_run(r, 16, True, COPPER, name="Georgia")
    p.paragraph_format.space_before = Pt(16)
    p.paragraph_format.space_after = Pt(6)


def h3(d, text):
    p = d.add_paragraph()
    r = p.add_run(text)
    set_run(r, 13, True, FOREST)
    p.paragraph_format.space_before = Pt(10)


def body(d, text, italic=False):
    p = d.add_paragraph()
    r = p.add_run(text)
    set_run(r, 11, italic=italic, color=MUTED if italic else INK)
    p.paragraph_format.space_after = Pt(6)
    return p


def bullet(d, text):
    p = d.add_paragraph(style="List Bullet")
    p.clear()
    r = p.add_run(text)
    set_run(r, 11)


def table(d, rows, header=True):
    t = d.add_table(rows=len(rows), cols=len(rows[0]))
    t.autofit = True
    for i, row in enumerate(rows):
        for j, val in enumerate(row):
            cell = t.rows[i].cells[j]
            cell.text = ""
            p = cell.paragraphs[0]
            r = p.add_run(str(val))
            set_run(r, 10, bold=(header and i == 0))
            set_cell_border(cell)
            if header and i == 0:
                shade_cell(cell, "2C4A3E")
                r.font.color.rgb = RGBColor(0xF3, 0xEE, 0xE4)
            elif i % 2 == 1:
                shade_cell(cell, "F3EEE4")
    d.add_paragraph()
    return t


def cover_line(d, text):
    p = d.add_paragraph()
    r = p.add_run(text)
    set_run(r, 12, color=MUTED)
    p.paragraph_format.space_after = Pt(2)


# ---------------------------------------------------------------------------
# 01 Catalogue
# ---------------------------------------------------------------------------
def catalogue():
    d = new_doc()
    header_footer(d, "Catalogue commercial trilingue")
    cover_line(d, "Père Alphonse Owoudou, SDB  ·  docteur en psychologie (UPS, Rome)")
    h1(d, "Boussole de paix")
    body(d, "Catalogue des formations 2027  ·  FR · IT · EN  ·  base en Italie", italic=True)
    body(d, "Mission : aider les personnes, les équipes et les associations à mieux communiquer, à mieux vivre leurs différences, à agir avec intégrité et à se ressourcer. Promesse : des formations concrètes, dans un cadre bienveillant et éthique. Groupes de 10 à 15. Méthode : 20 % d’apports, 50 % de pratique, 30 % de cas réels.")

    h2(d, "Marchés et langues")
    table(d, [
        ["Langue", "Marché principal", "Format prioritaire", "Canaux"],
        ["Italien", "Italie : associations, PME, écoles, communes, paroisses", "Présentiel + ligne", "CSV, réseaux locaux, LinkedIn"],
        ["Français", "France, Belgique, Suisse, Luxembourg, Québec, Afrique francophone, francophones d’Italie", "En ligne ; retraite en Italie", "ONG, fédérations, webinaires, Facebook, LinkedIn"],
        ["Anglais", "Expatriés en Italie, ONG internationales, organisations européennes", "En ligne + retraite", "LinkedIn, webinaires, réseaux d’expatriés"],
    ])
    body(d, "Une langue = un marché. Adapter les exemples et le cadre légal ; ne pas traduire mot à mot.")

    h2(d, "Catalogue")
    items = [
        ("1.1 Psychologie de l’acheteur et vente relationnelle (2 j.)",
         "Motivations d’achat, biais cognitifs en usage éthique, découverte des besoins, objections, clôture. Livrables : fiche de découverte, guide d’objections, charte de vente éthique."),
        ("2.1 Communication interpersonnelle et gestion des conflits (2 j.) — pilote mois 1-2",
         "Écoute, assertivité, anatomie du conflit, désescalade, médiation simple. Livrables : trame de conversation difficile, protocole de médiation."),
        ("2.2 Différences interpersonnelles et diversité (1 j.)",
         "Culture, génération, personnalité, valeurs. Malentendus et règles de coopération."),
        ("2.3 Jugements et préjugés (1 j.)",
         "Jugement rapide, stéréotypes, biais implicites, intervention face à un propos discriminatoire."),
        ("3.1 Lutte contre la corruption, éthique et conformité (1 à 2 j.)",
         "Mécanismes psychologiques, cadre légal du pays, cartographie des risques, signalement. Italie : l. 190/2012, d.lgs. 231/2001, d.lgs. 24/2023 — à vérifier avec un juriste. International : Convention ONU contre la corruption."),
        ("3.2 Prévention des dépendances et soutien aux proches (1 à 2 j.)",
         "Sensibilisation et orientation, pas une prise en charge. En Italie : SerD. À valider avec un professionnel de santé."),
        ("4. Retraite « Retrouver le sens » (3 j. résidentiels, Italie)",
         "Transitions de vie. Sans prosélytisme. 12 à 15 personnes. Langue principale selon les inscriptions."),
    ]
    for title, desc in items:
        h3(d, title)
        body(d, desc)

    h2(d, "Sur mesure")
    for x in [
        "Atelier d’une demi-journée : cohésion d’équipe et communication",
        "Gouvernance associative : conflits au conseil d’administration",
        "Animation de groupes de parole et de bénévoles",
        "Accueil et écoute des bénéficiaires",
        "Abonnement annuel association : 2 400 € (4 demi-journées + 1 webinaire par trimestre)",
    ]:
        bullet(d, x)

    h2(d, "Catalogo / Catalogue (titoli)")
    table(d, [
        ["FR", "IT", "EN"],
        ["Vente relationnelle éthique", "Vendita relazionale etica", "Ethical relational selling"],
        ["Communication et conflits", "Comunicazione e conflitti", "Communication and conflict"],
        ["Différences et diversité", "Differenze e diversità", "Differences and diversity"],
        ["Jugements et préjugés", "Giudizi e pregiudizi", "Judgements and prejudice"],
        ["Éthique et corruption", "Etica e corruzione", "Ethics and corruption"],
        ["Prévention des dépendances", "Prevenzione delle dipendenze", "Addiction prevention"],
        ["Retraite : retrouver le sens", "Ritiro: ritrovare il senso", "Retreat: finding meaning"],
    ])
    d.save(OUT / "01_Catalogue_commercial.docx")


# ---------------------------------------------------------------------------
# 02 Fiches pédagogiques
# ---------------------------------------------------------------------------
def fiches():
    d = new_doc()
    header_footer(d, "Fiches pédagogiques")
    h1(d, "Fiches pédagogiques")
    body(d, "À joindre aux conventions de formation. Public commun : 10 à 15 personnes. Évaluation : questionnaire avant/après + plan d’action individuel.", italic=True)

    fiches_data = [
        {
            "code": "2.1",
            "titre": "Communication interpersonnelle et gestion des conflits",
            "duree": "14 h / 2 jours",
            "objectifs": [
                "Distinguer faits, ressenti, besoin et demande",
                "Pratiquer l’écoute active et l’assertivité",
                "Cartographier un conflit (positions / intérêts)",
                "Mener une désescalade et une médiation simple",
            ],
            "j1": "Composantes de la communication ; écoute ; expression de soi ; styles (passif, agressif, manipulateur, assertif) ; ateliers en trios.",
            "j2": "Anatomie du conflit ; réactions habituelles ; techniques de désescalade ; négociation d’un accord ; cas du groupe.",
            "livrables": "Trame de conversation difficile ; protocole de médiation simple.",
        },
        {
            "code": "1.1",
            "titre": "Psychologie de l’acheteur et vente relationnelle",
            "duree": "14 h / 2 jours",
            "objectifs": [
                "Identifier motivations et biais sans les détourner",
                "Conduire un entretien de découverte",
                "Traiter une objection et conclure de façon éthique",
            ],
            "j1": "Besoins, peurs, valeurs, statut ; biais (ancrage, preuve sociale, aversion à la perte) ; profils ; découverte des besoins.",
            "j2": "Bénéfices ; objections ; prix et silence ; clôture et suivi ; jeux de rôle filmés ; plan à 30 jours.",
            "livrables": "Fiche de découverte ; guide d’objections ; charte de vente éthique.",
        },
        {
            "code": "2.2",
            "titre": "Différences interpersonnelles et diversité",
            "duree": "7 h / 1 jour",
            "objectifs": [
                "Nommer les sources de différence sans essentialiser",
                "Repérer un malentendu interculturel ou intergénérationnel",
                " co-construire des règles de coopération",
            ],
            "j1": "Matin : culture, génération, personnalité, valeurs, genre, croyances. Après-midi : malentendus, jeux de rôle, règles de groupe.",
            "j2": "—",
            "livrables": "Carte des styles et règles de coopération.",
        },
        {
            "code": "2.3",
            "titre": "Jugements et préjugés",
            "duree": "7 h / 1 jour",
            "objectifs": [
                "Décrire le jugement rapide et les biais implicites",
                "Suspendre un jugement dans un échange réel",
                "Intervenir face à un propos discriminatoire",
            ],
            "j1": "Matin : stéréotypes, préjugés, discrimination. Après-midi : stratégies, intervention, plan personnel.",
            "j2": "—",
            "livrables": "Plan personnel de changement.",
        },
        {
            "code": "3.1",
            "titre": "Lutte contre la corruption, éthique et conformité",
            "duree": "7 à 14 h / 1 à 2 jours",
            "objectifs": [
                "Définir corruption, conflit d’intérêts, trafic d’influence",
                "Repérer les mécanismes psychologiques de rationalisation",
                "Esquisser une cartographie des risques et un plan d’intégrité",
            ],
            "j1": "Définitions ; psychologie ; cadre légal du pays + standards internationaux ; cartographie ; dilemmes.",
            "j2": "Code de conduite ; cadeaux ; signalement et lanceurs d’alerte ; rôle des dirigeants. Sensibilisation, pas un audit juridique.",
            "livrables": "Carte des risques (pédagogique) et pistes de politique interne.",
        },
        {
            "code": "3.2",
            "titre": "Prévention des dépendances et soutien aux proches",
            "duree": "7 à 14 h / 1 à 2 jours",
            "objectifs": [
                "Distinguer usage, abus, dépendance",
                "Repérer signes d’alerte et mythes",
                "Conduire un premier entretien d’écoute et orienter",
            ],
            "j1": "Substances, écrans, jeu, travail ; facteurs de risque et de protection ; écoute ; entretien motivationnel de base.",
            "j2": "Ressources locales (SerD en Italie) ; proches et codépendance ; prévention en milieu associatif, scolaire, professionnel. Ne remplace pas un soin.",
            "livrables": "Fiche d’orientation et limites du rôle.",
        },
        {
            "code": "4",
            "titre": "Retraite psycho-spirituelle « Retrouver le sens »",
            "duree": "3 jours résidentiels",
            "objectifs": [
                "Faire un bilan de vie dans un cadre confidentiel",
                "Traverser une perte ou une transition",
                "Formuler des intentions et un suivi à 3 mois",
            ],
            "j1": "Se poser : cadre, respiration, bilan, marche silencieuse.",
            "j2": "Traverser : deuils, écriture, cercle, méditation, silence. Jour 3 : valeurs, intentions, clôture. Sans prosélytisme. Fiche de santé. Référent en cas de détresse.",
            "livrables": "Intentions écrites et rendez-vous de suivi.",
        },
    ]
    for f in fiches_data:
        h2(d, f"{f['code']}  —  {f['titre']}")
        body(d, f"Durée : {f['duree']}")
        h3(d, "Objectifs")
        for o in f["objectifs"]:
            bullet(d, o.strip())
        h3(d, "Déroulement")
        body(d, f"Jour 1 / temps principal : {f['j1']}")
        if f["j2"] != "—":
            body(d, f"Jour 2 / suite : {f['j2']}")
        h3(d, "Livrables")
        body(d, f["livrables"])
        body(d, "Prérequis : aucun, sauf motivation à participer aux exercices. Modalités : présentiel Italie ou visio. Langue : FR, IT ou EN selon la session.")

    d.save(OUT / "02_Fiches_pedagogiques.docx")


# ---------------------------------------------------------------------------
# 03 Argumentaire + plan commercial
# ---------------------------------------------------------------------------
def argumentaire():
    d = new_doc()
    header_footer(d, "Argumentaire et plan commercial")
    h1(d, "Argumentaire et plan commercial")
    body(d, "Année 1 (2027)  ·  base Italie  ·  FR + IT dès le départ, EN dès le départ (renfort à partir du mois 5 si la charge l’impose).", italic=True)

    h2(d, "Positionnement")
    body(d, "Formations humaines et pratiques, fondées sur la psychologie, accessibles aux petites structures. Ni cabinet de conformité, ni développement personnel hors-sol : des outils pour le lendemain, dans un cadre éthique.")
    h3(d, "Phrase d’accroche (30 secondes)")
    body(d, "FR : « J’aide les équipes et les associations à parler vrai, à habiter leurs différences et à agir avec intégrité — par des formations courtes, concrètes, en français, italien ou anglais. »")
    body(d, "IT : « Aiuto équipe e associazioni a parlare chiaro, ad abitare le differenze e ad agire con integrità, con formazioni brevi e concrete, in italiano, francese o inglese. »")
    body(d, "EN : “I help teams and associations speak clearly, live their differences and act with integrity — through short, practical courses in English, French or Italian.”")

    h2(d, "Entonnoir")
    for x in [
        "Questionnaire « Boussole de paix » (déjà en ligne) → prise de conscience",
        "Webinaire gratuit d’1 h (un thème / mois × 3 langues)",
        "Rendez-vous de diagnostic 30 min",
        "Proposition sur mesure",
        "Formation",
        "Bilan à 3 mois → cycle, abonnement ou retraite",
    ]:
        bullet(d, x)

    h2(d, "Canaux")
    table(d, [
        ["Priorité", "Action", "Volume année 1"],
        ["1", "Réseau direct (associations, PME, écoles)", "30 à 50 rendez-vous en 3 mois"],
        ["2", "Webinaires gratuits trilingues", "11 thèmes × 3 langues = 33 séances (août off)"],
        ["3", "LinkedIn (IT/EN) et Facebook (FR)", "2 publications / semaine"],
        ["4", "Partenariats CSV, fédérations, chambres, communautés", "10 structures dès le pilote"],
        ["5", "Parrainage 10 %", "Permanent"],
        ["6", "Appels d’offres et fonds de formation", "Selon accréditation"],
    ])

    h2(d, "Calendrier d’offre (sessions payantes)")
    table(d, [
        ["Mois", "Offre", "Langues"],
        ["1–2", "Conception, statut, assurance, pilote 2.1 à tarif réduit", "IT + FR"],
        ["3–4", "Lancement 2.1 + premières intra associations", "IT présentiel, FR en ligne"],
        ["5–6", "1.1 vente éthique ; 2.2 ; 2.3", "IT, FR, EN en ligne"],
        ["7–9", "3.1 corruption ; 3.2 dépendances", "IT, FR, EN — entreprises, ONG, institutions"],
        ["10–11", "Première retraite en Italie", "Langue majoritaire des inscrits"],
        ["12", "Bilan, témoignages, catalogue année 2", "3 langues"],
    ])

    h2(d, "Budget indicatif année 1")
    table(d, [
        ["Revenus (scénario réaliste)", "Calcul", "€"],
        ["3 sessions inter 2 jours", "3 × 10 × 450", "13 500"],
        ["5 intra d’un jour", "5 × 1 600", "8 000"],
        ["4 ateliers associations", "4 × 600", "2 400"],
        ["1 retraite", "12 × 750", "9 000"],
        ["Total revenus", "", "32 900"],
        ["Charges hors rémunération", "", "14 900"],
        ["Marge disponible (rémunération, impôts, réinvestissement)", "", "≈ 18 000"],
    ])

    h2(d, "Indicateurs")
    table(d, [
        ["Indicateur", "Objectif année 1"],
        ["Sessions réalisées", "12 à 15"],
        ["Participants", "150 à 200"],
        ["Satisfaction", "> 90 %"],
        ["Gain perçu avant/après", "≥ 30 %"],
        ["Clients récurrents", "30 %"],
        ["Remplissage inter", "> 75 %"],
        ["Marge par session", "> 40 %"],
    ])

    h2(d, "Risques")
    for x in [
        "Remplissage : ouvrir les inscriptions 6 à 8 semaines avant, seuil 8 personnes.",
        "Sujets sensibles : cadre de confidentialité, orienteur partenaire (addictologie, droit).",
        "Responsabilité : assurance pro, convention, règlement intérieur, consentement.",
        "Crédibilité : validation par des partenaires, témoignages du pilote.",
        "Surcharge de conception : 2 à 3 formations d’abord (2.1, puis 1.1 et 2.3).",
    ]:
        bullet(d, x)

    h2(d, "Prochaines étapes (30 jours)")
    for i, x in enumerate([
        "Choisir la date du pilote 2.1 (italien présentiel + français en ligne si besoin).",
        "Valider statut juridique et assurance avec un comptable italien.",
        "Renseigner l’e-mail de contact dans website/js/config.js.",
        "Contacter 10 structures (CSV, associations, écoles, paroisses).",
        "Annoncer le webinaire de janvier 2027 dans les 3 langues.",
        "Préparer supports 2.1 (FR, puis IT, puis EN).",
    ], 1):
        bullet(d, f"{i}. {x}")

    d.save(OUT / "03_Argumentaire_plan_commercial.docx")


# ---------------------------------------------------------------------------
# 04 Calendrier webinaires
# ---------------------------------------------------------------------------
def calendrier():
    d = new_doc()
    header_footer(d, "Calendrier webinaires 2027")
    h1(d, "Calendrier trilingue des webinaires — 2027")
    body(d, "Durée : 1 heure. Gratuit, sur inscription. Heure : 18:00 CET (12:00 au Québec). Mardi = français, mercredi = italien, jeudi = anglais. Août : pause (Ferragosto). Chaque séance ouvre l’entonnoir vers un diagnostic de 30 minutes.", italic=True)

    rows = [
        ["Mois", "Thème FR / IT / EN", "FR", "IT", "EN", "Canaux"],
        ["01", "Cinq clés pour désamorcer un conflit", "mar 12 jan", "mer 13 jan", "jeu 14 jan", "Lancement — LinkedIn + CSV + ONG"],
        ["02", "Écouter vraiment", "mar 9 fév", "mer 10 fév", "jeu 11 fév", "Suite pilote 2.1"],
        ["03", "S’affirmer sans agresser", "mar 9 mar", "mer 10 mar", "jeu 11 mar", "Lancement officiel"],
        ["04", "La conversation difficile", "mar 13 avr", "mer 14 avr", "jeu 15 avr", "Intra associations"],
        ["05", "Convaincre sans manipuler", "mar 11 mai", "mer 12 mai", "jeu 13 mai", "Ouverture pôle vente"],
        ["06", "Reconnaître ses préjugés", "mar 8 juin", "mer 9 juin", "jeu 10 juin", "Facebook FR + LinkedIn"],
        ["07", "Travailler avec nos différences", "mar 13 juil", "mer 14 juil", "jeu 15 juil", "Réseaux expatriés EN"],
        ["08", "Pause — contenus courts seulement", "—", "—", "—", "Posts, pas de live"],
        ["09", "Intégrité au quotidien", "mar 14 sep", "mer 15 sep", "jeu 16 sep", "Entreprises, ONG, institutions"],
        ["10", "Parler à une personne en difficulté de dépendance", "mar 12 oct", "mer 13 oct", "jeu 14 oct", "Partenaires santé / SerD (orientation)"],
        ["11", "Traverser une transition de vie", "mar 9 nov", "mer 10 nov", "jeu 11 nov", "Teaser retraite"],
        ["12", "Ce que nous emportons en 2028", "mar 14 déc", "mer 15 déc", "jeu 16 déc", "Témoignages, année 2"],
    ]
    table(d, rows)

    h2(d, "Canaux par langue")
    table(d, [
        ["Langue", "Canaux", "Note"],
        ["FR", "ONG, fédérations, webinaires, Facebook, LinkedIn", "Afrique francophone : tarif solidaire, horaire CET OK"],
        ["IT", "CSV, réseaux associatifs, LinkedIn, communes, paroisses", "Présentiel ensuite en région"],
        ["EN", "LinkedIn, plateformes de webinaires, réseaux d’expatriés, ONG", "Public Italie + européen + mondial"],
    ])

    h2(d, "Trame type d’un webinaire (60 min)")
    for x in [
        "0–5 min : cadre, confidentialité, tour express",
        "5–20 min : 3 apports concrets (pas un cours)",
        "20–40 min : exercice en binômes (breakout) ou cas",
        "40–50 min : questions",
        "50–60 min : invitation au diagnostic 30 min + prochaine formation",
    ]:
        bullet(d, x)

    h2(d, "Opérationnel")
    for x in [
        "Ouvrir les inscriptions 3 semaines avant chaque séance.",
        "Même lien d’inscription que le site (formulaire), puis envoi du lien visio.",
        "Replay éventuel 7 jours, non public pour les sujets sensibles (3.1, 3.2, retraite).",
        "Si moins de 6 inscrits 5 jours avant : reporter, ne pas annuler sans proposition de date.",
        "Charge : 33 heures d’animation + préparation. Si trop lourd, fusionner FR+IT certains mois et garder EN à partir de mai.",
    ]:
        bullet(d, x)

    d.save(OUT / "04_Calendrier_webinaires_2027.docx")


# ---------------------------------------------------------------------------
# 05 Plan d'action
# ---------------------------------------------------------------------------
def plan_action():
    d = new_doc()
    header_footer(d, "Plan d’action année 1")
    h1(d, "Plan d’action — 12 mois")
    body(d, "Pilote = formation 2.1. Ne pas concevoir tout le catalogue avant d’avoir formé un premier groupe.", italic=True)

    h2(d, "Mois 1–2 — Fondations")
    for x in [
        "Statut professionnel italien (P. IVA, régime) avec un commercialista.",
        "Assurance responsabilité civile professionnelle.",
        "Vérifier si les fonds interprofessionnels exigent un organisme accrédité.",
        "Rédiger fiche 2.1 + supports FR, puis IT.",
        "Fixer date pilote, tarif réduit, seuil de 8.",
        "10 prises de contact partenaires.",
        "E-mail de contact renseigné sur le site.",
        "Premier webinaire (janvier) annoncé dans 3 langues.",
    ]:
        bullet(d, x)

    h2(d, "Mois 3–4 — Lancement")
    for x in [
        "Session 2.1 tarif plein.",
        "2 à 3 intra associations.",
        "Recueillir témoignages et avant/après.",
        "Webinaires mars–avril.",
    ]:
        bullet(d, x)

    h2(d, "Mois 5–9 — Extension")
    for x in [
        "Ouvrir 1.1, 2.2, 2.3 puis 3.1 et 3.2.",
        "EN en ligne confirmé (déjà proposé dès janvier en soft launch).",
        "Partenaires juriste (3.1) et addictologie (3.2).",
        "Réponse sélective aux appels d’offres.",
    ]:
        bullet(d, x)

    h2(d, "Mois 10–12 — Retraite et bilan")
    for x in [
        "Retraite 12–15 personnes, lieu nature en Italie.",
        "2 bourses zone 3 maximum.",
        "Bilan chiffré, révision tarifs à 6 mois puis à 12 mois.",
        "Catalogue année 2.",
    ]:
        bullet(d, x)

    h2(d, "Checklist juridique et éthique (Italie)")
    for x in [
        "Loi 190/2012 (prévention de la corruption) — citation pédagogique, pas un conseil.",
        "D.lgs. 231/2001 (responsabilité des entités) — idem.",
        "D.lgs. 24/2023 (whistleblowing, transposition directive UE 2019/1937) — idem.",
        "Dépendances : orientation SerD, pas de clinique.",
        "RGPD : données du formulaire uniquement pour répondre.",
        "Retraite : consentement, fiche santé, clause de non-substitution au soin, absence de prosélytisme.",
    ]:
        bullet(d, x)

    d.save(OUT / "05_Plan_action_annee_1.docx")


# ---------------------------------------------------------------------------
# 06 Excel tarifs
# ---------------------------------------------------------------------------
def excel_tarifs():
    wb = Workbook()
    thin = Border(
        left=Side(style="thin", color="D5CBB8"),
        right=Side(style="thin", color="D5CBB8"),
        top=Side(style="thin", color="D5CBB8"),
        bottom=Side(style="thin", color="D5CBB8"),
    )
    fill_h = PatternFill("solid", fgColor="2C4A3E")
    fill_a = PatternFill("solid", fgColor="F3EEE4")
    fill_c = PatternFill("solid", fgColor="B5683A")
    font_h = Font(name="Calibri", bold=True, color="F3EEE4")
    font_n = Font(name="Calibri", color="1A1714")
    font_title = Font(name="Calibri", bold=True, size=16, color="2C4A3E")

    sheets = {
        "FR": {
            "title": "Grille tarifaire 2027 — Boussole de paix",
            "zones": [
                ["Zone", "Coefficient", "Pays (exemples)"],
                [1, 1.0, "Italie, France, Belgique, Luxembourg, Suisse, Allemagne, Canada, Royaume-Uni, Irlande, États-Unis"],
                [2, 0.7, "Europe du Sud et de l’Est, Maghreb, Liban, Amérique latine"],
                [3, 0.4, "Afrique subsaharienne francophone, Haïti, pays à faible revenu"],
            ],
            "offers_h": ["Offre", "Zone 1", "Zone 2", "Zone 3", "Unité"],
            "note": "Remises cumulées max 30 %. Associations 25–40 % sans descendre sous Z3. Intra présentiel hors Italie = Z1 + déplacement. Prix au 1er janv. 2027, révision à 6 mois. Vérifier TVA avec un comptable. 2 bourses max sur la retraite Z3.",
        },
        "IT": {
            "title": "Listino 2027 — Boussole de paix",
            "zones": [
                ["Zona", "Coefficiente", "Paesi (esempi)"],
                [1, 1.0, "Italia, Francia, Belgio, Lussemburgo, Svizzera, Germania, Canada, Regno Unito, Irlanda, Stati Uniti"],
                [2, 0.7, "Europa meridionale e orientale, Maghreb, Libano, America Latina"],
                [3, 0.4, "Africa subsahariana francofona, Haiti, paesi a basso reddito"],
            ],
            "offers_h": ["Offerta", "Zona 1", "Zona 2", "Zona 3", "Unità"],
            "note": "Sconti cumulati max 30 %. Associazioni 25–40 % senza scendere sotto Z3. Intra in presenza fuori Italia = Z1 + viaggio. Prezzi 1° gen. 2027, revisione a 6 mesi. IVA da verificare. Max 2 borse ritiro Z3.",
        },
        "EN": {
            "title": "Fee grid 2027 — Boussole de paix",
            "zones": [
                ["Zone", "Coefficient", "Countries (examples)"],
                [1, 1.0, "Italy, France, Belgium, Luxembourg, Switzerland, Germany, Canada, UK, Ireland, United States"],
                [2, 0.7, "Southern & Eastern Europe, Maghreb, Lebanon, Latin America"],
                [3, 0.4, "Francophone sub-Saharan Africa, Haiti, low-income countries"],
            ],
            "offers_h": ["Offer", "Zone 1", "Zone 2", "Zone 3", "Unit"],
            "note": "Stacked discounts capped at 30%. Associations 25–40% never below Z3. In-person in-house outside Italy = Z1 + travel. Prices 1 Jan 2027, review at 6 months. Check VAT. Max 2 retreat scholarships in Z3.",
        },
    }
    units = {
        "FR": ["€ / pers.", "€ / pers.", "€ / pers.", "€ / groupe", "€ / groupe", "€ / pers.", "€ / groupe", "€ / pers."],
        "IT": ["€ / pers.", "€ / pers.", "€ / pers.", "€ / gruppo", "€ / gruppo", "€ / pers.", "€ / gruppo", "€ / pers."],
        "EN": ["€ / person", "€ / person", "€ / person", "€ / group", "€ / group", "€ / person", "€ / group", "€ / person"],
    }
    offer_names = {
        "FR": [
            "En ligne, formation 2 jours (inter)",
            "En ligne, formation 1 jour (inter)",
            "En ligne, cycle 3 modules + certificat",
            "En ligne, intra 1 jour (≤15)",
            "En ligne, atelier demi-journée (groupe)",
            "Présentiel Italie, 2 jours (inter)",
            "Présentiel Italie, intra 1 jour",
            "Retraite 3 jours en Italie",
        ],
        "IT": [
            "Online, formazione 2 giorni (inter)",
            "Online, formazione 1 giorno (inter)",
            "Online, ciclo 3 moduli + attestato",
            "Online, intra 1 giorno (≤15)",
            "Online, laboratorio mezza giornata",
            "In presenza Italia, 2 giorni (inter)",
            "In presenza Italia, intra 1 giorno",
            "Ritiro 3 giorni in Italia",
        ],
        "EN": [
            "Online, 2-day open course",
            "Online, 1-day open course",
            "Online, 3-module certified cycle",
            "Online, 1-day in-house (≤15)",
            "Online, half-day in-house",
            "In person Italy, 2-day open course",
            "In person Italy, 1-day in-house",
            "3-day retreat in Italy",
        ],
    }
    numbers = [
        [340, 240, 135],
        [190, 135, 75],
        [850, 600, 340],
        [1200, 840, 480],
        [700, 490, 280],
        [450, None, None],
        [1600, None, None],
        [750, 750, 400],
    ]

    first = True
    for code, meta in sheets.items():
        ws = wb.active if first else wb.create_sheet(code)
        if first:
            ws.title = code
            first = False
        ws["A1"] = meta["title"]
        ws["A1"].font = font_title
        ws.merge_cells("A1:E1")
        ws["A2"] = meta["note"]
        ws["A2"].alignment = Alignment(wrap_text=True)
        ws.merge_cells("A2:E2")
        ws.row_dimensions[2].height = 48

        start = 4
        for r, row in enumerate(meta["zones"]):
            for c, val in enumerate(row, 1):
                cell = ws.cell(start + r, c, val)
                cell.font = font_h if r == 0 else font_n
                cell.fill = fill_h if r == 0 else (fill_a if r % 2 else PatternFill())
                cell.border = thin
                cell.alignment = Alignment(wrap_text=True, vertical="center")

        start2 = 9
        for c, val in enumerate(meta["offers_h"], 1):
            cell = ws.cell(start2, c, val)
            cell.font = font_h
            cell.fill = fill_h
            cell.border = thin
        for i, name in enumerate(offer_names[code]):
            ws.cell(start2 + 1 + i, 1, name).font = font_n
            ws.cell(start2 + 1 + i, 1).border = thin
            for j, n in enumerate(numbers[i]):
                cell = ws.cell(start2 + 1 + i, 2 + j, n if n is not None else "—")
                cell.font = font_n
                cell.border = thin
                if isinstance(n, int):
                    cell.number_format = '#,##0 "€"'
            ws.cell(start2 + 1 + i, 5, units[code][i]).border = thin
            if i % 2:
                for c in range(1, 6):
                    ws.cell(start2 + 1 + i, c).fill = fill_a

        ws.cell(19, 1, "Cycle présentiel 3 modules (Z1)").border = thin
        ws.cell(19, 2, 1100).number_format = '#,##0 "€"'
        ws.cell(20, 1, "Abonnement annuel association").border = thin
        ws.cell(20, 2, 2400).number_format = '#,##0 "€"'
        ws.cell(21, 1, "Intra présentiel fourchette / giorno").border = thin
        ws.cell(21, 2, "1 500–2 000 €")

        ws.column_dimensions["A"].width = 48
        ws.column_dimensions["B"].width = 14
        ws.column_dimensions["C"].width = 14
        ws.column_dimensions["D"].width = 14
        ws.column_dimensions["E"].width = 56

    # Budget sheet
    ws = wb.create_sheet("Budget Y1")
    ws["A1"] = "Budget prévisionnel année 1 — scénario réaliste"
    ws["A1"].font = font_title
    budget = [
        ["Poste", "Calcul", "Montant €"],
        ["3 inter 2 jours", "3 × 10 × 450", 13500],
        ["5 intra 1 jour", "5 × 1600", 8000],
        ["4 ateliers associations", "4 × 600", 2400],
        ["1 retraite", "12 × 750", 9000],
        ["Total revenus", "", 32900],
        ["Conception et supports", "", 1500],
        ["Salles inter", "", 2500],
        ["Retraite (lieu, repas, matériel)", "", 5400],
        ["Communication et site", "", 2500],
        ["Assurance, juridique, comptabilité, outils", "", 2000],
        ["Qualité, imprévus 5 %", "", 1000],
        ["Total charges (hors rémunération formateur)", "", 14900],
        ["Marge disponible", "", 18000],
    ]
    for i, row in enumerate(budget, 3):
        for c, val in enumerate(row, 1):
            cell = ws.cell(i, c, val)
            cell.border = thin
            cell.font = font_h if i == 3 or row[0].startswith("Total") or row[0].startswith("Marge") else font_n
            if i == 3:
                cell.fill = fill_h
            if c == 3 and isinstance(val, int):
                cell.number_format = '#,##0'
        if i == 3:
            pass
    ws.column_dimensions["A"].width = 52
    ws.column_dimensions["B"].width = 18
    ws.column_dimensions["C"].width = 14

    wb.save(OUT / "06_Grille_tarifaire_2027.xlsx")


# ---------------------------------------------------------------------------
# 00 programme 12 mois (document maître)
# ---------------------------------------------------------------------------
def programme():
    d = new_doc()
    header_footer(d, "Programme 12 mois")
    h1(d, "Programme de formations et plan commercial — 12 mois")
    body(d, "Document de travail — chiffres indicatifs en euros. Base : Italie. Langues : français, italien, anglais.", italic=True)
    body(d, "Voir aussi : 01 Catalogue · 02 Fiches · 03 Argumentaire · 04 Calendrier webinaires · 05 Plan d’action · 06 Grille tarifaire.")
    h2(d, "Vision")
    body(d, "Mission : mieux communiquer, vivre les différences, agir avec intégrité, se ressourcer. Public : associations et ONG, PME, écoles, collectivités, groupes communautaires et religieux, équipes de vente, particuliers (retraite).")
    h2(d, "Démarches en Italie")
    for x in [
        "Choisir le statut (P. IVA, régime fiscal) avec un commercialista.",
        "Assurance responsabilité professionnelle.",
        "Vérifier l’accréditation éventuellement exigée par les fonds interprofessionnels.",
        "Retraite : première édition en Italie, langue principale selon les inscriptions.",
    ]:
        bullet(d, x)
    d.save(OUT / "00_Programme_12_mois.docx")


if __name__ == "__main__":
    catalogue()
    fiches()
    argumentaire()
    calendrier()
    plan_action()
    excel_tarifs()
    programme()
    print("OK", list(OUT.glob("*")))
