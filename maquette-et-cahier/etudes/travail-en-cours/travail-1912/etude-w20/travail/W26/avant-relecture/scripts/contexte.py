"""Contexte de chaque page qui a une barre d'onglets du dossier : compte, dossier, rôles, onglet allumé, sorte de contenu."""
import json, re, os, sys, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import barres as B
R = '/tmp/claude-0/s/776445562285/scratchpad'
MOT = R + '/maquette-cliquable/moteur/parties'
TROIS = ['Paie et DSN', 'Juridique', 'Conseil et IS']
def norm(l): return re.sub(r'\d+$', '', l).strip()
def sans_balises(s): return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', s)).strip()

def parties_cliquables():
    res = collections.defaultdict(list)
    for nn in sorted(os.listdir(MOT)):
        f = os.path.join(MOT, nn, 'sources.json')
        if not os.path.isfile(f):
            continue
        src = json.load(open(f))
        for page, v in src.items():
            fich = v
            res[os.path.relpath(fich, B.EC) if os.path.isabs(fich) else fich].append((nn, page))
    return res

def contexte(path):
    src, bs, _ = B.barres(path)
    s = re.sub(r'<svg.*?</svg>', '', src, flags=re.S)
    who = re.search(r'<span class="who-t"><b>(.*?)</b><small>(.*?)</small>', s)
    compte = (sans_balises(who.group(1)) + ' · ' + sans_balises(who.group(2))) if who else None
    on = re.search(r'<button class="ni on"[^>]*>(?:(?!</button>).)*?<span class="nd">(\d+)</span>\s*([^<]*)<', s, re.S)
    dossier = (on.group(1) + ' ' + on.group(2).strip()) if on else None
    if dossier is None:
        av = re.search(r'<span class="avatar avatar--grand"[^>]*>(\d{4})</span>', s)
        if av:
            dossier = av.group(1)
    h2 = None
    m = re.search(r'<main.*?<h2[^>]*>(.*?)</h2>', s, re.S)
    if m: h2 = sans_balises(m.group(1))
    ri = re.search(r'<p class="roles-ici13">(.*?)</p>', s, re.S)
    roles = [sans_balises(x) for x in re.findall(r'<span class="role13[^"]*">(.*?)</span>', ri.group(1))] if ri else None
    main = s[s.find('<main'):]
    ann = re.search(r'<aside\b[^>]*\bclass="annotation[^"]*"[^>]*>.*?</aside>', main, re.S)
    corps = main.replace(ann.group(0), '') if ann else main
    corps = re.sub(r'<style>.*?</style>', '', corps, flags=re.S)
    t = sans_balises(corps)
    sorte = []
    if "Cette page n'est pas ouverte à votre compte" in t or 'Cette page n’est pas ouverte à votre compte' in t: sorte.append('refus-role')
    if re.search(r'lettre de mission de ce dossier ne prévoit pas', t): sorte.append('mission-non-prevue')
    if re.search(r'ne partage pas (sa|son) (paie|juridique)', t): sorte.append('partage-refuse')
    if 'Page introuvable' in t: sorte.append('introuvable')
    return {'compte': compte, 'dossier': dossier, 'h2': h2, 'roles': roles, 'sorte': sorte, 'bars': bs, 'texte': t}

if __name__ == '__main__':
    d = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'releve-brut.json')))
    pc = parties_cliquables()
    out = []
    for p in d:
        c = contexte(os.path.join(B.EC, p['f']))
        b = c['bars'][0]
        labs = [norm(x) for x in b['labs']]
        actif = [labs[i] for i in b['on']]
        bnc = 'Recettes et dépenses' in labs
        mir = '"v":"mir"' in open(os.path.join(B.EC, p['f']), encoding='utf-8').read()[b['start']:b['end']]
        sorte_barre = 'bnc' if bnc else ('miroir' if mir else 'cabinet')
        out.append({'f': p['f'], 'barre': sorte_barre, 'labs': labs, 'actif': actif, 'manque': [x for x in TROIS if x not in labs],
                    'compte': c['compte'], 'dossier': c['dossier'], 'h2': c['h2'], 'roles': c['roles'], 'sorte': c['sorte'],
                    'cliquable': pc.get(p['f'], []), 'depart': os.path.basename(p['f']).startswith('depart-'),
                    'tag': b['tag'], 'dialog': b['dialog']})
    json.dump(out, open(sys.argv[1], 'w'), ensure_ascii=False, indent=0)
    print(len(out))
