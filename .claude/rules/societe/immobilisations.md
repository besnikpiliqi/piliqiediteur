---
paths:
  - "app/Domain/Comptabilite/**/Immobilisation*"
  - "app/Domain/Comptabilite/**/Amortissement*"
  - "app/Filament/Societe/**/Immobilisations*"
  - "tests/**/Immobilisations*"
  - "database/migrations/*_create_annuites_amortissement_table.php"
  - "database/migrations/*_create_immobilisations_table.php"
---

# Immobilisations

Fiches d'immobilisation, plan d'amortissement, registre des immobilisations et des amortissements.

## Boutons qui l’ouvrent

- « Immobilisations » (entrée de menu) : Propriétaire et administrateur de tous les établissements, gestes pour qui tient la comptabilité
- « Immobilisations (sous-onglet de « Comptabilité » du dossier en « Tenue dans PILIQI ») » (onglet du dossier) : Équipe du dossier qui tient la comptabilité de la société

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Enregistrer | N11.8 | Crée la fiche saisie à la main, avec son libellé, son compte, sa valeur, sa mise en service et sa durée. | `immobilisations` | CCB28, CCB33 |
| Enregistrer la cession | N11.8 | Note la sortie de la fiche, cession avec son prix ou mise au rebut, et propose au brouillard la dotation jusqu’à ce jour et l’écriture de sortie. | `immobilisations`, `annuites_amortissement`, `ecritures`, `lignes_ecriture`, `pieces_internes` | CCB33, CPT70 |

### Sans effet

- Télécharger (tableur)
- Télécharger (PDF)
- Ajouter une immobilisation
- Télécharger le tableau des immobilisations
- Sortir ou céder
- Télécharger le plan

## Tâches

- `annuites_amortissement` : la dotation proposée et sa validation, par les travaux d’inventaire de societe/cloture-de-l-exercice. (CCB30, CCB33)

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| N11.17 | `images-module-11/N11.17-apercu-pdf-registre-immobilisations-amortissemen`, `images-module-11/N11.17-registre-des-immobilisations-et-des-amortissements` | Registre des immobilisations et des amortissements ; Exercice 2027 |
| N11.8 | `images-module-11/N11.8-ajouter-sans-date`, `images-module-11/N11.8-ajouter-une-immobilisation`, `images-module-11/N11.8-apercu-pdf-plan-amortissement-immobilisation`, `images-module-11/N11.8-apercu-pdf-tableau-immobilisations-amortissement`, `images-module-11/N11.8-immobilisation-fiche`, `images-module-11/N11.8-immobilisation-imprimante`, `images-module-11/N11.8-immobilisations`, `images-module-1d/images-module-11-N11.8-immobilisations-administrateur`, `images-module-11/N11.8-sortir-ou-ceder`, `images-module-1c/images-module-11-N11.8-immobilisations-administrateur` | Immobilisations ; Immobilisations de la société ; Serveur et sauvegarde ; Plan d’amortissement ; Imprimante d’étiquettes |

## Boutons qui ouvrent

- « i » (N11.8)
- « Postes de caisse · Paris 11e » (N11.8) : N11.8 · Serveur et sauvegarde
- « Postes de caisse · Montreuil » (N11.8) : N11.8 · Serveur et sauvegarde
- « Serveur et sauvegarde » (N11.8) : N11.8 · Serveur et sauvegarde
- « Agencement de l’établissement de Vincennes » (N11.8) : N11.8 · Serveur et sauvegarde
- « Vitrines et mobilier · Montreuil » (N11.8) : N11.8 · Serveur et sauvegarde
- « Banc de réparation et outillage » (N11.8) : N11.8 · Serveur et sauvegarde
- « Imprimante d’étiquettes » (N11.8) : N11.8 · Imprimante d’étiquettes
- « Retour à la liste » (N11.8) : N11.8 · Immobilisations

## Mène à

- `societe/charges` : « CHG-2027-00036 »

## Tables

- `annuites_amortissement` : la dotation aux amortissements d'une immobilisation pour un exercice, proposée par PILIQI, puis validée ou corrigée.
- `immobilisations` : la fiche de chaque immobilisation de la société, née d'une ligne de charge validée, du bilan d'ouverture ou d'une saisie à la main, et sa sortie.

## Lot

- L104, L61

## Fichiers communs

- `commun/isolation`, `commun/isolation-espace-de-la-societe`, `commun/developpement-et-securite`, `commun/ecrans-et-gestes`, `commun/emails-audit-et-fichiers`, `commun/conservation`, `commun/vitesse-et-tables-de-totaux`, `commun/outillage`, `commun/demandes-repetees`, `commun/ecritures-comptables`, `commun/cloture-et-comptes-annuels`, `commun/organisation`, `commun/tables-de-la-base`, `commun/securite-de-la-base`, `commun/fichiers-recus-et-place`, `commun/fonctions-de-la-societe`, `commun/ce-que-voit-un-cabinet`

## Règles

### Comptabilité de la société : clôture, banque et trésorerie

- [CCB33] Immobilisations et inventaire : une ligne de charge cochée « Immobilisation » validée crée, dans un exercice tenu dans PILIQI seulement, une fiche d'immobilisation (compte, libellé, base HT et TVA non déductible comprise, date de mise en service saisie, durée saisie), donnée de la société ; dans tout autre exercice, aucune fiche ne naît, et la case garde ses autres effets (ligne 19 de la CA3 ; voir « Charges et TVA », « met sa TVA déductible en ligne 19 », et « Prorata et crédit de TVA », « Chaque immobilisation d'une société mixte ») ; PILIQI calcule seulement l'amortissement linéaire au prorata des jours (année de 360 jours), et propose à la clôture l'écriture `6811` contre `28…` au journal `IN`, que qui tient la comptabilité valide ou corrige ; le dégressif, les composants, les charges et produits constatés d'avance et les provisions se saisissent en écritures d'inventaire, PILIQI n'en calculant aucun ; « Ajouter une immobilisation » crée à la main, dans un exercice tenu dans PILIQI seulement, la fiche d'un bien entré sans charge (apport, bien affecté à l'activité), dont l'écriture d'entrée se saisit à part ; « Sortir ou céder » note la date de la sortie, mise au rebut ou cession avec son prix HT, et propose au journal `IN`, que qui tient la comptabilité valide ou corrige, la dotation jusqu'à ce jour, puis la sortie du bien : le cumul de ses amortissements au débit de `28…` et sa valeur nette au débit de `657`, contre son compte ; le prix d'une cession se compte en `757` par sa facture, à la ligne « Cession d'un bien d'investissement de la société », jamais par ce geste (décision de Claude, option recommandée).
- [CCB63] Repères que donnent l'aide et la fiche, sans rien imposer (décision de Claude, option recommandée) : un matériel, un outillage, un meuble de bureau ou un logiciel de 500 € HT au plus, prix de tout l'ensemble, peut rester une charge, sauf l'équipement complet d'un local (BOI-BIC-CHG-20-30-10) ; durées d'usage indicatives : matériel de transport 4 à 5 ans, outillage et matériel de bureau 5 à 10 ans, matériel 7 à 10 ans, mobilier 10 ans, agencements et installations 10 à 20 ans (BOI-BIC-AMT-10-40-30). Qui tient la comptabilité saisit la durée réelle d'utilisation.
