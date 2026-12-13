# `pieces_deposees`

- Partie : [14 · Échanges entre le cabinet et le client lié (M18)](partie-14-echanges-cabinet-client.md)
- Niveau : Lien (société cliente)
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : EF-M18-05 ; EF-M18-13 ; RG-M18-06 ; RG-LI-03, RG-LI-05, RG-LI-10 ; S114

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Lien (société cliente) · portée `SOCIETE`
- Modèle et scope : PieceDeposee · BelongsToSociete (société cliente)
- État : nouvelle
- Source : EF-M18-05 ; EF-M18-13 ; RG-M18-06 ; RG-LI-03, RG-LI-05, RG-LI-10 ; S114
- Étude : à revoir après l'étude des points de loi S10 à S26
- Rôle : Un justificatif déposé par le client pour son cabinet, enregistré une fois, dans sa société.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société cliente |
| `lien_id` | bigint | oui | — | lien ou déclaration de l'expert-comptable (`liens_cabinet` à l'état `declare`) au moment du dépôt |
| `nature` | varchar(30) | non | — | justificatif, piece_demandee, variable_paie, reponse |
| `nom` | varchar(255) | non | — | nom du fichier reçu |
| `type_mime` | varchar(30) | non | — | type contrôlé |
| `taille` | integer | non | — | octets |
| `empreinte` | char(64) | non | — | SHA-256 du fichier |
| `chemin` | varchar(255) | oui | — | emplacement privé ; vide une fois effacé |
| `analysee_le` | timestamptz | oui | — | analyse antivirus |
| `bloquee_le` | timestamptz | oui | — | fichier bloqué par l'analyse |
| `menace` | varchar(255) | oui | — | menace trouvée |
| `deposee_par` | bigint | non | — | compte du client |
| `deposee_par_nom` | varchar(255) | non | — | nom du compte, figé |
| `created_at` | timestamptz | non | — | instant de l'inscription |

- Unicités : 
  - (societe_id, id)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, lien_id) → liens_cabinet (societe_id, id)
  - (societe_id, deposee_par) → users (societe_id, id)
- Contraintes : 
  - `pieces_deposees_taille_au_moins_0` : `taille >= 0`
- Déclencheurs : 
  - `pieces_deposees_jamais_modifiees`
  - `pieces_deposees_gardee_une_fois_comptabilisee`
- pieces_deposees_gardee_une_fois_comptabilisee : la société ne supprime pas un document déjà comptabilisé ; sa demande devient une question au cabinet (RG-LI-05).

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'pieces_deposees' where not exists (select 1 from pg_constraint c where c.conrelid = 'pieces_deposees'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from pieces_deposees t join liens_cabinet r on r.id = t.lien_id where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from pieces_deposees t join users r on r.id = t.deposee_par where r.societe_id <> t.societe_id;
```
