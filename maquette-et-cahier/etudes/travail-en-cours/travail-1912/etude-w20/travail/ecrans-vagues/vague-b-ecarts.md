# Vague B : écart entre le relevé et les lots

Base : maquette au commit 28b7ae5c (vague A commitée), règles au commit a38cd995 (W30 lots 1, 1 bis et 2 bis). Ce fichier se refait par `vague-b-outils/ecarts_vague_b.py`, après `generer_vague_b.py`. Les décisions citées (Q35 à Q74) sont dans `questions.md`.

## Chiffres

| Mesure | Nombre |
|---|---|
| Pages vivantes de vague B dans `recouvrements.tsv` | 190 |
| Pages ajoutées à la vague B (Q42 ; index du module 23) | 11 |
| Lignes de `vague-b-table.tsv` | 201 |
| … dont « index » | 7 |
| … dont « page vivante » | 175 |
| … dont « page à retirer » | 1 |
| … dont « sortie de la vague B » | 18 |
| Pages vivantes et index dans les dix lots | 182 |
| Variantes à corriger | 23 |
| Variantes figées (exclus) | 26 |
| Écrans nouveaux | 42 |
| Pages à retirer | 1 |
| Liens à écrire dans la maquette cliquable (`lots/WB-liens.json`) | 23 |

## Pages qui sortent de la vague B (Q41)

| Page | Raison |
|---|---|
| `images-module-1d/images-module-06-E6.11-paiement-en-ligne-envoyer-par-e-mail.html` | la fenêtre du lien, son envoi et la fiche payée ne montrent jamais la commission (commission-paiement-en-ligne.md l. 28) ; aucun autre changement ne la touche |
| `images-module-1d/images-module-06-E6.11-paiement-en-ligne-lien-et-qr-code.html` | la fenêtre du lien, son envoi et la fiche payée ne montrent jamais la commission (commission-paiement-en-ligne.md l. 28) ; aucun autre changement ne la touche |
| `images-module-1d/images-module-06-E6.11-paiement-en-ligne-paye.html` | la fenêtre du lien, son envoi et la fiche payée ne montrent jamais la commission (commission-paiement-en-ligne.md l. 28) ; aucun autre changement ne la touche |
| `images-module-1d/images-module-23-E23.1-fiche-facture-contestation.html` | la commission reste due sur un paiement remboursé ou contesté, sans avoir (commission-paiement-en-ligne.md l. 26) ; aucune page d'un établissement ne la montre hors « Paiement en ligne » (commission-paiement-en-ligne.md l. 28) : la ligne conditionnelle du relevé W30 tombe |
| `images-module-1d/images-module-23-E23.1-fiche-facture-fenetre-lien-cree.html` | la fenêtre du lien et l'e-mail du lien ne montrent jamais la commission (commission-paiement-en-ligne.md l. 28) ; aucun autre changement ne la touche |
| `images-module-1d/images-module-23-E23.1-fiche-facture-fenetre-nouveau-lien.html` | la fenêtre du lien et l'e-mail du lien ne montrent jamais la commission (commission-paiement-en-ligne.md l. 28) ; aucun autre changement ne la touche |
| `images-module-1d/images-module-23-E23.1-fiche-facture-remboursement-a-noter.html` | la commission reste due sur un paiement remboursé ou contesté, sans avoir (commission-paiement-en-ligne.md l. 26) ; aucune page d'un établissement ne la montre hors « Paiement en ligne » (commission-paiement-en-ligne.md l. 28) : la ligne conditionnelle du relevé W30 tombe |
| `images-module-1d/images-module-23-E23.3-facture-envoyer-par-e-mail-lien.html` | la fenêtre du lien et l'e-mail du lien ne montrent jamais la commission (commission-paiement-en-ligne.md l. 28) ; aucun autre changement ne la touche |
| `images-module-1d/images-module-23-E23.3-facture-relancer-lien.html` | la fenêtre du lien et l'e-mail du lien ne montrent jamais la commission (commission-paiement-en-ligne.md l. 28) ; aucun autre changement ne la touche |
| `images-module-1d/images-module-23-E23.8-rembourser-paiement-en-ligne.html` | la commission reste due sur un paiement remboursé ou contesté, sans avoir (commission-paiement-en-ligne.md l. 26) ; aucune page d'un établissement ne la montre hors « Paiement en ligne » (commission-paiement-en-ligne.md l. 28) : la ligne conditionnelle du relevé W30 tombe |
| `images-module-1d/images-module-23-E23.8-rembourser-prerempli-depuis-la-facture.html` | la commission reste due sur un paiement remboursé ou contesté, sans avoir (commission-paiement-en-ligne.md l. 26) ; aucune page d'un établissement ne la montre hors « Paiement en ligne » (commission-paiement-en-ligne.md l. 28) : la ligne conditionnelle du relevé W30 tombe |
| `images-module-23/EM23.1-email-paiement-en-ligne-conteste.html` | la commission reste due sur un paiement remboursé ou contesté, sans avoir (commission-paiement-en-ligne.md l. 26) ; aucune page d'un établissement ne la montre hors « Paiement en ligne » (commission-paiement-en-ligne.md l. 28) : la ligne conditionnelle du relevé W30 tombe |
| `images-module-23/N23.13-contre-passer-un-paiement-en-ligne-fenetre.html` | la commission reste due sur un paiement remboursé ou contesté, sans avoir (commission-paiement-en-ligne.md l. 26) ; aucune page d'un établissement ne la montre hors « Paiement en ligne » (commission-paiement-en-ligne.md l. 28) : la ligne conditionnelle du relevé W30 tombe |
| `images-module-24/N24.9-enregistrement-en-cours.html` | page de retour de l'encaissement, qui ne montre ni montant ni formule ni fonction (le paiement ne s'enregistre qu'à la notification signée, abonnements.md l. 61) : la consigne de la carte (« le montant de 270,00 € devient le reste dû ») ne la touche pas ; seule N24.9-paiement-en-cours-de-confirmation montre ce montant (questions.md Q41) |
| `images-module-24/N24.9-moyen-enregistre.html` | page de retour de l'encaissement, qui ne montre ni montant ni formule ni fonction (le paiement ne s'enregistre qu'à la notification signée, abonnements.md l. 61) : la consigne de la carte (« le montant de 270,00 € devient le reste dû ») ne la touche pas ; seule N24.9-paiement-en-cours-de-confirmation montre ce montant (questions.md Q41) |
| `images-module-24/N24.9-moyen-refuse.html` | page de retour de l'encaissement, qui ne montre ni montant ni formule ni fonction (le paiement ne s'enregistre qu'à la notification signée, abonnements.md l. 61) : la consigne de la carte (« le montant de 270,00 € devient le reste dû ») ne la touche pas ; seule N24.9-paiement-en-cours-de-confirmation montre ce montant (questions.md Q41) |
| `images-module-24/N24.9-rien-enregistre.html` | page de retour de l'encaissement, qui ne montre ni montant ni formule ni fonction (le paiement ne s'enregistre qu'à la notification signée, abonnements.md l. 61) : la consigne de la carte (« le montant de 270,00 € devient le reste dû ») ne la touche pas ; seule N24.9-paiement-en-cours-de-confirmation montre ce montant (questions.md Q41) |
| `images-module-25/N25.2-tableau-de-bord-administrateur.html` | aucune règle ne met les commissions au tableau de bord de l'éditeur : elles se lisent à l'onglet « Commissions » (commission-paiement-en-ligne.md l. 32) ; la ligne conditionnelle du relevé W30 tombe |

## Page retirée (Q41)

- `images-module-05/N5.13-proposer-depuis-le-stock-bas-formule-legere.html` (WBi) : les quantités proposées depuis le stock bas sont dans le forfait (abonnements-formules.md l. 20) : ce refus n'existe plus. Documents qui la nomment :
  - `images-module-05/index.html` l. 1472, 1473, 1474 : ôter le lien et la vignette de la page retirée : fait par le lot WBi en dessinant cette page (WBi-C1)
  - `images-module-1d/LISEZMOI-ECH-W2.md` l. 18 : écrire « (retirée en vague B) » sur chaque ligne qui la nomme ; rien d'autre ne change

## Pages ajoutées, non retenues, contradictions ôtées

| Sorte | Page | Raison |
|---|---|---|
| non retenue | `images-module-22/N22.2-api-et-webhooks-etablissement-webhooks.html` | menu du propriétaire sans « Caisse » en tête de « Ventes », mais page de l'API refusée (api-et-webhooks.md l. 16) : elle ne se redessine dans aucune vague et se retire dans un lot à part (questions.md Q2) |
| ajoutée | `images-module-24/EM24.13-email-nombre-de-factures-proche.html` | e-mail de 80 % d'une société payée à l'année : il comptait les factures du mois ; il compte celles de l'année payée (abonnements-formules.md l. 48 ; abonnements-formules.md l. 41 ; questions.md Q65) (vague - dans recouvrements.tsv) |
| ajoutée | `images-module-24/EM24.14-email-premiere-facture-au-dela.html` | e-mail de la première facture au-delà d'une société payée à l'année : il comptait les factures du mois ; il compte celles de l'année payée (abonnements-formules.md l. 48 ; abonnements-formules.md l. 41 ; questions.md Q65) (vague - dans recouvrements.tsv) |
| ajoutée | `images-module-23/index.html` | index du module 23 : les écrans nouveaux de WBf y prennent leur vignette (commission-paiement-en-ligne.md l. 38) (vague - dans recouvrements.tsv) |
| ajoutée | `images-module-09/N9.6-e-reporting-attente-de-la-cloture.html` | reste de la vague A : « En attente de la clôture », contraire à facture-electronique.md l. 101 (vague - dans recouvrements.tsv) |
| ajoutée | `images-module-09/index.html` | reste de la vague A : sa vignette de N9.6 dit « en attente de la clôture » (facture-electronique.md l. 101) (vague A dans recouvrements.tsv) |
| ajoutée | `site-public/SP3-facture-electronique.html` | citation morte « developpement.md l. 35 » dans la bande (ligne vide ; developpement.md l. 36) (vague A dans recouvrements.tsv) |
| ajoutée | `site-public/SP4-caisse-securisee.html` | citation morte « developpement.md l. 35 » dans la bande (ligne vide ; developpement.md l. 36) (vague - dans recouvrements.tsv) |
| ajoutée | `site-public/SP5-pour-votre-activite.html` | citation morte « developpement.md l. 35 » dans la bande (ligne vide ; developpement.md l. 36) (vague - dans recouvrements.tsv) |
| ajoutée | `site-public/SP7-securite-et-donnees.html` | citation morte « developpement.md l. 35 » dans la bande (ligne vide ; developpement.md l. 36) (vague - dans recouvrements.tsv) |
| ajoutée | `site-public/SP11-demonstration.html` | citation morte « developpement.md l. 35 » dans la bande (ligne vide ; developpement.md l. 36) (vague - dans recouvrements.tsv) |
| ajoutée | `site-public/SP12-etat-du-service.html` | citation morte « developpement.md l. 35 » dans la bande (ligne vide ; developpement.md l. 36) (vague - dans recouvrements.tsv) |
| contradiction ôtée | `images-module-24/N24.1-abonnement-baisse-a-venir.html` | textes à ôter qui sont dans le texte cible : ['41,00 €'] |
| contradiction ôtée | `images-module-24/N24.10-changer-votre-formule-sous-la-complete.html` | textes à ôter qui sont dans le texte cible : ['50,00 €'] |

## Écarts entre le relevé, la carte et les règles du commit a38cd995

Chaque fois, les lots suivent la règle ; la décision est dans `questions.md`.

- **Texte de la bulle (Q38).** Le relevé de W30 donnait « Paiement d'une facture par lien : 0,20 € HT par paiement, en plus des frais de Stripe ». Les lots prennent le texte de `commission-paiement-en-ligne.md` l. 28 : « Chaque paiement réussi par un lien : 0,22 € TTC pour PILIQI, en plus des frais de Stripe. » La porte refuse le texte du relevé.
- **Consignes de la carte corrigées (Q36).** Neuf fonctions, 102,00 € ramenés à 79,00 € (−23,00 €), « Ajouter des fonctions », « Place des fichiers déposés » et « Paiement par lien » vendu comme une fonction sont corrigés avant d'entrer dans les lots (huit fonctions, 82,00 € ramenés à 79,00 €, −3,00 €) ; une consigne encore périmée après correction n'est pas reprise.
- **Pages N24.9 de retour de l'encaissement (Q41).** La carte demandait « le montant de 270,00 € devient le reste dû » sur six pages N24.9 ; quatre ne montrent aucun montant et sortent de la vague.
- **E-mails de l'impayé et de la facture (Q36).** EM24.2 à EM24.7 gardent leur société (Mobile Express, Atelier Morel) avec les montants recalculés de la carte ; EM24.1 porte 320,12 € TTC, la facture de novembre de Mobile Express recalculée.
- **Hôtel des Tilleuls (Q36).** Payée à l'année (805,80 €, plafond compris), elle n'a pas de ligne mensuelle « −3,00 € ».
- **EI Studio Marchal (Q36).** Société des données fixes de la maquette, gardée pour les écrans C02 et C25 ; « Paiement par lien » n'est plus une de ses fonctions.
- **Place des documents (Q40).** 812 Mo devient 819,2 Mo, exactement 80 % de 1 Go.
- **Comptes compris et plafond (Q45).** « 3 comptes et 20 factures compris » devient « 1 compte en plus de celui du propriétaire » ; Mobile Express sans « Devis en ligne » paie 74,00 €, « 5,00 € de moins », et non « 0 € de moins ».
- **Logistique Rivage (Q37).** Forfait propre, commission à 0 €, avec les textes de la règle pour ce prix.
- **Commissions de novembre 2027 (Q39).** Données fixes calculées à 0,22 € TTC retenus par paiement, HT et TVA de chaque taux tirés de la retenue (`commission-paiement-en-ligne.md` l. 22 à l. 24 ; `vague-b-outils/calculs-vague-b.json`).
- **N22.2, page de l'API (Q2).** Son menu du propriétaire n'a pas « Caisse » en tête, mais la page de l'API refusée (`api-et-webhooks.md` l. 16) ne se redessine dans aucune vague.
- **Vérification du tour 1 (`reponses-vague-b-1.md`, Q54 à Q62).** Le prix fictif annoncé fait 258,00 € HT (plafond porté à 84 €, calcul complet) ; l'Hôtel des Tilleuls et l'Atelier Morel ont leurs propres cas et leur place des documents ; chaque versement de Stripe porte la commission de PILIQI retenue, prise sur les frais d'avant (cas VERS-*) ; la fiche de l'éditeur ne montre aucun prix ; chaque citation morte d'une bande a sa citation juste ; trois écrans nouveaux (retrait de « Stockage », retrait de « Votre comptable », fin de « Stockage »).
- **Commission à 0,22 € TTC (W30 lot 1 bis, commit a38cd995).** Les lots suivent les règles a38cd995 : 0,22 € TTC retenus par Stripe sur chaque paiement réussi par un lien, la même somme dans tous les territoires, rien n'est jamais rendu ; la facture du mois tire son HT et sa TVA de ce que Stripe a retenu et dit « Retenu par Stripe », déjà payée. Les écrans du trop retenu (W30-TROP-RETENU, W30-NOTE-A-DEUX) et de la remise d'une hausse du taux (W30-PDF-HAUSSE-TAUX) sont retirés ; l'avoir d'une commission remboursée par l'éditeur chez Stripe a son PDF (W30-PDF-AVOIR-COMMISSION) et son geste à deux opérateurs (W30-AVOIR-A-DEUX), et « À traiter » montre le remboursement (`commission-paiement-en-ligne.md` l. 30 et l. 38 ; questions.md Q73).
- **Citations vivantes mais voisines.** La porte refuse les citations mortes, pas une citation vivante qui vise une ligne voisine de son sujet (par exemple `abonnements-formules.md` l. 49 et l. 57, `charges-et-tva.md` l. 12, 19, 36, 45 et 56 dans la bande de WBj-C3) : elles restent telles quelles dans ce tour.
- **Versements de Stripe hors de la vague B.** Q56 ne vaut que pour la vague B ; une page de la vague C qui montre un des versements VERS-* se corrige en vague C, et doit alors prendre le même cas pour rester d'accord avec la vague B.

## Pages hors des lots qui portent encore une marque de la carte, de W30 ou de W29

Balayage de toute la maquette (`vague-b-outils/scan-vague-b.json`), hors pages `depart-*`, pages des lots, pages sorties et variantes figées. Marques : « formule », « neuf fonctions », « Paiement par lien » à 20 €, « moi-même ici », « ne prend rien », « trois mois offerts », « 3 comptes », « « Stock » », et menu d'un propriétaire sans « Caisse » en tête de « Ventes ».

### Espace du cabinet (« Propriétaire du cabinet ») : vague C, même si `recouvrements.tsv` ne la range pas (Q44) (10)

| Page | Vague dans `recouvrements.tsv` | Ce qui y est |
|---|---|---|
| `images-module-1d/images-module-24-N24.1-abonnement-cabinet-espace-du-cabinet.html` | C | formule : « Abonnement Factures de PILIQI Votre abonnement Formule Étendue · chaque mois · tout de l'Essentielle, plus la  » ; trois_comptes : « 66,00 € HT par mois : l'Étendue, 45,00 € HT, avec 3 comptes et 20 factures compris ; vos options : 3 comptes e » |
| `images-module-1d/images-module-24-N24.1-abonnement-cabinet.html` | C | formule : « Abonnement Factures de PILIQI Votre abonnement Formule Étendue · chaque mois · tout de l'Essentielle, plus la  » ; trois_comptes : « : l'Étendue, 45,00 € HT, avec 1 établissement, 3 comptes et 20 factures compris ; vos options : 1 établissemen » |
| `images-module-1d/images-module-24-R24.1-inviter-sur-piliqi-qui-paie.html` | C | formule : « société ; le lien avec votre cabinet est dans la formule Complète, que PILIQI lui propose d'office. Établissem » |
| `images-module-24/N24.1-abonnement-cabinet-espace-du-cabinet.html` | C (variante) | formule : « Abonnement Factures de PILIQI Votre abonnement Formule Étendue · chaque mois · tout de l'Essentielle, plus la  » ; trois_comptes : « 66,00 € HT par mois : l'Étendue, 45,00 € HT, avec 3 comptes et 20 factures compris ; vos options : 3 comptes e » |
| `images-module-24/N24.1-abonnement-cabinet.html` | C (variante) | formule : « Abonnement Factures de PILIQI Votre abonnement Formule Étendue · chaque mois · tout de l'Essentielle, plus la  » ; trois_comptes : « : l'Étendue, 45,00 € HT, avec 1 établissement, 3 comptes et 20 factures compris ; vos options : 1 établissemen » |
| `images-module-24/N24.1-retrait-invitation-envoyee-cabinet-confirmation-apres.html` | C | formule : « société ; le lien avec votre cabinet est dans la formule Complète, que PILIQI lui propose d'office. Garage Dub » |
| `images-module-24/N24.1-retrait-invitation-envoyee-cabinet-confirmation.html` | C | formule : « société ; le lien avec votre cabinet est dans la formule Complète, que PILIQI lui propose d'office. SARL Boula » |
| `images-module-24/N24.14-dossiers-invitation-en-attente.html` | C | formule : « société ; le lien avec votre cabinet est dans la formule Complète, que PILIQI lui propose d'office. SARL Boula » |
| `images-module-24/R24.1-dossiers-invitations-envoyees-qui-paie.html` | C | formule : « société ; le lien avec votre cabinet est dans la formule Complète, que PILIQI lui propose d'office. SARL Boula » |
| `images-module-24/R24.1-inviter-sur-piliqi-qui-paie.html` | C (variante) | formule : « société ; le lien avec votre cabinet est dans la formule Complète, que PILIQI lui propose d'office. Établissem » |

### Faux positif : « 3 comptes » y compte les comptes d'un établissement ou d'une société, pas les comptes compris du forfait (29)

| Page | Vague dans `recouvrements.tsv` | Ce qui y est |
|---|---|---|
| `images-module-1/A-etablissements.html` | - | trois_comptes : « d'activité 47.27H NAF 2025 Revente d'articles 3 comptes Sirene vérifié Gérer Changer de SIRET Fermer l'établis » |
| `images-module-1/B-autorisations-observateur.html` | A | trois_comptes : « même quand son rôle change. Lyon · Les Halles · 3 comptes / Créer un compte N CF C. Ferrand vous Propriétaire  » |
| `images-module-1/B-autorisations-vendeur.html` | A | trois_comptes : « même quand son rôle change. Lyon · Les Halles · 3 comptes / Créer un compte N CF C. Ferrand vous Propriétaire  » |
| `images-module-1/B-equipe.html` | A | trois_comptes : « même quand son rôle change. Lyon · Les Halles · 3 comptes / Créer un compte N CF C. Ferrand vous Propriétaire  » |
| `images-module-1/N1-creer-compte-dans-etablissement-role-identifiant.html` | A | trois_comptes : « même quand son rôle change. Lyon · Les Halles · 3 comptes / Créer un compte N CF C. Ferrand vous Propriétaire  » |
| `images-module-1/N1-nommer-responsable-vendeur-ou-observateur-confir-apres.html` | A | trois_comptes : « même quand son rôle change. Lyon · Les Halles · 3 comptes / Créer un compte N CF C. Ferrand vous Propriétaire  » |
| `images-module-1/N1-nommer-responsable-vendeur-ou-observateur-confir.html` | A | trois_comptes : « même quand son rôle change. Lyon · Les Halles · 3 comptes / Créer un compte N CF C. Ferrand vous Propriétaire  » |
| `images-module-1/N1-retirer-compte-societe-confirmation-apres.html` | A | trois_comptes : « même quand son rôle change. Lyon · Les Halles · 3 comptes / Créer un compte N CF C. Ferrand vous Propriétaire  » |
| `images-module-1/N1-retirer-compte-societe-confirmation.html` | A | trois_comptes : « même quand son rôle change. Lyon · Les Halles · 3 comptes / Créer un compte N CF C. Ferrand vous Propriétaire  » |
| `images-module-1/N1-suspendre-compte-etablissement-confirmation-apres.html` | A | trois_comptes : « même quand son rôle change. Lyon · Les Halles · 3 comptes / Créer un compte N CF C. Ferrand vous Propriétaire  » |
| `images-module-1/N1-suspendre-compte-etablissement-confirmation.html` | A | trois_comptes : « même quand son rôle change. Lyon · Les Halles · 3 comptes / Créer un compte N CF C. Ferrand vous Propriétaire  » |
| `images-module-1b/N1.1-liste-etablissements-apres-changement-etablissem.html` | - | trois_comptes : « d'activité 47.27H NAF 2025 Revente d'articles 3 comptes Sirene vérifié Gérer Changer de SIRET Indiquer comme p » |
| `images-module-1b/N1.2-etablissements-changer-de-siret.html` | - | trois_comptes : « d'activité 47.27H NAF 2025 Revente d'articles 3 comptes Sirene vérifié Gérer Changer de SIRET Fermer l'établis » |
| `images-module-1b/N1.2-liste-etablissements-apres-changement-siret-lyon.html` | - | trois_comptes : « d'activité 47.27H NAF 2025 Revente d'articles 3 comptes Sirene vérifié Gérer Changer de SIRET Fermer l'établis » |
| `images-module-1b/N1.3-equipe-etablissement-apres-redonner-acces-vidal.html` | A | trois_comptes : « même quand son rôle change. Lyon · Les Halles · 3 comptes / Créer un compte N CF C. Ferrand vous Propriétaire  » |
| `images-module-1b/N1.3-equipe-redonner-l-acces.html` | A | trois_comptes : « même quand son rôle change. Lyon · Les Halles · 3 comptes / Créer un compte N CF C. Ferrand vous Propriétaire  » |
| `images-module-1d/images-module-1-A-etablissements.html` | - | trois_comptes : « d'activité 47.27H NAF 2025 Revente d'articles 3 comptes Sirene vérifié Gérer Changer de SIRET Fermer l'établis » |
| `images-module-1d/images-module-24-E24.5-fermer-un-etablissement-fenetre.html` | - | trois_comptes : « d'activité 47.27H NAF 2025 Revente d'articles 3 comptes Sirene vérifié Gérer Changer de SIRET Fermer l'établis » |
| `images-module-1d/images-module-24-E24.5-rouvrir-un-etablissement-fenetre.html` | - | trois_comptes : « d'activité 47.27H NAF 2025 Revente d'articles 3 comptes Sirene vérifié Gérer Changer de SIRET Fermer l'établis » |
| `images-module-1d/images-module-25-E25.7-etablissements-suspendu-par-l-editeur.html` | - | trois_comptes : « d'activité 47.27H NAF 2025 Revente d'articles 3 comptes Sirene vérifié Compté ce mois : 31 jours Gérer Changer » |
| `images-module-21/N21.1-comptes-lebrun-mobile-vu-n-lebrun.html` | - | trois_comptes : « Liaison et partage Comptes SAS Lebrun Mobile · 3 comptes Créer un administrateur N Rôle Tous Propriétaire Resp » |
| `images-module-24/E24.5-fermer-un-etablissement-fenetre.html` | - | trois_comptes : « d'activité 47.27H NAF 2025 Revente d'articles 3 comptes Sirene vérifié Gérer Changer de SIRET Fermer l'établis » |
| `images-module-24/E24.5-rouvrir-un-etablissement-fenetre.html` | - | trois_comptes : « d'activité 47.27H NAF 2025 Revente d'articles 3 comptes Sirene vérifié Gérer Changer de SIRET Fermer l'établis » |
| `images-module-24/N24.5-liste-etablissements-maison-ferrand-apres-fermet.html` | - | trois_comptes : « d'activité 47.27H NAF 2025 Revente d'articles 3 comptes Sirene vérifié Gérer Changer de SIRET Fermer l'établis » |
| `images-module-24/N24.5-liste-etablissements-maison-ferrand-apres-reouve.html` | - | trois_comptes : « d'activité 47.27H NAF 2025 Revente d'articles 3 comptes Sirene vérifié Gérer Changer de SIRET Fermer l'établis » |
| `images-module-24/N24.5-liste-etablissements-maison-ferrand-avec-nouvel-2.html` | - | trois_comptes : « d'activité 47.27H NAF 2025 Revente d'articles 3 comptes Sirene vérifié Gérer Changer de SIRET Fermer l'établis » |
| `images-module-25/E25.7-etablissements-suspendu-par-l-editeur.html` | - | trois_comptes : « d'activité 47.27H NAF 2025 Revente d'articles 3 comptes Sirene vérifié Compté ce mois : 31 jours Gérer Changer » |
| `images-module-2c/PR1-postes-reconnus-bulle.html` | A | trois_comptes : « dans son profil les postes qui le concernent. 3 comptes de l'établissement ont encore leur identifiant pour mo » |
| `images-module-2c/PR1-postes-reconnus-proprietaire.html` | A | trois_comptes : « dans son profil les postes qui le concernent. 3 comptes de l'établissement ont encore leur identifiant pour mo » |

### Faux positif : « formule » y désigne une formule à prix unique ou une formule de tableur, pas une formule d'abonnement (3)

| Page | Vague dans `recouvrements.tsv` | Ce qui y est |
|---|---|---|
| `images-module-08/index.html` | - | formule : « produit » d'un établissement « Hébergement » : une formule à prix unique (chambre 100,00 € et petit-déjeuner 2 » |
| `images-module-11/N11.5-fenetre-telecharger-balance-pdf-csv-xlsx.html` | - | formule : « XLSX Un tableur : un texte qui commencerait comme une formule est précédé d'une apostrophe. Le fichier reprend » |
| `images-module-11/N11.7-fichier-liste-operations-banque-societe-telechar.html` | - | formule : « Compte 4711 Un texte qui commencerait comme une formule est précédé d'une apostrophe. Cet export s'inscrit au  » |

### Page de l'API refusée (`api-et-webhooks.md` l. 16) : ne se redessine dans aucune vague (Q2) (1)

| Page | Vague dans `recouvrements.tsv` | Ce qui y est |
|---|---|---|
| `images-module-22/N22.2-api-et-webhooks-etablissement-webhooks.html` | - | menu du propriétaire sans « Caisse » en tête de « Ventes » |

### Page qu'un autre lot retire (`pages-retirees.tsv` : W28 pour PR6, W30 lot 2 pour les six fenêtres N24.1 de Cabinet Exemple) : le retrait l'emporte, elle ne se redessine pas (Q6) (7)

| Page | Vague dans `recouvrements.tsv` | Ce qui y est |
|---|---|---|
| `images-module-24/N24.1-fenetre-changer-votre-formule-vos-options-cabine-apres.html` | - | formule : « Règles fiscales 2027.4 Veille et mises à jour Votre formule et vos options sont changées Vos 60 factures par m » ; trois_comptes : « : l'Étendue, 45,00 € HT, avec 1 établissement, 3 comptes et 20 factures compris ; vos options : 1 établissemen » |
| `images-module-24/N24.1-fenetre-changer-votre-formule-vos-options-cabine.html` | - | formule : « Abonnement Factures de PILIQI Votre abonnement Formule Étendue · chaque mois · tout de l'Essentielle, plus la  » ; trois_comptes : « : l'Étendue, 45,00 € HT, avec 1 établissement, 3 comptes et 20 factures compris ; vos options : 1 établissemen » |
| `images-module-24/N24.1-fenetre-passer-annee-cabinet-exemple-apres.html` | - | formule : « Décembre reste payé au mois. Votre abonnement Formule Étendue · chaque mois · tout de l'Essentielle, plus la T » ; trois_comptes : « : l'Étendue, 45,00 € HT, avec 1 établissement, 3 comptes et 20 factures compris ; vos options : 1 établissemen » |
| `images-module-24/N24.1-fenetre-passer-annee-cabinet-exemple.html` | - | formule : « Abonnement Factures de PILIQI Votre abonnement Formule Étendue · chaque mois · tout de l'Essentielle, plus la  » ; trois_comptes : « : l'Étendue, 45,00 € HT, avec 1 établissement, 3 comptes et 20 factures compris ; vos options : 1 établissemen » |
| `images-module-24/N24.1-fenetre-resilier-abonnement-cabinet-exemple-apres.html` | - | formule : « facture arrivera le 01/01/2028. Votre abonnement Formule Étendue · chaque mois · tout de l'Essentielle, plus l » ; trois_comptes : « : l'Étendue, 45,00 € HT, avec 1 établissement, 3 comptes et 20 factures compris ; vos options : 1 établissemen » |
| `images-module-24/N24.1-fenetre-resilier-abonnement-cabinet-exemple.html` | - | formule : « Abonnement Factures de PILIQI Votre abonnement Formule Étendue · chaque mois · tout de l'Essentielle, plus la  » ; trois_comptes : « : l'Étendue, 45,00 € HT, avec 1 établissement, 3 comptes et 20 factures compris ; vos options : 1 établissemen » |
| `images-remises-p1-p2/PR6-postes-reconnus-etablissement-cabinet.html` | - | menu du propriétaire sans « Caisse » en tête de « Ventes » |

### Vague C (cabinet ou expert-comptable déclaré) : se dessine une seule fois, en vague C, avec ses changements de la vague B (Q44) (9)

| Page | Vague dans `recouvrements.tsv` | Ce qui y est |
|---|---|---|
| `images-module-13/N13.5-invitation-du-cabinet.html` | C | formule : « Déjà inscrit ? Se connecter 1 Votre compte et votre formule 2 Votre abonnement commence Étape 1 sur 2 Votre co » ; trois_comptes : « et signature en ligne. Étendue 45 € HT 3 comptes compris. Ajoute la TVA en temps réel, les charges, les chiffr » |
| `images-module-1d/REF-13-menu-proprietaire-panneau-du-cabinet.html` | C | moimeme : « Ventes », parce que Claire D. a coché « Je vends moi-même ici » dans cet établissement ; du groupe « Achats », » |
| `images-module-1d/images-module-09-exemples-X9.4-facture-recue-honoraires.html` | C | menu du propriétaire sans « Caisse » en tête de « Ventes » |
| `images-module-1d/images-module-24-E24.9-conditions-generales-abonnement.html` | C | formule : « de l'article 28, § 3, du RGPD] . L'abonnement 1. Les formules et leur prix. Votre société choisit l'une des qu » |
| `images-module-24/N24.9-apercu-pdf-version-conditions-generales.html` | C | formule : « de l'article 28, § 3, du RGPD] . L'abonnement 1. Les formules et leur prix. Votre société choisit l'une des qu » |
| `images-module-26/N26.1-panneau-etablissement-cabinet-ou-il-facture-ses.html` | C | menu du propriétaire sans « Caisse » en tête de « Ventes » |
| `images-module-2b/N24.9-apercu-pdf-conditions-generales-version-03-12-20.html` | C | formule : « et les administrateurs. Le prix de la formule Complète passe à 84,00 € HT par mois le 01/04/2028 ; vos options » |
| `images-module-2b/N24.9-apercu-pdf-version-acceptee-conditions-generales.html` | C | formule : « et les administrateurs. Le prix de la formule Complète passe à 84,00 € HT par mois le 01/04/2028 ; vos options » |
| `site-public/SP8-abonnements.html` | C | formule : « Il vous en faut plus ? Cochez vos options sous les formules : des établissements, des comptes, des factures. C » ; trois_comptes : « Sans paiement de vos factures par un lien 3 comptes compris Étendue 45 € HT par mois pour votre société Votre  » |

### Variante d'une page de vague C : suit sa page vivante, en vague C (Q44) (1)

| Page | Vague dans `recouvrements.tsv` | Ce qui y est |
|---|---|---|
| `images-module-09-exemples/X9.4-facture-recue-honoraires.html` | C (variante) | menu du propriétaire sans « Caisse » en tête de « Ventes » |

### Variante de la vague A, figée par elle (texte visible différent de sa page vivante) : ne se touche pas (27)

| Page | Vague dans `recouvrements.tsv` | Ce qui y est |
|---|---|---|
| `images-module-1/A-creation-bulle.html` | A (variante) | moimeme : « 2 Activités Ce qu'il fait 3 Votre vente Je vends moi-même ici 4 Récapitulatif Vérifier et créer Étape 1 sur 4  » |
| `images-module-1/A-creation-etape-1.html` | A (variante) | moimeme : « 2 Activités Ce qu'il fait 3 Votre vente Je vends moi-même ici 4 Récapitulatif Vérifier et créer Étape 1 sur 4  » |
| `images-module-1/A-creation-etape-4.html` | A (variante) | moimeme : « Revente d'articles Votre vente Modifier Je vends moi-même ici : cochée Numéros FAC- CAV -2027-000001 TK- CAV - » |
| `images-module-1/A-creation-guyane.html` | A (variante) | moimeme : « 2 Activités Ce qu'il fait 3 Votre vente Je vends moi-même ici 4 Récapitulatif Vérifier et créer Étape 1 sur 4  » |
| `images-module-1/A-creation.html` | A (variante) | moimeme : « 2 Activités Ce qu'il fait 3 Votre vente Je vends moi-même ici 4 Récapitulatif Vérifier et créer Étape 2 sur 4  » |
| `images-module-1/A-modification-decocher-occasion.html` | A (variante) | moimeme : « Enregistrer les activités Votre vente Je vends moi-même ici i Elle se coche et se décoche dans « Équipe de l'é » |
| `images-module-1/A-modification-decocher-revente.html` | A (variante) | moimeme : « Enregistrer les activités Votre vente Je vends moi-même ici i Elle se coche et se décoche dans « Équipe de l'é » |
| `images-module-1/A-modification.html` | A (variante) | moimeme : « Enregistrer les activités Votre vente Je vends moi-même ici i Elle se coche et se décoche dans « Équipe de l'é » |
| `images-module-1/C3-refus-activite-utilisee.html` | A (variante) | moimeme : « Enregistrer les activités Votre vente Je vends moi-même ici i Elle se coche et se décoche dans « Équipe de l'é » |
| `images-module-1/C4-refus-occasion-sans-revente.html` | A (variante) | moimeme : « 2 Activités Ce qu'il fait 3 Votre vente Je vends moi-même ici 4 Récapitulatif Vérifier et créer Étape 2 sur 4  » |
| `images-module-12/E12.6-limites-occasion.html` | A (variante) | moimeme : « 2 Activités Ce qu'il fait 3 Votre vente Je vends moi-même ici 4 Récapitulatif Vérifier et créer Étape 2 sur 4  » |
| `images-module-2/T1-transmission-proposition.html` | A (variante) | moimeme : « se connecte plus qu'avec lui. Chaque « Je vends moi-même ici » se décoche : vous la cochez vous-même là où vou » |
| `images-module-2/T2-transmission-refus.html` | A (variante) | moimeme : « se connecte plus qu'avec lui. Chaque « Je vends moi-même ici » se décoche : vous la cochez vous-même là où vou » |
| `images-module-2/T3-transmission-acceptee.html` | A (variante) | moimeme : « faire en tant que propriétaire Cochez « Je vends moi-même ici » Dans chaque établissement où vous vendez : ell » |
| `images-module-2/T5-transmission-adresse-changee.html` | A (variante) | moimeme : « se connecte plus qu'avec lui. Chaque « Je vends moi-même ici » se décoche : vous la cochez vous-même là où vou » |
| `images-module-2/T5-transmission-adresse-prise.html` | A (variante) | moimeme : « se connecte plus qu'avec lui. Chaque « Je vends moi-même ici » se décoche : vous la cochez vous-même là où vou » |
| `images-module-2/T5-transmission-mot-de-passe.html` | A (variante) | moimeme : « se connecte plus qu'avec lui. Chaque « Je vends moi-même ici » se décoche : vous la cochez vous-même là où vou » |
| `images-module-2/T6-transmission-mot-de-passe-identifiant.html` | A (variante) | moimeme : « se connecte plus qu'avec lui. Chaque « Je vends moi-même ici » se décoche : vous la cochez vous-même là où vou » |
| `images-module-2/T7-transmission-caisse-ouverte.html` | A (variante) | moimeme : « se connecte plus qu'avec lui. Chaque « Je vends moi-même ici » se décoche : vous la cochez vous-même là où vou » |
| `images-module-23/E23.9-a-faire-etablissement-proprietaire.html` | A (variante) | menu du propriétaire sans « Caisse » en tête de « Ventes » |
| `images-module-24/E24.5-creation-derniere-etape-avant-la-validation.html` | A (variante) | moimeme : « Revente d'articles Votre vente Modifier Je vends moi-même ici : cochée Numéros FAC- CAV -2027-000001 TK- CAV - » |
| `images-remises-p1-p2/A-creation-bulle.html` | A (variante) | moimeme : « reçus, rendus ou gardés. Votre vente Je vends moi-même ici Cochée, elle vous donne ici les autorisations de ve » |
| `images-remises-p1-p2/A-creation-etape-1.html` | A (variante) | moimeme : « reçus, rendus ou gardés. Votre vente Je vends moi-même ici Cochée, elle vous donne ici les autorisations de ve » |
| `images-remises-p1-p2/A-creation-etape-4.html` | A (variante) | moimeme : « reçus, rendus ou gardés. Votre vente Je vends moi-même ici Cochée, elle vous donne ici les autorisations de ve » |
| `images-remises-p1-p2/A-creation.html` | A (variante) | moimeme : « reçus, rendus ou gardés. Votre vente Je vends moi-même ici Cochée, elle vous donne ici les autorisations de ve » |
| `images-remises-p1-p2/B-autorisations-vendeur-occasion.html` | A (variante) | menu du propriétaire sans « Caisse » en tête de « Ventes » |
| `images-remises-p1-p2/C4-refus-occasion-sans-revente.html` | A (variante) | moimeme : « reçus, rendus ou gardés. Votre vente Je vends moi-même ici Cochée, elle vous donne ici les autorisations de ve » |

Pages « à relire » : 0.

## Écrans de la carte et de W30 qui ne se dessinent pas (Q43)

| Écran | Raison |
|---|---|
| C10b | « Paiement par lien » est dans le forfait (abonnements-formules.md l. 20 et l. 26) : aucune facture n'est sans lui |
| C19 | la caisse est dans le forfait (abonnements-formules.md l. 20) : aucune caisse ne se propose avec un prix |
| C23 (« Stock ») | la case « Stock » n'existe plus : le stock est dans le forfait (abonnements-formules.md l. 20) ; dans la vague B, l'identifiant C23 nomme un autre écran, le dépôt refusé place pleine (renvoi écrit dans ecrans-nouveaux.tsv, questions.md Q59) |
| C24 (« Stock ») | même raison ; dans la vague B, l'identifiant C24 nomme l'« À faire » de la place à 80 % (renvoi écrit dans ecrans-nouveaux.tsv, questions.md Q59) |
| M2 | aucune règle ne demande un détail des commissions dans l'espace de la société : la facture du mois en donne une ligne par paiement (commission-paiement-en-ligne.md l. 23) |
| M3 | la facture des commissions est déjà payée, retenue par Stripe (commission-paiement-en-ligne.md l. 23) : jamais impayée |
| M4 | aucune règle ne demande un écran d'acceptation des conditions pour la commission hors la case de la connexion (commission-paiement-en-ligne.md l. 28) et l'annonce d'un prix (l. 27, pages N24.8 et EM24.11 corrigées) |
| M5 | la fenêtre et l'e-mail du lien ne montrent jamais la commission (commission-paiement-en-ligne.md l. 28) |
| M6 | la commission reste due sur un paiement remboursé ou contesté, sans avoir (commission-paiement-en-ligne.md l. 26), et rien n'est jamais rendu (l. 24) ; seul l'avoir d'une commission que l'éditeur rembourse lui-même chez Stripe se dessine (W30-PDF-AVOIR-COMMISSION, W30-AVOIR-A-DEUX ; l. 30) ; aucune page d'un établissement ne la montre hors « Paiement en ligne » |
| M7 | aucune règle ne fait un écran du refus de Stripe de retenir la commission ; un prix de 0 € qui prend fin s'annonce comme toute hausse (commission-paiement-en-ligne.md l. 27) |
| M17 (export) | aucune règle ne demande d'export de l'onglet « Commissions » (commission-paiement-en-ligne.md l. 32) ; les totaux et la recherche sont dans W30-COMMISSIONS-TOTAUX |
| M20 | un nouveau prix de la commission s'annonce comme tout changement de prix (commission-paiement-en-ligne.md l. 27) : pages N24.8, EM24.11 et E24.9 corrigées |
| C14, C16 | vague C : vus par la société invitée sur la page de l'invitation du cabinet (C14) et par le cabinet (C16) |
| page « Abonnement » du cabinet, phrase de la place de l'invitation | vague C (cabinet) : la phrase « Les documents que [Cabinet] déposera chez vous compteront dans la place de vos documents ; ses dépôts ne sont jamais refusés. » (place-des-documents.md l. 22) va sur la page de l'invitation elle-même, images-module-13/N13.5-invitation-du-cabinet.html, écran C14, où la personne choisit ses fonctions (cabinets.md l. 52) ; jamais sur « Votre abonnement commence » (WBb-C20, WBb-C21) (questions.md Q71) |

## Écrans nouveaux sans lien dans `lots/WB-liens.json`

Ils s'ouvrent par un état, une adresse ou un autre écran nouveau : leur lien s'écrit dans la maquette cliquable après le dessin, quand la page qui les ouvre existe.

| Lot | Écran | Raison |
|---|---|---|
| WBa | C18 | page de départ décrite sans fichier (C28 (fenêtre « Ajouter « Votre comptable » », confirmée)) : l'écran s'ouvre par une adresse ou un état, relié après le dessin |
| WBb | C03 | page de départ décrite sans fichier (C01, clic sur « TVA en temps réel ») : l'écran s'ouvre par une adresse ou un état, relié après le dessin |
| WBb | C04 | page de départ décrite sans fichier (C01) : l'écran s'ouvre par une adresse ou un état, relié après le dessin |
| WBb | C28 | page de départ décrite sans fichier (C08 ou C15, « Ajouter cette fonction ») : l'écran s'ouvre par une adresse ou un état, relié après le dessin |
| WBb | C15 | page de départ décrite sans fichier (« Cabinet comptable » de l'espace de la société (adresse ouverte sans la fonction)) : l'écran s'ouvre par une adresse ou un état, relié après le dessin |
| WBb | C15b | page de départ décrite sans fichier (« À faire » de l'espace de la société) : l'écran s'ouvre par une adresse ou un état, relié après le dessin |
| WBc | W30-PDF-COMPLEMENTAIRE | page de départ décrite sans fichier (W30-PDF-COMMISSIONS) : l'écran s'ouvre par une adresse ou un état, relié après le dessin |
| WBd | EM-C1 | page de départ décrite sans fichier (tâche de l'alerte (place utilisée × 10 ≥ place comprise × 8)) : l'écran s'ouvre par une adresse ou un état, relié après le dessin |
| WBd | EM-C2 | page de départ décrite sans fichier (premier envoi refusé faute de place) : l'écran s'ouvre par une adresse ou un état, relié après le dessin |
| WBf | W30-PEL-SANS-TVA | page de départ décrite sans fichier (menu de l'établissement Cayenne · Centre, « Paiement en ligne ») : l'écran s'ouvre par une adresse ou un état, relié après le dessin |
| WBf | W30-PEL-ZERO | page de départ décrite sans fichier (menu d'un établissement de SAS Logistique Rivage, « Paiement en ligne ») : l'écran s'ouvre par une adresse ou un état, relié après le dessin |
| WBf | W30-CASE-COCHEE | page de départ images-module-1d/images-module-23-N23.6-fenetre-brancher-le-compte.html hors de la maquette cliquable (retirée de sa partie dans le moteur) : l'écran est un état de cette fenêtre, sans bouton qui l'ouvre |
| WBh | W30-COMMISSIONS-LISTE | page de départ décrite sans fichier (W30-COMMISSIONS-TOTAUX, un mois) : l'écran s'ouvre par une adresse ou un état, relié après le dessin |
| WBh | W30-COMMISSIONS-REFUS | page de départ décrite sans fichier (W30-COMMISSIONS-TOTAUX) : l'écran s'ouvre par une adresse ou un état, relié après le dessin |
| WBi | C08 | page de départ décrite sans fichier (adresse de « Charges » ouverte sans la fonction) : l'écran s'ouvre par une adresse ou un état, relié après le dessin |
| WBi | C08b | page de départ décrite sans fichier (adresse de « Comptabilité » ouverte sans la fonction) : l'écran s'ouvre par une adresse ou un état, relié après le dessin |
| WBi | C11b | page de départ décrite sans fichier (tableau de bord d'un établissement) : l'écran s'ouvre par une adresse ou un état, relié après le dessin |
| WBi | C24 | page de départ décrite sans fichier (« À faire » de l'espace de la société) : l'écran s'ouvre par une adresse ou un état, relié après le dessin |
| WBi | W30-PLACE-COMPTABLE | page de départ décrite sans fichier (« À faire » et cloche de l'espace de la société) : l'écran s'ouvre par une adresse ou un état, relié après le dessin |
| WBi | W30-FIN-STOCKAGE | page de départ décrite sans fichier (« À faire » et cloche de l'espace de la société, le 01/01/2028) : l'écran s'ouvre par une adresse ou un état, relié après le dessin |

## Citations mortes laissées à la vague C

SP6 (page publique des cabinets) et SP8 (page publique des abonnements, avec la bulle de « Paiement par lien ») citent dans leur bande « developpement.md l. 35 », ligne vide au commit a38cd995 (la règle est à la l. 36) ; elles sont de vague C (W28, cabinets) et se corrigent là, avec leurs changements de la vague B (Q44).

