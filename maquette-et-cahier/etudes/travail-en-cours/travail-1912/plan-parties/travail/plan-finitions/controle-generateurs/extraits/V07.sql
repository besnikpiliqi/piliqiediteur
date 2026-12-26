chaque clé étrangère : RESTRICT, composée (etablissement_id, …) vers une table d'un établissement, (societe_id, …) vers une autre table d'une société, avec son index
SELECT c.relname || '.' || con.conname || ' : ' || x.faute
FROM pg_constraint con JOIN pg_class c ON c.oid = con.conrelid JOIN pg_namespace n ON n.oid = c.relnamespace
CROSS JOIN LATERAL (
  SELECT 'ON DELETE autre que RESTRICT' AS faute WHERE con.confdeltype <> 'r'
  UNION ALL SELECT 'vise une table d''une société sans sa colonne societe_id'
   WHERE EXISTS (SELECT 1 FROM pg_attribute a WHERE a.attrelid = con.confrelid AND a.attname = 'societe_id' AND NOT a.attisdropped)
     AND NOT EXISTS (SELECT 1 FROM pg_attribute a WHERE a.attrelid = con.confrelid AND a.attname = 'societe_id' AND a.attnum = ANY (con.confkey))
     AND NOT EXISTS (SELECT 1 FROM pg_attribute a WHERE a.attrelid = con.confrelid AND a.attname = 'etablissement_id' AND a.attnotnull AND NOT a.attisdropped)
     AND NOT (con.confrelid = 'public.users'::regclass
              AND EXISTS (SELECT 1 FROM pg_trigger t WHERE t.tgrelid = con.conrelid AND NOT t.tgisinternal AND t.tgname ~ '^[a-z0-9_]+_[0-9]{2}_auteur'))
  UNION ALL SELECT 'vise une table d''un établissement sans sa colonne etablissement_id'
   WHERE EXISTS (SELECT 1 FROM pg_attribute a WHERE a.attrelid = con.confrelid AND a.attname = 'etablissement_id' AND a.attnotnull AND NOT a.attisdropped)
     AND NOT EXISTS (SELECT 1 FROM pg_attribute a WHERE a.attrelid = con.confrelid AND a.attname = 'etablissement_id' AND a.attnum = ANY (con.confkey))
  UNION ALL SELECT 'sans index qui commence par ses colonnes'
   WHERE NOT EXISTS (SELECT 1 FROM pg_index i WHERE i.indrelid = con.conrelid
       AND (i.indpred IS NULL OR pg_get_expr(i.indpred, i.indrelid) ~ '^\(\w+ IS NOT NULL\)$')
       AND i.indnkeyatts >= cardinality(con.conkey)
       AND (SELECT array_agg(k ORDER BY k) FROM unnest((i.indkey::int2[])[0:cardinality(con.conkey) - 1]) AS k)
         = (SELECT array_agg(k ORDER BY k) FROM unnest(con.conkey) AS k))
) x
WHERE con.contype = 'f' AND n.nspname = 'public'
