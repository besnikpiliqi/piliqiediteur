# `pieces_paie`

- Partie : [15 · Autres missions du cabinet (M19 à M25)](partie-15-autres-missions-du-cabinet.md)
- Niveau : Société
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : étude de la partie 18 : les pièces de paie d'un dépôt (bulletins, journal de paie, fichier de la DSN et son compte rendu), lignes de la société (D1, Q18.1, option recommandée ; C18.6)

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Société · portée `SOCIETE`
- Modèle et scope : PiecePaie · BelongsToSociete
- État : nouvelle
- Source : étude de la partie 18 (D1, Q18.1, C18.6) ; `missions-du-cabinet.md`, « Paie » ; `caisse-et-clotures.md`, « Conservation et effacements »
- Rôle : Une pièce d'un dépôt de paie : un bulletin en PDF, le journal de paie, le fichier de la DSN ou son compte rendu ; gardée dix ans, jamais moins de cinq ans pour le double d'un bulletin.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — |  |
| `societe_id` | bigint | non | — | société qui tient le dépôt |
| `depot_id` | bigint | non | — | dépôt de `totaux_paie_mois` |
| `etablissement_id` | bigint | oui | — | établissement employeur du dépôt ; vide pour un dossier non lié |
| `siret` | varchar(14) | non | — | SIRET du dépôt |
| `mois` | char(7) | non | — | mois du dépôt, AAAA-MM |
| `nature` | varchar(20) | non | — | bulletin, journal_paie, fichier_dsn ou compte_rendu_dsn |
| `salarie_nom` | varchar(255) | oui | — | pour un bulletin : nom et prénoms du salarié |
| `chemin` | varchar(255) | non | — | fichier dans la société qui tient le dépôt |
| `taille` | bigint | non | — |  |
| `empreinte` | char(64) | non | — |  |
| `created_at` | timestamptz | non | — | instant du dépôt |

- Unicités : 
  - (societe_id, id)
  - (uuid)
  - pieces_paie_un_journal : (depot_id) où nature = 'journal_paie'
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, depot_id, siret, mois) → totaux_paie_mois (societe_id, id, siret, mois)
  - (societe_id, etablissement_id) → etablissements (societe_id, id)
- Contraintes : 
  - `pieces_paie_nature_connue` : `nature IN ('bulletin', 'journal_paie', 'fichier_dsn', 'compte_rendu_dsn')`
  - `pieces_paie_bulletin_nominatif` : `(nature = 'bulletin') = (salarie_nom IS NOT NULL)`
- Déclencheurs : 
  - `pieces_paie_ajout_seul_update`
  - `pieces_paie_ajout_seul_delete`
  - `pieces_paie_ajout_seul_truncate`
- Index : (societe_id, etablissement_id, mois, nature), vingt pièces par page (`developpement.md`, « Paie et vie sociale de la société »).
- Chaque ouverture d'un bulletin s'inscrit au journal d'audit de la société ; une pièce de paie remise comme un livrable se lit par le propriétaire et les seuls comptes qui ont l'autorisation « Paie » et l'accès à tous les établissements (`isolation-cabinets.md`).

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'pieces_paie' where not exists (select 1 from pg_constraint c where c.conrelid = 'pieces_paie'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from pieces_paie t join totaux_paie_mois r on r.id = t.depot_id where r.societe_id <> t.societe_id or r.etablissement_id is distinct from t.etablissement_id;
-- Référence entre lignes
select t.id from pieces_paie t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
```
