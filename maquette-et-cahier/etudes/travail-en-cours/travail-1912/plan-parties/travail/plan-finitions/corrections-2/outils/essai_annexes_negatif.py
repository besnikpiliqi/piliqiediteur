"""Essais négatifs de travail/plan-socle/outils/essai_annexes.py : chaque altération de l'annexe 3 (V09) sur une copie
doit arrêter l'outil par une assertion ; la copie sans altération doit passer. Tout se fait dans
corrections-2/essai-annexes-negatif/ (racine de copie et outil copié, son seul chemin P changé).
Usage : python3 -I -B essai_annexes_negatif.py"""
import os
import shutil
import subprocess

P = '/tmp/claude-0/s/776445562285/scratchpad/plan-parties'
D = f'{P}/travail/plan-finitions/corrections-2/essai-annexes-negatif'
OUTIL = open(f'{P}/travail/plan-socle/outils/essai_annexes.py', encoding='utf-8').read()
assert OUTIL.count(f"P = '{P}'") == 1
D3 = open(f'{P}/sortie/commun/tables-de-la-base.donnees-3.md', encoding='utf-8').read()
L5 = "ARRAY['sessions', 'cache', 'cache_locks', 'job_batches', 'notifications']"
cas = {
    'temoin': D3,
    'sans-notifications-dans-la-liste': D3.replace(L5, "ARRAY['sessions', 'cache', 'cache_locks', 'job_batches']"),
    'table-de-plus-dans-la-liste': D3.replace(L5, "ARRAY['sessions', 'cache', 'cache_locks', 'job_batches', 'notifications', 'sessions_editeur']"),
    'id-hors-uuid-autre-table': D3.replace("   WHERE c.relname = 'notifications'\n", "   WHERE c.relname = 'sessions_editeur'\n"),
    'id-hors-uuid-sans-type': D3.replace("AND a.atttypid <> 'uuid'::regtype)", "AND a.atttypid NOT IN ('uuid'::regtype, 'bigint'::regtype))"),
    'titre-sans-regle-58': D3.replace(' ; id uuid de notifications seule, tables-de-la-base.md:58)', ')'),
}
for nom, texte in cas.items():
    if nom != 'temoin':
        assert texte != D3, nom
    r = f'{D}/{nom}'
    os.makedirs(f'{r}/travail/plan-socle/outils', exist_ok=True)
    os.makedirs(f'{r}/sortie/commun', exist_ok=True)
    os.makedirs(f'{r}/decoupage', exist_ok=True)
    shutil.copy(f'{P}/travail/plan-socle/essai-socle.sql', f'{r}/travail/plan-socle/essai-socle.sql')
    shutil.copy(f'{P}/decoupage/autres.json', f'{r}/decoupage/autres.json')
    for f in ('tables-de-la-base.md', 'tables-de-la-base.donnees.md', 'tables-de-la-base.donnees-2.md'):
        shutil.copy(f'{P}/sortie/commun/{f}', f'{r}/sortie/commun/{f}')
    open(f'{r}/sortie/commun/tables-de-la-base.donnees-3.md', 'w', encoding='utf-8').write(texte)
    open(f'{r}/travail/plan-socle/outils/essai_annexes.py', 'w', encoding='utf-8').write(OUTIL.replace(f"P = '{P}'", f"P = '{r}'"))
    p = subprocess.run(['python3', '-I', '-B', f'{r}/travail/plan-socle/outils/essai_annexes.py'], capture_output=True, text=True)
    derniere = (p.stderr.strip().split('\n') or [''])[-1][:160]
    print(f'{nom}\tcode={p.returncode}\t{p.stdout.strip() or derniere}')
