---
paths:
  - "app/Domain/Comptabilite/**/ArreteDesComptes*"
  - "app/Domain/Comptabilite/**/ANouveaux*"
  - "app/Filament/Societe/**/ClotureDeLExercice*"
  - "app/Filament/Societe/**/ArreterLesComptes*"
  - "tests/**/ClotureExercice*"
  - "tests/**/ArreterLesComptes*"
  - "database/migrations/*_create_comptes_annuels_table.php"
  - "database/migrations/*_create_travaux_inventaire_table.php"
---

# Clôture de l’exercice

Travaux d'inventaire, arrêté des comptes, comptes annuels et liasse, déclaration 2035 à la déclaration contrôlée, clôture et à-nouveaux ; leurs règles sont dans commun/cloture-et-comptes-annuels.

## Boutons qui l’ouvrent

- « Clôture de l’exercice » (entrée de menu) : Propriétaire et administrateur de tous les établissements, gestes pour qui tient la comptabilité
- « Arrêter les comptes » (page hors menu) : Propriétaire et expert-comptable qui tiennent la comptabilité
- « Travaux d’inventaire, Clôture, Comptes annuels et liasse (sous-onglets de « Comptabilité » du dossier en « Tenue dans PILIQI ») » (onglet du dossier) : Équipe du dossier qui tient la comptabilité de la société

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Clôturer l’exercice | N11.10 | Clôt l’exercice et génère les à-nouveaux de l’exercice suivant ; refusé tant qu’un mois n’est pas figé, qu’une écriture est au brouillard ou que `4711` n’est pas soldé et, avec un cabinet lié chargé de la présentation des comptes, tant qu’il n’a pas terminé. | `exercices`, `ecritures`, `lignes_ecriture`, `soldes_comptes_jour` | CCB29, CCB40, CCB46, MET54 |
| Préparer la liasse | N11.11 | Prépare la liasse depuis la balance de clôture, chaque case avec ses comptes. | `comptes_annuels`, `valeurs_declaration` | CCB21 |
| Préparer la 2035 | N11.21 | Prépare la déclaration 2035 depuis les écritures validées, chaque case avec ses comptes. | `comptes_annuels`, `valeurs_declaration` | CCB62 |
| Enregistrer les cases | N11.11, N11.21 | Enregistre les cases que PILIQI ne sait pas remplir (exercice précédent, annexe, liasse, ou 2035 dont il recalcule le bénéfice). | `valeurs_declaration` | CCB14, CCB21, CCB62 |
| Enregistrer le dépôt (2035) | N11.21 | Note le dépôt fait hors de PILIQI, avec son accusé : l’échéance devient « faite ». | `echeances`, `fichiers_en_controle_societe` | CCB23, CCB62 |
| Arrêter les comptes | N11.11 | La fenêtre fige les comptes annuels, leur catégorie et leur PDF. | `comptes_annuels`, `valeurs_declaration` | CCB13, CCB14, CCB15, CCB16 |
| Valider | N11.9 | Valide un travail d’inventaire, ou la dotation proposée, et son écriture au journal `IN`. | `travaux_inventaire`, `annuites_amortissement`, `ecritures`, `lignes_ecriture`, `soldes_comptes_jour`, `lignes_a_lettrer`, `pieces_internes` | CCB30, CCB31, CCB33, CCB66, CPT30 |
| Ajouter le travail | N11.9 | Ajoute un travail d’inventaire saisi à la main, avec ses lignes d’écriture. | `travaux_inventaire`, `ecritures`, `lignes_ecriture` | CCB30, CCB33 |
| Reprendre | N11.9 | Reprend un travail « sans objet », tant que les comptes ne sont pas arrêtés. | `travaux_inventaire` | CCB30 |
| Marquer sans objet | N11.9 | Dit un travail que PILIQI ne calcule pas « sans objet », avec un motif. | `travaux_inventaire` | CCB30 |

### Sans effet

- Télécharger
- Télécharger (tableur)
- Télécharger (PDF)
- Ajouter un travail
- Noter le dépôt
- Passer à la clôture

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| F16.17 | `images-module-16/F16.17-cloture-compte-4711-et-etats` | Clôture de l’exercice ; Exercice 2027 ; Les six étapes ; États de rapprochement au 31/12/2027 |
| N11.10 | `images-module-11/N11.10-cloture-etapes`, `images-module-11/N11.10-cloturer-l-exercice`, `images-module-11/N11.10-exercice-clos`, `images-module-1d/images-module-11-N11.10-lecture-seule`, `images-module-11/N11.10-mois-non-figes`, `images-module-1c/images-module-11-N11.10-lecture-seule`, `images-module-1d/images-module-11-N11.10-cloture-attend-le-comptable` | Clôture de l’exercice ; Exercice 2027 ; Les six étapes ; Fichier des écritures comptables |
| N11.11 | `images-module-11/N11.11-apercu-pdf-comptes-annuels-arretes`, `images-module-11/N11.11-apercu-pdf-liasse-fiscale-preparee`, `images-module-11/N11.11-arreter-les-comptes`, `images-module-11/N11.11-comptes-annuels`, `images-module-11/N11.11-comptes-arretes`, `images-module-11/N11.11-entrepreneur-individuel`, `images-module-1d/images-module-11-N11.11-lecture-seule`, `images-module-11/N11.11-liasse-preparee`, `images-module-11/N11.11-societe-micro-entreprise`, `images-module-1c/images-module-11-N11.11-lecture-seule` | Comptes annuels et liasse ; Taille de la société ; Bilan au 31/12/2027 · actif ; Bilan au 31/12/2027 · passif ; Compte de résultat de 2027 ; Annexe ; Téléchargements ; Liasse fiscale de 2027 |
| N11.17 | `images-module-11/N11.17-page-cloture-exercice-menu-entrepreneur-individu` | Clôture de l’exercice ; Exercice 2027 ; Les six étapes |
| N11.21 | `images-module-1d/images-module-11-N11.21-declaration-2035-a-preparer`, `images-module-1d/images-module-11-N11.21-declaration-2035-preparee`, `images-module-1d/images-module-11-N11.21-fenetre-noter-le-depot` | Comptes annuels et liasse ; Déclaration 2035 des revenus 2027 ; Rubriques de la 2035 et de ses annexes ; Cases à saisir ; Noter le dépôt |
| N11.9 | `images-module-11/N11.9-ajouter-un-travail`, `images-module-1d/images-module-11-N11.9-lecture-seule`, `images-module-11/N11.9-liste-travaux-inventaire-apres-marquer-sans-obje`, `images-module-11/N11.9-sans-objet-avec-motif`, `images-module-11/N11.9-tout-valide`, `images-module-11/N11.9-travail-inventaire-repris-sans-objet-faire-avant`, `images-module-11/N11.9-travaux-d-inventaire`, `images-module-11/N11.9-valider-le-stock`, `images-module-11/N11.9-valider-les-dotations`, `images-module-11/N11.9-valider-une-charge-constatee-d-avance`, `images-module-1c/images-module-11-N11.9-lecture-seule`, `images-module-1d/images-module-11-N11.9-fenetre-valider-l-impot` | Travaux d’inventaire ; Exercice 2027 ; Travaux à faire avant la clôture |

## Boutons qui ouvrent

- « i » (N11.11)
- « Retour aux comptes annuels » (N11.11) : N11.11 · Comptes annuels et liasse
- « Voir les travaux » (N11.10) : N11.9 · Travaux d’inventaire
- « Voir les comptes annuels » (N11.10) : N11.11 · Comptes annuels et liasse
- « Autres gestes » (N11.9)
- « Sans objet » (N11.9) : N11.9 · Travaux d’inventaire · marquer sans objet
- « Noter le dépôt » (N11.21) : N11.21 · Noter le dépôt

## Mène à

- `societe/banque` : « Voir la banque »
- `societe/ecritures` : « Voir les écritures »
- `societe/grand-livre-et-balance` : « Voir la balance »
- `societe/fichier-des-ecritures` : « Télécharger »

## Tables

- `comptes_annuels` : les comptes annuels d'un exercice et sa liasse fiscale, leur catégorie, leur arrêté et leur PDF ; leurs cases sont dans `valeurs_declaration`.
- `travaux_inventaire` : les travaux d'inventaire d'un exercice, proposés par PILIQI ou saisis, puis validés par leur écriture, ou dits « Sans objet ».

## Lot

- L104

## Fichiers communs

- `commun/isolation`, `commun/isolation-espace-de-la-societe`, `commun/developpement-et-securite`, `commun/ecrans-et-gestes`, `commun/emails-audit-et-fichiers`, `commun/conservation`, `commun/vitesse-et-tables-de-totaux`, `commun/outillage`, `commun/demandes-repetees`, `commun/isolation-cabinets`, `commun/ecritures-comptables`, `commun/versions-des-regles-fiscales`, `commun/cloture-et-comptes-annuels`, `commun/banque-et-rapprochement`, `commun/controles-comptables`, `commun/organisation`, `commun/fichiers-recus-et-place`, `commun/fonctions-de-la-societe`, `commun/ce-que-voit-un-cabinet`

## Règles

### Comptabilité de la société

- [CPT79] Comptes annuels, liasse fiscale, bilan d'ouverture, clôture et à-nouveaux, travaux d'inventaire, immobilisations, banque, contrôles, trésorerie, impôts et taxes : voir « Comptabilité de la société : clôture, banque et trésorerie ».

### Lois à relire avant leur lot · [LOI193] Comptabilité de la société (lot à créer au plan)

- [LOI195] **S089** · Code de commerce, D. 123-200, version en vigueur : seuils de la catégorie de la société pour ses comptes annuels. Règle : « Comptabilité de la société : clôture, banque et trésorerie », « PILIQI propose la catégorie de la société ».
