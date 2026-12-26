"""W26b : retire des w20.json les entrées des 10 pages corrigées (leurs boutons ont bougé : leurs décisions reviennent
par decisions-w26b.json, decisions-w26b-recalees.json et W26b-liens-pages-corrigees.json), et des decisions.json les
entrées d'élément de ces pages dont le libellé ne correspond plus à l'inventaire."""
import json, os, re
R = '/tmp/claude-0/s/776445562285/scratchpad/'
M = R + 'maquette-cliquable/moteur/parties/'
pages = {c['page'] for c in json.load(open(R + 'etude-w20/lots/W26b.json'))['pages_a_corriger']}


def norm(s):
    return re.sub(r'\s+', ' ', (s or '')).strip()


for nn in sorted(os.listdir(M)):
    fi = M + nn + '/inventaire.json'
    if not os.path.isfile(fi):
        continue
    inv = {p['page']: p['elements'] for p in json.load(open(fi))['pages']}
    for nom, cle in (('w20.json', 'entrees'), ('decisions.json', 'elements')):
        f = M + nn + '/' + nom
        if not os.path.isfile(f):
            continue
        d = json.load(open(f, encoding='utf8'))
        avant = d.get(cle, [])
        apres = []
        for e in avant:
            p, i = e.get('page'), e.get('index')
            if p in pages:
                if nom == 'w20.json':
                    continue
                els = inv.get(p)
                if els is not None and isinstance(i, int) and (i >= len(els) or norm(els[i]['libelle']) != norm(e.get('libelle'))):
                    continue
            apres.append(e)
        if len(apres) != len(avant):
            d[cle] = apres
            json.dump(d, open(f, 'w', encoding='utf8'), ensure_ascii=False, indent=1)
            print(nn, nom, len(avant) - len(apres), 'retirées')
