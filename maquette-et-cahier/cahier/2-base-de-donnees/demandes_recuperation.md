# `demandes_recuperation`

- Partie : [2 · Vérification de la société et journal d'audit](partie-02-verification-et-audit.md)
- Niveau : Site (globale)
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : étude de la partie 25 : la demande de récupération de l'accès du propriétaire ou de transfert forcé de la propriété, rangée à sa réception sans lire aucune société, son SIREN sans unicité ; ne se crée qu'avec la réponse de l'éditeur sur les outils extérieurs de son espace (Q25.7, ouverte) (D4, LR25.2, M25.41)

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Site (globale) · portée `GLOBALE`
- Modèle et scope : DemandeRecuperation, sans scope : table de l'éditeur, d'aucune société ; à sa réception, elle ne lit aucune société, et seul un opérateur la rapproche ensuite d'une société
- État : nouvelle
- Source : `administration-de-l-editeur.md`, « Récupération de l'accès du propriétaire et transfert forcé de la propriété », « Lectures permises hors portée » ; `isolation-et-lectures.md` ; `cahier/4`, R423 ; étude de la partie 25 (D4, Q25.8, LR25.2)
- Rôle : Une demande déposée depuis « Aide et contact » : sa nature, le SIREN saisi, le demandeur, sa qualité, et la décision sur sa recevabilité.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — | unique : désigne la demande dans la file de l'éditeur et dans l'e-mail au demandeur |
| `nature` | varchar(20) | non | — | recuperation (accès du propriétaire) ou transfert (transfert forcé de la propriété) |
| `siren` | char(9) | non | — | SIREN saisi par le demandeur, sans unicité |
| `demandeur_nom` | varchar(255) | non | — | nom du demandeur |
| `demandeur_email` | varchar(255) | non | — | adresse où lui répondre |
| `qualite` | varchar(30) | non | — | representant_legal ou mandataire |
| `message` | text | oui | — | ce que le demandeur ajoute |
| `recue_le` | timestamptz | non | — | instant de la réception |
| `statut` | varchar(20) | non | recue | recue, irrecevable, recevable ou close |
| `decidee_le` | timestamptz | oui | — | instant de la décision sur la recevabilité |
| `motif_refus` | varchar(255) | oui | — | motif d'une demande irrecevable, envoyé au demandeur |
| `close_le` | timestamptz | oui | — | fin de la demande : décision d'irrecevabilité, aucune société de ce SIREN, ou fin de sa récupération |
| `conservee_jusqu_au` | date | oui | — | dix ans après sa fin |
| `created_at` | timestamptz | non | — | instant de l'inscription |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (uuid)
- Clés étrangères : aucune
- Contraintes : 
  - `demandes_recuperation_nature_connue` : `nature IN ('recuperation', 'transfert') AND qualite IN ('representant_legal', 'mandataire')`
  - `demandes_recuperation_siren_lisible` : `siren ~ '^[0-9]{9}$'`
  - `demandes_recuperation_statut_connu` : `statut IN ('recue', 'irrecevable', 'recevable', 'close') AND (statut = 'recue') = (decidee_le IS NULL) AND (statut = 'irrecevable') = (motif_refus IS NOT NULL) AND (statut IN ('irrecevable', 'close')) = (close_le IS NOT NULL) AND (close_le IS NULL) = (conservee_jusqu_au IS NULL)`
- Déclencheurs : 
  - `demandes_recuperation_effacement_apres_expiration_delete`
  - `demandes_recuperation_effacement_apres_expiration_truncate`
  - `demandes_recuperation_saisie_figee`
- Ce que font ses déclencheurs : 
  - `demandes_recuperation_effacement_apres_expiration_delete` : laisse effacer une demande dont `conservee_jusqu_au` est passée, ses pièces déjà effacées et sa récupération effacée avec elle, par la fonction unique des effacements ; refuse toute autre suppression (`caisse-et-clotures.md`, « Seules s'effacent »).
  - `demandes_recuperation_saisie_figee` : refuse tout changement de ce que le demandeur a écrit et de l'instant de la réception ; la décision et la fin se posent une seule fois.
- Index : partiel (recue_le) des seules demandes reçues, pour la file « À traiter » (`developpement.md`, « Vitesse », « Espace de l'éditeur »).
- Aucune unicité sur `siren` : un même SIREN reçoit autant de demandes qu'on en dépose, et chacune reçoit la même réponse, dans le même délai, que le SIREN soit inscrit ou non (« Votre demande est reçue. L'éditeur l'examine sous dix jours. »).
- La demande se dépose sans compte : son envoi est limité par adresse IP et par adresse e-mail, comme une demande d'inscription, sans dire pourquoi.
