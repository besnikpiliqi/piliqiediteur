"""Compare, page par page, les alertes des captures d'essai (pages de l'outil) à celles des pages d'avant l'outil."""
import json, re, os, collections, sys
# Usage : compare_alertes.py [RENDU (rapports/ et appels.txt)] [RAPPORTS_AVANT] [DOSSIER_DE_L_OUTIL (faites-par-outil.json)]
S = (sys.argv[1].rstrip('/') + '/') if len(sys.argv) > 1 else '/tmp/claude-0/s/776445562285/scratchpad/prep-vague-a/tmp/rendu/'
AV = (sys.argv[2].rstrip('/') + '/') if len(sys.argv) > 2 else S + 'rapports-avant/'
D = (sys.argv[3].rstrip('/') + '/') if len(sys.argv) > 3 else '/tmp/claude-0/s/776445562285/scratchpad/prep-vague-a/tmp/dans/'
W = '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/'
appels = [l.split(' ', 1) for l in open(S + 'appels.txt').read().strip().split('\n')]
def lire(rep):
    out = {}
    for i, (dossier, noms) in enumerate(appels, 1):
        r = json.load(open(rep + '%d.json' % i))
        for nom in noms.split():
            out[(dossier, nom)] = r.get(nom)
    return out
apres, avant = lire(S + 'rapports/'), lire(AV)
porte = lambda a: re.search(r'contraste|trop haute', a, re.I) or (re.search(r'défilement de côté|hors de l.écran', a, re.I) and re.match(r'\[(light|dark) 1280\]', a))
ok = json.load(open(D + 'faites-par-outil.json'))
nouvelles, refus_porte, coupe, sans_rien = [], [], [], []
for l in ['W29' + x for x in 'abcdefghij']:
    for e in json.load(open(W + 'lots/%s.json' % l))['pages_a_corriger']:
        if e['id'] not in ok: continue
        k = (os.path.dirname(e['chemin']), e['page'])
        a, b = apres.get(k), avant.get(k)
        if a is None or b is None:
            print('rapport manquant', e['id'], k); continue
        neuves = sorted(set(a) - set(b))
        if neuves: nouvelles.append((e['id'], neuves))
        if any(porte(x) for x in a): refus_porte.append(e['id'])
        elif any('texte coupé' in x for x in a): coupe.append(e['id'])
        else: sans_rien.append(e['id'])
print('alertes nouvelles (absentes avant l’outil) :', len(nouvelles))
for x in nouvelles: print('  ', x)
print('alertes que la porte refuse (toutes déjà là avant) :', len(refus_porte), refus_porte)
print('seulement « texte coupé ? » déjà là :', len(coupe))
print('aucune alerte retenue :', len(sans_rien), dict(collections.Counter(x.split('-C')[0] for x in sans_rien)))
json.dump({'refus_porte': refus_porte, 'texte_coupe': coupe, 'sans_alerte': sans_rien, 'nouvelles': nouvelles}, open(S + 'bilan-alertes.json', 'w'), ensure_ascii=False, indent=1)
