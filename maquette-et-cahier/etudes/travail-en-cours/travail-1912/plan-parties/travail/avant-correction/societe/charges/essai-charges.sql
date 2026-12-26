-- Essai du SQL de création des tables de la partie societe/charges
-- (types_de_charge_de_la_societe, charges, pieces_de_charge,
-- fichiers_en_controle_societe, lignes_de_charge), sur une grappe
-- PostgreSQL 18 jetable. Les tables visées par les clés sont des squelettes
-- minimaux. Les objets se créent par le rôle des migrations, les essais se
-- font par le rôle de PILIQI, le contrôle de l'isolation par son rôle.
\set ON_ERROR_STOP on
\pset pager off

-- ---------------------------------------------------------------------
-- 0. Base, rôles, extensions (script d'installation de la base)
-- ---------------------------------------------------------------------
DROP DATABASE IF EXISTS essai_charges;
CREATE DATABASE essai_charges;
\c essai_charges
DO $$ BEGIN
  IF NOT EXISTS (SELECT 1 FROM pg_roles WHERE rolname = 'piliqi_migrations') THEN
    CREATE ROLE piliqi_migrations LOGIN NOSUPERUSER NOBYPASSRLS NOCREATEROLE NOCREATEDB; END IF;
  IF NOT EXISTS (SELECT 1 FROM pg_roles WHERE rolname = 'piliqi_app') THEN
    CREATE ROLE piliqi_app LOGIN NOSUPERUSER NOBYPASSRLS NOCREATEROLE NOCREATEDB NOINHERIT; END IF;
  IF NOT EXISTS (SELECT 1 FROM pg_roles WHERE rolname = 'piliqi_controle') THEN
    CREATE ROLE piliqi_controle LOGIN NOSUPERUSER BYPASSRLS NOCREATEROLE NOCREATEDB; END IF;
END $$;
REVOKE TEMPORARY ON DATABASE essai_charges FROM PUBLIC;
REVOKE CREATE ON SCHEMA public FROM PUBLIC;
GRANT CREATE, USAGE ON SCHEMA public TO piliqi_migrations;
GRANT USAGE ON SCHEMA public TO piliqi_app, piliqi_controle;
CREATE EXTENSION IF NOT EXISTS pg_trgm;
CREATE EXTENSION IF NOT EXISTS btree_gin;
ALTER DEFAULT PRIVILEGES FOR ROLE piliqi_migrations REVOKE EXECUTE ON FUNCTIONS FROM PUBLIC;

SET ROLE piliqi_migrations;

-- Fonctions communes (premières migrations), qui ne lisent aucune table
CREATE OR REPLACE FUNCTION public.sans_casse_ni_accents(t text) RETURNS text
  LANGUAGE sql IMMUTABLE PARALLEL SAFE STRICT
  RETURN lower(translate(t, 'ÀÂÄÁÃÉÈÊËÎÏÍÔÖÓÕÙÛÜÚÇÑàâäáãéèêëîïíôöóõùûüúçñ', 'AAAAAEEEEIIIOOOOUUUUCNaaaaaeeeeiiioooouuuucn'));
CREATE OR REPLACE FUNCTION public.forme_compacte(t text) RETURNS text
  LANGUAGE sql IMMUTABLE PARALLEL SAFE STRICT
  RETURN upper(regexp_replace(t, '[^0-9A-Za-z]', '', 'g'));
REVOKE EXECUTE ON FUNCTION public.sans_casse_ni_accents(text), public.forme_compacte(text) FROM PUBLIC;
GRANT EXECUTE ON FUNCTION public.sans_casse_ni_accents(text), public.forme_compacte(text) TO piliqi_app;

-- ---------------------------------------------------------------------
-- 1. Squelettes des tables visées (autres parties)
-- ---------------------------------------------------------------------
CREATE TABLE societes (
  id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  type text NOT NULL CHECK (type IN ('entreprise', 'cabinet')),
  CONSTRAINT societes_id_type_unique UNIQUE (id, type)
);
CREATE TABLE users (
  id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  societe_id bigint NOT NULL REFERENCES societes (id) ON DELETE RESTRICT,
  nom text NOT NULL,
  CONSTRAINT users_societe_id_unique UNIQUE (societe_id, id)
);
CREATE TABLE etablissements (
  id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  uuid uuid NOT NULL DEFAULT uuidv7(),
  societe_id bigint NOT NULL REFERENCES societes (id) ON DELETE RESTRICT,
  CONSTRAINT etablissements_societe_id_unique UNIQUE (societe_id, id)
);
CREATE TABLE liens_cabinet (
  id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  uuid uuid NOT NULL DEFAULT uuidv7(),
  societe_id bigint NOT NULL REFERENCES societes (id) ON DELETE RESTRICT,
  cabinet_id bigint NULL REFERENCES societes (id) ON DELETE RESTRICT,
  etat text NOT NULL,
  tous_les_etablissements boolean NOT NULL DEFAULT true,
  CONSTRAINT liens_cabinet_societe_id_unique UNIQUE (societe_id, id),
  CONSTRAINT liens_cabinet_societe_id_cabinet_unique UNIQUE (societe_id, id, cabinet_id),
  CONSTRAINT liens_cabinet_cabinet_id_societe_unique UNIQUE (cabinet_id, id, societe_id)
);
CREATE TABLE etablissements_cabinet (
  societe_id bigint NOT NULL,
  lien_id bigint NOT NULL,
  etablissement_id bigint NOT NULL,
  PRIMARY KEY (lien_id, etablissement_id),
  FOREIGN KEY (societe_id, lien_id) REFERENCES liens_cabinet (societe_id, id) ON DELETE RESTRICT,
  FOREIGN KEY (societe_id, etablissement_id) REFERENCES etablissements (societe_id, id) ON DELETE RESTRICT
);
CREATE TABLE autorisations_cabinet (
  societe_id bigint NOT NULL,
  lien_id bigint NOT NULL,
  autorisation text NOT NULL,
  PRIMARY KEY (lien_id, autorisation),
  FOREIGN KEY (societe_id, lien_id) REFERENCES liens_cabinet (societe_id, id) ON DELETE RESTRICT
);
CREATE TABLE fonctions_societe (
  id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  societe_id bigint NOT NULL REFERENCES societes (id) ON DELETE RESTRICT,
  fonction text NOT NULL,
  debut date NOT NULL,
  fin date NULL
);
CREATE TABLE fournisseurs (
  id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  societe_id bigint NOT NULL REFERENCES societes (id) ON DELETE RESTRICT,
  nom text NOT NULL,
  CONSTRAINT fournisseurs_societe_id_unique UNIQUE (societe_id, id)
);
CREATE TABLE pieces_jointes_fournisseurs (
  id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  societe_id bigint NOT NULL REFERENCES societes (id) ON DELETE RESTRICT,
  fournisseur_id bigint NOT NULL,
  CONSTRAINT pieces_jointes_fournisseurs_societe_id_unique UNIQUE (societe_id, id),
  FOREIGN KEY (societe_id, fournisseur_id) REFERENCES fournisseurs (societe_id, id) ON DELETE RESTRICT
);
GRANT SELECT ON societes, users, etablissements, liens_cabinet, etablissements_cabinet, autorisations_cabinet, fonctions_societe, fournisseurs, pieces_jointes_fournisseurs TO piliqi_app, piliqi_controle;

-- =====================================================================
-- 2. types_de_charge_de_la_societe (rang 17)
-- =====================================================================
CREATE TABLE types_de_charge_de_la_societe (
  id bigint GENERATED ALWAYS AS IDENTITY,
  uuid uuid NOT NULL DEFAULT uuidv7(),
  societe_id bigint NOT NULL,
  nom text NOT NULL,
  nom_cle text COLLATE "C" GENERATED ALWAYS AS (public.sans_casse_ni_accents(nom)) STORED,
  type_piliqi text NOT NULL,
  archive_le timestamptz(0) NULL,
  cree_par_id bigint NULL,
  cree_par_cabinet_id bigint NULL,
  cree_cabinet_id bigint NULL,
  cree_lien_id bigint NULL,
  cree_par_nom text NOT NULL,
  created_at timestamptz(0) NOT NULL,
  updated_at timestamptz(0) NOT NULL,
  CONSTRAINT types_de_charge_de_la_societe_pkey PRIMARY KEY (id),
  CONSTRAINT types_de_charge_de_la_societe_uuid_unique UNIQUE (societe_id, uuid),
  CONSTRAINT types_de_charge_de_la_societe_societe_id_unique UNIQUE (societe_id, id),
  CONSTRAINT types_de_charge_de_la_societe_nom_unique UNIQUE (societe_id, nom_cle),
  CONSTRAINT types_de_charge_de_la_societe_nom_borne CHECK (char_length(btrim(nom)) BETWEEN 1 AND 80 AND nom = btrim(nom)),
  CONSTRAINT types_de_charge_de_la_societe_nom_par_borne CHECK (char_length(cree_par_nom) BETWEEN 1 AND 120),
  CONSTRAINT types_de_charge_de_la_societe_type_connu CHECK (type_piliqi IN (
    'matieres_premieres', 'autres_approvisionnements', 'sous_traitance', 'fournitures', 'electricite', 'gaz', 'eau',
    'carburant', 'loyer', 'location_materiel', 'location_vehicule_tourisme', 'entretien_reparations',
    'entretien_vehicule_tourisme', 'assurances', 'formation', 'honoraires', 'publicite', 'cadeaux',
    'transport_marchandises', 'repas_receptions', 'transport_personnes', 'hebergement', 'telephone_internet',
    'frais_bancaires', 'autres', 'impots_taxes', 'abonnements_logiciels')),
  CONSTRAINT types_de_charge_de_la_societe_un_auteur CHECK (num_nonnulls(cree_par_id, cree_par_cabinet_id) = 1),
  CONSTRAINT types_de_charge_de_la_societe_cabinet_exige CHECK (cree_par_cabinet_id IS NULL OR (cree_cabinet_id IS NOT NULL AND cree_lien_id IS NOT NULL)),
  CONSTRAINT types_de_charge_de_la_societe_societe_fk FOREIGN KEY (societe_id) REFERENCES societes (id) ON DELETE RESTRICT,
  CONSTRAINT types_de_charge_de_la_societe_cree_par_fk FOREIGN KEY (societe_id, cree_par_id) REFERENCES users (societe_id, id) ON DELETE RESTRICT,
  CONSTRAINT types_de_charge_de_la_societe_lien_fk FOREIGN KEY (societe_id, cree_lien_id) REFERENCES liens_cabinet (societe_id, id) ON DELETE RESTRICT,
  CONSTRAINT types_de_charge_de_la_societe_lien_cabinet_fk FOREIGN KEY (societe_id, cree_lien_id, cree_cabinet_id) REFERENCES liens_cabinet (societe_id, id, cabinet_id) ON DELETE RESTRICT,
  CONSTRAINT types_de_charge_de_la_societe_cree_par_cabinet_fk FOREIGN KEY (cree_cabinet_id, cree_par_cabinet_id) REFERENCES users (societe_id, id) ON DELETE RESTRICT
);
CREATE INDEX types_de_charge_de_la_societe_cree_par_idx ON types_de_charge_de_la_societe (societe_id, cree_par_id) WHERE cree_par_id IS NOT NULL;
CREATE INDEX types_de_charge_de_la_societe_lien_idx ON types_de_charge_de_la_societe (societe_id, cree_lien_id, cree_cabinet_id) WHERE cree_lien_id IS NOT NULL;
CREATE INDEX types_de_charge_de_la_societe_cabinet_idx ON types_de_charge_de_la_societe (cree_cabinet_id, cree_par_cabinet_id) WHERE cree_par_cabinet_id IS NOT NULL;

ALTER TABLE types_de_charge_de_la_societe ENABLE ROW LEVEL SECURITY;
ALTER TABLE types_de_charge_de_la_societe FORCE ROW LEVEL SECURITY;
CREATE POLICY types_de_charge_de_la_societe_lecture ON types_de_charge_de_la_societe FOR SELECT TO piliqi_app
  USING (societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint);
CREATE POLICY types_de_charge_de_la_societe_ajout ON types_de_charge_de_la_societe FOR INSERT TO piliqi_app
  WITH CHECK (societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint
    AND NULLIF(current_setting('piliqi.etablissement_id', true), '') IS NULL);
CREATE POLICY types_de_charge_de_la_societe_modification ON types_de_charge_de_la_societe FOR UPDATE TO piliqi_app
  USING (societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint
    AND NULLIF(current_setting('piliqi.etablissement_id', true), '') IS NULL)
  WITH CHECK (societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint
    AND NULLIF(current_setting('piliqi.etablissement_id', true), '') IS NULL);
CREATE POLICY types_de_charge_de_la_societe_suppression ON types_de_charge_de_la_societe FOR DELETE TO piliqi_app
  USING (societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint
    AND NULLIF(current_setting('piliqi.etablissement_id', true), '') IS NULL);
REVOKE ALL ON types_de_charge_de_la_societe FROM PUBLIC;
GRANT SELECT, INSERT, UPDATE, DELETE ON types_de_charge_de_la_societe TO piliqi_app;
GRANT SELECT ON types_de_charge_de_la_societe TO piliqi_controle;

-- Déclencheur commun aux cinq tables : un auteur du cabinet ou de
-- l'expert-comptable déclaré n'écrit que par un lien actif.
CREATE OR REPLACE FUNCTION public.charges_garde_lien_actif(p_societe bigint, p_lien bigint) RETURNS boolean
  LANGUAGE sql STABLE
  RETURN p_lien IS NULL OR EXISTS (SELECT 1 FROM public.liens_cabinet l WHERE l.societe_id = p_societe AND l.id = p_lien AND l.etat IN ('actif', 'declare'));
REVOKE EXECUTE ON FUNCTION public.charges_garde_lien_actif(bigint, bigint) FROM PUBLIC;
GRANT EXECUTE ON FUNCTION public.charges_garde_lien_actif(bigint, bigint) TO piliqi_app;

CREATE OR REPLACE FUNCTION public.garde_types_de_charge_auteur_lien_actif() RETURNS trigger
  LANGUAGE plpgsql SET search_path = pg_catalog, public, pg_temp AS $$
BEGIN
  IF current_user <> 'piliqi_migrations'
     AND (TG_OP = 'INSERT' OR NEW.cree_lien_id IS DISTINCT FROM OLD.cree_lien_id)
     AND NOT public.charges_garde_lien_actif(NEW.societe_id, NEW.cree_lien_id) THEN
    RAISE EXCEPTION 'types_de_charge_auteur_lien_actif : un comptable n''écrit que par un lien actif';
  END IF;
  RETURN NEW;
END $$;
CREATE OR REPLACE FUNCTION public.garde_types_de_charge_auteur_fige() RETURNS trigger
  LANGUAGE plpgsql SET search_path = pg_catalog, public, pg_temp AS $$
BEGIN
  IF current_user <> 'piliqi_migrations' AND (
       (NEW.id, NEW.uuid, NEW.societe_id, NEW.type_piliqi, NEW.cree_par_id, NEW.cree_par_cabinet_id, NEW.cree_cabinet_id, NEW.cree_lien_id, NEW.cree_par_nom, NEW.created_at)
       IS DISTINCT FROM
       (OLD.id, OLD.uuid, OLD.societe_id, OLD.type_piliqi, OLD.cree_par_id, OLD.cree_par_cabinet_id, OLD.cree_cabinet_id, OLD.cree_lien_id, OLD.cree_par_nom, OLD.created_at)
       OR (OLD.archive_le IS NOT NULL AND NEW.archive_le IS DISTINCT FROM OLD.archive_le)) THEN
    RAISE EXCEPTION 'types_de_charge_fige : un type garde son type de PILIQI et son auteur, et un type archivé le reste';
  END IF;
  RETURN NEW;
END $$;
REVOKE EXECUTE ON FUNCTION public.garde_types_de_charge_auteur_lien_actif(), public.garde_types_de_charge_auteur_fige() FROM PUBLIC;
CREATE TRIGGER types_de_charge_auteur_lien_actif BEFORE INSERT OR UPDATE ON types_de_charge_de_la_societe
  FOR EACH ROW EXECUTE FUNCTION public.garde_types_de_charge_auteur_lien_actif();
CREATE TRIGGER types_de_charge_fige BEFORE UPDATE ON types_de_charge_de_la_societe
  FOR EACH ROW EXECUTE FUNCTION public.garde_types_de_charge_auteur_fige();

-- =====================================================================
-- 3. charges (rang : après fournisseurs, rang 28)
-- =====================================================================
CREATE TABLE charges (
  id bigint GENERATED ALWAYS AS IDENTITY,
  uuid uuid NOT NULL DEFAULT uuidv7(),
  societe_id bigint NOT NULL,
  etablissement_id bigint NULL,
  nature text NOT NULL DEFAULT 'charge',
  charge_d_origine_id bigint NULL,
  motif_correction text NULL,
  etat text NOT NULL,
  origine text NOT NULL,
  note_de_frais boolean NOT NULL DEFAULT false,
  facture_de_piliqi boolean NOT NULL DEFAULT false,
  type text NULL,
  type_de_la_societe_id bigint NULL,
  fournisseur text NULL,
  fournisseur_cle text COLLATE "C" GENERATED ALWAYS AS (public.sans_casse_ni_accents(fournisseur)) STORED,
  fournisseur_id bigint NULL,
  numero_piece text NULL,
  numero_piece_cle text COLLATE "C" GENERATED ALWAYS AS (public.forme_compacte(numero_piece)) STORED,
  date_piece date NOT NULL,
  date_paiement date NULL,
  date_livraison date NULL,
  mois_tva date NOT NULL,
  mois_tva_fixe boolean NOT NULL DEFAULT false,
  autoliquidation text NULL,
  fournisseur_opte_debits boolean NOT NULL DEFAULT false,
  note text NULL,
  ttc_annonce bigint NULL,
  total_ht bigint NOT NULL DEFAULT 0,
  total_tva bigint NOT NULL DEFAULT 0,
  total_ttc bigint NOT NULL DEFAULT 0,
  total_tva_deductible bigint NOT NULL DEFAULT 0,
  tva_a_verifier boolean NOT NULL DEFAULT false,
  deposee_par_id bigint NULL,
  deposee_par_cabinet_id bigint NULL,
  deposee_cabinet_id bigint NULL,
  deposee_lien_id bigint NULL,
  deposee_par_nom text NOT NULL,
  validee_par text NULL,
  validee_par_id bigint NULL,
  validee_par_cabinet_id bigint NULL,
  validee_cabinet_id bigint NULL,
  validee_lien_id bigint NULL,
  validee_par_nom text NULL,
  validee_le timestamptz(0) NULL,
  motif_renvoi text NULL,
  renvoyee_par_id bigint NULL,
  renvoyee_par_cabinet_id bigint NULL,
  renvoyee_cabinet_id bigint NULL,
  renvoyee_lien_id bigint NULL,
  renvoyee_par_nom text NULL,
  renvoyee_le timestamptz(0) NULL,
  created_at timestamptz(0) NOT NULL,
  updated_at timestamptz(0) NOT NULL,
  CONSTRAINT charges_pkey PRIMARY KEY (id),
  CONSTRAINT charges_uuid_unique UNIQUE (societe_id, uuid),
  CONSTRAINT charges_societe_id_unique UNIQUE (societe_id, id),
  -- extourne : d'une charge validée, comptée en moins ; extourne_avoir : d'un avoir validé, comptée en plus ; avoir : en moins
  CONSTRAINT charges_nature_connue CHECK (nature IN ('charge', 'extourne', 'avoir', 'extourne_avoir')),
  CONSTRAINT charges_etat_connu CHECK (etat IN ('piece_sans_chiffres', 'a_valider', 'renvoyee', 'validee')),
  CONSTRAINT charges_origine_connue CHECK (origine IN ('client', 'comptable', 'plateforme', 'facture_piliqi', 'trajet')),
  CONSTRAINT charges_type_connu CHECK (type IS NULL OR type IN (
    'matieres_premieres', 'autres_approvisionnements', 'sous_traitance', 'fournitures', 'electricite', 'gaz', 'eau',
    'carburant', 'loyer', 'location_materiel', 'location_vehicule_tourisme', 'entretien_reparations',
    'entretien_vehicule_tourisme', 'assurances', 'formation', 'honoraires', 'publicite', 'cadeaux',
    'transport_marchandises', 'repas_receptions', 'transport_personnes', 'indemnites_kilometriques', 'hebergement',
    'telephone_internet', 'frais_bancaires', 'autres', 'impots_taxes', 'abonnements_logiciels')),
  -- une note de frais déposée (date, montant, objet) n'a pas encore de type : qui écrit ses chiffres le choisit
  CONSTRAINT charges_type_sauf_piece_sans_chiffres CHECK (type IS NOT NULL OR etat = 'piece_sans_chiffres'),
  CONSTRAINT charges_type_societe_avec_type CHECK (type_de_la_societe_id IS NULL OR type IS NOT NULL),
  CONSTRAINT charges_trajet_en_indemnites CHECK ((origine = 'trajet') = (type IS NOT DISTINCT FROM 'indemnites_kilometriques')),
  CONSTRAINT charges_autoliquidation_connue CHECK (autoliquidation IS NULL OR autoliquidation IN ('service_hors_france', 'bien_union', 'fournisseur_non_etabli', 'sous_traitance_travaux')),
  CONSTRAINT charges_livraison_du_bien_union CHECK ((autoliquidation IS NOT DISTINCT FROM 'bien_union') = (date_livraison IS NOT NULL)),
  CONSTRAINT charges_mois_tva_premier_jour CHECK (extract(day FROM mois_tva) = 1),
  CONSTRAINT charges_montants_positifs CHECK (total_ht >= 0 AND total_tva >= 0 AND total_ttc >= 0 AND total_tva_deductible >= 0
    AND total_tva_deductible <= total_tva AND total_ttc = total_ht + total_tva AND (ttc_annonce IS NULL OR ttc_annonce >= 0)),
  CONSTRAINT charges_textes_bornes CHECK (
    (fournisseur IS NULL OR char_length(fournisseur) BETWEEN 1 AND 120)
    AND (numero_piece IS NULL OR char_length(numero_piece) BETWEEN 1 AND 60)
    AND (note IS NULL OR char_length(note) <= 1000)
    AND (motif_correction IS NULL OR char_length(motif_correction) BETWEEN 1 AND 500)
    AND (motif_renvoi IS NULL OR char_length(motif_renvoi) BETWEEN 1 AND 1000)
    AND char_length(deposee_par_nom) BETWEEN 1 AND 120
    AND (validee_par_nom IS NULL OR char_length(validee_par_nom) BETWEEN 1 AND 120)
    AND (renvoyee_par_nom IS NULL OR char_length(renvoyee_par_nom) BETWEEN 1 AND 120)),
  CONSTRAINT charges_origine_selon_nature CHECK (
    (nature = 'charge' AND (charge_d_origine_id IS NULL) = (motif_correction IS NULL))
    OR (nature IN ('extourne', 'extourne_avoir') AND charge_d_origine_id IS NOT NULL AND motif_correction IS NOT NULL)
    OR (nature = 'avoir' AND charge_d_origine_id IS NOT NULL AND motif_correction IS NULL)),
  CONSTRAINT charges_note_de_frais_d_un_compte CHECK (NOT note_de_frais OR (deposee_par_id IS NOT NULL AND etablissement_id IS NOT NULL AND nature = 'charge')),
  CONSTRAINT charges_un_deposant CHECK (num_nonnulls(deposee_par_id, deposee_par_cabinet_id) = 1),
  CONSTRAINT charges_deposant_cabinet_lien CHECK (deposee_par_cabinet_id IS NULL OR (deposee_cabinet_id IS NOT NULL AND deposee_lien_id IS NOT NULL)),
  CONSTRAINT charges_validation_connue CHECK (validee_par IS NULL OR validee_par IN ('cabinet', 'expert_comptable', 'proprietaire')),
  CONSTRAINT charges_validee_avec_sa_validation CHECK (
    (etat = 'validee') = (validee_par IS NOT NULL AND validee_le IS NOT NULL AND validee_par_nom IS NOT NULL)),
  CONSTRAINT charges_validation_selon_auteur CHECK (
    validee_par IS NULL AND num_nonnulls(validee_par_id, validee_par_cabinet_id, validee_cabinet_id, validee_lien_id) = 0
    OR validee_par = 'cabinet' AND validee_par_id IS NULL AND validee_par_cabinet_id IS NOT NULL AND validee_cabinet_id IS NOT NULL AND validee_lien_id IS NOT NULL
    OR validee_par = 'expert_comptable' AND validee_par_id IS NOT NULL AND validee_par_cabinet_id IS NULL AND validee_cabinet_id IS NULL AND validee_lien_id IS NOT NULL
    OR validee_par = 'proprietaire' AND validee_par_id IS NOT NULL AND num_nonnulls(validee_par_cabinet_id, validee_cabinet_id, validee_lien_id) = 0),
  CONSTRAINT charges_renvoyee_avec_son_mot CHECK (
    (etat <> 'renvoyee' OR (motif_renvoi IS NOT NULL AND renvoyee_le IS NOT NULL AND renvoyee_par_nom IS NOT NULL))
    AND (renvoyee_le IS NULL) = (motif_renvoi IS NULL)
    AND (renvoyee_le IS NULL OR num_nonnulls(renvoyee_par_id, renvoyee_par_cabinet_id) = 1)
    AND (renvoyee_le IS NOT NULL OR num_nonnulls(renvoyee_par_id, renvoyee_par_cabinet_id, renvoyee_cabinet_id, renvoyee_lien_id) = 0)),
  CONSTRAINT charges_renvoi_cabinet_lien CHECK (renvoyee_par_cabinet_id IS NULL OR (renvoyee_cabinet_id IS NOT NULL AND renvoyee_lien_id IS NOT NULL)),
  CONSTRAINT charges_renvoi_par_un_comptable CHECK (renvoyee_par_id IS NULL OR renvoyee_lien_id IS NOT NULL),
  CONSTRAINT charges_societe_fk FOREIGN KEY (societe_id) REFERENCES societes (id) ON DELETE RESTRICT,
  CONSTRAINT charges_etablissement_fk FOREIGN KEY (societe_id, etablissement_id) REFERENCES etablissements (societe_id, id) ON DELETE RESTRICT,
  CONSTRAINT charges_type_de_la_societe_fk FOREIGN KEY (societe_id, type_de_la_societe_id) REFERENCES types_de_charge_de_la_societe (societe_id, id) ON DELETE RESTRICT,
  CONSTRAINT charges_fournisseur_fk FOREIGN KEY (societe_id, fournisseur_id) REFERENCES fournisseurs (societe_id, id) ON DELETE RESTRICT,
  CONSTRAINT charges_charge_d_origine_fk FOREIGN KEY (societe_id, charge_d_origine_id) REFERENCES charges (societe_id, id) ON DELETE RESTRICT,
  CONSTRAINT charges_deposee_par_fk FOREIGN KEY (societe_id, deposee_par_id) REFERENCES users (societe_id, id) ON DELETE RESTRICT,
  CONSTRAINT charges_deposee_lien_fk FOREIGN KEY (societe_id, deposee_lien_id) REFERENCES liens_cabinet (societe_id, id) ON DELETE RESTRICT,
  CONSTRAINT charges_deposee_lien_cabinet_fk FOREIGN KEY (societe_id, deposee_lien_id, deposee_cabinet_id) REFERENCES liens_cabinet (societe_id, id, cabinet_id) ON DELETE RESTRICT,
  CONSTRAINT charges_deposee_par_cabinet_fk FOREIGN KEY (deposee_cabinet_id, deposee_par_cabinet_id) REFERENCES users (societe_id, id) ON DELETE RESTRICT,
  CONSTRAINT charges_validee_par_fk FOREIGN KEY (societe_id, validee_par_id) REFERENCES users (societe_id, id) ON DELETE RESTRICT,
  CONSTRAINT charges_validee_lien_fk FOREIGN KEY (societe_id, validee_lien_id) REFERENCES liens_cabinet (societe_id, id) ON DELETE RESTRICT,
  CONSTRAINT charges_validee_lien_cabinet_fk FOREIGN KEY (societe_id, validee_lien_id, validee_cabinet_id) REFERENCES liens_cabinet (societe_id, id, cabinet_id) ON DELETE RESTRICT,
  CONSTRAINT charges_validee_par_cabinet_fk FOREIGN KEY (validee_cabinet_id, validee_par_cabinet_id) REFERENCES users (societe_id, id) ON DELETE RESTRICT,
  CONSTRAINT charges_renvoyee_par_fk FOREIGN KEY (societe_id, renvoyee_par_id) REFERENCES users (societe_id, id) ON DELETE RESTRICT,
  CONSTRAINT charges_renvoyee_lien_fk FOREIGN KEY (societe_id, renvoyee_lien_id) REFERENCES liens_cabinet (societe_id, id) ON DELETE RESTRICT,
  CONSTRAINT charges_renvoyee_lien_cabinet_fk FOREIGN KEY (societe_id, renvoyee_lien_id, renvoyee_cabinet_id) REFERENCES liens_cabinet (societe_id, id, cabinet_id) ON DELETE RESTRICT,
  CONSTRAINT charges_renvoyee_par_cabinet_fk FOREIGN KEY (renvoyee_cabinet_id, renvoyee_par_cabinet_id) REFERENCES users (societe_id, id) ON DELETE RESTRICT
);
CREATE INDEX charges_du_mois_idx ON charges (societe_id, mois_tva, type, date_piece, id)
  INCLUDE (etablissement_id, etat, nature, type_de_la_societe_id, total_ttc, total_tva, total_tva_deductible, total_ht);
CREATE INDEX charges_etablissement_mois_idx ON charges (societe_id, etablissement_id, mois_tva, type, date_piece, id)
  INCLUDE (etat, nature, type_de_la_societe_id, total_ttc, total_tva, total_tva_deductible, total_ht);
CREATE INDEX charges_a_valider_idx ON charges (societe_id, etablissement_id, mois_tva, id)
  WHERE etat IN ('a_valider', 'piece_sans_chiffres');
CREATE INDEX charges_renvoyees_idx ON charges (societe_id, etablissement_id, renvoyee_le, id) WHERE etat = 'renvoyee';
CREATE INDEX charges_fournisseur_numero_idx ON charges (societe_id, fournisseur_cle, numero_piece_cle)
  WHERE numero_piece_cle IS NOT NULL AND nature = 'charge';
CREATE INDEX charges_fournisseur_mois_ttc_idx ON charges (societe_id, fournisseur_cle, mois_tva, total_ttc)
  WHERE numero_piece_cle IS NULL AND nature = 'charge';
CREATE INDEX charges_fournisseur_cle_idx ON charges (societe_id, fournisseur_cle) WHERE fournisseur_cle IS NOT NULL;
CREATE INDEX charges_deposant_idx ON charges (societe_id, deposee_par_id, date_piece, id) WHERE deposee_par_id IS NOT NULL;
CREATE INDEX charges_origine_idx ON charges (societe_id, charge_d_origine_id) WHERE charge_d_origine_id IS NOT NULL;
CREATE UNIQUE INDEX charges_une_extourne_unique ON charges (societe_id, charge_d_origine_id) WHERE nature IN ('extourne', 'extourne_avoir');
CREATE UNIQUE INDEX charges_un_remplacement_unique ON charges (societe_id, charge_d_origine_id) WHERE nature = 'charge' AND charge_d_origine_id IS NOT NULL;
CREATE INDEX charges_type_de_la_societe_idx ON charges (societe_id, type_de_la_societe_id) WHERE type_de_la_societe_id IS NOT NULL;
CREATE INDEX charges_fournisseur_fiche_idx ON charges (societe_id, fournisseur_id) WHERE fournisseur_id IS NOT NULL;
CREATE INDEX charges_deposee_lien_idx ON charges (societe_id, deposee_lien_id, deposee_cabinet_id) WHERE deposee_lien_id IS NOT NULL;
CREATE INDEX charges_deposee_par_cabinet_idx ON charges (deposee_cabinet_id, deposee_par_cabinet_id) WHERE deposee_par_cabinet_id IS NOT NULL;
CREATE INDEX charges_validee_par_idx ON charges (societe_id, validee_par_id) WHERE validee_par_id IS NOT NULL;
CREATE INDEX charges_validee_lien_idx ON charges (societe_id, validee_lien_id, validee_cabinet_id) WHERE validee_lien_id IS NOT NULL;
CREATE INDEX charges_validee_par_cabinet_idx ON charges (validee_cabinet_id, validee_par_cabinet_id) WHERE validee_par_cabinet_id IS NOT NULL;
CREATE INDEX charges_renvoyee_par_idx ON charges (societe_id, renvoyee_par_id) WHERE renvoyee_par_id IS NOT NULL;
CREATE INDEX charges_renvoyee_lien_idx ON charges (societe_id, renvoyee_lien_id, renvoyee_cabinet_id) WHERE renvoyee_lien_id IS NOT NULL;
CREATE INDEX charges_renvoyee_par_cabinet_idx ON charges (renvoyee_cabinet_id, renvoyee_par_cabinet_id) WHERE renvoyee_par_cabinet_id IS NOT NULL;

ALTER TABLE charges ENABLE ROW LEVEL SECURITY;
ALTER TABLE charges FORCE ROW LEVEL SECURITY;
-- Modèle du niveau « Société et établissement »
CREATE POLICY charges_lecture ON charges FOR SELECT TO piliqi_app
  USING (societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint
    AND ((etablissement_id IS NULL AND NULLIF(current_setting('piliqi.etablissement_id', true), '') IS NULL)
      OR etablissement_id = ANY (string_to_array(NULLIF(current_setting('piliqi.etablissements_lisibles', true), ''), ',')::bigint[])));
CREATE POLICY charges_ajout ON charges FOR INSERT TO piliqi_app
  WITH CHECK (societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint
    AND ((etablissement_id IS NULL AND NULLIF(current_setting('piliqi.etablissement_id', true), '') IS NULL)
      OR etablissement_id = ANY (string_to_array(NULLIF(current_setting('piliqi.etablissements_ecriture', true), ''), ',')::bigint[])));
CREATE POLICY charges_modification ON charges FOR UPDATE TO piliqi_app
  USING (societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint
    AND ((etablissement_id IS NULL AND NULLIF(current_setting('piliqi.etablissement_id', true), '') IS NULL)
      OR etablissement_id = ANY (string_to_array(NULLIF(current_setting('piliqi.etablissements_ecriture', true), ''), ',')::bigint[])))
  WITH CHECK (societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint
    AND ((etablissement_id IS NULL AND NULLIF(current_setting('piliqi.etablissement_id', true), '') IS NULL)
      OR etablissement_id = ANY (string_to_array(NULLIF(current_setting('piliqi.etablissements_ecriture', true), ''), ',')::bigint[])));
REVOKE ALL ON charges FROM PUBLIC;
GRANT SELECT, INSERT, UPDATE ON charges TO piliqi_app;
GRANT SELECT ON charges TO piliqi_controle;

CREATE OR REPLACE FUNCTION public.garde_charges_validee_figee() RETURNS trigger
  LANGUAGE plpgsql SET search_path = pg_catalog, public, pg_temp AS $$
BEGIN
  IF current_user <> 'piliqi_migrations' AND OLD.etat = 'validee' THEN
    RAISE EXCEPTION 'charges_validee_figee : une charge validée ne se modifie jamais ; elle se corrige par une extourne et une charge nouvelle';
  END IF;
  IF current_user <> 'piliqi_migrations' AND (
       (NEW.id, NEW.uuid, NEW.societe_id, NEW.nature, NEW.charge_d_origine_id, NEW.origine, NEW.note_de_frais, NEW.facture_de_piliqi,
        NEW.deposee_par_id, NEW.deposee_par_cabinet_id, NEW.deposee_cabinet_id, NEW.deposee_lien_id, NEW.deposee_par_nom, NEW.created_at)
       IS DISTINCT FROM
       (OLD.id, OLD.uuid, OLD.societe_id, OLD.nature, OLD.charge_d_origine_id, OLD.origine, OLD.note_de_frais, OLD.facture_de_piliqi,
        OLD.deposee_par_id, OLD.deposee_par_cabinet_id, OLD.deposee_cabinet_id, OLD.deposee_lien_id, OLD.deposee_par_nom, OLD.created_at)) THEN
    RAISE EXCEPTION 'charges_validee_figee : la nature, l''origine et le dépôt d''une charge ne changent jamais';
  END IF;
  RETURN NEW;
END $$;
CREATE OR REPLACE FUNCTION public.garde_charges_validee_jamais_effacee() RETURNS trigger
  LANGUAGE plpgsql SET search_path = pg_catalog, public, pg_temp AS $$
BEGIN
  IF OLD.etat = 'validee' THEN
    RAISE EXCEPTION 'charges_validee_jamais_effacee : une charge validée ne s''efface jamais';
  END IF;
  RETURN OLD;
END $$;
CREATE OR REPLACE FUNCTION public.garde_charges_auteurs_lien_actif() RETURNS trigger
  LANGUAGE plpgsql SET search_path = pg_catalog, public, pg_temp AS $$
BEGIN
  IF current_user = 'piliqi_migrations' THEN RETURN NEW; END IF;
  IF (TG_OP = 'INSERT' OR NEW.deposee_lien_id IS DISTINCT FROM OLD.deposee_lien_id) AND NOT public.charges_garde_lien_actif(NEW.societe_id, NEW.deposee_lien_id)
     OR (TG_OP = 'INSERT' OR NEW.validee_lien_id IS DISTINCT FROM OLD.validee_lien_id) AND NOT public.charges_garde_lien_actif(NEW.societe_id, NEW.validee_lien_id)
     OR (TG_OP = 'INSERT' OR NEW.renvoyee_lien_id IS DISTINCT FROM OLD.renvoyee_lien_id) AND NOT public.charges_garde_lien_actif(NEW.societe_id, NEW.renvoyee_lien_id) THEN
    RAISE EXCEPTION 'charges_auteurs_lien_actif : un comptable n''écrit une charge que par un lien actif';
  END IF;
  RETURN NEW;
END $$;
CREATE OR REPLACE FUNCTION public.garde_charges_type_et_origine() RETURNS trigger
  LANGUAGE plpgsql SET search_path = pg_catalog, public, pg_temp AS $$
DECLARE
  origine record;
BEGIN
  IF NEW.type_de_la_societe_id IS NOT NULL
     AND (TG_OP = 'INSERT' OR NEW.type_de_la_societe_id IS DISTINCT FROM OLD.type_de_la_societe_id OR NEW.type IS DISTINCT FROM OLD.type)
     AND NOT EXISTS (SELECT 1 FROM public.types_de_charge_de_la_societe t
                     WHERE t.societe_id = NEW.societe_id AND t.id = NEW.type_de_la_societe_id AND t.type_piliqi = NEW.type
                       AND (t.archive_le IS NULL OR TG_OP = 'UPDATE' AND NEW.type_de_la_societe_id = OLD.type_de_la_societe_id)) THEN
    RAISE EXCEPTION 'charges_type_et_origine : un type de la société garde le type de PILIQI qu''il précise, et un type archivé ne se choisit plus';
  END IF;
  IF TG_OP = 'INSERT' AND NEW.charge_d_origine_id IS NOT NULL THEN
    SELECT c.etat, c.nature INTO origine FROM public.charges c WHERE c.societe_id = NEW.societe_id AND c.id = NEW.charge_d_origine_id;
    -- « Corriger » vaut aussi pour un avoir validé, déposé et validé comme une charge (charges-et-tva.md:47) :
    -- son extourne est une extourne_avoir, qui ne vise qu'un avoir ; tout le reste ne vise qu'une charge
    IF NOT FOUND OR origine.etat <> 'validee'
       OR (NEW.nature = 'extourne_avoir' AND origine.nature <> 'avoir')
       OR (NEW.nature <> 'extourne_avoir' AND origine.nature <> 'charge') THEN
      RAISE EXCEPTION 'charges_type_et_origine : une extourne, un remplacement ou un avoir ne visent qu''une charge validée, l''extourne d''un avoir un avoir validé';
    END IF;
  END IF;
  RETURN NEW;
END $$;
-- À la validation de la transaction : chiffres, pièce et totaux cohérents
CREATE OR REPLACE FUNCTION public.charges_verifier_coherence(p_societe bigint, p_charge bigint, p_doit_exister boolean) RETURNS void
  LANGUAGE plpgsql SET search_path = pg_catalog, public, pg_temp AS $$
DECLARE
  c record; n_lignes bigint; s_ht bigint; s_tva bigint; s_ttc bigint; s_ded bigint; tva_av boolean; piece boolean;
BEGIN
  SELECT * INTO c FROM public.charges WHERE societe_id = p_societe AND id = p_charge;
  IF NOT FOUND THEN
    -- effacée dans la transaction (fonction de suppression) : rien à vérifier ;
    -- invisible au contexte quand elle doit exister : refus, jamais un contrôle sauté
    IF p_doit_exister THEN
      RAISE EXCEPTION 'charges_coherente : la charge à contrôler est hors du contexte de la transaction';
    END IF;
    RETURN;
  END IF;
  SELECT count(*), coalesce(sum(ht), 0), coalesce(sum(tva), 0), coalesce(sum(ttc), 0), coalesce(sum(tva_deductible), 0), coalesce(bool_or(tva_a_verifier), false)
    INTO n_lignes, s_ht, s_tva, s_ttc, s_ded, tva_av
    FROM public.lignes_de_charge WHERE societe_id = p_societe AND charge_id = p_charge;
  piece := EXISTS (SELECT 1 FROM public.pieces_de_charge WHERE societe_id = p_societe AND charge_id = p_charge AND retiree_le IS NULL);
  IF c.etat = 'validee' AND EXISTS (SELECT 1 FROM public.fichiers_en_controle_societe f
       WHERE f.societe_id = p_societe AND f.charge_id = p_charge AND f.etat = 'en_controle') THEN
    RAISE EXCEPTION 'charges_coherente : une charge ne se valide pas tant qu''un de ses fichiers est en contrôle';
  END IF;
  IF (c.etat <> 'piece_sans_chiffres' AND n_lignes = 0)
     OR (c.etat = 'piece_sans_chiffres' AND n_lignes > 0)
     OR (c.etat = 'validee' AND c.nature NOT IN ('extourne', 'extourne_avoir') AND NOT piece)
     OR (c.nature IN ('extourne', 'extourne_avoir') AND c.etat <> 'validee')
     OR (c.total_ht, c.total_tva, c.total_ttc, c.total_tva_deductible, c.tva_a_verifier) IS DISTINCT FROM (s_ht, s_tva, s_ttc, s_ded, tva_av) THEN
    RAISE EXCEPTION 'charges_coherente : une charge a ses lignes (sauf une pièce sans chiffres), une charge validée sa pièce, une extourne naît validée, et ses totaux sont ceux de ses lignes';
  END IF;
END $$;
CREATE OR REPLACE FUNCTION public.garde_charges_coherente() RETURNS trigger
  LANGUAGE plpgsql SET search_path = pg_catalog, public, pg_temp AS $$
BEGIN
  PERFORM public.charges_verifier_coherence(NEW.societe_id, NEW.id, true);
  RETURN NULL;
END $$;
CREATE OR REPLACE FUNCTION public.garde_charges_coherente_par_la_charge() RETURNS trigger
  LANGUAGE plpgsql SET search_path = pg_catalog, public, pg_temp AS $$
BEGIN
  IF TG_OP = 'DELETE' THEN
    PERFORM public.charges_verifier_coherence(OLD.societe_id, OLD.charge_id, false);
  ELSE
    PERFORM public.charges_verifier_coherence(NEW.societe_id, NEW.charge_id, true);
  END IF;
  RETURN NULL;
END $$;
REVOKE EXECUTE ON FUNCTION public.garde_charges_validee_figee(), public.garde_charges_validee_jamais_effacee(),
  public.garde_charges_auteurs_lien_actif(), public.garde_charges_type_et_origine(), public.charges_verifier_coherence(bigint, bigint, boolean),
  public.garde_charges_coherente(), public.garde_charges_coherente_par_la_charge() FROM PUBLIC;
-- Appelée par les déclencheurs, sous les droits de qui écrit : seul le rôle de PILIQI l'exécute
GRANT EXECUTE ON FUNCTION public.charges_verifier_coherence(bigint, bigint, boolean) TO piliqi_app;
CREATE TRIGGER charges_validee_figee BEFORE UPDATE ON charges FOR EACH ROW EXECUTE FUNCTION public.garde_charges_validee_figee();
CREATE TRIGGER charges_validee_jamais_effacee BEFORE DELETE ON charges FOR EACH ROW EXECUTE FUNCTION public.garde_charges_validee_jamais_effacee();
CREATE TRIGGER charges_auteurs_lien_actif BEFORE INSERT OR UPDATE ON charges FOR EACH ROW EXECUTE FUNCTION public.garde_charges_auteurs_lien_actif();
CREATE TRIGGER charges_type_et_origine BEFORE INSERT OR UPDATE ON charges FOR EACH ROW EXECUTE FUNCTION public.garde_charges_type_et_origine();
CREATE CONSTRAINT TRIGGER charges_coherente AFTER INSERT OR UPDATE ON charges DEFERRABLE INITIALLY DEFERRED
  FOR EACH ROW EXECUTE FUNCTION public.garde_charges_coherente();

-- =====================================================================
-- 4. pieces_de_charge (rang 137)
-- =====================================================================
CREATE TABLE pieces_de_charge (
  id bigint GENERATED ALWAYS AS IDENTITY,
  uuid uuid NOT NULL DEFAULT uuidv7(),
  societe_id bigint NOT NULL,
  charge_id bigint NOT NULL,
  ordre smallint NOT NULL,
  envoi uuid NOT NULL,
  facture_papier boolean NOT NULL DEFAULT false,
  nom text NOT NULL,
  type_mime text NOT NULL,
  taille bigint NOT NULL,
  compte_dans_la_place boolean NOT NULL,
  empreinte char(64) NOT NULL,
  chemin_original text NOT NULL,
  chemin_affichage text NULL,
  empreinte_affichage char(64) NULL,
  verrouillee_le timestamptz(0) NULL,
  analysee_le timestamptz(0) NOT NULL,
  bloquee_le timestamptz(0) NULL,
  menace text NULL,
  recu_le timestamptz(0) NOT NULL,
  ajoutee_par_id bigint NULL,
  ajoutee_par_cabinet_id bigint NULL,
  ajoutee_cabinet_id bigint NULL,
  ajoutee_lien_id bigint NULL,
  ajoutee_par_nom text NOT NULL,
  retiree_le timestamptz(0) NULL,
  retiree_par_id bigint NULL,
  retiree_par_cabinet_id bigint NULL,
  retiree_cabinet_id bigint NULL,
  retiree_lien_id bigint NULL,
  retiree_par_nom text NULL,
  remplacee_par_id bigint NULL,
  created_at timestamptz(0) NOT NULL,
  updated_at timestamptz(0) NOT NULL,
  CONSTRAINT pieces_de_charge_pkey PRIMARY KEY (id),
  CONSTRAINT pieces_de_charge_uuid_unique UNIQUE (societe_id, uuid),
  CONSTRAINT pieces_de_charge_societe_id_unique UNIQUE (societe_id, id),
  CONSTRAINT pieces_de_charge_ordre_borne CHECK (ordre BETWEEN 1 AND 10),
  CONSTRAINT pieces_de_charge_taille_positive CHECK (taille >= 0),
  CONSTRAINT pieces_de_charge_type_connu CHECK (type_mime IN ('application/pdf', 'image/jpeg', 'image/png', 'image/heic')),
  CONSTRAINT pieces_de_charge_empreintes_lisibles CHECK (empreinte ~ '^[0-9a-f]{64}$' AND (empreinte_affichage IS NULL OR empreinte_affichage ~ '^[0-9a-f]{64}$')),
  CONSTRAINT pieces_de_charge_copie_du_heic CHECK ((type_mime = 'image/heic') = (chemin_affichage IS NOT NULL AND empreinte_affichage IS NOT NULL)),
  CONSTRAINT pieces_de_charge_textes_bornes CHECK (char_length(nom) BETWEEN 1 AND 255 AND char_length(chemin_original) BETWEEN 1 AND 255
    AND (chemin_affichage IS NULL OR char_length(chemin_affichage) BETWEEN 1 AND 255) AND (menace IS NULL OR char_length(menace) BETWEEN 1 AND 255)
    AND char_length(ajoutee_par_nom) BETWEEN 1 AND 120 AND (retiree_par_nom IS NULL OR char_length(retiree_par_nom) BETWEEN 1 AND 120)),
  CONSTRAINT pieces_de_charge_blocage_complet CHECK ((bloquee_le IS NULL) = (menace IS NULL)),
  CONSTRAINT pieces_de_charge_un_auteur CHECK (num_nonnulls(ajoutee_par_id, ajoutee_par_cabinet_id) = 1),
  CONSTRAINT pieces_de_charge_auteur_cabinet_lien CHECK (ajoutee_par_cabinet_id IS NULL OR (ajoutee_cabinet_id IS NOT NULL AND ajoutee_lien_id IS NOT NULL)),
  CONSTRAINT pieces_de_charge_retrait_complet CHECK (
    (retiree_le IS NULL AND num_nonnulls(retiree_par_id, retiree_par_cabinet_id, retiree_cabinet_id, retiree_lien_id, retiree_par_nom) = 0)
    OR (retiree_le IS NOT NULL AND retiree_par_nom IS NOT NULL AND num_nonnulls(retiree_par_id, retiree_par_cabinet_id) = 1)),
  CONSTRAINT pieces_de_charge_retrait_cabinet_lien CHECK (retiree_par_cabinet_id IS NULL OR (retiree_cabinet_id IS NOT NULL AND retiree_lien_id IS NOT NULL)),
  CONSTRAINT pieces_de_charge_remplacee_si_retiree CHECK (remplacee_par_id IS NULL OR retiree_le IS NOT NULL),
  CONSTRAINT pieces_de_charge_societe_fk FOREIGN KEY (societe_id) REFERENCES societes (id) ON DELETE RESTRICT,
  CONSTRAINT pieces_de_charge_charge_fk FOREIGN KEY (societe_id, charge_id) REFERENCES charges (societe_id, id) ON DELETE RESTRICT,
  CONSTRAINT pieces_de_charge_remplacee_par_fk FOREIGN KEY (societe_id, remplacee_par_id) REFERENCES pieces_de_charge (societe_id, id) ON DELETE RESTRICT,
  CONSTRAINT pieces_de_charge_ajoutee_par_fk FOREIGN KEY (societe_id, ajoutee_par_id) REFERENCES users (societe_id, id) ON DELETE RESTRICT,
  CONSTRAINT pieces_de_charge_ajoutee_lien_fk FOREIGN KEY (societe_id, ajoutee_lien_id) REFERENCES liens_cabinet (societe_id, id) ON DELETE RESTRICT,
  CONSTRAINT pieces_de_charge_ajoutee_lien_cabinet_fk FOREIGN KEY (societe_id, ajoutee_lien_id, ajoutee_cabinet_id) REFERENCES liens_cabinet (societe_id, id, cabinet_id) ON DELETE RESTRICT,
  CONSTRAINT pieces_de_charge_ajoutee_par_cabinet_fk FOREIGN KEY (ajoutee_cabinet_id, ajoutee_par_cabinet_id) REFERENCES users (societe_id, id) ON DELETE RESTRICT,
  CONSTRAINT pieces_de_charge_retiree_par_fk FOREIGN KEY (societe_id, retiree_par_id) REFERENCES users (societe_id, id) ON DELETE RESTRICT,
  CONSTRAINT pieces_de_charge_retiree_lien_fk FOREIGN KEY (societe_id, retiree_lien_id) REFERENCES liens_cabinet (societe_id, id) ON DELETE RESTRICT,
  CONSTRAINT pieces_de_charge_retiree_lien_cabinet_fk FOREIGN KEY (societe_id, retiree_lien_id, retiree_cabinet_id) REFERENCES liens_cabinet (societe_id, id, cabinet_id) ON DELETE RESTRICT,
  CONSTRAINT pieces_de_charge_retiree_par_cabinet_fk FOREIGN KEY (retiree_cabinet_id, retiree_par_cabinet_id) REFERENCES users (societe_id, id) ON DELETE RESTRICT
);
CREATE INDEX pieces_de_charge_charge_ordre_idx ON pieces_de_charge (societe_id, charge_id, ordre, id);
CREATE UNIQUE INDEX pieces_de_charge_ordre_unique ON pieces_de_charge (societe_id, charge_id, ordre) WHERE retiree_le IS NULL;
CREATE UNIQUE INDEX pieces_de_charge_meme_fichier_unique ON pieces_de_charge (societe_id, charge_id, empreinte) WHERE retiree_le IS NULL;
CREATE INDEX pieces_de_charge_empreinte_idx ON pieces_de_charge (societe_id, empreinte);
-- Vérification de chaque nuit de la place (vitesse-et-tables-de-totaux.md, l. 97)
CREATE INDEX pieces_de_charge_place_idx ON pieces_de_charge (societe_id) INCLUDE (taille) WHERE compte_dans_la_place;
CREATE INDEX pieces_de_charge_remplacee_par_idx ON pieces_de_charge (societe_id, remplacee_par_id) WHERE remplacee_par_id IS NOT NULL;
CREATE INDEX pieces_de_charge_ajoutee_par_idx ON pieces_de_charge (societe_id, ajoutee_par_id) WHERE ajoutee_par_id IS NOT NULL;
CREATE INDEX pieces_de_charge_ajoutee_lien_idx ON pieces_de_charge (societe_id, ajoutee_lien_id, ajoutee_cabinet_id) WHERE ajoutee_lien_id IS NOT NULL;
CREATE INDEX pieces_de_charge_ajoutee_par_cabinet_idx ON pieces_de_charge (ajoutee_cabinet_id, ajoutee_par_cabinet_id) WHERE ajoutee_par_cabinet_id IS NOT NULL;
CREATE INDEX pieces_de_charge_retiree_par_idx ON pieces_de_charge (societe_id, retiree_par_id) WHERE retiree_par_id IS NOT NULL;
CREATE INDEX pieces_de_charge_retiree_lien_idx ON pieces_de_charge (societe_id, retiree_lien_id, retiree_cabinet_id) WHERE retiree_lien_id IS NOT NULL;
CREATE INDEX pieces_de_charge_retiree_par_cabinet_idx ON pieces_de_charge (retiree_cabinet_id, retiree_par_cabinet_id) WHERE retiree_par_cabinet_id IS NOT NULL;

ALTER TABLE pieces_de_charge ENABLE ROW LEVEL SECURITY;
ALTER TABLE pieces_de_charge FORCE ROW LEVEL SECURITY;
-- Ligne d'une charge : la portée est celle de sa charge (sous-requête lue
-- sous la sécurité de `charges`)
CREATE POLICY pieces_de_charge_lecture ON pieces_de_charge FOR SELECT TO piliqi_app
  USING (societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint
    AND EXISTS (SELECT 1 FROM public.charges c WHERE c.societe_id = pieces_de_charge.societe_id AND c.id = pieces_de_charge.charge_id));
CREATE POLICY pieces_de_charge_ajout ON pieces_de_charge FOR INSERT TO piliqi_app
  WITH CHECK (societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint
    AND EXISTS (SELECT 1 FROM public.charges c WHERE c.societe_id = pieces_de_charge.societe_id AND c.id = pieces_de_charge.charge_id
      AND ((c.etablissement_id IS NULL AND NULLIF(current_setting('piliqi.etablissement_id', true), '') IS NULL)
        OR c.etablissement_id = ANY (string_to_array(NULLIF(current_setting('piliqi.etablissements_ecriture', true), ''), ',')::bigint[]))));
CREATE POLICY pieces_de_charge_modification ON pieces_de_charge FOR UPDATE TO piliqi_app
  USING (societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint
    AND EXISTS (SELECT 1 FROM public.charges c WHERE c.societe_id = pieces_de_charge.societe_id AND c.id = pieces_de_charge.charge_id
      AND ((c.etablissement_id IS NULL AND NULLIF(current_setting('piliqi.etablissement_id', true), '') IS NULL)
        OR c.etablissement_id = ANY (string_to_array(NULLIF(current_setting('piliqi.etablissements_ecriture', true), ''), ',')::bigint[]))))
  WITH CHECK (societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint
    AND EXISTS (SELECT 1 FROM public.charges c WHERE c.societe_id = pieces_de_charge.societe_id AND c.id = pieces_de_charge.charge_id
      AND ((c.etablissement_id IS NULL AND NULLIF(current_setting('piliqi.etablissement_id', true), '') IS NULL)
        OR c.etablissement_id = ANY (string_to_array(NULLIF(current_setting('piliqi.etablissements_ecriture', true), ''), ',')::bigint[]))));
REVOKE ALL ON pieces_de_charge FROM PUBLIC;
GRANT SELECT, INSERT, UPDATE ON pieces_de_charge TO piliqi_app;
GRANT SELECT ON pieces_de_charge TO piliqi_controle;

CREATE OR REPLACE FUNCTION public.garde_pieces_de_charge_jamais_modifiees() RETURNS trigger
  LANGUAGE plpgsql SET search_path = pg_catalog, public, pg_temp AS $$
DECLARE
  etat_charge text;
BEGIN
  IF current_user = 'piliqi_migrations' THEN RETURN NEW; END IF;
  -- le retrait et le remplacement verrouillent la charge ; l'analyse, le blocage et le verrou du fichier non
  IF NEW.retiree_le IS DISTINCT FROM OLD.retiree_le OR NEW.remplacee_par_id IS DISTINCT FROM OLD.remplacee_par_id THEN
    SELECT c.etat INTO etat_charge FROM public.charges c WHERE c.societe_id = OLD.societe_id AND c.id = OLD.charge_id FOR NO KEY UPDATE;
    IF NOT FOUND THEN etat_charge := 'validee'; END IF;
  END IF;
  IF (NEW.id, NEW.uuid, NEW.societe_id, NEW.charge_id, NEW.ordre, NEW.envoi, NEW.facture_papier, NEW.nom, NEW.type_mime, NEW.taille,
      NEW.compte_dans_la_place, NEW.empreinte, NEW.chemin_original, NEW.chemin_affichage, NEW.empreinte_affichage, NEW.recu_le,
      NEW.ajoutee_par_id, NEW.ajoutee_par_cabinet_id, NEW.ajoutee_cabinet_id, NEW.ajoutee_lien_id, NEW.ajoutee_par_nom, NEW.created_at)
     IS DISTINCT FROM
     (OLD.id, OLD.uuid, OLD.societe_id, OLD.charge_id, OLD.ordre, OLD.envoi, OLD.facture_papier, OLD.nom, OLD.type_mime, OLD.taille,
      OLD.compte_dans_la_place, OLD.empreinte, OLD.chemin_original, OLD.chemin_affichage, OLD.empreinte_affichage, OLD.recu_le,
      OLD.ajoutee_par_id, OLD.ajoutee_par_cabinet_id, OLD.ajoutee_cabinet_id, OLD.ajoutee_lien_id, OLD.ajoutee_par_nom, OLD.created_at)
     OR NEW.analysee_le < OLD.analysee_le
     OR (OLD.bloquee_le IS NOT NULL AND (NEW.bloquee_le, NEW.menace) IS DISTINCT FROM (OLD.bloquee_le, OLD.menace))
     OR (OLD.verrouillee_le IS NOT NULL AND NEW.verrouillee_le IS DISTINCT FROM OLD.verrouillee_le)
     OR (OLD.retiree_le IS NOT NULL AND (NEW.retiree_le, NEW.retiree_par_id, NEW.retiree_par_cabinet_id, NEW.retiree_cabinet_id, NEW.retiree_lien_id, NEW.retiree_par_nom)
         IS DISTINCT FROM (OLD.retiree_le, OLD.retiree_par_id, OLD.retiree_par_cabinet_id, OLD.retiree_cabinet_id, OLD.retiree_lien_id, OLD.retiree_par_nom))
     OR (OLD.remplacee_par_id IS NOT NULL AND NEW.remplacee_par_id IS DISTINCT FROM OLD.remplacee_par_id)
     OR (etat_charge = 'validee' AND (OLD.retiree_le IS NULL AND NEW.retiree_le IS NOT NULL OR NEW.remplacee_par_id IS DISTINCT FROM OLD.remplacee_par_id))
     OR (NEW.retiree_le IS DISTINCT FROM OLD.retiree_le AND NOT public.charges_garde_lien_actif(NEW.societe_id, NEW.retiree_lien_id)) THEN
    RAISE EXCEPTION 'pieces_de_charge_jamais_modifiees : un fichier ne change jamais ; seuls avancent son analyse, son blocage, son verrou, et, avant la validation, son retrait';
  END IF;
  RETURN NEW;
END $$;
CREATE OR REPLACE FUNCTION public.garde_pieces_de_charge_ajout() RETURNS trigger
  LANGUAGE plpgsql SET search_path = pg_catalog, public, pg_temp AS $$
DECLARE
  etat_charge text;
BEGIN
  IF current_user = 'piliqi_migrations' THEN RETURN NEW; END IF;
  SELECT c.etat INTO etat_charge FROM public.charges c WHERE c.societe_id = NEW.societe_id AND c.id = NEW.charge_id FOR NO KEY UPDATE;
  IF NOT FOUND OR etat_charge = 'validee'
     OR NOT public.charges_garde_lien_actif(NEW.societe_id, NEW.ajoutee_lien_id)
     OR NEW.retiree_le IS NOT NULL OR NEW.remplacee_par_id IS NOT NULL OR NEW.bloquee_le IS NOT NULL OR NEW.verrouillee_le IS NOT NULL THEN
    RAISE EXCEPTION 'pieces_de_charge_ajout : un fichier se joint avant la validation, par un lien actif pour un comptable, ni retiré, ni bloqué, ni verrouillé';
  END IF;
  RETURN NEW;
END $$;
CREATE OR REPLACE FUNCTION public.garde_pieces_de_charge_jamais_supprimees() RETURNS trigger
  LANGUAGE plpgsql SET search_path = pg_catalog, public, pg_temp AS $$
BEGIN
  IF current_user <> 'piliqi_migrations' THEN
    RAISE EXCEPTION 'pieces_de_charge_jamais_supprimees : un fichier ne s''efface qu''avec sa charge non validée, par la fonction de la base';
  END IF;
  RETURN OLD;
END $$;
REVOKE EXECUTE ON FUNCTION public.garde_pieces_de_charge_jamais_modifiees(), public.garde_pieces_de_charge_ajout(), public.garde_pieces_de_charge_jamais_supprimees() FROM PUBLIC;
CREATE TRIGGER pieces_de_charge_jamais_modifiees BEFORE UPDATE ON pieces_de_charge FOR EACH ROW EXECUTE FUNCTION public.garde_pieces_de_charge_jamais_modifiees();
CREATE TRIGGER pieces_de_charge_ajout BEFORE INSERT ON pieces_de_charge FOR EACH ROW EXECUTE FUNCTION public.garde_pieces_de_charge_ajout();
CREATE TRIGGER pieces_de_charge_jamais_supprimees BEFORE DELETE ON pieces_de_charge FOR EACH ROW EXECUTE FUNCTION public.garde_pieces_de_charge_jamais_supprimees();
CREATE CONSTRAINT TRIGGER charges_coherente_pieces AFTER INSERT OR UPDATE OR DELETE ON pieces_de_charge DEFERRABLE INITIALLY DEFERRED
  FOR EACH ROW EXECUTE FUNCTION public.garde_charges_coherente_par_la_charge();

-- =====================================================================
-- 5. fichiers_en_controle_societe (rang 139)
-- =====================================================================
CREATE TABLE fichiers_en_controle_societe (
  id bigint GENERATED ALWAYS AS IDENTITY,
  uuid uuid NOT NULL DEFAULT uuidv7(),
  societe_id bigint NOT NULL,
  envoi uuid NOT NULL,
  ordre smallint NOT NULL,
  role text NOT NULL,
  charge_id bigint NULL,
  fournisseur_id bigint NULL,
  libelle text NULL,
  facture_papier boolean NOT NULL DEFAULT false,
  nom text NOT NULL,
  taille bigint NOT NULL,
  compte_dans_la_place boolean NOT NULL,
  empreinte char(64) NULL,
  chemin_zone text NOT NULL,
  etat text NOT NULL DEFAULT 'en_controle',
  raison_refus text NULL,
  piece_de_charge_id bigint NULL,
  piece_jointe_fournisseur_id bigint NULL,
  ajoute_par_id bigint NULL,
  ajoute_par_cabinet_id bigint NULL,
  ajoute_cabinet_id bigint NULL,
  ajoute_lien_id bigint NULL,
  ajoute_par_nom text NOT NULL,
  envoye_le timestamptz(0) NOT NULL,
  termine_le timestamptz(0) NULL,
  CONSTRAINT fichiers_en_controle_societe_pkey PRIMARY KEY (id),
  CONSTRAINT fichiers_en_controle_societe_uuid_unique UNIQUE (societe_id, uuid),
  CONSTRAINT fichiers_en_controle_societe_societe_id_unique UNIQUE (societe_id, id),
  CONSTRAINT fichiers_en_controle_societe_envoi_ordre_unique UNIQUE (societe_id, envoi, ordre),
  CONSTRAINT fichiers_en_controle_societe_ordre_borne CHECK (ordre BETWEEN 1 AND 10),
  CONSTRAINT fichiers_en_controle_societe_role_connu CHECK (role IN ('piece_de_charge', 'document_fournisseur')),
  CONSTRAINT fichiers_en_controle_societe_un_seul_document CHECK (
    (role = 'piece_de_charge' AND charge_id IS NOT NULL AND fournisseur_id IS NULL AND piece_jointe_fournisseur_id IS NULL)
    OR (role = 'document_fournisseur' AND fournisseur_id IS NOT NULL AND charge_id IS NULL AND piece_de_charge_id IS NULL)),
  CONSTRAINT fichiers_en_controle_societe_etat_connu CHECK (etat IN ('en_controle', 'accepte', 'refuse')),
  CONSTRAINT fichiers_en_controle_societe_refus_connu CHECK (
    (etat = 'refuse') = (raison_refus IS NOT NULL)
    AND (raison_refus IS NULL OR raison_refus IN ('type', 'taille', 'nombre', 'pdf_dangereux', 'antivirus', 'controle_indisponible', 'heic_non_converti', 'fichier_en_double'))),
  CONSTRAINT fichiers_en_controle_societe_fin_du_controle CHECK ((etat = 'en_controle') = (termine_le IS NULL)),
  CONSTRAINT fichiers_en_controle_societe_empreinte_lisible CHECK (empreinte IS NULL OR empreinte ~ '^[0-9a-f]{64}$'),
  CONSTRAINT fichiers_en_controle_societe_jointe_si_acceptee CHECK (etat = 'accepte' OR (piece_de_charge_id IS NULL AND piece_jointe_fournisseur_id IS NULL)),
  CONSTRAINT fichiers_en_controle_societe_taille_positive CHECK (taille >= 0),
  CONSTRAINT fichiers_en_controle_societe_textes_bornes CHECK (char_length(nom) BETWEEN 1 AND 255 AND char_length(chemin_zone) BETWEEN 1 AND 255
    AND (libelle IS NULL OR char_length(libelle) BETWEEN 1 AND 120) AND char_length(ajoute_par_nom) BETWEEN 1 AND 120),
  CONSTRAINT fichiers_en_controle_societe_un_auteur CHECK (num_nonnulls(ajoute_par_id, ajoute_par_cabinet_id) = 1),
  CONSTRAINT fichiers_en_controle_societe_cabinet_lien CHECK (ajoute_par_cabinet_id IS NULL OR (ajoute_cabinet_id IS NOT NULL AND ajoute_lien_id IS NOT NULL)),
  CONSTRAINT fichiers_en_controle_societe_societe_fk FOREIGN KEY (societe_id) REFERENCES societes (id) ON DELETE RESTRICT,
  CONSTRAINT fichiers_en_controle_societe_charge_fk FOREIGN KEY (societe_id, charge_id) REFERENCES charges (societe_id, id) ON DELETE RESTRICT,
  CONSTRAINT fichiers_en_controle_societe_fournisseur_fk FOREIGN KEY (societe_id, fournisseur_id) REFERENCES fournisseurs (societe_id, id) ON DELETE RESTRICT,
  CONSTRAINT fichiers_en_controle_societe_piece_fk FOREIGN KEY (societe_id, piece_de_charge_id) REFERENCES pieces_de_charge (societe_id, id) ON DELETE RESTRICT,
  CONSTRAINT fichiers_en_controle_societe_piece_jointe_fk FOREIGN KEY (societe_id, piece_jointe_fournisseur_id) REFERENCES pieces_jointes_fournisseurs (societe_id, id) ON DELETE RESTRICT,
  CONSTRAINT fichiers_en_controle_societe_ajoute_par_fk FOREIGN KEY (societe_id, ajoute_par_id) REFERENCES users (societe_id, id) ON DELETE RESTRICT,
  CONSTRAINT fichiers_en_controle_societe_lien_fk FOREIGN KEY (societe_id, ajoute_lien_id) REFERENCES liens_cabinet (societe_id, id) ON DELETE RESTRICT,
  CONSTRAINT fichiers_en_controle_societe_lien_cabinet_fk FOREIGN KEY (societe_id, ajoute_lien_id, ajoute_cabinet_id) REFERENCES liens_cabinet (societe_id, id, cabinet_id) ON DELETE RESTRICT,
  CONSTRAINT fichiers_en_controle_societe_par_cabinet_fk FOREIGN KEY (ajoute_cabinet_id, ajoute_par_cabinet_id) REFERENCES users (societe_id, id) ON DELETE RESTRICT
);
CREATE INDEX fichiers_en_controle_societe_attente_idx ON fichiers_en_controle_societe (societe_id, envoye_le) WHERE etat = 'en_controle';
CREATE INDEX fichiers_en_controle_societe_envoye_le_idx ON fichiers_en_controle_societe (societe_id, envoye_le, id);
CREATE INDEX fichiers_en_controle_societe_place_idx ON fichiers_en_controle_societe (societe_id) INCLUDE (taille)
  WHERE compte_dans_la_place AND etat <> 'refuse' AND piece_de_charge_id IS NULL AND piece_jointe_fournisseur_id IS NULL;
CREATE INDEX fichiers_en_controle_societe_charge_idx ON fichiers_en_controle_societe (societe_id, charge_id) WHERE charge_id IS NOT NULL;
CREATE INDEX fichiers_en_controle_societe_fournisseur_idx ON fichiers_en_controle_societe (societe_id, fournisseur_id) WHERE fournisseur_id IS NOT NULL;
CREATE INDEX fichiers_en_controle_societe_piece_idx ON fichiers_en_controle_societe (societe_id, piece_de_charge_id) WHERE piece_de_charge_id IS NOT NULL;
CREATE INDEX fichiers_en_controle_societe_piece_jointe_idx ON fichiers_en_controle_societe (societe_id, piece_jointe_fournisseur_id) WHERE piece_jointe_fournisseur_id IS NOT NULL;
CREATE INDEX fichiers_en_controle_societe_ajoute_par_idx ON fichiers_en_controle_societe (societe_id, ajoute_par_id) WHERE ajoute_par_id IS NOT NULL;
CREATE INDEX fichiers_en_controle_societe_lien_idx ON fichiers_en_controle_societe (societe_id, ajoute_lien_id, ajoute_cabinet_id) WHERE ajoute_lien_id IS NOT NULL;
CREATE INDEX fichiers_en_controle_societe_par_cabinet_idx ON fichiers_en_controle_societe (ajoute_cabinet_id, ajoute_par_cabinet_id) WHERE ajoute_par_cabinet_id IS NOT NULL;

ALTER TABLE fichiers_en_controle_societe ENABLE ROW LEVEL SECURITY;
ALTER TABLE fichiers_en_controle_societe FORCE ROW LEVEL SECURITY;
CREATE POLICY fichiers_en_controle_societe_lecture ON fichiers_en_controle_societe FOR SELECT TO piliqi_app
  USING (societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint
    AND (CASE WHEN charge_id IS NULL
         THEN NULLIF(current_setting('piliqi.etablissement_id', true), '') IS NULL
         ELSE EXISTS (SELECT 1 FROM public.charges c WHERE c.societe_id = fichiers_en_controle_societe.societe_id AND c.id = fichiers_en_controle_societe.charge_id) END));
CREATE POLICY fichiers_en_controle_societe_ajout ON fichiers_en_controle_societe FOR INSERT TO piliqi_app
  WITH CHECK (societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint
    AND (CASE WHEN charge_id IS NULL
         THEN NULLIF(current_setting('piliqi.etablissement_id', true), '') IS NULL
         ELSE EXISTS (SELECT 1 FROM public.charges c WHERE c.societe_id = fichiers_en_controle_societe.societe_id AND c.id = fichiers_en_controle_societe.charge_id
           AND ((c.etablissement_id IS NULL AND NULLIF(current_setting('piliqi.etablissement_id', true), '') IS NULL)
             OR c.etablissement_id = ANY (string_to_array(NULLIF(current_setting('piliqi.etablissements_ecriture', true), ''), ',')::bigint[]))) END));
CREATE POLICY fichiers_en_controle_societe_modification ON fichiers_en_controle_societe FOR UPDATE TO piliqi_app
  USING (societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint
    AND (CASE WHEN charge_id IS NULL
         THEN NULLIF(current_setting('piliqi.etablissement_id', true), '') IS NULL
         ELSE EXISTS (SELECT 1 FROM public.charges c WHERE c.societe_id = fichiers_en_controle_societe.societe_id AND c.id = fichiers_en_controle_societe.charge_id
           AND ((c.etablissement_id IS NULL AND NULLIF(current_setting('piliqi.etablissement_id', true), '') IS NULL)
             OR c.etablissement_id = ANY (string_to_array(NULLIF(current_setting('piliqi.etablissements_ecriture', true), ''), ',')::bigint[]))) END))
  WITH CHECK (societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint
    AND (CASE WHEN charge_id IS NULL
         THEN NULLIF(current_setting('piliqi.etablissement_id', true), '') IS NULL
         ELSE EXISTS (SELECT 1 FROM public.charges c WHERE c.societe_id = fichiers_en_controle_societe.societe_id AND c.id = fichiers_en_controle_societe.charge_id
           AND ((c.etablissement_id IS NULL AND NULLIF(current_setting('piliqi.etablissement_id', true), '') IS NULL)
             OR c.etablissement_id = ANY (string_to_array(NULLIF(current_setting('piliqi.etablissements_ecriture', true), ''), ',')::bigint[]))) END));
REVOKE ALL ON fichiers_en_controle_societe FROM PUBLIC;
GRANT SELECT, INSERT, UPDATE ON fichiers_en_controle_societe TO piliqi_app;
GRANT SELECT ON fichiers_en_controle_societe TO piliqi_controle;

CREATE OR REPLACE FUNCTION public.garde_fichiers_en_controle_societe_etat_une_fois() RETURNS trigger
  LANGUAGE plpgsql SET search_path = pg_catalog, public, pg_temp AS $$
BEGIN
  IF current_user = 'piliqi_migrations' THEN RETURN NEW; END IF;
  IF (NEW.id, NEW.uuid, NEW.societe_id, NEW.envoi, NEW.ordre, NEW.role, NEW.charge_id, NEW.fournisseur_id, NEW.libelle, NEW.facture_papier,
      NEW.nom, NEW.taille, NEW.compte_dans_la_place, NEW.chemin_zone, NEW.ajoute_par_id, NEW.ajoute_par_cabinet_id, NEW.ajoute_cabinet_id,
      NEW.ajoute_lien_id, NEW.ajoute_par_nom, NEW.envoye_le)
     IS DISTINCT FROM
     (OLD.id, OLD.uuid, OLD.societe_id, OLD.envoi, OLD.ordre, OLD.role, OLD.charge_id, OLD.fournisseur_id, OLD.libelle, OLD.facture_papier,
      OLD.nom, OLD.taille, OLD.compte_dans_la_place, OLD.chemin_zone, OLD.ajoute_par_id, OLD.ajoute_par_cabinet_id, OLD.ajoute_cabinet_id,
      OLD.ajoute_lien_id, OLD.ajoute_par_nom, OLD.envoye_le)
     OR (OLD.etat <> 'en_controle' AND (NEW.etat, NEW.raison_refus, NEW.termine_le, NEW.empreinte) IS DISTINCT FROM (OLD.etat, OLD.raison_refus, OLD.termine_le, OLD.empreinte))
     OR (OLD.piece_de_charge_id IS NOT NULL AND NEW.piece_de_charge_id IS DISTINCT FROM OLD.piece_de_charge_id)
     OR (OLD.piece_jointe_fournisseur_id IS NOT NULL AND NEW.piece_jointe_fournisseur_id IS DISTINCT FROM OLD.piece_jointe_fournisseur_id) THEN
    RAISE EXCEPTION 'fichiers_en_controle_societe_etat_une_fois : un envoi ne change pas ; son contrôle se termine une fois, et il se joint une fois';
  END IF;
  RETURN NEW;
END $$;
CREATE OR REPLACE FUNCTION public.garde_fichiers_en_controle_societe_ajout() RETURNS trigger
  LANGUAGE plpgsql SET search_path = pg_catalog, public, pg_temp AS $$
DECLARE
  etat_charge text;
BEGIN
  IF current_user = 'piliqi_migrations' THEN RETURN NEW; END IF;
  IF NEW.charge_id IS NOT NULL THEN
    SELECT c.etat INTO etat_charge FROM public.charges c WHERE c.societe_id = NEW.societe_id AND c.id = NEW.charge_id FOR NO KEY UPDATE;
    IF NOT FOUND THEN etat_charge := 'validee'; END IF;
  END IF;
  IF NEW.etat <> 'en_controle' OR NEW.piece_de_charge_id IS NOT NULL OR NEW.piece_jointe_fournisseur_id IS NOT NULL
     OR NOT public.charges_garde_lien_actif(NEW.societe_id, NEW.ajoute_lien_id)
     OR etat_charge IS NOT DISTINCT FROM 'validee' THEN
    RAISE EXCEPTION 'fichiers_en_controle_societe_ajout : un fichier entre en contrôle, par un lien actif pour un comptable, jamais pour une charge validée';
  END IF;
  RETURN NEW;
END $$;
CREATE OR REPLACE FUNCTION public.garde_fichiers_en_controle_societe_effaces() RETURNS trigger
  LANGUAGE plpgsql SET search_path = pg_catalog, public, pg_temp AS $$
BEGIN
  IF current_user <> 'piliqi_migrations' THEN
    RAISE EXCEPTION 'fichiers_en_controle_societe_effaces : un envoi ne s''efface que par les fonctions de la base (30 jours, charge supprimée)';
  END IF;
  RETURN OLD;
END $$;
REVOKE EXECUTE ON FUNCTION public.garde_fichiers_en_controle_societe_etat_une_fois(), public.garde_fichiers_en_controle_societe_ajout(), public.garde_fichiers_en_controle_societe_effaces() FROM PUBLIC;
CREATE TRIGGER fichiers_en_controle_societe_etat_une_fois BEFORE UPDATE ON fichiers_en_controle_societe FOR EACH ROW EXECUTE FUNCTION public.garde_fichiers_en_controle_societe_etat_une_fois();
CREATE TRIGGER fichiers_en_controle_societe_ajout BEFORE INSERT ON fichiers_en_controle_societe FOR EACH ROW EXECUTE FUNCTION public.garde_fichiers_en_controle_societe_ajout();
CREATE TRIGGER fichiers_en_controle_societe_effaces BEFORE DELETE ON fichiers_en_controle_societe FOR EACH ROW EXECUTE FUNCTION public.garde_fichiers_en_controle_societe_effaces();

-- =====================================================================
-- 6. lignes_de_charge (rang 171)
-- =====================================================================
CREATE TABLE lignes_de_charge (
  id bigint GENERATED ALWAYS AS IDENTITY,
  uuid uuid NOT NULL DEFAULT uuidv7(),
  societe_id bigint NOT NULL,
  charge_id bigint NOT NULL,
  rang smallint NOT NULL,
  nature text NOT NULL,
  affectation text NULL,
  taux smallint NULL,
  sans_tva boolean NOT NULL DEFAULT false,
  ht bigint NOT NULL,
  taxe_de_la_piece bigint NOT NULL DEFAULT 0,
  tva bigint NOT NULL,
  ttc bigint NOT NULL,
  pourcentage_nature integer NOT NULL,
  prorata_applique integer NULL,
  tva_deductible bigint NOT NULL,
  tva_a_verifier boolean NOT NULL DEFAULT false,
  immobilisation boolean NOT NULL DEFAULT false,
  immeuble boolean NOT NULL DEFAULT false,
  beneficiaire text NULL,
  beneficiaire_cle text COLLATE "C" GENERATED ALWAYS AS (public.sans_casse_ni_accents(beneficiaire)) STORED,
  nature_article text NULL,
  created_at timestamptz(0) NOT NULL,
  updated_at timestamptz(0) NOT NULL,
  CONSTRAINT lignes_de_charge_pkey PRIMARY KEY (id),
  CONSTRAINT lignes_de_charge_uuid_unique UNIQUE (societe_id, uuid),
  CONSTRAINT lignes_de_charge_societe_id_unique UNIQUE (societe_id, id),
  CONSTRAINT lignes_de_charge_rang_unique UNIQUE (societe_id, charge_id, rang),
  CONSTRAINT lignes_de_charge_rang_positif CHECK (rang >= 1),
  CONSTRAINT lignes_de_charge_nature_connue CHECK (nature IN ('toute_la_tva', 'vehicule_tourisme', 'vehicule_tourisme_deductible',
    'vehicule_utilitaire', 'carburant_gazole_essence', 'carburant_gpl_gaz', 'carburant_carbureacteur', 'carburant_electricite',
    'logement', 'logement_gardien', 'transport_personnes', 'transport_personnel_contrat', 'cadeau')),
  CONSTRAINT lignes_de_charge_affectation_connue CHECK (affectation IS NULL OR affectation IN ('taxees', 'exonerees', 'mixte')),
  CONSTRAINT lignes_de_charge_taux_connu CHECK (taux IS NULL OR taux IN (2000, 1300, 1000, 850, 550, 210, 175, 105, 90, 0)),
  CONSTRAINT lignes_de_charge_sans_tva_sans_taux CHECK (sans_tva = (taux IS NULL)),
  CONSTRAINT lignes_de_charge_montants CHECK (ht >= 0 AND tva >= 0 AND ttc = ht + tva AND tva_deductible BETWEEN 0 AND tva
    AND taxe_de_la_piece >= 0 AND taxe_de_la_piece <= ht),
  CONSTRAINT lignes_de_charge_sans_tva_ni_taxe CHECK ((NOT sans_tva OR tva = 0) AND (sans_tva OR taxe_de_la_piece = 0) AND (taux IS DISTINCT FROM 0 OR tva = 0)),
  CONSTRAINT lignes_de_charge_pourcentages_bornes CHECK (pourcentage_nature BETWEEN 0 AND 100 AND (prorata_applique IS NULL OR prorata_applique BETWEEN 0 AND 100)),
  CONSTRAINT lignes_de_charge_prorata_des_mixtes CHECK ((affectation IS NOT DISTINCT FROM 'mixte') = (prorata_applique IS NOT NULL)),
  CONSTRAINT lignes_de_charge_mixte_avec_tva CHECK (affectation IS DISTINCT FROM 'mixte' OR (NOT sans_tva AND taux <> 0)),
  CONSTRAINT lignes_de_charge_immeuble_immobilise CHECK (NOT immeuble OR immobilisation),
  CONSTRAINT lignes_de_charge_cadeau_beneficiaire CHECK ((nature = 'cadeau') = (beneficiaire IS NOT NULL AND nature_article IS NOT NULL)),
  CONSTRAINT lignes_de_charge_textes_bornes CHECK ((beneficiaire IS NULL OR char_length(beneficiaire) BETWEEN 1 AND 120)
    AND (nature_article IS NULL OR char_length(nature_article) BETWEEN 1 AND 80)),
  CONSTRAINT lignes_de_charge_societe_fk FOREIGN KEY (societe_id) REFERENCES societes (id) ON DELETE RESTRICT,
  CONSTRAINT lignes_de_charge_charge_fk FOREIGN KEY (societe_id, charge_id) REFERENCES charges (societe_id, id) ON DELETE RESTRICT
);
CREATE INDEX lignes_de_charge_cadeaux_idx ON lignes_de_charge (societe_id, beneficiaire_cle, nature_article, charge_id) WHERE nature = 'cadeau';
CREATE INDEX lignes_de_charge_immobilisations_idx ON lignes_de_charge (societe_id, charge_id) WHERE immobilisation;
CREATE INDEX lignes_de_charge_mixtes_idx ON lignes_de_charge (societe_id, charge_id) WHERE affectation = 'mixte';

ALTER TABLE lignes_de_charge ENABLE ROW LEVEL SECURITY;
ALTER TABLE lignes_de_charge FORCE ROW LEVEL SECURITY;
CREATE POLICY lignes_de_charge_lecture ON lignes_de_charge FOR SELECT TO piliqi_app
  USING (societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint
    AND EXISTS (SELECT 1 FROM public.charges c WHERE c.societe_id = lignes_de_charge.societe_id AND c.id = lignes_de_charge.charge_id));
CREATE POLICY lignes_de_charge_ajout ON lignes_de_charge FOR INSERT TO piliqi_app
  WITH CHECK (societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint
    AND EXISTS (SELECT 1 FROM public.charges c WHERE c.societe_id = lignes_de_charge.societe_id AND c.id = lignes_de_charge.charge_id
      AND ((c.etablissement_id IS NULL AND NULLIF(current_setting('piliqi.etablissement_id', true), '') IS NULL)
        OR c.etablissement_id = ANY (string_to_array(NULLIF(current_setting('piliqi.etablissements_ecriture', true), ''), ',')::bigint[]))));
CREATE POLICY lignes_de_charge_modification ON lignes_de_charge FOR UPDATE TO piliqi_app
  USING (societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint
    AND EXISTS (SELECT 1 FROM public.charges c WHERE c.societe_id = lignes_de_charge.societe_id AND c.id = lignes_de_charge.charge_id
      AND ((c.etablissement_id IS NULL AND NULLIF(current_setting('piliqi.etablissement_id', true), '') IS NULL)
        OR c.etablissement_id = ANY (string_to_array(NULLIF(current_setting('piliqi.etablissements_ecriture', true), ''), ',')::bigint[]))))
  WITH CHECK (societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint
    AND EXISTS (SELECT 1 FROM public.charges c WHERE c.societe_id = lignes_de_charge.societe_id AND c.id = lignes_de_charge.charge_id
      AND ((c.etablissement_id IS NULL AND NULLIF(current_setting('piliqi.etablissement_id', true), '') IS NULL)
        OR c.etablissement_id = ANY (string_to_array(NULLIF(current_setting('piliqi.etablissements_ecriture', true), ''), ',')::bigint[]))));
CREATE POLICY lignes_de_charge_suppression ON lignes_de_charge FOR DELETE TO piliqi_app
  USING (societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint
    AND EXISTS (SELECT 1 FROM public.charges c WHERE c.societe_id = lignes_de_charge.societe_id AND c.id = lignes_de_charge.charge_id
      AND ((c.etablissement_id IS NULL AND NULLIF(current_setting('piliqi.etablissement_id', true), '') IS NULL)
        OR c.etablissement_id = ANY (string_to_array(NULLIF(current_setting('piliqi.etablissements_ecriture', true), ''), ',')::bigint[]))));
REVOKE ALL ON lignes_de_charge FROM PUBLIC;
GRANT SELECT, INSERT, UPDATE, DELETE ON lignes_de_charge TO piliqi_app;
GRANT SELECT ON lignes_de_charge TO piliqi_controle;

CREATE OR REPLACE FUNCTION public.garde_lignes_de_charge_d_une_charge_validee() RETURNS trigger
  LANGUAGE plpgsql SET search_path = pg_catalog, public, pg_temp AS $$
DECLARE
  s bigint; c bigint; etat_charge text;
BEGIN
  IF current_user = 'piliqi_migrations' THEN
    IF TG_OP = 'DELETE' THEN RETURN OLD; END IF; RETURN NEW;
  END IF;
  IF TG_OP = 'DELETE' THEN s := OLD.societe_id; c := OLD.charge_id; ELSE s := NEW.societe_id; c := NEW.charge_id; END IF;
  -- verrou de la charge : une validation qui se fait en même temps attend, ou fait attendre ce geste
  SELECT x.etat INTO etat_charge FROM public.charges x WHERE x.societe_id = s AND x.id = c FOR NO KEY UPDATE;
  IF NOT FOUND OR etat_charge = 'validee'
     OR (TG_OP = 'UPDATE' AND (NEW.societe_id, NEW.charge_id, NEW.uuid, NEW.created_at) IS DISTINCT FROM (OLD.societe_id, OLD.charge_id, OLD.uuid, OLD.created_at)) THEN
    RAISE EXCEPTION 'lignes_de_charge_d_une_charge_validee : les lignes d''une charge validée ne changent plus ; une ligne reste à sa charge';
  END IF;
  IF TG_OP = 'DELETE' THEN RETURN OLD; END IF;
  RETURN NEW;
END $$;
REVOKE EXECUTE ON FUNCTION public.garde_lignes_de_charge_d_une_charge_validee() FROM PUBLIC;
CREATE TRIGGER lignes_de_charge_d_une_charge_validee BEFORE INSERT OR UPDATE OR DELETE ON lignes_de_charge
  FOR EACH ROW EXECUTE FUNCTION public.garde_lignes_de_charge_d_une_charge_validee();
CREATE CONSTRAINT TRIGGER charges_coherente_lignes AFTER INSERT OR UPDATE OR DELETE ON lignes_de_charge DEFERRABLE INITIALLY DEFERRED
  FOR EACH ROW EXECUTE FUNCTION public.garde_charges_coherente_par_la_charge();

-- =====================================================================
-- 7. Fonctions de la base (SECURITY DEFINER) et politiques du rôle des
--    migrations qu'elles demandent
-- =====================================================================
-- 7.1 Suppression d'une charge non validée, avec ses lignes, ses pièces
--     et ses envois (conservation-et-effacements.md, l. 46)
CREATE POLICY charges_suppression_fn_lecture ON charges FOR SELECT TO piliqi_migrations
  USING (societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint);
CREATE POLICY charges_suppression_fn_verrou ON charges FOR UPDATE TO piliqi_migrations
  USING (societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint AND etat <> 'validee'
    AND ((etablissement_id IS NULL AND NULLIF(current_setting('piliqi.etablissement_id', true), '') IS NULL)
      OR etablissement_id = ANY (string_to_array(NULLIF(current_setting('piliqi.etablissements_ecriture', true), ''), ',')::bigint[])))
  WITH CHECK (false);
CREATE POLICY charges_suppression_fn ON charges FOR DELETE TO piliqi_migrations
  USING (societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint AND etat <> 'validee'
    AND ((etablissement_id IS NULL AND NULLIF(current_setting('piliqi.etablissement_id', true), '') IS NULL)
      OR etablissement_id = ANY (string_to_array(NULLIF(current_setting('piliqi.etablissements_ecriture', true), ''), ',')::bigint[])));
CREATE POLICY lignes_de_charge_suppression_fn_lecture ON lignes_de_charge FOR SELECT TO piliqi_migrations
  USING (societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint);
CREATE POLICY lignes_de_charge_suppression_fn ON lignes_de_charge FOR DELETE TO piliqi_migrations
  USING (societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint
    AND EXISTS (SELECT 1 FROM public.charges c WHERE c.societe_id = lignes_de_charge.societe_id AND c.id = lignes_de_charge.charge_id AND c.etat <> 'validee'));
CREATE POLICY pieces_de_charge_suppression_fn_lecture ON pieces_de_charge FOR SELECT TO piliqi_migrations
  USING (societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint);
CREATE POLICY pieces_de_charge_suppression_fn ON pieces_de_charge FOR DELETE TO piliqi_migrations
  USING (societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint
    AND EXISTS (SELECT 1 FROM public.charges c WHERE c.societe_id = pieces_de_charge.societe_id AND c.id = pieces_de_charge.charge_id AND c.etat <> 'validee'));
CREATE POLICY fichiers_en_controle_societe_fn_lecture ON fichiers_en_controle_societe FOR SELECT TO piliqi_migrations
  USING (societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint);
CREATE POLICY fichiers_en_controle_societe_suppression_fn ON fichiers_en_controle_societe FOR DELETE TO piliqi_migrations
  USING (societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint
    AND (envoye_le < now() - interval '30 days'
      OR EXISTS (SELECT 1 FROM public.charges c WHERE c.societe_id = fichiers_en_controle_societe.societe_id AND c.id = fichiers_en_controle_societe.charge_id AND c.etat <> 'validee')));

CREATE OR REPLACE FUNCTION public.supprimer_charge_non_validee(p_charge uuid)
  RETURNS TABLE (chemin text, taille bigint, compte_dans_la_place boolean)
  LANGUAGE plpgsql SECURITY DEFINER SET search_path = pg_catalog, public, pg_temp AS $$
DECLARE
  la_charge record;
BEGIN
  SELECT c.id, c.societe_id INTO la_charge FROM public.charges c
   WHERE c.societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint AND c.uuid = p_charge
   FOR UPDATE;
  IF NOT FOUND THEN
    RAISE EXCEPTION 'supprimer_charge_non_validee : charge introuvable, validée ou hors de votre portée';
  END IF;
  RETURN QUERY
    SELECT p.chemin_original, p.taille, p.compte_dans_la_place FROM public.pieces_de_charge p
     WHERE p.societe_id = la_charge.societe_id AND p.charge_id = la_charge.id
    UNION ALL
    -- copie en JPEG d'un HEIC : faite par PILIQI, effacée avec lui, jamais comptée
    SELECT p.chemin_affichage, 0::bigint, false FROM public.pieces_de_charge p
     WHERE p.societe_id = la_charge.societe_id AND p.charge_id = la_charge.id AND p.chemin_affichage IS NOT NULL
    UNION ALL
    SELECT f.chemin_zone, f.taille, f.compte_dans_la_place FROM public.fichiers_en_controle_societe f
     WHERE f.societe_id = la_charge.societe_id AND f.charge_id = la_charge.id AND f.piece_de_charge_id IS NULL AND f.etat <> 'refuse';
  DELETE FROM public.fichiers_en_controle_societe f WHERE f.societe_id = la_charge.societe_id AND f.charge_id = la_charge.id;
  DELETE FROM public.pieces_de_charge p WHERE p.societe_id = la_charge.societe_id AND p.charge_id = la_charge.id;
  DELETE FROM public.lignes_de_charge l WHERE l.societe_id = la_charge.societe_id AND l.charge_id = la_charge.id;
  DELETE FROM public.charges c WHERE c.societe_id = la_charge.societe_id AND c.id = la_charge.id;
END $$;
REVOKE EXECUTE ON FUNCTION public.supprimer_charge_non_validee(uuid) FROM PUBLIC;
GRANT EXECUTE ON FUNCTION public.supprimer_charge_non_validee(uuid) TO piliqi_app;

-- 7.2 Effacement des envois de plus de 30 jours (conservation-et-effacements.md, l. 41)
CREATE OR REPLACE FUNCTION public.effacer_envois_de_charges_echus()
  RETURNS TABLE (chemin text, taille bigint, compte_dans_la_place boolean, a_effacer boolean)
  LANGUAGE plpgsql SECURITY DEFINER SET search_path = pg_catalog, public, pg_temp AS $$
BEGIN
  IF NULLIF(current_setting('piliqi.societe_id', true), '') IS NULL THEN
    RAISE EXCEPTION 'effacer_envois_de_charges_echus : sans société, rien ne s''efface';
  END IF;
  RETURN QUERY
    DELETE FROM public.fichiers_en_controle_societe f
     WHERE f.societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint
       AND f.envoye_le < now() - interval '30 days' AND f.etat <> 'en_controle'
    RETURNING f.chemin_zone, f.taille, f.compte_dans_la_place,
      (f.etat = 'accepte' AND f.piece_de_charge_id IS NULL AND f.piece_jointe_fournisseur_id IS NULL);
END $$;
REVOKE EXECUTE ON FUNCTION public.effacer_envois_de_charges_echus() FROM PUBLIC;
GRANT EXECUTE ON FUNCTION public.effacer_envois_de_charges_echus() TO piliqi_app;

-- 7.3 Lectures du cabinet lié dans le dossier de son client
--     (isolation-espace-de-la-societe.md, l. 64 ; isolation-cabinets.md, l. 23, 33 et 35).
--     Le contexte est celui de l'espace du cabinet : piliqi.societe_id = le cabinet.
--     Le lien se lit par la fonction de societe/cabinet-comptable ; elle est écrite ici
--     en squelette pour l'essai (lien actif, cabinet du contexte, « Charges » accordées).
CREATE OR REPLACE FUNCTION public.lien_actif_du_cabinet_pour_les_charges(p_lien uuid)
  RETURNS TABLE (lien_id bigint, societe_id bigint, tous_les_etablissements boolean)
  LANGUAGE sql STABLE SECURITY DEFINER SET search_path = pg_catalog, public, pg_temp AS $$
  SELECT l.id, l.societe_id, l.tous_les_etablissements FROM public.liens_cabinet l
   WHERE l.uuid = p_lien
     AND l.cabinet_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint
     AND l.etat = 'actif' AND EXISTS (SELECT 1 FROM public.autorisations_cabinet a WHERE a.societe_id = l.societe_id AND a.lien_id = l.id AND a.autorisation = 'charges')
$$;
REVOKE EXECUTE ON FUNCTION public.lien_actif_du_cabinet_pour_les_charges(uuid) FROM PUBLIC;

-- Lecture, par le rôle des migrations, des seules lignes qu'un lien actif ouvre
CREATE POLICY charges_lecture_par_le_lien_fn ON charges FOR SELECT TO piliqi_migrations
  USING (EXISTS (SELECT 1 FROM public.liens_cabinet l
    WHERE l.societe_id = charges.societe_id
      AND l.cabinet_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint
      AND l.etat = 'actif' AND EXISTS (SELECT 1 FROM public.autorisations_cabinet a WHERE a.societe_id = l.societe_id AND a.lien_id = l.id AND a.autorisation = 'charges')
      AND (charges.etablissement_id IS NULL OR l.tous_les_etablissements
        OR EXISTS (SELECT 1 FROM public.etablissements_cabinet e WHERE e.societe_id = l.societe_id AND e.lien_id = l.id AND e.etablissement_id = charges.etablissement_id))));
CREATE POLICY lignes_de_charge_lecture_par_le_lien_fn ON lignes_de_charge FOR SELECT TO piliqi_migrations
  USING (EXISTS (SELECT 1 FROM public.charges c WHERE c.societe_id = lignes_de_charge.societe_id AND c.id = lignes_de_charge.charge_id));
CREATE POLICY pieces_de_charge_lecture_par_le_lien_fn ON pieces_de_charge FOR SELECT TO piliqi_migrations
  USING (EXISTS (SELECT 1 FROM public.charges c WHERE c.societe_id = pieces_de_charge.societe_id AND c.id = pieces_de_charge.charge_id));
CREATE POLICY types_de_charge_lecture_par_le_lien_fn ON types_de_charge_de_la_societe FOR SELECT TO piliqi_migrations
  USING (EXISTS (SELECT 1 FROM public.liens_cabinet l WHERE l.societe_id = types_de_charge_de_la_societe.societe_id
    AND l.cabinet_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint AND l.etat = 'actif' AND EXISTS (SELECT 1 FROM public.autorisations_cabinet a WHERE a.societe_id = l.societe_id AND a.lien_id = l.id AND a.autorisation = 'charges')));

-- Liste du mois (50 par page, curseur par uuid), filtres de la page
CREATE OR REPLACE FUNCTION public.charges_du_lien_du_mois(p_lien uuid, p_mois date, p_etablissement uuid,
    p_toute_la_societe_seulement boolean, p_vue text, p_apres uuid)
  RETURNS TABLE (uuid uuid, etablissement_uuid uuid, etat text, nature text, origine text, type text, type_de_la_societe_uuid uuid,
                 fournisseur text, numero_piece text, date_piece date, date_paiement date, mois_tva date, mois_tva_fixe boolean,
                 autoliquidation text, total_ht bigint, total_tva bigint, total_ttc bigint, total_tva_deductible bigint,
                 tva_a_verifier boolean, deposee_par_nom text, validee_par text, validee_par_nom text, validee_le timestamptz,
                 motif_renvoi text, renvoyee_le timestamptz)
  LANGUAGE plpgsql STABLE SECURITY DEFINER SET search_path = pg_catalog, public, pg_temp AS $$
DECLARE
  le_lien record; l_etab bigint; a_type text; a_date date; a_id bigint;
BEGIN
  SELECT * INTO le_lien FROM public.lien_actif_du_cabinet_pour_les_charges(p_lien);
  IF NOT FOUND OR p_vue NOT IN ('toutes', 'a_valider', 'renvoyees') THEN RETURN; END IF;
  IF p_etablissement IS NOT NULL THEN
    SELECT e.id INTO l_etab FROM public.etablissements e WHERE e.societe_id = le_lien.societe_id AND e.uuid = p_etablissement;
    IF NOT FOUND THEN RETURN; END IF;
  END IF;
  IF p_apres IS NOT NULL THEN
    SELECT c.type, c.date_piece, c.id INTO a_type, a_date, a_id FROM public.charges c WHERE c.societe_id = le_lien.societe_id AND c.uuid = p_apres;
    IF NOT FOUND THEN RETURN; END IF;
  END IF;
  RETURN QUERY
    SELECT c.uuid, e.uuid, c.etat, c.nature, c.origine, c.type, t.uuid, c.fournisseur, c.numero_piece, c.date_piece, c.date_paiement,
           c.mois_tva, c.mois_tva_fixe, c.autoliquidation, c.total_ht, c.total_tva, c.total_ttc, c.total_tva_deductible, c.tva_a_verifier,
           c.deposee_par_nom, c.validee_par, c.validee_par_nom, c.validee_le, c.motif_renvoi, c.renvoyee_le
      FROM public.charges c
      LEFT JOIN public.etablissements e ON e.societe_id = c.societe_id AND e.id = c.etablissement_id
      LEFT JOIN public.types_de_charge_de_la_societe t ON t.societe_id = c.societe_id AND t.id = c.type_de_la_societe_id
     WHERE c.societe_id = le_lien.societe_id AND c.mois_tva = p_mois
       AND (c.etablissement_id IS NULL OR le_lien.tous_les_etablissements
         OR EXISTS (SELECT 1 FROM public.etablissements_cabinet x WHERE x.societe_id = le_lien.societe_id AND x.lien_id = le_lien.lien_id AND x.etablissement_id = c.etablissement_id))
       AND (l_etab IS NULL OR c.etablissement_id = l_etab)
       AND (NOT coalesce(p_toute_la_societe_seulement, false) OR c.etablissement_id IS NULL)
       AND (p_vue = 'toutes' OR (p_vue = 'a_valider' AND c.etat IN ('a_valider', 'piece_sans_chiffres')) OR (p_vue = 'renvoyees' AND c.etat = 'renvoyee'))
       -- curseur dans l'ordre de l'index (type, les charges sans type à la fin, date, id)
       AND (p_apres IS NULL
         OR (a_type IS NULL AND c.type IS NULL AND (c.date_piece, c.id) > (a_date, a_id))
         OR (a_type IS NOT NULL AND (c.type IS NULL OR c.type > a_type OR (c.type = a_type AND (c.date_piece, c.id) > (a_date, a_id)))))
     ORDER BY c.type NULLS LAST, c.date_piece, c.id
     LIMIT 50;
END $$;
REVOKE EXECUTE ON FUNCTION public.charges_du_lien_du_mois(uuid, date, uuid, boolean, text, uuid) FROM PUBLIC;
GRANT EXECUTE ON FUNCTION public.charges_du_lien_du_mois(uuid, date, uuid, boolean, text, uuid) TO piliqi_app;

-- Grille « type de charge × mois » et tuiles de l'année : une ligne par type, mois et état,
-- l'extourne d'une charge et l'avoir comptés en moins, l'extourne d'un avoir en plus
CREATE OR REPLACE FUNCTION public.grille_des_charges_du_lien(p_lien uuid, p_annee integer, p_etablissement uuid, p_toute_la_societe_seulement boolean)
  RETURNS TABLE (type text, type_de_la_societe_uuid uuid, mois date, etat text, nombre bigint,
                 total_ht bigint, total_tva bigint, total_ttc bigint, total_tva_deductible bigint)
  LANGUAGE plpgsql STABLE SECURITY DEFINER SET search_path = pg_catalog, public, pg_temp AS $$
DECLARE
  le_lien record; l_etab bigint;
BEGIN
  SELECT * INTO le_lien FROM public.lien_actif_du_cabinet_pour_les_charges(p_lien);
  IF NOT FOUND THEN RETURN; END IF;
  IF p_etablissement IS NOT NULL THEN
    SELECT e.id INTO l_etab FROM public.etablissements e WHERE e.societe_id = le_lien.societe_id AND e.uuid = p_etablissement;
    IF NOT FOUND THEN RETURN; END IF;
  END IF;
  RETURN QUERY
    SELECT c.type, t.uuid, c.mois_tva, c.etat, count(*),
           sum(CASE WHEN c.nature IN ('charge', 'extourne_avoir') THEN c.total_ht ELSE -c.total_ht END)::bigint,
           sum(CASE WHEN c.nature IN ('charge', 'extourne_avoir') THEN c.total_tva ELSE -c.total_tva END)::bigint,
           sum(CASE WHEN c.nature IN ('charge', 'extourne_avoir') THEN c.total_ttc ELSE -c.total_ttc END)::bigint,
           sum(CASE WHEN c.nature IN ('charge', 'extourne_avoir') THEN c.total_tva_deductible ELSE -c.total_tva_deductible END)::bigint
      FROM public.charges c
      LEFT JOIN public.types_de_charge_de_la_societe t ON t.societe_id = c.societe_id AND t.id = c.type_de_la_societe_id
     WHERE c.societe_id = le_lien.societe_id
       AND c.mois_tva >= make_date(p_annee, 1, 1) AND c.mois_tva < make_date(p_annee + 1, 1, 1)
       AND (c.etablissement_id IS NULL OR le_lien.tous_les_etablissements
         OR EXISTS (SELECT 1 FROM public.etablissements_cabinet x WHERE x.societe_id = le_lien.societe_id AND x.lien_id = le_lien.lien_id AND x.etablissement_id = c.etablissement_id))
       AND (l_etab IS NULL OR c.etablissement_id = l_etab)
       AND (NOT coalesce(p_toute_la_societe_seulement, false) OR c.etablissement_id IS NULL)
     GROUP BY c.type, t.uuid, c.mois_tva, c.etat;
END $$;
REVOKE EXECUTE ON FUNCTION public.grille_des_charges_du_lien(uuid, integer, uuid, boolean) FROM PUBLIC;
GRANT EXECUTE ON FUNCTION public.grille_des_charges_du_lien(uuid, integer, uuid, boolean) TO piliqi_app;

-- Une charge ouverte, ses lignes et ses fichiers (sans la pièce d'une facture de PILIQI
-- quand le lien n'ouvre pas tous les établissements)
CREATE OR REPLACE FUNCTION public.lignes_d_une_charge_du_lien(p_lien uuid, p_charge uuid)
  RETURNS TABLE (uuid uuid, rang smallint, nature text, affectation text, taux smallint, sans_tva boolean, ht bigint, taxe_de_la_piece bigint,
                 tva bigint, ttc bigint, pourcentage_nature integer, prorata_applique integer, tva_deductible bigint, tva_a_verifier boolean,
                 immobilisation boolean, immeuble boolean, beneficiaire text, nature_article text)
  LANGUAGE plpgsql STABLE SECURITY DEFINER SET search_path = pg_catalog, public, pg_temp AS $$
DECLARE
  le_lien record;
BEGIN
  SELECT * INTO le_lien FROM public.lien_actif_du_cabinet_pour_les_charges(p_lien);
  IF NOT FOUND THEN RETURN; END IF;
  RETURN QUERY
    SELECT l.uuid, l.rang, l.nature, l.affectation, l.taux, l.sans_tva, l.ht, l.taxe_de_la_piece, l.tva, l.ttc, l.pourcentage_nature,
           l.prorata_applique, l.tva_deductible, l.tva_a_verifier, l.immobilisation, l.immeuble, l.beneficiaire, l.nature_article
      FROM public.charges c JOIN public.lignes_de_charge l ON l.societe_id = c.societe_id AND l.charge_id = c.id
     WHERE c.societe_id = le_lien.societe_id AND c.uuid = p_charge
       AND (c.etablissement_id IS NULL OR le_lien.tous_les_etablissements
         OR EXISTS (SELECT 1 FROM public.etablissements_cabinet x WHERE x.societe_id = le_lien.societe_id AND x.lien_id = le_lien.lien_id AND x.etablissement_id = c.etablissement_id))
     ORDER BY l.rang;
END $$;
REVOKE EXECUTE ON FUNCTION public.lignes_d_une_charge_du_lien(uuid, uuid) FROM PUBLIC;
GRANT EXECUTE ON FUNCTION public.lignes_d_une_charge_du_lien(uuid, uuid) TO piliqi_app;

CREATE OR REPLACE FUNCTION public.fichiers_d_une_charge_du_lien(p_lien uuid, p_charge uuid)
  RETURNS TABLE (uuid uuid, ordre smallint, nom text, type_mime text, taille bigint, chemin_original text, chemin_affichage text,
                 bloquee boolean, ajoutee_par_nom text, recu_le timestamptz, retiree_le timestamptz, retiree_par_nom text)
  LANGUAGE plpgsql STABLE SECURITY DEFINER SET search_path = pg_catalog, public, pg_temp AS $$
DECLARE
  le_lien record;
BEGIN
  SELECT * INTO le_lien FROM public.lien_actif_du_cabinet_pour_les_charges(p_lien);
  IF NOT FOUND THEN RETURN; END IF;
  RETURN QUERY
    SELECT p.uuid, p.ordre, p.nom, p.type_mime, p.taille, p.chemin_original, p.chemin_affichage, p.bloquee_le IS NOT NULL,
           p.ajoutee_par_nom, p.recu_le, p.retiree_le, p.retiree_par_nom
      FROM public.charges c JOIN public.pieces_de_charge p ON p.societe_id = c.societe_id AND p.charge_id = c.id
     WHERE c.societe_id = le_lien.societe_id AND c.uuid = p_charge
       AND (NOT c.facture_de_piliqi OR le_lien.tous_les_etablissements)
       AND (c.etablissement_id IS NULL OR le_lien.tous_les_etablissements
         OR EXISTS (SELECT 1 FROM public.etablissements_cabinet x WHERE x.societe_id = le_lien.societe_id AND x.lien_id = le_lien.lien_id AND x.etablissement_id = c.etablissement_id))
     ORDER BY p.ordre, p.id;
END $$;
REVOKE EXECUTE ON FUNCTION public.fichiers_d_une_charge_du_lien(uuid, uuid) FROM PUBLIC;
GRANT EXECUTE ON FUNCTION public.fichiers_d_une_charge_du_lien(uuid, uuid) TO piliqi_app;

-- Nombre de charges à valider de chaque client lié, par établissement que le lien ouvre
-- et pour « Toute la société » (accueil et tableau de bord du cabinet)
CREATE OR REPLACE FUNCTION public.charges_a_valider_des_liens_du_cabinet()
  RETURNS TABLE (lien_uuid uuid, etablissement_uuid uuid, nombre bigint, pieces_sans_chiffres bigint)
  LANGUAGE sql STABLE SECURITY DEFINER SET search_path = pg_catalog, public, pg_temp AS $$
  SELECT l.uuid, e.uuid, count(*), count(*) FILTER (WHERE c.etat = 'piece_sans_chiffres')
    FROM public.liens_cabinet l
    JOIN public.charges c ON c.societe_id = l.societe_id AND c.etat IN ('a_valider', 'piece_sans_chiffres')
    LEFT JOIN public.etablissements e ON e.societe_id = c.societe_id AND e.id = c.etablissement_id
   WHERE l.cabinet_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint
     AND l.etat = 'actif' AND EXISTS (SELECT 1 FROM public.autorisations_cabinet a WHERE a.societe_id = l.societe_id AND a.lien_id = l.id AND a.autorisation = 'charges')
     AND (c.etablissement_id IS NULL OR l.tous_les_etablissements
       OR EXISTS (SELECT 1 FROM public.etablissements_cabinet x WHERE x.societe_id = l.societe_id AND x.lien_id = l.id AND x.etablissement_id = c.etablissement_id))
   GROUP BY l.uuid, e.uuid
$$;
REVOKE EXECUTE ON FUNCTION public.charges_a_valider_des_liens_du_cabinet() FROM PUBLIC;
GRANT EXECUTE ON FUNCTION public.charges_a_valider_des_liens_du_cabinet() TO piliqi_app;

RESET ROLE;
-- =====================================================================
-- 8. Essais (données d'essai fictives ; le rôle de PILIQI sous la
--    sécurité au niveau des lignes, le rôle du contrôle pour l'isolation)
-- =====================================================================
INSERT INTO societes (type) VALUES ('entreprise'), ('entreprise'), ('cabinet');          -- 1 = A, 2 = B, 3 = cabinet C
INSERT INTO users (societe_id, nom) VALUES (1, 'Propriétaire A'), (1, 'Responsable A'), (2, 'Propriétaire B'),
  (3, 'Collaborateur C'), (1, 'Expert déclaré de A');                                     -- 1 à 5
INSERT INTO etablissements (societe_id) VALUES (1), (1), (2);                             -- 1, 2 de A ; 3 de B
INSERT INTO liens_cabinet (societe_id, cabinet_id, etat, tous_les_etablissements) VALUES
  (1, 3, 'actif', false),      -- 1 : C suit A, ouvre l'établissement 1 et « Toute la société »
  (1, NULL, 'declare', false), -- 2 : déclaration en cours de l'expert-comptable de A
  (2, 3, 'termine', true),     -- 3 : lien fini de C avec B
  (1, 3, 'termine', true);     -- 4 : ancien lien fini de C avec A
INSERT INTO autorisations_cabinet VALUES (1, 1, 'charges'), (1, 2, 'charges'), (2, 3, 'charges'), (1, 4, 'charges');
INSERT INTO etablissements_cabinet VALUES (1, 1, 1), (1, 2, 1), (1, 2, 2);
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
INSERT INTO pieces_de_charge (societe_id, charge_id, ordre, envoi, nom, type_mime, taille, compte_dans_la_place, empreinte, chemin_original,
  chemin_affichage, empreinte_affichage, analysee_le, recu_le, ajoutee_par_id, ajoutee_par_nom, created_at, updated_at)
  VALUES (1, current_setting('essai.c3')::bigint, 2, uuidv7(), 'verso.heic', 'image/heic', 9000, true, repeat('c', 64), 'societe-1/ccc.heic',
  'societe-1/ccc.jpg', repeat('9', 64), now(), now(), 1, 'Propriétaire A', now(), now());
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
  VALUES (1, :n1, 1, uuidv7(), 'bail-lisible.pdf', 'application/pdf', 2100, false, repeat('f', 64), 'societe-1/fff.pdf', now(), now(), 1, 'Propriétaire A', now(), now());
UPDATE charges SET etat = 'validee', validee_par = 'proprietaire', validee_par_id = 1, validee_par_nom = 'Propriétaire A', validee_le = now(), updated_at = now() WHERE id = :n1;
COMMIT;
DO $$ BEGIN RAISE NOTICE 'OK E6 : extourne et charge nouvelle liées à la charge corrigée'; END $$;

-- E10 avoir du fournisseur sur la charge nouvelle, validé en mai, puis corrigé : extourne de l'avoir (extourne_avoir, comptée en plus)
BEGIN;
INSERT INTO charges (societe_id, etablissement_id, nature, charge_d_origine_id, etat, origine, type, fournisseur, numero_piece, date_piece, mois_tva,
  mois_tva_fixe, total_ht, total_tva, total_ttc, total_tva_deductible, deposee_par_id, deposee_par_nom, created_at, updated_at)
  VALUES (1, NULL, 'avoir', :n1, 'a_valider', 'client', 'loyer', 'SCI Les Tilleuls', 'AV-001', '2027-05-15', '2027-05-01', true,
  10000, 2000, 12000, 2000, 1, 'Propriétaire A', now(), now()) RETURNING id AS av1 \gset
INSERT INTO lignes_de_charge (societe_id, charge_id, rang, nature, taux, ht, tva, ttc, pourcentage_nature, tva_deductible, created_at, updated_at)
  VALUES (1, :av1, 1, 'toute_la_tva', 2000, 10000, 2000, 12000, 100, 2000, now(), now());
INSERT INTO pieces_de_charge (societe_id, charge_id, ordre, envoi, nom, type_mime, taille, compte_dans_la_place, empreinte, chemin_original,
  analysee_le, recu_le, ajoutee_par_id, ajoutee_par_nom, created_at, updated_at)
  VALUES (1, :av1, 1, uuidv7(), 'avoir.pdf', 'application/pdf', 900, false, repeat('9', 64), 'societe-1/av1.pdf', now(), now(), 1, 'Propriétaire A', now(), now());
UPDATE charges SET etat = 'validee', validee_par = 'proprietaire', validee_par_id = 1, validee_par_nom = 'Propriétaire A', validee_le = now(), updated_at = now() WHERE id = :av1;
COMMIT;
BEGIN;
INSERT INTO charges (societe_id, etablissement_id, nature, charge_d_origine_id, motif_correction, etat, origine, type, fournisseur, numero_piece, date_piece,
  mois_tva, mois_tva_fixe, total_ht, total_tva, total_ttc, total_tva_deductible, deposee_par_id, deposee_par_nom, created_at, updated_at)
  VALUES (1, NULL, 'extourne_avoir', :av1, 'Avoir saisi en double', 'a_valider', 'client', 'loyer', 'SCI Les Tilleuls', 'AV-001', '2027-05-15', '2027-05-01', true,
  10000, 2000, 12000, 2000, 1, 'Propriétaire A', now(), now()) RETURNING id AS ex_av1 \gset
INSERT INTO lignes_de_charge (societe_id, charge_id, rang, nature, taux, ht, tva, ttc, pourcentage_nature, tva_deductible, created_at, updated_at)
  VALUES (1, :ex_av1, 1, 'toute_la_tva', 2000, 10000, 2000, 12000, 100, 2000, now(), now());
UPDATE charges SET etat = 'validee', validee_par = 'proprietaire', validee_par_id = 1, validee_par_nom = 'Propriétaire A', validee_le = now(), updated_at = now() WHERE id = :ex_av1;
COMMIT;
SELECT set_config('essai.ex_av1', :'ex_av1', false), set_config('essai.n1', :'n1', false) \gset
DO $$ DECLARE refus text; refus2 text; BEGIN
  BEGIN
    INSERT INTO charges (societe_id, nature, charge_d_origine_id, motif_correction, etat, origine, type, date_piece, mois_tva, deposee_par_id, deposee_par_nom, created_at, updated_at)
      VALUES (1, 'extourne', current_setting('essai.ex_av1')::bigint, 'Extourne d''une extourne', 'a_valider', 'client', 'loyer', '2027-05-15', '2027-05-01', 1, 'Propriétaire A', now(), now());
  EXCEPTION WHEN OTHERS THEN refus := SQLERRM; END;
  IF refus IS NULL THEN RAISE EXCEPTION 'ÉCHEC R27 : extourne d''une extourne acceptée'; END IF;
  BEGIN
    INSERT INTO charges (societe_id, nature, charge_d_origine_id, motif_correction, etat, origine, type, date_piece, mois_tva, deposee_par_id, deposee_par_nom, created_at, updated_at)
      VALUES (1, 'extourne_avoir', current_setting('essai.n1')::bigint, 'Extourne d''avoir sur une charge', 'a_valider', 'client', 'loyer', '2027-05-15', '2027-05-01', 1, 'Propriétaire A', now(), now());
  EXCEPTION WHEN OTHERS THEN refus2 := SQLERRM; END;
  IF refus2 IS NULL THEN RAISE EXCEPTION 'ÉCHEC R27b : extourne d''avoir sur une charge acceptée'; END IF;
  RAISE NOTICE 'OK E10, R27 et R27b : un avoir validé se corrige par son extourne d''avoir ; une extourne ne se corrige pas ; une extourne d''avoir ne vise qu''un avoir : % / %', refus, refus2;
END $$;

-- E11 charge autoliquidée (prestataire établi hors de France) : HT au taux choisi, TVA due en entier et déduite (charges-et-tva.md:78),
-- TTC = HT + TVA comme le montre la fenêtre (F10.13) ; le montant payé au fournisseur est le HT (calculé)
BEGIN;
INSERT INTO charges (societe_id, etablissement_id, etat, origine, type, fournisseur, numero_piece, date_piece, mois_tva, mois_tva_fixe, autoliquidation,
  total_ht, total_tva, total_ttc, total_tva_deductible, deposee_par_id, deposee_par_nom, created_at, updated_at)
  VALUES (1, NULL, 'a_valider', 'client', 'abonnements_logiciels', 'Éditeur établi hors de France', 'DS-2026-1180', '2026-06-03', '2026-06-01', true,
  'service_hors_france', 100000, 20000, 120000, 20000, 1, 'Propriétaire A', now(), now()) RETURNING id AS al1 \gset
INSERT INTO lignes_de_charge (societe_id, charge_id, rang, nature, taux, ht, tva, ttc, pourcentage_nature, tva_deductible, created_at, updated_at)
  VALUES (1, :al1, 1, 'toute_la_tva', 2000, 100000, 20000, 120000, 100, 20000, now(), now());
INSERT INTO pieces_de_charge (societe_id, charge_id, ordre, envoi, nom, type_mime, taille, compte_dans_la_place, empreinte, chemin_original,
  analysee_le, recu_le, ajoutee_par_id, ajoutee_par_nom, created_at, updated_at)
  VALUES (1, :al1, 1, uuidv7(), 'facture-hors-france.pdf', 'application/pdf', 1500, false, repeat('3', 64), 'societe-1/al1.pdf', now(), now(), 1, 'Propriétaire A', now(), now());
UPDATE charges SET etat = 'validee', validee_par = 'proprietaire', validee_par_id = 1, validee_par_nom = 'Propriétaire A', validee_le = now(), updated_at = now() WHERE id = :al1;
COMMIT;
DO $$ DECLARE c record; refus text; BEGIN
  SELECT total_ht, total_tva, total_ttc, total_tva_deductible INTO c FROM charges WHERE fournisseur = 'Éditeur établi hors de France';
  IF (c.total_ht, c.total_tva, c.total_ttc, c.total_tva_deductible) IS DISTINCT FROM (100000::bigint, 20000::bigint, 120000::bigint, 20000::bigint) THEN
    RAISE EXCEPTION 'ÉCHEC E11 : totaux de la charge autoliquidée %', c;
  END IF;
  BEGIN
    INSERT INTO charges (societe_id, etat, origine, type, fournisseur, date_piece, mois_tva, autoliquidation, deposee_par_id, deposee_par_nom, created_at, updated_at)
      VALUES (1, 'piece_sans_chiffres', 'client', 'fournitures', 'Fournisseur de l''Union', '2026-06-10', '2026-06-01', 'bien_union', 1, 'Propriétaire A', now(), now());
  EXCEPTION WHEN OTHERS THEN refus := SQLERRM; END;
  IF refus IS NULL THEN RAISE EXCEPTION 'ÉCHEC R28 : bien d''un autre pays de l''Union sans date de livraison accepté'; END IF;
  RAISE NOTICE 'OK E11 et R28 : charge autoliquidée validée, TTC = HT + TVA ; un bien de l''Union exige sa date de livraison : %', refus;
END $$;

-- E7 note de frais d'un compte, déposée sans type ni chiffres (date, montant, objet)
INSERT INTO charges (societe_id, etablissement_id, etat, origine, note_de_frais, date_piece, mois_tva, ttc_annonce, note,
  deposee_par_id, deposee_par_nom, created_at, updated_at)
  VALUES (1, 1, 'piece_sans_chiffres', 'client', true, '2027-03-12', '2027-03-01', 2350, 'Repas avec un client', 2, 'Responsable A', now(), now());
SELECT set_config('essai.note_uuid', uuid::text, false) FROM charges WHERE note = 'Repas avec un client' \gset
DO $$ DECLARE refus text; BEGIN
  BEGIN
    INSERT INTO charges (societe_id, etablissement_id, etat, origine, date_piece, mois_tva, total_ht, total_tva, total_ttc,
      deposee_par_id, deposee_par_nom, created_at, updated_at)
      VALUES (1, 1, 'a_valider', 'client', '2027-03-12', '2027-03-01', 0, 0, 0, 2, 'Responsable A', now(), now());
  EXCEPTION WHEN OTHERS THEN refus := SQLERRM; END;
  IF refus IS NULL THEN RAISE EXCEPTION 'ÉCHEC E7b : charge à valider sans type acceptée'; END IF;
  RAISE NOTICE 'OK E7 : note de frais sans type ; une charge à valider sans type est refusée : %', refus;
END $$;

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
  IF n <> 3 THEN RAISE EXCEPTION 'ÉCHEC L1 : % charges lues dans l''établissement 1 (3 attendues : C2, C4 et la note)', n; END IF;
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

-- E9 l'expert-comptable déclaré (compte de la société A) dépose par sa déclaration en cours
INSERT INTO charges (societe_id, etablissement_id, etat, origine, type, fournisseur, date_piece, mois_tva,
  deposee_par_id, deposee_lien_id, deposee_par_nom, created_at, updated_at)
  VALUES (1, NULL, 'piece_sans_chiffres', 'comptable', 'honoraires', 'Commissaire aux comptes', '2027-04-02', '2027-04-01', 5, 2, 'Expert déclaré de A', now(), now());
DO $$ BEGIN RAISE NOTICE 'OK E9 : l''expert-comptable déclaré dépose par sa déclaration en cours'; END $$;

-- E8 envoi d'un fichier pour C2, validation refusée pendant le contrôle, puis accepté, joint et validé
DO $$ DECLARE refus text; l_envoi bigint; p bigint; BEGIN
  INSERT INTO fichiers_en_controle_societe (societe_id, envoi, ordre, role, charge_id, nom, taille, compte_dans_la_place, chemin_zone, ajoute_par_id, ajoute_par_nom, envoye_le)
    VALUES (1, uuidv7(), 1, 'piece_de_charge', current_setting('essai.c2')::bigint, 'ticket-station.pdf', 800, true, 'zone/iii.pdf', 2, 'Responsable A', now()) RETURNING id INTO l_envoi;
  BEGIN
    INSERT INTO pieces_de_charge (societe_id, charge_id, ordre, envoi, nom, type_mime, taille, compte_dans_la_place, empreinte, chemin_original,
      analysee_le, recu_le, ajoutee_par_id, ajoutee_par_nom, created_at, updated_at)
      VALUES (1, current_setting('essai.c2')::bigint, 2, uuidv7(), 'ancien.pdf', 'application/pdf', 10, true, repeat('7', 64), 'societe-1/old.pdf', now(), now(), 2, 'Responsable A', now(), now());
    UPDATE charges SET etat = 'validee', validee_par = 'proprietaire', validee_par_id = 1, validee_par_nom = 'Propriétaire A', validee_le = now()
     WHERE id = current_setting('essai.c2')::bigint;
    SET CONSTRAINTS ALL IMMEDIATE;
  EXCEPTION WHEN OTHERS THEN refus := SQLERRM; END;
  IF refus IS NULL THEN RAISE EXCEPTION 'ÉCHEC R26 : validation acceptée pendant le contrôle d''un fichier'; END IF;
  RAISE NOTICE 'OK R26 : %', refus;
  INSERT INTO pieces_de_charge (societe_id, charge_id, ordre, envoi, nom, type_mime, taille, compte_dans_la_place, empreinte, chemin_original,
    analysee_le, recu_le, ajoutee_par_id, ajoutee_par_nom, created_at, updated_at)
    SELECT f.societe_id, f.charge_id, 1, f.envoi, f.nom, 'application/pdf', f.taille, f.compte_dans_la_place, repeat('8', 64), 'societe-1/iii.pdf',
           now(), f.envoye_le, f.ajoute_par_id, f.ajoute_par_nom, now(), now()
      FROM fichiers_en_controle_societe f WHERE f.id = l_envoi RETURNING id INTO p;
  UPDATE fichiers_en_controle_societe SET etat = 'accepte', empreinte = repeat('8', 64), termine_le = now(), piece_de_charge_id = p WHERE id = l_envoi;
END $$;
UPDATE charges SET etat = 'validee', validee_par = 'proprietaire', validee_par_id = 1, validee_par_nom = 'Propriétaire A', validee_le = now(), mois_tva_fixe = true, updated_at = now()
 WHERE id = current_setting('essai.c2')::bigint;
DO $$ BEGIN RAISE NOTICE 'OK E8 : envoi contrôlé, accepté, joint à la pièce, puis charge validée'; END $$;

-- Envois : contrôle terminé une seule fois, envoi pour une charge validée refusé
DO $$ DECLARE refus text; f bigint; BEGIN
  INSERT INTO fichiers_en_controle_societe (societe_id, envoi, ordre, role, charge_id, nom, taille, compte_dans_la_place, chemin_zone, ajoute_par_id, ajoute_par_nom, envoye_le)
    VALUES (1, uuidv7(), 1, 'piece_de_charge', (SELECT id FROM charges WHERE uuid = current_setting('essai.note_uuid')::uuid), 'reçu.png', 500, true, 'zone/ggg.png', 1, 'Propriétaire A', now()) RETURNING id INTO f;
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
  -- C1, C2, C4, C5, extourne, charge nouvelle et note ; jamais une charge de l'établissement 2
  IF n <> 7 THEN RAISE EXCEPTION 'ÉCHEC K2 : % charges du lien (7 attendues)', n; END IF;
  SELECT count(*) INTO n FROM public.charges_du_lien_du_mois(l1, '2027-03-01', NULL, false, 'a_valider', NULL);
  IF n <> 1 THEN RAISE EXCEPTION 'ÉCHEC K3 : % charges à valider du lien (1 attendue : la note)', n; END IF;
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
  -- tous les mois : la note de mars et la pièce d'avril de l'expert-comptable déclaré
  IF n <> 2 THEN RAISE EXCEPTION 'ÉCHEC K10 : % charges à valider comptées (2 attendues)', n; END IF;
  SELECT coalesce(sum(nombre), 0) INTO n FROM public.grille_des_charges_du_lien(l1, 2027, NULL, false);
  -- l'année : les sept charges de mars, la pièce d'avril de l'expert-comptable déclaré, l'avoir de mai et son extourne
  IF n <> 10 THEN RAISE EXCEPTION 'ÉCHEC K11 : grille de % charges (10 attendues)', n; END IF;
  SELECT sum(total_ttc) INTO n FROM public.grille_des_charges_du_lien(l1, 2027, NULL, true) WHERE etat = 'validee';
  -- C1 120 000 − extourne 120 000 + charge nouvelle 132 000 + C5 3 120 − avoir de mai 12 000 + son extourne 12 000
  IF n <> 135120 THEN RAISE EXCEPTION 'ÉCHEC K12 : TTC validé de « Toute la société » % (135 120 attendus)', n; END IF;
  -- K15 : l'avoir de mai et son extourne s'annulent (loyer, mai) : deux charges, 0 en HT, TVA, TTC et TVA déductible
  SELECT coalesce(sum(nombre), 0) INTO n
    FROM public.grille_des_charges_du_lien(l1, 2027, NULL, true) WHERE etat = 'validee' AND mois = '2027-05-01' AND type = 'loyer';
  IF n <> 2 THEN RAISE EXCEPTION 'ÉCHEC K15 : % charges de loyer validées en mai (2 attendues)', n; END IF;
  SELECT abs(sum(total_ht)) + abs(sum(total_tva)) + abs(sum(total_ttc)) + abs(sum(total_tva_deductible)) INTO n
    FROM public.grille_des_charges_du_lien(l1, 2027, NULL, true) WHERE etat = 'validee' AND mois = '2027-05-01' AND type = 'loyer';
  IF n <> 0 THEN RAISE EXCEPTION 'ÉCHEC K15b : l''avoir et son extourne laissent % (0 attendu)', n; END IF;
  -- K14 : pages par curseur, dans l'ordre de l'index (abonnements, carburant, honoraires, loyer × 3, sans type)
  SELECT count(*) INTO n FROM public.charges_du_lien_du_mois(l1, '2027-03-01', NULL, false, 'toutes',
    (SELECT x.uuid FROM public.charges_du_lien_du_mois(l1, '2027-03-01', NULL, false, 'toutes', NULL) x WHERE x.type = 'honoraires'));
  IF n <> 4 THEN RAISE EXCEPTION 'ÉCHEC K14 : % charges après les honoraires (4 attendues)', n; END IF;
  SELECT count(*) INTO n FROM public.charges_du_lien_du_mois(l1, '2027-03-01', NULL, false, 'toutes', current_setting('essai.note_uuid')::uuid);
  IF n <> 0 THEN RAISE EXCEPTION 'ÉCHEC K14b : % charges après la dernière (0 attendue)', n; END IF;
  SELECT count(*) INTO n FROM public.charges_du_lien_du_mois(l1, '2027-03-01', NULL, false, 'toutes',
    (SELECT x.uuid FROM public.charges_du_lien_du_mois(l1, '2027-03-01', NULL, false, 'toutes', NULL) x WHERE x.type = 'loyer' ORDER BY x.date_piece DESC, x.total_ttc DESC LIMIT 1));
  IF n <> 1 THEN RAISE EXCEPTION 'ÉCHEC K14c : % charges après le dernier loyer (1 attendue : la note)', n; END IF;
  RAISE NOTICE 'OK K1 à K15 : le cabinet ne lit que par son lien actif, l''extourne comptée en moins, l''extourne d''un avoir en plus, pages par curseur';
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
UNION ALL SELECT 'types_de_charge_de_la_societe.auteur', t.id FROM types_de_charge_de_la_societe t JOIN users u ON u.id = t.cree_par_id WHERE u.societe_id <> t.societe_id
UNION ALL SELECT 'types_de_charge_de_la_societe.auteur_cabinet', t.id FROM types_de_charge_de_la_societe t JOIN users u ON u.id = t.cree_par_cabinet_id AND u.societe_id IS DISTINCT FROM t.cree_cabinet_id
UNION ALL SELECT 'types_de_charge_de_la_societe.lien', t.id FROM types_de_charge_de_la_societe t JOIN liens_cabinet l ON l.id = t.cree_lien_id WHERE l.societe_id <> t.societe_id OR l.cabinet_id IS DISTINCT FROM t.cree_cabinet_id AND t.cree_cabinet_id IS NOT NULL
UNION ALL SELECT 'pieces_de_charge.auteurs_cabinet', p.id FROM pieces_de_charge p JOIN users u ON u.id = p.ajoutee_par_cabinet_id AND u.societe_id IS DISTINCT FROM p.ajoutee_cabinet_id
UNION ALL SELECT 'pieces_de_charge.auteurs_cabinet', p.id FROM pieces_de_charge p JOIN users u ON u.id = p.retiree_par_cabinet_id AND u.societe_id IS DISTINCT FROM p.retiree_cabinet_id
UNION ALL SELECT 'pieces_de_charge.liens', p.id FROM pieces_de_charge p JOIN liens_cabinet l ON l.id IN (p.ajoutee_lien_id, p.retiree_lien_id) WHERE l.societe_id <> p.societe_id
UNION ALL SELECT 'fichiers_en_controle_societe.auteur', f.id FROM fichiers_en_controle_societe f JOIN users u ON u.id = f.ajoute_par_id WHERE u.societe_id <> f.societe_id
UNION ALL SELECT 'fichiers_en_controle_societe.auteur_cabinet', f.id FROM fichiers_en_controle_societe f JOIN users u ON u.id = f.ajoute_par_cabinet_id AND u.societe_id IS DISTINCT FROM f.ajoute_cabinet_id
UNION ALL SELECT 'fichiers_en_controle_societe.lien', f.id FROM fichiers_en_controle_societe f JOIN liens_cabinet l ON l.id = f.ajoute_lien_id WHERE l.societe_id <> f.societe_id;
RESET ROLE;

-- ---------------------------------------------------------------------
-- 10. Catalogue : noms d'au plus 63 octets, sécurité forcée, droits
-- ---------------------------------------------------------------------
-- Lecture de la place par la vérification de chaque nuit, sur les index partiels
SET ROLE piliqi_controle;
SELECT 'place comptée' AS controle, (SELECT coalesce(sum(taille), 0) FROM pieces_de_charge WHERE societe_id = 1 AND compte_dans_la_place)
  + (SELECT coalesce(sum(taille), 0) FROM fichiers_en_controle_societe WHERE societe_id = 1 AND compte_dans_la_place AND etat <> 'refuse'
       AND piece_de_charge_id IS NULL AND piece_jointe_fournisseur_id IS NULL) AS octets;
RESET ROLE;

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
