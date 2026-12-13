# `pieces_de_charge`

- Partie : [10 · Charges et TVA](partie-10-charges-et-tva.md)
- Niveau : Société
- Nom dans le code existant : `pieces_de_charge`
- Migration existante : `database/migrations/2026_10_15_100004_create_pieces_de_charge_table.php`
- État : à changer
- Ce qui change : étude de la partie 20 : une pièce en plusieurs fichiers dans leur ordre (l'unicité (charge_id) devient (charge_id, empreinte)), original et copie d'affichage, instant de réception non nul, fichier retiré ou remplacé avant la validation gardé et marqué (D2, C20.1, C20.9, M20.47)
- Voir aussi : [Revue des tables qui ouvraient les établissements au cabinet et à l'expert-comptable](partie-03-cabinet-et-dossiers.md)

## Description

- Ancien nom : `pieces_de_charge`
- Niveau : Société · portée `SOCIETE`
- Modèle et scope : PieceDeCharge · BelongsToSociete
- État : à changer : étude de la partie 20 (D2, C20.1, C20.9, M20.47)
- Source : `charges-et-tva.md`, « Charges et TVA » (pièce d'une charge) ; `emails-audit-fichiers.md`, « Fichiers reçus » ; `cahier/4`, S26, R321, R324
- Rôle : Un fichier de la pièce d'une charge de la société : l'original reçu tel quel, avec son empreinte et l'instant de sa réception, gardé dix ans, même retiré ou remplacé avant la validation, hors la suppression de sa charge non validée, qui l'efface avec elle (`caisse-et-clotures.md`, « Seules s'effacent » ; étude de la partie 21).

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — | unique : désigne le fichier hors de la base |
| `societe_id` | bigint | non | — | société de la charge |
| `charge_id` | bigint | non | — | charge du fichier |
| `ordre` | smallint | non | — | rang du fichier dans la pièce, à partir de 1 |
| `envoi` | uuid | non | — | les fichiers d'un même envoi de la fenêtre de dépôt |
| `facture_papier` | boolean | non | false | PDF des photos d'une facture papier, rangées sans traitement de l'image, avec son empreinte et son horodatage |
| `nom` | varchar(255) | non | — | nom d'origine du fichier, réécrit avec l'extension de son type |
| `type_mime` | varchar(30) | non | — | type lu dans le contenu de l'original |
| `taille` | integer | non | — | taille de l'original en octets |
| `empreinte` | varchar(64) | non | — | empreinte SHA-256 de l'original |
| `chemin_original` | varchar(255) | non | — | clé tirée au hasard de l'original, gardé octet pour octet dans l'espace de la société |
| `chemin_affichage` | varchar(255) | oui | — | clé tirée au hasard de la copie d'affichage (copie nettoyée d'une photo, JPEG d'un HEIC) |
| `empreinte_affichage` | char(64) | oui | — | empreinte SHA-256 de la copie d'affichage |
| `analysee_le` | timestamptz | non | — | instant du contrôle antivirus qui n'a rien trouvé, avant l'enregistrement |
| `bloquee_le` | timestamptz | oui | — | instant où le contrôle du téléchargement a bloqué le fichier |
| `menace` | varchar(255) | oui | — | menace trouvée par ce contrôle |
| `recu_le` | timestamptz | non | — | instant de la réception (UTC) ; remplace `created_at`, qui était nul permis (C20.9) |
| `ajoutee_par` | bigint | non | — | compte qui a joint le fichier (de la société, d'un cabinet lié ou l'expert-comptable déclaré) |
| `ajoutee_par_nom` | varchar(255) | non | — | nom du compte, figé au moment de l'acte |
| `retiree_le` | timestamptz | oui | — | instant du retrait ou du remplacement avant la validation ; le fichier reste gardé |
| `retiree_par` | bigint | oui | — | compte qui a retiré ou remplacé le fichier |
| `retiree_par_nom` | varchar(255) | oui | — | nom de ce compte, figé au moment de l'acte |
| `remplacee_par_id` | bigint | oui | — | fichier qui remplace celui-ci |
| `updated_at` | timestamptz | oui | — | dernière écriture (marque du retrait) |

- Unicités : 
  - (uuid)
  - (societe_id, id)
  - (charge_id, empreinte)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, ajoutee_par) → users (societe_id, id)
  - (societe_id, retiree_par) → users (societe_id, id)
  - (societe_id, charge_id) → charges (societe_id, id)
  - (societe_id, remplacee_par_id) → pieces_de_charge (societe_id, id)
- Contraintes : 
  - `pieces_de_charge_taille_au_moins_0` : `taille >= 0`
  - `pieces_de_charge_ordre_positif` : `ordre >= 1`
  - `pieces_de_charge_empreintes_lisibles` : `empreinte ~ '^[0-9a-f]{64}$' AND (empreinte_affichage IS NULL OR empreinte_affichage ~ '^[0-9a-f]{64}$') AND (chemin_affichage IS NULL) = (empreinte_affichage IS NULL)`
  - `pieces_de_charge_retrait_complet` : `(retiree_le IS NULL AND retiree_par IS NULL AND retiree_par_nom IS NULL AND remplacee_par_id IS NULL) OR (retiree_le IS NOT NULL AND retiree_par IS NOT NULL AND retiree_par_nom IS NOT NULL)`
- Déclencheurs : 
  - `charges_coherente_pieces`
  - `pieces_de_charge_effacees_avec_leur_charge_seulement`
  - `pieces_de_charge_jamais_modifiees`
- Ce que font ses déclencheurs : 
  - `charges_coherente_pieces` : une charge ne se valide pas sans au moins un fichier non retiré.
  - `pieces_de_charge_effacees_avec_leur_charge_seulement` : refuse la suppression d'un fichier, sauf avec sa charge non validée, que qui l'a déposée ou qui valide supprime (`charges-et-tva.md`, ligne de l'éditeur), dans la transaction qui supprime la charge, tous ses fichiers ensemble, retirés ou remplacés compris, chacun effacé du stockage après la transaction ; il remplace `pieces_de_charge_effacees_avant_la_validation`, qui laissait effacer un fichier seul : un fichier retiré ou remplacé d'une charge qui reste est marqué, jamais effacé (C20.1).
  - `pieces_de_charge_jamais_modifiees` : refuse toute modification, hors la marque du retrait ou du remplacement, posée une seule fois, et seulement tant que la charge n'est pas validée ; une charge validée ne change jamais, ni sa pièce : une pièce illisible se corrige par « Corriger », qui crée une charge nouvelle avec sa pièce.
- Index : (charge_id, ordre), pour lire les fichiers d'une pièce dans leur ordre ; (societe_id, empreinte), pour refuser le même fichier sur deux charges que la personne voit (`developpement.md`, « Pièces et fournisseurs »).
- Écart de l'étude de la partie 20, tranché par l'étude de la partie 21 : les fichiers d'une charge supprimée avant sa validation s'effacent avec elle, seule la trace de la suppression restant au journal d'audit de la société, sans le contenu d'un fichier ; les fichiers d'une charge validée se gardent dix ans, comme elle (`caisse-et-clotures.md`, « Seules s'effacent », ligne des fichiers d'une charge supprimée ; `emails-audit-fichiers.md`, « Fichiers reçus » ; décision de Claude du 13/12/2026).
- Écart repris du code d'aujourd'hui : la clé composée (societe_id, ajoutee_par) → users (societe_id, id), comme `charges.deposee_par`, refuse un compte d'un cabinet lié, que les règles laissent ajouter une charge et sa pièce et que le contrôle de la nuit admet ; il en va de même de `retiree_par` ; à trancher (clé simple gardée par son déclencheur et déclarée dans `0-controle-verifier-isolation.md`, ou ajout réservé aux comptes de la société).
- Une pièce compte au plus dix fichiers non retirés ; l'action le contrôle dans la transaction qui relit la charge. Le fichier n'est écrit ici qu'une fois accepté par ses contrôles ; jusque-là, il attend dans `fichiers_en_controle_societe` (R324).
- S26 est tranché et écrit (`cahier/4`, S26 et R321) : l'original se garde tel qu'il est reçu ; la note « à revoir après l'étude des points de loi » se ferme.

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'pieces_de_charge' where not exists (select 1 from pg_constraint c where c.conrelid = 'pieces_de_charge'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Compte cité
select t.id from pieces_de_charge t join users u on u.id = t.ajoutee_par where u.societe_id <> t.societe_id and not exists (select 1 from liens_cabinet l where l.societe_id = t.societe_id and l.cabinet_id = u.societe_id);
-- Compte cité
select t.id from pieces_de_charge t join users u on u.id = t.retiree_par where u.societe_id <> t.societe_id and not exists (select 1 from liens_cabinet l where l.societe_id = t.societe_id and l.cabinet_id = u.societe_id);
-- Référence entre lignes
select t.id from pieces_de_charge t join charges r on r.id = t.charge_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from pieces_de_charge t join pieces_de_charge r on r.id = t.remplacee_par_id where r.societe_id <> t.societe_id or r.charge_id <> t.charge_id;
```
