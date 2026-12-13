# `imports_fournisseurs`

- Partie : [7 · Achats et stock](partie-07-achats-et-stock.md)
- Niveau : Société
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : étude de la partie 19 : l'import d'un fichier de fournisseurs dans la société active, de la même forme que l'import d'un établissement, son fichier effacé trente jours après (D4, D5 ; M19.48, M19.50)

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Société · portée `SOCIETE`
- Modèle et scope : ImportFournisseurs · BelongsToSociete
- État : nouvelle
- Source : étude de la partie 19 (D4, D5, M19.48, M19.50) ; `catalogue.md`, « Import » ; `cahier/4`, R303 et R304
- Rôle : L'import d'un fichier CSV de fournisseurs dans une société : son fichier, son empreinte, ses comptes et son état ; il ne crée que dans la société active ; un même fichier ne s'applique qu'une fois.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — | unique : désigne la ligne hors de la base |
| `societe_id` | bigint | non | — | société de l'import |
| `cree_dans_etablissement_id` | bigint | oui | — | établissement d'où l'import est fait, recopié sur chaque fournisseur créé |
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
| `cree_par` | bigint | non | — | compte qui importe |
| `cree_par_nom` | varchar(255) | non | — | nom du compte, figé au moment de l'acte |
| `applique_le` | timestamptz | oui | — | instant de la fin de l'application |
| `abandonne_le` | timestamptz | oui | — | instant de l'abandon |
| `fichier_efface_le` | timestamptz | oui | — | instant de l'effacement du fichier, trente jours après l'application ou l'abandon |
| `created_at` | timestamptz | non | — | instant du dépôt |
| `updated_at` | timestamptz | oui | — | instant de la dernière écriture |

- Unicités : 
  - (uuid)
  - (societe_id, id)
  - imports_fournisseurs_un_fichier_garde : (societe_id, empreinte_sha256) où statut <> 'abandonne'
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, cree_par) → users (societe_id, id)
  - (societe_id, cree_dans_etablissement_id) → etablissements (societe_id, id)
- Contraintes : 
  - `imports_fournisseurs_statut_connu` : `statut IN ('lecture', 'a_importer', 'application', 'applique', 'abandonne')`
  - `imports_fournisseurs_comptes_justes` : `lignes_lues >= 0 AND lignes_lues <= 20000 AND lignes_traitees >= 0 AND lignes_traitees <= lignes_lues AND lignes_pretes >= 0 AND lignes_a_verifier >= 0 AND lignes_refusees >= 0 AND lignes_pretes + lignes_a_verifier + lignes_refusees = lignes_traitees AND lignes_appliquees >= 0 AND lignes_appliquees <= lignes_pretes + lignes_a_verifier`
  - `imports_fournisseurs_taille_positive` : `taille_octets > 0`
  - `imports_fournisseurs_empreinte_lisible` : `empreinte_sha256 ~ '^[0-9a-f]{64}$'`
  - `imports_fournisseurs_applique_date` : `(statut = 'applique') = (applique_le IS NOT NULL)`
  - `imports_fournisseurs_abandon_date` : `(statut = 'abandonne') = (abandonne_le IS NOT NULL)`
  - `imports_fournisseurs_fichier_efface` : `(fichier_efface_le IS NULL) = (chemin_original IS NOT NULL) AND (fichier_efface_le IS NULL OR statut IN ('applique', 'abandonne'))`
- Déclencheurs : 
  - `imports_fournisseurs_sans_suppression_delete`
  - `imports_fournisseurs_sans_suppression_truncate`
  - `imports_fournisseurs_fini_intouchable`
  - `imports_fournisseurs_auteur_autorise`
  - `imports_fournisseurs_effacement_a_trente_jours`
- Ce que font ses déclencheurs : 
  - `imports_fournisseurs_fini_intouchable` : refuse toute modification d'un import appliqué ou abandonné (statut applique ou abandonne avant l'écriture), hors l'effacement de son fichier (chemin_original vidé, fichier_efface_le posé, une fois) et updated_at.
  - `imports_fournisseurs_auteur_autorise` : refuse un auteur qui n'est pas un compte de la société, qui est un compte d'un cabinet ou un expert-comptable déclaré, ou qui n'a pas le droit de créer les fournisseurs ; refuse un établissement d'origine où l'auteur n'a pas ce droit.
  - `imports_fournisseurs_effacement_a_trente_jours` : refuse d'effacer le fichier moins de trente jours après applique_le ou abandonne_le.
- Le fichier suit les mêmes règles que celui d'un import d'un établissement (`imports_fichiers`) ; imports_fournisseurs_un_fichier_garde refuse le même fichier dans la même société, tant qu'un import qui le porte n'est pas abandonné, et ne regarde aucune autre société ; la recherche des doublons lit l'unicité (societe_id, siret) des fournisseurs de la société, jamais une autre société.
- Le dépôt, l'application et l'abandon portent chacun leur jeton et s'inscrivent au journal d'audit de la société, sans le contenu du fichier ; l'effacement par la tâche planifiée, filtrée explicitement par société, s'inscrit au journal des événements.
- Index : (societe_id, statut, created_at) pour la liste des imports ; l'écran lit l'état et les comptes d'un import en cours sur sa ligne, au plus une fois toutes les deux secondes (`developpement.md`, « Vitesse »).

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'imports_fournisseurs' where not exists (select 1 from pg_constraint c where c.conrelid = 'imports_fournisseurs'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Compte cité
select t.id from imports_fournisseurs t join users u on u.id = t.cree_par where u.societe_id <> t.societe_id or u.role_societe = 'expert_comptable';
-- Référence entre lignes
select t.id from imports_fournisseurs t join etablissements r on r.id = t.cree_dans_etablissement_id where r.societe_id <> t.societe_id;
```
