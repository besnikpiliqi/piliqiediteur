# Plan S de la maquette de PILIQI

## Résumé

État lu : commit bec5c8ef de la maquette (plan R, puis lot QM73). Le plan S reprend les restes du plan R (`etude-r/restes-apres-r.md`), la partie « Restent à trancher ou à relever » de `etude-r/scripts/douteux.txt` et les quinze pages laissées par le lot QM73 (`etudes/menus-qm73.md`).

- 121 pages à corriger, en 4 lots (S1 à S4, 35 pages au plus chacun) ; façons : cabinet 52, claude 39, copie 21, part 9.
- 49 changements (U01 à U50, sans U36), 10 lignes à ajouter aux données fixes (l. 128 à l. 137), 9 questions (QM76 à QM84), chacune avec son option a, que les changements suivent déjà.
- Contrôle des numéros : 79 paires de numéros sur les pages, 0 chaîne, 0 numéro déjà présent sur sa page.

## Méthode

- Textes de chaque page lus au commit bec5c8ef par les scripts de `etude-s/scripts` (lancés avec `python3 -I`) ; la bande (annotation) est lue à part et n'est jamais réécrite.
- Chaque page est menée à la page qui se corrige : écran du cabinet à sa place (« cabinet »), page de Claude à sa place (« claude »), page à part de `images-module-1d` pour un original de la maquette unique (« part »), copie identique recopiée après sa source, dans le même lot (« copie »).
- Chaque texte cité avant « → » a été retrouvé par script sur la page qui se corrige, bande exclue ; `plan.py` ne donne plus aucune alerte.
- Chaque règle citée a été relue à sa ligne dans `.claude/rules/` ; un changement qui ne touche que des données d'exemple dit « Données fixes » et cite la ligne des données fixes qui le porte.
- Une ligne de bande qui ne vaut plus n'est pas réécrite : une ligne ajoutée à la fin de la bande le dit (U05, U23, U29, U32, U33, U41, U44, U45) ; un script a cherché dans la bande de chaque page corrigée chaque texte et chaque numéro qui change.
- Chaque numéro nouveau (avoirs, tickets, factures et devis de MAR, Z, RUM) a été cherché dans toute la maquette : aucun n'y sert déjà à autre chose.

## Par point

- S01 · Pastille « Restant dû » (restes R) : verte sur six pages, orange sur E17.2 et sur les pages du cabinet → U01 (ecrans.md l. 64).
- S02 · Écritures du 18/11 et du 09/11 de 0427 (restes R) : sur F16.16 et sa copie F17.12, la ligne du 09/11 est au-dessus de celle du 18/11 ; R16.5 n'a pas celle du 18/11 → U02, U03.
- S03 · Propositions de 0702 (R16.3-pieces-sans-signataire) : un lot de propositions est celui d'un journal et d'un mois → U04 ; ligne de bande « deux établissements ouverts » qui ne vaut plus → U05. Les compteurs de R16.3 de 0427 (12 propositions, 7 pièces) sont conformes : les propositions viennent des documents de PILIQI (production-comptable-du-cabinet.md l. 23), les pièces sont une autre liste (comptabilite.md l. 22).
- S04 · Dossier 0702 Maison Ferrand (restes R, QM72) : équipe sans Sarah V., mission sans la paie, deux établissements au lieu de cinq, paie « Prestataire de paie », contrat du prestataire au dossier permanent, DSN « Déposée par le prestataire », en-tête « Lyon et Fort-de-France » → U06 à U15, U49. Conformes : « 5 établissements ouverts » au sens de cabinets.md l. 83 ; Gustavia « Fermé temporairement », « Ouverts 4 sur 5 » et « Compté ce mois : — » sur E24.5 (abonnements.md l. 25) ; R16.1-synthese-societe-suspendue est le dossier 0633, sans paie (ligne 81).
- S05 · Listes des devis de Montreuil (QM76) : 000074 encore « Envoyé » sur cinq listes → U16, U17, U18 ; sur E7.1-devis-etat-retracte, un professionnel (Éco-organisme) « Rétracté » alors que la rétractation n'est qu'au particulier (devis.md l. 49 et l. 56) → U18.
- S06 · Grand livre d'un établissement (restes R8) : « Lignes 1 à 10 sur 23 » sous sept lignes → U19. Conforme : écritures CA-ESP-MTR 000249 à 000253 face aux Z 000248 à 000252 (chaque journal a sa numérotation, comptabilite.md l. 31 ; Z au rang du jour moins 78, ligne 112).
- S07 · Rôles affichés laissés par QM73 : Sarah V. « Assistante » seule dans 0427 (quatre pages), Claire D. « Signataire » dans 0641 (quatre pages), Claire D. « Collaborateur comptable » dans 0655 (une page) → U20 à U24, rôle et barre ensemble. Conforme : la signature de la lettre de 0641 par Claire D. le 12/01/2027 reste (document signé ; Paul R. n'est vérifié qu'après le 18/01/2027).
- S08 · Onglets barrés (cinq pages) → U25, U26.
- S09 · Marc L. en consultation (QM77) → U27.
- S10 · Série des avoirs AV-MTR-2027 (QM78) et numéros sur cinq chiffres de N10.6 → U28 à U34, U46. Les numéros ACC sur quatre chiffres de E7.2 sont déjà sur six chiffres sur leurs pages à part : rien à faire.
- S11 · VIES d'Atelier Mobile Bruxelles SRL (E4.3, N4.3) : demandeur « Sans n° de TVA » avec un n° de consultation (territoires-et-ventes-hors-de-france.md l. 52), résumé qui cite la consultation du 14/09 et non la dernière → U35. Le n° de consultation « WAPIAAAAW0SEMIS » reste : donnée d'exemple qu'aucune ligne des données fixes ne fixe.
- S12 · Estimation de l'impôt côté société (F10.12) : « Estimation au 30/11 », sans le cabinet ni la phrase de missions-du-cabinet.md l. 45 → U37. Conformes : F17.20-083 et F18.8-F17.20-083 (0427 : impôt 11 210 €, 4e acompte limité à 800 €, solde 0 €) et Troc (impôt 1 133 €, acomptes 1 830 €, solde −697 €), qui suivent l. 44 et l. 45 ; la dispense du 4e acompte, côté cabinet (E3.12, R17.5, R18.1, F26.22-R17.5, R16.2, F18.2-R16.2), suit l. 44.
- S13 · « Remise carte bancaire du Z n°3 » sur la page à part de E11.6 → U38 (ligne 112, comme F16.11).
- S14 · Compte nouveau de la récupération (N25.9) : « Marie Aubry » au lieu du demandeur S. Haddad → U39.
- S15 · Même mandat PLQ-ME-000417 pour Mobile Express, Cabinet Exemple et Atelier Morel → U40, U50.
- S16 · Les Cayes Marine SARL (QM79) → U41.
- S17 · Onglets d'un dossier tenu hors de PILIQI (QM81) → U42.
- S18 · Fiche d'Atelier Mobile Bruxelles SRL à zéro facture (QM83) → U43.
- S19 · DSN et paie de 0641 et de 0655 (QM84) → U44, U47, U48.
- S20 · Ligne de bande de F18.8-F17.20-083 (Troc à la fois liée et déclarante) qui ne vaut plus → U45.

Conformes, sans changement :

- Faiblesses des lignes de bande du plan R (R0A, R13, R31, R13 sur F20b) : l'écran est juste ; une ligne de bande ne se réécrit pas.
- FAC-PAR-2027-000321 « Virement 24/11 » (N10.6) : juste, une vente de 2 123,50 € ne se payant pas en espèces (paiements-et-avoirs.md l. 26 et l. 28) ; c'est la ligne 126 qui se corrige (donnees-fixes-des-images.md l. 128).
- VIR-MTR-2027-000089 et ACH-PAR-2027-000089 (N11.4-grand-livre-administrateur) : aucune règle ne fixe la série des factures d'achat ni la référence d'un virement ; ACH-PAR-2027-000089 est de Paris 11e, ACH-MTR-2027-000085 est bien réglée le 02/11/2027 (ligne 126).
- C8.2 (DEV-RRN-2027-000070 et 000074) : suit la ligne 126.
- Échéancier (E3.13, F3.15) : les compteurs des onglets s'additionnent (6 + 36 + 6 + 1 + 3 = 52 ; 51 sur F3.15) ; le compte des lignes n'est pas sûr (voir « Douteux »).
- R13.1-accueil-cabinet-non-actif (QM80) et tenues de 0641 (QM82) : pas de changement d'écran, une ligne des données fixes chacune (donnees-fixes-des-images.md l. 134, donnees-fixes-des-images.md l. 135).


## Lignes à ajouter aux données fixes

Texte prêt à coller à la fin de `donnees-fixes-des-images.md`, une ligne par numéro.

- l. 128 : FAC-PAR-2027-000321 du 23/11/2027 (Place de marché en ligne, 2 123,50 €) est payée par virement le 24/11/2027, comme le montrent les pages « Recettes » (N10.6) : « payée en espèces le 25/11/2027 » de la ligne 126 ne vaut plus, une vente de plus de 1 000,00 € TTC ne se payant pas en espèces (`paiements-et-avoirs.md` l. 26).
- l. 129 : Listes des devis de Montreuil · Croix-de-Chavaux (E7.1, F7.8, E26.5) (QM76, option a) : elles montrent un extrait de la série DEV-MTR-2027 de la ligne 125, sans 000071, 000075 à 000081 et 000083 ; elles ont toutes la nouvelle version DEV-MTR-2027-000082 et DEV-MTR-2027-000074 « Remplacé » (ligne 119) ; E7.1-devis-etat-retracte montre en plus DEV-MTR-2027-000079 de Camille Roux, 132,90 €, « Rétracté ».
- l. 130 : R15.1-echanges-consultation montre Marc L. en consultation sur le dossier 0512, état illustratif hors des équipes de R13.4, où il est juriste de 0512 (QM77, option a).
- l. 131 : Série AV-MTR-2027 de Montreuil · Croix-de-Chavaux (QM78, option a) : 000033 du 20/10/2027, TK-MTR-2027-007556, 199,00 € ; 000034 du 21/10/2027, TK-MTR-2027-007583, 12,90 € ; 000035 du 27/10/2027, TK-MTR-2027-007628, 199,00 € ; 000036 du 25/11/2027, Opérateur Mobile Exemple, 118,04 €, remboursé par virement le 26/11/2027 ; 000037 du 01/12/2027, avec la facture FAC-MTR-2027-000407, régularisation de FAC-MTR-2027-000262 (N7.7 montre ainsi 000407, que la ligne 124 disait non montrée) ; 000038 du 02/12/2027, SAS Nettoyage Pro Est, 59,00 €, sur FAC-MTR-2027-000408 ; 000039 du 03/12/2027, Camille Roux, rétractation, sur FAC-MTR-2027-000414, 132,90 € ; 000040 du 03/12/2027, avoir interne qui annule FAC-MTR-2027-000394 (C9.1) ; 000041 du 03/12/2027, SAS Nettoyage Pro Est, 177,06 €, sur FAC-MTR-2027-000394 (E23.8) : C9.1 et E23.8 sont deux suites de la même facture, montrées chacune seule. Rien après 000041. Les listes d’avoirs (E6.4, F6.12, E26.5) restent un état illustratif limité aux trois avoirs d’octobre.
- l. 132 : Mandats de prélèvement des abonnements : SAS Mobile Express, RUM PLQ-ME-000417, signé le 08/01/2027, IBAN ••••1234 ; Cabinet Exemple, RUM PLQ-CE-000398, signé le 04/01/2027, IBAN ••••7310 ; SAS Atelier Morel, RUM PLQ-AM-000401, signé le 04/01/2027, IBAN ••••4482.
- l. 133 : Les Cayes Marine SARL, cliente de Marigot · Rue de la République (MAR), assujettie de Saint-Martin (QM79, option a) : SIREN 006 284 517, 8 rue de la Liberté, 97150 Marigot, compta@lescayesmarine.example, 0590 87 41 26, cliente depuis le 13/01/2027 ; ses documents : FAC-MAR-2027-000024 du 01/10/2027 (2 034,70 €, payée), DEV-MAR-2027-000009 du 14/10/2027 (223,90 €, transformé en facture), FAC-MAR-2027-000027 du 19/10/2027 (2 672,70 €, payée), FAC-MAR-2027-000033 du 19/11/2027 (295,10 €, partiellement payée), DEV-MAR-2027-000013 du 23/11/2027 (488,80 €, envoyé) ; FAC-MAR-2027-000031 du 12/11/2027 est celle de Karibu Parts SAS (N7.4).
- l. 134 : R13.1-accueil-cabinet-non-actif et sa copie montrent un état illustratif d’un cabinet dont l’éditeur contrôle encore le code d’activité, hors de l’histoire de Cabinet Exemple (ligne 114 : code contrôlé le 26/12/2026, inscription vérifiée le 29/12/2026), comme les pages de la ligne 115 (QM80, option a).
- l. 135 : Dossier 0641 (SAS Mobile Express) : l’exercice 2027 est tenu « Tenue dans PILIQI » (ligne 111) ; les pages du dossier qui le montrent « Tenue par mon cabinet » ou « Tenue hors de PILIQI » (R16.1-synthese-tenue-hors-de-piliqi, Q16.1, R16.3, R17.4 et les autres) montrent des états illustratifs de ces tenues ; un dossier tenu hors de PILIQI garde les onglets « Écritures » et « Comptes » de Q16.1 (QM81 et QM82, option a).
- l. 136 : FAC-MTR-2027-000413 du 03/12/2027 à 09:14, Atelier Mobile Bruxelles SRL (ligne 124) : livraison intracommunautaire, 1 476,00 €, exonérée, émise après la consultation VIES valide de 09:14, à encaisser (QM83, option a).
- l. 137 : Dossiers 0641 et 0655 : leur paie est tenue par le cabinet (ligne 81) ; dans l’espace du cabinet, leur DSN de novembre est « À déposer avant le 15/12 · PILIQI ne paie rien », la mission de 0655 a « Paie et DSN (2 salariés) » et son équipe Sarah V., gestionnaire de paie ; les pages de la société qui la disent « Déposée par le prestataire de paie », et les autres pages de 0655 sans la paie, restent à revoir (QM84, option a).

## Questions à l’éditeur

Chaque question porte son option a, décision de Claude, que les lots appliquent sans attendre de réponse (les changements de ce plan suivent déjà l’option a).

### QM76 · Listes des devis de Montreuil

Cinq listes des devis de Montreuil · Croix-de-Chavaux (E7.1-devis-colonne-envoi, E7.1-devis-etat-retracte, E7.1-devis-filtres-retracte-et-hors-etablissement, E26.5-liste-devis-telephone, F7.8-devis-tuile-a-relancer) montrent encore DEV-MTR-2027-000074 « Envoyé » et six lignes, alors que la ligne 119 des données fixes le dit « Remplacé » par DEV-MTR-2027-000082 du 02/12/2027 et que E7.1-devis-nouvelle-version-remplace montre déjà sept lignes. Aucune liste ne montre les autres devis de la ligne 125 (000071, 000075 à 000081, 000083).

- **a (décision de Claude, option recommandée)** : les cinq listes prennent la ligne de 000082 en tête et 000074 « Remplacé par DEV-MTR-2027-000082 », comme E7.1-devis-nouvelle-version-remplace (devis.md l. 22) ; une ligne des données fixes (donnees-fixes-des-images.md l. 129) dit que ces listes sont un extrait de la série, comme la ligne 96 le fait pour d'autres pages.
- **b** : chaque liste montre toute la série de la ligne 125 (seize lignes), ses tuiles et ses totaux recomptés.
- **c** : rien ne change ; les listes restent un état d'avant le 02/12/2027.

### QM77 · Marc L. en consultation sur 0512

R15.1-echanges-consultation montre Marc L. avec le rôle « Consultation » dans le dossier 0512, où R13.4 fait de lui le juriste. La page est faite pour montrer ce rôle (sa bande le dit). Sa barre a « Juridique » et « Conseil et IS », qu'une consultation n'ouvre pas (missions-du-cabinet.md l. 15).

- **a (décision de Claude, option recommandée)** : la page garde la consultation, état illustratif écrit aux données fixes (donnees-fixes-des-images.md l. 130) ; sa barre perd « Juridique » et « Conseil et IS ».
- **b** : Marc L. y devient juriste (« Juriste tient la vie sociale : décisions, distributions, formalités », barre avec « Juridique » seul) ; la page ne montre plus la consultation.
- **c** : la page montre un autre membre, sans rôle ailleurs dans 0512, en consultation.

### QM78 · Série des avoirs AV-MTR-2027

Le même numéro sert à plusieurs avoirs : AV-MTR-2027-000034 à un avoir sur ticket du 27/10/2027 (E6.4), à un avoir de 59,00 € du 02/12/2027 (N7.2, N7.3) et à l'avoir interne du 03/12/2027 (C9.1) ; AV-MTR-2027-000035 à un avoir du 21/10/2027 (E6.4), à l'avoir de Camille Roux du 03/12/2027 (E7.7) et à la régularisation de N7.7 ; 000035 (21/10) précède 000034 (27/10) ; l'avoir du 25/11/2027 de N10.6 s'écrit « AV-MTR-2027-00003 », sur cinq chiffres ; E23.8 donne 000036 à un avoir du 03/12/2027. Une série est continue, dans l'ordre des dates, sur six chiffres (documents-de-vente.md l. 27 et l. 33).

- **a (décision de Claude, option recommandée)** : une ligne des données fixes (donnees-fixes-des-images.md l. 131) fixe la série de 000033 à 000041 dans l'ordre des dates ; les avoirs d'octobre échangent leurs numéros, ceux de novembre et de décembre prennent 000036 à 000041 ; les listes d'avoirs restent un état illustratif des trois avoirs d'octobre.
- **b** : même série, et les listes d'avoirs montrent aussi les avoirs de novembre et de décembre, leurs tuiles et leurs totaux recomptés.
- **c** : seuls les doublons changent de numéro (000034 et 000035 de décembre) ; l'ordre d'octobre reste.

### QM79 · Les Cayes Marine SARL

La fiche de Les Cayes Marine SARL, cliente de Saint-Martin de Marigot · Rue de la République (N4.4-tgca-*), porte le SIREN, l'adresse, l'e-mail, le téléphone et les documents de SAS Nettoyage Pro Est (ligne 117), numérotés dans les séries de Montreuil.

- **a (décision de Claude, option recommandée)** : une ligne des données fixes (donnees-fixes-des-images.md l. 133) lui donne son SIREN, son adresse à Marigot, son e-mail, son téléphone et ses documents dans les séries de MAR, mêmes dates et mêmes montants ; les trois pages la reprennent.
- **b** : la fiche garde ses documents de Montreuil et seule l'identité change (la fiche montre alors des documents d'un autre établissement, ce que l'isolation interdit).
- **c** : rien ne change ; la fiche reste un état illustratif.

### QM80 · Accueil d'un cabinet pas encore actif

R13.1-accueil-cabinet-non-actif (et sa copie) montre Cabinet Exemple « pas encore actif » le 03/12/2027, son code d'activité déposé le 02/12/2027, alors que la ligne 114 dit son code contrôlé le 26/12/2026 et son inscription vérifiée le 29/12/2026.

- **a (décision de Claude, option recommandée)** : la page ne change pas ; une ligne des données fixes (donnees-fixes-des-images.md l. 134) la dit état illustratif, comme les pages de la ligne 115.
- **b** : la page se date d'avant le 29/12/2026 (jour, dépôt, dossiers).
- **c** : la page montre un autre cabinet, nouveau, avec son nom et son SIREN.

### QM81 · Onglets d'un dossier tenu hors de PILIQI

Pour le même dossier 0641 tenu hors de PILIQI, Q16.1-tenue-hors-de-piliqi-d-un-client-lie garde les onglets « Écritures » et « Comptes » (l'onglet « Écritures » y dit que le dossier ne tient aucune comptabilité et offre l'export des écritures de gestion), R16.1-synthese-tenue-hors-de-piliqi ne les a pas. Aucune règle ne tranche.

- **a (décision de Claude, option recommandée)** : R16.1-synthese-tenue-hors-de-piliqi prend les deux onglets de Q16.1, où l'export des écritures de gestion se trouve (comptabilite.md l. 17).
- **b** : Q16.1 perd les deux onglets, et l'export se met dans la synthèse.

### QM82 · Tenue de l'exercice 2027 de 0641

La ligne 111 dit que S. Haddad a choisi « Tenue dans PILIQI » pour SAS Mobile Express ; des pages du dossier 0641 la montrent « Tenue par mon cabinet » (R16.3, R17.4) ou « Tenue hors de PILIQI » (Q16.1, R16.1-synthese-tenue-hors-de-piliqi).

- **a (décision de Claude, option recommandée)** : les pages ne changent pas ; une ligne des données fixes (donnees-fixes-des-images.md l. 135) dit que ces pages montrent des états illustratifs des autres tenues.
- **b** : chaque page qui montre une autre tenue passe sur un autre dossier, tenu de cette façon.

### QM83 · Fiche d'Atelier Mobile Bruxelles SRL

La ligne VIES du 03/12/2027 à 09:14 de la fiche (E4.3) cite la facture FAC-MTR-2027-000413, émise à ce client à 09:14 (ligne 124), mais la fiche dit « 0 facture émise », « Documents 0 » et « Aucune facture pour l'instant ». Aucune page ne donne le montant de 000413.

- **a (décision de Claude, option recommandée)** : une ligne des données fixes (donnees-fixes-des-images.md l. 136) donne à 000413 son montant (1 476,00 €, livraison intracommunautaire exonérée, à encaisser) ; la fiche compte cette facture.
- **b** : la ligne VIES de 09:14 ne cite plus de document (« Aucun ») et la fiche reste à zéro (la consultation n'est alors plus la preuve de la facture, contre territoires-et-ventes-hors-de-france.md l. 51).

### QM84 · DSN de 0641 et de 0655

La ligne 81 dit que la paie de 0641 et de 0655 est dans leur lettre de mission, Sarah V. en étant la gestionnaire de paie. Les pages de l'espace du cabinet disent pourtant leur DSN de novembre « Déposée par le prestataire de paie · prélèvement automatique », comme celle de 0633, qui n'a pas la paie dans sa lettre. Des pages de la société (Troc Multimédia, Mobile Express) le disent aussi, parfois dans un état sans cabinet lié.

- **a (décision de Claude, option recommandée)** : dans l'espace du cabinet, la DSN de 0641 et de 0655 devient « À déposer avant le 15/12 · PILIQI ne paie rien », comme sur F18.2-R16.2, et les fiches et la synthèse de 0655 prennent la paie dans la mission et Sarah V. dans l'équipe ; une ligne des données fixes (donnees-fixes-des-images.md l. 137) le dit ; les pages de la société restent à revoir, une à une, selon que la page montre le lien avec Cabinet Exemple.
- **b** : les pages de la société changent aussi, toutes.
- **c** : rien ne change, et une ligne des données fixes dit que 0641 et 0655 confient le dépôt de la DSN à un prestataire (contre la ligne 81).


## Douteux, non vérifié

- Échéancier (E3.13, F3.15-echeancier-vers-le) : un comptage par script trouve 49 lignes sous « Toutes 52 » et « Toutes 51 » ; le script peut manquer des lignes d'une autre forme de date. Rien ne change avant un comptage sûr.
- Montant de la DSN de 0702 (8 454 €) face aux chiffres de N18.2-cabinet-dossier-sans-signataire (brut 12 900 €, net 9 776 €, cotisations patronales 2 451 €) : non recalculé.
- R17.4-mission-lettre-non-signee (0641) : la lettre montre le contenu de 0427 (« Paie et DSN (7 bulletins) », « 890,00 € HT par mois ») ; R16.1-synthese-tenue-hors-de-piliqi (0641) montre « 780 € HT » et une mission sans paie. Les honoraires de 0641 ne sont écrits nulle part aux données fixes.
- 0641 : pile d'avatars « PR CD IB ML » sans SV sur plusieurs pages ; pages de la société (F10.3, F15.7, F17.22-F15.7, F21b.2) et pages de Troc Multimédia côté société (une trentaine) qui disent la DSN « Déposée par le prestataire de paie » ; autres pages de 0655 dont la mission n'a pas la paie (ligne 81) : à relever page par page (QM84).
- 0641 : sa DSN de novembre montre deux montants, 8 710 € (échéancier, pages de la société) et 4 120 € (R16.1-synthese-tenue-hors-de-piliqi) ; sur cette page, laissée « Déposée par le prestataire de paie », la mission n'a pas la paie et l'équipe n'a pas Sarah V.
- E3.11 : « télétransmise après votre accord », phrase de la société, sur une page du cabinet.
- Paie de 0427 : comptes 645100 et 645300 de E16.1 face à N18.8 ; les pages à part de E16.1 ont déjà d'autres comptes. Non comparé.
- Dépôt « facture-fabre-novembre.pdf », rachats 306 et 314 qui se croisent, remises de Troc à la semaine, OD-12-99 (comptabilite.md l. 63) : non vérifiés.
- Totaux de l'exercice de Montreuil (N6.5), série des mois de N6.5-clotures-du-mois (novembre à 40 850,10 €, ligne 112), compteurs de N6.5-fiche-d-un-exercice (10) et N6.5-fin-anticipee (9) : à fixer par un lot à part.
- E26.5 (clôtures au téléphone) : « 1 à 25 sur 54 », « Clôtures 54 », « Clôtures automatiques 11 » : non recomptés.
- Série TK-MTR-2027 : 008140 daté du 27/11 après 008135 du 30/11, 008173 du 02/12 avant 008178 du 30/11 ; le nouveau numéro TK-MTR-2027-008136 (U34) est pris entre deux numéros du 30/11, sans revoir toute la série.
- Adresse du client sur les factures reçues (X9.x, N9.x) : établissement destinataire (4 place de la Croix-de-Chavaux) au lieu du siège (112 rue Oberkampf) ; aucune règle de `.claude/rules/` ne le tranche, et la règle fiscale n'a pas été relue.
- Pages à part E13.2-ajouter-une-personne et E13.2-cabinet-comptable-expert-comptable-declare (Troc) qui citent la carte de Lebrun : non revues.
- Bandes des lots I (chemin « maquette/demo/fictif/m01.js »), « Version 2027.1, datée du 04/01/2027 » (N11.1), m01.js l. 303 (comptes du propriétaire créés le lendemain de la validation) : laissés.
- Plan I (chiffres de chaque jour de E6.7, F6.12, F6.15 ; première vente de Paris et de Vincennes ; numéros sur quatre chiffres d'autres natures ; listes de charges partielles) et plan Q (0633 en deux tenues, 143 écritures de Lebrun) : non repris.
- Les Cayes Marine SARL (QM79) : ses montants viennent de factures de Montreuil avec TVA française ; à Saint-Martin, la TGCA remplace la TVA : les montants ne sont pas recalculés.


## Pages par lot

121 pages, 4 lots ; façons : cabinet 52, claude 39, copie 21, part 9.

### Lot S1 (35 pages)

| Page | Compte | Façon | Changements |
|---|---|---|---|
| `images-module-17/F17.10-F17.22-097-mission-et-honoraires-equipe.html` | J. Morel Propriétaire · SAS Atelier Morel | claude | U01 |
| `images-module-17/F17.12-F17.13-097-mission-et-honoraires-factures.html` | J. Morel Propriétaire · SAS Atelier Morel | claude | U01 |
| `images-module-17/N17.7-lettre-de-mission-lecture-par-un-administrateur.html` | A. Roux Administrateur · SAS Atelier Morel | claude | U01 |
| `images-module-1c/images-module-17-N17.7-lettre-de-mission-lecture-par-un-administrateur.html` | A. Roux Administrateur · SAS Atelier Morel | copie | U01 |
| `images-module-1d/images-module-17-N17.7-lettre-de-mission-lecture-par-un-administrateur.html` | A. Roux Administrateur · SAS Atelier Morel | copie | U01 |
| `images-module-17/N17.7-lettre-de-mission-signature-du-client.html` | J. Morel Propriétaire · SAS Atelier Morel | claude | U01 |
| `images-module-16/F16.16-comptabilite-assistant.html` | Sarah V. Membre du cabinet | cabinet | U02 |
| `images-module-16/R16.5-ecritures-brouillards.html` | Paul R. Membre du cabinet | cabinet | U03 |
| `images-module-17/F17.12-F16.16-comptabilite-assistant.html` | Sarah V. Membre du cabinet | cabinet | U02 |
| `images-module-16/R16.3-pieces-sans-signataire.html` | Paul R. Membre du cabinet | cabinet | U04, U05, U15 |
| `images-module-03/E3.11-dossier-fiche-fiscalite-reglages-de-la-societe.html` | Claire D. Propriétaire du cabinet | cabinet | U10, U11, U12, U13, U14, U15 |
| `images-module-03/E3.13-echeancier-sans-jour-de-depot.html` | Claire D. Propriétaire du cabinet | cabinet | U14, U44 |
| `images-module-03/F3.15-dossier-fiche-echeance-vers-le.html` | Claire D. Propriétaire du cabinet | cabinet | U10, U11, U12, U13, U14, U15 |
| `images-module-03/F3.15-echeancier-vers-le.html` | Claire D. Propriétaire du cabinet | cabinet | U14, U44 |
| `images-module-13/N13.2-dossier-sans-signataire-membre.html` | Paul R. Membre du cabinet | cabinet | U07, U15 |
| `images-module-1d/images-module-13-N13.2-dossier-sans-signataire-membre.html` | Paul R. Membre du cabinet | copie | U07, U15 |
| `images-module-13/N13.2-dossier-sans-signataire-proprietaire.html` | Claire D. Propriétaire du cabinet | cabinet | U07, U15 |
| `images-module-1d/images-module-13-N13.2-dossier-sans-signataire-proprietaire.html` | Claire D. Propriétaire du cabinet | copie | U07, U15 |
| `images-module-13/N13.4-comptabilite-sans-signataire.html` | Paul R. Membre du cabinet | cabinet | U15 |
| `images-module-13/R13.3-dossiers-membre.html` | Inès B. Membre du cabinet | cabinet | U08 |
| `images-module-26b/F26.22-R13.3-dossiers-membre.html` | Inès B. Membre du cabinet | copie | U08 |
| `images-module-13/R13.3-dossiers-proprietaire.html` | Claire D. Propriétaire du cabinet | cabinet | U49 |
| `images-module-26b/F26.22-R13.3-dossiers-proprietaire.html` | Claire D. Propriétaire du cabinet | copie | U49 |
| `images-module-13/R13.3-nouveau-dossier.html` | Claire D. Propriétaire du cabinet | cabinet | U49 |
| `images-module-1d/images-module-13-R13.3-nouveau-dossier.html` | Claire D. Propriétaire du cabinet | copie | U49 |
| `images-module-14/R14.1-cabinet-non-verifie.html` | Claire D. Propriétaire du cabinet | cabinet | U15 |
| `images-module-14/R14.1-export.html` | Paul R. Membre du cabinet | cabinet | U15 |
| `images-module-14/R14.1-journal-ventes.html` | Paul R. Membre du cabinet | cabinet | U15 |
| `images-module-14/R14.1-societe-suspendue.html` | Paul R. Membre du cabinet | cabinet | U15 |
| `images-module-14/R14.1-zip-du-mois.html` | Paul R. Membre du cabinet | cabinet | U15 |
| `images-module-14/R14.2-charges-sans-signataire.html` | Paul R. Membre du cabinet | cabinet | U15 |
| `images-module-15/R15.1-echanges-proprietaire-en-lecture.html` | Claire D. Propriétaire du cabinet | cabinet | U15 |
| `images-module-16/F16.16-comptabilite-sans-signataire.html` | Paul R. Membre du cabinet | cabinet | U15 |
| `images-module-16/R16.1-synthese-sans-signataire.html` | Paul R. Membre du cabinet | cabinet | U06, U15 |
| `images-module-17/F17.12-F16.16-comptabilite-sans-signataire.html` | Paul R. Membre du cabinet | cabinet | U15 |

### Lot S2 (35 pages)

| Page | Compte | Façon | Changements |
|---|---|---|---|
| `images-module-17/F17.12-N13.4-comptabilite-sans-signataire.html` | Paul R. Membre du cabinet | cabinet | U15 |
| `images-module-17/N17.1-cloture-sans-signataire.html` | Paul R. Membre du cabinet | cabinet | U15 |
| `images-module-17/R17.1-tva-sans-signataire.html` | Paul R. Membre du cabinet | cabinet | U15 |
| `images-module-18/N18.2-cabinet-dossier-sans-signataire.html` | Sarah V. Membre du cabinet | cabinet | U15 |
| `images-module-18/R18.1-onglets-dossier-sans-signataire.html` | Marc L. Membre du cabinet | cabinet | U15 |
| `images-module-18/R18.1-onglets-lettre-de-mission-sans-conseil.html` | Paul R. Membre du cabinet | cabinet | U15 |
| `images-module-18/R18.3-juridique-delai-passe.html` | Marc L. Membre du cabinet | cabinet | U15 |
| `images-module-26/F26.2-dossier-fiche-echeance-maison-ferrand.html` | Claire D. Propriétaire du cabinet | cabinet | U09, U10, U11, U12, U13, U14, U15 |
| `images-module-26/F26.2-dossier-fiche-fiscalite-maison-ferrand.html` | Claire D. Propriétaire du cabinet | cabinet | U09, U10, U11, U12, U13, U14, U15 |
| `images-module-07/F7.8-devis-tuile-a-relancer.html` | H. Perrin Responsable de l’établissement Montreuil · Croix-de-Chavaux | claude | U16 |
| `images-module-1d/images-module-07-E7.1-devis-colonne-envoi.html` | H. Perrin Responsable de l’établissement Montreuil · Croix-de-Chavaux | claude | U16 |
| `images-module-1d/images-module-07-E7.1-devis-etat-retracte.html` | H. Perrin Responsable de l’établissement Montreuil · Croix-de-Chavaux | claude | U18 |
| `images-module-1d/images-module-07-E7.1-devis-filtres-retracte-et-hors-etablissement.html` | H. Perrin Responsable de l’établissement Montreuil · Croix-de-Chavaux | claude | U16 |
| `images-module-1d/images-module-26-E26.5-liste-devis-telephone.html` | H. Perrin Responsable de l’établissement Montreuil · Croix-de-Chavaux | claude | U17 |
| `images-module-11/N11.4-grand-livre-un-etablissement.html` | S. Haddad Propriétaire · SAS Mobile Express | claude | U19 |
| `images-module-14/R14.1-case-close.html` | Claire D. Propriétaire du cabinet | cabinet | U24 |
| `images-module-14/R14.1-journal-clotures.html` | Claire D. Propriétaire du cabinet | cabinet | U22 |
| `images-module-14/R14.1-role-assistante.html` | Sarah V. Membre du cabinet | cabinet | U20 |
| `images-module-14/R14.1-ticket-ouvert.html` | Claire D. Propriétaire du cabinet | cabinet | U22 |
| `images-module-14/R14.2-charges-assistante.html` | Sarah V. Membre du cabinet | cabinet | U20 |
| `images-module-16/R16.3-pieces-assistante.html` | Sarah V. Membre du cabinet | cabinet | U21 |
| `images-module-17/R17.2-controles-assistante-lecture.html` | Sarah V. Membre du cabinet | cabinet | U21 |
| `images-module-17/R17.4-mission-lettre-non-signee.html` | Claire D. Propriétaire du cabinet | cabinet | U23 |
| `images-module-23/R23.1-ventes-et-achats-clotures-paiement-en-ligne.html` | Claire D. Propriétaire du cabinet | cabinet | U22 |
| `images-module-18/F18.2-R16.2-fiche-chef-de-mission.html` | Paul R. Membre du cabinet | cabinet | U25 |
| `images-module-26/F26.2-fiche-chef-de-mission-atelier-morel.html` | Paul R. Membre du cabinet | cabinet | U25 |
| `images-module-26b/F14.11a-F26.2-fiche-chef-de-mission-atelier-morel.html` | Paul R. Membre du cabinet | copie | U25 |
| `images-module-26/F26.2-fiche-collaboratrice-troc-multimedia.html` | Inès B. Membre du cabinet | cabinet | U26, U47 |
| `images-module-26b/F26.22-F26.2-fiche-collaboratrice-troc-multimedia.html` | Inès B. Membre du cabinet | copie | U26, U47 |
| `images-module-15/R15.1-echanges-consultation.html` | Marc L. Membre du cabinet | cabinet | U27 |
| `images-module-06/F6.12-avoirs-sans-encadre-propose.html` | H. Perrin Responsable de l’établissement Montreuil · Croix-de-Chavaux | claude | U28 |
| `images-module-07/F7.6-fiche-avoir-envoyer-par-e-mail.html` | H. Perrin Responsable de l’établissement Montreuil · Croix-de-Chavaux | claude | U30 |
| `images-module-07/N7.2-envois.html` | H. Perrin Responsable de l’établissement Montreuil · Croix-de-Chavaux | claude | U29 |
| `images-module-07/N7.2-envois-en-echec.html` | H. Perrin Responsable de l’établissement Montreuil · Croix-de-Chavaux | claude | U29 |
| `images-module-07/N7.2-envois-lecture-seule.html` | H. Perrin Responsable de l’établissement Montreuil · Croix-de-Chavaux | claude | U29 |

### Lot S3 (35 pages)

| Page | Compte | Façon | Changements |
|---|---|---|---|
| `images-module-07/N7.3-modele-confirmation-d-acceptation.html` | H. Perrin Responsable de l’établissement Montreuil · Croix-de-Chavaux | claude | U29 |
| `images-module-07/N7.3-modele-envoi-d-un-avoir.html` | H. Perrin Responsable de l’établissement Montreuil · Croix-de-Chavaux | claude | U29 |
| `images-module-07/N7.7-vente-deja-regularisee.html` | H. Perrin Responsable de l’établissement Montreuil · Croix-de-Chavaux | claude | U31 |
| `images-module-09/C9.1-annuler-et-refaire-fenetre.html` | H. Perrin Responsable de l’établissement Montreuil · Croix-de-Chavaux | claude | U32 |
| `images-module-09/C9.1-avoir-interne-non-transmis.html` | H. Perrin Responsable de l’établissement Montreuil · Croix-de-Chavaux | claude | U32 |
| `images-module-10/N10.6-recettes-documents-et-banque.html` | S. Haddad Propriétaire · SAS Mobile Express | claude | U34, U46 |
| `images-module-10/N10.6-recettes-marquer-une-recette.html` | S. Haddad Propriétaire · SAS Mobile Express | claude | U34, U46 |
| `images-module-10/N10.6-recettes-recette-marquee.html` | S. Haddad Propriétaire · SAS Mobile Express | claude | U34, U46 |
| `images-module-10/N10.6-recettes-sans-banque.html` | A. Morel Administrateur · SAS Mobile Express | claude | U34 |
| `images-module-1c/images-module-10-N10.6-recettes-sans-banque.html` | A. Morel Administrateur · SAS Mobile Express | copie | U34 |
| `images-module-1d/images-module-10-N10.6-recettes-sans-banque.html` | A. Morel Administrateur · SAS Mobile Express | copie | U34 |
| `images-module-10/N10.6-ventes-documents.html` | S. Haddad Propriétaire · SAS Mobile Express | claude | U34, U46 |
| `images-module-10/N10.6-ventes-portee-limitee.html` | A. Morel Administrateur · SAS Mobile Express | claude | U34 |
| `images-module-1c/images-module-10-N10.6-ventes-portee-limitee.html` | A. Morel Administrateur · SAS Mobile Express | copie | U34 |
| `images-module-1d/images-module-10-N10.6-ventes-portee-limitee.html` | A. Morel Administrateur · SAS Mobile Express | copie | U34 |
| `images-module-1d/images-module-06-E6.4-avoirs-colonne-rembourse.html` | H. Perrin Responsable de l’établissement Montreuil · Croix-de-Chavaux | part | U28 |
| `images-module-1d/images-module-06-E6.4-avoirs-nature.html` | H. Perrin Responsable de l’établissement Montreuil · Croix-de-Chavaux | part | U28 |
| `images-module-1d/images-module-07-E7.7-avoir-envoyer-par-e-mail.html` | H. Perrin Responsable de l’établissement Montreuil · Croix-de-Chavaux | part | U30 |
| `images-module-1d/images-module-07-E7.7-avoir-prefere-le-papier.html` | H. Perrin Responsable de l’établissement Montreuil · Croix-de-Chavaux | part | U30 |
| `images-module-1d/images-module-07-E7.7-fiche-avoir-envois.html` | H. Perrin Responsable de l’établissement Montreuil · Croix-de-Chavaux | part | U30 |
| `images-module-1d/images-module-07-E7.7-fiche-avoir-retractation.html` | H. Perrin Responsable de l’établissement Montreuil · Croix-de-Chavaux | part | U30 |
| `images-module-1d/images-module-23-E23.8-rembourser-prerempli-depuis-la-facture.html` | H. Perrin Responsable de l’établissement Montreuil · Croix-de-Chavaux | part | U33 |
| `images-module-1d/images-module-26-E26.5-liste-avoirs-telephone.html` | H. Perrin Responsable de l’établissement Montreuil · Croix-de-Chavaux | part | U28 |
| `images-module-1d/images-module-04-E4.3-fiche-client-verifications-vies.html` | H. Perrin Responsable de l’établissement Montreuil · Croix-de-Chavaux | claude | U35, U43 |
| `images-module-10/F10.12-impots-et-taxes-quatrieme-acompte.html` | S. Haddad Propriétaire · SAS Mobile Express | claude | U37 |
| `images-module-1d/images-module-10-F10.12-impots-et-taxes-quatrieme-acompte.html` | S. Haddad Propriétaire · SAS Mobile Express | copie | U37 |
| `images-module-1d/images-module-11-E11.6-comptabilite-tenue-dans-piliqi.html` | S. Haddad Propriétaire · SAS Mobile Express | part | U38 |
| `images-module-25/N25.9-recuperation-transfert-compte-nouveau.html` | Opérateur A Administrateur de l’éditeur | claude | U39 |
| `images-module-24/N24.1-abonnement-cabinet.html` | Claire D. Propriétaire du cabinet | cabinet | U40 |
| `images-module-1d/images-module-24-N24.1-abonnement-cabinet.html` | Claire D. Propriétaire du cabinet | copie | U40 |
| `images-module-24/N24.1-abonnement-cabinet-espace-du-cabinet.html` | Claire D. Propriétaire du cabinet | cabinet | U40 |
| `images-module-1d/images-module-24-N24.1-abonnement-cabinet-espace-du-cabinet.html` | Claire D. Propriétaire du cabinet | copie | U40 |
| `images-module-24/N24.1-abonnement-resiliee.html` | J. Morel Propriétaire · SAS Atelier Morel | claude | U50 |
| `images-module-24/N24.1-abonnement-suspendue-par-l-editeur.html` | J. Morel Propriétaire · SAS Atelier Morel | claude | U50 |
| `images-module-24/N24.1-abonnement-suspendue-pour-impaye.html` | J. Morel Propriétaire · SAS Atelier Morel | claude | U50 |

### Lot S4 (16 pages)

| Page | Compte | Façon | Changements |
|---|---|---|---|
| `images-module-24/N24.5-reactiver-fenetre.html` | J. Morel Propriétaire · SAS Atelier Morel | claude | U50 |
| `images-module-24/N24.5-reactiver-refus-societe-effacee.html` | J. Morel Propriétaire · SAS Atelier Morel | claude | U50 |
| `images-module-24/N24.5-reactiver-refus-societe-revoquee.html` | J. Morel Propriétaire · SAS Atelier Morel | claude | U50 |
| `images-module-04/N4.4-tgca-annuler-un-engagement.html` | H. Perrin Responsable de l’établissement Marigot · Rue de la République | claude | U41 |
| `images-module-1d/images-module-04-N4.4-tgca-annuler-un-engagement.html` | H. Perrin Responsable de l’établissement Marigot · Rue de la République | copie | U41 |
| `images-module-04/N4.4-tgca-et-engagement-stock.html` | H. Perrin Responsable de l’établissement Marigot · Rue de la République | claude | U41 |
| `images-module-1d/images-module-04-N4.4-tgca-et-engagement-stock.html` | H. Perrin Responsable de l’établissement Marigot · Rue de la République | copie | U41 |
| `images-module-04/N4.4-tgca-sans-numero.html` | H. Perrin Responsable de l’établissement Marigot · Rue de la République | claude | U41 |
| `images-module-1d/images-module-04-N4.4-tgca-sans-numero.html` | H. Perrin Responsable de l’établissement Marigot · Rue de la République | copie | U41 |
| `images-module-16/R16.1-synthese-tenue-hors-de-piliqi.html` | Paul R. Membre du cabinet | cabinet | U42 |
| `images-module-16/R16.1-synthese-tenue-dans-piliqi.html` | Inès B. Membre du cabinet | cabinet | U44, U48 |
| `images-module-26b/F26.22-R16.1-synthese-tenue-dans-piliqi.html` | Inès B. Membre du cabinet | copie | U44, U48 |
| `images-module-16/R16.2-fiche-collaboratrice.html` | Inès B. Membre du cabinet | cabinet | U44, U47 |
| `images-module-18/F18.2-R16.2-fiche-collaboratrice.html` | Inès B. Membre du cabinet | cabinet | U47 |
| `images-module-18/F18.8-F17.20-083-impots-et-taxes-troc-multimedia.html` | J. Masson Propriétaire · SARL Troc Multimédia | claude | U45 |
| `images-module-1d/images-module-18-F18.8-F17.20-083-impots-et-taxes-troc-multimedia.html` | J. Masson Propriétaire · SARL Troc Multimédia | copie | U45 |

## Catalogue des changements

| Id | Point | Étiquette | Changement | Règles | Pages |
|---|---|---|---|---|---|
| U01 | S01 | Changé | La pastille de l’état « Restant dû » des honoraires de novembre (FAC-CAB-2027-000289) quitte le vert de « Payée » (`chip ok`) et prend la pastille orange de E17.2 (`chip warn`) : un état, une couleur et un mot, et « Restant dû » n’est pas « Payée ». | ecrans.md l. 64 ; donnees-fixes-des-images.md l. 120 | 6 |
| U02 | S02 | Données fixes | La ligne « 09/11 CH Quincaillerie Martel QM-5631 Proposée par PILIQI, validée par Paul R. Validée 223,80 € » passe sous la ligne du 18/11 (« 18/11 CH Cabinet Exemple · Honoraires de novembre (forfait mensuel) », avec ses trois lignes de comptes), comme sur N13.4 : la liste va de la plus récente à la plus ancienne. | comptabilite.md l. 25 ; donnees-fixes-des-images.md l. 120 | 2 |
| U03 | S02 | Données fixes | Ajout, au-dessus de la ligne du 09/11 de Quincaillerie Martel, de la ligne du 18/11 que montre N13.4 : « 18/11 CH Cabinet Exemple · Honoraires de novembre (forfait mensuel) FAC-CAB-2027-000289 · Proposée par PILIQI, validée par Inès B. Validée 1 068,00 € », avec 622600 Honoraires 890,00 €, 445660 TVA déductible sur autres biens et services 178,00 € et 401000 Fournisseurs · Cabinet Exemple 1 068,00 € ; « Affichage de 1 à 6 sur 117 écritures » → « Affichage de 1 à 7 sur 117 écritures ». | comptabilite.md l. 25 ; donnees-fixes-des-images.md l. 120 | 1 |
| U04 | S03 | Changé | « 12 propositions prêtes · journal des achats et journal des ventes, novembre 2027 » → « 12 propositions prêtes · journal des ventes, novembre 2027 » : un lot de propositions est celui d’un journal et d’un mois. | production-comptable-du-cabinet.md l. 23 | 1 |
| U05 | S03 | Ajout | À la fin de la bande, une ligne dit que la ligne d’avant « Ajout · filtre « Établissement » : Maison Ferrand a deux établissements ouverts » ne vaut plus : la page n’a pas ce filtre, et Maison Ferrand ouvre cinq établissements à son cabinet. | cabinets.md l. 83 ; donnees-fixes-des-images.md l. 123 | 1 |
| U06 | S04 | Données fixes | Carte « Équipe du dossier » : après « ML Marc L. Juriste », ajout de « SV Sarah V. Gestionnaire de paie », comme la pile d’avatars de l’en-tête ; « Comptes annuels et liasse 780 € HT par mois (tenue, TVA, comptes annuels) » → « Comptes annuels et liasse Juridique annuel Paie et DSN (6 salariés) 780 € HT par mois (tenue, TVA, comptes annuels, juridique, paie) ». | donnees-fixes-des-images.md l. 123 ; donnees-fixes-des-images.md l. 66 ; donnees-fixes-des-images.md l. 81 | 1 |
| U07 | S04 | Données fixes | Carte « Équipe du dossier » : « ? — Signataire PR Paul R. Chef de mission IB Inès B. Collaboratrice comptable ML Marc L. Juriste » → « ? — Signataire PR Paul R. Chef de mission IB Inès B. Collaboratrice comptable ML Marc L. Juriste SV Sarah V. Gestionnaire de paie ». | donnees-fixes-des-images.md l. 123 ; donnees-fixes-des-images.md l. 66 ; donnees-fixes-des-images.md l. 81 | 4 |
| U08 | S04 | Données fixes | Ligne de 0702 : « DSN de novembre et cotisations sociales · dans 12 jours PR IB ML Ouvrir » → « DSN de novembre et cotisations sociales · dans 12 jours PR IB ML SV Ouvrir ». | donnees-fixes-des-images.md l. 123 ; donnees-fixes-des-images.md l. 66 ; donnees-fixes-des-images.md l. 81 | 2 |
| U49 | S04 | Données fixes | Ligne de 0702 : « DSN de novembre et cotisations sociales · dans 12 jours PR IB ML 104 h sur 130 h » → « DSN de novembre et cotisations sociales · dans 12 jours PR IB ML SV 104 h sur 130 h ». | donnees-fixes-des-images.md l. 123 ; donnees-fixes-des-images.md l. 66 ; donnees-fixes-des-images.md l. 81 | 4 |
| U09 | S04 | Données fixes | En-tête du dossier 0702 : « Espace relié depuis le 04/01/2027 CD PR IB ML Synthèse » → « Espace relié depuis le 04/01/2027 PR IB ML SV Synthèse » (Claire D. n’a pas de rôle dans 0702 ; Sarah V. en est la gestionnaire de paie). | donnees-fixes-des-images.md l. 123 ; donnees-fixes-des-images.md l. 66 ; donnees-fixes-des-images.md l. 81 | 2 |
| U10 | S04 | Données fixes | « Établissements Lyon · Les Halles · Fort-de-France · Martinique » → « Établissements Lyon · Les Halles · Fort-de-France · Martinique · Marigot · Boutique et location de voitures · Gustavia · Hôtel (fermé le 24/10/2027) · Saint-Pierre · Gîte ». | donnees-fixes-des-images.md l. 123 ; societe-et-etablissements.md l. 25 ; m01.js l. 101 à l. 105 | 4 |
| U11 | S04 | Données fixes | « Mission et équipe » : « Juridique annuel Honoraires 780 € HT par mois (5 établissements, OSS) » → « Juridique annuel Paie et DSN (6 salariés) Honoraires 780 € HT par mois (5 établissements, OSS, paie) ». | donnees-fixes-des-images.md l. 123 ; donnees-fixes-des-images.md l. 66 ; donnees-fixes-des-images.md l. 81 | 4 |
| U12 | S04 | Données fixes | « Paie Prestataire de paie : le cabinet comptabilise » → « Paie Tenue par le cabinet · Sarah V., gestionnaire de paie ». | donnees-fixes-des-images.md l. 123 ; donnees-fixes-des-images.md l. 66 ; donnees-fixes-des-images.md l. 81 | 4 |
| U13 | S04 | Données fixes | Retrait de la pièce « Contrat du prestataire de paie » du « Dossier permanent » (la paie de 0702 est tenue par le cabinet) ; « Dossier permanent 8/8 » → « Dossier permanent 7/7 ». | donnees-fixes-des-images.md l. 123 ; donnees-fixes-des-images.md l. 66 ; donnees-fixes-des-images.md l. 81 | 4 |
| U14 | S04 | Données fixes | DSN de 0702, tenue par le cabinet : « DSN de novembre et cotisations sociales Déposée par le prestataire de paie · prélèvement automatique 8 454 € » → « DSN de novembre et cotisations sociales À déposer avant le 15/12 · PILIQI ne paie rien 8 454 € », comme la DSN de 0655 sur F18.2-R16.2 et celle de 0702 sur N18.2 (« À déposer avant le 15/12/2027 »). | donnees-fixes-des-images.md l. 123 ; donnees-fixes-des-images.md l. 66 ; donnees-fixes-des-images.md l. 81 | 6 |
| U15 | S04 | Données fixes | En-tête de 0702 : « Épicerie fine et cave : Lyon (Halles) et Fort-de-France (Martinique) · 6 salariés » → « Épicerie fine et cave, location de voitures, hôtel et gîte : 5 établissements · 6 salariés ». | donnees-fixes-des-images.md l. 123 ; m01.js l. 101 à l. 105 | 27 |
| U16 | S05 | Ajout | En tête de la liste, la ligne de la nouvelle version, comme sur E7.1-devis-nouvelle-version-remplace : « DEV-MTR-2027-000082 Créé le 02/12/2027 SAS Nettoyage Pro Est Envoyé Remplace DEV-MTR-2027-000074 488,80 € 01/01/2028 encore 29 j » (colonne « Envoi » : « Envoyé ») ; « DEV-MTR-2027-000074 Créé le 23/11/2027 SAS Nettoyage Pro Est Envoyé » → « DEV-MTR-2027-000074 Créé le 23/11/2027 SAS Nettoyage Pro Est Remplacé par DEV-MTR-2027-000082 » ; « Affichage de 1 à 6 sur 6 résultats Total TTC : 1 305,81 € » → « Affichage de 1 à 7 sur 7 résultats Total TTC : 1 794,61 € ». | devis.md l. 22 ; donnees-fixes-des-images.md l. 119 ; donnees-fixes-des-images.md l. 129 (QM76, option a) | 3 |
| U17 | S05 | Ajout | En tête de la liste, la ligne « DEV-MTR-2027-000082 Créé le 02/12/2027 Client SAS Nettoyage Pro Est Statut Envoyé TTC 488,80 € Validité 01/01/2028 encore 29 j » ; « DEV-MTR-2027-000074 Créé le 23/11/2027 Client SAS Nettoyage Pro Est Statut Envoyé » → « DEV-MTR-2027-000074 Créé le 23/11/2027 Client SAS Nettoyage Pro Est Statut Remplacé par DEV-MTR-2027-000082 » ; « Affichage de 1 à 6 sur 6 résultats Total TTC : 1 305,81 € » → « Affichage de 1 à 7 sur 7 résultats Total TTC : 1 794,61 € ». | devis.md l. 22 ; donnees-fixes-des-images.md l. 119 ; donnees-fixes-des-images.md l. 129 (QM76, option a) | 1 |
| U18 | S05 | Changé | Un professionnel ne se rétracte pas : « Éco-organisme (bonus réparation) Rétracté 59,80 € 21/12/2027 » → « Éco-organisme (bonus réparation) Accepté 59,80 € 21/12/2027 À transformer en facture » ; l’état « Rétracté » se montre sur le devis d’un particulier : ajout de la ligne « DEV-MTR-2027-000079 Créé le 29/11/2027 Camille Roux Rétracté 132,90 € 29/12/2027 » et, comme sur les autres listes (QM76), de la ligne « DEV-MTR-2027-000082 Créé le 02/12/2027 SAS Nettoyage Pro Est Envoyé Remplace DEV-MTR-2027-000074 488,80 € 01/01/2028 encore 29 j », dans l’ordre des numéros ; « DEV-MTR-2027-000074 Créé le 23/11/2027 SAS Nettoyage Pro Est Envoyé » → « DEV-MTR-2027-000074 Créé le 23/11/2027 SAS Nettoyage Pro Est Remplacé par DEV-MTR-2027-000082 » ; « Affichage de 1 à 6 sur 6 résultats Total TTC : 1 305,81 € » → « Affichage de 1 à 8 sur 8 résultats Total TTC : 1 927,51 € ». | devis.md l. 49 ; devis.md l. 56 ; devis.md l. 22 ; donnees-fixes-des-images.md l. 125 ; donnees-fixes-des-images.md l. 129 (QM76, option a) | 1 |
| U19 | S06 | Données fixes | Pied du grand livre : « Lignes 1 à 10 sur 23 » → « Lignes 1 à 7 sur 23 » (la page montre sept lignes). | aucune ligne des données fixes : compte des lignes de la page | 1 |
| U20 | S07 | Changé | Rôle de Sarah V. dans 0427 : « Assistante pose des questions et saisit les charges, sans rien valider » → « Assistante Gestionnaire de paie pose des questions et saisit les charges, sans rien valider » ; barre du dossier : « Contrôles Juridique Conseil et IS » → « Contrôles Paie et DSN Conseil et IS ». | missions-du-cabinet.md l. 15 ; equipe-du-cabinet.md l. 25 ; equipe-du-cabinet.md l. 45 ; donnees-fixes-des-images.md l. 66 ; donnees-fixes-des-images.md l. 81 | 2 |
| U21 | S07 | Changé | Rôle de Sarah V. dans 0427 : « Assistante saisit au brouillard, pose des questions » → « Assistante Gestionnaire de paie saisit au brouillard, pose des questions » ; barre du dossier : « Contrôles Paie et DSN Juridique Conseil et IS » → « Contrôles Paie et DSN Conseil et IS ». | missions-du-cabinet.md l. 15 ; equipe-du-cabinet.md l. 25 ; equipe-du-cabinet.md l. 45 ; donnees-fixes-des-images.md l. 66 ; donnees-fixes-des-images.md l. 81 | 2 |
| U22 | S07 | Changé | Rôle de Claire D. dans 0641, où elle est cheffe de mission : « Signataire marque les pièces, valide les charges, prépare le ZIP » → « Chef de mission marque les pièces, valide les charges, prépare le ZIP » ; barre du dossier : « Contrôles Juridique Conseil et IS » → « Contrôles Paie et DSN Conseil et IS » (propriétaire du cabinet sans rôle de paie : totaux du mois et état des DSN). | missions-du-cabinet.md l. 15 ; equipe-du-cabinet.md l. 25 ; equipe-du-cabinet.md l. 45 ; donnees-fixes-des-images.md l. 66 ; donnees-fixes-des-images.md l. 81 | 3 |
| U23 | S07 | Changé | Rôle de Claire D. dans 0641 : « Signataire arrête les comptes et clôture l’exercice » → « Chef de mission fige les mois, valide les travaux d’inventaire et produit le FEC » ; barre du dossier : « Contrôles Juridique Conseil et IS » → « Contrôles Paie et DSN Conseil et IS ». La signature « Signée le 12/01/2027 par Claire D., expert-comptable, n° d’inscription 14-0042871 » reste : un document signé ne change plus, et le 12/01/2027 seule la qualité de Claire D. était vérifiée (celle de Paul R. l’est après le 18/01/2027, N13.1). À la fin de la bande, une ligne dit que « vu par Claire D., signataire » ne vaut plus. | missions-du-cabinet.md l. 15 ; equipe-du-cabinet.md l. 25 ; equipe-du-cabinet.md l. 45 ; donnees-fixes-des-images.md l. 66 ; donnees-fixes-des-images.md l. 81 ; equipe-du-cabinet.md l. 26 ; equipe-du-cabinet.md l. 27 | 1 |
| U24 | S07 | Changé | Rôle de Claire D. dans 0655, où elle est signataire : « Collaborateur comptable marque les pièces, valide les charges » → « Signataire marque les pièces, valide les charges, prépare le ZIP » ; barre du dossier : « Contrôles Juridique Conseil et IS » → « Contrôles Paie et DSN Juridique Conseil et IS ». | missions-du-cabinet.md l. 15 ; equipe-du-cabinet.md l. 25 ; equipe-du-cabinet.md l. 45 ; donnees-fixes-des-images.md l. 66 ; donnees-fixes-des-images.md l. 81 | 1 |
| U25 | S08 | Retiré | Les onglets barrés « Paie et DSN » et « Juridique » de la barre du dossier 0427 : le chef de mission Paul R. n’ouvre que « Conseil et IS ». | missions-du-cabinet.md l. 15 ; donnees-fixes-des-images.md l. 66 | 3 |
| U26 | S08 | Retiré | L’onglet barré « Juridique » de la barre du dossier 0655 : la collaboratrice comptable Inès B. n’ouvre que « Conseil et IS ». | missions-du-cabinet.md l. 15 ; donnees-fixes-des-images.md l. 66 | 2 |
| U27 | S09 | Changé | Barre du dossier 0512 vue en consultation : « Contrôles Juridique Conseil et IS Mission » → « Contrôles Mission » : la consultation ne lit ni le juridique (juriste et signataire) ni le conseil (rôles qui tiennent la comptabilité). | missions-du-cabinet.md l. 15 ; equipe-du-cabinet.md l. 25 ; donnees-fixes-des-images.md l. 130 (QM77, option a) | 1 |
| U28 | S10 | Données fixes | Les deux avoirs d’octobre échangent leurs numéros : l’avoir du 21/10/2027 (TK-MTR-2027-007583, 12,90 €, « Retour sous 14 jours », H. Perrin) prend le numéro 000034, l’avoir du 27/10/2027 (TK-MTR-2027-007628, 199,00 €, « Erreur de modèle », R. Diallo) prend le numéro 000035 ; la liste, triée par numéro, montre 000035, puis 000034, puis 000033. | documents-de-vente.md l. 27 ; documents-de-vente.md l. 33 ; donnees-fixes-des-images.md l. 131 (QM78, option a) | 4 |
| U29 | S10 | Données fixes | Avoir du 02/12/2027 à SAS Nettoyage Pro Est (59,00 €, sur FAC-MTR-2027-000408) : « AV-MTR-2027-000034 » → « AV-MTR-2027-000038 », partout sur la page (ligne d’envoi, aperçu de l’e-mail, pièce jointe) ; sur la page dont la bande cite « l’avoir AV-MTR-2027-000034 du 02/12/2027 », une ligne ajoutée à la fin de la bande dit son nouveau numéro. | documents-de-vente.md l. 27 ; documents-de-vente.md l. 33 ; donnees-fixes-des-images.md l. 131 (QM78, option a) ; donnees-fixes-des-images.md l. 124 | 5 |
| U30 | S10 | Données fixes | Avoir du 03/12/2027 de Camille Roux (rétractation, sur FAC-MTR-2027-000414) : « AV-MTR-2027-000035 » → « AV-MTR-2027-000039 », partout sur la page. | documents-de-vente.md l. 27 ; documents-de-vente.md l. 33 ; donnees-fixes-des-images.md l. 131 (QM78, option a) ; donnees-fixes-des-images.md l. 124 | 5 |
| U31 | S10 | Données fixes | « Cette vente est déjà régularisée par l’avoir n° AV-MTR-2027-000035 et la facture n° FAC-MTR-2027-000414 » → « Cette vente est déjà régularisée par l’avoir n° AV-MTR-2027-000037 et la facture n° FAC-MTR-2027-000407 » (000414 est la facture de Camille Roux du 03/12/2027). | documents-de-vente.md l. 27 ; documents-de-vente.md l. 33 ; donnees-fixes-des-images.md l. 131 (QM78, option a) ; donnees-fixes-des-images.md l. 124 | 1 |
| U32 | S10 | Données fixes | Avoir interne du 03/12/2027 qui annule FAC-MTR-2027-000394 : « AV-MTR-2027-000034 » → « AV-MTR-2027-000040 », partout sur la page ; là où la bande cite l’avoir interne « AV-MTR-2027-000034, 295,10 € », une ligne ajoutée à la fin de la bande dit son nouveau numéro. | documents-de-vente.md l. 27 ; documents-de-vente.md l. 33 ; donnees-fixes-des-images.md l. 131 (QM78, option a) | 2 |
| U33 | S10 | Données fixes | Avoir du 03/12/2027 prérempli depuis FAC-MTR-2027-000394 : « AV-MTR-2027-000036 » → « AV-MTR-2027-000041 » ; une ligne ajoutée à la fin de la bande dit que le numéro 000036 qu’elle cite ne vaut plus. | documents-de-vente.md l. 27 ; documents-de-vente.md l. 33 ; donnees-fixes-des-images.md l. 131 (QM78, option a) | 1 |
| U34 | S10 | Changé | Numéros sur six chiffres : « AV-MTR-2027-00003 » → « AV-MTR-2027-000036 » (avoir du 25/11/2027, QM78) ; « TK-MTR-2027-00819 » → « TK-MTR-2027-008136 » ; « TK-VIN-2027-00402 » → « TK-VIN-2027-004802 » (tickets du 30/11/2027, entre les numéros de leurs séries montrés ailleurs). | documents-de-vente.md l. 27 ; documents-de-vente.md l. 33 ; donnees-fixes-des-images.md l. 131 (QM78, option a) | 10 |
| U46 | S10 | Changé | Numéro sur six chiffres : « TK-PAR-2027-00431 » → « TK-PAR-2027-009431 » (ticket du 30/11/2027 de Paris 11e · Oberkampf, après TK-PAR-2027-008935 du 01/11/2027). | documents-de-vente.md l. 27 ; documents-de-vente.md l. 33 | 4 |
| U35 | S11 | Données fixes | Ligne du 14/09/2027 : « 14/09/2027 à 10:41 BE0412345678 Valide Sans n° de TVA » → « 14/09/2027 à 10:41 BE0412345678 Valide FR07005569900 » (Mobile Express a son n° de TVA, envoyé comme demandeur sur les trois autres lignes ; une consultation sans demandeur n’a pas de n° de consultation) ; « selon la consultation WAPIAAAAW0SEMIS du 14/09/2027 à 10:41 » → « selon la consultation WAPIAAAAZ3nK8vQe du 03/12/2027 à 09:14 » (dernière consultation valide du tableau). | territoires-et-ventes-hors-de-france.md l. 52 ; donnees-fixes-des-images.md l. 111 | 1 |
| U37 | S12 | Changé | Côté société, l’estimation est celle du cabinet : « Estimation au 30/11 37 887 € » → « Estimation de Cabinet Exemple du 30/11/2027 37 887 € » ; « En clair Taux réduit de 15 % jusqu’à 42 500 € de bénéfice pour les PME qui remplissent les conditions, 25 % au-delà. Le cabinet affine l’estimation avant chaque acompte. » → « En clair Estimation de Cabinet Exemple du 30/11/2027 : impôt 37 887 €, acomptes versés 8 550 €, solde estimé 26 487 € au 15/05/2028. » (37 887 − 8 550 − 2 850 du 4e acompte). | missions-du-cabinet.md l. 43 ; missions-du-cabinet.md l. 45 ; donnees-fixes-des-images.md l. 111 | 2 |
| U38 | S13 | Données fixes | « Remise carte bancaire du Z n°3 · Vincennes · Château » → « Remise carte bancaire de la clôture du 21/11/2027 · Z-VIN-2027-000247 · Vincennes · Château » ; « Remise carte bancaire du Z n°3 · Montreuil · Croix-de-Chavaux » → « Remise carte bancaire de la clôture du 21/11/2027 · Z-MTR-2027-000247 · Montreuil · Croix-de-Chavaux » ; « Remise carte bancaire du Z n°3 · Paris 11e · Oberkampf » → « Remise carte bancaire de la clôture du 21/11/2027 · Z-PAR-2027-000247 · Paris 11e · Oberkampf » (Z du 21/11/2027 : rang 325 moins 78 ; même forme que F16.11). | donnees-fixes-des-images.md l. 112 | 1 |
| U39 | S14 | Données fixes | « Créer un compte pour moi » est le compte du demandeur, S. Haddad : « Marie Aubry » → « Sophie Haddad » ; « invitation à marie.aubry@courriel.example » → « invitation à s.haddad@courriel.example ». | donnees-fixes-des-images.md l. 116 | 1 |
| U40 | S15 | Données fixes | Abonnement de Cabinet Exemple : « IBAN ••••1234 Référence unique du mandat (RUM) PLQ-ME-000417 Signé le 04/01/2027 » → « IBAN ••••7310 Référence unique du mandat (RUM) PLQ-CE-000398 Signé le 04/01/2027 » (PLQ-ME-000417 est le mandat de SAS Mobile Express, signé le 08/01/2027). | abonnements.md l. 52 ; donnees-fixes-des-images.md l. 132 | 4 |
| U50 | S15 | Données fixes | Abonnement de SAS Atelier Morel : « IBAN ••••1234 Référence unique du mandat (RUM) PLQ-ME-000417 Signé le 04/01/2027 » → « IBAN ••••4482 Référence unique du mandat (RUM) PLQ-AM-000401 Signé le 04/01/2027 » (PLQ-ME-000417 est le mandat de SAS Mobile Express, signé le 08/01/2027). | abonnements.md l. 52 ; donnees-fixes-des-images.md l. 132 | 6 |
| U41 | S16 | Données fixes | Fiche de Les Cayes Marine SARL, cliente de Marigot · Rue de la République : « SIREN 003 046 893 Montreuil » → « SIREN 006 284 517 Marigot » ; « E-mail compta@sasnettoyagepr.example Téléphone 01 46 55 62 61 Adresse 34 rue du Commerce 93100 Montreuil » → « E-mail compta@lescayesmarine.example Téléphone 0590 87 41 26 Adresse 8 rue de la Liberté 97150 Marigot » ; « Établi en France Oui SIREN 003 046 893 » → « Établi en France Oui SIREN 006 284 517 » ; documents dans les séries de l’établissement : « FAC-MTR-2027-000394 » → « FAC-MAR-2027-000033 », « FAC-MTR-2027-000390 » → « FAC-MAR-2027-000027 », « FAC-MTR-2027-000387 » → « FAC-MAR-2027-000024 », « DEV-MTR-2027-000074 » → « DEV-MAR-2027-000013 », « DEV-MTR-2027-000069 » → « DEV-MAR-2027-000009 » ; une ligne ajoutée à la fin de la bande dit que le numéro DEV-MTR-2027-000069 qu’elle donne à ce devis ne vaut plus. | donnees-fixes-des-images.md l. 27 ; donnees-fixes-des-images.md l. 31 ; donnees-fixes-des-images.md l. 133 (QM79, option a) | 6 |
| U42 | S17 | Ajout | Les onglets « Écritures » et « Comptes » entre « Banque » et « TVA », comme sur Q16.1-tenue-hors-de-piliqi-d-un-client-lie : l’onglet « Écritures » y dit que le dossier ne tient aucune comptabilité et offre l’export des écritures de gestion au format du FEC. | comptabilite.md l. 17 ; production-comptable-du-cabinet.md l. 16 ; donnees-fixes-des-images.md l. 135 (QM81, option a) | 1 |
| U43 | S18 | Données fixes | La facture FAC-MTR-2027-000413 du 03/12/2027 que cite la ligne VIES de 09:14 se compte sur la fiche : « Facturé en 2027 0,00 € 0 facture émise À encaisser 0,00 € Tout est réglé » → « Facturé en 2027 1 476,00 € 1 facture émise À encaisser 1 476,00 € 1 facture ouverte » ; « Dernier achat — Aucune facture pour l’instant » → « Dernier achat 03/12/2027 Aujourd’hui » ; « Documents 0 » → « Documents 1 ». | donnees-fixes-des-images.md l. 124 ; territoires-et-ventes-hors-de-france.md l. 51 ; donnees-fixes-des-images.md l. 136 (QM83, option a) | 1 |
| U44 | S19 | Données fixes | DSN de novembre d’un dossier dont le cabinet tient la paie, 0641 (8 710 €) et 0655 (1 836 €) : « Déposée par le prestataire de paie · prélèvement automatique » → « À déposer avant le 15/12 · PILIQI ne paie rien », comme F18.2-R16.2 ; celle de 0633 (2 733 €), sans paie dans sa lettre, ne change pas ; là où la bande cite l’ancienne mention, une ligne ajoutée à la fin de la bande dit qu’elle ne vaut plus. | donnees-fixes-des-images.md l. 81 ; donnees-fixes-des-images.md l. 66 ; donnees-fixes-des-images.md l. 137 (QM84, option a) | 5 |
| U47 | S19 | Données fixes | Fiche du dossier 0655 : « Comptes annuels et liasse CD Claire D. Signataire » → « Comptes annuels et liasse Paie et DSN (2 salariés) CD Claire D. Signataire » ; « IB Inès B. Collaboratrice comptable Social » → « IB Inès B. Collaboratrice comptable SV Sarah V. Gestionnaire de paie Social » ; « Paie Prestataire de paie : le cabinet comptabilise » → « Paie Tenue par le cabinet · Sarah V., gestionnaire de paie ». | donnees-fixes-des-images.md l. 81 ; donnees-fixes-des-images.md l. 66 ; donnees-fixes-des-images.md l. 137 (QM84, option a) | 4 |
| U48 | S19 | Données fixes | Synthèse du dossier 0655 : « IB Inès B. Collaboratrice comptable Contrôles en continu » → « IB Inès B. Collaboratrice comptable SV Sarah V. Gestionnaire de paie Contrôles en continu » ; « Comptes annuels et liasse Activité sur le dossier » → « Comptes annuels et liasse Paie et DSN (2 salariés) Activité sur le dossier ». | donnees-fixes-des-images.md l. 81 ; donnees-fixes-des-images.md l. 66 ; donnees-fixes-des-images.md l. 137 (QM84, option a) | 2 |
| U45 | S20 | Ajout | À la fin de la bande, une ligne dit que la ligne d’avant « Données fixes · Troc Multimédia a ici déclaré son expert-comptable », laissée à trancher, ne vaut plus : la page ne montre que l’état lié à Cabinet Exemple, avec l’estimation du cabinet du 02/12/2027. | donnees-fixes-des-images.md l. 83 ; donnees-fixes-des-images.md l. 110 ; missions-du-cabinet.md l. 45 | 2 |
