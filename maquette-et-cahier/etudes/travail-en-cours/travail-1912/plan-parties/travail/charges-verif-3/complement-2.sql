-- Complément 2 du vérificateur 3 : expert-comptable déclaré sans lien sur un document de fournisseur ; index des requêtes de nuit
\pset pager off
\echo 'W1 document de fournisseur par le compte de l expert-comptable déclaré, sans lien (piliqi_app, espace de la société A)'
SELECT u.id, u.societe_id, u.nom FROM users u WHERE u.id = 5;
SELECT * FROM comptes_expert_comptable;
BEGIN;
SET LOCAL ROLE piliqi_app;
SELECT set_config('piliqi.societe_id', '1', true), set_config('piliqi.etablissement_id', '', true),
       set_config('piliqi.etablissements_lisibles', '1,2', true), set_config('piliqi.etablissements_ecriture', '1,2', true) \gset
DO $$ DECLARE refus text; BEGIN
  BEGIN
    INSERT INTO fichiers_en_controle_societe (societe_id, envoi, ordre, role, fournisseur_id, libelle, nom, taille, compte_dans_la_place, chemin_zone,
      ajoute_par_id, ajoute_par_nom, envoye_le)
      VALUES (1, uuidv7(), 1, 'document_fournisseur', 1, 'RIB', 'rib.pdf', 300, true, 'zone/rib-ec-sans-lien.pdf', 5, 'Expert déclaré de A', now());
  EXCEPTION WHEN OTHERS THEN refus := SQLERRM; END;
  RAISE NOTICE 'W1 expert-comptable déclaré sans lien, document de fournisseur : %', coalesce(refus, 'ACCEPTÉ par la base');
END $$;
ROLLBACK;
\echo 'W2 requête de nuit des envois en contrôle depuis plus d une heure (fiche : fichiers_en_controle_societe_attente_idx)'
BEGIN;
SET LOCAL ROLE piliqi_controle;
SET LOCAL enable_seqscan = off;
EXPLAIN (COSTS OFF) SELECT f.id FROM fichiers_en_controle_societe f WHERE f.etat = 'en_controle' AND f.envoye_le < now() - interval '1 hour';
\echo 'W3 place des pièces de charge (fiche : pieces_de_charge_place_idx)'
EXPLAIN (COSTS OFF) SELECT coalesce(sum(taille), 0) FROM pieces_de_charge WHERE societe_id = 1 AND compte_dans_la_place;
\echo 'W4 contrôle de nuit nouveau : charges et types d un cabinet hors garde (0 ligne)'
SELECT c.id FROM charges c JOIN societes s ON s.id = c.societe_id WHERE s.type_activite = 'cabinet' AND (c.fournisseur_id IS NOT NULL OR c.type_de_la_societe_id IS NOT NULL OR c.origine NOT IN ('client', 'trajet') OR (c.charge_d_origine_id IS NULL AND NOT (c.note_de_frais OR c.origine = 'trajet')));
SELECT t.id FROM types_de_charge_de_la_societe t JOIN societes s ON s.id = t.societe_id WHERE s.type_activite = 'cabinet';
SELECT f.id FROM fichiers_en_controle_societe f WHERE f.role = 'document_fournisseur' AND (f.ajoute_par_cabinet_id IS NOT NULL OR f.ajoute_lien_id IS NOT NULL);
ROLLBACK;
