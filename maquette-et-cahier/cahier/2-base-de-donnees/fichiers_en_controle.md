# `fichiers_en_controle`

- Partie : [2 · Vérification de la société et journal d'audit](partie-02-verification-et-audit.md)
- Niveau : Établissement
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : étude de la partie 20 : l'envoi d'un fichier de la pièce ou d'un document joint d'un achat ou d'un avoir fournisseur, de son dépôt à la fin de ses contrôles, le fichier refusé effacé aussitôt, la ligne effacée après 30 jours (D5, M20.43, M20.48)

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : FichierEnControle · BelongsToEtablissement
- État : nouvelle
- Source : étude de la partie 20 (D5, M20.43, M20.48) ; `emails-audit-fichiers.md`, « Fichiers reçus » ; `caisse-et-clotures.md`, « Conservation et effacements » ; `cahier/4`, R324
- Rôle : Un fichier envoyé dans un établissement, en attente de ses contrôles (type lu dans son contenu, antivirus, conversion d'un HEIC, contrôle d'un PDF, empreinte) dans une zone hors de toute pièce, lisible par personne ; accepté, il devient une ligne de `pieces_fournisseur` ; refusé, son fichier s'efface aussitôt.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — | unique : l'écran de dépôt suit son envoi par lui |
| `etablissement_id` | bigint | non | — | établissement du document visé |
| `societe_id` | bigint | non | — | société de son établissement, que tient la clé (societe_id, etablissement_id) |
| `facture_achat_id` | bigint | oui | — | facture d'achat visée, relue dans l'établissement à l'acceptation |
| `avoir_fournisseur_id` | bigint | oui | — | avoir fournisseur visé, relu de même |
| `role` | varchar(20) | non | — | piece ou document_joint, comme dans `pieces_fournisseur` |
| `libelle` | varchar(30) | oui | — | libellé d'un document joint |
| `envoi` | uuid | non | — | les fichiers d'un même envoi, dix au plus |
| `ordre` | smallint | non | — | rang du fichier dans l'envoi |
| `facture_papier` | boolean | non | false | case « C'est une facture papier » |
| `copie_lisible` | boolean | non | false | page oubliée ou copie lisible d'un document validé |
| `nom` | varchar(255) | non | — | nom réécrit, sans caractère invisible |
| `taille` | integer | non | — | taille en octets |
| `empreinte` | char(64) | oui | — | empreinte SHA-256, calculée par le contrôle |
| `chemin_zone` | varchar(255) | oui | — | clé tirée au hasard du fichier dans la zone de contrôle ; vidée à l'acceptation (le fichier rejoint l'espace de la société) comme au refus (le fichier s'efface) |
| `etat` | varchar(20) | non | en_controle | en_controle, accepte ou refuse |
| `raison_refus` | varchar(40) | oui | — | type, taille, nombre, pdf_dangereux, antivirus, controle_indisponible, heic_non_converti ou fichier_en_double |
| `piece_fournisseur_id` | bigint | oui | — | fichier de la pièce né de l'acceptation |
| `jeton` | char(64) | non | — | secret : empreinte du jeton de la demande, liée à son contenu |
| `ajoutee_par` | bigint | non | — | compte qui a envoyé le fichier |
| `ajoutee_par_nom` | varchar(255) | non | — | nom du compte, figé au moment de l'acte |
| `envoye_le` | timestamptz | non | — | instant de l'arrivée dans la zone de contrôle (UTC) |
| `termine_le` | timestamptz | oui | — | instant de l'acceptation ou du refus |

- Unicités : 
  - (uuid)
  - (etablissement_id, id)
  - (envoi, ordre)
- Clés étrangères : 
  - (societe_id, etablissement_id) → etablissements (societe_id, id)
  - (societe_id, ajoutee_par) → users (societe_id, id)
  - (etablissement_id, facture_achat_id) → factures_achat (etablissement_id, id)
  - (etablissement_id, avoir_fournisseur_id) → avoirs_fournisseur (etablissement_id, id)
  - (etablissement_id, piece_fournisseur_id) → pieces_fournisseur (etablissement_id, id)
- Contraintes : 
  - `fichiers_en_controle_un_seul_document` : `(facture_achat_id IS NULL) <> (avoir_fournisseur_id IS NULL)`
  - `fichiers_en_controle_etat_connu` : `etat IN ('en_controle', 'accepte', 'refuse') AND (etat = 'en_controle') = (termine_le IS NULL) AND (etat = 'accepte') = (piece_fournisseur_id IS NOT NULL) AND (etat = 'refuse') = (raison_refus IS NOT NULL) AND (etat = 'en_controle' OR chemin_zone IS NULL)`
  - `fichiers_en_controle_role_connu` : `role IN ('piece', 'document_joint') AND (role = 'document_joint') = (libelle IS NOT NULL)`
  - `fichiers_en_controle_ordre_de_l_envoi` : `ordre BETWEEN 1 AND 10`
- Déclencheurs : 
  - `fichiers_en_controle_auteur_de_l_etablissement`
  - `fichiers_en_controle_etat_une_fois`
  - `fichiers_en_controle_effaces_apres_30_jours`
- Ce que font ses déclencheurs : 
  - `fichiers_en_controle_auteur_de_l_etablissement` : refuse un auteur qui n'est pas un compte de la société de l'établissement, ou qui est un compte d'un cabinet ou un expert-comptable déclaré, comme `pieces_fournisseur_auteur_de_l_etablissement`.
  - `fichiers_en_controle_etat_une_fois` : seul passe, une fois, « en_controle » à « accepte » ou à « refuse », avec ses colonnes ; rien d'autre ne change.
  - `fichiers_en_controle_effaces_apres_30_jours` : refuse la suppression d'une ligne en contrôle ou terminée depuis moins de 30 jours ; la fonction unique des effacements les efface ensuite (`caisse-et-clotures.md`, « Conservation et effacements »).
- Index : partiel (envoye_le) où etat = 'en_controle', pour la vérification de nuit qu'aucun fichier n'attend plus d'une heure ; l'écran de dépôt relit ses seuls envois sur (uuid), pour leur seul auteur, pas plus d'une fois toutes les deux secondes (`developpement.md`, « Pièces et fournisseurs »).
- Le fichier en contrôle n'est lisible par personne, ni téléchargeable ; un antivirus muet deux minutes refuse l'envoi ; le refus s'inscrit au journal d'audit de la société (nom réécrit, taille, empreinte, raison, auteur, instant), jamais le fichier. Un document ne se valide pas tant qu'un de ses fichiers est en contrôle. Rien ne s'envoie dans une société suspendue, résiliée ou révoquée.

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'fichiers_en_controle' where not exists (select 1 from pg_constraint c where c.conrelid = 'fichiers_en_controle'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from fichiers_en_controle t join factures_achat r on r.id = t.facture_achat_id where r.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from fichiers_en_controle t join avoirs_fournisseur r on r.id = t.avoir_fournisseur_id where r.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from fichiers_en_controle t join pieces_fournisseur r on r.id = t.piece_fournisseur_id where r.etablissement_id <> t.etablissement_id;
-- Compte cité
select t.id from fichiers_en_controle t join etablissements e on e.id = t.etablissement_id join users u on u.id = t.ajoutee_par where u.societe_id <> e.societe_id or u.role_societe = 'expert_comptable';
-- Établissement dans la société de la ligne
select t.id from fichiers_en_controle t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
-- Aucun fichier n'attend ses contrôles plus d'une heure
select t.id from fichiers_en_controle t where t.etat = 'en_controle' and t.envoye_le < now() - interval '1 hour';
```
