# `referentiel_autorisations_societe`

- Partie : [1 · Socle : sociétés, établissements, comptes](partie-01-socle.md)
- Niveau : Site (globale)
- Nom dans le code existant : `referentiel_autorisations_societe`
- Migration existante : `database/migrations/2026_10_02_095001_create_referentiel_autorisations_societe_table.php`
- État : à changer
- Ce qui change : une clé s'ajoute : « Paie » (S84), que le propriétaire coche pour un administrateur ; le libellé en base

## Description

- Ancien nom : `referentiel_autorisations_societe`
- Niveau : Site (globale) · portée `GLOBALE`
- Modèle et scope : aucun : référentiel
- État : à changer : une clé s'ajoute : « Paie » (S84), que le propriétaire coche pour un administrateur ; le libellé en base

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `cle` | varchar(60) | non | — | clé primaire |
| `libelle` | varchar(200) | non | — | libellé de la case dans la grille des autorisations d'un administrateur |

- Unicités :
  - clé primaire (cle)
- Clés étrangères : aucune
- Contraintes : aucune
- Déclencheurs : aucun
- Lignes :

| `cle` | `libelle` |
| --- | --- |
| `societe.etablissements.gerer` | Établissements : créer (avec tous les établissements), modifier, fermer et rouvrir |
| `societe.responsables.nommer` | Responsables : nommer et retirer les responsables de ses établissements, créer leur compte et leur redonner l’accès (un responsable a tous les droits de son établissement) |
| `societe.parametres.gerer` | Paramètres de la société : identité légale, siège, TVA et fin d’exercice (avec tous les établissements) |
| `societe.acces.redonner` | Accès : redonner l’accès aux vendeurs et aux observateurs de ses établissements (la personne présente choisit son mot de passe ; absente, il redevient son identifiant) |
| `societe.plateforme.suivre` | Plateforme agréée : être prévenu d’une facture de ses établissements que la plateforme n’a pas reçue après toutes les tentatives automatiques, et la relancer |
| `societe.fournisseurs.gerer` | Fournisseurs de la société : créer, modifier, archiver et restaurer leurs fiches |
| `societe.paie` | Paie : lire la paie et le foyer fiscal du dirigeant |

- Ses lignes sont celles-ci, écrites par sa migration de création ; PILIQI et la maquette (`base/referentiels.js`, contrôle C14) n'en connaissent pas d'autres.
- Modèle de l'administrateur : societe.etablissements.gerer, que le propriétaire décoche à son gré ; les autres ne sont jamais précochées.
- societe.parametres.gerer exige l'accès à tous les établissements, comme la création d'un établissement par societe.etablissements.gerer ; les autres valent pour les établissements de la portée de l'administrateur.
