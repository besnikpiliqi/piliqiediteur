import sys; sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20j')
from lib import *
DEP = 'images-module-22/F21b.3-livre-de-police-phrase-du-cabinet.html'
CLIP = svg('<path d="m18.375 12.739-7.693 7.693a4.5 4.5 0 0 1-6.364-6.364l10.94-10.94A3 3 0 1 1 19.5 7.372L8.552 18.32m.009-.01-.01.01m5.699-9.941-7.81 7.81a1.5 1.5 0 0 0 2.112 2.13"></path>', 16)
CLIP13 = svg('<path d="m18.375 12.739-7.693 7.693a4.5 4.5 0 0 1-6.364-6.364l10.94-10.94A3 3 0 1 1 19.5 7.372L8.552 18.32m.009-.01-.01.01m5.699-9.941-7.81 7.81a1.5 1.5 0 0 0 2.112 2.13"></path>', 28)
PRINT = svg('<path d="M6.72 13.829c-.24.03-.48.062-.72.096m.72-.096a42.415 42.415 0 0 1 10.56 0m-10.56 0L6.34 18m10.94-4.171c.24.03.48.062.72.096m-.72-.096L17.66 18m0 0 .229 2.523a1.125 1.125 0 0 1-1.12 1.227H7.231c-.662 0-1.18-.568-1.12-1.227L6.34 18m11.318 0h1.091A2.25 2.25 0 0 0 21 15.75V9.456c0-1.081-.768-2.015-1.837-2.175a48.055 48.055 0 0 0-1.913-.247M6.34 18H5.25A2.25 2.25 0 0 1 3 15.75V9.456c0-1.081.768-2.015 1.837-2.175a48.041 48.041 0 0 1 1.913-.247m10.5 0a48.536 48.536 0 0 0-10.5 0m10.5 0V3.375c0-.621-.504-1.125-1.125-1.125h-8.25c-.621 0-1.125.504-1.125 1.125v3.659M18 10.5h.008v.008H18V10.5Zm-3 0h.008v.008H15V10.5Z"></path>', 16)
def base():
    s = lire(DEP).replace(' inert=""', '')
    return nettoie(s)
def modal(titre_, corps, pied, cls=''):
    return ('<div id="modal"><div class="ov" data-a="mclose-bg"><div class="mod %s" role="dialog" aria-modal="true" aria-label="%s"><div class="mh"><h2>%s</h2><button class="ib" data-a="mclose" aria-label="Fermer">%s</button></div><div class="mb">%s</div><div class="mf">%s</div></div></div></div>'
            % (cls, titre_, titre_, SVG_X, corps, pied)).replace('class="mod "', 'class="mod"')
def pose(s, m):
    i = s.rfind('</body>'); return s[:i] + m + s[i:]
# ---- E340 : aperçu du récépissé
NOM = 'N21b.3-apercu-recepisse-declaration-prealable-pdf-ou-ph'
recep = ('<article class="lp-bonp lp-recep" aria-label="Récépissé de la déclaration préalable"><header><div><b>Déclaration préalable</b><span>Revendeur d’objets mobiliers · art. 321-7 et R. 321-1 du code pénal</span></div><div class="lp-bonp-soc"><b>SAS Lebrun Mobile</b><span>SIREN 004 459 954 · 48 cours Gambetta, Lyon 3e</span></div></header>'
 '<dl style="margin-top:12px"><div><dt>N° du récépissé</dt><dd>69-2027-00418</dd></div><div><dt>Délivré le</dt><dd>04/01/2027</dd></div><div><dt>Par</dt><dd>Préfecture du Rhône</dd></div><div><dt>Vaut pour</dt><dd>Lyon 3e · Guillotière</dd></div><div><dt>Fichier joint</dt><dd>recepisse-declaration-69-2027-00418.pdf<span class="blk muted" style="font-weight:400">joint le 08/01/2027 par N. Lebrun</span></dd></div></dl>'
 '<div class="lp-recep-doc">' + CLIP13 + '<span><b>recepisse-declaration-69-2027-00418.pdf</b><small>Le PDF s’ouvre en grand et s’imprime depuis « Ouvrir le fichier ».</small></span></div>'
 '<small>Une seule déclaration pour toute la société, à la préfecture de son établissement principal. À présenter avec le livre de police lors d’un contrôle.</small></article>')
corps = ('<div class="stack"><p class="lp-bonf">' + CLIP + '<span><b>recepisse-declaration-69-2027-00418.pdf</b><small class="blk muted">Joint le 08/01/2027 par N. Lebrun</small></span><button type="button" class="b q s" data-a="pdf">Ouvrir le fichier</button></p>' + recep + '</div>')
pied = '<button type="button" class="b q" data-a="mclose">Fermer</button><button type="button" class="b p" data-a="lpdeclimp">' + PRINT + 'Imprimer</button>'
s = bande(base(), [
 NOUV + 'Aperçu du récépissé de la déclaration préalable de SAS Lebrun Mobile, ouvert par « Voir le récépissé » : le fichier joint (PDF ou photo) se revoit et s’imprime, avec le numéro, la date et la préfecture saisis (livre-de-police-et-occasion.md l. 16).',
 '<b>Ajout</b> · « Ouvrir le fichier » et « Imprimer » ; le récépissé est à présenter avec le livre lors d’un contrôle (livre-de-police-et-occasion.md l. 16 ; l. 23).',
 '<b>Ajout</b> · « Fermer » seul : le remplacement du fichier passe par « Changer », qui garde l’ancien récépissé dans l’historique avec la date et l’auteur (livre-de-police-et-occasion.md l. 16).',
])
s = css(s, '.lp-bonf{background:#F3F4F6;box-shadow:inset 0 0 0 1px #D1D5DB;color:#111827}.lp-bonf b{color:#111827}.lp-bonf .muted{color:#4B5563}.lp-bonf svg{color:#4B5563}.lp-recep .muted{color:#4B5563}')
s = pose(s, modal('Récépissé de la déclaration préalable', corps, pied, 'wide'))
s = titre(s, 'Récépissé de la déclaration préalable'); s = marques_css(s)
ecrire('images-module-22', NOM, s)
liens('E340', [
 {"page": NOM, "libelle": "Fermer", "cible": "depart"},
 {"page": NOM, "libelle": "Ouvrir le fichier", "cible": "affichage"},
 {"page": NOM, "libelle": "Imprimer", "cible": "affichage"},
])
# ---- E341 : clôture du livre
NOM2 = 'N21b.3-cloture-livre-police-etablissement-confirmation'
corps2 = ('<form data-f="lpclore" id="f-lpclore" class="stack"><p>Le livre de <b>Lyon 3e · Guillotière</b> ne recevra plus de rachat. Il reste consultable : chaque ligne est conservée dix ans après son inscription, jusqu’au 30/11/2037 pour la dernière.</p><p class="muted small">À faire quand l’établissement ferme ou cesse les rachats. Rien n’est effacé.</p></form>')
pied2 = '<button type="button" class="b q" data-a="mclose">Annuler</button><button class="b p" type="submit" form="f-lpclore">Clore le livre</button>'
s = bande(base(), [
 NOUV + 'Confirmation de la clôture du livre de police de Lyon 3e · Guillotière, par le propriétaire : le livre ne reçoit plus de rachat, reste consultable, et ses lignes se gardent dix ans (livre-de-police-et-occasion.md l. 17 ; l. 19 ; l. 23).',
 '<b>Ajout</b> · la clôture s’inscrit au journal d’audit ; un livre clos ne reçoit plus de rachat et se lit et se présente encore (livre-de-police-et-occasion.md l. 17 ; l. 19 ; l. 23).',
])
s = pose(s, modal('Clore le livre de police', corps2, pied2))
s = titre(s, 'Clore le livre de police'); s = marques_css(s)
ecrire('images-module-22', NOM2, s)
# page d'après : livre clos
a = bande(base(), [
 NOUV + 'Livre de police de Lyon 3e · Guillotière après « Clore le livre » : « Clos le 03/12/2027 », sans « Nouveau rachat » ni « Clore », toujours consultable et présentable (livre-de-police-et-occasion.md l. 17 ; l. 19 ; l. 23).',
 '<b>Ajout</b> · un livre clos se lit et se présente encore, sans rien inscrire : ni « Compléter » ni choix des vendeurs qui inscrivent un rachat (livre-de-police-et-occasion.md l. 23).',
 '<b>Ajout</b> · la ligne « Clos » donne la date et la fin de conservation : dix ans après la dernière inscription, soit le 30/11/2037 (livre-de-police-et-occasion.md l. 17 ; conservation-et-effacements.md l. 35).',
])
a = rep(a, '<small>24\xa0lignes</small>', '<small>Clos le 03/12/2027</small>')
m = re.search(r'<button class="b p"[^>]*data-a="lpnew"[^>]*>.*?</button>', a, re.S); assert m
a = a[:m.start()] + a[m.end():]
m = re.search(r'<button class="b q"[^>]*data-a="lpclore"[^>]*>Clore</button>', a); assert m
a = a[:m.start()] + a[m.end():]
a = rep(a, '</dl>\n<details class="lp-comment">', '<div><dt>Clos</dt><dd>le 03/12/2027 : ses lignes sont conservées dix ans après leur inscription, jusqu’au 30/11/2037</dd></div></dl>\n<details class="lp-comment">')
m = re.search(r'<button class="b p s"[^>]*data-a="lpid"[^>]*>Compléter</button>', a); assert m
a = a[:m.start()] + '<span class="chip bad s">Pièce manquante</span>' + a[m.end():]
a = rep(a, ' Ajoutez-la en mention datée : la ligne d’origine reste visible.', '')
m = re.search(r'<div class="lpv" data-vendeurs-autorises="">.*?</div>', a, re.S); assert m
a = a[:m.start()] + a[m.end():]
a = titre(a, 'Livre de police clos'); a = marques_css(a)
ecrire('images-module-22', NOM2 + '-apres', a)
liens('E341', [
 {"page": NOM2, "libelle": "Annuler", "cible": "depart"},
 {"page": NOM2, "libelle": "Fermer", "cible": "depart"},
 {"page": NOM2, "libelle": "Clore le livre", "cible": "22:" + NOM2 + "-apres"},
])
