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
  USING (cabinet_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint OR (cabinet_id IS NULL AND societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint));
CREATE POLICY liens_cabinet_fn_lien_verrou ON liens_cabinet FOR UPDATE TO piliqi_migrations
  USING (cabinet_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint OR (cabinet_id IS NULL AND societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint)) WITH CHECK (false);
CREATE POLICY societes_fn_lien_lecture ON societes FOR SELECT TO piliqi_migrations USING (id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint);
CREATE POLICY autorisations_cabinet_fn_lien_lecture ON autorisations_cabinet FOR SELECT TO piliqi_migrations
  USING (societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint OR (lien_id = ANY (string_to_array(NULLIF(current_setting('piliqi.liens_actifs', true), ''), ',')::bigint[]) AND societe_id = ANY (string_to_array(NULLIF(current_setting('piliqi.societes_clientes', true), ''), ',')::bigint[])));
CREATE POLICY etablissements_cabinet_fn_lien_lecture ON etablissements_cabinet FOR SELECT TO piliqi_migrations
  USING (societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint OR (lien_id = ANY (string_to_array(NULLIF(current_setting('piliqi.liens_actifs', true), ''), ',')::bigint[]) AND societe_id = ANY (string_to_array(NULLIF(current_setting('piliqi.societes_clientes', true), ''), ',')::bigint[])));
CREATE POLICY etablissements_fn_lien_lecture ON etablissements FOR SELECT TO piliqi_migrations
  USING (societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint OR societe_id = ANY (string_to_array(NULLIF(current_setting('piliqi.societes_clientes', true), ''), ',')::bigint[]));
CREATE POLICY comptes_expert_comptable_fn_lien_lecture ON comptes_expert_comptable FOR SELECT TO piliqi_migrations
  USING (societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint);
CREATE POLICY dossiers_cabinet_fn_lien_lecture ON dossiers_cabinet FOR SELECT TO piliqi_migrations USING (societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint);
CREATE POLICY equipes_dossier_fn_lien_lecture ON equipes_dossier FOR SELECT TO piliqi_migrations USING (societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint);
CREATE POLICY users_fn_lien_lecture ON users FOR SELECT TO piliqi_migrations USING (societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint);
CREATE POLICY users_fn_lien_verrou ON users FOR UPDATE TO piliqi_migrations USING (societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint) WITH CHECK (false);
