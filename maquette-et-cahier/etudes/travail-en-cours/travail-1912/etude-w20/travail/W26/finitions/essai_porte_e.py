"""Finitions W26 : preuve que la branche « entrée des finitions » de la section E de porte-lot-w26b.py est étroite.
Compte les décisions recalées qui la prennent (doivent être les 15 problèmes E de la porte d'avant le durcissement, avant-finitions/outils/porte-lot-w26b.avant-E.py, lancée sur l'état final) ; sur chacune, change
un seul trait de l'entrée (cible d'un autre dossier, d'un autre compte, d'un état d'après, entrée non appliquée, lien
effectif différent) et vérifie que la porte le refuse. Lecture seule."""
import importlib.util, json, os, re, sys
V = '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/verif/'
spec = importlib.util.spec_from_file_location('porte_w26b', V + 'porte-lot-w26b.py')
P = importlib.util.module_from_spec(spec)
spec.loader.exec_module(P)
rec = P.lire_json(P.RECALEES)
finit = P.entrees_des_finitions()
reliure = P.lire_json(P.M + '_reliure.json').get('liens', {})
pris = []
for y in rec:
    z = finit.get((y['partie'], y['page'], y['index']))
    if z is not None and z.get('libelle') == y['libelle']:
        fz = P.final(y['partie']).get(y['page'], {}).get(y['index'], {})
        pris.append((y, z, fz, P.controle_entree_des_finitions(y, z, fz, reliure)))
attendus = set()
for l in open(V + 'o-porte-lot-w26b-ancienne-E.txt', encoding='utf-8'):  # porte d'avant la section E durcie, sur l'état final
    m = re.match(r'PROBLÈME : (\S+?):(\S+) #(\d+) « (.*) » : décision recalée pas appliquée', l.strip())
    if m:
        attendus.add((m.group(1), m.group(2), int(m.group(3))))
cles = {(y['partie'], y['page'], y['index']) for y, _, _, _ in pris}
print('recalées remplacées par une entrée des finitions :', len(pris), '; problèmes « pas appliquée » de la porte d’avant :',
      len(attendus), '; identiques :', cles == attendus, '; sans problème :', sum(1 for *_, m in pris if not m))
lf = P._LF['lf']
pages = P._LF['pages']
refus = {'autre dossier': 0, 'autre compte': 0, 'état d’après': 0, 'non appliquée': 0, 'lien effectif différent': 0}
for y, z, fz, _ in pris:
    nn, pg = y['partie'], y['page']
    p = pages[nn + ':' + pg]
    # cibles fausses prises dans les inventaires : même onglet, autre dossier / autre compte / état d'après
    cands = {'autre dossier': None, 'autre compte': None, 'état d’après': None}
    for k, q in pages.items():
        if q.get('sp') != 'cab' or q['a_fenetre'] or lf.actif(q) != P.norm(y['libelle']):
            continue
        same_c = P.meme_compte(q['compte'], p['compte'])
        if same_c and lf.dossier(q) != lf.dossier(p) and cands['autre dossier'] is None:
            cands['autre dossier'] = k
        if not same_c and lf.dossier(q) == lf.dossier(p) and cands['autre compte'] is None:
            cands['autre compte'] = k
        if same_c and lf.dossier(q) == lf.dossier(p) and lf.APRES.search(k.split(':', 1)[1]) and cands['état d’après'] is None:
            cands['état d’après'] = k
    for nom, k in cands.items():
        if k is None:
            continue
        kn, kp = k.split(':', 1)
        if kn == nn:
            z2 = dict(z, decision='page', cible=kp)
            f2 = dict(fz, action='page', cible=kp)
            r2 = reliure
        else:
            z2 = dict(z, decision='hors', cible_hors=k)
            f2 = dict(fz, action='hors', cible_hors=k)
            r2 = json.loads(json.dumps(reliure))
            r2.setdefault(nn, {}).setdefault(pg, {})[str(y['index'])] = k
        if P.controle_entree_des_finitions(y, z2, f2, r2):
            refus[nom] += 1
        else:
            print('ACCEPTÉ À TORT', nom, y['partie'], y['page'], y['index'], k)
    if P.controle_entree_des_finitions(y, z, dict(fz, action='affichage'), reliure):
        refus['non appliquée'] += 1
    if z['decision'] == 'hors':
        r3 = json.loads(json.dumps(reliure))
        r3.setdefault(nn, {}).setdefault(pg, {})[str(y['index'])] = '99:ailleurs'
        if P.controle_entree_des_finitions(y, z, fz, r3):
            refus['lien effectif différent'] += 1
print('refusées après un seul changement :', refus)
# Tour 2 des finitions : une entrée des finitions peut poser exactement la décision recalée (« Banque » de 0633,
# liens_finitions.py, BANQUE_0633) ; la porte d'avant ne refuse alors plus ce bouton. Chaque bouton qui prend la branche
# sans que la porte d'avant le refuse est listé avec la décision recalée et la décision appliquée, qui doivent être égales ;
# un bouton que la porte d'avant refuse sans prendre la branche serait une faute.
en_plus = sorted(cles - attendus)
hors_branche = sorted(attendus - cles)
print('prennent la branche :', len(cles), '; dont refusés par la porte d’avant :', len(cles & attendus),
      '; dont acceptés par la porte d’avant :', len(en_plus), '; refusés par la porte d’avant hors de la branche :', len(hors_branche))
for y, z, fz, _ in pris:
    if (y['partie'], y['page'], y['index']) not in en_plus:
        continue
    egal = fz.get('action') == y['decision'] and (y['decision'] != 'page' or fz.get('cible') == y['cible']) \
        and (y['decision'] != 'hors' or fz.get('cible_hors') == y.get('cible_hors'))
    print('  %s:%s #%d « %s » : recalée %s %s ; appliquée %s %s ; entrée des finitions %s %s ; égales : %s'
          % (y['partie'], y['page'], y['index'], y['libelle'], y['decision'], y.get('cible') or y.get('cible_hors') or '',
             fz.get('action'), fz.get('cible') or fz.get('cible_hors') or '', z.get('decision'), z.get('cible') or z.get('cible_hors') or '',
             egal))
    if not egal:
        print('PROBLÈME : accepté par la porte d’avant sans être la décision recalée')
for k in hors_branche:
    print('PROBLÈME : refusé par la porte d’avant hors de la branche :', k)
nb_hors = sum(1 for _, z, _, _ in pris if z['decision'] == 'hors')
print('entrées « hors » (seules essayées pour « lien effectif différent ») :', nb_hors)
