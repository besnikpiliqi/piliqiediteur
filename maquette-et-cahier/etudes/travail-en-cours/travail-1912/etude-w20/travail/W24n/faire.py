# Lot W24n : fond des pages de bandeaux, de menu du compte et de cloche = disposition de l'accueil refait en W24k.
import re, sys, os, json, shutil, subprocess
W = '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/'
EC = '/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
AV = W + 'travail/W24n/avant/'
sys.path.insert(0, W + 'travail/W24k')
import refaire as R            # outils de W24k (tableau à colonnes, CSS, bande)
from donnees import section_dossiers, lignes
from marques import sans_marques as sans_marques_k

# (n°, chemin sous EC, sorte, source de la copie, élément à ne pas changer (balise, classes))
PAGES = [
 (1, 'images-module-26/N26.2-maintenance-bandeau-cabinet.html', 'fond', None, ('div', 'fi-banner p26-bd')),
 (2, 'images-module-1d/images-module-26-N26.2-maintenance-bandeau-cabinet.html', 'copie', 1, None),
 (3, 'images-module-26/N26.3-trop-de-demandes-cabinet.html', 'fond', None, ('div', 'p26-bd')),
 (4, 'images-module-1d/images-module-26-N26.3-trop-de-demandes-cabinet.html', 'copie', 3, None),
 (5, 'images-module-26/N26.4-connexion-cabinet-perdue.html', 'fond', None, ('div', 'fi-banner p26-bd')),
 (6, 'images-module-1d/images-module-26-N26.4-connexion-cabinet-perdue.html', 'copie', 5, None),
 (7, 'images-module-26/R26.1-menu-du-compte-du-cabinet-informations-legales.html', 'fond', None, ('div', 'pop wide')),
 (8, 'images-module-1d/images-module-26-R26.1-menu-du-compte-du-cabinet-informations-legales.html', 'copie', 7, None),
 (9, 'images-module-26/R26.1-menu-du-compte-du-cabinet-ouvert.html', 'fond', None, ('div', 'pop wide')),
 (10, 'images-module-1d/images-module-26-R26.1-menu-du-compte-du-cabinet-ouvert.html', 'copie', 9, None),
 (11, 'images-module-26/R26.2-carte-de-notification-cabinet-ouverture-de-session.html', 'fond', None, ('div', 'p26-pile')),
 (12, 'images-module-1d/images-module-26-R26.2-carte-de-notification-cabinet-ouverture-de-session.html', 'copie', 11, None),
 (13, 'images-module-26/R26.2-carte-de-notification-cabinet-trois-cartes.html', 'fond', None, ('div', 'p26-pile')),
 (14, 'images-module-1d/images-module-26-R26.2-carte-de-notification-cabinet-trois-cartes.html', 'copie', 13, None),
]
VARIANTES = ['clair-1280', 'sombre-1280', 'clair-390', 'sombre-390']
def images(chemin): return [f'{chemin[:-5]}-{v}.webp' for v in VARIANTES]

# gestes qui écrivent, refusés quand la connexion est perdue (ecrans.md l. 30) : page N26.4 seulement
ECRITURES = ['Nouveau dossier', 'Je m’oppose', 'Fermer l’accès', 'Ajouter un moyen de paiement', 'Composer l’équipe', 'Accepter', 'Refuser', 'Noter la date']

POP_AJOUT = '<span class="ajout" style="display:block;margin:20px 0 8px">'
def sans_marques(s):
    """Marques de W24k, plus : lignes « p24-ligne-aj » (contour pointillé) et enveloppes « ajout » du menu du compte."""
    s = sans_marques_k(s)
    a = s.index('<aside'); b = s.index('</aside>', a)
    def f(t):
        t = t.replace('<li class="p24-ligne-aj">', '<li>')
        t = t.replace(POP_AJOUT, '<span style="display:block">')
        return t
    return f(s[:a]) + s[a:b] + f(s[b:])

LI_FOND = '<li><b>Corrigé le 21/12/2026</b> · le fond suit la disposition de l’écran du modèle, comme la page R13.1-accueil-proprietaire refaite en W24k ; la fenêtre, le menu ou le bandeau ouvert dessus ne change pas (nouveau-piliqi.md l. 19).</li>'
REM = [
 (re.compile(r'(\(SAS [^)]*\) |\(SARL [^)]*\) )?dans la liste des dossiers : « (\d{3} \d{3} \d{3}) · (\d) établissements? ouverts? » (→|devient) « \2 · (\d) établissements? ouverts? »'),
  r'\1dans la liste des dossiers (SIREN \2), colonne « Établissements » : « \3 » \4 « \5 »'),
]
REM_N264 = [
 ('les boutons qui écrivent sont désactivés (ecrans.md l. 30)',
  'les boutons qui écrivent sont désactivés (ecrans.md l. 30) ; sur l’accueil, ils se montrent refusés, avec un cadenas : ' + ', '.join('« %s »' % t for t in ECRITURES)),
]
PAT_ECR = re.compile(r'<a class="bouton bouton--(?:principal|secondaire)" href="#">(?:<svg\b.*?</svg>)?(' + '|'.join(re.escape(t) for t in ECRITURES) + r')</a>', re.S)

def refuser_ecritures(s):
    i = s.index('<main')
    j = s.index('</main>', i)
    n = [0]
    def rep(m):
        n[0] += 1
        return f'<span class="geste-refuse13" aria-disabled="true">{R.ic(R.P_LOCK, 15)}{m.group(1)}</span>'
    corps = PAT_ECR.sub(rep, s[i:j])
    assert n[0] >= 8, n[0]
    return s[:i] + corps + s[j:]

def construire(n, chemin, maxh=None):
    s = open(AV + chemin, encoding='utf-8').read()
    a, b = section_dossiers(s)
    sec = s[a:b]
    rows = lignes(sec)
    assert len(rows) == 9
    tete = sec[:sec.index('<div class="tab13"')]
    s = s[:a] + tete + R.table_complete(rows) + '</section>' + s[b:]
    s = sans_marques(s)
    if 'N26.4-' in chemin:
        s = refuser_ecritures(s)
    css = R.CSS.replace('<style id="w24k">', '<style id="w24n">')
    if maxh: css = css.replace('</style>', '@media (max-width:640px){main.main{max-height:%dpx}}</style>' % maxh)
    assert '<style id="w24n">' not in s
    s = s.replace('</head>', css + '</head>', 1)
    rem = REM + (REM_N264 if 'N26.4-' in chemin else [])
    s = R.maj_bande(s, LI_FOND, rem)
    return s

if __name__ == '__main__':
    fonds = [(n, ch) for n, ch, so, src, el in PAGES if so == 'fond']
    for n, ch in fonds:
        out = construire(n, ch)
        open(EC + ch, 'w', encoding='utf-8').write(out)
        print('écrit', n, ch, len(out))
    r = json.loads(subprocess.check_output(['node', W + 'travail/W24k/top390.js'] + [ch for n, ch in fonds], env=dict(os.environ, NODE_PATH=subprocess.check_output(['npm', 'root', '-g']).decode().strip())))
    for n, ch in fonds:
        print(ch.split('/')[-1], r[ch])
        if r[ch]['doc'] > 8190:
            maxh = 8190 - r[ch]['top'] - 4
            open(EC + ch, 'w', encoding='utf-8').write(construire(n, ch, maxh))
            print('hauteur limitée', n, '->', maxh)
    for n, ch, so, src, el in PAGES:
        if so == 'copie':
            source = dict((a, b) for a, b, c, d, e in PAGES)[src]
            shutil.copyfile(EC + source, EC + ch)
            print('copie', n, '<-', source)
