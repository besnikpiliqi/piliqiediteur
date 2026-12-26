---
paths:
  - "database/**"
---

# Tables de la base · commun · lot de socle, verrous et essais

Lot de socle : L03 (cahier/5 § 3.1, « Sociétés, établissements et isolation »), qui crée les premières migrations et `jour_de_l_etablissement` avec `etablissements` ; L04 (« Comptes, rôles et autorisations ») crée les deux fonctions qui lisent `users` et `affectations`, nées avec ces tables (tables-de-la-base.md:191). Chaque signature est celle de `tables-de-la-base.noms.tsv`, tirée de l'essai par script ; une partie la recopie mot pour mot. Les formes prises à d'autres parties et les requêtes de `app:verifier-isolation` sont dans `tables-de-la-base.donnees-3.md`.

## Noms du socle et leur lot

| Nom | Partie | Lot | Avant ce lot |
|---|---|---|---|
| `piliqi_migrations`, `piliqi_app`, `piliqi_controle` | commun/tables-de-la-base | L03 | script d'installation, le même en développement, en CI et en production |
| `ReglesDIsolation` | commun/tables-de-la-base | L03 | repris du code existant, niveaux de tables-de-la-base.md:29 |
| `poser_le_contexte`, `retirer_le_contexte`, `ContexteDeLaBase::dansLaTransaction` | commun/tables-de-la-base | L03 | — |
| `sans_casse_ni_accents`, `forme_compacte` | commun/tables-de-la-base | L03 | `sans_casse_ni_accents` passe de L06 à L03 (point 7) |
| `garde_ajout_seul`, `garde_colonnes_figees` | commun/tables-de-la-base | L03 | — |
| `fuseau_du_territoire`, `jour_de_l_etablissement` | commun/tables-de-la-base | L03 | — |
| `garde_auteur_de_l_etablissement`, `verrouiller_proprietaire_de_la_societe` | commun/tables-de-la-base | L04 | d'ici là, aucune table n'a d'auteur ni de vente |
| `InscrireAuJournal` | commun/emails-audit-et-fichiers | L05 | d'ici là, les gestes de L03 et L04 ne s'inscrivent pas ; L05 les y inscrit, ses tests compris |
| `EnregistrerJeton` | commun/demandes-repetees | L08 | d'ici là, aucun geste de la liste de demandes-repetees.md:14 n'existe |
| `verrouiller_lien_du_cabinet` | societe/cabinet-comptable | L48 | d'ici là, aucun compte d'un cabinet n'agit chez un client ; L49 et L50 la remplacent, même signature |

## Premières migrations (L03)

Le fuseau par défaut (migration existante, L01), les extensions, puis les fonctions qui ne lisent aucune table, chacune par `CREATE OR REPLACE FUNCTION`, née sans droit pour `PUBLIC` :

```sql
-- 0000_00_00_000000 : fuseau par défaut de la base (cahier/2, 0-reglages-et-fonctions-de-la-base.md)
ALTER DATABASE piliqi SET timezone TO 'UTC';  -- la base de l'environnement
-- 0000_00_00_000001 : extensions (tables-de-la-base.md:191), de confiance, créées par le propriétaire de la base
CREATE EXTENSION IF NOT EXISTS pg_trgm;
CREATE EXTENSION IF NOT EXISTS btree_gin;
-- 0000_00_00_000002 : fonctions communes qui ne lisent aucune table (tables-de-la-base.md:191)
CREATE OR REPLACE FUNCTION public.sans_casse_ni_accents(texte text) RETURNS text LANGUAGE sql IMMUTABLE STRICT PARALLEL SAFE AS $$ SELECT replace(replace(replace(replace(replace(replace(replace(replace(replace(replace(replace(replace(replace(replace(replace(lower(regexp_replace(normalize(texte, NFD), '[\u0300-\u036F\u1AB0-\u1AFF\u1DC0-\u1DFF\u20D0-\u20FF\uFE20-\uFE2F]', '', 'g')), 'æ', 'ae'), 'œ', 'oe'), 'ß', 'ss'), 'ø', 'o'), 'đ', 'd'), 'ð', 'd'), 'ħ', 'h'), 'ı', 'i'), 'ł', 'l'), 'ŀ', 'l'), 'ŧ', 't'), 'þ', 'th'), '’', ''''), '‘', ''''), 'ʼ', '''') $$;
CREATE OR REPLACE FUNCTION public.forme_compacte(texte text) RETURNS text LANGUAGE sql IMMUTABLE STRICT PARALLEL SAFE
  AS $$ SELECT upper(regexp_replace(texte, '[^0-9A-Za-z]', '', 'g')) $$;
-- Déclencheur commun des tables en ajout seul : refuse la modification, la suppression et le vidage, sauf au rôle
-- des migrations (fonctions d'effacement, remise à zéro des tests) ; SECURITY INVOKER (tables-de-la-base.md:179)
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
-- nommées, jamais une colonne générée (tables-de-la-base.md:178-180)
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
-- Fonctions du contexte (tables-de-la-base.md:191) : la liste fermée des huit réglages en un seul endroit ; une pose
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

Fuseaux de outillage.md:46. Le jour se calcule dans la base seulement là où une contrainte ou un déclencheur en a besoin ; partout ailleurs, `Calendrier` (point 2).

## Gardes nées avec les comptes (L04, migration de `affectations`)

`garde_auteur_de_l_etablissement` (déclencheur `<t>_20_auteur` de chaque table qui a un auteur d'un établissement) et `verrouiller_proprietaire_de_la_societe` (comptes-et-equipe.md:103), avec leurs politiques du rôle des migrations :

```sql
-- garde_auteur_de_l_etablissement (lot de affectations) : déclencheur commun, colonne de l'auteur en argument ;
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
END $$;
REVOKE EXECUTE ON FUNCTION public.garde_auteur_de_l_etablissement() FROM PUBLIC;
CREATE POLICY users_fn_auteur_lecture ON users FOR SELECT TO piliqi_migrations USING (societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint);
CREATE POLICY users_fn_auteur_verrou ON users FOR UPDATE TO piliqi_migrations USING (societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint) WITH CHECK (false);
CREATE POLICY affectations_fn_auteur_lecture ON affectations FOR SELECT TO piliqi_migrations USING (societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint);
  FOR EACH ROW EXECUTE FUNCTION public.garde_auteur_de_l_etablissement('auteur_id');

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

## Concurrence

Chaque verrou a ses étapes, que le geste de la partie suit dans cet ordre, et son test du groupe `concurrence` (deux connexions du rôle de PILIQI, `lock_timeout` court : une attente rend `55P03`).

### Vente du propriétaire contre transmission de la propriété

1. La vente, l'encaissement ou l'ouverture de caisse du propriétaire appelle d'abord `verrouiller_proprietaire_de_la_societe(<id du compte>)`, dans sa transaction, avant toute autre lecture.
2. La transmission de la propriété prend `FOR UPDATE` sur la ligne de la société du contexte, puis change les deux rôles.
3. Aucun geste qui a pris le verrou partagé ne demande ensuite `FOR UPDATE` sur la même ligne (point 15).

Concurrence de `verrouiller_proprietaire_de_la_societe` (essai C2) : la transmission attend la vente en cours ; une vente de l'ancien propriétaire attend la transmission en cours, puis reçoit « compte non propriétaire ».

### Geste d'un cabinet contre fin du lien

1. Chaque geste d'un compte du cabinet, ou de l'expert-comptable déclaré, chez son client appelle d'abord `verrouiller_lien_du_cabinet(<uuid du lien>, <id du compte>, <case>, <uuid de l'établissement ou nul>, <geste>)`, seul dans sa requête.
2. Il pose ensuite, dans sa transaction, le contexte du client par `ContexteDeLaBase::dansLaTransaction` : société cliente, établissements lisibles rendus par la fonction, établissements où écrire ceux du geste.
3. La fin du lien, comme le retrait d'une case, d'un établissement ouvert par le lien, d'un membre de l'équipe du dossier ou le changement de son rôle, et le changement du compte de l'expert-comptable déclaré, prend d'abord `FOR UPDATE` sur la ligne du lien, par la politique de modification de la société cliente ou du cabinet, puis change sa table : sans ce verrou, le verrou partagé du geste ne protège rien.

Concurrence de `verrouiller_lien_du_cabinet` (essai C1) : la fin du lien attend le geste en cours ; deux gestes du cabinet passent ensemble ; un geste attend la fin en cours, puis reçoit « lien fini ». Chaque retrait de l'étape 3 a le même test en L48 et L49.

### Autres verrous communs

- Auteur (essai C3) : `garde_auteur_de_l_etablissement` prend `FOR SHARE` sur le compte ; le changement de rôle, et le retrait ou le changement d'une affectation, prennent d'abord `FOR UPDATE` sur la ligne `users` du compte, et attendent l'écriture en cours. Une clé étrangère seule (`FOR KEY SHARE`) ne le retient pas.
- Jeton (essai C4) : deux demandes au même jeton ; la seconde attend la première, puis reçoit l'unicité (`23505`) ; sa transaction annulée, elle relit la ligne gagnante dans une nouvelle (point 10).
- Journal (essai C5) : deux inscriptions d'une même chaîne se suivent sur sa ligne de tête (`FOR UPDATE`) ; une autre chaîne n'attend pas.
- Contexte (essai C6) : deux pages de deux sociétés sur la même connexion ; entre elles, aucun contexte, aucune ligne.

## Tests du lot de socle (serveur et base)

L03 et L04 écrivent ces tests dans la CI (`tests/Feature/Base`), sous le rôle de PILIQI, chacun refait de l'essai (`travail/plan-socle/essai-socle.sql`, 162 vérifications, aucune erreur) :

- T00 rôle de PILIQI, fuseau UTC reçu de la base, collation `builtin` ; T01 sans contexte, aucune ligne, et les deux lectures fautives qui plantent.
- T02 et T03 niveau Établissement : lecture d'un seul établissement, écriture refusée ailleurs, modification et suppression hors portée à zéro ligne, établissement où écrire hors des lisibles refusé.
- T04 recherche : égalité sur la colonne générée par l'index B-tree ; « contient » par sa fonction, jamais un autre établissement, rien sous 3 caractères, `%` et `_` tapés cherchés tels quels (échappement par `!`).
- T05 niveau Société : unicité sans casse ni accents, auteur d'une autre société refusé par la clé, ouverture de l'éditeur en lecture seule ; T06 jetons dans la société ; T07 niveau Racine ; T08 niveaux Site et Éditeur.
- T09 et T10 niveau Lien et `verrouiller_lien_du_cabinet` : chacun de ses refus, l'expert-comptable déclaré, le contexte du client dans la transaction du geste.
- T11 et T12 contexte : point de sauvegarde, `finally`, `poser_le_contexte` local ou non, `retirer_le_contexte` qui garde fuseau et délais.
- T13 niveau Cabinet ; T14 auteur, figement et rang des déclencheurs ; T15 journal en ajout seul, tête de chaîne, fonction d'effacement qui garde le rang, l'empreinte du contenu et l'empreinte de chaîne ; T16 `verrouiller_proprietaire_de_la_societe`.
- T18 clé (etablissement_id, document_id) → (etablissement_id, id) entre deux tables d'un établissement : une ligne de A vers un document de B refusée (`23503`).
- T17 `fuseau_du_territoire` pour les dix territoires et `jour_de_l_etablissement` aux bascules de minuit (métropole en hiver et en été, La Réunion, Guadeloupe, Saint-Pierre-et-Miquelon), refus d'un établissement inconnu ou d'une autre société, d'un territoire nul et d'un instant nul ; plus le test qui compare chaque jour à `Calendrier`.
- D01 et D02 déclencheurs face à un rôle qui aurait reçu `UPDATE` et `DELETE` par erreur ; C1 à C6 ci-dessus ; V00 à V14 : le rôle du contrôle, puis chaque requête à zéro ligne, chacune trouvant une faute posée exprès, V01 aussi sur une table sans aucune colonne de portée.

## Plans lus (EXPLAIN) de l'essai

- Égalité sur la colonne générée, sous la sécurité au niveau des lignes : `Index Scan using documents_essai_etablissement_id_nom_cle_idx`, la politique dans l'`Index Cond`.
- Recherche « contient », lue de l'intérieur de sa fonction (`auto_explain`, `log_nested_statements`) : `Bitmap Index Scan on documents_essai_recherche_trgm_idx`, `Index Cond: ((etablissement_id = '1'::bigint) AND (nom_cle ~~ '%creme%'::text))`.
- La même requête sous la politique du rôle de PILIQI : l'`Index Cond` ne porte que l'établissement, `LIKE` reste un filtre (point 3).
- Fonctions des extensions sans `EXECUTE` pour `PUBLIC` : l'index par trigrammes se lit encore (point 4).

## Détail des points ouverts

1. Question : partage du fichier (tables-de-la-base.md:123). Recommandation : `commun/tables-de-la-base` garde « Le plan de chaque table », « Niveaux », « Clés et unicités », « Colonnes et contraintes » et « Index » ; un second commun, `commun/securite-de-la-base`, prend « Sécurité au niveau des lignes », « Rôles et droits de la base », « Déclencheurs », « Création des tables », « Tests de chaque table », « Modèles » et « Tables de l'abonnement », chacun avec ses annexes ; chaque partie suit les deux. Option (a), appliquée en attendant : un seul fichier, au-dessus de la cible.
2. Question : outillage.md:44 réserve le fuseau à `Calendrier` ; tables-de-la-base.md:90 demande un déclencheur pour ce qui dépend du fuseau (date d'un document, journée de caisse). Recommandation : garder `fuseau_du_territoire` (liste de outillage.md:46) et `jour_de_l_etablissement` ; un test compare, pour chaque territoire et chaque bascule, le jour de la base à celui de `Calendrier` ; `now()` de la base ne suit pas l'heure figée de PHP : ces tests passent par faketime (L89). Option (a), appliquée en attendant : ainsi.
3. Question : sous une politique qui lit le contexte, `LIKE` n'est jamais une condition d'index (essai T04), alors que tables-de-la-base.md:106 veut l'index par trigrammes et tables-de-la-base.md:141 des politiques limitées. Recommandation : la seule politique `<t>_fn_recherche_lecture … USING (true)` admise, la fonction filtrant par le contexte en `bigint` ; un contrôle de plus refuse `USING (true)` sous tout autre nom. Les politiques permissives s'additionnent : sur une table qui a cette politique, toute autre fonction du rôle des migrations lit toutes les lignes ; chacune y filtre donc elle-même par le contexte, et la fiche de la table le dit. Option (a), appliquée en attendant : ainsi, contrôle à ajouter avec la première fonction de recherche.
4. Question : les fonctions de `pg_trgm` et `btree_gin` appartiennent au superutilisateur d'amorçage, avec `EXECUTE` à `PUBLIC`, contre tables-de-la-base.md:168 ; le rôle des migrations ne peut pas le retirer. Recommandation : le script d'installation crée les deux extensions et retire `EXECUTE` à `PUBLIC` sur leurs fonctions (essai T04 : la recherche passe encore), la migration gardant `CREATE EXTENSION IF NOT EXISTS` (tables-de-la-base.md:191). Option (a), appliquée en attendant : V05 et V11 exceptent les fonctions d'une extension (118 dans l'essai).
5. Question : cahier/5 § 2.3 garde un seul rôle propriétaire jusqu'à L87, contre les trois rôles de tables-de-la-base.md:156 et tables-de-la-base.md:160. Recommandation : la règle prime ; L03 crée les trois rôles et la CI s'y connecte. Option (a), appliquée en attendant : ainsi.
6. Trou : tables-de-la-base.md:125 ne nomme pas la société où écrire ; l'ouverture de l'éditeur (tables-de-la-base.md:174) et un compte qui n'écrit que dans ses établissements lisent la société sans l'écrire. Recommandation : ajouter le réglage `piliqi.societe_ecriture` à la règle. Option (a), appliquée en attendant : huit réglages.
7. Demande de changement : `sans_casse_ni_accents` naît en L06 (cahier/2/0-reglages-et-fonctions-de-la-base.md:35), contre tables-de-la-base.md:191. Recommandation : sa migration devient une des premières (`0000_00_00_000002`), en L03, `RechercheSansAccents` restant en L06. Option (a), appliquée en attendant : L03.
8. Trou : cahier/5 ne nomme les fonctions communes ni à L03 ni à L04 (tables-de-la-base.md:191). Recommandation : les y ajouter, avec ce tableau. Option (a), appliquée en attendant : ce fichier fait foi.
9. Question : tables-de-la-base.md:39 nomme `type` la colonne de `societes` que vise une table du cabinet ; cahier/2 a `type_activite`. Recommandation : societe/identite fixe le nom ; l'essai suit le cahier. Option (a), appliquée en attendant : `type_activite`.
10. Demande de changement : `EnregistrerJeton` (critique B1) : une seule table `actions_traitees`, niveau Société et établissement, unicité (societe_id, jeton) (tables-de-la-base.md:65), `actions_traitees_de_la_societe` retirée, `resultat_type` et `resultat_id` (cahier/2/actions_traitees.md:26, contre tables-de-la-base.md:58) remplacés par `resultat_uuid`, `user_id` par `auteur_id` et `auteur_cabinet_id` (avec `cabinet_id` et `lien_id`, d'où le paramètre `$lien`). Une ligne du jeton hors de la lecture du contexte (autre établissement, ou « Toute la société » vue d'un panneau, essai T06) reçoit le refus de demandes-repetees.md:36, sans rien révéler ; après `23505`, la relecture se fait dans une nouvelle transaction. Recommandation : commun/demandes-repetees le fixe ainsi. Option (a), appliquée en attendant : forme de l'essai.
11. Demande de changement : `journal_audit` garde `cible_type` et `cible_id` (cahier/2/journal_audit.md:30), contre tables-de-la-base.md:58 et tables-de-la-base.md:94 ; ses chaînes vont par catégorie (cahier/2/tetes_journal_audit.md:31) ; une entrée de l'éditeur ou du système n'a aucun compte : `<t>_un_auteur` y dit « au plus un », `origine` (cahier/2/journal_audit.md:26) expliquant l'absence ; l'empreinte du contenu se garde à part (tables-de-la-base.md:173 ; essai : `empreinte_contenu`). Recommandation : `cible_sorte` et `cible_uuid` ; commun/emails-audit-et-fichiers dit si la catégorie reste dans la chaîne (l'essai : une chaîne par établissement et une pour la société). Option (a), appliquée en attendant : forme de l'essai, catégorie au choix du propriétaire.
12. Demande de changement : `verrouiller_lien_du_cabinet` (critique B8), forme de `tables-de-la-base.donnees-3.md` ; `lien_actif_du_cabinet_pour_les_charges` s'y fond (tables-de-la-base.md:167). Recommandation : societe/cabinet-comptable la fixe en L48, L49 et L50 la remplaçant sans changer sa signature. Option (a), appliquée en attendant : signature de l'essai.
13. Question : `users` est de niveau Société, lisible dans tout panneau de sa société (tables-de-la-base.md:34). Recommandation : les écrans d'un panneau ne lisent les comptes que par leur affectation à l'établissement. Option (a), appliquée en attendant : ainsi, à la fiche de `users` (societe/comptes).
14. Trou : l'essai refuse au rôle de PILIQI l'ajout dans `etablissements` ; tables-de-la-base.md:144 ne fait passer par une fonction que la création d'une société. Recommandation : societe/etablissements crée un établissement par sa fonction de la base. Option (a), appliquée en attendant : ainsi.
15. Question : deux ventes du propriétaire qui tiennent le verrou partagé de la société et demanderaient ensuite `FOR UPDATE` sur elle s'interbloqueraient (comptes-et-equipe.md:103). Recommandation : aucun geste ne change la ligne de la société après le verrou partagé. Option (a), appliquée en attendant : règle de l'étape 3 ci-dessus.
16. Demande de changement : les essais de charges et de factures donnent à `EnregistrerJeton` et `InscrireAuJournal` d'autres signatures que le registre (demandes-repetees.md:35). Recommandation : leur réalignement recopie celles de `tables-de-la-base.noms.tsv`. Option (a), appliquée en attendant : la fusion les dit en conflit.
