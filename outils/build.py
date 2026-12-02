#!/usr/bin/env python3
"""Construit le site Technologie 5e à partir de l'export du Google Site."""
import json, os, re, shutil, sys

SRC = sys.argv[1]
OUT = sys.argv[2]
D = json.load(open(SRC, encoding="utf-8"))

def code(i, j=0):
    return [b for b in D[i]["blocks"] if b["k"] == "code"][j]["code"]

def drives(i):
    return [b for b in D[i]["blocks"] if b["k"] == "drive"]

def imgs(i):
    return [b["u"] for b in D[i]["blocks"] if b["k"] == "img"]

BACK = ('<a href="../index.html" style="position:fixed;bottom:16px;left:16px;z-index:99999;'
        'background:#0f5c4d;color:#fff;padding:10px 16px;border-radius:24px;'
        'font:600 14px system-ui,sans-serif;text-decoration:none;box-shadow:0 4px 14px rgba(0,0,0,.25)">'
        '← Retour au site</a>')

GC = '<script data-goatcounter="https://mrassi-techno5e.goatcounter.com/count" async src="//gc.zgo.at/count.js"></script>\n'

def write_activity(rel, html, title):
    if "<html" not in html[:400].lower():
        html = ('<!DOCTYPE html>\n<html lang="fr">\n<head>\n<meta charset="utf-8">\n'
                '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
                f'<title>{title}</title>\n</head>\n<body>\n{html}\n</body>\n</html>\n')
    if "</body>" in html:
        k = html.rfind("</body>")
        html = html[:k] + BACK + "\n" + GC + html[k:]
    else:
        html += BACK + GC
    p = os.path.join(OUT, rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w", encoding="utf-8").write(html)
    return rel

# ---------- types de documents Drive ----------
def dtype(name):
    n = name.lower()
    if n.endswith(".mp4"): return "VIDEO"
    if "synth" in n: return "SYNTHESE"
    if "correct" in n or "corrige" in n: return "CORRIGE"
    if "tuto" in n or "televerser" in n: return "TUTO"
    if "evaluation" in n: return "EVAL"
    if n.endswith(".pdf"): return "DOC"
    return "FICHIER"

def pretty(name):
    n = re.sub(r"^Drive, ", "", name).strip()
    n = re.sub(r"\.(pdf|mp4|ods|fls|url)$", "", n, flags=re.I)
    n = n.replace("_", " ").replace("  ", " ").strip()
    n = n.replace("D4INFORMATION", "D'INFORMATION").replace(" d erreur", " d'erreur")
    return n[:1].upper() + n[1:]

def ext(name):
    m = re.search(r"\.(\w+)$", name)
    return m.group(1).upper() if m else ""

# fichiers Drive remplacés par une version corrigée (ancien id -> nouvel id)
REMPLACE_DRIVE = {
    "1N4cz9giDiG25T83LHuxl2gDYRK-K0I4d": "1GSkzvu2XKSsQuIPlBHebjTBjnLOWpVbX",  # LAN-masque-IP-Fi : Kervallon -> PMF
}

def doc(b, titre=None, sous=None, typ=None):
    name = re.sub(r"^Drive, ", "", b["name"])
    t = typ or dtype(name)
    e = ext(name)
    s = sous or {"VIDEO": "Vidéo", "FICHIER": f"Fichier {e} à télécharger"}.get(t, f"Document {e}".strip())
    mode = "dl" if e in ("ODS", "FLS", "URL") else "view"
    return {"k": t, "t": titre or pretty(name), "s": s, "drive": REMPLACE_DRIVE.get(b["id"], b["id"]), "mode": mode}

SLIDES_ID = "1ydoKChR1IFuJVgbmaVKjpNWMtDw3E-uu6RLZyijVxrU"
SLIDES_COPY = f"https://docs.google.com/presentation/d/{SLIDES_ID}/copy"

def act(rel, html, titre, sous, typ="ACTIVITE"):
    # chaque élève doit créer SA copie du diaporama, pas modifier l'original partagé
    html = html.replace(f"https://docs.google.com/presentation/d/{SLIDES_ID}/edit?usp=sharing", SLIDES_COPY)
    write_activity(rel, html, titre)
    return {"k": typ, "t": titre, "s": sous, "h": rel}

def quiz(h, titre, sous="Quiz autocorrigé : je vois tout de suite si j'ai juste"):
    # lien direct vers le quiz qui se trouve à l'intérieur d'une page d'activité
    return {"k": "QUIZ", "t": titre, "s": sous, "h": h}

# ---------- contenu ----------
HERE = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(HERE, "pages_seq1.py"), encoding="utf-8").read())   # -> P
exec(open(os.path.join(HERE, "pages_seq2.py"), encoding="utf-8").read())
exec(open(os.path.join(HERE, "pages_seq3.py"), encoding="utf-8").read())
exec(open(os.path.join(HERE, "pages_seq4.py"), encoding="utf-8").read())

def pg(rel, sous, typ="DOC"):
    """Page HTML issue d'un PDF (ou page de consignes)."""
    titre, html = P[rel]
    write_activity(rel, html, titre)
    return {"k": typ, "t": titre, "s": sous, "h": rel}

ARCH = []   # [{"t": "Séquence ...", "seances": [{"t":..., "items":[doc...]}]}]

S = []

# ===== Séquence 1 =====
s1 = {"id": "seq1", "n": "1", "t": "Les données numériques",
      "o": ["Savoir où sont rangées les données numériques (ordinateur, clé USB, cloud…)",
            "Ranger ses fichiers dans des dossiers bien nommés (l'arborescence)",
            "Connaître les unités de taille d'un fichier : octet, Ko, Mo, Go",
            "Se protéger : mots de passe solides, repérer le phishing",
            "Respecter le travail des autres : plagiat et droit d'auteur"],
      "seances": []}
p = drives(2)
s1["seances"].append({"t": "Séance 1 — Où sont les données numériques ?", "items": [
    pg("seq1/c1_Consignes_Seance1.html", "Je commence ici : les étapes de la séance dans l'ordre", "CONSIGNES"),
    pg("seq1/d01_Situation_Qu_est_ce_qu_un_fichier.html", "Situation de départ : le message d'erreur du Digipad", "DOC"),
    act("seq1/01_Activite_Classeur_numerique_localisation_donnees.html", code(2),
        "Classeur numérique & localisation des données", "Activités 1 et 2 de la séance"),
    {"k": "ACTIVITE", "t": "Activité 2 — Mon diaporama « Mes données numériques »",
     "s": "Je crée ma copie du diaporama, je la renomme et je la range dans « 0_Rentrée »",
     "u": SLIDES_COPY, "go": "Créer mon diaporama ↗"},
    act("seq1/02_Tuto_Drive.html", code(3), "Tuto Drive", "Je crée mes dossiers de Technologie pas à pas", "TUTO"),
    pg("seq1/d02_Modele_Arborescence_Drive.html", "Le modèle à reproduire dans mon Drive", "DOC"),
    act("seq1/03_Tuto_video_Organiser_mon_Drive.html", code(4), "Tuto vidéo — Organiser mon Drive", "Je regarde et je fais pareil", "TUTO"),
    doc(drives(4)[0], "Vidéo : bien tenir son Drive en 5e", "Vidéo", "VIDEO"),
    pg("seq1/d03_Ranger_son_ordinateur_comme_son_armoire.html", "Disque, dossiers, fichiers : l'armoire de l'ordinateur", "SYNTHESE"),
    act("seq1/04_Jeu_Range_l_armoire_arborescence.html", code(5), "Range l'armoire ! Le jeu de l'arborescence", "Exercice interactif", "JEU"),
    pg("seq1/d04_Convertir_les_octets.html", "L'escalier des octets + 5 exercices corrigés", "DOC"),
    act("seq1/05_Synthese_Arborescence_Drive.html", code(6), "Synthèse — L'arborescence du Drive", "Je retiens l'essentiel de la séance 1", "SYNTHESE"),
    quiz("seq1/05_Synthese_Arborescence_Drive.html#quiz", "Quiz — Teste-toi : fichiers, dossiers et extensions"),
]})
A1 = [doc(p[0], "Activité 1 — Le classeur numérique", "Fiche d'activité (PDF)", "DOC"),
      doc(p[1], "Activité 2 — Où sont les données ?", "Fiche d'activité (PDF)", "DOC"),
      doc(p[2], "Séance 1 — Qu'est-ce qu'un fichier ?", "Fiche d'activité (PDF)", "DOC"),
      doc(p[3], "Activité 2 — Les données numériques", "Fiche d'activité (PDF)", "DOC"),
      doc(drives(3)[0], "Arborescence du Drive de Technologie 5e", "Modèle (PDF)", "DOC"),
      doc(drives(6)[0], "L'armoire et l'arborescence", "Synthèse (PDF)", "SYNTHESE"),
      doc(drives(6)[1], "Conversion des octets", "Exercice (PDF)", "DOC")]
p = drives(7)
s1["seances"].append({"t": "Séance 2 — Cybersécurité", "items": [
    pg("seq1/c2_Consignes_Seance2.html", "Je commence ici : les étapes de la séance dans l'ordre", "CONSIGNES"),
    pg("seq1/d05_Cybersecurite_Presentation.html", "À quoi sert la séquence cybersécurité ?", "DOC"),
    act("seq1/06_Seance2_Fichiers_taille_mots_de_passe.html", code(7), "Fichiers, taille & mots de passe", "Activité interactive de la séance 2"),
    quiz("seq1/06_Seance2_Fichiers_taille_mots_de_passe.html#quiz-taille", "Quiz — Fichier et taille"),
    pg("seq1/d06_Mots_de_passe_depasses.html", "Vidéos, recherches en équipe et bilan à compléter", "ACTIVITE"),
    pg("seq1/d07_Politique_gestion_mots_de_passe.html", "Les règles du collège pour les mots de passe", "DOC"),
    pg("seq1/d08_Que_faire_en_cas_de_cyberattaque.html", "Les 3 étapes clés", "DOC"),
    act("seq1/07_Synthese_Seance2_Cybersecurite.html", code(8), "Synthèse — Fichiers, taille et mots de passe", "Je retiens l'essentiel de la séance 2", "SYNTHESE"),
    quiz("seq1/06_Seance2_Fichiers_taille_mots_de_passe.html#quiz-mdp", "Quiz — Mots de passe et sécurité"),
]})
A2 = [doc(p[0], "Présentation : la cybersécurité", "PDF", "DOC"),
      doc(p[1], "Les mots de passe", "PDF", "DOC"),
      doc(p[2], "Politique de gestion des mots de passe", "PDF", "DOC"),
      doc(p[3], "Que faire en cas de cyberattaque ?", "PDF", "DOC")]
p = drives(9)
s1["seances"].append({"t": "Séance 3 — Le phishing (hameçonnage)", "items": [
    pg("seq1/c3_Consignes_Seance3.html", "Je commence ici : les étapes de la séance dans l'ordre", "CONSIGNES"),
    doc(p[3], "Le faux message « Réception colis »", "Vidéo", "VIDEO"),
    doc(p[2], "L'hameçonnage : comment pêcher un naïf ?", "Vidéo", "VIDEO"),
    pg("seq1/d09_Phishing_et_hameconnage.html", "Situation, enquête en équipe et bilan", "ACTIVITE"),
    act("seq1/08_Seance3_Phishing_hameconnage.html", code(9), "Phishing & hameçonnage", "Activité interactive : le mail suspect"),
    pg("seq1/d10_Netsim_Vol_d_identifiants.html", "Pour aller plus loin : comment le pirate vole les identifiants", "DOC"),
    act("seq1/09_Synthese_Seance3_Phishing.html", code(10), "Synthèse — Le phishing", "Je retiens l'essentiel de la séance 3", "SYNTHESE"),
    quiz("seq1/08_Seance3_Phishing_hameconnage.html#quiz-phishing", "Quiz — Phishing et hameçonnage"),
    quiz("seq1/09_Synthese_Seance3_Phishing.html#quiz", "Quiz d'entraînement — Le phishing"),
]})
A3 = [doc(p[0], "Le phishing", "PDF", "DOC"), doc(p[1], "Cyberattaque avec Netsim", "PDF", "DOC")]
p = drives(11)
s1["seances"].append({"t": "Séances 4 et 5 — Plagiat et droit d'auteur (Hadopi)",
    "note": ["Le logiciel BDnF s'installe directement sur la clé USB."], "items": [
    pg("seq1/c4_Consignes_Seances4_5.html", "Je commence ici : les étapes des séances dans l'ordre", "CONSIGNES"),
    pg("seq1/d11_Le_plagiat.html", "Les 2 situations, l'enquête et le bilan à compléter", "ACTIVITE"),
    doc(p[7], "Hadopi en vidéo", "Vidéo", "VIDEO"),
    doc(p[6], "Le plagiat expliqué en vidéo", "Vidéo", "VIDEO"),
    pg("seq1/d12_Hadopi_Fiche1_Oeuvre_protegee.html", "Synthèse Hadopi", "SYNTHESE"),
    pg("seq1/d13_Hadopi_Fiche6_Ressources_internet.html", "Synthèse Hadopi", "SYNTHESE"),
    pg("seq1/d14_Hadopi_Fiche7_Telechargement_illegal.html", "Synthèse Hadopi", "SYNTHESE"),
    doc(p[5], "Plagiat : une fraude courante", "Lien à ouvrir", "FICHIER"),
    act("seq1/10_Installer_BDnF.html", code(11, 0).replace("Clique sur le gros bouton rose <b>TÉLÉCHARGER L'APPLICATION</b>.</span></label></li></ul>", 'Clique sur le gros bouton rose <b>TÉLÉCHARGER L\'APPLICATION</b>.</span></label></li><li><label><input type="checkbox"> <span>💡 <b>Ça ne marche pas ?</b> Télécharge BDnF depuis le Drive du professeur (connecte-toi avec ton compte <b>ert.tn</b>) : <a href="https://drive.google.com/file/d/1w5sgu7g0HJgxvk0L0_h232tahA8jdP-3/view?usp=drive_link" target="_blank" rel="noopener"><code>📥 Télécharger BDnF (Drive)</code></a></span></label></li></ul>').replace('clique sur le lien du drive à gauche : <code>https://drive.google.com/file/d/1w5sgu7g0HJgxvk0L0_h232tahA8jdP-3/view?usp=drive_link</code>', 'Clique sur ce lien : <a href="https://bdnf.bnf.fr/fr" target="_blank" rel="noopener"><code>https://bdnf.bnf.fr/fr</code></a>'), "Installer BDnF", "Je mets le logiciel de BD sur ma clé USB", "LOGICIEL"),
    act("seq1/11_BDnF_BD_cyberharcelement.html", code(11, 1), "Fabrique ta BD sur le cyberharcèlement", "Activité avec le logiciel BDnF"),
    pg("seq1/d15_Evaluation_Cybersecurite.html", "Les questions de l'évaluation", "EVAL"),
]})
A45 = [doc(p[0], "Le plagiat", "PDF", "DOC"),
       doc(p[2], "Fiche 1 — Qu'est-ce qu'une œuvre protégée ?", "PDF", "SYNTHESE"),
       doc(p[4], "Fiche 6 — Trouver des ressources sur Internet", "PDF", "SYNTHESE"),
       doc(p[3], "Fiche 7 — Le téléchargement illégal", "PDF", "SYNTHESE"),
       doc(p[1], "Évaluation de la séquence", "PDF", "EVAL")]
ARCH.append({"t": "Séquence 1 — Les données numériques", "seances": [
    {"t": "Séance 1", "items": A1}, {"t": "Séance 2", "items": A2},
    {"t": "Séance 3", "items": A3}, {"t": "Séances 4 et 5", "items": A45}]})
s1["seances"].append({"t": "📝 Préparer l'évaluation", "items": [
    act("seq1/12_Fiche_revision_Fichiers_dossiers_cybersecurite.html", code(12),
        "Fiche de révision — Fichiers, dossiers & cybersécurité", "Tout ce qu'il faut savoir pour l'évaluation", "SYNTHESE"),
    quiz("seq1/12_Fiche_revision_Fichiers_dossiers_cybersecurite.html#quiz", "Exercices autocorrigés de révision", "QCM, vrai ou faux, conversions, extensions"),
]})
S.append(s1)

# ===== Séquence 2 =====
s2 = {"id": "seq2", "n": "2", "t": "Le réseau informatique",
      "o": ["Reconnaître le matériel d'un réseau : ordinateur, switch, routeur, serveur",
            "Comprendre à quoi sert une adresse IP",
            "Simuler un petit réseau avec le logiciel Filius",
            "Ajouter un ordinateur dans un réseau et lui donner une adresse"],
      "seances": []}
p = drives(14)
s2["seances"].append({"t": "Séance 1 — Découvrir le réseau", "img": imgs(14), "items": [
    pg("seq2/c1_Consignes_Seance1.html", "Je commence ici : les étapes de la séance dans l'ordre", "CONSIGNES"),
    pg("seq2/d01_Seance1_Decouvrir_le_reseau.html", "Situation, problème, enquête en équipe et bilan", "ACTIVITE"),
    {"k": "VIDEO", "t": "Vidéo : comment fonctionne un réseau ?", "s": "Vidéo YouTube", "yt": "5AVY6E-7yCc"},
    pg("seq2/d02_Le_reseau_du_college_LAN.html", "Station, serveur, switch, routeur… le rôle de chaque élément", "DOC"),
    # page écrite à la main (dans le dépôt, pas dans l'export du Google Site)
    {"k": "ACTIVITE", "t": "Notre présentation d'équipe — à compléter", "s": "Investigations : on répond aux problématiques avec du texte et un schéma, puis on présente", "h": "seq2/00_Seance1_Presentation_reseau.html"},
]})
B1 = [doc(p[0], "Fiche de la séance 1", "PDF", "DOC"), doc(p[1], "Le réseau du collège PMF", "PDF", "DOC")]
p = drives(15)
s2["seances"].append({"t": "Séance 2 — Le réseau du collège", "img": imgs(15),
    "note": ["Le logiciel Filius sert à simuler un réseau. Tu peux l'installer à la maison avec le lien ci-dessous."],
    "links": [["💾 Télécharger Filius (site officiel)", "https://freischlad.name/Herunterladen"]], "items": [
    pg("seq2/c2_Consignes_Seance2.html", "Je commence ici : les étapes de la séance dans l'ordre", "CONSIGNES"),
    pg("seq2/d03_Seance2_Cabler_et_depanner.html", "Problème 1 : câbler · Problème 2 : dépanner", "ACTIVITE"),
    pg("seq2/d04_Materiel_du_reseau_local.html", "Le matériel dans Filius et le test ping", "DOC"),
    pg("seq2/d05_Masque_et_adresse_IP.html", "L'adresse IP, le masque et les sous-réseaux", "DOC"),
    act("seq2/01_Seance2_Reseau_informatique_du_college.html", code(15), "Le réseau informatique du collège", "Activité interactive de la séance 2"),
    quiz("seq2/01_Seance2_Reseau_informatique_du_college.html#p-qcm", "QCM — Le réseau du collège"),
]})
B2 = [doc(p[0], "Fiche de la séance 2", "PDF", "DOC"), doc(p[1], "Le masque et l'adresse IP", "PDF", "DOC"), doc(p[2], "Le matériel du réseau", "PDF", "DOC")]
p = drives(16)
s2["seances"].append({"t": "Séance 3 — Ajouter un ordinateur au réseau", "items": [
    pg("seq2/c3_Consignes_Seance3.html", "Je commence ici : les étapes de la séance dans l'ordre", "CONSIGNES"),
    pg("seq2/d06_Seance3_Ajouter_une_station.html", "Ajouter, câbler, adresser et tester une station", "ACTIVITE"),
    doc(p[2], "Fichier Filius du réseau", "Fichier .fls à ouvrir avec Filius", "FICHIER"),
    act("seq2/02_Seance3_Ajouter_station_adresser_reseau.html", code(16), "Ajouter une station et donner les adresses", "Activité interactive de la séance 3"),
    pg("seq2/d07_Exercices_masque_et_adressage.html", "Plan d'adressage, masque, binaire — avec correction", "DOC"),
    quiz("seq2/02_Seance3_Ajouter_station_adresser_reseau.html#ex1", "Entraînement — Le plan d'adressage", "Exercices autocorrigés avec score"),
    quiz("seq2/02_Seance3_Ajouter_station_adresser_reseau.html#ex3", "Défi — Le binaire", "Exercices autocorrigés avec score"),
]})
B3 = [doc(p[0], "Fiche de la séance 3", "PDF", "DOC"), doc(p[1], "Entraînement : masque et adresse IP", "PDF", "DOC")]
p = drives(17)
s2["seances"].append({"t": "🧠 Synthèse de la séquence", "items": [
    pg("seq2/d08_Synthese_Architecture_reseau_Internet.html", "Ce que je dois retenir", "SYNTHESE"),
    pg("seq2/d09_Synthese_Adressage_IP.html", "Ce que je dois retenir", "SYNTHESE"),
    act("seq2/03_Synthese_Reseaux_informatiques.html", code(17), "Synthèse — Les réseaux informatiques", "Je retiens l'essentiel de la séquence", "SYNTHESE"),
    quiz("seq2/03_Synthese_Reseaux_informatiques.html#quiz", "Quiz final — Les réseaux informatiques"),
]})
BS = [doc(p[0], "L'architecture d'un réseau et d'Internet", "PDF", "SYNTHESE"), doc(p[1], "L'adressage IP", "PDF", "SYNTHESE")]
ARCH.append({"t": "Séquence 2 — Le réseau informatique", "seances": [
    {"t": "Séance 1", "items": B1}, {"t": "Séance 2", "items": B2},
    {"t": "Séance 3", "items": B3}, {"t": "Synthèses", "items": BS}]})
S.append(s2)

# ===== Séquence 3 =====
s3 = {"id": "seq3", "n": "3", "t": "Modélisation 3D : support de sac à dos",
      "o": ["Découvrir les procédés de fabrication",
            "Dessiner une pièce en 3D avec Onshape",
            "Tester la solidité d'une pièce (test de flexion)",
            "Choisir un matériau et une épaisseur adaptés",
            "Exporter sa pièce pour l'imprimer en 3D (fichier STL)"],
      "seances": []}
s3["seances"].append({"t": "Séances 0, 1 et 2 — Les procédés de fabrication", "items": [
    pg("seq3/c0_Consignes_Seances0_1_2.html", "Je commence ici : les étapes des séances dans l'ordre", "CONSIGNES"),
    pg("seq3/d01_Associer_un_procede_a_une_forme.html", "Usinage, découpage, formage — avec le corrigé", "DOC"),
    pg("seq3/d02_Mise_en_forme_des_materiaux.html", "Tous les procédés et leurs matériaux", "SYNTHESE"),
]})
s3["seances"].append({"t": "Initiation à Onshape", "img": imgs(21),
    "links": [["🧊 Aller sur Onshape (créer mon compte)", "https://www.onshape.com/fr/"]], "items": [
    pg("seq3/c1_Consignes_Initiation_Onshape.html", "Je commence ici : créer mon compte et découvrir Onshape", "CONSIGNES"),
    doc(drives(22)[0], "Tuto vidéo Onshape", "Vidéo", "VIDEO"),
    pg("seq3/d03_Cours_Modelisation_3D_Onshape.html", "Le cours complet (28 pages) avec sommaire", "DOC"),
    doc(drives(23)[0], "Simulation : la force et les matériaux", "Vidéo", "VIDEO"),
    pg("seq3/d04_Tuto_Onshape_modifier_epaisseur.html", "8 étapes en images", "TUTO"),
    pg("seq3/d05_Tuto_Onshape_modifier_materiau.html", "7 étapes en images", "TUTO"),
    pg("seq3/d06_Tuto_Onshape_exporter_STL.html", "6 étapes en images", "TUTO"),
]})
s3["seances"].append({"t": "Séance 3 — Pourquoi le support fléchit-il ?", "items": [
    pg("seq3/c4_Consignes_Seance4.html", "Je commence ici : les étapes de la séance dans l'ordre", "CONSIGNES"),
    pg("seq3/d09_Presentation_de_la_sequence.html", "Le problème et les 3 questions de la séquence", "DOC"),
    pg("seq3/d10_Seance4_Doc_eleve_Pourquoi_le_support_flechit.html", "Protocole, tableau de mesures et cahier des charges", "ACTIVITE"),
    pg("seq3/d11_Synthese_Seance4_Cahier_des_charges.html", "Cahier des charges, contraintes, exigences, ergonomie", "SYNTHESE"),
]})
s3["seances"].append({"t": "Séance 4 — Que se passe-t-il quand on force sur une pièce ?", "items": [
    pg("seq3/c5_Consignes_Seance5.html", "Je commence ici : les étapes de la séance dans l'ordre", "CONSIGNES"),
    pg("seq3/d12_Seance5_Doc_eleve_Sollicitation_mecanique.html", "4 cas à tester + l'effort trop fort", "ACTIVITE"),
    pg("seq3/d13_Synthese_Seance5_Flexion_torsion.html", "Tenue mécanique, flexion, torsion", "SYNTHESE"),
]})
s3["seances"].append({"t": "Séance 4 bis — Comparer deux solutions : le support et le crochet en S", "items": [
    pg("seq3/d15_Comparer_support_et_crochet_en_S.html", "J'observe, je teste et je compare avec le cahier des charges", "ACTIVITE"),
]})
s3["seances"].append({"t": "Séance 5 — Le test de flexion", "items": [
    pg("seq3/c3_Consignes_Seance3.html", "Je commence ici : les étapes de la séance dans l'ordre", "CONSIGNES"),
    pg("seq3/d07_Seance3_Doc_eleve_Simulation.html", "Matériau, épaisseur, export STL — questions à compléter", "ACTIVITE"),
    doc(drives(27)[0], "Le plugin de simulation sur Onshape", "Vidéo", "VIDEO"),
    pg("seq3/d08_Synthese_Seance3_Simulation.html", "Essai réel ou simulation", "SYNTHESE"),
]})
s3["seances"].append({"t": "✅ Correction de la séquence", "items": [
    pg("seq3/d14_Correction_de_la_sequence.html", "Les réponses des 3 documents élèves", "CORRIGE"),
]})
ARCH.append({"t": "Séquence 3 — Modélisation 3D : support de sac à dos", "seances": [
    {"t": "Séances 0, 1 et 2", "items": [doc(drives(19)[0], "Les procédés de fabrication", "Corrigé (PDF)", "CORRIGE")]},
    {"t": "Initiation à Onshape", "items": [doc(drives(21)[0], "Cours : la modélisation 3D avec Onshape", "PDF", "DOC"),
        doc(drives(24)[0], "Tutoriel : modifier l'épaisseur", "PDF", "TUTO"), doc(drives(24)[1], "Tutoriel : changer le matériau", "PDF", "TUTO"),
        doc(drives(24)[2], "Tutoriel : exporter en STL", "PDF", "TUTO")]},
    {"t": "Séance 3", "items": [doc(drives(28)[0], "Déroulement de la séance", "PDF", "DOC"), doc(drives(28)[1], "Document élève", "PDF", "DOC"),
        doc(drives(29)[0], "Synthèse de la séance 3", "PDF", "SYNTHESE"), doc(drives(29)[1], "La mise en forme des matériaux", "PDF", "SYNTHESE")]},
    {"t": "Séance 4", "items": [doc(drives(30)[0], "Déroulement de la séance", "PDF", "DOC"), doc(drives(30)[1], "Document élève", "PDF", "DOC"),
        doc(drives(31)[0], "Synthèse de la séance 4", "PDF", "SYNTHESE")]},
    {"t": "Séance 5", "items": [doc(drives(25)[0], "Déroulement de la séance « simulation »", "PDF", "DOC"), doc(drives(25)[1], "Document élève — séance « simulation »", "PDF", "DOC"),
        doc(drives(26)[0], "Synthèse de la séance « simulation »", "PDF", "SYNTHESE")]},
    {"t": "Correction", "items": [doc(drives(32)[0], "Correction : le support de sac", "PDF", "CORRIGE")]}]})
S.append(s3)

# ===== Séquence 4 =====
s4 = {"id": "seq4", "n": "4", "t": "Le robot mBot",
      "o": ["Décrire le robot : ses fonctions et ses solutions techniques",
            "Reconnaître la chaîne d'information et la chaîne d'énergie",
            "Programmer le robot avec mBlock et téléverser le programme",
            "Mesurer une distance avec le capteur à ultrasons",
            "Suivre un protocole et calculer un pourcentage d'erreur"],
      "seances": []}
s4["seances"].append({"t": "Introduction — Description du robot", "items": [
    pg("seq4/c0_Consignes_Introduction.html", "Je commence ici : les étapes dans l'ordre", "CONSIGNES"),
    pg("seq4/d01_Nomenclature_robot_mBot.html", "Vue éclatée et liste des pièces", "DOC"),
    pg("seq4/d02_Fonctions_et_solutions_techniques.html", "Quelle pièce assure chaque fonction ? — tableau à compléter", "ACTIVITE"),
]})
s4["seances"].append({"t": "Séance 1 — Découvrir le robot et le programmer", "items": [
    pg("seq4/c1_Consignes_Seance1.html", "Je commence ici : les étapes de la séance dans l'ordre", "CONSIGNES"),
    pg("seq4/d03_Tuto_Televerser_un_programme.html", "Envoyer le programme de l'ordinateur au robot", "TUTO"),
    pg("seq4/d04_Chaine_information_energie_mBot.html", "Je range chaque pièce dans sa fonction (avec vérification)", "ACTIVITE"),
]})
p = drives(37)
s4["seances"].append({"t": "Séance 2 — Comparer distance programmée et distance mesurée", "items": [
    pg("seq4/c2_Consignes_Seance2.html", "Je commence ici : les étapes de la séance dans l'ordre", "CONSIGNES"),
    pg("seq4/d05_Suivre_un_protocole.html", "Le protocole de mesure en photos + tableau", "ACTIVITE"),
    pg("seq4/d03_Tuto_Televerser_un_programme.html", "Envoyer le programme de l'ordinateur au robot", "TUTO"),
    pg("seq4/d06_Synthese_Seance2_Capteur_ultrasons.html", "Capteur, ultrasons, protocole", "SYNTHESE"),
]})
p3 = drives(38)
s4["seances"].append({"t": "Séance 3 — Le pourcentage d'erreur", "items": [
    pg("seq4/c3_Consignes_Seance3.html", "Je commence ici : les étapes de la séance dans l'ordre", "CONSIGNES"),
    pg("seq4/d07_Calculer_le_pourcentage_d_erreur.html", "Avec le tableur (et un calculateur pour tester)", "ACTIVITE"),
    doc(p3[3], "Tableur : calcul du pourcentage d'erreur", "Fichier .ods à télécharger", "FICHIER"),
    doc(p3[4], "Faire un graphique sur Google Sheets", "Vidéo", "VIDEO"),
    pg("seq4/d08_Synthese_Seance3_Performances.html", "Aucun objet n'est parfait : l'écart acceptable", "SYNTHESE"),
    act("seq4/01_Synthese_Protocole_capteur_ultrasons.html", code(39), "Synthèse — Le protocole avec le capteur à ultrasons", "Je retiens l'essentiel de la séance 3", "SYNTHESE"),
]})
s4["seances"].append({"t": "🧠 Synthèse de la séquence", "items": [
    act("seq4/02_Synthese_Fonctions_solutions_capteurs.html", code(40), "Synthèse — Fonctions, solutions et capteurs", "Je retiens l'essentiel de la séquence", "SYNTHESE"),
]})
ARCH.append({"t": "Séquence 4 — Le robot mBot", "seances": [
    {"t": "Introduction", "items": [doc(drives(34)[0], "La nomenclature du robot mBot", "PDF", "DOC"), doc(drives(34)[1], "Des fonctions aux solutions techniques", "PDF", "DOC")]},
    {"t": "Séance 1", "items": [doc(drives(35)[0], "Déroulement de la séance 1", "PDF", "DOC"), doc(drives(35)[1], "Téléverser un programme dans le mBot", "PDF", "TUTO"),
        doc(drives(36)[0], "La chaîne d'information et d'énergie du mBot", "PDF (corrigé)", "CORRIGE")]},
    {"t": "Séance 2", "items": [doc(p[0], "Déroulement de la séance 2", "PDF", "DOC"), doc(p[2], "Suivre un protocole", "PDF", "TUTO"),
        doc(p[3], "Téléverser un programme dans le mBot", "PDF", "TUTO"), doc(p[1], "Éléments de synthèse — séance 2", "PDF", "SYNTHESE")]},
    {"t": "Séance 3", "items": [doc(p3[0], "Déroulement de la séance 3", "PDF", "DOC"), doc(p3[2], "Calculer un pourcentage d'erreur", "PDF", "TUTO"),
        doc(p3[1], "Éléments de synthèse — séance 3", "PDF", "SYNTHESE")]}]})
S.append(s4)

data = json.dumps(S, ensure_ascii=False, indent=0)
tpl = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "index_template.html"), encoding="utf-8").read()
open(os.path.join(OUT, "index.html"), "w", encoding="utf-8").write(tpl.replace("/*DATA*/[]", data).replace("/*ARCH*/[]", json.dumps(ARCH, ensure_ascii=False)))
open(os.path.join(OUT, ".nojekyll"), "w").write("")
import importlib.util as _u
_sp = _u.spec_from_file_location("ameliorer", os.path.join(os.path.dirname(os.path.abspath(__file__)), "ameliorer.py"))
_m = _u.module_from_spec(_sp); _sp.loader.exec_module(_m); _m.run(OUT)
n = sum(len(x["items"]) for s in S for x in s["seances"])
print("ressources:", n, "activités HTML:", sum(1 for s in S for x in s["seances"] for i in x["items"] if "h" in i))
