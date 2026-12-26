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
CREATE POLICY users_fn_auteur_lecture ON users FOR SELECT TO piliqi_migrations USING (societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint);
CREATE POLICY users_fn_auteur_verrou ON users FOR UPDATE TO piliqi_migrations USING (societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint) WITH CHECK (false);
CREATE POLICY affectations_fn_auteur_lecture ON affectations FOR SELECT TO piliqi_migrations USING (societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint);
-- forme générale : CREATE TRIGGER <t>_20_auteur BEFORE INSERT OR UPDATE OF auteur_id, etablissement_id ON <t>
--   FOR EACH ROW EXECUTE FUNCTION public.garde_auteur_de_l_etablissement('auteur_id');
-- (ligne d'un établissement d'une table « Société et établissement » : FOR EACH ROW WHEN (NEW.etablissement_id IS NOT NULL))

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
CREATE POLICY societes_fn_proprietaire_lecture ON societes FOR SELECT TO piliqi_migrations USING (id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint);
CREATE POLICY societes_fn_proprietaire_verrou ON societes FOR UPDATE TO piliqi_migrations USING (id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint) WITH CHECK (false);
CREATE POLICY users_fn_proprietaire_lecture ON users FOR SELECT TO piliqi_migrations USING (societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint);
