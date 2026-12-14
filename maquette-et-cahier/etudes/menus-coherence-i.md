# Étude de cohérence I (plan I)

## Résumé

- Écarts relevés par les scripts puis relus à l'œil : 34. Retenus et corrigés par ce plan : 22 (J1 à J22 ; les lots s'appellent I1 à I11). Renvoyés à une question sans changement de page maintenant : 8 séries de numéros (QM64). Renvoyés à l'étude QM43 : 3 (points à part). Écartés après relecture : les faux écarts du relevé (dates d'échéance, date de banque, cellules collées, horodatage du registre).
- 369 pages en 11 lots (I1 à I11, 35 pages au plus chacun). Façons : 149 « claude », 102 « cabinet », 58 « part » (dont 41 pages à part à créer dans `images-module-1d/`), 60 « copie ».
- 16 pages du plan Q (étude QM43, lots Q1 et Q2) ont aussi un écart de ce plan : elles ne sont pas dans les lots I ; voir « Points à part ».
- Cinq questions, QM60 à QM64, chacune avec son option a, appliquée sans réponse.
- Neuf lignes à ajouter aux données fixes, de la ligne 111 à la ligne 119.

## Méthode et scripts

Scripts dans `etude-coherence-i/scripts/`, tous lancés avec `python3 -I` :

- `texte.py` : texte de chaque page (écran, en-tête, menu, bande à part) dans `textes.json` (3 407 pages ; les pages `depart-*` et les pages de revue ne comptent pas). Les espaces U+00A0 et U+202F sont ramenés à l'espace.
- `voir.py`, `cherche.py` : lecture d'une page, recherche dans toutes les pages.
- `numeros.py`, `docs.py`, `ordre.py` : numéros de documents, leurs dates, montants et pages ; ordre des numéros face aux dates, série par série.
- `zdates.py` : numéro de chaque ticket Z face à son jour (écart = rang du jour dans l'année moins le numéro).
- `semaine.py` : jours de la semaine face aux dates (146 justes, aucune erreur).
- `lignes.py`, `totaux.py` : lignes des tableaux, lignes « Total » face à la somme des lignes.
- `sirets.py`, `adresses.py`, `personnes.py`, `avant.py` : SIRET, adresses, rôles, dates d'une société avant sa création ou sa validation.
- `ecarts.py` : les 22 écarts retenus, chacun avec le motif qui trouve ses pages (`ecarts.json`).
- `plan.py` : façon de chaque page (règle du plan H : un écran d'origine, nom en « E… » ou dossier `images-module-2*` et `images-remises-*`, se corrige sur sa page à part de 1d ; les e-mails « EM… », que leur bande dit « Nouvel écran », sont des pages de Claude), copies après leur source dans le même lot, lots (`plan.json`, `tableaux.md`, `a-part.txt`).
- `inventaire-series.txt` : les séries de numéros de QM64, numéro par numéro, avec leurs pages.

Dates de la base (`maquette/demo/fictif/m01.js` l. 50 : âge en jours avant le 03/12/2027 ; l. 220 validation, l. 221 création deux jours avant, l. 236 établissements et l. 303 comptes un jour après) : 0427 validée le 02/01/2027 ; 0641 Mobile Express créée le 06/01/2027, validée le 08/01/2027 ; 0702 créée le 04/01/2027, validée le 06/01/2027 ; 0633 Lebrun Mobile créée le 10/01/2027, validée le 12/01/2027 ; 0655 créée le 01/02/2027, validée le 03/02/2027 ; 0512 validée le 06/02/2027 ; Cabinet Exemple créée le 26/12/2026, validée le 28/12/2026.

Chaque ligne de règle citée a été relue le 14/12/2026.

## Écarts par famille

Le détail de chaque changement, page par page, est dans `plan.json` ; la liste des pages de chaque lot est à la fin.

### A. Clôtures de caisse

Règles : `caisse-et-clotures.md` l. 47 (« Un ticket Z est produit chaque jour du calendrier, dimanches et jours de fermeture habituelle compris, à partir de la première vente ») ; l. 63 et l. 64 (clôtures du mois et de l'exercice, séries « CLM » et « CLE ») ; `documents-de-vente.md` l. 27 (série continue et sans trou) et l. 33 (« numéro sur six chiffres »).

Valeur juste : à Montreuil, 32 couples (numéro, jour) de F6.1, N6.5, E6.5, F23.1 et E6.8 donnent tous Z-MTR-2027-000001 le 20/03/2027 : le numéro d'un jour = son rang dans l'année moins 78 (01/11 → 000227, 02/11 → 000228, 02/12 → 000258). N6.5 compte 287 tickets Z pour l'exercice : du 20/03 au 31/12, c'est juste. E6.13 donne le même numéro aux trois établissements de la société le 02/12/2027 (« Z-PAR-2027-000258 », « Z-MTR-2027-000258 », « Z-VIN-2027-000258 »).

- **J1 · Dimanche 28/11/2027 sauté (7 pages).** E6.7-clotures-onglets-et-archives, F6.12, F6.15, E26.5-liste-clotures-telephone et les trois E8.9 (LOR, LYP, VGO) donnent 24/11 = 000251 … 27/11 = 000254, puis 29/11 = 000255 : le dimanche 28/11 n'a pas de Z. Correction : 24/11 → 000250 … 27/11 → 000253, une ligne « 28/11/2027 · …-000254 · 0 ticket · 0,00 € · Automatique, à minuit ». Pages : 4 pages à part à créer (E6.7, E8.9 ×3), E26.5 (à part à créer), F6.12 et F6.15 à leur place.
- **J2 · Grand livre de Montreuil (1 page).** N11.4-grand-livre-un-etablissement : Z-MTR-2027-0249 du 22/11 … 0253 du 26/11 → 000248 … 000252. Cette page sert de modèle au plan Q pour la pièce d'un Z : voir « Points à part ».
- **J3 · Téléchargements (6 pages).** « Z-MTR-2027-0231 » du 01/11/2027 → « Z-MTR-2027-000227 » (E5.12, E9.13, E11.3, E19.6 sur leurs pages à part à créer ; F11.7, F11.8).
- **J4 · Journal des clôtures du cabinet (2 pages).** R14.1-journal-clotures et R23.1-ventes-et-achats-clotures-paiement-en-ligne : Z-MTR-2027-0288 (02/11) → 000228 ; Z-PAR-2027-0301 et 0302 (02 et 03/11) → 000228 et 000229 ; Z-VIN-2027-0276 (02/11) → 000228. « Z-PAR-2027-0301 » le 02/11 mettait la première vente de Paris le 06/01/2027, avant la création de la société et sa validation du 08/01/2027 : `inscription-et-verification.md` l. 48 (« Avant la validation, aucune opération commerciale réelle (ticket, facture, …) »).
- **J5 · Numéros Z sur quatre chiffres (32 pages).** « Z-XXX-2027-0NNN » → « Z-XXX-2027-000NNN » partout (Montreuil, Nantes, Lyon, Fort-de-France, établissements d'exemple), comme la correction F6.16 « Z-MTR-2027-000258 ».
- **J6 · Clôtures du mois et de l'exercice de Montreuil (7 pages, QM60).** N6.5 et N6.6 donnent l'exercice « 15/01/2027 au 31/12/2027 » et douze clôtures du mois (CLM-MTR-2027-000006 = juin), soit des ventes dès janvier, alors que Z-000001 est du 20/03. La page dit elle-même : « L'exercice de la caisse court du premier jour de vente ». Correction (QM60, option a) : exercice « 20/03/2027 au 31/12/2027 » (fin anticipée : « au 30/11/2027 ») ; mars → CLM-MTR-2027-000001, juin → 000004, octobre → 000008, novembre → 000009 ; « CLM-MTR-2027-000001 à CLM-MTR-2027-000012 » → « … à CLM-MTR-2027-000010 ».

### B. Dates d'avant la société, d'avant sa validation

Règle : `nouveau-piliqi.md` l. 34 (« Les données fixes des images sont celles de la base arrêtée ») et les dates de `m01.js` ci-dessus.

- **J7 · Abonnement de Mobile Express (23 pages).** « Début 04/01/2027, à la validation de la société » ; mandat « Signé le 04/01/2027 » ; carte « Enregistrée le 04/01/2027 ». Juste : 08/01/2027. `abonnements.md` l. 23 : « Chaque société a un abonnement … de sa validation à sa résiliation ».
- **J8 · Abonnement de Cabinet Exemple (4 pages).** « Début 04/01/2027, à la validation de la société » → « Début 28/12/2026 » (même règle ; le mandat signé le 04/01/2027 reste possible).
- **J9 · Mobile Express, gestes avant sa création du 06/01/2027 (57 pages).** Tenue « Depuis le 04/01/2027 · Choisie par S. Haddad » (N11.1) ; FEC 2026 « Reçu le 04/01/2027 » et bilan d'ouverture « Validée le 04/01/2027 · S. Haddad » (N11.14) ; « Cochée le 04/01/2027 » (N7.8) ; livre de police « Tenu dans PILIQI depuis le 05/01/2027 · ouvert par S. Haddad » (C12.1, E12.1, E12.2, F12.x, F21.1, E26). Juste : 08/01/2027, jour de la validation, où S. Haddad saisit le code du courrier (`m01.js` l. 220) : ces gestes touchent l'abonnement, la comptabilité et le livre, que ce plan ne place pas avant la validation. L'ancien livre papier clos le 04/01/2027, hors de PILIQI, reste.
- **J10 · Lien de 0641 (65 pages, QM61).** « lié depuis le 05/01/2027 » : la société n'existe que le 06/01/2027. `cabinets.md` l. 79 : « Le propriétaire d'une société inscrite peut aussi désigner lui-même un cabinet vérifié ». Juste (option a) : 06/01/2027, jour de la création, comme 0702 et 0655, liées le jour de leur création.
- **J11 · Lien de 0633 (78 pages, QM61).** « Lié depuis le 08/01/2027 », des deux côtés (espace du cabinet et « Cabinet comptable » de Lebrun Mobile) : la société n'existe que le 10/01/2027. Juste (option a) : 10/01/2027, jour de la création.
- **J12 · Réglages fiscaux de Lebrun Mobile (10 pages).** N3.5 et N3.7 : « Enregistré le 02/01/2027 par N. Lebrun », « Enregistré le 04/01/2027 », « Annulée le 05/01/2027 », « Le 02/01/2027 · N. Lebrun ». Juste : 13/01, 15/01 et 16/01/2027 (même ordre des gestes) ; `inscription-et-verification.md` l. 19 (la société s'inscrit avec son SIREN). Les dates d'effet (« Depuis le 01/01/2027 », « Depuis le 01/03/2026 ») restent.
- **J13 · Validation et vérification de Cabinet Exemple (32 pages, QM62).** « Validé depuis le 14/12/2026 », « Vérifiée le 15/12/2026 par l'éditeur », code « Contrôlé le 07/12/2026 » ou « le 15/12/2026 », journal d'audit du 14 et du 15/12/2026, « Cabinet Exemple · 69.20Y » (R13.6) face à « 69.20Z » (R13.5). Base : créée le 26/12/2026, validée le 28/12/2026, code 69.20Z (`m01.js` l. 85 et l. 86). Juste : validée le 28/12/2026, code 69.20Z contrôlé le 28/12/2026, inscription à l'Ordre vérifiée le 29/12/2026 (`cabinets.md` l. 59 : le cabinet est validé, puis contrôlé et vérifié).

### C. Identité des sociétés, des établissements et des personnes

Règle : `nouveau-piliqi.md` l. 34 ; valeurs de `m01.js`. Toutes « Données fixes ».

- **J14 · Cabinet Exemple (6 pages).** X9.4-facture-recue-honoraires et les fournisseurs de Mobile Express (E4.7, F4.3, F4.4, F4.5) : SIREN 000 996 538, SIRET 000 996 538 00427, TVA FR86000996538, « 9 rue de la République, 69001 Lyon », capital 150 000 €. Juste : SIREN 009 900 119, SIRET 009 900 119 00018 (Cabinet Exemple · Lyon 2e), TVA FR36009900119 (clé calculée depuis le SIREN), « 18 rue de la République, 69002 Lyon », capital 40 000 € (`m01.js` l. 85, l. 86, l. 107).
- **J15 · Courrier de vérification du cabinet (2 pages).** VC3-courrier-attente : « Claire D., gérante de Cabinet Exemple, 12 rue des Archives, 69003 » → « Claire D., présidente de Cabinet Exemple, 18 rue de la République, 69002 Lyon » (SAS, `m01.js` l. 85).
- **J16 · Mobile Express sur les factures reçues (26 pages).** « 12 rue de Paris, 93100 Montreuil » → « 4 place de la Croix-de-Chavaux, 93100 Montreuil », l'adresse de Montreuil · Croix-de-Chavaux (`m01.js` l. 98), dont ces factures portent l'adresse de réception. Aucune règle ne dit quelle adresse du client une facture reçue montre : c'est le plus petit changement.
- **J17 · SIRET de Montreuil (61 pages).** « 005 569 900 67341 » et l'adresse de réception « 005569900_00556990067341 » → « 005 569 900 00029 » et « 005569900_00556990000029 », comme 90 autres pages, dont E9.12 (`m01.js` l. 98).
- **J18 · Mobile Express dans l'espace de l'éditeur (26 pages, QM63).** N25.4, N25.9, EM25, E25.5 : siège « 12 rue des Lilas, 93100 Montreuil », représentant « J. Aubry », « Validée le 06/12/2026 », établissements LYO, FDF et CAY sous des SIRET de Mobile Express. Juste : 112 rue Oberkampf, 75011 Paris ; S. Haddad ; validée le 08/01/2027 ; LYO « Lyon · Les Halles » et FDF « Fort-de-France · Centre », nom et code d'établissements de SAS Maison Ferrand, partent ; restent MTR et VIN (« Revente d'articles, objets d'occasion » ; VIN n'a pas « restauration »), PAR et CAY « Cayenne · Centre », établissement d'exemple de Mobile Express (`donnees-fixes-des-images.md` l. 28) ; « Établissements comptés 6 » → « 4 » (`m01.js` l. 69, l. 70, l. 97 à 99).
- **J19 · J. Morel « gérant » (5 pages).** R17.4 (quatre pages) et E17.2 : « gérant » → « président » (SAS Atelier Morel, `m01.js` l. 53).
- **J20 · Client SAS Nettoyage Pro Est (7 pages).** « 34 rue du Commerce 93100 Marigot » (N4.4, trois pages et leurs copies) et « … 93100 Rennes » (C8.2) → « 34 rue du Commerce 93100 Montreuil », l'adresse de ses huit autres fiches.

### D. Totaux

- **J21 · Novembre 2027 de Montreuil (1 page).** La liste des clôtures du mois donne CLM de novembre à 38 412,20 € ; sa fiche (N6.5-fiche-d-un-mois) donne un net de 40 850,10 €, que ses lignes justifient (41 280,00 − 429,90 ; 21 904,10 + 9 180,50 + 5 604,30 + 4 161,20). La ligne de la liste devient 40 850,10 € (`caisse-et-clotures.md` l. 63 ; Données fixes).

### E. Numéros de documents

- **J22 · Nouvelle version d'un devis « 000074-2 » (1 page, à part à créer).** E7.1-devis-nouvelle-version-remplace : « Remplacé par DEV-MTR-2027-000074-2 ». `documents-de-vente.md` l. 35 : « la nouvelle version d'un devis prend un nouveau numéro » ; `devis.md` l. 22 : la nouvelle version « prend à son émission un nouveau numéro de la série et imprime « Remplace le devis n° … du … » ; l'ancien, envoyé, devient « Remplacé » ». Juste : « Remplacé par DEV-MTR-2027-000082 », le numéro qui suit le dernier émis (DEV-MTR-2027-000081 du 28/11/2027, E6.10) ; une ligne « DEV-MTR-2027-000082 · Créé le 02/12/2027 · SAS Nettoyage Pro Est · Envoyé · 488,80 € · Remplace DEV-MTR-2027-000074 » s'ajoute ; « 1 à 7 sur 7 résultats » ; total TTC 1 794,61 €.

Les autres écarts de numéros vont à QM64, sans page changée par ce plan :

Même numéro, contenu différent, ou numéros qui ne suivent pas les dates (`documents-de-vente.md` l. 27, l. 35 ; `devis.md` l. 27). Détail : `inventaire-series.txt`.

- FAC-MTR-2027 : 000370 (10/11, Opérateur Mobile Exemple, N11.4 et C11.1 ; 29/10, Pacific Gadgets, N7.5) ; 000387 (01/10, 2 034,70 €, 11 pages E21.4 et N4.4 ; 23/11, Lemoine et Fils, N11.4-un-etablissement) ; 000390 (19/10, 2 672,70 € ; 26/11, Delmas) ; 000393 (19/11, SAS Nettoyage Pro Est, E9.13 ; 27/11, Opérateur Mobile Exemple, 19 pages N11.6 et F16.23) ; 000394 (19/11 sur environ 45 pages ; 27/11 sur E6.12). Ordre : 000391 du 23/10 (environ 110 pages) et 000394 du 19/11 (environ 70 pages) entourent 000383 à 000390 et 000393, datés du 05/11 au 27/11 sur N11.4, N11.6, N7.5, E25.1.
- DEV-MTR-2027 : 000078 du 14/10 et 000074 du 23/11 (12 pages chacun) ; 000079 du 29/11 et 000081 du 28/11. C8.2 reprend les mêmes numéros et dates sous DEV-RRN.
- RAC-MTR-2027 : 000009 du 28/11 et 000010 du 12/11.
- FAC-LOR-2027 : 000187 du 16/11 et 000198 du 01/11.
- DEV-RRN-2026 : 000058 du 05/11/2026 et 000064 du 10/09/2026.
- FAC-PAR-2027 : 000212 du 02/12 (E6.12) après 000301 du 02/11.
- FAC-LYN-2027-000121 : 05/11 et 07/11 (R23.1).
- ACH-MTR-2027-000089 : Accessoires Pro Distribution, 3 755,58 €, 02/11 (N11.4-grand-livre-administrateur) ; Reconditionneur Atlantique, 2 143,97 €, 22/11 (11 pages). Aucune règle de continuité pour les factures d'achat : seul le contenu double est un écart.

## Points à part

### Pages du plan Q (étude QM43, en cours de dessin)

Ces 16 pages ont aussi un écart de ce plan ; elles ne sont pas dans les lots I. À reprendre après le plan Q, ou par lui, sans rien changer à ce qu'il dessine :

- Lien de 0633 « Lié depuis le 08/01/2027 » (J11, QM61) : N13.4-comptabilite-double-authentification, -exercice-clos, -remise-du-fec, -tenue-dans-piliqi, -tenue-par-le-cabinet-ecritures ; R14.2-charges-collaboratrice, R14.2-renvoyer-une-charge ; F16.16-comptabilite-tenue-dans-piliqi ; F17.12-F16.16-comptabilite-tenue-dans-piliqi ; F17.12-N13.4 (quatre pages) ; F17.12-R14.2 (deux pages).
- Lien de 0641 « Lié depuis le 05/01/2027 » (J10, QM61) : Q16.1-tenue-hors-de-piliqi-d-un-client-lie.
- Forme des numéros Z : la ligne 105 des données fixes écrit « Z-NTE-2027-0276 » et « Z-LYN-2027-0313 » sur quatre chiffres ; `documents-de-vente.md` l. 33 et `caisse-et-clotures.md` l. 64 veulent six chiffres : « Z-NTE-2027-000276 », « Z-LYN-2027-000313 ». Le plan Q prend pour modèle la pièce de N11.4-grand-livre-un-etablissement (« Z-MTR-2027-0249 · Clôture du jour du 22/11/2027 »), que J2 corrige en « Z-MTR-2027-000248 ».
- Troc : R16.2 dit « Relié depuis le 01/02/2027 · Invitation du cabinet ». Une invitation acceptée d'un SIREN libre valide la société le jour même (`cabinets.md` l. 76) ; Troc est validée le 03/02/2027. Si c'est une demande de rattachement (l. 79, société déjà inscrite le 01/02), le libellé « Invitation du cabinet » n'est pas juste.

### Numéros d'honoraires « CE-… » (QM48 de l'étude QM43)

- CE-2027-11-0641 (Mobile Express, 1 320 €, 56 pages), CE-2027-11-0655, CE-2027-MM-0427 (N17.7) et « CE-2027-1147 » (X9.4) relèvent de QM48 : ce plan ne change pas ces numéros. Pour 0641, QM48 donne FAC-CAB-2027-000293.
- Écart en plus pour le lot de QM48 : N17.7-lettre-de-mission montre les honoraires de 0427 de juillet à novembre « Prélevée le 25 » ; R17.4-mission-chef-de-mission et F17.12 montrent octobre (FAC-CAB-2027-000262) « En retard de 8 jours » et novembre (000289) « Restant dû ». L'état d'une même facture doit être le même : à trancher avec QM48.
- X9.4 est dans le lot I8 pour l'identité de Cabinet Exemple (J14) ; son numéro « CE-2027-1147 » reste pour QM48.

## Lignes à ajouter aux données fixes

À coller à la suite de la ligne 110 (lignes 111 à 119).

- SAS Mobile Express : créée le 06/01/2027, jour où commence son lien avec Cabinet Exemple (dossier 0641) (QM61, option a) ; validée le 08/01/2027 (`m01.js` l. 70) ; le 08/01/2027 aussi : abonnement, mandat et carte ; S. Haddad choisit la tenue « Tenue dans PILIQI », importe le FEC 2026 et valide le bilan d'ouverture, coche le seuil des ventes à distance et ouvre le livre de police de Montreuil.
- Premières ventes de SAS Mobile Express : Paris 11e · Oberkampf, Montreuil · Croix-de-Chavaux et Vincennes · Château le 20/03/2027 ; un ticket Z chaque jour depuis ; le Z d'un jour de 2027 porte le rang du jour dans l'année moins 78 (01/11/2027 → 000227, 02/11 → 000228, 28/11 → 000254, 02/12 → 000258). Exercice de la caisse de Montreuil : CLE-MTR-2027-000001, du 20/03/2027 au 31/12/2027 ; clôtures du mois CLM-MTR-2027-000001 (mars) à 000010 (décembre), novembre étant CLM-MTR-2027-000009, net 40 850,10 € (QM60, option a).
- SAS Lebrun Mobile : créée le 10/01/2027, validée le 12/01/2027 ; réglages fiscaux de N. Lebrun : franchise en base enregistrée par erreur le 13/01/2027, réel normal enregistré le 15/01/2027, franchise annulée le 16/01/2027 ; lien avec Cabinet Exemple (dossier 0633) depuis le 10/01/2027 (QM61, option a).
- Cabinet Exemple : SAS, créée le 26/12/2026, validée le 28/12/2026, code d'activité 69.20Z contrôlé le 28/12/2026, inscription à l'Ordre n° 14-0042871 vérifiée par l'éditeur le 29/12/2026 ; abonnement depuis le 28/12/2026 ; siège 18 rue de la République, 69002 Lyon ; capital 40 000 € ; TVA FR36009900119 ; présidente Claire D.
- Pages de vérification du cabinet qui montrent un état d'avant la fin de sa vérification (images-module-2c et images-module-2d : VC2-verification-cabinet-69-20Y-attestation, VC3-courrier-attente, VC3-courrier-epuise, VC3-depot-de-pieces, VC3-piece-deposee, VC4-attestation, VC4-declarer, VC4-modifier, VC4-ordre-a-declarer, VC4-ordre-en-attente, VC4-ordre-introuvable, VC7-membre-a-declarer, et les copies de VC7-membre-a-declarer dans images-module-1c et images-module-1d) : états illustratifs, dates comprises (« Validé depuis le 01/12/2027 », code contrôlé le 30/10/2027 ou le 22/11/2027) ; toute autre image montre Cabinet Exemple validé le 28/12/2026 et vérifié le 29/12/2026 (QM62, option a).
- Espace de l'éditeur, fiche et récupération de SAS Mobile Express (N25.4, N25.9, EM25, E25.5) : siège 112 rue Oberkampf, 75011 Paris ; représentant légal et demandeur de la récupération S. Haddad ; validée le 08/01/2027 ; établissements Paris 11e · Oberkampf (PAR), Montreuil · Croix-de-Chavaux (MTR), Vincennes · Château (VIN) et Cayenne · Centre (CAY), quatre établissements comptés (QM63, option a).
- SAS Nettoyage Pro Est, cliente de Mobile Express : 34 rue du Commerce, 93100 Montreuil, SIREN 003 046 893.
- SAS Atelier Morel : J. Morel en est le président.
- Montreuil, devis : DEV-MTR-2027-000082, émis le 02/12/2027, nouvelle version de DEV-MTR-2027-000074 pour SAS Nettoyage Pro Est, 488,80 € TTC, envoyée ; DEV-MTR-2027-000074 est « Remplacé ».

## Questions

### QM60 · Premier jour de vente de Montreuil

Les numéros des Z (32 couples, 6 pages) et les 287 Z de l'exercice donnent une première vente le 20/03/2027 ; l'exercice « 15/01/2027 au 31/12/2027 » et les douze CLM de N6.5 donnent des ventes dès janvier.

- **a (recommandée)** : première vente le 20/03/2027 ; les Z gardent leur numéro (rang du jour moins 78) ; l'exercice de la caisse et les CLM de N6.5 et N6.6 changent (J6) ; les pages qui sautent le 28/11 s'alignent (J1, J2, J3, J4).
- **b** : première vente le 15/01/2027 ; chaque numéro Z-MTR de 2027 monte de 64 sur les 39 pages qui en montrent (02/12 → 000322), N6.5 compte 351 Z ; les CLM restent.

### QM61 · Date du lien de 0641 et de 0633 avec Cabinet Exemple

Le lien de 0641 (05/01/2027) et celui de 0633 (08/01/2027) sont d'avant la création de la société (06/01 et 10/01/2027). 0702 (04/01/2027) et Troc (01/02/2027) sont liées le jour de leur création, avant leur validation, ce que `cabinets.md` l. 79 et l. 81 permettent.

- **a (recommandée)** : le jour de la création, comme 0702 et Troc : 0641 le 06/01/2027, 0633 le 10/01/2027 (J10, J11).
- **b** : le lendemain de la validation pour les quatre dossiers, premier jour des comptes de la base (`m01.js` l. 303) : 0641 le 09/01/2027, 0633 le 13/01/2027, 0702 le 07/01/2027, 0655 le 04/02/2027 (environ 60 pages de plus pour 0702 et 0655).

### QM62 · Pages de vérification du cabinet

Vingt et une pages VC (2c, 2d et trois copies de VC7-membre-a-declarer) montrent un cabinet « Validé depuis le 01/12/2027 » ou un code contrôlé le 30/10/2027 ou le 22/11/2027 ; les autres pages VC, comme la base, un cabinet déjà vérifié, mais le 14/12/2026 (J13).

- **a (recommandée)** : ces pages sont des états illustratifs d'avant la vérification (ligne ajoutée aux données fixes, comme l. 87 pour V2, V5, V7, VS1) ; toute autre page prend le 28/12/2026 et le 29/12/2026 (J13).
- **b** : elles aussi prennent les dates de la base ; leurs étapes « À faire » ou « En attente » deviennent des états passés, et chacune se redessine.

### QM63 · Mobile Express dans l'espace de l'éditeur

Les pages N25.4, N25.9, EM25 et E25.5 montrent une autre identité de SAS Mobile Express (J. Aubry, 12 rue des Lilas, validée le 06/12/2026, établissements LYO, FDF, CAY).

- **a (recommandée)** : elles prennent l'identité de la base ; S. Haddad est représentant légal et demandeur de la récupération ; les établissements sont PAR, MTR et VIN (J18).
- **b** : elles montrent une autre société, fictive, propre à la récupération (nom, SIREN et établissements à elle), écrite aux données fixes ; Mobile Express n'y paraît plus.

### QM64 · Séries de numéros de documents

Les séries de la famille E ne se corrigent pas une par une : chaque nouveau numéro doit tenir dans une série continue, dont plusieurs pages montrent des morceaux.

- **a (recommandée)** : un lot à part, plus tard, écrit aux données fixes une table par série (numéro, date, client, montant) en gardant les numéros montrés sur le plus de pages (FAC-MTR-2027-000391 du 23/10/2027 et 000394 du 19/11/2027), puis renumérote les autres pages ; ce plan ne change aucun de ces numéros.
- **b** : ce plan corrige seulement les pages qui contredisent seules les autres (N11.4-un-etablissement pour 000387 et 000390, N7.5 pour 000370, E6.12 pour 000394), sans refaire l'ordre des séries.

## Douteux, non vérifié

- Comptes du propriétaire : la base crée tous les comptes le lendemain de la validation (`m01.js` l. 303), alors que le propriétaire saisit le code du courrier le jour de la validation. Les gestes du propriétaire le jour de la validation sont gardés.
- Exercice de Montreuil jusqu'au 31/12/2027 (N6.5-fiche-d-un-exercice) et fin anticipée : leurs « Totaux de la période » sont ceux de novembre, et les grands totaux de fin novembre (N6.5-fiche-d-un-mois) valent ceux de fin décembre (398 245,60 €). Les chiffres de l'exercice entier ne sont dans aucune page : à fixer aux données fixes par un lot à part (ventes 399 683,00 €, avoirs 1 437,40 €, net 398 245,60 € se déduisent des grands totaux de N6.5).
- Chiffres de chaque jour sur E6.7, F6.12, F6.15 face à F6.1 : comparés seulement les 26 et 27/11.
- Première vente de Paris et de Vincennes le 20/03/2027 : les autres documents de PAR et de VIN d'avant cette date n'ont pas été cherchés.
- Numéros sur quatre chiffres d'autres natures (CAS, CMP, INV, ER, RB, DV, T-) : aucune règle de forme trouvée pour elles ; non changés.
- « AVO-ATL » (EI Atelier Lemoine, C11.6, N11.13) : le préfixe des avoirs est « AV ».
- RUM « PLQ-ME-000417 » aussi sur la page d'abonnement de Cabinet Exemple : les lettres « ME » semblent celles de Mobile Express.
- Livre de police de Troc « Tenu dans PILIQI depuis le 01/02/2027 · ouvert par J. Masson » (E12.1-nouveau-depot, F21.1-202) : jour de la création de la société, avant sa validation du 03/02/2027 et avant l'établissement de la base (04/02/2027). Non changé : la société se configure avant sa validation, établissements compris (`inscription-et-verification.md` l. 48), et aucune règle lue ne met l'ouverture du livre après la validation. Si elle l'est, la date devient le 03/02/2027.
- RUM « PLQ-ME-000417 » : la page d'abonnement de SAS Atelier Morel (N24.1-abonnement-suspendue-par-l-editeur) montre la même référence de mandat que Mobile Express. À donner à chacune sa référence aux données fixes.
- SIRET de Cayenne · Centre (CAY) « 005 569 900 00045 » (N25.4) : la simulation du répertoire (`numeros-fictifs.json`) donne ce SIRET à « Boutique Nation ».
- SAS Nettoyage Pro Est sur les pages TGCA (N4.4) : une adresse à Saint-Martin était peut-être voulue ; ce plan prend Montreuil, l'adresse de ses autres fiches.
- Listes de charges « Total du mois · 14 charges chiffrées sur 15 » et totaux de période des grands livres (N11.4, C11.1) : la liste ne montre qu'une partie des lignes ; non comparés.
## Pages par lot

### Lot I1 (35 pages)

| Page | Façon | Écarts |
|---|---|---|
| `images-module-06/F6.12-clotures-sans-encadre-propose.html` | claude | J1, J5 |
| `images-module-06/F6.15-cloturer-la-journee-confirmation.html` | claude | J1, J5 |
| `images-module-1d/images-module-06-E6.7-clotures-onglets-et-archives.html` | part | J1, J5 |
| `images-module-1d/images-module-08-E8.9-clotures-hebergement.html` | part | J1, J5 |
| `images-module-1d/images-module-08-E8.9-clotures-location.html` | part | J1, J5 |
| `images-module-1d/images-module-08-E8.9-clotures-restauration.html` | part | J1, J5 |
| `images-module-1d/images-module-26-E26.5-liste-clotures-telephone.html` | part | J1, J5 |
| `images-module-11/N11.4-grand-livre-un-etablissement.html` | claude | J2, J5 |
| `images-module-11/F11.7-exercice-en-cours-borne-par-la-date-de-fin.html` | claude | J3, J5 |
| `images-module-11/F11.8-piece-manquante-d-une-charge-validee.html` | claude | J3, J5 |
| `images-module-1d/images-module-05-E5.12-telecharger-etat-du-stock.html` | part | J3, J5 |
| `images-module-1d/images-module-09-E9.13-telecharger-les-documents-etablissement.html` | part | J3, J5 |
| `images-module-1d/images-module-11-E11.3-telecharger-les-documents-montreuil.html` | part | J3, J5 |
| `images-module-1d/images-module-19-E19.6-telecharger-les-documents-etablissement.html` | part | J3, J5 |
| `images-module-14/R14.1-journal-clotures.html` | cabinet | J4, J5, J10 |
| `images-module-23/R23.1-ventes-et-achats-clotures-paiement-en-ligne.html` | cabinet | J4, J5, J10 |
| `images-module-06/F6.9-fiche-cloture-pour-information.html` | claude | J5 |
| `images-module-09/F9.2-encaissements-de-services-par-taux.html` | claude | J5 |
| `images-module-09/F9.3-categories-de-l-e-reporting.html` | claude | J5 |
| `images-module-14/R14.1-journal-ventes.html` | cabinet | J5 |
| `images-module-1d/images-module-06-E6.7-fiche-cloture-contenu.html` | part | J5 |
| `images-module-1d/images-module-06-E6.7-fiche-cloture-dimanche-a-zero.html` | part | J5 |
| `images-module-1d/images-module-06-E6.7-fiche-cloture-documents-et-ereporting.html` | part | J5 |
| `images-module-1d/images-module-06-E6.8-registre-attestation-et-archives.html` | part | J5 |
| `images-module-1d/images-module-06-E6.8-registre-chaine-rompue.html` | part | J5 |
| `images-module-1d/images-module-09-E9.2-fiche-d-une-journee.html` | part | J5 |
| `images-module-1d/images-module-09-E9.2-fiche-d-une-journee-marge-et-non-soumis.html` | part | J5 |
| `images-module-1d/images-module-09-E9.4-fiche-d-une-cloture.html` | part | J5 |
| `images-module-1d/images-module-14-E14.3-telechargement-expire.html` | part | J5 |
| `images-module-1d/images-module-14-E14.3-telecharger-etat-du-stock.html` | part | J5 |
| `images-module-1d/images-module-26-E26.5-liste-registre-telephone.html` | part | J5 |
| `images-module-23/F23.1-cloture-du-jour-paiement-en-ligne.html` | claude | J5 |
| `images-module-06/N6.5-clotures-de-l-exercice.html` | claude | J6 |
| `images-module-06/N6.5-clotures-du-mois.html` | claude | J6, J21 |
| `images-module-06/N6.5-fiche-d-un-exercice.html` | claude | J6 |

### Lot I2 (35 pages)

| Page | Façon | Écarts |
|---|---|---|
| `images-module-06/N6.5-fiche-d-un-mois.html` | claude | J6 |
| `images-module-06/N6.5-fin-anticipee.html` | claude | J6 |
| `images-module-06/N6.6-archives-de-la-caisse.html` | claude | J6 |
| `images-module-06/N6.6-archives-echec.html` | claude | J6 |
| `images-module-24/N24.1-abonnement-actif.html` | claude | J7 |
| `images-module-24/N24.1-abonnement-carte-expire.html` | claude | J7 |
| `images-module-24/N24.1-abonnement-en-retard.html` | claude | J7 |
| `images-module-24/N24.1-abonnement-mandat-revoque.html` | claude | J7 |
| `images-module-24/N24.1-abonnement-paiement-echoue.html` | claude | J7 |
| `images-module-24/N24.1-abonnement-poste-reconnu.html` | claude | J7 |
| `images-module-24/N24.1-abonnement-prix-annonce.html` | claude | J7 |
| `images-module-24/N24.1-abonnement-resiliation-a-venir.html` | claude | J7 |
| `images-module-24/N24.1-abonnement-suspension-annoncee.html` | claude | J7 |
| `images-module-24/N24.1-abonnement-vue-de-l-administrateur.html` | claude | J7 |
| `images-module-1c/images-module-24-N24.1-abonnement-vue-de-l-administrateur.html` | copie | J7 |
| `images-module-1d/images-module-24-N24.1-abonnement-vue-de-l-administrateur.html` | copie | J7 |
| `images-module-24/N24.3-fenetre-carte.html` | claude | J7 |
| `images-module-24/N24.3-fenetre-code-incorrect.html` | claude | J7 |
| `images-module-24/N24.3-fenetre-prelevement-sepa.html` | claude | J7 |
| `images-module-24/N24.3-regler-maintenant-choix.html` | claude | J7 |
| `images-module-24/N24.3-regler-maintenant-rien-a-payer.html` | claude | J7 |
| `images-module-24/N24.3-regler-maintenant-virement.html` | claude | J7 |
| `images-module-24/N24.4-resilier-date-future.html` | claude | J7 |
| `images-module-24/N24.4-resilier-fenetre.html` | claude | J7 |
| `images-module-24/N24.4-resilier-refus-code.html` | claude | J7 |
| `images-module-24/N24.4-resilier-refus-nom.html` | claude | J7 |
| `images-module-24/N24.4-resilier-refus-poste-reconnu.html` | claude | J7 |
| `images-module-24/N24.1-abonnement-cabinet.html` | cabinet | J8 |
| `images-module-1d/images-module-24-N24.1-abonnement-cabinet.html` | copie | J8 |
| `images-module-24/N24.1-abonnement-cabinet-espace-du-cabinet.html` | cabinet | J8 |
| `images-module-1d/images-module-24-N24.1-abonnement-cabinet-espace-du-cabinet.html` | copie | J8 |
| `images-module-07/N7.8-ventes-a-distance-seuil-depasse.html` | claude | J9 |
| `images-module-11/N11.1-changer-la-tenue.html` | claude | J9 |
| `images-module-11/N11.1-conditions-manquantes.html` | claude | J9 |
| `images-module-11/N11.1-exercice-clos.html` | claude | J9 |

### Lot I3 (35 pages)

| Page | Façon | Écarts |
|---|---|---|
| `images-module-11/N11.1-lecture-seule.html` | claude | J9 |
| `images-module-1c/images-module-11-N11.1-lecture-seule.html` | copie | J9 |
| `images-module-1d/images-module-11-N11.1-lecture-seule.html` | copie | J9 |
| `images-module-11/N11.1-lien-termine.html` | claude | J9 |
| `images-module-11/N11.1-reprendre-l-exercice.html` | claude | J9 |
| `images-module-11/N11.1-societe-suspendue.html` | claude | J9 |
| `images-module-11/N11.1-tenue-dans-piliqi.html` | claude | J9 |
| `images-module-11/N11.1-tenue-hors-de-piliqi.html` | claude | J9 |
| `images-module-11/N11.1-tenue-par-mon-cabinet.html` | claude | J9 |
| `images-module-11/N11.14-bilan-d-ouverture-apercu.html` | claude | J9 |
| `images-module-11/N11.14-bilan-d-ouverture-compte-inconnu.html` | claude | J9 |
| `images-module-11/N11.14-bilan-d-ouverture-deja-importe.html` | claude | J9 |
| `images-module-11/N11.14-bilan-d-ouverture-ecart.html` | claude | J9 |
| `images-module-11/N11.14-bilan-d-ouverture-valide.html` | claude | J9 |
| `images-module-11/N11.14-bilan-d-ouverture-valider.html` | claude | J9 |
| `images-module-12/C12.1-ligne-du-livre.html` | claude | J9 |
| `images-module-12/C12.1-nouveau-rachat-personne-morale.html` | claude | J9 |
| `images-module-12/C12.8-fiche-d-un-rachat.html` | claude | J9 |
| `images-module-12/F12.1-controle-du-cabinet.html` | claude | J9 |
| `images-module-12/F12.1-fiche-controle.html` | claude | J9 |
| `images-module-12/F12.2-piece-manquante.html` | claude | J9 |
| `images-module-12/F12.3-copie-de-la-piece.html` | claude | J9 |
| `images-module-12/F12.3-fiche-et-bon.html` | claude | J9 |
| `images-module-12/F12.4-imei.html` | claude | J9 |
| `images-module-12/F12.5-plafond-du-lot.html` | claude | J9 |
| `images-module-12/F12.6-lot-heterogene.html` | claude | J9 |
| `images-module-12/F12.6-partage-du-prix.html` | claude | J9 |
| `images-module-12/F12.7-vendeur-autorise.html` | claude | J9 |
| `images-module-12/F12.8-conservation.html` | claude | J9 |
| `images-module-1d/images-module-12-E12.1-bon-de-rachat.html` | part | J9 |
| `images-module-1d/images-module-12-E12.1-bon-de-rachat-mineur.html` | part | J9 |
| `images-module-1d/images-module-12-E12.1-consultations.html` | part | J9 |
| `images-module-1d/images-module-12-E12.1-demenagement.html` | part | J9 |
| `images-module-1d/images-module-12-E12.1-etiquette.html` | part | J9 |
| `images-module-1d/images-module-12-E12.1-fiche-rachat.html` | part | J9 |

### Lot I4 (35 pages)

| Page | Façon | Écarts |
|---|---|---|
| `images-module-1d/images-module-12-E12.1-fin-inscription.html` | part | J9 |
| `images-module-1d/images-module-12-E12.1-livre.html` | part | J9 |
| `images-module-1d/images-module-12-E12.1-livre-vendeur-autorise.html` | part | J9 |
| `images-module-1d/images-module-12-E12.1-mention-correction.html` | part | J9 |
| `images-module-1d/images-module-12-E12.1-metaux.html` | part | J9 |
| `images-module-1d/images-module-12-E12.1-nouveau-rachat-achat.html` | part | J9 |
| `images-module-1d/images-module-12-E12.1-nouveau-rachat-don.html` | part | J9 |
| `images-module-1d/images-module-12-E12.1-nouveau-rachat-etat-neuf.html` | part | J9 |
| `images-module-1d/images-module-12-E12.1-nouveau-rachat-matiere.html` | part | J9 |
| `images-module-1d/images-module-12-E12.1-nouveau-rachat-mineur.html` | part | J9 |
| `images-module-1d/images-module-12-E12.1-nouveau-rachat-reprise.html` | part | J9 |
| `images-module-1d/images-module-12-E12.1-presenter-le-livre.html` | part | J9 |
| `images-module-1d/images-module-12-E12.2-avant-recepisse.html` | part | J9 |
| `images-module-1d/images-module-12-E12.2-livre-societe.html` | part | J9 |
| `images-module-1d/images-module-12-E12.2-ouvrir-un-livre.html` | part | J9 |
| `images-module-1d/images-module-26-E26.10-photo-de-l-objet-telephone.html` | part | J9 |
| `images-module-1d/images-module-26-E26.5-liste-police-telephone.html` | part | J9 |
| `images-module-21/F21.1-198-livre-de-police-completer-la-piece-d-identite.html` | cabinet | J9, J10 |
| `images-module-13/R13.1-accueil-cabinet-suspendu.html` | cabinet | J10, J11 |
| `images-module-13/R13.1-accueil-proprietaire.html` | cabinet | J10, J11 |
| `images-module-1d/images-module-13-R13.1-accueil-proprietaire.html` | copie | J10, J11 |
| `images-module-26b/F26.22-R13.1-accueil-proprietaire.html` | copie | J10, J11 |
| `images-module-1d/images-module-26b-F26.22-R13.1-accueil-proprietaire.html` | copie | J10, J11 |
| `images-module-13/R13.2-accueil-assistante-paie.html` | cabinet | J10 |
| `images-module-13/R13.2-accueil-chef-de-mission.html` | cabinet | J10, J11 |
| `images-module-26b/F26.22-R13.2-accueil-chef-de-mission.html` | copie | J10, J11 |
| `images-module-13/R13.3-dossiers-membre.html` | cabinet | J10, J11 |
| `images-module-26b/F26.22-R13.3-dossiers-membre.html` | copie | J10, J11 |
| `images-module-13/R13.3-dossiers-proprietaire.html` | cabinet | J10, J11 |
| `images-module-26b/F26.22-R13.3-dossiers-proprietaire.html` | copie | J10, J11 |
| `images-module-13/R13.3-nouveau-dossier.html` | cabinet | J10, J11 |
| `images-module-1d/images-module-13-R13.3-nouveau-dossier.html` | copie | J10, J11 |
| `images-module-14/N14.4-lien-sans-tous-les-etablissements.html` | cabinet | J10 |
| `images-module-14/R14.1-ticket-ouvert.html` | cabinet | J10 |
| `images-module-14/R14.2-charges-sans-report-du-credit.html` | cabinet | J10 |

### Lot I5 (35 pages)

| Page | Façon | Écarts |
|---|---|---|
| `images-module-16/R16.1-synthese-tenue-hors-de-piliqi.html` | cabinet | J10 |
| `images-module-17/R17.4-mission-lettre-non-signee.html` | cabinet | J10 |
| `images-module-18/F18.2-R13.1-accueil-proprietaire.html` | cabinet | J10, J11 |
| `images-module-1d/images-module-18-F18.2-R13.1-accueil-proprietaire.html` | copie | J10, J11 |
| `images-module-18/F18.2-R13.2-accueil-assistante-paie.html` | cabinet | J10 |
| `images-module-18/F18.2-R13.2-accueil-chef-de-mission.html` | cabinet | J10, J11 |
| `images-module-18/R18.2-paie-et-dsn-aucune-paie.html` | cabinet | J10 |
| `images-module-18/R18.2-paie-et-dsn-etablissements-employeurs.html` | cabinet | J10 |
| `images-module-18/R18.2-paie-et-dsn-proprietaire-sans-role.html` | cabinet | J10 |
| `images-module-18/R18.3-juridique-comptes-a-approuver.html` | cabinet | J10 |
| `images-module-18/R18.3-juridique-fenetre-programmer.html` | cabinet | J10 |
| `images-module-1d/images-module-09-E9.14-liaison-et-partage-facture-electronique.html` | part | J10 |
| `images-module-21/N21.11-pieces-d-un-salarie-expire-cabinet.html` | cabinet | J10 |
| `images-module-21/N21.11-pieces-d-un-salarie-inconnu-cabinet.html` | cabinet | J10 |
| `images-module-21/N21.11-pieces-d-un-salarie-preparation-cabinet.html` | cabinet | J10 |
| `images-module-21/N21.11-pieces-d-un-salarie-saisie-cabinet.html` | cabinet | J10 |
| `images-module-21/R21.1-menu-du-cabinet-donnees-personnelles.html` | cabinet | J10, J11 |
| `images-module-1d/images-module-21-R21.1-menu-du-cabinet-donnees-personnelles.html` | copie | J10, J11 |
| `images-module-21/R21.2-222-paie-et-dsn-pieces-d-un-salarie.html` | cabinet | J10 |
| `images-module-21/R21.2-222-paie-et-dsn-pieces-d-un-salarie-pret.html` | cabinet | J10 |
| `images-module-22/R22.1-menu-du-cabinet-api-et-webhooks.html` | cabinet | J10, J11 |
| `images-module-1d/images-module-22-R22.1-menu-du-cabinet-api-et-webhooks.html` | copie | J10, J11 |
| `images-module-24/R24.1-dossiers-invitations-envoyees-qui-paie.html` | cabinet | J10, J11 |
| `images-module-24/R24.2-accueil-du-cabinet-espace-du-cabinet.html` | cabinet | J10, J11 |
| `images-module-1d/images-module-24-R24.2-accueil-du-cabinet-espace-du-cabinet.html` | copie | J10, J11 |
| `images-module-24/R24.2-accueil-du-cabinet-menu-et-a-faire.html` | cabinet | J10, J11 |
| `images-module-1d/images-module-24-R24.2-accueil-du-cabinet-menu-et-a-faire.html` | copie | J10, J11 |
| `images-module-25/R25.2-menu-du-cabinet-assistance-de-piliqi.html` | cabinet | J10, J11 |
| `images-module-1d/images-module-25-R25.2-menu-du-cabinet-assistance-de-piliqi.html` | copie | J10, J11 |
| `images-module-26/N26.2-maintenance-bandeau-cabinet.html` | cabinet | J10, J11 |
| `images-module-1d/images-module-26-N26.2-maintenance-bandeau-cabinet.html` | copie | J10, J11 |
| `images-module-26/N26.3-trop-de-demandes-cabinet.html` | cabinet | J10, J11 |
| `images-module-1d/images-module-26-N26.3-trop-de-demandes-cabinet.html` | copie | J10, J11 |
| `images-module-26/N26.4-connexion-cabinet-perdue.html` | cabinet | J10, J11 |
| `images-module-1d/images-module-26-N26.4-connexion-cabinet-perdue.html` | copie | J10, J11 |

### Lot I6 (35 pages)

| Page | Façon | Écarts |
|---|---|---|
| `images-module-26/R26.1-menu-du-compte-du-cabinet-informations-legales.html` | cabinet | J10, J11 |
| `images-module-1d/images-module-26-R26.1-menu-du-compte-du-cabinet-informations-legales.html` | copie | J10, J11 |
| `images-module-26/R26.1-menu-du-compte-du-cabinet-ouvert.html` | cabinet | J10, J11 |
| `images-module-1d/images-module-26-R26.1-menu-du-compte-du-cabinet-ouvert.html` | copie | J10, J11 |
| `images-module-26/R26.2-carte-de-notification-cabinet-ouverture-de-session.html` | cabinet | J10, J11 |
| `images-module-1d/images-module-26-R26.2-carte-de-notification-cabinet-ouverture-de-session.html` | copie | J10, J11 |
| `images-module-26/R26.2-carte-de-notification-cabinet-trois-cartes.html` | cabinet | J10, J11 |
| `images-module-1d/images-module-26-R26.2-carte-de-notification-cabinet-trois-cartes.html` | copie | J10, J11 |
| `images-module-26/R26.2-carte-de-notification-cabinet-une-carte.html` | cabinet | J10, J11 |
| `images-module-1d/images-module-26-R26.2-carte-de-notification-cabinet-une-carte.html` | copie | J10, J11 |
| `images-module-13/F13.17-ont-acces-equipe-du-dossier.html` | claude | J11 |
| `images-module-13/F13.19-code-avant-enregistrer-et-fin-du-lien.html` | claude | J11 |
| `images-module-13/N13.4-comptabilite-tenue-par-le-cabinet-banque.html` | cabinet | J11 |
| `images-module-13/N13.4-comptabilite-tenue-par-le-cabinet-comptes.html` | cabinet | J11 |
| `images-module-13/N13.4-comptabilite-tenue-par-le-cabinet-controles.html` | cabinet | J11 |
| `images-module-14/N14.2-etat-du-stock-cabinet.html` | cabinet | J11 |
| `images-module-14/N14.4-tva-sur-la-marge-cabinet.html` | cabinet | J11 |
| `images-module-14/N14.4-ventes-dans-l-union-et-e-reporting-cabinet.html` | cabinet | J11 |
| `images-module-14/R14.1-huit-cases-fermees.html` | cabinet | J11 |
| `images-module-14/R14.1-journal-encaissements.html` | cabinet | J11 |
| `images-module-14/R14.1-mois-par-mois.html` | cabinet | J11 |
| `images-module-26b/F26.22-R14.1-mois-par-mois.html` | copie | J11 |
| `images-module-14/R14.1-mois-par-mois-exercice.html` | cabinet | J11 |
| `images-module-14/R14.2-role-sans-acces.html` | cabinet | J11 |
| `images-module-14/R14.3-stock-et-occasions-retire.html` | cabinet | J11 |
| `images-module-15/R15.1-echanges-sans-echange.html` | cabinet | J11 |
| `images-module-16/F16.17-banque-etat-de-rapprochement.html` | cabinet | J11 |
| `images-module-16/F16.17-controles-ecart-du-rapprochement.html` | cabinet | J11 |
| `images-module-16/R16.1-synthese-societe-suspendue.html` | cabinet | J11 |
| `images-module-17/F17.7-F16.17-controles-ecart-du-rapprochement.html` | cabinet | J11 |
| `images-module-17/F17.7-N13.4-comptabilite-tenue-par-le-cabinet-controles.html` | cabinet | J11 |
| `images-module-17/R17.1-tva-lien-partiel.html` | cabinet | J11 |
| `images-module-18/R18.1-conseil-et-is-dispense-du-4e-acompte.html` | cabinet | J11 |
| `images-module-18/R18.1-onglets-lettre-de-mission-sans-juridique.html` | cabinet | J11 |
| `images-module-18/R18.1-onglets-lettre-de-mission-sans-paie.html` | cabinet | J11 |

### Lot I7 (35 pages)

| Page | Façon | Écarts |
|---|---|---|
| `images-module-19/E19.13-etat-du-stock-cabinet.html` | cabinet | J11 |
| `images-module-19/N19.1-comptages-et-casses-cabinet.html` | cabinet | J11 |
| `images-module-1d/images-module-13-E13.2-ajouter-une-personne.html` | part | J11 |
| `images-module-1d/images-module-13-E13.2-cabinet-comptable-cabinet-lie-verifie.html` | part | J11, J13 |
| `images-module-1d/images-module-13-E13.2-cabinet-comptable-expert-comptable-declare.html` | part | J11 |
| `images-module-1d/images-module-13-E13.2-declarer-un-autre-expert-comptable.html` | part | J11 |
| `images-module-1d/images-module-13-E13.2-designer-un-autre-cabinet.html` | part | J11 |
| `images-module-1d/images-module-13-E13.2-fin-du-lien.html` | part | J11 |
| `images-module-21/F21.1-206-livre-de-police-completer-la-piece-d-identite.html` | cabinet | J11 |
| `images-module-23/R23.1-ventes-et-achats-encaissements-paiement-en-ligne.html` | cabinet | J11 |
| `images-module-03/N3.5-franchise-en-base.html` | claude | J12 |
| `images-module-03/N3.5-franchise-en-base-certifier.html` | claude | J12 |
| `images-module-03/N3.5-franchise-en-base-finie.html` | claude | J12 |
| `images-module-03/N3.5-franchise-en-base-ma-profession.html` | claude | J12 |
| `images-module-03/N3.5-franchise-en-base-profession.html` | claude | J12 |
| `images-module-03/N3.5-franchise-en-base-signaler-annee-en-cours.html` | claude | J12 |
| `images-module-03/N3.5-franchise-en-base-signaler-annee-precedente.html` | claude | J12 |
| `images-module-03/N3.7-historique-des-reglages-fiscaux.html` | claude | J12 |
| `images-module-03/N3.7-historique-des-reglages-fiscaux-corriger.html` | claude | J12 |
| `images-module-03/N3.7-historique-des-reglages-fiscaux-refus.html` | claude | J12 |
| `images-module-03/E3.5-menu-du-cabinet-version-des-regles.html` | cabinet | J13 |
| `images-module-13/R13.1-accueil-cabinet-non-actif.html` | cabinet | J13 |
| `images-module-1d/images-module-13-R13.1-accueil-cabinet-non-actif.html` | copie | J13 |
| `images-module-13/R13.1-accueil-sans-dossier.html` | cabinet | J13 |
| `images-module-1d/images-module-13-R13.1-accueil-sans-dossier.html` | copie | J13 |
| `images-module-13/R13.5-identite-du-cabinet.html` | cabinet | J13 |
| `images-module-1d/images-module-13-R13.5-identite-du-cabinet.html` | copie | J13 |
| `images-module-13/R13.5-identite-du-cabinet-membre.html` | cabinet | J13 |
| `images-module-1d/images-module-13-R13.5-identite-du-cabinet-membre.html` | copie | J13 |
| `images-module-13/R13.6-journal-d-audit.html` | cabinet | J13 |
| `images-module-1d/images-module-2c-VC7-membre-verifiee.html` | part | J13 |
| `images-module-1d/images-module-2d-VC7-membre-verifiee.html` | part | J13 |
| `images-module-25/R25.1-journal-du-cabinet-actes-de-l-editeur.html` | cabinet | J13 |
| `images-module-2c/VC1-verification-cabinet-v2.html` | cabinet | J13 |
| `images-module-2c/VC2-verification-cabinet-verifiee.html` | cabinet | J13 |

### Lot I8 (34 pages)

| Page | Façon | Écarts |
|---|---|---|
| `images-module-2c/VC4-ordre-a-reverifier.html` | cabinet | J13 |
| `images-module-2c/VC4-ordre-radiee.html` | cabinet | J13 |
| `images-module-2c/VC6-cabinet-resilie.html` | cabinet | J13 |
| `images-module-2c/VC6-cabinet-revoque.html` | cabinet | J13 |
| `images-module-2c/VC6-cabinet-suspendu.html` | cabinet | J13 |
| `images-module-2c/VC7-membre-verifiee.html` | cabinet | J13 |
| `images-module-2d/VC1-verification-cabinet-v2.html` | cabinet | J13 |
| `images-module-2d/VC2-bulle-inscription.html` | cabinet | J13 |
| `images-module-2d/VC2-verification-cabinet-verifiee.html` | cabinet | J13 |
| `images-module-2d/VC4-ordre-a-reverifier.html` | cabinet | J13 |
| `images-module-2d/VC4-ordre-radiee.html` | cabinet | J13 |
| `images-module-2d/VC6-cabinet-resilie.html` | cabinet | J13 |
| `images-module-2d/VC6-cabinet-revoque.html` | cabinet | J13 |
| `images-module-2d/VC6-cabinet-suspendu.html` | cabinet | J13 |
| `images-module-2d/VC7-membre-verifiee.html` | cabinet | J13 |
| `images-module-1c/images-module-2d-VC7-membre-verifiee.html` | copie | J13 |
| `images-module-04/F4.3-fournisseurs-sans-tuile-archives.html` | claude | J14 |
| `images-module-04/F4.4-fournisseurs-hors-de-france-et-de-monaco.html` | claude | J14 |
| `images-module-04/F4.5-fournisseur-allemand-donnees-coherentes.html` | claude | J14 |
| `images-module-09-exemples/X9.4-facture-recue-honoraires.html` | claude | J14, J16, J17 |
| `images-module-1d/images-module-09-exemples-X9.4-facture-recue-honoraires.html` | copie | J14, J16, J17 |
| `images-module-1d/images-module-04-E4.7-fournisseurs-colonne-siren-et-pays.html` | part | J14 |
| `images-module-2c/VC3-courrier-attente.html` | cabinet | J15 |
| `images-module-2d/VC3-courrier-attente.html` | cabinet | J15 |
| `images-module-09-exemples/X9.1-facture-recue-loyer.html` | claude | J16, J17 |
| `images-module-1d/images-module-09-exemples-X9.1-facture-recue-loyer.html` | copie | J16, J17 |
| `images-module-09-exemples/X9.10-facture-recue-cadeaux.html` | claude | J16, J17 |
| `images-module-1d/images-module-09-exemples-X9.10-facture-recue-cadeaux.html` | copie | J16, J17 |
| `images-module-09-exemples/X9.2-facture-recue-electricite.html` | claude | J16, J17 |
| `images-module-1d/images-module-09-exemples-X9.2-facture-recue-electricite.html` | copie | J16, J17 |
| `images-module-09-exemples/X9.2-facture-recue-electricite-en-litige.html` | claude | J16, J17 |
| `images-module-1d/images-module-09-exemples-X9.2-facture-recue-electricite-en-litige.html` | copie | J16, J17 |
| `images-module-09-exemples/X9.3-facture-recue-telephone.html` | claude | J16, J17 |
| `images-module-1d/images-module-09-exemples-X9.3-facture-recue-telephone.html` | copie | J16, J17 |

### Lot I9 (35 pages)

| Page | Façon | Écarts |
|---|---|---|
| `images-module-09-exemples/X9.5-facture-recue-gazole.html` | claude | J16, J17 |
| `images-module-1d/images-module-09-exemples-X9.5-facture-recue-gazole.html` | copie | J16, J17 |
| `images-module-09-exemples/X9.6-facture-recue-hotel.html` | claude | J16, J17 |
| `images-module-1d/images-module-09-exemples-X9.6-facture-recue-hotel.html` | copie | J16, J17 |
| `images-module-09-exemples/X9.7-facture-recue-fournitures.html` | claude | J16, J17 |
| `images-module-1d/images-module-09-exemples-X9.7-facture-recue-fournitures.html` | copie | J16, J17 |
| `images-module-09-exemples/X9.7-facture-recue-fournitures-doublon.html` | claude | J16, J17 |
| `images-module-1d/images-module-09-exemples-X9.7-facture-recue-fournitures-doublon.html` | copie | J16, J17 |
| `images-module-09-exemples/X9.7-refuser-doublon.html` | claude | J16, J17 |
| `images-module-1d/images-module-09-exemples-X9.7-refuser-doublon.html` | copie | J16, J17 |
| `images-module-09-exemples/X9.8-facture-recue-sous-traitance.html` | claude | J16 |
| `images-module-1d/images-module-09-exemples-X9.8-facture-recue-sous-traitance.html` | copie | J16 |
| `images-module-09-exemples/X9.9-facture-recue-transport.html` | claude | J16, J17 |
| `images-module-1d/images-module-09-exemples-X9.9-facture-recue-transport.html` | copie | J16, J17 |
| `images-module-06/N6.7-attestation-a-signer.html` | claude | J17 |
| `images-module-06/N6.7-attestation-signee.html` | claude | J17 |
| `images-module-06/N6.7-attestation-signee-a-la-main.html` | claude | J17 |
| `images-module-09/N9.1-ajouter-un-code-de-routage.html` | claude | J17 |
| `images-module-09/N9.1-plateforme-adresse-retiree.html` | claude | J17 |
| `images-module-09/N9.1-plateforme-connectee.html` | claude | J17 |
| `images-module-09/N9.1-plateforme-en-attente-de-l-accord.html` | claude | J17 |
| `images-module-09/N9.1-plateforme-lecture-seule.html` | claude | J17 |
| `images-module-1c/images-module-09-N9.1-plateforme-lecture-seule.html` | copie | J17 |
| `images-module-09/N9.1-plateforme-ne-repond-pas.html` | claude | J17 |
| `images-module-09/N9.2-deconnecter-la-plateforme.html` | claude | J17 |
| `images-module-09/N9.2-deconnecter-mot-de-passe-incorrect.html` | claude | J17 |
| `images-module-09/N9.2-deconnecter-nom-incorrect.html` | claude | J17 |
| `images-module-09/N9.4-contester-la-facture.html` | claude | J17 |
| `images-module-1d/images-module-09-N9.4-contester-la-facture.html` | copie | J17 |
| `images-module-09/N9.4-facture-recue-a-traiter.html` | claude | J17 |
| `images-module-1d/images-module-09-N9.4-facture-recue-a-traiter.html` | copie | J17 |
| `images-module-09/N9.4-facture-recue-achat-valide.html` | claude | J17 |
| `images-module-1d/images-module-09-N9.4-facture-recue-achat-valide.html` | copie | J17 |
| `images-module-09/N9.4-facture-recue-charge.html` | claude | J17 |
| `images-module-1d/images-module-09-N9.4-facture-recue-charge.html` | copie | J17 |

### Lot I10 (35 pages)

| Page | Façon | Écarts |
|---|---|---|
| `images-module-09/N9.4-facture-recue-en-litige.html` | claude | J17 |
| `images-module-1d/images-module-09-N9.4-facture-recue-en-litige.html` | copie | J17 |
| `images-module-09/N9.4-facture-recue-importee.html` | claude | J17 |
| `images-module-1d/images-module-09-N9.4-facture-recue-importee.html` | copie | J17 |
| `images-module-09/N9.4-facture-recue-refusee.html` | claude | J17 |
| `images-module-1d/images-module-09-N9.4-facture-recue-refusee.html` | copie | J17 |
| `images-module-09/N9.4-facture-recue-sans-autorisation.html` | claude | J17 |
| `images-module-09/N9.4-refuser-la-facture.html` | claude | J17 |
| `images-module-1d/images-module-09-N9.4-refuser-la-facture.html` | copie | J17 |
| `images-module-09/N9.4-refuser-sans-motif.html` | claude | J17 |
| `images-module-1d/images-module-09-N9.4-refuser-sans-motif.html` | copie | J17 |
| `images-module-1d/images-module-20-E20.8-facture-recue-compte-de-paiement.html` | part | J17 |
| `images-module-1d/images-module-25-E25.9-attestation-version-majeure-et-signataire.html` | part | J17 |
| `images-module-20/F20.5-N9.4-facture-recue-a-traiter-document-lu.html` | claude | J17 |
| `images-module-1d/images-module-20-F20.5-N9.4-facture-recue-a-traiter-document-lu.html` | copie | J17 |
| `images-module-25/F25.10-attestation-version-majeure.html` | claude | J17 |
| `images-module-1d/images-module-25-E25.5-aide-et-contact-formulaire.html` | part | J18 |
| `images-module-25/EM25-courrier-recommande-recuperation.html` | claude | J18 |
| `images-module-25/EM25-courrier-recommande-transfert.html` | claude | J18 |
| `images-module-25/EM25.4-email-courrier-recommande-part.html` | claude | J18 |
| `images-module-25/EM25.4-email-recue.html` | claude | J18 |
| `images-module-25/EM25.4-email-refusee.html` | claude | J18 |
| `images-module-25/EM25.6-email-la-procedure-est-arretee-par-une-opposition.html` | claude | J18 |
| `images-module-25/N25.4-fiche-societe-validee.html` | claude | J18 |
| `images-module-25/N25.4-fiche-societe-validee-abonnement.html` | claude | J18 |
| `images-module-25/N25.4-fiche-societe-validee-comptes.html` | claude | J18 |
| `images-module-25/N25.4-fiche-societe-validee-etablissements.html` | claude | J18 |
| `images-module-25/N25.4-fiche-societe-validee-ouvertures.html` | claude | J18 |
| `images-module-25/N25.4-fiche-societe-validee-procedures.html` | claude | J18 |
| `images-module-25/N25.4-fiche-societe-validee-verification.html` | claude | J18 |
| `images-module-25/N25.9-recuperation-a-decider.html` | claude | J18 |
| `images-module-25/N25.9-recuperation-abandonnee.html` | claude | J18 |
| `images-module-25/N25.9-recuperation-arretee-par-une-opposition.html` | claude | J18 |
| `images-module-25/N25.9-recuperation-close-propriete-transmise.html` | claude | J18 |
| `images-module-25/N25.9-recuperation-courrier-envoye.html` | claude | J18 |

### Lot I11 (20 pages)

| Page | Façon | Écarts |
|---|---|---|
| `images-module-25/N25.9-recuperation-decidee.html` | claude | J18 |
| `images-module-25/N25.9-recuperation-decision-refusee-proprietaire-change.html` | claude | J18 |
| `images-module-25/N25.9-recuperation-opposition-en-cours.html` | claude | J18 |
| `images-module-25/N25.9-recuperation-recue.html` | claude | J18 |
| `images-module-25/N25.9-recuperation-refusee.html` | claude | J18 |
| `images-module-25/N25.9-recuperation-transfert-compte-existant.html` | claude | J18 |
| `images-module-25/N25.9-recuperation-transfert-compte-nouveau.html` | claude | J18 |
| `images-module-17/R17.4-mission-chef-de-mission.html` | cabinet | J19 |
| `images-module-17/R17.4-mission-collaboratrice-son-temps.html` | cabinet | J19 |
| `images-module-17/R17.4-mission-signataire-lettre-a-signer.html` | cabinet | J19 |
| `images-module-17/R17.4-mission-temps-au-dela-du-budget.html` | cabinet | J19 |
| `images-module-1d/images-module-17-E17.2-mission-et-honoraires-lettre-signee-par-les-deux-cotes.html` | part | J19 |
| `images-module-04/N4.4-tgca-annuler-un-engagement.html` | claude | J20 |
| `images-module-1d/images-module-04-N4.4-tgca-annuler-un-engagement.html` | copie | J20 |
| `images-module-04/N4.4-tgca-et-engagement-stock.html` | claude | J20 |
| `images-module-1d/images-module-04-N4.4-tgca-et-engagement-stock.html` | copie | J20 |
| `images-module-04/N4.4-tgca-sans-numero.html` | claude | J20 |
| `images-module-1d/images-module-04-N4.4-tgca-sans-numero.html` | copie | J20 |
| `images-module-08/C8.2-fiche-client-attestation-annuelle.html` | claude | J20 |
| `images-module-1d/images-module-07-E7.1-devis-nouvelle-version-remplace.html` | part | J22 |

## Catalogue des changements

| Id | Étiquette | Changement | Règles | Pages | Question |
|---|---|---|---|---|---|
| J1 | Changé | Liste des clôtures du jour : 24/11/2027 → …-2027-000250, 25/11 → …-000251, 26/11 → …-000252, 27/11 → …-000253 (chaque journée garde ses chiffres) ; une ligne s’ajoute pour le dimanche 28/11/2027 : « …-2027-000254 · 0 ticket · 0,00 € · 0,00 € · Automatique, à minuit » ; les numéros des autres jours restent, écrits sur six chiffres (« Z-MTR-2027-000258 »). Même décalage pour LOR, LYP et VGO (E8.9). | caisse-et-clotures.md l. 47 ; documents-de-vente.md l. 27 ; documents-de-vente.md l. 33 | 7 | QM60 |
| J2 | Changé | Pièces des clôtures : 22/11/2027 « Z-MTR-2027-0249 » → « Z-MTR-2027-000248 », 23/11 0250 → 000249, 24/11 0251 → 000250, 25/11 0252 → 000251, 26/11 0253 → 000252 (le numéro d’un Z est celui de F6.1 pour le même jour). | caisse-et-clotures.md l. 47 ; documents-de-vente.md l. 27 ; documents-de-vente.md l. 33 | 1 | QM60 |
| J3 | Changé | « Z-MTR-2027-0231 » (clôture du 01/11/2027) → « Z-MTR-2027-000227 », le numéro de ce jour sur F6.1, N6.5 et F23.1. | caisse-et-clotures.md l. 47 ; documents-de-vente.md l. 27 ; documents-de-vente.md l. 33 | 6 | QM60 |
| J4 | Changé | Numéros des clôtures du jour de 0641 : Z-PAR-2027-0301 (02/11/2027) → Z-PAR-2027-000228, Z-PAR-2027-0302 (03/11) → Z-PAR-2027-000229, Z-MTR-2027-0288 (02/11) → Z-MTR-2027-000228, Z-VIN-2027-0276 (02/11) → Z-VIN-2027-000228 (et chaque autre jour : jour de l’année moins 78, comme E6.13 : « Z-PAR-2027-000258 du 02/12/2027 », « Z-VIN-2027-000258 du 02/12/2027 »). « Z-PAR-2027-0301 » mettait la première clôture de Paris le 06/01/2027, avant la validation de la société (08/01/2027). | inscription-et-verification.md l. 48 ; caisse-et-clotures.md l. 47 ; documents-de-vente.md l. 27 ; documents-de-vente.md l. 33 | 2 | QM60 |
| J5 | Changé | Chaque numéro « Z-XXX-2027-0NNN » s’écrit sur six chiffres : « Z-XXX-2027-000NNN » (seule la forme change, hors les numéros que changent J1 à J4). | documents-de-vente.md l. 33 ; caisse-et-clotures.md l. 64 | 32 | — |
| J6 | Changé | Exercice de l’établissement : « 15/01/2027 au 31/12/2027 » → « 20/03/2027 au 31/12/2027 » (fin anticipée : « 20/03/2027 au 30/11/2027 ») ; clôtures du mois : la première est celle de mars 2027, produite le 01/04/2027 : mars → CLM-MTR-2027-000001, avril → 000002 … octobre (produite le 01/11) → 000008, novembre (produite le 01/12) → 000009 ; les lignes de janvier et février partent ; « CLM-MTR-2027-000001 à CLM-MTR-2027-000012 » → « … à CLM-MTR-2027-000010 » (exercice entier, jusqu’à décembre) ; « 287 » tickets Z reste (20/03 au 31/12). | caisse-et-clotures.md l. 47 ; caisse-et-clotures.md l. 63 ; caisse-et-clotures.md l. 64 | 7 | QM60 |
| J7 | Changé | « Début 04/01/2027, à la validation de la société » → « Début 08/01/2027, à la validation de la société » ; mandat « Signé le 04/01/2027 » et carte « Enregistrée le 04/01/2027 » → « 08/01/2027 ». | abonnements.md l. 23 ; maquette/demo/fictif/m01.js l. 70 (âge 329 : validée le 08/01/2027) ; nouveau-piliqi.md l. 34 | 23 | — |
| J8 | Changé | « Début 04/01/2027, à la validation de la société » → « Début 28/12/2026, à la validation de la société ». | abonnements.md l. 23 ; maquette/demo/fictif/m01.js l. 86 (âge 340 : validée le 28/12/2026) ; nouveau-piliqi.md l. 34 | 4 | — |
| J9 | Données fixes | « Tenue dans PILIQI · Depuis le 04/01/2027 · Choisie par S. Haddad » → « Depuis le 08/01/2027 » ; FEC 2026 « Reçu le 04/01/2027 » et bilan d’ouverture « Validée le 04/01/2027 · S. Haddad » → « 08/01/2027 » ; « Cochée le 04/01/2027 par le propriétaire » → « Cochée le 08/01/2027 » ; livre de police « Tenu dans PILIQI depuis le 05/01/2027 · ouvert par S. Haddad » → « depuis le 08/01/2027 » (le jour de la validation, où S. Haddad saisit le code du courrier ; l’ancien livre papier, clos le 04/01/2027 hors de PILIQI, ne change pas). | maquette/demo/fictif/m01.js l. 70, l. 221 (créée deux jours avant sa validation du 08/01/2027) et l. 220 (validée le 08/01/2027) ; nouveau-piliqi.md l. 34 | 57 | — |
| J10 | Changé | « lié depuis le 05/01/2027 » (et « Espace relié … depuis le 05/01/2027 », « Espace relié le 05/01/2027 ») → « 06/01/2027 », jour de la création de la société, comme 0702 et 0655, liées le jour de leur création. | cabinets.md l. 79 (le propriétaire d’une société inscrite désigne) ; maquette/demo/fictif/m01.js l. 70 et l. 221 (société créée le 06/01/2027) ; nouveau-piliqi.md l. 34 | 65 | QM61 |
| J11 | Changé | « Lié depuis le 08/01/2027 » (et « Espace relié depuis le 08/01/2027 ») → « 10/01/2027 », jour de la création de la société. | cabinets.md l. 79 ; maquette/demo/fictif/m01.js l. 66 et l. 221 (société créée le 10/01/2027, validée le 12/01/2027) ; nouveau-piliqi.md l. 34 | 78 | QM61 |
| J12 | Données fixes | Dates des réglages de N. Lebrun : « 02/01/2027 » → « 13/01/2027 », « 04/01/2027 » → « 15/01/2027 », « Annulée le 05/01/2027 » → « Annulée le 16/01/2027 » (l’ordre des gestes reste ; les dates d’effet « Depuis le 01/01/2027 » et « Depuis le 01/03/2026 » ne changent pas). | maquette/demo/fictif/m01.js l. 66 et l. 221 (créée le 10/01/2027, validée le 12/01/2027) ; inscription-et-verification.md l. 19 ; nouveau-piliqi.md l. 34 | 10 | — |
| J13 | Données fixes | Validation « 14/12/2026 » → « 28/12/2026 » ; code d’activité « Contrôlé le 07/12/2026 » ou « le 15/12/2026 » → « Contrôlé le 28/12/2026 », code 69.20Z ; inscription à l’Ordre « Vérifiée le 15/12/2026 par l’éditeur » → « Vérifiée le 29/12/2026 » ; au journal d’audit du cabinet, les lignes du 14/12/2026 et du 15/12/2026 → 28/12/2026 et 29/12/2026, « Cabinet Exemple · 69.20Y » → « Cabinet Exemple · 69.20Z ». | maquette/demo/fictif/m01.js l. 85 (code 69.20Z) et l. 86 (âge 340 : validée le 28/12/2026, créée le 26/12/2026) ; cabinets.md l. 59 ; nouveau-piliqi.md l. 34 | 32 | QM62 |
| J14 | Données fixes | Cabinet Exemple : SIREN « 000 996 538 » → « 009 900 119 » ; SIRET « 000 996 538 00427 » → « 009 900 119 00018 » (Cabinet Exemple · Lyon 2e) ; TVA « FR86000996538 » → « FR36009900119 » ; siège « 9 rue de la République, 69001 Lyon » → « 18 rue de la République, 69002 Lyon » ; capital « 150 000 € » → « 40 000 € ». | maquette/demo/fictif/m01.js l. 85, l. 86 et l. 107 ; nouveau-piliqi.md l. 34 | 6 | — |
| J15 | Données fixes | « Claire D., gérante de Cabinet Exemple, 12 rue des Archives, 69003 Lyon » → « Claire D., présidente de Cabinet Exemple, 18 rue de la République, 69002 Lyon » (SAS). | maquette/demo/fictif/m01.js l. 85 (forme sas) et l. 86 ; nouveau-piliqi.md l. 34 | 2 | — |
| J16 | Données fixes | Adresse du client SAS Mobile Express : « 12 rue de Paris, 93100 Montreuil » → « 4 place de la Croix-de-Chavaux, 93100 Montreuil », l’adresse de Montreuil · Croix-de-Chavaux, dont la facture porte l’adresse de réception. | maquette/demo/fictif/m01.js l. 98 ; nouveau-piliqi.md l. 34 | 26 | — |
| J17 | Données fixes | « 005 569 900 67341 » → « 005 569 900 00029 » ; adresse de réception « 005569900_00556990067341 » → « 005569900_00556990000029 ». | maquette/demo/fictif/m01.js l. 98 ; nouveau-piliqi.md l. 34 | 61 | — |
| J18 | Données fixes | SAS Mobile Express : siège « 12 rue des Lilas, 93100 Montreuil » → « 112 rue Oberkampf, 75011 Paris » ; représentant légal « J. Aubry » → « S. Haddad » (le demandeur de la récupération devient S. Haddad, j.aubry@… → s.haddad@…) ; « Validée le 06/12/2026 » → « Validée le 08/01/2027 » ; liste des établissements : Lyon · Les Halles (LYO) et Fort-de-France · Centre (FDF), noms et codes d’établissements de SAS Maison Ferrand, partent ; restent Montreuil · Croix-de-Chavaux (MTR, « Revente d’articles, objets d’occasion »), Vincennes · Château (VIN, « Revente d’articles, objets d’occasion », au lieu de « restauration »), Paris 11e · Oberkampf (PAR) et Cayenne · Centre (CAY, établissement d’exemple de Mobile Express) ; « Établissements comptés 6 » → « 4 ». | maquette/demo/fictif/m01.js l. 69, l. 70, l. 97, l. 98 et l. 99 ; donnees-fixes-des-images.md l. 13 (MTR) et l. 28 (CAY) ; nouveau-piliqi.md l. 34 | 26 | QM63 |
| J19 | Données fixes | « J. Morel, gérant » → « J. Morel, président » (SAS Atelier Morel). | maquette/demo/fictif/m01.js l. 53 (forme sas) et l. 54 ; nouveau-piliqi.md l. 34 | 5 | — |
| J20 | Données fixes | Adresse « 34 rue du Commerce 93100 Marigot » ou « … 93100 Rennes » → « 34 rue du Commerce 93100 Montreuil », comme ses huit autres fiches. | nouveau-piliqi.md l. 34 | 7 | — |
| J21 | Données fixes | Liste des clôtures du mois, ligne de novembre 2027 : « 38 412,20 € » → « 40 850,10 € », le net de sa fiche (tickets et factures 41 280,00 € moins avoirs 429,90 €, payés 21 904,10 + 9 180,50 + 5 604,30 + 4 161,20 = 40 850,10 €). | caisse-et-clotures.md l. 63 ; nouveau-piliqi.md l. 34 | 1 | — |
| J22 | Changé | « Remplacé par DEV-MTR-2027-000074-2 » → « Remplacé par DEV-MTR-2027-000082 » ; une ligne s’ajoute en tête de liste : « DEV-MTR-2027-000082 · Créé le 02/12/2027 · SAS Nettoyage Pro Est · Envoyé · 488,80 € · 01/01/2028 · Remplace DEV-MTR-2027-000074 » ; « Affichage de 1 à 6 sur 6 résultats » → « 1 à 7 sur 7 » ; « Total TTC : 1 305,81 € » → « 1 794,61 € ». La nouvelle version prend le numéro qui suit le dernier émis de la série (DEV-MTR-2027-000081 du 28/11/2027, E6.10). | documents-de-vente.md l. 35 ; devis.md l. 22 ; devis.md l. 27 | 1 | — |

## Lot I13 · corrections après relecture des lots I1 à I12 (14/12/2026)

Quatre erreurs du plan I relevées par les dessinateurs, chacune tranchée par une règle ou par les données fixes corrigées à leur place (`donnees-fixes-des-images.md` l. 113, l. 114 et l. 116) :

- **K1 · Changé.** Contrôle du code d’activité de Cabinet Exemple daté du jour de son inscription, avant tout courrier : « Contrôlé le 28/12/2026 » → « Contrôlé le 26/12/2026 » ; au journal d’audit (R13.6, R25.1), la ligne « 28/12/2026 09:58 · Vérification · PILIQI, au répertoire Sirene · Code d’activité du cabinet contrôlé » devient « 26/12/2026 09:58 » et passe sous la ligne « 28/12/2026 08:47 · Société validée » (lignes du plus récent au plus ancien ; le compte des lignes ne change pas). La ligne de bande qui datait ce contrôle du 28/12/2026 ne vaut plus. Règles : cabinets.md l. 48 ; inscription-et-verification.md l. 63 ; donnees-fixes-des-images.md l. 114.
- **K2 · Changé.** Tableau des dossiers, colonne « Lié depuis » : SAS Lebrun Mobile (0633) « 08/01/2027 » → « 10/01/2027 » ; SAS Mobile Express (0641) « 05/01/2027 » → « 06/01/2027 » ; Maison Ferrand (0702) reste au 04/01/2027, jour de sa création. Vérifier ligne par ligne quelle société porte quelle date avant de changer. Règles : QM61, option a ; donnees-fixes-des-images.md l. 111 et l. 113.
- **K3 · Données fixes.** Livre de police de Lyon 3e · Guillotière : « Tenu dans PILIQI depuis le 08/01/2027 · ouvert par N. Lebrun » → « depuis le 12/01/2027 · ouvert par N. Lebrun », le jour de la validation de SAS Lebrun Mobile, créée dans PILIQI le 10/01/2027 ; l’ancien livre papier clos le 07/01/2027 et le récépissé ne changent pas. Règles : donnees-fixes-des-images.md l. 113 ; nouveau-piliqi.md l. 34.
- **K4 · Changé.** Adresse du courrier recommandé : « à l’attention de S. Haddad, 4 place de la Croix-de-Chavaux, 93100 Montreuil » → « à l’attention de S. Haddad, 112 rue Oberkampf, 75011 Paris », le siège inscrit de SAS Mobile Express. Règles : administration-de-l-editeur.md l. 46 ; donnees-fixes-des-images.md l. 116.

Ces pages passent sur la page de revue au lot I13, avec toutes leurs lignes nouvelles (celles des lots I7, I8 et I10 comprises).

| Page | Façon | Écarts |
|---|---|---|
| `images-module-2c/VC1-verification-cabinet-v2.html` | cabinet | K1 |
| `images-module-2c/VC2-verification-cabinet-verifiee.html` | cabinet | K1 |
| `images-module-2c/VC4-ordre-a-reverifier.html` | cabinet | K1 |
| `images-module-2c/VC4-ordre-radiee.html` | cabinet | K1 |
| `images-module-2c/VC6-cabinet-resilie.html` | cabinet | K1 |
| `images-module-2c/VC6-cabinet-revoque.html` | cabinet | K1 |
| `images-module-2c/VC6-cabinet-suspendu.html` | cabinet | K1 |
| `images-module-2c/VC7-membre-verifiee.html` | cabinet | K1 |
| `images-module-2d/VC1-verification-cabinet-v2.html` | cabinet | K1 |
| `images-module-2d/VC2-bulle-inscription.html` | cabinet | K1 |
| `images-module-2d/VC2-verification-cabinet-verifiee.html` | cabinet | K1 |
| `images-module-2d/VC4-ordre-a-reverifier.html` | cabinet | K1 |
| `images-module-2d/VC4-ordre-radiee.html` | cabinet | K1 |
| `images-module-2d/VC6-cabinet-resilie.html` | cabinet | K1 |
| `images-module-2d/VC6-cabinet-revoque.html` | cabinet | K1 |
| `images-module-2d/VC6-cabinet-suspendu.html` | cabinet | K1 |
| `images-module-2d/VC7-membre-verifiee.html` | cabinet | K1 |
| `images-module-1d/images-module-2c-VC7-membre-verifiee.html` | part | K1 |
| `images-module-1d/images-module-2d-VC7-membre-verifiee.html` | part | K1 |
| `images-module-13/R13.1-accueil-cabinet-non-actif.html` | cabinet | K1 |
| `images-module-13/R13.1-accueil-sans-dossier.html` | cabinet | K1 |
| `images-module-13/R13.5-identite-du-cabinet-membre.html` | cabinet | K1 |
| `images-module-13/R13.5-identite-du-cabinet.html` | cabinet | K1 |
| `images-module-13/R13.6-journal-d-audit.html` | cabinet | K1 |
| `images-module-25/R25.1-journal-du-cabinet-actes-de-l-editeur.html` | cabinet | K1 |
| `images-module-03/E3.5-menu-du-cabinet-version-des-regles.html` | cabinet | K1, K2 |
| `images-module-21/F21.1-206-livre-de-police-completer-la-piece-d-identite.html` | cabinet | K3 |
| `images-module-21/F21.1-077-livre-de-police-completer-la-piece-d-identite.html` | claude | K3 |
| `images-module-22/F21b.3-livre-de-police-phrase-du-cabinet.html` | claude | K3 |
| `images-module-25/EM25-courrier-recommande-recuperation.html` | claude | K4 |
| `images-module-25/EM25-courrier-recommande-transfert.html` | claude | K4 |
| `images-module-1c/images-module-2d-VC7-membre-verifiee.html` | copie | K1 |
| `images-module-1d/images-module-13-R13.1-accueil-cabinet-non-actif.html` | copie | K1 |
| `images-module-1d/images-module-13-R13.1-accueil-sans-dossier.html` | copie | K1 |
| `images-module-1d/images-module-13-R13.5-identite-du-cabinet-membre.html` | copie | K1 |
| `images-module-1d/images-module-13-R13.5-identite-du-cabinet.html` | copie | K1 |
