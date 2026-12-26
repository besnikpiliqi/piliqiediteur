"""Corrections de l'essai du socle après relecture : table lignes_essai (clé (etablissement_id, …)), V01 sur toutes
les tables hors Site et Technique, V07, V10 sans les NOT NULL, journal (au plus un compte, empreinte du contenu),
essais T18 et faute V01 sans colonne de portée. Chaque remplacement doit trouver son texte une seule fois."""
import sys
F = '/tmp/claude-0/s/776445562285/scratchpad/plan-parties/travail/plan-socle/essai-socle.sql'
t = open(F, encoding='utf-8').read()
etape = sys.argv[1]


def rep(a, b):
    global t
    assert t.count(a) == 1, (t.count(a), a[:90])
    t = t.replace(a, b)


if etape in ('table', 'tout'):
    rep("""-- Lien : pieces_du_lien (table d'essai), colonnes d'auteur de tables-de-la-base.md:50
CREATE TABLE pieces_du_lien (""", """-- Établissement : lignes_essai, clé (etablissement_id, document_id) → documents_essai (etablissement_id, id)
-- (tables-de-la-base.md:46)
CREATE TABLE lignes_essai (
  id bigint GENERATED ALWAYS AS IDENTITY,
  uuid uuid NOT NULL DEFAULT uuidv7(),
  societe_id bigint NOT NULL,
  etablissement_id bigint NOT NULL,
  document_id bigint NOT NULL,
  libelle text NOT NULL,
  created_at timestamptz(0) NOT NULL,
  updated_at timestamptz(0) NOT NULL,
  CONSTRAINT lignes_essai_pkey PRIMARY KEY (id),
  CONSTRAINT lignes_essai_etablissement_id_uuid_unique UNIQUE (etablissement_id, uuid),
  CONSTRAINT lignes_essai_etablissement_id_id_unique UNIQUE (etablissement_id, id),
  CONSTRAINT lignes_essai_libelle_longueur CHECK (char_length(libelle) BETWEEN 1 AND 120),
  CONSTRAINT lignes_essai_societe_id_etablissement_id_fk FOREIGN KEY (societe_id, etablissement_id) REFERENCES etablissements (societe_id, id) ON DELETE RESTRICT,
  CONSTRAINT lignes_essai_etablissement_id_document_id_fk FOREIGN KEY (etablissement_id, document_id) REFERENCES documents_essai (etablissement_id, id) ON DELETE RESTRICT
);
CREATE INDEX lignes_essai_societe_id_etablissement_id_idx ON lignes_essai (societe_id, etablissement_id);
CREATE INDEX lignes_essai_etablissement_id_document_id_idx ON lignes_essai (etablissement_id, document_id);
ALTER TABLE lignes_essai ENABLE ROW LEVEL SECURITY;
ALTER TABLE lignes_essai FORCE ROW LEVEL SECURITY;
CREATE POLICY lignes_essai_lecture ON lignes_essai FOR SELECT TO piliqi_app
  USING (societe_id = :S AND etablissement_id = ANY (:L));
CREATE POLICY lignes_essai_ajout ON lignes_essai FOR INSERT TO piliqi_app
  WITH CHECK (societe_id = :S AND etablissement_id = ANY (:E));
CREATE POLICY lignes_essai_modification ON lignes_essai FOR UPDATE TO piliqi_app
  USING (societe_id = :S AND etablissement_id = ANY (:E)) WITH CHECK (societe_id = :S AND etablissement_id = ANY (:E));
CREATE POLICY lignes_essai_suppression ON lignes_essai FOR DELETE TO piliqi_app
  USING (societe_id = :S AND etablissement_id = ANY (:E));
REVOKE ALL ON lignes_essai FROM PUBLIC;
GRANT SELECT, INSERT, DELETE ON lignes_essai TO piliqi_app;
GRANT UPDATE (libelle, updated_at) ON lignes_essai TO piliqi_app;

-- Lien : pieces_du_lien (table d'essai), colonnes d'auteur de tables-de-la-base.md:50
CREATE TABLE pieces_du_lien (""")

if etape in ('reste', 'tout'):
    # V07 : une table d'un établissement se vise par (etablissement_id, …), sans sa colonne societe_id
    rep("""     AND NOT EXISTS (SELECT 1 FROM pg_attribute a WHERE a.attrelid = con.confrelid AND a.attname = 'societe_id' AND a.attnum = ANY (con.confkey))
     AND NOT (con.confrelid = 'public.users'::regclass""",
        """     AND NOT EXISTS (SELECT 1 FROM pg_attribute a WHERE a.attrelid = con.confrelid AND a.attname = 'societe_id' AND a.attnum = ANY (con.confkey))
     AND NOT EXISTS (SELECT 1 FROM pg_attribute a WHERE a.attrelid = con.confrelid AND a.attname = 'etablissement_id' AND a.attnotnull AND NOT a.attisdropped)
     AND NOT (con.confrelid = 'public.users'::regclass""")
    rep("""('V07', 'chaque clé étrangère : RESTRICT, composée vers une table d''une société ou d''un établissement, avec son index', $c$""",
        """('V07', 'chaque clé étrangère : RESTRICT, composée (etablissement_id, …) vers une table d''un établissement, (societe_id, …) vers une autre table d''une société, avec son index', $c$""")
    # V01 : toutes les tables, hors la liste Site et Technique de ReglesDIsolation
    rep("""('V01', 'sécurité des lignes activée et forcée, avec des politiques, sur chaque table d''une société, d''un établissement ou d''un lien', $c$""",
        """('V01', 'sécurité des lignes activée et forcée, avec des politiques, sur chaque table hors Site et Technique (liste de ReglesDIsolation)', $c$""")
    rep("""WHERE n.nspname = 'public' AND c.relkind IN ('r', 'p')
  AND (c.relname IN ('societes', 'etablissements', 'liens_cabinet')
       OR EXISTS (SELECT 1 FROM pg_attribute a WHERE a.attrelid = c.oid AND a.attnum > 0 AND NOT a.attisdropped
                  AND a.attname IN ('societe_id', 'etablissement_id', 'cabinet_id', 'client_societe_id', 'lien_id')))
  AND (NOT c.relrowsecurity""", """WHERE n.nspname = 'public' AND c.relkind IN ('r', 'p')
  AND c.relname <> ALL (ARRAY['taux_du_site'])
  AND (NOT c.relrowsecurity""")
    # V10 : les NOT NULL de PostgreSQL 18 (contype n) gardent leur nom automatique
    rep("""FROM (SELECT 'contrainte' AS sorte, con.conname::text AS nom, con.conrelid AS rel FROM pg_constraint con WHERE con.conrelid <> 0""",
        """FROM (SELECT 'contrainte' AS sorte, con.conname::text AS nom, con.conrelid AS rel FROM pg_constraint con WHERE con.conrelid <> 0 AND con.contype <> 'n'""")
    # journal : au plus un compte (l'éditeur ou le système n'en ont pas), empreinte du contenu gardée à part
    rep("""  empreinte_precedente char(64) NULL,
  empreinte char(64) NOT NULL,
  created_at timestamptz(0) NOT NULL,
  CONSTRAINT journal_audit_pkey PRIMARY KEY (id),""", """  empreinte_precedente char(64) NULL,
  empreinte_contenu char(64) NOT NULL,
  empreinte char(64) NOT NULL,
  created_at timestamptz(0) NOT NULL,
  CONSTRAINT journal_audit_pkey PRIMARY KEY (id),""")
    rep("""  CONSTRAINT journal_audit_un_auteur CHECK (num_nonnulls(auteur_id, auteur_cabinet_id) = 1),""",
        """  CONSTRAINT journal_audit_un_auteur CHECK (num_nonnulls(auteur_id, auteur_cabinet_id) <= 1),""")
    rep("""  CONSTRAINT journal_audit_empreinte_forme CHECK (empreinte ~ '^[0-9a-f]{64}$'),""",
        """  CONSTRAINT journal_audit_empreinte_forme CHECK (empreinte ~ '^[0-9a-f]{64}$'),
  CONSTRAINT journal_audit_empreinte_contenu_forme CHECK (empreinte_contenu ~ '^[0-9a-f]{64}$'),""")
    rep("""INSERT INTO journal_audit (societe_id, etablissement_id, sequence, action, auteur_id, cible_sorte, cible_uuid, empreinte_precedente, empreinte, created_at)
  VALUES (1, 1, :seq + 1, 'document.emis', 2, 'document', uuidv7(), :'prec', encode(sha256(convert_to(:'prec' || 'document.emis', 'UTF8')), 'hex'), now())
  RETURNING uuid AS entree, empreinte AS emp \\gset""",
        """SELECT encode(sha256(convert_to('document.emis', 'UTF8')), 'hex') AS contenu \\gset
INSERT INTO journal_audit (societe_id, etablissement_id, sequence, action, auteur_id, cible_sorte, cible_uuid, empreinte_precedente, empreinte_contenu, empreinte, created_at)
  VALUES (1, 1, :seq + 1, 'document.emis', 2, 'document', uuidv7(), :'prec', :'contenu', encode(sha256(convert_to(:'prec' || :'contenu', 'UTF8')), 'hex'), now())
  RETURNING uuid AS entree, empreinte AS emp \\gset""")
    rep("""SELECT essai.verifie(essai.compte('SELECT 1 FROM journal_audit WHERE cible_uuid IS NULL AND sequence = 1') = 1, 'T15 cible effacée, rang et empreintes gardés');""",
        """SELECT essai.verifie(essai.compte(format('SELECT 1 FROM journal_audit WHERE cible_uuid IS NULL AND sequence = 1 AND empreinte = %L AND empreinte_contenu = %L', :'emp', :'contenu')) = 1,
  'T15 cible effacée, rang, empreinte du contenu et empreinte de chaîne gardés');""")
    # T18 : clé composée (etablissement_id, …) entre deux tables d'un établissement
    rep("""-- T15 journal d'audit en ajout seul, chaîné sur sa ligne de tête
BEGIN;""", """-- T18 clé composée (etablissement_id, …) d'une table d'un établissement vers une autre (tables-de-la-base.md:46),
-- dans une transaction annulée ; le document 1 est celui de B
BEGIN;
SELECT essai.verifie(essai.touchees(format($$INSERT INTO lignes_essai (societe_id, etablissement_id, document_id, libelle, created_at, updated_at)
  VALUES (1, 1, %s, 'Ligne de A', now(), now())$$, :doc_a)) = 1, 'T18 ligne de A vers un document de A');
SELECT essai.refus($$INSERT INTO lignes_essai (societe_id, etablissement_id, document_id, libelle, created_at, updated_at)
  VALUES (1, 1, 1, 'Ligne de A vers B', now(), now())$$, '23503', 'T18 ligne de A vers un document de B : refusée par la clé (etablissement_id, document_id)');
SELECT essai.verifie(essai.compte('SELECT 1 FROM lignes_essai') = 1, 'T18 la ligne refusée n''est pas écrite');
ROLLBACK;
-- T15 journal d'audit en ajout seul, chaîné sur sa ligne de tête
BEGIN;""")
    # faute V01 : une table sans aucune colonne de portée ni sécurité des lignes
    rep("""ALTER TABLE essai_fautes ENABLE ROW LEVEL SECURITY;""",
        """CREATE TABLE essai_sans_portee (id bigint GENERATED ALWAYS AS IDENTITY, CONSTRAINT essai_sans_portee_pkey PRIMARY KEY (id));
ALTER TABLE essai_fautes ENABLE ROW LEVEL SECURITY;""")
    rep("""\\c essai_socle postgres
REVOKE essai_ecrivain FROM piliqi_app;""", """SELECT essai.verifie(detail LIKE '%essai_sans_portee : sécurité des lignes non activée%', 'V01 trouve une table sans colonne de portée ni sécurité des lignes')
  FROM essai.controler() WHERE code = 'V01';
\\c essai_socle postgres
REVOKE essai_ecrivain FROM piliqi_app;""")
    rep("""DROP TABLE essai_fautes;""", """DROP TABLE essai_fautes, essai_sans_portee;""")

open(F, 'w', encoding='utf-8').write(t)
print('fait :', etape)
