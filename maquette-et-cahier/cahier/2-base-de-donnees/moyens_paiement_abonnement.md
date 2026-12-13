# `moyens_paiement_abonnement`

- Partie : [1 · Socle : sociétés, établissements, comptes](partie-01-socle.md)
- Niveau : Société
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : étude de la partie 24 : le moyen de paiement de l'abonnement, mandat de prélèvement SEPA ou carte enregistrés chez le prestataire d'encaissement de l'éditeur, dont PILIQI ne garde que des références ; jamais un IBAN entier ni un numéro de carte ; ne se crée qu'avec l'accord de l'éditeur sur le prestataire (Q24.4, ouverte) (D4, M24.42)

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Société · portée `SOCIETE`
- Modèle et scope : MoyenPaiementAbonnement · BelongsToSociete
- État : nouvelle
- Source : `abonnements.md`, « Paiement » ; `comptes-et-equipe.md` (gestes réservés au propriétaire) ; `connexion-et-securite.md` ; `cahier/4`, R403 ; étude de la partie 24 (D4, M24.42)
- Rôle : Chaque moyen de paiement de l'abonnement d'une société : sa nature, ses références chez le prestataire et son état ; un seul actif à la fois.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — | unique : désigne le moyen dans la page « Abonnement », chaque geste et le retour de la page du prestataire |
| `societe_id` | bigint | non | — | société du moyen |
| `nature` | varchar(20) | non | — | mandat_sepa ou carte |
| `reference_prestataire` | varchar(100) | oui | — | référence du mandat ou de la carte chez le prestataire, reçue par sa notification signée ; nulle tant que la société n'a pas fini sur sa page |
| `rum` | varchar(35) | oui | — | référence unique du mandat, pour un mandat SEPA |
| `quatre_derniers` | varchar(4) | oui | — | quatre derniers caractères de l'IBAN ou de la carte, seule partie montrée |
| `expiration_mois` | date | oui | — | premier jour du mois d'expiration d'une carte |
| `statut` | varchar(20) | non | 'en_attente' | en_attente, actif, expire, refuse, revoque, caduc ou retire |
| `statut_le` | timestamptz | non | — | instant du dernier changement d'état |
| `ajoute_par` | bigint | non | — | propriétaire qui ouvre la page du prestataire |
| `ajoute_par_nom` | varchar(255) | non | — | nom du compte, figé au moment de l'acte |
| `retire_par` | bigint | oui | — | propriétaire qui retire le moyen |
| `retire_par_nom` | varchar(255) | oui | — | nom du compte, figé au moment de l'acte |
| `conservee_jusqu_au` | date | oui | — | dix ans après la fin de l'exercice de l'éditeur où le moyen cesse de servir |
| `created_at` | timestamptz | non | — | instant de l'inscription |
| `updated_at` | timestamptz | oui | — | instant de la dernière modification |

- Unicités : 
  - (uuid)
  - (societe_id, id)
  - (societe_id, reference_prestataire)
  - moyens_paiement_abonnement_un_actif : (societe_id) où statut = 'actif'
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, ajoute_par) → users (societe_id, id)
  - (societe_id, retire_par) → users (societe_id, id)
- Contraintes : 
  - `moyens_paiement_abonnement_nature_connue` : `nature IN ('mandat_sepa', 'carte')`
  - `moyens_paiement_abonnement_statut_connu` : `statut IN ('en_attente', 'actif', 'expire', 'refuse', 'revoque', 'caduc', 'retire')`
  - `moyens_paiement_abonnement_references_completes` : `statut IN ('en_attente', 'refuse') OR (reference_prestataire IS NOT NULL AND quatre_derniers IS NOT NULL AND (nature = 'mandat_sepa') = (rum IS NOT NULL) AND (nature = 'carte') = (expiration_mois IS NOT NULL))`
  - `moyens_paiement_abonnement_quatre_derniers_lisibles` : `quatre_derniers IS NULL OR quatre_derniers ~ '^[0-9A-Z]{4}$'`
  - `moyens_paiement_abonnement_retrait_complet` : `(statut = 'retire') = (retire_par IS NOT NULL) AND (retire_par IS NULL) = (retire_par_nom IS NULL)`
- Déclencheurs : 
  - `moyens_paiement_abonnement_effacement_apres_expiration_delete`
  - `moyens_paiement_abonnement_effacement_apres_expiration_truncate`
  - `moyens_paiement_abonnement_champs_figes`
  - `moyens_paiement_abonnement_par_le_proprietaire`
- Ce que font ses déclencheurs : 
  - `moyens_paiement_abonnement_effacement_apres_expiration_delete` : laisse effacer un moyen dont `conservee_jusqu_au` est passée, par la fonction unique des effacements, une société à la fois ; refuse toute autre suppression, même après « Effacer maintenant ».
  - `moyens_paiement_abonnement_effacement_apres_expiration_truncate` : refuse tout `TRUNCATE`.
  - `moyens_paiement_abonnement_champs_figes` : refuse toute modification de `uuid`, `societe_id`, `nature`, `ajoute_par`, `ajoute_par_nom` et `created_at`, et des références une fois posées ; un moyen retiré, révoqué, caduc ou expiré ne redevient jamais actif.
  - `moyens_paiement_abonnement_par_le_proprietaire` : refuse un `ajoute_par` ou un `retire_par` qui n'est pas, à cet instant, le propriétaire actif de la société : jamais un administrateur, un membre, un membre d'un cabinet ni un expert-comptable déclaré.
- Index : l'unicité moyens_paiement_abonnement_un_actif sert la page « Abonnement », le bandeau et l'« À faire » (`developpement.md`, « Abonnements »).
- Aucune colonne ne peut tenir un IBAN entier, un numéro de carte, un cryptogramme ni une date de naissance : la société les saisit sur la page du prestataire, jamais dans PILIQI.
- Un nouveau moyen devenu actif passe l'ancien à `retire` dans la même transaction ; ajouter, changer et retirer portent leur jeton de demande, demandent la double authentification, jamais depuis un poste reconnu, envoient l'alerte de sécurité au propriétaire et s'inscrivent au journal d'audit (`abonnements.md`, « Paiement »).
- L'état change à la notification signée du prestataire (mandat révoqué ou caduc, carte expirée ou refusée), gardée réduite dans `echanges_interfaces` (interface `encaissement_editeur`).

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'moyens_paiement_abonnement' where not exists (select 1 from pg_constraint c where c.conrelid = 'moyens_paiement_abonnement'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Compte cité
select t.id from moyens_paiement_abonnement t join users u on u.id = t.ajoute_par where u.societe_id <> t.societe_id or u.role_societe in ('expert_comptable', 'membre_cabinet', 'membre');
-- Compte cité
select t.id from moyens_paiement_abonnement t join users u on u.id = t.retire_par where u.societe_id <> t.societe_id or u.role_societe in ('expert_comptable', 'membre_cabinet', 'membre');
```
