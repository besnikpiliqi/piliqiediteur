"""Corrections de la relecture de etablissement/factures dans l'essai SQL (F02, F03, F04, F05, F06, F12).

Chaque remplacement porte sur un texte exact qui doit se trouver une seule fois.
Lancé par : python3 -I patch_sql.py <essai-factures.sql>
"""
import sys

chemin = sys.argv[1]
texte = open(chemin, encoding='utf-8').read()


def remplacer(avant, apres):
    global texte
    n = texte.count(avant)
    assert n == 1, f'{n} occurrence(s) de : {avant[:90]!r}'
    texte = texte.replace(avant, apres)


# En-tête
remplacer(
    "-- Partie 1 : les douze tables de la partie, plus deux tables proposées (points ouverts).\n",
    "-- Partie 1 : les douze tables de la partie, plus une table proposée (tickets_bordereau_detaxe, point ouvert) ;\n"
    "--            le compte des factures (totaux_factures_jour) est à societe/fonctions-et-options (point ouvert 1, option a) :\n"
    "--            il n'est plus créé ici, et aucun déclencheur de cette partie ne l'écrit.\n",
)

# Squelettes du cabinet (F02, F06)
remplacer(
    "GRANT SELECT ON societes, etablissements, users, clients, produits, services, devis, consultations_vies, clotures_caisse TO piliqi_app, piliqi_controle;\n",
    "GRANT SELECT ON societes, etablissements, users, clients, produits, services, devis, consultations_vies, clotures_caisse TO piliqi_app, piliqi_controle;\n"
    "\n"
    "-- Squelettes du cabinet (colonnes lues seulement) : lettres_mission (cabinet/mission), dossiers_cabinet (cabinet/dossiers),\n"
    "-- equipes_dossier (cabinet/membres-et-equipes), liens_cabinet, autorisations_cabinet, etablissements_cabinet\n"
    "-- (societe/cabinet-comptable). dossiers_cabinet.client_id : la fiche client du dossier dans son établissement de\n"
    "-- facturation (colonne à nommer par sa partie). Aucun droit de PILIQI : seules les fonctions de la base les lisent.\n"
    "CREATE TABLE lettres_mission (id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY, societe_id bigint NOT NULL REFERENCES societes (id) ON DELETE RESTRICT,\n"
    "  CONSTRAINT lettres_mission_societe_id_unique UNIQUE (societe_id, id));\n"
    "CREATE TABLE liens_cabinet (id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY, societe_id bigint NOT NULL REFERENCES societes (id) ON DELETE RESTRICT,\n"
    "  cabinet_id bigint REFERENCES societes (id) ON DELETE RESTRICT, etat text NOT NULL, tous_les_etablissements boolean NOT NULL DEFAULT true,\n"
    "  CONSTRAINT liens_cabinet_societe_id_unique UNIQUE (societe_id, id));\n"
    "CREATE TABLE autorisations_cabinet (societe_id bigint NOT NULL, lien_id bigint NOT NULL, autorisation text NOT NULL,\n"
    "  CONSTRAINT autorisations_cabinet_lien_fk FOREIGN KEY (societe_id, lien_id) REFERENCES liens_cabinet (societe_id, id) ON DELETE RESTRICT);\n"
    "CREATE TABLE etablissements_cabinet (societe_id bigint NOT NULL, lien_id bigint NOT NULL, etablissement_id bigint NOT NULL,\n"
    "  CONSTRAINT etablissements_cabinet_lien_fk FOREIGN KEY (societe_id, lien_id) REFERENCES liens_cabinet (societe_id, id) ON DELETE RESTRICT,\n"
    "  CONSTRAINT etablissements_cabinet_etablissement_fk FOREIGN KEY (societe_id, etablissement_id) REFERENCES etablissements (societe_id, id) ON DELETE RESTRICT);\n"
    "CREATE TABLE dossiers_cabinet (id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY, uuid uuid NOT NULL DEFAULT uuidv7(),\n"
    "  societe_id bigint NOT NULL REFERENCES societes (id) ON DELETE RESTRICT, lien_id bigint REFERENCES liens_cabinet (id) ON DELETE RESTRICT,\n"
    "  etablissement_facturation_id bigint NOT NULL, client_id bigint,\n"
    "  CONSTRAINT dossiers_cabinet_societe_id_unique UNIQUE (societe_id, id),\n"
    "  CONSTRAINT dossiers_cabinet_etablissement_fk FOREIGN KEY (societe_id, etablissement_facturation_id) REFERENCES etablissements (societe_id, id) ON DELETE RESTRICT,\n"
    "  CONSTRAINT dossiers_cabinet_client_fk FOREIGN KEY (etablissement_facturation_id, client_id) REFERENCES clients (etablissement_id, id) ON DELETE RESTRICT);\n"
    "CREATE TABLE equipes_dossier (societe_id bigint NOT NULL, dossier_id bigint NOT NULL, user_id bigint NOT NULL, role text NOT NULL,\n"
    "  CONSTRAINT equipes_dossier_dossier_fk FOREIGN KEY (societe_id, dossier_id) REFERENCES dossiers_cabinet (societe_id, id) ON DELETE RESTRICT,\n"
    "  CONSTRAINT equipes_dossier_user_fk FOREIGN KEY (societe_id, user_id) REFERENCES users (societe_id, id) ON DELETE RESTRICT);\n"
    "-- Leur partie leur donne la sécurité des lignes forcée et les politiques du rôle des migrations que lisent les fonctions\n"
    "-- de cette partie (tables-de-la-base.md:141) ; l'essai les pose ici, limitées au cabinet du contexte.\n"
    "ALTER TABLE liens_cabinet ENABLE ROW LEVEL SECURITY; ALTER TABLE liens_cabinet FORCE ROW LEVEL SECURITY;\n"
    "ALTER TABLE autorisations_cabinet ENABLE ROW LEVEL SECURITY; ALTER TABLE autorisations_cabinet FORCE ROW LEVEL SECURITY;\n"
    "ALTER TABLE etablissements_cabinet ENABLE ROW LEVEL SECURITY; ALTER TABLE etablissements_cabinet FORCE ROW LEVEL SECURITY;\n"
    "ALTER TABLE dossiers_cabinet ENABLE ROW LEVEL SECURITY; ALTER TABLE dossiers_cabinet FORCE ROW LEVEL SECURITY;\n"
    "ALTER TABLE equipes_dossier ENABLE ROW LEVEL SECURITY; ALTER TABLE equipes_dossier FORCE ROW LEVEL SECURITY;\n"
    "CREATE POLICY liens_cabinet_lecture_du_cabinet ON liens_cabinet AS PERMISSIVE FOR SELECT TO piliqi_migrations\n"
    "  USING (cabinet_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint);\n"
    "CREATE POLICY autorisations_cabinet_lecture_du_cabinet ON autorisations_cabinet AS PERMISSIVE FOR SELECT TO piliqi_migrations\n"
    "  USING (EXISTS (SELECT 1 FROM public.liens_cabinet l WHERE l.societe_id = autorisations_cabinet.societe_id AND l.id = autorisations_cabinet.lien_id));\n"
    "CREATE POLICY etablissements_cabinet_lecture_du_cabinet ON etablissements_cabinet AS PERMISSIVE FOR SELECT TO piliqi_migrations\n"
    "  USING (EXISTS (SELECT 1 FROM public.liens_cabinet l WHERE l.societe_id = etablissements_cabinet.societe_id AND l.id = etablissements_cabinet.lien_id));\n"
    "CREATE POLICY dossiers_cabinet_lecture_du_cabinet ON dossiers_cabinet AS PERMISSIVE FOR SELECT TO piliqi_migrations\n"
    "  USING (societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint);\n"
    "CREATE POLICY equipes_dossier_lecture_du_cabinet ON equipes_dossier AS PERMISSIVE FOR SELECT TO piliqi_migrations\n"
    "  USING (societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint);\n",
)

# Colonnes de factures (F03, F06)
remplacer(
    "  devis_accepte_le timestamptz,\n  facture_rectifiee_id bigint,\n",
    "  devis_accepte_le timestamptz,\n  lettre_mission_id bigint,\n  facture_rectifiee_id bigint,\n  facture_remplacee_id bigint,\n",
)
remplacer(
    "  CONSTRAINT factures_rectifiee_unique UNIQUE (etablissement_id, facture_rectifiee_id),\n",
    "  CONSTRAINT factures_rectifiee_unique UNIQUE (etablissement_id, facture_rectifiee_id),\n"
    "  CONSTRAINT factures_remplacee_unique UNIQUE (etablissement_id, facture_remplacee_id),\n",
)
remplacer(
    "  CONSTRAINT factures_rectifiee_fk FOREIGN KEY (etablissement_id, facture_rectifiee_id) REFERENCES factures (etablissement_id, id) ON DELETE RESTRICT,\n",
    "  CONSTRAINT factures_rectifiee_fk FOREIGN KEY (etablissement_id, facture_rectifiee_id) REFERENCES factures (etablissement_id, id) ON DELETE RESTRICT,\n"
    "  CONSTRAINT factures_remplacee_fk FOREIGN KEY (etablissement_id, facture_remplacee_id) REFERENCES factures (etablissement_id, id) ON DELETE RESTRICT,\n"
    "  CONSTRAINT factures_lettre_mission_fk FOREIGN KEY (societe_id, lettre_mission_id) REFERENCES lettres_mission (societe_id, id) ON DELETE RESTRICT,\n",
)
remplacer(
    "  CONSTRAINT factures_acompte_d_un_devis CHECK (nature_document NOT IN ('facture_acompte', 'recu_acompte') OR devis_id IS NOT NULL),\n",
    "  CONSTRAINT factures_acompte_d_un_devis_ou_d_une_lettre CHECK (nature_document NOT IN ('facture_acompte', 'recu_acompte') OR num_nonnulls(devis_id, lettre_mission_id) = 1),\n"
    "  CONSTRAINT factures_lettre_sur_un_acompte CHECK (lettre_mission_id IS NULL OR nature_document IN ('facture_acompte', 'recu_acompte')),\n",
)
remplacer(
    "  CONSTRAINT factures_rectifiee_autre CHECK (facture_rectifiee_id IS NULL OR facture_rectifiee_id <> id),\n",
    "  CONSTRAINT factures_rectifiee_autre CHECK (facture_rectifiee_id IS NULL OR facture_rectifiee_id <> id),\n"
    "  CONSTRAINT factures_remplacee_autre CHECK (facture_remplacee_id IS NULL OR facture_remplacee_id <> id),\n",
)

# Index de factures (F06, F12)
remplacer(
    "CREATE INDEX factures_devis_idx ON factures (etablissement_id, devis_id) WHERE devis_id IS NOT NULL;\n",
    "CREATE INDEX factures_devis_idx ON factures (etablissement_id, devis_id) WHERE devis_id IS NOT NULL;\n"
    "CREATE INDEX factures_lettre_mission_idx ON factures (etablissement_id, lettre_mission_id) WHERE lettre_mission_id IS NOT NULL;\n"
    "CREATE INDEX factures_lettre_mission_fk_idx ON factures (societe_id, lettre_mission_id) WHERE lettre_mission_id IS NOT NULL;\n"
    "CREATE INDEX factures_brouillons_idx ON factures (etablissement_id, created_at DESC, id DESC) WHERE statut = 'brouillon';\n"
    "CREATE INDEX factures_brouillons_vendeur_idx ON factures (etablissement_id, cree_par, created_at DESC, id DESC) WHERE statut = 'brouillon';\n",
)

# F04 : le compte des factures n'est plus créé ni écrit ici
debut = texte.index("-- ---------- totaux_factures_jour : TABLE PROPOSÉE")
fin = texte.index("CREATE TRIGGER factures_compter_emission AFTER INSERT OR UPDATE OF numero ON factures FOR EACH ROW EXECUTE FUNCTION factures_compter_emission();\n")
fin += len("CREATE TRIGGER factures_compter_emission AFTER INSERT OR UPDATE OF numero ON factures FOR EACH ROW EXECUTE FUNCTION factures_compter_emission();\n")
texte = texte[:debut] + (
    "-- ---------- Compte des factures ----------\n"
    "-- totaux_factures_jour est une table de societe/fonctions-et-options (point ouvert 1, option a) : l'émission appelle son\n"
    "-- action CompterFacture (nom proposé) dans sa transaction, sous le verrou de la série ; aucun déclencheur ici.\n"
) + texte[fin:]
debut = texte.index("-- Compte des factures : aucun droit de PILIQI ; écrit par le déclencheur SECURITY DEFINER")
fin = texte.index("GRANT SELECT ON totaux_factures_jour TO piliqi_controle;\n") + len("GRANT SELECT ON totaux_factures_jour TO piliqi_controle;\n")
texte = texte[:debut] + (
    "-- Lectures hors de l'établissement actif d'un cabinet lié (isolation-cabinets.md:23, :31) et onglet « Mission » (:40) :\n"
    "-- fonctions de la base (tables-de-la-base.md:137 à :140), avec les politiques du rôle des migrations limitées aux lignes\n"
    "-- que ces règles permettent (tables-de-la-base.md:141). Chaque fonction filtre elle-même ses lignes et ses colonnes.\n"
    "CREATE POLICY factures_lecture_cabinet_lie ON factures AS PERMISSIVE FOR SELECT TO piliqi_migrations\n"
    "  USING (numero IS NOT NULL AND EXISTS (SELECT 1 FROM public.liens_cabinet l WHERE l.societe_id = factures.societe_id\n"
    "         AND l.cabinet_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint AND l.etat = 'actif'));\n"
    "CREATE POLICY factures_lecture_honoraires_mission ON factures AS PERMISSIVE FOR SELECT TO piliqi_migrations\n"
    "  USING (numero IS NOT NULL AND societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint);\n"
    "CREATE POLICY lignes_facture_lecture_cabinet_lie ON lignes_facture AS PERMISSIVE FOR SELECT TO piliqi_migrations\n"
    "  USING (EXISTS (SELECT 1 FROM public.liens_cabinet l WHERE l.societe_id = lignes_facture.societe_id\n"
    "         AND l.cabinet_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint AND l.etat = 'actif'));\n"
    "\n"
    "-- « Ventes et achats » du dossier d'un client lié (isolation-cabinets.md:23) : lien actif du cabinet du contexte, case\n"
    "-- « factures » accordée, établissements que le lien ouvre, propriétaire ou rôle du dossier qui lit les pièces ;\n"
    "-- documents émis seulement, champs de la pièce seulement. La société de la pièce suit de sa clé composée\n"
    "-- (societe_id, etablissement_id) : la jointure par l'établissement suffit et garde l'index factures_jour_idx seul.\n"
    "CREATE FUNCTION public.factures_ventes_et_achats_du_cabinet(p_dossier uuid, p_debut date, p_fin date)\n"
    "RETURNS TABLE (uuid uuid, numero text, nature_document text, jour_emission date, client_nom text, total_ht bigint, total_tva bigint,\n"
    "               total_ttc bigint, net_a_payer bigint, restant_du bigint, statut text)\n"
    "LANGUAGE sql STABLE SECURITY DEFINER SET search_path = pg_catalog, public, pg_temp AS $f$\n"
    "  SELECT f.uuid, f.numero, f.nature_document, f.jour_emission, f.client_nom, f.total_ht, f.total_tva, f.total_ttc, f.net_a_payer, f.restant_du, f.statut\n"
    "  FROM public.dossiers_cabinet d\n"
    "  JOIN public.liens_cabinet l ON l.id = d.lien_id AND l.cabinet_id = d.societe_id AND l.etat = 'actif'\n"
    "  JOIN public.etablissements e ON e.societe_id = l.societe_id\n"
    "  JOIN public.factures f ON f.etablissement_id = e.id AND f.numero IS NOT NULL\n"
    "       AND f.jour_emission >= p_debut AND f.jour_emission <= p_fin\n"
    "  WHERE d.uuid = p_dossier AND d.societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint\n"
    "    AND (l.tous_les_etablissements OR EXISTS (SELECT 1 FROM public.etablissements_cabinet c WHERE c.societe_id = l.societe_id AND c.lien_id = l.id AND c.etablissement_id = e.id))\n"
    "    AND EXISTS (SELECT 1 FROM public.autorisations_cabinet a WHERE a.societe_id = l.societe_id AND a.lien_id = l.id AND a.autorisation = 'factures')\n"
    "    AND (EXISTS (SELECT 1 FROM public.users u WHERE u.societe_id = d.societe_id AND u.id = NULLIF(current_setting('piliqi.user_id', true), '')::bigint AND u.role_societe = 'proprietaire')\n"
    "         OR EXISTS (SELECT 1 FROM public.equipes_dossier q WHERE q.societe_id = d.societe_id AND q.dossier_id = d.id\n"
    "                    AND q.user_id = NULLIF(current_setting('piliqi.user_id', true), '')::bigint\n"
    "                    AND q.role IN ('signataire', 'chef_de_mission', 'collaborateur_comptable', 'assistant', 'consultation')))\n"
    "$f$;\n"
    "\n"
    "-- « Tenue par mon cabinet » (isolation-cabinets.md:31) : les mêmes pièces, pour les seuls rôles comptables du dossier.\n"
    "CREATE FUNCTION public.factures_tenue_par_mon_cabinet(p_dossier uuid, p_debut date, p_fin date)\n"
    "RETURNS TABLE (uuid uuid, numero text, nature_document text, jour_emission date, client_nom text, total_ht bigint, total_tva bigint,\n"
    "               total_ttc bigint, net_a_payer bigint, restant_du bigint, statut text)\n"
    "LANGUAGE sql STABLE SECURITY DEFINER SET search_path = pg_catalog, public, pg_temp AS $f$\n"
    "  SELECT f.uuid, f.numero, f.nature_document, f.jour_emission, f.client_nom, f.total_ht, f.total_tva, f.total_ttc, f.net_a_payer, f.restant_du, f.statut\n"
    "  FROM public.dossiers_cabinet d\n"
    "  JOIN public.liens_cabinet l ON l.id = d.lien_id AND l.cabinet_id = d.societe_id AND l.etat = 'actif'\n"
    "  JOIN public.etablissements e ON e.societe_id = l.societe_id\n"
    "  JOIN public.factures f ON f.etablissement_id = e.id AND f.numero IS NOT NULL\n"
    "       AND f.jour_emission >= p_debut AND f.jour_emission <= p_fin\n"
    "  WHERE d.uuid = p_dossier AND d.societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint\n"
    "    AND (l.tous_les_etablissements OR EXISTS (SELECT 1 FROM public.etablissements_cabinet c WHERE c.societe_id = l.societe_id AND c.lien_id = l.id AND c.etablissement_id = e.id))\n"
    "    AND EXISTS (SELECT 1 FROM public.autorisations_cabinet a WHERE a.societe_id = l.societe_id AND a.lien_id = l.id AND a.autorisation = 'factures')\n"
    "    AND EXISTS (SELECT 1 FROM public.equipes_dossier q WHERE q.societe_id = d.societe_id AND q.dossier_id = d.id\n"
    "                AND q.user_id = NULLIF(current_setting('piliqi.user_id', true), '')::bigint\n"
    "                AND q.role IN ('signataire', 'chef_de_mission', 'collaborateur_comptable'))\n"
    "$f$;\n"
    "\n"
    "-- Lignes d'une pièce émise, pour ces deux écrans (isolation-cabinets.md:23, :31).\n"
    "CREATE FUNCTION public.lignes_facture_ventes_et_achats_du_cabinet(p_dossier uuid, p_facture uuid)\n"
    "RETURNS TABLE (ordre integer, reference text, description text, quantite integer, taux_tva smallint, montant_ht bigint, montant_tva bigint, montant_ttc bigint)\n"
    "LANGUAGE sql STABLE SECURITY DEFINER SET search_path = pg_catalog, public, pg_temp AS $f$\n"
    "  SELECT lf.ordre::integer, lf.reference, lf.description, lf.quantite, lf.taux_tva, lf.montant_ht, lf.montant_tva, lf.montant_ttc\n"
    "  FROM public.dossiers_cabinet d\n"
    "  JOIN public.liens_cabinet l ON l.id = d.lien_id AND l.cabinet_id = d.societe_id AND l.etat = 'actif'\n"
    "  JOIN public.etablissements e ON e.societe_id = l.societe_id\n"
    "  JOIN public.factures f ON f.etablissement_id = e.id AND f.uuid = p_facture AND f.numero IS NOT NULL\n"
    "  JOIN public.lignes_facture lf ON lf.etablissement_id = f.etablissement_id AND lf.facture_id = f.id\n"
    "  WHERE d.uuid = p_dossier AND d.societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint\n"
    "    AND (l.tous_les_etablissements OR EXISTS (SELECT 1 FROM public.etablissements_cabinet c WHERE c.societe_id = l.societe_id AND c.lien_id = l.id AND c.etablissement_id = e.id))\n"
    "    AND EXISTS (SELECT 1 FROM public.autorisations_cabinet a WHERE a.societe_id = l.societe_id AND a.lien_id = l.id AND a.autorisation = 'factures')\n"
    "    AND (EXISTS (SELECT 1 FROM public.users u WHERE u.societe_id = d.societe_id AND u.id = NULLIF(current_setting('piliqi.user_id', true), '')::bigint AND u.role_societe = 'proprietaire')\n"
    "         OR EXISTS (SELECT 1 FROM public.equipes_dossier q WHERE q.societe_id = d.societe_id AND q.dossier_id = d.id\n"
    "                    AND q.user_id = NULLIF(current_setting('piliqi.user_id', true), '')::bigint\n"
    "                    AND q.role IN ('signataire', 'chef_de_mission', 'collaborateur_comptable', 'assistant', 'consultation')))\n"
    "  ORDER BY lf.ordre\n"
    "$f$;\n"
    "\n"
    "-- Onglet « Mission » (isolation-cabinets.md:40) : factures d'honoraires de ce client dans l'établissement de facturation\n"
    "-- du dossier, société du contexte (le cabinet), pour le propriétaire, le signataire et le chef de mission ; sur\n"
    "-- factures_client_idx ; aucun autre document de cet établissement. Le retard se calcule à la lecture.\n"
    "CREATE FUNCTION public.factures_honoraires_de_la_mission(p_dossier uuid)\n"
    "RETURNS TABLE (uuid uuid, numero text, jour_emission date, total_ttc bigint, restant_du bigint, date_echeance date)\n"
    "LANGUAGE sql STABLE SECURITY DEFINER SET search_path = pg_catalog, public, pg_temp AS $f$\n"
    "  SELECT f.uuid, f.numero, f.jour_emission, f.total_ttc, f.restant_du, f.date_echeance\n"
    "  FROM public.dossiers_cabinet d\n"
    "  JOIN public.factures f ON f.etablissement_id = d.etablissement_facturation_id\n"
    "       AND f.client_id = d.client_id AND f.numero IS NOT NULL\n"
    "  WHERE d.uuid = p_dossier AND d.societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint\n"
    "    AND (EXISTS (SELECT 1 FROM public.users u WHERE u.societe_id = d.societe_id AND u.id = NULLIF(current_setting('piliqi.user_id', true), '')::bigint AND u.role_societe = 'proprietaire')\n"
    "         OR EXISTS (SELECT 1 FROM public.equipes_dossier q WHERE q.societe_id = d.societe_id AND q.dossier_id = d.id\n"
    "                    AND q.user_id = NULLIF(current_setting('piliqi.user_id', true), '')::bigint\n"
    "                    AND q.role IN ('signataire', 'chef_de_mission')))\n"
    "  ORDER BY f.date_emission DESC, f.id DESC\n"
    "$f$;\n"
    "REVOKE ALL ON FUNCTION public.factures_ventes_et_achats_du_cabinet(uuid, date, date), public.factures_tenue_par_mon_cabinet(uuid, date, date),\n"
    "  public.lignes_facture_ventes_et_achats_du_cabinet(uuid, uuid), public.factures_honoraires_de_la_mission(uuid) FROM PUBLIC;\n"
    "GRANT EXECUTE ON FUNCTION public.factures_ventes_et_achats_du_cabinet(uuid, date, date), public.factures_tenue_par_mon_cabinet(uuid, date, date),\n"
    "  public.lignes_facture_ventes_et_achats_du_cabinet(uuid, uuid), public.factures_honoraires_de_la_mission(uuid) TO piliqi_app;\n"
    "\n"
    "-- Recherche « contient » par nom (tables-de-la-base.md:106) : fonction de la base sur l'index par trigrammes.\n"
    "-- Politique du rôle des migrations USING (true) : option (a) du point ouvert 14 (conflit entre :106 et :141 ; limitée à\n"
    "-- l'établissement du contexte, elle empêche l'index, LIKE n'étant pas étanche). Les politiques permissives d'un même\n"
    "-- rôle s'additionnent : chaque fonction de ce rôle sur factures filtre donc elle-même société, lien et colonnes.\n"
    "CREATE POLICY factures_recherche_par_nom ON factures AS PERMISSIVE FOR SELECT TO piliqi_migrations USING (true);\n"
    "CREATE FUNCTION public.factures_chercher_par_nom(p_texte text) RETURNS SETOF bigint\n"
    "LANGUAGE sql STABLE SECURITY DEFINER SET search_path = pg_catalog, public, pg_temp AS $f$\n"
    "  WITH m AS MATERIALIZED (\n"
    "    SELECT f.id FROM public.factures f\n"
    "    WHERE f.etablissement_id = NULLIF(current_setting('piliqi.etablissement_id', true), '')::bigint\n"
    "      AND char_length(p_texte) >= 3\n"
    "      AND f.client_nom_recherche LIKE '%' || replace(replace(replace(public.sans_casse_ni_accents(p_texte), '\\', '\\\\'), '%', '\\%'), '_', '\\_') || '%'\n"
    "  ) SELECT id FROM m\n"
    "$f$;\n"
    "REVOKE ALL ON FUNCTION public.factures_chercher_par_nom(text) FROM PUBLIC;\n"
    "GRANT EXECUTE ON FUNCTION public.factures_chercher_par_nom(text) TO piliqi_app;\n"
) + texte[fin:]

# Essais du compte des factures : remplacés (la table est à societe/fonctions-et-options)
remplacer(
    "\\echo '--- Compte des factures : écrit à l''émission, jamais lisible par PILIQI ---'\n"
    "SELECT essai.refus($$SELECT nombre FROM totaux_factures_jour$$, 'lecture du compte des factures par PILIQI');\n"
    "SELECT essai.refus($$INSERT INTO totaux_factures_jour (societe_id, etablissement_id, jour, nombre) VALUES (1, 1, '2026-12-22', 0)$$, 'écriture directe du compte par PILIQI');\n"
    "SELECT essai.refus($$SELECT * FROM statistiques_documents_par_jour('2026-01-01', '2026-12-31')$$, 'statistiques de l''éditeur appelées par PILIQI');\n"
    "RESET ROLE;\n"
    "SELECT essai.egal((SELECT sum(nombre) FROM totaux_factures_jour WHERE societe_id = 1 AND etablissement_id = 1), 1, 'une facture FAC comptée, le ticket non compté');\n",
    "\\echo '--- Compte des factures : table de societe/fonctions-et-options, aucun déclencheur de cette partie ---'\n"
    "SELECT essai.egal((SELECT count(*) FROM pg_trigger WHERE tgrelid = 'public.factures'::regclass AND NOT tgisinternal AND tgname LIKE '%compt%'), 0, 'aucun déclencheur de factures n''écrit le compte des factures');\n"
    "SELECT essai.egal((SELECT count(*) FROM pg_class WHERE relname = 'totaux_factures_jour'), 0, 'totaux_factures_jour n''est pas créée par cette partie');\n"
    "SELECT essai.refus($$SELECT * FROM statistiques_documents_par_jour('2026-01-01', '2026-12-31')$$, 'statistiques de l''éditeur appelées par PILIQI');\n"
    "RESET ROLE;\n",
)

# Essais de F03, F06 et F02, avant app:verifier-isolation
remplacer(
    "\\echo '--- app:verifier-isolation : chaque requête des fiches rend 0 ligne (rôle du contrôle) ---'\n",
    open(sys.argv[2], encoding='utf-8').read()
    + "\\echo '--- app:verifier-isolation : chaque requête des fiches rend 0 ligne (rôle du contrôle) ---'\n",
)

# app:verifier-isolation
remplacer(
    "GRANT SELECT ON etablissements, users, clients, produits, services, devis, consultations_vies, clotures_caisse TO piliqi_controle;\n",
    "GRANT SELECT ON etablissements, users, clients, produits, services, devis, consultations_vies, clotures_caisse, lettres_mission TO piliqi_controle;\n",
)
remplacer(
    "'annulations_bordereau_detaxe', 'visas_detaxe', 'totaux_ventes_jour', 'totaux_ventes_taux_jour', 'totaux_produits_jour', 'totaux_clients_jour', 'totaux_factures_jour'] LOOP\n",
    "'annulations_bordereau_detaxe', 'visas_detaxe', 'totaux_ventes_jour', 'totaux_ventes_taux_jour', 'totaux_produits_jour', 'totaux_clients_jour'] LOOP\n",
)
remplacer(
    "  IF has_table_privilege('piliqi_app', 'totaux_factures_jour', 'SELECT') OR has_table_privilege('piliqi_app', 'totaux_factures_jour', 'INSERT') THEN\n"
    "    RAISE EXCEPTION 'verifier-isolation : PILIQI a un droit sur le compte des factures';\n"
    "  END IF;\n",
    "",
)
remplacer(
    "  + (SELECT count(*) FROM factures f JOIN factures o ON o.id = f.facture_rectifiee_id WHERE o.etablissement_id <> f.etablissement_id)\n",
    "  + (SELECT count(*) FROM factures f JOIN factures o ON o.id = f.facture_rectifiee_id WHERE o.etablissement_id <> f.etablissement_id)\n"
    "  + (SELECT count(*) FROM factures f JOIN factures o ON o.id = f.facture_remplacee_id WHERE o.etablissement_id <> f.etablissement_id)\n"
    "  + (SELECT count(*) FROM factures f JOIN lettres_mission m ON m.id = f.lettre_mission_id WHERE m.societe_id <> f.societe_id)\n",
)
remplacer(
    "  + (SELECT count(*) FROM totaux_clients_jour t JOIN clients c ON c.id = t.client_id WHERE c.etablissement_id <> t.etablissement_id), 0, 'verifier : tables de totaux');\n",
    "  + (SELECT count(*) FROM totaux_clients_jour t JOIN clients c ON c.id = t.client_id WHERE c.etablissement_id <> t.etablissement_id), 0, 'verifier : tables de totaux');\n"
    "SELECT essai.egal((SELECT count(*) FROM pg_proc p CROSS JOIN LATERAL aclexplode(coalesce(p.proacl, acldefault('f', p.proowner))) a\n"
    "  WHERE p.proowner = 'piliqi_migrations'::regrole AND a.grantee = 0 AND a.privilege_type = 'EXECUTE'), 0, 'verifier : aucune fonction du rôle des migrations exécutable par PUBLIC');\n"
    "SELECT essai.egal((SELECT count(*) FROM (SELECT conname AS n FROM pg_constraint WHERE connamespace = 'public'::regnamespace\n"
    "  UNION ALL SELECT relname FROM pg_class WHERE relnamespace = 'public'::regnamespace UNION ALL SELECT proname FROM pg_proc WHERE pronamespace = 'public'::regnamespace\n"
    "  UNION ALL SELECT polname FROM pg_policy UNION ALL SELECT tgname FROM pg_trigger WHERE NOT tgisinternal) x WHERE octet_length(x.n) >= 63), 0, 'verifier : aucun nom de 63 octets ou plus (tronqué)');\n",
)

# Plans (F05, F12, F02)
remplacer(
    "EXPLAIN (COSTS OFF) SELECT taux_tva, sum(base_ht), sum(tva) FROM totaux_ventes_taux_jour WHERE etablissement_id = 1 AND jour BETWEEN '2026-12-01' AND '2026-12-31' GROUP BY taux_tva;\n"
    "RESET ROLE;\n",
    "EXPLAIN (COSTS OFF) SELECT taux_tva, sum(base_ht), sum(tva) FROM totaux_ventes_taux_jour WHERE etablissement_id = 1 AND jour BETWEEN '2026-12-01' AND '2026-12-31' GROUP BY taux_tva;\n"
    "\\echo 'Brouillons (« À émettre », tuile « À émettre », filtre Statut « Brouillon ») : index partiels des seuls brouillons.'\n"
    "EXPLAIN (COSTS OFF) SELECT id FROM factures WHERE etablissement_id = 1 AND statut = 'brouillon' ORDER BY created_at DESC, id DESC LIMIT 25;\n"
    "EXPLAIN (COSTS OFF) SELECT id FROM factures WHERE etablissement_id = 1 AND cree_par = 1 AND statut = 'brouillon' ORDER BY created_at DESC, id DESC LIMIT 25;\n"
    "RESET ROLE;\n"
    "\\echo '--- Recherche « contient » par nom (tables-de-la-base.md:106) : fonction de la base, index par trigrammes ---'\n"
    "SELECT count(*) AS attendu_2999 FROM factures WHERE etablissement_id = 1 AND client_nom_recherche LIKE '%client 2999%' \\gset\n"
    "SELECT count(*) AS attendu_b FROM factures WHERE etablissement_id = 3 AND client_nom_recherche LIKE '%client b 1234%' \\gset\n"
    "SELECT essai.egal((:attendu_2999 >= 2 AND :attendu_b >= 2)::int, 1, 'contrôle des données de la recherche');\n"
    "LOAD 'auto_explain';\n"
    "SET auto_explain.log_min_duration = 0; SET auto_explain.log_nested_statements = on; SET auto_explain.log_analyze = off;\n"
    "SET client_min_messages = log;\n"
    "SET ROLE piliqi_app;\n"
    "SET enable_seqscan = off;\n"
    "\\echo 'Plan attendu dans le journal ci-dessous : Bitmap Index Scan on factures_recherche_trgm_idx, dans la CTE matérialisée.'\n"
    "SELECT essai.egal((SELECT count(*) FROM factures_chercher_par_nom('Client 29999')), 1, 'recherche « contient » dans A');\n"
    "RESET enable_seqscan;\n"
    "SET client_min_messages = notice;\n"
    "SELECT essai.egal((SELECT count(*) FROM factures_chercher_par_nom('lient 2999')), :attendu_2999, 'milieu du nom (« lient 2999 ») : toutes les factures de A qui le contiennent');\n"
    "SELECT essai.egal((SELECT count(*) FROM factures WHERE id IN (SELECT factures_chercher_par_nom('lient 2999'))), :attendu_2999, 'id rendus relus sous la sécurité des lignes');\n"
    "SELECT essai.egal((SELECT count(*) FROM factures_chercher_par_nom('Cl')), 0, 'moins de 3 caractères : aucune ligne (début du nom par factures_tri_client_idx)');\n"
    "SELECT essai.egal((SELECT count(*) FROM factures_chercher_par_nom('C_ient 29999')), 0, '« _ » cherché tel quel (échappé)');\n"
    "SELECT essai.egal((SELECT count(*) FROM factures_chercher_par_nom('%%%')), 0, '« % » cherché tel quel (échappé)');\n"
    "SELECT essai.egal((SELECT count(*) FROM factures_chercher_par_nom('Client B 1234')), 0, 'contexte A : aucune facture de B');\n"
    "SELECT set_config('piliqi.societe_id', '2', false), set_config('piliqi.etablissement_id', '3', false),\n"
    "       set_config('piliqi.etablissements_lisibles', '3', false), set_config('piliqi.etablissements_ecriture', '3', false);\n"
    "SELECT essai.egal((SELECT count(*) FROM factures_chercher_par_nom('Client B 1234')), :attendu_b, 'contexte B : ses factures seulement');\n"
    "SELECT essai.egal((SELECT count(*) FROM factures_chercher_par_nom('Client 29999')), 0, 'contexte B : aucune facture de A');\n"
    "SELECT set_config('piliqi.etablissement_id', '', false);\n"
    "SELECT essai.egal((SELECT count(*) FROM factures_chercher_par_nom('Client B 1234')), 0, 'sans établissement dans le contexte : aucune ligne');\n"
    "RESET ROLE;\n"
    "\\echo '--- Volume réaliste : 100 000 tickets émis sur deux ans dans A, 20 000 honoraires d''un autre client dans le cabinet ---'\n"
    "-- Données de volume posées par le superutilisateur sans la garde de l'instant d'émission (elle ne vaut que pour un geste).\n"
    "ALTER TABLE factures DISABLE TRIGGER factures_garde_emission;\n"
    "INSERT INTO factures (societe_id, etablissement_id, nature_document, type_client, cree_par, cree_par_nom, numero, statut, date_emission, jour_emission,\n"
    "  categorie_operation, emetteur_denomination, emetteur_siren, etablissement_siret)\n"
    "SELECT 1, 1, 'ticket', 'particulier', 1, 'Vendeur A', 'TK-MTR-2024-' || lpad(g::text, 6, '0'), 'payee', now() - make_interval(days => 2 + g % 730),\n"
    "  ((now() - make_interval(days => 2 + g % 730)) AT TIME ZONE 'Europe/Paris')::date, 'livraison_de_biens', 'Société A', '123456789', '12345678900011'\n"
    "FROM generate_series(1, 100000) g;\n"
    "INSERT INTO factures (societe_id, etablissement_id, nature_document, type_client, client_id, cree_par, cree_par_nom, client_nom, client_adresse, client_code_postal, client_ville,\n"
    "  numero, statut, date_emission, jour_emission, date_echeance, categorie_operation, emetteur_denomination, emetteur_siren, etablissement_siret)\n"
    "SELECT :cab, :etab_cab, 'facture', 'professionnel', :client_autre, :u_prop, 'Propriétaire du cabinet', 'Autre client', '9 rue des Essais', '69009', 'Lyon',\n"
    "  'FAC-CAB-2024-' || lpad(g::text, 6, '0'), 'payee', now() - make_interval(days => 2 + g % 730), ((now() - make_interval(days => 2 + g % 730)) AT TIME ZONE 'Europe/Paris')::date,\n"
    "  ((now() - make_interval(days => 2 + g % 730)) AT TIME ZONE 'Europe/Paris')::date + 30, 'prestation_de_services', 'Cabinet C', '987654321', '98765432100011'\n"
    "FROM generate_series(1, 20000) g;\n"
    "ALTER TABLE factures ENABLE TRIGGER factures_garde_emission;\n"
    "ANALYZE factures;\n"
    "SELECT count(*) AS emises_a_du_au FROM factures WHERE etablissement_id = 1 AND numero IS NOT NULL AND jour_emission BETWEEN :'du' AND :'au' \\gset\n"
    "SET ROLE piliqi_app;\n"
    "SELECT set_config('piliqi.societe_id', '1', false), set_config('piliqi.etablissement_id', '1', false),\n"
    "       set_config('piliqi.etablissements_lisibles', '1', false), set_config('piliqi.etablissements_ecriture', '1', false);\n"
    "\\echo 'Compteurs des brouillons (tuile « À émettre », filtre « Brouillon ») : index partiels des seuls brouillons.'\n"
    "EXPLAIN (COSTS OFF) SELECT count(*) FROM factures WHERE etablissement_id = 1 AND statut = 'brouillon';\n"
    "EXPLAIN (COSTS OFF) SELECT count(*) FROM factures WHERE etablissement_id = 1 AND cree_par = 1 AND statut = 'brouillon';\n"
    "\\echo 'Plans des fonctions des cabinets (journal) : factures_jour_idx pour les pièces, factures_client_idx pour les honoraires.'\n"
    "SET client_min_messages = log;\n"
    "SELECT set_config('piliqi.societe_id', :'cab', false), set_config('piliqi.etablissement_id', :'etab_cab', false),\n"
    "       set_config('piliqi.etablissements_lisibles', :'etab_cab', false), set_config('piliqi.etablissements_ecriture', :'etab_cab', false), set_config('piliqi.user_id', :'u_chef', false);\n"
    "SELECT essai.egal((SELECT count(*) FROM factures_ventes_et_achats_du_cabinet(:'dossier', :'du', :'au')), :emises_a_du_au, 'plan : pièces d''un client lié sur trois jours, parmi 100 000');\n"
    "SELECT set_config('piliqi.user_id', :'u_prop', false);\n"
    "SELECT essai.egal((SELECT count(*) FROM factures_honoraires_de_la_mission(:'dossier')), 1, 'plan : honoraires de la mission, parmi 20 000 d''un autre client');\n"
    "RESET ROLE;\n"
    "SET client_min_messages = notice;\n",
)

open(chemin, 'w', encoding='utf-8').write(texte)
print('essai corrigé :', chemin)
