-- Complément 3 du vérificateur 3 : compte de l'expert-comptable déclaré qui écrit sans sa déclaration (ajoute_lien_id ou cree_lien_id vide)
\pset pager off
\echo 'W5 pièce de charge envoyée par le compte de l expert-comptable déclaré, sans lien (piliqi_app, espace de la société A)'
BEGIN;
SET LOCAL ROLE piliqi_app;
SELECT set_config('piliqi.societe_id', '1', true), set_config('piliqi.etablissement_id', '', true),
       set_config('piliqi.etablissements_lisibles', '1,2', true), set_config('piliqi.etablissements_ecriture', '1,2', true) \gset
DO $$ DECLARE refus text; l_charge bigint; BEGIN
  SELECT c.id INTO l_charge FROM charges c WHERE c.societe_id = 1 AND c.etat IN ('a_valider', 'piece_sans_chiffres') ORDER BY c.id LIMIT 1;
  RAISE NOTICE 'W5 charge non validée choisie : %', coalesce(l_charge::text, 'aucune');
  BEGIN
    INSERT INTO fichiers_en_controle_societe (societe_id, envoi, ordre, role, charge_id, nom, taille, compte_dans_la_place, chemin_zone,
      ajoute_par_id, ajoute_par_nom, envoye_le)
      VALUES (1, uuidv7(), 1, 'piece_de_charge', l_charge, 'piece.pdf', 300, true, 'zone/piece-ec-sans-lien.pdf', 5, 'Expert déclaré de A', now());
  EXCEPTION WHEN OTHERS THEN refus := SQLERRM; END;
  RAISE NOTICE 'W5 expert-comptable déclaré sans lien, pièce de charge : %', coalesce(refus, 'ACCEPTÉ par la base');
END $$;
ROLLBACK;
\echo 'W6 type de la société créé par le compte de l expert-comptable déclaré, sans lien'
BEGIN;
SET LOCAL ROLE piliqi_app;
SELECT set_config('piliqi.societe_id', '1', true), set_config('piliqi.etablissement_id', '', true),
       set_config('piliqi.etablissements_lisibles', '1,2', true), set_config('piliqi.etablissements_ecriture', '1,2', true) \gset
DO $$ DECLARE refus text; BEGIN
  BEGIN
    INSERT INTO types_de_charge_de_la_societe (societe_id, nom, type_piliqi, cree_par_id, cree_par_nom, created_at, updated_at)
      VALUES (1, 'Type de l expert sans lien', 'loyer', 5, 'Expert déclaré de A', now(), now());
  EXCEPTION WHEN OTHERS THEN refus := SQLERRM; END;
  RAISE NOTICE 'W6 expert-comptable déclaré sans lien, type de la société : %', coalesce(refus, 'ACCEPTÉ par la base');
END $$;
ROLLBACK;
