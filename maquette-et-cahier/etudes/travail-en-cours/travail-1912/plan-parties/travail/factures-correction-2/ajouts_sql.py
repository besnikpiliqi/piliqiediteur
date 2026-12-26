"""Ajoute à essai-factures.sql l'index des factures à encaisser d'un vendeur et les plans des trois lectures
fournies à etablissement/tableau-de-bord (DernieresVentes, FacturesAEncaisser, PreuvesEtVisasASuivre).
Chaque remplacement doit trouver son ancre exactement une fois."""
W = '/tmp/claude-0/s/776445562285/scratchpad/plan-parties/travail/factures-correction-2'
t = open(f'{W}/essai-factures.sql', encoding='utf-8').read()


def r(a, b):
    global t
    assert t.count(a) == 1, (t.count(a), a[:80])
    t = t.replace(a, b)


r("CREATE INDEX factures_a_encaisser_idx ON factures (etablissement_id, date_echeance, id) WHERE restant_du > 0 AND numero IS NOT NULL;\n",
  "CREATE INDEX factures_a_encaisser_idx ON factures (etablissement_id, date_echeance, id) WHERE restant_du > 0 AND numero IS NOT NULL;\n"
  "CREATE INDEX factures_a_encaisser_vendeur_idx ON factures (etablissement_id, cree_par, date_echeance, id) WHERE restant_du > 0 AND numero IS NOT NULL;\n")

BLOC = r"""RESET ROLE;
\echo '--- Lectures fournies à etablissement/tableau-de-bord : DernieresVentes, FacturesAEncaisser, PreuvesEtVisasASuivre ---'
-- 3 000 factures émises du vendeur V (une sur dix encore due), posées en superutilisateur hors des gardes d'émission
ALTER TABLE factures DISABLE TRIGGER factures_garde_emission;
INSERT INTO factures (societe_id, etablissement_id, nature_document, type_client, client_id, cree_par, cree_par_nom, client_nom, client_adresse, client_code_postal, client_ville,
  numero, statut, date_emission, jour_emission, date_echeance, categorie_operation, emetteur_denomination, emetteur_siren, etablissement_siret,
  total_ht, total_tva, total_ttc, net_a_payer, total_paye, restant_du)
SELECT 1, 1, 'facture', 'particulier', 1, :vendeur_v, 'Vendeur V', 'Client V', '1 rue des Essais', '75001', 'Paris',
  'FAC-MTR-2019-' || lpad(g::text, 6, '0'), CASE WHEN g % 10 = 0 THEN 'emise' ELSE 'payee' END,
  now() - make_interval(days => 1 + g % 300), ((now() - make_interval(days => 1 + g % 300)) AT TIME ZONE 'Europe/Paris')::date,
  ((now() - make_interval(days => 1 + g % 300)) AT TIME ZONE 'Europe/Paris')::date + 30, 'livraison_de_biens', 'Société A', '123456789', '12345678900011',
  1000, 200, 1200, 1200, CASE WHEN g % 10 = 0 THEN 0 ELSE 1200 END, CASE WHEN g % 10 = 0 THEN 1200 ELSE 0 END
FROM generate_series(1, 3000) g;
ALTER TABLE factures ENABLE TRIGGER factures_garde_emission;
-- 2 000 bordereaux de l'établissement A sur deux ans (délai du visa calculé par sa contrainte)
INSERT INTO bordereaux_detaxe (societe_id, etablissement_id, numero, total_ttc, premier_ticket_le, dernier_ticket_le, visa_au_plus_tard_le, note_par, note_par_nom)
SELECT 1, 1, 'BDX-G' || g, 12000, d, d, (date_trunc('month', d::timestamp) + interval '4 months' - interval '1 day')::date, 1, 'Vendeur A'
FROM (SELECT g, (now() AT TIME ZONE 'Europe/Paris')::date - (g % 700) AS d FROM generate_series(1, 2000) g) x;
ANALYZE factures; ANALYZE bordereaux_detaxe; ANALYZE visas_detaxe; ANALYZE annulations_bordereau_detaxe;
SET ROLE piliqi_app;
SELECT set_config('piliqi.societe_id', '1', false), set_config('piliqi.etablissement_id', '1', false),
       set_config('piliqi.etablissements_lisibles', '1', false), set_config('piliqi.etablissements_ecriture', '1', false);
SELECT essai.plan('SELECT id FROM factures WHERE etablissement_id = 1 AND date_emission IS NOT NULL ORDER BY date_emission DESC, id DESC LIMIT 6',
  'factures_liste_idx', 'DernieresVentes : six derniers documents émis de l''établissement, brouillons sautés par l''index');
SELECT essai.plan(format('SELECT id FROM factures WHERE etablissement_id = 1 AND cree_par = %s AND date_emission IS NOT NULL ORDER BY date_emission DESC, id DESC LIMIT 6', :vendeur_v),
  'factures_vendeur_idx', 'DernieresVentes : d''un vendeur (400 brouillons et 3 000 émises)');
SELECT essai.egal((SELECT count(*) FROM (SELECT id FROM factures WHERE etablissement_id = 1 AND cree_par = :vendeur_v AND date_emission IS NOT NULL ORDER BY date_emission DESC, id DESC LIMIT 6) x),
  6, 'DernieresVentes : six documents émis du vendeur, aucun brouillon');
SELECT essai.plan('SELECT id FROM factures WHERE etablissement_id = 1 AND restant_du > 0 AND numero IS NOT NULL ORDER BY date_echeance, id LIMIT 5',
  'factures_a_encaisser_idx', 'FacturesAEncaisser : cinq premières de l''établissement par échéance');
SELECT essai.plan(format('SELECT id FROM factures WHERE etablissement_id = 1 AND cree_par = %s AND restant_du > 0 AND numero IS NOT NULL ORDER BY date_echeance, id LIMIT 5', :vendeur_v),
  'factures_a_encaisser_vendeur_idx', 'FacturesAEncaisser : d''un vendeur, sur l''index partiel des siennes encore dues');
SELECT essai.egal((SELECT count(*) FROM factures WHERE etablissement_id = 1 AND cree_par = :vendeur_v AND restant_du > 0 AND numero IS NOT NULL),
  300, 'FacturesAEncaisser : 300 factures dues du vendeur sur 3 000 émises');
SELECT essai.plan('SELECT b.id FROM bordereaux_detaxe b WHERE b.etablissement_id = 1
    AND b.visa_au_plus_tard_le BETWEEN (now() AT TIME ZONE ''Europe/Paris'')::date AND (now() AT TIME ZONE ''Europe/Paris'')::date + 30
    AND NOT EXISTS (SELECT 1 FROM visas_detaxe v WHERE v.etablissement_id = b.etablissement_id AND v.bordereau_detaxe_id = b.id)
    AND NOT EXISTS (SELECT 1 FROM annulations_bordereau_detaxe a WHERE a.etablissement_id = b.etablissement_id AND a.bordereau_detaxe_id = b.id)
    ORDER BY b.visa_au_plus_tard_le, b.id LIMIT 5',
  'bordereaux_detaxe_a_viser_idx', 'PreuvesEtVisasASuivre : bordereaux dont le visa approche, sans visa ni annulation');
SELECT essai.egal((SELECT count(*) FROM factures WHERE etablissement_id = 3), 0, 'lectures fournies : rien d''un autre établissement sous la portée de A');
RESET ROLE;
\echo '=== Essais : tous passés ==='
"""
r("RESET ROLE;\n\\echo '=== Essais : tous passés ==='\n", BLOC)
open(f'{W}/essai-factures.sql', 'w', encoding='utf-8').write(t)
print('ok', len(t))
# Ajout fait à la main ensuite (même session) : avant SET ROLE, contrôle en superutilisateur que B a des factures,
# pour que l'essai d'isolation final ne soit pas vide.
