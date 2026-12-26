import json, csv, re
P = '/tmp/claude-0/s/776445562285/scratchpad/plan-parties'
R = '/home/user/piliqiediteur/.claude/rules'
d = json.load(open(f'{P}/sortie/societe/charges.tables-proposees.json', encoding='utf-8'))
parties = json.load(open(f'{P}/donnees/parties.json', encoding='utf-8'))['parties']
tpp = {}
for r in csv.DictReader(open(f'{P}/donnees/tables-par-partie.tsv', encoding='utf-8'), delimiter='\t'):
    tpp.setdefault(r.get('table') or list(r.values())[0], []).append(r)
cols = open(f'{P}/donnees/tables-par-partie.tsv', encoding='utf-8').readline().strip().split('\t')
print('colonnes de tables-par-partie.tsv :', cols)
for e in d:
    f, n = e['regle'].rsplit(':', 1)
    lignes = open(f'{R}/{f}', encoding='utf-8').read().split('\n')
    ligne = lignes[int(n) - 1]
    ok_ext = e['extrait'] in ligne
    ok_p = e['partie_proprietaire'] in parties
    dbl = tpp.get(e['table'])
    print(f"{e['table']:32} règle {e['regle']:38} extrait={'oui' if ok_ext else 'NON'} propriétaire={e['partie_proprietaire']} ({'existe' if ok_p else 'ABSENTE'}) déjà connue={'oui: ' + str([x.get('partie') for x in dbl]) if dbl else 'non'}")
