-- 7.3 Lectures du cabinet lié dans le dossier de son client
--     (isolation-espace-de-la-societe.md, l. 64 ; isolation-cabinets.md, l. 23, 33 et 35).
--     Le contexte est celui de l'espace du cabinet : piliqi.societe_id = le cabinet.
--     Le lien se lit par la fonction de societe/cabinet-comptable ; elle est écrite ici
--     en squelette pour l'essai (lien actif, cabinet du contexte, « Charges » accordées).
CREATE OR REPLACE FUNCTION public.lien_actif_du_cabinet_pour_les_charges(p_lien uuid)
  RETURNS TABLE (lien_id bigint, societe_id bigint, tous_etablissements boolean)
  LANGUAGE sql STABLE SECURITY DEFINER SET search_path = pg_catalog, public, pg_temp AS $$
  SELECT l.id, l.societe_id, l.tous_etablissements FROM public.liens_cabinet l
   WHERE l.uuid = p_lien
     AND l.cabinet_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint
     AND l.etat = 'actif' AND l.charges_accordees
$$;
REVOKE EXECUTE ON FUNCTION public.lien_actif_du_cabinet_pour_les_charges(uuid) FROM PUBLIC;

-- Lecture, par le rôle des migrations, des seules lignes qu'un lien actif ouvre
CREATE POLICY charges_lecture_par_le_lien_fn ON charges FOR SELECT TO piliqi_migrations
  USING (EXISTS (SELECT 1 FROM public.liens_cabinet l
    WHERE l.societe_id = charges.societe_id
      AND l.cabinet_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint
      AND l.etat = 'actif' AND l.charges_accordees
      AND (charges.etablissement_id IS NULL OR l.tous_etablissements
        OR EXISTS (SELECT 1 FROM public.etablissements_lien e WHERE e.societe_id = l.societe_id AND e.lien_id = l.id AND e.etablissement_id = charges.etablissement_id))));
CREATE POLICY lignes_de_charge_lecture_par_le_lien_fn ON lignes_de_charge FOR SELECT TO piliqi_migrations
  USING (EXISTS (SELECT 1 FROM public.charges c WHERE c.societe_id = lignes_de_charge.societe_id AND c.id = lignes_de_charge.charge_id));
CREATE POLICY pieces_de_charge_lecture_par_le_lien_fn ON pieces_de_charge FOR SELECT TO piliqi_migrations
  USING (EXISTS (SELECT 1 FROM public.charges c WHERE c.societe_id = pieces_de_charge.societe_id AND c.id = pieces_de_charge.charge_id));
CREATE POLICY types_de_charge_lecture_par_le_lien_fn ON types_de_charge_de_la_societe FOR SELECT TO piliqi_migrations
  USING (EXISTS (SELECT 1 FROM public.liens_cabinet l WHERE l.societe_id = types_de_charge_de_la_societe.societe_id
    AND l.cabinet_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint AND l.etat = 'actif' AND l.charges_accordees));

-- Liste du mois (50 par page, curseur par uuid), filtres de la page
CREATE OR REPLACE FUNCTION public.charges_du_lien_du_mois(p_lien uuid, p_mois date, p_etablissement uuid,
    p_toute_la_societe_seulement boolean, p_vue text, p_apres uuid)
  RETURNS TABLE (uuid uuid, etablissement_uuid uuid, etat text, nature text, origine text, type text, type_de_la_societe_uuid uuid,
                 fournisseur text, numero_piece text, date_piece date, date_paiement date, mois_tva date, mois_tva_fixe boolean,
                 autoliquidation text, total_ht bigint, total_tva bigint, total_ttc bigint, total_tva_deductible bigint,
                 tva_a_verifier boolean, deposee_par_nom text, validee_par text, validee_par_nom text, validee_le timestamptz,
                 motif_renvoi text, renvoyee_le timestamptz)
  LANGUAGE plpgsql STABLE SECURITY DEFINER SET search_path = pg_catalog, public, pg_temp AS $$
DECLARE
  le_lien record; l_etab bigint; apres record;
BEGIN
  SELECT * INTO le_lien FROM public.lien_actif_du_cabinet_pour_les_charges(p_lien);
  IF NOT FOUND OR p_vue NOT IN ('toutes', 'a_valider', 'renvoyees') THEN RETURN; END IF;
  IF p_etablissement IS NOT NULL THEN
    SELECT e.id INTO l_etab FROM public.etablissements e WHERE e.societe_id = le_lien.societe_id AND e.uuid = p_etablissement;
    IF NOT FOUND THEN RETURN; END IF;
  END IF;
  IF p_apres IS NOT NULL THEN
    SELECT c.type, c.date_piece, c.id INTO apres FROM public.charges c WHERE c.societe_id = le_lien.societe_id AND c.uuid = p_apres;
    IF NOT FOUND THEN RETURN; END IF;
  END IF;
  RETURN QUERY
    SELECT c.uuid, e.uuid, c.etat, c.nature, c.origine, c.type, t.uuid, c.fournisseur, c.numero_piece, c.date_piece, c.date_paiement,
           c.mois_tva, c.mois_tva_fixe, c.autoliquidation, c.total_ht, c.total_tva, c.total_ttc, c.total_tva_deductible, c.tva_a_verifier,
           c.deposee_par_nom, c.validee_par, c.validee_par_nom, c.validee_le, c.motif_renvoi, c.renvoyee_le
      FROM public.charges c
      LEFT JOIN public.etablissements e ON e.societe_id = c.societe_id AND e.id = c.etablissement_id
      LEFT JOIN public.types_de_charge_de_la_societe t ON t.societe_id = c.societe_id AND t.id = c.type_de_la_societe_id
     WHERE c.societe_id = le_lien.societe_id AND c.mois_tva = p_mois
       AND (c.etablissement_id IS NULL OR le_lien.tous_etablissements
         OR EXISTS (SELECT 1 FROM public.etablissements_lien x WHERE x.societe_id = le_lien.societe_id AND x.lien_id = le_lien.lien_id AND x.etablissement_id = c.etablissement_id))
       AND (l_etab IS NULL OR c.etablissement_id = l_etab)
       AND (NOT coalesce(p_toute_la_societe_seulement, false) OR c.etablissement_id IS NULL)
       AND (p_vue = 'toutes' OR (p_vue = 'a_valider' AND c.etat IN ('a_valider', 'piece_sans_chiffres')) OR (p_vue = 'renvoyees' AND c.etat = 'renvoyee'))
       AND (p_apres IS NULL OR (coalesce(c.type, ''), c.date_piece, c.id) > (coalesce(apres.type, ''), apres.date_piece, apres.id))
     ORDER BY coalesce(c.type, ''), c.date_piece, c.id
     LIMIT 50;
END $$;
REVOKE EXECUTE ON FUNCTION public.charges_du_lien_du_mois(uuid, date, uuid, boolean, text, uuid) FROM PUBLIC;
GRANT EXECUTE ON FUNCTION public.charges_du_lien_du_mois(uuid, date, uuid, boolean, text, uuid) TO piliqi_app;

-- Grille « type de charge × mois » et tuiles de l'année : une ligne par type, mois et état,
-- l'extourne et l'avoir comptés en moins
CREATE OR REPLACE FUNCTION public.grille_des_charges_du_lien(p_lien uuid, p_annee integer, p_etablissement uuid, p_toute_la_societe_seulement boolean)
  RETURNS TABLE (type text, type_de_la_societe_uuid uuid, mois date, etat text, nombre bigint,
                 total_ht bigint, total_tva bigint, total_ttc bigint, total_tva_deductible bigint)
  LANGUAGE plpgsql STABLE SECURITY DEFINER SET search_path = pg_catalog, public, pg_temp AS $$
DECLARE
  le_lien record; l_etab bigint;
BEGIN
  SELECT * INTO le_lien FROM public.lien_actif_du_cabinet_pour_les_charges(p_lien);
  IF NOT FOUND THEN RETURN; END IF;
  IF p_etablissement IS NOT NULL THEN
    SELECT e.id INTO l_etab FROM public.etablissements e WHERE e.societe_id = le_lien.societe_id AND e.uuid = p_etablissement;
    IF NOT FOUND THEN RETURN; END IF;
  END IF;
  RETURN QUERY
    SELECT c.type, t.uuid, c.mois_tva, c.etat, count(*),
           sum(CASE WHEN c.nature = 'charge' THEN c.total_ht ELSE -c.total_ht END)::bigint,
           sum(CASE WHEN c.nature = 'charge' THEN c.total_tva ELSE -c.total_tva END)::bigint,
           sum(CASE WHEN c.nature = 'charge' THEN c.total_ttc ELSE -c.total_ttc END)::bigint,
           sum(CASE WHEN c.nature = 'charge' THEN c.total_tva_deductible ELSE -c.total_tva_deductible END)::bigint
      FROM public.charges c
      LEFT JOIN public.types_de_charge_de_la_societe t ON t.societe_id = c.societe_id AND t.id = c.type_de_la_societe_id
     WHERE c.societe_id = le_lien.societe_id
       AND c.mois_tva >= make_date(p_annee, 1, 1) AND c.mois_tva < make_date(p_annee + 1, 1, 1)
       AND (c.etablissement_id IS NULL OR le_lien.tous_etablissements
         OR EXISTS (SELECT 1 FROM public.etablissements_lien x WHERE x.societe_id = le_lien.societe_id AND x.lien_id = le_lien.lien_id AND x.etablissement_id = c.etablissement_id))
       AND (l_etab IS NULL OR c.etablissement_id = l_etab)
       AND (NOT coalesce(p_toute_la_societe_seulement, false) OR c.etablissement_id IS NULL)
     GROUP BY c.type, t.uuid, c.mois_tva, c.etat;
END $$;
REVOKE EXECUTE ON FUNCTION public.grille_des_charges_du_lien(uuid, integer, uuid, boolean) FROM PUBLIC;
GRANT EXECUTE ON FUNCTION public.grille_des_charges_du_lien(uuid, integer, uuid, boolean) TO piliqi_app;

-- Une charge ouverte, ses lignes et ses fichiers (sans la pièce d'une facture de PILIQI
-- quand le lien n'ouvre pas tous les établissements)
CREATE OR REPLACE FUNCTION public.lignes_d_une_charge_du_lien(p_lien uuid, p_charge uuid)
  RETURNS TABLE (uuid uuid, rang smallint, nature text, affectation text, taux smallint, sans_tva boolean, ht bigint, taxe_de_la_piece bigint,
                 tva bigint, ttc bigint, pourcentage_nature integer, prorata_applique integer, tva_deductible bigint, tva_a_verifier boolean,
                 immobilisation boolean, immeuble boolean, beneficiaire text, nature_article text)
  LANGUAGE plpgsql STABLE SECURITY DEFINER SET search_path = pg_catalog, public, pg_temp AS $$
DECLARE
  le_lien record;
BEGIN
  SELECT * INTO le_lien FROM public.lien_actif_du_cabinet_pour_les_charges(p_lien);
  IF NOT FOUND THEN RETURN; END IF;
  RETURN QUERY
    SELECT l.uuid, l.rang, l.nature, l.affectation, l.taux, l.sans_tva, l.ht, l.taxe_de_la_piece, l.tva, l.ttc, l.pourcentage_nature,
           l.prorata_applique, l.tva_deductible, l.tva_a_verifier, l.immobilisation, l.immeuble, l.beneficiaire, l.nature_article
      FROM public.charges c JOIN public.lignes_de_charge l ON l.societe_id = c.societe_id AND l.charge_id = c.id
     WHERE c.societe_id = le_lien.societe_id AND c.uuid = p_charge
       AND (c.etablissement_id IS NULL OR le_lien.tous_etablissements
         OR EXISTS (SELECT 1 FROM public.etablissements_lien x WHERE x.societe_id = le_lien.societe_id AND x.lien_id = le_lien.lien_id AND x.etablissement_id = c.etablissement_id))
     ORDER BY l.rang;
END $$;
REVOKE EXECUTE ON FUNCTION public.lignes_d_une_charge_du_lien(uuid, uuid) FROM PUBLIC;
GRANT EXECUTE ON FUNCTION public.lignes_d_une_charge_du_lien(uuid, uuid) TO piliqi_app;

CREATE OR REPLACE FUNCTION public.fichiers_d_une_charge_du_lien(p_lien uuid, p_charge uuid)
  RETURNS TABLE (uuid uuid, ordre smallint, nom text, type_mime text, taille bigint, chemin_original text, chemin_affichage text,
                 bloquee boolean, ajoutee_par_nom text, recu_le timestamptz, retiree_le timestamptz, retiree_par_nom text)
  LANGUAGE plpgsql STABLE SECURITY DEFINER SET search_path = pg_catalog, public, pg_temp AS $$
DECLARE
  le_lien record;
BEGIN
  SELECT * INTO le_lien FROM public.lien_actif_du_cabinet_pour_les_charges(p_lien);
  IF NOT FOUND THEN RETURN; END IF;
  RETURN QUERY
    SELECT p.uuid, p.ordre, p.nom, p.type_mime, p.taille, p.chemin_original, p.chemin_affichage, p.bloquee_le IS NOT NULL,
           p.ajoutee_par_nom, p.recu_le, p.retiree_le, p.retiree_par_nom
      FROM public.charges c JOIN public.pieces_de_charge p ON p.societe_id = c.societe_id AND p.charge_id = c.id
     WHERE c.societe_id = le_lien.societe_id AND c.uuid = p_charge
       AND (NOT c.facture_de_piliqi OR le_lien.tous_etablissements)
       AND (c.etablissement_id IS NULL OR le_lien.tous_etablissements
         OR EXISTS (SELECT 1 FROM public.etablissements_lien x WHERE x.societe_id = le_lien.societe_id AND x.lien_id = le_lien.lien_id AND x.etablissement_id = c.etablissement_id))
     ORDER BY p.ordre, p.id;
END $$;
REVOKE EXECUTE ON FUNCTION public.fichiers_d_une_charge_du_lien(uuid, uuid) FROM PUBLIC;
GRANT EXECUTE ON FUNCTION public.fichiers_d_une_charge_du_lien(uuid, uuid) TO piliqi_app;

-- Nombre de charges à valider de chaque client lié, par établissement que le lien ouvre
-- et pour « Toute la société » (accueil et tableau de bord du cabinet)
CREATE OR REPLACE FUNCTION public.charges_a_valider_des_liens_du_cabinet()
  RETURNS TABLE (lien_uuid uuid, etablissement_uuid uuid, nombre bigint, pieces_sans_chiffres bigint)
  LANGUAGE sql STABLE SECURITY DEFINER SET search_path = pg_catalog, public, pg_temp AS $$
  SELECT l.uuid, e.uuid, count(*), count(*) FILTER (WHERE c.etat = 'piece_sans_chiffres')
    FROM public.liens_cabinet l
    JOIN public.charges c ON c.societe_id = l.societe_id AND c.etat IN ('a_valider', 'piece_sans_chiffres')
    LEFT JOIN public.etablissements e ON e.societe_id = c.societe_id AND e.id = c.etablissement_id
   WHERE l.cabinet_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint
     AND l.etat = 'actif' AND l.charges_accordees
     AND (c.etablissement_id IS NULL OR l.tous_etablissements
       OR EXISTS (SELECT 1 FROM public.etablissements_lien x WHERE x.societe_id = l.societe_id AND x.lien_id = l.id AND x.etablissement_id = c.etablissement_id))
   GROUP BY l.uuid, e.uuid
$$;
REVOKE EXECUTE ON FUNCTION public.charges_a_valider_des_liens_du_cabinet() FROM PUBLIC;
GRANT EXECUTE ON FUNCTION public.charges_a_valider_des_liens_du_cabinet() TO piliqi_app;
