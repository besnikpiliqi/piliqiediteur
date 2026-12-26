aucune fonction exécutable par PUBLIC, fonctions des extensions et droits par défaut compris (acldefault)
SELECT p.oid::regprocedure::text || ' : EXECUTE à PUBLIC' FROM pg_proc p JOIN pg_namespace n ON n.oid = p.pronamespace
WHERE n.nspname = 'public'
  AND EXISTS (SELECT 1 FROM aclexplode(coalesce(p.proacl, acldefault('f', p.proowner))) a WHERE a.grantee = 0 AND a.privilege_type = 'EXECUTE')
UNION ALL
SELECT 'droits par défaut du rôle des migrations : EXECUTE des fonctions à PUBLIC'
WHERE EXISTS (SELECT 1 FROM aclexplode(coalesce((SELECT d.defaclacl FROM pg_default_acl d WHERE d.defaclrole = 'piliqi_migrations'::regrole::oid
  AND d.defaclnamespace = 0 AND d.defaclobjtype = 'f'), acldefault('f', 'piliqi_migrations'::regrole::oid))) a WHERE a.grantee = 0 AND a.privilege_type = 'EXECUTE')
