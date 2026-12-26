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
