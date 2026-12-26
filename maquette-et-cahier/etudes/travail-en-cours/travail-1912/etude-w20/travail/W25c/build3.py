import sys; sys.path.insert(0,'.')
from lib_c import *
n25 = rd(ec('images-module-26/N25.2-administration-societe-cabinet-vue-proprietaire.html'))
ref = rd(ec('images-module-1d/REF-14-menu-proprietaire-administration-du-cabinet.html'))
n11 = rd(ec('images-module-1b/N1.1-etablissements-indiquer-comme-principal.html'))

nav = allume(get_nav(ref), 'Établissements')
base = replace_nav(n25, nav)
base = ensure_css(base, MARQUES_CSS, '.marque--nouveau{')

m = get_main(n11)
m = sub1(m, r'<p class="entete-page__sous-titre">.*?</p>', '<p class="entete-page__sous-titre">Cabinet Exemple · SIREN <span class="nombre-fixe">009 900 119</span></p>', 'sous-titre')
def chiffres(x):
    h = x.group(0)
    h = once(h, '<span class="chiffre__valeur">4</span><span class="chiffre__detail">sur 5 établissements</span>', '<span class="chiffre__valeur">2</span><span class="chiffre__detail">sur 2 établissements</span>', 'ouverts')
    h = once(h, '<span class="chiffre__valeur">1</span><span class="chiffre__detail">temporairement</span>', '<span class="chiffre__valeur">0</span><span class="chiffre__detail">temporairement</span>', 'fermes')
    h = once(h, '<span class="chiffre__valeur">5</span><span class="chiffre__detail">dont 3 sans TVA</span>', '<span class="chiffre__valeur">1</span><span class="chiffre__detail">dont 0 sans TVA</span>', 'terr')
    h = once(h, '<span class="chiffre__valeur">4<small>sur 4</small></span>', '<span class="chiffre__valeur">2<small>sur 2</small></span>', 'sirene')
    return h
m = sub1(m, r'<section aria-label="Chiffres des établissements".*?</section>', chiffres, 'chiffres')
def filtres(x):
    h = x.group(0)
    h = once(h, 'Tout <span class="filtre__nombre">5</span>', 'Tout <span class="filtre__nombre">2</span>', 'tout')
    h = once(h, 'Ouverts <span class="filtre__nombre">4</span>', 'Ouverts <span class="filtre__nombre">2</span>', 'ouv')
    h = once(h, 'Fermés <span class="filtre__nombre">1</span>', 'Fermés <span class="filtre__nombre">0</span>', 'ferm')
    h = re.sub(r'Métropole <span class="filtre__nombre">1</span></button>.*?\n</div>', 'Métropole <span class="filtre__nombre">2</span></button>\n</div>', h, flags=re.S)
    return h
m = sub1(m, r'<div aria-label="Filtrer les établissements" class="filtres" role="group">.*?\n</div>', filtres, 'filtres')

arts = re.findall(r'<article aria-label=.*?</article>', m, flags=re.S)
assert len(arts) == 5
a1, a2 = arts[0], arts[1]
def carte(a, nom_old, code_old, code, nom, lieu_old, lieu_new, siret_old, siret_new, terr_old):
    a = once(a, 'aria-label="%s"' % nom_old, 'aria-label="%s"' % nom, 'aria')
    a = once(a, 'aria-label="Code %s" class="code-etab">%s</span>' % (code_old, code_old), 'aria-label="Code %s" class="code-etab">%s</span>' % (code, code), 'code')
    a = once(a, '<h2 class="carte-etab__nom">%s</h2>' % nom_old, '<h2 class="carte-etab__nom">%s</h2>' % nom, 'nom')
    a = once(a, lieu_old, lieu_new, 'lieu')
    a = once(a, siret_old, siret_new, 'siret')
    a = once(a, '<span class="nombre-fixe">47.27H</span><small>NAF 2025</small>', '<span class="nombre-fixe">69.20Z</span><small>NAF rév. 2</small>', 'naf')
    a = sub1(a, r'<div aria-label="Activités" class="activites">.*?</div>\n', '', 'activites')
    a = sub1(a, r'<span><svg[^>]*>.*?</svg>\d+ comptes?</span>', lambda x: x.group(0).split('</svg>')[0] + '</svg>1 compte</span>', 'comptes')
    a = a.replace('aria-label="Autres gestes : %s"' % nom_old, 'aria-label="Autres gestes : %s"' % nom)
    a = a.replace('<details class="menu-gestes" open="">', '<details class="menu-gestes">')
    a = a.replace('Métropole</span>', 'Métropole</span>')
    return a
A1 = carte(a1, 'Lyon · Les Halles', 'LYO', 'CAB', 'Cabinet Exemple · Lyon 2e', 'Lyon 3e · <span class="nombre-fixe">69383</span>', 'Lyon 2e · <span class="nombre-fixe">69382</span>', '007 788 995 00012', '009 900 119 00018', 'Métropole')
A2 = carte(a2, 'Fort-de-France · Martinique', 'FDF', 'LY7', 'Cabinet Exemple · Lyon 7e', 'Fort-de-France · <span class="nombre-fixe">97209</span>', 'Lyon 7e · <span class="nombre-fixe">69387</span>', '007 788 995 00020', '009 900 119 26328', 'Martinique')
# territoire de la 2e carte : Martinique -> Métropole (même pastille que la première)
A2 = sub1(A2, r'(<span class="pastille pastille--info pastille--petite">)(<svg.*?</svg>)Martinique</span>', lambda x: x.group(1) + x.group(2) + 'Métropole</span>', 'terr')
grille = '<section aria-label="Liste des établissements" class="grille-cartes">\n' + A1 + A2 + '\n</section>'
m = sub1(m, r'<section aria-label="Liste des établissements" class="grille-cartes">.*?</section>', grille, 'grille')
assert 'magasin' not in m.lower() and 'Maison Ferrand' not in m and 'Martinique' not in m and 'Halles' not in m
fond = replace_main(base, m)
fond = strip_marques(fond)
fond = set_title(fond, 'Établissements · administration de la société du cabinet')
fond = bande(fond, [
 nouvel('Établissements de Cabinet Exemple', 'la liste des établissements de la société du cabinet dans son administration, vue par Claire D., propriétaire ; « Gérer dans l’administration » de l’identité du cabinet y mène : Lyon 2e, établissement principal, et Lyon 7e, chacun avec son SIRET, son territoire, son code d’activité et son contrôle au répertoire Sirene (societe-et-etablissements.md l. 96 ; cabinets.md l. 24).'),
 ajout('le cabinet est une société comme une autre : il naît avec au moins un établissement, où il facture ses honoraires avec le même moteur que toute vente de PILIQI, et coche les activités qu’il y veut, aucune en général : les cartes n’en montrent aucune (cabinets.md l. 24).'),
 ajout('l’écran dit « établissement principal », jamais « siège » : l’indication est unique par société et se change après une confirmation, sans toucher au siège lu au répertoire Sirene ; l’identité du cabinet nomme Lyon 2e « siège », que la règle écarte ici (societe-et-etablissements.md l. 96).'),
 ajout('en-tête de Claire D. et menu de la page de référence REF-14, « Établissements » allumé ; chaque geste d’une carte mène à l’écran déjà dessiné de la société (ecrans.md l. 100).'),
])
wr(ec('images-module-13/R13.5-etablissements-societe-du-cabinet.html'), fond)
print('ok')
