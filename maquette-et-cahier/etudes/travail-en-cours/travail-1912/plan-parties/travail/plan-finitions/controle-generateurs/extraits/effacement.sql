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
CREATE POLICY journal_audit_fn_effacement_lecture ON journal_audit FOR SELECT TO piliqi_migrations USING (societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint);
CREATE POLICY journal_audit_fn_effacement_modification ON journal_audit FOR UPDATE TO piliqi_migrations
  USING (societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint) WITH CHECK (societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint);
