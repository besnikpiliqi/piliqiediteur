instants : timestamptz de précision écrite, sans heure par défaut ; created_at et updated_at NOT NULL ; aucun type refusé
SELECT c.relname || '.' || a.attname || ' : ' || x.faute
FROM pg_attribute a JOIN pg_class c ON c.oid = a.attrelid JOIN pg_namespace n ON n.oid = c.relnamespace
CROSS JOIN LATERAL (
  SELECT 'instant sans fuseau' AS faute WHERE a.atttypid = 'timestamp'::regtype
  UNION ALL SELECT 'instant sans précision écrite' WHERE a.atttypid = 'timestamptz'::regtype AND a.atttypmod = -1
  UNION ALL SELECT 'heure ou jour par défaut en base' WHERE a.atttypid IN ('timestamptz'::regtype, 'timestamp'::regtype, 'date'::regtype) AND a.atthasdef
  UNION ALL SELECT 'created_at ou updated_at nul' WHERE a.attname IN ('created_at', 'updated_at') AND NOT a.attnotnull
  UNION ALL SELECT 'type refusé' WHERE a.atttypid IN ('numeric'::regtype, 'real'::regtype, 'double precision'::regtype, 'json'::regtype, 'money'::regtype)
) x
WHERE n.nspname = 'public' AND c.relkind IN ('r', 'p') AND a.attnum > 0 AND NOT a.attisdropped
