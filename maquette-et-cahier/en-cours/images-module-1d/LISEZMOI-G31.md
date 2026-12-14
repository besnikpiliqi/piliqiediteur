# Lot G3.1 (14/12/2026) : menus de l'espace de la société selon la règle de « Mon cabinet »

Les images de l'espace de la société d'une société liée prennent le menu que donnent les règles et les pages de référence : l'écran ne change pas, seul son menu (et, pour les pages au menu de REF-2, son en-tête). Chaque image porte dans sa bande une ligne par changement, avec la ligne de règle qui le dit.

## Ce qui change dans le menu

- Le groupe « Avec votre cabinet » (marque « proposé », note « Ces écrans n'existent pas encore… ») devient le groupe « Mon cabinet », sans marque ni note, avec, dans cet ordre, « Vue d'ensemble », « Messages », « Documents », « Comptabilité », « Déclarations », « Paie », « Juridique », « Mission et honoraires », « Le dossier vu par le cabinet », « Liaison et partage » (`ecrans.md` l. 103 ; `cabinets.md` l. 83 ; `isolation-cabinets.md` l. 49 ; QM23, option a). Une image peut omettre une entrée, jamais en montrer une que le compte n'a pas (`nouveau-piliqi.md` l. 34) : « Paie » ne s'ajoute qu'aux pages de référence et aux menus des comptes qui l'ont.
- Retirés du groupe : « À faire », qui se lit dans le tableau de bord (`tableau-de-bord.md` l. 31 ; QM24, option a) ; « Banque » et « Trésorerie », qui ne sont que dans « Finances » (`ecrans.md` l. 103) ; « Contrôles », qui n'est que dans « Comptabilité » (`comptabilite.md` l. 101) ; « Registres et occasions », qui devient « Stock et occasions », hors de « Mon cabinet », pour qui lit le livre de police, jamais le cabinet lié (`isolation-espace-de-la-societe.md` l. 46 ; QM27, option a).
- « Cabinet comptable » ne reste qu'au propriétaire (`cabinets.md` l. 83).
- L'administrateur d'une sélection d'établissements n'a pas le groupe : « Mon cabinet » ne s'ouvre pas à lui (`comptes-et-equipe.md` l. 65).
- Entrée ouverte déplacée : « À faire » ouvre « Tableau de bord » ; « Registres et occasions » ouvre « Stock et occasions » ; « Banque » ou « Trésorerie » ouvre l'entrée de « Finances » (titre « Finances » ajouté s'il manquait) ; « Contrôles » ouvre l'entrée de « Comptabilité ».

## Comment les images ont été faites

- Pages de Claude : corrigées à leur place (235 pages).
- Écrans de la maquette unique et images déjà acceptées : leur page ne change pas ; la correction est une page à part dans `images-module-1d/`, nommée `<dossier>-<page>.html`, avec la ligne « Correction proposée » (elle s'applique, sauf si l'éditeur dit non) et ce qui s'ajoute entouré de tirets « Ajout » (198 pages à part nouvelles, 21 pages à part existantes corrigées).
- Copies : 83 copies de `images-module-1c/` (45) et `images-module-1d/` (38) recopiées depuis la page corrigée (la page à part quand il y en a une), avec leurs quatre images.
- Laissées telles quelles : `images-module-1d/images-module-03-E3.1-parametres-fiscaux-page-fermee.html` et `images-module-1d/images-module-24-E24.7-a-attribuer-sans-le-bouton.html`, pages à part déjà faites hors de ce lot ; `images-module-10/F10.7-banque-sous-mon-cabinet.html`, « Correction proposée » qui montre exprès « Banque » sous « Mon cabinet » (sa correction est N10.5).
- Aucune page `depart-` n'est créée ni changée : l'état d'avant de chaque page est celui du commit `b1faad52` de la branche `claude/sauvegarde-maquette-cahier` ; pour une page à part, c'est sa page d'origine, qui ne change pas.

## Pages au menu de REF-2 (« Espace client (proposé) »)

REF-2 est retirée (une seule page de référence par sorte de compte ; celle du propriétaire est REF-1) et gardée pour mémoire. Les 98 autres pages qui avaient son menu (86 corrigées, dont 40 pages à part nouvelles, et 12 copies recopiées) prennent :

- l'en-tête « Administration de la société » (`ecrans.md` l. 72 et l. 101) ;
- le menu de la page de référence du compte :
  - J. Morel, propriétaire de SAS Atelier Morel : REF-1, sans « Stock et occasions » (pas d'établissement « Objets d'occasion »), avec « Paie » (lettre de mission du dossier 0427) ;
  - S. Renaud, propriétaire de SARL Hôtel des Tilleuls : REF-1, sans « Stock et occasions » ni « Paie » ;
  - R. Lambert et A. Roux, administrateurs de tous les établissements de SAS Atelier Morel : REF-3, avec « Rémunérations » et « Paie », sans « Télécharger les documents » ni « Stock et occasions » ;
  - N. Bernard, administrateur de tous les établissements de SAS Atelier Morel, sans « Paie » : REF-3, sans « Stock et occasions » ;
  - C. Lemoine, administratrice d'une sélection de SAS Mobile Express : REF-4, sans « Fournisseurs » ;
- l'entrée ouverte de la page, « À faire » devenant « Tableau de bord » (`ecrans.md` l. 102).

## Pages de référence changées à la main

- REF-1 : « Achats et dépenses » après « Recettes », « Stock et occasions » après « Fournisseurs », « Paie » dans « Mon cabinet », « Contrôles » dans « Comptabilité ».
- REF-3 : « Achats et dépenses » et « Stock et occasions » après « Recettes ».
- REF-4 : « Achats et dépenses » après « Recettes », « Stock et occasions » après « Fournisseurs » ; citation de « Établissements » corrigée (`isolation-et-lectures.md` l. 53 et l. 54).
- REF-7 : rôle de l'en-tête « Administrateur · Montreuil · Croix-de-Chavaux », sans la portée (`ecrans.md` l. 72).
- REF-11 et REF-12 : « Juridique » après « Portefeuille » (`missions-du-cabinet.md` l. 50 ; QM22, option a).
- REF-14 : « Achats et dépenses » après « Recettes ».
- REF-2 : ligne « Retiré · page de référence ».

## Signalé, non corrigé

- Les en-têtes de L. Fontaine varient selon les pages de l'espace de la société (« Administrateur · SAS Mobile Express », « Administrateur, tous les établissements · … ») : aucune règle ne fixe cet en-tête hors du panneau d'un établissement.
