# Recouvrements des lots d'écrans et vagues de dessin

Script : `ecrans-vagues/outils/recouvrements.py` (python3 -I). Arbre lu : commit 9e5a6807 de la maquette (`ecrans-vagues/arbre-9e5a6807`). Règles lues : commit 84734c3d.

## Règle appliquée

- Page vivante : la copie de images-module-1d, sinon celle de images-module-1c, sinon l'original. Une autre variante se corrige aussi si son texte visible, sans la bande d'annotation, est celui de la page vivante ; sinon elle est figée. Les copies depart-* ne se touchent jamais.
- Chaque page se redessine une seule fois, dans la vague de sa dernière dépendance (décision de Claude) :
  - C : page de l'espace du cabinet, ou vue par un membre du cabinet ou par l'expert-comptable déclaré (contexte du menu, compte qui regarde, panneau de Cabinet Exemple), ou touchée par W28 ou W30 lot 2, ou qui attend la page de l'abonnement du cabinet ; après le commit des règles de W30 lot 2.
  - B : sinon, page touchée par la carte ou par W30 lot 1 (abonnement, « Paiement par lien », commission, « Stockage » et place des documents) ; après le commit des règles de W30 lot 1.
  - A : sinon (W27i et W29 seuls) ; maintenant.
- Lignes sans changement (carte « aucun changement », « GARDER » de W30 lot 2), retraits, copies depart-*, page de l'API refusée et groupe c de W30 lot 1 (remplacé par le relevé du cabinet) ne font pas de ligne dans la table.
- Le détecteur de thèmes de la vague B (« Paiement par lien », commission, « Stockage », place, abonnement, formule, 0,20 € HT) ne range rien : il marque seulement « à vérifier » les pages de la vague A dont le texte, menu ôté, en parle.

## Comptes

- Pages vivantes à redessiner : 529 (A 170, B 190, C 169), après le passage en vague C de A1-inscription-type-choisi et A1-inscription-type-refus (questions.md Q19), le passage en vague B de `images-module-13/N13.5-invitation-du-cabinet-votre-abonnement-commence.html` et de `images-module-13/N13.5-invitation-du-cabinet-votre-abonnement-commence-sans-la-complete.html`, pages que lit la société invitée et non le cabinet, que seuls la carte et W30 lot 1 touchent (la règle du nom de fichier de `recouvrements.py` les mettait en vague C) et l'ajout de `images-remises-p1-p2/PR1-postes-reconnus-proprietaire.html` en vague A, page que le relevé de W29 n'avait pas vue (questions.md Q34) ; `site-public/SP2-ce-que-fait-piliqi.html`, déjà en vague B, compte aussi W29 (Q34). La table `recouvrements.tsv` porte ces changements ; les comptes de conservation ci-dessous restent ceux du relevé.
- Variantes à corriger avec leur page vivante : 114 ; variantes figées : 65.
- Pages vivantes dans plusieurs lots : 137.

| Lot | Pages vivantes | A | B | C |
|---|---|---|---|---|
| W27i | 15 | 8 | 0 | 7 |
| W28 | 31 | 0 | 0 | 31 |
| W29 | 195 | 162 | 21 | 12 |
| carte | 162 | 0 | 132 | 30 |
| W30-lot1 | 140 | 0 | 129 | 11 |
| W30-lot2 | 140 | 0 | 0 | 140 |

## Où tombe chaque ligne d'entrée (contrôle de conservation)

Chaque ligne d'un lot tombe dans une seule case ; détail : `recouvrements-lignes.tsv`.

| Lot | Lignes | depart (jamais touchée) | fichier, pas une page | figée par le lot | hors vague (API refusée) | introuvable dans l'arbre 9e5a6807 | page vivante | remplacée par le relevé de W30 lot 2 | retirée | sans changement | variante figée | variante à corriger |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| W27i | 25 | 0 | 0 | 1 | 0 | 0 | 15 | 0 | 0 | 0 | 0 | 9 |
| W28 | 59 | 2 | 3 | 0 | 0 | 0 | 37 | 0 | 8 | 0 | 3 | 6 |
| W29 | 308 | 19 | 0 | 0 | 1 | 0 | 195 | 0 | 12 | 0 | 22 | 59 |
| carte | 312 | 0 | 0 | 61 | 0 | 0 | 168 | 0 | 0 | 82 | 1 | 0 |
| W30-lot1 | 179 | 0 | 0 | 0 | 0 | 2 | 140 | 31 | 0 | 6 | 0 | 0 |
| W30-lot2 | 200 | 0 | 0 | 0 | 0 | 1 | 140 | 0 | 18 | 39 | 0 | 2 |

Lignes de l'étude W28 hors des lots W28a à W28d (`W28/etude-ecrans.json`, « existants » que les lots ne reprennent pas), gardées dans W28 et marquées « étude hors lot » :

- `images-module-04/E4.3-fiche-client-reprendre-l-identite.html` : variante figée
- `images-module-21/N21.1-fenetre-noter-demande-espace-cabinet.html` : page vivante
- `donnees-fixes-des-images.md` : fichier, pas une page
- `images-module-2/A1-inscription-type.html` : page vivante
- `images-module-2/A3-inscription-proprietaire.html` : page vivante
- `images-module-2/D5-2fa-obligatoire.html` : variante figée
- `images-module-2b/D6-2fa-plus-de-code-cabinet.html` : variante figée
- `site-public/SP6-cabinets.html` : page vivante
- `site-public/SP8-abonnements.html` : page vivante

## Pages dans plusieurs lots

- carte, W30-lot1 : 71
- carte, W30-lot2 : 21
- W29, W30-lot1 : 19
- carte, W30-lot1, W30-lot2 : 5
- W28, W29, W30-lot2 : 5
- W28, W29 : 5
- W28, W30-lot2 : 3
- W28, carte, W30-lot2 : 3
- W27i, W30-lot2 : 2
- W29, carte : 1
- W28, W30-lot1, W30-lot2 : 1
- W28, carte, W30-lot1, W30-lot2 : 1

- `images-module-06/N6.11-ecran-page-retiree-sp16-aide-enregistrer-paiemen.html` : carte, W30-lot1 → vague B
- `images-module-13/N13.5-invitation-du-cabinet-votre-abonnement-commence-sans-la-complete.html` : carte, W30-lot1 → vague B
- `images-module-13/N13.5-invitation-du-cabinet-votre-abonnement-commence.html` : carte, W30-lot1 → vague B
- `images-module-1d/images-module-06-E6.11-paiement-en-ligne-choisi.html` : carte, W30-lot1 → vague B
- `images-module-1d/images-module-06-E6.11-paiement-en-ligne-sans-compte-stripe.html` : carte, W30-lot1 → vague B
- `images-module-1d/images-module-23-N23.1-compte-a-reconnecter.html` : W29, W30-lot1 → vague B
- `images-module-1d/images-module-23-N23.1-compte-branche.html` : W29, W30-lot1 → vague B
- `images-module-1d/images-module-23-N23.1-compte-coupe-d-office.html` : W29, W30-lot1 → vague B
- `images-module-1d/images-module-23-N23.1-compte-coupe.html` : W29, W30-lot1 → vague B
- `images-module-1d/images-module-23-N23.1-compte-en-attente-de-verification.html` : W29, W30-lot1 → vague B
- `images-module-1d/images-module-23-N23.1-compte-en-erreur.html` : W29, W30-lot1 → vague B
- `images-module-1d/images-module-23-N23.1-compte-non-branche.html` : W29, W30-lot1 → vague B
- `images-module-1d/images-module-23-N23.1-compte-poste-reconnu.html` : W29, W30-lot1 → vague B
- `images-module-1d/images-module-23-N23.1-compte-societe-suspendue.html` : W29, W30-lot1 → vague B
- `images-module-1d/images-module-23-N23.1-versements.html` : W29, W30-lot1 → vague B
- `images-module-1d/images-module-23-N23.2-notifications-vide.html` : W29, W30-lot1 → vague B
- `images-module-1d/images-module-23-N23.2-notifications.html` : W29, W30-lot1 → vague B
- `images-module-1d/images-module-23-N23.6-fenetre-brancher-le-compte.html` : W29, W30-lot1 → vague B
- `images-module-1d/images-module-23-N23.6-fenetre-brancher-titulaire-refuse.html` : W29, W30-lot1 → vague B
- `images-module-1d/images-module-23-N23.6-fenetre-changer-le-secret.html` : W29, W30-lot1 → vague B
- `images-module-1d/images-module-23-N23.6-fenetre-couper-le-compte.html` : W29, W30-lot1 → vague B
- `images-module-1d/images-module-23-N23.6-fenetre-double-authentification.html` : W29, W30-lot1 → vague B
- `images-module-1d/images-module-24-E24.1-verification-validee-abonnement-administrateur.html` : carte, W30-lot1 → vague B
- `images-module-1d/images-module-24-E24.1-verification-validee-abonnement-proprietaire.html` : carte, W30-lot1 → vague B
- `images-module-1d/images-module-24-E24.5-creation-derniere-etape-apres-la-validation.html` : W29, carte → vague B
- `images-module-1d/images-module-24-E24.9-conditions-changent-prix.html` : carte, W30-lot1 → vague B
- `images-module-1d/images-module-24-N24.1-abonnement-vue-de-l-administrateur.html` : carte, W30-lot1 → vague B
- `images-module-23/N23.1-compte-debranche.html` : W29, W30-lot1 → vague B
- `images-module-23/N23.9-paiement-en-ligne-compte-de-la-societe.html` : W29, W30-lot1 → vague B
- `images-module-24/N24.1-abonnement-a-l-annee.html` : carte, W30-lot1 → vague B
- `images-module-24/N24.1-abonnement-actif.html` : carte, W30-lot1 → vague B
- `images-module-24/N24.1-abonnement-annee-qui-se-renouvelle.html` : carte, W30-lot1 → vague B
- `images-module-24/N24.1-abonnement-au-dela-du-nombre.html` : carte, W30-lot1 → vague B
- `images-module-24/N24.1-abonnement-baisse-a-venir.html` : carte, W30-lot1 → vague B
- `images-module-24/N24.1-abonnement-carte-expire.html` : carte, W30-lot1 → vague B
- `images-module-24/N24.1-abonnement-en-retard.html` : carte, W30-lot1 → vague B
- `images-module-24/N24.1-abonnement-formule-propre.html` : carte, W30-lot1 → vague B
- `images-module-24/N24.1-abonnement-mandat-revoque.html` : carte, W30-lot1 → vague B
- `images-module-24/N24.1-abonnement-nombre-de-factures-proche.html` : carte, W30-lot1 → vague B
- `images-module-24/N24.1-abonnement-paiement-echoue.html` : carte, W30-lot1 → vague B
- `images-module-24/N24.1-abonnement-poste-reconnu.html` : carte, W30-lot1 → vague B
- `images-module-24/N24.1-abonnement-prix-annonce.html` : carte, W30-lot1 → vague B
- `images-module-24/N24.1-abonnement-resiliation-a-venir.html` : carte, W30-lot1 → vague B
- `images-module-24/N24.1-abonnement-resiliee.html` : carte, W30-lot1 → vague B
- `images-module-24/N24.1-abonnement-suspendue-par-l-editeur.html` : carte, W30-lot1 → vague B
- `images-module-24/N24.1-abonnement-suspendue-pour-impaye.html` : carte, W30-lot1 → vague B
- `images-module-24/N24.1-abonnement-suspension-annoncee.html` : carte, W30-lot1 → vague B
- `images-module-24/N24.10-changer-votre-formule-fenetre.html` : carte, W30-lot1 → vague B
- `images-module-24/N24.10-changer-votre-formule-formule-propre.html` : carte, W30-lot1 → vague B
- `images-module-24/N24.10-changer-votre-formule-refus-poste-reconnu.html` : carte, W30-lot1 → vague B
- `images-module-24/N24.10-changer-votre-formule-sous-la-complete.html` : carte, W30-lot1 → vague B
- `images-module-24/N24.10-prendre-plus-de-factures-a-l-annee.html` : carte, W30-lot1 → vague B
- `images-module-24/N24.11-premieres-etapes-votre-formule.html` : carte, W30-lot1 → vague B
- `images-module-24/N24.11-societe-invitee-par-son-cabinet.html` : carte, W30-lot1 → vague B
- `images-module-24/N24.13-passer-a-l-annee-fenetre.html` : carte, W30-lot1 → vague B
- `images-module-24/N24.13-revenir-au-mois-fenetre.html` : carte, W30-lot1 → vague B
- `images-module-24/N24.14-changer-votre-formule-prendre-la-complete.html` : carte, W30-lot1 → vague B
- `images-module-24/N24.2-factures-de-piliqi-avec-factures-avoir-et-reste-du.html` : carte, W30-lot1 → vague B
- `images-module-24/N24.3-fenetre-carte.html` : carte, W30-lot1 → vague B
- `images-module-24/N24.3-fenetre-code-incorrect.html` : carte, W30-lot1 → vague B
- `images-module-24/N24.3-fenetre-prelevement-sepa.html` : carte, W30-lot1 → vague B
- `images-module-24/N24.3-regler-maintenant-choix.html` : carte, W30-lot1 → vague B
- `images-module-24/N24.3-regler-maintenant-rien-a-payer.html` : carte, W30-lot1 → vague B
- `images-module-24/N24.3-regler-maintenant-virement.html` : carte, W30-lot1 → vague B
- `images-module-24/N24.4-resilier-a-l-annee.html` : carte, W30-lot1 → vague B
- `images-module-24/N24.4-resilier-date-future.html` : carte, W30-lot1 → vague B
- `images-module-24/N24.4-resilier-fenetre.html` : carte, W30-lot1 → vague B
- `images-module-24/N24.4-resilier-refus-code.html` : carte, W30-lot1 → vague B
- `images-module-24/N24.4-resilier-refus-nom.html` : carte, W30-lot1 → vague B
- `images-module-24/N24.4-resilier-refus-poste-reconnu.html` : carte, W30-lot1 → vague B
- `images-module-24/N24.5-reactiver-fenetre.html` : carte, W30-lot1 → vague B
- `images-module-24/N24.5-reactiver-refus-societe-effacee.html` : carte, W30-lot1 → vague B
- `images-module-24/N24.5-reactiver-refus-societe-revoquee.html` : carte, W30-lot1 → vague B
- `images-module-24/N24.6-avoir-de-piliqi.html` : carte, W30-lot1 → vague B
- `images-module-24/N24.6-facture-de-l-annee.html` : carte, W30-lot1 → vague B
- `images-module-24/N24.6-facture-de-piliqi-deux-territoires.html` : carte, W30-lot1 → vague B
- `images-module-24/N24.6-facture-factures-au-dela.html` : carte, W30-lot1 → vague B
- `images-module-24/N24.6-facture-hausse-en-cours-d-annee.html` : carte, W30-lot1 → vague B
- `images-module-25/N25.16-vue-du-mois.html` : carte, W30-lot1 → vague B
- `images-module-25/N25.18-statistiques-jour.html` : carte, W30-lot1 → vague B
- `images-module-25/N25.21-ecrire-formule-propre.html` : carte, W30-lot1 → vague B
- `images-module-25/N25.21-fiche-abonnement-formule-propre-en-vigueur.html` : carte, W30-lot1 → vague B
- `images-module-25/N25.21-fiche-abonnement-sans-formule-propre.html` : carte, W30-lot1 → vague B
- `images-module-25/N25.21-geste-formule-propre-en-attente.html` : carte, W30-lot1 → vague B
- `images-module-25/N25.21-geste-formule-propre-refus-meme-operateur.html` : carte, W30-lot1 → vague B
- `images-module-25/N25.4-fiche-societe-validee-abonnement.html` : carte, W30-lot1 → vague B
- `site-public/SP1-accueil.html` : carte, W30-lot1 → vague B
- `site-public/SP10-aide-et-contact.html` : carte, W30-lot1 → vague B
- `site-public/SP13-avec-votre-comptable.html` : carte, W30-lot1 → vague B
- `site-public/SP16-aide-enregistrer-un-paiement-recu.html` : carte, W30-lot1 → vague B
- `site-public/SP2-ce-que-fait-piliqi.html` : carte, W30-lot1 → vague B
- `images-module-03/E3.13-echeancier-sans-jour-de-depot.html` : W27i, W30-lot2 → vague C
- `images-module-03/F3.15-echeancier-vers-le.html` : W27i, W30-lot2 → vague C
- `images-module-13/N13.5-invitation-du-cabinet.html` : carte, W30-lot1, W30-lot2 → vague C
- `images-module-17/N17.5-honoraires-facturer-apres-emission-cinq-factures.html` : W28, W30-lot2 → vague C
- `images-module-17/N17.5-honoraires-mettre-de-cote.html` : W28, W30-lot2 → vague C
- `images-module-1d/REF-13-menu-proprietaire-panneau-du-cabinet.html` : W28, W29, W30-lot2 → vague C
- `images-module-1d/images-module-04-E4.3-fiche-client-reprendre-l-identite.html` : W28, W29 → vague C
- `images-module-1d/images-module-09-exemples-X9.4-facture-recue-honoraires.html` : W28, W29 → vague C
- `images-module-1d/images-module-17-N17.5-honoraires-a-facturer-liste.html` : W28, W30-lot2 → vague C
- `images-module-1d/images-module-17-N17.5-honoraires-emettre-une-facture.html` : W28, W29, W30-lot2 → vague C
- `images-module-1d/images-module-17-N17.5-honoraires-lecture-sans-droit-de-vendre.html` : W28, W29, W30-lot2 → vague C
- `images-module-1d/images-module-24-E24.9-conditions-generales-abonnement.html` : carte, W30-lot1, W30-lot2 → vague C
- `images-module-1d/images-module-24-N24.1-abonnement-cabinet-espace-du-cabinet.html` : W28, carte, W30-lot2 → vague C
- `images-module-1d/images-module-24-N24.1-abonnement-cabinet.html` : W28, carte, W30-lot2 → vague C
- `images-module-1d/images-module-24-R24.1-inviter-sur-piliqi-qui-paie.html` : carte, W30-lot2 → vague C
- `images-module-1d/images-module-24-R24.2-accueil-du-cabinet-espace-du-cabinet.html` : carte, W30-lot2 → vague C
- `images-module-1d/images-module-24-R24.2-accueil-du-cabinet-menu-et-a-faire.html` : carte, W30-lot2 → vague C
- `images-module-1d/images-module-25-R25.2-menu-du-cabinet-assistance-de-piliqi.html` : carte, W30-lot2 → vague C
- `images-module-1d/images-module-26-N26.2-maintenance-bandeau-cabinet.html` : carte, W30-lot2 → vague C
- `images-module-1d/images-module-26-N26.3-trop-de-demandes-cabinet.html` : carte, W30-lot2 → vague C
- `images-module-1d/images-module-26-N26.4-connexion-cabinet-perdue.html` : carte, W30-lot2 → vague C
- `images-module-1d/images-module-26-R26.1-menu-du-compte-du-cabinet-informations-legales.html` : carte, W30-lot2 → vague C
- `images-module-1d/images-module-26-R26.1-menu-du-compte-du-cabinet-ouvert.html` : carte, W30-lot2 → vague C
- `images-module-1d/images-module-26-R26.2-carte-de-notification-cabinet-ouverture-de-session.html` : carte, W30-lot2 → vague C
- `images-module-1d/images-module-26-R26.2-carte-de-notification-cabinet-trois-cartes.html` : carte, W30-lot2 → vague C
- `images-module-1d/images-module-26-R26.2-carte-de-notification-cabinet-une-carte.html` : carte, W30-lot2 → vague C
- `images-module-2/A1-inscription-type.html` : W28, W29 → vague C
- `images-module-2/A2-cabinet-code.html` : W28, W29 → vague C
- `images-module-2/A2-inscription-cabinet.html` : W28, W29, W30-lot2 → vague C
- `images-module-2/A3-inscription-proprietaire.html` : W28, W29 → vague C
- `images-module-24/N24.1-onglet-factures-piliqi-cabinet-exemple.html` : W28, carte, W30-lot2 → vague C
- `images-module-24/N24.1-retrait-invitation-envoyee-cabinet-confirmation-apres.html` : carte, W30-lot2 → vague C
- `images-module-24/N24.1-retrait-invitation-envoyee-cabinet-confirmation.html` : carte, W30-lot2 → vague C
- `images-module-24/N24.14-dossiers-invitation-en-attente.html` : carte, W30-lot2 → vague C
- `images-module-24/N24.2-fenetre-changer-moyen-paiement-cabinet-exemple.html` : carte, W30-lot2 → vague C
- `images-module-24/N24.9-apercu-pdf-version-conditions-generales.html` : carte, W30-lot1, W30-lot2 → vague C
- `images-module-24/R24.1-dossiers-invitations-envoyees-qui-paie.html` : carte, W30-lot2 → vague C
- `images-module-26/N26.1-panneau-etablissement-cabinet-ou-il-facture-ses.html` : W28, W29, W30-lot2 → vague C
- `images-module-26/N26.2-cloche-ouverte-avec-sa-carte-vue-paul-r-membre-c.html` : carte, W30-lot2 → vague C
- `images-module-26/N26.2-menu-compte-ouvert-vu-paul-r-membre-cabinet.html` : carte, W30-lot2 → vague C
- `images-module-26/N26.2-palette-ctrl-k-ouverte-vue-claire-proprietaire-c.html` : carte, W30-lot2 → vague C
- `images-module-26/N26.2-palette-ctrl-k-ouverte-vue-paul-r-membre-cabinet.html` : carte, W30-lot2 → vague C
- `images-module-2b/N24.9-apercu-pdf-conditions-generales-version-03-12-20.html` : carte, W30-lot1, W30-lot2 → vague C
- `images-module-2b/N24.9-apercu-pdf-version-acceptee-conditions-generales.html` : carte, W30-lot1, W30-lot2 → vague C
- `site-public/SP6-cabinets.html` : W28, W30-lot1, W30-lot2 → vague C
- `site-public/SP8-abonnements.html` : W28, carte, W30-lot1, W30-lot2 → vague C

## Menus : W29 et la carte ou W30 lot 1

W29 met « Caisse » en tête de « Ventes » du menu du propriétaire ; la carte et W30 lot 1 changent les entrées liées aux fonctions (« Paiement en ligne » avec « Paiement par lien », « Charges », « Cabinet comptable »). Une page où les deux changent son menu se redessine une fois, en vague B (ou C si le cabinet la voit).

- Pages où W29 et la carte ou W30 lot 1 touchent la même page : 20.
  - `images-module-1d/images-module-23-N23.1-compte-a-reconnecter.html` (W29, W30-lot1) : vague B ; menus : W29 : « Caisse » en tête de « Ventes » (menu de l'établissement)
  - `images-module-1d/images-module-23-N23.1-compte-branche.html` (W29, W30-lot1) : vague B ; menus : W29 : « Caisse » en tête de « Ventes » (menu de l'établissement)
  - `images-module-1d/images-module-23-N23.1-compte-coupe-d-office.html` (W29, W30-lot1) : vague B ; menus : W29 : « Caisse » en tête de « Ventes » (menu de l'établissement)
  - `images-module-1d/images-module-23-N23.1-compte-coupe.html` (W29, W30-lot1) : vague B ; menus : W29 : « Caisse » en tête de « Ventes » (menu de l'établissement)
  - `images-module-1d/images-module-23-N23.1-compte-en-attente-de-verification.html` (W29, W30-lot1) : vague B ; menus : W29 : « Caisse » en tête de « Ventes » (menu de l'établissement)
  - `images-module-1d/images-module-23-N23.1-compte-en-erreur.html` (W29, W30-lot1) : vague B ; menus : W29 : « Caisse » en tête de « Ventes » (menu de l'établissement)
  - `images-module-1d/images-module-23-N23.1-compte-non-branche.html` (W29, W30-lot1) : vague B ; menus : W29 : « Caisse » en tête de « Ventes » (menu de l'établissement)
  - `images-module-1d/images-module-23-N23.1-compte-poste-reconnu.html` (W29, W30-lot1) : vague B ; menus : W29 : « Caisse » en tête de « Ventes » (menu de l'établissement)
  - `images-module-1d/images-module-23-N23.1-compte-societe-suspendue.html` (W29, W30-lot1) : vague B ; menus : W29 : « Caisse » en tête de « Ventes » (menu de l'établissement)
  - `images-module-1d/images-module-23-N23.1-versements.html` (W29, W30-lot1) : vague B ; menus : W29 : « Caisse » en tête de « Ventes » (menu de l'établissement)
  - `images-module-1d/images-module-23-N23.2-notifications-vide.html` (W29, W30-lot1) : vague B ; menus : W29 : « Caisse » en tête de « Ventes » (menu de l'établissement)
  - `images-module-1d/images-module-23-N23.2-notifications.html` (W29, W30-lot1) : vague B ; menus : W29 : « Caisse » en tête de « Ventes » (menu de l'établissement)
  - `images-module-1d/images-module-23-N23.6-fenetre-brancher-le-compte.html` (W29, W30-lot1) : vague B ; menus : W29 : « Caisse » en tête de « Ventes » (menu de l'établissement)
  - `images-module-1d/images-module-23-N23.6-fenetre-brancher-titulaire-refuse.html` (W29, W30-lot1) : vague B ; menus : W29 : « Caisse » en tête de « Ventes » (menu de l'établissement)
  - `images-module-1d/images-module-23-N23.6-fenetre-changer-le-secret.html` (W29, W30-lot1) : vague B ; menus : W29 : « Caisse » en tête de « Ventes » (menu de l'établissement)
  - `images-module-1d/images-module-23-N23.6-fenetre-couper-le-compte.html` (W29, W30-lot1) : vague B ; menus : W29 : « Caisse » en tête de « Ventes » (menu de l'établissement)
  - `images-module-1d/images-module-23-N23.6-fenetre-double-authentification.html` (W29, W30-lot1) : vague B ; menus : W29 : « Caisse » en tête de « Ventes » (menu de l'établissement)
  - `images-module-1d/images-module-24-E24.5-creation-derniere-etape-apres-la-validation.html` (W29, carte) : vague B ; menus : aucun
  - `images-module-23/N23.1-compte-debranche.html` (W29, W30-lot1) : vague B ; menus : W29 : « Caisse » en tête de « Ventes » (menu de l'établissement)
  - `images-module-23/N23.9-paiement-en-ligne-compte-de-la-societe.html` (W29, W30-lot1) : vague B ; menus : W29 : « Caisse » en tête de « Ventes » (menu de l'établissement)
- Dont pages où les deux changent le menu : 0.

## Écrans nouveaux par lot et leur vague

Écrans à dessiner : 72.

- W28, vague C : 19
- W30-lot1, vague B : 9
- W30-lot1, vague C : 4
- W30-lot2, vague C : 13
- carte, vague B : 25
- carte, vague C : 2

Écrans nouveaux qui ne se dessinent pas : 8.

- carte C10b (Fiche d’une facture sans « Paiement par lien ») : W30 lot 1 le supprime (« Paiement par lien » est au forfait)
- W30-lot1 M3 (Facture de commissions impayée, si PO3 b : relance, « À faire », effet) : la commission est retenue par Stripe et la facture du mois est déjà réglée : ni impayé ni relance (point 1 accepté)
- W30-lot1 M5 (Annonce du coût avant le premier lien et à chaque création ou envoi (l) : le coût ne s'annonce jamais dans la fenêtre du lien ni dans l'envoi (Q1)
- W30-lot1 M6 (Commission d’un paiement remboursé, contesté, ou en trop-perçu (après ) : la commission est gardée en cas de remboursement ou de contestation, aucun avoir (point 4 accepté)
- W30-lot1 M8 (Gratuité pas encore acquise (cabinet nouveau) : ce qui est ouvert, ce ) : le cabinet a PILIQI gratuit sans condition : pas d'état « gratuité pas encore acquise »
- W30-lot1 M9 (Gratuité acquise : confirmation (carte, cloche, e-mail) au premier cli) : gratuité sans condition : rien à acquérir ni à confirmer
- W30-lot1 M10 (Gratuité perdue (dernier client abonné parti ou sans « Votre comptable) : gratuité sans condition : elle ne se perd pas
- W30-lot1 M15 (Seulement si PO4 b : facturer et faire payer par lien pour un client q) : un client hors de PILIQI n'a rien dans PILIQI (décision du 23/12, option A ; PO4 tranché par W29)

Écrans nouveaux de W30 lot 1 dont ses décisions changent le contenu : 4.

- M11 : sans condition : ligne d'abonnement sans prix ni moyen de paiement, commissions, « Quitter PILIQI » au lieu de « Résilier » (K5)
- M16 : sans l'état « rendue » (la commission est gardée, point 4 accepté)
- M19 : sans avoir pour un remboursement ou une contestation (point 4 accepté)
- M20 : possible : la commission suit le prix gardé douze mois et le préavis de trois mois (point 6 accepté)

Écrans nouveaux de la carte que W30 lot 1 change (table « Écrans nouveaux de la carte » de son relevé, colonne `w30_lot1`) : 8.

- C01 (Fenêtre « Changer vos fonctions et vos options ») : contenu changé par W30 lot 1 : huit cases ; bulle du forfait avec les 0,20 € HT par paiement
- C02 (La même, plafond de 79 € atteint) : contenu changé par W30 lot 1 : l’exemple tombe : sans les 20 €, décembre fait 64,00 € HT, sous le plafond ; prendre une société aux huit fonctions (82,00 € ramenés à 79,00 €)
- C06 (Confirmation du retrait d’une fonction) : contenu changé par W30 lot 1 : 82,00 − 8,00 = 74,00 €, sous le plafond : « 0 € de moins » devient 5,00 € de moins ; prévu : 250,00 € HT, TVA 43,70 €, 293,70 € TTC (au lieu de 255,00 / 44,70 / 299,70) ; le bloc « Paiement par lien : liens déjà envoyés payables » tombe
- C10b (Fiche d’une facture sans « Paiement par lien ») : à supprimer par W30 lot 1 (ne se dessine pas)
- C11b (Menu d’un établissement au forfait seul) : contenu changé par W30 lot 1 : « Paiement en ligne » reste au menu
- C13 (Premières étapes : choisir ses fonctions) : contenu changé par W30 lot 1 : huit fonctions ; bulle du forfait
- C14 (Invitation du cabinet : choisir ses fonctions) : contenu changé par W30 lot 1 : huit fonctions ; bulle du forfait
- C17 (Page « Abonnement » au forfait seul) : contenu changé par W30 lot 1 : huit fonctions ; bulle du forfait

Détail : `ecrans-nouveaux.tsv`.

## À vérifier

- Pages de la vague A dont le texte nomme un thème de la vague B, relues une à une et laissées en A : 4.
  - `images-module-09/N9.4-importer-en-charge-type.html` : « Abonnements et logiciels » est un type de charge de la liste, pas l'abonnement à PILIQI
  - `images-module-1d/images-module-09-exemples-X9.2-facture-recue-electricite-en-litige.html` : « Abonnement, novembre 2027 » est une ligne de la facture d'électricité reçue, pas l'abonnement à PILIQI
  - `images-module-1d/images-module-09-exemples-X9.2-facture-recue-electricite.html` : « Abonnement, octobre 2027 » est une ligne de la facture d'électricité reçue, pas l'abonnement à PILIQI
  - `site-public/SP3-facture-electronique.html` : entrée « Abonnements » de la navigation du site, que la carte ne change pas sur cette page
- Pages de la vague A dont le texte parle d'un thème de la vague B, encore à vérifier : 0.
- Pages dont les figées d'un lot diffèrent des figées calculées sur 9e5a6807 : 0.
- Lignes qui visent une variante figée (texte différent de la page vivante) : 26.
  - W28 vise aussi la variante figée images-module-04/E4.3-fiche-client-reprendre-l-identite.html : elle ne se corrige pas ; la page vivante a sa propre ligne de W28
  - W28 vise la variante figée images-module-2/D5-2fa-obligatoire.html : elle ne se corrige pas ; la page vivante images-module-1d/images-module-2-D5-2fa-obligatoire.html n'a pas de ligne de W28, son texte diffère : elle n'a pas besoin de ce changement
  - W28 vise la variante figée images-module-2b/D6-2fa-plus-de-code-cabinet.html : elle ne se corrige pas ; la page vivante images-module-1d/images-module-2b-D6-2fa-plus-de-code-cabinet.html n'a pas de ligne de W28, son texte diffère : elle n'a pas besoin de ce changement
  - W29 vise aussi la variante figée images-module-1/A-modification-decocher-occasion.html : elle ne se corrige pas ; la page vivante a sa propre ligne de W29
  - W29 vise aussi la variante figée images-module-1/A-modification-decocher-revente.html : elle ne se corrige pas ; la page vivante a sa propre ligne de W29
  - W29 vise aussi la variante figée images-module-1/A-modification.html : elle ne se corrige pas ; la page vivante a sa propre ligne de W29
  - W29 vise aussi la variante figée images-module-1/C3-refus-activite-utilisee.html : elle ne se corrige pas ; la page vivante a sa propre ligne de W29
  - W29 vise aussi la variante figée images-module-1/A-creation-bulle.html : elle ne se corrige pas ; la page vivante a sa propre ligne de W29
  - W29 vise aussi la variante figée images-module-1/A-creation-etape-1.html : elle ne se corrige pas ; la page vivante a sa propre ligne de W29
  - W29 vise aussi la variante figée images-module-1/A-creation-etape-4.html : elle ne se corrige pas ; la page vivante a sa propre ligne de W29
  - W29 vise aussi la variante figée images-module-1/A-creation-guyane.html : elle ne se corrige pas ; la page vivante a sa propre ligne de W29
  - W29 vise aussi la variante figée images-module-1/A-creation.html : elle ne se corrige pas ; la page vivante a sa propre ligne de W29
  - W29 vise aussi la variante figée images-module-1/C4-refus-occasion-sans-revente.html : elle ne se corrige pas ; la page vivante a sa propre ligne de W29
  - W29 vise aussi la variante figée images-module-12/E12.6-limites-occasion.html : elle ne se corrige pas ; la page vivante a sa propre ligne de W29
  - W29 vise aussi la variante figée images-module-2/T1-transmission-proposition.html : elle ne se corrige pas ; la page vivante a sa propre ligne de W29
  - W29 vise aussi la variante figée images-module-2/T2-transmission-refus.html : elle ne se corrige pas ; la page vivante a sa propre ligne de W29
  - W29 vise aussi la variante figée images-module-2/T3-transmission-acceptee.html : elle ne se corrige pas ; la page vivante a sa propre ligne de W29
  - W29 vise aussi la variante figée images-module-2/T5-transmission-adresse-changee.html : elle ne se corrige pas ; la page vivante a sa propre ligne de W29
  - W29 vise aussi la variante figée images-module-2/T5-transmission-adresse-prise.html : elle ne se corrige pas ; la page vivante a sa propre ligne de W29
  - W29 vise aussi la variante figée images-module-2/T5-transmission-mot-de-passe.html : elle ne se corrige pas ; la page vivante a sa propre ligne de W29
  - W29 vise aussi la variante figée images-module-2/T6-transmission-mot-de-passe-identifiant.html : elle ne se corrige pas ; la page vivante a sa propre ligne de W29
  - W29 vise aussi la variante figée images-module-2/T7-transmission-caisse-ouverte.html : elle ne se corrige pas ; la page vivante a sa propre ligne de W29
  - W29 vise aussi la variante figée images-module-24/E24.5-creation-derniere-etape-apres-la-validation.html : elle ne se corrige pas ; la page vivante a sa propre ligne de W29
  - W29 vise aussi la variante figée images-module-24/E24.5-creation-derniere-etape-avant-la-validation.html : elle ne se corrige pas ; la page vivante a sa propre ligne de W29
  - W29 vise aussi la variante figée images-module-23/E23.9-a-faire-etablissement-proprietaire.html : elle ne se corrige pas ; la page vivante a sa propre ligne de W29
  - carte vise aussi la variante figée images-module-26/E26.6-journal-d-audit-heure-repetee.html : elle ne se corrige pas ; la page vivante a sa propre ligne de carte
- Pages vivantes qu'un lot change et qu'un autre retire (le retrait l'emporte, hors de la table, voir `pages-retirees.tsv`) : 8.
  - `images-module-1d/images-module-2c-PR6-postes-reconnus-etablissement-cabinet.html` : retirée par W28 (images-module-2c/PR6-postes-reconnus-etablissement-cabinet.html) ; changée par W29
  - `images-module-1d/images-remises-p1-p2-PR6-postes-reconnus-etablissement-cabinet.html` : retirée par W28 (images-remises-p1-p2/PR6-postes-reconnus-etablissement-cabinet.html) ; changée par W29
  - `images-module-24/N24.1-fenetre-changer-votre-formule-vos-options-cabine-apres.html` : retirée par W30-lot2 (images-module-24/N24.1-fenetre-changer-votre-formule-vos-options-cabine-apres.html) ; changée par W28, carte
  - `images-module-24/N24.1-fenetre-changer-votre-formule-vos-options-cabine.html` : retirée par W30-lot2 (images-module-24/N24.1-fenetre-changer-votre-formule-vos-options-cabine.html) ; changée par W28, carte
  - `images-module-24/N24.1-fenetre-passer-annee-cabinet-exemple-apres.html` : retirée par W30-lot2 (images-module-24/N24.1-fenetre-passer-annee-cabinet-exemple-apres.html) ; changée par W28, carte
  - `images-module-24/N24.1-fenetre-passer-annee-cabinet-exemple.html` : retirée par W30-lot2 (images-module-24/N24.1-fenetre-passer-annee-cabinet-exemple.html) ; changée par W28, carte
  - `images-module-24/N24.1-fenetre-resilier-abonnement-cabinet-exemple-apres.html` : retirée par W30-lot2 (images-module-24/N24.1-fenetre-resilier-abonnement-cabinet-exemple-apres.html) ; changée par W28, carte
  - `images-module-24/N24.1-fenetre-resilier-abonnement-cabinet-exemple.html` : retirée par W30-lot2 (images-module-24/N24.1-fenetre-resilier-abonnement-cabinet-exemple.html) ; changée par W28, carte
- Pages du groupe c de W30 lot 1 absentes du relevé de W30 lot 2 : 0.
- Lignes introuvables dans l'arbre 9e5a6807 (pages d'étude hors de la maquette) : 3.
  - W30-lot1 groupe a `/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/carte/proposition-stock/abonnements-a-la-carte-v9-stockage.html`
  - W30-lot1 groupe c `/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W28-abonnement/page/SP17-abonnement-des-cabinets.html`
  - W30-lot2 groupe f `/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W28-abonnement/page/SP17-abonnement-des-cabinets.html`
