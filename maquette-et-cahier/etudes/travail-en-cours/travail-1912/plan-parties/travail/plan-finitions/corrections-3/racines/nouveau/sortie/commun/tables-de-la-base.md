---
paths:
  - "app/**"
  - "config/database.php"
  - "database/**"
  - "tests/**"
---

# Tables de la base · commun

Règles au commit : `84734c3d`.

Conventions de la base : plan de chaque table, niveaux, clés et unicités, colonnes et contraintes, index. La sécurité de la base (sécurité au niveau des lignes, rôles et droits, déclencheurs, création des tables, tests de chaque table, modèles) suit dans `commun/securite-de-la-base`, qui cite les mêmes annexes. Annexes : `tables-de-la-base.donnees.md` (forme), `tables-de-la-base.donnees-2.md` (fonctions, verrous, essais), `tables-de-la-base.donnees-3.md` (formes proposées, contrôles). Les noms de la base et leurs points ouverts sont tenus ici.

## 1. Boutons

Aucun.

## 2. Règles

<!-- RÈGLES -->

## 3. Écrans

Aucun.

## 4. Données

### Tables de la partie

Aucune.

### Tables d'autres parties

#### Tables lues

Par les fonctions communes seules (annexe 2).

#### Tables écrites

Aucune.

### Noms partagés

- `piliqi_migrations` · rôle · fourni
- `piliqi_app` · rôle · fourni
- `piliqi_controle` · rôle · fourni
- `ReglesDIsolation` · registre · fourni
- `poser_le_contexte` · fonction de la base · fourni
- `retirer_le_contexte` · fonction de la base · fourni
- `ContexteDeLaBase::dansLaTransaction` · action · fourni
- `sans_casse_ni_accents` · fonction de la base · fourni
- `forme_compacte` · fonction de la base · fourni
- `garde_ajout_seul` · fonction de la base · fourni
- `garde_colonnes_figees` · fonction de la base · fourni
- `fuseau_du_territoire` · fonction de la base · fourni
- `jour_de_l_etablissement` · fonction de la base · fourni
- `garde_auteur_de_l_etablissement` · fonction de la base · fourni
- `verrouiller_proprietaire_de_la_societe` · fonction de la base · fourni
- `garde_auteur_avec_expert_comptable` · fonction de la base · fourni
- `EnregistrerJeton` · action · pris à commun/demandes-repetees
- `InscrireAuJournal` · action · pris à commun/emails-audit-et-fichiers
- `verrouiller_lien_du_cabinet` · fonction de la base · pris à societe/cabinet-comptable

### Champs des écrans

Aucun.

## 5. Droits

Aucun geste : commun sans bouton (isolation-et-lectures.md:9999).

## 6. Code repris

Dans l'annexe 2, jamais « Je vends moi-même ici ».

## 7. Tests

Dans les annexes 2 et 3 (inconnu-zz.md:3).

## 8. Lot

Lot de la partie : aucun. Lot de socle : L03 (L04 pour ce qui lit `users`, L50 pour ce qui lit `comptes_expert_comptable`).

### Noms pris et leur lot

- `EnregistrerJeton` · L08 · une seule table.
- `InscrireAuJournal` · L05 · tête verrouillée.
- `verrouiller_lien_du_cabinet` · L48 · L49 et L50 la complètent.

## 9. Points ouverts

1. Question : « fuseau » : outillage.md:44 réserve le fuseau à `Calendrier` ; tables-de-la-base.md:90 confie au déclencheur ce qui en dépend (date d'un document, journée de caisse). Recommandation : garder `fuseau_du_territoire` (liste de outillage.md:46) et `jour_de_l_etablissement`, un test comparant, pour chaque territoire et chaque bascule, le jour de la base à celui de `Calendrier` ; `now()` de la base ne suit pas l'heure figée de PHP : ces tests passent par faketime (L89). Option (a), appliquée en attendant : ainsi.
2. Question : « recherche » : sous une politique qui lit le contexte, `LIKE` n'est jamais une condition d'index (essai T04), alors que tables-de-la-base.md:106 veut l'index par trigrammes et tables-de-la-base.md:141 des politiques limitées. Recommandation : admettre la seule politique `<t>_fn_recherche_lecture … USING (true)`, sa fonction filtrant par le contexte en `bigint` ; V02 refuse `USING (true)` et `WITH CHECK (true)` sous tout autre nom ; la fiche d'une telle table dit que chaque autre fonction du rôle des migrations y filtre elle-même par le contexte, les politiques permissives s'additionnant. Option (a), appliquée en attendant : ainsi, V02 écrit et essayé (faute posée trouvée).
3. Question : « trois rôles » : cahier/5 § 2.3 garde un seul rôle propriétaire jusqu'à L87, contre tables-de-la-base.md:156 et tables-de-la-base.md:160. Recommandation : la règle prime ; L03 crée les trois rôles et la CI s'y connecte. Option (a), appliquée en attendant : ainsi.
4. Trou : « société où écrire » : tables-de-la-base.md:125 ne nomme pas la société où écrire ; l'ouverture de l'éditeur (tables-de-la-base.md:174) et un compte qui n'écrit que dans ses établissements lisent la société sans l'écrire. Recommandation : ajouter le réglage `piliqi.societe_ecriture` à la règle. Option (a), appliquée en attendant : huit réglages.
5. Demande de changement : « `sans_casse_ni_accents` » : elle naît en L06 (cahier/2/0-reglages-et-fonctions-de-la-base.md:35), contre tables-de-la-base.md:191. Recommandation : sa migration devient une des premières (`0000_00_00_000002`), en L03, `RechercheSansAccents` restant en L06. Option (a), appliquée en attendant : L03.
6. Trou : « fonctions communes au cahier/5 » : cahier/5 ne nomme les fonctions communes ni à L03, ni à L04, ni à L50 (tables-de-la-base.md:191). Recommandation : les y ajouter, avec le tableau des noms de l'annexe 2. Option (a), appliquée en attendant : l'annexe 2 fait foi.
7. Question : « `type_activite` » : tables-de-la-base.md:39 nomme `type` la colonne de `societes` que vise une table du cabinet ; cahier/2 a `type_activite`. Recommandation : societe/identite fixe le nom ; l'essai suit le cahier. Option (a), appliquée en attendant : `type_activite`.
8. Demande de changement : « `EnregistrerJeton` » (critique B1) : une seule table `actions_traitees`, niveau Société et établissement, unicité (societe_id, jeton) (tables-de-la-base.md:65), `actions_traitees_de_la_societe` retirée du découpage ; `resultat_type` et `resultat_id` (cahier/2/actions_traitees.md:26, contre tables-de-la-base.md:58) remplacés par `resultat_uuid` ; `user_id` par `auteur_id` et `auteur_cabinet_id`, avec `cabinet_id` et `lien_id` (d'où le paramètre `$lien`) ; une ligne du jeton hors de la lecture du contexte (autre établissement, ou « Toute la société » vue d'un panneau, essai T06) reçoit le refus de demandes-repetees.md:36, sans rien révéler ; après `23505`, la relecture se fait dans une nouvelle transaction. Recommandation : commun/demandes-repetees le fixe ainsi. Option (a), appliquée en attendant : forme de l'essai.
9. Demande de changement : « `journal_audit` » : la table garde `cible_type` et `cible_id` (cahier/2/journal_audit.md:30), contre tables-de-la-base.md:58 et tables-de-la-base.md:94 ; ses chaînes vont par catégorie (cahier/2/tetes_journal_audit.md:31) ; une entrée de l'éditeur ou du système n'a aucun compte, `<t>_un_auteur` y dit donc « au plus un », `origine` (cahier/2/journal_audit.md:26) expliquant l'absence ; l'empreinte du contenu se garde à part (tables-de-la-base.md:173 ; essai : `empreinte_contenu`). Recommandation : `cible_sorte` et `cible_uuid` ; commun/emails-audit-et-fichiers dit si la catégorie reste dans la chaîne (l'essai : une chaîne par établissement et une pour la société). Option (a), appliquée en attendant : forme de l'essai, catégorie au choix du propriétaire.
10. Demande de changement : « verrouiller_lien_du_cabinet » (critique B8) : forme de l'annexe 3, qui verrouille le lien, puis le compte, et relit le statut du compte ; `lien_actif_du_cabinet_pour_les_charges` s'y fond (tables-de-la-base.md:167). Recommandation : societe/cabinet-comptable la fixe en L48, L49 et L50 la remplaçant sans changer sa signature. Option (a), appliquée en attendant : signature de l'essai, au registre.
11. Question : « comptes lisibles d'un panneau » : `users` est de niveau Société, lisible dans tout panneau de sa société (tables-de-la-base.md:34). Recommandation : les écrans d'un panneau ne lisent les comptes que par leur affectation à l'établissement. Option (a), appliquée en attendant : ainsi, à la fiche de `users` (societe/comptes).
12. Trou : « création d'un établissement » : l'essai refuse au rôle de PILIQI l'ajout dans `etablissements` ; tables-de-la-base.md:144 ne fait passer par une fonction que la création d'une société. Recommandation : societe/etablissements crée un établissement par sa fonction de la base. Option (a), appliquée en attendant : ainsi.
13. Question : « deux ventes du propriétaire » : deux ventes du propriétaire qui tiennent le verrou partagé de la société et demanderaient ensuite `FOR UPDATE` sur elle s'interbloqueraient (comptes-et-equipe.md:103). Recommandation : aucun geste ne change la ligne de la société après le verrou partagé. Option (a), appliquée en attendant : étape 3 de l'annexe 2, « Vente du propriétaire contre transmission de la propriété ».
14. Demande de changement : « signatures du registre » : une partie qui prend un nom recopie la signature fixée ; factures garde l'ancienne signature de `garde_auteur_de_l_etablissement`, d'avant la relecture du statut, et `EnregistrerJeton` et `InscrireAuJournal`, encore demandés, gardent au registre la signature de l'annexe 2, que charges et factures recopient, avec la relecture après les contrôles d'une demande neuve (demandes-repetees.md:35). Recommandation : le réalignement de factures recopie la signature de `tables-de-la-base.noms.tsv` ; commun/demandes-repetees et commun/emails-audit-et-fichiers fixent les deux autres telles qu'au registre. Option (a), appliquée en attendant : la fusion dit le conflit de factures.
15. Question : « garde de l'expert-comptable déclaré » : comptes-et-equipe.md:58 donne à l'expert-comptable déclaré « Charges : voir, ajouter, saisir et valider », et cabinets.md:61 refuse ses écritures dans une table d'un établissement du client ; la garde de L04, faute d'affectation, le refuserait partout. Recommandation : une seconde garde, `garde_auteur_avec_expert_comptable` (L50), sur les tables Société et établissement qu'il écrit (charges), la garde de L04 restant aux tables d'un établissement (essais T19, T20, C9). Option (a), appliquée en attendant : ainsi.
16. Trou : « portée du niveau Société et établissement » : tables-de-la-base.md:35 ne nomme pas son modèle, tables-de-la-base.md:34 met `BelongsToSociete` au niveau Société et tables-de-la-base.md:36 `BelongsToEtablissement` au niveau Établissement ; sous `BelongsToSociete`, dans le panneau d'un établissement, la première barrière de Laravel ne filtre pas par l'établissement, seule la sécurité des lignes le fait. Recommandation : `BelongsToSociete` et une portée de plus, qui suit la politique de lecture : dans le panneau d'un établissement, `etablissement_id` égal à l'établissement actif ; dans l'espace de la société, `etablissement_id` nul ou parmi les établissements lisibles. Option (a), appliquée en attendant : ainsi (annexe 1, « Modèles »).
17. Question : « instants et charges des tables techniques » : `tables-de-la-base.md:78` veut des instants `timestamptz` et tables-de-la-base.md:80 des textes à longueur contrainte, alors que tables-de-la-base.md:32 et tables-de-la-base.md:44 gardent les tables de Laravel telles qu'il les écrit, en secondes depuis 1970 et en charges sérialisées de longueur libre ; un `integer` y déborde le 19 janvier 2038. Recommandation : ces secondes en `bigint` borné `>= 0`, `failed_jobs.failed_at` en `timestamptz(0)` sans heure par défaut, les charges sérialisées en `text` sans longueur maximale, chaque autre texte avec sa longueur nommée. Option (a), appliquée en attendant : ainsi (annexe 1, « Tables techniques de Laravel », essai T21).
18. Trou : « formes de `migrations` et `password_reset_tokens` » : tables-de-la-base.md:32 range au niveau Technique les tables du cadre Laravel, et le découpage (`decoupage/autres.json`, « tables_techniques ») donne la forme de `migrations` à commun/outillage et celle de `password_reset_tokens` à acces/connexion ; dans la forme que Laravel crée seul, `migrations.id` est un `serial` sans identité (`migrate:install`, et de nouveau après `migrate:fresh`), contre tables-de-la-base.md:44, et `password_reset_tokens` a sa clé sur `email`, que tables-de-la-base.md:44 ne compte pas parmi les clés texte, et un `created_at` sans fuseau et nul, contre tables-de-la-base.md:78. Recommandation : commun/outillage écrit la forme de `migrations` et la façon de la créer avant que Laravel ne la crée seul ; acces/connexion écrit celle de `password_reset_tokens` : `id bigint GENERATED ALWAYS AS IDENTITY`, `email` dans une unicité, `created_at` en `timestamptz(0) NOT NULL` sans heure par défaut, ses textes à longueur nommée (tables-de-la-base.md:80) ; V01 les excepte (liste Technique de `ReglesDIsolation`), V08 et V09 refusent leur forme de Laravel (essai du socle, section 9). Option (a), appliquée en attendant : ainsi (annexe 3, V01 et V09).
19. Question : « clés primaires de cahier/2 » : tables-de-la-base.md:44 veut pour clé primaire `id bigint GENERATED ALWAYS AS IDENTITY`, hors les quatre clés texte de Laravel, et tables-de-la-base.md:58 ne laisse son `id uuid` qu'à `notifications` ; cahier/2 donne pourtant à 23 tables qui se créent une clé composée, une clé texte ou une clé sur une autre colonne, que V09 refuse (« clé primaire hors de la seule colonne id ») : etablissement/equipe-de-l-etablissement, `autorisations_affectations` et `referentiel_autorisations_etablissement` ; etablissement/les-caisses, `clotures_caisse_personnelles_factures`, `clotures_caisse_personnelles_paiements` et `clotures_caisse_personnelles_rachats` ; etablissement/caisse-securisee, `traces_evenements` ; societe/comptes, `autorisations_societe` et `referentiel_autorisations_societe` ; societe/cabinet-comptable, `autorisations_cabinet`, `etablissements_cabinet`, `partages_dossier`, `referentiel_autorisations_cabinet` et `referentiel_partages_dossier` ; societe/grand-livre-et-balance, `pcg_comptes` ; societe/parametres-fiscaux, `taux_tva_territoires` ; cabinet/conseil-et-is, `cases_formulaires`, `correspondances_liasse` et `formulaires_fiscaux` ; commun/emails-audit-et-fichiers, `traces_audit` ; commun/veille-et-mises-a-jour, `versions_des_regles` ; editeur/attestations, `modeles_attestation_editeur` ; editeur/journal-de-l-editeur, `tetes_journal_editeur` ; site-public/sous-traitance, `sous_traitants_ulterieurs` (`conventions_collectives` et `parametres_paie`, retirées du découpage, ne se créent pas). Recommandation : la règle prime ; chaque partie propriétaire donne à sa table `id bigint GENERATED ALWAYS AS IDENTITY` pour clé primaire et fait de la clé du cahier une unicité nommée, précédée de `societe_id` ou `etablissement_id` pour une table d'une société ou d'un établissement (tables-de-la-base.md:59). Option (a), appliquée en attendant : ainsi ; l'essai du socle le fait déjà pour `autorisations_cabinet` et `etablissements_cabinet`.
20. Question : « `sessions_editeur` » : cahier/2 range au niveau Technique (tables-de-la-base.md:32) `sessions_editeur`, la table des sessions que Laravel écrit pour la garde `editeur` (editeur/connexion, L84), avec l'`id` texte que Laravel donne et relit, qui ne peut pas devenir un `bigint` ; tables-de-la-base.md:44 ne la compte pas parmi les clés texte, et V09 la refuserait (« id hors bigint »). Recommandation : l'ajouter à `sessions`, `cache`, `cache_locks` et `job_batches` dans tables-de-la-base.md:44 ; le découpage l'ajoute alors aux `tables_techniques`, et editeur/connexion l'inscrit dans `ReglesDIsolation` parmi les tables Technique, que V01 reçoit, et parmi les clés texte, que V09 reçoit. Option (a), appliquée en attendant : editeur/connexion écrit sa fiche sous la forme de `sessions` (annexe 1) et renvoie à ce point ; V01, V09, l'essai du socle et l'annexe 3 restent tels quels : la table ne naît qu'en L84, et la réponse est attendue avant ce lot.
