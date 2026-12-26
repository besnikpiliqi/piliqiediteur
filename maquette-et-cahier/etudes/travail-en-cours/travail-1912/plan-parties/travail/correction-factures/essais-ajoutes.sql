\echo '--- Outil d''essai : refus pour la raison attendue (nom de la contrainte ou texte du message) ---'
CREATE FUNCTION essai.refus_motif(p_sql text, p_motif text, p_nom text) RETURNS void LANGUAGE plpgsql SECURITY INVOKER AS $$
DECLARE v_contrainte text; v_message text;
BEGIN
  BEGIN
    EXECUTE p_sql;
  EXCEPTION WHEN OTHERS THEN
    GET STACKED DIAGNOSTICS v_contrainte = CONSTRAINT_NAME, v_message = MESSAGE_TEXT;
    IF coalesce(v_contrainte, '') <> p_motif AND position(p_motif IN v_message) = 0 THEN
      RAISE EXCEPTION 'ÉCHEC DE L''ESSAI [%] : refus pour une autre raison : %', p_nom, v_message;
    END IF;
    RAISE NOTICE 'REFUS ATTENDU [%] : %', p_nom, v_message;
    RETURN;
  END;
  RAISE EXCEPTION 'ÉCHEC DE L''ESSAI [%] : l''instruction est passée', p_nom;
END $$;
GRANT EXECUTE ON FUNCTION essai.refus_motif(text, text, text) TO PUBLIC;

-- Données d'essai du cabinet (superutilisateur) : cabinet C (société cab, établissement de facturation etab_cab),
-- autre cabinet C2, lien de la société 1 vers C qui n'ouvre que A, dossier de C pour la société 1.
INSERT INTO societes DEFAULT VALUES RETURNING id AS cab \gset
INSERT INTO societes DEFAULT VALUES RETURNING id AS cab2 \gset
INSERT INTO etablissements (societe_id, code, territoire, proprietaire_vend) VALUES (:cab, 'CAB', 'metropole', true) RETURNING id AS etab_cab \gset
INSERT INTO etablissements (societe_id, code, territoire, proprietaire_vend) VALUES (:cab2, 'CABB', 'metropole', true) RETURNING id AS etab_cab2 \gset
INSERT INTO users (societe_id, role_societe, name) VALUES (:cab, 'proprietaire', 'Propriétaire du cabinet') RETURNING id AS u_prop \gset
INSERT INTO users (societe_id, role_societe, name) VALUES (:cab, 'membre', 'Chef de mission') RETURNING id AS u_chef \gset
INSERT INTO users (societe_id, role_societe, name) VALUES (:cab, 'membre', 'Assistant') RETURNING id AS u_assistant \gset
INSERT INTO users (societe_id, role_societe, name) VALUES (:cab, 'membre', 'Hors de l''équipe') RETURNING id AS u_hors \gset
INSERT INTO users (societe_id, role_societe, name) VALUES (:cab2, 'proprietaire', 'Autre cabinet') RETURNING id AS u_autre \gset
INSERT INTO clients (etablissement_id) VALUES (:etab_cab) RETURNING id AS client_dossier \gset
INSERT INTO clients (etablissement_id) VALUES (:etab_cab) RETURNING id AS client_autre \gset
INSERT INTO devis (etablissement_id) VALUES (:etab_cab) RETURNING id AS devis_cab \gset
INSERT INTO services (etablissement_id) VALUES (2) RETURNING id AS service_a2 \gset
INSERT INTO lettres_mission (societe_id) VALUES (:cab) RETURNING id AS lettre \gset
INSERT INTO lettres_mission (societe_id) VALUES (1) RETURNING id AS lettre_de_1 \gset
INSERT INTO liens_cabinet (societe_id, cabinet_id, etat, tous_les_etablissements) VALUES (1, :cab, 'actif', false) RETURNING id AS lien \gset
INSERT INTO etablissements_cabinet (societe_id, lien_id, etablissement_id) VALUES (1, :lien, 1);
INSERT INTO autorisations_cabinet (societe_id, lien_id, autorisation) VALUES (1, :lien, 'factures');
INSERT INTO dossiers_cabinet (societe_id, lien_id, etablissement_facturation_id, client_id) VALUES (:cab, :lien, :etab_cab, :client_dossier) RETURNING uuid AS dossier, id AS dossier_id \gset
INSERT INTO equipes_dossier (societe_id, dossier_id, user_id, role) VALUES (:cab, :dossier_id, :u_chef, 'chef_de_mission'), (:cab, :dossier_id, :u_assistant, 'assistant');
INSERT INTO sequences_documents (societe_id, etablissement_id, serie, annee, prochain_numero) VALUES (1, 2, 'FAC', 2026, 2), (:cab, :etab_cab, 'FAC', 2026, 3);
-- Une facture émise dans A2, établissement que le lien n'ouvre pas, avec sa ligne
INSERT INTO factures (societe_id, etablissement_id, nature_document, type_client, client_id, cree_par, cree_par_nom, client_nom, client_adresse, client_code_postal, client_ville,
  total_ht, total_tva, total_ttc, net_a_payer, restant_du, notes)
VALUES (1, 2, 'facture', 'particulier', 2, 2, 'Propriétaire A', 'Client de A2', '3 rue des Essais', '69003', 'Lyon', 1000, 200, 1200, 1200, 1200, 'facture de A2') RETURNING id AS facture_a2, uuid AS facture_a2_uuid \gset
INSERT INTO lignes_facture (societe_id, etablissement_id, facture_id, ordre, nature, service_id, description, quantite, taux_tva, territoire_tva, montant_ttc, montant_tva, montant_ht, chiffre_affaires_ht)
VALUES (1, 2, :facture_a2, 1, 'service', :service_a2, 'Prestation de A2', 1, 2000, 'metropole', 1200, 200, 1000, 1000);
UPDATE factures SET numero = 'FAC-LYON1-2026-000001', statut = 'emise', date_emission = now(), jour_emission = (now() AT TIME ZONE 'Europe/Paris')::date,
  categorie_operation = 'prestation_de_services', emetteur_denomination = 'Société A', emetteur_siren = '123456789', etablissement_siret = '12345678900029' WHERE id = :facture_a2;
-- Deux factures d'honoraires émises par le cabinet : l'une au client du dossier, l'autre à un autre client
INSERT INTO factures (societe_id, etablissement_id, nature_document, type_client, client_id, cree_par, cree_par_nom, client_nom, client_adresse, client_code_postal, client_ville,
  total_ht, total_tva, total_ttc, net_a_payer, restant_du, numero, statut, date_emission, jour_emission, date_echeance, categorie_operation, emetteur_denomination, emetteur_siren, etablissement_siret, notes)
VALUES (:cab, :etab_cab, 'facture', 'professionnel', :client_dossier, :u_prop, 'Propriétaire du cabinet', 'Société A', '1 rue des Essais', '69001', 'Lyon', 100000, 20000, 120000, 120000, 120000,
  'FAC-CAB-2026-000001', 'emise', now(), (now() AT TIME ZONE 'Europe/Paris')::date, (now() AT TIME ZONE 'Europe/Paris')::date + 30, 'prestation_de_services', 'Cabinet C', '987654321', '98765432100011', 'honoraires du dossier'),
       (:cab, :etab_cab, 'facture', 'professionnel', :client_autre, :u_prop, 'Propriétaire du cabinet', 'Autre client', '9 rue des Essais', '69009', 'Lyon', 50000, 10000, 60000, 60000, 60000,
  'FAC-CAB-2026-000002', 'emise', now(), (now() AT TIME ZONE 'Europe/Paris')::date, (now() AT TIME ZONE 'Europe/Paris')::date + 30, 'prestation_de_services', 'Cabinet C', '987654321', '98765432100011', 'honoraires d''un autre client');
INSERT INTO factures (societe_id, etablissement_id, nature_document, type_client, client_id, cree_par, cree_par_nom, client_nom, notes)
VALUES (2, 3, 'ticket', 'particulier', NULL, 4, 'Vendeur B', NULL, 'brouillon de B') RETURNING id AS brouillon_b \gset

\echo '--- Facture remplacée (abonnements-formules.md:39) : une seule fois, dans l''établissement, jamais elle-même ---'
SET ROLE piliqi_app;
SELECT set_config('piliqi.societe_id', '1', false), set_config('piliqi.etablissement_id', '1', false),
       set_config('piliqi.etablissements_lisibles', '1', false), set_config('piliqi.etablissements_ecriture', '1', false), set_config('piliqi.user_id', '1', false);
INSERT INTO factures (societe_id, etablissement_id, nature_document, type_client, client_id, cree_par, cree_par_nom, facture_remplacee_id, notes)
VALUES (1, 1, 'facture', 'particulier', 1, 1, 'Vendeur A', 1, 'remplace 1');
SELECT essai.egal((SELECT count(*) FROM factures WHERE notes = 'remplace 1' AND facture_remplacee_id = 1), 1, 'document qui remplace une facture de l''établissement : accepté');
SELECT essai.refus_motif($$INSERT INTO factures (societe_id, etablissement_id, nature_document, type_client, client_id, cree_par, cree_par_nom, facture_remplacee_id) VALUES (1, 1, 'facture', 'particulier', 1, 1, 'Vendeur A', 1)$$,
  'factures_remplacee_unique', 'deuxième document qui remplace la même facture');
SELECT essai.refus_motif(format($$INSERT INTO factures (societe_id, etablissement_id, nature_document, type_client, client_id, cree_par, cree_par_nom, facture_remplacee_id) VALUES (1, 1, 'facture', 'particulier', 1, 1, 'Vendeur A', %s)$$, :brouillon_b),
  'factures_remplacee_fk', 'facture remplacée d''une autre société (B, clé composée)');
SELECT essai.refus_motif(format($$INSERT INTO factures (societe_id, etablissement_id, nature_document, type_client, client_id, cree_par, cree_par_nom, facture_remplacee_id) VALUES (1, 1, 'facture', 'particulier', 1, 1, 'Vendeur A', %s)$$, :facture_a2),
  'factures_remplacee_fk', 'facture remplacée d''un autre établissement de la société (A2, clé composée)');
SELECT essai.refus_motif($$UPDATE factures SET facture_remplacee_id = id WHERE notes = 'remplace 1'$$, 'factures_remplacee_autre', 'document qui se remplace lui-même');
INSERT INTO factures (societe_id, etablissement_id, nature_document, type_client, client_id, cree_par, cree_par_nom, notes) VALUES (1, 1, 'facture', 'particulier', 1, 1, 'Vendeur A', 'brouillon avec ligne') RETURNING uuid AS brouillon_a_uuid \gset
INSERT INTO lignes_facture (societe_id, etablissement_id, facture_id, ordre, nature, service_id, description, quantite, taux_tva, territoire_tva, montant_ttc, montant_tva, montant_ht, chiffre_affaires_ht)
VALUES (1, 1, (SELECT id FROM factures WHERE notes = 'brouillon avec ligne'), 1, 'service', 1, 'Ligne d''un brouillon', 1, 2000, 'metropole', 1200, 200, 1000, 1000);

\echo '--- Acompte d''une lettre de mission (cabinets.md:101) : lettre du cabinet seulement, un seul document d''origine ---'
SELECT set_config('piliqi.societe_id', :'cab', false), set_config('piliqi.etablissement_id', :'etab_cab', false),
       set_config('piliqi.etablissements_lisibles', :'etab_cab', false), set_config('piliqi.etablissements_ecriture', :'etab_cab', false), set_config('piliqi.user_id', :'u_prop', false);
SELECT essai.egal((SELECT count(*) FROM factures WHERE etablissement_id = 1), 0, 'le cabinet ne lit aucune facture de son client par une requête ordinaire');
INSERT INTO factures (societe_id, etablissement_id, nature_document, type_client, client_id, lettre_mission_id, cree_par, cree_par_nom, client_nom, notes)
VALUES (:cab, :etab_cab, 'facture_acompte', 'professionnel', :client_dossier, :lettre, :u_prop, 'Propriétaire du cabinet', 'Société A', 'acompte de la lettre');
SELECT essai.egal((SELECT count(*) FROM factures WHERE notes = 'acompte de la lettre' AND lettre_mission_id IS NOT NULL AND devis_id IS NULL), 1, 'acompte d''une lettre de mission du cabinet : accepté');
SELECT essai.refus_motif(format($$INSERT INTO factures (societe_id, etablissement_id, nature_document, type_client, client_id, lettre_mission_id, cree_par, cree_par_nom) VALUES (%s, %s, 'facture_acompte', 'professionnel', %s, %s, %s, 'P')$$, :cab, :etab_cab, :client_dossier, :lettre_de_1, :u_prop),
  'factures_lettre_mission_fk', 'acompte d''une lettre de mission d''une autre société (clé composée)');
SELECT essai.refus_motif(format($$INSERT INTO factures (societe_id, etablissement_id, nature_document, type_client, client_id, devis_id, devis_numero, lettre_mission_id, cree_par, cree_par_nom) VALUES (%s, %s, 'facture_acompte', 'professionnel', %s, %s, 'DEV-1', %s, %s, 'P')$$, :cab, :etab_cab, :client_dossier, :devis_cab, :lettre, :u_prop),
  'factures_acompte_d_un_devis_ou_d_une_lettre', 'acompte d''un devis et d''une lettre à la fois');
SELECT essai.refus_motif(format($$INSERT INTO factures (societe_id, etablissement_id, nature_document, type_client, client_id, cree_par, cree_par_nom) VALUES (%s, %s, 'facture_acompte', 'professionnel', %s, %s, 'P')$$, :cab, :etab_cab, :client_dossier, :u_prop),
  'factures_acompte_d_un_devis_ou_d_une_lettre', 'acompte sans devis ni lettre de mission');
SELECT essai.refus_motif(format($$INSERT INTO factures (societe_id, etablissement_id, nature_document, type_client, client_id, lettre_mission_id, cree_par, cree_par_nom) VALUES (%s, %s, 'facture', 'professionnel', %s, %s, %s, 'P')$$, :cab, :etab_cab, :client_dossier, :lettre, :u_prop),
  'factures_lettre_sur_un_acompte', 'lettre de mission sur une facture qui n''est pas un acompte');
INSERT INTO factures (societe_id, etablissement_id, nature_document, type_client, client_id, devis_id, devis_numero, cree_par, cree_par_nom, notes)
VALUES (:cab, :etab_cab, 'recu_acompte', 'particulier', :client_autre, :devis_cab, 'DEV-1', :u_prop, 'Propriétaire du cabinet', 'reçu d''un devis');
SELECT essai.egal((SELECT count(*) FROM factures WHERE notes = 'reçu d''un devis'), 1, 'reçu d''acompte d''un devis : toujours accepté');
RESET ROLE;

\echo '--- Pièces d''un client lié (isolation-cabinets.md:23, :31) : fonctions de la base, lien, case, établissements, rôles ---'
SELECT count(*) AS emises_a FROM factures WHERE etablissement_id = 1 AND numero IS NOT NULL AND jour_emission BETWEEN (now() AT TIME ZONE 'Europe/Paris')::date - 1 AND (now() AT TIME ZONE 'Europe/Paris')::date + 1 \gset
SELECT count(*) AS emises_a2 FROM factures WHERE etablissement_id = 2 AND numero IS NOT NULL AND jour_emission BETWEEN (now() AT TIME ZONE 'Europe/Paris')::date - 1 AND (now() AT TIME ZONE 'Europe/Paris')::date + 1 \gset
SELECT count(*) AS lignes_1 FROM lignes_facture WHERE etablissement_id = 1 AND facture_id = 1 \gset
SELECT uuid AS facture_1_uuid FROM factures WHERE id = 1 \gset
SELECT (now() AT TIME ZONE 'Europe/Paris')::date - 1 AS du, (now() AT TIME ZONE 'Europe/Paris')::date + 1 AS au \gset
SELECT essai.egal((:emises_a >= 2 AND :emises_a2 = 1 AND :lignes_1 >= 1)::int, 1, 'contrôle des données : des pièces émises dans A, une dans A2, des lignes à la facture 1');
SET ROLE piliqi_app;
SELECT set_config('piliqi.societe_id', :'cab', false), set_config('piliqi.etablissement_id', :'etab_cab', false),
       set_config('piliqi.etablissements_lisibles', :'etab_cab', false), set_config('piliqi.etablissements_ecriture', :'etab_cab', false), set_config('piliqi.user_id', :'u_chef', false);
SELECT essai.egal((SELECT count(*) FROM factures_ventes_et_achats_du_cabinet(:'dossier', :'du', :'au')), :emises_a, 'chef de mission : les pièces émises de A, seul établissement ouvert');
SELECT essai.egal((SELECT count(*) FROM factures_ventes_et_achats_du_cabinet(:'dossier', :'du', :'au') WHERE numero IS NULL), 0, 'aucun brouillon rendu');
SELECT essai.egal((SELECT count(*) FROM factures_tenue_par_mon_cabinet(:'dossier', :'du', :'au')), :emises_a, 'chef de mission : « Tenue par mon cabinet »');
SELECT essai.egal((SELECT count(*) FROM lignes_facture_ventes_et_achats_du_cabinet(:'dossier', :'facture_1_uuid')), :lignes_1, 'lignes d''une pièce émise de A');
SELECT essai.egal((SELECT count(*) FROM lignes_facture_ventes_et_achats_du_cabinet(:'dossier', :'brouillon_a_uuid')), 0, 'lignes d''un brouillon : aucune');
SELECT essai.egal((SELECT count(*) FROM lignes_facture_ventes_et_achats_du_cabinet(:'dossier', :'facture_a2_uuid')), 0, 'lignes d''une pièce de A2, établissement non ouvert : aucune');
SELECT essai.egal((SELECT count(*) FROM factures_ventes_et_achats_du_cabinet(:'dossier', (:'du'::date - 10), (:'du'::date - 5))), 0, 'période sans pièce : aucune');
SELECT set_config('piliqi.user_id', :'u_assistant', false);
SELECT essai.egal((SELECT count(*) FROM factures_ventes_et_achats_du_cabinet(:'dossier', :'du', :'au')), :emises_a, 'assistant : lit les pièces');
SELECT essai.egal((SELECT count(*) FROM factures_tenue_par_mon_cabinet(:'dossier', :'du', :'au')), 0, 'assistant : pas de « Tenue par mon cabinet » (rôle non comptable)');
SELECT set_config('piliqi.user_id', :'u_hors', false);
SELECT essai.egal((SELECT count(*) FROM factures_ventes_et_achats_du_cabinet(:'dossier', :'du', :'au')), 0, 'membre hors de l''équipe du dossier : aucune pièce');
SELECT essai.egal((SELECT count(*) FROM lignes_facture_ventes_et_achats_du_cabinet(:'dossier', :'facture_1_uuid')), 0, 'membre hors de l''équipe : aucune ligne');
SELECT set_config('piliqi.user_id', :'u_prop', false);
SELECT essai.egal((SELECT count(*) FROM factures_ventes_et_achats_du_cabinet(:'dossier', :'du', :'au')), :emises_a, 'propriétaire du cabinet : lit les pièces');
RESET ROLE;
UPDATE liens_cabinet SET tous_les_etablissements = true WHERE id = :lien;
SET ROLE piliqi_app;
SELECT essai.egal((SELECT count(*) FROM factures_ventes_et_achats_du_cabinet(:'dossier', :'du', :'au')), :emises_a + :emises_a2, 'lien qui ouvre tous les établissements : A et A2');
RESET ROLE;
UPDATE liens_cabinet SET tous_les_etablissements = false WHERE id = :lien;
DELETE FROM autorisations_cabinet WHERE lien_id = :lien;
SET ROLE piliqi_app;
SELECT essai.egal((SELECT count(*) FROM factures_ventes_et_achats_du_cabinet(:'dossier', :'du', :'au')), 0, 'case « factures » non accordée : aucune pièce');
RESET ROLE;
INSERT INTO autorisations_cabinet (societe_id, lien_id, autorisation) VALUES (1, :lien, 'factures');
UPDATE liens_cabinet SET etat = 'termine' WHERE id = :lien;
SET ROLE piliqi_app;
SELECT essai.egal((SELECT count(*) FROM factures_ventes_et_achats_du_cabinet(:'dossier', :'du', :'au')), 0, 'lien terminé : aucune pièce');
SELECT essai.egal((SELECT count(*) FROM lignes_facture_ventes_et_achats_du_cabinet(:'dossier', :'facture_1_uuid')), 0, 'lien terminé : aucune ligne');
RESET ROLE;
UPDATE liens_cabinet SET etat = 'actif' WHERE id = :lien;
SET ROLE piliqi_app;
SELECT set_config('piliqi.societe_id', :'cab2', false), set_config('piliqi.etablissement_id', :'etab_cab2', false),
       set_config('piliqi.etablissements_lisibles', :'etab_cab2', false), set_config('piliqi.etablissements_ecriture', :'etab_cab2', false), set_config('piliqi.user_id', :'u_autre', false);
SELECT essai.egal((SELECT count(*) FROM factures_ventes_et_achats_du_cabinet(:'dossier', :'du', :'au')), 0, 'autre cabinet avec le même dossier : aucune pièce');
SELECT essai.egal((SELECT count(*) FROM factures_honoraires_de_la_mission(:'dossier')), 0, 'autre cabinet : aucun honoraire');
SELECT set_config('piliqi.societe_id', '', false), set_config('piliqi.user_id', :'u_prop', false);
SELECT essai.egal((SELECT count(*) FROM factures_ventes_et_achats_du_cabinet(:'dossier', :'du', :'au')), 0, 'sans société dans le contexte : aucune pièce');

\echo '--- Onglet « Mission » (isolation-cabinets.md:40) : honoraires de ce client dans l''établissement de facturation ---'
SELECT set_config('piliqi.societe_id', :'cab', false), set_config('piliqi.etablissement_id', :'etab_cab', false),
       set_config('piliqi.etablissements_lisibles', '', false), set_config('piliqi.etablissements_ecriture', '', false), set_config('piliqi.user_id', :'u_prop', false);
SELECT essai.egal((SELECT count(*) FROM factures WHERE etablissement_id = :etab_cab), 0, 'compte sans l''établissement de facturation parmi ses lisibles : aucune facture par une requête ordinaire');
SELECT essai.egal((SELECT count(*) FROM factures_honoraires_de_la_mission(:'dossier')), 1, 'propriétaire : la facture émise au client du dossier seulement (ni l''autre client, ni le brouillon d''acompte)');
SELECT set_config('piliqi.user_id', :'u_chef', false);
SELECT essai.egal((SELECT count(*) FROM factures_honoraires_de_la_mission(:'dossier')), 1, 'chef de mission : les honoraires du dossier');
SELECT set_config('piliqi.user_id', :'u_assistant', false);
SELECT essai.egal((SELECT count(*) FROM factures_honoraires_de_la_mission(:'dossier')), 0, 'assistant : aucun honoraire');
SELECT set_config('piliqi.user_id', :'u_hors', false);
SELECT essai.egal((SELECT count(*) FROM factures_honoraires_de_la_mission(:'dossier')), 0, 'membre hors de l''équipe : aucun honoraire');
RESET ROLE;
SELECT set_config('piliqi.societe_id', '', false), set_config('piliqi.etablissement_id', '', false), set_config('piliqi.etablissements_lisibles', '', false),
       set_config('piliqi.etablissements_ecriture', '', false), set_config('piliqi.user_id', '', false);

