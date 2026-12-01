# -*- coding: utf-8 -*-
# Pages HTML de la séquence 1 (conversion des PDF + consignes par séance).
# Chargé par build.py :  exec(open("outils/pages_seq1.py").read())
# Chaque page = (titre, fragment HTML). build.py l'enveloppe (doctype, retour au site, compteur).

CSS = """<style>
:root{--vert:#0f5c4d;--vert2:#1a8a72;--clair:#e8f5f1;--fond:#f4f7f6;--txt:#1d2a28;--gris:#5f6f6a;--ligne:#dbe6e2;--accent:#f2a33a;--jaune:#fff8ec;--bleu:#1f4f8f;--bleub:#e2ecfa;--rouge:#b42318;--rougeb:#fde7e4}
*{box-sizing:border-box}
body{margin:0;font-family:system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;background:var(--fond);color:var(--txt);line-height:1.6;font-size:17px}
.w{max-width:860px;margin:0 auto;padding:22px 16px 90px}
.top{background:linear-gradient(135deg,var(--vert),var(--vert2));color:#fff;border-radius:18px;padding:22px 24px;margin-bottom:18px}
.top .k{font-size:.78rem;letter-spacing:1.2px;text-transform:uppercase;opacity:.85;font-weight:700}
.top h1{margin:4px 0 4px;font-size:clamp(1.35rem,3.6vw,1.9rem);line-height:1.2}
.top p{margin:0;opacity:.92}
.card{background:#fff;border:1px solid var(--ligne);border-radius:14px;padding:16px 20px;margin:0 0 14px}
.card h2{margin:0 0 8px;font-size:1.15rem;color:var(--vert)}
.card h3{margin:14px 0 6px;font-size:1.02rem;color:var(--bleu)}
.card p{margin:6px 0}
.card ul,.card ol{margin:6px 0;padding-left:24px}.card li{margin:4px 0}
.info{background:var(--jaune);border-left:5px solid var(--accent);border-radius:10px;padding:10px 14px;margin:10px 0}
.retenir{background:var(--clair);border-left:5px solid var(--vert2);border-radius:10px;padding:10px 14px;margin:10px 0}
.alerte{background:var(--rougeb);border-left:5px solid var(--rouge);border-radius:10px;padding:10px 14px;margin:10px 0}
.steps{list-style:none;padding:0!important;margin:0;counter-reset:st}
.steps>li{position:relative;padding:12px 14px 12px 58px;margin:0 0 10px!important;background:#fff;border:1px solid var(--ligne);border-radius:12px}
.steps>li::before{counter-increment:st;content:counter(st);position:absolute;left:12px;top:11px;width:34px;height:34px;border-radius:50%;background:var(--accent);color:#fff;font-weight:800;display:grid;place-items:center}
.steps>li b.t{display:block;font-size:1.03rem;margin-bottom:2px}
.go{display:inline-block;margin-top:6px;background:var(--vert);color:#fff!important;text-decoration:none;border-radius:99px;padding:5px 14px;font-weight:700;font-size:.9rem}
.go.alt{background:var(--bleu)}
.go:hover{filter:brightness(1.1)}
figure{margin:12px 0;text-align:center}
figure img{max-width:100%;height:auto;border:1px solid var(--ligne);border-radius:10px;background:#fff}
figcaption{font-size:.86rem;color:var(--gris);margin-top:4px}
table{border-collapse:collapse;width:100%;margin:8px 0;font-size:.95rem}
th,td{border:1px solid var(--ligne);padding:7px 10px;text-align:left}
th{background:var(--clair);color:var(--vert)}
input.r{border:0;border-bottom:2px dotted var(--vert2);background:#f7fbfa;font:inherit;padding:2px 6px;min-width:120px;color:var(--bleu);font-weight:600}
textarea{width:100%;min-height:70px;border:1px solid var(--ligne);border-radius:10px;padding:8px 10px;font:inherit;font-size:.95rem;background:#fbfdfc}
details.corr{margin-top:10px;border:1px dashed var(--vert2);border-radius:10px;padding:8px 12px;background:#fbfdfc}
details.corr summary{cursor:pointer;font-weight:700;color:var(--vert)}
.bank{display:flex;flex-wrap:wrap;gap:6px;margin:8px 0}.bank span{background:var(--bleub);color:var(--bleu);border-radius:99px;padding:2px 10px;font-weight:600;font-size:.9rem}
.rendu{background:var(--bleub);border-left:5px solid var(--bleu);border-radius:10px;padding:10px 14px;margin:10px 0}
.src{font-size:.82rem;color:var(--gris);margin-top:18px}
.pr{display:flex;gap:8px;justify-content:flex-end;margin:-6px 0 12px}
.pr button{border:1px solid var(--ligne);background:#fff;border-radius:99px;padding:5px 12px;font:inherit;font-size:.85rem;cursor:pointer}
@media print{.pr,.go,details.corr{display:none!important}body{background:#fff;font-size:13px}.card,.steps>li{break-inside:avoid}a[style*="position:fixed"]{display:none!important}}
</style>"""

PRINT = '<div class="pr"><button onclick="window.print()">🖨️ Imprimer / PDF</button></div>'

def page(kind, title, sub, body):
    return CSS + f'<div class="w"><div class="top"><div class="k">{kind}</div><h1>{title}</h1>{f"<p>{sub}</p>" if sub else ""}</div>{PRINT}{body}</div>'

def card(h, inner, cls="card"):
    return f'<div class="{cls}">{f"<h2>{h}</h2>" if h else ""}{inner}</div>'

def go(href, label, alt=False, new=False):
    t = ' target="_blank" rel="noopener"' if new else ''
    return f'<a class="go{" alt" if alt else ""}" href="{href}"{t}>{label}</a>'

def blank(w=130):
    return f'<input class="r" style="width:{w}px" aria-label="mot à compléter">'

FICHE = ('<p>Prénom : <input class="r"> &nbsp; Nom : <input class="r"> &nbsp; Classe : <input class="r" style="min-width:70px;width:80px"></p>')

P = {}   # rel -> (titre, html)

# =====================================================================
# SÉANCE 1
# =====================================================================
P["seq1/c1_Consignes_Seance1.html"] = ("Consignes — Séance 1", page(
 "Séquence 1 · Séance 1 · Consignes", "📋 Ce que je dois faire pendant la séance 1",
 "Où sont les données numériques ? Je découvre ce qu'est un fichier et je range mon Drive.",
 card("🎯 À la fin de la séance, je sais…", "<ul><li>dire ce qu'est un <b>fichier</b> et comment on mesure sa <b>taille</b> ;</li><li>créer mon <b>classeur numérique</b> (mes dossiers dans Google Drive) ;</li><li>expliquer ce qu'est une <b>arborescence</b> ;</li><li>convertir des <b>octets</b> (ko, Mo, Go, To).</li></ul>")
 + card("✏️ Je suis les étapes dans l'ordre", '<ol class="steps">'
   '<li><b class="t">Situation de départ : qu\'est-ce qu\'un fichier ?</b>Avec le professeur, on essaie de déposer une vidéo sur un Digipad. Un message d\'erreur apparaît : je le note, puis je cherche ce qu\'est un fichier informatique.<br>' + go("d01_Situation_Qu_est_ce_qu_un_fichier.html", "📄 Ouvrir la fiche") + '</li>'
   '<li><b class="t">Activité 1 : je crée mon classeur numérique</b>Je suis les 10 étapes pour créer mes dossiers dans Google Drive, puis je crée le document « TEST » et je le range.<br>' + go("01_Activite_Classeur_numerique_localisation_donnees.html", "🎯 Ouvrir l'activité (onglet Activité 1)") + '</li>'
   '<li><b class="t">Je vérifie mes dossiers</b>Je compare mon Drive avec le modèle. Si besoin, je regarde le tuto Drive ou le tuto vidéo.<br>' + go("d02_Modele_Arborescence_Drive.html", "🗂️ Le modèle de mon Drive") + ' ' + go("02_Tuto_Drive.html", "🛠️ Tuto Drive", True) + ' ' + go("03_Tuto_video_Organiser_mon_Drive.html", "🎬 Tuto vidéo", True) + '</li>'
   '<li><b class="t">Activité 2 : où vont mes données ?</b>Je crée ma copie du diaporama « Mes données numériques », je la renomme et je la range dans « 0_Rentrée ». Puis je réponds aux questions.<br>' + go("01_Activite_Classeur_numerique_localisation_donnees.html", "🎯 Ouvrir l'activité (onglet Activité 2)") + '</li>'
   '<li><b class="t">Je comprends l\'arborescence</b>Je lis la fiche « Ranger son ordinateur comme son armoire », puis je joue au jeu « Range l\'armoire ! ».<br>' + go("d03_Ranger_son_ordinateur_comme_son_armoire.html", "🧠 La fiche armoire") + ' ' + go("04_Jeu_Range_l_armoire_arborescence.html", "🎮 Le jeu", True) + '</li>'
   '<li><b class="t">Je convertis les octets</b>Je lis l\'escalier des octets et je fais les 5 exercices « À toi de jouer ».<br>' + go("d04_Convertir_les_octets.html", "🔢 Ouvrir la fiche") + '</li>'
   '<li><b class="t">Je retiens l\'essentiel</b>Je lis la synthèse et je fais le quiz.<br>' + go("05_Synthese_Arborescence_Drive.html", "🧠 Synthèse") + ' ' + go("05_Synthese_Arborescence_Drive.html#quiz", "🧩 Quiz", True) + '</li>'
   '</ol>')
 + card("", "📤 <b>Je rends mon travail :</b> tous mes documents (TEST, Act1, Act2, diaporama) sont rangés dans mon Drive, comme sur le " + go("d02_Modele_Arborescence_Drive.html", "🗂️ modèle de mon Drive") + ".", "rendu")
))

P["seq1/d01_Situation_Qu_est_ce_qu_un_fichier.html"] = ("Qu'est-ce qu'un fichier ?", page(
 "Séquence 1 · Séance 1 · Fiche d'activité", "📄 Qu'est-ce qu'un fichier informatique ?",
 "Situation de départ de la séance 1", FICHE
 + card("1. La situation", "<p>On doit <b>ajouter une vidéo</b> (qui se trouve dans un Drive partagé) sur un <b>Digipad</b>.</p><p>"
   + go("https://drive.google.com/drive/folders/1TFHsXmBKD-XhoqiHXCHIVdWl27Fs9RqM?usp=drive_link", "📁 Drive partagé (la vidéo)", new=True) + " "
   + go("https://digipad.app/p/93741/0d37b810721d4", "📌 Le Digipad", True, True) + "</p>"
   "<p><b>Question :</b> lors de l'importation de la vidéo, un <b>message d'erreur</b> apparaît. Lequel ?</p><textarea placeholder=\"J'écris le message d'erreur...\"></textarea>")
 + card("2. Le problème à résoudre", "<ul><li>Qu'est-ce qu'un <b>fichier informatique</b> ?</li><li>Comment mesurer la <b>taille</b> d'un fichier ?</li></ul>")
 + card("3. Ce que je pense (avec la classe)", "<p>On échange à l'oral : comment définir un fichier ? comment mesurer sa taille ?</p><p><b>Notre constat :</b></p><textarea></textarea>")
 + card("4. Je cherche", "<p>Je fais une recherche rapide sur Internet. Mots-clés : <b>fichier informatique</b>, <b>définition informatique</b>.</p><p>Je note ce que je trouve sur ma feuille de recherche.</p>")
 + card("5. Conclusion", "<p>Notre définition commune :</p><p><b>Un fichier informatique est</b></p><textarea placeholder=\"...\"></textarea>", "card")
))

P["seq1/d02_Modele_Arborescence_Drive.html"] = ("Modèle de mon Drive", page(
 "Séquence 1 · Séance 1 · Modèle", "🗂️ Le modèle de mon Drive de Technologie",
 "Arborescence à reproduire dans mon Google Drive (2026-2027)",
 card("Mes dossiers doivent ressembler à ça", '<figure><img src="img/arborescence_drive.png" alt="Arborescence : 2026-2027 > Technologie > 5eme NOM PRENOM > 0_rentrée (test) et 1_ Les données numériques - Séance1 (Act1, Act2, Act3)"><figcaption>Bleu foncé = dossier de classement · Bleu = dossier de séance · Vert = Google Doc · Orange = Google Slides</figcaption></figure>')
 + card("Je lis le chemin, de gauche à droite", "<ol><li><b>2026-2027</b> : l'année</li><li><b>Technologie</b> : la matière</li><li><b>5eme NOM PRENOM</b> : mon dossier (je mets mon vrai nom)</li><li><b>0_rentrée</b> : le document <i>test</i></li><li><b>1_ Les données numériques - Séance1</b> : Act1, Act2 (Google Docs) et Act3 (Google Slides)</li></ol>"
   '<div class="info">💡 Le chiffre au début du nom (0_, 1_…) sert à <b>garder les dossiers dans l\'ordre</b>.</div>')
))

P["seq1/d03_Ranger_son_ordinateur_comme_son_armoire.html"] = ("Ranger son ordinateur comme son armoire", page(
 "Séquence 1 · Séance 1 · Synthèse", "🧠 Ranger son ordinateur comme son armoire",
 "Dans ta chambre, tu ranges tes vêtements dans une armoire, avec des tiroirs. L'ordinateur range ses informations exactement de la même façon !",
 card("L'armoire et son arborescence", '<figure><img src="img/armoire_modele.png" alt="Armoire avec tiroirs T-shirts, Pantalons, Chaussettes et petit tiroir Sport, et son arborescence"></figure>')
 + card("Ce qu'il faut comprendre", "<ul><li><b>L'armoire</b>, c'est le <b>disque</b> de l'ordinateur : le grand meuble qui contient tout.</li><li><b>Les tiroirs</b>, ce sont les <b>dossiers</b> : ils servent à trier et à ranger.</li><li><b>Les vêtements</b>, ce sont les <b>fichiers</b> : les vraies informations (un cours, une photo, une chanson).</li><li><b>Un tiroir dans un tiroir</b> : dans le tiroir Chaussettes, il y a un petit tiroir Sport. Dans l'ordinateur, c'est un <b>sous-dossier</b> : un dossier rangé dans un autre dossier. On peut en mettre autant qu'on veut !</li></ul>"
   '<div class="retenir">🌳 Le dessin de droite ressemble à un arbre avec ses branches : on l\'appelle une <b>arborescence</b>.</div>')
 + card("Pour trouver un fichier : suivre le chemin", "<p>Le matin, pour trouver tes chaussettes de foot, tu ne vides pas toute l'armoire. Tu ouvres le tiroir Chaussettes, puis le petit tiroir Sport, et tu prends la paire. L'ordinateur fait pareil :</p>"
   '<div class="info" style="font-weight:700;font-size:1.05rem">Armoire › Chaussettes › Sport › Paire de foot</div><p>Ce chemin s\'appelle le <b>chemin d\'accès</b>.</p>')
 + card("Les bonnes habitudes de rangement", "<ol><li><b>Pas de vrac.</b> Si tout est mélangé dans un seul tiroir, on perd du temps. Pareil pour un bureau d'ordinateur plein de fichiers.</li><li><b>Des noms clairs.</b> Un tiroir appelé « Trucs » n'aide personne. Un dossier doit avoir un nom qui dit ce qu'il contient.</li><li><b>Un tiroir dans un tiroir.</b> Comme le petit tiroir Sport, on peut créer un sous-dossier pour trier encore mieux.</li></ol>")
 + card("✏️ À toi de jouer !", "<p>Range ces vêtements dans l'armoire, puis complète l'arborescence : <b>Pull vert, Short, Bonnet, Sweat, Écharpe, Bermuda</b>. Choisis toi-même le nom des 3 tiroirs.</p>"
   '<figure><img src="img/armoire_a_toi.png" alt="Armoire vide à compléter avec 3 tiroirs"></figure>'
   "<table><tr><th>Tiroir (dossier)</th><th>Vêtements (fichiers)</th></tr>" + "".join(f"<tr><td>{blank(160)}</td><td>{blank(140)} {blank(140)}</td></tr>" for _ in range(3)) + "</table>"
   '<details class="corr"><summary>✅ Une solution possible (après avoir essayé !)</summary><p>Tiroir <b>Hiver</b> : Bonnet, Écharpe · Tiroir <b>Hauts</b> : Pull vert, Sweat · Tiroir <b>Bas</b> : Short, Bermuda. D\'autres rangements sont possibles, l\'important est que le nom du tiroir dise ce qu\'il contient.</p></details>')
))

P["seq1/d04_Convertir_les_octets.html"] = ("Convertir les octets", page(
 "Séquence 1 · Séance 1 · Exercice", "🔢 Convertir les octets", "Fiche élève — Technologie",
 card("1. C'est quoi un octet ?", "<p>L'<b>octet</b> (symbole <b>o</b>) sert à mesurer la <b>taille d'un fichier</b> ou la place dans une mémoire (clé USB, téléphone, disque dur).</p><p>Comme on a le mètre, le kilomètre… on a aussi des grandes unités pour l'octet :</p>"
   "<table><tr><th>Symbole</th><th>Nom</th><th>Vaut</th></tr><tr><td>ko</td><td>kilooctet</td><td>1 000 octets</td></tr><tr><td>Mo</td><td>mégaoctet</td><td>1 000 ko</td></tr><tr><td>Go</td><td>gigaoctet</td><td>1 000 Mo</td></tr><tr><td>To</td><td>téraoctet</td><td>1 000 Go</td></tr></table>")
 + card("2. L'escalier des octets", '<figure><img src="img/escalier_octets.png" alt="Escalier o, ko, Mo, Go, To : je monte = je divise par 1000, je descends = je multiplie par 1000"></figure>'
   '<div class="retenir">Chaque marche est <b>1 000 fois plus grande</b> que la marche d\'en dessous.<br>⬆️ Je <b>MONTE</b> (vers To) : je <b>DIVISE</b> par 1 000.<br>⬇️ Je <b>DESCENDS</b> (vers o) : je <b>MULTIPLIE</b> par 1 000.<br>Une marche = une opération. Deux marches = deux opérations.</div>')
 + card("3. Exemple : un fichier de 0,5 Go", "<p><b>Question :</b> combien font 0,5 Go en Mo, en ko, en octets et en To ?</p><h3>a) Je descends l'escalier (× 1 000 à chaque marche)</h3>"
   "<table><tr><th>Marche</th><th>Calcul</th><th>Résultat</th></tr><tr><td>Go → Mo</td><td>0,5 × 1 000</td><td><b>500 Mo</b></td></tr><tr><td>Mo → ko</td><td>500 × 1 000</td><td><b>500 000 ko</b></td></tr><tr><td>ko → o</td><td>500 000 × 1 000</td><td><b>500 000 000 octets</b></td></tr></table>"
   "<h3>b) Je monte l'escalier (÷ 1 000)</h3><table><tr><th>Marche</th><th>Calcul</th><th>Résultat</th></tr><tr><td>Go → To</td><td>0,5 ÷ 1 000</td><td><b>0,0005 To</b></td></tr></table>")
 + card("4. L'astuce de la virgule", "<p>1 000, c'est <b>3 zéros</b>. Donc :</p><ul><li><b>× 1 000</b> : je décale la virgule de <b>3 rangs vers la droite</b> (j'ajoute des zéros si besoin). Exemple : 0,5 → 0,500 → 500</li><li><b>÷ 1 000</b> : je décale la virgule de <b>3 rangs vers la gauche</b>. Exemple : 0,5 → 0,0005</li></ul>")
 + card("5. ✏️ À toi de jouer !", "<ol>"
   f"<li>Ma clé USB fait 32 Go. Combien de Mo ? {blank()} Mo</li>"
   f"<li>Une photo pèse 3 Mo. Combien de ko ? {blank()} ko</li>"
   f"<li>Un fichier texte pèse 2 000 octets. Combien de ko ? {blank()} ko</li>"
   f"<li>Un film pèse 4 500 Mo. Combien de Go ? {blank()} Go</li>"
   f"<li>Un disque dur fait 2 To. Combien de Go ? {blank()} Go. Et de Mo ? {blank()} Mo</li></ol>"
   '<details class="corr"><summary>✅ Correction (après avoir essayé !)</summary><ol><li>32 × 1 000 = <b>32 000 Mo</b></li><li>3 × 1 000 = <b>3 000 ko</b></li><li>2 000 ÷ 1 000 = <b>2 ko</b></li><li>4 500 ÷ 1 000 = <b>4,5 Go</b></li><li>2 × 1 000 = <b>2 000 Go</b> ; 2 000 × 1 000 = <b>2 000 000 Mo</b></li></ol></details>')
))

# =====================================================================
# SÉANCE 2
# =====================================================================
P["seq1/c2_Consignes_Seance2.html"] = ("Consignes — Séance 2", page(
 "Séquence 1 · Séance 2 · Consignes", "📋 Ce que je dois faire pendant la séance 2",
 "Cybersécurité : je protège mes données avec un mot de passe solide.",
 card("🎯 À la fin de la séance, je sais…", "<ul><li>dire ce qu'est la <b>cybersécurité</b> ;</li><li>reconnaître un <b>mot de passe solide</b> et en créer un ;</li><li>connaître les <b>règles du collège</b> sur les mots de passe ;</li><li>savoir <b>quoi faire</b> en cas de cyberattaque.</li></ul>")
 + card("✏️ Je suis les étapes dans l'ordre", '<ol class="steps">'
   '<li><b class="t">Je découvre la séquence « Cybersécurité »</b>Je lis à quoi va servir cette séquence.<br>' + go("d05_Cybersecurite_Presentation.html", "📄 Présentation") + '</li>'
   '<li><b class="t">Fichiers, taille et mots de passe</b>Je fais l\'activité interactive.<br>' + go("06_Seance2_Fichiers_taille_mots_de_passe.html", "🎯 Ouvrir l'activité") + '</li>'
   '<li><b class="t">Mots de passe dépassés</b>Je regarde les vidéos, je teste des mots de passe sur les sites, puis avec mon équipe je trouve les règles d\'un <b>mot de passe solide</b>.<br>' + go("d06_Mots_de_passe_depasses.html", "🔑 Ouvrir la fiche") + '</li>'
   '<li><b class="t">Les règles du collège</b>Je lis la politique de gestion des mots de passe de l\'établissement (surtout la partie 4 « Les bonnes pratiques »).<br>' + go("d07_Politique_gestion_mots_de_passe.html", "📄 Ouvrir le document") + '</li>'
   '<li><b class="t">Et si on est attaqué ?</b>Je lis les 3 étapes à suivre en cas de cyberattaque.<br>' + go("d08_Que_faire_en_cas_de_cyberattaque.html", "🚨 Ouvrir la fiche") + '</li>'
   '<li><b class="t">Je complète le bilan et je retiens l\'essentiel</b>Je complète le bilan à la fin de la fiche « Mots de passe dépassés », puis je lis la synthèse et je fais les quiz.<br>' + go("07_Synthese_Seance2_Cybersecurite.html", "🧠 Synthèse") + ' ' + go("06_Seance2_Fichiers_taille_mots_de_passe.html#quiz-mdp", "🧩 Quiz", True) + '</li>'
   '</ol>')
 + card("", "📤 <b>Je rends mon travail :</b> mes réponses sont rangées dans mon Drive, dans le dossier de la séquence 1.", "rendu")
))

P["seq1/d05_Cybersecurite_Presentation.html"] = ("Cybersécurité — Présentation", page(
 "Séquence 1 · Cybersécurité", "🔒 Cybersécurité — Présentation de la séquence", "Cycle 4 · Niveau cinquième",
 card("📘 À quoi sert cette séquence ?", "<p>Cette séquence te fait découvrir les <b>bases de la cybersécurité</b> pour que tu connaisses les <b>risques</b> quand tu utilises les réseaux informatiques.</p><p>Tu vas apprendre quelques <b>règles de sécurité</b>, découvrir les <b>droits d'auteur</b> (la propriété intellectuelle) et comprendre que <b>chacun est responsable</b> face à la cyberviolence.</p>")
 + card("🧭 Ce que je vais apprendre", "<table><tr><th>Compétences</th><th>Mots importants</th></tr>"
   "<tr><td>Trouver des règles pour <b>sécuriser</b> mon environnement numérique et <b>respecter le travail des autres</b>.</td><td>Données personnelles, traces numériques (cookies, géolocalisation), identification, authentification, propriété intellectuelle.</td></tr>"
   "<tr><td>Comprendre la <b>responsabilité de chacun</b> (cyberviolence, vie privée, usurpation d'identité).</td><td>Cyberviolence, usurpation d'identité, usage détourné.</td></tr></table>")
 + card("🗓️ Le déroulement", '<ol><li><b>Mots de passe dépassés</b> (séance 2 du site)</li><li><b>Phishing et hameçonnage</b> (séance 3 du site)</li><li><b>Le plagiat</b> (séances 4 et 5 du site)</li><li><b>Évaluation</b></li></ol>')
))

P["seq1/d06_Mots_de_passe_depasses.html"] = ("Mots de passe dépassés", page(
 "Séquence 1 · Séance 2 · Fiche d'activité", "🔑 Mots de passe dépassés", "Cybersécurité · Niveau cinquième", FICHE
 + card("1. La situation", "<p>Au collège, pour te connecter à l'espace numérique de travail, tu dois connaître ton <b>nom d'utilisateur</b> et ton <b>mot de passe</b>. C'est la <b>première barrière</b> de protection.</p><p>Je regarde les vidéos :</p><p>"
   + go("https://www.dailymotion.com/video/x6lxrwt", "🎬 Vidéo 1", new=True) + " " + go("https://www.dailymotion.com/video/x7txg0c", "🎬 Vidéo 2", new=True) + "</p><p>J'explique ce qu'on peut faire et je note mes questions :</p><textarea></textarea>")
 + card("2. Le problème à résoudre", '<div class="info"><b>« Que faut-il faire pour bien protéger ses données ? »</b></div><p>Mots importants : <b>cybersécurité</b>, <b>cyberattaque</b>, <b>données personnelles</b>, <b>mot de passe</b>.</p><p>J\'écris ce que je sais déjà sur les règles pour sécuriser mes comptes :</p><textarea></textarea>')
 + card("3. Je cherche avec mon équipe (25 min)", "<ul><li>À l'aide des ressources, je trouve ce qui fait un <b>« mot de passe solide »</b> : nombre de caractères, chiffres, caractères spéciaux, majuscules…</li><li>Je <b>teste</b> quelques mots de passe sur les sites et je découvre combien de temps il faut pour les casser.</li><li>Je <b>change mon mot de passe</b> du réseau du collège, puis je me reconnecte pour vérifier qu'il marche.</li><li>Situation : un élève trouve un <b>smartphone perdu</b>. Que faut-il faire ? (Il faut retrouver la personne pour le lui rendre.)</li><li>Quelques équipes présentent leur travail au tableau.</li></ul>"
   "<h3>🔗 Mes ressources</h3><p>"
   + go("https://www.cnil.fr/fr/generer-un-mot-de-passe-solide", "CNIL : générer un mot de passe solide", new=True) + " "
   + go("https://ppc-formation.fr/divers/mdp/mdp.html", "Tester un mot de passe", True, True) + " "
   + go("https://tube-numerique-educatif.apps.education.fr/videos/embed/979dbd50-1446-483b-ae24-f913d46819ba", "🎬 Un mot de passe robuste", new=True) + " "
   + go("https://www.cybermalveillance.gouv.fr/tous-nos-contenus/kit-de-sensibilisation", "Kit cybermalveillance (p. 3 et 4)", True, True) + "</p>"
   "<p>Pour aller plus loin (le smartphone perdu) : " + go("https://ppc-formation.fr/divers/smartphone/smartphone.html", "Activité 1", new=True) + " " + go("https://ppc-formation.fr/divers/smartphone/2/smartphone.html", "Activité 2", True, True) + "</p>")
 + card("⭐ 4. Bilan à compléter (15 min)", '<div class="bank"><span>12</span><span>longs</span><span>complexes</span><span>majuscules</span><span>chiffres</span><span>double authentification</span><span>gestionnaire</span></div>'
   f"<p>Pour réduire les risques et éviter un piratage de mes comptes en ligne, il faut utiliser des mots de passe suffisamment {blank()}, {blank()} et <b>différents</b> pour chaque équipement et service.</p>"
   f"<p>Un mot de passe fort, difficile à craquer, a : au moins {blank(60)} caractères, des minuscules, des {blank()}, des symboles (?#@…) et des {blank()}.</p>"
   f"<p>Au moindre doute, je change de mot de passe et j'active la {blank(200)} chaque fois que c'est possible.</p>"
   f"<p>Enfin, j'utilise un {blank()} de mots de passe pour les ranger de manière sécurisée.</p>"
   '<details class="corr"><summary>✅ Correction (après avoir essayé !)</summary><p>longs · complexes · 12 · majuscules · chiffres · double authentification · gestionnaire</p></details>')
))

P["seq1/d07_Politique_gestion_mots_de_passe.html"] = ("Politique de gestion des mots de passe", page(
 "Séquence 1 · Séance 2 · Document", "📄 Politique de gestion des mots de passe",
 "Service informatique de l'Établissement Régional de Tunis (ERT) — Lycée français Pierre Mendès France",
 card("1. Introduction", "<p>Pour accéder à sa messagerie, aux réseaux sociaux ou à un autre service en ligne, il faut presque toujours créer un compte et un mot de passe. Comme il y a beaucoup de mots de passe à créer, on est tenté de choisir un mot de passe facile, du type <b>0123456789</b>.</p><p>Beaucoup de mots de passe utilisent aussi une information personnelle, comme la <b>date de naissance</b>. Ces mots de passe sont <b>très faciles à trouver</b> pour les cybercriminels. C'est pourquoi il faut respecter quelques règles.</p>")
 + card("2. Qu'est-ce qu'une politique de gestion des mots de passe ?", "<p>C'est une <b>liste de règles</b> pour mieux protéger l'accès aux outils et aux données de l'établissement. Elle est mise en place par le service informatique. Elle parle de :</p><ul><li>la complexité du mot de passe ;</li><li>son renouvellement régulier ;</li><li>la confidentialité ;</li><li>un mot de passe différent pour chaque accès ;</li><li>la double authentification ;</li><li>la sensibilisation de tous ;</li><li>le contrôle des bonnes pratiques ;</li><li>l'utilisation d'un gestionnaire de mots de passe.</li></ul>")
 + card("3. Les avantages", "<p>Ces règles <b>réduisent beaucoup les attaques</b> qui cherchent à voler des données ou à se faire passer pour quelqu'un d'autre. Elles donnent aussi à chacun un cadre simple pour bien gérer ses mots de passe.</p>")
 + card("4. Les bonnes pratiques",
   "<h3>4.1 Créer un mot de passe complexe</h3><p>Un mot de passe complexe doit contenir :</p><ul><li><b>au moins 12 caractères</b> ;</li><li>des <b>caractères spéciaux</b> (signes de ponctuation) ;</li><li>des <b>chiffres</b> ;</li><li>des <b>majuscules et des minuscules</b>.</li></ul><p>Il protège contre les attaques « par force brute » (un programme qui essaie toutes les combinaisons). N'utilise pas de noms propres, de mots du dictionnaire, de dates ou d'informations personnelles.</p>"
   "<h3>4.2 Changer régulièrement ses mots de passe</h3><p>Même un bon mot de passe peut être découvert avec le temps. Il est conseillé de le changer <b>tous les 3 mois</b>, et tout de suite en cas de doute (par exemple si un site où tu as un compte a été piraté).</p>"
   "<h3>4.3 Garder ses mots de passe secrets : 7 règles</h3><ol><li>Ne partage <b>jamais</b> tes mots de passe, même avec un adulte de confiance ou un camarade.</li><li>Ne demande jamais à quelqu'un de créer un mot de passe pour toi.</li><li>À la première connexion, si on te donne un mot de passe, <b>change-le tout de suite</b>.</li><li>N'envoie jamais un mot de passe par mail, SMS, téléphone ou par écrit.</li><li>N'écris jamais tes identifiants sur un papier ou dans un fichier (Excel, bloc-notes…).</li><li>Ne réutilise jamais un ancien mot de passe.</li><li>Sur un wifi public (hôtel…), préfère une connexion privée ou un VPN.</li></ol>"
   "<h3>4.4 Un mot de passe différent pour chaque service</h3><p>N'utilise pas le même mot de passe pour ta messagerie et pour un autre compte. Sinon, si un pirate trouve un mot de passe, il peut <b>ouvrir tous tes comptes d'un coup</b> !</p>")
 + card("5. Activer la double authentification", "<p>Certains services demandent <b>deux preuves</b> pour se connecter : d'abord l'identifiant et le mot de passe, puis un <b>code secret</b> envoyé sur le téléphone. Il existe aussi l'empreinte digitale. Google Workspace et Meta le proposent.</p>")
 + card("6. Sensibiliser tout le monde", "<p>Les règles marchent seulement si <b>tout le monde</b> connaît les risques et les bonnes habitudes.</p>")
 + card("7. Conclusion", '<div class="retenir">De bonnes règles + de bonnes habitudes + la double authentification = <b>moins de risques</b> avec les mots de passe.</div>')
 + '<p class="src">Source : document IT-ERT n° 02.25.002 v3 (février 2025), texte simplifié pour les élèves de 5e.</p>'
))

P["seq1/d08_Que_faire_en_cas_de_cyberattaque.html"] = ("Que faire en cas de cyberattaque ?", page(
 "Séquence 1 · Séance 2 · Document", "🚨 Que faire en cas de cyberattaque ?", "Les étapes clés (fiche destinée aux responsables d'un établissement ou d'une entreprise)",
 card("1️⃣ Premiers réflexes", "<ul><li>Alertez <b>immédiatement</b> votre support informatique.</li><li><b>Isolez</b> les systèmes attaqués.</li><li>Constituez une <b>équipe de gestion de crise</b>.</li><li>Tenez un <b>registre</b> des événements.</li><li><b>Préservez les preuves</b> de l'attaque.</li></ul>", "card")
 + card("2️⃣ Piloter la crise", "<ul><li>Mettez en place des <b>solutions de secours</b>.</li><li>Déclarez le sinistre auprès de votre <b>assureur</b>.</li><li>Alertez votre <b>banque</b>.</li><li><b>Déposez plainte</b>.</li><li>Identifiez l'<b>origine</b> de l'attaque et son étendue.</li><li>Notifiez l'incident à la <b>CNIL</b>.</li><li>Gérez votre <b>communication</b>.</li></ul>")
 + card("3️⃣ Sortir de la crise", "<ul><li>Faites une <b>remise en service</b> progressive et contrôlée.</li><li>Tirez les <b>enseignements</b> de l'attaque et définissez des plans d'action.</li></ul>")
 + card("☎️ Contacts utiles", "<table><tr><th>Conseils et assistance</th><th>Violation de données personnelles</th><th>Police, gendarmerie</th></tr><tr><td>Service informatique — Établissement Régional de Tunis<br>informatique@ert.tn</td><td>CNIL : <a href=\"https://www.cnil.fr/fr/notifier-une-violation-de-donnees-personnelles\" target=\"_blank\" rel=\"noopener\">notifier une violation</a></td><td><b>197</b></td></tr></table>")
 + '<div class="info">💡 <b>Et moi, élève ?</b> Si je pense qu\'un de mes comptes est piraté : je préviens <b>tout de suite</b> un adulte (professeur, parents), je <b>change mon mot de passe</b> et je ne supprime pas les messages suspects (ce sont des preuves).</div>'
 + '<p class="src">Source : cybermalveillance.gouv.fr (Licence Ouverte v2.0), adapté par le service informatique de l\'ERT.</p>'
))

# =====================================================================
# SÉANCE 3
# =====================================================================
P["seq1/c3_Consignes_Seance3.html"] = ("Consignes — Séance 3", page(
 "Séquence 1 · Séance 3 · Consignes", "📋 Ce que je dois faire pendant la séance 3",
 "Phishing et hameçonnage : comment passer à travers les filets ?",
 card("🎯 À la fin de la séance, je sais…", "<ul><li>expliquer ce qu'est le <b>phishing</b> (hameçonnage) ;</li><li>repérer les <b>7 indices</b> d'un faux message ;</li><li>savoir comment <b>me protéger</b>.</li></ul>")
 + card("✏️ Je suis les étapes dans l'ordre", '<ol class="steps">'
   '<li><b class="t">Je regarde les deux vidéos</b>« Réception colis » et « L\'hameçonnage : comment pêcher un internaute ? ». Je note ce que je comprends et mes questions.<br>' + go("d09_Phishing_et_hameconnage.html", "🎣 Ouvrir la fiche") + '</li>'
   '<li><b class="t">J\'écris ce que je sais déjà</b>As-tu déjà reçu un faux mail ou un faux SMS ? Comment s\'en protéger ? (dans la fiche)</li>'
   '<li><b class="t">Je joue le détective</b>Je reçois un mail suspect : je cherche tous les indices qui montrent que c\'est une arnaque.<br>' + go("08_Seance3_Phishing_hameconnage.html", "🎯 Ouvrir l'activité") + '</li>'
   '<li><b class="t">Bonus : comment fait le pirate ?</b>Je découvre avec le logiciel Netsim comment un pirate vole des identifiants.<br>' + go("d10_Netsim_Vol_d_identifiants.html", "💻 Ouvrir la fiche Netsim", True) + '</li>'
   '<li><b class="t">Je retiens l\'essentiel</b>Je lis le bilan (les 7 signes à surveiller), la synthèse, puis je fais le quiz.<br>' + go("09_Synthese_Seance3_Phishing.html", "🧠 Synthèse") + ' ' + go("09_Synthese_Seance3_Phishing.html#quiz", "🧩 Quiz", True) + '</li>'
   '</ol>')
))

P["seq1/d09_Phishing_et_hameconnage.html"] = ("Phishing et hameçonnage", page(
 "Séquence 1 · Séance 3 · Fiche d'activité", "🎣 Phishing et hameçonnage : comment passer à travers les filets ?", "Cybersécurité · Niveau cinquième", FICHE
 + card("1. La situation", "<p>Il existe beaucoup de menaces en ligne : virus, logiciels malveillants, <b>phishing</b>… Je regarde les deux vidéos (elles sont dans la séance 3 du site) :</p><ul><li>« Réception colis »</li><li>« L'hameçonnage (ou phishing en anglais) : comment pêcher un internaute ? »</li></ul><p>J'explique ce que je comprends et je note mes questions (5 min) :</p><textarea></textarea>")
 + card("2. Le problème à résoudre (10 min)", '<div class="info"><b>« Phishing et hameçonnage : comment passer à travers les filets ? »</b></div>')
 + card("3. Ce que je sais déjà (5 min)", "<p>J'écris ce que je connais sur le phishing (mails ou SMS reçus) et comment s'en protéger :</p><textarea></textarea>")
 + card("4. J'enquête avec mon équipe (20 min)", "<ul><li>Je me mets dans la situation de quelqu'un qui reçoit un <b>mail malveillant</b>.</li><li><b>Consigne :</b> je trouve les <b>indices</b> qui montrent que c'est une tentative de fraude (le mail d'exemple est dans l'activité de la séance).</li><li>Quelques équipes présentent leur travail, puis on fait le bilan ensemble.</li></ul><p>"
   + go("08_Seance3_Phishing_hameconnage.html", "🎯 L'activité du mail suspect") + " " + go("https://www.dailymotion.com/video/x8rvpgc", "🎬 Vidéo", True, True) + "</p>"
   "<p><b>Activité en plus :</b> simulation d'une cyberattaque avec le logiciel Netsim. " + go("d10_Netsim_Vol_d_identifiants.html", "💻 Fiche Netsim", True) + "</p>")
 + card("⚠️ 5. Bilan : les signes à surveiller", '<ol><li>L\'<b>adresse e-mail</b> de l\'expéditeur.</li><li>Des <b>demandes de renseignements personnels</b>.</li><li>Des <b>liens suspects</b>.</li><li>Des demandes <b>urgentes ou menaçantes</b>.</li><li>Un contenu et une <b>orthographe douteux</b>.</li><li>Des <b>pièces jointes</b> suspectes.</li><li>Des <b>incohérences</b> dans l\'identité de l\'expéditeur ou de l\'entreprise.</li></ol><div class="retenir">Au moindre doute : je <b>ne clique pas</b>, je <b>ne réponds pas</b>, je <b>préviens un adulte</b>.</div>')
))

_ns = lambda i, alt, cap: f'<figure><img src="img/netsim_{i}.jpg" alt="{alt}" loading="lazy"><figcaption>{cap}</figcaption></figure>'
P["seq1/d10_Netsim_Vol_d_identifiants.html"] = ("Netsim — Vol d'identifiants", page(
 "Séquence 1 · Séance 3 · Pour aller plus loin", "💻 Netsim : le vol d'identifiants", "Logiciel Simulateur de réseau 12.2",
 card("C'est quoi ?", "<p>Le logiciel est payant, mais tu peux l'installer à la maison et l'utiliser dans sa version limitée. Ce document te montre la <b>technique des pirates</b> pour voler des données.</p>"
   '<div class="info">Le <b>vol d\'identifiants</b>, c\'est récupérer ce qui permet de se connecter à un site (<b>nom de compte et mot de passe</b>) en faisant croire à la victime qu\'elle est sur le <b>vrai site</b>. Pour cela, le pirate l\'amène vers un <b>faux site</b> grâce à un lien dans un mail.</div>'
   "<p>Le pirate utilise les postes <b>Hacker</b> ou <b>MITM</b> de ce réseau :</p>" + _ns(1, "Schéma du réseau Netsim", "Le réseau de la simulation"))
 + card("1. Construire l'attaque", "<ol><li>Cliquer sur le bouton <b>Pannes</b> (groupe Construction). Clic droit sur <b>Hacker</b> → <b>Définir l'attaque</b> (ou double-clic).</li></ol>" + _ns(2, "Fenêtre de paramétrage de l'attaque", "Choisir l'objectif de l'attaque")
   + "<ol start=\"2\"><li>Choisir <b>Vol d'identifiants</b> comme objectif. Ajouter les destinataires du mail : <b>Joe</b> et <b>Bob</b>.</li><li>Mettre un objet et écrire (ou générer) le mail.</li></ol>" + _ns(3, "Paramétrage du mail de phishing", "Le mail piégé")
   + "<p>L'adresse dans le mail pointe vers le Hacker (203.1.1.2). On peut utiliser un nom de domaine qui ressemble à celui de la banque, par exemple <b>bmp.com</b>.</p>"
   + "<ol start=\"4\"><li>Lancer le serveur web du Hacker (clic droit → Site web → Serveur web → activer).</li><li>Revenir dans l'attaque et générer la page d'accueil du faux site.</li></ol>"
   + _ns(4, "Rendu du faux mail", "Le faux mail vu par la victime") + _ns(5, "Rendu de la fausse page", "La fausse page de connexion"))
 + card("2. Lancer l'attaque", "<p>Fermer les fenêtres et choisir une vitesse de simulation avec pannes et attaques. L'icône du pirate apparaît sur la station :</p>" + _ns(6, "Icône du hacker", "")
   + "<p>Clic droit sur <b>Hacker</b> → <b>Lancer l'attaque</b>. Les mails sont envoyés. On ouvre la messagerie de Joe :</p>" + _ns(7, "Messagerie de Joe", "Joe reçoit le mail")
   + "<p>Joe clique sur le lien et remplit le formulaire du faux site :</p>" + _ns(8, "Faux site", "Joe tape son identifiant et son mot de passe…")
   + "<p>Les identifiants sont <b>volés</b> :</p>" + _ns(9, "Données volées", "…et le pirate les récupère"))
 + card("", '<div class="alerte">🔎 <b>Pour éviter le vol d\'identifiants</b>, je regarde toujours bien l\'<b>adresse (URL)</b> du site avant de taper mon mot de passe : ici c\'était <b>bmp.com</b> et pas le vrai site de la banque !</div>')
 + '<p class="src">D\'après la documentation du logiciel Netsim (fr.lagache.free.fr/netsim).</p>'
))

# =====================================================================
# SÉANCES 4 ET 5
# =====================================================================
P["seq1/c4_Consignes_Seances4_5.html"] = ("Consignes — Séances 4 et 5", page(
 "Séquence 1 · Séances 4 et 5 · Consignes", "📋 Ce que je dois faire pendant les séances 4 et 5",
 "Le plagiat, ce n'est pas l'original, c'est du pénal !",
 card("🎯 À la fin des séances, je sais…", "<ul><li>ce qu'est le <b>droit d'auteur</b> et une <b>œuvre protégée</b> ;</li><li>ce qu'est le <b>plagiat</b> et comment l'éviter ;</li><li>trouver des ressources sur Internet <b>en respectant la loi</b> ;</li><li>les risques du <b>téléchargement illégal</b>.</li></ul>")
 + card("✏️ Je suis les étapes dans l'ordre", '<ol class="steps">'
   '<li><b class="t">Je découvre les 2 situations</b>Je lis l\'histoire de l\'élève accusée de plagiat et je regarde la vidéo Hadopi. J\'écris ce que j\'en pense.<br>' + go("d11_Le_plagiat.html", "⚖️ Ouvrir la fiche") + '</li>'
   '<li><b class="t">J\'enquête avec mon équipe</b>« Avons-nous le droit de faire ce qui est présenté dans les 2 situations ? » Je m\'aide des 3 fiches Hadopi et de la vidéo sur le plagiat.<br>' + go("d12_Hadopi_Fiche1_Oeuvre_protegee.html", "Fiche 1", True) + ' ' + go("d13_Hadopi_Fiche6_Ressources_internet.html", "Fiche 6", True) + ' ' + go("d14_Hadopi_Fiche7_Telechargement_illegal.html", "Fiche 7", True) + '</li>'
   '<li><b class="t">Je complète le bilan</b>À la fin de la fiche « Le plagiat ».</li>'
   '<li><b class="t">J\'installe BDnF</b>Je mets le logiciel de bande dessinée sur ma clé USB.<br>' + go("10_Installer_BDnF.html", "💾 Installer BDnF") + '</li>'
   '<li><b class="t">Évaluation</b>Je réponds aux questions et je crée ma BD sur le cyberharcèlement.<br>' + go("d15_Evaluation_Cybersecurite.html", "📝 Les questions de l\'évaluation") + ' ' + go("11_BDnF_BD_cyberharcelement.html", "🎨 Fabrique ta BD", True) + '</li>'
   '</ol>')
))

P["seq1/d11_Le_plagiat.html"] = ("Le plagiat", page(
 "Séquence 1 · Séances 4 et 5 · Fiche d'activité", "⚖️ Le plagiat, ce n'est pas l'original, c'est du pénal", "Droits d'auteur, marques déposées et brevets", FICHE
 + card("1. Les situations", "<h3>Situation 1 — Étude de cas</h3><p>Dans un collège, une élève de 5e a été accusée de <b>plagiat</b> après avoir rendu un devoir d'histoire sur la Révolution française. Ce devoir comptait beaucoup pour sa note du trimestre.</p><p><b>La découverte :</b> le professeur, M. Legrand, a remarqué que certaines parties étaient écrites dans un style très différent du reste. Avec un logiciel anti-plagiat, il a découvert que de grandes parties étaient <b>copiées directement d'un article en ligne</b>, sans citer la source.</p>"
   "<h3>Situation 2 — Vidéo</h3><p>Je regarde la vidéo « Hadopi 02 » (dans les séances 4 et 5 du site).</p><p>J'écris ce que je pense de ces situations (5 min) :</p><textarea></textarea>")
 + card("2. Le problème à résoudre", '<div class="info"><b>« Avons-nous le droit de faire ce qui est présenté dans les 2 situations ? »</b></div>')
 + card("3. J'enquête avec mon équipe", "<p>À l'aide des ressources, mon équipe répond à la question et explique ses réponses. Puis on fait le bilan en classe entière.</p><p>"
   + go("d12_Hadopi_Fiche1_Oeuvre_protegee.html", "Fiche 1 : œuvre protégée", True) + " " + go("d13_Hadopi_Fiche6_Ressources_internet.html", "Fiche 6 : ressources Internet", True) + " " + go("d14_Hadopi_Fiche7_Telechargement_illegal.html", "Fiche 7 : téléchargement illégal", True) + " "
   + go("https://sha.univ-poitiers.fr/dpt-psycho/wp-content/uploads/sites/71/2020/01/GUIDE-ETUDIANT_EVITER-LE-PLAGIAT-revu.pdf", "Guide : éviter le plagiat", new=True) + "</p>")
 + card("⭐ 4. Bilan à compléter (10 min)", '<div class="bank"><span>d\'auteur</span><span>plagiat</span><span>exclusion</span><span>l\'image</span></div>'
   f"<p>Il est important de respecter des règles pour protéger le travail des autres et ses propres droits. Le droit {blank()} est une protection légale qui donne aux créateurs (écrivains, artistes, musiciens…) des droits sur leurs œuvres. Ne pas le respecter est un délit puni par la loi.</p>"
   f"<p>Par exemple, le {blank()} c'est s'approprier les idées et les créations des autres. C'est une forme de <b>vol intellectuel</b>. Cela peut entraîner des sanctions sévères, de la réprimande jusqu'à l'{blank()}.</p>"
   "<p>Pour éviter le plagiat, il faut <b>citer ses sources</b> et <b>reformuler</b> les idées avec ses propres mots.</p>"
   f"<p>Le droit à {blank()} protège l'utilisation de l'image d'une personne sans son accord. Les sanctions peuvent être des amendes et des dommages et intérêts.</p>"
   '<details class="corr"><summary>✅ Correction (après avoir essayé !)</summary><p>d\'auteur · plagiat · exclusion · l\'image</p></details>')
))

P["seq1/d12_Hadopi_Fiche1_Oeuvre_protegee.html"] = ("Fiche 1 — La notion d'œuvre protégée", page(
 "Séquence 1 · Séances 4 et 5 · Synthèse Hadopi", "📘 Fiche 1 — La notion d'œuvre protégée", "À l'école, les élèves comme les professeurs peuvent créer une œuvre protégée par le droit d'auteur.",
 card("Qu'est-ce qu'une œuvre de l'esprit ?", "<p>La loi ne donne pas de définition précise : elle donne une <b>liste d'œuvres</b> qui peuvent être protégées.</p><p>Une œuvre de l'esprit est une <b>création originale</b> : un effort d'invention d'une personne, qui donne une production intellectuelle.</p>")
 + card("Quand une création est-elle protégée ?", "<p>Il faut <b>2 conditions</b> :</p><ol><li><b>Être originale</b> : l'œuvre porte la « marque » de la personnalité de son auteur. Elle demande un travail personnel et des choix libres.</li><li><b>Avoir une forme qu'on peut voir, entendre ou toucher</b> : une simple idée n'est pas protégée. Il faut qu'elle soit réalisée : un texte, un enregistrement, un dessin, un film…</li></ol>")
 + card("Quelles créations sont protégées ?", "<p>Le code de la propriété intellectuelle protège <b>toutes les œuvres de l'esprit</b>, quel que soit leur genre, leur forme, leur qualité ou leur but. Exemples :</p><ul><li>écrits littéraires, artistiques et scientifiques ;</li><li>conférences, discours ;</li><li>chorégraphies (danse) ;</li><li>photographies ;</li><li>logiciels ;</li><li>œuvres graphiques (dessins, affiches)…</li></ul>")
 + '<p class="src">Source : Hadopi — Fiche 1 « La notion d\'œuvre protégée » (synthèse).</p>'
))

P["seq1/d13_Hadopi_Fiche6_Ressources_internet.html"] = ("Fiche 6 — Trouver des ressources sur Internet", page(
 "Séquence 1 · Séances 4 et 5 · Synthèse Hadopi", "📘 Fiche 6 — Trouver des ressources sur Internet en respectant le droit d'auteur", "Pour un exposé ou un devoir, on utilise souvent des textes, des musiques ou des vidéos trouvés sur Internet.",
 card("❌ Idée reçue n° 1 : « Si une œuvre est sur Internet, l'auteur est d'accord »", "<p><b>Faux !</b> Une œuvre peut être sur Internet et être quand même protégée par le droit d'auteur.</p><div class=\"retenir\">✅ <b>Réflexe :</b> une œuvre sur Internet n'est pas forcément libre d'utilisation.</div>")
 + card("❌ Idée reçue n° 2 : « Si le site apparaît dans le moteur de recherche, il est légal »", "<p><b>Faux !</b> Un moteur de recherche montre aussi bien des sites légaux que des sites illégaux.</p>")
 + card("❌ Idée reçue n° 3 : « Une offre payante est forcément légale »", "<p><b>Faux !</b> Que ce soit gratuit ou payant ne dit pas si c'est légal ou non.</p><div class=\"retenir\">✅ <b>Réflexes :</b> vérifier si le site est légal et lire ses <b>mentions légales</b> et sa politique de respect du droit d'auteur.</div>")
 + card("❌ Idée reçue n° 4 : « Si j'ai téléchargé une œuvre légalement, j'en fais ce que je veux »", "<p><b>Faux !</b> Avoir une œuvre ne donne pas de droits sur cette œuvre.</p><div class=\"retenir\">✅ <b>Réflexes :</b><ul><li>respecter les interdictions et les conditions d'utilisation du site ;</li><li><b>toujours citer ses sources</b> et respecter l'auteur.</li></ul></div>")
 + '<p class="src">Source : Hadopi — Fiche 6 (synthèse).</p>'
))

P["seq1/d14_Hadopi_Fiche7_Telechargement_illegal.html"] = ("Fiche 7 — Le téléchargement illégal", page(
 "Séquence 1 · Séances 4 et 5 · Synthèse Hadopi", "📘 Fiche 7 — Le téléchargement illégal et les risques", "Pour copier une œuvre protégée, il faut l'autorisation de ceux qui ont les droits sur cette œuvre.",
 card("C'est quoi le téléchargement illégal ?", "<p>C'est faire une copie (temporaire ou définitive) d'une œuvre protégée <b>sans l'autorisation</b> des ayants droit et <b>sans qu'ils soient payés</b>.</p>")
 + card("Les techniques pour copier des œuvres", "<ul><li>le partage en <b>pair à pair</b> ;</li><li>le <b>téléchargement direct</b> ;</li><li>la diffusion en flux (<b>streaming</b>).</li></ul><p>Ces techniques ne sont pas illégales en elles-mêmes : c'est leur utilisation <b>sans respecter le droit d'auteur</b> qui est illégale. Les sites illégaux présentent aussi des <b>risques pour les enfants</b>.</p>")
 + card("La réponse graduée", "<p>C'est un système de <b>prévention</b> : on rappelle au titulaire de l'abonnement Internet qu'il doit vérifier que sa connexion n'est pas utilisée pour télécharger illégalement. S'il ne tient pas compte des avertissements, il peut être <b>sanctionné</b>.</p>")
 + card("⚖️ Les risques", "<ul><li><b>Négligence caractérisée</b> (le titulaire de l'abonnement ne surveille pas sa connexion) : amende jusqu'à <b>1 500 €</b> (7 500 € pour une entreprise).</li><li><b>Délit de contrefaçon</b> : jusqu'à <b>3 ans de prison</b> et <b>300 000 € d'amende</b>.</li></ul><p>La personne qui utilise le logiciel pair à pair peut aussi être poursuivie.</p>")
 + card("🔐 Comment sécuriser sa connexion ?", "<h3>Sécuriser les appareils</h3><ul><li>désinstaller le logiciel pair à pair ;</li><li>régler les ordinateurs partagés avec un compte administrateur et des comptes utilisateurs ;</li><li>utiliser un contrôle parental.</li></ul><h3>Sécuriser sa connexion</h3><ul><li>régler sa box (horaires du wifi, réseau masqué) ;</li><li>mettre une clé wifi (WPA2) et la changer régulièrement ;</li><li>faire attention à qui on donne sa clé wifi.</li></ul>")
 + card("✅ L'offre légale", "<p>Plus de <b>420 sites et services légaux</b> sont référencés (musique, films, livres, jeux vidéo, photos…).</p><p><b>Comment reconnaître un site légal ?</b> Présence de mentions légales, respect du droit d'auteur… et méfiance s'il y a beaucoup de publicités.</p><p><b>Les avantages de l'offre légale :</b></p><ul><li>des contenus adaptés à chacun, avec des indications claires selon l'âge ;</li><li>pas de publicités choquantes ;</li><li>un paiement sécurisé ;</li><li>on respecte la loi et on aide les créateurs.</li></ul>")
 + '<p class="src">Source : Hadopi — Fiche 7 (synthèse).</p>'
))

P["seq1/d15_Evaluation_Cybersecurite.html"] = ("Évaluation — Cybersécurité", page(
 "Séquence 1 · Évaluation", "📝 Évaluation de la séquence « Cybersécurité »", "Je montre ce que j'ai appris pendant les séances précédentes.", FICHE
 + card("1 — Cybersécurité", "<ol><li>Quels éléments permettent de reconnaître un <b>mail frauduleux</b> ?</li><li>Quelles <b>actions</b> faut-il faire rapidement ?</li><li>Quelles sont les caractéristiques d'un <b>mot de passe fort</b> ?</li><li>Quels sont les <b>risques</b> si mon espace numérique est piraté ?</li></ol><textarea placeholder=\"Mes réponses...\" style=\"min-height:120px\"></textarea>")
 + card("2 — Phishing", "<ol><li>Cherche les <b>informations suspectes</b> et justifie tes réponses.</li><li>Quelles <b>conséquences</b> si on clique sur le lien ?</li><li>Pourquoi les <b>cookies</b> peuvent-ils poser problème ?</li></ol><textarea placeholder=\"Mes réponses...\" style=\"min-height:120px\"></textarea>")
 + card("3 — Confidentialité", "<p>Comment aider <b>Louis</b>, témoin du <b>cyberharcèlement</b> de <b>Charlie</b>, qui reçoit régulièrement des messages d'insultes sur un réseau social ?</p><p>Je réponds en créant une <b>petite bande dessinée d'une planche</b> avec la « Fabrique à BD » :</p><p>" + go("11_BDnF_BD_cyberharcelement.html", "🎨 Fabrique ta BD") + " " + go("https://bdnf.bnf.fr/fr", "bdnf.bnf.fr", True, True) + "</p>")
))
