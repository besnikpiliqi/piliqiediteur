-- ---------------------------------------------------------------------
-- Indemnités kilométriques (panneau de l'établissement 2, compte 2 « Responsable A ») :
-- véhicule, kilomètres hors de PILIQI, trajet, carte grise, validation sous verrou, extourne
-- ---------------------------------------------------------------------
SELECT set_config('piliqi.societe_id', '1', false), set_config('piliqi.etablissement_id', '2', false),
       set_config('piliqi.etablissements_lisibles', '2', false), set_config('piliqi.etablissements_ecriture', '2', false) \gset
SELECT set_config('essai.bareme', '{"type":"automobile","puissance":5,"tranches":[{"jusqu_a":5000,"millieme_par_km":636,"centimes":0},{"jusqu_a":20000,"millieme_par_km":357,"centimes":139500},{"jusqu_a":null,"millieme_par_km":427,"centimes":0}]}', false) \gset
INSERT INTO vehicules_personnels (societe_id, user_id, type, puissance_fiscale, electrique, immatriculation, created_at, updated_at)
  VALUES (1, 2, 'automobile', 5, false, 'AB-123-CD', now(), now());
SELECT set_config('essai.v1', id::text, false), set_config('essai.v1_uuid', uuid::text, false) FROM vehicules_personnels WHERE user_id = 2 AND remplace_le IS NULL \gset
DO $$ DECLARE refus text; BEGIN
  BEGIN
    INSERT INTO vehicules_personnels (societe_id, user_id, type, puissance_fiscale, electrique, immatriculation, created_at, updated_at)
      VALUES (1, 2, 'automobile', 6, false, 'ab 123 cd', now(), now());
  EXCEPTION WHEN OTHERS THEN refus := SQLERRM; END;
  IF refus IS NULL THEN RAISE EXCEPTION 'ÉCHEC T1 : deux véhicules actifs du compte à la même immatriculation'; END IF;
  RAISE NOTICE 'OK T1 : %', refus;
  -- un autre compte de la société garde la même immatriculation
  INSERT INTO vehicules_personnels (societe_id, user_id, type, puissance_fiscale, electrique, immatriculation, created_at, updated_at)
    VALUES (1, 1, 'automobile', 5, false, 'AB-123-CD', now(), now());
  refus := NULL;
  BEGIN
    INSERT INTO vehicules_personnels (societe_id, user_id, type, puissance_fiscale, electrique, immatriculation, created_at, updated_at)
      VALUES (1, 5, 'automobile', 4, false, 'XY-456-ZT', now(), now());
  EXCEPTION WHEN OTHERS THEN refus := SQLERRM; END;
  IF refus IS NULL THEN RAISE EXCEPTION 'ÉCHEC T2 : véhicule de l''expert-comptable déclaré dans la société qu''il suit'; END IF;
  RAISE NOTICE 'OK T2 : %', refus;
  refus := NULL;
  BEGIN
    INSERT INTO vehicules_personnels (societe_id, user_id, type, puissance_fiscale, electrique, immatriculation, created_at, updated_at)
      VALUES (1, 2, 'automobile', NULL, false, 'ZZ-999-ZZ', now(), now());
  EXCEPTION WHEN OTHERS THEN refus := SQLERRM; END;
  IF refus IS NULL THEN RAISE EXCEPTION 'ÉCHEC T3 : automobile sans puissance administrative'; END IF;
  RAISE NOTICE 'OK T3 : %', refus;
END $$;

-- T4 kilomètres de 2027 déjà indemnisés hors de PILIQI : une saisie, figée
INSERT INTO kilometres_hors_piliqi (societe_id, user_id, immatriculation, annee, kilometres, saisis_le, created_at, updated_at)
  VALUES (1, 2, 'AB-123-CD', 2027, 4800, now(), now(), now());
DO $$ DECLARE refus text; n bigint; BEGIN
  BEGIN
    INSERT INTO kilometres_hors_piliqi (societe_id, user_id, immatriculation, annee, kilometres, saisis_le, created_at, updated_at)
      VALUES (1, 2, 'ab123cd', 2027, 100, now(), now(), now());
  EXCEPTION WHEN OTHERS THEN refus := SQLERRM; END;
  IF refus IS NULL THEN RAISE EXCEPTION 'ÉCHEC T4 : deux saisies de la même année'; END IF;
  RAISE NOTICE 'OK T4 : %', refus;
  refus := NULL;
  BEGIN
    UPDATE kilometres_hors_piliqi SET kilometres = 0 WHERE user_id = 2;
  EXCEPTION WHEN OTHERS THEN refus := SQLERRM; END;
  IF refus IS NULL THEN RAISE EXCEPTION 'ÉCHEC T4b : kilomètres hors de PILIQI modifiés'; END IF;
  RAISE NOTICE 'OK T4b : %', refus;
  refus := NULL;
  BEGIN
    INSERT INTO kilometres_hors_piliqi (societe_id, user_id, immatriculation, annee, kilometres, saisis_le, created_at, updated_at)
      VALUES (1, 2, 'QQ-111-QQ', 2027, 10, now(), now(), now());
  EXCEPTION WHEN OTHERS THEN refus := SQLERRM; END;
  IF refus IS NULL THEN RAISE EXCEPTION 'ÉCHEC T4c : kilomètres d''une immatriculation sans véhicule du compte'; END IF;
  RAISE NOTICE 'OK T4c : %', refus;
  -- T5 : trajet du compte 1 sans sa saisie de l'année
  refus := NULL;
  BEGIN
    INSERT INTO charges (societe_id, etablissement_id, etat, origine, note_de_frais, type, date_piece, mois_tva,
      total_ht, total_tva, total_ttc, total_tva_deductible, deposee_par_id, deposee_par_nom, created_at, updated_at)
      VALUES (1, 2, 'a_valider', 'trajet', true, 'indemnites_kilometriques', '2027-06-11', '2027-06-01', 0, 0, 0, 0, 1, 'Propriétaire A', now(), now())
      RETURNING id INTO n;
    INSERT INTO trajets (societe_id, user_id, vehicule_id, charge_id, date_trajet, depart, arrivee, motif, kilometres, immatriculation_cle, created_at, updated_at)
      VALUES (1, 1, (SELECT id FROM vehicules_personnels WHERE user_id = 1), n, '2027-06-11', 'Lyon', 'Vienne', 'Client', 30, 'X', now(), now());
  EXCEPTION WHEN OTHERS THEN refus := SQLERRM; END;
  IF refus IS NULL THEN RAISE EXCEPTION 'ÉCHEC T5 : trajet sans les kilomètres hors de PILIQI de l''année'; END IF;
  RAISE NOTICE 'OK T5 : %', refus;
END $$;

-- T6 trajet de 320 km (charge d'un trajet, sans TVA, sans montant avant sa validation)
BEGIN;
INSERT INTO charges (societe_id, etablissement_id, etat, origine, note_de_frais, type, date_piece, mois_tva,
  total_ht, total_tva, total_ttc, total_tva_deductible, deposee_par_id, deposee_par_nom, created_at, updated_at)
  VALUES (1, 2, 'a_valider', 'trajet', true, 'indemnites_kilometriques', '2027-06-10', '2027-06-01', 0, 0, 0, 0, 2, 'Responsable A', now(), now())
  RETURNING id AS ct1 \gset
SELECT set_config('essai.ct1', :'ct1', false) \gset
INSERT INTO lignes_de_charge (societe_id, charge_id, rang, nature, taux, sans_tva, ht, tva, ttc, pourcentage_nature, tva_deductible, created_at, updated_at)
  VALUES (1, :ct1, 1, 'toute_la_tva', NULL, true, 0, 0, 0, 0, 0, now(), now());
INSERT INTO trajets (societe_id, user_id, vehicule_id, charge_id, date_trajet, depart, arrivee, motif, kilometres, immatriculation_cle, created_at, updated_at)
  VALUES (1, 2, current_setting('essai.v1')::bigint, :ct1, '2027-06-10', 'Lyon', 'Grenoble', 'Chantier', 320, 'ignorée', now(), now())
  RETURNING id AS t1 \gset
SELECT set_config('essai.t1', :'t1', false) \gset
COMMIT;
DO $$ DECLARE refus text; k text; BEGIN
  SELECT immatriculation_cle INTO k FROM trajets WHERE id = current_setting('essai.t1')::bigint;
  IF k <> 'AB123CD' THEN RAISE EXCEPTION 'ÉCHEC T6 : immatriculation du trajet % (celle du véhicule attendue)', k; END IF;
  RAISE NOTICE 'OK T6 : trajet ajouté, immatriculation prise du véhicule, aucun montant';
  BEGIN
    UPDATE trajets SET valide_le = now(), bareme_annee = 2025, bareme = current_setting('essai.bareme')::jsonb, electrique = false,
      kilometres_avant = 4800, montant_avant = 305280, montant_apres = 322284, montant = 17004 WHERE id = current_setting('essai.t1')::bigint;
  EXCEPTION WHEN OTHERS THEN refus := SQLERRM; END;
  IF refus IS NULL THEN RAISE EXCEPTION 'ÉCHEC T7 : trajet validé sans carte grise'; END IF;
  RAISE NOTICE 'OK T7 : %', refus;
END $$;

-- T8 carte grise : envoi contrôlé par le compte du véhicule, accepté, jointe au véhicule, une fois
INSERT INTO fichiers_en_controle_societe (societe_id, envoi, ordre, role, vehicule_id, nom, taille, compte_dans_la_place, chemin_zone, ajoute_par_id, ajoute_par_nom, envoye_le)
  VALUES (1, uuidv7(), 1, 'carte_grise', current_setting('essai.v1')::bigint, 'carte-grise.jpg', 3000, false, 'zone/cg.jpg', 2, 'Responsable A', now())
  RETURNING id AS cg \gset
BEGIN;
UPDATE vehicules_personnels SET carte_grise_nom = 'carte-grise.jpg', carte_grise_type_mime = 'image/jpeg', carte_grise_taille = 3000,
  carte_grise_empreinte = repeat('1', 64), carte_grise_chemin = 'societe-1/cg.jpg',
  carte_grise_chemin_affichage = 'societe-1/cg-net.jpg', carte_grise_empreinte_affichage = repeat('2', 64), carte_grise_recue_le = now(), updated_at = now()
 WHERE id = current_setting('essai.v1')::bigint;
UPDATE fichiers_en_controle_societe SET etat = 'accepte', empreinte = repeat('1', 64), termine_le = now(), jointe_au_vehicule = true WHERE id = :cg;
COMMIT;
DO $$ DECLARE refus text; BEGIN
  BEGIN
    INSERT INTO fichiers_en_controle_societe (societe_id, envoi, ordre, role, vehicule_id, nom, taille, compte_dans_la_place, chemin_zone, ajoute_par_id, ajoute_par_nom, envoye_le)
      VALUES (1, uuidv7(), 1, 'carte_grise', current_setting('essai.v1')::bigint, 'autre.jpg', 3000, false, 'zone/cg2.jpg', 2, 'Responsable A', now());
  EXCEPTION WHEN OTHERS THEN refus := SQLERRM; END;
  IF refus IS NULL THEN RAISE EXCEPTION 'ÉCHEC T8 : seconde carte grise d''un véhicule'; END IF;
  RAISE NOTICE 'OK T8 : %', refus;
  refus := NULL;
  BEGIN
    INSERT INTO fichiers_en_controle_societe (societe_id, envoi, ordre, role, vehicule_id, nom, taille, compte_dans_la_place, chemin_zone, ajoute_par_id, ajoute_par_nom, envoye_le)
      VALUES (1, uuidv7(), 1, 'carte_grise', (SELECT id FROM vehicules_personnels WHERE user_id = 1), 'cg.jpg', 3000, false, 'zone/cg3.jpg', 2, 'Responsable A', now());
  EXCEPTION WHEN OTHERS THEN refus := SQLERRM; END;
  IF refus IS NULL THEN RAISE EXCEPTION 'ÉCHEC T8b : carte grise déposée par un autre compte que celui du véhicule'; END IF;
  RAISE NOTICE 'OK T8b : %', refus;
  refus := NULL;
  BEGIN
    UPDATE vehicules_personnels SET carte_grise_chemin = 'societe-1/autre.jpg' WHERE id = current_setting('essai.v1')::bigint;
  EXCEPTION WHEN OTHERS THEN refus := SQLERRM; END;
  IF refus IS NULL THEN RAISE EXCEPTION 'ÉCHEC T8c : carte grise jointe remplacée'; END IF;
  RAISE NOTICE 'OK T8c : %', refus;
  -- T8d : une carte grise ne compte jamais dans la place (place-des-documents.md, l. 14)
  refus := NULL;
  BEGIN
    INSERT INTO fichiers_en_controle_societe (societe_id, envoi, ordre, role, vehicule_id, nom, taille, compte_dans_la_place, chemin_zone, ajoute_par_id, ajoute_par_nom, envoye_le)
      VALUES (1, uuidv7(), 1, 'carte_grise', (SELECT id FROM vehicules_personnels WHERE user_id = 1), 'cg.jpg', 3000, true, 'zone/cg4.jpg', 1, 'Propriétaire A', now());
  EXCEPTION WHEN OTHERS THEN refus := SQLERRM; END;
  IF refus IS NULL OR refus NOT LIKE '%fichiers_en_controle_societe_un_seul_document%' THEN RAISE EXCEPTION 'ÉCHEC T8d : carte grise comptée dans la place (%)', refus; END IF;
  RAISE NOTICE 'OK T8d : %', refus;
  -- T9 : cumul d'avant faux
  refus := NULL;
  BEGIN
    UPDATE trajets SET valide_le = now(), bareme_annee = 2025, bareme = current_setting('essai.bareme')::jsonb, electrique = false,
      kilometres_avant = 4000, montant_avant = 254400, montant_apres = 274752, montant = 20352 WHERE id = current_setting('essai.t1')::bigint;
  EXCEPTION WHEN OTHERS THEN refus := SQLERRM; END;
  IF refus IS NULL THEN RAISE EXCEPTION 'ÉCHEC T9 : cumul d''avant faux accepté'; END IF;
  RAISE NOTICE 'OK T9 : %', refus;
END $$;

-- T10 validation : verrou de la ligne des kilomètres de l'année, cumul, calcul posé une fois, état du trajet
--     (PDF de PILIQI, jamais compté), ligne et charge au montant : 3 222,84 € − 3 052,80 € = 170,04 €
BEGIN;
SELECT kilometres AS hors FROM kilometres_hors_piliqi WHERE societe_id = 1 AND user_id = 2 AND immatriculation_cle = 'AB123CD' AND annee = 2027 FOR NO KEY UPDATE \gset
SELECT :hors + coalesce(sum(kilometres), 0) AS avant FROM trajets
 WHERE societe_id = 1 AND user_id = 2 AND immatriculation_cle = 'AB123CD' AND annee = 2027 AND valide_le IS NOT NULL AND extourne_le IS NULL \gset
UPDATE trajets SET valide_le = now(), bareme_annee = 2025, bareme = current_setting('essai.bareme')::jsonb, electrique = false,
  kilometres_avant = :avant, montant_avant = 305280, montant_apres = 322284, montant = 17004, updated_at = now() WHERE id = current_setting('essai.t1')::bigint;
INSERT INTO pieces_de_charge (societe_id, charge_id, ordre, envoi, etat_du_trajet, nom, type_mime, taille, compte_dans_la_place, empreinte, chemin_original,
  analysee_le, recu_le, ajoutee_par_id, ajoutee_par_nom, created_at, updated_at)
  VALUES (1, current_setting('essai.ct1')::bigint, 1, uuidv7(), true, 'etat-du-trajet.pdf', 'application/pdf', 900, false, repeat('3', 64), 'societe-1/trajet-1.pdf',
  now(), now(), 1, 'Propriétaire A', now(), now());
UPDATE lignes_de_charge SET ht = 17004, ttc = 17004, updated_at = now() WHERE charge_id = current_setting('essai.ct1')::bigint;
UPDATE charges SET total_ht = 17004, total_ttc = 17004, etat = 'validee', validee_par = 'proprietaire', validee_par_id = 1, validee_par_nom = 'Propriétaire A',
  validee_le = now(), mois_tva_fixe = true, updated_at = now() WHERE id = current_setting('essai.ct1')::bigint;
COMMIT;
DO $$ DECLARE refus text; m bigint; BEGIN
  SELECT montant INTO m FROM trajets WHERE id = current_setting('essai.t1')::bigint;
  IF m <> 17004 THEN RAISE EXCEPTION 'ÉCHEC T10 : montant % (17 004 centimes attendus)', m; END IF;
  RAISE NOTICE 'OK T10 : trajet validé, 170,04 €, calcul posé une fois';
  BEGIN
    UPDATE trajets SET kilometres = 10 WHERE id = current_setting('essai.t1')::bigint;
  EXCEPTION WHEN OTHERS THEN refus := SQLERRM; END;
  IF refus IS NULL THEN RAISE EXCEPTION 'ÉCHEC T11 : trajet validé modifié'; END IF;
  RAISE NOTICE 'OK T11 : %', refus;
  refus := NULL;
  BEGIN
    UPDATE vehicules_personnels SET puissance_fiscale = 7 WHERE id = current_setting('essai.v1')::bigint;
  EXCEPTION WHEN OTHERS THEN refus := SQLERRM; END;
  IF refus IS NULL THEN RAISE EXCEPTION 'ÉCHEC T11b : véhicule d''un trajet validé modifié'; END IF;
  RAISE NOTICE 'OK T11b : %', refus;
  -- validation d'une charge d'un trajet sans son calcul
  refus := NULL;
  BEGIN
    INSERT INTO charges (societe_id, etablissement_id, etat, origine, note_de_frais, type, date_piece, mois_tva,
      total_ht, total_tva, total_ttc, total_tva_deductible, deposee_par_id, deposee_par_nom, created_at, updated_at)
      VALUES (1, 2, 'a_valider', 'trajet', true, 'indemnites_kilometriques', '2027-06-12', '2027-06-01', 0, 0, 0, 0, 2, 'Responsable A', now(), now())
      RETURNING id INTO m;
    INSERT INTO lignes_de_charge (societe_id, charge_id, rang, nature, taux, sans_tva, ht, tva, ttc, pourcentage_nature, tva_deductible, created_at, updated_at)
      VALUES (1, m, 1, 'toute_la_tva', NULL, true, 5000, 0, 5000, 0, 0, now(), now());
    INSERT INTO pieces_de_charge (societe_id, charge_id, ordre, envoi, etat_du_trajet, nom, type_mime, taille, compte_dans_la_place, empreinte, chemin_original,
      analysee_le, recu_le, ajoutee_par_id, ajoutee_par_nom, created_at, updated_at)
      VALUES (1, m, 1, uuidv7(), true, 'etat.pdf', 'application/pdf', 900, false, repeat('4', 64), 'societe-1/trajet-x.pdf', now(), now(), 1, 'Propriétaire A', now(), now());
    UPDATE charges SET total_ht = 5000, total_ttc = 5000, etat = 'validee', validee_par = 'proprietaire', validee_par_id = 1, validee_par_nom = 'Propriétaire A',
      validee_le = now() WHERE id = m;
    SET CONSTRAINTS ALL IMMEDIATE;
  EXCEPTION WHEN OTHERS THEN refus := SQLERRM; END;
  IF refus IS NULL THEN RAISE EXCEPTION 'ÉCHEC T11c : charge d''un trajet validée sans trajet calculé'; END IF;
  RAISE NOTICE 'OK T11c : %', refus;
END $$;

-- T12 second trajet de 100 km : cumul d'avant 4 800 + 320 = 5 120 ; 3 258,54 € − 3 222,84 € = 35,70 €
BEGIN;
INSERT INTO charges (societe_id, etablissement_id, etat, origine, note_de_frais, type, date_piece, mois_tva,
  total_ht, total_tva, total_ttc, total_tva_deductible, deposee_par_id, deposee_par_nom, created_at, updated_at)
  VALUES (1, 2, 'a_valider', 'trajet', true, 'indemnites_kilometriques', '2027-06-20', '2027-06-01', 0, 0, 0, 0, 2, 'Responsable A', now(), now())
  RETURNING id AS ct2 \gset
INSERT INTO lignes_de_charge (societe_id, charge_id, rang, nature, taux, sans_tva, ht, tva, ttc, pourcentage_nature, tva_deductible, created_at, updated_at)
  VALUES (1, :ct2, 1, 'toute_la_tva', NULL, true, 0, 0, 0, 0, 0, now(), now());
INSERT INTO trajets (societe_id, user_id, vehicule_id, charge_id, date_trajet, depart, arrivee, motif, aller_retour, kilometres, immatriculation_cle, created_at, updated_at)
  VALUES (1, 2, current_setting('essai.v1')::bigint, :ct2, '2027-06-20', 'Lyon', 'Bourg-en-Bresse', 'Fournisseur', true, 100, 'ignorée', now(), now())
  RETURNING id AS t2 \gset
SELECT kilometres AS hors FROM kilometres_hors_piliqi WHERE societe_id = 1 AND user_id = 2 AND immatriculation_cle = 'AB123CD' AND annee = 2027 FOR NO KEY UPDATE \gset
SELECT :hors + coalesce(sum(kilometres), 0) AS avant FROM trajets
 WHERE societe_id = 1 AND user_id = 2 AND immatriculation_cle = 'AB123CD' AND annee = 2027 AND valide_le IS NOT NULL AND extourne_le IS NULL \gset
UPDATE trajets SET valide_le = now(), bareme_annee = 2025, bareme = current_setting('essai.bareme')::jsonb, electrique = false,
  kilometres_avant = :avant, montant_avant = 322284, montant_apres = 325854, montant = 3570, updated_at = now() WHERE id = :t2;
INSERT INTO pieces_de_charge (societe_id, charge_id, ordre, envoi, etat_du_trajet, nom, type_mime, taille, compte_dans_la_place, empreinte, chemin_original,
  analysee_le, recu_le, ajoutee_par_id, ajoutee_par_nom, created_at, updated_at)
  VALUES (1, :ct2, 1, uuidv7(), true, 'etat-du-trajet.pdf', 'application/pdf', 900, false, repeat('3', 64), 'societe-1/trajet-2.pdf',
  now(), now(), 1, 'Propriétaire A', now(), now());
UPDATE lignes_de_charge SET ht = 3570, ttc = 3570, updated_at = now() WHERE charge_id = :ct2;
UPDATE charges SET total_ht = 3570, total_ttc = 3570, etat = 'validee', validee_par = 'proprietaire', validee_par_id = 1, validee_par_nom = 'Propriétaire A',
  validee_le = now(), mois_tva_fixe = true, updated_at = now() WHERE id = :ct2;
COMMIT;
DO $$ DECLARE n bigint; BEGIN
  SELECT kilometres_avant INTO n FROM trajets WHERE montant = 3570;
  IF n <> 5120 THEN RAISE EXCEPTION 'ÉCHEC T12 : cumul d''avant % (5 120 attendus)', n; END IF;
  RAISE NOTICE 'OK T12 : second trajet au cumul de l''année, 35,70 €';
END $$;

-- T13 « Corriger » le premier trajet : extourne de sa charge et du trajet, une fois ; le cumul ne le compte plus
BEGIN;
INSERT INTO charges (societe_id, etablissement_id, nature, charge_d_origine_id, motif_correction, etat, origine, type, date_piece, mois_tva, mois_tva_fixe,
  total_ht, total_tva, total_ttc, total_tva_deductible, deposee_par_id, deposee_par_nom, created_at, updated_at)
  VALUES (1, 2, 'extourne', current_setting('essai.ct1')::bigint, 'Kilomètres mal saisis', 'a_valider', 'trajet', 'indemnites_kilometriques', '2027-06-10', '2027-06-01', true,
  17004, 0, 17004, 0, 1, 'Propriétaire A', now(), now())
  RETURNING id AS x1 \gset
INSERT INTO lignes_de_charge (societe_id, charge_id, rang, nature, taux, sans_tva, ht, tva, ttc, pourcentage_nature, tva_deductible, created_at, updated_at)
  VALUES (1, :x1, 1, 'toute_la_tva', NULL, true, 17004, 0, 17004, 0, 0, now(), now());
UPDATE charges SET etat = 'validee', validee_par = 'proprietaire', validee_par_id = 1, validee_par_nom = 'Propriétaire A', validee_le = now(), updated_at = now() WHERE id = :x1;
UPDATE trajets SET extourne_le = now(), updated_at = now() WHERE id = current_setting('essai.t1')::bigint;
COMMIT;
DO $$ DECLARE refus text; n bigint; BEGIN
  SELECT 4800 + coalesce(sum(kilometres), 0) INTO n FROM trajets
   WHERE societe_id = 1 AND user_id = 2 AND immatriculation_cle = 'AB123CD' AND annee = 2027 AND valide_le IS NOT NULL AND extourne_le IS NULL;
  IF n <> 4900 THEN RAISE EXCEPTION 'ÉCHEC T13 : cumul après l''extourne % (4 900 attendus)', n; END IF;
  RAISE NOTICE 'OK T13 : trajet extourné hors du cumul (4 900 km)';
  BEGIN
    UPDATE trajets SET extourne_le = now() + interval '1 day' WHERE id = current_setting('essai.t1')::bigint;
  EXCEPTION WHEN OTHERS THEN refus := SQLERRM; END;
  IF refus IS NULL THEN RAISE EXCEPTION 'ÉCHEC T13b : extourne d''un trajet changée'; END IF;
  RAISE NOTICE 'OK T13b : %', refus;
  refus := NULL;
  BEGIN
    UPDATE trajets SET extourne_le = now() WHERE montant = 3570;
  EXCEPTION WHEN OTHERS THEN refus := SQLERRM; END;
  IF refus IS NULL THEN RAISE EXCEPTION 'ÉCHEC T13c : trajet extourné sans l''extourne de sa charge'; END IF;
  RAISE NOTICE 'OK T13c : %', refus;
END $$;

-- T14 remplacement du véhicule : le remplacé ne porte plus de trajet, un nouveau reprend l'immatriculation ;
--     trajet non validé supprimé avec sa charge par la fonction de la base
UPDATE vehicules_personnels SET remplace_le = now(), updated_at = now() WHERE id = current_setting('essai.v1')::bigint;
INSERT INTO vehicules_personnels (societe_id, user_id, type, puissance_fiscale, electrique, immatriculation, created_at, updated_at)
  VALUES (1, 2, 'automobile', 5, true, 'AB-123-CD', now(), now());
DO $$ DECLARE refus text; n bigint; BEGIN
  BEGIN
    INSERT INTO charges (societe_id, etablissement_id, etat, origine, note_de_frais, type, date_piece, mois_tva,
      total_ht, total_tva, total_ttc, total_tva_deductible, deposee_par_id, deposee_par_nom, created_at, updated_at)
      VALUES (1, 2, 'a_valider', 'trajet', true, 'indemnites_kilometriques', '2027-07-01', '2027-07-01', 0, 0, 0, 0, 2, 'Responsable A', now(), now())
      RETURNING id INTO n;
    INSERT INTO trajets (societe_id, user_id, vehicule_id, charge_id, date_trajet, depart, arrivee, motif, kilometres, immatriculation_cle, created_at, updated_at)
      VALUES (1, 2, current_setting('essai.v1')::bigint, n, '2027-07-01', 'Lyon', 'Mâcon', 'Client', 70, 'X', now(), now());
  EXCEPTION WHEN OTHERS THEN refus := SQLERRM; END;
  IF refus IS NULL THEN RAISE EXCEPTION 'ÉCHEC T14 : trajet sur un véhicule remplacé'; END IF;
  RAISE NOTICE 'OK T14 : %', refus;
END $$;
BEGIN;
INSERT INTO charges (societe_id, etablissement_id, etat, origine, note_de_frais, type, date_piece, mois_tva,
  total_ht, total_tva, total_ttc, total_tva_deductible, deposee_par_id, deposee_par_nom, created_at, updated_at)
  VALUES (1, 2, 'a_valider', 'trajet', true, 'indemnites_kilometriques', '2027-07-02', '2027-07-01', 0, 0, 0, 0, 2, 'Responsable A', now(), now())
  RETURNING id AS ct3, uuid AS ct3_uuid \gset
INSERT INTO lignes_de_charge (societe_id, charge_id, rang, nature, taux, sans_tva, ht, tva, ttc, pourcentage_nature, tva_deductible, created_at, updated_at)
  VALUES (1, :ct3, 1, 'toute_la_tva', NULL, true, 0, 0, 0, 0, 0, now(), now());
INSERT INTO trajets (societe_id, user_id, vehicule_id, charge_id, date_trajet, depart, arrivee, motif, kilometres, immatriculation_cle, created_at, updated_at)
  VALUES (1, 2, (SELECT id FROM vehicules_personnels WHERE user_id = 2 AND remplace_le IS NULL), :ct3, '2027-07-02', 'Lyon', 'Mâcon', 'Client', 70, 'X', now(), now());
COMMIT;
SELECT count(*) AS chemins_effaces FROM public.supprimer_charge_non_validee(:'ct3_uuid'::uuid) \gset
DO $$ DECLARE n bigint; BEGIN
  SELECT count(*) INTO n FROM trajets WHERE date_trajet = '2027-07-02';
  IF n <> 0 THEN RAISE EXCEPTION 'ÉCHEC T14b : le trajet d''une charge supprimée reste'; END IF;
  RAISE NOTICE 'OK T14b : véhicule remplacé, trajet non validé supprimé avec sa charge';
END $$;

-- T17 « Corriger » un trajet validé, par l'expert-comptable déclaré : verrou de sa déclaration, contexte du client posé
--     dans la transaction ; extourne du trajet de 100 km et trajet nouveau de 120 km pour le compte du trajet, sur le
--     véhicule d'origine, remplacé depuis ; cumul d'avant 4 800 (extournés exclus) : 3 129,12 € − 3 052,80 € = 76,32 €
SELECT set_config('piliqi.societe_id', '1', false), set_config('piliqi.etablissement_id', '', false),
       set_config('piliqi.etablissements_lisibles', '1,2', false), set_config('piliqi.etablissements_ecriture', '', false) \gset
BEGIN;
SELECT etablissements AS lien_etabs FROM public.verrouiller_lien_du_cabinet(current_setting('essai.l2')::uuid, 5, 'charges',
  (SELECT uuid FROM etablissements WHERE id = 2), 'valider') \gset
SELECT set_config('piliqi.etablissements_ecriture', :'lien_etabs', true) \gset
INSERT INTO charges (societe_id, etablissement_id, nature, charge_d_origine_id, motif_correction, etat, origine, type, date_piece, mois_tva, mois_tva_fixe,
  total_ht, total_tva, total_ttc, total_tva_deductible, deposee_par_id, deposee_lien_id, deposee_par_nom, created_at, updated_at)
  VALUES (1, 2, 'extourne', :ct2, 'Kilomètres mal saisis', 'a_valider', 'trajet', 'indemnites_kilometriques', '2027-06-20', '2027-06-01', true,
  3570, 0, 3570, 0, 5, 2, 'Expert déclaré de A', now(), now())
  RETURNING id AS x2 \gset
INSERT INTO lignes_de_charge (societe_id, charge_id, rang, nature, taux, sans_tva, ht, tva, ttc, pourcentage_nature, tva_deductible, created_at, updated_at)
  VALUES (1, :x2, 1, 'toute_la_tva', NULL, true, 3570, 0, 3570, 0, 0, now(), now());
UPDATE charges SET etat = 'validee', validee_par = 'expert_comptable', validee_par_id = 5, validee_lien_id = 2, validee_par_nom = 'Expert déclaré de A',
  validee_le = now(), updated_at = now() WHERE id = :x2;
UPDATE trajets SET extourne_le = now(), updated_at = now() WHERE id = :t2;
INSERT INTO charges (societe_id, etablissement_id, nature, charge_d_origine_id, motif_correction, etat, origine, type, date_piece, mois_tva,
  total_ht, total_tva, total_ttc, total_tva_deductible, deposee_par_id, deposee_lien_id, deposee_par_nom, created_at, updated_at)
  VALUES (1, 2, 'charge', :ct2, 'Kilomètres mal saisis', 'a_valider', 'trajet', 'indemnites_kilometriques', '2027-06-20', '2027-06-01',
  0, 0, 0, 0, 5, 2, 'Expert déclaré de A', now(), now())
  RETURNING id AS cn2 \gset
INSERT INTO lignes_de_charge (societe_id, charge_id, rang, nature, taux, sans_tva, ht, tva, ttc, pourcentage_nature, tva_deductible, created_at, updated_at)
  VALUES (1, :cn2, 1, 'toute_la_tva', NULL, true, 0, 0, 0, 0, 0, now(), now());
INSERT INTO trajets (societe_id, user_id, vehicule_id, charge_id, date_trajet, depart, arrivee, motif, aller_retour, kilometres, immatriculation_cle, created_at, updated_at)
  VALUES (1, 2, current_setting('essai.v1')::bigint, :cn2, '2027-06-20', 'Lyon', 'Bourg-en-Bresse', 'Fournisseur', true, 120, 'ignorée', now(), now())
  RETURNING id AS t4 \gset
SELECT kilometres AS hors FROM kilometres_hors_piliqi WHERE societe_id = 1 AND user_id = 2 AND immatriculation_cle = 'AB123CD' AND annee = 2027 FOR NO KEY UPDATE \gset
SELECT :hors + coalesce(sum(kilometres), 0) AS avant FROM trajets
 WHERE societe_id = 1 AND user_id = 2 AND immatriculation_cle = 'AB123CD' AND annee = 2027 AND valide_le IS NOT NULL AND extourne_le IS NULL \gset
UPDATE trajets SET valide_le = now(), bareme_annee = 2025, bareme = current_setting('essai.bareme')::jsonb, electrique = false,
  kilometres_avant = :avant, montant_avant = 305280, montant_apres = 312912, montant = 7632, updated_at = now() WHERE id = :t4;
INSERT INTO pieces_de_charge (societe_id, charge_id, ordre, envoi, etat_du_trajet, nom, type_mime, taille, compte_dans_la_place, empreinte, chemin_original,
  analysee_le, recu_le, ajoutee_par_id, ajoutee_lien_id, ajoutee_par_nom, created_at, updated_at)
  VALUES (1, :cn2, 1, uuidv7(), true, 'etat-du-trajet.pdf', 'application/pdf', 900, false, repeat('6', 64), 'societe-1/trajet-4.pdf',
  now(), now(), 5, 2, 'Expert déclaré de A', now(), now());
UPDATE lignes_de_charge SET ht = 7632, ttc = 7632, updated_at = now() WHERE charge_id = :cn2;
UPDATE charges SET total_ht = 7632, total_ttc = 7632, etat = 'validee', validee_par = 'expert_comptable', validee_par_id = 5, validee_lien_id = 2,
  validee_par_nom = 'Expert déclaré de A', validee_le = now(), mois_tva_fixe = true, updated_at = now() WHERE id = :cn2;
COMMIT;
DO $$ DECLARE n bigint; BEGIN
  SELECT kilometres_avant INTO n FROM trajets WHERE montant = 7632 AND user_id = 2;
  IF n IS DISTINCT FROM 4800 THEN RAISE EXCEPTION 'ÉCHEC T17 : cumul d''avant % (4 800 attendus)', n; END IF;
  IF current_setting('piliqi.etablissements_ecriture') <> '' THEN RAISE EXCEPTION 'ÉCHEC T17 : le contexte du client reste après la transaction'; END IF;
  RAISE NOTICE 'OK T17 : trajet corrigé par l''expert-comptable déclaré, trajet nouveau du même compte sur le véhicule d''origine, 76,32 €';
END $$;
-- T17b la charge nouvelle d'un trajet corrigé ne porte pas le trajet d'un autre compte
SELECT set_config('piliqi.societe_id', '1', false), set_config('piliqi.etablissement_id', '2', false),
       set_config('piliqi.etablissements_lisibles', '2', false), set_config('piliqi.etablissements_ecriture', '2', false) \gset
DO $$ DECLARE refus text; n bigint; BEGIN
  BEGIN
    INSERT INTO charges (societe_id, etablissement_id, nature, charge_d_origine_id, motif_correction, etat, origine, type, date_piece, mois_tva,
      total_ht, total_tva, total_ttc, total_tva_deductible, deposee_par_id, deposee_par_nom, created_at, updated_at)
      VALUES (1, 2, 'charge', current_setting('essai.ct1')::bigint, 'Autre compte', 'a_valider', 'trajet', 'indemnites_kilometriques', '2027-06-10', '2027-06-01',
      0, 0, 0, 0, 1, 'Propriétaire A', now(), now()) RETURNING id INTO n;
    INSERT INTO trajets (societe_id, user_id, vehicule_id, charge_id, date_trajet, depart, arrivee, motif, kilometres, immatriculation_cle, created_at, updated_at)
      VALUES (1, 1, (SELECT id FROM vehicules_personnels WHERE user_id = 1), n, '2027-06-10', 'Lyon', 'Vienne', 'Client', 40, 'X', now(), now());
  EXCEPTION WHEN OTHERS THEN refus := SQLERRM; END;
  IF refus IS NULL OR refus NOT LIKE '%charge nouvelle du trajet qu''il corrige%' THEN RAISE EXCEPTION 'ÉCHEC T17b : trajet d''un autre compte sur une charge de correction (%)', refus; END IF;
  RAISE NOTICE 'OK T17b : %', refus;
END $$;

-- T15 photo d'une facture papier sans son PDF ; photo sans sa copie nettoyée (refus par leur contrainte)
DO $$ DECLARE refus text; n bigint; BEGIN
  BEGIN
    INSERT INTO charges (societe_id, etablissement_id, etat, origine, type, fournisseur, date_piece, mois_tva, deposee_par_id, deposee_par_nom, created_at, updated_at)
      VALUES (1, 2, 'piece_sans_chiffres', 'client', 'fournitures', 'Quincaillerie', '2027-06-15', '2027-06-01', 2, 'Responsable A', now(), now()) RETURNING id INTO n;
    INSERT INTO pieces_de_charge (societe_id, charge_id, ordre, envoi, facture_papier, nom, type_mime, taille, compte_dans_la_place, empreinte, chemin_original,
      chemin_affichage, empreinte_affichage, analysee_le, recu_le, ajoutee_par_id, ajoutee_par_nom, created_at, updated_at)
      VALUES (1, n, 1, uuidv7(), true, 'papier.jpg', 'image/jpeg', 100, true, repeat('9', 64), 'societe-1/p.jpg',
      'societe-1/p-net.jpg', repeat('8', 64), now(), now(), 2, 'Responsable A', now(), now());
  EXCEPTION WHEN OTHERS THEN refus := SQLERRM; END;
  IF refus IS NULL OR refus NOT LIKE '%pieces_de_charge_pdf_d_une_photo_papier%' THEN RAISE EXCEPTION 'ÉCHEC T15 : photo d''une facture papier sans son PDF (%)', refus; END IF;
  RAISE NOTICE 'OK T15 : %', refus;
  refus := NULL;
  BEGIN
    INSERT INTO charges (societe_id, etablissement_id, etat, origine, type, fournisseur, date_piece, mois_tva, deposee_par_id, deposee_par_nom, created_at, updated_at)
      VALUES (1, 2, 'piece_sans_chiffres', 'client', 'fournitures', 'Quincaillerie', '2027-06-15', '2027-06-01', 2, 'Responsable A', now(), now()) RETURNING id INTO n;
    INSERT INTO pieces_de_charge (societe_id, charge_id, ordre, envoi, nom, type_mime, taille, compte_dans_la_place, empreinte, chemin_original,
      analysee_le, recu_le, ajoutee_par_id, ajoutee_par_nom, created_at, updated_at)
      VALUES (1, n, 1, uuidv7(), 'photo.png', 'image/png', 100, true, repeat('9', 64), 'societe-1/p.png', now(), now(), 2, 'Responsable A', now(), now());
  EXCEPTION WHEN OTHERS THEN refus := SQLERRM; END;
  IF refus IS NULL OR refus NOT LIKE '%pieces_de_charge_copie_d_une_photo%' THEN RAISE EXCEPTION 'ÉCHEC T15b : photo sans copie nettoyée (%)', refus; END IF;
  RAISE NOTICE 'OK T15b : %', refus;
END $$;

-- T16 isolation : la société B ne voit ni véhicule, ni kilomètres, ni trajet de A, et n'en écrit pas
SELECT set_config('piliqi.societe_id', '2', false), set_config('piliqi.etablissement_id', '3', false),
       set_config('piliqi.etablissements_lisibles', '3', false), set_config('piliqi.etablissements_ecriture', '3', false) \gset
DO $$ DECLARE n bigint; refus text; BEGIN
  SELECT (SELECT count(*) FROM vehicules_personnels) + (SELECT count(*) FROM kilometres_hors_piliqi) + (SELECT count(*) FROM trajets) INTO n;
  IF n <> 0 THEN RAISE EXCEPTION 'ÉCHEC T16 : B lit % lignes des indemnités de A', n; END IF;
  BEGIN
    INSERT INTO vehicules_personnels (societe_id, user_id, type, puissance_fiscale, electrique, immatriculation, created_at, updated_at)
      VALUES (1, 2, 'automobile', 5, false, 'BB-222-BB', now(), now());
  EXCEPTION WHEN OTHERS THEN refus := SQLERRM; END;
  IF refus IS NULL THEN RAISE EXCEPTION 'ÉCHEC T16b : véhicule écrit dans A depuis B'; END IF;
  refus := NULL;
  BEGIN
    INSERT INTO vehicules_personnels (societe_id, user_id, type, puissance_fiscale, electrique, immatriculation, created_at, updated_at)
      VALUES (2, 2, 'automobile', 5, false, 'BB-222-BB', now(), now());
  EXCEPTION WHEN OTHERS THEN refus := SQLERRM; END;
  IF refus IS NULL THEN RAISE EXCEPTION 'ÉCHEC T16c : véhicule de B pour un compte de A'; END IF;
  RAISE NOTICE 'OK T16 : indemnités de A invisibles et inaccessibles depuis B : %', refus;
END $$;
