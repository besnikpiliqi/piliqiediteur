# `comptes_paiement_en_ligne`

- Partie : [6 · Caisse et ventes](partie-06-caisse-et-ventes.md)
- Niveau : Établissement
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : étude de la partie 23 : le compte de l'établissement chez son prestataire de paiement en ligne, branché par le propriétaire, au SIREN de la société, ses secrets chiffrés ; l'identifiant chez le prestataire unique dans la société seulement ; ne se crée qu'avec l'accord de l'éditeur sur le prestataire (Q23.1, ouverte) (D1, D6, Q23.5 a, M23.41 à M23.43)

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : ComptePaiementEnLigne · BelongsToEtablissement
- État : nouvelle
- Source : `integrations-et-paiement-en-ligne.md`, « Le compte chez le prestataire » ; `cahier/4`, R380 et R385 ; étude de la partie 23 (D1, D6, Q23.5 a, M23.41 à M23.43)
- Rôle : Le compte d'un établissement chez son prestataire de paiement en ligne, ouvert au nom de sa société : l'argent que paient ses clients y va directement, jamais à l'éditeur ; un seul compte non coupé par établissement.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — | unique : désigne le compte dans chaque page et chaque geste, et son adresse propre de notifications (`/notifications/paiement/<uuid>`) |
| `etablissement_id` | bigint | non | — | établissement du compte |
| `societe_id` | bigint | non | — | société de son établissement, que tient la clé (societe_id, etablissement_id) : elle lie chaque compte cité à cette société |
| `prestataire` | varchar(30) | non | — | le prestataire que l'éditeur a accepté (Q23.1), de la liste fermée |
| `identifiant_chez_le_prestataire` | varchar(100) | non | — | identifiant du compte chez le prestataire, montré masqué ; unique dans la société seulement |
| `siren_du_titulaire` | char(9) | oui | — | SIREN du titulaire, lu chez le prestataire ; celui de la société pour un compte branché |
| `titulaire` | varchar(255) | oui | — | dénomination du titulaire, lue chez le prestataire |
| `mode_de_branchement` | varchar(20) | non | — | autorisation (parcours du prestataire) ou cle_restreinte |
| `jeton_d_acces` | text | oui | — | secret : jeton d'accès ou clé aux droits restreints, chiffré ; jamais montré, jamais journalisé ; nul après l'effacement des secrets |
| `secret_des_notifications` | text | oui | — | secret : clé qui vérifie la signature de chaque notification, chiffrée ; nulle après l'effacement des secrets |
| `secret_precedent` | text | oui | — | secret : l'ancien secret des notifications, chiffré, accepté vingt-quatre heures après son changement |
| `secret_precedent_jusqu_au` | timestamptz | oui | — | fin de l'acceptation de l'ancien secret |
| `statut` | varchar(20) | non | 'en_attente' | en_attente, branche, a_reconnecter, en_erreur ou coupe |
| `en_erreur_depuis` | timestamptz | oui | — | première notification refusée ou premier appel en échec constaté par la tâche quotidienne |
| `derniere_notification_le` | timestamptz | oui | — | instant de la dernière notification reçue, écrit au plus une fois par minute |
| `branche_par` | bigint | non | — | propriétaire qui branche le compte |
| `branche_par_nom` | varchar(255) | non | — | nom du compte, figé au moment de l'acte |
| `branche_le` | timestamptz | non | — | instant du branchement |
| `coupe_le` | timestamptz | oui | — | instant de la coupure |
| `coupe_par` | bigint | oui | — | propriétaire qui coupe le compte ; nul pour une coupure d'office |
| `coupe_par_nom` | varchar(255) | oui | — | nom du compte, figé au moment de l'acte |
| `motif_de_coupure` | varchar(20) | oui | — | geste, fermeture ou cession |
| `notifications_lues_jusqu_au` | timestamptz | oui | — | quinze mois après la coupure : les notifications des paiements passés se lisent jusque-là |
| `secrets_effaces_le` | timestamptz | oui | — | instant de l'effacement des secrets, par la fonction unique des effacements |
| `non_verses_nombre` | integer | non | 0 | total : nombre des paiements en ligne reçus pas encore versés |
| `non_verses_centimes` | bigint | non | 0 | total : centimes des paiements en ligne reçus pas encore versés, contestations déduites |
| `created_at` | timestamptz | non | — | instant de l'inscription |
| `updated_at` | timestamptz | oui | — | instant de la dernière modification |

- Unicités : 
  - (uuid)
  - (etablissement_id, id)
  - (societe_id, prestataire, identifiant_chez_le_prestataire)
  - comptes_paiement_en_ligne_un_en_cours : (etablissement_id) où statut <> 'coupe'
- Clés étrangères : 
  - (societe_id, etablissement_id) → etablissements (societe_id, id)
  - (societe_id, branche_par) → users (societe_id, id)
  - (societe_id, coupe_par) → users (societe_id, id)
- Contraintes : 
  - `comptes_paiement_en_ligne_statut_connu` : `statut IN ('en_attente', 'branche', 'a_reconnecter', 'en_erreur', 'coupe')`
  - `comptes_paiement_en_ligne_mode_connu` : `mode_de_branchement IN ('autorisation', 'cle_restreinte')`
  - `comptes_paiement_en_ligne_siren_lisible` : `siren_du_titulaire IS NULL OR siren_du_titulaire ~ '^[0-9]{9}$'`
  - `comptes_paiement_en_ligne_branche_au_siren` : `statut = 'en_attente' OR siren_du_titulaire IS NOT NULL`
  - `comptes_paiement_en_ligne_coupure_complete` : `(statut = 'coupe') = (coupe_le IS NOT NULL) AND (coupe_le IS NULL) = (motif_de_coupure IS NULL) AND (coupe_par IS NOT NULL) = (motif_de_coupure IS NOT DISTINCT FROM 'geste') AND (coupe_par IS NULL) = (coupe_par_nom IS NULL) AND (coupe_le IS NULL) = (notifications_lues_jusqu_au IS NULL)`
  - `comptes_paiement_en_ligne_motif_connu` : `motif_de_coupure IS NULL OR motif_de_coupure IN ('geste', 'fermeture', 'cession')`
  - `comptes_paiement_en_ligne_quinze_mois` : `notifications_lues_jusqu_au IS NULL OR notifications_lues_jusqu_au = coupe_le + interval '15 months'`
  - `comptes_paiement_en_ligne_secrets_presents` : `secrets_effaces_le IS NOT NULL OR (jeton_d_acces IS NOT NULL AND secret_des_notifications IS NOT NULL)`
  - `comptes_paiement_en_ligne_effacement_apres_lecture` : `secrets_effaces_le IS NULL OR (statut = 'coupe' AND secrets_effaces_le >= notifications_lues_jusqu_au AND jeton_d_acces IS NULL AND secret_des_notifications IS NULL AND secret_precedent IS NULL)`
  - `comptes_paiement_en_ligne_secret_precedent_complet` : `(secret_precedent IS NULL) = (secret_precedent_jusqu_au IS NULL)`
  - `comptes_paiement_en_ligne_totaux_positifs` : `non_verses_nombre >= 0`
- Déclencheurs : 
  - `comptes_paiement_en_ligne_sans_suppression_delete`
  - `comptes_paiement_en_ligne_sans_suppression_truncate`
  - `comptes_paiement_en_ligne_champs_figes`
  - `comptes_paiement_en_ligne_coupure_figee`
  - `comptes_paiement_en_ligne_par_le_proprietaire`
  - `comptes_paiement_en_ligne_societe_validee`
- Ce que font ses déclencheurs : 
  - `comptes_paiement_en_ligne_sans_suppression_delete` et `comptes_paiement_en_ligne_sans_suppression_truncate` : refusent toute suppression et tout `TRUNCATE` ; un compte se coupe, jamais ne disparaît.
  - `comptes_paiement_en_ligne_champs_figes` : refuse toute modification de `uuid`, `etablissement_id`, `societe_id`, `prestataire`, `identifiant_chez_le_prestataire`, `mode_de_branchement`, `branche_par`, `branche_par_nom`, `branche_le` et `created_at`.
  - `comptes_paiement_en_ligne_coupure_figee` : une coupure posée ne change plus et le compte ne revit jamais ; seuls l'effacement des secrets et les totaux s'écrivent encore.
  - `comptes_paiement_en_ligne_par_le_proprietaire` : refuse un `branche_par` ou un `coupe_par` qui n'est pas, à cet instant, le propriétaire actif de la société : jamais un administrateur, un membre, un membre d'un cabinet ni un expert-comptable déclaré (Q23.5 a).
  - `comptes_paiement_en_ligne_societe_validee` : refuse un compte branché dans une société non validée, sans régime de TVA choisi, suspendue, résiliée ou révoquée, ou dans un établissement fermé, et un `siren_du_titulaire` d'un compte branché qui n'est pas le SIREN de la société.
- Index : partiel (societe_id) des seuls comptes `a_reconnecter` ou `en_erreur`, pour la carte et le bandeau de « Intégrations » et l'« À faire » du propriétaire ; partiel (notifications_lues_jusqu_au) des comptes coupés dont les secrets ne sont pas effacés, pour la tâche des effacements (`developpement.md`, « Vitesse »).
- L'identifiant chez le prestataire n'est unique que dans la société : un même compte branché par une autre société est refusé par le SIREN comparé, sans aucune recherche dans les autres sociétés (D6).
- `non_verses_nombre` et `non_verses_centimes` s'écrivent dans la transaction de chaque paiement en ligne reçu, de chaque contestation d'un paiement pas encore versé et de chaque versement notifié, jamais recomptés : ils servent la carte « Paiements en ligne pas encore versés » (« Intégrations », banque de la société).
- Brancher, reconnecter, couper et changer le secret portent leur jeton de demande et s'inscrivent au journal d'audit de la société, sans aucun secret (`paiements-et-avoirs.md`, « Demandes répétées »).
- La table ne se crée qu'avec l'accord de l'éditeur sur le prestataire (Q23.1, ouverte).

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'comptes_paiement_en_ligne' where not exists (select 1 from pg_constraint c where c.conrelid = 'comptes_paiement_en_ligne'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Compte cité
select t.id from comptes_paiement_en_ligne t join users u on u.id = t.branche_par where u.societe_id <> t.societe_id or u.role_societe in ('expert_comptable', 'membre_cabinet', 'membre');
-- Compte cité
select t.id from comptes_paiement_en_ligne t join users u on u.id = t.coupe_par where u.societe_id <> t.societe_id or u.role_societe in ('expert_comptable', 'membre_cabinet', 'membre');
-- Établissement dans la société de la ligne
select t.id from comptes_paiement_en_ligne t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
-- Compte branché au SIREN d'une autre entreprise
select t.id from comptes_paiement_en_ligne t join societes s on s.id = t.societe_id where t.statut <> 'en_attente' and t.siren_du_titulaire <> s.siren;
```
