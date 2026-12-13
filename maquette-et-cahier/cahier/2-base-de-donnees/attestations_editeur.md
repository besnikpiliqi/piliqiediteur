# `attestations_editeur`

- Partie : [6 · Caisse et ventes](partie-06-caisse-et-ventes.md)
- Niveau : Établissement
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : étude de la partie 25 : l'attestation de l'éditeur de chaque établissement, une par version majeure, délivrée d'elle-même à la date d'acquisition et à chaque version majeure, l'ancienne restant téléchargeable ; ne se crée qu'avec la réponse de l'éditeur sur les outils extérieurs de son espace (Q25.7, ouverte) (D7, C25.7, F25.10, M25.41)

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : AttestationEditeur · BelongsToEtablissement
- État : nouvelle
- Source : `caisse-et-clotures.md`, « Attestation » ; `administration-de-l-editeur.md`, « Attestation de l'éditeur » ; `cahier/4`, R426 et S17 ; étude de la partie 25 (D7, C25.7, F25.10)
- Rôle : L'attestation individuelle d'un établissement pour une version majeure : le modèle signé, la date d'acquisition, l'établissement et la société figés, le fichier délivré.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — | unique : désigne l'attestation au téléchargement |
| `etablissement_id` | bigint | non | — | établissement attesté |
| `societe_id` | bigint | non | — | société de son établissement, que tient la clé (societe_id, etablissement_id) |
| `version_majeure` | integer | non | — | version majeure attestée, valable pour les versions mineures de sa racine |
| `date_acquisition` | date | non | — | jour de la validation de la société, ou de la création de l'établissement dans une société validée |
| `signataire_nom` | varchar(255) | non | — | nom du représentant légal de l'éditeur, figé |
| `denomination` | varchar(255) | non | — | dénomination de la société, figée |
| `siret` | char(14) | non | — | SIRET de l'établissement, figé |
| `fichier_chemin` | varchar(255) | non | — | clé tirée au hasard du fichier délivré |
| `empreinte` | char(64) | non | — | empreinte SHA-256 du fichier |
| `delivree_le` | timestamptz | non | — | instant de la délivrance |

- Unicités : 
  - (uuid)
  - (etablissement_id, id)
  - (etablissement_id, version_majeure)
- Clés étrangères : 
  - (societe_id, etablissement_id) → etablissements (societe_id, id)
  - version_majeure → modeles_attestation_editeur (version_majeure)
- Contraintes : 
  - `attestations_editeur_siret_lisible` : `siret ~ '^[0-9]{14}$'`
- Déclencheurs : 
  - `attestations_editeur_ajout_seul_delete`
  - `attestations_editeur_ajout_seul_update`
  - `attestations_editeur_ajout_seul_truncate`
- Index : l'unicité (etablissement_id, version_majeure) sert la tâche qui délivre les attestations dues et la page de l'établissement (`developpement.md`, « Vitesse », « Espace de l'éditeur »).
- L'attestation se garde comme une pièce de PILIQI, même après « Effacer maintenant » (`caisse-et-clotures.md`, « Seules s'effacent »).
- La tâche qui la délivre travaille un établissement à la fois, filtrée par lui ; aucun opérateur ne la signe ni ne la délivre à la main.

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'attestations_editeur' where not exists (select 1 from pg_constraint c where c.conrelid = 'attestations_editeur'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Établissement dans la société de la ligne
select t.id from attestations_editeur t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
```
