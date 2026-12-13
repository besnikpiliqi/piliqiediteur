# `pieces_jointes_fournisseurs`

- Partie : [5 · Clients, produits, services, fournisseurs](partie-05-clients-produits-fournisseurs.md)
- Niveau : Société
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : étude de la partie 20 : les documents de la fiche d'un fournisseur (RIB reçu, attestation, conditions générales, catalogue), dans l'espace de la société seulement, gardés dix ans, retirés sans être effacés (Q20.1 a, D4, M20.45)

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Société · portée `SOCIETE`
- Modèle et scope : DocumentFournisseur · BelongsToSociete
- État : nouvelle
- Source : étude de la partie 20 (Q20.1 a, Q20.5 a, D4, M20.45) ; `catalogue.md`, « Clients, produits, fournisseurs » (contact, compte bancaire et documents d'un fournisseur) ; `emails-audit-fichiers.md`, « Fichiers reçus » ; reprend, corrigée, la table du plan à 26 modules
- Rôle : Un document joint à la fiche d'un fournisseur de la société, dans l'espace de la société, par le propriétaire ou l'administrateur coché « Gérer les fournisseurs de la société » : le fichier reçu tel quel, avec son empreinte et l'instant de sa réception, gardé dix ans, même retiré.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — | unique : désigne le document hors de la base |
| `societe_id` | bigint | non | — | société du fournisseur |
| `fournisseur_id` | bigint | non | — | fiche du fournisseur |
| `role` | varchar(30) | non | — | releve_identite_bancaire (RIB reçu, dont le téléchargement s'inscrit au journal d'audit comme un affichage de l'IBAN) ou document |
| `libelle` | varchar(30) | non | — | rib, attestation, conditions_generales, catalogue ou autre |
| `envoi` | uuid | non | — | les fichiers d'un même envoi de la fenêtre de dépôt |
| `nom` | varchar(255) | non | — | nom d'origine du fichier, réécrit avec l'extension de son type |
| `type_mime` | varchar(30) | non | — | type lu dans le contenu de l'original |
| `taille` | integer | non | — | taille de l'original en octets |
| `empreinte` | char(64) | non | — | empreinte SHA-256 de l'original |
| `chemin_original` | varchar(255) | non | — | clé tirée au hasard de l'original, gardé octet pour octet dans l'espace de la société |
| `chemin_affichage` | varchar(255) | oui | — | clé tirée au hasard de la copie d'affichage (copie nettoyée d'une photo, JPEG d'un HEIC) |
| `analysee_le` | timestamptz | non | — | instant du contrôle antivirus qui n'a rien trouvé, avant l'enregistrement |
| `recu_le` | timestamptz | non | — | instant de la réception (UTC) |
| `ajoutee_par` | bigint | non | — | propriétaire ou administrateur coché qui a joint le document |
| `ajoutee_par_nom` | varchar(255) | non | — | nom du compte, figé au moment de l'acte |
| `retiree_le` | timestamptz | oui | — | instant du retrait ; le document reste gardé, marqué « Retiré » |
| `retiree_par` | bigint | oui | — | compte qui a retiré le document |
| `retiree_par_nom` | varchar(255) | oui | — | nom de ce compte, figé au moment de l'acte |
| `updated_at` | timestamptz | oui | — | dernière écriture (marque du retrait) |

- Unicités : 
  - (uuid)
  - (societe_id, id)
  - (fournisseur_id, empreinte)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, fournisseur_id) → fournisseurs (societe_id, id)
  - (societe_id, ajoutee_par) → users (societe_id, id)
  - (societe_id, retiree_par) → users (societe_id, id)
- Contraintes : 
  - `pieces_jointes_fournisseurs_role_connu` : `role IN ('releve_identite_bancaire', 'document') AND libelle IN ('rib', 'attestation', 'conditions_generales', 'catalogue', 'autre') AND (role = 'releve_identite_bancaire') = (libelle = 'rib')`
  - `pieces_jointes_fournisseurs_taille_positive` : `taille > 0`
  - `pieces_jointes_fournisseurs_empreinte_lisible` : `empreinte ~ '^[0-9a-f]{64}$'`
  - `pieces_jointes_fournisseurs_nom_ecrit` : `nom ~ '\S'`
  - `pieces_jointes_fournisseurs_retrait_complet` : `(retiree_le IS NULL AND retiree_par IS NULL AND retiree_par_nom IS NULL) OR (retiree_le IS NOT NULL AND retiree_par IS NOT NULL AND retiree_par_nom IS NOT NULL)`
- Déclencheurs : 
  - `pieces_jointes_fournisseurs_jamais_ecrites_par_un_comptable`
  - `pieces_jointes_fournisseurs_jamais_effacees`
  - `pieces_jointes_fournisseurs_jamais_modifiees`
- Ce que font ses déclencheurs : 
  - `pieces_jointes_fournisseurs_jamais_ecrites_par_un_comptable` : refuse toute écriture d'un compte d'un cabinet ou de l'expert-comptable déclaré (RG-M18-07) ; un comptable ne lit jamais les documents d'une fiche (`cabinets.md`).
  - `pieces_jointes_fournisseurs_jamais_effacees` : refuse toute suppression : un document retiré reste gardé dix ans.
  - `pieces_jointes_fournisseurs_jamais_modifiees` : refuse toute modification, hors la marque du retrait, posée une seule fois.
- Index : (fournisseur_id, recu_le), pour la section « Documents » de la fiche (`developpement.md`, « Pièces et fournisseurs »).
- Seuls le propriétaire et l'administrateur coché « Gérer les fournisseurs de la société » joignent, lisent, téléchargent et retirent un document, dans l'espace de la société, jamais dans un établissement ; l'action relit la fiche dans la société active avant d'écrire. Le fichier n'est écrit ici qu'une fois accepté par ses contrôles ; jusque-là, il attend dans `fichiers_en_controle_societe` (R324). Le dépôt et le retrait portent chacun leur jeton et s'inscrivent au journal d'audit de la société, sans le contenu du fichier.
- Rien ne se joint dans une société suspendue, résiliée ou révoquée, en lecture seule (`societe-et-etablissements.md`).

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'pieces_jointes_fournisseurs' where not exists (select 1 from pg_constraint c where c.conrelid = 'pieces_jointes_fournisseurs'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from pieces_jointes_fournisseurs t join fournisseurs r on r.id = t.fournisseur_id where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from pieces_jointes_fournisseurs t join users u on u.id = t.ajoutee_par where (u.societe_id <> t.societe_id or u.role_societe = 'expert_comptable');
-- Compte cité
select t.id from pieces_jointes_fournisseurs t join users u on u.id = t.retiree_par where (u.societe_id <> t.societe_id or u.role_societe = 'expert_comptable');
```
