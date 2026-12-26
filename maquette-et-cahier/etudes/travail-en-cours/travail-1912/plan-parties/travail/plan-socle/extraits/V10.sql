noms : contrainte, index, déclencheur et politique commencent par leur table ; déclencheur <table>_<rang>_<sujet>
SELECT x.sorte || ' ' || x.nom || ' (' || c.relname || ') : nom hors du modèle'
FROM (SELECT 'contrainte' AS sorte, con.conname::text AS nom, con.conrelid AS rel FROM pg_constraint con WHERE con.conrelid <> 0 AND con.contype <> 'n'
      UNION ALL SELECT 'index', ic.relname::text, i.indrelid FROM pg_index i JOIN pg_class ic ON ic.oid = i.indexrelid
      UNION ALL SELECT 'déclencheur', t.tgname::text, t.tgrelid FROM pg_trigger t WHERE NOT t.tgisinternal
      UNION ALL SELECT 'politique', p.polname::text, p.polrelid FROM pg_policy p) x
JOIN pg_class c ON c.oid = x.rel JOIN pg_namespace n ON n.oid = c.relnamespace
WHERE n.nspname = 'public'
  AND (left(x.nom, length(c.relname) + 1) <> c.relname || '_'
       OR (x.sorte = 'déclencheur' AND x.nom !~ ('^' || c.relname || '_[0-9]{2}_[a-z0-9_]+$')))
