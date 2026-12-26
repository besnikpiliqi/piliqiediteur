# Passage à la carte : consignes de dessin

Rien ne se dessine maintenant : ces consignes servent au lot de dessin qui suivra l'accord de l'éditeur sur les règles (`propositions-regles.json`) et les questions (`questions.md`). La caisse reste dans le forfait (décision de l'éditeur, commit e1a783f2) : aucune page ne montre d'option, de prix, de case, de compteur ni de ligne de facture pour la caisse ; les mots du relevé qui suivaient l'étude W27 (caisse en option) sont retirés.

Chaque lot compte de 10 à 25 pages. Les chemins sont relatifs à `/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/` ; chaque page part de son fichier, gardé tel quel hors ce qui change. Une page nouvelle (« C… ») se dessine à côté de sa page de départ, dans le même dossier, avec un nom qui dit ce qu'elle montre.

Relevé : 232 écrans lus ; 116 à modifier, tous dans un lot ; 9 ajoutés aux lots pour aligner leurs montants ; 27 attendent la page dédiée de l'abonnement du cabinet ; 83 restent sans changement, dont 3 que le relevé ne changeait que pour la caisse en option.

## Ce qui vaut pour toutes les pages

- Plus aucune formule : « Forfait » (13 € HT par mois : 1 établissement, 1 compte en plus du propriétaire, 20 factures par mois, 1 Go de place pour les fichiers déposés) et les neuf fonctions : « TVA en temps réel » 8 €, « Charges » 8 €, « Chiffres clés » 5 €, « Trésorerie » 5 €, « Stockage » 5 €, « Devis en ligne » 8 €, « Comptabilité » 15 €, « Votre comptable » 15 €, « Paiement par lien » 20 €, HT par mois ; forfait et fonctions jamais plus de 79 € HT par mois.
- « Stock et fidélité » et « Stock » n'existent plus : le stock, les commandes aux fournisseurs, les quantités proposées depuis le stock bas, l'inventaire, la casse et la remise de fidélité sont dans le forfait ; « Stockage » est la place sans limite des fichiers déposés.
- Dans le forfait, sans option ni prix à part : la caisse de chaque établissement (une par établissement, et une caisse personnelle pour chaque vendeur), la caisse sécurisée, le stock et la remise de fidélité.
- Options, hors du plafond : établissement en plus 20 €, compte en plus 5 €, factures en plus par 10 de 30 à 480 (0,20 € chacune), au-delà 0,30 € la facture, plus de 500 factures par mois sur devis.
- Le bouton s'appelle « Changer vos fonctions et vos options » ; le total payé est « l'abonnement du mois » ; « Retrait à venir » remplace « Baisse à venir ».
- Refus d'une fonction : « [Fonction] n'est pas dans votre abonnement. », avec « Ajouter cette fonction » pour le propriétaire seul ; autorisations grisées « Hors de votre abonnement ».
- Facture de PILIQI : forfait, une ligne par fonction, « Plafond de 79 € HT par mois » en négatif, seulement quand un jour compté dépasse 79 €, puis les options ; chaque ligne = prix × jours comptés ÷ jours du mois, arrondie une fois ; la TVA par taux, sur le total de chaque taux ; le forfait, les fonctions, le plafond, les comptes et les factures au taux du siège, chaque établissement en plus au taux de son territoire.
- Aucun écran d'un établissement ne montre de prix ; aucune page ne nomme un autre établissement à qui ne voit pas toute la société.
- Un cabinet ne voit jamais « Votre comptable » pour lui-même ; la page publique renvoie les cabinets à leur page dédiée (SP6).
- Les annotations et les index de partie qui citent une formule se réécrivent avec la fonction, sans toucher à l'image : « Paiement par lien » pour E6.11, « Comptabilité » pour N11.14 et N11.15, le forfait pour E5.9 et E5.4, pour N7.15 et E7.9 le guichet unique dans le forfait et la page « TVA » avec « TVA en temps réel », « Votre comptable » cochée d'office pour N24.11 ; liste dans la section « Annotations et index à réécrire ».
- Chaque montant ci-dessous a été calculé par `travail-propositions/calcul_carte.py` (sortie : `travail-propositions/calculs.json`) ; un montant nouveau se calcule avec le même script, jamais à la main.

## Données fixes

Les sociétés fictives de la maquette gardent leurs noms, SIREN, établissements, comptes et dates. Chacune garde ce qu'elle faisait : une société de la Complète prend les neuf fonctions, une société de l'Étendue prend « Devis en ligne », « TVA en temps réel », « Charges », « Chiffres clés » et « Trésorerie ». Comme le forfait ne comprend qu'un compte en plus du propriétaire, ses autres comptes se paient.

| Société | Ce qu'elle a | Montants (calculés) |
|---|---|---|
| SAS Mobile Express | Les neuf fonctions ; siège PAR ; établissements en plus MTR, VIN, SDE (La Réunion, 8,5 %), CAY (Guyane, hors TVA), CRS fermé le 30/11/2027 ; 13 comptes (12 en plus) ; 200 factures (180 en plus) | Décembre 2027 prévu : 255,00 € HT, TVA 44,70 €, 299,70 € TTC ; novembre 000012 : 271,20 € HT, TVA 48,92 €, 320,12 € TTC ; octobre 000010 : 255,00 € HT, TVA 51,00 €, 306,00 € TTC ; reste dû 282,00 € TTC ; juin à septembre : 235,00 € HT, TVA 47,00 €, 282,00 € TTC par mois ; à l'année : 2 601,00 € HT, TVA 455,94 €, 3 056,94 € TTC |
| SAS Atelier Morel | Les neuf fonctions ; 1 établissement (Grands Champs, ATM) ; 4 comptes (3 en plus) ; suspendue pour impayé le 14/11/2027 | Septembre et octobre : 94,00 € HT, TVA 18,80 €, 112,80 € TTC chacune ; novembre (13 jours) : 40,73 € HT, TVA 8,15 €, 48,88 € TTC ; 274,48 € TTC restent dus |
| SAS Brasserie du Quai | Les neuf fonctions ; 2 établissements (1 en plus) ; 3 comptes (2 en plus) ; validée le 06/12/2027 | Par mois : 109,00 € HT, TVA 21,80 €, 130,80 € TTC ; 1re facture : 91,42 € HT, TVA 18,28 €, 109,70 € TTC |
| SARL Boulangerie des Quais | « Devis en ligne », « TVA en temps réel », « Charges », « Chiffres clés », « Trésorerie » ; Lyon 2e (compris) et Villeurbanne ; 1 compte en plus du propriétaire (compris) ; sans « Stockage », place 812 Mo sur 1 Go | Sans « Votre comptable » : 67,00 € HT, TVA 13,40 €, 80,40 € TTC par mois ; avec : 82,00 € HT, TVA 16,40 €, 98,40 € TTC ; « Votre comptable » ajoutée le 16/12 : décembre 74,74 € HT, TVA 14,95 €, 89,69 € TTC |
| EI Studio Marchal | Déclaration contrôlée ; « Charges », « Comptabilité », « Votre comptable », « Paiement par lien » ; « TVA en temps réel » et « Trésorerie » ajoutées le 16/11/2027 | Novembre : lignes 77,50 €, plafond −2,50 €, 75,00 € HT, TVA 15,00 €, 90,00 € TTC ; décembre : 79,00 € HT, TVA 15,80 €, 94,80 € TTC (plafond atteint) |
| EI Atelier Lemoine | Régime micro ; forfait seul ; « Comptabilité » grisée ; place 37 Mo sur 1 Go | 13,00 € HT, TVA 2,60 €, 15,60 € TTC par mois |
| SARL Hôtel des Tilleuls | Les neuf fonctions, à l'année depuis le 06/02/2027 ; 1 compte en plus du propriétaire (compris) ; 50 factures par mois (30 en plus) depuis le 03/12/2027 | Année : 805,80 € HT, TVA 161,16 €, 966,96 € TTC ; hausse : 10,90 € HT, TVA 2,18 €, 13,08 € TTC ; douze mois après la hausse : 867,00 € HT |
| SAS Logistique Rivage | Forfait propre écrit le 03/12/2027 (devis n° 2027-0412), en vigueur au 01/01/2028 : « Devis en ligne », « TVA en temps réel », « Charges », « Chiffres clés », « Trésorerie », 190,00 € HT par mois, plafond du devis 230,00 € HT (montant fictif de l'exemple), 800 factures, 0,25 € HT la facture au-delà, 1 établissement et 3 comptes compris ; 6 établissements (5 en plus), 9 comptes (6 en plus) | 320,00 € HT, TVA 64,00 €, 384,00 € TTC par mois, inchangé |
| SARL Troc Multimédia | Les neuf fonctions (elle avait la Complète) ; 1 établissement ; 4 comptes en plus du propriétaire (la Complète en comprenait 3, elle en payait 1 en plus ; à la carte, 3 en plus) ; partie le 15/11/2027 | Facture du 01 au 15/11/2027 : 47,00 € HT, TVA 9,40 €, 56,40 € TTC, qui reste due après le départ (E24.10, au lieu de 42,00 € HT, 50,40 € TTC) |
| SAS Maison Ferrand | Les neuf fonctions (elle avait la Complète) ; au moins 3 comptes en plus du propriétaire, dont 1 compris | Facture de novembre vue par l'éditeur : 211,70 € TTC |
| Cabinet Exemple | Abonnement du cabinet : attend sa page dédiée | Inchangé |

Maison Ferrand : sa facture de novembre n'est dessinée que par son montant ; il vaut celui de la maquette (199,70 € TTC, `N25.16-vue-du-mois`) plus les 2 comptes que la Complète comprenait (10,00 € HT, 12,00 € TTC). Une société de la Complète paie à la carte le même forfait et les mêmes fonctions (79,00 € HT, plafond atteint) et 2 comptes de plus quand elle en a au moins 3 en plus du propriétaire ; une société de l'Étendue paie 47,00 € HT au lieu de 45,00 €, et 2 comptes de plus de la même façon.

## Page publique des abonnements (`site-public/SP8-abonnements.html`)

Elle devient la page de la carte, d'après la page de l'éditeur (version 8, `/tmp/claude-0/s/776445562285/scratchpad/etude-w/formules-editeur/abonnements-a-la-carte-v8.html`) et sa version avec « Stockage » (`/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/carte/proposition-stock/abonnements-a-la-carte-v9-stockage.html`), à l'aspect du site public (mêmes en-tête, pied, polices, couleurs, thème clair et sombre, largeurs 1280 et 390), sans annotation, sans note de travail, sans rien de barré ni « nouveau » dans la page.

- En tête : « Un forfait, et les fonctions que vous ajoutez » ; « 13 € HT par mois, jamais plus de 79 € HT par mois pour le forfait et vos fonctions » ; « Chaque mois, sans engagement, ou à l'année avec 15 % de moins ».
- « Dans votre forfait » : Vendre (factures, avoirs, relances, factures répétées, bons de commande et de livraison, remise de fidélité, logo), Devis (émis, acomptes, chantiers), Encaisser (« Caisse sécurisée : ticket Z chaque jour, clôtures du mois et de l'exercice, attestation de l'éditeur » ; « Une caisse par établissement, et une caisse personnelle pour chaque vendeur » au lieu de « Autant de caisses que vous voulez », que la règle ne permet pas : questions.md, Q17 ; modes de paiement, code-barres, ticket transformé en facture, retours, comme la version 9), Acheter et stocker (factures d'achat avec leur pièce, stock, commandes aux fournisseurs avec les quantités proposées depuis le stock bas, marchandise reçue avant sa facture, inventaire, casse), Facture électronique, Équipe et établissements (« Chaque établissement chez lui : sa caisse, son stock, sa numérotation », comme la version 9), Votre activité, Garder (documents par période en PDF dans un ZIP ou en CSV, fichier prêt 7 jours et refait quand vous voulez ; factures, avoirs, devis et tickets faits dans PILIQI sans limite, gardés dix ans ; « Vos pièces et documents déposés, en PDF ou en photo, jusqu'à dix fichiers par pièce et 10 Mo au plus par fichier : 1 Go compris, gardés dix ans » ; journal d'audit ; courrier recommandé ; export complet au départ). Déposer une pièce, d'un achat, d'une charge, d'une note de frais ou pour le comptable, est dans le forfait.
- « Vos fonctions en plus » : les neuf cases dans l'ordre de la version 8, « Stockage » à la place de « Stock et fidélité ». Sa case ne dit que la place qu'elle ajoute, jamais un geste du forfait : « Place sans limite pour vos pièces et documents déposés, au-delà du 1 Go du forfait », puis trois lignes, « Pièces des factures d'achat et des avoirs de vos fournisseurs », « Pièces de vos charges et de vos notes de frais », « Documents déposés pour votre comptable, et documents de vos fournisseurs », sans répéter les limites par fichier, qui sont dans « Garder ». Une ligne n'est jamais à la fois dans le forfait et dans une case : une case dit ce qu'elle ajoute au forfait.
- « Charges » se coche d'elle-même avec « TVA en temps réel » ou « Comptabilité » (geste d'affichage, sans appel au serveur) ; « Comptabilité » n'est grisée nulle part sur cette page, qui ne lit aucune donnée.
- « Vos établissements, vos comptes, vos factures » : « Des établissements en plus » (1 compris, 20 € HT chacun) ; « Des comptes en plus » (1 compris, 5 € HT chacun) ; « Des factures en plus » (par 10, de 30 à 480, 0,20 € HT chacune ; au-delà de 480 : « Demander un devis », qui mène à « Aide et contact ») ; ni case, ni compteur, ni prix de caisse.
- Récapitulatif : forfait, chaque fonction cochée, la ligne « Plafond de 79 € HT par mois » quand il joue, « N établissements en plus », « N comptes en plus », « N factures en plus », total HT et TTC par mois, ou à l'année (15 % de moins sur tout, factures au-delà à 0,30 € HT sans remise).
- Tableau des prix : forfait, les neuf fonctions, plafond, « Établissement en plus : 20 € HT », « Compte en plus : 5 € HT », « Factures en plus : 0,20 € HT », « Facture au-delà : 0,30 € HT », « Plus de 500 factures par mois : sur devis ».
- « Ce qui compte » : les factures émises et reçues de toute la société ; jamais les avoirs, les factures d'acompte, les tickets, les devis ni les factures de PILIQI.
- « Cabinets d'expertise comptable » : un encart court qui renvoie à leur page (SP6), sans prix.
- Calculateur (calcul sur la page, rien envoyé), montants à montrer : forfait seul 13,00 € HT ; 3 établissements 53,00 € HT ; ramené à 2 établissements 33,00 € HT ; toutes les fonctions 79,00 € HT (102,00 € sans le plafond) ; toutes les fonctions et 30 factures en plus 85,00 € HT ; toutes les fonctions à l'année 805,80 € HT par an.

## CARTE-1 · Page publique des abonnements, site public et conditions générales (10 pages)

La page publique, les pages du site qui parlent de l'abonnement, et les conditions générales réécrites pour la carte (forfait, neuf fonctions et leurs prix, plafond, « Charges » ajoutée d'elle-même, comptes, factures, place de 1 Go et « Stockage », ajout tout de suite et retrait le mois suivant, prix gardés douze mois). Les pages `site-public/*` gardent l'aspect du site public, sans annotation ni note de travail dans la page (les notes vont dans la bande, comme d'habitude) ; la page des conditions générales de l'application et leurs PDF gardent leur aspect.

Pages existantes :

- `site-public/SP8-abonnements.html` : Refaite entière d'après la section « Page publique des abonnements » ci-dessous.
- `site-public/SP1-accueil.html` : « Un forfait à 13 € HT par mois, et les fonctions que vous ajoutez, jamais plus de 79 € HT par mois » au lieu de « Quatre formules… » ; « votre forfait, vos fonctions et vos options » au lieu de « votre formule et vos options » ; « Acheter et stocker » et « Encaisser » (la caisse de chaque établissement et la caisse sécurisée) restent dans le forfait, sans changement ; l'image de l'abonnement refaite d'après `N24.1-abonnement-actif` redessinée.
- `site-public/SP2-ce-que-fait-piliqi.html` : « avec la fonction « Paiement par lien » » ; dire que les fonctions s'ajoutent au forfait (lien vers « Abonnements ») ; la caisse de chaque établissement reste dans le forfait ; le stock, ses commandes et la remise de fidélité restent dans le forfait (« Le stock naît des achats » inchangé) ; « Stockage » : la place sans limite pour les pièces déposées, 1 Go compris.
- `site-public/SP9-commencer.html` : Dire la fonction de chacun : crédit de TVA avec « TVA en temps réel », bilan d'ouverture avec « Comptabilité » (lien vers « Abonnements ») ; l'inventaire d'ouverture et le livre de police restent dans le forfait.
- `site-public/SP10-aide-et-contact.html` : « L’abonnement compte votre forfait, vos fonctions, vos établissements, vos comptes et vos factures ».
- `site-public/SP13-avec-votre-comptable.html` : Ajouter « avec la fonction « Votre comptable » » ; charges validées avec « Charges », écritures avec « Comptabilité » (lien vers « Abonnements »).
- `images-module-2b/N24.9-apercu-pdf-conditions-generales-version-03-12-20.html` : Bandeau sur l’élément qui change et texte à la carte.
- `images-module-2b/N24.9-apercu-pdf-version-acceptee-conditions-generales.html` : Bandeau sur l’élément qui change et texte à la carte.
- `images-module-24/N24.9-apercu-pdf-version-conditions-generales.html` : Réécrire : forfait, neuf fonctions et leurs prix, plafond, « Charges » ajoutée d’elle-même, comptes (1 compris), factures, ajout tout de suite / retrait au mois suivant, prix gardés 12 mois ; nouvelle version présentée au propriétaire.
- `images-module-1d/images-module-24-E24.9-conditions-generales-abonnement.html` : Réécrire : forfait, neuf fonctions et leurs prix, plafond, « Charges » ajoutée d’elle-même, comptes (1 compris), factures, ajout tout de suite / retrait au mois suivant, prix gardés 12 mois ; nouvelle version présentée au propriétaire.

Données fixes : Prix de la carte seuls ; calculateur de SP8 : voir la section « Page publique des abonnements ».

## CARTE-2 · Choisir ses fonctions (15 pages)

La fenêtre « Changer vos fonctions et vos options », ses états, les premières étapes et le paiement à l'année. Tout geste qui ne change que l'affichage (cocher, décocher, plus, moins) n'appelle pas le serveur.

Pages existantes :

- `images-module-24/N24.10-changer-votre-formule-fenetre.html` : Devient C01, « Changer vos fonctions et vos options » : forfait 13 € HT, puis les neuf fonctions cochables, chacune avec son prix, ce qu'elle ajoute et ce qu'elle coûte de plus ce jour-là (« 0 € de plus » au plafond) ; « Charges » ajoutée d'elle-même ; total en direct avec le plafond de 79 € ; rangées « Des établissements en plus », « Des comptes en plus » (1 compris), « Des factures en plus » (30 à 480, « Demander un devis » au-delà) ; « dès quand » sous chaque changement (ajout : aujourd'hui ; retrait d'une fonction ou de factures en plus : le 1er du mois suivant, ou à la fin de l'année payée pour un paiement à l'année, annulable jusque-là ; établissement fermé et compte retiré : comme le disent leurs règles). Aucune formule, aucun « Ce qu'il vous faut », rien coché d'office.
- `images-module-24/N24.10-changer-votre-formule-sous-la-complete.html` : Devient la confirmation du retrait de fonctions (au mois suivant) : un bloc par fonction retirée (« Votre comptable » : « Le lien avec [cabinet] prendra fin le JJ/MM/AAAA. » ; « Comptabilité » : lecture seule ; « Paiement par lien » : liens déjà envoyés payables).
- `images-module-24/N24.10-changer-votre-formule-formule-propre.html` : Fenêtre d'une société au forfait propre : en tête « Votre forfait propre » (prix, plafond du devis, factures, paiement, qui ne changent ici que par « Demander un devis ») ; les fonctions qu'il garde cochées, « Dans votre forfait propre » ; les autres fonctions à leur prix public, chacune avec ce qu'elle coûte de plus sous le plafond du devis de 230,00 € HT par mois ; une fonction retirée l'est au 1er du mois suivant ; options à leur prix ; aucune rangée « Des factures en plus ».
- `images-module-24/N24.10-changer-votre-formule-refus-poste-reconnu.html` : Même refus, textes sans « formule ».
- `images-module-24/N24.10-prendre-plus-de-factures-a-l-annee.html` : Fenêtre aux fonctions à la place de la formule ; montants à recalculer ; « de 30 à 480 », « plus de 500 ».
- `images-module-24/N24.11-premieres-etapes-votre-formule.html` : Devient C13 : le forfait d'office, puis les neuf fonctions à cocher, aucune cochée, avec leurs prix ; « Comptabilité » grisée au micro (C04b) ; plafond ; paiement ; factures ; établissements ; comptes (1 compris) ; total. Ni formule ni « Ce qu'il vous faut ».
- `images-module-1d/images-module-24-E24.8-premieres-etapes-rien-n-est-facture.html` : « le forfait, 13,00 € HT par mois, est choisi d’office » ; bouton « Choisir vos fonctions ».
- `images-module-24/N24.13-passer-a-l-annee-fenetre.html` : Remplacer la formule par « Forfait » (13 € HT) et la liste des fonctions prises avec leur prix, avec la ligne du plafond de 79 € quand il joue ; « 1 compte compris » au lieu de 3 ; renommer le bouton ; recalculer tous les montants (HT, TVA, TTC). 15 % sur le prix plafonné.
- `images-module-24/N24.13-revenir-au-mois-fenetre.html` : Remplacer la formule par « Forfait » (13 € HT) et la liste des fonctions prises avec leur prix, avec la ligne du plafond de 79 € quand il joue ; « 1 compte compris » au lieu de 3 ; renommer le bouton ; recalculer tous les montants (HT, TVA, TTC). 15 % sur le prix plafonné.

Pages nouvelles :

- C02 · La fenêtre, plafond de 79 € atteint : EI Studio Marchal en décembre 2027 : forfait, « Charges », « Comptabilité », « Votre comptable », « Paiement par lien », « TVA en temps réel » et « Trésorerie » ; lignes 84,00 €, total « 79,00 € HT, plafond atteint » ; chaque fonction non prise dit « 0 € de plus ».
- C03 · La fenêtre, « Charges » ajoutée d'elle-même : Au clic sur « TVA en temps réel » : « Charges » se coche et se verrouille, « Ajoutée avec « TVA en temps réel » », son prix compté ; décocher « TVA en temps réel » la décoche aussi, sauf si elle était prise pour elle-même.
- C04 · La fenêtre, « Comptabilité » grisée au micro : EI Atelier Lemoine, au régime micro : « Comptabilité » grisée, « Au régime micro, la loi vous en dispense : vos livres du micro-entrepreneur sont dans votre forfait. »
- C04b · Premières étapes d'un micro-entrepreneur : EI Atelier Lemoine à l'inscription : même ligne grisée ; total 13,00 € HT (15,60 € TTC) par mois.
- C06 · Confirmation du retrait d'une fonction : Remplace N24.10-changer-votre-formule-sous-la-complete : SAS Mobile Express retire « Devis en ligne » le 03/12/2027 ; effet le 01/01/2028 ; ses devis déjà envoyés restent acceptables jusqu'à leur date ; plafond toujours atteint : « 0 € de moins » ; double authentification.
- C28 · Fenêtre « Ajouter [fonction] » : SARL Boulangerie des Quais ajoute « Votre comptable » le 16/12/2027 : 15,00 € HT par mois, 7,74 € HT pour décembre (16 jours sur 31), total du mois 74,74 € HT, TVA 14,95 €, 89,69 € TTC ; effet tout de suite ; double authentification.

Données fixes : Mobile Express (les neuf fonctions) : forfait et fonctions 102,00 € ramenés à 79,00 € ; à l'année 2 601,00 € HT, TVA 455,94 €, 3 056,94 € TTC, au lieu de 3 060,00 € HT, 459,00 € de moins. Hôtel des Tilleuls : hausse du 03/12/2027 à 50 factures par mois (30 en plus, le plus petit nombre permis ; la ligne devient « Factures en plus · de 0 à 30 par mois ») : 61,20 € HT par an, 10,90 € HT, TVA 2,18 €, 13,08 € TTC pour les 65 jours qui restent.

## CARTE-3 · Page « Abonnement » (22 pages)

Chaque état de la page « Abonnement » de la société : le forfait et une ligne par fonction prise, la ligne « Plafond de 79 € HT par mois » quand il joue, les établissements en plus, les comptes en plus (1 compris), les factures, la place des fichiers déposés (« 812 Mo sur 1 Go », ou « Sans limite, avec « Stockage » »).

Pages existantes :

- `images-module-1d/images-module-24-N24.1-abonnement-vue-de-l-administrateur.html` : Remplacer la formule par « Forfait » (13 € HT) et la liste des fonctions prises avec leur prix, avec la ligne du plafond de 79 € quand il joue ; « 1 compte compris » au lieu de 3 ; renommer le bouton ; recalculer tous les montants (HT, TVA, TTC). Phrase « Seul le propriétaire change la formule et les options. » à reformuler.
- `images-module-24/N24.1-abonnement-a-l-annee.html` : Remplacer la formule par « Forfait » (13 € HT) et la liste des fonctions prises avec leur prix, avec la ligne du plafond de 79 € quand il joue ; « 1 compte compris » au lieu de 3 ; renommer le bouton ; recalculer tous les montants (HT, TVA, TTC). Recalculer avec les 15 % sur le prix plafonné et les comptes au-delà de 1.
- `images-module-24/N24.1-abonnement-actif.html` : Remplacer la formule par « Forfait » (13 € HT) et la liste des fonctions prises avec leur prix, avec la ligne du plafond de 79 € quand il joue ; « 1 compte compris » au lieu de 3 ; renommer le bouton ; recalculer tous les montants (HT, TVA, TTC).
- `images-module-24/N24.1-abonnement-annee-qui-se-renouvelle.html` : Remplacer la formule par « Forfait » (13 € HT) et la liste des fonctions prises avec leur prix, avec la ligne du plafond de 79 € quand il joue ; « 1 compte compris » au lieu de 3 ; renommer le bouton ; recalculer tous les montants (HT, TVA, TTC). Recalculer avec les 15 % sur le prix plafonné et les comptes au-delà de 1.
- `images-module-24/N24.1-abonnement-au-dela-du-nombre.html` : Remplacer la formule par « Forfait » (13 € HT) et la liste des fonctions prises avec leur prix, avec la ligne du plafond de 79 € quand il joue ; « 1 compte compris » au lieu de 3 ; renommer le bouton ; recalculer tous les montants (HT, TVA, TTC). Le bandeau des factures ne change pas.
- `images-module-24/N24.1-abonnement-baisse-a-venir.html` : Remplacer la formule par « Forfait » (13 € HT) et la liste des fonctions prises avec leur prix, avec la ligne du plafond de 79 € quand il joue ; « 1 compte compris » au lieu de 3 ; renommer le bouton ; recalculer tous les montants (HT, TVA, TTC). La baisse à venir devient « retrait à venir » d’une fonction (au 1er du mois suivant, ou à la fin de l’année payée), annulable ; si « Votre comptable » : la date de fin du lien.
- `images-module-24/N24.1-abonnement-carte-expire.html` : Remplacer la formule par « Forfait » (13 € HT) et la liste des fonctions prises avec leur prix, avec la ligne du plafond de 79 € quand il joue ; « 1 compte compris » au lieu de 3 ; renommer le bouton ; recalculer tous les montants (HT, TVA, TTC).
- `images-module-24/N24.1-abonnement-en-retard.html` : Remplacer la formule par « Forfait » (13 € HT) et la liste des fonctions prises avec leur prix, avec la ligne du plafond de 79 € quand il joue ; « 1 compte compris » au lieu de 3 ; renommer le bouton ; recalculer tous les montants (HT, TVA, TTC).
- `images-module-24/N24.1-abonnement-formule-propre.html` : « Formule propre » devient « Forfait propre » : Logistique Rivage, en vigueur depuis le 01/01/2028 (devis n° 2027-0412), 190,00 € HT par mois pour le forfait et les fonctions qu'il garde, nommées une à une (« Devis en ligne », « TVA en temps réel », « Charges », « Chiffres clés », « Trésorerie »), plafond du devis 230,00 € HT par mois (montant fictif de l'exemple), 800 factures comprises par mois, 0,25 € HT la facture au-delà, 1 établissement et 3 comptes compris, puis les options à leur prix (5 établissements en plus, 6 comptes en plus) : 320,00 € HT, TVA 64,00 €, 384,00 € TTC par mois ; son nombre de factures et son paiement ne changent que par un nouveau devis (« Demander un devis »), sans rangée « Des factures en plus » : « au plus 480 factures en plus » ne vaut qu'après son retrait.
- `images-module-24/N24.1-abonnement-mandat-revoque.html` : Remplacer la formule par « Forfait » (13 € HT) et la liste des fonctions prises avec leur prix, avec la ligne du plafond de 79 € quand il joue ; « 1 compte compris » au lieu de 3 ; renommer le bouton ; recalculer tous les montants (HT, TVA, TTC).
- `images-module-24/N24.1-abonnement-nombre-de-factures-proche.html` : Remplacer la formule par « Forfait » (13 € HT) et la liste des fonctions prises avec leur prix, avec la ligne du plafond de 79 € quand il joue ; « 1 compte compris » au lieu de 3 ; renommer le bouton ; recalculer tous les montants (HT, TVA, TTC). Le bandeau des factures ne change pas.
- `images-module-24/N24.1-abonnement-paiement-echoue.html` : Remplacer la formule par « Forfait » (13 € HT) et la liste des fonctions prises avec leur prix, avec la ligne du plafond de 79 € quand il joue ; « 1 compte compris » au lieu de 3 ; renommer le bouton ; recalculer tous les montants (HT, TVA, TTC).
- `images-module-24/N24.1-abonnement-poste-reconnu.html` : Remplacer la formule par « Forfait » (13 € HT) et la liste des fonctions prises avec leur prix, avec la ligne du plafond de 79 € quand il joue ; « 1 compte compris » au lieu de 3 ; renommer le bouton ; recalculer tous les montants (HT, TVA, TTC).
- `images-module-24/N24.1-abonnement-resiliation-a-venir.html` : Remplacer la formule par « Forfait » (13 € HT) et la liste des fonctions prises avec leur prix, avec la ligne du plafond de 79 € quand il joue ; « 1 compte compris » au lieu de 3 ; renommer le bouton ; recalculer tous les montants (HT, TVA, TTC).
- `images-module-24/N24.1-abonnement-resiliee.html` : Remplacer la formule par « Forfait » (13 € HT) et la liste des fonctions prises avec leur prix, avec la ligne du plafond de 79 € quand il joue ; « 1 compte compris » au lieu de 3 ; renommer le bouton ; recalculer tous les montants (HT, TVA, TTC).
- `images-module-24/N24.1-abonnement-suspendue-par-l-editeur.html` : Remplacer la formule par « Forfait » (13 € HT) et la liste des fonctions prises avec leur prix, avec la ligne du plafond de 79 € quand il joue ; « 1 compte compris » au lieu de 3 ; renommer le bouton ; recalculer tous les montants (HT, TVA, TTC).
- `images-module-24/N24.1-abonnement-suspendue-pour-impaye.html` : Remplacer la formule par « Forfait » (13 € HT) et la liste des fonctions prises avec leur prix, avec la ligne du plafond de 79 € quand il joue ; « 1 compte compris » au lieu de 3 ; renommer le bouton ; recalculer tous les montants (HT, TVA, TTC).
- `images-module-24/N24.1-abonnement-suspension-annoncee.html` : Remplacer la formule par « Forfait » (13 € HT) et la liste des fonctions prises avec leur prix, avec la ligne du plafond de 79 € quand il joue ; « 1 compte compris » au lieu de 3 ; renommer le bouton ; recalculer tous les montants (HT, TVA, TTC).
- `images-module-24/N24.1-abonnement-prix-annonce.html` : Le changement de prix porte sur le forfait, une fonction, le plafond ou une option : reprendre l’exemple fictif sur le plafond (79 → 84 €, « Prix fictif »).

Pages nouvelles :

- C17 · Page « Abonnement » au forfait seul : EI Atelier Lemoine : 13,00 € HT (15,60 € TTC) par mois, aucune fonction, « Ajouter des fonctions » ; place « 37 Mo sur 1 Go ».
- C18 · Page « Abonnement » : fonction ajoutée en cours de mois : SARL Boulangerie des Quais, « Votre comptable » ajoutée le 16/12/2027 : ligne « Votre comptable · du 16/12 au 31/12 · 16 jours sur 31 · 7,74 € » ; décembre prévu 74,74 € HT, TVA 14,95 €, 89,69 € TTC.
- C26 · Page « Abonnement » : place des fichiers à 80 % : SARL Boulangerie des Quais, sans « Stockage » : « Place des fichiers déposés : 812 Mo sur 1 Go (81 %) », bandeau et « Ajouter « Stockage » ».

Données fixes : Mobile Express, décembre 2027 prévu : 255,00 € HT, TVA 44,70 €, 299,70 € TTC (bases : 215,00 € à 20 %, 20,00 € à 8,5 %, 20,00 € hors TVA). Baisse à venir à 130 factures (« Baisse à venir » devient « Retrait à venir ») : 241,00 € HT, TVA 41,90 €, 282,90 € TTC à partir du 01/01/2028. Prix annoncé : le plafond passe de 79 € à 84 € HT, « Prix fictif » : Mobile Express paie alors 260,00 € HT par mois (forfait et fonctions 84,00 € au lieu de 79,00 €). Atelier Morel suspendue : 112,80 € TTC (septembre) + 112,80 € TTC (octobre) + 48,88 € TTC (novembre, 13 jours) = 274,48 € TTC restent dus. Hôtel des Tilleuls, à l'année : 805,80 € HT, TVA 161,16 €, 966,96 € TTC pour l'année payée le 06/02/2027 ; après la hausse du 03/12/2027 (30 factures en plus, 50 factures par mois au lieu de « 20 factures en plus », que la règle ne permet pas) : 867,00 € HT, TVA 173,40 €, 1 040,40 € TTC pour douze mois (au lieu de 846,60 € HT), « Vos factures ce mois-ci : 4 sur 50 ». Logistique Rivage : son forfait propre garde ce qu'il a écrit le 03/12/2027 (devis n° 2027-0412, en vigueur au 01/01/2028) : les fonctions de l'Étendue (« Devis en ligne », « TVA en temps réel », « Charges », « Chiffres clés », « Trésorerie »), 190,00 € HT par mois, plafond du devis 230,00 € HT (montant fictif de l'exemple), 800 factures, 0,25 € HT la facture au-delà, 1 établissement et 3 comptes compris ; 5 établissements en plus et 6 comptes en plus : 320,00 € HT, TVA 64,00 €, 384,00 € TTC, inchangé ; seuls les mots changent (« Forfait propre » au lieu de « Formule propre »).

## CARTE-4 · Factures de PILIQI et paiement (24 pages)

La facture de PILIQI : une ligne pour le forfait, une par fonction à son prix, la ligne « Plafond de 79 € HT par mois » en négatif, seulement quand un jour compté dépasse 79 €, puis les établissements en plus (chacun au taux de son territoire), les comptes en plus, les factures en plus et au-delà ; aucune ligne de caisse.

Pages existantes :

- `images-module-24/N24.2-factures-de-piliqi-avec-factures-avoir-et-reste-du.html` : Montants à recalculer ; aucune formule nommée.
- `images-module-24/N24.6-avoir-de-piliqi.html` : Lignes : forfait, une ligne par fonction à son prix, ligne « Plafond de 79 € » en déduction quand il joue, comptes au-delà de 1 ; hausse en cours de mois ou d’année au prorata ; tous les montants à recalculer.
- `images-module-24/N24.6-facture-de-l-annee.html` : Lignes : forfait, une ligne par fonction à son prix, ligne « Plafond de 79 € » en déduction quand il joue, comptes au-delà de 1 ; hausse en cours de mois ou d’année au prorata ; tous les montants à recalculer.
- `images-module-24/N24.6-facture-de-piliqi-deux-territoires.html` : Lignes : forfait, une ligne par fonction à son prix, ligne « Plafond de 79 € » en déduction quand il joue, comptes au-delà de 1 ; hausse en cours de mois ou d’année au prorata ; tous les montants à recalculer.
- `images-module-24/N24.6-facture-factures-au-dela.html` : Lignes : forfait, une ligne par fonction à son prix, ligne « Plafond de 79 € » en déduction quand il joue, comptes au-delà de 1 ; hausse en cours de mois ou d’année au prorata ; tous les montants à recalculer.
- `images-module-24/N24.6-facture-hausse-en-cours-d-annee.html` : Lignes : forfait, une ligne par fonction à son prix, ligne « Plafond de 79 € » en déduction quand il joue, comptes au-delà de 1 ; hausse en cours de mois ou d’année au prorata ; tous les montants à recalculer.
- `images-module-25/N25.16-avoir-de-piliqi.html` : Lignes : forfait, une ligne par fonction à son prix, ligne « Plafond de 79 € » en déduction quand il joue, comptes au-delà de 1 ; hausse en cours de mois ou d’année au prorata ; tous les montants à recalculer.
- `images-module-25/N25.16-facture-de-piliqi.html` : Lignes : forfait, une ligne par fonction à son prix, ligne « Plafond de 79 € » en déduction quand il joue, comptes au-delà de 1 ; hausse en cours de mois ou d’année au prorata ; tous les montants à recalculer.
- `images-module-24/N24.3-fenetre-carte.html` : Le fond suit la nouvelle page « Abonnement » ; montants à recalculer ; la fenêtre elle-même ne change pas.
- `images-module-24/N24.3-fenetre-code-incorrect.html` : Le fond suit la nouvelle page « Abonnement » ; montants à recalculer ; la fenêtre elle-même ne change pas.
- `images-module-24/N24.3-fenetre-prelevement-sepa.html` : Le fond suit la nouvelle page « Abonnement » ; montants à recalculer ; la fenêtre elle-même ne change pas.
- `images-module-24/N24.3-regler-maintenant-choix.html` : Le fond suit la nouvelle page « Abonnement » ; montants à recalculer ; la fenêtre elle-même ne change pas.
- `images-module-24/N24.3-regler-maintenant-rien-a-payer.html` : Le fond suit la nouvelle page « Abonnement » ; montants à recalculer ; la fenêtre elle-même ne change pas.
- `images-module-24/N24.3-regler-maintenant-virement.html` : Le fond suit la nouvelle page « Abonnement » ; montants à recalculer ; la fenêtre elle-même ne change pas.
- `images-module-1d/images-module-24-E24.7-a-attribuer-facture-de-piliqi.html` : Montant de la facture de PILIQI à recalculer ; « Importer en charge » seulement avec la fonction « Charges ».
- `images-module-1d/images-module-24-E24.7-importer-en-charge-facture-de-piliqi.html` : Montant de la facture de PILIQI à recalculer ; « Importer en charge » seulement avec la fonction « Charges ».
- `images-module-24/N24.9-enregistrement-en-cours.html` : Le montant de 270,00 € devient le reste dû de Mobile Express (données fixes ci-dessous) ; rien d'autre ne change.
- `images-module-24/N24.9-moyen-enregistre.html` : Le montant de 270,00 € devient le reste dû de Mobile Express (données fixes ci-dessous) ; rien d'autre ne change.
- `images-module-24/N24.9-moyen-refuse.html` : Le montant de 270,00 € devient le reste dû de Mobile Express (données fixes ci-dessous) ; rien d'autre ne change.
- `images-module-24/N24.9-paiement-en-cours-de-confirmation.html` : Le montant de 270,00 € devient le reste dû de Mobile Express (données fixes ci-dessous) ; rien d'autre ne change.
- `images-module-24/N24.9-rien-enregistre.html` : Le montant de 270,00 € devient le reste dû de Mobile Express (données fixes ci-dessous) ; rien d'autre ne change.
- `images-module-24/N24-confirmation-verifie-apres-appel-alerte.html` : « K7Q2XD9M4PTH8WRC-000010 · 270,00 € dus depuis le 15/11/2027 » devient « K7Q2XD9M4PTH8WRC-000010 · 282,00 € dus depuis le 15/11/2027 », comme les pages N24.9 ; rien d'autre ne change.
- `images-module-1d/images-module-26-E26.6-journal-d-audit-heure-repetee.html` : « Facture de PILIQI réglée : K7Q2XD9M4PTH8WRC-000009, 235,20 € » : le montant devient 282,00 € (facture de septembre 2027 de Mobile Express à la carte, données fixes) ; l'heure répétée et le reste ne changent pas.
- `images-module-26/E26.6-journal-d-audit-heure-repetee.html` : Même consigne que sa copie `images-module-1d/images-module-26-E26.6-journal-d-audit-heure-repetee.html` : 235,20 € devient 282,00 €.

Données fixes : Mobile Express, facture de novembre 000012 : 271,20 € HT, TVA 48,92 €, 320,12 € TTC (bases 239,20 € à 20 %, 12,67 € à 8,5 %, 19,33 € hors TVA ; TVA 47,84 € + 1,08 €) ; lignes : forfait 13,00 €, les neuf fonctions (89,00 €), puis Plafond de 79 € HT par mois : −23,00 €, Établissement en plus · MTR : 20,00 €, Établissement en plus · VIN : 20,00 €, Établissement en plus · CRS : 20,00 €, Établissement en plus · SDE : 12,67 € à 8,5 %, Établissement en plus · CAY : 19,33 € hors TVA, Comptes en plus · 12 : 60,00 €, Factures en plus · 180 : 36,00 €, Factures au-delà · 14 : 4,20 € (SDE 19 jours sur 30, CAY 29 jours sur 30, factures au-delà 14 × 0,30 €). Octobre 000010 : 255,00 € HT, TVA 51,00 €, 306,00 € TTC ; avoir 000011 −20,00 € HT, −24,00 € TTC (CRS compté deux fois) ; reste dû 282,00 € TTC, montant que reprennent les cinq pages N24.9, N24-confirmation et les deux pages E24.6 (au lieu de 270,00 €). Juin à septembre : 235,00 € HT, TVA 47,00 €, 282,00 € TTC chacune (forfait et fonctions au plafond, MTR, VIN, CRS en plus ; elles remplacent 196,00 € HT, 235,20 € TTC : la facture de septembre 000009, réglée, prend ce montant TTC dans les deux pages E26.6). Hôtel des Tilleuls, facture de l'année : forfait 12 × 13,00 €, chaque fonction × 12, plafond, puis « 15 % de moins » −142,20 € : 805,80 € HT, TVA 161,16 €, 966,96 € TTC. Facture de la hausse : 10,90 € HT, TVA 2,18 €, 13,08 € TTC.

## CARTE-5 · E-mails et changement de prix (17 pages)

Les e-mails de l'abonnement et l'annonce d'un changement de prix, avec les conditions qui changent avec lui, réécrits pour la carte ; le texte des conditions générales lui-même est celui du lot CARTE-1.

Pages existantes :

- `images-module-24/EM24.1-email-votre-facture-carte.html` : Montant à recalculer ; pas de formule nommée.
- `images-module-24/EM24.1-email-votre-facture-prelevement.html` : Montant à recalculer ; pas de formule nommée.
- `images-module-24/EM24.11-email-le-prix-change.html` : « Le prix [du forfait | de la fonction | du plafond] change » ; exemple fictif ; montants à recalculer.
- `images-module-24/EM24.15-email-formule-ou-options-changees.html` : « fonctions ou options changées » : fonctions ajoutées et retirées, date, nouveau total ; montants à recalculer.
- `images-module-24/EM24.16-email-annee-qui-se-renouvelle.html` : Montants à recalculer (plafond, comptes) ; ajouter la liste des fonctions.
- `images-module-24/EM24.2-email-paiement-refuse.html` : Montants à recalculer ; textes inchangés (la suspension laisse « clôturer vos caisses »).
- `images-module-24/EM24.3-email-facture-en-retard.html` : Montants à recalculer ; textes inchangés (la suspension laisse « clôturer vos caisses »).
- `images-module-24/EM24.4-email-rappel-facture-carte.html` : Montants à recalculer ; textes inchangés (la suspension laisse « clôturer vos caisses »).
- `images-module-24/EM24.4-email-rappel-facture.html` : Montants à recalculer ; textes inchangés (la suspension laisse « clôturer vos caisses »).
- `images-module-24/EM24.5-email-mise-en-demeure-resolution.html` : Montants à recalculer ; textes inchangés (la suspension laisse « clôturer vos caisses »).
- `images-module-24/EM24.5-email-mise-en-demeure.html` : Montants à recalculer ; textes inchangés (la suspension laisse « clôturer vos caisses »).
- `images-module-24/EM24.6-email-societe-suspendue-pour-impaye.html` : Montants à recalculer ; textes inchangés (la suspension laisse « clôturer vos caisses »).
- `images-module-24/EM24.7-email-societe-de-nouveau-active.html` : Montants à recalculer ; textes inchangés (la suspension laisse « clôturer vos caisses »).
- `images-module-1d/images-module-24-E24.6-a-faire-changement-de-prix.html` : Le changement de prix porte sur le forfait, une fonction, le plafond ou une option : reprendre l’exemple fictif sur le plafond (79 → 84 €, « Prix fictif »).
- `images-module-24/N24.8-changement-de-prix.html` : Le changement de prix porte sur le forfait, une fonction, le plafond ou une option : reprendre l’exemple fictif sur le plafond (79 → 84 €, « Prix fictif »).
- `images-module-1d/images-module-24-E24.9-conditions-changent-prix.html` : Bandeau sur l’élément qui change et texte à la carte.

Pages nouvelles :

- EM-C1 · E-mail « Votre place de fichiers est presque pleine » : SARL Boulangerie des Quais, à 80 % : « Vos fichiers déposés occupent 812 Mo sur 1 Go. » avec « Ajouter « Stockage » » ; aucun nom d'établissement.

Données fixes : EM24.15 devient « Vos fonctions ou vos options ont changé » : SARL Boulangerie des Quais, « Votre comptable » ajoutée le 16/12/2027, avant 67,00 € HT par mois, après 82,00 € HT par mois. Atelier Morel (EM24.2 à EM24.6) : 274,48 € TTC restent dus ; les textes gardent « clôturer vos caisses ». Mobile Express (EM24.1, EM24.16) : 255,00 € HT, TVA 44,70 €, 299,70 € TTC.

## CARTE-6 · États de la société, résiliation et passage au régime réel (20 pages)

Les états de la société (suspendue, résiliée, révoquée), la résiliation et la réactivation, la page retirée du paiement en ligne et le passage au régime réel. Le refus d'une fonction s'écrit « [Fonction] n'est pas dans votre abonnement. », le nom entre guillemets, avec « Ajouter cette fonction » pour le propriétaire seul.

Pages existantes :

- `images-module-1d/images-module-24-E24.6-a-faire-retard-et-suspension.html` : « 270,00 € dus depuis le 15/11/2027 » devient « 282,00 € dus depuis le 15/11/2027 », le reste dû de Mobile Express à la carte, comme les pages N24.9 ; rien d'autre ne change.
- `images-module-1d/images-module-24-E24.6-a-faire-vue-de-l-administrateur.html` : « 270,00 € dus depuis le 15/11/2027 » devient « 282,00 € dus depuis le 15/11/2027 », comme les pages N24.9 ; rien d'autre ne change.
- `images-module-1d/images-module-24-E24.10-apres-votre-depart-factures-de-piliqi.html` : « 50,40 € TTC restent dus » devient « 56,40 € TTC restent dus » (T5N9XW2K7QDV4M8R-000011) ; l'annotation dit « les neuf fonctions, au plafond, et 3 comptes en plus, du 01 au 15/11/2027 : 47,00 € HT » au lieu de « la Complète et 1 compte en plus … 42,00 € HT » (données fixes ci-dessous), et ses renvois (abonnements-formules.md l. 49, l. 53) visent les lignes « Plafond » et « Comptes du forfait » de la règle de la carte (abonnements-formules.md) ; l'image ne change pas autrement.
- `images-module-06/N6.11-ecran-page-retiree-sp16-aide-enregistrer-paiemen.html` : « demande la fonction « Paiement par lien » ».
- `site-public/SP16-aide-enregistrer-un-paiement-recu.html` : « demande la fonction « Paiement par lien » ».
- `images-module-11/N11.1-tenue-sortie-du-micro.html` : « … que PILIQI tient avec la fonction « Comptabilité ». » ; bouton « Ajouter « Comptabilité » » (avec « Charges »).
- `images-module-11/N11.15-a-faire-passage-au-reel-formule.html` : « PILIQI la tient avec la fonction « Comptabilité » ; « Votre comptable » pour la tenir avec lui. » ; bouton « Choisir vos fonctions ».
- `images-module-1d/images-module-24-E24.2-societe-suspendue-pour-impaye-administrateur.html` : Montants des factures de PILIQI à recalculer ; le reste ne change pas.
- `images-module-1d/images-module-24-E24.2-societe-suspendue-pour-impaye-proprietaire.html` : Montants des factures de PILIQI à recalculer ; le reste ne change pas.
- `images-module-1d/images-module-24-E24.3-societe-resiliee-factures-et-reactivation.html` : Montants des factures de PILIQI à recalculer ; le reste ne change pas.
- `images-module-1d/images-module-25-E25.3-societe-revoquee.html` : Montants des factures de PILIQI à recalculer ; le reste ne change pas.
- `images-module-24/N24.4-resilier-a-l-annee.html` : Fond à la carte ; à l’année, l’arrêt plus tôt reste permis ; la fenêtre ne change pas sinon.
- `images-module-24/N24.4-resilier-date-future.html` : Fond à la carte ; à l’année, l’arrêt plus tôt reste permis ; la fenêtre ne change pas sinon.
- `images-module-24/N24.4-resilier-fenetre.html` : Fond à la carte ; à l’année, l’arrêt plus tôt reste permis ; la fenêtre ne change pas sinon.
- `images-module-24/N24.4-resilier-refus-code.html` : Fond à la carte ; à l’année, l’arrêt plus tôt reste permis ; la fenêtre ne change pas sinon.
- `images-module-24/N24.4-resilier-refus-nom.html` : Fond à la carte ; à l’année, l’arrêt plus tôt reste permis ; la fenêtre ne change pas sinon.
- `images-module-24/N24.4-resilier-refus-poste-reconnu.html` : Fond à la carte ; à l’année, l’arrêt plus tôt reste permis ; la fenêtre ne change pas sinon.
- `images-module-24/N24.5-reactiver-fenetre.html` : « reprend aujourd’hui avec votre forfait et ces fonctions : … » ; montant à recalculer.
- `images-module-24/N24.5-reactiver-refus-societe-effacee.html` : La page « Abonnement » en fond suit la carte (forfait, fonctions, montants) ; le refus ne change pas.
- `images-module-24/N24.5-reactiver-refus-societe-revoquee.html` : La page « Abonnement » en fond suit la carte (forfait, fonctions, montants) ; le refus ne change pas.

Données fixes : N11.15 : le message « Important » de regime-micro-et-reel.md l. 29 (« Votre entreprise passe au régime réel : la loi lui demande une comptabilité. Dans PILIQI, « Comptabilité » la tient, et « Votre comptable » la partage avec votre comptable. Ajoutez les fonctions qui vous conviennent. ») avec « Changer vos fonctions et vos options » et « J'ai compris » ; N11.1 : « Votre entreprise n'est plus au régime micro : la loi lui demande une comptabilité, que PILIQI tient avec « Comptabilité ». » avec « Ajouter cette fonction ».

## CARTE-7 · Sans une fonction, après un retrait, place pleine, établissements et validation (22 pages)

Les écrans nouveaux de la carte (ce que voit une société sans une fonction, après un retrait, et quand sa place de 1 Go est pleine), puis les établissements et la validation. Chacun montre la société de ses données fixes, sans prix dans un écran d'établissement.

Pages existantes :

- `images-module-1d/images-module-24-E24.5-creation-derniere-etape-apres-la-validation.html` : « … de celui que comprend votre forfait ».
- `images-module-1d/images-module-24-E24.5-etablissements-compte-ce-mois.html` : « votre forfait » au lieu de « votre formule ».
- `images-module-24/N24.5-liste-etablissements-maison-ferrand-avec-nouvel.html` : « votre forfait » au lieu de « votre formule ».
- `images-module-1b/N1.1-etablissements-indiquer-comme-principal.html` : « … compris dans votre forfait … ».
- `images-module-1b/N1.3-ne-plus-indiquer-etablissement-comme-principal-c.html` : « … compris dans votre forfait … ».
- `images-module-1d/images-module-24-E24.1-verification-validee-abonnement-administrateur.html` : Le forfait et les fonctions choisies aux premières étapes, et le total ; montant à recalculer.
- `images-module-1d/images-module-24-E24.1-verification-validee-abonnement-proprietaire.html` : Le forfait et les fonctions choisies aux premières étapes, et le total ; montant à recalculer.
- `images-module-05/N5.13-proposer-depuis-le-stock-bas-formule-legere.html` : Page retirée : le stock bas est dans le forfait, ce refus « dans la Simple ou l'Essentielle » n'existe plus. Retirer aussi les liens qui y mènent : maquette cliquable, `moteur/parties/05/decisions.json` (élément de la page `N5.13-proposer-depuis-le-stock-bas`, lien n° 34 « Proposer depuis le stock bas », qui garde la fenêtre N5.13 ordinaire), `moteur/parties/05/sortie/N5.13-proposer-depuis-le-stock-bas.html` et `moteur/parties/05/sortie/index.html`, puis relancer l'intégration de la partie 05 ; maquette : sa vignette de `images-module-05/index.html` et sa mention dans `images-module-1d/LISEZMOI-ECH-W2.md`.

Pages nouvelles :

- C08 · Page d'une fonction non prise, propriétaire : EI Atelier Lemoine ouvre l'adresse de « Charges » : « « Charges » n'est pas dans votre abonnement. » et « Ajouter cette fonction ».
- C08b · La même, autre compte : Un administrateur de SARL Boulangerie des Quais ouvre « Comptabilité » : même message, sans bouton.
- C10 · Fiche d'un devis sans « Devis en ligne » : EI Atelier Lemoine : « Émettre », imprimer, noter l'accord ou le refus ; ni « Envoyer par e-mail » ni lien.
- C10b · Fiche d'une facture sans « Paiement par lien » : SARL Boulangerie des Quais : aucun mode « Lien de paiement ».
- C11 · Menu et tableau de bord de la société au forfait seul : EI Atelier Lemoine : ni « TVA », ni « Charges », ni « Trésorerie », ni « Cabinet comptable », ni comptabilité, ni chiffres clés ; le stock, ses commandes, l'inventaire, la remise de fidélité, les objets d'occasion et le livre de police restent (forfait).
- C11b · Menu d'un établissement au forfait seul : EI Atelier Lemoine · son établissement : ni « Charges », ni « Paiement en ligne », ni chiffres clés ; stock, commandes, inventaire et stock bas restent.
- C12 · Autorisations d'une fonction non prise : Fenêtre des autorisations d'un compte de SARL Boulangerie des Quais : les autorisations de « Comptabilité » grisées, « Hors de votre abonnement ».
- C20 · « Charges » en lecture seule après son retrait : Charges, notes de frais et indemnités lisibles et téléchargeables, sans ajout ; bandeau et « Ajouter cette fonction ».
- C21 · CA3 notées lisibles après le retrait de « TVA en temps réel » : Déclarations déjà notées seules, sans TVA en temps réel.
- C22 · « Comptabilité » en lecture seule après son retrait : Exercices et mois tenus lisibles et téléchargeables, exercice en cours « Tenue hors de PILIQI ».
- C23 · Dépôt d'une pièce refusé, place pleine : Remplace le C23 du relevé (« Stock », qui n'existe plus) : SARL Boulangerie des Quais, place 998,4 Mo sur 1 Go, pièce de 4,2 Mo d'une facture d'achat refusée : « Votre place de 1 Go est pleine : ajoutez « Stockage » pour déposer ce fichier. » avec « Ajouter cette fonction » ; l'achat se valide sans sa pièce, marqué « pièce du fournisseur manquante ».
- C24 · « À faire » : place des fichiers à 80 % : Remplace le C24 du relevé : SARL Boulangerie des Quais, « Vos fichiers déposés occupent 812 Mo sur 1 Go. » avec « Ajouter « Stockage » » pour le propriétaire ; l'administrateur le voit sans bouton.
- C25 · « Trésorerie » sans « TVA en temps réel » : Banque, espèces, factures à encaisser, sans TVA estimée ni échéance de CA3.
- C27 · Charge en attente de sa pièce, place pleine : SARL Boulangerie des Quais : la charge reste « À valider » : « Sans sa pièce, cette charge ne se valide pas. »

Données fixes : E24.1 : SAS Brasserie du Quai, validée le 06/12/2027, les neuf fonctions, 2 établissements dont 1 compris, 3 comptes dont 1 compris : 109,00 € HT, TVA 21,80 €, 130,80 € TTC par mois ; première facture du 06/12 au 31/12 : 91,42 € HT, TVA 18,28 €, 109,70 € TTC. Aucune caisse n'est proposée ni comptée à la validation : chaque établissement a la sienne, dans le forfait.

## CARTE-8 · Cabinet (côté société) et espace de l'éditeur (23 pages)

L'invitation d'un cabinet, la société sans « Votre comptable », et l'espace de l'éditeur. Les pages de l'abonnement du cabinet lui-même attendent sa page dédiée (section suivante).

Pages existantes :

- `images-module-13/N13.5-invitation-du-cabinet-votre-abonnement-commence-sans-la-complete.html` : Devient « sans « Votre comptable » » : fonctions prises, invitation en attente jusqu’à « Votre comptable » ; montants à recalculer.
- `images-module-13/N13.5-invitation-du-cabinet-votre-abonnement-commence.html` : Fonctions prises avec leur prix, plafond ; montants à recalculer.
- `images-module-13/N13.5-invitation-du-cabinet.html` : Choix des fonctions, « Votre comptable » cochée d’office, sans elle l’invitation attend ; « de 30 à 480 », « plus de 500 » ; montant à recalculer.
- `images-module-24/N24.14-a-faire-cabinet-attend-votre-lien.html` : « … est dans « Votre comptable ». » ; bouton « Ajouter « Votre comptable » ».
- `images-module-24/N24.14-changer-votre-formule-prendre-la-complete.html` : Fenêtre des fonctions avec « Votre comptable » cochée ; « En enregistrant, vous ajoutez « Votre comptable », et l’invitation devient votre lien » ; montants à recalculer.
- `images-module-24/N24.14-dossiers-invitation-en-attente.html` : « … dans « Votre comptable », que PILIQI lui coche d’office ».
- `images-module-24/N24.14-mon-cabinet-sarl-boulangerie-quais-avec-lien-ne.html` : « Vous avez ajouté « Votre comptable » : … » ; « à l’ajout de « Votre comptable » ».
- `images-module-24/N24.14-refuser-l-invitation-fenetre.html` : « … attend que vous ajoutiez « Votre comptable »… Votre abonnement ne change pas. »
- `images-module-1d/images-module-24-R24.1-inviter-sur-piliqi-qui-paie.html` : « le lien avec votre cabinet est dans « Votre comptable », que PILIQI lui coche d’office ».
- `images-module-24/R24.1-dossiers-invitations-envoyees-qui-paie.html` : « le lien avec votre cabinet est dans « Votre comptable », que PILIQI lui coche d’office ».
- `images-module-25/N25.16-virement-recu.html` : Montants à recalculer ; aucune formule nommée dans les colonnes.
- `images-module-25/N25.16-vue-du-mois.html` : Montants à recalculer ; aucune formule nommée dans les colonnes.
- `images-module-25/N25.21-ecrire-formule-propre.html` : « Écrire un forfait propre » : « Fonctions comprises » (cases des neuf fonctions, celles de la société cochées d'office, qu'il garde), prix mensuel HT, plafond mensuel HT du devis, factures comprises par mois, prix de la facture au-delà, prix des options, établissements et comptes compris, paiement (chaque mois ou à l'année), date d'entrée en vigueur, pièce (le devis accepté) ; deux opérateurs ; exemple : Logistique Rivage, 190,00 € HT, plafond 230,00 € HT, 800 factures, 0,25 € HT au-delà.
- `images-module-25/N25.21-fiche-abonnement-formule-propre-en-vigueur.html` : « Forfait propre · En vigueur » au lieu de « Formule propre » ; les fonctions qu'il garde, nommées une à une, et son plafond du devis au lieu de « Formule de base : Étendue » ; ses prix ne s'y lisent pas (ils se lisent dans le geste à deux qui l'a écrit et dans « Factures de PILIQI »).
- `images-module-25/N25.21-fiche-abonnement-sans-formule-propre.html` : « Aucun forfait propre » et « Écrire un forfait propre » ; la fiche montre le forfait et les fonctions prises.
- `images-module-25/N25.21-geste-formule-propre-en-attente.html` : « Forfait propre en attente d'approbation » au lieu de « formule propre » ; le récapitulatif nomme les fonctions qu'il garde et son plafond.
- `images-module-25/N25.21-geste-formule-propre-refus-meme-operateur.html` : Même refus, mots « forfait propre » au lieu de « formule propre ».
- `images-module-25/N25.4-fiche-societe-validee-abonnement.html` : « Forfait + [fonctions] · chaque mois », plafond.
- `images-module-25/N25.18-statistiques-jour.html` : Ajouter les fonctions prises, chacune comptée (« moins de 10 » sous 10) ; le reste ne change pas (le relevé n'y voyait rien à changer pour la carte).

Pages nouvelles :

- C14 · Invitation du cabinet : choisir ses fonctions : SARL Boulangerie des Quais : « Votre comptable » cochée d'office, les autres fonctions proposées avec ce qu'elles apportent au cabinet ; total 82,00 € HT par mois avec elle.
- C15 · Désigner un cabinet sans « Votre comptable » : « « Votre comptable » n'est pas dans votre abonnement. » et « Ajouter cette fonction ».
- C15b · Demande de rattachement reçue sans « Votre comptable » : « Ajouter « Votre comptable » et accepter » en un geste, avec la double authentification.
- C16 · Dossier du cabinet : client sans « Charges » : Le cabinet voit ce qu'il ne peut pas faire (valider les charges, préparer la CA3), sans aucun prix du client ; à revoir avec la page dédiée du cabinet.

Données fixes : Boulangerie des Quais sans « Votre comptable » : 67,00 € HT, TVA 13,40 €, 80,40 € TTC par mois, première facture du 06/12 au 31/12/2027 : 56,18 € HT, TVA 11,24 €, 67,42 € TTC ; avec « Votre comptable » : 82,00 € HT, TVA 16,40 €, 98,40 € TTC par mois, première facture 68,76 € HT, TVA 13,75 €, 82,51 € TTC. N24.14-changer-votre-formule-prendre-la-complete devient « Ajouter « Votre comptable » ». N25.21 : « forfait propre » au lieu de « formule propre », « Fonctions de base : celles de l'Étendue » nommées une à une, Logistique Rivage inchangée (190,00 € HT par mois, 800 factures, 1 établissement et 3 comptes compris). N25.4 : « Forfait + 9 fonctions · chaque mois · plafond atteint ». N25.16-vue-du-mois : Mobile Express 000012 320,12 € TTC (au lieu de 308,12 €) et 000010 306,00 € TTC (au lieu de 294,00 €), la différence étant les 2 comptes que la Complète comprenait et que le forfait ne comprend pas ; Maison Ferrand rejetée : 211,70 € TTC (199,70 € dans la maquette, plus 2 comptes en plus, 12,00 € TTC). N25.18 : voir sa consigne ci-dessus.

## Annotations et index à réécrire

L'image de ces pages ne montre aucune formule : seule leur annotation (ou, pour un index, la description d'une page) en cite une. Chacune se réécrit avec la fonction ou le forfait ; l'image ne change pas.

- `images-module-1d/images-module-06-E6.11-paiement-en-ligne-choisi.html` : « dans la Complète » devient « avec « Paiement par lien » ».
- `images-module-1d/images-module-06-E6.11-paiement-en-ligne-sans-compte-stripe.html` : « dans la Complète » et « hors de la Complète, il ne se montre pas » deviennent « avec « Paiement par lien » » et « sans « Paiement par lien », il ne se montre pas » ; « la société a la Complète » devient « la société a « Paiement par lien » ».
- `images-module-11/N11.14-bilan-d-ouverture-apres-le-micro.html` : « état illustratif dans la Complète » devient « état illustratif avec « Comptabilité » ».
- `images-module-11/N11.15-faire-r-lemoine-sans-rappel-formules-passage-ree.html` : « jusqu'au passage à la Complète » devient « jusqu'à l'ajout de « Comptabilité » ».
- `images-module-1d/images-module-05-E5.9-prix-de-vente.html` : la remise de fidélité « dans les formules qui l'ont » devient « dans le forfait ».
- `images-module-1d/images-module-05-E5.9-prix-de-vente-lecture-seule.html` : « dans les formules qui l'ont » devient « dans le forfait ».
- `images-module-1d/images-module-05-E5.4-liste-achats.html` : « (le bon de commande est dans chaque formule) » devient « (le bon de commande est dans le forfait) ».
- `images-module-1d/images-module-05-E5.4-liste-achats-lecture-seule.html` : même consigne : le bon de commande est dans le forfait.
- `images-module-1d/images-module-05-E5.4-liste-achats-vide.html` : « (le bon de commande est dans chaque formule) » devient « (le bon de commande est dans le forfait) ».
- `images-module-07/N7.15-guichet-unique-oss.html` : le guichet unique est dans le forfait ; « là où la formule l'a, depuis la page « TVA » » devient « avec « TVA en temps réel », depuis la page « TVA » ».
- `images-module-1d/images-module-07-E7.9-tva-de-la-societe-guichet-unique.html` : « là où la formule a la page « TVA » » devient « avec « TVA en temps réel » ».
- `images-module-24/N24.11-societe-invitee-par-son-cabinet.html` : « la Complète choisie d'office » devient « « Votre comptable » cochée d'office » ; le bloc retiré se dit « Vos fonctions » et le renvoi « Changer vos fonctions et vos options ».
- `images-module-05/index.html` : la vignette de N5.13-proposer-depuis-le-stock-bas-formule-legere se retire avec la page (CARTE-7) ; « les trois formules d'arrondi » (F5.6) parle du calcul d'un prix et reste.
- `images-module-11/index.html` : chaque description qui cite une formule se réécrit avec « Comptabilité » ou le forfait, comme les pages qu'elle décrit.
- `images-module-13/index.html` : « le compte et la formule », « avec la Complète ou sans elle », « abonnement sans la Complète » et « une autre formule que la Complète » se disent avec « Votre comptable » (« avec « Votre comptable » ou sans elle »), comme les pages N13.5 (CARTE-8).
- `images-module-24/index.html` : chaque description qui cite une formule ou ses prix (dont « Le prix de la formule Complète passe à 84,00 € » et « 877,20 € HT … au lieu de 1 032,00 € HT ») se réécrit avec le forfait, les fonctions et les montants des pages qu'elle décrit (CARTE-2 à CARTE-6).
- `images-module-25/index.html` : chaque description qui cite une formule ou une « formule propre » se réécrit avec les fonctions et le « forfait propre », comme les pages N25 (CARTE-8).

## Pages qui attendent la page dédiée de l'abonnement du cabinet

L'étude W28 (`W28-abonnement/proposition.md`) attend les réponses de l'éditeur : ces pages ne se dessinent pas avec la carte.

- `images-module-1d/images-module-24-N24.1-abonnement-cabinet-espace-du-cabinet.html`
- `images-module-1d/images-module-24-N24.1-abonnement-cabinet.html`
- `images-module-1d/images-module-24-R24.2-accueil-du-cabinet-espace-du-cabinet.html`
- `images-module-1d/images-module-24-R24.2-accueil-du-cabinet-menu-et-a-faire.html`
- `images-module-1d/images-module-25-R25.2-menu-du-cabinet-assistance-de-piliqi.html`
- `images-module-1d/images-module-26-N26.2-maintenance-bandeau-cabinet.html`
- `images-module-1d/images-module-26-N26.3-trop-de-demandes-cabinet.html`
- `images-module-1d/images-module-26-N26.4-connexion-cabinet-perdue.html`
- `images-module-1d/images-module-26-R26.1-menu-du-compte-du-cabinet-informations-legales.html`
- `images-module-1d/images-module-26-R26.1-menu-du-compte-du-cabinet-ouvert.html`
- `images-module-1d/images-module-26-R26.2-carte-de-notification-cabinet-ouverture-de-session.html`
- `images-module-1d/images-module-26-R26.2-carte-de-notification-cabinet-trois-cartes.html`
- `images-module-1d/images-module-26-R26.2-carte-de-notification-cabinet-une-carte.html`
- `images-module-24/N24.1-fenetre-changer-votre-formule-vos-options-cabine-apres.html`
- `images-module-24/N24.1-fenetre-changer-votre-formule-vos-options-cabine.html`
- `images-module-24/N24.1-fenetre-passer-annee-cabinet-exemple-apres.html`
- `images-module-24/N24.1-fenetre-passer-annee-cabinet-exemple.html`
- `images-module-24/N24.1-fenetre-resilier-abonnement-cabinet-exemple-apres.html`
- `images-module-24/N24.1-fenetre-resilier-abonnement-cabinet-exemple.html`
- `images-module-24/N24.1-onglet-factures-piliqi-cabinet-exemple.html`
- `images-module-24/N24.1-retrait-invitation-envoyee-cabinet-confirmation-apres.html`
- `images-module-24/N24.1-retrait-invitation-envoyee-cabinet-confirmation.html`
- `images-module-24/N24.2-fenetre-changer-moyen-paiement-cabinet-exemple.html`
- `images-module-26/N26.2-cloche-ouverte-avec-sa-carte-vue-paul-r-membre-c.html`
- `images-module-26/N26.2-menu-compte-ouvert-vu-paul-r-membre-cabinet.html`
- `images-module-26/N26.2-palette-ctrl-k-ouverte-vue-claire-proprietaire-c.html`
- `images-module-26/N26.2-palette-ctrl-k-ouverte-vue-paul-r-membre-cabinet.html`

## Questions du relevé des écrans

Le relevé (`releve-ecrans.json`) numérote ses propres questions ; elles sont retirées du texte des pages ci-dessus. Où chacune est tranchée :

| Relevé | Sujet | Où c'est tranché |
|---|---|---|
| Q1 | Nom du bouton | Règle : « Changer vos fonctions et vos options » |
| Q2 | Compte compris en plus du propriétaire | Décision de l'éditeur : oui |
| Q3 | Arrêt plus tôt d'une année payée | Règle gardée : permis, sans remboursement |
| Q4 | Invitation d'un cabinet | questions.md, Q13 |
| Q5 | Plafond sur la facture | Règle : une ligne par fonction, puis « Plafond de 79 € HT par mois » en négatif, seulement quand un jour compté dépasse 79 € ; questions.md, Q6 |
| Q6 | Fonction ajoutée en cours de mois | questions.md, Q6 |
| Q7 | Message d'une fonction non prise | Règle : « [Fonction] n'est pas dans votre abonnement. » ; questions.md, Q18 |
| Q8 | Au-delà de 500 factures | Règle : forfait propre ; questions.md, Q10 |
| Q9 | Prix fictif annoncé | Sur le plafond, 79 → 84 €, toujours « Prix fictif » (décision de Claude, option recommandée) |
| Q10 | Plafond atteint | Règle : rien n'est ajouté d'office, « 0 € de plus » |
| Q11 | Banque | questions.md, Q7 |
| Q12 | CA3 préparée par le cabinet | questions.md, Q16 |
| Q13 | Fonctions grisées quand elles ne servent pas | questions.md, Q11 |
| Q14 | Client lié sans « Comptabilité » | Règle : « Tenue hors de PILIQI » ; questions.md, Q8 et Q9 |
| Q15 à Q18 | Case « Stock » | Sans objet : le stock est dans le forfait, la case est « Stockage » (questions.md, Q1 à Q3) |

## Pages sans changement

Les autres pages du relevé (`releve-ecrans.json`, action « aucun changement ») ne parlent pas de formule ; elles restent telles quelles. Celles-ci, que le relevé ne changeait que pour la caisse en option, restent aussi telles quelles (la caisse est dans le forfait) :

- `site-public/SP4-caisse-securisee.html` : le relevé y mettait la caisse en option à 20 € HT ; la page ne parle ni de formule ni de prix.
- `site-public/SP5-pour-votre-activite.html` : le relevé y mettait « avec l'option Caisse de l'établissement » ; la page ne parle ni de formule ni de prix.
- `site-public/SP7-securite-et-donnees.html` : le relevé y mettait « de chaque établissement » au lieu de « les archives signées de chaque caisse », un établissement pouvant être sans caisse ; chaque établissement a sa caisse, et la page ne parle ni de formule ni de prix.
