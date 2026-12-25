---
paths:
  - "resources/views/site-public/aide/**"
  - "app/Http/Controllers/SitePublic/Aide/**"
  - "tests/Feature/SitePublic/Aide/**"
  - "tests/Browser/SitePublic/Aide/**"
  - "**/*{PageAide,PagesAide}*"
  - "**/*{PageAide,PagesAide}*/**"
---

# L’aide, geste par geste

Pages publiques de l’aide, une par geste, rangées comme les menus, avec leur sommaire et leur recherche faite dans le navigateur, sans appel au serveur ni traceur : SP14 (sommaire, recherche sans réponse, page introuvable), SP15 « Émettre les factures répétées », SP16 « Enregistrer un paiement reçu » (en-cours/site-public/SP14-aide.html, SP14-aide-recherche-sans-reponse.html, SP14-aide-page-introuvable.html, SP15-aide-emettre-les-factures-repetees.html, SP16-aide-enregistrer-un-paiement-recu.html, absentes du relevé des écrans). Aucune table. Ses règles (ECR42-43) sont dans commun/ecrans-et-gestes, sous-points de ECR24.

## Boutons qui l’ouvrent

- « L’aide, geste par geste (page « Aide et contact ») » (page publique) : visiteur, propriétaire, administrateur, responsable, vendeur, observateur, expert-comptable déclaré, membres du cabinet
- « En savoir plus (bulle d’un écran, nouvel onglet) » (page publique) : propriétaire, administrateur, responsable, vendeur, observateur, expert-comptable déclaré, membres du cabinet

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| SP14 | `site-public/SP14-aide`, `site-public/SP14-aide-page-introuvable`, `site-public/SP14-aide-recherche-sans-reponse` | Comment faire ? ; Ventes ; Achats ; Catalogue ; Charges ; Paramètres ; Vous ne trouvez pas ? ; Cette page d’aide n’existe pas |
| SP15 | `site-public/SP15-aide-emettre-les-factures-repetees` | Émettre les factures répétées ; Pas à pas ; Créez le modèle répété ; Choisissez la période de la prestation ; Relisez le brouillon ; Émettez depuis « À émettre » ; Suspendre, arrêter, revoir ; Dans c… |
| SP16 | `site-public/SP16-aide-enregistrer-un-paiement-recu` | Enregistrer un paiement reçu ; Pas à pas ; Choisissez le mode ; Indiquez la date de réception ; Restez dans les bornes ; Imputez le paiement ; La date, les espèces, les corrections ; Dans cette page |

## Tables

- Aucune à elle.

## Lot

- L108

## Fichiers communs

- `commun/site-public`, `commun/developpement-et-securite`, `commun/ecrans-et-gestes`, `commun/outillage`, `commun/organisation`

## Règles

Cette partie n’a aucune règle à elle seule : elle suit celles de ses fichiers communs et celles que citent ses boutons.
