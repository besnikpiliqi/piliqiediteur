## Écrans prévus par la carte, pas encore dessinés, dont le contenu change

Ces écrans n’existent pas dans la maquette (non comptés dans les pages). Références : `../carte/releve-ecrans.md` et `../carte/consignes-ecrans.md`.

| Écran prévu | Ce qui change |
|---|---|
| C01 fenêtre « Changer vos fonctions et vos options » | huit cases ; bulle du forfait avec les 0,20 € HT par paiement |
| C02 plafond de 79 € atteint (EI Studio Marchal) | l’exemple tombe : sans les 20 €, décembre fait 64,00 € HT, sous le plafond ; prendre une société aux huit fonctions (82,00 € ramenés à 79,00 €) |
| C06 confirmation du retrait d’une fonction (SAS Mobile Express retire « Devis en ligne ») | 82,00 − 8,00 = 74,00 €, sous le plafond : « 0 € de moins » devient 5,00 € de moins ; prévu : 250,00 € HT, TVA 43,70 €, 293,70 € TTC (au lieu de 255,00 / 44,70 / 299,70) ; le bloc « Paiement par lien : liens déjà envoyés payables » tombe |
| C10b fiche d’une facture sans « Paiement par lien » | à supprimer |
| C11b menu d’un établissement au forfait seul | « Paiement en ligne » reste au menu |
| C13 premières étapes, C14 invitation du cabinet, C17 page « Abonnement » au forfait seul | huit fonctions ; bulle du forfait |
| Page publique SP8 et calculateur | « toutes les fonctions » : 82,00 € sans le plafond (et non 102,00 €) |
| Données fixes de la carte (`consignes-ecrans.md`) | EI Studio Marchal : novembre 57,50 € HT (TVA 11,50 €, 69,00 € TTC), décembre 64,00 € HT (TVA 12,80 €, 76,80 € TTC), au lieu de 75,00 et 79,00 € HT ; SAS Mobile Express, facture de novembre : ligne « Plafond » −3,00 € au lieu de −23,00 €, ligne « Paiement par lien » ôtée, totaux inchangés. Montants à confirmer avec `travail-propositions/calcul_carte.py` |

## Étude W28 (abonnement des cabinets, `../W28-abonnement/ecrans-a-dessiner.md`)

| Écrans de l’étude (numéros) | Sort avec la décision |
|---|---|
| 1 (SP17), 2 (SP6), 6 (conditions générales, partie « Cabinets »), 7 (F3.7), 8 à 14 (abonnement du cabinet) | à refaire : gratuit sous condition du client abonné, et non pour tout cabinet vérifié à l’Ordre |
| 15 à 18 (délai de vérification à l’Ordre, lecture seule) | à re-trancher avec la condition (PO5, PO10) |
| 19 à 24, 28, 29 (place, membres, options, impayé, seuil de clients) | dépendent de PO11 ; le 28 (seuil « 4 clients sur 5 ») tombe : la condition est d’un client |
| 3, 30 à 36, 38 à 41 (offre de bienvenue « 3 mois offerts ») | la décision n’en parle pas : à re-trancher (PO11) |
| 4, 25, 26, 37 (phrase au client : « 0 € HT pour tout cabinet vérifié », « PILIQI ne verse rien ») | phrase à réécrire avec la condition |
| 42 (fiche société de l’éditeur) | montrer la gratuité du cabinet et sa condition, sans montant |
| 5, 27, 43 (annuaire) | sans lien avec la décision |

## Écrans qui manquent

Aucun n’est dessiné ; aucun ne se code avant que son image soit acceptée.

### Carte et société (a)

- M1. Facture mensuelle des commissions d’une société (PDF, ligne dans « Factures de PILIQI », e-mail, import en charge et son écriture) ; forme selon PO6.
- M2. Détail des commissions du mois dans l’espace de la société (date, établissement, facture payée, 0,20 € HT, total), lisible et téléchargeable.
- M3. Facture de commissions impayée, si PO3 b : relance, « À faire », effet sur la suspension.
- M4. Information et acceptation des nouvelles conditions (la commission) par le propriétaire, si des conditions déjà acceptées changent.

### Paiement par lien (b)

- M5. Annonce du coût avant le premier lien et à chaque création ou envoi (ligne dans la fenêtre « Lien de paiement », case « Joindre le lien » de l’envoi et de la relance, envois groupés et relances automatiques qui joignent un lien).
- M6. Commission d’un paiement remboursé, contesté, ou en trop-perçu (après PO2) : ligne sur la facture ou avoir de commissions.
- M7. Refus de Stripe de prélever la commission, ou compte connecté avant l’acceptation de la condition : message et état du compte.

### Cabinet (c)

- M8. Gratuité pas encore acquise (cabinet nouveau) : ce qui est ouvert, ce qui est fermé, et le geste « Inviter un client » (PO5).
- M9. Gratuité acquise : confirmation (carte, cloche, e-mail) au premier client abonné avec « Votre comptable ».
- M10. Gratuité perdue (dernier client abonné parti ou sans « Votre comptable ») : préavis, date, accès réduit, « À faire », bandeau, e-mail (PO10) ; rien ne s’efface.
- M11. Page « Abonnement » d’un cabinet gratuit : condition et commissions (remplace N24.1-abonnement-cabinet).
- M12. « Paiement en ligne » et compte Stripe d’un cabinet (Intégrations de sa société, établissement de facturation, fiche d’une facture d’honoraires avec son lien, annonce du coût, versements) : aucun écran de cabinet n’existe aujourd’hui.
- M13. Détail et facture mensuelle des commissions d’un cabinet.
- M14. « Votre abonnement commence » et premières étapes d’un cabinet (jamais dessinés).
- M15. Seulement si PO4 b : facturer et faire payer par lien pour un client qui n’est pas sur PILIQI. Cette fonction n’existe ni dans les règles ni dans la maquette.

### Espace de l’éditeur (d)

- M16. Écran « Commissions » : liste paginée (date, société ou cabinet, montant, état : prise, facturée, rendue), lue par index.
- M17. Totaux par mois et par société, filtres, recherche, export.
- M18. États : aucune commission, filtre sans résultat, refus à l’opérateur simple, commission non prise par Stripe (à traiter).
- M19. Facture de commissions vue par l’éditeur et son avoir.
- M20. Changement du montant de la commission (annonce, préavis), si PO9 le permet.

### Site public (e)

- Aucune page nouvelle nécessaire ; SP6 et SP8 portent la gratuité et la commission (SP17 si l’éditeur garde la page dédiée).

## Touchées seulement selon un point ouvert

### Le menu de l’espace de l’éditeur (PO7 b)

Avec une entrée de menu « Commissions », les 147 pages qui montrent ce menu changent (133 de `m25/`, 14 de `m26/`). Avec un onglet dans « Abonnements et factures » (PO7 a), aucune de plus.

### Les « dossiers non liés » d’un cabinet (PO5)

44 pages disent qu’un cabinet travaille ses dossiers non liés avant même d’être actif. Si la condition de gratuité ferme ces dossiers tant qu’aucun client n’est abonné, leur texte change (plusieurs versions d’un même écran : la courante est à fixer au dessin). Elles ne sont pas dans le TSV.

- `m1c/` : images-module-2d-VC7-membre-a-declarer, images-module-2d-VC7-membre-verifiee
- `m1d/` : images-module-13-R13.1-accueil-cabinet-non-actif, images-module-2c-VC7-membre-a-declarer, images-module-2c-VC7-membre-verifiee, images-module-2d-VC7-membre-a-declarer, images-module-2d-VC7-membre-verifiee
- `m2c/` : VC1-verification-cabinet-v2, VC2-verification-cabinet-69-20Y-attestation, VC2-verification-cabinet-verifiee, VC3-courrier-attente, VC3-courrier-epuise, VC4-declarer, VC4-ordre-a-declarer, VC4-ordre-a-reverifier, VC4-ordre-en-attente, VC4-ordre-introuvable, VC4-ordre-radiee, VC5-code-en-attente, VC6-cabinet-resilie, VC6-cabinet-revoque, VC6-cabinet-suspendu
- `m2d/` : VC1-verification-cabinet-v2, VC2-bulle-inscription, VC2-verification-cabinet-69-20Y-attestation, VC2-verification-cabinet-verifiee, VC3-code-expire-bientot, VC3-courrier-attente, VC3-courrier-epuise, VC3-depot-de-pieces, VC3-nouveau-courrier, VC3-piece-deposee, VC4-attestation, VC4-declarer, VC4-modifier, VC4-ordre-a-declarer, VC4-ordre-a-reverifier, VC4-ordre-en-attente, VC4-ordre-introuvable, VC4-ordre-radiee, VC5-code-en-attente, VC6-cabinet-resilie, VC6-cabinet-revoque, VC6-cabinet-suspendu

### Autres

- « Vos étapes : les huit sont faites » (accueils R13.1, pages qui reprennent le tableau de bord du cabinet) : changent seulement si la condition devient une neuvième étape (PO5).

## Vues et écartées

- « Paiement en ligne préparé par le cabinet » (acompte d’impôt sur les sociétés) : paiement à l’administration, pas un lien Stripe.
- Page publique du lien (N23.3), modèles d’e-mail au client (E23.2), messages envoyés au client, « Aucuns frais ne s’ajoutent » : le client payeur ne paie rien de plus ; inchangés.
- « Commission » du dépôt-vente, des cartes bancaires, des places de marché, « Commission européenne » ; « devis gratuit » ; « acquisition gratuite » : sans rapport.
- « 0,20 € » de la taxe de séjour, de l’éco-contribution et du guichet unique : sans rapport. Le « 0,20 € HT » de la facture en plus existe déjà (PO13).
- « Stripe » ou « prestataire d’encaissement » du paiement de l’abonnement à PILIQI : la commission ne vise que les paiements par lien.
- Notifications (N23.2, hors en-tête), suspension (« vos liens n’acceptent plus de paiement »), conditions d’utilisation (N11 et N2b : la commission s’écrit dans les conditions de l’abonnement, E24.9 et N24.9), contrat de sous-traitance (N21.10) : rien trouvé à changer.
- Modes de paiement « Paiement en ligne » (listes, clôtures, exports, R23.1) : inchangés.
- Fiche d’une facture et ses messages : envoi et reçu (`E23.1-message-envoye-*`), paiement en attente, lien retiré (N23.1), fiche après relance (N23.3), page publique indisponible : aucun coût à montrer, le client payeur ne paie rien de plus.
- Modèles « Payer en ligne » (E23.2), e-mail « compte à reconnecter » (EM23.2), journaux d’audit (E23.11, E26.6), « À faire » et bandeaux de la société (E23.9, E25.2, E25.7, E25.8), cookies (N12) : ils nomment le paiement en ligne sans prix ni formule.
- `m23/N23.5-integrations-administrateur` : version précédente de la copie `m1c/`, seule reprise.
- E-mails d’abonnement : EM24.15 (« 150 factures au lieu de 200 ») et EM24.16 (année qui se renouvelle) ne listent aucune fonction, leurs montants ne changent pas ; les autres e-mails EM24 n’ont que des montants à la carte, inchangés par le retrait (sociétés au plafond).
- « Le prix de la formule Complète passe à 84,00 € » (E24.6, EM24.11, N24.8) et « Ajoutez un moyen de paiement » d’une société (E24.6) : relèvent du passage à la carte, pas de cette décision.
- Pages du relevé de la carte non reprises ici (journaux, établissements, états de suspension, fiches de société de l’éditeur, statistiques territoires, autres pages du site dont SP9) : la carte les change ou les garde, la décision du 23/12 n’y ajoute rien.
- Carte v8 (`etude-w/formules-editeur/abonnements-a-la-carte-v8.html`) : version antérieure à la v9, gardée telle quelle ; v7 écartée.
- Les index de module (`index.html`) qui décrivent ces pages se réécrivent avec elles au dessin.

## Communes avec le lot W29 (le propriétaire vend par défaut)

Marquées « aussi W29 » ci-dessus et dans le TSV : les pages N23.1, N23.2, N23.6 et N23.9 (entrée « Caisse » au menu), `A2-inscription-cabinet` (étape « Votre vente » de la frise) et `N26.1-panneau-etablissement-cabinet` (geste « Nouvelle facture »). Les deux lots touchent des parties différentes de ces pages : les dessiner ensemble, ou l’un après l’autre.

## Points ouverts (rien n’est tranché)

- PO1. « Transaction » : chaque paiement réussi par un lien (proposé), ni un lien créé ni un essai refusé.
- PO2. Commission d’un paiement remboursé ou contesté.
- PO3. Comment elle est prise : a) retenue par Stripe sur chaque paiement puis facturée chaque mois avec sa TVA ; b) facturée puis payée par le moyen de paiement de l’abonnement (qu’un cabinet gratuit devrait alors enregistrer).
- PO4. Cabinet, « les clients qui sont dehors PILIQI » : a) les honoraires que ces clients lui paient par lien (ce que les règles permettent) ; b) des ventes encaissées pour leur compte (fonction nouvelle). Et ses honoraires payés par un client abonné : avec ou sans commission ? (la décision dit « 0,20 € HT pour tout le monde »).
- PO5. Cabinet sans client abonné : que peut-il faire (dossiers hors PILIQI compris) ; la maquette et les règles lui ouvrent aujourd’hui les dossiers non liés avant toute activation.
- PO6. Facture des commissions à part ou ligne de la facture d’abonnement (un cabinet gratuit n’a pas de facture d’abonnement).
- PO7. Éditeur : a) onglet dans « Abonnements et factures » ; b) entrée de menu. Et l’écran des commissions montre des montants par société : `administration-de-l-editeur.md` ne montre aucun montant sur la fiche d’une société ni dans les statistiques, et rien de son activité hors ses factures de PILIQI.
- PO8. Qui voit les 0,20 € dans un établissement : la carte dit qu’aucun écran d’établissement ne montre de prix ; la décision veut le coût annoncé.
- PO9. Changement du montant de la commission : suit-il la règle des prix de l’abonnement (aucune hausse dans les douze mois après la validation, préavis de trois mois) ?
- PO10. Cabinet qui perd sa condition : délai, accès réduit.
- PO11. Cabinet gratuit : membres, place des documents, bureaux, factures, offre de bienvenue du client invité.
- PO12. Plafond : sans les 20 €, forfait et huit fonctions font 82,00 € ; il reste à 79 € tant que l’éditeur ne dit rien.
- PO13. « 0,20 € HT » désigne déjà la facture en plus : écrire partout « 0,20 € HT par paiement en ligne » pour ne pas les confondre.
