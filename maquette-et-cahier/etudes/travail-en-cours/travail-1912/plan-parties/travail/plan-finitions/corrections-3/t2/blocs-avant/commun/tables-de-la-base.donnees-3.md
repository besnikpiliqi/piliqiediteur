---
paths:
  - "database/**"
---

# Tables de la base · commun · formes proposées et requêtes de la vérification de chaque nuit

Blocs tirés de l'essai du socle par script, sans retouche ; les variables de l'essai y sont remplacées par leurs expressions entières (`tables-de-la-base.donnees.md`).

## Formes proposées aux parties propriétaires

### Verrou du lien (societe/cabinet-comptable, L48)

Corps proposé de `verrouiller_lien_du_cabinet`, avec les colonnes du cahier ; il verrouille le lien, puis le compte, chacun seul dans sa requête, et relit le statut du compte ; ses politiques `_fn_lien_` sont limitées à ce qu'il lit et verrouille (`commun/securite-de-la-base.md`, « Rôles et droits de la base ») :

```sql
-- verrouiller_lien_du_cabinet (societe/cabinet-comptable ; corps de travail/charges-correction-2/essai-charges-2.sql,
-- seules changent les colonnes des squelettes : societes.type_activite, users.role_societe)
CREATE OR REPLACE FUNCTION public.verrouiller_lien_du_cabinet(p_lien uuid, p_compte bigint, p_case text, p_etablissement uuid, p_geste text)
  RETURNS TABLE (lien_id bigint, societe_id bigint, tous_les_etablissements boolean, etablissements text)
  LANGUAGE plpgsql VOLATILE SECURITY DEFINER SET search_path = pg_catalog, public, pg_temp AS $$
#variable_conflict use_column
DECLARE
  ctx bigint := NULLIF(current_setting('piliqi.societe_id', true), '')::bigint;
  l_id bigint; l_societe bigint; l_cabinet bigint; l_etat text; l_tous boolean; le_role text; l_etab bigint;
BEGIN
  IF p_geste IS NULL OR p_geste NOT IN ('lire', 'saisir', 'valider') OR p_compte IS NULL OR p_case IS NULL THEN
    RAISE EXCEPTION 'verrouiller_lien_du_cabinet : geste inconnu';
  END IF;
  -- 1. le verrou, seul dans sa requête
  PERFORM 1 FROM public.liens_cabinet l
   WHERE l.uuid = p_lien AND (l.cabinet_id = ctx OR (l.cabinet_id IS NULL AND l.societe_id = ctx))
   FOR SHARE OF l;
  IF NOT FOUND THEN
    RAISE EXCEPTION 'verrouiller_lien_du_cabinet : lien introuvable';
  END IF;
  -- 2. le verrou partagé du compte (de la société du contexte : le cabinet, ou la société de la déclaration), seul dans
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
  IF l_etat IS DISTINCT FROM (CASE WHEN l_cabinet IS NULL THEN 'declare' ELSE 'actif' END) THEN
    RAISE EXCEPTION 'verrouiller_lien_du_cabinet : lien fini';
  END IF;
  IF l_cabinet IS NOT NULL AND NOT EXISTS (SELECT 1 FROM public.societes s
       WHERE s.id = l_cabinet AND s.type_activite = 'cabinet' AND s.validee_le IS NOT NULL AND s.statut = 'active') THEN
    RAISE EXCEPTION 'verrouiller_lien_du_cabinet : cabinet non vérifié ou non actif';
  END IF;
  IF NOT EXISTS (SELECT 1 FROM public.autorisations_cabinet a WHERE a.societe_id = l_societe AND a.lien_id = l_id AND a.autorisation = p_case) THEN
    RAISE EXCEPTION 'verrouiller_lien_du_cabinet : case non accordée';
  END IF;
  -- établissement visé : ouvert par le lien ; « Toute la société » (p_etablissement nul) l'est toujours
  IF p_etablissement IS NOT NULL THEN
    SELECT e.id INTO l_etab FROM public.etablissements e WHERE e.societe_id = l_societe AND e.uuid = p_etablissement;
    IF NOT FOUND OR NOT (l_tous OR EXISTS (SELECT 1 FROM public.etablissements_cabinet x
         WHERE x.societe_id = l_societe AND x.lien_id = l_id AND x.etablissement_id = l_etab)) THEN
      RAISE EXCEPTION 'verrouiller_lien_du_cabinet : établissement non ouvert';
    END IF;
  END IF;
  IF l_cabinet IS NULL THEN
    -- expert-comptable déclaré : le compte de sa déclaration, qui lit, saisit et valide
    IF NOT EXISTS (SELECT 1 FROM public.comptes_expert_comptable c WHERE c.societe_id = l_societe AND c.lien_id = l_id AND c.user_id = p_compte) THEN
      RAISE EXCEPTION 'verrouiller_lien_du_cabinet : compte non autorisé';
    END IF;
  ELSE
    -- cabinet : rôle du compte dans l'équipe du dossier ; sinon son propriétaire, qui lit
    SELECT q.role INTO le_role FROM public.dossiers_cabinet d
      JOIN public.equipes_dossier q ON q.societe_id = d.societe_id AND q.dossier_id = d.id
     WHERE d.societe_id = l_cabinet AND d.lien_id = l_id AND q.user_id = p_compte;
    IF le_role IS NULL AND EXISTS (SELECT 1 FROM public.users u WHERE u.societe_id = l_cabinet AND u.id = p_compte AND u.role_societe = 'proprietaire') THEN
      le_role := 'proprietaire';
    END IF;
    IF le_role IS NULL
       OR (p_geste = 'valider' AND le_role NOT IN ('signataire', 'chef_de_mission', 'collaborateur_comptable'))
       OR (p_geste = 'saisir' AND le_role NOT IN ('signataire', 'chef_de_mission', 'collaborateur_comptable', 'assistant')) THEN
      RAISE EXCEPTION 'verrouiller_lien_du_cabinet : compte non autorisé';
    END IF;
  END IF;
  RETURN QUERY SELECT l_id, l_societe, l_tous,
    CASE WHEN l_tous
      THEN (SELECT string_agg(e.id::text, ',' ORDER BY e.id) FROM public.etablissements e WHERE e.societe_id = l_societe)
      ELSE (SELECT string_agg(x.etablissement_id::text, ',' ORDER BY x.etablissement_id) FROM public.etablissements_cabinet x
             WHERE x.societe_id = l_societe AND x.lien_id = l_id) END;
END $$;
REVOKE EXECUTE ON FUNCTION public.verrouiller_lien_du_cabinet(uuid, bigint, text, uuid, text) FROM PUBLIC;
GRANT EXECUTE ON FUNCTION public.verrouiller_lien_du_cabinet(uuid, bigint, text, uuid, text) TO piliqi_app;
-- politiques du rôle des migrations limitées à ce que la fonction lit et verrouille (`commun/securite-de-la-base.md`, « Sécurité au niveau des lignes »,
-- `commun/securite-de-la-base.md`, « Rôles et droits de la base »)
CREATE POLICY liens_cabinet_fn_lien_lecture ON liens_cabinet FOR SELECT TO piliqi_migrations
  USING (cabinet_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint OR (cabinet_id IS NULL AND societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint));
CREATE POLICY liens_cabinet_fn_lien_verrou ON liens_cabinet FOR UPDATE TO piliqi_migrations
  USING (cabinet_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint OR (cabinet_id IS NULL AND societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint)) WITH CHECK (false);
CREATE POLICY societes_fn_lien_lecture ON societes FOR SELECT TO piliqi_migrations USING (id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint);
CREATE POLICY autorisations_cabinet_fn_lien_lecture ON autorisations_cabinet FOR SELECT TO piliqi_migrations
  USING (societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint OR (lien_id = ANY (string_to_array(NULLIF(current_setting('piliqi.liens_actifs', true), ''), ',')::bigint[]) AND societe_id = ANY (string_to_array(NULLIF(current_setting('piliqi.societes_clientes', true), ''), ',')::bigint[])));
CREATE POLICY etablissements_cabinet_fn_lien_lecture ON etablissements_cabinet FOR SELECT TO piliqi_migrations
  USING (societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint OR (lien_id = ANY (string_to_array(NULLIF(current_setting('piliqi.liens_actifs', true), ''), ',')::bigint[]) AND societe_id = ANY (string_to_array(NULLIF(current_setting('piliqi.societes_clientes', true), ''), ',')::bigint[])));
CREATE POLICY etablissements_fn_lien_lecture ON etablissements FOR SELECT TO piliqi_migrations
  USING (societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint OR societe_id = ANY (string_to_array(NULLIF(current_setting('piliqi.societes_clientes', true), ''), ',')::bigint[]));
CREATE POLICY comptes_expert_comptable_fn_lien_lecture ON comptes_expert_comptable FOR SELECT TO piliqi_migrations
  USING (societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint);
CREATE POLICY dossiers_cabinet_fn_lien_lecture ON dossiers_cabinet FOR SELECT TO piliqi_migrations USING (societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint);
CREATE POLICY equipes_dossier_fn_lien_lecture ON equipes_dossier FOR SELECT TO piliqi_migrations USING (societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint);
CREATE POLICY users_fn_lien_lecture ON users FOR SELECT TO piliqi_migrations USING (societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint);
CREATE POLICY users_fn_lien_verrou ON users FOR UPDATE TO piliqi_migrations USING (societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint) WITH CHECK (false);
```

### Effacement dans une table en ajout seul (exemple du journal)

La tâche des effacements vide une ligne par sa fonction, sans toucher au rang ni aux empreintes (`commun/securite-de-la-base.md`, « Rôles et droits de la base ») :

```sql
-- Forme d'une fonction d'effacement d'une table en ajout seul (`commun/securite-de-la-base.md`, « Rôles et droits de la base », `commun/securite-de-la-base.md`, « Rôles et droits de la base »,
-- `commun/securite-de-la-base.md`, « Rôles et droits de la base », `commun/securite-de-la-base.md`, « Rôles et droits de la base ») : essai seulement
CREATE OR REPLACE FUNCTION public.effacer_cible_du_journal_audit(p_uuid uuid) RETURNS void
  LANGUAGE plpgsql VOLATILE SECURITY DEFINER SET search_path = pg_catalog, public, pg_temp AS $$
DECLARE
  ctx bigint := NULLIF(current_setting('piliqi.societe_id', true), '')::bigint;
  n bigint;
BEGIN
  UPDATE public.journal_audit j SET cible_sorte = NULL, cible_uuid = NULL WHERE j.societe_id = ctx AND j.uuid = p_uuid;
  GET DIAGNOSTICS n = ROW_COUNT;
  IF n <> 1 THEN
    RAISE EXCEPTION 'effacer_cible_du_journal_audit : entrée introuvable';
  END IF;
END $$;
REVOKE EXECUTE ON FUNCTION public.effacer_cible_du_journal_audit(uuid) FROM PUBLIC;
GRANT EXECUTE ON FUNCTION public.effacer_cible_du_journal_audit(uuid) TO piliqi_app;
CREATE POLICY journal_audit_fn_effacement_lecture ON journal_audit FOR SELECT TO piliqi_migrations USING (societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint);
CREATE POLICY journal_audit_fn_effacement_modification ON journal_audit FOR UPDATE TO piliqi_migrations
  USING (societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint) WITH CHECK (societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint);
```

### Recherche « contient » (exemple d'une table d'un établissement)

```sql
-- Recherche « contient » (section 2, « Index »), forme d'essai : l'établissement du contexte en bigint, l'index
-- par trigrammes dans une sous-requête MATERIALIZED, la limite hors d'elle, des id relus sous la sécurité des lignes
CREATE OR REPLACE FUNCTION public.documents_essai_chercher_par_nom(p_texte text) RETURNS SETOF bigint
  LANGUAGE plpgsql STABLE SECURITY DEFINER SET search_path = pg_catalog, public, pg_temp AS $$
DECLARE
  ctx bigint := NULLIF(current_setting('piliqi.etablissement_id', true), '')::bigint;
  motif text;
BEGIN
  IF ctx IS NULL OR p_texte IS NULL OR char_length(public.sans_casse_ni_accents(p_texte)) < 3 THEN
    RETURN;
  END IF;
  motif := '%' || replace(replace(replace(public.sans_casse_ni_accents(p_texte), '!', '!!'), '%', '!%'), '_', '!_') || '%';
  RETURN QUERY
    WITH trouves AS MATERIALIZED (
      SELECT d.id FROM public.documents_essai d WHERE d.etablissement_id = ctx AND d.nom_cle LIKE motif ESCAPE '!'
    )
    SELECT t.id FROM trouves t ORDER BY t.id DESC LIMIT 50;
END $$;
REVOKE EXECUTE ON FUNCTION public.documents_essai_chercher_par_nom(text) FROM PUBLIC;
GRANT EXECUTE ON FUNCTION public.documents_essai_chercher_par_nom(text) TO piliqi_app;
-- sous une politique qui lit le contexte, LIKE n'est jamais une condition d'index (non étanche) : la politique de la
-- fonction de recherche ne pose aucune condition, la fonction filtre elle-même par l'établissement du contexte
CREATE POLICY documents_essai_fn_recherche_lecture ON documents_essai FOR SELECT TO piliqi_migrations USING (true);
```

## Requêtes de la vérification de chaque nuit

`app:verifier-isolation`, connectée par le rôle du contrôle, lance chaque requête ; chacune rend une ligne de texte par faute, zéro sur une base juste. V01 reçoit de `ReglesDIsolation` la liste des tables Site et Technique (dans l'essai, `taux_du_site`, les six tables techniques de l'annexe 1, `migrations` et `password_reset_tokens`, dont commun/outillage et acces/connexion écrivent la forme : section 9, point « formes de `migrations` et `password_reset_tokens` »), V09 celle des quatre tables à clé texte de section 2, « Clés et unicités » ; V09 laisse à `notifications` seule son `id uuid` (section 2, « Clés et unicités ») et refuse tout autre type à son `id`. L'essai les passe à zéro, avec `notifications` sous la forme de cette règle, puis pose une faute de chaque sorte et vérifie que chacune la trouve.

### V01 : sécurité des lignes activée et forcée, avec des politiques, sur chaque table hors Site et Technique (liste de ReglesDIsolation)

```sql
SELECT c.relname || ' : ' || CASE WHEN NOT c.relrowsecurity THEN 'sécurité des lignes non activée'
  WHEN NOT c.relforcerowsecurity THEN 'sécurité des lignes non forcée' ELSE 'aucune politique' END
FROM pg_class c JOIN pg_namespace n ON n.oid = c.relnamespace
WHERE n.nspname = 'public' AND c.relkind IN ('r', 'p')
  AND c.relname <> ALL (ARRAY['taux_du_site', 'jobs', 'failed_jobs', 'job_batches', 'cache', 'cache_locks', 'sessions',
                              'migrations', 'password_reset_tokens'])
  AND (NOT c.relrowsecurity OR NOT c.relforcerowsecurity OR NOT EXISTS (SELECT 1 FROM pg_policy p WHERE p.polrelid = c.oid))
```

### V02 : forme et nom de chaque politique : FOR, un rôle, permissive, <table>_<commande> ou <table>_fn_<sujet>_<commande>, USING (true) sous <table>_fn_recherche_lecture seule

```sql
SELECT c.relname || '.' || p.polname || ' : ' || f.faute
FROM pg_policy p JOIN pg_class c ON c.oid = p.polrelid JOIN pg_namespace n ON n.oid = c.relnamespace
CROSS JOIN LATERAL (SELECT CASE
  WHEN p.polcmd = '*' THEN 'politique sans FOR'
  WHEN 0 = ANY (p.polroles) THEN 'politique pour PUBLIC'
  WHEN NOT p.polpermissive THEN 'politique restrictive'
  WHEN cardinality(p.polroles) <> 1 THEN 'politique de plusieurs rôles'
  WHEN p.polroles[1]::regrole::text NOT IN ('piliqi_app', 'piliqi_migrations') THEN 'politique d''un autre rôle'
  WHEN p.polroles[1]::regrole::text = 'piliqi_app' AND p.polname <> c.relname || '_' || CASE p.polcmd WHEN 'r' THEN 'lecture'
       WHEN 'a' THEN 'ajout' WHEN 'w' THEN 'modification' WHEN 'd' THEN 'suppression' END THEN 'nom hors du modèle <table>_<commande>'
  WHEN p.polroles[1]::regrole::text = 'piliqi_migrations'
       AND p.polname !~ ('^' || c.relname || '_fn_[a-z0-9_]+_(lecture|verrou|ajout|modification|suppression)$') THEN 'nom hors du modèle <table>_fn_<sujet>_<commande>'
  WHEN p.polroles[1]::regrole::text = 'piliqi_migrations' AND p.polname ~ '_verrou$'
       AND (p.polcmd <> 'w' OR pg_get_expr(p.polwithcheck, p.polrelid) IS DISTINCT FROM 'false') THEN 'verrou sans FOR UPDATE … WITH CHECK (false)'
  WHEN p.polroles[1]::regrole::text = 'piliqi_migrations' AND p.polname ~ '_lecture$' AND p.polcmd <> 'r' THEN 'lecture sans FOR SELECT'
  WHEN p.polroles[1]::regrole::text = 'piliqi_migrations' AND p.polname ~ '_ajout$' AND p.polcmd <> 'a' THEN 'ajout sans FOR INSERT'
  WHEN p.polroles[1]::regrole::text = 'piliqi_migrations' AND p.polname ~ '_modification$' AND p.polcmd <> 'w' THEN 'modification sans FOR UPDATE'
  WHEN p.polroles[1]::regrole::text = 'piliqi_migrations' AND p.polname ~ '_suppression$' AND p.polcmd <> 'd' THEN 'suppression sans FOR DELETE'
  WHEN pg_get_expr(p.polqual, p.polrelid) = 'true' AND p.polname <> c.relname || '_fn_recherche_lecture' THEN 'USING (true) hors de <table>_fn_recherche_lecture'
  WHEN pg_get_expr(p.polwithcheck, p.polrelid) = 'true' THEN 'WITH CHECK (true)'
  END AS faute) f
WHERE n.nspname = 'public' AND f.faute IS NOT NULL
```

### V03 : contexte lu par chaque politique : liste fermée des réglages piliqi.*, current_setting(…, true) sous NULLIF

```sql
SELECT c.relname || '.' || p.polname || ' : ' || x.faute
FROM pg_policy p JOIN pg_class c ON c.oid = p.polrelid JOIN pg_namespace n ON n.oid = c.relnamespace
CROSS JOIN LATERAL (SELECT coalesce(pg_get_expr(p.polqual, p.polrelid), '') || ' ' || coalesce(pg_get_expr(p.polwithcheck, p.polrelid), '') AS e) q
CROSS JOIN LATERAL (
  SELECT 'réglage hors de la liste fermée ou sans second argument true : ' || m[1] AS faute
    FROM regexp_matches(q.e, 'current_setting\(([^)]*)\)', 'g') AS m
   WHERE m[1] !~ '^''piliqi\.(societe_id|societe_ecriture|etablissement_id|etablissements_lisibles|etablissements_ecriture|liens_actifs|societes_clientes|operateur_id)''::text, true$'
  UNION ALL SELECT 'current_setting sans NULLIF' WHERE q.e ~ '(?<!NULLIF\()current_setting\('
) x
WHERE n.nspname = 'public'
```

### V04 : attributs des trois rôles, appartenances et propriétés du rôle de PILIQI

```sql
SELECT r.rolname || ' : attributs refusés' FROM pg_roles r
WHERE (r.rolname = 'piliqi_app' AND (r.rolsuper OR r.rolbypassrls OR r.rolcreaterole OR r.rolcreatedb OR r.rolreplication))
   OR (r.rolname = 'piliqi_migrations' AND (r.rolsuper OR r.rolbypassrls OR r.rolreplication))
   OR (r.rolname = 'piliqi_controle' AND (r.rolsuper OR NOT r.rolbypassrls OR r.rolcreaterole OR r.rolcreatedb OR r.rolreplication))
UNION ALL SELECT 'rôle absent : ' || x.r FROM unnest(ARRAY['piliqi_app', 'piliqi_migrations', 'piliqi_controle']) AS x(r)
  WHERE NOT EXISTS (SELECT 1 FROM pg_roles r WHERE r.rolname = x.r)
UNION ALL SELECT m.member::regrole::text || ' membre de ' || m.roleid::regrole::text FROM pg_auth_members m
  WHERE m.member::regrole::text IN ('piliqi_app', 'piliqi_controle')
UNION ALL SELECT 'piliqi_app propriétaire de ' || c.oid::regclass::text FROM pg_class c WHERE c.relowner = 'piliqi_app'::regrole::oid
UNION ALL SELECT 'piliqi_app propriétaire de ' || p.oid::regprocedure::text FROM pg_proc p WHERE p.proowner = 'piliqi_app'::regrole::oid
UNION ALL SELECT 'piliqi_app propriétaire de la base' FROM pg_database d WHERE d.datname = current_database() AND d.datdba = 'piliqi_app'::regrole::oid
```

### V05 : aucune fonction exécutable par PUBLIC, fonctions des extensions et droits par défaut compris (acldefault)

```sql
SELECT p.oid::regprocedure::text || ' : EXECUTE à PUBLIC' FROM pg_proc p JOIN pg_namespace n ON n.oid = p.pronamespace
WHERE n.nspname = 'public'
  AND EXISTS (SELECT 1 FROM aclexplode(coalesce(p.proacl, acldefault('f', p.proowner))) a WHERE a.grantee = 0 AND a.privilege_type = 'EXECUTE')
UNION ALL
SELECT 'droits par défaut du rôle des migrations : EXECUTE des fonctions à PUBLIC'
WHERE EXISTS (SELECT 1 FROM aclexplode(coalesce((SELECT d.defaclacl FROM pg_default_acl d WHERE d.defaclrole = 'piliqi_migrations'::regrole::oid
  AND d.defaclnamespace = 0 AND d.defaclobjtype = 'f'), acldefault('f', 'piliqi_migrations'::regrole::oid))) a WHERE a.grantee = 0 AND a.privilege_type = 'EXECUTE')
```

### V06 : droits des rôles : PILIQI sans TRUNCATE, REFERENCES, TRIGGER, TEMPORARY, CREATE ni séquence ; le contrôle lit tout et n'écrit rien

```sql
SELECT 'piliqi_app ' || x.droit || ' sur ' || c.relname FROM pg_class c JOIN pg_namespace n ON n.oid = c.relnamespace
CROSS JOIN unnest(ARRAY['TRUNCATE', 'REFERENCES', 'TRIGGER']) AS x(droit)
WHERE n.nspname = 'public' AND c.relkind IN ('r', 'p') AND has_table_privilege('piliqi_app', c.oid, x.droit)
UNION ALL
SELECT 'piliqi_controle ' || x.droit || ' sur ' || c.relname FROM pg_class c JOIN pg_namespace n ON n.oid = c.relnamespace
CROSS JOIN unnest(ARRAY['INSERT', 'UPDATE', 'DELETE', 'TRUNCATE', 'REFERENCES', 'TRIGGER']) AS x(droit)
WHERE n.nspname = 'public' AND c.relkind IN ('r', 'p') AND has_table_privilege('piliqi_controle', c.oid, x.droit)
UNION ALL
SELECT 'piliqi_controle sans SELECT sur ' || c.relname FROM pg_class c JOIN pg_namespace n ON n.oid = c.relnamespace
WHERE n.nspname = 'public' AND c.relkind IN ('r', 'p') AND NOT has_table_privilege('piliqi_controle', c.oid, 'SELECT')
UNION ALL
SELECT 'piliqi_app ' || x.droit || ' sur la séquence ' || c.relname FROM pg_class c JOIN pg_namespace n ON n.oid = c.relnamespace
CROSS JOIN unnest(ARRAY['USAGE', 'UPDATE']) AS x(droit)
WHERE n.nspname = 'public' AND c.relkind = 'S' AND has_sequence_privilege('piliqi_app', c.oid, x.droit)
UNION ALL SELECT 'piliqi_app TEMPORARY sur la base' WHERE has_database_privilege('piliqi_app', current_database(), 'TEMPORARY')
UNION ALL SELECT 'piliqi_app CREATE sur la base' WHERE has_database_privilege('piliqi_app', current_database(), 'CREATE')
UNION ALL SELECT 'piliqi_app CREATE sur le schéma public' WHERE has_schema_privilege('piliqi_app', 'public', 'CREATE')
```

### V07 : chaque clé étrangère : RESTRICT, composée (etablissement_id, …) vers une table d'un établissement, (societe_id, …) vers une autre table d'une société, avec son index

```sql
SELECT c.relname || '.' || con.conname || ' : ' || x.faute
FROM pg_constraint con JOIN pg_class c ON c.oid = con.conrelid JOIN pg_namespace n ON n.oid = c.relnamespace
CROSS JOIN LATERAL (
  SELECT 'ON DELETE autre que RESTRICT' AS faute WHERE con.confdeltype <> 'r'
  UNION ALL SELECT 'vise une table d''une société sans sa colonne societe_id'
   WHERE EXISTS (SELECT 1 FROM pg_attribute a WHERE a.attrelid = con.confrelid AND a.attname = 'societe_id' AND NOT a.attisdropped)
     AND NOT EXISTS (SELECT 1 FROM pg_attribute a WHERE a.attrelid = con.confrelid AND a.attname = 'societe_id' AND a.attnum = ANY (con.confkey))
     AND NOT EXISTS (SELECT 1 FROM pg_attribute a WHERE a.attrelid = con.confrelid AND a.attname = 'etablissement_id' AND a.attnotnull AND NOT a.attisdropped)
     AND NOT (con.confrelid = 'public.users'::regclass
              AND EXISTS (SELECT 1 FROM pg_trigger t WHERE t.tgrelid = con.conrelid AND NOT t.tgisinternal AND t.tgname ~ '^[a-z0-9_]+_[0-9]{2}_auteur'))
  UNION ALL SELECT 'vise une table d''un établissement sans sa colonne etablissement_id'
   WHERE EXISTS (SELECT 1 FROM pg_attribute a WHERE a.attrelid = con.confrelid AND a.attname = 'etablissement_id' AND a.attnotnull AND NOT a.attisdropped)
     AND NOT EXISTS (SELECT 1 FROM pg_attribute a WHERE a.attrelid = con.confrelid AND a.attname = 'etablissement_id' AND a.attnum = ANY (con.confkey))
  UNION ALL SELECT 'sans index qui commence par ses colonnes'
   WHERE NOT EXISTS (SELECT 1 FROM pg_index i WHERE i.indrelid = con.conrelid
       AND (i.indpred IS NULL OR pg_get_expr(i.indpred, i.indrelid) ~ '^\(\w+ IS NOT NULL\)$')
       AND i.indnkeyatts >= cardinality(con.conkey)
       AND (SELECT array_agg(k ORDER BY k) FROM unnest((i.indkey::int2[])[0:cardinality(con.conkey) - 1]) AS k)
         = (SELECT array_agg(k ORDER BY k) FROM unnest(con.conkey) AS k))
) x
WHERE con.contype = 'f' AND n.nspname = 'public'
```

### V08 : instants : timestamptz de précision écrite, sans heure par défaut ; created_at et updated_at NOT NULL ; aucun type refusé

```sql
SELECT c.relname || '.' || a.attname || ' : ' || x.faute
FROM pg_attribute a JOIN pg_class c ON c.oid = a.attrelid JOIN pg_namespace n ON n.oid = c.relnamespace
CROSS JOIN LATERAL (
  SELECT 'instant sans fuseau' AS faute WHERE a.atttypid = 'timestamp'::regtype
  UNION ALL SELECT 'instant sans précision écrite' WHERE a.atttypid = 'timestamptz'::regtype AND a.atttypmod = -1
  UNION ALL SELECT 'heure ou jour par défaut en base' WHERE a.atttypid IN ('timestamptz'::regtype, 'timestamp'::regtype, 'date'::regtype) AND a.atthasdef
  UNION ALL SELECT 'created_at ou updated_at nul' WHERE a.attname IN ('created_at', 'updated_at') AND NOT a.attnotnull
  UNION ALL SELECT 'type refusé' WHERE a.atttypid IN ('numeric'::regtype, 'real'::regtype, 'double precision'::regtype, 'json'::regtype, 'money'::regtype)
) x
WHERE n.nspname = 'public' AND c.relkind IN ('r', 'p') AND a.attnum > 0 AND NOT a.attisdropped
```

### V09 : clé primaire sur id seul, en bigint GENERATED ALWAYS AS IDENTITY (hors les clés texte de Laravel, liste de ReglesDIsolation ; id uuid de notifications seule, section 2, « Clés et unicités »), uuid NOT NULL DEFAULT uuidv7() et dans une unicité

```sql
SELECT c.relname || ' : ' || x.faute FROM pg_class c JOIN pg_namespace n ON n.oid = c.relnamespace
CROSS JOIN LATERAL (
  SELECT 'sans clé primaire' AS faute WHERE NOT EXISTS (SELECT 1 FROM pg_constraint k WHERE k.conrelid = c.oid AND k.contype = 'p')
  UNION ALL SELECT 'clé primaire hors de la seule colonne id'
   WHERE c.relname <> ALL (ARRAY['sessions', 'cache', 'cache_locks', 'job_batches'])
     AND EXISTS (SELECT 1 FROM pg_constraint k WHERE k.conrelid = c.oid AND k.contype = 'p'
                 AND k.conkey IS DISTINCT FROM ARRAY[(SELECT a.attnum FROM pg_attribute a WHERE a.attrelid = c.oid AND a.attname = 'id')]::int2[])
  UNION ALL SELECT 'id hors bigint'
   WHERE c.relname <> ALL (ARRAY['sessions', 'cache', 'cache_locks', 'job_batches', 'notifications'])
     AND EXISTS (SELECT 1 FROM pg_attribute a WHERE a.attrelid = c.oid AND a.attname = 'id' AND NOT a.attisdropped AND a.atttypid <> 'bigint'::regtype)
  UNION ALL SELECT 'id hors uuid'
   WHERE c.relname = 'notifications'
     AND EXISTS (SELECT 1 FROM pg_attribute a WHERE a.attrelid = c.oid AND a.attname = 'id' AND NOT a.attisdropped AND a.atttypid <> 'uuid'::regtype)
  UNION ALL SELECT 'id sans GENERATED ALWAYS AS IDENTITY'
   WHERE EXISTS (SELECT 1 FROM pg_attribute a WHERE a.attrelid = c.oid AND a.attname = 'id' AND NOT a.attisdropped
                 AND a.atttypid IN ('smallint'::regtype, 'integer'::regtype, 'bigint'::regtype) AND a.attidentity <> 'a')
  UNION ALL SELECT 'uuid sans unicité'
   WHERE EXISTS (SELECT 1 FROM pg_attribute a WHERE a.attrelid = c.oid AND a.attname = 'uuid' AND NOT a.attisdropped)
     AND NOT EXISTS (SELECT 1 FROM pg_index i JOIN pg_attribute a ON a.attrelid = i.indrelid AND a.attname = 'uuid'
                     WHERE i.indrelid = c.oid AND i.indisunique AND i.indpred IS NULL AND a.attnum = ANY (i.indkey::int2[]))
  UNION ALL SELECT 'uuid sans NOT NULL DEFAULT uuidv7()'
   WHERE EXISTS (SELECT 1 FROM pg_attribute a LEFT JOIN pg_attrdef d ON d.adrelid = a.attrelid AND d.adnum = a.attnum
                 WHERE a.attrelid = c.oid AND a.attname = 'uuid' AND NOT a.attisdropped
                   AND (NOT a.attnotnull OR a.atttypid <> 'uuid'::regtype OR pg_get_expr(d.adbin, d.adrelid) IS DISTINCT FROM 'uuidv7()'))
) x
WHERE n.nspname = 'public' AND c.relkind IN ('r', 'p')
```

### V10 : noms : contrainte, index, déclencheur et politique commencent par leur table ; déclencheur <table>_<rang>_<sujet>

```sql
SELECT x.sorte || ' ' || x.nom || ' (' || c.relname || ') : nom hors du modèle'
FROM (SELECT 'contrainte' AS sorte, con.conname::text AS nom, con.conrelid AS rel FROM pg_constraint con WHERE con.conrelid <> 0 AND con.contype <> 'n'
      UNION ALL SELECT 'index', ic.relname::text, i.indrelid FROM pg_index i JOIN pg_class ic ON ic.oid = i.indexrelid
      UNION ALL SELECT 'déclencheur', t.tgname::text, t.tgrelid FROM pg_trigger t WHERE NOT t.tgisinternal
      UNION ALL SELECT 'politique', p.polname::text, p.polrelid FROM pg_policy p) x
JOIN pg_class c ON c.oid = x.rel JOIN pg_namespace n ON n.oid = c.relnamespace
WHERE n.nspname = 'public'
  AND (left(x.nom, length(c.relname) + 1) <> c.relname || '_'
       OR (x.sorte = 'déclencheur' AND x.nom !~ ('^' || c.relname || '_[0-9]{2}_[a-z0-9_]+$')))
```

### V11 : fonctions : SECURITY DEFINER avec search_path, déclencheurs exécutables par personne, figement en SECURITY INVOKER, propriétaire (le superutilisateur pour pg_trgm et btree_gin seules)

```sql
SELECT p.oid::regprocedure::text || ' : ' || x.faute FROM pg_proc p JOIN pg_namespace n ON n.oid = p.pronamespace
CROSS JOIN LATERAL (
  SELECT 'SECURITY DEFINER sans search_path' AS faute
   WHERE p.prosecdef AND NOT EXISTS (SELECT 1 FROM unnest(p.proconfig) AS g WHERE g LIKE 'search_path=%')
  UNION ALL SELECT 'fonction de déclencheur exécutable par un rôle'
   WHERE p.prorettype = 'trigger'::regtype
     AND EXISTS (SELECT 1 FROM aclexplode(coalesce(p.proacl, acldefault('f', p.proowner))) a WHERE a.grantee <> p.proowner AND a.privilege_type = 'EXECUTE')
  UNION ALL SELECT 'déclencheur de figement en SECURITY DEFINER' WHERE p.proname IN ('garde_ajout_seul', 'garde_colonnes_figees') AND p.prosecdef
  UNION ALL SELECT 'exécutable par le rôle du contrôle' WHERE has_function_privilege('piliqi_controle', p.oid, 'EXECUTE')
  UNION ALL SELECT 'n''appartient pas au rôle des migrations' WHERE p.proowner <> 'piliqi_migrations'::regrole::oid
     AND NOT (EXISTS (SELECT 1 FROM pg_depend d JOIN pg_extension x ON x.oid = d.refobjid WHERE d.classid = 'pg_proc'::regclass
                      AND d.objid = p.oid AND d.deptype = 'e' AND x.extname IN ('pg_trgm', 'btree_gin'))
              AND EXISTS (SELECT 1 FROM pg_roles r WHERE r.oid = p.proowner AND r.rolsuper))
) x
WHERE n.nspname = 'public'
```

### V12 : chaque droit du rôle de PILIQI sur une table sous sécurité des lignes a sa politique

```sql
SELECT c.relname || ' : droit ' || d.droit || ' sans politique du rôle de PILIQI'
FROM pg_class c JOIN pg_namespace n ON n.oid = c.relnamespace
CROSS JOIN (VALUES ('SELECT', 'r'), ('INSERT', 'a'), ('UPDATE', 'w'), ('DELETE', 'd')) AS d(droit, cmd)
WHERE n.nspname = 'public' AND c.relkind IN ('r', 'p') AND c.relrowsecurity
  AND (CASE WHEN d.droit = 'DELETE' THEN has_table_privilege('piliqi_app', c.oid, d.droit) ELSE has_any_column_privilege('piliqi_app', c.oid, d.droit) END)
  AND NOT EXISTS (SELECT 1 FROM pg_policy p WHERE p.polrelid = c.oid AND p.polcmd = d.cmd AND 'piliqi_app'::regrole::oid = ANY (p.polroles))
```

### V13 : chaque table qui porte etablissement_id le vise par (societe_id, etablissement_id) → etablissements (societe_id, id)

```sql
SELECT c.relname || ' : etablissement_id sans clé (societe_id, etablissement_id)' FROM pg_class c JOIN pg_namespace n ON n.oid = c.relnamespace
WHERE n.nspname = 'public' AND c.relkind IN ('r', 'p')
  AND EXISTS (SELECT 1 FROM pg_attribute a WHERE a.attrelid = c.oid AND a.attname = 'etablissement_id' AND NOT a.attisdropped)
  AND NOT EXISTS (SELECT 1 FROM pg_constraint con WHERE con.conrelid = c.oid AND con.contype = 'f' AND con.confrelid = 'public.etablissements'::regclass
     AND (SELECT array_agg(a.attname::text ORDER BY a.attname) FROM pg_attribute a WHERE a.attrelid = c.oid AND a.attnum = ANY (con.conkey)) = ARRAY['etablissement_id', 'societe_id'])
```

### V14 : colonnes d'auteur de deux sociétés : contraintes <table>_un_auteur et <table>_cabinet_exige ou <table>_client_exige

```sql
SELECT c.relname || ' : ' || x.faute FROM pg_class c JOIN pg_namespace n ON n.oid = c.relnamespace
CROSS JOIN LATERAL (
  SELECT 'contrainte ' || k.nom || ' absente' AS faute
  FROM (VALUES ('auteur_cabinet_id', '_un_auteur'), ('auteur_cabinet_id', '_cabinet_exige'), ('auteur_client_id', '_un_auteur'), ('auteur_client_id', '_client_exige')) AS k(colonne, nom)
  WHERE EXISTS (SELECT 1 FROM pg_attribute a WHERE a.attrelid = c.oid AND a.attname = k.colonne AND NOT a.attisdropped)
    AND NOT EXISTS (SELECT 1 FROM pg_constraint con WHERE con.conrelid = c.oid AND con.contype = 'c' AND con.conname = c.relname || k.nom)
) x
WHERE n.nspname = 'public' AND c.relkind IN ('r', 'p')
```
