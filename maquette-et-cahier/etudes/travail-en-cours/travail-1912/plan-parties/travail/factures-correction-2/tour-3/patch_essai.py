# Corrections du tour 3 de l'essai SQL de etablissement/factures (client comptoir, période, plans).
import sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()

def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count:
        raise SystemExit(f'attendu {count} occurrence(s), trouvé {n} : {old[:120]!r}')
    s = s.replace(old, new)

# 1. Propriétaire des fonctions communes
rep("-- Fonctions communes (squelettes : elles appartiennent à commun/tables-de-la-base et commun/heures-et-fuseaux)",
    "-- Fonctions communes (squelettes : elles appartiennent à commun/tables-de-la-base, registre des noms partagés)")

# 2. Squelette des clients : client comptoir (cahier/2, clients.md : est_comptoir, unique (etablissement_id, est_comptoir))
rep("CREATE TABLE clients (id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY, etablissement_id bigint NOT NULL REFERENCES etablissements (id) ON DELETE RESTRICT, CONSTRAINT clients_etablissement_id_unique UNIQUE (etablissement_id, id));",
    "-- clients (etablissement/clients) : est_comptoir comme cahier/2 (vrai pour la fiche du client comptoir, nul sinon), une par établissement.\n"
    "CREATE TABLE clients (id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY, etablissement_id bigint NOT NULL REFERENCES etablissements (id) ON DELETE RESTRICT,\n"
    "  est_comptoir boolean, CONSTRAINT clients_etablissement_id_unique UNIQUE (etablissement_id, id), CONSTRAINT clients_comptoir_unique UNIQUE (etablissement_id, est_comptoir));")

# 3. Date d'acceptation du devis : date (fiche et cahier/2)
rep("  devis_accepte_le timestamptz,\n", "  devis_accepte_le date,\n")

# 4. Période de l'opération : premier jour strictement avant la date de la prestation (cahier/2 ; documents-de-vente.md:40)
rep("CONSTRAINT factures_periode_de_l_operation CHECK (date_operation_debut IS NULL OR (date_operation_fin IS NOT NULL AND date_operation_debut <= date_operation_fin)),",
    "CONSTRAINT factures_periode_de_l_operation CHECK (date_operation_debut IS NULL OR (date_operation_fin IS NOT NULL AND date_operation_debut < date_operation_fin)),")

# 5. Client : une fiche toujours (client comptoir compris), sauf la vente sans fiche nominative ; nom copié à l'émission
rep("  CONSTRAINT factures_client_d_une_facture CHECK (numero IS NULL OR nature_document = 'ticket' OR sans_fiche_nominative OR (client_id IS NOT NULL AND client_nom IS NOT NULL)),\n",
    "  CONSTRAINT factures_client_requis CHECK (sans_fiche_nominative OR client_id IS NOT NULL),\n"
    "  CONSTRAINT factures_client_d_une_facture CHECK (numero IS NULL OR sans_fiche_nominative OR client_nom IS NOT NULL),\n")

# 6. Garde d'émission : la fiche anonyme du client comptoir reste permise avec des soins
rep("    IF NOT NEW.sans_fiche_nominative AND NEW.type_client = 'particulier' AND NEW.client_id IS NOT NULL\n",
    "    -- la fiche d'un client particulier, jamais celle, anonyme, du client comptoir (donnees-personnelles.md:46, catalogue.md:61)\n"
    "    IF NOT NEW.sans_fiche_nominative AND NEW.type_client = 'particulier'\n"
    "        AND EXISTS (SELECT 1 FROM clients c WHERE c.etablissement_id = NEW.etablissement_id AND c.id = NEW.client_id AND c.est_comptoir IS NOT TRUE)\n")

# 7. Honoraires de la mission : établissement et fiche du dossier en sous-requêtes scalaires, l'index rend l'ordre
old_h = s[s.index("CREATE FUNCTION public.factures_honoraires_de_la_mission(p_dossier uuid)"):]
old_h = old_h[:old_h.index("$f$;\n") + 5]
new_h = """CREATE FUNCTION public.factures_honoraires_de_la_mission(p_dossier uuid, p_apres uuid DEFAULT NULL)
RETURNS TABLE (uuid uuid, numero text, jour_emission date, total_ttc bigint, restant_du bigint, date_echeance date)
LANGUAGE sql STABLE SECURITY DEFINER SET search_path = pg_catalog, public, pg_temp AS $f$
  WITH d AS MATERIALIZED (
    SELECT d.etablissement_facturation_id, d.client_id FROM public.dossiers_cabinet d
    WHERE d.uuid = p_dossier AND d.societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint
      AND (EXISTS (SELECT 1 FROM public.users u WHERE u.societe_id = d.societe_id AND u.id = NULLIF(current_setting('piliqi.user_id', true), '')::bigint AND u.role_societe = 'proprietaire')
           OR EXISTS (SELECT 1 FROM public.equipes_dossier q WHERE q.societe_id = d.societe_id AND q.dossier_id = d.id
                      AND q.user_id = NULLIF(current_setting('piliqi.user_id', true), '')::bigint
                      AND q.role IN ('signataire', 'chef_de_mission')))
  ), c AS MATERIALIZED (
    SELECT coalesce(max(f.date_emission), 'infinity'::timestamptz) AS date_emission, coalesce(max(f.id), 9223372036854775807) AS id
    FROM public.factures f
    WHERE p_apres IS NOT NULL AND f.etablissement_id = (SELECT d.etablissement_facturation_id FROM d) AND f.uuid = p_apres
      AND f.client_id = (SELECT d.client_id FROM d) AND f.numero IS NOT NULL
  )
  SELECT f.uuid, f.numero, f.jour_emission, f.total_ttc, f.restant_du, f.date_echeance
  FROM public.factures f
  WHERE f.etablissement_id = (SELECT d.etablissement_facturation_id FROM d)
    AND f.client_id = (SELECT d.client_id FROM d)
    AND f.numero IS NOT NULL
    AND (f.date_emission, f.id) < ((SELECT c.date_emission FROM c), (SELECT c.id FROM c))
  ORDER BY f.date_emission DESC NULLS FIRST, f.id DESC
  LIMIT 25
$f$;
"""
rep(old_h, new_h)
rep("-- du dossier, société du contexte (le cabinet), pour le propriétaire, le signataire et le chef de mission ; sur\n-- factures_client_idx ; aucun autre document de cet établissement. Le retard se calcule à la lecture.",
    "-- du dossier, société du contexte (le cabinet), pour le propriétaire, le signataire et le chef de mission ; sur\n-- factures_client_idx, établissement et fiche du dossier lus une fois (sous-requêtes scalaires) : l'index rend l'ordre,\n-- sans tri, par pages de 25 après la facture d'uuid p_apres (jamais un id) ; aucun autre document de cet établissement.\n-- Le retard se calcule à la lecture.")
rep("public.factures_honoraires_de_la_mission(uuid) FROM PUBLIC;", "public.factures_honoraires_de_la_mission(uuid, uuid) FROM PUBLIC;")
rep("public.factures_honoraires_de_la_mission(uuid) TO piliqi_app;", "public.factures_honoraires_de_la_mission(uuid, uuid) TO piliqi_app;")
# Dossier du client aux 20 000 honoraires (pages)
rep("RETURNING uuid AS dossier, id AS dossier_id \\gset\n",
    "RETURNING uuid AS dossier, id AS dossier_id \\gset\n"
    "INSERT INTO dossiers_cabinet (societe_id, lien_id, etablissement_facturation_id, client_id) VALUES (:cab, NULL, :etab_cab, :client_autre) RETURNING uuid AS dossier_autre \\gset\n")

# 8. refus_motif défini avec les autres outils, et outil des plans qui refuse aussi tout parcours entier
bloc = s[s.index("\\echo '--- Outil d''essai : refus pour la raison attendue"):]
bloc = bloc[:bloc.index("GRANT EXECUTE ON FUNCTION essai.refus_motif(text, text, text) TO PUBLIC;\n") + len("GRANT EXECUTE ON FUNCTION essai.refus_motif(text, text, text) TO PUBLIC;\n")]
rep(bloc + "\n", "")
outil = bloc.replace("\\echo '--- Outil d''essai : refus pour la raison attendue (nom de la contrainte ou texte du message) ---'\n",
                     "-- Outil d'essai : refus pour la raison attendue (nom de la contrainte ou texte du message).\n")
outil += """-- Outil d'essai : plan qui lit chacun des index nommés, sans tri en mémoire ni parcours entier d'une table.
CREATE FUNCTION essai.plan_sans_parcours(p_sql text, p_index text[], p_nom text) RETURNS void LANGUAGE plpgsql AS $$
DECLARE l text; v text := ''; i text;
BEGIN
  FOR l IN EXECUTE 'EXPLAIN (COSTS OFF) ' || p_sql LOOP v := v || l || E'\\n'; END LOOP;
  FOREACH i IN ARRAY p_index LOOP
    IF position(i IN v) = 0 THEN RAISE EXCEPTION 'ÉCHEC DE L''ESSAI [%] : % absent du plan :%', p_nom, i, E'\\n' || v; END IF;
  END LOOP;
  IF v ~ '(^|\\n)\\s*(->\\s+)?(Incremental )?Sort(\\n|$)' OR position('Seq Scan' IN v) > 0 THEN
    RAISE EXCEPTION 'ÉCHEC DE L''ESSAI [%] : tri ou parcours entier :%', p_nom, E'\\n' || v;
  END IF;
  RAISE NOTICE 'OK [%] : % sans tri ni parcours entier', p_nom, array_to_string(p_index, ', ');
END $$;
"""
rep("GRANT EXECUTE ON ALL FUNCTIONS IN SCHEMA essai TO PUBLIC;\n", outil + "GRANT EXECUTE ON ALL FUNCTIONS IN SCHEMA essai TO PUBLIC;\n")

# 9. Fiches du client comptoir de chaque établissement
rep("INSERT INTO clients (etablissement_id) VALUES (1), (2), (3);   -- client 1 dans A, 2 dans A2, 3 dans B\n",
    "INSERT INTO clients (etablissement_id) VALUES (1), (2), (3);   -- client 1 dans A, 2 dans A2, 3 dans B\n"
    "INSERT INTO clients (etablissement_id, est_comptoir) VALUES (1, true), (2, true), (3, true);   -- clients comptoir : 4 dans A, 5 dans A2, 6 dans B\n"
    "SELECT essai.egal((SELECT count(*) FROM clients WHERE est_comptoir AND id = etablissement_id + 3), 3, 'fiches du client comptoir 4, 5 et 6 de A, A2 et B');\n")

# 10. Brouillon de ticket et ticket émis : fiche du client comptoir ; refus d'un ticket sans fiche et d'une émission sans nom
rep("INSERT INTO factures (societe_id, etablissement_id, nature_document, type_client, cree_par, cree_par_nom) VALUES (1, 1, 'ticket', 'particulier', 1, 'Vendeur A');  -- 2\n",
    "INSERT INTO factures (societe_id, etablissement_id, nature_document, type_client, client_id, cree_par, cree_par_nom) VALUES (1, 1, 'ticket', 'particulier', 4, 1, 'Vendeur A');  -- 2\n")
rep("INSERT INTO factures (societe_id, etablissement_id, nature_document, type_client, cree_par, cree_par_nom, total_ht, total_tva, total_ttc, net_a_payer, restant_du)\n"
    "VALUES (1, 1, 'ticket', 'particulier', 1, 'Vendeur A', 100000, 20000, 120000, 120000, 120000);  -- 3\n",
    "INSERT INTO factures (societe_id, etablissement_id, nature_document, type_client, client_id, cree_par, cree_par_nom, total_ht, total_tva, total_ttc, net_a_payer, restant_du)\n"
    "VALUES (1, 1, 'ticket', 'particulier', 4, 1, 'Vendeur A', 100000, 20000, 120000, 120000, 120000);  -- 3\n")
rep("UPDATE factures SET numero = 'TK-MTR-2026-000001', statut = 'payee', total_paye = 120000, restant_du = 0, date_emission = now(), jour_emission = (now() AT TIME ZONE 'Europe/Paris')::date,\n",
    "SELECT essai.refus_motif($$UPDATE factures SET numero = 'TK-MTR-2026-000001', statut = 'payee', total_paye = 120000, restant_du = 0, date_emission = now(), jour_emission = (now() AT TIME ZONE 'Europe/Paris')::date, categorie_operation = 'livraison_de_biens', emetteur_denomination = 'Société A', emetteur_siren = '123456789', etablissement_siret = '12345678900011' WHERE id = 3$$, 'factures_client_d_une_facture', 'ticket émis sans le nom copié de sa fiche');\n"
    "UPDATE factures SET client_nom = 'Client comptoir', numero = 'TK-MTR-2026-000001', statut = 'payee', total_paye = 120000, restant_du = 0, date_emission = now(), jour_emission = (now() AT TIME ZONE 'Europe/Paris')::date,\n")
rep("SELECT essai.egal((SELECT ht_net FROM totaux_ventes_jour WHERE etablissement_id = 1), 127000, 'ventes du jour additionnées');\n",
    "SELECT essai.egal((SELECT ht_net FROM totaux_ventes_jour WHERE etablissement_id = 1), 127000, 'ventes du jour additionnées');\n"
    "SELECT essai.egal((SELECT count(*) FROM factures WHERE id = 3 AND client_id = 4 AND client_nom = 'Client comptoir' AND numero IS NOT NULL), 1, 'ticket émis du client comptoir : sa fiche et « Client comptoir »');\n")

# 10 bis. Ticket sans fiche refusé, après les factures 1 à 4 (un refus d'insertion prend un numéro d'identité)
rep("DELETE FROM factures WHERE id = 4;\n",
    "DELETE FROM factures WHERE id = 4;\n"
    "SELECT essai.refus_motif($$INSERT INTO factures (societe_id, etablissement_id, nature_document, type_client, cree_par, cree_par_nom) VALUES (1, 1, 'ticket', 'particulier', 1, 'Vendeur A')$$, 'factures_client_requis', 'ticket sans fiche : le client comptoir est une fiche (catalogue.md:61)');\n")

# 11. Isolation : écritures refusées pour la raison attendue
rep("SELECT essai.refus($$INSERT INTO factures (societe_id, etablissement_id, nature_document, type_client, cree_par, cree_par_nom) VALUES (1, 1, 'ticket', 'particulier', 1, 'X')$$, 'B écrit une facture dans A');",
    "SELECT essai.refus_motif($$INSERT INTO factures (societe_id, etablissement_id, nature_document, type_client, client_id, cree_par, cree_par_nom) VALUES (1, 1, 'ticket', 'particulier', 4, 1, 'X')$$, 'row-level security', 'B écrit une facture dans A');")
rep("SELECT essai.refus($$INSERT INTO factures (societe_id, etablissement_id, nature_document, type_client, cree_par, cree_par_nom) VALUES (2, 3, 'ticket', 'particulier', 1, 'X')$$, 'B prend un vendeur de A (clé (societe_id, cree_par))');",
    "SELECT essai.refus_motif($$INSERT INTO factures (societe_id, etablissement_id, nature_document, type_client, client_id, cree_par, cree_par_nom) VALUES (2, 3, 'ticket', 'particulier', 6, 1, 'X')$$, 'factures_cree_par_fk', 'B prend un vendeur de A (clé (societe_id, cree_par))');\n"
    "SELECT essai.refus_motif($$INSERT INTO factures (societe_id, etablissement_id, nature_document, type_client, client_id, cree_par, cree_par_nom) VALUES (2, 3, 'ticket', 'particulier', 4, 4, 'X')$$, 'factures_client_fk', 'B prend le client comptoir de A (clé (etablissement_id, client_id))');")

# 12. Période : refus pour la raison attendue, bornes de part et d'autre
rep("SELECT essai.refus($$INSERT INTO factures (societe_id, etablissement_id, nature_document, type_client, client_id, cree_par, cree_par_nom, date_operation_debut) VALUES (1, 1, 'facture', 'particulier', 1, 1, 'Vendeur A', '2026-12-01')$$, 'premier jour sans date de la livraison ou de la prestation');",
    "SELECT essai.refus_motif($$INSERT INTO factures (societe_id, etablissement_id, nature_document, type_client, client_id, cree_par, cree_par_nom, date_operation_debut) VALUES (1, 1, 'facture', 'particulier', 1, 1, 'Vendeur A', '2026-12-01')$$, 'factures_periode_de_l_operation', 'premier jour sans date de la livraison ou de la prestation');")
rep("SELECT essai.refus($$INSERT INTO factures (societe_id, etablissement_id, nature_document, type_client, client_id, cree_par, cree_par_nom, date_operation_debut, date_operation_fin) VALUES (1, 1, 'facture', 'particulier', 1, 1, 'Vendeur A', '2026-12-05', '2026-12-01')$$, 'premier jour après la date de la prestation');",
    "SELECT essai.refus_motif($$INSERT INTO factures (societe_id, etablissement_id, nature_document, type_client, client_id, cree_par, cree_par_nom, date_operation_debut, date_operation_fin) VALUES (1, 1, 'facture', 'particulier', 1, 1, 'Vendeur A', '2026-12-05', '2026-12-01')$$, 'factures_periode_de_l_operation', 'premier jour après la date de la prestation');\n"
    "SELECT essai.refus_motif($$INSERT INTO factures (societe_id, etablissement_id, nature_document, type_client, client_id, cree_par, cree_par_nom, date_operation_debut, date_operation_fin) VALUES (1, 1, 'facture', 'particulier', 1, 1, 'Vendeur A', '2026-12-01', '2026-12-01')$$, 'factures_periode_de_l_operation', 'premier jour égal à la date : une période est de plusieurs jours (documents-de-vente.md:40)');\n"
    "INSERT INTO factures (societe_id, etablissement_id, nature_document, type_client, client_id, cree_par, cree_par_nom, notes, date_operation_debut, date_operation_fin)\n"
    "VALUES (1, 1, 'facture', 'particulier', 1, 1, 'Vendeur A', 'deux jours', '2026-11-30', '2026-12-01');\n"
    "SELECT essai.egal((SELECT count(*) FROM factures WHERE notes = 'deux jours'), 1, 'premier jour la veille de la date de la prestation : accepté');")

# 13. Ticket à un professionnel : sa fiche
rep("INSERT INTO factures (societe_id, etablissement_id, nature_document, type_client, cree_par, cree_par_nom, total_ht, total_tva, total_ttc, net_a_payer, restant_du, notes)\n"
    "VALUES (1, 1, 'ticket', 'professionnel', 1, 'Vendeur A', 1000, 200, 1200, 1200, 1200, 'ticket pro');",
    "INSERT INTO factures (societe_id, etablissement_id, nature_document, type_client, client_id, client_nom, cree_par, cree_par_nom, total_ht, total_tva, total_ttc, net_a_payer, restant_du, notes)\n"
    "VALUES (1, 1, 'ticket', 'professionnel', 1, 'Société Cliente Été', 1, 'Vendeur A', 1000, 200, 1200, 1200, 1200, 'ticket pro');")

# 14. Soins : refus pour la raison attendue ; ticket du client comptoir avec soins permis
rep("WHERE notes = 'soins nominatifs'$$, 'soins à un particulier avec sa fiche');",
    "WHERE notes = 'soins nominatifs'$$, 'ne porte jamais sa fiche', 'soins à un particulier avec sa fiche');\n"
    "-- Ticket du client comptoir avec une ligne de soins : permis (fiche anonyme, jamais celle d'un client particulier)\n"
    "INSERT INTO factures (societe_id, etablissement_id, nature_document, type_client, client_id, client_nom, cree_par, cree_par_nom, total_ht, total_ttc, net_a_payer, restant_du, notes)\n"
    "VALUES (1, 1, 'ticket', 'particulier', 4, 'Client comptoir', 1, 'Vendeur A', 5000, 5000, 5000, 5000, 'soins au comptoir');\n"
    "INSERT INTO lignes_facture (societe_id, etablissement_id, facture_id, ordre, nature, service_id, description, quantite, territoire_tva, motif_exoneration, mention_exoneration, montant_ttc, montant_tva, montant_ht, chiffre_affaires_ht)\n"
    "VALUES (1, 1, (SELECT id FROM factures WHERE notes = 'soins au comptoir'), 1, 'service', 1, 'Séance', 1, 'metropole', 'soins_therapeutiques', 'Exonération de TVA, article L. 213-98 du CIBS', 5000, 0, 5000, 5000);\n"
    "WITH n AS (UPDATE sequences_documents SET prochain_numero = prochain_numero + 1, updated_at = now() WHERE etablissement_id = 1 AND serie = 'TK' AND annee = 2026 RETURNING prochain_numero - 1 AS pris)\n"
    "UPDATE factures SET numero = 'TK-MTR-2026-' || lpad((SELECT pris FROM n)::text, 6, '0'), statut = 'emise', date_emission = now(), jour_emission = (now() AT TIME ZONE 'Europe/Paris')::date,\n"
    "  categorie_operation = 'prestation_de_services', emetteur_denomination = 'Société A', emetteur_siren = '123456789', etablissement_siret = '12345678900011' WHERE notes = 'soins au comptoir';\n"
    "SELECT essai.egal((SELECT count(*) FROM factures WHERE notes = 'soins au comptoir' AND numero IS NOT NULL AND client_id = 4), 1, 'soins au client comptoir : ticket émis');")
rep("$$UPDATE factures SET numero = 'FAC-MTR-2026-000099', statut = 'emise', date_emission = now(), jour_emission = (now() AT TIME ZONE 'Europe/Paris')::date, categorie_operation = 'prestation_de_services', emetteur_denomination = 'Société A', emetteur_siren = '123456789', etablissement_siret = '12345678900011' WHERE notes = 'soins nominatifs'$$",
    "$$UPDATE factures SET numero = 'FAC-MTR-2026-000099', statut = 'emise', date_emission = now(), jour_emission = (now() AT TIME ZONE 'Europe/Paris')::date, categorie_operation = 'prestation_de_services', emetteur_denomination = 'Société A', emetteur_siren = '123456789', etablissement_siret = '12345678900011' WHERE notes = 'soins nominatifs'$$")
rep("SELECT essai.refus($$UPDATE factures SET numero = 'FAC-MTR-2026-000099', statut = 'emise', date_emission = now(), jour_emission = (now() AT TIME ZONE 'Europe/Paris')::date, categorie_operation = 'prestation_de_services', emetteur_denomination = 'Société A', emetteur_siren = '123456789', etablissement_siret = '12345678900011' WHERE notes = 'soins nominatifs'$$, 'ne porte jamais sa fiche'",
    "SELECT essai.refus_motif($$UPDATE factures SET numero = 'FAC-MTR-2026-000099', statut = 'emise', date_emission = now(), jour_emission = (now() AT TIME ZONE 'Europe/Paris')::date, categorie_operation = 'prestation_de_services', emetteur_denomination = 'Société A', emetteur_siren = '123456789', etablissement_siret = '12345678900011' WHERE notes = 'soins nominatifs'$$, 'ne porte jamais sa fiche'")

# 15. Brouillon de B : fiche du client comptoir de B
rep("VALUES (2, 3, 'ticket', 'particulier', NULL, 4, 'Vendeur B', NULL, 'brouillon de B')", "VALUES (2, 3, 'ticket', 'particulier', 6, 4, 'Vendeur B', NULL, 'brouillon de B')")

# 16. Volumes : fiche du client comptoir pour les ventes de masse ; totaux des clients sans le client comptoir
rep("INSERT INTO factures (societe_id, etablissement_id, nature_document, type_client, cree_par, cree_par_nom, client_nom, created_at)\n"
    "SELECT 1, CASE WHEN g % 3 = 0 THEN 2 ELSE 1 END, CASE WHEN g % 50 = 0 THEN 'ticket' ELSE 'facture' END, 'particulier', 1, 'Vendeur A', 'Client ' || g, now() FROM generate_series(1, 30000) g;",
    "INSERT INTO factures (societe_id, etablissement_id, nature_document, type_client, client_id, cree_par, cree_par_nom, client_nom, created_at)\n"
    "SELECT 1, CASE WHEN g % 3 = 0 THEN 2 ELSE 1 END, CASE WHEN g % 50 = 0 THEN 'ticket' ELSE 'facture' END, 'particulier', CASE WHEN g % 3 = 0 THEN 5 ELSE 4 END, 1, 'Vendeur A', 'Client ' || g, now() FROM generate_series(1, 30000) g;")
rep("INSERT INTO factures (societe_id, etablissement_id, nature_document, type_client, cree_par, cree_par_nom, client_nom) SELECT 2, 3, 'ticket', 'particulier', 4, 'Vendeur B', 'Client B ' || g FROM generate_series(1, 30000) g;",
    "INSERT INTO factures (societe_id, etablissement_id, nature_document, type_client, client_id, cree_par, cree_par_nom, client_nom) SELECT 2, 3, 'ticket', 'particulier', 6, 4, 'Vendeur B', 'Client B ' || g FROM generate_series(1, 30000) g;")
rep("(SELECT id FROM clients WHERE etablissement_id = 1 AND id > 1 LIMIT 100) c;",
    "(SELECT id FROM clients WHERE etablissement_id = 1 AND id > 1 AND est_comptoir IS NULL LIMIT 100) c;\n"
    "SELECT essai.egal((SELECT count(*) FROM totaux_clients_jour t JOIN clients c ON c.etablissement_id = t.etablissement_id AND c.id = t.client_id WHERE c.est_comptoir), 0, 'aucun total du client comptoir (section 9, point 23)');")
rep("INSERT INTO factures (societe_id, etablissement_id, nature_document, type_client, cree_par, cree_par_nom, numero, statut, date_emission, jour_emission,\n"
    "  categorie_operation, emetteur_denomination, emetteur_siren, etablissement_siret)\n"
    "SELECT 1, 1, 'ticket', 'particulier', 1, 'Vendeur A', 'TK-MTR-2024-'",
    "INSERT INTO factures (societe_id, etablissement_id, nature_document, type_client, client_id, client_nom, cree_par, cree_par_nom, numero, statut, date_emission, jour_emission,\n"
    "  categorie_operation, emetteur_denomination, emetteur_siren, etablissement_siret)\n"
    "SELECT 1, 1, 'ticket', 'particulier', 4, 'Client comptoir', 1, 'Vendeur A', 'TK-MTR-2024-'")
rep("INSERT INTO factures (societe_id, etablissement_id, nature_document, type_client, cree_par, cree_par_nom, client_nom)\n"
    "SELECT 1, 1, 'facture', 'particulier', :vendeur_v, 'Vendeur V', 'Client V ' || g FROM generate_series(1, 400) g;",
    "INSERT INTO factures (societe_id, etablissement_id, nature_document, type_client, client_id, cree_par, cree_par_nom, client_nom)\n"
    "SELECT 1, 1, 'facture', 'particulier', 1, :vendeur_v, 'Vendeur V', 'Client V ' || g FROM generate_series(1, 400) g;")

# 17. Plan des honoraires : corps de la fonction sous le rôle des migrations, ordre de l'index
rep("SELECT essai.egal((SELECT count(*) FROM factures_honoraires_de_la_mission(:'dossier')), 1, 'plan : honoraires de la mission, parmi 20 000 d''un autre client');\nRESET ROLE;\n",
    "SELECT essai.egal((SELECT count(*) FROM factures_honoraires_de_la_mission(:'dossier')), 1, 'plan : honoraires de la mission, parmi 20 000 d''un autre client');\nRESET ROLE;\n"
    "SET client_min_messages = notice;\n"
    "SET ROLE piliqi_app;\n"
    "SELECT essai.egal((SELECT count(*) FROM factures_honoraires_de_la_mission(:'dossier_autre')), 25, 'honoraires : première page de 25, parmi 20 000');\n"
    "SELECT uuid AS apres FROM factures_honoraires_de_la_mission(:'dossier_autre') OFFSET 24 LIMIT 1 \\gset\n"
    "SELECT essai.egal((SELECT count(*) FROM factures_honoraires_de_la_mission(:'dossier_autre', :'apres')), 25, 'honoraires : page suivante de 25');\n"
    "SELECT essai.egal((SELECT count(*) FROM factures_honoraires_de_la_mission(:'dossier_autre', :'apres') p WHERE p.uuid IN (SELECT h.uuid FROM factures_honoraires_de_la_mission(:'dossier_autre') h)), 0, 'honoraires : la page suivante ne reprend aucune ligne de la première');\n"
    "SELECT essai.egal((SELECT count(*) FROM factures_honoraires_de_la_mission(:'dossier', :'apres')), 1, 'honoraires : uuid d''un autre dossier pris pour curseur, première page du dossier seulement');\n"
    "RESET ROLE;\n"
    "SET ROLE piliqi_migrations;\n"
    "\\echo 'Corps de factures_honoraires_de_la_mission sous son propriétaire : factures_client_idx dans l''ordre, sans tri.'\n"
    "SELECT essai.plan(format($q$WITH d AS MATERIALIZED (SELECT d.etablissement_facturation_id, d.client_id FROM public.dossiers_cabinet d\n"
    "    WHERE d.uuid = %L AND d.societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint\n"
    "      AND (EXISTS (SELECT 1 FROM public.users u WHERE u.societe_id = d.societe_id AND u.id = NULLIF(current_setting('piliqi.user_id', true), '')::bigint AND u.role_societe = 'proprietaire')\n"
    "           OR EXISTS (SELECT 1 FROM public.equipes_dossier q WHERE q.societe_id = d.societe_id AND q.dossier_id = d.id\n"
    "                      AND q.user_id = NULLIF(current_setting('piliqi.user_id', true), '')::bigint AND q.role IN ('signataire', 'chef_de_mission')))),\n"
    "  c AS MATERIALIZED (SELECT coalesce(max(f.date_emission), 'infinity'::timestamptz) AS date_emission, coalesce(max(f.id), 9223372036854775807) AS id FROM public.factures f\n"
    "    WHERE %L::uuid IS NOT NULL AND f.etablissement_id = (SELECT d.etablissement_facturation_id FROM d) AND f.uuid = %L::uuid AND f.client_id = (SELECT d.client_id FROM d) AND f.numero IS NOT NULL)\n"
    "  SELECT f.uuid, f.numero, f.jour_emission, f.total_ttc, f.restant_du, f.date_echeance FROM public.factures f\n"
    "  WHERE f.etablissement_id = (SELECT d.etablissement_facturation_id FROM d) AND f.client_id = (SELECT d.client_id FROM d) AND f.numero IS NOT NULL\n"
    "    AND (f.date_emission, f.id) < ((SELECT c.date_emission FROM c), (SELECT c.id FROM c))\n"
    "  ORDER BY f.date_emission DESC NULLS FIRST, f.id DESC LIMIT 25$q$, :'dossier_autre', :'apres', :'apres'), 'factures_client_idx', 'honoraires de la mission, 20 000 du client, page suivante : ordre de l''index, sans tri');\n"
    "RESET ROLE;\n")

# 18. PreuvesEtVisasASuivre : visas et annulations en volume, chaque table lue par son index
rep("ANALYZE factures; ANALYZE bordereaux_detaxe; ANALYZE visas_detaxe; ANALYZE annulations_bordereau_detaxe;\n",
    "-- 1 500 visas (trois bordereaux sur quatre) et 100 annulations (un sur vingt, sans visa), posés en superutilisateur\n"
    "INSERT INTO visas_detaxe (societe_id, etablissement_id, bordereau_detaxe_id, date_visa, note_par, note_par_nom)\n"
    "SELECT 1, 1, b.id, b.dernier_ticket_le, 1, 'Vendeur A' FROM bordereaux_detaxe b WHERE b.etablissement_id = 1 AND b.numero LIKE 'BDX-G%' AND substr(b.numero, 6)::int % 4 <> 0;\n"
    "INSERT INTO annulations_bordereau_detaxe (societe_id, etablissement_id, bordereau_detaxe_id, date_annulation, annulee_par, annulee_par_nom)\n"
    "SELECT 1, 1, b.id, b.premier_ticket_le, 1, 'Vendeur A' FROM bordereaux_detaxe b WHERE b.etablissement_id = 1 AND b.numero LIKE 'BDX-G%' AND substr(b.numero, 6)::int % 20 = 0;\n"
    "SELECT essai.egal((SELECT count(*) FROM visas_detaxe v JOIN bordereaux_detaxe b ON b.etablissement_id = v.etablissement_id AND b.id = v.bordereau_detaxe_id WHERE b.numero LIKE 'BDX-G%'), 1500, 'volume : 1 500 visas');\n"
    "SELECT essai.egal((SELECT count(*) FROM annulations_bordereau_detaxe a JOIN bordereaux_detaxe b ON b.etablissement_id = a.etablissement_id AND b.id = a.bordereau_detaxe_id WHERE b.numero LIKE 'BDX-G%'), 100, 'volume : 100 annulations');\n"
    "ANALYZE factures; ANALYZE bordereaux_detaxe; ANALYZE visas_detaxe; ANALYZE annulations_bordereau_detaxe;\n")
old_p = s[s.index("SELECT essai.plan('SELECT b.id FROM bordereaux_detaxe b WHERE b.etablissement_id = 1"):]
old_p = old_p[:old_p.index("sans visa ni annulation');\n") + len("sans visa ni annulation');\n")]
new_p = old_p.replace("SELECT essai.plan('SELECT b.id", "SELECT essai.plan_sans_parcours('SELECT b.id").replace(
    "  'bordereaux_detaxe_a_viser_idx', 'PreuvesEtVisasASuivre : bordereaux dont le visa approche, sans visa ni annulation');\n",
    "  ARRAY['bordereaux_detaxe_a_viser_idx', 'visas_detaxe_un_par_bordereau', 'annulations_bordereau_detaxe_une_par_bordereau'],\n"
    "  'PreuvesEtVisasASuivre : bordereaux dont le visa approche, sans visa ni annulation (1 500 visas, 100 annulations)');\n")
if new_p == old_p or 'ARRAY[' not in new_p:
    raise SystemExit('remplacement du plan PreuvesEtVisasASuivre manqué')
rep(old_p, new_p)
q = old_p[old_p.index("'SELECT b.id"):old_p.index("ORDER BY b.visa_au_plus_tard_le, b.id LIMIT 5'") + len("ORDER BY b.visa_au_plus_tard_le, b.id LIMIT 5'")]
rep(new_p, new_p + "SELECT essai.egal((SELECT count(*) FROM (" + q[1:-1].replace("''", "'") + ") x WHERE EXISTS (SELECT 1 FROM visas_detaxe v WHERE v.etablissement_id = 1 AND v.bordereau_detaxe_id = x.id)\n"
    "  OR EXISTS (SELECT 1 FROM annulations_bordereau_detaxe a WHERE a.etablissement_id = 1 AND a.bordereau_detaxe_id = x.id)), 0, 'PreuvesEtVisasASuivre : aucun bordereau visé ou annulé');\n")

open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
