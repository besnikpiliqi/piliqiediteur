# `tetes_journal_editeur`

- Partie : [2 · Vérification de la société et journal d'audit](partie-02-verification-et-audit.md)
- Niveau : Site (globale)
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : étude de la partie 25 : la tête de chacune des deux chaînes du journal de l'éditeur, et la première ligne gardée après un effacement ; ne se crée qu'avec la réponse de l'éditeur sur les outils extérieurs de son espace (Q25.7, ouverte) (D2, M25.41)

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Site (globale) · portée `GLOBALE`
- Modèle et scope : TeteJournalEditeur, sans scope (verrou de chaîne de l'éditeur, d'aucune société)
- État : nouvelle
- Source : `administration-de-l-editeur.md`, « Journal de l'éditeur » ; `cahier/4`, R421 ; étude de la partie 25 (D2)
- Rôle : La dernière ligne de chaque chaîne du journal de l'éditeur et l'empreinte qui précède sa première ligne gardée.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `nature` | varchar(20) | non | — | clé primaire : acte ou connexion |
| `sequence` | bigint | non | 0 | rang de la dernière ligne de la chaîne |
| `empreinte` | char(64) | oui | — | empreinte de la dernière ligne |
| `premiere_sequence` | bigint | oui | — | rang de la première ligne gardée, posé au premier effacement |
| `empreinte_avant_la_premiere` | char(64) | oui | — | empreinte de la dernière ligne effacée, d'où repart la vérification |
| `created_at` | timestamptz | non | — | instant du premier acte de la nature |
| `updated_at` | timestamptz | oui | — | dernière avance de la tête |

- Unicités : 
  - clé primaire (nature)
- Clés étrangères : aucune
- Contraintes : 
  - `tetes_journal_editeur_nature_connue` : `nature IN ('acte', 'connexion')`
  - `tetes_journal_editeur_reprise_complete` : `(premiere_sequence IS NULL) = (empreinte_avant_la_premiere IS NULL) AND (premiere_sequence IS NULL OR premiere_sequence <= sequence + 1)`
- Déclencheurs : 
  - `tetes_journal_editeur_sans_suppression_delete`
  - `tetes_journal_editeur_sans_suppression_truncate`
- Chaque ligne naît au premier acte de sa nature, par une insertion sans doublon suivie du verrou de la ligne, dans la transaction de l'acte ; aucun semis ne la crée.
- Le verrou de la tête ordonne les actes d'une même nature : deux actes en même temps s'inscrivent l'un après l'autre, sans trou ni doublon dans la chaîne.

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Chaînes
-- tetes_journal_editeur : la tête de chaque chaîne est sa dernière ligne, sauf quand toutes ses lignes sont effacées
select t.nature from tetes_journal_editeur t where t.sequence > 0 and not exists (select 1 from journal_editeur j where j.nature = t.nature and j.sequence = t.sequence and j.empreinte = t.empreinte) and not (t.premiere_sequence is not null and t.premiere_sequence > t.sequence);
```
