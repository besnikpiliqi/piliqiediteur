"""Corrections de l'essai du socle après la vérification 1 (travail/plan-socle/verification-1.md) :
- B1 : forme générale du déclencheur de l'auteur en commentaire ;
- B4 : extensions créées par le script d'installation, EXECUTE retiré à PUBLIC sur leurs fonctions ; V05 et V11 sans
  exception d'extension (V11 garde seulement le propriétaire superutilisateur de pg_trgm et btree_gin) ; faute posée ;
- B5 : seconde garde de l'auteur, garde_auteur_avec_expert_comptable (L50), table d'essai depenses_essai (Société et
  établissement), essais T19 ;
- N2 : citations des commentaires écrites une par une ;
- N3 : users.statut, relu sous le verrou par les deux gardes et par verrouiller_lien_du_cabinet ; essais T20, C7 à C9 ;
- N6 : V02 refuse USING (true) et WITH CHECK (true) hors de <table>_fn_recherche_lecture ; faute posée.
Chaque remplacement doit trouver son texte une seule fois. Usage : python3 -I corriger_essai_2.py"""
F = '/tmp/claude-0/s/776445562285/scratchpad/plan-parties/travail/plan-socle/essai-socle.sql'
t = open(F, encoding='utf-8').read()


def rep(a, b):
    global t
    assert t.count(a) == 1, (t.count(a), a[:100])
    t = t.replace(a, b)


# ------------------------------------------------------------------ en-tête
rep("""-- garde_colonnes_figees, garde_auteur_de_l_etablissement, verrouiller_proprietaire_de_la_societe,
-- verrouiller_lien_du_cabinet), la table unique des jetons et la chaîne du journal d'audit.""",
    """-- garde_colonnes_figees, garde_auteur_de_l_etablissement, verrouiller_proprietaire_de_la_societe,
-- verrouiller_lien_du_cabinet, garde_auteur_avec_expert_comptable), la table unique des jetons et la chaîne du journal
-- d'audit.""")

# ------------------------------------------------------------------ B4 : extensions au script d'installation
rep("""ALTER DEFAULT PRIVILEGES FOR ROLE piliqi_migrations GRANT SELECT ON SEQUENCES TO piliqi_controle;

-- Outils de l'essai""", """ALTER DEFAULT PRIVILEGES FOR ROLE piliqi_migrations GRANT SELECT ON SEQUENCES TO piliqi_controle;
-- Extensions (tables-de-la-base.md:191) : leurs fonctions appartiennent au superutilisateur, avec EXECUTE à PUBLIC ;
-- lui seul peut le retirer (tables-de-la-base.md:168) : il les crée ici, puis retire ce droit à chacune
CREATE EXTENSION IF NOT EXISTS pg_trgm SCHEMA public;
CREATE EXTENSION IF NOT EXISTS btree_gin SCHEMA public;
DO $$
DECLARE f regprocedure;
BEGIN
  FOR f IN SELECT p.oid::regprocedure FROM pg_proc p JOIN pg_depend d ON d.classid = 'pg_proc'::regclass AND d.objid = p.oid
            AND d.deptype = 'e' JOIN pg_extension x ON x.oid = d.refobjid WHERE x.extname IN ('pg_trgm', 'btree_gin') LOOP
    EXECUTE format('REVOKE EXECUTE ON FUNCTION %s FROM PUBLIC', f);
  END LOOP;
END $$;

-- Outils de l'essai""")
rep("""-- 0000_00_00_000001 : extensions (tables-de-la-base.md:191), de confiance, créées par le propriétaire de la base
CREATE EXTENSION IF NOT EXISTS pg_trgm;
CREATE EXTENSION IF NOT EXISTS btree_gin;
SELECT essai.verifie((SELECT array_agg(DISTINCT pg_get_userbyid(p.proowner)) FROM pg_proc p JOIN pg_depend d ON d.classid = 'pg_proc'::regclass
  AND d.objid = p.oid AND d.deptype = 'e' JOIN pg_extension x ON x.oid = d.refobjid WHERE x.extname IN ('pg_trgm', 'btree_gin')) = ARRAY['postgres']::name[]
  AND (SELECT array_agg(DISTINCT pg_get_userbyid(x.extowner)) FROM pg_extension x WHERE x.extname IN ('pg_trgm', 'btree_gin')) = ARRAY['piliqi_migrations']::name[],
  'extensions de confiance : l''extension est au rôle des migrations, ses fonctions au superutilisateur d''amorçage (EXECUTE à PUBLIC, que seul lui retire)');""",
    """-- 0000_00_00_000001 : extensions (tables-de-la-base.md:191) ; le script d'installation les a créées, sans EXECUTE pour
-- PUBLIC sur leurs fonctions : IF NOT EXISTS n'y change rien ; sur une base installée sans elles, la migration les
-- crée avec EXECUTE à PUBLIC, et V05 le dit ; down() ne les retire jamais
CREATE EXTENSION IF NOT EXISTS pg_trgm;
CREATE EXTENSION IF NOT EXISTS btree_gin;
SELECT essai.verifie((SELECT array_agg(DISTINCT pg_get_userbyid(p.proowner)) FROM pg_proc p JOIN pg_depend d ON d.classid = 'pg_proc'::regclass
  AND d.objid = p.oid AND d.deptype = 'e' JOIN pg_extension x ON x.oid = d.refobjid WHERE x.extname IN ('pg_trgm', 'btree_gin')) = ARRAY['postgres']::name[]
  AND (SELECT array_agg(DISTINCT pg_get_userbyid(x.extowner)) FROM pg_extension x WHERE x.extname IN ('pg_trgm', 'btree_gin')) = ARRAY['postgres']::name[]
  AND NOT EXISTS (SELECT 1 FROM pg_proc p JOIN pg_depend d ON d.classid = 'pg_proc'::regclass AND d.objid = p.oid AND d.deptype = 'e'
    JOIN pg_extension x ON x.oid = d.refobjid WHERE x.extname IN ('pg_trgm', 'btree_gin')
      AND EXISTS (SELECT 1 FROM aclexplode(coalesce(p.proacl, acldefault('f', p.proowner))) a WHERE a.grantee = 0 AND a.privilege_type = 'EXECUTE')),
  'extensions du script d''installation : elles et leurs fonctions au superutilisateur, aucune fonction exécutable par PUBLIC, la migration n''y change rien');""")

# ------------------------------------------------------------------ N2 : citations une par une
rep("-- nommées, jamais une colonne générée (tables-de-la-base.md:178-180)",
    "-- nommées, jamais une colonne générée (tables-de-la-base.md:178, tables-de-la-base.md:179, tables-de-la-base.md:180)")
rep("-- Lien : la société cliente, et le cabinet par ses liens actifs (tables-de-la-base.md:36, :125)",
    "-- Lien : la société cliente, et le cabinet par ses liens actifs (tables-de-la-base.md:36, tables-de-la-base.md:125)")
rep("-- en ajout seul, sa chaîne se verrouille sur sa ligne de tête (tables-de-la-base.md:163, :165)",
    "-- en ajout seul, sa chaîne se verrouille sur sa ligne de tête (tables-de-la-base.md:163, tables-de-la-base.md:165)")
rep("-- politiques du rôle des migrations limitées à ce que la fonction lit et verrouille (tables-de-la-base.md:141, :167)",
    "-- politiques du rôle des migrations limitées à ce que la fonction lit et verrouille (tables-de-la-base.md:141,\n"
    "-- tables-de-la-base.md:167)")
rep("-- Forme d'une fonction d'effacement d'une table en ajout seul (tables-de-la-base.md:169-172) : essai seulement",
    "-- Forme d'une fonction d'effacement d'une table en ajout seul (tables-de-la-base.md:169, tables-de-la-base.md:170,\n"
    "-- tables-de-la-base.md:171, tables-de-la-base.md:172) : essai seulement")

# ------------------------------------------------------------------ N3 : users.statut
rep("""  role_societe text NOT NULL,
  nom text NOT NULL,
  created_at timestamptz(0) NOT NULL,
  updated_at timestamptz(0) NOT NULL,
  CONSTRAINT users_pkey PRIMARY KEY (id),""", """  role_societe text NOT NULL,
  nom text NOT NULL,
  statut text NOT NULL DEFAULT 'actif',
  created_at timestamptz(0) NOT NULL,
  updated_at timestamptz(0) NOT NULL,
  CONSTRAINT users_pkey PRIMARY KEY (id),""")
rep("""  CONSTRAINT users_nom_longueur CHECK (char_length(nom) BETWEEN 1 AND 120),""",
    """  CONSTRAINT users_nom_longueur CHECK (char_length(nom) BETWEEN 1 AND 120),
  CONSTRAINT users_statut_connu CHECK (statut IN ('actif', 'suspendu', 'retire')),""")
rep("GRANT UPDATE (role_societe, nom, updated_at) ON users TO piliqi_app;",
    "GRANT UPDATE (role_societe, nom, statut, updated_at) ON users TO piliqi_app;")

# ------------------------------------------------------------------ B5 : table d'essai depenses_essai
rep("""-- Société et établissement : actions_traitees, table unique des jetons""", """-- Société et établissement écrite aussi par l'expert-comptable déclaré : depenses_essai (table d'essai, forme des
-- charges, comptes-et-equipe.md:58) ; etablissement_id nul : « Toute la société » ; lien_id : la déclaration de
-- l'expert-comptable ou le lien du cabinet qui écrit (tables-de-la-base.md:50)
CREATE TABLE depenses_essai (
  id bigint GENERATED ALWAYS AS IDENTITY,
  uuid uuid NOT NULL DEFAULT uuidv7(),
  societe_id bigint NOT NULL,
  etablissement_id bigint NULL,
  lien_id bigint NULL,
  cabinet_id bigint NULL,
  libelle text NOT NULL,
  auteur_id bigint NULL,
  auteur_cabinet_id bigint NULL,
  created_at timestamptz(0) NOT NULL,
  updated_at timestamptz(0) NOT NULL,
  CONSTRAINT depenses_essai_pkey PRIMARY KEY (id),
  CONSTRAINT depenses_essai_societe_id_uuid_unique UNIQUE (societe_id, uuid),
  CONSTRAINT depenses_essai_societe_id_id_unique UNIQUE (societe_id, id),
  CONSTRAINT depenses_essai_libelle_longueur CHECK (char_length(libelle) BETWEEN 1 AND 120),
  CONSTRAINT depenses_essai_un_auteur CHECK (num_nonnulls(auteur_id, auteur_cabinet_id) = 1),
  CONSTRAINT depenses_essai_cabinet_exige CHECK (auteur_cabinet_id IS NULL OR (cabinet_id IS NOT NULL AND lien_id IS NOT NULL)),
  CONSTRAINT depenses_essai_societe_id_etablissement_id_fk FOREIGN KEY (societe_id, etablissement_id) REFERENCES etablissements (societe_id, id) ON DELETE RESTRICT,
  CONSTRAINT depenses_essai_societe_id_lien_id_fk FOREIGN KEY (societe_id, lien_id) REFERENCES liens_cabinet (societe_id, id) ON DELETE RESTRICT,
  CONSTRAINT depenses_essai_lien_cabinet_fk FOREIGN KEY (societe_id, lien_id, cabinet_id) REFERENCES liens_cabinet (societe_id, id, cabinet_id) ON DELETE RESTRICT,
  CONSTRAINT depenses_essai_societe_id_auteur_id_fk FOREIGN KEY (societe_id, auteur_id) REFERENCES users (societe_id, id) ON DELETE RESTRICT,
  CONSTRAINT depenses_essai_cabinet_id_auteur_cabinet_id_fk FOREIGN KEY (cabinet_id, auteur_cabinet_id) REFERENCES users (societe_id, id) ON DELETE RESTRICT
);
CREATE INDEX depenses_essai_societe_id_etablissement_id_idx ON depenses_essai (societe_id, etablissement_id);
CREATE INDEX depenses_essai_societe_id_lien_id_cabinet_id_idx ON depenses_essai (societe_id, lien_id, cabinet_id) WHERE lien_id IS NOT NULL;
CREATE INDEX depenses_essai_societe_id_auteur_id_idx ON depenses_essai (societe_id, auteur_id) WHERE auteur_id IS NOT NULL;
CREATE INDEX depenses_essai_cabinet_id_auteur_cabinet_id_idx ON depenses_essai (cabinet_id, auteur_cabinet_id) WHERE auteur_cabinet_id IS NOT NULL;
ALTER TABLE depenses_essai ENABLE ROW LEVEL SECURITY;
ALTER TABLE depenses_essai FORCE ROW LEVEL SECURITY;
CREATE POLICY depenses_essai_lecture ON depenses_essai FOR SELECT TO piliqi_app
  USING (societe_id = :S AND (etablissement_id = ANY (:L) OR (etablissement_id IS NULL AND :EA IS NULL)));
CREATE POLICY depenses_essai_ajout ON depenses_essai FOR INSERT TO piliqi_app
  WITH CHECK (societe_id = :S AND (etablissement_id = ANY (:E) OR (etablissement_id IS NULL AND :EA IS NULL AND societe_id = :SE)));
REVOKE ALL ON depenses_essai FROM PUBLIC;
GRANT SELECT, INSERT ON depenses_essai TO piliqi_app;

-- Société et établissement : actions_traitees, table unique des jetons""")

# ------------------------------------------------------------------ B5, N3 : garde de L04
rep("""-- garde_auteur_de_l_etablissement (lot de affectations) : déclencheur commun, colonne de l'auteur en argument ;
-- SECURITY DEFINER pour lire l'affectation « tous les établissements » hors du contexte d'un établissement
CREATE OR REPLACE FUNCTION public.garde_auteur_de_l_etablissement() RETURNS trigger
  LANGUAGE plpgsql SECURITY DEFINER SET search_path = pg_catalog, public, pg_temp AS $$
DECLARE
  auteur bigint;
  le_role text;
BEGIN
  IF TG_NARGS <> 1 THEN
    RAISE EXCEPTION 'garde_auteur_de_l_etablissement : une colonne attendue';
  END IF;
  auteur := (to_jsonb(NEW) ->> TG_ARGV[0])::bigint;
  IF auteur IS NULL THEN
    RETURN NEW;
  END IF;
  -- 1. le verrou partagé du compte, contre un changement de rôle, un retrait ou une suspension (FOR UPDATE)
  SELECT u.role_societe INTO le_role FROM public.users u
   WHERE u.societe_id = NEW.societe_id AND u.id = auteur FOR SHARE OF u;
  IF NOT FOUND THEN
    RAISE EXCEPTION 'garde_auteur_de_l_etablissement : compte introuvable';
  END IF;
  -- 2. après le verrou : le propriétaire, ou un compte affecté à cet établissement (l'administrateur aussi à tous)
  IF le_role = 'proprietaire' THEN
    RETURN NEW;
  END IF;
  IF le_role IN ('administrateur', 'membre', 'membre_cabinet') AND EXISTS (
       SELECT 1 FROM public.affectations a
        WHERE a.societe_id = NEW.societe_id AND a.user_id = auteur
          AND (a.etablissement_id = NEW.etablissement_id OR (a.etablissement_id IS NULL AND le_role = 'administrateur'))) THEN
    RETURN NEW;
  END IF;
  RAISE EXCEPTION 'garde_auteur_de_l_etablissement : compte non autorisé dans cet établissement';
END $$;""", """-- garde_auteur_de_l_etablissement (lot de affectations, L04) : déclencheur <t>_20_auteur des tables d'un
-- établissement (Établissement, Lien et établissement), et des lignes d'un établissement d'une table « Société et
-- établissement » que l'expert-comptable déclaré n'écrit pas (WHEN (NEW.etablissement_id IS NOT NULL)) ; colonne de
-- l'auteur en argument ; SECURITY DEFINER pour lire l'affectation « tous les établissements » hors du contexte d'un
-- établissement ; l'expert-comptable déclaré n'a aucune affectation : refusé (cabinets.md:61)
CREATE OR REPLACE FUNCTION public.garde_auteur_de_l_etablissement() RETURNS trigger
  LANGUAGE plpgsql SECURITY DEFINER SET search_path = pg_catalog, public, pg_temp AS $$
DECLARE
  ligne jsonb;
  auteur bigint;
  etablissement bigint;
  le_role text;
  le_statut text;
BEGIN
  IF TG_NARGS <> 1 THEN
    RAISE EXCEPTION 'garde_auteur_de_l_etablissement : une colonne attendue';
  END IF;
  ligne := to_jsonb(NEW);
  IF NOT (ligne ? TG_ARGV[0] AND ligne ? 'etablissement_id') THEN
    RAISE EXCEPTION 'garde_auteur_de_l_etablissement : colonne inconnue';
  END IF;
  auteur := (ligne ->> TG_ARGV[0])::bigint;
  IF auteur IS NULL THEN
    RETURN NEW;
  END IF;
  etablissement := (ligne ->> 'etablissement_id')::bigint;
  IF etablissement IS NULL THEN
    RAISE EXCEPTION 'garde_auteur_de_l_etablissement : ligne sans établissement';
  END IF;
  -- 1. le verrou partagé du compte, seul dans sa requête, contre un changement de rôle, un retrait ou une suspension
  -- (FOR UPDATE)
  PERFORM 1 FROM public.users u WHERE u.societe_id = NEW.societe_id AND u.id = auteur FOR SHARE OF u;
  IF NOT FOUND THEN
    RAISE EXCEPTION 'garde_auteur_de_l_etablissement : compte introuvable';
  END IF;
  -- 2. après le verrou, relu : un compte actif, propriétaire, ou affecté à cet établissement (l'administrateur aussi à
  -- tous)
  SELECT u.role_societe, u.statut INTO le_role, le_statut FROM public.users u WHERE u.societe_id = NEW.societe_id AND u.id = auteur;
  IF le_statut IS DISTINCT FROM 'actif' THEN
    RAISE EXCEPTION 'garde_auteur_de_l_etablissement : compte suspendu ou retiré';
  END IF;
  IF le_role = 'proprietaire' THEN
    RETURN NEW;
  END IF;
  IF le_role IN ('administrateur', 'membre', 'membre_cabinet') AND EXISTS (
       SELECT 1 FROM public.affectations a
        WHERE a.societe_id = NEW.societe_id AND a.user_id = auteur
          AND (a.etablissement_id = etablissement OR (a.etablissement_id IS NULL AND le_role = 'administrateur'))) THEN
    RETURN NEW;
  END IF;
  RAISE EXCEPTION 'garde_auteur_de_l_etablissement : compte non autorisé dans cet établissement';
END $$;""")
rep("""CREATE TRIGGER documents_essai_20_auteur BEFORE INSERT OR UPDATE OF auteur_id ON documents_essai
  FOR EACH ROW EXECUTE FUNCTION public.garde_auteur_de_l_etablissement('auteur_id');""",
    """-- forme générale : CREATE TRIGGER <t>_20_auteur BEFORE INSERT OR UPDATE OF auteur_id, etablissement_id ON <t>
--   FOR EACH ROW EXECUTE FUNCTION public.garde_auteur_de_l_etablissement('auteur_id');
-- (ligne d'un établissement d'une table « Société et établissement » : FOR EACH ROW WHEN (NEW.etablissement_id IS NOT NULL))
CREATE TRIGGER documents_essai_20_auteur BEFORE INSERT OR UPDATE OF auteur_id, etablissement_id ON documents_essai
  FOR EACH ROW EXECUTE FUNCTION public.garde_auteur_de_l_etablissement('auteur_id');""")

# ------------------------------------------------------------------ N3 : verrouiller_lien_du_cabinet relit le compte
rep("""  -- 2. les vérifications, après le verrou
  SELECT l.id, l.societe_id, l.cabinet_id, l.etat, l.tous_les_etablissements INTO l_id, l_societe, l_cabinet, l_etat, l_tous
    FROM public.liens_cabinet l WHERE l.uuid = p_lien AND (l.cabinet_id = ctx OR (l.cabinet_id IS NULL AND l.societe_id = ctx));
  IF l_etat""", """  -- 2. le verrou partagé du compte (de la société du contexte : le cabinet, ou la société de la déclaration), seul dans
  -- sa requête, après celui du lien, toujours dans cet ordre, contre sa suspension ou son retrait (FOR UPDATE)
  PERFORM 1 FROM public.users u WHERE u.societe_id = ctx AND u.id = p_compte FOR SHARE OF u;
  IF NOT FOUND THEN
    RAISE EXCEPTION 'verrouiller_lien_du_cabinet : compte non autorisé';
  END IF;
  -- 3. les vérifications, après les verrous
  SELECT l.id, l.societe_id, l.cabinet_id, l.etat, l.tous_les_etablissements INTO l_id, l_societe, l_cabinet, l_etat, l_tous
    FROM public.liens_cabinet l WHERE l.uuid = p_lien AND (l.cabinet_id = ctx OR (l.cabinet_id IS NULL AND l.societe_id = ctx));
  IF NOT EXISTS (SELECT 1 FROM public.users u WHERE u.societe_id = ctx AND u.id = p_compte AND u.statut = 'actif') THEN
    RAISE EXCEPTION 'verrouiller_lien_du_cabinet : compte suspendu ou retiré';
  END IF;
  IF l_etat""")
rep("""CREATE POLICY users_fn_lien_lecture ON users FOR SELECT TO piliqi_migrations USING (societe_id = :S);
""", """CREATE POLICY users_fn_lien_lecture ON users FOR SELECT TO piliqi_migrations USING (societe_id = :S);
CREATE POLICY users_fn_lien_verrou ON users FOR UPDATE TO piliqi_migrations USING (societe_id = :S) WITH CHECK (false);

-- garde_auteur_avec_expert_comptable (lot de comptes_expert_comptable, L50) : déclencheur <t>_20_auteur d'une table
-- « Société et établissement » que l'expert-comptable déclaré écrit aussi (charges : comptes-et-equipe.md:58) ;
-- colonnes de l'auteur et du lien en arguments ; refusée sur une table où etablissement_id est NOT NULL, où
-- l'expert-comptable n'écrit jamais (cabinets.md:61) : la garde de L04 y va
CREATE OR REPLACE FUNCTION public.garde_auteur_avec_expert_comptable() RETURNS trigger
  LANGUAGE plpgsql SECURITY DEFINER SET search_path = pg_catalog, public, pg_temp AS $$
DECLARE
  ligne jsonb;
  auteur bigint;
  etablissement bigint;
  lien bigint;
  le_role text;
  le_statut text;
  l_etat text;
  l_tous boolean;
BEGIN
  IF TG_NARGS <> 2 THEN
    RAISE EXCEPTION 'garde_auteur_avec_expert_comptable : deux colonnes attendues';
  END IF;
  IF EXISTS (SELECT 1 FROM pg_catalog.pg_attribute a WHERE a.attrelid = TG_RELID AND a.attname = 'etablissement_id'
               AND a.attnotnull AND NOT a.attisdropped) THEN
    RAISE EXCEPTION 'garde_auteur_avec_expert_comptable : table d''un établissement, garde de l''établissement attendue';
  END IF;
  ligne := to_jsonb(NEW);
  IF NOT (ligne ? TG_ARGV[0] AND ligne ? TG_ARGV[1]) THEN
    RAISE EXCEPTION 'garde_auteur_avec_expert_comptable : colonne inconnue';
  END IF;
  auteur := (ligne ->> TG_ARGV[0])::bigint;
  IF auteur IS NULL THEN
    RETURN NEW;
  END IF;
  etablissement := (ligne ->> 'etablissement_id')::bigint;
  lien := (ligne ->> TG_ARGV[1])::bigint;
  -- 1. les verrous partagés, chacun seul dans sa requête : la déclaration d'abord, puis le compte (l'ordre de
  -- verrouiller_lien_du_cabinet), contre la fin de la déclaration, le changement de son compte, un changement de rôle,
  -- un retrait ou une suspension (FOR UPDATE)
  IF lien IS NOT NULL THEN
    PERFORM 1 FROM public.liens_cabinet l WHERE l.societe_id = NEW.societe_id AND l.id = lien AND l.cabinet_id IS NULL FOR SHARE OF l;
  END IF;
  PERFORM 1 FROM public.users u WHERE u.societe_id = NEW.societe_id AND u.id = auteur FOR SHARE OF u;
  IF NOT FOUND THEN
    RAISE EXCEPTION 'garde_auteur_avec_expert_comptable : compte introuvable';
  END IF;
  -- 2. après les verrous, relu : un compte actif
  SELECT u.role_societe, u.statut INTO le_role, le_statut FROM public.users u WHERE u.societe_id = NEW.societe_id AND u.id = auteur;
  IF le_statut IS DISTINCT FROM 'actif' THEN
    RAISE EXCEPTION 'garde_auteur_avec_expert_comptable : compte suspendu ou retiré';
  END IF;
  IF le_role = 'proprietaire' THEN
    RETURN NEW;
  END IF;
  -- l'expert-comptable déclaré : le compte de sa déclaration en cours, dans un établissement qu'elle ouvre ou pour
  -- « Toute la société »
  IF le_role = 'expert_comptable' THEN
    SELECT l.etat, l.tous_les_etablissements INTO l_etat, l_tous FROM public.liens_cabinet l
     WHERE l.societe_id = NEW.societe_id AND l.id = lien AND l.cabinet_id IS NULL;
    IF l_etat IS DISTINCT FROM 'declare'
       OR NOT EXISTS (SELECT 1 FROM public.comptes_expert_comptable c
                       WHERE c.societe_id = NEW.societe_id AND c.lien_id = lien AND c.user_id = auteur)
       OR (etablissement IS NOT NULL AND NOT l_tous AND NOT EXISTS (SELECT 1 FROM public.etablissements_cabinet x
             WHERE x.societe_id = NEW.societe_id AND x.lien_id = lien AND x.etablissement_id = etablissement)) THEN
      RAISE EXCEPTION 'garde_auteur_avec_expert_comptable : expert-comptable hors de sa déclaration';
    END IF;
    RETURN NEW;
  END IF;
  -- « Toute la société » : l'administrateur, quelle que soit sa portée (comptes-et-equipe.md:57) ; un établissement :
  -- un compte qui y est affecté (l'administrateur aussi par son affectation à tous)
  IF etablissement IS NULL AND le_role = 'administrateur' THEN
    RETURN NEW;
  END IF;
  IF etablissement IS NOT NULL AND le_role IN ('administrateur', 'membre', 'membre_cabinet') AND EXISTS (
       SELECT 1 FROM public.affectations a
        WHERE a.societe_id = NEW.societe_id AND a.user_id = auteur
          AND (a.etablissement_id = etablissement OR (a.etablissement_id IS NULL AND le_role = 'administrateur'))) THEN
    RETURN NEW;
  END IF;
  RAISE EXCEPTION 'garde_auteur_avec_expert_comptable : compte non autorisé';
END $$;
REVOKE EXECUTE ON FUNCTION public.garde_auteur_avec_expert_comptable() FROM PUBLIC;
CREATE POLICY users_fn_auteur_ec_lecture ON users FOR SELECT TO piliqi_migrations USING (societe_id = :S);
CREATE POLICY users_fn_auteur_ec_verrou ON users FOR UPDATE TO piliqi_migrations USING (societe_id = :S) WITH CHECK (false);
CREATE POLICY affectations_fn_auteur_ec_lecture ON affectations FOR SELECT TO piliqi_migrations USING (societe_id = :S);
CREATE POLICY liens_cabinet_fn_auteur_ec_lecture ON liens_cabinet FOR SELECT TO piliqi_migrations
  USING (societe_id = :S AND cabinet_id IS NULL);
CREATE POLICY liens_cabinet_fn_auteur_ec_verrou ON liens_cabinet FOR UPDATE TO piliqi_migrations
  USING (societe_id = :S AND cabinet_id IS NULL) WITH CHECK (false);
CREATE POLICY comptes_expert_comptable_fn_auteur_ec_lecture ON comptes_expert_comptable FOR SELECT TO piliqi_migrations
  USING (societe_id = :S);
CREATE POLICY etablissements_cabinet_fn_auteur_ec_lecture ON etablissements_cabinet FOR SELECT TO piliqi_migrations
  USING (societe_id = :S);
-- forme : CREATE TRIGGER <t>_20_auteur BEFORE INSERT OR UPDATE OF auteur_id, etablissement_id, lien_id ON <t>
--   FOR EACH ROW EXECUTE FUNCTION public.garde_auteur_avec_expert_comptable('auteur_id', 'lien_id');
CREATE TRIGGER depenses_essai_20_auteur BEFORE INSERT OR UPDATE OF auteur_id, etablissement_id, lien_id ON depenses_essai
  FOR EACH ROW EXECUTE FUNCTION public.garde_auteur_avec_expert_comptable('auteur_id', 'lien_id');
""")

# ------------------------------------------------------------------ T01 : depenses_essai sans contexte
rep("""  + essai.compte('SELECT 1 FROM demandes_editeur') + essai.compte('SELECT 1 FROM fiches_de_la_societe') = 0, 'T01 sans contexte, aucune ligne');""",
    """  + essai.compte('SELECT 1 FROM demandes_editeur') + essai.compte('SELECT 1 FROM fiches_de_la_societe')
  + essai.compte('SELECT 1 FROM depenses_essai') = 0, 'T01 sans contexte, aucune ligne');""")

# ------------------------------------------------------------------ B4 : T04 sans le retrait fait par l'essai
rep("""-- fonctions des extensions sans EXECUTE pour PUBLIC (par le superutilisateur, seul à le pouvoir) : la recherche passe
-- encore par l'index par trigrammes, les fonctions de la classe d'opérateurs n'étant jamais appelées par un rôle
DO $$
DECLARE f regprocedure;
BEGIN
  FOR f IN SELECT p.oid::regprocedure FROM pg_proc p JOIN pg_depend d ON d.classid = 'pg_proc'::regclass AND d.objid = p.oid AND d.deptype = 'e'
            JOIN pg_extension x ON x.oid = d.refobjid WHERE x.extname IN ('pg_trgm', 'btree_gin') LOOP
    EXECUTE format('REVOKE EXECUTE ON FUNCTION %s FROM PUBLIC', f);
  END LOOP;
END $$;
SELECT essai.verifie(""", """-- fonctions des extensions sans EXECUTE pour PUBLIC (retiré par le script d'installation) : la recherche passe encore
-- par l'index par trigrammes, les fonctions de la classe d'opérateurs n'étant jamais appelées par un rôle
SELECT essai.verifie(""")

# ------------------------------------------------------------------ T19, T20 (fin de la section 5)
rep("""SELECT essai.poser('4', '5', '5', '5', '4');
SELECT essai.refus($$SELECT public.jour_de_l_etablissement(5, now())$$, 'P0001', 'T17 établissement sans territoire : refusé');
""", """SELECT essai.poser('4', '5', '5', '5', '4');
SELECT essai.refus($$SELECT public.jour_de_l_etablissement(5, now())$$, 'P0001', 'T17 établissement sans territoire : refusé');
-- T19 garde_auteur_avec_expert_comptable : table « Société et établissement » que l'expert-comptable déclaré écrit
-- (comptes-et-equipe.md:58), refusée à lui dans une table d'un établissement (cabinets.md:61) ; tout dans une
-- transaction annulée
SELECT essai.poser('1', '', '1,2', '', '');
BEGIN;
SELECT etablissements AS v_ec FROM public.verrouiller_lien_du_cabinet(:'lien3', 5, 'charges', NULL, 'saisir') \\gset
SELECT essai.verifie(:'v_ec' = '1,2', 'T19 geste de l''expert-comptable : sa déclaration verrouillée, ses établissements rendus');
-- « Toute la société » : aucun établissement où écrire, la société où écrire posée (tables-de-la-base.md:127)
SELECT essai.poser_dans_la_transaction('1', '', :'v_ec', '', '1');
SELECT essai.verifie(essai.touchees($$INSERT INTO depenses_essai (societe_id, etablissement_id, lien_id, libelle, auteur_id, created_at, updated_at)
  VALUES (1, NULL, 3, 'Charge de la société', 5, now(), now())$$) = 1, 'T19 expert-comptable déclaré : charge de « Toute la société » acceptée');
SELECT essai.refus($$INSERT INTO depenses_essai (societe_id, etablissement_id, lien_id, libelle, auteur_id, created_at, updated_at)
  VALUES (1, NULL, NULL, 'Sans déclaration', 5, now(), now())$$, 'P0001', 'T19 expert-comptable sans le lien de sa déclaration : refusé');
SELECT essai.refus($$INSERT INTO depenses_essai (societe_id, etablissement_id, lien_id, libelle, auteur_id, created_at, updated_at)
  VALUES (1, NULL, 1, 'Lien d''un cabinet', 5, now(), now())$$, 'P0001', 'T19 expert-comptable sur le lien d''un cabinet : refusé');
SELECT essai.refus($$INSERT INTO depenses_essai (societe_id, etablissement_id, lien_id, libelle, auteur_id, created_at, updated_at)
  VALUES (1, NULL, NULL, 'Vendeur', 2, now(), now())$$, 'P0001', 'T19 vendeur sur « Toute la société » : refusé');
SELECT essai.verifie(essai.touchees($$INSERT INTO depenses_essai (societe_id, etablissement_id, lien_id, libelle, auteur_id, created_at, updated_at)
  VALUES (1, NULL, NULL, 'Administrateur', 4, now(), now()), (1, NULL, NULL, 'Propriétaire', 1, now(), now())$$) = 2,
  'T19 administrateur et propriétaire sur « Toute la société » : acceptés');
-- un établissement : celui de la ligne seul où écrire
SELECT essai.poser_dans_la_transaction('1', '', :'v_ec', '1', '1');
SELECT essai.verifie(essai.touchees($$INSERT INTO depenses_essai (societe_id, etablissement_id, lien_id, libelle, auteur_id, created_at, updated_at)
  VALUES (1, 1, 3, 'Charge de A', 5, now(), now())$$) = 1, 'T19 expert-comptable déclaré : charge de l''établissement A acceptée');
SELECT essai.refus($$INSERT INTO documents_essai (societe_id, etablissement_id, statut, nom, total_ttc, auteur_id, created_at, updated_at)
  VALUES (1, 1, 'brouillon', 'Expert-comptable', 1, 5, now(), now())$$, 'P0001', 'T19 expert-comptable dans une table d''un établissement, même contexte : refusé');
SELECT essai.verifie(essai.touchees($$INSERT INTO depenses_essai (societe_id, etablissement_id, lien_id, libelle, auteur_id, created_at, updated_at)
  VALUES (1, 1, NULL, 'Vendeur de A', 2, now(), now())$$) = 1, 'T19 vendeur de A sur l''établissement A : accepté');
SELECT essai.refus($$INSERT INTO depenses_essai (societe_id, etablissement_id, lien_id, libelle, auteur_id, created_at, updated_at)
  VALUES (1, 1, NULL, 'Vendeur de B', 3, now(), now())$$, 'P0001', 'T19 vendeur de B sur l''établissement A : refusé');
SELECT essai.refus($$INSERT INTO depenses_essai (societe_id, etablissement_id, lien_id, libelle, auteur_id, created_at, updated_at)
  VALUES (1, 1, 3, 'Auteur étranger', 6, now(), now())$$, 'P0001', 'T19 auteur d''une autre société : introuvable');
ROLLBACK;
SELECT essai.verifie(essai.contexte() = '1||1,2|||||', 'T19 contexte de la page revenu après le geste annulé');
\\c essai_socle postgres
-- administrateur d'une sélection d'établissements, déclaration réduite à A, déclaration finie, garde mal posée
BEGIN;
UPDATE affectations SET etablissement_id = 2 WHERE societe_id = 1 AND user_id = 4;
UPDATE liens_cabinet SET tous_les_etablissements = false WHERE id = 3;
INSERT INTO etablissements_cabinet (societe_id, lien_id, etablissement_id) VALUES (1, 3, 1);
SET LOCAL ROLE piliqi_app;
SELECT essai.poser_dans_la_transaction('1', '', '1,2', '1,2', '1');
SELECT essai.verifie(essai.touchees($$INSERT INTO depenses_essai (societe_id, etablissement_id, lien_id, libelle, auteur_id, created_at, updated_at)
  VALUES (1, NULL, NULL, 'Administrateur de B', 4, now(), now()), (1, 2, NULL, 'Administrateur de B, dans B', 4, now(), now())$$) = 2,
  'T19 administrateur d''une sélection : « Toute la société » et son établissement acceptés (comptes-et-equipe.md:57)');
SELECT essai.refus($$INSERT INTO depenses_essai (societe_id, etablissement_id, lien_id, libelle, auteur_id, created_at, updated_at)
  VALUES (1, 1, NULL, 'Administrateur de B, dans A', 4, now(), now())$$, 'P0001', 'T19 administrateur d''une sélection hors d''elle : refusé');
SELECT essai.verifie(essai.touchees($$INSERT INTO depenses_essai (societe_id, etablissement_id, lien_id, libelle, auteur_id, created_at, updated_at)
  VALUES (1, 1, 3, 'Charge de A', 5, now(), now())$$) = 1, 'T19 déclaration réduite à A : charge de A acceptée');
SELECT essai.refus($$INSERT INTO depenses_essai (societe_id, etablissement_id, lien_id, libelle, auteur_id, created_at, updated_at)
  VALUES (1, 2, 3, 'Charge de B', 5, now(), now())$$, 'P0001', 'T19 déclaration réduite à A : charge de B refusée');
RESET ROLE;
UPDATE liens_cabinet SET etat = 'fini' WHERE id = 3;
SET LOCAL ROLE piliqi_app;
SELECT essai.refus($$INSERT INTO depenses_essai (societe_id, etablissement_id, lien_id, libelle, auteur_id, created_at, updated_at)
  VALUES (1, NULL, 3, 'Déclaration finie', 5, now(), now())$$, 'P0001', 'T19 déclaration finie : expert-comptable refusé');
RESET ROLE;
CREATE TRIGGER documents_essai_21_essai BEFORE INSERT ON documents_essai
  FOR EACH ROW EXECUTE FUNCTION public.garde_auteur_avec_expert_comptable('auteur_id', 'auteur_id');
CREATE TRIGGER depenses_essai_21_essai BEFORE INSERT ON depenses_essai
  FOR EACH ROW EXECUTE FUNCTION public.garde_auteur_de_l_etablissement('auteur_id');
SET LOCAL ROLE piliqi_app;
SELECT essai.poser_dans_la_transaction('1', '1', '1', '1', '1');
SELECT essai.refus($$INSERT INTO documents_essai (societe_id, etablissement_id, statut, nom, total_ttc, auteur_id, created_at, updated_at)
  VALUES (1, 1, 'brouillon', 'Garde mal posée', 1, 1, now(), now())$$, 'P0001', 'T19 garde de l''expert-comptable sur une table d''un établissement : refusée');
SELECT essai.poser_dans_la_transaction('1', '', '1,2', '', '1');
SELECT essai.refus($$INSERT INTO depenses_essai (societe_id, etablissement_id, lien_id, libelle, auteur_id, created_at, updated_at)
  VALUES (1, NULL, NULL, 'Garde de L04 sans WHEN', 1, now(), now())$$, 'P0001', 'T19 garde de l''établissement sur une ligne sans établissement (WHEN absent) : refusée');
RESET ROLE;
ROLLBACK;
SELECT essai.verifie(NOT EXISTS (SELECT 1 FROM depenses_essai) AND (SELECT etat FROM liens_cabinet WHERE id = 3) = 'declare'
  AND (SELECT etablissement_id FROM affectations WHERE societe_id = 1 AND user_id = 4) IS NULL, 'T19 tout annulé');
\\c essai_socle piliqi_app
SET statement_timeout = '5s';
-- T20 compte suspendu ou retiré : refusé par les deux gardes et par verrouiller_lien_du_cabinet, relu sous le verrou
SELECT essai.poser('1', '1', '1', '1', '1');
BEGIN;
UPDATE users SET statut = 'suspendu', updated_at = now() WHERE id = 2;
SELECT essai.refus($$INSERT INTO documents_essai (societe_id, etablissement_id, statut, nom, total_ttc, auteur_id, created_at, updated_at)
  VALUES (1, 1, 'brouillon', 'Vendeur suspendu', 1, 2, now(), now())$$, 'P0001', 'T20 garde de l''établissement : vendeur suspendu refusé');
SELECT essai.refus($$INSERT INTO depenses_essai (societe_id, etablissement_id, lien_id, libelle, auteur_id, created_at, updated_at)
  VALUES (1, 1, NULL, 'Vendeur suspendu', 2, now(), now())$$, 'P0001', 'T20 garde de l''expert-comptable : vendeur suspendu refusé');
UPDATE users SET statut = 'retire', updated_at = now() WHERE id = 2;
SELECT essai.refus($$INSERT INTO documents_essai (societe_id, etablissement_id, statut, nom, total_ttc, auteur_id, created_at, updated_at)
  VALUES (1, 1, 'brouillon', 'Vendeur retiré', 1, 2, now(), now())$$, 'P0001', 'T20 garde de l''établissement : vendeur retiré refusé');
SELECT essai.poser_dans_la_transaction('1', '', '1,2', '', '1');
UPDATE users SET statut = 'suspendu', updated_at = now() WHERE id = 5;
SELECT essai.refus(format($$SELECT * FROM public.verrouiller_lien_du_cabinet(%L, 5, 'charges', NULL, 'saisir')$$, :'lien3'), 'P0001',
  'T20 verrouiller_lien_du_cabinet : expert-comptable suspendu refusé');
SELECT essai.refus($$INSERT INTO depenses_essai (societe_id, etablissement_id, lien_id, libelle, auteur_id, created_at, updated_at)
  VALUES (1, NULL, 3, 'Expert-comptable suspendu', 5, now(), now())$$, 'P0001', 'T20 garde de l''expert-comptable : expert-comptable suspendu refusé');
ROLLBACK;
SELECT essai.poser('3', '', '4', '4', '3', '1', '1');
BEGIN;
UPDATE users SET statut = 'retire', updated_at = now() WHERE id = 8;
SELECT essai.refus(format($$SELECT * FROM public.verrouiller_lien_du_cabinet(%L, 8, 'charges', NULL, 'saisir')$$, :'lien1'), 'P0001',
  'T20 verrouiller_lien_du_cabinet : membre du cabinet retiré refusé');
ROLLBACK;
SELECT essai.verifie(essai.compte($$SELECT 1 FROM users WHERE statut <> 'actif'$$) = 0, 'T20 tout annulé : chaque compte du cabinet actif');
SELECT essai.poser('1', '', '1,2', '1,2', '1');
SELECT essai.verifie(essai.compte($$SELECT 1 FROM users WHERE statut <> 'actif'$$) = 0, 'T20 tout annulé : chaque compte de la société actif');
""")

# ------------------------------------------------------------------ C7 à C9 : statut et déclaration contre écriture
rep("""-- C4 jeton d'une demande répétée : même jeton en même temps""", """-- C7 compte de l'auteur : l'écriture en cours (FOR SHARE) contre sa suspension (FOR UPDATE), dans les deux sens
SELECT essai.verifie(essai.distant('c1', $$SELECT essai.poser('1', '1', '1', '1', '1')$$) = 'aucun', 'C7 c1 dans le panneau de A');
SELECT essai.verifie(essai.distant('c2', $$SELECT essai.poser('1', '', '1,2', '1,2', '1')$$) = 'aucun', 'C7 c2 dans l''espace de la société Alpha');
SELECT essai.dblink_exec('c1', 'BEGIN');
SELECT essai.verifie(essai.distant('c1', $$INSERT INTO documents_essai (societe_id, etablissement_id, statut, nom, total_ttc, auteur_id, created_at, updated_at) VALUES (1, 1, 'brouillon', 'Avant la suspension', 1, 2, now(), now())$$) = 'aucun',
  'C7 c1 : écriture du vendeur en cours');
SELECT essai.verifie(essai.distant('c2', $$UPDATE users SET statut = 'suspendu', updated_at = now() WHERE id = 2$$) LIKE '55P03%',
  'C7 la suspension attend l''écriture en cours');
SELECT essai.dblink_exec('c1', 'ROLLBACK');
SELECT essai.dblink_exec('c2', 'BEGIN');
SELECT essai.dblink_exec('c2', $$UPDATE users SET statut = 'suspendu', updated_at = now() WHERE id = 2$$);
SELECT essai.verifie(essai.distant('c1', $$INSERT INTO documents_essai (societe_id, etablissement_id, statut, nom, total_ttc, auteur_id, created_at, updated_at) VALUES (1, 1, 'brouillon', 'Pendant la suspension', 1, 2, now(), now())$$) LIKE '55P03%',
  'C7 une écriture du vendeur attend la suspension en cours');
SELECT essai.dblink_exec('c2', 'COMMIT');
SELECT essai.verifie(essai.distant('c1', $$INSERT INTO documents_essai (societe_id, etablissement_id, statut, nom, total_ttc, auteur_id, created_at, updated_at) VALUES (1, 1, 'brouillon', 'Après la suspension', 1, 2, now(), now())$$) LIKE 'P0001%suspendu ou retiré%',
  'C7 après la suspension, l''écriture du vendeur est refusée');
SELECT essai.dblink_exec('c2', $$UPDATE users SET statut = 'actif', updated_at = now() WHERE id = 2$$);
-- C8 compte du cabinet : le geste (verrouiller_lien_du_cabinet) contre la suspension du membre, dans les deux sens
SELECT essai.verifie(essai.distant('c1', $$SELECT essai.poser('3', '', '4', '4', '3', '1', '1')$$) = 'aucun', 'C8 c1 dans l''espace du cabinet Gamma');
SELECT essai.verifie(essai.distant('c2', $$SELECT essai.poser('3', '', '4', '4', '3', '1', '1')$$) = 'aucun', 'C8 c2 dans l''espace du cabinet Gamma');
SELECT essai.dblink_exec('c1', 'BEGIN');
SELECT essai.verifie(essai.distant('c1', format($$SELECT * FROM public.verrouiller_lien_du_cabinet(%L, 8, 'charges', NULL, 'saisir')$$, :'lien1')) = 'aucun',
  'C8 c1 : geste du membre du cabinet en cours');
SELECT essai.verifie(essai.distant('c2', $$UPDATE users SET statut = 'suspendu', updated_at = now() WHERE id = 8$$) LIKE '55P03%',
  'C8 la suspension du membre attend son geste en cours');
SELECT essai.dblink_exec('c1', 'COMMIT');
SELECT essai.dblink_exec('c2', 'BEGIN');
SELECT essai.dblink_exec('c2', $$UPDATE users SET statut = 'suspendu', updated_at = now() WHERE id = 8$$);
SELECT essai.verifie(essai.distant('c1', format($$SELECT * FROM public.verrouiller_lien_du_cabinet(%L, 8, 'charges', NULL, 'saisir')$$, :'lien1')) LIKE '55P03%',
  'C8 un geste du membre attend sa suspension en cours');
SELECT essai.dblink_exec('c2', 'COMMIT');
SELECT essai.verifie(essai.distant('c1', format($$SELECT * FROM public.verrouiller_lien_du_cabinet(%L, 8, 'charges', NULL, 'saisir')$$, :'lien1')) LIKE 'P0001%suspendu ou retiré%',
  'C8 après la suspension, le geste du membre est refusé');
SELECT essai.dblink_exec('c2', $$UPDATE users SET statut = 'actif', updated_at = now() WHERE id = 8$$);
-- C9 expert-comptable déclaré : son écriture d'une charge (déclaration FOR SHARE) contre la fin de la déclaration
SELECT essai.verifie(essai.distant('c1', $$SELECT essai.poser('1', '', '1,2', '', '1')$$) = 'aucun', 'C9 c1 : geste de l''expert-comptable, « Toute la société »');
SELECT essai.verifie(essai.distant('c2', $$SELECT essai.poser('1', '', '1,2', '1,2', '1')$$) = 'aucun', 'C9 c2 dans l''espace de la société Alpha');
SELECT essai.dblink_exec('c1', 'BEGIN');
SELECT essai.verifie(essai.distant('c1', $$INSERT INTO depenses_essai (societe_id, etablissement_id, lien_id, libelle, auteur_id, created_at, updated_at) VALUES (1, NULL, 3, 'Avant la fin', 5, now(), now())$$) = 'aucun',
  'C9 c1 : charge de l''expert-comptable en cours');
SELECT essai.verifie(essai.distant('c2', 'SELECT 1 FROM liens_cabinet WHERE id = 3 FOR UPDATE') LIKE '55P03%',
  'C9 la fin de la déclaration attend la charge en cours');
SELECT essai.dblink_exec('c1', 'ROLLBACK');
SELECT essai.dblink_exec('c2', 'BEGIN');
SELECT essai.dblink_exec('c2', $$UPDATE liens_cabinet SET etat = 'fini', updated_at = now() WHERE id = 3$$);
SELECT essai.verifie(essai.distant('c1', $$INSERT INTO depenses_essai (societe_id, etablissement_id, lien_id, libelle, auteur_id, created_at, updated_at) VALUES (1, NULL, 3, 'Pendant la fin', 5, now(), now())$$) LIKE '55P03%',
  'C9 une charge de l''expert-comptable attend la fin de la déclaration en cours');
SELECT essai.dblink_exec('c2', 'COMMIT');
SELECT essai.verifie(essai.distant('c1', $$INSERT INTO depenses_essai (societe_id, etablissement_id, lien_id, libelle, auteur_id, created_at, updated_at) VALUES (1, NULL, 3, 'Après la fin', 5, now(), now())$$) LIKE 'P0001%hors de sa déclaration%',
  'C9 après la fin de la déclaration, la charge de l''expert-comptable est refusée');
SELECT essai.dblink_exec('c2', $$UPDATE liens_cabinet SET etat = 'declare', updated_at = now() WHERE id = 3$$);
SELECT essai.verifie(essai.distant_compte('c2', $$SELECT 1 FROM users WHERE societe_id = 1 AND statut = 'actif'$$) = 5
  AND essai.distant_compte('c2', $$SELECT 1 FROM depenses_essai$$) = 0
  AND essai.distant_compte('c2', $$SELECT 1 FROM liens_cabinet WHERE id = 3 AND etat = 'declare'$$) = 1, 'C7 à C9 : état de départ rendu');
SELECT essai.verifie(essai.distant('c1', $$SELECT essai.poser('1', '1', '1', '1', '1')$$) = 'aucun', 'C9 c1 rendu au panneau de A pour la suite');
-- C4 jeton d'une demande répétée : même jeton en même temps""")

# ------------------------------------------------------------------ N6 : V02
rep("""  WHEN p.polroles[1]::regrole::text = 'piliqi_migrations' AND p.polname ~ '_suppression$' AND p.polcmd <> 'd' THEN 'suppression sans FOR DELETE'
  END AS faute) f""", """  WHEN p.polroles[1]::regrole::text = 'piliqi_migrations' AND p.polname ~ '_suppression$' AND p.polcmd <> 'd' THEN 'suppression sans FOR DELETE'
  WHEN pg_get_expr(p.polqual, p.polrelid) = 'true' AND p.polname <> c.relname || '_fn_recherche_lecture' THEN 'USING (true) hors de <table>_fn_recherche_lecture'
  WHEN pg_get_expr(p.polwithcheck, p.polrelid) = 'true' THEN 'WITH CHECK (true)'
  END AS faute) f""")
rep("""('V02', 'forme et nom de chaque politique : FOR, un rôle, permissive, <table>_<commande> ou <table>_fn_<sujet>_<commande>', $c$""",
    """('V02', 'forme et nom de chaque politique : FOR, un rôle, permissive, <table>_<commande> ou <table>_fn_<sujet>_<commande>, USING (true) sous <table>_fn_recherche_lecture seule', $c$""")

# ------------------------------------------------------------------ B4 : V05 et V11 sans exception d'extension
rep("""WHERE n.nspname = 'public'
  AND NOT EXISTS (SELECT 1 FROM pg_depend d WHERE d.classid = 'pg_proc'::regclass AND d.objid = p.oid AND d.deptype = 'e')
  AND EXISTS (SELECT 1 FROM aclexplode(coalesce(p.proacl, acldefault('f', p.proowner))) a WHERE a.grantee = 0 AND a.privilege_type = 'EXECUTE')""",
    """WHERE n.nspname = 'public'
  AND EXISTS (SELECT 1 FROM aclexplode(coalesce(p.proacl, acldefault('f', p.proowner))) a WHERE a.grantee = 0 AND a.privilege_type = 'EXECUTE')""")
rep("""('V05', 'aucune fonction exécutable par PUBLIC, droits par défaut compris (acldefault)', $c$""",
    """('V05', 'aucune fonction exécutable par PUBLIC, fonctions des extensions et droits par défaut compris (acldefault)', $c$""")
rep("""  UNION ALL SELECT 'n''appartient pas au rôle des migrations' WHERE p.proowner <> 'piliqi_migrations'::regrole::oid
) x
WHERE n.nspname = 'public' AND NOT EXISTS (SELECT 1 FROM pg_depend d WHERE d.classid = 'pg_proc'::regclass AND d.objid = p.oid AND d.deptype = 'e')""",
    """  UNION ALL SELECT 'n''appartient pas au rôle des migrations' WHERE p.proowner <> 'piliqi_migrations'::regrole::oid
     AND NOT (EXISTS (SELECT 1 FROM pg_depend d JOIN pg_extension x ON x.oid = d.refobjid WHERE d.classid = 'pg_proc'::regclass
                      AND d.objid = p.oid AND d.deptype = 'e' AND x.extname IN ('pg_trgm', 'btree_gin'))
              AND EXISTS (SELECT 1 FROM pg_roles r WHERE r.oid = p.proowner AND r.rolsuper))
) x
WHERE n.nspname = 'public'""")
rep("""('V11', 'fonctions : SECURITY DEFINER avec search_path, déclencheurs exécutables par personne, figement en SECURITY INVOKER, propriétaire', $c$""",
    """('V11', 'fonctions : SECURITY DEFINER avec search_path, déclencheurs exécutables par personne, figement en SECURITY INVOKER, propriétaire (le superutilisateur pour pg_trgm et btree_gin seules)', $c$""")
rep("""SELECT count(*) AS fonctions_d_extension_exceptees_de_v05_et_v11 FROM pg_proc p JOIN pg_namespace n ON n.oid = p.pronamespace
  WHERE n.nspname = 'public' AND EXISTS (SELECT 1 FROM pg_depend d WHERE d.classid = 'pg_proc'::regclass AND d.objid = p.oid AND d.deptype = 'e');
""", "")

# ------------------------------------------------------------------ section 9 : fautes de N6 et B4
rep("""\\echo '=== 9. Les contrôles trouvent chacun une faute posée exprès ==='
\\c essai_socle postgres
GRANT essai_ecrivain TO piliqi_app;""", """\\echo '=== 9. Les contrôles trouvent chacun une faute posée exprès ==='
\\c essai_socle postgres
GRANT essai_ecrivain TO piliqi_app;
-- une autre extension dans public, ses fonctions exécutables par PUBLIC (V05) et au superutilisateur (V11)
CREATE EXTENSION pgcrypto SCHEMA public;""")
rep("""CREATE POLICY essai_fautes_lecture ON essai_fautes FOR SELECT TO piliqi_app USING (societe_id = current_setting('piliqi.societe')::bigint);""",
    """CREATE POLICY essai_fautes_lecture ON essai_fautes FOR SELECT TO piliqi_app USING (societe_id = current_setting('piliqi.societe')::bigint);
CREATE POLICY essai_fautes_fn_tout_lecture ON essai_fautes FOR SELECT TO piliqi_migrations USING (true);""")
rep("""SELECT essai.verifie(detail LIKE '%essai_sans_portee : sécurité des lignes non activée%', 'V01 trouve une table sans colonne de portée ni sécurité des lignes')
  FROM essai.controler() WHERE code = 'V01';
\\c essai_socle postgres
REVOKE essai_ecrivain FROM piliqi_app;""", """SELECT essai.verifie(detail LIKE '%essai_sans_portee : sécurité des lignes non activée%', 'V01 trouve une table sans colonne de portée ni sécurité des lignes')
  FROM essai.controler() WHERE code = 'V01';
SELECT essai.verifie(detail LIKE '%essai_fautes.essai_fautes_fn_tout_lecture : USING (true) hors de <table>_fn_recherche_lecture%'
  AND detail NOT LIKE '%documents_essai_fn_recherche_lecture%', 'V02 trouve USING (true) sous un autre nom que <table>_fn_recherche_lecture, et lui seul')
  FROM essai.controler() WHERE code = 'V02';
SELECT essai.verifie(detail LIKE '%digest(text,text) : EXECUTE à PUBLIC%' AND detail NOT LIKE '%similarity%', 'V05 trouve les fonctions d''une autre extension exécutables par PUBLIC, et elles seules')
  FROM essai.controler() WHERE code = 'V05';
SELECT essai.verifie(detail LIKE '%digest(text,text) : n''appartient pas au rôle des migrations%' AND detail NOT LIKE '%similarity%',
  'V11 trouve les fonctions d''une autre extension au superutilisateur, et elles seules') FROM essai.controler() WHERE code = 'V11';
\\c essai_socle postgres
REVOKE essai_ecrivain FROM piliqi_app;
DROP EXTENSION pgcrypto;""")

open(F, 'w', encoding='utf-8').write(t)
print('essai-socle.sql corrigé :', len(t), 'caractères')
