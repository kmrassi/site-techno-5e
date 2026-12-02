# -*- coding: utf-8 -*-
# Pages HTML de la séquence 3 (Modélisation 3D : support de sac à dos).
# Chargé après pages_seq1.py et pages_seq2.py (réutilise page, card, go, blank, FICHE, P, fig, row).

def livret(prefix, n, alt):
    """Document affiché page par page (images), pour les documents très illustrés."""
    nav = '<div class="pr" style="justify-content:flex-start;flex-wrap:wrap">' + "".join(
        f'<a class="go alt" style="margin:2px;padding:3px 10px" href="#p{i}">{i}</a>' for i in range(1, n + 1)) + '</div>'
    pages = "".join(
        f'<figure id="p{i}" style="scroll-margin-top:10px"><a href="img/{prefix}_p{i:02d}.jpg" target="_blank" rel="noopener">'
        f'<img src="img/{prefix}_p{i:02d}.jpg" alt="{alt} — page {i}" loading="lazy" style="width:100%;max-width:820px"></a>'
        f'<figcaption>Page {i} / {n} · clique sur la page pour l\'agrandir</figcaption></figure>' for i in range(1, n + 1))
    return (nav if n > 3 else "") + pages

def tableau_mesures(label="Masse en kg"):
    cols = [2, 4, 6, 8, 10, 12, 14, 16, 18]
    return ("<div style=\"overflow-x:auto\"><table><tr><th>" + label + "</th>" + "".join(f"<td><b>{c}</b></td>" for c in cols) + "</tr>"
            "<tr><th>Déplacement en mm</th>" + "".join(f'<td><input class="r" style="min-width:0;width:48px"></td>' for _ in cols) + "</tr></table></div>")

RANGE3 = lambda s, a: (f'<div class="rendu">📤 <b>Je rends mon travail :</b> je réponds aux questions dans un <b>Google Doc</b>, rangé dans mon Drive : '
                       f'<b>Modélisation_3D_onshape › {s} › {a}</b>.</div>')

# =====================================================================
# SÉANCES 0, 1 ET 2 — Procédés de fabrication
# =====================================================================
P["seq3/c0_Consignes_Seances0_1_2.html"] = ("Consignes — Séances 0, 1 et 2", page(
 "Séquence 3 · Séances 0, 1 et 2 · Consignes", "📋 Ce que je dois faire pendant les séances 0, 1 et 2",
 "Les procédés de fabrication : je conçois et je fabrique mon support de sac au Fab Lab.",
 card("🎯 À la fin de ces séances, je sais…", "<ul><li>reconnaître les grands <b>procédés de fabrication</b> : usinage, découpage, formage, moulage, impression 3D ;</li><li>associer un procédé à une <b>forme</b>, une <b>machine</b> et un <b>outil</b> ;</li><li>utiliser les machines du <b>Fab Lab</b> pour fabriquer mon support.</li></ul>")
 + card("✏️ Je suis les étapes dans l'ordre", '<ol class="steps">'
   '<li><b class="t">Le défi</b>Je dois <b>concevoir et fabriquer mon propre support de sac</b> pour la classe, capable de porter mon sac à dos. Les matériaux sont fournis par le professeur.</li>'
   '<li><b class="t">Je découvre les machines du Fab Lab</b>Le professeur présente les machines en classe. Je note leur nom et ce qu\'elles font.</li>'
   '<li><b class="t">J\'associe un procédé à une forme</b>Je complète le tableau des procédés (perçage, sciage, fraisage, cisaillage, poinçonnage, pliage, formage), puis je vérifie avec la correction.<br>' + go("d01_Associer_un_procede_a_une_forme.html", "🛠️ Les procédés de fabrication") + '</li>'
   '<li><b class="t">Je retiens les procédés</b>Je lis la synthèse « Mise en forme des matériaux ».<br>' + go("d02_Mise_en_forme_des_materiaux.html", "🧠 Mise en forme des matériaux") + '</li>'
   '<li><b class="t">Je fabrique mon support</b>Avec les machines disponibles au Fab Lab, je conçois et je fabrique mon modèle de support de sac à dos.</li>'
   '</ol>')
))

P["seq3/d01_Associer_un_procede_a_une_forme.html"] = ("Associer un procédé de fabrication à une forme", page(
 "Séquence 3 · Séances 0, 1 et 2 · Corrigé", "🛠️ Associer un procédé de fabrication à une forme", "Usinage, découpage, formage : procédé, opération, machine, outil et forme obtenue",
 card("Les 3 familles de procédés", "<table><tr><th>Procédé</th><th>Ce qui se passe</th><th>Opérations</th></tr>"
   "<tr><td><b>Usinage</b></td><td>On <b>enlève de la matière</b>, avec des <b>copeaux</b>.</td><td>Perçage (trou cylindrique, perceuse à colonne + foret) · Sciage (débit, mise à longueur, scie + lame) · Fraisage (fraiseuse + fraise)</td></tr>"
   "<tr><td><b>Découpage</b></td><td>On <b>enlève de la matière</b>, mais <b>sans copeaux</b>.</td><td>Cisaillage (cisaille + lames) · Poinçonnage (poinçonneuse + poinçon et matrice)</td></tr>"
   "<tr><td><b>Formage</b></td><td>On <b>déforme</b> la matière <b>sans en enlever</b> (pas de copeaux).</td><td>Pliage des plastiques (thermoplieuse, pliage à chaud, fil chauffant) · Formage des plastiques (thermoformeuse, formage à chaud, moule)</td></tr></table>")
 + card("La fiche complète (avec les formes obtenues)", livret("p012_procedes_corrige", 2, "Tableau des procédés de fabrication"))
))

P["seq3/d02_Mise_en_forme_des_materiaux.html"] = ("Synthèse — Mise en forme des matériaux", page(
 "Séquence 3 · Ce que je dois retenir", "🧠 Mise en forme des matériaux", "Comment on donne sa forme à une pièce, et avec quels matériaux",
 card("L'essentiel", "<ul><li><b>Par enlèvement de matière</b> : sciage, perçage, usinage (fraisage, tournage). On part d'un bloc (le <b>brut</b>) et on enlève de la matière.</li>"
   "<li><b>Par découpe</b> : cisaillage, poinçonnage. On coupe la matière, souvent des matériaux de <b>faible épaisseur</b>.</li>"
   "<li><b>Par déformation</b> : emboutissage, thermopliage, thermoformage. On <b>déforme</b> la matière, souvent en la <b>chauffant</b>.</li>"
   "<li><b>Par fusion</b> : moulage par injection (et injection + soufflage pour les pièces creuses comme les bouteilles). La matière est <b>liquide</b> et prend la forme du moule.</li>"
   "<li><b>Par addition de matière</b> : <b>l'impression 3D</b>. On dépose de fines couches de matière les unes sur les autres (plastique ABS ou PLA, béton…).</li></ul>")
 + card("Les fiches détaillées", livret("s4_mise_en_forme", 4, "Mise en forme des matériaux"))
))

# =====================================================================
# INITIATION À ONSHAPE
# =====================================================================
P["seq3/c1_Consignes_Initiation_Onshape.html"] = ("Consignes — Initiation à Onshape", page(
 "Séquence 3 · Initiation à Onshape · Consignes", "📋 Ce que je dois faire pour démarrer avec Onshape",
 "Onshape est le logiciel de modélisation 3D en ligne que j'utilise pour dessiner et tester mon support.",
 card("✏️ Je suis les étapes dans l'ordre", '<ol class="steps">'
   '<li><b class="t">Je crée mon compte Onshape</b>Je m\'inscris avec mon adresse mail <b>ert.tn</b>.<br>' + go("https://www.onshape.com/fr/", "🧊 Aller sur Onshape", new=True) + '</li>'
   '<li><b class="t">Je regarde le tuto vidéo</b>Il me montre comment me repérer dans Onshape (la vidéo est dans la liste de la séance).</li>'
   '<li><b class="t">Je découvre les outils de dessin</b>Je feuillette le cours : l\'environnement, l\'esquisse, les outils de dessin et de contraintes, l\'extrusion…<br>' + go("d03_Cours_Modelisation_3D_Onshape.html", "📘 Le cours Onshape") + '</li>'
   '<li><b class="t">Je garde les 3 tutoriels sous la main</b>Ils me serviront à la séance du test de flexion.<br>' + go("d04_Tuto_Onshape_modifier_epaisseur.html", "Épaisseur", True) + ' ' + go("d05_Tuto_Onshape_modifier_materiau.html", "Matériau", True) + ' ' + go("d06_Tuto_Onshape_exporter_STL.html", "Exporter en STL", True) + '</li>'
   '</ol>')
))

P["seq3/d03_Cours_Modelisation_3D_Onshape.html"] = ("Cours — La modélisation 3D avec Onshape", page(
 "Séquence 3 · Cours", "📘 Cours de modélisation 3D sur Onshape", "28 pages pour apprendre à dessiner en 3D. Je clique sur un numéro pour aller directement à la page.",
 card("📑 Sommaire", "<ul><li><a href=\"#p3\">L'environnement</a> (pages 3-4)</li><li><a href=\"#p5\">Conception : l'esquisse</a> (pages 5-9)</li><li><a href=\"#p10\">Les outils de contraintes</a> (pages 10-11)</li><li><a href=\"#p12\">Les fonctions de création volumique</a> : extrusion, révolution, balayage, multi-sections (pages 12-17)</li><li><a href=\"#p18\">Les fonctions de finition</a> : congé, chanfrein, dépouille, coque (pages 18-20)</li><li><a href=\"#p21\">Les fonctions de modification</a> : répétition, miroir, découpe (pages 21-25)</li><li><a href=\"#p26\">Les fonctions de création d'élément</a> : plan, hélice… (pages 26-28)</li></ul>"
   '<div class="info">💡 <b>Astuce :</b> pour dessiner plus facilement sur un plan, j\'appuie sur la touche <b>N</b> du clavier : le plan se met face à moi.</div>')
 + livret("onshape_cours", 28, "Cours Onshape")
))

def _tuto(rel, titre, img, etapes):
    P[rel] = (titre, page("Séquence 3 · Tutoriel Onshape", "🧊 " + titre, "Je suis les étapes : les numéros rouges sur les captures montrent où cliquer.",
        card("Les étapes", "<ol>" + "".join(f"<li>{e}</li>" for e in etapes) + "</ol>")
        + card("En images", f'<figure><a href="img/{img}" target="_blank" rel="noopener"><img src="img/{img}" alt="{titre}"></a><figcaption>Clique sur l\'image pour l\'agrandir</figcaption></figure>')))

_tuto("seq3/d04_Tuto_Onshape_modifier_epaisseur.html", "Comment modifier l'épaisseur du support ?", "tuto_epaisseur_p01.jpg",
      ["Cliquer sur le composant souhaité.", "Faire un <b>clic droit</b> sur « <b>Esquisse 2</b> ».", "Cliquer sur « <b>Modificateur</b> ».",
       "Faire un <b>double clic</b> sur la valeur à modifier.", "Remplacer la valeur.", "Valider (✔ vert).", "Sélectionner l'<b>assemblage</b>.", "Observer le résultat (le déplacement)."])
_tuto("seq3/d05_Tuto_Onshape_modifier_materiau.html", "Comment modifier le matériau d'un composant ?", "tuto_materiau_p01.jpg",
      ["Cliquer sur le composant souhaité.", "Faire un <b>clic droit</b> sur le composant.", "Cliquer sur « <b>Modifier le matériau</b> ».",
       "Sélectionner le matériau souhaité.", "Valider le matériau.", "Sélectionner l'<b>assemblage</b>.", "Observer le résultat."])
_tuto("seq3/d06_Tuto_Onshape_exporter_STL.html", "Comment exporter en STL pour imprimer ?", "tuto_stl_p01.jpg",
      ["Cliquer sur le composant souhaité.", "Faire un <b>clic droit</b> sur « <b>Support sac à dos</b> ».", "Cliquer sur « <b>Exportateur</b> ».",
       "Sélectionner le format « <b>STL</b> ».", "Sélectionner la résolution « <b>Fin</b> ».", "Cliquer sur « <b>Exportateur</b> »."])

# =====================================================================
# SÉANCE 5 — Simulation (document élève « séance 3 »)
# =====================================================================
P["seq3/c3_Consignes_Seance3.html"] = ("Consignes — Séance 5", page(
 "Séquence 3 · Séance 5 · Consignes", "📋 Ce que je dois faire pendant la séance 5",
 "Le test de flexion en simulation : comment rendre le support conforme au cahier des charges ?",
 card("🎯 À la fin de la séance, je sais…", "<ul><li>utiliser une <b>simulation</b> pour tester la solidité d'une pièce ;</li><li>choisir le bon <b>matériau</b> et la bonne <b>épaisseur</b> ;</li><li>exporter ma pièce en <b>STL</b> pour l'imprimer en 3D.</li></ul>")
 + card("✏️ Je suis les étapes dans l'ordre", '<ol class="steps">'
   '<li><b class="t">Je me rappelle nos hypothèses (5 min)</b>Le professeur rappelle les solutions proposées : changer le matériau, l\'épaisseur ou la forme du support.</li>'
   '<li><b class="t">Je change le matériau</b>Dans Onshape, j\'ouvre l\'assemblage du support et je remplace le PLA par de l\'acier. J\'observe le déplacement.<br>' + go("d07_Seance3_Doc_eleve_Simulation.html", "📄 Mon document élève") + ' ' + go("d05_Tuto_Onshape_modifier_materiau.html", "🧊 Tuto matériau", True) + '</li>'
   '<li><b class="t">Je cherche la bonne épaisseur</b>Je fais des essais en suivant le protocole, jusqu\'à ce que le déplacement soit <b>juste en dessous de 4 mm</b>.<br>' + go("d04_Tuto_Onshape_modifier_epaisseur.html", "🧊 Tuto épaisseur", True) + '</li>'
   '<li><b class="t">J\'exporte et j\'imprime</b>Je fais valider mon résultat par le professeur, puis j\'exporte le fichier en STL pour imprimer le support.<br>' + go("d06_Tuto_Onshape_exporter_STL.html", "🧊 Tuto STL", True) + '</li>'
   '<li><b class="t">Pour aller plus loin</b>Je teste mon nouveau support imprimé avec des masses (de 2 kg en 2 kg) et je compare avec la simulation.</li>'
   '<li><b class="t">Bilan et synthèse</b>Je fais le bilan avec le professeur et je lis la synthèse.<br>' + go("d08_Synthese_Seance3_Simulation.html", "🧠 Synthèse") + '</li>'
   '</ol>')
 + RANGE3("séance_3", "Activité_3")
))

P["seq3/d07_Seance3_Doc_eleve_Simulation.html"] = ("Séance 5 — Document élève", page(
 "Séquence 3 · Séance 5 · Document élève", "🧊 Comment rendre le support conforme au cahier des charges ?", "Le support de sac à dos · Cycle 4 · Niveau cinquième", FICHE
 + card("", row("support_3d.jpg", "Support de sac en 3D sur la table", "<p>Nous avons vu à la séance précédente qu'on peut agir sur plusieurs <b>paramètres</b> pour rendre le support plus résistant :</p><ul><li>modifier le <b>matériau</b> ;</li><li>modifier l'<b>épaisseur</b> ;</li><li>modifier la <b>forme</b>.</li></ul><p>Nous allons vérifier ces hypothèses avec un <b>outil de simulation</b>.</p>", 260)
   + '<div class="info"><b>Objectif :</b> par équipe, tester les 2 premières hypothèses en simulation pour choisir la meilleure solution.</div>')
 + card("I. Je modifie le matériau du support", "<p>J'ouvre l'assemblage du support dans <b>Onshape</b> et je remplace le <b>PLA</b> par de l'<b>acier</b>, puis j'observe le résultat. " + go("d05_Tuto_Onshape_modifier_materiau.html", "🧊 Tuto matériau", True) + "</p>"
   "<p><b>Est-ce que le support en acier serait conforme au cahier des charges</b> (déplacement maximum de 4 mm) ?</p><textarea></textarea>"
   "<p><b>Est-ce que cette solution est envisageable ici ?</b> Je justifie ma réponse.</p><textarea></textarea>")
 + card("II. Je modifie l'épaisseur du support", "<p><b>Objectif :</b> avec le protocole ci-dessous, je fais des tests en simulation dans Onshape pour trouver l'<b>épaisseur idéale</b> du support.</p>"
   + row("protocole_simulation.jpg", "Protocole de test : modifier l'épaisseur, relancer l'analyse, le déplacement est-il inférieur à 4 mm ?",
         "<p>J'ouvre le fichier <b>Assemblage du support</b> dans Onshape et je fais les différents tests. " + go("d04_Tuto_Onshape_modifier_epaisseur.html", "🧊 Tuto épaisseur", True) + "</p>"
         '<div class="info"><b>Aide :</b> la déformation doit être <b>juste inférieure à 4 mm</b>. On peut augmenter l\'épaisseur de 1 mm en 1 mm, mais aussi de 0,5 mm en 0,5 mm, ou même moins… Mettre 10 mm n\'est pas forcément le mieux si 9 mm suffisent !</div>', 170)
   + "<p><b>Quelle épaisseur doit avoir mon support pour être conforme au cahier des charges ?</b></p><textarea></textarea>"
   "<p><b>Quels problèmes cela peut-il causer si l'épaisseur n'est pas la bonne ?</b></p><textarea></textarea>"
   '<div class="rendu">✅ Une fois le support conforme, je fais <b>valider</b> mon résultat par le professeur, puis j\'envoie le fichier au format <b>STL</b> pour imprimer le support. ' + go("d06_Tuto_Onshape_exporter_STL.html", "🧊 Tuto STL", True) + '</div>')
 + card("🚀 Pour aller plus loin", "<p>Je vérifie le comportement de mon <b>nouveau support</b> : je le charge de <b>2 kg en 2 kg</b> et je note le déplacement.</p>" + tableau_mesures("Poids en kg")
   + "<p><b>Je compare</b> mes résultats avec ceux de la simulation. Le déplacement réel est-il conforme à la simulation ? Le support a-t-il résisté à la charge demandée de <b>17 kg</b> ?</p><textarea></textarea>"
   "<p><b>Pourquoi y a-t-il des différences</b> entre la simulation et la réalité ?</p><textarea></textarea>")
 + RANGE3("séance_3", "Activité_3")
))

P["seq3/d08_Synthese_Seance3_Simulation.html"] = ("Synthèse — La simulation de tenue mécanique", page(
 "Séquence 3 · Séance 5 · Synthèse", "🧠 Tester un objet : essai réel ou simulation", "Compétence : utiliser une simulation fournie pour valider la tenue mécanique d'un matériau",
 card("Ce que je dois retenir", "<p>La <b>tenue mécanique</b> d'un matériau ou d'un objet technique peut être vérifiée de 2 façons :</p><ul><li>en faisant des <b>tests réels</b> ;</li><li>en faisant une <b>simulation</b> sur ordinateur.</li></ul>"
   '<div class="retenir"><b>La simulation de tenue mécanique</b> permet de <b>prévoir</b> comment un matériau va se comporter quand on lui applique des forces, <b>sans le tester en vrai</b>. Elle montre les <b>déformations</b> et calcule la <b>résistance à la rupture</b>.</div>')
 + card("Les avantages de la simulation", "<ul><li>On <b>gagne du temps et de l'argent</b> : pas besoin de faire des essais réels longs et chers.</li><li>On peut tester des situations <b>difficiles ou dangereuses</b> qu'on ne pourrait pas reproduire en vrai.</li><li>On peut <b>comparer plusieurs solutions</b> (matériaux, épaisseurs, formes) facilement.</li></ul>")
))

# =====================================================================
# SÉANCE 4 — Document élève « séance 1 » : pourquoi le support fléchit ?
# =====================================================================
P["seq3/c4_Consignes_Seance4.html"] = ("Consignes — Séance 3", page(
 "Séquence 3 · Séance 3 · Consignes", "📋 Ce que je dois faire pendant la séance 3",
 "Pourquoi le support de sac à dos fléchit-il trop ?",
 card("🎯 À la fin de la séance, je sais…", "<ul><li>lire un <b>cahier des charges</b> (exigences, contraintes) ;</li><li>suivre un <b>protocole de test</b> et mesurer un déplacement ;</li><li>dire si un objet est <b>conforme</b> ou non, et proposer des solutions.</li></ul>")
 + card("✏️ Je suis les étapes dans l'ordre", '<ol class="steps">'
   '<li><b class="t">Je découvre le problème (10 min)</b>Un support de sac est fixé sur le bord de la table. J\'observe ce qui se passe quand on accroche un sac et je le note.<br>' + go("d09_Presentation_de_la_sequence.html", "📘 Présentation de la séquence", True) + ' ' + go("d10_Seance4_Doc_eleve_Pourquoi_le_support_flechit.html", "📄 Mon document élève") + '</li>'
   '<li><b class="t">Je teste le support avec mon équipe</b>Je suis le protocole : je pèse les sacs, je les accroche et je mesure le déplacement de l\'extrémité avec le réglet. Je complète le tableau.</li>'
   '<li><b class="t">Je compare avec le cahier des charges</b>Avec le document 1, je réponds aux questions : le support est-il conforme ?</li>'
   '<li><b class="t">Bilan</b>Je propose des solutions, le professeur valide, puis je lis la synthèse.<br>' + go("d11_Synthese_Seance4_Cahier_des_charges.html", "🧠 Synthèse") + '</li>'
   '</ol>')
 + RANGE3("séance_1", "Activité_1")
))

P["seq3/d09_Presentation_de_la_sequence.html"] = ("Le support de sac à dos — Présentation", page(
 "Séquence 3 · Présentation", "🎒 Le support de sac à dos", "Cycle 4 · Niveau cinquième",
 card("Le problème", "<p>Un <b>support de sac à dos</b> fixé sur le bord de la table de classe <b>se déforme beaucoup</b>, et il peut même <b>casser</b> quand on y accroche un sac. Nous voulons comprendre <b>pourquoi</b> et le <b>modifier</b> pour que ça n'arrive plus.</p>")
 + card("Les 3 questions de la séquence", "<ol><li><b>Pourquoi le support fléchit-il trop ?</b> J'enquête avec le support et le cahier des charges pour savoir s'il respecte les exigences.</li><li><b>Que se passe-t-il quand on applique une force sur une pièce ?</b> Je fais des tests sur différents échantillons et je propose des solutions.</li><li><b>Comment rendre le support conforme au cahier des charges ?</b> Je teste mes solutions en <b>simulation</b> sur ordinateur pour choisir la meilleure.</li></ol>")
 + card("Ce que je vais apprendre", "<ul><li>Repérer et expliquer les <b>choix de conception</b> (ergonomie, sécurité, développement durable).</li><li>Choisir un <b>matériau</b> selon ses caractéristiques.</li><li>Connaître les modes de sollicitation : <b>flexion</b> et <b>torsion</b>.</li><li>Utiliser une <b>simulation</b> et un <b>protocole de test</b> pour vérifier la solidité d'un objet.</li><li>Respecter les <b>exigences</b> d'un cahier des charges.</li></ul>")
))

P["seq3/d10_Seance4_Doc_eleve_Pourquoi_le_support_flechit.html"] = ("Séance 3 — Pourquoi le support fléchit-il ?", page(
 "Séquence 3 · Séance 3 · Document élève", "🎒 Pourquoi le support fléchit-il excessivement ?", "Le support de sac à dos · Cycle 4 · Niveau cinquième", FICHE
 + card("La situation", "<p>Un support de sac à dos fixé sur le bord de la table de classe <b>se déforme beaucoup</b>, et il peut même <b>casser</b> quand on y accroche un sac. Nous voulons en connaître la cause et le modifier pour que ça n'arrive plus.</p>" + fig("cas_utilisation.jpg", "Le support de sac à dos sert à ranger le sac d'école et doit se fixer simplement", "", 520)
   + "<p><b>Problème :</b> pourquoi le support fléchit-il excessivement ?</p><p><b>Objectif :</b> par équipe, faire plusieurs tests et vérifier la <b>tenue mécanique</b> du support.</p>")
 + card("Le test", row("support_sac.jpg", "Le support fixé sur la table qui fléchit sous le poids du sac", "<p><b>Matériel :</b> un réglet, 2 supports de sac à dos, des sacs à dos de masses différentes.</p><p><b>Protocole :</b></p><ol><li>Je place les 2 supports sur la table.</li><li>Je <b>pèse</b> le sac à dos.</li><li>J'<b>accroche</b> le sac sur 1 support.</li><li>Je <b>mesure le déplacement</b> de l'extrémité avec le réglet.</li></ol>", 260)
   + "<p><b>De combien de millimètres l'extrémité du support s'est-elle déplacée ?</b> Je complète le tableau :</p>" + tableau_mesures())
 + card("Je compare avec le cahier des charges", fig("cahier_des_charges.jpg", "Document 1 : extrait du cahier des charges du support (mission, contrainte, exigences : déformation, encombrement, coefficient de sécurité)", "Document 1 : extrait du cahier des charges. Clique dessus pour l'agrandir.")
   + "<ol>"
   f"<li>Quelle est la <b>charge minimum</b> que doit supporter le support ? {blank(80)} kg</li>"
   f"<li>Quel est le <b>déplacement maximum</b> autorisé pour l'extrémité du support ? {blank(80)} mm</li>"
   "<li>Le support est-il <b>conforme</b> au cahier des charges ? Je justifie ma réponse.<textarea></textarea></li>"
   "<li>Quelle(s) <b>solution(s)</b> permettrai(en)t de rendre ce support conforme ?<textarea></textarea></li></ol>")
 + RANGE3("séance_1", "Activité_1")
))

P["seq3/d11_Synthese_Seance4_Cahier_des_charges.html"] = ("Synthèse — Le cahier des charges", page(
 "Séquence 3 · Séance 3 · Synthèse", "🧠 Concevoir un objet : le cahier des charges", "Compétence : repérer et expliquer les choix de conception (ergonomie, sécurité, développement durable)",
 card("Ce que je dois retenir", "<p>Quand il conçoit un objet technique, le concepteur suit le <b>cahier des charges</b> pour faire ses choix (ergonomie, sécurité, développement durable). Ces choix doivent respecter les <b>contraintes</b> et les <b>exigences</b>.</p>"
   "<ul><li><b>Cahier des charges</b> : document qui décrit clairement les <b>besoins du client</b>. Il garantit que le produit final répond à ces besoins, respecte les contraintes et les exigences, et qu'il est livré à temps et dans le budget.</li>"
   "<li><b>Contraintes</b> : les <b>limites</b> à respecter pendant le projet.</li>"
   "<li><b>Exigences</b> : ce que le produit doit <b>faire</b> et ses <b>performances</b> attendues, décrits en détail.</li>"
   "<li><b>Ergonomie</b> : l'étude de la relation entre les <b>humains</b> et les objets. Elle sert à concevoir des produits <b>adaptés</b> aux besoins, aux capacités et aux limites des utilisateurs.</li></ul>")
))

# =====================================================================
# SÉANCE 5 — Document élève « séance 2 » : sollicitations
# =====================================================================
P["seq3/c5_Consignes_Seance5.html"] = ("Consignes — Séance 4", page(
 "Séquence 3 · Séance 4 · Consignes", "📋 Ce que je dois faire pendant la séance 4",
 "Que se passe-t-il quand on applique une force sur une pièce ?",
 card("🎯 À la fin de la séance, je sais…", "<ul><li>ce qu'est une <b>sollicitation mécanique</b> : <b>flexion</b> et <b>torsion</b> ;</li><li>ce qui rend une pièce plus ou moins solide : <b>matériau</b>, <b>épaisseur</b>, <b>longueur</b>, <b>position</b> ;</li><li>proposer des solutions pour rendre le support conforme.</li></ul>")
 + card("✏️ Je suis les étapes dans l'ordre", '<ol class="steps">'
   '<li><b class="t">Mise en situation (5 min)</b>Le professeur présente la séance et le matériel de test.</li>'
   '<li><b class="t">Je fais les tests avec mon équipe</b>Je suis le protocole sur les échantillons (matériau, position, épaisseur, longueur) et je note mes constats.<br>' + go("d12_Seance5_Doc_eleve_Sollicitation_mecanique.html", "📄 Mon document élève") + '</li>'
   '<li><b class="t">Et si l\'effort est trop fort ?</b>Je plie un échantillon à 30°, puis à 60°, et j\'observe s\'il reprend sa forme.</li>'
   '<li><b class="t">Bilan et synthèse</b>Je fais le bilan dans mon Google Doc, puis je lis la synthèse.<br>' + go("d13_Synthese_Seance5_Flexion_torsion.html", "🧠 Synthèse") + '</li>'
   '</ol>')
 + RANGE3("séance_2", "Activité_2")
))

P["seq3/d12_Seance5_Doc_eleve_Sollicitation_mecanique.html"] = ("Séance 4 — Que se passe-t-il lors d'une sollicitation mécanique ?", page(
 "Séquence 3 · Séance 4 · Document élève", "🔧 Que se passe-t-il lors d'une sollicitation mécanique ?", "Le support de sac à dos · Cycle 4 · Niveau cinquième", FICHE
 + card("I. Que se passe-t-il quand on exerce une force sur une pièce ?", "<p><b>Objectif :</b> par équipe, tester des échantillons de différentes tailles ou matériaux et observer comment ils réagissent quand on leur applique une force.</p>"
   + row("protocole_essai.jpg", "Montage d'essai : échantillon serré sur la table, masse de 500 g accrochée au bout", "<p><b>Matériel :</b> un réglet, des échantillons de matériaux, une masse de 500 g, un serre-joint ou le dispositif de test.</p><p><b>Protocole :</b></p><ol><li>Je fixe l'échantillon sur la table avec le serre-joint (sur sa <b>zone de serrage</b> de 40 mm) ou sur le dispositif de test.</li><li>J'accroche la <b>masse de 500 g</b> dans le trou de l'échantillon.</li><li>Je mesure le <b>déplacement de l'extrémité</b> avec le réglet.</li></ol>", 260))
 + card("Les 4 cas à tester", "<h3>1<sup>er</sup> cas : le matériau</h3><p>2 échantillons de <b>2 matériaux différents</b> (PVC expansé 3 mm et acier 3 mm) : je mets la charge et je mesure le déplacement.</p><p>Constat :</p><textarea></textarea>"
   "<h3>2<sup>e</sup> cas : la position</h3><p>1 échantillon de <b>PVC expansé de 3 mm</b> : je mets la charge et je mesure. Puis je recommence en <b>tournant l'échantillon de 90°</b>.</p><p>Constat :</p><textarea></textarea>"
   "<h3>3<sup>e</sup> cas : l'épaisseur</h3><p>2 échantillons de <b>2 épaisseurs différentes</b> (PVC expansé 3 mm et 5 mm) : je mets la charge et je mesure.</p><p>Constat :</p><textarea></textarea>"
   "<h3>4<sup>e</sup> cas : la longueur</h3><p>2 échantillons de <b>2 longueurs différentes</b> : je mets la charge et je mesure.</p><p>Constat :</p><textarea></textarea>")
 + card("II. Que se passe-t-il quand l'effort devient trop fort ?", "<h3>1<sup>er</sup> cas</h3><p>Je prends un échantillon en PVC expansé et j'appuie jusqu'à un <b>angle de 30°</b>. J'arrête d'appuyer : est-ce que l'échantillon reprend sa forme de départ ?</p><textarea></textarea>"
   "<h3>2<sup>e</sup> cas</h3><p>Sur le même échantillon, j'appuie jusqu'à un <b>angle de 60°</b>. J'arrête d'appuyer : est-ce qu'il reprend sa forme de départ ?</p><textarea></textarea>")
 + RANGE3("séance_2", "Activité_2")
))

P["seq3/d13_Synthese_Seance5_Flexion_torsion.html"] = ("Synthèse — Flexion et torsion", page(
 "Séquence 3 · Séance 4 · Synthèse", "🧠 La tenue mécanique : flexion et torsion", "Compétence : choisir un matériau parmi plusieurs selon ses caractéristiques",
 card("Ce que je dois retenir", "<p>Quand on conçoit un objet technique, on choisit le <b>matériau</b> selon ses caractéristiques (solidité, isolant, transparence…).</p><p>La solidité d'un matériau dépend de la façon dont on le force : ce sont les <b>modes de sollicitation</b> (flexion, torsion…), qu'on appelle aussi <b>efforts</b>.</p>"
   "<ul><li><b>Tenue mécanique</b> : la capacité d'un matériau à <b>résister</b> aux déformations et à la <b>rupture</b> quand on lui applique des forces.</li><li><b>Sollicitation mécanique</b> : une <b>force</b> qui s'exerce sur un objet et qui peut le <b>déformer</b> ou le <b>casser</b>.</li></ul>")
 + card("Flexion et torsion", "<p><b>La flexion</b> : une force qui tend à <b>courber</b> un objet.</p>" + fig("flexion.jpg", "Flexion : une poutre qui se courbe sous une force", "", 460)
   + "<p><b>La torsion</b> : une force qui tend à <b>vriller</b> (tordre) un objet.</p>" + fig("torsion.jpg", "Torsion : une barre vrillée par deux forces opposées", "", 260))
))

# =====================================================================
# SÉANCE 4 BIS — Comparer deux solutions (crochet en S imprimé en 3D)
# =====================================================================
def coche(name):
    return (f'<label style="margin-right:10px"><input type="radio" name="{name}"> Oui</label>'
            f'<label><input type="radio" name="{name}"> Non</label>')

def ligne_comp(q, n):
    return f'<tr><td>{q}</td><td><input class="r" style="min-width:0;width:100%" aria-label="Support : {q}"></td><td><input class="r" style="min-width:0;width:100%" aria-label="Crochet : {q}"></td></tr>'

P["seq3/d15_Comparer_support_et_crochet_en_S.html"] = ("Comparer deux solutions : le support et le crochet en S", page(
 "Séquence 3 · Séance 4 bis · Document élève", "⚖️ Deux solutions pour accrocher mon sac : laquelle est la meilleure ?",
 "Le support de sac à dos ou le crochet en S imprimé en 3D · Cycle 4 · Niveau cinquième", FICHE
 + card("Le problème", "<p>Pour accrocher un sac au bord de la table, on peut imaginer <b>plusieurs solutions</b>. "
   "Aujourd'hui, je compare <b>deux objets</b> pour savoir lequel respecte le mieux le <b>cahier des charges</b>.</p>"
   '<div style="display:flex;gap:14px;flex-wrap:wrap">'
   '<figure style="flex:1;min-width:240px"><img src="img/support_sac.jpg" alt="Solution A : le support de sac qui avance au-dessus du vide" loading="lazy"><figcaption><b>Solution A</b> : le support de la séquence. Le bras avance <b>loin</b> du bord de la table.</figcaption></figure>'
   '<figure style="flex:1;min-width:240px"><img src="img/crochet_s.svg" alt="Solution B : le crochet en S qui pince le bord de la table" loading="lazy"><figcaption><b>Solution B</b> : le crochet en S, imprimé en 3D. Il <b>pince</b> le bord et le sac pend <b>tout près</b> de la table.</figcaption></figure>'
   '</div>'
   '<div class="info">💡 Le professeur a imprimé un crochet en S au Fab Lab. Je peux le prendre en main et l\'essayer sur la table.</div>')
 + card("I. J'observe les deux solutions", "<p>Je complète le tableau avec des mots simples.</p>"
   "<div style=\"overflow-x:auto\"><table><tr><th>Question</th><th>Solution A : support</th><th>Solution B : crochet en S</th></tr>"
   + ligne_comp("Comment se fixe-t-il sur la table ?", 1)
   + ligne_comp("Faut-il un outil pour l'installer ?", 2)
   + ligne_comp("Quel procédé de fabrication ?", 3)
   + ligne_comp("Quel matériau ?", 4)
   + ligne_comp("Où pend le sac (loin ou près de la table) ?", 5)
   + ligne_comp("Beaucoup ou peu de matière ?", 6)
   + "</table></div>"
   '<details class="corr"><summary>👀 Je vérifie mes réponses</summary><ul>'
   "<li><b>Fixation</b> : les deux se glissent sur le bord de la table, comme une pince. Aucun des deux n'a besoin de vis ni d'outil.</li>"
   "<li><b>Procédé</b> : les deux sont fabriqués par <b>impression 3D</b> (on ajoute de la matière couche par couche).</li>"
   "<li><b>Matériau</b> : du plastique, souvent du <b>PLA</b>.</li>"
   "<li><b>Position du sac</b> : avec le support A, le sac est <b>loin</b> du bord. Avec le crochet B, le sac est <b>collé</b> au bord de la table.</li>"
   "<li><b>Matière</b> : le crochet B utilise <b>moins de matière</b>, il est plus fin.</li></ul></details>")
 + card("II. Je réfléchis : où la pièce va-t-elle plier ?", "<p>Je me souviens de la séance 4 : plus le bras est <b>long</b>, plus la pièce <b>fléchit</b>.</p>"
   "<ol><li>Pour quelle solution la distance entre le bord de la table et le sac est-elle la plus <b>courte</b> ? <input class=\"r\"></li>"
   "<li>D'après moi, quelle solution va le moins fléchir ? Pourquoi ?<textarea></textarea></li>"
   "<li>Sur le crochet en S, quelle partie risque de <b>s'ouvrir</b> ou de <b>casser</b> si le sac est trop lourd ?<textarea></textarea></li></ol>"
   '<details class="corr"><summary>👀 Je vérifie mes réponses</summary><ul>'
   "<li>Le crochet B tient le sac <b>plus près</b> du bord : le bras est plus court, donc il fléchit en général <b>moins</b>.</li>"
   "<li>Mais le crochet est <b>fin</b> : la <b>pince</b> peut s'ouvrir et le <b>bas du crochet</b> peut se déformer. C'est encore de la <b>flexion</b>.</li></ul></details>")
 + card("III. Je teste le crochet en S avec mon équipe", "<p>J'utilise le <b>même protocole</b> qu'à la séance 3.</p>"
   '<ol class="steps">'
   '<li><b class="t">J\'installe le crochet</b>Je le glisse sur le bord de la table, sans outil.</li>'
   '<li><b class="t">J\'accroche une masse</b>Je commence par 2 kg, puis j\'augmente petit à petit.</li>'
   '<li><b class="t">Je mesure</b>Avec le réglet, je mesure de combien le bas du crochet <b>descend</b> (le déplacement), en mm.</li>'
   '<li><b class="t">Je m\'arrête si…</b>la pince s\'ouvre ou le crochet blanchit / se tord. Je préviens le professeur.</li>'
   '</ol>'
   + tableau_mesures()
   + '<div class="alerte">⚠️ Je ne mets jamais mes pieds sous les masses. Je reste calme et j\'ajoute les masses doucement.</div>')
 + card("IV. Je compare avec le cahier des charges", fig("cahier_des_charges.jpg", "Cahier des charges du support de sac", "Le cahier des charges de la séquence", 760)
   + "<p>Pour chaque exigence, je coche si la solution la respecte.</p>"
   "<div style=\"overflow-x:auto\"><table><tr><th>Exigence</th><th>Solution A : support</th><th>Solution B : crochet en S</th></tr>"
   f"<tr><td><b>Se fixer simplement</b> (sans outil)</td><td>{coche('a1')}</td><td>{coche('b1')}</td></tr>"
   f"<tr><td><b>Déformation</b> : moins de 4 mm avec 17 kg</td><td>{coche('a2')}</td><td>{coche('b2')}</td></tr>"
   f"<tr><td><b>Encombrement</b> : le sac ne doit pas être sous la table</td><td>{coche('a3')}</td><td>{coche('b3')}</td></tr>"
   f"<tr><td><b>Fabriqué au collège</b> avec l'imprimante 3D</td><td>{coche('a4')}</td><td>{coche('b4')}</td></tr>"
   "</table></div>"
   '<details class="corr"><summary>👀 Je vérifie mes réponses</summary><ul>'
   "<li><b>Se fixer simplement</b> : oui pour les deux.</li>"
   "<li><b>Fabriqué au collège</b> : oui pour les deux, avec l'imprimante 3D.</li>"
   "<li><b>Déformation</b> : je réponds avec <b>mes mesures</b> (pour A, je reprends celles de la séance 3).</li>"
   "<li><b>Encombrement</b> : avec le crochet, le sac pend <b>contre</b> le bord de la table. Je regarde s'il gêne les jambes de l'élève assis.</li></ul></details>")
 + card("V. Je conclus", "<ol><li>Quelle solution choisirais-tu pour la classe ? Pourquoi ?<textarea></textarea></li>"
   "<li>Propose <b>une amélioration</b> pour le crochet en S (forme, épaisseur, matériau…).<textarea></textarea></li></ol>"
   '<div class="retenir">🧠 <b>Je retiens :</b> pour un même besoin, il existe <b>plusieurs solutions</b>. '
   "Pour choisir la meilleure, on les <b>compare</b> avec le <b>cahier des charges</b> : on observe, on <b>teste</b>, puis on décide. "
   "Une pièce qui tient la charge <b>près de son point de fixation</b> fléchit moins.</div>")
 + RANGE3("séance_4", "Activité_comparaison")
))

# =====================================================================
# CORRECTION
# =====================================================================
P["seq3/d14_Correction_de_la_sequence.html"] = ("Correction — Le support de sac à dos", page(
 "Séquence 3 · Correction", "✅ Correction de la séquence : le support de sac à dos", "Les réponses des 3 documents élèves",
 card("", '<div class="info">👉 Je regarde la correction <b>après</b> avoir fait mon travail, pour vérifier et corriger mes réponses.</div>'
   '<p>Pages 1-2 : séance « Pourquoi le support fléchit » · Pages 3-4 : séance « Sollicitation mécanique » · Pages 5-6 : séance « Simulation ».</p>')
 + livret("correction", 6, "Correction de la séquence")
))
