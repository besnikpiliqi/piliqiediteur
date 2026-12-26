import re
P='/tmp/claude-0/s/776445562285/scratchpad/plan-parties'
S=P+'/sortie/societe'
fiches=''.join(open(f'{S}/{f}',encoding='utf-8').read() for f in ['charges.donnees.md','charges.donnees-2.md','charges.donnees-3.md','charges.donnees-4.md'])
sortie=open(P+'/travail/charges-verif-3/complement.sortie.txt',encoding='utf-8').read().split('\n')
T=['charges','lignes_de_charge','pieces_de_charge','fichiers_en_controle_societe','types_de_charge_de_la_societe','vehicules_personnels','kilometres_hors_piliqi','trajets']
base=set()
sec=None
for l in sortie:
    if l.startswith('V9 '): sec='idx'; continue
    if l.startswith('V10 '): sec=None; continue
    if l.startswith('V11 '): sec='con'; continue
    if sec and '|' in l:
        parts=[x.strip() for x in l.split('|')]
        if parts[0] in T and len(parts)>=2 and re.match(r'^[a-z0-9_]+$',parts[1]):
            base.add(parts[1])
print('noms dans la base (index, contraintes, déclencheurs, politiques) :',len(base))
absents_fiches=sorted(n for n in base if n not in fiches)
print('dans la base, absents des fiches :',len(absents_fiches))
for n in absents_fiches: print('  ',n)
# noms des fiches qui ressemblent à un objet de ces tables
cand=set(re.findall(r'`((?:'+'|'.join(T)+r')_[a-z0-9_]+)`',fiches))
cand|=set(re.findall(r'`([a-z0-9_]+_(?:idx|pkey|unique|fk))`',fiches))
cand={c for c in cand if any(c.startswith(t+'_') for t in T)}
absents_base=sorted(c for c in cand if c not in base)
print('noms des fiches (préfixe de table) absents de la base :',len(absents_base))
for n in absents_base: print('  ',n)
