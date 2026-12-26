import sys; sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20j')
from lib import *
DEP = 'images-module-24/N24.14-changer-votre-formule-prendre-la-complete.html'
NOM = 'N24.14-mon-cabinet-sarl-boulangerie-quais-avec-lien-ne'
M13 = lire('images-module-13/E13.1-liaison-et-partage-cabinet-lie.html')
M15 = lire('images-module-1d/images-module-15-E15.1-088-vue-d-ensemble.html')
s = retire_voile(lire(DEP))
s = s.replace(' inert=""', '')
s = nettoie(s)
s = bande(s, [
 NOUV + '« Liaison et partage » de SARL Boulangerie des Quais, le jour où le lien naît de l’invitation de Cabinet Exemple : la société a pris la Complète, le menu montre « Cabinet comptable » et le groupe « Mon cabinet », et aucun partage n’est encore ouvert (cabinets.md l. 52 ; abonnements-formules.md l. 30).',
 '<b>Ajout</b> · les cinq partages sont à « Non partagé » : le lien né de l’invitation n’ouvre aucun partage, et le propriétaire les règle ensuite ici, chacun demandant le code de la double authentification (cabinets.md l. 52).',
 '<b>Ajout</b> · le lien ouvre les établissements de l’invitation, en sélection, avec toutes les autorisations par défaut sauf le téléchargement des documents par période, que le propriétaire règle dans « Cabinet comptable » (cabinets.md l. 52).',
 '<b>Retiré</b> · l’entrée « À faire » du tableau de bord (« Cabinet Exemple attend votre lien ») : l’invitation est devenue le lien, il n’y a plus rien à lire (cabinets.md l. 52 ; tableau-de-bord.md l. 59).',
])
# menu de la Complète (groupe « Mon cabinet »), pris sur la page de référence de ce menu
nav15 = re.search(r'<nav aria-label="Menu principal".*?</nav>', M15, re.S).group(0)
nav15 = nav15.replace('<button class="ni on" data-a="go" type="button"><svg', '<button class="ni" data-a="go" type="button"><svg')
nav15 = rep(nav15, '<span class="tav">AT</span><span style="min-width:0"><b>ATELIER MOREL</b><small>SIREN 001 122 332</small></span>',
            '<span class="tav">BQ</span><span style="min-width:0"><b>BOULANGERIE DES QUAIS</b><small>SIREN 004 981 270</small></span>')
nav15 = re.sub(r'<button class="ni" data-a="go" type="button">(<svg(?:(?!</button>).)*?</svg>)<span class="nl">Liaison et partage</span>',
               r'<button class="ni on" data-a="go" type="button">\1<span class="nl">Liaison et partage</span>', nav15, flags=re.S)
assert nav15.count('class="ni on"') == 1
# pas de « Paie » : aucune lettre de mission ne la prévoit pour ce dossier
nav15, n = re.subn(r'<button class="ni" data-a="go" type="button"><svg(?:(?!</button>).)*?</svg><span class="nl">Paie</span></button>', '', nav15, flags=re.S)
assert n == 1
nav15 = nav15.replace('<span class="nl">Règles fiscales 2027.4<small class="ni__petit">Veille et mises à jour</small></span>', '<span class="nl">Règles fiscales 2027.4<small class="ni__petit">Veille et mises à jour</small></span>')
a = re.search(r'<nav aria-label="Menu principal".*?</nav>', s, re.S)
s = s[:a.start()] + nav15 + s[a.end():]
# contenu : Liaison et partage du cabinet lié, sans aucun partage
mm = re.search(r'<main.*?</main>', M13, re.S).group(0)
mm = nettoie(mm)
mm = rep(mm, 'Espace relié au Cabinet Exemple depuis le 11/01/2027', 'Espace relié au Cabinet Exemple depuis le 03/12/2027')
mm = rep(mm, 'Dossier n° 0427 · expert-comptable : Claire D. · chef de mission : Paul R.', 'Dossier n° 0719 · expert-comptable : Claire D.')
assert mm.count(' checked=""') == 5
mm = mm.replace(' checked=""', '')
assert mm.count('<span class="chip ok s">Partagé</span>') == 5
mm = mm.replace('<span class="chip ok s">Partagé</span>', '<span class="chip s">Non partagé</span>')
mm = rep(mm, 'Espace relié le 11/01/2027. Aucun changement depuis.', 'Espace relié le 03/12/2027, à la prise de la Complète. Aucun partage ouvert.')
mm = rep(mm, 'data-ancien="1" ', '', 0) if 'data-ancien="1" ' in mm else mm
assert 'ajout' not in mm.replace('ajout-', ''), re.findall(r'class="[^"]*ajout[^"]*"', mm)
a = s.find('<main'); b = s.find('</main>') + len('</main>')
s = s[:a] + mm + s[b:]
# cloche sans pastille : plus rien à lire
s, n = re.subn(r'<span class="badge">1</span>', '', s, count=1)
assert n == 1
s = importer_css(s, M13, [r'\.eyebrow', r'\.ph(?![\w-])', r'\.pht', r'\.sub(?![\w-])', r'\.co(?![\w-])', r'\.cot', r'\.grid', r'\.g2w', r'\.card(?![\w-])', r'\.ch(?![\w-])', r'\.shl', r'\.tog', r'\.sw(?![\w-])', r'\.sr(?![\w-])', r'\.chip', r'\.ticks', r'\.muted', r'\.small', r'\.cab13', r'\.col(?![\w-])', r'\.ni__petit', r'\.ng(?![\w-])', r'\.nsep', r'\.ni--version'])
s = importer_css(s, M15, [r'\.ng(?![\w-])', r'\.nsep', r'\.ni--version', r'\.ni__petit'])
s = flash(s, 'Votre lien avec Cabinet Exemple est créé', 'Vous avez pris la Complète : l’invitation de Cabinet Exemple est devenue votre lien.')
s = titre(s, 'Liaison et partage · lien né de l’invitation')
s = marques_css(s)
ecrire('images-module-24', NOM, s)
liens('E352', [])
