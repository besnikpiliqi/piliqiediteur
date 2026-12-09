# `frais_approche_achat`

- Partie : [7 · Achats et stock](partie-07-achats-et-stock.md)
- Niveau : Établissement
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : G6 (`achats-et-stock.md`, « Achats hors de France », frais d'approche : la facture d'un transporteur ou d'un transitaire rattachée à la facture des marchandises est un achat de l'établissement, dont le HT va au coût du stock)

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : FraisApprocheAchat · BelongsToEtablissement
- État : nouvelle
- Source : G6 (`achats-et-stock.md`, « Achats hors de France », frais d'approche : la facture d'un transporteur ou d'un transitaire rattachée à la facture des marchandises est un achat de l'établissement, dont le HT va au coût du stock)
- Rôle : La facture de transport ou de douane d'un transporteur ou d'un transitaire, rattachée à la facture d'achat des marchandises de l'établissement : sa TVA se déduit comme celle d'un achat, et son HT entre dans le coût du stock des lignes de cet achat, réparti selon leur valeur ; elle n'est jamais saisie aussi en charge.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `etablissement_id` | bigint | non | — | établissement de l'achat |
| `societe_id` | bigint | non | — | société de son établissement, que tient la clé (societe_id, etablissement_id) : elle lie le fournisseur et chaque compte cité à cette société |
| `facture_achat_id` | bigint | non | — | la facture d'achat des marchandises, de cet établissement, à laquelle les frais se rattachent |
| `fournisseur_id` | bigint | non | — | le transporteur ou le transitaire, fournisseur de la société |
| `numero_piece` | varchar(60) | non | — | numéro de la facture de frais, tel que le fournisseur l'écrit |
| `date_piece` | date | non | — | date de la facture de frais : le mois de sa TVA déductible |
| `montant_ht` | bigint | non | — | centimes ; HT de la facture de frais, qui va au coût du stock de l'achat, réparti entre ses lignes selon leur valeur, par cumul, au centime |
| `montant_tva` | bigint | non | 0 | centimes ; TVA écrite sur la facture de frais, déductible comme celle d'un achat |
| `rattache_par` | bigint | oui | — | compte qui rattache les frais |
| `rattache_par_nom` | varchar(255) | oui | — |  |
| `created_at` | timestamptz | non | — | instant du rattachement |

- Unicités : 
  - (etablissement_id, fournisseur_id, numero_piece)
  - (etablissement_id, id)
- Clés étrangères : 
  - (societe_id, etablissement_id) → etablissements (societe_id, id)
  - (societe_id, rattache_par) → users (societe_id, id)
  - (etablissement_id, facture_achat_id) → factures_achat (etablissement_id, id)
  - (societe_id, fournisseur_id) → fournisseurs (societe_id, id)
- Contraintes : 
  - `frais_approche_achat_montants_positifs` : `montant_ht >= 0 AND montant_tva >= 0`
  - `frais_approche_achat_numero_ecrit` : `numero_piece ~ '\S'`
- Déclencheurs : 
  - `frais_approche_achat_ajout_seul_delete`
  - `frais_approche_achat_ajout_seul_truncate`
  - `frais_approche_achat_ajout_seul_update`
  - `frais_approche_achat_auteur_de_l_etablissement`
- Ce que font ses déclencheurs :
  - `frais_approche_achat_auteur_de_l_etablissement` : refuse un auteur qui n'est pas un compte de la société de l'établissement, ou qui est un collaborateur d'un cabinet ou un expert-comptable déclaré (décision du 7 décembre 2026, comme `factures_achat_auteur_de_l_etablissement`).
- Une même facture de frais ne se rattache qu'une fois dans l'établissement (unicité du fournisseur et du numéro) ; la correction du coût qu'elle porte est un mouvement de stock justifié par elle (`mouvements_stock_justifies`, `achats-et-stock.md`, « Le grand livre du stock »), gelée après un avoir fournisseur sur l'achat (module 5, L18).
- À trancher au module 5 : une facture de frais qui couvre plusieurs factures de marchandises (aucune règle ne le dit) ; la table la rattache aujourd'hui à une seule.

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'frais_approche_achat' where not exists (select 1 from pg_constraint c where c.conrelid = 'frais_approche_achat'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Compte cité
select t.id from frais_approche_achat t join etablissements e on e.id = t.etablissement_id join users u on u.id = t.rattache_par where u.societe_id <> e.societe_id or u.role_societe = 'expert_comptable';
-- Compte cité : un membre l'est de cet établissement
select t.id from frais_approche_achat t join affectations a on a.user_id = t.rattache_par and a.role is not null where a.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from frais_approche_achat t join factures_achat r on r.id = t.facture_achat_id where r.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from frais_approche_achat t join fournisseurs r on r.id = t.fournisseur_id where r.societe_id <> t.societe_id;
-- Établissement dans la société de la ligne
select t.id from frais_approche_achat t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
```
