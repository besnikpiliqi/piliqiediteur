chaque droit du rôle de PILIQI sur une table sous sécurité des lignes a sa politique
SELECT c.relname || ' : droit ' || d.droit || ' sans politique du rôle de PILIQI'
FROM pg_class c JOIN pg_namespace n ON n.oid = c.relnamespace
CROSS JOIN (VALUES ('SELECT', 'r'), ('INSERT', 'a'), ('UPDATE', 'w'), ('DELETE', 'd')) AS d(droit, cmd)
WHERE n.nspname = 'public' AND c.relkind IN ('r', 'p') AND c.relrowsecurity
  AND (CASE WHEN d.droit = 'DELETE' THEN has_table_privilege('piliqi_app', c.oid, d.droit) ELSE has_any_column_privilege('piliqi_app', c.oid, d.droit) END)
  AND NOT EXISTS (SELECT 1 FROM pg_policy p WHERE p.polrelid = c.oid AND p.polcmd = d.cmd AND 'piliqi_app'::regrole::oid = ANY (p.polroles))
