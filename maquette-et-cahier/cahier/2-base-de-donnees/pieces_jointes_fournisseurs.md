# `pieces_jointes_fournisseurs`

- Partie : [5 · Clients, produits, services, fournisseurs](partie-05-clients-produits-fournisseurs.md)
- Niveau : Société
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : Étape 8 (L79) ; module 20 de la maquette : pièce jointe d'une fiche fournisseur, dans la société

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Société · portée `SOCIETE`
- Modèle et scope : PieceJointeFournisseur · BelongsToSociete
- État : nouvelle
- Source : Étape 8 (L79) ; module 20 de la maquette : pièce jointe d'une fiche fournisseur, dans la société
- Rôle : Une pièce jointe d'une fiche fournisseur de la société (RIB, contrat, attestation) ; l'original gardé octet pour octet.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — | unique : désigne la ligne hors de la base |
| `societe_id` | bigint | non | — | société de la ligne |
| `fournisseur_id` | bigint | non | — | fiche fournisseur qui porte la pièce |
| `libelle` | varchar(150) | oui | — | libellé écrit par l'auteur |
| `fichier_nom` | varchar(255) | non | — | nom d'origine du fichier, nettoyé |
| `type_lu` | varchar(100) | non | — | type lu dans le contenu du fichier, jamais celui qu'annonce le navigateur |
| `taille_octets` | bigint | non | — | taille du fichier |
| `empreinte_sha256` | char(64) | non | — | empreinte SHA-256 de l'original |
| `chemin_original` | varchar(255) | non | — | original gardé octet pour octet (S26) |
| `chemin_affichage` | varchar(255) | oui | — | copie nettoyée pour l'affichage (S26) |
| `antivirus_le` | timestamptz | non | — | instant du contrôle antivirus qui n'a rien trouvé |
| `cree_par` | bigint | non | — | compte qui dépose la pièce |
| `cree_par_nom` | varchar(255) | non | — | nom du compte, figé au moment de l'acte |
| `archivee_le` | timestamptz | oui | — | instant de l'archivage |
| `archivee_par` | bigint | oui | — | compte qui archive la pièce |
| `created_at` | timestamptz | non | — | instant de l'inscription |

- Unicités : 
  - (uuid)
  - (societe_id, id)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, fournisseur_id) → fournisseurs (societe_id, id)
  - (societe_id, cree_par) → users (societe_id, id)
  - (societe_id, archivee_par) → users (societe_id, id)
- Contraintes : 
  - `pieces_jointes_fournisseurs_taille_positive` : `taille_octets > 0`
  - `pieces_jointes_fournisseurs_empreinte_lisible` : `empreinte_sha256 ~ '^[0-9a-f]{64}$'`
  - `pieces_jointes_fournisseurs_archivage_complet` : `(archivee_le IS NULL) = (archivee_par IS NULL)`
- Déclencheurs : 
  - `pieces_jointes_fournisseurs_sans_suppression_delete`
  - `pieces_jointes_fournisseurs_sans_suppression_truncate`
  - `pieces_jointes_fournisseurs_archivee_le_figee`
  - `pieces_jointes_fournisseurs_contenu_jamais_modifie`
  - `pieces_jointes_fournisseurs_jamais_ecrites_par_un_comptable`
- Ce que font ses déclencheurs : 
  - `pieces_jointes_fournisseurs_contenu_jamais_modifie` : refuse toute modification hors la pose unique de archivee_le et archivee_par : le fichier et son empreinte ne changent jamais.
  - `pieces_jointes_fournisseurs_jamais_ecrites_par_un_comptable` : refuse toute écriture d'un compte d'un cabinet ou d'un expert-comptable déclaré, comme fournisseurs_jamais_ecrits_par_un_comptable (RG-M18-07).

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'pieces_jointes_fournisseurs' where not exists (select 1 from pg_constraint c where c.conrelid = 'pieces_jointes_fournisseurs'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Compte cité
select t.id from pieces_jointes_fournisseurs t join users u on u.id = t.cree_par where (u.societe_id <> t.societe_id or u.role_societe = 'expert_comptable');
-- Compte cité
select t.id from pieces_jointes_fournisseurs t join users u on u.id = t.archivee_par where (u.societe_id <> t.societe_id or u.role_societe = 'expert_comptable');
-- Référence entre lignes
select t.id from pieces_jointes_fournisseurs t join fournisseurs r on r.id = t.fournisseur_id where r.societe_id <> t.societe_id;
```
