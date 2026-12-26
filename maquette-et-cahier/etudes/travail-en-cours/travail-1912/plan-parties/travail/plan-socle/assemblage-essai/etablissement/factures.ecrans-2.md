---
paths:
  - "app/Filament/App/**/*{Facture,ModeleRepete,BonDeLivraison,Preuve,Detaxe,Bordereau,Regularisation,NatureOperation,CategorieOperation,TransportPar,SequenceDocument,IdentiteDeLaSociete,Transmission}*"
  - "tests/Browser/**/*{Facture,ModeleRepete,BonDeLivraison,Preuve,Detaxe,Bordereau,Regularisation,NatureOperation,CategorieOperation,TransportPar,SequenceDocument,IdentiteDeLaSociete,Transmission}*"
  - "resources/views/**/*facture*"
---

# Factures · etablissement · écrans (suite)

Suite de `factures.ecrans.md`, dont les droits et les familles de boutons valent ici. Chaque écart de la maquette se lit à côté de son écran, sous la forme « Écart de la maquette : … » : le code suit la règle citée, et l'image est à refaire accepter avant que ses boutons se codent.

## Écrans

Établissement d'un cabinet (`cabinets.md:100`) : N6.13, N6.14, N26.5, T1, X1 à X4, E8.3, N7.12, N7.13 et le filtre Vendeur absents, routes en 404 ; « À émettre » (N6.15) y garde les brouillons saisis à la main (section 2, « Factures répétées et « À émettre » »).

### C8.2 · Créer Facture : taux réduit des travaux sans certification (moins de 1 000 € TTC, travaux d’urgence)

- Vu par : vente. Pages (2) : facture-moins-de-1000-euros, facture-travaux-d-urgence.
- Boutons (10) : D1 ; C4 : Ajouter un produit, Ajouter un service ; C1 : Chercher un client ; W1 : Créer ; W2 : Créer & Ajouter un autre ; C3 : nom d’un client proposé ×2 ; D4 : Annuler ; G1 : Factures.

### C9.1 · Fiche d’une facture rejetée (213) ou refusée (210) : « Annuler et refaire », fenêtre avec code de double authentification

- Vu par : voir. Pages (3) : annuler-et-refaire-fenetre, facture-refusee-annuler-et-refaire, facture-rejetee-annuler-et-refaire.
- Boutons (14) : D1 ; E4 : Annuler et refaire, Annuler et refaire (fenêtre) ; R1 : Encaisser ×2 ; R3 : Envoyer par e-mail ×2 ; D8 : Télécharger le PDF ×2 ; R5 : Avoir ; R2 : Contre-passer ; G1 : Factures ; D5 : Annuler (fenêtre), Fermer (fenêtre).

### E12.6 · Facture d’un établissement « Objets d’occasion » : avertissement à 10 000 €, mode « Reprise », reprise déjà utilisée

- Vu par : vente. Pages (3) : facture-dix-mille, facture-reprise-deja-utilisee, facture-reprise.
- Écart de la maquette : « Encaisser » de la facture mène à l'écran de l'occasion ; le code suit `paiements-et-avoirs.md:28` et `:31` (« Encaisser » d'un document encaisse ce document, par un compte autorisé à vendre) et ouvre la fenêtre « Encaisser » de la fiche ; image à refaire accepter (protocole, point 8).
- Boutons (45) : W1 : Créer ×2 ; R1 : Encaisser ×2 ; D3 : Sélectionnez une option ; D4 : Annuler ; R5 : Avoir ; W2 : Créer & Ajouter un autre ; R3 : Envoyer par e-mail ; G1 : Factures ; D8 : Télécharger le PDF* ; D5 : Fermer* (fenêtre) ; pages d’une autre partie (33) : (sans libellé), Ajouter un mode de paiement, Ajouter un produit, Ajouter un service, Chercher un client, Client comptoir, Déplacer, En savoir plus : TVA %, Encaisser, Proposer la détaxe, Retour d’un ticket, Supprimer, Abandonner la vente, Nouveau client, Ajouter le lot, Ajouter le lot, En savoir plus : le lot d’occasion, Factures d’achat, Annuler, Créer, ACH-MTR-2027-000095, Fixer le prix de vente, Produits, Voir la ligne du livre MTR-086, En attente7, En savoir plus : aujourd’hui, En savoir plus : le chiffre d’affaires, Pour information3, Tout11, Urgent1, Voir les chiffres, Déconnexion, Voir, décrits dans etablissement/caisse, etablissement/factures-d-achat, etablissement/produits, commun/a-faire.

### E21.4 · Créer Facture : soins sans fiche nominative

- Vu par : vente. Pages (1) : creer-facture-soins-sans-fiche-nominative.
- Boutons (8) : D1 ; C4 : Ajouter un produit, Ajouter un service ; W2 : Créer & Ajouter un autre ; C5 : Vente sans fiche nominative ; D4 : Annuler ; W1 : Créer ; G1 : Factures.

### E23.1 · Fiche d’une facture et son paiement en ligne : lien créé, nouveau lien, refus (compte non branché, facture soldée), paiement en attente, reçu, contesté, trop-perçu, remboursement à noter, messages envoyés

- Vu par : voir. Pages (13) : fiche-facture-trop-percu, message-envoye-payer-en-ligne, message-envoye-recu-de-paiement, message-envoye-recu-paiement-en-ligne, fiche-facture-contestation, fiche-facture-fenetre-lien-cree, fiche-facture-fenetre-nouveau-lien, fiche-facture-lien-devis-signe-hors-etablissement, fiche-facture-paiement-en-attente, fiche-facture-paiement-en-ligne-recu, fiche-facture-remboursement-a-noter, lien-de-paiement-refus-compte-non-branche, lien-de-paiement-refus-rien-a-payer.
- Boutons (23) : D1 ; R1 : Encaisser ×2 ; R3 : Envoyer par e-mail ×2, Envoyer par e-mail (fenêtre) ; K1 : Lien de paiement ; K2 : Nouveau lien, Créer un nouveau lien (fenêtre), Créer le lien (fenêtre) ; D8 : Télécharger le PDF ×2 ; R4 : Voir le message envoyé ×2 ; R5 : Avoir ; R2 : Contre-passer ; G1 : Factures ; R6 : Noter le remboursement, Rembourser* ; K3 : Retirer le lien ; D5 : Annuler (fenêtre), Fermer (fenêtre) ; K4 : Copier le lien (fenêtre).

### E23.2 · E-mail d’une facture avec « Payer en ligne », vu par le client

- Vu par : client. Pages (1) : modele-envoi-payer-en-ligne.
- Boutons (9) : D1 ; R5 : Avoir ; R2 : Contre-passer ; R1 : Encaisser ; R3 : Envoyer par e-mail ; G1 : Factures ; D8 : Télécharger le PDF ; D5 : Fermer (fenêtre) ; K5 : Payer … en ligne (fenêtre).

### E23.3 · Fenêtres « Envoyer par e-mail » et « Relancer » avec « Joindre le lien de paiement en ligne »

- Vu par : envoyer. Pages (2) : facture-envoyer-par-e-mail-lien, facture-relancer-lien.
- Boutons (14) : D1 ; R3 : Envoyer par e-mail ×2, Relancer ×2, Envoyer* (fenêtre) ; R5 : Avoir ; R2 : Contre-passer ; R1 : Encaisser ; G1 : Factures ; D8 : Télécharger le PDF ; D5 : Fermer* (fenêtre), Annuler* (fenêtre) ; D10 : Aperçu* (fenêtre).

### E26.5 · Liste des factures au téléphone, en cartes

- Vu par : voir. Pages (1) : liste-factures-telephone.
- Boutons (22) : D1 ; L5 : 1, Suivant ; L3 : Client ↕, Créée par ↕, Numéro ↕, Reste dû ↕, Statut ↕, TTC ↕, Échéance ↕ ; L4 : Colonnes ; L1 : En retard, Ventes, À encaisser, À émettre ; L2 : Factures, Tickets, Tout ; G5 : Modèles répétés ; G2 : Nouvelle facture ; G3 : Voir <n°> ; G4 : Voir le brouillon.

### E4.10 · Créer Facture : adresse, livraison, référence, entité publique, VIES indisponible ou non valide, adresse manquante (refus)

- Vu par : vente. Pages (5) : creer-facture-adresse-et-reference, creer-facture-adresse-manquante, creer-facture-entite-publique, creer-facture-vies-indisponible, creer-facture-vies-non-valide.
- Écart de la maquette : la note de ces pages fait de « Créer » l'émission de la facture, et aucune image ne montre « Émettre », « Émettre et encaisser », « Modifier » ni « Supprimer le brouillon » sur un brouillon ; le code suit section 2, « Brouillon d'une facture » et `:121` (« Créer » enregistre un brouillon sans numéro, qui se modifie, se supprime et s'émet par « Émettre » ou « Émettre et encaisser », calculé une seule fois à son émission) ; image à refaire accepter (protocole, point 8).
- Boutons (11) : D1 ; C4 : Ajouter un produit, Ajouter un service ; C1 : Chercher un client ; C3 : nom d’un client proposé ×2 ; W1 : Créer ×2 ; W2 : Créer & Ajouter un autre ; D4 : Annuler ; G1 : Factures.

### E4.4 · Créer Facture : fenêtre de création rapide d’un client

- Vu par : vente. Pages (1) : creation-rapide-d-un-client.
- Boutons (14) : D1 ; C4 : Ajouter un produit, Ajouter un service ; C1 : Chercher un client ; W1 : Créer ×2 ; W2 : Créer & Ajouter un autre ; D3 : Sélectionnez une option ; D4 : Annuler ; G1 : Factures ; D5 : Annuler (fenêtre), Fermer (fenêtre) ; C2 : Créer (fenêtre) ; D2 : i (fenêtre).

### E6.15 · Créer Facture : ligne de débours, ligne exonérée et son motif

- Vu par : vente. Pages (2) : creer-facture-debours, creer-facture-ligne-exoneree.
- Boutons (11) : D1 ; C5 : Ajouter un débours ; C4 : Ajouter un produit, Ajouter un service ; C1 : Chercher un client ; C3 : nom d’un client proposé ×2 ; D4 : Annuler ; G1 : Factures ; W1 : Créer* ; W2 : Créer & Ajouter un autre*.

### E6.2 · Liste des factures : lecture seule (établissement fermé, sans « Nouvelle facture »), vide, nature et recherche par numéro, puces « Transformé » et « Chèque impayé »

- Vu par : voir. Pages (4) : factures-lecture-seule, factures-liste-vide, factures-nature-et-recherche, factures-puces-transforme-et-cheque-impaye.
- Boutons (23) : D1 ; L5 : 1, Suivant ; L3 : Client↕, Créée par↕, Numéro↕, Reste dû↕, Statut↕, TTC↕, Échéance↕ ; L4 : Colonnes ; L1 : En retard ×2, Ventes, À encaisser ×2, À émettre ; L2 : Factures, Tickets, Tout ; G2 : Nouvelle facture ; G3 : Voir <n°> ; G4 : Voir le brouillon*.

### E6.3 · Fiches : encaisser (refus des espèces, titres-restaurant et date), acomptes déduits, garantie légale, ticket à transformer et réimprimer

- Vu par : voir. Pages (5) : encaisser-refus-especes, encaisser-titres-restaurant-et-date, fiche-facture-acomptes-deduits, fiche-garantie-legale, fiche-ticket-transformer-et-reimprimer.
- Boutons (16) : D1 ; R1 : Encaisser, Encaisser (fenêtre) ×2 ; R3 : Envoyer par e-mail ×2, Relancer ; T1 : Transformer en facture ; D8 : Télécharger le PDF ×2 ; G1 : Factures ; D5 : Annuler (fenêtre), Fermer (fenêtre) ; R5 : Avoir* ; R2 : Contre-passer* ; D9 : Réimprimer*.

### E6.9 · Créer Facture : acomptes à déduire, référence et adresses, remise sur le total

- Vu par : vente. Pages (3) : facture-acomptes-a-deduire, facture-reference-et-adresses, facture-remise-sur-le-total.
- Boutons (9) : D1 ; C4 : Ajouter un produit, Ajouter un service ; C1 : Chercher un client ; W1 : Créer ; W2 : Créer & Ajouter un autre ; D3 : Sélectionnez une option ; D4 : Annuler ; G1 : Factures.

### E7.6 · Fiche d’une facture : encaisser (intervention urgente, refus sept jours), envoyer (premier envoi, client qui préfère le papier), devis signé hors de l’établissement, envois

- Vu par : voir. Pages (6) : facture-encaisser-intervention-urgente, facture-encaisser-refuse-sept-jours, facture-envoyer-par-e-mail-premier-envoi, facture-envoyer-prefere-le-papier, fiche-facture-devis-signe-hors-etablissement, fiche-facture-envois.
- Boutons (18) : D1 ; R1 : Encaisser ×3 ; R3 : Envoyer par e-mail ×3, Envoyer* (fenêtre) ; D6 : Imprimer un bon de livraison ; D8 : Télécharger le PDF ×2 ; R4 : Voir le message envoyé ; R5 : Avoir ; R2 : Contre-passer ; G1 : Factures ; D5 : Fermer* (fenêtre), Annuler* (fenêtre) ; D10 : Aperçu* (fenêtre).

### E7.8 · Créer Facture : livraison intracommunautaire enlevée par le client

- Vu par : vente. Pages (1) : creer-facture-livraison-enlevee-par-le-client.
- Boutons (9) : D1 ; C4 : Ajouter un produit, Ajouter un service ; C3 : nom d’un client proposé ; C1 : Chercher un client ; W2 : Créer & Ajouter un autre ; D4 : Annuler ; C2 : Créer ; G1 : Factures.

### E8.3 · Créer Facture selon l’activité : certification manquante (refus), situation de chantier, meublé, réservation non honorée, restauration, sans attestation (refus), séjour

- Vu par : vente. Pages (7) : facture-certification-manquante, facture-chantier-situation, facture-meuble, facture-reservation-non-honoree, facture-restauration, facture-sans-attestation, facture-sejour.
- Écart de la maquette : la note de ces pages fait de « Créer » l'émission de la facture, sans « Émettre » ni « Émettre et encaisser » sur le brouillon ; le code suit section 2, « Brouillon d'une facture » et `:121` (« Créer » enregistre un brouillon sans numéro, qui se modifie, se supprime et s'émet par « Émettre » ou « Émettre et encaisser », calculé une seule fois à son émission) ; image à refaire accepter (protocole, point 8).
- Boutons (14) : D1 ; C4 : Ajouter un produit, Ajouter un service ; C1 : Chercher un client ; W1 : Créer ×2 ; W2 : Créer & Ajouter un autre ×2 ; C3 : nom d’un client proposé ×3 ; C6 : Ajouter une nuitée ; D4 : Annuler ; G1 : Factures.

### E8.4 · Fiches selon l’activité : chantier, retenue échue, séjour, séjour signalé, ticket de séjour

- Vu par : voir. Pages (5) : fiche-facture-chantier, fiche-facture-retenue-echue, fiche-facture-sejour-signale, fiche-facture-sejour, fiche-ticket-sejour.
- Boutons (9) : D1 ; R1 : Encaisser ; R3 : Envoyer par e-mail ; H1 : Signaler un départ sans paiement ; D8 : Télécharger le PDF ; R5 : Avoir ; R2 : Contre-passer ; H2 : Encaisser la retenue ; G1 : Factures.

### E9.3 · Liste avec « Transmission » et fiches : déposée, non transmise (incident), refusée par la conversion, refusée par le client, erreur de routage, rejetée

- Vu par : voir. Pages (7) : fiche-facture-deposee, fiche-facture-non-transmise-incident, fiche-facture-refusee-erreur-de-routage, fiche-facture-refusee-par-la-conversion, fiche-facture-refusee-par-le-client, fiche-facture-rejetee, liste-des-factures-transmission.
- Boutons (31) : D1 ; E4 : Annuler et refaire ; L3 : Client↕, Créée par↕, Numéro↕, Reste dû↕, Statut↕, TTC↕, Transmission↕, Échéance↕ ; L4 : Colonnes ; L1 : En retard, Ventes, À encaisser, À émettre ; R1 : Encaisser ; R3 : Envoyer par e-mail, Relancer ; G1 : Factures ; L2 : Factures, Tickets, Tout ; E2 : Redéposer ; E1 : Relancer la transmission ; E3 : Retransmettre ; D8 : Télécharger le PDF ; G3 : Voir <n°> ; R5 : Avoir ; R2 : Contre-passer ; G2 : Nouvelle facture ; G4 : Voir le brouillon.

### E9.5 · Créer Facture : circuit lu du client (plateforme agréée, e-reporting, entité publique, société non connectée)

- Vu par : vente. Pages (5) : creer-facture-e-reporting, creer-facture-entite-publique-par-la-plateforme, creer-facture-entite-publique, creer-facture-plateforme-agreee, creer-facture-societe-non-connectee.
- Écart de la maquette : « Créer » y est le seul geste qui mène à la facture, sans « Émettre » ni « Émettre et encaisser » sur le brouillon ; le code suit section 2, « Brouillon d'une facture » et `:121` (« Créer » enregistre un brouillon sans numéro, qui se modifie, se supprime et s'émet par « Émettre » ou « Émettre et encaisser », calculé une seule fois à son émission) ; image à refaire accepter (protocole, point 8).
- Boutons (11) : D1 ; C4 : Ajouter un produit, Ajouter un service ; C3 : nom d’un client proposé ×3 ; C1 : Chercher un client ; W1 : Créer ; W2 : Créer & Ajouter un autre ; D4 : Annuler ; G1 : Factures.

### F12.9 · Aperçu du PDF d’une facture

- Vu par : voir. Pages (1) : facture-pdf.
- Boutons (15) : D1 ; C4 : Ajouter un produit, Ajouter un service ; C1 : Chercher un client ; C5 : Déplacer, Supprimer ; D2 : En savoir plus : TVA % ; D3 : Sélectionnez une option ; D4 : Annuler ; W1 : Créer ×2 ; W2 : Créer & Ajouter un autre ; G1 : Factures ; D5 : Fermer (fenêtre) ; D8 : Télécharger le PDF (fenêtre).

### F6.10 · Fiche d’un ticket sans « Avoir » (sans l’autorisation)

- Vu par : voir. Pages (1) : fiche-ticket-sans-bouton-avoir.
- Boutons (5) : D1 ; D8 : Télécharger le PDF ; G1 : Factures* ; R3 : Envoyer par e-mail* ; R2 : Contre-passer*.

### F6.12 · Liste des factures sans encadré « Proposé »

- Vu par : voir. Pages (1) : factures-sans-encadre-propose.
- Boutons (22) : D1 ; L5 : 1, Suivant ; L3 : Client↕, Créée par↕, Numéro↕, Reste dû↕, Statut↕, TTC↕, Échéance↕ ; L4 : Colonnes ; L1 : En retard, Ventes, À encaisser, À émettre ; L2 : Factures, Tickets, Tout ; G2 : Nouvelle facture ; G3 : Voir <n°> ; G5 : Modèles répétés* ; G4 : Voir le brouillon*.

### F6.16 · Fiche d’une facture : numéro du reçu de paiement

- Vu par : voir. Pages (1) : fiche-facture-numero-du-recu.
- Boutons (7) : D1 ; R1 : Encaisser ; R3 : Envoyer par e-mail ; D8 : Télécharger le PDF ; R5 : Avoir ; G1 : Factures ; R2 : Contre-passer*.

### F6.7 · Créer Facture : phrase sur l’acompte

- Vu par : vente. Pages (1) : facture-phrase-sur-l-acompte.
- Écart de la maquette : la phrase « Un acompte reçu avant la facture ne s’enregistre pas encore dans PILIQI. », sur cette page et presque chaque page de « Créer Facture » (E4.4, E4.10, E6.9, E8.3, E9.5…) ; le code suit `documents-de-vente.md:109` (tout acompte reçu avant la facture s'enregistre) et n'écrit cette phrase sur aucune page ; image à refaire accepter (protocole, point 8).
- Boutons (9) : D1 ; C4 : Ajouter un produit, Ajouter un service ; C1 : Chercher un client ; D3 : Sélectionnez une option ; D4 : Annuler ; G1 : Factures ; W1 : Créer* ; W2 : Créer & Ajouter un autre*.

### F7.1 · Créer Facture : natures et mentions

- Vu par : vente. Pages (1) : creer-facture-natures-et-mentions.
- Boutons (9) : D1 ; C4 : Ajouter un produit, Ajouter un service ; C3 : nom d’un client proposé ; C1 : Chercher un client ; W2 : Créer & Ajouter un autre ; D4 : Annuler ; C2 : Créer ; G1 : Factures.

### F7.2 · Créer Facture : pays ou territoire

- Vu par : vente. Pages (1) : creer-facture-pays-ou-territoire.
- Boutons (9) : D1 ; C4 : Ajouter un produit, Ajouter un service ; C3 : nom d’un client proposé ; C1 : Chercher un client ; W2 : Créer & Ajouter un autre ; D4 : Annuler ; C2 : Créer ; G1 : Factures.

### F7.7 · Fiche d’une facture : nature de l’opération

- Vu par : voir. Pages (1) : fiche-facture-nature-de-l-operation.
- Écart de la maquette : la fiche d'une facture payée à un professionnel (Sunrise Trading Ltd, Handyteile Berlin GmbH) montre « Échéance — » ; le code suit `documents-de-vente.md:105` (une facture à un professionnel imprime toujours son échéance ; contrainte `factures_echeance_d_un_professionnel`) et montre la date enregistrée ; image à refaire accepter (protocole, point 8).
- Boutons (4) : R3 : Envoyer par e-mail ; D8 : Télécharger le PDF ; R5 : Avoir ; G1 : Factures.

### F9.1 · Fiche d’une facture : circuit réglementaire

- Vu par : voir. Pages (1) : circuit-reglementaire-de-la-facture.
- Boutons (6) : D1 ; R1 : Encaisser ; R3 : Envoyer par e-mail ; D8 : Télécharger le PDF ; R5 : Avoir ; G1 : Factures.

### N23.1 (galerie E23.1) · Fiche d’une facture : lien de paiement retiré

- Vu par : voir. Pages (1) : fiche-facture-avec-lien-retire-section-paiement.
- Boutons (10) : D1 ; R1 : Encaisser ; R3 : Envoyer par e-mail ; K1 : Lien de paiement ; K2 : Nouveau lien ; D8 : Télécharger le PDF ; R4 : Voir le message envoyé ; R5 : Avoir ; R2 : Contre-passer ; G1 : Factures.

### N23.13 · Contre-passer un paiement en ligne d’un compte Stripe débranché : fiche, fenêtre, après

- Vu par : voir. Pages (3) : contre-passer-un-paiement-en-ligne-fenetre, contre-passer-un-paiement-en-ligne, fiche-facture-fac-mtr-2027-000394-apres-contre-p.
- Boutons (14) : D1 ; R2 : Contre-passer ×2, Contre-passer (fenêtre) ; R3 : Envoyer par e-mail ×2 ; D8 : Télécharger le PDF ×2 ; R4 : Voir le message envoyé ×2 ; R5 : Avoir ; G1 : Factures ; D5 : Annuler (fenêtre), Fermer (fenêtre).

### N23.3 (galerie E23.3) · Fiche d’une facture après la relance

- Vu par : voir. Pages (1) : fiche-facture-fac-mtr-2027-000391-apres-relance.
- Boutons (20) : D1 ; R1 : Encaisser ; R3 : Envoyer par e-mail, Relancer ; D8 : Télécharger le PDF ; R5 : Avoir ; G1 : Factures ; R4 : Voir le message envoyé ; pages d’une autre partie (12) : Accepter, En savoir plus sur ces traceurs, Payer 177,06 € sur la page de Stripe, Politique de confidentialité de Stripe, Refuser, Retour à la page de paiement, Réglages des témoins de Stripe, Aide, Conditions générales d’utilisation, Mentions légales, Payer 177,06 €, Politique de confidentialité, décrits dans etablissement/lien-de-paiement (page publique, notice des traceurs, pages du site).

### N26.20 · Liste des factures vue par un administrateur

- Vu par : voir. Pages (1) : factures-panneau-etablissement-vue-fontaine-admi.
- Boutons (20) : D1 ; L5 : 1, Suivant ; L3 : Client↕, Créée par↕, Numéro↕, Reste dû↕, Statut↕, TTC↕, Échéance↕ ; L4 : Colonnes ; L1 : En retard, Ventes, À encaisser, À émettre ; L2 : Factures, Tickets, Tout ; G3 : Voir <n°> ; G4 : Voir le brouillon.

### N26.5 (galerie E26.5) · Modèles de factures répétées au téléphone

- Vu par : vente. Pages (1) : modeles-factures-repetees.
- Écart de la maquette : modeles-factures-repetees (390 pixels) montre les onglets Tous, Actifs, Suspendus, Arrêtés, que N6.13 n'a pas à 1280 pixels ; le code suit la section 9, point 22 du fichier principal (option a : un seul écran, ces quatre onglets aux deux largeurs, en cartes sur un téléphone, `ecrans.md:36`) ; image à refaire accepter (protocole, point 8).
- Boutons (5) : D1 ; L2 : Actifs, Arrêtés, Suspendus, Tous.

### N6.1 · Transformer en facture : nominal, client professionnel, et les refus (adresse manquante, déjà transformée, détaxe, repris par un avoir, ticket dû)

- Vu par : vente et avoir. Pages (7) : transformer-en-facture-adresse-manquante, transformer-en-facture-client-professionnel, transformer-en-facture-deja-transformee, transformer-en-facture-detaxe, transformer-en-facture-repris-par-un-avoir, transformer-en-facture-ticket-du, transformer-en-facture.
- Boutons (11) : D1 ; G1 : Factures ; D8 : Télécharger le PDF ; D5 : Annuler (fenêtre), Fermer (fenêtre) ; T1 : Transformer en facture (fenêtre) ×2 ; C2 : Nouveau client (fenêtre) ; R3 : Envoyer par e-mail* ; R5 : Avoir* ; R2 : Contre-passer*.

### N6.13 · Liste des modèles répétés : vendeur, vide, remplie

- Vu par : vente. Pages (3) : modeles-repetes-vendeur, modeles-repetes-vide, modeles-repetes.
- Écart de la maquette : modeles-repetes, modeles-repetes-vendeur et modeles-repetes-vide n'ont pas les onglets Tous, Actifs, Suspendus, Arrêtés de N26.5 ; le code suit la section 9, point 22 du fichier principal (option a : ces quatre onglets aux deux largeurs) ; image à refaire accepter (protocole, point 8).
- Boutons (4) : D1 ; M1 : Nouveau modèle ×2 ; G6 : À émettre (1).

### N6.14 · Modèle répété : nouveau, refus du prix, suspendu, arrêter et après

- Vu par : vente. Pages (6) : modele-repete-arreter-apres, modele-repete-arreter, modele-repete-nouveau, modele-repete-refus-prix, modele-repete-suspendu, modele-repete.
- Écart de la maquette : le modèle n'a ni « Modifier », ni le jour « dernier du mois », ni le choix de la période à échoir ou échue ; le code suit section 2, « Factures répétées et « À émettre » » et `:118` ; image à refaire accepter (protocole, point 8).
- Boutons (9) : D1 ; M2 : Arrêter, Reprendre, Suspendre ; G5 : Modèles répétés ×2 ; D5 : Annuler (fenêtre), Fermer (fenêtre) ; M1 : Créer le modèle*.

### N6.15 · « À émettre » : remplie, vide, refus du prix fixé

- Vu par : voir. Pages (3) : a-emettre-refus-prix-fixe, a-emettre-vide, a-emettre.
- Boutons (3) : D1 ; M3 : Émettre la sélection ; G5 : Modèles répétés*.

### N7.12 · Imprimer un bon de livraison : rempli, sans bien, refus de quantité

- Vu par : voir. Pages (3) : imprimer-un-bon-de-livraison-refus-quantite, imprimer-un-bon-de-livraison-sans-bien, imprimer-un-bon-de-livraison.
- Boutons (5) : D1 ; D7 : Imprimer ×2 ; G3 : <n°> ; G1 : Factures.

### N7.13 · Bon de livraison imprimé (aucun bouton)

- Vu par : voir. Pages (1) : bon-de-livraison-imprime.
- Boutons (0) : .

### N7.14 · Vente à distance dans l’Union : refusée (seuil dépassé sans guichet unique), au taux du pays, fiche

- Vu par : vente. Pages (3) : creer-facture-vente-a-distance-refusee, creer-facture-vente-a-distance-taux-du-pays, fiche-facture-vente-a-distance-taux-du-pays.
- Boutons (13) : D1 ; C4 : Ajouter un produit, Ajouter un service ; C1 : Chercher un client ; W1 : Créer ; W2 : Créer & Ajouter un autre ; R3 : Envoyer par e-mail ; C3 : nom d’un client proposé ; D8 : Télécharger le PDF ; D4 : Annuler ; R5 : Avoir ; C2 : Créer ; G1 : Factures.

### N7.3 · Aperçu de l’e-mail d’une facture

- Vu par : envoyer. Pages (1) : modele-envoi-d-une-facture.
- Boutons (14) : R5 : Avoir ; R2 : Contre-passer ; G1 : Factures ; D5 : Fermer (fenêtre) ; R1 : Encaisser* ; R3 : Envoyer par e-mail* ; pages d’une autre partie (8) : (sans libellé), Accepter, Devis, Refuser, Retirer le lien de réponse, Télécharger le PDF, Fermer, Lire le devis et répondre, décrits dans etablissement/devis (e-mail d’un devis).

### N7.4 · Preuves d’exonération : noter, refus (date future, déjà notée), export, établie par le client, à fournir, en retard, prouvée, intracommunautaire incomplète ou prouvée, lecture seule, annuler, modèle de déclaration

- Vu par : justifier. Pages (17) : annuler-la-preuve-sans-motif, annuler-la-preuve, modele-de-declaration-de-l-acquereur, noter-une-preuve-date-future, noter-une-preuve-deja-notee, noter-une-preuve-export, noter-une-preuve, preuves-etablie-par-le-client, preuves-export-a-fournir, preuves-export-en-retard, preuves-export-prouve, preuves-intracommunautaire-incomplete, preuves-intracommunautaire-prouvee, preuves-lecture-seule, preuves-preuve-annulee, preuves-saint-martin, preuves-sans-autorisation.
- Écart de la maquette : la fiche d'une facture payée à un professionnel (Sunrise Trading Ltd, Handyteile Berlin GmbH) montre « Échéance — » ; le code suit `documents-de-vente.md:105` (une facture à un professionnel imprime toujours son échéance ; contrainte `factures_echeance_d_un_professionnel`) et montre la date enregistrée ; image à refaire accepter (protocole, point 8).
- Boutons (13) : D5 : Annuler, Annuler (fenêtre), Fermer (fenêtre) ; R3 : Envoyer par e-mail ; P1 : Noter une preuve, Noter (fenêtre) ; D8 : Télécharger le PDF ×2 ; P3 : Télécharger le modèle de déclaration, Télécharger (PDF) (fenêtre) ; R5 : Avoir ; G1 : Factures ; P2 : Annuler la preuve (fenêtre).

### N7.5 (galerie F7.5) · Liste des factures vue par un observateur (sans « Nouvelle facture »)

- Vu par : voir. Pages (1) : factures-vu-observateur-etablissement-c-morel-le.
- Écart de la maquette : « Voir <n°> » mène à l'aperçu d'un e-mail ; le code suit `ecrans.md:35` (tout numéro de document ouvre sa fiche) ; image à refaire accepter (protocole, point 8).
- Boutons (20) : D1 ; L5 : 1, Suivant ; L3 : Client↕, Créée par↕, Numéro↕, Reste dû↕, Statut↕, TTC↕, Échéance↕ ; L4 : Colonnes ; L1 : En retard, Ventes, À encaisser, À émettre ; L2 : Tout, Factures*, Tickets* ; G3 : Voir <n°> ; G4 : Voir le brouillon*.

### N7.6 · Détaxe d’un ticket : aucun bordereau, avoir émis, bordereau noté, déjà noté, sous le seuil, annulation, visa, remboursement, sans visa dans le délai, société suspendue, visa hors délai, visa noté

- Vu par : justifier. Pages (14) : detaxe-aucun-bordereau, detaxe-avoir-emis, detaxe-bordereau-deja-note, detaxe-bordereau-note, detaxe-bordereau-sous-le-seuil, detaxe-noter-l-annulation, detaxe-noter-le-bordereau, detaxe-noter-le-visa, detaxe-rembourser-la-detaxe, detaxe-sans-visa-dans-le-delai, detaxe-societe-suspendue, detaxe-visa-hors-delai, detaxe-visa-note, fiche-ticket-annulation-bordereau-notee.
- Boutons (14) : X1 : Noter le bordereau ; X2 : Noter le visa ; X3 : Noter l’annulation, Noter (fenêtre), Noter l’annulation (fenêtre) ; X4 : Rembourser la détaxe, Rembourser (fenêtre) ; D8 : Télécharger le PDF ×2 ; R5 : Avoir ; G1 : Factures ; D5 : Annuler (fenêtre), Fermer (fenêtre) ; D2 : i (fenêtre).

### N7.7 · Régulariser une vente sans preuve de sortie : nominal, TVA en plus, preuve notée entre-temps, déjà régularisée

- Vu par : vente et avoir. Pages (4) : regulariser-la-vente-preuve-notee, regulariser-la-vente-tva-en-plus, regulariser-la-vente, vente-deja-regularisee.
- Écart de la maquette : la fiche d'une facture payée à un professionnel (Sunrise Trading Ltd, Handyteile Berlin GmbH) montre « Échéance — » ; le code suit `documents-de-vente.md:105` (une facture à un professionnel imprime toujours son échéance ; contrainte `factures_echeance_d_un_professionnel`) et montre la date enregistrée ; image à refaire accepter (protocole, point 8).
- Boutons (10) : R3 : Envoyer par e-mail ; Y1 : Régulariser la vente ; D8 : Télécharger le PDF ×2 ; R5 : Avoir ; G1 : Factures ; D5 : Annuler (fenêtre), Fermer (fenêtre) ; Y2 : Émettre l’avoir et la facture (fenêtre) ; P1 : Noter une preuve*.

### N9.7 · Redéposer (code de routage, code vide refusé) et Retransmettre

- Vu par : voir. Pages (3) : redeposer-code-de-routage-vide, redeposer-la-facture-rejetee, retransmettre-la-facture-refusee.
- Boutons (15) : D1 ; E2 : Redéposer, Redéposer sous le même numéro (fenêtre) ×2 ; E3 : Retransmettre, Retransmettre (fenêtre) ; R5 : Avoir ; R2 : Contre-passer ; R1 : Encaisser ; R3 : Envoyer par e-mail, Relancer ; G1 : Factures ; D8 : Télécharger le PDF ; D5 : Annuler (fenêtre), Fermer (fenêtre).

## Tests en navigateur

Fichiers sous `tests/Browser`, un par écran de cette annexe ; chaque geste de chaque écran, à 1280 et à 390 pixels, clair et sombre (protocole, point 8) :

- Gestes d'affichage, sans aucune requête au serveur (vérifié par l'absence de requête réseau) : tuiles L1, onglets L2, tris L3, colonnes L4, pages L5, bulles « En savoir plus », lignes du formulaire C4 à C6 (ajout, suppression, déplacement), aperçu des totaux pendant la saisie, onglets Tous, Actifs, Suspendus, Arrêtés des modèles répétés à 1280 et à 390 pixels (N6.13, N26.5 ; section 9, point 22), impression du bon de livraison (N7.12, N7.13).
- Gestes qui écrivent : « Créer » et « Créer & Ajouter un autre » (le brouillon s'ouvre, sans numéro), « Émettre » et « Émettre et encaisser » du brouillon une fois leur image acceptée, chaque fenêtre (preuve, bordereau, visa, annulation, régularisation, transformation, redépôt, retransmission) validée puis fermée sans rien écrire ; chaque double clic n'écrit qu'une fois (jeton).
- Refus : chacun en alerte claire, en français, au bon endroit (adresse manquante, certification manquante, sans attestation, prix fixé sans l'autorisation, preuve datée de demain, preuve déjà notée, code de routage vide, quantité du bon de livraison au-delà du document).
- Droits : liste lue sans « Nouvelle facture » par l'observateur, en lecture seule et dans un établissement fermé (E6.2, N7.5) ; fiche d'un ticket sans « Avoir » (F6.10) ; vendeur limité à ses factures ; établissement d'un cabinet sans les écrans de `cabinets.md:100`.
- Liens : chaque numéro de document ouvre sa fiche (`ecrans.md:35`) ; fil d'Ariane « Factures » ; au téléphone, listes en cartes (`ecrans.md:36`).
- Écarts : les boutons d'un écart de la maquette ne se codent, et ne se testent, qu'une fois leur image acceptée ; jusque-là, le test vérifie la règle que le code suit (le numéro ouvre la fiche, l'échéance s'affiche, la phrase sur l'acompte n'est pas écrite).
