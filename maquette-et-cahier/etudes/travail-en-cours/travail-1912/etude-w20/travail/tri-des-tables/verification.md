# Vérification du tri des tables (tri-A, tri-B, tri-C)

Résultat : **7 défauts bloquants**, sur 5 sujets. Le tri n'est pas prêt à montrer à l'éditeur tel quel.

## Ce qui a été contrôlé et tient

- **Inventaire.** Chaque table de `inventaire.tsv` (296 lignes) a une seule sorte, dans un seul fichier : aucune n'est oubliée ni comptée deux fois. L'inventaire contient les 291 tables vivantes de `tables-par-partie.tsv` et les 5 tables « à ajouter » de W31.
- **Départs de W31.** Les 11 départs de W31 sont repris tels quels : 5 retirées et 4 fondues dans tri-C, 2 fondues dans tri-B.
- **Niveaux.** Chaque fusion reste au même niveau, ou au niveau que W31 donne à sa cible.
  - `comptes_expert_comptable` (« Lien ») vers `users` (« Société ») ne mêle pas deux niveaux. Sa fiche dit `BelongsToSociete`, portée `SOCIETE`, avec `user_id` unique : une ligne par compte, dans la même société. La clé (societe_id, lien_id) vers `liens_cabinet` passe sur `users`.
  - `password_reset_tokens` (« Technique ») et `autorisations_affectations` (« Dérivée ») changent d'étiquette, sans mêler deux des niveaux nommés.
- **Clés vers les tables qui partent.** Toute table qui visait une table qui part (colonne `visee_par` de l'inventaire) a une nouvelle cible écrite dans le tri. Seule exception : les référentiels, voir le bloquant 1.
- **Comptes des résumés.** Ils sont justes pour leurs fichiers : A 94, B 99, C 93, soit 286.
- **Tables nommées par les règles.** Une seule manque partout : `commissions_paiement_en_ligne` (bloquant 2). `postes_connus` n'est pas une table : c'est un témoin du navigateur (`app/Domain/Tenancy/Services/PostesConnus.php`).
- **Secrets dans `users`.** La table porte déjà des secrets : mot de passe et jetons de liens. Y ajouter le secret de la double authentification et le lien « Mot de passe oublié » suit la même règle.
- **Règles relues.** Aucune ne contredit les fusions acceptées : paiements-et-avoirs 52-64, charges-et-tva 52-53, territoires 83, 97, 101, 106, 108, 109, 111, achats-et-stock 55, 100, 101, caisse-et-clotures 28, 84. `commissions_mois` et `remboursements_commissions` sont bien des tables de la société (commission-paiement-en-ligne.md:29).

## Défauts bloquants

### 1. Référentiels des autorisations : chacun part dans un autre, aucun ne reste

- tri-A fond `referentiel_autorisations_etablissement` dans `referentiel_autorisations_societe`.
- tri-B fond `referentiel_autorisations_societe`, `referentiel_autorisations_cabinet` et `referentiel_partages_dossier` dans `referentiel_autorisations_etablissement`.
- Les quatre partent. Or les règles lisent un référentiel en base : comptes-et-equipe.md:56, 62, 63 ; cabinet-hors-des-etablissements.md:38 ; tables-de-la-base.md:30.
- **Correction :**
  - dans tri-A, `referentiel_autorisations_etablissement` passe à « garder », renommée `referentiel_autorisations`, clé (espace, cle) ;
  - les trois fusions de tri-B y vont ;
  - un seul nom de colonne, `espace`, comme dans tri-B (tri-A disait `portee`).

### 2. `commissions_paiement_en_ligne` est oubliée

- La règle la nomme comme table de l'établissement : commission-paiement-en-ligne.md:29 ; vitesse-et-tables-de-totaux.md:88, 89, 96. `remboursements_commissions`, ajoutée par tri-B, vise son unicité (societe_id, id).
- tri-B la renvoie au groupe A (question 1), mais tri-A ne l'ajoute pas.
- **Correction :** l'ajouter à tri-A, avec `BelongsToEtablissement`, `societe_id` et les clés de la l. 29.

### 3. `attestations_assurance` n'existe nulle part

- La société dépose ses attestations d'assurance : hebergement-chantiers-location.md:92, 95.
- `attestations_assurance_etablissements`, ajoutée par tri-A, vise cette table par (societe_id, attestation_id). tri-A dit qu'elle « manque aussi (groupe B) », mais tri-B ne l'ajoute pas.
- **Correction :** ajouter `attestations_assurance` à tri-B, au niveau Société, avec l'unicité (societe_id, id).

### 4. `presentations_livre` deviendrait un journal effacé au bout d'un an

- tri-A la garde, mais la renomme `consultations_livre`, effacée un an après chaque ligne.
- Or la règle veut garder le PDF présenté avec son empreinte (livre-de-police-et-occasion.md:23). La table tient `empreinte_pdf`, et aucune autre table ne la garde.
- La liste fermée des effacements n'efface au bout d'un an que les consultations (conservation-et-effacements.md:49).
- **Correction :**
  - garder `presentations_livre` sans la renommer, hors de l'effacement d'un an : rien ne l'efface hors de la liste fermée ;
  - retirer le changement de nom de son « effet » ;
  - ajouter `consultations_livre`, effacée un an après chaque ligne (livre-de-police-et-occasion.md:21).

### 5 à 7. tri-C contredit W31 sur trois tables

Selon la consigne, W31 se reprend tel quel. Or W31 (d) nomme ces trois tables, et tri-C.md dit lui-même aller « plus loin que W31 ».

| Table | Ce que dit W31 (d) | Ce que fait tri-C |
|---|---|---|
| `clotures_exercice_dossier` | devient `clotures_exercice`, l'une des 22 tables qui passent à la société | colonnes d'`exercices` |
| `pieces_jointes_cabinet` | l'une des 6 tables qui passent au niveau du lien | fondue dans `pieces_deposees` |
| `invitations_cabinet_etablissements` | gardée comme outil interne du cabinet | colonne d'`invitations_cabinet` |

**Correction :**
- garder les trois, au niveau et sous le nom que W31 leur donne ;
- retirer de l'« effet » des tables qui les recevaient ce qui vient de ces fusions : `exercices_dossier`, `pieces_deposees`, `invitations_cabinet` ;
- revoir la perte de `piece_deposee_id` sur `messages`, qui tient à la fusion de `pieces_jointes_cabinet` ;
- présenter les trois fusions à l'éditeur comme des propositions : rien du gain possible ne se perd.

## Compte corrigé

| Groupe | Annoncé | Corrigé |
|---|---|---|
| A | 94 | 97 : référentiel gardé, `commissions_paiement_en_ligne`, `consultations_livre` |
| B | 99 | 100 : `attestations_assurance` |
| C | 93 | 96 : les trois tables de W31 |
| Total | 286 | **293**, soit 291 − 11 (W31) − 23 (ce tri) + 36 ajoutées |

## Défauts non bloquants

1. La question de tri-C sur les « désignations de comptes » est déjà tranchée : la règle veut une « table datée de la société » (comptabilite-cloture-banque-et-tresorerie.md:59, 61). L'ajout de `designations_comptes` par tri-B est juste, et la question de tri-C peut partir.
2. Le règlement d'un déposant va dans `paiements`. Or il doit porter l'empreinte chaînée du livre (livre-de-police-et-occasion.md:20). L'« effet » de `mentions_rachat` doit donc citer aussi le règlement, pas seulement la prolongation et la restitution.
3. `liasses_preparees` fondue dans `comptes_annuels` va plus loin que W31, qui ne donnait qu'un « nom proposé ». La question 5 de tri-B le demande déjà : c'est à garder comme question.
4. Le déclencheur `users_expert_comptable_de_sa_declaration` lit `comptes_expert_comptable`. Après la fusion, il doit lire `users.lien_id`, et tri-B ne le dit pas.
5. Les deux tris ne jugent pas les pièces de la même façon :
   - tri-A réunit les pièces de cinq sortes de fiches en une seule table, `pieces_etablissement` ;
   - tri-B garde à part les tables de pièces de la société, parce que « leurs lecteurs diffèrent ».
6. `paiements` reçoit quatre nouvelles sortes. Chaque lecture des encaissements devra filtrer par sorte : TVA de la période, comptage de la caisse (caisse-et-clotures.md:28), totaux. Leur liste se fera au lot qui code ces sortes.
7. `password_reset_tokens` en colonnes de `users` oblige à écrire à la main le dépôt des jetons de Laravel, qui attend sa table. Aucune règle ne change.
8. tri-B dit que `comptes_paiement_en_ligne` est une table de la société (vitesse-et-tables-de-totaux.md:84). L'inventaire la met à l'établissement : il faut corriger son niveau.
9. Le total corrigé (293) dépasse les 280 de W31 augmentés des 5 tables à ajouter (285). Le message à l'éditeur doit expliquer cet écart : les 36 ajouts sont des tables que les règles demandent déjà, et le tri fait partir 23 tables de plus que W31.
