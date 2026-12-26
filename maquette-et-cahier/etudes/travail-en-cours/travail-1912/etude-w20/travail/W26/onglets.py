"""W26a : remet « Paie et DSN », « Juridique » et « Conseil et IS » dans la barre d'onglets du dossier de chaque membre
(missions-du-cabinet.md l. 15) et corrige les lignes de bande qui disaient un de ces onglets caché ou retiré.

  python3 -I onglets.py --essai   n'écrit rien : liste, page par page, les onglets à insérer, les lignes de bande
                                  à remplacer et le décalage des éléments de la maquette cliquable
  python3 -I onglets.py           écrit les pages (copie « avant » gardée dans avant/<dossier>/<page>.html, jamais
                                  écrasée), puis decalages.json et o-onglets.txt

Ne touche que les barres du cabinet hors BNC (ni miroir, ni « Recettes et dépenses »), hors pages depart-*, hors index.html.
Le balisage inséré est celui des pages qui ont déjà les trois onglets : <button class="filtre">X</button> dans une
div.filtres, <button class="tab" data-a="go" data-r='{"v":"dos","d":"NNNN","t":"paie|juridique|conseil"}'>X</button>
dans une nav.tabs (d repris du « Contrôles » de la même barre). Rien d'autre de la barre ne change.
"""
import json, os, re, sys, collections, shutil
ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
import barres as B
import bandes as Bd
import matrice as M

R = '/tmp/claude-0/s/776445562285/scratchpad'
MOT = R + '/maquette-cliquable/moteur/parties'
# W26_SORTIE : autre dossier pour les copies « avant », decalages.json et o-onglets.txt (essai sur une copie)
SORTIE = os.environ.get('W26_SORTIE') or ICI
AVANT = os.path.join(SORTIE, 'avant')
TROIS = ['Paie et DSN', 'Juridique', 'Conseil et IS']
CLE_T = {'Paie et DSN': 'paie', 'Juridique': 'juridique', 'Conseil et IS': 'conseil'}
# ordre de la barre du modèle ; « Comptabilité » tient la place de « Comptes », « Ventes et achats » et
# « Stock et occasions » peuvent manquer : seuls les trois onglets s'insèrent
ORDRE = ['Synthèse', 'Fiche', 'Pièces', 'Ventes et achats', 'Charges', 'Banque', 'Écritures', 'Comptes', 'Comptabilité',
         'TVA', 'Stock et occasions', 'Contrôles', 'Paie et DSN', 'Juridique', 'Conseil et IS', 'Mission', 'Échanges']
MODELE_FILTRE = '<button class="filtre">%s</button>'
ROLE_TXT = {'Signataire': 'signataire', 'Chef de mission': 'chef de mission', 'Collaboratrice comptable': 'collaboratrice comptable',
            'Assistante': 'assistante', 'Gestionnaire de paie': 'gestionnaire de paie', 'Juriste': 'juriste', 'Consultation': 'en consultation'}


def norm(l):
    return re.sub(r'\d+$', '', l).strip()


def lire(p):
    with open(p, encoding='utf-8', newline='') as f:
        return f.read()


def ecrire(p, s):
    with open(p, 'w', encoding='utf-8', newline='') as f:
        f.write(s)


def cibles():
    """Pages à traiter : barre du cabinet hors BNC, hors depart-*, hors miroir."""
    ctx = json.load(open(os.path.join(ICI, 'ctx.json')))
    return [x for x in ctx if x['barre'] == 'cabinet' and not x['depart']]


def matrice():
    f = os.path.join(ICI, 'matrice.json')
    m = json.load(open(f))
    par_cle = collections.defaultdict(dict)
    for c in m['cellules']:
        par_cle[(c['compte'], tuple(c['roles']), c['dossier'])][c['onglet']] = c
    return par_cle


def insertions(src, b):
    """[(position, texte, libellé, libellé précédent)] des onglets manquants de la barre b, dans l'ordre du document."""
    labs = [norm(x) for x in b['labs']]
    manque = [t for t in TROIS if t not in labs]
    if not manque:
        return []
    if 'Contrôles' not in labs or 'Mission' not in labs:
        raise ValueError('barre sans « Contrôles » ou sans « Mission » : %s' % labs)
    items = b['items']
    present = {norm(it['lab']): it for it in items}
    out = []
    for t in manque:
        k = ORDRE.index(t)
        prec = next(p for p in reversed(ORDRE[:k]) if p in present or p in [m for m in manque if ORDRE.index(m) < k])
        # le texte inséré
        if b['tag'] == 'nav':
            ctl = present['Contrôles']
            st = src[ctl['start']:ctl['end']]
            stag = re.match(r'<button\b[^>]*>', st).group(0)
            if '"t":"ctrl"' not in stag or 'aria-current' in stag or ' on"' in stag:
                raise ValueError('nav : « Contrôles » inattendu : %s' % stag)
            txt = stag.replace('"t":"ctrl"', '"t":"%s"' % CLE_T[t]) + t + '</button>'
        else:
            txt = MODELE_FILTRE % t
        out.append((t, prec, txt))
    # positions : après l'élément précédent présent ; deux onglets qui suivent le même élément se suivent
    res = []
    for t, prec, txt in out:
        p = prec
        while p not in present:
            p = next(q for q in reversed(ORDRE[:ORDRE.index(p)]) if q in present or q in [m for m, _, _ in out])
            if p in present:
                break
        res.append((present[p]['end'], txt, t, p))
    # plusieurs insertions au même endroit : dans l'ordre de ORDRE
    res.sort(key=lambda r: (r[0], ORDRE.index(r[2])))
    return res


def description_compte(x):
    pers = M.personne(x['compte'])
    roles, _ = M.roles_de(x)
    proprio = pers == 'Claire D.'
    if roles:
        r = ' et '.join(ROLE_TXT.get(z, z.lower()) for z in roles)
        return '%s, %s%s' % (pers, 'propriétaire du cabinet, ' if proprio else '', r)
    return '%s, propriétaire du cabinet, sans rôle dans ce dossier' % pers


def phrase_issues(cells):
    grp = collections.OrderedDict()
    for o in TROIS:
        c = cells.get(o)
        if c is None:
            continue
        i = c['issue']
        if i == 'contenu' and 'doute' in c['raison']:
            # aucune règle ni donnée ne dit si la lettre de mission prévoit la mission (question QW26a-2)
            k = 'mène à la page de la mission|mènent à la page de la mission'
        elif i == 'contenu':
            k = 's’ouvre|s’ouvrent'
        elif i == 'refus-role':
            k = 'dit seulement « Cette page n’est pas ouverte à votre compte. »|disent seulement « Cette page n’est pas ouverte à votre compte. »'
        elif i == 'proprietaire' and o == 'Paie et DSN':
            k = 'ne montre que les totaux du mois et l’état des DSN|'
        elif i == 'proprietaire':
            k = 'se lit sans aucun geste|se lisent sans aucun geste'
        elif i == 'mission-non-prevue':
            k = 'dit que la lettre de mission ne le prévoit pas|disent que la lettre de mission ne les prévoit pas'
        elif i == 'partage-refuse':
            k = 'dit que le client ne le partage pas|disent que le client ne les partage pas'
        elif i == 'lien-termine':
            k = 'dit que le lien avec le client a pris fin|disent que le lien avec le client a pris fin'
        else:
            k = 's’ouvre|s’ouvrent'
        grp.setdefault(k, []).append(o)
    parts = []
    for k, os_ in grp.items():
        sing, plur = k.split('|')
        noms = ['« %s »' % o for o in os_]
        sujet = noms[0] if len(noms) == 1 else ', '.join(noms[:-1]) + ' et ' + noms[-1]
        parts.append('%s %s' % (sujet, sing if len(noms) == 1 or not plur else plur))
    return ' ; '.join(parts)


def ligne_bande(x, labs_apres, cells):
    d = M.num(x['dossier'])
    return ('<li><b>Changé</b> · Barre des onglets du dossier %s, vue par %s : « Paie et DSN », « Juridique » et « Conseil et IS » '
            'y sont pour chaque membre, après « Contrôles » et avant « Mission » ; %s. La barre est « %s » '
            '(missions-du-cabinet.md l. 15 ; équipes du dossier de R13.4-equipes-des-dossiers).</li>'
            % (d, description_compte(x), phrase_issues(cells), ' · '.join(labs_apres)))


def chemin_avant(x):
    return os.path.join(AVANT, os.path.dirname(x['f']), os.path.basename(x['f']))


def plan_page(x, par_cle, depuis_avant=False):
    """Modifications d'une page : liste de (début, fin, texte) sur la source d'origine, et le détail.
    depuis_avant : lit la copie « avant » quand elle existe (plan de la page telle qu'avant onglets.py)."""
    path = os.path.join(B.EC, x['f'])
    if depuis_avant and os.path.exists(chemin_avant(x)):
        path = chemin_avant(x)
    src = lire(path)
    _, bs, err = B.barres(path)
    if err or len(bs) != 1:
        raise ValueError('%s : barre illisible (%s, %d barres)' % (x['f'], err, len(bs)))
    b = bs[0]
    ins = insertions(src, b)
    edits = [(p, p, txt) for p, txt, _, _ in ins]
    # barre après insertion (libellés)
    labs = [norm(l) for l in b['labs']]
    for _, _, t, prec in ins:
        labs.insert(labs.index(prec) + 1 + sum(1 for z in labs[labs.index(prec) + 1:] if z in TROIS and ORDRE.index(z) < ORDRE.index(t)), t)
    fausses = [(a, z, n, t) for a, z, n, t in Bd.lignes_fausses(src)]
    roles, _ = M.roles_de(x)
    cle = (M.personne(x['compte']), tuple(roles), M.num(x['dossier']))
    cells = par_cle.get(cle, {})
    bande = []
    if ins or fausses:
        nouvelle = ligne_bande(x, labs, cells)
        if fausses:
            a, z = fausses[0][0], fausses[0][1]
            if src[a:z] != nouvelle:
                edits.append((a, z, nouvelle))
                bande.append(('remplacée', fausses[0][3]))
            for a, z, n, t in fausses[1:]:
                edits.append((a, z, ''))
                bande.append(('retirée', t))
        else:
            m = re.search(r'<aside\b[^>]*\bclass="annotation[^"]*"[^>]*>.*?</aside>', src, re.S)
            if m and '</ul>' in m.group(0):
                pos = m.start() + m.group(0).index('</ul>')
                edits.append((pos, pos, nouvelle))
                bande.append(('ajoutée', ''))
            else:
                bande.append(('sans bande', ''))
    edits.sort(key=lambda e: (e[0], e[1]))
    for (a1, z1, _), (a2, z2, _) in zip(edits, edits[1:]):
        if a2 < z1:
            raise ValueError('%s : modifications qui se chevauchent' % x['f'])
    return src, edits, {'insertions': [(t, prec) for _, _, t, prec in ins], 'bande': bande, 'labs_apres': labs, 'cle': cle, 'barre': b}


def appliquer(src, edits):
    out, pos = [], 0
    for a, z, t in edits:
        out.append(src[pos:a]); out.append(t); pos = z
    out.append(src[pos:])
    return ''.join(out)


def defaire(new, src, edits):
    """Contrôle : la page nouvelle, moins les insertions et avec les lignes d'avant, redonne l'ancienne."""
    out, pos_new, pos_old = [], 0, 0
    delta = 0
    for a, z, t in edits:
        na = a + delta
        out.append(new[pos_new:na]); out.append(src[a:z])
        pos_new = na + len(t)
        delta += len(t) - (z - a)
    out.append(new[pos_new:])
    return ''.join(out) == src


def inventaires():
    """page -> [(partie, éléments de l'inventaire)]"""
    res = collections.defaultdict(list)
    for nn in sorted(os.listdir(MOT)):
        f = os.path.join(MOT, nn, 'inventaire.json')
        if os.path.isfile(f):
            for p in json.load(open(f))['pages']:
                res[p['page']].append((nn, p['elements']))
    return res


def decalage(page, labs_avant, ins, invs):
    """Pour chaque partie qui a la page : l'index (ancien) de l'élément après lequel chaque onglet s'insère."""
    out = []
    for nn, els in invs.get(page, []):
        lib = [norm(e['libelle']) for e in els]
        n = len(labs_avant)
        debut = None
        for i in range(len(lib) - n + 1):
            if lib[i:i + n] == labs_avant and all(els[i + k]['zone'] != 'menu' for k in range(n)):
                debut = i
                break
        if debut is None:
            out.append({'partie': nn, 'erreur': 'barre introuvable dans l’inventaire'})
            continue
        insere = []
        for t, prec in ins:
            insere.append({'apres_index': debut + labs_avant.index(prec) if prec in labs_avant else None, 'libelle': t, 'apres': prec})
        # un onglet inséré après un autre onglet inséré : même point d'insertion que celui-ci
        for k, it in enumerate(insere):
            if it['apres_index'] is None:
                it['apres_index'] = insere[k - 1]['apres_index']
        pts = collections.Counter(it['apres_index'] for it in insere)
        out.append({'partie': nn, 'total_avant': len(els), 'insertions': [{'apres_index': a, 'n': c} for a, c in sorted(pts.items())],
                    'libelles': [it['libelle'] for it in insere]})
    return out


def main():
    """Le plan se calcule toujours sur la page d'avant (copie « avant » si elle existe) : une relance, ou une reprise après
    une interruption, redonne les mêmes pages, le même decalages.json et le même rapport, sans rien réécrire."""
    essai = '--essai' in sys.argv
    par_cle = matrice()
    invs = inventaires()
    fdec = os.path.join(SORTIE, 'decalages.json')
    anciens = {d['page']: d for d in json.load(open(fdec))} if os.path.isfile(fdec) else {}
    rap, decal, erreurs = [], [], []
    cpt = collections.Counter()
    for x in cibles():
        try:
            src, edits, info = plan_page(x, par_cle, depuis_avant=True)
        except Exception as ex:
            erreurs.append(str(ex)); continue
        if not edits:
            continue
        new = appliquer(src, edits)
        if not defaire(new, src, edits):
            erreurs.append('%s : la page nouvelle, moins les insertions, ne redonne pas l’ancienne' % x['f']); continue
        # la barre nouvelle : relue, complète, dans l'ordre, une seule barre
        _, bs2, err2 = B.barres_src(new)
        if err2 or len(bs2) != 1 or [norm(l) for l in bs2[0]['labs']] != info['labs_apres']:
            erreurs.append('%s : barre nouvelle inattendue %s' % (x['f'], bs2 and [norm(l) for l in bs2[0]['labs']]))
            continue
        lab2 = [norm(l) for l in bs2[0]['labs']]
        if not all(t in lab2 for t in TROIS) or [z for z in lab2 if z in ORDRE] != sorted([z for z in lab2 if z in ORDRE], key=ORDRE.index):
            erreurs.append('%s : ordre faux dans la barre nouvelle %s' % (x['f'], lab2))
            continue
        if [l for _, _, _, l in Bd.lignes_fausses(new)]:
            erreurs.append('%s : une ligne de bande dit encore un onglet caché' % x['f'])
            continue
        page = os.path.basename(x['f'])[:-5]
        ins = info['insertions']
        if ins:
            cpt['pages_barre'] += 1
            cpt['onglets'] += len(ins)
            cpt['barre_' + info['barre']['tag']] += 1
            if page in anciens:
                decal.append(anciens[page])          # déjà calculé sur l'inventaire d'avant : gardé tel quel
            else:
                labs_avant = [norm(l) for l in info['barre']['labs']]
                d = decalage(page, labs_avant, ins, invs)
                for z in d:
                    if 'erreur' in z:
                        erreurs.append('%s (partie %s) : %s' % (page, z['partie'], z['erreur']))
                decal.append({'page': page, 'chemin': x['f'], 'parties': d})
        for k, _ in info['bande']:
            cpt['bande_' + k] += 1
        if info['bande'] and any(k in ('remplacée', 'retirée') for k, _ in info['bande']):
            cpt['pages_bande_corrigee'] += 1
        cpt['pages'] += 1
        rap.append({'page': page, 'chemin': x['f'], 'insertions': ins, 'bande': info['bande'], 'labs_apres': info['labs_apres'],
                    'compte': x['compte'], 'dossier': M.num(x['dossier']), 'cliquable': x['cliquable']})
        if not essai:
            cible = os.path.join(B.EC, x['f'])
            cur = lire(cible)
            if cur == new:
                cpt['deja_faites'] += 1
                continue
            if cur != src:
                erreurs.append('%s : la page a changé depuis sa copie « avant » (autre lot ?) : rien d’écrit' % x['f'])
                continue
            dst = chemin_avant(x)
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            if not os.path.exists(dst):
                shutil.copy2(cible, dst)
            ecrire(cible, new)
            cpt['ecrites'] += 1
    if not essai:
        # contrôle de relance : sur les pages écrites, plus aucune modification
        for r in rap:
            x = next(y for y in cibles() if y['f'] == r['chemin'])
            _, e2, _ = plan_page(x, par_cle)
            if e2:
                erreurs.append('%s : une relance changerait encore la page' % r['chemin'])
        if not erreurs:
            json.dump(decal, open(fdec, 'w'), ensure_ascii=False, indent=1)
    lignes = []
    for r in rap:
        lignes.append('%s | %s | %s | +%s | bande : %s' % (r['chemin'], r['compte'], r['dossier'],
                      ', '.join('%s après %s' % (t, p) for t, p in r['insertions']) or '—',
                      ', '.join(k for k, _ in r['bande']) or '—'))
    for d in decal:
        for z in d['parties']:
            if 'insertions' in z:
                lignes.append('  décalage %s:%s : %s' % (z['partie'], d['page'], ', '.join('+%d après #%d' % (i['n'], i['apres_index']) for i in z['insertions'])))
    txt = '\n'.join(lignes)
    print(txt if essai else '%d lignes écrites dans o-onglets.txt' % len(lignes))
    if not essai:
        ecrire(os.path.join(SORTIE, 'o-onglets.txt'), txt + '\n')
    print('—' * 20)
    print('%s : %s' % ('ESSAI (rien d’écrit)' if essai else 'ÉCRIT', dict(sorted(cpt.items()))))
    print('décalages : %d pages, %d (page, partie)' % (len(decal), sum(len(d['parties']) for d in decal)))
    for e in erreurs:
        print('ERREUR :', e)
    sys.exit(1 if erreurs else 0)


if __name__ == '__main__':
    main()
