# `pieces_fiche_stock`

- Partie : [7 · Achats et stock](partie-07-achats-et-stock.md)
- Niveau : Établissement
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : étude de la partie 19 : les pièces d'une fiche de stock (procès-verbal, constat, déclaration de sinistre, photographie, récépissé de plainte, attestation d'un don), fichiers reçus gardés dix ans (D1, D2 ; M19.50)

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : PieceFicheStock · BelongsToEtablissement
- État : nouvelle
- Source : étude de la partie 19 (D1, D2, M19.50) ; `achats-et-stock.md`, « Comptage, casse et don » ; `emails-audit-fichiers.md`, « Fichiers reçus » ; `cahier/4`, R300 et R301
- Rôle : Une pièce jointe à une fiche de stock de l'établissement : le fichier reçu tel quel, avec son empreinte, qui justifie une destruction, un vol avec plainte ou un don ; une attestation annuelle se joint à chaque fiche qu'elle couvre.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — | unique : désigne la ligne hors de la base |
| `etablissement_id` | bigint | non | — | établissement de la pièce |
| `societe_id` | bigint | non | — | société de son établissement, que tient la clé (societe_id, etablissement_id) : elle lie le compte qui joint la pièce à cette société |
| `fiche_stock_id` | bigint | non | — | fiche de la pièce |
| `nature` | varchar(30) | non | — | proces_verbal, constat, declaration_sinistre, photographie, recepisse_plainte ou attestation_don |
| `nom` | varchar(255) | non | — | nom d'origine du fichier, nettoyé |
| `type_mime` | varchar(100) | non | — | type lu dans le contenu du fichier, jamais celui qu'annonce le navigateur |
| `taille` | bigint | non | — | taille du fichier en octets |
| `empreinte` | char(64) | non | — | empreinte SHA-256 de l'original |
| `chemin` | varchar(255) | non | — | original gardé octet pour octet dans l'espace de l'établissement |
| `analysee_le` | timestamptz | non | — | instant du contrôle antivirus qui n'a rien trouvé |
| `ajoutee_par` | bigint | non | — | compte qui joint la pièce |
| `ajoutee_par_nom` | varchar(255) | non | — | nom du compte, figé au moment de l'acte |
| `created_at` | timestamptz | non | — | instant de la réception (UTC) |

- Unicités : 
  - (uuid)
  - (etablissement_id, id)
  - (fiche_stock_id, empreinte)
- Clés étrangères : 
  - (societe_id, etablissement_id) → etablissements (societe_id, id)
  - (etablissement_id, fiche_stock_id) → fiches_stock (etablissement_id, id)
  - (societe_id, ajoutee_par) → users (societe_id, id)
- Contraintes : 
  - `pieces_fiche_stock_nature_connue` : `nature IN ('proces_verbal', 'constat', 'declaration_sinistre', 'photographie', 'recepisse_plainte', 'attestation_don')`
  - `pieces_fiche_stock_taille_positive` : `taille > 0`
  - `pieces_fiche_stock_empreinte_lisible` : `empreinte ~ '^[0-9a-f]{64}$'`
  - `pieces_fiche_stock_nom_ecrit` : `nom ~ '\S'`
- Déclencheurs : 
  - `pieces_fiche_stock_effacees_d_un_brouillon_seulement`
  - `pieces_fiche_stock_jamais_modifiees`
  - `pieces_fiche_stock_selon_le_motif`
  - `pieces_fiche_stock_auteur_de_l_etablissement`
- Ce que font ses déclencheurs : 
  - `pieces_fiche_stock_effacees_d_un_brouillon_seulement` : refuse la suppression d'une pièce d'une fiche validée ; une pièce d'un brouillon se supprime avec lui, dans la transaction de l'action.
  - `pieces_fiche_stock_jamais_modifiees` : refuse toute modification d'une pièce : une pièce fausse d'un brouillon se supprime et une autre se joint.
  - `pieces_fiche_stock_selon_le_motif` : refuse un récépissé de plainte hors d'un vol, une attestation hors d'un don, et toute pièce autre qu'une attestation d'un don sur une fiche validée ; joindre l'attestation d'un don validé pose fiches_stock.attestation_recue_le dans la même transaction.
  - `pieces_fiche_stock_auteur_de_l_etablissement` : refuse un compte qui n'est pas un compte de la société de l'établissement, qui est un compte d'un cabinet ou un expert-comptable déclaré, ou qui n'a pas le droit d'écrire la fiche.
- Le fichier suit les règles des fichiers reçus (types acceptés, contrôle antivirus, original gardé, empreinte) et se garde dix ans avec sa fiche (`caisse-et-clotures.md`, « Conservation et effacements ») ; chaque pièce jointe s'inscrit au journal d'audit de la société, sans son contenu.

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'pieces_fiche_stock' where not exists (select 1 from pg_constraint c where c.conrelid = 'pieces_fiche_stock'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from pieces_fiche_stock t join fiches_stock r on r.id = t.fiche_stock_id where r.etablissement_id <> t.etablissement_id;
-- Compte cité
select t.id from pieces_fiche_stock t join etablissements e on e.id = t.etablissement_id join users u on u.id = t.ajoutee_par where u.societe_id <> e.societe_id or u.role_societe = 'expert_comptable';
-- Compte cité : un membre l'est de cet établissement
select t.id from pieces_fiche_stock t join affectations a on a.user_id = t.ajoutee_par and a.role is not null where a.etablissement_id <> t.etablissement_id;
-- Établissement dans la société de la ligne
select t.id from pieces_fiche_stock t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
```
