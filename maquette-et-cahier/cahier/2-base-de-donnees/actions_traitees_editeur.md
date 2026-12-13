# `actions_traitees_editeur`

- Partie : [2 · Vérification de la société et journal d'audit](partie-02-verification-et-audit.md)
- Niveau : Site (globale)
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : étude de la partie 25 : le jeton de chaque geste d'un opérateur, préparation, approbation et refus compris, lié au contenu de la demande, effacé après 30 jours ; ne se crée qu'avec la réponse de l'éditeur sur les outils extérieurs de son espace (Q25.7, ouverte) (D1, LR25.2)

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Site (globale) · portée `GLOBALE`
- Modèle et scope : ActionTraiteeEditeur, sans scope : table de l'éditeur, d'aucune société, lue par l'opérateur de la session
- État : nouvelle
- Source : `administration-de-l-editeur.md`, « Gestes à deux personnes » ; `paiements-et-avoirs.md`, « Demandes répétées » ; étude de la partie 25 (D1)
- Rôle : Le jeton d'une demande d'un opérateur déjà traitée, pour rendre le même résultat à une demande répétée.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `operateur_id` | bigint | non | — | opérateur de la session |
| `jeton` | uuid | non | — | secret : jeton de la demande |
| `action` | varchar(60) | non | — | action de l'éditeur |
| `empreinte_demande` | char(64) | non | — | secret : empreinte de la demande |
| `resultat_uuid` | uuid | oui | — | uuid du geste ou de la ligne du journal de l'éditeur qu'elle a produits |
| `created_at` | timestamptz | non | — | instant du traitement |

- Unicités : 
  - (operateur_id, jeton)
- Clés étrangères : 
  - operateur_id → operateurs_editeur (id)
- Contraintes : aucune
- Déclencheurs : aucun
- Le jeton s'efface 30 jours après son traitement, avec les jetons des demandes répétées (`caisse-et-clotures.md`, « Seules s'effacent ») ; le côté de la société (demande et fermeture d'une ouverture, « Je m'oppose », saisie du code d'une récupération) garde les siens dans `actions_traitees_de_la_societe`.
- Un jeton déjà traité ne rend son résultat qu'après les mêmes contrôles qu'une demande neuve : opérateur encore actif, rôle permis, geste encore à décider.
