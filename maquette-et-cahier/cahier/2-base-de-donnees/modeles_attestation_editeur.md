# `modeles_attestation_editeur`

- Partie : [16 · Référentiels du site](partie-16-referentiels-du-site.md)
- Niveau : Site (globale)
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : étude de la partie 25 : le modèle de l'attestation de l'éditeur de chaque version majeure de PILIQI, signé une fois par son représentant légal (BOI-TVA-DECLA-30-10-30, § 370 à 390) ; ne se crée qu'avec la réponse de l'éditeur sur les outils extérieurs de son espace (Q25.7, ouverte) (D7, C25.7, F25.10)

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Site (globale) · portée `GLOBALE`
- Modèle et scope : aucun : référentiel de l'éditeur, sans donnée d'une société
- État : nouvelle
- Source : `caisse-et-clotures.md`, « Attestation » ; `administration-de-l-editeur.md`, « Attestation de l'éditeur » ; `cahier/4`, R426 et S17 ; étude de la partie 25 (D7, C25.7)
- Rôle : Le texte de l'attestation d'une version majeure, au modèle de l'administration, et la signature de son représentant légal.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `version_majeure` | integer | non | — | clé primaire : racine de la version majeure (BOI-TVA-DECLA-30-10-30, § 380) |
| `texte` | text | non | — | texte du modèle, conforme au modèle BOI-LETTRE-000242 |
| `signataire_nom` | varchar(255) | non | — | nom du représentant légal de l'éditeur |
| `signataire_qualite` | varchar(100) | non | — | qualité du signataire |
| `signature_chemin` | varchar(255) | non | — | clé tirée au hasard du fichier de la signature |
| `signe_le` | timestamptz | non | — | instant de la signature du modèle |
| `created_at` | timestamptz | non | — | instant de l'inscription |

- Unicités : 
  - clé primaire (version_majeure)
- Clés étrangères : aucune
- Contraintes : 
  - `modeles_attestation_editeur_version_positive` : `version_majeure >= 1`
- Déclencheurs : 
  - `modeles_attestation_editeur_sans_suppression_delete`
  - `modeles_attestation_editeur_sans_suppression_truncate`
  - `modeles_attestation_editeur_signature_figee`
- Ce que font ses déclencheurs : 
  - `modeles_attestation_editeur_signature_figee` : refuse tout changement d'un modèle signé : une erreur se corrige par une nouvelle version majeure, jamais sur le modèle.
- Ses lignes s'écrivent dans l'espace de l'éditeur, une par version majeure, par son représentant légal, jamais par une société ; aucune ligne n'est écrite d'avance ni par un semis.
