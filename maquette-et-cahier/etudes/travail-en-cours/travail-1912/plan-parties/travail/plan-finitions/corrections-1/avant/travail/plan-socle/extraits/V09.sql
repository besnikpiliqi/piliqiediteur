clé primaire, id GENERATED ALWAYS AS IDENTITY, uuid NOT NULL DEFAULT uuidv7() et dans une unicité
SELECT c.relname || ' : ' || x.faute FROM pg_class c JOIN pg_namespace n ON n.oid = c.relnamespace
CROSS JOIN LATERAL (
  SELECT 'sans clé primaire' AS faute WHERE NOT EXISTS (SELECT 1 FROM pg_constraint k WHERE k.conrelid = c.oid AND k.contype = 'p')
  UNION ALL SELECT 'id sans GENERATED ALWAYS AS IDENTITY'
   WHERE EXISTS (SELECT 1 FROM pg_attribute a WHERE a.attrelid = c.oid AND a.attname = 'id' AND a.atttypid = 'bigint'::regtype AND a.attidentity <> 'a')
  UNION ALL SELECT 'uuid sans unicité'
   WHERE EXISTS (SELECT 1 FROM pg_attribute a WHERE a.attrelid = c.oid AND a.attname = 'uuid' AND NOT a.attisdropped)
     AND NOT EXISTS (SELECT 1 FROM pg_index i JOIN pg_attribute a ON a.attrelid = i.indrelid AND a.attname = 'uuid'
                     WHERE i.indrelid = c.oid AND i.indisunique AND i.indpred IS NULL AND a.attnum = ANY (i.indkey::int2[]))
  UNION ALL SELECT 'uuid sans NOT NULL DEFAULT uuidv7()'
   WHERE EXISTS (SELECT 1 FROM pg_attribute a LEFT JOIN pg_attrdef d ON d.adrelid = a.attrelid AND d.adnum = a.attnum
                 WHERE a.attrelid = c.oid AND a.attname = 'uuid' AND NOT a.attisdropped
                   AND (NOT a.attnotnull OR a.atttypid <> 'uuid'::regtype OR pg_get_expr(d.adbin, d.adrelid) IS DISTINCT FROM 'uuidv7()'))
) x
WHERE n.nspname = 'public' AND c.relkind IN ('r', 'p')
