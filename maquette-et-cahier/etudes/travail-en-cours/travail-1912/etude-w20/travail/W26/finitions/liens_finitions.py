"""Finitions W26 : liens des onglets de dossier et des entrées « Mes dossiers » de l'espace du cabinet (relecture finale :
M1, M2, M4, M6, M7, Q4 à Q6, B4, B11). Écrit des entrées w20 « W26-finitions » en tête des parties/NN/w20.json, après
avoir retiré celles d'un passage précédent (idempotent). L'ordre est : finitions.py appliquer, inventaires, reindexer,
puis ce script, integrer.py appliquer, relier.py ; le passage 2 (--generiques) relit l'état relié et corrige ce qui reste.

Usage : python3 -I liens_finitions.py --explicites   (B4, B11, M2, en-tête « compte » d'un administrateur)
        python3 -I liens_finitions.py --generiques   (onglets et entrées de dossier : la page juste quand elle existe ;
                                                      cases de QW26a-2 sans page : sans lien)
        python3 -I liens_finitions.py --bilan        (rien n'est écrit : défauts restants par sorte)
Une page « juste » pour un onglet : même compte, même dossier, onglet du libellé allumé, sans fenêtre, pas un état d'après
un geste ni une page d'erreur, servie par sa partie ; pour une entrée de dossier : l'accueil du dossier (relier.py,
ACCUEILS_DES_DOSSIERS, même compte, sinon autre membre marqué « Autre exemple »)."""
import collections, json, os, re, sys
R = '/tmp/claude-0/s/776445562285/scratchpad/'
M = R + 'maquette-cliquable/moteur/'
ICI = os.path.dirname(os.path.abspath(__file__)) + '/'
RF = R + 'etude-w20/travail/W26/relecture-finale/'
sys.path.insert(0, M)
os.chdir(M)
import commun  # noqa: E402
import decisions  # noqa: E402
import relier  # noqa: E402
from assembler import lire_index  # noqa: E402

TAG = 'W26-finitions'
ONG = ['Synthèse', 'Fiche', 'Pièces', 'Ventes et achats', 'Charges', 'Banque', 'Écritures', 'Comptes', 'TVA', 'Contrôles',
       'Paie et DSN', 'Juridique', 'Conseil et IS', 'Mission', 'Échanges']
# tour 2 : « etat- » n'est plus compté comme un état d'après un geste (vérification, point 11) : il n'écartait à tort que
# 16:F16.17-banque-etat-de-rapprochement et les états du stock (pages à fenêtre, écartées par ailleurs)
APRES = re.compile(r'apres|-apres|validee|note|ajoutee|supprimee|corrigee|produit|remis|fige|depot-note', re.I)
ERREUR = re.compile(r'introuvable|non-ouverte|non-autorise|erreur-|refus')
# cases de QW26a-2 sans page propre : l'onglet reste sans lien jusqu'à sa page (Q4, Q5, Q6) ; (personne, dossier, onglet)
SANS_LIEN = {('cd claire d.', '0512', 'Paie et DSN'), ('cd claire d.', '0719', 'Paie et DSN'), ('cd claire d.', '0719', 'Juridique'),
             ('cd claire d.', '0655', 'Paie et DSN'),
             ('cd claire d.', '0641', 'Conseil et IS'), ('pr paul r.', '0641', 'Conseil et IS'), ('ib inès b.', '0641', 'Conseil et IS'),
             ('cd claire d.', '0655', 'Conseil et IS'), ('pr paul r.', '0655', 'Conseil et IS'), ('ib inès b.', '0655', 'Conseil et IS'),
             ('cd claire d.', '0731', 'Conseil et IS'), ('pr paul r.', '0731', 'Conseil et IS')}
# B4 : entrées de menu nouvelles du menu de référence de Jean P. (REF-5) ; « Impôts et taxes » : page de départ (M3)
B4 = {'Impôts et taxes': '17:N17.10-impots-et-taxes-expert-comptable-declare', 'Échanges': '15:N15.1-echanges-expert-comptable'}
# En-tête « compte » d'un administrateur de société : la page du menu du compte d'un administrateur (« Autre exemple »),
# comme dans la v21 d'avant le lot ; la liste mécanique des candidats de l'inventaire (cinq premières pages « menu du
# compte » de l'index global) ne la porte plus depuis que les inventaires des parties touchées ont été refaits, et le
# lien tombait sur le menu du compte d'un propriétaire (vérification des liens après la chaîne des finitions)
MENU_COMPTE_ADMINISTRATEUR = '26:F26.20-menu-du-compte-panneau-administrateur'
# Tour 2 (vérification, point 5) : « Échanges » de Jean P. mène à la liste de ses échanges sur toutes ses pages ; dans les
# autres parties, relier.py (ENTREES_DU_MENU_FIXEES) la relie ; ici, les décisions des parties qui la mènent ailleurs
# (« page » vers un fil « Paie », « affichage » sur un fil, sur la nouvelle demande ou sur la liste vide « sans échange »).
# Seule la liste elle-même garde « affichage ».
ECHANGES_JEAN_P = ('jp jean p.', 'Échanges', '15:N15.1-echanges-expert-comptable')
ECHANGES_GARDES = {'15:N15.1-echanges-expert-comptable'}
# Tour 2 (vérification, point 11) : « Banque » des trois pages d'Inès B. pour 0633 vers l'état de rapprochement du même
# compte et du même dossier (la page d'avant le lot de F16.17-controles-ecart-du-rapprochement)
BANQUE_0633 = [('16', 'F16.17-controles-ecart-du-rapprochement'), ('18', 'R18.1-onglets-role-sans-acces-paie-0633-ines-b'),
               ('18', 'R18.1-onglets-role-sans-acces-juridique-0633-ines-b')]
BANQUE_CIBLE = '16:F16.17-banque-etat-de-rapprochement'
# décisions recalées de W26b (porte W26b, section E) : un repli « Autre exemple » de « Synthèse » n'y est pas posé (la
# porte exige pour elles une destination sans défaut ; son exception n'est pas élargie)
RECALEES = R + 'etude-w20/travail/W26/decisions-w26b-recalees.json'
# B11 : liens vers une fenêtre qui montre une autre pièce : « au plus proche », marqués « Autre exemple »
# (partie, page, libellé, zone, éléments gardés tels quels : le 1er « Corriger » est celui du loyer de SCI du Commerce, la
# charge même que corrige 14:R14.2-fenetre-corriger-une-charge)
B11 = [('14', 'R14.1-fenetre-encaissements-carte-troc-nantes', 'Poser une question', 'fenetre', 0),
       ('14', 'R14.1-fenetre-reglement-du-deposant', 'Poser une question', 'fenetre', 0),
       ('17', 'N17.12-charge-validee-collaboratrice', 'Corriger', 'contenu', 1)]


def charger():
    parts = sorted(open(M + '../parties-finies.txt').read().split())
    pages, finals, servies, ordre = {}, {}, {}, []
    for nn in parts:
        inv, dec = decisions.charger(nn)
        final, err, _ = decisions.fusionner(inv, dec)
        if err:
            raise SystemExit('partie %s : %d erreur(s) de décisions, lancer verifier.py' % (nn, len(err)))
        finals[nn] = final
        idx, _ = lire_index(nn)
        servies[nn] = [p[0] for p in idx]
        pp = {p['page']: p for p in inv['pages']}
        for n in servies[nn]:
            pages[nn + ':' + n] = pp[n]
            ordre.append(nn + ':' + n)
        for n, p in pp.items():
            pages.setdefault(nn + ':' + n, p)
    rel = json.load(open(M + '_reliure.json', encoding='utf-8'))['liens']
    return parts, pages, finals, servies, ordre, rel


def actif(p):
    for e in p['elements']:
        cl = e.get('classes') or []
        if e['libelle'] in ONG and ('filtre--actif' in cl or ('tab' in cl and 'on' in cl) or 'on' in cl):
            return e['libelle']
    return None


def dossier(p):
    for x in p.get('menu_actif') or []:
        m = re.match(r'(\d{4}) ', x)
        if m:
            return m.group(1)
    return None


def personne(p):
    return commun.role_et_personne(p['compte'])[1]


def effectif(finals, rel, nn, n, e):
    x = finals[nn][n][e['i']]
    if x['action'] == 'page':
        return nn + ':' + x['cible']
    if x['action'] == 'hors':
        lien = rel.get(nn, {}).get(n, {}).get(str(e['i']))
        return lien.replace('|x', '') if lien else None
    return x['action']


def defauts(pages, p, t, dos, ong, accueil=None):
    if t in (None, 'affichage', 'sans_effet', 'a_dessiner'):
        return ['sans destination (%s)' % t]
    if accueil and t == accueil:
        return []
    q = pages.get(t)
    if not q:
        return ['cible inconnue']
    df = []
    if not commun.meme_compte(p['compte'], q['compte']):
        df.append('autre compte')
    if dossier(q) != dos:
        df.append('autre dossier')
    if actif(q) != ong:
        df.append('autre onglet')
    if q['a_fenetre']:
        df.append('fenêtre ouverte')
    if APRES.search(t.split(':', 1)[1]):
        df.append('état d’après un geste')
    return df


def bonnes(pages, servies, ordre):
    pos = {k: j for j, k in enumerate(ordre)}
    idx = collections.defaultdict(list)
    for k in ordre:
        p = pages[k]
        nn, n = k.split(':', 1)
        if nn == commun.PARTIE_ROLES or p.get('sp') != 'cab' or p['a_fenetre'] or APRES.search(n) or ERREUR.search(n):
            continue
        d, o = dossier(p), actif(p)
        if d and o:
            idx[(commun.norm(p['compte']), d, o)].append(k)
    for v in idx.values():
        v.sort(key=lambda k: (bool(relier.ETAT_PARTICULIER.search(relier.titre_simple(pages[k].get('titre')))), pos[k]))
    return idx


def entree(nn, n, e, cible, raison, plus_proche=False):
    d = {'page': n, 'index': e['i'], 'libelle': e['libelle'], 'w20': TAG, 'w16': 'nouveau', 'raison': raison}
    if cible is None:
        d.update(decision='hors', cible_hors=None, candidats_hors=[])
    else:
        cn, cp = cible.split(':', 1)
        if cn == nn:
            d.update(decision='affichage') if cp == n else d.update(decision='page', cible=cp)
        else:
            d.update(decision='hors', cible_hors=cible, candidats_hors=[])
    if plus_proche and d['decision'] in ('page', 'hors'):
        d['au_plus_proche'] = True
    return d


def lire_w20(nn):
    f = M + 'parties/%s/w20.json' % nn
    return json.load(open(f, encoding='utf-8')) if os.path.isfile(f) else {'partie': nn, 'entrees': []}


def ecrire(parts, neuves, garder_explicites):
    """Retire les entrées W26-finitions du passage (toutes, ou seulement les génériques), puis pose `neuves` en tête."""
    n_tot = 0
    for nn in parts:
        f = M + 'parties/%s/w20.json' % nn
        w = lire_w20(nn)
        avant = w['entrees']
        if garder_explicites:
            reste = [x for x in avant if x.get('w20') != TAG or x.get('passe') == 'explicite']
        else:
            reste = [x for x in avant if x.get('w20') != TAG]
        mes = neuves.get(nn, [])
        if not mes and len(reste) == len(avant):
            continue
        w['entrees'] = mes + reste
        if mes or len(reste) != len(avant) or os.path.isfile(f):
            json.dump(w, open(f, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        n_tot += len(mes)
    return n_tot


def explicites():
    parts, pages, finals, servies, ordre, rel = charger()
    neuves = collections.defaultdict(list)
    journal = []
    # B4 : éléments nouveaux encore « à décider »
    for nn in parts:
        for n, els in finals[nn].items():
            for i, x in els.items():
                if x.get('action') is not None:
                    continue
                e = pages[nn + ':' + n]['elements'][i]
                lib = commun.norm(e['libelle'])
                if e['zone'] != 'menu' or lib not in B4:
                    raise SystemExit('élément à décider inattendu : %s:%s #%d « %s »' % (nn, n, i, lib))
                c = B4[lib]
                if c not in pages or not commun.meme_compte(pages[c]['compte'], pages[nn + ':' + n]['compte']):
                    raise SystemExit('cible B4 absente ou d’un autre compte : %s' % c)
                d = entree(nn, n, e, c, 'Finitions W26 (B4) : entrée du menu de référence REF-5 de Jean P., page du même compte')
                d['passe'] = 'explicite'
                neuves[nn].append(d)
                journal.append(('B4', nn, n, i, lib, c))
    poses = {(nn, d['page'], d['index']) for nn, v in neuves.items() for d in v}
    # Tour 2 (point 5) : « Échanges » de Jean P. vers la liste de ses échanges
    for k in ordre:
        nn, n = k.split(':', 1)
        p = pages[k]
        if personne(p) != ECHANGES_JEAN_P[0] or k in ECHANGES_GARDES:
            continue
        for e in p['elements']:
            if e['zone'] != 'menu' or commun.norm(e['libelle']) != ECHANGES_JEAN_P[1] or (nn, n, e['i']) in poses:
                continue
            x = finals[nn][n][e['i']]
            if x.get('action') in (None, 'hors') or (x.get('action') == 'page' and nn + ':' + x['cible'] == ECHANGES_JEAN_P[2]):
                continue
            if not commun.meme_compte(pages[ECHANGES_JEAN_P[2]]['compte'], p['compte']):
                raise SystemExit('Échanges de Jean P. : %s n’est pas du compte de %s' % (ECHANGES_JEAN_P[2], k))
            d = entree(nn, n, e, ECHANGES_JEAN_P[2], 'Finitions W26, tour 2 (point 5) : « Échanges » de Jean P. mène à la '
                       'liste de ses échanges, pas à un fil « Paie »')
            d['passe'] = 'explicite'
            neuves[nn].append(d)
            journal.append(('Échanges Jean P.', nn, n, e['i'], ECHANGES_JEAN_P[1], ECHANGES_JEAN_P[2]))
    # Tour 2 (point 11) : « Banque » de 0633 pour Inès B. vers l'état de rapprochement
    for nn, n in BANQUE_0633:
        p = pages[nn + ':' + n]
        els = [e for e in p['elements'] if e['zone'] == 'contenu' and commun.norm(e['libelle']) == 'Banque']
        if len(els) != 1:
            raise SystemExit('Banque : %d onglets sur %s:%s' % (len(els), nn, n))
        df = defauts(pages, p, BANQUE_CIBLE, dossier(p), 'Banque')
        if df:
            raise SystemExit('Banque : %s:%s → %s : %s' % (nn, n, BANQUE_CIBLE, df))
        d = entree(nn, n, els[0], BANQUE_CIBLE, 'Finitions W26, tour 2 (point 11) : onglet « Banque » vers l’état de '
                   'rapprochement du même compte et du même dossier')
        d['passe'] = 'explicite'
        neuves[nn].append(d)
        journal.append(('Banque 0633', nn, n, els[0]['i'], 'Banque', BANQUE_CIBLE))
    # B11 : « au plus proche » (autre pièce) : marque « Autre exemple »
    for nn, n, lib, zone, garder in B11:
        p = pages[nn + ':' + n]
        els = [e for e in p['elements'] if commun.norm(e['libelle']) == lib and e['zone'] == zone]
        if not els or len(els) <= garder:
            raise SystemExit('B11 : %d éléments « %s » (%s) sur %s' % (len(els), lib, zone, n))
        for e in els[garder:]:
            x = finals[nn][n][e['i']]
            c = nn + ':' + x['cible'] if x['action'] == 'page' else x.get('cible_hors')
            if not c:
                raise SystemExit('B11 : %s « %s » sans cible (%s)' % (n, lib, x))
            d = entree(nn, n, e, c, 'Finitions W26 (B11) : fenêtre d’une autre pièce, marquée « Autre exemple »', plus_proche=True)
            d['passe'] = 'explicite'
            neuves[nn].append(d)
            journal.append(('B11', nn, n, e['i'], lib, c))
    # en-tête « compte » d'un administrateur sans candidat d'un administrateur : le menu du compte d'un administrateur
    ca = pages[MENU_COMPTE_ADMINISTRATEUR]['compte']
    if commun.role_et_personne(ca)[0] != 'administrateur':
        raise SystemExit('menu du compte d’un administrateur : %s n’est pas d’un administrateur' % MENU_COMPTE_ADMINISTRATEUR)
    for nn in parts:
        for n, els in finals[nn].items():
            p = pages[nn + ':' + n]
            if commun.role_et_personne(p['compte'])[0] != 'administrateur':
                continue
            for i, x in els.items():
                e = p['elements'][i]
                if e['zone'] != 'entete' or x.get('action') != 'hors' or x.get('source') != 'mecanique' \
                        or not (x.get('motif') or '').startswith('en-tête « compte »'):
                    continue
                cands = [c for c in [x.get('cible_hors')] + list(x.get('candidats_hors') or []) if c and c in pages]
                if any(commun.role_et_personne(pages[c]['compte'])[0] == 'administrateur' for c in cands):
                    continue
                d = entree(nn, n, e, MENU_COMPTE_ADMINISTRATEUR, 'Finitions W26 : en-tête « compte » d’un administrateur, '
                           'menu du compte d’un administrateur (Autre exemple), comme avant le lot', plus_proche=True)
                d['passe'] = 'explicite'
                neuves[nn].append(d)
                journal.append(('en-tête administrateur', nn, n, i, e['libelle'][:40], MENU_COMPTE_ADMINISTRATEUR))
    # M2 : onglets justes avant le lot, rendus vers leur cible d'avant si elle est toujours juste
    for x in json.load(open(RF + 'ecarts-classes.json', encoding='utf-8')):
        if x['classe'] != 'bon→faux' or x['zone'] != 'contenu':
            continue
        nn, n = x['partie'], x['page']
        p = pages[nn + ':' + n]
        els = [e for e in p['elements'] if e['zone'] == 'contenu' and e['libelle'] == x['libelle']]
        if len(els) != 1:
            journal.append(('M2 non trouvé', nn, n, x['i'], x['libelle'], len(els)))
            continue
        e = els[0]
        c = x['avant'][1]
        if defauts(pages, p, c, dossier(p), x['libelle']):
            journal.append(('M2 cible d’avant plus juste', nn, n, e['i'], x['libelle'], c))
            continue
        d = entree(nn, n, e, c, 'Finitions W26 (M2) : onglet rendu vers sa page d’avant le lot (même compte, même dossier)')
        d['passe'] = 'explicite'
        neuves[nn].append(d)
        journal.append(('M2', nn, n, e['i'], x['libelle'], c))
    n = ecrire(parts, neuves, False)
    json.dump(journal, open(ICI + 'liens-explicites.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    print('explicites écrites', n, collections.Counter(j[0] for j in journal))


def parcourir(pages, finals, servies, ordre, rel):
    """Chaque onglet et entrée de dossier visible d'une page du cabinet : (nn, n, e, sorte, cible effective, défauts, juste)."""
    idx = bonnes(pages, servies, ordre)
    res = []
    for k in ordre:
        p = pages[k]
        nn, n = k.split(':', 1)
        if p.get('sp') != 'cab' or nn == commun.PARTIE_ROLES:
            continue
        d = dossier(p)
        if p['a_fenetre']:
            continue  # fond d'une fenêtre ouverte : pas cliquable
        for e in p['elements']:
            lib = commun.norm(e['libelle'])
            menu = e['zone'] == 'menu' and re.match(r'\d{4} ', lib)
            ong = bool(d) and e['zone'] == 'contenu' and lib in ONG and lib != actif(p)
            if not (menu or ong):
                continue
            t = effectif(finals, rel, nn, n, e)
            if menu:
                acc = relier.accueil_du_dossier(p['compte'], lib, lambda c: pages[c]['compte'] if c in pages else None)
                juste = acc
                df = defauts(pages, p, t, lib[:4], 'Synthèse', acc[0] if acc else None)
                if acc and acc[0] == k and t == 'affichage':
                    df = []  # l'entrée du dossier sur son propre accueil
                res.append((nn, n, e, 'menu', t, df, juste))
            else:
                cands = idx.get((commun.norm(p['compte']), d, lib), [])
                repli = None
                if lib == 'Synthèse':
                    acc = relier.accueil_du_dossier(p['compte'], d + ' x', lambda c: pages[c]['compte'] if c in pages else None)
                    if acc and not acc[1] and acc[0] not in cands:
                        cands = [acc[0]] + cands
                    df = defauts(pages, p, t, d, 'Synthèse', acc[0] if acc and not acc[1] else None)
                    # tour 2 (point 9) : sans accueil du dossier pour ce compte, l'accueil du même dossier d'un autre membre
                    # du cabinet (relier.ACCUEILS_DES_DOSSIERS), marqué « Autre exemple », comme les entrées « NNNN Nom »
                    if acc and acc[1]:
                        repli = (acc[0], acc[1])
                else:
                    df = defauts(pages, p, t, d, lib)
                res.append((nn, n, e, 'onglet', t, df, (cands[0], '') if cands else repli))
    return res


def generiques():
    parts, pages, finals, servies, ordre, rel = charger()
    neuves = collections.defaultdict(list)
    deja = set()
    for nn in parts:
        for x in lire_w20(nn)['entrees']:
            if x.get('w20') == TAG and x.get('passe') == 'explicite':
                deja.add((nn, x['page'], x['index']))
    stats = collections.Counter()
    recalees = {(y['partie'], y['page'], y['index']) for y in json.load(open(RECALEES, encoding='utf-8'))}
    non_poses = []
    for nn, n, e, sorte, t, df, juste in parcourir(pages, finals, servies, ordre, rel):
        if (nn, n, e['i']) in deja:
            stats[(sorte, 'explicite')] += 1
            continue
        p = pages[nn + ':' + n]
        cle = (personne(p), dossier(p), commun.norm(e['libelle']))
        if not df:
            stats[(sorte, 'juste')] += 1
            continue
        if juste:
            c, marque = juste
            if c == nn + ':' + n:
                stats[(sorte, 'accueil = la page')] += 1
                continue
            if sorte == 'menu':
                x = finals[nn][n][e['i']]
                if c.split(':', 1)[0] != nn and x['action'] == 'hors':
                    stats[(sorte, 'relié par relier.py')] += 1  # la règle des accueils de relier.py le pose
                    continue
                raison = 'Finitions W26 (M1, M6) : entrée de dossier vers l’accueil du dossier (onglet « Synthèse »)'
            elif marque:
                if (nn, n, e['i']) in recalees:
                    stats[(sorte, 'repli non posé (décision recalée de W26b)')] += 1
                    non_poses.append((nn, n, e['i'], e['libelle'], t, c))
                    continue
                raison = ('Finitions W26, tour 2 (point 9) : onglet « Synthèse » sans accueil du dossier pour ce compte : '
                          'accueil du même dossier d’un autre membre du cabinet, marqué « Autre exemple »')
            else:
                raison = 'Finitions W26 (M4, M6, M7) : onglet vers la page du même compte, du même dossier et de cet onglet'
            neuves[nn].append(entree(nn, n, e, c, raison, plus_proche=bool(marque)))
            stats[(sorte, 'repli « Autre exemple »' if marque and sorte == 'onglet' else 'corrigé')] += 1
        elif sorte == 'onglet' and cle in SANS_LIEN:
            neuves[nn].append(entree(nn, n, e, None, 'Finitions W26 (Q4 à Q6) : case de QW26a-2 sans page propre, sans lien jusqu’à sa page'))
            stats[(sorte, 'sans lien (QW26a-2)')] += 1
        else:
            stats[(sorte, 'reste')] += 1
    n = ecrire(parts, neuves, True)
    json.dump(non_poses, open(ICI + 'replis-non-poses.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    print('génériques écrites', n)
    for k, v in sorted(stats.items()):
        print(' ', v, k)


def bilan():
    parts, pages, finals, servies, ordre, rel = charger()
    c = collections.Counter()
    restes = collections.Counter()
    for nn, n, e, sorte, t, df, juste in parcourir(pages, finals, servies, ordre, rel):
        if not df:
            c[(sorte, 'juste')] += 1
            continue
        p = pages[nn + ':' + n]
        etat_page = 'page juste existe' if juste else 'aucune page juste'
        if sorte == 'onglet' and juste and juste[1] and t == juste[0]:
            # tour 2 : repli « Autre exemple » posé ; la cible est l'accueil d'un autre membre, pas une page juste du
            # compte, qui reste à dessiner (listée)
            c[(sorte, 'repli « Autre exemple »')] += 1
            df = ['repli « Autre exemple » (accueil d’un autre membre)']
            etat_page = 'aucune page juste'
        else:
            c[(sorte, 'défaut')] += 1
        restes[(sorte, personne(p), dossier(p) if sorte == 'onglet' else commun.norm(e['libelle'])[:4],
                commun.norm(e['libelle']) if sorte == 'onglet' else 'Synthèse', etat_page, df[0])] += 1
    out = [{'sorte': k[0], 'personne': k[1], 'dossier': k[2], 'onglet': k[3], 'page': k[4], 'defaut': k[5], 'nombre': v}
           for k, v in restes.most_common()]
    json.dump(out, open(ICI + 'liens-restants.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    print(dict(c))
    print('restants (compte, dossier, onglet) :', len(out), 'cas,', sum(x['nombre'] for x in out), 'liens')
    for x in out[:40]:
        print(' ', x['nombre'], x['sorte'], x['personne'], x['dossier'], x['onglet'], x['page'], x['defaut'])


if __name__ == '__main__':
    a = sys.argv[1:]
    if a == ['--explicites']:
        explicites()
    elif a == ['--generiques']:
        generiques()
    elif a == ['--bilan']:
        bilan()
    else:
        raise SystemExit(__doc__)
