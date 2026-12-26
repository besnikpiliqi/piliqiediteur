droits des rôles : PILIQI sans TRUNCATE, REFERENCES, TRIGGER, TEMPORARY, CREATE ni séquence ; le contrôle lit tout et n'écrit rien
SELECT 'piliqi_app ' || x.droit || ' sur ' || c.relname FROM pg_class c JOIN pg_namespace n ON n.oid = c.relnamespace
CROSS JOIN unnest(ARRAY['TRUNCATE', 'REFERENCES', 'TRIGGER']) AS x(droit)
WHERE n.nspname = 'public' AND c.relkind IN ('r', 'p') AND has_table_privilege('piliqi_app', c.oid, x.droit)
UNION ALL
SELECT 'piliqi_controle ' || x.droit || ' sur ' || c.relname FROM pg_class c JOIN pg_namespace n ON n.oid = c.relnamespace
CROSS JOIN unnest(ARRAY['INSERT', 'UPDATE', 'DELETE', 'TRUNCATE', 'REFERENCES', 'TRIGGER']) AS x(droit)
WHERE n.nspname = 'public' AND c.relkind IN ('r', 'p') AND has_table_privilege('piliqi_controle', c.oid, x.droit)
UNION ALL
SELECT 'piliqi_controle sans SELECT sur ' || c.relname FROM pg_class c JOIN pg_namespace n ON n.oid = c.relnamespace
WHERE n.nspname = 'public' AND c.relkind IN ('r', 'p') AND NOT has_table_privilege('piliqi_controle', c.oid, 'SELECT')
UNION ALL
SELECT 'piliqi_app ' || x.droit || ' sur la séquence ' || c.relname FROM pg_class c JOIN pg_namespace n ON n.oid = c.relnamespace
CROSS JOIN unnest(ARRAY['USAGE', 'UPDATE']) AS x(droit)
WHERE n.nspname = 'public' AND c.relkind = 'S' AND has_sequence_privilege('piliqi_app', c.oid, x.droit)
UNION ALL SELECT 'piliqi_app TEMPORARY sur la base' WHERE has_database_privilege('piliqi_app', current_database(), 'TEMPORARY')
UNION ALL SELECT 'piliqi_app CREATE sur la base' WHERE has_database_privilege('piliqi_app', current_database(), 'CREATE')
UNION ALL SELECT 'piliqi_app CREATE sur le schéma public' WHERE has_schema_privilege('piliqi_app', 'public', 'CREATE')
