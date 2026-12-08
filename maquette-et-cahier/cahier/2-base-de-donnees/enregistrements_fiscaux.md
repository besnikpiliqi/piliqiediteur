# `enregistrements_fiscaux`

- Partie : [6 · Caisse et ventes](partie-06-caisse-et-ventes.md)
- Niveau : Établissement
- Nom dans le code existant : `enregistrements_fiscaux`
- Migration existante : `database/migrations/2026_10_14_100002_create_enregistrements_fiscaux_table.php`
- État : existe
- Ce qui change : —
- Voir aussi : [Revue des tables qui ouvraient les établissements au cabinet et à l'expert-comptable](partie-03-cabinet-et-dossiers.md)

## Description

- Ancien nom : `enregistrements_fiscaux`
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : EnregistrementFiscal · BelongsToEtablissement
- État : existe
- Étude : à revoir après l'étude des points de loi S10 à S26

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `etablissement_id` | bigint | non | — |  |
| `societe_id` | bigint | non | — | société de son établissement, que tient la clé (societe_id, etablissement_id) : elle lie chaque compte cité à cette société |
| `chaine` | varchar(20) | non | — |  |
| `sequence` | bigint | non | — |  |
| `type` | varchar(30) | non | — |  |
| `document_type` | varchar(40) | oui | — |  |
| `document_id` | bigint | oui | — |  |
| `operateur_id` | bigint | oui | — |  |
| `horodatage` | timestamptz | non | — |  |
| `contenu` | text | non | — |  |
| `signature_precedente` | varchar(200) | oui | — |  |
| `signature` | varchar(200) | non | — |  |
| `algorithme` | varchar(10) | non | — |  |
| `cle_id` | char(64) | non | — |  |
| `version_module` | varchar(10) | non | — |  |
| `created_at` | timestamptz | non | — |  |

- Unicités : 
  - (etablissement_id, chaine, sequence)
  - (etablissement_id, id)
- Clés étrangères : 
  - (societe_id, etablissement_id) → etablissements (societe_id, id)
  - (societe_id, operateur_id) → users (societe_id, id)
- Contraintes : aucune
- Déclencheurs : 
  - `enregistrements_fiscaux_ajout_seul_delete`
  - `enregistrements_fiscaux_ajout_seul_truncate`
  - `enregistrements_fiscaux_ajout_seul_update`
  - `garde_regime_tva_enregistrements_fiscaux`
  - `garde_vente_enregistrements_fiscaux`
- S12 : le journal des événements continue d'inscrire chaque lecture des pièces de l'établissement par le cabinet lié ou l'expert-comptable déclaré (événement 130) ; operateur_id peut donc citer leur compte. À revoir après l'étude des points de loi.

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'enregistrements_fiscaux' where not exists (select 1 from pg_constraint c where c.conrelid = 'enregistrements_fiscaux'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Compte cité
select t.id from enregistrements_fiscaux t join etablissements e on e.id = t.etablissement_id join users u on u.id = t.operateur_id where u.societe_id <> e.societe_id and not exists (select 1 from liens_cabinet l where l.societe_id = e.societe_id and l.cabinet_id = u.societe_id);
-- Compte cité : un membre l'est de cet établissement
select t.id from enregistrements_fiscaux t join affectations a on a.user_id = t.operateur_id and a.role is not null where a.etablissement_id <> t.etablissement_id;
-- Établissement dans la société de la ligne
select t.id from enregistrements_fiscaux t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
-- Chaînes
-- enregistrements_fiscaux : chaque maillon suit le précédent de sa chaîne, dans son établissement
select e.id from enregistrements_fiscaux e where e.sequence > (select min(f.sequence) from enregistrements_fiscaux f where f.etablissement_id = e.etablissement_id and f.chaine = e.chaine) and not exists (select 1 from enregistrements_fiscaux p where p.etablissement_id = e.etablissement_id and p.chaine = e.chaine and p.sequence = e.sequence - 1 and p.signature = e.signature_precedente);
```
