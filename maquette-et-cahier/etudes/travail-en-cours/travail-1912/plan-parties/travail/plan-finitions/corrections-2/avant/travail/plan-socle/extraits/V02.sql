forme et nom de chaque politique : FOR, un rôle, permissive, <table>_<commande> ou <table>_fn_<sujet>_<commande>, USING (true) sous <table>_fn_recherche_lecture seule
SELECT c.relname || '.' || p.polname || ' : ' || f.faute
FROM pg_policy p JOIN pg_class c ON c.oid = p.polrelid JOIN pg_namespace n ON n.oid = c.relnamespace
CROSS JOIN LATERAL (SELECT CASE
  WHEN p.polcmd = '*' THEN 'politique sans FOR'
  WHEN 0 = ANY (p.polroles) THEN 'politique pour PUBLIC'
  WHEN NOT p.polpermissive THEN 'politique restrictive'
  WHEN cardinality(p.polroles) <> 1 THEN 'politique de plusieurs rôles'
  WHEN p.polroles[1]::regrole::text NOT IN ('piliqi_app', 'piliqi_migrations') THEN 'politique d''un autre rôle'
  WHEN p.polroles[1]::regrole::text = 'piliqi_app' AND p.polname <> c.relname || '_' || CASE p.polcmd WHEN 'r' THEN 'lecture'
       WHEN 'a' THEN 'ajout' WHEN 'w' THEN 'modification' WHEN 'd' THEN 'suppression' END THEN 'nom hors du modèle <table>_<commande>'
  WHEN p.polroles[1]::regrole::text = 'piliqi_migrations'
       AND p.polname !~ ('^' || c.relname || '_fn_[a-z0-9_]+_(lecture|verrou|ajout|modification|suppression)$') THEN 'nom hors du modèle <table>_fn_<sujet>_<commande>'
  WHEN p.polroles[1]::regrole::text = 'piliqi_migrations' AND p.polname ~ '_verrou$'
       AND (p.polcmd <> 'w' OR pg_get_expr(p.polwithcheck, p.polrelid) IS DISTINCT FROM 'false') THEN 'verrou sans FOR UPDATE … WITH CHECK (false)'
  WHEN p.polroles[1]::regrole::text = 'piliqi_migrations' AND p.polname ~ '_lecture$' AND p.polcmd <> 'r' THEN 'lecture sans FOR SELECT'
  WHEN p.polroles[1]::regrole::text = 'piliqi_migrations' AND p.polname ~ '_ajout$' AND p.polcmd <> 'a' THEN 'ajout sans FOR INSERT'
  WHEN p.polroles[1]::regrole::text = 'piliqi_migrations' AND p.polname ~ '_modification$' AND p.polcmd <> 'w' THEN 'modification sans FOR UPDATE'
  WHEN p.polroles[1]::regrole::text = 'piliqi_migrations' AND p.polname ~ '_suppression$' AND p.polcmd <> 'd' THEN 'suppression sans FOR DELETE'
  WHEN pg_get_expr(p.polqual, p.polrelid) = 'true' AND p.polname <> c.relname || '_fn_recherche_lecture' THEN 'USING (true) hors de <table>_fn_recherche_lecture'
  WHEN pg_get_expr(p.polwithcheck, p.polrelid) = 'true' THEN 'WITH CHECK (true)'
  END AS faute) f
WHERE n.nspname = 'public' AND f.faute IS NOT NULL
