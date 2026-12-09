# `pieces_jointes`

- Partie : [5 · Clients, produits, services, fournisseurs](partie-05-clients-produits-fournisseurs.md)
- Niveau : Établissement
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : Étape 8 (L79) ; module 20 de la maquette : pièce jointe d'une fiche ou d'un document, isolée par établissement

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : PieceJointe · BelongsToEtablissement
- État : nouvelle
- Source : Étape 8 (L79) ; module 20 de la maquette : pièce jointe d'une fiche ou d'un document, isolée par établissement
- Rôle : Une pièce jointe d'une fiche (client, produit) ou d'un document (devis, facture, avoir, facture d'achat, avoir fournisseur) d'un établissement : un seul porteur, l'original gardé octet pour octet.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — | unique : désigne la ligne hors de la base |
| `etablissement_id` | bigint | non | — | établissement de la ligne |
| `societe_id` | bigint | non | — | société de son établissement, que tient la clé (societe_id, etablissement_id) : elle lie chaque compte cité à cette société |
| `client_id` | bigint | oui | — | fiche client qui porte la pièce |
| `produit_id` | bigint | oui | — | fiche produit qui porte la pièce |
| `devis_id` | bigint | oui | — | devis qui porte la pièce |
| `facture_id` | bigint | oui | — | facture qui porte la pièce |
| `avoir_id` | bigint | oui | — | avoir qui porte la pièce |
| `facture_achat_id` | bigint | oui | — | facture d'achat qui porte la pièce |
| `avoir_fournisseur_id` | bigint | oui | — | avoir fournisseur qui porte la pièce |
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
| `effacee_le` | timestamptz | oui | — | effacement du fichier d'une pièce d'une fiche client anonymisée (DP1) ; la ligne reste |
| `created_at` | timestamptz | non | — | instant de l'inscription |

- Unicités : 
  - (uuid)
  - (etablissement_id, id)
- Clés étrangères : 
  - (societe_id, etablissement_id) → etablissements (societe_id, id)
  - (societe_id, cree_par) → users (societe_id, id)
  - (societe_id, archivee_par) → users (societe_id, id)
  - (etablissement_id, client_id) → clients (etablissement_id, id)
  - (etablissement_id, produit_id) → produits (etablissement_id, id)
  - (etablissement_id, devis_id) → devis (etablissement_id, id)
  - (etablissement_id, facture_id) → factures (etablissement_id, id)
  - (etablissement_id, avoir_id) → avoirs (etablissement_id, id)
  - (etablissement_id, facture_achat_id) → factures_achat (etablissement_id, id)
  - (etablissement_id, avoir_fournisseur_id) → avoirs_fournisseur (etablissement_id, id)
- Contraintes : 
  - `pieces_jointes_un_porteur` : `num_nonnulls(client_id, produit_id, devis_id, facture_id, avoir_id, facture_achat_id, avoir_fournisseur_id) = 1`
  - `pieces_jointes_taille_positive` : `taille_octets > 0`
  - `pieces_jointes_empreinte_lisible` : `empreinte_sha256 ~ '^[0-9a-f]{64}$'`
  - `pieces_jointes_effacement_d_une_fiche_client` : `effacee_le IS NULL OR client_id IS NOT NULL`
  - `pieces_jointes_archivage_complet` : `(archivee_le IS NULL) = (archivee_par IS NULL)`
- Déclencheurs : 
  - `pieces_jointes_sans_suppression_delete`
  - `pieces_jointes_sans_suppression_truncate`
  - `pieces_jointes_archivee_le_figee`
  - `pieces_jointes_effacee_le_figee`
  - `pieces_jointes_contenu_jamais_modifie`
  - `pieces_jointes_auteur_de_l_etablissement`
  - `pieces_jointes_document_emis_garde`
- Ce que font ses déclencheurs : 
  - `pieces_jointes_contenu_jamais_modifie` : refuse toute modification hors la pose unique de archivee_le et archivee_par, ou de effacee_le avec chemin_affichage vidé : le fichier et son empreinte ne changent jamais.
  - `pieces_jointes_auteur_de_l_etablissement` : refuse un auteur qui n'est pas un compte de la société de l'établissement, ou qui est un compte d'un cabinet ou un expert-comptable déclaré.
  - `pieces_jointes_document_emis_garde` : refuse l'archivage et l'effacement d'une pièce d'un document émis ou validé (facture, avoir, devis émis, facture d'achat ou avoir fournisseur validés) : elle se garde 10 ans avec lui.

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'pieces_jointes' where not exists (select 1 from pg_constraint c where c.conrelid = 'pieces_jointes'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Compte cité
select t.id from pieces_jointes t join etablissements e on e.id = t.etablissement_id join users u on u.id = t.cree_par where u.societe_id <> e.societe_id or u.role_societe = 'expert_comptable';
-- Compte cité
select t.id from pieces_jointes t join etablissements e on e.id = t.etablissement_id join users u on u.id = t.archivee_par where u.societe_id <> e.societe_id or u.role_societe = 'expert_comptable';
-- Compte cité : un membre l'est de cet établissement
select t.id from pieces_jointes t join affectations a on a.user_id = t.cree_par and a.role is not null where a.etablissement_id <> t.etablissement_id;
-- Compte cité : un membre l'est de cet établissement
select t.id from pieces_jointes t join affectations a on a.user_id = t.archivee_par and a.role is not null where a.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from pieces_jointes t join clients r on r.id = t.client_id where r.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from pieces_jointes t join produits r on r.id = t.produit_id where r.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from pieces_jointes t join devis r on r.id = t.devis_id where r.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from pieces_jointes t join factures r on r.id = t.facture_id where r.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from pieces_jointes t join avoirs r on r.id = t.avoir_id where r.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from pieces_jointes t join factures_achat r on r.id = t.facture_achat_id where r.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from pieces_jointes t join avoirs_fournisseur r on r.id = t.avoir_fournisseur_id where r.etablissement_id <> t.etablissement_id;
-- Établissement dans la société de la ligne
select t.id from pieces_jointes t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
```
