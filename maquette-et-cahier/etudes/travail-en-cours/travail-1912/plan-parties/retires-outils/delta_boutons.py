"""Boutons qui enregistrent dans un relevé et pas encore dits dans plan/ : python3 -I outils/delta_boutons.py <dossier du relevé> [lot…]"""
import importlib.util, json, os, re, sys
P = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); D, lots = sys.argv[1], sys.argv[2:] or list('ABCDEF')
sp = importlib.util.spec_from_file_location('b', P + '/outils/partie_brouillon.py'); sys.argv = ['b']; B = importlib.util.module_from_spec(sp); sp.loader.exec_module(B)
for L in lots:
    n = 0
    for pid in open(f'{P}/travail/lot-{L}.txt').read().split():
        f = f'{D}/{pid}.ecrans.json'
        if not os.path.exists(f): continue
        g = B.gestes_et_liens(json.load(open(f, encoding='utf-8'))['ecrans'], pid)[0]; s = open(f'{P}/plan/{pid}.md', encoding='utf-8').read().split('<!-- RÈGLES -->')[0]
        noms = {l.split('|')[1].strip() for l in s.split('\n') if l.startswith('| ')}; noms |= {x.split(' (')[0] for x in noms}; noms |= set(re.findall(r'^- (.+)$', s, re.M))
        x = [b for b in g if b not in noms]; n += len(x)
        if x: print(L, pid, len(x), ' ; '.join(f'{b} [{", ".join(sorted(g[b][0])[:3])}]' for b in x)[:1500])
    print('==', L, n)
