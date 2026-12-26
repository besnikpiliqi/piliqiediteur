attributs des trois rôles, appartenances et propriétés du rôle de PILIQI
SELECT r.rolname || ' : attributs refusés' FROM pg_roles r
WHERE (r.rolname = 'piliqi_app' AND (r.rolsuper OR r.rolbypassrls OR r.rolcreaterole OR r.rolcreatedb OR r.rolreplication))
   OR (r.rolname = 'piliqi_migrations' AND (r.rolsuper OR r.rolbypassrls OR r.rolreplication))
   OR (r.rolname = 'piliqi_controle' AND (r.rolsuper OR NOT r.rolbypassrls OR r.rolcreaterole OR r.rolcreatedb OR r.rolreplication))
UNION ALL SELECT 'rôle absent : ' || x.r FROM unnest(ARRAY['piliqi_app', 'piliqi_migrations', 'piliqi_controle']) AS x(r)
  WHERE NOT EXISTS (SELECT 1 FROM pg_roles r WHERE r.rolname = x.r)
UNION ALL SELECT m.member::regrole::text || ' membre de ' || m.roleid::regrole::text FROM pg_auth_members m
  WHERE m.member::regrole::text IN ('piliqi_app', 'piliqi_controle')
UNION ALL SELECT 'piliqi_app propriétaire de ' || c.oid::regclass::text FROM pg_class c WHERE c.relowner = 'piliqi_app'::regrole::oid
UNION ALL SELECT 'piliqi_app propriétaire de ' || p.oid::regprocedure::text FROM pg_proc p WHERE p.proowner = 'piliqi_app'::regrole::oid
UNION ALL SELECT 'piliqi_app propriétaire de la base' FROM pg_database d WHERE d.datname = current_database() AND d.datdba = 'piliqi_app'::regrole::oid
