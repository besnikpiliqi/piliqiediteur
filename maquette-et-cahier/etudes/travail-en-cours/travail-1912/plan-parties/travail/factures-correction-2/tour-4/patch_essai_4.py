"""Tour 4 : met à jour l'essai du SQL de etablissement/factures (garde de l'auteur, requête datée de la nuit,
clé de sa portée, visa d'un bordereau annulé, défauts glissés exprès, concurrence du changement de rôle).
Chaque remplacement doit trouver son texte exactement une fois."""
import sys

F = '/tmp/claude-0/s/776445562285/scratchpad/plan-parties/travail/factures-correction-2/tour-4/essai-factures.sql'
t = open(F, encoding='utf-8').read()


def rep(avant, apres, n=1):
    global t
    k = t.count(avant)
    if k != n:
        sys.exit(f'{k} occurrence(s) au lieu de {n} : {avant[:90]!r}')
    t = t.replace(avant, apres)


# 1. users : rôles de cahier/2 ; affectations (squelette) ; droit UPDATE d'une colonne pour le verrou de la garde
rep("""  role_societe text NOT NULL, name text NOT NULL,
  CONSTRAINT users_societe_id_unique UNIQUE (societe_id, id));""",
    """  role_societe text NOT NULL, name text NOT NULL,
  CONSTRAINT users_societe_id_unique UNIQUE (societe_id, id),
  -- valeurs de cahier/2 (users.md) : membre = responsable, vendeur ou observateur d'un établissement
  CONSTRAINT users_role_societe_connu CHECK (role_societe IN ('proprietaire', 'administrateur', 'membre', 'membre_cabinet', 'expert_comptable')));""")
rep("""GRANT SELECT ON societes, etablissements, users, clients, produits, services, devis, consultations_vies, clotures_caisse TO piliqi_app, piliqi_controle;
""", """GRANT SELECT ON societes, etablissements, users, clients, produits, services, devis, consultations_vies, clotures_caisse TO piliqi_app, piliqi_controle;
-- La garde commune verrouille le compte de l'auteur en partage de clé (FOR KEY SHARE), ce qui demande le droit UPDATE
-- d'une colonne : PILIQI l'a sur users, dont societe/comptes modifie les comptes.
GRANT UPDATE (name) ON users TO piliqi_app;
-- affectations (etablissement/equipe-de-l-etablissement), comme cahier/2 (affectations.md) : rôle d'un membre
-- (responsable, vendeur, observateur), vide pour un administrateur ou un membre du cabinet ; établissement vide : tous
-- (administrateur seulement) ; un changement de rôle supprime l'affectation et en écrit une neuve (code actuel :
-- PorteeDesAdministrateurs::effacer, puis AffectationsDesMembres::ecrire).
CREATE TABLE affectations (
  id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  societe_id bigint NOT NULL REFERENCES societes (id) ON DELETE RESTRICT,
  user_id bigint NOT NULL,
  etablissement_id bigint,
  role text CONSTRAINT affectations_role_connu CHECK (role IN ('responsable', 'vendeur', 'observateur')),
  created_at timestamptz NOT NULL DEFAULT now(),
  CONSTRAINT affectations_user_fk FOREIGN KEY (societe_id, user_id) REFERENCES users (societe_id, id) ON DELETE RESTRICT,
  CONSTRAINT affectations_etablissement_fk FOREIGN KEY (societe_id, etablissement_id) REFERENCES etablissements (societe_id, id) ON DELETE RESTRICT,
  CONSTRAINT affectations_user_etablissement_unique UNIQUE (user_id, etablissement_id));
CREATE UNIQUE INDEX affectations_une_globale ON affectations (user_id) WHERE etablissement_id IS NULL;
CREATE UNIQUE INDEX affectations_un_etablissement_par_membre ON affectations (user_id) WHERE role IS NOT NULL;
GRANT SELECT ON affectations TO piliqi_app, piliqi_controle;
""")

# 2. garde commune de l'auteur
rep("""-- Garde commune (squelette : elle appartient à commun/tables-de-la-base) : aucun compte de l'expert-comptable
-- déclaré n'écrit dans une table d'un établissement (cabinets.md). Le compte d'un cabinet appartient à une
-- autre société : la clé composée (societe_id, auteur) le refuse déjà.
CREATE OR REPLACE FUNCTION garde_auteur_de_l_etablissement() RETURNS trigger
LANGUAGE plpgsql SECURITY INVOKER
SET search_path = pg_catalog, public, pg_temp
AS $$
DECLARE v_auteur bigint := (to_jsonb(NEW) ->> TG_ARGV[0])::bigint;
BEGIN
  IF v_auteur IS NOT NULL AND EXISTS (SELECT 1 FROM users u WHERE u.societe_id = NEW.societe_id AND u.id = v_auteur AND u.role_societe = 'expert_comptable') THEN
    RAISE EXCEPTION '%: un compte de l''expert-comptable déclaré n''écrit jamais dans un établissement', TG_TABLE_NAME USING ERRCODE = 'P0001';
  END IF;
  RETURN NEW;
END $$;""",
    """-- Garde commune (squelette : elle appartient à commun/tables-de-la-base) : l'auteur d'une ligne d'un établissement
-- est un compte qui y écrit (comptes-et-equipe.md:72 ; protocole, point 2) : un membre de cet établissement (son
-- affectation à un rôle), un administrateur qui l'a dans sa portée (affectation sans rôle, de tous les établissements
-- ou de celui-ci), un membre du cabinet affecté à cet établissement de son cabinet (cabinets.md:25), ou le propriétaire ;
-- jamais un compte de l'expert-comptable déclaré, ni un compte d'une autre société (la clé composée le refuse aussi).
-- Vérification positive : une affectation que la sécurité des lignes cacherait vaut refus, jamais accord. Le compte
-- se verrouille d'abord en partage de clé : un changement de rôle, qui verrouille le compte FOR UPDATE, attend
-- l'écriture en cours, ou l'écriture attend le changement et lit alors les affectations nouvelles. La vente du
-- propriétaire (« Je vends moi-même ici ») se garde dans factures_garde_emission, le seul geste qui vend.
CREATE OR REPLACE FUNCTION garde_auteur_de_l_etablissement() RETURNS trigger
LANGUAGE plpgsql SECURITY INVOKER
SET search_path = pg_catalog, public, pg_temp
AS $$
DECLARE v_auteur bigint := (to_jsonb(NEW) ->> TG_ARGV[0])::bigint; v_role text;
BEGIN
  IF v_auteur IS NULL THEN RETURN NEW; END IF;
  SELECT u.role_societe INTO v_role FROM users u WHERE u.societe_id = NEW.societe_id AND u.id = v_auteur FOR KEY SHARE;
  IF v_role = 'expert_comptable' THEN
    RAISE EXCEPTION '%: un compte de l''expert-comptable déclaré n''écrit jamais dans un établissement', TG_TABLE_NAME USING ERRCODE = 'P0001';
  END IF;
  IF v_role = 'proprietaire'
     OR (v_role = 'membre' AND EXISTS (SELECT 1 FROM affectations a WHERE a.societe_id = NEW.societe_id AND a.user_id = v_auteur
                                        AND a.role IS NOT NULL AND a.etablissement_id = NEW.etablissement_id))
     OR (v_role = 'administrateur' AND EXISTS (SELECT 1 FROM affectations a WHERE a.societe_id = NEW.societe_id AND a.user_id = v_auteur
                                        AND a.role IS NULL AND (a.etablissement_id IS NULL OR a.etablissement_id = NEW.etablissement_id)))
     OR (v_role = 'membre_cabinet' AND EXISTS (SELECT 1 FROM affectations a WHERE a.societe_id = NEW.societe_id AND a.user_id = v_auteur
                                        AND a.role IS NULL AND a.etablissement_id = NEW.etablissement_id)) THEN
    RETURN NEW;
  END IF;
  RAISE EXCEPTION '%: ce compte n''écrit pas dans cet établissement (membre d''un autre établissement, hors de la portée de l''administrateur, ou compte d''une autre société)', TG_TABLE_NAME USING ERRCODE = 'P0001';
END $$;""")

# 3. factures_auteur aussi au changement de l'auteur d'un brouillon
rep("CREATE TRIGGER factures_auteur BEFORE INSERT ON factures FOR EACH ROW EXECUTE FUNCTION garde_auteur_de_l_etablissement('cree_par');",
    "CREATE TRIGGER factures_auteur BEFORE INSERT OR UPDATE OF cree_par ON factures FOR EACH ROW EXECUTE FUNCTION garde_auteur_de_l_etablissement('cree_par');")

# 4. données : vendeur de A2 et affectations de chaque auteur, avant la première écriture
rep("""  (1, 'membre', 'Vendeur A'), (1, 'proprietaire', 'Propriétaire A'), (1, 'expert_comptable', 'Comptable déclaré'), (2, 'membre', 'Vendeur B');  -- 1..4
""", """  (1, 'membre', 'Vendeur A'), (1, 'proprietaire', 'Propriétaire A'), (1, 'expert_comptable', 'Comptable déclaré'), (2, 'membre', 'Vendeur B'),
  (1, 'membre', 'Vendeur A2');  -- 1..5
-- Affectations (squelette d'etablissement/equipe-de-l-etablissement) : chaque membre dans son seul établissement
INSERT INTO affectations (societe_id, user_id, etablissement_id, role) VALUES (1, 1, 1, 'vendeur'), (2, 4, 3, 'vendeur'), (1, 5, 2, 'vendeur');
""")

# 5. l'essai d'isolation « B prend un vendeur de A » : la garde refuse d'abord ; la clé, à la fin, garde désactivée
rep("""VALUES (2, 3, 'ticket', 'particulier', 6, 1, 'X')$$, 'factures_cree_par_fk', 'B prend un vendeur de A (clé (societe""",
    """VALUES (2, 3, 'ticket', 'particulier', 6, 1, 'X')$$, 'n''écrit pas dans cet établissement', 'B prend un vendeur de A (garde de l''auteur ; la clé (societe""")

rep("""SELECT essai.refus($$INSERT INTO factures (societe_id, etablissement_id, nature_document, type_client, client_id, cree_par, cree_par_nom) VALUES (1, 2, 'facture', 'particulier', 1, 1, 'X')$$, 'A2 vise un client de A (clé composée)');""",
    """SELECT essai.refus_motif($$INSERT INTO factures (societe_id, etablissement_id, nature_document, type_client, client_id, cree_par, cree_par_nom) VALUES (1, 2, 'facture', 'particulier', 1, 5, 'Vendeur A2')$$, 'factures_client_fk', 'A2 vise un client de A (clé composée ; auteur : le vendeur de A2)');""")

# 6. comptes du cabinet : membre_cabinet (cahier/2), le chef de mission affecté à l'établissement du cabinet
rep("""INSERT INTO users (societe_id, role_societe, name) VALUES (:cab, 'membre', 'Chef de mission') RETURNING id AS u_chef \\gset
INSERT INTO users (societe_id, role_societe, name) VALUES (:cab, 'membre', 'Assistant') RETURNING id AS u_assistant \\gset
INSERT INTO users (societe_id, role_societe, name) VALUES (:cab, 'membre', 'Hors de l''équipe') RETURNING id AS u_hors \\gset
""", """INSERT INTO users (societe_id, role_societe, name) VALUES (:cab, 'membre_cabinet', 'Chef de mission') RETURNING id AS u_chef \\gset
INSERT INTO users (societe_id, role_societe, name) VALUES (:cab, 'membre_cabinet', 'Assistant') RETURNING id AS u_assistant \\gset
INSERT INTO users (societe_id, role_societe, name) VALUES (:cab, 'membre_cabinet', 'Hors de l''équipe') RETURNING id AS u_hors \\gset
INSERT INTO affectations (societe_id, user_id, etablissement_id, role) VALUES (:cab, :u_chef, :etab_cab, NULL);
""")

# 7. volume : les factures de A2 sont au nom du vendeur de A2
rep("""SELECT 1, CASE WHEN g % 3 = 0 THEN 2 ELSE 1 END, CASE WHEN g % 50 = 0 THEN 'ticket' ELSE 'facture' END, 'particulier', CASE WHEN g % 3 = 0 THEN 5 ELSE 4 END, 1, 'Vendeur A', 'Client ' || g, now() FROM generate_series(1, 30000) g;""",
    """SELECT 1, CASE WHEN g % 3 = 0 THEN 2 ELSE 1 END, CASE WHEN g % 50 = 0 THEN 'ticket' ELSE 'facture' END, 'particulier', CASE WHEN g % 3 = 0 THEN 5 ELSE 4 END,
  CASE WHEN g % 3 = 0 THEN 5 ELSE 1 END, CASE WHEN g % 3 = 0 THEN 'Vendeur A2' ELSE 'Vendeur A' END, 'Client ' || g, now() FROM generate_series(1, 30000) g;""")

# 8. vendeur V : son affectation dans A
rep("""INSERT INTO users (societe_id, role_societe, name) VALUES (1, 'membre', 'Vendeur V') RETURNING id AS vendeur_v \\gset
""", """INSERT INTO users (societe_id, role_societe, name) VALUES (1, 'membre', 'Vendeur V') RETURNING id AS vendeur_v \\gset
INSERT INTO affectations (societe_id, user_id, etablissement_id, role) VALUES (1, :vendeur_v, 1, 'vendeur');
""")

# 9. vérification de la nuit : clé de sa portée (chaque table), requête datée, visa d'un bordereau annulé
rep("""    SELECT count(*) INTO n FROM pg_class c WHERE c.relname = t AND NOT (c.relrowsecurity AND c.relforcerowsecurity);
    IF n <> 0 THEN RAISE EXCEPTION 'verifier-isolation : % sans sécurité des lignes forcée', t; END IF;
  END LOOP;""", """    SELECT count(*) INTO n FROM pg_class c WHERE c.relname = t AND NOT (c.relrowsecurity AND c.relforcerowsecurity);
    IF n <> 0 THEN RAISE EXCEPTION 'verifier-isolation : % sans sécurité des lignes forcée', t; END IF;
    -- Clé de sa portée (cahier/2) : une clé validée vers etablissements
    EXECUTE format('SELECT count(*) FROM (SELECT %L AS t WHERE NOT EXISTS (SELECT 1 FROM pg_constraint c WHERE c.conrelid = %L::regclass AND c.contype = ''f'' AND c.confrelid = ''etablissements''::regclass AND c.convalidated)) x', t, t) INTO n;
    IF n <> 0 THEN RAISE EXCEPTION 'verifier-isolation : % sans clé validée vers etablissements', t; END IF;
  END LOOP;""")

DATEE = """(SELECT count(*) FROM factures t JOIN affectations a ON a.societe_id = t.societe_id AND a.user_id = t.cree_par AND a.role IS NOT NULL WHERE a.etablissement_id <> t.etablissement_id AND t.created_at >= a.created_at)
  + (SELECT count(*) FROM preuves_operation t JOIN affectations a ON a.societe_id = t.societe_id AND a.user_id = t.note_par AND a.role IS NOT NULL WHERE a.etablissement_id <> t.etablissement_id AND t.created_at >= a.created_at)
  + (SELECT count(*) FROM annulations_preuve_operation t JOIN affectations a ON a.societe_id = t.societe_id AND a.user_id = t.annulee_par AND a.role IS NOT NULL WHERE a.etablissement_id <> t.etablissement_id AND t.created_at >= a.created_at)
  + (SELECT count(*) FROM bordereaux_detaxe t JOIN affectations a ON a.societe_id = t.societe_id AND a.user_id = t.note_par AND a.role IS NOT NULL WHERE a.etablissement_id <> t.etablissement_id AND t.created_at >= a.created_at)
  + (SELECT count(*) FROM annulations_bordereau_detaxe t JOIN affectations a ON a.societe_id = t.societe_id AND a.user_id = t.annulee_par AND a.role IS NOT NULL WHERE a.etablissement_id <> t.etablissement_id AND t.created_at >= a.created_at)
  + (SELECT count(*) FROM visas_detaxe t JOIN affectations a ON a.societe_id = t.societe_id AND a.user_id = t.note_par AND a.role IS NOT NULL WHERE a.etablissement_id <> t.etablissement_id AND t.created_at >= a.created_at)"""
VISA = """(SELECT count(*) FROM visas_detaxe v JOIN annulations_bordereau_detaxe t ON t.etablissement_id = v.etablissement_id AND t.bordereau_detaxe_id = v.bordereau_detaxe_id WHERE v.created_at > t.created_at)"""

rep("""  + (SELECT count(*) FROM visas_detaxe v JOIN users u ON u.id = v.note_par WHERE u.societe_id <> v.societe_id OR u.role_societe = 'expert_comptable'), 0, 'verifier : détaxe');
""", """  + (SELECT count(*) FROM visas_detaxe v JOIN users u ON u.id = v.note_par WHERE u.societe_id <> v.societe_id OR u.role_societe = 'expert_comptable'), 0, 'verifier : détaxe');
-- Compte cité : un membre l'est de cet établissement, depuis qu'il en est membre (comptes-et-equipe.md:72, :77)
SELECT essai.egal(""" + DATEE + """, 0, 'verifier : auteur membre de son établissement (requête datée, six tables)');
-- Visa d'un bordereau annulé par l'établissement (cahier/2)
SELECT essai.egal(""" + VISA + """, 0, 'verifier : aucun visa après l''annulation de son bordereau');
""")

# 10. nouvelle section, à la fin (ses refus prennent des valeurs d'identité : rien ne la suit qui en dépende)
FIN = r"""
\echo '--- Auteur d''une ligne : un compte de cet établissement (comptes-et-equipe.md:72, :77 ; garde_auteur_de_l_etablissement) ---'
RESET ROLE;
INSERT INTO users (societe_id, role_societe, name) VALUES (1, 'administrateur', 'Administrateur de tous') RETURNING id AS adm_tous \gset
INSERT INTO users (societe_id, role_societe, name) VALUES (1, 'administrateur', 'Administrateur de A') RETURNING id AS adm_a \gset
INSERT INTO users (societe_id, role_societe, name) VALUES (1, 'administrateur', 'Administrateur X') RETURNING id AS adm_x \gset
INSERT INTO users (societe_id, role_societe, name) VALUES (1, 'administrateur', 'Administrateur Y') RETURNING id AS adm_y \gset
INSERT INTO users (societe_id, role_societe, name) VALUES (1, 'administrateur', 'Administrateur Z') RETURNING id AS adm_z \gset
INSERT INTO users (societe_id, role_societe, name) VALUES (1, 'administrateur', 'Administrateur W1') RETURNING id AS adm_w1 \gset
INSERT INTO users (societe_id, role_societe, name) VALUES (1, 'administrateur', 'Administrateur W2') RETURNING id AS adm_w2 \gset
INSERT INTO affectations (societe_id, user_id, etablissement_id, role) VALUES
  (1, :adm_tous, NULL, NULL), (1, :adm_a, 1, NULL), (1, :adm_x, NULL, NULL), (1, :adm_y, NULL, NULL), (1, :adm_z, NULL, NULL), (1, :adm_w1, NULL, NULL), (1, :adm_w2, NULL, NULL);
SELECT id AS bdx1 FROM bordereaux_detaxe WHERE etablissement_id = 1 AND numero = 'BDX-1' \gset
SELECT id AS preuve_annulable FROM preuves_operation WHERE etablissement_id = 1 AND reference = '26FR0001' \gset
SET ROLE piliqi_app;
SELECT set_config('piliqi.societe_id', '1', false), set_config('piliqi.etablissement_id', '1', false),
       set_config('piliqi.etablissements_lisibles', '1,2', false), set_config('piliqi.etablissements_ecriture', '1,2', false);
\echo 'Refusés : un vendeur de A2 cité dans A, sur chacune des six tables qui nomment un auteur'
SELECT essai.refus_motif($$INSERT INTO factures (societe_id, etablissement_id, nature_document, type_client, client_id, cree_par, cree_par_nom) VALUES (1, 1, 'facture', 'particulier', 1, 5, 'Vendeur A2')$$,
  'n''écrit pas dans cet établissement', 'facture de A au nom d''un vendeur de A2');
SELECT essai.refus_motif($$INSERT INTO preuves_operation (societe_id, etablissement_id, facture_id, type, reference, date_document, emetteur, note_par, note_par_nom) VALUES (1, 1, 1, 'mrn', '26FR0002', '2026-12-01', 'Douane', 5, 'Vendeur A2')$$,
  'n''écrit pas dans cet établissement', 'preuve de A notée par un vendeur de A2');
SELECT essai.refus_motif(format($$INSERT INTO annulations_preuve_operation (societe_id, etablissement_id, preuve_operation_id, motif, annulee_par, annulee_par_nom) VALUES (1, 1, %s, 'Erreur', 5, 'Vendeur A2')$$, :preuve_annulable),
  'n''écrit pas dans cet établissement', 'annulation d''une preuve de A par un vendeur de A2');
SELECT essai.refus_motif($$INSERT INTO bordereaux_detaxe (societe_id, etablissement_id, numero, total_ttc, premier_ticket_le, dernier_ticket_le, visa_au_plus_tard_le, note_par, note_par_nom) VALUES (1, 1, 'BDX-AUT', 100, '2026-12-01', '2026-12-01', '2027-03-31', 5, 'Vendeur A2')$$,
  'n''écrit pas dans cet établissement', 'bordereau de A noté par un vendeur de A2');
SELECT essai.refus_motif(format($$INSERT INTO annulations_bordereau_detaxe (societe_id, etablissement_id, bordereau_detaxe_id, date_annulation, annulee_par, annulee_par_nom) VALUES (1, 1, %s, (now() AT TIME ZONE 'Europe/Paris')::date, 5, 'Vendeur A2')$$, :bdx1),
  'n''écrit pas dans cet établissement', 'annulation d''un bordereau de A par un vendeur de A2');
SELECT essai.refus_motif(format($$INSERT INTO visas_detaxe (societe_id, etablissement_id, bordereau_detaxe_id, date_visa, note_par, note_par_nom) VALUES (1, 1, %s, (now() AT TIME ZONE 'Europe/Paris')::date, 5, 'Vendeur A2')$$, :bdx1),
  'n''écrit pas dans cet établissement', 'visa d''un bordereau de A par un vendeur de A2');
\echo 'Acceptés dans A : vendeur de A, administrateur de tous, administrateur de A ; refusé : administrateur de A dans A2'
INSERT INTO factures (societe_id, etablissement_id, nature_document, type_client, client_id, cree_par, cree_par_nom, notes) VALUES (1, 1, 'facture', 'particulier', 1, 1, 'Vendeur A', 'auteurs : vendeur de A') RETURNING id AS brouillon_auteur \gset
INSERT INTO factures (societe_id, etablissement_id, nature_document, type_client, client_id, cree_par, cree_par_nom, notes) VALUES (1, 1, 'facture', 'particulier', 1, :adm_tous, 'Administrateur de tous', 'auteurs : administrateur de tous dans A');
INSERT INTO factures (societe_id, etablissement_id, nature_document, type_client, client_id, cree_par, cree_par_nom, notes) VALUES (1, 1, 'facture', 'particulier', 1, :adm_a, 'Administrateur de A', 'auteurs : administrateur de A dans A');
INSERT INTO factures (societe_id, etablissement_id, nature_document, type_client, client_id, cree_par, cree_par_nom, notes) VALUES (1, 2, 'facture', 'particulier', 2, :adm_tous, 'Administrateur de tous', 'auteurs : administrateur de tous dans A2');
SELECT essai.egal((SELECT count(*) FROM factures WHERE notes LIKE 'auteurs : %'), 4, 'vendeur de A et administrateurs de leur portée : quatre brouillons acceptés');
SELECT essai.refus_motif(format($$INSERT INTO factures (societe_id, etablissement_id, nature_document, type_client, client_id, cree_par, cree_par_nom) VALUES (1, 2, 'facture', 'particulier', 2, %s, 'Administrateur de A')$$, :adm_a),
  'n''écrit pas dans cet établissement', 'administrateur de A seul : refusé dans A2, hors de sa portée');
SELECT essai.refus_motif(format($$UPDATE factures SET cree_par = 5, cree_par_nom = 'Vendeur A2' WHERE id = %s$$, :brouillon_auteur),
  'n''écrit pas dans cet établissement', 'auteur d''un brouillon de A changé pour un vendeur de A2');
\echo 'Propriétaire : facture là où il a coché « Je vends moi-même ici » (A2) ; preuve sans la case (A), car noter une preuve ne vend pas'
INSERT INTO factures (societe_id, etablissement_id, nature_document, type_client, client_id, cree_par, cree_par_nom, notes) VALUES (1, 2, 'facture', 'particulier', 2, 2, 'Propriétaire A', 'propriétaire avec la case dans A2');
INSERT INTO preuves_operation (societe_id, etablissement_id, facture_id, type, reference, date_document, emetteur, note_par, note_par_nom) VALUES (1, 1, 1, 'mrn', '26FR0003', '2026-12-01', 'Douane', 2, 'Propriétaire A');
SELECT essai.egal((SELECT count(*) FROM factures WHERE notes = 'propriétaire avec la case dans A2') + (SELECT count(*) FROM preuves_operation WHERE reference = '26FR0003' AND note_par = 2), 2,
  'propriétaire : facture dans A2 (case cochée) et preuve dans A (sans la case) acceptées');
RESET ROLE;
\echo 'Cabinet : le membre du cabinet affecté à l''établissement du cabinet y facture ; un membre sans affectation, non'
SET ROLE piliqi_app;
SELECT set_config('piliqi.societe_id', :'cab', false), set_config('piliqi.etablissement_id', :'etab_cab', false),
       set_config('piliqi.etablissements_lisibles', :'etab_cab', false), set_config('piliqi.etablissements_ecriture', :'etab_cab', false);
INSERT INTO factures (societe_id, etablissement_id, nature_document, type_client, client_id, cree_par, cree_par_nom, notes) VALUES (:cab, :etab_cab, 'facture', 'professionnel', :client_dossier, :u_chef, 'Chef de mission', 'membre du cabinet affecté');
SELECT essai.egal((SELECT count(*) FROM factures WHERE notes = 'membre du cabinet affecté'), 1, 'membre du cabinet affecté à l''établissement de son cabinet : accepté');
SELECT essai.refus_motif(format($$INSERT INTO factures (societe_id, etablissement_id, nature_document, type_client, client_id, cree_par, cree_par_nom) VALUES (%s, %s, 'facture', 'professionnel', %s, %s, 'Hors de l''équipe')$$, :cab, :etab_cab, :client_dossier, :u_hors),
  'n''écrit pas dans cet établissement', 'membre du cabinet sans affectation à cet établissement : refusé');
RESET ROLE;
\echo 'La clé (societe_id, cree_par) refuse aussi, seule, un compte d''une autre société (garde désactivée le temps de l''essai)'
BEGIN;
ALTER TABLE factures DISABLE TRIGGER factures_auteur;
SELECT essai.refus_motif($$INSERT INTO factures (societe_id, etablissement_id, nature_document, type_client, client_id, cree_par, cree_par_nom) VALUES (2, 3, 'ticket', 'particulier', 6, 1, 'X')$$, 'factures_cree_par_fk', 'clé (societe_id, cree_par) : vendeur de la société 1 dans B');
ROLLBACK;

\echo '--- Administrateur devenu membre (comptes-et-equipe.md:77) : ce qu''il a écrit avant n''est pas signalé, la requête est datée ---'
SET ROLE piliqi_app;
SELECT set_config('piliqi.societe_id', '1', false), set_config('piliqi.etablissement_id', '2', false),
       set_config('piliqi.etablissements_lisibles', '1,2', false), set_config('piliqi.etablissements_ecriture', '1,2', false);
INSERT INTO factures (societe_id, etablissement_id, nature_document, type_client, client_id, cree_par, cree_par_nom, notes) VALUES (1, 2, 'facture', 'particulier', 2, :adm_x, 'Administrateur X', 'X administrateur, dans A2');
RESET ROLE;
SELECT pg_sleep(0.02);
-- Changement de rôle (action d'etablissement/equipe-de-l-etablissement) : compte verrouillé, affectations d'administrateur
-- supprimées, affectation de vendeur de A écrite (created_at pris après le verrou), rôle de société changé.
BEGIN;
SELECT 1 AS verrou FROM users WHERE id = :adm_x FOR UPDATE \gset
DELETE FROM affectations WHERE user_id = :adm_x;
INSERT INTO affectations (societe_id, user_id, etablissement_id, role, created_at) VALUES (1, :adm_x, 1, 'vendeur', clock_timestamp());
UPDATE users SET role_societe = 'membre' WHERE id = :adm_x;
COMMIT;
SET ROLE piliqi_controle;
SELECT essai.egal((SELECT count(*) FROM factures t JOIN affectations a ON a.societe_id = t.societe_id AND a.user_id = t.cree_par AND a.role IS NOT NULL
  WHERE a.etablissement_id <> t.etablissement_id AND t.created_at >= a.created_at AND t.cree_par = :adm_x), 0, 'requête datée : la facture de A2 écrite par X administrateur n''est pas signalée');
SELECT essai.egal((SELECT count(*) FROM factures t JOIN affectations a ON a.user_id = t.cree_par AND a.role IS NOT NULL
  WHERE a.etablissement_id <> t.etablissement_id AND t.cree_par = :adm_x), 1, 'contre-essai : la requête de cahier/2, sans date, la signalerait à tort');
RESET ROLE;
SET ROLE piliqi_app;
SELECT essai.refus_motif(format($$INSERT INTO factures (societe_id, etablissement_id, nature_document, type_client, client_id, cree_par, cree_par_nom) VALUES (1, 2, 'facture', 'particulier', 2, %s, 'X')$$, :adm_x),
  'n''écrit pas dans cet établissement', 'X devenu vendeur de A : refusé dans A2');
INSERT INTO factures (societe_id, etablissement_id, nature_document, type_client, client_id, cree_par, cree_par_nom, notes) VALUES (1, 1, 'facture', 'particulier', 1, :adm_x, 'X', 'X vendeur, dans A');
SELECT essai.egal((SELECT count(*) FROM factures WHERE notes = 'X vendeur, dans A'), 1, 'X devenu vendeur de A : accepté dans A');
RESET ROLE;

\echo '--- Défauts glissés exprès (superutilisateur, déclencheurs et clés désactivés, puis annulés) : chaque requête les trouve ---'
BEGIN;
SET LOCAL session_replication_role = replica;
INSERT INTO factures (societe_id, etablissement_id, nature_document, type_client, client_id, cree_par, cree_par_nom) VALUES (1, 2, 'facture', 'particulier', 2, :adm_x, 'X');
INSERT INTO preuves_operation (societe_id, etablissement_id, facture_id, type, reference, date_document, emetteur, note_par, note_par_nom) VALUES (1, 1, 1, 'mrn', 'GLISSEE', '2026-12-01', 'Douane', 5, 'Vendeur A2');
INSERT INTO annulations_preuve_operation (societe_id, etablissement_id, preuve_operation_id, motif, annulee_par, annulee_par_nom)
  SELECT 1, 1, id, 'Glissée', 5, 'Vendeur A2' FROM preuves_operation WHERE reference = 'GLISSEE';
INSERT INTO bordereaux_detaxe (societe_id, etablissement_id, numero, total_ttc, premier_ticket_le, dernier_ticket_le, visa_au_plus_tard_le, note_par, note_par_nom) VALUES (1, 1, 'BDX-GLISSE', 100, '2026-12-01', '2026-12-01', '2027-03-31', 5, 'Vendeur A2');
INSERT INTO annulations_bordereau_detaxe (societe_id, etablissement_id, bordereau_detaxe_id, date_annulation, annulee_par, annulee_par_nom, created_at)
  SELECT 1, 1, id, '2026-12-01', 1, 'Vendeur A', now() - interval '1 minute' FROM bordereaux_detaxe WHERE numero = 'BDX-GLISSE';
INSERT INTO visas_detaxe (societe_id, etablissement_id, bordereau_detaxe_id, date_visa, note_par, note_par_nom) SELECT 1, 1, id, '2026-12-01', 5, 'Vendeur A2' FROM bordereaux_detaxe WHERE numero = 'BDX-GLISSE';
INSERT INTO factures (societe_id, etablissement_id, nature_document, type_client, client_id, cree_par, cree_par_nom) VALUES (1, 1, 'facture', 'particulier', 1, 3, 'Comptable déclaré');
SET LOCAL session_replication_role = origin;
SET LOCAL ROLE piliqi_controle;
SELECT essai.egal((SELECT count(*) FROM factures t JOIN affectations a ON a.societe_id = t.societe_id AND a.user_id = t.cree_par AND a.role IS NOT NULL WHERE a.etablissement_id <> t.etablissement_id AND t.created_at >= a.created_at), 1, 'requête datée : facture de A2 écrite par X devenu vendeur de A, trouvée');
SELECT essai.egal((SELECT count(*) FROM preuves_operation t JOIN affectations a ON a.societe_id = t.societe_id AND a.user_id = t.note_par AND a.role IS NOT NULL WHERE a.etablissement_id <> t.etablissement_id AND t.created_at >= a.created_at), 1, 'requête datée : preuve de A notée par un vendeur de A2, trouvée');
SELECT essai.egal((SELECT count(*) FROM annulations_preuve_operation t JOIN affectations a ON a.societe_id = t.societe_id AND a.user_id = t.annulee_par AND a.role IS NOT NULL WHERE a.etablissement_id <> t.etablissement_id AND t.created_at >= a.created_at), 1, 'requête datée : annulation de preuve, trouvée');
SELECT essai.egal((SELECT count(*) FROM bordereaux_detaxe t JOIN affectations a ON a.societe_id = t.societe_id AND a.user_id = t.note_par AND a.role IS NOT NULL WHERE a.etablissement_id <> t.etablissement_id AND t.created_at >= a.created_at), 1, 'requête datée : bordereau, trouvé');
SELECT essai.egal((SELECT count(*) FROM annulations_bordereau_detaxe t JOIN affectations a ON a.societe_id = t.societe_id AND a.user_id = t.annulee_par AND a.role IS NOT NULL WHERE a.etablissement_id <> t.etablissement_id AND t.created_at >= a.created_at), 0, 'requête datée : annulation de bordereau par un vendeur de A dans A, non signalée');
SELECT essai.egal((SELECT count(*) FROM visas_detaxe t JOIN affectations a ON a.societe_id = t.societe_id AND a.user_id = t.note_par AND a.role IS NOT NULL WHERE a.etablissement_id <> t.etablissement_id AND t.created_at >= a.created_at), 1, 'requête datée : visa, trouvé');
SELECT essai.egal(""" + VISA + """, 1, 'visa d''un bordereau annulé avant lui : trouvé');
SELECT essai.egal((SELECT count(*) FROM factures f JOIN users u ON u.id = f.cree_par WHERE u.societe_id <> f.societe_id OR u.role_societe = 'expert_comptable'), 1, 'compte cité : facture au nom de l''expert-comptable déclaré, trouvée');
ROLLBACK;
BEGIN;
SET LOCAL session_replication_role = replica;
INSERT INTO annulations_bordereau_detaxe (societe_id, etablissement_id, bordereau_detaxe_id, date_annulation, annulee_par, annulee_par_nom, created_at)
  SELECT 1, 1, b.id, '2026-12-01', 5, 'Vendeur A2', now() FROM bordereaux_detaxe b WHERE b.etablissement_id = 1
    AND NOT EXISTS (SELECT 1 FROM annulations_bordereau_detaxe a WHERE a.etablissement_id = b.etablissement_id AND a.bordereau_detaxe_id = b.id) ORDER BY b.id LIMIT 1;
SET LOCAL session_replication_role = origin;
SELECT essai.egal((SELECT count(*) FROM annulations_bordereau_detaxe t JOIN affectations a ON a.societe_id = t.societe_id AND a.user_id = t.annulee_par AND a.role IS NOT NULL WHERE a.etablissement_id <> t.etablissement_id AND t.created_at >= a.created_at), 1, 'requête datée : annulation de bordereau par un vendeur de A2, trouvée');
ROLLBACK;
BEGIN;
ALTER TABLE lignes_facture DROP CONSTRAINT lignes_facture_etablissement_fk;
SELECT essai.egal((SELECT count(*) FROM (SELECT 'lignes_facture' AS t WHERE NOT EXISTS (SELECT 1 FROM pg_constraint c WHERE c.conrelid = 'lignes_facture'::regclass AND c.contype = 'f'
  AND c.confrelid = 'etablissements'::regclass AND c.convalidated)) x), 1, 'clé de sa portée : table sans clé vers etablissements, trouvée');
ROLLBACK;

\echo '--- Concurrence : écriture d''un administrateur pendant son passage à membre (groupe concurrence) ---'
SELECT essai.dblink_connect('autre', format('host=%s port=%s dbname=postgres user=postgres', :'sock', :'port'));
-- 1. Le changement de rôle d'Y tient le verrou : l'écriture d'Y dans A2 l'attend, puis est refusée.
SELECT essai.dblink_exec('autre', 'BEGIN');
SELECT essai.dblink_exec('autre', format('DO $x$ BEGIN PERFORM 1 FROM public.users WHERE id = %s FOR UPDATE; END $x$', :adm_y));
SELECT essai.dblink_exec('autre', format('DELETE FROM public.affectations WHERE user_id = %s', :adm_y));
SELECT essai.dblink_exec('autre', format('INSERT INTO public.affectations (societe_id, user_id, etablissement_id, role, created_at) VALUES (1, %s, 1, %L, clock_timestamp())', :adm_y, 'vendeur'));
SELECT essai.dblink_exec('autre', format('UPDATE public.users SET role_societe = %L WHERE id = %s', 'membre', :adm_y));
SET ROLE piliqi_app;
SET lock_timeout = '300ms';
SELECT essai.refus_motif(format($$INSERT INTO factures (societe_id, etablissement_id, nature_document, type_client, client_id, cree_par, cree_par_nom) VALUES (1, 2, 'facture', 'particulier', 2, %s, 'Y')$$, :adm_y),
  'lock timeout', 'écriture d''Y pendant son changement de rôle : elle attend le verrou du compte');
RESET lock_timeout;
RESET ROLE;
SELECT essai.dblink_exec('autre', 'COMMIT');
SET ROLE piliqi_app;
SELECT essai.refus_motif(format($$INSERT INTO factures (societe_id, etablissement_id, nature_document, type_client, client_id, cree_par, cree_par_nom) VALUES (1, 2, 'facture', 'particulier', 2, %s, 'Y')$$, :adm_y),
  'n''écrit pas dans cet établissement', 'après le changement validé : Y, vendeur de A, refusé dans A2');
RESET ROLE;
-- 2. L'écriture de Z tient le verrou : le changement de rôle de Z l'attend ; l'écriture, d'avant le changement, n'est pas signalée.
BEGIN;
SET LOCAL ROLE piliqi_app;
INSERT INTO factures (societe_id, etablissement_id, nature_document, type_client, client_id, cree_par, cree_par_nom, notes) VALUES (1, 2, 'facture', 'particulier', 2, :adm_z, 'Z', 'Z administrateur, dans A2');
RESET ROLE;
SELECT essai.egal((SELECT CASE WHEN essai.dblink_exec('autre', format('SET lock_timeout = %L; DO $x$ BEGIN PERFORM 1 FROM public.users WHERE id = %s FOR UPDATE; END $x$', '300ms', :adm_z), false) = 'ERROR'
  AND essai.dblink_error_message('autre') ILIKE '%lock timeout%' THEN 1 ELSE 0 END), 1, 'changement de rôle de Z pendant son écriture : il attend le verrou du compte');
COMMIT;
SELECT essai.dblink_exec('autre', format('RESET lock_timeout; BEGIN; SELECT 1 FROM public.users WHERE id = %s FOR UPDATE; DELETE FROM public.affectations WHERE user_id = %s;'
  ' INSERT INTO public.affectations (societe_id, user_id, etablissement_id, role, created_at) VALUES (1, %s, 1, %L, clock_timestamp()); UPDATE public.users SET role_societe = %L WHERE id = %s; COMMIT',
  :adm_z, :adm_z, :adm_z, 'vendeur', 'membre', :adm_z));
SET ROLE piliqi_controle;
SELECT essai.egal((SELECT count(*) FROM factures t JOIN affectations a ON a.societe_id = t.societe_id AND a.user_id = t.cree_par AND a.role IS NOT NULL
  WHERE a.etablissement_id <> t.etablissement_id AND t.created_at >= a.created_at AND t.cree_par = :adm_z), 0, 'Z : écriture faite avant le changement, non signalée');
RESET ROLE;
-- 3. Course : la transaction du changement commence avant l'écriture et prend le verrou après elle. Avec created_at =
--    now() (début de cette transaction), l'écriture serait signalée à tort (W1) ; avec clock_timestamp() pris après le
--    verrou, jamais (W2). D'où la demande faite à etablissement/equipe-de-l-etablissement (section 9).
SELECT essai.dblink_exec('autre', 'BEGIN');
SELECT essai.dblink_exec('autre', 'DO $x$ BEGIN PERFORM pg_sleep(0.05); END $x$');
BEGIN;
SET LOCAL ROLE piliqi_app;
INSERT INTO factures (societe_id, etablissement_id, nature_document, type_client, client_id, cree_par, cree_par_nom, notes) VALUES (1, 2, 'facture', 'particulier', 2, :adm_w1, 'W1', 'W1 administrateur, dans A2');
RESET ROLE;
SELECT essai.dblink_send_query('autre', format('DO $x$ BEGIN PERFORM 1 FROM public.users WHERE id = %s FOR UPDATE; DELETE FROM public.affectations WHERE user_id = %s;'
  ' INSERT INTO public.affectations (societe_id, user_id, etablissement_id, role, created_at) VALUES (1, %s, 1, %L, now()); UPDATE public.users SET role_societe = %L WHERE id = %s; END $x$',
  :adm_w1, :adm_w1, :adm_w1, 'vendeur', 'membre', :adm_w1));
COMMIT;
SELECT * FROM essai.dblink_get_result('autre') AS r(etat text);
SELECT * FROM essai.dblink_get_result('autre') AS r(etat text);
SELECT essai.dblink_exec('autre', 'COMMIT');
SELECT essai.dblink_exec('autre', 'BEGIN');
SELECT essai.dblink_exec('autre', 'DO $x$ BEGIN PERFORM pg_sleep(0.05); END $x$');
BEGIN;
SET LOCAL ROLE piliqi_app;
INSERT INTO factures (societe_id, etablissement_id, nature_document, type_client, client_id, cree_par, cree_par_nom, notes) VALUES (1, 2, 'facture', 'particulier', 2, :adm_w2, 'W2', 'W2 administrateur, dans A2');
RESET ROLE;
SELECT essai.dblink_send_query('autre', format('DO $x$ BEGIN PERFORM 1 FROM public.users WHERE id = %s FOR UPDATE; DELETE FROM public.affectations WHERE user_id = %s;'
  ' INSERT INTO public.affectations (societe_id, user_id, etablissement_id, role, created_at) VALUES (1, %s, 1, %L, clock_timestamp()); UPDATE public.users SET role_societe = %L WHERE id = %s; END $x$',
  :adm_w2, :adm_w2, :adm_w2, 'vendeur', 'membre', :adm_w2));
COMMIT;
SELECT * FROM essai.dblink_get_result('autre') AS r(etat text);
SELECT * FROM essai.dblink_get_result('autre') AS r(etat text);
SELECT essai.dblink_exec('autre', 'COMMIT');
SELECT essai.dblink_disconnect('autre');
SET ROLE piliqi_controle;
SELECT essai.egal((SELECT count(*) FROM factures t JOIN affectations a ON a.societe_id = t.societe_id AND a.user_id = t.cree_par AND a.role IS NOT NULL
  WHERE a.etablissement_id <> t.etablissement_id AND t.created_at >= a.created_at AND t.cree_par = :adm_w1), 1, 'W1 : affectation datée par now() (début de sa transaction) : écriture signalée à tort');
SELECT essai.egal((SELECT count(*) FROM factures t JOIN affectations a ON a.societe_id = t.societe_id AND a.user_id = t.cree_par AND a.role IS NOT NULL
  WHERE a.etablissement_id <> t.etablissement_id AND t.created_at >= a.created_at AND t.cree_par = :adm_w2), 0, 'W2 : affectation datée par clock_timestamp() après le verrou : rien de signalé');
RESET ROLE;
-- L'affectation de W1 redatée comme le veut la demande (clock_timestamp() après le verrou), pour le contrôle final.
UPDATE affectations SET created_at = clock_timestamp() WHERE user_id = :adm_w1;
SET ROLE piliqi_controle;
SELECT essai.egal(""" + DATEE + """, 0, 'verifier, fin de l''essai : requête datée, six tables, toute la base');
SELECT essai.egal(""" + VISA + """, 0, 'verifier, fin de l''essai : aucun visa après l''annulation de son bordereau');
RESET ROLE;
\echo '=== Essais : tous passés ==='
"""
rep("\\echo '=== Essais : tous passés ==='\n", FIN.lstrip('\n'))

open(F, 'w', encoding='utf-8').write(t)
print('essai mis à jour :', len(t), 'caractères')
