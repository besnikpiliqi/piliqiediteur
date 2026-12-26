"""Construit travail/plan-socle/essai-annexes.sql : les blocs SQL des annexes de commun/tables-de-la-base, pris tels
qu'ils sont écrits (ce que les parties recopieront), lancés dans l'ordre d'une vraie base nommée piliqi :
1. le script d'installation de tables-de-la-base.donnees.md (superutilisateur), tel quel ;
2. les premières migrations (annexe 2, bloc 1), sous le rôle des migrations ;
3. les squelettes des tables (section 2 de l'essai du socle), qui ne sont pas dans les annexes, hors les tables
   techniques de Laravel, dont la forme de l'annexe 1 est vérifiée identique à celle de cette section ;
4. les autres blocs de l'annexe 2 (jour, gardes de L04 et de L50) et les formes de l'annexe 3 (lien, effacement,
   recherche), sous le rôle des migrations ;
5. chaque requête V01 à V14 de l'annexe 3, sous le rôle du contrôle, comptée.
Avant d'écrire, il vérifie que la liste de V01 est taux_du_site et les tables techniques du découpage (decoupage/autres.json),
que celle de V09 est celle des quatre clés texte de tables-de-la-base.md:44, et que V09 laisse son id uuid à la seule table
que nomme tables-de-la-base.md:58 (notifications), en refusant tout autre type à son id.
Lancé par lancer-essai-annexes.sh avec ON_ERROR_STOP : la moindre erreur arrête tout. Usage : python3 -I essai_annexes.py"""
import re

P = '/tmp/claude-0/s/776445562285/scratchpad/plan-parties/travail/plan-finitions/corrections-2/essai-annexes-negatif/sans-notifications-dans-la-liste'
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
# V01 excepte la liste Technique de ReglesDIsolation : taux_du_site (Site) et chaque table technique du découpage
# (decoupage/autres.json, « tables_techniques »), ni plus ni moins ; V09 laisse leur clé texte aux quatre tables que nomme
# tables-de-la-base.md:44 (au commit des règles de la partie), ni plus ni moins, et son id uuid à la seule table que
# tables-de-la-base.md:58 garde dans la forme de Laravel, ni plus ni moins
import json  # noqa: E402
import subprocess  # noqa: E402


def liste_sql(bloc_sql, avant):
    m = re.search(re.escape(avant) + r" <> ALL \(ARRAY\[([^\]]*)\]\)", bloc_sql)
    assert m, avant
    return set(re.findall(r"'([a-z_]+)'", m.group(1)))


techniques = {x['table'] for x in json.load(open(f'{P}/decoupage/autres.json', encoding='utf-8'))['tables_techniques']}
assert liste_sql(d3[3], 'c.relname') == {'taux_du_site'} | techniques, (liste_sql(d3[3], 'c.relname'), techniques)
sha = re.search(r'Règles au commit : `([0-9a-f]+)`', open(f'{C}/tables-de-la-base.md', encoding='utf-8').read()).group(1)
regles = subprocess.run(['git', '-C', '/home/user/piliqiediteur', 'show', f'{sha}:.claude/rules/tables-de-la-base.md'],
                        capture_output=True, text=True, check=True).stdout.split('\n')
regle = regles[44 - 1]
assert 'gardent la clé texte' in regle, regle
cles_texte = set(re.findall(r'`([a-z_]+)`', regle.split(';')[-1].split('gardent la clé texte')[0]))
assert cles_texte == {'sessions', 'cache', 'cache_locks', 'job_batches'}, cles_texte
assert liste_sql(d3[3 + 8], 'c.relname') == cles_texte, liste_sql(d3[3 + 8], 'c.relname')
regle58 = regles[58 - 1]
m58 = re.search(r'Seule `([a-z_]+)`, de niveau [^:]*, garde la forme de Laravel : `id uuid` donné par Laravel', regle58)
assert m58, regle58
table_uuid = m58.group(1)
assert table_uuid == 'notifications', table_uuid
v09 = d3[3 + 8]
listes = [set(re.findall(r"'([a-z_]+)'", x)) for x in re.findall(r"c\.relname <> ALL \(ARRAY\[([^\]]*)\]\)", v09)]
assert listes == [cles_texte, cles_texte | {table_uuid}], listes
assert re.findall(r"c\.relname = '([a-z_]+)'", v09) == [table_uuid], re.findall(r"c\.relname = '([a-z_]+)'", v09)
assert ("  UNION ALL SELECT 'id hors uuid'\n   WHERE c.relname = '" + table_uuid + "'\n"
        "     AND EXISTS (SELECT 1 FROM pg_attribute a WHERE a.attrelid = c.oid AND a.attname = 'id' AND NOT a.attisdropped "
        "AND a.atttypid <> 'uuid'::regtype)\n") in v09, "V09 : « id hors uuid » de la table de tables-de-la-base.md:58"
titre_v09 = re.search(r'^### V09 : (.*)$', open(f'{C}/tables-de-la-base.donnees-3.md', encoding='utf-8').read(), re.M).group(1)
assert f'id uuid de {table_uuid} seule, tables-de-la-base.md:58' in titre_v09, titre_v09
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
