-- Essais complémentaires de la relecture (après essai-rejoue.sql, même base)
\echo '=== C1 : un vendeur sans « voir celles de toute l''équipe » trie par TTC ou par client ==='
INSERT INTO users (societe_id, role_societe, name) VALUES (1, 'membre', 'Vendeur C');
INSERT INTO factures (societe_id, etablissement_id, nature_document, type_client, cree_par, cree_par_nom, client_nom)
SELECT 1, 1, 'facture', 'particulier', (SELECT max(id) FROM users), 'Vendeur C', 'Client C ' || g FROM generate_series(1, 30) g;
ANALYZE factures;
SET ROLE piliqi_app;
SELECT set_config('piliqi.societe_id', '1', false), set_config('piliqi.etablissement_id', '1', false),
       set_config('piliqi.etablissements_lisibles', '1', false), set_config('piliqi.etablissements_ecriture', '1', false);
EXPLAIN (COSTS OFF) SELECT id FROM factures WHERE etablissement_id = 1 AND cree_par = 5 ORDER BY total_ttc DESC, id DESC LIMIT 25;
EXPLAIN (COSTS OFF) SELECT id FROM factures WHERE etablissement_id = 1 AND cree_par = 5 ORDER BY client_nom_recherche, id LIMIT 25;
RESET ROLE;
\echo '=== C4 : politiques sur totaux_factures_jour ==='
SELECT policyname, roles, cmd, qual, with_check FROM pg_policies WHERE tablename = 'totaux_factures_jour' ORDER BY policyname;
\echo '=== C5 : le rôle de PILIQI lit-il le compte des factures (contexte de la société, deux établissements lisibles) ? ==='
SET ROLE piliqi_app;
SELECT set_config('piliqi.etablissements_lisibles', '1,2', false);
DO $$ BEGIN PERFORM sum(nombre) FROM totaux_factures_jour WHERE societe_id = 1; RAISE NOTICE 'lecture permise'; EXCEPTION WHEN OTHERS THEN RAISE NOTICE 'REFUS : %', SQLERRM; END $$;
SELECT set_config('piliqi.etablissements_lisibles', '1', false);
RESET ROLE;
\echo '=== C6 : colonnes de factures pour une facture remplacée ou rectifiée ==='
SELECT column_name FROM information_schema.columns WHERE table_name = 'factures' AND column_name ~ '(remplac|rectifi|modele|repete)' ORDER BY 1;
\echo '=== C8 : noms de plus de 63 octets ==='
SELECT 'contrainte' AS sorte, conname AS nom FROM pg_constraint WHERE octet_length(conname) > 63
UNION ALL SELECT 'index', indexname FROM pg_indexes WHERE octet_length(indexname) > 63
UNION ALL SELECT 'politique', policyname FROM pg_policies WHERE octet_length(policyname) > 63;
\echo '=== C9 : fonctions de public exécutables par PUBLIC ==='
SELECT p.proname FROM pg_proc p JOIN pg_namespace n ON n.oid = p.pronamespace
WHERE n.nspname = 'public' AND has_function_privilege('public', p.oid, 'EXECUTE') AND p.proowner <> 10;
\echo '=== C2b : recherche « contient » rare, seqscan coupé : superutilisateur ==='
SET enable_seqscan = off;
EXPLAIN (COSTS OFF) SELECT id FROM factures WHERE etablissement_id = 1 AND client_nom_recherche LIKE '%29999%';
\echo '=== C2c : même requête sous le rôle de PILIQI ==='
SET ROLE piliqi_app;
SET enable_seqscan = off;
EXPLAIN (COSTS OFF) SELECT id FROM factures WHERE etablissement_id = 1 AND client_nom_recherche LIKE '%29999%';
RESET ROLE;
\echo '=== C2d : LIKE et % étanches ? ==='
SELECT o.oprname, p.proname, p.proleakproof FROM pg_operator o JOIN pg_proc p ON p.oid = o.oprcode WHERE o.oprname IN ('~~', '%') AND o.oprleft = 'text'::regtype AND o.oprright = 'text'::regtype;
\echo '=== C10 : rôle des migrations, politique USING (true) : index trigrammes ? ==='
GRANT SELECT ON factures TO piliqi_migrations;
CREATE POLICY factures_recherche_vrai ON factures AS PERMISSIVE FOR SELECT TO piliqi_migrations USING (true);
SET ROLE piliqi_migrations;
SELECT set_config('piliqi.etablissement_id', '1', false);
SET enable_seqscan = off;
EXPLAIN (COSTS OFF) WITH m AS MATERIALIZED (SELECT f.id FROM factures f WHERE f.etablissement_id = NULLIF(current_setting('piliqi.etablissement_id', true), '')::bigint AND f.client_nom_recherche LIKE '%29999%') SELECT id FROM m;
RESET ROLE;
DROP POLICY factures_recherche_vrai ON factures;
\echo '=== C11 : rôle des migrations, politique limitée à l''établissement du contexte : index trigrammes ? ==='
CREATE POLICY factures_recherche_contexte ON factures AS PERMISSIVE FOR SELECT TO piliqi_migrations USING (etablissement_id = NULLIF(current_setting('piliqi.etablissement_id', true), '')::bigint);
SET ROLE piliqi_migrations;
SET enable_seqscan = off;
EXPLAIN (COSTS OFF) WITH m AS MATERIALIZED (SELECT f.id FROM factures f WHERE f.etablissement_id = NULLIF(current_setting('piliqi.etablissement_id', true), '')::bigint AND f.client_nom_recherche LIKE '%29999%') SELECT id FROM m;
RESET ROLE;
DROP POLICY factures_recherche_contexte ON factures;
CREATE POLICY factures_recherche_par_nom ON factures AS PERMISSIVE FOR SELECT TO piliqi_migrations USING (true);
\echo '=== C12 : fonction SECURITY DEFINER du rôle des migrations appelée par PILIQI (politique factures_recherche_par_nom USING (true)) ==='
CREATE FUNCTION public.factures_chercher_par_nom(p_texte text) RETURNS SETOF bigint LANGUAGE sql STABLE SECURITY DEFINER SET search_path = pg_catalog, public, pg_temp AS $f$
  WITH m AS MATERIALIZED (
    SELECT f.id FROM public.factures f
    WHERE f.etablissement_id = NULLIF(current_setting('piliqi.etablissement_id', true), '')::bigint
      AND f.client_nom_recherche LIKE '%' || replace(replace(replace(public.sans_casse_ni_accents(p_texte), '\', '\\'), '%', '\%'), '_', '\_') || '%'
  ) SELECT id FROM m $f$;
ALTER FUNCTION public.factures_chercher_par_nom(text) OWNER TO piliqi_migrations;
REVOKE ALL ON FUNCTION public.factures_chercher_par_nom(text) FROM PUBLIC;
GRANT EXECUTE ON FUNCTION public.factures_chercher_par_nom(text) TO piliqi_app;
LOAD 'auto_explain';
SET auto_explain.log_min_duration = 0; SET auto_explain.log_nested_statements = on; SET auto_explain.log_analyze = off;
SET client_min_messages = log;
SET ROLE piliqi_app;
SELECT set_config('piliqi.societe_id', '1', false), set_config('piliqi.etablissement_id', '1', false),
       set_config('piliqi.etablissements_lisibles', '1', false), set_config('piliqi.etablissements_ecriture', '1', false);
SET enable_seqscan = off;
SELECT count(*) AS trouvees FROM public.factures_chercher_par_nom('Client 29999');
SELECT set_config('piliqi.etablissement_id', '3', false);
SELECT count(*) AS trouvees_dans_b FROM public.factures_chercher_par_nom('Client 29999');
RESET ROLE;
\echo '=== FIN ==='
