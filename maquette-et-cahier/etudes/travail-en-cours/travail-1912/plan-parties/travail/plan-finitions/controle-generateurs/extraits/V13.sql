chaque table qui porte etablissement_id le vise par (societe_id, etablissement_id) → etablissements (societe_id, id)
SELECT c.relname || ' : etablissement_id sans clé (societe_id, etablissement_id)' FROM pg_class c JOIN pg_namespace n ON n.oid = c.relnamespace
WHERE n.nspname = 'public' AND c.relkind IN ('r', 'p')
  AND EXISTS (SELECT 1 FROM pg_attribute a WHERE a.attrelid = c.oid AND a.attname = 'etablissement_id' AND NOT a.attisdropped)
  AND NOT EXISTS (SELECT 1 FROM pg_constraint con WHERE con.conrelid = c.oid AND con.contype = 'f' AND con.confrelid = 'public.etablissements'::regclass
     AND (SELECT array_agg(a.attname::text ORDER BY a.attname) FROM pg_attribute a WHERE a.attrelid = c.oid AND a.attnum = ANY (con.conkey)) = ARRAY['etablissement_id', 'societe_id'])
