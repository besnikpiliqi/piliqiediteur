sécurité des lignes activée et forcée, avec des politiques, sur chaque table hors Site et Technique (liste de ReglesDIsolation)
SELECT c.relname || ' : ' || CASE WHEN NOT c.relrowsecurity THEN 'sécurité des lignes non activée'
  WHEN NOT c.relforcerowsecurity THEN 'sécurité des lignes non forcée' ELSE 'aucune politique' END
FROM pg_class c JOIN pg_namespace n ON n.oid = c.relnamespace
WHERE n.nspname = 'public' AND c.relkind IN ('r', 'p')
  AND c.relname <> ALL (ARRAY['taux_du_site', 'jobs', 'failed_jobs', 'job_batches', 'cache', 'cache_locks', 'sessions',
                              'migrations', 'password_reset_tokens'])
  AND (NOT c.relrowsecurity OR NOT c.relforcerowsecurity OR NOT EXISTS (SELECT 1 FROM pg_policy p WHERE p.polrelid = c.oid))
