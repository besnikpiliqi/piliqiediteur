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
  IF NOT FOUND OR NOT EXISTS (SELECT 1 FROM public.societes s WHERE s.id = ctx AND s.type = 'cabinet' AND s.validee_le IS NOT NULL AND s.statut = 'active') THEN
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
