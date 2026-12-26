-- =====================================================================
-- 8. Essais (données d'essai fictives ; le rôle de PILIQI sous la
--    sécurité au niveau des lignes, le rôle du contrôle pour l'isolation)
-- =====================================================================
INSERT INTO societes (type) VALUES ('entreprise'), ('entreprise'), ('cabinet');          -- 1 = A, 2 = B, 3 = cabinet C
INSERT INTO users (societe_id, nom) VALUES (1, 'Propriétaire A'), (1, 'Responsable A'), (2, 'Propriétaire B'),
  (3, 'Collaborateur C'), (1, 'Expert déclaré de A');                                     -- 1 à 5
INSERT INTO etablissements (societe_id) VALUES (1), (1), (2);                             -- 1, 2 de A ; 3 de B
INSERT INTO liens_cabinet (societe_id, cabinet_id, etat, tous_etablissements, charges_accordees) VALUES
  (1, 3, 'actif', false, true),      -- 1 : C suit A, ouvre l'établissement 1 et « Toute la société »
  (1, NULL, 'actif', false, true),   -- 2 : déclaration de l'expert-comptable de A
  (2, 3, 'termine', true, true),     -- 3 : lien fini de C avec B
  (1, 3, 'termine', true, true);     -- 4 : ancien lien fini de C avec A
INSERT INTO etablissements_lien VALUES (1, 1, 1), (1, 2, 1), (1, 2, 2);
INSERT INTO fournisseurs (societe_id, nom) VALUES (1, 'Fournisseur de A'), (2, 'Fournisseur de B');

SET ROLE piliqi_app;

-- Contexte : espace de la société A, propriétaire (portée : établissements 1 et 2)
SELECT set_config('piliqi.societe_id', '1', false), set_config('piliqi.etablissement_id', '', false),
       set_config('piliqi.etablissements_lisibles', '1,2', false), set_config('piliqi.etablissements_ecriture', '1,2', false) \gset

-- E1 types de la société
INSERT INTO types_de_charge_de_la_societe (societe_id, nom, type_piliqi, cree_par_id, cree_par_nom, created_at, updated_at)
  VALUES (1, 'Loyer du dépôt', 'loyer', 1, 'Propriétaire A', now(), now());
INSERT INTO types_de_charge_de_la_societe (societe_id, nom, type_piliqi, cree_par_id, cree_par_nom, created_at, updated_at)
  VALUES (1, 'Gaz de l''atelier', 'gaz', 1, 'Propriétaire A', now(), now());
SELECT set_config('essai.t_loyer', id::text, false) FROM types_de_charge_de_la_societe WHERE nom = 'Loyer du dépôt' \gset
SELECT set_config('essai.t_gaz', id::text, false) FROM types_de_charge_de_la_societe WHERE nom = 'Gaz de l''atelier' \gset

-- E2 charge de « Toute la société », pièce, validation par le propriétaire (C1)
BEGIN;
INSERT INTO charges (societe_id, etablissement_id, etat, origine, type, type_de_la_societe_id, fournisseur, numero_piece, date_piece, mois_tva,
  total_ht, total_tva, total_ttc, total_tva_deductible, deposee_par_id, deposee_par_nom, created_at, updated_at)
  VALUES (1, NULL, 'a_valider', 'client', 'loyer', current_setting('essai.t_loyer')::bigint, 'SCI Les Tilleuls', 'F-001', '2027-03-05', '2027-03-01',
  100000, 20000, 120000, 20000, 1, 'Propriétaire A', now(), now());
SELECT set_config('essai.c1', id::text, false), set_config('essai.c1_uuid', uuid::text, false) FROM charges WHERE numero_piece = 'F-001' \gset
INSERT INTO lignes_de_charge (societe_id, charge_id, rang, nature, taux, ht, tva, ttc, pourcentage_nature, tva_deductible, created_at, updated_at)
  VALUES (1, current_setting('essai.c1')::bigint, 1, 'toute_la_tva', 2000, 100000, 20000, 120000, 100, 20000, now(), now());
INSERT INTO pieces_de_charge (societe_id, charge_id, ordre, envoi, nom, type_mime, taille, compte_dans_la_place, empreinte, chemin_original,
  analysee_le, recu_le, ajoutee_par_id, ajoutee_par_nom, created_at, updated_at)
  VALUES (1, current_setting('essai.c1')::bigint, 1, uuidv7(), 'bail.pdf', 'application/pdf', 2048, true, repeat('a', 64), 'societe-1/aaa.pdf',
  now(), now(), 1, 'Propriétaire A', now(), now());
UPDATE charges SET etat = 'validee', validee_par = 'proprietaire', validee_par_id = 1, validee_par_nom = 'Propriétaire A', validee_le = now(),
  mois_tva_fixe = true, updated_at = now() WHERE id = current_setting('essai.c1')::bigint;
COMMIT;

-- E3 charges des établissements 1 (C2, carburant à 80 %) et 2 (C3, avec son fichier et son envoi)
BEGIN;
INSERT INTO charges (societe_id, etablissement_id, etat, origine, type, fournisseur, fournisseur_id, numero_piece, date_piece, mois_tva,
  total_ht, total_tva, total_ttc, total_tva_deductible, deposee_par_id, deposee_par_nom, created_at, updated_at)
  VALUES (1, 1, 'a_valider', 'client', 'carburant', 'Station du port', 1, 'T-77', '2027-03-08', '2027-03-01', 5000, 1000, 6000, 800, 2, 'Responsable A', now(), now());
SELECT set_config('essai.c2', id::text, false) FROM charges WHERE numero_piece = 'T-77' \gset
INSERT INTO lignes_de_charge (societe_id, charge_id, rang, nature, taux, ht, tva, ttc, pourcentage_nature, tva_deductible, created_at, updated_at)
  VALUES (1, current_setting('essai.c2')::bigint, 1, 'carburant_gazole_essence', 2000, 5000, 1000, 6000, 80, 800, now(), now());
INSERT INTO charges (societe_id, etablissement_id, etat, origine, type, fournisseur, numero_piece, date_piece, mois_tva,
  total_ht, total_tva, total_ttc, total_tva_deductible, deposee_par_id, deposee_par_nom, created_at, updated_at)
  VALUES (1, 2, 'a_valider', 'client', 'fournitures', 'Papeterie', 'P-12', '2027-03-09', '2027-03-01', 1000, 200, 1200, 200, 1, 'Propriétaire A', now(), now());
SELECT set_config('essai.c3', id::text, false), set_config('essai.c3_uuid', uuid::text, false) FROM charges WHERE numero_piece = 'P-12' \gset
INSERT INTO lignes_de_charge (societe_id, charge_id, rang, nature, taux, ht, tva, ttc, pourcentage_nature, tva_deductible, created_at, updated_at)
  VALUES (1, current_setting('essai.c3')::bigint, 1, 'toute_la_tva', 2000, 1000, 200, 1200, 100, 200, now(), now());
INSERT INTO pieces_de_charge (societe_id, charge_id, ordre, envoi, nom, type_mime, taille, compte_dans_la_place, empreinte, chemin_original,
  analysee_le, recu_le, ajoutee_par_id, ajoutee_par_nom, created_at, updated_at)
  VALUES (1, current_setting('essai.c3')::bigint, 1, uuidv7(), 'ticket.jpg', 'image/jpeg', 4096, true, repeat('b', 64), 'societe-1/bbb.jpg',
  now(), now(), 1, 'Propriétaire A', now(), now());
INSERT INTO fichiers_en_controle_societe (societe_id, envoi, ordre, role, charge_id, nom, taille, compte_dans_la_place, chemin_zone,
  ajoute_par_id, ajoute_par_nom, envoye_le)
  VALUES (1, uuidv7(), 1, 'piece_de_charge', current_setting('essai.c3')::bigint, 'ticket2.jpg', 1000, true, 'zone/ccc.jpg', 1, 'Propriétaire A', now());
COMMIT;

-- E4 charge de « Toute la société » née d'une facture de PILIQI (C5), validée par le propriétaire
BEGIN;
INSERT INTO charges (societe_id, etablissement_id, etat, origine, facture_de_piliqi, type, fournisseur, numero_piece, date_piece, mois_tva,
  total_ht, total_tva, total_ttc, total_tva_deductible, deposee_par_id, deposee_par_nom, created_at, updated_at)
  VALUES (1, NULL, 'a_valider', 'facture_piliqi', true, 'abonnements_logiciels', 'PILIQI', 'PQ-2027-03', '2027-03-31', '2027-03-01',
  2600, 520, 3120, 520, 1, 'Propriétaire A', now(), now());
SELECT set_config('essai.c5', id::text, false), set_config('essai.c5_uuid', uuid::text, false) FROM charges WHERE numero_piece = 'PQ-2027-03' \gset
INSERT INTO lignes_de_charge (societe_id, charge_id, rang, nature, taux, ht, tva, ttc, pourcentage_nature, tva_deductible, created_at, updated_at)
  VALUES (1, current_setting('essai.c5')::bigint, 1, 'toute_la_tva', 2000, 2600, 520, 3120, 100, 520, now(), now());
INSERT INTO pieces_de_charge (societe_id, charge_id, ordre, envoi, nom, type_mime, taille, compte_dans_la_place, empreinte, chemin_original,
  analysee_le, recu_le, ajoutee_par_id, ajoutee_par_nom, created_at, updated_at)
  VALUES (1, current_setting('essai.c5')::bigint, 1, uuidv7(), 'facture-piliqi.pdf', 'application/pdf', 3000, false, repeat('e', 64), 'societe-1/eee.pdf',
  now(), now(), 1, 'Propriétaire A', now(), now());
UPDATE charges SET etat = 'validee', validee_par = 'proprietaire', validee_par_id = 1, validee_par_nom = 'Propriétaire A', validee_le = now(), updated_at = now()
  WHERE id = current_setting('essai.c5')::bigint;
COMMIT;

-- E5 charge née validée par le cabinet lié, depuis le contexte du client (lien 1 : établissement 1 et « Toute la société »)
SELECT set_config('piliqi.societe_id', '1', false), set_config('piliqi.etablissement_id', '', false),
       set_config('piliqi.etablissements_lisibles', '1', false), set_config('piliqi.etablissements_ecriture', '1', false) \gset
BEGIN;
INSERT INTO charges (societe_id, etablissement_id, etat, origine, type, fournisseur, numero_piece, date_piece, mois_tva,
  total_ht, total_tva, total_ttc, total_tva_deductible, deposee_par_cabinet_id, deposee_cabinet_id, deposee_lien_id, deposee_par_nom, created_at, updated_at)
  VALUES (1, 1, 'a_valider', 'comptable', 'honoraires', 'Avocat', 'H-5', '2027-03-10', '2027-03-01', 50000, 10000, 60000, 10000, 4, 3, 1, 'Collaborateur C', now(), now());
SELECT set_config('essai.c4', id::text, false) FROM charges WHERE numero_piece = 'H-5' \gset
INSERT INTO lignes_de_charge (societe_id, charge_id, rang, nature, taux, ht, tva, ttc, pourcentage_nature, tva_deductible, created_at, updated_at)
  VALUES (1, current_setting('essai.c4')::bigint, 1, 'toute_la_tva', 2000, 50000, 10000, 60000, 100, 10000, now(), now());
INSERT INTO pieces_de_charge (societe_id, charge_id, ordre, envoi, nom, type_mime, taille, compte_dans_la_place, empreinte, chemin_original,
  analysee_le, recu_le, ajoutee_par_cabinet_id, ajoutee_cabinet_id, ajoutee_lien_id, ajoutee_par_nom, created_at, updated_at)
  VALUES (1, current_setting('essai.c4')::bigint, 1, uuidv7(), 'honoraires.pdf', 'application/pdf', 1500, false, repeat('d', 64), 'societe-1/ddd.pdf',
  now(), now(), 4, 3, 1, 'Collaborateur C', now(), now());
UPDATE charges SET etat = 'validee', validee_par = 'cabinet', validee_par_cabinet_id = 4, validee_cabinet_id = 3, validee_lien_id = 1,
  validee_par_nom = 'Collaborateur C', validee_le = now(), mois_tva_fixe = true, updated_at = now() WHERE id = current_setting('essai.c4')::bigint;
COMMIT;
DO $$ BEGIN RAISE NOTICE 'OK E5 : charge née validée par le cabinet lié, par son lien actif'; END $$;

-- E6 correction de C1 : extourne et charge nouvelle, au même mois de TVA (espace de la société A)
SELECT set_config('piliqi.societe_id', '1', false), set_config('piliqi.etablissement_id', '', false),
       set_config('piliqi.etablissements_lisibles', '1,2', false), set_config('piliqi.etablissements_ecriture', '1,2', false) \gset
BEGIN;
INSERT INTO charges (societe_id, etablissement_id, nature, charge_d_origine_id, motif_correction, etat, origine, type, type_de_la_societe_id, fournisseur,
  numero_piece, date_piece, mois_tva, mois_tva_fixe, total_ht, total_tva, total_ttc, total_tva_deductible, deposee_par_id, deposee_par_nom, created_at, updated_at)
  VALUES (1, NULL, 'extourne', current_setting('essai.c1')::bigint, 'Montant de la pièce mal lu', 'a_valider', 'client', 'loyer',
  current_setting('essai.t_loyer')::bigint, 'SCI Les Tilleuls', 'F-001', '2027-03-05', '2027-03-01', true, 100000, 20000, 120000, 20000, 1, 'Propriétaire A', now(), now())
  RETURNING id AS e1 \gset
INSERT INTO lignes_de_charge (societe_id, charge_id, rang, nature, taux, ht, tva, ttc, pourcentage_nature, tva_deductible, created_at, updated_at)
  VALUES (1, :e1, 1, 'toute_la_tva', 2000, 100000, 20000, 120000, 100, 20000, now(), now());
UPDATE charges SET etat = 'validee', validee_par = 'proprietaire', validee_par_id = 1, validee_par_nom = 'Propriétaire A', validee_le = now(), updated_at = now() WHERE id = :e1;
INSERT INTO charges (societe_id, etablissement_id, nature, charge_d_origine_id, motif_correction, etat, origine, type, type_de_la_societe_id, fournisseur,
  numero_piece, date_piece, mois_tva, mois_tva_fixe, total_ht, total_tva, total_ttc, total_tva_deductible, deposee_par_id, deposee_par_nom, created_at, updated_at)
  VALUES (1, NULL, 'charge', current_setting('essai.c1')::bigint, 'Montant de la pièce mal lu', 'a_valider', 'client', 'loyer',
  current_setting('essai.t_loyer')::bigint, 'SCI Les Tilleuls', 'F-001', '2027-03-05', '2027-03-01', true, 110000, 22000, 132000, 22000, 1, 'Propriétaire A', now(), now())
  RETURNING id AS n1 \gset
INSERT INTO lignes_de_charge (societe_id, charge_id, rang, nature, taux, ht, tva, ttc, pourcentage_nature, tva_deductible, created_at, updated_at)
  VALUES (1, :n1, 1, 'toute_la_tva', 2000, 110000, 22000, 132000, 100, 22000, now(), now());
INSERT INTO pieces_de_charge (societe_id, charge_id, ordre, envoi, nom, type_mime, taille, compte_dans_la_place, empreinte, chemin_original,
  analysee_le, recu_le, ajoutee_par_id, ajoutee_par_nom, created_at, updated_at)
  VALUES (1, :n1, 1, uuidv7(), 'bail-lisible.pdf', 'application/pdf', 2100, true, repeat('f', 64), 'societe-1/fff.pdf', now(), now(), 1, 'Propriétaire A', now(), now());
UPDATE charges SET etat = 'validee', validee_par = 'proprietaire', validee_par_id = 1, validee_par_nom = 'Propriétaire A', validee_le = now(), updated_at = now() WHERE id = :n1;
COMMIT;
DO $$ BEGIN RAISE NOTICE 'OK E6 : extourne et charge nouvelle liées à la charge corrigée'; END $$;

-- ---------------------------------------------------------------------
-- Refus et lectures, chacun vérifié
-- ---------------------------------------------------------------------
DO $$ DECLARE refus text; BEGIN
  BEGIN
    INSERT INTO types_de_charge_de_la_societe (societe_id, nom, type_piliqi, cree_par_id, cree_par_nom, created_at, updated_at)
      VALUES (1, 'LOYER DU DEPOT', 'loyer', 1, 'Propriétaire A', now(), now());
  EXCEPTION WHEN OTHERS THEN refus := SQLERRM; END;
  IF refus IS NULL THEN RAISE EXCEPTION 'ÉCHEC R1 : nom de type en double accepté'; END IF;
  RAISE NOTICE 'OK R1 nom de type unique sans casse ni accents : %', refus;
END $$;

DO $$ DECLARE refus text; BEGIN
  BEGIN
    UPDATE charges SET note = 'changée' WHERE id = current_setting('essai.c1')::bigint;
  EXCEPTION WHEN OTHERS THEN refus := SQLERRM; END;
  IF refus IS NULL THEN RAISE EXCEPTION 'ÉCHEC R2 : charge validée modifiée'; END IF;
  RAISE NOTICE 'OK R2 : %', refus;
END $$;

DO $$ DECLARE refus text; BEGIN
  BEGIN
    INSERT INTO lignes_de_charge (societe_id, charge_id, rang, nature, taux, ht, tva, ttc, pourcentage_nature, tva_deductible, created_at, updated_at)
      VALUES (1, current_setting('essai.c1')::bigint, 2, 'toute_la_tva', 1000, 100, 10, 110, 100, 10, now(), now());
  EXCEPTION WHEN OTHERS THEN refus := SQLERRM; END;
  IF refus IS NULL THEN RAISE EXCEPTION 'ÉCHEC R3 : ligne ajoutée à une charge validée'; END IF;
  RAISE NOTICE 'OK R3 : %', refus;
END $$;

DO $$ DECLARE refus text; BEGIN
  BEGIN
    UPDATE pieces_de_charge SET retiree_le = now(), retiree_par_id = 1, retiree_par_nom = 'Propriétaire A'
     WHERE charge_id = current_setting('essai.c1')::bigint;
  EXCEPTION WHEN OTHERS THEN refus := SQLERRM; END;
  IF refus IS NULL THEN RAISE EXCEPTION 'ÉCHEC R4 : fichier d''une charge validée retiré'; END IF;
  RAISE NOTICE 'OK R4 : %', refus;
END $$;

DO $$ DECLARE refus text; BEGIN
  BEGIN
    PERFORM public.supprimer_charge_non_validee(current_setting('essai.c1_uuid')::uuid);
  EXCEPTION WHEN OTHERS THEN refus := SQLERRM; END;
  IF refus IS NULL THEN RAISE EXCEPTION 'ÉCHEC R5 : charge validée supprimée'; END IF;
  RAISE NOTICE 'OK R5 : %', refus;
END $$;

DO $$ DECLARE refus text; BEGIN
  BEGIN DELETE FROM charges; EXCEPTION WHEN OTHERS THEN refus := SQLERRM; END;
  IF refus IS NULL THEN RAISE EXCEPTION 'ÉCHEC R6 : DELETE direct permis'; END IF;
  RAISE NOTICE 'OK R6 : %', refus;
  refus := NULL;
  BEGIN DELETE FROM pieces_de_charge; EXCEPTION WHEN OTHERS THEN refus := SQLERRM; END;
  IF refus IS NULL THEN RAISE EXCEPTION 'ÉCHEC R6b : DELETE direct des fichiers permis'; END IF;
  RAISE NOTICE 'OK R6b : %', refus;
  refus := NULL;
  BEGIN DELETE FROM fichiers_en_controle_societe; EXCEPTION WHEN OTHERS THEN refus := SQLERRM; END;
  IF refus IS NULL THEN RAISE EXCEPTION 'ÉCHEC R6c : DELETE direct des envois permis'; END IF;
  RAISE NOTICE 'OK R6c : %', refus;
  refus := NULL;
  BEGIN TRUNCATE lignes_de_charge; EXCEPTION WHEN OTHERS THEN refus := SQLERRM; END;
  IF refus IS NULL THEN RAISE EXCEPTION 'ÉCHEC R6d : TRUNCATE permis'; END IF;
  RAISE NOTICE 'OK R6d : %', refus;
END $$;

-- Cohérence vérifiée en fin de transaction (forcée ici par SET CONSTRAINTS ALL IMMEDIATE)
DO $$ DECLARE refus text; BEGIN
  BEGIN
    INSERT INTO charges (societe_id, etablissement_id, etat, origine, type, fournisseur, date_piece, mois_tva, deposee_par_id, deposee_par_nom, created_at, updated_at)
      VALUES (1, 1, 'a_valider', 'client', 'eau', 'Régie', '2027-03-01', '2027-03-01', 1, 'Propriétaire A', now(), now());
    SET CONSTRAINTS ALL IMMEDIATE;
  EXCEPTION WHEN OTHERS THEN refus := SQLERRM; END;
  IF refus IS NULL THEN RAISE EXCEPTION 'ÉCHEC R7 : charge à valider sans ligne acceptée'; END IF;
  RAISE NOTICE 'OK R7 : %', refus;
END $$;

DO $$ DECLARE refus text; c bigint; BEGIN
  BEGIN
    INSERT INTO charges (societe_id, etablissement_id, etat, origine, type, fournisseur, date_piece, mois_tva, total_ht, total_tva, total_ttc, total_tva_deductible,
      deposee_par_id, deposee_par_nom, created_at, updated_at)
      VALUES (1, 1, 'a_valider', 'client', 'eau', 'Régie', '2027-03-01', '2027-03-01', 999, 0, 999, 0, 1, 'Propriétaire A', now(), now()) RETURNING id INTO c;
    INSERT INTO lignes_de_charge (societe_id, charge_id, rang, nature, taux, ht, tva, ttc, pourcentage_nature, tva_deductible, created_at, updated_at)
      VALUES (1, c, 1, 'toute_la_tva', 550, 1000, 55, 1055, 100, 55, now(), now());
    SET CONSTRAINTS ALL IMMEDIATE;
  EXCEPTION WHEN OTHERS THEN refus := SQLERRM; END;
  IF refus IS NULL THEN RAISE EXCEPTION 'ÉCHEC R8 : totaux différents des lignes acceptés'; END IF;
  RAISE NOTICE 'OK R8 : %', refus;
END $$;

DO $$ DECLARE refus text; c bigint; BEGIN
  BEGIN
    INSERT INTO charges (societe_id, etablissement_id, etat, origine, type, fournisseur, date_piece, mois_tva, total_ht, total_tva, total_ttc, total_tva_deductible,
      deposee_par_id, deposee_par_nom, created_at, updated_at)
      VALUES (1, 1, 'a_valider', 'client', 'eau', 'Régie', '2027-03-01', '2027-03-01', 1000, 55, 1055, 55, 1, 'Propriétaire A', now(), now()) RETURNING id INTO c;
    INSERT INTO lignes_de_charge (societe_id, charge_id, rang, nature, taux, ht, tva, ttc, pourcentage_nature, tva_deductible, created_at, updated_at)
      VALUES (1, c, 1, 'toute_la_tva', 550, 1000, 55, 1055, 100, 55, now(), now());
    UPDATE charges SET etat = 'validee', validee_par = 'proprietaire', validee_par_id = 1, validee_par_nom = 'Propriétaire A', validee_le = now() WHERE id = c;
    SET CONSTRAINTS ALL IMMEDIATE;
  EXCEPTION WHEN OTHERS THEN refus := SQLERRM; END;
  IF refus IS NULL THEN RAISE EXCEPTION 'ÉCHEC R9 : charge validée sans pièce acceptée'; END IF;
  RAISE NOTICE 'OK R9 : %', refus;
END $$;

DO $$ DECLARE refus text; BEGIN
  BEGIN
    INSERT INTO charges (societe_id, etablissement_id, nature, charge_d_origine_id, motif_correction, etat, origine, type, fournisseur, date_piece, mois_tva,
      total_ht, total_tva, total_ttc, total_tva_deductible, deposee_par_id, deposee_par_nom, created_at, updated_at)
      VALUES (1, NULL, 'extourne', current_setting('essai.c1')::bigint, 'Seconde extourne', 'a_valider', 'client', 'loyer', 'SCI Les Tilleuls', '2027-03-05', '2027-03-01',
      0, 0, 0, 0, 1, 'Propriétaire A', now(), now());
  EXCEPTION WHEN OTHERS THEN refus := SQLERRM; END;
  IF refus IS NULL THEN RAISE EXCEPTION 'ÉCHEC R10 : seconde extourne acceptée'; END IF;
  RAISE NOTICE 'OK R10 : %', refus;
END $$;

DO $$ DECLARE refus text; BEGIN
  BEGIN
    INSERT INTO charges (societe_id, etablissement_id, nature, charge_d_origine_id, etat, origine, type, fournisseur, date_piece, mois_tva,
      deposee_par_id, deposee_par_nom, created_at, updated_at)
      VALUES (1, 1, 'avoir', current_setting('essai.c2')::bigint, 'piece_sans_chiffres', 'client', 'carburant', 'Station du port', '2027-03-20', '2027-03-01',
      1, 'Propriétaire A', now(), now());
  EXCEPTION WHEN OTHERS THEN refus := SQLERRM; END;
  IF refus IS NULL THEN RAISE EXCEPTION 'ÉCHEC R11 : avoir sur une charge non validée accepté'; END IF;
  RAISE NOTICE 'OK R11 : %', refus;
END $$;

DO $$ DECLARE refus text; BEGIN
  BEGIN
    INSERT INTO charges (societe_id, etablissement_id, etat, origine, type, type_de_la_societe_id, fournisseur, date_piece, mois_tva,
      deposee_par_id, deposee_par_nom, created_at, updated_at)
      VALUES (1, NULL, 'piece_sans_chiffres', 'client', 'electricite', current_setting('essai.t_loyer')::bigint, 'EDF', '2027-03-02', '2027-03-01',
      1, 'Propriétaire A', now(), now());
  EXCEPTION WHEN OTHERS THEN refus := SQLERRM; END;
  IF refus IS NULL THEN RAISE EXCEPTION 'ÉCHEC R12 : type de la société sous un autre type de PILIQI accepté'; END IF;
  RAISE NOTICE 'OK R12 : %', refus;
END $$;

DO $$ DECLARE refus text; BEGIN
  BEGIN
    DELETE FROM types_de_charge_de_la_societe WHERE id = current_setting('essai.t_loyer')::bigint;
  EXCEPTION WHEN OTHERS THEN refus := SQLERRM; END;
  IF refus IS NULL THEN RAISE EXCEPTION 'ÉCHEC R13 : type qui sert supprimé'; END IF;
  RAISE NOTICE 'OK R13 : %', refus;
END $$;

DO $$ DECLARE refus text; n integer; BEGIN
  UPDATE types_de_charge_de_la_societe SET archive_le = now(), updated_at = now() WHERE id = current_setting('essai.t_gaz')::bigint;
  BEGIN
    INSERT INTO charges (societe_id, etablissement_id, etat, origine, type, type_de_la_societe_id, fournisseur, date_piece, mois_tva,
      deposee_par_id, deposee_par_nom, created_at, updated_at)
      VALUES (1, NULL, 'piece_sans_chiffres', 'client', 'gaz', current_setting('essai.t_gaz')::bigint, 'GRDF', '2027-03-02', '2027-03-01', 1, 'Propriétaire A', now(), now());
  EXCEPTION WHEN OTHERS THEN refus := SQLERRM; END;
  IF refus IS NULL THEN RAISE EXCEPTION 'ÉCHEC R14 : type archivé choisi'; END IF;
  RAISE NOTICE 'OK R14 : %', refus;
  DELETE FROM types_de_charge_de_la_societe WHERE id = current_setting('essai.t_gaz')::bigint;
  GET DIAGNOSTICS n = ROW_COUNT;
  IF n <> 1 THEN RAISE EXCEPTION 'ÉCHEC R14b : type qu''aucune charge ne porte non supprimé'; END IF;
  RAISE NOTICE 'OK R14b : type qu''aucune charge ne porte supprimé';
END $$;

-- Auteurs du cabinet : lien fini, colonnes manquantes, compte d'une autre société
DO $$ DECLARE refus text; BEGIN
  BEGIN
    INSERT INTO charges (societe_id, etablissement_id, etat, origine, type, fournisseur, date_piece, mois_tva,
      deposee_par_cabinet_id, deposee_cabinet_id, deposee_lien_id, deposee_par_nom, created_at, updated_at)
      VALUES (1, NULL, 'piece_sans_chiffres', 'comptable', 'autres', 'X', '2027-03-02', '2027-03-01', 4, 3, 4, 'Collaborateur C', now(), now());
  EXCEPTION WHEN OTHERS THEN refus := SQLERRM; END;
  IF refus IS NULL THEN RAISE EXCEPTION 'ÉCHEC R15 : écriture par un lien fini acceptée'; END IF;
  RAISE NOTICE 'OK R15 : %', refus;
  refus := NULL;
  BEGIN
    INSERT INTO charges (societe_id, etablissement_id, etat, origine, type, fournisseur, date_piece, mois_tva,
      deposee_par_cabinet_id, deposee_par_nom, created_at, updated_at)
      VALUES (1, NULL, 'piece_sans_chiffres', 'comptable', 'autres', 'X', '2027-03-02', '2027-03-01', 4, 'Collaborateur C', now(), now());
  EXCEPTION WHEN OTHERS THEN refus := SQLERRM; END;
  IF refus IS NULL THEN RAISE EXCEPTION 'ÉCHEC R16 : auteur du cabinet sans cabinet ni lien accepté'; END IF;
  RAISE NOTICE 'OK R16 : %', refus;
  refus := NULL;
  BEGIN
    INSERT INTO charges (societe_id, etablissement_id, etat, origine, type, fournisseur, date_piece, mois_tva,
      deposee_par_cabinet_id, deposee_cabinet_id, deposee_lien_id, deposee_par_nom, created_at, updated_at)
      VALUES (1, NULL, 'piece_sans_chiffres', 'comptable', 'autres', 'X', '2027-03-02', '2027-03-01', 1, 3, 1, 'Propriétaire A', now(), now());
  EXCEPTION WHEN OTHERS THEN refus := SQLERRM; END;
  IF refus IS NULL THEN RAISE EXCEPTION 'ÉCHEC R17 : compte d''une autre société comme auteur du cabinet accepté'; END IF;
  RAISE NOTICE 'OK R17 : %', refus;
END $$;

-- Panneau de l'établissement 1 : ni « Toute la société », ni l'établissement 2
SELECT set_config('piliqi.societe_id', '1', false), set_config('piliqi.etablissement_id', '1', false),
       set_config('piliqi.etablissements_lisibles', '1', false), set_config('piliqi.etablissements_ecriture', '1', false) \gset
DO $$ DECLARE refus text; BEGIN
  BEGIN
    PERFORM public.supprimer_charge_non_validee(current_setting('essai.c3_uuid')::uuid);
  EXCEPTION WHEN OTHERS THEN refus := SQLERRM; END;
  IF refus IS NULL THEN RAISE EXCEPTION 'ÉCHEC R18 : charge d''un autre établissement supprimée'; END IF;
  RAISE NOTICE 'OK R18 : %', refus;
END $$;

DO $$ DECLARE n bigint; refus text; BEGIN
  SELECT count(*) INTO n FROM charges;
  IF n <> 2 THEN RAISE EXCEPTION 'ÉCHEC L1 : % charges lues dans l''établissement 1 (2 attendues : C2 et C4)', n; END IF;
  SELECT count(*) INTO n FROM lignes_de_charge;
  IF n <> 2 THEN RAISE EXCEPTION 'ÉCHEC L1b : % lignes lues', n; END IF;
  SELECT count(*) INTO n FROM pieces_de_charge WHERE charge_id IN (current_setting('essai.c1')::bigint, current_setting('essai.c3')::bigint, current_setting('essai.c5')::bigint);
  IF n <> 0 THEN RAISE EXCEPTION 'ÉCHEC L1c : fichiers d''autres charges lus'; END IF;
  SELECT count(*) INTO n FROM fichiers_en_controle_societe;
  IF n <> 0 THEN RAISE EXCEPTION 'ÉCHEC L1d : envois d''un autre établissement lus'; END IF;
  RAISE NOTICE 'OK L1 : l''établissement 1 ne lit que ses charges, leurs lignes et leurs fichiers';
  BEGIN
    INSERT INTO charges (societe_id, etablissement_id, etat, origine, type, fournisseur, date_piece, mois_tva, deposee_par_id, deposee_par_nom, created_at, updated_at)
      VALUES (1, NULL, 'piece_sans_chiffres', 'client', 'autres', 'X', '2027-03-02', '2027-03-01', 2, 'Responsable A', now(), now());
  EXCEPTION WHEN OTHERS THEN refus := SQLERRM; END;
  IF refus IS NULL THEN RAISE EXCEPTION 'ÉCHEC R19 : charge de « Toute la société » écrite depuis un établissement'; END IF;
  RAISE NOTICE 'OK R19 : %', refus;
  refus := NULL;
  BEGIN
    INSERT INTO charges (societe_id, etablissement_id, etat, origine, type, fournisseur, date_piece, mois_tva, deposee_par_id, deposee_par_nom, created_at, updated_at)
      VALUES (1, 2, 'piece_sans_chiffres', 'client', 'autres', 'X', '2027-03-02', '2027-03-01', 2, 'Responsable A', now(), now());
  EXCEPTION WHEN OTHERS THEN refus := SQLERRM; END;
  IF refus IS NULL THEN RAISE EXCEPTION 'ÉCHEC R20 : charge d''un autre établissement écrite'; END IF;
  RAISE NOTICE 'OK R20 : %', refus;
  refus := NULL;
  BEGIN
    INSERT INTO lignes_de_charge (societe_id, charge_id, rang, nature, taux, ht, tva, ttc, pourcentage_nature, tva_deductible, created_at, updated_at)
      VALUES (1, current_setting('essai.c3')::bigint, 2, 'toute_la_tva', 2000, 100, 20, 120, 100, 20, now(), now());
  EXCEPTION WHEN OTHERS THEN refus := SQLERRM; END;
  IF refus IS NULL THEN RAISE EXCEPTION 'ÉCHEC R21 : ligne écrite dans la charge d''un autre établissement'; END IF;
  RAISE NOTICE 'OK R21 : %', refus;
  UPDATE charges SET note = 'essai' WHERE id = current_setting('essai.c3')::bigint;
  GET DIAGNOSTICS n = ROW_COUNT;
  IF n <> 0 THEN RAISE EXCEPTION 'ÉCHEC R22 : charge d''un autre établissement modifiée'; END IF;
  RAISE NOTICE 'OK R22 : modification hors portée sans effet (0 ligne)';
  refus := NULL;
  BEGIN
    INSERT INTO types_de_charge_de_la_societe (societe_id, nom, type_piliqi, cree_par_id, cree_par_nom, created_at, updated_at)
      VALUES (1, 'Type depuis un établissement', 'autres', 2, 'Responsable A', now(), now());
  EXCEPTION WHEN OTHERS THEN refus := SQLERRM; END;
  IF refus IS NULL THEN RAISE EXCEPTION 'ÉCHEC R23 : type créé depuis un établissement'; END IF;
  RAISE NOTICE 'OK R23 : %', refus;
END $$;

-- Suppression d'une charge non validée par la fonction de la base, depuis l'espace de la société
SELECT set_config('piliqi.societe_id', '1', false), set_config('piliqi.etablissement_id', '', false),
       set_config('piliqi.etablissements_lisibles', '1,2', false), set_config('piliqi.etablissements_ecriture', '1,2', false) \gset
SELECT chemin, taille, compte_dans_la_place FROM public.supprimer_charge_non_validee(current_setting('essai.c3_uuid')::uuid) ORDER BY chemin;
DO $$ DECLARE n bigint; BEGIN
  SELECT (SELECT count(*) FROM charges WHERE id = current_setting('essai.c3')::bigint)
       + (SELECT count(*) FROM lignes_de_charge WHERE charge_id = current_setting('essai.c3')::bigint)
       + (SELECT count(*) FROM pieces_de_charge WHERE charge_id = current_setting('essai.c3')::bigint)
       + (SELECT count(*) FROM fichiers_en_controle_societe WHERE charge_id = current_setting('essai.c3')::bigint) INTO n;
  IF n <> 0 THEN RAISE EXCEPTION 'ÉCHEC S1 : la charge supprimée laisse % lignes', n; END IF;
  RAISE NOTICE 'OK S1 : charge non validée supprimée avec ses lignes, ses fichiers et ses envois';
END $$;

-- Envois : contrôle terminé une seule fois, envoi pour une charge validée refusé
DO $$ DECLARE refus text; f bigint; BEGIN
  INSERT INTO fichiers_en_controle_societe (societe_id, envoi, ordre, role, charge_id, nom, taille, compte_dans_la_place, chemin_zone, ajoute_par_id, ajoute_par_nom, envoye_le)
    VALUES (1, uuidv7(), 1, 'piece_de_charge', current_setting('essai.c2')::bigint, 'reçu.png', 500, true, 'zone/ggg.png', 1, 'Propriétaire A', now()) RETURNING id INTO f;
  UPDATE fichiers_en_controle_societe SET etat = 'refuse', raison_refus = 'antivirus', termine_le = now() WHERE id = f;
  BEGIN
    UPDATE fichiers_en_controle_societe SET etat = 'accepte', raison_refus = NULL WHERE id = f;
  EXCEPTION WHEN OTHERS THEN refus := SQLERRM; END;
  IF refus IS NULL THEN RAISE EXCEPTION 'ÉCHEC R24 : envoi refusé repassé accepté'; END IF;
  RAISE NOTICE 'OK R24 : %', refus;
  refus := NULL;
  BEGIN
    INSERT INTO fichiers_en_controle_societe (societe_id, envoi, ordre, role, charge_id, nom, taille, compte_dans_la_place, chemin_zone, ajoute_par_id, ajoute_par_nom, envoye_le)
      VALUES (1, uuidv7(), 1, 'piece_de_charge', current_setting('essai.c1')::bigint, 'tard.pdf', 500, true, 'zone/hhh.pdf', 1, 'Propriétaire A', now());
  EXCEPTION WHEN OTHERS THEN refus := SQLERRM; END;
  IF refus IS NULL THEN RAISE EXCEPTION 'ÉCHEC R25 : envoi pour une charge validée accepté'; END IF;
  RAISE NOTICE 'OK R25 : %', refus;
END $$;

-- Société B : rien de A, et aucune clé vers A
SELECT set_config('piliqi.societe_id', '2', false), set_config('piliqi.etablissement_id', '', false),
       set_config('piliqi.etablissements_lisibles', '3', false), set_config('piliqi.etablissements_ecriture', '3', false) \gset
DO $$ DECLARE n bigint; refus text; BEGIN
  SELECT (SELECT count(*) FROM charges) + (SELECT count(*) FROM lignes_de_charge) + (SELECT count(*) FROM pieces_de_charge)
       + (SELECT count(*) FROM fichiers_en_controle_societe) + (SELECT count(*) FROM types_de_charge_de_la_societe) INTO n;
  IF n <> 0 THEN RAISE EXCEPTION 'ÉCHEC I1 : la société B lit % lignes de A', n; END IF;
  RAISE NOTICE 'OK I1 : la société B ne lit rien de A';
  BEGIN
    INSERT INTO charges (societe_id, etablissement_id, etat, origine, type, fournisseur, fournisseur_id, date_piece, mois_tva, deposee_par_id, deposee_par_nom, created_at, updated_at)
      VALUES (2, 3, 'piece_sans_chiffres', 'client', 'autres', 'X', 1, '2027-03-02', '2027-03-01', 3, 'Propriétaire B', now(), now());
  EXCEPTION WHEN OTHERS THEN refus := SQLERRM; END;
  IF refus IS NULL THEN RAISE EXCEPTION 'ÉCHEC I2 : fournisseur de A désigné par B'; END IF;
  RAISE NOTICE 'OK I2 : %', refus;
  refus := NULL;
  BEGIN
    INSERT INTO charges (societe_id, etablissement_id, etat, origine, type, fournisseur, date_piece, mois_tva, deposee_par_id, deposee_par_nom, created_at, updated_at)
      VALUES (2, 3, 'piece_sans_chiffres', 'client', 'autres', 'X', '2027-03-02', '2027-03-01', 1, 'Propriétaire A', now(), now());
  EXCEPTION WHEN OTHERS THEN refus := SQLERRM; END;
  IF refus IS NULL THEN RAISE EXCEPTION 'ÉCHEC I3 : compte de A déposant chez B'; END IF;
  RAISE NOTICE 'OK I3 : %', refus;
  refus := NULL;
  BEGIN
    INSERT INTO charges (societe_id, etablissement_id, etat, origine, type, fournisseur, date_piece, mois_tva, deposee_par_id, deposee_par_nom, created_at, updated_at)
      VALUES (1, NULL, 'piece_sans_chiffres', 'client', 'autres', 'X', '2027-03-02', '2027-03-01', 1, 'Propriétaire A', now(), now());
  EXCEPTION WHEN OTHERS THEN refus := SQLERRM; END;
  IF refus IS NULL THEN RAISE EXCEPTION 'ÉCHEC I4 : charge écrite dans A depuis B'; END IF;
  RAISE NOTICE 'OK I4 : %', refus;
END $$;

-- Espace du cabinet C : rien en lecture directe, ses lectures par les fonctions du lien
SELECT set_config('piliqi.societe_id', '3', false), set_config('piliqi.etablissement_id', '', false),
       set_config('piliqi.etablissements_lisibles', '', false), set_config('piliqi.etablissements_ecriture', '', false) \gset
DO $$ DECLARE n bigint; l1 uuid; l3 uuid; l4 uuid; BEGIN
  SELECT count(*) INTO n FROM charges;
  IF n <> 0 THEN RAISE EXCEPTION 'ÉCHEC K1 : le cabinet lit directement % charges', n; END IF;
  SELECT uuid INTO l1 FROM liens_cabinet WHERE id = 1;
  SELECT uuid INTO l3 FROM liens_cabinet WHERE id = 3;
  SELECT uuid INTO l4 FROM liens_cabinet WHERE id = 4;
  SELECT count(*) INTO n FROM public.charges_du_lien_du_mois(l1, '2027-03-01', NULL, false, 'toutes', NULL);
  -- C1, C2, C4, C5, extourne et charge nouvelle ; jamais une charge de l'établissement 2
  IF n <> 6 THEN RAISE EXCEPTION 'ÉCHEC K2 : % charges du lien (6 attendues)', n; END IF;
  SELECT count(*) INTO n FROM public.charges_du_lien_du_mois(l1, '2027-03-01', NULL, false, 'a_valider', NULL);
  IF n <> 1 THEN RAISE EXCEPTION 'ÉCHEC K3 : % charges à valider du lien (1 attendue)', n; END IF;
  SELECT count(*) INTO n FROM public.charges_du_lien_du_mois(l1, '2027-03-01', NULL, true, 'toutes', NULL);
  IF n <> 4 THEN RAISE EXCEPTION 'ÉCHEC K4 : % charges de « Toute la société » (4 attendues)', n; END IF;
  SELECT count(*) INTO n FROM public.charges_du_lien_du_mois(l3, '2027-03-01', NULL, false, 'toutes', NULL);
  IF n <> 0 THEN RAISE EXCEPTION 'ÉCHEC K5 : lien fini lu'; END IF;
  SELECT count(*) INTO n FROM public.charges_du_lien_du_mois(l4, '2027-03-01', NULL, false, 'toutes', NULL);
  IF n <> 0 THEN RAISE EXCEPTION 'ÉCHEC K6 : ancien lien lu'; END IF;
  SELECT count(*) INTO n FROM public.fichiers_d_une_charge_du_lien(l1, current_setting('essai.c5_uuid')::uuid);
  IF n <> 0 THEN RAISE EXCEPTION 'ÉCHEC K7 : pièce d''une facture de PILIQI lue sans tous les établissements'; END IF;
  SELECT count(*) INTO n FROM public.fichiers_d_une_charge_du_lien(l1, current_setting('essai.c1_uuid')::uuid);
  IF n <> 1 THEN RAISE EXCEPTION 'ÉCHEC K8 : % fichiers de C1 (1 attendu)', n; END IF;
  SELECT count(*) INTO n FROM public.lignes_d_une_charge_du_lien(l1, current_setting('essai.c1_uuid')::uuid);
  IF n <> 1 THEN RAISE EXCEPTION 'ÉCHEC K9 : % lignes de C1 (1 attendue)', n; END IF;
  SELECT coalesce(sum(nombre), 0) INTO n FROM public.charges_a_valider_des_liens_du_cabinet();
  IF n <> 1 THEN RAISE EXCEPTION 'ÉCHEC K10 : % charges à valider comptées (1 attendue : C2)', n; END IF;
  SELECT coalesce(sum(nombre), 0) INTO n FROM public.grille_des_charges_du_lien(l1, 2027, NULL, false);
  IF n <> 6 THEN RAISE EXCEPTION 'ÉCHEC K11 : grille de % charges (6 attendues)', n; END IF;
  SELECT sum(total_ttc) INTO n FROM public.grille_des_charges_du_lien(l1, 2027, NULL, true) WHERE etat = 'validee';
  -- C1 120 000 − extourne 120 000 + charge nouvelle 132 000 + C5 3 120
  IF n <> 135120 THEN RAISE EXCEPTION 'ÉCHEC K12 : TTC validé de « Toute la société » % (135 120 attendus)', n; END IF;
  RAISE NOTICE 'OK K1 à K12 : le cabinet ne lit que par son lien actif, l''extourne comptée en moins';
END $$;

SELECT set_config('piliqi.societe_id', '2', false) \gset
DO $$ DECLARE n bigint; l1 uuid; BEGIN
  SELECT uuid INTO l1 FROM liens_cabinet WHERE id = 1;
  SELECT count(*) INTO n FROM public.charges_du_lien_du_mois(l1, '2027-03-01', NULL, false, 'toutes', NULL);
  IF n <> 0 THEN RAISE EXCEPTION 'ÉCHEC K13 : une autre société lit par le lien du cabinet'; END IF;
  RAISE NOTICE 'OK K13 : le lien ne se lit que depuis son cabinet';
END $$;

-- Sans contexte : aucune ligne
SELECT set_config('piliqi.societe_id', '', false), set_config('piliqi.etablissement_id', '', false),
       set_config('piliqi.etablissements_lisibles', '', false), set_config('piliqi.etablissements_ecriture', '', false) \gset
DO $$ DECLARE n bigint; BEGIN
  SELECT (SELECT count(*) FROM charges) + (SELECT count(*) FROM lignes_de_charge) + (SELECT count(*) FROM pieces_de_charge)
       + (SELECT count(*) FROM fichiers_en_controle_societe) + (SELECT count(*) FROM types_de_charge_de_la_societe) INTO n;
  IF n <> 0 THEN RAISE EXCEPTION 'ÉCHEC C1 : % lignes lues sans contexte', n; END IF;
  RAISE NOTICE 'OK C1 : sans contexte, aucune ligne';
END $$;
RESET ROLE;

-- Effacement des envois de plus de 30 jours (l'envoi refusé vieilli par le superutilisateur de l'essai)
ALTER TABLE fichiers_en_controle_societe DISABLE TRIGGER fichiers_en_controle_societe_etat_une_fois;
UPDATE fichiers_en_controle_societe SET envoye_le = now() - interval '40 days', termine_le = now() - interval '40 days' WHERE nom = 'reçu.png';
ALTER TABLE fichiers_en_controle_societe ENABLE TRIGGER fichiers_en_controle_societe_etat_une_fois;
SET ROLE piliqi_app;
SELECT set_config('piliqi.societe_id', '1', false), set_config('piliqi.etablissement_id', '', false),
       set_config('piliqi.etablissements_lisibles', '1,2', false), set_config('piliqi.etablissements_ecriture', '1,2', false) \gset
SELECT chemin, taille, compte_dans_la_place, a_effacer FROM public.effacer_envois_de_charges_echus();
RESET ROLE;

-- ---------------------------------------------------------------------
-- 9. Contrôle de l'isolation (app:verifier-isolation) : 0 ligne attendue
-- ---------------------------------------------------------------------
SET ROLE piliqi_controle;
SELECT 'charges.etablissement' AS controle, c.id FROM charges c JOIN etablissements e ON e.id = c.etablissement_id WHERE e.societe_id <> c.societe_id
UNION ALL SELECT 'charges.type_de_la_societe', c.id FROM charges c JOIN types_de_charge_de_la_societe t ON t.id = c.type_de_la_societe_id WHERE t.societe_id <> c.societe_id OR t.type_piliqi <> c.type
UNION ALL SELECT 'charges.fournisseur', c.id FROM charges c JOIN fournisseurs f ON f.id = c.fournisseur_id WHERE f.societe_id <> c.societe_id
UNION ALL SELECT 'charges.charge_d_origine', c.id FROM charges c JOIN charges o ON o.id = c.charge_d_origine_id WHERE o.societe_id <> c.societe_id
UNION ALL SELECT 'charges.auteurs_societe', c.id FROM charges c JOIN users u ON u.id IN (c.deposee_par_id, c.validee_par_id, c.renvoyee_par_id) WHERE u.societe_id <> c.societe_id
UNION ALL SELECT 'charges.auteurs_cabinet', c.id FROM charges c JOIN users u ON u.id = c.deposee_par_cabinet_id AND u.societe_id IS DISTINCT FROM c.deposee_cabinet_id
UNION ALL SELECT 'charges.auteurs_cabinet', c.id FROM charges c JOIN users u ON u.id = c.validee_par_cabinet_id AND u.societe_id IS DISTINCT FROM c.validee_cabinet_id
UNION ALL SELECT 'charges.auteurs_cabinet', c.id FROM charges c JOIN users u ON u.id = c.renvoyee_par_cabinet_id AND u.societe_id IS DISTINCT FROM c.renvoyee_cabinet_id
UNION ALL SELECT 'charges.liens', c.id FROM charges c JOIN liens_cabinet l ON l.id IN (c.deposee_lien_id, c.validee_lien_id, c.renvoyee_lien_id) WHERE l.societe_id <> c.societe_id
UNION ALL SELECT 'lignes_de_charge.charge', x.id FROM lignes_de_charge x JOIN charges c ON c.id = x.charge_id WHERE c.societe_id <> x.societe_id
UNION ALL SELECT 'pieces_de_charge.charge', p.id FROM pieces_de_charge p JOIN charges c ON c.id = p.charge_id WHERE c.societe_id <> p.societe_id
UNION ALL SELECT 'pieces_de_charge.remplacee_par', p.id FROM pieces_de_charge p JOIN pieces_de_charge r ON r.id = p.remplacee_par_id WHERE r.societe_id <> p.societe_id OR r.charge_id <> p.charge_id
UNION ALL SELECT 'pieces_de_charge.auteurs', p.id FROM pieces_de_charge p JOIN users u ON u.id IN (p.ajoutee_par_id, p.retiree_par_id) WHERE u.societe_id <> p.societe_id
UNION ALL SELECT 'fichiers_en_controle_societe.document', f.id FROM fichiers_en_controle_societe f LEFT JOIN charges c ON c.id = f.charge_id LEFT JOIN fournisseurs o ON o.id = f.fournisseur_id
  WHERE c.societe_id <> f.societe_id OR o.societe_id <> f.societe_id
UNION ALL SELECT 'fichiers_en_controle_societe.piece', f.id FROM fichiers_en_controle_societe f JOIN pieces_de_charge p ON p.id = f.piece_de_charge_id WHERE p.societe_id <> f.societe_id OR p.charge_id IS DISTINCT FROM f.charge_id
UNION ALL SELECT 'fichiers_en_controle_societe.piece_jointe', f.id FROM fichiers_en_controle_societe f JOIN pieces_jointes_fournisseurs p ON p.id = f.piece_jointe_fournisseur_id WHERE p.societe_id <> f.societe_id OR p.fournisseur_id IS DISTINCT FROM f.fournisseur_id
UNION ALL SELECT 'types_de_charge_de_la_societe.auteur', t.id FROM types_de_charge_de_la_societe t JOIN users u ON u.id = t.cree_par_id WHERE u.societe_id <> t.societe_id;
RESET ROLE;

-- ---------------------------------------------------------------------
-- 10. Catalogue : noms d'au plus 63 octets, sécurité forcée, droits
-- ---------------------------------------------------------------------
SELECT 'nom trop long' AS controle, n.nom, octet_length(n.nom) FROM (
  SELECT conname::text AS nom FROM pg_constraint WHERE conrelid IN ('charges'::regclass, 'lignes_de_charge'::regclass, 'pieces_de_charge'::regclass, 'fichiers_en_controle_societe'::regclass, 'types_de_charge_de_la_societe'::regclass)
  UNION ALL SELECT indexrelid::regclass::text FROM pg_index WHERE indrelid IN ('charges'::regclass, 'lignes_de_charge'::regclass, 'pieces_de_charge'::regclass, 'fichiers_en_controle_societe'::regclass, 'types_de_charge_de_la_societe'::regclass)
  UNION ALL SELECT polname::text FROM pg_policy WHERE polrelid IN ('charges'::regclass, 'lignes_de_charge'::regclass, 'pieces_de_charge'::regclass, 'fichiers_en_controle_societe'::regclass, 'types_de_charge_de_la_societe'::regclass)
  UNION ALL SELECT tgname::text FROM pg_trigger WHERE NOT tgisinternal AND tgrelid IN ('charges'::regclass, 'lignes_de_charge'::regclass, 'pieces_de_charge'::regclass, 'fichiers_en_controle_societe'::regclass, 'types_de_charge_de_la_societe'::regclass)
  UNION ALL SELECT proname::text FROM pg_proc WHERE pronamespace = 'public'::regnamespace) n
 WHERE octet_length(n.nom) > 63;

SELECT relname, relrowsecurity, relforcerowsecurity, pg_get_userbyid(relowner) AS proprietaire,
       has_table_privilege('piliqi_app', oid, 'SELECT') AS lit, has_table_privilege('piliqi_app', oid, 'DELETE') AS efface,
       has_table_privilege('piliqi_app', oid, 'TRUNCATE') AS vide, has_table_privilege('piliqi_controle', oid, 'INSERT') AS controle_ecrit
  FROM pg_class WHERE relname IN ('charges', 'lignes_de_charge', 'pieces_de_charge', 'fichiers_en_controle_societe', 'types_de_charge_de_la_societe') ORDER BY relname;

SELECT p.proname, p.prosecdef AS definer, pg_get_userbyid(p.proowner) AS proprietaire, has_function_privilege('piliqi_app', p.oid, 'EXECUTE') AS app_execute
  FROM pg_proc p JOIN pg_language g ON g.oid = p.prolang
 WHERE p.pronamespace = 'public'::regnamespace AND g.lanname IN ('plpgsql', 'sql')
 ORDER BY p.proname;

SELECT tablename, policyname, cmd, roles FROM pg_policies WHERE tablename IN ('charges', 'lignes_de_charge', 'pieces_de_charge', 'fichiers_en_controle_societe', 'types_de_charge_de_la_societe') ORDER BY tablename, policyname;
