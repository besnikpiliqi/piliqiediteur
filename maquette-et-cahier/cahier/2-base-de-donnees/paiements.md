# `paiements`

- Partie : [6 · Caisse et ventes](partie-06-caisse-et-ventes.md)
- Niveau : Établissement
- Nom dans le code existant : `paiements`
- Migration existante : `database/migrations/2026_10_04_100001_create_paiements_table.php`
- État : à changer
- Ce qui change : montant en centimes ; le paiement en ligne et sa contre-passation, enregistrés par PILIQI sans vendeur, portent l'événement du prestataire (G2)

## Description

- Ancien nom : `paiements`
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : Paiement · BelongsToEtablissement
- État : à changer : montant en centimes ; le paiement en ligne et sa contre-passation, enregistrés par PILIQI sans vendeur, portent l'événement du prestataire (G2)
- Étude : à revoir après l'étude des points de loi S10 à S26

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `etablissement_id` | bigint | non | — |  |
| `societe_id` | bigint | non | — | société de son établissement, que tient la clé (societe_id, etablissement_id) : elle lie chaque compte cité à cette société |
| `client_id` | bigint | non | — |  |
| `mode_paiement` | varchar(20) | non | — | `paiement_en_ligne` est le mode que seul PILIQI enregistre, jamais saisi (G2) ; la liste fermée des modes, `paiements_mode_connu`, s'écrit au module 6 |
| `montant` | bigint | non | — | centimes ; était decimal(12,2) |
| `reference` | varchar(100) | oui | — |  |
| `notes` | text | oui | — |  |
| `recu_le` | date | non | — |  |
| `cree_par` | bigint | oui | — |  |
| `cree_par_nom` | varchar(255) | oui | — |  |
| `contre_passe_paiement_id` | bigint | oui | — | unique |
| `recu_paiement_id` | bigint | oui | — |  |
| `evenement_prestataire` | varchar(255) | oui | — | pour un paiement en ligne, sa contre-passation ou le paiement d'un litige gagné : l'identifiant de l'événement du prestataire de paiement, qui est son jeton de demande répétée (G2) |
| `created_at` | timestamptz | oui | — |  |
| `updated_at` | timestamptz | oui | — |  |

- Unicités : 
  - (contre_passe_paiement_id)
  - (etablissement_id, id)
  - (etablissement_id, evenement_prestataire)
- Clés étrangères : 
  - (societe_id, etablissement_id) → etablissements (societe_id, id)
  - (societe_id, cree_par) → users (societe_id, id)
  - (etablissement_id, client_id) → clients (etablissement_id, id)
  - (etablissement_id, contre_passe_paiement_id) → paiements (etablissement_id, id)
  - (etablissement_id, recu_paiement_id) → recus_paiement (etablissement_id, id)
- Contraintes : 
  - `paiements_en_ligne_sans_vendeur` : `(mode_paiement = 'paiement_en_ligne' AND evenement_prestataire IS NOT NULL AND cree_par IS NULL) OR (mode_paiement <> 'paiement_en_ligne' AND evenement_prestataire IS NULL AND cree_par IS NOT NULL)`
- Déclencheurs : 
  - `garde_vente_paiements`
  - `paiements_ajout_seul_delete`
  - `paiements_ajout_seul_truncate`
  - `paiements_ajout_seul_update`
- Paiement en ligne (G2, `paiements-et-avoirs.md`) : PILIQI l'enregistre seul, dès que le prestataire le confirme, au nom de l'établissement, sans vendeur ; `garde_vente_paiements` laisse passer ce paiement sans auteur, et lui seul ; tout autre paiement a son auteur (`paiements_en_ligne_sans_vendeur`) ; il n'entre dans aucune caisse personnelle, seulement dans la clôture du jour, mode « Paiement en ligne » ; un même événement du prestataire, reçu deux fois, n'enregistre qu'un paiement (unicité de l'événement).
- Les acomptes reçus avant la facture (S20) sont à revoir après l'étude des points de loi ; aucune table ne les porte aujourd'hui.

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'paiements' where not exists (select 1 from pg_constraint c where c.conrelid = 'paiements'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Compte cité
select t.id from paiements t join etablissements e on e.id = t.etablissement_id join users u on u.id = t.cree_par where u.societe_id <> e.societe_id or u.role_societe = 'expert_comptable';
-- Compte cité : un membre l'est de cet établissement
select t.id from paiements t join affectations a on a.user_id = t.cree_par and a.role is not null where a.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from paiements t join clients r on r.id = t.client_id where r.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from paiements t join paiements r on r.id = t.contre_passe_paiement_id where r.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from paiements t join recus_paiement r on r.id = t.recu_paiement_id where r.etablissement_id <> t.etablissement_id;
-- Établissement dans la société de la ligne
select t.id from paiements t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
-- Ventes et encaissements
-- paiements (hors contre-passation)
select t.id from paiements t join etablissements m on m.id = t.etablissement_id left join users u on u.id = t.cree_par where t.contre_passe_paiement_id is null and t.mode_paiement <> 'paiement_en_ligne' and (u.id is null or not (u.societe_id = m.societe_id and ((u.role_societe = 'membre' and (exists (select 1 from affectations a where a.user_id = u.id and a.role is not null and a.etablissement_id = m.id) or exists (select 1 from identifiants i where i.user_id = u.id and i.etablissement_id = m.id))) or (u.role_societe = 'administrateur' and exists (select 1 from affectations a where a.user_id = u.id and a.role is null and (a.etablissement_id is null or a.etablissement_id = m.id))))));
```
