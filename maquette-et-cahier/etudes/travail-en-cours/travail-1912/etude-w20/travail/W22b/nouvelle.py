import sys, re
sys.path.insert(0, "/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W22b")
from h import *

SRC = 'images-module-17/N17.1-cloture-etape-5-comptes-arretes'
REV = 'images-module-17/N17.1-cloture-etape-4-revision-visee'
R18 = 'images-module-18/R18.1-onglets-lettre-de-mission-sans-paie'
NOUV = 'images-module-17/N17.1-cloture-etape-5-revision-sans-objet'

s = lire(SRC)
rev = lire(REV)
r18 = lire(R18)

# 1. titre
s = titre(s, 'Clôture · révision sans objet · PILIQI')

# 2. menu : le dossier 0633 s'allume, le 0427 s'éteint
s = rep(s, '<button class="ni on"><span class="dsq c-a" aria-hidden="true"></span><span class="nl"><span class="nd">0427</span> Atelier Morel</span>',
        '<button class="ni"><span class="dsq c-a" aria-hidden="true"></span><span class="nl"><span class="nd">0427</span> Atelier Morel</span>')
s = rep(s, '<button class="ni"><span class="dsq c-d" aria-hidden="true"></span><span class="nl"><span class="nd">0633</span> Lebrun Mobile</span>',
        '<button class="ni on"><span class="dsq c-d" aria-hidden="true"></span><span class="nl"><span class="nd">0633</span> Lebrun Mobile</span>')

# 3. en-tête du dossier 0633 (fil d'Ariane, fiche, pastille de lien, onglets, bandeau de tenue), pris de R18.1
a = s.index('<main class="main" id="main">')
b = s.index('<p class="roles-ici13">')
a2 = r18.index('<main class="main" id="main">')
b2 = r18.index('<p class="roles-ici13">')
seg = r18[a2:b2]
deux = '<div class="bandeau bandeau--gris">'
i1 = seg.index(deux)
i2 = seg.index(deux, i1 + 10)
seg = seg[:i2]
seg = rep(seg, '<button class="filtre filtre--actif">Paie et DSN</button>', '<button class="filtre">Paie et DSN</button>')
seg = rep(seg, '<button class="filtre">Contrôles</button>', '<button class="filtre filtre--actif">Contrôles</button>')
s = s[:a] + seg + s[b:]

# 4. ligne du dossier
s = rep(s, 'Dossier 0427 Atelier Morel · exercice du 01/01/2027 au 31/12/2027 · six étapes, dans l’ordre.',
        'Dossier 0633 Lebrun Mobile · exercice du 01/01/2027 au 31/12/2027 · six étapes, dans l’ordre.')

# 5. pas à pas : 1 à 4 faites, 5 sans objet, 6 à faire
oa = s.index('<ol class="circuit17"')
ob = s.index('</ol>', oa) + 5
ol = s[oa:ob]
tete = ol[:ol.index('>') + 1]
LAB = ['Contrôles bloquants', 'Rapprochements et lettrages', 'Inventaire et extournes', 'Comptes arrêtés', 'Révision visée', 'Clôture définitive']
items = re.findall(r'<li class="([^"]*)"><span class="n17">(\d)</span><b>([^<]*)</b>', ol)
assert [i[2] for i in items] == LAB
etats = [('fait', 'Fait')] * 4 + [('', 'Sans objet'), ('', '')]
nol = tete
for n, (cl, petit) in enumerate(etats, 1):
    nol += '<li class="%s"><span class="n17">%d</span><b>%s</b>%s</li>' % (cl, n, LAB[n - 1], ('<small>%s</small>' % petit) if petit else '')
nol += '</ol>'
s = s[:oa] + nol + s[ob:]

# 6. bloc « 5 · Révision visée » à la place du bloc « 4 · Comptes arrêtés »
ca = s.index('</section>', s.index('</ol>')) + len('</section>')
cb = s.index('<div class="barre17">')
bloc_vieux = s[ca:cb]
assert '4 · Comptes arrêtés' in bloc_vieux
svg = re.search(r'<h2 class="carte__titre">(<svg.*?</svg>)4 · Comptes arrêtés</h2>', bloc_vieux, re.S).group(1)
bloc = ('<section class="carte"><div class="carte__tete"><h2 class="carte__titre">' + svg + '5 · Révision visée</h2></div>'
        '<p>Sans objet : la lettre de mission signée de ce dossier ne prévoit pas la présentation des comptes ; la clôture n’attend pas la révision.</p>'
        '<div class="ligne17"><span>Révision de l’exercice 2027</span><span class="ligne17__droite">'
        '<span class="pastille pastille--neutre"><span class="pastille__point"></span>Sans objet</span>'
        '<a class="bouton bouton--secondaire" href="#">Ouvrir la révision</a></span></div></section>')
s = s[:ca] + bloc + s[cb:]

# 7. barre : Étape précédente et Étape suivante, comme à l'étape de la révision
ba = rev.index('<div class="barre17">')
bb = rev.index('</div>', ba) + 6
barre_rev = rev[ba:bb]
assert barre_rev.count('<a ') == 2 and 'Étape précédente' in barre_rev and 'Étape suivante' in barre_rev
sa = s.index('<div class="barre17">')
sb = s.index('</div>', sa) + 6
s = s[:sa] + barre_rev + s[sb:]

# 8. plus de marques de travail
s = sans_marques(s)

# 9. bande
M54 = 'methodes-du-cabinet.md l. 54'
P36 = 'production-comptable-du-cabinet.md l. 36'
bande = (
    '<li><b class="marque marque--nouveau">Nouvel écran</b> · Clôture · révision sans objet : l’étape 5 « Révision visée » d’un dossier dont la lettre de mission signée ne prévoit pas la présentation des comptes, vue par Claire D., signataire : « Sans objet », la clôture n’attend pas la révision (%s ; %s).</li>' % (M54, P36)
    + '<li><b>Ajout</b> · le pas à pas : étapes 1 à 4 « Fait », étape 5 « Sans objet », étape 6 à faire (%s).</li>' % M54
    + '<li><b>Ajout</b> · « Ouvrir la révision » : la révision reste possible, elle ne bloque rien ; « Étape suivante » mène à la clôture définitive (%s ; %s).</li>' % (M54, P36)
    + '<li><b>Données fixes</b> · dossier 0633 SAS Lebrun Mobile : sa lettre de mission signée prévoit la tenue de la comptabilité et les déclarations, sans présentation des comptes ni paie (donnees-fixes-des-images.md, « W22b · mission sans présentation »).</li>'
)
s = vide_liste(s, bande)

ecrire(NOUV, s)
print('ok', len(s))
