"""Construit essai-factures.sql (tour 1 de la correction 2) depuis essai-factures.avant.sql.

Chaque remplacement doit trouver son texte exactement une fois, sinon le script s'arrête.
"""
import sys

W = '/tmp/claude-0/s/776445562285/scratchpad/plan-parties/travail/factures-correction-2'
src = open(f'{W}/essai-factures.avant.sql', encoding='utf-8').read()


def rempl(ancien, nouveau, n=1):
    global src
    c = src.count(ancien)
    if c != n:
        sys.exit(f'remplacement introuvable ou multiple ({c}) : {ancien[:80]!r}')
    src = src.replace(ancien, nouveau)


# En-tête
rempl("-- Grappe PostgreSQL 18 jetable. Lancé par : psql -v ON_ERROR_STOP=1 -f essai-factures.sql\n",
      "-- Grappe PostgreSQL 18 jetable en mémoire (/dev/shm/pg-factures-55112, port 55112), lancée par lancer.sh du même\n"
      "-- dossier : psql -v ON_ERROR_STOP=1 -v sock=<dossier> -v port=55112, ce script sur l'entrée.\n")
rempl("-- Partie 1 : les douze tables de la partie, plus une table proposée (tickets_bordereau_detaxe, point ouvert) ;\n",
      "-- Partie 1 : les treize tables de la partie (tickets_bordereau_detaxe comprise, rangée à la partie par le découpage) ;\n")

# Squelette du lien : uuid, politique de verrou et fonction de verrou (societe/cabinet-comptable, CH-R04)
rempl("CREATE TABLE liens_cabinet (id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY, societe_id bigint NOT NULL REFERENCES societes (id) ON DELETE RESTRICT,\n",
      "CREATE TABLE liens_cabinet (id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY, uuid uuid NOT NULL DEFAULT uuidv7(), societe_id bigint NOT NULL REFERENCES societes (id) ON DELETE RESTRICT,\n")
rempl("""CREATE POLICY equipes_dossier_lecture_du_cabinet ON equipes_dossier AS PERMISSIVE FOR SELECT TO piliqi_migrations
  USING (societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint);
""", """CREATE POLICY equipes_dossier_lecture_du_cabinet ON equipes_dossier AS PERMISSIVE FOR SELECT TO piliqi_migrations
  USING (societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint);
-- Verrou en partage de la ligne du lien (isolation-et-lectures.md:51, tables-de-la-base.md:141, :167) : squelette de
-- verrouiller_lien_du_cabinet, fonction de societe/cabinet-comptable (registre des noms partagés). La vraie vérifie aussi
-- le cabinet vérifié et actif, l'établissement visé et le rôle du compte ; l'essai n'en garde que le verrou, l'état et la case.
CREATE POLICY liens_cabinet_verrou_du_cabinet ON liens_cabinet AS PERMISSIVE FOR UPDATE TO piliqi_migrations
  USING (cabinet_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint) WITH CHECK (false);
CREATE FUNCTION public.verrouiller_lien_du_cabinet(p_lien uuid, p_compte bigint, p_case text, p_etablissement uuid, p_geste text) RETURNS bigint
LANGUAGE plpgsql VOLATILE SECURITY DEFINER SET search_path = pg_catalog, public, pg_temp AS $f$
DECLARE v_id bigint; v_etat text; v_societe bigint;
BEGIN
  SELECT l.id, l.etat, l.societe_id INTO v_id, v_etat, v_societe FROM public.liens_cabinet l
   WHERE l.uuid = p_lien AND l.cabinet_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint FOR SHARE;
  IF v_id IS NULL OR v_etat <> 'actif' THEN
    RAISE EXCEPTION 'lien fini : ce client n''est plus suivi par le cabinet' USING ERRCODE = 'P0001';
  END IF;
  IF NOT EXISTS (SELECT 1 FROM public.autorisations_cabinet a WHERE a.societe_id = v_societe AND a.lien_id = v_id AND a.autorisation = p_case) THEN
    RAISE EXCEPTION 'case retirée : le client n''ouvre plus cette lecture au cabinet' USING ERRCODE = 'P0001';
  END IF;
  RETURN v_id;
END $f$;
REVOKE ALL ON FUNCTION public.verrouiller_lien_du_cabinet(uuid, bigint, text, uuid, text) FROM PUBLIC;
GRANT EXECUTE ON FUNCTION public.verrouiller_lien_du_cabinet(uuid, bigint, text, uuid, text) TO piliqi_app;
""")

# Brouillon : montants des lignes calculés à l'émission seulement (documents-de-vente.md:121)
for col in ('montant_ttc', 'montant_tva', 'montant_ht', 'chiffre_affaires_ht'):
    rempl(f"  {col} bigint NOT NULL,\n", f"  {col} bigint,\n")
rempl("  CONSTRAINT lignes_facture_ttc_de_la_ligne CHECK (montant_ttc = montant_ht + montant_tva + part_hors_marge),\n",
      "  CONSTRAINT lignes_facture_montants_ensemble CHECK (num_nulls(montant_ttc, montant_tva, montant_ht, chiffre_affaires_ht) IN (0, 4)),\n"
      "  CONSTRAINT lignes_facture_ttc_de_la_ligne CHECK (montant_ttc = montant_ht + montant_tva + part_hors_marge),\n")
rempl("""    OR (regime_tva = 'marge' AND nature = 'bien' AND quantite = 1 AND prix_achat_objet IS NOT NULL AND base_marge IS NOT NULL
        AND base_marge = GREATEST(montant_ttc - prix_achat_objet, 0) AND base_marge = montant_ht + montant_tva AND NOT tva_sur_prix_total)),
""", """    OR (regime_tva = 'marge' AND nature = 'bien' AND quantite = 1 AND NOT tva_sur_prix_total
        AND ((montant_ttc IS NULL AND base_marge IS NULL)
             OR (prix_achat_objet IS NOT NULL AND base_marge IS NOT NULL
                 AND base_marge = GREATEST(montant_ttc - prix_achat_objet, 0) AND base_marge = montant_ht + montant_tva)))),
""")
rempl("""    IF NEW.sans_fiche_nominative AND NOT EXISTS""",
      """    IF EXISTS (SELECT 1 FROM lignes_facture l WHERE l.etablissement_id = NEW.etablissement_id AND l.facture_id = NEW.id AND l.montant_ttc IS NULL) THEN
      RAISE EXCEPTION 'factures: une ligne non calculée ne s''émet pas (le calcul se fait à l''émission)' USING ERRCODE = 'P0001';
    END IF;
    IF NEW.sans_fiche_nominative AND NOT EXISTS""")

# Tris d'un vendeur sans « voir celles de toute l'équipe » (tables-de-la-base.md:101)
rempl("CREATE INDEX factures_brouillons_vendeur_idx ON factures (etablissement_id, cree_par, created_at DESC, id DESC) WHERE statut = 'brouillon';\n",
      "CREATE INDEX factures_brouillons_vendeur_idx ON factures (etablissement_id, cree_par, created_at DESC, id DESC) WHERE statut = 'brouillon';\n"
      "CREATE INDEX factures_vendeur_tri_numero_idx ON factures (etablissement_id, cree_par, numero, id);\n"
      "CREATE INDEX factures_vendeur_tri_client_idx ON factures (etablissement_id, cree_par, client_nom_recherche, id);\n"
      "CREATE INDEX factures_vendeur_tri_statut_idx ON factures (etablissement_id, cree_par, statut, id);\n"
      "CREATE INDEX factures_vendeur_tri_ttc_idx ON factures (etablissement_id, cree_par, total_ttc, id);\n"
      "CREATE INDEX factures_vendeur_tri_restant_du_idx ON factures (etablissement_id, cree_par, restant_du, id);\n"
      "CREATE INDEX factures_vendeur_tri_echeance_idx ON factures (etablissement_id, cree_par, date_echeance, id);\n"
      "CREATE INDEX factures_vendeur_tri_transmission_idx ON factures (etablissement_id, cree_par, etat_transmission, id);\n")

# Outil d'essai : plan attendu (index nommé, aucun tri en mémoire)
rempl("GRANT EXECUTE ON ALL FUNCTIONS IN SCHEMA essai TO PUBLIC;\n",
      """CREATE FUNCTION essai.plan(p_sql text, p_index text, p_nom text) RETURNS void LANGUAGE plpgsql AS $$
DECLARE l text; v text := '';
BEGIN
  FOR l IN EXECUTE 'EXPLAIN (COSTS OFF) ' || p_sql LOOP v := v || l || E'\\n'; END LOOP;
  IF position(p_index IN v) = 0 OR v ~ '(^|\\n)\\s*(->\\s+)?(Incremental )?Sort(\\n|$)' THEN
    RAISE EXCEPTION 'ÉCHEC DE L''ESSAI [%] : plan inattendu :%', p_nom, E'\\n' || v;
  END IF;
  RAISE NOTICE 'OK [%] : % sans tri', p_nom, p_index;
END $$;
GRANT EXECUTE ON ALL FUNCTIONS IN SCHEMA essai TO PUBLIC;
""")

# Lignes d'un brouillon sans montants ; émission refusée tant qu'une ligne n'est pas calculée
rempl("""VALUES (1, 1, (SELECT id FROM factures WHERE notes = 'brouillon avec ligne'), 1, 'service', 1, 'Ligne d''un brouillon', 1, 2000, 'metropole', 1200, 200, 1000, 1000);
""", """VALUES (1, 1, (SELECT id FROM factures WHERE notes = 'brouillon avec ligne'), 1, 'service', 1, 'Ligne d''un brouillon', 1, 2000, 'metropole', 1200, 200, 1000, 1000);
\\echo '--- Brouillon : ses lignes ne se calculent qu''à l''émission (documents-de-vente.md:121) ---'
INSERT INTO lignes_facture (societe_id, etablissement_id, facture_id, ordre, nature, service_id, description, quantite, prix_unitaire_ttc, taux_tva, territoire_tva)
VALUES (1, 1, (SELECT id FROM factures WHERE notes = 'brouillon avec ligne'), 2, 'service', 1, 'Ligne saisie, non calculée', 2, 600, 2000, 'metropole');
SELECT essai.egal((SELECT count(*) FROM lignes_facture WHERE description = 'Ligne saisie, non calculée' AND montant_ttc IS NULL), 1, 'ligne d''un brouillon sans montants : acceptée');
SELECT essai.refus_motif($$INSERT INTO lignes_facture (societe_id, etablissement_id, facture_id, ordre, nature, service_id, description, quantite, taux_tva, territoire_tva, montant_ttc)
  VALUES (1, 1, (SELECT id FROM factures WHERE notes = 'brouillon avec ligne'), 3, 'service', 1, 'Montant à moitié', 1, 2000, 'metropole', 1200)$$,
  'lignes_facture_montants_ensemble', 'ligne avec un montant sans les autres');
SELECT essai.refus_motif($$UPDATE factures SET numero = 'FAC-MTR-2026-000990', statut = 'emise', date_emission = now(), jour_emission = (now() AT TIME ZONE 'Europe/Paris')::date
  WHERE notes = 'brouillon avec ligne'$$, 'une ligne non calculée', 'émission avec une ligne non calculée');
UPDATE lignes_facture SET montant_ttc = 1200, montant_tva = 200, montant_ht = 1000, chiffre_affaires_ht = 1000, prix_unitaire_ht_millioniemes = 500000000
 WHERE description = 'Ligne saisie, non calculée';
SELECT essai.egal((SELECT count(*) FROM lignes_facture WHERE description = 'Ligne saisie, non calculée' AND montant_ttc = 1200), 1, 'calcul de la ligne dans la transaction de l''émission : accepté sur le brouillon');
""")

# Verrou du lien : lien terminé refusé, lien actif rendu ; concurrence par une deuxième connexion
rempl("""SELECT essai.egal((SELECT count(*) FROM lignes_facture_ventes_et_achats_du_cabinet(:'dossier', :'facture_1_uuid')), 0, 'lien terminé : aucune ligne');
RESET ROLE;
UPDATE liens_cabinet SET etat = 'actif' WHERE id = :lien;
SET ROLE piliqi_app;
""", """SELECT essai.egal((SELECT count(*) FROM lignes_facture_ventes_et_achats_du_cabinet(:'dossier', :'facture_1_uuid')), 0, 'lien terminé : aucune ligne');
SELECT essai.refus_motif(format($$SELECT verrouiller_lien_du_cabinet(%L, %s, 'factures', NULL, 'lire')$$, :'lien_uuid', :u_prop), 'lien fini', 'verrou du lien : lien terminé refusé avant toute lecture');
RESET ROLE;
UPDATE liens_cabinet SET etat = 'actif' WHERE id = :lien;
SET ROLE piliqi_app;
SELECT essai.egal((SELECT verrouiller_lien_du_cabinet(:'lien_uuid', :u_prop, 'factures', NULL, 'lire')), :lien, 'verrou du lien : lien actif et case accordée');
SELECT essai.refus_motif(format($$SELECT verrouiller_lien_du_cabinet(%L, %s, 'facturez', NULL, 'lire')$$, :'lien_uuid', :u_prop), 'case retirée', 'verrou du lien : case non accordée refusée');
\\echo '--- Concurrence (isolation-et-lectures.md:51) : la lecture tient la ligne du lien en partage jusqu''à la fin de sa transaction ---'
RESET ROLE;
CREATE EXTENSION dblink SCHEMA essai;
SELECT essai.dblink_connect('autre', format('host=%s port=%s dbname=postgres user=postgres', :'sock', :'port'));
BEGIN;
SET ROLE piliqi_app;
SELECT essai.egal((SELECT verrouiller_lien_du_cabinet(:'lien_uuid', :u_prop, 'factures', NULL, 'lire')), :lien, 'transaction de la page : ligne du lien verrouillée en partage');
SELECT essai.egal((SELECT count(*) FROM factures_ventes_et_achats_du_cabinet(:'dossier', :'du', :'au')), :emises_a, 'pièces lues sous le verrou');
RESET ROLE;
SELECT essai.egal((SELECT CASE WHEN essai.dblink_exec('autre', format('SET lock_timeout = %L; UPDATE liens_cabinet SET etat = %L WHERE id = %s', '300ms', 'termine', :lien), false) = 'ERROR'
  AND essai.dblink_error_message('autre') ILIKE '%lock timeout%' THEN 1 ELSE 0 END), 1, 'fin du lien pendant la lecture : attend le verrou (délai dépassé), rien de changé');
COMMIT;
SELECT essai.egal((SELECT count(*) FROM liens_cabinet WHERE id = :lien AND etat = 'actif'), 1, 'le lien est resté actif');
SELECT essai.egal((SELECT CASE WHEN essai.dblink_exec('autre', format('UPDATE liens_cabinet SET etat = %L WHERE id = %s', 'termine', :lien), false) <> 'ERROR' THEN 1 ELSE 0 END), 1,
  'transaction de la lecture finie : la fin du lien passe');
SET ROLE piliqi_app;
SELECT essai.refus_motif(format($$SELECT verrouiller_lien_du_cabinet(%L, %s, 'factures', NULL, 'lire')$$, :'lien_uuid', :u_prop), 'lien fini', 'lecture suivante : lien fini refusé');
RESET ROLE;
SELECT essai.dblink_disconnect('autre');
UPDATE liens_cabinet SET etat = 'actif' WHERE id = :lien;
SET ROLE piliqi_app;
""")
rempl("INSERT INTO liens_cabinet (societe_id, cabinet_id, etat, tous_les_etablissements) VALUES (1, :cab, 'actif', false) RETURNING id AS lien \\gset\n",
      "INSERT INTO liens_cabinet (societe_id, cabinet_id, etat, tous_les_etablissements) VALUES (1, :cab, 'actif', false) RETURNING id AS lien, uuid AS lien_uuid \\gset\n")

# Tris d'un vendeur : plans vérifiés (index nommé, aucun tri), parmi 100 000 tickets d'un autre vendeur
rempl("""RESET ROLE;
SET client_min_messages = notice;
\\echo '=== Essais : tous passés ==='""", """RESET ROLE;
SET client_min_messages = notice;
\\echo '--- Tris de la liste d''un vendeur sans « voir celles de toute l''équipe » (tables-de-la-base.md:101) : index du vendeur, aucun tri ---'
INSERT INTO users (societe_id, role_societe, name) VALUES (1, 'membre', 'Vendeur V') RETURNING id AS vendeur_v \\gset
INSERT INTO factures (societe_id, etablissement_id, nature_document, type_client, cree_par, cree_par_nom, client_nom)
SELECT 1, 1, 'facture', 'particulier', :vendeur_v, 'Vendeur V', 'Client V ' || g FROM generate_series(1, 400) g;
ANALYZE factures;
SET ROLE piliqi_app;
SELECT set_config('piliqi.societe_id', '1', false), set_config('piliqi.etablissement_id', '1', false),
       set_config('piliqi.etablissements_lisibles', '1', false), set_config('piliqi.etablissements_ecriture', '1', false);
SELECT essai.plan(format('SELECT id FROM factures WHERE etablissement_id = 1 AND cree_par = %s ORDER BY numero, id LIMIT 25', :vendeur_v), 'factures_vendeur_tri_numero_idx', 'vendeur : tri Numéro');
SELECT essai.plan(format('SELECT id FROM factures WHERE etablissement_id = 1 AND cree_par = %s ORDER BY client_nom_recherche DESC, id DESC LIMIT 25', :vendeur_v), 'factures_vendeur_tri_client_idx', 'vendeur : tri Client (sens inverse)');
SELECT essai.plan(format('SELECT id FROM factures WHERE etablissement_id = 1 AND cree_par = %s ORDER BY statut, id LIMIT 25', :vendeur_v), 'factures_vendeur_tri_statut_idx', 'vendeur : tri Statut');
SELECT essai.plan(format('SELECT id FROM factures WHERE etablissement_id = 1 AND cree_par = %s ORDER BY total_ttc DESC, id DESC LIMIT 25', :vendeur_v), 'factures_vendeur_tri_ttc_idx', 'vendeur : tri TTC');
SELECT essai.plan(format('SELECT id FROM factures WHERE etablissement_id = 1 AND cree_par = %s ORDER BY restant_du, id LIMIT 25', :vendeur_v), 'factures_vendeur_tri_restant_du_idx', 'vendeur : tri Reste dû');
SELECT essai.plan(format('SELECT id FROM factures WHERE etablissement_id = 1 AND cree_par = %s ORDER BY date_echeance, id LIMIT 25', :vendeur_v), 'factures_vendeur_tri_echeance_idx', 'vendeur : tri Échéance');
SELECT essai.plan(format('SELECT id FROM factures WHERE etablissement_id = 1 AND cree_par = %s ORDER BY etat_transmission, id LIMIT 25', :vendeur_v), 'factures_vendeur_tri_transmission_idx', 'vendeur : tri Transmission');
SELECT essai.plan(format('SELECT id FROM factures WHERE etablissement_id = 1 AND cree_par = %s AND (total_ttc, id) < (5000, 100000) ORDER BY total_ttc DESC, id DESC LIMIT 25', :vendeur_v), 'factures_vendeur_tri_ttc_idx', 'vendeur : page suivante par curseur');
SELECT essai.plan('SELECT id FROM factures WHERE etablissement_id = 1 ORDER BY total_ttc DESC, id DESC LIMIT 25', 'factures_tri_ttc_idx', 'toute l''équipe : tri TTC');
SELECT essai.plan('SELECT id FROM factures WHERE etablissement_id = 1 ORDER BY date_emission DESC NULLS FIRST, id DESC LIMIT 25', 'factures_liste_idx', 'toute l''équipe : ordre par défaut');
SELECT essai.plan(format('SELECT id FROM factures WHERE etablissement_id = 1 AND cree_par = %s ORDER BY date_emission DESC NULLS FIRST, id DESC LIMIT 25', :vendeur_v), 'factures_vendeur_idx', 'vendeur : ordre par défaut');
SELECT essai.plan(format('SELECT id FROM factures WHERE etablissement_id = 1 AND cree_par = %s AND statut = %L ORDER BY created_at DESC, id DESC LIMIT 25', :vendeur_v, 'brouillon'), 'factures_brouillons_vendeur_idx', 'vendeur : « À émettre »');
RESET ROLE;
\\echo '=== Essais : tous passés ==='""")

# Avoir sur une facture à retenue de garantie : option (a) de la question de la section 9, appliquée en attendant
rempl("  retenue_payee bigint NOT NULL DEFAULT 0,\n", "  retenue_payee bigint NOT NULL DEFAULT 0,\n  retenue_creditee bigint NOT NULL DEFAULT 0,\n")
rempl("  CONSTRAINT factures_retenue_payee_bornee CHECK (retenue_payee >= 0 AND retenue_payee <= retenue_garantie),\n",
      "  CONSTRAINT factures_retenue_bornee CHECK (retenue_payee >= 0 AND retenue_creditee >= 0 AND retenue_payee + retenue_creditee <= retenue_garantie),\n")
rempl("    AND attname NOT IN ('statut', 'total_paye', 'total_credite', 'restant_du', 'retenue_payee', 'cloture_caisse_id', 'etat_transmission', 'updated_at');\n",
      "    AND attname NOT IN ('statut', 'total_paye', 'total_credite', 'restant_du', 'retenue_payee', 'retenue_creditee', 'cloture_caisse_id', 'etat_transmission', 'updated_at');\n")
rempl("""SELECT essai.refus($$UPDATE factures SET retenue_garantie = 0, net_a_payer = 1200000, restant_du = 60000 WHERE notes = 'retenue'$$, 'retenue changée après émission');
""", """SELECT essai.refus($$UPDATE factures SET retenue_garantie = 0, net_a_payer = 1200000, restant_du = 60000 WHERE notes = 'retenue'$$, 'retenue changée après émission');
SELECT essai.refus($$UPDATE factures SET retenue_creditee = 1 WHERE notes = 'retenue'$$, 'retenue payée en entier : rien n''en reste à créditer (factures_retenue_bornee)');
-- Avoir total de la même situation, non payée (question de la section 9, option a) : 11 400,00 € au crédité, 600,00 € éteignent la retenue
INSERT INTO factures (societe_id, etablissement_id, nature_document, type_client, client_id, cree_par, cree_par_nom, client_nom, client_adresse, client_code_postal, client_ville,
  total_ht, total_tva, total_ttc, retenue_garantie, net_a_payer, restant_du, notes)
VALUES (1, 1, 'facture', 'professionnel', 1, 1, 'Vendeur A', 'Maître d''ouvrage', '2 rue des Essais', '69002', 'Lyon', 1090909, 109091, 1200000, 60000, 1140000, 1140000, 'retenue avoir');
WITH n AS (UPDATE sequences_documents SET prochain_numero = prochain_numero + 1, updated_at = now() WHERE etablissement_id = 1 AND serie = 'FAC' AND annee = 2026 RETURNING prochain_numero - 1 AS pris)
UPDATE factures SET numero = 'FAC-MTR-2026-' || lpad((SELECT pris FROM n)::text, 6, '0'), statut = 'emise', date_emission = now(), jour_emission = (now() AT TIME ZONE 'Europe/Paris')::date,
  categorie_operation = 'prestation_de_services', date_echeance = (now() AT TIME ZONE 'Europe/Paris')::date + 30,
  emetteur_denomination = 'Société A', emetteur_siren = '123456789', etablissement_siret = '12345678900011' WHERE notes = 'retenue avoir';
UPDATE factures SET total_credite = 1140000, retenue_creditee = 60000, restant_du = 0, statut = 'payee', updated_at = now() WHERE notes = 'retenue avoir';
SELECT essai.egal((SELECT restant_du FROM factures WHERE notes = 'retenue avoir'), 0, 'avoir total d''une situation à retenue : restant dû 0, aucun faux trop-perçu');
SELECT essai.refus($$UPDATE factures SET retenue_payee = 1 WHERE notes = 'retenue avoir'$$, 'retenue éteinte par l''avoir : plus rien à encaisser (factures_retenue_bornee)');
""")
rempl("""SELECT essai.plan('SELECT id FROM factures WHERE etablissement_id = 1 ORDER BY total_ttc DESC, id DESC LIMIT 25', 'factures_tri_ttc_idx', 'toute l''équipe : tri TTC');
""", """SELECT essai.plan('SELECT id FROM factures WHERE etablissement_id = 1 ORDER BY total_ttc DESC, id DESC LIMIT 25', 'factures_tri_ttc_idx', 'toute l''équipe : tri TTC');
SELECT essai.refus($$SELECT essai.plan('SELECT id FROM factures WHERE etablissement_id = 1 ORDER BY notes, id LIMIT 25', 'factures_liste_idx', 'contre-essai')$$,
  'contre-essai de l''outil des plans : un tri en mémoire sur une colonne sans index est trouvé');
""")

open(f'{W}/essai-factures.sql', 'w', encoding='utf-8').write(src)
print('essai-factures.sql écrit :', src.count('\n'), 'lignes')
