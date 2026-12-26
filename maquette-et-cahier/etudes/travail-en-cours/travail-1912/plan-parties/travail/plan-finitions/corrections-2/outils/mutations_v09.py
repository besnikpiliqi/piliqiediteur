"""Altérations de V09 dans des copies de l'essai du socle (corrections-2/mutations/), jamais dans le plan : chacune
doit arrêter l'essai sur l'ÉCHEC attendu. Écrit mutations/M<n>.sql et mutations/attendus.tsv.
M1 : V09 d'avant cette correction (ni exception de notifications, ni « id hors uuid ») ;
M2 : notifications exceptée par son nom seul, sans « id hors uuid » ;
M3 : tout id uuid accepté, quelle que soit la table ;
M4 : « id hors uuid » qui accepte aussi un id bigint de notifications ;
M5 : notifications ôtée de la section 2 (l'essai ne prouverait plus la forme de tables-de-la-base.md:58).
Usage : python3 -I -B mutations_v09.py"""
import os
import sys

P = '/tmp/claude-0/s/776445562285/scratchpad/plan-parties'
SRC = f'{P}/travail/plan-socle/essai-socle.sql'
AVANT = f'{P}/travail/plan-finitions/corrections-2/avant/travail/plan-socle/essai-socle.sql'
D = f'{P}/travail/plan-finitions/corrections-2/mutations'
t = open(SRC, encoding='utf-8').read()
a = open(AVANT, encoding='utf-8').read()


def bloc_v09(texte):
    i = texte.index("('V09', ")
    j = texte.index("('V10', ", i)
    return texte[i:j]


def une_fois(texte, avant, apres):
    if texte.count(avant) != 1:
        sys.exit(f'{texte.count(avant)} fois : {avant[:100]!r}')
    return texte.replace(avant, apres)


NOUVEAU = bloc_v09(t)
LISTE5 = "ARRAY['sessions', 'cache', 'cache_locks', 'job_batches', 'notifications']"
LISTE4 = "ARRAY['sessions', 'cache', 'cache_locks', 'job_batches']"
UUID = ("  UNION ALL SELECT 'id hors uuid'\n   WHERE c.relname = 'notifications'\n"
        "     AND EXISTS (SELECT 1 FROM pg_attribute a WHERE a.attrelid = c.oid AND a.attname = 'id' AND NOT a.attisdropped "
        "AND a.atttypid <> 'uuid'::regtype)\n")
mutations = {
    'M1': (t.replace(NOUVEAU, bloc_v09(a)), 'V01 à V14 : zéro faute sur la base de l\'essai'),
    'M2': (une_fois(t, UUID, ''), 'V09 refuse notifications avec un id texte'),
    'M3': (une_fois(une_fois(t, UUID, ''), LISTE5 + ")\n     AND EXISTS (SELECT 1 FROM pg_attribute a WHERE a.attrelid = c.oid "
                    "AND a.attname = 'id' AND NOT a.attisdropped AND a.atttypid <> 'bigint'::regtype)",
                    LISTE4 + ")\n     AND EXISTS (SELECT 1 FROM pg_attribute a WHERE a.attrelid = c.oid "
                    "AND a.attname = 'id' AND NOT a.attisdropped AND a.atttypid NOT IN ('bigint'::regtype, 'uuid'::regtype))"),
           'V09 refuse un id uuid hors de notifications'),
    'M4': (une_fois(t, "AND a.atttypid <> 'uuid'::regtype)\n", "AND a.atttypid NOT IN ('uuid'::regtype, 'bigint'::regtype))\n"),
           'V09 refuse notifications avec un id bigint'),
}
i = t.index('-- Société et établissement : notifications (commun/cloche, L06)')
j = t.index('-- Société et établissement : tetes_journal_audit', i)
mutations['M5'] = (t[:i] + t[j:], 'ALTER TABLE notifications')
os.makedirs(D, exist_ok=True)
with open(f'{D}/attendus.tsv', 'w', encoding='utf-8') as fh:
    for k, (texte, attendu) in mutations.items():
        assert texte != t, k
        open(f'{D}/{k}.sql', 'w', encoding='utf-8').write(texte)
        fh.write(f'{k}\t{attendu}\n')
        print(k, 'écrit ; attendu :', attendu)
