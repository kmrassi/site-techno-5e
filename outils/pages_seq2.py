# -*- coding: utf-8 -*-
# Pages HTML de la séquence 2 (Le réseau informatique). Chargé après pages_seq1.py (réutilise page, card, go, blank, FICHE, P).

def fig(src, alt, cap="", w=None):
    st = f' style="max-width:{w}px"' if w else ""
    return f'<figure><img src="img/{src}" alt="{alt}" loading="lazy"{st}>{f"<figcaption>{cap}</figcaption>" if cap else ""}</figure>'

def row(img, alt, txt, w=150):
    return (f'<div style="display:flex;gap:14px;align-items:center;flex-wrap:wrap;margin:10px 0">'
            f'<img src="img/{img}" alt="{alt}" style="width:{w}px;max-width:40%;border:1px solid var(--ligne);border-radius:10px;background:#fff">'
            f'<div style="flex:1;min-width:220px">{txt}</div></div>')

IPBOX = lambda a, b, c, d: (f'<div style="display:flex;gap:6px;align-items:center;flex-wrap:wrap;font-weight:800;font-size:1.15rem;margin:8px 0">'
                           f'<span style="color:var(--vert)">IP</span>' + "<span>•</span>".join(
                           f'<span style="background:var(--clair);border:1px solid var(--ligne);border-radius:8px;padding:2px 12px">{x}</span>' for x in (a, b, c, d)) + '</div>')

# =====================================================================
# SÉANCE 1
# =====================================================================
P["seq2/c1_Consignes_Seance1.html"] = ("Consignes — Séance 1", page(
 "Séquence 2 · Séance 1 · Consignes", "📋 Ce que je dois faire pendant la séance 1",
 "Découvrir le réseau : qu'est-ce qu'un réseau informatique ? De quoi est-il composé ?",
 card("🎯 À la fin de la séance, je sais…", "<ul><li>dire ce qu'est un <b>réseau informatique</b> ;</li><li>nommer ses <b>éléments</b> : station de travail, serveur, switch, routeur, imprimante, câbles ;</li><li>expliquer le <b>rôle</b> de chaque élément.</li></ul>")
 + card("✏️ Je suis les étapes dans l'ordre", '<ol class="steps">'
   '<li><b class="t">La situation de départ</b>Le collège a reçu du nouveau matériel informatique. Il faut l\'installer et le faire communiquer sur le réseau. J\'écris ce qu\'il faut faire et mes questions.<br>' + go("d01_Seance1_Decouvrir_le_reseau.html", "📄 Ouvrir la fiche de la séance") + '</li>'
   '<li><b class="t">Ce que je sais déjà</b>J\'écris ce que je connais d\'un réseau informatique local (dans la fiche).</li>'
   '<li><b class="t">J\'enquête avec mon équipe (50 min)</b>Je regarde la vidéo et je lis la fiche « Le réseau du collège » pour comprendre le rôle de chaque élément.<br>' + go("d02_Le_reseau_du_college_LAN.html", "🏫 Le réseau du collège") + ' ' + go("https://www.youtube.com/watch?v=5AVY6E-7yCc", "🎬 Vidéo", True, True) + '</li>'
   '<li><b class="t">Nous préparons notre présentation</b>Avec mon équipe, je complète la présentation : texte + schéma du réseau.<br>' + go("00_Seance1_Presentation_reseau.html", "🎯 Notre présentation d\'équipe") + '</li>'
   '<li><b class="t">Bilan</b>Quelques équipes présentent leur travail, puis on écrit le bilan ensemble (à la fin de la fiche de la séance).</li>'
   '</ol>')
))

P["seq2/d01_Seance1_Decouvrir_le_reseau.html"] = ("Séance 1 — Découvrir le réseau", page(
 "Séquence 2 · Séance 1 · Fiche d'activité", "🖥️ Fonctionnement d'un réseau local (LAN)", "Séance 1 — Qu'est-ce qu'un réseau informatique ? De quoi est-il composé ?", FICHE
 + card("📘 La séquence", "<p>Dans cette séquence, je vais :</p><ol><li>découvrir les <b>éléments</b> qui composent un réseau informatique ;</li><li><b>câbler</b> le réseau du collège de façon virtuelle avec le logiciel <b>Filius</b> et tester qu'il fonctionne ;</li><li><b>ajouter une station</b> de travail : la tester, comprendre pourquoi elle ne marche pas, et la régler pour qu'elle communique avec le serveur.</li></ol>")
 + card("1. La situation (5 min)", "<p>Les technologies de communication évoluent vite et le matériel informatique devient vite dépassé. Le <b>collège vient de recevoir du nouveau matériel informatique</b>. Il faut l'installer et lui permettre de <b>communiquer sur le réseau</b>.</p><p>J'explique ce qu'il faut faire et je note mes questions (5 min) :</p><textarea></textarea>")
 + card("2. Le problème à résoudre", '<div class="info"><b>Qu\'est-ce qu\'un réseau en informatique ? De quoi est-il composé ?</b></div>')
 + card("3. Ce que je sais déjà (5 min)", "<p>J'écris ce que je connais d'un réseau informatique local :</p><textarea></textarea>")
 + card("4. J'enquête avec mon équipe (50 min)", "<p>Avec les ressources (réseau Filius, vidéo et document), mon équipe répond au problème en expliquant le <b>rôle de chaque élément</b> d'un réseau. Nous réalisons une <b>présentation</b> avec du texte et des schémas.</p><p>"
   + go("d02_Le_reseau_du_college_LAN.html", "🏫 Fiche : le réseau du collège") + " "
   + go("https://www.youtube.com/watch?v=5AVY6E-7yCc", "🎬 Vidéo 1", True, True) + " "
   + go("https://tube-sciences-technologies.apps.education.fr/w/48fb3b15-2d15-4e85-9177-174dd6d10d97", "🎬 Vidéo 2", True, True) + " "
   + go("00_Seance1_Presentation_reseau.html", "🎯 Notre présentation") + "</p>")
 + card("5. Bilan (15 min)", "<p>Quelques équipes présentent leur travail, puis on fait le bilan.</p>"
   '<details class="corr"><summary>⭐ Le bilan (à lire après la mise en commun)</summary><div class="retenir">Un <b>réseau informatique</b> est un ensemble d\'appareils électroniques <b>reliés entre eux</b> pour <b>partager des ressources et des informations</b>. Il peut être composé d\'ordinateurs, de serveurs, de routeurs, de commutateurs (switch), d\'imprimantes, de périphériques de stockage, de téléphones, de tablettes…</div></details>')
 + card("🧭 Ce que je vais apprendre dans la séquence", "<table><tr><th>Compétences</th><th>Connaissances</th></tr><tr><td>Identifier les composants d'un réseau local (terminaux, commutateurs, liaisons filaires et sans fil/WiFi) et son organisation.</td><td>Le rôle d'un terminal, d'une carte réseau, des liaisons, d'un commutateur, d'un routeur, d'un serveur.</td></tr><tr><td>Expliquer pourquoi il faut identifier les terminaux pour communiquer sur un réseau local.</td><td>Un réseau local, le réseau mondial (Internet) ; le rôle et la structure d'une adresse IP.</td></tr></table>")
))

P["seq2/d02_Le_reseau_du_college_LAN.html"] = ("Le réseau du collège — LAN", page(
 "Séquence 2 · Fiche ressource", "🏫 Le réseau du collège (LAN)", "Les éléments du réseau du collège — rappel de ce qui a été vu en 6e",
 card("Le réseau du collège en quelques mots",
   row("station.jpg", "Station de travail", "<p>Pour les élèves et les professeurs, la partie la plus visible du réseau est la <b>station de travail</b> : en général un <b>ordinateur de bureau</b>.</p><p>Différences avec l'ordinateur de la maison : il faut <b>s'identifier</b>, chacun a des <b>droits</b> selon son profil, et l'<b>espace personnel</b> n'est pas sur l'ordinateur lui-même.</p>")
   + row("serveur.jpg", "Serveur", "<p>Le <b>serveur</b> joue un rôle central : c'est lui qui reçoit les demandes d'<b>identification et de connexion</b>. Il garde les profils des utilisateurs et il <b>stocke les espaces personnels et partagés</b>. C'est pour ça que je retrouve mon travail depuis <b>n'importe quel ordinateur</b> du collège.</p>", 120)
   + row("switch.jpg", "Commutateurs", "<p>Comme il y a beaucoup de stations, on utilise des <b>commutateurs</b> (en anglais <b>switch</b>). Ce sont des boîtiers qui ressemblent à des <b>multiprises</b> : on y branche de nombreux appareils, et un câble repart vers le serveur.</p>")
   + row("imprimante.jpg", "Imprimante réseau", "<p>D'autres équipements, comme les <b>imprimantes réseau</b>, complètent le réseau du collège.</p>", 110)
   + row("cable.jpg", "Câble Ethernet", "<p>Les éléments sont reliés par des <b>câbles Ethernet</b> qui passent dans des goulottes ou dans les plafonds jusqu'au serveur.</p>", 120))
 + card("La liaison vers Internet", "<p>Le réseau du collège fonctionne très bien <b>sans Internet</b>. Mais Internet est utile pour beaucoup d'activités. C'est le <b>routeur</b> qui fait le lien (la passerelle) entre :</p><ul><li>le réseau du collège, qui est un <b>réseau local (LAN)</b> ;</li><li>et Internet, qui est un <b>réseau étendu (WAN)</b>.</li></ul>" + fig("routeurs.jpg", "Routeurs", "Des routeurs", 420))
 + '<p class="src">Fiche ressource Réseau — Clg PMF, juin 2020.</p>'
))

# =====================================================================
# SÉANCE 2
# =====================================================================
P["seq2/c2_Consignes_Seance2.html"] = ("Consignes — Séance 2", page(
 "Séquence 2 · Séance 2 · Consignes", "📋 Ce que je dois faire pendant la séance 2",
 "Le réseau du collège : je le câble avec Filius et je teste la communication.",
 card("🎯 À la fin de la séance, je sais…", "<ul><li><b>câbler</b> un réseau dans le logiciel Filius ;</li><li>faire un <b>test de communication</b> avec la commande <b>ping</b> ;</li><li>expliquer à quoi servent l'<b>adresse IP</b> et le <b>masque</b>.</li></ul>")
 + card("✏️ Je suis les étapes dans l'ordre", '<ol class="steps">'
   '<li><b class="t">Je lis la fiche de la séance</b>Il y a 2 problèmes à résoudre : câbler le réseau, puis dépanner une station.<br>' + go("d03_Seance2_Cabler_et_depanner.html", "📄 Ouvrir la fiche de la séance") + '</li>'
   '<li><b class="t">Problème 1 : je câble le réseau (40 min)</b>Avec mon équipe, j\'ouvre le fichier Filius donné par le professeur, je câble le réseau et je le fais valider. Je m\'aide de la fiche « Matériel du réseau ».<br>' + go("d04_Materiel_du_reseau_local.html", "🧰 Matériel du réseau") + ' ' + go("01_Seance2_Reseau_informatique_du_college.html", "🎯 Activité interactive", True) + '</li>'
   '<li><b class="t">Je teste avec un ping</b>Je lance un test de communication. Le câblage est bon… mais la station ne communique pas ! Je cherche pourquoi.</li>'
   '<li><b class="t">Problème 2 : je dépanne la station (40 min)</b>Je lis la fiche « Masque et adresse IP », je trouve la station mal réglée, je la répare et je teste à nouveau.<br>' + go("d05_Masque_et_adresse_IP.html", "🔢 Masque et adresse IP") + '</li>'
   '<li><b class="t">Je vérifie ce que j\'ai compris</b>Je fais le QCM.<br>' + go("01_Seance2_Reseau_informatique_du_college.html#p-qcm", "🧩 QCM", True) + '</li>'
   '</ol>')
 + '<div class="info">💾 Pour travailler à la maison, je peux installer Filius : ' + go("https://freischlad.name/Herunterladen", "Télécharger Filius", new=True) + '</div>'
))

P["seq2/d03_Seance2_Cabler_et_depanner.html"] = ("Séance 2 — Câbler et dépanner le réseau", page(
 "Séquence 2 · Séance 2 · Fiche d'activité", "🔌 Câbler et dépanner le réseau du collège", "Séance 2 (1 h 20)", FICHE
 + card("Problème 1 (40 min) : comment câbler le réseau informatique du collège ?", "<ol><li>Le professeur montre au tableau un premier câblage dans <b>Filius</b>, puis il l'efface.</li><li>Avec mon équipe, je <b>câble le réseau</b> et je montre le résultat au professeur pour validation.</li><li>Je fais un <b>test de communication (ping)</b>. Surprise : le câblage est correct, mais la station <b>ne peut pas communiquer</b> !</li><li>Avec mon équipe, je cherche <b>la panne</b>.</li><li>Une équipe présente ses résultats et on fait une carte mentale de ce qu'il faut retenir.</li></ol>"
   + "<p>" + go("d04_Materiel_du_reseau_local.html", "🧰 Fiche : matériel du réseau") + "</p><p>Ce que j'ai trouvé :</p><textarea></textarea>"
   '<details class="corr"><summary>⭐ Bilan 1 (après la mise en commun)</summary><div class="retenir">Un <b>câblage correct</b> est <b>nécessaire</b>, mais <b>pas suffisant</b> pour communiquer sur un réseau informatique.</div></details>')
 + card("Problème 2 (40 min) : comment dépanner une station de travail et tester la communication ?", "<p>Le réseau est maintenant câblé et réglé par l'administrateur réseau. Mais <b>une des stations est mal configurée</b>. Laquelle ? Comment régler le problème ?</p><ol><li>Avec le mode d'emploi, je <b>teste la communication (ping)</b> entre les stations.</li><li>Je trouve la ou les <b>pannes</b>.</li><li>Je les <b>répare</b>, puis je <b>teste à nouveau</b>.</li></ol>"
   + "<p>" + go("d05_Masque_et_adresse_IP.html", "🔢 Fiche : masque et adresse IP") + "</p><p>La station en panne et ce que j'ai changé :</p><textarea></textarea>"
   '<details class="corr"><summary>⭐ Bilan 2 (après la mise en commun)</summary><div class="retenir">Pour pouvoir communiquer, une station doit avoir une <b>adresse IP</b> et <b>appartenir au même réseau</b>.</div></details>')
 + card("📝 Évaluation", "<p>Un QCM termine la séance. " + go("01_Seance2_Reseau_informatique_du_college.html#p-qcm", "🧩 QCM — Le réseau du collège", True) + "</p>")
 + card("🎬 Pour m'aider avec Filius", "<p>Les tutoriels vidéo (« Prendre en main Filius », « Mettre en réseau ») et les fichiers Filius (LAN-Materiel.fls, LAN-Masque.fls) sont donnés par le professeur.</p>")
))

P["seq2/d04_Materiel_du_reseau_local.html"] = ("Matériel du réseau local — LAN", page(
 "Séquence 2 · Fiche ressource", "🧰 Matériel du réseau local (LAN)", "Reconnaître le matériel du réseau du collège et tester la communication",
 card("Les éléments du réseau du collège", "<p>Dans le logiciel <b>Filius</b>, les éléments du réseau sont représentés par ces images :</p>" + fig("elements_filius.jpg", "Ordinateur portable, station de travail, serveur, internet, commutateur, routeur dans Filius"))
 + card("Les connexions du réseau", row("cable_filius.jpg", "Câble Filius", "<p>Le logiciel Filius propose <b>un seul type de câble</b>, représenté ci-contre.</p>", 90))
 + card("Lancer un test de communication entre une station et le serveur", "<ol><li>Je clique sur le <b>mode simulation</b> (le bouton ▶ vert).</li><li>Je clique sur la <b>station de travail</b> à tester.</li><li>Je clique sur <b>Installation des logiciels</b>.</li><li>Je sélectionne <b>Ligne de commande</b> dans les logiciels disponibles.</li><li>Je clique sur la <b>flèche</b>, puis sur <b>Appliquer les modifications</b>.</li><li>Je clique sur le logiciel <b>Ligne de commande</b>.</li><li>Après l'invite de commande, je tape : <code style=\"background:#111;color:#7CFC00;padding:2px 8px;border-radius:6px\">ping 192.168.1.254</code></li><li>Je valide avec la touche <b>Entrée</b>.</li></ol>" + fig("ping_installation.jpg", "Fenêtre d'installation des logiciels dans Filius", "Installer la Ligne de commande", 420))
 + card("Comprendre le résultat du test", fig("ping_resultats.jpg", "Résultats du ping : réussi = 4 paquets reçus, échoué = 0 paquet reçu")
   + "<ul><li>✅ <b>Communication réussie</b> : 4 paquets transmis, <b>4 paquets reçus</b>, 0 % de paquets perdus.</li><li>❌ <b>Communication échouée</b> : 4 paquets transmis, <b>0 paquet reçu</b>, 100 % de paquets perdus.</li></ul>")
 + '<p class="src">Fiche ressource Réseau — Clg PMF, juin 2020.</p>'
))

P["seq2/d05_Masque_et_adresse_IP.html"] = ("Masque et adresse IP — LAN", page(
 "Séquence 2 · Fiche ressource", "🔢 Masque et adresse IP", "Comment chaque ordinateur est identifié sur le réseau",
 card("", '<div class="info">💡 Comme pour le <b>courrier postal</b>, dans le réseau du collège on utilise une <b>adresse</b> pour identifier chaque station de travail (et d\'autres éléments comme une imprimante). Cette adresse s\'appelle l\'<b>adresse IP</b> (Internet Protocol). C\'est la solution choisie dans le monde entier.</div>')
 + card("Structure d'une adresse IP", "<p>L'adresse IP est composée de <b>4 parties séparées par un point</b>. Chaque partie est un nombre de <b>0 à 255</b>. La plus petite adresse est 0.0.0.0 et la plus grande 255.255.255.255, mais le 0 et le 255 sont réservés à un usage spécial.</p><p>Exemple :</p>" + IPBOX(192, 168, 1, 15))
 + card("Comprendre l'adresse IP d'une station", "<p>Dans un collège, on peut organiser le réseau en <b>sous-réseaux</b>. Chaque sous-réseau regroupe des stations de travail et d'autres appareils.</p>" + fig("sous_reseaux.jpg", "Deux sous-réseaux et la fenêtre adresse IP / masque d'une station")
   + "<ul><li>L'<b>adresse IP</b> identifie avec 4 nombres l'appareil <b>et</b> le réseau auquel il appartient.</li><li>Le <b>masque</b> permet de savoir <b>combien d'appareils</b> il peut y avoir dans le sous-réseau.</li></ul>"
   '<div class="alerte">⚠️ Pour pouvoir communiquer entre eux, les appareils doivent appartenir au <b>même réseau</b>.</div>')
 + card("Vérifier l'adressage et tester la communication", "<p>La commande <b>ping</b> vérifie l'adressage et teste la communication entre deux appareils du réseau.</p><ol><li>Je passe en <b>simulation</b> (bouton ▶), puis je clique sur la station à tester pour afficher son bureau.</li><li>J'installe le logiciel <b>Ligne de commande</b>.</li><li>Après l'invite <code>\\&gt;</code>, je tape <b>ping</b> suivi de l'adresse IP de la machine à joindre.</li><li>Je valide avec <b>Entrée</b>.</li></ol>" + fig("ping_schema.jpg", "ping 192.168.1.254 entre une station à tester et le serveur", "", 380))
 + '<p class="src">Fiche ressource Réseau — Clg PMF, juin 2020.</p>'
))

# =====================================================================
# SÉANCE 3
# =====================================================================
P["seq2/c3_Consignes_Seance3.html"] = ("Consignes — Séance 3", page(
 "Séquence 2 · Séance 3 · Consignes", "📋 Ce que je dois faire pendant la séance 3",
 "J'ajoute un ordinateur au réseau et je lui donne la bonne adresse.",
 card("🎯 À la fin de la séance, je sais…", "<ul><li><b>ajouter et câbler</b> une nouvelle station dans Filius ;</li><li>lui donner une <b>adresse IP</b> correcte grâce au plan d'adressage ;</li><li>vérifier qu'elle communique avec le serveur (<b>ping</b>).</li></ul>")
 + card("✏️ Je suis les étapes dans l'ordre", '<ol class="steps">'
   '<li><b class="t">Je lis la fiche de la séance</b>' + go("d06_Seance3_Ajouter_une_station.html", "📄 Ouvrir la fiche de la séance") + '</li>'
   '<li><b class="t">J\'ajoute une station (40 min)</b>Dans le fichier Filius (LAN-IP.fls), j\'ajoute une ou plusieurs stations, je les câble, je leur donne une adresse IP et je teste le ping avec le serveur.<br>' + go("02_Seance3_Ajouter_station_adresser_reseau.html", "🎯 Activité interactive") + '</li>'
   '<li><b class="t">Je m\'entraîne</b>Je fais les exercices sur le masque et l\'adressage IP.<br>' + go("d07_Exercices_masque_et_adressage.html", "✏️ Exercices d\'entraînement") + ' ' + go("02_Seance3_Ajouter_station_adresser_reseau.html#ex1", "🧩 Version autocorrigée", True) + '</li>'
   '<li><b class="t">Je retiens l\'essentiel (20 min)</b>Je lis les deux synthèses, puis je fais le quiz final.<br>' + go("d08_Synthese_Architecture_reseau_Internet.html", "🧠 Architecture d\'un réseau") + ' ' + go("d09_Synthese_Adressage_IP.html", "🧠 Adressage IP") + ' ' + go("03_Synthese_Reseaux_informatiques.html#quiz", "🧩 Quiz final", True) + '</li>'
   '</ol>')
))

P["seq2/d06_Seance3_Ajouter_une_station.html"] = ("Séance 3 — Ajouter une station au réseau", page(
 "Séquence 2 · Séance 3 · Fiche d'activité", "➕ Ajouter une station au réseau du collège", "Séance 3 (1 h) — je réutilise tout ce que j'ai appris", FICHE
 + card("Le problème à résoudre (40 min)", '<div class="info"><b>Comment ajouter une ou plusieurs stations de travail et les intégrer au réseau ?</b></div>'
   "<p>Le professeur présente le fichier Filius et les ressources au tableau. Puis, avec mon équipe :</p><ol><li>j'<b>ajoute</b> une ou plusieurs stations de travail ;</li><li>je les <b>câble</b> ;</li><li>je leur donne une <b>adresse IP</b> ;</li><li>je <b>teste la communication</b> (ping) avec le serveur du réseau.</li></ol><p>L'adresse IP que j'ai choisie et le résultat du ping :</p><textarea></textarea>"
   "<p>" + go("02_Seance3_Ajouter_station_adresser_reseau.html", "🎯 Activité interactive") + " " + go("d05_Masque_et_adresse_IP.html", "🔢 Fiche masque et adresse IP", True) + "</p>")
 + card("Synthèses (20 min)", "<p>Les synthèses sont commentées en classe.</p><p>" + go("d08_Synthese_Architecture_reseau_Internet.html", "🧠 Architecture d'un réseau et Internet") + " " + go("d09_Synthese_Adressage_IP.html", "🧠 Adressage IP") + "</p>")
 + card("📝 Évaluation", "<p>Je fais d'abord les <b>exercices d'entraînement</b>, puis il y aura une évaluation.</p><p>" + go("d07_Exercices_masque_et_adressage.html", "✏️ Exercices d'entraînement") + "</p>")
))

P["seq2/d07_Exercices_masque_et_adressage.html"] = ("Exercices — Masque et adressage IP", page(
 "Séquence 2 · Séance 3 · Exercices", "✏️ Exercices d'entraînement : masque et adressage", "Réseau local (LAN)", FICHE
 + card("Exercice 1 — Le plan d'adressage", "<p>L'administrateur réseau doit installer une machine à l'<b>étage de gauche</b> du collège, dans la <b>salle 5</b>. C'est la <b>15<sup>e</sup> machine</b> de cette salle. Le masque du réseau est <b>255.0.0.0</b>.</p>"
   + fig("plan_adressage.jpg", "Plan du collège : IP = collège . zone . salle . n° du poste ; Collège : 10, RDC droite : 1, Étage de droite : 10, RDC gauche : 2, Étage de gauche : 20")
   + f"<p><b>1.</b> Quelle est l'adresse IP de cette machine ? {blank(60)} . {blank(60)} . {blank(60)} . {blank(60)}</p>")
 + card("Exercice 2 — Le masque de sous-réseau", "<p>Le <b>masque de sous-réseau</b> et l'<b>adresse IP</b> vont toujours ensemble : le masque identifie le <b>réseau</b>, l'adresse identifie la <b>machine</b>.</p><ol>"
   f"<li>Si le masque est <b>255.255.255.0</b>, combien de machines ce réseau peut-il accueillir ? {blank()}</li>"
   f"<li>Même question si le masque est <b>255.255.0.0</b> : {blank()}</li>"
   "<li>Avec le masque <b>255.255.255.0</b>, quelles machines du tableau peuvent communiquer avec la machine <b>10.20.6.11</b> ? Pourquoi ?</li>"
   "<li>Même question si le masque est <b>255.255.0.0</b>.</li></ol>"
   "<table><tr><td>10.20.6.1</td><td>10.20.6.2</td><td>10.20.6.3</td><td>10.20.6.4</td><td>10.20.7.5</td></tr><tr><td>10.20.6.6</td><td>10.10.6.7</td><td>10.1.6.8</td><td>10.1.6.9</td><td>10.20.5.10</td></tr></table><textarea placeholder=\"Mes réponses aux questions 3 et 4...\"></textarea>")
 + card("Exercice 3 — Le binaire", "<p>Le <b>binaire</b> est le langage des ordinateurs : ils codent les informations et calculent avec des 0 et des 1.</p><p>Exemple de comptage sur un octet :</p>"
   "<table><tr><th>128</th><th>64</th><th>32</th><th>16</th><th>8</th><th>4</th><th>2</th><th>1</th></tr><tr><td>0</td><td>0</td><td>1</td><td>0</td><td>1</td><td>0</td><td>1</td><td>0</td></tr></table>"
   "<p>128×0 + 64×0 + 32×1 + 16×0 + 8×1 + 4×0 + 2×1 + 1×0 = 32 + 8 + 2 = <b>42</b></p>"
   "<p>L'adresse IP d'un ordinateur codée sur 4 octets est :</p><table><tr><th>IP</th><td>11000000</td><td>10101000</td><td>00000001</td><td>00001100</td></tr></table><ol>"
   f"<li>Quelle est l'adresse IP complète de cet ordinateur ? {blank(200)}</li></ol><p>Le masque de sous-réseau est <b>255.255.255.0</b>.</p><ol start=\"2\">"
   f"<li>Quelle est l'identification du <b>réseau</b> ? {blank(160)}</li><li>Quelle est l'identification de la <b>machine</b> sur ce réseau ? {blank(80)}</li></ol>")
 + card("", '<details class="corr"><summary>✅ Correction (après avoir essayé !)</summary>'
   "<p><b>Exercice 1 :</b> collège 10 · étage de gauche 20 · salle 5 · poste 15 → <b>10.20.5.15</b></p>"
   "<p><b>Exercice 2 :</b> 1) <b>254</b> machines (256 − 2 adresses réservées). 2) <b>65 534</b> machines (256 × 256 − 2). 3) Avec 255.255.255.0, le réseau est 10.20.6 : <b>10.20.6.1, 10.20.6.2, 10.20.6.3, 10.20.6.4 et 10.20.6.6</b> (les 3 premiers nombres sont les mêmes). 4) Avec 255.255.0.0, le réseau est 10.20 : en plus des précédentes, <b>10.20.7.5 et 10.20.5.10</b> (mais pas 10.10.6.7, 10.1.6.8, 10.1.6.9).</p>"
   "<p><b>Exercice 3 :</b> 11000000 = 128 + 64 = 192 ; 10101000 = 128 + 32 + 8 = 168 ; 00000001 = 1 ; 00001100 = 8 + 4 = 12. 1) <b>192.168.1.12</b> 2) Réseau : <b>192.168.1</b> 3) Machine : <b>12</b></p></details>")
 + '<p class="src">Exercices d\'entraînement Réseau — Clg PMF, septembre 2019.</p>'
))

# =====================================================================
# SYNTHÈSES
# =====================================================================
P["seq2/d08_Synthese_Architecture_reseau_Internet.html"] = ("Synthèse — Architecture d'un réseau et Internet", page(
 "Séquence 2 · Ce que je dois retenir", "🧠 Architecture d'un réseau et Internet", "Cycle 4 — Technologie",
 card("Architecture d'un réseau", row("reseau_maison.jpg", "Réseau de la maison", "<p>À la maison, l'installation est simple. Mais au <b>collège</b>, comme dans toutes les entreprises, on a besoin d'un vrai <b>réseau local</b> organisé.</p>", 220)
   + fig("reseau_college.jpg", "Réseau du collège : serveurs, switchs, routeur, modem, imprimante, salle informatique, classe mobile, salle de classe"))
 + card("Les composants principaux d'un réseau", "<ul><li><b>Le modem</b> permet la connexion à <b>Internet</b>. C'est le lien entre le réseau et l'extérieur (câble téléphonique ou fibre optique).</li><li><b>Le serveur</b> permet de : gérer les autorisations des utilisateurs ; stocker leurs données ; protéger les données qui circulent entre Internet et le réseau, et dans le réseau (pare-feu / firewall).</li><li><b>Le routeur</b> relie <b>plusieurs réseaux locaux</b> ensemble. Il est dans une <b>baie de brassage</b> : une armoire technique qui regroupe les connexions du réseau.</li><li><b>Le switch</b> (commutateur) relie plusieurs équipements (ordinateurs, imprimantes…) dans le réseau local.</li><li><b>Le routeur wifi</b> fait comme le switch, mais <b>sans fil</b> (wifi). Il crée son propre petit sous-réseau.</li></ul>")
 + card("Les moyens de connexion à un réseau", "<p>On choisit selon que l'appareil est <b>fixe ou mobile</b>, et selon la <b>portée</b> et la <b>rapidité</b> voulues.</p>"
   "<table><tr><th>Moyen</th><th>Transmission</th><th>Portée</th><th>Rapidité</th><th>Signal</th></tr>"
   "<tr><td>Câble Ethernet</td><td>Filaire</td><td>😊😊😊</td><td>😊😊</td><td>Électrique</td></tr>"
   "<tr><td>Courant porteur en ligne (CPL)</td><td>Filaire</td><td>😊</td><td>😊😊</td><td>Électrique</td></tr>"
   "<tr><td>Fibre optique</td><td>Filaire</td><td>😊😊😊</td><td>😊😊😊</td><td>Lumière</td></tr>"
   "<tr><td>Wifi</td><td>Sans fil</td><td>😊</td><td>😊</td><td>Onde radio</td></tr>"
   "<tr><td>Bluetooth</td><td>Sans fil</td><td>😊</td><td>😊</td><td>Onde radio</td></tr>"
   "<tr><td>Li-Fi</td><td>Sans fil</td><td>😊</td><td>😊😊😊</td><td>Lumière (infrarouge)</td></tr>"
   "<tr><td>Satellite</td><td>Sans fil</td><td>😊😊😊</td><td>😊</td><td>Onde radio</td></tr></table>")
 + card("Un réseau mondial : Internet", "<p><b>Internet</b> est un réseau de millions d'ordinateurs et d'objets reliés entre eux pour communiquer et échanger des informations.</p><ul><li>On se connecte à Internet grâce à son <b>fournisseur d'accès (FAI)</b>, qui donne une <b>adresse IP unique</b> le temps de la connexion.</li><li>Chaque appareil connecté à Internet a donc sa propre <b>adresse IP</b>.</li><li>Des serveurs spéciaux font le lien entre une <b>adresse URL</b> et une adresse IP. Exemple : <b>youtube.fr = 173.194.40.110</b>. C'est pour ça qu'on tape juste l'URL dans le navigateur.</li></ul>" + fig("internet.jpg", "Schéma d'Internet : réseau filaire, FAI, modem, réseau Internet, serveur de stockage", "", 520))
 + '<p class="src">Synthèse Technologie — Académie de Toulouse.</p>'
))

P["seq2/d09_Synthese_Adressage_IP.html"] = ("Synthèse — Adressage IP sur un réseau", page(
 "Séquence 2 · Ce que je dois retenir", "🧠 Adressage IP sur un réseau", "Cycle 4 — Technologie",
 card("Identifier un poste sur un réseau", row("carton.jpg", "Exemple du carton : meuble 1, étage 2, rangée 3", "<p>Pour retrouver un carton dans un entrepôt, on note sa place : <b>meuble 1, étage 2, rangée 3</b>.</p><p>De la même façon, il faut un <b>plan d'adressage</b> pour identifier un ordinateur (ou un objet connecté) sur un réseau. L'<b>adresse IP</b> est la solution utilisée dans le monde entier.</p>", 300)
   + fig("plan_college.jpg", "Plan d'adressage du collège : IP = collège . zone . salle . n° du poste", "Exemple : IP 10.1.2.7 = collège 10, RDC droite 1, salle 2, poste 7"))
 + card("L'adresse IP", "<p>L'<b>adresse IP</b> (Internet Protocol) identifie <b>tout appareil</b> sur un réseau : ordinateur, imprimante, tablette, objet connecté, routeur…</p><p>Elle est composée de <b>4 parties séparées par un point</b>. Chaque partie va de <b>0 à 255</b> (le 0 et le 255 sont réservés).</p>" + IPBOX(10, 1, 2, 7)
   + row("outils_ip.jpg", "IpConfig PC et application Fing", "<p>Pour connaître l'adresse IP d'un appareil : <b>ipconfig</b> sur un ordinateur, l'application <b>Fing</b> sur un téléphone (Android, iOS).</p>", 110))
 + '<p class="src">Synthèse Technologie — Académie de Toulouse.</p>'
))
