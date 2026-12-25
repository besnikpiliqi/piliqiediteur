---
paths:
  - "app/Filament/Societe/**/Charges*"
  - "app/Filament/Societe/**/NotesDeFrais*"
  - "app/Filament/Societe/**/MesVehicules*"
  - "app/Domain/Charges/**/*Charge*"
  - "app/Domain/Charges/**/*{Comparaison,DeLEtat,ValideePar,ConfirmationRequise}*"
  - "tests/Feature/Charges/**"
---

# Charges : écrans

Suite de `societe/charges`.

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| C10.2 | `images-module-10/C10.2-ajouter-une-charge-saint-martin-ht-et-taxe-de-la-piece`, `images-module-20b/F20b.1-C10.2-ajouter-une-charge-saint-martin-ht-et-taxe-de-la-piece-pieces` | Charges ; Ce qui est déjà saisi ; Charges de novembre 2027 ; La TVA du mois ; TVA du mois après le report du crédit : Novembre 2027 |
| C20 | `images-module-1d/images-module-24-C20-charges-apres-retrait` | Charges ; Ce qui est déjà saisi ; Charges de novembre 2027 |
| C27 | `images-module-1d/images-module-24-C27-charge-en-attente-de-sa-piece` | Charges ; Charges de janvier 2028 |
| E10.1 | `images-module-1d/images-module-10-E10.1-ajouter-une-charge-article-283`, `images-module-1d/images-module-10-E10.1-ajouter-une-charge-bien-union`, `images-module-1d/images-module-10-E10.1-ajouter-une-charge-cadeau`, `images-module-1d/images-module-10-E10.1-ajouter-une-charge-carburant`, `images-module-1d/images-module-10-E10.1-ajouter-une-charge-debits-et-immobilisation`, `images-module-1d/images-module-10-E10.1-ajouter-une-charge-hotel-en-deplacement`, `images-module-1d/images-module-10-E10.1-ajouter-une-charge-ligne-mixte`, `images-module-1d/images-module-10-E10.1-ajouter-une-charge-saint-martin`, `images-module-1d/images-module-10-E10.1-ajouter-une-charge-service-hors-de-france`, `images-module-1d/images-module-10-E10.1-ajouter-une-charge-sous-traitance`, `images-module-1d/images-module-10-E10.1-charges-avoir-fournisseur`, `images-module-1d/images-module-10-E10.1-charges-entete-et-tva-du-mois`, `images-module-1d/images-module-10-E10.1-charges-franchise-ou-forfait-agricole`, `images-module-1d/images-module-10-E10.1-charges-menu-reprendre-et-avoir`, `images-module-1d/images-module-10-E10.1-charges-societe-mixte-sans-prorata`, `images-module-1d/images-module-10-E10.1-charges-societe-suspendue`, `images-module-1d/images-module-10-E10.1-charges-tva-du-mois-remboursement-demande`, `images-module-20/F20.2-E10.1-ajouter-une-charge-carburant-pieces`, `images-module-20b/F20b.1-E10.1-ajouter-une-charge-article-283-pieces`, `images-module-20b/F20b.1-E10.1-ajouter-une-charge-bien-union-pieces`, `images-module-20b/F20b.1-E10.1-ajouter-une-charge-cadeau-pieces`, `images-module-20b/F20b.1-E10.1-ajouter-une-charge-debits-et-immobilisation-pieces`, `images-module-20b/F20b.1-E10.1-ajouter-une-charge-hotel-en-deplacement-pieces`, `images-module-20b/F20b.1-E10.1-ajouter-une-charge-ligne-mixte-pieces`, `images-module-20b/F20b.1-E10.1-ajouter-une-charge-saint-martin-pieces`, `images-module-20b/F20b.1-E10.1-ajouter-une-charge-service-hors-de-france-pieces`, `images-module-20b/F20b.1-E10.1-ajouter-une-charge-sous-traitance-pieces` | Charges ; Ce qui est déjà saisi ; Charges de novembre 2027 ; La TVA du mois ; TVA du mois après le report du crédit : Novembre 2027 ; TVA des charges ; TVA du mois après le report du crédit : Septemb… |
| E10.2 | `images-module-1d/images-module-10-E10.2-ajouter-une-charge-etablissement`, `images-module-1d/images-module-10-E10.2-charges-etablissement-ferme`, `images-module-1d/images-module-10-E10.2-charges-etablissement-ligne-mixte`, `images-module-20/F20.2-E10.2-ajouter-une-charge-etablissement-pieces` | Charges de l’établissement ; Ce qui est déjà saisi ; Charges de novembre 2027 ; La TVA du mois |
| E20.6 | `images-module-1d/images-module-20-E20.6-charges-lecture-d-une-piece-en-plusieurs-fichiers`, `images-module-1d/images-module-20-E20.6-charges-lecture-d-une-piece-illisible-corriger` | Charges de l’établissement ; Ce qui est déjà saisi ; Charges de novembre 2027 ; La TVA du mois |
| E4.12 | `images-module-1d/images-module-04-E4.12-charges-fournisseur-de-la-societe`, `images-module-20/F20.2-E4.12-charges-fournisseur-de-la-societe-pieces` | Charges ; Ce qui est déjà saisi ; Charges de novembre 2027 ; La TVA du mois ; TVA du mois après le report du crédit : Novembre 2027 |
| E9.7 | `images-module-1d/images-module-09-E9.7-ajouter-un-type-de-charge`, `images-module-1d/images-module-09-E9.7-charges-a-valider-d-une-facture-recue`, `images-module-1d/images-module-09-E9.7-supprimer-un-type-de-charge` | Charges ; Ce qui est déjà saisi ; Charges de novembre 2027 ; La TVA du mois ; TVA du mois après le report du crédit : Novembre 2027 |
| F10.13 | `images-module-10/F10.13-ajouter-une-charge-autoliquidation`, `images-module-20b/F20b.1-F10.13-ajouter-une-charge-autoliquidation-pieces` | Charges ; Ce qui est déjà saisi ; Charges de novembre 2027 ; La TVA du mois ; TVA du mois après le report du crédit : Novembre 2027 |
| F10.5 | `images-module-10/F10.5-charges-sans-les-remboursements` | Charges ; Ce qui est déjà saisi ; Charges de novembre 2027 ; La TVA du mois ; TVA du mois après le report du crédit : Novembre 2027 |
| F10.8 | `images-module-10/F10.8-ajouter-une-charge-taux`, `images-module-20b/F20b.1-F10.8-ajouter-une-charge-taux-pieces` | Charges ; Ce qui est déjà saisi ; Charges de novembre 2027 ; La TVA du mois ; TVA du mois après le report du crédit : Novembre 2027 |
| F10.9 | `images-module-10/F10.9-ajouter-une-charge-nature-de-la-ligne`, `images-module-20b/F20b.1-F10.9-ajouter-une-charge-nature-de-la-ligne-pieces` | Charges ; Ce qui est déjà saisi ; Charges de novembre 2027 ; La TVA du mois ; TVA du mois après le report du crédit : Novembre 2027 |
| F4.12 | `images-module-20b/F20b.1-F4.12-charges-aide-du-fournisseur-pieces`, `images-module-04/F4.12-charges-aide-du-fournisseur` | Charges ; Ce qui est déjà saisi ; Charges de novembre 2027 ; La TVA du mois ; TVA du mois après le report du crédit : Novembre 2027 |
| N10.1 | `images-module-10/N10.1-choix-mois-reprendre-ce-mois-ci-nouvelle-charge`, `images-module-10/N10.1-choix-mois-reprendre-ce-mois-ci-nouvelle-charge-apres`, `images-module-10/N10.1-confirmation-supprimer-charge-charge-valider-cha`, `images-module-10/N10.1-confirmation-supprimer-charge-charge-valider-cha-apres`, `images-module-10/N10.1-fenetre-charges-d-une-case`, `images-module-10/N10.1-fenetre-corriger-avec-motif-charge-validee-extou`, `images-module-10/N10.1-fenetre-corriger-avec-motif-charge-validee-extou-apres`, `images-module-10/N10.1-fenetre-piece-charge-apercu-piece-detail-charge`, `images-module-10/N10.1-fenetre-types-charge-types-habituels-coches-type` | Charges ; Ce qui est déjà saisi ; Charges de novembre 2027 ; La TVA du mois ; TVA du mois après le report du crédit : Novembre 2027 |
| N10.10 | `images-module-10/N10.10-etat-annuel-des-trajets`, `images-module-10/N10.10-etat-annuel-des-trajets-sans-trajet` | État annuel des trajets ; Trajets de 2027 ; Cumul de l’année |
| N10.11 | `images-module-10/N10.11-trajet-dans-les-charges`, `images-module-10/N10.11-trajet-dans-les-charges-refus-carte-grise`, `images-module-10/N10.11-trajet-dans-les-charges-sans-trajet` | Charges ; Charges de décembre 2027 ; État du trajet ; La TVA du mois ; TVA du mois après le report du crédit : Novembre 2027 |
| N10.3 | `images-module-10/N10.3-charges-societe-m-brunet-ferme-val-regime-agrico`, `images-module-10/N10.3-charges-societe-s-carpentier-domaine-cedres-regi` | Charges ; Charges de novembre 2027 |
| N10.4 | `images-module-20/F20.6-N10.4-piece-deja-deposee-message`, `images-module-20/F20.6-N10.4-remplacer-la-piece-ancienne-gardee`, `images-module-10/N10.4-aucune-note`, `images-module-10/N10.4-deposer-une-note`, `images-module-10/N10.4-fenetre-ajouter-trajet-deplacement-avec-mon-vehi`, `images-module-10/N10.4-fenetre-ajouter-trajet-deplacement-avec-mon-vehi-apres`, `images-module-10/N10.4-lecture-seule`, `images-module-10/N10.4-mes-notes-de-frais`, `images-module-10/N10.4-piece-deja-deposee`, `images-module-10/N10.4-remplacer-la-piece` | Mes notes de frais ; Mes notes |
| N10.6 | `images-module-10/N10.6-charges-societe-vues-administrateur-selection-et` | Charges ; Charges de novembre 2027 |
| N10.8 | `images-module-10/N10.8-ajouter-un-trajet`, `images-module-10/N10.8-ajouter-un-trajet-premier-trajet`, `images-module-10/N10.8-ajouter-un-trajet-refus-kilometres` | Mes notes de frais ; Mes notes |
| N10.9 | `images-module-10/N10.9-fenetre-changer-l-adresse-de-contact`, `images-module-10/N10.9-fenetre-changer-l-adresse-de-contact-apres`, `images-module-10/N10.9-fenetre-changer-le-nom`, `images-module-10/N10.9-fenetre-changer-le-nom-apres`, `images-module-10/N10.9-mes-vehicules`, `images-module-10/N10.9-mes-vehicules-refus-format`, `images-module-10/N10.9-mes-vehicules-vide` | Votre profil ; Votre compte ; Votre nom ; Adresse e-mail de contact (facultative) ; Mot de passe ; Double authentification ; Mes véhicules |
| N17.12 | `images-module-17/N17.12-charge-validee-collaboratrice`, `images-module-17/N17.12-modification-charge-formulaire-edition`, `images-module-17/N17.12-modification-charge-formulaire-edition-apres` | SAS Lebrun Mobile ; Ce qui est déjà saisi ; Charges de novembre 2027 ; La TVA du mois ; TVA du trimestre après le report du crédit : 4e trimestre 2027 |
| N20.2 | `images-module-20b/N20.2-fenetre-types-charge-societe-liste-types-societe` | Charges ; Ce qui est déjà saisi ; Charges de novembre 2027 ; La TVA du mois ; TVA du mois après le report du crédit : Novembre 2027 |
| N20.6 | `images-module-20b/N20.6-confirmation-suppression-charge-valider`, `images-module-20b/N20.6-confirmation-suppression-charge-valider-apres`, `images-module-20/N20.6-email-compte-bancaire-a-confirmer`, `images-module-20/N20.6-email-compte-bancaire-confirme`, `images-module-20/N20.6-email-compte-bancaire-enregistre`, `images-module-20/N20.6-email-compte-bancaire-refuse`, `images-module-20/N20.6-fenetre-corriger-charge-validee-motif-obligatoir`, `images-module-20/N20.6-fenetre-corriger-charge-validee-motif-obligatoir-apres`, `images-module-20b/N20.6-fenetre-ecrire-chiffres-charge-deposee-sans-chif`, `images-module-20b/N20.6-fenetre-ecrire-chiffres-charge-deposee-sans-chif-apres` | Charges de l’établissement ; Ce qui est déjà saisi ; Charges de novembre 2027 ; La TVA du mois |
| N2b | `images-module-2b/N2b-fenetre-ajouter-vehicule-profil-type-puissance-i`, `images-module-2b/N2b-fenetre-ajouter-vehicule-profil-type-puissance-i-apres` | Votre profil ; Votre compte ; Votre nom ; Adresse e-mail de connexion ; Mot de passe ; Double authentification ; Appareils de confiance ; Vos appareils et connexions |
| N9.7 | `images-module-09/N9.7-confirmation-supprimer-charge-valider`, `images-module-09/N9.7-confirmation-supprimer-charge-valider-apres`, `images-module-09/N9.7-lecture-piece-charge-ecran-lecture-pieces` | Charges ; Ce qui est déjà saisi ; Charges de novembre 2027 ; La TVA du mois ; TVA du mois après le report du crédit : Novembre 2027 |
| R14.2 | `images-module-17/F17.12-R14.2-charges-collaboratrice`, `images-module-17/F17.12-R14.2-renvoyer-une-charge`, `images-module-14/R14.2-apercu-piece-charge`, `images-module-14/R14.2-charges-assistante`, `images-module-14/R14.2-charges-sans-report-du-credit`, `images-module-14/R14.2-charges-sans-signataire`, `images-module-14/R14.2-fenetre-ajouter-une-charge`, `images-module-14/R14.2-fenetre-ajouter-une-charge-apres`, `images-module-14/R14.2-fenetre-ajouter-une-charge-assistante`, `images-module-14/R14.2-fenetre-ajouter-une-charge-assistante-apres`, `images-module-14/R14.2-fenetre-ajouter-une-charge-sans-signataire`, `images-module-14/R14.2-fenetre-ajouter-une-charge-sans-signataire-apres`, `images-module-14/R14.2-fenetre-ajouter-une-charge-signataire`, `images-module-14/R14.2-fenetre-ajouter-une-charge-signataire-apres`, `images-module-14/R14.2-fenetre-charges-d-une-case`, `images-module-14/R14.2-fenetre-corriger-une-charge`, `images-module-14/R14.2-fenetre-corriger-une-charge-apres`, `images-module-14/R14.2-fenetre-supprimer-une-charge`, `images-module-14/R14.2-fenetre-supprimer-une-charge-apres`, `images-module-14/R14.2-renvoyer-une-charge` | SAS Lebrun Mobile ; Ce qui est déjà saisi ; Charges de novembre 2027 ; La TVA du mois ; TVA du trimestre après le report du crédit : 4e trimestre 2027 ; SAS Atelier Morel ; TVA du mois après le repor… |
| X9.1 | `images-module-09-exemples/X9.1-charge-loyer` | Charges ; Ce qui est déjà saisi ; Charges de novembre 2027 |
| X9.10 | `images-module-09-exemples/X9.10-charge-cadeaux` | Charges ; Ce qui est déjà saisi ; Charges de novembre 2027 |
| X9.2 | `images-module-09-exemples/X9.2-charge-electricite` | Charges ; Ce qui est déjà saisi ; Charges de novembre 2027 |
| X9.3 | `images-module-09-exemples/X9.3-charge-telephone` | Charges ; Ce qui est déjà saisi ; Charges de novembre 2027 |
| X9.4 | `images-module-09-exemples/X9.4-charge-honoraires` | Charges ; Ce qui est déjà saisi ; Charges de novembre 2027 |
| X9.5 | `images-module-09-exemples/X9.5-charge-gazole` | Charges ; Ce qui est déjà saisi ; Charges de novembre 2027 |
| X9.6 | `images-module-09-exemples/X9.6-charge-hotel` | Charges ; Ce qui est déjà saisi ; Charges de novembre 2027 |
| X9.7 | `images-module-09-exemples/X9.7-charge-fournitures` | Charges ; Ce qui est déjà saisi ; Charges de novembre 2027 |
| X9.8 | `images-module-09-exemples/X9.8-charge-sous-traitance` | Charges ; Ce qui est déjà saisi ; Charges de novembre 2027 |

## Boutons qui ouvrent

- « Types de charge » (C10.2) : N10.1 · Types de charge · PILIQI
- « ✓ 3 » (C10.2)
- « ✓ » (C10.2)
- « ↩ » (C10.2)
- « ! » (C10.2)
- « ◦ » (C10.2)
- « Janv. » (C10.2)
- « Févr. » (C10.2)
- « Mars » (C10.2)
- « Avr. » (C10.2)
- « Mai » (C10.2)
- « Juin » (C10.2)
- « Juil. » (C10.2)
- « Août » (C10.2)
- « Sept. » (C10.2)
- « Oct. » (C10.2)
- « Nov. » (C10.2)
- « Déc. » (C10.2) : N10.11 · Charges · trajets
- « Voir la pièce : facture-casque-audio.pdf » (C10.2) : N10.1 · La pièce d’une charge · PILIQI
- « Voir la pièce : ticket-station-du-canal.jpg » (C10.2) : N10.1 · La pièce d’une charge · PILIQI
- « Voir la pièce : facture-hotel-salon-mobile.pdf » (C10.2) : N10.1 · La pièce d’une charge · PILIQI
- « Voir la pièce : ticket-restaurant-le-comptoir.jpg » (C10.2) : N10.1 · La pièce d’une charge · PILIQI
- « Voir la pièce : facture-fleurs-et-coffrets.pdf » (C10.2) : N10.1 · La pièce d’une charge · PILIQI
- « Voir la pièce : photo-ticket-parking.jpg » (C10.2) : N10.1 · La pièce d’une charge · PILIQI
- « · » (C10.2) : C10.2 · Ajouter une charge à Saint-Martin, HT et taxe de la pièce : pièce en plusieurs fi…
- « Voir la pièce : facture-fournitures.pdf » (C20) : N10.1 · La pièce d’une charge · PILIQI
- « Autres gestes » (E10.1)
- « Voir la pièce : carte-grise-208.pdf » (N10.11) : E10.1 · Charges
- « carte-grise-208.pdf » (N10.11) : E10.1 · Charges
- « Afficher le mot de passe » (N10.9)
- « Charges » (N17.12)
- « Voir la pièce : FE-27-4410.xml » (N17.12) : R14.2 · La pièce d’une charge · collaboratrice comptable · PILIQI
- « Voir la pièce : marketplace-commissions-novembre-2027.pdf » (N17.12) : R14.2 · La pièce d’une charge · collaboratrice comptable · PILIQI
- « TVA » (R14.2)
- « Ventes et achats » (R14.2)

## Mène à

- `acces/profil` : « Annuler », « Changer d’adresse », « Changer d’application », « Changer le mot de passe », « Déconnecter », « Déconnecter tous les autres appareils », « Enregistrer », « Fermer » …
- `cabinet/banque` : « Banque »
- `cabinet/comptes` : « Comptes »
- `cabinet/conseil-et-is` : « Conseil et IS »
- `cabinet/controles` : « Contrôles »
- `cabinet/dossiers` : « Dossiers »
- `cabinet/echanges` : « Échanges »
- `cabinet/ecritures` : « Écritures »
- `cabinet/fiche` : « Fiche »
- `cabinet/mission` : « Mission »
- `cabinet/paie-et-dsn` : « Conseil et IS », « Juridique », « Paie et DSN »
- `cabinet/pieces` : « Pièces »
- `cabinet/synthese` : « Renvoyer au client », « Synthèse »
- `cabinet/ventes-et-achats` : « Ventes et achats »
- `commun/fichiers-recus-et-place` : « Déposer la pièce »
- `etablissement/factures-d-achat` : « Facture reçue d’origine », « Voir la facture reçue »
- `etablissement/telecharger-les-documents` : « Télécharger »
- `societe/achats-et-depenses` : « Types de charge »
- `societe/credit-de-tva-et-prorata` : « Corriger avec un motif », « Prorata de déduction », « Saisir le prévisionnel »
- `societe/fonctions-et-options` : « Ajouter cette fonction »
- `societe/fournisseurs` : « Ouvrir PILIQI »
- `societe/tableau-de-bord` : « Ouvrir PILIQI »
- `societe/tva` : « Modifier », « Reprendre ce mois-ci », « TVA »
