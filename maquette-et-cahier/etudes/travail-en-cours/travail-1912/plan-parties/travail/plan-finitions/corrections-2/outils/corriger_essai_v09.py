"""Correction 2, point 1 (défaut bloquant de la vérification 2) : V09 et la forme de `notifications`.

Dans travail/plan-socle/essai-socle.sql, source des extraits et des annexes :
1. V09 : titre qui cite tables-de-la-base.md:58 ; « id hors bigint » pour toute table hors des quatre clés texte de
   tables-de-la-base.md:44 et de notifications ; « id hors uuid » pour notifications seule (sa forme de Laravel,
   tables-de-la-base.md:58), qui refuse donc aussi un id bigint ou texte de notifications ;
2. section 2 : notifications dans sa forme entière (niveau Société et établissement, modèle de actions_traitees),
   que les sections 8 et 9 passent à zéro faute, et que l'essai des annexes reprend avec les autres squelettes ;
3. section 9 : une table d'essai à id uuid (V09 la refuse : l'exception ne vaut que pour notifications) ; aucun
   contrôle ne nomme notifications ; notifications avec un id texte, puis bigint, refusée par V09 ; id uuid rendu
   avant le « zéro faute une fois les fautes retirées ».
Chaque remplacement porte sur un texte trouvé une seule fois ; sinon l'outil s'arrête sans rien écrire.
Usage : python3 -I -B corriger_essai_v09.py"""
import sys

F = '/tmp/claude-0/s/776445562285/scratchpad/plan-parties/travail/plan-socle/essai-socle.sql'
t = open(F, encoding='utf-8').read()
lignes_avant = t.count('\n')


def remplacer(avant, apres):
    global t
    n = t.count(avant)
    if n != 1:
        sys.exit(f'trouvé {n} fois, attendu 1 : {avant[:120]!r}')
    t = t.replace(avant, apres)


# 1. V09
remplacer(
    "('V09', 'clé primaire sur id seul, en bigint GENERATED ALWAYS AS IDENTITY (hors les clés texte de Laravel, liste de "
    "ReglesDIsolation), uuid NOT NULL DEFAULT uuidv7() et dans une unicité', $c$",
    "('V09', 'clé primaire sur id seul, en bigint GENERATED ALWAYS AS IDENTITY (hors les clés texte de Laravel, liste de "
    "ReglesDIsolation ; id uuid de notifications seule, tables-de-la-base.md:58), uuid NOT NULL DEFAULT uuidv7() et "
    "dans une unicité', $c$")
remplacer(
    "  UNION ALL SELECT 'id hors bigint'\n"
    "   WHERE c.relname <> ALL (ARRAY['sessions', 'cache', 'cache_locks', 'job_batches'])\n"
    "     AND EXISTS (SELECT 1 FROM pg_attribute a WHERE a.attrelid = c.oid AND a.attname = 'id' AND NOT a.attisdropped "
    "AND a.atttypid <> 'bigint'::regtype)\n",
    "  UNION ALL SELECT 'id hors bigint'\n"
    "   WHERE c.relname <> ALL (ARRAY['sessions', 'cache', 'cache_locks', 'job_batches', 'notifications'])\n"
    "     AND EXISTS (SELECT 1 FROM pg_attribute a WHERE a.attrelid = c.oid AND a.attname = 'id' AND NOT a.attisdropped "
    "AND a.atttypid <> 'bigint'::regtype)\n"
    "  UNION ALL SELECT 'id hors uuid'\n"
    "   WHERE c.relname = 'notifications'\n"
    "     AND EXISTS (SELECT 1 FROM pg_attribute a WHERE a.attrelid = c.oid AND a.attname = 'id' AND NOT a.attisdropped "
    "AND a.atttypid <> 'uuid'::regtype)\n")

# 2. section 2 : notifications, avant le journal d'audit
remplacer(
    "-- Société et établissement : tetes_journal_audit et journal_audit (commun/emails-audit-et-fichiers) ; le journal est\n",
    "-- Société et établissement : notifications (commun/cloche, L06), seule table qui garde la forme de Laravel : id uuid\n"
    "-- donné par Laravel, unicité (societe_id, id), notifiable_type fixé à 'utilisateur' par une contrainte nommée, compte\n"
    "-- visé par (societe_id, notifiable_id) → users (societe_id, id), data en jsonb, instants en timestamptz\n"
    "-- (tables-de-la-base.md:58) ; colonnes du cahier, droits et politiques du modèle du niveau (la fiche de commun/cloche\n"
    "-- fixe les siens) ; V09 lui laisse son id uuid et refuse tout autre type (sections 8 et 9)\n"
    "CREATE TABLE notifications (\n"
    "  id uuid NOT NULL,\n"
    "  societe_id bigint NOT NULL,\n"
    "  etablissement_id bigint NULL,\n"
    "  type text NOT NULL,\n"
    "  notifiable_type text NOT NULL,\n"
    "  notifiable_id bigint NOT NULL,\n"
    "  data jsonb NOT NULL,\n"
    "  read_at timestamptz(0) NULL,\n"
    "  created_at timestamptz(0) NOT NULL,\n"
    "  updated_at timestamptz(0) NOT NULL,\n"
    "  CONSTRAINT notifications_pkey PRIMARY KEY (id),\n"
    "  CONSTRAINT notifications_societe_id_id_unique UNIQUE (societe_id, id),\n"
    "  CONSTRAINT notifications_type_longueur CHECK (char_length(type) BETWEEN 1 AND 255),\n"
    "  CONSTRAINT notifications_destinataire_compte CHECK (notifiable_type = 'utilisateur'),\n"
    "  CONSTRAINT notifications_societe_id_etablissement_id_fk FOREIGN KEY (societe_id, etablissement_id) "
    "REFERENCES etablissements (societe_id, id) ON DELETE RESTRICT,\n"
    "  CONSTRAINT notifications_societe_id_notifiable_id_fk FOREIGN KEY (societe_id, notifiable_id) "
    "REFERENCES users (societe_id, id) ON DELETE RESTRICT\n"
    ");\n"
    "CREATE INDEX notifications_societe_id_etablissement_id_idx ON notifications (societe_id, etablissement_id);\n"
    "CREATE INDEX notifications_societe_id_notifiable_id_idx ON notifications (societe_id, notifiable_id);\n"
    "ALTER TABLE notifications ENABLE ROW LEVEL SECURITY;\n"
    "ALTER TABLE notifications FORCE ROW LEVEL SECURITY;\n"
    "CREATE POLICY notifications_lecture ON notifications FOR SELECT TO piliqi_app\n"
    "  USING (societe_id = :S AND (etablissement_id = ANY (:L) OR (etablissement_id IS NULL AND :EA IS NULL)));\n"
    "CREATE POLICY notifications_ajout ON notifications FOR INSERT TO piliqi_app\n"
    "  WITH CHECK (societe_id = :S AND (etablissement_id = ANY (:E) OR (etablissement_id IS NULL AND :EA IS NULL "
    "AND societe_id = :SE)));\n"
    "REVOKE ALL ON notifications FROM PUBLIC;\n"
    "GRANT SELECT, INSERT ON notifications TO piliqi_app;\n"
    "\n"
    "-- Société et établissement : tetes_journal_audit et journal_audit (commun/emails-audit-et-fichiers) ; le journal est\n")

# 3. section 9 : la table d'essai à id uuid, créée avec les autres fautes
remplacer(
    "CREATE TABLE essai_sans_portee (id bigint GENERATED ALWAYS AS IDENTITY, CONSTRAINT essai_sans_portee_pkey PRIMARY KEY (id));\n",
    "CREATE TABLE essai_sans_portee (id bigint GENERATED ALWAYS AS IDENTITY, CONSTRAINT essai_sans_portee_pkey PRIMARY KEY (id));\n"
    "-- un id uuid hors de notifications : V09 le refuse (tables-de-la-base.md:58 ne l'ouvre qu'à notifications)\n"
    "CREATE TABLE essai_id_uuid (id uuid NOT NULL, CONSTRAINT essai_id_uuid_pkey PRIMARY KEY (id));\n")

# 3. section 9 : vérifications, après celle des quatre clés texte
remplacer(
    "  'V09 laisse aux quatre tables de Laravel à clé texte leur clé (tables-de-la-base.md:44)') FROM essai.controler() "
    "WHERE code = 'V09';\n",
    "  'V09 laisse aux quatre tables de Laravel à clé texte leur clé (tables-de-la-base.md:44)') FROM essai.controler() "
    "WHERE code = 'V09';\n"
    "-- notifications (section 2) dans la forme de tables-de-la-base.md:58 : aucun contrôle ne la nomme, fautes posées comprises\n"
    "SELECT essai.verifie(bool_and(E'\\n' || coalesce(detail, '') NOT LIKE '%' || E'\\n' || 'notifications : %'\n"
    "  AND E'\\n' || coalesce(detail, '') NOT LIKE '%' || E'\\n' || 'notifications.%' "
    "AND coalesce(detail, '') NOT LIKE '%(notifications)%'),\n"
    "  'V01 à V14 laissent passer notifications dans la forme de tables-de-la-base.md:58 (id uuid donné par Laravel)') "
    "FROM essai.controler();\n"
    "SELECT essai.verifie(E'\\n' || detail LIKE '%' || E'\\n' || 'essai_id_uuid : id hors bigint%',\n"
    "  'V09 refuse un id uuid hors de notifications') FROM essai.controler() WHERE code = 'V09';\n"
    "\\c essai_socle piliqi_migrations\n"
    "ALTER TABLE notifications ALTER COLUMN id TYPE varchar(36) USING id::text;\n"
    "\\c essai_socle piliqi_controle\n"
    "SELECT essai.verifie(E'\\n' || detail LIKE '%' || E'\\n' || 'notifications : id hors uuid%'\n"
    "  AND E'\\n' || detail NOT LIKE '%' || E'\\n' || 'notifications : id hors bigint%',\n"
    "  'V09 refuse notifications avec un id texte (tables-de-la-base.md:58)') FROM essai.controler() WHERE code = 'V09';\n"
    "\\c essai_socle piliqi_migrations\n"
    "ALTER TABLE notifications ALTER COLUMN id TYPE bigint USING NULL::bigint;\n"
    "\\c essai_socle piliqi_controle\n"
    "SELECT essai.verifie(E'\\n' || detail LIKE '%' || E'\\n' || 'notifications : id hors uuid%',\n"
    "  'V09 refuse notifications avec un id bigint (tables-de-la-base.md:58)') FROM essai.controler() WHERE code = 'V09';\n"
    "\\c essai_socle piliqi_migrations\n"
    "ALTER TABLE notifications ALTER COLUMN id TYPE uuid USING NULL::uuid;\n"
    "\\c essai_socle piliqi_controle\n"
    "SELECT essai.verifie(E'\\n' || coalesce(detail, '') NOT LIKE '%' || E'\\n' || 'notifications : %',\n"
    "  'V09 laisse de nouveau passer notifications, son id rendu en uuid') FROM essai.controler() WHERE code = 'V09';\n")

# 3. section 9 : la table d'essai s'efface avec les autres fautes
remplacer(
    "DROP TABLE essai_fautes, essai_sans_portee, essai_failed_jobs_laravel, migrations, password_reset_tokens;\n",
    "DROP TABLE essai_fautes, essai_sans_portee, essai_id_uuid, essai_failed_jobs_laravel, migrations, password_reset_tokens;\n")

open(F, 'w', encoding='utf-8').write(t)
print('essai-socle.sql :', lignes_avant, '→', t.count('\n'), 'lignes')
