-- 0000_00_00_000000 : fuseau par défaut de la base (cahier/2, 0-reglages-et-fonctions-de-la-base.md)
ALTER DATABASE essai_socle SET timezone TO 'UTC';
-- 0000_00_00_000001 : extensions (tables-de-la-base.md:191) ; le script d'installation les a créées, sans EXECUTE pour
-- PUBLIC sur leurs fonctions : IF NOT EXISTS n'y change rien ; sur une base installée sans elles, la migration les
-- crée avec EXECUTE à PUBLIC, et V05 le dit ; down() ne les retire jamais
CREATE EXTENSION IF NOT EXISTS pg_trgm;
CREATE EXTENSION IF NOT EXISTS btree_gin;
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
