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
