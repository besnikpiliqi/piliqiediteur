# `pieces_deposees`

- Partie : [14 · Échanges entre le cabinet et le client lié (M18)](partie-14-echanges-cabinet-client.md)
- Niveau : Lien (société cliente)
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : EF-M18-05 ; EF-M18-13 ; RG-M18-06 ; RG-LI-03, RG-LI-05, RG-LI-10 ; S114 ; étude de la partie 15 : uuid, envoi de plusieurs fichiers, copie de travail des photos, retrait, première suite du comptable, aucun effacement avant le terme (M15.31, M15.38, Q15.5, C15.6, D3)

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Lien (société cliente) · portée `SOCIETE`
- Modèle et scope : PieceDeposee · BelongsToSociete (société cliente)
- État : nouvelle
- Source : EF-M18-05 ; EF-M18-13 ; RG-M18-06 ; RG-LI-03, RG-LI-05, RG-LI-10 ; S114 ; étude de la partie 15 (M15.31, M15.38, Q15.5, C15.6, D3)
- Étude : à revoir après l'étude des points de loi S10 à S26
- Rôle : Un justificatif déposé par le client pour son cabinet ou son expert-comptable déclaré, enregistré une fois, dans sa société.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — | unique ; désigne le dépôt dans les écrans |
| `societe_id` | bigint | non | — | société cliente |
| `lien_id` | bigint | oui | — | lien ou déclaration de l'expert-comptable (`liens_cabinet` à l'état `declare`) au moment du dépôt |
| `envoi` | uuid | non | — | regroupe les fichiers d'un même envoi (message, réponse, dépôt), dix au plus |
| `ordre` | smallint | non | 1 | rang du fichier dans l'envoi ; 0 pour la copie de travail |
| `nature` | varchar(30) | non | — | justificatif, piece_demandee, variable_paie, reponse |
| `nom` | varchar(255) | non | — | nom du fichier reçu |
| `type_mime` | varchar(30) | non | — | type contrôlé |
| `taille` | integer | non | — | octets ; 10 Mo au plus pour un fichier reçu (D3 de l'étude de la partie 15) |
| `empreinte` | char(64) | non | — | SHA-256 du fichier |
| `chemin` | varchar(255) | oui | — | emplacement privé ; ne se vide qu'au terme de dix ans, par la fonction unique des effacements |
| `copie_de_travail` | boolean | non | false | PDF des photos d'un envoi marquées « Une seule pièce », rangé à côté d'elles |
| `facture_papier` | boolean | non | false | case « C'est une facture papier » : la copie de travail porte l'empreinte et l'horodatage de la photo de facture papier |
| `analysee_le` | timestamptz | oui | — | analyse antivirus |
| `bloquee_le` | timestamptz | oui | — | fichier bloqué par l'analyse |
| `menace` | varchar(255) | oui | — | menace trouvée |
| `deposee_par` | bigint | non | — | compte du client |
| `deposee_par_nom` | varchar(255) | non | — | nom du compte, figé |
| `utilisee_le` | timestamptz | oui | — | première suite que le comptable lui donne (comptabilisée, rapprochée, jointe à une écriture) |
| `retiree_le` | timestamptz | oui | — | « Retirer », tant que le comptable n'en a rien fait |
| `retiree_par` | bigint | oui | — | compte du client |
| `retiree_par_nom` | varchar(255) | oui | — | nom du compte, figé |
| `created_at` | timestamptz | non | — | instant de l'inscription |

- Unicités : 
  - (societe_id, id)
  - (uuid)
  - (envoi, ordre)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, lien_id) → liens_cabinet (societe_id, id)
  - (societe_id, deposee_par) → users (societe_id, id)
  - (societe_id, retiree_par) → users (societe_id, id)
- Contraintes : 
  - `pieces_deposees_taille_au_moins_0` : `taille >= 0`
  - `pieces_deposees_ordre_de_l_envoi` : `ordre BETWEEN 0 AND 10 AND (ordre = 0) = copie_de_travail`
  - `pieces_deposees_retrait_entier` : `(retiree_le IS NULL) = (retiree_par IS NULL) AND (retiree_par IS NULL) = (retiree_par_nom IS NULL)`
- Déclencheurs : 
  - `pieces_deposees_jamais_modifiees`
  - `pieces_deposees_aucun_effacement_avant_le_terme`
  - `pieces_deposees_retrait_avant_usage`
- pieces_deposees_jamais_modifiees : refuse tout changement, hors `utilisee_le`, `retiree_le`, `retiree_par` et `retiree_par_nom`, posés une fois, et `chemin`, vidé par la fonction unique des effacements.
- pieces_deposees_aucun_effacement_avant_le_terme : refuse la suppression d'une ligne et un `chemin` vidé avant dix ans après `created_at`, hors la fonction unique des effacements ; un retrait est un état, jamais un effacement (étude de la partie 15, Q15.5, C15.6). Il remplace `pieces_deposees_gardee_une_fois_comptabilisee`, qui laissait effacer un dépôt pas encore comptabilisé.
- pieces_deposees_retrait_avant_usage : refuse `retiree_le` quand `utilisee_le` est posé, et `utilisee_le` sur un dépôt retiré.

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'pieces_deposees' where not exists (select 1 from pg_constraint c where c.conrelid = 'pieces_deposees'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from pieces_deposees t join liens_cabinet r on r.id = t.lien_id where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from pieces_deposees t join users r on r.id = t.deposee_par where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from pieces_deposees t join users r on r.id = t.retiree_par where r.societe_id <> t.societe_id;
```
