-- Complément du vérificateur 3 : gardes du cabinet, contrainte des documents de fournisseur, catalogue
\pset pager off
\echo 'V1 déclencheurs nouveaux (nom, table, moment, événements)'
SELECT t.tgname, c.relname, pg_get_triggerdef(t.oid) FROM pg_trigger t JOIN pg_class c ON c.oid = t.tgrelid
 WHERE t.tgname IN ('charges_d_une_societe_a_etablissements','types_de_charge_d_une_societe_a_etablissements') ORDER BY 1;
\echo 'V2 contrainte des documents de fournisseur'
SELECT conname, pg_get_constraintdef(oid) FROM pg_constraint WHERE conname = 'fichiers_en_controle_societe_fournisseur_sans_comptable';
\echo 'V3 droits des fonctions de garde (PUBLIC ne doit pas les exécuter)'
SELECT p.proname, p.proacl, p.prosecdef, p.proconfig FROM pg_proc p WHERE p.proname IN ('garde_charges_d_une_societe_a_etablissements','garde_types_de_charge_d_une_societe_a_etablissements') ORDER BY 1;
\echo 'V4 aucun rôle n échappe : charge ordinaire et type dans la société du cabinet, par piliqi_migrations'
SET ROLE piliqi_migrations;
DO $$ DECLARE refus text; BEGIN
  BEGIN
    INSERT INTO charges (societe_id, etablissement_id, etat, origine, type, fournisseur, date_piece, mois_tva, deposee_par_id, deposee_par_nom, created_at, updated_at)
      SELECT 3, e.id, 'piece_sans_chiffres', 'client', 'loyer', 'Bailleur', '2027-06-05', '2027-06-01', 8, 'Propriétaire C', now(), now() FROM etablissements e WHERE e.societe_id = 3 LIMIT 1;
  EXCEPTION WHEN OTHERS THEN refus := SQLERRM; END;
  RAISE NOTICE 'V4a migrations, charge ordinaire chez le cabinet : %', coalesce(refus, 'ACCEPTÉE');
  refus := NULL;
  BEGIN
    INSERT INTO types_de_charge_de_la_societe (societe_id, nom, type_piliqi, cree_par_id, cree_par_nom, created_at, updated_at)
      VALUES (3, 'Type glissé', 'fournitures', 8, 'Propriétaire C', now(), now());
  EXCEPTION WHEN OTHERS THEN refus := SQLERRM; END;
  RAISE NOTICE 'V4b migrations, type chez le cabinet : %', coalesce(refus, 'ACCEPTÉ');
END $$;
RESET ROLE;
\echo 'V5 société d une entreprise : charge ordinaire et type permis par la garde (superutilisateur, transaction annulée)'
BEGIN;
SELECT s.id, s.type_activite FROM societes s ORDER BY s.id;
SAVEPOINT a;
INSERT INTO types_de_charge_de_la_societe (societe_id, nom, type_piliqi, cree_par_id, cree_par_nom, created_at, updated_at)
  VALUES (1, 'Type V5', 'fournitures', 1, 'Propriétaire A', now(), now()) RETURNING 'V5 type de l entreprise permis' AS resultat;
ROLLBACK TO SAVEPOINT a;
ROLLBACK;
\echo 'V6 garde des charges : correction d une note du cabinet portant un type de la société ou une origine plateforme (refus attendu)'
BEGIN;
SET LOCAL session_replication_role = DEFAULT;
DO $$ DECLARE refus text; o bigint; BEGIN
  SELECT id INTO o FROM charges WHERE societe_id = 3 AND nature = 'charge' AND etat = 'validee' AND charge_d_origine_id IS NULL LIMIT 1;
  BEGIN
    INSERT INTO charges (societe_id, etablissement_id, nature, charge_d_origine_id, motif_correction, etat, origine, type, date_piece, mois_tva,
      deposee_par_id, deposee_par_nom, created_at, updated_at)
      SELECT 3, c.etablissement_id, 'charge', o, 'essai', 'a_valider', 'plateforme', 'fournitures', '2027-06-03', '2027-06-01', 8, 'Propriétaire C', now(), now()
      FROM charges c WHERE c.id = o;
  EXCEPTION WHEN OTHERS THEN refus := SQLERRM; END;
  RAISE NOTICE 'V6 correction d origine plateforme chez le cabinet : %', coalesce(refus, 'ACCEPTÉE');
END $$;
ROLLBACK;
\echo 'V7 tables à RLS forcée'
SELECT count(*) AS tables_rls_force FROM pg_class WHERE relname IN ('charges','lignes_de_charge','pieces_de_charge','fichiers_en_controle_societe','types_de_charge_de_la_societe','vehicules_personnels','kilometres_hors_piliqi','trajets') AND relrowsecurity AND relforcerowsecurity;
\echo 'V8 colonnes des tables de la partie'
SELECT c.relname, string_agg(a.attname, ',' ORDER BY a.attnum) FROM pg_attribute a JOIN pg_class c ON c.oid = a.attrelid
 WHERE c.relname IN ('charges','lignes_de_charge','pieces_de_charge','fichiers_en_controle_societe','types_de_charge_de_la_societe','vehicules_personnels','kilometres_hors_piliqi','trajets')
   AND a.attnum > 0 AND NOT a.attisdropped GROUP BY c.relname ORDER BY 1;
\echo 'V9 index des tables de la partie'
SELECT c.relname AS tbl, i.relname AS idx FROM pg_index x JOIN pg_class i ON i.oid = x.indexrelid JOIN pg_class c ON c.oid = x.indrelid
 WHERE c.relname IN ('charges','lignes_de_charge','pieces_de_charge','fichiers_en_controle_societe','types_de_charge_de_la_societe','vehicules_personnels','kilometres_hors_piliqi','trajets') ORDER BY 1, 2;
\echo 'V10 clés étrangères non RESTRICT des tables de la partie'
SELECT conname, conrelid::regclass, confdeltype FROM pg_constraint WHERE contype = 'f'
 AND conrelid::regclass::text IN ('charges','lignes_de_charge','pieces_de_charge','fichiers_en_controle_societe','types_de_charge_de_la_societe','vehicules_personnels','kilometres_hors_piliqi','trajets')
 AND confdeltype <> 'r';
\echo 'V11 contraintes et déclencheurs des tables de la partie'
SELECT conrelid::regclass AS tbl, conname, contype FROM pg_constraint
 WHERE conrelid::regclass::text IN ('charges','lignes_de_charge','pieces_de_charge','fichiers_en_controle_societe','types_de_charge_de_la_societe','vehicules_personnels','kilometres_hors_piliqi','trajets') ORDER BY 1, 2;
SELECT tgrelid::regclass AS tbl, tgname FROM pg_trigger WHERE NOT tgisinternal
 AND tgrelid::regclass::text IN ('charges','lignes_de_charge','pieces_de_charge','fichiers_en_controle_societe','types_de_charge_de_la_societe','vehicules_personnels','kilometres_hors_piliqi','trajets') ORDER BY 1, 2;
SELECT tablename, policyname, cmd, roles FROM pg_policies WHERE tablename IN ('charges','lignes_de_charge','pieces_de_charge','fichiers_en_controle_societe','types_de_charge_de_la_societe','vehicules_personnels','kilometres_hors_piliqi','trajets') ORDER BY 1, 2;
