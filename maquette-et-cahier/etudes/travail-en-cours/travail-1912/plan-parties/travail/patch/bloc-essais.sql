\echo '--- Dates de l''opération, retenue de garantie payée, ticket à un professionnel, vente sans fiche nominative ---'
SET ROLE piliqi_app;
SELECT set_config('piliqi.societe_id', '1', false), set_config('piliqi.etablissement_id', '1', false),
       set_config('piliqi.etablissements_lisibles', '1', false), set_config('piliqi.etablissements_ecriture', '1', false);
-- La donnée d'essai a émis TK-MTR-2026-000001 sans prendre la suite : la suite TK la rattrape ici.
UPDATE sequences_documents SET prochain_numero = prochain_numero + 1, updated_at = now() WHERE etablissement_id = 1 AND serie = 'TK' AND annee = 2026;
INSERT INTO factures (societe_id, etablissement_id, nature_document, type_client, client_id, cree_par, cree_par_nom, notes, date_operation_fin)
VALUES (1, 1, 'facture', 'particulier', 1, 1, 'Vendeur A', 'date seule', '2026-12-01');
SELECT essai.egal((SELECT count(*) FROM factures WHERE notes = 'date seule'), 1, 'date de la livraison ou de la prestation seule : acceptée');
SELECT essai.refus($$INSERT INTO factures (societe_id, etablissement_id, nature_document, type_client, client_id, cree_par, cree_par_nom, date_operation_debut) VALUES (1, 1, 'facture', 'particulier', 1, 1, 'Vendeur A', '2026-12-01')$$, 'premier jour sans date de la livraison ou de la prestation');
SELECT essai.refus($$INSERT INTO factures (societe_id, etablissement_id, nature_document, type_client, client_id, cree_par, cree_par_nom, date_operation_debut, date_operation_fin) VALUES (1, 1, 'facture', 'particulier', 1, 1, 'Vendeur A', '2026-12-05', '2026-12-01')$$, 'premier jour après la date de la prestation');
-- Situation de 12 000,00 € TTC, retenue de 600,00 €, net 11 400,00 €
INSERT INTO factures (societe_id, etablissement_id, nature_document, type_client, client_id, cree_par, cree_par_nom, client_nom, client_adresse, client_code_postal, client_ville,
  total_ht, total_tva, total_ttc, retenue_garantie, net_a_payer, restant_du, notes)
VALUES (1, 1, 'facture', 'professionnel', 1, 1, 'Vendeur A', 'Maître d''ouvrage', '2 rue des Essais', '69002', 'Lyon', 1090909, 109091, 1200000, 60000, 1140000, 1140000, 'retenue');
WITH n AS (UPDATE sequences_documents SET prochain_numero = prochain_numero + 1, updated_at = now() WHERE etablissement_id = 1 AND serie = 'FAC' AND annee = 2026 RETURNING prochain_numero - 1 AS pris)
UPDATE factures SET numero = 'FAC-MTR-2026-' || lpad((SELECT pris FROM n)::text, 6, '0'), statut = 'emise', date_emission = now(), jour_emission = (now() AT TIME ZONE 'Europe/Paris')::date,
  categorie_operation = 'prestation_de_services', date_echeance = (now() AT TIME ZONE 'Europe/Paris')::date + 30,
  emetteur_denomination = 'Société A', emetteur_siren = '123456789', etablissement_siret = '12345678900011' WHERE notes = 'retenue';
UPDATE factures SET total_paye = 1140000, restant_du = 0, statut = 'payee', updated_at = now() WHERE notes = 'retenue';
UPDATE factures SET retenue_payee = 60000, updated_at = now() WHERE notes = 'retenue';
SELECT essai.egal((SELECT restant_du FROM factures WHERE notes = 'retenue'), 0, 'retenue de garantie payée : restant dû 0, aucun trop-perçu');
SELECT essai.refus($$UPDATE factures SET retenue_payee = 60001 WHERE notes = 'retenue'$$, 'retenue payée au-delà de la retenue');
SELECT essai.refus($$UPDATE factures SET retenue_garantie = 0, net_a_payer = 1200000, restant_du = 60000 WHERE notes = 'retenue'$$, 'retenue changée après émission');
-- Ticket à un professionnel, sans échéance (la règle ne la demande qu'à une facture)
INSERT INTO factures (societe_id, etablissement_id, nature_document, type_client, cree_par, cree_par_nom, total_ht, total_tva, total_ttc, net_a_payer, restant_du, notes)
VALUES (1, 1, 'ticket', 'professionnel', 1, 'Vendeur A', 1000, 200, 1200, 1200, 1200, 'ticket pro');
WITH n AS (UPDATE sequences_documents SET prochain_numero = prochain_numero + 1, updated_at = now() WHERE etablissement_id = 1 AND serie = 'TK' AND annee = 2026 RETURNING prochain_numero - 1 AS pris)
UPDATE factures SET numero = 'TK-MTR-2026-' || lpad((SELECT pris FROM n)::text, 6, '0'), statut = 'emise', date_emission = now(), jour_emission = (now() AT TIME ZONE 'Europe/Paris')::date,
  categorie_operation = 'livraison_de_biens', emetteur_denomination = 'Société A', emetteur_siren = '123456789', etablissement_siret = '12345678900011' WHERE notes = 'ticket pro';
SELECT essai.egal((SELECT count(*) FROM factures WHERE notes = 'ticket pro' AND numero IS NOT NULL AND date_echeance IS NULL), 1, 'ticket à un professionnel émis sans échéance');
-- Soins à finalité thérapeutique : facture sans fiche nominative (donnees-personnelles.md:46)
SELECT essai.refus($$INSERT INTO factures (societe_id, etablissement_id, nature_document, type_client, client_id, sans_fiche_nominative, cree_par, cree_par_nom) VALUES (1, 1, 'facture', 'particulier', 1, true, 1, 'Vendeur A')$$, 'vente sans fiche nominative qui porte une fiche client');
INSERT INTO factures (societe_id, etablissement_id, nature_document, type_client, sans_fiche_nominative, cree_par, cree_par_nom, total_ht, total_ttc, net_a_payer, restant_du, notes)
VALUES (1, 1, 'facture', 'particulier', true, 1, 'Vendeur A', 5000, 5000, 5000, 5000, 'soins');
INSERT INTO lignes_facture (societe_id, etablissement_id, facture_id, ordre, nature, service_id, description, quantite, territoire_tva, motif_exoneration, mention_exoneration, montant_ttc, montant_tva, montant_ht, chiffre_affaires_ht)
VALUES (1, 1, (SELECT id FROM factures WHERE notes = 'soins'), 1, 'service', 1, 'Séance', 1, 'metropole', 'soins_therapeutiques', 'Exonération de TVA, article L. 213-98 du CIBS', 5000, 0, 5000, 5000);
INSERT INTO lignes_facture (societe_id, etablissement_id, facture_id, ordre, nature, service_id, description, quantite, taux_tva, territoire_tva, montant_ttc, montant_tva, montant_ht, chiffre_affaires_ht)
VALUES (1, 1, (SELECT id FROM factures WHERE notes = 'soins'), 2, 'service', 1, 'Produit taxé', 1, 2000, 'metropole', 1200, 200, 1000, 1000);
SELECT essai.refus($$UPDATE factures SET numero = 'FAC-MTR-2026-000099', statut = 'emise', date_emission = now(), jour_emission = (now() AT TIME ZONE 'Europe/Paris')::date, categorie_operation = 'prestation_de_services', emetteur_denomination = 'Société A', emetteur_siren = '123456789', etablissement_siret = '12345678900011' WHERE notes = 'soins'$$, 'vente sans fiche nominative avec une ligne qui n''est pas un soin exonéré');
DELETE FROM lignes_facture WHERE facture_id = (SELECT id FROM factures WHERE notes = 'soins') AND ordre = 2;
WITH n AS (UPDATE sequences_documents SET prochain_numero = prochain_numero + 1, updated_at = now() WHERE etablissement_id = 1 AND serie = 'FAC' AND annee = 2026 RETURNING prochain_numero - 1 AS pris)
UPDATE factures SET numero = 'FAC-MTR-2026-' || lpad((SELECT pris FROM n)::text, 6, '0'), statut = 'emise', date_emission = now(), jour_emission = (now() AT TIME ZONE 'Europe/Paris')::date,
  categorie_operation = 'prestation_de_services', emetteur_denomination = 'Société A', emetteur_siren = '123456789', etablissement_siret = '12345678900011' WHERE notes = 'soins';
SELECT essai.egal((SELECT count(*) FROM factures WHERE notes = 'soins' AND numero IS NOT NULL AND client_id IS NULL), 1, 'soins exonérés émis sans fiche nominative');
RESET ROLE;

\echo '--- app:verifier-isolation : chaque requête des fiches rend 0 ligne (rôle du contrôle) ---'
SET ROLE piliqi_controle;
DO $$
DECLARE t text; n bigint;
BEGIN
  FOREACH t IN ARRAY ARRAY['sequences_documents', 'factures', 'lignes_facture', 'preuves_operation', 'annulations_preuve_operation', 'bordereaux_detaxe', 'tickets_bordereau_detaxe',
                           'annulations_bordereau_detaxe', 'visas_detaxe', 'totaux_ventes_jour', 'totaux_ventes_taux_jour', 'totaux_produits_jour', 'totaux_clients_jour', 'totaux_factures_jour'] LOOP
    EXECUTE format('SELECT count(*) FROM %I t JOIN etablissements e ON e.id = t.etablissement_id WHERE e.societe_id <> t.societe_id', t) INTO n;
    IF n <> 0 THEN RAISE EXCEPTION 'verifier-isolation : % lignes de % hors de leur société', n, t; END IF;
    SELECT count(*) INTO n FROM pg_class c WHERE c.relname = t AND NOT (c.relrowsecurity AND c.relforcerowsecurity);
    IF n <> 0 THEN RAISE EXCEPTION 'verifier-isolation : % sans sécurité des lignes forcée', t; END IF;
  END LOOP;
  FOREACH t IN ARRAY ARRAY['preuves_operation', 'annulations_preuve_operation', 'bordereaux_detaxe', 'tickets_bordereau_detaxe', 'annulations_bordereau_detaxe', 'visas_detaxe'] LOOP
    IF has_table_privilege('piliqi_app', t, 'UPDATE') OR has_table_privilege('piliqi_app', t, 'DELETE') THEN
      RAISE EXCEPTION 'verifier-isolation : % n''est plus en ajout seul', t;
    END IF;
  END LOOP;
  IF has_table_privilege('piliqi_app', 'totaux_factures_jour', 'SELECT') OR has_table_privilege('piliqi_app', 'totaux_factures_jour', 'INSERT') THEN
    RAISE EXCEPTION 'verifier-isolation : PILIQI a un droit sur le compte des factures';
  END IF;
END $$;
SELECT essai.egal((SELECT count(*) FROM factures f JOIN users u ON u.id = f.cree_par WHERE u.societe_id <> f.societe_id OR u.role_societe = 'expert_comptable'), 0, 'verifier : auteur des factures');
SELECT essai.egal((SELECT count(*) FROM factures f JOIN clients c ON c.id = f.client_id WHERE c.etablissement_id <> f.etablissement_id)
  + (SELECT count(*) FROM factures f JOIN devis d ON d.id = f.devis_id WHERE d.etablissement_id <> f.etablissement_id)
  + (SELECT count(*) FROM factures f JOIN factures o ON o.id = f.ticket_transforme_id WHERE o.etablissement_id <> f.etablissement_id)
  + (SELECT count(*) FROM factures f JOIN factures o ON o.id = f.facture_rectifiee_id WHERE o.etablissement_id <> f.etablissement_id)
  + (SELECT count(*) FROM factures f JOIN consultations_vies v ON v.id = f.consultation_vies_id WHERE v.etablissement_id <> f.etablissement_id)
  + (SELECT count(*) FROM factures f JOIN clotures_caisse k ON k.id = f.cloture_caisse_id WHERE k.etablissement_id <> f.etablissement_id), 0, 'verifier : références des factures');
SELECT essai.egal((SELECT count(*) FROM factures f WHERE f.numero IS NOT NULL AND split_part(f.numero, '-', 2) <> (SELECT e.code FROM etablissements e WHERE e.id = f.etablissement_id)), 0, 'verifier : code de l''établissement dans le numéro');
SELECT essai.egal((SELECT count(*) FROM sequences_documents s WHERE EXISTS (SELECT 1 FROM factures f WHERE f.etablissement_id = s.etablissement_id AND f.numero IS NOT NULL
  AND split_part(f.numero, '-', 1) = s.serie AND split_part(f.numero, '-', 3)::int = s.annee AND split_part(f.numero, '-', 4)::bigint >= s.prochain_numero)), 0, 'verifier : aucun numéro au-delà de la suite');
SELECT essai.egal((SELECT count(*) FROM lignes_facture l JOIN factures f ON f.id = l.facture_id WHERE f.etablissement_id <> l.etablissement_id OR f.societe_id <> l.societe_id)
  + (SELECT count(*) FROM lignes_facture l JOIN produits p ON p.id = l.produit_id WHERE p.etablissement_id <> l.etablissement_id)
  + (SELECT count(*) FROM lignes_facture l JOIN services s ON s.id = l.service_id WHERE s.etablissement_id <> l.etablissement_id), 0, 'verifier : lignes');
SELECT essai.egal((SELECT count(*) FROM preuves_operation p JOIN factures f ON f.id = p.facture_id WHERE f.etablissement_id <> p.etablissement_id)
  + (SELECT count(*) FROM preuves_operation p JOIN users u ON u.id = p.note_par WHERE u.societe_id <> p.societe_id OR u.role_societe = 'expert_comptable')
  + (SELECT count(*) FROM annulations_preuve_operation a JOIN preuves_operation p ON p.id = a.preuve_operation_id WHERE p.etablissement_id <> a.etablissement_id)
  + (SELECT count(*) FROM annulations_preuve_operation a JOIN users u ON u.id = a.annulee_par WHERE u.societe_id <> a.societe_id OR u.role_societe = 'expert_comptable'), 0, 'verifier : preuves et annulations');
SELECT essai.egal((SELECT count(*) FROM bordereaux_detaxe b JOIN users u ON u.id = b.note_par WHERE u.societe_id <> b.societe_id OR u.role_societe = 'expert_comptable')
  + (SELECT count(*) FROM tickets_bordereau_detaxe t JOIN bordereaux_detaxe b ON b.id = t.bordereau_detaxe_id WHERE b.etablissement_id <> t.etablissement_id)
  + (SELECT count(*) FROM tickets_bordereau_detaxe t JOIN factures f ON f.id = t.facture_id WHERE f.etablissement_id <> t.etablissement_id OR f.nature_document <> 'ticket')
  + (SELECT count(*) FROM annulations_bordereau_detaxe a JOIN bordereaux_detaxe b ON b.id = a.bordereau_detaxe_id WHERE b.etablissement_id <> a.etablissement_id)
  + (SELECT count(*) FROM annulations_bordereau_detaxe a JOIN users u ON u.id = a.annulee_par WHERE u.societe_id <> a.societe_id OR u.role_societe = 'expert_comptable')
  + (SELECT count(*) FROM visas_detaxe v JOIN bordereaux_detaxe b ON b.id = v.bordereau_detaxe_id WHERE b.etablissement_id <> v.etablissement_id)
  + (SELECT count(*) FROM visas_detaxe v JOIN users u ON u.id = v.note_par WHERE u.societe_id <> v.societe_id OR u.role_societe = 'expert_comptable'), 0, 'verifier : détaxe');
SELECT essai.egal((SELECT count(*) FROM totaux_ventes_jour t JOIN users u ON u.id = t.vendeur_id WHERE u.societe_id <> t.societe_id)
  + (SELECT count(*) FROM totaux_produits_jour t JOIN produits p ON p.id = t.produit_id WHERE p.etablissement_id <> t.etablissement_id)
  + (SELECT count(*) FROM totaux_clients_jour t JOIN clients c ON c.id = t.client_id WHERE c.etablissement_id <> t.etablissement_id), 0, 'verifier : tables de totaux');
RESET ROLE;

