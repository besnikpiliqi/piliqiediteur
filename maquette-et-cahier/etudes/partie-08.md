# Étude de complétude · partie 8 : activités des établissements (restauration, hébergement, chantiers, location)

Faite le 10/12/2026 sur la maquette de la branche `claude/sauvegarde-maquette-cahier` (lue sans rien modifier) :
- les écrans de la partie 8 selon `PARTIES-ET-ECRANS.md` : aucun (la ligne de la partie 8 n'en a pas) ; les points discutés D7 et D8 de `PARTIES-ET-ECRANS.md`, qui renvoient à la partie 8 les mentions d'assurance des chantiers (066) et la nuitée, la taxe de séjour et les chantiers (067) ;
- les images 067 (Créer Facture), 004 (caisse), 071 (Nouveau service) et 100 (Identité et paramètres fiscaux), vues ;
- les écrans d'autres parties qui portent une donnée de la partie 8 : 066 (Créer Devis), 030 et 043 (caisse de VIN et de LYO), 070 (Nouveau produit), la création d'un établissement (`en-cours/images-module-1`), 011 et 050 (clôtures), 010, 036 et 049 (relevés de caisse), 001, 028 et 040 (tableau de bord), 014, 053 et 108 (téléchargements), 025 et 063 (Factures et devis), les fiches d'une facture, d'un ticket et d'un avoir, l'espace du cabinet, lus par leur code pour cette seule donnée ;
- le code : `maquette/demo/app-m1.js` (`ACTIVITES_M1`, `activitesProposees`), `app-real3.js` (`pgSocId`, section « Assurance professionnelle »), `app-etab2.js` (fiche d'un service, case « Lieu fixé par la loi »), `app-vente.js` (`pgVenteForm`), `app-core.js` (espace du cabinet : Z de caisse d'un hôtel-restaurant, taxe de séjour au compte 467100, échéance « Taxe de séjour du 4e trimestre ») ;
- le cahier : `cahier/2-base-de-donnees` (`etablissements` et ses quatre booléens d'activité, `numero_enregistrement_hebergeur`, `etablissements_activite_gardee_par_ses_documents`, le référentiel des autorisations, `paniers_caisse`, `factures`), `cahier/4` (entrées D4, D5, D6, D7, D8, R1, R3, R57, R61, R62, S20, Q2, textes que personne n'a pu relire, tableau récapitulatif), `cahier/5-plan-de-construction.md` (lots L30 à L33), `PLAN-BASE-DANS-LE-NAVIGATEUR.md` (module 8), `ETUDE-TYPES-D-ACTIVITE.md`, `LOIS-COLLECTIVITES-D-OUTRE-MER.md` ;
- les règles `prix-et-tva.md`, `documents-de-vente.md`, `paiements-et-avoirs.md`, `caisse-et-clotures.md`, `charges-et-tva.md`, `tva-exigible-et-regimes.md`, `facture-electronique.md`, `tableau-de-bord.md`, `emails-audit-fichiers.md`, `societe-et-etablissements.md`, `catalogue.md`, `territoires-et-ventes-hors-de-france.md`, `comptes-et-equipe.md`, `isolation-et-lectures.md`, `ecrans.md`, `outillage.md` ;
- les études des parties 3 à 7, dont les décisions, les questions et les défauts ne se refont pas ici ; le modèle de l'étude : `etudes/partie-07.md` et `etudes/partie-06.md`.

Numéros des écrans : l'étude suit la numérotation de la galerie, celle de la première table de `PARTIES-ET-ECRANS.md`, comme les études des parties 6 et 7. La partie 8 n'a aucun écran à elle : tout ce qu'elle montre se dessine (N8.1 à N8.12) ou s'ajoute aux écrans d'autres parties (E8.1 à E8.12). Les points discutés D7 et D8 de `PARTIES-ET-ECRANS.md` se citent toujours avec ce fichier, jamais « D7 » seul.

Repères utilisés dans tout le texte :
- M8.1 à M8.60 pour les manques ;
- D1 à D8 pour les nouvelles décisions de droit, à numéroter par le coordinateur dans `cahier/4` ; une entrée qui existe déjà dans `cahier/4` se cite toujours avec son fichier : « cahier/4 · D5 », « cahier/4 · R1 », jamais un « D5 » seul ; une décision d'une autre étude se cite avec elle : « D4 de l'étude de la partie 7 » ;
- Q8.1 à Q8.8 pour les questions à l'éditeur ;
- N8.1 à N8.12 pour les écrans nouveaux à dessiner (N8.11 et N8.12 selon Q8.3 et Q8.2) ;
- E8.1 à E8.12 pour l'analyse des écrans existants, qui ne se redessinent pas (décision de l'éditeur du 09/12/2026) : chaque entrée ne liste que ce qui leur manque ;
- F8.1 et F8.2 pour les défauts à proposer à l'éditeur : ce qui est faux, et non manquant, sur un écran existant ;
- C1 à C7 pour les contradictions entre deux textes ;
- [S1] à [S16] pour les sources.

Les parties 9 (facture électronique et e-reporting), 10 (charges et TVA de la société), 11 (tableaux de bord, téléchargements, comptabilité de la société), 14 et 16 (lectures et production comptable du cabinet), 21 (données personnelles et effacements) et 23 (paiement en ligne) restent à part : l'étude dit seulement ce que la partie 8 doit leur préparer (fin de la section 3.4). Les deux autres activités d'un établissement, « Revente d'articles » et « Objets d'occasion », appartiennent aux parties 5 et 12 ; seules les quatre activités de la partie 8 sont étudiées ici.

## 1. En bref

**La partie 8 n'a aucun écran : tout ce que les règles décident pour la restauration, l'hébergement, les chantiers et la location reste à dessiner. Le calcul est bien décidé (taux par territoire, menus et pensions partagés, taxe de séjour nuit par nuit, situations, retenue de garantie, dépôts) ; ce qui manque est ce que la loi demande autour de lui : qui paie la taxe de séjour et quelles taxes additionnelles s'y ajoutent, ce que dit son état, le statut de la location meublée, le texte de la certification des travaux et ses exceptions, l'attestation d'assurance jointe aux devis et aux factures, la réception et l'opposition d'un chantier, la réservation non honorée, et la part du dépôt gardée pour une remise en état, que le BOFiP tient pour taxable.**

- **60 manques :** droit 19 (M8.1 à M8.19), besoins des professionnels 9 (M8.20 à M8.28), écrans et états 9 (M8.29 à M8.37), pour le lot du code 23 (M8.38 à M8.60).
- **Les plus lourds :**
  - la taxe de séjour : personnes domiciliées dans la commune taxées à tort, quatre taxes additionnelles absentes (15 % et 200 % en Île-de-France, 34 % dans trois zones), aucun barème, aucune nature d'hébergement, état fondé sur un article absent de l'édition en vigueur (M8.1 à M8.7) ;
  - la location meublée sans prestations para-hôtelières, exonérée par la loi et mise à 10 % par la règle (M8.8, C7) ;
  - l'attestation d'assurance décennale, que la loi joint aux devis et aux factures (M8.14) ;
  - la part du dépôt gardée pour une remise en état, hors TVA dans la règle, taxable selon le BOFiP (M8.18, C1) ;
  - aucun écran de la partie : taxe de séjour, séjour, chantiers, situations, retenues, contrats, dépôts, attestations (M8.29 à M8.33).
- **8 décisions de droit** (texte prêt pour `cahier/4` en section 4) :
  - D1 · Taxe de séjour : la personne domiciliée dans la commune n'est pas taxée ; six taxes additionnelles proposées par département ; chaque tarif contrôlé au barème de son année ; dix natures d'hébergement ; part d'hébergement seule pour une formule à prix unique.
  - D2 · État et reversement : contenu de L. 2333-34, III ; période du document émis au départ, avoir dans la sienne ; dates de la délibération ; taxe d'une plateforme hors du montant à reverser ; départ furtif signalé au maire.
  - D3 · Meublés et chambres d'hôtes : taux de l'hébergement avec trois des quatre prestations, sinon exonérée ; taxe de séjour due ; numéro de déclaration de chaque meublé.
  - D4 · Réservation non honorée : prix de la prestation réservée, facture « Réservation non honorée » à son taux, sans taxe de séjour ; aucune arrhe.
  - D5 · Certification des travaux : les quatre modèles du BOFiP mot pour mot, datés ; deux mentions pour deux taux ; moins de 1 000 € TTC, urgence, attestation annuelle d'un opérateur, oubli de bonne foi.
  - D6 · Attestation d'assurance décennale déposée par la société, jointe aux devis et aux factures des travaux soumis ; refus sans attestation en vigueur.
  - D7 · Chantier : avenant par devis complémentaire rattaché ; réception avec ou sans réserves ; opposition qui suspend la retenue ; caution et consignation.
  - D8 · Location : excédent d'un dépôt reçu comme acompte taxable ; empreinte de carte jamais un dépôt ; location longue d'un moyen de transport hors de France en limite connue.
- **8 questions pour l'éditeur** (section 5), avec mon choix par défaut :
  - Q8.1 · « Sur place » ou « À emporter » : d'office pour la vente, changeable sur chaque ligne (a).
  - Q8.2 · Tables : une table est un panier mis en attente, nommé, avec une addition provisoire (a).
  - Q8.3 · Note de séjour : un séjour en cours, sans valeur fiscale, facturé au départ (a).
  - Q8.4 · Contrat de location : numéroté et imprimé, loyers préparés à chaque échéance et émis d'un geste (a).
  - Q8.5 · Location de logements : non, limite connue (a).
  - Q8.6 · Planning des chambres : hors de PILIQI, limite connue (a).
  - Q8.7 · Tarifs de la taxe de séjour : proposés depuis le catalogue de la DGFiP, puis confirmés (a).
  - Q8.8 · Lecture seule : l'état et le reversement de la taxe, la réception, l'opposition, la retenue échue et le rendu d'un dépôt continuent (a).
- **Écrans nouveaux à dessiner :** 10 (N8.1 à N8.10), plus 2 selon les questions (N8.11, N8.12).
- **Écrans existants :** 12 entrées analysées (images 004, 067, 071 et 100 vues ; les autres lues par leur code, dont les fiches d'une facture, d'un ticket et d'un avoir en code seul) : 12 incomplètes, aucune complète. Aucun ne se redessine ; on n'y ajoute que ce qui manque.
- **Défauts à proposer à l'éditeur :** 2 (F8.1, F8.2) : aide « Facultative » de l'assurance sans l'exception des chantiers, « Restauration » non proposée à un hôtel ; F6.2 et F6.7 de l'étude de la partie 6 et C8 de l'étude de la partie 4 valent aussi pour 004, 067 et 071 : reprises, non comptées ici.
- **7 contradictions** (C1 à C7) : la part du dépôt gardée pour une remise en état (C1), aucun taux réduit sans certification (C2), l'article R. 2333-51 (C3), un numéro de treize chiffres par établissement (C4), la location de logements dans « Location » (C5), le plan qui interdit au dépôt de payer un loyer (C6), toute nuitée au taux de l'hébergement (C7).
- **Ce qui reste incertain :** la loi n° 71-584 (retenue de garantie), lue à travers la Caisse des dépôts et la FFB ; l'arrêté du modèle d'attestation d'assurance ; le sort de R. 2333-51 (abrogé ou renuméroté, Légifrance non lu) ; le barème de 2026 et les dates de début des taxes additionnelles de 34 % ; les arrêts du Conseil d'État, connus à travers le BOFiP ; les numéros du CIBS qui reprennent au 01/01/2027 les articles 261 D, 279, 279-0 bis et 278-0 bis A du CGI, et le modèle de certification que le BOFiP publiera ensuite ; la loi n° 89-462, art. 22, lue en résumé ; le codage de la situation et de la retenue dans la facture électronique (spécifications externes, partie 9) ; la réservation non honorée d'un restaurant, que les arrêts ne visent pas ; le format du fichier du catalogue des tarifs et du numéro de déclaration d'un meublé.

## 2. Ce qui est complet

La partie 8 est bien décidée sur le calcul : taux de la restauration et de l'hébergement par territoire, menus et pensions partagés, taxe de séjour proportionnelle nuit par nuit, factures de situation, retenue de garantie, acomptes d'un chantier, autoliquidation de la sous-traitance, dépôts de garantie reçus, rendus et gardés. Ce qui manque touche surtout ce que la loi demande autour du calcul (qui paie la taxe de séjour, quelles taxes additionnelles, ce que dit l'état, le texte de la certification des travaux, l'attestation d'assurance jointe, la réception et l'opposition d'un chantier, la réservation non honorée), le statut de la location meublée, et tous les écrans : aucun écran de la partie 8 n'existe.

| Point | Où c'est décidé | Où c'est dessiné | Conformité |
|---|---|---|---|
| Six activités, cochées à la création de l'établissement, proposées d'après son code d'activité ; une case ne se décoche plus dès qu'un document en dépend, ce que la base garantit | `societe-et-etablissements.md` (« Activités de l'établissement ») ; `cahier/2` (`etablissements_activite_gardee_par_ses_documents`) | Création d'un établissement (images du module 1, `ACTIVITES_M1`) | Proposition incomplète pour un hôtel qui sert le petit-déjeuner (F8.2) |
| Restauration : « Sur place » ou « À emporter » sur chaque vente, taux de la métropole continentale, de la Corse et des trois départements d'outre-mer, alcool à part, menu à prix unique partagé au prorata de ses composants | `prix-et-tva.md` (« Restauration ») ; `catalogue.md` ; cahier/4 · D4 et son complément (étude de la partie 6) | 004 sans le mode (E8.1) ; 070 sans les deux taux (M5.38 de l'étude de la partie 5) | CGI, 279, m et n [S7] ; numéros du CIBS cités par la règle relus en résumé [S8] ; le mode par ligne plutôt que par vente est Q8.1 |
| Une ligne « Sur place » est une prestation de services, petit-déjeuner et repas d'un hébergement compris ; les plafonds de la franchise le disent | `prix-et-tva.md`, `tva-exigible-et-regimes.md` ; M16 et M17 de l'étude de la partie 3 | Page du régime de TVA (partie 3) | Règlement d'exécution (UE) n° 282/2011, art. 6, cité par la règle |
| Hébergement : nuitée à 10 % en métropole continentale, à 2,1 % en Corse et dans les trois départements d'outre-mer ; petit-déjeuner et repas « Sur place » ; pension partagée en Corse par la clé du quart | `prix-et-tva.md` (« Hébergement ») ; cahier/4 · D5 | 067 sans nuitée (E8.3) | CGI, 279, a [S7] ; la location meublée sans prestations para-hôtelières est exonérée (D3, C7) |
| Taxe de séjour au réel : tarif voté par catégorie et période sans chevauchement, ou taux de 1 % à 5 % plafonné pour un hébergement non classé, calcul nuit par nuit, arrondis, exonérations de L. 2333-31, ligne « Taxe de séjour » hors TVA et hors chiffre d'affaires | `prix-et-tva.md` (« Sommes hors vente ») ; `documents-de-vente.md` ; cahier/4 · D5 | Non (N8.1, N8.2) | CGCT, L. 2333-30 et L. 2333-31 [S1] ; guide de la DGCL, fiche 6 [S3] : le calcul est conforme ; la personne domiciliée dans la commune, quatre taxes additionnelles et le barème manquent (D1) |
| Taxe de séjour au forfait : rien sur la facture, une charge de l'établissement ; un reversement ou un dépôt rendu n'est jamais une charge | `prix-et-tva.md`, `charges-et-tva.md` | — | CGCT, L. 2333-43, L. 2333-43-1 et L. 2333-46 [S1] |
| Saint-Barthélemy et Saint-Pierre-et-Miquelon : taxe de séjour de 5 %, exonérations propres, case « plateforme », état mensuel ; à Saint-Barthélemy, la taxe d'un séjour compte au mois de l'arrivée ; Saint-Martin à part | `territoires-et-ventes-hors-de-france.md` ; `LOIS-COLLECTIVITES-D-OUTRE-MER.md` | Non (N8.1) | Textes des collectivités, lus par `LOIS-COLLECTIVITES-D-OUTRE-MER.md` |
| Fiche de police hors de PILIQI, dite dans les limites connues d'un établissement « Hébergement » | `societe-et-etablissements.md` (« Limites connues ») ; cahier/4 · D5 | Création d'un établissement (limites) | CESEDA, R. 814-1 à R. 814-3 [S5] : hôtels, meublés de tourisme, chambres d'hôtes et campings ; garde de six mois ; la limite doit nommer les meublés et les chambres d'hôtes (complément de cahier/4 · D5) |
| Aucune rétractation pour un hébergement, une restauration ou une location de voiture à date déterminée | D4 de l'étude de la partie 7 | — | Code de la consommation, L. 221-28, 12° [S14] |
| Chantier : un client, une adresse, un devis accepté ; factures de situation ligne par ligne, facture de solde, avoir d'une situation et avancement ramené, acomptes imputés dans l'ordre des situations | `prix-et-tva.md` (« Chantiers ») ; `documents-de-vente.md` ; cahier/4 · D6 | Non (N8.3 à N8.5) | — ; les avenants manquent (D7) |
| Retenue de garantie : au plus 5 % du TTC de chaque situation, hors TTC et hors TVA de la facture, échéance un an après la réception, sauf caution ou consignation, jamais relancée ni en retard avant, TVA exigible à son encaissement | `prix-et-tva.md`, `paiements-et-avoirs.md`, `tableau-de-bord.md`, `tva-exigible-et-regimes.md` ; cahier/4 · D6 | Non (N8.6) | Loi n° 71-584, résumée par la Caisse des dépôts et la FFB [S13] : conforme ; la réception avec ou sans réserves, l'opposition du maître d'ouvrage et le paiement par le consignataire manquent (D7) |
| Autoliquidation de la sous-traitance : facture sans TVA, mention « Autoliquidation », lignes A2, 20 et E2 de la CA3 | `prix-et-tva.md`, `documents-de-vente.md`, `charges-et-tva.md` ; cahier/4 · D6 | 067 (nature d'opération, partie 7) | CGI, 283, 2 nonies [S7] |
| « Travaux dans un logement » : case du service recopiée sur la ligne, seule à ouvrir 10 % ou 5,5 % (2,1 % dans les trois départements d'outre-mer), avec la mention de certification du client, copiée du modèle du BOFiP à la date du devis ; copie gardée | `prix-et-tva.md`, `documents-de-vente.md`, `emails-audit-fichiers.md` ; cahier/4 · D6 | 071 sans la case (E4.6 et M4.29 de l'étude de la partie 4) | BOI-LETTRE-000280 et BOI-TVA-LIQ-30-20-90-40 [S9, S10] : le texte n'est pas écrit, et trois cas permis sans certification manquent (D5, C2) |
| Assurance professionnelle : assureur, contrat, couverture ; facultative, sauf dans un établissement « Chantiers », où aucun devis ne s'envoie ni aucune facture ne s'émet sans elle | `documents-de-vente.md` (« Identité imprimée ») ; cahier/4 · D6 | 100 (aide « Facultative », F8.1) | Code des assurances, L. 243-2 [S6] : l'attestation se joint aux devis et aux factures des travaux soumis à l'assurance décennale (D6) |
| Dépôt de garantie : reçu et rendu hors vente et hors paiement, dans la caisse ouverte, compté à part ; part gardée avec son motif, reçu d'indemnité numéroté ou paiement du mode « Dépôt de garantie » ; jeton ; contre-passation | `prix-et-tva.md`, `paiements-et-avoirs.md`, `caisse-et-clotures.md`, `documents-de-vente.md` ; cahier/4 · R1, cahier/4 · R3 | Non (N8.9) | BOI-TVA-BASE-10-10-10, § 20 et 30 [S11] : la part gardée pour une remise en état est taxable (C1) ; un dépôt excessif l'est dès l'encaissement (D8) |
| Contrats de location à durée | `societe-et-etablissements.md` | Non (N8.7, N8.8) | Contenu du contrat et loyers périodiques non décidés (Q8.4) |
| Clôtures et ticket Z : dépôts reçus, rendus et gardés et taxe de séjour comptés à part | `caisse-et-clotures.md` ; cahier/4 · R3 | 011, 050 sans ces lignes (E8.9) | — |
| Facture électronique : retenue de garantie, situation, taxe de séjour hors base | `facture-electronique.md` | — | Codage à relire dans les spécifications externes (partie 9) |
| « À faire » et tableau de bord : retenue comptée à part, jamais en retard avant son échéance | `tableau-de-bord.md` | 001 sans elle (E8.10) | — |
| États de la taxe de séjour téléchargeables ; copie de la mention de certification gardée avec le document | `emails-audit-fichiers.md` | 014 sans eux (E8.11) | — |
| Avant la validation de la société, et avant le choix du régime de TVA là où il se choisit : aucune opération réelle | `societe-et-etablissements.md`, `tva-exigible-et-regimes.md` | — | — |

## 3. Ce qui manque

Chaque manque dit ce qui manque, puis où l'étude le traite : décision de droit (D), question à l'éditeur (Q), écran nouveau (N), fonctionnalité à ajouter à un écran existant (E), défaut (F), contradiction (C), tables et gestes (section 3.4).

### 3.1 Droit

- **M8.1 · Qui paie la taxe de séjour.** La taxe n'est due que par les personnes qui ne sont pas domiciliées dans la commune et n'y ont pas de résidence soumise à la taxe d'habitation (CGCT, L. 2333-29) ; la règle ne connaît que les exonérations de L. 2333-31. Un client de la commune paierait une taxe qu'il ne doit pas. → D1.
- **M8.2 · Les taxes additionnelles.** La règle cite « 10 % départemental, taxe additionnelle régionale en Île-de-France ». La loi en compte six, chacune assise sur la part communale (L. 2333-28-1) : 10 % départementale ou de la métropole de Lyon, à instituer par délibération (L. 3333-1) ; 15 % en Île-de-France pour la Société des grands projets (L. 2531-17) ; 200 % en Île-de-France pour Île-de-France Mobilités (L. 2531-18) ; 34 % dans trois zones : Bouches-du-Rhône, Var et Alpes-Maritimes (L. 4332-4), onze départements du Sud-Ouest (L. 4332-5), Hérault, Aude et Pyrénées-Orientales (L. 4332-6). Rien ne les propose d'après le département de l'établissement. → D1.
- **M8.3 · Le barème.** Le tarif saisi n'est comparé à aucun plancher ni plafond ; les limites se revalorisent chaque 1er janvier, et un tarif voté qui en sort est remplacé par la limite la plus proche (L. 2333-30) ; le tarif d'une catégorie n'excède jamais celui d'une catégorie supérieure de même nature. Le barème de 2027, publié (palaces 0,70 € à 4,90 €, hôtels 3 étoiles 0,50 € à 1,70 €…), s'applique dans trois semaines. → D1.
- **M8.4 · La nature et la catégorie de l'hébergement.** R. 2333-44 fixe dix natures (palaces, hôtels, résidences, meublés de tourisme, villages de vacances, chambres d'hôtes, emplacements des aires de camping-cars, campings, ports de plaisance, auberges collectives) ; le tarif dépend de la nature et de la catégorie, et un établissement peut louer plusieurs meublés de catégories différentes. La règle parle de « catégorie » sans la liste, et ne garde la catégorie nulle part. → D1, D2.
- **M8.5 · Une formule à prix unique.** Une chambre avec petit-déjeuner vendue à un prix unique sert de base, en entier, à la taxe proportionnelle d'un hébergement non classé, alors que le coût de la nuitée est le prix de la seule prestation d'hébergement hors taxes (guide de la DGCL, fiche 6 [S3]). → D1.
- **M8.6 · Ce que dit l'état.** La règle renvoie à « R. 2333-51 », absent de l'édition en vigueur ; le contenu de la déclaration de l'hébergeur est à L. 2333-34, III : date de début du séjour, date de la perception, adresse de l'hébergement, nombre de personnes, nombre de nuitées, prix de chaque nuitée d'un hébergement non classé, montant collecté, détail de chaque taxe additionnelle, numéro d'enregistrement du meublé, motifs d'exonération. → D2, C3.
- **M8.7 · Le reversement.** Dates de reversement de la délibération (L. 2333-34, I) ; taxe collectée par une plateforme, en métropole aussi (L. 2333-33, L. 2333-34, II) ; départ furtif, à signaler au maire sous huit jours (L. 2333-35) ; intérêt de retard de 0,20 % par mois (L. 2333-38) ; amendes (L. 2333-34-1). Rien n'en est dit. → D2.
- **M8.8 · La location meublée et la chambre d'hôtes.** Toute nuitée d'un établissement « Hébergement » est mise à 10 %. Or la location meublée est exonérée, sauf l'hébergement hôtelier et le logement meublé qui offre au moins trois des quatre prestations (petit-déjeuner, nettoyage régulier des locaux, linge de maison, réception de la clientèle) (CGI, 261 D, 4°, b et b bis). → D3, C7.
- **M8.9 · Le numéro de déclaration du meublé de tourisme.** Toute offre de location d'un meublé de tourisme porte son numéro de déclaration (code du tourisme, L. 324-1-1 et L. 324-2), et l'état le reprend (CGCT, L. 2333-34, III). `cahier/2` n'a qu'un numéro de treize chiffres par établissement, pour Saint-Barthélemy et Saint-Pierre-et-Miquelon. → D3, C4.
- **M8.10 · La réservation non honorée.** Le complément de cahier/4 · S20 (étude de la partie 6) laisse à la partie 8 la question : un hôtel ou un restaurant qui garde une somme à l'annulation, avec quelle TVA ? Le Conseil d'État a tranché pour l'hôtel le 09/10/2024 : c'est le prix d'une prestation d'hébergement, taxable (BOI-TVA-BASE-10-10-50, § 260). → D4.
- **M8.11 · Le texte de la mention de certification.** La règle renvoie au « modèle publié au BOFiP à la date du devis » sans en écrire le texte. Il y a quatre modèles : devis et facture, 10 % et 5,5 % (BOI-LETTRE-000280, § 10 à § 40) ; un document qui mêle les deux taux porte les deux ; le modèle cite le CGI, que le CIBS remplace le 01/01/2027. → D5.
- **M8.12 · Les cas sans certification.** Sous 1 000 € TTC de réparation et d'entretien, aucune mention n'est exigée, mais le document porte le nom et l'adresse du client et de l'immeuble, la nature des travaux et « immeuble achevé depuis plus de deux ans » (BOI-TVA-LIQ-30-20-90-40, § 90) ; des travaux d'urgence se facturent à 10 % avec une mention du prestataire, sans certification (§ 140 à § 180) ; un client qui a oublié de certifier, de bonne foi, peut le faire par une facture rectificative (§ 230). La règle refuse tout taux réduit sans la certification. → D5, C2.
- **M8.13 · L'attestation annuelle d'un opérateur.** Un bailleur ou un opérateur qui gère un parc de logements peut certifier une fois par an pour tous ses travaux (BOI-LETTRE-000280, § 50 ; BOI-TVA-LIQ-30-20-90-40, § 105). Rien ne la garde. → D5.
- **M8.14 · L'attestation d'assurance jointe.** Les attestations d'assurance décennale sont « jointes aux devis et factures des professionnels assurés » (code des assurances, L. 243-2) ; la règle n'imprime que des mentions. → D6.
- **M8.15 · Les avenants et les travaux supplémentaires.** Le lot L32 attend une règle sur les avenants, absente de `documents-de-vente.md`. La retenue se calcule avenants compris. → D7.
- **M8.16 · La réception, les réserves et l'opposition.** La règle fixe l'échéance de la retenue « quand la date de réception se note sur le chantier », sans dire si la réception est avec ou sans réserves ; elle ne connaît pas l'opposition motivée du maître d'ouvrage, notifiée par lettre recommandée, qui empêche la libération à l'échéance, ni le paiement par le consignataire. → D7.
- **M8.17 · Le dépôt excessif, l'empreinte de carte et la location d'un moyen de transport.** Un dépôt qui dépasse les risques couverts est taxable dès son encaissement (BOI-TVA-BASE-10-10-10, § 20) ; une empreinte de carte n'est pas un dépôt reçu ; la location d'un moyen de transport n'est taxée en France que dans les cas de CGI, 259 A, 1°. → D8.
- **M8.18 · La part gardée pour une remise en état.** cahier/4 · R1 et `prix-et-tva.md` la tiennent pour une indemnité hors du champ de la TVA ; le BOFiP la tient pour imposable. cahier/4 · R1 posait déjà la question au professionnel. → C1.
- **M8.19 · La location de logements.** `ETUDE-TYPES-D-ACTIVITE.md` rattache la location de logements (68.20) à « Location » ; aucune règle ne connaît le dépôt réglementé d'un bail d'habitation (loi n° 89-462, art. 22, lue en résumé). → Q8.5, C5.

### 3.2 Besoins des professionnels

- **M8.20 · Un plat sur place, un dessert à emporter.** La règle fixe le mode sur le ticket entier ; un client mange sur place et emporte une part de gâteau. → Q8.1, E8.1.
- **M8.21 · Les tables et les additions.** Un restaurant prend une commande à la table, ajoute des plats, imprime une addition, puis encaisse ; 004 ne garde qu'un panier par vendeur, abandonné à la clôture du jour (Q6.3 de l'étude de la partie 6). → Q8.2, N8.12.
- **M8.22 · La note de séjour.** Un hôtel ajoute les consommations du bar et du restaurant à la chambre et fait payer au départ. Rien ne garde une note ouverte sur plusieurs jours. → Q8.3, N8.11.
- **M8.23 · Le contrat et les loyers.** Un loueur imprime un contrat, le fait signer, facture chaque mois. La règle n'a qu'un « contrat de location à durée ». → Q8.4, N8.7, N8.8.
- **M8.24 · Le planning des chambres.** Savoir quelles chambres sont libres, prendre une réservation, recevoir celles des plateformes. → Q8.6.
- **M8.25 · Les tarifs déjà connus.** La DGFiP publie chaque année, avant le 15 octobre, le catalogue des tarifs votés par chaque commune, en fichier téléchargeable [S2] ; l'hôtelier ne devrait pas les recopier. → Q8.7, N8.1.
- **M8.26 · Suivre un chantier.** Avancement par ligne, situations émises, payé, reste à facturer, retenues et leur échéance, réception, réserves. Aucun écran. → N8.3 à N8.6.
- **M8.27 · Une attestation à jour.** L'attestation d'assurance vaut pour une année ; l'artisan doit être prévenu avant sa fin, sinon ses devis se bloquent. → N8.10, M8.57.
- **M8.28 · Plusieurs hébergements.** Un loueur de meublés exploite plusieurs logements, à des adresses et dans des catégories différentes, chacun avec son numéro de déclaration. → D2, N8.1.

| Besoin | Partie qui le porte | Ce que la partie 8 lui prépare |
|---|---|---|
| Devis de chantier, situations, retenue de garantie, attestation de TVA des travaux (ligne de l'étude de la partie 7) | 8 | Le devis porte la mention de certification (D5) et l'attestation d'assurance (D6) ; sa transformation passe par les situations (N8.5). |
| Situations et retenue de garantie dans la facture électronique ; marchés publics par Chorus Pro | 9 | `factures.chantier_id`, `numero_situation`, la retenue et l'attestation jointe (M8.46) ; codage à relire dans les spécifications externes. |
| Taxe de séjour au forfait, reversement, attestation d'assurance payée | 10 | La taxe au forfait reste une charge, le reversement jamais (règle existante) ; `reversements_taxe_sejour` (M8.44). |
| Tuiles et téléchargements des activités ; compte 467100 de la taxe de séjour et retenues à encaisser dans la comptabilité de la société | 11 | `totaux_activites_jour` (M8.54) ; les états de la taxe de séjour en PDF et en tableur (D2). |
| Lectures du cabinet ; écritures de la taxe de séjour et des dépôts | 14, 16 | Le cabinet lit les états, les reversements et les dépôts par les cases de son référentiel, jamais un écran de la partie 8 dans l'établissement. |
| Données des voyageurs, des signataires et des locataires | 21 | Liste des données de la section 9, avec leur durée. |
| Paiement en ligne d'une réservation ; empreinte de carte | 23 | Une réservation payée d'avance est un acompte (S20) ; l'empreinte n'est jamais un dépôt (D8). |
| Titres-restaurant | 6 | cahier/4 · R61, déjà décidé. |
| Pourboires | 6 | Q6.8 de l'étude de la partie 6 (aucun pourboire dans PILIQI). |
| Envoi des commandes en cuisine, écrans de cuisine, imprimantes de cuisine | Limite connue | Rien : PILIQI n'envoie aucune commande en cuisine (à ajouter aux limites connues d'un établissement « Restauration »). |
| Fiche de police | Limite connue | Rien ; la limite nomme les meublés et les chambres d'hôtes (complément de cahier/4 · D5). |
| Paiement direct du sous-traitant par le maître d'ouvrage public | Limite connue | Rien ; l'aide de l'autoliquidation le dit (BOI-TVA-LIQ-30-20-90-40, § 30 à § 50). |

### 3.3 Écrans et états

- **M8.29 · La taxe de séjour n'a aucun écran.** Ni hébergements, ni tarifs, ni taxes additionnelles, ni états, ni reversements. → N8.1.
- **M8.30 · Le séjour ne se saisit nulle part.** Ni 004 ni 067 n'ont d'arrivée, de départ, de personnes, d'exonérés ni d'hébergement ; la ligne « Taxe de séjour » ne s'y calcule pas. → N8.2, E8.1, E8.3.
- **M8.31 · Les chantiers n'ont aucun écran.** Liste, fiche, nouvelle situation, retenues à encaisser, réception, opposition, avenant. → N8.3 à N8.6.
- **M8.32 · Les contrats et les dépôts n'ont aucun écran.** → N8.7 à N8.9.
- **M8.33 · L'assurance n'a ni attestation ni rappel, et son aide est fausse.** La section de 100 dit « Facultative » sans exception. → N8.10, E8.7, F8.1.
- **M8.34 · 066 et 067 n'ont ni mention de certification, ni attestation jointe, ni chantier, ni situation, ni retenue, ni séjour, ni réservation non honorée.** → E8.2, E8.3.
- **M8.35 · Les clôtures, les relevés, le tableau de bord et les téléchargements ignorent les dépôts, la taxe de séjour et les retenues.** → E8.9 à E8.11.
- **M8.36 · Les activités proposées à la création d'un établissement sont incomplètes.** → E8.8, F8.2.
- **M8.37 · Les états d'une activité ne sont pas dits.** Activité décochée alors que des documents en dépendent, établissement fermé ou cédé, société suspendue, résiliée ou révoquée, société non validée : que montrent la taxe de séjour (les états restent dus), un chantier (les retenues restent à encaisser), un dépôt (il reste à rendre) ? → Q8.8, accès commun de la section 6, états de N8.1 à N8.10.

### 3.4 Pour le lot du code

Ce que le code de PILIQI devra créer, en plus du plan (lots L30 à L33). Rien ne s'ajoute à la base JavaScript de la maquette, qui est arrêtée. Chaque table d'un établissement utilise `BelongsToEtablissement`, chaque table de la société `BelongsToSociete` ; chaque référence vers une table d'un établissement est une clé composée vers l'unicité (`etablissement_id`, `id`), vers une table de la société une clé composée vers (`societe_id`, `id`) ; chaque table nouvelle ou changée entre dans `php artisan app:verifier-isolation`.

**Principe commun des séjours, des chantiers, des contrats et des dépôts.** Chaque hébergement, tarif, séjour, état, reversement, chantier, réception, opposition, retenue, attestation, contrat et dépôt :
- a un `uuid` tiré au hasard, seule désignation qui sort de la base (`isolation-et-lectures.md`, C3 de l'étude de la partie 6) ;
- se relit dans l'établissement actif, ou dans la société active pour une attestation d'assurance, par son uuid, avant toute écriture, avec le client, le document et le contrat qu'il désigne (protocole, point 2) ;
- s'écrit en ajout seul quand il prouve quelque chose (séjour d'un document émis, état établi, reversement, réception, opposition, mouvement d'un dépôt, copie d'une certification) : rien ne s'efface, une erreur s'annule par une ligne tracée ;
- garde `cree_par` et `cree_par_nom` figés ;
- inscrit chaque geste au journal des événements de l'établissement et, pour les réglages, les états, les reversements, les attestations et les dépôts, au journal d'audit.

| Repère | Table ou colonne | Ce qui manque | Isolation | Unicités | Jeton |
|---|---|---|---|---|---|
| M8.38 | `hebergements` (nouvelle) | id, uuid, `etablissement_id`, `libelle`, `nature` (liste fermée des dix natures de R. 2333-44, contrainte de base), `categorie` (étoiles ou « non classé », « en attente de classement »), `adresse` (adresse de l'hébergement, qui peut différer de celle de l'établissement), `code_commune_insee` (cinq caractères, `2A` et `2B` permis), `numero_declaration_meuble` (meublé de tourisme, L. 324-1-1 ; format de la commune, jamais un seul format), `prestations_para_hotelieres` (quatre booléens de 261 D, 4°, D3), `actif`. Un établissement « Hébergement » en a au moins un. | `BelongsToEtablissement` | (`etablissement_id`, `uuid`) ; (`etablissement_id`, `numero_declaration_meuble`) quand il est donné | — (réglage, journal d'audit) |
| M8.39 | `tarifs_taxe_sejour` (prévue au plan) | `hebergement_nature` et `categorie` au lieu d'une catégorie libre ; `debut`, `fin` sans chevauchement (contrainte d'exclusion par nature et catégorie) ; `tarif_centimes` ou `taux_pour_mille` et `plafond_centimes` ; `source` (`saisi`, `catalogue_dgfip`, avec la référence de la ligne du catalogue et l'instant de la confirmation) ; `hors_bareme_confirme` (D1). | `BelongsToEtablissement` | (`etablissement_id`, nature, catégorie, période) sans chevauchement | — |
| M8.40 | `taxes_additionnelles_sejour` (nouvelle) | id, uuid, `etablissement_id`, `code` (liste fermée : `departementale`, `sgp_idf`, `idfm`, `regionale_sud`, `regionale_sud_ouest`, `regionale_occitanie_est`), `pourcentage`, `debut`, `fin`, `source`. | `BelongsToEtablissement` | (`etablissement_id`, `code`, période) sans chevauchement | — |
| M8.41 | Référentiels du site, sans société ni établissement : `baremes_taxe_sejour` (année, nature, catégorie, plancher, plafond), `catalogue_tarifs_taxe_sejour` (année, code de la commune, nature, catégorie, tarif ou taux, plafond, taxes additionnelles, dates de perception et de reversement quand le fichier les donne), `taxes_additionnelles_departements` (code, département, pourcentage, début, fin), `modeles_mentions_certification` (D5 : nature `devis_10`, `devis_5_5`, `facture_10`, `facture_5_5`, `urgence`, `moins_de_1000`, texte, référence du BOFiP, date de publication, début, fin) | Tables lues par tout établissement « Hébergement » ou « Chantiers », chargées par l'éditeur. Aucune règle ne dit qu'un référentiel public se lit hors de toute portée ; `outillage.md` le décide déjà pour les codes d'activité (« une table du site (référentiel, sans société) »). Règle à écrire, sur ce modèle, dans `outillage.md`, et à rappeler dans `isolation-et-lectures.md` : un référentiel du site ne porte aucune donnée d'une société et se lit de partout. | Sans société (ni scope ni clé vers une société) ; aucune table d'un établissement n'y pointe par une clé : la valeur choisie se copie et se fige | (année, code de la commune, nature, catégorie) ; (code, période) ; (nature, début) | — (chargement par une commande de l'éditeur, journal d'audit de l'éditeur) |
| M8.42 | `sejours` et `sejours_exonerations` (nouvelles) | `sejours` : id, uuid, `etablissement_id`, `hebergement_id`, `facture_id` (ticket ou facture qui le porte, clé composée), `arrivee`, `depart` (jours, calendrier de l'établissement), `personnes`, `taxe_par_plateforme` (booléen et nom de la plateforme, D2), `depart_furtif_signale_le` ; `sejours_exonerations` : `sejour_id`, `motif` (liste fermée : `mineur`, `saisonnier_employe_commune`, `hebergement_urgence`, `relogement_temporaire`, `loyer_sous_seuil`, `domicilie_commune`, D1), `personnes`. Figé à l'émission du document. | `BelongsToEtablissement` ; clés composées vers `hebergements` et `factures` | (`etablissement_id`, `facture_id`, `hebergement_id`) ; contrainte : exonérés ≤ personnes | Celui de la vente ou de l'émission qui le porte |
| M8.43 | `taxes_sejour` (prévue au plan) | Une ligne par document et par nuit, figée : `nuit`, `part_communale`, détail de chaque taxe additionnelle (`code`, montant), `personnes_taxees`, `prix_nuitee_ht` (hébergement non classé, L. 2333-34, III), `periode_etat` (D2) ; l'avoir a ses propres lignes, négatives, dans sa période. | `BelongsToEtablissement` ; clés composées vers `sejours` et `factures` | (`etablissement_id`, `facture_id`, `sejour_id`, `nuit`) | Celui du document |
| M8.44 | `etats_taxe_sejour` (prévue au plan) et `reversements_taxe_sejour` (nouvelle) | État : période (`debut`, `fin` d'après la délibération), `etabli_le`, `etabli_par`, totaux figés par taxe, PDF et tableur gardés dix ans. Reversement : `etat_id`, `montant`, `verse_le`, `reference`, `beneficiaire` (commune ou intercommunalité, en clair), `interets_retard` (0,20 % par mois, montant saisi). Un état établi ne change plus ; une ligne émise après lui entre dans l'état suivant comme régularisation. | `BelongsToEtablissement` | (`etablissement_id`, `debut`) ; un reversement par état, sauf versement en plusieurs fois (somme ≤ total de l'état) | « état de la taxe de séjour » et « reversement » (M8.56) |
| M8.45 | `chantiers` (prévue au plan) | `uuid` ; `client_id` ; `adresse_chantier` ; `devis_id` (devis initial, clé composée) ; `ouvert_le` (D6) ; `retenue_taux` (≤ 5 %), `retenue_mode` (`deduite`, `caution_bancaire`, `consignation`), `consignataire` (en clair) ; `marche_public` (booléen, partie 9) ; `statut` (`ouvert`, `receptionne`, `solde`). | `BelongsToEtablissement` ; clés composées vers `clients` et `devis` | (`etablissement_id`, `uuid`) ; un devis initial n'ouvre qu'un chantier | — |
| M8.46 | `devis` et `factures` | `chantier_id` (clé composée) sur un devis complémentaire et sur une facture ; `numero_situation` (contrainte : suite sans trou par chantier, sous le verrou du chantier) ; `avenant_de_devis_id` (D7) ; `mention_certification_modele_id` et `mention_certification_texte` (texte figé, D5) ; `mention_certification_nom_client` (nom tapé ou écrit) ; `travaux_urgence` (booléen, D5) ; `attestation_assurance_id` (clé composée vers la société, D6) ; `nature_document` augmentée de `reservation_non_honoree` (D4). | Existante | (`etablissement_id`, `chantier_id`, `numero_situation`) | « émission » (règle existante) |
| M8.47 | `receptions_travaux` et `oppositions_retenue` (nouvelles) | Réception : `chantier_id`, `recue_le` (jour), `avec_reserves`, `reserves` (texte), `pv_fichier_id`, `reserves_levees_le`. Opposition : `chantier_id`, `notifiee_le`, `motif`, `piece_id` (lettre recommandée), `levee_le`. Ajout seul ; une erreur s'annule par une ligne tracée. | `BelongsToEtablissement` ; clés composées vers `chantiers` et les fichiers reçus | Une réception non annulée par chantier ; une opposition ouverte par chantier | — (unicité) |
| M8.48 | `retenues_garantie` (prévue au plan) | `facture_id` ; `montant` figé ; `echeance` (réception + un an, posée quand la réception se note, D7) ; `suspendue_par_opposition` (lue de `oppositions_retenue`, jamais copiée) ; `payeur` (`client`, `consignataire`). | `BelongsToEtablissement` ; clés composées vers `factures` et `chantiers` | Une retenue par facture de situation | « paiement » à l'encaissement |
| M8.49 | `attestations_assurance` (nouvelle) et `etablissements_attestations_assurance` (nouvelle) | Attestation de la société : id, uuid, `societe_id`, `assureur`, `numero_contrat`, `debut`, `fin`, `activites_couvertes` (texte), `couverture_geographique`, `fichier_id` (PDF de l'attestation), `decennale` (booléen) ; liaison : `etablissement_id`, `attestation_id`. Une attestation n'est jamais modifiée : la suivante la remplace. | `BelongsToSociete` ; liaison `BelongsToEtablissement` avec une clé composée (`societe_id`, `attestation_id`) vers l'attestation | (`societe_id`, empreinte du fichier) | — (fichier reçu, journal d'audit) |
| M8.50 | `attestations_operateur_client` (nouvelle) | Attestation annuelle d'un bailleur ou d'un opérateur (D5) : `client_id`, `annee`, `fichier_id`, `deposee_le`. | `BelongsToEtablissement` ; clés composées vers `clients` et les fichiers reçus | (`etablissement_id`, `client_id`, `annee`) | — |
| M8.51 | `contrats_location` (prévue au plan) | `uuid` ; `numero` (selon Q8.4, série par établissement et par année) ; `client_id` ; `debut`, `fin` ; `objet` (lignes du contrat : services de location) ; `depot_prevu` ; `moyen_transport` et sa durée (D8) ; `statut` (`brouillon`, `signe`, `clos`) ; selon Q8.4, `periodicite` et `prochaine_echeance`. | `BelongsToEtablissement` ; clé composée vers `clients` | (`etablissement_id`, `numero`) | — ; selon Q8.4, l'émission des loyers a celui de l'émission |
| M8.52 | `depots_garantie` (prévue au plan) et `mouvements_depot` (nouvelle) | Dépôt : `contrat_id`, `client_id`, `recu` figé. Mouvements : `type` (`recu`, `rendu`, `garde_indemnite`, `garde_paiement`, `contre_passation`), `montant`, `mode`, `caisse_id`, `recu_indemnite_id`, `paiement_id`, `motif`. Contrainte : rendu + gardé ≤ reçu, vérifiée sous le verrou du dépôt. Le texte du plan « ne paie jamais un loyer impayé » est périmé (C6). | `BelongsToEtablissement` ; clés composées vers `contrats_location`, `clients`, `paiements`, la caisse | (`etablissement_id`, `jeton`) | « dépôt de garantie reçu, rendu ou gardé » (règle existante) |
| M8.53 | `etablissements` | `numero_enregistrement_hebergeur char(13)` : à garder pour Saint-Barthélemy et Saint-Pierre-et-Miquelon seulement, le numéro d'un meublé passant à `hebergements` (C4) ; `etablissements_activite_gardee_par_ses_documents` : ajouter `hebergements`, `sejours`, `chantiers`, `contrats_location`, `depots_garantie`. | Existante | Existante | — |
| M8.54 | `totaux_activites_jour` (nouvelle) | id, `etablissement_id`, `jour`, taxe de séjour collectée par taxe, dépôts reçus, rendus et gardés, retenues facturées et encaissées, situations émises ; tenue dans la transaction de chaque geste. N8.1, N8.6, 001 et la partie 11 la lisent. | `BelongsToEtablissement` | (`etablissement_id`, `jour`) | — |
| M8.55 | Autorisations | Le référentiel n'a que « articles » et « commune » ; L31 attend les autorisations de la taxe de séjour. Proposition, à soumettre à l'éditeur avec les questions : famille « hébergement » (« Taxe de séjour : régler les tarifs », « Taxe de séjour : établir l'état et noter le reversement »), famille « chantiers » (« Chantiers : ouvrir et noter la réception », « Chantiers : noter une opposition »), famille « location » (« Contrats de location : créer et signer » ; le dépôt garde l'autorisation d'encaisser, règle existante) ; chaque famille n'existe que dans un établissement qui a coché son activité, décocher la retire dans le même geste (règle existante pour « articles ») ; « Assurance : déposer une attestation » au propriétaire et à l'administrateur de la société. | Référentiel existant | — | — |
| M8.56 | Jetons | La liste fermée de `paiements-et-avoirs.md` porte l'émission (situations, réservation non honorée, loyers) et les dépôts ; elle ne porte ni l'état de la taxe de séjour, ni le reversement. Les ajouter est un complément de la règle, à soumettre à l'éditeur avec les questions ; la réception et l'opposition sont gardées par leur unicité. | — | — | — |
| M8.57 | Tâches planifiées | Voir la liste ci-dessous. | Chaque tâche filtre par établissement ou par société | — | — |
| M8.58 | `app:verifier-isolation` | Voir la liste ci-dessous. | — | — | — |
| M8.59 | Concurrence | Voir la liste ci-dessous. | — | — | — |
| M8.60 | Selon les questions | Q8.2, a : `paniers_caisse` reçoit `table` (libellé) et l'état « en attente » de M6.37 (étude de la partie 6), plusieurs paniers en attente par vendeur ; Q8.3, a : `notes_sejour` et `lignes_note_sejour` (ajout seul, annulation tracée), `BelongsToEtablissement`, clé composée vers `hebergements` ; Q8.1, a : `lignes.mode_restauration` par ligne. | `BelongsToEtablissement` | (`etablissement_id`, `uuid`) | Celui du panier ou de l'émission |

**Gestes de la partie 8 : ceux que le plan a déjà et ceux à y ajouter.** Chacun a sa garde, son jeton quand il écrit, et son entrée au journal des événements ou au journal d'audit ; la note dit « déjà au plan » quand un lot de L30 à L33 l'a :

| Geste | Écran | Jeton | Note |
|---|---|---|---|
| `hebergement.creer`, `hebergement.modifier` | N8.1 | non (réglage) | Journal d'audit ; un hébergement qui porte un séjour ne change plus de nature ni de catégorie : le suivant le remplace. |
| `tarif_sejour.saisir`, `tarif_sejour.confirmer_catalogue`, `taxe_additionnelle.saisir` | N8.1 | non (réglage) | Déjà au plan L31 pour la saisie ; contrôle du barème (D1) ; chevauchement refusé par la base. |
| `sejour.saisir` (dans la vente ou la facture) | N8.2, 004, 067 | celui de la vente ou de l'émission | Déjà au plan L31 pour la nuitée ; exonérés avec leur motif, plateforme, hébergement. |
| `sejour.depart_furtif` | N8.2 (depuis la fiche du document) | non (unicité) | Rappel de L. 2333-35 ; inscrit au journal des événements. |
| `etat_sejour.etablir`, `reversement.noter` | N8.1 | oui (M8.56) | Déjà au plan L31 pour l'état ; journal d'audit. |
| `reservation_non_honoree.facturer` | E8.3 | oui (« émission ») | D4 ; jamais de taxe de séjour. |
| `chantier.ouvrir`, `chantier.modifier`, `chantier.rattacher_devis` | N8.3, N8.4 | non | Déjà au plan L32 pour l'ouverture ; un devis complémentaire accepté seulement (D7). |
| `situation.emettre` | N8.5 | oui (« émission ») | Déjà au plan L32 ; verrou du chantier ; attestation et mention jointes (D5, D6). |
| `reception.noter`, `reception.lever_reserves`, `opposition.noter`, `opposition.lever` | N8.4 | non (unicité) | D7 ; journal d'audit ; l'échéance de la retenue se pose ou se suspend dans la même transaction. |
| `retenue.encaisser` | N8.6 | oui (« paiement ») | Déjà au plan L32 ; payeur client ou consignataire. |
| `attestation.deposer` | N8.10 | non (empreinte du fichier) | D6 ; fichier reçu, journal d'audit de la société. |
| `attestation_operateur.deposer` | Fiche du client (partie 4) | non (unicité) | D5. |
| `contrat.creer`, `contrat.signer`, `contrat.clore` | N8.7, N8.8 | non ; numéro sous le verrou de la suite selon Q8.4 | Déjà au plan L33 pour la création. |
| `loyers.preparer`, `loyers.emettre` | N8.8 | `emettre` : oui (« émission ») | Selon Q8.4. |
| `depot.recevoir`, `depot.rendre`, `depot.garder` | N8.9 | oui (règle existante) | Déjà au plan L33. |
| Onglets, filtres, aperçu d'un état, calcul affiché de la taxe pendant la saisie d'un séjour, bulles « i » | Toutes | non | Affichage seul, sans appel au serveur, le tarif en vigueur étant chargé avec l'écran ; la recherche, la page suivante et l'enregistrement appellent le serveur. |

**M8.57 · Tâches planifiées** (chacune filtre explicitement par établissement ou par société, protocole, point 2) :
- chaque nuit, au calendrier de l'établissement : une retenue dont l'échéance arrive passe « à encaisser » dans l'« À faire » ; jamais si une opposition est ouverte, jamais avant l'échéance (règle existante) ;
- chaque nuit : sept jours avant une date de reversement de la délibération, l'« À faire » propose d'établir l'état de la période ; une période finie sans état passe en rouge le lendemain de la date de reversement ;
- chaque nuit : une attestation d'assurance qui finit dans trente jours s'annonce dans l'« À faire » de la société et de chaque établissement « Chantiers » qu'elle couvre ; le lendemain de sa fin, plus aucun devis de travaux soumis à l'assurance décennale ne s'envoie, ni aucune facture de ces travaux ne s'émet, sans une attestation en vigueur (D6) ;
- chaque année, après la publication du barème et du catalogue de la DGFiP : l'éditeur charge les référentiels (commande de l'éditeur, journal d'audit) ; au 1er décembre, un établissement « Hébergement » sans tarif confirmé pour l'année suivante le voit dans l'« À faire » ;
- selon Q8.4 : à chaque échéance, les loyers du jour se préparent en brouillon ; aucun ne s'émet seul ; un contrat clos avec un dépôt non rendu passe dans l'« À faire » ;
- selon Q8.3 : une note de séjour encore ouverte le lendemain du départ prévu passe dans l'« À faire » ;
- chaque nuit : `totaux_activites_jour` comparée aux documents et aux mouvements du jour, un écart alertant l'éditeur.

**M8.58 · `app:verifier-isolation`** : ajouter `hebergements`, `taxes_additionnelles_sejour`, `sejours`, `sejours_exonerations`, `reversements_taxe_sejour`, `receptions_travaux`, `oppositions_retenue`, `attestations_assurance`, `etablissements_attestations_assurance`, `attestations_operateur_client`, `mouvements_depot`, `totaux_activites_jour` et les tables prévues au plan ; vérifier qu'aucun séjour, taxe, état ou reversement ne désigne un document ou un hébergement d'un autre établissement ; qu'aucun chantier, situation, réception, opposition ou retenue ne désigne un client, un devis ou une facture d'un autre établissement ; qu'aucune liaison ne rattache un établissement à l'attestation d'une autre société ; qu'aucun mouvement de dépôt ne désigne une caisse, un paiement ou un contrat d'un autre établissement ; qu'aucun total ne compte un document d'un autre établissement ; que les référentiels du site ne portent aucune colonne de société ni d'établissement.

**M8.59 · Concurrence** (groupe `concurrence`) :
- deux situations du même chantier au même instant : une seule prend le numéro suivant, l'autre relit l'avancement et recalcule (verrou du chantier) ;
- une situation pendant l'avoir d'une situation précédente : l'ordre du verrou fixe l'avancement de chacune ;
- deux encaissements de la même retenue : un seul (jeton, solde de la facture) ; un encaissement pendant la note d'une opposition : l'un passe, l'autre est refusé avec sa vraie cause ;
- un dépôt rendu et gardé au même instant : jamais plus que le reçu (verrou du dépôt) ;
- deux états de la même période : un seul ; une vente émise pendant l'établissement de l'état : elle entre dans cet état ou dans le suivant, jamais dans les deux, ni dans aucun ;
- deux reversements du même état au-delà de son total : le second est refusé ;
- deux tarifs de la même catégorie aux périodes qui se chevauchent, saisis au même instant : un seul (contrainte d'exclusion) ;
- une émission dans un établissement « Chantiers » à l'instant où l'attestation finit : la date d'émission tranche, au calendrier de l'établissement ;
- une activité décochée pendant l'émission d'un document qui en dépend : la base refuse l'une ou l'autre (règle existante).

**Tests à ajouter à ceux du plan** (le plan en liste déjà pour L30 à L33) :
- assujettis : deux adultes, dont un domicilié dans la commune, une nuit, tarif de 0,90 € : taxe de 0,90 €, motif « Domicilié dans la commune » à l'état (D1) ;
- taxes additionnelles : hébergement non classé à 5 %, quatre personnes, nuitée de 150,00 € HT : part communale 1,88 € ; dans un département d'Île-de-France qui a institué la taxe départementale : 0,19 €, 0,28 € et 3,76 €, soit 6,11 € par personne et par nuit, 24,44 € pour la nuit ; part communale de 4,00 € : 0,40 €, 0,60 € et 8,00 €, soit 13,00 € (exemples du guide de la DGCL [S3]) ; un établissement des Bouches-du-Rhône : 34 % proposé, avec sa date de début ;
- barème : hôtel 3 étoiles, tarif saisi de 1,80 € pour 2027 : avertissement « plafond 1,70 € », 1,70 € proposé ; 0,40 € : « plancher 0,50 € » ; tarif d'une catégorie 4 étoiles plus bas que celui d'une 3 étoiles de même nature : refusé ;
- formule : chambre et petit-déjeuner à 120,00 € TTC à 10 %, chambre à 100,00 € et petit-déjeuner à 20,00 € à la carte, hébergement non classé à 5 %, deux personnes : part d'hébergement 100,00 € TTC, HT 90,91 €, part communale 2,27 € (D1) ;
- état : vente du 30/06 dans une période du 01/04 au 30/06 : dans l'état du deuxième trimestre ; avoir du 03/07 sur elle : dans l'état du troisième, négatif ; meublé sans numéro de déclaration : l'état le signale (D2) ;
- plateforme : séjour « Taxe collectée par la plateforme » : aucune ligne « Taxe de séjour », séjour listé à part dans l'état (D2) ;
- meublé : nuitée d'un meublé sans prestation, société qui a déclaré le motif « location d'un logement, hors hébergement » : exonérée, avec ce motif, taxe de séjour due ; sans le motif déclaré : vente refusée avec son message ; avec petit-déjeuner, linge et réception : 10 % (D3) ;
- réservation non honorée : deux nuits à 110,00 € TTC réservées, acompte de 110,00 € reçu le 01/03 (TVA 10,00 € exigible ce jour-là) ; absence le 15/03 : facture « Réservation non honorée » de 110,00 € TTC à 10 %, TVA 10,00 €, acompte déduit, net 0,00 €, aucune taxe de séjour (D4) ;
- certification : devis à 10 % : modèle du § 10 avec le nom du client ; devis à 10 % et 5,5 % : deux mentions ; facture sans devis : modèle du § 30 ; réparation de 999,99 € TTC : mention allégée, aucune certification ; 1 000,00 € TTC : certification exigée ; urgence : mention du prestataire, 10 % seulement ; Corse, travaux à 10 % : aucune mention (règle existante) ; client bailleur avec une attestation de 2027 : aucune mention sur ses documents de 2027, refus en 2028 sans la nouvelle (D5) ;
- attestation : attestation du 01/01/2027 au 31/12/2027 ; devis du 15/12/2027 : jointe ; chantier ouvert le 10/12/2027, situation du 05/01/2028 : celle de 2027 jointe ; devis du 02/01/2028 sans nouvelle attestation : refusé avec son message ; devis d'un service non soumis à la décennale : aucune attestation jointe, mentions d'assurance imprimées (D6) ;
- chantier : réception du 15/03/2027 avec réserves : échéance de la retenue le 15/03/2028 ; opposition notifiée le 01/03/2028 : aucune échéance, rien dans l'« À faire » ; levée le 20/04/2028 : à encaisser ; consignation : la retenue payée par « Caisse des dépôts » (payeur consignataire) ; avenant de 2 000,00 € TTC accepté : la situation suivante le facture, la retenue le compte (D7) ;
- dépôt : dépôt de 500,00 € et rayure : selon la réponse de l'éditeur à C1 ; dépôt rendu en deux fois de 250,00 € : permis ; troisième rendu : refusé ;
- isolation : un hébergement, un tarif, un séjour, un état, un chantier, une retenue, un contrat, un dépôt d'un autre établissement n'existent pas (« Page introuvable. ») ; une attestation d'une autre société n'est jamais proposée ; une fiche désignée par un `id` : introuvable ;
- concurrence : M8.59 ;
- navigateur : chaque geste de N8.1 à N8.10 (et N8.11, N8.12 selon les questions), chaque fonctionnalité ajoutée aux écrans existants (E8.1 à E8.12), chaque défaut corrigé (F8.1, F8.2).

**Ce que la partie 8 prépare pour les autres parties.** Rien de ces parties ne se code ici ; la partie 8 seulement ne leur ferme rien :
- partie 9 : la situation, son numéro, la retenue, l'autoliquidation et l'attestation jointe passent dans la facture électronique, leur codage à relire dans les spécifications externes ; la ligne « Taxe de séjour » y reste hors de la base de la TVA ; un chantier d'un marché public se dépose sur Chorus Pro (partie 9) ;
- partie 10 : la taxe au forfait est une charge, jamais le reversement ni le dépôt rendu (règle existante) ; l'attestation d'assurance payée est une charge comme une autre ;
- partie 11 : `totaux_activites_jour` sert aux tuiles, aux téléchargements par période (états, reversements, situations, retenues, dépôts) et à la comptabilité de la société (compte 467100 de la taxe de séjour, retenues à encaisser) ;
- parties 14 et 16 : le cabinet lit les états, les reversements, les retenues et les dépôts depuis le dossier du client, jamais dans l'établissement ;
- partie 21 : les séjours (personnes, exonérés et leur motif), les signataires des certifications, les locataires et leurs contrats entrent dans la liste des données, avec leur durée ;
- partie 23 : une réservation payée en ligne est un acompte ; une empreinte de carte n'est jamais un dépôt ; seul le débit réel s'enregistre (D8).

## 4. Décisions de droit

Chaque texte est prêt à copier dans `cahier/4-a-faire-verifier-par-un-professionnel.md`, au format de ses entrées ; le coordinateur leur donne leur numéro. Les compléments d'entrées existantes suivent, puis les lignes du tableau récapitulatif.

### Texte de D1

```markdown
## D1 · Taxe de séjour au réel : qui la paie, taxes additionnelles, barème, nature de l'hébergement

**Question.** Qui la taxe de séjour vise-t-elle, quelles taxes additionnelles s'y ajoutent, et comment PILIQI s'assure-t-il que le tarif saisi est applicable ?

**Décision de Claude : PILIQI ne taxe pas la personne domiciliée dans la commune, propose les taxes additionnelles d'après le département de l'hébergement et la date, contrôle chaque tarif au barème de son année, range chaque hébergement dans sa nature et sa catégorie, et ne prend pour base de la taxe proportionnelle que la part d'hébergement d'une formule à prix unique.**

**Pourquoi**

- La taxe est établie sur les personnes qui ne sont pas domiciliées dans la commune et n'y possèdent pas de résidence à raison de laquelle elles sont redevables de la taxe d'habitation (CGCT, L. 2333-29) : ce n'est pas une exonération de L. 2333-31, c'est le champ de la taxe.
- L. 2333-28-1 liste les taxes additionnelles, toutes assises sur la part communale : 10 % départementale ou de la métropole de Lyon, instituée par délibération (L. 3333-1) ; 15 % en Île-de-France (L. 2531-17) ; 200 % en Île-de-France (L. 2531-18) ; 34 % dans les Bouches-du-Rhône, le Var et les Alpes-Maritimes (L. 4332-4), dans onze départements du Sud-Ouest (L. 4332-5), dans l'Hérault, l'Aude et les Pyrénées-Orientales (L. 4332-6). La règle n'en cite que deux.
- L. 2333-30 : le tarif se fixe pour chaque nature et chaque catégorie, dans un barème revalorisé chaque 1er janvier ; un tarif voté qui n'y correspond plus est remplacé par la valeur du barème immédiatement inférieure ou supérieure ; le tarif d'une catégorie n'excède jamais celui d'une catégorie supérieure de même nature ; un hébergement non classé paie 1 % à 5 % du coût par personne de la nuitée, dans la limite du tarif le plus élevé adopté par la collectivité.
- R. 2333-44 fixe dix natures d'hébergement ; R. 2333-46 : le tarif s'entend hors taxes additionnelles ; R. 2333-43 : les tarifs se publient en données téléchargeables.
- Le coût de la nuitée est le prix de la prestation d'hébergement hors taxes (barème 2027 et guide de la DGCL, fiche 6) : le petit-déjeuner d'une formule n'en fait pas partie.

**Ce que PILIQI fait**

1. Au séjour, le motif « Domicilié dans la commune » s'ajoute à ceux de L. 2333-31 ; l'état range ces personnes à part, comme « non assujetties ».
2. Taxes additionnelles : un référentiel du site les tient par département, avec leur pourcentage et leurs dates ; « Taxe de séjour » propose celles du département de l'hébergement ; l'établissement confirme chacune avec sa date de début, la départementale seulement si son département l'a instituée. Chacune se calcule sur la part communale plafonnée, arrondie par personne et par nuit (règle existante).
3. Barème : chaque tarif se compare au barème de son année ; hors des limites, PILIQI avertit (« Le plafond 2027 de cette catégorie est de 1,70 €. »), propose la limite et garde la confirmation ; il refuse un tarif plus haut que celui d'une catégorie supérieure de même nature ; un taux d'hébergement non classé hors de 1 % à 5 % est refusé par la base.
4. Chaque hébergement porte sa nature (liste fermée de R. 2333-44) et sa catégorie (étoiles, « non classé », « en attente de classement ») ; le tarif suit l'une et l'autre ; un établissement « Hébergement » en a au moins un.
5. Une formule à prix unique (chambre et petit-déjeuner, demi-pension) garde ses composants et leur prix à la carte, comme un menu (`catalogue.md`) ; la base de la taxe proportionnelle est la seule part d'hébergement hors taxes ; la TVA ne change pas (pension en Corse : règle existante).
6. Barème 2027 chargé au référentiel : palaces 0,70 € à 4,90 € ; 5 étoiles 0,70 € à 3,60 € ; 4 étoiles 0,70 € à 2,60 € ; 3 étoiles 0,50 € à 1,70 € ; 2 étoiles et villages de vacances 4 et 5 étoiles 0,30 € à 1,00 € ; 1 étoile, villages de vacances 1 à 3 étoiles, chambres d'hôtes et auberges collectives 0,20 € à 0,80 € ; campings 3 à 5 étoiles et aires de camping-cars 0,20 € à 0,60 € ; campings 1 et 2 étoiles et ports de plaisance 0,20 €.
7. Exemples : hébergement non classé à 5 %, quatre personnes, nuitée de 150,00 € HT : 1,88 € par personne ; dans un département d'Île-de-France qui a institué la taxe départementale : 0,19 €, 0,28 € et 3,76 €, soit 6,11 € par personne et par nuit. Formule de 120,00 € TTC à 10 % (chambre à 100,00 €, petit-déjeuner à 20,00 € à la carte), deux personnes, 5 % : part d'hébergement 90,91 € HT, 2,27 € par personne.
8. Règles : `prix-et-tva.md` (« Taxe de séjour au réel »), `catalogue.md` (formule à prix unique), `outillage.md` (référentiels du site).

**Sources**

- CGCT, L. 2333-28-1, L. 2333-29, L. 2333-30, L. 2333-31, L. 2531-17, L. 2531-18, L. 3333-1, L. 4332-4 à L. 4332-6, R. 2333-43, R. 2333-44, R. 2333-46, lus le 10/12/2026 (codes.droit.org, édition du 29/11/2026).
- Barème applicable pour 2027 (collectivites-locales.gouv.fr, IPC 2025 : + 0,9 %), lu le 10/12/2026.
- Guide pratique de la taxe de séjour de la DGCL, fiche 6, relu le 10/12/2026.

**État.** Décision prise le 10/12/2026 (étude de complétude de la partie 8). Règles à compléter. Maquette à dessiner (N8.1, N8.2). À faire confirmer : les dates de début des taxes de 34 %, le barème de 2026, le partage d'une formule. Réponse d'un professionnel : en attente.
```

### Texte de D2

```markdown
## D2 · État de la taxe de séjour et reversement

**Question.** Que contient l'état de la taxe de séjour, à quelle période compte la taxe d'un séjour, et comment se suit son reversement ?

**Décision de Claude : l'état reprend, séjour par séjour, ce que demande L. 2333-34, III ; chaque hébergement a son adresse et son numéro ; la taxe compte dans la période du document émis au départ, un avoir dans la sienne ; les périodes et les dates de reversement sont celles de la délibération ; une taxe collectée par une plateforme reste hors du montant à reverser par l'établissement.**

**Pourquoi**

- L. 2333-33 : la taxe est perçue avant le départ ; L. 2333-34, I : elle se reverse aux dates fixées par la délibération ; II : une plateforme ne collecte pour un loueur professionnel que si elle y est habilitée ; III : à chaque reversement, l'hébergeur déclare la date de début du séjour, la date de la perception, l'adresse de l'hébergement, le nombre de personnes, le nombre de nuitées, le prix de chaque nuitée d'un hébergement non classé, le montant collecté, le détail de chaque taxe additionnelle, le numéro d'enregistrement de L. 324-1-1 du code du tourisme et les motifs d'exonération.
- L. 2333-34-1 : amendes de 750 € à 12 500 € pour une déclaration manquante (150 € par omission), de 750 € à 2 500 € pour une taxe non perçue ou non reversée ; L. 2333-38 : intérêt de retard de 0,20 % par mois.
- L. 2333-35 : un départ furtif se signale au maire dans les huit jours.
- La règle cite R. 2333-51, absent de l'édition en vigueur (C3).
- Rien d'enregistré ne se recalcule : un avoir corrige dans sa propre période.

**Ce que PILIQI fait**

1. Les périodes et les dates de reversement de la délibération se saisissent dans « Taxe de séjour », réglages (N8.1).
2. L'état d'une période liste chaque séjour : date de début, date de la perception (celle du ticket ou de la facture émis au départ), adresse de l'hébergement, personnes, nuitées, prix de chaque nuitée d'un hébergement non classé, montant collecté, détail de chaque taxe additionnelle, numéro d'enregistrement du meublé, exonérés par motif ; puis les totaux par taxe. En PDF et en tableur, gardé dix ans.
3. La taxe d'un séjour compte dans la période de la date du document qui la porte ; un avoir compte dans la sienne, en négatif ; un état établi ne change plus, un document émis ensuite entre dans l'état suivant. À Saint-Barthélemy, le mois de l'arrivée (règle existante).
4. « Noter le reversement » : montant, date, référence, bénéficiaire ; après la date, l'aide rappelle l'intérêt de 0,20 % par mois, saisi à part.
5. Case du séjour « Taxe collectée par la plateforme », avec son nom : aucune ligne « Taxe de séjour » sur le document ; l'état liste ces séjours à part, hors du montant à reverser ; pour un loueur professionnel, l'aide rappelle que la plateforme doit être habilitée.
6. « Signaler un départ sans paiement » prépare l'avis au maire, avec la copie du document, à envoyer dans les huit jours ; l'état garde le séjour avec la mention « Départ furtif signalé le … ».
7. Règles : `prix-et-tva.md` (contenu de l'état, au lieu de « R. 2333-51 »), `emails-audit-fichiers.md` (états), `tableau-de-bord.md` (« À faire » du reversement).

**Sources**

- CGCT, L. 2333-33, L. 2333-34, L. 2333-34-1, L. 2333-35, L. 2333-36, L. 2333-38, lus le 10/12/2026 (codes.droit.org, édition du 29/11/2026).
- Code du tourisme, L. 324-1-1, lu le 10/12/2026 (édition du 21/11/2026).

**État.** Décision prise le 10/12/2026 (étude de complétude de la partie 8). Règles à compléter (C3). Maquette à dessiner (N8.1). À faire confirmer : la date de perception d'un séjour facturé à une entreprise et payé plus tard ; l'effet du départ furtif signalé sur le montant à reverser. Réponse d'un professionnel : en attente.
```

### Texte de D3

```markdown
## D3 · Location meublée, chambre d'hôtes et meublé de tourisme

**Question.** Une nuitée d'un meublé de tourisme ou d'une chambre d'hôtes est-elle toujours au taux de l'hébergement, et que doit porter le document d'un meublé ?

**Décision de Claude : une nuitée n'est au taux de l'hébergement que dans un hôtel ou un logement meublé qui offre au moins trois des quatre prestations (petit-déjeuner, nettoyage régulier des locaux, linge de maison, réception de la clientèle) ; sinon elle est exonérée, avec son motif ; la taxe de séjour est due dans les deux cas ; chaque meublé de tourisme porte son numéro de déclaration, imprimé sur le document et sur l'état.**

**Pourquoi**

- CGI, 261 D, 4° : la location de locaux meublés est exonérée, sauf, entre autres, l'hébergement hôtelier (b) et la location d'un logement meublé qui offre au moins trois des quatre prestations (b bis) ; CGI, 279, a : ces prestations-là sont au taux intermédiaire. Le CIBS reprend ces articles au 01/01/2027 (L. 231-21 et L. 231-23 selon cahier/4 · D5, numéros lus en résumé).
- La taxe de séjour vise toutes les natures de R. 2333-44, meublés et chambres d'hôtes compris, quelle que soit la TVA.
- Code du tourisme, L. 324-1-1 : tout meublé de tourisme se déclare et reçoit un numéro ; L. 324-2 : toute offre de location saisonnière est écrite et porte ce numéro ; CGCT, L. 2333-34, III : l'état le reprend.

**Ce que PILIQI fait**

1. Chaque hébergement porte les quatre cases des prestations ; un hôtel, ou un hébergement qui en coche au moins trois, vend sa nuitée au taux de l'hébergement du territoire ; sinon la ligne est exonérée avec le motif de cahier/4 · D7 « location d'un logement, hors hébergement (L. 231-21) », que la société doit avoir déclaré (la liste ne s'ouvre qu'aux motifs déclarés) : sans lui, la nuitée de cet hébergement ne se vend pas, avec le message « Déclarez le motif « location d'un logement, hors hébergement » dans l'identité de la société pour vendre la nuitée de ce meublé. »
2. La taxe de séjour se calcule de même dans les deux cas.
3. Un meublé de tourisme porte son numéro de déclaration, sans format imposé : sans lui, PILIQI avertit sans refuser ; le numéro s'imprime sur le ticket, la facture et l'état, et l'état signale un meublé sans numéro.
4. L'aide rappelle la limite de 120 jours par an d'une résidence principale louée (L. 324-1-1), que PILIQI ne suit pas.
5. Règles : `prix-et-tva.md` (« Hébergement »), `documents-de-vente.md` (numéro de déclaration), `societe-et-etablissements.md` (limites connues).

**Sources**

- CGI, 261 D, 4° et 279, a, lus le 10/12/2026 (codes.droit.org, édition du 21/11/2026).
- Code du tourisme, L. 324-1-1, L. 324-2 et L. 324-2-1, lus le 10/12/2026 (édition du 21/11/2026).
- CGCT, L. 2333-34, R. 2333-44, lus le 10/12/2026.

**État.** Décision prise le 10/12/2026 (étude de complétude de la partie 8). Règles à compléter (C7). Maquette à dessiner (N8.1). À faire confirmer : les cases des prestations sur l'hébergement plutôt que sur chaque séjour ; les numéros du CIBS. Réponse d'un professionnel : en attente.
```

### Texte de D4

```markdown
## D4 · Réservation non honorée et annulation tardive

**Question.** Un hôtel ou un restaurant garde une somme parce que le client n'est pas venu ou a annulé hors délai : est-ce une indemnité hors du champ de la TVA, et quel document l'établit ?

**Décision de Claude : c'est le prix de la prestation réservée ; PILIQI l'émet en facture « Réservation non honorée », au taux de l'hébergement ou de la restauration, sans taxe de séjour ; PILIQI ne connaît pas d'arrhes.**

**Pourquoi**

- BOI-TVA-BASE-10-10-50, § 260 : les sommes prélevées par un hôtelier sur des clients qui ne se présentent pas sans avoir annulé dans les délais sont la contrepartie d'une prestation d'hébergement, qui consiste à garantir la réservation et la mise à disposition de la chambre, même sans usage, et même pour une fraction du prix (CE, 09/10/2024, n° 472257 et n° 489947, lus à travers le BOFiP) ; il en va de même du prix de capacités réservées non utilisées et non remboursables.
- § 300 : les arrhes de l'article 1590 du code civil gardées sont une indemnité ; mais le complément de cahier/4 · S20 (étude de la partie 6) fait de tout versement d'avance d'un particulier un acompte, jamais des arrhes.
- Aucune taxe de séjour sans séjour ; aucune rétractation (code de la consommation, L. 221-28, 12° ; D4 de l'étude de la partie 7).

**Ce que PILIQI fait**

1. « Facturer la réservation non honorée », depuis un devis, un acompte ou sans eux : une facture de nature « Réservation non honorée », une ligne par prestation réservée, au prix que garde l'établissement, au plus celui de la réservation, au taux de l'hébergement ou de la restauration « Sur place » du territoire ; le document dit « Réservation du … au … non honorée ».
2. L'acompte reçu s'y déduit (règle existante) ; ce qui en reste dû au client se rend par le remboursement de Q6.1 de l'étude de la partie 6.
3. Aucune ligne « Taxe de séjour », aucun séjour à l'état.
4. L'aide des acomptes dit que PILIQI ne reçoit pas d'arrhes.
5. Règles : `prix-et-tva.md`, `documents-de-vente.md`, `paiements-et-avoirs.md` (acompte gardé).

**Sources**

- BOI-TVA-BASE-10-10-50, § 240 à § 310, lu le 10/12/2026 (version publiée le 11/12/2024).
- Code de la consommation, L. 221-28, 12°, lu le 10/12/2026 (édition du 20/11/2026).
- Complément de cahier/4 · S20 (étude de la partie 6).

**État.** Décision prise le 10/12/2026 (étude de complétude de la partie 8). Règles à compléter. Maquette à mettre à jour (067, nature « Réservation non honorée »). À faire confirmer : le même traitement pour un restaurant, que les arrêts ne visent pas. Réponse d'un professionnel : en attente.
```

### Texte de D5

```markdown
## D5 · Mention de certification des travaux dans un logement

**Question.** Quel texte PILIQI imprime-t-il pour que le client certifie les conditions des taux de 10 % et 5,5 %, et quand peut-il s'en passer ?

**Décision de Claude : PILIQI imprime le modèle du BOFiP en vigueur à la date du document, choisi d'après le document (devis ou facture) et le taux ; deux mentions quand les deux taux s'y trouvent ; il permet le taux réduit sans certification pour la réparation ou l'entretien de moins de 1 000 € TTC, avec la mention allégée, pour les travaux d'urgence, avec la mention du prestataire, et pour un client qui a déposé son attestation annuelle d'opérateur.**

**Pourquoi**

- CGI, 279-0 bis, 3 et 278-0 bis A, IV : le preneur certifie les conditions sur le devis ou la facture ; le prestataire conserve la certification.
- BOI-LETTRE-000280, § 1 : les modèles sont des illustrations ; une autre rédaction vaut si elle porte tous les éléments. § 10 à § 40 : les quatre modèles. § 50 : l'attestation annuelle d'un opérateur.
- BOI-TVA-LIQ-30-20-90-40 : § 70, taux réduit dès le premier acompte ; § 90, moins de 1 000 € TTC de réparation et d'entretien ; § 100, certification détenue au plus tard au fait générateur ou à la facturation ; § 105, attestation annuelle ; § 120, part de chaque taux distincte ; § 130, sans certification, le taux normal ; § 140 à § 180, travaux d'urgence ; § 230, certification oubliée de bonne foi ; § 10 et § 20, sous-traitance.
- Les modèles citent l'article 257 du CGI, que le CIBS remplace au 01/01/2027 : le texte imprimé doit suivre la version publiée à la date du document (protocole, point 9).

**Ce que PILIQI fait**

1. Textes, mot pour mot, dans le référentiel des modèles, avec leur référence et leur date :
   - devis, 10 % (§ 10) : « Je soussigné(e)............................ certifie, que les travaux réalisés concernent des locaux à usage d'habitation achevés depuis plus de deux ans et qu'ils n'auront pas pour effet, sur une période de deux ans au plus, de concourir à la production d'un immeuble neuf au sens du 2° du 2 du I de l'article 257 du CGI, ni d'entraîner une augmentation de la surface de plancher des locaux existants supérieure à 10 %. » ;
   - devis, 5,5 % (§ 20) : « Je soussigné(e)........................... (Nom, prénoms) certifie, en qualité de preneur de la prestation, que les travaux réalisés concernent des locaux à usage d'habitation achevés depuis plus de deux ans, qu'ils n'auront pas pour effet, sur une période de deux ans au plus, de concourir à la production d'un immeuble neuf au sens du 2° du 2 du I de l'article 257 du CGI, ni d'entraîner une augmentation de la surface de plancher des locaux existants supérieure à 10 % et qu'ils ont la nature de travaux de rénovation énergétique. » ;
   - facture, 10 % (§ 30) : « Par le règlement de la présente facture, le client certifie, en qualité de preneur de la prestation, que les travaux réalisés concernent des locaux à usage d'habitation achevés depuis plus de deux ans, qu'ils n'ont pas eu pour effet, sur une période de deux ans au plus, de concourir à la production d'un immeuble neuf au sens du 2° du 2 du I de l'article 257 du CGI, ni d'entraîner une augmentation de la surface de plancher des locaux existants supérieure à 10 %. » ;
   - facture, 5,5 % (§ 40) : « Par le règlement de la présente facture, le client certifie, en qualité de preneur de la prestation, que les travaux réalisés concernent des locaux à usage d'habitation achevés depuis plus de deux ans, qu'ils n'ont pas eu pour effet, sur une période de deux ans au plus, de concourir à la production d'un immeuble neuf au sens du 2° du 2 du I de l'article 257 du CGI, ni d'entraîner une augmentation de la surface de plancher des locaux existants supérieure à 10 % et qu'ils ont la nature de travaux de rénovation énergétique. »
2. Sur un devis, la mention porte le nom tapé par le client à l'acceptation en ligne (D3 de l'étude de la partie 7), ou une ligne à remplir pour un devis signé sur papier ; la facture née de ce devis imprime « Certification du client portée sur le devis n° … accepté le … ».
3. Une facture sans devis certifié imprime le modèle de la facture.
4. Les deux taux sur un document : deux mentions, les lignes rangées par taux, chaque part distincte (§ 120).
5. Réparation ou entretien de moins de 1 000,00 € TTC : sans certification, le document imprime le nom et l'adresse du client et de l'immeuble, la nature des travaux et « Immeuble achevé depuis plus de deux ans » (§ 90).
6. Case « Travaux d'urgence » de la facture : la mention du prestataire du § 178 (« prestation effectuée dans une urgence telle que la certification par le client prévue par la loi avant l'exécution des travaux ou leur facturation est impossible et que, au vu des éléments dont il dispose, son intervention a eu lieu dans un local à usage d'habitation »), au taux de 10 % seulement.
7. Attestation annuelle d'un opérateur, gardée sur la fiche du client : ses documents de l'année impriment « Attestation annuelle du … reçue le … » au lieu de la mention.
8. Une facture autoliquidée de sous-traitance ne porte ni taux ni mention ; l'aide dit que le taux de 10 % ne vaut pas pour un sous-traitant (§ 10).
9. Une facture émise au taux normal faute de certification se corrige, quand le client certifie ensuite de bonne foi, par un avoir et une nouvelle facture au taux réduit qui porte la certification (§ 230).
10. La copie de la mention se garde avec le document (règle existante) ; un acompte prend le taux réduit dès que la certification est portée (§ 70).
11. Règles : `prix-et-tva.md` (« Travaux dans un logement »), `documents-de-vente.md` (« Chantiers »), `outillage.md` (référentiel des modèles).

**Sources**

- BOI-LETTRE-000280 (version du 09/09/2026), lu en entier le 10/12/2026.
- BOI-TVA-LIQ-30-20-90-40 (version du 09/09/2026), § 10 à § 290, lu le 10/12/2026.
- CGI, 278-0 bis A et 279-0 bis, lus le 10/12/2026 (édition du 21/11/2026).

**État.** Décision prise le 10/12/2026 (étude de complétude de la partie 8). Règles à compléter (C2). Maquette à mettre à jour (066, 067, fiche du client). À faire confirmer : le seuil de 1 000 € apprécié sur les seuls travaux de réparation et d'entretien du document ; le modèle publié après le 01/01/2027. Réponse d'un professionnel : en attente.
```

### Texte de D6

```markdown
## D6 · Attestation d'assurance décennale jointe aux devis et aux factures

**Question.** Les mentions d'assurance suffisent-elles sur le devis et la facture d'un artisan du bâtiment ?

**Décision de Claude : non ; la société dépose ses attestations ; chaque devis et chaque facture qui porte des travaux soumis à l'assurance décennale joint l'attestation en vigueur, celle du jour de l'émission pour un devis, celle de l'ouverture du chantier pour une facture d'un chantier ; sans elle, ces documents ne partent pas.**

**Pourquoi**

- Code des assurances, L. 243-2 : les justifications des obligations de L. 241-1 et L. 241-2 « prennent la forme d'attestations d'assurance, jointes aux devis et factures des professionnels assurés », sur un modèle fixé par arrêté.
- L. 241-1 : l'assurance décennale couvre les travaux de bâtiment, et se justifie à l'ouverture de tout chantier.
- Tout travail d'un établissement « Chantiers » n'est pas soumis à la décennale : la règle existante, qui exige les mentions d'assurance sur tout devis et toute facture de cet établissement, reste ; l'attestation ne se joint qu'aux travaux soumis.

**Ce que PILIQI fait**

1. « Attestations d'assurance » (N8.10) : assureur, contrat, période, activités couvertes, couverture géographique, PDF ; chaque établissement « Chantiers » désigne celles qui le couvrent.
2. La fiche d'un service porte « Travaux soumis à l'assurance décennale », cochée d'office dans un établissement « Chantiers », recopiée sur la ligne.
3. Le PDF d'un devis ou d'une facture qui en porte une ligne s'achève par l'attestation ; l'e-mail la joint ; la facture électronique la porte en pièce jointe (partie 9).
4. L'attestation jointe est celle en vigueur à l'émission pour un devis, à l'ouverture du chantier pour une situation, à la date de la prestation pour une autre facture.
5. Sans attestation en vigueur : « Déposez l'attestation d'assurance décennale en vigueur au JJ/MM/AAAA : la loi impose de la joindre à ce document (code des assurances, L. 243-2). »
6. Règles : `documents-de-vente.md` (« Identité imprimée », « Chantiers »), `catalogue.md` (case du service), `emails-audit-fichiers.md` (fichier reçu).

**Sources**

- Code des assurances, L. 241-1, L. 241-2, L. 243-2 et A. 243-1, lus le 10/12/2026 (codes.droit.org, édition du 20/08/2026).

**État.** Décision prise le 10/12/2026 (étude de complétude de la partie 8). Règles à compléter. Maquette à dessiner (N8.10) et à mettre à jour (100, 066, 067, 071). À faire confirmer : la date de l'attestation jointe à une facture ; l'arrêté du modèle d'attestation, non lu. Réponse d'un professionnel : en attente.
```

### Texte de D7

```markdown
## D7 · Chantier : avenants, réception, opposition, caution et consignation

**Question.** Comment se facturent les travaux ajoutés en cours de chantier, et qu'est-ce qui fixe ou suspend l'échéance de la retenue de garantie ?

**Décision de Claude : un avenant ou des travaux supplémentaires sont un devis complémentaire accepté, rattaché au chantier, facturé par ses situations ; la réception se note avec ou sans réserves et fixe l'échéance de la retenue ; une opposition motivée du maître d'ouvrage, notifiée avant l'échéance, la suspend jusqu'à sa levée ; une retenue consignée se paie par le consignataire.**

**Pourquoi**

- La retenue de garantie (loi n° 71-584, lue à travers la fiche de la Caisse des dépôts et la FFB) : 5 % au plus des acomptes, avenants compris ; consignée chez un tiers ou remplacée par une caution ; libérée un an après la réception, avec ou sans réserves, sauf opposition motivée du maître d'ouvrage notifiée par lettre recommandée.
- Un contrat ne se modifie que d'un commun accord (code civil, 1193, lu par l'étude de la partie 7) ; au-delà de 1 500 €, l'accord d'un particulier se prouve par écrit (1359, D6 de l'étude de la partie 7).
- Le lot L32 attend une règle sur les avenants.

**Ce que PILIQI fait**

1. « Ajouter un avenant » sur la fiche du chantier crée un devis rattaché ; accepté (règles de la partie 7), ses lignes rejoignent la grille des situations ; la retenue s'applique à ses situations ; le devis initial ne change jamais.
2. « Noter la réception » : date, « avec réserves » ou « sans réserves », réserves en clair, procès-verbal en fichier ; l'échéance de la retenue est le même jour de l'année suivante (le 28 février pour une réception du 29 février) ; « Réserves levées le … » se note sans changer l'échéance.
3. « Noter une opposition » : date de notification, avant l'échéance, motif, lettre en fichier ; la retenue n'est plus « à encaisser » ; « Lever l'opposition » la rend due le jour même, ou à son échéance si elle n'est pas encore passée.
4. Retenue remplacée par une caution bancaire : rien n'est déduit, la facture dit « Retenue de garantie remplacée par une caution bancaire » avec la banque et sa référence.
5. Retenue consignée : la facture dit « Retenue de garantie consignée auprès de … » ; son encaissement se note avec le payeur « Consignataire ».
6. Règles : `prix-et-tva.md` (« Chantiers »), `documents-de-vente.md` (avenants, mentions de la caution et de la consignation), `paiements-et-avoirs.md` (payeur), `tableau-de-bord.md` (opposition).

**Sources**

- Caisse des dépôts, fiche « Marché de travaux privés - retenue de garantie (390-13) », lue le 10/12/2026 ; FFB, résumé.
- Loi n° 71-584 du 16/07/1971, art. 1 et 2 : non relue (Légifrance refuse la lecture automatique).

**État.** Décision prise le 10/12/2026 (étude de complétude de la partie 8). Règles à compléter. Maquette à dessiner (N8.4, N8.6). À faire confirmer : le texte de la loi n° 71-584 ; le décompte d'un an. Réponse d'un professionnel : en attente.
```

### Texte de D8

```markdown
## D8 · Location : dépôt excessif, empreinte de carte, location d'un moyen de transport

**Question.** Tout versement appelé « dépôt de garantie » reste-t-il hors de la TVA, une empreinte de carte est-elle un dépôt, et où se taxe la location d'un véhicule ?

**Décision de Claude : un versement qui dépasse les risques couverts n'est pas un dépôt pour sa part excédentaire, que PILIQI reçoit comme un acompte du contrat, taxable dès son encaissement ; une empreinte de carte n'est jamais un dépôt ; un contrat de location d'un moyen de transport de plus de trente jours (quatre-vingt-dix pour un bateau) à un client établi hors de France est une limite connue.**

**Pourquoi**

- BOI-TVA-BASE-10-10-10, § 20 : un dépôt n'est hors de la TVA que s'il est intégralement destiné à prémunir le loueur contre les aléas normaux du contrat ; l'excédent est soumis à la TVA dès l'encaissement ; § 30 : la tolérance de 15 % de la location avec option d'achat d'un véhicule (dépôt de 4 000 € sur un véhicule de 20 000 € : 1 000 € taxés, TVA de 166,67 €).
- Une empreinte de carte n'encaisse rien : seul un débit réel est un encaissement.
- CGI, 259 A, 1° : la location de courte durée d'un moyen de transport (trente jours au plus, quatre-vingt-dix pour un bateau) se taxe au lieu de la mise à disposition ; au-delà, la règle du lieu change, à relire au lot.

**Ce que PILIQI fait**

1. « Recevoir un dépôt » propose le dépôt prévu au contrat et une part « taxable dès l'encaissement », nulle d'office ; cette part est un acompte du contrat (cahier/4 · S20), avec sa TVA ; PILIQI avertit, sans refuser, un dépôt plus grand que le prix TTC du contrat.
2. Une empreinte de carte ne s'enregistre pas ; l'aide le dit ; un débit se note comme dépôt reçu ou comme paiement.
3. Le contrat porte « Moyen de transport » et sa durée ; plus de trente jours (quatre-vingt-dix pour un bateau) avec un client établi hors de France : refusé, limite connue ; la location avec option d'achat aussi.
4. Règles : `prix-et-tva.md` (« Sommes hors vente »), `paiements-et-avoirs.md` (« Dépôts de garantie »), `territoires-et-ventes-hors-de-france.md`, `societe-et-etablissements.md` (limites connues).

**Sources**

- BOI-TVA-BASE-10-10-10 (publié le 11/05/2022), § 20 et § 30, lu le 10/12/2026.
- CGI, 259 A, 1°, lu le 10/12/2026 (édition du 21/11/2026).

**État.** Décision prise le 10/12/2026 (étude de complétude de la partie 8). Règles à compléter. Maquette à dessiner (N8.8, N8.9). À faire confirmer : l'avertissement au-delà du prix du contrat ; la règle du lieu de la location longue d'un moyen de transport. Réponse d'un professionnel : en attente.
```

### Complément de cahier/4 · D5 (à ajouter à l'entrée existante)

- **Ce que PILIQI fait, nouveaux points :** « La fiche de police reste hors de PILIQI ; la limite connue nomme les hôtels, les meublés de tourisme, les chambres d'hôtes et les campings (CESEDA, R. 814-1). L'état reprend ce que demande CGCT, L. 2333-34, III ; la personne domiciliée dans la commune n'est pas taxée ; les taxes additionnelles et le barème suivent D1, l'état et le reversement D2, la location meublée D3 de l'étude de la partie 8. »
- **Ce sur quoi repose la décision, à compléter par :** « CGCT lu le 10/12/2026 (codes.droit.org, édition du 29/11/2026) : R. 2333-51 n'y figure pas ; barème applicable pour 2027 (collectivites-locales.gouv.fr) ; CESEDA, R. 814-1 à R. 814-3, lus le 10/12/2026 (édition du 21/11/2026). »
- **Questions au professionnel, à compléter par :** « Réponse lue à la troisième question : le contenu de l'état est celui de L. 2333-34, III. La taxe d'un séjour facturé à une entreprise et payé plus tard compte-t-elle à la date de la facture ? »
- **État, à compléter par :** « Complétée le 10/12/2026 (étude de complétude de la partie 8). »

### Complément de cahier/4 · D6 (à ajouter à l'entrée existante)

- **Ce que PILIQI fait, nouveaux points :** « Les textes de la mention de certification, les deux mentions d'un document à deux taux, les cas sans certification (moins de 1 000 € TTC, urgence, attestation annuelle d'un opérateur) suivent D5 ; l'attestation d'assurance décennale se joint aux devis et aux factures des travaux soumis (D6) ; avenants, réception, opposition, caution et consignation suivent D7 de l'étude de la partie 8. »
- **Ce sur quoi repose la décision, à compléter par :** « BOI-LETTRE-000280 et BOI-TVA-LIQ-30-20-90-40, lus le 10/12/2026 ; code des assurances, L. 243-2, lu le 10/12/2026 ; Caisse des dépôts, fiche 390-13. »
- **Questions au professionnel, à compléter par :** « Réponse lue à la deuxième question : l'attestation de l'assurance décennale se joint aux devis et aux factures des travaux soumis ; les mentions restent sur tout document d'un établissement « Chantiers ». »
- **État, à compléter par :** « Complétée le 10/12/2026 (étude de complétude de la partie 8). »

### Complément de cahier/4 · R1 (à ajouter à l'entrée existante)

- **Ce sur quoi repose la décision, à compléter par :** « BOI-TVA-BASE-10-10-10, § 20 et § 30, lu le 10/12/2026 : le dépôt devient imposable quand se réalise le risque qu'il couvre, « non-paiement des loyers à leur terme, remise en état des biens loués » (CE, 30/09/1981, n° 17343) ; exemple du § 30 : le dépôt gardé pour la remise en état d'un véhicule devient imposable, réputé TTC. BOI-TVA-BASE-10-10-50, § 245 à § 249 et § 300 : seules une indemnité qui répare un préjudice et la perte du bien payée à sa valeur vénale restent hors du champ. »
- **Questions au professionnel, à compléter par :** « Réponse lue à la seconde question : la doctrine tient pour imposable la part gardée pour une remise en état ; la décision est soumise à l'éditeur (C1 de l'étude de la partie 8). »
- **État, à compléter par :** « Contradiction soumise à l'éditeur le 10/12/2026 (étude de complétude de la partie 8). »

### Complément de cahier/4 · S20 (à ajouter à l'entrée existante)

- **Ce que PILIQI fait, nouveau point :** « Un acompte gardé par un établissement « Hébergement » ou « Restauration » parce que le client n'est pas venu ou a annulé hors délai devient le prix d'une facture « Réservation non honorée », au taux de la prestation réservée, sans taxe de séjour (D4 de l'étude de la partie 8). »
- **Questions au professionnel, à compléter par :** « Réponse lue à la question des arrhes : la somme gardée par un hôtel est la contrepartie d'une prestation d'hébergement (BOI-TVA-BASE-10-10-50, § 260 ; CE, 09/10/2024). Le restaurant suit-il la même règle ? »
- **État, à compléter par :** « Complétée le 10/12/2026 (étude de complétude de la partie 8). »

### Lignes du tableau récapitulatif

```markdown
| D1 | Taxe de séjour : qui la paie, taxes additionnelles, barème, nature | Domiciliés non taxés ; six taxes additionnelles proposées par département ; contrôle au barème de l'année ; dix natures ; part d'hébergement d'une formule | `prix-et-tva.md`, `catalogue.md`, `outillage.md` | Décision prise le 10/12/2026 ; dates des taxes de 34 % à relire ; réponse en attente |
| D2 | État de la taxe de séjour et reversement | Contenu de L. 2333-34, III ; période du document émis ; avoir dans sa période ; dates de la délibération ; plateforme hors du montant ; départ furtif | `prix-et-tva.md`, `emails-audit-fichiers.md`, `tableau-de-bord.md` | Décision prise le 10/12/2026 ; règles à corriger (C3) ; réponse en attente |
| D3 | Location meublée, chambre d'hôtes, meublé de tourisme | Taux de l'hébergement avec trois des quatre prestations, sinon exonérée avec le motif déclaré de cahier/4 · D7 ; taxe de séjour due ; numéro de déclaration | `prix-et-tva.md`, `documents-de-vente.md`, `societe-et-etablissements.md` | Décision prise le 10/12/2026 ; règles à corriger (C7) ; réponse en attente |
| D4 | Réservation non honorée | Prix de la prestation réservée, facture « Réservation non honorée », au taux de la prestation, sans taxe de séjour ; aucune arrhe | `prix-et-tva.md`, `documents-de-vente.md`, `paiements-et-avoirs.md` | Décision prise le 10/12/2026 ; restaurant à confirmer ; réponse en attente |
| D5 | Mention de certification des travaux | Modèles du BOFiP datés ; deux mentions pour deux taux ; moins de 1 000 € TTC, urgence, attestation annuelle | `prix-et-tva.md`, `documents-de-vente.md`, `outillage.md` | Décision prise le 10/12/2026 ; règles à corriger (C2) ; réponse en attente |
| D6 | Attestation d'assurance décennale jointe | Attestations déposées par la société ; jointes aux devis et factures des travaux soumis ; refus sans attestation en vigueur | `documents-de-vente.md`, `catalogue.md`, `emails-audit-fichiers.md` | Décision prise le 10/12/2026 ; arrêté du modèle non lu ; réponse en attente |
| D7 | Chantier : avenants, réception, opposition | Avenant = devis complémentaire rattaché ; réception avec ou sans réserves ; opposition qui suspend ; caution, consignation | `prix-et-tva.md`, `documents-de-vente.md`, `paiements-et-avoirs.md`, `tableau-de-bord.md` | Décision prise le 10/12/2026 ; loi n° 71-584 non relue ; réponse en attente |
| D8 | Location : dépôt excessif, empreinte, moyen de transport | Excédent reçu comme acompte taxable ; empreinte jamais un dépôt ; location longue d'un moyen de transport hors de France en limite connue | `prix-et-tva.md`, `paiements-et-avoirs.md`, `territoires-et-ventes-hors-de-france.md`, `societe-et-etablissements.md` | Décision prise le 10/12/2026 ; règle du lieu à relire ; réponse en attente |
```

## 5. Questions pour l'éditeur

Huit choix de produit. Le droit est tranché en section 4. Chaque question nomme l'écran qu'elle change ; l'option a est mon choix par défaut, qui s'applique si l'éditeur ne répond pas autrement.

### Q8.1 · « Sur place » ou « À emporter » : sur la vente entière, ou sur chaque ligne ?

**Écran changé.** 004, 030, 043 (caisse) et 067 : un interrupteur sur chaque ligne d'un établissement « Restauration ».

**Le contexte.**
- La règle : « chaque ticket ou facture d'un établissement « Restauration » choisit « Sur place » ou « À emporter », et chacune de ses lignes garde ce mode et le taux qu'il lui donne ».
- Un client déjeune sur place et emporte une part de gâteau : la règle impose deux tickets.
- Chaque ligne garde déjà son mode : seul le choix change.

**Les options.**
- **a. Recommandée : le mode de la vente s'applique d'office à chaque ligne, et se change ligne par ligne.** Le ticket regroupe ses lignes par mode et par taux.
  - Conséquences : une phrase de la règle change ; aucune colonne de plus (le mode est déjà par ligne) ; un test de plus par territoire.
- **b. Le mode sur la vente entière** (règle actuelle).
  - Conséquences : rien à coder ; deux tickets pour un client qui mêle les deux.

### Q8.2 · Des tables et des additions au restaurant ?

**Écran changé.** Avec l'option a, 004, 030 et 043 (bouton « Tables ») et N8.12.

**Le contexte.**
- Au restaurant, la commande d'une table grandit pendant le repas ; l'addition s'imprime avant l'encaissement ; plusieurs tables sont ouvertes à la fois, servies par plusieurs vendeurs.
- `paniers_caisse` n'a qu'un panier par vendeur ; Q6.3 de l'étude de la partie 6 propose un panier mis en attente, abandonné à la clôture du jour.
- Une addition provisoire n'est pas un ticket : elle ne doit pas pouvoir passer pour un justificatif de paiement.

**Les options.**
- **a. Recommandée : une table est un panier mis en attente, nommé par son numéro ;** plusieurs à la fois, repris par tout vendeur de l'établissement ; « Imprimer l'addition » imprime « Addition provisoire, ne vaut pas ticket », inscrite au journal des événements ; l'encaissement émet le ticket ; à la clôture du jour, une table encore ouverte est abandonnée et inscrite au journal.
  - Conséquences : Q6.3 de l'étude de la partie 6 prend l'option a ; l'unicité de `paniers_caisse` change (M8.60) ; un test de concurrence (deux vendeurs sur la même table).
- **b. Pas de tables :** le vendeur saisit la vente à la fin du repas.
  - Conséquences : rien à coder.
- **c. Comme a, avec un plan de salle dessiné.**
  - Conséquences : un écran de réglage de plus ; rien de plus pour la loi.

### Q8.3 · Une note de séjour ouverte pendant le séjour ?

**Écran changé.** Avec l'option a, N8.11, N8.2 et 004 (« Mettre sur la chambre »).

**Le contexte.**
- Un hôtel ajoute à la chambre les consommations du bar et du restaurant, et fait tout payer au départ, sur une seule note.
- La caisse abandonne chaque soir un panier resté ouvert ; rien d'autre ne garde une note sur plusieurs jours.
- La note d'hôtel se remet au client avant le paiement (fiche F18960, citée par cahier/4 · D5).

**Les options.**
- **a. Recommandée : un séjour en cours, sans valeur fiscale, ouvert à l'arrivée ;** la caisse y ajoute une consommation par « Mettre sur la chambre » ; une ligne ajoutée ne s'efface jamais, elle s'annule par une ligne tracée ; « Imprimer la note provisoire » ; au départ, « Facturer le séjour » émet un seul ticket ou une seule facture, nuitées, consommations et taxe de séjour ; le ticket Z compte à part les séjours en cours et leur total provisoire, hors chiffre d'affaires ; un séjour encore ouvert le lendemain du départ prévu passe dans l'« À faire ».
  - Conséquences : deux tables (M8.60) ; `caisse-et-clotures.md` à compléter ; une tâche planifiée ; des tests de concurrence (deux ajouts, un ajout pendant la facturation).
- **b. Chaque consommation se paie à part ;** seules les nuitées se facturent au départ.
  - Conséquences : rien à coder ; l'hôtel fait plusieurs encaissements.

### Q8.4 · Un contrat de location imprimé, et des loyers facturés à chaque échéance ?

**Écran changé.** N8.7, N8.8.

**Le contexte.**
- La règle ne connaît qu'un « contrat de location à durée » ; le plan a `contrats_location`, sans numéro, sans PDF, sans échéances.
- Un loueur de matériel ou de véhicules signe un contrat et facture chaque mois.
- Aucune facture ne s'émet sans un geste ; rien d'enregistré ne se recalcule.

**Les options.**
- **a. Recommandée : un contrat numéroté et imprimé, des loyers préparés à chaque échéance et émis d'un geste.** Le contrat (objet, durée, prix, périodicité, dépôt, conditions de restitution) prend un numéro de la série « CTR », par établissement et par année, à sa signature ; il s'imprime, se signe sur papier ou s'accepte par le lien d'un devis (partie 7) ; à chaque échéance, la facture du loyer se prépare en brouillon et la liste « À émettre » les émet d'un geste.
  - Conséquences : une série de plus (cahier/4 · R62 à compléter) ; une tâche planifiée ; un PDF.
- **b. Un contrat sans PDF, des loyers faits à la main** (copie d'une facture, Q7.3 de l'étude de la partie 7).
  - Conséquences : moins d'écrans ; aucun rappel des échéances.
- **c. Comme a, mais les loyers s'émettent seuls à l'échéance.**
  - Conséquences : une émission sans geste humain, avec son jeton tiré par la tâche ; une erreur de prix part chez le client.

### Q8.5 · La location de logements dans l'activité « Location » ?

**Écran changé.** La création d'un établissement (activités proposées, limites connues) ; N8.8 avec l'option b.

**Le contexte.**
- `ETUDE-TYPES-D-ACTIVITE.md` rattache les logements (68.20) à « Location » ; la maquette ne propose aucune activité pour le code 68.
- Le bail d'habitation a ses propres règles (loi n° 89-462, art. 22, lue en résumé) : dépôt d'un mois de loyer pour un logement vide, de deux mois pour un meublé, aucun pour un bail mobilité, restitution dans un délai fixé, avec des majorations ; quittances, révision du loyer, régularisation des charges. Aucune règle de PILIQI n'en parle.
- La location d'un logement nu est exonérée (cahier/4 · D7).

**Les options.**
- **a. Recommandée : non, limite connue.** Un loueur de logements facture ses loyers en ligne exonérée (cahier/4 · D7), sans contrat ni dépôt de PILIQI ; la création d'un établissement de code 68.20 ne propose pas « Location » et dit la limite.
  - Conséquences : une ligne des limites connues ; `ETUDE-TYPES-D-ACTIVITE.md` à corriger (C5).
- **b. Oui, avec le bail d'habitation :** dépôt plafonné, délais de restitution, quittances, révision du loyer.
  - Conséquences : un chapitre de règles et des écrans nouveaux ; un juriste à consulter.

### Q8.6 · Un planning des chambres et des réservations ?

**Écran changé.** Aucun avec l'option a ; un écran nouveau avec l'option b.

**Le contexte.**
- Un hôtel sait quelles chambres sont libres et reçoit les réservations des plateformes par un logiciel de gestion hôtelière ou un gestionnaire de canaux.
- PILIQI facture le séjour ; il ne sait pas quelle chambre est occupée.

**Les options.**
- **a. Recommandée : hors de PILIQI, limite connue ;** le séjour se saisit à la facturation ; une réservation payée d'avance est un acompte (cahier/4 · S20).
  - Conséquences : une ligne des limites connues d'un établissement « Hébergement ».
- **b. Un planning simple** (hébergements × jours), avec réservations et acomptes.
  - Conséquences : un écran, une table, des conflits de réservation à tester.
- **c. Une liaison avec les gestionnaires de canaux** (partie 23).
  - Conséquences : une intégration par prestataire.

### Q8.7 · Proposer les tarifs de la taxe de séjour depuis le catalogue de la DGFiP ?

**Écran changé.** N8.1, onglet « Tarifs ».

**Le contexte.**
- La DGFiP publie avant le 15 octobre, en fichier téléchargeable, les tarifs votés par chaque commune pour l'année suivante, avec une fiche technique (R. 2333-43 ; impots.gouv.fr [S2]).
- La règle fait tout saisir par l'établissement.
- L'établissement reste responsable de la taxe qu'il perçoit.

**Les options.**
- **a. Recommandée : oui, proposés puis confirmés.** L'éditeur charge le catalogue chaque année (référentiel du site, M8.41) ; « Proposer les tarifs du catalogue » remplit les tarifs et les taxes additionnelles de la commune de chaque hébergement ; l'établissement confirme chacun, ou le saisit à la main ; un tarif confirmé se copie et se fige.
  - Conséquences : un référentiel et une commande de l'éditeur ; la règle « l'établissement saisit » se complète ; le format du fichier se relit au lot.
- **b. Saisie seule** (règle actuelle).
  - Conséquences : rien à charger ; le contrôle au barème (D1) reste.
- **c. Appliqués d'office, sans confirmation.**
  - Conséquences : une erreur du fichier se répercute sur toutes les factures sans que l'établissement l'ait vue.

### Q8.8 · Que continue un établissement en lecture seule pour ses activités ?

**Écran changé.** N8.1, N8.4, N8.6, N8.8 et N8.9 (boutons montrés en lecture seule).

**Le contexte.**
- La règle : une société ou un établissement suspendu, fermé, résilié ou révoqué est en lecture seule (consultation et téléchargements), « plus aucune vente ni aucun e-mail aux clients ».
- Des obligations envers des tiers continuent : la taxe de séjour perçue se déclare et se reverse à la commune (L. 2333-34) ; la retenue d'un chantier reçu arrive à échéance ; un dépôt reste dû au locataire.
- Une règle laisse déjà continuer un geste envers un tiers : le visa d'un bordereau de détaxe se note encore dans une société suspendue ou résiliée (`territoires-et-ventes-hors-de-france.md`) ; aucune règle ne dit qu'un paiement d'une facture existante s'enregistre encore. L'étude de la partie 7 a posé la même question pour la rétractation (C6 de l'étude de la partie 7).

**Les options.**
- **a. Recommandée : continuent l'état et le reversement de la taxe de séjour, la note d'une réception ou d'une opposition, l'encaissement d'une retenue échue et le rendu d'un dépôt ;** aucune vente, aucune situation, aucun contrat, aucun dépôt reçu, aucun e-mail ; un bandeau le dit.
  - Conséquences : `societe-et-etablissements.md` à compléter ; un rendu en espèces demande une caisse ouverte, ce que la lecture seule ne permet sans doute pas (à confirmer par l'éditeur avec cette question) : le rendu se ferait alors par virement ou par chèque.
- **b. Tout reste en lecture seule ;** l'établissement règle ces obligations hors de PILIQI.
  - Conséquences : rien à coder ; l'état de la taxe de séjour se télécharge encore ; le reversement et le rendu du dépôt ne se tracent pas.

## 6. Écrans nouveaux à dessiner, analyse des écrans existants et défauts à proposer

Les écrans nouveaux suivent le style des images acceptées des modules 1 et 2 : cartes à icône, chiffres mis en avant, puces d'état (« Établi », « Reversé », « À établir », « En retard », « Ouvert », « Réceptionné », « Opposition », « Échue », « Pas encore due », « Signé », « Clos », « Dépôt à rendre », « En vigueur », « Expirée »), filtres en pastilles, menu « ⋯ », peu de texte, explications dans les bulles « i », indigo dans le panneau d'un établissement, vert dans l'espace de la société. Les messages entre guillemets entrent au catalogue. Un geste qui ne change que l'affichage n'appelle jamais le serveur ; les chiffres clés lisent `totaux_activites_jour`, jamais tous les documents.

Accès commun : un écran d'une activité ne s'ouvre que dans un établissement qui l'a cochée ; ailleurs, sa route répond « Page introuvable. », sans dire que l'activité existe ailleurs. Aucun compte d'un cabinet, aucun expert-comptable déclaré n'ouvre un écran de cette partie dans un établissement d'un client (`cabinets.md`) ; ils lisent les états, les retenues et les dépôts depuis le dossier du client (parties 14 et 16). Une société non validée, un régime de TVA à choisir, un numéro TGCA à saisir à Saint-Martin refusent toute émission avec le message de leur règle ; les réglages (hébergements, tarifs, attestations) se préparent déjà. Une société suspendue, résiliée ou révoquée, un établissement fermé ou cédé lisent et téléchargent tout, et ne font plus que ce que Q8.8 laisse. Aucun écran ne désigne une ligne par son `id`, seulement par son uuid.

### N8.1 · « Taxe de séjour » (partie 8, page de l'établissement « Hébergement »)

- **Accès.** Un établissement « Hébergement », hors Saint-Martin ; à Saint-Barthélemy et à Saint-Pierre-et-Miquelon, la page montre la taxe de 5 % et l'état mensuel de la collectivité (règle existante), sans tarifs par catégorie. Lecture : qui voit les factures de l'établissement ; réglages, états et reversements : selon les autorisations de M8.55.
- **Contenu.**
  - Chiffres : taxe collectée dans la période en cours, à reverser à la prochaine date, dernier reversement.
  - Onglet « Hébergements » : une carte par hébergement : libellé, nature, catégorie, adresse, numéro de déclaration (puce « Numéro manquant » pour un meublé sans lui), les quatre prestations et ce qu'elles donnent (« Taux de l'hébergement » ou « Exonérée », D3).
  - Onglet « Tarifs » : pastilles par année ; pour chaque nature et catégorie, le tarif ou le taux et son plafond, le plancher et le plafond du barème de l'année, la source (« Catalogue de la DGFiP, confirmé le … » ou « Saisi »), la puce « Hors barème, confirmé ».
  - Onglet « Taxes additionnelles » : chaque taxe, son pourcentage, ses dates ; celles proposées pour le département, à confirmer.
  - Onglet « États et reversements » : une ligne par période : collecté, état établi le, reversé le, montant, puce ; « Télécharger » en PDF et en tableur.
  - Onglet « Réglages » : taxe au réel ou au forfait, « Commune sans taxe de séjour », périodes de perception et dates de reversement de la délibération, bénéficiaire, plateformes utilisées.
- **Boutons.** « Ajouter un hébergement » ; « Proposer les tarifs du catalogue » (Q8.7) ; « Ajouter un tarif » ; « Confirmer » ; « Établir l'état » ; « Télécharger (PDF) » ; « Télécharger (tableur) » ; « Noter le reversement ».
- **États.** Aucun hébergement : « Ajoutez votre premier hébergement pour calculer la taxe de séjour. » ; aucun tarif pour l'année qui vient au 1er décembre : bandeau orange ; taxe au forfait : « Taxe au forfait : rien ne s'ajoute à vos factures ; la taxe est une charge de l'établissement. », seuls les réglages restent ; catalogue de l'année pas encore publié : « Le catalogue des tarifs de [année] n'est pas encore publié. » ; état établi : ses lignes ne changent plus ; date de reversement passée sans reversement : puce « En retard » et rappel de l'intérêt de 0,20 % par mois ; lecture seule : selon Q8.8.

### N8.2 · « Séjour » (partie 8, fenêtre de 004, 030, 043 et de 067, ouverte à l'ajout d'une nuitée)

- **Accès.** Qui vend dans un établissement « Hébergement ».
- **Contenu.** Hébergement ; arrivée ; départ (le nombre de nuits se calcule) ; personnes ; exonérés et non assujettis, par motif (mineurs, saisonniers employés dans la commune, hébergement d'urgence, relogement temporaire, loyer sous le seuil de la commune, domiciliés dans la commune) ; case « Taxe collectée par la plateforme » et son nom ; le calcul nuit par nuit (part communale, chaque taxe additionnelle, personnes taxées) et le total, calculés dans le navigateur avec le tarif chargé avec l'écran.
- **Boutons.** « Valider le séjour » ; « Annuler ».
- **États.** Aucun tarif pour une nuit : « Aucun tarif de taxe de séjour pour la nuit du JJ/MM : ajoutez-le dans « Taxe de séjour ». », la vente refusée, sauf « Commune sans taxe de séjour » ; exonérés plus nombreux que les personnes : refusé ; départ avant l'arrivée : refusé ; plateforme cochée : « La plateforme collecte la taxe : aucune ligne « Taxe de séjour ». » ; document émis : la fenêtre se relit sur sa fiche, avec « Signaler un départ sans paiement » si le document reste impayé (D2).

### N8.3 · « Chantiers » (partie 8, page de l'établissement « Chantiers »)

- **Accès.** Qui voit les factures de l'établissement ; « Ouvrir un chantier » : autorisation de M8.55.
- **Contenu.** Chiffres : chantiers ouverts, reste à facturer, retenues à encaisser, retenues échues. Liste : client, adresse du chantier, devis, avancement, facturé, payé, retenue, réception, puce (« Ouvert », « Réceptionné », « Opposition », « Soldé »). Filtres en pastilles.
- **Boutons.** « Ouvrir un chantier » (depuis un devis accepté) ; « ⋯ ».
- **États.** Aucun chantier : « Ouvrez un chantier depuis un devis accepté. » ; aucun devis accepté : le bouton le dit ; aucune attestation d'assurance en vigueur : bandeau de D6.

### N8.4 · Fiche d'un chantier (partie 8, avec ses fenêtres « Ajouter un avenant », « Noter la réception », « Noter une opposition »)

- **Accès.** Comme N8.3.
- **Contenu.** En-tête : client, adresse, devis initial, ouvert le, retenue (taux, déduite, caution ou consignation et consignataire), attestation d'assurance de l'ouverture. Grille des lignes du devis et des avenants : TTC, avancement cumulé, facturé. Situations : numéro, date, TTC, retenue, acomptes imputés, net, payé. Avenants : devis, état, montant. Réception : date, avec ou sans réserves, réserves, procès-verbal, réserves levées. Opposition : date, motif, lettre, levée.
- **Boutons.** « Nouvelle situation » ; « Facture de solde » ; « Ajouter un avenant » ; « Noter la réception » ; « Réserves levées » ; « Noter une opposition » ; « Lever l'opposition » ; « Encaisser la retenue » (échue) ; « ⋯ ».
- **États.** Sans attestation en vigueur à l'ouverture : « Nouvelle situation » montre le message de D6 ; avec une opposition ouverte : puce « Opposition », la retenue n'est pas due ; soldé : lecture ; lecture seule : selon Q8.8.

### N8.5 · « Nouvelle situation » (partie 8, page depuis N8.4)

- **Accès.** Qui peut émettre une facture dans l'établissement.
- **Contenu.** Pour chaque ligne : TTC au devis, avancement du dernier document, nouvel avancement en %, TTC de la situation, calculé dans le navigateur ; puis TTC, TVA par taux, acomptes imputés, retenue, net à payer ; la mention de certification (D5) quand une ligne porte « Travaux dans un logement » ; l'autoliquidation (nature d'opération) ; l'attestation jointe (D6) ; date.
- **Boutons.** « Aperçu » (affichage seul) ; « Émettre la situation » ; « Annuler ».
- **États.** Avancement sous celui du dernier document : « L'avancement de cette ligne ne peut pas descendre sous 60 % : corrigez par un avoir. » ; au-delà de 100 % : refusé ; aucune ligne avancée : refusé ; « Facture de solde » : chaque ligne à 100 %.

### N8.6 · « Retenues à encaisser » (partie 8, page de l'établissement, depuis l'« À faire », 001 et N8.3)

- **Accès.** Qui voit les factures ; « Encaisser » : qui encaisse.
- **Contenu.** Chantier, client, facture, montant, échéance, payeur prévu (client ou consignataire), puce (« Pas encore due », « Échue », « Opposition », « Caution »). Chiffres lus dans `totaux_activites_jour`.
- **Boutons.** « Encaisser » (fenêtre du paiement, payeur choisi) ; filtres.
- **États.** Aucune retenue : « Aucune retenue en cours. » ; une retenue sous opposition : « Encaisser » absent.

### N8.7 · « Contrats de location » (partie 8, page de l'établissement « Location »)

- **Accès.** Qui voit les factures ; « Nouveau contrat » : autorisation de M8.55.
- **Contenu.** Numéro (Q8.4), client, objet, début, fin, prochaine échéance, dépôt reçu, rendu et gardé, puce (« Brouillon », « Signé », « En cours », « Clos », « Dépôt à rendre »).
- **Boutons.** « Nouveau contrat » ; « Loyers à émettre » (selon Q8.4) ; filtres.
- **États.** Aucun contrat : « Créez votre premier contrat de location. »

### N8.8 · Fiche d'un contrat de location (partie 8, et « Nouveau contrat »)

- **Accès.** Comme N8.7.
- **Contenu.** Client ; objet (lignes de services de location) ; début, fin ; prix et périodicité (Q8.4) ; « Moyen de transport » et durée (D8) ; dépôt prévu ; section « Dépôt » (mouvements : reçu, rendu, gardé, motif, reçu d'indemnité ou paiement) ; section « Factures » (loyers émis et à émettre) ; PDF du contrat (Q8.4).
- **Boutons.** « Enregistrer » ; « Signer » ou « Envoyer pour accord » (Q8.4) ; « Recevoir le dépôt » ; « Rendre » ; « Garder une part » ; « Préparer les loyers » ; « Émettre » ; « Clore le contrat ».
- **États.** Clos avec un dépôt non rendu : puce « Dépôt à rendre » ; moyen de transport plus de trente jours et client établi hors de France : « Cette location se taxe hors de France : PILIQI ne la gère pas. » ; lecture seule : selon Q8.8.

### N8.9 · « Recevoir un dépôt », « Rendre le dépôt », « Garder une part du dépôt » (partie 8, fenêtres de N8.8)

- **Accès.** Qui encaisse dans l'établissement, sa caisse ouverte (règle existante).
- **Contenu.**
  - Recevoir : montant (le dépôt prévu proposé), mode, part « taxable dès l'encaissement » (D8), bulle « i ».
  - Rendre : montant, au plus ce qui reste, mode.
  - Garder : montant, au plus ce qui reste ; motif : « Régler une facture restée due » (liste des factures dues du client), « Perte ou destruction du bien », « Remise en état du bien loué » (document selon la réponse à C1) ; ce que le geste produit, dit avant la validation.
- **Boutons.** « Recevoir » ; « Rendre » ; « Garder » ; « Annuler ».
- **États.** Caisse fermée : « Ouvrez votre caisse pour recevoir ou rendre un dépôt. » ; au-delà du reste : refusé ; dépôt plus grand que le prix du contrat : avertissement de D8 ; part gardée pour une facture : jamais en espèces (règle existante).

### N8.10 · « Attestations d'assurance » (partie 8, section de 100 dans l'espace de la société, et rappel dans chaque établissement « Chantiers »)

- **Accès.** Dans l'espace de la société : propriétaire et administrateur autorisé (M8.55). Dans le panneau d'un établissement « Chantiers » : seulement l'attestation qui le couvre, jamais la liste des établissements couverts ni leur nombre, qui révéleraient les autres établissements.
- **Contenu.** Dans l'espace de la société : assureur, contrat, période, activités couvertes, couverture géographique, établissements couverts, PDF, puce (« En vigueur », « Finit dans 30 jours », « Expirée », « À venir »). Dans l'établissement : assureur, période, activités couvertes, PDF, puce.
- **Boutons.** Dans l'espace de la société : « Déposer une attestation » ; « Voir » ; « Établissements couverts ». Dans l'établissement : « Voir ».
- **États.** Aucune attestation dans une société qui a un établissement « Chantiers » : bandeau rouge dans l'« À faire » ; expirée : puce rouge, documents bloqués selon D6 ; fichier refusé : message des fichiers reçus (`emails-audit-fichiers.md`).

### N8.11 · « Séjours en cours » (partie 8, page de l'établissement « Hébergement », seulement si Q8.3 reçoit la réponse a)

- **Contenu.** Liste : hébergement, client, arrivée, départ prévu, total provisoire ; fiche : nuitées, consommations et leur origine (caisse, vendeur, instant), lignes annulées barrées avec qui et quand.
- **Boutons.** « Ouvrir un séjour » ; « Ajouter » ; « Annuler une ligne » ; « Imprimer la note provisoire » ; « Facturer le séjour ».
- **États.** Départ passé : puce orange ; facturé : lecture seule, lien vers le document.

### N8.12 · « Tables » (partie 8, fenêtre de 004, 030 et 043, seulement si Q8.2 reçoit la réponse a ou c)

- **Contenu.** Tables ouvertes : numéro, couverts, total, ouverte depuis, vendeur.
- **Boutons.** « Nouvelle table » ; « Reprendre » ; « Imprimer l'addition » ; « Encaisser ».
- **États.** Deux vendeurs sur la même table : le second voit « Cette table vient d'être modifiée : rechargez-la. » ; clôture du jour : les tables encore ouvertes sont abandonnées.

### Analyse des écrans existants (12 entrées : images 004, 067, 071 et 100 vues ; les autres lues par leur code pour leur seule donnée ; aucune n'appartient à la partie 8)

Chaque entrée ne liste que ce qui manque à l'écran ; il ne se redessine pas (décision de l'éditeur du 09/12/2026).

**E8.1 · 004, 030, 043 « Caisse »**

- **Route et partie.** `{"v":"m","g":"MTR","t":"caisse"}` (030 VIN, 043 LYO) ; partie 6.
- **Verdict.** Incomplet pour un établissement « Restauration », « Hébergement » ou « Location ».
- **Ce qui manque.**
  - Le choix « Sur place » ou « À emporter » (Q8.1) et le taux qu'il donne.
  - La fenêtre « Séjour » à l'ajout d'une nuitée (N8.2) et la ligne « Taxe de séjour ».
  - « Tables » (Q8.2, N8.12) ; « Mettre sur la chambre » (Q8.3).
  - « Recevoir » et « Rendre » un dépôt depuis la caisse ouverte (N8.9).
- **Défauts.** F6.2 de l'étude de la partie 6 (« Magasin »).

**E8.2 · 066 « Créer Devis »**

- **Route et partie.** `{"v":"m","g":"MTR","t":"devis","x":"new"}` ; partie 7.
- **Verdict.** Incomplet pour un établissement « Chantiers » (D7 de `PARTIES-ET-ECRANS.md`).
- **Ce qui manque.**
  - La mention de certification du modèle en vigueur, une par taux (D5) ; les cases « Réparation ou entretien » et la mention allégée sous 1 000 € TTC.
  - L'attestation d'assurance jointe, et son refus sans attestation (D6) ; les mentions d'assurance (règle existante).
  - « Avenant au chantier » : le chantier désigné (D7).
  - La retenue de garantie prévue (taux, caution, consignation), reprise par le chantier.

**E8.3 · 067 « Créer Facture »**

- **Route et partie.** `{"v":"m","g":"MTR","t":"factures","x":"new"}` ; partie 6.
- **Verdict.** Incomplet (D8 de `PARTIES-ET-ECRANS.md`).
- **Ce qui manque.**
  - La nuitée et sa fenêtre « Séjour » (N8.2), la ligne « Taxe de séjour », le numéro de déclaration du meublé (D3).
  - La nature « Réservation non honorée » (D4).
  - Le chantier, le numéro de situation, la retenue, la caution ou la consignation (N8.5 pour la situation elle-même).
  - La mention de certification, la mention de l'urgence (D5), l'attestation jointe (D6).
  - « Sur place » ou « À emporter » (Q8.1).
- **Défauts.** F6.2 (« Magasin ») et F6.7 (« Un acompte reçu avant la facture ne s'enregistre pas encore ») de l'étude de la partie 6.

**E8.4 · Fiches d'une facture, d'un ticket et d'un avoir (code seul)**

- **Route et partie.** `{"v":"m","g":"MTR","t":"factures","x":"<id>"}` ; partie 6 ; aucune image.
- **Verdict.** Incomplet.
- **Ce qui manque.**
  - Le séjour (relu), « Signaler un départ sans paiement » (D2).
  - Le chantier et la situation, la retenue et son échéance, l'encaissement de la retenue (N8.6).
  - La copie de la mention de certification et l'attestation jointe.
  - Sur un avoir d'une situation, l'avancement ramené par ligne (règle existante).
  - Le reçu d'indemnité d'un dépôt gardé (règle existante, selon C1).

**E8.5 · 070 « Nouveau produit »**

- **Route et partie.** `{"v":"m","g":"MTR","t":"produits","x":"new"}` ; partie 5.
- **Verdict.** Incomplet, déjà relevé : les deux taux et les composants d'un menu (M5.38, M5.40, M5.41 de l'étude de la partie 5).
- **Ce qui manque en plus.** Une formule à prix unique d'un établissement « Hébergement » (chambre et petit-déjeuner) garde ses composants comme un menu, la part d'hébergement servant de base à la taxe proportionnelle (D1).

**E8.6 · 071 « Nouveau service »**

- **Route et partie.** `{"v":"m","g":"MTR","t":"services","x":"new"}` ; partie 4.
- **Verdict.** Incomplet, déjà relevé : « Travaux dans un logement » (E4.6, M4.29 de l'étude de la partie 4) et la catégorie du lieu (D5 et C8 de l'étude de la partie 4).
- **Ce qui manque en plus.**
  - « Travaux soumis à l'assurance décennale », cochée d'office dans un établissement « Chantiers » (D6).
  - « Réparation ou entretien » (D5).
  - Pour une nuitée : l'hébergement vendu (D1, D3) ; pour une location : « Moyen de transport » (D8).

**E8.7 · 100 « Identité et paramètres fiscaux »**

- **Route et partie.** `{"v":"soc","t":"id"}` ; partie 1 ; image vue, sans la section « Assurance professionnelle », qui n'est que dans le code (`pgSocId`, app-real3.js).
- **Verdict.** Incomplet.
- **Ce qui manque.** La section « Attestations d'assurance » (N8.10), avec la période de chaque attestation et son fichier, et l'aide juste (F8.1).
- **Défauts.** F8.1.

**E8.8 · Création d'un établissement et sa fiche (activités)**

- **Route et partie.** Espace de la société, création d'un établissement (images du module 1, `en-cours/images-module-1` ; `ACTIVITES_M1` et `activitesProposees`, app-m1.js) ; partie 1.
- **Verdict.** Incomplet.
- **Ce qui manque.**
  - Les limites connues de chaque activité : fiche de police (hôtels, meublés, chambres d'hôtes, campings), envoi en cuisine, planning des chambres (Q8.6), location de logements (Q8.5), location longue d'un moyen de transport hors de France (D8).
  - Pour « Hébergement » : le premier hébergement (nature, catégorie, adresse, numéro) ou le renvoi à N8.1.
- **Défauts.** F8.2.

**E8.9 · 011, 050 « Clôtures de caisse » et 010, 036, 049 relevés de caisse**

- **Route et partie.** `{"v":"m","g":"MTR","t":"clotures"}` (050 LYO), `{"v":"m","g":"MTR","t":"releves"}` (036 VIN, 049 LYO) ; partie 6.
- **Verdict.** Incomplet.
- **Ce qui manque.** Les dépôts reçus, rendus et gardés et les indemnités, comptés à part ; la taxe de séjour collectée, hors chiffre d'affaires (règle existante) ; selon Q8.3, les séjours en cours ; selon Q8.2, les tables abandonnées.

**E8.10 · 001, 028, 040 « Tableau de bord »**

- **Route et partie.** `{"v":"m","g":"MTR","t":"dash"}` (028 VIN, 040 LYO) ; partie 11.
- **Verdict.** Incomplet.
- **Ce qui manque.** Dans l'« À faire » : retenues échues, état de la taxe de séjour à établir, reversement en retard, attestation qui finit, dépôts à rendre, tarifs de l'année qui vient ; une tuile des retenues à encaisser lue dans `totaux_activites_jour`, jamais en retard avant son échéance (règle existante).

**E8.11 · 014, 053, 108 « Télécharger les documents »**

- **Route et partie.** `{"v":"m","g":"MTR","t":"dl"}` (053 LYO), `{"v":"s","t":"dl"}` (108) ; partie 11.
- **Verdict.** Incomplet.
- **Ce qui manque.** Les états de la taxe de séjour et les reversements, les situations et les retenues, les contrats et les mouvements des dépôts, par période (règle existante pour les états).

**E8.12 · 025, 063 « Factures et devis »**

- **Route et partie.** `{"v":"m","g":"MTR","t":"pfact"}` (063 LYO) ; partie 7.
- **Verdict.** Incomplet pour un établissement « Chantiers ».
- **Ce qui manque.** Le taux de retenue de garantie par défaut et son mode (déduite, caution, consignation) ; une ligne qui dit que l'attestation d'assurance se joint d'office aux devis et aux factures des travaux soumis (D6).

### Défauts à proposer à l'éditeur

Ce qui est faux sur un écran existant, et non manquant. Chaque correction garde l'aspect de l'écran : seuls le texte, la liste ou le comportement en cause changent. Chacune attend l'accord de l'éditeur. F6.2 et F6.7 de l'étude de la partie 6 et C8 de l'étude de la partie 4 valent aussi pour 004, 067 et 071 : reprises, non comptées ici.

| Repère | Écrans | Ce qui est faux | Source | Proposition |
|---|---|---|---|---|
| F8.1 | 100 (`pgSocId`, app-real3.js), section « Assurance professionnelle » | Aide « Facultative. Renseignée, elle s'imprime dans le pied… », sans exception. | `documents-de-vente.md` (assurance obligatoire dans un établissement « Chantiers ») ; cahier/4 · D6 ; code des assurances, L. 243-2 (D6) | « Facultative, sauf pour un établissement « Chantiers » : la loi impose alors l'assurance et joint son attestation aux devis et aux factures. » |
| F8.2 | Création d'un établissement (`activitesProposees`, app-m1.js) | Un code 55 (hébergement) ne propose que « Hébergement », alors que la règle veut qu'un hébergement qui sert le petit-déjeuner ou des repas coche aussi « Restauration ». | `prix-et-tva.md` (« Hébergement ») ; cahier/4 · D5 | Proposer « Hébergement » cochée et « Restauration » à cocher, avec la bulle « Vous servez le petit-déjeuner ou des repas ? Cochez aussi Restauration. » |

### Messages et « À faire » du module

| Texte | Qui le voit | Où | Jamais | Vient de |
|---|---|---|---|---|
| « Le plafond [année] de cette catégorie est de … € : la loi applique ce plafond. » | Qui règle les tarifs | N8.1 | Tarif dans le barème | D1 |
| « Aucun tarif de taxe de séjour pour la nuit du JJ/MM : ajoutez-le dans « Taxe de séjour ». » | Qui vend | N8.2 | « Commune sans taxe de séjour » | D1 |
| « La plateforme collecte la taxe : aucune ligne « Taxe de séjour ». » | Qui vend | N8.2 | Case non cochée | D2 |
| « État de la taxe de séjour à établir avant le JJ/MM. » | Qui établit l'état | « À faire » de l'établissement | Taxe au forfait ; autre établissement | D2 |
| « Reversement en retard depuis le JJ/MM : un intérêt de 0,20 % par mois s'ajoute (CGCT, L. 2333-38). » | Qui note le reversement | N8.1, « À faire » | Reversement noté | D2 |
| « Signalez ce départ au maire avant le JJ/MM (CGCT, L. 2333-35). » | Qui signale le départ | Fiche du document | Document payé | D2 |
| « Ce meublé n'a pas de numéro de déclaration : la loi l'exige sur toute offre (code du tourisme, L. 324-2). » | Qui règle les hébergements | N8.1 | Autres natures | D3 |
| « Déclarez le motif « location d'un logement, hors hébergement » dans l'identité de la société pour vendre la nuitée de ce meublé. » | Qui vend ; le propriétaire dans l'« À faire » de la société | N8.2, 067 | Hébergement avec trois prestations | D3 ; cahier/4 · D7 |
| « Réservation du … au … non honorée » | Le client | Facture | — | D4 |
| « Ces travaux sont au taux de … % : la mention de certification du client est obligatoire (BOI-TVA-LIQ-30-20-90-40). » | Qui émet | 066, 067, N8.5 | Moins de 1 000 € de réparation ; urgence ; attestation annuelle | D5 |
| « Déposez l'attestation d'assurance décennale en vigueur au JJ/MM/AAAA : la loi impose de la joindre à ce document (code des assurances, L. 243-2). » | Qui émet ou envoie | 066, 067, N8.4, N8.5 | Travaux non soumis | D6 |
| « Votre attestation d'assurance finit le JJ/MM : déposez la suivante. » ; dans l'établissement : « L'attestation d'assurance de l'établissement finit le JJ/MM. », sans rien dire des autres établissements | Propriétaire, administrateur ; qui émet dans un établissement « Chantiers » couvert | « À faire » de la société et de l'établissement | Autre établissement | D6 |
| « Retenue de garantie échue : à encaisser. » | Qui encaisse | « À faire », N8.6 | Opposition ouverte ; avant l'échéance | D7 |
| « Dépôt de garantie à rendre : contrat clos le JJ/MM. » | Qui encaisse | « À faire », N8.7 | Dépôt soldé | D8 |
| « Ce dépôt dépasse le prix de la location : la part excédentaire est taxable dès l'encaissement. » | Qui encaisse | N8.9 | Dépôt au plus égal au prix | D8 |
| « Addition provisoire, ne vaut pas ticket » | Le client | Addition imprimée | Ticket | Q8.2 |

## 7. Contradictions

Seules les contradictions entre deux textes sont ici ; un écran qui contredit une règle est un défaut (F8.1, F8.2). Le protocole veut qu'une contradiction se soumette à l'éditeur : chaque proposition attend son accord.

**C1 · La part du dépôt gardée pour une remise en état**

- `prix-et-tva.md`, `paiements-et-avoirs.md` et cahier/4 · R1 : « pour un dommage au bien loué, c'est une indemnité, hors du champ de la TVA », avec un reçu d'indemnité ; exemple : rayure réparée pour 80,00 €, « 80,00 € d'indemnité sans TVA ».
- BOI-TVA-BASE-10-10-10, § 20 : les loueurs comprennent les dépôts dans leur base « au moment où se réalise le risque (non-paiement des loyers à leur terme, remise en état des biens loués) que ces dépôts sont destinés à couvrir » (CE, 30/09/1981, n° 17343) ; § 30 : le dépôt gardé « en raison des frais de remise en état du véhicule » devient imposable, réputé TTC (4 000 € : base de 3 333,33 €, TVA de 666,67 €) [S11].
- BOI-TVA-BASE-10-10-50 : § 186, les sommes qui libèrent le preneur de son obligation de remise en état sont la contrepartie d'un service ; § 245 à § 249, l'indemnité qui paie la perte du bien à sa valeur vénale n'est pas imposable ; § 300, une somme qui a pour seul objet de réparer un préjudice ne l'est pas [S12].
- La ligne de partage est donc entre la remise en état que le contrat met à la charge du locataire, contrepartie de la location, et la perte ou la destruction du bien, réparée à sa valeur vénale. cahier/4 · R1 posait déjà la question au professionnel.
- Options pour l'éditeur :
  - **a. Recommandée :** la part gardée pour une remise en état est taxable au taux de la location, réputée TTC : PILIQI émet une facture « Frais de remise en état » que le dépôt paie (mode « Dépôt de garantie », TVA exigible ce jour-là) ; seule la perte ou la destruction du bien, payée à sa valeur vénale, reste une indemnité hors du champ, avec son reçu d'indemnité. L'exemple de la règle devient : rayure de 80,00 € TTC à 20 %, TVA 13,33 €.
  - **b.** Garder cahier/4 · R1 tel qu'il est ; le risque d'un rappel de TVA reste à l'établissement.
  - **c.** Garder cahier/4 · R1 jusqu'à la réponse du professionnel, avec une aide qui dit la doctrine.

**C2 · Aucun taux réduit des travaux sans certification**

- `prix-et-tva.md` : la case « Travaux dans un logement » n'ouvre le taux réduit « que si le devis ou la facture porte la mention par laquelle le client certifie les conditions » ; « sans elle, PILIQI ne propose ni n'accepte ces taux sur une ligne de travaux ».
- BOI-TVA-LIQ-30-20-90-40 : § 90, moins de 1 000 € TTC de réparation et d'entretien, sans mention ; § 105, attestation annuelle d'un opérateur ; § 140 à § 180, travaux d'urgence, mention du prestataire ; § 230, certification oubliée de bonne foi [S10].
- Proposition : D5, points 5 à 9.

**C3 · L'article cité pour l'état de la taxe de séjour**

- `prix-et-tva.md` : « PILIQI établit l'état de chaque période, avec ce que demande le code général des collectivités territoriales (R. 2333-51) ».
- L'édition du CGCT du 29/11/2026, qui ne garde que les articles en vigueur, n'a pas d'article R. 2333-51 (R. 2333-50 est suivi de R. 2333-53) : abrogé ou renuméroté ; Légifrance n'a pas pu être lu pour le dire. Le contenu de la déclaration est à L. 2333-34, III [S1].
- Proposition : citer L. 2333-34, III, et sa liste (D2).

**C4 · Un numéro d'enregistrement par établissement, de treize chiffres**

- `cahier/2` : `etablissements.numero_enregistrement_hebergeur char(13)`, contrainte `^[0-9]{13}$`, « (Saint-Barthélemy, Saint-Pierre-et-Miquelon) ».
- Code du tourisme, L. 324-1-1 et L. 324-2 : chaque meublé de tourisme a son numéro de déclaration, en métropole comme ailleurs, porté sur toute offre [S4] ; CGCT, L. 2333-34, III : l'état reprend le numéro de chaque hébergement [S1]. Un établissement qui loue plusieurs meublés en a plusieurs ; aucun texte lu n'en fixe le format, et un code de commune de Corse contient 2A ou 2B.
- Proposition : garder la colonne de l'établissement pour Saint-Barthélemy et Saint-Pierre-et-Miquelon, si leurs textes la demandent (`LOIS-COLLECTIVITES-D-OUTRE-MER.md`) ; le numéro d'un meublé passe à `hebergements`, sans format imposé (M8.38, M8.53).

**C5 · La location de logements rattachée à « Location »**

- `ETUDE-TYPES-D-ACTIVITE.md` : « Location » couvre les « logements 68.20G, 68.20H », avec « D7 pour le logement nu ».
- `societe-et-etablissements.md` : « Location » ouvre des contrats à durée et des dépôts, sans rien du bail d'habitation (loi n° 89-462, art. 22, lue en résumé [S15]) ; la maquette ne propose aucune activité au code 68.
- Proposition : Q8.5, option a : la location de logements est une limite connue, facturée en ligne exonérée.

**C6 · Le plan dit qu'un dépôt ne paie jamais un loyer**

- `PLAN-BASE-DANS-LE-NAVIGATEUR.md`, module 8 : le dépôt « ne paie jamais un loyer impayé ».
- `paiements-et-avoirs.md`, `prix-et-tva.md`, cahier/4 · R1 : la part gardée pour une facture restée due du même client (loyer, frais) en est un paiement, du mode « Dépôt de garantie ».
- Proposition : la règle prime (protocole) ; le plan, arrêté avec la base de la maquette, ne se corrige pas ; le lot L33 suit `paiements-et-avoirs.md`, ce que son entrée dans `cahier/5-plan-de-construction.md` doit rappeler.

**C7 · Toute nuitée au taux de l'hébergement**

- `prix-et-tva.md` : « la nuitée d'un établissement « Hébergement » est au taux de l'hébergement du territoire ».
- CGI, 261 D, 4° : la location meublée est exonérée, sauf l'hébergement hôtelier et le logement meublé qui offre au moins trois des quatre prestations [S7].
- Proposition : D3.

## 8. Sources lues

Toutes lues ou cherchées le 10/12/2026. Les codes se lisent dans les éditions XML de codes.droit.org (Légifrance refuse la lecture automatique) ; les articles de TVA s'y lisent dans le CGI, en vigueur jusqu'au 31/12/2026, l'édition du CIBS du 10/10/2026 n'ayant pas encore son livre de la TVA.

- **[S1] Code général des collectivités territoriales**, édition du 29/11/2026 (codes.droit.org) — lue : L. 2333-26, L. 2333-28-1 (loi n° 2026-103 du 19/02/2026, art. 41), L. 2333-29, L. 2333-30 (loi n° 2025-127, art. 101), L. 2333-31, L. 2333-33, L. 2333-34, L. 2333-34-1, L. 2333-35, L. 2333-36 (loi n° 2026-534), L. 2333-37, L. 2333-38, L. 2333-43, L. 2333-43-1, L. 2333-46, L. 2531-17, L. 2531-18, L. 3333-1, L. 4332-4, L. 4332-5, L. 4332-6, R. 2333-43, R. 2333-44, R. 2333-46 à R. 2333-50, R. 2333-53, R. 2333-55, R. 2333-56 ; R. 2333-51 absent de l'édition.
- **[S2] Barème de la taxe de séjour applicable pour 2027** (collectivites-locales.gouv.fr, PDF lu en image) ; **impots.gouv.fr, page « Taxe de séjour »** (modifiée le 15/10/2026 : catalogue des tarifs en fichier .zip publié avant le 15 octobre, avec sa fiche technique) ; **collectivites-locales.gouv.fr** (application DELTA, mini-site taxesejour.impots.gouv.fr, simulateur, plateforme FARITAS en expérimentation) — lus.
- **[S3] Guide pratique de la taxe de séjour de la DGCL**, fiche 6 — pages copiées le 08/12/2026, relues le 10/12/2026 : calcul de la taxe proportionnelle, coût de la nuitée hors taxes, exemples des taxes additionnelles.
- **[S4] Code du tourisme**, édition du 21/11/2026 (codes.droit.org) — lue : L. 324-1-1 (loi n° 2024-1039), L. 324-2, L. 324-2-1.
- **[S5] Code de l'entrée et du séjour des étrangers et du droit d'asile**, édition du 21/11/2026 (codes.droit.org) — lue : R. 814-1, R. 814-2, R. 814-3.
- **[S6] Code des assurances**, édition du 20/08/2026 (codes.droit.org) — lue : L. 241-1, L. 241-2, L. 243-2, A. 243-1.
- **[S7] Code général des impôts**, édition du 21/11/2026 (codes.droit.org) — lue : 259 A (1°), 261 D (4°), 269 (2, c), 278-0 bis A (loi n° 2026-103, art. 92), 279 (a, a bis, m, n), 279-0 bis, 283 (2 nonies).
- **[S8] Code des impositions sur les biens et services**, édition du 10/10/2026 — sans le livre de la TVA ; l'ordonnance n° 2026-671 du 27/07/2026, qui reporte l'entrée en vigueur du livre II au 01/01/2027, et la sous-section L. 213-251 à L. 213-264 « Hébergement et restauration » sont connues en résumé (recherche).
- **[S9] BOI-LETTRE-000280** (version du 09/09/2026) — lu en entier : modèles de la certification, § 1 à § 50.
- **[S10] BOI-TVA-LIQ-30-20-90-40** (version du 09/09/2026) — lu : § 10 à § 290.
- **[S11] BOI-TVA-BASE-10-10-10** (publié le 11/05/2022) — lu : § 20 à § 40 (dépôts de garantie).
- **[S12] BOI-TVA-BASE-10-10-50** (publié le 11/12/2024) — lu : § 186, § 240 à § 310 ; les arrêts du Conseil d'État du 09/10/2024 (n° 472257 et n° 489947) et du 30/09/1981 (n° 17343) ne sont connus qu'à travers le BOFiP.
- **[S13] Caisse des dépôts, fiche « Marché de travaux privés - retenue de garantie (390-13) »** — lue ; **FFB, retenue de garantie** — résumé (la page de l'actualité répond 404).
- **[S14] Code de la consommation**, édition du 20/11/2026 (codes.droit.org) — lue : L. 221-28, 12°.
- **[S15] Loi n° 89-462 du 06/07/1989, art. 22** — résumé (service-public.gouv.fr en maintenance le 10/12/2026).
- **[S16] Refus et textes non lus** : Légifrance — lecture automatique refusée (403) : loi n° 71-584 du 16/07/1971, arrêté du modèle d'attestation d'assurance de L. 243-2, sort de R. 2333-51 ; service-public.gouv.fr — maintenance ; barème de 2026 — non lu ; fichier du catalogue des tarifs et sa fiche technique — non téléchargés ; spécifications externes de la facture électronique (situation, retenue) — non lues, partie 9.

## 9. Pour les pages légales du site public

À copier dans `cahier/9-site-public/pages-legales.md`, sous un titre « Partie 8 · Activités des établissements ». Mêmes conventions que les parties 2 à 7 : **Page**, **Phrase**, **Source**, **Vient de** ; crochets pour ce que l'éditeur remplit ; « Conditionnel » pour ce qui dépend d'une option.

### 9.1 Mentions légales

Rien de propre à la partie.

### 9.2 Politique de confidentialité

**PC8.1 · Les séjours et la taxe de séjour**
- Page : politique de confidentialité, partie « Les données des clients de nos clients ».
- Phrase : « Quand vous séjournez dans un hébergement qui utilise PILIQI, l'établissement garde les dates de votre séjour, le nombre de personnes et, pour la taxe de séjour, le nombre de personnes exonérées avec leur motif (par exemple « mineur »), sans nom ni date de naissance, pour déclarer la taxe à la commune ; ces données se gardent avec la facture, dix ans. La fiche de police que l'établissement peut vous faire remplir n'est pas tenue dans PILIQI. »
- [Conditionnel Q8.3, option a : « Les consommations ajoutées à votre chambre pendant le séjour se gardent avec la note, même annulées, pour prouver ce qui a été facturé. »]
- Source : RGPD, art. 13 et 28 ; CGCT, L. 2333-34, III ; CESEDA, R. 814-1 à R. 814-3.
- Vient de : D1, D2 ; cahier/4 · D5.

**PC8.2 · La certification des travaux**
- Page : politique de confidentialité, partie « Les données des clients de nos clients ».
- Phrase : « Quand vous certifiez les conditions du taux réduit de vos travaux, l'entreprise garde votre nom, l'adresse du logement et votre certification avec le devis ou la facture, dix ans, comme la loi le lui impose. »
- Source : RGPD, art. 13 ; CGI, art. 279-0 bis, 3 ; BOI-TVA-LIQ-30-20-90-40, § 100 et § 110.
- Vient de : D5.

**PC8.3 · Les contrats de location et les dépôts**
- Page : politique de confidentialité, partie « Les données des clients de nos clients ».
- Phrase : « Quand vous louez auprès d'un établissement qui utilise PILIQI, il garde votre contrat, le dépôt de garantie reçu et rendu et le motif d'une part gardée, dix ans, pour prouver ce qui a été payé et rendu. »
- Source : RGPD, art. 13 ; `caisse-et-clotures.md` (conservation de dix ans).
- Vient de : D8 ; `paiements-et-avoirs.md` (« Dépôts de garantie »).

### 9.3 Conditions générales d'utilisation

**CG8.1 · La taxe de séjour**
- Page : conditions générales d'utilisation, partie « Activités des établissements ».
- Phrase : « PILIQI calcule la taxe de séjour avec les tarifs que vous confirmez et prépare l'état de chaque période. Vous restez le collecteur : vous vérifiez les tarifs votés par votre commune, déposez l'état et reversez la taxe vous-même. »
- [Conditionnel Q8.7, option a : « Les tarifs proposés viennent du catalogue publié par l'administration ; vous les confirmez avant qu'ils s'appliquent. »]
- Source : CGCT, L. 2333-33, L. 2333-34, L. 2333-34-1.
- Vient de : D1, D2.

**CG8.2 · Les travaux**
- Page : conditions générales d'utilisation, partie « Activités des établissements ».
- Phrase : « PILIQI imprime la mention de certification publiée par l'administration et joint votre attestation d'assurance à vos devis et à vos factures. L'exactitude de la certification revient à votre client ; le choix du taux et la validité de votre assurance, à vous. »
- Source : CGI, art. 279-0 bis et 278-0 bis A ; code des assurances, L. 243-2.
- Vient de : D5, D6.

**CG8.3 · Ce que PILIQI ne fait pas pour vos activités**
- Page : conditions générales d'utilisation, partie « Activités des établissements ».
- Phrase : « PILIQI ne tient ni la fiche de police, ni le planning des chambres, ni l'envoi des commandes en cuisine, ni le bail d'habitation, ni la location de longue durée d'un moyen de transport à un client établi hors de France. »
- [Conditionnel Q8.5, option b, ou Q8.6, option b : retirer de la phrase le bail d'habitation ou le planning des chambres.]
- Source : `societe-et-etablissements.md` (limites connues).
- Vient de : D8 ; Q8.5, Q8.6 ; cahier/4 · D5.

### 9.4 Cookies et traceurs

Rien de propre à la partie.

## 10. Pour les pages de présentation du site public

Chaque phrase est prête pour la page. Elle ne dit que ce que les règles tiennent, et chacune porte sa règle d'origine. Les phrases conditionnelles ne s'écrivent que si l'éditeur retient l'option dite.

**Votre restaurant**

- « Sur place ou à emporter : chaque vente prend le bon taux de TVA, en métropole, en Corse et outre-mer. »
  - Règle : `prix-et-tva.md` (« Restauration »).
- « Vos menus à prix unique se partagent seuls entre leurs taux. »
  - Règle : `prix-et-tva.md` (« Restauration ») ; `catalogue.md`.
- [Conditionnel Q8.2, option a] « Ouvrez une table, imprimez l'addition, encaissez quand le client part. »
  - Règle : Q8.2.

**Votre hôtel, vos chambres d'hôtes, vos meublés**

- « La taxe de séjour se calcule nuit par nuit, taxes additionnelles comprises, et son état se prépare pour la commune. »
  - Règle : `prix-et-tva.md` (« Taxe de séjour au réel ») ; D1, D2.
- « PILIQI vous prévient quand un tarif sort du barème de l'année. »
  - Règle : D1.
- « Meublé ou chambre d'hôtes : PILIQI applique le taux ou l'exonération qui correspond à vos prestations. »
  - Règle : D3.
- [Conditionnel Q8.7, option a] « Les tarifs votés par votre commune vous sont proposés : vous n'avez qu'à les confirmer. »
  - Règle : Q8.7.
- [Conditionnel Q8.3, option a] « Le bar et le restaurant s'ajoutent à la chambre, tout se règle au départ. »
  - Règle : Q8.3.

**Vos chantiers**

- « Factures de situation à l'avancement, retenue de garantie et acomptes déduits au centime. »
  - Règle : `prix-et-tva.md` (« Chantiers »).
- « La retenue de garantie vous est rappelée à son échéance, jamais avant. »
  - Règle : `paiements-et-avoirs.md` ; `tableau-de-bord.md` ; D7.
- « La mention de certification du taux réduit, celle publiée par l'administration, s'imprime sur vos devis et vos factures. »
  - Règle : D5.
- « Votre attestation d'assurance décennale part avec chaque devis et chaque facture, et PILIQI vous prévient avant qu'elle expire. »
  - Règle : D6.

**Votre location**

- « Recevez, rendez ou gardez un dépôt de garantie : PILIQI le compte à part et produit le bon document. »
  - Règle : `paiements-et-avoirs.md` (« Dépôts de garantie »).
- [Conditionnel Q8.4, option a] « Vos contrats s'impriment et vos loyers se préparent seuls à chaque échéance, prêts à émettre. »
  - Règle : Q8.4.
