# Construit tour2/essai.sql à partir de l'essai du tour précédent (../essai.sql, copié dans avant/essai.sql) :
# chaque remplacement doit trouver son texte exactement une fois, sinon le script s'arrête.
# Changements (rapport du vérificateur, tour 2) :
#  - reprises_totaux : jour facultatif selon la table (obligatoire pour une table « _jour »), unité de l'écart ;
#  - reprises_totaux_societe : essayée (liste fermée des tables de la société, unité de l'écart, dossier d'un cabinet,
#    index, sécurité au niveau des lignes, ajout seul, lecture B22b, refus) ;
#  - B22c : écarts des 30 derniers jours d'une table, par le même index ;
#  - fins_exercice : début de l'exercice, lecture par exercice distinct (B21b), raccourci seulement (déclencheur),
#    données avec un exercice en cours changé ;
#  - F14b : documents d'une fiche (factures et devis), devis_client_idx proposé, en fin de partie 4 (après F15) ;
#  - refus et acceptations de la partie 5 pour ces tables.
import pathlib
import sys

ICI = pathlib.Path(__file__).resolve().parent
src = (ICI / 'avant' / 'essai.sql').read_text(encoding='utf-8')


def remplacer(texte, avant, apres):
    n = texte.count(avant)
    if n != 1:
        sys.exit(f'remplacement trouvé {n} fois : {avant[:80]!r}')
    return texte.replace(avant, apres)


s = src
s = remplacer(s, "-- Partie 0 : rôles ; partie 1 : tables et index ; partie 2 : données ; partie 3 : sécurité au niveau des lignes ;",
              "-- Tour 2 : construit par tour2/faire_essai.py (reprises des totaux, fin de l'exercice, documents d'une fiche).\n"
              "-- Partie 0 : rôles ; partie 1 : tables et index ; partie 2 : données ; partie 3 : sécurité au niveau des lignes ;")

# --- reprises_totaux : jour facultatif selon la table, unité de l'écart
s = remplacer(s,
"""  table_totaux text NOT NULL CONSTRAINT reprises_totaux_table_ecrite CHECK (table_totaux ~ '^totaux_[a-z_]+$'),
  jour date NOT NULL, issue text NOT NULL CONSTRAINT reprises_totaux_issue_connue CHECK (issue IN ('refaite', 'echec')),
  ecart bigint, created_at timestamptz NOT NULL DEFAULT now(),
  CONSTRAINT reprises_totaux_ecart_d_une_reprise CHECK ((issue = 'refaite') = (ecart IS NOT NULL) AND (ecart IS NULL OR ecart <> 0)),""",
"""  table_totaux text NOT NULL CONSTRAINT reprises_totaux_table_ecrite CHECK (table_totaux ~ '^totaux_[a-z_]+$' AND length(table_totaux) <= 63),
  jour date, CONSTRAINT reprises_totaux_jour_selon_la_table CHECK (table_totaux !~ '_jour$' OR jour IS NOT NULL),
  issue text NOT NULL CONSTRAINT reprises_totaux_issue_connue CHECK (issue IN ('refaite', 'echec')),
  unite text NOT NULL DEFAULT 'centimes' CONSTRAINT reprises_totaux_unite_connue CHECK (unite IN ('centimes', 'nombre')),
  ecart bigint, created_at timestamptz NOT NULL DEFAULT now(),
  CONSTRAINT reprises_totaux_ecart_d_une_reprise CHECK ((issue = 'refaite') = (ecart IS NOT NULL) AND (ecart IS NULL OR ecart <> 0)),""")

# --- reprises_totaux_societe (et squelette de dossiers_cabinet), fins_exercice avec le début de l'exercice
s = remplacer(s,
"""-- fins_exercice : date de fin de l'exercice en cours, datée, en ajout seul (caisse-et-clotures.md:95), etablissement/clotures-de-caisse
CREATE TABLE fins_exercice (id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY, societe_id bigint NOT NULL REFERENCES societes, fin_exercice date NOT NULL,
  origine text NOT NULL CONSTRAINT fins_exercice_origine_connue CHECK (origine IN ('saisie', 'proposee_confirmee', 'changement_legal')),
  created_at timestamptz NOT NULL DEFAULT now(),
  CONSTRAINT fins_exercice_dernier_jour_du_mois CHECK (fin_exercice = (date_trunc('month', fin_exercice) + interval '1 month - 1 day')::date));
CREATE INDEX fins_exercice_lecture_idx ON fins_exercice (societe_id, created_at DESC);
CREATE FUNCTION ajout_seul() RETURNS trigger LANGUAGE plpgsql AS $$ BEGIN RAISE EXCEPTION '% : ajout seul', TG_TABLE_NAME; END $$;
CREATE TRIGGER fins_exercice_ajout_seul BEFORE UPDATE OR DELETE ON fins_exercice FOR EACH ROW EXECUTE FUNCTION ajout_seul();
CREATE TRIGGER reprises_totaux_ajout_seul BEFORE UPDATE OR DELETE ON reprises_totaux FOR EACH ROW EXECUTE FUNCTION ajout_seul();""",
"""-- dossiers_cabinet (cabinet/dossiers) : squelette de la seule unicité visée par reprises_totaux_societe
CREATE TABLE dossiers_cabinet (id bigint PRIMARY KEY, societe_id bigint NOT NULL REFERENCES societes, CONSTRAINT dossiers_cabinet_societe_id_id_unique UNIQUE (societe_id, id));
-- reprises_totaux_societe : même trace pour les tables de totaux de la société ou du cabinet (vitesse-et-tables-de-totaux.md:18), L91, ajout seul ;
-- liste fermée des tables ; unité de l'écart selon la table (octets pour place_documents, minutes pour totaux_temps_jour, nombre pour le compte des factures)
CREATE TABLE reprises_totaux_societe (id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY, societe_id bigint NOT NULL REFERENCES societes, dossier_id bigint,
  table_totaux text NOT NULL CONSTRAINT reprises_totaux_societe_table_de_la_societe CHECK (table_totaux IN ('totaux_temps_jour', 'lignes_a_lettrer', 'place_documents', 'totaux_factures_jour')),
  jour date, CONSTRAINT reprises_totaux_societe_jour_selon_la_table CHECK ((table_totaux ~ '_jour$') = (jour IS NOT NULL)),
  issue text NOT NULL CONSTRAINT reprises_totaux_societe_issue_connue CHECK (issue IN ('refaite', 'echec')),
  unite text NOT NULL CONSTRAINT reprises_totaux_societe_unite_de_la_table CHECK (CASE table_totaux WHEN 'place_documents' THEN unite = 'octets'
    WHEN 'totaux_temps_jour' THEN unite = 'minutes' WHEN 'totaux_factures_jour' THEN unite = 'nombre' ELSE unite IN ('centimes', 'nombre') END),
  ecart bigint, created_at timestamptz NOT NULL DEFAULT now(),
  CONSTRAINT reprises_totaux_societe_ecart_d_une_reprise CHECK ((issue = 'refaite') = (ecart IS NOT NULL) AND (ecart IS NULL OR ecart <> 0)),
  CONSTRAINT reprises_totaux_societe_dossier_des_lignes_a_lettrer CHECK (dossier_id IS NULL OR table_totaux = 'lignes_a_lettrer'),
  CONSTRAINT reprises_totaux_societe_dossier_fk FOREIGN KEY (societe_id, dossier_id) REFERENCES dossiers_cabinet (societe_id, id));
CREATE INDEX reprises_totaux_societe_lecture_idx ON reprises_totaux_societe (societe_id, table_totaux, created_at DESC);
-- fins_exercice : date de fin de l'exercice en cours, datée, en ajout seul (caisse-et-clotures.md:95), etablissement/clotures-de-caisse ;
-- debut_exercice désigne l'exercice : toutes les lignes d'un même exercice l'ont, la plus récente fait foi ; seul un changement légal
-- en ajoute une seconde, plus courte (caisse-et-clotures.md:93-94)
CREATE TABLE fins_exercice (id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY, societe_id bigint NOT NULL REFERENCES societes,
  debut_exercice date NOT NULL, fin_exercice date NOT NULL,
  origine text NOT NULL CONSTRAINT fins_exercice_origine_connue CHECK (origine IN ('saisie', 'proposee_confirmee', 'changement_legal')),
  created_at timestamptz NOT NULL DEFAULT now(),
  CONSTRAINT fins_exercice_dernier_jour_du_mois CHECK (fin_exercice = (date_trunc('month', fin_exercice) + interval '1 month - 1 day')::date),
  CONSTRAINT fins_exercice_debut_avant_la_fin CHECK (debut_exercice < fin_exercice));
CREATE INDEX fins_exercice_lecture_idx ON fins_exercice (societe_id, debut_exercice DESC, created_at DESC);
CREATE FUNCTION ajout_seul() RETURNS trigger LANGUAGE plpgsql AS $$ BEGIN RAISE EXCEPTION '% : ajout seul', TG_TABLE_NAME; END $$;
CREATE FUNCTION fins_exercice_raccourci_seulement() RETURNS trigger LANGUAGE plpgsql AS $$
BEGIN
  IF NEW.origine = 'changement_legal' THEN
    IF NOT EXISTS (SELECT 1 FROM fins_exercice f WHERE f.societe_id = NEW.societe_id AND f.debut_exercice = NEW.debut_exercice AND f.fin_exercice > NEW.fin_exercice) THEN
      RAISE EXCEPTION 'fins_exercice : un changement légal ne fait que raccourcir l''exercice en cours';
    END IF;
  ELSIF EXISTS (SELECT 1 FROM fins_exercice f WHERE f.societe_id = NEW.societe_id AND f.debut_exercice = NEW.debut_exercice) THEN
    RAISE EXCEPTION 'fins_exercice : la fin d''un exercice ne change que par un changement légal';
  END IF;
  RETURN NEW;
END $$;
CREATE TRIGGER fins_exercice_raccourci_seulement BEFORE INSERT ON fins_exercice FOR EACH ROW EXECUTE FUNCTION fins_exercice_raccourci_seulement();
CREATE TRIGGER fins_exercice_ajout_seul BEFORE UPDATE OR DELETE ON fins_exercice FOR EACH ROW EXECUTE FUNCTION ajout_seul();
CREATE TRIGGER reprises_totaux_ajout_seul BEFORE UPDATE OR DELETE ON reprises_totaux FOR EACH ROW EXECUTE FUNCTION ajout_seul();
CREATE TRIGGER reprises_totaux_societe_ajout_seul BEFORE UPDATE OR DELETE ON reprises_totaux_societe FOR EACH ROW EXECUTE FUNCTION ajout_seul();""")

# --- données : reprises sans jour (totaux_avoirs_ouverts), fins d'exercice avec début, exercice en cours changé
s = remplacer(s,
"""FROM generate_series(1, 700) g;
INSERT INTO fins_exercice (societe_id, fin_exercice, origine, created_at) VALUES
  (1, '2023-06-30', 'saisie', '2022-12-01'), (1, '2024-06-30', 'proposee_confirmee', '2024-01-01'), (1, '2025-06-30', 'proposee_confirmee', '2024-07-01'),
  (1, '2026-06-30', 'proposee_confirmee', '2025-07-01'), (1, '2027-03-31', 'changement_legal', '2026-09-15'), (2, '2026-12-31', 'saisie', '2025-12-01');""",
"""FROM generate_series(1, 700) g;
-- totaux sans jour : avoirs ouverts, reprise refaite sans jour (tour 2)
INSERT INTO reprises_totaux (societe_id, etablissement_id, table_totaux, jour, issue, ecart, created_at)
SELECT 1, 1, 'totaux_avoirs_ouverts', NULL, 'refaite', 300 + g, timestamptz '2023-02-03 02:40' + g * interval '7 days' FROM generate_series(1, 200) g;
-- S1 : exercices du 1er juillet au 30 juin ; l'exercice en cours, confirmé au 30/06/2027, raccourci au 31/03/2027 par un changement légal
INSERT INTO fins_exercice (societe_id, debut_exercice, fin_exercice, origine, created_at) VALUES
  (1, '2022-07-01', '2023-06-30', 'saisie', '2022-06-15'), (1, '2023-07-01', '2024-06-30', 'proposee_confirmee', '2023-07-01'),
  (1, '2024-07-01', '2025-06-30', 'proposee_confirmee', '2024-07-01'), (1, '2025-07-01', '2026-06-30', 'proposee_confirmee', '2025-07-01'),
  (1, '2026-07-01', '2027-06-30', 'proposee_confirmee', '2026-07-01'), (2, '2026-01-01', '2026-12-31', 'saisie', '2025-12-01');
INSERT INTO fins_exercice (societe_id, debut_exercice, fin_exercice, origine, created_at) VALUES (1, '2026-07-01', '2027-03-31', 'changement_legal', '2026-09-15');""")

s = remplacer(s,
"""INSERT INTO fins_exercice (societe_id, fin_exercice, origine, created_at) SELECT 10 + g % 3000, (date '2024-01-01' + ((g / 3000) + 1) * interval '1 year' - interval '1 day')::date, 'proposee_confirmee', timestamptz '2023-01-01' + (g / 3000) * interval '1 year' FROM generate_series(0, 11999) g;""",
"""INSERT INTO fins_exercice (societe_id, debut_exercice, fin_exercice, origine, created_at) SELECT 10 + g % 3000, (date '2023-01-01' + (g / 3000) * interval '1 year')::date, (date '2024-01-01' + ((g / 3000) + 1) * interval '1 year' - interval '1 day' - interval '1 year')::date, 'proposee_confirmee', timestamptz '2023-01-01' + (g / 3000) * interval '1 year' FROM generate_series(0, 11999) g;
-- reprises des totaux de la société : 3 000 sociétés, cinq reprises chacune ; S1 : place des documents (octets), compte des factures (nombre),
-- lignes à lettrer en échec ; S3 (cabinet) : lignes à lettrer d'un dossier, temps passé (minutes)
INSERT INTO dossiers_cabinet VALUES (1, 3), (2, 3), (3, 2);
INSERT INTO reprises_totaux_societe (societe_id, table_totaux, jour, issue, unite, ecart, created_at)
SELECT 10 + g % 3000, (ARRAY['place_documents', 'totaux_factures_jour', 'lignes_a_lettrer'])[1 + (g / 3000) % 3],
       CASE WHEN (g / 3000) % 3 = 1 THEN date '2025-01-01' + g % 700 END, 'refaite',
       (ARRAY['octets', 'nombre', 'centimes'])[1 + (g / 3000) % 3], 1 + g % 5000, timestamptz '2025-01-02 02:30' + (g % 700) * interval '1 day'
FROM generate_series(0, 14999) g;
INSERT INTO reprises_totaux_societe (societe_id, table_totaux, jour, issue, unite, ecart, created_at) VALUES
  (1, 'place_documents', NULL, 'refaite', 'octets', 2400000, '2026-12-10 02:31'), (1, 'totaux_factures_jour', '2026-12-09', 'refaite', 'nombre', 2, '2026-12-10 02:32'),
  (1, 'lignes_a_lettrer', NULL, 'refaite', 'centimes', 1250, '2026-11-02 02:33'), (1, 'lignes_a_lettrer', NULL, 'echec', 'centimes', NULL, '2026-12-21 02:33');
INSERT INTO reprises_totaux_societe (societe_id, dossier_id, table_totaux, jour, issue, unite, ecart, created_at) VALUES
  (3, 1, 'lignes_a_lettrer', NULL, 'refaite', 'centimes', -800, '2026-12-15 02:34'), (3, NULL, 'totaux_temps_jour', '2026-12-14', 'refaite', 'minutes', 45, '2026-12-15 02:35');""")

# --- sécurité au niveau des lignes : reprises_totaux_societe lue par la société de la session
s = remplacer(s,
"""  FOREACH t IN ARRAY ARRAY['affectations', 'questions_pieces', 'demandes_personnes', 'preferences_tableau_de_bord', 'regimes_tva_societe', 'fins_exercice'] LOOP""",
"""  FOREACH t IN ARRAY ARRAY['affectations', 'questions_pieces', 'demandes_personnes', 'preferences_tableau_de_bord', 'regimes_tva_societe', 'fins_exercice', 'reprises_totaux_societe'] LOOP""")

# --- contrôle de la portée : reprises de la société
s = remplacer(s,
"""SELECT (SELECT count(*) FROM factures WHERE etablissement_id <> 1) AS hors_e1, (SELECT count(*) FROM questions_pieces WHERE societe_id <> 1) AS hors_s1;""",
"""SELECT (SELECT count(*) FROM factures WHERE etablissement_id <> 1) AS hors_e1, (SELECT count(*) FROM questions_pieces WHERE societe_id <> 1) AS hors_s1,
       (SELECT count(*) FROM reprises_totaux_societe WHERE societe_id <> 1) AS reprises_hors_s1, (SELECT count(*) FROM fins_exercice WHERE societe_id <> 1) AS fins_hors_s1;""")

# --- B21 : deux dernières lignes (à éviter), B21b : par exercice distinct ; B22b, B22c
s = remplacer(s,
"""\\echo '### B21 Fin de l exercice en cours et précédent (table proposée fins_exercice, deux dernières lignes)'
EXPLAIN (ANALYZE, BUFFERS, COSTS OFF, TIMING OFF, SUMMARY ON)
SELECT fin_exercice, created_at FROM fins_exercice WHERE societe_id = 1 ORDER BY created_at DESC LIMIT 2;""",
"""\\echo '### B21 (à éviter) Fin de l exercice en cours et précédent par les deux dernières lignes : après un changement légal, les deux décrivent le même exercice'
SELECT debut_exercice, fin_exercice, origine FROM fins_exercice WHERE societe_id = 1 ORDER BY created_at DESC LIMIT 2;
\\echo '### B21b Exercice en cours et précédent : la ligne la plus récente de chacun des deux derniers exercices (DISTINCT ON debut_exercice)'
SELECT DISTINCT ON (debut_exercice) debut_exercice, fin_exercice, origine FROM fins_exercice WHERE societe_id = 1 ORDER BY debut_exercice DESC, created_at DESC LIMIT 2;
EXPLAIN (ANALYZE, BUFFERS, COSTS OFF, TIMING OFF, SUMMARY ON)
SELECT DISTINCT ON (debut_exercice) debut_exercice, fin_exercice FROM fins_exercice WHERE societe_id = 1 ORDER BY debut_exercice DESC, created_at DESC LIMIT 2;""")

s = remplacer(s,
"""LEFT JOIN LATERAL (SELECT issue, ecart, created_at FROM reprises_totaux WHERE etablissement_id = 1 AND table_totaux = t.nom ORDER BY created_at DESC LIMIT 1) r ON true;""",
"""LEFT JOIN LATERAL (SELECT issue, ecart, created_at FROM reprises_totaux WHERE etablissement_id = 1 AND table_totaux = t.nom ORDER BY created_at DESC LIMIT 1) r ON true;
\\echo '### B22c Message de 30 jours : écarts refaits des 30 derniers jours de chaque table de la page, par le même index (somme par unité, date la plus récente)'
EXPLAIN (ANALYZE, BUFFERS, COSTS OFF, TIMING OFF, SUMMARY ON)
SELECT t.nom, r.unite, sum(r.ecart), max(r.created_at) FROM unnest(ARRAY['totaux_ventes_jour', 'totaux_encaissements_jour', 'totaux_a_encaisser', 'totaux_stock_jour', 'totaux_avoirs_ouverts']) AS t(nom)
JOIN LATERAL (SELECT unite, ecart, created_at FROM reprises_totaux WHERE etablissement_id = 1 AND table_totaux = t.nom AND created_at >= timestamptz '2026-11-22 00:00 Europe/Paris' AND issue = 'refaite') r ON true
GROUP BY t.nom, r.unite;
\\echo '### B22b Page de la société (« Abonnement », lettrage) : dernière reprise de chaque table de la société (table proposée reprises_totaux_societe)'
EXPLAIN (ANALYZE, BUFFERS, COSTS OFF, TIMING OFF, SUMMARY ON)
SELECT t.nom, r.issue, r.unite, r.ecart, r.created_at FROM unnest(ARRAY['place_documents', 'totaux_factures_jour', 'lignes_a_lettrer']) AS t(nom)
LEFT JOIN LATERAL (SELECT issue, unite, ecart, created_at FROM reprises_totaux_societe WHERE societe_id = 1 AND table_totaux = t.nom ORDER BY created_at DESC LIMIT 1) r ON true;
SELECT t.nom, r.issue, r.unite, r.ecart, r.created_at FROM unnest(ARRAY['place_documents', 'totaux_factures_jour', 'lignes_a_lettrer']) AS t(nom)
LEFT JOIN LATERAL (SELECT issue, unite, ecart, created_at FROM reprises_totaux_societe WHERE societe_id = 1 AND table_totaux = t.nom ORDER BY created_at DESC LIMIT 1) r ON true;""")

# --- F14b en fin de partie 4 ter, avant la partie 5
s = remplacer(s,
"""SELECT uuid, numero_ordre, date_fin FROM contrats_depot WHERE etablissement_id = 1 AND clos_le IS NULL AND date_fin <= :aujourdhui ORDER BY date_fin LIMIT 50;
""",
"""SELECT uuid, numero_ordre, date_fin FROM contrats_depot WHERE etablissement_id = 1 AND clos_le IS NULL AND date_fin <= :aujourdhui ORDER BY date_fin LIMIT 50;

-- ===================================================================
-- Partie 4 quater (tour 2). N4.6 : documents d'une fiche, factures et devis (devis_client_idx proposé, créé ici pour ne changer aucun plan avant)
-- ===================================================================
RESET ROLE;
SET ROLE piliqi_migrations;
CREATE INDEX devis_client_idx ON devis (etablissement_id, client_id); -- proposé
RESET ROLE;
ANALYZE devis;
SET ROLE piliqi_app;
SET piliqi.etablissements_lisibles = '1';
SET piliqi.societe_id = '1';
\\echo '### F14b N4.6 : page de 50 fiches à anonymiser avec le nombre de leurs documents, factures par factures_client_idx et devis par devis_client_idx'
EXPLAIN (ANALYZE, BUFFERS, COSTS OFF, TIMING OFF, SUMMARY ON)
SELECT c.uuid, c.nom, c.derniere_activite_le,
       (SELECT count(*) FROM factures f WHERE f.etablissement_id = 1 AND f.client_id = c.id) + (SELECT count(*) FROM devis d WHERE d.etablissement_id = 1 AND d.client_id = c.id) AS documents
FROM clients c WHERE c.etablissement_id = 1 AND c.type_client = 'particulier' AND c.anonymise_le IS NULL AND c.derniere_activite_le < timestamptz '2023-12-22 00:00 Europe/Paris'
ORDER BY c.derniere_activite_le, c.id LIMIT 50;
\\echo '### F15d bis Anonymisation devenue possible, devis_client_idx présent : index choisi pour les devis en cours'
EXPLAIN (ANALYZE, BUFFERS, COSTS OFF, TIMING OFF, SUMMARY ON)
SELECT c.uuid, c.nom FROM clients c
LEFT JOIN LATERAL (SELECT true AS ouverte FROM factures f WHERE f.etablissement_id = 1 AND f.client_id = c.id AND (f.restant_du > 0 OR f.statut = 'brouillon') LIMIT 1) f ON true
LEFT JOIN LATERAL (SELECT true AS en_cours FROM devis d WHERE d.etablissement_id = 1 AND d.client_id = c.id AND d.statut IN ('brouillon', 'envoye') LIMIT 1) d ON true
WHERE c.etablissement_id = 1 AND c.anonymisation_refusee_le IS NOT NULL AND c.anonymise_le IS NULL AND f.ouverte IS NULL AND d.en_cours IS NULL;
""")

# --- partie 5 : refus et acceptations des nouvelles contraintes
s = remplacer(s,
"""\\echo '=== fin de l essai'""",
"""\\echo '=== refus attendu : reprise d une table par jour sans jour'
INSERT INTO reprises_totaux (societe_id, etablissement_id, table_totaux, jour, issue, ecart) VALUES (1, 1, 'totaux_ventes_jour', NULL, 'refaite', 10);
\\echo '=== refus attendu : unité inconnue d une table d établissement (octets)'
INSERT INTO reprises_totaux (societe_id, etablissement_id, table_totaux, jour, issue, unite, ecart) VALUES (1, 1, 'totaux_ventes_jour', '2026-12-21', 'refaite', 'octets', 10);
\\echo '=== accepté attendu : reprise sans jour des avoirs ouverts ; compte des factures en nombre'
INSERT INTO reprises_totaux (societe_id, etablissement_id, table_totaux, jour, issue, ecart) VALUES (1, 1, 'totaux_avoirs_ouverts', NULL, 'refaite', 1500);
INSERT INTO reprises_totaux (societe_id, etablissement_id, table_totaux, jour, issue, unite, ecart) VALUES (1, 1, 'totaux_factures_jour', '2026-12-21', 'refaite', 'nombre', 1);
\\echo '=== refus attendu : table d établissement dans la trace de la société'
INSERT INTO reprises_totaux_societe (societe_id, table_totaux, jour, issue, unite, ecart) VALUES (1, 'totaux_ventes_jour', '2026-12-21', 'refaite', 'centimes', 10);
\\echo '=== refus attendu : place des documents en centimes'
INSERT INTO reprises_totaux_societe (societe_id, table_totaux, jour, issue, unite, ecart) VALUES (1, 'place_documents', NULL, 'refaite', 'centimes', 10);
\\echo '=== refus attendu : place des documents avec un jour'
INSERT INTO reprises_totaux_societe (societe_id, table_totaux, jour, issue, unite, ecart) VALUES (1, 'place_documents', '2026-12-21', 'refaite', 'octets', 10);
\\echo '=== refus attendu : compte des factures sans jour'
INSERT INTO reprises_totaux_societe (societe_id, table_totaux, jour, issue, unite, ecart) VALUES (1, 'totaux_factures_jour', NULL, 'refaite', 'nombre', 1);
\\echo '=== refus attendu : dossier sur une autre table que les lignes à lettrer'
INSERT INTO reprises_totaux_societe (societe_id, dossier_id, table_totaux, jour, issue, unite, ecart) VALUES (3, 1, 'totaux_temps_jour', '2026-12-21', 'refaite', 'minutes', 5);
\\echo '=== refus attendu : dossier d un autre cabinet'
INSERT INTO reprises_totaux_societe (societe_id, dossier_id, table_totaux, jour, issue, unite, ecart) VALUES (3, 3, 'lignes_a_lettrer', NULL, 'refaite', 'centimes', 5);
\\echo '=== refus attendu : écart nul dans la trace de la société'
INSERT INTO reprises_totaux_societe (societe_id, table_totaux, jour, issue, unite, ecart) VALUES (1, 'place_documents', NULL, 'refaite', 'octets', 0);
\\echo '=== refus attendu : reprise de la société effacée (ajout seul)'
DELETE FROM reprises_totaux_societe WHERE societe_id = 1;
\\echo '=== accepté attendu : place des documents refaite en octets ; lignes à lettrer d un dossier du cabinet'
INSERT INTO reprises_totaux_societe (societe_id, table_totaux, jour, issue, unite, ecart) VALUES (1, 'place_documents', NULL, 'refaite', 'octets', -52428800);
INSERT INTO reprises_totaux_societe (societe_id, dossier_id, table_totaux, jour, issue, unite, ecart) VALUES (3, 2, 'lignes_a_lettrer', NULL, 'echec', 'centimes', NULL);
\\echo '=== refus attendu : changement légal qui allonge l exercice en cours'
INSERT INTO fins_exercice (societe_id, debut_exercice, fin_exercice, origine) VALUES (1, '2026-07-01', '2027-09-30', 'changement_legal');
\\echo '=== refus attendu : seconde fin saisie pour un même exercice'
INSERT INTO fins_exercice (societe_id, debut_exercice, fin_exercice, origine) VALUES (1, '2026-07-01', '2027-02-28', 'saisie');
\\echo '=== refus attendu : exercice qui finit avant de commencer'
INSERT INTO fins_exercice (societe_id, debut_exercice, fin_exercice, origine) VALUES (2, '2027-01-01', '2026-12-31', 'saisie');
\\echo '=== accepté attendu : changement légal qui raccourcit encore l exercice en cours'
INSERT INTO fins_exercice (societe_id, debut_exercice, fin_exercice, origine) VALUES (1, '2026-07-01', '2027-01-31', 'changement_legal');
SELECT DISTINCT ON (debut_exercice) debut_exercice, fin_exercice, origine FROM fins_exercice WHERE societe_id = 1 ORDER BY debut_exercice DESC, created_at DESC LIMIT 2;
\\echo '=== fin de l essai'""")

# --- partie 5 : l'ancien refus du dernier jour du mois porte maintenant le début de l'exercice
s = remplacer(s,
"""INSERT INTO fins_exercice (societe_id, fin_exercice, origine) VALUES (1, '2027-03-30', 'saisie');""",
"""INSERT INTO fins_exercice (societe_id, debut_exercice, fin_exercice, origine) VALUES (2, '2027-01-01', '2027-12-30', 'saisie');""")

(ICI / 'essai.sql').write_text(s, encoding='utf-8')
print('essai.sql écrit :', len(s), 'caractères ;', s.count("\\echo '###"), 'lectures annoncées')
