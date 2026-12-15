"""Passe P du plan V : palette des pastilles, boutons et liens au contraste AA (ecrans.md l. 64), dans le style de chaque page,
et une page à part dans images-module-1d pour chaque écran de la maquette unique qui n'en a pas (QM101, option a).

Usage :
  python3 -I palette_v.py compter                   # compte ce qui reste à faire, n'écrit rien dans la maquette
  python3 -I palette_v.py appliquer [--essai]       # fait la passe dans EC (--essai : calcule tout, n'écrit rien)
  python3 -I palette_v.py essai <dossier> <page>…   # essai sur une copie : pages d'avant dans <dossier>/avant/, pages d'après
                                                    # dans <dossier>/apres/, mêmes chemins que dans EC ; EC n'est pas touché

Pages de la passe (liste figée dans scripts/passe-p-liste.json, écrite au premier lancement depuis etude-v/controles/
pages-suivies.json, état de l'étude, puis relue telle quelle : la porte et compter la lisent même après la passe) :
 - « en_place » (2 553, aussi dans scripts/passe-p-pages.json) : pages suivies hors écrans de la maquette unique (pages de Claude,
   pages à part existantes, écrans du cabinet ; galeries exclues) et copies identiques de ces pages ; changées à leur place ;
 - « a_part » (219) : écrans de la maquette unique sans page à part, gardés tels quels (ecrans.md l. 17), où la passe change
   quelque chose à l'écran ; pour chacun, une page à part créée, images-module-1d/<dossier>-<nom>.html, comme celles du plan U : contenu de l'écran d'origine, même titre et même
   description, palette changée ; bande : d'abord la ligne « Correction proposée » (ce que la palette change à cet écran,
   contrastes d'aujourd'hui et proposés), puis les lignes de la bande d'origine telles quelles, puis la ligne LIGNE ; un écran
   d'origine sans bande reçoit, comme les pages à part de U, le style « bande-c2 » avant </head> et la bande juste après <body…>
   (et, quand une fenêtre est ouverte sur toute la page, les règles qui l'empêchent de recouvrir la bande, comme
   images-remises-p1-p2-B-autorisations-vendeur-occasion dans le plan U, avec la hauteur de la bande mesurée : FENETRES ; les
   règles de cette page-là suivent aussi la hauteur de sa bande d'après la passe) ;
 - écrans sans page à part (181, scripts/passe-p-sans-page-a-part.json, décision de Claude du 15/12/2026) : écrans de la maquette
   unique où aucun élément de la palette changé n'est rendu ; ni page à part, ni copie refaite, ni images : leur écran n'a aucune
   erreur de palette à corriger. Mesure : changements_visibles() (méthode de controles/c-contraste.py, sans navigateur, à 1 280 px,
   en clair et en sombre) ne trouve, entre l'écran d'origine et sa page à part calculée, aucune paire montrée (pastille, bouton,
   texte blanc sur la couleur du panneau, lien, nombre d'un filtre, « Parcourir ») dont la couleur du texte ou du fond change ;
   séparés une fois de la liste des 400 écrans (copie d'avant : scripts/passe-p-liste.avant-sans-page-a-part.json) ;
 - « copies » : copies identiques de ces écrans ; refaites depuis leur page à part, comme etude-u/scripts/
   copies_bande_propre.py : HTML de la page à part, bande de la copie (ses lignes telles quelles, ou aucune), suivie des lignes
   nouvelles de la page à part après celles de son origine (la ligne LIGNE) ; titre et description de la copie gardés.
Changements de style (couleurs de la même famille, contrastes : contastes.py et controles/c-contraste.py) :
  .fi-badge.success|warning|danger|info|primary, texte clair : couleur 600 → 700 (3,15 / 3,07 / 4,41 / 4,75 / 3,58 → 4,79 /
    4,84 / 5,91 / 6,16 / 5,21 sur le fond 50) ;
  toute règle à texte blanc sur fond var(--p600) (.fi-btn, .cx-pg button.on, .lpfl-b.on, .fi-ten .tav, .fi-wel .av,
    .db-hi .av, .brand .logo) : fond → var(--p700) (blanc dessus : 3,77 → 5,48 en émeraude, 4,10 → 5,93 en bleu ciel) ;
  .fi-btn.success fond --ok600 → --ok700 (3,30 → 5,02) ; .fi-btn.warning fond --wa500 → --wa700 (2,15 → 5,02) ;
  .fi-lk (clair) couleur --p600 → --p700 ; .fi-lk.success --ok600 → --ok700 ; .fi-lk.warning --wa600 → --wa700 ;
  liens en sombre : chaque page donne déjà à ses liens, sous « :root[data-theme="dark"] », la couleur 400 de leur famille
    (--p400, --da400, --ok400, --g400), mais 771 pages n'ont pas la même règle pour la préférence sombre du système : elle s'y
    ajoute (« @media (prefers-color-scheme:dark){:root:not([data-theme="light"]) .fi-lk… } », copie de leurs propres règles) ;
    aucune page n'a de règle sombre pour .fi-lk.warning : là où la passe le met en --wa700, une règle sombre --wa400 s'ajoute
    sous les deux formes (sans elle, le 700 du clair passerait en sombre : 5,57 → 3,53 sur #111827 ; avec elle, 9,x) ;
  .fc span : « opacity:.72 » → « opacity:1 » (nombre des filtres de la maquette unique : 3,10 et 3,75 → au moins 4,5) ;
  .fi-file b (« Parcourir » d'un champ de fichier) : --p600 → --p700 en clair, et une règle sombre ajoutée, --p400
    (sombre mesuré 2,62 en indigo sur E7.2-devis-noter-une-retractation, 5,53 avec --p400, o-mesures-navigateur.txt).
Une page qui n'a pas la couleur 700 dont elle a besoin (--p700) est signalée et laissée telle quelle ; une page sans bande
(page changée à sa place) aussi. Les lignes de bande d'avant ne changent jamais ; LIGNE est toujours la dernière.
« appliquer » écrit aussi images-module-1d/LISEZMOI-ECH-P.md (une ligne par page de la passe, en-tête des LISEZMOI des lots).
"""
import html as H
import importlib.util
import json
import os
import re
import shutil
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import v

R = '/tmp/claude-0/s/776445562285/scratchpad/'
EC = R + 'maquette/maquette-et-cahier/en-cours/'
ICI = R + 'etude-v/scripts/'
LISTE = ICI + 'passe-p-liste.json'
LISTE_EN_PLACE = ICI + 'passe-p-pages.json'
SANS_A_PART = ICI + 'passe-p-sans-page-a-part.json'
LISTE_AVANT_SANS = ICI + 'passe-p-liste.avant-sans-page-a-part.json'
RAISON_SANS = 'aucun élément de la palette changé n’est rendu'
LISEZMOI = 'images-module-1d/LISEZMOI-ECH-P.md'
PS = json.load(open(R + 'etude-v/controles/pages-suivies.json', encoding='utf-8'))

REMPL = [
    (re.compile(r'(\.fi-badge\.(?:success|warning|danger|info|primary)\{background:var\(--(?:ok|wa|da|in|p)50\);color:var\(--(?:ok|wa|da|in|p))600\)'), r'\g<1>700)'),
    (re.compile(r'(\.fi-btn\.success\{background:var\(--ok)600\)'), r'\g<1>700)'),
    (re.compile(r'(\.fi-btn\.warning\{background:var\(--wa)500\)'), r'\g<1>700)'),
    (re.compile(r'(\.fi-lk\{[^}]*color:var\(--p)600\)'), r'\g<1>700)'),
    (re.compile(r'(\.fi-lk\.success\{color:var\(--ok)600\)'), r'\g<1>700)'),
    (re.compile(r'(\.fi-lk\.warning\{color:var\(--wa)600\)'), r'\g<1>700)'),
    (re.compile(r'(\.fc span\{opacity:)\.72'), r'\g<1>1'),
    (re.compile(r'\.fi-file b\{color:var\(--p600\);font-weight:600\}(?!:root\[data-theme="dark"\] \.fi-file b)'),
     '.fi-file b{color:var(--p700);font-weight:600}:root[data-theme="dark"] .fi-file b{color:var(--p400)}'
     '@media (prefers-color-scheme:dark){:root:not([data-theme="light"]) .fi-file b{color:var(--p400)}}'),
]


LIGNE = ('<li>\n<b>Changé</b> · palette au contraste AA, en clair : texte des pastilles en couleur 700 de leur famille (vert, orange, '
         'rouge, bleu, primaire) au lieu de 600 ; fond 700 sous tout texte blanc posé sur la couleur primaire (boutons, page en cours, '
         'avatars) et sous les boutons vert et orange ; liens en 700, et en 400 en sombre ; nombre des filtres sans transparence ; « Parcourir » des champs '
         'de fichier en 700, et en 400 en sombre ; aucun texte ni aucune autre couleur ne change (ecrans.md l. 64 et l. 65 ; QM101, '
         'option a ; passe P du plan V).</li>')
MARQUE = 'passe P du plan V'
FIN_BANDE = re.compile(r'(<aside\b[^>]*class="annotation[^"]*"[^>]*>.*?)(</ul>\s*</aside>)', re.S)
ASIDE = re.compile(r'<aside\b[^>]*\bclass="annotation[^"]*"[^>]*>.*?</aside>', re.S)
UL = re.compile(r'(<ul class="annotation__liste">)(.*?)(</ul>)', re.S)
TITRE = re.compile(r'<title>.*?</title>', re.S)
META = re.compile(r'<meta\b[^>]*name="description"[^>]*>')

# bande ajoutée à un écran d'origine sans bande : celle des pages à part du plan U (images-module-1d/images-module-2-P1-profil-
# proprietaire.html et 19 autres), à l'octet près
STYLE_BANDE = '''<style id="bande-c2">
/* bande d'annotation de maquette (hors de l'interface, ne se code pas) : mêmes règles et mêmes couleurs que les pages annotées */
.annotation{--m1-inf-fond:#EFF6FF;--m1-inf-texte:#1D4ED8;--m1-inf-point:#3B82F6;--m1-att-texte:#B45309;margin:0;padding:12px 24px 14px;box-sizing:border-box;background:var(--m1-inf-fond);color:var(--m1-inf-texte);box-shadow:inset 0 -2px 0 0 var(--m1-inf-point);font-size:13.5px;line-height:20px}
:root[data-theme="dark"] .annotation{--m1-inf-fond:rgba(59,130,246,.16);--m1-inf-texte:#93C5FD;--m1-inf-point:#60A5FA;--m1-att-texte:#FCD34D}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]) .annotation{--m1-inf-fond:rgba(59,130,246,.16);--m1-inf-texte:#93C5FD;--m1-inf-point:#60A5FA;--m1-att-texte:#FCD34D}}
.annotation__titre{display:flex;align-items:center;gap:8px;margin:0 0 4px;font-size:12px;line-height:16px;font-weight:700;letter-spacing:.06em;text-transform:uppercase}
.annotation__liste{display:grid;gap:3px;margin:0;padding:0 0 0 18px}
.annotation__liste li{margin:0}
.annotation b{font-weight:700}
.annotation .marque{display:inline-block;padding:0 9px;border-radius:999px;box-shadow:inset 0 0 0 1.5px currentColor;white-space:nowrap}
.annotation .marque--ajout{color:var(--m1-inf-texte)}
.annotation .marque--correction{color:var(--m1-att-texte)}
@media (max-width:640px){.annotation{padding:12px 16px 14px}}
</style>
'''
# fenêtre ouverte posée sur toute la page (gabarit des remises p1-p2) : sans règle, elle recouvre la bande, ou la bande la recouvre,
# dès que la bande s'allonge. Comme images-module-1d/images-remises-p1-p2-B-autorisations-vendeur-occasion.html dans le plan U
# (bande au-dessus de la fenêtre, fenêtre poussée sous la bande), avec la hauteur de la bande d'après la passe, mesurée dans
# Chromium (bas de la bande en px, à 1 280 et à 390 px de large ; etude-v/scripts/js/fenetres.js, 15/12/2026), et une fenêtre
# posée sur la page (position absolue) plutôt que fixée à l'écran, pour qu'une bande plus haute que l'écran ne la cache pas.
# « ov » : #modal .ov (7vh en haut, 4vh à 390 px) ; « voile » : .voile--centre (120 px en haut, 72 px à 390 px).
FENETRES = {
    'images-module-1d/images-remises-p1-p2-B-autorisations-vendeur-occasion.html': ('ov', 149, 389),
    'images-module-1d/images-remises-p1-p2-B-autorisations-observateur.html': ('ov', 309, 989),
    'images-module-1d/images-remises-p1-p2-B-autorisations-vendeur.html': ('ov', 309, 989),
    'images-module-1d/images-remises-p1-p2-PR4-retirer-ce-navigateur.html': ('ov', 249, 729),
    'images-module-1d/images-remises-p1-p2-PR4-retirer-deja-retire.html': ('ov', 249, 729),
    'images-module-1d/images-remises-p1-p2-PR4-retirer.html': ('ov', 249, 729),
    'images-module-1d/images-remises-p1-p2-B-cocher-je-vends.html': ('voile', 309, 989),
    'images-module-1d/images-remises-p1-p2-C2-refus-mot-de-passe.html': ('voile', 309, 989),
}
FENETRE_DU_PLAN_U = re.compile(r'#modal \.ov\{padding-top:calc\(7vh \+ 34px\)\}\n@media \(max-width:640px\)\{#modal \.ov\{padding-top:calc\(4vh \+ 330px\)\}\}\n')


def regles_fenetre(page):
    """Règles qui gardent la fenêtre ouverte sous la bande (après « .annotation{position:relative;z-index:80} »)."""
    sorte, h, h390 = FENETRES[page]
    if sorte == 'ov':
        return ('#modal .ov{position:absolute;bottom:auto;min-height:100%%;overflow:visible;padding-top:calc(7vh + %dpx)}\n'
                '@media (max-width:640px){#modal .ov{padding-top:calc(4vh + %dpx)}}\n' % (h, h390))
    return ('.voile--centre{padding-top:calc(120px + %dpx)}\n'
            '@media (max-width:640px){.voile--centre{padding-top:calc(72px + %dpx)}}\n' % (h, h390))


def style_fenetre(page):
    return ('/* la fenêtre ouverte est posée sur toute la page : elle ne doit pas recouvrir la bande */\n'
            '.annotation{position:relative;z-index:80}\n' + regles_fenetre(page))
TETE_BANDE = ('<aside class="annotation" aria-label="Annotation de maquette"><p class="annotation__titre"><svg class="i" width="16" '
              'height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" '
              'stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 11v5.25M12 7.75h.01" '
              'stroke-width="2"/></svg>Annotation de maquette · ne se code pas</p><ul class="annotation__liste">')
FIN_ASIDE = '</ul></aside>'
FENETRE_OUVERTE = re.compile(r'<div id="modal"><div class="ov"')
REGLES_CORR = ('ecrans.md l. 64 (contraste AA : 4,5:1 pour le texte, 3:1 pour les grands textes) ; ecrans.md l. 17 (l’écran de la '
               'maquette unique reste tel quel, sa correction va sur une page à part) ; nouveau-piliqi.md l. 35 (zéro erreur) ; '
               'QM101, option a')


# liens en sombre : règles « data-theme » des liens (toutes les pages de la passe ont la même suite, --p400, --da400, --ok400,
# --g400), et leur copie pour la préférence sombre du système quand la page ne l'a pas
LK_SOMBRE_DT = re.compile(r':root\[data-theme="dark"\] \.fi-lk\{color:var\(--p400\)\}(?:\s*:root\[data-theme="dark"\] \.fi-lk\.[\w-]+\{color:var\(--[\w-]+\)\})*')
LK_SOMBRE_MQ = re.compile(r':root:not\(\[data-theme="light"\]\) \.fi-lk\.gray\{color: ?var\(--g400\);?\}')
MQ_LIEN = ':root:not([data-theme="light"]) .fi-lk'
WA_CLAIR_700 = '.fi-lk.warning{color:var(--wa700)'


def liens_sombres(n):
    """(texte, nombre de déclarations ajoutées) : règles sombres des liens (voir la docstring)."""
    m = LK_SOMBRE_DT.search(n)
    if not m:
        return n, 0
    k = 0
    suite = m.group(0)
    warning = WA_CLAIR_700 in n and '.fi-lk.warning{color:var(--wa400)' not in n and '.fi-lk.warning{color: var(--wa400)' not in n
    ajout = ''
    if warning:
        ajout += ' :root[data-theme="dark"] .fi-lk.warning{color:var(--wa400)}'
        k += 1
    if MQ_LIEN not in n:
        regles = re.findall(r':root\[data-theme="dark"\] (\.fi-lk(?:\.[\w-]+)?\{color:var\(--[\w-]+\)\})', suite + ajout)
        ajout += '\n@media (prefers-color-scheme:dark){%s}' % ' '.join(':root:not([data-theme="light"]) ' + r for r in regles)
        k += len(regles)
        n = n[:m.end()] + ajout + n[m.end():]
        return n, k
    n = n[:m.end()] + ajout + n[m.end():]
    if warning:
        g = LK_SOMBRE_MQ.search(n)
        if not g:
            return None, 0
        espace = ': ' if 'color: var' in g.group(0) else ':'
        fin = ';}' if g.group(0).endswith(';}') else '}'
        sep = '\n' if n[g.start() - 1] == '\n' else ' '
        n = n[:g.end()] + sep + MQ_LIEN + '.warning{color' + espace + 'var(--wa400)' + fin + n[g.end():]
        k += 1
    return n, k


BLANC_SUR_P600 = re.compile(r'(?<=[{}\n])([^{}@]*\{)([^{}]*(?:background:var\(--p600\)[^{}]*color:#fff|color:#fff[^{}]*background:var\(--p600\))[^{}]*)\}')


def blanc_sur_p700(m):
    return m.group(1) + m.group(2).replace('background:var(--p600)', 'background:var(--p700)') + '}'


def palette(t):
    """(texte changé, nombre de déclarations changées) : la palette appliquée au style d'une page."""
    n, k = t, 0
    for rx, rp in REMPL:
        n, c = rx.subn(rp, n)
        k += c
    n, c = BLANC_SUR_P600.subn(blanc_sur_p700, n)
    k += c
    n2, c = liens_sombres(n)
    if n2 is None:
        return n, -1
    return n2, k + c


def sans_couleur_700(n):
    """Vrai si la page utilise une couleur 700 ou 400 que son style ne définit pas."""
    for nom in set(re.findall(r'var\(--((?:p|ok|wa|da|in|g)(?:700|400))\)', n)):
        if '--%s:' % nom not in n:
            return True
    return False


# ---------------------------------------------------------------- liste figée des pages de la passe
def calculer_liste():
    mu = {x['page'] for x in PS['suivies'] if v.est_mu(x['page']) and not x['page'].startswith('images-module-1d/')}
    en_place = [x['page'] for x in PS['suivies'] if x['page'] not in mu and not x['page'].endswith('/index.html')]
    copies = []
    for x in PS['ecartees']:
        if x['raison'] != 'copie identique':
            continue
        src = (x.get('preuve') or {}).get('source') or x.get('se_controle_par')
        if src in mu:
            copies.append({'copie': x['page'], 'source': src, 'page_a_part': page_a_part(src)})
        else:
            en_place.append(x['page'])
    a_part = [{'origine': m, 'page': page_a_part(m)} for m in sorted(mu)]
    return {'note': 'liste figée de la passe P (palette_v.py), depuis etude-v/controles/pages-suivies.json (état de l’étude V)',
            'en_place': sorted(set(en_place)), 'a_part': a_part, 'copies': sorted(copies, key=lambda x: x['copie'])}


def page_a_part(origine):
    d, b = origine.split('/', 1)
    return 'images-module-1d/%s-%s' % (d, b)


def liste():
    if os.path.exists(LISTE) and os.path.exists(SANS_A_PART):
        return json.load(open(LISTE, encoding='utf-8'))
    if os.path.exists(LISTE):
        L = json.load(open(LISTE, encoding='utf-8'))
        if not os.path.exists(LISTE_AVANT_SANS):
            shutil.copy2(LISTE, LISTE_AVANT_SANS)
    else:
        L = calculer_liste()
        ancienne = json.load(open(LISTE_EN_PLACE, encoding='utf-8')) if os.path.exists(LISTE_EN_PLACE) else None
        if ancienne is not None and sorted(ancienne) != L['en_place']:
            raise SystemExit('la liste calculée des pages changées à leur place diffère de scripts/passe-p-pages.json : rien n’est écrit')
    L, sans = separer_sans_changement(L)
    with open(SANS_A_PART, 'w', encoding='utf-8') as f:
        json.dump(sans, f, ensure_ascii=False, indent=1)
    with open(LISTE, 'w', encoding='utf-8') as f:
        json.dump(L, f, ensure_ascii=False, indent=0)
    return L


def sans_changement_visible(origine):
    """(vrai si la passe ne change aucune couleur montrée de l'écran, nombre de déclarations changées) ; un écran que la passe ne
    sait pas faire (construire_a_part donne une raison) n'est jamais « sans changement » : calculer() le signale."""
    n, k, ch, pourquoi = construire_a_part(origine, lire(origine))
    return (pourquoi is None and not ch), k


def separer_sans_changement(L):
    """Liste sans les écrans de la maquette unique où aucun élément de la palette changé n'est rendu (décision de Claude du
    15/12/2026) : ni page à part, ni copie refaite ; et la liste de ces écrans, avec la raison."""
    garder, sans = [], {}
    for x in L['a_part']:
        vide, k = sans_changement_visible(x['origine'])
        if vide:
            sans[x['origine']] = {'origine': x['origine'], 'page_a_part_non_creee': x['page'], 'declarations_qui_auraient_change': k,
                                  'copies_non_refaites': [], 'raison': RAISON_SANS}
        else:
            garder.append(x)
    copies = []
    for x in L['copies']:
        if x['source'] in sans:
            sans[x['source']]['copies_non_refaites'].append(x['copie'])
        else:
            copies.append(x)
    L2 = dict(L)
    L2['note'] = L['note'] + ' ; sans les écrans de passe-p-sans-page-a-part.json (aucun élément de la palette changé n’est rendu)'
    L2['a_part'], L2['copies'] = garder, copies
    return L2, {'note': 'écrans de la maquette unique sans page à part créée par la passe P (décision de Claude du 15/12/2026) : '
                        'changements_visibles() de palette_v.py, méthode de controles/c-contraste.py (sans navigateur, 1 280 px, clair '
                        'et sombre), ne trouve aucune paire montrée dont la couleur du texte ou du fond change entre l’écran et sa '
                        'page à part calculée ; ni page à part, ni copie refaite, ni images',
                'raison': RAISON_SANS, 'nombre': len(sans), 'ecrans': [sans[k] for k in sorted(sans)]}


# ---------------------------------------------------------------- ligne « Correction proposée » d'une page à part
_CC = {}


def contraste():
    """Module controles/c-contraste.py (mesure des paires de la palette)."""
    if 'm' not in _CC:
        sys.path.insert(0, R + 'controles')
        s = importlib.util.spec_from_file_location('c_contraste', R + 'controles/c-contraste.py')
        m = importlib.util.module_from_spec(s)
        s.loader.exec_module(m)
        _CC['m'] = m
    return _CC['m']


NOMS_PAIRES = [
    (r'^\.fi-badge.*\bsuccess\b', 'pastille verte'), (r'^\.fi-badge.*\bwarning\b', 'pastille orange'),
    (r'^\.fi-badge.*\bdanger\b', 'pastille rouge'), (r'^\.fi-badge.*\binfo\b', 'pastille bleue'),
    (r'^\.fi-badge.*\bprimary\b', 'pastille de la couleur du panneau'), (r'^\.fi-badge', 'pastille grise'),
    (r'^\.fi-btn.*\bsuccess\b', 'bouton vert'), (r'^\.fi-btn.*\bwarning\b', 'bouton orange'), (r'^\.fi-btn.*\bdanger\b', 'bouton rouge'),
    (r'^\.fi-btn.*\bgray\b', 'bouton gris'), (r'^\.fi-btn', 'bouton'),
    (r'^\.fi-lk.*\bsuccess\b', 'lien vert'), (r'^\.fi-lk.*\bwarning\b', 'lien orange'), (r'^\.fi-lk.*\bdanger\b', 'lien rouge'),
    (r'^\.fi-lk.*\bgray\b', 'lien gris'), (r'^\.fi-lk', 'lien'),
    (r'^\.fc\.on span', 'nombre du filtre choisi'), (r'^\.fc span', 'nombre d’un filtre'), (r'^\.fi-file b', '« Parcourir »'),
    (r'^\.cx-pg', 'page en cours de la barre de pages'), (r'^\.lpfl-b', 'filtre choisi du livre de police'),
    (r'^\.fi-ten', 'avatar de la société'), (r'^\.fi-wel', 'avatar de l’accueil'), (r'^\.db-hi', 'avatar du tableau de bord'),
    (r'^\.brand', 'logo'),
]


def nom_paire(lib):
    for rx, nom in NOMS_PAIRES:
        if re.search(rx, lib):
            return nom
    return lib


def nb(x):
    return ('%.2f' % x).replace('.', ',') + ':1'


def changements_visibles(avant, apres):
    """[(nom, mode, rapport avant, rapport après)] des paires que l'écran montre et dont la palette change la couleur."""
    cc = contraste()
    fa, fp = cc.feuille_de(avant), cc.feuille_de(apres)
    out = []
    for genre, lib, cible, sur_page in cc.paires(avant):
        for mode in cc.MODES:
            ra, _ = cc.mesure(fa, cible, mode, sur_page)
            rp, _ = cc.mesure(fp, cible, mode, sur_page)
            if ra is None or rp is None:
                continue
            if cc.hexa(ra[1]) != cc.hexa(rp[1]) or cc.hexa(ra[2]) != cc.hexa(rp[2]):
                out.append((nom_paire(lib), mode, ra[0], rp[0]))
    return out


def ligne_correction(origine, avant, apres):
    rep = ((v.SUIV.get(origine) or {}).get('ecran') or {}).get('repere') or re.match(r'[A-Z]+\d+(?:\.\d+)?', origine.split('/', 1)[1]).group(0)
    ch = changements_visibles(avant, apres)
    sous = {(x[0], x[1]) for x in ch if x[2] < 4.5}
    if ch:
        vus, auj, prop = set(), [], []
        for nom, mode, ra, rp in ch:
            cle = (nom, mode)
            if cle in vus:
                continue
            vus.add(cle)
            lib = nom + (' en sombre' if mode == 'sombre' else '')
            auj.append('%s %s' % (lib, nb(ra)))
            prop.append('%s %s' % (lib, nb(rp)))
        quoi = ('Sur cet écran, %s sous le contraste AA (4,5:1 pour le texte) ; la palette de PILIQI le corrige sans changer de '
                'famille de couleur : texte des pastilles, fond des boutons et liens en couleur 700 au lieu de 600, nombre des filtres '
                'sans transparence, « Parcourir » en 700 ; liens et « Parcourir » en 400 en sombre ; chaque état garde sa couleur et '
                'son mot, aucun texte ne change' % (('%d couleur%s %s' % (len(sous), 's' if len(sous) > 1 else '', 'sont' if len(sous) > 1 else 'est'))
                            if sous else 'aucune couleur montrée n’est'))
        texte = '%s. Aujourd’hui : %s. Proposé : %s' % (quoi, ' ; '.join(auj), ' ; '.join(prop))
    else:
        texte = ('La palette de PILIQI passe au contraste AA (4,5:1 pour le texte) : texte des pastilles, fond des boutons et liens en '
                 'couleur 700 au lieu de 600, nombre des filtres sans transparence, « Parcourir » en 700 ; liens et « Parcourir » en 400 en '
                 'sombre. Aujourd’hui : aucune de ces couleurs n’est montrée sur cet écran, qui ne change pas à l’œil. Proposé : sa feuille '
                 'de style prend la '
                 'même palette que toutes les pages')
    return ('<li><b class="marque marque--correction">Correction proposée</b> · <b>%s</b> · %s. Elle s’applique, sauf si vous dites '
            'non ; si vous dites non, l’écran reste tel qu’il est et la règle se revoit (%s).</li>' % (H.escape(rep, quote=False), texte, REGLES_CORR)), ch


def lis(txt):
    a = ASIDE.search(txt)
    if not a:
        return []
    m = UL.search(a.group(0))
    return re.findall(r'<li\b.*?</li>', m.group(2), re.S) if m else []


def construire_a_part(origine, txt):
    """(texte de la page à part, nombre de déclarations, changements visibles, raison si impossible)."""
    n, k = palette(txt)
    if k < 0:
        return None, 0, [], 'règles sombres des liens sans la forme attendue'
    if not k:
        return None, 0, [], 'aucune déclaration de la palette'
    if sans_couleur_700(n):
        return None, k, [], 'sans --p700 ou --p400'
    corr, ch = ligne_correction(origine, txt, n)
    a = ASIDE.search(n)
    if a:
        bande = a.group(0)
        m = UL.search(bande)
        if not m:
            return None, k, ch, 'bande sans liste'
        neuve = bande[:m.start(2)] + corr + m.group(2) + LIGNE + bande[m.end(2):]
        n = n[:a.start()] + neuve + n[a.end():]
    else:
        style = STYLE_BANDE
        page = page_a_part(origine)
        if page in FENETRES:
            style = STYLE_BANDE[:-len('</style>\n')] + style_fenetre(page) + '</style>\n'
        elif FENETRE_OUVERTE.search(n):
            return None, k, ch, 'fenêtre ouverte sans hauteur de bande mesurée (FENETRES)'
        if n.count('</head>') != 1:
            return None, k, ch, 'pas de </head> unique'
        n = n.replace('</head>', style + '</head>', 1)
        b = re.search(r'<body\b[^>]*>', n)
        if not b:
            return None, k, ch, 'pas de <body>'
        n = n[:b.end()] + TETE_BANDE + corr + LIGNE + FIN_ASIDE + n[b.end():]
    return n, k, ch, None


def construire_copie(copie_txt, a_part_txt, origine_txt):
    """Copie refaite depuis sa page à part (méthode de copies_bande_propre) : HTML de la page à part, bande de la copie suivie des
    lignes de la page à part venues après celles de son origine ; titre et description de la copie."""
    n_orig = len(lis(origine_txt))
    nouvelles = lis(a_part_txt)[1 + n_orig:]
    a_src = ASIDE.search(a_part_txt)
    a_cop = ASIDE.search(copie_txt)
    if a_cop:
        m = UL.search(a_cop.group(0))
        bande = a_cop.group(0)[:m.start(2)] + m.group(2) + ''.join(nouvelles) + a_cop.group(0)[m.end(2):]
    else:
        m = UL.search(a_src.group(0))
        bande = a_src.group(0)[:m.start(2)] + ''.join(nouvelles) + a_src.group(0)[m.end(2):]
    neuf = a_part_txt[:a_src.start()] + bande + a_part_txt[a_src.end():]
    t = TITRE.search(copie_txt)
    if t:
        neuf = TITRE.sub(lambda _: t.group(0), neuf, count=1)
    mc = META.search(copie_txt)
    if mc and META.search(neuf):
        neuf = META.sub(lambda _: mc.group(0), neuf, count=1)
    return neuf


# ---------------------------------------------------------------- passe
def lire(rel, racine=EC):
    with open(racine + rel, encoding='utf-8') as f:
        return f.read()


def calculer(L, seulement=None):
    """{page: (texte nouveau, façon, nombre de déclarations, changements visibles)} de ce qui reste à faire, et les signalements."""
    a_ecrire, sig = {}, []
    for rel in L['en_place']:
        if seulement is not None and rel not in seulement:
            continue
        t = lire(rel)
        n, k = palette(t)
        if k < 0:
            sig.append('règles sombres des liens sans la forme attendue : ' + rel)
            continue
        if sans_couleur_700(n):
            sig.append('sans --p700 ou --p400 : ' + rel)
            continue
        if MARQUE in t and not k:
            continue
        if MARQUE not in n:
            n, c = FIN_BANDE.subn(lambda m: m.group(1) + LIGNE + m.group(2), n, count=1)
            if not c:
                sig.append('sans bande : ' + rel)
                continue
            if rel in FENETRES:
                n, c = FENETRE_DU_PLAN_U.subn(lambda m: regles_fenetre(rel), n, count=1)
                if not c:
                    sig.append('fenêtre ouverte : règles du plan U introuvables : ' + rel)
                    continue
        a_ecrire[rel] = (n, 'en_place', k, None)
    textes_a_part = {}
    for x in L['a_part']:
        if seulement is not None and x['origine'] not in seulement and x['page'] not in seulement:
            if not any(cp['source'] == x['origine'] and cp['copie'] in seulement for cp in L['copies']):
                continue
        t = lire(x['origine'])
        if os.path.exists(EC + x['page']):
            deja = lire(x['page'])
            textes_a_part[x['origine']] = deja
            if MARQUE in deja:
                continue
            sig.append('page à part déjà là, sans la ligne de la passe : ' + x['page'])
            continue
        n, k, ch, pourquoi = construire_a_part(x['origine'], t)
        if pourquoi:
            sig.append('%s : %s' % (pourquoi, x['origine']))
            continue
        textes_a_part[x['origine']] = n
        a_ecrire[x['page']] = (n, 'a_part', k, ch)
    for x in L['copies']:
        if seulement is not None and x['copie'] not in seulement:
            continue
        t = lire(x['copie'])
        if MARQUE in t:
            continue
        src = textes_a_part.get(x['source'])
        if src is None:
            sig.append('copie sans sa page à part : ' + x['copie'])
            continue
        a_ecrire[x['copie']] = (construire_copie(t, src, lire(x['source'])), 'copie', 0, None)
    return a_ecrire, sig


def compte_de(rel):
    x = v.SUIV.get(rel)
    if x is None and rel in v.SOURCE_DE:
        x = v.SUIV.get(v.SOURCE_DE[rel])
    return (x or {}).get('compte') or '—'


def ligne_lisezmoi(rel, facon, L):
    d, b = rel[:-5].split('/', 1)
    if facon == 'a_part':
        o = next(x['origine'] for x in L['a_part'] if x['page'] == rel)
        f = ('page à part créée dans 1d depuis %s (page d’origine inchangée), première ligne de bande « Correction proposée », puis les '
             'lignes de la page d’origine telles quelles, puis la ligne de la palette ; quatre images à la recapture finale' % o)
        quoi = 'Correction proposée · palette au contraste AA ‖ Changé · palette au contraste AA'
        cpt = compte_de(o)
    elif facon == 'copie':
        x = next(x for x in L['copies'] if x['copie'] == rel)
        f = ('copie refaite depuis %s (HTML de la page à part, bande de la copie gardée, puis la ligne de la palette) ; quatre images à '
             'la recapture finale' % x['page_a_part'])
        quoi = 'Changé · palette au contraste AA'
        cpt = compte_de(x['source'])
    else:
        _, fa, ft, _ = v.cible(rel)
        f = (ft.replace('quatre images recapturées', 'quatre images à la recapture finale (ou dans son lot V)')
             if fa != 'part' else 'page à part existante de 1d corrigée à sa place (page d’origine inchangée), quatre images à la '
             'recapture finale (ou dans son lot V)')
        quoi = 'Changé · palette au contraste AA'
        cpt = compte_de(rel)
    return '| %s | %s | %s | %s | %s | ecrans.md l. 64 et l. 65 ; QM101, option a |' % (d, b, cpt, f, quoi)


def nombre_sans():
    return json.load(open(SANS_A_PART, encoding='utf-8'))['nombre'] if os.path.exists(SANS_A_PART) else 0


def ecrire_lisezmoi(L, chemin):
    lignes = ['# LISEZMOI de la passe ECH-P', '',
              '15/12/2026. Plan V, passe P (QM101, option a) : palette des pastilles, boutons et liens au contraste AA (ecrans.md l. 64), '
              'dans le style de chaque page, par etude-v/scripts/palette_v.py. %d pages changées à leur place (pages de Claude, pages à '
              'part existantes, écrans du cabinet, copies) ; %d pages à part créées dans images-module-1d pour les écrans de la maquette '
              'unique qui n’en avaient pas et où la passe change quelque chose à l’écran, l’écran d’origine restant tel quel (ecrans.md '
              'l. 17 ; nouveau-piliqi.md l. 35) ; %d copies de ces écrans refaites depuis leur page à part ; %d écrans de la maquette '
              'unique où aucun élément de la palette changé n’est rendu n’ont pas de page à part (etude-v/scripts/'
              'passe-p-sans-page-a-part.json). Chaque page reçoit, à la fin de sa bande, la ligne « Changé · palette au '
              'contraste AA … (passe P du plan V) » ; aucune ligne d’avant ne change. La passe ne capture rien : chaque page se capture '
              'dans son lot V ou à la recapture finale du plan V.' % (len(L['en_place']), len(L['a_part']), len(L['copies']), nombre_sans()), '',
              '## Pages traitées', '', '| Dossier | Page | Compte | Façon | Ce qui change | Règles |', '|---|---|---|---|---|---|']
    for rel in L['en_place']:
        lignes.append(ligne_lisezmoi(rel, 'en_place', L))
    for x in L['a_part']:
        lignes.append(ligne_lisezmoi(x['page'], 'a_part', L))
    for x in L['copies']:
        lignes.append(ligne_lisezmoi(x['copie'], 'copie', L))
    with open(chemin, 'w', encoding='utf-8') as f:
        f.write('\n'.join(lignes) + '\n')


def resume(a_ecrire, sig, L):
    par = {'en_place': 0, 'a_part': 0, 'copie': 0}
    decl = 0
    invisibles = []
    for rel, (_, fa, k, ch) in a_ecrire.items():
        par[fa] += 1
        decl += k
        if fa == 'a_part' and not ch:
            invisibles.append(rel)
    print('liste : %d pages à leur place, %d pages à part à créer, %d copies refaites (%d pages en tout)' % (
        len(L['en_place']), len(L['a_part']), len(L['copies']), len(L['en_place']) + len(L['a_part']) + len(L['copies'])))
    print('à faire : %d pages (%d à leur place, %d pages à part, %d copies) ; déclarations %d ; signalements %d' % (
        len(a_ecrire), par['en_place'], par['a_part'], par['copie'], decl, len(sig)))
    print('pages à part dont aucune couleur montrée ne change : %d' % len(invisibles))
    for s in sig[:40]:
        print('  signalement :', s)
    return invisibles


def copier_ressources(rel, txt, racine):
    """Essai : recopie dans la copie les fichiers (images) que la page lit par un chemin relatif."""
    for m in re.findall(r'(?:src|href)="([^"#:]+\.(?:webp|png|jpg|jpeg|svg|gif|css|js|woff2?))"', txt):
        src = os.path.normpath(os.path.join(os.path.dirname(EC + rel), m))
        if not src.startswith(os.path.normpath(EC)) or not os.path.isfile(src):
            continue
        dst = os.path.join(racine, os.path.relpath(src, EC))
        if not os.path.exists(dst):
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            shutil.copy2(src, dst)


def main():
    etape = sys.argv[1] if len(sys.argv) > 1 else 'compter'
    L = liste()
    if etape == 'essai':
        dossier = os.path.abspath(sys.argv[2]) + '/'
        if os.path.normpath(dossier).startswith(os.path.normpath(R + 'maquette')):
            raise SystemExit('l’essai s’écrit hors de la maquette')
        pages = sys.argv[3:]
        a_ecrire, sig = calculer(L, set(pages))
        resume(a_ecrire, sig, L)
        for rel, (n, fa, k, ch) in sorted(a_ecrire.items()):
            orig = next(x['origine'] for x in L['a_part'] if x['page'] == rel) if fa == 'a_part' else rel
            for racine, rr, txt in ((dossier + 'avant/', orig, lire(orig)), (dossier + 'apres/', rel, n)):
                os.makedirs(os.path.dirname(racine + rr), exist_ok=True)
                with open(racine + rr, 'w', encoding='utf-8') as f:
                    f.write(txt)
                copier_ressources(rr if fa != 'a_part' or racine.endswith('avant/') else orig, txt, racine)
            print('  essai %-10s %s%s' % (fa, rel, (' (depuis %s)' % orig) if orig != rel else ''))
        return
    a_ecrire, sig = calculer(L)
    invisibles = resume(a_ecrire, sig, L)
    if etape == 'compter':
        for p in invisibles[:10]:
            print('  page à part sans couleur montrée qui change :', p)
        return
    if etape != 'appliquer':
        raise SystemExit('étape inconnue : ' + etape)
    if sig:
        raise SystemExit('signalements : rien n’est écrit')
    if '--essai' in sys.argv:
        return
    for rel, (n, fa, k, ch) in sorted(a_ecrire.items(), key=lambda kv: kv[1][1] == 'copie'):
        with open(EC + rel, 'w', encoding='utf-8') as f:
            f.write(n)
    ecrire_lisezmoi(L, EC + LISEZMOI)
    print('écrit : %d pages ; %s' % (len(a_ecrire), LISEZMOI))


if __name__ == '__main__':
    main()
