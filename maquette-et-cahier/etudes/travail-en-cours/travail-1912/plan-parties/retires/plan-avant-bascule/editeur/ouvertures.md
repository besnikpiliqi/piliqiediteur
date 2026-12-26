---
paths:
  - "app/Filament/Editeur/Resources/Ouverture*/**"
  - "tests/Feature/Editeur/Ouvertures/**"
  - "tests/Browser/Editeur/Ouvertures/**"
  - "**/*{OuvertureEditeur,LectureOuverture,CadreRouge}*"
  - "**/*{OuvertureEditeur,LectureOuverture,CadreRouge}*/**"
  - "database/migrations/*_create_lectures_ouverture_table.php"
  - "database/migrations/*_create_ouvertures_editeur_table.php"
---

# Ouvertures : accès de l’éditeur aux données d’une société

Ouverture demandée par le propriétaire, pour un incident ou une réquisition, prise, lecture seule dans le cadre rouge, pages jamais lues, fin, réquisition cachée ; e-mails EM25.1 à EM25.3. Tables : ouvertures_editeur, lectures_ouverture. Ses règles (administration-de-l-editeur.md:40-46 et 90) sont dans commun/ouvertures-de-l-editeur, que lisent aussi editeur/societes, editeur/a-traiter , la page « Assistance de PILIQI » de la société (societe/assistance) et les cinq pages de la société lues dans le cadre rouge (societe/identite, societe/parametres-fiscaux, societe/charges, societe/tva, societe/tenue-de-l-exercice).

## Boutons qui l’ouvrent

- « Ouvertures » (entrée de menu) : administrateur de l’éditeur, opérateur
- « Lecture dans le cadre rouge » (page hors menu) : administrateur de l’éditeur, opérateur

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Fermer l’accès | EM25.1, N25.11 | Ferme l’ouverture en cours : l’éditeur ne lit plus rien. | `ouvertures_editeur` | administration-de-l-editeur.md:44 |
| Prendre la demande | N25.11 | Avec la double authentification redemandée, l’opérateur prend la demande du propriétaire et l’accès s’ouvre. | `ouvertures_editeur` | administration-de-l-editeur.md:26, administration-de-l-editeur.md:41 |
| Préparer | N25.11 | Prépare l’accès pour un incident ou une réquisition ; à l’approbation d’un second opérateur, il s’ouvre. | `gestes_a_deux`, `ouvertures_editeur` | administration-de-l-editeur.md:30, administration-de-l-editeur.md:41, administration-de-l-editeur.md:45 |
| Prolonger l’interdiction | N25.11 | Un seul opérateur, avec la pièce de l’autorité, note la nouvelle date jusqu’à laquelle l’accès reste caché. | `ouvertures_editeur` | administration-de-l-editeur.md:45 |
| Produire l’export | N25.11 | Produit l’export limité à ce que la réquisition désigne, avec son empreinte. | `ouvertures_editeur` | administration-de-l-editeur.md:41 |
| Noter la prolongation | N25.11 | La fenêtre « Prolonger l’interdiction » note la nouvelle date, avec la pièce de l’autorité et le code de l’opérateur. | `ouvertures_editeur` | administration-de-l-editeur.md:45 |

### Sans effet

- Ouvrir un accès
- Voir l’accès

## Tâches

- `lectures_ouverture` : chaque page montrée pendant une ouverture y est notée, avant d’être montrée, par la fonction de la base `noter_une_page_lue`.

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| EM25.1 | `images-module-25/EM25.1-email-l-editeur-consulte-votre-societe`, `images-module-25/EM25.1-email-l-editeur-consulte-votre-societe-incident` |  |
| EM25.2 | `images-module-25/EM25.2-email-l-acces-de-l-editeur-est-ferme` |  |
| EM25.3 | `images-module-25/EM25.3-email-un-acces-pour-repondre-a-une-autorite` |  |
| N25.11 | `images-module-25/N25.11-cadre-rouge-charges`, `images-module-25/N25.11-cadre-rouge-identite`, `images-module-25/N25.11-cadre-rouge-parametres-fiscaux`, `images-module-25/N25.11-cadre-rouge-tva`, `images-module-25/N25.11-etat-demandee`, `images-module-25/N25.11-etat-expiree`, `images-module-25/N25.11-etat-ouverte`, `images-module-25/N25.11-etat-pages-lues`, `images-module-25/N25.11-etat-refermee`, `images-module-1d/images-module-25-N25.11-fenetre-produire-l-export`, `images-module-1d/images-module-25-N25.11-fenetre-prolonger-l-interdiction`, `images-module-25/N25.11-ouverte-cadre-rouge`, `images-module-25/N25.11-ouvertures-liste`, `images-module-25/N25.11-ouvrir-un-acces-incident`, `images-module-25/N25.11-ouvrir-un-acces-requisition`, `images-module-25/N25.11-page-interdite`, `images-module-25/N25.11-prendre-la-demande`, `images-module-25/N25.11-requisition-cachee` | Charges ; Ce qui est déjà saisi ; Charges de novembre 2027 ; La TVA du mois ; TVA du mois après le report du crédit : Novembre 2027 ; Identité de la société ; Identité légale ; Siège social |

## Boutons qui ouvrent

- « ✓ 3 » (N25.11)
- « ✓ » (N25.11)
- « ↩ » (N25.11)
- « ! » (N25.11)
- « ◦ » (N25.11)
- « Janv. » (N25.11)
- « Févr. » (N25.11)
- « Mars » (N25.11)
- « Avr. » (N25.11)
- « Mai » (N25.11)
- « Juin » (N25.11)
- « Juil. » (N25.11)
- « Août » (N25.11)
- « Sept. » (N25.11)
- « Oct. » (N25.11)
- « Nov. » (N25.11)
- « Déc. » (N25.11)
- « Ouvrir un accès » (N25.11) : N25.11 · Ouvrir un accès : incident

## Mène à

- `editeur/connexion` : « Déconnexion »
- `societe/assistance` : « Fermer l’accès », « Voir les pages lues »

## Tables

- `lectures_ouverture` : une page lue par l'éditeur pendant une ouverture ; la société où écrire étant vide pendant l'ouverture, seule la fonction de la base faite pour elle l'écrit, avant de montrer la page.
- `ouvertures_editeur` : un accès de l'éditeur, en lecture seule et pour 24 heures au plus, à l'espace d'une société (établissement vide) ou à un de ses établissements ; la fonction de la base qui le crée vérifie le propriétaire qui le demande, ou le geste à deux qui le décide ; la prise, la fermeture par l'opérateur, l'interdiction et les exports s'écrivent dans le contexte d'un geste de l'éditeur sur la société, jamais dans celui de l'ouverture, où rien ne s'écrit ; la fermeture à son terme, l'échéance d'une demande et la fin de l'interdiction, sans opérateur, passent par leur fonction de la base.

## Lot

- L84

## Fichiers communs

- `commun/isolation`, `commun/developpement-et-securite`, `commun/ecrans-et-gestes`, `commun/vitesse-et-tables-de-totaux`, `commun/emails-audit-et-fichiers`, `commun/outillage`, `commun/organisation`, `commun/espace-de-l-editeur`, `commun/ouvertures-de-l-editeur`, `commun/isolation-espace-de-la-societe`, `commun/demandes-repetees`, `commun/conservation`, `commun/tables-de-la-base`, `commun/securite-de-la-base`, `commun/fichiers-recus-et-place`

## Règles

<!-- RÈGLES -->
