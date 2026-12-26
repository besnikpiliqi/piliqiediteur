import sys
p, techf = sys.argv[1], sys.argv[2]
t = open(p, encoding='utf-8').read()
tech = open(techf, encoding='utf-8').read()
def rep(a, b):
    global t
    assert t.count(a) == 1, (t.count(a), a[:80])
    t = t.replace(a, b)
rep("(`travail/plan-socle/essai-socle.sql`, PostgreSQL 18, grappe jetable : 213 vérifications, aucune erreur ;",
    "(`travail/plan-socle/essai-socle.sql`, PostgreSQL 18, grappe jetable : 238 vérifications, aucune erreur ;")
rep("-- Site et Technique : aucune sécurité au niveau des lignes ; Site : GRANT SELECT seul (INSERT si une commande de l'éditeur l'écrit).",
    "-- Site et Technique : aucune sécurité au niveau des lignes ; Site : GRANT SELECT seul (INSERT si une commande de l'éditeur l'écrit) ;\n-- Technique : GRANT SELECT, INSERT, UPDATE, DELETE (« Tables techniques de Laravel »).")
rep("- Table en ajout seul (journal d'audit,",
    "- Table technique de Laravel : `GRANT SELECT, INSERT, UPDATE, DELETE`, sans sécurité au niveau des lignes ni politique (« Tables techniques de Laravel »).\n- Table en ajout seul (journal d'audit,")
rep("`UNIQUE (uuid)` seul pour une table sans société (Racine `societes`, Éditeur) ;",
    "`UNIQUE (uuid)` seul pour une table sans société (Racine `societes`, Éditeur, Technique `failed_jobs`) ;")
section = """## Tables techniques de Laravel

Niveau Technique (tables-de-la-base.md:32) : la forme des six tables est ici ; leur usage (file, purges planifiées, sessions et appareils), dans commun/outillage et acces/connexion, qui la recopient ; acces/connexion ajoute à `sessions`, dans sa fiche, la colonne du poste d'ouverture par son uuid (connexion-et-securite.md:77), sur les mêmes conventions. Bloc passé tel quel par l'essai du socle (section 2, essai T21) :

```sql
""" + tech + """```

- Clés : `jobs` et `failed_jobs` en identité `GENERATED ALWAYS`, les quatre autres avec la clé texte que Laravel écrit (tables-de-la-base.md:44) ; aucune clé étrangère ; V01 les excepte par la liste de `ReglesDIsolation`, V12 ne lit que les tables sous sécurité des lignes.
- Droits : jamais `TRUNCATE` ; `cache:clear`, `queue:clear` et les purges passent par `DELETE` (tables-de-la-base.md:162, essai T21).
- `failed_jobs` : `uuid` de type `uuid`, que Laravel donne en texte ; `failed_at` sans heure par défaut, écrit par Laravel (V08) ; dans `exception`, le fournisseur des tâches en échec de PILIQI écrit la classe et la trace, jamais le message (tables-de-la-base.md:32), celui de Laravel écrivant l'exception entière.
- Instants que Laravel écrit en secondes depuis 1970 : `bigint` borné `>= 0`, jamais `integer`, qui déborde le 19 janvier 2038 (dès 2028 pour une échéance du cache à dix ans) ; charges sérialisées (`payload`, `exception`, `value`, `failed_job_ids`, `options`) : `text` sans longueur maximale ; écarts à tables-de-la-base.md:78 et tables-de-la-base.md:80 (section 9, point « instants et charges des tables techniques »).
- Index, chacun pour une lecture de Laravel : la file par (queue, id) ; les purges par `failed_at`, `finished_at`, `created_at`, `expiration` et `last_activity` ; les sessions d'un compte par `user_id` (connexion-et-securite.md:58).
- Nuls : `reserved_at`, `cancelled_at` et `finished_at` tant que la tâche ou le lot n'en est pas là ; `user_id` avant la connexion ; `ip_address` et `user_agent` hors d'une requête.

## Registre des tables et vérification de chaque nuit
"""
rep("## Registre des tables et vérification de chaque nuit\n", section)
open(p, 'w', encoding='utf-8').write(t)
print(len(t))
