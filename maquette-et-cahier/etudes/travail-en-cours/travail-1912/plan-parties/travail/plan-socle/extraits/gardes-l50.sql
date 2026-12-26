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
CREATE POLICY users_fn_auteur_ec_lecture ON users FOR SELECT TO piliqi_migrations USING (societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint);
CREATE POLICY users_fn_auteur_ec_verrou ON users FOR UPDATE TO piliqi_migrations USING (societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint) WITH CHECK (false);
CREATE POLICY affectations_fn_auteur_ec_lecture ON affectations FOR SELECT TO piliqi_migrations USING (societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint);
CREATE POLICY liens_cabinet_fn_auteur_ec_lecture ON liens_cabinet FOR SELECT TO piliqi_migrations
  USING (societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint AND cabinet_id IS NULL);
CREATE POLICY liens_cabinet_fn_auteur_ec_verrou ON liens_cabinet FOR UPDATE TO piliqi_migrations
  USING (societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint AND cabinet_id IS NULL) WITH CHECK (false);
CREATE POLICY comptes_expert_comptable_fn_auteur_ec_lecture ON comptes_expert_comptable FOR SELECT TO piliqi_migrations
  USING (societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint);
CREATE POLICY etablissements_cabinet_fn_auteur_ec_lecture ON etablissements_cabinet FOR SELECT TO piliqi_migrations
  USING (societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint);
-- forme : CREATE TRIGGER <t>_20_auteur BEFORE INSERT OR UPDATE OF auteur_id, etablissement_id, lien_id ON <t>
--   FOR EACH ROW EXECUTE FUNCTION public.garde_auteur_avec_expert_comptable('auteur_id', 'lien_id');
