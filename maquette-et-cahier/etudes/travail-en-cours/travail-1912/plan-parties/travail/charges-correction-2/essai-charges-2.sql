-- Essai du SQL de création des tables de la partie societe/charges (tour 2 : fonction
-- trajet_d_une_charge_du_lien, essais K19 à K19d, index lus en section 11 ; tour 3 :
-- étiquette de X2, essais R30 et R31, contrôle de la nuit des envois en attente ; tour 4 :
-- societes.type_activite du cahier/2, déclencheurs charges_d_une_societe_a_etablissements et
-- types_de_charge_d_une_societe_a_etablissements, contrainte fichiers_en_controle_societe_fournisseur_sans_comptable,
-- essais KC1 à KC8 et FC1 à FC3)
-- (types_de_charge_de_la_societe, charges, pieces_de_charge,
-- fichiers_en_controle_societe, lignes_de_charge, vehicules_personnels,
-- kilometres_hors_piliqi, trajets) et de la fonction de verrou du lien
-- (squelette de societe/cabinet-comptable), sur une grappe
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
-- deux sessions pour les essais de concurrence seulement (superutilisateur de l'essai)
CREATE EXTENSION IF NOT EXISTS dblink;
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
  type_activite text NOT NULL CHECK (type_activite IN ('entreprise', 'cabinet')),
  statut text NOT NULL DEFAULT 'active',
  validee_le timestamptz(0) NULL,
  CONSTRAINT societes_id_type_unique UNIQUE (id, type_activite)
);
CREATE TABLE users (
  id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  societe_id bigint NOT NULL REFERENCES societes (id) ON DELETE RESTRICT,
  nom text NOT NULL,
  proprietaire boolean NOT NULL DEFAULT false,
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
-- Dossier d'un client dans le cabinet (cabinet/dossiers), équipe du dossier (cabinet/membres-et-equipes),
-- compte de l'expert-comptable déclaré (societe/cabinet-comptable) : squelettes de ce que lit la fonction de verrou
CREATE TABLE dossiers_cabinet (
  id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  societe_id bigint NOT NULL REFERENCES societes (id) ON DELETE RESTRICT,
  lien_id bigint NOT NULL,
  client_id bigint NOT NULL,
  CONSTRAINT dossiers_cabinet_societe_id_unique UNIQUE (societe_id, id),
  CONSTRAINT dossiers_cabinet_lien_unique UNIQUE (societe_id, lien_id),
  FOREIGN KEY (societe_id, lien_id, client_id) REFERENCES liens_cabinet (cabinet_id, id, societe_id) ON DELETE RESTRICT
);
CREATE TABLE equipes_dossier (
  societe_id bigint NOT NULL,
  dossier_id bigint NOT NULL,
  user_id bigint NOT NULL,
  role text NOT NULL CHECK (role IN ('signataire', 'chef_de_mission', 'collaborateur_comptable', 'assistant', 'consultation')),
  PRIMARY KEY (dossier_id, user_id),
  FOREIGN KEY (societe_id, dossier_id) REFERENCES dossiers_cabinet (societe_id, id) ON DELETE RESTRICT,
  FOREIGN KEY (societe_id, user_id) REFERENCES users (societe_id, id) ON DELETE RESTRICT
);
CREATE TABLE comptes_expert_comptable (
  societe_id bigint NOT NULL,
  lien_id bigint NOT NULL,
  user_id bigint NOT NULL UNIQUE,
  FOREIGN KEY (societe_id, lien_id) REFERENCES liens_cabinet (societe_id, id) ON DELETE RESTRICT,
  FOREIGN KEY (societe_id, user_id) REFERENCES users (societe_id, id) ON DELETE RESTRICT
);
GRANT SELECT ON societes, users, etablissements, liens_cabinet, etablissements_cabinet, autorisations_cabinet, fonctions_societe, fournisseurs, pieces_jointes_fournisseurs,
  dossiers_cabinet, equipes_dossier, comptes_expert_comptable TO piliqi_app, piliqi_controle;
-- Le lien, ses cases et ses établissements, le dossier et son équipe, la déclaration : sécurité au niveau des
-- lignes, comme leurs parties la posent ; le rôle des migrations n'y lit que ce que verrouillent et lisent les
-- fonctions du lien, depuis l'espace du cabinet (le cabinet) ou de la société (sa déclaration)
ALTER TABLE liens_cabinet ENABLE ROW LEVEL SECURITY;
ALTER TABLE liens_cabinet FORCE ROW LEVEL SECURITY;
ALTER TABLE etablissements_cabinet ENABLE ROW LEVEL SECURITY;
ALTER TABLE etablissements_cabinet FORCE ROW LEVEL SECURITY;
ALTER TABLE autorisations_cabinet ENABLE ROW LEVEL SECURITY;
ALTER TABLE autorisations_cabinet FORCE ROW LEVEL SECURITY;
ALTER TABLE dossiers_cabinet ENABLE ROW LEVEL SECURITY;
ALTER TABLE dossiers_cabinet FORCE ROW LEVEL SECURITY;
ALTER TABLE equipes_dossier ENABLE ROW LEVEL SECURITY;
ALTER TABLE equipes_dossier FORCE ROW LEVEL SECURITY;
ALTER TABLE comptes_expert_comptable ENABLE ROW LEVEL SECURITY;
ALTER TABLE comptes_expert_comptable FORCE ROW LEVEL SECURITY;
CREATE POLICY liens_cabinet_lecture ON liens_cabinet FOR SELECT TO piliqi_app
  USING (societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint
    OR cabinet_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint);
CREATE POLICY etablissements_cabinet_lecture ON etablissements_cabinet FOR SELECT TO piliqi_app
  USING (societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint);
CREATE POLICY autorisations_cabinet_lecture ON autorisations_cabinet FOR SELECT TO piliqi_app
  USING (societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint);
CREATE POLICY dossiers_cabinet_lecture ON dossiers_cabinet FOR SELECT TO piliqi_app
  USING (societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint);
CREATE POLICY equipes_dossier_lecture ON equipes_dossier FOR SELECT TO piliqi_app
  USING (societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint);
CREATE POLICY comptes_expert_comptable_lecture ON comptes_expert_comptable FOR SELECT TO piliqi_app
  USING (societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint);
CREATE POLICY liens_cabinet_verrou_fn_lecture ON liens_cabinet FOR SELECT TO piliqi_migrations
  USING (cabinet_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint
    OR (cabinet_id IS NULL AND societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint));
-- FOR UPDATE : seulement pour verrouiller (FOR SHARE) ; aucune modification ne passe
CREATE POLICY liens_cabinet_verrou_fn ON liens_cabinet FOR UPDATE TO piliqi_migrations
  USING (cabinet_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint
    OR (cabinet_id IS NULL AND societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint))
  WITH CHECK (false);
CREATE POLICY etablissements_cabinet_fn_lecture ON etablissements_cabinet FOR SELECT TO piliqi_migrations
  USING (EXISTS (SELECT 1 FROM public.liens_cabinet l WHERE l.societe_id = etablissements_cabinet.societe_id AND l.id = etablissements_cabinet.lien_id));
CREATE POLICY autorisations_cabinet_fn_lecture ON autorisations_cabinet FOR SELECT TO piliqi_migrations
  USING (EXISTS (SELECT 1 FROM public.liens_cabinet l WHERE l.societe_id = autorisations_cabinet.societe_id AND l.id = autorisations_cabinet.lien_id));
CREATE POLICY dossiers_cabinet_fn_lecture ON dossiers_cabinet FOR SELECT TO piliqi_migrations
  USING (societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint);
CREATE POLICY equipes_dossier_fn_lecture ON equipes_dossier FOR SELECT TO piliqi_migrations
  USING (societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint);
CREATE POLICY comptes_expert_comptable_fn_lecture ON comptes_expert_comptable FOR SELECT TO piliqi_migrations
  USING (societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint);

-- Fonction de verrou du lien (tables-de-la-base.md:167 ; isolation-et-lectures.md:51), créée par
-- societe/cabinet-comptable : appelée seule, en tête de la transaction de tout geste du cabinet lié ou de
-- l'expert-comptable déclaré, lecture comprise. Elle verrouille en partage la ligne du lien, puis, par des
-- requêtes qui suivent le verrou (elles voient ce qui s'est validé pendant l'attente), vérifie le cabinet
-- vérifié et actif, le lien actif (la déclaration en cours), la case, l'établissement visé et le rôle du
-- compte ; elle rend les établissements que le geste pose dans son contexte par set_config(…, true).
CREATE OR REPLACE FUNCTION public.verrouiller_lien_du_cabinet(p_lien uuid, p_compte bigint, p_case text, p_etablissement uuid, p_geste text)
  RETURNS TABLE (lien_id bigint, societe_id bigint, tous_les_etablissements boolean, etablissements text)
  LANGUAGE plpgsql VOLATILE SECURITY DEFINER SET search_path = pg_catalog, public, pg_temp AS $$
#variable_conflict use_column
DECLARE
  ctx bigint := NULLIF(current_setting('piliqi.societe_id', true), '')::bigint;
  l_id bigint; l_societe bigint; l_cabinet bigint; l_etat text; l_tous boolean; le_role text; l_etab bigint;
BEGIN
  IF p_geste IS NULL OR p_geste NOT IN ('lire', 'saisir', 'valider') OR p_compte IS NULL OR p_case IS NULL THEN
    RAISE EXCEPTION 'verrouiller_lien_du_cabinet : geste inconnu';
  END IF;
  -- 1. le verrou, seul dans sa requête
  PERFORM 1 FROM public.liens_cabinet l
   WHERE l.uuid = p_lien AND (l.cabinet_id = ctx OR (l.cabinet_id IS NULL AND l.societe_id = ctx))
   FOR SHARE OF l;
  IF NOT FOUND THEN
    RAISE EXCEPTION 'verrouiller_lien_du_cabinet : lien introuvable';
  END IF;
  -- 2. les vérifications, après le verrou
  SELECT l.id, l.societe_id, l.cabinet_id, l.etat, l.tous_les_etablissements INTO l_id, l_societe, l_cabinet, l_etat, l_tous
    FROM public.liens_cabinet l WHERE l.uuid = p_lien AND (l.cabinet_id = ctx OR (l.cabinet_id IS NULL AND l.societe_id = ctx));
  IF l_etat IS DISTINCT FROM (CASE WHEN l_cabinet IS NULL THEN 'declare' ELSE 'actif' END) THEN
    RAISE EXCEPTION 'verrouiller_lien_du_cabinet : lien fini';
  END IF;
  IF l_cabinet IS NOT NULL AND NOT EXISTS (SELECT 1 FROM public.societes s
       WHERE s.id = l_cabinet AND s.type_activite = 'cabinet' AND s.validee_le IS NOT NULL AND s.statut = 'active') THEN
    RAISE EXCEPTION 'verrouiller_lien_du_cabinet : cabinet non vérifié ou non actif';
  END IF;
  IF NOT EXISTS (SELECT 1 FROM public.autorisations_cabinet a WHERE a.societe_id = l_societe AND a.lien_id = l_id AND a.autorisation = p_case) THEN
    RAISE EXCEPTION 'verrouiller_lien_du_cabinet : case non accordée';
  END IF;
  -- établissement visé : ouvert par le lien ; « Toute la société » (p_etablissement nul) l'est toujours
  IF p_etablissement IS NOT NULL THEN
    SELECT e.id INTO l_etab FROM public.etablissements e WHERE e.societe_id = l_societe AND e.uuid = p_etablissement;
    IF NOT FOUND OR NOT (l_tous OR EXISTS (SELECT 1 FROM public.etablissements_cabinet x
         WHERE x.societe_id = l_societe AND x.lien_id = l_id AND x.etablissement_id = l_etab)) THEN
      RAISE EXCEPTION 'verrouiller_lien_du_cabinet : établissement non ouvert';
    END IF;
  END IF;
  IF l_cabinet IS NULL THEN
    -- expert-comptable déclaré : le compte de sa déclaration, qui lit, saisit et valide
    IF NOT EXISTS (SELECT 1 FROM public.comptes_expert_comptable c WHERE c.societe_id = l_societe AND c.lien_id = l_id AND c.user_id = p_compte) THEN
      RAISE EXCEPTION 'verrouiller_lien_du_cabinet : compte non autorisé';
    END IF;
  ELSE
    -- cabinet : rôle du compte dans l'équipe du dossier ; sinon son propriétaire, qui lit
    SELECT q.role INTO le_role FROM public.dossiers_cabinet d
      JOIN public.equipes_dossier q ON q.societe_id = d.societe_id AND q.dossier_id = d.id
     WHERE d.societe_id = l_cabinet AND d.lien_id = l_id AND q.user_id = p_compte;
    IF le_role IS NULL AND EXISTS (SELECT 1 FROM public.users u WHERE u.societe_id = l_cabinet AND u.id = p_compte AND u.proprietaire) THEN
      le_role := 'proprietaire';
    END IF;
    IF le_role IS NULL
       OR (p_geste = 'valider' AND le_role NOT IN ('signataire', 'chef_de_mission', 'collaborateur_comptable'))
       OR (p_geste = 'saisir' AND le_role NOT IN ('signataire', 'chef_de_mission', 'collaborateur_comptable', 'assistant')) THEN
      RAISE EXCEPTION 'verrouiller_lien_du_cabinet : compte non autorisé';
    END IF;
  END IF;
  RETURN QUERY SELECT l_id, l_societe, l_tous,
    CASE WHEN l_tous
      THEN (SELECT string_agg(e.id::text, ',' ORDER BY e.id) FROM public.etablissements e WHERE e.societe_id = l_societe)
      ELSE (SELECT string_agg(x.etablissement_id::text, ',' ORDER BY x.etablissement_id) FROM public.etablissements_cabinet x
             WHERE x.societe_id = l_societe AND x.lien_id = l_id) END;
END $$;
REVOKE EXECUTE ON FUNCTION public.verrouiller_lien_du_cabinet(uuid, bigint, text, uuid, text) FROM PUBLIC;
GRANT EXECUTE ON FUNCTION public.verrouiller_lien_du_cabinet(uuid, bigint, text, uuid, text) TO piliqi_app;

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

-- Société d'un cabinet d'expertise comptable : aucun type de la société (cabinets.md:99, :101 ; question 9 de charges.md,
-- option a) ; société introuvable : refus, comme le code existant
CREATE OR REPLACE FUNCTION public.garde_types_de_charge_d_une_societe_a_etablissements() RETURNS trigger
  LANGUAGE plpgsql SET search_path = pg_catalog, public, pg_temp AS $$
BEGIN
  IF COALESCE((SELECT s.type_activite FROM public.societes s WHERE s.id = NEW.societe_id), 'cabinet') = 'cabinet' THEN
    RAISE EXCEPTION 'types_de_charge_d_une_societe_a_etablissements : la société d''un cabinet n''a pas de types de charge à elle';
  END IF;
  RETURN NEW;
END $$;
REVOKE EXECUTE ON FUNCTION public.garde_types_de_charge_d_une_societe_a_etablissements() FROM PUBLIC;
CREATE TRIGGER types_de_charge_d_une_societe_a_etablissements BEFORE INSERT OR UPDATE OF societe_id ON types_de_charge_de_la_societe
  FOR EACH ROW EXECUTE FUNCTION public.garde_types_de_charge_d_une_societe_a_etablissements();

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

-- Déclencheur commun aux tables écrites par un comptable : un auteur du cabinet
-- ou de l'expert-comptable déclaré n'écrit que par un lien actif. Second garde,
-- sans verrou : le geste a d'abord verrouillé le lien (verrouiller_lien_du_cabinet).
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
  t_valide timestamptz; t_montant bigint;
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
  -- charge d'un trajet : son trajet, calculé une fois à sa validation, sans TVA, au montant du calcul
  IF c.origine = 'trajet' AND c.nature = 'charge' THEN
    SELECT t.valide_le, t.montant INTO t_valide, t_montant FROM public.trajets t WHERE t.societe_id = p_societe AND t.charge_id = p_charge;
    IF NOT FOUND OR (c.etat = 'validee') <> (t_valide IS NOT NULL)
       OR (c.etat = 'validee' AND (c.total_ttc, c.total_tva) IS DISTINCT FROM (t_montant, 0::bigint)) THEN
      RAISE EXCEPTION 'charges_coherente : une charge d''un trajet a son trajet, calculé à sa validation, et en prend le montant, sans TVA';
    END IF;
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
-- Société d'un cabinet d'expertise comptable (cabinets.md:99 à :102, abonnements-formules.md:31) : ses notes de frais
-- et ses indemnités kilométriques, et ce qui les corrige (extourne, charge nouvelle, avoir, extourne d'un avoir : la charge
-- d'origine, de la même société, est déjà passée par cette garde) ; jamais une charge ordinaire, une fiche de fournisseur,
-- « Importer en charge », une facture de PILIQI, un dépôt du comptable ni un type de la société. Nom du cahier/2, qui
-- refusait toute charge d'un cabinet ; société introuvable : refus, comme le code existant
CREATE OR REPLACE FUNCTION public.garde_charges_d_une_societe_a_etablissements() RETURNS trigger
  LANGUAGE plpgsql SET search_path = pg_catalog, public, pg_temp AS $$
BEGIN
  IF COALESCE((SELECT s.type_activite FROM public.societes s WHERE s.id = NEW.societe_id), 'cabinet') = 'cabinet'
     AND (NEW.fournisseur_id IS NOT NULL
          OR NEW.type_de_la_societe_id IS NOT NULL
          OR NEW.origine NOT IN ('client', 'trajet')
          OR (NEW.charge_d_origine_id IS NULL AND NOT (NEW.note_de_frais OR NEW.origine = 'trajet'))) THEN
    RAISE EXCEPTION 'charges_d_une_societe_a_etablissements : la société d''un cabinet n''a que ses notes de frais et ses indemnités kilométriques, sans fiche de fournisseur, import ni type à elle';
  END IF;
  RETURN NEW;
END $$;
REVOKE EXECUTE ON FUNCTION public.garde_charges_d_une_societe_a_etablissements() FROM PUBLIC;
CREATE TRIGGER charges_d_une_societe_a_etablissements BEFORE INSERT OR UPDATE ON charges
  FOR EACH ROW EXECUTE FUNCTION public.garde_charges_d_une_societe_a_etablissements();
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
  etat_du_trajet boolean NOT NULL DEFAULT false,
  nom text NOT NULL,
  type_mime text NOT NULL,
  taille bigint NOT NULL,
  compte_dans_la_place boolean NOT NULL,
  empreinte char(64) NOT NULL,
  chemin_original text NOT NULL,
  chemin_affichage text NULL,
  empreinte_affichage char(64) NULL,
  chemin_pdf_papier text NULL,
  empreinte_pdf_papier char(64) NULL,
  horodatage_pdf_papier timestamptz(0) NULL,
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
  CONSTRAINT pieces_de_charge_empreintes_lisibles CHECK (empreinte ~ '^[0-9a-f]{64}$' AND (empreinte_affichage IS NULL OR empreinte_affichage ~ '^[0-9a-f]{64}$')
    AND (empreinte_pdf_papier IS NULL OR empreinte_pdf_papier ~ '^[0-9a-f]{64}$')),
  -- toute photo a sa copie nettoyée (JPEG d'un HEIC compris), un PDF n'en a pas
  CONSTRAINT pieces_de_charge_copie_d_une_photo CHECK ((type_mime LIKE 'image/%') = (chemin_affichage IS NOT NULL)
    AND (chemin_affichage IS NULL) = (empreinte_affichage IS NULL)),
  -- une photo d'une facture papier est aussi rangée dans un PDF, avec son empreinte et son horodatage
  CONSTRAINT pieces_de_charge_pdf_d_une_photo_papier CHECK ((facture_papier AND type_mime LIKE 'image/%') = (chemin_pdf_papier IS NOT NULL)
    AND num_nonnulls(chemin_pdf_papier, empreinte_pdf_papier, horodatage_pdf_papier) IN (0, 3)),
  -- l'état d'un trajet est un PDF fait par PILIQI, qui ne compte jamais dans la place
  CONSTRAINT pieces_de_charge_etat_du_trajet CHECK (NOT etat_du_trajet OR (type_mime = 'application/pdf' AND NOT compte_dans_la_place AND NOT facture_papier)),
  CONSTRAINT pieces_de_charge_textes_bornes CHECK (char_length(nom) BETWEEN 1 AND 255 AND char_length(chemin_original) BETWEEN 1 AND 255
    AND (chemin_affichage IS NULL OR char_length(chemin_affichage) BETWEEN 1 AND 255) AND (menace IS NULL OR char_length(menace) BETWEEN 1 AND 255)
    AND (chemin_pdf_papier IS NULL OR char_length(chemin_pdf_papier) BETWEEN 1 AND 255)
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
  IF (NEW.id, NEW.uuid, NEW.societe_id, NEW.charge_id, NEW.ordre, NEW.envoi, NEW.facture_papier, NEW.etat_du_trajet, NEW.nom, NEW.type_mime, NEW.taille,
      NEW.compte_dans_la_place, NEW.empreinte, NEW.chemin_original, NEW.chemin_affichage, NEW.empreinte_affichage,
      NEW.chemin_pdf_papier, NEW.empreinte_pdf_papier, NEW.horodatage_pdf_papier, NEW.recu_le,
      NEW.ajoutee_par_id, NEW.ajoutee_par_cabinet_id, NEW.ajoutee_cabinet_id, NEW.ajoutee_lien_id, NEW.ajoutee_par_nom, NEW.created_at)
     IS DISTINCT FROM
     (OLD.id, OLD.uuid, OLD.societe_id, OLD.charge_id, OLD.ordre, OLD.envoi, OLD.facture_papier, OLD.etat_du_trajet, OLD.nom, OLD.type_mime, OLD.taille,
      OLD.compte_dans_la_place, OLD.empreinte, OLD.chemin_original, OLD.chemin_affichage, OLD.empreinte_affichage,
      OLD.chemin_pdf_papier, OLD.empreinte_pdf_papier, OLD.horodatage_pdf_papier, OLD.recu_le,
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
-- 4 bis. Indemnités kilométriques : vehicules_personnels, kilometres_hors_piliqi,
--        trajets (données de la société, charges-et-tva.md:50-54)
-- =====================================================================
CREATE TABLE vehicules_personnels (
  id bigint GENERATED ALWAYS AS IDENTITY,
  uuid uuid NOT NULL DEFAULT uuidv7(),
  societe_id bigint NOT NULL,
  user_id bigint NOT NULL,
  type text NOT NULL,
  puissance_fiscale smallint NULL,
  electrique boolean NOT NULL DEFAULT false,
  immatriculation text NOT NULL,
  immatriculation_cle text COLLATE "C" GENERATED ALWAYS AS (public.forme_compacte(immatriculation)) STORED,
  carte_grise_nom text NULL,
  carte_grise_type_mime text NULL,
  carte_grise_taille bigint NULL,
  carte_grise_empreinte char(64) NULL,
  carte_grise_chemin text NULL,
  carte_grise_chemin_affichage text NULL,
  carte_grise_empreinte_affichage char(64) NULL,
  carte_grise_recue_le timestamptz(0) NULL,
  remplace_le timestamptz(0) NULL,
  created_at timestamptz(0) NOT NULL,
  updated_at timestamptz(0) NOT NULL,
  CONSTRAINT vehicules_personnels_pkey PRIMARY KEY (id),
  CONSTRAINT vehicules_personnels_uuid_unique UNIQUE (societe_id, uuid),
  CONSTRAINT vehicules_personnels_societe_id_unique UNIQUE (societe_id, id),
  CONSTRAINT vehicules_personnels_compte_unique UNIQUE (societe_id, id, user_id),
  CONSTRAINT vehicules_personnels_type_connu CHECK (type IN ('automobile', 'deux_roues', 'cyclomoteur')),
  -- la puissance administrative choisit la ligne du barème ; un cyclomoteur n'en a pas
  CONSTRAINT vehicules_personnels_puissance CHECK ((type = 'cyclomoteur') = (puissance_fiscale IS NULL)
    AND (puissance_fiscale IS NULL OR puissance_fiscale BETWEEN 1 AND 99)),
  CONSTRAINT vehicules_personnels_immatriculation_lisible CHECK (char_length(immatriculation) BETWEEN 2 AND 20
    AND char_length(public.forme_compacte(immatriculation)) BETWEEN 2 AND 20),
  CONSTRAINT vehicules_personnels_carte_grise_complete CHECK (num_nonnulls(carte_grise_nom, carte_grise_type_mime, carte_grise_taille,
    carte_grise_empreinte, carte_grise_chemin, carte_grise_recue_le) IN (0, 6)),
  CONSTRAINT vehicules_personnels_carte_grise_type CHECK (carte_grise_type_mime IS NULL
    OR carte_grise_type_mime IN ('application/pdf', 'image/jpeg', 'image/png', 'image/heic')),
  CONSTRAINT vehicules_personnels_carte_grise_copie CHECK (coalesce(carte_grise_type_mime LIKE 'image/%', false) = (carte_grise_chemin_affichage IS NOT NULL)
    AND (carte_grise_chemin_affichage IS NULL) = (carte_grise_empreinte_affichage IS NULL)),
  CONSTRAINT vehicules_personnels_carte_grise_taille CHECK (carte_grise_taille IS NULL OR carte_grise_taille >= 0),
  CONSTRAINT vehicules_personnels_empreintes_lisibles CHECK ((carte_grise_empreinte IS NULL OR carte_grise_empreinte ~ '^[0-9a-f]{64}$')
    AND (carte_grise_empreinte_affichage IS NULL OR carte_grise_empreinte_affichage ~ '^[0-9a-f]{64}$')),
  CONSTRAINT vehicules_personnels_textes_bornes CHECK ((carte_grise_nom IS NULL OR char_length(carte_grise_nom) BETWEEN 1 AND 255)
    AND (carte_grise_chemin IS NULL OR char_length(carte_grise_chemin) BETWEEN 1 AND 255)
    AND (carte_grise_chemin_affichage IS NULL OR char_length(carte_grise_chemin_affichage) BETWEEN 1 AND 255)),
  CONSTRAINT vehicules_personnels_societe_fk FOREIGN KEY (societe_id) REFERENCES societes (id) ON DELETE RESTRICT,
  CONSTRAINT vehicules_personnels_compte_fk FOREIGN KEY (societe_id, user_id) REFERENCES users (societe_id, id) ON DELETE RESTRICT
);
-- immatriculation unique parmi les véhicules actifs du compte (forme compacte : « AB-123-CD » = « ab 123 cd »)
CREATE UNIQUE INDEX vehicules_personnels_immatriculation_active_unique ON vehicules_personnels (societe_id, user_id, immatriculation_cle) WHERE remplace_le IS NULL;
-- « Mes véhicules » du compte, actifs d'abord
CREATE INDEX vehicules_personnels_compte_idx ON vehicules_personnels (societe_id, user_id, remplace_le, id);
-- la carte grise ne compte jamais dans la place (place-des-documents.md, l. 14) : aucun index de la place

ALTER TABLE vehicules_personnels ENABLE ROW LEVEL SECURITY;
ALTER TABLE vehicules_personnels FORCE ROW LEVEL SECURITY;
-- Donnée de la société (BelongsToSociete) : panneau et espace de la société ; le compte se filtre dans l'action
CREATE POLICY vehicules_personnels_lecture ON vehicules_personnels FOR SELECT TO piliqi_app
  USING (societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint);
CREATE POLICY vehicules_personnels_ajout ON vehicules_personnels FOR INSERT TO piliqi_app
  WITH CHECK (societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint);
CREATE POLICY vehicules_personnels_modification ON vehicules_personnels FOR UPDATE TO piliqi_app
  USING (societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint)
  WITH CHECK (societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint);
REVOKE ALL ON vehicules_personnels FROM PUBLIC;
GRANT SELECT, INSERT, UPDATE ON vehicules_personnels TO piliqi_app;
GRANT SELECT ON vehicules_personnels TO piliqi_controle;

CREATE TABLE kilometres_hors_piliqi (
  id bigint GENERATED ALWAYS AS IDENTITY,
  uuid uuid NOT NULL DEFAULT uuidv7(),
  societe_id bigint NOT NULL,
  user_id bigint NOT NULL,
  immatriculation text NOT NULL,
  immatriculation_cle text COLLATE "C" GENERATED ALWAYS AS (public.forme_compacte(immatriculation)) STORED,
  annee smallint NOT NULL,
  kilometres integer NOT NULL,
  saisis_le timestamptz(0) NOT NULL,
  created_at timestamptz(0) NOT NULL,
  updated_at timestamptz(0) NOT NULL,
  CONSTRAINT kilometres_hors_piliqi_pkey PRIMARY KEY (id),
  CONSTRAINT kilometres_hors_piliqi_uuid_unique UNIQUE (societe_id, uuid),
  CONSTRAINT kilometres_hors_piliqi_societe_id_unique UNIQUE (societe_id, id),
  -- une saisie par compte, immatriculation et année civile ; c'est aussi la ligne que verrouille le cumul
  CONSTRAINT kilometres_hors_piliqi_annee_unique UNIQUE (societe_id, user_id, immatriculation_cle, annee),
  CONSTRAINT kilometres_hors_piliqi_bornes CHECK (kilometres BETWEEN 0 AND 1000000 AND annee BETWEEN 2000 AND 2200
    AND char_length(immatriculation) BETWEEN 2 AND 20),
  CONSTRAINT kilometres_hors_piliqi_societe_fk FOREIGN KEY (societe_id) REFERENCES societes (id) ON DELETE RESTRICT,
  CONSTRAINT kilometres_hors_piliqi_compte_fk FOREIGN KEY (societe_id, user_id) REFERENCES users (societe_id, id) ON DELETE RESTRICT
);
ALTER TABLE kilometres_hors_piliqi ENABLE ROW LEVEL SECURITY;
ALTER TABLE kilometres_hors_piliqi FORCE ROW LEVEL SECURITY;
CREATE POLICY kilometres_hors_piliqi_lecture ON kilometres_hors_piliqi FOR SELECT TO piliqi_app
  USING (societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint);
CREATE POLICY kilometres_hors_piliqi_ajout ON kilometres_hors_piliqi FOR INSERT TO piliqi_app
  WITH CHECK (societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint);
-- FOR UPDATE : seulement pour verrouiller la ligne (FOR NO KEY UPDATE) ; le déclencheur refuse toute modification
CREATE POLICY kilometres_hors_piliqi_verrou ON kilometres_hors_piliqi FOR UPDATE TO piliqi_app
  USING (societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint)
  WITH CHECK (false);
REVOKE ALL ON kilometres_hors_piliqi FROM PUBLIC;
GRANT SELECT, INSERT, UPDATE ON kilometres_hors_piliqi TO piliqi_app;
GRANT SELECT ON kilometres_hors_piliqi TO piliqi_controle;

CREATE TABLE trajets (
  id bigint GENERATED ALWAYS AS IDENTITY,
  uuid uuid NOT NULL DEFAULT uuidv7(),
  societe_id bigint NOT NULL,
  user_id bigint NOT NULL,
  vehicule_id bigint NOT NULL,
  charge_id bigint NOT NULL,
  date_trajet date NOT NULL,
  annee smallint GENERATED ALWAYS AS (EXTRACT(YEAR FROM date_trajet)::smallint) STORED,
  depart text NOT NULL,
  arrivee text NOT NULL,
  motif text NOT NULL,
  aller_retour boolean NOT NULL DEFAULT false,
  kilometres integer NOT NULL,
  immatriculation_cle text COLLATE "C" NOT NULL,
  valide_le timestamptz(0) NULL,
  bareme_annee smallint NULL,
  bareme jsonb NULL,
  electrique boolean NULL,
  kilometres_avant integer NULL,
  montant_avant bigint NULL,
  montant_apres bigint NULL,
  montant bigint NULL,
  extourne_le timestamptz(0) NULL,
  created_at timestamptz(0) NOT NULL,
  updated_at timestamptz(0) NOT NULL,
  CONSTRAINT trajets_pkey PRIMARY KEY (id),
  CONSTRAINT trajets_uuid_unique UNIQUE (societe_id, uuid),
  CONSTRAINT trajets_societe_id_unique UNIQUE (societe_id, id),
  -- un trajet par charge, déposée comme une note de frais
  CONSTRAINT trajets_charge_unique UNIQUE (societe_id, charge_id),
  CONSTRAINT trajets_kilometres_entiers CHECK (kilometres BETWEEN 1 AND 100000),
  CONSTRAINT trajets_textes_bornes CHECK (char_length(depart) BETWEEN 1 AND 160 AND char_length(arrivee) BETWEEN 1 AND 160
    AND char_length(motif) BETWEEN 1 AND 255),
  -- calcul posé une fois, à la validation : barème copié, cumul d'avant, B avant et après, montant
  CONSTRAINT trajets_calcul_complet CHECK (num_nonnulls(valide_le, bareme_annee, bareme, electrique, kilometres_avant,
    montant_avant, montant_apres, montant) IN (0, 8)),
  CONSTRAINT trajets_calcul_coherent CHECK (valide_le IS NULL OR (montant = montant_apres - montant_avant AND montant >= 0
    AND montant_avant >= 0 AND kilometres_avant >= 0 AND jsonb_typeof(bareme) = 'object' AND bareme_annee BETWEEN 2000 AND annee)),
  CONSTRAINT trajets_extourne_apres_validation CHECK (extourne_le IS NULL OR valide_le IS NOT NULL),
  CONSTRAINT trajets_societe_fk FOREIGN KEY (societe_id) REFERENCES societes (id) ON DELETE RESTRICT,
  CONSTRAINT trajets_compte_fk FOREIGN KEY (societe_id, user_id) REFERENCES users (societe_id, id) ON DELETE RESTRICT,
  -- le véhicule du même compte
  CONSTRAINT trajets_vehicule_fk FOREIGN KEY (societe_id, vehicule_id, user_id) REFERENCES vehicules_personnels (societe_id, id, user_id) ON DELETE RESTRICT,
  CONSTRAINT trajets_charge_fk FOREIGN KEY (societe_id, charge_id) REFERENCES charges (societe_id, id) ON DELETE RESTRICT
);
-- cumul de l'année du compte pour une immatriculation, trajets validés non extournés
CREATE INDEX trajets_cumul_idx ON trajets (societe_id, user_id, immatriculation_cle, annee) INCLUDE (kilometres)
  WHERE valide_le IS NOT NULL AND extourne_le IS NULL;
-- « Mes trajets » du compte, les plus récents d'abord ; état annuel d'un compte et d'une immatriculation
CREATE INDEX trajets_compte_idx ON trajets (societe_id, user_id, date_trajet DESC, id DESC);
CREATE INDEX trajets_vehicule_idx ON trajets (societe_id, vehicule_id, user_id);

ALTER TABLE trajets ENABLE ROW LEVEL SECURITY;
ALTER TABLE trajets FORCE ROW LEVEL SECURITY;
-- Donnée de la société : le cumul de l'année se lit sur tous les trajets du compte ; l'ajout et la
-- modification suivent la portée de sa charge (lue sous la sécurité de `charges`)
CREATE POLICY trajets_lecture ON trajets FOR SELECT TO piliqi_app
  USING (societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint);
CREATE POLICY trajets_ajout ON trajets FOR INSERT TO piliqi_app
  WITH CHECK (societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint
    AND EXISTS (SELECT 1 FROM public.charges c WHERE c.societe_id = trajets.societe_id AND c.id = trajets.charge_id
      AND c.etablissement_id = ANY (string_to_array(NULLIF(current_setting('piliqi.etablissements_ecriture', true), ''), ',')::bigint[])));
CREATE POLICY trajets_modification ON trajets FOR UPDATE TO piliqi_app
  USING (societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint
    AND EXISTS (SELECT 1 FROM public.charges c WHERE c.societe_id = trajets.societe_id AND c.id = trajets.charge_id
      AND c.etablissement_id = ANY (string_to_array(NULLIF(current_setting('piliqi.etablissements_ecriture', true), ''), ',')::bigint[])))
  WITH CHECK (societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint);
-- suppression d'une charge non validée par sa fonction de la base (7.1)
CREATE POLICY trajets_suppression_fn_lecture ON trajets FOR SELECT TO piliqi_migrations
  USING (societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint);
CREATE POLICY trajets_suppression_fn ON trajets FOR DELETE TO piliqi_migrations
  USING (societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint AND valide_le IS NULL);
REVOKE ALL ON trajets FROM PUBLIC;
GRANT SELECT, INSERT, UPDATE ON trajets TO piliqi_app;
GRANT SELECT ON trajets TO piliqi_controle;

-- Véhicule : jamais à l'expert-comptable déclaré dans la société qu'il suit ; figé dès qu'un trajet validé le
-- porte (seul son remplacement se note) ; carte grise posée une fois ; remplacé, il ne change plus
CREATE OR REPLACE FUNCTION public.garde_vehicules_personnels() RETURNS trigger
  LANGUAGE plpgsql SET search_path = pg_catalog, public, pg_temp AS $$
BEGIN
  IF EXISTS (SELECT 1 FROM public.comptes_expert_comptable x WHERE x.societe_id = NEW.societe_id AND x.user_id = NEW.user_id) THEN
    RAISE EXCEPTION 'vehicules_personnels : l''expert-comptable déclaré n''a pas de véhicule dans la société qu''il suit';
  END IF;
  IF TG_OP = 'INSERT' THEN
    IF NEW.remplace_le IS NOT NULL OR NEW.carte_grise_chemin IS NOT NULL THEN
      RAISE EXCEPTION 'vehicules_personnels : un véhicule naît actif, sa carte grise jointe après ses contrôles';
    END IF;
    RETURN NEW;
  END IF;
  IF (NEW.id, NEW.uuid, NEW.societe_id, NEW.user_id, NEW.created_at) IS DISTINCT FROM (OLD.id, OLD.uuid, OLD.societe_id, OLD.user_id, OLD.created_at)
     OR (OLD.remplace_le IS NOT NULL AND (NEW.type, NEW.puissance_fiscale, NEW.electrique, NEW.immatriculation, NEW.carte_grise_chemin, NEW.remplace_le)
           IS DISTINCT FROM (OLD.type, OLD.puissance_fiscale, OLD.electrique, OLD.immatriculation, OLD.carte_grise_chemin, OLD.remplace_le))
     OR (OLD.carte_grise_chemin IS NOT NULL AND (NEW.carte_grise_nom, NEW.carte_grise_type_mime, NEW.carte_grise_taille,
           NEW.carte_grise_empreinte, NEW.carte_grise_chemin, NEW.carte_grise_chemin_affichage, NEW.carte_grise_empreinte_affichage, NEW.carte_grise_recue_le)
           IS DISTINCT FROM (OLD.carte_grise_nom, OLD.carte_grise_type_mime, OLD.carte_grise_taille,
           OLD.carte_grise_empreinte, OLD.carte_grise_chemin, OLD.carte_grise_chemin_affichage, OLD.carte_grise_empreinte_affichage, OLD.carte_grise_recue_le)) THEN
    RAISE EXCEPTION 'vehicules_personnels : un véhicule garde son compte, sa carte grise une fois jointe, et ne change plus une fois remplacé';
  END IF;
  IF (NEW.type, NEW.puissance_fiscale, NEW.electrique, NEW.immatriculation) IS DISTINCT FROM (OLD.type, OLD.puissance_fiscale, OLD.electrique, OLD.immatriculation)
     AND EXISTS (SELECT 1 FROM public.trajets t WHERE t.societe_id = OLD.societe_id AND t.vehicule_id = OLD.id AND t.valide_le IS NOT NULL) THEN
    RAISE EXCEPTION 'vehicules_personnels : un véhicule qui porte un trajet validé ne change plus ; un nouveau le remplace';
  END IF;
  RETURN NEW;
END $$;
CREATE OR REPLACE FUNCTION public.garde_kilometres_hors_piliqi() RETURNS trigger
  LANGUAGE plpgsql SET search_path = pg_catalog, public, pg_temp AS $$
BEGIN
  IF TG_OP = 'UPDATE' THEN
    RAISE EXCEPTION 'kilometres_hors_piliqi : les kilomètres déjà indemnisés hors de PILIQI sont figés une fois saisis';
  END IF;
  IF NOT EXISTS (SELECT 1 FROM public.vehicules_personnels v WHERE v.societe_id = NEW.societe_id AND v.user_id = NEW.user_id
                   AND v.immatriculation_cle = public.forme_compacte(NEW.immatriculation)) THEN
    RAISE EXCEPTION 'kilometres_hors_piliqi : les kilomètres se saisissent pour un véhicule du compte';
  END IF;
  RETURN NEW;
END $$;
-- Trajet : véhicule actif du compte, kilomètres hors de PILIQI de l'année saisis avant, charge d'un trajet
-- non validée déposée par le compte ; calcul posé une fois, sous le verrou de la ligne des kilomètres de
-- l'année, au cumul des trajets validés non extournés ; validé, il ne change plus, sauf son extourne, une fois
CREATE OR REPLACE FUNCTION public.garde_trajets() RETURNS trigger
  LANGUAGE plpgsql SET search_path = pg_catalog, public, pg_temp AS $$
DECLARE
  v record; hors integer; deja bigint;
BEGIN
  IF TG_OP = 'INSERT' OR NEW.vehicule_id IS DISTINCT FROM OLD.vehicule_id THEN
    SELECT ve.immatriculation_cle, ve.remplace_le INTO v FROM public.vehicules_personnels ve
     WHERE ve.societe_id = NEW.societe_id AND ve.id = NEW.vehicule_id AND ve.user_id = NEW.user_id;
    -- un véhicule actif du compte ; pour le trajet nouveau de « Corriger », aussi celui du trajet corrigé, même remplacé depuis
    IF NOT FOUND OR (v.remplace_le IS NOT NULL AND NOT EXISTS (
         SELECT 1 FROM public.charges c JOIN public.trajets o ON o.societe_id = c.societe_id AND o.charge_id = c.charge_d_origine_id
          WHERE c.societe_id = NEW.societe_id AND c.id = NEW.charge_id AND o.vehicule_id = NEW.vehicule_id)) THEN
      RAISE EXCEPTION 'trajets : un trajet se fait avec un véhicule actif du compte, ou celui du trajet qu''il corrige';
    END IF;
    NEW.immatriculation_cle := v.immatriculation_cle;
  END IF;
  IF TG_OP = 'INSERT' THEN
    IF num_nonnulls(NEW.valide_le, NEW.bareme_annee, NEW.bareme, NEW.electrique, NEW.kilometres_avant, NEW.montant_avant,
                    NEW.montant_apres, NEW.montant, NEW.extourne_le) > 0 THEN
      RAISE EXCEPTION 'trajets : le montant se calcule à la validation, jamais avant';
    END IF;
    -- sa charge, non validée : la note de frais déposée par le compte du trajet, ou la charge nouvelle de « Corriger »
    -- (écrite par qui corrige), dont le trajet corrigé, déjà extourné, est du même compte
    IF NOT EXISTS (SELECT 1 FROM public.charges c WHERE c.societe_id = NEW.societe_id AND c.id = NEW.charge_id AND c.origine = 'trajet'
                     AND c.nature = 'charge' AND c.etat <> 'validee'
                     AND ((c.charge_d_origine_id IS NULL AND c.note_de_frais AND c.deposee_par_id = NEW.user_id)
                       OR EXISTS (SELECT 1 FROM public.trajets o WHERE o.societe_id = c.societe_id AND o.charge_id = c.charge_d_origine_id
                                    AND o.user_id = NEW.user_id AND o.extourne_le IS NOT NULL))) THEN
      RAISE EXCEPTION 'trajets : un trajet a sa charge d''indemnités kilométriques non validée : sa note de frais, ou la charge nouvelle du trajet qu''il corrige';
    END IF;
  ELSE
    IF (NEW.id, NEW.uuid, NEW.societe_id, NEW.user_id, NEW.charge_id, NEW.created_at) IS DISTINCT FROM (OLD.id, OLD.uuid, OLD.societe_id, OLD.user_id, OLD.charge_id, OLD.created_at)
       OR (OLD.valide_le IS NOT NULL AND (NEW.vehicule_id, NEW.date_trajet, NEW.depart, NEW.arrivee, NEW.motif, NEW.aller_retour, NEW.kilometres,
             NEW.immatriculation_cle, NEW.valide_le, NEW.bareme_annee, NEW.bareme, NEW.electrique, NEW.kilometres_avant, NEW.montant_avant,
             NEW.montant_apres, NEW.montant) IS DISTINCT FROM (OLD.vehicule_id, OLD.date_trajet, OLD.depart, OLD.arrivee, OLD.motif, OLD.aller_retour,
             OLD.kilometres, OLD.immatriculation_cle, OLD.valide_le, OLD.bareme_annee, OLD.bareme, OLD.electrique, OLD.kilometres_avant,
             OLD.montant_avant, OLD.montant_apres, OLD.montant))
       OR (OLD.extourne_le IS NOT NULL AND NEW.extourne_le IS DISTINCT FROM OLD.extourne_le) THEN
      RAISE EXCEPTION 'trajets : un trajet validé ne change plus ; « Corriger » l''extourne une fois et en crée un nouveau';
    END IF;
    IF OLD.extourne_le IS NULL AND NEW.extourne_le IS NOT NULL
       AND NOT EXISTS (SELECT 1 FROM public.charges c WHERE c.societe_id = NEW.societe_id AND c.charge_d_origine_id = NEW.charge_id AND c.nature = 'extourne') THEN
      RAISE EXCEPTION 'trajets : un trajet s''extourne avec sa charge';
    END IF;
    IF OLD.valide_le IS NULL AND NEW.valide_le IS NOT NULL THEN
      IF NOT EXISTS (SELECT 1 FROM public.vehicules_personnels ve WHERE ve.societe_id = NEW.societe_id AND ve.id = NEW.vehicule_id
                       AND ve.carte_grise_chemin IS NOT NULL AND ve.electrique = NEW.electrique) THEN
        RAISE EXCEPTION 'trajets : un trajet se valide avec la carte grise de son véhicule';
      END IF;
      -- verrou de la ligne des kilomètres de l'année (déjà pris par l'action, dans le même ordre pour tous), puis le cumul
      SELECT k.kilometres INTO hors FROM public.kilometres_hors_piliqi k
       WHERE k.societe_id = NEW.societe_id AND k.user_id = NEW.user_id AND k.immatriculation_cle = NEW.immatriculation_cle
         AND k.annee = EXTRACT(YEAR FROM NEW.date_trajet)::smallint
       FOR NO KEY UPDATE;
      IF NOT FOUND THEN
        RAISE EXCEPTION 'trajets : les kilomètres déjà indemnisés cette année hors de PILIQI se saisissent avant le premier trajet de l''année';
      END IF;
      SELECT coalesce(sum(t.kilometres), 0) INTO deja FROM public.trajets t
       WHERE t.societe_id = NEW.societe_id AND t.user_id = NEW.user_id AND t.immatriculation_cle = NEW.immatriculation_cle
         AND t.annee = EXTRACT(YEAR FROM NEW.date_trajet)::smallint AND t.valide_le IS NOT NULL AND t.extourne_le IS NULL AND t.id <> NEW.id;
      IF NEW.kilometres_avant <> hors + deja THEN
        RAISE EXCEPTION 'trajets : le cumul d''avant est celui de l''année du compte pour cette immatriculation, trajets extournés exclus';
      END IF;
    END IF;
  END IF;
  -- les kilomètres hors de PILIQI de l'année se saisissent avant le premier trajet de l'année
  IF NOT EXISTS (SELECT 1 FROM public.kilometres_hors_piliqi k WHERE k.societe_id = NEW.societe_id AND k.user_id = NEW.user_id
                   AND k.immatriculation_cle = NEW.immatriculation_cle AND k.annee = EXTRACT(YEAR FROM NEW.date_trajet)::smallint) THEN
    RAISE EXCEPTION 'trajets : les kilomètres déjà indemnisés cette année hors de PILIQI se saisissent avant le premier trajet de l''année';
  END IF;
  RETURN NEW;
END $$;
CREATE OR REPLACE FUNCTION public.garde_trajets_effaces() RETURNS trigger
  LANGUAGE plpgsql SET search_path = pg_catalog, public, pg_temp AS $$
BEGIN
  IF current_user <> 'piliqi_migrations' OR OLD.valide_le IS NOT NULL THEN
    RAISE EXCEPTION 'trajets_effaces : un trajet ne s''efface qu''avec sa charge non validée, par la fonction de la base';
  END IF;
  RETURN OLD;
END $$;
REVOKE EXECUTE ON FUNCTION public.garde_vehicules_personnels(), public.garde_kilometres_hors_piliqi(), public.garde_trajets(), public.garde_trajets_effaces() FROM PUBLIC;
CREATE TRIGGER vehicules_personnels_garde BEFORE INSERT OR UPDATE ON vehicules_personnels FOR EACH ROW EXECUTE FUNCTION public.garde_vehicules_personnels();
CREATE TRIGGER kilometres_hors_piliqi_garde BEFORE INSERT OR UPDATE ON kilometres_hors_piliqi FOR EACH ROW EXECUTE FUNCTION public.garde_kilometres_hors_piliqi();
CREATE TRIGGER trajets_garde BEFORE INSERT OR UPDATE ON trajets FOR EACH ROW EXECUTE FUNCTION public.garde_trajets();
CREATE TRIGGER trajets_effaces BEFORE DELETE ON trajets FOR EACH ROW EXECUTE FUNCTION public.garde_trajets_effaces();
-- à la validation de la transaction, la charge du trajet est relue (charges_verifier_coherence)
CREATE CONSTRAINT TRIGGER trajets_charge_coherente AFTER INSERT OR UPDATE ON trajets DEFERRABLE INITIALLY DEFERRED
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
  vehicule_id bigint NULL,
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
  jointe_au_vehicule boolean NOT NULL DEFAULT false,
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
  CONSTRAINT fichiers_en_controle_societe_role_connu CHECK (role IN ('piece_de_charge', 'document_fournisseur', 'carte_grise')),
  CONSTRAINT fichiers_en_controle_societe_un_seul_document CHECK (
    (role = 'piece_de_charge' AND charge_id IS NOT NULL AND fournisseur_id IS NULL AND vehicule_id IS NULL AND piece_jointe_fournisseur_id IS NULL AND NOT jointe_au_vehicule)
    OR (role = 'document_fournisseur' AND fournisseur_id IS NOT NULL AND charge_id IS NULL AND vehicule_id IS NULL AND piece_de_charge_id IS NULL AND NOT jointe_au_vehicule)
    OR (role = 'carte_grise' AND vehicule_id IS NOT NULL AND charge_id IS NULL AND fournisseur_id IS NULL AND piece_de_charge_id IS NULL AND piece_jointe_fournisseur_id IS NULL
        AND NOT compte_dans_la_place)),
  CONSTRAINT fichiers_en_controle_societe_etat_connu CHECK (etat IN ('en_controle', 'accepte', 'refuse')),
  CONSTRAINT fichiers_en_controle_societe_refus_connu CHECK (
    (etat = 'refuse') = (raison_refus IS NOT NULL)
    AND (raison_refus IS NULL OR raison_refus IN ('type', 'taille', 'nombre', 'pdf_dangereux', 'antivirus', 'controle_indisponible', 'heic_non_converti', 'fichier_en_double'))),
  CONSTRAINT fichiers_en_controle_societe_fin_du_controle CHECK ((etat = 'en_controle') = (termine_le IS NULL)),
  CONSTRAINT fichiers_en_controle_societe_empreinte_lisible CHECK (empreinte IS NULL OR empreinte ~ '^[0-9a-f]{64}$'),
  CONSTRAINT fichiers_en_controle_societe_jointe_si_acceptee CHECK (etat = 'accepte' OR (piece_de_charge_id IS NULL AND piece_jointe_fournisseur_id IS NULL AND NOT jointe_au_vehicule)),
  CONSTRAINT fichiers_en_controle_societe_taille_positive CHECK (taille >= 0),
  CONSTRAINT fichiers_en_controle_societe_textes_bornes CHECK (char_length(nom) BETWEEN 1 AND 255 AND char_length(chemin_zone) BETWEEN 1 AND 255
    AND (libelle IS NULL OR char_length(libelle) BETWEEN 1 AND 120) AND char_length(ajoute_par_nom) BETWEEN 1 AND 120),
  CONSTRAINT fichiers_en_controle_societe_un_auteur CHECK (num_nonnulls(ajoute_par_id, ajoute_par_cabinet_id) = 1),
  CONSTRAINT fichiers_en_controle_societe_cabinet_lien CHECK (ajoute_par_cabinet_id IS NULL OR (ajoute_cabinet_id IS NOT NULL AND ajoute_lien_id IS NOT NULL)),
  -- document d'une fiche de fournisseur : jamais par un compte du cabinet lié ni par l'expert-comptable déclaré (catalogue.md:102)
  CONSTRAINT fichiers_en_controle_societe_fournisseur_sans_comptable CHECK (role <> 'document_fournisseur' OR (ajoute_par_cabinet_id IS NULL AND ajoute_lien_id IS NULL)),
  CONSTRAINT fichiers_en_controle_societe_societe_fk FOREIGN KEY (societe_id) REFERENCES societes (id) ON DELETE RESTRICT,
  CONSTRAINT fichiers_en_controle_societe_charge_fk FOREIGN KEY (societe_id, charge_id) REFERENCES charges (societe_id, id) ON DELETE RESTRICT,
  CONSTRAINT fichiers_en_controle_societe_fournisseur_fk FOREIGN KEY (societe_id, fournisseur_id) REFERENCES fournisseurs (societe_id, id) ON DELETE RESTRICT,
  CONSTRAINT fichiers_en_controle_societe_piece_fk FOREIGN KEY (societe_id, piece_de_charge_id) REFERENCES pieces_de_charge (societe_id, id) ON DELETE RESTRICT,
  CONSTRAINT fichiers_en_controle_societe_vehicule_fk FOREIGN KEY (societe_id, vehicule_id) REFERENCES vehicules_personnels (societe_id, id) ON DELETE RESTRICT,
  CONSTRAINT fichiers_en_controle_societe_piece_jointe_fk FOREIGN KEY (societe_id, piece_jointe_fournisseur_id) REFERENCES pieces_jointes_fournisseurs (societe_id, id) ON DELETE RESTRICT,
  CONSTRAINT fichiers_en_controle_societe_ajoute_par_fk FOREIGN KEY (societe_id, ajoute_par_id) REFERENCES users (societe_id, id) ON DELETE RESTRICT,
  CONSTRAINT fichiers_en_controle_societe_lien_fk FOREIGN KEY (societe_id, ajoute_lien_id) REFERENCES liens_cabinet (societe_id, id) ON DELETE RESTRICT,
  CONSTRAINT fichiers_en_controle_societe_lien_cabinet_fk FOREIGN KEY (societe_id, ajoute_lien_id, ajoute_cabinet_id) REFERENCES liens_cabinet (societe_id, id, cabinet_id) ON DELETE RESTRICT,
  CONSTRAINT fichiers_en_controle_societe_par_cabinet_fk FOREIGN KEY (ajoute_cabinet_id, ajoute_par_cabinet_id) REFERENCES users (societe_id, id) ON DELETE RESTRICT
);
CREATE INDEX fichiers_en_controle_societe_attente_idx ON fichiers_en_controle_societe (societe_id, envoye_le) WHERE etat = 'en_controle';
CREATE INDEX fichiers_en_controle_societe_envoye_le_idx ON fichiers_en_controle_societe (societe_id, envoye_le, id);
CREATE INDEX fichiers_en_controle_societe_place_idx ON fichiers_en_controle_societe (societe_id) INCLUDE (taille)
  WHERE compte_dans_la_place AND etat <> 'refuse' AND piece_de_charge_id IS NULL AND piece_jointe_fournisseur_id IS NULL AND NOT jointe_au_vehicule;
CREATE INDEX fichiers_en_controle_societe_vehicule_idx ON fichiers_en_controle_societe (societe_id, vehicule_id) WHERE vehicule_id IS NOT NULL;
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
         THEN vehicule_id IS NOT NULL OR NULLIF(current_setting('piliqi.etablissement_id', true), '') IS NULL
         ELSE EXISTS (SELECT 1 FROM public.charges c WHERE c.societe_id = fichiers_en_controle_societe.societe_id AND c.id = fichiers_en_controle_societe.charge_id) END));
CREATE POLICY fichiers_en_controle_societe_ajout ON fichiers_en_controle_societe FOR INSERT TO piliqi_app
  WITH CHECK (societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint
    AND (CASE WHEN charge_id IS NULL
         THEN vehicule_id IS NOT NULL OR NULLIF(current_setting('piliqi.etablissement_id', true), '') IS NULL
         ELSE EXISTS (SELECT 1 FROM public.charges c WHERE c.societe_id = fichiers_en_controle_societe.societe_id AND c.id = fichiers_en_controle_societe.charge_id
           AND ((c.etablissement_id IS NULL AND NULLIF(current_setting('piliqi.etablissement_id', true), '') IS NULL)
             OR c.etablissement_id = ANY (string_to_array(NULLIF(current_setting('piliqi.etablissements_ecriture', true), ''), ',')::bigint[]))) END));
CREATE POLICY fichiers_en_controle_societe_modification ON fichiers_en_controle_societe FOR UPDATE TO piliqi_app
  USING (societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint
    AND (CASE WHEN charge_id IS NULL
         THEN vehicule_id IS NOT NULL OR NULLIF(current_setting('piliqi.etablissement_id', true), '') IS NULL
         ELSE EXISTS (SELECT 1 FROM public.charges c WHERE c.societe_id = fichiers_en_controle_societe.societe_id AND c.id = fichiers_en_controle_societe.charge_id
           AND ((c.etablissement_id IS NULL AND NULLIF(current_setting('piliqi.etablissement_id', true), '') IS NULL)
             OR c.etablissement_id = ANY (string_to_array(NULLIF(current_setting('piliqi.etablissements_ecriture', true), ''), ',')::bigint[]))) END))
  WITH CHECK (societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint
    AND (CASE WHEN charge_id IS NULL
         THEN vehicule_id IS NOT NULL OR NULLIF(current_setting('piliqi.etablissement_id', true), '') IS NULL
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
  IF (NEW.id, NEW.uuid, NEW.societe_id, NEW.envoi, NEW.ordre, NEW.role, NEW.charge_id, NEW.fournisseur_id, NEW.vehicule_id, NEW.libelle, NEW.facture_papier,
      NEW.nom, NEW.taille, NEW.compte_dans_la_place, NEW.chemin_zone, NEW.ajoute_par_id, NEW.ajoute_par_cabinet_id, NEW.ajoute_cabinet_id,
      NEW.ajoute_lien_id, NEW.ajoute_par_nom, NEW.envoye_le)
     IS DISTINCT FROM
     (OLD.id, OLD.uuid, OLD.societe_id, OLD.envoi, OLD.ordre, OLD.role, OLD.charge_id, OLD.fournisseur_id, OLD.vehicule_id, OLD.libelle, OLD.facture_papier,
      OLD.nom, OLD.taille, OLD.compte_dans_la_place, OLD.chemin_zone, OLD.ajoute_par_id, OLD.ajoute_par_cabinet_id, OLD.ajoute_cabinet_id,
      OLD.ajoute_lien_id, OLD.ajoute_par_nom, OLD.envoye_le)
     OR (OLD.etat <> 'en_controle' AND (NEW.etat, NEW.raison_refus, NEW.termine_le, NEW.empreinte) IS DISTINCT FROM (OLD.etat, OLD.raison_refus, OLD.termine_le, OLD.empreinte))
     OR (OLD.piece_de_charge_id IS NOT NULL AND NEW.piece_de_charge_id IS DISTINCT FROM OLD.piece_de_charge_id)
     OR (OLD.piece_jointe_fournisseur_id IS NOT NULL AND NEW.piece_jointe_fournisseur_id IS DISTINCT FROM OLD.piece_jointe_fournisseur_id)
     OR (OLD.jointe_au_vehicule AND NOT NEW.jointe_au_vehicule) THEN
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
  IF NEW.etat <> 'en_controle' OR NEW.piece_de_charge_id IS NOT NULL OR NEW.piece_jointe_fournisseur_id IS NOT NULL OR NEW.jointe_au_vehicule
     OR NOT public.charges_garde_lien_actif(NEW.societe_id, NEW.ajoute_lien_id)
     OR etat_charge IS NOT DISTINCT FROM 'validee' THEN
    RAISE EXCEPTION 'fichiers_en_controle_societe_ajout : un fichier entre en contrôle, par un lien actif pour un comptable, jamais pour une charge validée';
  END IF;
  -- la carte grise d'un véhicule se dépose une fois, par son compte, tant que le véhicule n'a ni carte grise ni remplaçant
  IF NEW.vehicule_id IS NOT NULL AND NOT EXISTS (SELECT 1 FROM public.vehicules_personnels v
       WHERE v.societe_id = NEW.societe_id AND v.id = NEW.vehicule_id AND v.user_id = NEW.ajoute_par_id
         AND v.carte_grise_chemin IS NULL AND v.remplace_le IS NULL) THEN
    RAISE EXCEPTION 'fichiers_en_controle_societe_ajout : la carte grise se dépose par le compte du véhicule, une fois, sur un véhicule actif';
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
    -- copie nettoyée d'une photo (JPEG d'un HEIC compris) : faite par PILIQI, effacée avec elle, jamais comptée
    SELECT p.chemin_affichage, 0::bigint, false FROM public.pieces_de_charge p
     WHERE p.societe_id = la_charge.societe_id AND p.charge_id = la_charge.id AND p.chemin_affichage IS NOT NULL
    UNION ALL
    -- PDF d'une photo de facture papier : fait par PILIQI, effacé avec elle, jamais compté
    SELECT p.chemin_pdf_papier, 0::bigint, false FROM public.pieces_de_charge p
     WHERE p.societe_id = la_charge.societe_id AND p.charge_id = la_charge.id AND p.chemin_pdf_papier IS NOT NULL
    UNION ALL
    SELECT f.chemin_zone, f.taille, f.compte_dans_la_place FROM public.fichiers_en_controle_societe f
     WHERE f.societe_id = la_charge.societe_id AND f.charge_id = la_charge.id AND f.piece_de_charge_id IS NULL AND f.etat <> 'refuse';
  DELETE FROM public.fichiers_en_controle_societe f WHERE f.societe_id = la_charge.societe_id AND f.charge_id = la_charge.id;
  DELETE FROM public.pieces_de_charge p WHERE p.societe_id = la_charge.societe_id AND p.charge_id = la_charge.id;
  DELETE FROM public.lignes_de_charge l WHERE l.societe_id = la_charge.societe_id AND l.charge_id = la_charge.id;
  DELETE FROM public.trajets t WHERE t.societe_id = la_charge.societe_id AND t.charge_id = la_charge.id;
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
      (f.etat = 'accepte' AND f.piece_de_charge_id IS NULL AND f.piece_jointe_fournisseur_id IS NULL AND NOT f.jointe_au_vehicule);
END $$;
REVOKE EXECUTE ON FUNCTION public.effacer_envois_de_charges_echus() FROM PUBLIC;
GRANT EXECUTE ON FUNCTION public.effacer_envois_de_charges_echus() TO piliqi_app;

-- 7.3 Lectures du cabinet lié dans le dossier de son client
--     (isolation-espace-de-la-societe.md, l. 64 ; isolation-cabinets.md, l. 23, 33 et 35).
--     Le contexte est celui de l'espace du cabinet : piliqi.societe_id = le cabinet. La transaction
--     de la page appelle d'abord verrouiller_lien_du_cabinet(…, 'lire') ; chaque lecture revérifie,
--     sans verrou, le lien actif, la case, le cabinet vérifié et actif, et le compte (équipe du
--     dossier ou propriétaire du cabinet), passé en paramètre (tables-de-la-base.md:125).
CREATE OR REPLACE FUNCTION public.lien_actif_du_cabinet_pour_les_charges(p_lien uuid, p_compte bigint)
  RETURNS TABLE (lien_id bigint, societe_id bigint, tous_les_etablissements boolean)
  LANGUAGE sql STABLE SECURITY DEFINER SET search_path = pg_catalog, public, pg_temp AS $$
  SELECT l.id, l.societe_id, l.tous_les_etablissements FROM public.liens_cabinet l
   WHERE l.uuid = p_lien
     AND l.cabinet_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint
     AND l.etat = 'actif' AND EXISTS (SELECT 1 FROM public.autorisations_cabinet a WHERE a.societe_id = l.societe_id AND a.lien_id = l.id AND a.autorisation = 'charges')
     AND EXISTS (SELECT 1 FROM public.societes s WHERE s.id = l.cabinet_id AND s.type_activite = 'cabinet' AND s.validee_le IS NOT NULL AND s.statut = 'active')
     AND (EXISTS (SELECT 1 FROM public.dossiers_cabinet d JOIN public.equipes_dossier q ON q.societe_id = d.societe_id AND q.dossier_id = d.id
                   WHERE d.societe_id = l.cabinet_id AND d.lien_id = l.id AND q.user_id = p_compte)
       OR EXISTS (SELECT 1 FROM public.users u WHERE u.societe_id = l.cabinet_id AND u.id = p_compte AND u.proprietaire))
$$;
REVOKE EXECUTE ON FUNCTION public.lien_actif_du_cabinet_pour_les_charges(uuid, bigint) FROM PUBLIC;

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
CREATE OR REPLACE FUNCTION public.charges_du_lien_du_mois(p_lien uuid, p_compte bigint, p_mois date, p_etablissement uuid,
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
  SELECT * INTO le_lien FROM public.lien_actif_du_cabinet_pour_les_charges(p_lien, p_compte);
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
REVOKE EXECUTE ON FUNCTION public.charges_du_lien_du_mois(uuid, bigint, date, uuid, boolean, text, uuid) FROM PUBLIC;
GRANT EXECUTE ON FUNCTION public.charges_du_lien_du_mois(uuid, bigint, date, uuid, boolean, text, uuid) TO piliqi_app;

-- Grille « type de charge × mois » et tuiles de l'année : une ligne par type, mois et état,
-- l'extourne d'une charge et l'avoir comptés en moins, l'extourne d'un avoir en plus
CREATE OR REPLACE FUNCTION public.grille_des_charges_du_lien(p_lien uuid, p_compte bigint, p_annee integer, p_etablissement uuid, p_toute_la_societe_seulement boolean)
  RETURNS TABLE (type text, type_de_la_societe_uuid uuid, mois date, etat text, nombre bigint,
                 total_ht bigint, total_tva bigint, total_ttc bigint, total_tva_deductible bigint)
  LANGUAGE plpgsql STABLE SECURITY DEFINER SET search_path = pg_catalog, public, pg_temp AS $$
DECLARE
  le_lien record; l_etab bigint;
BEGIN
  SELECT * INTO le_lien FROM public.lien_actif_du_cabinet_pour_les_charges(p_lien, p_compte);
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
REVOKE EXECUTE ON FUNCTION public.grille_des_charges_du_lien(uuid, bigint, integer, uuid, boolean) FROM PUBLIC;
GRANT EXECUTE ON FUNCTION public.grille_des_charges_du_lien(uuid, bigint, integer, uuid, boolean) TO piliqi_app;

-- Une charge ouverte, ses lignes et ses fichiers (sans la pièce d'une facture de PILIQI
-- quand le lien n'ouvre pas tous les établissements)
CREATE OR REPLACE FUNCTION public.lignes_d_une_charge_du_lien(p_lien uuid, p_compte bigint, p_charge uuid)
  RETURNS TABLE (uuid uuid, rang smallint, nature text, affectation text, taux smallint, sans_tva boolean, ht bigint, taxe_de_la_piece bigint,
                 tva bigint, ttc bigint, pourcentage_nature integer, prorata_applique integer, tva_deductible bigint, tva_a_verifier boolean,
                 immobilisation boolean, immeuble boolean, beneficiaire text, nature_article text)
  LANGUAGE plpgsql STABLE SECURITY DEFINER SET search_path = pg_catalog, public, pg_temp AS $$
DECLARE
  le_lien record;
BEGIN
  SELECT * INTO le_lien FROM public.lien_actif_du_cabinet_pour_les_charges(p_lien, p_compte);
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
REVOKE EXECUTE ON FUNCTION public.lignes_d_une_charge_du_lien(uuid, bigint, uuid) FROM PUBLIC;
GRANT EXECUTE ON FUNCTION public.lignes_d_une_charge_du_lien(uuid, bigint, uuid) TO piliqi_app;

CREATE OR REPLACE FUNCTION public.fichiers_d_une_charge_du_lien(p_lien uuid, p_compte bigint, p_charge uuid)
  RETURNS TABLE (uuid uuid, ordre smallint, nom text, type_mime text, taille bigint, chemin_original text, chemin_affichage text,
                 bloquee boolean, ajoutee_par_nom text, recu_le timestamptz, retiree_le timestamptz, retiree_par_nom text)
  LANGUAGE plpgsql STABLE SECURITY DEFINER SET search_path = pg_catalog, public, pg_temp AS $$
DECLARE
  le_lien record;
BEGIN
  SELECT * INTO le_lien FROM public.lien_actif_du_cabinet_pour_les_charges(p_lien, p_compte);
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
REVOKE EXECUTE ON FUNCTION public.fichiers_d_une_charge_du_lien(uuid, bigint, uuid) FROM PUBLIC;
GRANT EXECUTE ON FUNCTION public.fichiers_d_une_charge_du_lien(uuid, bigint, uuid) TO piliqi_app;

-- Pièce d'un trajet, pour le cabinet qui valide (charges-et-tva.md:52 : l'état du trajet établi par PILIQI
-- avec la carte grise du véhicule) : trajet, calcul posé à sa validation, véhicule, carte grise et kilomètres
-- de l'année saisis hors de PILIQI pour ce compte et cette immatriculation. Les trois politiques ne laissent lire
-- à la fonction que les trajets des charges que le lien ouvre (sous la sécurité de `charges`), leur véhicule et la
-- ligne de leurs kilomètres hors de PILIQI ; jamais le cumul des autres trajets du compte.
CREATE POLICY trajets_lecture_par_le_lien_fn ON trajets FOR SELECT TO piliqi_migrations
  USING (EXISTS (SELECT 1 FROM public.charges c WHERE c.societe_id = trajets.societe_id AND c.id = trajets.charge_id));
CREATE POLICY vehicules_personnels_lecture_par_le_lien_fn ON vehicules_personnels FOR SELECT TO piliqi_migrations
  USING (EXISTS (SELECT 1 FROM public.trajets t WHERE t.societe_id = vehicules_personnels.societe_id AND t.vehicule_id = vehicules_personnels.id));
CREATE POLICY kilometres_hors_piliqi_lecture_par_le_lien_fn ON kilometres_hors_piliqi FOR SELECT TO piliqi_migrations
  USING (EXISTS (SELECT 1 FROM public.trajets t WHERE t.societe_id = kilometres_hors_piliqi.societe_id AND t.user_id = kilometres_hors_piliqi.user_id
    AND t.immatriculation_cle = kilometres_hors_piliqi.immatriculation_cle AND t.annee = kilometres_hors_piliqi.annee));

CREATE OR REPLACE FUNCTION public.trajet_d_une_charge_du_lien(p_lien uuid, p_compte bigint, p_charge uuid)
  RETURNS TABLE (uuid uuid, date_trajet date, depart text, arrivee text, motif text, aller_retour boolean, kilometres integer,
                 valide_le timestamptz, bareme_annee smallint, bareme jsonb, electrique boolean, kilometres_avant integer,
                 montant_avant bigint, montant_apres bigint, montant bigint, extourne_le timestamptz,
                 vehicule_uuid uuid, vehicule_type text, puissance_fiscale smallint, vehicule_electrique boolean, immatriculation text,
                 vehicule_remplace_le timestamptz, carte_grise_nom text, carte_grise_type_mime text, carte_grise_chemin text,
                 carte_grise_chemin_affichage text, kilometres_hors_piliqi integer)
  LANGUAGE plpgsql STABLE SECURITY DEFINER SET search_path = pg_catalog, public, pg_temp AS $$
DECLARE
  le_lien record;
BEGIN
  SELECT * INTO le_lien FROM public.lien_actif_du_cabinet_pour_les_charges(p_lien, p_compte);
  IF NOT FOUND THEN RETURN; END IF;
  RETURN QUERY
    SELECT t.uuid, t.date_trajet, t.depart, t.arrivee, t.motif, t.aller_retour, t.kilometres, t.valide_le, t.bareme_annee, t.bareme,
           t.electrique, t.kilometres_avant, t.montant_avant, t.montant_apres, t.montant, t.extourne_le,
           v.uuid, v.type, v.puissance_fiscale, v.electrique, v.immatriculation, v.remplace_le,
           v.carte_grise_nom, v.carte_grise_type_mime, v.carte_grise_chemin, v.carte_grise_chemin_affichage, k.kilometres
      FROM public.charges c
      JOIN public.trajets t ON t.societe_id = c.societe_id AND t.charge_id = c.id
      JOIN public.vehicules_personnels v ON v.societe_id = t.societe_id AND v.id = t.vehicule_id
      LEFT JOIN public.kilometres_hors_piliqi k ON k.societe_id = t.societe_id AND k.user_id = t.user_id
        AND k.immatriculation_cle = t.immatriculation_cle AND k.annee = t.annee
     WHERE c.societe_id = le_lien.societe_id AND c.uuid = p_charge
       AND (c.etablissement_id IS NULL OR le_lien.tous_les_etablissements
         OR EXISTS (SELECT 1 FROM public.etablissements_cabinet x WHERE x.societe_id = le_lien.societe_id AND x.lien_id = le_lien.lien_id AND x.etablissement_id = c.etablissement_id));
END $$;
REVOKE EXECUTE ON FUNCTION public.trajet_d_une_charge_du_lien(uuid, bigint, uuid) FROM PUBLIC;
GRANT EXECUTE ON FUNCTION public.trajet_d_une_charge_du_lien(uuid, bigint, uuid) TO piliqi_app;

-- Nombre de charges à valider de chaque client lié, par établissement que le lien ouvre
-- et pour « Toute la société » (accueil et tableau de bord du cabinet) : les lignes des liens
-- du compte se verrouillent en partage, dans l'ordre des id, puis la lecture les relit
CREATE OR REPLACE FUNCTION public.charges_a_valider_des_liens_du_cabinet(p_compte bigint)
  RETURNS TABLE (lien_uuid uuid, etablissement_uuid uuid, nombre bigint, pieces_sans_chiffres bigint)
  LANGUAGE plpgsql VOLATILE SECURITY DEFINER SET search_path = pg_catalog, public, pg_temp AS $$
#variable_conflict use_column
DECLARE
  ctx bigint := NULLIF(current_setting('piliqi.societe_id', true), '')::bigint;
  est_proprietaire boolean;
BEGIN
  SELECT u.proprietaire INTO est_proprietaire FROM public.users u WHERE u.societe_id = ctx AND u.id = p_compte;
  IF NOT FOUND OR NOT EXISTS (SELECT 1 FROM public.societes s WHERE s.id = ctx AND s.type_activite = 'cabinet' AND s.validee_le IS NOT NULL AND s.statut = 'active') THEN
    RETURN;
  END IF;
  PERFORM 1 FROM public.liens_cabinet l
   WHERE l.cabinet_id = ctx
     AND (est_proprietaire OR EXISTS (SELECT 1 FROM public.dossiers_cabinet d JOIN public.equipes_dossier q ON q.societe_id = d.societe_id AND q.dossier_id = d.id
                                       WHERE d.societe_id = ctx AND d.lien_id = l.id AND q.user_id = p_compte))
   ORDER BY l.id
   FOR SHARE OF l;
  RETURN QUERY
    SELECT l.uuid, e.uuid, count(*), count(*) FILTER (WHERE c.etat = 'piece_sans_chiffres')
      FROM public.liens_cabinet l
      JOIN public.charges c ON c.societe_id = l.societe_id AND c.etat IN ('a_valider', 'piece_sans_chiffres')
      LEFT JOIN public.etablissements e ON e.societe_id = c.societe_id AND e.id = c.etablissement_id
     WHERE l.cabinet_id = ctx
       AND l.etat = 'actif' AND EXISTS (SELECT 1 FROM public.autorisations_cabinet a WHERE a.societe_id = l.societe_id AND a.lien_id = l.id AND a.autorisation = 'charges')
       AND (est_proprietaire OR EXISTS (SELECT 1 FROM public.dossiers_cabinet d JOIN public.equipes_dossier q ON q.societe_id = d.societe_id AND q.dossier_id = d.id
                                         WHERE d.societe_id = ctx AND d.lien_id = l.id AND q.user_id = p_compte))
       AND (c.etablissement_id IS NULL OR l.tous_les_etablissements
         OR EXISTS (SELECT 1 FROM public.etablissements_cabinet x WHERE x.societe_id = l.societe_id AND x.lien_id = l.id AND x.etablissement_id = c.etablissement_id))
     GROUP BY l.uuid, e.uuid;
END $$;
REVOKE EXECUTE ON FUNCTION public.charges_a_valider_des_liens_du_cabinet(bigint) FROM PUBLIC;
GRANT EXECUTE ON FUNCTION public.charges_a_valider_des_liens_du_cabinet(bigint) TO piliqi_app;

RESET ROLE;
-- =====================================================================
-- 8. Essais (données d'essai fictives ; le rôle de PILIQI sous la
--    sécurité au niveau des lignes, le rôle du contrôle pour l'isolation)
-- =====================================================================
INSERT INTO societes (type_activite) VALUES ('entreprise'), ('entreprise'), ('cabinet');          -- 1 = A, 2 = B, 3 = cabinet C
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
-- Cabinet D (non vérifié), clients E et F de C ; comptes du cabinet ; dossiers, équipes ; déclaration de A
INSERT INTO societes (type_activite) VALUES ('cabinet'), ('entreprise'), ('entreprise');           -- 4 = cabinet D, 5 = E, 6 = F
UPDATE societes SET validee_le = now() WHERE id <> 4;
INSERT INTO users (societe_id, nom, proprietaire) VALUES (3, 'Assistant C', false), (3, 'Consultation C', false), (3, 'Propriétaire C', true),
  (3, 'Hors équipe C', false), (4, 'Collaborateur D', false);                              -- 6 à 10
INSERT INTO liens_cabinet (societe_id, cabinet_id, etat, tous_les_etablissements) VALUES
  (1, 4, 'actif', true),       -- 5 : D, non vérifié, suit A
  (5, 3, 'actif', true),       -- 6 : C suit E (essais de concurrence)
  (6, 3, 'actif', true);       -- 7 : C suit F, sans la case « Charges »
INSERT INTO autorisations_cabinet VALUES (1, 5, 'charges'), (5, 6, 'charges');
INSERT INTO dossiers_cabinet (societe_id, lien_id, client_id) VALUES (3, 1, 1), (3, 3, 2), (3, 4, 1), (4, 5, 1), (3, 6, 5), (3, 7, 6);  -- 1 à 6
INSERT INTO equipes_dossier VALUES (3, 1, 4, 'collaborateur_comptable'), (3, 1, 6, 'assistant'), (3, 1, 7, 'consultation'),
  (3, 2, 4, 'collaborateur_comptable'), (3, 3, 4, 'collaborateur_comptable'), (4, 4, 10, 'collaborateur_comptable'),
  (3, 5, 4, 'collaborateur_comptable'), (3, 6, 4, 'collaborateur_comptable');
INSERT INTO comptes_expert_comptable VALUES (1, 2, 5);
DO $$ BEGIN PERFORM set_config('essai.l' || l.id, l.uuid::text, false) FROM liens_cabinet l; END $$;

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
-- photo d'une facture papier : copie nettoyée et PDF de la photo, faits par PILIQI, avec leurs empreintes
INSERT INTO pieces_de_charge (societe_id, charge_id, ordre, envoi, facture_papier, nom, type_mime, taille, compte_dans_la_place, empreinte, chemin_original,
  chemin_affichage, empreinte_affichage, chemin_pdf_papier, empreinte_pdf_papier, horodatage_pdf_papier,
  analysee_le, recu_le, ajoutee_par_id, ajoutee_par_nom, created_at, updated_at)
  VALUES (1, current_setting('essai.c3')::bigint, 1, uuidv7(), true, 'ticket.jpg', 'image/jpeg', 4096, true, repeat('b', 64), 'societe-1/bbb.jpg',
  'societe-1/bbb-net.jpg', repeat('5', 64), 'societe-1/bbb.pdf', repeat('6', 64), now(),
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

-- E5 charge née validée par le cabinet lié (lien 1 : établissement 1 et « Toute la société ») : contexte de
--    l'espace du cabinet, verrou du lien par le compte 4 (collaborateur comptable de l'équipe du dossier),
--    puis contexte du client posé dans la transaction par set_config(…, true), remis à la fin de la transaction
SELECT set_config('piliqi.societe_id', '3', false), set_config('piliqi.etablissement_id', '', false),
       set_config('piliqi.etablissements_lisibles', '', false), set_config('piliqi.etablissements_ecriture', '', false) \gset
BEGIN;
SELECT etablissements AS lien_etabs FROM public.verrouiller_lien_du_cabinet(current_setting('essai.l1')::uuid, 4, 'charges',
  (SELECT uuid FROM etablissements WHERE id = 1), 'valider') \gset
SELECT set_config('piliqi.societe_id', '1', true), set_config('piliqi.etablissement_id', '', true),
       set_config('piliqi.etablissements_lisibles', :'lien_etabs', true), set_config('piliqi.etablissements_ecriture', :'lien_etabs', true) \gset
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
DO $$ BEGIN
  IF current_setting('piliqi.societe_id') <> '3' OR current_setting('piliqi.etablissements_ecriture') <> '' THEN
    RAISE EXCEPTION 'ÉCHEC E5b : le contexte du client reste après la transaction du geste';
  END IF;
  RAISE NOTICE 'OK E5 : charge née validée par le cabinet lié, après le verrou du lien, le contexte du client remis à la fin';
END $$;

-- V : le verrou du lien refuse chaque cas, et chaque rôle n'a que ses gestes (contexte de l'espace du cabinet C)
DO $$ DECLARE r record; refus text; BEGIN
  FOR r IN SELECT * FROM (VALUES
      ('V1', 1, 4, NULL::bigint, 'valider', true),    -- collaborateur comptable : valide
      ('V2', 1, 6, NULL, 'valider', false),           -- assistant : ne valide pas
      ('V3', 1, 6, NULL, 'saisir', true),             -- assistant : saisit
      ('V4', 1, 7, NULL, 'saisir', false),            -- consultation : ne saisit pas
      ('V5', 1, 7, NULL, 'lire', true),               -- consultation : lit
      ('V6', 1, 8, NULL, 'lire', true),               -- propriétaire du cabinet : lit
      ('V7', 1, 8, NULL, 'saisir', false),            -- propriétaire du cabinet : ne saisit pas
      ('V8', 1, 9, NULL, 'lire', false),              -- compte hors de l'équipe du dossier
      ('V9', 3, 4, NULL, 'lire', false),              -- lien fini
      ('V10', 1, 4, 2, 'saisir', false),              -- établissement que le lien n'ouvre pas
      ('V11', 1, 4, 1, 'saisir', true),               -- établissement que le lien ouvre
      ('V12', 7, 4, NULL, 'lire', false),             -- case « Charges » non accordée
      ('V13', 1, 3, NULL, 'lire', false),             -- compte d'une autre société
      ('V14', 2, 4, NULL, 'lire', false),             -- déclaration d'une autre société : introuvable depuis le cabinet
      ('V15', 1, 4, NULL, 'supprimer', false)         -- geste inconnu
    ) AS t(code, lien, compte, etab, geste, permis)
  LOOP
    refus := NULL;
    BEGIN
      PERFORM 1 FROM public.verrouiller_lien_du_cabinet(current_setting('essai.l' || r.lien)::uuid, r.compte, 'charges',
        (SELECT e.uuid FROM etablissements e WHERE e.id = r.etab), r.geste);
    EXCEPTION WHEN OTHERS THEN refus := SQLERRM; END;
    IF r.permis AND refus IS NOT NULL THEN RAISE EXCEPTION 'ÉCHEC % : geste permis refusé : %', r.code, refus; END IF;
    IF NOT r.permis AND refus IS NULL THEN RAISE EXCEPTION 'ÉCHEC % : geste refusé accepté', r.code; END IF;
    RAISE NOTICE 'OK % : %', r.code, coalesce(refus, 'permis');
  END LOOP;
END $$;
-- cabinet non vérifié (D) ; déclaration de l'expert-comptable de A, depuis l'espace de A ; autre société
SELECT set_config('piliqi.societe_id', '4', false) \gset
DO $$ DECLARE refus text; BEGIN
  BEGIN PERFORM 1 FROM public.verrouiller_lien_du_cabinet(current_setting('essai.l5')::uuid, 10, 'charges', NULL, 'lire');
  EXCEPTION WHEN OTHERS THEN refus := SQLERRM; END;
  IF refus IS NULL THEN RAISE EXCEPTION 'ÉCHEC V16 : cabinet non vérifié accepté'; END IF;
  RAISE NOTICE 'OK V16 : %', refus;
END $$;
SELECT set_config('piliqi.societe_id', '1', false) \gset
DO $$ DECLARE refus text; n text; BEGIN
  SELECT etablissements INTO n FROM public.verrouiller_lien_du_cabinet(current_setting('essai.l2')::uuid, 5, 'charges', NULL, 'valider');
  IF n IS DISTINCT FROM '1,2' THEN RAISE EXCEPTION 'ÉCHEC V17 : établissements de la déclaration % (1,2 attendus)', n; END IF;
  RAISE NOTICE 'OK V17 : l''expert-comptable déclaré valide, établissements de sa déclaration %', n;
  BEGIN PERFORM 1 FROM public.verrouiller_lien_du_cabinet(current_setting('essai.l2')::uuid, 2, 'charges', NULL, 'lire');
  EXCEPTION WHEN OTHERS THEN refus := SQLERRM; END;
  IF refus IS NULL THEN RAISE EXCEPTION 'ÉCHEC V18 : un compte de la société hors de la déclaration accepté'; END IF;
  RAISE NOTICE 'OK V18 : %', refus;
  refus := NULL;
  BEGIN PERFORM 1 FROM public.verrouiller_lien_du_cabinet(current_setting('essai.l1')::uuid, 4, 'charges', NULL, 'lire');
  EXCEPTION WHEN OTHERS THEN refus := SQLERRM; END;
  IF refus IS NULL THEN RAISE EXCEPTION 'ÉCHEC V19 : le lien du cabinet verrouillé depuis la société cliente'; END IF;
  RAISE NOTICE 'OK V19 : %', refus;
END $$;
-- un lien de A n'est pas visible dans la portée de B
SELECT set_config('piliqi.societe_id', '2', false) \gset
DO $$ DECLARE refus text; BEGIN
  BEGIN PERFORM 1 FROM public.verrouiller_lien_du_cabinet(current_setting('essai.l2')::uuid, 5, 'charges', NULL, 'lire');
  EXCEPTION WHEN OTHERS THEN refus := SQLERRM; END;
  IF refus IS NULL THEN RAISE EXCEPTION 'ÉCHEC V20 : déclaration de A verrouillée depuis B'; END IF;
  RAISE NOTICE 'OK V20 : %', refus;
END $$;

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

-- E9 l'expert-comptable déclaré (compte 5 de la société A) : contexte de l'espace de la société, établissements
--    de sa déclaration lisibles, aucun où écrire ; sans le verrou, l'établissement 2 lui est refusé ; après le
--    verrou de sa déclaration, le contexte d'écriture se pose dans la transaction et se remet à sa fin
SELECT set_config('piliqi.societe_id', '1', false), set_config('piliqi.etablissement_id', '', false),
       set_config('piliqi.etablissements_lisibles', '1,2', false), set_config('piliqi.etablissements_ecriture', '', false) \gset
DO $$ DECLARE refus text; BEGIN
  BEGIN
    INSERT INTO charges (societe_id, etablissement_id, etat, origine, type, fournisseur, date_piece, mois_tva,
      deposee_par_id, deposee_lien_id, deposee_par_nom, created_at, updated_at)
      VALUES (1, 2, 'piece_sans_chiffres', 'comptable', 'honoraires', 'Huissier', '2027-04-03', '2027-04-01', 5, 2, 'Expert déclaré de A', now(), now());
  EXCEPTION WHEN OTHERS THEN refus := SQLERRM; END;
  IF refus IS NULL THEN RAISE EXCEPTION 'ÉCHEC R29 : l''expert-comptable déclaré écrit sans le contexte posé après le verrou'; END IF;
  RAISE NOTICE 'OK R29 : %', refus;
END $$;
BEGIN;
SELECT etablissements AS lien_etabs FROM public.verrouiller_lien_du_cabinet(current_setting('essai.l2')::uuid, 5, 'charges', NULL, 'saisir') \gset
SELECT set_config('piliqi.etablissements_ecriture', :'lien_etabs', true) \gset
INSERT INTO charges (societe_id, etablissement_id, etat, origine, type, fournisseur, date_piece, mois_tva,
  deposee_par_id, deposee_lien_id, deposee_par_nom, created_at, updated_at)
  VALUES (1, NULL, 'piece_sans_chiffres', 'comptable', 'honoraires', 'Commissaire aux comptes', '2027-04-02', '2027-04-01', 5, 2, 'Expert déclaré de A', now(), now());
INSERT INTO charges (societe_id, etablissement_id, etat, origine, type, fournisseur, date_piece, mois_tva,
  deposee_par_id, deposee_lien_id, deposee_par_nom, created_at, updated_at)
  VALUES (1, 2, 'piece_sans_chiffres', 'comptable', 'honoraires', 'Huissier', '2027-04-03', '2027-04-01', 5, 2, 'Expert déclaré de A', now(), now());
COMMIT;
DO $$ BEGIN
  IF current_setting('piliqi.etablissements_ecriture') <> '' THEN
    RAISE EXCEPTION 'ÉCHEC E9b : le contexte d''écriture reste après la transaction du geste';
  END IF;
  RAISE NOTICE 'OK E9 : l''expert-comptable déclaré dépose par sa déclaration en cours, après son verrou ; contexte remis à la fin';
END $$;
-- la suite des essais reprend l'espace de la société A (propriétaire)
SELECT set_config('piliqi.societe_id', '1', false), set_config('piliqi.etablissement_id', '', false),
       set_config('piliqi.etablissements_lisibles', '1,2', false), set_config('piliqi.etablissements_ecriture', '1,2', false) \gset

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

-- R30 envoi accepté jamais joint (conservation-et-effacements.md, l. 41 : la ligne reste jusqu'à 30 jours) ;
-- R31 même envoi et même ordre refusés dans la même société (fichiers_en_controle_societe_envoi_ordre_unique)
DO $$ DECLARE refus text; f bigint; e uuid := uuidv7(); BEGIN
  INSERT INTO fichiers_en_controle_societe (societe_id, envoi, ordre, role, charge_id, nom, taille, compte_dans_la_place, chemin_zone, ajoute_par_id, ajoute_par_nom, envoye_le)
    VALUES (1, e, 1, 'piece_de_charge', (SELECT id FROM charges WHERE uuid = current_setting('essai.note_uuid')::uuid), 'jamais-joint.pdf', 300, false, 'zone/jjj.pdf', 1, 'Propriétaire A', now()) RETURNING id INTO f;
  UPDATE fichiers_en_controle_societe SET etat = 'accepte', empreinte = repeat('9', 64), termine_le = now() WHERE id = f;
  IF (SELECT etat FROM fichiers_en_controle_societe WHERE id = f) <> 'accepte'
     OR (SELECT piece_de_charge_id FROM fichiers_en_controle_societe WHERE id = f) IS NOT NULL THEN
    RAISE EXCEPTION 'ÉCHEC R30 : envoi accepté sans pièce jointe refusé';
  END IF;
  RAISE NOTICE 'OK R30 : envoi accepté sans être joint, permis';
  BEGIN
    INSERT INTO fichiers_en_controle_societe (societe_id, envoi, ordre, role, charge_id, nom, taille, compte_dans_la_place, chemin_zone, ajoute_par_id, ajoute_par_nom, envoye_le)
      VALUES (1, e, 1, 'piece_de_charge', (SELECT id FROM charges WHERE uuid = current_setting('essai.note_uuid')::uuid), 'double.pdf', 300, false, 'zone/kkk.pdf', 1, 'Propriétaire A', now());
  EXCEPTION WHEN OTHERS THEN refus := SQLERRM; END;
  IF refus IS NULL OR position('envoi_ordre_unique' in refus) = 0 THEN RAISE EXCEPTION 'ÉCHEC R31 : même envoi et même ordre acceptés deux fois (%)', refus; END IF;
  RAISE NOTICE 'OK R31 : %', refus;
END $$;

-- Société B : rien de A, et aucune clé vers A
SELECT set_config('piliqi.societe_id', '2', false), set_config('piliqi.etablissement_id', '', false),
       set_config('piliqi.etablissements_lisibles', '3', false), set_config('piliqi.etablissements_ecriture', '3', false) \gset
DO $$ DECLARE n bigint; refus text; BEGIN
  SELECT (SELECT count(*) FROM charges) + (SELECT count(*) FROM lignes_de_charge) + (SELECT count(*) FROM pieces_de_charge)
       + (SELECT count(*) FROM fichiers_en_controle_societe) + (SELECT count(*) FROM types_de_charge_de_la_societe)
       + (SELECT count(*) FROM vehicules_personnels) + (SELECT count(*) FROM kilometres_hors_piliqi) + (SELECT count(*) FROM trajets) INTO n;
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
  SELECT count(*) INTO n FROM public.charges_du_lien_du_mois(l1, 4, '2027-03-01', NULL, false, 'toutes', NULL);
  -- C1, C2, C4, C5, extourne, charge nouvelle et note ; jamais une charge de l'établissement 2
  IF n <> 7 THEN RAISE EXCEPTION 'ÉCHEC K2 : % charges du lien (7 attendues)', n; END IF;
  SELECT count(*) INTO n FROM public.charges_du_lien_du_mois(l1, 4, '2027-03-01', NULL, false, 'a_valider', NULL);
  IF n <> 1 THEN RAISE EXCEPTION 'ÉCHEC K3 : % charges à valider du lien (1 attendue : la note)', n; END IF;
  SELECT count(*) INTO n FROM public.charges_du_lien_du_mois(l1, 4, '2027-03-01', NULL, true, 'toutes', NULL);
  IF n <> 4 THEN RAISE EXCEPTION 'ÉCHEC K4 : % charges de « Toute la société » (4 attendues)', n; END IF;
  SELECT count(*) INTO n FROM public.charges_du_lien_du_mois(l3, 4, '2027-03-01', NULL, false, 'toutes', NULL);
  IF n <> 0 THEN RAISE EXCEPTION 'ÉCHEC K5 : lien fini lu'; END IF;
  SELECT count(*) INTO n FROM public.charges_du_lien_du_mois(l4, 4, '2027-03-01', NULL, false, 'toutes', NULL);
  IF n <> 0 THEN RAISE EXCEPTION 'ÉCHEC K6 : ancien lien lu'; END IF;
  SELECT count(*) INTO n FROM public.fichiers_d_une_charge_du_lien(l1, 4, current_setting('essai.c5_uuid')::uuid);
  IF n <> 0 THEN RAISE EXCEPTION 'ÉCHEC K7 : pièce d''une facture de PILIQI lue sans tous les établissements'; END IF;
  SELECT count(*) INTO n FROM public.fichiers_d_une_charge_du_lien(l1, 4, current_setting('essai.c1_uuid')::uuid);
  IF n <> 1 THEN RAISE EXCEPTION 'ÉCHEC K8 : % fichiers de C1 (1 attendu)', n; END IF;
  SELECT count(*) INTO n FROM public.lignes_d_une_charge_du_lien(l1, 4, current_setting('essai.c1_uuid')::uuid);
  IF n <> 1 THEN RAISE EXCEPTION 'ÉCHEC K9 : % lignes de C1 (1 attendue)', n; END IF;
  SELECT coalesce(sum(nombre), 0) INTO n FROM public.charges_a_valider_des_liens_du_cabinet(4);
  -- tous les mois : la note de mars et la pièce d'avril de l'expert-comptable déclaré
  IF n <> 2 THEN RAISE EXCEPTION 'ÉCHEC K10 : % charges à valider comptées (2 attendues)', n; END IF;
  SELECT coalesce(sum(nombre), 0) INTO n FROM public.grille_des_charges_du_lien(l1, 4, 2027, NULL, false);
  -- l'année : les sept charges de mars, la pièce d'avril de l'expert-comptable déclaré, l'avoir de mai et son extourne
  IF n <> 10 THEN RAISE EXCEPTION 'ÉCHEC K11 : grille de % charges (10 attendues)', n; END IF;
  SELECT sum(total_ttc) INTO n FROM public.grille_des_charges_du_lien(l1, 4, 2027, NULL, true) WHERE etat = 'validee';
  -- C1 120 000 − extourne 120 000 + charge nouvelle 132 000 + C5 3 120 − avoir de mai 12 000 + son extourne 12 000
  IF n <> 135120 THEN RAISE EXCEPTION 'ÉCHEC K12 : TTC validé de « Toute la société » % (135 120 attendus)', n; END IF;
  -- K15 : l'avoir de mai et son extourne s'annulent (loyer, mai) : deux charges, 0 en HT, TVA, TTC et TVA déductible
  SELECT coalesce(sum(nombre), 0) INTO n
    FROM public.grille_des_charges_du_lien(l1, 4, 2027, NULL, true) WHERE etat = 'validee' AND mois = '2027-05-01' AND type = 'loyer';
  IF n <> 2 THEN RAISE EXCEPTION 'ÉCHEC K15 : % charges de loyer validées en mai (2 attendues)', n; END IF;
  SELECT abs(sum(total_ht)) + abs(sum(total_tva)) + abs(sum(total_ttc)) + abs(sum(total_tva_deductible)) INTO n
    FROM public.grille_des_charges_du_lien(l1, 4, 2027, NULL, true) WHERE etat = 'validee' AND mois = '2027-05-01' AND type = 'loyer';
  IF n <> 0 THEN RAISE EXCEPTION 'ÉCHEC K15b : l''avoir et son extourne laissent % (0 attendu)', n; END IF;
  -- K14 : pages par curseur, dans l'ordre de l'index (abonnements, carburant, honoraires, loyer × 3, sans type)
  SELECT count(*) INTO n FROM public.charges_du_lien_du_mois(l1, 4, '2027-03-01', NULL, false, 'toutes',
    (SELECT x.uuid FROM public.charges_du_lien_du_mois(l1, 4, '2027-03-01', NULL, false, 'toutes', NULL) x WHERE x.type = 'honoraires'));
  IF n <> 4 THEN RAISE EXCEPTION 'ÉCHEC K14 : % charges après les honoraires (4 attendues)', n; END IF;
  SELECT count(*) INTO n FROM public.charges_du_lien_du_mois(l1, 4, '2027-03-01', NULL, false, 'toutes', current_setting('essai.note_uuid')::uuid);
  IF n <> 0 THEN RAISE EXCEPTION 'ÉCHEC K14b : % charges après la dernière (0 attendue)', n; END IF;
  SELECT count(*) INTO n FROM public.charges_du_lien_du_mois(l1, 4, '2027-03-01', NULL, false, 'toutes',
    (SELECT x.uuid FROM public.charges_du_lien_du_mois(l1, 4, '2027-03-01', NULL, false, 'toutes', NULL) x WHERE x.type = 'loyer' ORDER BY x.date_piece DESC, x.total_ttc DESC LIMIT 1));
  IF n <> 1 THEN RAISE EXCEPTION 'ÉCHEC K14c : % charges après le dernier loyer (1 attendue : la note)', n; END IF;
  RAISE NOTICE 'OK K1 à K15 : le cabinet ne lit que par son lien actif, l''extourne comptée en moins, l''extourne d''un avoir en plus, pages par curseur';
  -- K16 à K18 : le rôle du compte dans l'équipe du dossier
  SELECT count(*) INTO n FROM public.charges_du_lien_du_mois(l1, 9, '2027-03-01', NULL, false, 'toutes', NULL);
  IF n <> 0 THEN RAISE EXCEPTION 'ÉCHEC K16 : un compte hors de l''équipe du dossier lit % charges', n; END IF;
  SELECT coalesce(sum(nombre), 0) INTO n FROM public.charges_a_valider_des_liens_du_cabinet(9);
  IF n <> 0 THEN RAISE EXCEPTION 'ÉCHEC K16b : un compte hors de l''équipe compte % charges à valider', n; END IF;
  SELECT count(*) INTO n FROM public.charges_du_lien_du_mois(l1, 8, '2027-03-01', NULL, false, 'toutes', NULL);
  IF n <> 7 THEN RAISE EXCEPTION 'ÉCHEC K17 : le propriétaire du cabinet lit % charges (7 attendues)', n; END IF;
  SELECT count(*) INTO n FROM public.charges_du_lien_du_mois(l1, 7, '2027-03-01', NULL, false, 'toutes', NULL);
  IF n <> 7 THEN RAISE EXCEPTION 'ÉCHEC K18 : la consultation lit % charges (7 attendues)', n; END IF;
  RAISE NOTICE 'OK K16 à K18 : hors de l''équipe, rien ; le propriétaire du cabinet et la consultation lisent';
END $$;

SELECT set_config('piliqi.societe_id', '2', false) \gset
DO $$ DECLARE n bigint; l1 uuid; BEGIN
  SELECT uuid INTO l1 FROM liens_cabinet WHERE id = 1;
  SELECT count(*) INTO n FROM public.charges_du_lien_du_mois(l1, 4, '2027-03-01', NULL, false, 'toutes', NULL);
  IF n <> 0 THEN RAISE EXCEPTION 'ÉCHEC K13 : une autre société lit par le lien du cabinet'; END IF;
  RAISE NOTICE 'OK K13 : le lien ne se lit que depuis son cabinet';
END $$;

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

-- K19 pièce d'un trajet lue par le lien (trajet, calcul, véhicule, carte grise, kilomètres hors de PILIQI) :
--     le lien 1 n'ouvre pas l'établissement 2, rien ; l'établissement 2 ouvert (transaction annulée), le trajet se lit ;
--     hors de l'équipe du dossier, rien ; jamais en lecture directe depuis l'espace du cabinet
SELECT set_config('essai.ct1_uuid', uuid::text, false) FROM charges WHERE id = current_setting('essai.ct1')::bigint \gset
SELECT set_config('piliqi.societe_id', '3', false), set_config('piliqi.etablissement_id', '', false),
       set_config('piliqi.etablissements_lisibles', '', false), set_config('piliqi.etablissements_ecriture', '', false) \gset
DO $$ DECLARE n bigint; BEGIN
  SELECT count(*) INTO n FROM public.trajet_d_une_charge_du_lien(current_setting('essai.l1')::uuid, 4, current_setting('essai.ct1_uuid')::uuid);
  IF n <> 0 THEN RAISE EXCEPTION 'ÉCHEC K19 : trajet d''un établissement que le lien n''ouvre pas lu'; END IF;
  RAISE NOTICE 'OK K19 : trajet d''un établissement que le lien n''ouvre pas, rien';
END $$;
RESET ROLE;
BEGIN;
INSERT INTO etablissements_cabinet VALUES (1, 1, 2);
SET LOCAL ROLE piliqi_app;
DO $$ DECLARE r record; n bigint; BEGIN
  SELECT * INTO r FROM public.trajet_d_une_charge_du_lien(current_setting('essai.l1')::uuid, 4, current_setting('essai.ct1_uuid')::uuid);
  IF NOT FOUND THEN RAISE EXCEPTION 'ÉCHEC K19b : trajet non lu par le lien qui ouvre son établissement'; END IF;
  IF r.kilometres <> 320 OR r.montant IS DISTINCT FROM 17004 OR r.kilometres_avant IS DISTINCT FROM 4800 OR r.extourne_le IS NULL
     OR r.carte_grise_chemin IS DISTINCT FROM 'societe-1/cg.jpg' OR r.kilometres_hors_piliqi IS DISTINCT FROM 4800
     OR r.immatriculation <> 'AB-123-CD' OR r.vehicule_remplace_le IS NULL THEN
    RAISE EXCEPTION 'ÉCHEC K19b : %', row_to_json(r);
  END IF;
  SELECT count(*) INTO n FROM public.trajet_d_une_charge_du_lien(current_setting('essai.l1')::uuid, 9, current_setting('essai.ct1_uuid')::uuid);
  IF n <> 0 THEN RAISE EXCEPTION 'ÉCHEC K19c : un compte hors de l''équipe du dossier lit le trajet'; END IF;
  SELECT (SELECT count(*) FROM trajets) + (SELECT count(*) FROM vehicules_personnels) + (SELECT count(*) FROM kilometres_hors_piliqi) INTO n;
  IF n <> 0 THEN RAISE EXCEPTION 'ÉCHEC K19d : le cabinet lit directement % lignes des indemnités kilométriques', n; END IF;
  RAISE NOTICE 'OK K19b à K19d : trajet, calcul, véhicule remplacé, carte grise et 4 800 km hors de PILIQI lus par le lien ; hors de l''équipe et en lecture directe, rien';
END $$;
ROLLBACK;
SET ROLE piliqi_app;
SELECT set_config('piliqi.societe_id', '1', false), set_config('piliqi.etablissement_id', '2', false),
       set_config('piliqi.etablissements_lisibles', '2', false), set_config('piliqi.etablissements_ecriture', '2', false) \gset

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

-- Sans contexte : aucune ligne
SELECT set_config('piliqi.societe_id', '', false), set_config('piliqi.etablissement_id', '', false),
       set_config('piliqi.etablissements_lisibles', '', false), set_config('piliqi.etablissements_ecriture', '', false) \gset
DO $$ DECLARE n bigint; BEGIN
  SELECT (SELECT count(*) FROM charges) + (SELECT count(*) FROM lignes_de_charge) + (SELECT count(*) FROM pieces_de_charge)
       + (SELECT count(*) FROM fichiers_en_controle_societe) + (SELECT count(*) FROM types_de_charge_de_la_societe)
       + (SELECT count(*) FROM vehicules_personnels) + (SELECT count(*) FROM kilometres_hors_piliqi) + (SELECT count(*) FROM trajets) INTO n;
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
-- Concurrence (deux sessions, la seconde par dblink) : le verrou du lien et la fin du lien, dans les
-- deux ordres ; le verrou de la ligne des kilomètres de l'année entre deux validations
-- ---------------------------------------------------------------------
SELECT dblink_connect('c2', format('host=%s port=%s dbname=essai_charges user=postgres', current_setting('unix_socket_directories'), current_setting('port')));
SELECT dblink_exec('c2', 'SET lock_timeout = ''300ms''');
-- P1 : un geste du cabinet tient le verrou du lien 6 ; la fin du lien attend la fin du geste
SET ROLE piliqi_app;
SELECT set_config('piliqi.societe_id', '3', false), set_config('piliqi.etablissement_id', '', false),
       set_config('piliqi.etablissements_lisibles', '', false), set_config('piliqi.etablissements_ecriture', '', false) \gset
BEGIN;
SELECT etablissements FROM public.verrouiller_lien_du_cabinet(current_setting('essai.l6')::uuid, 4, 'charges', NULL, 'saisir');
RESET ROLE;
DO $$ DECLARE refus text; BEGIN
  BEGIN
    PERFORM dblink_exec('c2', 'UPDATE liens_cabinet SET etat = ''termine'' WHERE id = 6');
  EXCEPTION WHEN OTHERS THEN refus := SQLERRM; END;
  IF refus IS NULL THEN RAISE EXCEPTION 'ÉCHEC P1 : la fin du lien passe pendant un geste qui tient son verrou'; END IF;
  RAISE NOTICE 'OK P1 : la fin du lien attend le geste qui tient le verrou : %', refus;
END $$;
COMMIT;
-- P2 : la fin du lien 6 est en cours ; le geste attend le verrou, puis voit la fin validée et refuse
BEGIN;
UPDATE liens_cabinet SET etat = 'termine' WHERE id = 6;
SELECT dblink_exec('c2', 'SET lock_timeout = 0');
SELECT dblink_exec('c2', 'SET ROLE piliqi_app');
SELECT * FROM dblink('c2', 'SELECT set_config(''piliqi.societe_id'', ''3'', false)') AS t(x text);
SELECT dblink_send_query('c2', format('SELECT etablissements FROM public.verrouiller_lien_du_cabinet(%L::uuid, 4, %L, NULL, %L)',
  current_setting('essai.l6'), 'charges', 'saisir'));
SELECT pg_sleep(0.5);
DO $$ BEGIN
  IF dblink_is_busy('c2') <> 1 THEN RAISE EXCEPTION 'ÉCHEC P2 : le geste n''attend pas la fin du lien en cours'; END IF;
END $$;
COMMIT;
DO $$ DECLARE refus text; r text; BEGIN
  BEGIN
    SELECT x INTO r FROM dblink_get_result('c2') AS t(x text);
  EXCEPTION WHEN OTHERS THEN refus := SQLERRM; END;
  IF refus IS NULL OR refus NOT LIKE '%lien fini%' THEN
    RAISE EXCEPTION 'ÉCHEC P2 : après son attente, le geste n''a pas vu la fin du lien (%, %)', refus, r;
  END IF;
  RAISE NOTICE 'OK P2 : le geste attend la fin du lien en cours, la voit et refuse : %', refus;
END $$;
SELECT count(*) AS reste FROM dblink_get_result('c2') AS t(x text);
-- P3 : deux validations du même compte et de la même immatriculation : la seconde attend la ligne des kilomètres de l'année
SELECT dblink_exec('c2', 'RESET ROLE');
SELECT dblink_exec('c2', 'SET lock_timeout = ''300ms''');
SELECT dblink_exec('c2', 'SET ROLE piliqi_app');
SELECT * FROM dblink('c2', 'SELECT set_config(''piliqi.societe_id'', ''1'', false)') AS t(x text);
SET ROLE piliqi_app;
SELECT set_config('piliqi.societe_id', '1', false), set_config('piliqi.etablissement_id', '2', false),
       set_config('piliqi.etablissements_lisibles', '2', false), set_config('piliqi.etablissements_ecriture', '2', false) \gset
BEGIN;
SELECT kilometres FROM kilometres_hors_piliqi WHERE societe_id = 1 AND user_id = 2 AND immatriculation_cle = 'AB123CD' AND annee = 2027 FOR NO KEY UPDATE;
RESET ROLE;
DO $$ DECLARE refus text; BEGIN
  BEGIN
    PERFORM * FROM dblink('c2', 'SELECT 1 FROM kilometres_hors_piliqi WHERE societe_id = 1 AND user_id = 2 AND immatriculation_cle = ''AB123CD'' AND annee = 2027 FOR NO KEY UPDATE') AS t(x integer);
  EXCEPTION WHEN OTHERS THEN refus := SQLERRM; END;
  IF refus IS NULL THEN RAISE EXCEPTION 'ÉCHEC P3 : deux validations du même cumul en même temps'; END IF;
  RAISE NOTICE 'OK P3 : la seconde validation attend la ligne des kilomètres de l''année : %', refus;
END $$;
COMMIT;
SELECT dblink_disconnect('c2');

-- ---------------------------------------------------------------------
-- Société d'un cabinet d'expertise comptable (C, société 3) : notes de frais et indemnités kilométriques
-- seules, avec leurs corrections ; le reste refusé par la base (KC1 à KC8). Documents d'une fiche de
-- fournisseur jamais envoyés par un comptable (FC1 à FC3). Chaque refus exige le nom de sa garde.
-- ---------------------------------------------------------------------
INSERT INTO etablissements (societe_id) VALUES (3) RETURNING id AS e_cab \gset
-- fiche glissée par le superutilisateur de l'essai (societe/fournisseurs la refuse à un cabinet) : la garde des charges la refuse aussi
INSERT INTO fournisseurs (societe_id, nom) VALUES (3, 'Fournisseur glissé chez C') RETURNING id AS f_cab \gset
SELECT set_config('essai.e_cab', :'e_cab', false), set_config('essai.f_cab', :'f_cab', false) \gset
SET ROLE piliqi_app;
-- Panneau de l'établissement du cabinet
SELECT set_config('piliqi.societe_id', '3', false), set_config('piliqi.etablissement_id', :'e_cab', false),
       set_config('piliqi.etablissements_lisibles', :'e_cab', false), set_config('piliqi.etablissements_ecriture', :'e_cab', false) \gset

-- KC1 note de frais du propriétaire du cabinet, validée, corrigée (extourne et charge nouvelle), puis la charge nouvelle corrigée à son tour
BEGIN;
INSERT INTO charges (societe_id, etablissement_id, etat, origine, note_de_frais, type, fournisseur, date_piece, mois_tva,
  total_ht, total_tva, total_ttc, total_tva_deductible, deposee_par_id, deposee_par_nom, created_at, updated_at)
  VALUES (3, :e_cab, 'a_valider', 'client', true, 'fournitures', 'Papeterie du centre', '2027-06-03', '2027-06-01',
  1000, 200, 1200, 200, 8, 'Propriétaire C', now(), now()) RETURNING id AS nf_cab \gset
INSERT INTO lignes_de_charge (societe_id, charge_id, rang, nature, taux, ht, tva, ttc, pourcentage_nature, tva_deductible, created_at, updated_at)
  VALUES (3, :nf_cab, 1, 'toute_la_tva', 2000, 1000, 200, 1200, 100, 200, now(), now());
INSERT INTO pieces_de_charge (societe_id, charge_id, ordre, envoi, nom, type_mime, taille, compte_dans_la_place, empreinte, chemin_original,
  analysee_le, recu_le, ajoutee_par_id, ajoutee_par_nom, created_at, updated_at)
  VALUES (3, :nf_cab, 1, uuidv7(), 'ticket.pdf', 'application/pdf', 1000, true, repeat('d', 64), 'societe-3/ddd.pdf', now(), now(), 8, 'Propriétaire C', now(), now());
UPDATE charges SET etat = 'validee', validee_par = 'proprietaire', validee_par_id = 8, validee_par_nom = 'Propriétaire C', validee_le = now(),
  mois_tva_fixe = true, updated_at = now() WHERE id = :nf_cab;
INSERT INTO charges (societe_id, etablissement_id, nature, charge_d_origine_id, motif_correction, etat, origine, type, fournisseur, date_piece, mois_tva,
  mois_tva_fixe, total_ht, total_tva, total_ttc, total_tva_deductible, deposee_par_id, deposee_par_nom, created_at, updated_at)
  VALUES (3, :e_cab, 'extourne', :nf_cab, 'Montant mal lu', 'a_valider', 'client', 'fournitures', 'Papeterie du centre', '2027-06-03', '2027-06-01',
  true, 1000, 200, 1200, 200, 8, 'Propriétaire C', now(), now()) RETURNING id AS x1_cab \gset
INSERT INTO lignes_de_charge (societe_id, charge_id, rang, nature, taux, ht, tva, ttc, pourcentage_nature, tva_deductible, created_at, updated_at)
  VALUES (3, :x1_cab, 1, 'toute_la_tva', 2000, 1000, 200, 1200, 100, 200, now(), now());
UPDATE charges SET etat = 'validee', validee_par = 'proprietaire', validee_par_id = 8, validee_par_nom = 'Propriétaire C', validee_le = now(), updated_at = now() WHERE id = :x1_cab;
INSERT INTO charges (societe_id, etablissement_id, nature, charge_d_origine_id, motif_correction, etat, origine, type, fournisseur, date_piece, mois_tva,
  mois_tva_fixe, total_ht, total_tva, total_ttc, total_tva_deductible, deposee_par_id, deposee_par_nom, created_at, updated_at)
  VALUES (3, :e_cab, 'charge', :nf_cab, 'Montant mal lu', 'a_valider', 'client', 'fournitures', 'Papeterie du centre', '2027-06-03', '2027-06-01',
  true, 1100, 220, 1320, 220, 8, 'Propriétaire C', now(), now()) RETURNING id AS r1_cab \gset
INSERT INTO lignes_de_charge (societe_id, charge_id, rang, nature, taux, ht, tva, ttc, pourcentage_nature, tva_deductible, created_at, updated_at)
  VALUES (3, :r1_cab, 1, 'toute_la_tva', 2000, 1100, 220, 1320, 100, 220, now(), now());
INSERT INTO pieces_de_charge (societe_id, charge_id, ordre, envoi, nom, type_mime, taille, compte_dans_la_place, empreinte, chemin_original,
  analysee_le, recu_le, ajoutee_par_id, ajoutee_par_nom, created_at, updated_at)
  VALUES (3, :r1_cab, 1, uuidv7(), 'ticket-lisible.pdf', 'application/pdf', 1100, false, repeat('e', 64), 'societe-3/eee.pdf', now(), now(), 8, 'Propriétaire C', now(), now());
UPDATE charges SET etat = 'validee', validee_par = 'proprietaire', validee_par_id = 8, validee_par_nom = 'Propriétaire C', validee_le = now(), updated_at = now() WHERE id = :r1_cab;
INSERT INTO charges (societe_id, etablissement_id, nature, charge_d_origine_id, motif_correction, etat, origine, type, fournisseur, date_piece, mois_tva,
  mois_tva_fixe, total_ht, total_tva, total_ttc, total_tva_deductible, deposee_par_id, deposee_par_nom, created_at, updated_at)
  VALUES (3, :e_cab, 'extourne', :r1_cab, 'Taux mal lu', 'a_valider', 'client', 'fournitures', 'Papeterie du centre', '2027-06-03', '2027-06-01',
  true, 1100, 220, 1320, 220, 8, 'Propriétaire C', now(), now()) RETURNING id AS x2_cab \gset
INSERT INTO lignes_de_charge (societe_id, charge_id, rang, nature, taux, ht, tva, ttc, pourcentage_nature, tva_deductible, created_at, updated_at)
  VALUES (3, :x2_cab, 1, 'toute_la_tva', 2000, 1100, 220, 1320, 100, 220, now(), now());
UPDATE charges SET etat = 'validee', validee_par = 'proprietaire', validee_par_id = 8, validee_par_nom = 'Propriétaire C', validee_le = now(), updated_at = now() WHERE id = :x2_cab;
INSERT INTO charges (societe_id, etablissement_id, nature, charge_d_origine_id, motif_correction, etat, origine, type, fournisseur, date_piece, mois_tva,
  mois_tva_fixe, total_ht, total_tva, total_ttc, total_tva_deductible, deposee_par_id, deposee_par_nom, created_at, updated_at)
  VALUES (3, :e_cab, 'charge', :r1_cab, 'Taux mal lu', 'a_valider', 'client', 'fournitures', 'Papeterie du centre', '2027-06-03', '2027-06-01',
  true, 1100, 110, 1210, 110, 8, 'Propriétaire C', now(), now()) RETURNING id AS r2_cab \gset
INSERT INTO lignes_de_charge (societe_id, charge_id, rang, nature, taux, ht, tva, ttc, pourcentage_nature, tva_deductible, created_at, updated_at)
  VALUES (3, :r2_cab, 1, 'toute_la_tva', 1000, 1100, 110, 1210, 100, 110, now(), now());
COMMIT;
SELECT set_config('essai.r2_cab', :'r2_cab', false) \gset
DO $$ DECLARE n bigint; BEGIN
  SELECT count(*) INTO n FROM charges WHERE societe_id = 3;
  IF n <> 5 THEN RAISE EXCEPTION 'ÉCHEC KC1 : % charges dans la société du cabinet (5 attendues)', n; END IF;
  RAISE NOTICE 'OK KC1 : note de frais du cabinet validée, corrigée, et sa charge nouvelle corrigée à son tour (5 lignes)';
END $$;

-- KC2 charge d'un trajet d'un membre du cabinet : permise (la transaction s'annule avant le contrôle différé, faute de trajet)
DO $$ DECLARE refus text; BEGIN
  BEGIN
    INSERT INTO charges (societe_id, etablissement_id, etat, origine, note_de_frais, type, date_piece, mois_tva,
      total_ht, total_tva, total_ttc, total_tva_deductible, deposee_par_id, deposee_par_nom, created_at, updated_at)
      VALUES (3, current_setting('essai.e_cab')::bigint, 'a_valider', 'trajet', true, 'indemnites_kilometriques', '2027-06-04', '2027-06-01',
      0, 0, 0, 0, 4, 'Collaborateur C', now(), now());
    RAISE EXCEPTION 'retour KC2';
  EXCEPTION WHEN OTHERS THEN refus := SQLERRM; END;
  IF refus <> 'retour KC2' THEN RAISE EXCEPTION 'ÉCHEC KC2 : charge d''un trajet refusée dans la société d''un cabinet (%)', refus; END IF;
  RAISE NOTICE 'OK KC2 : charge d''un trajet permise dans la société d''un cabinet';
END $$;

-- KC3 à KC6 refusés par charges_d_une_societe_a_etablissements, rien écrit
DO $$ DECLARE refus text; BEGIN
  BEGIN
    INSERT INTO charges (societe_id, etablissement_id, etat, origine, type, fournisseur, date_piece, mois_tva, deposee_par_id, deposee_par_nom, created_at, updated_at)
      VALUES (3, current_setting('essai.e_cab')::bigint, 'piece_sans_chiffres', 'client', 'loyer', 'Bailleur', '2027-06-05', '2027-06-01', 8, 'Propriétaire C', now(), now());
  EXCEPTION WHEN OTHERS THEN refus := SQLERRM; END;
  IF refus IS NULL OR position('charges_d_une_societe_a_etablissements' in refus) = 0 THEN RAISE EXCEPTION 'ÉCHEC KC3 : charge ordinaire acceptée chez un cabinet (%)', refus; END IF;
  RAISE NOTICE 'OK KC3 : charge ordinaire refusée : %', refus;
  refus := NULL;
  BEGIN
    INSERT INTO charges (societe_id, etablissement_id, etat, origine, note_de_frais, date_piece, mois_tva, ttc_annonce, deposee_par_id, deposee_par_nom, created_at, updated_at)
      VALUES (3, current_setting('essai.e_cab')::bigint, 'piece_sans_chiffres', 'plateforme', true, '2027-06-05', '2027-06-01', 1500, 8, 'Propriétaire C', now(), now());
  EXCEPTION WHEN OTHERS THEN refus := SQLERRM; END;
  IF refus IS NULL OR position('charges_d_une_societe_a_etablissements' in refus) = 0 THEN RAISE EXCEPTION 'ÉCHEC KC4 : « Importer en charge » accepté chez un cabinet (%)', refus; END IF;
  RAISE NOTICE 'OK KC4 : import en charge refusé, même marqué note de frais : %', refus;
  refus := NULL;
  BEGIN
    INSERT INTO charges (societe_id, etablissement_id, etat, origine, note_de_frais, fournisseur, fournisseur_id, date_piece, mois_tva, ttc_annonce,
      deposee_par_id, deposee_par_nom, created_at, updated_at)
      VALUES (3, current_setting('essai.e_cab')::bigint, 'piece_sans_chiffres', 'client', true, 'Fournisseur glissé chez C', current_setting('essai.f_cab')::bigint,
      '2027-06-05', '2027-06-01', 1500, 8, 'Propriétaire C', now(), now());
  EXCEPTION WHEN OTHERS THEN refus := SQLERRM; END;
  IF refus IS NULL OR position('charges_d_une_societe_a_etablissements' in refus) = 0 THEN RAISE EXCEPTION 'ÉCHEC KC5 : fiche de fournisseur acceptée chez un cabinet (%)', refus; END IF;
  RAISE NOTICE 'OK KC5 : note de frais avec une fiche de fournisseur refusée : %', refus;
  refus := NULL;
  BEGIN
    UPDATE charges SET fournisseur_id = current_setting('essai.f_cab')::bigint, updated_at = now() WHERE id = current_setting('essai.r2_cab')::bigint;
  EXCEPTION WHEN OTHERS THEN refus := SQLERRM; END;
  IF refus IS NULL OR position('charges_d_une_societe_a_etablissements' in refus) = 0 THEN RAISE EXCEPTION 'ÉCHEC KC6 : fiche de fournisseur posée après coup chez un cabinet (%)', refus; END IF;
  RAISE NOTICE 'OK KC6 : fiche de fournisseur ajoutée à une charge admise refusée : %', refus;
END $$;

-- KC7 type de la société refusé (espace de la société du cabinet) ; KC8 rien écrit par les refus
SELECT set_config('piliqi.etablissement_id', '', false) \gset
DO $$ DECLARE refus text; n bigint; BEGIN
  BEGIN
    INSERT INTO types_de_charge_de_la_societe (societe_id, nom, type_piliqi, cree_par_id, cree_par_nom, created_at, updated_at)
      VALUES (3, 'Fournitures du cabinet', 'fournitures', 8, 'Propriétaire C', now(), now());
  EXCEPTION WHEN OTHERS THEN refus := SQLERRM; END;
  IF refus IS NULL OR position('types_de_charge_d_une_societe_a_etablissements' in refus) = 0 THEN RAISE EXCEPTION 'ÉCHEC KC7 : type de la société accepté chez un cabinet (%)', refus; END IF;
  RAISE NOTICE 'OK KC7 : type de la société refusé chez un cabinet : %', refus;
  SELECT (SELECT count(*) FROM charges WHERE societe_id = 3) + (SELECT count(*) FROM types_de_charge_de_la_societe WHERE societe_id = 3)
       + (SELECT count(*) FROM charges WHERE societe_id = 3 AND fournisseur_id IS NOT NULL) INTO n;
  IF n <> 5 THEN RAISE EXCEPTION 'ÉCHEC KC8 : les refus ont écrit (% lignes au lieu de 5)', n; END IF;
  RAISE NOTICE 'OK KC8 : rien écrit par les refus (5 charges admises, aucun type, aucune fiche)';
END $$;

-- FC1 à FC3 : document d'une fiche de fournisseur de A (espace de la société A)
SELECT set_config('piliqi.societe_id', '1', false), set_config('piliqi.etablissement_id', '', false),
       set_config('piliqi.etablissements_lisibles', '1,2', false), set_config('piliqi.etablissements_ecriture', '1,2', false) \gset
DO $$ DECLARE refus text; BEGIN
  BEGIN
    INSERT INTO fichiers_en_controle_societe (societe_id, envoi, ordre, role, fournisseur_id, libelle, nom, taille, compte_dans_la_place, chemin_zone,
      ajoute_par_id, ajoute_lien_id, ajoute_par_nom, envoye_le)
      VALUES (1, uuidv7(), 1, 'document_fournisseur', 1, 'RIB', 'rib.pdf', 300, true, 'zone/rib-ec.pdf', 5, 2, 'Expert déclaré de A', now());
  EXCEPTION WHEN OTHERS THEN refus := SQLERRM; END;
  IF refus IS NULL OR position('fichiers_en_controle_societe_fournisseur_sans_comptable' in refus) = 0 THEN
    RAISE EXCEPTION 'ÉCHEC FC1 : document de fournisseur envoyé par l''expert-comptable déclaré (%)', refus; END IF;
  RAISE NOTICE 'OK FC1 : %', refus;
  refus := NULL;
  BEGIN
    INSERT INTO fichiers_en_controle_societe (societe_id, envoi, ordre, role, fournisseur_id, libelle, nom, taille, compte_dans_la_place, chemin_zone,
      ajoute_par_cabinet_id, ajoute_cabinet_id, ajoute_lien_id, ajoute_par_nom, envoye_le)
      VALUES (1, uuidv7(), 1, 'document_fournisseur', 1, 'RIB', 'rib.pdf', 300, true, 'zone/rib-cab.pdf', 4, 3, 1, 'Collaborateur C', now());
  EXCEPTION WHEN OTHERS THEN refus := SQLERRM; END;
  IF refus IS NULL OR position('fichiers_en_controle_societe_fournisseur_sans_comptable' in refus) = 0 THEN
    RAISE EXCEPTION 'ÉCHEC FC2 : document de fournisseur envoyé par le cabinet lié (%)', refus; END IF;
  RAISE NOTICE 'OK FC2 : %', refus;
  refus := NULL;
  BEGIN
    INSERT INTO fichiers_en_controle_societe (societe_id, envoi, ordre, role, fournisseur_id, libelle, nom, taille, compte_dans_la_place, chemin_zone,
      ajoute_par_id, ajoute_par_nom, envoye_le)
      VALUES (1, uuidv7(), 1, 'document_fournisseur', 1, 'RIB', 'rib.pdf', 300, true, 'zone/rib-p.pdf', 1, 'Propriétaire A', now());
    RAISE EXCEPTION 'retour FC3';
  EXCEPTION WHEN OTHERS THEN refus := SQLERRM; END;
  IF refus <> 'retour FC3' THEN RAISE EXCEPTION 'ÉCHEC FC3 : document de fournisseur du propriétaire refusé (%)', refus; END IF;
  RAISE NOTICE 'OK FC3 : document de fournisseur envoyé par le propriétaire, permis';
END $$;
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
UNION ALL SELECT 'fichiers_en_controle_societe.lien', f.id FROM fichiers_en_controle_societe f JOIN liens_cabinet l ON l.id = f.ajoute_lien_id WHERE l.societe_id <> f.societe_id
UNION ALL SELECT 'fichiers_en_controle_societe.vehicule', f.id FROM fichiers_en_controle_societe f JOIN vehicules_personnels v ON v.id = f.vehicule_id WHERE v.societe_id <> f.societe_id OR v.user_id IS DISTINCT FROM f.ajoute_par_id
UNION ALL SELECT 'vehicules_personnels.compte', v.id FROM vehicules_personnels v JOIN users u ON u.id = v.user_id WHERE u.societe_id <> v.societe_id
UNION ALL SELECT 'kilometres_hors_piliqi.compte', k.id FROM kilometres_hors_piliqi k JOIN users u ON u.id = k.user_id WHERE u.societe_id <> k.societe_id
UNION ALL SELECT 'trajets.vehicule', t.id FROM trajets t JOIN vehicules_personnels v ON v.id = t.vehicule_id WHERE v.societe_id <> t.societe_id OR v.user_id <> t.user_id
UNION ALL SELECT 'trajets.charge', t.id FROM trajets t JOIN charges c ON c.id = t.charge_id LEFT JOIN trajets o ON o.charge_id = c.charge_d_origine_id
 WHERE c.societe_id <> t.societe_id OR (c.charge_d_origine_id IS NULL AND c.deposee_par_id IS DISTINCT FROM t.user_id)
    OR (c.charge_d_origine_id IS NOT NULL AND o.user_id IS DISTINCT FROM t.user_id)
UNION ALL SELECT 'trajets.compte', t.id FROM trajets t JOIN users u ON u.id = t.user_id WHERE u.societe_id <> t.societe_id
UNION ALL SELECT 'fichiers_en_controle_societe.attente_plus_d_une_heure', f.id FROM fichiers_en_controle_societe f
 WHERE f.etat = 'en_controle' AND f.envoye_le < now() - interval '1 hour'
UNION ALL SELECT 'charges.societe_d_un_cabinet', c.id FROM charges c JOIN societes s ON s.id = c.societe_id
 WHERE s.type_activite = 'cabinet' AND (c.fournisseur_id IS NOT NULL OR c.type_de_la_societe_id IS NOT NULL OR c.origine NOT IN ('client', 'trajet')
    OR (c.charge_d_origine_id IS NULL AND NOT (c.note_de_frais OR c.origine = 'trajet')))
UNION ALL SELECT 'types_de_charge_de_la_societe.societe_d_un_cabinet', t.id FROM types_de_charge_de_la_societe t JOIN societes s ON s.id = t.societe_id
 WHERE s.type_activite = 'cabinet'
UNION ALL SELECT 'fichiers_en_controle_societe.fournisseur_par_un_comptable', f.id FROM fichiers_en_controle_societe f
 WHERE f.role = 'document_fournisseur' AND (f.ajoute_par_cabinet_id IS NOT NULL OR f.ajoute_lien_id IS NOT NULL);
RESET ROLE;

-- ---------------------------------------------------------------------
-- 10. Catalogue : noms d'au plus 63 octets, sécurité forcée, droits
-- ---------------------------------------------------------------------
-- Lecture de la place par la vérification de chaque nuit, sur les index partiels
SET ROLE piliqi_controle;
SELECT 'place comptée' AS controle, (SELECT coalesce(sum(taille), 0) FROM pieces_de_charge WHERE societe_id = 1 AND compte_dans_la_place)
  + (SELECT coalesce(sum(taille), 0) FROM fichiers_en_controle_societe WHERE societe_id = 1 AND compte_dans_la_place AND etat <> 'refuse'
       AND piece_de_charge_id IS NULL AND piece_jointe_fournisseur_id IS NULL AND NOT jointe_au_vehicule) AS octets;
RESET ROLE;

SELECT 'nom trop long' AS controle, n.nom, octet_length(n.nom) FROM (
  SELECT conname::text AS nom FROM pg_constraint WHERE conrelid IN ('charges'::regclass, 'lignes_de_charge'::regclass, 'pieces_de_charge'::regclass, 'fichiers_en_controle_societe'::regclass, 'types_de_charge_de_la_societe'::regclass, 'vehicules_personnels'::regclass, 'kilometres_hors_piliqi'::regclass, 'trajets'::regclass, 'liens_cabinet'::regclass)
  UNION ALL SELECT indexrelid::regclass::text FROM pg_index WHERE indrelid IN ('charges'::regclass, 'lignes_de_charge'::regclass, 'pieces_de_charge'::regclass, 'fichiers_en_controle_societe'::regclass, 'types_de_charge_de_la_societe'::regclass, 'vehicules_personnels'::regclass, 'kilometres_hors_piliqi'::regclass, 'trajets'::regclass, 'liens_cabinet'::regclass)
  UNION ALL SELECT polname::text FROM pg_policy WHERE polrelid IN ('charges'::regclass, 'lignes_de_charge'::regclass, 'pieces_de_charge'::regclass, 'fichiers_en_controle_societe'::regclass, 'types_de_charge_de_la_societe'::regclass, 'vehicules_personnels'::regclass, 'kilometres_hors_piliqi'::regclass, 'trajets'::regclass, 'liens_cabinet'::regclass)
  UNION ALL SELECT tgname::text FROM pg_trigger WHERE NOT tgisinternal AND tgrelid IN ('charges'::regclass, 'lignes_de_charge'::regclass, 'pieces_de_charge'::regclass, 'fichiers_en_controle_societe'::regclass, 'types_de_charge_de_la_societe'::regclass, 'vehicules_personnels'::regclass, 'kilometres_hors_piliqi'::regclass, 'trajets'::regclass, 'liens_cabinet'::regclass)
  UNION ALL SELECT proname::text FROM pg_proc WHERE pronamespace = 'public'::regnamespace) n
 WHERE octet_length(n.nom) > 63;

SELECT relname, relrowsecurity, relforcerowsecurity, pg_get_userbyid(relowner) AS proprietaire,
       has_table_privilege('piliqi_app', oid, 'SELECT') AS lit, has_table_privilege('piliqi_app', oid, 'DELETE') AS efface,
       has_table_privilege('piliqi_app', oid, 'TRUNCATE') AS vide, has_table_privilege('piliqi_controle', oid, 'INSERT') AS controle_ecrit
  FROM pg_class WHERE relname IN ('charges', 'lignes_de_charge', 'pieces_de_charge', 'fichiers_en_controle_societe', 'types_de_charge_de_la_societe', 'vehicules_personnels', 'kilometres_hors_piliqi', 'trajets', 'liens_cabinet') ORDER BY relname;

SELECT p.proname, p.prosecdef AS definer, pg_get_userbyid(p.proowner) AS proprietaire, has_function_privilege('piliqi_app', p.oid, 'EXECUTE') AS app_execute
  FROM pg_proc p JOIN pg_language g ON g.oid = p.prolang
 WHERE p.pronamespace = 'public'::regnamespace AND g.lanname IN ('plpgsql', 'sql')
 ORDER BY p.proname;

SELECT tablename, policyname, cmd, roles FROM pg_policies WHERE tablename IN ('charges', 'lignes_de_charge', 'pieces_de_charge', 'fichiers_en_controle_societe', 'types_de_charge_de_la_societe', 'vehicules_personnels', 'kilometres_hors_piliqi', 'trajets', 'liens_cabinet') ORDER BY tablename, policyname;

-- Colonnes et index des tables de la partie (relecture des fiches et des gestes)
SELECT 'colonnes' AS catalogue, c.table_name, string_agg(c.column_name, ',' ORDER BY c.ordinal_position)
  FROM information_schema.columns c
 WHERE c.table_schema = 'public' AND c.table_name IN ('types_de_charge_de_la_societe', 'charges', 'pieces_de_charge', 'fichiers_en_controle_societe',
       'lignes_de_charge', 'vehicules_personnels', 'kilometres_hors_piliqi', 'trajets')
 GROUP BY c.table_name ORDER BY c.table_name;
SELECT 'index' AS catalogue, tablename, indexname FROM pg_indexes
 WHERE schemaname = 'public' AND tablename IN ('vehicules_personnels', 'kilometres_hors_piliqi', 'trajets', 'pieces_de_charge', 'fichiers_en_controle_societe')
 ORDER BY tablename, indexname;

-- =====================================================================
-- 11. Index lus (EXPLAIN), sous la sécurité des lignes, par le rôle de PILIQI
--     80 000 charges fictives de deux sociétés de plus (101 et 102), posées par le superutilisateur de
--     l'essai sans déclencheurs (session_replication_role = replica : seuls les plans se lisent ici, les
--     contraintes CHECK restent), dans une transaction annulée ; ANALYZE, puis chaque lecture des écrans.
--     Les tables des pièces, véhicules et trajets n'ont que les lignes des essais : leur plan se lit avec
--     enable_seqscan = off, qui montre seulement que l'index répond à la requête.
-- =====================================================================
BEGIN;
SET LOCAL session_replication_role = replica;
INSERT INTO societes (id, type_activite, validee_le) OVERRIDING SYSTEM VALUE VALUES (101, 'entreprise', now()), (102, 'entreprise', now());
INSERT INTO users (id, societe_id, nom, proprietaire) OVERRIDING SYSTEM VALUE VALUES
  (101, 101, 'Propriétaire 101', true), (102, 101, 'Vendeur 101', false), (103, 102, 'Propriétaire 102', true);
INSERT INTO etablissements (id, societe_id) OVERRIDING SYSTEM VALUE VALUES (101, 101), (102, 101), (103, 102);
INSERT INTO charges (societe_id, etablissement_id, etat, origine, note_de_frais, type, fournisseur, numero_piece, date_piece, mois_tva,
    total_ht, total_tva, total_ttc, total_tva_deductible, deposee_par_id, deposee_par_nom,
    validee_par, validee_par_id, validee_par_nom, validee_le, created_at, updated_at)
SELECT s.societe, CASE WHEN s.societe = 102 THEN 103 WHEN i % 5 = 0 THEN NULL WHEN i % 5 IN (1, 2) THEN 101 ELSE 102 END,
       e.etat, 'client', s.societe = 101 AND i % 10 = 7, (ARRAY['fournitures', 'electricite', 'gaz', 'eau', 'carburant', 'loyer', 'honoraires',
       'publicite', 'assurances', 'telephone_internet', 'frais_bancaires', 'autres'])[1 + i % 12],
       (ARRAY['Boulangerie', 'Garage', 'Imprimerie', 'Électricité', 'Plomberie', 'Librairie', 'Papeterie', 'Transports'])[1 + i % 8] || ' ' || (i % 300),
       CASE WHEN i % 10 = 3 THEN NULL ELSE 'F-' || i END, d.jour, date_trunc('month', d.jour)::date,
       m.ht, m.ht / 5, m.ht + m.ht / 5, m.ht / 5,
       CASE WHEN s.societe = 102 THEN 103 WHEN i % 10 = 7 THEN 102 ELSE 101 END, 'Déposant',
       CASE WHEN e.etat = 'validee' THEN 'proprietaire' END, CASE WHEN e.etat = 'validee' THEN CASE WHEN s.societe = 102 THEN 103 ELSE 101 END END,
       CASE WHEN e.etat = 'validee' THEN 'Propriétaire' END, CASE WHEN e.etat = 'validee' THEN now() END, now(), now()
  FROM generate_series(1, 40000) i
 CROSS JOIN (VALUES (101), (102)) s(societe)
 CROSS JOIN LATERAL (SELECT date '2026-01-01' + (i % 730) AS jour) d
 CROSS JOIN LATERAL (SELECT (i * 137) % 100000 AS ht) m
 CROSS JOIN LATERAL (SELECT CASE WHEN i % 20 = 0 THEN 'a_valider' WHEN i % 50 = 1 THEN 'piece_sans_chiffres' ELSE 'validee' END AS etat) e;
ANALYZE charges;
ANALYZE pieces_de_charge;
ANALYZE trajets;
ANALYZE vehicules_personnels;
SET LOCAL ROLE piliqi_app;
-- Espace de la société 101 : établissements 101 et 102 lisibles, « Toute la société » comprise
SELECT set_config('piliqi.societe_id', '101', true), set_config('piliqi.etablissement_id', '', true),
       set_config('piliqi.etablissements_lisibles', '101,102', true), set_config('piliqi.etablissements_ecriture', '', true) \gset
\echo 'X1 liste du mois, type par type, 50 par page (charges_du_mois_idx)'
EXPLAIN (COSTS OFF) SELECT uuid, type, fournisseur, date_piece, total_ttc, etat FROM charges
 WHERE societe_id = 101 AND mois_tva = '2027-03-01' ORDER BY type, date_piece, id LIMIT 50;
\echo 'X2 tableau type × mois de l''année (charges_etablissement_mois_idx, deux parcours réunis)'
EXPLAIN (COSTS OFF) SELECT type, mois_tva, etat, count(*), sum(total_ttc) FROM charges
 WHERE societe_id = 101 AND mois_tva >= '2027-01-01' AND mois_tva < '2028-01-01' GROUP BY type, mois_tva, etat;
\echo 'X3 liste du mois d''un établissement (charges_etablissement_mois_idx)'
EXPLAIN (COSTS OFF) SELECT uuid, type, fournisseur, date_piece, total_ttc FROM charges
 WHERE societe_id = 101 AND etablissement_id = 101 AND mois_tva = '2027-03-01' ORDER BY type, date_piece, id LIMIT 50;
\echo 'X4 vue « À valider » d''un établissement (charges_a_valider_idx)'
EXPLAIN (COSTS OFF) SELECT uuid, mois_tva, fournisseur FROM charges
 WHERE societe_id = 101 AND etablissement_id = 101 AND etat IN ('a_valider', 'piece_sans_chiffres') ORDER BY mois_tva, id LIMIT 50;
\echo 'X5 compteur « N charges à valider, dont M pièces sans chiffres » (charges_a_valider_idx)'
EXPLAIN (COSTS OFF) SELECT count(*), count(*) FILTER (WHERE etat = 'piece_sans_chiffres') FROM charges
 WHERE societe_id = 101 AND etat IN ('a_valider', 'piece_sans_chiffres');
\echo 'X6 « Mes notes de frais » du compte, les plus récentes d''abord (charges_deposant_idx)'
EXPLAIN (COSTS OFF) SELECT uuid, date_piece, total_ttc, etat FROM charges
 WHERE societe_id = 101 AND deposee_par_id = 102 ORDER BY date_piece DESC, id DESC LIMIT 50;
\echo 'X7 doublon avec numéro (charges_fournisseur_numero_idx)'
EXPLAIN (COSTS OFF) SELECT uuid FROM charges
 WHERE societe_id = 101 AND fournisseur_cle = public.sans_casse_ni_accents('GARAGE 12') AND numero_piece_cle = public.forme_compacte('f 1234') AND nature = 'charge';
\echo 'X8 doublon sans numéro : même fournisseur, même mois, même TTC (charges_fournisseur_mois_ttc_idx)'
EXPLAIN (COSTS OFF) SELECT uuid FROM charges
 WHERE societe_id = 101 AND fournisseur_cle = 'garage 12' AND numero_piece_cle IS NULL AND nature = 'charge' AND mois_tva = '2027-03-01' AND total_ttc = 1200;
\echo 'X9 noms déjà écrits, préfixe par LIKE (charges_fournisseur_cle_idx ?)'
EXPLAIN (COSTS OFF) SELECT DISTINCT fournisseur_cle FROM charges
 WHERE societe_id = 101 AND fournisseur_cle LIKE 'gar%' ORDER BY fournisseur_cle LIMIT 10;
\echo 'X10 noms déjà écrits, préfixe par intervalle >= et < (charges_fournisseur_cle_idx)'
EXPLAIN (COSTS OFF) SELECT DISTINCT fournisseur_cle FROM charges
 WHERE societe_id = 101 AND fournisseur_cle >= 'gar' AND fournisseur_cle < 'gas' ORDER BY fournisseur_cle LIMIT 10;
SELECT count(*) AS x10_noms_par_intervalle FROM (SELECT DISTINCT fournisseur_cle FROM charges
 WHERE societe_id = 101 AND fournisseur_cle >= 'gar' AND fournisseur_cle < 'gas') x;
SELECT count(*) AS x9_noms_par_like FROM (SELECT DISTINCT fournisseur_cle FROM charges WHERE societe_id = 101 AND fournisseur_cle LIKE 'gar%') x;
-- Panneau de l'établissement 2 de la société 1 (lignes des essais), petites tables
SELECT set_config('piliqi.societe_id', '1', true), set_config('piliqi.etablissement_id', '2', true),
       set_config('piliqi.etablissements_lisibles', '2', true), set_config('piliqi.etablissements_ecriture', '2', true) \gset
SET LOCAL enable_seqscan = off;
\echo 'X11 fichiers d''une charge dans l''ordre (pieces_de_charge_charge_ordre_idx)'
EXPLAIN (COSTS OFF) SELECT uuid, ordre, nom FROM pieces_de_charge WHERE societe_id = 1 AND charge_id = 1 ORDER BY ordre, id;
\echo 'X12 cumul de l''année du compte pour une immatriculation (trajets_cumul_idx)'
EXPLAIN (COSTS OFF) SELECT coalesce(sum(kilometres), 0) FROM trajets
 WHERE societe_id = 1 AND user_id = 2 AND immatriculation_cle = 'AB123CD' AND annee = 2027 AND valide_le IS NOT NULL AND extourne_le IS NULL;
\echo 'X13 trajets du compte, les plus récents d''abord (trajets_compte_idx)'
EXPLAIN (COSTS OFF) SELECT uuid, date_trajet, kilometres FROM trajets WHERE societe_id = 1 AND user_id = 2 ORDER BY date_trajet DESC, id DESC LIMIT 50;
\echo 'X14 « Mes véhicules », actifs d''abord (vehicules_personnels_compte_idx, lu à rebours)'
EXPLAIN (COSTS OFF) SELECT uuid, immatriculation, remplace_le FROM vehicules_personnels WHERE societe_id = 1 AND user_id = 2 ORDER BY remplace_le DESC, id DESC;
SELECT string_agg(immatriculation || ':' || coalesce(remplace_le::text, 'actif'), ' | ' ORDER BY remplace_le DESC, id DESC) AS x14_ordre
  FROM vehicules_personnels WHERE societe_id = 1 AND user_id = 2;
SELECT proname, proleakproof FROM pg_proc WHERE proname IN ('textlike', 'text_ge', 'text_lt', 'texteq', 'int8eq') ORDER BY proname;
ROLLBACK;
