# `telechargements_documents`

- Partie : [12 · Tableau de bord, téléchargements, notifications](partie-12-tableau-de-bord-et-notifications.md)
- Niveau : Société
- Nom dans le code existant : `telechargements_documents`
- Migration existante : `database/migrations/2026_10_14_100006_create_telechargements_documents_table.php`
- État : à changer
- Ce qui change : un téléchargement demandé par le cabinet lié ou l'expert-comptable déclaré vise son lien et passe par la case « téléchargement par période » ; origine ventes_et_achats pour le ZIP du mois (S59)
- Voir aussi : [Revue des tables qui ouvraient les établissements au cabinet et à l'expert-comptable](partie-03-cabinet-et-dossiers.md)

## Description

- Ancien nom : `telechargements_documents`
- Niveau : Société · portée `SOCIETE`
- Modèle et scope : TelechargementDeDocuments · BelongsToSociete
- État : à changer : un téléchargement demandé par le cabinet lié ou l'expert-comptable déclaré vise son lien et passe par la case « téléchargement par période » ; origine ventes_et_achats pour le ZIP du mois (S59)

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — | unique |
| `societe_id` | bigint | non | — |  |
| `demande_par` | bigint | non | — |  |
| `demande_par_nom` | varchar(255) | non | — |  |
| `lien_id` | bigint | oui | — | lien du cabinet ou déclaration de l'expert-comptable qui le demande |
| `etablissements` | json | non | — |  |
| `charges_de_la_societe` | boolean | non | — |  |
| `toutes_les_charges` | boolean | non | — |  |
| `du` | date | non | — |  |
| `au` | date | non | — |  |
| `types` | json | non | — |  |
| `origine` | varchar(20) | non | — |  |
| `piece_manquante_seulement` | boolean | non | — |  |
| `format` | varchar(10) | non | — |  |
| `selection` | json | non | — |  |
| `pieces` | json | oui | — |  |
| `pieces_de_charge` | json | oui | — |  |
| `statut` | varchar(20) | non | — |  |
| `nombre_documents` | integer | oui | — |  |
| `chemin` | varchar(255) | oui | — |  |
| `taille` | bigint | oui | — |  |
| `motif_echec` | varchar(255) | oui | — |  |
| `prepare_le` | timestamptz | oui | — |  |
| `expire_le` | timestamptz | non | — |  |
| `created_at` | timestamptz | oui | — |  |
| `updated_at` | timestamptz | oui | — |  |

- Unicités : 
  - (uuid)
- Clés étrangères : 
  - societe_id → societes (id)
  - demande_par → users (id) ; clé simple : un compte du cabinet lié demande les pièces des huit cases ; gardée par `telechargements_documents_demandeur_de_la_societe_ou_de_son_cabinet`
  - (societe_id, lien_id) → liens_cabinet (societe_id, id)
- Contraintes : 
  - `telechargements_documents_nombre_documents_au_moins_0` : `nombre_documents >= 0`
  - `telechargements_documents_taille_au_moins_0` : `taille >= 0`
- Déclencheurs : 
  - `telechargements_documents_par_la_case_du_lien`
  - `telechargements_documents_demandeur_de_la_societe_ou_de_son_cabinet`
- telechargements_documents_demandeur_de_la_societe_ou_de_son_cabinet : refuse un compte (demande_par) qui n'est ni un compte de la société de la ligne ni un compte d'un cabinet que liens_cabinet lie à cette société.
- telechargements_documents_par_la_case_du_lien : un compte du cabinet ou un expert-comptable déclaré ne demande qu'avec un lien actif, la case cochée et des établissements ouverts au lien ; il ne reçoit que les pièces des huit cases.
- La liste etablissements (json) est contrôlée par « Références polymorphes » : chaque établissement est de la société de la ligne.

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'telechargements_documents' where not exists (select 1 from pg_constraint c where c.conrelid = 'telechargements_documents'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Compte cité
select t.id from telechargements_documents t join users u on u.id = t.demande_par where u.societe_id <> t.societe_id and not exists (select 1 from liens_cabinet l where l.societe_id = t.societe_id and l.cabinet_id = u.societe_id);
-- Référence entre lignes
select t.id from telechargements_documents t join liens_cabinet r on r.id = t.lien_id where r.societe_id <> t.societe_id;
-- Références polymorphes
-- telechargements_documents.etablissements
select t.id from telechargements_documents t cross join lateral jsonb_array_elements_text(t.etablissements::jsonb) as e(valeur) left join etablissements m on m.id = e.valeur::bigint where m.societe_id is distinct from t.societe_id;
```
