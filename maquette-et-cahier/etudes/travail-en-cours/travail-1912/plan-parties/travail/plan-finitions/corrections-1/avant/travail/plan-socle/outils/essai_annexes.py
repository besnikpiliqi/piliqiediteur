"""Construit travail/plan-socle/essai-annexes.sql : les blocs SQL des annexes de commun/tables-de-la-base, pris tels
qu'ils sont écrits (ce que les parties recopieront), lancés dans l'ordre d'une vraie base nommée piliqi :
1. le script d'installation de tables-de-la-base.donnees.md (superutilisateur), tel quel ;
2. les premières migrations (annexe 2, bloc 1), sous le rôle des migrations ;
3. les squelettes des tables (section 2 de l'essai du socle), qui ne sont pas dans les annexes, hors les tables
   techniques de Laravel, dont la forme de l'annexe 1 est vérifiée identique à celle de cette section ;
4. les autres blocs de l'annexe 2 (jour, gardes de L04 et de L50) et les formes de l'annexe 3 (lien, effacement,
   recherche), sous le rôle des migrations ;
5. chaque requête V01 à V14 de l'annexe 3, sous le rôle du contrôle, comptée.
Lancé par lancer-essai-annexes.sh avec ON_ERROR_STOP : la moindre erreur arrête tout. Usage : python3 -I essai_annexes.py"""
import re

P = '/tmp/claude-0/s/776445562285/scratchpad/plan-parties'
T = f'{P}/travail/plan-socle'
C = f'{P}/sortie/commun'
E = open(f'{T}/essai-socle.sql', encoding='utf-8').read().split('\n')


def blocs(f):
    return re.findall(r'```sql\n(.*?)```', open(f'{C}/{f}', encoding='utf-8').read(), re.S)


def ligne(motif):
    return next(k for k, l in enumerate(E) if l.startswith(motif))


d1 = [b for b in blocs('tables-de-la-base.donnees.md') if 'CREATE ROLE piliqi_migrations' in b]
d2 = blocs('tables-de-la-base.donnees-2.md')
d3 = blocs('tables-de-la-base.donnees-3.md')
assert len(d1) == 1, len(d1)
assert len(d2) == 4, len(d2)
assert len(d3) == 3 + 14, len(d3)
variables = [l for l in E[:ligne("\\echo '=== 0.")] if l.startswith('\\set ') and 'ON_ERROR_STOP' not in l]
b = ligne("\\echo '=== 2. Tables")
c = ligne("\\echo '=== 3. Fonctions communes")
out = ['\\set ON_ERROR_STOP on'] + variables
out += ["\\echo '=== 1. script d''installation (tables-de-la-base.donnees.md), superutilisateur ==='", d1[0]]
out += ["\\echo '=== 2. premières migrations (annexe 2, bloc 1), rôle des migrations ==='", '\\c piliqi piliqi_migrations',
        d2[0]]
# les droits donnés au rôle d'essai essai_ecrivain (essai D01 et D02, une ligne chacun) restent à l'essai du socle
squelettes = [l for l in E[b + 1:c] if 'essai_ecrivain' not in l]
# la forme des tables techniques de Laravel (annexe 1) est, mot pour mot, celle que passe l'essai du socle (section 2)
d1t = [x for x in blocs('tables-de-la-base.donnees.md') if 'CREATE TABLE jobs (' in x]
assert len(d1t) == 1, len(d1t)
assert d1t[0] in '\n'.join(E[b + 1:c]), "annexe 1 : tables techniques autres que celles de la section 2 de l'essai"
assert all(l.rstrip().endswith(';') for l in E[b + 1:c] if 'essai_ecrivain' in l)
out += ["\\echo '=== 3. squelettes des tables (section 2 de l''essai du socle) ==='"] + squelettes
for k, blk in enumerate(d2[1:], 2):
    out += [f"\\echo '=== 4. annexe 2, bloc {k} ==='", blk]
for k, blk in enumerate(d3[:3], 1):
    out += [f"\\echo '=== 4. annexe 3, bloc {k} ==='", blk]
out += ["\\echo '=== 5. requêtes V01 à V14 (annexe 3), rôle du contrôle ==='", '\\c piliqi piliqi_controle']
for k, blk in enumerate(d3[3:], 1):
    q = blk.strip().rstrip(';')
    out.append(f"SELECT 'V{k:02d}' AS controle, count(*) AS lignes FROM (\n{q}\n) q;")
out.append("\\echo '=== fin : tous les blocs des annexes sont passés tels quels ==='")
open(f'{T}/essai-annexes.sql', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print('essai-annexes.sql :', len(d1) + len(d2) + len(d3), 'blocs des annexes ;', len(out), 'morceaux')
