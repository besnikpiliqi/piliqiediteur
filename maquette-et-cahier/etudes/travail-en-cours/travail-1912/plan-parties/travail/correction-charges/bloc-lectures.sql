-- 7.3 Lectures du cabinet lié dans le dossier de son client
--     (isolation-espace-de-la-societe.md, l. 64 ; isolation-cabinets.md, l. 23, 33 et 35).
--     Le contexte est celui de l'espace du cabinet : piliqi.societe_id = le cabinet. La transaction
--     de la page appelle d'abord verrouiller_lien_du_cabinet(…, 'lire') ; chaque lecture revérifie,
--     sans verrou, le lien actif, la case, le cabinet vérifié et actif, et le compte (équipe du
--     dossier ou propriétaire du cabinet), passé en paramètre (tables-de-la-base.md:125).
CREATE OR REPLACE FUNCTION public.lien_actif_du_cabinet_pour_les_charges(p_lien uuid, p_compte bigint)
  RETURNS TABLE (lien_id bigint, societe_id bigint, tous_les_etablissements boolean)
  LANGUAGE sql STABLE SECURITY DEFINER SET search_path = pg_catalog, public, pg_temp AS $$
  SELECT l.id, l.societe_id, l.tous_les_etablissements FROM public.liens_cabinet l
   WHERE l.uuid = p_lien
     AND l.cabinet_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint
     AND l.etat = 'actif' AND EXISTS (SELECT 1 FROM public.autorisations_cabinet a WHERE a.societe_id = l.societe_id AND a.lien_id = l.id AND a.autorisation = 'charges')
     AND EXISTS (SELECT 1 FROM public.societes s WHERE s.id = l.cabinet_id AND s.type = 'cabinet' AND s.validee_le IS NOT NULL AND s.statut = 'active')
     AND (EXISTS (SELECT 1 FROM public.dossiers_cabinet d JOIN public.equipes_dossier q ON q.societe_id = d.societe_id AND q.dossier_id = d.id
                   WHERE d.societe_id = l.cabinet_id AND d.lien_id = l.id AND q.user_id = p_compte)
       OR EXISTS (SELECT 1 FROM public.users u WHERE u.societe_id = l.cabinet_id AND u.id = p_compte AND u.proprietaire))
$$;
REVOKE EXECUTE ON FUNCTION public.lien_actif_du_cabinet_pour_les_charges(uuid, bigint) FROM PUBLIC;
