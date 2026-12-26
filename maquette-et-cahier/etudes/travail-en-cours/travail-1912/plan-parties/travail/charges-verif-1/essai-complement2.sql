\set ON_ERROR_STOP on
\pset pager off
SET ROLE piliqi_controle;
SET enable_seqscan = off;
EXPLAIN (COSTS OFF) SELECT coalesce(sum(taille), 0) FROM pieces_de_charge WHERE societe_id = 1 AND compte_dans_la_place;
EXPLAIN (COSTS OFF) SELECT coalesce(sum(taille), 0) FROM fichiers_en_controle_societe WHERE societe_id = 1 AND compte_dans_la_place AND etat <> 'refuse'
       AND piece_de_charge_id IS NULL AND piece_jointe_fournisseur_id IS NULL AND NOT jointe_au_vehicule;
RESET ROLE;
