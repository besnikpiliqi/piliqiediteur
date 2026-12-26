"""Corrections de sortie/commun/tables-de-la-base.donnees.md après la vérification 1 du socle : script d'installation
avec les extensions (B4), gardes de l'auteur et leurs niveaux (B5), formes de clés manquantes (N7), modèle du niveau
Société et établissement soumis (N8), USING (true) et sa consigne (N6), renvois aux points par leur sujet (N5).
Chaque remplacement doit trouver son texte une seule fois. Usage : python3 -I corriger_annexe_1.py"""
F = '/tmp/claude-0/s/776445562285/scratchpad/plan-parties/sortie/commun/tables-de-la-base.donnees.md'
t = open(F, encoding='utf-8').read()


def rep(a, b):
    global t
    assert t.count(a) == 1, (t.count(a), a[:100])
    t = t.replace(a, b)


rep("grappe jetable : 162 vérifications, aucune erreur ; détail dans `tables-de-la-base.donnees-2.md`).",
    "grappe jetable : 213 vérifications, aucune erreur ; détail dans `tables-de-la-base.donnees-2.md`). Les points "
    "ouverts sont dans la section 9 du fichier principal, chacun désigné ici par son sujet.")
rep("nouveau réglage (point 6 de `tables-de-la-base.donnees-2.md`).",
    "nouveau réglage (section 9, point « société où écrire »).")
rep("-- Racine : etablissements (création par sa fonction seule, jamais d'ajout par PILIQI : point 14 de l'annexe 2)",
    "-- Racine : etablissements (création par sa fonction seule, jamais d'ajout par PILIQI : section 9, point « création\n"
    "-- d'un établissement »)")
rep("Seule exception, la recherche « contient » : `<t>_fn_recherche_lecture … USING (true)`, la fonction filtrant elle-même "
    "par l'établissement ou la société du contexte en `bigint` comparé par `=` (point 3 de la section 9 du fichier principal).",
    "Seule exception, la recherche « contient » : `<t>_fn_recherche_lecture … USING (true)`, la fonction filtrant elle-même "
    "par l'établissement ou la société du contexte en `bigint` comparé par `=` (section 9, point « recherche »). Le contrôle "
    "V02 refuse `USING (true)` et `WITH CHECK (true)` sous tout autre nom. Les politiques permissives s'additionnent : sur "
    "une table qui a cette politique, chaque autre fonction du rôle des migrations lit toutes ses lignes ; chacune y filtre "
    "donc elle-même par le contexte, et la fiche de la table le dit, fonction par fonction.")
rep("""  LOCALE_PROVIDER builtin BUILTIN_LOCALE 'C.UTF-8';
-- dans la base :
REVOKE ALL ON DATABASE piliqi FROM PUBLIC;          -- ni CONNECT ni TEMPORARY pour PUBLIC""",
    """  LOCALE_PROVIDER builtin BUILTIN_LOCALE 'C.UTF-8';
\\connect piliqi
REVOKE ALL ON DATABASE piliqi FROM PUBLIC;          -- ni CONNECT ni TEMPORARY pour PUBLIC""")
rep("""ALTER DEFAULT PRIVILEGES FOR ROLE piliqi_migrations GRANT SELECT ON SEQUENCES TO piliqi_controle;
```
""", """ALTER DEFAULT PRIVILEGES FOR ROLE piliqi_migrations GRANT SELECT ON SEQUENCES TO piliqi_controle;
-- extensions (tables-de-la-base.md:191) : créées ici par le superutilisateur, seul à pouvoir retirer EXECUTE à PUBLIC
-- sur leurs fonctions (tables-de-la-base.md:168) ; la recherche passe encore par l'index par trigrammes (essai T04)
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
```
""")
rep("- Extensions `pg_trgm` et `btree_gin` : créées par le rôle des migrations (extensions de confiance), leurs fonctions "
    "appartiennent au superutilisateur d'amorçage, avec `EXECUTE` à `PUBLIC`, que lui seul peut retirer ; ce retrait laisse "
    "passer la recherche par l'index par trigrammes (essai T04). Point 4 de `tables-de-la-base.donnees-2.md`.",
    "- Extensions `pg_trgm` et `btree_gin` : créées par le script d'installation ; elles et leurs fonctions appartiennent au "
    "superutilisateur, sans `EXECUTE` pour `PUBLIC` ; la première migration garde `CREATE EXTENSION IF NOT EXISTS`, sans "
    "effet sur elles, et ne les retire jamais. V05 ne les excepte pas ; V11 excepte, des seules fonctions de ces deux "
    "extensions, leur propriétaire superutilisateur. Une autre extension se demande à l'éditeur et entre au script "
    "d'installation de même (essai : V05 et V11 trouvent `pgcrypto` créée dans `public`).")
rep("""CONSTRAINT <t>_societe_id_<x>_id_fk FOREIGN KEY (societe_id, <x>_id) REFERENCES <x> (societe_id, id) ON DELETE RESTRICT,
CREATE INDEX <t>_societe_id_<x>_id_idx ON <t> (societe_id, <x>_id);
```
""", """CONSTRAINT <t>_societe_id_<x>_id_fk FOREIGN KEY (societe_id, <x>_id) REFERENCES <x> (societe_id, id) ON DELETE RESTRICT,
CREATE INDEX <t>_societe_id_<x>_id_idx ON <t> (societe_id, <x>_id);
-- table d'un dossier du cabinet vers une voisine du même dossier (tables-de-la-base.md:47), qui porte
-- UNIQUE (societe_id, dossier_id, id)
CONSTRAINT <t>_dossier_<x>_fk FOREIGN KEY (societe_id, dossier_id, <x>_id) REFERENCES <x> (societe_id, dossier_id, id) ON DELETE RESTRICT,
-- ligne de la société cliente vers une ligne du cabinet (tables-de-la-base.md:52), qui porte UNIQUE (societe_id, lien_id, id)
CONSTRAINT <t>_cabinet_<x>_fk FOREIGN KEY (cabinet_id, lien_id, <x>_id) REFERENCES <x> (societe_id, lien_id, id) ON DELETE RESTRICT,
```
""")
rep("Une clé simple vers `users` n'existe pas : un compte se vise par (societe_id, auteur_id) → users (societe_id, id), et "
    "`garde_auteur_de_l_etablissement` vérifie en plus son affectation (essais T02, T05, T14).",
    "Une clé simple vers `users` n'existe pas : un compte se vise par (societe_id, auteur_id) → users (societe_id, id), et "
    "la garde de l'auteur vérifie en plus son statut et son affectation (« Déclencheurs communs » ; essais T02, T05, T14, "
    "T19, T20).")
rep("- Table d'une société ou d'un établissement : `auteur_id bigint NOT NULL`, clé (societe_id, auteur_id) → users "
    "(societe_id, id).",
    "- Table d'une société ou d'un établissement : `auteur_id bigint NOT NULL`, clé (societe_id, auteur_id) → users "
    "(societe_id, id) ; une table de niveau Établissement n'a jamais de colonne `auteur_cabinet_id` : aucun compte d'un "
    "cabinet n'y écrit (cabinets.md:61).")
rep("  Un validant ou un second auteur suit la même forme (`valide_par_id`, `valide_par_cabinet_id`, contrainte "
    "`<t>_un_validant`).",
    "  Seul l'auteur qui crée la ligne va dans `auteur_id` ou `auteur_cabinet_id` ; un validant ou un second auteur suit la "
    "même forme, au nom de son geste (`<geste>_par_id`, `<geste>_par_cabinet_id`, contrainte `<t>_un_<geste>`, jamais deux "
    "à la fois), et `<geste>_par_lien_id` quand l'expert-comptable déclaré fait ce geste (« Déclencheurs communs »).")
rep("au journal, `<t>_un_auteur` dit « au plus un » (`<= 1`), une entrée de l'éditeur ou du système n'ayant aucun compte "
    "(point 11 de `tables-de-la-base.donnees-2.md`).",
    "au journal, `<t>_un_auteur` dit « au plus un » (`<= 1`), une entrée de l'éditeur ou du système n'ayant aucun compte "
    "(section 9, point « `journal_audit` »).")
rep("- Table d'un cabinet écrite aussi par la société cliente (tables-de-la-base.md:53) : `client_societe_id`, `auteur_id`, "
    "`auteur_client_id`, contraintes `<t>_un_auteur` et `<t>_client_exige CHECK (auteur_client_id IS NULL OR "
    "client_societe_id IS NOT NULL)`, clé `<t>_lien_fk` (societe_id, lien_id, client_societe_id) → liens_cabinet "
    "(cabinet_id, id, societe_id) (essai T13).",
    """- Table d'un cabinet écrite aussi par la société cliente (tables-de-la-base.md:53) :

```sql
client_societe_id bigint NULL, auteur_id bigint NULL, auteur_client_id bigint NULL,
CONSTRAINT <t>_un_auteur CHECK (num_nonnulls(auteur_id, auteur_client_id) = 1),
CONSTRAINT <t>_client_exige CHECK (auteur_client_id IS NULL OR client_societe_id IS NOT NULL),
CONSTRAINT <t>_lien_fk FOREIGN KEY (societe_id, lien_id, client_societe_id) REFERENCES liens_cabinet (cabinet_id, id, societe_id) ON DELETE RESTRICT,
CONSTRAINT <t>_societe_id_auteur_id_fk FOREIGN KEY (societe_id, auteur_id) REFERENCES users (societe_id, id) ON DELETE RESTRICT,
CONSTRAINT <t>_client_societe_id_auteur_client_id_fk FOREIGN KEY (client_societe_id, auteur_client_id) REFERENCES users (societe_id, id) ON DELETE RESTRICT,
CREATE INDEX <t>_societe_id_auteur_id_idx ON <t> (societe_id, auteur_id) WHERE auteur_id IS NOT NULL;
CREATE INDEX <t>_client_societe_id_auteur_client_id_idx ON <t> (client_societe_id, auteur_client_id) WHERE auteur_client_id IS NOT NULL;
```

  (essai T13).""")
rep("(tables-de-la-base.md:39 la nomme `type` : point 9 de `tables-de-la-base.donnees-2.md`).",
    "(tables-de-la-base.md:39 la nomme `type` : section 9, point « `type_activite` »).")
rep("- Auteur : `CREATE TRIGGER <t>_20_auteur BEFORE INSERT OR UPDATE OF auteur_id ON <t> FOR EACH ROW EXECUTE FUNCTION "
    "public.garde_auteur_de_l_etablissement('auteur_id');`.",
    """- Auteur : déclencheur `<t>_20_auteur`, par niveau (essais T14, T19, T20) :
  - Établissement, Lien et établissement : `garde_auteur_de_l_etablissement` (L04), qui refuse une ligne sans établissement, un compte suspendu ou retiré, et tout compte ni propriétaire ni affecté à l'établissement de la ligne, l'expert-comptable déclaré compris (cabinets.md:61) :

```sql
CREATE TRIGGER <t>_20_auteur BEFORE INSERT OR UPDATE OF auteur_id, etablissement_id ON <t>
  FOR EACH ROW EXECUTE FUNCTION public.garde_auteur_de_l_etablissement('auteur_id');
```

  - Société et établissement que l'expert-comptable déclaré n'écrit pas : la même, sur les seules lignes d'un établissement, `FOR EACH ROW WHEN (NEW.etablissement_id IS NOT NULL)` ; une ligne de « Toute la société » n'a pas de garde dans la base : la clé (societe_id, auteur_id) tient la société, l'action vérifie l'autorisation.
  - Société et établissement que l'expert-comptable déclaré écrit (charges : comptes-et-equipe.md:58) : `garde_auteur_avec_expert_comptable` (L50), avec la colonne du lien de sa déclaration ; d'ici L50, la garde de L04 sous `WHEN`, que la migration de L50 remplace :

```sql
CREATE TRIGGER <t>_20_auteur BEFORE INSERT OR UPDATE OF auteur_id, etablissement_id, lien_id ON <t>
  FOR EACH ROW EXECUTE FUNCTION public.garde_auteur_avec_expert_comptable('auteur_id', 'lien_id');
```

  - Société, Lien, Cabinet : pas de garde dans la base ; la clé composée tient la société, et l'action vérifie l'autorisation ; un compte du cabinet (`auteur_cabinet_id`) se vérifie dans le geste par `verrouiller_lien_du_cabinet`, un compte de la société cliente (`auteur_client_id`) par l'action de sa partie.
  - Un second auteur (`<geste>_par_id`) a son déclencheur `<t>_20_<geste>_par`, de la même garde, avec sa colonne (et `<geste>_par_lien_id` pour la garde de L50).""")
rep("- Un verrou passe seul dans sa requête, les vérifications après lui.",
    "- Un verrou passe seul dans sa requête, les vérifications après lui ; quand un geste en prend deux, la ligne du lien "
    "avant celle du compte (`verrouiller_lien_du_cabinet`, `garde_auteur_avec_expert_comptable`).")
rep("- Trait `BelongsToEtablissement` (niveaux Établissement, Lien et établissement) ou `BelongsToSociete` (Société, "
    "Société et établissement, Lien, Cabinet) ;",
    "- Trait `BelongsToEtablissement` (niveaux Établissement, Lien et établissement) ou `BelongsToSociete` (Société, "
    "Société et établissement, Lien, Cabinet ; pour Société et établissement, section 9, point « portée du niveau Société "
    "et établissement ») ;")
open(F, 'w', encoding='utf-8').write(t)
print('tables-de-la-base.donnees.md :', len(t), 'caractères')
