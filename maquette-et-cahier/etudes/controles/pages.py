"""Pages suivies : la liste des pages que le code suivra, chacune avec son écran et sa partie, et chaque page écartée
avec sa raison et sa preuve. Écrit pages-suivies.json et pages-suivies.md.

Usage : python3 -I pages.py [--commit 4f55a495]

Ordre des décisions (une page n'a qu'une raison, la première qui vaut) :
 1. pas un écran : page sans la coque d'un écran ni d'une page publique, d'un e-mail ou d'un PDF (galeries `index.html`,
    pages de revue `page-de-revue/`), preuve : sa structure (ni `aside.annotation`, ni `data-sp`) et son titre ;
 2. version remplacée : seulement quand un LISEZMOI, PARTIES-ET-ECRANS.md ou une ligne de bande le dit (citation) ;
 3. écran venu de la maquette unique ou des images acceptées des modules 1 et 2, gardé tel quel, qui a sa page à part
    `images-module-1d/<dossier>-<nom>.html` : se contrôle par elle ;
 4. copie identique (même écran, bande ôtée) d'une autre page suivie : se contrôle comme sa source.
"""
import collections
import datetime
import hashlib
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import commun as c

COMMIT = c.commit_demande()
MU_DOSSIERS = {'images-module-1', 'images-module-2', 'images-module-2b', 'images-module-2c', 'images-module-2d', 'images-remises-p1-p2'}
PREFIXE_COPIE = re.compile(r'^(F\d+[a-z]?\.\d+[a-z]?)-(.+)$')


def partie_du_dossier(d):
    m = re.fullmatch(r'images-module-(\d+)[a-z]?(?:-exemples)?', d)
    if m:
        return int(m.group(1))
    if d == 'images-remises-p1-p2':
        return None
    return None


def lisezmoi_lignes():
    """{chemin: [lignes]} de tous les LISEZMOI des dossiers d'images, et de PARTIES-ET-ECRANS.md."""
    out = {}
    for f in c.lister_depot(r'^maquette-et-cahier/(en-cours/.*/LISEZMOI[^/]*\.md|PARTIES-ET-ECRANS\.md)$', COMMIT):
        out[f] = c.lire_texte_depot(f, COMMIT).split('\n')
    return out


def citer(lz, fichier, motif):
    """Première ligne d'un fichier qui suit le motif : « fichier l. N : texte »."""
    rx = re.compile(motif)
    for i, l in enumerate(lz.get(fichier, []), 1):
        if rx.search(l):
            return {'fichier': fichier, 'ligne': i, 'texte': l.strip()[:600]}
    return None


def ecrans_229():
    """Route (sans l'établissement) → (n°, titre, partie) des 229 écrans de PARTIES-ET-ECRANS.md."""
    t = c.lire_texte_depot('maquette-et-cahier/PARTIES-ET-ECRANS.md', COMMIT).split('\n')
    res = {}
    fin = next((i for i, l in enumerate(t) if l.startswith('## 2.')), len(t))
    for l in t[:fin]:
        m = re.match(r'^\| (\d{3}) \| ([^|]+) \| `([^`]+)` \| [^|]* \| (\d+) · ', l)
        if not m:
            continue
        try:
            r = json.loads(m.group(3))
        except Exception:
            continue
        r.pop('g', None)
        cle = json.dumps(r, sort_keys=True)
        res.setdefault(cle, (m.group(1), m.group(2).strip(), int(m.group(4))))
    return res


def route_active(v):
    for it in v.get('menu', []):
        if it.get('on') and it.get('r'):
            try:
                r = json.loads(it['r'])
            except Exception:
                return None
            r.pop('g', None)
            return json.dumps(r, sort_keys=True)
    return None


def main():
    rels = c.lister(COMMIT)
    contenus = c.lire_fichiers(rels, COMMIT)
    V = c.vues(COMMIT, rels)
    lz = lisezmoi_lignes()
    E229 = ecrans_229()
    h = {r: hashlib.sha1(c.ecran_html(t).encode()).hexdigest() for r, t in contenus.items()}
    sp = {r: (re.search(r'<body[^>]*data-sp="([^"]*)"', t) or [None, ''])[1] for r, t in contenus.items()}
    ann = {r: ('class="annotation' in t) for r, t in contenus.items()}
    S = set(rels)
    ecartees = {}

    def ecarter(r, raison, preuve, suivie=None):
        if r not in ecartees:
            ecartees[r] = {'page': r, 'raison': raison, 'preuve': preuve, 'se_controle_par': suivie}

    # 1. pas un écran
    for r in rels:
        b = r.split('/')[-1]
        if b == 'index.html' or '/page-de-revue/' in r:
            pr = 'galerie des images du dossier (`index.html`)' if b == 'index.html' else 'page de revue de l’éditeur (`page-de-revue/`)'
            ecarter(r, 'pas un écran', '%s ; titre « %s » ; ni bande d’annotation ni espace (`data-sp`) : %s' % (
                pr, V.get(r, {}).get('titre', ''), 'oui' if (not ann[r] and not sp[r]) else 'non'))
    # 2. versions remplacées
    l10 = citer(lz, 'maquette-et-cahier/en-cours/essai-factures-recues/LISEZMOI.md', r'N9\.3 et N9\.4 .*remplacées')
    for r in rels:
        d, b = (r.split('/', 1) + [''])[:2]
        if d == 'images-module-09' and re.match(r'N9\.[34]-', b) and l10:
            ecarter(r, 'version remplacée', l10, None)
    rem1 = citer(lz, 'maquette-et-cahier/en-cours/images-remises-p1-p2/LISEZMOI.md', r'^# Remise des écrans des parties 1 et 2')
    rem3 = citer(lz, 'maquette-et-cahier/en-cours/images-remises-p1-p2/LISEZMOI.md', r'Décision de l.éditeur du 13/12/2026')
    rem7 = citer(lz, 'maquette-et-cahier/en-cours/images-remises-p1-p2/LISEZMOI.md', r'44 écrans')
    rem19 = citer(lz, 'maquette-et-cahier/en-cours/images-remises-p1-p2/LISEZMOI.md', r'Sans règle : l.écran revient à la maquette')
    remises = {r.split('/')[-1] for r in rels if r.startswith('images-remises-p1-p2/')}
    for r in rels:
        d, b = (r.split('/', 1) + [''])[:2]
        if d in MU_DOSSIERS and d != 'images-remises-p1-p2' and b in remises:
            ecarter(r, 'version remplacée', {'citations': [x for x in (rem1, rem3, rem7, rem19) if x],
                                             'remplacee_par': 'images-remises-p1-p2/' + b}, 'images-remises-p1-p2/' + b)
        if d == 'images-module-1d':
            m = re.match(r'(images-module-(?:1|2|2b|2c|2d))-(.+)$', b)
            if m and m.group(2) in remises and ('images-module-1d/images-remises-p1-p2-' + m.group(2)) in S:
                ecarter(r, 'version remplacée', {'citations': [x for x in (rem1, rem3, rem7, rem19) if x],
                                                 'remplacee_par': 'images-module-1d/images-remises-p1-p2-' + m.group(2),
                                                 'pourquoi': 'page à part de %s/%s, version remplacée par images-remises-p1-p2/%s' % (m.group(1), m.group(2), m.group(2))},
                        'images-module-1d/images-remises-p1-p2-' + m.group(2))
    # Pages « -v2 » du module 2b : la ligne « remplacée par » proposée par l'étude U (plan U, point P-V2).
    # Tant qu'elle n'est pas écrite dans images-module-2b/LISEZMOI.md, rien ne change : les deux pages restent suivies.
    v2l = citer(lz, 'maquette-et-cahier/en-cours/images-module-2b/LISEZMOI.md',
                r'chaque écran « -v2 » de ce dossier remplace l.écran du même nom')
    if v2l:
        for r in rels:
            d, b = (r.split('/', 1) + [''])[:2]
            m = re.match(r'(.+)-v2\.html$', b)
            if d != 'images-module-2b' or not m:
                continue
            x = 'images-module-2/' + m.group(1) + '.html'
            if x in S and x not in ecartees:
                par = (ecartees[r]['se_controle_par'] or r) if r in ecartees else r
                ecarter(x, 'version remplacée', {'citations': [v2l], 'remplacee_par': par}, par)
    # Pages retirées (plan U, point P-TRF ; achats-et-stock.md l. 118) : une ligne d'un LISEZMOI qui commence par
    # « - Pages retirées » et nomme chaque page entre accents graves. Tant qu'elle n'est pas écrite, rien ne change.
    for f, lignes in lz.items():
        for i, l in enumerate(lignes, 1):
            if not l.startswith('- Pages retirées'):
                continue
            dossier = f.split('/')[-2]
            for nom in re.findall(r'`([^`/]+\.html)`', l):
                x = dossier + '/' + nom
                if x in S:
                    ecarter(x, 'version remplacée', {'citations': [{'fichier': f, 'ligne': i, 'texte': l.strip()[:600]}],
                                                     'remplacee_par': None, 'pourquoi': 'page retirée, sans écran qui la remplace'}, None)
    c103 = citer(lz, 'maquette-et-cahier/en-cours/images-module-1c/LISEZMOI.md', r'copies périmées de leur page corrigée')
    # 3. pages à part de 1d
    for r in rels:
        d, b = (r.split('/', 1) + [''])[:2]
        if d in ('images-module-1c', 'images-module-1d') or '/' in b or not d.startswith('images-'):
            continue
        pa = 'images-module-1d/%s-%s' % (d, b)
        if pa not in S:
            continue
        origine_mu = (b.startswith('E') or d in MU_DOSSIERS) and sp[r] != 'cab'
        if origine_mu:
            ecarter(r, 'page à part', {'regle': 'nouveau-piliqi.md, « Zéro erreur » : un écran venu de la maquette unique, gardé tel quel, se vérifie par sa page à part (images-module-1d/), que le code suit',
                                       'page_a_part': pa, 'ecran_identique': h[pa] == h[r],
                                       'pourquoi': ('page « E » (ajout à un écran existant de la maquette unique)' if b.startswith('E') else 'image acceptée des modules 1 et 2 (%s)' % d)}, pa)
    # 4. copies identiques, parmi les pages qui restent
    reste = [r for r in rels if r not in ecartees]
    groupes = collections.defaultdict(list)
    for r in reste:
        groupes[h[r]].append(r)

    def rang_source(r):
        d, b = (r.split('/', 1) + [''])[:2]
        if d == 'images-module-1d':
            m = re.match(r'(images-(?:module|remises)-[0-9a-z]+(?:-exemples|-p1-p2)?)-([A-Z].*)$', b)
            if m and (m.group(2).startswith('E') or m.group(1) in MU_DOSSIERS):
                return (0, r)
            return (3, r)
        if d == 'images-module-1c':
            return (4, r)
        if PREFIXE_COPIE.match(b):
            return (2, r)
        return (1, r)

    liste_groupes = []
    for hh, membres in groupes.items():
        if len(membres) < 2:
            continue
        membres = sorted(membres, key=rang_source)
        src = membres[0]
        for m in membres[1:]:
            ecarter(m, 'copie identique', {'source': src, 'empreinte_ecran': hh[:12], 'pourquoi': 'même écran octet pour octet, bande, titre et description ôtés'}, src)
        liste_groupes.append({'source': src, 'copies': membres[1:]})
    # 1c : copies non identiques, périmées (LISEZMOI de 1c, l. 103)
    for r in rels:
        if r.startswith('images-module-1c/') and r not in ecartees and c103:
            b = r.split('/')[-1]
            m = re.match(r'(images-(?:module|remises)-[0-9a-z]+(?:-exemples|-p1-p2)?)-([A-Z].*)$', b)
            src = None
            if m:
                cand = ['images-module-1d/' + b, m.group(1) + '/' + m.group(2)]
                for x in cand:
                    if x in S:
                        src = ecartees[x]['se_controle_par'] if x in ecartees and ecartees[x]['se_controle_par'] else x
                        break
            ecarter(r, 'version remplacée', {'citations': [c103], 'source': src,
                                             'pourquoi': 'copie de 1c non identique à sa source corrigée : copie périmée'}, src)
    # pages suivies
    suivies = []
    for r in rels:
        if r in ecartees:
            continue
        v = V.get(r, {})
        d, b = (r.split('/', 1) + [''])[:2]
        dossier_src = d
        nom = b
        if d in ('images-module-1c', 'images-module-1d'):
            m = re.match(r'(images-(?:module|remises)-[0-9a-z]+(?:-exemples|-p1-p2)?)-([A-Z].*)$', b)
            if m:
                dossier_src, nom = m.group(1), m.group(2)
        partie = partie_du_dossier(dossier_src)
        ra = route_active(v)
        e = E229.get(ra) if ra else None
        if partie is None and e:
            partie = e[2]
        if partie is None and dossier_src == 'images-remises-p1-p2':
            partie = 1 if re.match(r'(A|B|C\d)-', nom) else 2
        if partie is None:
            partie = 1
        rep = re.match(r'^([A-Z]+[0-9]*(?:\.[0-9]+[a-z]?)?)', nom)
        compte = v.get('compte') or {}
        suivies.append({'page': r, 'partie': partie,
                        'ecran': {'titre': v.get('titre', ''), 'repere': rep.group(1) if rep else '',
                                  'numero_229': e[0] if e else None, 'titre_229': e[1] if e else None, 'partie_229': e[2] if e else None},
                        'espace': v.get('espace') or sp[r], 'compte': (compte.get('nom', '') + ' · ' + compte.get('role', '')).strip(' ·')})
    # candidats sans preuve : versions « -v2 » dont la v1 reste suivie
    noms = collections.defaultdict(list)
    for r in rels:
        noms[r.split('/')[-1]].append(r)
    candidats = []
    for r in rels:
        b = r.split('/')[-1]
        m = re.match(r'(.+)-v(\d)\.html$', b)
        if not m:
            continue
        v1 = m.group(1) + '.html'
        for x in noms.get(v1, []):
            if x not in ecartees:
                candidats.append({'page': x, 'pourquoi': 'une version « -v%s » existe (%s) ; aucun LISEZMOI, ni PARTIES-ET-ECRANS.md, ni ligne de bande ne dit que celle-ci est remplacée : elle reste suivie' % (m.group(2), r)})
    res = {'commit': COMMIT or 'dossier de travail', 'genere_le': datetime.date.today().isoformat(),
           'nombre_pages': len(rels), 'nombre_suivies': len(suivies), 'nombre_ecartees': len(ecartees),
           'ecartees_par_raison': dict(collections.Counter(x['raison'] for x in ecartees.values())),
           'suivies': suivies, 'ecartees': sorted(ecartees.values(), key=lambda x: (x['raison'], x['page'])),
           'groupes_de_copies': sorted(liste_groupes, key=lambda g: g['source']), 'candidats_sans_preuve': candidats}
    c.ecrire_json(os.path.join(c.ICI, 'pages-suivies.json'), res)
    ecrire_md(res)
    print(json.dumps({k: res[k] for k in ('commit', 'nombre_pages', 'nombre_suivies', 'nombre_ecartees', 'ecartees_par_raison')}, ensure_ascii=False))
    print('candidats sans preuve :', len(candidats))


def ecrire_md(res):
    L = ['# Pages suivies', '',
         'Écrit par `pages.py` (commit `%s`, %s). Une page suivie est une page que le code suivra : tous les contrôles portent sur elles, et sur elles seules ; '
         'une page écartée se contrôle par la page qui la remplace, par sa page à part ou par sa source.' % (res['commit'], res['genere_le']), '',
         '- Pages lues : %d (hors `depart-*`, `essai-factures-recues/`, `__pycache__` et `site-public/`).' % res['nombre_pages'],
         '- Pages suivies : **%d**.' % res['nombre_suivies'],
         '- Pages écartées : **%d** : %s.' % (res['nombre_ecartees'], ' ; '.join('%s %d' % (k, v) for k, v in sorted(res['ecartees_par_raison'].items()))), '',
         '## Règles de l’écart', '',
         '1. **Pas un écran** : galeries `index.html` et pages de revue `page-de-revue/` (ni bande, ni espace, ni coque d’écran). Les pages des factures reçues de `images-module-09-exemples/` (X9.x) ont la coque complète de l’établissement : ce sont les écrans « Facture reçue » et « Charge », qui montrent la pièce du fournisseur dans l’écran ; elles sont suivies, pièce comprise (aucune page de ce commit n’est une pièce de fournisseur seule).',
         '2. **Version remplacée** : seulement avec une phrase d’un LISEZMOI, de PARTIES-ET-ECRANS.md ou d’une ligne de bande, citée.',
         '3. **Page à part** : un écran de la maquette unique ou des images acceptées des modules 1 et 2 (page « E », ou dossier `images-module-1`, `-2`, `-2b`, `-2c`, `-2d`, `images-remises-p1-p2`), hors l’espace du cabinet, qui a sa page à part `images-module-1d/<dossier>-<nom>.html` : se contrôle par elle (`nouveau-piliqi.md`, « Zéro erreur »).',
         '4. **Copie identique** : même écran que sa source, octet pour octet, une fois la bande, le titre et la description ôtés ; la source est, dans l’ordre, la page à part de 1d d’un écran de la maquette unique, une page hors 1c et 1d sans préfixe de copie (`F17.12-`, `F26.22-`…), une page à préfixe de copie, une page de 1d, une page de 1c.', '']
    par = collections.Counter(x['partie'] for x in res['suivies'])
    L += ['## Pages suivies par partie', '', '| Partie | Pages |', '|---:|---:|']
    L += ['| %d | %d |' % (k, par[k]) for k in sorted(par)]
    L += ['', '## Pages écartées', '']
    for raison in sorted({x['raison'] for x in res['ecartees']}):
        xs = [x for x in res['ecartees'] if x['raison'] == raison]
        L += ['### %s (%d)' % (raison.capitalize(), len(xs)), '']
        if raison == 'version remplacée':
            cits = collections.defaultdict(list)
            for x in xs:
                p = x['preuve']
                if isinstance(p, dict) and 'citations' in p:
                    k = ' ; '.join('`%s` l. %d : « %s »' % (q['fichier'].replace('maquette-et-cahier/', ''), q['ligne'], q['texte'][:260]) for q in p['citations'])
                    if p.get('pourquoi'):
                        k = p['pourquoi'].split(' : ')[0] if 'copie' in p['pourquoi'] else k
                        k = '%s ; preuve : %s' % (p['pourquoi'] if ('copie' in p['pourquoi'] or 'retirée' in p['pourquoi']) else 'page à part d’une version remplacée', ' ; '.join('`%s` l. %d' % (q['fichier'].replace('maquette-et-cahier/', ''), q['ligne']) for q in p['citations']))
                else:
                    k = '`%s` l. %d : « %s »' % (p['fichier'].replace('maquette-et-cahier/', ''), p['ligne'], p['texte'][:260])
                cits[k].append(x)
            for k, ys in cits.items():
                L += ['- Preuve : %s' % k, '']
                L += ['  - `%s`%s' % (y['page'], (' → `%s`' % y['se_controle_par']) if y['se_controle_par'] else '') for y in ys]
                L += ['']
        elif raison == 'copie identique':
            L += ['Groupes (source, puis ses copies) : %d groupes.' % len(res['groupes_de_copies']), '']
            for g in res['groupes_de_copies']:
                L += ['- `%s` : %s' % (g['source'], ', '.join('`%s`' % x for x in g['copies']))]
            L += ['']
        elif raison == 'page à part':
            L += ['Règle : `nouveau-piliqi.md`, « Zéro erreur » (« un écran venu de la maquette unique, gardé tel quel, se vérifie par sa page à part (`images-module-1d/`), que le code suit »). Preuve : la page à part existe au commit.', '']
            L += ['- `%s` → `%s`%s' % (x['page'], x['se_controle_par'], ' (écran identique)' if x['preuve'].get('ecran_identique') else '') for x in xs]
            L += ['']
        else:
            L += ['- `%s` : %s' % (x['page'], x['preuve']) for x in xs]
            L += ['']
    L += ['## Candidats sans preuve (restent suivis)', '']
    L += ['- `%s` : %s' % (x['page'], x['pourquoi']) for x in res['candidats_sans_preuve']] or ['- aucun']
    L += ['', '## Liste des pages suivies', '', '| Page | Partie | Écran | N° des 229 | Compte |', '|---|---:|---|---|---|']
    for x in res['suivies']:
        e = x['ecran']
        L.append('| `%s` | %d | %s%s | %s | %s |' % (x['page'], x['partie'], (e['repere'] + ' · ') if e['repere'] else '', e['titre'].replace('|', '/'),
                                                  ('%s %s' % (e['numero_229'], e['titre_229'])) if e['numero_229'] else '—', x['compte'].replace('|', '/')))
    with open(os.path.join(c.ICI, 'pages-suivies.md'), 'w', encoding='utf-8') as f:
        f.write('\n'.join(L) + '\n')


if __name__ == '__main__':
    main()
