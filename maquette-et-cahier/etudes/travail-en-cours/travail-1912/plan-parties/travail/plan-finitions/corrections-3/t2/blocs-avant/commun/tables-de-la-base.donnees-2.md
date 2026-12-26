---
paths:
  - "database/**"
---

# Tables de la base · commun · lot de socle, verrous et essais

Lot de socle : L03 (cahier/5 § 3.1, « Sociétés, établissements et isolation »), qui crée les premières migrations et `jour_de_l_etablissement` avec `etablissements` ; L04 (« Comptes, rôles et autorisations ») crée les deux fonctions qui lisent `users` et `affectations`, nées avec ces tables ; L50 crée `garde_auteur_avec_expert_comptable` avec `comptes_expert_comptable`, qu'elle lit (`commun/securite-de-la-base.md`, « Création des tables »). Chaque signature est celle de `tables-de-la-base.noms.tsv`, tirée de l'essai par script ; une partie la recopie mot pour mot. Les formes prises à d'autres parties et les requêtes de `app:verifier-isolation` sont dans `tables-de-la-base.donnees-3.md` ; les points ouverts, dans la section 9 du fichier principal.

## Noms du socle et leur lot

| Nom | Partie | Lot | Avant ce lot |
|---|---|---|---|
| `piliqi_migrations`, `piliqi_app`, `piliqi_controle` | commun/tables-de-la-base | L03 | script d'installation, le même en développement, en CI et en production |
| `ReglesDIsolation` | commun/tables-de-la-base | L03 | repris du code existant, niveaux de section 2, « Niveaux » |
| `poser_le_contexte`, `retirer_le_contexte`, `ContexteDeLaBase::dansLaTransaction` | commun/tables-de-la-base | L03 | — |
| `sans_casse_ni_accents`, `forme_compacte` | commun/tables-de-la-base | L03 | `sans_casse_ni_accents` passe de L06 à L03 (section 9, point « `sans_casse_ni_accents` ») |
| `garde_ajout_seul`, `garde_colonnes_figees` | commun/tables-de-la-base | L03 | — |
| `fuseau_du_territoire`, `jour_de_l_etablissement` | commun/tables-de-la-base | L03 | — |
| `garde_auteur_de_l_etablissement`, `verrouiller_proprietaire_de_la_societe` | commun/tables-de-la-base | L04 | d'ici là, aucune table n'a d'auteur ni de vente |
| `InscrireAuJournal` | commun/emails-audit-et-fichiers | L05 | d'ici là, les gestes de L03 et L04 ne s'inscrivent pas ; L05 les y inscrit, ses tests compris |
| `EnregistrerJeton` | commun/demandes-repetees | L08 | d'ici là, aucun geste de la liste de demandes-repetees.md:14 n'existe |
| `verrouiller_lien_du_cabinet` | societe/cabinet-comptable | L48 | d'ici là, aucun compte d'un cabinet n'agit chez un client ; L49 et L50 la remplacent, même signature |
| `garde_auteur_avec_expert_comptable` | commun/tables-de-la-base | L50 | d'ici là, l'expert-comptable déclaré n'écrit rien ; la table des charges (L34) porte la garde de L04 sous `WHEN (NEW.etablissement_id IS NOT NULL)`, et la migration de L50 remplace ce déclencheur par le sien |

## Premières migrations (L03)

Le fuseau par défaut (migration existante, L01), les extensions, puis les fonctions qui ne lisent aucune table, chacune par `CREATE OR REPLACE FUNCTION`, née sans droit pour `PUBLIC`. Les extensions sont déjà là, créées par le script d'installation, qui a retiré `EXECUTE` à `PUBLIC` sur leurs fonctions (`tables-de-la-base.donnees.md`) : `CREATE EXTENSION IF NOT EXISTS` n'y change rien, et le `down()` de cette migration ne les retire jamais.

```sql
-- 0000_00_00_000000 : fuseau par défaut de la base (cahier/2, 0-reglages-et-fonctions-de-la-base.md)
ALTER DATABASE piliqi SET timezone TO 'UTC';  -- la base de l'environnement
-- 0000_00_00_000001 : extensions (`commun/securite-de-la-base.md`, « Création des tables ») ; le script d'installation les a créées, sans EXECUTE pour
-- PUBLIC sur leurs fonctions : IF NOT EXISTS n'y change rien ; sur une base installée sans elles, la migration les
-- crée avec EXECUTE à PUBLIC, et V05 le dit ; down() ne les retire jamais
CREATE EXTENSION IF NOT EXISTS pg_trgm;
CREATE EXTENSION IF NOT EXISTS btree_gin;
-- 0000_00_00_000002 : fonctions communes qui ne lisent aucune table (`commun/securite-de-la-base.md`, « Création des tables »)
CREATE OR REPLACE FUNCTION public.sans_casse_ni_accents(texte text) RETURNS text LANGUAGE sql IMMUTABLE STRICT PARALLEL SAFE AS $$ SELECT replace(replace(replace(replace(replace(replace(replace(replace(replace(replace(replace(replace(replace(replace(replace(lower(regexp_replace(normalize(texte, NFD), '[\u0300-\u036F\u1AB0-\u1AFF\u1DC0-\u1DFF\u20D0-\u20FF\uFE20-\uFE2F]', '', 'g')), 'æ', 'ae'), 'œ', 'oe'), 'ß', 'ss'), 'ø', 'o'), 'đ', 'd'), 'ð', 'd'), 'ħ', 'h'), 'ı', 'i'), 'ł', 'l'), 'ŀ', 'l'), 'ŧ', 't'), 'þ', 'th'), '’', ''''), '‘', ''''), 'ʼ', '''') $$;
CREATE OR REPLACE FUNCTION public.forme_compacte(texte text) RETURNS text LANGUAGE sql IMMUTABLE STRICT PARALLEL SAFE
  AS $$ SELECT upper(regexp_replace(texte, '[^0-9A-Za-z]', '', 'g')) $$;
-- Déclencheur commun des tables en ajout seul : refuse la modification, la suppression et le vidage, sauf au rôle
-- des migrations (fonctions d'effacement, remise à zéro des tests) ; SECURITY INVOKER (`commun/securite-de-la-base.md`, « Déclencheurs »)
CREATE OR REPLACE FUNCTION public.garde_ajout_seul() RETURNS trigger
  LANGUAGE plpgsql SECURITY INVOKER SET search_path = pg_catalog, public, pg_temp AS $$
BEGIN
  IF current_user = 'piliqi_migrations' THEN
    RETURN CASE WHEN TG_LEVEL = 'STATEMENT' THEN NULL WHEN TG_OP = 'DELETE' THEN OLD ELSE NEW END;
  END IF;
  IF TG_OP = 'UPDATE' THEN
    RAISE EXCEPTION '% : table en ajout seul, modification refusée', TG_TABLE_NAME;
  ELSIF TG_OP = 'DELETE' THEN
    RAISE EXCEPTION '% : table en ajout seul, suppression refusée', TG_TABLE_NAME;
  END IF;
  RAISE EXCEPTION '% : table en ajout seul, vidage refusé', TG_TABLE_NAME;
END $$;
-- Déclencheur commun du figement : colonnes nommées en arguments (aucune : toute la ligne), condition dans le WHEN
-- du déclencheur ; refuse aussi la suppression et le vidage ; compare colonne par colonne les seules colonnes
-- nommées, jamais une colonne générée (`commun/securite-de-la-base.md`, « Déclencheurs », `commun/securite-de-la-base.md`, « Déclencheurs », `commun/securite-de-la-base.md`, « Déclencheurs »)
CREATE OR REPLACE FUNCTION public.garde_colonnes_figees() RETURNS trigger
  LANGUAGE plpgsql SECURITY INVOKER SET search_path = pg_catalog, public, pg_temp AS $$
DECLARE
  ancienne jsonb;
  nouvelle jsonb;
  colonne text;
BEGIN
  IF current_user = 'piliqi_migrations' THEN
    RETURN CASE WHEN TG_LEVEL = 'STATEMENT' THEN NULL WHEN TG_OP = 'DELETE' THEN OLD ELSE NEW END;
  END IF;
  IF TG_OP = 'DELETE' THEN
    RAISE EXCEPTION '% : ligne figée, suppression refusée', TG_TABLE_NAME;
  ELSIF TG_OP = 'TRUNCATE' THEN
    RAISE EXCEPTION '% : lignes figées, vidage refusé', TG_TABLE_NAME;
  END IF;
  IF TG_NARGS = 0 THEN
    RAISE EXCEPTION '% : ligne figée, modification refusée', TG_TABLE_NAME;
  END IF;
  ancienne := to_jsonb(OLD);
  nouvelle := to_jsonb(NEW);
  FOREACH colonne IN ARRAY TG_ARGV LOOP
    IF NOT ancienne ? colonne THEN
      RAISE EXCEPTION '% : colonne figée inconnue (%)', TG_TABLE_NAME, colonne;
    END IF;
    IF ancienne -> colonne IS DISTINCT FROM nouvelle -> colonne THEN
      RAISE EXCEPTION '% : colonne % figée, modification refusée', TG_TABLE_NAME, colonne;
    END IF;
  END LOOP;
  RETURN NEW;
END $$;
REVOKE EXECUTE ON FUNCTION public.sans_casse_ni_accents(text), public.forme_compacte(text), public.garde_ajout_seul(),
  public.garde_colonnes_figees() FROM PUBLIC;
-- Fuseau d'un territoire (outillage.md:46), lu par jour_de_l_etablissement ; IMMUTABLE : la liste ne lit rien
CREATE OR REPLACE FUNCTION public.fuseau_du_territoire(p_territoire text) RETURNS text
  LANGUAGE sql IMMUTABLE STRICT PARALLEL SAFE AS $$
  SELECT CASE p_territoire
    WHEN 'metropole' THEN 'Europe/Paris' WHEN 'corse' THEN 'Europe/Paris'
    WHEN 'guadeloupe' THEN 'America/Guadeloupe' WHEN 'martinique' THEN 'America/Martinique'
    WHEN 'guyane' THEN 'America/Cayenne' WHEN 'reunion' THEN 'Indian/Reunion' WHEN 'mayotte' THEN 'Indian/Mayotte'
    WHEN 'saint_martin' THEN 'America/Marigot' WHEN 'saint_barthelemy' THEN 'America/St_Barthelemy'
    WHEN 'saint_pierre_et_miquelon' THEN 'America/Miquelon' END $$;
REVOKE EXECUTE ON FUNCTION public.fuseau_du_territoire(text) FROM PUBLIC;
GRANT EXECUTE ON FUNCTION public.fuseau_du_territoire(text) TO piliqi_app;
-- Fonctions du contexte (`commun/securite-de-la-base.md`, « Création des tables ») : la liste fermée des huit réglages en un seul endroit ; une pose
-- de page (p_local faux, hors de toute transaction), une pose dans la transaction d'un geste (p_local vrai), un retrait
-- réglage par réglage ; aucune clause SET : une clause SET sur la fonction n'enlève rien à set_config(…, true)
CREATE OR REPLACE FUNCTION public.poser_le_contexte(p_societe text, p_etablissement text, p_lisibles text, p_ecriture text,
  p_societe_ecriture text, p_liens text, p_clientes text, p_operateur text, p_local boolean) RETURNS void
  LANGUAGE sql VOLATILE SECURITY INVOKER AS $$
  SELECT pg_catalog.set_config('piliqi.societe_id', coalesce(p_societe, ''), p_local),
    pg_catalog.set_config('piliqi.etablissement_id', coalesce(p_etablissement, ''), p_local),
    pg_catalog.set_config('piliqi.etablissements_lisibles', coalesce(p_lisibles, ''), p_local),
    pg_catalog.set_config('piliqi.etablissements_ecriture', coalesce(p_ecriture, ''), p_local),
    pg_catalog.set_config('piliqi.societe_ecriture', coalesce(p_societe_ecriture, ''), p_local),
    pg_catalog.set_config('piliqi.liens_actifs', coalesce(p_liens, ''), p_local),
    pg_catalog.set_config('piliqi.societes_clientes', coalesce(p_clientes, ''), p_local),
    pg_catalog.set_config('piliqi.operateur_id', coalesce(p_operateur, ''), p_local) $$;
CREATE OR REPLACE FUNCTION public.retirer_le_contexte() RETURNS void
  LANGUAGE plpgsql VOLATILE SECURITY INVOKER AS $$
BEGIN
  RESET piliqi.societe_id;
  RESET piliqi.etablissement_id;
  RESET piliqi.etablissements_lisibles;
  RESET piliqi.etablissements_ecriture;
  RESET piliqi.societe_ecriture;
  RESET piliqi.liens_actifs;
  RESET piliqi.societes_clientes;
  RESET piliqi.operateur_id;
END $$;
REVOKE EXECUTE ON FUNCTION public.poser_le_contexte(text, text, text, text, text, text, text, text, boolean),
  public.retirer_le_contexte() FROM PUBLIC;
GRANT EXECUTE ON FUNCTION public.poser_le_contexte(text, text, text, text, text, text, text, text, boolean),
  public.retirer_le_contexte() TO piliqi_app;
GRANT EXECUTE ON FUNCTION public.sans_casse_ni_accents(text), public.forme_compacte(text) TO piliqi_app;
```

## Jour d'un établissement (L03, migration de `etablissements`)

```sql
CREATE OR REPLACE FUNCTION public.jour_de_l_etablissement(p_etablissement bigint, p_instant timestamptz) RETURNS date
  LANGUAGE plpgsql STABLE SECURITY INVOKER SET search_path = pg_catalog, public, pg_temp AS $$
DECLARE
  le_territoire text;
BEGIN
  IF p_instant IS NULL THEN
    RAISE EXCEPTION 'jour_de_l_etablissement : instant absent';
  END IF;
  SELECT e.territoire INTO le_territoire FROM public.etablissements e WHERE e.id = p_etablissement;
  IF NOT FOUND THEN
    RAISE EXCEPTION 'jour_de_l_etablissement : établissement introuvable';
  END IF;
  IF le_territoire IS NULL THEN
    RAISE EXCEPTION 'jour_de_l_etablissement : territoire inconnu';
  END IF;
  RETURN (p_instant AT TIME ZONE public.fuseau_du_territoire(le_territoire))::date;
END $$;
REVOKE EXECUTE ON FUNCTION public.jour_de_l_etablissement(bigint, timestamptz) FROM PUBLIC;
GRANT EXECUTE ON FUNCTION public.jour_de_l_etablissement(bigint, timestamptz) TO piliqi_app;
```

Fuseaux de outillage.md:46. Le jour se calcule dans la base seulement là où une contrainte ou un déclencheur en a besoin ; partout ailleurs, `Calendrier` (section 9, point « fuseau »).

## Gardes nées avec les comptes (L04, migration de `affectations`)

`garde_auteur_de_l_etablissement` (déclencheur `<t>_20_auteur`, aux niveaux que dit `tables-de-la-base.donnees.md`, « Déclencheurs communs ») et `verrouiller_proprietaire_de_la_societe` (comptes-et-equipe.md:103), avec leurs politiques du rôle des migrations. La garde verrouille le compte seul dans sa requête, puis le relit : compte actif (`users.statut`, cahier/2/users.md:24), propriétaire, ou affecté à l'établissement de la ligne ; une ligne sans établissement lui est refusée, l'expert-comptable déclaré aussi, qui n'a aucune affectation (cabinets.md:61) :

```sql
-- garde_auteur_de_l_etablissement (lot de affectations, L04) : déclencheur <t>_20_auteur des tables d'un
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
END $$;
REVOKE EXECUTE ON FUNCTION public.garde_auteur_de_l_etablissement() FROM PUBLIC;
CREATE POLICY users_fn_auteur_lecture ON users FOR SELECT TO piliqi_migrations USING (societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint);
CREATE POLICY users_fn_auteur_verrou ON users FOR UPDATE TO piliqi_migrations USING (societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint) WITH CHECK (false);
CREATE POLICY affectations_fn_auteur_lecture ON affectations FOR SELECT TO piliqi_migrations USING (societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint);
-- forme générale : CREATE TRIGGER <t>_20_auteur BEFORE INSERT OR UPDATE OF auteur_id, etablissement_id ON <t>
--   FOR EACH ROW EXECUTE FUNCTION public.garde_auteur_de_l_etablissement('auteur_id');
-- (ligne d'un établissement d'une table « Société et établissement » : FOR EACH ROW WHEN (NEW.etablissement_id IS NOT NULL))

-- verrouiller_proprietaire_de_la_societe (comptes-et-equipe.md:103, W29) : verrou partagé de la ligne de la société
-- du contexte, puis relecture du propriétaire ; la transmission verrouille la même ligne FOR UPDATE
CREATE OR REPLACE FUNCTION public.verrouiller_proprietaire_de_la_societe(p_compte bigint) RETURNS void
  LANGUAGE plpgsql VOLATILE SECURITY DEFINER SET search_path = pg_catalog, public, pg_temp AS $$
DECLARE
  ctx bigint := NULLIF(current_setting('piliqi.societe_id', true), '')::bigint;
BEGIN
  PERFORM 1 FROM public.societes s WHERE s.id = ctx FOR SHARE OF s;
  IF NOT FOUND THEN
    RAISE EXCEPTION 'verrouiller_proprietaire_de_la_societe : société introuvable';
  END IF;
  IF NOT EXISTS (SELECT 1 FROM public.users u WHERE u.societe_id = ctx AND u.id = p_compte AND u.role_societe = 'proprietaire') THEN
    RAISE EXCEPTION 'verrouiller_proprietaire_de_la_societe : compte non propriétaire';
  END IF;
END $$;
REVOKE EXECUTE ON FUNCTION public.verrouiller_proprietaire_de_la_societe(bigint) FROM PUBLIC;
GRANT EXECUTE ON FUNCTION public.verrouiller_proprietaire_de_la_societe(bigint) TO piliqi_app;
CREATE POLICY societes_fn_proprietaire_lecture ON societes FOR SELECT TO piliqi_migrations USING (id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint);
CREATE POLICY societes_fn_proprietaire_verrou ON societes FOR UPDATE TO piliqi_migrations USING (id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint) WITH CHECK (false);
CREATE POLICY users_fn_proprietaire_lecture ON users FOR SELECT TO piliqi_migrations USING (societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint);
```

## Garde de l'auteur avec l'expert-comptable déclaré (L50, migration de `comptes_expert_comptable`)

`garde_auteur_avec_expert_comptable` : déclencheur `<t>_20_auteur` d'une table « Société et établissement » que l'expert-comptable déclaré écrit (« Charges : voir, ajouter, saisir et valider », comptes-et-equipe.md:58). Posée sur une table dont `etablissement_id` est `NOT NULL`, elle refuse toute ligne (cabinets.md:61 : la garde de L04 y va). Elle verrouille la déclaration, puis le compte, chacun seul dans sa requête, et relit : compte actif ; propriétaire ; expert-comptable de la déclaration en cours (`etat = 'declare'`, son compte dans `comptes_expert_comptable`), pour « Toute la société » ou dans un établissement qu'elle ouvre ; administrateur pour « Toute la société » (comptes-et-equipe.md:57) ; sinon un compte affecté à l'établissement de la ligne :

```sql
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
CREATE POLICY users_fn_auteur_ec_lecture ON users FOR SELECT TO piliqi_migrations USING (societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint);
CREATE POLICY users_fn_auteur_ec_verrou ON users FOR UPDATE TO piliqi_migrations USING (societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint) WITH CHECK (false);
CREATE POLICY affectations_fn_auteur_ec_lecture ON affectations FOR SELECT TO piliqi_migrations USING (societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint);
CREATE POLICY liens_cabinet_fn_auteur_ec_lecture ON liens_cabinet FOR SELECT TO piliqi_migrations
  USING (societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint AND cabinet_id IS NULL);
CREATE POLICY liens_cabinet_fn_auteur_ec_verrou ON liens_cabinet FOR UPDATE TO piliqi_migrations
  USING (societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint AND cabinet_id IS NULL) WITH CHECK (false);
CREATE POLICY comptes_expert_comptable_fn_auteur_ec_lecture ON comptes_expert_comptable FOR SELECT TO piliqi_migrations
  USING (societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint);
CREATE POLICY etablissements_cabinet_fn_auteur_ec_lecture ON etablissements_cabinet FOR SELECT TO piliqi_migrations
  USING (societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint);
-- forme : CREATE TRIGGER <t>_20_auteur BEFORE INSERT OR UPDATE OF auteur_id, etablissement_id, lien_id ON <t>
--   FOR EACH ROW EXECUTE FUNCTION public.garde_auteur_avec_expert_comptable('auteur_id', 'lien_id');
```

## Concurrence

Chaque verrou a ses étapes, que le geste de la partie suit dans cet ordre, et son test du groupe `concurrence` (deux connexions du rôle de PILIQI, `lock_timeout` court : une attente rend `55P03`). Un verrou passe seul dans sa requête, les vérifications après lui ; quand un geste en prend deux, la ligne du lien passe toujours avant celle du compte.

### Vente du propriétaire contre transmission de la propriété

1. La vente, l'encaissement ou l'ouverture de caisse du propriétaire appelle d'abord `verrouiller_proprietaire_de_la_societe(<id du compte>)`, dans sa transaction, avant toute autre lecture.
2. La transmission de la propriété prend `FOR UPDATE` sur la ligne de la société du contexte, puis change les deux rôles.
3. Aucun geste qui a pris le verrou partagé ne demande ensuite `FOR UPDATE` sur la même ligne (section 9, point « deux ventes du propriétaire »).

Concurrence de `verrouiller_proprietaire_de_la_societe` (essai C2) : la transmission attend la vente en cours ; une vente de l'ancien propriétaire attend la transmission en cours, puis reçoit « compte non propriétaire ».

### Geste d'un cabinet contre fin du lien ou suspension du compte

1. Chaque geste d'un compte du cabinet, ou de l'expert-comptable déclaré, chez son client appelle d'abord `verrouiller_lien_du_cabinet(<uuid du lien>, <id du compte>, <case>, <uuid de l'établissement ou nul>, <geste>)`, seul dans sa requête : la fonction verrouille le lien, puis le compte, et relit l'un et l'autre (compte actif).
2. Il pose ensuite, dans sa transaction, le contexte du client par `ContexteDeLaBase::dansLaTransaction` : société cliente, établissements lisibles rendus par la fonction, établissements où écrire ceux du geste, la société où écrire pour une ligne de « Toute la société ».
3. La fin du lien, comme le retrait d'une case, d'un établissement ouvert par le lien, d'un membre de l'équipe du dossier ou le changement de son rôle, et le changement du compte de l'expert-comptable déclaré, prend d'abord `FOR UPDATE` sur la ligne du lien, par la politique de modification de la société cliente ou du cabinet, puis change sa table ; la suspension ou le retrait d'un compte prend d'abord `FOR UPDATE` sur sa ligne `users` : sans ces verrous, le verrou partagé du geste ne protège rien.

Concurrence de `verrouiller_lien_du_cabinet` (essais C1 et C8) : la fin du lien attend le geste en cours ; deux gestes du cabinet passent ensemble ; un geste attend la fin en cours, puis reçoit « lien fini » ; la suspension d'un membre attend son geste en cours ; un geste attend la suspension en cours, puis reçoit « compte suspendu ou retiré ». Chaque retrait de l'étape 3 a le même test en L48 et L49.

### Autres verrous communs

- Auteur (essais C3 et C7) : `garde_auteur_de_l_etablissement` prend `FOR SHARE` sur le compte ; le changement de rôle, la suspension, le retrait, et le retrait ou le changement d'une affectation, prennent d'abord `FOR UPDATE` sur la ligne `users` du compte, et attendent l'écriture en cours ; une écriture attend la suspension en cours, puis reçoit « compte suspendu ou retiré ». Une clé étrangère seule (`FOR KEY SHARE`) ne le retient pas.
- Expert-comptable déclaré (essai C9) : `garde_auteur_avec_expert_comptable` prend `FOR SHARE` sur la déclaration, puis sur le compte ; la fin de la déclaration attend sa charge en cours ; une charge attend la fin en cours, puis reçoit « expert-comptable hors de sa déclaration ».
- Jeton (essai C4) : deux demandes au même jeton ; la seconde attend la première, puis reçoit l'unicité (`23505`) ; sa transaction annulée, elle relit la ligne gagnante dans une nouvelle (section 9, point « `EnregistrerJeton` »).
- Journal (essai C5) : deux inscriptions d'une même chaîne se suivent sur sa ligne de tête (`FOR UPDATE`) ; une autre chaîne n'attend pas.
- Contexte (essai C6) : deux pages de deux sociétés sur la même connexion ; entre elles, aucun contexte, aucune ligne.

## Tests du lot de socle (serveur et base)

L03, L04 et L50 écrivent ces tests dans la CI (`tests/Feature/Base`), sous le rôle de PILIQI, chacun refait de l'essai (`travail/plan-socle/essai-socle.sql`, 247 vérifications, aucune erreur) :

- T00 rôle de PILIQI, fuseau UTC reçu de la base, collation `builtin` ; T01 sans contexte, aucune ligne, et les deux lectures fautives qui plantent.
- T02 et T03 niveau Établissement : lecture d'un seul établissement, écriture refusée ailleurs, modification et suppression hors portée à zéro ligne, établissement où écrire hors des lisibles refusé.
- T04 recherche : égalité sur la colonne générée par l'index B-tree ; « contient » par sa fonction, jamais un autre établissement, rien sous 3 caractères, `%` et `_` tapés cherchés tels quels (échappement par `!`) ; fonctions des extensions sans `EXECUTE` pour `PUBLIC`, la recherche passant encore par l'index.
- T05 niveau Société : unicité sans casse ni accents, auteur d'une autre société refusé par la clé, ouverture de l'éditeur en lecture seule ; T06 jetons dans la société ; T07 niveau Racine ; T08 niveaux Site et Éditeur.
- T09 et T10 niveau Lien et `verrouiller_lien_du_cabinet` : chacun de ses refus, l'expert-comptable déclaré, le contexte du client dans la transaction du geste.
- T11 et T12 contexte : point de sauvegarde, `finally`, `poser_le_contexte` local ou non, `retirer_le_contexte` qui garde fuseau et délais.
- T13 niveau Cabinet ; T14 auteur, figement et rang des déclencheurs ; T15 journal en ajout seul, tête de chaîne, fonction d'effacement qui garde le rang, l'empreinte du contenu et l'empreinte de chaîne ; T16 `verrouiller_proprietaire_de_la_societe`.
- T17 `fuseau_du_territoire` pour les dix territoires et `jour_de_l_etablissement` aux bascules de minuit (métropole en hiver et en été, La Réunion, Guadeloupe, Saint-Pierre-et-Miquelon), refus d'un établissement inconnu ou d'une autre société, d'un territoire nul et d'un instant nul ; plus le test qui compare chaque jour à `Calendrier`.
- T18 clé (etablissement_id, document_id) → (etablissement_id, id) entre deux tables d'un établissement : une ligne de A vers un document de B refusée (`23503`).
- T19 `garde_auteur_avec_expert_comptable`, sur une table « Société et établissement » : l'expert-comptable déclaré accepté pour « Toute la société » et dans un établissement ouvert, refusé sans sa déclaration, sur le lien d'un cabinet, dans un établissement que sa déclaration n'ouvre pas, après la fin de sa déclaration, et dans une table d'un établissement, même contexte ; administrateur d'une sélection accepté pour « Toute la société » et dans son établissement, refusé ailleurs ; vendeur refusé pour « Toute la société » et hors de son établissement ; auteur d'une autre société introuvable ; chaque garde mal posée refusée (la garde de L50 sur une table d'un établissement, celle de L04 sans `WHEN` sur une ligne sans établissement).
- T20 compte suspendu ou retiré : refusé par les deux gardes et par `verrouiller_lien_du_cabinet` (membre du cabinet, expert-comptable déclaré).
- T21 tables techniques de Laravel (annexe 1), sans contexte : chacune lue, écrite, modifiée et vidée par `DELETE` comme Laravel le fait (file, tâche en échec à l'uuid donné en texte, lot sans nom, cache par `ON CONFLICT … DO UPDATE` avec une échéance au-delà de 2038, verrou pris puis rendu, session sans compte puis connectée, sans en-tête `User-Agent`) ; identité écrite, file vide, uuid en double ou mal formé, `failed_at` absent, nombre de tâches négatif, navigateur au-delà de 500 caractères et `TRUNCATE` refusés.
- D01 et D02 déclencheurs face à un rôle qui aurait reçu `UPDATE` et `DELETE` par erreur ; C1 à C9 ci-dessus ; V00 à V14 : le rôle du contrôle, puis chaque requête à zéro ligne, chacune trouvant une faute posée exprès, V01 aussi sur une table sans aucune colonne de portée, V02 sur `USING (true)` sous un autre nom que `<t>_fn_recherche_lecture`, V05 et V11 sur une autre extension créée dans `public`, V08 et V09 sur les formes de `failed_jobs`, `migrations` et `password_reset_tokens` que Laravel crée seul, V01 exceptant ces deux dernières ; aucun contrôle sur `notifications` dans la forme de section 2, « Clés et unicités », V09 sur son `id` en texte ou en `bigint` et sur un `id uuid` d'une autre table.

## Plans lus (EXPLAIN) de l'essai

- Égalité sur la colonne générée, sous la sécurité au niveau des lignes : `Index Scan using documents_essai_etablissement_id_nom_cle_idx`, la politique dans l'`Index Cond`.
- Recherche « contient », lue de l'intérieur de sa fonction (`auto_explain`, `log_nested_statements`) : `Bitmap Index Scan on documents_essai_recherche_trgm_idx`, `Index Cond: ((etablissement_id = '1'::bigint) AND (nom_cle ~~ '%creme%'::text))`.
- La même requête sous la politique du rôle de PILIQI : l'`Index Cond` ne porte que l'établissement, `LIKE` reste un filtre (section 9, point « recherche »).
- Fonctions des extensions sans `EXECUTE` pour `PUBLIC` (script d'installation) : l'index par trigrammes se lit encore.
