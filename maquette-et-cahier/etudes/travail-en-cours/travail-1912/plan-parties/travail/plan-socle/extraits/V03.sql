contexte lu par chaque politique : liste fermée des réglages piliqi.*, current_setting(…, true) sous NULLIF
SELECT c.relname || '.' || p.polname || ' : ' || x.faute
FROM pg_policy p JOIN pg_class c ON c.oid = p.polrelid JOIN pg_namespace n ON n.oid = c.relnamespace
CROSS JOIN LATERAL (SELECT coalesce(pg_get_expr(p.polqual, p.polrelid), '') || ' ' || coalesce(pg_get_expr(p.polwithcheck, p.polrelid), '') AS e) q
CROSS JOIN LATERAL (
  SELECT 'réglage hors de la liste fermée ou sans second argument true : ' || m[1] AS faute
    FROM regexp_matches(q.e, 'current_setting\(([^)]*)\)', 'g') AS m
   WHERE m[1] !~ '^''piliqi\.(societe_id|societe_ecriture|etablissement_id|etablissements_lisibles|etablissements_ecriture|liens_actifs|societes_clientes|operateur_id)''::text, true$'
  UNION ALL SELECT 'current_setting sans NULLIF' WHERE q.e ~ '(?<!NULLIF\()current_setting\('
) x
WHERE n.nspname = 'public'
