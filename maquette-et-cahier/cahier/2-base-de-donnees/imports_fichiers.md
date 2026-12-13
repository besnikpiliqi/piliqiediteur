# `imports_fichiers`

- Partie : [7 · Achats et stock](partie-07-achats-et-stock.md)
- Niveau : Établissement
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : étude de la partie 19 : l'import d'un fichier de clients, de services, d'articles fabriqués ou d'un inventaire d'ouverture en brouillon dans l'établissement actif, contrôlé ligne par ligne, repris par paquets, son fichier effacé trente jours après (D4, D5 ; Q19.6, option recommandée ; M19.48, M19.50 ; remplace `imports_catalogue` du plan)

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : ImportFichier · BelongsToEtablissement
- État : nouvelle
- Source : étude de la partie 19 (D4, D5, Q19.6, M19.48, M19.50) ; `catalogue.md`, « Import » ; `achats-et-stock.md`, « Import d'un inventaire d'ouverture » ; `emails-audit-fichiers.md`, « Fichiers reçus » ; `cahier/4`, R303 et R304
- Rôle : L'import d'un fichier CSV dans un établissement : son fichier, son empreinte, ses comptes et son état ; il ne crée que dans l'établissement actif, jamais un produit suivi en stock ; un même fichier ne s'applique qu'une fois.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — | unique : désigne la ligne hors de la base |
| `etablissement_id` | bigint | non | — | établissement de l'import |
| `societe_id` | bigint | non | — | société de son établissement, que tient la clé (societe_id, etablissement_id) : elle lie chaque compte cité à cette société |
| `nature` | varchar(30) | non | — | clients, services, articles_fabriques ou inventaire_ouverture |
| `fichier_nom` | varchar(255) | non | — | nom d'origine du fichier, nettoyé |
| `taille_octets` | bigint | non | — | taille du fichier : 5 Mo au plus, contrôlés avant l'écriture |
| `empreinte_sha256` | char(64) | non | — | empreinte SHA-256 de l'original, gardée après l'effacement du fichier |
| `chemin_original` | varchar(255) | oui | — | original gardé octet pour octet ; vide une fois le fichier effacé |
| `antivirus_le` | timestamptz | non | — | instant du contrôle antivirus qui n'a rien trouvé |
| `lignes_lues` | integer | non | 0 | lignes du fichier, en-tête exclu : 20 000 au plus |
| `lignes_traitees` | integer | non | 0 | lignes déjà contrôlées : la tâche reprend au premier paquet non écrit |
| `lignes_pretes` | integer | non | 0 | lignes prêtes |
| `lignes_a_verifier` | integer | non | 0 | lignes à vérifier |
| `lignes_refusees` | integer | non | 0 | lignes refusées |
| `lignes_appliquees` | integer | non | 0 | lignes appliquées par « Importer » |
| `statut` | varchar(20) | non | 'lecture' | lecture (contrôle en cours), a_importer (contrôlé, attend « Importer »), application (en cours), applique ou abandonne |
| `source_declaree` | varchar(30) | oui | — | pour des clients : ancien_logiciel (l'ancien logiciel de la société) ou autre_entreprise (une entreprise dont elle reprend l'activité) |
| `source_entreprise` | varchar(255) | oui | — | pour des clients venus d'une autre entreprise : son nom |
| `information_lue_le` | timestamptz | oui | — | pour des clients venus d'une autre entreprise : instant du « J'ai lu » du rappel d'information des personnes (RGPD, art. 14) |
| `inventaire_ouverture_id` | bigint | oui | — | brouillon d'inventaire d'ouverture créé par l'application |
| `cree_par` | bigint | non | — | compte qui importe |
| `cree_par_nom` | varchar(255) | non | — | nom du compte, figé au moment de l'acte |
| `applique_le` | timestamptz | oui | — | instant de la fin de l'application |
| `abandonne_le` | timestamptz | oui | — | instant de l'abandon |
| `fichier_efface_le` | timestamptz | oui | — | instant de l'effacement du fichier, trente jours après l'application ou l'abandon, jamais pour un inventaire d'ouverture appliqué |
| `created_at` | timestamptz | non | — | instant du dépôt |
| `updated_at` | timestamptz | oui | — | instant de la dernière écriture |

- Unicités : 
  - (uuid)
  - (etablissement_id, id)
  - imports_fichiers_un_fichier_garde : (etablissement_id, nature, empreinte_sha256) où statut <> 'abandonne'
- Clés étrangères : 
  - (societe_id, etablissement_id) → etablissements (societe_id, id)
  - (societe_id, cree_par) → users (societe_id, id)
  - (etablissement_id, inventaire_ouverture_id) → inventaires_ouverture (etablissement_id, id)
- Contraintes : 
  - `imports_fichiers_nature_connue` : `nature IN ('clients', 'services', 'articles_fabriques', 'inventaire_ouverture')`
  - `imports_fichiers_statut_connu` : `statut IN ('lecture', 'a_importer', 'application', 'applique', 'abandonne')`
  - `imports_fichiers_comptes_justes` : `lignes_lues >= 0 AND lignes_lues <= 20000 AND lignes_traitees >= 0 AND lignes_traitees <= lignes_lues AND lignes_pretes >= 0 AND lignes_a_verifier >= 0 AND lignes_refusees >= 0 AND lignes_pretes + lignes_a_verifier + lignes_refusees = lignes_traitees AND lignes_appliquees >= 0 AND lignes_appliquees <= lignes_pretes + lignes_a_verifier`
  - `imports_fichiers_taille_positive` : `taille_octets > 0`
  - `imports_fichiers_empreinte_lisible` : `empreinte_sha256 ~ '^[0-9a-f]{64}$'`
  - `imports_fichiers_inventaire_d_un_inventaire` : `inventaire_ouverture_id IS NULL OR nature = 'inventaire_ouverture'`
  - `imports_fichiers_applique_date` : `(statut = 'applique') = (applique_le IS NOT NULL)`
  - `imports_fichiers_abandon_date` : `(statut = 'abandonne') = (abandonne_le IS NOT NULL)`
  - `imports_fichiers_source_des_clients` : `(nature = 'clients' AND source_declaree IN ('ancien_logiciel', 'autre_entreprise')) OR (nature <> 'clients' AND source_declaree IS NULL)`
  - `imports_fichiers_entreprise_nommee` : `(source_declaree IS NOT DISTINCT FROM 'autre_entreprise' AND source_entreprise ~ '\S' AND information_lue_le IS NOT NULL) OR (source_declaree IS DISTINCT FROM 'autre_entreprise' AND source_entreprise IS NULL AND information_lue_le IS NULL)`
  - `imports_fichiers_fichier_efface` : `(fichier_efface_le IS NULL) = (chemin_original IS NOT NULL) AND (fichier_efface_le IS NULL OR statut = 'abandonne' OR (statut = 'applique' AND nature <> 'inventaire_ouverture'))`
- Déclencheurs : 
  - `imports_fichiers_sans_suppression_delete`
  - `imports_fichiers_sans_suppression_truncate`
  - `imports_fichiers_fini_intouchable`
  - `imports_fichiers_auteur_autorise`
  - `imports_fichiers_inventaire_d_un_etablissement_qui_revend`
  - `imports_fichiers_effacement_a_trente_jours`
- Ce que font ses déclencheurs : 
  - `imports_fichiers_fini_intouchable` : refuse toute modification d'un import appliqué ou abandonné (statut applique ou abandonne avant l'écriture), hors l'effacement de son fichier (chemin_original vidé, fichier_efface_le posé, une fois) et updated_at.
  - `imports_fichiers_auteur_autorise` : refuse un auteur qui n'est pas un compte de la société de l'établissement, qui est un compte d'un cabinet ou un expert-comptable déclaré, ou qui n'a pas le droit de créer ce que l'import crée dans cet établissement : des clients, des services, des articles fabriqués (« Articles fabriqués : créer et modifier »), ou un inventaire d'ouverture (qui valide les achats et crée les produits).
  - `imports_fichiers_inventaire_d_un_etablissement_qui_revend` : refuse un import d'inventaire d'ouverture dans un établissement qui n'a pas coché « Revente d'articles », ou après la première vente d'un produit suivi en stock de l'établissement (`achats-et-stock.md`).
  - `imports_fichiers_effacement_a_trente_jours` : refuse d'effacer le fichier moins de trente jours après applique_le ou abandonne_le.
- Le fichier est un fichier reçu, contrôlé avant tout aperçu (CSV au modèle de PILIQI, UTF-8 valide sans octet nul, type lu dans son contenu, antivirus), puis lu par une tâche en file d'attente par paquets de 500 lignes, chaque paquet dans sa transaction ; une cellule se garde comme du texte, jamais comme une formule (`emails-audit-fichiers.md`, « Fichiers reçus »).
- imports_fichiers_un_fichier_garde refuse le même fichier, de la même nature, dans le même établissement, tant qu'un import qui le porte n'est pas abandonné : « Ce fichier a déjà été importé le JJ/MM/AAAA. » ; il ne regarde aucun autre établissement.
- Un client créé par un import garde son origine (`clients.import_fichier_id`) ; un inventaire d'ouverture importé est un brouillon, à côté des brouillons qui existent, dont les produits naissent à sa validation ; un article fabriqué créé par un import se lie à son import quand sa table s'écrit.
- Le dépôt, l'application et l'abandon portent chacun leur jeton et s'inscrivent au journal d'audit de la société, sans le contenu du fichier ; l'effacement par la tâche planifiée, filtrée explicitement par établissement, s'inscrit au journal des événements.
- Index : (etablissement_id, statut, created_at) pour la liste des imports ; l'écran lit l'état et les comptes d'un import en cours sur sa ligne, au plus une fois toutes les deux secondes (`developpement.md`, « Vitesse »).

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'imports_fichiers' where not exists (select 1 from pg_constraint c where c.conrelid = 'imports_fichiers'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Compte cité
select t.id from imports_fichiers t join etablissements e on e.id = t.etablissement_id join users u on u.id = t.cree_par where u.societe_id <> e.societe_id or u.role_societe = 'expert_comptable';
-- Compte cité : un membre l'est de cet établissement
select t.id from imports_fichiers t join affectations a on a.user_id = t.cree_par and a.role is not null where a.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from imports_fichiers t join inventaires_ouverture r on r.id = t.inventaire_ouverture_id where r.etablissement_id <> t.etablissement_id;
-- Établissement dans la société de la ligne
select t.id from imports_fichiers t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
```
