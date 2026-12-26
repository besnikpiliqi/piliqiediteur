fonctions : SECURITY DEFINER avec search_path, déclencheurs exécutables par personne, figement en SECURITY INVOKER, propriétaire (le superutilisateur pour pg_trgm et btree_gin seules)
SELECT p.oid::regprocedure::text || ' : ' || x.faute FROM pg_proc p JOIN pg_namespace n ON n.oid = p.pronamespace
CROSS JOIN LATERAL (
  SELECT 'SECURITY DEFINER sans search_path' AS faute
   WHERE p.prosecdef AND NOT EXISTS (SELECT 1 FROM unnest(p.proconfig) AS g WHERE g LIKE 'search_path=%')
  UNION ALL SELECT 'fonction de déclencheur exécutable par un rôle'
   WHERE p.prorettype = 'trigger'::regtype
     AND EXISTS (SELECT 1 FROM aclexplode(coalesce(p.proacl, acldefault('f', p.proowner))) a WHERE a.grantee <> p.proowner AND a.privilege_type = 'EXECUTE')
  UNION ALL SELECT 'déclencheur de figement en SECURITY DEFINER' WHERE p.proname IN ('garde_ajout_seul', 'garde_colonnes_figees') AND p.prosecdef
  UNION ALL SELECT 'exécutable par le rôle du contrôle' WHERE has_function_privilege('piliqi_controle', p.oid, 'EXECUTE')
  UNION ALL SELECT 'n''appartient pas au rôle des migrations' WHERE p.proowner <> 'piliqi_migrations'::regrole::oid
     AND NOT (EXISTS (SELECT 1 FROM pg_depend d JOIN pg_extension x ON x.oid = d.refobjid WHERE d.classid = 'pg_proc'::regclass
                      AND d.objid = p.oid AND d.deptype = 'e' AND x.extname IN ('pg_trgm', 'btree_gin'))
              AND EXISTS (SELECT 1 FROM pg_roles r WHERE r.oid = p.proowner AND r.rolsuper))
) x
WHERE n.nspname = 'public'
