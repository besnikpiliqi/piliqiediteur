# `pieces_demande_recuperation`

- Partie : [2 · Vérification de la société et journal d'audit](partie-02-verification-et-audit.md)
- Niveau : Site (globale)
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : étude de la partie 25 : les pièces d'une demande de récupération ou de transfert forcé, gardées chiffrées et effacées 30 jours après la décision ; ne se crée qu'avec la réponse de l'éditeur sur les outils extérieurs de son espace (Q25.7, ouverte) (D4, F25.5, M25.41)

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Site (globale) · portée `GLOBALE`
- Modèle et scope : PieceDemandeRecuperation, sans scope : table de l'éditeur, d'aucune société, lue par sa demande
- État : nouvelle
- Source : `administration-de-l-editeur.md`, « Récupération de l'accès du propriétaire et transfert forcé de la propriété » ; `emails-audit-fichiers.md`, « Fichiers reçus » ; `caisse-et-clotures.md`, « Seules s'effacent » ; `cahier/4`, R423 et R425 ; étude de la partie 25 (D4, F25.5)
- Rôle : Un fichier joint à une demande : extrait Kbis ou avis de situation au répertoire Sirene, pièce d'identité, mandat.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — | unique : désigne la pièce à l'écran de l'opérateur |
| `demande_id` | bigint | non | — | demande à qui elle est jointe |
| `nature` | varchar(20) | non | — | kbis, sirene, identite ou mandat |
| `nom` | varchar(255) | non | — | nom réécrit, sans caractère invisible |
| `taille` | integer | non | — | taille en octets |
| `empreinte` | char(64) | non | — | empreinte SHA-256 |
| `chemin` | varchar(255) | oui | — | clé tirée au hasard du fichier chiffré ; vidée quand le fichier s'efface |
| `ajoutee_le` | timestamptz | non | — | instant du dépôt |
| `expire_le` | timestamptz | oui | — | 30 jours après la décision sur la demande |

- Unicités : 
  - (uuid)
- Clés étrangères : 
  - demande_id → demandes_recuperation (id)
- Contraintes : 
  - `pieces_demande_recuperation_nature_connue` : `nature IN ('kbis', 'sirene', 'identite', 'mandat')`
- Déclencheurs : 
  - `pieces_demande_recuperation_effacement_apres_expiration_delete`
  - `pieces_demande_recuperation_effacement_apres_expiration_truncate`
- Ce que font ses déclencheurs : 
  - `pieces_demande_recuperation_effacement_apres_expiration_delete` : laisse effacer une pièce dont `expire_le` est passée, avec son fichier, par la fonction unique des effacements ; refuse toute autre suppression (`caisse-et-clotures.md`, « Seules s'effacent »).
- Chaque fichier passe les contrôles des fichiers reçus avant d'être gardé (`emails-audit-fichiers.md`, « Fichiers reçus ») ; seul un opérateur le lit, chaque lecture inscrite au journal de l'éditeur.
