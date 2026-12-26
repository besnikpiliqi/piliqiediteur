-- Essai des lectures de la partie etablissement/tableau-de-bord (plan, sections 3 et 4, point « Index à demander »).
-- Grappe PostgreSQL 18 jetable dans /dev/shm. Lancé par lancer-essai.sh (psql -v ON_ERROR_STOP=1 < essai.sql).
-- La partie n'a aucune table : les tables lues sont des squelettes, pris des fiches de leur partie propriétaire
-- (sortie/etablissement/factures.donnees*.md pour factures et les totaux des ventes), sinon de cahier/2, sinon de
-- vitesse-et-tables-de-totaux.md:22-35 pour les tables de totaux d'autres parties sans fiche ; seules les colonnes lues,
-- les unicités et les index y sont. Les colonnes et index « proposés » sont marqués ; les tables proposées aussi.
-- Tour 2 : construit par tour2/faire_essai.py (reprises des totaux, fin de l'exercice, documents d'une fiche).
-- Partie 0 : rôles ; partie 1 : tables et index ; partie 2 : données ; partie 3 : sécurité au niveau des lignes ;
-- partie 4 : lectures, sous le rôle de PILIQI, contexte posé, EXPLAIN (ANALYZE, BUFFERS) ; partie 5 : refus des tables proposées.

\set QUIET on
SET client_min_messages = warning;
\set aujourdhui '''2026-12-22'''

-- ===================================================================
-- Partie 0. Rôles (noms de l'essai d'etablissement/factures)
-- ===================================================================
CREATE ROLE piliqi_migrations NOLOGIN NOBYPASSRLS;
CREATE ROLE piliqi_app NOLOGIN NOBYPASSRLS;
GRANT piliqi_migrations TO postgres;
GRANT piliqi_app TO postgres;
REVOKE ALL ON SCHEMA public FROM PUBLIC;
GRANT USAGE, CREATE ON SCHEMA public TO piliqi_migrations;
GRANT USAGE ON SCHEMA public TO piliqi_app;
SET ROLE piliqi_migrations;

-- ===================================================================
-- Partie 1. Tables (squelettes) et index
-- ===================================================================
CREATE TABLE societes (id bigint PRIMARY KEY, type text NOT NULL, etat text NOT NULL DEFAULT 'active', mois_fin_exercice smallint NOT NULL DEFAULT 12);
CREATE TABLE etablissements (id bigint PRIMARY KEY, societe_id bigint NOT NULL REFERENCES societes, nom text NOT NULL, territoire text NOT NULL,
  activites text[] NOT NULL DEFAULT '{}', CONSTRAINT etablissements_societe_id_unique UNIQUE (societe_id, id));
CREATE TABLE users (id bigint PRIMARY KEY, societe_id bigint NOT NULL REFERENCES societes, name text NOT NULL, CONSTRAINT users_societe_id_unique UNIQUE (societe_id, id));
-- affectations (etablissement/equipe-de-l-etablissement, niveau Société) : squelette, rôle et case « Je vends moi-même ici »
CREATE TABLE affectations (id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY, societe_id bigint NOT NULL, etablissement_id bigint NOT NULL, user_id bigint NOT NULL,
  role text NOT NULL, vend boolean NOT NULL DEFAULT false, CONSTRAINT affectations_unique UNIQUE (societe_id, etablissement_id, user_id));
CREATE INDEX affectations_etablissement_idx ON affectations (etablissement_id, role);

-- factures (etablissement/factures, factures.donnees.md) : colonnes lues et index de la fiche
CREATE TABLE factures (
  id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY, uuid uuid NOT NULL DEFAULT uuidv7(),
  societe_id bigint NOT NULL, etablissement_id bigint NOT NULL REFERENCES etablissements,
  nature_document text NOT NULL, type_client text NOT NULL, client_id bigint, client_nom text,
  cree_par bigint NOT NULL, numero text, statut text NOT NULL DEFAULT 'brouillon',
  date_emission timestamptz, jour_emission date, date_echeance date,
  total_ttc bigint NOT NULL DEFAULT 0, net_a_payer bigint NOT NULL DEFAULT 0, restant_du bigint NOT NULL DEFAULT 0,
  etat_transmission text, created_at timestamptz NOT NULL DEFAULT now(),
  CONSTRAINT factures_etablissement_id_unique UNIQUE (etablissement_id, id),
  CONSTRAINT factures_etablissement_uuid_unique UNIQUE (etablissement_id, uuid),
  CONSTRAINT factures_numero_unique UNIQUE (etablissement_id, numero));
CREATE INDEX factures_liste_idx ON factures (etablissement_id, date_emission DESC NULLS FIRST, id DESC);
CREATE INDEX factures_statut_idx ON factures (etablissement_id, statut, date_emission DESC NULLS FIRST, id DESC);
CREATE INDEX factures_vendeur_idx ON factures (etablissement_id, cree_par, date_emission DESC NULLS FIRST, id DESC);
CREATE INDEX factures_brouillons_idx ON factures (etablissement_id, created_at DESC, id DESC) WHERE statut = 'brouillon';
CREATE INDEX factures_brouillons_vendeur_idx ON factures (etablissement_id, cree_par, created_at DESC, id DESC) WHERE statut = 'brouillon';
CREATE INDEX factures_client_idx ON factures (etablissement_id, client_id, date_emission DESC NULLS FIRST, id DESC);
CREATE INDEX factures_a_encaisser_idx ON factures (etablissement_id, date_echeance, id) WHERE restant_du > 0 AND numero IS NOT NULL;
CREATE INDEX factures_tri_restant_du_idx ON factures (etablissement_id, restant_du, id);
CREATE INDEX factures_tri_transmission_idx ON factures (etablissement_id, etat_transmission, id);

-- paiements (etablissement/paiements, cahier/2) : colonnes lues ; index proposé pour la caisse ouverte d'un vendeur
CREATE TABLE paiements (id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY, societe_id bigint NOT NULL, etablissement_id bigint NOT NULL REFERENCES etablissements,
  mode_paiement text NOT NULL, montant bigint NOT NULL, cree_par bigint, created_at timestamptz NOT NULL,
  CONSTRAINT paiements_etablissement_id_unique UNIQUE (etablissement_id, id));
CREATE INDEX paiements_vendeur_idx ON paiements (etablissement_id, cree_par, created_at DESC);  -- proposé (à demander à etablissement/paiements)

-- Tables de totaux d'etablissement/factures (factures.donnees-2.md)
CREATE TABLE totaux_ventes_jour (id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY, societe_id bigint NOT NULL, etablissement_id bigint NOT NULL REFERENCES etablissements,
  jour date NOT NULL, vendeur_id bigint NOT NULL, ht_net bigint NOT NULL DEFAULT 0, ttc_net bigint NOT NULL DEFAULT 0,
  nombre_tickets integer NOT NULL DEFAULT 0, nombre_factures integer NOT NULL DEFAULT 0, nombre_avoirs integer NOT NULL DEFAULT 0,
  ht_avoirs bigint NOT NULL DEFAULT 0, ttc_avoirs bigint NOT NULL DEFAULT 0, ht_particuliers bigint NOT NULL DEFAULT 0, ht_professionnels bigint NOT NULL DEFAULT 0,
  ht_articles bigint NOT NULL DEFAULT 0, ht_services bigint NOT NULL DEFAULT 0, ht_articles_suivis bigint NOT NULL DEFAULT 0, cout_sortie_articles_suivis bigint NOT NULL DEFAULT 0,
  CONSTRAINT totaux_ventes_jour_cle_unique UNIQUE (etablissement_id, jour, vendeur_id));
CREATE INDEX totaux_ventes_jour_vendeur_idx ON totaux_ventes_jour (etablissement_id, vendeur_id, jour);
CREATE TABLE totaux_ventes_taux_jour (id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY, societe_id bigint NOT NULL, etablissement_id bigint NOT NULL REFERENCES etablissements,
  jour date NOT NULL, territoire text NOT NULL, taux_tva smallint NOT NULL, nature text NOT NULL, pays text, type_oss text, trimestre_corrige text,
  base_ht bigint NOT NULL DEFAULT 0, tva bigint NOT NULL DEFAULT 0,
  CONSTRAINT totaux_ventes_taux_jour_cle_unique UNIQUE NULLS NOT DISTINCT (etablissement_id, jour, territoire, taux_tva, nature, pays, type_oss, trimestre_corrige));
CREATE INDEX totaux_ventes_taux_jour_nature_idx ON totaux_ventes_taux_jour (etablissement_id, nature, jour);
CREATE TABLE totaux_produits_jour (id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY, societe_id bigint NOT NULL, etablissement_id bigint NOT NULL REFERENCES etablissements,
  jour date NOT NULL, produit_id bigint NOT NULL, quantite bigint NOT NULL DEFAULT 0, ht bigint NOT NULL DEFAULT 0, cout_sortie bigint NOT NULL DEFAULT 0,
  CONSTRAINT totaux_produits_jour_cle_unique UNIQUE (etablissement_id, jour, produit_id));
CREATE INDEX totaux_produits_jour_produit_idx ON totaux_produits_jour (etablissement_id, produit_id, jour);
CREATE TABLE totaux_clients_jour (id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY, societe_id bigint NOT NULL, etablissement_id bigint NOT NULL REFERENCES etablissements,
  jour date NOT NULL, client_id bigint NOT NULL, ht_net bigint NOT NULL DEFAULT 0,
  CONSTRAINT totaux_clients_jour_cle_unique UNIQUE (etablissement_id, jour, client_id));
CREATE INDEX totaux_clients_jour_client_idx ON totaux_clients_jour (etablissement_id, client_id, jour);

-- Tables de totaux d'autres parties, sans fiche : forme de vitesse-et-tables-de-totaux.md:26, :28, :30, :34, :35
CREATE TABLE totaux_encaissements_jour (id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY, societe_id bigint NOT NULL, etablissement_id bigint NOT NULL REFERENCES etablissements,
  jour date NOT NULL, vendeur_id bigint NOT NULL, mode text NOT NULL, encaisse bigint NOT NULL DEFAULT 0, contre_passe bigint NOT NULL DEFAULT 0,
  credit_avoir bigint NOT NULL DEFAULT 0, rembourse bigint NOT NULL DEFAULT 0, depots_recus bigint NOT NULL DEFAULT 0, depots_rendus bigint NOT NULL DEFAULT 0,
  CONSTRAINT totaux_encaissements_jour_cle_unique UNIQUE (etablissement_id, jour, vendeur_id, mode));
CREATE TABLE totaux_a_encaisser (id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY, societe_id bigint NOT NULL, etablissement_id bigint NOT NULL REFERENCES etablissements,
  vendeur_id bigint NOT NULL, jour_echeance date NOT NULL, nature text NOT NULL CHECK (nature IN ('facture', 'retenue')),
  nombre integer NOT NULL DEFAULT 0, restant_du bigint NOT NULL DEFAULT 0, dont_contre_passe bigint NOT NULL DEFAULT 0,
  CONSTRAINT totaux_a_encaisser_cle_unique UNIQUE (etablissement_id, vendeur_id, jour_echeance, nature));
CREATE TABLE totaux_achats_jour (id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY, societe_id bigint NOT NULL, etablissement_id bigint NOT NULL REFERENCES etablissements,
  jour date NOT NULL, fournisseur_id bigint, taux_tva smallint NOT NULL, ht bigint NOT NULL DEFAULT 0, tva_deductible bigint NOT NULL DEFAULT 0,
  CONSTRAINT totaux_achats_jour_cle_unique UNIQUE NULLS NOT DISTINCT (etablissement_id, jour, societe_id, fournisseur_id, taux_tva));
CREATE TABLE totaux_stock_jour (id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY, societe_id bigint NOT NULL, etablissement_id bigint NOT NULL REFERENCES etablissements,
  jour date NOT NULL, valeur bigint NOT NULL DEFAULT 0, CONSTRAINT totaux_stock_jour_cle_unique UNIQUE (etablissement_id, jour));
CREATE TABLE totaux_avoirs_ouverts (id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY, societe_id bigint NOT NULL, etablissement_id bigint NOT NULL REFERENCES etablissements,
  avoir_id bigint, client_id bigint, nombre integer NOT NULL DEFAULT 0, montant_restant bigint NOT NULL DEFAULT 0,
  CONSTRAINT totaux_avoirs_ouverts_un_seul CHECK ((avoir_id IS NULL) <> (client_id IS NULL)),
  CONSTRAINT totaux_avoirs_ouverts_avoir_unique UNIQUE (etablissement_id, avoir_id), CONSTRAINT totaux_avoirs_ouverts_client_unique UNIQUE (etablissement_id, client_id));

-- produits, fiches_stock (etablissement/produits, cahier/2)
CREATE TABLE produits (id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY, societe_id bigint NOT NULL, etablissement_id bigint NOT NULL REFERENCES etablissements,
  nom text NOT NULL, reference text NOT NULL, stock_quantite integer NOT NULL DEFAULT 0, seuil_alerte integer NOT NULL DEFAULT 0 CONSTRAINT produits_seuil_alerte_au_moins_0 CHECK (seuil_alerte >= 0),
  suivi_stock boolean NOT NULL DEFAULT true, dernier_comptage_le date, deleted_at timestamptz,
  CONSTRAINT produits_etablissement_id_unique UNIQUE (etablissement_id, id));
CREATE INDEX produits_inventaire_idx ON produits (etablissement_id, dernier_comptage_le) WHERE suivi_stock;               -- cahier/2
CREATE INDEX produits_stock_a_surveiller_idx ON produits (etablissement_id, stock_quantite)                               -- proposé
  WHERE suivi_stock AND deleted_at IS NULL AND stock_quantite <= seuil_alerte;
CREATE TABLE fiches_stock (id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY, uuid uuid NOT NULL DEFAULT uuidv7(), societe_id bigint NOT NULL, etablissement_id bigint NOT NULL REFERENCES etablissements,
  nature text NOT NULL, statut text NOT NULL DEFAULT 'brouillon', complet boolean NOT NULL DEFAULT false, motif_casse text, attestation_recue_le date,
  date_fiche date NOT NULL, valide_le timestamptz, numero text);
CREATE INDEX fiches_stock_liste_idx ON fiches_stock (etablissement_id, statut, date_fiche);                                -- cahier/2
CREATE INDEX fiches_stock_inventaire_idx ON fiches_stock (etablissement_id, complet, valide_le DESC) WHERE nature = 'comptage' AND statut = 'validee'; -- cahier/2
CREATE INDEX fiches_stock_brouillons_idx ON fiches_stock (etablissement_id) WHERE statut = 'brouillon';                    -- cahier/2
CREATE INDEX fiches_stock_dons_idx ON fiches_stock (etablissement_id) WHERE motif_casse = 'don' AND attestation_recue_le IS NULL AND statut = 'validee'; -- cahier/2

-- devis (etablissement/devis, cahier/2) ; uuid : colonne proposée (tables-de-la-base.md:60)
CREATE TABLE devis (id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY, uuid uuid NOT NULL DEFAULT uuidv7(), etablissement_id bigint NOT NULL REFERENCES etablissements,
  client_id bigint NOT NULL, numero text, statut text NOT NULL DEFAULT 'brouillon', date_validite date, accepte_le timestamptz, deleted_at timestamptz,
  CONSTRAINT devis_numero_unique UNIQUE (etablissement_id, numero));
CREATE INDEX devis_a_suivre_idx ON devis (etablissement_id, statut, date_validite) WHERE statut IN ('brouillon', 'envoye', 'accepte'); -- proposé

-- clotures_caisse_personnelles (etablissement/les-caisses, cahier/2)
CREATE TABLE clotures_caisse_personnelles (id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY, societe_id bigint NOT NULL, etablissement_id bigint NOT NULL REFERENCES etablissements,
  vendeur_id bigint NOT NULL, periode_debut timestamptz NOT NULL, jusqu_au timestamptz NOT NULL, cloturee_a timestamptz NOT NULL);
CREATE INDEX clotures_caisse_personnelles_derniere_idx ON clotures_caisse_personnelles (etablissement_id, vendeur_id, jusqu_au DESC); -- proposé

-- clients (etablissement/clients, cahier/2) ; anonymisation_refusee_le : colonne proposée (tableau-de-bord.md:57)
CREATE TABLE clients (id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY, uuid uuid NOT NULL DEFAULT uuidv7(), etablissement_id bigint NOT NULL REFERENCES etablissements,
  nom text NOT NULL, type_client text NOT NULL DEFAULT 'particulier', derniere_activite_le timestamptz NOT NULL, anonymise_le timestamptz, deleted_at timestamptz,
  anonymisation_refusee_le timestamptz, CONSTRAINT clients_etablissement_id_unique UNIQUE (etablissement_id, id));
CREATE INDEX clients_a_anonymiser_idx ON clients (etablissement_id, derniere_activite_le) WHERE type_client = 'particulier' AND anonymise_le IS NULL; -- cahier/2
CREATE INDEX clients_anonymisation_refusee_idx ON clients (etablissement_id, anonymisation_refusee_le) WHERE anonymisation_refusee_le IS NOT NULL AND anonymise_le IS NULL; -- proposé

-- factures_achat, lignes_achat (etablissement/factures-d-achat, cahier/2)
CREATE TABLE factures_achat (id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY, societe_id bigint NOT NULL, etablissement_id bigint NOT NULL REFERENCES etablissements,
  fournisseur_id bigint, statut text NOT NULL DEFAULT 'brouillon', date_facture date, date_validation timestamptz, piece_manquante boolean NOT NULL DEFAULT false,
  escompte_pourcentage smallint NOT NULL DEFAULT 0, CONSTRAINT factures_achat_etablissement_id_unique UNIQUE (etablissement_id, id));
CREATE INDEX factures_achat_sans_piece_idx ON factures_achat (etablissement_id, date_facture) WHERE piece_manquante;           -- cahier/2
CREATE INDEX factures_achat_validees_idx ON factures_achat (etablissement_id, date_validation) WHERE statut = 'validee';        -- proposé
CREATE INDEX factures_achat_brouillons_idx ON factures_achat (etablissement_id) WHERE statut = 'brouillon';                    -- proposé
CREATE TABLE lignes_achat (id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY, etablissement_id bigint NOT NULL REFERENCES etablissements,
  facture_achat_id bigint NOT NULL, produit_id bigint, quantite integer NOT NULL, montant_ht bigint NOT NULL,
  CONSTRAINT lignes_achat_facture_fk FOREIGN KEY (etablissement_id, facture_achat_id) REFERENCES factures_achat (etablissement_id, id));
CREATE INDEX lignes_achat_facture_idx ON lignes_achat (etablissement_id, facture_achat_id, produit_id);                        -- proposé (clé et écart)

-- preuves (etablissement/factures) : etats_preuve_facture proposée (territoires-et-ventes-hors-de-france.md:97), bordereaux et visas de la fiche
CREATE TABLE etats_preuve_facture (id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY, societe_id bigint NOT NULL, etablissement_id bigint NOT NULL REFERENCES etablissements,
  facture_id bigint NOT NULL, etat text NOT NULL CONSTRAINT etats_preuve_facture_etat_connu CHECK (etat IN ('a_fournir', 'incomplete', 'prouvee', 'regularisee')),
  echeance date NOT NULL, CONSTRAINT etats_preuve_facture_facture_unique UNIQUE (etablissement_id, facture_id),
  CONSTRAINT etats_preuve_facture_facture_fk FOREIGN KEY (etablissement_id, facture_id) REFERENCES factures (etablissement_id, id));
CREATE INDEX etats_preuve_facture_a_suivre_idx ON etats_preuve_facture (etablissement_id, etat, echeance) WHERE etat IN ('a_fournir', 'incomplete');
CREATE TABLE bordereaux_detaxe (id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY, uuid uuid NOT NULL DEFAULT uuidv7(), societe_id bigint NOT NULL, etablissement_id bigint NOT NULL REFERENCES etablissements,
  numero text NOT NULL, visa_au_plus_tard_le date NOT NULL, CONSTRAINT bordereaux_detaxe_etablissement_id_unique UNIQUE (etablissement_id, id));
CREATE INDEX bordereaux_detaxe_a_viser_idx ON bordereaux_detaxe (etablissement_id, visa_au_plus_tard_le, id);
CREATE TABLE visas_detaxe (id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY, etablissement_id bigint NOT NULL, bordereau_detaxe_id bigint NOT NULL,
  CONSTRAINT visas_detaxe_unique UNIQUE (etablissement_id, bordereau_detaxe_id));
CREATE TABLE annulations_bordereau_detaxe (id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY, etablissement_id bigint NOT NULL, bordereau_detaxe_id bigint NOT NULL,
  CONSTRAINT annulations_bordereau_detaxe_unique UNIQUE (etablissement_id, bordereau_detaxe_id));

-- paiement en ligne (etablissement/paiement-en-ligne, cahier/2) ; echec_le : colonne proposée (tableau-de-bord.md:58)
CREATE TABLE paiements_en_ligne (id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY, uuid uuid NOT NULL DEFAULT uuidv7(), societe_id bigint NOT NULL, etablissement_id bigint NOT NULL REFERENCES etablissements,
  statut text NOT NULL, conteste_le timestamptz, created_at timestamptz NOT NULL);
CREATE INDEX paiements_en_ligne_contestes_idx ON paiements_en_ligne (etablissement_id, conteste_le) WHERE statut = 'conteste';   -- cahier/2
CREATE TABLE remboursements_signales (id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY, uuid uuid NOT NULL DEFAULT uuidv7(), societe_id bigint NOT NULL, etablissement_id bigint NOT NULL REFERENCES etablissements,
  montant bigint NOT NULL, signale_le timestamptz NOT NULL, note_le timestamptz, echec_le timestamptz);
CREATE INDEX remboursements_signales_a_noter_idx ON remboursements_signales (etablissement_id, signale_le) WHERE note_le IS NULL; -- cahier/2

-- questions_pieces (cabinet/ventes-et-achats, niveau Lien) ; etablissement_id : colonne proposée (vitesse-et-tables-de-totaux.md:45)
CREATE TABLE questions_pieces (id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY, uuid uuid NOT NULL DEFAULT uuidv7(), societe_id bigint NOT NULL REFERENCES societes, cabinet_id bigint,
  lien_id bigint NOT NULL, suivi_piece_id bigint NOT NULL, etablissement_id bigint NOT NULL, statut text NOT NULL DEFAULT 'posee', echeance date, posee_le timestamptz NOT NULL);
CREATE INDEX questions_pieces_ouvertes_idx ON questions_pieces (societe_id, lien_id, etablissement_id, statut);                    -- vitesse-et-tables-de-totaux.md:45
CREATE INDEX questions_pieces_etablissement_idx ON questions_pieces (societe_id, etablissement_id, statut, echeance);              -- proposé (panneau)

-- demandes_personnes (societe/donnees-personnelles, niveau Société, cahier/2)
CREATE TABLE demandes_personnes (id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY, uuid uuid NOT NULL DEFAULT uuidv7(), societe_id bigint NOT NULL REFERENCES societes,
  etat text NOT NULL, echeance_le date, etablissement_id bigint, client_id bigint);
CREATE INDEX demandes_personnes_ouvertes_idx ON demandes_personnes (societe_id, etat, echeance_le) WHERE etat IN ('transmise', 'recue', 'prolongee'); -- cahier/2
CREATE INDEX demandes_personnes_etablissement_idx ON demandes_personnes (societe_id, etablissement_id);                             -- cahier/2

-- preferences_tableau_de_bord (societe/tableau-de-bord), regimes_tva_societe (societe/parametres-fiscaux)
CREATE TABLE preferences_tableau_de_bord (id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY, societe_id bigint NOT NULL, user_id bigint NOT NULL, ecran text NOT NULL,
  reglages jsonb NOT NULL, CONSTRAINT preferences_tableau_de_bord_unique UNIQUE (societe_id, user_id, ecran));
CREATE TABLE regimes_tva_societe (id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY, societe_id bigint NOT NULL, regime text NOT NULL, date_effet date NOT NULL, created_at timestamptz NOT NULL DEFAULT now());
CREATE INDEX regimes_tva_societe_date_idx ON regimes_tva_societe (societe_id, date_effet DESC, created_at DESC);                -- supposé (celui de sa partie)

-- Tables proposées par cette partie (Trous de la section 9)
-- reprises_totaux : trace de chaque reprise de la nuit d'un total d'établissement (vitesse-et-tables-de-totaux.md:19), L91, ajout seul
CREATE TABLE reprises_totaux (id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY, societe_id bigint NOT NULL, etablissement_id bigint NOT NULL,
  table_totaux text NOT NULL CONSTRAINT reprises_totaux_table_ecrite CHECK (table_totaux ~ '^totaux_[a-z_]+$' AND length(table_totaux) <= 63),
  jour date, CONSTRAINT reprises_totaux_jour_selon_la_table CHECK (table_totaux !~ '_jour$' OR jour IS NOT NULL),
  issue text NOT NULL CONSTRAINT reprises_totaux_issue_connue CHECK (issue IN ('refaite', 'echec')),
  unite text NOT NULL DEFAULT 'centimes' CONSTRAINT reprises_totaux_unite_connue CHECK (unite IN ('centimes', 'nombre')),
  ecart bigint, created_at timestamptz NOT NULL DEFAULT now(),
  CONSTRAINT reprises_totaux_ecart_d_une_reprise CHECK ((issue = 'refaite') = (ecart IS NOT NULL) AND (ecart IS NULL OR ecart <> 0)),
  CONSTRAINT reprises_totaux_etablissement_fk FOREIGN KEY (societe_id, etablissement_id) REFERENCES etablissements (societe_id, id));
CREATE INDEX reprises_totaux_lecture_idx ON reprises_totaux (etablissement_id, table_totaux, created_at DESC);
-- dossiers_cabinet (cabinet/dossiers) : squelette de la seule unicité visée par reprises_totaux_societe
CREATE TABLE dossiers_cabinet (id bigint PRIMARY KEY, societe_id bigint NOT NULL REFERENCES societes, CONSTRAINT dossiers_cabinet_societe_id_id_unique UNIQUE (societe_id, id));
-- reprises_totaux_societe : même trace pour les tables de totaux de la société ou du cabinet (vitesse-et-tables-de-totaux.md:18), L91, ajout seul ;
-- liste fermée des tables ; unité de l'écart selon la table (octets pour place_documents, minutes pour totaux_temps_jour, nombre pour le compte des factures)
CREATE TABLE reprises_totaux_societe (id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY, societe_id bigint NOT NULL REFERENCES societes, dossier_id bigint,
  table_totaux text NOT NULL CONSTRAINT reprises_totaux_societe_table_de_la_societe CHECK (table_totaux IN ('totaux_temps_jour', 'lignes_a_lettrer', 'place_documents', 'totaux_factures_jour')),
  jour date, CONSTRAINT reprises_totaux_societe_jour_selon_la_table CHECK ((table_totaux ~ '_jour$') = (jour IS NOT NULL)),
  issue text NOT NULL CONSTRAINT reprises_totaux_societe_issue_connue CHECK (issue IN ('refaite', 'echec')),
  unite text NOT NULL CONSTRAINT reprises_totaux_societe_unite_de_la_table CHECK (CASE table_totaux WHEN 'place_documents' THEN unite = 'octets'
    WHEN 'totaux_temps_jour' THEN unite = 'minutes' WHEN 'totaux_factures_jour' THEN unite = 'nombre' ELSE unite IN ('centimes', 'nombre') END),
  ecart bigint, created_at timestamptz NOT NULL DEFAULT now(),
  CONSTRAINT reprises_totaux_societe_ecart_d_une_reprise CHECK ((issue = 'refaite') = (ecart IS NOT NULL) AND (ecart IS NULL OR ecart <> 0)),
  CONSTRAINT reprises_totaux_societe_dossier_des_lignes_a_lettrer CHECK (dossier_id IS NULL OR table_totaux = 'lignes_a_lettrer'),
  CONSTRAINT reprises_totaux_societe_dossier_fk FOREIGN KEY (societe_id, dossier_id) REFERENCES dossiers_cabinet (societe_id, id));
CREATE INDEX reprises_totaux_societe_lecture_idx ON reprises_totaux_societe (societe_id, table_totaux, created_at DESC);
-- fins_exercice : date de fin de l'exercice en cours, datée, en ajout seul (caisse-et-clotures.md:95), etablissement/clotures-de-caisse ;
-- debut_exercice désigne l'exercice : toutes les lignes d'un même exercice l'ont, la plus récente fait foi ; seul un changement légal
-- en ajoute une seconde, plus courte (caisse-et-clotures.md:93-94)
CREATE TABLE fins_exercice (id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY, societe_id bigint NOT NULL REFERENCES societes,
  debut_exercice date NOT NULL, fin_exercice date NOT NULL,
  origine text NOT NULL CONSTRAINT fins_exercice_origine_connue CHECK (origine IN ('saisie', 'proposee_confirmee', 'changement_legal')),
  created_at timestamptz NOT NULL DEFAULT now(),
  CONSTRAINT fins_exercice_dernier_jour_du_mois CHECK (fin_exercice = (date_trunc('month', fin_exercice) + interval '1 month - 1 day')::date),
  CONSTRAINT fins_exercice_debut_avant_la_fin CHECK (debut_exercice < fin_exercice));
CREATE INDEX fins_exercice_lecture_idx ON fins_exercice (societe_id, debut_exercice DESC, created_at DESC);
CREATE FUNCTION ajout_seul() RETURNS trigger LANGUAGE plpgsql AS $$ BEGIN RAISE EXCEPTION '% : ajout seul', TG_TABLE_NAME; END $$;
CREATE FUNCTION fins_exercice_raccourci_seulement() RETURNS trigger LANGUAGE plpgsql AS $$
BEGIN
  IF NEW.origine = 'changement_legal' THEN
    IF NOT EXISTS (SELECT 1 FROM fins_exercice f WHERE f.societe_id = NEW.societe_id AND f.debut_exercice = NEW.debut_exercice AND f.fin_exercice > NEW.fin_exercice) THEN
      RAISE EXCEPTION 'fins_exercice : un changement légal ne fait que raccourcir l''exercice en cours';
    END IF;
  ELSIF EXISTS (SELECT 1 FROM fins_exercice f WHERE f.societe_id = NEW.societe_id AND f.debut_exercice = NEW.debut_exercice) THEN
    RAISE EXCEPTION 'fins_exercice : la fin d''un exercice ne change que par un changement légal';
  END IF;
  RETURN NEW;
END $$;
CREATE TRIGGER fins_exercice_raccourci_seulement BEFORE INSERT ON fins_exercice FOR EACH ROW EXECUTE FUNCTION fins_exercice_raccourci_seulement();
CREATE TRIGGER fins_exercice_ajout_seul BEFORE UPDATE OR DELETE ON fins_exercice FOR EACH ROW EXECUTE FUNCTION ajout_seul();
CREATE TRIGGER reprises_totaux_ajout_seul BEFORE UPDATE OR DELETE ON reprises_totaux FOR EACH ROW EXECUTE FUNCTION ajout_seul();
CREATE TRIGGER reprises_totaux_societe_ajout_seul BEFORE UPDATE OR DELETE ON reprises_totaux_societe FOR EACH ROW EXECUTE FUNCTION ajout_seul();

-- ===================================================================
-- Partie 2. Données : 3 sociétés, 5 établissements, 4 années (2023-01-01 au 2026-12-22)
-- E1 (S1, métropole, revente, grosse), E2 (S1, Guadeloupe), E3 et E5 (S2), E4 (S3, cabinet)
-- ===================================================================
INSERT INTO societes VALUES (1, 'entreprise', 'active', 6), (2, 'entreprise', 'active', 12), (3, 'cabinet', 'active', 12);
INSERT INTO etablissements VALUES (1, 1, 'E1', 'metropole', '{revente}'), (2, 1, 'E2', 'guadeloupe', '{revente}'), (3, 2, 'E3', 'metropole', '{revente}'),
  (4, 3, 'E4', 'metropole', '{}'), (5, 2, 'E5', 'metropole', '{chantiers}');
-- vendeurs : E1 1..8, E2 9..12, E3 21..28, E5 29..32, E4 36..37 ; propriétaires 13, 33, 38
INSERT INTO users SELECT g, CASE WHEN g <= 20 THEN 1 WHEN g <= 35 THEN 2 ELSE 3 END, 'Compte ' || g FROM generate_series(1, 40) g;
CREATE TABLE plan_vendeurs (etablissement_id bigint, premier bigint, nombre int, societe_id bigint, volume int);
INSERT INTO plan_vendeurs VALUES (1, 1, 8, 1, 250000), (2, 9, 4, 1, 60000), (3, 21, 8, 2, 80000), (5, 29, 4, 2, 20000), (4, 36, 2, 3, 5000);
INSERT INTO affectations (societe_id, etablissement_id, user_id, role, vend)
  SELECT p.societe_id, p.etablissement_id, p.premier + k, 'vendeur', true FROM plan_vendeurs p, generate_series(0, 7) k WHERE k < p.nombre;

-- factures : 415 000 documents émis, sur quatre ans ; une facture sur cinq, le reste en tickets
INSERT INTO factures (societe_id, etablissement_id, nature_document, type_client, client_id, client_nom, cree_par, numero, statut, date_emission, jour_emission,
                      date_echeance, total_ttc, net_a_payer, restant_du, etat_transmission, created_at)
SELECT p.societe_id, p.etablissement_id, CASE WHEN g % 5 = 0 THEN 'facture' ELSE 'ticket' END, CASE WHEN g % 5 = 0 THEN 'professionnel' ELSE 'particulier' END,
       CASE WHEN g % 5 = 0 THEN 1 + g % 3000 END, 'Client ' || (g % 3000), p.premier + g % p.nombre, 'D-' || p.etablissement_id || '-' || g,
       CASE WHEN g % 5 = 0 AND g % 37 = 0 THEN 'emise' ELSE 'payee' END,
       timestamp '2023-01-01 09:00' + (g::float8 / p.volume) * interval '1451 days' + (g % 600) * interval '1 minute',
       (date '2023-01-01' + ((g::float8 / p.volume) * 1451)::int),
       CASE WHEN g % 5 = 0 THEN (date '2023-01-01' + ((g::float8 / p.volume) * 1451)::int) + 30 END,
       1000 + g % 50000, 1000 + g % 50000,
       CASE WHEN g % 5 = 0 AND g % 37 = 0 THEN 1000 + g % 50000 WHEN g % 49999 = 0 THEN -500 ELSE 0 END,
       CASE WHEN g % 5 = 0 THEN CASE WHEN g % 9973 = 0 THEN 'rejetee' WHEN g % 7919 = 0 THEN 'refusee' WHEN g % 7907 = 0 THEN 'non_transmise' ELSE 'transmise' END END,
       timestamp '2023-01-01 09:00' + (g::float8 / p.volume) * interval '1451 days'
FROM plan_vendeurs p, generate_series(1, 250000) g WHERE g <= p.volume;
-- brouillons : 300 dans E1, 40 dans E3
INSERT INTO factures (societe_id, etablissement_id, nature_document, type_client, cree_par, client_nom, statut, created_at)
SELECT 1, 1, 'facture', 'professionnel', 1 + g % 8, 'Brouillon ' || g, 'brouillon', timestamp '2026-12-01' + g * interval '1 hour' FROM generate_series(1, 300) g;
INSERT INTO factures (societe_id, etablissement_id, nature_document, type_client, cree_par, client_nom, statut, created_at)
SELECT 2, 3, 'facture', 'professionnel', 21 + g % 8, 'Brouillon ' || g, 'brouillon', timestamp '2026-12-01' + g * interval '1 hour' FROM generate_series(1, 40) g;

-- paiements : 200 000
INSERT INTO paiements (societe_id, etablissement_id, mode_paiement, montant, cree_par, created_at)
SELECT p.societe_id, p.etablissement_id, (ARRAY['especes', 'carte', 'virement'])[1 + g % 3], 1000 + g % 9000, p.premier + g % p.nombre,
       timestamp '2023-01-01 09:05' + (g::float8 / (p.volume * 0.48)) * interval '1451 days'
FROM plan_vendeurs p, generate_series(1, 120000) g WHERE g <= p.volume * 0.48;

-- totaux des ventes, par jour et par vendeur ; par taux ; par produit ; par client
INSERT INTO totaux_ventes_jour (societe_id, etablissement_id, jour, vendeur_id, ht_net, ttc_net, nombre_tickets, nombre_factures, ht_particuliers, ht_professionnels, ht_articles, ht_services)
SELECT p.societe_id, p.etablissement_id, d::date, p.premier + k, 100000 + k * 1000, 120000 + k * 1200, 20, 5, 60000 + k * 1000, 40000, 70000 + k * 1000, 30000
FROM plan_vendeurs p, generate_series(date '2023-01-01', date '2026-12-22', interval '1 day') d, generate_series(0, 7) k WHERE k < p.nombre;
INSERT INTO totaux_ventes_taux_jour (societe_id, etablissement_id, jour, territoire, taux_tva, nature, base_ht, tva)
SELECT p.societe_id, p.etablissement_id, d::date, 'metropole', t, n, 50000, 50000 * t / 10000
FROM plan_vendeurs p, generate_series(date '2023-01-01', date '2026-12-22', interval '1 day') d, unnest(ARRAY[2000, 1000, 550, 210]) t, unnest(ARRAY['biens', 'services']) n;
INSERT INTO totaux_produits_jour (societe_id, etablissement_id, jour, produit_id, quantite, ht, cout_sortie)
SELECT p.societe_id, p.etablissement_id, d::date, 1 + ((extract(doy FROM d)::int * 97 + k * 13) % (CASE WHEN p.etablissement_id = 1 THEN 20000 ELSE 5000 END)), 1 + k % 3, 2000 + k * 10, 1200
FROM plan_vendeurs p, generate_series(date '2023-01-01', date '2026-12-22', interval '1 day') d, generate_series(0, 99) k
WHERE k < CASE WHEN p.etablissement_id = 1 THEN 100 ELSE 25 END ON CONFLICT DO NOTHING;
INSERT INTO totaux_clients_jour (societe_id, etablissement_id, jour, client_id, ht_net)
SELECT p.societe_id, p.etablissement_id, d::date, 1 + ((extract(doy FROM d)::int * 31 + k * 7) % 3000), 5000 + k
FROM plan_vendeurs p, generate_series(date '2023-01-01', date '2026-12-22', interval '1 day') d, generate_series(0, 29) k ON CONFLICT DO NOTHING;
INSERT INTO totaux_encaissements_jour (societe_id, etablissement_id, jour, vendeur_id, mode, encaisse, rembourse)
SELECT p.societe_id, p.etablissement_id, d::date, p.premier + k, m, 40000, CASE WHEN extract(day FROM d) = 15 THEN 1000 ELSE 0 END
FROM plan_vendeurs p, generate_series(date '2023-01-01', date '2026-12-22', interval '1 day') d, generate_series(0, 7) k, unnest(ARRAY['especes', 'carte', 'virement']) m WHERE k < p.nombre;
-- à encaisser : une ligne par vendeur, jour d'échéance et nature, gardée à zéro une fois soldée (aucun DELETE sur une table de totaux)
INSERT INTO totaux_a_encaisser (societe_id, etablissement_id, vendeur_id, jour_echeance, nature, nombre, restant_du, dont_contre_passe)
SELECT p.societe_id, p.etablissement_id, p.premier + k, d::date + 30, n,
       CASE WHEN d >= date '2026-11-01' OR (extract(doy FROM d)::int + k) % 41 = 0 THEN 1 ELSE 0 END,
       CASE WHEN d >= date '2026-11-01' OR (extract(doy FROM d)::int + k) % 41 = 0 THEN 25000 ELSE 0 END, 0
FROM plan_vendeurs p, generate_series(date '2023-01-01', date '2026-12-22', interval '1 day') d, generate_series(0, 7) k, unnest(ARRAY['facture', 'retenue']) n
WHERE k < p.nombre AND (n = 'facture' OR p.etablissement_id = 5);
INSERT INTO totaux_achats_jour (societe_id, etablissement_id, jour, fournisseur_id, taux_tva, ht, tva_deductible)
SELECT p.societe_id, p.etablissement_id, d::date, 1 + (extract(doy FROM d)::int + f) % 200, t, 30000, 30000 * t / 10000
FROM plan_vendeurs p, generate_series(date '2023-01-01', date '2026-12-22', interval '1 day') d, generate_series(0, 4) f, unnest(ARRAY[2000, 550]) t
WHERE p.etablissement_id <> 4 ON CONFLICT DO NOTHING;
INSERT INTO totaux_stock_jour (societe_id, etablissement_id, jour, valeur)
SELECT p.societe_id, p.etablissement_id, d::date, 700000 + extract(doy FROM d)::int * 100
FROM plan_vendeurs p, generate_series(date '2023-01-10', date '2026-12-21', interval '1 day') d WHERE p.etablissement_id <> 4 AND extract(dow FROM d) <> 0;
-- avoirs ouverts : 6 000 bons ou crédits dans E1, dont 5 800 soldés gardés à zéro
INSERT INTO totaux_avoirs_ouverts (societe_id, etablissement_id, avoir_id, client_id, nombre, montant_restant)
SELECT p.societe_id, p.etablissement_id, CASE WHEN g % 2 = 0 THEN g END, CASE WHEN g % 2 = 1 THEN g END,
       CASE WHEN g % 30 = 0 THEN 1 ELSE 0 END, CASE WHEN g % 30 = 0 THEN 1500 ELSE 0 END
FROM plan_vendeurs p, generate_series(1, 6000) g WHERE g <= CASE WHEN p.etablissement_id = 1 THEN 6000 ELSE 1000 END;

-- produits : 20 000 dans E1, 5 000 ailleurs ; 1 % sous leur seuil, quelques stocks négatifs
INSERT INTO produits (societe_id, etablissement_id, nom, reference, stock_quantite, seuil_alerte, suivi_stock, dernier_comptage_le, deleted_at)
SELECT p.societe_id, p.etablissement_id, 'Produit ' || g, 'R' || g,
       CASE WHEN g % 100 = 0 THEN 1 WHEN g % 997 = 0 THEN -2 ELSE 50 END, CASE WHEN g % 100 = 0 OR g % 997 = 0 THEN 3 ELSE 2 END,
       g % 10 <> 0 OR g % 100 = 0, date '2026-01-15' + g % 300, CASE WHEN g % 50 = 1 THEN timestamptz '2025-01-01' END
FROM plan_vendeurs p, generate_series(1, 20000) g WHERE p.etablissement_id <> 4 AND g <= CASE WHEN p.etablissement_id = 1 THEN 20000 ELSE 5000 END;
INSERT INTO fiches_stock (societe_id, etablissement_id, nature, statut, complet, motif_casse, attestation_recue_le, date_fiche, valide_le, numero)
SELECT p.societe_id, p.etablissement_id, CASE WHEN g % 4 = 0 THEN 'comptage' ELSE 'casse' END, CASE WHEN g > 1990 THEN 'brouillon' ELSE 'validee' END,
       g % 40 = 0, CASE WHEN g % 4 <> 0 THEN CASE WHEN g % 7 = 0 THEN 'don' ELSE 'perte' END END,
       CASE WHEN g % 4 <> 0 AND g % 7 = 0 AND g < 1950 THEN date '2024-01-01' END,
       date '2023-01-15' + g * 0.7 * interval '1 day', CASE WHEN g <= 1990 THEN timestamptz '2023-01-15 18:00' + g * 0.7 * interval '1 day' END,
       CASE WHEN g <= 1990 THEN 'FS-' || g END
FROM plan_vendeurs p, generate_series(1, 2000) g WHERE p.etablissement_id <> 4 AND g <= CASE WHEN p.etablissement_id = 1 THEN 2000 ELSE 1995 END;

-- devis : 30 000 dans E1 (presque tous clos), 10 000 ailleurs
INSERT INTO devis (etablissement_id, client_id, numero, statut, date_validite, accepte_le)
SELECT p.etablissement_id, 1 + g % 3000, CASE WHEN g <= 29960 THEN 'DEV-' || g END,
       CASE WHEN g > 29960 THEN 'brouillon' WHEN g > 29930 THEN 'envoye' WHEN g > 29920 THEN 'accepte' WHEN g % 3 = 0 THEN 'refuse' ELSE 'transforme' END,
       date '2023-01-01' + (g * 1451 / 30000) + 30, CASE WHEN g > 29920 AND g <= 29930 THEN timestamptz '2026-12-20' END
FROM plan_vendeurs p, generate_series(1, 30000) g WHERE p.etablissement_id <> 4 AND (p.etablissement_id = 1 OR g > 20000);

-- relevés de caisse : un par vendeur et par jour ouvré
INSERT INTO clotures_caisse_personnelles (societe_id, etablissement_id, vendeur_id, periode_debut, jusqu_au, cloturee_a)
SELECT p.societe_id, p.etablissement_id, p.premier + k, d + interval '8 hours', d + interval '19 hours', d + interval '19 hours 5 minutes'
FROM plan_vendeurs p, generate_series(timestamptz '2023-01-02', timestamptz '2026-12-21', interval '1 day') d, generate_series(0, 7) k
WHERE k < p.nombre AND p.etablissement_id <> 4 AND extract(dow FROM d) <> 0;

-- clients : 60 000 dans E1, dont des particuliers inactifs depuis plus de 3 ans
INSERT INTO clients (etablissement_id, nom, type_client, derniere_activite_le, anonymise_le, anonymisation_refusee_le)
SELECT p.etablissement_id, 'Client ' || g, CASE WHEN g % 5 = 0 THEN 'professionnel' ELSE 'particulier' END,
       timestamptz '2019-01-01' + (g::float8 / 60000) * interval '2900 days', CASE WHEN g % 211 = 0 AND g < 20000 THEN timestamptz '2024-06-01' END,
       CASE WHEN g % 9001 = 0 THEN timestamptz '2026-10-01' END
FROM plan_vendeurs p, generate_series(1, 60000) g WHERE g <= CASE WHEN p.etablissement_id = 1 THEN 60000 ELSE 8000 END;

-- achats : 30 000 factures d'achat dans E1 (8 lignes chacune), 6 000 ailleurs
INSERT INTO factures_achat (societe_id, etablissement_id, fournisseur_id, statut, date_facture, date_validation, piece_manquante)
SELECT p.societe_id, p.etablissement_id, 1 + g % 200, CASE WHEN g > 29980 THEN 'brouillon' ELSE 'validee' END,
       date '2023-01-01' + (g * 1450 / 30000), CASE WHEN g <= 29980 THEN timestamptz '2023-01-01 17:00' + (g::float8 * 1450 / 30000) * interval '1 day' END,
       g % 2003 = 0
FROM plan_vendeurs p, generate_series(1, 30000) g WHERE p.etablissement_id <> 4 AND (p.etablissement_id = 1 OR g % 5 = 0);
INSERT INTO lignes_achat (etablissement_id, facture_achat_id, produit_id, quantite, montant_ht)
SELECT f.etablissement_id, f.id, 1 + (f.id * 7 + k * 131) % 5000, 1 + k % 4, 1000 + (f.id % 17) * 10 FROM factures_achat f, generate_series(0, 7) k;

-- preuves et détaxe : E1
INSERT INTO etats_preuve_facture (societe_id, etablissement_id, facture_id, etat, echeance)
SELECT 1, 1, f.id, CASE WHEN f.id % 75 = 0 THEN 'a_fournir' WHEN f.id % 77 = 0 THEN 'incomplete' WHEN f.id % 13 = 0 THEN 'regularisee' ELSE 'prouvee' END,
       f.jour_emission + 150
FROM factures f WHERE f.etablissement_id = 1 AND f.nature_document = 'facture' AND f.numero IS NOT NULL AND f.id % 17 = 0;
-- reprise de l'essai : quatre bordereaux par jour dans E1 jusqu'en mai 2027 (la fenêtre de F10 en a donc), vingt par jour dans E2
-- pour le volume de la table ; visés avant le 1er décembre 2026 (sauf un sur cinquante), annulés un sur vingt
INSERT INTO bordereaux_detaxe (societe_id, etablissement_id, numero, visa_au_plus_tard_le)
SELECT 1, 1, 'PAB-' || g, date '2023-04-01' + g / 4 FROM generate_series(0, 5999) g;
INSERT INTO bordereaux_detaxe (societe_id, etablissement_id, numero, visa_au_plus_tard_le)
SELECT 1, 2, 'PAB-' || g, date '2023-04-01' + g / 20 FROM generate_series(0, 29999) g;
INSERT INTO visas_detaxe (etablissement_id, bordereau_detaxe_id) SELECT etablissement_id, id FROM bordereaux_detaxe WHERE id % 50 <> 0 AND visa_au_plus_tard_le < date '2026-12-01';
INSERT INTO annulations_bordereau_detaxe (etablissement_id, bordereau_detaxe_id) SELECT etablissement_id, id FROM bordereaux_detaxe WHERE id % 20 = 0;

-- paiement par lien
INSERT INTO paiements_en_ligne (societe_id, etablissement_id, statut, conteste_le, created_at)
SELECT 1, 1, CASE WHEN g % 5000 = 0 THEN 'conteste' WHEN g % 10 = 0 THEN 'abandonne' ELSE 'recu' END, CASE WHEN g % 5000 = 0 THEN timestamptz '2026-12-10' END,
       timestamptz '2023-01-01' + g * interval '1 hour' FROM generate_series(1, 20000) g;
INSERT INTO remboursements_signales (societe_id, etablissement_id, montant, signale_le, note_le, echec_le)
SELECT 1, 1, 1000, timestamptz '2023-01-01' + g * interval '15 hours', CASE WHEN g % 400 <> 0 THEN timestamptz '2023-01-02' + g * interval '15 hours' END,
       CASE WHEN g % 800 = 0 THEN timestamptz '2023-01-02' + g * interval '15 hours' END FROM generate_series(1, 2000) g;

-- questions du comptable : S1, deux liens (cabinet lié, expert-comptable déclaré)
INSERT INTO questions_pieces (societe_id, cabinet_id, lien_id, suivi_piece_id, etablissement_id, statut, echeance, posee_le)
SELECT 1, CASE WHEN g % 2 = 0 THEN 3 END, 1 + g % 2, g, CASE WHEN g % 4 < 3 THEN 1 ELSE 2 END,
       CASE WHEN g > 4980 THEN 'posee' WHEN g % 3 = 0 THEN 'repondue' ELSE 'close' END, date '2023-01-01' + g / 4, timestamptz '2023-01-01' + g * interval '7 hours'
FROM generate_series(1, 5000) g;
INSERT INTO demandes_personnes (societe_id, etat, echeance_le, etablissement_id, client_id)
SELECT 1, CASE WHEN g > 295 THEN 'recue' ELSE 'faite' END, date '2023-01-15' + g * 4, CASE WHEN g % 3 = 0 THEN NULL ELSE 1 + g % 2 END, CASE WHEN g % 3 = 0 THEN NULL ELSE g END
FROM generate_series(1, 300) g;
INSERT INTO preferences_tableau_de_bord (societe_id, user_id, ecran, reglages)
SELECT u.societe_id, u.id, e, '{"graphiques": ["ventes", "achats"], "periode": "douze_mois"}'::jsonb FROM users u, unnest(ARRAY['societe', 'etablissement']) e;
INSERT INTO regimes_tva_societe (societe_id, regime, date_effet) VALUES (1, 'reel_normal', '2023-01-01'), (1, 'reel_normal', '2025-01-01'), (2, 'franchise_en_base', '2023-01-01');
INSERT INTO reprises_totaux (societe_id, etablissement_id, table_totaux, jour, issue, ecart, created_at)
SELECT 1, 1, (ARRAY['totaux_ventes_jour', 'totaux_encaissements_jour', 'totaux_a_encaisser', 'totaux_stock_jour'])[1 + g % 4], date '2023-02-01' + g * 2,
       CASE WHEN g = 690 THEN 'echec' ELSE 'refaite' END, CASE WHEN g = 690 THEN NULL ELSE 100 + g END, timestamptz '2023-02-02 02:30' + g * interval '2 days'
FROM generate_series(1, 700) g;
-- totaux sans jour : avoirs ouverts, reprise refaite sans jour (tour 2)
INSERT INTO reprises_totaux (societe_id, etablissement_id, table_totaux, jour, issue, ecart, created_at)
SELECT 1, 1, 'totaux_avoirs_ouverts', NULL, 'refaite', 300 + g, timestamptz '2023-02-03 02:40' + g * interval '7 days' FROM generate_series(1, 200) g;
-- S1 : exercices du 1er juillet au 30 juin ; l'exercice en cours, confirmé au 30/06/2027, raccourci au 31/03/2027 par un changement légal
INSERT INTO fins_exercice (societe_id, debut_exercice, fin_exercice, origine, created_at) VALUES
  (1, '2022-07-01', '2023-06-30', 'saisie', '2022-06-15'), (1, '2023-07-01', '2024-06-30', 'proposee_confirmee', '2023-07-01'),
  (1, '2024-07-01', '2025-06-30', 'proposee_confirmee', '2024-07-01'), (1, '2025-07-01', '2026-06-30', 'proposee_confirmee', '2025-07-01'),
  (1, '2026-07-01', '2027-06-30', 'proposee_confirmee', '2026-07-01'), (2, '2026-01-01', '2026-12-31', 'saisie', '2025-12-01');
INSERT INTO fins_exercice (societe_id, debut_exercice, fin_exercice, origine, created_at) VALUES (1, '2026-07-01', '2027-03-31', 'changement_legal', '2026-09-15');

-- Le vendeur 8 de E1 a fermé sa caisse après toutes ses ventes et tous ses encaissements (cas « caisse fermée »)
INSERT INTO clotures_caisse_personnelles (societe_id, etablissement_id, vendeur_id, periode_debut, jusqu_au, cloturee_a)
VALUES (1, 1, 8, '2026-12-22 08:00+00', '2026-12-23 00:00+00', '2026-12-23 00:05+00');
-- Volume des petites tables de la société, pour que leurs index soient choisis : 3 000 autres sociétés
INSERT INTO societes SELECT g, 'entreprise', 'active', 1 + g % 12 FROM generate_series(10, 3009) g;
INSERT INTO etablissements SELECT 100 + g, 10 + g % 3000, 'E' || (100 + g), 'metropole', '{revente}' FROM generate_series(0, 5999) g;
INSERT INTO affectations (societe_id, etablissement_id, user_id, role, vend) SELECT 10 + (g / 2) % 3000, 100 + g / 5, 1000 + g, 'vendeur', true FROM generate_series(0, 29999) g ON CONFLICT DO NOTHING;
INSERT INTO preferences_tableau_de_bord (societe_id, user_id, ecran, reglages) SELECT 10 + g % 3000, 1000 + g, e, '{"periode": "douze_mois"}'::jsonb FROM generate_series(0, 29999) g, unnest(ARRAY['societe', 'etablissement']) e;
INSERT INTO regimes_tva_societe (societe_id, regime, date_effet) SELECT 10 + g % 3000, 'reel_normal', date '2023-01-01' + (g / 3000) * 365 FROM generate_series(0, 8999) g;
INSERT INTO fins_exercice (societe_id, debut_exercice, fin_exercice, origine, created_at) SELECT 10 + g % 3000, (date '2023-01-01' + (g / 3000) * interval '1 year')::date, (date '2024-01-01' + ((g / 3000) + 1) * interval '1 year' - interval '1 day' - interval '1 year')::date, 'proposee_confirmee', timestamptz '2023-01-01' + (g / 3000) * interval '1 year' FROM generate_series(0, 11999) g;
-- reprises des totaux de la société : 3 000 sociétés, cinq reprises chacune ; S1 : place des documents (octets), compte des factures (nombre),
-- lignes à lettrer en échec ; S3 (cabinet) : lignes à lettrer d'un dossier, temps passé (minutes)
INSERT INTO dossiers_cabinet VALUES (1, 3), (2, 3), (3, 2);
INSERT INTO reprises_totaux_societe (societe_id, table_totaux, jour, issue, unite, ecart, created_at)
SELECT 10 + g % 3000, (ARRAY['place_documents', 'totaux_factures_jour', 'lignes_a_lettrer'])[1 + (g / 3000) % 3],
       CASE WHEN (g / 3000) % 3 = 1 THEN date '2025-01-01' + g % 700 END, 'refaite',
       (ARRAY['octets', 'nombre', 'centimes'])[1 + (g / 3000) % 3], 1 + g % 5000, timestamptz '2025-01-02 02:30' + (g % 700) * interval '1 day'
FROM generate_series(0, 14999) g;
INSERT INTO reprises_totaux_societe (societe_id, table_totaux, jour, issue, unite, ecart, created_at) VALUES
  (1, 'place_documents', NULL, 'refaite', 'octets', 2400000, '2026-12-10 02:31'), (1, 'totaux_factures_jour', '2026-12-09', 'refaite', 'nombre', 2, '2026-12-10 02:32'),
  (1, 'lignes_a_lettrer', NULL, 'refaite', 'centimes', 1250, '2026-11-02 02:33'), (1, 'lignes_a_lettrer', NULL, 'echec', 'centimes', NULL, '2026-12-21 02:33');
INSERT INTO reprises_totaux_societe (societe_id, dossier_id, table_totaux, jour, issue, unite, ecart, created_at) VALUES
  (3, 1, 'lignes_a_lettrer', NULL, 'refaite', 'centimes', -800, '2026-12-15 02:34'), (3, NULL, 'totaux_temps_jour', '2026-12-14', 'refaite', 'minutes', 45, '2026-12-15 02:35');
INSERT INTO demandes_personnes (societe_id, etat, echeance_le, etablissement_id, client_id) SELECT 10 + g % 3000, CASE WHEN g % 20 = 0 THEN 'recue' ELSE 'faite' END, date '2023-01-01' + g % 1400, 100 + g % 6000, g FROM generate_series(0, 59999) g;
INSERT INTO demandes_personnes (societe_id, etat, echeance_le, etablissement_id, client_id) SELECT 1, 'faite', date '2023-01-01' + g % 1400, 1 + g % 2, g FROM generate_series(1, 3000) g;

RESET ROLE;
VACUUM ANALYZE;
SET ROLE piliqi_migrations;

-- ===================================================================
-- Partie 3. Sécurité au niveau des lignes : établissement de la session, ou sa société
-- ===================================================================
DO $$
DECLARE
  t text;
  etab text := $q$etablissement_id = ANY (string_to_array(NULLIF(current_setting('piliqi.etablissements_lisibles', true), ''), ',')::bigint[])$q$;
  soc text := $q$societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint$q$;
BEGIN
  FOREACH t IN ARRAY ARRAY['factures', 'paiements', 'totaux_ventes_jour', 'totaux_ventes_taux_jour', 'totaux_produits_jour', 'totaux_clients_jour',
      'totaux_encaissements_jour', 'totaux_a_encaisser', 'totaux_achats_jour', 'totaux_stock_jour', 'totaux_avoirs_ouverts', 'produits', 'fiches_stock', 'devis',
      'clotures_caisse_personnelles', 'clients', 'factures_achat', 'lignes_achat', 'etats_preuve_facture', 'bordereaux_detaxe', 'visas_detaxe',
      'annulations_bordereau_detaxe', 'paiements_en_ligne', 'remboursements_signales', 'reprises_totaux'] LOOP
    EXECUTE format('ALTER TABLE %I ENABLE ROW LEVEL SECURITY', t);
    EXECUTE format('ALTER TABLE %I FORCE ROW LEVEL SECURITY', t);
    EXECUTE format('CREATE POLICY %I ON %I FOR SELECT TO piliqi_app USING (%s)', t || '_lecture', t, etab);
    EXECUTE format('GRANT SELECT ON %I TO piliqi_app', t);
  END LOOP;
  FOREACH t IN ARRAY ARRAY['affectations', 'questions_pieces', 'demandes_personnes', 'preferences_tableau_de_bord', 'regimes_tva_societe', 'fins_exercice', 'reprises_totaux_societe'] LOOP
    EXECUTE format('ALTER TABLE %I ENABLE ROW LEVEL SECURITY', t);
    EXECUTE format('ALTER TABLE %I FORCE ROW LEVEL SECURITY', t);
    EXECUTE format('CREATE POLICY %I ON %I FOR SELECT TO piliqi_app USING (%s)', t || '_lecture', t, soc);
    EXECUTE format('GRANT SELECT ON %I TO piliqi_app', t);
  END LOOP;
  GRANT SELECT ON societes, etablissements, users TO piliqi_app;
END $$;

-- ===================================================================
-- Partie 4. Lectures de chaque bloc, de chaque compteur et de chaque entrée, sous le rôle de PILIQI
-- Contexte : établissement E1 (1), société S1 (1), vendeur 3 ; jour de l'établissement : 2026-12-22.
-- ===================================================================
RESET ROLE;
SET ROLE piliqi_app;
SET piliqi.etablissements_lisibles = '1';
SET piliqi.societe_id = '1';
\set QUIET off
\pset pager off
\echo '=== contrôle de la portée : lignes vues de factures (E1 seul attendu : 250 300)'
SELECT count(*) AS factures_vues FROM factures;
\echo '=== contrôle de la portée : aucune ligne de E2 ni de S2'
SELECT (SELECT count(*) FROM factures WHERE etablissement_id <> 1) AS hors_e1, (SELECT count(*) FROM questions_pieces WHERE societe_id <> 1) AS hors_s1,
       (SELECT count(*) FROM reprises_totaux_societe WHERE societe_id <> 1) AS reprises_hors_s1, (SELECT count(*) FROM fins_exercice WHERE societe_id <> 1) AS fins_hors_s1;

\echo '### B01 Aujourd hui : ventes du jour de toute l equipe (totaux_ventes_jour, unicité)'
EXPLAIN (ANALYZE, BUFFERS, COSTS OFF, TIMING OFF, SUMMARY ON)
SELECT sum(ttc_net), sum(ht_net), sum(nombre_tickets), sum(nombre_factures) FROM totaux_ventes_jour WHERE etablissement_id = 1 AND jour = :aujourdhui;
\echo '### B02 Aujourd hui : ventes du jour d un vendeur (« Mes ventes »)'
EXPLAIN (ANALYZE, BUFFERS, COSTS OFF, TIMING OFF, SUMMARY ON)
SELECT ttc_net, ht_net, nombre_tickets, nombre_factures FROM totaux_ventes_jour WHERE etablissement_id = 1 AND jour = :aujourdhui AND vendeur_id = 3;
\echo '### B03 Aujourd hui : encaissé et remboursé par mode, dépôts (totaux_encaissements_jour)'
EXPLAIN (ANALYZE, BUFFERS, COSTS OFF, TIMING OFF, SUMMARY ON)
SELECT mode, sum(encaisse), sum(rembourse), sum(depots_recus), sum(depots_rendus) FROM totaux_encaissements_jour WHERE etablissement_id = 1 AND jour = :aujourdhui GROUP BY mode;
\echo '### B04 Aujourd hui : encaissé d un vendeur'
EXPLAIN (ANALYZE, BUFFERS, COSTS OFF, TIMING OFF, SUMMARY ON)
SELECT mode, encaisse, rembourse FROM totaux_encaissements_jour WHERE etablissement_id = 1 AND jour = :aujourdhui AND vendeur_id = 3;
\echo '### B05 État des caisses : dernier relevé de chaque vendeur affecté (LATERAL LIMIT 1), puis vente ou encaissement après lui'
EXPLAIN (ANALYZE, BUFFERS, COSTS OFF, TIMING OFF, SUMMARY ON)
SELECT a.user_id, r.jusqu_au,
       EXISTS (SELECT 1 FROM factures f WHERE f.etablissement_id = 1 AND f.cree_par = a.user_id AND f.date_emission > coalesce(r.jusqu_au, '-infinity')) AS vente_apres,
       EXISTS (SELECT 1 FROM paiements p WHERE p.etablissement_id = 1 AND p.cree_par = a.user_id AND p.created_at > coalesce(r.jusqu_au, '-infinity')) AS encaissement_apres
FROM affectations a
LEFT JOIN LATERAL (SELECT c.jusqu_au FROM clotures_caisse_personnelles c WHERE c.etablissement_id = 1 AND c.vendeur_id = a.user_id ORDER BY c.jusqu_au DESC LIMIT 1) r ON true
WHERE a.societe_id = 1 AND a.etablissement_id = 1 AND a.vend;
\echo '### B05b (à éviter) dernier relevé par DISTINCT ON : relit tout l historique'
EXPLAIN (ANALYZE, BUFFERS, COSTS OFF, TIMING OFF, SUMMARY ON)
SELECT DISTINCT ON (vendeur_id) vendeur_id, jusqu_au FROM clotures_caisse_personnelles WHERE etablissement_id = 1 ORDER BY vendeur_id, jusqu_au DESC;
\echo '### B05c Caisse fermée (vendeur 8, relevé après toutes ses ventes), forme de B05 : la condition de date reste un filtre, l EXISTS relit tout l historique du vendeur'
EXPLAIN (ANALYZE, BUFFERS, COSTS OFF, TIMING OFF, SUMMARY ON)
SELECT r.jusqu_au,
       EXISTS (SELECT 1 FROM factures f WHERE f.etablissement_id = 1 AND f.cree_par = 8 AND f.date_emission > coalesce(r.jusqu_au, '-infinity')) AS vente_apres,
       EXISTS (SELECT 1 FROM paiements p WHERE p.etablissement_id = 1 AND p.cree_par = 8 AND p.created_at > coalesce(r.jusqu_au, '-infinity')) AS encaissement_apres
FROM affectations a
LEFT JOIN LATERAL (SELECT c.jusqu_au FROM clotures_caisse_personnelles c WHERE c.etablissement_id = 1 AND c.vendeur_id = a.user_id ORDER BY c.jusqu_au DESC LIMIT 1) r ON true
WHERE a.societe_id = 1 AND a.etablissement_id = 1 AND a.user_id = 8;
\echo '### B05d Caisse fermée, forme retenue : date comparée sans coalesce, cas sans relevé à part'
EXPLAIN (ANALYZE, BUFFERS, COSTS OFF, TIMING OFF, SUMMARY ON)
SELECT a.user_id, r.jusqu_au,
       CASE WHEN r.jusqu_au IS NULL THEN EXISTS (SELECT 1 FROM factures f WHERE f.etablissement_id = 1 AND f.cree_par = a.user_id AND f.date_emission IS NOT NULL)
            ELSE EXISTS (SELECT 1 FROM factures f WHERE f.etablissement_id = 1 AND f.cree_par = a.user_id AND f.date_emission > r.jusqu_au) END AS vente_apres,
       CASE WHEN r.jusqu_au IS NULL THEN EXISTS (SELECT 1 FROM paiements p WHERE p.etablissement_id = 1 AND p.cree_par = a.user_id)
            ELSE EXISTS (SELECT 1 FROM paiements p WHERE p.etablissement_id = 1 AND p.cree_par = a.user_id AND p.created_at > r.jusqu_au) END AS encaissement_apres
FROM affectations a
LEFT JOIN LATERAL (SELECT c.jusqu_au FROM clotures_caisse_personnelles c WHERE c.etablissement_id = 1 AND c.vendeur_id = a.user_id ORDER BY c.jusqu_au DESC LIMIT 1) r ON true
WHERE a.societe_id = 1 AND a.etablissement_id = 1 AND a.vend;
\echo '### B06 CA de la semaine, du mois, de l année et leurs écarts, d une lecture (année précédente comprise)'
EXPLAIN (ANALYZE, BUFFERS, COSTS OFF, TIMING OFF, SUMMARY ON)
SELECT sum(ht_net) FILTER (WHERE jour BETWEEN '2026-12-21' AND '2026-12-22') AS semaine, sum(ht_net) FILTER (WHERE jour BETWEEN '2026-12-14' AND '2026-12-15') AS semaine_prec,
       sum(ht_net) FILTER (WHERE jour BETWEEN '2026-12-01' AND '2026-12-22') AS mois, sum(ht_net) FILTER (WHERE jour BETWEEN '2026-11-01' AND '2026-11-22') AS mois_prec,
       sum(ht_net) FILTER (WHERE jour BETWEEN '2026-01-01' AND '2026-12-22') AS annee, sum(ht_net) FILTER (WHERE jour BETWEEN '2025-01-01' AND '2025-12-22') AS annee_prec
FROM totaux_ventes_jour WHERE etablissement_id = 1 AND jour BETWEEN '2025-01-01' AND :aujourdhui;
\echo '### B07 « Mes ventes » d un vendeur : semaine, mois, année (totaux_ventes_jour_vendeur_idx)'
EXPLAIN (ANALYZE, BUFFERS, COSTS OFF, TIMING OFF, SUMMARY ON)
SELECT sum(ht_net) FILTER (WHERE jour >= '2026-12-01'), sum(ht_net) FILTER (WHERE jour >= '2026-01-01') FROM totaux_ventes_jour WHERE etablissement_id = 1 AND vendeur_id = 3 AND jour BETWEEN '2025-01-01' AND :aujourdhui;
\echo '### B08 Dernières ventes (six) : documents émis seulement (date_emission IS NOT NULL sur factures_liste_idx)'
EXPLAIN (ANALYZE, BUFFERS, COSTS OFF, TIMING OFF, SUMMARY ON)
SELECT uuid, numero, client_nom, date_emission, total_ttc, statut FROM factures WHERE etablissement_id = 1 AND date_emission IS NOT NULL ORDER BY date_emission DESC NULLS FIRST, id DESC LIMIT 6;
\echo '### B08b (à éviter) dernières ventes filtrées par numero IS NOT NULL : parcourt d abord les brouillons'
EXPLAIN (ANALYZE, BUFFERS, COSTS OFF, TIMING OFF, SUMMARY ON)
SELECT uuid, numero FROM factures WHERE etablissement_id = 1 AND numero IS NOT NULL ORDER BY date_emission DESC NULLS FIRST, id DESC LIMIT 6;
\echo '### B09 Dernières ventes d un vendeur (factures_vendeur_idx)'
EXPLAIN (ANALYZE, BUFFERS, COSTS OFF, TIMING OFF, SUMMARY ON)
SELECT uuid, numero, date_emission, total_ttc FROM factures WHERE etablissement_id = 1 AND cree_par = 3 AND date_emission IS NOT NULL ORDER BY date_emission DESC NULLS FIRST, id DESC LIMIT 6;
\echo '### B10 Factures à encaisser : nombre, restant dû, en retard, contre-passé (totaux_a_encaisser par son unicité : relit les lignes soldées)'
EXPLAIN (ANALYZE, BUFFERS, COSTS OFF, TIMING OFF, SUMMARY ON)
SELECT sum(nombre), sum(restant_du), sum(restant_du) FILTER (WHERE jour_echeance < :aujourdhui), sum(dont_contre_passe) FROM totaux_a_encaisser WHERE etablissement_id = 1 AND nature = 'facture';
SET ROLE piliqi_migrations;
CREATE INDEX totaux_a_encaisser_ouverts_idx ON totaux_a_encaisser (etablissement_id, nature, jour_echeance) INCLUDE (vendeur_id, nombre, restant_du, dont_contre_passe) WHERE nombre > 0;
SET ROLE piliqi_app;
\echo '### B10b Factures à encaisser par l index partiel proposé (lignes non soldées seulement)'
EXPLAIN (ANALYZE, BUFFERS, COSTS OFF, TIMING OFF, SUMMARY ON)
SELECT sum(nombre), sum(restant_du), sum(restant_du) FILTER (WHERE jour_echeance < :aujourdhui), sum(dont_contre_passe) FROM totaux_a_encaisser WHERE etablissement_id = 1 AND nature = 'facture' AND nombre > 0;
\echo '### B11 Factures à encaisser d un vendeur (index partiel proposé, vendeur en INCLUDE)'
EXPLAIN (ANALYZE, BUFFERS, COSTS OFF, TIMING OFF, SUMMARY ON)
SELECT sum(nombre), sum(restant_du) FROM totaux_a_encaisser WHERE etablissement_id = 1 AND nature = 'facture' AND nombre > 0 AND vendeur_id = 3;
\echo '### B12 Lignes des factures à encaisser (cinq premières par échéance, factures_a_encaisser_idx)'
EXPLAIN (ANALYZE, BUFFERS, COSTS OFF, TIMING OFF, SUMMARY ON)
SELECT uuid, numero, client_nom, date_echeance, restant_du FROM factures WHERE etablissement_id = 1 AND restant_du > 0 AND numero IS NOT NULL ORDER BY date_echeance, id LIMIT 5;
\echo '### B13 Lignes des factures à encaisser d un vendeur (factures_a_encaisser_idx, filtre sur cree_par)'
EXPLAIN (ANALYZE, BUFFERS, COSTS OFF, TIMING OFF, SUMMARY ON)
SELECT uuid, numero, date_echeance, restant_du FROM factures WHERE etablissement_id = 1 AND restant_du > 0 AND numero IS NOT NULL AND cree_par = 3 ORDER BY date_echeance, id LIMIT 5;
\echo '### B13b Factures à encaisser d un compte sans facture ouverte (14) par factures_a_encaisser_idx : relit toutes les factures ouvertes'
EXPLAIN (ANALYZE, BUFFERS, COSTS OFF, TIMING OFF, SUMMARY ON)
SELECT uuid, numero, date_echeance, restant_du FROM factures WHERE etablissement_id = 1 AND restant_du > 0 AND numero IS NOT NULL AND cree_par = 14 ORDER BY date_echeance, id LIMIT 5;
SET ROLE piliqi_migrations;
CREATE INDEX factures_a_encaisser_vendeur_idx ON factures (etablissement_id, cree_par, date_echeance, id) WHERE restant_du > 0 AND numero IS NOT NULL;
SET ROLE piliqi_app;
\echo '### B13c Même lecture par l index proposé factures_a_encaisser_vendeur_idx'
EXPLAIN (ANALYZE, BUFFERS, COSTS OFF, TIMING OFF, SUMMARY ON)
SELECT uuid, numero, date_echeance, restant_du FROM factures WHERE etablissement_id = 1 AND restant_du > 0 AND numero IS NOT NULL AND cree_par = 14 ORDER BY date_echeance, id LIMIT 5;
\echo '### B13d Lignes à encaisser du vendeur 3 par l index proposé'
EXPLAIN (ANALYZE, BUFFERS, COSTS OFF, TIMING OFF, SUMMARY ON)
SELECT uuid, numero, date_echeance, restant_du FROM factures WHERE etablissement_id = 1 AND restant_du > 0 AND numero IS NOT NULL AND cree_par = 3 ORDER BY date_echeance, id LIMIT 5;
\echo '### B14 Retenues à encaisser, part échue (E5, établissement « Chantiers »)'
SET piliqi.etablissements_lisibles = '5'; SET piliqi.societe_id = '2';
EXPLAIN (ANALYZE, BUFFERS, COSTS OFF, TIMING OFF, SUMMARY ON)
SELECT sum(restant_du), sum(restant_du) FILTER (WHERE jour_echeance <= :aujourdhui) FROM totaux_a_encaisser WHERE etablissement_id = 5 AND nature = 'retenue' AND nombre > 0;
SET piliqi.etablissements_lisibles = '1'; SET piliqi.societe_id = '1';
\echo '### B15 Stock à surveiller : valeur du stock (dernière ligne au plus tard ce jour)'
EXPLAIN (ANALYZE, BUFFERS, COSTS OFF, TIMING OFF, SUMMARY ON)
SELECT valeur FROM totaux_stock_jour WHERE etablissement_id = 1 AND jour <= :aujourdhui ORDER BY jour DESC LIMIT 1;
\echo '### B16 Stock à surveiller : sous le seuil et en rupture, comptés (produits_stock_a_surveiller_idx ; la requête répète le prédicat)'
EXPLAIN (ANALYZE, BUFFERS, COSTS OFF, TIMING OFF, SUMMARY ON)
SELECT count(*) AS sous_le_seuil, count(*) FILTER (WHERE stock_quantite < 0) AS en_rupture FROM produits
WHERE etablissement_id = 1 AND suivi_stock AND deleted_at IS NULL AND stock_quantite <= seuil_alerte;
\echo '### B16b (à éviter) en rupture sans répéter le prédicat : l index partiel ne sert pas'
EXPLAIN (ANALYZE, BUFFERS, COSTS OFF, TIMING OFF, SUMMARY ON)
SELECT count(*) FROM produits WHERE etablissement_id = 1 AND suivi_stock AND deleted_at IS NULL AND stock_quantite < 0;
\echo '### B17 Stock à surveiller : liste (cinq produits les plus bas)'
EXPLAIN (ANALYZE, BUFFERS, COSTS OFF, TIMING OFF, SUMMARY ON)
SELECT id, nom, reference, stock_quantite, seuil_alerte FROM produits WHERE etablissement_id = 1 AND suivi_stock AND deleted_at IS NULL AND stock_quantite <= seuil_alerte ORDER BY stock_quantite, id LIMIT 5;
\echo '### B18 Avoirs non utilisés : nombre et montant (unicité : relit les bons soldés)'
EXPLAIN (ANALYZE, BUFFERS, COSTS OFF, TIMING OFF, SUMMARY ON)
SELECT sum(nombre), sum(montant_restant) FROM totaux_avoirs_ouverts WHERE etablissement_id = 1;
SET ROLE piliqi_migrations;
CREATE INDEX totaux_avoirs_ouverts_restants_idx ON totaux_avoirs_ouverts (etablissement_id) INCLUDE (nombre, montant_restant) WHERE montant_restant > 0;
SET ROLE piliqi_app;
\echo '### B18b Avoirs non utilisés par l index partiel proposé'
EXPLAIN (ANALYZE, BUFFERS, COSTS OFF, TIMING OFF, SUMMARY ON)
SELECT sum(nombre), sum(montant_restant) FROM totaux_avoirs_ouverts WHERE etablissement_id = 1 AND montant_restant > 0;
\echo '### B19 En-tête : établissement, société, régime de TVA au jour'
EXPLAIN (ANALYZE, BUFFERS, COSTS OFF, TIMING OFF, SUMMARY ON)
SELECT e.nom, e.territoire, e.activites, s.etat, s.type,
       (SELECT r.regime FROM regimes_tva_societe r WHERE r.societe_id = 1 AND r.date_effet <= :aujourdhui ORDER BY r.date_effet DESC, r.created_at DESC LIMIT 1) AS regime
FROM etablissements e JOIN societes s ON s.id = e.societe_id WHERE e.id = 1;
\echo '### B20 Préférences du compte pour cet écran (unicité societe_id, user_id, ecran)'
EXPLAIN (ANALYZE, BUFFERS, COSTS OFF, TIMING OFF, SUMMARY ON)
SELECT reglages FROM preferences_tableau_de_bord WHERE societe_id = 1 AND user_id = 13 AND ecran = 'etablissement';
\echo '### B21 (à éviter) Fin de l exercice en cours et précédent par les deux dernières lignes : après un changement légal, les deux décrivent le même exercice'
SELECT debut_exercice, fin_exercice, origine FROM fins_exercice WHERE societe_id = 1 ORDER BY created_at DESC LIMIT 2;
\echo '### B21b Exercice en cours et précédent : la ligne la plus récente de chacun des deux derniers exercices (DISTINCT ON debut_exercice)'
SELECT DISTINCT ON (debut_exercice) debut_exercice, fin_exercice, origine FROM fins_exercice WHERE societe_id = 1 ORDER BY debut_exercice DESC, created_at DESC LIMIT 2;
EXPLAIN (ANALYZE, BUFFERS, COSTS OFF, TIMING OFF, SUMMARY ON)
SELECT DISTINCT ON (debut_exercice) debut_exercice, fin_exercice FROM fins_exercice WHERE societe_id = 1 ORDER BY debut_exercice DESC, created_at DESC LIMIT 2;
\echo '### B22 Message de 30 jours et « Contrôle échoué » : dernière reprise de chaque table de la page (table proposée reprises_totaux)'
EXPLAIN (ANALYZE, BUFFERS, COSTS OFF, TIMING OFF, SUMMARY ON)
SELECT t.nom, r.issue, r.ecart, r.created_at FROM unnest(ARRAY['totaux_ventes_jour', 'totaux_encaissements_jour', 'totaux_a_encaisser', 'totaux_stock_jour', 'totaux_avoirs_ouverts']) AS t(nom)
LEFT JOIN LATERAL (SELECT issue, ecart, created_at FROM reprises_totaux WHERE etablissement_id = 1 AND table_totaux = t.nom ORDER BY created_at DESC LIMIT 1) r ON true;
\echo '### B22c Message de 30 jours : écarts refaits des 30 derniers jours de chaque table de la page, par le même index (somme par unité, date la plus récente)'
EXPLAIN (ANALYZE, BUFFERS, COSTS OFF, TIMING OFF, SUMMARY ON)
SELECT t.nom, r.unite, sum(r.ecart), max(r.created_at) FROM unnest(ARRAY['totaux_ventes_jour', 'totaux_encaissements_jour', 'totaux_a_encaisser', 'totaux_stock_jour', 'totaux_avoirs_ouverts']) AS t(nom)
JOIN LATERAL (SELECT unite, ecart, created_at FROM reprises_totaux WHERE etablissement_id = 1 AND table_totaux = t.nom AND created_at >= timestamptz '2026-11-22 00:00 Europe/Paris' AND issue = 'refaite') r ON true
GROUP BY t.nom, r.unite;
\echo '### B22b Page de la société (« Abonnement », lettrage) : dernière reprise de chaque table de la société (table proposée reprises_totaux_societe)'
EXPLAIN (ANALYZE, BUFFERS, COSTS OFF, TIMING OFF, SUMMARY ON)
SELECT t.nom, r.issue, r.unite, r.ecart, r.created_at FROM unnest(ARRAY['place_documents', 'totaux_factures_jour', 'lignes_a_lettrer']) AS t(nom)
LEFT JOIN LATERAL (SELECT issue, unite, ecart, created_at FROM reprises_totaux_societe WHERE societe_id = 1 AND table_totaux = t.nom ORDER BY created_at DESC LIMIT 1) r ON true;
SELECT t.nom, r.issue, r.unite, r.ecart, r.created_at FROM unnest(ARRAY['place_documents', 'totaux_factures_jour', 'lignes_a_lettrer']) AS t(nom)
LEFT JOIN LATERAL (SELECT issue, unite, ecart, created_at FROM reprises_totaux_societe WHERE societe_id = 1 AND table_totaux = t.nom ORDER BY created_at DESC LIMIT 1) r ON true;

\echo '### G01 Ouverture des graphiques : ventes par mois sur toutes les périodes du menu et l année précédente (depuis le 1er janvier 2024 : année précédente comparée à la sienne, tableau-de-bord.md:75)'
EXPLAIN (ANALYZE, BUFFERS, COSTS OFF, TIMING OFF, SUMMARY ON)
SELECT date_trunc('month', jour) AS mois, extract(isodow FROM jour) AS jour_semaine, sum(ht_net), sum(ttc_net), sum(nombre_tickets + nombre_factures), sum(ht_avoirs),
       sum(ht_particuliers), sum(ht_professionnels), sum(ht_articles), sum(ht_services), sum(ht_articles_suivis - cout_sortie_articles_suivis)
FROM totaux_ventes_jour WHERE etablissement_id = 1 AND jour BETWEEN '2024-01-01' AND :aujourdhui GROUP BY 1, 2;
\echo '### G02 Par taux'
EXPLAIN (ANALYZE, BUFFERS, COSTS OFF, TIMING OFF, SUMMARY ON)
SELECT date_trunc('month', jour), taux_tva, nature, sum(base_ht), sum(tva) FROM totaux_ventes_taux_jour WHERE etablissement_id = 1 AND jour BETWEEN '2024-01-01' AND :aujourdhui GROUP BY 1, 2, 3;
\echo '### G03 Encaissements par mode, remboursements à part'
EXPLAIN (ANALYZE, BUFFERS, COSTS OFF, TIMING OFF, SUMMARY ON)
SELECT date_trunc('month', jour), mode, sum(encaisse), sum(rembourse) FROM totaux_encaissements_jour WHERE etablissement_id = 1 AND jour BETWEEN '2024-01-01' AND :aujourdhui GROUP BY 1, 2;
\echo '### G04 Achats et meilleurs fournisseurs'
EXPLAIN (ANALYZE, BUFFERS, COSTS OFF, TIMING OFF, SUMMARY ON)
SELECT date_trunc('month', jour), fournisseur_id, sum(ht), sum(tva_deductible) FROM totaux_achats_jour WHERE etablissement_id = 1 AND jour BETWEEN '2024-01-01' AND :aujourdhui GROUP BY 1, 2;
\echo '### G05 Meilleurs produits (par mois et produit, pour chaque période du menu)'
EXPLAIN (ANALYZE, BUFFERS, COSTS OFF, TIMING OFF, SUMMARY ON)
SELECT date_trunc('month', jour), produit_id, sum(quantite), sum(ht), sum(cout_sortie) FROM totaux_produits_jour WHERE etablissement_id = 1 AND jour BETWEEN '2024-01-01' AND :aujourdhui GROUP BY 1, 2;
\echo '### G06 Meilleurs clients'
EXPLAIN (ANALYZE, BUFFERS, COSTS OFF, TIMING OFF, SUMMARY ON)
SELECT date_trunc('month', jour), client_id, sum(ht_net) FROM totaux_clients_jour WHERE etablissement_id = 1 AND jour BETWEEN '2024-01-01' AND :aujourdhui GROUP BY 1, 2;
\echo '### G07 Valeur du stock : dernière ligne avant la période, puis lignes de la période'
EXPLAIN (ANALYZE, BUFFERS, COSTS OFF, TIMING OFF, SUMMARY ON)
(SELECT jour, valeur FROM totaux_stock_jour WHERE etablissement_id = 1 AND jour < '2024-01-01' ORDER BY jour DESC LIMIT 1)
UNION ALL (SELECT jour, valeur FROM totaux_stock_jour WHERE etablissement_id = 1 AND jour BETWEEN '2024-01-01' AND :aujourdhui);
\echo '### G08 Factures à encaisser par ancienneté (index partiel proposé)'
EXPLAIN (ANALYZE, BUFFERS, COSTS OFF, TIMING OFF, SUMMARY ON)
SELECT width_bucket(:aujourdhui::date - jour_echeance, ARRAY[0, 30, 60, 90]), sum(restant_du) FROM totaux_a_encaisser WHERE etablissement_id = 1 AND nature = 'facture' AND nombre > 0 GROUP BY 1;
\echo '### G09 Écart des prix d achat sur 12 mois : achats validés de la période puis leurs lignes'
EXPLAIN (ANALYZE, BUFFERS, COSTS OFF, TIMING OFF, SUMMARY ON)
SELECT l.produit_id, f.date_validation, l.quantite, l.montant_ht, f.escompte_pourcentage
FROM factures_achat f JOIN lignes_achat l ON l.etablissement_id = f.etablissement_id AND l.facture_achat_id = f.id
WHERE f.etablissement_id = 1 AND f.statut = 'validee' AND f.date_validation >= timestamptz '2025-12-01 00:00 Europe/Paris' AND f.date_validation < timestamptz '2026-12-23 00:00 Europe/Paris'
  AND l.etablissement_id = 1 AND l.produit_id IS NOT NULL;

\echo '### G05b Meilleurs produits : dix premiers de chaque période du menu et de sa comparaison (tableau-de-bord.md:75), calculés par la base'
EXPLAIN (ANALYZE, BUFFERS, COSTS OFF, TIMING OFF, SUMMARY ON)
WITH periodes (nom, debut, fin) AS (VALUES
  ('douze_mois', date '2025-12-23', date '2026-12-22'), ('douze_mois_n1', date '2024-12-23', date '2025-12-22'),
  ('annee', date '2026-01-01', date '2026-12-22'), ('annee_n1', date '2025-01-01', date '2025-12-22'),
  ('annee_prec', date '2025-01-01', date '2025-12-31'), ('annee_prec_n1', date '2024-01-01', date '2024-12-31'),
  ('exercice', date '2026-07-01', date '2026-12-22'), ('exercice_n1', date '2025-07-01', date '2025-12-22'),
  ('exercice_prec', date '2025-07-01', date '2026-06-30'), ('exercice_prec_n1', date '2024-07-01', date '2025-06-30')),
par_produit AS (
  SELECT p.nom, t.produit_id, sum(t.ht) AS ht, sum(t.quantite) AS quantite, sum(t.ht - t.cout_sortie) AS marge
  FROM totaux_produits_jour t JOIN periodes p ON t.jour BETWEEN p.debut AND p.fin
  WHERE t.etablissement_id = 1 AND t.jour BETWEEN '2024-01-01' AND :aujourdhui GROUP BY p.nom, t.produit_id)
SELECT nom, produit_id, ht, quantite, marge FROM (SELECT *, row_number() OVER (PARTITION BY nom ORDER BY ht DESC, produit_id) AS rang FROM par_produit) x WHERE rang <= 10;
\echo '### G05c Meilleurs produits : une seule lecture découpée en tranches disjointes aux bornes des périodes, puis dix premiers par période'
EXPLAIN (ANALYZE, BUFFERS, COSTS OFF, TIMING OFF, SUMMARY ON)
WITH tranches AS (
  SELECT produit_id,
         CASE WHEN jour < '2024-07-01' THEN 1 WHEN jour < '2024-12-23' THEN 2 WHEN jour < '2025-01-01' THEN 3 WHEN jour < '2025-07-01' THEN 4
              WHEN jour < '2025-12-23' THEN 5 WHEN jour < '2026-01-01' THEN 6 WHEN jour < '2026-07-01' THEN 7 ELSE 8 END AS tranche,
         sum(ht) AS ht, sum(quantite) AS quantite, sum(ht - cout_sortie) AS marge
  FROM totaux_produits_jour WHERE etablissement_id = 1 AND jour BETWEEN '2024-01-01' AND :aujourdhui GROUP BY 1, 2),
periodes (nom, tranches) AS (VALUES ('douze_mois', ARRAY[6, 7, 8]), ('douze_mois_n1', ARRAY[3, 4, 5]), ('annee', ARRAY[7, 8]), ('annee_n1', ARRAY[4, 5]),
  ('annee_prec', ARRAY[4, 5, 6]), ('annee_prec_n1', ARRAY[1, 2, 3]), ('exercice', ARRAY[8]), ('exercice_n1', ARRAY[5]),
  ('exercice_prec', ARRAY[5, 6, 7]), ('exercice_prec_n1', ARRAY[2, 3, 4])),
periode_tranche AS (SELECT nom, unnest(tranches) AS tranche FROM periodes),
par_produit AS (SELECT p.nom, t.produit_id, sum(t.ht) AS ht, sum(t.quantite) AS quantite, sum(t.marge) AS marge FROM tranches t JOIN periode_tranche p ON p.tranche = t.tranche GROUP BY 1, 2)
SELECT nom, produit_id, ht, quantite, marge FROM (SELECT *, row_number() OVER (PARTITION BY nom ORDER BY ht DESC, produit_id) AS rang FROM par_produit) x WHERE rang <= 10;
\echo '### G09b Écart des prix d achat : les achats validés de la période, puis leurs seules lignes par la clé (facture_achat_id = ANY)'
EXPLAIN (ANALYZE, BUFFERS, COSTS OFF, TIMING OFF, SUMMARY ON)
SELECT l.facture_achat_id, l.produit_id, l.quantite, l.montant_ht FROM lignes_achat l
WHERE l.etablissement_id = 1 AND l.produit_id IS NOT NULL
  AND l.facture_achat_id = ANY (ARRAY(SELECT f.id FROM factures_achat f WHERE f.etablissement_id = 1 AND f.statut = 'validee'
      AND f.date_validation >= timestamptz '2025-12-01 00:00 Europe/Paris' AND f.date_validation < timestamptz '2026-12-23 00:00 Europe/Paris'));
\echo '### G09c Écart des prix d achat d un mois (le mois choisi) par la même forme'
EXPLAIN (ANALYZE, BUFFERS, COSTS OFF, TIMING OFF, SUMMARY ON)
SELECT l.facture_achat_id, l.produit_id, l.quantite, l.montant_ht FROM lignes_achat l
WHERE l.etablissement_id = 1 AND l.produit_id IS NOT NULL
  AND l.facture_achat_id = ANY (ARRAY(SELECT f.id FROM factures_achat f WHERE f.etablissement_id = 1 AND f.statut = 'validee'
      AND f.date_validation >= timestamptz '2026-12-01 00:00 Europe/Paris' AND f.date_validation < timestamptz '2026-12-23 00:00 Europe/Paris'));
\echo '### B11c Index de totaux_a_encaisser avec le vendeur dans la clé (saut de PostgreSQL 18 pour l établissement entier)'
SET ROLE piliqi_migrations;
DROP INDEX totaux_a_encaisser_ouverts_idx;
CREATE INDEX totaux_a_encaisser_ouverts_idx ON totaux_a_encaisser (etablissement_id, nature, vendeur_id, jour_echeance) INCLUDE (nombre, restant_du, dont_contre_passe) WHERE nombre > 0;
SET ROLE piliqi_app;
EXPLAIN (ANALYZE, BUFFERS, COSTS OFF, TIMING OFF, SUMMARY ON)
SELECT sum(nombre), sum(restant_du) FROM totaux_a_encaisser WHERE etablissement_id = 1 AND nature = 'facture' AND nombre > 0 AND vendeur_id = 3;
\echo '### B10c Établissement entier, même index'
EXPLAIN (ANALYZE, BUFFERS, COSTS OFF, TIMING OFF, SUMMARY ON)
SELECT sum(nombre), sum(restant_du), sum(restant_du) FILTER (WHERE jour_echeance < :aujourdhui), sum(dont_contre_passe) FROM totaux_a_encaisser WHERE etablissement_id = 1 AND nature = 'facture' AND nombre > 0;
\echo '### F01 À faire : factures en retard de paiement (index partiel proposé de totaux_a_encaisser)'
EXPLAIN (ANALYZE, BUFFERS, COSTS OFF, TIMING OFF, SUMMARY ON)
SELECT sum(nombre), sum(restant_du) FROM totaux_a_encaisser WHERE etablissement_id = 1 AND nature = 'facture' AND nombre > 0 AND jour_echeance < :aujourdhui;
\echo '### F02 À faire : brouillons de facture de l établissement (factures_brouillons_idx), compte et les deux plus récents'
EXPLAIN (ANALYZE, BUFFERS, COSTS OFF, TIMING OFF, SUMMARY ON)
SELECT count(*) FROM factures WHERE etablissement_id = 1 AND statut = 'brouillon';
EXPLAIN (ANALYZE, BUFFERS, COSTS OFF, TIMING OFF, SUMMARY ON)
SELECT uuid, created_at FROM factures WHERE etablissement_id = 1 AND statut = 'brouillon' ORDER BY created_at DESC, id DESC LIMIT 2;
\echo '### F03 À faire : brouillons de facture d un vendeur (factures_brouillons_vendeur_idx)'
EXPLAIN (ANALYZE, BUFFERS, COSTS OFF, TIMING OFF, SUMMARY ON)
SELECT count(*) FROM factures WHERE etablissement_id = 1 AND statut = 'brouillon' AND cree_par = 3;
\echo '### F04 À faire : devis brouillons, envoyés à 7 jours de leur fin, acceptés (devis_a_suivre_idx proposé)'
EXPLAIN (ANALYZE, BUFFERS, COSTS OFF, TIMING OFF, SUMMARY ON)
SELECT statut, count(*) FROM devis WHERE etablissement_id = 1 AND deleted_at IS NULL
  AND (statut IN ('brouillon', 'accepte') OR (statut = 'envoye' AND date_validite <= :aujourdhui::date + 7)) GROUP BY statut;
\echo '### F05 À faire : brouillons de facture d achat (factures_achat_brouillons_idx proposé) et achats sans pièce (cahier/2)'
EXPLAIN (ANALYZE, BUFFERS, COSTS OFF, TIMING OFF, SUMMARY ON)
SELECT count(*) FROM factures_achat WHERE etablissement_id = 1 AND statut = 'brouillon';
EXPLAIN (ANALYZE, BUFFERS, COSTS OFF, TIMING OFF, SUMMARY ON)
SELECT count(*), min(date_facture) FROM factures_achat WHERE etablissement_id = 1 AND piece_manquante;
\echo '### F06 À faire : fiches de stock en brouillon, dons sans attestation, dernier inventaire complet, première entrée en stock'
EXPLAIN (ANALYZE, BUFFERS, COSTS OFF, TIMING OFF, SUMMARY ON)
SELECT (SELECT count(*) FROM fiches_stock WHERE etablissement_id = 1 AND statut = 'brouillon') AS brouillons,
       (SELECT count(*) FROM fiches_stock WHERE etablissement_id = 1 AND motif_casse = 'don' AND attestation_recue_le IS NULL AND statut = 'validee') AS dons,
       (SELECT valide_le FROM fiches_stock WHERE etablissement_id = 1 AND nature = 'comptage' AND statut = 'validee' AND complet ORDER BY valide_le DESC LIMIT 1) AS dernier_inventaire,
       (SELECT jour FROM totaux_stock_jour WHERE etablissement_id = 1 ORDER BY jour LIMIT 1) AS premiere_entree;
\echo '### F07 À faire : modèle répété, taxe de séjour, attestation, dépôt de garantie, dépôt-vente, opposition : aucune table (non essayé)'
\echo '### F08 À faire : questions du comptable du panneau (index de vitesse-et-tables-de-totaux.md:45, lien en deuxième colonne)'
EXPLAIN (ANALYZE, BUFFERS, COSTS OFF, TIMING OFF, SUMMARY ON)
SELECT count(*), min(echeance) FROM questions_pieces WHERE societe_id = 1 AND etablissement_id = 1 AND statut = 'posee';
SET ROLE piliqi_migrations;
DROP INDEX questions_pieces_etablissement_idx;
SET ROLE piliqi_app;
\echo '### F08b Même lecture avec le seul index de vitesse-et-tables-de-totaux.md:45 (lien_id au milieu)'
EXPLAIN (ANALYZE, BUFFERS, COSTS OFF, TIMING OFF, SUMMARY ON)
SELECT count(*), min(echeance) FROM questions_pieces WHERE societe_id = 1 AND etablissement_id = 1 AND statut = 'posee';
\echo '### F09 À faire et N7.5 : preuves à fournir ou incomplètes, à régulariser (etats_preuve_facture proposée)'
EXPLAIN (ANALYZE, BUFFERS, COSTS OFF, TIMING OFF, SUMMARY ON)
SELECT etat, count(*), count(*) FILTER (WHERE echeance < :aujourdhui) AS a_regulariser, min(echeance) FROM etats_preuve_facture WHERE etablissement_id = 1 AND etat IN ('a_fournir', 'incomplete') GROUP BY etat;
\echo '### F10 À faire et N7.5 : bordereaux dont le visa approche (bordereaux_detaxe_a_viser_idx, sans visa ni annulation)'
EXPLAIN (ANALYZE, BUFFERS, COSTS OFF, TIMING OFF, SUMMARY ON)
SELECT b.uuid, b.numero, b.visa_au_plus_tard_le FROM bordereaux_detaxe b
WHERE b.etablissement_id = 1 AND b.visa_au_plus_tard_le BETWEEN :aujourdhui AND :aujourdhui::date + 30
  AND NOT EXISTS (SELECT 1 FROM visas_detaxe v WHERE v.etablissement_id = 1 AND v.bordereau_detaxe_id = b.id)
  AND NOT EXISTS (SELECT 1 FROM annulations_bordereau_detaxe a WHERE a.etablissement_id = 1 AND a.bordereau_detaxe_id = b.id);
\echo '### F11 À faire : factures émises rejetées, refusées ou non transmises (factures.etat_transmission, factures_tri_transmission_idx)'
EXPLAIN (ANALYZE, BUFFERS, COSTS OFF, TIMING OFF, SUMMARY ON)
SELECT etat_transmission, count(*) FROM factures WHERE etablissement_id = 1 AND etat_transmission IN ('rejetee', 'refusee', 'non_transmise') GROUP BY etat_transmission;
\echo '### F12 À faire : paiement par lien : contestations, remboursements à noter ou en échec, trop-perçus'
EXPLAIN (ANALYZE, BUFFERS, COSTS OFF, TIMING OFF, SUMMARY ON)
SELECT (SELECT count(*) FROM paiements_en_ligne WHERE etablissement_id = 1 AND statut = 'conteste') AS contestations,
       (SELECT count(*) FROM remboursements_signales WHERE etablissement_id = 1 AND note_le IS NULL) AS a_noter,
       (SELECT count(*) FROM remboursements_signales WHERE etablissement_id = 1 AND note_le IS NULL AND echec_le IS NOT NULL) AS en_echec,
       (SELECT count(*) FROM factures WHERE etablissement_id = 1 AND restant_du < 0) AS trop_percus;
\echo '### F13 À faire du responsable : demandes ouvertes notées depuis une fiche de l établissement (demandes_personnes_etablissement_idx)'
EXPLAIN (ANALYZE, BUFFERS, COSTS OFF, TIMING OFF, SUMMARY ON)
SELECT uuid, etat, echeance_le FROM demandes_personnes WHERE societe_id = 1 AND etablissement_id = 1 AND etat IN ('transmise', 'recue', 'prolongee');
SET ROLE piliqi_migrations;
CREATE INDEX demandes_personnes_ouvertes_etablissement_idx ON demandes_personnes (societe_id, etablissement_id, echeance_le) WHERE etat IN ('transmise', 'recue', 'prolongee');
SET ROLE piliqi_app;
\echo '### F13b Même lecture par l index partiel proposé (demandes ouvertes, établissement en clé)'
EXPLAIN (ANALYZE, BUFFERS, COSTS OFF, TIMING OFF, SUMMARY ON)
SELECT uuid, etat, echeance_le FROM demandes_personnes WHERE societe_id = 1 AND etablissement_id = 1 AND etat IN ('transmise', 'recue', 'prolongee');
\echo '### F14 À faire et N4.6 : fiches de particuliers à anonymiser (inactives depuis 3 ans), compte et page de 50'
EXPLAIN (ANALYZE, BUFFERS, COSTS OFF, TIMING OFF, SUMMARY ON)
SELECT count(*) FROM clients WHERE etablissement_id = 1 AND type_client = 'particulier' AND anonymise_le IS NULL AND derniere_activite_le < timestamptz '2023-12-22 00:00 Europe/Paris';
EXPLAIN (ANALYZE, BUFFERS, COSTS OFF, TIMING OFF, SUMMARY ON)
SELECT c.uuid, c.nom, c.derniere_activite_le, (SELECT count(*) FROM factures f WHERE f.etablissement_id = 1 AND f.client_id = c.id) AS documents
FROM clients c WHERE c.etablissement_id = 1 AND c.type_client = 'particulier' AND c.anonymise_le IS NULL AND c.derniere_activite_le < timestamptz '2023-12-22 00:00 Europe/Paris'
ORDER BY c.derniere_activite_le, c.id LIMIT 50;
\echo '### F15 À faire : anonymisation devenue possible (colonne proposée anonymisation_refusee_le), sans facture due'
EXPLAIN (ANALYZE, BUFFERS, COSTS OFF, TIMING OFF, SUMMARY ON)
SELECT c.uuid, c.nom FROM clients c WHERE c.etablissement_id = 1 AND c.anonymisation_refusee_le IS NOT NULL AND c.anonymise_le IS NULL
  AND NOT EXISTS (SELECT 1 FROM factures f WHERE f.etablissement_id = 1 AND f.client_id = c.id AND (f.restant_du > 0 OR f.statut = 'brouillon'))
  AND NOT EXISTS (SELECT 1 FROM devis d WHERE d.etablissement_id = 1 AND d.client_id = c.id AND d.statut IN ('brouillon', 'envoye'));
\echo '### F16 À faire : régime de TVA à choisir (aucune ligne de la société)'
EXPLAIN (ANALYZE, BUFFERS, COSTS OFF, TIMING OFF, SUMMARY ON)
SELECT NOT EXISTS (SELECT 1 FROM regimes_tva_societe WHERE societe_id = 1) AS a_choisir;
\echo '### N15.5 Questions de votre comptable : liste des questions ouvertes du panneau (seul l index de vitesse-et-tables-de-totaux.md:45)'
EXPLAIN (ANALYZE, BUFFERS, COSTS OFF, TIMING OFF, SUMMARY ON)
SELECT uuid, suivi_piece_id, echeance, posee_le FROM questions_pieces WHERE societe_id = 1 AND etablissement_id = 1 AND statut = 'posee' ORDER BY echeance NULLS LAST, id LIMIT 25;

-- ===================================================================
-- Partie 4 bis (reprise de l'essai). F15 : fiches dont l'anonymisation a été refusée et qui ont beaucoup de factures payées,
-- avec puis sans les deux index proposés par client (un devis en cours, une facture due ou un brouillon).
-- ===================================================================
RESET ROLE;
-- les vingt fiches de E1 qui ont le plus de factures : factures toutes réglées, anonymisation refusée
CREATE TEMP TABLE f15_clients AS
  SELECT f.client_id AS id FROM factures f JOIN clients c ON c.etablissement_id = 1 AND c.id = f.client_id
  WHERE f.etablissement_id = 1 GROUP BY f.client_id ORDER BY count(*) DESC LIMIT 20;
UPDATE factures SET restant_du = 0, statut = 'payee'
WHERE etablissement_id = 1 AND client_id IN (SELECT id FROM f15_clients) AND (restant_du > 0 OR statut = 'brouillon');
UPDATE clients SET anonymisation_refusee_le = timestamptz '2026-06-01', anonymise_le = NULL
WHERE etablissement_id = 1 AND id IN (SELECT id FROM f15_clients);
INSERT INTO devis (etablissement_id, client_id, numero, statut, date_validite)
SELECT 1, c.id, 'DEV-R' || c.id || '-' || k, CASE WHEN k = 0 AND c.id % 2 = 0 THEN 'envoye' ELSE 'refuse' END, date '2027-01-15'
FROM clients c, generate_series(0, 4) k WHERE c.etablissement_id = 1 AND c.anonymisation_refusee_le = timestamptz '2026-06-01';
ANALYZE clients; ANALYZE devis; ANALYZE factures;
SET ROLE piliqi_app;
SET piliqi.etablissements_lisibles = '1';
SET piliqi.societe_id = '1';
\echo '=== F15 : fiches refusées et leurs factures'
SELECT count(DISTINCT c.id) AS fiches_refusees, count(f.id) AS leurs_factures FROM clients c LEFT JOIN factures f ON f.etablissement_id = 1 AND f.client_id = c.id
WHERE c.etablissement_id = 1 AND c.anonymisation_refusee_le IS NOT NULL AND c.anonymise_le IS NULL;
\echo '### F15c Anonymisation devenue possible, sans index par client (forme de F15, fiches qui ont beaucoup de factures payées)'
EXPLAIN (ANALYZE, BUFFERS, COSTS OFF, TIMING OFF, SUMMARY ON)
SELECT c.uuid, c.nom FROM clients c WHERE c.etablissement_id = 1 AND c.anonymisation_refusee_le IS NOT NULL AND c.anonymise_le IS NULL
  AND NOT EXISTS (SELECT 1 FROM factures f WHERE f.etablissement_id = 1 AND f.client_id = c.id AND (f.restant_du > 0 OR f.statut = 'brouillon'))
  AND NOT EXISTS (SELECT 1 FROM devis d WHERE d.etablissement_id = 1 AND d.client_id = c.id AND d.statut IN ('brouillon', 'envoye'));
SET ROLE piliqi_migrations;
CREATE INDEX devis_client_en_cours_idx ON devis (etablissement_id, client_id) WHERE statut IN ('brouillon', 'envoye'); -- proposé
CREATE INDEX factures_client_ouvertes_idx ON factures (etablissement_id, client_id) WHERE restant_du > 0 OR statut = 'brouillon'; -- proposé
RESET ROLE;
ANALYZE devis; ANALYZE factures;
SET ROLE piliqi_app;
\echo '### F15b Anonymisation devenue possible, par les index proposés devis_client_en_cours_idx et factures_client_ouvertes_idx'
EXPLAIN (ANALYZE, BUFFERS, COSTS OFF, TIMING OFF, SUMMARY ON)
SELECT c.uuid, c.nom FROM clients c WHERE c.etablissement_id = 1 AND c.anonymisation_refusee_le IS NOT NULL AND c.anonymise_le IS NULL
  AND NOT EXISTS (SELECT 1 FROM factures f WHERE f.etablissement_id = 1 AND f.client_id = c.id AND (f.restant_du > 0 OR f.statut = 'brouillon'))
  AND NOT EXISTS (SELECT 1 FROM devis d WHERE d.etablissement_id = 1 AND d.client_id = c.id AND d.statut IN ('brouillon', 'envoye'));
\echo '### F15d Anonymisation devenue possible : facture ouverte et devis en cours cherchés pour chaque fiche (LATERAL LIMIT 1, mêmes index)'
EXPLAIN (ANALYZE, BUFFERS, COSTS OFF, TIMING OFF, SUMMARY ON)
SELECT c.uuid, c.nom FROM clients c
LEFT JOIN LATERAL (SELECT true AS ouverte FROM factures f WHERE f.etablissement_id = 1 AND f.client_id = c.id AND (f.restant_du > 0 OR f.statut = 'brouillon') LIMIT 1) f ON true
LEFT JOIN LATERAL (SELECT true AS en_cours FROM devis d WHERE d.etablissement_id = 1 AND d.client_id = c.id AND d.statut IN ('brouillon', 'envoye') LIMIT 1) d ON true
WHERE c.etablissement_id = 1 AND c.anonymisation_refusee_le IS NOT NULL AND c.anonymise_le IS NULL AND f.ouverte IS NULL AND d.en_cours IS NULL;
\echo '### F10b Bordereaux dont le visa approche : visa et annulation cherchés pour chaque bordereau de la fenêtre (LATERAL LIMIT 1)'
EXPLAIN (ANALYZE, BUFFERS, COSTS OFF, TIMING OFF, SUMMARY ON)
SELECT b.uuid, b.numero, b.visa_au_plus_tard_le FROM bordereaux_detaxe b
LEFT JOIN LATERAL (SELECT true AS vise FROM visas_detaxe v WHERE v.etablissement_id = 1 AND v.bordereau_detaxe_id = b.id LIMIT 1) v ON true
LEFT JOIN LATERAL (SELECT true AS annule FROM annulations_bordereau_detaxe a WHERE a.etablissement_id = 1 AND a.bordereau_detaxe_id = b.id LIMIT 1) a ON true
WHERE b.etablissement_id = 1 AND b.visa_au_plus_tard_le BETWEEN :aujourdhui AND :aujourdhui::date + 30 AND v.vise IS NULL AND a.annule IS NULL;
\echo '=== F10 : bordereaux de E1 dans la fenêtre, annulations de la table'
SELECT (SELECT count(*) FROM bordereaux_detaxe WHERE visa_au_plus_tard_le BETWEEN :aujourdhui AND :aujourdhui::date + 30) AS dans_la_fenetre,
       (SELECT count(*) FROM annulations_bordereau_detaxe) AS annulations_vues_de_e1;
RESET ROLE;
\echo '=== F10 : annulations de toute la base (deux établissements)'
SELECT count(*) AS annulations_de_la_base FROM annulations_bordereau_detaxe;

-- ===================================================================
-- Partie 4 ter (reprise de l'essai). Sources de l'« À faire » sans table (point ouvert 14) : squelettes des tables proposées
-- (tableau-de-bord.tables-proposees.json), leurs index partiels, des volumes de plusieurs années, la lecture de chaque entrée.
-- ===================================================================
RESET ROLE;
SET ROLE piliqi_migrations;
CREATE TABLE periodes_taxe_sejour (id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY, uuid uuid NOT NULL DEFAULT uuidv7(), societe_id bigint NOT NULL, etablissement_id bigint NOT NULL,
  debut date NOT NULL, fin date NOT NULL, date_reversement date NOT NULL, etat_etabli_le timestamptz, reversement_note_le timestamptz,
  CONSTRAINT periodes_taxe_sejour_etablissement_fk FOREIGN KEY (societe_id, etablissement_id) REFERENCES etablissements (societe_id, id) ON DELETE RESTRICT,
  CONSTRAINT periodes_taxe_sejour_bornes CHECK (fin >= debut),
  CONSTRAINT periodes_taxe_sejour_unique UNIQUE (etablissement_id, debut),
  CONSTRAINT periodes_taxe_sejour_etablissement_id_unique UNIQUE (etablissement_id, id));
CREATE INDEX periodes_taxe_sejour_a_suivre_idx ON periodes_taxe_sejour (etablissement_id, fin) WHERE reversement_note_le IS NULL; -- proposé
CREATE TABLE attestations_assurance (id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY, uuid uuid NOT NULL DEFAULT uuidv7(), societe_id bigint NOT NULL REFERENCES societes ON DELETE RESTRICT,
  assureur text NOT NULL, numero_contrat text NOT NULL, debut_validite date NOT NULL, fin_validite date NOT NULL, activites_couvertes text NOT NULL,
  couverture_geographique text NOT NULL, fichier text NOT NULL,
  CONSTRAINT attestations_assurance_validite CHECK (fin_validite >= debut_validite),
  CONSTRAINT attestations_assurance_societe_id_unique UNIQUE (societe_id, id));
CREATE TABLE attestations_assurance_etablissements (id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY, societe_id bigint NOT NULL, etablissement_id bigint NOT NULL,
  attestation_assurance_id bigint NOT NULL,
  CONSTRAINT attestations_assurance_etablissements_etablissement_fk FOREIGN KEY (societe_id, etablissement_id) REFERENCES etablissements (societe_id, id) ON DELETE RESTRICT,
  CONSTRAINT attestations_assurance_etablissements_attestation_fk FOREIGN KEY (societe_id, attestation_assurance_id) REFERENCES attestations_assurance (societe_id, id) ON DELETE RESTRICT,
  CONSTRAINT attestations_assurance_etablissements_unique UNIQUE (etablissement_id, attestation_assurance_id));
CREATE TABLE contrats_location (id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY, uuid uuid NOT NULL DEFAULT uuidv7(), societe_id bigint NOT NULL, etablissement_id bigint NOT NULL,
  numero text NOT NULL, client_id bigint NOT NULL, signe_le date NOT NULL, clos_le date,
  CONSTRAINT contrats_location_etablissement_fk FOREIGN KEY (societe_id, etablissement_id) REFERENCES etablissements (societe_id, id) ON DELETE RESTRICT,
  CONSTRAINT contrats_location_clos_apres_signature CHECK (clos_le IS NULL OR clos_le >= signe_le),
  CONSTRAINT contrats_location_numero_unique UNIQUE (etablissement_id, numero),
  CONSTRAINT contrats_location_etablissement_id_unique UNIQUE (etablissement_id, id));
CREATE TABLE depots_garantie (id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY, uuid uuid NOT NULL DEFAULT uuidv7(), societe_id bigint NOT NULL, etablissement_id bigint NOT NULL,
  contrat_location_id bigint NOT NULL, montant_recu bigint NOT NULL, montant_rendu bigint NOT NULL DEFAULT 0, montant_garde bigint NOT NULL DEFAULT 0, solde_le timestamptz,
  contrat_clos_le date, -- proposé : copié par la clôture du contrat, dans sa transaction
  CONSTRAINT depots_garantie_contrat_fk FOREIGN KEY (etablissement_id, contrat_location_id) REFERENCES contrats_location (etablissement_id, id) ON DELETE RESTRICT,
  CONSTRAINT depots_garantie_montants CHECK (montant_recu > 0 AND montant_rendu >= 0 AND montant_garde >= 0 AND montant_rendu + montant_garde <= montant_recu),
  CONSTRAINT depots_garantie_solde CHECK ((solde_le IS NULL) = (montant_rendu + montant_garde < montant_recu)),
  CONSTRAINT depots_garantie_etablissement_id_unique UNIQUE (etablissement_id, id));
CREATE INDEX depots_garantie_ouverts_idx ON depots_garantie (etablissement_id, contrat_location_id) WHERE solde_le IS NULL; -- première forme, à éviter (T3)
CREATE INDEX depots_garantie_a_rendre_idx ON depots_garantie (etablissement_id, contrat_clos_le) WHERE solde_le IS NULL AND contrat_clos_le IS NOT NULL; -- proposé (T3b)
CREATE TABLE preparations_modele_repete (id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY, societe_id bigint NOT NULL, etablissement_id bigint NOT NULL,
  modele_repete_id bigint NOT NULL, date_prevue date NOT NULL, issue text NOT NULL, raison text, revue_le timestamptz,
  CONSTRAINT preparations_modele_repete_issue_connue CHECK (issue IN ('preparee', 'a_revoir')),
  CONSTRAINT preparations_modele_repete_raison CHECK ((issue = 'a_revoir') = (raison IS NOT NULL)),
  CONSTRAINT preparations_modele_repete_unique UNIQUE (etablissement_id, modele_repete_id, date_prevue));
CREATE INDEX preparations_modele_repete_a_revoir_idx ON preparations_modele_repete (etablissement_id, date_prevue) WHERE issue = 'a_revoir' AND revue_le IS NULL; -- proposé
CREATE TABLE contrats_depot (id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY, uuid uuid NOT NULL DEFAULT uuidv7(), societe_id bigint NOT NULL, etablissement_id bigint NOT NULL,
  rachat_id bigint NOT NULL, numero_ordre bigint NOT NULL, prix_vente_convenu_ttc bigint NOT NULL, prix_minimum_ttc bigint, somme_due_montant bigint, somme_due_pourcentage numeric(5,2),
  date_fin date NOT NULL, a_la_fin text NOT NULL DEFAULT 'rendre', clos_le timestamptz,
  CONSTRAINT contrats_depot_prix CHECK (prix_vente_convenu_ttc > 0 AND (prix_minimum_ttc IS NULL OR prix_minimum_ttc BETWEEN 0 AND prix_vente_convenu_ttc)),
  CONSTRAINT contrats_depot_somme_due CHECK ((somme_due_montant IS NULL) <> (somme_due_pourcentage IS NULL)),
  CONSTRAINT contrats_depot_a_la_fin_connue CHECK (a_la_fin IN ('rendre', 'baisser', 'revient')),
  CONSTRAINT contrats_depot_rachat_unique UNIQUE (etablissement_id, rachat_id));
CREATE INDEX contrats_depot_a_echeance_idx ON contrats_depot (etablissement_id, date_fin) WHERE clos_le IS NULL; -- proposé
RESET ROLE;
-- volumes : E1 (Hébergement, Location, Chantiers, dépôt-vente pour l'essai) et E2
INSERT INTO periodes_taxe_sejour (societe_id, etablissement_id, debut, fin, date_reversement, etat_etabli_le, reversement_note_le)
SELECT 1, e, d::date, (d + interval '1 month' - interval '1 day')::date, (d + interval '2 months' + interval '9 days')::date,
       CASE WHEN d < date '2026-11-01' THEN d + interval '1 month' + interval '3 days' END, CASE WHEN d < date '2026-10-01' THEN d + interval '2 months' END
FROM generate_series(1, 2) e, generate_series(date '2019-01-01', date '2026-12-01', interval '1 month') d;
INSERT INTO attestations_assurance (societe_id, assureur, numero_contrat, debut_validite, fin_validite, activites_couvertes, couverture_geographique, fichier)
SELECT 1, 'Assureur', 'C-' || y, make_date(y, 1, 16), make_date(y + 1, 1, 15), 'gros oeuvre', 'France', 'attestation-' || y || '.pdf' FROM generate_series(2019, 2026) y;
INSERT INTO attestations_assurance_etablissements (societe_id, etablissement_id, attestation_assurance_id) SELECT 1, e, a.id FROM attestations_assurance a, generate_series(1, 2) e;
-- volume de la base : huit attestations par petite société, désignées par ses deux établissements
INSERT INTO attestations_assurance (societe_id, assureur, numero_contrat, debut_validite, fin_validite, activites_couvertes, couverture_geographique, fichier)
SELECT so, 'Assureur', 'C-' || so || '-' || y, make_date(y, 1, 16), make_date(y + 1, 1, 15), 'gros oeuvre', 'France', 'a.pdf' FROM generate_series(10, 3009) so, generate_series(2019, 2026) y;
INSERT INTO attestations_assurance_etablissements (societe_id, etablissement_id, attestation_assurance_id)
SELECT e.societe_id, e.id, a.id FROM etablissements e JOIN attestations_assurance a ON a.societe_id = e.societe_id WHERE e.id >= 100;
INSERT INTO contrats_location (societe_id, etablissement_id, numero, client_id, signe_le, clos_le)
SELECT 1, e, 'CTR-' || g, 1 + g % 3000, date '2023-01-01' + g / 14, CASE WHEN g < 19500 THEN date '2023-01-01' + g / 14 + 7 END
FROM generate_series(1, 2) e, generate_series(1, 20000) g;
INSERT INTO depots_garantie (societe_id, etablissement_id, contrat_location_id, montant_recu, montant_rendu, montant_garde, solde_le, contrat_clos_le)
SELECT 1, c.etablissement_id, c.id, 50000,
       CASE WHEN c.clos_le IS NOT NULL AND c.id % 1000 <> 0 THEN 40000 ELSE 0 END, CASE WHEN c.clos_le IS NOT NULL AND c.id % 1000 <> 0 THEN 10000 ELSE 0 END,
       CASE WHEN c.clos_le IS NOT NULL AND c.id % 1000 <> 0 THEN c.clos_le + interval '3 days' END, c.clos_le
FROM contrats_location c;
INSERT INTO preparations_modele_repete (societe_id, etablissement_id, modele_repete_id, date_prevue, issue, raison, revue_le)
SELECT 1, e, m, d::date, CASE WHEN (m + extract(month FROM d)::int) % 97 = 0 THEN 'a_revoir' ELSE 'preparee' END,
       CASE WHEN (m + extract(month FROM d)::int) % 97 = 0 THEN 'client archivé' END,
       CASE WHEN (m + extract(month FROM d)::int) % 97 = 0 AND d < date '2026-09-01' THEN d + interval '5 days' END
FROM generate_series(1, 2) e, generate_series(1, 1500) m, generate_series(date '2023-01-01', date '2026-12-01', interval '1 month') d;
INSERT INTO contrats_depot (societe_id, etablissement_id, rachat_id, numero_ordre, prix_vente_convenu_ttc, somme_due_pourcentage, date_fin, clos_le)
SELECT 1, e, g, g, 10000 + g % 5000, 70, date '2023-01-01' + g / 14 + 90, CASE WHEN g % 50 <> 0 AND g < 19000 THEN date '2023-01-01' + g / 14 + 60 END
FROM generate_series(1, 2) e, generate_series(1, 20000) g;
ANALYZE periodes_taxe_sejour; ANALYZE attestations_assurance; ANALYZE attestations_assurance_etablissements; ANALYZE contrats_location; ANALYZE depots_garantie;
ANALYZE preparations_modele_repete; ANALYZE contrats_depot;
DO $$
DECLARE t text;
BEGIN
  FOREACH t IN ARRAY ARRAY['periodes_taxe_sejour', 'attestations_assurance_etablissements', 'contrats_location', 'depots_garantie', 'preparations_modele_repete', 'contrats_depot'] LOOP
    EXECUTE format('ALTER TABLE %I ENABLE ROW LEVEL SECURITY', t);
    EXECUTE format('ALTER TABLE %I FORCE ROW LEVEL SECURITY', t);
    EXECUTE format('CREATE POLICY %I ON %I FOR SELECT TO piliqi_app USING (etablissement_id = ANY (string_to_array(NULLIF(current_setting(''piliqi.etablissements_lisibles'', true), ''''), '','')::bigint[]))', t || '_lecture', t);
    EXECUTE format('GRANT SELECT ON %I TO piliqi_app', t);
  END LOOP;
  ALTER TABLE attestations_assurance ENABLE ROW LEVEL SECURITY;
  ALTER TABLE attestations_assurance FORCE ROW LEVEL SECURITY;
  CREATE POLICY attestations_assurance_lecture ON attestations_assurance FOR SELECT TO piliqi_app USING (societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint);
  GRANT SELECT ON attestations_assurance TO piliqi_app;
END $$;
SET ROLE piliqi_app;
SET piliqi.etablissements_lisibles = '1';
SET piliqi.societe_id = '1';
\echo '=== portée des tables proposées : lignes vues (E1 seul) et lignes de la base'
SELECT (SELECT count(*) FROM attestations_assurance_etablissements) AS designations_vues, (SELECT count(*) FROM contrats_location) AS contrats_vus, (SELECT count(*) FROM depots_garantie WHERE solde_le IS NULL) AS depots_ouverts_vus,
       (SELECT count(*) FROM preparations_modele_repete) AS preparations_vues, (SELECT count(*) FROM contrats_depot) AS contrats_depot_vus;
\echo '### T1 À faire : état de la taxe de séjour à établir, reversement en retard (periodes_taxe_sejour_a_suivre_idx proposé)'
EXPLAIN (ANALYZE, BUFFERS, COSTS OFF, TIMING OFF, SUMMARY ON)
SELECT uuid, fin, date_reversement, etat_etabli_le IS NULL AS etat_a_etablir, date_reversement < :aujourdhui AS en_retard
FROM periodes_taxe_sejour WHERE etablissement_id = 1 AND reversement_note_le IS NULL AND fin < :aujourdhui ORDER BY fin;
\echo '### T2 À faire : attestation d assurance de l établissement qui finit dans les 30 jours (désignations de l établissement, attestation par sa clé)'
EXPLAIN (ANALYZE, BUFFERS, COSTS OFF, TIMING OFF, SUMMARY ON)
SELECT max(a.fin_validite) FROM attestations_assurance_etablissements d
JOIN attestations_assurance a ON a.societe_id = d.societe_id AND a.id = d.attestation_assurance_id WHERE d.etablissement_id = 1;
\echo '### T3 (à éviter) dépôts de garantie à rendre par les dépôts ouverts (depots_garantie_ouverts_idx), jointure aux contrats'
EXPLAIN (ANALYZE, BUFFERS, COSTS OFF, TIMING OFF, SUMMARY ON)
SELECT c.uuid, c.numero, c.clos_le FROM depots_garantie d JOIN contrats_location c ON c.etablissement_id = 1 AND c.id = d.contrat_location_id
WHERE d.etablissement_id = 1 AND d.solde_le IS NULL AND c.clos_le IS NOT NULL AND c.clos_le <= :aujourdhui ORDER BY c.clos_le;
SET ROLE piliqi_migrations;
DROP INDEX depots_garantie_ouverts_idx;
SET ROLE piliqi_app;
\echo '### T3b À faire : dépôts de garantie à rendre par la date de clôture copiée (depots_garantie_a_rendre_idx proposé), contrat de chacun par sa clé (LATERAL LIMIT 1)'
EXPLAIN (ANALYZE, BUFFERS, COSTS OFF, TIMING OFF, SUMMARY ON)
SELECT d.uuid, d.contrat_clos_le, c.numero FROM depots_garantie d
CROSS JOIN LATERAL (SELECT numero FROM contrats_location c WHERE c.etablissement_id = 1 AND c.id = d.contrat_location_id LIMIT 1) c
WHERE d.etablissement_id = 1 AND d.solde_le IS NULL AND d.contrat_clos_le IS NOT NULL AND d.contrat_clos_le <= :aujourdhui ORDER BY d.contrat_clos_le;
\echo '### T4 À faire : modèles répétés à revoir (preparations_modele_repete_a_revoir_idx proposé)'
EXPLAIN (ANALYZE, BUFFERS, COSTS OFF, TIMING OFF, SUMMARY ON)
SELECT modele_repete_id, date_prevue, raison FROM preparations_modele_repete
WHERE etablissement_id = 1 AND issue = 'a_revoir' AND revue_le IS NULL AND date_prevue <= :aujourdhui ORDER BY date_prevue LIMIT 50;
\echo '### T5 À faire : dépôts-vente arrivés à échéance (contrats_depot_a_echeance_idx proposé)'
EXPLAIN (ANALYZE, BUFFERS, COSTS OFF, TIMING OFF, SUMMARY ON)
SELECT uuid, numero_ordre, date_fin FROM contrats_depot WHERE etablissement_id = 1 AND clos_le IS NULL AND date_fin <= :aujourdhui ORDER BY date_fin LIMIT 50;

-- ===================================================================
-- Partie 4 quater (tour 2). N4.6 : documents d'une fiche, factures et devis (devis_client_idx proposé, créé ici pour ne changer aucun plan avant)
-- ===================================================================
RESET ROLE;
SET ROLE piliqi_migrations;
CREATE INDEX devis_client_idx ON devis (etablissement_id, client_id); -- proposé
RESET ROLE;
ANALYZE devis;
SET ROLE piliqi_app;
SET piliqi.etablissements_lisibles = '1';
SET piliqi.societe_id = '1';
\echo '### F14b N4.6 : page de 50 fiches à anonymiser avec le nombre de leurs documents, factures par factures_client_idx et devis par devis_client_idx'
EXPLAIN (ANALYZE, BUFFERS, COSTS OFF, TIMING OFF, SUMMARY ON)
SELECT c.uuid, c.nom, c.derniere_activite_le,
       (SELECT count(*) FROM factures f WHERE f.etablissement_id = 1 AND f.client_id = c.id) + (SELECT count(*) FROM devis d WHERE d.etablissement_id = 1 AND d.client_id = c.id) AS documents
FROM clients c WHERE c.etablissement_id = 1 AND c.type_client = 'particulier' AND c.anonymise_le IS NULL AND c.derniere_activite_le < timestamptz '2023-12-22 00:00 Europe/Paris'
ORDER BY c.derniere_activite_le, c.id LIMIT 50;
\echo '### F15d bis Anonymisation devenue possible, devis_client_idx présent : index choisi pour les devis en cours'
EXPLAIN (ANALYZE, BUFFERS, COSTS OFF, TIMING OFF, SUMMARY ON)
SELECT c.uuid, c.nom FROM clients c
LEFT JOIN LATERAL (SELECT true AS ouverte FROM factures f WHERE f.etablissement_id = 1 AND f.client_id = c.id AND (f.restant_du > 0 OR f.statut = 'brouillon') LIMIT 1) f ON true
LEFT JOIN LATERAL (SELECT true AS en_cours FROM devis d WHERE d.etablissement_id = 1 AND d.client_id = c.id AND d.statut IN ('brouillon', 'envoye') LIMIT 1) d ON true
WHERE c.etablissement_id = 1 AND c.anonymisation_refusee_le IS NOT NULL AND c.anonymise_le IS NULL AND f.ouverte IS NULL AND d.en_cours IS NULL;

-- ===================================================================
-- Partie 5. Refus des tables proposées (contraintes et déclencheurs)
-- ===================================================================
RESET ROLE;
\set ON_ERROR_STOP off
\echo '=== refus attendu : reprise « refaite » sans écart'
INSERT INTO reprises_totaux (societe_id, etablissement_id, table_totaux, jour, issue, ecart) VALUES (1, 1, 'totaux_ventes_jour', '2026-12-21', 'refaite', NULL);
\echo '=== refus attendu : écart nul'
INSERT INTO reprises_totaux (societe_id, etablissement_id, table_totaux, jour, issue, ecart) VALUES (1, 1, 'totaux_ventes_jour', '2026-12-21', 'refaite', 0);
\echo '=== refus attendu : établissement d une autre société'
INSERT INTO reprises_totaux (societe_id, etablissement_id, table_totaux, jour, issue, ecart) VALUES (1, 3, 'totaux_ventes_jour', '2026-12-21', 'refaite', 10);
\echo '=== refus attendu : nom de table hors forme'
INSERT INTO reprises_totaux (societe_id, etablissement_id, table_totaux, jour, issue, ecart) VALUES (1, 1, 'factures', '2026-12-21', 'refaite', 10);
\echo '=== refus attendu : reprise changée (ajout seul)'
UPDATE reprises_totaux SET ecart = 1 WHERE id = 1;
\echo '=== refus attendu : fin d exercice hors du dernier jour d un mois'
INSERT INTO fins_exercice (societe_id, debut_exercice, fin_exercice, origine) VALUES (2, '2027-01-01', '2027-12-30', 'saisie');
\echo '=== refus attendu : fin d exercice effacée (ajout seul)'
DELETE FROM fins_exercice WHERE id = 1;
\echo '=== refus attendu : état de preuve inconnu'
INSERT INTO etats_preuve_facture (societe_id, etablissement_id, facture_id, etat, echeance) SELECT 1, 1, id, 'perdue', '2027-01-01' FROM factures WHERE etablissement_id = 1 AND numero IS NOT NULL LIMIT 1;
\echo '=== refus attendu : état de preuve d une facture d un autre établissement'
INSERT INTO etats_preuve_facture (societe_id, etablissement_id, facture_id, etat, echeance) SELECT 1, 1, id, 'a_fournir', '2027-01-01' FROM factures WHERE etablissement_id = 2 LIMIT 1;
\echo '=== accepté attendu : reprise refaite avec son écart'
INSERT INTO reprises_totaux (societe_id, etablissement_id, table_totaux, jour, issue, ecart) VALUES (1, 1, 'totaux_ventes_jour', '2026-12-21', 'refaite', -250);
\echo '=== refus attendu : dépôt de garantie rendu et gardé au-delà du reçu'
INSERT INTO depots_garantie (societe_id, etablissement_id, contrat_location_id, montant_recu, montant_rendu, montant_garde, solde_le)
SELECT 1, 1, id, 50000, 45000, 10000, now() FROM contrats_location WHERE etablissement_id = 1 LIMIT 1;
\echo '=== refus attendu : dépôt soldé sans date de solde'
INSERT INTO depots_garantie (societe_id, etablissement_id, contrat_location_id, montant_recu, montant_rendu, montant_garde)
SELECT 1, 1, id, 50000, 50000, 0 FROM contrats_location WHERE etablissement_id = 1 LIMIT 1;
\echo '=== refus attendu : dépôt sur le contrat d un autre établissement'
INSERT INTO depots_garantie (societe_id, etablissement_id, contrat_location_id, montant_recu) SELECT 1, 1, id, 50000 FROM contrats_location WHERE etablissement_id = 2 LIMIT 1;
\echo '=== refus attendu : contrat de dépôt avec un montant et un pourcentage dus'
INSERT INTO contrats_depot (societe_id, etablissement_id, rachat_id, numero_ordre, prix_vente_convenu_ttc, somme_due_montant, somme_due_pourcentage, date_fin)
VALUES (1, 1, 999999, 999999, 10000, 7000, 70, '2027-03-01');
\echo '=== refus attendu : modèle à revoir sans raison'
INSERT INTO preparations_modele_repete (societe_id, etablissement_id, modele_repete_id, date_prevue, issue) VALUES (1, 1, 99999, '2027-01-01', 'a_revoir');
\echo '=== refus attendu : attestation qui finit avant de commencer'
INSERT INTO attestations_assurance (societe_id, assureur, numero_contrat, debut_validite, fin_validite, activites_couvertes, couverture_geographique, fichier)
VALUES (1, 'Assureur', 'C-X', '2027-01-16', '2027-01-15', 'gros oeuvre', 'France', 'x.pdf');
\echo '=== refus attendu : attestation d une autre société désignée pour E1'
INSERT INTO attestations_assurance (societe_id, assureur, numero_contrat, debut_validite, fin_validite, activites_couvertes, couverture_geographique, fichier)
VALUES (2, 'Assureur', 'C-S2', '2026-01-16', '2027-01-15', 'gros oeuvre', 'France', 's2.pdf');
INSERT INTO attestations_assurance_etablissements (societe_id, etablissement_id, attestation_assurance_id)
SELECT 1, 1, id FROM attestations_assurance WHERE societe_id = 2 LIMIT 1;
\echo '=== refus attendu : période de taxe de séjour d un établissement d une autre société'
INSERT INTO periodes_taxe_sejour (societe_id, etablissement_id, debut, fin, date_reversement) VALUES (1, 3, '2027-01-01', '2027-01-31', '2027-03-10');
\echo '=== refus attendu : reprise d une table par jour sans jour'
INSERT INTO reprises_totaux (societe_id, etablissement_id, table_totaux, jour, issue, ecart) VALUES (1, 1, 'totaux_ventes_jour', NULL, 'refaite', 10);
\echo '=== refus attendu : unité inconnue d une table d établissement (octets)'
INSERT INTO reprises_totaux (societe_id, etablissement_id, table_totaux, jour, issue, unite, ecart) VALUES (1, 1, 'totaux_ventes_jour', '2026-12-21', 'refaite', 'octets', 10);
\echo '=== accepté attendu : reprise sans jour des avoirs ouverts ; compte des factures en nombre'
INSERT INTO reprises_totaux (societe_id, etablissement_id, table_totaux, jour, issue, ecart) VALUES (1, 1, 'totaux_avoirs_ouverts', NULL, 'refaite', 1500);
INSERT INTO reprises_totaux (societe_id, etablissement_id, table_totaux, jour, issue, unite, ecart) VALUES (1, 1, 'totaux_factures_jour', '2026-12-21', 'refaite', 'nombre', 1);
\echo '=== refus attendu : table d établissement dans la trace de la société'
INSERT INTO reprises_totaux_societe (societe_id, table_totaux, jour, issue, unite, ecart) VALUES (1, 'totaux_ventes_jour', '2026-12-21', 'refaite', 'centimes', 10);
\echo '=== refus attendu : place des documents en centimes'
INSERT INTO reprises_totaux_societe (societe_id, table_totaux, jour, issue, unite, ecart) VALUES (1, 'place_documents', NULL, 'refaite', 'centimes', 10);
\echo '=== refus attendu : place des documents avec un jour'
INSERT INTO reprises_totaux_societe (societe_id, table_totaux, jour, issue, unite, ecart) VALUES (1, 'place_documents', '2026-12-21', 'refaite', 'octets', 10);
\echo '=== refus attendu : compte des factures sans jour'
INSERT INTO reprises_totaux_societe (societe_id, table_totaux, jour, issue, unite, ecart) VALUES (1, 'totaux_factures_jour', NULL, 'refaite', 'nombre', 1);
\echo '=== refus attendu : dossier sur une autre table que les lignes à lettrer'
INSERT INTO reprises_totaux_societe (societe_id, dossier_id, table_totaux, jour, issue, unite, ecart) VALUES (3, 1, 'totaux_temps_jour', '2026-12-21', 'refaite', 'minutes', 5);
\echo '=== refus attendu : dossier d un autre cabinet'
INSERT INTO reprises_totaux_societe (societe_id, dossier_id, table_totaux, jour, issue, unite, ecart) VALUES (3, 3, 'lignes_a_lettrer', NULL, 'refaite', 'centimes', 5);
\echo '=== refus attendu : écart nul dans la trace de la société'
INSERT INTO reprises_totaux_societe (societe_id, table_totaux, jour, issue, unite, ecart) VALUES (1, 'place_documents', NULL, 'refaite', 'octets', 0);
\echo '=== refus attendu : reprise de la société effacée (ajout seul)'
DELETE FROM reprises_totaux_societe WHERE societe_id = 1;
\echo '=== accepté attendu : place des documents refaite en octets ; lignes à lettrer d un dossier du cabinet'
INSERT INTO reprises_totaux_societe (societe_id, table_totaux, jour, issue, unite, ecart) VALUES (1, 'place_documents', NULL, 'refaite', 'octets', -52428800);
INSERT INTO reprises_totaux_societe (societe_id, dossier_id, table_totaux, jour, issue, unite, ecart) VALUES (3, 2, 'lignes_a_lettrer', NULL, 'echec', 'centimes', NULL);
\echo '=== refus attendu : changement légal qui allonge l exercice en cours'
INSERT INTO fins_exercice (societe_id, debut_exercice, fin_exercice, origine) VALUES (1, '2026-07-01', '2027-09-30', 'changement_legal');
\echo '=== refus attendu : seconde fin saisie pour un même exercice'
INSERT INTO fins_exercice (societe_id, debut_exercice, fin_exercice, origine) VALUES (1, '2026-07-01', '2027-02-28', 'saisie');
\echo '=== refus attendu : exercice qui finit avant de commencer'
INSERT INTO fins_exercice (societe_id, debut_exercice, fin_exercice, origine) VALUES (2, '2027-01-01', '2026-12-31', 'saisie');
\echo '=== accepté attendu : changement légal qui raccourcit encore l exercice en cours'
INSERT INTO fins_exercice (societe_id, debut_exercice, fin_exercice, origine) VALUES (1, '2026-07-01', '2027-01-31', 'changement_legal');
SELECT DISTINCT ON (debut_exercice) debut_exercice, fin_exercice, origine FROM fins_exercice WHERE societe_id = 1 ORDER BY debut_exercice DESC, created_at DESC LIMIT 2;
\echo '=== fin de l essai'
