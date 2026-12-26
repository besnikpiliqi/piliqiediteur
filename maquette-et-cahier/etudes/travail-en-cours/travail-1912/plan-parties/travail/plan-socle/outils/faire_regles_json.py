"""Écrit sortie/commun/tables-de-la-base.regles.json et sortie/commun/securite-de-la-base.regles.json : les ids rangés
dans chacun de ces deux communs par le découpage (donnees/regles-par-partie.tsv), groupés sous le titre « ## » de
tables-de-la-base.md qui les précède, dans l'ordre du fichier (chaque sous-puce après sa mère)."""
import csv, json, subprocess, sys

P = '/tmp/claude-0/s/776445562285/scratchpad/plan-parties'
COMMIT = '84734c3d'
texte = subprocess.run(['git', '-C', '/home/user/piliqiediteur', 'show', f'{COMMIT}:.claude/rules/tables-de-la-base.md'],
                       capture_output=True, text=True, check=True).stdout.split('\n')
for pid in ('commun/tables-de-la-base', 'commun/securite-de-la-base'):
    ids = []
    with open(f'{P}/donnees/regles-par-partie.tsv', encoding='utf-8') as f:
        for r in csv.reader(f, delimiter='\t', quoting=csv.QUOTE_NONE):
            if len(r) > 1 and r[1] == pid:
                ids.append(r[0])
    nums = sorted(int(i.split(':')[1]) for i in ids if i.startswith('tables-de-la-base.md:'))
    assert len(nums) == len(ids), 'id hors de tables-de-la-base.md'
    groupes = []
    for n in nums:
        t = None
        for k in range(n, 0, -1):
            if texte[k - 1].startswith('## '):
                t = texte[k - 1][3:].strip()
                break
        if t is None:
            sys.exit(f'ligne {n} sans titre')
        if not texte[n - 1].strip():
            sys.exit(f'ligne {n} vide')
        if not groupes or groupes[-1]['sous_titre'] != t:
            groupes.append({'sous_titre': t, 'ids': []})
        groupes[-1]['ids'].append(f'tables-de-la-base.md:{n}')
    with open(f'{P}/sortie/{pid}.regles.json', 'w', encoding='utf-8') as f:
        json.dump(groupes, f, ensure_ascii=False, indent=1)
        f.write('\n')
    print(pid, len(ids), 'ids ;', ', '.join(f"{g['sous_titre']} ({len(g['ids'])})" for g in groupes))
