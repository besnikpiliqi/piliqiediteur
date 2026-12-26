-- Essai du SQL de la partie etablissement/factures (plan, section 4 « Données »).
-- Grappe PostgreSQL 18 jetable en mémoire (/dev/shm/pg-factures-55112, port 55112), lancée par lancer.sh du même
-- dossier : psql -v ON_ERROR_STOP=1 -v sock=<dossier> -v port=55112, ce script sur l'entrée.
-- Partie 0 : rôles, extensions et squelettes des tables d'autres parties (pour les clés seulement).
-- Partie 1 : les treize tables de la partie (tickets_bordereau_detaxe comprise, rangée à la partie par le découpage) ;
--            le compte des factures (totaux_factures_jour) est à societe/fonctions-et-options (point ouvert 1, option a) :
--            il n'est plus créé ici, et aucun déclencheur de cette partie ne l'écrit.
-- Partie 2 : essais sous le rôle de PILIQI, contexte posé.

\set QUIET on
SET client_min_messages = notice;

-- ===================================================================
-- Partie 0. Rôles (noms provisoires, à aligner sur le fichier commun de la base)
-- ===================================================================
CREATE ROLE piliqi_migrations NOLOGIN NOBYPASSRLS;
CREATE ROLE piliqi_app NOLOGIN NOBYPASSRLS;
CREATE ROLE piliqi_controle NOLOGIN BYPASSRLS;
GRANT piliqi_migrations TO postgres;
GRANT piliqi_app TO postgres;
GRANT piliqi_controle TO postgres;
REVOKE ALL ON SCHEMA public FROM PUBLIC;
GRANT USAGE, CREATE ON SCHEMA public TO piliqi_migrations;
GRANT USAGE ON SCHEMA public TO piliqi_app, piliqi_controle;
REVOKE TEMPORARY ON DATABASE postgres FROM PUBLIC;
CREATE EXTENSION pg_trgm;
CREATE EXTENSION btree_gin;

SET ROLE piliqi_migrations;

-- Fonctions communes (squelettes : elles appartiennent à commun/tables-de-la-base, registre des noms partagés)
CREATE OR REPLACE FUNCTION sans_casse_ni_accents(t text) RETURNS text
LANGUAGE sql IMMUTABLE PARALLEL SAFE STRICT
SET search_path = pg_catalog, public, pg_temp
AS $$ SELECT lower(translate(t, 'ÀÂÄÁÃÇÉÈÊËÍÎÏÔÖÓÕÙÛÜÚŸàâäáãçéèêëíîïôöóõùûüúÿ', 'AAAAACEEEEIIIOOOOUUUUYaaaaaceeeeiiiioooouuuuy')) $$;
REVOKE ALL ON FUNCTION sans_casse_ni_accents(text) FROM PUBLIC;
GRANT EXECUTE ON FUNCTION sans_casse_ni_accents(text) TO piliqi_app, piliqi_controle;

CREATE OR REPLACE FUNCTION fuseau_du_territoire(t text) RETURNS text
LANGUAGE sql IMMUTABLE PARALLEL SAFE STRICT
SET search_path = pg_catalog, public, pg_temp
AS $$ SELECT CASE t
  WHEN 'metropole' THEN 'Europe/Paris' WHEN 'corse' THEN 'Europe/Paris'
  WHEN 'guadeloupe' THEN 'America/Guadeloupe' WHEN 'martinique' THEN 'America/Martinique'
  WHEN 'reunion' THEN 'Indian/Reunion' WHEN 'guyane' THEN 'America/Cayenne'
  WHEN 'mayotte' THEN 'Indian/Mayotte' WHEN 'saint_martin' THEN 'America/Marigot'
  WHEN 'saint_barthelemy' THEN 'America/St_Barthelemy' WHEN 'saint_pierre_et_miquelon' THEN 'America/Miquelon'
END $$;
REVOKE ALL ON FUNCTION fuseau_du_territoire(text) FROM PUBLIC;
GRANT EXECUTE ON FUNCTION fuseau_du_territoire(text) TO piliqi_app, piliqi_controle;

-- Squelettes des tables d'autres parties (colonnes lues par les clés et les gardes seulement)
CREATE TABLE societes (id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY);
CREATE TABLE etablissements (
  id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  societe_id bigint NOT NULL REFERENCES societes (id) ON DELETE RESTRICT,
  code text NOT NULL, territoire text, proprietaire_vend boolean NOT NULL DEFAULT false,
  CONSTRAINT etablissements_societe_id_unique UNIQUE (societe_id, id));
CREATE TABLE users (
  id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  societe_id bigint NOT NULL REFERENCES societes (id) ON DELETE RESTRICT,
  role_societe text NOT NULL, name text NOT NULL,
  CONSTRAINT users_societe_id_unique UNIQUE (societe_id, id),
  -- valeurs de cahier/2 (users.md) : membre = responsable, vendeur ou observateur d'un établissement
  CONSTRAINT users_role_societe_connu CHECK (role_societe IN ('proprietaire', 'administrateur', 'membre', 'membre_cabinet', 'expert_comptable')));
-- clients (etablissement/clients) : est_comptoir comme cahier/2 (vrai pour la fiche du client comptoir, nul sinon), une par établissement.
CREATE TABLE clients (id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY, etablissement_id bigint NOT NULL REFERENCES etablissements (id) ON DELETE RESTRICT,
  est_comptoir boolean, CONSTRAINT clients_etablissement_id_unique UNIQUE (etablissement_id, id), CONSTRAINT clients_comptoir_unique UNIQUE (etablissement_id, est_comptoir));
CREATE TABLE produits (id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY, etablissement_id bigint NOT NULL REFERENCES etablissements (id) ON DELETE RESTRICT, CONSTRAINT produits_etablissement_id_unique UNIQUE (etablissement_id, id));
CREATE TABLE services (id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY, etablissement_id bigint NOT NULL REFERENCES etablissements (id) ON DELETE RESTRICT, CONSTRAINT services_etablissement_id_unique UNIQUE (etablissement_id, id));
CREATE TABLE devis (id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY, etablissement_id bigint NOT NULL REFERENCES etablissements (id) ON DELETE RESTRICT, CONSTRAINT devis_etablissement_id_unique UNIQUE (etablissement_id, id));
CREATE TABLE consultations_vies (id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY, etablissement_id bigint NOT NULL REFERENCES etablissements (id) ON DELETE RESTRICT, CONSTRAINT consultations_vies_etablissement_id_unique UNIQUE (etablissement_id, id));
CREATE TABLE clotures_caisse (id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY, etablissement_id bigint NOT NULL REFERENCES etablissements (id) ON DELETE RESTRICT, CONSTRAINT clotures_caisse_etablissement_id_unique UNIQUE (etablissement_id, id));
GRANT SELECT ON societes, etablissements, users, clients, produits, services, devis, consultations_vies, clotures_caisse TO piliqi_app, piliqi_controle;
-- La garde commune verrouille le compte de l'auteur en partage de clé (FOR KEY SHARE), ce qui demande le droit UPDATE
-- d'une colonne : PILIQI l'a sur users, dont societe/comptes modifie les comptes.
GRANT UPDATE (name) ON users TO piliqi_app;
-- affectations (etablissement/equipe-de-l-etablissement), comme cahier/2 (affectations.md) : rôle d'un membre
-- (responsable, vendeur, observateur), vide pour un administrateur ou un membre du cabinet ; établissement vide : tous
-- (administrateur seulement) ; un changement de rôle supprime l'affectation et en écrit une neuve (code actuel :
-- PorteeDesAdministrateurs::effacer, puis AffectationsDesMembres::ecrire).
CREATE TABLE affectations (
  id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  societe_id bigint NOT NULL REFERENCES societes (id) ON DELETE RESTRICT,
  user_id bigint NOT NULL,
  etablissement_id bigint,
  role text CONSTRAINT affectations_role_connu CHECK (role IN ('responsable', 'vendeur', 'observateur')),
  created_at timestamptz NOT NULL DEFAULT now(),
  CONSTRAINT affectations_user_fk FOREIGN KEY (societe_id, user_id) REFERENCES users (societe_id, id) ON DELETE RESTRICT,
  CONSTRAINT affectations_etablissement_fk FOREIGN KEY (societe_id, etablissement_id) REFERENCES etablissements (societe_id, id) ON DELETE RESTRICT,
  CONSTRAINT affectations_user_etablissement_unique UNIQUE (user_id, etablissement_id));
CREATE UNIQUE INDEX affectations_une_globale ON affectations (user_id) WHERE etablissement_id IS NULL;
CREATE UNIQUE INDEX affectations_un_etablissement_par_membre ON affectations (user_id) WHERE role IS NOT NULL;
GRANT SELECT ON affectations TO piliqi_app, piliqi_controle;
-- Sécurité des lignes forcée des deux squelettes, comme pour toute table (tables-de-la-base.md) ; leurs parties la
-- posent. Un SELECT ... FOR KEY SHARE de piliqi_app passe par la politique de lecture ET par la politique UPDATE de
-- users : sans cette dernière, la garde de l'auteur ne verrait aucun compte et refuserait tout (contre-essai à la fin).
-- La lecture des affectations par société montre aussi celles d'un administrateur de tous les établissements
-- (etablissement_id vide). Les fonctions SECURITY DEFINER du cabinet lisent users sous le rôle des migrations.
ALTER TABLE users ENABLE ROW LEVEL SECURITY; ALTER TABLE users FORCE ROW LEVEL SECURITY;
ALTER TABLE affectations ENABLE ROW LEVEL SECURITY; ALTER TABLE affectations FORCE ROW LEVEL SECURITY;
CREATE POLICY users_lecture ON users AS PERMISSIVE FOR SELECT TO piliqi_app USING (societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint);
CREATE POLICY users_verrou ON users AS PERMISSIVE FOR UPDATE TO piliqi_app USING (societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint) WITH CHECK (societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint);
CREATE POLICY users_lecture_du_cabinet ON users AS PERMISSIVE FOR SELECT TO piliqi_migrations USING (societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint);
CREATE POLICY affectations_lecture ON affectations AS PERMISSIVE FOR SELECT TO piliqi_app USING (societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint);

-- Squelettes du cabinet (colonnes lues seulement) : lettres_mission (cabinet/mission), dossiers_cabinet (cabinet/dossiers),
-- equipes_dossier (cabinet/membres-et-equipes), liens_cabinet, autorisations_cabinet, etablissements_cabinet
-- (societe/cabinet-comptable). dossiers_cabinet.client_id : la fiche client du dossier dans son établissement de
-- facturation (colonne à nommer par sa partie). Aucun droit de PILIQI : seules les fonctions de la base les lisent.
CREATE TABLE lettres_mission (id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY, societe_id bigint NOT NULL REFERENCES societes (id) ON DELETE RESTRICT,
  CONSTRAINT lettres_mission_societe_id_unique UNIQUE (societe_id, id));
CREATE TABLE liens_cabinet (id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY, uuid uuid NOT NULL DEFAULT uuidv7(), societe_id bigint NOT NULL REFERENCES societes (id) ON DELETE RESTRICT,
  cabinet_id bigint REFERENCES societes (id) ON DELETE RESTRICT, etat text NOT NULL, tous_les_etablissements boolean NOT NULL DEFAULT true,
  CONSTRAINT liens_cabinet_societe_id_unique UNIQUE (societe_id, id));
CREATE TABLE autorisations_cabinet (societe_id bigint NOT NULL, lien_id bigint NOT NULL, autorisation text NOT NULL,
  CONSTRAINT autorisations_cabinet_lien_fk FOREIGN KEY (societe_id, lien_id) REFERENCES liens_cabinet (societe_id, id) ON DELETE RESTRICT);
CREATE TABLE etablissements_cabinet (societe_id bigint NOT NULL, lien_id bigint NOT NULL, etablissement_id bigint NOT NULL,
  CONSTRAINT etablissements_cabinet_lien_fk FOREIGN KEY (societe_id, lien_id) REFERENCES liens_cabinet (societe_id, id) ON DELETE RESTRICT,
  CONSTRAINT etablissements_cabinet_etablissement_fk FOREIGN KEY (societe_id, etablissement_id) REFERENCES etablissements (societe_id, id) ON DELETE RESTRICT);
CREATE TABLE dossiers_cabinet (id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY, uuid uuid NOT NULL DEFAULT uuidv7(),
  societe_id bigint NOT NULL REFERENCES societes (id) ON DELETE RESTRICT, lien_id bigint REFERENCES liens_cabinet (id) ON DELETE RESTRICT,
  etablissement_facturation_id bigint NOT NULL, client_id bigint,
  CONSTRAINT dossiers_cabinet_societe_id_unique UNIQUE (societe_id, id),
  CONSTRAINT dossiers_cabinet_etablissement_fk FOREIGN KEY (societe_id, etablissement_facturation_id) REFERENCES etablissements (societe_id, id) ON DELETE RESTRICT,
  CONSTRAINT dossiers_cabinet_client_fk FOREIGN KEY (etablissement_facturation_id, client_id) REFERENCES clients (etablissement_id, id) ON DELETE RESTRICT);
CREATE TABLE equipes_dossier (societe_id bigint NOT NULL, dossier_id bigint NOT NULL, user_id bigint NOT NULL, role text NOT NULL,
  CONSTRAINT equipes_dossier_dossier_fk FOREIGN KEY (societe_id, dossier_id) REFERENCES dossiers_cabinet (societe_id, id) ON DELETE RESTRICT,
  CONSTRAINT equipes_dossier_user_fk FOREIGN KEY (societe_id, user_id) REFERENCES users (societe_id, id) ON DELETE RESTRICT);
-- Leur partie leur donne la sécurité des lignes forcée et les politiques du rôle des migrations que lisent les fonctions
-- de cette partie (tables-de-la-base.md:141) ; l'essai les pose ici, limitées au cabinet du contexte.
ALTER TABLE liens_cabinet ENABLE ROW LEVEL SECURITY; ALTER TABLE liens_cabinet FORCE ROW LEVEL SECURITY;
ALTER TABLE autorisations_cabinet ENABLE ROW LEVEL SECURITY; ALTER TABLE autorisations_cabinet FORCE ROW LEVEL SECURITY;
ALTER TABLE etablissements_cabinet ENABLE ROW LEVEL SECURITY; ALTER TABLE etablissements_cabinet FORCE ROW LEVEL SECURITY;
ALTER TABLE dossiers_cabinet ENABLE ROW LEVEL SECURITY; ALTER TABLE dossiers_cabinet FORCE ROW LEVEL SECURITY;
ALTER TABLE equipes_dossier ENABLE ROW LEVEL SECURITY; ALTER TABLE equipes_dossier FORCE ROW LEVEL SECURITY;
CREATE POLICY liens_cabinet_lecture_du_cabinet ON liens_cabinet AS PERMISSIVE FOR SELECT TO piliqi_migrations
  USING (cabinet_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint);
CREATE POLICY autorisations_cabinet_lecture_du_cabinet ON autorisations_cabinet AS PERMISSIVE FOR SELECT TO piliqi_migrations
  USING (EXISTS (SELECT 1 FROM public.liens_cabinet l WHERE l.societe_id = autorisations_cabinet.societe_id AND l.id = autorisations_cabinet.lien_id));
CREATE POLICY etablissements_cabinet_lecture_du_cabinet ON etablissements_cabinet AS PERMISSIVE FOR SELECT TO piliqi_migrations
  USING (EXISTS (SELECT 1 FROM public.liens_cabinet l WHERE l.societe_id = etablissements_cabinet.societe_id AND l.id = etablissements_cabinet.lien_id));
CREATE POLICY dossiers_cabinet_lecture_du_cabinet ON dossiers_cabinet AS PERMISSIVE FOR SELECT TO piliqi_migrations
  USING (societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint);
CREATE POLICY equipes_dossier_lecture_du_cabinet ON equipes_dossier AS PERMISSIVE FOR SELECT TO piliqi_migrations
  USING (societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint);
-- Verrou en partage de la ligne du lien (isolation-et-lectures.md:51, tables-de-la-base.md:141, :167) : squelette de
-- verrouiller_lien_du_cabinet, fonction de societe/cabinet-comptable (registre des noms partagés). La vraie vérifie aussi
-- le cabinet vérifié et actif, l'établissement visé et le rôle du compte ; l'essai n'en garde que le verrou, l'état et la case.
CREATE POLICY liens_cabinet_verrou_du_cabinet ON liens_cabinet AS PERMISSIVE FOR UPDATE TO piliqi_migrations
  USING (cabinet_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint) WITH CHECK (false);
CREATE FUNCTION public.verrouiller_lien_du_cabinet(p_lien uuid, p_compte bigint, p_case text, p_etablissement uuid, p_geste text) RETURNS bigint
LANGUAGE plpgsql VOLATILE SECURITY DEFINER SET search_path = pg_catalog, public, pg_temp AS $f$
DECLARE v_id bigint; v_etat text; v_societe bigint;
BEGIN
  SELECT l.id, l.etat, l.societe_id INTO v_id, v_etat, v_societe FROM public.liens_cabinet l
   WHERE l.uuid = p_lien AND l.cabinet_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint FOR SHARE;
  IF v_id IS NULL OR v_etat <> 'actif' THEN
    RAISE EXCEPTION 'lien fini : ce client n''est plus suivi par le cabinet' USING ERRCODE = 'P0001';
  END IF;
  IF NOT EXISTS (SELECT 1 FROM public.autorisations_cabinet a WHERE a.societe_id = v_societe AND a.lien_id = v_id AND a.autorisation = p_case) THEN
    RAISE EXCEPTION 'case retirée : le client n''ouvre plus cette lecture au cabinet' USING ERRCODE = 'P0001';
  END IF;
  RETURN v_id;
END $f$;
REVOKE ALL ON FUNCTION public.verrouiller_lien_du_cabinet(uuid, bigint, text, uuid, text) FROM PUBLIC;
GRANT EXECUTE ON FUNCTION public.verrouiller_lien_du_cabinet(uuid, bigint, text, uuid, text) TO piliqi_app;

-- Garde commune (squelette : elle appartient à commun/tables-de-la-base) : l'auteur d'une ligne d'un établissement
-- est un compte qui y écrit (comptes-et-equipe.md:72 ; protocole, point 2) : un membre de cet établissement (son
-- affectation à un rôle), un administrateur qui l'a dans sa portée (affectation sans rôle, de tous les établissements
-- ou de celui-ci), un membre du cabinet affecté à cet établissement de son cabinet (cabinets.md:25), ou le propriétaire ;
-- jamais un compte de l'expert-comptable déclaré, ni un compte d'une autre société (la clé composée le refuse aussi).
-- Vérification positive : une affectation que la sécurité des lignes cacherait vaut refus, jamais accord. Le compte
-- se verrouille d'abord en partage de clé : un changement de rôle, qui verrouille le compte FOR UPDATE, attend
-- l'écriture en cours, ou l'écriture attend le changement et lit alors les affectations nouvelles. La vente du
-- propriétaire (« Je vends moi-même ici ») se garde dans factures_garde_emission, le seul geste qui vend.
CREATE OR REPLACE FUNCTION garde_auteur_de_l_etablissement() RETURNS trigger
LANGUAGE plpgsql SECURITY INVOKER
SET search_path = pg_catalog, public, pg_temp
AS $$
DECLARE v_auteur bigint := (to_jsonb(NEW) ->> TG_ARGV[0])::bigint; v_role text;
BEGIN
  IF v_auteur IS NULL THEN RETURN NEW; END IF;
  SELECT u.role_societe INTO v_role FROM users u WHERE u.societe_id = NEW.societe_id AND u.id = v_auteur FOR KEY SHARE;
  IF v_role = 'expert_comptable' THEN
    RAISE EXCEPTION '%: un compte de l''expert-comptable déclaré n''écrit jamais dans un établissement', TG_TABLE_NAME USING ERRCODE = 'P0001';
  END IF;
  IF v_role = 'proprietaire'
     OR (v_role = 'membre' AND EXISTS (SELECT 1 FROM affectations a WHERE a.societe_id = NEW.societe_id AND a.user_id = v_auteur
                                        AND a.role IS NOT NULL AND a.etablissement_id = NEW.etablissement_id))
     OR (v_role = 'administrateur' AND EXISTS (SELECT 1 FROM affectations a WHERE a.societe_id = NEW.societe_id AND a.user_id = v_auteur
                                        AND a.role IS NULL AND (a.etablissement_id IS NULL OR a.etablissement_id = NEW.etablissement_id)))
     OR (v_role = 'membre_cabinet' AND EXISTS (SELECT 1 FROM affectations a WHERE a.societe_id = NEW.societe_id AND a.user_id = v_auteur
                                        AND a.role IS NULL AND a.etablissement_id = NEW.etablissement_id)) THEN
    RETURN NEW;
  END IF;
  RAISE EXCEPTION '%: ce compte n''écrit pas dans cet établissement (membre d''un autre établissement, hors de la portée de l''administrateur, ou compte d''une autre société)', TG_TABLE_NAME USING ERRCODE = 'P0001';
END $$;
REVOKE ALL ON FUNCTION garde_auteur_de_l_etablissement() FROM PUBLIC;

-- Garde commune des tables en ajout seul (y compris contre le propriétaire des tables, sauf le rôle des migrations)
CREATE OR REPLACE FUNCTION garde_ajout_seul() RETURNS trigger
LANGUAGE plpgsql SECURITY INVOKER
SET search_path = pg_catalog, public, pg_temp
AS $$
BEGIN
  IF current_user = 'piliqi_migrations' THEN
    IF TG_OP = 'DELETE' THEN RETURN OLD; END IF;
    RETURN NEW;
  END IF;
  RAISE EXCEPTION '%: table en ajout seul, une ligne ne se modifie ni ne se supprime', TG_TABLE_NAME USING ERRCODE = 'P0001';
END $$;
REVOKE ALL ON FUNCTION garde_ajout_seul() FROM PUBLIC;

-- Jour de saisie au calendrier du territoire de l'établissement (gardes qui lisent l'horloge)
CREATE OR REPLACE FUNCTION jour_de_l_etablissement(p_etablissement_id bigint) RETURNS date
LANGUAGE sql STABLE
SET search_path = pg_catalog, public, pg_temp
AS $$ SELECT (now() AT TIME ZONE fuseau_du_territoire(e.territoire))::date FROM etablissements e WHERE e.id = p_etablissement_id $$;
REVOKE ALL ON FUNCTION jour_de_l_etablissement(bigint) FROM PUBLIC;
GRANT EXECUTE ON FUNCTION jour_de_l_etablissement(bigint) TO piliqi_app;

-- ===================================================================
-- Partie 1. Tables de la partie etablissement/factures
-- ===================================================================

-- ---------- sequences_documents (rang 240) ----------
CREATE TABLE sequences_documents (
  id bigint GENERATED ALWAYS AS IDENTITY,
  uuid uuid NOT NULL DEFAULT uuidv7(),
  societe_id bigint NOT NULL,
  etablissement_id bigint NOT NULL,
  serie text NOT NULL,
  annee smallint,
  prochain_numero bigint NOT NULL DEFAULT 1,
  rembourrage smallint NOT NULL DEFAULT 6,
  created_at timestamptz NOT NULL DEFAULT now(),
  updated_at timestamptz NOT NULL DEFAULT now(),
  CONSTRAINT sequences_documents_pkey PRIMARY KEY (id),
  CONSTRAINT sequences_documents_etablissement_id_unique UNIQUE (etablissement_id, id),
  CONSTRAINT sequences_documents_uuid_unique UNIQUE (etablissement_id, uuid),
  CONSTRAINT sequences_documents_serie_annee_unique UNIQUE NULLS NOT DISTINCT (etablissement_id, serie, annee),
  CONSTRAINT sequences_documents_etablissement_fk FOREIGN KEY (societe_id, etablissement_id) REFERENCES etablissements (societe_id, id) ON DELETE RESTRICT,
  CONSTRAINT sequences_documents_serie_forme CHECK (serie ~ '^[A-Z]{1,4}$'),
  CONSTRAINT sequences_documents_annee_bornes CHECK (annee IS NULL OR annee BETWEEN 2026 AND 9999),
  CONSTRAINT sequences_documents_prochain_numero_positif CHECK (prochain_numero >= 1),
  CONSTRAINT sequences_documents_rembourrage_bornes CHECK (rembourrage BETWEEN 1 AND 12)
);
CREATE INDEX sequences_documents_societe_etablissement_idx ON sequences_documents (societe_id, etablissement_id);

CREATE OR REPLACE FUNCTION sequences_documents_garde() RETURNS trigger
LANGUAGE plpgsql SECURITY INVOKER
SET search_path = pg_catalog, public, pg_temp
AS $$
BEGIN
  IF current_user = 'piliqi_migrations' THEN RETURN NEW; END IF;
  IF NEW.id IS DISTINCT FROM OLD.id OR NEW.uuid IS DISTINCT FROM OLD.uuid OR NEW.societe_id IS DISTINCT FROM OLD.societe_id
     OR NEW.etablissement_id IS DISTINCT FROM OLD.etablissement_id OR NEW.serie IS DISTINCT FROM OLD.serie
     OR NEW.annee IS DISTINCT FROM OLD.annee OR NEW.rembourrage IS DISTINCT FROM OLD.rembourrage
     OR NEW.created_at IS DISTINCT FROM OLD.created_at THEN
    RAISE EXCEPTION 'sequences_documents: seule la suite des numéros avance' USING ERRCODE = 'P0001';
  END IF;
  IF NEW.prochain_numero <> OLD.prochain_numero + 1 THEN
    RAISE EXCEPTION 'sequences_documents: un numéro se prend un par un, sans trou ni retour' USING ERRCODE = 'P0001';
  END IF;
  RETURN NEW;
END $$;
REVOKE ALL ON FUNCTION sequences_documents_garde() FROM PUBLIC;
CREATE TRIGGER sequences_documents_garde BEFORE UPDATE ON sequences_documents FOR EACH ROW EXECUTE FUNCTION sequences_documents_garde();
CREATE TRIGGER sequences_documents_sans_suppression BEFORE DELETE ON sequences_documents FOR EACH ROW EXECUTE FUNCTION garde_ajout_seul();

-- ---------- factures (rang 26) ----------
CREATE TABLE factures (
  id bigint GENERATED ALWAYS AS IDENTITY,
  uuid uuid NOT NULL DEFAULT uuidv7(),
  societe_id bigint NOT NULL,
  etablissement_id bigint NOT NULL,
  nature_document text NOT NULL DEFAULT 'facture',
  type_client text NOT NULL,
  sans_fiche_nominative boolean NOT NULL DEFAULT false,
  client_id bigint,
  devis_id bigint,
  devis_numero text,
  devis_accepte_le date,
  lettre_mission_id bigint,
  facture_rectifiee_id bigint,
  facture_remplacee_id bigint,
  ticket_transforme_id bigint,
  consultation_vies_id bigint,
  cloture_caisse_id bigint,
  nature_operation text NOT NULL DEFAULT 'vente_france',
  categorie_operation text,
  option_debits boolean NOT NULL DEFAULT false,
  franchise_en_base boolean NOT NULL DEFAULT false,
  mode_restauration text,
  livraison_en_corse boolean NOT NULL DEFAULT false,
  travaux_urgence boolean NOT NULL DEFAULT false,
  certification_sur_la_facture boolean NOT NULL DEFAULT false,
  immeuble_adresse text,
  nature_travaux text,
  date_operation_debut date,
  date_operation_fin date,
  client_nom text,
  client_adresse text,
  client_complement_adresse text,
  client_code_postal text,
  client_ville text,
  client_pays text,
  client_siren text,
  client_siret text,
  client_numero_tva text,
  client_numero_tgca text,
  client_identifiant_etranger text,
  client_etabli_en_france boolean NOT NULL DEFAULT true,
  facturation_adresse text,
  facturation_complement text,
  facturation_code_postal text,
  facturation_ville text,
  facturation_pays text,
  livraison_adresse text,
  livraison_complement text,
  livraison_code_postal text,
  livraison_ville text,
  livraison_pays text,
  transport_par text,
  votre_reference text,
  numero_engagement text,
  code_service text,
  emetteur_denomination text,
  emetteur_forme_juridique text,
  emetteur_capital bigint,
  emetteur_capital_variable boolean NOT NULL DEFAULT false,
  emetteur_siren text,
  emetteur_immatriculation text,
  emetteur_adresse_siege text,
  emetteur_numero_tva text,
  emetteur_numero_tgca text,
  emetteur_liquidation text,
  emetteur_exploitation text NOT NULL DEFAULT 'propre',
  emetteur_assurance text,
  etablissement_nom text,
  etablissement_adresse text,
  etablissement_siret text,
  etablissement_coordonnees text,
  mention_penalites text,
  mention_indemnite text,
  mention_escompte text,
  conditions_paiement text,
  notes text,
  cree_par bigint NOT NULL,
  cree_par_nom text NOT NULL,
  numero text,
  statut text NOT NULL DEFAULT 'brouillon',
  date_emission timestamptz,
  jour_emission date,
  date_echeance date,
  remise_sur_le_total bigint NOT NULL DEFAULT 0,
  total_ht bigint NOT NULL DEFAULT 0,
  total_tva bigint NOT NULL DEFAULT 0,
  total_ttc_marge bigint NOT NULL DEFAULT 0,
  total_ttc bigint NOT NULL DEFAULT 0,
  total_debours bigint NOT NULL DEFAULT 0,
  total_taxe_sejour bigint NOT NULL DEFAULT 0,
  retenue_garantie bigint NOT NULL DEFAULT 0,
  retenue_payee bigint NOT NULL DEFAULT 0,
  retenue_creditee bigint NOT NULL DEFAULT 0,
  acomptes_deduits_ttc bigint NOT NULL DEFAULT 0,
  acomptes_deduits_tva bigint NOT NULL DEFAULT 0,
  net_a_payer bigint NOT NULL DEFAULT 0,
  total_paye bigint NOT NULL DEFAULT 0,
  total_credite bigint NOT NULL DEFAULT 0,
  restant_du bigint NOT NULL DEFAULT 0,
  etat_transmission text,
  client_nom_recherche text COLLATE "C" GENERATED ALWAYS AS (sans_casse_ni_accents(client_nom)) STORED,
  created_at timestamptz NOT NULL DEFAULT now(),
  updated_at timestamptz NOT NULL DEFAULT now(),
  CONSTRAINT factures_pkey PRIMARY KEY (id),
  CONSTRAINT factures_etablissement_id_unique UNIQUE (etablissement_id, id),
  CONSTRAINT factures_uuid_unique UNIQUE (etablissement_id, uuid),
  CONSTRAINT factures_numero_unique UNIQUE (etablissement_id, numero),
  CONSTRAINT factures_rectifiee_unique UNIQUE (etablissement_id, facture_rectifiee_id),
  CONSTRAINT factures_remplacee_unique UNIQUE (etablissement_id, facture_remplacee_id),
  CONSTRAINT factures_etablissement_fk FOREIGN KEY (societe_id, etablissement_id) REFERENCES etablissements (societe_id, id) ON DELETE RESTRICT,
  CONSTRAINT factures_cree_par_fk FOREIGN KEY (societe_id, cree_par) REFERENCES users (societe_id, id) ON DELETE RESTRICT,
  CONSTRAINT factures_client_fk FOREIGN KEY (etablissement_id, client_id) REFERENCES clients (etablissement_id, id) ON DELETE RESTRICT,
  CONSTRAINT factures_devis_fk FOREIGN KEY (etablissement_id, devis_id) REFERENCES devis (etablissement_id, id) ON DELETE RESTRICT,
  CONSTRAINT factures_rectifiee_fk FOREIGN KEY (etablissement_id, facture_rectifiee_id) REFERENCES factures (etablissement_id, id) ON DELETE RESTRICT,
  CONSTRAINT factures_remplacee_fk FOREIGN KEY (etablissement_id, facture_remplacee_id) REFERENCES factures (etablissement_id, id) ON DELETE RESTRICT,
  CONSTRAINT factures_lettre_mission_fk FOREIGN KEY (societe_id, lettre_mission_id) REFERENCES lettres_mission (societe_id, id) ON DELETE RESTRICT,
  CONSTRAINT factures_ticket_transforme_fk FOREIGN KEY (etablissement_id, ticket_transforme_id) REFERENCES factures (etablissement_id, id) ON DELETE RESTRICT,
  CONSTRAINT factures_consultation_vies_fk FOREIGN KEY (etablissement_id, consultation_vies_id) REFERENCES consultations_vies (etablissement_id, id) ON DELETE RESTRICT,
  CONSTRAINT factures_cloture_caisse_fk FOREIGN KEY (etablissement_id, cloture_caisse_id) REFERENCES clotures_caisse (etablissement_id, id) ON DELETE RESTRICT,
  CONSTRAINT factures_nature_document_connue CHECK (nature_document IN ('ticket', 'facture', 'facture_acompte', 'recu_acompte')),
  CONSTRAINT factures_type_client_connu CHECK (type_client IN ('particulier', 'professionnel')),
  CONSTRAINT factures_acompte_selon_client CHECK ((nature_document <> 'facture_acompte' OR type_client = 'professionnel') AND (nature_document <> 'recu_acompte' OR type_client = 'particulier')),
  CONSTRAINT factures_acompte_d_un_devis_ou_d_une_lettre CHECK (nature_document NOT IN ('facture_acompte', 'recu_acompte') OR num_nonnulls(devis_id, lettre_mission_id) = 1),
  CONSTRAINT factures_lettre_sur_un_acompte CHECK (lettre_mission_id IS NULL OR nature_document IN ('facture_acompte', 'recu_acompte')),
  CONSTRAINT factures_nature_operation_connue CHECK (nature_operation IN ('vente_france', 'export_hors_ue', 'livraison_autre_territoire', 'livraison_intracommunautaire', 'vente_distance_ue', 'prestation_ue_autoliquidation', 'prestation_hors_ue', 'prestation_particulier_hors_ue', 'sous_traitance_autoliquidee', 'expedition_hors_saint_martin', 'reservation_non_honoree')),
  CONSTRAINT factures_categorie_operation_connue CHECK (categorie_operation IS NULL OR categorie_operation IN ('livraison_de_biens', 'prestation_de_services', 'les_deux')),
  CONSTRAINT factures_mode_restauration_connu CHECK (mode_restauration IS NULL OR mode_restauration IN ('sur_place', 'a_emporter')),
  CONSTRAINT factures_transport_par_connu CHECK (transport_par IS NULL OR transport_par IN ('etablissement', 'acquereur')),
  CONSTRAINT factures_emetteur_exploitation_connue CHECK (emetteur_exploitation IN ('propre', 'location_gerance', 'gerance_mandat')),
  CONSTRAINT factures_statut_connu CHECK (statut IN ('brouillon', 'emise', 'envoyee', 'partiellement_payee', 'payee')),
  CONSTRAINT factures_etat_transmission_connu CHECK (etat_transmission IS NULL OR etat_transmission IN ('a_transmettre', 'deposee', 'transmise', 'rejetee', 'refusee', 'non_transmise')),
  CONSTRAINT factures_devis_d_origine CHECK ((devis_id IS NULL) = (devis_numero IS NULL) AND (devis_accepte_le IS NULL OR devis_id IS NOT NULL)),
  CONSTRAINT factures_ticket_transforme_autre CHECK (ticket_transforme_id IS NULL OR (ticket_transforme_id <> id AND nature_document = 'facture')),
  CONSTRAINT factures_rectifiee_autre CHECK (facture_rectifiee_id IS NULL OR facture_rectifiee_id <> id),
  CONSTRAINT factures_remplacee_autre CHECK (facture_remplacee_id IS NULL OR facture_remplacee_id <> id),
  CONSTRAINT factures_periode_de_l_operation CHECK (date_operation_debut IS NULL OR (date_operation_fin IS NOT NULL AND date_operation_debut < date_operation_fin)),
  CONSTRAINT factures_numero_forme CHECK (numero IS NULL OR numero ~ '^(TK|FAC|RAC)-[A-Z0-9]{1,10}-[0-9]{4}-[0-9]{6,}$'),
  CONSTRAINT factures_serie_selon_nature CHECK (numero IS NULL OR split_part(numero, '-', 1) = CASE nature_document WHEN 'ticket' THEN 'TK' WHEN 'recu_acompte' THEN 'RAC' ELSE 'FAC' END),
  CONSTRAINT factures_emise_complete CHECK (
    (numero IS NULL AND date_emission IS NULL AND jour_emission IS NULL AND statut = 'brouillon')
    OR (numero IS NOT NULL AND date_emission IS NOT NULL AND jour_emission IS NOT NULL AND statut <> 'brouillon'
        AND categorie_operation IS NOT NULL AND emetteur_denomination IS NOT NULL AND emetteur_siren IS NOT NULL AND etablissement_siret IS NOT NULL)),
  CONSTRAINT factures_client_requis CHECK (sans_fiche_nominative OR client_id IS NOT NULL),
  CONSTRAINT factures_client_d_une_facture CHECK (numero IS NULL OR sans_fiche_nominative OR client_nom IS NOT NULL),
  CONSTRAINT factures_sans_fiche_nominative CHECK (NOT sans_fiche_nominative OR (nature_document = 'facture' AND type_client = 'particulier' AND client_id IS NULL AND client_nom IS NULL)),
  CONSTRAINT factures_adresse_du_client CHECK (numero IS NULL OR nature_document = 'ticket' OR sans_fiche_nominative
    OR (client_adresse ~ '\S' AND client_ville ~ '\S' AND (client_code_postal ~ '\S' OR NOT client_etabli_en_france))),
  CONSTRAINT factures_echeance_d_un_professionnel CHECK (numero IS NULL OR nature_document = 'ticket' OR type_client <> 'professionnel' OR date_echeance IS NOT NULL),
  CONSTRAINT factures_echeance_apres_emission CHECK (date_echeance IS NULL OR jour_emission IS NULL OR date_echeance >= jour_emission),
  CONSTRAINT factures_cloture_d_un_document_emis CHECK (cloture_caisse_id IS NULL OR numero IS NOT NULL),
  CONSTRAINT factures_montants_positifs CHECK (total_ht >= 0 AND total_tva >= 0 AND total_ttc_marge >= 0 AND total_debours >= 0 AND total_taxe_sejour >= 0
    AND retenue_garantie >= 0 AND acomptes_deduits_ttc >= 0 AND acomptes_deduits_tva >= 0 AND remise_sur_le_total >= 0 AND net_a_payer >= 0 AND total_paye >= 0 AND total_credite >= 0),
  CONSTRAINT factures_total_ttc_calcule CHECK (total_ttc = total_ht + total_tva + total_ttc_marge),
  CONSTRAINT factures_net_a_payer_calcule CHECK (net_a_payer = total_ttc + total_debours + total_taxe_sejour - retenue_garantie - acomptes_deduits_ttc),
  CONSTRAINT factures_restant_du_calcule CHECK (restant_du = net_a_payer - total_paye - total_credite),
  CONSTRAINT factures_retenue_bornee CHECK (retenue_payee >= 0 AND retenue_creditee >= 0 AND retenue_payee + retenue_creditee <= retenue_garantie),
  CONSTRAINT factures_statut_selon_restant CHECK (numero IS NULL OR ((restant_du <= 0) = (statut = 'payee') AND (statut <> 'partiellement_payee' OR total_paye + total_credite > 0))),
  CONSTRAINT factures_debours_sur_une_facture CHECK (total_debours = 0 OR nature_document = 'facture'),
  CONSTRAINT factures_emetteur_capital_positif CHECK (emetteur_capital IS NULL OR emetteur_capital >= 0),
  CONSTRAINT factures_pays_forme CHECK ((client_pays IS NULL OR client_pays ~ '^[A-Z]{2}$') AND (facturation_pays IS NULL OR facturation_pays ~ '^[A-Z]{2}$') AND (livraison_pays IS NULL OR livraison_pays ~ '^[A-Z]{2}$')),
  CONSTRAINT factures_identifiants_forme CHECK ((client_siren IS NULL OR client_siren ~ '^[0-9]{9}$') AND (client_siret IS NULL OR client_siret ~ '^[0-9]{14}$')
    AND (emetteur_siren IS NULL OR emetteur_siren ~ '^[0-9]{9}$') AND (etablissement_siret IS NULL OR etablissement_siret ~ '^[0-9]{14}$')),
  CONSTRAINT factures_textes_longueur CHECK (
    char_length(devis_numero) <= 40 AND char_length(immeuble_adresse) <= 500 AND char_length(nature_travaux) <= 500
    AND char_length(client_nom) <= 255 AND char_length(client_adresse) <= 255 AND char_length(client_complement_adresse) <= 255
    AND char_length(client_code_postal) <= 20 AND char_length(client_ville) <= 100 AND char_length(client_numero_tva) <= 20
    AND char_length(client_numero_tgca) <= 30 AND char_length(client_identifiant_etranger) <= 50
    AND char_length(facturation_adresse) <= 255 AND char_length(facturation_complement) <= 255 AND char_length(facturation_code_postal) <= 20 AND char_length(facturation_ville) <= 100
    AND char_length(livraison_adresse) <= 255 AND char_length(livraison_complement) <= 255 AND char_length(livraison_code_postal) <= 20 AND char_length(livraison_ville) <= 100
    AND char_length(votre_reference) <= 100 AND char_length(numero_engagement) <= 50 AND char_length(code_service) <= 100
    AND char_length(emetteur_denomination) <= 255 AND char_length(emetteur_forme_juridique) <= 100 AND char_length(emetteur_immatriculation) <= 255
    AND char_length(emetteur_adresse_siege) <= 500 AND char_length(emetteur_numero_tva) <= 20 AND char_length(emetteur_numero_tgca) <= 30
    AND char_length(emetteur_liquidation) <= 500 AND char_length(emetteur_assurance) <= 1000 AND char_length(etablissement_nom) <= 150
    AND char_length(etablissement_adresse) <= 500 AND char_length(etablissement_coordonnees) <= 500
    AND char_length(mention_penalites) <= 500 AND char_length(mention_indemnite) <= 500 AND char_length(mention_escompte) <= 500
    AND char_length(conditions_paiement) <= 500 AND char_length(notes) <= 2000 AND char_length(cree_par_nom) <= 255)
);
-- Index : chacun commence par l'établissement (sauf ceux des clés vers la société)
CREATE INDEX factures_liste_idx ON factures (etablissement_id, date_emission DESC NULLS FIRST, id DESC);
CREATE INDEX factures_statut_idx ON factures (etablissement_id, statut, date_emission DESC NULLS FIRST, id DESC);
CREATE INDEX factures_nature_idx ON factures (etablissement_id, nature_document, date_emission DESC NULLS FIRST, id DESC);
CREATE INDEX factures_vendeur_idx ON factures (etablissement_id, cree_par, date_emission DESC NULLS FIRST, id DESC);
CREATE INDEX factures_client_idx ON factures (etablissement_id, client_id, date_emission DESC NULLS FIRST, id DESC);
CREATE INDEX factures_a_encaisser_idx ON factures (etablissement_id, date_echeance, id) WHERE restant_du > 0 AND numero IS NOT NULL;
CREATE INDEX factures_a_encaisser_vendeur_idx ON factures (etablissement_id, cree_par, date_echeance, id) WHERE restant_du > 0 AND numero IS NOT NULL;
CREATE INDEX factures_tri_ttc_idx ON factures (etablissement_id, total_ttc, id);
CREATE INDEX factures_tri_restant_du_idx ON factures (etablissement_id, restant_du, id);
CREATE INDEX factures_tri_echeance_idx ON factures (etablissement_id, date_echeance, id);
CREATE INDEX factures_tri_client_idx ON factures (etablissement_id, client_nom_recherche, id);
CREATE INDEX factures_tri_cree_par_idx ON factures (etablissement_id, cree_par_nom, id);
CREATE INDEX factures_tri_transmission_idx ON factures (etablissement_id, etat_transmission, id);
CREATE INDEX factures_cloture_idx ON factures (etablissement_id, cloture_caisse_id, id) WHERE cloture_caisse_id IS NOT NULL;
CREATE INDEX factures_jour_idx ON factures (etablissement_id, jour_emission, id) WHERE jour_emission IS NOT NULL;
CREATE INDEX factures_devis_idx ON factures (etablissement_id, devis_id) WHERE devis_id IS NOT NULL;
CREATE INDEX factures_lettre_mission_idx ON factures (etablissement_id, lettre_mission_id) WHERE lettre_mission_id IS NOT NULL;
CREATE INDEX factures_lettre_mission_fk_idx ON factures (societe_id, lettre_mission_id) WHERE lettre_mission_id IS NOT NULL;
CREATE INDEX factures_brouillons_idx ON factures (etablissement_id, created_at DESC, id DESC) WHERE statut = 'brouillon';
CREATE INDEX factures_brouillons_vendeur_idx ON factures (etablissement_id, cree_par, created_at DESC, id DESC) WHERE statut = 'brouillon';
CREATE INDEX factures_vendeur_tri_numero_idx ON factures (etablissement_id, cree_par, numero, id);
CREATE INDEX factures_vendeur_tri_client_idx ON factures (etablissement_id, cree_par, client_nom_recherche, id);
CREATE INDEX factures_vendeur_tri_statut_idx ON factures (etablissement_id, cree_par, statut, id);
CREATE INDEX factures_vendeur_tri_ttc_idx ON factures (etablissement_id, cree_par, total_ttc, id);
CREATE INDEX factures_vendeur_tri_restant_du_idx ON factures (etablissement_id, cree_par, restant_du, id);
CREATE INDEX factures_vendeur_tri_echeance_idx ON factures (etablissement_id, cree_par, date_echeance, id);
CREATE INDEX factures_vendeur_tri_transmission_idx ON factures (etablissement_id, cree_par, etat_transmission, id);
CREATE INDEX factures_consultation_vies_idx ON factures (etablissement_id, consultation_vies_id) WHERE consultation_vies_id IS NOT NULL;
CREATE UNIQUE INDEX factures_une_par_ticket_transforme ON factures (etablissement_id, ticket_transforme_id) WHERE ticket_transforme_id IS NOT NULL;
CREATE INDEX factures_cree_par_fk_idx ON factures (societe_id, cree_par);
CREATE INDEX factures_societe_etablissement_idx ON factures (societe_id, etablissement_id);
CREATE INDEX factures_recherche_trgm_idx ON factures USING gin (etablissement_id, client_nom_recherche gin_trgm_ops);

-- Gardes de factures
CREATE OR REPLACE FUNCTION factures_document_emis() RETURNS trigger
LANGUAGE plpgsql SECURITY INVOKER
SET search_path = pg_catalog, public, pg_temp
AS $$
BEGIN
  IF current_user = 'piliqi_migrations' THEN
    IF TG_OP = 'DELETE' THEN RETURN OLD; END IF;
    RETURN NEW;
  END IF;
  IF TG_OP = 'DELETE' THEN
    IF OLD.numero IS NOT NULL THEN
      RAISE EXCEPTION 'factures: une facture ou un ticket émis ne se supprime jamais' USING ERRCODE = 'P0001';
    END IF;
    RETURN OLD;
  END IF;
  IF OLD.cloture_caisse_id IS NOT NULL AND NEW.cloture_caisse_id IS DISTINCT FROM OLD.cloture_caisse_id THEN
    RAISE EXCEPTION 'factures: la clôture d''un document ne change plus' USING ERRCODE = 'P0001';
  END IF;
  IF OLD.numero IS NOT NULL AND public.factures_colonnes_figees(NEW) IS DISTINCT FROM public.factures_colonnes_figees(OLD) THEN
    RAISE EXCEPTION 'factures: une facture ou un ticket émis ne se modifie plus, seuls son règlement, sa clôture et sa transmission évoluent' USING ERRCODE = 'P0001';
  END IF;
  RETURN NEW;
END $$;
REVOKE ALL ON FUNCTION factures_document_emis() FROM PUBLIC;

-- La fonction factures_colonnes_figees est écrite par la migration depuis le catalogue :
-- toutes les colonnes, hors colonnes générées et hors les colonnes qui suivent le document émis.
DO $$
DECLARE v_cols text;
BEGIN
  SELECT string_agg(format('r.%I', attname), ', ' ORDER BY attnum) INTO v_cols
  FROM pg_attribute
  WHERE attrelid = 'public.factures'::regclass AND attnum > 0 AND NOT attisdropped AND attgenerated = ''
    AND attname NOT IN ('statut', 'total_paye', 'total_credite', 'restant_du', 'retenue_payee', 'retenue_creditee', 'cloture_caisse_id', 'etat_transmission', 'updated_at');
  EXECUTE format('CREATE OR REPLACE FUNCTION public.factures_colonnes_figees(r public.factures) RETURNS record LANGUAGE sql IMMUTABLE SET search_path = pg_catalog, public, pg_temp AS $f$ SELECT ROW(%s) $f$', v_cols);
END $$;
REVOKE ALL ON FUNCTION factures_colonnes_figees(factures) FROM PUBLIC;
GRANT EXECUTE ON FUNCTION factures_colonnes_figees(factures) TO piliqi_app;

CREATE OR REPLACE FUNCTION factures_garde_emission() RETURNS trigger
LANGUAGE plpgsql SECURITY INVOKER
SET search_path = pg_catalog, public, pg_temp
AS $$
DECLARE v_role text; v_vend boolean; v_territoire text;
BEGIN
  IF current_user = 'piliqi_migrations' THEN RETURN NEW; END IF;
  IF NEW.numero IS NOT NULL AND (TG_OP = 'INSERT' OR OLD.numero IS NULL) THEN
    SELECT u.role_societe INTO v_role FROM users u WHERE u.societe_id = NEW.societe_id AND u.id = NEW.cree_par;
    SELECT e.proprietaire_vend, e.territoire INTO v_vend, v_territoire FROM etablissements e WHERE e.societe_id = NEW.societe_id AND e.id = NEW.etablissement_id;
    IF v_role = 'expert_comptable' THEN
      RAISE EXCEPTION 'factures: un compte de l''expert-comptable déclaré ne vend jamais' USING ERRCODE = 'P0001';
    END IF;
    IF v_role = 'proprietaire' AND NOT v_vend THEN
      RAISE EXCEPTION 'factures: le propriétaire ne vend que là où il a coché « Je vends moi-même ici »' USING ERRCODE = 'P0001';
    END IF;
    IF v_territoire IS NULL THEN
      RAISE EXCEPTION 'factures: aucun document ne se numérote avant le premier contrôle de l''établissement' USING ERRCODE = 'P0001';
    END IF;
    IF NEW.jour_emission <> (NEW.date_emission AT TIME ZONE fuseau_du_territoire(v_territoire))::date THEN
      RAISE EXCEPTION 'factures: le jour d''émission est celui du calendrier de l''établissement' USING ERRCODE = 'P0001';
    END IF;
    IF EXISTS (SELECT 1 FROM lignes_facture l WHERE l.etablissement_id = NEW.etablissement_id AND l.facture_id = NEW.id AND l.montant_ttc IS NULL) THEN
      RAISE EXCEPTION 'factures: une ligne non calculée ne s''émet pas (le calcul se fait à l''émission)' USING ERRCODE = 'P0001';
    END IF;
    IF NEW.sans_fiche_nominative AND NOT EXISTS (SELECT 1 FROM lignes_facture l WHERE l.etablissement_id = NEW.etablissement_id AND l.facture_id = NEW.id AND l.motif_exoneration = 'soins_therapeutiques') THEN
      RAISE EXCEPTION 'factures: une vente sans fiche nominative porte au moins une ligne de soins exonérés' USING ERRCODE = 'P0001';
    END IF;
    -- la fiche d'un client particulier, jamais celle, anonyme, du client comptoir (donnees-personnelles.md:46, catalogue.md:61)
    IF NOT NEW.sans_fiche_nominative AND NEW.type_client = 'particulier'
        AND EXISTS (SELECT 1 FROM clients c WHERE c.etablissement_id = NEW.etablissement_id AND c.id = NEW.client_id AND c.est_comptoir IS NOT TRUE)
        AND EXISTS (SELECT 1 FROM lignes_facture l WHERE l.etablissement_id = NEW.etablissement_id AND l.facture_id = NEW.id AND l.motif_exoneration = 'soins_therapeutiques') THEN
      RAISE EXCEPTION 'factures: une vente de soins à un particulier ne porte jamais sa fiche' USING ERRCODE = 'P0001';
    END IF;
    IF NEW.date_emission > now() + interval '5 minutes' OR NEW.date_emission < now() - interval '1 day' THEN
      RAISE EXCEPTION 'factures: l''instant d''émission est celui du geste' USING ERRCODE = 'P0001';
    END IF;
  END IF;
  RETURN NEW;
END $$;
REVOKE ALL ON FUNCTION factures_garde_emission() FROM PUBLIC;

CREATE TRIGGER factures_document_emis BEFORE UPDATE OR DELETE ON factures FOR EACH ROW EXECUTE FUNCTION factures_document_emis();
CREATE TRIGGER factures_garde_emission BEFORE INSERT OR UPDATE OF numero ON factures FOR EACH ROW EXECUTE FUNCTION factures_garde_emission();
CREATE TRIGGER factures_auteur BEFORE INSERT OR UPDATE OF cree_par ON factures FOR EACH ROW EXECUTE FUNCTION garde_auteur_de_l_etablissement('cree_par');

-- ---------- lignes_facture (rang 167) ----------
CREATE TABLE lignes_facture (
  id bigint GENERATED ALWAYS AS IDENTITY,
  uuid uuid NOT NULL DEFAULT uuidv7(),
  societe_id bigint NOT NULL,
  etablissement_id bigint NOT NULL,
  facture_id bigint NOT NULL,
  ordre smallint NOT NULL,
  nature text NOT NULL,
  produit_id bigint,
  service_id bigint,
  reference text,
  description text NOT NULL,
  quantite integer NOT NULL,
  unite_nom text,
  unite_code text,
  prix_unitaire_ttc bigint NOT NULL DEFAULT 0,
  prix_unitaire_ht_millioniemes bigint NOT NULL DEFAULT 0,
  taux_tva smallint NOT NULL DEFAULT 0,
  taux_tva_du_prix smallint NOT NULL DEFAULT 0,
  territoire_tva text NOT NULL,
  pays_tva text,
  motif_exoneration text,
  mention_exoneration text,
  regime_tva text NOT NULL DEFAULT 'normal',
  remise_pourcentage smallint,
  remise bigint NOT NULL DEFAULT 0,
  part_remise_totale bigint NOT NULL DEFAULT 0,
  remise_fidelite boolean NOT NULL DEFAULT false,
  eco_contribution bigint NOT NULL DEFAULT 0,
  copie_privee bigint NOT NULL DEFAULT 0,
  montant_ttc bigint,
  montant_tva bigint,
  montant_ht bigint,
  prix_achat_objet bigint,
  base_marge bigint,
  part_hors_marge bigint NOT NULL DEFAULT 0,
  chiffre_affaires_ht bigint,
  cout_sortie bigint,
  mode_restauration text,
  travaux_logement boolean NOT NULL DEFAULT false,
  reparation_entretien boolean NOT NULL DEFAULT false,
  travaux_decennale boolean NOT NULL DEFAULT false,
  operation_metier boolean NOT NULL DEFAULT false,
  cession_bien_investissement boolean NOT NULL DEFAULT false,
  tva_sur_prix_total boolean NOT NULL DEFAULT false,
  reference_piece_debours text,
  created_at timestamptz NOT NULL DEFAULT now(),
  updated_at timestamptz NOT NULL DEFAULT now(),
  CONSTRAINT lignes_facture_pkey PRIMARY KEY (id),
  CONSTRAINT lignes_facture_etablissement_id_unique UNIQUE (etablissement_id, id),
  CONSTRAINT lignes_facture_uuid_unique UNIQUE (etablissement_id, uuid),
  CONSTRAINT lignes_facture_ordre_unique UNIQUE (etablissement_id, facture_id, ordre),
  CONSTRAINT lignes_facture_etablissement_fk FOREIGN KEY (societe_id, etablissement_id) REFERENCES etablissements (societe_id, id) ON DELETE RESTRICT,
  CONSTRAINT lignes_facture_facture_fk FOREIGN KEY (etablissement_id, facture_id) REFERENCES factures (etablissement_id, id) ON DELETE RESTRICT,
  CONSTRAINT lignes_facture_produit_fk FOREIGN KEY (etablissement_id, produit_id) REFERENCES produits (etablissement_id, id) ON DELETE RESTRICT,
  CONSTRAINT lignes_facture_service_fk FOREIGN KEY (etablissement_id, service_id) REFERENCES services (etablissement_id, id) ON DELETE RESTRICT,
  CONSTRAINT lignes_facture_nature_connue CHECK (nature IN ('bien', 'service', 'debours', 'taxe_sejour')),
  CONSTRAINT lignes_facture_origine CHECK ((nature IN ('debours', 'taxe_sejour') AND produit_id IS NULL AND service_id IS NULL)
    OR (nature IN ('bien', 'service') AND num_nonnulls(produit_id, service_id) = 1)),
  CONSTRAINT lignes_facture_service_est_un_service CHECK (service_id IS NULL OR nature = 'service'),
  CONSTRAINT lignes_facture_quantite_au_moins_1 CHECK (quantite >= 1),
  CONSTRAINT lignes_facture_ordre_positif CHECK (ordre >= 1),
  CONSTRAINT lignes_facture_unite_code_lisible CHECK (unite_code IS NULL OR unite_code IN ('C62', 'H87', 'PR', 'SET', 'DZN', 'XBX', 'XPK', 'XBO', 'XRO', 'XSA')),
  CONSTRAINT lignes_facture_taux_bornes CHECK (taux_tva BETWEEN 0 AND 10000 AND taux_tva_du_prix BETWEEN 0 AND 10000),
  CONSTRAINT lignes_facture_territoire_connu CHECK (territoire_tva IN ('metropole', 'corse', 'guadeloupe', 'martinique', 'reunion', 'guyane', 'mayotte', 'saint_martin', 'saint_barthelemy', 'saint_pierre_et_miquelon', 'union_europeenne')),
  CONSTRAINT lignes_facture_pays_forme CHECK (pays_tva IS NULL OR pays_tva ~ '^[A-Z]{2}$'),
  CONSTRAINT lignes_facture_pays_de_l_union CHECK ((territoire_tva = 'union_europeenne') = (pays_tva IS NOT NULL)),
  CONSTRAINT lignes_facture_regime_connu CHECK (regime_tva IN ('normal', 'marge')),
  CONSTRAINT lignes_facture_mode_restauration_connu CHECK (mode_restauration IS NULL OR mode_restauration IN ('sur_place', 'a_emporter')),
  CONSTRAINT lignes_facture_remise_pourcentage_bornes CHECK (remise_pourcentage IS NULL OR remise_pourcentage BETWEEN 0 AND 10000),
  CONSTRAINT lignes_facture_montants_positifs CHECK (prix_unitaire_ttc >= 0 AND prix_unitaire_ht_millioniemes >= 0 AND remise >= 0 AND part_remise_totale >= 0
    AND eco_contribution >= 0 AND copie_privee >= 0 AND montant_ttc >= 0 AND montant_tva >= 0 AND montant_ht >= 0 AND part_hors_marge >= 0 AND chiffre_affaires_ht >= 0
    AND (cout_sortie IS NULL OR cout_sortie >= 0) AND (prix_achat_objet IS NULL OR prix_achat_objet >= 0)),
  CONSTRAINT lignes_facture_montants_ensemble CHECK (num_nulls(montant_ttc, montant_tva, montant_ht, chiffre_affaires_ht) IN (0, 4)),
  CONSTRAINT lignes_facture_ttc_de_la_ligne CHECK (montant_ttc = montant_ht + montant_tva + part_hors_marge),
  CONSTRAINT lignes_facture_ttc_sous_les_contributions CHECK (nature NOT IN ('bien', 'service') OR montant_ttc >= eco_contribution + copie_privee),
  CONSTRAINT lignes_facture_marge_d_un_objet CHECK (
    (regime_tva = 'normal' AND prix_achat_objet IS NULL AND base_marge IS NULL AND part_hors_marge = 0)
    OR (regime_tva = 'marge' AND nature = 'bien' AND quantite = 1 AND NOT tva_sur_prix_total
        AND ((montant_ttc IS NULL AND base_marge IS NULL)
             OR (prix_achat_objet IS NOT NULL AND base_marge IS NOT NULL
                 AND base_marge = GREATEST(montant_ttc - prix_achat_objet, 0) AND base_marge = montant_ht + montant_tva)))),
  CONSTRAINT lignes_facture_hors_vente CHECK (nature NOT IN ('debours', 'taxe_sejour')
    OR (montant_tva = 0 AND montant_ht = montant_ttc AND chiffre_affaires_ht = 0 AND remise = 0 AND part_remise_totale = 0 AND taux_tva = 0)),
  CONSTRAINT lignes_facture_chiffre_affaires CHECK (nature NOT IN ('bien', 'service') OR chiffre_affaires_ht = montant_ht + part_hors_marge),
  CONSTRAINT lignes_facture_debours_avec_piece CHECK ((nature = 'debours') = (reference_piece_debours IS NOT NULL)),
  CONSTRAINT lignes_facture_exoneration_motivee CHECK ((motif_exoneration IS NULL) = (mention_exoneration IS NULL) AND (motif_exoneration IS NULL OR montant_tva = 0)),
  CONSTRAINT lignes_facture_textes_longueur CHECK (char_length(reference) <= 60 AND char_length(description) BETWEEN 1 AND 255 AND char_length(unite_nom) <= 30
    AND char_length(motif_exoneration) <= 40 AND char_length(mention_exoneration) <= 255 AND char_length(reference_piece_debours) <= 100)
);
CREATE INDEX lignes_facture_produit_idx ON lignes_facture (etablissement_id, produit_id) WHERE produit_id IS NOT NULL;
CREATE INDEX lignes_facture_service_idx ON lignes_facture (etablissement_id, service_id) WHERE service_id IS NOT NULL;
CREATE INDEX lignes_facture_societe_etablissement_idx ON lignes_facture (societe_id, etablissement_id);

CREATE OR REPLACE FUNCTION lignes_facture_document_emis() RETURNS trigger
LANGUAGE plpgsql SECURITY INVOKER
SET search_path = pg_catalog, public, pg_temp
AS $$
DECLARE v_etab bigint; v_facture bigint; v_numero text;
BEGIN
  IF current_user = 'piliqi_migrations' THEN
    IF TG_OP = 'DELETE' THEN RETURN OLD; END IF;
    RETURN NEW;
  END IF;
  IF TG_OP = 'DELETE' THEN v_etab := OLD.etablissement_id; v_facture := OLD.facture_id;
  ELSE v_etab := NEW.etablissement_id; v_facture := NEW.facture_id; END IF;
  SELECT f.numero INTO v_numero FROM factures f WHERE f.etablissement_id = v_etab AND f.id = v_facture;
  IF v_numero IS NOT NULL THEN
    RAISE EXCEPTION 'lignes_facture: les lignes d''une facture ou d''un ticket émis ne changent plus' USING ERRCODE = 'P0001';
  END IF;
  IF TG_OP = 'UPDATE' AND (NEW.facture_id <> OLD.facture_id OR NEW.etablissement_id <> OLD.etablissement_id) THEN
    SELECT f.numero INTO v_numero FROM factures f WHERE f.etablissement_id = OLD.etablissement_id AND f.id = OLD.facture_id;
    IF v_numero IS NOT NULL THEN
      RAISE EXCEPTION 'lignes_facture: les lignes d''une facture ou d''un ticket émis ne changent plus' USING ERRCODE = 'P0001';
    END IF;
  END IF;
  IF TG_OP = 'DELETE' THEN RETURN OLD; END IF;
  RETURN NEW;
END $$;
REVOKE ALL ON FUNCTION lignes_facture_document_emis() FROM PUBLIC;
CREATE TRIGGER lignes_facture_document_emis BEFORE INSERT OR UPDATE OR DELETE ON lignes_facture FOR EACH ROW EXECUTE FUNCTION lignes_facture_document_emis();

-- ---------- preuves_operation (rang 49) ----------
CREATE TABLE preuves_operation (
  id bigint GENERATED ALWAYS AS IDENTITY,
  uuid uuid NOT NULL DEFAULT uuidv7(),
  societe_id bigint NOT NULL,
  etablissement_id bigint NOT NULL,
  facture_id bigint NOT NULL,
  type text NOT NULL,
  reference text NOT NULL,
  date_document date NOT NULL,
  emetteur text NOT NULL,
  note_par bigint NOT NULL,
  note_par_nom text NOT NULL,
  created_at timestamptz NOT NULL DEFAULT now(),
  CONSTRAINT preuves_operation_pkey PRIMARY KEY (id),
  CONSTRAINT preuves_operation_etablissement_id_unique UNIQUE (etablissement_id, id),
  CONSTRAINT preuves_operation_uuid_unique UNIQUE (etablissement_id, uuid),
  CONSTRAINT preuves_operation_etablissement_fk FOREIGN KEY (societe_id, etablissement_id) REFERENCES etablissements (societe_id, id) ON DELETE RESTRICT,
  CONSTRAINT preuves_operation_facture_fk FOREIGN KEY (etablissement_id, facture_id) REFERENCES factures (etablissement_id, id) ON DELETE RESTRICT,
  CONSTRAINT preuves_operation_note_par_fk FOREIGN KEY (societe_id, note_par) REFERENCES users (societe_id, id) ON DELETE RESTRICT,
  CONSTRAINT preuves_operation_type_connu CHECK (type IN ('mrn', 'dau_vise', 'cn23', 'transport_destination', 'declaration_importation', 'document_surveillance', 'document_accise',
    'cmr', 'connaissement', 'lta', 'facture_transporteur', 'assurance_transport', 'paiement_transport', 'document_officiel', 'recepisse_entreposage', 'declaration_acquereur',
    'document_transport', 'document_debarquement')),
  CONSTRAINT preuves_operation_emetteur_requis CHECK (emetteur ~ '\S' AND char_length(emetteur) <= 150),
  CONSTRAINT preuves_operation_reference_requise CHECK (reference ~ '\S' AND char_length(reference) <= 100),
  CONSTRAINT preuves_operation_note_par_nom_longueur CHECK (char_length(note_par_nom) BETWEEN 1 AND 255)
);
CREATE INDEX preuves_operation_facture_idx ON preuves_operation (etablissement_id, facture_id, created_at, id);
CREATE INDEX preuves_operation_note_par_idx ON preuves_operation (societe_id, note_par);
CREATE INDEX preuves_operation_societe_etablissement_idx ON preuves_operation (societe_id, etablissement_id);

CREATE OR REPLACE FUNCTION preuves_operation_garde() RETURNS trigger
LANGUAGE plpgsql SECURITY INVOKER
SET search_path = pg_catalog, public, pg_temp
AS $$
DECLARE v_numero text;
BEGIN
  IF current_user = 'piliqi_migrations' THEN RETURN NEW; END IF;
  SELECT f.numero INTO v_numero FROM factures f WHERE f.etablissement_id = NEW.etablissement_id AND f.id = NEW.facture_id;
  IF v_numero IS NULL THEN
    RAISE EXCEPTION 'preuves_operation: une preuve se note sur une facture émise' USING ERRCODE = 'P0001';
  END IF;
  IF NEW.date_document > jour_de_l_etablissement(NEW.etablissement_id) THEN
    RAISE EXCEPTION 'preuves_operation: la date d''une preuve est au plus tard le jour de la saisie' USING ERRCODE = 'P0001';
  END IF;
  RETURN NEW;
END $$;
REVOKE ALL ON FUNCTION preuves_operation_garde() FROM PUBLIC;
CREATE TRIGGER preuves_operation_garde BEFORE INSERT ON preuves_operation FOR EACH ROW EXECUTE FUNCTION preuves_operation_garde();
CREATE TRIGGER preuves_operation_auteur BEFORE INSERT ON preuves_operation FOR EACH ROW EXECUTE FUNCTION garde_auteur_de_l_etablissement('note_par');
CREATE TRIGGER preuves_operation_ajout_seul BEFORE UPDATE OR DELETE ON preuves_operation FOR EACH ROW EXECUTE FUNCTION garde_ajout_seul();
CREATE TRIGGER preuves_operation_sans_vidage BEFORE TRUNCATE ON preuves_operation FOR EACH STATEMENT EXECUTE FUNCTION garde_ajout_seul();

-- ---------- annulations_preuve_operation (rang 50) ----------
CREATE TABLE annulations_preuve_operation (
  id bigint GENERATED ALWAYS AS IDENTITY,
  uuid uuid NOT NULL DEFAULT uuidv7(),
  societe_id bigint NOT NULL,
  etablissement_id bigint NOT NULL,
  preuve_operation_id bigint NOT NULL,
  motif text NOT NULL,
  annulee_par bigint NOT NULL,
  annulee_par_nom text NOT NULL,
  created_at timestamptz NOT NULL DEFAULT now(),
  CONSTRAINT annulations_preuve_operation_pkey PRIMARY KEY (id),
  CONSTRAINT annulations_preuve_operation_etablissement_id_unique UNIQUE (etablissement_id, id),
  CONSTRAINT annulations_preuve_operation_uuid_unique UNIQUE (etablissement_id, uuid),
  CONSTRAINT annulations_preuve_operation_une_par_preuve UNIQUE (etablissement_id, preuve_operation_id),
  CONSTRAINT annulations_preuve_operation_etablissement_fk FOREIGN KEY (societe_id, etablissement_id) REFERENCES etablissements (societe_id, id) ON DELETE RESTRICT,
  CONSTRAINT annulations_preuve_operation_preuve_fk FOREIGN KEY (etablissement_id, preuve_operation_id) REFERENCES preuves_operation (etablissement_id, id) ON DELETE RESTRICT,
  CONSTRAINT annulations_preuve_operation_annulee_par_fk FOREIGN KEY (societe_id, annulee_par) REFERENCES users (societe_id, id) ON DELETE RESTRICT,
  CONSTRAINT annulations_preuve_operation_motif_requis CHECK (motif ~ '\S' AND char_length(motif) <= 500),
  CONSTRAINT annulations_preuve_operation_nom_longueur CHECK (char_length(annulee_par_nom) BETWEEN 1 AND 255)
);
CREATE INDEX annulations_preuve_operation_annulee_par_idx ON annulations_preuve_operation (societe_id, annulee_par);
CREATE INDEX annulations_preuve_operation_societe_etablissement_idx ON annulations_preuve_operation (societe_id, etablissement_id);
CREATE TRIGGER annulations_preuve_operation_auteur BEFORE INSERT ON annulations_preuve_operation FOR EACH ROW EXECUTE FUNCTION garde_auteur_de_l_etablissement('annulee_par');
CREATE TRIGGER annulations_preuve_operation_ajout_seul BEFORE UPDATE OR DELETE ON annulations_preuve_operation FOR EACH ROW EXECUTE FUNCTION garde_ajout_seul();
CREATE TRIGGER annulations_preuve_operation_sans_vidage BEFORE TRUNCATE ON annulations_preuve_operation FOR EACH STATEMENT EXECUTE FUNCTION garde_ajout_seul();

-- ---------- bordereaux_detaxe (rang 47) ----------
CREATE TABLE bordereaux_detaxe (
  id bigint GENERATED ALWAYS AS IDENTITY,
  uuid uuid NOT NULL DEFAULT uuidv7(),
  societe_id bigint NOT NULL,
  etablissement_id bigint NOT NULL,
  numero text NOT NULL,
  total_ttc bigint NOT NULL,
  premier_ticket_le date NOT NULL,
  dernier_ticket_le date NOT NULL,
  visa_au_plus_tard_le date NOT NULL,
  note_par bigint NOT NULL,
  note_par_nom text NOT NULL,
  created_at timestamptz NOT NULL DEFAULT now(),
  CONSTRAINT bordereaux_detaxe_pkey PRIMARY KEY (id),
  CONSTRAINT bordereaux_detaxe_etablissement_id_unique UNIQUE (etablissement_id, id),
  CONSTRAINT bordereaux_detaxe_uuid_unique UNIQUE (etablissement_id, uuid),
  CONSTRAINT bordereaux_detaxe_numero_unique UNIQUE (etablissement_id, numero),
  CONSTRAINT bordereaux_detaxe_etablissement_fk FOREIGN KEY (societe_id, etablissement_id) REFERENCES etablissements (societe_id, id) ON DELETE RESTRICT,
  CONSTRAINT bordereaux_detaxe_note_par_fk FOREIGN KEY (societe_id, note_par) REFERENCES users (societe_id, id) ON DELETE RESTRICT,
  CONSTRAINT bordereaux_detaxe_numero_forme CHECK (numero ~ '\S' AND char_length(numero) <= 30),
  CONSTRAINT bordereaux_detaxe_total_positif CHECK (total_ttc > 0),
  CONSTRAINT bordereaux_detaxe_trois_jours CHECK (dernier_ticket_le >= premier_ticket_le AND dernier_ticket_le - premier_ticket_le <= 2),
  CONSTRAINT bordereaux_detaxe_delai_du_visa CHECK (visa_au_plus_tard_le = (date_trunc('month', premier_ticket_le::timestamp) + interval '4 months' - interval '1 day')::date),
  CONSTRAINT bordereaux_detaxe_nom_longueur CHECK (char_length(note_par_nom) BETWEEN 1 AND 255)
);
CREATE INDEX bordereaux_detaxe_note_par_idx ON bordereaux_detaxe (societe_id, note_par);
CREATE INDEX bordereaux_detaxe_societe_etablissement_idx ON bordereaux_detaxe (societe_id, etablissement_id);
CREATE INDEX bordereaux_detaxe_a_viser_idx ON bordereaux_detaxe (etablissement_id, visa_au_plus_tard_le, id);
CREATE TRIGGER bordereaux_detaxe_auteur BEFORE INSERT ON bordereaux_detaxe FOR EACH ROW EXECUTE FUNCTION garde_auteur_de_l_etablissement('note_par');
CREATE TRIGGER bordereaux_detaxe_ajout_seul BEFORE UPDATE OR DELETE ON bordereaux_detaxe FOR EACH ROW EXECUTE FUNCTION garde_ajout_seul();
CREATE TRIGGER bordereaux_detaxe_sans_vidage BEFORE TRUNCATE ON bordereaux_detaxe FOR EACH STATEMENT EXECUTE FUNCTION garde_ajout_seul();

-- ---------- tickets_bordereau_detaxe : TABLE PROPOSÉE (point ouvert, absente de parties.json) ----------
CREATE TABLE tickets_bordereau_detaxe (
  id bigint GENERATED ALWAYS AS IDENTITY,
  societe_id bigint NOT NULL,
  etablissement_id bigint NOT NULL,
  bordereau_detaxe_id bigint NOT NULL,
  facture_id bigint NOT NULL,
  created_at timestamptz NOT NULL DEFAULT now(),
  CONSTRAINT tickets_bordereau_detaxe_pkey PRIMARY KEY (id),
  CONSTRAINT tickets_bordereau_detaxe_etablissement_id_unique UNIQUE (etablissement_id, id),
  CONSTRAINT tickets_bordereau_detaxe_paire_unique UNIQUE (etablissement_id, bordereau_detaxe_id, facture_id),
  CONSTRAINT tickets_bordereau_detaxe_etablissement_fk FOREIGN KEY (societe_id, etablissement_id) REFERENCES etablissements (societe_id, id) ON DELETE RESTRICT,
  CONSTRAINT tickets_bordereau_detaxe_bordereau_fk FOREIGN KEY (etablissement_id, bordereau_detaxe_id) REFERENCES bordereaux_detaxe (etablissement_id, id) ON DELETE RESTRICT,
  CONSTRAINT tickets_bordereau_detaxe_facture_fk FOREIGN KEY (etablissement_id, facture_id) REFERENCES factures (etablissement_id, id) ON DELETE RESTRICT
);
CREATE INDEX tickets_bordereau_detaxe_facture_idx ON tickets_bordereau_detaxe (etablissement_id, facture_id);
CREATE INDEX tickets_bordereau_detaxe_societe_etablissement_idx ON tickets_bordereau_detaxe (societe_id, etablissement_id);

CREATE OR REPLACE FUNCTION tickets_bordereau_detaxe_garde() RETURNS trigger
LANGUAGE plpgsql SECURITY INVOKER
SET search_path = pg_catalog, public, pg_temp
AS $$
DECLARE v_nature text; v_numero text; v_restant bigint;
BEGIN
  IF current_user = 'piliqi_migrations' THEN RETURN NEW; END IF;
  -- verrou du ticket : deux bordereaux ne prennent jamais le même ticket en même temps
  SELECT f.nature_document, f.numero, f.restant_du INTO v_nature, v_numero, v_restant
  FROM factures f WHERE f.etablissement_id = NEW.etablissement_id AND f.id = NEW.facture_id FOR UPDATE;
  IF v_nature <> 'ticket' OR v_numero IS NULL OR v_restant > 0 THEN
    RAISE EXCEPTION 'tickets_bordereau_detaxe: un bordereau ne désigne que des tickets émis et entièrement payés' USING ERRCODE = 'P0001';
  END IF;
  IF EXISTS (SELECT 1 FROM tickets_bordereau_detaxe t
             WHERE t.etablissement_id = NEW.etablissement_id AND t.facture_id = NEW.facture_id AND t.bordereau_detaxe_id <> NEW.bordereau_detaxe_id
               AND NOT EXISTS (SELECT 1 FROM annulations_bordereau_detaxe a WHERE a.etablissement_id = t.etablissement_id AND a.bordereau_detaxe_id = t.bordereau_detaxe_id)) THEN
    RAISE EXCEPTION 'tickets_bordereau_detaxe: un ticket n''est que dans un seul bordereau non annulé' USING ERRCODE = 'P0001';
  END IF;
  RETURN NEW;
END $$;
REVOKE ALL ON FUNCTION tickets_bordereau_detaxe_garde() FROM PUBLIC;
CREATE TRIGGER tickets_bordereau_detaxe_ajout_seul BEFORE UPDATE OR DELETE ON tickets_bordereau_detaxe FOR EACH ROW EXECUTE FUNCTION garde_ajout_seul();

-- ---------- annulations_bordereau_detaxe (rang 48) ----------
CREATE TABLE annulations_bordereau_detaxe (
  id bigint GENERATED ALWAYS AS IDENTITY,
  uuid uuid NOT NULL DEFAULT uuidv7(),
  societe_id bigint NOT NULL,
  etablissement_id bigint NOT NULL,
  bordereau_detaxe_id bigint NOT NULL,
  date_annulation date NOT NULL,
  numero_nouveau_bordereau text,
  annulee_par bigint NOT NULL,
  annulee_par_nom text NOT NULL,
  created_at timestamptz NOT NULL DEFAULT now(),
  CONSTRAINT annulations_bordereau_detaxe_pkey PRIMARY KEY (id),
  CONSTRAINT annulations_bordereau_detaxe_etablissement_id_unique UNIQUE (etablissement_id, id),
  CONSTRAINT annulations_bordereau_detaxe_uuid_unique UNIQUE (etablissement_id, uuid),
  CONSTRAINT annulations_bordereau_detaxe_une_par_bordereau UNIQUE (etablissement_id, bordereau_detaxe_id),
  CONSTRAINT annulations_bordereau_detaxe_etablissement_fk FOREIGN KEY (societe_id, etablissement_id) REFERENCES etablissements (societe_id, id) ON DELETE RESTRICT,
  CONSTRAINT annulations_bordereau_detaxe_bordereau_fk FOREIGN KEY (etablissement_id, bordereau_detaxe_id) REFERENCES bordereaux_detaxe (etablissement_id, id) ON DELETE RESTRICT,
  CONSTRAINT annulations_bordereau_detaxe_annulee_par_fk FOREIGN KEY (societe_id, annulee_par) REFERENCES users (societe_id, id) ON DELETE RESTRICT,
  CONSTRAINT annulations_bordereau_detaxe_nouveau_forme CHECK (numero_nouveau_bordereau IS NULL OR (numero_nouveau_bordereau ~ '\S' AND char_length(numero_nouveau_bordereau) <= 30)),
  CONSTRAINT annulations_bordereau_detaxe_nom_longueur CHECK (char_length(annulee_par_nom) BETWEEN 1 AND 255)
);
CREATE INDEX annulations_bordereau_detaxe_annulee_par_idx ON annulations_bordereau_detaxe (societe_id, annulee_par);
CREATE INDEX annulations_bordereau_detaxe_societe_etablissement_idx ON annulations_bordereau_detaxe (societe_id, etablissement_id);

-- ---------- visas_detaxe (rang 271) ----------
CREATE TABLE visas_detaxe (
  id bigint GENERATED ALWAYS AS IDENTITY,
  uuid uuid NOT NULL DEFAULT uuidv7(),
  societe_id bigint NOT NULL,
  etablissement_id bigint NOT NULL,
  bordereau_detaxe_id bigint NOT NULL,
  date_visa date NOT NULL,
  note_par bigint NOT NULL,
  note_par_nom text NOT NULL,
  created_at timestamptz NOT NULL DEFAULT now(),
  CONSTRAINT visas_detaxe_pkey PRIMARY KEY (id),
  CONSTRAINT visas_detaxe_etablissement_id_unique UNIQUE (etablissement_id, id),
  CONSTRAINT visas_detaxe_uuid_unique UNIQUE (etablissement_id, uuid),
  CONSTRAINT visas_detaxe_un_par_bordereau UNIQUE (etablissement_id, bordereau_detaxe_id),
  CONSTRAINT visas_detaxe_etablissement_fk FOREIGN KEY (societe_id, etablissement_id) REFERENCES etablissements (societe_id, id) ON DELETE RESTRICT,
  CONSTRAINT visas_detaxe_bordereau_fk FOREIGN KEY (etablissement_id, bordereau_detaxe_id) REFERENCES bordereaux_detaxe (etablissement_id, id) ON DELETE RESTRICT,
  CONSTRAINT visas_detaxe_note_par_fk FOREIGN KEY (societe_id, note_par) REFERENCES users (societe_id, id) ON DELETE RESTRICT,
  CONSTRAINT visas_detaxe_nom_longueur CHECK (char_length(note_par_nom) BETWEEN 1 AND 255)
);
CREATE INDEX visas_detaxe_note_par_idx ON visas_detaxe (societe_id, note_par);
CREATE INDEX visas_detaxe_societe_etablissement_idx ON visas_detaxe (societe_id, etablissement_id);

-- Verrou commun du visa et de l'annulation : les lignes des tickets du bordereau, dans l'ordre des id
-- (le bordereau est en ajout seul : PILIQI n'a pas le droit UPDATE, donc pas de FOR UPDATE sur lui).
CREATE OR REPLACE FUNCTION verrouiller_tickets_du_bordereau(p_etablissement_id bigint, p_bordereau_id bigint) RETURNS void
LANGUAGE plpgsql SECURITY INVOKER
SET search_path = pg_catalog, public, pg_temp
AS $$
BEGIN
  PERFORM 1 FROM factures f
  WHERE f.etablissement_id = p_etablissement_id
    AND f.id IN (SELECT t.facture_id FROM tickets_bordereau_detaxe t WHERE t.etablissement_id = p_etablissement_id AND t.bordereau_detaxe_id = p_bordereau_id)
  ORDER BY f.id FOR UPDATE;
END $$;
REVOKE ALL ON FUNCTION verrouiller_tickets_du_bordereau(bigint, bigint) FROM PUBLIC;
GRANT EXECUTE ON FUNCTION verrouiller_tickets_du_bordereau(bigint, bigint) TO piliqi_app;

CREATE OR REPLACE FUNCTION visas_detaxe_garde() RETURNS trigger
LANGUAGE plpgsql SECURITY INVOKER
SET search_path = pg_catalog, public, pg_temp
AS $$
DECLARE b bordereaux_detaxe%ROWTYPE;
BEGIN
  IF current_user = 'piliqi_migrations' THEN RETURN NEW; END IF;
  PERFORM verrouiller_tickets_du_bordereau(NEW.etablissement_id, NEW.bordereau_detaxe_id);
  SELECT * INTO b FROM bordereaux_detaxe WHERE etablissement_id = NEW.etablissement_id AND id = NEW.bordereau_detaxe_id;
  IF EXISTS (SELECT 1 FROM annulations_bordereau_detaxe a WHERE a.etablissement_id = NEW.etablissement_id AND a.bordereau_detaxe_id = NEW.bordereau_detaxe_id) THEN
    RAISE EXCEPTION 'visas_detaxe: un bordereau annulé ne reçoit pas de visa' USING ERRCODE = 'P0001';
  END IF;
  IF NEW.date_visa < b.dernier_ticket_le OR NEW.date_visa > b.visa_au_plus_tard_le OR NEW.date_visa > jour_de_l_etablissement(NEW.etablissement_id) THEN
    RAISE EXCEPTION 'visas_detaxe: le visa se note entre le dernier ticket, le jour de la saisie et la fin du troisième mois' USING ERRCODE = 'P0001';
  END IF;
  RETURN NEW;
END $$;
REVOKE ALL ON FUNCTION visas_detaxe_garde() FROM PUBLIC;
CREATE TRIGGER visas_detaxe_garde BEFORE INSERT ON visas_detaxe FOR EACH ROW EXECUTE FUNCTION visas_detaxe_garde();
CREATE TRIGGER visas_detaxe_auteur BEFORE INSERT ON visas_detaxe FOR EACH ROW EXECUTE FUNCTION garde_auteur_de_l_etablissement('note_par');
CREATE TRIGGER visas_detaxe_ajout_seul BEFORE UPDATE OR DELETE ON visas_detaxe FOR EACH ROW EXECUTE FUNCTION garde_ajout_seul();
CREATE TRIGGER visas_detaxe_sans_vidage BEFORE TRUNCATE ON visas_detaxe FOR EACH STATEMENT EXECUTE FUNCTION garde_ajout_seul();

CREATE OR REPLACE FUNCTION annulations_bordereau_detaxe_garde() RETURNS trigger
LANGUAGE plpgsql SECURITY INVOKER
SET search_path = pg_catalog, public, pg_temp
AS $$
DECLARE b bordereaux_detaxe%ROWTYPE;
BEGIN
  IF current_user = 'piliqi_migrations' THEN RETURN NEW; END IF;
  PERFORM verrouiller_tickets_du_bordereau(NEW.etablissement_id, NEW.bordereau_detaxe_id);
  -- Date prise après le verrou : un visa validé pendant que l'annulation attendait le verrou reste daté d'avant elle,
  -- et « Visa d'un bordereau annulé par l'établissement » ne le signale pas (course essayée).
  NEW.created_at := clock_timestamp();
  SELECT * INTO b FROM bordereaux_detaxe WHERE etablissement_id = NEW.etablissement_id AND id = NEW.bordereau_detaxe_id;
  IF NEW.date_annulation < b.premier_ticket_le OR NEW.date_annulation > jour_de_l_etablissement(NEW.etablissement_id) THEN
    RAISE EXCEPTION 'annulations_bordereau_detaxe: l''annulation se date entre le premier ticket et le jour de la saisie' USING ERRCODE = 'P0001';
  END IF;
  RETURN NEW;
END $$;
REVOKE ALL ON FUNCTION annulations_bordereau_detaxe_garde() FROM PUBLIC;
CREATE TRIGGER annulations_bordereau_detaxe_garde BEFORE INSERT ON annulations_bordereau_detaxe FOR EACH ROW EXECUTE FUNCTION annulations_bordereau_detaxe_garde();
CREATE TRIGGER annulations_bordereau_detaxe_auteur BEFORE INSERT ON annulations_bordereau_detaxe FOR EACH ROW EXECUTE FUNCTION garde_auteur_de_l_etablissement('annulee_par');
CREATE TRIGGER annulations_bordereau_detaxe_ajout_seul BEFORE UPDATE OR DELETE ON annulations_bordereau_detaxe FOR EACH ROW EXECUTE FUNCTION garde_ajout_seul();
CREATE TRIGGER annulations_bordereau_detaxe_sans_vidage BEFORE TRUNCATE ON annulations_bordereau_detaxe FOR EACH STATEMENT EXECUTE FUNCTION garde_ajout_seul();
CREATE TRIGGER tickets_bordereau_detaxe_garde BEFORE INSERT ON tickets_bordereau_detaxe FOR EACH ROW EXECUTE FUNCTION tickets_bordereau_detaxe_garde();

-- ---------- totaux_ventes_jour ----------
CREATE TABLE totaux_ventes_jour (
  id bigint GENERATED ALWAYS AS IDENTITY,
  societe_id bigint NOT NULL,
  etablissement_id bigint NOT NULL,
  jour date NOT NULL,
  vendeur_id bigint NOT NULL,
  ht_net bigint NOT NULL DEFAULT 0,
  ttc_net bigint NOT NULL DEFAULT 0,
  nombre_tickets integer NOT NULL DEFAULT 0,
  nombre_factures integer NOT NULL DEFAULT 0,
  nombre_avoirs integer NOT NULL DEFAULT 0,
  ht_avoirs bigint NOT NULL DEFAULT 0,
  ttc_avoirs bigint NOT NULL DEFAULT 0,
  ht_particuliers bigint NOT NULL DEFAULT 0,
  ht_professionnels bigint NOT NULL DEFAULT 0,
  ht_articles bigint NOT NULL DEFAULT 0,
  ht_services bigint NOT NULL DEFAULT 0,
  ht_articles_suivis bigint NOT NULL DEFAULT 0,
  cout_sortie_articles_suivis bigint NOT NULL DEFAULT 0,
  updated_at timestamptz NOT NULL DEFAULT now(),
  CONSTRAINT totaux_ventes_jour_pkey PRIMARY KEY (id),
  CONSTRAINT totaux_ventes_jour_etablissement_id_unique UNIQUE (etablissement_id, id),
  CONSTRAINT totaux_ventes_jour_cle_unique UNIQUE (etablissement_id, jour, vendeur_id),
  CONSTRAINT totaux_ventes_jour_etablissement_fk FOREIGN KEY (societe_id, etablissement_id) REFERENCES etablissements (societe_id, id) ON DELETE RESTRICT,
  CONSTRAINT totaux_ventes_jour_vendeur_fk FOREIGN KEY (societe_id, vendeur_id) REFERENCES users (societe_id, id) ON DELETE RESTRICT,
  CONSTRAINT totaux_ventes_jour_nombres_positifs CHECK (nombre_tickets >= 0 AND nombre_factures >= 0 AND nombre_avoirs >= 0 AND ht_avoirs >= 0 AND ttc_avoirs >= 0),
  CONSTRAINT totaux_ventes_jour_parts_du_ht CHECK (ht_particuliers + ht_professionnels = ht_net AND ht_articles + ht_services = ht_net)
);
CREATE INDEX totaux_ventes_jour_vendeur_idx ON totaux_ventes_jour (etablissement_id, vendeur_id, jour);
CREATE INDEX totaux_ventes_jour_statistiques_idx ON totaux_ventes_jour (jour) INCLUDE (nombre_tickets, nombre_factures, nombre_avoirs);
CREATE INDEX totaux_ventes_jour_vendeur_fk_idx ON totaux_ventes_jour (societe_id, vendeur_id);
CREATE INDEX totaux_ventes_jour_societe_etablissement_idx ON totaux_ventes_jour (societe_id, etablissement_id);

-- ---------- totaux_ventes_taux_jour ----------
CREATE TABLE totaux_ventes_taux_jour (
  id bigint GENERATED ALWAYS AS IDENTITY,
  societe_id bigint NOT NULL,
  etablissement_id bigint NOT NULL,
  jour date NOT NULL,
  territoire text NOT NULL,
  taux_tva smallint NOT NULL,
  nature text NOT NULL,
  pays text,
  type_oss text,
  trimestre_corrige text,
  base_ht bigint NOT NULL DEFAULT 0,
  tva bigint NOT NULL DEFAULT 0,
  encaissements_services_base bigint NOT NULL DEFAULT 0,
  encaissements_services_tva bigint NOT NULL DEFAULT 0,
  ttc_marge bigint NOT NULL DEFAULT 0,
  base_marge bigint NOT NULL DEFAULT 0,
  ht_marge bigint NOT NULL DEFAULT 0,
  hors_marge bigint NOT NULL DEFAULT 0,
  nombre_objets integer NOT NULL DEFAULT 0,
  updated_at timestamptz NOT NULL DEFAULT now(),
  CONSTRAINT totaux_ventes_taux_jour_pkey PRIMARY KEY (id),
  CONSTRAINT totaux_ventes_taux_jour_etablissement_id_unique UNIQUE (etablissement_id, id),
  CONSTRAINT totaux_ventes_taux_jour_cle_unique UNIQUE NULLS NOT DISTINCT (etablissement_id, jour, territoire, taux_tva, nature, pays, type_oss, trimestre_corrige),
  CONSTRAINT totaux_ventes_taux_jour_etablissement_fk FOREIGN KEY (societe_id, etablissement_id) REFERENCES etablissements (societe_id, id) ON DELETE RESTRICT,
  CONSTRAINT totaux_ventes_taux_jour_nature_connue CHECK (nature IN ('biens', 'services', 'marge', 'oss', 'exonere', 'autoliquide', 'hors_champ')),
  CONSTRAINT totaux_ventes_taux_jour_territoire_connu CHECK (territoire IN ('metropole', 'corse', 'guadeloupe', 'martinique', 'reunion', 'guyane', 'mayotte', 'saint_martin', 'saint_barthelemy', 'saint_pierre_et_miquelon', 'union_europeenne')),
  CONSTRAINT totaux_ventes_taux_jour_taux_bornes CHECK (taux_tva BETWEEN 0 AND 10000),
  CONSTRAINT totaux_ventes_taux_jour_oss CHECK ((nature = 'oss') = (pays IS NOT NULL AND type_oss IS NOT NULL) AND (trimestre_corrige IS NULL OR nature = 'oss')),
  CONSTRAINT totaux_ventes_taux_jour_pays_forme CHECK (pays IS NULL OR pays ~ '^[A-Z]{2}$'),
  CONSTRAINT totaux_ventes_taux_jour_type_oss_connu CHECK (type_oss IS NULL OR type_oss IN ('biens', 'services')),
  CONSTRAINT totaux_ventes_taux_jour_trimestre_forme CHECK (trimestre_corrige IS NULL OR trimestre_corrige ~ '^[0-9]{4}-T[1-4]$'),
  CONSTRAINT totaux_ventes_taux_jour_marge CHECK (nature = 'marge' OR (ttc_marge = 0 AND base_marge = 0 AND ht_marge = 0 AND hors_marge = 0 AND nombre_objets = 0))
);
CREATE INDEX totaux_ventes_taux_jour_societe_etablissement_idx ON totaux_ventes_taux_jour (societe_id, etablissement_id);
CREATE INDEX totaux_ventes_taux_jour_nature_idx ON totaux_ventes_taux_jour (etablissement_id, nature, jour);

-- ---------- totaux_produits_jour ----------
CREATE TABLE totaux_produits_jour (
  id bigint GENERATED ALWAYS AS IDENTITY,
  societe_id bigint NOT NULL,
  etablissement_id bigint NOT NULL,
  jour date NOT NULL,
  produit_id bigint NOT NULL,
  quantite bigint NOT NULL DEFAULT 0,
  ht bigint NOT NULL DEFAULT 0,
  cout_sortie bigint NOT NULL DEFAULT 0,
  updated_at timestamptz NOT NULL DEFAULT now(),
  CONSTRAINT totaux_produits_jour_pkey PRIMARY KEY (id),
  CONSTRAINT totaux_produits_jour_etablissement_id_unique UNIQUE (etablissement_id, id),
  CONSTRAINT totaux_produits_jour_cle_unique UNIQUE (etablissement_id, jour, produit_id),
  CONSTRAINT totaux_produits_jour_etablissement_fk FOREIGN KEY (societe_id, etablissement_id) REFERENCES etablissements (societe_id, id) ON DELETE RESTRICT,
  CONSTRAINT totaux_produits_jour_produit_fk FOREIGN KEY (etablissement_id, produit_id) REFERENCES produits (etablissement_id, id) ON DELETE RESTRICT
);
CREATE INDEX totaux_produits_jour_produit_idx ON totaux_produits_jour (etablissement_id, produit_id, jour);
CREATE INDEX totaux_produits_jour_societe_etablissement_idx ON totaux_produits_jour (societe_id, etablissement_id);

-- ---------- totaux_clients_jour ----------
CREATE TABLE totaux_clients_jour (
  id bigint GENERATED ALWAYS AS IDENTITY,
  societe_id bigint NOT NULL,
  etablissement_id bigint NOT NULL,
  jour date NOT NULL,
  client_id bigint NOT NULL,
  ht_net bigint NOT NULL DEFAULT 0,
  updated_at timestamptz NOT NULL DEFAULT now(),
  CONSTRAINT totaux_clients_jour_pkey PRIMARY KEY (id),
  CONSTRAINT totaux_clients_jour_etablissement_id_unique UNIQUE (etablissement_id, id),
  CONSTRAINT totaux_clients_jour_cle_unique UNIQUE (etablissement_id, jour, client_id),
  CONSTRAINT totaux_clients_jour_etablissement_fk FOREIGN KEY (societe_id, etablissement_id) REFERENCES etablissements (societe_id, id) ON DELETE RESTRICT,
  CONSTRAINT totaux_clients_jour_client_fk FOREIGN KEY (etablissement_id, client_id) REFERENCES clients (etablissement_id, id) ON DELETE RESTRICT
);
CREATE INDEX totaux_clients_jour_client_idx ON totaux_clients_jour (etablissement_id, client_id, jour);
CREATE INDEX totaux_clients_jour_societe_etablissement_idx ON totaux_clients_jour (societe_id, etablissement_id);

-- ---------- Compte des factures ----------
-- totaux_factures_jour est une table de societe/fonctions-et-options (point ouvert 1, option a) : l'émission appelle son
-- action CompterFacture (nom proposé) dans sa transaction, sous le verrou de la série ; aucun déclencheur ici.

-- ===================================================================
-- Sécurité au niveau des lignes et droits
-- ===================================================================
DO $$
DECLARE
  t text;
  lisibles text := $q$etablissement_id = ANY (string_to_array(NULLIF(current_setting('piliqi.etablissements_lisibles', true), ''), ',')::bigint[])$q$;
  ecriture text := $q$etablissement_id = ANY (string_to_array(NULLIF(current_setting('piliqi.etablissements_ecriture', true), ''), ',')::bigint[]) AND societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint$q$;
BEGIN
  FOREACH t IN ARRAY ARRAY['sequences_documents', 'factures', 'lignes_facture', 'preuves_operation', 'annulations_preuve_operation', 'bordereaux_detaxe', 'tickets_bordereau_detaxe',
                           'annulations_bordereau_detaxe', 'visas_detaxe', 'totaux_ventes_jour', 'totaux_ventes_taux_jour', 'totaux_produits_jour', 'totaux_clients_jour'] LOOP
    EXECUTE format('ALTER TABLE %I ENABLE ROW LEVEL SECURITY', t);
    EXECUTE format('ALTER TABLE %I FORCE ROW LEVEL SECURITY', t);
    EXECUTE format('REVOKE ALL ON %I FROM PUBLIC', t);
    EXECUTE format('CREATE POLICY %I ON %I AS PERMISSIVE FOR SELECT TO piliqi_app USING (%s)', t || '_lecture', t, lisibles);
    EXECUTE format('CREATE POLICY %I ON %I AS PERMISSIVE FOR INSERT TO piliqi_app WITH CHECK (%s)', t || '_ajout', t, ecriture);
    EXECUTE format('GRANT SELECT ON %I TO piliqi_controle', t);
  END LOOP;
  -- Tables en ajout seul : SELECT et INSERT seulement
  FOREACH t IN ARRAY ARRAY['preuves_operation', 'annulations_preuve_operation', 'bordereaux_detaxe', 'tickets_bordereau_detaxe', 'annulations_bordereau_detaxe', 'visas_detaxe'] LOOP
    EXECUTE format('GRANT SELECT, INSERT ON %I TO piliqi_app', t);
  END LOOP;
  -- Tables qui changent : SELECT, INSERT, UPDATE (le verrou FOR UPDATE demande UPDATE)
  FOREACH t IN ARRAY ARRAY['sequences_documents', 'factures', 'lignes_facture', 'totaux_ventes_jour', 'totaux_ventes_taux_jour', 'totaux_produits_jour', 'totaux_clients_jour'] LOOP
    EXECUTE format('GRANT SELECT, INSERT, UPDATE ON %I TO piliqi_app', t);
    EXECUTE format('CREATE POLICY %I ON %I AS PERMISSIVE FOR UPDATE TO piliqi_app USING (%s) WITH CHECK (%s)', t || '_modification', t, ecriture, ecriture);
  END LOOP;
  -- Suppression : seulement un brouillon de facture et ses lignes
  GRANT DELETE ON factures, lignes_facture TO piliqi_app;
  EXECUTE format('CREATE POLICY factures_suppression ON factures AS PERMISSIVE FOR DELETE TO piliqi_app USING (%s AND numero IS NULL)', ecriture);
  EXECUTE format('CREATE POLICY lignes_facture_suppression ON lignes_facture AS PERMISSIVE FOR DELETE TO piliqi_app USING (%s)', ecriture);
END $$;

-- Lecture hors portée des statistiques de l'éditeur (fonction de la base, rôle des migrations)
CREATE POLICY totaux_ventes_jour_statistiques_editeur ON totaux_ventes_jour AS PERMISSIVE FOR SELECT TO piliqi_migrations USING (true);
CREATE OR REPLACE FUNCTION statistiques_documents_par_jour(p_debut date, p_fin date)
RETURNS TABLE (jour date, tickets bigint, factures bigint, avoirs bigint)
LANGUAGE sql STABLE SECURITY DEFINER
SET search_path = pg_catalog, public, pg_temp
AS $$
  SELECT t.jour, sum(t.nombre_tickets), sum(t.nombre_factures), sum(t.nombre_avoirs)
  FROM public.totaux_ventes_jour t
  WHERE t.jour BETWEEN p_debut AND p_fin AND p_fin - p_debut <= 366
  GROUP BY t.jour ORDER BY t.jour
$$;
REVOKE ALL ON FUNCTION statistiques_documents_par_jour(date, date) FROM PUBLIC;

-- Lectures hors de l'établissement actif d'un cabinet lié (isolation-cabinets.md:23, :31) et onglet « Mission » (:40) :
-- fonctions de la base (tables-de-la-base.md:137 à :140), avec les politiques du rôle des migrations limitées aux lignes
-- que ces règles permettent (tables-de-la-base.md:141). Chaque fonction filtre elle-même ses lignes et ses colonnes.
CREATE POLICY factures_lecture_cabinet_lie ON factures AS PERMISSIVE FOR SELECT TO piliqi_migrations
  USING (numero IS NOT NULL AND EXISTS (SELECT 1 FROM public.liens_cabinet l WHERE l.societe_id = factures.societe_id
         AND l.cabinet_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint AND l.etat = 'actif'));
CREATE POLICY factures_lecture_honoraires_mission ON factures AS PERMISSIVE FOR SELECT TO piliqi_migrations
  USING (numero IS NOT NULL AND societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint);
CREATE POLICY lignes_facture_lecture_cabinet_lie ON lignes_facture AS PERMISSIVE FOR SELECT TO piliqi_migrations
  USING (EXISTS (SELECT 1 FROM public.liens_cabinet l WHERE l.societe_id = lignes_facture.societe_id
         AND l.cabinet_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint AND l.etat = 'actif'));

-- « Ventes et achats » du dossier d'un client lié (isolation-cabinets.md:23) : lien actif du cabinet du contexte, case
-- « factures » accordée, établissements que le lien ouvre, propriétaire ou rôle du dossier qui lit les pièces ;
-- documents émis seulement, champs de la pièce seulement. La société de la pièce suit de sa clé composée
-- (societe_id, etablissement_id) : la jointure par l'établissement suffit et garde l'index factures_jour_idx seul.
CREATE FUNCTION public.factures_ventes_et_achats_du_cabinet(p_dossier uuid, p_debut date, p_fin date)
RETURNS TABLE (uuid uuid, numero text, nature_document text, jour_emission date, client_nom text, total_ht bigint, total_tva bigint,
               total_ttc bigint, net_a_payer bigint, restant_du bigint, statut text)
LANGUAGE sql STABLE SECURITY DEFINER SET search_path = pg_catalog, public, pg_temp AS $f$
  SELECT f.uuid, f.numero, f.nature_document, f.jour_emission, f.client_nom, f.total_ht, f.total_tva, f.total_ttc, f.net_a_payer, f.restant_du, f.statut
  FROM public.dossiers_cabinet d
  JOIN public.liens_cabinet l ON l.id = d.lien_id AND l.cabinet_id = d.societe_id AND l.etat = 'actif'
  JOIN public.etablissements e ON e.societe_id = l.societe_id
  JOIN public.factures f ON f.etablissement_id = e.id AND f.numero IS NOT NULL
       AND f.jour_emission >= p_debut AND f.jour_emission <= p_fin
  WHERE d.uuid = p_dossier AND d.societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint
    AND (l.tous_les_etablissements OR EXISTS (SELECT 1 FROM public.etablissements_cabinet c WHERE c.societe_id = l.societe_id AND c.lien_id = l.id AND c.etablissement_id = e.id))
    AND EXISTS (SELECT 1 FROM public.autorisations_cabinet a WHERE a.societe_id = l.societe_id AND a.lien_id = l.id AND a.autorisation = 'factures')
    AND (EXISTS (SELECT 1 FROM public.users u WHERE u.societe_id = d.societe_id AND u.id = NULLIF(current_setting('piliqi.user_id', true), '')::bigint AND u.role_societe = 'proprietaire')
         OR EXISTS (SELECT 1 FROM public.equipes_dossier q WHERE q.societe_id = d.societe_id AND q.dossier_id = d.id
                    AND q.user_id = NULLIF(current_setting('piliqi.user_id', true), '')::bigint
                    AND q.role IN ('signataire', 'chef_de_mission', 'collaborateur_comptable', 'assistant', 'consultation')))
$f$;

-- « Tenue par mon cabinet » (isolation-cabinets.md:31) : les mêmes pièces, pour les seuls rôles comptables du dossier.
CREATE FUNCTION public.factures_tenue_par_mon_cabinet(p_dossier uuid, p_debut date, p_fin date)
RETURNS TABLE (uuid uuid, numero text, nature_document text, jour_emission date, client_nom text, total_ht bigint, total_tva bigint,
               total_ttc bigint, net_a_payer bigint, restant_du bigint, statut text)
LANGUAGE sql STABLE SECURITY DEFINER SET search_path = pg_catalog, public, pg_temp AS $f$
  SELECT f.uuid, f.numero, f.nature_document, f.jour_emission, f.client_nom, f.total_ht, f.total_tva, f.total_ttc, f.net_a_payer, f.restant_du, f.statut
  FROM public.dossiers_cabinet d
  JOIN public.liens_cabinet l ON l.id = d.lien_id AND l.cabinet_id = d.societe_id AND l.etat = 'actif'
  JOIN public.etablissements e ON e.societe_id = l.societe_id
  JOIN public.factures f ON f.etablissement_id = e.id AND f.numero IS NOT NULL
       AND f.jour_emission >= p_debut AND f.jour_emission <= p_fin
  WHERE d.uuid = p_dossier AND d.societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint
    AND (l.tous_les_etablissements OR EXISTS (SELECT 1 FROM public.etablissements_cabinet c WHERE c.societe_id = l.societe_id AND c.lien_id = l.id AND c.etablissement_id = e.id))
    AND EXISTS (SELECT 1 FROM public.autorisations_cabinet a WHERE a.societe_id = l.societe_id AND a.lien_id = l.id AND a.autorisation = 'factures')
    AND EXISTS (SELECT 1 FROM public.equipes_dossier q WHERE q.societe_id = d.societe_id AND q.dossier_id = d.id
                AND q.user_id = NULLIF(current_setting('piliqi.user_id', true), '')::bigint
                AND q.role IN ('signataire', 'chef_de_mission', 'collaborateur_comptable'))
$f$;

-- Lignes d'une pièce émise, pour ces deux écrans (isolation-cabinets.md:23, :31).
CREATE FUNCTION public.lignes_facture_ventes_et_achats_du_cabinet(p_dossier uuid, p_facture uuid)
RETURNS TABLE (ordre integer, reference text, description text, quantite integer, taux_tva smallint, montant_ht bigint, montant_tva bigint, montant_ttc bigint)
LANGUAGE sql STABLE SECURITY DEFINER SET search_path = pg_catalog, public, pg_temp AS $f$
  SELECT lf.ordre::integer, lf.reference, lf.description, lf.quantite, lf.taux_tva, lf.montant_ht, lf.montant_tva, lf.montant_ttc
  FROM public.dossiers_cabinet d
  JOIN public.liens_cabinet l ON l.id = d.lien_id AND l.cabinet_id = d.societe_id AND l.etat = 'actif'
  JOIN public.etablissements e ON e.societe_id = l.societe_id
  JOIN public.factures f ON f.etablissement_id = e.id AND f.uuid = p_facture AND f.numero IS NOT NULL
  JOIN public.lignes_facture lf ON lf.etablissement_id = f.etablissement_id AND lf.facture_id = f.id
  WHERE d.uuid = p_dossier AND d.societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint
    AND (l.tous_les_etablissements OR EXISTS (SELECT 1 FROM public.etablissements_cabinet c WHERE c.societe_id = l.societe_id AND c.lien_id = l.id AND c.etablissement_id = e.id))
    AND EXISTS (SELECT 1 FROM public.autorisations_cabinet a WHERE a.societe_id = l.societe_id AND a.lien_id = l.id AND a.autorisation = 'factures')
    AND (EXISTS (SELECT 1 FROM public.users u WHERE u.societe_id = d.societe_id AND u.id = NULLIF(current_setting('piliqi.user_id', true), '')::bigint AND u.role_societe = 'proprietaire')
         OR EXISTS (SELECT 1 FROM public.equipes_dossier q WHERE q.societe_id = d.societe_id AND q.dossier_id = d.id
                    AND q.user_id = NULLIF(current_setting('piliqi.user_id', true), '')::bigint
                    AND q.role IN ('signataire', 'chef_de_mission', 'collaborateur_comptable', 'assistant', 'consultation')))
  ORDER BY lf.ordre
$f$;

-- Onglet « Mission » (isolation-cabinets.md:40) : factures d'honoraires de ce client dans l'établissement de facturation
-- du dossier, société du contexte (le cabinet), pour le propriétaire, le signataire et le chef de mission ; sur
-- factures_client_idx, établissement et fiche du dossier lus une fois (sous-requêtes scalaires) : l'index rend l'ordre,
-- sans tri, par pages de 25 après la facture d'uuid p_apres (jamais un id) ; aucun autre document de cet établissement.
-- Le retard se calcule à la lecture.
CREATE FUNCTION public.factures_honoraires_de_la_mission(p_dossier uuid, p_apres uuid DEFAULT NULL)
RETURNS TABLE (uuid uuid, numero text, jour_emission date, total_ttc bigint, restant_du bigint, date_echeance date)
LANGUAGE sql STABLE SECURITY DEFINER SET search_path = pg_catalog, public, pg_temp AS $f$
  WITH d AS MATERIALIZED (
    SELECT d.etablissement_facturation_id, d.client_id FROM public.dossiers_cabinet d
    WHERE d.uuid = p_dossier AND d.societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint
      AND (EXISTS (SELECT 1 FROM public.users u WHERE u.societe_id = d.societe_id AND u.id = NULLIF(current_setting('piliqi.user_id', true), '')::bigint AND u.role_societe = 'proprietaire')
           OR EXISTS (SELECT 1 FROM public.equipes_dossier q WHERE q.societe_id = d.societe_id AND q.dossier_id = d.id
                      AND q.user_id = NULLIF(current_setting('piliqi.user_id', true), '')::bigint
                      AND q.role IN ('signataire', 'chef_de_mission')))
  ), c AS MATERIALIZED (
    SELECT coalesce(max(f.date_emission), 'infinity'::timestamptz) AS date_emission, coalesce(max(f.id), 9223372036854775807) AS id
    FROM public.factures f
    WHERE p_apres IS NOT NULL AND f.etablissement_id = (SELECT d.etablissement_facturation_id FROM d) AND f.uuid = p_apres
      AND f.client_id = (SELECT d.client_id FROM d) AND f.numero IS NOT NULL
  )
  SELECT f.uuid, f.numero, f.jour_emission, f.total_ttc, f.restant_du, f.date_echeance
  FROM public.factures f
  WHERE f.etablissement_id = (SELECT d.etablissement_facturation_id FROM d)
    AND f.client_id = (SELECT d.client_id FROM d)
    AND f.numero IS NOT NULL
    AND (f.date_emission, f.id) < ((SELECT c.date_emission FROM c), (SELECT c.id FROM c))
  ORDER BY f.date_emission DESC NULLS FIRST, f.id DESC
  LIMIT 25
$f$;
REVOKE ALL ON FUNCTION public.factures_ventes_et_achats_du_cabinet(uuid, date, date), public.factures_tenue_par_mon_cabinet(uuid, date, date),
  public.lignes_facture_ventes_et_achats_du_cabinet(uuid, uuid), public.factures_honoraires_de_la_mission(uuid, uuid) FROM PUBLIC;
GRANT EXECUTE ON FUNCTION public.factures_ventes_et_achats_du_cabinet(uuid, date, date), public.factures_tenue_par_mon_cabinet(uuid, date, date),
  public.lignes_facture_ventes_et_achats_du_cabinet(uuid, uuid), public.factures_honoraires_de_la_mission(uuid, uuid) TO piliqi_app;

-- Recherche « contient » par nom (tables-de-la-base.md:106) : fonction de la base sur l'index par trigrammes.
-- Politique du rôle des migrations USING (true) : option (a) du point ouvert 14 (conflit entre :106 et :141 ; limitée à
-- l'établissement du contexte, elle empêche l'index, LIKE n'étant pas étanche). Les politiques permissives d'un même
-- rôle s'additionnent : chaque fonction de ce rôle sur factures filtre donc elle-même société, lien et colonnes.
CREATE POLICY factures_recherche_par_nom ON factures AS PERMISSIVE FOR SELECT TO piliqi_migrations USING (true);
CREATE FUNCTION public.factures_chercher_par_nom(p_texte text) RETURNS SETOF bigint
LANGUAGE sql STABLE SECURITY DEFINER SET search_path = pg_catalog, public, pg_temp AS $f$
  WITH m AS MATERIALIZED (
    SELECT f.id FROM public.factures f
    WHERE f.etablissement_id = NULLIF(current_setting('piliqi.etablissement_id', true), '')::bigint
      AND char_length(p_texte) >= 3
      AND f.client_nom_recherche LIKE '%' || replace(replace(replace(public.sans_casse_ni_accents(p_texte), '\', '\\'), '%', '\%'), '_', '\_') || '%'
  ) SELECT id FROM m
$f$;
REVOKE ALL ON FUNCTION public.factures_chercher_par_nom(text) FROM PUBLIC;
GRANT EXECUTE ON FUNCTION public.factures_chercher_par_nom(text) TO piliqi_app;

RESET ROLE;
\echo '=== Création : toutes les instructions sont passées ==='

-- ===================================================================
-- Partie 2. Essais
-- ===================================================================
-- Outil d'essai : exécute une instruction qui doit être refusée ; l'essai échoue si elle passe.
CREATE SCHEMA essai;
GRANT USAGE ON SCHEMA essai TO PUBLIC;
CREATE FUNCTION essai.refus(p_sql text, p_nom text) RETURNS void LANGUAGE plpgsql SECURITY INVOKER AS $$
BEGIN
  BEGIN
    EXECUTE p_sql;
  EXCEPTION WHEN OTHERS THEN
    RAISE NOTICE 'REFUS ATTENDU [%] : %', p_nom, SQLERRM;
    RETURN;
  END;
  RAISE EXCEPTION 'ÉCHEC DE L''ESSAI [%] : l''instruction est passée', p_nom;
END $$;
CREATE FUNCTION essai.egal(p_obtenu bigint, p_attendu bigint, p_nom text) RETURNS void LANGUAGE plpgsql AS $$
BEGIN
  IF p_obtenu IS DISTINCT FROM p_attendu THEN RAISE EXCEPTION 'ÉCHEC DE L''ESSAI [%] : % au lieu de %', p_nom, p_obtenu, p_attendu; END IF;
  RAISE NOTICE 'OK [%] : %', p_nom, p_obtenu;
END $$;
CREATE FUNCTION essai.plan(p_sql text, p_index text, p_nom text) RETURNS void LANGUAGE plpgsql AS $$
DECLARE l text; v text := '';
BEGIN
  FOR l IN EXECUTE 'EXPLAIN (COSTS OFF) ' || p_sql LOOP v := v || l || E'\n'; END LOOP;
  IF position(p_index IN v) = 0 OR v ~ '(^|\n)\s*(->\s+)?(Incremental )?Sort(\n|$)' THEN
    RAISE EXCEPTION 'ÉCHEC DE L''ESSAI [%] : plan inattendu :%', p_nom, E'\n' || v;
  END IF;
  RAISE NOTICE 'OK [%] : % sans tri', p_nom, p_index;
END $$;
-- Outil d'essai : refus pour la raison attendue (nom de la contrainte ou texte du message).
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
-- Outil d'essai : plan qui lit chacun des index nommés, sans tri en mémoire ni parcours entier d'une table.
CREATE FUNCTION essai.plan_sans_parcours(p_sql text, p_index text[], p_nom text) RETURNS void LANGUAGE plpgsql AS $$
DECLARE l text; v text := ''; i text;
BEGIN
  FOR l IN EXECUTE 'EXPLAIN (COSTS OFF) ' || p_sql LOOP v := v || l || E'\n'; END LOOP;
  FOREACH i IN ARRAY p_index LOOP
    IF position(i IN v) = 0 THEN RAISE EXCEPTION 'ÉCHEC DE L''ESSAI [%] : % absent du plan :%', p_nom, i, E'\n' || v; END IF;
  END LOOP;
  IF v ~ '(^|\n)\s*(->\s+)?(Incremental )?Sort(\n|$)' OR position('Seq Scan' IN v) > 0 THEN
    RAISE EXCEPTION 'ÉCHEC DE L''ESSAI [%] : tri ou parcours entier :%', p_nom, E'\n' || v;
  END IF;
  RAISE NOTICE 'OK [%] : % sans tri ni parcours entier', p_nom, array_to_string(p_index, ', ');
END $$;
GRANT EXECUTE ON ALL FUNCTIONS IN SCHEMA essai TO PUBLIC;

-- Données d'essai (deux sociétés, trois établissements) posées en superutilisateur dans les squelettes
INSERT INTO societes DEFAULT VALUES; INSERT INTO societes DEFAULT VALUES;           -- 1 et 2
INSERT INTO etablissements (societe_id, code, territoire, proprietaire_vend) VALUES
  (1, 'MTR', 'metropole', false), (1, 'LYON1', 'metropole', true), (2, 'AUTRE', 'reunion', true);  -- A=1, A2=2, B=3
INSERT INTO users (societe_id, role_societe, name) VALUES
  (1, 'membre', 'Vendeur A'), (1, 'proprietaire', 'Propriétaire A'), (1, 'expert_comptable', 'Comptable déclaré'), (2, 'membre', 'Vendeur B'),
  (1, 'membre', 'Vendeur A2');  -- 1..5
-- Affectations (squelette d'etablissement/equipe-de-l-etablissement) : chaque membre dans son seul établissement
INSERT INTO affectations (societe_id, user_id, etablissement_id, role) VALUES (1, 1, 1, 'vendeur'), (2, 4, 3, 'vendeur'), (1, 5, 2, 'vendeur');
INSERT INTO clients (etablissement_id) VALUES (1), (2), (3);   -- client 1 dans A, 2 dans A2, 3 dans B
INSERT INTO clients (etablissement_id, est_comptoir) VALUES (1, true), (2, true), (3, true);   -- clients comptoir : 4 dans A, 5 dans A2, 6 dans B
SELECT essai.egal((SELECT count(*) FROM clients WHERE est_comptoir AND id = etablissement_id + 3), 3, 'fiches du client comptoir 4, 5 et 6 de A, A2 et B');
INSERT INTO produits (etablissement_id) VALUES (1), (3);
INSERT INTO services (etablissement_id) VALUES (1), (3);
INSERT INTO clotures_caisse (etablissement_id) VALUES (1), (3);
INSERT INTO devis (etablissement_id) VALUES (1);

-- Contexte : établissement A (id 1) de la société 1, vendeur 1
SET ROLE piliqi_app;
\echo '--- Sans contexte : aucune ligne lisible, aucune écriture ---'
SELECT essai.egal((SELECT count(*) FROM factures), 0, 'sans contexte, 0 facture');
SELECT essai.refus($$INSERT INTO sequences_documents (societe_id, etablissement_id, serie, annee) VALUES (1, 1, 'FAC', 2026)$$, 'écriture sans contexte');

SELECT set_config('piliqi.societe_id', '1', false), set_config('piliqi.etablissement_id', '1', false),
       set_config('piliqi.etablissements_lisibles', '1', false), set_config('piliqi.etablissements_ecriture', '1', false);

\echo '--- Séries et numéros ---'
INSERT INTO sequences_documents (societe_id, etablissement_id, serie, annee) VALUES (1, 1, 'FAC', 2026), (1, 1, 'TK', 2026), (1, 1, 'RAC', 2026);
SELECT essai.refus($$INSERT INTO sequences_documents (societe_id, etablissement_id, serie, annee) VALUES (1, 1, 'FAC', 2026)$$, 'série en double');
SELECT essai.refus($$INSERT INTO sequences_documents (societe_id, etablissement_id, serie, annee) VALUES (1, 3, 'FAC', 2026)$$, 'série dans un autre établissement (B)');
SELECT essai.refus($$INSERT INTO sequences_documents (societe_id, etablissement_id, serie, annee) VALUES (1, 2, 'FAC', 2026)$$, 'série dans A2, hors des établissements d''écriture');
SELECT essai.refus($$INSERT INTO sequences_documents (societe_id, etablissement_id, serie, annee) VALUES (1, 1, 'fac', 2026)$$, 'série en minuscules');
INSERT INTO sequences_documents (societe_id, etablissement_id, serie, annee) VALUES (1, 1, 'LP', NULL);
SELECT essai.refus($$INSERT INTO sequences_documents (societe_id, etablissement_id, serie, annee) VALUES (1, 1, 'LP', NULL)$$, 'série sans année en double (NULLS NOT DISTINCT)');
BEGIN;
SELECT prochain_numero FROM sequences_documents WHERE etablissement_id = 1 AND serie = 'FAC' AND annee = 2026 FOR UPDATE;
UPDATE sequences_documents SET prochain_numero = prochain_numero + 1, updated_at = now() WHERE etablissement_id = 1 AND serie = 'FAC' AND annee = 2026;
COMMIT;
SELECT essai.refus($$UPDATE sequences_documents SET prochain_numero = prochain_numero + 2 WHERE etablissement_id = 1 AND serie = 'FAC'$$, 'saut de numéro');
SELECT essai.refus($$UPDATE sequences_documents SET prochain_numero = 1 WHERE etablissement_id = 1 AND serie = 'FAC'$$, 'retour de numéro');
SELECT essai.refus($$DELETE FROM sequences_documents WHERE etablissement_id = 1 AND serie = 'TK'$$, 'suppression d''une série (pas de droit)');

\echo '--- Factures : brouillon, lignes, émission ---'
INSERT INTO factures (societe_id, etablissement_id, nature_document, type_client, client_id, cree_par, cree_par_nom, client_nom, client_adresse, client_code_postal, client_ville)
VALUES (1, 1, 'facture', 'professionnel', 1, 1, 'Vendeur A', 'Société Cliente Été', '1 rue des Essais', '69001', 'Lyon');   -- facture 1
INSERT INTO lignes_facture (societe_id, etablissement_id, facture_id, ordre, nature, service_id, description, quantite, prix_unitaire_ttc, prix_unitaire_ht_millioniemes, taux_tva, taux_tva_du_prix, territoire_tva, montant_ttc, montant_tva, montant_ht, chiffre_affaires_ht)
VALUES (1, 1, 1, 1, 'service', 1, 'Conseil', 1, 12000, 100000000, 2000, 2000, 'metropole', 12000, 2000, 10000, 10000);
INSERT INTO lignes_facture (societe_id, etablissement_id, facture_id, ordre, nature, description, quantite, territoire_tva, montant_ttc, montant_tva, montant_ht, chiffre_affaires_ht, reference_piece_debours)
VALUES (1, 1, 1, 2, 'debours', 'Carte grise', 1, 'metropole', 2976, 0, 2976, 0, 'Reçu préfecture 42');
SELECT essai.refus($$INSERT INTO lignes_facture (societe_id, etablissement_id, facture_id, ordre, nature, description, quantite, territoire_tva, montant_ttc, montant_tva, montant_ht, chiffre_affaires_ht) VALUES (1, 1, 1, 3, 'debours', 'Sans pièce', 1, 'metropole', 100, 0, 100, 0)$$, 'débours sans pièce');
SELECT essai.refus($$INSERT INTO lignes_facture (societe_id, etablissement_id, facture_id, ordre, nature, service_id, description, quantite, territoire_tva, montant_ttc, montant_tva, montant_ht, chiffre_affaires_ht) VALUES (1, 1, 1, 3, 'service', 2, 'Service de B', 1, 'metropole', 100, 17, 83, 83)$$, 'ligne vers un service de B (clé composée)');
SELECT essai.refus($$INSERT INTO lignes_facture (societe_id, etablissement_id, facture_id, ordre, nature, service_id, description, quantite, territoire_tva, montant_ttc, montant_tva, montant_ht, chiffre_affaires_ht) VALUES (1, 1, 1, 3, 'service', 1, 'Faux total', 1, 'metropole', 100, 17, 80, 80)$$, 'TTC différent de HT + TVA');
SELECT essai.refus($$INSERT INTO lignes_facture (societe_id, etablissement_id, facture_id, ordre, nature, produit_id, description, quantite, territoire_tva, regime_tva, prix_achat_objet, base_marge, montant_ttc, montant_tva, montant_ht, part_hors_marge, chiffre_affaires_ht) VALUES (1, 1, 1, 3, 'bien', 1, 'Objet', 2, 'metropole', 'marge', 12000, 6000, 18000, 1000, 5000, 12000, 17000)$$, 'ligne sur la marge à quantité 2');
INSERT INTO lignes_facture (societe_id, etablissement_id, facture_id, ordre, nature, produit_id, description, quantite, territoire_tva, taux_tva, regime_tva, prix_achat_objet, base_marge, montant_ttc, montant_tva, montant_ht, part_hors_marge, chiffre_affaires_ht)
VALUES (1, 1, 1, 3, 'bien', 1, 'Objet d''occasion', 1, 'metropole', 2000, 'marge', 12000, 6000, 18000, 1000, 5000, 12000, 17000);
UPDATE factures SET total_ht = 10000, total_tva = 2000, total_ttc_marge = 18000, total_ttc = 30000, total_debours = 2976, net_a_payer = 32976, restant_du = 32976 WHERE id = 1;
SELECT essai.refus($$UPDATE factures SET net_a_payer = 30000, restant_du = 30000 WHERE id = 1$$, 'net à payer faux');
-- émission refusée : propriétaire qui n'a pas coché « Je vends moi-même ici » dans A
SELECT essai.refus($$UPDATE factures SET cree_par = 2, cree_par_nom = 'Propriétaire A', numero = 'FAC-MTR-2026-000001', statut = 'emise', date_emission = now(), jour_emission = (now() AT TIME ZONE 'Europe/Paris')::date, categorie_operation = 'prestation_de_services', date_echeance = (now() AT TIME ZONE 'Europe/Paris')::date + 30, emetteur_denomination = 'Société A', emetteur_siren = '123456789', etablissement_siret = '12345678900011' WHERE id = 1$$, 'propriétaire sans « Je vends moi-même ici »');
SELECT essai.refus_motif($$UPDATE factures SET cree_par = 3, cree_par_nom = 'Comptable', numero = 'FAC-MTR-2026-000001', statut = 'emise', date_emission = now(), jour_emission = (now() AT TIME ZONE 'Europe/Paris')::date, categorie_operation = 'prestation_de_services', date_echeance = (now() AT TIME ZONE 'Europe/Paris')::date + 30, emetteur_denomination = 'Société A', emetteur_siren = '123456789', etablissement_siret = '12345678900011' WHERE id = 1$$, 'n''écrit jamais dans un établissement', 'expert-comptable déclaré qui vend (garde de l''auteur, la première)');
RESET ROLE;
BEGIN;
ALTER TABLE factures DISABLE TRIGGER factures_auteur;
SET LOCAL ROLE piliqi_app;
SELECT essai.refus_motif($$UPDATE factures SET cree_par = 3, cree_par_nom = 'Comptable', numero = 'FAC-MTR-2026-000001', statut = 'emise', date_emission = now(), jour_emission = (now() AT TIME ZONE 'Europe/Paris')::date, categorie_operation = 'prestation_de_services', date_echeance = (now() AT TIME ZONE 'Europe/Paris')::date + 30, emetteur_denomination = 'Société A', emetteur_siren = '123456789', etablissement_siret = '12345678900011' WHERE id = 1$$, 'ne vend jamais', 'expert-comptable déclaré qui vend : factures_garde_emission le refuse aussi, seule (garde de l''auteur ôtée)');
ROLLBACK;
SET ROLE piliqi_app;
SELECT essai.refus($$UPDATE factures SET numero = 'FAC-MTR-2026-000001', statut = 'emise', date_emission = now(), jour_emission = (now() AT TIME ZONE 'Europe/Paris')::date + 1, categorie_operation = 'prestation_de_services', date_echeance = (now() AT TIME ZONE 'Europe/Paris')::date + 30, emetteur_denomination = 'Société A', emetteur_siren = '123456789', etablissement_siret = '12345678900011' WHERE id = 1$$, 'jour d''émission hors du calendrier de l''établissement');
SELECT essai.refus($$UPDATE factures SET numero = 'FAC-MTR-2026-000001', statut = 'emise', date_emission = now(), jour_emission = (now() AT TIME ZONE 'Europe/Paris')::date, categorie_operation = 'prestation_de_services', emetteur_denomination = 'Société A', emetteur_siren = '123456789', etablissement_siret = '12345678900011' WHERE id = 1$$, 'facture à un professionnel sans échéance');
SELECT essai.refus($$UPDATE factures SET numero = 'TK-MTR-2026-000001', statut = 'emise', date_emission = now(), jour_emission = (now() AT TIME ZONE 'Europe/Paris')::date, categorie_operation = 'prestation_de_services', date_echeance = (now() AT TIME ZONE 'Europe/Paris')::date + 30, emetteur_denomination = 'Société A', emetteur_siren = '123456789', etablissement_siret = '12345678900011' WHERE id = 1$$, 'série TK sur une facture');
UPDATE factures SET numero = 'FAC-MTR-2026-000001', statut = 'emise', date_emission = now(), jour_emission = (now() AT TIME ZONE 'Europe/Paris')::date,
  categorie_operation = 'les_deux', date_echeance = (now() AT TIME ZONE 'Europe/Paris')::date + 30,
  emetteur_denomination = 'Société A', emetteur_siren = '123456789', etablissement_siret = '12345678900011' WHERE id = 1;
\echo '--- Document émis : figé, sauf règlement, clôture, transmission ---'
SELECT essai.refus($$UPDATE factures SET notes = 'changement' WHERE id = 1$$, 'note changée après émission');
SELECT essai.refus($$UPDATE factures SET client_nom = 'Autre' WHERE id = 1$$, 'client changé après émission');
WITH m AS (DELETE FROM factures WHERE id = 1 RETURNING 1) SELECT essai.egal((SELECT count(*) FROM m), 0, 'suppression d''une facture émise : aucune ligne (politique et déclencheur)');
SELECT essai.refus($$UPDATE lignes_facture SET description = 'Autre' WHERE facture_id = 1 AND ordre = 1$$, 'ligne changée après émission');
SELECT essai.refus($$DELETE FROM lignes_facture WHERE facture_id = 1 AND ordre = 1$$, 'ligne supprimée après émission');
SELECT essai.refus($$INSERT INTO lignes_facture (societe_id, etablissement_id, facture_id, ordre, nature, service_id, description, quantite, territoire_tva, montant_ttc, montant_tva, montant_ht, chiffre_affaires_ht) VALUES (1, 1, 1, 9, 'service', 1, 'Ajout', 1, 'metropole', 100, 17, 83, 83)$$, 'ligne ajoutée après émission');
UPDATE factures SET total_paye = 10000, restant_du = 22976, statut = 'partiellement_payee', updated_at = now() WHERE id = 1;
SELECT essai.refus($$UPDATE factures SET total_paye = 32976, restant_du = 0, statut = 'partiellement_payee' WHERE id = 1$$, 'statut incohérent avec le restant dû');
UPDATE factures SET etat_transmission = 'deposee' WHERE id = 1;
UPDATE factures SET cloture_caisse_id = 1 WHERE id = 1;
SELECT essai.refus($$UPDATE factures SET cloture_caisse_id = NULL WHERE id = 1$$, 'clôture retirée');
SELECT essai.refus($$UPDATE factures SET cloture_caisse_id = 2 WHERE id = 1$$, 'clôture changée');
\echo '--- Brouillon supprimable, ticket, transformation, bordereau, visa ---'
INSERT INTO factures (societe_id, etablissement_id, nature_document, type_client, client_id, cree_par, cree_par_nom) VALUES (1, 1, 'ticket', 'particulier', 4, 1, 'Vendeur A');  -- 2
DELETE FROM factures WHERE id = 2;
INSERT INTO factures (societe_id, etablissement_id, nature_document, type_client, client_id, cree_par, cree_par_nom, total_ht, total_tva, total_ttc, net_a_payer, restant_du)
VALUES (1, 1, 'ticket', 'particulier', 4, 1, 'Vendeur A', 100000, 20000, 120000, 120000, 120000);  -- 3
INSERT INTO lignes_facture (societe_id, etablissement_id, facture_id, ordre, nature, produit_id, description, quantite, taux_tva, territoire_tva, montant_ttc, montant_tva, montant_ht, chiffre_affaires_ht, cout_sortie)
VALUES (1, 1, 3, 1, 'bien', 1, 'Montre', 1, 2000, 'metropole', 120000, 20000, 100000, 100000, 60000);
SELECT essai.refus_motif($$UPDATE factures SET numero = 'TK-MTR-2026-000001', statut = 'payee', total_paye = 120000, restant_du = 0, date_emission = now(), jour_emission = (now() AT TIME ZONE 'Europe/Paris')::date, categorie_operation = 'livraison_de_biens', emetteur_denomination = 'Société A', emetteur_siren = '123456789', etablissement_siret = '12345678900011' WHERE id = 3$$, 'factures_client_d_une_facture', 'ticket émis sans le nom copié de sa fiche');
UPDATE factures SET client_nom = 'Client comptoir', numero = 'TK-MTR-2026-000001', statut = 'payee', total_paye = 120000, restant_du = 0, date_emission = now(), jour_emission = (now() AT TIME ZONE 'Europe/Paris')::date,
  categorie_operation = 'livraison_de_biens', emetteur_denomination = 'Société A', emetteur_siren = '123456789', etablissement_siret = '12345678900011' WHERE id = 3;
INSERT INTO factures (societe_id, etablissement_id, nature_document, type_client, client_id, ticket_transforme_id, cree_par, cree_par_nom, client_nom) VALUES (1, 1, 'facture', 'particulier', 1, 3, 1, 'Vendeur A', 'Client');  -- 4
SELECT essai.refus($$INSERT INTO factures (societe_id, etablissement_id, nature_document, type_client, client_id, ticket_transforme_id, cree_par, cree_par_nom) VALUES (1, 1, 'facture', 'particulier', 1, 3, 1, 'Vendeur A')$$, 'deuxième facture du même ticket');
DELETE FROM factures WHERE id = 4;
SELECT essai.refus_motif($$INSERT INTO factures (societe_id, etablissement_id, nature_document, type_client, cree_par, cree_par_nom) VALUES (1, 1, 'ticket', 'particulier', 1, 'Vendeur A')$$, 'factures_client_requis', 'ticket sans fiche : le client comptoir est une fiche (catalogue.md:61)');
INSERT INTO bordereaux_detaxe (societe_id, etablissement_id, numero, total_ttc, premier_ticket_le, dernier_ticket_le, visa_au_plus_tard_le, note_par, note_par_nom)
VALUES (1, 1, 'BDX-1', 120000, (now() AT TIME ZONE 'Europe/Paris')::date, (now() AT TIME ZONE 'Europe/Paris')::date,
        (date_trunc('month', (now() AT TIME ZONE 'Europe/Paris')::date::timestamp) + interval '4 months' - interval '1 day')::date, 1, 'Vendeur A');  -- bordereau 1
SELECT essai.refus($$INSERT INTO bordereaux_detaxe (societe_id, etablissement_id, numero, total_ttc, premier_ticket_le, dernier_ticket_le, visa_au_plus_tard_le, note_par, note_par_nom) VALUES (1, 1, 'BDX-2', 100, '2026-12-01', '2026-12-05', '2027-03-31', 1, 'V')$$, 'bordereau sur plus de trois jours');
SELECT essai.refus($$INSERT INTO bordereaux_detaxe (societe_id, etablissement_id, numero, total_ttc, premier_ticket_le, dernier_ticket_le, visa_au_plus_tard_le, note_par, note_par_nom) VALUES (1, 1, 'BDX-1', 100, '2026-12-01', '2026-12-01', '2027-03-31', 1, 'V')$$, 'numéro de bordereau en double');
SELECT essai.refus($$INSERT INTO bordereaux_detaxe (societe_id, etablissement_id, numero, total_ttc, premier_ticket_le, dernier_ticket_le, visa_au_plus_tard_le, note_par, note_par_nom) VALUES (1, 1, 'BDX-3', 100, '2026-12-01', '2026-12-01', '2027-04-30', 1, 'V')$$, 'délai du visa faux');
SELECT essai.refus($$INSERT INTO bordereaux_detaxe (societe_id, etablissement_id, numero, total_ttc, premier_ticket_le, dernier_ticket_le, visa_au_plus_tard_le, note_par, note_par_nom) VALUES (1, 1, 'BDX-4', 100, '2026-12-01', '2026-12-01', '2027-03-31', 3, 'Comptable')$$, 'bordereau noté par l''expert-comptable déclaré');
INSERT INTO tickets_bordereau_detaxe (societe_id, etablissement_id, bordereau_detaxe_id, facture_id) VALUES (1, 1, (SELECT id FROM bordereaux_detaxe WHERE numero = 'BDX-1'), 3);
SELECT essai.refus($$INSERT INTO tickets_bordereau_detaxe (societe_id, etablissement_id, bordereau_detaxe_id, facture_id) VALUES (1, 1, (SELECT id FROM bordereaux_detaxe WHERE numero = 'BDX-1'), 1)$$, 'une facture dans un bordereau (pas un ticket)');
SELECT essai.refus($$UPDATE bordereaux_detaxe SET total_ttc = 1 WHERE numero = 'BDX-1'$$, 'bordereau modifié (ajout seul)');
SELECT essai.refus($$DELETE FROM bordereaux_detaxe WHERE numero = 'BDX-1'$$, 'bordereau supprimé (ajout seul)');
SELECT essai.refus($$INSERT INTO visas_detaxe (societe_id, etablissement_id, bordereau_detaxe_id, date_visa, note_par, note_par_nom) VALUES (1, 1, (SELECT id FROM bordereaux_detaxe WHERE numero = 'BDX-1'), (now() AT TIME ZONE 'Europe/Paris')::date + 1, 1, 'Vendeur A')$$, 'visa à une date à venir');
INSERT INTO visas_detaxe (societe_id, etablissement_id, bordereau_detaxe_id, date_visa, note_par, note_par_nom) VALUES (1, 1, (SELECT id FROM bordereaux_detaxe WHERE numero = 'BDX-1'), (now() AT TIME ZONE 'Europe/Paris')::date, 1, 'Vendeur A');
SELECT essai.refus($$INSERT INTO visas_detaxe (societe_id, etablissement_id, bordereau_detaxe_id, date_visa, note_par, note_par_nom) VALUES (1, 1, (SELECT id FROM bordereaux_detaxe WHERE numero = 'BDX-1'), (now() AT TIME ZONE 'Europe/Paris')::date, 1, 'Vendeur A')$$, 'deuxième visa du bordereau');
INSERT INTO bordereaux_detaxe (societe_id, etablissement_id, numero, total_ttc, premier_ticket_le, dernier_ticket_le, visa_au_plus_tard_le, note_par, note_par_nom)
VALUES (1, 1, 'BDX-5', 120000, (now() AT TIME ZONE 'Europe/Paris')::date, (now() AT TIME ZONE 'Europe/Paris')::date,
        (date_trunc('month', (now() AT TIME ZONE 'Europe/Paris')::date::timestamp) + interval '4 months' - interval '1 day')::date, 1, 'Vendeur A');  -- bordereau 2
SELECT essai.refus($$INSERT INTO tickets_bordereau_detaxe (societe_id, etablissement_id, bordereau_detaxe_id, facture_id) VALUES (1, 1, (SELECT id FROM bordereaux_detaxe WHERE numero = 'BDX-5'), 3)$$, 'ticket dans deux bordereaux non annulés');
INSERT INTO annulations_bordereau_detaxe (societe_id, etablissement_id, bordereau_detaxe_id, date_annulation, numero_nouveau_bordereau, annulee_par, annulee_par_nom)
VALUES (1, 1, (SELECT id FROM bordereaux_detaxe WHERE numero = 'BDX-1'), (now() AT TIME ZONE 'Europe/Paris')::date, 'BDX-5', 1, 'Vendeur A');
INSERT INTO tickets_bordereau_detaxe (societe_id, etablissement_id, bordereau_detaxe_id, facture_id) VALUES (1, 1, (SELECT id FROM bordereaux_detaxe WHERE numero = 'BDX-5'), 3);
INSERT INTO annulations_bordereau_detaxe (societe_id, etablissement_id, bordereau_detaxe_id, date_annulation, annulee_par, annulee_par_nom) VALUES (1, 1, (SELECT id FROM bordereaux_detaxe WHERE numero = 'BDX-5'), (now() AT TIME ZONE 'Europe/Paris')::date, 1, 'Vendeur A');
SELECT essai.refus($$INSERT INTO visas_detaxe (societe_id, etablissement_id, bordereau_detaxe_id, date_visa, note_par, note_par_nom) VALUES (1, 1, (SELECT id FROM bordereaux_detaxe WHERE numero = 'BDX-5'), (now() AT TIME ZONE 'Europe/Paris')::date, 1, 'Vendeur A')$$, 'visa d''un bordereau annulé');
SELECT essai.refus($$UPDATE factures SET cloture_caisse_id = 2 WHERE id = 3$$, 'ticket rattaché à une clôture de B (clé composée)');
\echo '--- Preuves d''opération ---'
SELECT essai.refus($$INSERT INTO preuves_operation (societe_id, etablissement_id, facture_id, type, reference, date_document, emetteur, note_par, note_par_nom) VALUES (1, 1, 1, 'mrn', '26FR0001', '2026-12-01', ' ', 1, 'Vendeur A')$$, 'preuve sans « Établie par »');
SELECT essai.refus($$INSERT INTO preuves_operation (societe_id, etablissement_id, facture_id, type, reference, date_document, emetteur, note_par, note_par_nom) VALUES (1, 1, 1, 'mrn', '26FR0001', (now() AT TIME ZONE 'Europe/Paris')::date + 2, 'Douane', 1, 'Vendeur A')$$, 'preuve datée de demain');
SELECT essai.refus($$INSERT INTO preuves_operation (societe_id, etablissement_id, facture_id, type, reference, date_document, emetteur, note_par, note_par_nom) VALUES (1, 1, 1, 'photo', '26FR0001', '2026-12-01', 'Douane', 1, 'Vendeur A')$$, 'type de preuve hors liste');
INSERT INTO preuves_operation (societe_id, etablissement_id, facture_id, type, reference, date_document, emetteur, note_par, note_par_nom) VALUES (1, 1, 1, 'mrn', '26FR0001', '2026-12-01', 'Douane', 1, 'Vendeur A');
INSERT INTO annulations_preuve_operation (societe_id, etablissement_id, preuve_operation_id, motif, annulee_par, annulee_par_nom) VALUES (1, 1, (SELECT id FROM preuves_operation WHERE reference = '26FR0001'), 'Référence mal saisie', 1, 'Vendeur A');
SELECT essai.refus($$INSERT INTO annulations_preuve_operation (societe_id, etablissement_id, preuve_operation_id, motif, annulee_par, annulee_par_nom) VALUES (1, 1, (SELECT id FROM preuves_operation WHERE reference = '26FR0001'), 'Encore', 1, 'Vendeur A')$$, 'deuxième annulation de la preuve');
SELECT essai.refus($$INSERT INTO annulations_preuve_operation (societe_id, etablissement_id, preuve_operation_id, motif, annulee_par, annulee_par_nom) VALUES (1, 1, 1, '  ', 1, 'Vendeur A')$$, 'annulation sans motif');
SELECT essai.refus($$UPDATE preuves_operation SET reference = 'X' WHERE reference = '26FR0001'$$, 'preuve modifiée (pas de droit)');
\echo '--- Tables de totaux : écriture par addition, sans ligne supprimée ---'
INSERT INTO totaux_ventes_jour AS t (societe_id, etablissement_id, jour, vendeur_id, ht_net, ttc_net, nombre_factures, ht_professionnels, ht_services, ht_articles)
VALUES (1, 1, (now() AT TIME ZONE 'Europe/Paris')::date, 1, 27000, 30000, 1, 27000, 10000, 17000)
ON CONFLICT (etablissement_id, jour, vendeur_id) DO UPDATE SET ht_net = t.ht_net + EXCLUDED.ht_net, ttc_net = t.ttc_net + EXCLUDED.ttc_net, nombre_factures = t.nombre_factures + EXCLUDED.nombre_factures,
  ht_professionnels = t.ht_professionnels + EXCLUDED.ht_professionnels, ht_services = t.ht_services + EXCLUDED.ht_services, ht_articles = t.ht_articles + EXCLUDED.ht_articles, updated_at = now();
INSERT INTO totaux_ventes_jour AS t (societe_id, etablissement_id, jour, vendeur_id, ht_net, ttc_net, nombre_tickets, ht_particuliers, ht_articles, ht_articles_suivis, cout_sortie_articles_suivis)
VALUES (1, 1, (now() AT TIME ZONE 'Europe/Paris')::date, 1, 100000, 120000, 1, 100000, 100000, 100000, 60000)
ON CONFLICT (etablissement_id, jour, vendeur_id) DO UPDATE SET ht_net = t.ht_net + EXCLUDED.ht_net, ttc_net = t.ttc_net + EXCLUDED.ttc_net, nombre_tickets = t.nombre_tickets + EXCLUDED.nombre_tickets,
  ht_particuliers = t.ht_particuliers + EXCLUDED.ht_particuliers, ht_articles = t.ht_articles + EXCLUDED.ht_articles, ht_articles_suivis = t.ht_articles_suivis + EXCLUDED.ht_articles_suivis,
  cout_sortie_articles_suivis = t.cout_sortie_articles_suivis + EXCLUDED.cout_sortie_articles_suivis, updated_at = now();
SELECT essai.egal((SELECT ht_net FROM totaux_ventes_jour WHERE etablissement_id = 1), 127000, 'ventes du jour additionnées');
SELECT essai.egal((SELECT count(*) FROM factures WHERE id = 3 AND client_id = 4 AND client_nom = 'Client comptoir' AND numero IS NOT NULL), 1, 'ticket émis du client comptoir : sa fiche et « Client comptoir »');
INSERT INTO totaux_ventes_taux_jour AS t (societe_id, etablissement_id, jour, territoire, taux_tva, nature, pays, type_oss, base_ht, tva)
VALUES (1, 1, '2026-12-22', 'union_europeenne', 2100, 'oss', 'BE', 'biens', 1000, 210)
ON CONFLICT (etablissement_id, jour, territoire, taux_tva, nature, pays, type_oss, trimestre_corrige) DO UPDATE SET base_ht = t.base_ht + EXCLUDED.base_ht, tva = t.tva + EXCLUDED.tva;
INSERT INTO totaux_ventes_taux_jour AS t (societe_id, etablissement_id, jour, territoire, taux_tva, nature, pays, type_oss, base_ht, tva)
VALUES (1, 1, '2026-12-22', 'union_europeenne', 2100, 'oss', 'BE', 'biens', 1000, 210)
ON CONFLICT (etablissement_id, jour, territoire, taux_tva, nature, pays, type_oss, trimestre_corrige) DO UPDATE SET base_ht = t.base_ht + EXCLUDED.base_ht, tva = t.tva + EXCLUDED.tva;
SELECT essai.egal((SELECT count(*) FROM totaux_ventes_taux_jour), 1, 'une seule ligne OSS malgré les vides (NULLS NOT DISTINCT)');
SELECT essai.egal((SELECT base_ht FROM totaux_ventes_taux_jour), 2000, 'base OSS additionnée');
SELECT essai.refus($$INSERT INTO totaux_ventes_taux_jour (societe_id, etablissement_id, jour, territoire, taux_tva, nature, base_ht, tva) VALUES (1, 1, '2026-12-22', 'metropole', 2000, 'oss', 100, 20)$$, 'ligne OSS sans pays');
SELECT essai.refus($$INSERT INTO totaux_ventes_taux_jour (societe_id, etablissement_id, jour, territoire, taux_tva, nature, ttc_marge) VALUES (1, 1, '2026-12-22', 'metropole', 2000, 'biens', 100)$$, 'montant de marge hors nature marge');
INSERT INTO totaux_ventes_taux_jour (societe_id, etablissement_id, jour, territoire, taux_tva, nature, base_ht, tva, ttc_marge, base_marge, ht_marge, hors_marge, nombre_objets)
VALUES (1, 1, '2026-12-22', 'metropole', 2000, 'marge', 6000, 1000, 18000, 6000, 5000, 12000, 1);
INSERT INTO totaux_produits_jour (societe_id, etablissement_id, jour, produit_id, quantite, ht, cout_sortie) VALUES (1, 1, '2026-12-22', 1, 1, 100000, 60000);
INSERT INTO totaux_produits_jour AS t (societe_id, etablissement_id, jour, produit_id, quantite, ht, cout_sortie) VALUES (1, 1, '2026-12-22', 1, 2, 50000, 30000)
ON CONFLICT (etablissement_id, jour, produit_id) DO UPDATE SET quantite = t.quantite + EXCLUDED.quantite, ht = t.ht + EXCLUDED.ht, cout_sortie = t.cout_sortie + EXCLUDED.cout_sortie, updated_at = now();
SELECT essai.egal((SELECT quantite FROM totaux_produits_jour WHERE etablissement_id = 1 AND produit_id = 1 AND jour = '2026-12-22'), 3, 'ventes d''un produit additionnées');
SELECT essai.refus($$INSERT INTO totaux_produits_jour (societe_id, etablissement_id, jour, produit_id, quantite, ht) VALUES (1, 1, '2026-12-22', 2, 1, 100)$$, 'totaux d''un produit de B (clé composée)');
SELECT essai.refus($$DELETE FROM totaux_produits_jour WHERE etablissement_id = 1$$, 'suppression d''un total de produit (pas de droit)');
INSERT INTO totaux_clients_jour (societe_id, etablissement_id, jour, client_id, ht_net) VALUES (1, 1, '2026-12-22', 1, 27000);
SELECT essai.refus($$INSERT INTO totaux_clients_jour (societe_id, etablissement_id, jour, client_id, ht_net) VALUES (1, 1, '2026-12-22', 3, 100)$$, 'totaux d''un client de B (clé composée)');
SELECT essai.refus($$DELETE FROM totaux_ventes_jour WHERE etablissement_id = 1$$, 'suppression d''une ligne de totaux (pas de droit)');
UPDATE totaux_clients_jour SET ht_net = 0, updated_at = now() WHERE etablissement_id = 1 AND client_id = 1;  -- réparation de la nuit : remise à zéro
\echo '--- Compte des factures : table de societe/fonctions-et-options, aucun déclencheur de cette partie ---'
SELECT essai.egal((SELECT count(*) FROM pg_trigger WHERE tgrelid = 'public.factures'::regclass AND NOT tgisinternal AND tgname LIKE '%compt%'), 0, 'aucun déclencheur de factures n''écrit le compte des factures');
SELECT essai.egal((SELECT count(*) FROM pg_class WHERE relname = 'totaux_factures_jour'), 0, 'totaux_factures_jour n''est pas créée par cette partie');
SELECT essai.refus($$SELECT * FROM statistiques_documents_par_jour('2026-01-01', '2026-12-31')$$, 'statistiques de l''éditeur appelées par PILIQI');
RESET ROLE;

\echo '--- Isolation : B ne voit rien de A, A2 ne voit rien de A ---'
SET ROLE piliqi_app;
SELECT set_config('piliqi.societe_id', '2', false), set_config('piliqi.etablissement_id', '3', false),
       set_config('piliqi.etablissements_lisibles', '3', false), set_config('piliqi.etablissements_ecriture', '3', false);
SELECT essai.egal((SELECT count(*) FROM factures), 0, 'B : aucune facture de A');
SELECT essai.egal((SELECT count(*) FROM lignes_facture), 0, 'B : aucune ligne de A');
SELECT essai.egal((SELECT count(*) FROM sequences_documents), 0, 'B : aucune série de A');
SELECT essai.egal((SELECT count(*) FROM preuves_operation) + (SELECT count(*) FROM bordereaux_detaxe) + (SELECT count(*) FROM visas_detaxe), 0, 'B : aucune preuve ni détaxe de A');
SELECT essai.egal((SELECT count(*) FROM totaux_ventes_jour) + (SELECT count(*) FROM totaux_ventes_taux_jour) + (SELECT count(*) FROM totaux_produits_jour) + (SELECT count(*) FROM totaux_clients_jour), 0, 'B : aucun total de A');
SELECT essai.refus_motif($$INSERT INTO factures (societe_id, etablissement_id, nature_document, type_client, client_id, cree_par, cree_par_nom) VALUES (1, 1, 'ticket', 'particulier', 4, 1, 'X')$$, 'n''écrit pas dans cet établissement', 'B écrit une facture dans A : la garde de l''auteur refuse d''abord (compte d''une autre société invisible)');
-- Les déclencheurs BEFORE passent avant la vérification de la sécurité des lignes : celle-ci s'essaie, seule, garde ôtée.
RESET ROLE;
BEGIN;
ALTER TABLE factures DISABLE TRIGGER factures_auteur;
SET LOCAL ROLE piliqi_app;
SELECT essai.refus_motif($$INSERT INTO factures (societe_id, etablissement_id, nature_document, type_client, client_id, cree_par, cree_par_nom) VALUES (1, 1, 'ticket', 'particulier', 4, 1, 'X')$$, 'row-level security', 'B écrit une facture dans A : la sécurité des lignes refuse aussi, seule (garde de l''auteur ôtée)');
ROLLBACK;
SET ROLE piliqi_app;
SELECT essai.refus_motif($$INSERT INTO factures (societe_id, etablissement_id, nature_document, type_client, client_id, cree_par, cree_par_nom) VALUES (2, 3, 'ticket', 'particulier', 6, 1, 'X')$$, 'n''écrit pas dans cet établissement', 'B prend un vendeur de A (garde de l''auteur ; la clé (societe_id, cree_par))');
SELECT essai.refus_motif($$INSERT INTO factures (societe_id, etablissement_id, nature_document, type_client, client_id, cree_par, cree_par_nom) VALUES (2, 3, 'ticket', 'particulier', 4, 4, 'X')$$, 'factures_client_fk', 'B prend le client comptoir de A (clé (etablissement_id, client_id))');
WITH m AS (UPDATE factures SET notes = 'x' WHERE id = 1 RETURNING 1) SELECT essai.egal((SELECT count(*) FROM m), 0, 'B ne modifie aucune facture de A');
SELECT set_config('piliqi.societe_id', '1', false), set_config('piliqi.etablissement_id', '2', false),
       set_config('piliqi.etablissements_lisibles', '2', false), set_config('piliqi.etablissements_ecriture', '2', false);
SELECT essai.egal((SELECT count(*) FROM factures), 0, 'A2 : aucune facture de A (même société)');
SELECT essai.refus_motif($$INSERT INTO factures (societe_id, etablissement_id, nature_document, type_client, client_id, cree_par, cree_par_nom) VALUES (1, 2, 'facture', 'particulier', 1, 5, 'Vendeur A2')$$, 'factures_client_fk', 'A2 vise un client de A (clé composée ; auteur : le vendeur de A2)');
-- Lecture permise sur plusieurs établissements (propriétaire : A et A2 lisibles, écriture dans A2 seulement)
SELECT set_config('piliqi.etablissements_lisibles', '1,2', false);
SELECT essai.egal((SELECT count(*) FROM factures), 2, 'lecture de A et A2 par qui les voit');
WITH m AS (UPDATE factures SET etat_transmission = 'transmise' WHERE id = 1 RETURNING 1) SELECT essai.egal((SELECT count(*) FROM m), 0, 'lecture seule dans A : aucune écriture');
RESET ROLE;
SELECT essai.refus($$DELETE FROM factures WHERE id = 1$$, 'suppression d''une facture émise hors de la sécurité des lignes (déclencheur)');

\echo '--- Contrôle (rôle de la vérification de la nuit) : lit tout, n''écrit rien ---'
SET ROLE piliqi_controle;
SELECT essai.egal((SELECT count(*) FROM factures), 2, 'contrôle : lit toutes les factures');
SELECT essai.refus($$UPDATE totaux_ventes_jour SET ht_net = 0$$, 'contrôle : n''écrit rien');
RESET ROLE;

\echo '--- Statistiques de l''éditeur (fonction de la base) ---'
SET ROLE piliqi_migrations;
SELECT * FROM statistiques_documents_par_jour(((now() AT TIME ZONE 'Europe/Paris')::date - 1), ((now() AT TIME ZONE 'Europe/Paris')::date + 1));
RESET ROLE;

\echo '--- Dates de l''opération, retenue de garantie payée, ticket à un professionnel, vente sans fiche nominative ---'
SET ROLE piliqi_app;
SELECT set_config('piliqi.societe_id', '1', false), set_config('piliqi.etablissement_id', '1', false),
       set_config('piliqi.etablissements_lisibles', '1', false), set_config('piliqi.etablissements_ecriture', '1', false);
-- La donnée d'essai a émis TK-MTR-2026-000001 sans prendre la suite : la suite TK la rattrape ici.
UPDATE sequences_documents SET prochain_numero = prochain_numero + 1, updated_at = now() WHERE etablissement_id = 1 AND serie = 'TK' AND annee = 2026;
INSERT INTO factures (societe_id, etablissement_id, nature_document, type_client, client_id, cree_par, cree_par_nom, notes, date_operation_fin)
VALUES (1, 1, 'facture', 'particulier', 1, 1, 'Vendeur A', 'date seule', '2026-12-01');
SELECT essai.egal((SELECT count(*) FROM factures WHERE notes = 'date seule'), 1, 'date de la livraison ou de la prestation seule : acceptée');
SELECT essai.refus_motif($$INSERT INTO factures (societe_id, etablissement_id, nature_document, type_client, client_id, cree_par, cree_par_nom, date_operation_debut) VALUES (1, 1, 'facture', 'particulier', 1, 1, 'Vendeur A', '2026-12-01')$$, 'factures_periode_de_l_operation', 'premier jour sans date de la livraison ou de la prestation');
SELECT essai.refus_motif($$INSERT INTO factures (societe_id, etablissement_id, nature_document, type_client, client_id, cree_par, cree_par_nom, date_operation_debut, date_operation_fin) VALUES (1, 1, 'facture', 'particulier', 1, 1, 'Vendeur A', '2026-12-05', '2026-12-01')$$, 'factures_periode_de_l_operation', 'premier jour après la date de la prestation');
SELECT essai.refus_motif($$INSERT INTO factures (societe_id, etablissement_id, nature_document, type_client, client_id, cree_par, cree_par_nom, date_operation_debut, date_operation_fin) VALUES (1, 1, 'facture', 'particulier', 1, 1, 'Vendeur A', '2026-12-01', '2026-12-01')$$, 'factures_periode_de_l_operation', 'premier jour égal à la date : une période est de plusieurs jours (documents-de-vente.md:40)');
INSERT INTO factures (societe_id, etablissement_id, nature_document, type_client, client_id, cree_par, cree_par_nom, notes, date_operation_debut, date_operation_fin)
VALUES (1, 1, 'facture', 'particulier', 1, 1, 'Vendeur A', 'deux jours', '2026-11-30', '2026-12-01');
SELECT essai.egal((SELECT count(*) FROM factures WHERE notes = 'deux jours'), 1, 'premier jour la veille de la date de la prestation : accepté');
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
SELECT essai.refus($$UPDATE factures SET retenue_creditee = 1 WHERE notes = 'retenue'$$, 'retenue payée en entier : rien n''en reste à créditer (factures_retenue_bornee)');
-- Avoir total de la même situation, non payée (question de la section 9, option a) : 11 400,00 € au crédité, 600,00 € éteignent la retenue
INSERT INTO factures (societe_id, etablissement_id, nature_document, type_client, client_id, cree_par, cree_par_nom, client_nom, client_adresse, client_code_postal, client_ville,
  total_ht, total_tva, total_ttc, retenue_garantie, net_a_payer, restant_du, notes)
VALUES (1, 1, 'facture', 'professionnel', 1, 1, 'Vendeur A', 'Maître d''ouvrage', '2 rue des Essais', '69002', 'Lyon', 1090909, 109091, 1200000, 60000, 1140000, 1140000, 'retenue avoir');
WITH n AS (UPDATE sequences_documents SET prochain_numero = prochain_numero + 1, updated_at = now() WHERE etablissement_id = 1 AND serie = 'FAC' AND annee = 2026 RETURNING prochain_numero - 1 AS pris)
UPDATE factures SET numero = 'FAC-MTR-2026-' || lpad((SELECT pris FROM n)::text, 6, '0'), statut = 'emise', date_emission = now(), jour_emission = (now() AT TIME ZONE 'Europe/Paris')::date,
  categorie_operation = 'prestation_de_services', date_echeance = (now() AT TIME ZONE 'Europe/Paris')::date + 30,
  emetteur_denomination = 'Société A', emetteur_siren = '123456789', etablissement_siret = '12345678900011' WHERE notes = 'retenue avoir';
UPDATE factures SET total_credite = 1140000, retenue_creditee = 60000, restant_du = 0, statut = 'payee', updated_at = now() WHERE notes = 'retenue avoir';
SELECT essai.egal((SELECT restant_du FROM factures WHERE notes = 'retenue avoir'), 0, 'avoir total d''une situation à retenue : restant dû 0, aucun faux trop-perçu');
SELECT essai.refus($$UPDATE factures SET retenue_payee = 1 WHERE notes = 'retenue avoir'$$, 'retenue éteinte par l''avoir : plus rien à encaisser (factures_retenue_bornee)');
-- Ticket à un professionnel, sans échéance (la règle ne la demande qu'à une facture)
INSERT INTO factures (societe_id, etablissement_id, nature_document, type_client, client_id, client_nom, cree_par, cree_par_nom, total_ht, total_tva, total_ttc, net_a_payer, restant_du, notes)
VALUES (1, 1, 'ticket', 'professionnel', 1, 'Société Cliente Été', 1, 'Vendeur A', 1000, 200, 1200, 1200, 1200, 'ticket pro');
WITH n AS (UPDATE sequences_documents SET prochain_numero = prochain_numero + 1, updated_at = now() WHERE etablissement_id = 1 AND serie = 'TK' AND annee = 2026 RETURNING prochain_numero - 1 AS pris)
UPDATE factures SET numero = 'TK-MTR-2026-' || lpad((SELECT pris FROM n)::text, 6, '0'), statut = 'emise', date_emission = now(), jour_emission = (now() AT TIME ZONE 'Europe/Paris')::date,
  categorie_operation = 'livraison_de_biens', emetteur_denomination = 'Société A', emetteur_siren = '123456789', etablissement_siret = '12345678900011' WHERE notes = 'ticket pro';
SELECT essai.egal((SELECT count(*) FROM factures WHERE notes = 'ticket pro' AND numero IS NOT NULL AND date_echeance IS NULL), 1, 'ticket à un professionnel émis sans échéance');
-- Soins à finalité thérapeutique : facture sans fiche nominative (donnees-personnelles.md:46)
SELECT essai.refus($$INSERT INTO factures (societe_id, etablissement_id, nature_document, type_client, client_id, sans_fiche_nominative, cree_par, cree_par_nom) VALUES (1, 1, 'facture', 'particulier', 1, true, 1, 'Vendeur A')$$, 'vente sans fiche nominative qui porte une fiche client');
INSERT INTO factures (societe_id, etablissement_id, nature_document, type_client, sans_fiche_nominative, cree_par, cree_par_nom, total_ht, total_tva, total_ttc, net_a_payer, restant_du, notes)
VALUES (1, 1, 'facture', 'particulier', true, 1, 'Vendeur A', 6000, 200, 6200, 6200, 6200, 'soins');
INSERT INTO lignes_facture (societe_id, etablissement_id, facture_id, ordre, nature, service_id, description, quantite, territoire_tva, motif_exoneration, mention_exoneration, montant_ttc, montant_tva, montant_ht, chiffre_affaires_ht)
VALUES (1, 1, (SELECT id FROM factures WHERE notes = 'soins'), 1, 'service', 1, 'Séance', 1, 'metropole', 'soins_therapeutiques', 'Exonération de TVA, article L. 213-98 du CIBS', 5000, 0, 5000, 5000);
INSERT INTO lignes_facture (societe_id, etablissement_id, facture_id, ordre, nature, service_id, description, quantite, taux_tva, territoire_tva, montant_ttc, montant_tva, montant_ht, chiffre_affaires_ht)
VALUES (1, 1, (SELECT id FROM factures WHERE notes = 'soins'), 2, 'service', 1, 'Produit taxé', 1, 2000, 'metropole', 1200, 200, 1000, 1000);
INSERT INTO factures (societe_id, etablissement_id, nature_document, type_client, sans_fiche_nominative, cree_par, cree_par_nom, total_ht, total_tva, total_ttc, net_a_payer, restant_du, notes)
VALUES (1, 1, 'facture', 'particulier', true, 1, 'Vendeur A', 1000, 200, 1200, 1200, 1200, 'sans soin');
INSERT INTO lignes_facture (societe_id, etablissement_id, facture_id, ordre, nature, service_id, description, quantite, taux_tva, territoire_tva, montant_ttc, montant_tva, montant_ht, chiffre_affaires_ht)
VALUES (1, 1, (SELECT id FROM factures WHERE notes = 'sans soin'), 1, 'service', 1, 'Produit taxé', 1, 2000, 'metropole', 1200, 200, 1000, 1000);
SELECT essai.refus($$UPDATE factures SET numero = 'FAC-MTR-2026-000099', statut = 'emise', date_emission = now(), jour_emission = (now() AT TIME ZONE 'Europe/Paris')::date, categorie_operation = 'prestation_de_services', emetteur_denomination = 'Société A', emetteur_siren = '123456789', etablissement_siret = '12345678900011' WHERE notes = 'sans soin'$$, 'vente sans fiche nominative sans aucune ligne de soins');
WITH n AS (UPDATE sequences_documents SET prochain_numero = prochain_numero + 1, updated_at = now() WHERE etablissement_id = 1 AND serie = 'FAC' AND annee = 2026 RETURNING prochain_numero - 1 AS pris)
UPDATE factures SET numero = 'FAC-MTR-2026-' || lpad((SELECT pris FROM n)::text, 6, '0'), statut = 'emise', date_emission = now(), jour_emission = (now() AT TIME ZONE 'Europe/Paris')::date,
  categorie_operation = 'prestation_de_services', emetteur_denomination = 'Société A', emetteur_siren = '123456789', etablissement_siret = '12345678900011' WHERE notes = 'soins';
SELECT essai.egal((SELECT count(*) FROM factures WHERE notes = 'soins' AND numero IS NOT NULL AND client_id IS NULL), 1, 'soins et produit taxé émis sans fiche nominative');
INSERT INTO factures (societe_id, etablissement_id, nature_document, type_client, client_id, cree_par, cree_par_nom, client_nom, client_adresse, client_code_postal, client_ville, total_ht, total_ttc, net_a_payer, restant_du, notes)
VALUES (1, 1, 'facture', 'particulier', 1, 1, 'Vendeur A', 'Patient', '1 rue des Essais', '69001', 'Lyon', 5000, 5000, 5000, 5000, 'soins nominatifs');
INSERT INTO lignes_facture (societe_id, etablissement_id, facture_id, ordre, nature, service_id, description, quantite, territoire_tva, motif_exoneration, mention_exoneration, montant_ttc, montant_tva, montant_ht, chiffre_affaires_ht)
VALUES (1, 1, (SELECT id FROM factures WHERE notes = 'soins nominatifs'), 1, 'service', 1, 'Séance', 1, 'metropole', 'soins_therapeutiques', 'Exonération de TVA, article L. 213-98 du CIBS', 5000, 0, 5000, 5000);
SELECT essai.refus_motif($$UPDATE factures SET numero = 'FAC-MTR-2026-000099', statut = 'emise', date_emission = now(), jour_emission = (now() AT TIME ZONE 'Europe/Paris')::date, categorie_operation = 'prestation_de_services', emetteur_denomination = 'Société A', emetteur_siren = '123456789', etablissement_siret = '12345678900011' WHERE notes = 'soins nominatifs'$$, 'ne porte jamais sa fiche', 'soins à un particulier avec sa fiche');
-- Ticket du client comptoir avec une ligne de soins : permis (fiche anonyme, jamais celle d'un client particulier)
INSERT INTO factures (societe_id, etablissement_id, nature_document, type_client, client_id, client_nom, cree_par, cree_par_nom, total_ht, total_ttc, net_a_payer, restant_du, notes)
VALUES (1, 1, 'ticket', 'particulier', 4, 'Client comptoir', 1, 'Vendeur A', 5000, 5000, 5000, 5000, 'soins au comptoir');
INSERT INTO lignes_facture (societe_id, etablissement_id, facture_id, ordre, nature, service_id, description, quantite, territoire_tva, motif_exoneration, mention_exoneration, montant_ttc, montant_tva, montant_ht, chiffre_affaires_ht)
VALUES (1, 1, (SELECT id FROM factures WHERE notes = 'soins au comptoir'), 1, 'service', 1, 'Séance', 1, 'metropole', 'soins_therapeutiques', 'Exonération de TVA, article L. 213-98 du CIBS', 5000, 0, 5000, 5000);
WITH n AS (UPDATE sequences_documents SET prochain_numero = prochain_numero + 1, updated_at = now() WHERE etablissement_id = 1 AND serie = 'TK' AND annee = 2026 RETURNING prochain_numero - 1 AS pris)
UPDATE factures SET numero = 'TK-MTR-2026-' || lpad((SELECT pris FROM n)::text, 6, '0'), statut = 'emise', date_emission = now(), jour_emission = (now() AT TIME ZONE 'Europe/Paris')::date,
  categorie_operation = 'prestation_de_services', emetteur_denomination = 'Société A', emetteur_siren = '123456789', etablissement_siret = '12345678900011' WHERE notes = 'soins au comptoir';
SELECT essai.egal((SELECT count(*) FROM factures WHERE notes = 'soins au comptoir' AND numero IS NOT NULL AND client_id = 4), 1, 'soins au client comptoir : ticket émis');
RESET ROLE;

-- Données d'essai du cabinet (superutilisateur) : cabinet C (société cab, établissement de facturation etab_cab),
-- autre cabinet C2, lien de la société 1 vers C qui n'ouvre que A, dossier de C pour la société 1.
INSERT INTO societes DEFAULT VALUES RETURNING id AS cab \gset
INSERT INTO societes DEFAULT VALUES RETURNING id AS cab2 \gset
INSERT INTO etablissements (societe_id, code, territoire, proprietaire_vend) VALUES (:cab, 'CAB', 'metropole', true) RETURNING id AS etab_cab \gset
INSERT INTO etablissements (societe_id, code, territoire, proprietaire_vend) VALUES (:cab2, 'CABB', 'metropole', true) RETURNING id AS etab_cab2 \gset
INSERT INTO users (societe_id, role_societe, name) VALUES (:cab, 'proprietaire', 'Propriétaire du cabinet') RETURNING id AS u_prop \gset
INSERT INTO users (societe_id, role_societe, name) VALUES (:cab, 'membre_cabinet', 'Chef de mission') RETURNING id AS u_chef \gset
INSERT INTO users (societe_id, role_societe, name) VALUES (:cab, 'membre_cabinet', 'Assistant') RETURNING id AS u_assistant \gset
INSERT INTO users (societe_id, role_societe, name) VALUES (:cab, 'membre_cabinet', 'Hors de l''équipe') RETURNING id AS u_hors \gset
INSERT INTO affectations (societe_id, user_id, etablissement_id, role) VALUES (:cab, :u_chef, :etab_cab, NULL);
INSERT INTO users (societe_id, role_societe, name) VALUES (:cab2, 'proprietaire', 'Autre cabinet') RETURNING id AS u_autre \gset
INSERT INTO clients (etablissement_id) VALUES (:etab_cab) RETURNING id AS client_dossier \gset
INSERT INTO clients (etablissement_id) VALUES (:etab_cab) RETURNING id AS client_autre \gset
INSERT INTO devis (etablissement_id) VALUES (:etab_cab) RETURNING id AS devis_cab \gset
INSERT INTO services (etablissement_id) VALUES (2) RETURNING id AS service_a2 \gset
INSERT INTO lettres_mission (societe_id) VALUES (:cab) RETURNING id AS lettre \gset
INSERT INTO lettres_mission (societe_id) VALUES (1) RETURNING id AS lettre_de_1 \gset
INSERT INTO liens_cabinet (societe_id, cabinet_id, etat, tous_les_etablissements) VALUES (1, :cab, 'actif', false) RETURNING id AS lien, uuid AS lien_uuid \gset
INSERT INTO etablissements_cabinet (societe_id, lien_id, etablissement_id) VALUES (1, :lien, 1);
INSERT INTO autorisations_cabinet (societe_id, lien_id, autorisation) VALUES (1, :lien, 'factures');
INSERT INTO dossiers_cabinet (societe_id, lien_id, etablissement_facturation_id, client_id) VALUES (:cab, :lien, :etab_cab, :client_dossier) RETURNING uuid AS dossier, id AS dossier_id \gset
INSERT INTO dossiers_cabinet (societe_id, lien_id, etablissement_facturation_id, client_id) VALUES (:cab, NULL, :etab_cab, :client_autre) RETURNING uuid AS dossier_autre \gset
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
VALUES (2, 3, 'ticket', 'particulier', 6, 4, 'Vendeur B', NULL, 'brouillon de B') RETURNING id AS brouillon_b \gset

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
\echo '--- Brouillon : ses lignes ne se calculent qu''à l''émission (documents-de-vente.md:121) ---'
INSERT INTO lignes_facture (societe_id, etablissement_id, facture_id, ordre, nature, service_id, description, quantite, prix_unitaire_ttc, taux_tva, territoire_tva)
VALUES (1, 1, (SELECT id FROM factures WHERE notes = 'brouillon avec ligne'), 2, 'service', 1, 'Ligne saisie, non calculée', 2, 600, 2000, 'metropole');
SELECT essai.egal((SELECT count(*) FROM lignes_facture WHERE description = 'Ligne saisie, non calculée' AND montant_ttc IS NULL), 1, 'ligne d''un brouillon sans montants : acceptée');
SELECT essai.refus_motif($$INSERT INTO lignes_facture (societe_id, etablissement_id, facture_id, ordre, nature, service_id, description, quantite, taux_tva, territoire_tva, montant_ttc)
  VALUES (1, 1, (SELECT id FROM factures WHERE notes = 'brouillon avec ligne'), 3, 'service', 1, 'Montant à moitié', 1, 2000, 'metropole', 1200)$$,
  'lignes_facture_montants_ensemble', 'ligne avec un montant sans les autres');
SELECT essai.refus_motif($$UPDATE factures SET numero = 'FAC-MTR-2026-000990', statut = 'emise', date_emission = now(), jour_emission = (now() AT TIME ZONE 'Europe/Paris')::date
  WHERE notes = 'brouillon avec ligne'$$, 'une ligne non calculée', 'émission avec une ligne non calculée');
UPDATE lignes_facture SET montant_ttc = 1200, montant_tva = 200, montant_ht = 1000, chiffre_affaires_ht = 1000, prix_unitaire_ht_millioniemes = 500000000
 WHERE description = 'Ligne saisie, non calculée';
SELECT essai.egal((SELECT count(*) FROM lignes_facture WHERE description = 'Ligne saisie, non calculée' AND montant_ttc = 1200), 1, 'calcul de la ligne dans la transaction de l''émission : accepté sur le brouillon');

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
SELECT essai.refus_motif(format($$SELECT verrouiller_lien_du_cabinet(%L, %s, 'factures', NULL, 'lire')$$, :'lien_uuid', :u_prop), 'lien fini', 'verrou du lien : lien terminé refusé avant toute lecture');
RESET ROLE;
UPDATE liens_cabinet SET etat = 'actif' WHERE id = :lien;
SET ROLE piliqi_app;
SELECT essai.egal((SELECT verrouiller_lien_du_cabinet(:'lien_uuid', :u_prop, 'factures', NULL, 'lire')), :lien, 'verrou du lien : lien actif et case accordée');
SELECT essai.refus_motif(format($$SELECT verrouiller_lien_du_cabinet(%L, %s, 'facturez', NULL, 'lire')$$, :'lien_uuid', :u_prop), 'case retirée', 'verrou du lien : case non accordée refusée');
\echo '--- Concurrence (isolation-et-lectures.md:51) : la lecture tient la ligne du lien en partage jusqu''à la fin de sa transaction ---'
RESET ROLE;
CREATE EXTENSION dblink SCHEMA essai;
SELECT essai.dblink_connect('autre', format('host=%s port=%s dbname=postgres user=postgres', :'sock', :'port'));
BEGIN;
SET ROLE piliqi_app;
SELECT essai.egal((SELECT verrouiller_lien_du_cabinet(:'lien_uuid', :u_prop, 'factures', NULL, 'lire')), :lien, 'transaction de la page : ligne du lien verrouillée en partage');
SELECT essai.egal((SELECT count(*) FROM factures_ventes_et_achats_du_cabinet(:'dossier', :'du', :'au')), :emises_a, 'pièces lues sous le verrou');
RESET ROLE;
SELECT essai.egal((SELECT CASE WHEN essai.dblink_exec('autre', format('SET lock_timeout = %L; UPDATE liens_cabinet SET etat = %L WHERE id = %s', '300ms', 'termine', :lien), false) = 'ERROR'
  AND essai.dblink_error_message('autre') ILIKE '%lock timeout%' THEN 1 ELSE 0 END), 1, 'fin du lien pendant la lecture : attend le verrou (délai dépassé), rien de changé');
COMMIT;
SELECT essai.egal((SELECT count(*) FROM liens_cabinet WHERE id = :lien AND etat = 'actif'), 1, 'le lien est resté actif');
SELECT essai.egal((SELECT CASE WHEN essai.dblink_exec('autre', format('UPDATE liens_cabinet SET etat = %L WHERE id = %s', 'termine', :lien), false) <> 'ERROR' THEN 1 ELSE 0 END), 1,
  'transaction de la lecture finie : la fin du lien passe');
SET ROLE piliqi_app;
SELECT essai.refus_motif(format($$SELECT verrouiller_lien_du_cabinet(%L, %s, 'factures', NULL, 'lire')$$, :'lien_uuid', :u_prop), 'lien fini', 'lecture suivante : lien fini refusé');
RESET ROLE;
SELECT essai.dblink_disconnect('autre');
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

\echo '--- app:verifier-isolation : chaque requête des fiches rend 0 ligne (rôle du contrôle) ---'
-- Le rôle du contrôle lit aussi les tables des autres parties (squelettes de l'essai).
GRANT SELECT ON etablissements, users, clients, produits, services, devis, consultations_vies, clotures_caisse, lettres_mission TO piliqi_controle;
SET ROLE piliqi_controle;
DO $$
DECLARE t text; n bigint;
BEGIN
  FOREACH t IN ARRAY ARRAY['sequences_documents', 'factures', 'lignes_facture', 'preuves_operation', 'annulations_preuve_operation', 'bordereaux_detaxe', 'tickets_bordereau_detaxe',
                           'annulations_bordereau_detaxe', 'visas_detaxe', 'totaux_ventes_jour', 'totaux_ventes_taux_jour', 'totaux_produits_jour', 'totaux_clients_jour'] LOOP
    EXECUTE format('SELECT count(*) FROM %I t JOIN etablissements e ON e.id = t.etablissement_id WHERE e.societe_id <> t.societe_id', t) INTO n;
    IF n <> 0 THEN RAISE EXCEPTION 'verifier-isolation : % lignes de % hors de leur société', n, t; END IF;
    SELECT count(*) INTO n FROM pg_class c WHERE c.relname = t AND NOT (c.relrowsecurity AND c.relforcerowsecurity);
    IF n <> 0 THEN RAISE EXCEPTION 'verifier-isolation : % sans sécurité des lignes forcée', t; END IF;
    -- Clé de sa portée (cahier/2) : une clé validée vers etablissements
    EXECUTE format('SELECT count(*) FROM (SELECT %L AS t WHERE NOT EXISTS (SELECT 1 FROM pg_constraint c WHERE c.conrelid = %L::regclass AND c.contype = ''f'' AND c.confrelid = ''etablissements''::regclass AND c.convalidated)) x', t, t) INTO n;
    IF n <> 0 THEN RAISE EXCEPTION 'verifier-isolation : % sans clé validée vers etablissements', t; END IF;
  END LOOP;
  FOREACH t IN ARRAY ARRAY['preuves_operation', 'annulations_preuve_operation', 'bordereaux_detaxe', 'tickets_bordereau_detaxe', 'annulations_bordereau_detaxe', 'visas_detaxe'] LOOP
    IF has_table_privilege('piliqi_app', t, 'UPDATE') OR has_table_privilege('piliqi_app', t, 'DELETE') THEN
      RAISE EXCEPTION 'verifier-isolation : % n''est plus en ajout seul', t;
    END IF;
  END LOOP;
END $$;
SELECT essai.egal((SELECT count(*) FROM factures f JOIN users u ON u.id = f.cree_par WHERE u.societe_id <> f.societe_id OR u.role_societe = 'expert_comptable'), 0, 'verifier : auteur des factures');
SELECT essai.egal((SELECT count(*) FROM factures f JOIN clients c ON c.id = f.client_id WHERE c.etablissement_id <> f.etablissement_id)
  + (SELECT count(*) FROM factures f JOIN devis d ON d.id = f.devis_id WHERE d.etablissement_id <> f.etablissement_id)
  + (SELECT count(*) FROM factures f JOIN factures o ON o.id = f.ticket_transforme_id WHERE o.etablissement_id <> f.etablissement_id)
  + (SELECT count(*) FROM factures f JOIN factures o ON o.id = f.facture_rectifiee_id WHERE o.etablissement_id <> f.etablissement_id)
  + (SELECT count(*) FROM factures f JOIN factures o ON o.id = f.facture_remplacee_id WHERE o.etablissement_id <> f.etablissement_id)
  + (SELECT count(*) FROM factures f JOIN lettres_mission m ON m.id = f.lettre_mission_id WHERE m.societe_id <> f.societe_id)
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
-- Compte cité : un membre l'est de cet établissement, depuis qu'il en est membre (comptes-et-equipe.md:72, :77)
SELECT essai.egal((SELECT count(*) FROM factures t JOIN affectations a ON a.societe_id = t.societe_id AND a.user_id = t.cree_par AND a.role IS NOT NULL WHERE a.etablissement_id <> t.etablissement_id AND t.created_at >= a.created_at)
  + (SELECT count(*) FROM preuves_operation t JOIN affectations a ON a.societe_id = t.societe_id AND a.user_id = t.note_par AND a.role IS NOT NULL WHERE a.etablissement_id <> t.etablissement_id AND t.created_at >= a.created_at)
  + (SELECT count(*) FROM annulations_preuve_operation t JOIN affectations a ON a.societe_id = t.societe_id AND a.user_id = t.annulee_par AND a.role IS NOT NULL WHERE a.etablissement_id <> t.etablissement_id AND t.created_at >= a.created_at)
  + (SELECT count(*) FROM bordereaux_detaxe t JOIN affectations a ON a.societe_id = t.societe_id AND a.user_id = t.note_par AND a.role IS NOT NULL WHERE a.etablissement_id <> t.etablissement_id AND t.created_at >= a.created_at)
  + (SELECT count(*) FROM annulations_bordereau_detaxe t JOIN affectations a ON a.societe_id = t.societe_id AND a.user_id = t.annulee_par AND a.role IS NOT NULL WHERE a.etablissement_id <> t.etablissement_id AND t.created_at >= a.created_at)
  + (SELECT count(*) FROM visas_detaxe t JOIN affectations a ON a.societe_id = t.societe_id AND a.user_id = t.note_par AND a.role IS NOT NULL WHERE a.etablissement_id <> t.etablissement_id AND t.created_at >= a.created_at), 0, 'verifier : auteur membre de son établissement (requête datée, six tables)');
-- Visa d'un bordereau annulé par l'établissement (cahier/2)
SELECT essai.egal((SELECT count(*) FROM visas_detaxe v JOIN annulations_bordereau_detaxe t ON t.etablissement_id = v.etablissement_id AND t.bordereau_detaxe_id = v.bordereau_detaxe_id WHERE v.created_at > t.created_at), 0, 'verifier : aucun visa après l''annulation de son bordereau');
SELECT essai.egal((SELECT count(*) FROM totaux_ventes_jour t JOIN users u ON u.id = t.vendeur_id WHERE u.societe_id <> t.societe_id)
  + (SELECT count(*) FROM totaux_produits_jour t JOIN produits p ON p.id = t.produit_id WHERE p.etablissement_id <> t.etablissement_id)
  + (SELECT count(*) FROM totaux_clients_jour t JOIN clients c ON c.id = t.client_id WHERE c.etablissement_id <> t.etablissement_id), 0, 'verifier : tables de totaux');
SELECT essai.egal((SELECT count(*) FROM pg_proc p CROSS JOIN LATERAL aclexplode(coalesce(p.proacl, acldefault('f', p.proowner))) a
  WHERE p.proowner = 'piliqi_migrations'::regrole AND a.grantee = 0 AND a.privilege_type = 'EXECUTE'), 0, 'verifier : aucune fonction du rôle des migrations exécutable par PUBLIC');
SELECT essai.egal((SELECT count(*) FROM (SELECT conname AS n FROM pg_constraint WHERE connamespace = 'public'::regnamespace
  UNION ALL SELECT relname FROM pg_class WHERE relnamespace = 'public'::regnamespace UNION ALL SELECT proname FROM pg_proc WHERE pronamespace = 'public'::regnamespace
  UNION ALL SELECT polname FROM pg_policy UNION ALL SELECT tgname FROM pg_trigger WHERE NOT tgisinternal) x WHERE octet_length(x.n) >= 63), 0, 'verifier : aucun nom de 63 octets ou plus (tronqué)');
RESET ROLE;

\echo '--- Plans de lecture sous la sécurité des lignes (rôle de PILIQI, beaucoup de lignes) ---'
INSERT INTO factures (societe_id, etablissement_id, nature_document, type_client, client_id, cree_par, cree_par_nom, client_nom, created_at)
SELECT 1, CASE WHEN g % 3 = 0 THEN 2 ELSE 1 END, CASE WHEN g % 50 = 0 THEN 'ticket' ELSE 'facture' END, 'particulier', CASE WHEN g % 3 = 0 THEN 5 ELSE 4 END,
  CASE WHEN g % 3 = 0 THEN 5 ELSE 1 END, CASE WHEN g % 3 = 0 THEN 'Vendeur A2' ELSE 'Vendeur A' END, 'Client ' || g, now() FROM generate_series(1, 30000) g;
INSERT INTO factures (societe_id, etablissement_id, nature_document, type_client, client_id, cree_par, cree_par_nom, client_nom) SELECT 2, 3, 'ticket', 'particulier', 6, 4, 'Vendeur B', 'Client B ' || g FROM generate_series(1, 30000) g;
INSERT INTO clients (etablissement_id) SELECT 1 FROM generate_series(1, 200);
INSERT INTO produits (etablissement_id) SELECT 1 FROM generate_series(1, 200);
INSERT INTO totaux_clients_jour (societe_id, etablissement_id, jour, client_id, ht_net)
SELECT 1, 1, d::date, c.id, 1000 FROM generate_series('2025-01-01'::date, '2026-12-21'::date, '1 day') d CROSS JOIN (SELECT id FROM clients WHERE etablissement_id = 1 AND id > 1 AND est_comptoir IS NULL LIMIT 100) c;
SELECT essai.egal((SELECT count(*) FROM totaux_clients_jour t JOIN clients c ON c.etablissement_id = t.etablissement_id AND c.id = t.client_id WHERE c.est_comptoir), 0, 'aucun total du client comptoir (section 9, point 23)');
INSERT INTO totaux_produits_jour (societe_id, etablissement_id, jour, produit_id, quantite, ht, cout_sortie)
SELECT 1, 1, d::date, p.id, 1, 1000, 600 FROM generate_series('2025-01-01'::date, '2026-12-21'::date, '1 day') d CROSS JOIN (SELECT id FROM produits WHERE etablissement_id = 1 AND id > 2 LIMIT 100) p;
INSERT INTO totaux_ventes_jour (societe_id, etablissement_id, jour, vendeur_id, ht_net, ht_particuliers, ht_articles)
SELECT e.s, e.e, d::date, e.v, 1000, 1000, 1000 FROM generate_series('2020-01-01'::date, '2026-12-21'::date, '1 day') d CROSS JOIN (VALUES (1, 1, 1), (1, 2, 1), (1, 2, 2), (2, 3, 4)) e(s, e, v);
INSERT INTO totaux_ventes_taux_jour (societe_id, etablissement_id, jour, territoire, taux_tva, nature, base_ht, tva)
SELECT 1, 1, d::date, 'metropole', t, 'biens', 1000, 200 FROM generate_series('2020-01-01'::date, '2026-12-21'::date, '1 day') d CROSS JOIN (VALUES (2000), (1000), (550), (210)) x(t);
ANALYZE;
SET ROLE piliqi_app;
SELECT set_config('piliqi.societe_id', '1', false), set_config('piliqi.etablissement_id', '1', false),
       set_config('piliqi.etablissements_lisibles', '1', false), set_config('piliqi.etablissements_ecriture', '1', false);
\echo 'Chaque lecture filtre aussi explicitement par l''établissement actif (égalité) : l''index rend alors l''ordre sans tri.'
EXPLAIN (COSTS OFF) SELECT id, numero, client_nom, statut, total_ttc, restant_du, date_echeance FROM factures WHERE etablissement_id = 1 ORDER BY date_emission DESC NULLS FIRST, id DESC LIMIT 25;
EXPLAIN (COSTS OFF) SELECT id FROM factures WHERE etablissement_id = 1 AND statut = 'emise' ORDER BY date_emission DESC NULLS FIRST, id DESC LIMIT 25;
EXPLAIN (COSTS OFF) SELECT id FROM factures WHERE etablissement_id = 1 AND nature_document = 'ticket' ORDER BY date_emission DESC NULLS FIRST, id DESC LIMIT 25;
EXPLAIN (COSTS OFF) SELECT id FROM factures WHERE etablissement_id = 1 AND cree_par = 1 ORDER BY date_emission DESC NULLS FIRST, id DESC LIMIT 25;
EXPLAIN (COSTS OFF) SELECT id FROM factures WHERE etablissement_id = 1 AND date_emission >= '2026-12-01 00:00+01' AND date_emission < '2027-01-01 00:00+01' ORDER BY date_emission DESC NULLS FIRST, id DESC LIMIT 25;
EXPLAIN (COSTS OFF) SELECT id FROM factures WHERE etablissement_id = 1 AND restant_du > 0 AND numero IS NOT NULL AND date_echeance < '2026-12-22' ORDER BY date_echeance, id LIMIT 25;
EXPLAIN (COSTS OFF) SELECT id FROM factures WHERE etablissement_id = 1 ORDER BY total_ttc DESC, id DESC LIMIT 25;
EXPLAIN (COSTS OFF) SELECT id FROM factures WHERE etablissement_id = 1 AND (total_ttc, id) < (5000, 100) ORDER BY total_ttc DESC, id DESC LIMIT 25;
EXPLAIN (COSTS OFF) SELECT id FROM factures WHERE etablissement_id = 1 AND numero = 'FAC-MTR-2026-000001';
EXPLAIN (COSTS OFF) SELECT id FROM factures WHERE etablissement_id = 1 AND client_nom_recherche >= 'client 12' AND client_nom_recherche < 'client 13' ORDER BY client_nom_recherche, id LIMIT 25;
EXPLAIN (COSTS OFF) SELECT count(*) FROM factures WHERE etablissement_id = 1 AND statut = 'emise';
EXPLAIN (COSTS OFF) SELECT id FROM factures WHERE etablissement_id = 1 AND client_id = 1 ORDER BY date_emission DESC NULLS FIRST, id DESC LIMIT 25;
EXPLAIN (COSTS OFF) SELECT sum(ht_net) FROM totaux_clients_jour WHERE etablissement_id = 1 AND client_id = 1 AND jour >= '2026-01-01';
EXPLAIN (COSTS OFF) SELECT sum(ht_net), sum(nombre_tickets) FROM totaux_ventes_jour WHERE etablissement_id = 1 AND jour BETWEEN '2026-12-01' AND '2026-12-31';
EXPLAIN (COSTS OFF) SELECT sum(quantite) FROM totaux_produits_jour WHERE etablissement_id = 1 AND produit_id = 1 AND jour >= '2026-11-24';
EXPLAIN (COSTS OFF) SELECT taux_tva, sum(base_ht), sum(tva) FROM totaux_ventes_taux_jour WHERE etablissement_id = 1 AND jour BETWEEN '2026-12-01' AND '2026-12-31' GROUP BY taux_tva;
\echo 'Brouillons (« À émettre », tuile « À émettre », filtre Statut « Brouillon ») : index partiels des seuls brouillons.'
EXPLAIN (COSTS OFF) SELECT id FROM factures WHERE etablissement_id = 1 AND statut = 'brouillon' ORDER BY created_at DESC, id DESC LIMIT 25;
EXPLAIN (COSTS OFF) SELECT id FROM factures WHERE etablissement_id = 1 AND cree_par = 1 AND statut = 'brouillon' ORDER BY created_at DESC, id DESC LIMIT 25;
RESET ROLE;
\echo '--- Recherche « contient » par nom (tables-de-la-base.md:106) : fonction de la base, index par trigrammes ---'
SELECT count(*) AS attendu_2999 FROM factures WHERE etablissement_id = 1 AND client_nom_recherche LIKE '%client 2999%' \gset
SELECT count(*) AS attendu_b FROM factures WHERE etablissement_id = 3 AND client_nom_recherche LIKE '%client b 1234%' \gset
SELECT essai.egal((:attendu_2999 >= 2 AND :attendu_b >= 2)::int, 1, 'contrôle des données de la recherche');
LOAD 'auto_explain';
SET auto_explain.log_min_duration = 0; SET auto_explain.log_nested_statements = on; SET auto_explain.log_analyze = off;
SET client_min_messages = log;
SET ROLE piliqi_app;
SET enable_seqscan = off;
\echo 'Plan attendu dans le journal ci-dessous : Bitmap Index Scan on factures_recherche_trgm_idx, dans la CTE matérialisée.'
SELECT essai.egal((SELECT count(*) FROM factures_chercher_par_nom('Client 29999')), 1, 'recherche « contient » dans A');
RESET enable_seqscan;
SET client_min_messages = notice;
SELECT essai.egal((SELECT count(*) FROM factures_chercher_par_nom('lient 2999')), :attendu_2999, 'milieu du nom (« lient 2999 ») : toutes les factures de A qui le contiennent');
SELECT essai.egal((SELECT count(*) FROM factures WHERE id IN (SELECT factures_chercher_par_nom('lient 2999'))), :attendu_2999, 'id rendus relus sous la sécurité des lignes');
SELECT essai.egal((SELECT count(*) FROM factures_chercher_par_nom('Cl')), 0, 'moins de 3 caractères : aucune ligne (début du nom par factures_tri_client_idx)');
SELECT essai.egal((SELECT count(*) FROM factures_chercher_par_nom('C_ient 29999')), 0, '« _ » cherché tel quel (échappé)');
SELECT essai.egal((SELECT count(*) FROM factures_chercher_par_nom('%%%')), 0, '« % » cherché tel quel (échappé)');
SELECT essai.egal((SELECT count(*) FROM factures_chercher_par_nom('Client B 1234')), 0, 'contexte A : aucune facture de B');
SELECT set_config('piliqi.societe_id', '2', false), set_config('piliqi.etablissement_id', '3', false),
       set_config('piliqi.etablissements_lisibles', '3', false), set_config('piliqi.etablissements_ecriture', '3', false);
SELECT essai.egal((SELECT count(*) FROM factures_chercher_par_nom('Client B 1234')), :attendu_b, 'contexte B : ses factures seulement');
SELECT essai.egal((SELECT count(*) FROM factures_chercher_par_nom('Client 29999')), 0, 'contexte B : aucune facture de A');
SELECT set_config('piliqi.etablissement_id', '', false);
SELECT essai.egal((SELECT count(*) FROM factures_chercher_par_nom('Client B 1234')), 0, 'sans établissement dans le contexte : aucune ligne');
RESET ROLE;
\echo '--- Volume réaliste : 100 000 tickets émis sur deux ans dans A, 20 000 honoraires d''un autre client dans le cabinet ---'
-- Données de volume posées par le superutilisateur sans la garde de l'instant d'émission (elle ne vaut que pour un geste).
ALTER TABLE factures DISABLE TRIGGER factures_garde_emission;
INSERT INTO factures (societe_id, etablissement_id, nature_document, type_client, client_id, client_nom, cree_par, cree_par_nom, numero, statut, date_emission, jour_emission,
  categorie_operation, emetteur_denomination, emetteur_siren, etablissement_siret)
SELECT 1, 1, 'ticket', 'particulier', 4, 'Client comptoir', 1, 'Vendeur A', 'TK-MTR-2024-' || lpad(g::text, 6, '0'), 'payee', now() - make_interval(days => 2 + g % 730),
  ((now() - make_interval(days => 2 + g % 730)) AT TIME ZONE 'Europe/Paris')::date, 'livraison_de_biens', 'Société A', '123456789', '12345678900011'
FROM generate_series(1, 100000) g;
INSERT INTO factures (societe_id, etablissement_id, nature_document, type_client, client_id, cree_par, cree_par_nom, client_nom, client_adresse, client_code_postal, client_ville,
  numero, statut, date_emission, jour_emission, date_echeance, categorie_operation, emetteur_denomination, emetteur_siren, etablissement_siret)
SELECT :cab, :etab_cab, 'facture', 'professionnel', :client_autre, :u_prop, 'Propriétaire du cabinet', 'Autre client', '9 rue des Essais', '69009', 'Lyon',
  'FAC-CAB-2024-' || lpad(g::text, 6, '0'), 'payee', now() - make_interval(days => 2 + g % 730), ((now() - make_interval(days => 2 + g % 730)) AT TIME ZONE 'Europe/Paris')::date,
  ((now() - make_interval(days => 2 + g % 730)) AT TIME ZONE 'Europe/Paris')::date + 30, 'prestation_de_services', 'Cabinet C', '987654321', '98765432100011'
FROM generate_series(1, 20000) g;
ALTER TABLE factures ENABLE TRIGGER factures_garde_emission;
ANALYZE factures;
SELECT count(*) AS emises_a_du_au FROM factures WHERE etablissement_id = 1 AND numero IS NOT NULL AND jour_emission BETWEEN :'du' AND :'au' \gset
SET ROLE piliqi_app;
SELECT set_config('piliqi.societe_id', '1', false), set_config('piliqi.etablissement_id', '1', false),
       set_config('piliqi.etablissements_lisibles', '1', false), set_config('piliqi.etablissements_ecriture', '1', false);
\echo 'Compteurs des brouillons (tuile « À émettre », filtre « Brouillon ») : index partiels des seuls brouillons.'
EXPLAIN (COSTS OFF) SELECT count(*) FROM factures WHERE etablissement_id = 1 AND statut = 'brouillon';
EXPLAIN (COSTS OFF) SELECT count(*) FROM factures WHERE etablissement_id = 1 AND cree_par = 1 AND statut = 'brouillon';
\echo 'Plans des fonctions des cabinets (journal) : factures_jour_idx pour les pièces, factures_client_idx pour les honoraires.'
SET client_min_messages = log;
SELECT set_config('piliqi.societe_id', :'cab', false), set_config('piliqi.etablissement_id', :'etab_cab', false),
       set_config('piliqi.etablissements_lisibles', :'etab_cab', false), set_config('piliqi.etablissements_ecriture', :'etab_cab', false), set_config('piliqi.user_id', :'u_chef', false);
SELECT essai.egal((SELECT count(*) FROM factures_ventes_et_achats_du_cabinet(:'dossier', :'du', :'au')), :emises_a_du_au, 'plan : pièces d''un client lié sur trois jours, parmi 100 000');
SELECT set_config('piliqi.user_id', :'u_prop', false);
SELECT essai.egal((SELECT count(*) FROM factures_honoraires_de_la_mission(:'dossier')), 1, 'plan : honoraires de la mission, parmi 20 000 d''un autre client');
RESET ROLE;
SET client_min_messages = notice;
SET ROLE piliqi_app;
SELECT essai.egal((SELECT count(*) FROM factures_honoraires_de_la_mission(:'dossier_autre')), 25, 'honoraires : première page de 25, parmi 20 000');
SELECT uuid AS apres FROM factures_honoraires_de_la_mission(:'dossier_autre') OFFSET 24 LIMIT 1 \gset
SELECT essai.egal((SELECT count(*) FROM factures_honoraires_de_la_mission(:'dossier_autre', :'apres')), 25, 'honoraires : page suivante de 25');
SELECT essai.egal((SELECT count(*) FROM factures_honoraires_de_la_mission(:'dossier_autre', :'apres') p WHERE p.uuid IN (SELECT h.uuid FROM factures_honoraires_de_la_mission(:'dossier_autre') h)), 0, 'honoraires : la page suivante ne reprend aucune ligne de la première');
SELECT essai.egal((SELECT count(*) FROM factures_honoraires_de_la_mission(:'dossier', :'apres')), 1, 'honoraires : uuid d''un autre dossier pris pour curseur, première page du dossier seulement');
RESET ROLE;
SET ROLE piliqi_migrations;
\echo 'Corps de factures_honoraires_de_la_mission sous son propriétaire : factures_client_idx dans l''ordre, sans tri.'
SELECT essai.plan(format($q$WITH d AS MATERIALIZED (SELECT d.etablissement_facturation_id, d.client_id FROM public.dossiers_cabinet d
    WHERE d.uuid = %L AND d.societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint
      AND (EXISTS (SELECT 1 FROM public.users u WHERE u.societe_id = d.societe_id AND u.id = NULLIF(current_setting('piliqi.user_id', true), '')::bigint AND u.role_societe = 'proprietaire')
           OR EXISTS (SELECT 1 FROM public.equipes_dossier q WHERE q.societe_id = d.societe_id AND q.dossier_id = d.id
                      AND q.user_id = NULLIF(current_setting('piliqi.user_id', true), '')::bigint AND q.role IN ('signataire', 'chef_de_mission')))),
  c AS MATERIALIZED (SELECT coalesce(max(f.date_emission), 'infinity'::timestamptz) AS date_emission, coalesce(max(f.id), 9223372036854775807) AS id FROM public.factures f
    WHERE %L::uuid IS NOT NULL AND f.etablissement_id = (SELECT d.etablissement_facturation_id FROM d) AND f.uuid = %L::uuid AND f.client_id = (SELECT d.client_id FROM d) AND f.numero IS NOT NULL)
  SELECT f.uuid, f.numero, f.jour_emission, f.total_ttc, f.restant_du, f.date_echeance FROM public.factures f
  WHERE f.etablissement_id = (SELECT d.etablissement_facturation_id FROM d) AND f.client_id = (SELECT d.client_id FROM d) AND f.numero IS NOT NULL
    AND (f.date_emission, f.id) < ((SELECT c.date_emission FROM c), (SELECT c.id FROM c))
  ORDER BY f.date_emission DESC NULLS FIRST, f.id DESC LIMIT 25$q$, :'dossier_autre', :'apres', :'apres'), 'factures_client_idx', 'honoraires de la mission, 20 000 du client, page suivante : ordre de l''index, sans tri');
RESET ROLE;
SET client_min_messages = notice;
\echo '--- Tris de la liste d''un vendeur sans « voir celles de toute l''équipe » (tables-de-la-base.md:101) : index du vendeur, aucun tri ---'
INSERT INTO users (societe_id, role_societe, name) VALUES (1, 'membre', 'Vendeur V') RETURNING id AS vendeur_v \gset
INSERT INTO affectations (societe_id, user_id, etablissement_id, role) VALUES (1, :vendeur_v, 1, 'vendeur');
INSERT INTO factures (societe_id, etablissement_id, nature_document, type_client, client_id, cree_par, cree_par_nom, client_nom)
SELECT 1, 1, 'facture', 'particulier', 1, :vendeur_v, 'Vendeur V', 'Client V ' || g FROM generate_series(1, 400) g;
ANALYZE factures;
SET ROLE piliqi_app;
SELECT set_config('piliqi.societe_id', '1', false), set_config('piliqi.etablissement_id', '1', false),
       set_config('piliqi.etablissements_lisibles', '1', false), set_config('piliqi.etablissements_ecriture', '1', false);
SELECT essai.plan(format('SELECT id FROM factures WHERE etablissement_id = 1 AND cree_par = %s ORDER BY numero, id LIMIT 25', :vendeur_v), 'factures_vendeur_tri_numero_idx', 'vendeur : tri Numéro');
SELECT essai.plan(format('SELECT id FROM factures WHERE etablissement_id = 1 AND cree_par = %s ORDER BY client_nom_recherche DESC, id DESC LIMIT 25', :vendeur_v), 'factures_vendeur_tri_client_idx', 'vendeur : tri Client (sens inverse)');
SELECT essai.plan(format('SELECT id FROM factures WHERE etablissement_id = 1 AND cree_par = %s ORDER BY statut, id LIMIT 25', :vendeur_v), 'factures_vendeur_tri_statut_idx', 'vendeur : tri Statut');
SELECT essai.plan(format('SELECT id FROM factures WHERE etablissement_id = 1 AND cree_par = %s ORDER BY total_ttc DESC, id DESC LIMIT 25', :vendeur_v), 'factures_vendeur_tri_ttc_idx', 'vendeur : tri TTC');
SELECT essai.plan(format('SELECT id FROM factures WHERE etablissement_id = 1 AND cree_par = %s ORDER BY restant_du, id LIMIT 25', :vendeur_v), 'factures_vendeur_tri_restant_du_idx', 'vendeur : tri Reste dû');
SELECT essai.plan(format('SELECT id FROM factures WHERE etablissement_id = 1 AND cree_par = %s ORDER BY date_echeance, id LIMIT 25', :vendeur_v), 'factures_vendeur_tri_echeance_idx', 'vendeur : tri Échéance');
SELECT essai.plan(format('SELECT id FROM factures WHERE etablissement_id = 1 AND cree_par = %s ORDER BY etat_transmission, id LIMIT 25', :vendeur_v), 'factures_vendeur_tri_transmission_idx', 'vendeur : tri Transmission');
SELECT essai.plan(format('SELECT id FROM factures WHERE etablissement_id = 1 AND cree_par = %s AND (total_ttc, id) < (5000, 100000) ORDER BY total_ttc DESC, id DESC LIMIT 25', :vendeur_v), 'factures_vendeur_tri_ttc_idx', 'vendeur : page suivante par curseur');
SELECT essai.plan('SELECT id FROM factures WHERE etablissement_id = 1 ORDER BY total_ttc DESC, id DESC LIMIT 25', 'factures_tri_ttc_idx', 'toute l''équipe : tri TTC');
SELECT essai.refus($$SELECT essai.plan('SELECT id FROM factures WHERE etablissement_id = 1 ORDER BY notes, id LIMIT 25', 'factures_liste_idx', 'contre-essai')$$,
  'contre-essai de l''outil des plans : un tri en mémoire sur une colonne sans index est trouvé');
SELECT essai.plan('SELECT id FROM factures WHERE etablissement_id = 1 ORDER BY date_emission DESC NULLS FIRST, id DESC LIMIT 25', 'factures_liste_idx', 'toute l''équipe : ordre par défaut');
SELECT essai.plan(format('SELECT id FROM factures WHERE etablissement_id = 1 AND cree_par = %s ORDER BY date_emission DESC NULLS FIRST, id DESC LIMIT 25', :vendeur_v), 'factures_vendeur_idx', 'vendeur : ordre par défaut');
SELECT essai.plan(format('SELECT id FROM factures WHERE etablissement_id = 1 AND cree_par = %s AND statut = %L ORDER BY created_at DESC, id DESC LIMIT 25', :vendeur_v, 'brouillon'), 'factures_brouillons_vendeur_idx', 'vendeur : « À émettre »');
RESET ROLE;
\echo '--- Lectures fournies à etablissement/tableau-de-bord : DernieresVentes, FacturesAEncaisser, PreuvesEtVisasASuivre ---'
-- 3 000 factures émises du vendeur V (une sur dix encore due), posées en superutilisateur hors des gardes d'émission
ALTER TABLE factures DISABLE TRIGGER factures_garde_emission;
INSERT INTO factures (societe_id, etablissement_id, nature_document, type_client, client_id, cree_par, cree_par_nom, client_nom, client_adresse, client_code_postal, client_ville,
  numero, statut, date_emission, jour_emission, date_echeance, categorie_operation, emetteur_denomination, emetteur_siren, etablissement_siret,
  total_ht, total_tva, total_ttc, net_a_payer, total_paye, restant_du)
SELECT 1, 1, 'facture', 'particulier', 1, :vendeur_v, 'Vendeur V', 'Client V', '1 rue des Essais', '75001', 'Paris',
  'FAC-MTR-2019-' || lpad(g::text, 6, '0'), CASE WHEN g % 10 = 0 THEN 'emise' ELSE 'payee' END,
  now() - make_interval(days => 1 + g % 300), ((now() - make_interval(days => 1 + g % 300)) AT TIME ZONE 'Europe/Paris')::date,
  ((now() - make_interval(days => 1 + g % 300)) AT TIME ZONE 'Europe/Paris')::date + 30, 'livraison_de_biens', 'Société A', '123456789', '12345678900011',
  1000, 200, 1200, 1200, CASE WHEN g % 10 = 0 THEN 0 ELSE 1200 END, CASE WHEN g % 10 = 0 THEN 1200 ELSE 0 END
FROM generate_series(1, 3000) g;
ALTER TABLE factures ENABLE TRIGGER factures_garde_emission;
-- 2 000 bordereaux de l'établissement A sur deux ans (délai du visa calculé par sa contrainte)
INSERT INTO bordereaux_detaxe (societe_id, etablissement_id, numero, total_ttc, premier_ticket_le, dernier_ticket_le, visa_au_plus_tard_le, note_par, note_par_nom)
SELECT 1, 1, 'BDX-G' || g, 12000, d, d, (date_trunc('month', d::timestamp) + interval '4 months' - interval '1 day')::date, 1, 'Vendeur A'
FROM (SELECT g, (now() AT TIME ZONE 'Europe/Paris')::date - (g % 700) AS d FROM generate_series(1, 2000) g) x;
-- 1 500 visas (trois bordereaux sur quatre) et 100 annulations (un sur vingt, sans visa), posés en superutilisateur
INSERT INTO visas_detaxe (societe_id, etablissement_id, bordereau_detaxe_id, date_visa, note_par, note_par_nom)
SELECT 1, 1, b.id, b.dernier_ticket_le, 1, 'Vendeur A' FROM bordereaux_detaxe b WHERE b.etablissement_id = 1 AND b.numero LIKE 'BDX-G%' AND substr(b.numero, 6)::int % 4 <> 0;
INSERT INTO annulations_bordereau_detaxe (societe_id, etablissement_id, bordereau_detaxe_id, date_annulation, annulee_par, annulee_par_nom)
SELECT 1, 1, b.id, b.premier_ticket_le, 1, 'Vendeur A' FROM bordereaux_detaxe b WHERE b.etablissement_id = 1 AND b.numero LIKE 'BDX-G%' AND substr(b.numero, 6)::int % 20 = 0;
SELECT essai.egal((SELECT count(*) FROM visas_detaxe v JOIN bordereaux_detaxe b ON b.etablissement_id = v.etablissement_id AND b.id = v.bordereau_detaxe_id WHERE b.numero LIKE 'BDX-G%'), 1500, 'volume : 1 500 visas');
SELECT essai.egal((SELECT count(*) FROM annulations_bordereau_detaxe a JOIN bordereaux_detaxe b ON b.etablissement_id = a.etablissement_id AND b.id = a.bordereau_detaxe_id WHERE b.numero LIKE 'BDX-G%'), 100, 'volume : 100 annulations');
ANALYZE factures; ANALYZE bordereaux_detaxe; ANALYZE visas_detaxe; ANALYZE annulations_bordereau_detaxe;
SELECT essai.egal((SELECT (count(*) > 0)::int FROM factures WHERE etablissement_id = 3), 1, 'lectures fournies : B a ses factures (essai d''isolation non vide)');
SET ROLE piliqi_app;
SELECT set_config('piliqi.societe_id', '1', false), set_config('piliqi.etablissement_id', '1', false),
       set_config('piliqi.etablissements_lisibles', '1', false), set_config('piliqi.etablissements_ecriture', '1', false);
SELECT essai.plan('SELECT id FROM factures WHERE etablissement_id = 1 AND date_emission IS NOT NULL ORDER BY date_emission DESC, id DESC LIMIT 6',
  'factures_liste_idx', 'DernieresVentes : six derniers documents émis de l''établissement, brouillons sautés par l''index');
SELECT essai.plan(format('SELECT id FROM factures WHERE etablissement_id = 1 AND cree_par = %s AND date_emission IS NOT NULL ORDER BY date_emission DESC, id DESC LIMIT 6', :vendeur_v),
  'factures_vendeur_idx', 'DernieresVentes : d''un vendeur (400 brouillons et 3 000 émises)');
SELECT essai.egal((SELECT count(*) FROM (SELECT id FROM factures WHERE etablissement_id = 1 AND cree_par = :vendeur_v AND date_emission IS NOT NULL ORDER BY date_emission DESC, id DESC LIMIT 6) x),
  6, 'DernieresVentes : six documents émis du vendeur, aucun brouillon');
SELECT essai.plan('SELECT id FROM factures WHERE etablissement_id = 1 AND restant_du > 0 AND numero IS NOT NULL ORDER BY date_echeance, id LIMIT 5',
  'factures_a_encaisser_idx', 'FacturesAEncaisser : cinq premières de l''établissement par échéance');
SELECT essai.plan(format('SELECT id FROM factures WHERE etablissement_id = 1 AND cree_par = %s AND restant_du > 0 AND numero IS NOT NULL ORDER BY date_echeance, id LIMIT 5', :vendeur_v),
  'factures_a_encaisser_vendeur_idx', 'FacturesAEncaisser : d''un vendeur, sur l''index partiel des siennes encore dues');
SELECT essai.egal((SELECT count(*) FROM factures WHERE etablissement_id = 1 AND cree_par = :vendeur_v AND restant_du > 0 AND numero IS NOT NULL),
  300, 'FacturesAEncaisser : 300 factures dues du vendeur sur 3 000 émises');
SELECT essai.plan_sans_parcours('SELECT b.id FROM bordereaux_detaxe b WHERE b.etablissement_id = 1
    AND b.visa_au_plus_tard_le BETWEEN (now() AT TIME ZONE ''Europe/Paris'')::date AND (now() AT TIME ZONE ''Europe/Paris'')::date + 30
    AND NOT EXISTS (SELECT 1 FROM visas_detaxe v WHERE v.etablissement_id = b.etablissement_id AND v.bordereau_detaxe_id = b.id)
    AND NOT EXISTS (SELECT 1 FROM annulations_bordereau_detaxe a WHERE a.etablissement_id = b.etablissement_id AND a.bordereau_detaxe_id = b.id)
    ORDER BY b.visa_au_plus_tard_le, b.id LIMIT 5',
  ARRAY['bordereaux_detaxe_a_viser_idx', 'visas_detaxe_un_par_bordereau', 'annulations_bordereau_detaxe_une_par_bordereau'],
  'PreuvesEtVisasASuivre : bordereaux dont le visa approche, sans visa ni annulation (1 500 visas, 100 annulations)');
SELECT essai.egal((SELECT count(*) FROM (SELECT b.id FROM bordereaux_detaxe b WHERE b.etablissement_id = 1
    AND b.visa_au_plus_tard_le BETWEEN (now() AT TIME ZONE 'Europe/Paris')::date AND (now() AT TIME ZONE 'Europe/Paris')::date + 30
    AND NOT EXISTS (SELECT 1 FROM visas_detaxe v WHERE v.etablissement_id = b.etablissement_id AND v.bordereau_detaxe_id = b.id)
    AND NOT EXISTS (SELECT 1 FROM annulations_bordereau_detaxe a WHERE a.etablissement_id = b.etablissement_id AND a.bordereau_detaxe_id = b.id)
    ORDER BY b.visa_au_plus_tard_le, b.id LIMIT 5) x WHERE EXISTS (SELECT 1 FROM visas_detaxe v WHERE v.etablissement_id = 1 AND v.bordereau_detaxe_id = x.id)
  OR EXISTS (SELECT 1 FROM annulations_bordereau_detaxe a WHERE a.etablissement_id = 1 AND a.bordereau_detaxe_id = x.id)), 0, 'PreuvesEtVisasASuivre : aucun bordereau visé ou annulé');
SELECT essai.egal((SELECT count(*) FROM factures WHERE etablissement_id = 3), 0, 'lectures fournies : rien d''un autre établissement sous la portée de A');
RESET ROLE;
\echo '--- Auteur d''une ligne : un compte de cet établissement (comptes-et-equipe.md:72, :77 ; garde_auteur_de_l_etablissement) ---'
RESET ROLE;
INSERT INTO users (societe_id, role_societe, name) VALUES (1, 'administrateur', 'Administrateur de tous') RETURNING id AS adm_tous \gset
INSERT INTO users (societe_id, role_societe, name) VALUES (1, 'administrateur', 'Administrateur de A') RETURNING id AS adm_a \gset
INSERT INTO users (societe_id, role_societe, name) VALUES (1, 'administrateur', 'Administrateur X') RETURNING id AS adm_x \gset
INSERT INTO users (societe_id, role_societe, name) VALUES (1, 'administrateur', 'Administrateur Y') RETURNING id AS adm_y \gset
INSERT INTO users (societe_id, role_societe, name) VALUES (1, 'administrateur', 'Administrateur Z') RETURNING id AS adm_z \gset
INSERT INTO users (societe_id, role_societe, name) VALUES (1, 'administrateur', 'Administrateur W1') RETURNING id AS adm_w1 \gset
INSERT INTO users (societe_id, role_societe, name) VALUES (1, 'administrateur', 'Administrateur W2') RETURNING id AS adm_w2 \gset
INSERT INTO affectations (societe_id, user_id, etablissement_id, role) VALUES
  (1, :adm_tous, NULL, NULL), (1, :adm_a, 1, NULL), (1, :adm_x, NULL, NULL), (1, :adm_y, NULL, NULL), (1, :adm_z, NULL, NULL), (1, :adm_w1, NULL, NULL), (1, :adm_w2, NULL, NULL);
SELECT id AS bdx1 FROM bordereaux_detaxe WHERE etablissement_id = 1 AND numero = 'BDX-1' \gset
SELECT id AS preuve_annulable FROM preuves_operation WHERE etablissement_id = 1 AND reference = '26FR0001' \gset
SET ROLE piliqi_app;
SELECT set_config('piliqi.societe_id', '1', false), set_config('piliqi.etablissement_id', '1', false),
       set_config('piliqi.etablissements_lisibles', '1,2', false), set_config('piliqi.etablissements_ecriture', '1,2', false);
\echo 'Refusés : un vendeur de A2 cité dans A, sur chacune des six tables qui nomment un auteur'
SELECT essai.refus_motif($$INSERT INTO factures (societe_id, etablissement_id, nature_document, type_client, client_id, cree_par, cree_par_nom) VALUES (1, 1, 'facture', 'particulier', 1, 5, 'Vendeur A2')$$,
  'n''écrit pas dans cet établissement', 'facture de A au nom d''un vendeur de A2');
SELECT essai.refus_motif($$INSERT INTO preuves_operation (societe_id, etablissement_id, facture_id, type, reference, date_document, emetteur, note_par, note_par_nom) VALUES (1, 1, 1, 'mrn', '26FR0002', '2026-12-01', 'Douane', 5, 'Vendeur A2')$$,
  'n''écrit pas dans cet établissement', 'preuve de A notée par un vendeur de A2');
SELECT essai.refus_motif(format($$INSERT INTO annulations_preuve_operation (societe_id, etablissement_id, preuve_operation_id, motif, annulee_par, annulee_par_nom) VALUES (1, 1, %s, 'Erreur', 5, 'Vendeur A2')$$, :preuve_annulable),
  'n''écrit pas dans cet établissement', 'annulation d''une preuve de A par un vendeur de A2');
SELECT essai.refus_motif($$INSERT INTO bordereaux_detaxe (societe_id, etablissement_id, numero, total_ttc, premier_ticket_le, dernier_ticket_le, visa_au_plus_tard_le, note_par, note_par_nom) VALUES (1, 1, 'BDX-AUT', 100, '2026-12-01', '2026-12-01', '2027-03-31', 5, 'Vendeur A2')$$,
  'n''écrit pas dans cet établissement', 'bordereau de A noté par un vendeur de A2');
SELECT essai.refus_motif(format($$INSERT INTO annulations_bordereau_detaxe (societe_id, etablissement_id, bordereau_detaxe_id, date_annulation, annulee_par, annulee_par_nom) VALUES (1, 1, %s, (now() AT TIME ZONE 'Europe/Paris')::date, 5, 'Vendeur A2')$$, :bdx1),
  'n''écrit pas dans cet établissement', 'annulation d''un bordereau de A par un vendeur de A2');
SELECT essai.refus_motif(format($$INSERT INTO visas_detaxe (societe_id, etablissement_id, bordereau_detaxe_id, date_visa, note_par, note_par_nom) VALUES (1, 1, %s, (now() AT TIME ZONE 'Europe/Paris')::date, 5, 'Vendeur A2')$$, :bdx1),
  'n''écrit pas dans cet établissement', 'visa d''un bordereau de A par un vendeur de A2');
\echo 'Acceptés dans A : vendeur de A, administrateur de tous, administrateur de A ; refusé : administrateur de A dans A2'
INSERT INTO factures (societe_id, etablissement_id, nature_document, type_client, client_id, cree_par, cree_par_nom, notes) VALUES (1, 1, 'facture', 'particulier', 1, 1, 'Vendeur A', 'auteurs : vendeur de A') RETURNING id AS brouillon_auteur \gset
INSERT INTO factures (societe_id, etablissement_id, nature_document, type_client, client_id, cree_par, cree_par_nom, notes) VALUES (1, 1, 'facture', 'particulier', 1, :adm_tous, 'Administrateur de tous', 'auteurs : administrateur de tous dans A');
INSERT INTO factures (societe_id, etablissement_id, nature_document, type_client, client_id, cree_par, cree_par_nom, notes) VALUES (1, 1, 'facture', 'particulier', 1, :adm_a, 'Administrateur de A', 'auteurs : administrateur de A dans A');
INSERT INTO factures (societe_id, etablissement_id, nature_document, type_client, client_id, cree_par, cree_par_nom, notes) VALUES (1, 2, 'facture', 'particulier', 2, :adm_tous, 'Administrateur de tous', 'auteurs : administrateur de tous dans A2');
SELECT essai.egal((SELECT count(*) FROM factures WHERE notes LIKE 'auteurs : %'), 4, 'vendeur de A et administrateurs de leur portée : quatre brouillons acceptés');
SELECT essai.refus_motif(format($$INSERT INTO factures (societe_id, etablissement_id, nature_document, type_client, client_id, cree_par, cree_par_nom) VALUES (1, 2, 'facture', 'particulier', 2, %s, 'Administrateur de A')$$, :adm_a),
  'n''écrit pas dans cet établissement', 'administrateur de A seul : refusé dans A2, hors de sa portée');
SELECT essai.refus_motif(format($$UPDATE factures SET cree_par = 5, cree_par_nom = 'Vendeur A2' WHERE id = %s$$, :brouillon_auteur),
  'n''écrit pas dans cet établissement', 'auteur d''un brouillon de A changé pour un vendeur de A2');
\echo 'Propriétaire : facture là où il a coché « Je vends moi-même ici » (A2) ; preuve sans la case (A), car noter une preuve ne vend pas'
INSERT INTO factures (societe_id, etablissement_id, nature_document, type_client, client_id, cree_par, cree_par_nom, notes) VALUES (1, 2, 'facture', 'particulier', 2, 2, 'Propriétaire A', 'propriétaire avec la case dans A2');
INSERT INTO preuves_operation (societe_id, etablissement_id, facture_id, type, reference, date_document, emetteur, note_par, note_par_nom) VALUES (1, 1, 1, 'mrn', '26FR0003', '2026-12-01', 'Douane', 2, 'Propriétaire A');
SELECT essai.egal((SELECT count(*) FROM factures WHERE notes = 'propriétaire avec la case dans A2') + (SELECT count(*) FROM preuves_operation WHERE reference = '26FR0003' AND note_par = 2), 2,
  'propriétaire : facture dans A2 (case cochée) et preuve dans A (sans la case) acceptées');
RESET ROLE;
\echo 'Cabinet : le membre du cabinet affecté à l''établissement du cabinet y facture ; un membre sans affectation, non'
SET ROLE piliqi_app;
SELECT set_config('piliqi.societe_id', :'cab', false), set_config('piliqi.etablissement_id', :'etab_cab', false),
       set_config('piliqi.etablissements_lisibles', :'etab_cab', false), set_config('piliqi.etablissements_ecriture', :'etab_cab', false);
INSERT INTO factures (societe_id, etablissement_id, nature_document, type_client, client_id, cree_par, cree_par_nom, notes) VALUES (:cab, :etab_cab, 'facture', 'professionnel', :client_dossier, :u_chef, 'Chef de mission', 'membre du cabinet affecté');
SELECT essai.egal((SELECT count(*) FROM factures WHERE notes = 'membre du cabinet affecté'), 1, 'membre du cabinet affecté à l''établissement de son cabinet : accepté');
SELECT essai.refus_motif(format($$INSERT INTO factures (societe_id, etablissement_id, nature_document, type_client, client_id, cree_par, cree_par_nom) VALUES (%s, %s, 'facture', 'professionnel', %s, %s, 'Hors de l''équipe')$$, :cab, :etab_cab, :client_dossier, :u_hors),
  'n''écrit pas dans cet établissement', 'membre du cabinet sans affectation à cet établissement : refusé');
RESET ROLE;
\echo 'La clé (societe_id, cree_par) refuse aussi, seule, un compte d''une autre société (garde désactivée le temps de l''essai)'
BEGIN;
ALTER TABLE factures DISABLE TRIGGER factures_auteur;
SELECT essai.refus_motif($$INSERT INTO factures (societe_id, etablissement_id, nature_document, type_client, client_id, cree_par, cree_par_nom) VALUES (2, 3, 'ticket', 'particulier', 6, 1, 'X')$$, 'factures_cree_par_fk', 'clé (societe_id, cree_par) : vendeur de la société 1 dans B');
ROLLBACK;

\echo '--- Administrateur devenu membre (comptes-et-equipe.md:77) : ce qu''il a écrit avant n''est pas signalé, la requête est datée ---'
SET ROLE piliqi_app;
SELECT set_config('piliqi.societe_id', '1', false), set_config('piliqi.etablissement_id', '2', false),
       set_config('piliqi.etablissements_lisibles', '1,2', false), set_config('piliqi.etablissements_ecriture', '1,2', false);
INSERT INTO factures (societe_id, etablissement_id, nature_document, type_client, client_id, cree_par, cree_par_nom, notes) VALUES (1, 2, 'facture', 'particulier', 2, :adm_x, 'Administrateur X', 'X administrateur, dans A2');
RESET ROLE;
SELECT pg_sleep(0.02);
-- Changement de rôle (action d'etablissement/equipe-de-l-etablissement) : compte verrouillé, affectations d'administrateur
-- supprimées, affectation de vendeur de A écrite (created_at pris après le verrou), rôle de société changé.
BEGIN;
SELECT 1 AS verrou FROM users WHERE id = :adm_x FOR UPDATE \gset
DELETE FROM affectations WHERE user_id = :adm_x;
INSERT INTO affectations (societe_id, user_id, etablissement_id, role, created_at) VALUES (1, :adm_x, 1, 'vendeur', clock_timestamp());
UPDATE users SET role_societe = 'membre' WHERE id = :adm_x;
COMMIT;
SET ROLE piliqi_controle;
SELECT essai.egal((SELECT count(*) FROM factures t JOIN affectations a ON a.societe_id = t.societe_id AND a.user_id = t.cree_par AND a.role IS NOT NULL
  WHERE a.etablissement_id <> t.etablissement_id AND t.created_at >= a.created_at AND t.cree_par = :adm_x), 0, 'requête datée : la facture de A2 écrite par X administrateur n''est pas signalée');
SELECT essai.egal((SELECT count(*) FROM factures t JOIN affectations a ON a.user_id = t.cree_par AND a.role IS NOT NULL
  WHERE a.etablissement_id <> t.etablissement_id AND t.cree_par = :adm_x), 1, 'contre-essai : la requête de cahier/2, sans date, la signalerait à tort');
RESET ROLE;
SET ROLE piliqi_app;
SELECT essai.refus_motif(format($$INSERT INTO factures (societe_id, etablissement_id, nature_document, type_client, client_id, cree_par, cree_par_nom) VALUES (1, 2, 'facture', 'particulier', 2, %s, 'X')$$, :adm_x),
  'n''écrit pas dans cet établissement', 'X devenu vendeur de A : refusé dans A2');
INSERT INTO factures (societe_id, etablissement_id, nature_document, type_client, client_id, cree_par, cree_par_nom, notes) VALUES (1, 1, 'facture', 'particulier', 1, :adm_x, 'X', 'X vendeur, dans A');
SELECT essai.egal((SELECT count(*) FROM factures WHERE notes = 'X vendeur, dans A'), 1, 'X devenu vendeur de A : accepté dans A');
RESET ROLE;

\echo '--- Défauts glissés exprès (superutilisateur, déclencheurs et clés désactivés, puis annulés) : chaque requête les trouve ---'
BEGIN;
SET LOCAL session_replication_role = replica;
INSERT INTO factures (societe_id, etablissement_id, nature_document, type_client, client_id, cree_par, cree_par_nom) VALUES (1, 2, 'facture', 'particulier', 2, :adm_x, 'X');
INSERT INTO preuves_operation (societe_id, etablissement_id, facture_id, type, reference, date_document, emetteur, note_par, note_par_nom) VALUES (1, 1, 1, 'mrn', 'GLISSEE', '2026-12-01', 'Douane', 5, 'Vendeur A2');
INSERT INTO annulations_preuve_operation (societe_id, etablissement_id, preuve_operation_id, motif, annulee_par, annulee_par_nom)
  SELECT 1, 1, id, 'Glissée', 5, 'Vendeur A2' FROM preuves_operation WHERE reference = 'GLISSEE';
INSERT INTO bordereaux_detaxe (societe_id, etablissement_id, numero, total_ttc, premier_ticket_le, dernier_ticket_le, visa_au_plus_tard_le, note_par, note_par_nom) VALUES (1, 1, 'BDX-GLISSE', 100, '2026-12-01', '2026-12-01', '2027-03-31', 5, 'Vendeur A2');
INSERT INTO annulations_bordereau_detaxe (societe_id, etablissement_id, bordereau_detaxe_id, date_annulation, annulee_par, annulee_par_nom, created_at)
  SELECT 1, 1, id, '2026-12-01', 1, 'Vendeur A', now() - interval '1 minute' FROM bordereaux_detaxe WHERE numero = 'BDX-GLISSE';
INSERT INTO visas_detaxe (societe_id, etablissement_id, bordereau_detaxe_id, date_visa, note_par, note_par_nom) SELECT 1, 1, id, '2026-12-01', 5, 'Vendeur A2' FROM bordereaux_detaxe WHERE numero = 'BDX-GLISSE';
INSERT INTO factures (societe_id, etablissement_id, nature_document, type_client, client_id, cree_par, cree_par_nom) VALUES (1, 1, 'facture', 'particulier', 1, 3, 'Comptable déclaré');
SET LOCAL session_replication_role = origin;
SET LOCAL ROLE piliqi_controle;
SELECT essai.egal((SELECT count(*) FROM factures t JOIN affectations a ON a.societe_id = t.societe_id AND a.user_id = t.cree_par AND a.role IS NOT NULL WHERE a.etablissement_id <> t.etablissement_id AND t.created_at >= a.created_at), 1, 'requête datée : facture de A2 écrite par X devenu vendeur de A, trouvée');
SELECT essai.egal((SELECT count(*) FROM preuves_operation t JOIN affectations a ON a.societe_id = t.societe_id AND a.user_id = t.note_par AND a.role IS NOT NULL WHERE a.etablissement_id <> t.etablissement_id AND t.created_at >= a.created_at), 1, 'requête datée : preuve de A notée par un vendeur de A2, trouvée');
SELECT essai.egal((SELECT count(*) FROM annulations_preuve_operation t JOIN affectations a ON a.societe_id = t.societe_id AND a.user_id = t.annulee_par AND a.role IS NOT NULL WHERE a.etablissement_id <> t.etablissement_id AND t.created_at >= a.created_at), 1, 'requête datée : annulation de preuve, trouvée');
SELECT essai.egal((SELECT count(*) FROM bordereaux_detaxe t JOIN affectations a ON a.societe_id = t.societe_id AND a.user_id = t.note_par AND a.role IS NOT NULL WHERE a.etablissement_id <> t.etablissement_id AND t.created_at >= a.created_at), 1, 'requête datée : bordereau, trouvé');
SELECT essai.egal((SELECT count(*) FROM annulations_bordereau_detaxe t JOIN affectations a ON a.societe_id = t.societe_id AND a.user_id = t.annulee_par AND a.role IS NOT NULL WHERE a.etablissement_id <> t.etablissement_id AND t.created_at >= a.created_at), 0, 'requête datée : annulation de bordereau par un vendeur de A dans A, non signalée');
SELECT essai.egal((SELECT count(*) FROM visas_detaxe t JOIN affectations a ON a.societe_id = t.societe_id AND a.user_id = t.note_par AND a.role IS NOT NULL WHERE a.etablissement_id <> t.etablissement_id AND t.created_at >= a.created_at), 1, 'requête datée : visa, trouvé');
SELECT essai.egal((SELECT count(*) FROM visas_detaxe v JOIN annulations_bordereau_detaxe t ON t.etablissement_id = v.etablissement_id AND t.bordereau_detaxe_id = v.bordereau_detaxe_id WHERE v.created_at > t.created_at), 1, 'visa d''un bordereau annulé avant lui : trouvé');
SELECT essai.egal((SELECT count(*) FROM factures f JOIN users u ON u.id = f.cree_par WHERE u.societe_id <> f.societe_id OR u.role_societe = 'expert_comptable'), 1, 'compte cité : facture au nom de l''expert-comptable déclaré, trouvée');
ROLLBACK;
BEGIN;
SET LOCAL session_replication_role = replica;
INSERT INTO annulations_bordereau_detaxe (societe_id, etablissement_id, bordereau_detaxe_id, date_annulation, annulee_par, annulee_par_nom, created_at)
  SELECT 1, 1, b.id, '2026-12-01', 5, 'Vendeur A2', now() FROM bordereaux_detaxe b WHERE b.etablissement_id = 1
    AND NOT EXISTS (SELECT 1 FROM annulations_bordereau_detaxe a WHERE a.etablissement_id = b.etablissement_id AND a.bordereau_detaxe_id = b.id) ORDER BY b.id LIMIT 1;
SET LOCAL session_replication_role = origin;
SELECT essai.egal((SELECT count(*) FROM annulations_bordereau_detaxe t JOIN affectations a ON a.societe_id = t.societe_id AND a.user_id = t.annulee_par AND a.role IS NOT NULL WHERE a.etablissement_id <> t.etablissement_id AND t.created_at >= a.created_at), 1, 'requête datée : annulation de bordereau par un vendeur de A2, trouvée');
ROLLBACK;
BEGIN;
ALTER TABLE lignes_facture DROP CONSTRAINT lignes_facture_etablissement_fk;
SELECT essai.egal((SELECT count(*) FROM (SELECT 'lignes_facture' AS t WHERE NOT EXISTS (SELECT 1 FROM pg_constraint c WHERE c.conrelid = 'lignes_facture'::regclass AND c.contype = 'f'
  AND c.confrelid = 'etablissements'::regclass AND c.convalidated)) x), 1, 'clé de sa portée : table sans clé vers etablissements, trouvée');
ROLLBACK;

\echo '--- Concurrence : écriture d''un administrateur pendant son passage à membre (groupe concurrence) ---'
SELECT essai.dblink_connect('autre', format('host=%s port=%s dbname=postgres user=postgres', :'sock', :'port'));
-- 1. Le changement de rôle d'Y tient le verrou : l'écriture d'Y dans A2 l'attend, puis est refusée.
SELECT essai.dblink_exec('autre', 'BEGIN');
SELECT essai.dblink_exec('autre', format('DO $x$ BEGIN PERFORM 1 FROM public.users WHERE id = %s FOR UPDATE; END $x$', :adm_y));
SELECT essai.dblink_exec('autre', format('DELETE FROM public.affectations WHERE user_id = %s', :adm_y));
SELECT essai.dblink_exec('autre', format('INSERT INTO public.affectations (societe_id, user_id, etablissement_id, role, created_at) VALUES (1, %s, 1, %L, clock_timestamp())', :adm_y, 'vendeur'));
SELECT essai.dblink_exec('autre', format('UPDATE public.users SET role_societe = %L WHERE id = %s', 'membre', :adm_y));
SET ROLE piliqi_app;
SET lock_timeout = '300ms';
SELECT essai.refus_motif(format($$INSERT INTO factures (societe_id, etablissement_id, nature_document, type_client, client_id, cree_par, cree_par_nom) VALUES (1, 2, 'facture', 'particulier', 2, %s, 'Y')$$, :adm_y),
  'lock timeout', 'écriture d''Y pendant son changement de rôle : elle attend le verrou du compte');
RESET lock_timeout;
RESET ROLE;
SELECT essai.dblink_exec('autre', 'COMMIT');
SET ROLE piliqi_app;
SELECT essai.refus_motif(format($$INSERT INTO factures (societe_id, etablissement_id, nature_document, type_client, client_id, cree_par, cree_par_nom) VALUES (1, 2, 'facture', 'particulier', 2, %s, 'Y')$$, :adm_y),
  'n''écrit pas dans cet établissement', 'après le changement validé : Y, vendeur de A, refusé dans A2');
RESET ROLE;
-- 2. L'écriture de Z tient le verrou : le changement de rôle de Z l'attend ; l'écriture, d'avant le changement, n'est pas signalée.
BEGIN;
SET LOCAL ROLE piliqi_app;
INSERT INTO factures (societe_id, etablissement_id, nature_document, type_client, client_id, cree_par, cree_par_nom, notes) VALUES (1, 2, 'facture', 'particulier', 2, :adm_z, 'Z', 'Z administrateur, dans A2');
RESET ROLE;
SELECT essai.egal((SELECT CASE WHEN essai.dblink_exec('autre', format('SET lock_timeout = %L; DO $x$ BEGIN PERFORM 1 FROM public.users WHERE id = %s FOR UPDATE; END $x$', '300ms', :adm_z), false) = 'ERROR'
  AND essai.dblink_error_message('autre') ILIKE '%lock timeout%' THEN 1 ELSE 0 END), 1, 'changement de rôle de Z pendant son écriture : il attend le verrou du compte');
COMMIT;
SELECT essai.dblink_exec('autre', format('RESET lock_timeout; BEGIN; SELECT 1 FROM public.users WHERE id = %s FOR UPDATE; DELETE FROM public.affectations WHERE user_id = %s;'
  ' INSERT INTO public.affectations (societe_id, user_id, etablissement_id, role, created_at) VALUES (1, %s, 1, %L, clock_timestamp()); UPDATE public.users SET role_societe = %L WHERE id = %s; COMMIT',
  :adm_z, :adm_z, :adm_z, 'vendeur', 'membre', :adm_z));
SET ROLE piliqi_controle;
SELECT essai.egal((SELECT count(*) FROM factures t JOIN affectations a ON a.societe_id = t.societe_id AND a.user_id = t.cree_par AND a.role IS NOT NULL
  WHERE a.etablissement_id <> t.etablissement_id AND t.created_at >= a.created_at AND t.cree_par = :adm_z), 0, 'Z : écriture faite avant le changement, non signalée');
RESET ROLE;
-- 3. Course : la transaction du changement commence avant l'écriture et prend le verrou après elle. Avec created_at =
--    now() (début de cette transaction), l'écriture serait signalée à tort (W1) ; avec clock_timestamp() pris après le
--    verrou, jamais (W2). D'où la demande faite à etablissement/equipe-de-l-etablissement (section 9).
SELECT essai.dblink_exec('autre', 'BEGIN');
SELECT essai.dblink_exec('autre', 'DO $x$ BEGIN PERFORM pg_sleep(0.05); END $x$');
BEGIN;
SET LOCAL ROLE piliqi_app;
INSERT INTO factures (societe_id, etablissement_id, nature_document, type_client, client_id, cree_par, cree_par_nom, notes) VALUES (1, 2, 'facture', 'particulier', 2, :adm_w1, 'W1', 'W1 administrateur, dans A2');
RESET ROLE;
SELECT essai.dblink_send_query('autre', format('DO $x$ BEGIN PERFORM 1 FROM public.users WHERE id = %s FOR UPDATE; DELETE FROM public.affectations WHERE user_id = %s;'
  ' INSERT INTO public.affectations (societe_id, user_id, etablissement_id, role, created_at) VALUES (1, %s, 1, %L, now()); UPDATE public.users SET role_societe = %L WHERE id = %s; END $x$',
  :adm_w1, :adm_w1, :adm_w1, 'vendeur', 'membre', :adm_w1));
COMMIT;
SELECT * FROM essai.dblink_get_result('autre') AS r(etat text);
SELECT * FROM essai.dblink_get_result('autre') AS r(etat text);
SELECT essai.dblink_exec('autre', 'COMMIT');
SELECT essai.dblink_exec('autre', 'BEGIN');
SELECT essai.dblink_exec('autre', 'DO $x$ BEGIN PERFORM pg_sleep(0.05); END $x$');
BEGIN;
SET LOCAL ROLE piliqi_app;
INSERT INTO factures (societe_id, etablissement_id, nature_document, type_client, client_id, cree_par, cree_par_nom, notes) VALUES (1, 2, 'facture', 'particulier', 2, :adm_w2, 'W2', 'W2 administrateur, dans A2');
RESET ROLE;
SELECT essai.dblink_send_query('autre', format('DO $x$ BEGIN PERFORM 1 FROM public.users WHERE id = %s FOR UPDATE; DELETE FROM public.affectations WHERE user_id = %s;'
  ' INSERT INTO public.affectations (societe_id, user_id, etablissement_id, role, created_at) VALUES (1, %s, 1, %L, clock_timestamp()); UPDATE public.users SET role_societe = %L WHERE id = %s; END $x$',
  :adm_w2, :adm_w2, :adm_w2, 'vendeur', 'membre', :adm_w2));
COMMIT;
SELECT * FROM essai.dblink_get_result('autre') AS r(etat text);
SELECT * FROM essai.dblink_get_result('autre') AS r(etat text);
SELECT essai.dblink_exec('autre', 'COMMIT');
-- 4. Course visa contre annulation d'un bordereau (règle : un avoir sur un ticket visé fait annuler son bordereau,
--    territoires-et-ventes-hors-de-france.md:109). L'annulation commence avant le visa et attend le verrou des tickets.
INSERT INTO bordereaux_detaxe (societe_id, etablissement_id, numero, total_ttc, premier_ticket_le, dernier_ticket_le, visa_au_plus_tard_le, note_par, note_par_nom)
VALUES (1, 1, 'BDX-6', 120000, (now() AT TIME ZONE 'Europe/Paris')::date, (now() AT TIME ZONE 'Europe/Paris')::date,
        (date_trunc('month', (now() AT TIME ZONE 'Europe/Paris')::date::timestamp) + interval '4 months' - interval '1 day')::date, 1, 'Vendeur A') RETURNING id AS bdx6 \gset
INSERT INTO tickets_bordereau_detaxe (societe_id, etablissement_id, bordereau_detaxe_id, facture_id) VALUES (1, 1, :bdx6, 3);
SELECT essai.dblink_exec('autre', 'BEGIN');
SELECT t0 AS debut_annulation FROM essai.dblink('autre', 'SELECT now()') AS r(t0 timestamptz) \gset
SELECT pg_sleep(0.05);
BEGIN;
SET LOCAL ROLE piliqi_app;
INSERT INTO visas_detaxe (societe_id, etablissement_id, bordereau_detaxe_id, date_visa, note_par, note_par_nom) VALUES (1, 1, :bdx6, (now() AT TIME ZONE 'Europe/Paris')::date, 1, 'Vendeur A');
RESET ROLE;
SELECT essai.dblink_send_query('autre', format('INSERT INTO public.annulations_bordereau_detaxe (societe_id, etablissement_id, bordereau_detaxe_id, date_annulation, annulee_par, annulee_par_nom) VALUES (1, 1, %s, (now() AT TIME ZONE %L)::date, 1, %L)',
  :bdx6, 'Europe/Paris', 'Vendeur A'));
SELECT pg_sleep(0.1);
SELECT essai.egal((SELECT count(*) FROM pg_stat_activity WHERE wait_event_type = 'Lock' AND query LIKE 'INSERT INTO public.annulations_bordereau_detaxe%'), 1, 'annulation en attente du verrou des tickets pendant le visa');
COMMIT;
SELECT * FROM essai.dblink_get_result('autre') AS r(etat text);
SELECT * FROM essai.dblink_get_result('autre') AS r(etat text);
SELECT essai.dblink_exec('autre', 'COMMIT');
SET ROLE piliqi_controle;
SELECT essai.egal((SELECT count(*) FROM visas_detaxe v JOIN annulations_bordereau_detaxe a ON a.etablissement_id = v.etablissement_id AND a.bordereau_detaxe_id = v.bordereau_detaxe_id
  WHERE v.bordereau_detaxe_id = :bdx6 AND :'debut_annulation'::timestamptz < v.created_at AND v.created_at < a.created_at), 1,
  'course : avec now() l''annulation serait datée d''avant le visa (signalé à tort) ; datée après le verrou, elle le suit');
SELECT essai.egal((SELECT count(*) FROM visas_detaxe v JOIN annulations_bordereau_detaxe t ON t.etablissement_id = v.etablissement_id AND t.bordereau_detaxe_id = v.bordereau_detaxe_id
  WHERE v.created_at > t.created_at), 0, 'course : « Visa d''un bordereau annulé » ne signale rien');
RESET ROLE;
SELECT essai.dblink_disconnect('autre');
-- 5. Contre-essai : sans la politique UPDATE de users, le verrou de la garde ne voit pas le compte et tout auteur est refusé.
BEGIN;
DROP POLICY users_verrou ON users;
SET LOCAL ROLE piliqi_app;
SELECT essai.refus_motif($$INSERT INTO factures (societe_id, etablissement_id, nature_document, type_client, client_id, cree_par, cree_par_nom) VALUES (1, 1, 'facture', 'particulier', 1, 1, 'Vendeur A')$$,
  'n''écrit pas dans cet établissement', 'sans politique UPDATE sur users : le vendeur de A lui-même est refusé (le verrou passe par elle)');
ROLLBACK;
SET ROLE piliqi_controle;
SELECT essai.egal((SELECT count(*) FROM factures t JOIN affectations a ON a.societe_id = t.societe_id AND a.user_id = t.cree_par AND a.role IS NOT NULL
  WHERE a.etablissement_id <> t.etablissement_id AND t.created_at >= a.created_at AND t.cree_par = :adm_w1), 1, 'W1 : affectation datée par now() (début de sa transaction) : écriture signalée à tort');
SELECT essai.egal((SELECT count(*) FROM factures t JOIN affectations a ON a.societe_id = t.societe_id AND a.user_id = t.cree_par AND a.role IS NOT NULL
  WHERE a.etablissement_id <> t.etablissement_id AND t.created_at >= a.created_at AND t.cree_par = :adm_w2), 0, 'W2 : affectation datée par clock_timestamp() après le verrou : rien de signalé');
RESET ROLE;
-- L'affectation de W1 redatée comme le veut la demande (clock_timestamp() après le verrou), pour le contrôle final.
UPDATE affectations SET created_at = clock_timestamp() WHERE user_id = :adm_w1;
SET ROLE piliqi_controle;
SELECT essai.egal((SELECT count(*) FROM factures t JOIN affectations a ON a.societe_id = t.societe_id AND a.user_id = t.cree_par AND a.role IS NOT NULL WHERE a.etablissement_id <> t.etablissement_id AND t.created_at >= a.created_at)
  + (SELECT count(*) FROM preuves_operation t JOIN affectations a ON a.societe_id = t.societe_id AND a.user_id = t.note_par AND a.role IS NOT NULL WHERE a.etablissement_id <> t.etablissement_id AND t.created_at >= a.created_at)
  + (SELECT count(*) FROM annulations_preuve_operation t JOIN affectations a ON a.societe_id = t.societe_id AND a.user_id = t.annulee_par AND a.role IS NOT NULL WHERE a.etablissement_id <> t.etablissement_id AND t.created_at >= a.created_at)
  + (SELECT count(*) FROM bordereaux_detaxe t JOIN affectations a ON a.societe_id = t.societe_id AND a.user_id = t.note_par AND a.role IS NOT NULL WHERE a.etablissement_id <> t.etablissement_id AND t.created_at >= a.created_at)
  + (SELECT count(*) FROM annulations_bordereau_detaxe t JOIN affectations a ON a.societe_id = t.societe_id AND a.user_id = t.annulee_par AND a.role IS NOT NULL WHERE a.etablissement_id <> t.etablissement_id AND t.created_at >= a.created_at)
  + (SELECT count(*) FROM visas_detaxe t JOIN affectations a ON a.societe_id = t.societe_id AND a.user_id = t.note_par AND a.role IS NOT NULL WHERE a.etablissement_id <> t.etablissement_id AND t.created_at >= a.created_at), 0, 'verifier, fin de l''essai : requête datée, six tables, toute la base');
SELECT essai.egal((SELECT count(*) FROM visas_detaxe v JOIN annulations_bordereau_detaxe t ON t.etablissement_id = v.etablissement_id AND t.bordereau_detaxe_id = v.bordereau_detaxe_id WHERE v.created_at > t.created_at), 0, 'verifier, fin de l''essai : aucun visa après l''annulation de son bordereau');
RESET ROLE;
\echo '=== Essais : tous passés ==='
