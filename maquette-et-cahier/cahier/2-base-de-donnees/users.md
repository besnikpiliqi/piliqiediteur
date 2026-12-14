# `users`

- Partie : [1 · Socle : sociétés, établissements, comptes](partie-01-socle.md)
- Niveau : Société
- Nom dans le code existant : `users`
- Migration existante : `database/migrations/0001_01_01_000001_create_users_table.php`
- État : à changer
- Ce qui change : le rôle membre_cabinet remplace collaborateur ; cree_par, acces_redonne_par et statut_change_par deviennent des clés composées vers un compte de la même société ; numero_des_sessions ferme toutes les sessions du compte à sa suspension, à son retrait et à chaque accès redonné ; étude de la partie 23 (C23.2) : le lien porte l'uuid public de sa ligne et un secret ; `nouvelle_adresse_jeton_hache` garde l'empreinte SHA-256 du secret, comparée en temps constant, sans unicité dans tout le logiciel ; étude de la partie 26 (Q26.1 a, M26.28) : `theme` garde le thème choisi par le compte, jamais le navigateur ; étude de la partie 1 (Q1.1 a, M1.15) : `password` effacé au retrait, index (societe_id, statut, name)
- Voir aussi : [Revue des tables qui ouvraient les établissements au cabinet et à l'expert-comptable](partie-03-cabinet-et-dossiers.md)

## Description

- Ancien nom : `users`
- Niveau : Société · portée `SOCIETE`
- Modèle et scope : User, sans scope (lu par l'authentification), sa société fixée pour toujours
- État : à changer : le rôle membre_cabinet remplace collaborateur ; cree_par, acces_redonne_par et statut_change_par deviennent des clés composées vers un compte de la même société ; numero_des_sessions ferme toutes les sessions du compte à sa suspension, à son retrait et à chaque accès redonné ; uuid public du lien, empreinte sans unicité (C23.2) ; thème du compte (étude de la partie 26) ; étude de la partie 1 (Q1.1 a, M1.15) : `password` effacé au retrait, index (societe_id, statut, name)

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — | unique |
| `societe_id` | bigint | non | — |  |
| `role_societe` | varchar(20) | non | membre | proprietaire, administrateur, membre (responsable, vendeur ou observateur d'un établissement, d'après son affectation), membre_cabinet (membre d'un cabinet d'expertise comptable) ou expert_comptable (personne de l'expert-comptable que la société déclare) |
| `statut` | varchar(20) | non | actif |  |
| `statut_change_par` | bigint | oui | — |  |
| `statut_decide_par_le_proprietaire` | boolean | non | false |  |
| `name` | varchar(255) | non | — |  |
| `email` | varchar(255) | oui | — |  |
| `email_verified_at` | timestamptz | oui | — |  |
| `password` | varchar(255) | oui | — | secret : mot de passe haché ; effacé au retrait, toujours vide pour un compte retiré (étude de la partie 1, Q1.1 a) |
| `mot_de_passe_est_l_identifiant` | boolean | non | false | vue de l'équipe : dit que le compte a encore son identifiant pour mot de passe ; ne sort qu'au compte lui-même, au propriétaire et, pour un vendeur ou un observateur, au responsable de son établissement, vide pour tout autre compte |
| `code_du_courrier_saisi_le` | timestamptz | oui | — |  |
| `cree_par` | bigint | oui | — |  |
| `premiere_connexion_le` | timestamptz | oui | — |  |
| `derniere_connexion_le` | timestamptz | oui | — |  |
| `cartes_montrees_jusqu_au` | timestamptz | oui | — |  |
| `acces_redonne_le` | timestamptz | oui | — |  |
| `acces_redonne_par` | bigint | oui | — |  |
| `acces_redonne_mode` | varchar(10) | oui | — |  |
| `signaler_le_prochain_mot_de_passe` | boolean | non | false |  |
| `jeton_acces_redonne` | uuid | oui | — | secret : jeton du lien de l'accès redonné |
| `nouvelle_adresse` | varchar(255) | oui | — |  |
| `nouvelle_adresse_jeton_hache` | char(64) | oui | — | secret : empreinte SHA-256 du secret du lien de confirmation de la nouvelle adresse ; comparée en temps constant ; sans unicité (C23.2) |
| `nouvelle_adresse_expire_le` | timestamptz | oui | — |  |
| `remember_token` | varchar(100) | oui | — | secret : jeton de la connexion gardée |
| `numero_des_sessions` | integer | non | 0 | numéro des sessions du compte : chaque session reçoit celui du compte à sa connexion et ne vaut que tant qu'il est le même ; la suspension, le retrait et chaque accès redonné l'augmentent de un, dans la même écriture que le statut ou l'accès, et ferment ainsi aussitôt toutes les sessions du compte, qui ne reviennent pas à sa réactivation ni à sa réintégration (la personne se reconnecte) |
| `theme` | varchar(20) | non | comme_l_appareil | thème choisi par le compte : comme_l_appareil, clair ou sombre ; changé par « Thème clair ou sombre » du menu du compte, sans jeton unique, jamais gardé dans le navigateur (`ecrans.md`, menu du compte) |
| `created_at` | timestamptz | oui | — |  |
| `updated_at` | timestamptz | oui | — |  |

- Unicités :
  - (uuid)
  - (societe_id, id)
  - users_un_proprietaire_par_societe : (societe_id) où role_societe = 'proprietaire'
  - users_adresse_de_connexion : (email) où role_societe = 'proprietaire'
- Clés étrangères :
  - societe_id → societes (id)
  - (societe_id, cree_par) → users (societe_id, id)
  - (societe_id, acces_redonne_par) → users (societe_id, id)
  - (societe_id, statut_change_par) → users (societe_id, id)
- Contraintes :
  - `users_statut_connu` : `statut IN ('actif', 'suspendu', 'retire')`
  - `users_nom_non_vide` : `name ~ '\S'`
  - `users_theme_connu` : `theme IN ('comme_l_appareil', 'clair', 'sombre')`
  - `users_secrets_effaces_au_retrait` : `statut <> 'retire' OR (password IS NULL AND remember_token IS NULL)`
- Déclencheurs :
  - `users_expert_comptable_de_sa_declaration`
  - `users_role_coherent_avec_les_droits`
  - `users_sessions_fermees_sans_retour`
  - `users_administrateur_avec_une_portee`
- Ce que font ses déclencheurs :
  - `users_expert_comptable_de_sa_declaration` : refuse un compte expert_comptable non retiré dont la déclaration (comptes_expert_comptable, puis liens_cabinet) n'est plus en attente, ou qui n'a pas d'adresse, et tout compte qui prend ou quitte le rôle expert_comptable ; un compte encore sans ligne de comptes_expert_comptable passe, cette ligne s'écrivant dans la même transaction (module 14).
  - `users_role_coherent_avec_les_droits` : refuse un rôle hors de la liste ; un compte qui devient proprietaire ou expert_comptable avec une affectation ou une autorisation de société ; un membre_cabinet hors d'une société de type cabinet, et un administrateur, un membre ou un expert_comptable dans une société de type cabinet ; un membre_cabinet qui a une autorisation de société, ou une affectation avec un rôle ou à tous les établissements ; un compte qui devient administrateur avec une affectation avec un rôle, ou membre avec une affectation sans rôle ou une autorisation de société ; un propriétaire dont l'adresse est posée sans date de confirmation ; mot_de_passe_est_l_identifiant vrai pour un proprietaire, un expert_comptable ou un membre_cabinet.
  - `users_sessions_fermees_sans_retour` : refuse toute baisse de numero_des_sessions, et toute modification qui passe le statut à suspendu ou retire, ou qui donne à acces_redonne_le une nouvelle valeur non nulle, sans augmenter numero_des_sessions ; l'effacement de acces_redonne_le, la réactivation et la réintégration ne le demandent pas.
  - `users_administrateur_avec_une_portee` : différé à la fin de la transaction (CONSTRAINT TRIGGER … DEFERRABLE INITIALLY DEFERRED) : refuse un compte inséré ou modifié qui est encore administrateur à la fin de la transaction sans aucune affectation, ni à tous les établissements ni à une sélection ; la création d'un administrateur et le passage d'un membre au rôle d'administrateur écrivent le compte, puis ses affectations, dans la même transaction.
- users_adresse_de_connexion est l'unicité « adresse e-mail de connexion d'un propriétaire » de la liste fermée (RG-BD-06) ; la clôture d'une inscription efface l'adresse de son propriétaire.
- Un expert_comptable n'a ni affectation, ni case d'établissement, ni autorisation de société, et n'ouvre aucun panneau d'établissement (décision du 7 décembre 2026).
- Un membre_cabinet n'a d'affectations, sans rôle, que dans les établissements de son cabinet, avec les autorisations d'établissement que le propriétaire du cabinet lui coche, jamais précochées ; il n'a aucune autorisation de société et n'ouvre jamais son compte avec son identifiant (`cabinets.md`, « Équipe du cabinet »).
- La double authentification d'un compte est dans doubles_authentifications, obligatoire pour tout compte d'un cabinet (module 2).
- numero_des_sessions est le seul moyen de fermer les sessions d'un compte (`comptes-et-equipe.md`, « Suspension et retrait » et « Accès perdu ») : PILIQI le garde dans la session à la connexion et le compare à celui du compte à chaque requête, comme la maquette à chaque appel (`base/session.js`) ; une session dont le numéro n'est plus celui du compte est fermée, et la suspension, le retrait et l'accès redonné effacent aussi remember_token. users_sessions_fermees_sans_retour garantit en base qu'aucune de ces écritures n'oublie de l'augmenter et qu'il ne redescend jamais.

- Aucune unicité sur `nouvelle_adresse_jeton_hache` (C23.2 de l'étude de la partie 23, comme C22.2) : l'uuid public, tiré au hasard, désigne la ligne comme tout uuid (RG-BD-06) ; le secret se compare à son empreinte en temps constant ; un lien inconnu, faux, expiré ou d'une autre société reçoit la même réponse.
- Étude de la partie 1 (Q1.1 a) : le retrait efface, dans la même transaction que le statut, `password` et `remember_token`, la ligne de doubles_authentifications du compte, ses codes_de_secours, ses appareils de confiance et ses sessions ; `email`, l'adresse de contact, reste 5 ans après le retrait (`emails-audit-fichiers.md`, « Compte retiré »). La réintégration suit la création du rôle (`comptes-et-equipe.md`, « Suspension et retrait ») : elle écrit, dans la même écriture que le statut, le mot de passe que pose la création de ce rôle (l'empreinte de l'identifiant, avec mot_de_passe_est_l_identifiant vrai, pour un administrateur ou un membre ; le mot de passe choisi en présence du propriétaire pour un membre_cabinet ; pour un expert_comptable, ce que pose sa création, jusqu'au lien de 7 jours). La récupération de l'accès par l'éditeur ne vise que le propriétaire, qui n'est jamais retiré (`administration-de-l-editeur.md`).
- Index : (societe_id, statut, name), pour la page « Comptes » de la société, par pages, triée par la base (étude de la partie 1, M1.15 ; `developpement.md`, « Vitesse »).

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'users' where not exists (select 1 from pg_constraint c where c.conrelid = 'users'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Compte cité
select t.id from users t join users u on u.id = t.cree_par where u.societe_id <> t.societe_id;
-- Compte cité
select t.id from users t join users u on u.id = t.acces_redonne_par where u.societe_id <> t.societe_id;
-- Compte cité
select t.id from users t join users u on u.id = t.statut_change_par where u.societe_id <> t.societe_id;
```
