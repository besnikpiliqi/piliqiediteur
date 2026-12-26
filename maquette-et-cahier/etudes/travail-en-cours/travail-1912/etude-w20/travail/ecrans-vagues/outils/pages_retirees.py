"""Pages à retirer (W29, W28, W30 lot 2, et la page de l'API N22.2 proposée), chaque lien qui y mène dans les
pages de la maquette (arbre 9e5a6807) et dans les décisions de la maquette cliquable, et la cible proposée.

Lancer : python3 -I ecrans-vagues/outils/pages_retirees.py (après recouvrements.py)
Écrit : ecrans-vagues/pages-retirees.tsv (une ligne par lien), ecrans-vagues/pages-retirees.md (résumé),
ecrans-vagues/pages-retirees-pages-a-corriger.tsv (pages qui portent un lien vers une page retirée, avec leur
vague d'après recouvrements.tsv, ou « hors des lots »).
Rien n'est écrit dans la maquette ni dans la maquette cliquable.
"""
import csv
import collections
import glob
import json
import os
import re

TRAVAIL = '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/'
EV = TRAVAIL + 'ecrans-vagues/'
EC = EV + 'arbre-9e5a6807/maquette-et-cahier/en-cours/'
MOTEUR = '/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur/parties/'

FICHIERS = set()
for racine, _, noms in os.walk(EC):
    for nom in noms:
        FICHIERS.add(os.path.relpath(os.path.join(racine, nom), EC))
DOSSIERS = sorted({f.split('/', 1)[0] for f in FICHIERS if '/' in f}, key=len, reverse=True)
COPIES = ('images-module-1c', 'images-module-1d')


def original(c):
    d, b = c.split('/', 1) if '/' in c else ('', c)
    if d in COPIES:
        b2 = b[len('depart-'):] if b.startswith('depart-') else b
        for dossier in DOSSIERS:
            if dossier not in COPIES and b2.startswith(dossier + '-'):
                return dossier + '/' + b2[len(dossier) + 1:]
    return c


# ------------------------------------------------------------------ pages retirées et cibles proposées
CIBLES = {
    'images-module-1/A-creation-etape-3.html': (
        'images-module-1/A-creation-etape-4.html',
        'l\'étape « Votre vente » disparaît : le lien mène à l\'étape suivante de la création'),
    'images-module-1/B-cocher-je-vends.html': (
        'images-module-1/B-equipe.html',
        'plus de case à cocher : la carte du propriétaire garde « Tous les droits » dans « Équipe de '
        'l\'établissement »'),
    'images-module-1/C1-refus-caisse-ouverte.html': (
        'images-module-1/B-equipe.html', 'plus de décochage, donc plus ce refus'),
    'images-module-1/C2-refus-mot-de-passe.html': (
        'images-module-1/B-equipe.html', 'plus de case, donc plus de mot de passe redemandé'),
    'images-module-2/L2-lien-vente.html': (
        'images-module-2/L3-lien-confirmation.html',
        'l\'étape « Votre vente » du lien d\'inscription disparaît : le lien mène à l\'étape suivante'),
    'images-module-2/L2-lien-vente-mot-de-passe.html': (
        'images-module-2/L3-lien-confirmation.html', 'même raison que L2-lien-vente'),
    'images-module-22/N22.3-creer-un-jeton-proprietaire-sans-vente.html': (
        '', 'aucune cible : l\'API publique est refusée (api-et-webhooks.md l. 16) ; le lien s\'ôte'),
    'images-module-22/N22.2-api-et-webhooks-etablissement-webhooks.html': (
        '', 'aucune cible : l\'API publique est refusée (api-et-webhooks.md l. 16) ; retrait proposé avec les '
            'autres pages de l\'API, dans un lot à part (questions.md Q2)'),
    'images-module-2c/PR6-postes-reconnus-etablissement-cabinet.html': (
        '', 'aucune cible : un établissement d\'un cabinet n\'a pas de postes reconnus (connexion-et-securite.md '
            'l. 76) ; l\'entrée « Postes reconnus » s\'ôte du menu de l\'établissement du cabinet (REF-13, W28a-C1)'),
    'images-remises-p1-p2/PR6-postes-reconnus-etablissement-cabinet.html': (
        '', 'même raison que 2c/PR6'),
    'images-module-2c/N2c-reconnaitre-ce-navigateur-etablissement-cabinet.html': (
        '', 'aucune cible : le geste « Reconnaître ce navigateur » n\'existe pas dans un établissement d\'un cabinet'),
    'images-module-2c/N2c-reconnaitre-ce-navigateur-etablissement-cabinet-apres.html': (
        '', 'même raison'),
    'images-module-2c/N2c-retirer-poste-etablissement-cabinet-fenetre.html': (
        '', 'aucune cible : pas de poste à retirer dans un établissement d\'un cabinet'),
    'images-module-2c/N2c-retirer-poste-etablissement-cabinet-fenetre-apres.html': ('', 'même raison'),
}


def est_depart(c):
    n = c.rsplit('/', 1)[-1]
    return n.startswith('depart-')


RETIREES = collections.OrderedDict()
with open(EV + 'recouvrements-lignes.tsv', encoding='utf-8') as f:
    for r in csv.DictReader(f, delimiter='\t'):
        if r['sorte'] == 'retirer':
            c = r['chemin']
            info = RETIREES.setdefault(c, {'lots': [], 'raison': r['changement'], 'depart': est_depart(c)})
            if r['lot'] not in info['lots']:
                info['lots'].append(r['lot'])
RETIREES.setdefault('images-module-22/N22.2-api-et-webhooks-etablissement-webhooks.html',
                    {'lots': ['W29 (proposé)'], 'raison': 'API publique refusée', 'depart': False})


def variantes_de(o):
    """Original, copie 1c et copie 1d d'un écran, quand elles existent (jamais les copies depart-*)."""
    d, b = o.split('/', 1)
    v = [o, 'images-module-1c/%s-%s' % (d, b), 'images-module-1d/%s-%s' % (d, b)]
    return [x for x in v if x in FICHIERS]


# un écran retiré se retire avec toutes ses variantes : une variante que le lot ne cite pas redeviendrait sinon la
# page vivante de l'écran (questions.md Q18)
CITEES = set(RETIREES)
for c in list(RETIREES):
    for x in variantes_de(original(c)):
        if x not in RETIREES:
            RETIREES[x] = {'lots': list(RETIREES[c]['lots']), 'raison': RETIREES[c]['raison'], 'depart': False,
                           'non_citee': True}


CIBLES_NOM = {o.rsplit('/', 1)[1]: (o.split('/', 1)[0], t, r) for o, (t, r) in CIBLES.items()}


def cible(c):
    d, b = c.split('/', 1)
    b2 = b[len('depart-'):] if b.startswith('depart-') else b
    nom = original(c).rsplit('/', 1)[1]
    if nom in CIBLES_NOM:
        dossier_o, t, r = CIBLES_NOM[nom]
        if not t:
            return '', r
        t_nom = t.rsplit('/', 1)[1]
        t_dir = t.split('/', 1)[0]
        candidats = []
        if d in COPIES:
            prefixe = b2[:len(b2) - len(nom)]  # ex. « images-remises-p1-p2- » ou « images-module-1- »
            candidats.append(d + '/' + prefixe + t_nom)
            candidats.append('images-module-1d/' + t_dir + '-' + t_nom)
        else:
            candidats.append(d + '/' + t_nom)
        candidats.append(t)
        for x in candidats:
            if x in FICHIERS:
                return x, r
        return t, r + ' (cible à vérifier : absente de l\'arbre)'
    # W30 lot 2 : aucune cible choisie par le nom ; la cible se choisit quand la vague C se dessine
    if 'R13.3-nouveau-dossier' in nom:
        for x in (d + '/' + b2.replace('R13.3-nouveau-dossier', 'R13.3-inviter-sur-piliqi'),
                  'images-module-13/R13.3-inviter-sur-piliqi.html'):
            if x in FICHIERS:
                return x, 'le relevé de W30 lot 2 : la fenêtre et le bouton « Nouveau dossier » cèdent la place à ' \
                          '« Inviter un client » (à confirmer en vague C)'
    if nom.startswith('N24.1-fenetre-resilier'):
        return '', 'à choisir en vague C : RETIRER, ou RÉÉCRIRE en « quitter PILIQI » si la résiliation reste ' \
                   '(point ouvert 4 de W30 lot 2) ; le bouton qui l\'ouvre suit le même sort'
    if nom.startswith('N24.1-fenetre'):
        return '', 'à choisir en vague C : le bouton qui ouvre la fenêtre s\'ôte de la page « Abonnement » du ' \
                   'cabinet (aucune formule, option ni paiement à l\'année)'
    if 'refus' in nom:
        return '', 'à choisir en vague C : un refus ne laisse aucun dossier ; il se lit dans la liste des ' \
                   'invitations et demandes (écran nouveau de W30 lot 2)'
    if 'hors-de-piliqi' in nom:
        return '', 'à choisir en vague C : la lettre de mission se signe dans PILIQI ; le lien s\'ôte'
    return '', 'à choisir en vague C : plus de dossier non lié (W30 lot 2) ; le lien s\'ôte ou mène à la ' \
               'page du dossier lié qui le remplace'


# ------------------------------------------------------------------ liens dans la maquette
RE_LIEN = re.compile(r'''(href|src|data-href)\s*=\s*["']([^"'#?]+\.html)''', re.I)
liens = collections.defaultdict(list)  # retirée -> [(source, attribut)]
for src in sorted(FICHIERS):
    if not src.endswith('.html'):
        continue
    with open(EC + src, encoding='utf-8', errors='replace') as f:
        t = f.read()
    for m in RE_LIEN.finditer(t):
        h = m.group(2)
        if h.startswith(('http:', 'https:', 'mailto:')):
            continue
        cible_l = os.path.normpath(os.path.join(os.path.dirname(src), h))
        if cible_l in RETIREES and cible_l != src:
            liens[cible_l].append((src, m.group(1).lower()))

# ------------------------------------------------------------------ décisions de la maquette cliquable
# Liens réels : decisions.json de chaque partie (éléments « page » et « hors », règles du menu) et
# moteur/_reliure.json (menus reliés entre parties). Suggestions : listes de candidats (inventaire.json,
# liens-entre-parties.json, candidats_hors, w20.json, parties/_global.json), comptées à part.
MOTEUR_RACINE = MOTEUR.rsplit('/parties/', 1)[0] + '/'


def partie_et_nom(c):
    o = original(c)
    d, b = o.split('/', 1)
    p = d[len('images-module-'):] if d.startswith('images-module-') else d
    return p, b[:-5]


ECRAN_DE = {}   # (partie, nom) -> écran retiré (chemin original)
for c in RETIREES:
    ECRAN_DE[partie_et_nom(c)] = original(c)
ECRANS = sorted(set(ECRAN_DE.values()))


def resoudre(v, partie):
    if not isinstance(v, str) or not v:
        return None
    v = v.split('|', 1)[0]
    p, nom = v.split(':', 1) if ':' in v else (partie, v)
    return ECRAN_DE.get((p, nom))


PROPRES = collections.defaultdict(dict)  # écran retiré -> {libellé: cible de la page retirée elle-même}
REELS = []   # dict(ecran, fichier, partie, page, index, libelle, sorte)
SUGG = collections.defaultdict(set)  # écran -> {(fichier, partie, page, index)}
SUGG_FICHIERS = collections.defaultdict(set)
for fm in sorted(glob.glob(MOTEUR + '*/decisions.json')):
    partie = fm[len(MOTEUR):].split('/', 1)[0]
    with open(fm, encoding='utf-8') as f:
        d = json.load(f)
    rel = os.path.relpath(fm, MOTEUR_RACINE)
    for e in d.get('elements', []):
        page = e.get('page')
        source_retiree = ECRAN_DE.get((partie, page))
        cible_e = None
        if e.get('decision') == 'page':
            cible_e = resoudre(e.get('cible'), partie)
            brut = e.get('cible')
        elif e.get('decision') == 'hors':
            cible_e = resoudre(e.get('cible_hors'), partie)
            brut = e.get('cible_hors')
        else:
            brut = None
        if source_retiree and brut and e.get('libelle'):
            PROPRES[source_retiree].setdefault(e['libelle'], brut if ':' in brut else partie + ':' + brut)
        if cible_e and not source_retiree:
            REELS.append({'ecran': cible_e, 'fichier': rel, 'partie': partie, 'page': page,
                          'index': e.get('index'), 'libelle': e.get('libelle', ''), 'sorte': 'décision'})
        for cand in e.get('candidats_hors') or []:
            ce = resoudre(cand if isinstance(cand, str) else (cand or {}).get('cible', ''), partie)
            if ce and not source_retiree:
                SUGG[ce].add((rel, partie, page, e.get('index')))
                SUGG_FICHIERS[ce].add(rel)
    for rg in d.get('regles', []):
        cr = resoudre(rg.get('cible') if rg.get('decision') == 'page' else rg.get('cible_hors'), partie)
        if cr:
            REELS.append({'ecran': cr, 'fichier': rel, 'partie': partie, 'page': 'règle « %s »' % rg.get('cle', ''),
                          'index': '', 'libelle': (rg.get('cle', '').rsplit('|', 1)[-1]), 'sorte': 'règle du menu'})
    cm = resoudre(d.get('commencer'), partie)
    if cm:
        REELS.append({'ecran': cm, 'fichier': rel, 'partie': partie, 'page': '(page d\'entrée de la partie)',
                      'index': '', 'libelle': '', 'sorte': 'entrée de la partie'})

with open(MOTEUR_RACINE + '_reliure.json', encoding='utf-8') as f:
    reliure = json.load(f)
for partie, pages in reliure.get('liens', {}).items():
    for page, idx in pages.items():
        if ECRAN_DE.get((partie, page)):
            continue
        for index, v in idx.items():
            ce = resoudre(v, partie)
            if ce:
                REELS.append({'ecran': ce, 'fichier': '_reliure.json', 'partie': partie, 'page': page, 'index': index,
                              'libelle': '', 'sorte': 'menu relié entre parties'})

# libellés des boutons de _reliure.json, lus dans l'inventaire de leur partie
LIBELLES = {}
for fi in sorted(glob.glob(MOTEUR + '*/inventaire.json')) + sorted(glob.glob(MOTEUR + '*/liens-entre-parties.json')) + \
        sorted(glob.glob(MOTEUR + '*/w20.json')):
    partie = fi[len(MOTEUR):].split('/', 1)[0]
    rel = os.path.relpath(fi, MOTEUR_RACINE)
    with open(fi, encoding='utf-8') as f:
        brut = f.read()
    d = json.loads(brut)

    def cb(k, v, porteur, partie=partie, rel=rel):
        if isinstance(porteur, dict) and porteur.get('page') is not None and porteur.get('libelle'):
            LIBELLES.setdefault((partie, porteur.get('page'), str(porteur.get('index'))), porteur.get('libelle'))
        if k in ('page', 'commencer'):
            return
        ce = resoudre(v, partie)
        if ce and isinstance(porteur, dict) and not ECRAN_DE.get((partie, porteur.get('page'))):
            SUGG[ce].add((rel, partie, porteur.get('page'), porteur.get('index')))
            SUGG_FICHIERS[ce].add(rel)

    def parcourir(x, cb, parent=None):
        if isinstance(x, dict):
            for k, v in x.items():
                if isinstance(v, str):
                    cb(k, v, x)
                else:
                    parcourir(v, cb, x)
        elif isinstance(x, list):
            for v in x:
                if isinstance(v, str):
                    cb('liste', v, parent)
                else:
                    parcourir(v, cb, parent)
    parcourir(d, cb)
with open(MOTEUR + '_global.json', encoding='utf-8') as f:
    glob_d = json.load(f)
# parties/_global.json : index de toutes les pages (« partie:page » → titre, compte, choix d'onglets) ; une page
# retirée y a sa propre entrée, qui s'ôte avec elle ; ce n'est pas un lien.
GLOBAL_PROPRES = sorted({resoudre(cle, '') for cle in glob_d if resoudre(cle, '')})
for r in REELS:
    if not r['libelle']:
        r['libelle'] = LIBELLES.get((r['partie'], r['page'], str(r['index'])), '')

# dédoublonnage : un bouton (partie, page, index) vers un écran retiré ne compte qu'une fois
vus = set()
REELS_D = []
for r in REELS:
    k = (r['ecran'], r['partie'], r['page'], str(r['index']))
    if k in vus:
        continue
    vus.add(k)
    REELS_D.append(r)


def cible_du_lien(ecran, libelle, partie, page):
    """Cible d'un lien qui mène à un écran retiré : « Modifier » s'ôte avec le bloc, « Continuer » et « Retour »
    prennent la cible du bouton de même libellé de la page retirée, sinon la cible de l'écran."""
    t_def, r_def = cible(ecran)
    lib = (libelle or '').strip()
    if lib == 'Modifier' and ecran.rsplit('/', 1)[1].startswith(('A-creation-etape-3', 'L2-lien-vente')):
        return '', 'le bloc « Votre vente » du récapitulatif disparaît avec l\'étape : « Modifier » s\'ôte'
    if lib in ('Continuer', 'Retour', 'Précédent', 'Suivant') and lib in PROPRES.get(ecran, {}):
        p_c, n_c = PROPRES[ecran][lib].split(':', 1)
        if (p_c, n_c) == (partie, page) or ECRAN_DE.get((p_c, n_c)):
            return '', '« %s » de la page retirée mène à la page qui porte le lien : le bouton s\'ôte' % lib
        return p_c + ':' + n_c, '« %s » de la page retirée mène là : même étape suivante ou précédente' % lib
    if t_def:
        p_t, n_t = partie_et_nom(t_def)
        if (p_t, n_t) == (partie, page):
            return '', 'la cible serait la page qui porte le lien : le bouton s\'ôte avec le redessin de la page'
        return p_t + ':' + n_t, r_def
    return '', r_def


# ------------------------------------------------------------------ vagues des pages qui portent un lien
vague_de = {}
with open(EV + 'recouvrements.tsv', encoding='utf-8') as f:
    for r in csv.DictReader(f, delimiter='\t'):
        vague_de[r['page_vivante']] = r['vague']
        for x in (r['variantes_a_corriger'] or '').split(' ; '):
            if x:
                vague_de[x] = r['vague']

lignes = []
porteuses = collections.OrderedDict()
for c, info in RETIREES.items():
    t, r = cible(c)
    note = ''
    if info['depart']:
        note = 'copie depart-* : jamais touchée ; le lot la compte dans ses retraits (questions.md Q3)'
    if info.get('non_citee'):
        note = 'variante non citée par le lot, se retire avec l\'écran (questions.md Q18)'
    if not liens.get(c):
        lignes.append([c, ', '.join(info['lots']), original(c), 'aucun lien dans la maquette', '', '', '', '',
                       t, r, note])
    for src, attr in liens.get(c, []):
        nom_src = src.rsplit('/', 1)[1]
        if nom_src == 'index.html':
            t_l, r_l = '', 'entrée de l\'index du module : elle s\'ôte avec la page (cible de l\'écran : %s)' % (
                t or 'aucune')
        else:
            t_l, r_l = t, r
        lignes.append([c, ', '.join(info['lots']), original(c), 'maquette', src, '', attr, '', t_l, r_l, note])
        if src not in RETIREES and not est_depart(src):
            porteuses.setdefault(src, set()).add(c)

lots_ecran = collections.defaultdict(set)
for c, info in RETIREES.items():
    lots_ecran[original(c)].update(info['lots'])
for rr in sorted(REELS_D, key=lambda x: (x['ecran'], x['fichier'], x['partie'], str(x['page']), str(x['index']))):
    t_l, r_l = cible_du_lien(rr['ecran'], rr['libelle'], rr['partie'], rr['page'])
    lignes.append([rr['ecran'], ', '.join(sorted(lots_ecran[rr['ecran']])), rr['ecran'],
                   'maquette cliquable (%s)' % rr['sorte'], rr['fichier'], '%s:%s' % (rr['partie'], rr['page']),
                   str(rr['index']), rr['libelle'], t_l, r_l, ''])
for e in ECRANS:
    if SUGG.get(e):
        lignes.append([e, ', '.join(sorted(lots_ecran[e])), e, 'maquette cliquable (suggestions)',
                       ' ; '.join(sorted(SUGG_FICHIERS[e])), '%d boutons distincts' % len(SUGG[e]), '', '',
                       '', 'listes de candidats, pas des liens : la prochaine reliure choisit un autre candidat '
                       '(questions.md Q12)', ''])
for e in GLOBAL_PROPRES:
    lignes.append([e, ', '.join(sorted(lots_ecran[e])), e, 'maquette cliquable (index des pages)',
                   'parties/_global.json', '', '', '', '', 'entrée propre de l\'écran dans l\'index des pages : '
                   's\'ôte avec lui', ''])

with open(EV + 'pages-retirees.tsv', 'w', encoding='utf-8', newline='') as f:
    w = csv.writer(f, delimiter='\t', lineterminator='\n')
    w.writerow(['page_retiree', 'lots', 'ecran_original', 'ou_est_le_lien', 'fichier_ou_page_qui_y_mene',
                'page_du_bouton', 'index_ou_attribut', 'libelle', 'cible_proposee', 'raison_de_la_cible', 'note'])
    w.writerows(lignes)
with open(EV + 'pages-retirees-pages-a-corriger.tsv', 'w', encoding='utf-8', newline='') as f:
    w = csv.writer(f, delimiter='\t', lineterminator='\n')
    w.writerow(['page_qui_porte_le_lien', 'pages_retirees_visees', 'vague_ou_hors_des_lots'])
    for src, cs in porteuses.items():
        w.writerow([src, ' ; '.join(sorted(cs)), vague_de.get(src, 'hors des lots')])

par_lot = collections.Counter()
for c, info in RETIREES.items():
    for l in info['lots']:
        par_lot[l] += 1
hors = [s for s in porteuses if s not in vague_de]
reels_par_ecran = collections.Counter(r['ecran'] for r in REELS_D)
reels_par_sorte = collections.Counter(r['sorte'] for r in REELS_D)
ote = sum(1 for r in REELS_D if not cible_du_lien(r['ecran'], r['libelle'], r['partie'], r['page'])[0])
with open(EV + 'pages-retirees.md', 'w', encoding='utf-8') as f:
    f.write('# Pages à retirer et liens qui y mènent\n\n')
    f.write('Script : `ecrans-vagues/outils/pages_retirees.py`. Arbre 9e5a6807 (attributs href, src, data-href '
            'résolus depuis la page qui les porte) et maquette cliquable : liens réels dans '
            '`parties/*/decisions.json` (éléments « page » et « hors », règles du menu, page d\'entrée) et '
            '`_reliure.json` (menus reliés entre parties) ; suggestions (listes de candidats de '
            '`inventaire.json`, `liens-entre-parties.json`, `w20.json`, `candidats_hors`, `parties/_global.json`) '
            'comptées à part. Un écran et ses copies (1c, 1d, remises) comptent pour un ; un bouton (partie, page, '
            'index) compte pour un. Détail : `pages-retirees.tsv` (une ligne par lien, avec sa cible) ; pages qui '
            'portent un lien : `pages-retirees-pages-a-corriger.tsv`.\n\n')
    f.write('- Pages retirées : %d, soit %d écrans distincts (%s) ; dont %d citées par les lots et %d variantes '
            'non citées, qui se retirent avec leur écran (questions.md Q18).\n' % (
                len(RETIREES), len(ECRANS), ', '.join('%s %d' % kv for kv in sorted(par_lot.items())),
                len(CITEES), len([c for c in RETIREES if RETIREES[c].get('non_citee')])))
    f.write('- Liens dans les pages de la maquette : %d, tous dans l\'index d\'un module ; portés par %d pages '
            '(hors pages retirées et copies depart-*), dont %d hors de tous les lots (l\'entrée s\'ôte avec la '
            'vague de la page retirée).\n' % (sum(len(v) for v in liens.values()), len(porteuses), len(hors)))
    f.write('- Boutons de la maquette cliquable qui mènent à un écran retiré (liens réels) : %d (%s), dont %d '
            'dont le bouton s\'ôte et %d qui changent de cible.\n' % (
                len(REELS_D), ', '.join('%s %d' % kv for kv in sorted(reels_par_sorte.items())), ote,
                len(REELS_D) - ote))
    f.write('- Suggestions (listes de candidats) qui nomment un écran retiré : %d boutons distincts, pour %d '
            'écrans.\n' % (sum(len(v) for v in SUGG.values()), len([e for e in ECRANS if SUGG.get(e)])))
    f.write('- `parties/_global.json` (index des pages) : %d écrans retirés y ont leur propre entrée, qui s\'ôte '
            'avec eux ; aucun lien.\n\n' % len(GLOBAL_PROPRES))
    f.write('Cible d\'un lien de la maquette cliquable : « Modifier » du bloc retiré s\'ôte ; « Continuer » et '
            '« Retour » prennent la cible du bouton de même libellé de la page retirée (l\'étape suivante ou '
            'précédente) ; sinon la cible de l\'écran ; une cible qui serait la page du bouton elle-même ôte le '
            'bouton. Les cibles de W30 lot 2 se choisissent en vague C, hors « Nouveau dossier » (« Inviter un '
            'client », d\'après son relevé).\n\n')
    f.write('| Écran retiré | Lots | Cible de l\'écran | Liens maquette | Liens réels de la maquette cliquable | '
            'Suggestions |\n|---|---|---|---|---|---|\n')
    for e in ECRANS:
        t, r = cible(e)
        nl = sum(len(liens.get(c, [])) for c in RETIREES if original(c) == e)
        dep = [c for c in RETIREES if original(c) == e and RETIREES[c]['depart']]
        f.write('| `%s`%s | %s | %s | %d | %d | %d |\n' % (
            e, ' (et %d copie(s) depart-*, jamais touchées)' % len(dep) if dep else '',
            ', '.join(sorted(lots_ecran[e])), '`%s`' % t if t else 'aucune (%s)' % r, nl,
            reels_par_ecran.get(e, 0), len(SUGG.get(e, ()))))
    f.write('\n## Pages hors des lots qui portent un lien vers une page retirée\n\n')
    for s_ in hors:
        f.write('- `%s` → %s\n' % (s_, ', '.join('`%s`' % x for x in sorted(porteuses[s_]))))
    if not hors:
        f.write('Aucune.\n')
print('retirees', len(RETIREES), 'ecrans', len(ECRANS), dict(par_lot), 'liens', sum(len(v) for v in liens.values()),
      'porteuses', len(porteuses), 'hors', len(hors), 'reels', len(REELS_D), dict(reels_par_sorte), 'otes', ote,
      'suggestions', sum(len(v) for v in SUGG.values()))
