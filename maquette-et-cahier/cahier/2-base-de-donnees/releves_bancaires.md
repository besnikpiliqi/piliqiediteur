# `releves_bancaires`

- Partie : [13 · Production comptable du cabinet (M01 à M17)](partie-13-production-comptable-du-cabinet.md)
- Niveau : Cabinet (société du cabinet)
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : EF-M05-02 ; étude de la partie 16 : clé au dossier (M16.44), uuid (M16.45), relevé déjà importé refusé (D3)

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : ReleveBancaire · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : EF-M05-02 ; étude de la partie 16 (M16.44, M16.45)
- Rôle : Un relevé importé pour un compte du dossier dont la société ne partage pas les relevés.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — | unique ; désigne le relevé dans les écrans |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `compte_bancaire_dossier_id` | bigint | non | — |  |
| `format` | varchar(10) | non | — | cfonb120, camt053, ofx, csv |
| `periode_du` | date | non | — |  |
| `periode_au` | date | non | — |  |
| `solde_debut` | bigint | non | — | centimes |
| `solde_fin` | bigint | non | — | centimes |
| `nom` | varchar(255) | non | — | nom du fichier reçu |
| `type_mime` | varchar(30) | non | — | type contrôlé |
| `taille` | integer | non | — | octets |
| `empreinte` | char(64) | non | — | SHA-256 du fichier |
| `chemin` | varchar(255) | oui | — | emplacement privé ; vide une fois effacé |
| `analysee_le` | timestamptz | oui | — | analyse antivirus |
| `bloquee_le` | timestamptz | oui | — | fichier bloqué par l'analyse |
| `menace` | varchar(255) | oui | — | menace trouvée |
| `importe_par` | bigint | non | — | compte auteur |
| `importe_par_nom` | varchar(255) | non | — | nom du compte, figé |
| `created_at` | timestamptz | non | — | instant de l'inscription |

- Unicités : 
  - (societe_id, id)
  - (societe_id, dossier_id, id)
  - (uuid)
  - (societe_id, dossier_id, compte_bancaire_dossier_id, empreinte) : un relevé déjà importé est refusé
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
  - (societe_id, importe_par) → users (societe_id, id)
  - (societe_id, dossier_id, compte_bancaire_dossier_id) → comptes_bancaires_dossier (societe_id, dossier_id, id)
- Contraintes : 
  - `releves_bancaires_dans_l_ordre` : `periode_du <= periode_au`
  - `releves_bancaires_taille_au_moins_0` : `taille >= 0`
- Déclencheurs : aucun

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'releves_bancaires' where not exists (select 1 from pg_constraint c where c.conrelid = 'releves_bancaires'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from releves_bancaires t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from releves_bancaires t join users r on r.id = t.importe_par where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from releves_bancaires t join comptes_bancaires_dossier r on r.id = t.compte_bancaire_dossier_id where r.societe_id <> t.societe_id or r.dossier_id <> t.dossier_id;
```
