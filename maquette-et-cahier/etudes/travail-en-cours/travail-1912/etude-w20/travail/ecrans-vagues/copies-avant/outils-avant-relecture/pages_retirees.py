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
    # W30 lot 2 : page la plus proche par le nom dans le même dossier, qui n'est pas retirée (à confirmer)
    stem = b[:-5]
    meilleurs = []
    for f in FICHIERS:
        if not f.startswith(d + '/') or not f.endswith('.html') or f in RETIREES or est_depart(f):
            continue
        s2 = f.split('/', 1)[1][:-5]
        k = 0
        while k < min(len(s2), len(stem)) and s2[k] == stem[k]:
            k += 1
        meilleurs.append((k, -len(s2), f))
    meilleurs.sort(reverse=True)
    if meilleurs and meilleurs[0][0] >= 6:
        return meilleurs[0][2], 'page la plus proche par le nom dans le même dossier, proposée par le script, à ' \
                                'confirmer quand la vague C se dessine'
    return '', 'aucune page proche : le lien s\'ôte'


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


def partie_et_nom(c):
    o = original(c)
    d, b = o.split('/', 1)
    p = d[len('images-module-'):] if d.startswith('images-module-') else d
    return p, b[:-5]


moteur = collections.defaultdict(list)  # retirée -> [(fichier, liens, éléments propres, détail)]
moteur_sources = collections.defaultdict(set)  # retirée -> {(partie, page, index)} des boutons qui y mènent
fichiers_moteur = sorted(glob.glob(MOTEUR + '*/*.json'))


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


CLES = {}
for c in RETIREES:
    p, nom = partie_et_nom(c)
    CLES.setdefault(nom, []).append((p, c))
for fm in fichiers_moteur:
    with open(fm, encoding='utf-8') as f:
        brut = f.read()
    if not any(nom in brut for nom in CLES):
        continue
    partie = fm[len(MOTEUR):].split('/', 1)[0]
    d = json.loads(brut)
    compte_l = collections.Counter()
    compte_p = collections.Counter()
    exemples = collections.defaultdict(list)

    def cb(k, v, porteur):
        nom_v = v.split(':', 1)[1] if ':' in v else v
        p_v = v.split(':', 1)[0] if ':' in v else partie
        for p, c in CLES.get(nom_v, []):
            if p_v != p:
                continue
            if k == 'page' or k == 'commencer':
                compte_p[c] += 1
            else:
                compte_l[c] += 1
                if isinstance(porteur, dict) and porteur.get('page') is not None:
                    moteur_sources[c].add((partie, porteur.get('page'), porteur.get('index')))
                    if len(exemples[c]) < 6:
                        exemples[c].append('%s « %s » (%s)' % (porteur.get('page'), porteur.get('libelle', ''), k))

    parcourir(d, cb)
    for c in set(compte_l) | set(compte_p):
        moteur[c].append((os.path.relpath(fm, MOTEUR), compte_l[c], compte_p[c], ' ; '.join(exemples[c])))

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
    base = [c, ', '.join(info['lots']), t, r, note]
    if not liens.get(c) and not moteur.get(c):
        lignes.append(base + ['', '', ''])
    for src, attr in liens.get(c, []):
        lignes.append(base + ['maquette', src, attr])
        if src not in RETIREES and not est_depart(src):
            porteuses.setdefault(src, set()).add(c)
    for fm, nl, np_, det in moteur.get(c, []):
        lignes.append(base + ['maquette cliquable', fm, '%d lien(s) vers la page ; %d élément(s) de la page '
                              'elle-même ; %s' % (nl, np_, det)])

with open(EV + 'pages-retirees.tsv', 'w', encoding='utf-8', newline='') as f:
    w = csv.writer(f, delimiter='\t', lineterminator='\n')
    w.writerow(['page_retiree', 'lots', 'cible_proposee', 'raison_de_la_cible', 'note', 'ou_est_le_lien',
                'page_ou_fichier_qui_y_mene', 'detail'])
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
with open(EV + 'pages-retirees.md', 'w', encoding='utf-8') as f:
    f.write('# Pages à retirer et liens qui y mènent\n\n')
    f.write('Script : `ecrans-vagues/outils/pages_retirees.py`. Arbre 9e5a6807 (attributs href, src, data-href '
            'résolus depuis la page qui les porte) et décisions de la maquette cliquable '
            '(`maquette-cliquable/moteur/parties/*/*.json`, valeur exacte du nom, ou « partie:nom »). Détail : '
            '`pages-retirees.tsv` ; pages qui portent un lien : `pages-retirees-pages-a-corriger.tsv`.\n\n')
    f.write('- Pages retirées : %d (%s).\n' % (len(RETIREES), ', '.join('%s %d' % kv for kv in sorted(par_lot.items()))))
    f.write('- Liens dans les pages de la maquette : %d, portés par %d pages (hors pages retirées et copies '
            'depart-*), dont %d hors de tous les lots (à corriger quand même, avec la vague de la page '
            'retirée).\n' % (sum(len(v) for v in liens.values()), len(porteuses), len(hors)))
    f.write('- Boutons de la maquette cliquable qui mènent à une page retirée (partie, page, index distincts ; '
            'décisions, liens entre parties, inventaire) : %d, dans %d fichiers.\n\n' % (
                sum(len(v) for v in moteur_sources.values()), len({x[0] for v in moteur.values() for x in v})))
    f.write('| Page retirée | Lots | Cible proposée | Liens maquette | Boutons de la maquette cliquable |\n'
            '|---|---|---|---|---|\n')
    for c, info in RETIREES.items():
        t, r = cible(c)
        f.write('| `%s`%s | %s | %s | %d | %d |\n' % (
            c, ' (depart-*, jamais touchée)' if info['depart'] else '', ', '.join(info['lots']),
            '`%s`' % t if t else 'aucune', len(liens.get(c, [])), len(moteur_sources.get(c, ()))))
    f.write('\n## Pages hors des lots qui portent un lien vers une page retirée\n\n')
    for s in hors:
        f.write('- `%s` → %s\n' % (s, ', '.join('`%s`' % x for x in sorted(porteuses[s]))))
    if not hors:
        f.write('Aucune.\n')
print('retirees', len(RETIREES), dict(par_lot), 'liens', sum(len(v) for v in liens.values()), 'porteuses',
      len(porteuses), 'hors', len(hors), 'boutons cliquable', sum(len(v) for v in moteur_sources.values()))
