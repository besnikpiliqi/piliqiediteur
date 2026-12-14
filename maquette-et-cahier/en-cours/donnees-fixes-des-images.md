# Données fixes des images

Ce fichier complète les données fixes de la maquette pour les images, sans changer sa base : `maquette/demo/fictif/m01.js` reste tel qu'il est (`nouveau-piliqi.md` l. 15 : « elle ne s'étend plus et reste telle qu'elle est »). Les images de la maquette montrent les comptes et les établissements de cette base, complétés des valeurs ci-dessous (`nouveau-piliqi.md` l. 34 : « Les données fixes des images sont celles de la base arrêtée, que `maquette-et-cahier/en-cours/donnees-fixes-des-images.md` complète sans la changer (cases cochées, activités) »).

Les cases portent leur libellé du référentiel (`maquette/demo/base/referentiels.js`, l. 40-62). Chaque ligne ajoute une case cochée par le propriétaire, une activité cochée, un établissement d'exemple ou un compte que la base n'a pas ; aucune ne retire rien de la base.

Décision de Claude (option recommandée), 14/12/2026.

## Établissements

| Établissement | Base (`m01.js`) | Complété pour les images | Règle |
|---|---|---|---|
| Montreuil · Croix-de-Chavaux (MTR), SAS Mobile Express | activité « Revente d'articles » (l. 98) | activités « Revente d'articles » et « Objets d'occasion » | `ecrans.md` l. 69 : le menu d'un établissement ne montre les écrans d'une activité que s'il l'a cochée ; les images de Montreuil montrent « Livre de police » et les rachats d'occasion |

## Établissements d'exemple

Les images d'une activité ou d'un territoire que la base n'a pas pour SAS Mobile Express montrent un établissement d'exemple de cette société, comme le fait la maquette unique (E8.1 à E8.11 : « Vannes · Hôtel du Golfe », « Rennes · Rénovation »). Chacun garde partout le même nom et le même code ; son responsable montré est H. Perrin (« Responsable de l'établissement <nom> »), comme dans la maquette unique, et son menu est celui du responsable (`comptes-et-equipe.md` l. 50) pour les activités de l'établissement (`ecrans.md` l. 69).

| Nom | Code | Territoire ou activité |
|---|---|---|
| Vannes · Hôtel du Golfe | VGO | Hébergement, et « Revente d'articles » |
| Rennes · Rénovation | RRN | Chantiers, et « Revente d'articles » |
| Lorient · Location | LOR | Location, et « Revente d'articles » |
| Lyon · Presqu’île | LYP | Restauration, et « Revente d'articles » |
| Nantes · Commerce | NCO | Revente d'articles |
| Saint-Denis · Centre | SDE | La Réunion |
| Marigot · Rue de la République | MAR | Saint-Martin |
| Cayenne · Centre | CAY | Guyane |
| Ajaccio · Cours Napoléon | AJA | Corse |

Une image qui montre un établissement d'exemple sous le code ou le nom d'un autre (« Marigot · Rue de la République » sous « MOBILE EXPRESS · MTR », « Cayenne · Place des Palmistes ») s'aligne sur ce tableau (« Données fixes »).

Vannes, Rennes, Lorient et Lyon · Presqu’île ont aussi coché « Revente d'articles » : leurs menus gardent « Achats » et « Prix de vente », comme dans leurs images (`ecrans.md` l. 69 et l. 99 ; `societe-et-etablissements.md` l. 111 et l. 119). Les écrans de leur création (E8.8, F8.2) montrent le moment où leur première activité se coche ; « Revente d'articles » s'y ajoute ensuite.

Cabinet Exemple a, en plus de son siège « Cabinet Exemple · Lyon 2e » (CAB, SIRET 009 900 119 00018, sans activité, `m01.js` l. 107), un second établissement d'exemple, « Cabinet Exemple · Lyon 7e » (code LY7, SIRET 009 900 119 26328, sans activité, ouvert tout le mois), que montrent R13.5 et les fiches des membres (N13.1, N13.3) ; la page « Abonnement » du cabinet (N24.1) compte donc ses deux établissements.

## Comptes

| Compte | Base (`m01.js`) | Cases cochées en plus pour les images | Règle |
|---|---|---|---|
| H. Perrin, responsable de Montreuil | aucune case en plus (l. 125) | « Documents : télécharger les documents par période (ZIP ou CSV) », « Charges : ajouter (déposer leurs pièces et écrire leurs chiffres, sans les valider) » | `comptes-et-equipe.md` l. 50 (le téléchargement des documents par période, que seul le propriétaire lui coche) ; l. 58 (« Charges : ajouter », cochée par le propriétaire à un responsable) ; `emails-audit-fichiers.md` l. 70 |
| T. Girard, vendeur de Vincennes | « Livre de police : inscrire un rachat » (l. 126) | « Avoirs : voir » | `comptes-et-equipe.md` l. 55 (le propriétaire coche toutes les autorisations) et l. 56 (pour un vendeur, le rôle n'est qu'un modèle) |
| R. Diallo, vendeur de Montreuil | modèle du vendeur seul (l. 129) | « Avoirs : voir » | `comptes-et-equipe.md` l. 55 et l. 56 |
| L. Robin, observatrice de Nantes | modèle de l'observateur seul (l. 134) | « Avoirs : voir », « Paiements : voir », « Clôture de caisse : voir celles de toute l’équipe », « Caisse sécurisée : consulter le registre et exporter le journal des événements » | `comptes-et-equipe.md` l. 55 et l. 56 ; `caisse-et-clotures.md` l. 83 (« Les caisses » pour qui voit les relevés de toute l'équipe) |
| L. Fontaine, administratrice de tous les établissements de SAS Mobile Express | « Établissements », « Responsables », « Paramètres de la société », « Accès » (l. 38-40 et 124) | « Documents : télécharger les documents par période (ZIP ou CSV) », « Charges : ajouter (déposer leurs pièces et écrire leurs chiffres, sans les valider) » | `emails-audit-fichiers.md` l. 70 (le propriétaire coche le téléchargement compte par compte) ; `comptes-et-equipe.md` l. 58 (« Charges : ajouter », cochée par le propriétaire à un administrateur) ; ses images montrent « Télécharger les documents » (133) et « Charges » (125) |
| M. Joseph, responsable de Lyon (Maison Ferrand) | « Documents : télécharger les documents par période (ZIP ou CSV) » (l. 137) | « Charges : ajouter (déposer leurs pièces et écrire leurs chiffres, sans les valider) » | `comptes-et-equipe.md` l. 58 ; `charges-et-tva.md` l. 12 (« Charges de l'établissement » pour un responsable) |
| Claire D., propriétaire de Cabinet Exemple | « Je vends moi-même ici » non cochée à Cabinet Exemple · Lyon 2e (l. 107 et l. 143) | « Je vends moi-même ici » à Cabinet Exemple · Lyon 2e : elle y émet les factures d'honoraires du cabinet (N17.5) | `comptes-et-equipe.md` l. 33 et l. 34 ; `cabinets.md` l. 53 ; `production-comptable-du-cabinet.md` l. 27 |

## Comptes que la base n'a pas

Les images montrent aussi des comptes que la base n'a pas. Chacun garde partout le même nom, la même société, le même rôle, la même portée et les mêmes cases, ceux-ci ; un compte qui n'est pas dans ce tableau garde ceux de ses images (`nouveau-piliqi.md` l. 34).

| Compte | Société | Rôle et portée | Cases cochées par le propriétaire | Page de référence ou image qui le montre |
|---|---|---|---|---|
| A. Bernard | SAS Mobile Express | Administrateur de tous les établissements | « Gérer les fournisseurs de la société » | N20.4, N23.5 |
| A. Morel | SAS Mobile Express | Administrateur d'une sélection : Montreuil · Croix-de-Chavaux, Vincennes · Château | « Gérer les fournisseurs de la société », « Charges : ajouter », « Paie », « Documents : télécharger les documents par période (ZIP ou CSV) » | REF-4 (C21b.2), N4.1, N4.2, N10.6, F11.4 |
| C. Lemoine | SAS Mobile Express | Administrateur d'une sélection : Paris 11e · Oberkampf, Montreuil · Croix-de-Chavaux | « Paie », « Charges : ajouter », « Plateforme agréée : suivre », « Documents : télécharger les documents par période (ZIP ou CSV) » | F1.1, E21.3, N21.1, N22.1, N24.1 |
| Jean P. | SARL Troc Multimédia | Expert-comptable de la société (déclaré), qui tient la comptabilité | tous les partages et le téléchargement des documents par période | REF-5 |
| S. Marchetti | SAS Maison Ferrand | Expert-comptable de la société (déclaré) | ses partages | P10, P10-v2 |
| C. Morel | SAS Mobile Express | Observateur de Montreuil · Croix-de-Chavaux | modèle de l'observateur | F7.5 |
| Y. Bernard | SAS Lebrun Mobile | Responsable de Lyon 3e · Guillotière | aucune | E3.1 |
| R. Lambert | SAS Atelier Morel | Administrateur de tous les établissements | celles de ses images | F15.7, F17.22, F18.9, F21b.2 |
| A. Roux | SAS Atelier Morel | Administrateur de tous les établissements | celles de ses images | N17.7 |
| N. Bernard | SAS Atelier Morel | Administrateur de tous les établissements, sans « Paie » | celles de ses images | F21.3-E18.3, E18.3-remunerations-correction-acces, E24.2 |
| C. Perrin | SARL Troc Multimédia | Administrateur de tous les établissements | « Paie », « Paramètres de la société », « Charges : ajouter (déposer leurs pièces et écrire leurs chiffres, sans les valider) », « Documents : télécharger les documents par période (ZIP ou CSV) » | N18.4, F21b.1-N18.4 |
| Paul R., Inès B., Sarah V., Marc L., L. Garnier | Cabinet Exemple | Membres du cabinet, avec les rôles de dossier de `images-module-13/R13.4-equipes-des-dossiers` (Paul R. : chef de mission, et signataire du dossier 0641 ; Sarah V. : gestionnaire de paie des dossiers 0427, 0641, 0655 et 0702) | autorisations d'établissement du cabinet : aucune | REF-12 |
| R. Lemoine | EI Atelier Lemoine | Propriétaire | — (propriétaire) | C11.6, N11.13 |
| B. Lacroix | SAS Librairie Vasseur | Administrateur | celles de ses images | VS1 (images-module-2c) |
| M. Brunet | SAS Ferme du Val | Propriétaire | — (propriétaire) | E10.3-tva-remboursement-forfaitaire-agricole |
| S. Carpentier | SAS Domaine des Cèdres | Propriétaire | — (propriétaire) | E10.3-tva-simplifie-agricole |

## Ce que ces lignes changent dans les images

- Montreuil montre « Livre de police » et les écrans des objets d'occasion à qui y a la case ; 11 images qui ne donnent que « Revente d'articles » dans la liste de ses activités s'alignent : E9.12 (2 images), C19.12, E19.10 (2), E19.9 (2), F19.1, N19.10 (3).
- H. Perrin voit « Charges de l'établissement » et « Télécharger les documents » ; la cellule « Autorisations » de E22.8 donne ses deux cases.
- T. Girard, R. Diallo et L. Robin voient « Avoirs » ; L. Robin voit aussi « Paiements », « Les caisses », « Clôtures de caisse » et « Caisse sécurisée ». La case « Avoirs : voir » de T. Girard se coche dans B-autorisations-vendeur-occasion.
- M. Joseph voit « Charges de l'établissement ».
- L. Fontaine voit « Télécharger les documents » et « Charges ».
- Claire D. voit « Caisse » dans le panneau de Cabinet Exemple · Lyon 2e, qui n'a, du groupe « Achats », que « Factures d'achat », réduite à son onglet « Reçues », et n'a pas « Prix de vente » (`ecrans.md` l. 99 ; `facture-electronique.md` l. 37) ; les pages de l'espace du cabinet écrivent partout « Cabinet Exemple · Lyon 2e », code CAB.
- Les menus de Vannes, Rennes, Lorient et Lyon · Presqu’île ne changent pas.
- Les dossiers 0427 Atelier Morel, 0641 Mobile Express, 0655 Troc Multimédia et 0702 Maison Ferrand ont la paie dans leur lettre de mission, Sarah V. en étant la gestionnaire de paie (R13.4) ; la lettre de mission de 0633 Lebrun Mobile ne la prévoit pas (R18.1-onglets-lettre-de-mission-sans-paie).
- C. Perrin, N. Bernard et A. Roux, administrateurs de tous les établissements, voient « Mon cabinet » en lecture, jamais « Cabinet comptable » ; l'en-tête de C. Perrin est « Administrateur · SARL Troc Multimédia ».
- SARL Troc Multimédia (Jean P.) et SAS Maison Ferrand (S. Marchetti), dossiers liés de Cabinet Exemple (R13.4), ne montrent leur expert-comptable déclaré que dans un état où elles n'ont pas de cabinet lié : aucune image ne montre à la fois l'expert-comptable déclaré et le lien avec Cabinet Exemple (`cabinets.md` l. 68).
- T3-transmission-acceptee et VS3-verification-propriete-transmise (images-module-2c et images-remises-p1-p2) montrent l'état après une transmission de la propriété : L. Fontaine, propriétaire de SAS Mobile Express, C. Marchand, propriétaire de SAS Brasserie du Quai, N. Lebrun, propriétaire de SAS Lebrun Mobile par transmission depuis le 09/12/2027 ; toute autre image montre SAS Mobile Express et SAS Brasserie du Quai avant elle, avec leur propriétaire S. Haddad et É. Garnier (`comptes-et-equipe.md` l. 97).
- SAS Mobile Express ne montre son expert-comptable déclaré, C. Martin, que sur C11.1 (2 images) et C11.3, dans un état où elle n'a pas de cabinet lié ; toute autre image la montre liée à Cabinet Exemple (dossier 0641, R13.4) (`cabinets.md` l. 68).
- SARL Troc Multimédia déclare Jean P. (Cabinet Voisin) le 15/02/2027, après sa validation du 03/02/2027 ; les images où il est déclaré sont du 03/12/2027 (N18.5 : état illustratif du 13/12/2027) ; dans l'état d'après (E16.1-comptabilite-apres-retrait-de-la-declaration, N15.4-anciens-echanges), le propriétaire a retiré la déclaration le 31/12/2027 ; tant qu'elle court, aucune image ne lui donne de date de fin (`cabinets.md` l. 111 et l. 118).
- Les pages de vérification de images-remises-p1-p2 (V2, V5, V7 et VS1, hors VS1-verification-administrateur-valide) et leurs pages à part de images-module-1d montrent SAS Lebrun Mobile et SAS Mobile Express dans des états illustratifs d'avant leur validation, dates comprises ; toute autre image les montre validées (`m01.js` l. 50). Sur V5-nouveau-courrier-v2, V7-depot-de-pieces-v2 et les VS1, le courrier va à leur représentant légal, au siège : N. Lebrun, 48 cours Gambetta, 69003 Lyon ; S. Haddad, 112 rue Oberkampf, 75011 Paris (`m01.js` l. 66 et l. 70).
- Les factures d'honoraires de Cabinet Exemple sont des factures de Cabinet Exemple · Lyon 2e, numérotées dans sa série « FAC » de l'année : « FAC-CAB-2027-000289 », jamais « FAC-LYS-… » (`documents-de-vente.md` l. 33 ; ligne 35).
- Les tests arrêtés de la maquette (`tests/auts.js`, `tests/gestes-montres.js`, `tests/livre.js`, `tests/occasion.js`, `tests/comptes.js`, `tests/etab-routes.js`) ne se relancent pas et ne changent pas.
- Comptabilité d'une société « Tenue dans PILIQI » : les comptes de la liste de PILIQI, sans les zéros d'un plan à six chiffres (401, 421, 431, 437, 4421, 44566, 5115, 512, 530, 607, 615, 6226, 627, 6278, 6411, 6451, 6453, 707), sous l'intitulé du PCG ; la TVA collectée en métropole continentale à 20 % s'écrit « 44571120 TVA collectée, métropole continentale, taux 20 % », TVA sur la marge comprise (QM37, option a) ; la clôture du jour s'écrit au journal « CA-ESP-<code> », tous modes réunis, son ticket Z pour pièce (QM38, option a) ; journaux de `comptabilite.md` l. 50 (`VT-<code>`, `AC-<code>`, caisses `CA-…-<code>`, `CH`, `BQ01`, `TV`, `OD`, `IN`, `AN`) ; le paiement d'un rachat a son écriture à part, juste au-dessus du rachat (QM42, option a).
- Plan standard de Cabinet Exemple (dossiers « Tenue par mon cabinet ») : comptes de six chiffres, sauf le compte d'attente 4711 ; 445710 TVA collectée (20 %), 512000 Banque principale, 530000 Caisse ; journaux de `comptabilite.md` l. 50 (`production-comptable-du-cabinet.md` l. 17, l. 18 et l. 23).
- « Achats consommés » : SARL Troc Multimédia « Marchandises neuves et objets d'occasion revendus » ; SAS Mobile Express « Téléphones, accessoires et pièces revendus ».
- Dépôt-vente de Troc Multimédia, vente du 21/11/2027 : prix 1 120,00 € TTC, somme due au déposant 784,00 €, marge 336,00 € TTC, TVA de la marge 56,00 € ; facture d'achat « Créée par le dépôt-vente » du 21/11/2027 (AC-NTE, 607 au débit, 401 du déposant au crédit, 784,00 €).
- Honoraires de novembre de SAS Lebrun Mobile : facture FAC-CAB-2027-000290 du 18/11/2027, son écriture datée du 18/11.
- Inès B. est dans l'équipe de sept dossiers : 0427, 0512, 0633, 0641, 0655, 0702 et 0731 (lien terminé).
- R16.5-ecritures-copie-au-rattachement et N15.4-rattachement-au-cabinet montrent des états illustratifs, hors de l'histoire de SARL Troc Multimédia et de Jean P. écrite plus haut (QM41, option a).
- SARL Troc Multimédia, décembre 2027 (page à part E16.1 après le retrait ; QM40, option a) : chiffre d'affaires de décembre 31 840,00 € HT, 373 400,48 € pour 2027 ; au 31/12, achats consommés 250 170,00 €, services extérieurs 48 860,56 €, salaires et charges sociales 61 404,00 €, charges financières 190,00 €, résultat provisoire 12 775,92 €, trésorerie 9 536 €, clients à encaisser 0 €, fournisseurs à payer 5 256 € ; les dix dernières écritures de décembre sont celles de `etudes/menus-ecarts-h.md` (« Lignes à ajouter aux données fixes », point 8), dont le rachat n° 2027-851 du 28/12/2027 (console PlayStation 5, 210,00 €, payé en espèces).
- SAS Lebrun Mobile, vente sur place de marché en ligne : facture FAC-LYN-2027-000400 du 24/11/2027, un téléphone d'occasion vendu sous le régime de la marge, 329,00 € TTC (la suivante de FAC-LYN-2027-000399, du même jour) ; les six ventes de la place de marché du 16 au 30/11/2027 ont chacune leur facture de 329,00 € (1 974,00 € en tout) et leur écriture au journal VT-LYN ; la comptabilité de Lebrun Mobile compte 143 écritures pour 2 024 418,73 € au débit.
- Honoraires de novembre de SAS Atelier Morel : facture FAC-CAB-2027-000289 du 18/11/2027, 890,00 € HT, TVA 178,00 €, 1 068,00 € TTC, échéance 25/12/2027 ; au dossier 0427, « 18/11 CH · Proposée par PILIQI, validée par Inès B. » : 622600 Honoraires 890,00 et 445660 TVA déductible sur autres biens et services 178,00 au débit, 401000 Fournisseurs · Cabinet Exemple 1 068,00 au crédit.
- Dossier 0427, brouillon n° 117 du 02/12/2027 (QM45, option a) : « Indemnités kilométriques de novembre · J. Morel », saisi par Inès B., « Pièce à indiquer » : 625100 Voyages et déplacements 1 260,00 au débit, 455000 Associés · comptes courants · J. Morel 1 260,00 au crédit. Menuiserie Fabre n'a qu'une facture, MF-0412 du 26/11/2027 (1 050,00 € HT, 210,00 € de TVA, 1 260,00 € TTC), charge déposée par la société, payée par le chèque n° 0004471 du 29/11/2027 et lettrée ; « FA-2027-0912 » n'existe pas. Au 03/12/2027, fournisseurs de 0427 : 401000 8 688,00 €, 404000 22 200,00 €, 30 888,00 € à payer.
- Atelier Morel · Grands Champs (ATM) n'a que l'activité « Chantiers » : ni facture d'achat ni journal AC-ATM (QM46, option a). Quincaillerie Martel QM-5631 (186,50 € HT, 37,30 € de TVA, 223,80 € TTC) est une charge, au journal CH du dossier 0427, proposée par PILIQI et validée par Paul R. : 606300 Fournitures d'entretien et de petit équipement 186,50 et 445660 37,30 au débit, 401000 Fournisseurs · Quincaillerie Martel 223,80 au crédit.
- Dossier 0702 Maison Ferrand, « Tenue par mon cabinet » (QM51, option a), sans signataire au 03/12/2027 ; ses validations de novembre sont d'avant la perte du signataire. Exercice 2027 : 164 écritures, 1 386 902,57 € au débit, 1 brouillard, 163 validées, aucune extourne. Écritures montrées : brouillon n° 77 du 03/12 « Reclassement des frais de transport de novembre », Paul R. (624100 Transports sur achats 480,00 au débit, 607000 Achats de marchandises 480,00 au crédit) ; facture FAC-LYO-2027-000812 du 29/11/2027, Traiteur Bellecour, vins de la cave (411000 1 266,00 ; 707000 1 055,00 ; 445710 211,00) ; facture d'honoraires FAC-CAB-2027-000292 du 18/11/2027, 780,00 € HT, 156,00 € de TVA, 936,00 € TTC ; facture d'achat DTD-2027-118 du 16/11/2027, Domaine des Terres Dorées, Lyon · Les Halles (607000 3 000,00 ; 445660 600,00 ; 401000 3 600,00) ; les trois dernières proposées par PILIQI et validées par Inès B.
- Dossier 0427, comptabilité vue par Sarah V., assistante, le 03/12/2027 : les écritures de R16.5 (117 écritures, 4 348 431,41 € au débit, 3 brouillards, 113 validées, 1 extournée) et l'honoraire de la ligne 99.
- SAS Lebrun Mobile, exercice 2026 (QM50, option a) : premier exercice dans PILIQI, ouvert à la validation du 12/01/2027, clos le 20/02/2027 ; aucune écriture générée ; « 29/12/2026 OD Ventes de la caisse du 22 au 29/12/2026 (caisse d'avant PILIQI) », pièce : relevé de caisse n° 52, fichier joint, saisie et validée par Inès B. : 530 8 112,00 au débit, 707 6 760,00 et 44571120 1 352,00 au crédit.
- Tickets Z du 21/11/2027 (QM44, option a ; un Z par jour, dimanches compris, numéroté dans l'année) : Z-NTE-2027-0276, clôture de Troc Multimédia de 3 468,80 € TTC (530 416,26 ; 5115 3 052,54 ; 707 3 086,33 ; 44571120 382,47), dont la vente de l'objet du dépôt-vente (ligne 93) ; premier Z de NTE le 19/02/2027 ; remise de carte du 22/11/2027 « Remise carte bancaire de la clôture du 21/11/2027 · Z-NTE-2027-0276 », 3 052,54 € (512 au débit, 5115 au crédit). Z-LYN-2027-0313, clôture de Lebrun Mobile · Lyon 3e · Guillotière de 9 434,00 € TTC ; premier Z de LYN le 13/01/2027.
- Dossier 0633, écriture de paie de novembre 2027 (« PA-11 », brouillard, 7 616,00 €) : saisie par Inès B. ; Sarah V. n'a aucun rôle dans 0633.
- Fiche du dossier 0655 vue par Inès B. (R16.2) : prochaines obligations au 03/12/2027 : DSN de novembre et cotisations sociales, 15/12, 1 836 € ; acompte d'impôt sur les sociétés n° 4, 15/12, sans montant (les acomptes versés couvrent l'impôt estimé) ; CFE 2027 (solde), 15/12, sans montant ; TVA du 4e trimestre (CA3), 19/01/2028, estimation 1 463 €.
- SARL Troc Multimédia au 30/11/2027 : résultat provisoire 11 470,64 € (tuile 11 471 €), soit 341 560,48 − 228 840,00 − 44 788,84 − 56 287,00 − 174,00 ; avec décembre (ligne 97, 1 305,28 €), 12 775,92 € au 31/12.
- SAS Mobile Express : les rachats 2027-304, 305, 306, 312, 313, 314, 315, 320 et 321 sont de Montreuil · Croix-de-Chavaux (ligne 13), chacun avec sa facture d'achat « Créée par le livre de police » ; 2027-306 est une tablette (« Tablette iPad 9e génération · 64 Go · violet »).
- Impôt sur les sociétés 2027 de SARL Troc Multimédia (QM49, option a) : estimation du 02/12/2027, remise par Cabinet Exemple quand Troc lui est liée, notée par Jean P., expert-comptable déclaré, quand Troc l'a déclaré : impôt 1 133 €, acomptes versés 1 830 €, solde estimé −697 € au 15/05/2028.
