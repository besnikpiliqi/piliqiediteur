import re, sys, json, glob, os
P = '/tmp/claude-0/s/776445562285/scratchpad/plan-parties'
O = P + '/travail/factures-correction-2/avant-origine'
S = P + '/sortie/etablissement'
def lire(d, noms):
    return {n: open(f'{d}/{n}', encoding='utf-8').read() for n in noms if os.path.exists(f'{d}/{n}')}
orig = lire(O, ['factures.md','factures.ecrans.md','factures.donnees.md','factures.donnees-2.md','factures.donnees-3.md'])
cur = lire(S, ['factures.md','factures.ecrans.md','factures.ecrans-2.md','factures.donnees.md','factures.donnees-2.md','factures.donnees-3.md','factures.donnees-4.md'])
O_all = '\n'.join(orig.values()); C_all = '\n'.join(cur.values())

def blocs(t, niveau='###'):
    res = {}
    parts = re.split(r'(?m)^(#{2,3} .*)$', t)
    for k in range(1, len(parts), 2):
        res.setdefault(parts[k].strip(), []).append(parts[k+1])
    return res

# 1. écrans : lignes Vu par / Pages / Boutons
def ecrans(t):
    r = {}
    for m in re.finditer(r'(?m)^### ((?:[A-Z]\d+\.\d+)[^\n]*)\n(.*?)(?=^#{2,3} |\Z)', t, re.S):
        code = m.group(1).split(' ')[0]
        lignes = [l for l in m.group(2).split('\n') if l.strip()]
        r[code] = (m.group(1), lignes)
    return r
eo = ecrans(orig['factures.ecrans.md']); ec = {}
for n in ('factures.ecrans.md', 'factures.ecrans-2.md'):
    ec.update(ecrans(cur[n]))
print('ECRANS origine', len(eo), 'actuels', len(ec))
tot_o = tot_c = 0
for code, (titre, lo) in eo.items():
    if code not in ec:
        print('  ECRAN DISPARU', code); continue
    titre2, lc = ec[code]
    if titre != titre2: print('  TITRE CHANGE', code, '|', titre, '|', titre2)
    for l in lo:
        if l not in lc: print('  LIGNE DISPARUE', code, '|', l[:300])
    for l in lc:
        if l not in lo: print('  LIGNE AJOUTEE', code, '|', l[:300])
    bo = [l for l in lo if l.startswith('- Boutons (')]; bc = [l for l in lc if l.startswith('- Boutons (')]
    for l in bo: tot_o += int(re.match(r'- Boutons \((\d+)\)', l).group(1))
    for l in bc: tot_c += int(re.match(r'- Boutons \((\d+)\)', l).group(1))
for code in ec:
    if code not in eo: print('  ECRAN NOUVEAU', code)
print('Total boutons origine', tot_o, 'actuel', tot_c)

# 2. familles de boutons : lignes de tableau
def familles(t):
    m = re.search(r'(?ms)^## Familles de boutons\n(.*?)(?=^## |\Z)', t)
    rows = {}
    if not m: return rows
    for l in m.group(1).split('\n'):
        if l.startswith('| ') and not l.startswith('|---') and not l.startswith('| Famille') and not l.startswith('| Code'):
            c = l.split('|')[1].strip()
            rows[c] = l
    return rows
fo = familles(orig['factures.ecrans.md']); fc = familles(cur['factures.ecrans.md'])
print('FAMILLES origine', len(fo), 'actuelles', len(fc))
for c, l in fo.items():
    if c not in fc: print('  FAMILLE DISPARUE', c, l[:200])
    elif fc[c] != l: print('  FAMILLE CHANGEE', c, '\n     O:', l, '\n     C:', fc[c])
for c in fc:
    if c not in fo: print('  FAMILLE NOUVELLE', c, fc[c][:200])
