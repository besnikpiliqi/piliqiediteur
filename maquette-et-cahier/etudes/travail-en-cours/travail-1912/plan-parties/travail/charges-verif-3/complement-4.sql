-- Complément 4 du vérificateur 3 : déclaration de l'expert-comptable terminée, puis écriture par son compte sans lien ; index d'écrans sans EXPLAIN
\pset pager off
\echo 'W7 déclaration 2 terminée : écritures du compte 5 avec et sans son lien (piliqi_app, espace de la société A)'
BEGIN;
UPDATE liens_cabinet SET etat = 'termine' WHERE id = 2;
SELECT id, societe_id, cabinet_id, etat FROM liens_cabinet WHERE id = 2;
SET LOCAL ROLE piliqi_app;
SELECT set_config('piliqi.societe_id', '1', true), set_config('piliqi.etablissement_id', '', true),
       set_config('piliqi.etablissements_lisibles', '1,2', true), set_config('piliqi.etablissements_ecriture', '1,2', true) \gset
DO $$ DECLARE refus text; l_charge bigint; BEGIN
  SELECT c.id INTO l_charge FROM charges c WHERE c.societe_id = 1 AND c.etat IN ('a_valider', 'piece_sans_chiffres') ORDER BY c.id LIMIT 1;
  BEGIN
    INSERT INTO fichiers_en_controle_societe (societe_id, envoi, ordre, role, charge_id, nom, taille, compte_dans_la_place, chemin_zone,
      ajoute_par_id, ajoute_lien_id, ajoute_par_nom, envoye_le)
      VALUES (1, uuidv7(), 1, 'piece_de_charge', l_charge, 'piece.pdf', 300, true, 'zone/w7a.pdf', 5, 2, 'Expert déclaré de A', now());
  EXCEPTION WHEN OTHERS THEN refus := SQLERRM; END;
  RAISE NOTICE 'W7a pièce, compte 5 avec sa déclaration terminée : %', coalesce(refus, 'ACCEPTÉ par la base');
  refus := NULL;
  BEGIN
    INSERT INTO fichiers_en_controle_societe (societe_id, envoi, ordre, role, charge_id, nom, taille, compte_dans_la_place, chemin_zone,
      ajoute_par_id, ajoute_par_nom, envoye_le)
      VALUES (1, uuidv7(), 1, 'piece_de_charge', l_charge, 'piece.pdf', 300, true, 'zone/w7b.pdf', 5, 'Expert déclaré de A', now());
  EXCEPTION WHEN OTHERS THEN refus := SQLERRM; END;
  RAISE NOTICE 'W7b pièce, compte 5 sans lien, déclaration terminée : %', coalesce(refus, 'ACCEPTÉ par la base');
  refus := NULL;
  BEGIN
    INSERT INTO types_de_charge_de_la_societe (societe_id, nom, type_piliqi, cree_par_id, cree_lien_id, cree_par_nom, created_at, updated_at)
      VALUES (1, 'Type W7c', 'loyer', 5, 2, 'Expert déclaré de A', now(), now());
  EXCEPTION WHEN OTHERS THEN refus := SQLERRM; END;
  RAISE NOTICE 'W7c type, compte 5 avec sa déclaration terminée : %', coalesce(refus, 'ACCEPTÉ par la base');
  refus := NULL;
  BEGIN
    INSERT INTO types_de_charge_de_la_societe (societe_id, nom, type_piliqi, cree_par_id, cree_par_nom, created_at, updated_at)
      VALUES (1, 'Type W7d', 'loyer', 5, 'Expert déclaré de A', now(), now());
  EXCEPTION WHEN OTHERS THEN refus := SQLERRM; END;
  RAISE NOTICE 'W7d type, compte 5 sans lien, déclaration terminée : %', coalesce(refus, 'ACCEPTÉ par la base');
END $$;
ROLLBACK;
\echo 'X15 à X18 : index d écrans non montrés par l essai (enable_seqscan = off)'
BEGIN;
SET LOCAL ROLE piliqi_app;
SELECT set_config('piliqi.societe_id', '1', true), set_config('piliqi.etablissement_id', '', true),
       set_config('piliqi.etablissements_lisibles', '1,2', true), set_config('piliqi.etablissements_ecriture', '', true) \gset
SET LOCAL enable_seqscan = off;
\echo 'X15 filtre « Renvoyées » d un établissement (charges_renvoyees_idx)'
EXPLAIN (COSTS OFF) SELECT uuid FROM charges WHERE societe_id = 1 AND etablissement_id = 1 AND etat = 'renvoyee' ORDER BY renvoyee_le, id LIMIT 50;
\echo 'X16 « Corrigée » et avoirs d une charge (charges_origine_idx)'
EXPLAIN (COSTS OFF) SELECT uuid, nature FROM charges WHERE societe_id = 1 AND charge_d_origine_id = 1;
\echo 'X17 même fichier sur une autre charge (pieces_de_charge_empreinte_idx)'
EXPLAIN (COSTS OFF) SELECT charge_id FROM pieces_de_charge WHERE societe_id = 1 AND empreinte = repeat('a', 64);
\echo 'X18 cumul des cadeaux d un bénéficiaire et d une nature d article (lignes_de_charge_cadeaux_idx)'
EXPLAIN (COSTS OFF) SELECT charge_id, ttc FROM lignes_de_charge WHERE societe_id = 1 AND nature = 'cadeau' AND beneficiaire_cle = 'dupont' AND nature_article = 'vin';
ROLLBACK;
