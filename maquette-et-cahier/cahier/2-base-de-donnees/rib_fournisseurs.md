# `rib_fournisseurs`

- Partie : [5 · Clients, produits, services, fournisseurs](partie-05-clients-produits-fournisseurs.md)
- Niveau : Société
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : étude de la partie 20 : le compte bancaire d'un fournisseur et son historique, IBAN chiffré avec ses quatre derniers caractères et une empreinte à clé propre à la société, confirmation par le propriétaire d'un compte saisi par un administrateur (D4, Q20.4 a, Q20.5 a, C20.3, C20.4, M20.46)

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Société · portée `SOCIETE`
- Modèle et scope : CompteBancaireFournisseur · BelongsToSociete
- État : nouvelle
- Source : étude de la partie 20 (D4, Q20.4 a, Q20.5 a, C20.3, C20.4, M20.46) ; `catalogue.md`, « Clients, produits, fournisseurs » (contact, compte bancaire et documents d'un fournisseur) ; `cahier/4`, R323 et R325 ; reprend, corrigée, la table du plan à 26 modules (`iban` en clair et `rib_fournisseurs_cle_iban_juste` remplacés)
- Rôle : Un compte bancaire d'un fournisseur de la société, en cours, à confirmer, remplacé ou refusé : une ligne par compte enregistré, jamais réécrite, l'historique de la fiche se lisant dans ses lignes.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — | unique : désigne le compte hors de la base |
| `societe_id` | bigint | non | — | société du fournisseur |
| `fournisseur_id` | bigint | non | — | fiche du fournisseur |
| `titulaire` | varchar(150) | non | — | titulaire écrit tel que sur le RIB |
| `iban_chiffre` | text | oui | — | secret : IBAN chiffré par la clé de l'application, déchiffré seulement par « Afficher l'IBAN », journalisé, et par la relecture de nuit de sa clé ; nul une fois effacé, dix ans après le remplacement ou le refus du compte |
| `iban_fin` | char(4) | non | — | quatre derniers caractères, affichés, gardés après l'effacement |
| `iban_pays` | char(2) | non | — | pays de l'IBAN, dans la liste des pays qui l'utilisent |
| `iban_empreinte` | char(64) | non | — | secret : HMAC-SHA256 de l'IBAN par une clé dérivée de la clé de l'application et de l'uuid de la société, qui sert seule à comparer, jamais d'une société à l'autre |
| `bic` | varchar(11) | oui | — | BIC facultatif, sa forme contrôlée |
| `statut` | varchar(20) | non | — | a_confirmer, en_cours, remplace ou refuse |
| `confirme_par_appel` | boolean | non | — | case « J'ai confirmé ce compte par un appel au fournisseur, à un numéro que je connaissais avant ce message. », cochée à l'enregistrement et de nouveau à la confirmation |
| `piece_jointe_id` | bigint | oui | — | RIB reçu en fichier, joint à la fiche avec ce compte |
| `enregistre_par` | bigint | non | — | propriétaire ou administrateur coché « Gérer les fournisseurs de la société » qui a saisi le compte |
| `enregistre_par_nom` | varchar(255) | non | — | nom du compte, figé au moment de l'acte |
| `enregistre_le` | timestamptz | non | — | instant de la saisie (UTC) |
| `confirme_par` | bigint | oui | — | propriétaire qui a confirmé le compte ; le propriétaire lui-même quand il l'a saisi |
| `confirme_par_nom` | varchar(255) | oui | — | nom du propriétaire, figé au moment de l'acte |
| `confirme_le` | timestamptz | oui | — | instant où le compte est passé en cours |
| `refuse_par` | bigint | oui | — | propriétaire qui a refusé le compte |
| `refuse_par_nom` | varchar(255) | oui | — | nom du propriétaire, figé au moment de l'acte |
| `refuse_le` | timestamptz | oui | — | instant du refus |
| `motif_refus` | varchar(255) | oui | — | motif écrit du refus |
| `remplace_le` | timestamptz | oui | — | instant où un autre compte est passé en cours à sa place |
| `remplace_par_id` | bigint | oui | — | compte qui le remplace |
| `iban_efface_le` | timestamptz | oui | — | instant de l'effacement de l'IBAN chiffré |
| `updated_at` | timestamptz | oui | — | dernière écriture (passage de statut) |

- Unicités : 
  - (uuid)
  - (societe_id, id)
  - rib_fournisseurs_un_en_cours : (fournisseur_id) où statut = 'en_cours'
  - rib_fournisseurs_un_a_confirmer : (fournisseur_id) où statut = 'a_confirmer'
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, fournisseur_id) → fournisseurs (societe_id, id)
  - (societe_id, enregistre_par) → users (societe_id, id)
  - (societe_id, confirme_par) → users (societe_id, id)
  - (societe_id, refuse_par) → users (societe_id, id)
  - (societe_id, remplace_par_id) → rib_fournisseurs (societe_id, id)
  - (societe_id, piece_jointe_id) → pieces_jointes_fournisseurs (societe_id, id)
- Contraintes : 
  - `rib_fournisseurs_statut_connu` : `statut IN ('a_confirmer', 'en_cours', 'remplace', 'refuse')`
  - `rib_fournisseurs_forme` : `iban_fin ~ '^[0-9A-Z]{4}$' AND iban_pays ~ '^[A-Z]{2}$' AND iban_empreinte ~ '^[0-9a-f]{64}$' AND (bic IS NULL OR bic ~ '^[A-Z]{6}[A-Z0-9]{2}([A-Z0-9]{3})?$') AND titulaire ~ '\S'`
  - `rib_fournisseurs_appel_confirme` : `confirme_par_appel`
  - `rib_fournisseurs_etats_coherents` : `(statut = 'a_confirmer' AND confirme_le IS NULL AND refuse_le IS NULL AND remplace_le IS NULL) OR (statut = 'en_cours' AND confirme_le IS NOT NULL AND confirme_par IS NOT NULL AND confirme_par_nom IS NOT NULL AND refuse_le IS NULL AND remplace_le IS NULL) OR (statut = 'remplace' AND confirme_le IS NOT NULL AND remplace_le IS NOT NULL AND remplace_par_id IS NOT NULL AND refuse_le IS NULL) OR (statut = 'refuse' AND confirme_le IS NULL AND refuse_le IS NOT NULL AND refuse_par IS NOT NULL AND refuse_par_nom IS NOT NULL AND motif_refus ~ '\S' AND remplace_le IS NULL)`
  - `rib_fournisseurs_iban_efface` : `(iban_efface_le IS NULL) = (iban_chiffre IS NOT NULL) AND (iban_efface_le IS NULL OR statut IN ('remplace', 'refuse'))`
- Déclencheurs : 
  - `rib_fournisseurs_jamais_ecrits_par_un_comptable`
  - `rib_fournisseurs_passages_permis`
  - `rib_fournisseurs_jamais_effaces`
- Ce que font ses déclencheurs : 
  - `rib_fournisseurs_jamais_ecrits_par_un_comptable` : refuse toute écriture d'un compte d'un cabinet ou de l'expert-comptable déclaré, comme `fournisseurs_jamais_ecrits_par_un_comptable` (RG-M18-07).
  - `rib_fournisseurs_passages_permis` : une ligne naît « a_confirmer », saisie par un administrateur, ou « en_cours », saisie et confirmée par le propriétaire ; seuls passent ensuite « a_confirmer » à « en_cours » ou à « refuse », par le propriétaire de la société au moment du geste (`users.role_societe` = 'proprietaire', relu dans la transaction ; une transmission de la propriété ne touche pas les lignes déjà écrites), et « en_cours » à « remplace », dans la transaction où un autre compte du même fournisseur passe en cours ; rien d'autre ne change, hors l'effacement de l'IBAN chiffré, une fois, dix ans après le remplacement ou le refus. Elle remplace `rib_fournisseurs_cle_iban_juste` du plan, qui ne peut plus lire la clé d'un IBAN chiffré (C20.4).
  - `rib_fournisseurs_jamais_effaces` : refuse toute suppression : l'historique des comptes se garde dix ans.
- Index : partiel (societe_id) où statut = 'a_confirmer', pour le groupe « À confirmer » de la carte « Comptes bancaires à vérifier » ; (societe_id, iban_empreinte), pour l'avertissement d'un IBAN déjà celui d'un autre fournisseur et pour « Comparer un IBAN » ; la liste des fournisseurs sans compte se lit par `NOT EXISTS` sur rib_fournisseurs_un_en_cours (`developpement.md`, « Pièces et fournisseurs »).
- La clé de l'IBAN (reste de la division par 97 égal à 1) se contrôle dans l'application avant le chiffrement ; la base contrôle ce qu'elle peut lire (forme, une seule ligne en cours, passages de statut) ; une tâche de nuit, filtrée par société, déchiffre et relit chaque clé et signale à l'éditeur toute ligne fausse, sans l'écrire dans un journal. Le pays de l'IBAN se contrôle de même dans l'application, sur la liste des pays qui utilisent l'IBAN.
- Chaque enregistrement, confirmation et refus porte son jeton, envoie un e-mail au propriétaire et s'inscrit au journal d'audit de la société avec les quatre derniers caractères seulement ; « Afficher l'IBAN » s'y inscrit sans jeton (`paiements-et-avoirs.md`, « Demandes répétées »). Aucun écran d'un établissement, aucun compte d'un cabinet ni l'expert-comptable déclaré ne lit cette table (`isolation-et-lectures.md`).
- La comparaison du compte de paiement d'une facture reçue (BT-84) lit `iban_empreinte` du compte en cours de la fiche ; ses colonnes (`compte_paiement_different`, `compte_paiement_fin`, `compte_verifie_le`) et son index partiel (societe_id, etablissement_id) des factures non vérifiées vont dans la table des factures reçues de la partie 9, que ce dossier ne décrit pas encore (M20.42).

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'rib_fournisseurs' where not exists (select 1 from pg_constraint c where c.conrelid = 'rib_fournisseurs'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from rib_fournisseurs t join fournisseurs r on r.id = t.fournisseur_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from rib_fournisseurs t join rib_fournisseurs r on r.id = t.remplace_par_id where r.societe_id <> t.societe_id or r.fournisseur_id <> t.fournisseur_id;
-- Référence entre lignes
select t.id from rib_fournisseurs t join pieces_jointes_fournisseurs r on r.id = t.piece_jointe_id where r.societe_id <> t.societe_id or r.fournisseur_id <> t.fournisseur_id;
-- Compte cité
select t.id from rib_fournisseurs t join users u on u.id = t.enregistre_par where (u.societe_id <> t.societe_id or u.role_societe = 'expert_comptable');
-- Compte cité
select t.id from rib_fournisseurs t join users u on u.id = t.confirme_par where (u.societe_id <> t.societe_id or u.role_societe = 'expert_comptable');
-- Compte cité
select t.id from rib_fournisseurs t join users u on u.id = t.refuse_par where (u.societe_id <> t.societe_id or u.role_societe = 'expert_comptable');
-- Un seul compte en cours et un seul à confirmer par fournisseur
select t.fournisseur_id from rib_fournisseurs t where t.statut in ('en_cours', 'a_confirmer') group by t.fournisseur_id, t.statut having count(*) > 1;
```
