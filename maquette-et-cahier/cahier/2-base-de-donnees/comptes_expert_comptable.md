# `comptes_expert_comptable`

- Partie : [3 · Cabinet, dossiers et lien avec le client](partie-03-cabinet-et-dossiers.md)
- Niveau : Lien (société cliente)
- Nom dans le code existant : `comptes_expert_comptable`
- Migration existante : `database/migrations/2026_10_02_100027_create_comptes_expert_comptable_table.php`
- État : à changer
- Ce qui change : `uuid` (un compte se suspend ou se retire depuis un écran) ; droits de l'expert-comptable de la société (décision de l'éditeur du 12/12/2026 ; étude de la partie 13, C13.1, M13.33, M13.41) ; étude de la partie 23 (C23.2) : le lien porte l'uuid public de sa ligne et un secret ; `jeton_hache` garde l'empreinte SHA-256 du secret, comparée en temps constant, sans unicité dans tout le logiciel

## Description

- Ancien nom : `comptes_expert_comptable`
- Niveau : Lien (société cliente) · portée `SOCIETE`
- Modèle et scope : CompteExpertComptable · BelongsToSociete
- État : à changer : `uuid` ; note des droits ; uuid public du lien, empreinte sans unicité (C23.2)

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — | unique : uuid public que porte le lien de son mot de passe (`<uuid>.<secret>`) ; désigne la ligne |
| `societe_id` | bigint | non | — |  |
| `lien_id` | bigint | non | — |  |
| `user_id` | bigint | non | — | unique |
| `jeton_hache` | char(64) | oui | — | secret : SHA-256 du secret du lien, en hexadécimal, comparée en temps constant ; sans unicité (C23.2) |
| `jeton_expire_le` | timestamptz | oui | — |  |
| `mot_de_passe_choisi_le` | timestamptz | oui | — |  |
| `created_at` | timestamptz | oui | — |  |
| `updated_at` | timestamptz | oui | — |  |

- Unicités : 
  - (uuid)
  - (user_id)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, lien_id) → liens_cabinet (societe_id, id)
  - (societe_id, user_id) → users (societe_id, id)
- Contraintes : aucune
- Déclencheurs : 
  - `comptes_expert_comptable_coherents`
  - `comptes_expert_comptable_sans_suppression_delete`
  - `comptes_expert_comptable_sans_suppression_truncate`
- L'expert-comptable déclaré a les mêmes droits que le cabinet lié (`cabinets.md`, « L'expert-comptable de la société », décision de l'éditeur du 12/12/2026) : il lit les pièces sur une page « Ventes et achats » de l'espace de la société, avec ses trois vues, le suivi des pièces, les questions au client et l'export CSV de chaque journal, sans jamais changer une pièce, et tient la comptabilité de la société aux conditions de `comptabilite.md` ; il ne voit ni les chiffres clés ni les graphiques de la société (Q3 B). Son suivi et ses questions sont des lignes de `suivis_pieces_cabinet` et `questions_pieces` qui visent la déclaration, ligne de `liens_cabinet` à l'état `declare`, sans `cabinet_id`.
- L'état du lien de son mot de passe se lit sans colonne de plus : envoyé (`jeton_hache` présent, `jeton_expire_le` à venir), expiré (`jeton_expire_le` passé), choisi (`mot_de_passe_choisi_le` rempli).

- Aucune unicité sur `jeton_hache` (C23.2 de l'étude de la partie 23, comme C22.2) : l'uuid public, tiré au hasard, désigne la ligne comme tout uuid (RG-BD-06) ; le secret se compare à son empreinte en temps constant ; un lien inconnu, faux, expiré ou d'une autre société reçoit la même réponse.

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'comptes_expert_comptable' where not exists (select 1 from pg_constraint c where c.conrelid = 'comptes_expert_comptable'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from comptes_expert_comptable t join liens_cabinet r on r.id = t.lien_id where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from comptes_expert_comptable t join users r on r.id = t.user_id where r.societe_id <> t.societe_id;
```
