# `pieces_fournisseur`

- Partie : [7 · Achats et stock](partie-07-achats-et-stock.md)
- Niveau : Établissement
- Nom dans le code existant : `pieces_fournisseur`
- Migration existante : `database/migrations/2026_10_07_100009_create_pieces_fournisseur_table.php`
- État : à changer
- Ce qui change : nouvelle garde d'auteur ; étude de la partie 20 : plusieurs fichiers dans leur ordre, documents joints (`role`, `libelle`), original et copie d'affichage, instant de réception non nul, fichier retiré ou remplacé gardé et marqué au lieu d'être effacé (D1, D2, C20.1, C20.9, M20.45, M20.47) ; étude de la partie 21 : les fichiers d'un brouillon supprimé s'effacent avec lui (`pieces_fournisseur_effacees_avec_leur_brouillon_seulement`)
- Voir aussi : [Revue des tables qui ouvraient les établissements au cabinet et à l'expert-comptable](partie-03-cabinet-et-dossiers.md)

## Description

- Ancien nom : `pieces_fournisseur`
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : PieceDuFournisseur · BelongsToEtablissement
- État : à changer : nouvelle garde d'auteur ; étude de la partie 20 (D1, D2, C20.1, C20.9, M20.45, M20.47) ; étude de la partie 21 (brouillon supprimé)
- Source : `achats-et-stock.md`, « Achats et stock » (pièce du fournisseur, pièce en plusieurs fichiers, documents joints, même fichier) ; `emails-audit-fichiers.md`, « Fichiers reçus » ; `cahier/4`, S26, R320, R321, R324
- Rôle : Un fichier de la pièce du fournisseur d'une facture d'achat ou d'un avoir fournisseur de l'établissement, ou un document joint à côté d'elle (bon de commande, bon de livraison, procès-verbal de réception, échange) : l'original reçu tel quel, avec son empreinte et l'instant de sa réception, gardé dix ans, même retiré ou remplacé dans un brouillon, hors la suppression du brouillon, qui l'efface avec lui (`caisse-et-clotures.md`, « Seules s'effacent » ; étude de la partie 21).

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — | unique : désigne le fichier hors de la base |
| `etablissement_id` | bigint | non | — | établissement du document |
| `societe_id` | bigint | non | — | société de son établissement, que tient la clé (societe_id, etablissement_id) : elle lie chaque compte cité à cette société |
| `facture_achat_id` | bigint | oui | — | facture d'achat du fichier |
| `avoir_fournisseur_id` | bigint | oui | — | avoir fournisseur du fichier |
| `role` | varchar(20) | non | piece | `piece` (un fichier de la pièce du fournisseur) ou `document_joint` (un document à côté d'elle, jamais à sa place) |
| `libelle` | varchar(30) | oui | — | libellé d'un document joint : bon_de_commande, bon_de_livraison, proces_verbal_reception, echange_fournisseur ou autre ; nul pour un fichier de la pièce |
| `ordre` | smallint | non | — | rang du fichier dans la pièce ou parmi les documents joints, à partir de 1 |
| `envoi` | uuid | non | — | les fichiers d'un même envoi de la fenêtre de dépôt |
| `facture_papier` | boolean | non | false | PDF des photos d'une facture papier, rangées sans traitement de l'image, avec son empreinte et son horodatage (case « C'est une facture papier ») |
| `copie_lisible` | boolean | non | false | copie lisible ou page oubliée ajoutée après la validation, sans rien remplacer |
| `nom` | varchar(255) | non | — | nom d'origine du fichier, réécrit avec l'extension de son type |
| `type_mime` | varchar(30) | non | — | type lu dans le contenu de l'original, jamais celui qu'annonce le navigateur |
| `taille` | integer | non | — | taille de l'original en octets |
| `empreinte` | varchar(64) | non | — | empreinte SHA-256 de l'original |
| `chemin_original` | varchar(255) | non | — | clé tirée au hasard de l'original, gardé octet pour octet dans l'espace de la société ; ne dit ni la société, ni l'établissement, ni le document |
| `chemin_affichage` | varchar(255) | oui | — | clé tirée au hasard de la copie d'affichage (copie nettoyée d'une photo, JPEG d'un HEIC), qui s'ajoute à l'original, jamais à sa place |
| `empreinte_affichage` | char(64) | oui | — | empreinte SHA-256 de la copie d'affichage |
| `analysee_le` | timestamptz | non | — | instant du contrôle antivirus qui n'a rien trouvé, avant l'enregistrement |
| `bloquee_le` | timestamptz | oui | — | instant où le contrôle du téléchargement a bloqué le fichier |
| `menace` | varchar(255) | oui | — | menace trouvée par ce contrôle |
| `recu_le` | timestamptz | non | — | instant de la réception (UTC), gardé avec l'empreinte ; remplace `created_at`, qui était nul permis (C20.9) |
| `ajoutee_par` | bigint | oui | — | compte qui a joint le fichier ; nul pour un achat reçu par l'API ou par la plateforme agréée |
| `ajoutee_par_nom` | varchar(255) | oui | — | nom du compte, figé au moment de l'acte |
| `retiree_le` | timestamptz | oui | — | instant du retrait ou du remplacement dans un brouillon ; le fichier reste gardé |
| `retiree_par` | bigint | oui | — | compte qui a retiré ou remplacé le fichier |
| `retiree_par_nom` | varchar(255) | oui | — | nom de ce compte, figé au moment de l'acte |
| `remplacee_par_id` | bigint | oui | — | fichier qui remplace celui-ci |
| `updated_at` | timestamptz | oui | — | dernière écriture (marque du retrait) |

- Unicités : 
  - (uuid)
  - (etablissement_id, id)
  - (facture_achat_id, empreinte)
  - (avoir_fournisseur_id, empreinte)
- Clés étrangères : 
  - (societe_id, etablissement_id) → etablissements (societe_id, id)
  - (societe_id, ajoutee_par) → users (societe_id, id)
  - (societe_id, retiree_par) → users (societe_id, id)
  - (etablissement_id, facture_achat_id) → factures_achat (etablissement_id, id)
  - (etablissement_id, avoir_fournisseur_id) → avoirs_fournisseur (etablissement_id, id)
  - (etablissement_id, remplacee_par_id) → pieces_fournisseur (etablissement_id, id)
- Contraintes : 
  - `pieces_fournisseur_taille_au_moins_0` : `taille >= 0`
  - `pieces_fournisseur_role_connu` : `role IN ('piece', 'document_joint') AND (role = 'document_joint') = (libelle IS NOT NULL) AND (libelle IS NULL OR libelle IN ('bon_de_commande', 'bon_de_livraison', 'proces_verbal_reception', 'echange_fournisseur', 'autre')) AND (role = 'piece' OR NOT facture_papier)`
  - `pieces_fournisseur_ordre_positif` : `ordre >= 1`
  - `pieces_fournisseur_empreintes_lisibles` : `empreinte ~ '^[0-9a-f]{64}$' AND (empreinte_affichage IS NULL OR empreinte_affichage ~ '^[0-9a-f]{64}$') AND (chemin_affichage IS NULL) = (empreinte_affichage IS NULL)`
  - `pieces_fournisseur_nom_ecrit` : `nom ~ '\S'`
  - `pieces_fournisseur_retrait_complet` : `(retiree_le IS NULL AND retiree_par IS NULL AND retiree_par_nom IS NULL AND remplacee_par_id IS NULL) OR (retiree_le IS NOT NULL AND retiree_par_nom IS NOT NULL)`
  - `pieces_fournisseur_auteur_nomme` : `(ajoutee_par IS NULL) = (ajoutee_par_nom IS NULL)`
- Déclencheurs : 
  - `pieces_fournisseur_effacees_avec_leur_brouillon_seulement`
  - `pieces_fournisseur_jamais_modifiees`
  - `pieces_fournisseur_un_seul_document`
  - `pieces_fournisseur_auteur_de_l_etablissement`
- Ce que font ses déclencheurs : 
  - `pieces_fournisseur_effacees_avec_leur_brouillon_seulement` : refuse la suppression d'une ligne, sauf dans la transaction qui supprime son brouillon de facture d'achat ou d'avoir fournisseur, tous ses fichiers ensemble, retirés ou remplacés compris, chacun effacé du stockage après la transaction ; un fichier d'un achat ou d'un avoir validé ne s'efface jamais ; il remplace `pieces_fournisseur_jamais_effacees` (étude de la partie 20), qui refusait toute suppression et empêchait de supprimer un brouillon qui avait un fichier, et `pieces_fournisseur_effacees_d_un_brouillon_seulement`, qui laissait effacer un fichier seul : un fichier retiré ou remplacé d'un brouillon qui reste est marqué, jamais effacé (C20.1).
  - `pieces_fournisseur_jamais_modifiees` : refuse toute modification, hors la marque du retrait ou du remplacement (`retiree_le`, `retiree_par`, `retiree_par_nom`, `remplacee_par_id`), posée une seule fois, et seulement tant que la facture d'achat ou l'avoir fournisseur est un brouillon ; après la validation, rien ne se retire, et une page oubliée, une copie lisible ou un document joint s'ajoute en ligne nouvelle.
  - `pieces_fournisseur_un_seul_document` : refuse une ligne qui ne vise pas exactement un document, une facture d'achat ou un avoir fournisseur.
  - `pieces_fournisseur_auteur_de_l_etablissement` : refuse un auteur ou un compte qui retire qui n'est pas un compte de la société de l'établissement, ou qui est un collaborateur d'un cabinet ou un expert-comptable déclaré, pour un fichier de la pièce comme pour un document joint ; il reprend `pieces_jointes_auteur_de_l_etablissement` du plan à 26 modules (M20.45).
- Index : (facture_achat_id, role, ordre) et (avoir_fournisseur_id, role, ordre), pour lire les fichiers d'une pièce dans leur ordre ; (etablissement_id, empreinte), pour refuser le même fichier sur deux achats ou avoirs fournisseur de l'établissement (`developpement.md`, « Pièces et fournisseurs »).
- Décision du 7 décembre 2026 : pieces_fournisseur_auteur_de_l_etablissement refuse un auteur qui n'est pas un compte de la société de l'établissement, ou qui est un collaborateur d'un cabinet ou un expert-comptable déclaré ; elle remplace etablissements_ouverts_a_l_expert_comptable, qui laissait un comptable écrire dans un établissement ouvert.
- Écart de l'étude de la partie 20, tranché par l'étude de la partie 21 : un brouillon d'achat ou d'avoir fournisseur se supprime, comme le fait le code d'aujourd'hui (`SupprimerFactureAchatAction.php`, que L17 garde), et ses fichiers s'effacent avec lui, seule la trace de la suppression restant au journal d'audit de la société, sans le contenu d'un fichier ; les fichiers d'un achat ou d'un avoir validé se gardent dix ans, comme lui (`caisse-et-clotures.md`, « Seules s'effacent », ligne des fichiers d'une charge ou d'un brouillon supprimés ; `emails-audit-fichiers.md`, « Fichiers reçus » ; décision de Claude du 13/12/2026) ; de même pour une charge non validée (`pieces_de_charge.md`).
- S26 est tranché et écrit (`achats-et-stock.md`, « Achats et stock » ; `cahier/4`, S26 et R321) : l'original se garde tel qu'il est reçu, à côté de sa copie d'affichage ; la note « à revoir après l'étude des points de loi » se ferme.
- Le fichier n'est écrit ici qu'une fois accepté par ses contrôles, dans la transaction qui relit son document dans l'établissement ; jusque-là, il attend dans `fichiers_en_controle` (R324). Le dépôt, le retrait, le remplacement et l'ajout d'une copie lisible portent chacun leur jeton et s'inscrivent au journal d'audit de la société, sans le contenu du fichier (`paiements-et-avoirs.md`, « Demandes répétées »).
- Une pièce compte au plus dix fichiers actifs (non retirés) de rôle `piece`, et chaque envoi dix fichiers au plus ; l'action le contrôle dans la transaction qui relit le document.
- Le cabinet lié et l'expert-comptable déclaré lisent les fichiers et les documents joints acceptés avec l'achat, sous la même case, jamais un fichier en contrôle ni refusé (`isolation-cabinets.md`).

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'pieces_fournisseur' where not exists (select 1 from pg_constraint c where c.conrelid = 'pieces_fournisseur'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Compte cité
select t.id from pieces_fournisseur t join etablissements e on e.id = t.etablissement_id join users u on u.id = t.ajoutee_par where u.societe_id <> e.societe_id or u.role_societe = 'expert_comptable';
-- Compte cité
select t.id from pieces_fournisseur t join etablissements e on e.id = t.etablissement_id join users u on u.id = t.retiree_par where u.societe_id <> e.societe_id or u.role_societe = 'expert_comptable';
-- Compte cité : un membre l'est de cet établissement
select t.id from pieces_fournisseur t join affectations a on a.user_id = t.ajoutee_par and a.role is not null where a.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from pieces_fournisseur t join factures_achat r on r.id = t.facture_achat_id where r.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from pieces_fournisseur t join avoirs_fournisseur r on r.id = t.avoir_fournisseur_id where r.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from pieces_fournisseur t join pieces_fournisseur r on r.id = t.remplacee_par_id where r.etablissement_id <> t.etablissement_id or coalesce(r.facture_achat_id, -1) <> coalesce(t.facture_achat_id, -1) or coalesce(r.avoir_fournisseur_id, -1) <> coalesce(t.avoir_fournisseur_id, -1);
-- Établissement dans la société de la ligne
select t.id from pieces_fournisseur t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
```
