-- Essai du socle de la base de PILIQI (plan, commun/tables-de-la-base) sur une grappe PostgreSQL 18 jetable.
-- Il prouve les conventions communes (rôles, droits, contexte piliqi.*, modèle des politiques de chaque niveau,
-- clés composées, colonnes d'auteur, instants, uuid, contraintes nommées, déclencheurs communs et leur ordre,
-- verrous) et les fonctions communes de la base (sans_casse_ni_accents, forme_compacte, garde_ajout_seul,
-- garde_colonnes_figees, garde_auteur_de_l_etablissement, verrouiller_proprietaire_de_la_societe,
-- verrouiller_lien_du_cabinet, garde_auteur_avec_expert_comptable), la table unique des jetons, la chaîne du journal
-- d'audit et la forme des tables techniques de Laravel.
-- Les tables des autres parties sont des squelettes réduits aux colonnes que lisent les conventions.
-- Ordre : installation (superutilisateur), migrations (rôle des migrations), données de départ (superutilisateur
-- de l'essai, seul hors des conventions), essais (rôle de PILIQI), concurrence (deux connexions du rôle de PILIQI
-- par dblink), contrôle de l'isolation (rôle du contrôle). Chaque essai vérifie un nombre de lignes ou un refus et
-- son SQLSTATE ; un écart lève une erreur et arrête l'essai (ON_ERROR_STOP).
\set ON_ERROR_STOP on
\pset pager off
\pset footer off

-- Expressions du contexte, sous la forme de tables-de-la-base.md:129 (psql les recopie dans chaque politique)
\set S  'NULLIF(current_setting(''piliqi.societe_id'', true), '''')::bigint'
\set SE 'NULLIF(current_setting(''piliqi.societe_ecriture'', true), '''')::bigint'
\set EA 'NULLIF(current_setting(''piliqi.etablissement_id'', true), '''')::bigint'
\set OP 'NULLIF(current_setting(''piliqi.operateur_id'', true), '''')::bigint'
\set L  'string_to_array(NULLIF(current_setting(''piliqi.etablissements_lisibles'', true), ''''), '','')::bigint[]'
\set E  'string_to_array(NULLIF(current_setting(''piliqi.etablissements_ecriture'', true), ''''), '','')::bigint[]'
\set LA 'string_to_array(NULLIF(current_setting(''piliqi.liens_actifs'', true), ''''), '','')::bigint[]'
\set SC 'string_to_array(NULLIF(current_setting(''piliqi.societes_clientes'', true), ''''), '','')::bigint[]'

\echo '=== 0. Script d''installation de la base (superutilisateur) ==='
CREATE ROLE piliqi_migrations LOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE NOINHERIT NOREPLICATION NOBYPASSRLS;
CREATE ROLE piliqi_app LOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE NOINHERIT NOREPLICATION NOBYPASSRLS;
CREATE ROLE piliqi_controle LOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE NOINHERIT NOREPLICATION BYPASSRLS;
-- rôle de l'essai seulement : un rôle à qui l'on aurait donné UPDATE et DELETE par erreur, pour prouver les déclencheurs
CREATE ROLE essai_ecrivain LOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE NOINHERIT NOREPLICATION NOBYPASSRLS;
CREATE DATABASE essai_socle OWNER piliqi_migrations TEMPLATE template0 ENCODING 'UTF8'
  LOCALE_PROVIDER builtin BUILTIN_LOCALE 'C.UTF-8';
\c essai_socle postgres
REVOKE ALL ON DATABASE essai_socle FROM PUBLIC;
GRANT CONNECT ON DATABASE essai_socle TO piliqi_migrations, piliqi_app, piliqi_controle, essai_ecrivain;
REVOKE ALL ON SCHEMA public FROM PUBLIC;
GRANT USAGE ON SCHEMA public TO piliqi_app, piliqi_controle, essai_ecrivain;
ALTER DEFAULT PRIVILEGES FOR ROLE piliqi_migrations REVOKE EXECUTE ON FUNCTIONS FROM PUBLIC;
ALTER DEFAULT PRIVILEGES FOR ROLE piliqi_migrations GRANT SELECT ON TABLES TO piliqi_controle;
ALTER DEFAULT PRIVILEGES FOR ROLE piliqi_migrations GRANT SELECT ON SEQUENCES TO piliqi_controle;
-- Extensions (tables-de-la-base.md:191) : leurs fonctions appartiennent au superutilisateur, avec EXECUTE à PUBLIC ;
-- lui seul peut le retirer (tables-de-la-base.md:168) : il les crée ici, puis retire ce droit à chacune
CREATE EXTENSION IF NOT EXISTS pg_trgm SCHEMA public;
CREATE EXTENSION IF NOT EXISTS btree_gin SCHEMA public;
DO $$
DECLARE f regprocedure;
BEGIN
  FOR f IN SELECT p.oid::regprocedure FROM pg_proc p JOIN pg_depend d ON d.classid = 'pg_proc'::regclass AND d.objid = p.oid
            AND d.deptype = 'e' JOIN pg_extension x ON x.oid = d.refobjid WHERE x.extname IN ('pg_trgm', 'btree_gin') LOOP
    EXECUTE format('REVOKE EXECUTE ON FUNCTION %s FROM PUBLIC', f);
  END LOOP;
END $$;

-- Outils de l'essai (schéma essai, hors de PILIQI) : vérifications, refus attendus, contexte, deux connexions
CREATE SCHEMA essai;
CREATE EXTENSION dblink SCHEMA essai;
CREATE FUNCTION essai.verifie(ok boolean, libelle text) RETURNS text LANGUAGE plpgsql AS $$
BEGIN
  IF ok IS NOT TRUE THEN RAISE EXCEPTION 'ÉCHEC : %', libelle; END IF;
  RETURN 'OK : ' || libelle;
END $$;
CREATE FUNCTION essai.refus(requete text, attendu text, libelle text) RETURNS text LANGUAGE plpgsql AS $$
DECLARE etat text := 'aucun'; message text := '';
BEGIN
  BEGIN
    EXECUTE requete;
  EXCEPTION WHEN OTHERS THEN
    etat := SQLSTATE; message := SQLERRM;
  END;
  IF etat IS DISTINCT FROM attendu THEN
    RAISE EXCEPTION 'ÉCHEC : % (attendu %, obtenu % %)', libelle, attendu, etat, message;
  END IF;
  RETURN 'OK : ' || libelle || ' [' || etat || ' ' || message || ']';
END $$;
CREATE FUNCTION essai.etat_de(requete text) RETURNS text LANGUAGE plpgsql AS $$
BEGIN
  EXECUTE requete;
  RETURN 'aucun';
EXCEPTION WHEN OTHERS THEN
  RETURN SQLSTATE || ' ' || SQLERRM;
END $$;
CREATE FUNCTION essai.compte(requete text) RETURNS bigint LANGUAGE plpgsql AS $$
DECLARE n bigint;
BEGIN
  EXECUTE 'SELECT count(*) FROM (' || requete || ') q' INTO n;
  RETURN n;
END $$;
CREATE FUNCTION essai.touchees(requete text) RETURNS bigint LANGUAGE plpgsql AS $$
DECLARE n bigint;
BEGIN
  EXECUTE requete;
  GET DIAGNOSTICS n = ROW_COUNT;
  RETURN n;
END $$;
CREATE FUNCTION essai.plan(requete text) RETURNS text LANGUAGE plpgsql AS $$
DECLARE l text; tout text := '';
BEGIN
  FOR l IN EXECUTE 'EXPLAIN (COSTS OFF) ' || requete LOOP tout := tout || l || E'\n'; END LOOP;
  RETURN tout;
END $$;
-- Pose du contexte d'une page : set_config(…, false) hors de toute transaction (tables-de-la-base.md:132)
CREATE FUNCTION essai.poser(s text, ea text, l text, e text, se text, la text DEFAULT '', sc text DEFAULT '', op text DEFAULT '')
  RETURNS text LANGUAGE sql AS $$
  SELECT concat_ws('|', set_config('piliqi.societe_id', s, false), set_config('piliqi.etablissement_id', ea, false),
    set_config('piliqi.etablissements_lisibles', l, false), set_config('piliqi.etablissements_ecriture', e, false),
    set_config('piliqi.societe_ecriture', se, false), set_config('piliqi.liens_actifs', la, false),
    set_config('piliqi.societes_clientes', sc, false), set_config('piliqi.operateur_id', op, false)) $$;
-- Changement de contexte d'un geste dans sa transaction : set_config(…, true) (tables-de-la-base.md:133)
CREATE FUNCTION essai.poser_dans_la_transaction(s text, ea text, l text, e text, se text, la text DEFAULT '', sc text DEFAULT '', op text DEFAULT '')
  RETURNS text LANGUAGE sql AS $$
  SELECT concat_ws('|', set_config('piliqi.societe_id', s, true), set_config('piliqi.etablissement_id', ea, true),
    set_config('piliqi.etablissements_lisibles', l, true), set_config('piliqi.etablissements_ecriture', e, true),
    set_config('piliqi.societe_ecriture', se, true), set_config('piliqi.liens_actifs', la, true),
    set_config('piliqi.societes_clientes', sc, true), set_config('piliqi.operateur_id', op, true)) $$;
CREATE FUNCTION essai.contexte() RETURNS text LANGUAGE sql AS $$
  SELECT concat_ws('|', current_setting('piliqi.societe_id', true), current_setting('piliqi.etablissement_id', true),
    current_setting('piliqi.etablissements_lisibles', true), current_setting('piliqi.etablissements_ecriture', true),
    current_setting('piliqi.societe_ecriture', true), current_setting('piliqi.liens_actifs', true),
    current_setting('piliqi.societes_clientes', true), current_setting('piliqi.operateur_id', true)) $$;
-- Une requête sur une connexion distante (dblink_exec refuse une requête qui rend des lignes) : rend 'aucun' ou l'erreur
CREATE FUNCTION essai.distant(conn text, requete text) RETURNS text LANGUAGE sql AS $$
  SELECT r FROM essai.dblink(conn, 'SELECT essai.etat_de(' || quote_literal(requete) || ')') AS t(r text) $$;
CREATE FUNCTION essai.distant_compte(conn text, requete text) RETURNS bigint LANGUAGE sql AS $$
  SELECT r::bigint FROM essai.dblink(conn, 'SELECT essai.compte(' || quote_literal(requete) || ')::text') AS t(r text) $$;
-- Contrôles de app:verifier-isolation : chaque requête rend une colonne de texte, une ligne par faute
CREATE TABLE essai.controles (code text PRIMARY KEY, libelle text NOT NULL, requete text NOT NULL);
CREATE FUNCTION essai.controler() RETURNS TABLE (code text, libelle text, lignes bigint, detail text) LANGUAGE plpgsql AS $$
DECLARE c record; n bigint; d text;
BEGIN
  FOR c IN SELECT * FROM essai.controles k ORDER BY k.code LOOP
    EXECUTE 'SELECT count(*), string_agg(f, E''\n'' ORDER BY f) FROM (' || c.requete || ') AS q(f)' INTO n, d;
    code := c.code; libelle := c.libelle; lignes := n; detail := d;
    RETURN NEXT;
  END LOOP;
END $$;
REVOKE ALL ON ALL FUNCTIONS IN SCHEMA essai FROM PUBLIC;
GRANT USAGE ON SCHEMA essai TO piliqi_migrations, piliqi_app, piliqi_controle, essai_ecrivain;
GRANT EXECUTE ON FUNCTION essai.verifie(boolean, text), essai.refus(text, text, text), essai.etat_de(text), essai.compte(text),
  essai.touchees(text), essai.plan(text), essai.poser(text, text, text, text, text, text, text, text),
  essai.poser_dans_la_transaction(text, text, text, text, text, text, text, text), essai.contexte()
  TO piliqi_migrations, piliqi_app, piliqi_controle, essai_ecrivain;
GRANT EXECUTE ON FUNCTION essai.controler() TO piliqi_controle;
GRANT SELECT ON essai.controles TO piliqi_controle;
SELECT datname, datlocprovider, datlocale, pg_encoding_to_char(encoding) AS codage FROM pg_database WHERE datname = 'essai_socle';

\echo '=== 1. Premières migrations (rôle des migrations, qui n''est pas superutilisateur) ==='
\c essai_socle piliqi_migrations
SELECT essai.verifie(NOT rolsuper AND NOT rolbypassrls, 'le rôle des migrations n''est ni superutilisateur ni BYPASSRLS')
  FROM pg_roles WHERE rolname = current_user;
-- 0000_00_00_000000 : fuseau par défaut de la base (cahier/2, 0-reglages-et-fonctions-de-la-base.md)
ALTER DATABASE essai_socle SET timezone TO 'UTC';
-- 0000_00_00_000001 : extensions (tables-de-la-base.md:191) ; le script d'installation les a créées, sans EXECUTE pour
-- PUBLIC sur leurs fonctions : IF NOT EXISTS n'y change rien ; sur une base installée sans elles, la migration les
-- crée avec EXECUTE à PUBLIC, et V05 le dit ; down() ne les retire jamais
CREATE EXTENSION IF NOT EXISTS pg_trgm;
CREATE EXTENSION IF NOT EXISTS btree_gin;
SELECT essai.verifie((SELECT array_agg(DISTINCT pg_get_userbyid(p.proowner)) FROM pg_proc p JOIN pg_depend d ON d.classid = 'pg_proc'::regclass
  AND d.objid = p.oid AND d.deptype = 'e' JOIN pg_extension x ON x.oid = d.refobjid WHERE x.extname IN ('pg_trgm', 'btree_gin')) = ARRAY['postgres']::name[]
  AND (SELECT array_agg(DISTINCT pg_get_userbyid(x.extowner)) FROM pg_extension x WHERE x.extname IN ('pg_trgm', 'btree_gin')) = ARRAY['postgres']::name[]
  AND NOT EXISTS (SELECT 1 FROM pg_proc p JOIN pg_depend d ON d.classid = 'pg_proc'::regclass AND d.objid = p.oid AND d.deptype = 'e'
    JOIN pg_extension x ON x.oid = d.refobjid WHERE x.extname IN ('pg_trgm', 'btree_gin')
      AND EXISTS (SELECT 1 FROM aclexplode(coalesce(p.proacl, acldefault('f', p.proowner))) a WHERE a.grantee = 0 AND a.privilege_type = 'EXECUTE')),
  'extensions du script d''installation : elles et leurs fonctions au superutilisateur, aucune fonction exécutable par PUBLIC, la migration n''y change rien');
-- 0000_00_00_000002 : fonctions communes qui ne lisent aucune table (tables-de-la-base.md:191)
CREATE OR REPLACE FUNCTION public.sans_casse_ni_accents(texte text) RETURNS text LANGUAGE sql IMMUTABLE STRICT PARALLEL SAFE AS $$ SELECT replace(replace(replace(replace(replace(replace(replace(replace(replace(replace(replace(replace(replace(replace(replace(lower(regexp_replace(normalize(texte, NFD), '[\u0300-\u036F\u1AB0-\u1AFF\u1DC0-\u1DFF\u20D0-\u20FF\uFE20-\uFE2F]', '', 'g')), 'æ', 'ae'), 'œ', 'oe'), 'ß', 'ss'), 'ø', 'o'), 'đ', 'd'), 'ð', 'd'), 'ħ', 'h'), 'ı', 'i'), 'ł', 'l'), 'ŀ', 'l'), 'ŧ', 't'), 'þ', 'th'), '’', ''''), '‘', ''''), 'ʼ', '''') $$;
CREATE OR REPLACE FUNCTION public.forme_compacte(texte text) RETURNS text LANGUAGE sql IMMUTABLE STRICT PARALLEL SAFE
  AS $$ SELECT upper(regexp_replace(texte, '[^0-9A-Za-z]', '', 'g')) $$;
-- Déclencheur commun des tables en ajout seul : refuse la modification, la suppression et le vidage, sauf au rôle
-- des migrations (fonctions d'effacement, remise à zéro des tests) ; SECURITY INVOKER (tables-de-la-base.md:179)
CREATE OR REPLACE FUNCTION public.garde_ajout_seul() RETURNS trigger
  LANGUAGE plpgsql SECURITY INVOKER SET search_path = pg_catalog, public, pg_temp AS $$
BEGIN
  IF current_user = 'piliqi_migrations' THEN
    RETURN CASE WHEN TG_LEVEL = 'STATEMENT' THEN NULL WHEN TG_OP = 'DELETE' THEN OLD ELSE NEW END;
  END IF;
  IF TG_OP = 'UPDATE' THEN
    RAISE EXCEPTION '% : table en ajout seul, modification refusée', TG_TABLE_NAME;
  ELSIF TG_OP = 'DELETE' THEN
    RAISE EXCEPTION '% : table en ajout seul, suppression refusée', TG_TABLE_NAME;
  END IF;
  RAISE EXCEPTION '% : table en ajout seul, vidage refusé', TG_TABLE_NAME;
END $$;
-- Déclencheur commun du figement : colonnes nommées en arguments (aucune : toute la ligne), condition dans le WHEN
-- du déclencheur ; refuse aussi la suppression et le vidage ; compare colonne par colonne les seules colonnes
-- nommées, jamais une colonne générée (tables-de-la-base.md:178, tables-de-la-base.md:179, tables-de-la-base.md:180)
CREATE OR REPLACE FUNCTION public.garde_colonnes_figees() RETURNS trigger
  LANGUAGE plpgsql SECURITY INVOKER SET search_path = pg_catalog, public, pg_temp AS $$
DECLARE
  ancienne jsonb;
  nouvelle jsonb;
  colonne text;
BEGIN
  IF current_user = 'piliqi_migrations' THEN
    RETURN CASE WHEN TG_LEVEL = 'STATEMENT' THEN NULL WHEN TG_OP = 'DELETE' THEN OLD ELSE NEW END;
  END IF;
  IF TG_OP = 'DELETE' THEN
    RAISE EXCEPTION '% : ligne figée, suppression refusée', TG_TABLE_NAME;
  ELSIF TG_OP = 'TRUNCATE' THEN
    RAISE EXCEPTION '% : lignes figées, vidage refusé', TG_TABLE_NAME;
  END IF;
  IF TG_NARGS = 0 THEN
    RAISE EXCEPTION '% : ligne figée, modification refusée', TG_TABLE_NAME;
  END IF;
  ancienne := to_jsonb(OLD);
  nouvelle := to_jsonb(NEW);
  FOREACH colonne IN ARRAY TG_ARGV LOOP
    IF NOT ancienne ? colonne THEN
      RAISE EXCEPTION '% : colonne figée inconnue (%)', TG_TABLE_NAME, colonne;
    END IF;
    IF ancienne -> colonne IS DISTINCT FROM nouvelle -> colonne THEN
      RAISE EXCEPTION '% : colonne % figée, modification refusée', TG_TABLE_NAME, colonne;
    END IF;
  END LOOP;
  RETURN NEW;
END $$;
REVOKE EXECUTE ON FUNCTION public.sans_casse_ni_accents(text), public.forme_compacte(text), public.garde_ajout_seul(),
  public.garde_colonnes_figees() FROM PUBLIC;
-- Fuseau d'un territoire (outillage.md:46), lu par jour_de_l_etablissement ; IMMUTABLE : la liste ne lit rien
CREATE OR REPLACE FUNCTION public.fuseau_du_territoire(p_territoire text) RETURNS text
  LANGUAGE sql IMMUTABLE STRICT PARALLEL SAFE AS $$
  SELECT CASE p_territoire
    WHEN 'metropole' THEN 'Europe/Paris' WHEN 'corse' THEN 'Europe/Paris'
    WHEN 'guadeloupe' THEN 'America/Guadeloupe' WHEN 'martinique' THEN 'America/Martinique'
    WHEN 'guyane' THEN 'America/Cayenne' WHEN 'reunion' THEN 'Indian/Reunion' WHEN 'mayotte' THEN 'Indian/Mayotte'
    WHEN 'saint_martin' THEN 'America/Marigot' WHEN 'saint_barthelemy' THEN 'America/St_Barthelemy'
    WHEN 'saint_pierre_et_miquelon' THEN 'America/Miquelon' END $$;
REVOKE EXECUTE ON FUNCTION public.fuseau_du_territoire(text) FROM PUBLIC;
GRANT EXECUTE ON FUNCTION public.fuseau_du_territoire(text) TO piliqi_app;
-- Fonctions du contexte (tables-de-la-base.md:191) : la liste fermée des huit réglages en un seul endroit ; une pose
-- de page (p_local faux, hors de toute transaction), une pose dans la transaction d'un geste (p_local vrai), un retrait
-- réglage par réglage ; aucune clause SET : une clause SET sur la fonction n'enlève rien à set_config(…, true)
CREATE OR REPLACE FUNCTION public.poser_le_contexte(p_societe text, p_etablissement text, p_lisibles text, p_ecriture text,
  p_societe_ecriture text, p_liens text, p_clientes text, p_operateur text, p_local boolean) RETURNS void
  LANGUAGE sql VOLATILE SECURITY INVOKER AS $$
  SELECT pg_catalog.set_config('piliqi.societe_id', coalesce(p_societe, ''), p_local),
    pg_catalog.set_config('piliqi.etablissement_id', coalesce(p_etablissement, ''), p_local),
    pg_catalog.set_config('piliqi.etablissements_lisibles', coalesce(p_lisibles, ''), p_local),
    pg_catalog.set_config('piliqi.etablissements_ecriture', coalesce(p_ecriture, ''), p_local),
    pg_catalog.set_config('piliqi.societe_ecriture', coalesce(p_societe_ecriture, ''), p_local),
    pg_catalog.set_config('piliqi.liens_actifs', coalesce(p_liens, ''), p_local),
    pg_catalog.set_config('piliqi.societes_clientes', coalesce(p_clientes, ''), p_local),
    pg_catalog.set_config('piliqi.operateur_id', coalesce(p_operateur, ''), p_local) $$;
CREATE OR REPLACE FUNCTION public.retirer_le_contexte() RETURNS void
  LANGUAGE plpgsql VOLATILE SECURITY INVOKER AS $$
BEGIN
  RESET piliqi.societe_id;
  RESET piliqi.etablissement_id;
  RESET piliqi.etablissements_lisibles;
  RESET piliqi.etablissements_ecriture;
  RESET piliqi.societe_ecriture;
  RESET piliqi.liens_actifs;
  RESET piliqi.societes_clientes;
  RESET piliqi.operateur_id;
END $$;
REVOKE EXECUTE ON FUNCTION public.poser_le_contexte(text, text, text, text, text, text, text, text, boolean),
  public.retirer_le_contexte() FROM PUBLIC;
GRANT EXECUTE ON FUNCTION public.poser_le_contexte(text, text, text, text, text, text, text, text, boolean),
  public.retirer_le_contexte() TO piliqi_app;
GRANT EXECUTE ON FUNCTION public.sans_casse_ni_accents(text), public.forme_compacte(text) TO piliqi_app;
-- Droits par défaut : une fonction créée après eux n'a aucun droit pour PUBLIC, sans REVOKE (tables-de-la-base.md:168)
CREATE OR REPLACE FUNCTION public.essai_droit_par_defaut() RETURNS integer LANGUAGE sql IMMUTABLE AS $$ SELECT 1 $$;
SELECT essai.verifie(NOT has_function_privilege('piliqi_app', 'public.essai_droit_par_defaut()', 'EXECUTE'),
  'droits par défaut sans IN SCHEMA : fonction créée ensuite sans droit pour PUBLIC');
DROP FUNCTION public.essai_droit_par_defaut();
SELECT essai.verifie(public.sans_casse_ni_accents('Crème brûlée, ŒUVRE Łódź ’t') = 'creme brulee, oeuvre lodz ''t',
  'sans_casse_ni_accents : casse, accents, ligatures, lettres barrées, apostrophes');
SELECT essai.verifie(public.forme_compacte('fa-2027/0012 é') = 'FA20270012', 'forme_compacte : lettres et chiffres seuls, en majuscules');

\echo '=== 2. Tables (squelettes des autres parties) et tables d''essai de chaque niveau ==='
-- Racine : societes (societe/identite)
CREATE TABLE societes (
  id bigint GENERATED ALWAYS AS IDENTITY,
  uuid uuid NOT NULL DEFAULT uuidv7(),
  denomination text NOT NULL,
  type_activite text NOT NULL,
  statut text NOT NULL,
  validee_le timestamptz(0) NULL,
  created_at timestamptz(0) NOT NULL,
  updated_at timestamptz(0) NOT NULL,
  CONSTRAINT societes_pkey PRIMARY KEY (id),
  CONSTRAINT societes_uuid_unique UNIQUE (uuid),
  CONSTRAINT societes_id_type_activite_unique UNIQUE (id, type_activite),
  CONSTRAINT societes_denomination_longueur CHECK (char_length(denomination) BETWEEN 1 AND 200),
  CONSTRAINT societes_type_activite_connu CHECK (type_activite IN ('entreprise', 'cabinet')),
  CONSTRAINT societes_statut_connu CHECK (statut IN ('active', 'suspendue', 'fermee'))
);
ALTER TABLE societes ENABLE ROW LEVEL SECURITY;
ALTER TABLE societes FORCE ROW LEVEL SECURITY;
CREATE POLICY societes_lecture ON societes FOR SELECT TO piliqi_app USING (id = :S);
CREATE POLICY societes_modification ON societes FOR UPDATE TO piliqi_app USING (id = :SE) WITH CHECK (id = :SE);
REVOKE ALL ON societes FROM PUBLIC;
GRANT SELECT ON societes TO piliqi_app;
GRANT UPDATE (denomination, statut, updated_at) ON societes TO piliqi_app;

-- Société : users (societe/comptes)
CREATE TABLE users (
  id bigint GENERATED ALWAYS AS IDENTITY,
  uuid uuid NOT NULL DEFAULT uuidv7(),
  societe_id bigint NOT NULL,
  role_societe text NOT NULL,
  nom text NOT NULL,
  statut text NOT NULL DEFAULT 'actif',
  created_at timestamptz(0) NOT NULL,
  updated_at timestamptz(0) NOT NULL,
  CONSTRAINT users_pkey PRIMARY KEY (id),
  CONSTRAINT users_societe_id_uuid_unique UNIQUE (societe_id, uuid),
  CONSTRAINT users_societe_id_id_unique UNIQUE (societe_id, id),
  CONSTRAINT users_role_societe_connu CHECK (role_societe IN ('proprietaire', 'administrateur', 'membre', 'membre_cabinet', 'expert_comptable')),
  CONSTRAINT users_nom_longueur CHECK (char_length(nom) BETWEEN 1 AND 120),
  CONSTRAINT users_statut_connu CHECK (statut IN ('actif', 'suspendu', 'retire')),
  CONSTRAINT users_societe_id_fk FOREIGN KEY (societe_id) REFERENCES societes (id) ON DELETE RESTRICT
);
CREATE UNIQUE INDEX users_un_proprietaire_par_societe ON users (societe_id) WHERE role_societe = 'proprietaire';
ALTER TABLE users ENABLE ROW LEVEL SECURITY;
ALTER TABLE users FORCE ROW LEVEL SECURITY;
CREATE POLICY users_lecture ON users FOR SELECT TO piliqi_app USING (societe_id = :S);
CREATE POLICY users_ajout ON users FOR INSERT TO piliqi_app WITH CHECK (societe_id = :SE);
CREATE POLICY users_modification ON users FOR UPDATE TO piliqi_app USING (societe_id = :SE) WITH CHECK (societe_id = :SE);
REVOKE ALL ON users FROM PUBLIC;
GRANT SELECT, INSERT ON users TO piliqi_app;
GRANT UPDATE (role_societe, nom, statut, updated_at) ON users TO piliqi_app;

-- Racine : etablissements (societe/etablissements)
CREATE TABLE etablissements (
  id bigint GENERATED ALWAYS AS IDENTITY,
  uuid uuid NOT NULL DEFAULT uuidv7(),
  societe_id bigint NOT NULL,
  nom text NOT NULL,
  territoire text NULL,
  created_at timestamptz(0) NOT NULL,
  updated_at timestamptz(0) NOT NULL,
  CONSTRAINT etablissements_pkey PRIMARY KEY (id),
  CONSTRAINT etablissements_societe_id_uuid_unique UNIQUE (societe_id, uuid),
  CONSTRAINT etablissements_societe_id_id_unique UNIQUE (societe_id, id),
  CONSTRAINT etablissements_nom_longueur CHECK (char_length(nom) BETWEEN 1 AND 120),
  CONSTRAINT etablissements_territoire_connu CHECK (territoire IS NULL OR territoire IN ('metropole', 'corse', 'guadeloupe',
    'martinique', 'reunion', 'guyane', 'mayotte', 'saint_martin', 'saint_barthelemy', 'saint_pierre_et_miquelon')),
  CONSTRAINT etablissements_societe_id_fk FOREIGN KEY (societe_id) REFERENCES societes (id) ON DELETE RESTRICT
);
ALTER TABLE etablissements ENABLE ROW LEVEL SECURITY;
ALTER TABLE etablissements FORCE ROW LEVEL SECURITY;
CREATE POLICY etablissements_lecture ON etablissements FOR SELECT TO piliqi_app USING (societe_id = :S AND id = ANY (:L));
CREATE POLICY etablissements_modification ON etablissements FOR UPDATE TO piliqi_app
  USING (societe_id = :S AND id = ANY (:E)) WITH CHECK (societe_id = :S AND id = ANY (:E));
REVOKE ALL ON etablissements FROM PUBLIC;
GRANT SELECT ON etablissements TO piliqi_app;
GRANT UPDATE (nom, updated_at) ON etablissements TO piliqi_app;

-- Société et établissement : affectations (etablissement/equipe-de-l-etablissement)
CREATE TABLE affectations (
  id bigint GENERATED ALWAYS AS IDENTITY,
  societe_id bigint NOT NULL,
  user_id bigint NOT NULL,
  etablissement_id bigint NULL,
  role text NULL,
  created_at timestamptz(0) NOT NULL,
  CONSTRAINT affectations_pkey PRIMARY KEY (id),
  CONSTRAINT affectations_societe_id_id_unique UNIQUE (societe_id, id),
  CONSTRAINT affectations_role_connu CHECK (role IS NULL OR role IN ('responsable', 'vendeur', 'observateur')),
  CONSTRAINT affectations_societe_id_user_id_fk FOREIGN KEY (societe_id, user_id) REFERENCES users (societe_id, id) ON DELETE RESTRICT,
  CONSTRAINT affectations_societe_id_etablissement_id_fk FOREIGN KEY (societe_id, etablissement_id) REFERENCES etablissements (societe_id, id) ON DELETE RESTRICT
);
CREATE INDEX affectations_societe_id_user_id_idx ON affectations (societe_id, user_id);
CREATE INDEX affectations_societe_id_etablissement_id_idx ON affectations (societe_id, etablissement_id);
ALTER TABLE affectations ENABLE ROW LEVEL SECURITY;
ALTER TABLE affectations FORCE ROW LEVEL SECURITY;
CREATE POLICY affectations_lecture ON affectations FOR SELECT TO piliqi_app
  USING (societe_id = :S AND (etablissement_id = ANY (:L) OR (etablissement_id IS NULL AND :EA IS NULL)));
REVOKE ALL ON affectations FROM PUBLIC;
GRANT SELECT ON affectations TO piliqi_app;

-- Racine : liens_cabinet (societe/cabinet-comptable), et ses tables de Lien
CREATE TABLE liens_cabinet (
  id bigint GENERATED ALWAYS AS IDENTITY,
  uuid uuid NOT NULL DEFAULT uuidv7(),
  societe_id bigint NOT NULL,
  cabinet_id bigint NULL,
  etat text NOT NULL,
  tous_les_etablissements boolean NOT NULL,
  created_at timestamptz(0) NOT NULL,
  updated_at timestamptz(0) NOT NULL,
  CONSTRAINT liens_cabinet_pkey PRIMARY KEY (id),
  CONSTRAINT liens_cabinet_societe_id_uuid_unique UNIQUE (societe_id, uuid),
  CONSTRAINT liens_cabinet_societe_id_id_unique UNIQUE (societe_id, id),
  CONSTRAINT liens_cabinet_societe_id_id_cabinet_id_unique UNIQUE (societe_id, id, cabinet_id),
  CONSTRAINT liens_cabinet_cabinet_id_id_societe_id_unique UNIQUE (cabinet_id, id, societe_id),
  CONSTRAINT liens_cabinet_etat_connu CHECK (etat IN ('actif', 'declare', 'fini')),
  CONSTRAINT liens_cabinet_societe_id_fk FOREIGN KEY (societe_id) REFERENCES societes (id) ON DELETE RESTRICT,
  CONSTRAINT liens_cabinet_cabinet_id_fk FOREIGN KEY (cabinet_id) REFERENCES societes (id) ON DELETE RESTRICT
);
CREATE INDEX liens_cabinet_uuid_idx ON liens_cabinet (uuid);
ALTER TABLE liens_cabinet ENABLE ROW LEVEL SECURITY;
ALTER TABLE liens_cabinet FORCE ROW LEVEL SECURITY;
CREATE POLICY liens_cabinet_lecture ON liens_cabinet FOR SELECT TO piliqi_app USING (societe_id = :S OR cabinet_id = :S);
CREATE POLICY liens_cabinet_ajout ON liens_cabinet FOR INSERT TO piliqi_app WITH CHECK (societe_id = :SE);
CREATE POLICY liens_cabinet_modification ON liens_cabinet FOR UPDATE TO piliqi_app
  USING (societe_id = :SE OR cabinet_id = :SE) WITH CHECK (societe_id = :SE OR cabinet_id = :SE);
REVOKE ALL ON liens_cabinet FROM PUBLIC;
GRANT SELECT, INSERT ON liens_cabinet TO piliqi_app;
GRANT UPDATE (etat, tous_les_etablissements, updated_at) ON liens_cabinet TO piliqi_app;

CREATE TABLE autorisations_cabinet (
  id bigint GENERATED ALWAYS AS IDENTITY,
  societe_id bigint NOT NULL,
  lien_id bigint NOT NULL,
  autorisation text NOT NULL,
  CONSTRAINT autorisations_cabinet_pkey PRIMARY KEY (id),
  CONSTRAINT autorisations_cabinet_societe_id_id_unique UNIQUE (societe_id, id),
  CONSTRAINT autorisations_cabinet_lien_autorisation_unique UNIQUE (societe_id, lien_id, autorisation),
  CONSTRAINT autorisations_cabinet_autorisation_longueur CHECK (char_length(autorisation) BETWEEN 1 AND 40),
  CONSTRAINT autorisations_cabinet_societe_id_lien_id_fk FOREIGN KEY (societe_id, lien_id) REFERENCES liens_cabinet (societe_id, id) ON DELETE RESTRICT
);
CREATE TABLE etablissements_cabinet (
  id bigint GENERATED ALWAYS AS IDENTITY,
  societe_id bigint NOT NULL,
  lien_id bigint NOT NULL,
  etablissement_id bigint NOT NULL,
  CONSTRAINT etablissements_cabinet_pkey PRIMARY KEY (id),
  CONSTRAINT etablissements_cabinet_societe_id_id_unique UNIQUE (societe_id, id),
  CONSTRAINT etablissements_cabinet_lien_etablissement_unique UNIQUE (societe_id, lien_id, etablissement_id),
  CONSTRAINT etablissements_cabinet_societe_id_lien_id_fk FOREIGN KEY (societe_id, lien_id) REFERENCES liens_cabinet (societe_id, id) ON DELETE RESTRICT,
  CONSTRAINT etablissements_cabinet_societe_id_etablissement_id_fk FOREIGN KEY (societe_id, etablissement_id) REFERENCES etablissements (societe_id, id) ON DELETE RESTRICT
);
CREATE INDEX etablissements_cabinet_societe_id_etablissement_id_idx ON etablissements_cabinet (societe_id, etablissement_id);
CREATE TABLE comptes_expert_comptable (
  id bigint GENERATED ALWAYS AS IDENTITY,
  societe_id bigint NOT NULL,
  lien_id bigint NOT NULL,
  user_id bigint NOT NULL,
  CONSTRAINT comptes_expert_comptable_pkey PRIMARY KEY (id),
  CONSTRAINT comptes_expert_comptable_societe_id_id_unique UNIQUE (societe_id, id),
  CONSTRAINT comptes_expert_comptable_lien_user_unique UNIQUE (societe_id, lien_id, user_id),
  CONSTRAINT comptes_expert_comptable_societe_id_lien_id_fk FOREIGN KEY (societe_id, lien_id) REFERENCES liens_cabinet (societe_id, id) ON DELETE RESTRICT,
  CONSTRAINT comptes_expert_comptable_societe_id_user_id_fk FOREIGN KEY (societe_id, user_id) REFERENCES users (societe_id, id) ON DELETE RESTRICT
);
CREATE INDEX comptes_expert_comptable_societe_id_user_id_idx ON comptes_expert_comptable (societe_id, user_id);
ALTER TABLE autorisations_cabinet ENABLE ROW LEVEL SECURITY;
ALTER TABLE autorisations_cabinet FORCE ROW LEVEL SECURITY;
ALTER TABLE etablissements_cabinet ENABLE ROW LEVEL SECURITY;
ALTER TABLE etablissements_cabinet FORCE ROW LEVEL SECURITY;
ALTER TABLE comptes_expert_comptable ENABLE ROW LEVEL SECURITY;
ALTER TABLE comptes_expert_comptable FORCE ROW LEVEL SECURITY;
-- Lien : la société cliente, et le cabinet par ses liens actifs (tables-de-la-base.md:36, tables-de-la-base.md:125)
CREATE POLICY autorisations_cabinet_lecture ON autorisations_cabinet FOR SELECT TO piliqi_app
  USING (societe_id = :S OR (lien_id = ANY (:LA) AND societe_id = ANY (:SC)));
CREATE POLICY comptes_expert_comptable_lecture ON comptes_expert_comptable FOR SELECT TO piliqi_app
  USING (societe_id = :S OR (lien_id = ANY (:LA) AND societe_id = ANY (:SC)));
-- Lien et établissement : les seuls établissements lisibles (tables-de-la-base.md:37)
CREATE POLICY etablissements_cabinet_lecture ON etablissements_cabinet FOR SELECT TO piliqi_app
  USING (societe_id = :S AND etablissement_id = ANY (:L));
REVOKE ALL ON autorisations_cabinet, etablissements_cabinet, comptes_expert_comptable FROM PUBLIC;
GRANT SELECT ON autorisations_cabinet, etablissements_cabinet, comptes_expert_comptable TO piliqi_app;

-- Cabinet : dossiers_cabinet (cabinet/dossiers) et equipes_dossier (cabinet/membres-et-equipes)
CREATE TABLE dossiers_cabinet (
  id bigint GENERATED ALWAYS AS IDENTITY,
  uuid uuid NOT NULL DEFAULT uuidv7(),
  societe_id bigint NOT NULL,
  type_societe text NOT NULL DEFAULT 'cabinet',
  lien_id bigint NOT NULL,
  client_societe_id bigint NOT NULL,
  CONSTRAINT dossiers_cabinet_pkey PRIMARY KEY (id),
  CONSTRAINT dossiers_cabinet_societe_id_uuid_unique UNIQUE (societe_id, uuid),
  CONSTRAINT dossiers_cabinet_societe_id_id_unique UNIQUE (societe_id, id),
  CONSTRAINT dossiers_cabinet_societe_id_lien_id_unique UNIQUE (societe_id, lien_id),
  CONSTRAINT dossiers_cabinet_type_societe_cabinet CHECK (type_societe = 'cabinet'),
  CONSTRAINT dossiers_cabinet_societe_id_type_societe_fk FOREIGN KEY (societe_id, type_societe) REFERENCES societes (id, type_activite) ON DELETE RESTRICT,
  CONSTRAINT dossiers_cabinet_lien_fk FOREIGN KEY (societe_id, lien_id, client_societe_id) REFERENCES liens_cabinet (cabinet_id, id, societe_id) ON DELETE RESTRICT
);
CREATE INDEX dossiers_cabinet_societe_id_lien_id_client_idx ON dossiers_cabinet (societe_id, lien_id, client_societe_id);
CREATE TABLE equipes_dossier (
  id bigint GENERATED ALWAYS AS IDENTITY,
  societe_id bigint NOT NULL,
  type_societe text NOT NULL DEFAULT 'cabinet',
  dossier_id bigint NOT NULL,
  user_id bigint NOT NULL,
  role text NOT NULL,
  CONSTRAINT equipes_dossier_pkey PRIMARY KEY (id),
  CONSTRAINT equipes_dossier_societe_id_id_unique UNIQUE (societe_id, id),
  CONSTRAINT equipes_dossier_dossier_user_unique UNIQUE (societe_id, dossier_id, user_id),
  CONSTRAINT equipes_dossier_type_societe_cabinet CHECK (type_societe = 'cabinet'),
  CONSTRAINT equipes_dossier_role_connu CHECK (role IN ('signataire', 'chef_de_mission', 'collaborateur_comptable', 'assistant', 'consultation')),
  CONSTRAINT equipes_dossier_societe_id_type_societe_fk FOREIGN KEY (societe_id, type_societe) REFERENCES societes (id, type_activite) ON DELETE RESTRICT,
  CONSTRAINT equipes_dossier_societe_id_dossier_id_fk FOREIGN KEY (societe_id, dossier_id) REFERENCES dossiers_cabinet (societe_id, id) ON DELETE RESTRICT,
  CONSTRAINT equipes_dossier_societe_id_user_id_fk FOREIGN KEY (societe_id, user_id) REFERENCES users (societe_id, id) ON DELETE RESTRICT
);
CREATE INDEX equipes_dossier_societe_id_type_societe_idx ON equipes_dossier (societe_id, type_societe);
CREATE INDEX equipes_dossier_societe_id_user_id_idx ON equipes_dossier (societe_id, user_id);
CREATE INDEX dossiers_cabinet_societe_id_type_societe_idx ON dossiers_cabinet (societe_id, type_societe);
ALTER TABLE dossiers_cabinet ENABLE ROW LEVEL SECURITY;
ALTER TABLE dossiers_cabinet FORCE ROW LEVEL SECURITY;
ALTER TABLE equipes_dossier ENABLE ROW LEVEL SECURITY;
ALTER TABLE equipes_dossier FORCE ROW LEVEL SECURITY;
CREATE POLICY dossiers_cabinet_lecture ON dossiers_cabinet FOR SELECT TO piliqi_app USING (societe_id = :S);
CREATE POLICY equipes_dossier_lecture ON equipes_dossier FOR SELECT TO piliqi_app USING (societe_id = :S);
REVOKE ALL ON dossiers_cabinet, equipes_dossier FROM PUBLIC;
GRANT SELECT ON dossiers_cabinet, equipes_dossier TO piliqi_app;

-- Site : taux_du_site (table d'essai du niveau Site)
CREATE TABLE taux_du_site (
  id bigint GENERATED ALWAYS AS IDENTITY,
  code text NOT NULL,
  taux smallint NOT NULL,
  CONSTRAINT taux_du_site_pkey PRIMARY KEY (id),
  CONSTRAINT taux_du_site_code_unique UNIQUE (code),
  CONSTRAINT taux_du_site_code_longueur CHECK (char_length(code) BETWEEN 1 AND 20),
  CONSTRAINT taux_du_site_taux_borne CHECK (taux BETWEEN 0 AND 10000)
);
REVOKE ALL ON taux_du_site FROM PUBLIC;
GRANT SELECT ON taux_du_site TO piliqi_app;

-- Technique : tables du cadre Laravel (tables-de-la-base.md:32), sans société ni sécurité au niveau des lignes
CREATE TABLE jobs (
  id bigint GENERATED ALWAYS AS IDENTITY,
  queue text NOT NULL,
  payload text NOT NULL,
  attempts smallint NOT NULL,
  reserved_at bigint NULL,
  available_at bigint NOT NULL,
  created_at bigint NOT NULL,
  CONSTRAINT jobs_pkey PRIMARY KEY (id),
  CONSTRAINT jobs_queue_longueur CHECK (char_length(queue) BETWEEN 1 AND 255),
  CONSTRAINT jobs_attempts_borne CHECK (attempts >= 0),
  CONSTRAINT jobs_instants_borne CHECK (reserved_at >= 0 AND available_at >= 0 AND created_at >= 0)
);
CREATE INDEX jobs_queue_id_idx ON jobs (queue, id);
CREATE TABLE failed_jobs (
  id bigint GENERATED ALWAYS AS IDENTITY,
  uuid uuid NOT NULL DEFAULT uuidv7(),
  connection text NOT NULL,
  queue text NOT NULL,
  payload text NOT NULL,
  exception text NOT NULL,
  failed_at timestamptz(0) NOT NULL,
  CONSTRAINT failed_jobs_pkey PRIMARY KEY (id),
  CONSTRAINT failed_jobs_uuid_unique UNIQUE (uuid),
  CONSTRAINT failed_jobs_connection_longueur CHECK (char_length(connection) BETWEEN 1 AND 255),
  CONSTRAINT failed_jobs_queue_longueur CHECK (char_length(queue) BETWEEN 1 AND 255)
);
CREATE INDEX failed_jobs_failed_at_idx ON failed_jobs (failed_at);
CREATE TABLE job_batches (
  id text NOT NULL,
  name text NOT NULL,
  total_jobs integer NOT NULL,
  pending_jobs integer NOT NULL,
  failed_jobs integer NOT NULL,
  failed_job_ids text NOT NULL,
  options text NOT NULL,
  cancelled_at bigint NULL,
  created_at bigint NOT NULL,
  finished_at bigint NULL,
  CONSTRAINT job_batches_pkey PRIMARY KEY (id),
  CONSTRAINT job_batches_id_longueur CHECK (char_length(id) BETWEEN 1 AND 255),
  CONSTRAINT job_batches_name_longueur CHECK (char_length(name) <= 255),
  CONSTRAINT job_batches_compteurs_borne CHECK (total_jobs >= 0 AND pending_jobs >= 0 AND failed_jobs >= 0),
  CONSTRAINT job_batches_instants_borne CHECK (cancelled_at >= 0 AND created_at >= 0 AND finished_at >= 0)
);
CREATE INDEX job_batches_finished_at_idx ON job_batches (finished_at);
CREATE INDEX job_batches_created_at_idx ON job_batches (created_at);
CREATE TABLE cache (
  key text NOT NULL,
  value text NOT NULL,
  expiration bigint NOT NULL,
  CONSTRAINT cache_pkey PRIMARY KEY (key),
  CONSTRAINT cache_key_longueur CHECK (char_length(key) BETWEEN 1 AND 255),
  CONSTRAINT cache_expiration_borne CHECK (expiration >= 0)
);
CREATE INDEX cache_expiration_idx ON cache (expiration);
CREATE TABLE cache_locks (
  key text NOT NULL,
  owner text NOT NULL,
  expiration bigint NOT NULL,
  CONSTRAINT cache_locks_pkey PRIMARY KEY (key),
  CONSTRAINT cache_locks_key_longueur CHECK (char_length(key) BETWEEN 1 AND 255),
  CONSTRAINT cache_locks_owner_longueur CHECK (char_length(owner) BETWEEN 1 AND 255),
  CONSTRAINT cache_locks_expiration_borne CHECK (expiration >= 0)
);
CREATE INDEX cache_locks_expiration_idx ON cache_locks (expiration);
CREATE TABLE sessions (
  id text NOT NULL,
  user_id bigint NULL,
  ip_address text NULL,
  user_agent text NULL,
  payload text NOT NULL,
  last_activity bigint NOT NULL,
  CONSTRAINT sessions_pkey PRIMARY KEY (id),
  CONSTRAINT sessions_id_longueur CHECK (char_length(id) BETWEEN 1 AND 255),
  CONSTRAINT sessions_ip_address_longueur CHECK (char_length(ip_address) BETWEEN 1 AND 45),
  CONSTRAINT sessions_user_agent_longueur CHECK (char_length(user_agent) <= 500),
  CONSTRAINT sessions_last_activity_borne CHECK (last_activity >= 0)
);
CREATE INDEX sessions_user_id_idx ON sessions (user_id);
CREATE INDEX sessions_last_activity_idx ON sessions (last_activity);
REVOKE ALL ON jobs, failed_jobs, job_batches, cache, cache_locks, sessions FROM PUBLIC;
GRANT SELECT, INSERT, UPDATE, DELETE ON jobs, failed_jobs, job_batches, cache, cache_locks, sessions TO piliqi_app;

-- Éditeur : demandes_editeur (table d'essai du niveau Éditeur)
CREATE TABLE demandes_editeur (
  id bigint GENERATED ALWAYS AS IDENTITY,
  uuid uuid NOT NULL DEFAULT uuidv7(),
  societe_id bigint NOT NULL,
  objet text NOT NULL,
  created_at timestamptz(0) NOT NULL,
  CONSTRAINT demandes_editeur_pkey PRIMARY KEY (id),
  CONSTRAINT demandes_editeur_uuid_unique UNIQUE (uuid),
  CONSTRAINT demandes_editeur_objet_longueur CHECK (char_length(objet) BETWEEN 1 AND 200),
  CONSTRAINT demandes_editeur_societe_id_fk FOREIGN KEY (societe_id) REFERENCES societes (id) ON DELETE RESTRICT
);
CREATE INDEX demandes_editeur_societe_id_idx ON demandes_editeur (societe_id);
ALTER TABLE demandes_editeur ENABLE ROW LEVEL SECURITY;
ALTER TABLE demandes_editeur FORCE ROW LEVEL SECURITY;
CREATE POLICY demandes_editeur_lecture ON demandes_editeur FOR SELECT TO piliqi_app USING (:OP IS NOT NULL);
CREATE POLICY demandes_editeur_ajout ON demandes_editeur FOR INSERT TO piliqi_app WITH CHECK (:OP IS NOT NULL);
REVOKE ALL ON demandes_editeur FROM PUBLIC;
GRANT SELECT, INSERT ON demandes_editeur TO piliqi_app;

-- Société : fiches_de_la_societe (table d'essai du niveau Société), recherche sans casse ni accents
CREATE TABLE fiches_de_la_societe (
  id bigint GENERATED ALWAYS AS IDENTITY,
  uuid uuid NOT NULL DEFAULT uuidv7(),
  societe_id bigint NOT NULL,
  nom text NOT NULL,
  nom_cle text COLLATE "C" GENERATED ALWAYS AS (public.sans_casse_ni_accents(nom)) STORED,
  numero text NOT NULL,
  numero_cle text COLLATE "C" GENERATED ALWAYS AS (public.forme_compacte(numero)) STORED,
  auteur_id bigint NOT NULL,
  created_at timestamptz(0) NOT NULL,
  updated_at timestamptz(0) NOT NULL,
  CONSTRAINT fiches_de_la_societe_pkey PRIMARY KEY (id),
  CONSTRAINT fiches_de_la_societe_societe_id_uuid_unique UNIQUE (societe_id, uuid),
  CONSTRAINT fiches_de_la_societe_societe_id_id_unique UNIQUE (societe_id, id),
  CONSTRAINT fiches_de_la_societe_societe_id_nom_cle_unique UNIQUE (societe_id, nom_cle),
  CONSTRAINT fiches_de_la_societe_nom_longueur CHECK (char_length(nom) BETWEEN 1 AND 120 AND nom = btrim(nom)),
  CONSTRAINT fiches_de_la_societe_numero_longueur CHECK (char_length(numero) BETWEEN 1 AND 40),
  CONSTRAINT fiches_de_la_societe_societe_id_fk FOREIGN KEY (societe_id) REFERENCES societes (id) ON DELETE RESTRICT,
  CONSTRAINT fiches_de_la_societe_societe_id_auteur_id_fk FOREIGN KEY (societe_id, auteur_id) REFERENCES users (societe_id, id) ON DELETE RESTRICT
);
CREATE INDEX fiches_de_la_societe_societe_id_auteur_id_idx ON fiches_de_la_societe (societe_id, auteur_id);
CREATE INDEX fiches_de_la_societe_societe_id_numero_cle_idx ON fiches_de_la_societe (societe_id, numero_cle);
ALTER TABLE fiches_de_la_societe ENABLE ROW LEVEL SECURITY;
ALTER TABLE fiches_de_la_societe FORCE ROW LEVEL SECURITY;
CREATE POLICY fiches_de_la_societe_lecture ON fiches_de_la_societe FOR SELECT TO piliqi_app USING (societe_id = :S);
CREATE POLICY fiches_de_la_societe_ajout ON fiches_de_la_societe FOR INSERT TO piliqi_app WITH CHECK (societe_id = :SE);
CREATE POLICY fiches_de_la_societe_modification ON fiches_de_la_societe FOR UPDATE TO piliqi_app
  USING (societe_id = :SE) WITH CHECK (societe_id = :SE);
REVOKE ALL ON fiches_de_la_societe FROM PUBLIC;
GRANT SELECT, INSERT ON fiches_de_la_societe TO piliqi_app;
GRANT UPDATE (nom, numero, updated_at) ON fiches_de_la_societe TO piliqi_app;

-- Établissement : documents_essai (table d'essai), uuid, colonne générée, figement, auteur, ordre des déclencheurs
CREATE TABLE documents_essai (
  id bigint GENERATED ALWAYS AS IDENTITY,
  uuid uuid NOT NULL DEFAULT uuidv7(),
  societe_id bigint NOT NULL,
  etablissement_id bigint NOT NULL,
  statut text NOT NULL,
  numero text NULL,
  nom text NOT NULL,
  nom_cle text COLLATE "C" GENERATED ALWAYS AS (public.sans_casse_ni_accents(nom)) STORED,
  total_ttc bigint NOT NULL,
  auteur_id bigint NOT NULL,
  emis_le timestamptz(0) NULL,
  created_at timestamptz(0) NOT NULL,
  updated_at timestamptz(0) NOT NULL,
  CONSTRAINT documents_essai_pkey PRIMARY KEY (id),
  CONSTRAINT documents_essai_etablissement_id_uuid_unique UNIQUE (etablissement_id, uuid),
  CONSTRAINT documents_essai_etablissement_id_id_unique UNIQUE (etablissement_id, id),
  CONSTRAINT documents_essai_statut_connu CHECK (statut IN ('brouillon', 'emis')),
  CONSTRAINT documents_essai_emis_complet CHECK ((statut = 'emis') = (numero IS NOT NULL AND emis_le IS NOT NULL)),
  CONSTRAINT documents_essai_nom_longueur CHECK (char_length(nom) BETWEEN 1 AND 120),
  CONSTRAINT documents_essai_numero_longueur CHECK (numero IS NULL OR char_length(numero) BETWEEN 1 AND 40),
  CONSTRAINT documents_essai_total_ttc_borne CHECK (total_ttc BETWEEN 0 AND 99999999999),
  CONSTRAINT documents_essai_societe_id_etablissement_id_fk FOREIGN KEY (societe_id, etablissement_id) REFERENCES etablissements (societe_id, id) ON DELETE RESTRICT,
  CONSTRAINT documents_essai_societe_id_auteur_id_fk FOREIGN KEY (societe_id, auteur_id) REFERENCES users (societe_id, id) ON DELETE RESTRICT
);
CREATE INDEX documents_essai_societe_id_etablissement_id_idx ON documents_essai (societe_id, etablissement_id);
CREATE INDEX documents_essai_societe_id_auteur_id_idx ON documents_essai (societe_id, auteur_id);
CREATE INDEX documents_essai_etablissement_id_nom_cle_idx ON documents_essai (etablissement_id, nom_cle);
CREATE INDEX documents_essai_brouillons_idx ON documents_essai (etablissement_id, created_at, id) WHERE statut = 'brouillon';
CREATE INDEX documents_essai_recherche_trgm_idx ON documents_essai USING gin (etablissement_id, nom_cle gin_trgm_ops);
ALTER TABLE documents_essai ENABLE ROW LEVEL SECURITY;
ALTER TABLE documents_essai FORCE ROW LEVEL SECURITY;
CREATE POLICY documents_essai_lecture ON documents_essai FOR SELECT TO piliqi_app
  USING (societe_id = :S AND etablissement_id = ANY (:L));
CREATE POLICY documents_essai_ajout ON documents_essai FOR INSERT TO piliqi_app
  WITH CHECK (societe_id = :S AND etablissement_id = ANY (:E));
CREATE POLICY documents_essai_modification ON documents_essai FOR UPDATE TO piliqi_app
  USING (societe_id = :S AND etablissement_id = ANY (:E)) WITH CHECK (societe_id = :S AND etablissement_id = ANY (:E));
CREATE POLICY documents_essai_suppression ON documents_essai FOR DELETE TO piliqi_app
  USING (societe_id = :S AND etablissement_id = ANY (:E));
REVOKE ALL ON documents_essai FROM PUBLIC;
GRANT SELECT, INSERT, DELETE ON documents_essai TO piliqi_app;
GRANT UPDATE (statut, numero, nom, total_ttc, auteur_id, emis_le, updated_at) ON documents_essai TO piliqi_app;
GRANT SELECT, UPDATE, DELETE ON documents_essai TO essai_ecrivain;
-- rang 10 : figement (refus d'abord) ; rang 20 : auteur ; même moment, même événement : ordre alphabétique des noms
CREATE TRIGGER documents_essai_10_emis_fige BEFORE UPDATE OR DELETE ON documents_essai
  FOR EACH ROW WHEN (OLD.statut = 'emis') EXECUTE FUNCTION public.garde_colonnes_figees('numero', 'nom', 'total_ttc', 'auteur_id', 'emis_le');
CREATE TRIGGER documents_essai_10_emis_fige_vidage BEFORE TRUNCATE ON documents_essai
  FOR EACH STATEMENT EXECUTE FUNCTION public.garde_colonnes_figees();

-- Établissement : lignes_essai, clé (etablissement_id, document_id) → documents_essai (etablissement_id, id)
-- (tables-de-la-base.md:46)
CREATE TABLE lignes_essai (
  id bigint GENERATED ALWAYS AS IDENTITY,
  uuid uuid NOT NULL DEFAULT uuidv7(),
  societe_id bigint NOT NULL,
  etablissement_id bigint NOT NULL,
  document_id bigint NOT NULL,
  libelle text NOT NULL,
  created_at timestamptz(0) NOT NULL,
  updated_at timestamptz(0) NOT NULL,
  CONSTRAINT lignes_essai_pkey PRIMARY KEY (id),
  CONSTRAINT lignes_essai_etablissement_id_uuid_unique UNIQUE (etablissement_id, uuid),
  CONSTRAINT lignes_essai_etablissement_id_id_unique UNIQUE (etablissement_id, id),
  CONSTRAINT lignes_essai_libelle_longueur CHECK (char_length(libelle) BETWEEN 1 AND 120),
  CONSTRAINT lignes_essai_societe_id_etablissement_id_fk FOREIGN KEY (societe_id, etablissement_id) REFERENCES etablissements (societe_id, id) ON DELETE RESTRICT,
  CONSTRAINT lignes_essai_etablissement_id_document_id_fk FOREIGN KEY (etablissement_id, document_id) REFERENCES documents_essai (etablissement_id, id) ON DELETE RESTRICT
);
CREATE INDEX lignes_essai_societe_id_etablissement_id_idx ON lignes_essai (societe_id, etablissement_id);
CREATE INDEX lignes_essai_etablissement_id_document_id_idx ON lignes_essai (etablissement_id, document_id);
ALTER TABLE lignes_essai ENABLE ROW LEVEL SECURITY;
ALTER TABLE lignes_essai FORCE ROW LEVEL SECURITY;
CREATE POLICY lignes_essai_lecture ON lignes_essai FOR SELECT TO piliqi_app
  USING (societe_id = :S AND etablissement_id = ANY (:L));
CREATE POLICY lignes_essai_ajout ON lignes_essai FOR INSERT TO piliqi_app
  WITH CHECK (societe_id = :S AND etablissement_id = ANY (:E));
CREATE POLICY lignes_essai_modification ON lignes_essai FOR UPDATE TO piliqi_app
  USING (societe_id = :S AND etablissement_id = ANY (:E)) WITH CHECK (societe_id = :S AND etablissement_id = ANY (:E));
CREATE POLICY lignes_essai_suppression ON lignes_essai FOR DELETE TO piliqi_app
  USING (societe_id = :S AND etablissement_id = ANY (:E));
REVOKE ALL ON lignes_essai FROM PUBLIC;
GRANT SELECT, INSERT, DELETE ON lignes_essai TO piliqi_app;
GRANT UPDATE (libelle, updated_at) ON lignes_essai TO piliqi_app;

-- Lien : pieces_du_lien (table d'essai), colonnes d'auteur de tables-de-la-base.md:50
CREATE TABLE pieces_du_lien (
  id bigint GENERATED ALWAYS AS IDENTITY,
  uuid uuid NOT NULL DEFAULT uuidv7(),
  societe_id bigint NOT NULL,
  lien_id bigint NOT NULL,
  cabinet_id bigint NULL,
  libelle text NOT NULL,
  auteur_id bigint NULL,
  auteur_cabinet_id bigint NULL,
  valide_par_id bigint NULL,
  valide_par_cabinet_id bigint NULL,
  valide_le timestamptz(0) NULL,
  created_at timestamptz(0) NOT NULL,
  CONSTRAINT pieces_du_lien_pkey PRIMARY KEY (id),
  CONSTRAINT pieces_du_lien_societe_id_uuid_unique UNIQUE (societe_id, uuid),
  CONSTRAINT pieces_du_lien_societe_id_id_unique UNIQUE (societe_id, id),
  CONSTRAINT pieces_du_lien_libelle_longueur CHECK (char_length(libelle) BETWEEN 1 AND 120),
  CONSTRAINT pieces_du_lien_un_auteur CHECK (num_nonnulls(auteur_id, auteur_cabinet_id) = 1),
  CONSTRAINT pieces_du_lien_cabinet_exige CHECK (cabinet_id IS NOT NULL OR (auteur_cabinet_id IS NULL AND valide_par_cabinet_id IS NULL)),
  CONSTRAINT pieces_du_lien_un_validant CHECK (num_nonnulls(valide_par_id, valide_par_cabinet_id) = CASE WHEN valide_le IS NULL THEN 0 ELSE 1 END),
  CONSTRAINT pieces_du_lien_societe_id_lien_id_fk FOREIGN KEY (societe_id, lien_id) REFERENCES liens_cabinet (societe_id, id) ON DELETE RESTRICT,
  CONSTRAINT pieces_du_lien_lien_cabinet_fk FOREIGN KEY (societe_id, lien_id, cabinet_id) REFERENCES liens_cabinet (societe_id, id, cabinet_id) ON DELETE RESTRICT,
  CONSTRAINT pieces_du_lien_societe_id_auteur_id_fk FOREIGN KEY (societe_id, auteur_id) REFERENCES users (societe_id, id) ON DELETE RESTRICT,
  CONSTRAINT pieces_du_lien_cabinet_id_auteur_cabinet_id_fk FOREIGN KEY (cabinet_id, auteur_cabinet_id) REFERENCES users (societe_id, id) ON DELETE RESTRICT,
  CONSTRAINT pieces_du_lien_societe_id_valide_par_id_fk FOREIGN KEY (societe_id, valide_par_id) REFERENCES users (societe_id, id) ON DELETE RESTRICT,
  CONSTRAINT pieces_du_lien_cabinet_id_valide_par_cabinet_id_fk FOREIGN KEY (cabinet_id, valide_par_cabinet_id) REFERENCES users (societe_id, id) ON DELETE RESTRICT
);
CREATE INDEX pieces_du_lien_societe_id_lien_id_cabinet_id_idx ON pieces_du_lien (societe_id, lien_id, cabinet_id);
CREATE INDEX pieces_du_lien_societe_id_auteur_id_idx ON pieces_du_lien (societe_id, auteur_id) WHERE auteur_id IS NOT NULL;
CREATE INDEX pieces_du_lien_cabinet_id_auteur_cabinet_id_idx ON pieces_du_lien (cabinet_id, auteur_cabinet_id) WHERE auteur_cabinet_id IS NOT NULL;
CREATE INDEX pieces_du_lien_societe_id_valide_par_id_idx ON pieces_du_lien (societe_id, valide_par_id) WHERE valide_par_id IS NOT NULL;
CREATE INDEX pieces_du_lien_cabinet_id_valide_par_cabinet_id_idx ON pieces_du_lien (cabinet_id, valide_par_cabinet_id) WHERE valide_par_cabinet_id IS NOT NULL;
ALTER TABLE pieces_du_lien ENABLE ROW LEVEL SECURITY;
ALTER TABLE pieces_du_lien FORCE ROW LEVEL SECURITY;
CREATE POLICY pieces_du_lien_lecture ON pieces_du_lien FOR SELECT TO piliqi_app
  USING (societe_id = :S OR (lien_id = ANY (:LA) AND societe_id = ANY (:SC)));
CREATE POLICY pieces_du_lien_ajout ON pieces_du_lien FOR INSERT TO piliqi_app WITH CHECK (societe_id = :SE);
CREATE POLICY pieces_du_lien_modification ON pieces_du_lien FOR UPDATE TO piliqi_app
  USING (societe_id = :SE) WITH CHECK (societe_id = :SE);
REVOKE ALL ON pieces_du_lien FROM PUBLIC;
GRANT SELECT, INSERT ON pieces_du_lien TO piliqi_app;
GRANT UPDATE (valide_par_id, valide_par_cabinet_id, valide_le) ON pieces_du_lien TO piliqi_app;

-- Lien et établissement : suivis_du_lien (table d'essai)
CREATE TABLE suivis_du_lien (
  id bigint GENERATED ALWAYS AS IDENTITY,
  societe_id bigint NOT NULL,
  lien_id bigint NOT NULL,
  etablissement_id bigint NOT NULL,
  cabinet_id bigint NULL,
  etat text NOT NULL,
  auteur_id bigint NULL,
  auteur_cabinet_id bigint NULL,
  created_at timestamptz(0) NOT NULL,
  CONSTRAINT suivis_du_lien_pkey PRIMARY KEY (id),
  CONSTRAINT suivis_du_lien_societe_id_id_unique UNIQUE (societe_id, id),
  CONSTRAINT suivis_du_lien_etat_connu CHECK (etat IN ('a_traiter', 'traitee')),
  CONSTRAINT suivis_du_lien_un_auteur CHECK (num_nonnulls(auteur_id, auteur_cabinet_id) = 1),
  CONSTRAINT suivis_du_lien_cabinet_exige CHECK (auteur_cabinet_id IS NULL OR cabinet_id IS NOT NULL),
  CONSTRAINT suivis_du_lien_societe_id_lien_id_fk FOREIGN KEY (societe_id, lien_id) REFERENCES liens_cabinet (societe_id, id) ON DELETE RESTRICT,
  CONSTRAINT suivis_du_lien_lien_cabinet_fk FOREIGN KEY (societe_id, lien_id, cabinet_id) REFERENCES liens_cabinet (societe_id, id, cabinet_id) ON DELETE RESTRICT,
  CONSTRAINT suivis_du_lien_societe_id_etablissement_id_fk FOREIGN KEY (societe_id, etablissement_id) REFERENCES etablissements (societe_id, id) ON DELETE RESTRICT,
  CONSTRAINT suivis_du_lien_societe_id_auteur_id_fk FOREIGN KEY (societe_id, auteur_id) REFERENCES users (societe_id, id) ON DELETE RESTRICT,
  CONSTRAINT suivis_du_lien_cabinet_id_auteur_cabinet_id_fk FOREIGN KEY (cabinet_id, auteur_cabinet_id) REFERENCES users (societe_id, id) ON DELETE RESTRICT
);
CREATE INDEX suivis_du_lien_societe_id_lien_id_cabinet_id_idx ON suivis_du_lien (societe_id, lien_id, cabinet_id);
CREATE INDEX suivis_du_lien_societe_id_etablissement_id_idx ON suivis_du_lien (societe_id, etablissement_id);
CREATE INDEX suivis_du_lien_societe_id_auteur_id_idx ON suivis_du_lien (societe_id, auteur_id) WHERE auteur_id IS NOT NULL;
CREATE INDEX suivis_du_lien_cabinet_id_auteur_cabinet_id_idx ON suivis_du_lien (cabinet_id, auteur_cabinet_id) WHERE auteur_cabinet_id IS NOT NULL;
ALTER TABLE suivis_du_lien ENABLE ROW LEVEL SECURITY;
ALTER TABLE suivis_du_lien FORCE ROW LEVEL SECURITY;
CREATE POLICY suivis_du_lien_lecture ON suivis_du_lien FOR SELECT TO piliqi_app
  USING (societe_id = :S AND etablissement_id = ANY (:L));
CREATE POLICY suivis_du_lien_ajout ON suivis_du_lien FOR INSERT TO piliqi_app
  WITH CHECK (societe_id = :S AND etablissement_id = ANY (:E));
REVOKE ALL ON suivis_du_lien FROM PUBLIC;
GRANT SELECT, INSERT ON suivis_du_lien TO piliqi_app;

-- Cabinet écrite aussi par le client : notes_du_cabinet (table d'essai), colonnes de tables-de-la-base.md:52
CREATE TABLE notes_du_cabinet (
  id bigint GENERATED ALWAYS AS IDENTITY,
  uuid uuid NOT NULL DEFAULT uuidv7(),
  societe_id bigint NOT NULL,
  type_societe text NOT NULL DEFAULT 'cabinet',
  lien_id bigint NOT NULL,
  client_societe_id bigint NULL,
  texte text NOT NULL,
  auteur_id bigint NULL,
  auteur_client_id bigint NULL,
  created_at timestamptz(0) NOT NULL,
  CONSTRAINT notes_du_cabinet_pkey PRIMARY KEY (id),
  CONSTRAINT notes_du_cabinet_societe_id_uuid_unique UNIQUE (societe_id, uuid),
  CONSTRAINT notes_du_cabinet_societe_id_id_unique UNIQUE (societe_id, id),
  CONSTRAINT notes_du_cabinet_societe_id_lien_id_id_unique UNIQUE (societe_id, lien_id, id),
  CONSTRAINT notes_du_cabinet_type_societe_cabinet CHECK (type_societe = 'cabinet'),
  CONSTRAINT notes_du_cabinet_texte_longueur CHECK (char_length(texte) BETWEEN 1 AND 2000),
  CONSTRAINT notes_du_cabinet_un_auteur CHECK (num_nonnulls(auteur_id, auteur_client_id) = 1),
  CONSTRAINT notes_du_cabinet_client_exige CHECK (auteur_client_id IS NULL OR client_societe_id IS NOT NULL),
  CONSTRAINT notes_du_cabinet_societe_id_type_societe_fk FOREIGN KEY (societe_id, type_societe) REFERENCES societes (id, type_activite) ON DELETE RESTRICT,
  CONSTRAINT notes_du_cabinet_lien_fk FOREIGN KEY (societe_id, lien_id, client_societe_id) REFERENCES liens_cabinet (cabinet_id, id, societe_id) ON DELETE RESTRICT,
  CONSTRAINT notes_du_cabinet_societe_id_auteur_id_fk FOREIGN KEY (societe_id, auteur_id) REFERENCES users (societe_id, id) ON DELETE RESTRICT,
  CONSTRAINT notes_du_cabinet_client_societe_id_auteur_client_id_fk FOREIGN KEY (client_societe_id, auteur_client_id) REFERENCES users (societe_id, id) ON DELETE RESTRICT
);
CREATE INDEX notes_du_cabinet_societe_id_type_societe_idx ON notes_du_cabinet (societe_id, type_societe);
CREATE INDEX notes_du_cabinet_societe_id_auteur_id_idx ON notes_du_cabinet (societe_id, auteur_id) WHERE auteur_id IS NOT NULL;
CREATE INDEX notes_du_cabinet_client_societe_id_auteur_client_id_idx ON notes_du_cabinet (client_societe_id, auteur_client_id) WHERE auteur_client_id IS NOT NULL;
CREATE INDEX notes_du_cabinet_client_societe_id_lien_id_idx ON notes_du_cabinet (client_societe_id, lien_id) WHERE client_societe_id IS NOT NULL;
CREATE INDEX notes_du_cabinet_societe_id_lien_id_client_idx ON notes_du_cabinet (societe_id, lien_id, client_societe_id);
ALTER TABLE notes_du_cabinet ENABLE ROW LEVEL SECURITY;
ALTER TABLE notes_du_cabinet FORCE ROW LEVEL SECURITY;
CREATE POLICY notes_du_cabinet_lecture ON notes_du_cabinet FOR SELECT TO piliqi_app
  USING (societe_id = :S OR client_societe_id = :S);
CREATE POLICY notes_du_cabinet_ajout ON notes_du_cabinet FOR INSERT TO piliqi_app
  WITH CHECK (societe_id = :SE OR client_societe_id = :SE);
REVOKE ALL ON notes_du_cabinet FROM PUBLIC;
GRANT SELECT, INSERT ON notes_du_cabinet TO piliqi_app;

-- Société et établissement écrite aussi par l'expert-comptable déclaré : depenses_essai (table d'essai, forme des
-- charges, comptes-et-equipe.md:58) ; etablissement_id nul : « Toute la société » ; lien_id : la déclaration de
-- l'expert-comptable ou le lien du cabinet qui écrit (tables-de-la-base.md:50)
CREATE TABLE depenses_essai (
  id bigint GENERATED ALWAYS AS IDENTITY,
  uuid uuid NOT NULL DEFAULT uuidv7(),
  societe_id bigint NOT NULL,
  etablissement_id bigint NULL,
  lien_id bigint NULL,
  cabinet_id bigint NULL,
  libelle text NOT NULL,
  auteur_id bigint NULL,
  auteur_cabinet_id bigint NULL,
  created_at timestamptz(0) NOT NULL,
  updated_at timestamptz(0) NOT NULL,
  CONSTRAINT depenses_essai_pkey PRIMARY KEY (id),
  CONSTRAINT depenses_essai_societe_id_uuid_unique UNIQUE (societe_id, uuid),
  CONSTRAINT depenses_essai_societe_id_id_unique UNIQUE (societe_id, id),
  CONSTRAINT depenses_essai_libelle_longueur CHECK (char_length(libelle) BETWEEN 1 AND 120),
  CONSTRAINT depenses_essai_un_auteur CHECK (num_nonnulls(auteur_id, auteur_cabinet_id) = 1),
  CONSTRAINT depenses_essai_cabinet_exige CHECK (auteur_cabinet_id IS NULL OR (cabinet_id IS NOT NULL AND lien_id IS NOT NULL)),
  CONSTRAINT depenses_essai_societe_id_etablissement_id_fk FOREIGN KEY (societe_id, etablissement_id) REFERENCES etablissements (societe_id, id) ON DELETE RESTRICT,
  CONSTRAINT depenses_essai_societe_id_lien_id_fk FOREIGN KEY (societe_id, lien_id) REFERENCES liens_cabinet (societe_id, id) ON DELETE RESTRICT,
  CONSTRAINT depenses_essai_lien_cabinet_fk FOREIGN KEY (societe_id, lien_id, cabinet_id) REFERENCES liens_cabinet (societe_id, id, cabinet_id) ON DELETE RESTRICT,
  CONSTRAINT depenses_essai_societe_id_auteur_id_fk FOREIGN KEY (societe_id, auteur_id) REFERENCES users (societe_id, id) ON DELETE RESTRICT,
  CONSTRAINT depenses_essai_cabinet_id_auteur_cabinet_id_fk FOREIGN KEY (cabinet_id, auteur_cabinet_id) REFERENCES users (societe_id, id) ON DELETE RESTRICT
);
CREATE INDEX depenses_essai_societe_id_etablissement_id_idx ON depenses_essai (societe_id, etablissement_id);
CREATE INDEX depenses_essai_societe_id_lien_id_cabinet_id_idx ON depenses_essai (societe_id, lien_id, cabinet_id) WHERE lien_id IS NOT NULL;
CREATE INDEX depenses_essai_societe_id_auteur_id_idx ON depenses_essai (societe_id, auteur_id) WHERE auteur_id IS NOT NULL;
CREATE INDEX depenses_essai_cabinet_id_auteur_cabinet_id_idx ON depenses_essai (cabinet_id, auteur_cabinet_id) WHERE auteur_cabinet_id IS NOT NULL;
ALTER TABLE depenses_essai ENABLE ROW LEVEL SECURITY;
ALTER TABLE depenses_essai FORCE ROW LEVEL SECURITY;
CREATE POLICY depenses_essai_lecture ON depenses_essai FOR SELECT TO piliqi_app
  USING (societe_id = :S AND (etablissement_id = ANY (:L) OR (etablissement_id IS NULL AND :EA IS NULL)));
CREATE POLICY depenses_essai_ajout ON depenses_essai FOR INSERT TO piliqi_app
  WITH CHECK (societe_id = :S AND (etablissement_id = ANY (:E) OR (etablissement_id IS NULL AND :EA IS NULL AND societe_id = :SE)));
REVOKE ALL ON depenses_essai FROM PUBLIC;
GRANT SELECT, INSERT ON depenses_essai TO piliqi_app;

-- Société et établissement : actions_traitees, table unique des jetons (commun/demandes-repetees, critique B1)
CREATE TABLE actions_traitees (
  id bigint GENERATED ALWAYS AS IDENTITY,
  societe_id bigint NOT NULL,
  etablissement_id bigint NULL,
  jeton uuid NOT NULL,
  action text NOT NULL,
  auteur_id bigint NULL,
  auteur_cabinet_id bigint NULL,
  cabinet_id bigint NULL,
  lien_id bigint NULL,
  empreinte_demande char(64) NOT NULL,
  resultat_uuid uuid NULL,
  created_at timestamptz(0) NOT NULL,
  CONSTRAINT actions_traitees_pkey PRIMARY KEY (id),
  CONSTRAINT actions_traitees_societe_id_id_unique UNIQUE (societe_id, id),
  CONSTRAINT actions_traitees_societe_id_jeton_unique UNIQUE (societe_id, jeton),
  CONSTRAINT actions_traitees_action_longueur CHECK (char_length(action) BETWEEN 1 AND 40),
  CONSTRAINT actions_traitees_empreinte_forme CHECK (empreinte_demande ~ '^[0-9a-f]{64}$'),
  CONSTRAINT actions_traitees_un_auteur CHECK (num_nonnulls(auteur_id, auteur_cabinet_id) = 1),
  CONSTRAINT actions_traitees_cabinet_exige CHECK (auteur_cabinet_id IS NULL OR (cabinet_id IS NOT NULL AND lien_id IS NOT NULL)),
  CONSTRAINT actions_traitees_societe_id_etablissement_id_fk FOREIGN KEY (societe_id, etablissement_id) REFERENCES etablissements (societe_id, id) ON DELETE RESTRICT,
  CONSTRAINT actions_traitees_societe_id_auteur_id_fk FOREIGN KEY (societe_id, auteur_id) REFERENCES users (societe_id, id) ON DELETE RESTRICT,
  CONSTRAINT actions_traitees_cabinet_id_auteur_cabinet_id_fk FOREIGN KEY (cabinet_id, auteur_cabinet_id) REFERENCES users (societe_id, id) ON DELETE RESTRICT,
  CONSTRAINT actions_traitees_lien_cabinet_fk FOREIGN KEY (societe_id, lien_id, cabinet_id) REFERENCES liens_cabinet (societe_id, id, cabinet_id) ON DELETE RESTRICT
);
CREATE INDEX actions_traitees_societe_id_etablissement_id_idx ON actions_traitees (societe_id, etablissement_id);
CREATE INDEX actions_traitees_societe_id_auteur_id_idx ON actions_traitees (societe_id, auteur_id) WHERE auteur_id IS NOT NULL;
CREATE INDEX actions_traitees_cabinet_id_auteur_cabinet_id_idx ON actions_traitees (cabinet_id, auteur_cabinet_id) WHERE auteur_cabinet_id IS NOT NULL;
CREATE INDEX actions_traitees_societe_id_lien_id_cabinet_id_idx ON actions_traitees (societe_id, lien_id, cabinet_id) WHERE lien_id IS NOT NULL;
ALTER TABLE actions_traitees ENABLE ROW LEVEL SECURITY;
ALTER TABLE actions_traitees FORCE ROW LEVEL SECURITY;
CREATE POLICY actions_traitees_lecture ON actions_traitees FOR SELECT TO piliqi_app
  USING (societe_id = :S AND (etablissement_id = ANY (:L) OR (etablissement_id IS NULL AND :EA IS NULL)));
CREATE POLICY actions_traitees_ajout ON actions_traitees FOR INSERT TO piliqi_app
  WITH CHECK (societe_id = :S AND (etablissement_id = ANY (:E) OR (etablissement_id IS NULL AND :EA IS NULL AND societe_id = :SE)));
REVOKE ALL ON actions_traitees FROM PUBLIC;
GRANT SELECT, INSERT ON actions_traitees TO piliqi_app;

-- Société et établissement : notifications (commun/cloche, L06), seule table qui garde la forme de Laravel : id uuid
-- donné par Laravel, unicité (societe_id, id), notifiable_type fixé à 'utilisateur' par une contrainte nommée, compte
-- visé par (societe_id, notifiable_id) → users (societe_id, id), data en jsonb, instants en timestamptz
-- (tables-de-la-base.md:58) ; colonnes du cahier, droits et politiques du modèle du niveau (la fiche de commun/cloche
-- fixe les siens) ; V09 lui laisse son id uuid et refuse tout autre type (sections 8 et 9)
CREATE TABLE notifications (
  id uuid NOT NULL,
  societe_id bigint NOT NULL,
  etablissement_id bigint NULL,
  type text NOT NULL,
  notifiable_type text NOT NULL,
  notifiable_id bigint NOT NULL,
  data jsonb NOT NULL,
  read_at timestamptz(0) NULL,
  created_at timestamptz(0) NOT NULL,
  updated_at timestamptz(0) NOT NULL,
  CONSTRAINT notifications_pkey PRIMARY KEY (id),
  CONSTRAINT notifications_societe_id_id_unique UNIQUE (societe_id, id),
  CONSTRAINT notifications_type_longueur CHECK (char_length(type) BETWEEN 1 AND 255),
  CONSTRAINT notifications_destinataire_compte CHECK (notifiable_type = 'utilisateur'),
  CONSTRAINT notifications_societe_id_etablissement_id_fk FOREIGN KEY (societe_id, etablissement_id) REFERENCES etablissements (societe_id, id) ON DELETE RESTRICT,
  CONSTRAINT notifications_societe_id_notifiable_id_fk FOREIGN KEY (societe_id, notifiable_id) REFERENCES users (societe_id, id) ON DELETE RESTRICT
);
CREATE INDEX notifications_societe_id_etablissement_id_idx ON notifications (societe_id, etablissement_id);
CREATE INDEX notifications_societe_id_notifiable_id_idx ON notifications (societe_id, notifiable_id);
ALTER TABLE notifications ENABLE ROW LEVEL SECURITY;
ALTER TABLE notifications FORCE ROW LEVEL SECURITY;
CREATE POLICY notifications_lecture ON notifications FOR SELECT TO piliqi_app
  USING (societe_id = :S AND (etablissement_id = ANY (:L) OR (etablissement_id IS NULL AND :EA IS NULL)));
CREATE POLICY notifications_ajout ON notifications FOR INSERT TO piliqi_app
  WITH CHECK (societe_id = :S AND (etablissement_id = ANY (:E) OR (etablissement_id IS NULL AND :EA IS NULL AND societe_id = :SE)));
REVOKE ALL ON notifications FROM PUBLIC;
GRANT SELECT, INSERT ON notifications TO piliqi_app;

-- Société et établissement : tetes_journal_audit et journal_audit (commun/emails-audit-et-fichiers) ; le journal est
-- en ajout seul, sa chaîne se verrouille sur sa ligne de tête (tables-de-la-base.md:163, tables-de-la-base.md:165)
CREATE TABLE tetes_journal_audit (
  id bigint GENERATED ALWAYS AS IDENTITY,
  societe_id bigint NOT NULL,
  etablissement_id bigint NULL,
  sequence bigint NOT NULL,
  empreinte char(64) NULL,
  updated_at timestamptz(0) NOT NULL,
  CONSTRAINT tetes_journal_audit_pkey PRIMARY KEY (id),
  CONSTRAINT tetes_journal_audit_societe_id_id_unique UNIQUE (societe_id, id),
  CONSTRAINT tetes_journal_audit_sequence_positive CHECK (sequence >= 0),
  CONSTRAINT tetes_journal_audit_empreinte_forme CHECK (empreinte IS NULL OR empreinte ~ '^[0-9a-f]{64}$'),
  CONSTRAINT tetes_journal_audit_societe_id_fk FOREIGN KEY (societe_id) REFERENCES societes (id) ON DELETE RESTRICT,
  CONSTRAINT tetes_journal_audit_societe_id_etablissement_id_fk FOREIGN KEY (societe_id, etablissement_id) REFERENCES etablissements (societe_id, id) ON DELETE RESTRICT
);
CREATE UNIQUE INDEX tetes_journal_audit_chaine_societe_unique ON tetes_journal_audit (societe_id) WHERE etablissement_id IS NULL;
CREATE UNIQUE INDEX tetes_journal_audit_chaine_etablissement_unique ON tetes_journal_audit (societe_id, etablissement_id) WHERE etablissement_id IS NOT NULL;
ALTER TABLE tetes_journal_audit ENABLE ROW LEVEL SECURITY;
ALTER TABLE tetes_journal_audit FORCE ROW LEVEL SECURITY;
CREATE POLICY tetes_journal_audit_lecture ON tetes_journal_audit FOR SELECT TO piliqi_app
  USING (societe_id = :S AND (etablissement_id = ANY (:L) OR (etablissement_id IS NULL AND :EA IS NULL)));
CREATE POLICY tetes_journal_audit_modification ON tetes_journal_audit FOR UPDATE TO piliqi_app
  USING (societe_id = :S AND (etablissement_id = ANY (:E) OR (etablissement_id IS NULL AND :EA IS NULL AND societe_id = :SE)))
  WITH CHECK (societe_id = :S AND (etablissement_id = ANY (:E) OR (etablissement_id IS NULL AND :EA IS NULL AND societe_id = :SE)));
REVOKE ALL ON tetes_journal_audit FROM PUBLIC;
GRANT SELECT ON tetes_journal_audit TO piliqi_app;
GRANT UPDATE (sequence, empreinte, updated_at) ON tetes_journal_audit TO piliqi_app;

CREATE TABLE journal_audit (
  id bigint GENERATED ALWAYS AS IDENTITY,
  uuid uuid NOT NULL DEFAULT uuidv7(),
  societe_id bigint NOT NULL,
  etablissement_id bigint NULL,
  sequence bigint NOT NULL,
  action text NOT NULL,
  auteur_id bigint NULL,
  auteur_cabinet_id bigint NULL,
  cabinet_id bigint NULL,
  lien_id bigint NULL,
  cible_sorte text NULL,
  cible_uuid uuid NULL,
  empreinte_precedente char(64) NULL,
  empreinte_contenu char(64) NOT NULL,
  empreinte char(64) NOT NULL,
  created_at timestamptz(0) NOT NULL,
  CONSTRAINT journal_audit_pkey PRIMARY KEY (id),
  CONSTRAINT journal_audit_societe_id_uuid_unique UNIQUE (societe_id, uuid),
  CONSTRAINT journal_audit_societe_id_id_unique UNIQUE (societe_id, id),
  CONSTRAINT journal_audit_action_longueur CHECK (char_length(action) BETWEEN 1 AND 60),
  CONSTRAINT journal_audit_sequence_positive CHECK (sequence >= 1),
  CONSTRAINT journal_audit_un_auteur CHECK (num_nonnulls(auteur_id, auteur_cabinet_id) <= 1),
  CONSTRAINT journal_audit_cabinet_exige CHECK (auteur_cabinet_id IS NULL OR (cabinet_id IS NOT NULL AND lien_id IS NOT NULL)),
  CONSTRAINT journal_audit_cible_complete CHECK (num_nonnulls(cible_sorte, cible_uuid) IN (0, 2)),
  CONSTRAINT journal_audit_cible_sorte_longueur CHECK (cible_sorte IS NULL OR char_length(cible_sorte) BETWEEN 1 AND 60),
  CONSTRAINT journal_audit_empreinte_forme CHECK (empreinte ~ '^[0-9a-f]{64}$'),
  CONSTRAINT journal_audit_empreinte_contenu_forme CHECK (empreinte_contenu ~ '^[0-9a-f]{64}$'),
  CONSTRAINT journal_audit_societe_id_etablissement_id_fk FOREIGN KEY (societe_id, etablissement_id) REFERENCES etablissements (societe_id, id) ON DELETE RESTRICT,
  CONSTRAINT journal_audit_societe_id_auteur_id_fk FOREIGN KEY (societe_id, auteur_id) REFERENCES users (societe_id, id) ON DELETE RESTRICT,
  CONSTRAINT journal_audit_cabinet_id_auteur_cabinet_id_fk FOREIGN KEY (cabinet_id, auteur_cabinet_id) REFERENCES users (societe_id, id) ON DELETE RESTRICT,
  CONSTRAINT journal_audit_lien_cabinet_fk FOREIGN KEY (societe_id, lien_id, cabinet_id) REFERENCES liens_cabinet (societe_id, id, cabinet_id) ON DELETE RESTRICT
);
CREATE UNIQUE INDEX journal_audit_sequence_societe_unique ON journal_audit (societe_id, sequence) WHERE etablissement_id IS NULL;
CREATE UNIQUE INDEX journal_audit_sequence_etablissement_unique ON journal_audit (societe_id, etablissement_id, sequence) WHERE etablissement_id IS NOT NULL;
CREATE INDEX journal_audit_societe_id_created_at_idx ON journal_audit (societe_id, created_at);
CREATE INDEX journal_audit_societe_id_auteur_id_idx ON journal_audit (societe_id, auteur_id) WHERE auteur_id IS NOT NULL;
CREATE INDEX journal_audit_cabinet_id_auteur_cabinet_id_idx ON journal_audit (cabinet_id, auteur_cabinet_id) WHERE auteur_cabinet_id IS NOT NULL;
CREATE INDEX journal_audit_societe_id_lien_id_cabinet_id_idx ON journal_audit (societe_id, lien_id, cabinet_id) WHERE lien_id IS NOT NULL;
ALTER TABLE journal_audit ENABLE ROW LEVEL SECURITY;
ALTER TABLE journal_audit FORCE ROW LEVEL SECURITY;
CREATE POLICY journal_audit_lecture ON journal_audit FOR SELECT TO piliqi_app
  USING (societe_id = :S AND (etablissement_id = ANY (:L) OR (etablissement_id IS NULL AND :EA IS NULL)));
CREATE POLICY journal_audit_ajout ON journal_audit FOR INSERT TO piliqi_app
  WITH CHECK (societe_id = :S AND (etablissement_id = ANY (:E) OR (etablissement_id IS NULL AND :EA IS NULL AND societe_id = :SE)));
REVOKE ALL ON journal_audit FROM PUBLIC;
GRANT SELECT, INSERT ON journal_audit TO piliqi_app;
GRANT SELECT, UPDATE, DELETE ON journal_audit TO essai_ecrivain;
CREATE TRIGGER journal_audit_10_ajout_seul BEFORE UPDATE OR DELETE ON journal_audit
  FOR EACH ROW EXECUTE FUNCTION public.garde_ajout_seul();
CREATE TRIGGER journal_audit_10_ajout_seul_vidage BEFORE TRUNCATE ON journal_audit
  FOR EACH STATEMENT EXECUTE FUNCTION public.garde_ajout_seul();

\echo '=== 3. Fonctions communes qui lisent des tables (nées avec leurs tables ou après) ==='
-- jour_de_l_etablissement (outillage.md:46, tables-de-la-base.md:90) : jour du calendrier de l'établissement à un instant
-- donné ; SECURITY INVOKER : il ne lit que l'établissement que la politique du compte laisse voir
CREATE OR REPLACE FUNCTION public.jour_de_l_etablissement(p_etablissement bigint, p_instant timestamptz) RETURNS date
  LANGUAGE plpgsql STABLE SECURITY INVOKER SET search_path = pg_catalog, public, pg_temp AS $$
DECLARE
  le_territoire text;
BEGIN
  IF p_instant IS NULL THEN
    RAISE EXCEPTION 'jour_de_l_etablissement : instant absent';
  END IF;
  SELECT e.territoire INTO le_territoire FROM public.etablissements e WHERE e.id = p_etablissement;
  IF NOT FOUND THEN
    RAISE EXCEPTION 'jour_de_l_etablissement : établissement introuvable';
  END IF;
  IF le_territoire IS NULL THEN
    RAISE EXCEPTION 'jour_de_l_etablissement : territoire inconnu';
  END IF;
  RETURN (p_instant AT TIME ZONE public.fuseau_du_territoire(le_territoire))::date;
END $$;
REVOKE EXECUTE ON FUNCTION public.jour_de_l_etablissement(bigint, timestamptz) FROM PUBLIC;
GRANT EXECUTE ON FUNCTION public.jour_de_l_etablissement(bigint, timestamptz) TO piliqi_app;

-- garde_auteur_de_l_etablissement (lot de affectations, L04) : déclencheur <t>_20_auteur des tables d'un
-- établissement (Établissement, Lien et établissement), et des lignes d'un établissement d'une table « Société et
-- établissement » que l'expert-comptable déclaré n'écrit pas (WHEN (NEW.etablissement_id IS NOT NULL)) ; colonne de
-- l'auteur en argument ; SECURITY DEFINER pour lire l'affectation « tous les établissements » hors du contexte d'un
-- établissement ; l'expert-comptable déclaré n'a aucune affectation : refusé (cabinets.md:61)
CREATE OR REPLACE FUNCTION public.garde_auteur_de_l_etablissement() RETURNS trigger
  LANGUAGE plpgsql SECURITY DEFINER SET search_path = pg_catalog, public, pg_temp AS $$
DECLARE
  ligne jsonb;
  auteur bigint;
  etablissement bigint;
  le_role text;
  le_statut text;
BEGIN
  IF TG_NARGS <> 1 THEN
    RAISE EXCEPTION 'garde_auteur_de_l_etablissement : une colonne attendue';
  END IF;
  ligne := to_jsonb(NEW);
  IF NOT (ligne ? TG_ARGV[0] AND ligne ? 'etablissement_id') THEN
    RAISE EXCEPTION 'garde_auteur_de_l_etablissement : colonne inconnue';
  END IF;
  auteur := (ligne ->> TG_ARGV[0])::bigint;
  IF auteur IS NULL THEN
    RETURN NEW;
  END IF;
  etablissement := (ligne ->> 'etablissement_id')::bigint;
  IF etablissement IS NULL THEN
    RAISE EXCEPTION 'garde_auteur_de_l_etablissement : ligne sans établissement';
  END IF;
  -- 1. le verrou partagé du compte, seul dans sa requête, contre un changement de rôle, un retrait ou une suspension
  -- (FOR UPDATE)
  PERFORM 1 FROM public.users u WHERE u.societe_id = NEW.societe_id AND u.id = auteur FOR SHARE OF u;
  IF NOT FOUND THEN
    RAISE EXCEPTION 'garde_auteur_de_l_etablissement : compte introuvable';
  END IF;
  -- 2. après le verrou, relu : un compte actif, propriétaire, ou affecté à cet établissement (l'administrateur aussi à
  -- tous)
  SELECT u.role_societe, u.statut INTO le_role, le_statut FROM public.users u WHERE u.societe_id = NEW.societe_id AND u.id = auteur;
  IF le_statut IS DISTINCT FROM 'actif' THEN
    RAISE EXCEPTION 'garde_auteur_de_l_etablissement : compte suspendu ou retiré';
  END IF;
  IF le_role = 'proprietaire' THEN
    RETURN NEW;
  END IF;
  IF le_role IN ('administrateur', 'membre', 'membre_cabinet') AND EXISTS (
       SELECT 1 FROM public.affectations a
        WHERE a.societe_id = NEW.societe_id AND a.user_id = auteur
          AND (a.etablissement_id = etablissement OR (a.etablissement_id IS NULL AND le_role = 'administrateur'))) THEN
    RETURN NEW;
  END IF;
  RAISE EXCEPTION 'garde_auteur_de_l_etablissement : compte non autorisé dans cet établissement';
END $$;
REVOKE EXECUTE ON FUNCTION public.garde_auteur_de_l_etablissement() FROM PUBLIC;
CREATE POLICY users_fn_auteur_lecture ON users FOR SELECT TO piliqi_migrations USING (societe_id = :S);
CREATE POLICY users_fn_auteur_verrou ON users FOR UPDATE TO piliqi_migrations USING (societe_id = :S) WITH CHECK (false);
CREATE POLICY affectations_fn_auteur_lecture ON affectations FOR SELECT TO piliqi_migrations USING (societe_id = :S);
-- forme générale : CREATE TRIGGER <t>_20_auteur BEFORE INSERT OR UPDATE OF auteur_id, etablissement_id ON <t>
--   FOR EACH ROW EXECUTE FUNCTION public.garde_auteur_de_l_etablissement('auteur_id');
-- (ligne d'un établissement d'une table « Société et établissement » : FOR EACH ROW WHEN (NEW.etablissement_id IS NOT NULL))
CREATE TRIGGER documents_essai_20_auteur BEFORE INSERT OR UPDATE OF auteur_id, etablissement_id ON documents_essai
  FOR EACH ROW EXECUTE FUNCTION public.garde_auteur_de_l_etablissement('auteur_id');

-- verrouiller_proprietaire_de_la_societe (comptes-et-equipe.md:103, W29) : verrou partagé de la ligne de la société
-- du contexte, puis relecture du propriétaire ; la transmission verrouille la même ligne FOR UPDATE
CREATE OR REPLACE FUNCTION public.verrouiller_proprietaire_de_la_societe(p_compte bigint) RETURNS void
  LANGUAGE plpgsql VOLATILE SECURITY DEFINER SET search_path = pg_catalog, public, pg_temp AS $$
DECLARE
  ctx bigint := NULLIF(current_setting('piliqi.societe_id', true), '')::bigint;
BEGIN
  PERFORM 1 FROM public.societes s WHERE s.id = ctx FOR SHARE OF s;
  IF NOT FOUND THEN
    RAISE EXCEPTION 'verrouiller_proprietaire_de_la_societe : société introuvable';
  END IF;
  IF NOT EXISTS (SELECT 1 FROM public.users u WHERE u.societe_id = ctx AND u.id = p_compte AND u.role_societe = 'proprietaire') THEN
    RAISE EXCEPTION 'verrouiller_proprietaire_de_la_societe : compte non propriétaire';
  END IF;
END $$;
REVOKE EXECUTE ON FUNCTION public.verrouiller_proprietaire_de_la_societe(bigint) FROM PUBLIC;
GRANT EXECUTE ON FUNCTION public.verrouiller_proprietaire_de_la_societe(bigint) TO piliqi_app;
CREATE POLICY societes_fn_proprietaire_lecture ON societes FOR SELECT TO piliqi_migrations USING (id = :S);
CREATE POLICY societes_fn_proprietaire_verrou ON societes FOR UPDATE TO piliqi_migrations USING (id = :S) WITH CHECK (false);
CREATE POLICY users_fn_proprietaire_lecture ON users FOR SELECT TO piliqi_migrations USING (societe_id = :S);

-- verrouiller_lien_du_cabinet (societe/cabinet-comptable ; corps de travail/charges-correction-2/essai-charges-2.sql,
-- seules changent les colonnes des squelettes : societes.type_activite, users.role_societe)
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
  -- 2. le verrou partagé du compte (de la société du contexte : le cabinet, ou la société de la déclaration), seul dans
  -- sa requête, après celui du lien, toujours dans cet ordre, contre sa suspension ou son retrait (FOR UPDATE)
  PERFORM 1 FROM public.users u WHERE u.societe_id = ctx AND u.id = p_compte FOR SHARE OF u;
  IF NOT FOUND THEN
    RAISE EXCEPTION 'verrouiller_lien_du_cabinet : compte non autorisé';
  END IF;
  -- 3. les vérifications, après les verrous
  SELECT l.id, l.societe_id, l.cabinet_id, l.etat, l.tous_les_etablissements INTO l_id, l_societe, l_cabinet, l_etat, l_tous
    FROM public.liens_cabinet l WHERE l.uuid = p_lien AND (l.cabinet_id = ctx OR (l.cabinet_id IS NULL AND l.societe_id = ctx));
  IF NOT EXISTS (SELECT 1 FROM public.users u WHERE u.societe_id = ctx AND u.id = p_compte AND u.statut = 'actif') THEN
    RAISE EXCEPTION 'verrouiller_lien_du_cabinet : compte suspendu ou retiré';
  END IF;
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
    IF le_role IS NULL AND EXISTS (SELECT 1 FROM public.users u WHERE u.societe_id = l_cabinet AND u.id = p_compte AND u.role_societe = 'proprietaire') THEN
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
-- politiques du rôle des migrations limitées à ce que la fonction lit et verrouille (tables-de-la-base.md:141,
-- tables-de-la-base.md:167)
CREATE POLICY liens_cabinet_fn_lien_lecture ON liens_cabinet FOR SELECT TO piliqi_migrations
  USING (cabinet_id = :S OR (cabinet_id IS NULL AND societe_id = :S));
CREATE POLICY liens_cabinet_fn_lien_verrou ON liens_cabinet FOR UPDATE TO piliqi_migrations
  USING (cabinet_id = :S OR (cabinet_id IS NULL AND societe_id = :S)) WITH CHECK (false);
CREATE POLICY societes_fn_lien_lecture ON societes FOR SELECT TO piliqi_migrations USING (id = :S);
CREATE POLICY autorisations_cabinet_fn_lien_lecture ON autorisations_cabinet FOR SELECT TO piliqi_migrations
  USING (societe_id = :S OR (lien_id = ANY (:LA) AND societe_id = ANY (:SC)));
CREATE POLICY etablissements_cabinet_fn_lien_lecture ON etablissements_cabinet FOR SELECT TO piliqi_migrations
  USING (societe_id = :S OR (lien_id = ANY (:LA) AND societe_id = ANY (:SC)));
CREATE POLICY etablissements_fn_lien_lecture ON etablissements FOR SELECT TO piliqi_migrations
  USING (societe_id = :S OR societe_id = ANY (:SC));
CREATE POLICY comptes_expert_comptable_fn_lien_lecture ON comptes_expert_comptable FOR SELECT TO piliqi_migrations
  USING (societe_id = :S);
CREATE POLICY dossiers_cabinet_fn_lien_lecture ON dossiers_cabinet FOR SELECT TO piliqi_migrations USING (societe_id = :S);
CREATE POLICY equipes_dossier_fn_lien_lecture ON equipes_dossier FOR SELECT TO piliqi_migrations USING (societe_id = :S);
CREATE POLICY users_fn_lien_lecture ON users FOR SELECT TO piliqi_migrations USING (societe_id = :S);
CREATE POLICY users_fn_lien_verrou ON users FOR UPDATE TO piliqi_migrations USING (societe_id = :S) WITH CHECK (false);

-- garde_auteur_avec_expert_comptable (lot de comptes_expert_comptable, L50) : déclencheur <t>_20_auteur d'une table
-- « Société et établissement » que l'expert-comptable déclaré écrit aussi (charges : comptes-et-equipe.md:58) ;
-- colonnes de l'auteur et du lien en arguments ; refusée sur une table où etablissement_id est NOT NULL, où
-- l'expert-comptable n'écrit jamais (cabinets.md:61) : la garde de L04 y va
CREATE OR REPLACE FUNCTION public.garde_auteur_avec_expert_comptable() RETURNS trigger
  LANGUAGE plpgsql SECURITY DEFINER SET search_path = pg_catalog, public, pg_temp AS $$
DECLARE
  ligne jsonb;
  auteur bigint;
  etablissement bigint;
  lien bigint;
  le_role text;
  le_statut text;
  l_etat text;
  l_tous boolean;
BEGIN
  IF TG_NARGS <> 2 THEN
    RAISE EXCEPTION 'garde_auteur_avec_expert_comptable : deux colonnes attendues';
  END IF;
  IF EXISTS (SELECT 1 FROM pg_catalog.pg_attribute a WHERE a.attrelid = TG_RELID AND a.attname = 'etablissement_id'
               AND a.attnotnull AND NOT a.attisdropped) THEN
    RAISE EXCEPTION 'garde_auteur_avec_expert_comptable : table d''un établissement, garde de l''établissement attendue';
  END IF;
  ligne := to_jsonb(NEW);
  IF NOT (ligne ? TG_ARGV[0] AND ligne ? TG_ARGV[1]) THEN
    RAISE EXCEPTION 'garde_auteur_avec_expert_comptable : colonne inconnue';
  END IF;
  auteur := (ligne ->> TG_ARGV[0])::bigint;
  IF auteur IS NULL THEN
    RETURN NEW;
  END IF;
  etablissement := (ligne ->> 'etablissement_id')::bigint;
  lien := (ligne ->> TG_ARGV[1])::bigint;
  -- 1. les verrous partagés, chacun seul dans sa requête : la déclaration d'abord, puis le compte (l'ordre de
  -- verrouiller_lien_du_cabinet), contre la fin de la déclaration, le changement de son compte, un changement de rôle,
  -- un retrait ou une suspension (FOR UPDATE)
  IF lien IS NOT NULL THEN
    PERFORM 1 FROM public.liens_cabinet l WHERE l.societe_id = NEW.societe_id AND l.id = lien AND l.cabinet_id IS NULL FOR SHARE OF l;
  END IF;
  PERFORM 1 FROM public.users u WHERE u.societe_id = NEW.societe_id AND u.id = auteur FOR SHARE OF u;
  IF NOT FOUND THEN
    RAISE EXCEPTION 'garde_auteur_avec_expert_comptable : compte introuvable';
  END IF;
  -- 2. après les verrous, relu : un compte actif
  SELECT u.role_societe, u.statut INTO le_role, le_statut FROM public.users u WHERE u.societe_id = NEW.societe_id AND u.id = auteur;
  IF le_statut IS DISTINCT FROM 'actif' THEN
    RAISE EXCEPTION 'garde_auteur_avec_expert_comptable : compte suspendu ou retiré';
  END IF;
  IF le_role = 'proprietaire' THEN
    RETURN NEW;
  END IF;
  -- l'expert-comptable déclaré : le compte de sa déclaration en cours, dans un établissement qu'elle ouvre ou pour
  -- « Toute la société »
  IF le_role = 'expert_comptable' THEN
    SELECT l.etat, l.tous_les_etablissements INTO l_etat, l_tous FROM public.liens_cabinet l
     WHERE l.societe_id = NEW.societe_id AND l.id = lien AND l.cabinet_id IS NULL;
    IF l_etat IS DISTINCT FROM 'declare'
       OR NOT EXISTS (SELECT 1 FROM public.comptes_expert_comptable c
                       WHERE c.societe_id = NEW.societe_id AND c.lien_id = lien AND c.user_id = auteur)
       OR (etablissement IS NOT NULL AND NOT l_tous AND NOT EXISTS (SELECT 1 FROM public.etablissements_cabinet x
             WHERE x.societe_id = NEW.societe_id AND x.lien_id = lien AND x.etablissement_id = etablissement)) THEN
      RAISE EXCEPTION 'garde_auteur_avec_expert_comptable : expert-comptable hors de sa déclaration';
    END IF;
    RETURN NEW;
  END IF;
  -- « Toute la société » : l'administrateur, quelle que soit sa portée (comptes-et-equipe.md:57) ; un établissement :
  -- un compte qui y est affecté (l'administrateur aussi par son affectation à tous)
  IF etablissement IS NULL AND le_role = 'administrateur' THEN
    RETURN NEW;
  END IF;
  IF etablissement IS NOT NULL AND le_role IN ('administrateur', 'membre', 'membre_cabinet') AND EXISTS (
       SELECT 1 FROM public.affectations a
        WHERE a.societe_id = NEW.societe_id AND a.user_id = auteur
          AND (a.etablissement_id = etablissement OR (a.etablissement_id IS NULL AND le_role = 'administrateur'))) THEN
    RETURN NEW;
  END IF;
  RAISE EXCEPTION 'garde_auteur_avec_expert_comptable : compte non autorisé';
END $$;
REVOKE EXECUTE ON FUNCTION public.garde_auteur_avec_expert_comptable() FROM PUBLIC;
CREATE POLICY users_fn_auteur_ec_lecture ON users FOR SELECT TO piliqi_migrations USING (societe_id = :S);
CREATE POLICY users_fn_auteur_ec_verrou ON users FOR UPDATE TO piliqi_migrations USING (societe_id = :S) WITH CHECK (false);
CREATE POLICY affectations_fn_auteur_ec_lecture ON affectations FOR SELECT TO piliqi_migrations USING (societe_id = :S);
CREATE POLICY liens_cabinet_fn_auteur_ec_lecture ON liens_cabinet FOR SELECT TO piliqi_migrations
  USING (societe_id = :S AND cabinet_id IS NULL);
CREATE POLICY liens_cabinet_fn_auteur_ec_verrou ON liens_cabinet FOR UPDATE TO piliqi_migrations
  USING (societe_id = :S AND cabinet_id IS NULL) WITH CHECK (false);
CREATE POLICY comptes_expert_comptable_fn_auteur_ec_lecture ON comptes_expert_comptable FOR SELECT TO piliqi_migrations
  USING (societe_id = :S);
CREATE POLICY etablissements_cabinet_fn_auteur_ec_lecture ON etablissements_cabinet FOR SELECT TO piliqi_migrations
  USING (societe_id = :S);
-- forme : CREATE TRIGGER <t>_20_auteur BEFORE INSERT OR UPDATE OF auteur_id, etablissement_id, lien_id ON <t>
--   FOR EACH ROW EXECUTE FUNCTION public.garde_auteur_avec_expert_comptable('auteur_id', 'lien_id');
CREATE TRIGGER depenses_essai_20_auteur BEFORE INSERT OR UPDATE OF auteur_id, etablissement_id, lien_id ON depenses_essai
  FOR EACH ROW EXECUTE FUNCTION public.garde_auteur_avec_expert_comptable('auteur_id', 'lien_id');

-- Forme d'une fonction d'effacement d'une table en ajout seul (tables-de-la-base.md:169, tables-de-la-base.md:170,
-- tables-de-la-base.md:171, tables-de-la-base.md:172) : essai seulement
CREATE OR REPLACE FUNCTION public.effacer_cible_du_journal_audit(p_uuid uuid) RETURNS void
  LANGUAGE plpgsql VOLATILE SECURITY DEFINER SET search_path = pg_catalog, public, pg_temp AS $$
DECLARE
  ctx bigint := NULLIF(current_setting('piliqi.societe_id', true), '')::bigint;
  n bigint;
BEGIN
  UPDATE public.journal_audit j SET cible_sorte = NULL, cible_uuid = NULL WHERE j.societe_id = ctx AND j.uuid = p_uuid;
  GET DIAGNOSTICS n = ROW_COUNT;
  IF n <> 1 THEN
    RAISE EXCEPTION 'effacer_cible_du_journal_audit : entrée introuvable';
  END IF;
END $$;
REVOKE EXECUTE ON FUNCTION public.effacer_cible_du_journal_audit(uuid) FROM PUBLIC;
GRANT EXECUTE ON FUNCTION public.effacer_cible_du_journal_audit(uuid) TO piliqi_app;
CREATE POLICY journal_audit_fn_effacement_lecture ON journal_audit FOR SELECT TO piliqi_migrations USING (societe_id = :S);
CREATE POLICY journal_audit_fn_effacement_modification ON journal_audit FOR UPDATE TO piliqi_migrations
  USING (societe_id = :S) WITH CHECK (societe_id = :S);

-- Recherche « contient » (tables-de-la-base.md:107), forme d'essai : l'établissement du contexte en bigint, l'index
-- par trigrammes dans une sous-requête MATERIALIZED, la limite hors d'elle, des id relus sous la sécurité des lignes
CREATE OR REPLACE FUNCTION public.documents_essai_chercher_par_nom(p_texte text) RETURNS SETOF bigint
  LANGUAGE plpgsql STABLE SECURITY DEFINER SET search_path = pg_catalog, public, pg_temp AS $$
DECLARE
  ctx bigint := NULLIF(current_setting('piliqi.etablissement_id', true), '')::bigint;
  motif text;
BEGIN
  IF ctx IS NULL OR p_texte IS NULL OR char_length(public.sans_casse_ni_accents(p_texte)) < 3 THEN
    RETURN;
  END IF;
  motif := '%' || replace(replace(replace(public.sans_casse_ni_accents(p_texte), '!', '!!'), '%', '!%'), '_', '!_') || '%';
  RETURN QUERY
    WITH trouves AS MATERIALIZED (
      SELECT d.id FROM public.documents_essai d WHERE d.etablissement_id = ctx AND d.nom_cle LIKE motif ESCAPE '!'
    )
    SELECT t.id FROM trouves t ORDER BY t.id DESC LIMIT 50;
END $$;
REVOKE EXECUTE ON FUNCTION public.documents_essai_chercher_par_nom(text) FROM PUBLIC;
GRANT EXECUTE ON FUNCTION public.documents_essai_chercher_par_nom(text) TO piliqi_app;
-- sous une politique qui lit le contexte, LIKE n'est jamais une condition d'index (non étanche) : la politique de la
-- fonction de recherche ne pose aucune condition, la fonction filtre elle-même par l'établissement du contexte
CREATE POLICY documents_essai_fn_recherche_lecture ON documents_essai FOR SELECT TO piliqi_migrations USING (true);

\echo '=== 4. Données de départ (superutilisateur de l''essai : création d''une société et d''un établissement passe par leurs fonctions, hors de ce socle) ==='
\c essai_socle postgres
INSERT INTO societes (denomination, type_activite, statut, validee_le, created_at, updated_at) VALUES
  ('Alpha', 'entreprise', 'active', now(), now(), now()),        -- 1
  ('Beta', 'entreprise', 'active', now(), now(), now()),         -- 2
  ('Cabinet Gamma', 'cabinet', 'active', now(), now(), now()),   -- 3
  ('Cabinet Delta', 'cabinet', 'active', NULL, now(), now());    -- 4, non vérifié
INSERT INTO users (societe_id, role_societe, nom, created_at, updated_at) VALUES
  (1, 'proprietaire', 'P Alpha', now(), now()),        -- 1
  (1, 'membre', 'V A', now(), now()),                  -- 2 vendeur de A
  (1, 'membre', 'V B', now(), now()),                  -- 3 vendeur de B
  (1, 'administrateur', 'Adm tous', now(), now()),     -- 4
  (1, 'expert_comptable', 'EC déclaré', now(), now()), -- 5
  (2, 'proprietaire', 'P Beta', now(), now()),         -- 6
  (3, 'proprietaire', 'P Gamma', now(), now()),        -- 7
  (3, 'membre_cabinet', 'Collab Gamma', now(), now()), -- 8
  (3, 'membre_cabinet', 'Assistant Gamma', now(), now()), -- 9
  (4, 'proprietaire', 'P Delta', now(), now());        -- 10
INSERT INTO etablissements (societe_id, nom, territoire, created_at, updated_at) VALUES
  (1, 'A', 'metropole', now(), now()), (1, 'B', 'reunion', now(), now()), (2, 'Beta 1', 'guadeloupe', now(), now()),
  (3, 'Gamma siège', 'saint_pierre_et_miquelon', now(), now()), (4, 'Delta siège', NULL, now(), now());
INSERT INTO affectations (societe_id, user_id, etablissement_id, role, created_at) VALUES
  (1, 2, 1, 'vendeur', now()), (1, 3, 2, 'vendeur', now()), (1, 4, NULL, NULL, now()), (3, 8, 4, NULL, now()), (3, 9, 4, NULL, now());
INSERT INTO liens_cabinet (societe_id, cabinet_id, etat, tous_les_etablissements, created_at, updated_at) VALUES
  (1, 3, 'actif', false, now(), now()),   -- 1 : Alpha liée à Gamma, établissement A seul
  (2, 3, 'fini', true, now(), now()),     -- 2 : Beta, lien fini
  (1, NULL, 'declare', true, now(), now()), -- 3 : Alpha, expert-comptable déclaré
  (2, 4, 'actif', true, now(), now());    -- 4 : Beta liée à Delta, cabinet non vérifié
INSERT INTO autorisations_cabinet (societe_id, lien_id, autorisation) VALUES (1, 1, 'charges'), (1, 3, 'charges'), (2, 4, 'charges');
INSERT INTO etablissements_cabinet (societe_id, lien_id, etablissement_id) VALUES (1, 1, 1);
INSERT INTO comptes_expert_comptable (societe_id, lien_id, user_id) VALUES (1, 3, 5);
INSERT INTO dossiers_cabinet (societe_id, lien_id, client_societe_id) VALUES (3, 1, 1);
INSERT INTO equipes_dossier (societe_id, dossier_id, user_id, role) VALUES (3, 1, 8, 'collaborateur_comptable'), (3, 1, 9, 'assistant');
INSERT INTO taux_du_site (code, taux) VALUES ('normal', 2000), ('reduit', 1000);
INSERT INTO demandes_editeur (societe_id, objet, created_at) VALUES (1, 'Demande de récupération', now());
INSERT INTO tetes_journal_audit (societe_id, etablissement_id, sequence, updated_at) VALUES
  (1, NULL, 0, now()), (1, 1, 0, now()), (1, 2, 0, now()), (2, NULL, 0, now()), (2, 3, 0, now());
-- le déclencheur de l'auteur est SECURITY DEFINER : il lit sous les politiques du rôle des migrations, donc dans le
-- contexte posé, même pour le superutilisateur de l'essai
SELECT essai.poser('1', '2', '2', '2', '1');
INSERT INTO documents_essai (societe_id, etablissement_id, statut, nom, total_ttc, auteur_id, created_at, updated_at) VALUES
  (1, 2, 'brouillon', 'Document de B', 1000, 3, now(), now());
SELECT essai.poser('2', '3', '3', '3', '2');
INSERT INTO documents_essai (societe_id, etablissement_id, statut, nom, total_ttc, auteur_id, created_at, updated_at) VALUES
  (2, 3, 'brouillon', 'Document de Beta', 2000, 6, now(), now());

\echo '=== 5. Essais sous le rôle de PILIQI ==='
\c essai_socle piliqi_app
SET statement_timeout = '5s';
SELECT essai.verifie(current_user = 'piliqi_app' AND current_setting('TimeZone') = 'UTC', 'T00 rôle de PILIQI, fuseau UTC reçu de la base');
SELECT essai.verifie(lower('ÉÀÇ') = 'éàç', 'T00 lower() sous la collation builtin C.UTF-8');
-- T01 sans contexte, aucune ligne
SELECT essai.verifie(essai.compte('SELECT 1 FROM societes') + essai.compte('SELECT 1 FROM users') + essai.compte('SELECT 1 FROM etablissements')
  + essai.compte('SELECT 1 FROM documents_essai') + essai.compte('SELECT 1 FROM actions_traitees') + essai.compte('SELECT 1 FROM journal_audit')
  + essai.compte('SELECT 1 FROM liens_cabinet') + essai.compte('SELECT 1 FROM pieces_du_lien') + essai.compte('SELECT 1 FROM notes_du_cabinet')
  + essai.compte('SELECT 1 FROM demandes_editeur') + essai.compte('SELECT 1 FROM fiches_de_la_societe')
  + essai.compte('SELECT 1 FROM depenses_essai') = 0, 'T01 sans contexte, aucune ligne');
SELECT essai.refus($$SELECT current_setting('piliqi.societe_id')::bigint$$, '42704', 'T01 current_setting sans son second argument plante sans contexte');
SELECT set_config('piliqi.societe_id', '', false);
SELECT essai.refus($$SELECT current_setting('piliqi.societe_id', true)::bigint$$, '22P02', 'T01 valeur vide sans NULLIF : la conversion plante');
-- T02 panneau de l'établissement A (vendeur de A)
SELECT essai.poser('1', '1', '1', '1', '1');
SELECT essai.verifie(essai.compte('SELECT 1 FROM etablissements') = 1, 'T02 panneau de A : un seul établissement lisible');
SELECT essai.verifie(essai.compte('SELECT 1 FROM documents_essai') = 0, 'T02 panneau de A : aucun document de B ni de Beta');
INSERT INTO documents_essai (societe_id, etablissement_id, statut, nom, total_ttc, auteur_id, created_at, updated_at)
  VALUES (1, 1, 'brouillon', 'Crème brûlée', 1250, 2, now(), now()) RETURNING id AS doc_a, nom_cle \gset
SELECT essai.verifie(:'nom_cle' = 'creme brulee', 'T02 INSERT … RETURNING passe la lecture, colonne générée calculée');
SELECT essai.refus($$INSERT INTO documents_essai (societe_id, etablissement_id, statut, nom, total_ttc, auteur_id, created_at, updated_at)
  VALUES (1, 2, 'brouillon', 'Intrus', 1, 1, now(), now())$$, '42501', 'T02 écriture dans B refusée par la politique (après le déclencheur de l''auteur)');
SELECT essai.verifie(essai.touchees('UPDATE documents_essai SET nom = ''changé'' WHERE etablissement_id = 2') = 0,
  'T02 modification d''une ligne de B : zéro ligne, sans erreur');
SELECT essai.verifie(essai.touchees('DELETE FROM documents_essai WHERE etablissement_id = 2') = 0, 'T02 suppression dans B : zéro ligne');
SELECT essai.refus($$INSERT INTO documents_essai (societe_id, etablissement_id, statut, nom, total_ttc, auteur_id, created_at, updated_at)
  VALUES (1, 3, 'brouillon', 'Autre société', 1, 1, now(), now())$$, '42501', 'T02 ligne d''un établissement d''une autre société refusée');
SELECT essai.refus($$INSERT INTO documents_essai (societe_id, etablissement_id, statut, nom, total_ttc, auteur_id, created_at, updated_at)
  VALUES (1, 1, 'brouillon', 'Auteur étranger', 1, 6, now(), now())$$, 'P0001', 'T02 auteur d''une autre société : le déclencheur ne le trouve pas dans la société');
-- T03 écriture sans lecture : INSERT … RETURNING exige les établissements où écrire parmi les lisibles
SELECT essai.poser('1', '1', '', '1', '1');
SELECT essai.refus($$INSERT INTO documents_essai (societe_id, etablissement_id, statut, nom, total_ttc, auteur_id, created_at, updated_at)
  VALUES (1, 1, 'brouillon', 'Sans lecture', 1, 2, now(), now()) RETURNING id$$, '42501', 'T03 établissement où écrire absent des lisibles : INSERT … RETURNING refusé');
-- T04 index sous la sécurité des lignes : comparaison d'une colonne à une valeur du même type
SELECT essai.poser('1', '1', '1', '1', '1');
SET enable_seqscan = off;
SELECT essai.verifie(essai.plan($$SELECT id FROM documents_essai WHERE etablissement_id = 1 AND nom_cle = 'creme brulee'$$) ~ 'documents_essai_etablissement_id_nom_cle_idx[^\n]*\n[^\n]*Index Cond: [^\n]*nom_cle = ',
  'T04 égalité sur la colonne générée : index B-tree utilisé sous la sécurité des lignes');
\echo 'T04 plan d''un LIKE sous la sécurité des lignes (rôle de PILIQI) :'
SELECT essai.plan($$SELECT id FROM documents_essai WHERE etablissement_id = 1 AND nom_cle LIKE '%reme%'$$) AS plan_like_piliqi;
RESET enable_seqscan;
SELECT essai.verifie(essai.compte('SELECT * FROM public.documents_essai_chercher_par_nom(''CRÈME'')') = 1, 'T04 recherche « contient » par sa fonction : une ligne');
SELECT essai.verifie(essai.compte('SELECT * FROM public.documents_essai_chercher_par_nom(''de B'')') = 0, 'T04 recherche « contient » : jamais un autre établissement');
SELECT essai.verifie(essai.compte('SELECT * FROM public.documents_essai_chercher_par_nom(''%'')') = 0, 'T04 recherche « contient » : moins de 3 caractères, rien');
BEGIN;
INSERT INTO documents_essai (societe_id, etablissement_id, statut, nom, total_ttc, auteur_id, created_at, updated_at) VALUES
  (1, 1, 'brouillon', 'Promo 10% ici', 1, 2, now(), now()), (1, 1, 'brouillon', 'Promo 100 ici', 1, 2, now(), now());
SELECT essai.verifie(essai.compte('SELECT * FROM public.documents_essai_chercher_par_nom(''10%'')') = 1, 'T04 « % » tapé se cherche tel quel (échappé par « ! »)');
SELECT essai.verifie(essai.compte('SELECT * FROM public.documents_essai_chercher_par_nom(''o_1'')') = 0, 'T04 « _ » tapé se cherche tel quel');
SELECT essai.verifie(essai.compte('SELECT * FROM public.documents_essai_chercher_par_nom(''o 1'')') = 2, 'T04 recherche « contient » : les deux promotions');
ROLLBACK;
-- 5 000 lignes de plus dans A, le temps d'une transaction annulée, pour que le planificateur choisisse selon les index
\c essai_socle postgres
LOAD 'auto_explain';
SELECT essai.poser('1', '1', '1', '1', '1');
BEGIN;
INSERT INTO documents_essai (societe_id, etablissement_id, statut, nom, total_ttc, auteur_id, created_at, updated_at)
  SELECT 1, 1, 'brouillon', md5(g::text), 1, 1, now(), now() FROM generate_series(1, 5000) AS g;
-- la question n'est pas le choix du planificateur sur une petite table (le test « vitesse » le vérifie sur la grande
-- base) mais ce qu'il a le droit de faire : seuls restent la clé primaire et l'index par trigrammes, sans lecture séquentielle
ALTER TABLE lignes_essai DROP CONSTRAINT lignes_essai_etablissement_id_document_id_fk;  -- elle tient à l'unicité retirée
ALTER TABLE documents_essai DROP CONSTRAINT documents_essai_etablissement_id_uuid_unique, DROP CONSTRAINT documents_essai_etablissement_id_id_unique;
DROP INDEX documents_essai_societe_id_etablissement_id_idx, documents_essai_etablissement_id_nom_cle_idx, documents_essai_brouillons_idx,
  documents_essai_societe_id_auteur_id_idx;
ANALYZE documents_essai;
SET LOCAL enable_seqscan = off;
SET LOCAL ROLE piliqi_migrations;
\echo 'T04 plan de la requête de la fonction de recherche, sous son rôle (politique sans condition) :'
SELECT essai.plan($$WITH trouves AS MATERIALIZED (SELECT d.id FROM public.documents_essai d
  WHERE d.etablissement_id = NULLIF(current_setting('piliqi.etablissement_id', true), '')::bigint AND d.nom_cle LIKE '%reme%' ESCAPE '!')
  SELECT t.id FROM trouves t ORDER BY t.id DESC LIMIT 50$$) AS plan_fonction;
SELECT essai.verifie(essai.plan($$WITH trouves AS MATERIALIZED (SELECT d.id FROM public.documents_essai d
  WHERE d.etablissement_id = NULLIF(current_setting('piliqi.etablissement_id', true), '')::bigint AND d.nom_cle LIKE '%reme%' ESCAPE '!')
  SELECT t.id FROM trouves t ORDER BY t.id DESC LIMIT 50$$) ~ 'Index Cond: [^\n]*nom_cle ~~',
  'T04 sous le rôle de la fonction (politique sans condition) : LIKE est une condition de l''index par trigrammes');
RESET ROLE;
SET LOCAL ROLE piliqi_app;
\echo 'T04 plan de la même recherche sous le rôle de PILIQI (politique qui lit le contexte) :'
SELECT essai.plan($$SELECT d.id FROM public.documents_essai d WHERE d.etablissement_id = 1 AND d.nom_cle LIKE '%reme%' ESCAPE '!'$$) AS plan_piliqi;
SELECT essai.verifie(essai.plan($$SELECT d.id FROM public.documents_essai d WHERE d.etablissement_id = 1 AND d.nom_cle LIKE '%reme%' ESCAPE '!'$$) !~ 'Index Cond: [^\n]*~~',
  'T04 sous la sécurité des lignes du rôle de PILIQI : LIKE n''est jamais une condition d''index (tables-de-la-base.md:106)');
RESET ROLE;
SET LOCAL auto_explain.log_min_duration = 0;
SET LOCAL auto_explain.log_nested_statements = on;
SET LOCAL auto_explain.log_level = notice;
SET LOCAL ROLE piliqi_app;
\echo 'T04 plan lu de l''intérieur de la fonction (auto_explain, log_nested_statements), sous le rôle de PILIQI :'
SELECT count(*) AS trouves FROM public.documents_essai_chercher_par_nom('crème');
RESET ROLE;
-- fonctions des extensions sans EXECUTE pour PUBLIC (retiré par le script d'installation) : la recherche passe encore
-- par l'index par trigrammes, les fonctions de la classe d'opérateurs n'étant jamais appelées par un rôle
SELECT essai.verifie(NOT EXISTS (SELECT 1 FROM pg_proc p JOIN pg_depend d ON d.classid = 'pg_proc'::regclass AND d.objid = p.oid AND d.deptype = 'e'
  WHERE has_function_privilege('piliqi_app', p.oid, 'EXECUTE') AND p.pronamespace = 'public'::regnamespace),
  'T04 fonctions des extensions : plus aucune exécutable par le rôle de PILIQI');
SET LOCAL ROLE piliqi_app;
SELECT essai.verifie(essai.compte($$SELECT * FROM public.documents_essai_chercher_par_nom('crème')$$) = 1,
  'T04 fonctions des extensions sans EXECUTE : la recherche par l''index par trigrammes passe encore');
SELECT essai.verifie(essai.plan($$SELECT d.id FROM public.documents_essai d WHERE d.etablissement_id = 1 AND d.nom_cle LIKE '%reme%' ESCAPE '!'$$) ~ 'documents_essai_recherche_trgm_idx',
  'T04 fonctions des extensions sans EXECUTE : le plan du rôle de PILIQI lit encore l''index par trigrammes');
RESET ROLE;
ROLLBACK;
\c essai_socle piliqi_app
SET statement_timeout = '5s';
SELECT essai.poser('1', '1', '1', '1', '1');
-- T05 niveau Société : fiches de la société, société où écrire
INSERT INTO fiches_de_la_societe (societe_id, nom, numero, auteur_id, created_at, updated_at)
  VALUES (1, 'Fournisseur Élan', 'fa-001/27', 2, now(), now()) RETURNING numero_cle \gset
SELECT essai.verifie(:'numero_cle' = 'FA00127', 'T05 forme_compacte en colonne générée');
SELECT essai.refus($$INSERT INTO fiches_de_la_societe (societe_id, nom, numero, auteur_id, created_at, updated_at)
  VALUES (1, 'fournisseur elan', 'x', 2, now(), now())$$, '23505', 'T05 unicité sans casse ni accents dans la société');
SELECT essai.refus($$INSERT INTO fiches_de_la_societe (societe_id, nom, numero, auteur_id, created_at, updated_at)
  VALUES (1, 'Auteur étranger', 'x', 6, now(), now())$$, '23503', 'T05 auteur d''une autre société : clé composée (societe_id, auteur_id) refusée');
SELECT essai.verifie(essai.compte('SELECT 1 FROM users') = 5, 'T05 les comptes d''une autre société restent invisibles');
SELECT essai.poser('1', '', '1,2', '', '');
SELECT essai.verifie(essai.compte('SELECT 1 FROM fiches_de_la_societe') = 1, 'T05 ouverture de l''éditeur : lecture de la société');
SELECT essai.refus($$INSERT INTO fiches_de_la_societe (societe_id, nom, numero, auteur_id, created_at, updated_at)
  VALUES (1, 'Pendant l''ouverture', 'x', 1, now(), now())$$, '42501', 'T05 ouverture de l''éditeur : aucune écriture de la société');
SELECT essai.verifie(essai.touchees('UPDATE fiches_de_la_societe SET nom = ''Changée''') = 0, 'T05 ouverture de l''éditeur : modification, zéro ligne');
SELECT essai.verifie(essai.touchees('UPDATE documents_essai SET nom = ''Changé''') = 0, 'T05 ouverture de l''éditeur : aucun établissement où écrire');
-- T06 niveau Société et établissement : actions_traitees
SELECT essai.poser('1', '1', '1', '1', '1');
INSERT INTO actions_traitees (societe_id, etablissement_id, jeton, action, auteur_id, empreinte_demande, resultat_uuid, created_at)
  VALUES (1, 1, '01900000-0000-7000-8000-000000000001', 'facture.emettre', 2, repeat('a', 64), uuidv7(), now());
SELECT essai.refus($$INSERT INTO actions_traitees (societe_id, etablissement_id, jeton, action, auteur_id, empreinte_demande, created_at)
  VALUES (1, NULL, uuidv7(), 'charge.saisir', 2, repeat('a', 64), now())$$, '42501', 'T06 panneau de A : jeton de la société seule refusé');
SELECT essai.poser('1', '', '1,2', '1,2', '1');
INSERT INTO actions_traitees (societe_id, etablissement_id, jeton, action, auteur_id, empreinte_demande, created_at)
  VALUES (1, NULL, '01900000-0000-7000-8000-000000000002', 'charge.saisir', 1, repeat('b', 64), now());
SELECT essai.verifie(essai.compte('SELECT 1 FROM actions_traitees') = 2, 'T06 espace de la société : jetons de A et de la société');
SELECT essai.refus($$INSERT INTO actions_traitees (societe_id, etablissement_id, jeton, action, auteur_id, empreinte_demande, created_at)
  VALUES (1, 2, '01900000-0000-7000-8000-000000000001', 'facture.emettre', 3, repeat('a', 64), now())$$, '23505', 'T06 même jeton dans la société : unicité (societe_id, jeton)');
SELECT essai.poser('1', '1', '1', '1', '1');
SELECT essai.verifie(essai.compte('SELECT 1 FROM actions_traitees') = 1, 'T06 panneau de A : la ligne de la société est cachée');
-- T07 Racine
SELECT essai.verifie(essai.compte('SELECT 1 FROM societes') = 1 AND essai.compte('SELECT 1 FROM liens_cabinet') = 2,
  'T07 une société, ses liens (client et déclaration)');
SELECT essai.refus($$INSERT INTO etablissements (societe_id, nom, created_at, updated_at) VALUES (1, 'C', now(), now()) RETURNING id$$,
  '42501', 'T07 création d''un établissement hors de sa fonction refusée');
SELECT essai.verifie(essai.touchees('UPDATE etablissements SET nom = ''B changé'' WHERE id = 2') = 0, 'T07 établissement B depuis le panneau de A : zéro ligne');
SELECT essai.refus($$UPDATE societes SET type_activite = 'cabinet' WHERE id = 1$$, '42501', 'T07 type de la société : aucun droit de colonne');
-- T08 Site et Éditeur
SELECT essai.poser('', '', '', '', '');
SELECT essai.verifie(essai.compte('SELECT 1 FROM taux_du_site') = 2, 'T08 Site : lisible sans contexte');
SELECT essai.refus($$INSERT INTO taux_du_site (code, taux) VALUES ('x', 1)$$, '42501', 'T08 Site : aucun ajout par PILIQI');
SELECT essai.poser('1', '', '1,2', '', '');
SELECT essai.verifie(essai.compte('SELECT 1 FROM demandes_editeur') = 0, 'T08 Éditeur : invisible au contexte d''une société');
SELECT essai.poser('', '', '', '', '', '', '', '1');
SELECT essai.verifie(essai.compte('SELECT 1 FROM demandes_editeur') = 1, 'T08 Éditeur : lisible dans l''espace de l''éditeur');
-- T09 Lien : le cabinet Gamma dans son espace (liens actifs, sociétés clientes)
SELECT essai.poser('3', '', '4', '4', '3', '1', '1');
SELECT essai.verifie(essai.compte('SELECT 1 FROM liens_cabinet') = 2, 'T09 cabinet : ses liens (actif et fini)');
SELECT essai.verifie(essai.compte('SELECT 1 FROM autorisations_cabinet') = 1, 'T09 cabinet : cases de son lien actif seulement');
SELECT essai.verifie(essai.compte('SELECT 1 FROM etablissements_cabinet') = 0, 'T09 cabinet : établissements du lien illisibles sans le contexte du client');
SELECT essai.refus($$INSERT INTO pieces_du_lien (societe_id, lien_id, cabinet_id, libelle, auteur_cabinet_id, created_at)
  VALUES (1, 1, 3, 'Depuis l''espace du cabinet', 8, now())$$, '42501', 'T09 cabinet dans son espace : aucune écriture chez le client');
SELECT essai.poser('3', '', '4', '4', '3', '', '');
SELECT essai.verifie(essai.compte('SELECT 1 FROM autorisations_cabinet') = 0, 'T09 cabinet sans lien actif dans le contexte : rien du client');
-- T10 verrouiller_lien_du_cabinet puis contexte du client dans la transaction du geste
SELECT essai.poser('3', '', '4', '4', '3', '1', '1');
SELECT uuid AS lien1 FROM liens_cabinet WHERE id = 1 \gset
SELECT uuid AS lien2 FROM liens_cabinet WHERE id = 2 \gset
BEGIN;
SELECT lien_id, societe_id, tous_les_etablissements, etablissements FROM public.verrouiller_lien_du_cabinet(:'lien1', 8, 'charges', NULL, 'saisir') \gset v_
SELECT essai.verifie(:'v_etablissements' = '1' AND :'v_societe_id' = '1', 'T10 verrou du lien : rend la société cliente et l''établissement ouvert');
SELECT essai.poser_dans_la_transaction('1', '', :'v_etablissements', '', '1', '', '');
INSERT INTO pieces_du_lien (societe_id, lien_id, cabinet_id, libelle, auteur_cabinet_id, created_at)
  VALUES (1, 1, 3, 'Saisie du cabinet', 8, now());
SELECT essai.refus($$INSERT INTO pieces_du_lien (societe_id, lien_id, cabinet_id, libelle, auteur_cabinet_id, created_at)
  VALUES (1, 1, NULL, 'Sans cabinet', 8, now())$$, '23514', 'T10 auteur du cabinet sans cabinet_id : contrainte nommée');
SELECT essai.refus($$INSERT INTO pieces_du_lien (societe_id, lien_id, cabinet_id, libelle, auteur_id, auteur_cabinet_id, created_at)
  VALUES (1, 1, 3, 'Deux auteurs', 2, 8, now())$$, '23514', 'T10 deux auteurs : contrainte un_auteur');
SELECT essai.refus($$INSERT INTO pieces_du_lien (societe_id, lien_id, cabinet_id, libelle, auteur_cabinet_id, created_at)
  VALUES (1, 1, 4, 'Autre cabinet', 10, now())$$, '23503', 'T10 cabinet qui n''est pas celui du lien : clé (societe_id, lien_id, cabinet_id)');
SELECT essai.refus($$INSERT INTO suivis_du_lien (societe_id, lien_id, etablissement_id, cabinet_id, etat, auteur_cabinet_id, created_at)
  VALUES (1, 1, 1, 3, 'traitee', 8, now())$$, '42501', 'T10 contexte de lecture : aucun établissement où écrire');
SELECT essai.verifie(essai.compte('SELECT 1 FROM etablissements_cabinet') = 1, 'T10 contexte du client : l''établissement ouvert se lit');
COMMIT;
SELECT essai.verifie(essai.contexte() = '3||4|4|3|1|1|', 'T10 contexte de la page revenu après le COMMIT du geste');
SELECT essai.refus(format($$SELECT * FROM public.verrouiller_lien_du_cabinet(%L, 8, 'charges', NULL, 'saisir')$$, :'lien2'), 'P0001', 'T10 lien fini');
SELECT essai.refus(format($$SELECT * FROM public.verrouiller_lien_du_cabinet(%L, 8, 'paie', NULL, 'saisir')$$, :'lien1'), 'P0001', 'T10 case non accordée');
SELECT essai.refus(format($$SELECT * FROM public.verrouiller_lien_du_cabinet(%L, 9, 'charges', NULL, 'valider')$$, :'lien1'), 'P0001', 'T10 assistant qui valide : compte non autorisé');
SELECT essai.refus(format($$SELECT * FROM public.verrouiller_lien_du_cabinet(%L, 8, 'charges', NULL, 'effacer')$$, :'lien1'), 'P0001', 'T10 geste inconnu');
\c essai_socle postgres
SELECT uuid AS etab_b FROM etablissements WHERE id = 2 \gset
SELECT uuid AS lien4 FROM liens_cabinet WHERE id = 4 \gset
SELECT uuid AS lien3 FROM liens_cabinet WHERE id = 3 \gset
\c essai_socle piliqi_app
SET statement_timeout = '5s';
SELECT essai.poser('3', '', '4', '4', '3', '1', '1');
SELECT essai.refus(format($$SELECT * FROM public.verrouiller_lien_du_cabinet(%L, 8, 'charges', %L, 'saisir')$$, :'lien1', :'etab_b'), 'P0001', 'T10 établissement non ouvert');
SELECT essai.refus(format($$SELECT * FROM public.verrouiller_lien_du_cabinet(%L, 8, 'charges', NULL, 'saisir')$$, :'lien4'), 'P0001', 'T10 lien d''un autre cabinet : introuvable');
SELECT essai.poser('4', '', '5', '5', '4', '4', '2');
SELECT essai.refus(format($$SELECT * FROM public.verrouiller_lien_du_cabinet(%L, 10, 'charges', NULL, 'lire')$$, :'lien4'), 'P0001', 'T10 cabinet non vérifié');
SELECT essai.poser('1', '', '1,2', '', '');
SELECT etablissements AS v_decl FROM public.verrouiller_lien_du_cabinet(:'lien3', 5, 'charges', NULL, 'valider') \gset
SELECT essai.verifie(:'v_decl' = '1,2', 'T10 expert-comptable déclaré : sa déclaration, tous les établissements');
SELECT essai.refus(format($$SELECT * FROM public.verrouiller_lien_du_cabinet(%L, 2, 'charges', NULL, 'valider')$$, :'lien3'), 'P0001', 'T10 vendeur sur la déclaration : compte non autorisé');
-- T11 contexte rendu après un geste validé ou annulé dans une transaction externe (point de sauvegarde, comme un test)
SELECT essai.poser('1', '1', '1', '1', '1');
BEGIN;
SAVEPOINT geste_valide;
SELECT current_setting('piliqi.societe_id') AS avant_s, current_setting('piliqi.etablissement_id') AS avant_ea,
  current_setting('piliqi.etablissements_lisibles') AS avant_l, current_setting('piliqi.etablissements_ecriture') AS avant_e,
  current_setting('piliqi.societe_ecriture') AS avant_se \gset
SELECT essai.poser_dans_la_transaction('2', '3', '3', '3', '2');
RELEASE SAVEPOINT geste_valide;
SELECT essai.verifie(current_setting('piliqi.societe_id') = '2', 'T11 sans finally, le contexte du geste reste après la fin de son point de sauvegarde');
SELECT essai.poser_dans_la_transaction(:'avant_s', :'avant_ea', :'avant_l', :'avant_e', :'avant_se');
SELECT essai.verifie(essai.contexte() = '1|1|1|1|1|||', 'T11 le finally du geste remet les valeurs lues avant');
SAVEPOINT geste_annule;
SELECT essai.poser_dans_la_transaction('2', '3', '3', '3', '2');
ROLLBACK TO SAVEPOINT geste_annule;
SELECT essai.verifie(essai.contexte() = '1|1|1|1|1|||', 'T11 geste annulé : contexte d''avant');
COMMIT;
SELECT essai.verifie(essai.contexte() = '1|1|1|1|1|||', 'T11 après la transaction externe : contexte de la page');
BEGIN;
SELECT essai.poser('2', '3', '3', '3', '2');
ROLLBACK;
SELECT essai.verifie(essai.contexte() = '1|1|1|1|1|||', 'T11 set_config(…, false) annulé avec sa transaction : il ne sert jamais dans une transaction');
-- T12 retrait du contexte réglage par réglage, jamais RESET ALL
SELECT public.poser_le_contexte('1', '1', '1', '1', '1', NULL, NULL, NULL, false);
SELECT essai.verifie(essai.contexte() = '1|1|1|1|1|||', 'T11 poser_le_contexte(…, false) : la pose de page reste après la fonction');
BEGIN;
SELECT public.poser_le_contexte('2', '3', '3', '3', '2', NULL, NULL, NULL, true);
SELECT essai.verifie(essai.contexte() = '2|3|3|3|2|||', 'T11 poser_le_contexte(…, true) : le contexte du geste vaut dans sa transaction');
COMMIT;
SELECT essai.verifie(essai.contexte() = '1|1|1|1|1|||', 'T11 poser_le_contexte(…, true) : la fin de la transaction rend le contexte de la page');
SELECT public.retirer_le_contexte();
SELECT essai.verifie(num_nonnulls(NULLIF(current_setting('piliqi.societe_id', true), ''), NULLIF(current_setting('piliqi.etablissement_id', true), ''),
  NULLIF(current_setting('piliqi.etablissements_lisibles', true), ''), NULLIF(current_setting('piliqi.etablissements_ecriture', true), ''),
  NULLIF(current_setting('piliqi.societe_ecriture', true), ''), NULLIF(current_setting('piliqi.liens_actifs', true), ''),
  NULLIF(current_setting('piliqi.societes_clientes', true), ''), NULLIF(current_setting('piliqi.operateur_id', true), '')) = 0,
  'T12 retirer_le_contexte : les huit réglages vides');
SELECT essai.verifie(current_setting('statement_timeout') = '5s' AND current_setting('TimeZone') = 'UTC'
  AND essai.compte('SELECT 1 FROM documents_essai') = 0, 'T12 contexte retiré : délais et fuseau gardés, aucune ligne');
-- T13 niveau Cabinet et ligne du cabinet que le client écrit
SELECT essai.poser('3', '', '4', '4', '3', '1', '1');
INSERT INTO notes_du_cabinet (societe_id, lien_id, client_societe_id, texte, auteur_id, created_at) VALUES (3, 1, 1, 'Note du cabinet', 8, now());
SELECT essai.refus($$INSERT INTO notes_du_cabinet (societe_id, type_societe, lien_id, client_societe_id, texte, auteur_id, created_at)
  VALUES (3, 'entreprise', 1, 1, 'x', 8, now())$$, '23514', 'T13 type_societe autre que cabinet : contrainte nommée');
SELECT essai.poser('1', '', '1,2', '1,2', '1');
SELECT essai.refus($$INSERT INTO notes_du_cabinet (societe_id, lien_id, client_societe_id, texte, auteur_id, created_at)
  VALUES (1, 1, 3, 'x', 1, now())$$, '23503', 'T13 table du cabinet dans une société qui n''est pas un cabinet : clé (societe_id, type_societe)');
INSERT INTO notes_du_cabinet (societe_id, lien_id, client_societe_id, texte, auteur_client_id, created_at) VALUES (3, 1, 1, 'Réponse du client', 1, now());
SELECT essai.verifie(essai.compte('SELECT 1 FROM notes_du_cabinet') = 2, 'T13 le client lit les lignes de son lien chez le cabinet');
SELECT essai.refus($$INSERT INTO notes_du_cabinet (societe_id, lien_id, client_societe_id, texte, auteur_client_id, created_at)
  VALUES (4, 1, 1, 'Mauvais cabinet', 1, now())$$, '23503', 'T13 ligne vers un cabinet sans ce lien : clé (societe_id, lien_id, client_societe_id)');
-- T14 garde_auteur_de_l_etablissement et ordre des déclencheurs
SELECT essai.poser('1', '1', '1', '1', '1');
SELECT essai.refus($$INSERT INTO documents_essai (societe_id, etablissement_id, statut, nom, total_ttc, auteur_id, created_at, updated_at)
  VALUES (1, 1, 'brouillon', 'Vendeur de B', 1, 3, now(), now())$$, 'P0001', 'T14 vendeur de B auteur dans A refusé');
SELECT essai.refus($$INSERT INTO documents_essai (societe_id, etablissement_id, statut, nom, total_ttc, auteur_id, created_at, updated_at)
  VALUES (1, 1, 'brouillon', 'Expert-comptable', 1, 5, now(), now())$$, 'P0001', 'T14 expert-comptable déclaré auteur refusé');
INSERT INTO documents_essai (societe_id, etablissement_id, statut, nom, total_ttc, auteur_id, created_at, updated_at)
  VALUES (1, 1, 'brouillon', 'Administrateur', 1, 4, now(), now()), (1, 1, 'brouillon', 'Propriétaire', 1, 1, now(), now());
SELECT essai.verifie(essai.touchees(format($$UPDATE documents_essai SET statut = 'emis', numero = 'F-1', emis_le = now() WHERE id = %s$$, :doc_a)) = 1,
  'T14 émission d''un brouillon');
SELECT essai.refus(format($$UPDATE documents_essai SET total_ttc = 1 WHERE id = %s$$, :doc_a), 'P0001', 'T14 document émis : montant figé');
SELECT essai.refus(format($$UPDATE documents_essai SET auteur_id = 3 WHERE id = %s$$, :doc_a), 'P0001', 'T14 rang 10 avant rang 20 : le figement refuse d''abord');
SELECT essai.etat_de(format($$UPDATE documents_essai SET auteur_id = 3 WHERE id = %s$$, :doc_a)) AS message_du_premier_declencheur;
SELECT essai.refus(format($$DELETE FROM documents_essai WHERE id = %s$$, :doc_a), 'P0001', 'T14 document émis : suppression refusée');
SELECT essai.verifie(essai.touchees(format($$UPDATE documents_essai SET updated_at = now() WHERE id = %s$$, :doc_a)) = 1,
  'T14 colonne non figée d''un document émis : modifiable');
SELECT essai.verifie(essai.touchees($$DELETE FROM documents_essai WHERE nom = 'Administrateur'$$) = 1, 'T14 brouillon : supprimable');
SELECT essai.refus('TRUNCATE documents_essai', '42501', 'T14 TRUNCATE : aucun droit');
-- T18 clé composée (etablissement_id, …) d'une table d'un établissement vers une autre (tables-de-la-base.md:46),
-- dans une transaction annulée ; le document 1 est celui de B
BEGIN;
SELECT essai.verifie(essai.touchees(format($$INSERT INTO lignes_essai (societe_id, etablissement_id, document_id, libelle, created_at, updated_at)
  VALUES (1, 1, %s, 'Ligne de A', now(), now())$$, :doc_a)) = 1, 'T18 ligne de A vers un document de A');
SELECT essai.refus($$INSERT INTO lignes_essai (societe_id, etablissement_id, document_id, libelle, created_at, updated_at)
  VALUES (1, 1, 1, 'Ligne de A vers B', now(), now())$$, '23503', 'T18 ligne de A vers un document de B : refusée par la clé (etablissement_id, document_id)');
SELECT essai.verifie(essai.compte('SELECT 1 FROM lignes_essai') = 1, 'T18 la ligne refusée n''est pas écrite');
ROLLBACK;
-- T15 journal d'audit en ajout seul, chaîné sur sa ligne de tête
BEGIN;
SELECT sequence AS seq, COALESCE(empreinte, repeat('0', 64)) AS prec FROM tetes_journal_audit WHERE societe_id = 1 AND etablissement_id = 1 FOR UPDATE \gset
SELECT encode(sha256(convert_to('document.emis', 'UTF8')), 'hex') AS contenu \gset
INSERT INTO journal_audit (societe_id, etablissement_id, sequence, action, auteur_id, cible_sorte, cible_uuid, empreinte_precedente, empreinte_contenu, empreinte, created_at)
  VALUES (1, 1, :seq + 1, 'document.emis', 2, 'document', uuidv7(), :'prec', :'contenu', encode(sha256(convert_to(:'prec' || :'contenu', 'UTF8')), 'hex'), now())
  RETURNING uuid AS entree, empreinte AS emp \gset
UPDATE tetes_journal_audit SET sequence = :seq + 1, empreinte = :'emp', updated_at = now() WHERE societe_id = 1 AND etablissement_id = 1;
COMMIT;
SELECT essai.verifie(essai.compte('SELECT 1 FROM journal_audit WHERE sequence = 1') = 1, 'T15 entrée ajoutée, tête avancée');
SELECT essai.refus($$UPDATE journal_audit SET action = 'x'$$, '42501', 'T15 journal : aucune modification (droit)');
SELECT essai.refus($$DELETE FROM journal_audit$$, '42501', 'T15 journal : aucune suppression (droit)');
SELECT essai.refus($$TRUNCATE journal_audit$$, '42501', 'T15 journal : aucun vidage (droit)');
SELECT essai.refus($$SELECT 1 FROM journal_audit FOR UPDATE$$, '42501', 'T15 journal : aucun verrou de ligne (il demande le droit UPDATE)');
SELECT essai.verifie(essai.touchees(format($$SELECT public.effacer_cible_du_journal_audit(%L)$$, :'entree')) = 1, 'T15 fonction d''effacement : le rôle des migrations passe le déclencheur');
SELECT essai.verifie(essai.compte(format('SELECT 1 FROM journal_audit WHERE cible_uuid IS NULL AND sequence = 1 AND empreinte = %L AND empreinte_contenu = %L', :'emp', :'contenu')) = 1,
  'T15 cible effacée, rang, empreinte du contenu et empreinte de chaîne gardés');
-- T16 verrou du propriétaire (W29)
SELECT essai.verifie(essai.touchees('SELECT public.verrouiller_proprietaire_de_la_societe(1)') = 1, 'T16 propriétaire : verrou pris');
SELECT essai.refus('SELECT public.verrouiller_proprietaire_de_la_societe(4)', 'P0001', 'T16 administrateur : compte non propriétaire');
SELECT essai.refus('SELECT public.verrouiller_proprietaire_de_la_societe(6)', 'P0001', 'T16 propriétaire d''une autre société : refusé');
-- T17 jour du calendrier de l'établissement, de part et d'autre de minuit local, heure d'hiver et d'été
SELECT essai.verifie(public.fuseau_du_territoire('metropole') = 'Europe/Paris' AND public.fuseau_du_territoire('corse') = 'Europe/Paris'
  AND public.fuseau_du_territoire('guadeloupe') = 'America/Guadeloupe' AND public.fuseau_du_territoire('martinique') = 'America/Martinique'
  AND public.fuseau_du_territoire('guyane') = 'America/Cayenne' AND public.fuseau_du_territoire('reunion') = 'Indian/Reunion'
  AND public.fuseau_du_territoire('mayotte') = 'Indian/Mayotte' AND public.fuseau_du_territoire('saint_martin') = 'America/Marigot'
  AND public.fuseau_du_territoire('saint_barthelemy') = 'America/St_Barthelemy'
  AND public.fuseau_du_territoire('saint_pierre_et_miquelon') = 'America/Miquelon'
  AND public.fuseau_du_territoire('ailleurs') IS NULL, 'T17 fuseau de chacun des dix territoires, aucun pour un territoire inconnu');
SELECT essai.verifie((SELECT count(*) FROM pg_timezone_names WHERE name IN ('Europe/Paris', 'America/Guadeloupe', 'America/Martinique',
  'America/Cayenne', 'Indian/Reunion', 'Indian/Mayotte', 'America/Marigot', 'America/St_Barthelemy', 'America/Miquelon')) = 9,
  'T17 les neuf fuseaux sont connus de la base');
SELECT essai.poser('1', '', '1,2', '1,2', '1');
SELECT essai.verifie(public.jour_de_l_etablissement(1, '2027-01-14 22:59:59+00') = '2027-01-14'
  AND public.jour_de_l_etablissement(1, '2027-01-14 23:00:00+00') = '2027-01-15', 'T17 métropole, hiver : minuit local à 23 h UTC');
SELECT essai.verifie(public.jour_de_l_etablissement(1, '2027-07-14 21:59:59+00') = '2027-07-14'
  AND public.jour_de_l_etablissement(1, '2027-07-14 22:00:00+00') = '2027-07-15', 'T17 métropole, été : minuit local à 22 h UTC');
SELECT essai.verifie(public.jour_de_l_etablissement(2, '2027-01-14 19:59:59+00') = '2027-01-14'
  AND public.jour_de_l_etablissement(2, '2027-01-14 20:00:00+00') = '2027-01-15', 'T17 La Réunion : minuit local à 20 h UTC');
SELECT essai.refus($$SELECT public.jour_de_l_etablissement(3, now())$$, 'P0001', 'T17 établissement d''une autre société : introuvable, comme un établissement qui n''existe pas');
SELECT essai.refus($$SELECT public.jour_de_l_etablissement(999, now())$$, 'P0001', 'T17 établissement qui n''existe pas : introuvable');
SELECT essai.refus($$SELECT public.jour_de_l_etablissement(1, NULL)$$, 'P0001', 'T17 instant absent : refusé, jamais un jour nul');
SELECT essai.poser('2', '3', '3', '3', '2');
SELECT essai.verifie(public.jour_de_l_etablissement(3, '2027-01-15 03:59:59+00') = '2027-01-14'
  AND public.jour_de_l_etablissement(3, '2027-01-15 04:00:00+00') = '2027-01-15', 'T17 Guadeloupe : minuit local à 4 h UTC');
SELECT essai.poser('3', '4', '4', '4', '3');
SELECT essai.verifie(public.jour_de_l_etablissement(4, '2027-01-15 02:59:59+00') = '2027-01-14'
  AND public.jour_de_l_etablissement(4, '2027-01-15 03:00:00+00') = '2027-01-15'
  AND public.jour_de_l_etablissement(4, '2027-07-15 01:59:59+00') = '2027-07-14'
  AND public.jour_de_l_etablissement(4, '2027-07-15 02:00:00+00') = '2027-07-15', 'T17 Saint-Pierre-et-Miquelon : heure d''hiver et heure d''été');
SELECT essai.poser('4', '5', '5', '5', '4');
SELECT essai.refus($$SELECT public.jour_de_l_etablissement(5, now())$$, 'P0001', 'T17 établissement sans territoire : refusé');
-- T19 garde_auteur_avec_expert_comptable : table « Société et établissement » que l'expert-comptable déclaré écrit
-- (comptes-et-equipe.md:58), refusée à lui dans une table d'un établissement (cabinets.md:61) ; tout dans une
-- transaction annulée
SELECT essai.poser('1', '', '1,2', '', '');
BEGIN;
SELECT etablissements AS v_ec FROM public.verrouiller_lien_du_cabinet(:'lien3', 5, 'charges', NULL, 'saisir') \gset
SELECT essai.verifie(:'v_ec' = '1,2', 'T19 geste de l''expert-comptable : sa déclaration verrouillée, ses établissements rendus');
-- « Toute la société » : aucun établissement où écrire, la société où écrire posée (tables-de-la-base.md:127)
SELECT essai.poser_dans_la_transaction('1', '', :'v_ec', '', '1');
SELECT essai.verifie(essai.touchees($$INSERT INTO depenses_essai (societe_id, etablissement_id, lien_id, libelle, auteur_id, created_at, updated_at)
  VALUES (1, NULL, 3, 'Charge de la société', 5, now(), now())$$) = 1, 'T19 expert-comptable déclaré : charge de « Toute la société » acceptée');
SELECT essai.refus($$INSERT INTO depenses_essai (societe_id, etablissement_id, lien_id, libelle, auteur_id, created_at, updated_at)
  VALUES (1, NULL, NULL, 'Sans déclaration', 5, now(), now())$$, 'P0001', 'T19 expert-comptable sans le lien de sa déclaration : refusé');
SELECT essai.refus($$INSERT INTO depenses_essai (societe_id, etablissement_id, lien_id, libelle, auteur_id, created_at, updated_at)
  VALUES (1, NULL, 1, 'Lien d''un cabinet', 5, now(), now())$$, 'P0001', 'T19 expert-comptable sur le lien d''un cabinet : refusé');
SELECT essai.refus($$INSERT INTO depenses_essai (societe_id, etablissement_id, lien_id, libelle, auteur_id, created_at, updated_at)
  VALUES (1, NULL, NULL, 'Vendeur', 2, now(), now())$$, 'P0001', 'T19 vendeur sur « Toute la société » : refusé');
SELECT essai.verifie(essai.touchees($$INSERT INTO depenses_essai (societe_id, etablissement_id, lien_id, libelle, auteur_id, created_at, updated_at)
  VALUES (1, NULL, NULL, 'Administrateur', 4, now(), now()), (1, NULL, NULL, 'Propriétaire', 1, now(), now())$$) = 2,
  'T19 administrateur et propriétaire sur « Toute la société » : acceptés');
-- un établissement : celui de la ligne seul où écrire
SELECT essai.poser_dans_la_transaction('1', '', :'v_ec', '1', '1');
SELECT essai.verifie(essai.touchees($$INSERT INTO depenses_essai (societe_id, etablissement_id, lien_id, libelle, auteur_id, created_at, updated_at)
  VALUES (1, 1, 3, 'Charge de A', 5, now(), now())$$) = 1, 'T19 expert-comptable déclaré : charge de l''établissement A acceptée');
SELECT essai.refus($$INSERT INTO documents_essai (societe_id, etablissement_id, statut, nom, total_ttc, auteur_id, created_at, updated_at)
  VALUES (1, 1, 'brouillon', 'Expert-comptable', 1, 5, now(), now())$$, 'P0001', 'T19 expert-comptable dans une table d''un établissement, même contexte : refusé');
SELECT essai.verifie(essai.touchees($$INSERT INTO depenses_essai (societe_id, etablissement_id, lien_id, libelle, auteur_id, created_at, updated_at)
  VALUES (1, 1, NULL, 'Vendeur de A', 2, now(), now())$$) = 1, 'T19 vendeur de A sur l''établissement A : accepté');
SELECT essai.refus($$INSERT INTO depenses_essai (societe_id, etablissement_id, lien_id, libelle, auteur_id, created_at, updated_at)
  VALUES (1, 1, NULL, 'Vendeur de B', 3, now(), now())$$, 'P0001', 'T19 vendeur de B sur l''établissement A : refusé');
SELECT essai.refus($$INSERT INTO depenses_essai (societe_id, etablissement_id, lien_id, libelle, auteur_id, created_at, updated_at)
  VALUES (1, 1, 3, 'Auteur étranger', 6, now(), now())$$, 'P0001', 'T19 auteur d''une autre société : introuvable');
ROLLBACK;
SELECT essai.verifie(essai.contexte() = '1||1,2|||||', 'T19 contexte de la page revenu après le geste annulé');
\c essai_socle postgres
-- administrateur d'une sélection d'établissements, déclaration réduite à A, déclaration finie, garde mal posée
BEGIN;
UPDATE affectations SET etablissement_id = 2 WHERE societe_id = 1 AND user_id = 4;
UPDATE liens_cabinet SET tous_les_etablissements = false WHERE id = 3;
INSERT INTO etablissements_cabinet (societe_id, lien_id, etablissement_id) VALUES (1, 3, 1);
SET LOCAL ROLE piliqi_app;
SELECT essai.poser_dans_la_transaction('1', '', '1,2', '1,2', '1');
SELECT essai.verifie(essai.touchees($$INSERT INTO depenses_essai (societe_id, etablissement_id, lien_id, libelle, auteur_id, created_at, updated_at)
  VALUES (1, NULL, NULL, 'Administrateur de B', 4, now(), now()), (1, 2, NULL, 'Administrateur de B, dans B', 4, now(), now())$$) = 2,
  'T19 administrateur d''une sélection : « Toute la société » et son établissement acceptés (comptes-et-equipe.md:57)');
SELECT essai.refus($$INSERT INTO depenses_essai (societe_id, etablissement_id, lien_id, libelle, auteur_id, created_at, updated_at)
  VALUES (1, 1, NULL, 'Administrateur de B, dans A', 4, now(), now())$$, 'P0001', 'T19 administrateur d''une sélection hors d''elle : refusé');
SELECT essai.verifie(essai.touchees($$INSERT INTO depenses_essai (societe_id, etablissement_id, lien_id, libelle, auteur_id, created_at, updated_at)
  VALUES (1, 1, 3, 'Charge de A', 5, now(), now())$$) = 1, 'T19 déclaration réduite à A : charge de A acceptée');
SELECT essai.refus($$INSERT INTO depenses_essai (societe_id, etablissement_id, lien_id, libelle, auteur_id, created_at, updated_at)
  VALUES (1, 2, 3, 'Charge de B', 5, now(), now())$$, 'P0001', 'T19 déclaration réduite à A : charge de B refusée');
RESET ROLE;
UPDATE liens_cabinet SET etat = 'fini' WHERE id = 3;
SET LOCAL ROLE piliqi_app;
SELECT essai.refus($$INSERT INTO depenses_essai (societe_id, etablissement_id, lien_id, libelle, auteur_id, created_at, updated_at)
  VALUES (1, NULL, 3, 'Déclaration finie', 5, now(), now())$$, 'P0001', 'T19 déclaration finie : expert-comptable refusé');
RESET ROLE;
CREATE TRIGGER documents_essai_21_essai BEFORE INSERT ON documents_essai
  FOR EACH ROW EXECUTE FUNCTION public.garde_auteur_avec_expert_comptable('auteur_id', 'auteur_id');
CREATE TRIGGER depenses_essai_21_essai BEFORE INSERT ON depenses_essai
  FOR EACH ROW EXECUTE FUNCTION public.garde_auteur_de_l_etablissement('auteur_id');
SET LOCAL ROLE piliqi_app;
SELECT essai.poser_dans_la_transaction('1', '1', '1', '1', '1');
SELECT essai.refus($$INSERT INTO documents_essai (societe_id, etablissement_id, statut, nom, total_ttc, auteur_id, created_at, updated_at)
  VALUES (1, 1, 'brouillon', 'Garde mal posée', 1, 1, now(), now())$$, 'P0001', 'T19 garde de l''expert-comptable sur une table d''un établissement : refusée');
SELECT essai.poser_dans_la_transaction('1', '', '1,2', '', '1');
SELECT essai.refus($$INSERT INTO depenses_essai (societe_id, etablissement_id, lien_id, libelle, auteur_id, created_at, updated_at)
  VALUES (1, NULL, NULL, 'Garde de L04 sans WHEN', 1, now(), now())$$, 'P0001', 'T19 garde de l''établissement sur une ligne sans établissement (WHEN absent) : refusée');
RESET ROLE;
ROLLBACK;
SELECT essai.verifie(NOT EXISTS (SELECT 1 FROM depenses_essai) AND (SELECT etat FROM liens_cabinet WHERE id = 3) = 'declare'
  AND (SELECT etablissement_id FROM affectations WHERE societe_id = 1 AND user_id = 4) IS NULL, 'T19 tout annulé');
\c essai_socle piliqi_app
SET statement_timeout = '5s';
-- T20 compte suspendu ou retiré : refusé par les deux gardes et par verrouiller_lien_du_cabinet, relu sous le verrou
SELECT essai.poser('1', '1', '1', '1', '1');
BEGIN;
UPDATE users SET statut = 'suspendu', updated_at = now() WHERE id = 2;
SELECT essai.refus($$INSERT INTO documents_essai (societe_id, etablissement_id, statut, nom, total_ttc, auteur_id, created_at, updated_at)
  VALUES (1, 1, 'brouillon', 'Vendeur suspendu', 1, 2, now(), now())$$, 'P0001', 'T20 garde de l''établissement : vendeur suspendu refusé');
SELECT essai.refus($$INSERT INTO depenses_essai (societe_id, etablissement_id, lien_id, libelle, auteur_id, created_at, updated_at)
  VALUES (1, 1, NULL, 'Vendeur suspendu', 2, now(), now())$$, 'P0001', 'T20 garde de l''expert-comptable : vendeur suspendu refusé');
UPDATE users SET statut = 'retire', updated_at = now() WHERE id = 2;
SELECT essai.refus($$INSERT INTO documents_essai (societe_id, etablissement_id, statut, nom, total_ttc, auteur_id, created_at, updated_at)
  VALUES (1, 1, 'brouillon', 'Vendeur retiré', 1, 2, now(), now())$$, 'P0001', 'T20 garde de l''établissement : vendeur retiré refusé');
SELECT essai.poser_dans_la_transaction('1', '', '1,2', '', '1');
UPDATE users SET statut = 'suspendu', updated_at = now() WHERE id = 5;
SELECT essai.refus(format($$SELECT * FROM public.verrouiller_lien_du_cabinet(%L, 5, 'charges', NULL, 'saisir')$$, :'lien3'), 'P0001',
  'T20 verrouiller_lien_du_cabinet : expert-comptable suspendu refusé');
SELECT essai.refus($$INSERT INTO depenses_essai (societe_id, etablissement_id, lien_id, libelle, auteur_id, created_at, updated_at)
  VALUES (1, NULL, 3, 'Expert-comptable suspendu', 5, now(), now())$$, 'P0001', 'T20 garde de l''expert-comptable : expert-comptable suspendu refusé');
ROLLBACK;
SELECT essai.poser('3', '', '4', '4', '3', '1', '1');
BEGIN;
UPDATE users SET statut = 'retire', updated_at = now() WHERE id = 8;
SELECT essai.refus(format($$SELECT * FROM public.verrouiller_lien_du_cabinet(%L, 8, 'charges', NULL, 'saisir')$$, :'lien1'), 'P0001',
  'T20 verrouiller_lien_du_cabinet : membre du cabinet retiré refusé');
ROLLBACK;
SELECT essai.verifie(essai.compte($$SELECT 1 FROM users WHERE statut <> 'actif'$$) = 0, 'T20 tout annulé : chaque compte du cabinet actif');
SELECT essai.poser('1', '', '1,2', '1,2', '1');
SELECT essai.verifie(essai.compte($$SELECT 1 FROM users WHERE statut <> 'actif'$$) = 0, 'T20 tout annulé : chaque compte de la société actif');
-- T21 tables techniques de Laravel : sans contexte ni sécurité des lignes, lecture, ajout, modification et suppression
-- telles que Laravel les écrit (file, tâches en échec, lots, cache, verrous, sessions), jamais TRUNCATE
SELECT essai.poser('', '', '', '', '');
INSERT INTO jobs (queue, payload, attempts, reserved_at, available_at, created_at)
  VALUES ('default', '{"uuid":"0b8f4a2e-6c1d-4e5f-9a7b-1c2d3e4f5a6b"}', 0, NULL, 1798761600, 1798761600) RETURNING id AS job_id \gset
SELECT essai.verifie(essai.compte($$SELECT 1 FROM jobs WHERE queue = 'default' AND reserved_at IS NULL AND available_at <= 1798761600 ORDER BY id LIMIT 1$$) = 1,
  'T21 jobs : ajout et lecture du travailleur de la file, sans contexte');
SELECT essai.verifie(essai.touchees(format('UPDATE jobs SET reserved_at = 1798761660, attempts = attempts + 1 WHERE id = %s', :job_id)) = 1,
  'T21 jobs : réservation de la tâche (modification)');
SELECT essai.refus($$INSERT INTO jobs (id, queue, payload, attempts, available_at, created_at) VALUES (99, 'default', '{}', 0, 0, 0)$$, '428C9',
  'T21 jobs : identité GENERATED ALWAYS, aucun id écrit par PILIQI');
SELECT essai.refus($$INSERT INTO jobs (queue, payload, attempts, available_at, created_at) VALUES ('', '{}', 0, 0, 0)$$, '23514',
  'T21 jobs : file vide refusée (jobs_queue_longueur)');
SELECT essai.verifie(essai.touchees(format('DELETE FROM jobs WHERE id = %s', :job_id)) = 1, 'T21 jobs : tâche faite supprimée');
INSERT INTO failed_jobs (uuid, connection, queue, payload, exception, failed_at)
  VALUES ('0b8f4a2e-6c1d-4e5f-9a7b-1c2d3e4f5a6b', 'database', 'default', '{"uuid":"0b8f4a2e-6c1d-4e5f-9a7b-1c2d3e4f5a6b"}',
          'RuntimeException' || chr(10) || '#0 /app/Jobs/Essai.php(12)', '2027-01-01 00:00:00');
SELECT essai.verifie(essai.compte($$SELECT 1 FROM failed_jobs WHERE uuid = '0b8f4a2e-6c1d-4e5f-9a7b-1c2d3e4f5a6b' AND failed_at = '2027-01-01 00:00:00+00'$$) = 1,
  'T21 failed_jobs : ajout de Laravel, uuid donné en texte, instant lu en UTC');
SELECT essai.refus($$INSERT INTO failed_jobs (uuid, connection, queue, payload, exception, failed_at)
  VALUES ('0b8f4a2e-6c1d-4e5f-9a7b-1c2d3e4f5a6b', 'database', 'default', '{}', 'RuntimeException', now())$$, '23505',
  'T21 failed_jobs : même uuid refusé (failed_jobs_uuid_unique)');
SELECT essai.refus($$INSERT INTO failed_jobs (uuid, connection, queue, payload, exception)
  VALUES ('1c9f5b3f-7d2e-4f60-8b8c-2d3e4f5a6b7c', 'database', 'default', '{}', 'RuntimeException')$$, '23502',
  'T21 failed_jobs : sans failed_at refusé, aucune heure par défaut en base');
SELECT essai.refus($$INSERT INTO failed_jobs (uuid, connection, queue, payload, exception, failed_at)
  VALUES ('pas-un-uuid', 'database', 'default', '{}', 'RuntimeException', now())$$, '22P02', 'T21 failed_jobs : uuid mal formé refusé');
SELECT essai.verifie(essai.touchees($$DELETE FROM failed_jobs WHERE failed_at < '2027-01-31 00:00:01+00'$$) = 1,
  'T21 failed_jobs : effacement 30 jours après l''échec (tâche planifiée)');
INSERT INTO job_batches (id, name, total_jobs, pending_jobs, failed_jobs, failed_job_ids, options, created_at)
  VALUES ('9a1b2c3d-0000-4000-8000-000000000001', '', 2, 2, 0, '[]', 'YTowOnt9', 1798761600);
SELECT essai.verifie(essai.touchees($$UPDATE job_batches SET pending_jobs = pending_jobs - 1 WHERE id = '9a1b2c3d-0000-4000-8000-000000000001'$$) = 1,
  'T21 job_batches : lot sans nom accepté, compteur décrémenté');
SELECT essai.refus($$UPDATE job_batches SET pending_jobs = -1 WHERE id = '9a1b2c3d-0000-4000-8000-000000000001'$$, '23514',
  'T21 job_batches : compteur négatif refusé (job_batches_compteurs_borne)');
SELECT essai.verifie(essai.touchees($$DELETE FROM job_batches WHERE finished_at IS NULL AND created_at <= 1798761600$$) = 1,
  'T21 job_batches : lot effacé par la tâche planifiée');
INSERT INTO cache (key, value, expiration) VALUES ('piliqi-cache-essai', 'czoyOiJvayI7', 2147483648)
  ON CONFLICT (key) DO UPDATE SET value = EXCLUDED.value, expiration = EXCLUDED.expiration;
INSERT INTO cache (key, value, expiration) VALUES ('piliqi-cache-essai', 'czozOiJvdWkiOw==', 2147483700)
  ON CONFLICT (key) DO UPDATE SET value = EXCLUDED.value, expiration = EXCLUDED.expiration;
SELECT essai.verifie(essai.compte($$SELECT 1 FROM cache WHERE key = 'piliqi-cache-essai' AND expiration = 2147483700$$) = 1,
  'T21 cache : écriture de Laravel (ON CONFLICT … DO UPDATE), échéance au-delà de 2038');
INSERT INTO cache_locks (key, owner, expiration) VALUES ('piliqi-cache-verrou', 'Aq3xZ9pLm2Qw7Rt1', 1798761610);
SELECT essai.refus($$INSERT INTO cache_locks (key, owner, expiration) VALUES ('piliqi-cache-verrou', 'Bz8yX1oKn3Pv6Su2', 1798761620)$$, '23505',
  'T21 cache_locks : verrou déjà pris refusé (cache_locks_pkey)');
SELECT essai.verifie(essai.touchees($$DELETE FROM cache_locks WHERE key = 'piliqi-cache-verrou' AND owner = 'Aq3xZ9pLm2Qw7Rt1'$$) = 1,
  'T21 cache_locks : verrou rendu par son détenteur');
SELECT essai.verifie(essai.touchees($$DELETE FROM cache WHERE expiration <= 2147483700$$) = 1, 'T21 cache : lignes échues effacées');
INSERT INTO sessions (id, user_id, ip_address, user_agent, payload, last_activity)
  VALUES (repeat('a', 40), NULL, '203.0.113.7', '', 'YTowOnt9', 1798761600);
SELECT essai.verifie(essai.touchees($$UPDATE sessions SET user_id = 2, last_activity = 1798761700 WHERE id = repeat('a', 40)$$) = 1,
  'T21 sessions : session sans compte puis connectée, navigateur sans en-tête User-Agent accepté');
SELECT essai.refus($$INSERT INTO sessions (id, user_id, ip_address, user_agent, payload, last_activity)
  VALUES (repeat('b', 40), NULL, '203.0.113.7', repeat('x', 501), 'YTowOnt9', 1798761600)$$, '23514',
  'T21 sessions : navigateur au-delà de 500 caractères refusé (sessions_user_agent_longueur)');
SELECT essai.verifie(essai.touchees($$DELETE FROM sessions WHERE last_activity <= 1798761700$$) = 1, 'T21 sessions : sessions échues effacées par Laravel');
SELECT essai.refus($$TRUNCATE failed_jobs$$, '42501', 'T21 failed_jobs : TRUNCATE refusé');
SELECT essai.refus($$TRUNCATE cache$$, '42501', 'T21 cache : TRUNCATE refusé (cache:clear passe par DELETE)');
SELECT essai.verifie(essai.compte('SELECT 1 FROM jobs') + essai.compte('SELECT 1 FROM failed_jobs') + essai.compte('SELECT 1 FROM job_batches')
  + essai.compte('SELECT 1 FROM cache') + essai.compte('SELECT 1 FROM cache_locks') + essai.compte('SELECT 1 FROM sessions') = 0,
  'T21 tables techniques vidées par leurs suppressions');

\echo '=== 6. Déclencheurs face à un rôle qui aurait reçu UPDATE et DELETE par erreur ==='
\c essai_socle postgres
-- le rôle d'essai reçoit des politiques larges pour ne tester que les déclencheurs
CREATE POLICY journal_audit_essai_ecrivain ON journal_audit FOR ALL TO essai_ecrivain USING (true) WITH CHECK (true);
CREATE POLICY documents_essai_essai_ecrivain ON documents_essai FOR ALL TO essai_ecrivain USING (true) WITH CHECK (true);
-- toute modification d'une ligne recalcule ses colonnes générées : le rôle qui écrit garde EXECUTE sur leur fonction
GRANT EXECUTE ON FUNCTION public.sans_casse_ni_accents(text) TO essai_ecrivain;
\c essai_socle essai_ecrivain
SELECT essai.refus($$UPDATE journal_audit SET action = 'x'$$, 'P0001', 'D01 garde_ajout_seul : modification refusée');
SELECT essai.refus($$DELETE FROM journal_audit$$, 'P0001', 'D01 garde_ajout_seul : suppression refusée');
SELECT essai.refus($$UPDATE documents_essai SET total_ttc = 5 WHERE statut = 'emis'$$, 'P0001', 'D02 garde_colonnes_figees : colonne figée');
SELECT essai.verifie(essai.touchees($$UPDATE documents_essai SET total_ttc = 5 WHERE statut = 'brouillon' AND etablissement_id = 2$$) = 1, 'D02 WHEN du déclencheur : brouillon libre');
\c essai_socle postgres
DROP POLICY journal_audit_essai_ecrivain ON journal_audit;
DROP POLICY documents_essai_essai_ecrivain ON documents_essai;
REVOKE ALL ON journal_audit, documents_essai FROM essai_ecrivain;
REVOKE EXECUTE ON FUNCTION public.sans_casse_ni_accents(text) FROM essai_ecrivain;

\echo '=== 7. Concurrence : deux connexions du rôle de PILIQI (dblink), lock_timeout de 300 ms : 55P03 = la seconde attend ==='
SELECT essai.dblink_connect('c1', :'conn' || ' user=piliqi_app');
SELECT essai.dblink_connect('c2', :'conn' || ' user=piliqi_app');
SELECT essai.dblink_exec('c1', $$SET lock_timeout = '300ms'$$);
SELECT essai.dblink_exec('c2', $$SET lock_timeout = '300ms'$$);
-- C1 lien du cabinet : le geste (FOR SHARE par verrouiller_lien_du_cabinet) contre la fin du lien (FOR UPDATE)
SELECT essai.verifie(essai.distant('c1', $$SELECT essai.poser('3', '', '4', '4', '3', '1', '1')$$) = 'aucun', 'C1 c1 dans l''espace du cabinet Gamma');
SELECT essai.dblink_exec('c1', 'BEGIN');
SELECT essai.verifie(essai.distant('c1', format($$SELECT * FROM public.verrouiller_lien_du_cabinet(%L, 8, 'charges', NULL, 'lire')$$, :'lien1')) = 'aucun',
  'C1 c1 : geste du cabinet, lien verrouillé en partage jusqu''à la fin de sa transaction');
SELECT essai.verifie(essai.distant('c2', $$SELECT essai.poser('1', '', '1,2', '1,2', '1')$$) = 'aucun', 'C1 c2 dans l''espace de la société Alpha');
SELECT essai.verifie(essai.distant('c2', 'SELECT 1 FROM liens_cabinet WHERE id = 1 FOR UPDATE') LIKE '55P03%',
  'C1 la fin du lien attend le geste du cabinet en cours');
SELECT essai.verifie(essai.distant('c2', $$SELECT essai.poser('3', '', '4', '4', '3', '1', '1')$$) = 'aucun', 'C1 c2 dans l''espace du cabinet Gamma');
SELECT essai.verifie(essai.distant('c2', format($$SELECT * FROM public.verrouiller_lien_du_cabinet(%L, 9, 'charges', NULL, 'saisir')$$, :'lien1')) = 'aucun',
  'C1 deux gestes du cabinet sur le même lien passent ensemble (FOR SHARE et FOR SHARE)');
SELECT essai.dblink_exec('c1', 'COMMIT');
SELECT essai.verifie(essai.distant('c2', $$SELECT essai.poser('1', '', '1,2', '1,2', '1')$$) = 'aucun', 'C1 c2 dans l''espace de la société Alpha');
SELECT essai.dblink_exec('c2', 'BEGIN');
SELECT essai.dblink_exec('c2', $$UPDATE liens_cabinet SET etat = 'fini', updated_at = now() WHERE id = 1$$);
SELECT essai.verifie(essai.distant('c1', format($$SELECT * FROM public.verrouiller_lien_du_cabinet(%L, 8, 'charges', NULL, 'lire')$$, :'lien1')) LIKE '55P03%',
  'C1 un geste du cabinet attend la fin du lien en cours');
SELECT essai.dblink_exec('c2', 'COMMIT');
SELECT essai.verifie(essai.distant('c1', format($$SELECT * FROM public.verrouiller_lien_du_cabinet(%L, 8, 'charges', NULL, 'lire')$$, :'lien1')) LIKE 'P0001%lien fini%',
  'C1 après la fin du lien, le geste du cabinet est refusé');
SELECT essai.dblink_exec('c2', $$UPDATE liens_cabinet SET etat = 'actif', updated_at = now() WHERE id = 1$$);
SELECT essai.verifie(essai.distant_compte('c2', $$SELECT 1 FROM liens_cabinet WHERE id = 1 AND etat = 'actif'$$) = 1, 'C1 lien rendu actif pour la suite');
-- C2 propriétaire (comptes-et-equipe.md:103) : la vente du propriétaire (FOR SHARE) contre la transmission (FOR UPDATE)
SELECT essai.verifie(essai.distant('c1', $$SELECT essai.poser('1', '1', '1', '1', '1')$$) = 'aucun', 'C2 c1 dans le panneau de A');
SELECT essai.dblink_exec('c1', 'BEGIN');
SELECT essai.verifie(essai.distant('c1', 'SELECT public.verrouiller_proprietaire_de_la_societe(1)') = 'aucun', 'C2 c1 : vente du propriétaire en cours');
SELECT essai.verifie(essai.distant('c2', 'SELECT 1 FROM societes WHERE id = 1 FOR UPDATE') LIKE '55P03%', 'C2 la transmission attend la vente du propriétaire');
SELECT essai.dblink_exec('c1', 'COMMIT');
SELECT essai.dblink_exec('c2', 'BEGIN');
SELECT essai.verifie(essai.distant('c2', 'SELECT 1 FROM societes WHERE id = 1 FOR UPDATE') = 'aucun', 'C2 c2 : transmission, société verrouillée');
SELECT essai.dblink_exec('c2', $$UPDATE users SET role_societe = 'administrateur', updated_at = now() WHERE id = 1$$);
SELECT essai.dblink_exec('c2', $$UPDATE users SET role_societe = 'proprietaire', updated_at = now() WHERE id = 4$$);
SELECT essai.verifie(essai.distant('c1', 'SELECT public.verrouiller_proprietaire_de_la_societe(1)') LIKE '55P03%',
  'C2 une vente de l''ancien propriétaire attend la transmission en cours');
SELECT essai.dblink_exec('c2', 'COMMIT');
SELECT essai.verifie(essai.distant('c1', 'SELECT public.verrouiller_proprietaire_de_la_societe(1)') LIKE 'P0001%non propriétaire%',
  'C2 après la transmission, l''ancien propriétaire est refusé');
SELECT essai.dblink_exec('c2', 'BEGIN');
SELECT essai.verifie(essai.distant('c2', 'SELECT 1 FROM societes WHERE id = 1 FOR UPDATE') = 'aucun', 'C2 retour de la propriété pour la suite');
SELECT essai.dblink_exec('c2', $$UPDATE users SET role_societe = 'administrateur', updated_at = now() WHERE id = 4$$);
SELECT essai.dblink_exec('c2', $$UPDATE users SET role_societe = 'proprietaire', updated_at = now() WHERE id = 1$$);
SELECT essai.dblink_exec('c2', 'COMMIT');
-- C3 compte de l'auteur : l'écriture en cours (FOR SHARE de garde_auteur_de_l_etablissement) contre un changement de rôle
SELECT essai.dblink_exec('c1', 'BEGIN');
SELECT essai.dblink_exec('c1', $$INSERT INTO documents_essai (societe_id, etablissement_id, statut, nom, total_ttc, auteur_id, created_at, updated_at) VALUES (1, 1, 'brouillon', 'En cours', 1, 2, now(), now())$$);
SELECT essai.verifie(essai.distant('c2', $$UPDATE users SET role_societe = 'administrateur' WHERE id = 2$$) LIKE '55P03%',
  'C3 le changement de rôle attend l''écriture du vendeur');
SELECT essai.dblink_exec('c1', 'ROLLBACK');
SELECT essai.dblink_exec('c1', 'BEGIN');
SELECT essai.dblink_exec('c1', $$INSERT INTO fiches_de_la_societe (societe_id, nom, numero, auteur_id, created_at, updated_at) VALUES (1, 'Clé seule', 'x', 2, now(), now())$$);
SELECT essai.dblink_exec('c2', 'BEGIN');
SELECT essai.verifie(essai.distant('c2', $$UPDATE users SET role_societe = 'administrateur' WHERE id = 2$$) = 'aucun',
  'C3 une clé étrangère seule (FOR KEY SHARE) ne retient pas un changement de rôle : d''où le FOR SHARE du déclencheur');
SELECT essai.dblink_exec('c2', 'ROLLBACK');
SELECT essai.dblink_exec('c1', 'ROLLBACK');
-- C7 compte de l'auteur : l'écriture en cours (FOR SHARE) contre sa suspension (FOR UPDATE), dans les deux sens
SELECT essai.verifie(essai.distant('c1', $$SELECT essai.poser('1', '1', '1', '1', '1')$$) = 'aucun', 'C7 c1 dans le panneau de A');
SELECT essai.verifie(essai.distant('c2', $$SELECT essai.poser('1', '', '1,2', '1,2', '1')$$) = 'aucun', 'C7 c2 dans l''espace de la société Alpha');
SELECT essai.dblink_exec('c1', 'BEGIN');
SELECT essai.verifie(essai.distant('c1', $$INSERT INTO documents_essai (societe_id, etablissement_id, statut, nom, total_ttc, auteur_id, created_at, updated_at) VALUES (1, 1, 'brouillon', 'Avant la suspension', 1, 2, now(), now())$$) = 'aucun',
  'C7 c1 : écriture du vendeur en cours');
SELECT essai.verifie(essai.distant('c2', $$UPDATE users SET statut = 'suspendu', updated_at = now() WHERE id = 2$$) LIKE '55P03%',
  'C7 la suspension attend l''écriture en cours');
SELECT essai.dblink_exec('c1', 'ROLLBACK');
SELECT essai.dblink_exec('c2', 'BEGIN');
SELECT essai.dblink_exec('c2', $$UPDATE users SET statut = 'suspendu', updated_at = now() WHERE id = 2$$);
SELECT essai.verifie(essai.distant('c1', $$INSERT INTO documents_essai (societe_id, etablissement_id, statut, nom, total_ttc, auteur_id, created_at, updated_at) VALUES (1, 1, 'brouillon', 'Pendant la suspension', 1, 2, now(), now())$$) LIKE '55P03%',
  'C7 une écriture du vendeur attend la suspension en cours');
SELECT essai.dblink_exec('c2', 'COMMIT');
SELECT essai.verifie(essai.distant('c1', $$INSERT INTO documents_essai (societe_id, etablissement_id, statut, nom, total_ttc, auteur_id, created_at, updated_at) VALUES (1, 1, 'brouillon', 'Après la suspension', 1, 2, now(), now())$$) LIKE 'P0001%suspendu ou retiré%',
  'C7 après la suspension, l''écriture du vendeur est refusée');
SELECT essai.dblink_exec('c2', $$UPDATE users SET statut = 'actif', updated_at = now() WHERE id = 2$$);
-- C8 compte du cabinet : le geste (verrouiller_lien_du_cabinet) contre la suspension du membre, dans les deux sens
SELECT essai.verifie(essai.distant('c1', $$SELECT essai.poser('3', '', '4', '4', '3', '1', '1')$$) = 'aucun', 'C8 c1 dans l''espace du cabinet Gamma');
SELECT essai.verifie(essai.distant('c2', $$SELECT essai.poser('3', '', '4', '4', '3', '1', '1')$$) = 'aucun', 'C8 c2 dans l''espace du cabinet Gamma');
SELECT essai.dblink_exec('c1', 'BEGIN');
SELECT essai.verifie(essai.distant('c1', format($$SELECT * FROM public.verrouiller_lien_du_cabinet(%L, 8, 'charges', NULL, 'saisir')$$, :'lien1')) = 'aucun',
  'C8 c1 : geste du membre du cabinet en cours');
SELECT essai.verifie(essai.distant('c2', $$UPDATE users SET statut = 'suspendu', updated_at = now() WHERE id = 8$$) LIKE '55P03%',
  'C8 la suspension du membre attend son geste en cours');
SELECT essai.dblink_exec('c1', 'COMMIT');
SELECT essai.dblink_exec('c2', 'BEGIN');
SELECT essai.dblink_exec('c2', $$UPDATE users SET statut = 'suspendu', updated_at = now() WHERE id = 8$$);
SELECT essai.verifie(essai.distant('c1', format($$SELECT * FROM public.verrouiller_lien_du_cabinet(%L, 8, 'charges', NULL, 'saisir')$$, :'lien1')) LIKE '55P03%',
  'C8 un geste du membre attend sa suspension en cours');
SELECT essai.dblink_exec('c2', 'COMMIT');
SELECT essai.verifie(essai.distant('c1', format($$SELECT * FROM public.verrouiller_lien_du_cabinet(%L, 8, 'charges', NULL, 'saisir')$$, :'lien1')) LIKE 'P0001%suspendu ou retiré%',
  'C8 après la suspension, le geste du membre est refusé');
SELECT essai.dblink_exec('c2', $$UPDATE users SET statut = 'actif', updated_at = now() WHERE id = 8$$);
-- C9 expert-comptable déclaré : son écriture d'une charge (déclaration FOR SHARE) contre la fin de la déclaration
SELECT essai.verifie(essai.distant('c1', $$SELECT essai.poser('1', '', '1,2', '', '1')$$) = 'aucun', 'C9 c1 : geste de l''expert-comptable, « Toute la société »');
SELECT essai.verifie(essai.distant('c2', $$SELECT essai.poser('1', '', '1,2', '1,2', '1')$$) = 'aucun', 'C9 c2 dans l''espace de la société Alpha');
SELECT essai.dblink_exec('c1', 'BEGIN');
SELECT essai.verifie(essai.distant('c1', $$INSERT INTO depenses_essai (societe_id, etablissement_id, lien_id, libelle, auteur_id, created_at, updated_at) VALUES (1, NULL, 3, 'Avant la fin', 5, now(), now())$$) = 'aucun',
  'C9 c1 : charge de l''expert-comptable en cours');
SELECT essai.verifie(essai.distant('c2', 'SELECT 1 FROM liens_cabinet WHERE id = 3 FOR UPDATE') LIKE '55P03%',
  'C9 la fin de la déclaration attend la charge en cours');
SELECT essai.dblink_exec('c1', 'ROLLBACK');
SELECT essai.dblink_exec('c2', 'BEGIN');
SELECT essai.dblink_exec('c2', $$UPDATE liens_cabinet SET etat = 'fini', updated_at = now() WHERE id = 3$$);
SELECT essai.verifie(essai.distant('c1', $$INSERT INTO depenses_essai (societe_id, etablissement_id, lien_id, libelle, auteur_id, created_at, updated_at) VALUES (1, NULL, 3, 'Pendant la fin', 5, now(), now())$$) LIKE '55P03%',
  'C9 une charge de l''expert-comptable attend la fin de la déclaration en cours');
SELECT essai.dblink_exec('c2', 'COMMIT');
SELECT essai.verifie(essai.distant('c1', $$INSERT INTO depenses_essai (societe_id, etablissement_id, lien_id, libelle, auteur_id, created_at, updated_at) VALUES (1, NULL, 3, 'Après la fin', 5, now(), now())$$) LIKE 'P0001%hors de sa déclaration%',
  'C9 après la fin de la déclaration, la charge de l''expert-comptable est refusée');
SELECT essai.dblink_exec('c2', $$UPDATE liens_cabinet SET etat = 'declare', updated_at = now() WHERE id = 3$$);
SELECT essai.verifie(essai.distant_compte('c2', $$SELECT 1 FROM users WHERE societe_id = 1 AND statut = 'actif'$$) = 5
  AND essai.distant_compte('c2', $$SELECT 1 FROM depenses_essai$$) = 0
  AND essai.distant_compte('c2', $$SELECT 1 FROM liens_cabinet WHERE id = 3 AND etat = 'declare'$$) = 1, 'C7 à C9 : état de départ rendu');
SELECT essai.verifie(essai.distant('c1', $$SELECT essai.poser('1', '1', '1', '1', '1')$$) = 'aucun', 'C9 c1 rendu au panneau de A pour la suite');
-- C4 jeton d'une demande répétée : même jeton en même temps
SELECT essai.verifie(essai.distant('c2', $$SELECT essai.poser('1', '1', '1', '1', '1')$$) = 'aucun', 'C4 c2 dans le panneau de A');
SELECT essai.dblink_exec('c1', 'BEGIN');
SELECT essai.dblink_exec('c1', $$INSERT INTO actions_traitees (societe_id, etablissement_id, jeton, action, auteur_id, empreinte_demande, created_at) VALUES (1, 1, '01900000-0000-7000-8000-0000000000c4', 'facture.emettre', 2, repeat('c', 64), now())$$);
SELECT essai.verifie(essai.distant('c2', $$INSERT INTO actions_traitees (societe_id, etablissement_id, jeton, action, auteur_id, empreinte_demande, created_at) VALUES (1, 1, '01900000-0000-7000-8000-0000000000c4', 'facture.emettre', 2, repeat('c', 64), now())$$) LIKE '55P03%',
  'C4 même jeton en même temps : la seconde demande attend la première');
SELECT essai.dblink_exec('c1', 'COMMIT');
SELECT essai.verifie(essai.distant('c2', $$INSERT INTO actions_traitees (societe_id, etablissement_id, jeton, action, auteur_id, empreinte_demande, created_at) VALUES (1, 1, '01900000-0000-7000-8000-0000000000c4', 'facture.emettre', 2, repeat('c', 64), now())$$) LIKE '23505%',
  'C4 la première validée, la seconde reçoit l''unicité (23505) et relit le jeton');
-- C5 chaîne du journal : deux inscriptions de la même chaîne se suivent sur sa ligne de tête
SELECT essai.dblink_exec('c1', 'BEGIN');
SELECT essai.verifie(essai.distant('c1', 'SELECT 1 FROM tetes_journal_audit WHERE societe_id = 1 AND etablissement_id = 1 FOR UPDATE') = 'aucun', 'C5 c1 : tête de la chaîne de A');
SELECT essai.verifie(essai.distant('c2', 'SELECT 1 FROM tetes_journal_audit WHERE societe_id = 1 AND etablissement_id = 1 FOR UPDATE') LIKE '55P03%',
  'C5 la seconde inscription de la chaîne de A attend la première');
SELECT essai.verifie(essai.distant('c2', $$SELECT essai.poser('1', '2', '2', '2', '1')$$) = 'aucun', 'C5 c2 dans le panneau de B');
SELECT essai.verifie(essai.distant('c2', 'SELECT 1 FROM tetes_journal_audit WHERE societe_id = 1 AND etablissement_id = 2 FOR UPDATE') = 'aucun',
  'C5 la chaîne d''un autre établissement n''attend pas');
SELECT essai.dblink_exec('c1', 'COMMIT');
-- C6 deux pages de deux sociétés à la suite sur la même connexion (réserve de connexions)
SELECT essai.verifie(essai.distant('c1', $$SELECT essai.poser('2', '3', '3', '3', '2')$$) = 'aucun', 'C6 c1 : page de Beta');
SELECT essai.verifie(essai.distant_compte('c1', 'SELECT 1 FROM documents_essai') = 1, 'C6 page de Beta : son seul document');
SELECT essai.dblink_exec('c1', 'RESET piliqi.societe_id; RESET piliqi.etablissement_id; RESET piliqi.etablissements_lisibles; RESET piliqi.etablissements_ecriture; RESET piliqi.societe_ecriture; RESET piliqi.liens_actifs; RESET piliqi.societes_clientes; RESET piliqi.operateur_id');
SELECT essai.verifie(essai.distant_compte('c1', 'SELECT 1 FROM documents_essai') = 0, 'C6 entre deux pages : aucun contexte, aucune ligne');
SELECT essai.verifie(essai.distant('c1', $$SELECT essai.poser('1', '1', '1', '1', '1')$$) = 'aucun', 'C6 c1 : page suivante, d''Alpha');
SELECT essai.verifie(essai.distant_compte('c1', 'SELECT 1 FROM documents_essai WHERE societe_id IN (1, 2)') = 2, 'C6 page d''Alpha : ses seuls documents de A');
SELECT essai.dblink_disconnect('c1');
SELECT essai.dblink_disconnect('c2');

\echo '=== 8. Contrôles de app:verifier-isolation, sous le rôle du contrôle ==='
INSERT INTO essai.controles (code, libelle, requete) VALUES
('V01', 'sécurité des lignes activée et forcée, avec des politiques, sur chaque table hors Site et Technique (liste de ReglesDIsolation)', $c$
SELECT c.relname || ' : ' || CASE WHEN NOT c.relrowsecurity THEN 'sécurité des lignes non activée'
  WHEN NOT c.relforcerowsecurity THEN 'sécurité des lignes non forcée' ELSE 'aucune politique' END
FROM pg_class c JOIN pg_namespace n ON n.oid = c.relnamespace
WHERE n.nspname = 'public' AND c.relkind IN ('r', 'p')
  AND c.relname <> ALL (ARRAY['taux_du_site', 'jobs', 'failed_jobs', 'job_batches', 'cache', 'cache_locks', 'sessions',
                              'migrations', 'password_reset_tokens'])
  AND (NOT c.relrowsecurity OR NOT c.relforcerowsecurity OR NOT EXISTS (SELECT 1 FROM pg_policy p WHERE p.polrelid = c.oid))
$c$),
('V02', 'forme et nom de chaque politique : FOR, un rôle, permissive, <table>_<commande> ou <table>_fn_<sujet>_<commande>, USING (true) sous <table>_fn_recherche_lecture seule', $c$
SELECT c.relname || '.' || p.polname || ' : ' || f.faute
FROM pg_policy p JOIN pg_class c ON c.oid = p.polrelid JOIN pg_namespace n ON n.oid = c.relnamespace
CROSS JOIN LATERAL (SELECT CASE
  WHEN p.polcmd = '*' THEN 'politique sans FOR'
  WHEN 0 = ANY (p.polroles) THEN 'politique pour PUBLIC'
  WHEN NOT p.polpermissive THEN 'politique restrictive'
  WHEN cardinality(p.polroles) <> 1 THEN 'politique de plusieurs rôles'
  WHEN p.polroles[1]::regrole::text NOT IN ('piliqi_app', 'piliqi_migrations') THEN 'politique d''un autre rôle'
  WHEN p.polroles[1]::regrole::text = 'piliqi_app' AND p.polname <> c.relname || '_' || CASE p.polcmd WHEN 'r' THEN 'lecture'
       WHEN 'a' THEN 'ajout' WHEN 'w' THEN 'modification' WHEN 'd' THEN 'suppression' END THEN 'nom hors du modèle <table>_<commande>'
  WHEN p.polroles[1]::regrole::text = 'piliqi_migrations'
       AND p.polname !~ ('^' || c.relname || '_fn_[a-z0-9_]+_(lecture|verrou|ajout|modification|suppression)$') THEN 'nom hors du modèle <table>_fn_<sujet>_<commande>'
  WHEN p.polroles[1]::regrole::text = 'piliqi_migrations' AND p.polname ~ '_verrou$'
       AND (p.polcmd <> 'w' OR pg_get_expr(p.polwithcheck, p.polrelid) IS DISTINCT FROM 'false') THEN 'verrou sans FOR UPDATE … WITH CHECK (false)'
  WHEN p.polroles[1]::regrole::text = 'piliqi_migrations' AND p.polname ~ '_lecture$' AND p.polcmd <> 'r' THEN 'lecture sans FOR SELECT'
  WHEN p.polroles[1]::regrole::text = 'piliqi_migrations' AND p.polname ~ '_ajout$' AND p.polcmd <> 'a' THEN 'ajout sans FOR INSERT'
  WHEN p.polroles[1]::regrole::text = 'piliqi_migrations' AND p.polname ~ '_modification$' AND p.polcmd <> 'w' THEN 'modification sans FOR UPDATE'
  WHEN p.polroles[1]::regrole::text = 'piliqi_migrations' AND p.polname ~ '_suppression$' AND p.polcmd <> 'd' THEN 'suppression sans FOR DELETE'
  WHEN pg_get_expr(p.polqual, p.polrelid) = 'true' AND p.polname <> c.relname || '_fn_recherche_lecture' THEN 'USING (true) hors de <table>_fn_recherche_lecture'
  WHEN pg_get_expr(p.polwithcheck, p.polrelid) = 'true' THEN 'WITH CHECK (true)'
  END AS faute) f
WHERE n.nspname = 'public' AND f.faute IS NOT NULL
$c$),
('V03', 'contexte lu par chaque politique : liste fermée des réglages piliqi.*, current_setting(…, true) sous NULLIF', $c$
SELECT c.relname || '.' || p.polname || ' : ' || x.faute
FROM pg_policy p JOIN pg_class c ON c.oid = p.polrelid JOIN pg_namespace n ON n.oid = c.relnamespace
CROSS JOIN LATERAL (SELECT coalesce(pg_get_expr(p.polqual, p.polrelid), '') || ' ' || coalesce(pg_get_expr(p.polwithcheck, p.polrelid), '') AS e) q
CROSS JOIN LATERAL (
  SELECT 'réglage hors de la liste fermée ou sans second argument true : ' || m[1] AS faute
    FROM regexp_matches(q.e, 'current_setting\(([^)]*)\)', 'g') AS m
   WHERE m[1] !~ '^''piliqi\.(societe_id|societe_ecriture|etablissement_id|etablissements_lisibles|etablissements_ecriture|liens_actifs|societes_clientes|operateur_id)''::text, true$'
  UNION ALL SELECT 'current_setting sans NULLIF' WHERE q.e ~ '(?<!NULLIF\()current_setting\('
) x
WHERE n.nspname = 'public'
$c$),
('V04', 'attributs des trois rôles, appartenances et propriétés du rôle de PILIQI', $c$
SELECT r.rolname || ' : attributs refusés' FROM pg_roles r
WHERE (r.rolname = 'piliqi_app' AND (r.rolsuper OR r.rolbypassrls OR r.rolcreaterole OR r.rolcreatedb OR r.rolreplication))
   OR (r.rolname = 'piliqi_migrations' AND (r.rolsuper OR r.rolbypassrls OR r.rolreplication))
   OR (r.rolname = 'piliqi_controle' AND (r.rolsuper OR NOT r.rolbypassrls OR r.rolcreaterole OR r.rolcreatedb OR r.rolreplication))
UNION ALL SELECT 'rôle absent : ' || x.r FROM unnest(ARRAY['piliqi_app', 'piliqi_migrations', 'piliqi_controle']) AS x(r)
  WHERE NOT EXISTS (SELECT 1 FROM pg_roles r WHERE r.rolname = x.r)
UNION ALL SELECT m.member::regrole::text || ' membre de ' || m.roleid::regrole::text FROM pg_auth_members m
  WHERE m.member::regrole::text IN ('piliqi_app', 'piliqi_controle')
UNION ALL SELECT 'piliqi_app propriétaire de ' || c.oid::regclass::text FROM pg_class c WHERE c.relowner = 'piliqi_app'::regrole::oid
UNION ALL SELECT 'piliqi_app propriétaire de ' || p.oid::regprocedure::text FROM pg_proc p WHERE p.proowner = 'piliqi_app'::regrole::oid
UNION ALL SELECT 'piliqi_app propriétaire de la base' FROM pg_database d WHERE d.datname = current_database() AND d.datdba = 'piliqi_app'::regrole::oid
$c$),
('V05', 'aucune fonction exécutable par PUBLIC, fonctions des extensions et droits par défaut compris (acldefault)', $c$
SELECT p.oid::regprocedure::text || ' : EXECUTE à PUBLIC' FROM pg_proc p JOIN pg_namespace n ON n.oid = p.pronamespace
WHERE n.nspname = 'public'
  AND EXISTS (SELECT 1 FROM aclexplode(coalesce(p.proacl, acldefault('f', p.proowner))) a WHERE a.grantee = 0 AND a.privilege_type = 'EXECUTE')
UNION ALL
SELECT 'droits par défaut du rôle des migrations : EXECUTE des fonctions à PUBLIC'
WHERE EXISTS (SELECT 1 FROM aclexplode(coalesce((SELECT d.defaclacl FROM pg_default_acl d WHERE d.defaclrole = 'piliqi_migrations'::regrole::oid
  AND d.defaclnamespace = 0 AND d.defaclobjtype = 'f'), acldefault('f', 'piliqi_migrations'::regrole::oid))) a WHERE a.grantee = 0 AND a.privilege_type = 'EXECUTE')
$c$),
('V06', 'droits des rôles : PILIQI sans TRUNCATE, REFERENCES, TRIGGER, TEMPORARY, CREATE ni séquence ; le contrôle lit tout et n''écrit rien', $c$
SELECT 'piliqi_app ' || x.droit || ' sur ' || c.relname FROM pg_class c JOIN pg_namespace n ON n.oid = c.relnamespace
CROSS JOIN unnest(ARRAY['TRUNCATE', 'REFERENCES', 'TRIGGER']) AS x(droit)
WHERE n.nspname = 'public' AND c.relkind IN ('r', 'p') AND has_table_privilege('piliqi_app', c.oid, x.droit)
UNION ALL
SELECT 'piliqi_controle ' || x.droit || ' sur ' || c.relname FROM pg_class c JOIN pg_namespace n ON n.oid = c.relnamespace
CROSS JOIN unnest(ARRAY['INSERT', 'UPDATE', 'DELETE', 'TRUNCATE', 'REFERENCES', 'TRIGGER']) AS x(droit)
WHERE n.nspname = 'public' AND c.relkind IN ('r', 'p') AND has_table_privilege('piliqi_controle', c.oid, x.droit)
UNION ALL
SELECT 'piliqi_controle sans SELECT sur ' || c.relname FROM pg_class c JOIN pg_namespace n ON n.oid = c.relnamespace
WHERE n.nspname = 'public' AND c.relkind IN ('r', 'p') AND NOT has_table_privilege('piliqi_controle', c.oid, 'SELECT')
UNION ALL
SELECT 'piliqi_app ' || x.droit || ' sur la séquence ' || c.relname FROM pg_class c JOIN pg_namespace n ON n.oid = c.relnamespace
CROSS JOIN unnest(ARRAY['USAGE', 'UPDATE']) AS x(droit)
WHERE n.nspname = 'public' AND c.relkind = 'S' AND has_sequence_privilege('piliqi_app', c.oid, x.droit)
UNION ALL SELECT 'piliqi_app TEMPORARY sur la base' WHERE has_database_privilege('piliqi_app', current_database(), 'TEMPORARY')
UNION ALL SELECT 'piliqi_app CREATE sur la base' WHERE has_database_privilege('piliqi_app', current_database(), 'CREATE')
UNION ALL SELECT 'piliqi_app CREATE sur le schéma public' WHERE has_schema_privilege('piliqi_app', 'public', 'CREATE')
$c$),
('V07', 'chaque clé étrangère : RESTRICT, composée (etablissement_id, …) vers une table d''un établissement, (societe_id, …) vers une autre table d''une société, avec son index', $c$
SELECT c.relname || '.' || con.conname || ' : ' || x.faute
FROM pg_constraint con JOIN pg_class c ON c.oid = con.conrelid JOIN pg_namespace n ON n.oid = c.relnamespace
CROSS JOIN LATERAL (
  SELECT 'ON DELETE autre que RESTRICT' AS faute WHERE con.confdeltype <> 'r'
  UNION ALL SELECT 'vise une table d''une société sans sa colonne societe_id'
   WHERE EXISTS (SELECT 1 FROM pg_attribute a WHERE a.attrelid = con.confrelid AND a.attname = 'societe_id' AND NOT a.attisdropped)
     AND NOT EXISTS (SELECT 1 FROM pg_attribute a WHERE a.attrelid = con.confrelid AND a.attname = 'societe_id' AND a.attnum = ANY (con.confkey))
     AND NOT EXISTS (SELECT 1 FROM pg_attribute a WHERE a.attrelid = con.confrelid AND a.attname = 'etablissement_id' AND a.attnotnull AND NOT a.attisdropped)
     AND NOT (con.confrelid = 'public.users'::regclass
              AND EXISTS (SELECT 1 FROM pg_trigger t WHERE t.tgrelid = con.conrelid AND NOT t.tgisinternal AND t.tgname ~ '^[a-z0-9_]+_[0-9]{2}_auteur'))
  UNION ALL SELECT 'vise une table d''un établissement sans sa colonne etablissement_id'
   WHERE EXISTS (SELECT 1 FROM pg_attribute a WHERE a.attrelid = con.confrelid AND a.attname = 'etablissement_id' AND a.attnotnull AND NOT a.attisdropped)
     AND NOT EXISTS (SELECT 1 FROM pg_attribute a WHERE a.attrelid = con.confrelid AND a.attname = 'etablissement_id' AND a.attnum = ANY (con.confkey))
  UNION ALL SELECT 'sans index qui commence par ses colonnes'
   WHERE NOT EXISTS (SELECT 1 FROM pg_index i WHERE i.indrelid = con.conrelid
       AND (i.indpred IS NULL OR pg_get_expr(i.indpred, i.indrelid) ~ '^\(\w+ IS NOT NULL\)$')
       AND i.indnkeyatts >= cardinality(con.conkey)
       AND (SELECT array_agg(k ORDER BY k) FROM unnest((i.indkey::int2[])[0:cardinality(con.conkey) - 1]) AS k)
         = (SELECT array_agg(k ORDER BY k) FROM unnest(con.conkey) AS k))
) x
WHERE con.contype = 'f' AND n.nspname = 'public'
$c$),
('V08', 'instants : timestamptz de précision écrite, sans heure par défaut ; created_at et updated_at NOT NULL ; aucun type refusé', $c$
SELECT c.relname || '.' || a.attname || ' : ' || x.faute
FROM pg_attribute a JOIN pg_class c ON c.oid = a.attrelid JOIN pg_namespace n ON n.oid = c.relnamespace
CROSS JOIN LATERAL (
  SELECT 'instant sans fuseau' AS faute WHERE a.atttypid = 'timestamp'::regtype
  UNION ALL SELECT 'instant sans précision écrite' WHERE a.atttypid = 'timestamptz'::regtype AND a.atttypmod = -1
  UNION ALL SELECT 'heure ou jour par défaut en base' WHERE a.atttypid IN ('timestamptz'::regtype, 'timestamp'::regtype, 'date'::regtype) AND a.atthasdef
  UNION ALL SELECT 'created_at ou updated_at nul' WHERE a.attname IN ('created_at', 'updated_at') AND NOT a.attnotnull
  UNION ALL SELECT 'type refusé' WHERE a.atttypid IN ('numeric'::regtype, 'real'::regtype, 'double precision'::regtype, 'json'::regtype, 'money'::regtype)
) x
WHERE n.nspname = 'public' AND c.relkind IN ('r', 'p') AND a.attnum > 0 AND NOT a.attisdropped
$c$),
('V09', 'clé primaire sur id seul, en bigint GENERATED ALWAYS AS IDENTITY (hors les clés texte de Laravel, liste de ReglesDIsolation ; id uuid de notifications seule, tables-de-la-base.md:58), uuid NOT NULL DEFAULT uuidv7() et dans une unicité', $c$
SELECT c.relname || ' : ' || x.faute FROM pg_class c JOIN pg_namespace n ON n.oid = c.relnamespace
CROSS JOIN LATERAL (
  SELECT 'sans clé primaire' AS faute WHERE NOT EXISTS (SELECT 1 FROM pg_constraint k WHERE k.conrelid = c.oid AND k.contype = 'p')
  UNION ALL SELECT 'clé primaire hors de la seule colonne id'
   WHERE c.relname <> ALL (ARRAY['sessions', 'cache', 'cache_locks', 'job_batches'])
     AND EXISTS (SELECT 1 FROM pg_constraint k WHERE k.conrelid = c.oid AND k.contype = 'p'
                 AND k.conkey IS DISTINCT FROM ARRAY[(SELECT a.attnum FROM pg_attribute a WHERE a.attrelid = c.oid AND a.attname = 'id')]::int2[])
  UNION ALL SELECT 'id hors bigint'
   WHERE c.relname <> ALL (ARRAY['sessions', 'cache', 'cache_locks', 'job_batches', 'notifications'])
     AND EXISTS (SELECT 1 FROM pg_attribute a WHERE a.attrelid = c.oid AND a.attname = 'id' AND NOT a.attisdropped AND a.atttypid <> 'bigint'::regtype)
  UNION ALL SELECT 'id hors uuid'
   WHERE c.relname = 'notifications'
     AND EXISTS (SELECT 1 FROM pg_attribute a WHERE a.attrelid = c.oid AND a.attname = 'id' AND NOT a.attisdropped AND a.atttypid NOT IN ('uuid'::regtype, 'bigint'::regtype))
  UNION ALL SELECT 'id sans GENERATED ALWAYS AS IDENTITY'
   WHERE EXISTS (SELECT 1 FROM pg_attribute a WHERE a.attrelid = c.oid AND a.attname = 'id' AND NOT a.attisdropped
                 AND a.atttypid IN ('smallint'::regtype, 'integer'::regtype, 'bigint'::regtype) AND a.attidentity <> 'a')
  UNION ALL SELECT 'uuid sans unicité'
   WHERE EXISTS (SELECT 1 FROM pg_attribute a WHERE a.attrelid = c.oid AND a.attname = 'uuid' AND NOT a.attisdropped)
     AND NOT EXISTS (SELECT 1 FROM pg_index i JOIN pg_attribute a ON a.attrelid = i.indrelid AND a.attname = 'uuid'
                     WHERE i.indrelid = c.oid AND i.indisunique AND i.indpred IS NULL AND a.attnum = ANY (i.indkey::int2[]))
  UNION ALL SELECT 'uuid sans NOT NULL DEFAULT uuidv7()'
   WHERE EXISTS (SELECT 1 FROM pg_attribute a LEFT JOIN pg_attrdef d ON d.adrelid = a.attrelid AND d.adnum = a.attnum
                 WHERE a.attrelid = c.oid AND a.attname = 'uuid' AND NOT a.attisdropped
                   AND (NOT a.attnotnull OR a.atttypid <> 'uuid'::regtype OR pg_get_expr(d.adbin, d.adrelid) IS DISTINCT FROM 'uuidv7()'))
) x
WHERE n.nspname = 'public' AND c.relkind IN ('r', 'p')
$c$),
('V10', 'noms : contrainte, index, déclencheur et politique commencent par leur table ; déclencheur <table>_<rang>_<sujet>', $c$
SELECT x.sorte || ' ' || x.nom || ' (' || c.relname || ') : nom hors du modèle'
FROM (SELECT 'contrainte' AS sorte, con.conname::text AS nom, con.conrelid AS rel FROM pg_constraint con WHERE con.conrelid <> 0 AND con.contype <> 'n'
      UNION ALL SELECT 'index', ic.relname::text, i.indrelid FROM pg_index i JOIN pg_class ic ON ic.oid = i.indexrelid
      UNION ALL SELECT 'déclencheur', t.tgname::text, t.tgrelid FROM pg_trigger t WHERE NOT t.tgisinternal
      UNION ALL SELECT 'politique', p.polname::text, p.polrelid FROM pg_policy p) x
JOIN pg_class c ON c.oid = x.rel JOIN pg_namespace n ON n.oid = c.relnamespace
WHERE n.nspname = 'public'
  AND (left(x.nom, length(c.relname) + 1) <> c.relname || '_'
       OR (x.sorte = 'déclencheur' AND x.nom !~ ('^' || c.relname || '_[0-9]{2}_[a-z0-9_]+$')))
$c$),
('V11', 'fonctions : SECURITY DEFINER avec search_path, déclencheurs exécutables par personne, figement en SECURITY INVOKER, propriétaire (le superutilisateur pour pg_trgm et btree_gin seules)', $c$
SELECT p.oid::regprocedure::text || ' : ' || x.faute FROM pg_proc p JOIN pg_namespace n ON n.oid = p.pronamespace
CROSS JOIN LATERAL (
  SELECT 'SECURITY DEFINER sans search_path' AS faute
   WHERE p.prosecdef AND NOT EXISTS (SELECT 1 FROM unnest(p.proconfig) AS g WHERE g LIKE 'search_path=%')
  UNION ALL SELECT 'fonction de déclencheur exécutable par un rôle'
   WHERE p.prorettype = 'trigger'::regtype
     AND EXISTS (SELECT 1 FROM aclexplode(coalesce(p.proacl, acldefault('f', p.proowner))) a WHERE a.grantee <> p.proowner AND a.privilege_type = 'EXECUTE')
  UNION ALL SELECT 'déclencheur de figement en SECURITY DEFINER' WHERE p.proname IN ('garde_ajout_seul', 'garde_colonnes_figees') AND p.prosecdef
  UNION ALL SELECT 'exécutable par le rôle du contrôle' WHERE has_function_privilege('piliqi_controle', p.oid, 'EXECUTE')
  UNION ALL SELECT 'n''appartient pas au rôle des migrations' WHERE p.proowner <> 'piliqi_migrations'::regrole::oid
     AND NOT (EXISTS (SELECT 1 FROM pg_depend d JOIN pg_extension x ON x.oid = d.refobjid WHERE d.classid = 'pg_proc'::regclass
                      AND d.objid = p.oid AND d.deptype = 'e' AND x.extname IN ('pg_trgm', 'btree_gin'))
              AND EXISTS (SELECT 1 FROM pg_roles r WHERE r.oid = p.proowner AND r.rolsuper))
) x
WHERE n.nspname = 'public'
$c$),
('V12', 'chaque droit du rôle de PILIQI sur une table sous sécurité des lignes a sa politique', $c$
SELECT c.relname || ' : droit ' || d.droit || ' sans politique du rôle de PILIQI'
FROM pg_class c JOIN pg_namespace n ON n.oid = c.relnamespace
CROSS JOIN (VALUES ('SELECT', 'r'), ('INSERT', 'a'), ('UPDATE', 'w'), ('DELETE', 'd')) AS d(droit, cmd)
WHERE n.nspname = 'public' AND c.relkind IN ('r', 'p') AND c.relrowsecurity
  AND (CASE WHEN d.droit = 'DELETE' THEN has_table_privilege('piliqi_app', c.oid, d.droit) ELSE has_any_column_privilege('piliqi_app', c.oid, d.droit) END)
  AND NOT EXISTS (SELECT 1 FROM pg_policy p WHERE p.polrelid = c.oid AND p.polcmd = d.cmd AND 'piliqi_app'::regrole::oid = ANY (p.polroles))
$c$),
('V13', 'chaque table qui porte etablissement_id le vise par (societe_id, etablissement_id) → etablissements (societe_id, id)', $c$
SELECT c.relname || ' : etablissement_id sans clé (societe_id, etablissement_id)' FROM pg_class c JOIN pg_namespace n ON n.oid = c.relnamespace
WHERE n.nspname = 'public' AND c.relkind IN ('r', 'p')
  AND EXISTS (SELECT 1 FROM pg_attribute a WHERE a.attrelid = c.oid AND a.attname = 'etablissement_id' AND NOT a.attisdropped)
  AND NOT EXISTS (SELECT 1 FROM pg_constraint con WHERE con.conrelid = c.oid AND con.contype = 'f' AND con.confrelid = 'public.etablissements'::regclass
     AND (SELECT array_agg(a.attname::text ORDER BY a.attname) FROM pg_attribute a WHERE a.attrelid = c.oid AND a.attnum = ANY (con.conkey)) = ARRAY['etablissement_id', 'societe_id'])
$c$),
('V14', 'colonnes d''auteur de deux sociétés : contraintes <table>_un_auteur et <table>_cabinet_exige ou <table>_client_exige', $c$
SELECT c.relname || ' : ' || x.faute FROM pg_class c JOIN pg_namespace n ON n.oid = c.relnamespace
CROSS JOIN LATERAL (
  SELECT 'contrainte ' || k.nom || ' absente' AS faute
  FROM (VALUES ('auteur_cabinet_id', '_un_auteur'), ('auteur_cabinet_id', '_cabinet_exige'), ('auteur_client_id', '_un_auteur'), ('auteur_client_id', '_client_exige')) AS k(colonne, nom)
  WHERE EXISTS (SELECT 1 FROM pg_attribute a WHERE a.attrelid = c.oid AND a.attname = k.colonne AND NOT a.attisdropped)
    AND NOT EXISTS (SELECT 1 FROM pg_constraint con WHERE con.conrelid = c.oid AND con.contype = 'c' AND con.conname = c.relname || k.nom)
) x
WHERE n.nspname = 'public' AND c.relkind IN ('r', 'p')
$c$);
\c essai_socle piliqi_controle
SELECT essai.verifie(rolbypassrls AND NOT rolsuper, 'V00 le rôle du contrôle a BYPASSRLS, sans être superutilisateur') FROM pg_roles WHERE rolname = current_user;
SELECT essai.verifie(essai.compte('SELECT 1 FROM documents_essai') = 4, 'V00 le contrôle lit toutes les lignes sans contexte');
SELECT essai.refus($$INSERT INTO taux_du_site (code, taux) VALUES ('y', 1)$$, '42501', 'V00 le contrôle n''écrit rien');
SELECT essai.refus($$SELECT public.sans_casse_ni_accents('x')$$, '42501', 'V00 le contrôle n''exécute aucune fonction de PILIQI');
SELECT code, libelle, lignes, detail FROM essai.controler();
SELECT essai.verifie(sum(lignes) = 0 AND count(*) = 14, 'V01 à V14 : zéro faute sur la base de l''essai') FROM essai.controler();

\echo '=== 9. Les contrôles trouvent chacun une faute posée exprès ==='
\c essai_socle postgres
GRANT essai_ecrivain TO piliqi_app;
-- une autre extension dans public, ses fonctions exécutables par PUBLIC (V05) et au superutilisateur (V11)
CREATE EXTENSION pgcrypto SCHEMA public;
\c essai_socle piliqi_migrations
CREATE TABLE essai_fautes (
  id bigserial PRIMARY KEY,
  uuid uuid NULL,
  societe_id bigint NOT NULL REFERENCES users (id),
  etablissement_id bigint NULL,
  auteur_cabinet_id bigint NULL,
  instant timestamptz DEFAULT now(),
  created_at timestamp NULL,
  CONSTRAINT mauvais_nom CHECK (id > 0)
);
CREATE TABLE essai_sans_portee (id bigint GENERATED ALWAYS AS IDENTITY, CONSTRAINT essai_sans_portee_pkey PRIMARY KEY (id));
-- un id uuid hors de notifications : V09 le refuse (tables-de-la-base.md:58 ne l'ouvre qu'à notifications)
CREATE TABLE essai_id_uuid (id uuid NOT NULL, CONSTRAINT essai_id_uuid_pkey PRIMARY KEY (id));
-- la forme que Laravel crée seul pour failed_jobs ($table->id(), uuid en texte, failed_at sans fuseau et à l'heure par défaut)
CREATE TABLE essai_failed_jobs_laravel (
  id bigserial PRIMARY KEY,
  uuid varchar(255) NOT NULL UNIQUE,
  failed_at timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP
);
-- la forme que Laravel crée seul pour migrations (migrate:install : $table->increments('id'), un serial) et pour
-- password_reset_tokens (migration du modèle de départ : clé sur email, created_at sans fuseau et nul), sous leurs noms :
-- V01 les excepte (liste Technique), V08 et V09 y trouvent les écarts que commun/outillage et acces/connexion corrigent
CREATE TABLE migrations (
  id serial PRIMARY KEY,
  migration varchar(255) NOT NULL,
  batch integer NOT NULL
);
CREATE TABLE password_reset_tokens (
  email varchar(255) PRIMARY KEY,
  token varchar(255) NOT NULL,
  created_at timestamp NULL
);
ALTER TABLE essai_fautes ENABLE ROW LEVEL SECURITY;
CREATE POLICY essai_fautes_tout ON essai_fautes USING (true);
CREATE POLICY essai_fautes_lecture ON essai_fautes FOR SELECT TO piliqi_app USING (societe_id = current_setting('piliqi.societe')::bigint);
CREATE POLICY essai_fautes_fn_tout_lecture ON essai_fautes FOR SELECT TO piliqi_migrations USING (true);
CREATE TRIGGER essai_fautes_sans_rang BEFORE UPDATE ON essai_fautes FOR EACH ROW EXECUTE FUNCTION public.garde_ajout_seul();
CREATE FUNCTION public.essai_faute() RETURNS trigger LANGUAGE plpgsql SECURITY DEFINER AS $$ BEGIN RETURN NEW; END $$;
GRANT EXECUTE ON FUNCTION public.essai_faute() TO PUBLIC;
GRANT TRUNCATE, INSERT ON essai_fautes TO piliqi_app;
\c essai_socle piliqi_controle
SELECT code, lignes, detail FROM essai.controler() WHERE lignes > 0;
SELECT essai.verifie(count(*) FILTER (WHERE lignes > 0) = 14, 'V01 à V14 : chaque contrôle trouve sa faute (muets : ' || coalesce(string_agg(code, ' ') FILTER (WHERE lignes = 0), 'aucun') || ')')
  FROM essai.controler();
SELECT essai.verifie(detail LIKE '%essai_sans_portee : sécurité des lignes non activée%', 'V01 trouve une table sans colonne de portée ni sécurité des lignes')
  FROM essai.controler() WHERE code = 'V01';
-- chaque ligne d'un détail commence après un saut de ligne (E'\n' ajouté devant la première)
SELECT essai.verifie(E'\n' || detail NOT LIKE '%' || E'\n' || 'migrations : %' AND E'\n' || detail NOT LIKE '%' || E'\n' || 'password_reset_tokens : %',
  'V01 excepte migrations et password_reset_tokens, tables Technique de la liste de ReglesDIsolation') FROM essai.controler() WHERE code = 'V01';
SELECT essai.verifie(E'\n' || detail LIKE '%' || E'\n' || 'password_reset_tokens.created_at : instant sans fuseau%'
  AND E'\n' || detail LIKE '%' || E'\n' || 'password_reset_tokens.created_at : created_at ou updated_at nul%',
  'V08 trouve la forme de password_reset_tokens que Laravel crée seul : created_at sans fuseau et nul') FROM essai.controler() WHERE code = 'V08';
SELECT essai.verifie(E'\n' || detail LIKE '%' || E'\n' || 'migrations : id hors bigint%'
  AND E'\n' || detail LIKE '%' || E'\n' || 'migrations : id sans GENERATED ALWAYS AS IDENTITY%'
  AND E'\n' || detail LIKE '%' || E'\n' || 'password_reset_tokens : clé primaire hors de la seule colonne id%',
  'V09 trouve les formes de migrations (id en serial) et de password_reset_tokens (clé sur email) que Laravel crée seul') FROM essai.controler() WHERE code = 'V09';
SELECT essai.verifie(E'\n' || detail NOT LIKE '%' || E'\n' || 'sessions : %' AND E'\n' || detail NOT LIKE '%' || E'\n' || 'cache : %'
  AND E'\n' || detail NOT LIKE '%' || E'\n' || 'cache_locks : %' AND E'\n' || detail NOT LIKE '%' || E'\n' || 'job_batches : %',
  'V09 laisse aux quatre tables de Laravel à clé texte leur clé (tables-de-la-base.md:44)') FROM essai.controler() WHERE code = 'V09';
-- notifications (section 2) dans la forme de tables-de-la-base.md:58 : aucun contrôle ne la nomme, fautes posées comprises
SELECT essai.verifie(bool_and(E'\n' || coalesce(detail, '') NOT LIKE '%' || E'\n' || 'notifications : %'
  AND E'\n' || coalesce(detail, '') NOT LIKE '%' || E'\n' || 'notifications.%' AND coalesce(detail, '') NOT LIKE '%(notifications)%'),
  'V01 à V14 laissent passer notifications dans la forme de tables-de-la-base.md:58 (id uuid donné par Laravel)') FROM essai.controler();
SELECT essai.verifie(E'\n' || detail LIKE '%' || E'\n' || 'essai_id_uuid : id hors bigint%',
  'V09 refuse un id uuid hors de notifications') FROM essai.controler() WHERE code = 'V09';
\c essai_socle piliqi_migrations
ALTER TABLE notifications ALTER COLUMN id TYPE varchar(36) USING id::text;
\c essai_socle piliqi_controle
SELECT essai.verifie(E'\n' || detail LIKE '%' || E'\n' || 'notifications : id hors uuid%'
  AND E'\n' || detail NOT LIKE '%' || E'\n' || 'notifications : id hors bigint%',
  'V09 refuse notifications avec un id texte (tables-de-la-base.md:58)') FROM essai.controler() WHERE code = 'V09';
\c essai_socle piliqi_migrations
ALTER TABLE notifications ALTER COLUMN id TYPE bigint USING NULL::bigint;
\c essai_socle piliqi_controle
SELECT essai.verifie(E'\n' || detail LIKE '%' || E'\n' || 'notifications : id hors uuid%',
  'V09 refuse notifications avec un id bigint (tables-de-la-base.md:58)') FROM essai.controler() WHERE code = 'V09';
\c essai_socle piliqi_migrations
ALTER TABLE notifications ALTER COLUMN id TYPE uuid USING NULL::uuid;
\c essai_socle piliqi_controle
SELECT essai.verifie(E'\n' || coalesce(detail, '') NOT LIKE '%' || E'\n' || 'notifications : %',
  'V09 laisse de nouveau passer notifications, son id rendu en uuid') FROM essai.controler() WHERE code = 'V09';
SELECT essai.verifie(detail LIKE '%essai_failed_jobs_laravel.failed_at : instant sans fuseau%'
  AND detail LIKE '%essai_failed_jobs_laravel.failed_at : heure ou jour par défaut en base%',
  'V08 trouve la forme de failed_jobs que Laravel crée seul : instant sans fuseau, heure par défaut') FROM essai.controler() WHERE code = 'V08';
SELECT essai.verifie(detail LIKE '%essai_failed_jobs_laravel : id sans GENERATED ALWAYS AS IDENTITY%'
  AND detail LIKE '%essai_failed_jobs_laravel : uuid sans NOT NULL DEFAULT uuidv7()%',
  'V09 trouve la forme de failed_jobs que Laravel crée seul : id en bigserial, uuid en texte') FROM essai.controler() WHERE code = 'V09';
SELECT essai.verifie(detail LIKE '%essai_fautes.essai_fautes_fn_tout_lecture : USING (true) hors de <table>_fn_recherche_lecture%'
  AND detail NOT LIKE '%documents_essai_fn_recherche_lecture%', 'V02 trouve USING (true) sous un autre nom que <table>_fn_recherche_lecture, et lui seul')
  FROM essai.controler() WHERE code = 'V02';
SELECT essai.verifie(detail LIKE '%digest(text,text) : EXECUTE à PUBLIC%' AND detail NOT LIKE '%similarity%', 'V05 trouve les fonctions d''une autre extension exécutables par PUBLIC, et elles seules')
  FROM essai.controler() WHERE code = 'V05';
SELECT essai.verifie(detail LIKE '%digest(text,text) : n''appartient pas au rôle des migrations%' AND detail NOT LIKE '%similarity%',
  'V11 trouve les fonctions d''une autre extension au superutilisateur, et elles seules') FROM essai.controler() WHERE code = 'V11';
\c essai_socle postgres
REVOKE essai_ecrivain FROM piliqi_app;
DROP EXTENSION pgcrypto;
\c essai_socle piliqi_migrations
DROP TABLE essai_fautes, essai_sans_portee, essai_id_uuid, essai_failed_jobs_laravel, migrations, password_reset_tokens;
DROP FUNCTION public.essai_faute();
\c essai_socle piliqi_controle
SELECT essai.verifie(sum(lignes) = 0, 'V01 à V14 : zéro faute une fois les fautes retirées') FROM essai.controler();

\echo '=== 10. Fin : sans une seule erreur, l''essai arrive ici ==='
SELECT 'ESSAI DU SOCLE : TOUT EST PASSÉ' AS fin;
