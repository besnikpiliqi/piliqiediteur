# `adresses_webhooks`

- Partie : [2 · Vérification de la société et journal d'audit](partie-02-verification-et-audit.md)
- Niveau : Société
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : étude de la partie 22 : l'adresse HTTPS d'un outil qui reçoit, signés, les événements cochés d'une portée, avec son secret et le secret d'avant pendant 24 heures ; la table ne se crée qu'avec l'accord de l'éditeur sur l'API (Q22.1, ouverte) (D5, Q22.2, Q22.4, Q22.7, C22.5, C22.6, M22.35)

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Société · portée `SOCIETE`
- Modèle et scope : AdresseWebhook · BelongsToSociete
- État : nouvelle
- Source : `api-et-webhooks.md`, « Webhooks » ; `cahier/4`, R364 ; étude de la partie 22 (D5, Q22.2 a, Q22.4 a, Q22.7 a, C22.5, C22.6, M22.35)
- Rôle : Une adresse `https://` d'un outil choisi par la société, créée par un compte dans une portée (la société, ou un établissement), qui reçoit les événements cochés que ce compte voit, signés avec son secret.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — | unique : désigne l'adresse dans chaque page et chaque geste |
| `societe_id` | bigint | non | — | société de la ligne |
| `etablissement_id` | bigint | oui | — | établissement de la portée ; vide pour la société |
| `user_id` | bigint | non | — | compte qui crée l'adresse ; ses droits se relisent à chaque envoi |
| `url` | varchar(500) | non | — | adresse `https://` appelée, sans identifiant ni mot de passe |
| `evenements` | jsonb | non | — | références json : aucune ; événements cochés, pris dans la liste fermée de l'API v1 |
| `secret_chiffre` | text | non | — | secret : clé de la signature HMAC-SHA256, 32 octets tirés au hasard, chiffrée ; montrée une seule fois |
| `secret_precedent_chiffre` | text | oui | — | secret : clé d'avant le dernier changement, qui signe aussi jusqu'à `secret_precedent_jusqu_au` |
| `secret_precedent_jusqu_au` | timestamptz | oui | — | 24 heures après le changement du secret |
| `actif` | boolean | non | true |  |
| `desactive_le` | timestamptz | oui | — | instant de la désactivation |
| `desactive_motif` | varchar(30) | oui | — | par_un_compte, echecs_repetes, reponse_410, compte_suspendu_ou_retire, compte_sans_portee, etablissement_ferme_ou_cede, procedure_editeur, societe_revoquee_ou_effacee |
| `desactive_par` | bigint | oui | — | compte qui désactive, pour par_un_compte |
| `echecs_consecutifs` | smallint | non | 0 | essais manqués de suite, remis à zéro par un essai réussi et par « Réactiver » |
| `premier_echec_le` | timestamptz | oui | — | instant du premier de ces essais manqués |
| `created_at` | timestamptz | non | — | instant de la création |
| `updated_at` | timestamptz | oui | — | dernière modification, désactivation, réactivation ou changement du secret |

- Unicités : 
  - (uuid)
  - (societe_id, id)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, etablissement_id) → etablissements (societe_id, id)
  - (societe_id, user_id) → users (societe_id, id)
  - (societe_id, desactive_par) → users (societe_id, id)
- Contraintes : 
  - `adresses_webhooks_url_https` : `url LIKE 'https://%' AND url !~ '^https://[^/?#]*@'`
  - `adresses_webhooks_evenements_liste` : `jsonb_typeof(evenements) = 'array' AND jsonb_array_length(evenements) >= 1 AND evenements <@ '["facture.creee", "facture.emise", "facture.envoyee", "facture.soldee", "avoir.cree", "avoir.emis", "avoir.envoye", "avoir.solde", "paiement.note", "devis.accepte", "achat.valide", "cloture.faite"]'::jsonb`
  - `adresses_webhooks_motif_connu` : `desactive_motif IN ('par_un_compte', 'echecs_repetes', 'reponse_410', 'compte_suspendu_ou_retire', 'compte_sans_portee', 'etablissement_ferme_ou_cede', 'procedure_editeur', 'societe_revoquee_ou_effacee')`
  - `adresses_webhooks_desactivation_complete` : `actif = (desactive_le IS NULL) AND (desactive_le IS NULL) = (desactive_motif IS NULL) AND (desactive_par IS NOT NULL) = (desactive_motif IS NOT DISTINCT FROM 'par_un_compte')`
  - `adresses_webhooks_secret_precedent_complet` : `(secret_precedent_chiffre IS NULL) = (secret_precedent_jusqu_au IS NULL)`
  - `adresses_webhooks_echecs_dates` : `echecs_consecutifs >= 0 AND (echecs_consecutifs = 0) = (premier_echec_le IS NULL)`
- Déclencheurs : 
  - `adresses_webhooks_sans_suppression_delete`
  - `adresses_webhooks_sans_suppression_truncate`
  - `adresses_webhooks_champs_figes`
  - `adresses_webhooks_compte_qui_ouvre_sa_portee`
  - `adresses_webhooks_reactivation_permise`
- Ce que font ses déclencheurs : 
  - `adresses_webhooks_sans_suppression_delete` et `adresses_webhooks_sans_suppression_truncate` : refusent toute suppression et tout `TRUNCATE` ; une adresse se désactive, jamais ne disparaît.
  - `adresses_webhooks_champs_figes` : refuse toute modification de `uuid`, `societe_id`, `etablissement_id`, `user_id` et `created_at`.
  - `adresses_webhooks_compte_qui_ouvre_sa_portee` : à la création, refuse un compte qui n'est pas actif, ou qui n'est ni le propriétaire ni un administrateur qui a cette portée ; jamais un responsable, un vendeur, un observateur, un membre d'un cabinet ni un expert-comptable déclaré (Q22.2 a, C22.6).
  - `adresses_webhooks_reactivation_permise` : refuse de rendre active une adresse d'une société suspendue, résiliée, révoquée ou effacée, d'un établissement fermé, ou dont le compte n'est pas actif ; la réactivation remet `echecs_consecutifs` à zéro.
- Index : (societe_id, etablissement_id, actif), pour les listes de la page « API et webhooks » et l'envoi d'un événement ; partiel (societe_id, etablissement_id) sur les adresses désactivées (`NOT actif`), pour l'« À faire » (`developpement.md`, « Vitesse », « API et webhooks »).
- Une adresse se désactive à une réponse 410, ou à sept essais manqués de suite dont le premier (`premier_echec_le`) date d'au moins 24 heures (C22.5) ; « En pause » ne s'écrit pas : il se lit sur `societes.statut` (`suspendue` ou `resiliee`) (Q22.4 a).
- Aucune unicité sur `url` : une même adresse saisie par deux sociétés fait deux adresses sans lien, avec deux secrets (protocole, point 2).
- La création et le changement du secret portent leur jeton de demande et la double authentification ; chaque création, modification, désactivation, réactivation et changement du secret s'inscrit au journal d'audit de la société (`paiements-et-avoirs.md`, « Demandes répétées »).

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'adresses_webhooks' where not exists (select 1 from pg_constraint c where c.conrelid = 'adresses_webhooks'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Compte cité
select t.id from adresses_webhooks t join users u on u.id = t.user_id where u.societe_id <> t.societe_id or u.role_societe not in ('proprietaire', 'administrateur');
-- Compte cité
select t.id from adresses_webhooks t join users u on u.id = t.desactive_par where u.societe_id <> t.societe_id;
-- Établissement dans la société de la ligne
select t.id from adresses_webhooks t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
-- Adresse active d'un compte qui n'est plus actif
select t.id from adresses_webhooks t join users u on u.id = t.user_id where t.actif and u.statut <> 'actif';
```
