"""Tour 4, seconde passe : sécurité des lignes des squelettes users et affectations (le verrou FOR KEY SHARE passe par la
politique UPDATE), garde d'émission de l'expert-comptable essayée seule, date de l'annulation d'un bordereau prise après
le verrou des tickets, course visa contre annulation. Chaque remplacement doit trouver son texte exactement une fois."""
import sys

F = '/tmp/claude-0/s/776445562285/scratchpad/plan-parties/travail/factures-correction-2/tour-4/essai-factures.sql'
t = open(F, encoding='utf-8').read()


def rep(avant, apres, n=1):
    global t
    k = t.count(avant)
    if k != n:
        sys.exit(f'{k} occurrence(s) au lieu de {n} : {avant[:90]!r}')
    t = t.replace(avant, apres)


CTX = "NULLIF(current_setting('piliqi.societe_id', true), '')::bigint"

# 1. sécurité des lignes des deux squelettes
rep("""GRANT SELECT ON affectations TO piliqi_app, piliqi_controle;
""", """GRANT SELECT ON affectations TO piliqi_app, piliqi_controle;
-- Sécurité des lignes forcée des deux squelettes, comme pour toute table (tables-de-la-base.md) ; leurs parties la
-- posent. Un SELECT ... FOR KEY SHARE de piliqi_app passe par la politique de lecture ET par la politique UPDATE de
-- users : sans cette dernière, la garde de l'auteur ne verrait aucun compte et refuserait tout (contre-essai à la fin).
-- La lecture des affectations par société montre aussi celles d'un administrateur de tous les établissements
-- (etablissement_id vide). Les fonctions SECURITY DEFINER du cabinet lisent users sous le rôle des migrations.
ALTER TABLE users ENABLE ROW LEVEL SECURITY; ALTER TABLE users FORCE ROW LEVEL SECURITY;
ALTER TABLE affectations ENABLE ROW LEVEL SECURITY; ALTER TABLE affectations FORCE ROW LEVEL SECURITY;
CREATE POLICY users_lecture ON users AS PERMISSIVE FOR SELECT TO piliqi_app USING (societe_id = """ + CTX + """);
CREATE POLICY users_verrou ON users AS PERMISSIVE FOR UPDATE TO piliqi_app USING (societe_id = """ + CTX + """) WITH CHECK (societe_id = """ + CTX + """);
CREATE POLICY users_lecture_du_cabinet ON users AS PERMISSIVE FOR SELECT TO piliqi_migrations USING (societe_id = """ + CTX + """);
CREATE POLICY affectations_lecture ON affectations AS PERMISSIVE FOR SELECT TO piliqi_app USING (societe_id = """ + CTX + """);
""")

# 2. expert-comptable déclaré : refusé par la garde de l'auteur, et par factures_garde_emission quand elle est seule
i = t.index("SELECT essai.refus($$UPDATE factures SET cree_par = 3, cree_par_nom = 'Comptable', numero = 'FAC-MTR-2026-000001'")
j = t.index("$$, 'expert-comptable déclaré qui vend');", i)
sql = t[i + len("SELECT essai.refus($$"):j]
ancien = t[i:j + len("$$, 'expert-comptable déclaré qui vend');")]
nouveau = ("SELECT essai.refus_motif($$" + sql + "$$, 'n''écrit jamais dans un établissement', 'expert-comptable déclaré qui vend (garde de l''auteur, la première)');\n"
           "RESET ROLE;\n"
           "BEGIN;\n"
           "ALTER TABLE factures DISABLE TRIGGER factures_auteur;\n"
           "SET LOCAL ROLE piliqi_app;\n"
           "SELECT essai.refus_motif($$" + sql + "$$, 'ne vend jamais', 'expert-comptable déclaré qui vend : factures_garde_emission le refuse aussi, seule (garde de l''auteur ôtée)');\n"
           "ROLLBACK;\n"
           "SET ROLE piliqi_app;")
rep(ancien, nouveau)

# 3. annulation d'un bordereau : date prise après le verrou des tickets
rep("""  PERFORM verrouiller_tickets_du_bordereau(NEW.etablissement_id, NEW.bordereau_detaxe_id);
  SELECT * INTO b FROM bordereaux_detaxe WHERE etablissement_id = NEW.etablissement_id AND id = NEW.bordereau_detaxe_id;
  IF NEW.date_annulation < b.premier_ticket_le""", """  PERFORM verrouiller_tickets_du_bordereau(NEW.etablissement_id, NEW.bordereau_detaxe_id);
  -- Date prise après le verrou : un visa validé pendant que l'annulation attendait le verrou reste daté d'avant elle,
  -- et « Visa d'un bordereau annulé par l'établissement » ne le signale pas (course essayée).
  NEW.created_at := clock_timestamp();
  SELECT * INTO b FROM bordereaux_detaxe WHERE etablissement_id = NEW.etablissement_id AND id = NEW.bordereau_detaxe_id;
  IF NEW.date_annulation < b.premier_ticket_le""")

# 4. contre-essai de la politique UPDATE et course visa contre annulation, avant la déconnexion de la seconde connexion
rep("""SELECT essai.dblink_exec('autre', 'COMMIT');
SELECT essai.dblink_disconnect('autre');
SET ROLE piliqi_controle;""", r"""SELECT essai.dblink_exec('autre', 'COMMIT');
-- 4. Course visa contre annulation d'un bordereau (règle : un avoir sur un ticket visé fait annuler son bordereau,
--    territoires-et-ventes-hors-de-france.md:109). L'annulation commence avant le visa et attend le verrou des tickets.
INSERT INTO bordereaux_detaxe (societe_id, etablissement_id, numero, total_ttc, premier_ticket_le, dernier_ticket_le, visa_au_plus_tard_le, note_par, note_par_nom)
VALUES (1, 1, 'BDX-6', 120000, (now() AT TIME ZONE 'Europe/Paris')::date, (now() AT TIME ZONE 'Europe/Paris')::date,
        (date_trunc('month', (now() AT TIME ZONE 'Europe/Paris')::date::timestamp) + interval '4 months' - interval '1 day')::date, 1, 'Vendeur A') RETURNING id AS bdx6 \gset
INSERT INTO tickets_bordereau_detaxe (societe_id, etablissement_id, bordereau_detaxe_id, facture_id) VALUES (1, 1, :bdx6, 3);
SELECT essai.dblink_exec('autre', 'BEGIN');
SELECT t0 AS debut_annulation FROM essai.dblink('autre', 'SELECT now()') AS r(t0 timestamptz) \gset
SELECT pg_sleep(0.05);
BEGIN;
SET LOCAL ROLE piliqi_app;
INSERT INTO visas_detaxe (societe_id, etablissement_id, bordereau_detaxe_id, date_visa, note_par, note_par_nom) VALUES (1, 1, :bdx6, (now() AT TIME ZONE 'Europe/Paris')::date, 1, 'Vendeur A');
RESET ROLE;
SELECT essai.dblink_send_query('autre', format('INSERT INTO public.annulations_bordereau_detaxe (societe_id, etablissement_id, bordereau_detaxe_id, date_annulation, annulee_par, annulee_par_nom) VALUES (1, 1, %s, (now() AT TIME ZONE %L)::date, 1, %L)',
  :bdx6, 'Europe/Paris', 'Vendeur A'));
SELECT pg_sleep(0.1);
SELECT essai.egal((SELECT count(*) FROM pg_stat_activity WHERE wait_event_type = 'Lock' AND query LIKE 'INSERT INTO public.annulations_bordereau_detaxe%'), 1, 'annulation en attente du verrou des tickets pendant le visa');
COMMIT;
SELECT * FROM essai.dblink_get_result('autre') AS r(etat text);
SELECT * FROM essai.dblink_get_result('autre') AS r(etat text);
SELECT essai.dblink_exec('autre', 'COMMIT');
SET ROLE piliqi_controle;
SELECT essai.egal((SELECT count(*) FROM visas_detaxe v JOIN annulations_bordereau_detaxe a ON a.etablissement_id = v.etablissement_id AND a.bordereau_detaxe_id = v.bordereau_detaxe_id
  WHERE v.bordereau_detaxe_id = :bdx6 AND :'debut_annulation'::timestamptz < v.created_at AND v.created_at < a.created_at), 1,
  'course : avec now() l''annulation serait datée d''avant le visa (signalé à tort) ; datée après le verrou, elle le suit');
SELECT essai.egal((SELECT count(*) FROM visas_detaxe v JOIN annulations_bordereau_detaxe t ON t.etablissement_id = v.etablissement_id AND t.bordereau_detaxe_id = v.bordereau_detaxe_id
  WHERE v.created_at > t.created_at), 0, 'course : « Visa d''un bordereau annulé » ne signale rien');
RESET ROLE;
SELECT essai.dblink_disconnect('autre');
-- 5. Contre-essai : sans la politique UPDATE de users, le verrou de la garde ne voit pas le compte et tout auteur est refusé.
BEGIN;
DROP POLICY users_verrou ON users;
SET LOCAL ROLE piliqi_app;
SELECT essai.refus_motif($$INSERT INTO factures (societe_id, etablissement_id, nature_document, type_client, client_id, cree_par, cree_par_nom) VALUES (1, 1, 'facture', 'particulier', 1, 1, 'Vendeur A')$$,
  'n''écrit pas dans cet établissement', 'sans politique UPDATE sur users : le vendeur de A lui-même est refusé (le verrou passe par elle)');
ROLLBACK;
SET ROLE piliqi_controle;""")

open(F, 'w', encoding='utf-8').write(t)
print('essai mis à jour :', len(t), 'caractères')
