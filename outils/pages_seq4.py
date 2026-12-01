# -*- coding: utf-8 -*-
# Pages HTML de la séquence 4 (Le robot mBot). Chargé après pages_seq1/2/3 (réutilise page, card, go, blank, FICHE, P, fig, row).

RANGE4 = ('<div class="rendu">📤 <b>Je rends mon travail :</b> je l\'enregistre dans mon <b>Drive</b>, comme d\'habitude.</div>')
PROGS = 'le dossier <b>« Programmes mBlock »</b> (le professeur te donne le lien)'

def zoom(src, alt, cap="", w=None):
    st = f' style="max-width:{w}px"' if w else ""
    return (f'<figure><a href="img/{src}" target="_blank" rel="noopener"><img src="img/{src}" alt="{alt}" loading="lazy"{st}></a>'
            f'<figcaption>{cap + " · " if cap else ""}clique sur l\'image pour l\'agrandir</figcaption></figure>')

# =====================================================================
# INTRODUCTION — Description du robot
# =====================================================================
P["seq4/c0_Consignes_Introduction.html"] = ("Consignes — Introduction : le robot mBot", page(
 "Séquence 4 · Introduction · Consignes", "📋 Ce que je dois faire pour découvrir le robot mBot",
 "Je découvre les pièces du robot et à quoi elles servent.",
 card("🎯 À la fin de la séance, je sais…", "<ul><li>nommer les <b>pièces</b> du robot mBot ;</li><li>dire quelle pièce assure chaque <b>fonction technique</b> (détecter, propulser, traiter, alimenter…).</li></ul>")
 + card("✏️ Je suis les étapes dans l'ordre", '<ol class="steps">'
   '<li><b class="t">Je découvre les pièces du robot</b>J\'observe la vue éclatée du robot et sa nomenclature (la liste de ses pièces).<br>' + go("d01_Nomenclature_robot_mBot.html", "🔩 La nomenclature du mBot") + '</li>'
   '<li><b class="t">Je complète les fonctions techniques</b>À l\'aide de la vue éclatée et du fichier 3D « eDrawing mBot », je trouve quelle pièce assure chaque fonction.<br>' + go("d02_Fonctions_et_solutions_techniques.html", "📄 Mon document élève") + '</li>'
   '<li><b class="t">Je range mon travail</b>J\'enregistre mon travail dans mon Drive, comme d\'habitude.</li>'
   '</ol>')
))

NOMENC = [(18, 4, "Entretoise"), (17, 4, "Vis M3 x 25 mm"), (16, 4, "Écrou M3"), (15, 8, "Vis M4 x 8 mm"), (14, 1, "Boîtier de carte électronique (fond)"),
          (13, 1, "Carte électronique interne"), (12, 1, "Coupleur de piles"), (11, 1, "Boîtier de carte électronique (dessus)"), (10, 1, "Câble détecteur de ligne"),
          (9, 1, "Détecteur de ligne"), (8, 1, "Câble détecteur d'obstacle"), (7, 1, "Détecteur à ultrasons (obstacle)"), (6, 1, "Câble moteur gauche (M1)"),
          (5, 1, "Câble moteur droit (M2)"), (4, 2, "Moteur"), (3, 1, "Roue avant"), (2, 2, "Roue"), (1, 1, "Châssis mBot")]

P["seq4/d01_Nomenclature_robot_mBot.html"] = ("La nomenclature du robot mBot", page(
 "Séquence 4 · Introduction · Document", "🔩 La nomenclature du robot mBot", "Toutes les pièces du robot, avec leur numéro (repère) sur la vue éclatée", FICHE
 + card("La vue éclatée", "<p>Une <b>vue éclatée</b> montre toutes les pièces d'un objet <b>écartées les unes des autres</b>, pour bien les voir. Chaque pièce porte un <b>numéro</b> (le <b>repère</b>).</p>" + zoom("eclate_mbot.jpg", "Vue éclatée du robot mBot avec les repères de 1 à 18"))
 + card("La nomenclature", "<p>La <b>nomenclature</b> est la liste des pièces : repère, nombre (Nb), désignation (le nom). Je complète la colonne <b>Matière</b> si je la connais (plastique, métal…).</p>"
   "<div style=\"overflow-x:auto\"><table><tr><th>Rep</th><th>Nb</th><th>Désignation</th><th>Matière</th></tr>"
   + "".join(f'<tr><td><b>{r}</b></td><td>{n}</td><td>{d}</td><td><input class="r" style="min-width:0;width:130px"></td></tr>' for r, n, d in NOMENC)
   + "</table></div>")
 + RANGE4
))

FT = [("FT1", "Détecter une ligne", "Port 2"), ("FT2", "Détecter un obstacle", "Port 3"), ("FT3", "Propulser", "M1 et M2"), ("FT4", "Traiter", ""),
      ("FT5", "Alimenter", "Connecteur", "Batterie (piles)"), ("FT6", "Détecter la nuit", ""), ("FT7", "Signaler", "", "LED, buzzer"),
      ("FT8", "Connecter les éléments", "", "Ports"), ("FT9", "Supporter", ""), ("FT10", "Recevoir le programme", ""), ("FT11", "Commander", "")]

def _ftrow(t):
    code, fn, port = t[0], t[1], t[2]
    el = t[3] if len(t) > 3 else '<input class="r" style="min-width:0;width:100%">'
    return f"<tr><td><b>{code}</b></td><td>{fn}</td><td>{el}</td><td>{port}</td></tr>"

P["seq4/d02_Fonctions_et_solutions_techniques.html"] = ("Des fonctions aux solutions techniques", page(
 "Séquence 4 · Introduction · Document élève", "🤖 Des fonctions aux solutions techniques", "Quelle pièce du robot mBot assure chaque fonction ?", FICHE
 + card("Ce que je dois faire", "<p>Une <b>fonction technique</b>, c'est <b>ce que le robot doit faire</b> (détecter, avancer, traiter…). La <b>solution technique</b>, c'est <b>la pièce</b> qui le fait.</p>"
   "<p>À l'aide de la <b>vue éclatée</b> et du fichier 3D <b>« eDrawing mBot »</b>, je complète le tableau en écrivant la pièce qui assure chaque fonction. " + go("d01_Nomenclature_robot_mBot.html", "🔩 Vue éclatée", True, True) + "</p>"
   + zoom("fonctions_robot.jpg", "Le robot mBot vu de dessous et de dessus, avec les repères FT1, FT4, FT8, FT9", "Où se trouvent FT1, FT4, FT8 et FT9 sur le robot ?"))
 + card("Le tableau à compléter", "<div style=\"overflow-x:auto\"><table><tr><th></th><th>Fonction assurée par le robot</th><th>Élément qui assure cette fonction</th><th>Connectique</th></tr>"
   + "".join(_ftrow(t) for t in FT) + "</table></div>"
   '<details class="corr"><summary>⭐ Une proposition de correction (à regarder après avoir cherché)</summary><ul>'
   '<li><b>FT1</b> Détecter une ligne → le <b>détecteur de ligne</b></li><li><b>FT2</b> Détecter un obstacle → le <b>capteur à ultrasons</b></li>'
   '<li><b>FT3</b> Propulser → les <b>2 moteurs</b> et les <b>roues</b></li><li><b>FT4</b> Traiter → la <b>carte électronique</b> (mCore)</li>'
   '<li><b>FT6</b> Détecter la nuit → le <b>capteur de lumière</b> (sur la carte)</li><li><b>FT9</b> Supporter → le <b>châssis</b></li>'
   '<li><b>FT10</b> Recevoir le programme → le <b>câble USB</b> (branché sur la carte)</li><li><b>FT11</b> Commander → la <b>télécommande</b> et le <b>récepteur infrarouge</b></li></ul></details>')
 + RANGE4
))

# =====================================================================
# SÉANCE 1 — Découvrir le pilotage du robot
# =====================================================================
P["seq4/c1_Consignes_Seance1.html"] = ("Consignes — Séance 1", page(
 "Séquence 4 · Séance 1 · Consignes", "📋 Ce que je dois faire pendant la séance 1",
 "Je découvre le robot et je mets mon premier programme dedans.",
 card("🎯 À la fin de la séance, je sais…", "<ul><li>décrire ce que fait le robot ;</li><li>lire un petit programme mBlock ;</li><li><b>téléverser</b> un programme dans le robot (l'envoyer de l'ordinateur vers le robot) ;</li><li>reconnaître la <b>chaîne d'information</b> et la <b>chaîne d'énergie</b>.</li></ul>")
 + card("✏️ Je suis les étapes dans l'ordre", '<ol class="steps">'
   '<li><b class="t">J\'observe le robot (10 min)</b>Avec mon groupe, j\'allume le robot, je le teste et j\'écris une phrase pour décrire ce qu\'il fait.<br><b>Question :</b> pourquoi le robot s\'arrête-t-il toujours à la même distance d\'un obstacle ?</li>'
   '<li><b class="t">J\'ouvre le programme (10 min)</b>Je télécharge le fichier <b>programme1.sb2</b> dans ' + PROGS + ', je l\'enregistre dans mon Drive et je l\'ouvre avec mBlock. J\'écris dans mon cahier ce que je comprends de ce programme.</li>'
   '<li><b class="t">Je téléverse le programme dans le robot (25 min)</b>Je suis le tutoriel, puis je vérifie que le robot fonctionne.<br>' + go("d03_Tuto_Televerser_un_programme.html", "🔌 Tuto : téléverser un programme") + '<br>S\'il reste du temps : dans le programme, je change la valeur <b>35</b> en <b>10</b>, je téléverse, je teste et je conclus.</li>'
   '<li><b class="t">Les chaînes du robot</b>Je complète la chaîne d\'information et la chaîne d\'énergie du mBot.<br>' + go("d04_Chaine_information_energie_mBot.html", "⚡ Chaîne d'information et d'énergie") + '</li>'
   '<li><b class="t">Synthèse (10 min)</b>Je lis la synthèse et je souligne les mots importants.</li>'
   '</ol>')
))

P["seq4/d03_Tuto_Televerser_un_programme.html"] = ("Tuto — Téléverser un programme dans le robot mBot", page(
 "Séquence 4 · Tutoriel mBlock", "🔌 Téléverser un programme dans le robot mBot", "Téléverser = envoyer le programme de l'ordinateur vers le robot",
 card("1. Je branche le robot", row("tuto_branchement.jpg", "Robot mBot posé à l'envers, branché en USB, avec l'interrupteur marche-arrêt",
   "<ul><li>Je branche le robot à l'ordinateur avec le <b>câble USB</b> fourni.</li><li>Je pose le robot <b>à l'envers</b> (les roues en l'air), pour qu'il ne parte pas tout seul.</li><li>J'<b>allume</b> le robot avec l'interrupteur marche-arrêt.</li></ul>", 280))
 + card("2. Je téléverse le programme dans mBlock",
   row("tuto_1.jpg", "Menu Choix de la carte : mBot (mCore)", "<p><b>① Choix de la carte</b> → je choisis <b>mBot (mCore)</b>.</p>", 220)
   + row("tuto_2.jpg", "Menu Choix des extensions : Makeblock", "<p><b>② Choix des extensions</b> → je choisis <b>Makeblock</b>.</p>", 220)
   + row("tuto_3.jpg", "Menu Connecter : par port série, COM1", "<p><b>③ Connecter</b> → par port série → je choisis <b>COM1</b> (ou le port qui apparaît).</p>", 220)
   + row("tuto_4.jpg", "Bloc mBot - générer le code", "<p><b>④</b> Je clique sur <b>« mBot – générer le code »</b>.</p>", 220)
   + row("tuto_5.jpg", "Bouton Téléverser dans l'Arduino", "<p><b>⑤</b> Je clique sur <b>« Téléverser dans l'Arduino »</b>.</p>", 220)
   + '<div class="alerte">⚠️ J\'<b>attends la fin du téléversement</b>, puis je débranche le robot.</div>')
))

CH_OPTS = ["— je choisis —", "Information donnée par l'utilisateur", "Acquérir", "Traiter", "Communiquer", "Information pour l'utilisateur",
           "Alimenter", "Distribuer", "Convertir", "Transmettre", "Agir (ce qui bouge à la fin)"]
CH = [("v_interrupteur.jpg", "Interrupteur", ["Information donnée par l'utilisateur"]),
      ("v_telecommande.jpg", "Télécommande", ["Information donnée par l'utilisateur"]),
      ("v_recepteur_ir.jpg", "Récepteur infrarouge", ["Acquérir"]),
      ("v_capteur_distance.jpg", "Capteur de distance (ultrasons)", ["Acquérir"]),
      ("v_detecteur_ligne.jpg", "Détecteur de ligne", ["Acquérir"]),
      ("v_carte.jpg", "Carte microcontrôleur", ["Traiter"]),
      ("v_cables.jpg", "Câbles / pistes de cuivre", ["Communiquer", "Distribuer"]),
      ("v_led.jpg", "LED (témoin on/off)", ["Information pour l'utilisateur"]),
      ("v_piles.jpg", "Piles", ["Alimenter"]),
      ("v_moteur.jpg", "Moteur", ["Convertir"]),
      ("v_engrenages.jpg", "Engrenages", ["Transmettre"]),
      ("v_roues.jpg", "Roues", ["Agir (ce qui bouge à la fin)"])]

def _chcard(i, t):
    img, nom, ok = t
    sel = "".join(f"<option>{o}</option>" for o in CH_OPTS)
    return (f'<div class="vg" data-ok="{"|".join(ok)}" style="border:1px solid var(--ligne);border-radius:12px;padding:8px;background:#fff;text-align:center">'
            f'<img src="img/{img}" alt="{nom}" style="height:110px;max-width:100%;object-fit:contain"><div style="font-weight:700;margin:4px 0">{nom}</div>'
            f'<select style="width:100%;padding:5px;border-radius:8px;font:inherit">{sel}</select><div class="res" style="min-height:1.3em;font-weight:700"></div></div>')

P["seq4/d04_Chaine_information_energie_mBot.html"] = ("La chaîne d'information et d'énergie du mBot", page(
 "Séquence 4 · Séance 1 · Activité", "⚡ La chaîne d'information et la chaîne d'énergie du mBot", "Je range chaque pièce du robot dans la bonne fonction", FICHE
 + card("Ce que je dois retenir pour commencer", "<ul><li>La <b>chaîne d'information</b> s'occupe des informations : elle <b>acquiert</b> (capteurs), <b>traite</b> (la carte, le « cerveau ») et <b>communique</b> (envoie un ordre).</li>"
   "<li>La <b>chaîne d'énergie</b> fait bouger le robot : elle <b>alimente</b> (les piles), <b>distribue</b> (l'énergie va où il faut), <b>convertit</b> (le moteur transforme l'électricité en mouvement) et <b>transmet</b> (le mouvement va jusqu'aux roues).</li></ul>"
   '<div class="info">La chaîne d\'information <b>envoie un ordre de commande</b> à la chaîne d\'énergie.</div>')
 + card("1. Je teste les 3 programmes du robot", "<p>Avec la <b>télécommande</b>, je teste les trois programmes déjà enregistrés dans le robot :</p>"
   "<ul><li><b>Touche A</b> : mode manuel (je pilote le robot) ;</li><li><b>Touche B</b> : mode détecteur d'obstacles ;</li><li><b>Touche C</b> : mode suiveur de ligne ;</li><li><b>Touches 1 à 9</b> : la vitesse.</li></ul>"
   "<p>Pour chaque programme, quels <b>capteurs</b> le robot utilise-t-il ?</p>"
   "<table><tr><th>Programme</th><th>Capteur(s) utilisé(s)</th></tr>"
   + "".join(f'<tr><td><b>{p}</b></td><td><input class="r" style="min-width:0;width:100%"></td></tr>' for p in ("A — manuel", "B — obstacles", "C — suiveur de ligne"))
   + "</table>"
   "<p>Je peux aussi regarder la vidéo de présentation : " + go("https://miniurl.be/r-1b06", "▶️ La vidéo", True, True) + "</p>")
 + card("2. Je range chaque pièce dans sa fonction", "<p>Pour chaque pièce, je choisis sa <b>fonction</b> dans la liste, puis je clique sur <b>Vérifier</b>.</p>"
   '<div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(170px,1fr));gap:10px">' + "".join(_chcard(i, t) for i, t in enumerate(CH)) + "</div>"
   '<p style="text-align:center;margin-top:12px"><button id="verif" class="go" style="border:0;cursor:pointer;font:inherit">✅ Vérifier</button> <span id="score" style="font-weight:800"></span></p>'
   """<script>
document.getElementById('verif').onclick=function(){var n=0,t=0;document.querySelectorAll('.vg').forEach(function(v){t++;var ok=v.dataset.ok.split('|'),s=v.querySelector('select').value,r=v.querySelector('.res');
if(ok.indexOf(s)>=0){n++;r.textContent='✔ Bravo';r.style.color='#1b7f3b';v.style.borderColor='#1b7f3b';}else{r.textContent='✘ Réessaie';r.style.color='#c0392b';v.style.borderColor='#c0392b';}});
document.getElementById('score').textContent=n+' / '+t+(n==t?' 🎉':'');};
</script>""")
 + card("3. La correction", '<details class="corr"><summary>⭐ Le schéma corrigé (à regarder après avoir vérifié)</summary>' + zoom("chaine_corrige.jpg", "Chaîne d'information et d'énergie du robot mBot, corrigé") + "</details>")
 + RANGE4
))

# =====================================================================
# SÉANCE 2 — Comparer distances programmées et mesurées
# =====================================================================
P["seq4/c2_Consignes_Seance2.html"] = ("Consignes — Séance 2", page(
 "Séquence 4 · Séance 2 · Consignes", "📋 Ce que je dois faire pendant la séance 2",
 "Je compare la distance programmée et la distance réellement mesurée par le robot.",
 card("🎯 À la fin de la séance, je sais…", "<ul><li>ce qu'est un <b>capteur</b> ;</li><li>comment fonctionne le <b>capteur à ultrasons</b> ;</li><li>suivre un <b>protocole expérimental</b> et noter mes mesures dans un tableau.</li></ul>")
 + card("✏️ Je suis les étapes dans l'ordre", '<ol class="steps">'
   '<li><b class="t">À la maison, avant la séance (15 min)</b>Je regarde la vidéo, puis j\'écris dans mon cahier : la <b>définition d\'un capteur</b> et <b>un autre exemple</b> d\'utilisation d\'un capteur.<br>' + go("https://www.youtube.com/watch?v=JaY0bxtopq8", "▶️ La vidéo sur les capteurs", True, True) + '</li>'
   '<li><b class="t">Correction (5 min)</b>Je corrige mon travail avec le professeur.</li>'
   '<li><b class="t">Je suis le protocole de mesure (40 min)</b>Avec mon groupe, je téléverse le programme, je mesure la distance où le robot s\'arrête et je complète le tableau. Puis on recommence avec d\'autres valeurs.<br>' + go("d05_Suivre_un_protocole.html", "📏 Le protocole de mesure") + ' ' + go("d03_Tuto_Televerser_un_programme.html", "🔌 Tuto téléverser", True) + '</li>'
   '<li><b class="t">Bilan</b>Avec mon groupe, j\'écris un bilan de l\'expérience. Le professeur aide à le compléter.</li>'
   '<li><b class="t">Synthèse (10 min)</b>Je lis la synthèse et je souligne les mots importants.<br>' + go("d06_Synthese_Seance2_Capteur_ultrasons.html", "🧠 Synthèse") + '</li>'
   '</ol>')
))

P["seq4/d05_Suivre_un_protocole.html"] = ("Suivre un protocole expérimental", page(
 "Séquence 4 · Séance 2 · Fiche méthode", "📏 Le robot mBot mesure-t-il une distance avec précision ?", "Je suis le protocole expérimental étape par étape", FICHE
 + card("1. J'ouvre le fichier", f"<p>J'ouvre le fichier <b>« distance 5cm.sb2 »</b> qui se trouve dans {PROGS}.</p>")
 + card("2. Je téléverse le programme dans le robot", "<p>Je transfère le programme dans le robot en suivant le tutoriel. " + go("d03_Tuto_Televerser_un_programme.html", "🔌 Tuto téléverser", True, True) + "</p>")
 + card("3. Je mesure la distance",
   row("protocole_1.jpg", "On allume le robot posé loin de l'obstacle", "<p><b>①</b> J'allume le robot et je le pose <b>assez loin</b> de l'obstacle.</p>", 240)
   + row("protocole_2.jpg", "Le robot s'arrête près de l'obstacle", "<p><b>②</b> Le robot avance puis <b>s'arrête</b> près de l'obstacle.</p>", 240)
   + row("protocole_3.jpg", "Le réglet placé verticalement contre le capteur à ultrasons", "<p><b>③</b> Je place le réglet <b>bien droit</b> (à la verticale) contre le capteur à ultrasons.</p>", 180)
   + row("protocole_4.jpg", "Lecture de la valeur sur le réglet", "<p><b>④</b> Je lis la valeur <b>le plus précisément possible</b>.</p>", 220))
 + card("4. Je note mes mesures", "<p><b>⑤</b> J'écris la valeur dans la bonne case. Puis je <b>recommence</b> avec les autres valeurs programmées (je change la valeur dans le programme et je téléverse à nouveau) jusqu'à remplir tout le tableau.</p>"
   "<div style=\"overflow-x:auto\"><table><tr><th>Valeur programmée (cm)</th>" + "".join(f"<td><b>{v}</b></td>" for v in (5, 10, 15, 20, 25)) + "</tr>"
   "<tr><th>Valeur mesurée (cm)</th>" + "".join('<td><input class="r" style="min-width:0;width:60px"></td>' for _ in range(5)) + "</tr></table></div>"
   "<p><b>Mon bilan :</b> le robot s'arrête-t-il exactement à la distance programmée ?</p><textarea></textarea>")
 + RANGE4
))

P["seq4/d06_Synthese_Seance2_Capteur_ultrasons.html"] = ("Synthèse — Le capteur à ultrasons du robot mBot", page(
 "Séquence 4 · Séance 2 · Synthèse", "🧠 Le capteur à ultrasons du robot mBot", "Ce que je dois retenir de la séance 2",
 card("Les mots à connaître", '<div class="retenir"><b>Protocole expérimental :</b> une suite d\'étapes à suivre dans l\'ordre, pour faire une expérience de façon <b>rigoureuse</b>.</div>'
   '<div class="retenir"><b>Capteur :</b> un capteur <b>mesure une grandeur physique</b> (température, vitesse, distance…). Ces informations permettent à l\'objet technique de fonctionner. Exemples : capteurs de distance, de vitesse, de température, de mouvement, de fumée…</div>')
 + card("Le capteur à ultrasons", row("ultrasons.jpg", "L'émetteur envoie des ultrasons qui rebondissent sur l'obstacle et reviennent au récepteur",
   "<p>Le capteur à ultrasons envoie régulièrement de <b>petits sons très aigus</b> (qu'on n'entend pas). Ces sons voyagent dans l'air. Quand ils rencontrent un obstacle, ils <b>rebondissent</b> et reviennent au capteur : c'est l'<b>écho</b>.</p>", 300)
   + '<div class="info">🦇 La <b>chauve-souris</b> utilise les ultrasons pour se déplacer et pour chasser. L\'humain s\'en est inspiré : c\'est le <b>biomimétisme</b>.</div>')
 + card("Les capteurs dans un programme", "<p><b>mBlock</b> sert à programmer des cartes et des robots. Il peut utiliser les informations envoyées par les <b>capteurs</b>.</p>"
   "<p>Le capteur à ultrasons permet au robot de <b>mesurer la distance</b> entre lui et un obstacle :</p>" + fig("mblock_ultrason.jpg", "Programme mBlock : si la distance mesurée par le capteur à ultrasons est inférieure à une valeur, le robot s'arrête", "Le bloc entouré en rouge utilise la distance mesurée par le capteur", 480))
))

# =====================================================================
# SÉANCE 3 — Le pourcentage d'erreur
# =====================================================================
P["seq4/c3_Consignes_Seance3.html"] = ("Consignes — Séance 3", page(
 "Séquence 4 · Séance 3 · Consignes", "📋 Ce que je dois faire pendant la séance 3",
 "Je calcule l'écart entre ce qui est programmé et ce qui est mesuré.",
 card("🎯 À la fin de la séance, je sais…", "<ul><li>ce qu'est un <b>écart</b> entre une valeur programmée et une valeur mesurée ;</li><li>calculer un <b>pourcentage d'erreur</b> avec le tableur ;</li><li>dire si la performance du robot est <b>acceptable</b>.</li></ul>")
 + card("✏️ Je suis les étapes dans l'ordre", '<ol class="steps">'
   '<li><b class="t">À la maison, avant la séance (10 min)</b>Je regarde la vidéo sur les pourcentages.<br>' + go("https://www.youtube.com/watch?v=ixjag8jXLXk", "▶️ La vidéo", True, True) + '</li>'
   '<li><b class="t">La notion de pourcentage (15 min)</b>Le professeur explique comment l\'écart entre la valeur mesurée et la valeur programmée se calcule en pourcentage.</li>'
   '<li><b class="t">Je calcule le pourcentage d\'erreur (25 min)</b>J\'ouvre le fichier tableur, je recopie mes mesures de la séance 2, puis j\'enregistre le fichier dans mon Drive.<br>' + go("d07_Calculer_le_pourcentage_d_erreur.html", "📊 Calculer le pourcentage d'erreur") + '</li>'
   '<li><b class="t">Synthèse (15 min)</b>Je lis la synthèse.<br>' + go("d08_Synthese_Seance3_Performances.html", "🧠 Synthèse") + '</li>'
   '</ol>')
))

P["seq4/d07_Calculer_le_pourcentage_d_erreur.html"] = ("Calculer le pourcentage d'erreur", page(
 "Séquence 4 · Séance 3 · Fiche méthode", "📊 Déterminer le pourcentage d'erreur", "Le robot mBot mesure-t-il une distance avec précision ?", FICHE
 + card("Avec le tableur", "<ol><li>J'ouvre le fichier <b>« Calcul du pourcentage d'erreur »</b> (il est dans la liste de la séance, ou dans le dossier de la classe).</li>"
   "<li>Je recopie <b>toutes mes valeurs</b> (programmées et mesurées) dans les bonnes cases. Le tableur calcule <b>tout seul</b> le pourcentage d'erreur.</li>"
   "<li>J'enregistre le fichier dans mon <b>Drive</b>, avec le nom : <b>calcul du pourcentage d'erreur Prénom Nom</b>.</li></ol>"
   + zoom("tableur_pourcentage.jpg", "Le tableau du tableur : valeur programmée, valeur mesurée, pourcentage d'erreur, valeur moyenne", "Tant que les cases sont vides, le tableur affiche #DIV/0 ! : c'est normal.", 560))
 + card("Comment ça se calcule ?", '<div class="retenir">Pourcentage d\'erreur = <b>écart ÷ valeur programmée × 100</b><br>(l\'<b>écart</b>, c\'est la différence entre la valeur mesurée et la valeur programmée, toujours comptée en positif)</div>'
   "<p><b>Exemple :</b> programmé 20 cm, mesuré 19,5 cm → écart = 0,5 cm → 0,5 ÷ 20 × 100 = <b>2,5 %</b>.</p>"
   "<p>✏️ Je peux aussi tester ici avec mes mesures :</p>"
   '<div style="overflow-x:auto"><table id="pe"><tr><th>Valeur programmée (cm)</th>' + "".join(f"<td><b>{v}</b></td>" for v in (5, 10, 15, 20, 25)) + "</tr>"
   '<tr><th>Valeur mesurée (cm)</th>' + "".join(f'<td><input class="r m" data-p="{v}" inputmode="decimal" style="min-width:0;width:60px"></td>' for v in (5, 10, 15, 20, 25)) + "</tr>"
   '<tr><th>Pourcentage d\'erreur</th>' + "".join('<td class="e">—</td>' for _ in range(5)) + "</tr></table></div>"
   '<p><b>Pourcentage d\'erreur moyen : <span id="moy">—</span></b></p>'
   """<script>
(function(){var ins=document.querySelectorAll('#pe input.m'),es=document.querySelectorAll('#pe td.e');
function calc(){var s=0,n=0;ins.forEach(function(i,k){var m=parseFloat(i.value.replace(',','.')),p=+i.dataset.p;
if(isNaN(m)){es[k].textContent='—';return;}var e=Math.abs(m-p)/p*100;s+=e;n++;es[k].textContent=e.toFixed(1).replace('.',',')+' %';});
document.getElementById('moy').textContent=n?(s/n).toFixed(1).replace('.',',')+' %':'—';}
ins.forEach(function(i){i.addEventListener('input',calc);});})();
</script>""")
 + RANGE4
))

P["seq4/d08_Synthese_Seance3_Performances.html"] = ("Synthèse — Les performances d'un objet technique", page(
 "Séquence 4 · Séance 3 · Synthèse", "🧠 Les performances d'un objet technique", "Ce que je dois retenir de la séance 3",
 card("Aucun objet n'est parfait", '<div class="retenir">Un objet ne fonctionne jamais de façon parfaite. Il y a toujours un <b>écart</b> entre ce qui a été imaginé quand on l\'a conçu et ce qu\'il fait vraiment. Cet écart doit rester <b>acceptable</b> pour que l\'objet fonctionne bien et pour son utilisateur.</div>')
 + card("Écart entre deux valeurs mesurées", fig("compteurs.jpg", "Un compteur GPS indique 95 km/h et le compteur de vitesse de la voiture", "", 520)
   + "<p>Quand une voiture roule, la vitesse affichée par le <b>compteur</b> n'est pas exactement la même que celle donnée par le <b>GPS</b> (plus précis). Le <b>radar</b> qui contrôle la vitesse des véhicules est encore plus précis que le compteur.</p>")
 + card("Écart entre la valeur mesurée et la valeur programmée", "<p>Notre expérience en classe montre qu'il y a une <b>différence</b> entre la valeur programmée dans mBlock et la distance mesurée par le capteur à ultrasons du robot.</p>"
   '<div class="info">Dans notre cas, cette différence est d\'environ <b>3 %</b> : c\'est tout à fait <b>acceptable</b> pour l\'utilisation du robot mBot.</div>')
))
