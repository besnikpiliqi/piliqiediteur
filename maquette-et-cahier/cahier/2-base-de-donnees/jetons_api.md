# `jetons_api`

- Partie : [1 · Socle : sociétés, établissements, comptes](partie-01-socle.md)
- Niveau : Société
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : étude de la partie 22 : le jeton de l'API v1, d'une société ou d'un seul établissement, au nom du compte qui le crée, son secret gardé par son empreinte, sans aucune unicité dans tout le logiciel ; la table ne se crée qu'avec l'accord de l'éditeur sur l'API (Q22.1, ouverte) (D1, Q22.2, Q22.4, C22.2, C22.6, IL22.1, IL22.3, IL22.5)

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Société · portée `SOCIETE`
- Modèle et scope : JetonApi · BelongsToSociete
- État : nouvelle
- Source : `api-et-webhooks.md`, « Jeton de l'API » ; `cahier/4`, R360 ; étude de la partie 22 (D1, Q22.2 a, Q22.4 a, C22.2, C22.6, M22.34, M22.35)
- Rôle : Un jeton de l'API v1 : il agit au nom du compte qui le crée, dans une seule portée (la société, ou un établissement), avec ses cases (`autorisations_jetons_api`), jamais plus que les droits de ce compte, relus à chaque appel ; il se montre une seule fois, et seule l'empreinte de son secret se garde.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — | unique : uuid public que porte le jeton (`pq1_<uuid>_<secret>`) ; désigne la ligne dans chaque appel, chaque page et chaque geste |
| `societe_id` | bigint | non | — | société de la ligne |
| `etablissement_id` | bigint | oui | — | établissement de la portée ; vide pour un jeton de la société |
| `user_id` | bigint | non | — | compte qui crée le jeton et au nom duquel il agit : le propriétaire ou un administrateur qui a cette portée |
| `nom` | varchar(100) | non | — | nom donné au jeton |
| `prefixe` | varchar(8) | non | — | « pq1_ » et les quatre premiers caractères de l'uuid, montrés pour reconnaître le jeton |
| `empreinte_du_secret` | char(64) | non | — | secret : SHA-256 du secret du jeton, en hexadécimal, comparée en temps constant ; jamais le jeton ; sans unicité (C22.2) |
| `duree_jours` | smallint | non | 90 | 30, 90, 180 ou 365 |
| `expire_le` | timestamptz | non | — | `created_at` plus `duree_jours`, jamais reporté |
| `conditions_lues` | boolean | non | false | case « J'ai lu les conditions d'utilisation de l'API », cochée au premier jeton de la société |
| `derniere_utilisation_le` | timestamptz | oui | — | dernier appel authentifié, écrit au plus une fois par minute |
| `revoque_le` | timestamptz | oui | — | instant de la révocation |
| `revoque_par` | bigint | oui | — | compte qui révoque ; vide pour une révocation d'office |
| `revoque_par_nom` | varchar(255) | oui | — | nom du compte, figé |
| `revoque_motif` | varchar(30) | oui | — | par_un_compte, compte_suspendu_ou_retire, compte_sans_portee, etablissement_ferme_ou_cede, procedure_editeur, societe_revoquee_ou_effacee |
| `created_at` | timestamptz | non | — | instant de la création |
| `updated_at` | timestamptz | oui | — | dernière utilisation notée ou révocation |

- Unicités : 
  - (uuid)
  - (societe_id, id)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, etablissement_id) → etablissements (societe_id, id)
  - (societe_id, user_id) → users (societe_id, id)
  - (societe_id, revoque_par) → users (societe_id, id)
- Contraintes : 
  - `jetons_api_duree_permise` : `duree_jours IN (30, 90, 180, 365) AND expire_le = created_at + make_interval(days => duree_jours)`
  - `jetons_api_prefixe_de_l_uuid` : `prefixe = 'pq1_' || left(uuid::text, 4)`
  - `jetons_api_empreinte_lisible` : `empreinte_du_secret ~ '^[0-9a-f]{64}$'`
  - `jetons_api_motif_connu` : `revoque_motif IN ('par_un_compte', 'compte_suspendu_ou_retire', 'compte_sans_portee', 'etablissement_ferme_ou_cede', 'procedure_editeur', 'societe_revoquee_ou_effacee')`
  - `jetons_api_revocation_complete` : `(revoque_le IS NULL) = (revoque_motif IS NULL) AND (revoque_par IS NOT NULL) = (revoque_motif IS NOT DISTINCT FROM 'par_un_compte') AND (revoque_par IS NULL) = (revoque_par_nom IS NULL)`
- Déclencheurs : 
  - `jetons_api_sans_suppression_delete`
  - `jetons_api_sans_suppression_truncate`
  - `jetons_api_revocation_figee`
  - `jetons_api_champs_figes`
  - `jetons_api_compte_qui_ouvre_sa_portee`
  - `jetons_api_conditions_au_premier_jeton`
- Ce que font ses déclencheurs : 
  - `jetons_api_sans_suppression_delete` et `jetons_api_sans_suppression_truncate` : refusent toute suppression et tout `TRUNCATE` ; un jeton se révoque, jamais ne disparaît.
  - `jetons_api_revocation_figee` : une révocation posée ne change ni ne s'efface plus ; un jeton révoqué ne revit jamais.
  - `jetons_api_champs_figes` : refuse toute modification de `uuid`, `societe_id`, `etablissement_id`, `user_id`, `nom`, `prefixe`, `empreinte_du_secret`, `duree_jours`, `expire_le`, `conditions_lues` et `created_at`.
  - `jetons_api_compte_qui_ouvre_sa_portee` : à la création, refuse un compte qui n'est pas actif, ou qui n'est ni le propriétaire ni un administrateur qui a cette portée (pour un jeton de la société, l'accès à tous les établissements) ; jamais un responsable, un vendeur, un observateur (`membre`), un membre d'un cabinet ni un expert-comptable déclaré (Q22.2 a, C22.6).
  - `jetons_api_conditions_au_premier_jeton` : refuse le premier jeton d'une société dont `conditions_lues` est faux.
- Index : (societe_id, etablissement_id, revoque_le, expire_le), pour les listes de la page « API et webhooks » ; (societe_id, user_id, revoque_le), pour le profil et la fenêtre de suspension d'un compte ; partiel (expire_le) sur les jetons non révoqués (`revoque_le IS NULL`), pour la tâche des échéances (`developpement.md`, « Vitesse », « API et webhooks »).
- Aucune unicité sur l'empreinte (C22.2) : l'uuid public, tiré au hasard, désigne la ligne comme tout uuid (RG-BD-06) ; le secret se compare à son empreinte ; un jeton inconnu, faux, expiré, révoqué ou suspendu reçoit la même réponse, qui ne dit jamais si un jeton existe ailleurs (IL22.1).
- « Suspendu avec la société » ne s'écrit pas sur la ligne : chaque appel lit `societes.statut` (`suspendue` ou `resiliee`), et la levée rend le jeton actif s'il n'a pas expiré (Q22.4 a). La révocation de la société et l'effacement de ses données révoquent ses jetons d'office (`societe_revoquee_ou_effacee`).
- La création (avec l'acceptation des conditions) porte son jeton de demande ; la création, l'acceptation et chaque révocation s'inscrivent au journal d'audit de la société (`paiements-et-avoirs.md`, « Demandes répétées » ; `api-et-webhooks.md`, « Journaux »).

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'jetons_api' where not exists (select 1 from pg_constraint c where c.conrelid = 'jetons_api'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Compte cité
select t.id from jetons_api t join users u on u.id = t.user_id where u.societe_id <> t.societe_id or u.role_societe not in ('proprietaire', 'administrateur');
-- Compte cité
select t.id from jetons_api t join users u on u.id = t.revoque_par where u.societe_id <> t.societe_id;
-- Établissement dans la société de la ligne
select t.id from jetons_api t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
-- Jeton actif d'un compte qui n'est plus actif
select t.id from jetons_api t join users u on u.id = t.user_id where t.revoque_le is null and u.statut <> 'actif';
-- Jeton actif d'une société révoquée ou effacée
select t.id from jetons_api t join societes s on s.id = t.societe_id where t.revoque_le is null and (s.statut = 'revoquee' or s.etat_donnees = 'effacee');
```
