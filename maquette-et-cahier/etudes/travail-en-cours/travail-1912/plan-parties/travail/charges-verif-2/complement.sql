-- Complément du vérificateur : plans des requêtes de nuit que les fiches disent lues sur un index
\pset pager off
BEGIN;
SET LOCAL ROLE piliqi_controle;
SET LOCAL enable_seqscan = off;
\echo 'C1 envois en contrôle depuis plus d''une heure (fiche : fichiers_en_controle_societe_attente_idx)'
EXPLAIN (COSTS OFF) SELECT f.id FROM fichiers_en_controle_societe f WHERE f.etat = 'en_controle' AND f.envoye_le < now() - interval '1 hour';
\echo 'C2 place des pièces de charge d''une société (fiche : pieces_de_charge_place_idx, index seul)'
EXPLAIN (COSTS OFF) SELECT coalesce(sum(taille), 0) FROM pieces_de_charge WHERE societe_id = 1 AND compte_dans_la_place;
\echo 'C3 indexdef des index de place et d''attente'
SELECT indexrelid::regclass, pg_get_indexdef(indexrelid) FROM pg_index
 WHERE indexrelid::regclass::text IN ('fichiers_en_controle_societe_attente_idx','fichiers_en_controle_societe_place_idx','pieces_de_charge_place_idx','pieces_de_charge_meme_fichier_unique','fichiers_en_controle_societe_envoi_ordre_unique');
ROLLBACK;
SELECT count(*) AS tables_rls_force FROM pg_class WHERE relname IN ('charges','lignes_de_charge','pieces_de_charge','fichiers_en_controle_societe','types_de_charge_de_la_societe','vehicules_personnels','kilometres_hors_piliqi','trajets') AND relrowsecurity AND relforcerowsecurity;
