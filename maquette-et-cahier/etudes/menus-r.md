# Plan R · étude des restes de la maquette (14/12/2026)

## En bref

- 314 pages en 9 lots (R1 à R9, 35 pages au plus chacun). Façons : cabinet 110, claude 102, copie 42, part 60.
- Points traités : QM46 (journal AC-ATM), QM48 (numéros d’honoraires « CE-… »), QM51 (tenue de 0702), dossier 0702, factures d’Atelier Morel (0427), QM64 (huit séries de numéros), restes réglés par une règle.
- Questions QM70 à QM75, chacune avec son option a. L’option a vaut décision de Claude (option recommandée) tant que l’éditeur ne répond pas autrement ; elle est appliquée dans les lots, sauf pour QM73 (onglets des dossiers, 190 pages), qu’un lot à part applique après le plan R, avec ou sans réponse.
- Huit lignes à ajouter aux données fixes, de la ligne 120 à la ligne 127.
- Aucune page de la maquette, ni `donnees-fixes-des-images.md`, ni `m01.js` n’ont été changés : ce plan dit seulement quoi changer.

## Méthode

- État lu : le dépôt de la maquette à HEAD (commit 87643627, lots Q faits, avant le plan I) pour l’étude, puis à HEAD db92c605 (plan I appliqué) pour la vérification finale (ligne « Revérifié » ci-dessous), plus le plan I (`etude-coherence-i/plan.json` et `copies.json`) pour les pages qu’il crée ou change. Une page à part de `images-module-1d/` que crée le plan I, ou que ce plan demande de créer, se vérifie sur le texte de sa page d’origine.
- Scripts dans `etude-r/scripts/`, lancés avec `python3 -I` : `commun.py` (textes des pages, façons, copies), `cherche.py` et `voir.py` (recherche et lecture), `series.py` (inventaire d’une série de numéros : numéro, contextes, pages), `onglets.py` (barre des onglets de chaque page de dossier, comptée contre missions-du-cabinet.md l. 15), `source.py` (tous les changements, questions, lignes) et `plan.py` (pages trouvées par leur texte, menées à leur page cible, lots, `plan.md` et `plan.json`).
- `plan.py` vérifie que chaque texte cité avant « → » est bien sur la page cible (espaces ramenés à un seul), sauf pour les changements marqués « sans vérification » dans le script (textes qui varient d’une page à l’autre) ; il signale aussi une copie sans sa page source et une page déjà citée par le plan I. Dernier passage : aucune alerte.
- Façons : « part » (page à part dans `images-module-1d/` pour un écran de la maquette unique, existante, créée par le plan I ou à créer), « copie » (recopier la page source corrigée du même lot, après elle, avec ses quatre images WebP), « cabinet » (écran de l’espace du cabinet, modernisé à sa place), « claude » (page de 1c ou 1d, changée à sa place). Dans chaque lot, une page est suivie de ses copies.
- Renumérotations : sur une page, tous les changements de numéros se font en même temps, à partir des numéros de la page avant ce plan (état HEAD, ou page d’origine). `scripts/chaines.py` vérifie qu’aucune page ne reçoit un numéro qu’un autre de ses changements remplace (177 paires de numéros sur les pages, 0 chaîne, 0 numéro déjà présent sur sa page).
- Les inventaires de séries ont été refaits sur tout le texte des pages (fenêtres et modèles d’e-mail compris), pas seulement sur la zone principale.
- Revérifié le 14/12/2026 sur le dépôt à HEAD db92c605 (plan I appliqué, lot I13 compris), textes relus de nouveau : T02 part de la date du 08/01/2027 que le plan I a déjà mise ; R14 ne vise plus les six pages F17.12 (et leurs copies), qui montrent déjà FAC-CAB-2027-000291 et ne citent « CE-2027-11-0655 » que dans leur bande ; S04 laisse la bande de E7.1-devis-nouvelle-version-remplace, où S04b ajoute une ligne. Dernier passage : aucune alerte.
- Chaque ligne de règle citée a été relue le 14/12/2026 dans `/home/user/piliqiediteur/.claude/rules/`.

## Ce qui change, point par point

### QM46 · journal AC-ATM (option a appliquée)

Atelier Morel · Grands Champs n’a que l’activité « Chantiers » : ni facture d’achat, ni journal des achats (societe-et-etablissements.md l. 119 ; comptabilite.md l. 22 et l. 50). Ses pièces deviennent des charges du journal CH : Quincaillerie Martel QM-5631 devient l’écriture CH 000049 du 09/11/2027, proposée par PILIQI et validée par Paul R. (comptabilite.md l. 25 ; production-comptable-du-cabinet.md l. 23 ; ligne 121). Le journal « AC-ATM Achats » quitte la liste des journaux ; la TVA de 0427 n’a plus de « TVA récupérée sur les achats de marchandises » ; la balance âgée et la page « Pièces » suivent. Le lien de 0427 est une demande de rattachement acceptée, non une invitation (cabinets.md l. 76, l. 78 et l. 80 ; m01.js l. 50, l. 54 et l. 74).

### QM48 · numéros d’honoraires (option a appliquée)

Chaque « CE-… » prend un numéro de la série FAC de Cabinet Exemple · Lyon 2e (documents-de-vente.md l. 27 et l. 33 ; production-comptable-du-cabinet.md l. 28). Table de la série : ligne 120. Les honoraires d’octobre de 0427 sont payés le 26/11/2027 par le prélèvement du 25/11 (QM71) ; ceux de novembre restent dus (paiements-et-avoirs.md l. 72 et l. 73). « CE-2027-1147 » devient FAC-CAB-2027-000294, des honoraires complémentaires (QM70). Le forfait de 0633 vaut 780 € (N17.5).

### QM51 · tenue de 0702 (option a appliquée)

Les trois pages qui disent « Tenue dans PILIQI » pour 0702 passent à « Tenue par mon cabinet », onglets « Écritures » et « Comptes » compris (comptabilite.md l. 16).

### Dossier 0702 Maison Ferrand

Cinq établissements (m01.js l. 101 à l. 105), donc « 5 établissements ouverts » et un forfait de 780 € HT (5 établissements, OSS) ; aucun signataire au 03/12/2027 (equipe-du-cabinet.md l. 32) ; la lettre de mission prévoit la paie et Sarah V. en est la gestionnaire (QM72 : l’option a a changé pendant l’étude, après relecture des lignes 66 et 81 et de N18.2-cabinet-dossier-sans-signataire) ; les lignes d’activité copiées de 0427 laissent la place à des lignes de 0702 ; les pièces copiées d’Atelier Morel deviennent celles de Maison Ferrand (ligne 123). SARL Hôtel des Tilleuls n’a qu’un établissement (m01.js l. 94).

### Factures d’Atelier Morel (0427)

Numéros sur six chiffres « FAC-ATM-2027-000NNN », jamais « F2027-0NNN » (documents-de-vente.md l. 27, l. 28, l. 33 et l. 37). FAC-ATM-2027-000214 (Crèche Les Lutins) est du 02/12/2027, date de la majorité des pages, proposée par PILIQI et validée par Inès B. (ligne 122).

### QM64 · séries de numéros (option a appliquée ; QM74 pour ce que la seule renumérotation ne règle pas)

Une table par série aux données fixes (lignes 124 à 126), qui garde les numéros montrés sur le plus de pages, puis le changement de chaque page qui s’en écarte (documents-de-vente.md l. 27, l. 31 et l. 33 ; devis.md l. 22 et l. 27) :

- FAC-MTR-2027 : 000391 du 23/10 et 000394 du 19/11 gardés ; entre eux, seuls 000392 (26/10) et 000393 (06/11). La page E9.13 passe à 000394 ; la facture d’Opérateur Mobile Exemple du 27/11 (157,51 €) devient 000397, et la facture du ticket transformé le 03/12 devient 000418 ; l’export de Sunrise du 15/11 devient 000399 du 30/11 ; Pacific Gadgets et Parts Lyon BV, numérotés sous 000384 (08/09), prennent une date d’août ; la fin de la série (000408 à 000418) suit l’heure des factures du 01/12 au 03/12 ; la relance du 02/12 vise 000384 (QM75) ; les grands livres suivent (QM74).
- DEV-MTR-2027 : 000074 du 23/11 gardé (ligne 119 inchangée : 000082 du 02/12 est la nouvelle version de 000074). Les devis d’avant le 23/11 prennent 000069 à 000073, ceux d’après 000075 à 000081 ; le devis à 1 800,00 € de N6.8 devient 000083. RAC-MTR-2027-000010 (12/11) devient 000008.
- FAC-LOR-2027 : les dates des pages sont des échéances, sans écart ; seul « FAC-LOR-2027-000391 », copié de Montreuil, devient 000199.
- DEV-RRN-2026 : sans écart (les dates de N8.3 sont des réceptions et des retenues). DEV-RRN-2027 : 000078 du 14/10 devient 000070.
- FAC-PAR-2027 : 000212 (23/11 et 02/12) devient 000321 et 000333.
- FAC-LYN-2027 : 000121 (paiement du 05/11, contre-passation du 07/11) est juste ; ses numéros s’écrivent sur six chiffres. Les numéros d’acceptation ACC-MTR aussi (documents-de-vente.md l. 31 et l. 33).
- ACH-MTR-2027 : pas de règle de série pour les factures d’achat ; seuls les contenus doubles sont corrigés : le règlement du 02/11 à Accessoires Pro Distribution vise 000085 (000084 est la facture d’achat d’un rachat, E12.1-mention-correction ; 000089 celle de Reconditionneur Atlantique) ; 000090 reste la facture de Mobilteile Großhandel GmbH, la facture reçue de Distrimobile France devient 000094 et celle de l’objet inscrit au livre 000095.

### Restes réglés

Adresse de Montreuil et début du livre de police au 08/01/2027 sur E12.1 (ligne 127) ; « AVO-ATL » devient « AV-ATL » (documents-de-vente.md l. 30) ; le rachat 2027-311 est « Créée par le livre de police » (livre-de-police-et-occasion.md l. 55 ; ligne 109). Les autres restes sont dans « Douteux » avec leur verdict.


## Lignes à ajouter aux données fixes

Texte prêt à coller à la fin de `donnees-fixes-des-images.md`, une ligne par numéro.

- l. 120 : Série « FAC » de Cabinet Exemple · Lyon 2e en 2027 (QM48, option a ; QM70 et QM71, option a) : les honoraires mensuels de SAS Atelier Morel (dossier 0427), 890,00 € HT, 178,00 € de TVA, 1 068,00 € TTC chacune, datées du 18 de leur mois, échéance le 25 du mois suivant, prélevées ce jour-là et notées payées le lendemain : FAC-CAB-2027-000018 (janvier, payée le 26/02), 000044 (février, 26/03), 000071 (mars, 26/04), 000098 (avril, 26/05), 000127 (mai, 26/06), 000156 (juin, 26/07), 000183 (juillet, 26/08), 000209 (août, 26/09), 000236 (septembre, 26/10), 000262 (octobre, 26/11) et 000289 (novembre, du 18/11/2027, échéance 25/12/2027, restant due au 03/12/2027). Le 18/11/2027 aussi : 000290 SAS Lebrun Mobile (0633), 780,00 € HT, 936,00 € TTC ; 000291 SARL Troc Multimédia (0655), 650,00 € HT, 780,00 € TTC ; 000292 SAS Maison Ferrand (0702), 780,00 € HT, 936,00 € TTC ; 000293 SAS Mobile Express (0641), forfait de novembre, 1 100,00 € HT, 220,00 € de TVA, 1 320,00 € TTC, pour toute la société. Le 19/11/2027 : 000294 SAS Mobile Express, adressée à Montreuil · Croix-de-Chavaux, honoraires complémentaires de novembre (tenue de la comptabilité de Montreuil), 450,00 € HT, 90,00 € de TVA, 540,00 € TTC, échéance 19/12/2027, par virement. Les numéros qu’aucune image ne montre (000001 à 000017, 000019 à 000043, 000045 à 000070, 000072 à 000097, 000099 à 000126, 000128 à 000155, 000157 à 000182, 000184 à 000208, 000210 à 000235, 000237 à 000261, 000263 à 000288) sont d’autres factures du cabinet, chacune datée entre les deux factures montrées qui l’entourent ; aucune image ne montre de facture de 2027 après 000294 ; aucun numéro « CE-… » n’existe (`documents-de-vente.md` l. 27, l. 28 et l. 33 ; `production-comptable-du-cabinet.md` l. 28 et l. 29).
- l. 121 : Dossier 0427, Quincaillerie Martel QM-5631 (ligne 101) : pièce du 09/11/2027 déposée par la société, charge proposée par PILIQI et validée par Paul R. le 10/11/2027 à 10:05, écriture CH 000049 datée du 09/11/2027, réglée le 25/11/2027 (BQ01 000431, 223,80 €) et lettrée. Au 03/12/2027, fournisseurs de 0427 (ces montants remplacent ceux de la ligne 100) : 401000 9 532,20 € (Scierie Durand FA-27-1102 4 200,00 ; Énergie Locale EL-2027-118843 375,00 ; Télécom Pro TP-11-2027 95,99 ; Fournitures du Rhône FR-27-0877 3 793,21 ; Cabinet Exemple FAC-CAB-2027-000289 1 068,00), 404000 22 200,00 €, 31 732,20 € à payer.
- l. 122 : Factures d’Atelier Morel · Grands Champs : série « FAC-ATM-2027-… » sur six chiffres, jamais « F2027-0NNN » (`documents-de-vente.md` l. 33) ; FAC-ATM-2027-000214, Crèche Les Lutins, mobilier enfants sur mesure, 4 150,00 € HT, 4 980,00 € TTC, du 02/12/2027, proposée par PILIQI et validée par Inès B. au journal VT-ATM.
- l. 123 : Dossier 0702 Maison Ferrand (QM72, option a) : sa lettre de mission prévoit la tenue de la comptabilité des cinq établissements et la TVA mensuelle, les déclarations OSS trimestrielles (déposées hors de PILIQI), les comptes annuels et la liasse, le juridique annuel et la paie de ses 6 salariés, pour 780,00 € HT par mois ; équipe : Paul R. (chef de mission), Inès B. (collaboratrice comptable), Sarah V. (gestionnaire de paie, comme aux lignes 66 et 81), Marc L. (juriste), sans signataire au 03/12/2027 (avatars « PR IB ML SV ») ; sans signataire, la DSN de novembre ne se note pas (N18.2-cabinet-dossier-sans-signataire) ; Paul R. a saisi le brouillon n° 77 le 03/12/2027 à 08:40. Pièces de novembre à traiter (R16.3-pieces-sans-signataire) : avoir de Transports Rapides du Rhône AV-TRR-27-0091 du 30/11/2027 (livraison du 12/11/2027 facturée deux fois, −260,00 € HT, −312,00 € TTC, 624100 Transports sur achats), Télécom Pro TP-11-2027-MF du 28/11, Froid Pro Lyon FPL-2027-4410 du 24/11 (immobilisation, 7 776,00 €), Restaurant L’Établi NE-2311-118, Station du Pont T-221127-0457, Domaine des Terres Dorées DTD-2027-118 déposée en doublon de la facture d’achat validée, Emballages du Rhône ER-27-5631 du 09/11 (223,80 €), Énergie Locale EL-2027-118871 du 03/11. Dossier 0633 : sa lettre ne prévoit pas la paie ; Inès B. a saisi l’écriture de paie PA-11 au brouillard le 01/12/2027 à 10:15.
- l. 124 : Série FAC-MTR-2027 de Montreuil · Croix-de-Chavaux (QM64 et QM74, option a) : numéro, date d’émission, client, TTC. 000262 du 06/07/2027, Sunrise Trading Ltd, export sans preuve de sortie ; 000366 du 18/08/2027, Parts Lyon BV, livraison intracommunautaire ; 000370 du 29/08/2027, Pacific Gadgets Pty, export ; jusqu’à 000383, factures non montrées, au plus tard le 08/09/2027 ; 000384 du 08/09/2027, SAS Nettoyage Pro Est, 1 184,40 €, échue le 23/10/2027 (45 jours, comme 000394), chèque n° 0482915 rejeté le 02/12/2027, restant due, relance 1 du 02/12/2027 à 14:30 refusée (adresse inconnue) ; 000385 du 15/09/2027, Opérateur Mobile Exemple, 842,00 € ; 000386 du 27/09/2027, Éco-organisme (bonus réparation), 312,60 € ; 000387 du 01/10/2027, SAS Nettoyage Pro Est, 2 034,70 €, payée ; 000388 du 06/10/2027, Éco-organisme (bonus réparation), 156,40 €, échéance le 05/12/2027 ; 000389 du 18/10/2027, Éco-organisme (bonus réparation), payée ; 000390 du 19/10/2027, SAS Nettoyage Pro Est, 2 672,70 €, payée ; 000391 du 23/10/2027, Opérateur Mobile Exemple, 1 353,20 €, en retard depuis le 22/11/2027 ; 000392 du 26/10/2027, Éco-organisme (bonus réparation), 244,66 € ; 000393 du 06/11/2027, Éco-organisme (bonus réparation), 2 294,10 € ; 000394 du 19/11/2027 à 11:23, SAS Nettoyage Pro Est, 295,10 €, devis d’origine DEV-MTR-2027-000068, acompte RAC-MTR-2027-000008 du 12/11/2027 (100,00 €) déduit, partiellement payée ; 000395 du 22/11/2027, Opérateur Mobile Exemple, 1 572,80 € (1 310,67 € HT), refusée par le client ; 000396 du 24/11/2027, Éco-organisme (bonus réparation), 1 929,10 € (1 607,58 € HT) ; 000397 du 27/11/2027, Opérateur Mobile Exemple, 157,51 €, payée par chèque le 30/11/2027 ; 000398 du 29/11/2027, Handyteile Berlin GmbH, livraison intracommunautaire ; 000399 du 30/11/2027 à 10:40, Sunrise Trading Ltd, export, payée ; 000400 à 000407, non montrées, du 30/11 au 01/12/2027 ; 000408 du 01/12/2027, SAS Nettoyage Pro Est, envoyée le 01/12/2027 à 17:48 ; 000409, au plus tard le 02/12/2027 (paiement refusé par l’API le 03/12/2027 à 08:12) ; 000410 du 02/12/2027 à 14:12, Marion Lefèvre, devis DEV-MTR-2027-000081 ; 000411, entre le 02/12/2027 à 14:12 et le 03/12/2027 à 09:07, soldée, 45,90 € ; 000412 du 03/12/2027 à 09:07, émise par l’API ; 000413 du 03/12/2027 à 09:14, Atelier Mobile Bruxelles SRL ; 000414 du 03/12/2027 entre 09:14 et 14:12, Camille Roux, devis DEV-MTR-2027-000079 ; 000415 du 03/12/2027 à 14:12, Julien Leroy, 69,00 €, devis DEV-MTR-2027-000077 signé hors de l’établissement, échéance le 02/01/2028 ; 000416 du 03/12/2027, émise au plus tard à 14:12, SAS Nettoyage Pro Est, envoi du 03/12/2027 à 14:12 en attente de 15:00 (plafond d’envois de l’heure atteint). 000417 du 03/12/2027 après 14:12, 589,00 €, réglée en partie par la reprise d’un objet du livre de police (230,00 €, E12.1-nouveau-rachat-reprise) ; 000418 du 03/12/2027 après 14:12, facture du ticket TK-MTR-2027-008192 du 03/12/2027 à 09:07, transformé. Rien après 000418. Aucune facture de Montreuil n’est datée entre le 23/10 et le 19/11/2027 hors 000392 et 000393 ; les factures de novembre d’Opérateur Mobile Exemple des grands livres de la société sont de Paris 11e (ligne 126).
- l. 125 : Série DEV-MTR-2027 de Montreuil (QM64, option a) : numéro, date d’émission, client, TTC. Jusqu’à 000067, devis non montrés ; 000068, au plus tard le 14/10/2027, SAS Nettoyage Pro Est, accepté avec l’acompte RAC-MTR-2027-000008 du 12/11/2027, transformé en FAC-MTR-2027-000394 le 19/11/2027 ; 000069 du 14/10/2027, SAS Nettoyage Pro Est, 223,90 €, transformé en facture ; 000070 du 24/10/2027, Place de marché en ligne, 248,80 €, refusé ; 000071 du 02/11/2027, Alex Martin, envoyé, valide jusqu’au 02/12/2027 ; 000072 du 07/11/2027, Opérateur Mobile Exemple, 205,90 €, envoyé, expire le 07/12/2027 ; 000073 du 21/11/2027, Éco-organisme (bonus réparation), 59,80 €, accepté, à transformer en facture ; 000074 du 23/11/2027, SAS Nettoyage Pro Est, 488,80 €, remplacé par 000082 ; 000075 du 23/11/2027, SAS Nettoyage Pro Est, envoyé par son lien, valable jusqu’au 23/12/2027 ; 000076, au plus tard le 28/11/2027, Camille Roux, 1 249,00 €, acompte RAC-MTR-2027-000009 de 300,00 € reçu le 28/11/2027 ; 000077 du 29/11/2027, Julien Leroy, signé hors de l’établissement, accepté le 01/12/2027 ; 000078 du 29/11/2027, non montré ; 000079 du 29/11/2027, Camille Roux, accepté en ligne (ACC-MTR-2027-000005), transformé en FAC-MTR-2027-000414, rétracté le 03/12/2027 ; 000080 du 30/11/2027, Eden Faure, 1 573,00 € ; 000081 du 01/12/2027, Marion Lefèvre, accepté le 01/12/2027 ; 000082 du 02/12/2027, SAS Nettoyage Pro Est, 488,80 €, nouvelle version de 000074 (ligne 119, inchangée) ; 000083 du 03/12/2027, SAS Nettoyage Pro Est, 1 800,00 €, 300,00 € d’acompte reçus. Reçus d’acompte RAC-MTR-2027 : 000008 du 12/11/2027 (SAS Nettoyage Pro Est, 100,00 €, pour 000068), 000009 du 28/11/2027 (Camille Roux, 300,00 €, pour 000076), 000010 du 03/12/2027 (SAS Nettoyage Pro Est, 300,00 €, pour 000083).
- l. 126 : Autres séries (QM64 et QM74, option a). FAC-LOR-2027 de Lorient · Location (les dates des pages sont des échéances) : 000171, M. Yann Kerjean (contrat CTR-LOR-2027-000012, échafaudage roulant), loyer d’octobre et de novembre, 900,00 €, échu le 15/10/2027 ; 000187 du 01/11/2027, M. Yann Kerjean, frais de nettoyage, 120,00 €, échéance le 16/11/2027 ; 000198 du 01/11/2027, Atelier Menuiserie Le Gall, loyer de novembre, 480,00 €, échu le 01/11/2027 ; 000199, entre le 01/11 et le 22/11/2027, Opérateur Mobile Exemple, 1 353,20 €, échue le 22/11/2027, en retard. DEV-RRN-2026 (dates d’acceptation ; montants facturés TTC de N8.3) : 000040, M. Kerven, accepté le 07/01/2026, 15 000,00 € ; 000058, SARL Bati Ouest, 20/01/2026, 14 000,00 € ; 000064, Mme Dubreuil, 11/02/2026, 9 600,00 € ; 000071, M. et Mme Guéguen, 02/03/2026, 24 800,00 €. DEV-RRN-2027 : 000049, SCI Les Mouettes, 37 000,00 € facturés, chantier réceptionné le 20/05/2027 ; 000052, M. Hamon, accepté le 08/03/2027, 18 000,00 € facturés ; 000055, SARL Constructions Armor, chantier de la ZA de l’Exemple à Bruz, en autoliquidation (N8.5), accepté entre le 08/03 et le 12/07/2027, montant du devis montré par aucune page ; 000058, M. et Mme Le Bihan, accepté le 12/07/2027, 12 000,00 € facturés à 60 % ; 000070 du 14/10/2027, SAS Nettoyage Pro Est, 223,90 € ; 000074 du 23/11/2027, SAS Nettoyage Pro Est, 488,80 €. FAC-PAR-2027 : 000211, avant le 02/11/2027 (client de N21.3) ; 000301 du 02/11/2027, Opérateur Mobile Exemple, 3 000,00 € ; 000304 du 05/11/2027, Opérateur Mobile Exemple, 172,72 € ; 000308 du 10/11/2027, Opérateur Mobile Exemple, 263,59 €, payée par virement le 20/11/2027 (CA-VIR-PAR 000188, PAI-PAR-2027-000308) ; 000310 du 12/11/2027, Opérateur Mobile Exemple, 361,24 € ; 000318 du 19/11/2027, Opérateur Mobile Exemple, 86,10 € ; 000319 du 19/11/2027, SAS Nettoyage Pro Est, 330,28 € ; 000320 du 22/11/2027, Opérateur Mobile Exemple, 321,26 € ; 000321 du 23/11/2027, Place de marché en ligne, 2 123,50 €, payée en espèces le 25/11/2027 ; 000332 du 02/12/2027, SAS Nettoyage Pro Est, 185,52 € ; 000333 du 02/12/2027, SAS Nettoyage Pro Est, 1 180,40 €. Écritures VT-PAR : 000302 du 02/11, 000305 du 05/11, 000309 du 10/11, 000311 du 12/11, 000319 et 000320 du 19/11, 000322 du 22/11, 000334 du 02/12/2027. FAC-LYN-2027 de Lyon 3e · Guillotière, sur six chiffres : 000118, réglée par virement le 02/11/2027, 890,00 € ; 000121, payée en ligne le 05/11/2027, 380,00 €, paiement contre-passé le 07/11/2027 (contestation) ; 000124, payée en ligne le 06/11/2027, 215,00 € ; 000400 du 24/11/2027, vente sur place de marché en ligne (régime de la marge), 329,00 €. ACH-MTR-2027 (aucune règle de série n’est écrite pour les factures d’achat ; un numéro, une seule facture) : 000084, facture d’achat d’un rachat du livre de police (E12.1-mention-correction) ; 000085, Accessoires Pro Distribution, 3 755,58 €, réglée le 02/11/2027 ; 000089, Reconditionneur Atlantique, F63759, 2 143,97 €, du 22/11/2027 ; 000090, Mobilteile Großhandel GmbH, GM-DE-78110, 385,56 €, du 10/11/2027 (TVA allemande à régulariser) ; 000094, Distrimobile France, facture reçue par la plateforme et validée (N9.4) ; 000095, facture d’achat créée par l’inscription au livre de police de l’objet IMEI 354123087654325, 320,00 €, entré en stock le 03/12/2027.
- l. 127 : Montreuil · Croix-de-Chavaux (SAS Mobile Express, 0641) : adresse « 4 place de la Croix-de-Chavaux, 93100 Montreuil » depuis l’ouverture de l’établissement, sur toutes les pages, jamais « 14 rue de Paris » ; livre de police ouvert le 08/01/2027, jour de la validation de la société : une période de téléchargement ou d’adresse du livre commence au plus tôt le 08/01/2027.

## Questions à l’éditeur

Chaque question a son option a, recommandée : sans réponse, elle vaut décision de Claude (option recommandée) ; une réponse de l’éditeur la remplace. Sauf QM73, l’option a est déjà appliquée dans les lots ; une autre réponse changerait les pages nommées.

### QM70 · Facture « CE-2027-1147 » des pages X9

Les pages X9 (facture reçue par SAS Mobile Express de Cabinet Exemple) montrent « CE-2027-1147 », « Honoraires de la mission courante, novembre 2027 », pour 450,00 € HT, alors que le forfait de novembre de 0641 est la facture FAC-CAB-2027-000293 (1 100,00 € HT, N17.5 et R17.4).

- **a (appliquée)** : c’est une autre facture, FAC-CAB-2027-000294 du 19/11/2027, « Honoraires complémentaires, novembre 2027 : tenue de la comptabilité de Montreuil · Croix-de-Chavaux », 450,00 € HT (ligne 120 ; changements R15 et R17).
- **b** : les pages X9 montrent FAC-CAB-2027-000293 avec ses montants (1 100,00 € HT) : toutes leurs lignes de montants changent.

### QM71 · Honoraires d’octobre de 0427

N17.7 dit « Prélevée le 25 », R17.4 et F17.12 disent « En retard de 8 jours ». Le prélèvement du 25/11/2027 de 1 068,00 € est sur le relevé de 0427 (E16.1) ; une facture réglée n’est plus en retard (paiements-et-avoirs.md l. 72 et l. 73 ; production-comptable-du-cabinet.md l. 29).

- **a (appliquée)** : FAC-CAB-2027-000262 (octobre) est payée le 26/11/2027 par le prélèvement ; seule FAC-CAB-2027-000289 (novembre, échéance le 25/12) reste due (changements R10 à R12).
- **b** : « En retard de 8 jours » est gardé et le prélèvement du 25/11 part du relevé de 0427 (E16.1 et ses copies) ; N17.7 change.

### QM72 · Paie du dossier 0702 Maison Ferrand

Les lignes 66 et 81 des données fixes, R13.4 (équipes des dossiers), l’accueil de Sarah V. (R13.2) et N18.2-cabinet-dossier-sans-signataire disent que la lettre de mission de 0702 prévoit la paie, Sarah V. en étant la gestionnaire ; 29 pages de la maquette (18 pages à dessiner, pages à part et copies ramenées à leur page cible) montrent pourtant l’équipe de 0702 « PR IB ML », sans SV.

- **a (appliquée)** : 0702 a la paie de ses 6 salariés, Sarah V. est sa gestionnaire de paie ; ces pages ajoutent « SV » à l’équipe (changement R26 ; ligne 123). N18.2-cabinet-dossier-sans-signataire garde son cas : sans signataire, la DSN ne se note pas (missions-du-cabinet.md l. 29).
- **b** : la lettre de 0702 ne prévoit pas la paie : Sarah V. quitte l’équipe de 0702 (R13.4, R13.2), les lignes 66 et 81 changent, et N18.2-cabinet-dossier-sans-signataire n’a plus de dossier à montrer (aucun autre dossier n’est sans signataire).

### QM73 · Onglets « Paie et DSN », « Juridique » et « Conseil et IS » d’un dossier

missions-du-cabinet.md l. 15 : ces onglets « ne s’ouvrent qu’aux rôles qui les lisent » (« Paie et DSN » : gestionnaire de paie et signataire ; « Juridique » : juriste et signataire ; « Conseil et IS » : rôles qui tiennent la comptabilité) ; le propriétaire du cabinet sans ces rôles lit de la paie les totaux du mois et l’état des DSN. Relevé de `scripts/onglets.py` sur les 251 pages de dossier dont le compte a un rôle (rôles de R13.4) : 61 pages montrent les onglets de la lecture a, 190 non ; la barre la plus courante (« Juridique » et « Conseil et IS », sans « Paie et DSN ») ne suit aucune des deux lectures.

Onglets que montre chaque compte dans la lecture a (P : Paie et DSN, J : Juridique, C : Conseil et IS) : 0427 Claire D. PJC, Paul R. C, Inès B. C, Sarah V. PC (assistante et gestionnaire de paie), Marc L. J ; 0512 et 0633 Claire D. PJC, Paul R. C, Inès B. C, Marc L. J ; 0641 Paul R. PJC (signataire), Claire D. PC (chef de mission et propriétaire), Inès B. C, Sarah V. P, Marc L. J ; 0655 Claire D. PJC, Paul R. C, Inès B. C, Sarah V. P ; 0702 Paul R. C, Inès B. C, Sarah V. P, Marc L. J, Claire D. P (propriétaire sans rôle) ; 0719 et 0731 Claire D. PJC, Paul R. et Inès B. C. Un onglet montré s’ouvre, ou dit ce qui manque (lettre de mission, partage du client).

Écarts relevés (pages, dossier, compte, onglets montrés → onglets de la lecture a) : 11 · 0427 · Claire D. · JC → PJC ; 24 · 0427 · Inès B. · PJC → C ; 35 · 0427 · Paul R. · PJC ou JC → C ; 12 · 0427 · Sarah V. · JC, P ou PJC → PC ; 8 · 0512 · Claire D. · JC → PJC ; 2 · 0512 · Inès B. · JC → C ; 1 · 0512 · Marc L. · JC → J ; 2 · 0512 · Paul R. · JC → C ; 4 · 0633 · Claire D. · JC ou P → PJC ; 23 · 0633 · Inès B. · JC → C ; 1 · 0633 · Marc L. · JC → J ; 12 · 0633 · Paul R. · JC → C ; 6 · 0641 · Claire D. · JC ou PJC → PC ; 4 · 0641 · Paul R. · JC → PJC ; 4 · 0655 · Claire D. · JC → PJC ; 11 · 0655 · Inès B. · JC → C ; 6 · 0702 · Claire D. · JC → P ; 13 · 0702 · Paul R. · JC → C ; 3 · 0719 · Claire D. · C ou JC → PJC ; 6 · 0731 · Claire D. · J ou JC → PJC ; 2 · 0731 · Paul R. · JC → C. Les 13 pages du dossier 0388 (BNC, client non lié) n’ont aucun des trois onglets et ne sont pas comptées.

- **a (décision de Claude, option recommandée)** : la barre d’un dossier ne montre à chaque compte que les onglets qu’il lit, comme ci-dessus ; un lot à part change les 190 pages après le plan R, avec ou sans réponse (relevé refait sur HEAD db92c605 : 61 pages conformes, 190 écarts).
- **b** : la barre montre les trois onglets à tout compte du dossier ; un onglet que le rôle ne lit pas ouvre « Cette page n’est pas ouverte à votre compte » (comme R14.2-role-sans-acces) ; un lot à part change 164 pages, dont les pages R18.1-onglets-* qui ne montrent qu’un onglet.

### QM74 · Factures de Montreuil qui ne tiennent pas dans la série FAC-MTR

Avec FAC-MTR-2027-000391 du 23/10/2027 et 000394 du 19/11/2027 gardés (QM64), aucune facture de Montreuil ne peut être datée entre le 23/10 et le 19/11 hors 000392 et 000393, ni entre le 19/11 et le 29/11 hors 000395 à 000397. Plusieurs pages montrent pourtant des factures de Montreuil à ces dates : les grands livres de la société et de l’expert-comptable déclaré (000364 du 05/11, 000370 du 10/11, 000383 du 19/11), le grand livre de Montreuil (cinq factures du 22/11 au 26/11), les preuves d’export (Sunrise du 15/11, Pacific Gadgets du 29/10, Parts Lyon BV du 18/10), la fin de la série (000412, 000413 et 000415 aux heures croisées, 000401 du 03/12, 000397 d’un ticket du 03/12, 000123 du 03/12) et la vérification VIES du 14/09 (000312). Renuméroter seul ne suffit pas : il faut changer des dates, un établissement ou des lignes.

- **a (appliquée)** : les trois factures d’Opérateur Mobile Exemple des grands livres deviennent des factures de Paris 11e (FAC-PAR-2027-000304, 000308 et 000318, mêmes dates et montants ; S20, S20b) ; le grand livre de Montreuil garde, du 22/11 au 26/11, les deux factures de la table (000395 et 000396 ; S21) ; l’export de Sunrise devient 000399 du 30/11 (S14, S15), Pacific Gadgets et Parts Lyon BV prennent une date d’août (S15b) ; 000415 de Marion Lefèvre devient 000410 (S16), la facture de Julien Leroy devient 000415 du 03/12 à 14:12 (S17), la vérification VIES du 03/12 vise 000413 et celle du 14/09 n’a pas de document (S18), l’envoi du 01/12 vise 000408 (S19), l’envoi en attente du 03/12 à 14:12 vise 000416 (S17b), la vente réglée par une reprise devient 000417 (S27) et la facture du ticket transformé le 03/12 devient 000418 (S28). Table : ligne 124.
- **b** : ces pages gardent leurs lignes, et la ligne 124 note que les grands livres, N7.5 et E4.3 montrent des factures d’illustration hors de la série ; seules les renumérotations simples de QM64 restent.

### QM75 · Facture FAC-MTR-2027-000388 relancée chez SAS Nettoyage Pro Est

E9.3 et E12.6 font de FAC-MTR-2027-000388 une facture d’Éco-organisme (bonus réparation) du 06/10/2027 (156,40 €, échéance le 05/12/2027) ; N7.2 (envois, trois pages) la relance le 02/12/2027 chez SAS Nettoyage Pro Est, et N7.3-modele-relance-cheque-rejete la date du 25/10/2027 (240,00 €, échue le 25/11/2027, chèque rejeté). Aucun numéro n’est libre le 25/10 (000391 du 23/10, 000392 du 26/10), ni le 11/10 (échéance de 45 jours de SAS Nettoyage Pro Est).

- **a (appliquée)** : la relance et le chèque rejeté visent FAC-MTR-2027-000384 de SAS Nettoyage Pro Est (08/09/2027, 1 184,40 €, échue le 23/10/2027), restée due ; N7.2 garde l’adresse et l’échec, N7.3 prend le numéro, la date, le montant et l’échéance de 000384 (S31, S32 ; ligne 124).
- **b** : la relance vise 000391 d’Opérateur Mobile Exemple (seule facture de Montreuil en retard dans la ligne 124), à son adresse ; N7.2 et N7.3 changent aussi de destinataire.


## Douteux et restes non réglés par ce plan

Chaque reste de `etude-qm43/restes-pour-plan-r.md` et chaque point douteux des plans Q et I, avec son verdict. « Non vérifié » : le point n’a pas été relu page à page dans cette étude.

### Réglés par ce plan

- QM46, QM48 et QM51 (lots annoncés par le plan Q) : points QM46, QM48 et QM51 ci-dessus.
- DEV-MTR-2027-000082 (ligne 119 contre N6.8-acompte-professionnel) : la ligne 119 reste ; le devis à 1 800,00 € devient 000083 (S06).
- « Onglet Juridique » sur R16.5 et R16.2 : relevé complet en QM73.
- FAC-MTR-2027-000388 relancée chez SAS Nettoyage Pro Est (N7.2, N7.3) : QM75 (S31, S32). ACH-MTR-2027-000090 à trois contenus : S29, S30.
- Liens d’un cabinet datés avant la validation de la société : conformes à QM61 (cabinets.md l. 79 et l. 81) ; rien à changer.
- Livres de police de Paris 11e et de Vincennes ouverts le 08/01/2027 : jour de la validation de Mobile Express, conforme.
- FAC-LYN-2027-000121 du 05/11 et du 07/11 (R23.1) : un paiement en ligne et sa contre-passation, conforme ; seule la forme des numéros change (S24).
- Adresse de Montreuil sur E12.1-presenter-le-livre et période de E12.1-consultations : T01, T02, ligne 127. « AVO-ATL » : T03. Rachat 2027-311 « Déposée par le client » sur les pages à part de E5.13 et E9.7 : T04.

### Restent à trancher ou à relever (non changés)

- E7.1 (liste des devis de Montreuil) : après S01, elle montre 000069 à 000074 ; les devis 000075 à 000083 (ligne 125), plus récents, n’y sont pas. Proposition : un lot à part ajoute en tête de la liste les devis du 23/11 au 03/12 de la ligne 125, ou la liste montre un filtre qui les écarte.
- E4.3 : le résumé « valide sur VIES selon la consultation WAPIAAAAW0SEMIS du 14/09/2027 » ne cite pas la dernière consultation (03/12/2027 à 09:14) ; le numéro de consultation contient « SEMIS ». Non changé.
- C8.2 reprend sous DEV-RRN-2027 les numéros et dates de devis de Montreuil (000074 du 23/11) : S23 ne règle que l’ordre ; le contenu, non vérifié.
- Estimation de l’impôt au 30/11 (F10.12 et sa page à part, F17.20-083) : non vérifié contre missions-du-cabinet.md l. 44 et l. 45.
- Dispense du 4e acompte (E3.12, R17.5, R18.1-conseil-et-is-dispense-du-4e-acompte, F26.22-R17.5) et ligne « le 4e acompte peut ne pas être versé » de R16.2 et F18.2-R16.2 : conforme à missions-du-cabinet.md l. 44 côté cabinet ; le texte côté société (l. 45) non vérifié.
- Ticket Z n° 3 sur la page à part de E11.6 : non vérifié.
- Troc Multimédia à la fois liée et déclarante (bande de F18.8-F17.20-083, « Troc Multimédia a ici déclaré son … ») : non changé ; à trancher avec la ligne de données fixes qui décrit Troc.
- Q16.1 (onglets « Écritures / Comptes » et bandeau du FEC) contre R16.1-synthese-tenue-hors-de-piliqi, qui ne les a pas : à aligner sur Q16.1.
- Compteurs de E3.13 et F3.15-echeancier (52 échéances sous « Toutes 53 ») : non changé.
- Paie de 0427 : comptes 645100 et 645300 différents entre E16.1 et N18.8 : non vérifié. Paie de 0633 (sans paie dans la lettre, écriture PA-11 du prestataire) : conforme à missions-du-cabinet.md l. 22 (ligne 123).
- Dépôt « facture-fabre-novembre.pdf », rachats 306 et 314 qui se croisent, remises de Troc à la semaine, OD-12-99 (comptabilite.md l. 63) : non vérifiés.
- Totaux de l’exercice de Montreuil (N6.5, douteux du plan I) ; série des mois de N6.5-clotures-du-mois (novembre à 40 850,10 €, ligne 112) ; compteurs de N6.5-fiche-d-un-exercice (10) et N6.5-fin-anticipee (9) : à fixer par un lot à part.
- N11.4-grand-livre-un-etablissement : écritures CA-ESP-MTR 000249 à 000253 face aux Z 000248 à 000252 : S21 refait la page ; les numéros des écritures de caisse, non vérifiés.
- E26.5 (clôtures au téléphone) : « 1 à 25 sur 54 », « Clôtures 54 », « Clôtures automatiques 11 » n’ont pas suivi l’ajout du 28/11/2027 : non changé.
- RUM « PLQ-ME-000417 » sur l’abonnement d’Atelier Morel (N24.1) et de Cabinet Exemple : à donner à chaque société sa référence de mandat aux données fixes.
- SIRET de CAY ; N4.4-tgca-* : « Les Cayes Marine SARL » avec le SIREN et l’e-mail de SAS Nettoyage Pro Est : à trancher (client à part, avec son SIREN et son adresse).
- N25.9-recuperation-transfert-compte-nouveau : « Marie Aubry » alors que le demandeur est S. Haddad : non changé.
- Pages à part E13.2-ajouter-une-personne et E13.2-cabinet-comptable-expert-comptable-declare (Troc) qui citent la carte de Lebrun : non changé.
- R13.1-accueil-cabinet-non-actif (et sa copie) : cabinet non actif alors que Cabinet Exemple est vérifié depuis le 29/12/2026 : la page montre l’état d’avant la vérification ; à dater d’avant le 29/12/2026 ou à donner à un autre cabinet (ligne 115).
- Adresse du client sur les factures reçues (X9.x, N9.x) : établissement destinataire (4 place de la Croix-de-Chavaux) au lieu du siège (112 rue Oberkampf) : à trancher.
- Bandes des lots I (chemin « maquette/demo/fictif/m01.js »), « Version 2027.1, datée du 04/01/2027 » (N11.1) : laissés.
- m01.js l. 303 (comptes du propriétaire créés le lendemain de la validation) : douteux du plan I, laissé.
- Plan I : chiffres de chaque jour (E6.7, F6.12, F6.15), première vente de Paris et de Vincennes, numéros sur quatre chiffres d’autres natures (CAS, CMP, INV, ER, RB, DV, T-), listes de charges partielles : non repris.
- Plan Q : 0633 en deux tenues (états gardés), 143 écritures de Lebrun : non repris.


## Pages par lot

314 pages, 9 lots ; façons : cabinet 110, claude 102, copie 42, part 60.

### Lot R1 (35 pages)

| Page | Compte | Façon | Changements |
|---|---|---|---|
| `images-module-13/N13.4-comptabilite-assistant-brouillard.html` | Sarah V. Membre du cabinet | cabinet | R07, R30 |
| `images-module-14/R14.1-role-assistante.html` | Sarah V. Membre du cabinet | cabinet | R01 |
| `images-module-15/N15.2-nouvelle-demande.html` | Claire D. Propriétaire du cabinet | cabinet | R06 |
| `images-module-15/N15.2-nouvelle-demande-plusieurs-pieces.html` | Claire D. Propriétaire du cabinet | cabinet | R06 |
| `images-module-15/N15.2-nouvelle-demande-refus.html` | Claire D. Propriétaire du cabinet | cabinet | R06 |
| `images-module-15/N15.3-repondre.html` | J. Morel Propriétaire · SAS Atelier Morel | claude | R06 |
| `images-module-15/N15.3-repondre-controle.html` | J. Morel Propriétaire · SAS Atelier Morel | claude | R06 |
| `images-module-15/N15.3-repondre-envoyee.html` | J. Morel Propriétaire · SAS Atelier Morel | claude | R06 |
| `images-module-15/N15.3-repondre-fichiers.html` | J. Morel Propriétaire · SAS Atelier Morel | claude | R06 |
| `images-module-15/N15.3-repondre-photos.html` | J. Morel Propriétaire · SAS Atelier Morel | claude | R06 |
| `images-module-15/N15.3-repondre-refus-fichiers.html` | J. Morel Propriétaire · SAS Atelier Morel | claude | R06 |
| `images-module-15/R15.1-annuler-une-demande.html` | Claire D. Propriétaire du cabinet | cabinet | R06 |
| `images-module-15/R15.1-echanges-du-dossier.html` | Claire D. Propriétaire du cabinet | cabinet | R06 |
| `images-module-15/R15.1-echanges-gestionnaire-de-paie.html` | Sarah V. Membre du cabinet | cabinet | R06 |
| `images-module-15/R15.1-echanges-sans-paie.html` | Paul R. Membre du cabinet | cabinet | R06 |
| `images-module-15/R15.1-joindre-des-fichiers.html` | Claire D. Propriétaire du cabinet | cabinet | R06 |
| `images-module-15/R15.1-nouveau-fil.html` | Claire D. Propriétaire du cabinet | cabinet | R06 |
| `images-module-15/R15.1-passer-en-paie.html` | Claire D. Propriétaire du cabinet | cabinet | R06 |
| `images-module-15/R15.1-redemander.html` | Claire D. Propriétaire du cabinet | cabinet | R06 |
| `images-module-16/F16.16-comptabilite-assistant.html` | Sarah V. Membre du cabinet | cabinet | R07, R30 |
| `images-module-16/N16.2-saisie-ecriture-desequilibree.html` | Inès B. Membre du cabinet | cabinet | R02, R30, R31 |
| `images-module-16/N16.2-saisie-ecriture-mois-fige.html` | Inès B. Membre du cabinet | cabinet | R02, R30, R31 |
| `images-module-16/N16.2-saisie-ecriture-prete.html` | Inès B. Membre du cabinet | cabinet | R02, R30, R31 |
| `images-module-16/N16.2-saisie-ecriture-sans-piece.html` | Inès B. Membre du cabinet | cabinet | R02, R30, R31 |
| `images-module-16/N16.6-fiche-ecriture-validee.html` | Inès B. Membre du cabinet | cabinet | R03 |
| `images-module-16/R16.2-fiche-chef-de-mission.html` | Paul R. Membre du cabinet | cabinet | R04, R0A |
| `images-module-26b/F26.22-R16.2-fiche-chef-de-mission.html` | Paul R. Membre du cabinet | copie | R04, R0A |
| `images-module-16/R16.2-fiche-collaboratrice.html` | Inès B. Membre du cabinet | cabinet | R0A |
| `images-module-16/R16.3-pieces-assistante.html` | Sarah V. Membre du cabinet | cabinet | R09 |
| `images-module-16/R16.3-pieces-tenue-par-mon-cabinet.html` | Inès B. Membre du cabinet | cabinet | R09 |
| `images-module-16/R16.5-ecritures-brouillards.html` | Paul R. Membre du cabinet | cabinet | R07, R30 |
| `images-module-16/R16.6-comptes-fournisseurs.html` | Inès B. Membre du cabinet | cabinet | R08 |
| `images-module-17/F17.12-F16.16-comptabilite-assistant.html` | Sarah V. Membre du cabinet | cabinet | R07, R30 |
| `images-module-17/F17.12-N13.4-comptabilite-assistant-brouillard.html` | Sarah V. Membre du cabinet | cabinet | R07, R30 |
| `images-module-17/F17.2-F17.3-F17.4-081-tva-du-mois.html` | J. Morel Propriétaire · SAS Atelier Morel | claude | R05 |

### Lot R2 (34 pages)

| Page | Compte | Façon | Changements |
|---|---|---|---|
| `images-module-17/F17.22-E15.1-088-vue-d-ensemble.html` | J. Morel Propriétaire · SAS Atelier Morel | claude | R06 |
| `images-module-17/N17.8-accord-sur-la-ca3-compte-et-montant.html` | J. Morel Propriétaire · SAS Atelier Morel | claude | R05 |
| `images-module-17/N17.8-accord-sur-la-ca3-paiement-partiel.html` | J. Morel Propriétaire · SAS Atelier Morel | claude | R05 |
| `images-module-17/N17.8-accord-sur-la-ca3-sans-compte.html` | J. Morel Propriétaire · SAS Atelier Morel | claude | R05 |
| `images-module-17/N17.8-accord-sur-une-rectificative-a-la-baisse.html` | J. Morel Propriétaire · SAS Atelier Morel | claude | R05 |
| `images-module-17/R17.1-tva-a-preparer.html` | Paul R. Membre du cabinet | cabinet | R05 |
| `images-module-17/R17.1-tva-accord-donne.html` | Paul R. Membre du cabinet | cabinet | R05 |
| `images-module-17/R17.1-tva-collaboratrice-prepare-sans-valider.html` | Inès B. Membre du cabinet | cabinet | R05 |
| `images-module-17/R17.1-tva-dossier-non-lie.html` | Claire D. Propriétaire du cabinet | cabinet | R05 |
| `images-module-17/R17.1-tva-envoyee-pour-accord.html` | Paul R. Membre du cabinet | cabinet | R05 |
| `images-module-17/R17.1-tva-lettre-de-mission-non-signee.html` | Paul R. Membre du cabinet | cabinet | R05 |
| `images-module-17/R17.1-tva-noter-le-depot.html` | Claire D. Propriétaire du cabinet | cabinet | R05 |
| `images-module-17/R17.1-tva-preparee.html` | Paul R. Membre du cabinet | cabinet | R05 |
| `images-module-26b/F14.11a-R17.1-tva-preparee.html` | Paul R. Membre du cabinet | copie | R05 |
| `images-module-17/R17.1-tva-rejetee.html` | Paul R. Membre du cabinet | cabinet | R05 |
| `images-module-17/R17.1-tva-rejetee-apres-l-echeance.html` | Paul R. Membre du cabinet | cabinet | R05 |
| `images-module-17/R17.1-tva-remplace-un-depot.html` | Paul R. Membre du cabinet | cabinet | R05 |
| `images-module-17/R17.1-tva-sans-chef-de-mission.html` | Claire D. Propriétaire du cabinet | cabinet | R05 |
| `images-module-17/R17.1-tva-sans-signataire.html` | Paul R. Membre du cabinet | cabinet | R05, R26 |
| `images-module-17/R17.1-tva-teletransmise.html` | Paul R. Membre du cabinet | cabinet | R05 |
| `images-module-18/F18.2-R16.2-fiche-chef-de-mission.html` | Paul R. Membre du cabinet | cabinet | R04, R0A |
| `images-module-18/F18.2-R16.2-fiche-collaboratrice.html` | Inès B. Membre du cabinet | cabinet | R0A |
| `images-module-18/F18.9-E15.7-075-mon-cabinet.html` | J. Morel Propriétaire · SAS Atelier Morel | claude | R06 |
| `images-module-18/F18.9-F17.22-E15.1-088-vue-d-ensemble.html` | J. Morel Propriétaire · SAS Atelier Morel | claude | R06 |
| `images-module-18/N18.8-saisie-ecriture-de-paie.html` | Sarah V. Membre du cabinet | cabinet | R02, R30, R31 |
| `images-module-1d/images-module-15-E15.1-088-vue-d-ensemble.html` | J. Morel Propriétaire · SAS Atelier Morel | part | R06 |
| `images-module-1d/images-module-15-E15.2-089-a-faire.html` | J. Morel Propriétaire · SAS Atelier Morel | part | R06 |
| `images-module-1d/images-module-15-E15.7-075-mon-cabinet.html` | J. Morel Propriétaire · SAS Atelier Morel | part | R06 |
| `images-module-1d/images-module-17-E17.1-tva-de-la-societe-en-attente-de-votre-accord.html` | J. Morel Propriétaire · SAS Atelier Morel | part | R05 |
| `images-module-1d/images-module-17-E17.1-tva-de-la-societe-rejetee.html` | J. Morel Propriétaire · SAS Atelier Morel | part | R05 |
| `images-module-20/F20.1-N15.3-repondre-refus-fichiers-trop-lourd.html` | J. Morel Propriétaire · SAS Atelier Morel | claude | R06 |
| `images-module-20/F20.1-R15.1-joindre-des-fichiers-trop-lourd.html` | Claire D. Propriétaire du cabinet | cabinet | R06 |
| `images-module-26/F26.2-fiche-chef-de-mission-atelier-morel.html` | Paul R. Membre du cabinet | cabinet | R04, R0A |
| `images-module-26b/F14.11a-F26.2-fiche-chef-de-mission-atelier-morel.html` | Paul R. Membre du cabinet | copie | R04, R0A |

### Lot R3 (35 pages)

| Page | Compte | Façon | Changements |
|---|---|---|---|
| `images-module-26/F26.2-fiche-collaboratrice-troc-multimedia.html` | Inès B. Membre du cabinet | cabinet | R0A |
| `images-module-26b/F26.22-F26.2-fiche-collaboratrice-troc-multimedia.html` | Inès B. Membre du cabinet | copie | R0A |
| `images-module-26b/F18.19-saisie-ecriture-de-paie.html` | Sarah V. Membre du cabinet | cabinet | R02, R30, R31 |
| `images-module-04/F4.12-charges-aide-du-fournisseur.html` | S. Haddad Propriétaire · SAS Mobile Express | claude | R13 |
| `images-module-09-exemples/X9.0-factures-recues-exemples.html` | S. Haddad Propriétaire · SAS Mobile Express | claude | R15 |
| `images-module-1d/images-module-09-exemples-X9.0-factures-recues-exemples.html` | S. Haddad Propriétaire · SAS Mobile Express | copie | R15 |
| `images-module-09-exemples/X9.4-charge-honoraires.html` | S. Haddad Propriétaire · SAS Mobile Express | claude | R15, R17 |
| `images-module-09-exemples/X9.4-facture-recue-honoraires.html` | S. Haddad Propriétaire · SAS Mobile Express | claude | R15, R17 |
| `images-module-1d/images-module-09-exemples-X9.4-facture-recue-honoraires.html` | S. Haddad Propriétaire · SAS Mobile Express | copie | R15, R17 |
| `images-module-10/C10.2-ajouter-une-charge-saint-martin-ht-et-taxe-de-la-piece.html` | S. Haddad Propriétaire · SAS Mobile Express | claude | R13 |
| `images-module-10/F10.13-ajouter-une-charge-autoliquidation.html` | S. Haddad Propriétaire · SAS Mobile Express | claude | R13 |
| `images-module-10/F10.5-charges-sans-les-remboursements.html` | S. Haddad Propriétaire · SAS Mobile Express | claude | R13 |
| `images-module-10/F10.8-ajouter-une-charge-taux.html` | S. Haddad Propriétaire · SAS Mobile Express | claude | R13 |
| `images-module-10/F10.9-ajouter-une-charge-nature-de-la-ligne.html` | S. Haddad Propriétaire · SAS Mobile Express | claude | R13 |
| `images-module-10/N10.3-prorata-definitif-a-confirmer.html` | S. Haddad Propriétaire · SAS Mobile Express | claude | R13 |
| `images-module-10/N10.3-prorata-regularisation-en-baisse.html` | S. Haddad Propriétaire · SAS Mobile Express | claude | R13 |
| `images-module-14/F14.10-tva-du-mois-votre-tableau-de-bord.html` | Jean P. Expert-comptable · Cabinet Voisin | claude | R14 |
| `images-module-1d/images-module-14-F14.10-tva-du-mois-votre-tableau-de-bord.html` | Jean P. Expert-comptable · Cabinet Voisin | copie | R14 |
| `images-module-14/F14.9-types-de-charge-montres-au-comptable.html` | Jean P. Expert-comptable · Cabinet Voisin | claude | R14 |
| `images-module-1d/images-module-14-F14.9-types-de-charge-montres-au-comptable.html` | Jean P. Expert-comptable · Cabinet Voisin | copie | R14 |
| `images-module-17/F17.10-F17.22-097-mission-et-honoraires-equipe.html` | J. Morel Propriétaire · SAS Atelier Morel | claude | R10 |
| `images-module-17/F17.12-F17.13-097-mission-et-honoraires-factures.html` | J. Morel Propriétaire · SAS Atelier Morel | claude | R12 |
| `images-module-17/N17.5-honoraires-a-facturer-liste.html` | Claire D. Propriétaire du cabinet | cabinet | R16 |
| `images-module-1d/images-module-17-N17.5-honoraires-a-facturer-liste.html` | Claire D. Propriétaire du cabinet | copie | R16 |
| `images-module-17/N17.5-honoraires-emettre-une-facture.html` | Claire D. Propriétaire du cabinet | cabinet | R16 |
| `images-module-1d/images-module-17-N17.5-honoraires-emettre-une-facture.html` | Claire D. Propriétaire du cabinet | copie | R16 |
| `images-module-17/N17.5-honoraires-lecture-sans-droit-de-vendre.html` | Paul R. Membre du cabinet | cabinet | R16 |
| `images-module-1d/images-module-17-N17.5-honoraires-lecture-sans-droit-de-vendre.html` | Paul R. Membre du cabinet | copie | R16 |
| `images-module-17/N17.5-honoraires-mettre-de-cote.html` | Claire D. Propriétaire du cabinet | cabinet | R16 |
| `images-module-17/N17.7-lettre-de-mission-lecture-par-un-administrateur.html` | A. Roux Administrateur · SAS Atelier Morel | claude | R10 |
| `images-module-1c/images-module-17-N17.7-lettre-de-mission-lecture-par-un-administrateur.html` | A. Roux Administrateur · SAS Atelier Morel | copie | R10 |
| `images-module-1d/images-module-17-N17.7-lettre-de-mission-lecture-par-un-administrateur.html` | A. Roux Administrateur · SAS Atelier Morel | copie | R10 |
| `images-module-17/N17.7-lettre-de-mission-signature-du-client.html` | J. Morel Propriétaire · SAS Atelier Morel | claude | R10 |
| `images-module-17/R17.4-mission-chef-de-mission.html` | Paul R. Membre du cabinet | cabinet | R11 |
| `images-module-17/R17.4-mission-signataire-lettre-a-signer.html` | Claire D. Propriétaire du cabinet | cabinet | R11 |

### Lot R4 (35 pages)

| Page | Compte | Façon | Changements |
|---|---|---|---|
| `images-module-1d/images-module-04-E4.12-charges-fournisseur-de-la-societe.html` | S. Haddad Propriétaire · SAS Mobile Express | part | R13 |
| `images-module-1d/images-module-05-E5.13-achats-et-depenses-factures-d-achat.html` | S. Haddad Propriétaire · SAS Mobile Express | part | R13, T04 |
| `images-module-1d/images-module-09-E9.7-achats-et-depenses-origine.html` | S. Haddad Propriétaire · SAS Mobile Express | part | R13, T04 |
| `images-module-1d/images-module-10-E10.1-ajouter-une-charge-article-283.html` | S. Haddad Propriétaire · SAS Mobile Express | part | R13 |
| `images-module-1d/images-module-10-E10.1-ajouter-une-charge-bien-union.html` | S. Haddad Propriétaire · SAS Mobile Express | part | R13 |
| `images-module-1d/images-module-10-E10.1-ajouter-une-charge-cadeau.html` | S. Haddad Propriétaire · SAS Mobile Express | part | R13 |
| `images-module-1d/images-module-10-E10.1-ajouter-une-charge-carburant.html` | S. Haddad Propriétaire · SAS Mobile Express | part | R13 |
| `images-module-1d/images-module-10-E10.1-ajouter-une-charge-debits-et-immobilisation.html` | S. Haddad Propriétaire · SAS Mobile Express | part | R13 |
| `images-module-1d/images-module-10-E10.1-ajouter-une-charge-hotel-en-deplacement.html` | S. Haddad Propriétaire · SAS Mobile Express | part | R13 |
| `images-module-1d/images-module-10-E10.1-ajouter-une-charge-ligne-mixte.html` | S. Haddad Propriétaire · SAS Mobile Express | part | R13 |
| `images-module-1d/images-module-10-E10.1-ajouter-une-charge-saint-martin.html` | S. Haddad Propriétaire · SAS Mobile Express | part | R13 |
| `images-module-1d/images-module-10-E10.1-ajouter-une-charge-service-hors-de-france.html` | S. Haddad Propriétaire · SAS Mobile Express | part | R13 |
| `images-module-1d/images-module-10-E10.1-ajouter-une-charge-sous-traitance.html` | S. Haddad Propriétaire · SAS Mobile Express | part | R13 |
| `images-module-1d/images-module-10-E10.1-charges-avoir-fournisseur.html` | S. Haddad Propriétaire · SAS Mobile Express | part | R13 |
| `images-module-1d/images-module-10-E10.1-charges-entete-et-tva-du-mois.html` | S. Haddad Propriétaire · SAS Mobile Express | part | R13 |
| `images-module-1d/images-module-10-E10.1-charges-franchise-ou-forfait-agricole.html` | S. Haddad Propriétaire · SAS Mobile Express | part | R13 |
| `images-module-1d/images-module-10-E10.1-charges-menu-reprendre-et-avoir.html` | S. Haddad Propriétaire · SAS Mobile Express | part | R13 |
| `images-module-1d/images-module-10-E10.1-charges-societe-mixte-sans-prorata.html` | S. Haddad Propriétaire · SAS Mobile Express | part | R13 |
| `images-module-1d/images-module-10-E10.1-charges-societe-suspendue.html` | S. Haddad Propriétaire · SAS Mobile Express | part | R13 |
| `images-module-1d/images-module-10-E10.1-charges-tva-du-mois-remboursement-demande.html` | S. Haddad Propriétaire · SAS Mobile Express | part | R13 |
| `images-module-1d/images-module-14-E14.1-charges-expert-comptable.html` | Jean P. Expert-comptable · Cabinet Voisin | part | R14 |
| `images-module-1d/images-module-17-E17.2-mission-et-honoraires-lettre-signee-par-les-deux-cotes.html` | J. Morel Propriétaire · SAS Atelier Morel | part | R10 |
| `images-module-1d/images-module-17-E17.2-mission-et-honoraires-mandat-temps-passe-et-ordre.html` | J. Morel Propriétaire · SAS Atelier Morel | part | R10 |
| `images-module-20/F20.2-E10.1-ajouter-une-charge-carburant-pieces.html` | S. Haddad Propriétaire · SAS Mobile Express | claude | R13 |
| `images-module-20/F20.2-E4.12-charges-fournisseur-de-la-societe-pieces.html` | S. Haddad Propriétaire · SAS Mobile Express | claude | R13 |
| `images-module-20b/F20b.1-C10.2-ajouter-une-charge-saint-martin-ht-et-taxe-de-la-piece-pieces.html` | S. Haddad Propriétaire · SAS Mobile Express | claude | R13 |
| `images-module-20b/F20b.1-E10.1-ajouter-une-charge-article-283-pieces.html` | S. Haddad Propriétaire · SAS Mobile Express | claude | R13 |
| `images-module-20b/F20b.1-E10.1-ajouter-une-charge-bien-union-pieces.html` | S. Haddad Propriétaire · SAS Mobile Express | claude | R13 |
| `images-module-20b/F20b.1-E10.1-ajouter-une-charge-cadeau-pieces.html` | S. Haddad Propriétaire · SAS Mobile Express | claude | R13 |
| `images-module-20b/F20b.1-E10.1-ajouter-une-charge-debits-et-immobilisation-pieces.html` | S. Haddad Propriétaire · SAS Mobile Express | claude | R13 |
| `images-module-20b/F20b.1-E10.1-ajouter-une-charge-hotel-en-deplacement-pieces.html` | S. Haddad Propriétaire · SAS Mobile Express | claude | R13 |
| `images-module-20b/F20b.1-E10.1-ajouter-une-charge-ligne-mixte-pieces.html` | S. Haddad Propriétaire · SAS Mobile Express | claude | R13 |
| `images-module-20b/F20b.1-E10.1-ajouter-une-charge-saint-martin-pieces.html` | S. Haddad Propriétaire · SAS Mobile Express | claude | R13 |
| `images-module-20b/F20b.1-E10.1-ajouter-une-charge-service-hors-de-france-pieces.html` | S. Haddad Propriétaire · SAS Mobile Express | claude | R13 |
| `images-module-20b/F20b.1-E10.1-ajouter-une-charge-sous-traitance-pieces.html` | S. Haddad Propriétaire · SAS Mobile Express | claude | R13 |

### Lot R5 (35 pages)

| Page | Compte | Façon | Changements |
|---|---|---|---|
| `images-module-20b/F20b.1-F10.13-ajouter-une-charge-autoliquidation-pieces.html` | S. Haddad Propriétaire · SAS Mobile Express | claude | R13 |
| `images-module-20b/F20b.1-F10.8-ajouter-une-charge-taux-pieces.html` | S. Haddad Propriétaire · SAS Mobile Express | claude | R13 |
| `images-module-20b/F20b.1-F10.9-ajouter-une-charge-nature-de-la-ligne-pieces.html` | S. Haddad Propriétaire · SAS Mobile Express | claude | R13 |
| `images-module-20b/F20b.1-F4.12-charges-aide-du-fournisseur-pieces.html` | S. Haddad Propriétaire · SAS Mobile Express | claude | R13 |
| `images-module-18/R18.1-onglets-dossier-sans-signataire.html` | Marc L. Membre du cabinet | cabinet | R20, R26 |
| `images-module-18/R18.1-onglets-lettre-de-mission-sans-conseil.html` | Paul R. Membre du cabinet | cabinet | R20, R26 |
| `images-module-18/R18.3-juridique-delai-passe.html` | Marc L. Membre du cabinet | cabinet | R20, R26 |
| `images-module-03/E3.11-dossier-fiche-fiscalite-reglages-de-la-societe.html` | Claire D. Propriétaire du cabinet | cabinet | R21, R22 |
| `images-module-03/F3.15-dossier-fiche-echeance-vers-le.html` | Claire D. Propriétaire du cabinet | cabinet | R21, R22 |
| `images-module-13/N13.4-comptabilite-sans-signataire.html` | Paul R. Membre du cabinet | cabinet | R26 |
| `images-module-13/R13.1-accueil-proprietaire.html` | Claire D. Propriétaire du cabinet | cabinet | R23, R2B |
| `images-module-1d/images-module-13-R13.1-accueil-proprietaire.html` | Claire D. Propriétaire du cabinet | copie | R23, R2B |
| `images-module-26b/F26.22-R13.1-accueil-proprietaire.html` | Claire D. Propriétaire du cabinet | copie | R23, R2B |
| `images-module-13/R13.2-accueil-assistante-paie.html` | Sarah V. Membre du cabinet | cabinet | R23 |
| `images-module-13/R13.2-accueil-chef-de-mission.html` | Paul R. Membre du cabinet | cabinet | R23, R2B |
| `images-module-26b/F26.22-R13.2-accueil-chef-de-mission.html` | Paul R. Membre du cabinet | copie | R23, R2B |
| `images-module-13/R13.3-dossiers-membre.html` | Inès B. Membre du cabinet | cabinet | R23, R2B |
| `images-module-26b/F26.22-R13.3-dossiers-membre.html` | Inès B. Membre du cabinet | copie | R23, R2B |
| `images-module-13/R13.3-dossiers-proprietaire.html` | Claire D. Propriétaire du cabinet | cabinet | R23, R2B |
| `images-module-26b/F26.22-R13.3-dossiers-proprietaire.html` | Claire D. Propriétaire du cabinet | copie | R23, R2B |
| `images-module-13/R13.3-nouveau-dossier.html` | Claire D. Propriétaire du cabinet | cabinet | R23, R2B |
| `images-module-1d/images-module-13-R13.3-nouveau-dossier.html` | Claire D. Propriétaire du cabinet | copie | R23, R2B |
| `images-module-14/R14.1-cabinet-non-verifie.html` | Claire D. Propriétaire du cabinet | cabinet | R26 |
| `images-module-14/R14.1-export.html` | Paul R. Membre du cabinet | cabinet | R26 |
| `images-module-14/R14.1-journal-ventes.html` | Paul R. Membre du cabinet | cabinet | R26 |
| `images-module-14/R14.1-societe-suspendue.html` | Paul R. Membre du cabinet | cabinet | R26 |
| `images-module-14/R14.1-zip-du-mois.html` | Paul R. Membre du cabinet | cabinet | R26 |
| `images-module-14/R14.2-charges-sans-signataire.html` | Paul R. Membre du cabinet | cabinet | R26 |
| `images-module-15/R15.1-echanges-proprietaire-en-lecture.html` | Claire D. Propriétaire du cabinet | cabinet | R26 |
| `images-module-16/F16.16-comptabilite-sans-signataire.html` | Paul R. Membre du cabinet | cabinet | R26 |
| `images-module-16/R16.1-synthese-sans-signataire.html` | Paul R. Membre du cabinet | cabinet | R24, R26 |
| `images-module-16/R16.1-synthese-societe-suspendue.html` | Claire D. Propriétaire du cabinet | cabinet | R25 |
| `images-module-16/R16.3-pieces-sans-signataire.html` | Paul R. Membre du cabinet | cabinet | R26, R27 |
| `images-module-17/F17.12-F16.16-comptabilite-sans-signataire.html` | Paul R. Membre du cabinet | cabinet | R26 |
| `images-module-17/F17.12-N13.4-comptabilite-sans-signataire.html` | Paul R. Membre du cabinet | cabinet | R26 |

### Lot R6 (35 pages)

| Page | Compte | Façon | Changements |
|---|---|---|---|
| `images-module-17/N17.1-cloture-sans-signataire.html` | Paul R. Membre du cabinet | cabinet | R26 |
| `images-module-18/F18.2-R13.1-accueil-proprietaire.html` | Claire D. Propriétaire du cabinet | cabinet | R23, R2B |
| `images-module-1d/images-module-18-F18.2-R13.1-accueil-proprietaire.html` | Claire D. Propriétaire du cabinet | copie | R23, R2B |
| `images-module-18/F18.2-R13.2-accueil-assistante-paie.html` | Sarah V. Membre du cabinet | cabinet | R23 |
| `images-module-18/F18.2-R13.2-accueil-chef-de-mission.html` | Paul R. Membre du cabinet | cabinet | R23, R2B |
| `images-module-1d/images-module-26b-F26.22-R13.1-accueil-proprietaire.html` | Claire D. Propriétaire du cabinet | copie | R23, R2B |
| `images-module-21/R21.1-menu-du-cabinet-donnees-personnelles.html` | Claire D. Propriétaire du cabinet | cabinet | R23, R2B |
| `images-module-1d/images-module-21-R21.1-menu-du-cabinet-donnees-personnelles.html` | Claire D. Propriétaire du cabinet | copie | R23, R2B |
| `images-module-22/R22.1-menu-du-cabinet-api-et-webhooks.html` | Claire D. Propriétaire du cabinet | cabinet | R23, R2B |
| `images-module-1d/images-module-22-R22.1-menu-du-cabinet-api-et-webhooks.html` | Claire D. Propriétaire du cabinet | copie | R23, R2B |
| `images-module-24/R24.1-dossiers-invitations-envoyees-qui-paie.html` | Claire D. Propriétaire du cabinet | cabinet | R23, R2B |
| `images-module-24/R24.2-accueil-du-cabinet-espace-du-cabinet.html` | Claire D. Propriétaire du cabinet | cabinet | R23, R2B |
| `images-module-1d/images-module-24-R24.2-accueil-du-cabinet-espace-du-cabinet.html` | Claire D. Propriétaire du cabinet | copie | R23, R2B |
| `images-module-24/R24.2-accueil-du-cabinet-menu-et-a-faire.html` | Claire D. Propriétaire du cabinet | cabinet | R23, R2B |
| `images-module-1d/images-module-24-R24.2-accueil-du-cabinet-menu-et-a-faire.html` | Claire D. Propriétaire du cabinet | copie | R23, R2B |
| `images-module-25/R25.2-menu-du-cabinet-assistance-de-piliqi.html` | Claire D. Propriétaire du cabinet | cabinet | R23, R2B |
| `images-module-1d/images-module-25-R25.2-menu-du-cabinet-assistance-de-piliqi.html` | Claire D. Propriétaire du cabinet | copie | R23, R2B |
| `images-module-26/F26.2-dossier-fiche-echeance-maison-ferrand.html` | Claire D. Propriétaire du cabinet | cabinet | R21, R22 |
| `images-module-26/F26.2-dossier-fiche-fiscalite-maison-ferrand.html` | Claire D. Propriétaire du cabinet | cabinet | R21, R22 |
| `images-module-26/N26.2-maintenance-bandeau-cabinet.html` | Claire D. Propriétaire du cabinet | cabinet | R23, R2B |
| `images-module-1d/images-module-26-N26.2-maintenance-bandeau-cabinet.html` | Claire D. Propriétaire du cabinet | copie | R23, R2B |
| `images-module-26/N26.3-trop-de-demandes-cabinet.html` | Claire D. Propriétaire du cabinet | cabinet | R23, R2B |
| `images-module-1d/images-module-26-N26.3-trop-de-demandes-cabinet.html` | Claire D. Propriétaire du cabinet | copie | R23, R2B |
| `images-module-26/N26.4-connexion-cabinet-perdue.html` | Claire D. Propriétaire du cabinet | cabinet | R23, R2B |
| `images-module-1d/images-module-26-N26.4-connexion-cabinet-perdue.html` | Claire D. Propriétaire du cabinet | copie | R23, R2B |
| `images-module-26/R26.1-menu-du-compte-du-cabinet-informations-legales.html` | Claire D. Propriétaire du cabinet | cabinet | R23, R2B |
| `images-module-1d/images-module-26-R26.1-menu-du-compte-du-cabinet-informations-legales.html` | Claire D. Propriétaire du cabinet | copie | R23, R2B |
| `images-module-26/R26.1-menu-du-compte-du-cabinet-ouvert.html` | Claire D. Propriétaire du cabinet | cabinet | R23, R2B |
| `images-module-1d/images-module-26-R26.1-menu-du-compte-du-cabinet-ouvert.html` | Claire D. Propriétaire du cabinet | copie | R23, R2B |
| `images-module-26/R26.2-carte-de-notification-cabinet-ouverture-de-session.html` | Claire D. Propriétaire du cabinet | cabinet | R23, R2B |
| `images-module-1d/images-module-26-R26.2-carte-de-notification-cabinet-ouverture-de-session.html` | Claire D. Propriétaire du cabinet | copie | R23, R2B |
| `images-module-26/R26.2-carte-de-notification-cabinet-trois-cartes.html` | Claire D. Propriétaire du cabinet | cabinet | R23, R2B |
| `images-module-1d/images-module-26-R26.2-carte-de-notification-cabinet-trois-cartes.html` | Claire D. Propriétaire du cabinet | copie | R23, R2B |
| `images-module-26/R26.2-carte-de-notification-cabinet-une-carte.html` | Claire D. Propriétaire du cabinet | cabinet | R23, R2B |
| `images-module-1d/images-module-26-R26.2-carte-de-notification-cabinet-une-carte.html` | Claire D. Propriétaire du cabinet | copie | R23, R2B |

### Lot R7 (35 pages)

| Page | Compte | Façon | Changements |
|---|---|---|---|
| `images-module-16/N16.3-balance-agee-et-relance.html` | Inès B. Membre du cabinet | cabinet | R30 |
| `images-module-16/N16.3-lettrage-partiel.html` | Inès B. Membre du cabinet | cabinet | R30 |
| `images-module-16/N16.3-lettrage-total.html` | Inès B. Membre du cabinet | cabinet | R30 |
| `images-module-16/R16.4-banque-tenue-par-mon-cabinet.html` | Inès B. Membre du cabinet | cabinet | R30 |
| `images-module-16/R16.6-comptes-clients.html` | Inès B. Membre du cabinet | cabinet | R30 |
| `images-module-17/R17.2-controles.html` | Paul R. Membre du cabinet | cabinet | R30 |
| `images-module-17/R17.2-controles-assistante-lecture.html` | Sarah V. Membre du cabinet | cabinet | R30 |
| `images-module-17/R17.2-controles-collaboratrice-comptable.html` | Inès B. Membre du cabinet | cabinet | R30 |
| `images-module-1d/images-module-16-E16.1-comptabilite-fec-remis.html` | J. Morel Propriétaire · SAS Atelier Morel | part | R30, R32 |
| `images-module-1d/images-module-16-E16.1-comptabilite-fin-du-lien.html` | J. Morel Propriétaire · SAS Atelier Morel | part | R30, R32 |
| `images-module-1d/images-module-16-E16.1-comptabilite-tenue-par-mon-cabinet.html` | J. Morel Propriétaire · SAS Atelier Morel | part | R30, R32 |
| `images-module-23/R23.2-banque-versement-du-prestataire-a-affecter.html` | Inès B. Membre du cabinet | cabinet | R30 |
| `images-module-04/F4.7-client-modifier-selon-l-autorisation.html` | R. Diallo Vendeur · établissement Montreuil · Croix-de-Chavaux | claude | S01 |
| `images-module-04/N4.4-tgca-annuler-un-engagement.html` | H. Perrin Responsable de l’établissement Marigot · Rue de la République | claude | S01 |
| `images-module-1d/images-module-04-N4.4-tgca-annuler-un-engagement.html` | H. Perrin Responsable de l’établissement Marigot · Rue de la République | copie | S01 |
| `images-module-04/N4.4-tgca-et-engagement-stock.html` | H. Perrin Responsable de l’établissement Marigot · Rue de la République | claude | S01 |
| `images-module-1d/images-module-04-N4.4-tgca-et-engagement-stock.html` | H. Perrin Responsable de l’établissement Marigot · Rue de la République | copie | S01 |
| `images-module-04/N4.4-tgca-sans-numero.html` | H. Perrin Responsable de l’établissement Marigot · Rue de la République | claude | S01 |
| `images-module-1d/images-module-04-N4.4-tgca-sans-numero.html` | H. Perrin Responsable de l’établissement Marigot · Rue de la République | copie | S01 |
| `images-module-06/N6.1-transformer-en-facture-deja-transformee.html` | H. Perrin Responsable de l’établissement Montreuil · Croix-de-Chavaux | claude | S28 |
| `images-module-06/N6.2-retrouver-un-ticket-transforme.html` | H. Perrin Responsable de l’établissement Montreuil · Croix-de-Chavaux | claude | S28 |
| `images-module-06/N6.8-acompte-depasse-le-devis.html` | H. Perrin Responsable de l’établissement Montreuil · Croix-de-Chavaux | claude | S04 |
| `images-module-06/N6.8-acompte-devis-expire.html` | H. Perrin Responsable de l’établissement Montreuil · Croix-de-Chavaux | claude | S04 |
| `images-module-06/N6.8-acompte-particulier.html` | H. Perrin Responsable de l’établissement Montreuil · Croix-de-Chavaux | claude | S04 |
| `images-module-06/N6.8-acompte-professionnel.html` | H. Perrin Responsable de l’établissement Montreuil · Croix-de-Chavaux | claude | S06 |
| `images-module-06/N6.8-acompte-refus-especes.html` | H. Perrin Responsable de l’établissement Montreuil · Croix-de-Chavaux | claude | S04 |
| `images-module-07/F7.4-devis-noter-l-acceptation-hors-etablissement.html` | H. Perrin Responsable de l’établissement Montreuil · Croix-de-Chavaux | claude | S02 |
| `images-module-07/F7.7-fiche-facture-nature-de-l-operation.html` | H. Perrin Responsable de l’établissement Montreuil · Croix-de-Chavaux | claude | S14 |
| `images-module-07/F7.8-devis-tuile-a-relancer.html` | H. Perrin Responsable de l’établissement Montreuil · Croix-de-Chavaux | claude | S01 |
| `images-module-07/N7.1-lien-devis-accepte.html` |  | claude | S26 |
| `images-module-07/N7.1-lien-devis-email-en-echec.html` |  | claude | S26 |
| `images-module-07/N7.1-lien-devis-professionnel.html` |  | claude | S05 |
| `images-module-07/N7.1-retractation-delai-passe.html` |  | claude | S26 |
| `images-module-07/N7.1-retractation-en-ligne.html` |  | claude | S26 |
| `images-module-07/N7.1-retractation-societe-suspendue.html` |  | claude | S26 |

### Lot R8 (35 pages)

| Page | Compte | Façon | Changements |
|---|---|---|---|
| `images-module-07/N7.2-envois.html` | H. Perrin Responsable de l’établissement Montreuil · Croix-de-Chavaux | claude | S01, S19, S31 |
| `images-module-07/N7.2-envois-en-echec.html` | H. Perrin Responsable de l’établissement Montreuil · Croix-de-Chavaux | claude | S31 |
| `images-module-07/N7.2-envois-lecture-seule.html` | H. Perrin Responsable de l’établissement Montreuil · Croix-de-Chavaux | claude | S01, S19, S31 |
| `images-module-07/N7.2-envois-plafond-atteint.html` | H. Perrin Responsable de l’établissement Montreuil · Croix-de-Chavaux | claude | S01, S17b |
| `images-module-07/N7.3-modele-confirmation-d-acceptation.html` | H. Perrin Responsable de l’établissement Montreuil · Croix-de-Chavaux | claude | S01, S31, S26 |
| `images-module-07/N7.3-modele-envoi-d-un-avoir.html` | H. Perrin Responsable de l’établissement Montreuil · Croix-de-Chavaux | claude | S01, S31 |
| `images-module-07/N7.3-modele-relance-cheque-rejete.html` | H. Perrin Responsable de l’établissement Montreuil · Croix-de-Chavaux | claude | S32 |
| `images-module-07/N7.5-preuves-et-visas-a-suivre.html` | H. Perrin Responsable de l’établissement Montreuil · Croix-de-Chavaux | claude | S15, S15b |
| `images-module-07/N7.5-preuves-et-visas-a-suivre-lecture-seule.html` | H. Perrin Responsable de l’établissement Montreuil · Croix-de-Chavaux | claude | S15 |
| `images-module-08/C8.2-fiche-client-attestation-annuelle.html` | H. Perrin Responsable de l’établissement Rennes · Rénovation | claude | S23 |
| `images-module-09/N9.4-facture-recue-achat-valide.html` | S. Haddad Propriétaire · SAS Mobile Express | claude | S29 |
| `images-module-1d/images-module-09-N9.4-facture-recue-achat-valide.html` | S. Haddad Propriétaire · SAS Mobile Express | copie | S29 |
| `images-module-10/N10.6-recettes-documents-et-banque.html` | S. Haddad Propriétaire · SAS Mobile Express | claude | S13 |
| `images-module-10/N10.6-recettes-marquer-une-recette.html` | S. Haddad Propriétaire · SAS Mobile Express | claude | S13 |
| `images-module-10/N10.6-recettes-recette-marquee.html` | S. Haddad Propriétaire · SAS Mobile Express | claude | S13 |
| `images-module-10/N10.6-ventes-documents.html` | S. Haddad Propriétaire · SAS Mobile Express | claude | S13 |
| `images-module-11/C11.1-grand-livre-de-l-expert-comptable-declare.html` | C. Martin Expert-comptable déclaré · SAS Mobile Express | claude | S20, S20b |
| `images-module-11/N11.4-grand-livre.html` | S. Haddad Propriétaire · SAS Mobile Express | claude | S20, S20b |
| `images-module-11/N11.4-grand-livre-administrateur.html` | L. Fontaine Administrateur · SAS Mobile Express | claude | S25 |
| `images-module-1c/images-module-11-N11.4-grand-livre-administrateur.html` | L. Fontaine Administrateur · SAS Mobile Express | copie | S25 |
| `images-module-1d/images-module-11-N11.4-grand-livre-administrateur.html` | L. Fontaine Administrateur · SAS Mobile Express | copie | S25 |
| `images-module-11/N11.4-grand-livre-telecharger.html` | S. Haddad Propriétaire · SAS Mobile Express | claude | S20 |
| `images-module-11/N11.4-grand-livre-un-etablissement.html` | S. Haddad Propriétaire · SAS Mobile Express | claude | S21 |
| `images-module-11/N11.6-lettrage.html` | S. Haddad Propriétaire · SAS Mobile Express | claude | S11 |
| `images-module-11/N11.6-lettrage-delettrer.html` | S. Haddad Propriétaire · SAS Mobile Express | claude | S11 |
| `images-module-11/N11.6-lettrage-ecart.html` | S. Haddad Propriétaire · SAS Mobile Express | claude | S11 |
| `images-module-11/N11.6-lettrage-lecture-seule.html` | L. Fontaine Administrateur · SAS Mobile Express | claude | S11 |
| `images-module-1c/images-module-11-N11.6-lettrage-lecture-seule.html` | L. Fontaine Administrateur · SAS Mobile Express | copie | S11 |
| `images-module-1d/images-module-11-N11.6-lettrage-lecture-seule.html` | L. Fontaine Administrateur · SAS Mobile Express | copie | S11 |
| `images-module-12/F12.9-fiche-produit.html` | H. Perrin Responsable de l’établissement Montreuil · Croix-de-Chavaux | claude | S30 |
| `images-module-14/R14.1-journal-encaissements.html` | Inès B. Membre du cabinet | cabinet | S24 |
| `images-module-16/F16.23-lettrage-partiel.html` | S. Haddad Propriétaire · SAS Mobile Express | claude | S11 |
| `images-module-1d/images-module-04-E4.3-fiche-client-archivee.html` | H. Perrin Responsable de l’établissement Montreuil · Croix-de-Chavaux | part | S01 |
| `images-module-1d/images-module-04-E4.3-fiche-client-doublon-archive.html` | H. Perrin Responsable de l’établissement Montreuil · Croix-de-Chavaux | part | S01 |
| `images-module-1d/images-module-04-E4.3-fiche-client-professionnel.html` | H. Perrin Responsable de l’établissement Montreuil · Croix-de-Chavaux | part | S01 |

### Lot R9 (35 pages)

| Page | Compte | Façon | Changements |
|---|---|---|---|
| `images-module-1d/images-module-04-E4.3-fiche-client-verifications-vies.html` | H. Perrin Responsable de l’établissement Montreuil · Croix-de-Chavaux | part | S18 |
| `images-module-1d/images-module-06-E6.10-avoir-d-acompte.html` | H. Perrin Responsable de l’établissement Montreuil · Croix-de-Chavaux | part | S04 |
| `images-module-1d/images-module-06-E6.10-avoir-refus-ticket-transforme.html` | H. Perrin Responsable de l’établissement Montreuil · Croix-de-Chavaux | part | S28 |
| `images-module-1d/images-module-06-E6.12-ventes-de-la-societe-par-etablissement.html` | S. Haddad Propriétaire · SAS Mobile Express | part | S12 |
| `images-module-1d/images-module-06-E6.3-fiche-facture-acomptes-deduits.html` | H. Perrin Responsable de l’établissement Montreuil · Croix-de-Chavaux | part | S07 |
| `images-module-1d/images-module-06-E6.9-facture-acomptes-a-deduire.html` | H. Perrin Responsable de l’établissement Montreuil · Croix-de-Chavaux | part | S04 |
| `images-module-1d/images-module-07-E7.1-devis-colonne-envoi.html` | H. Perrin Responsable de l’établissement Montreuil · Croix-de-Chavaux | part | S01 |
| `images-module-1d/images-module-07-E7.1-devis-etat-retracte.html` | H. Perrin Responsable de l’établissement Montreuil · Croix-de-Chavaux | part | S01 |
| `images-module-1d/images-module-07-E7.1-devis-filtres-retracte-et-hors-etablissement.html` | H. Perrin Responsable de l’établissement Montreuil · Croix-de-Chavaux | part | S01 |
| `images-module-1d/images-module-07-E7.1-devis-nouvelle-version-remplace.html` | H. Perrin Responsable de l’établissement Montreuil · Croix-de-Chavaux | claude | S01, S04b |
| `images-module-1d/images-module-07-E7.2-devis-noter-une-retractation.html` | H. Perrin Responsable de l’établissement Montreuil · Croix-de-Chavaux | part | S26 |
| `images-module-1d/images-module-07-E7.2-devis-retractation-en-ligne-recue.html` | H. Perrin Responsable de l’établissement Montreuil · Croix-de-Chavaux | part | S26 |
| `images-module-1d/images-module-07-E7.2-fiche-devis-accepte-envois.html` | H. Perrin Responsable de l’établissement Montreuil · Croix-de-Chavaux | part | S01, S26 |
| `images-module-1d/images-module-07-E7.2-fiche-devis-accepte-retractation.html` | H. Perrin Responsable de l’établissement Montreuil · Croix-de-Chavaux | part | S26 |
| `images-module-1d/images-module-07-E7.2-fiche-devis-retracte.html` | H. Perrin Responsable de l’établissement Montreuil · Croix-de-Chavaux | part | S26 |
| `images-module-1d/images-module-07-E7.6-facture-encaisser-intervention-urgente.html` | H. Perrin Responsable de l’établissement Montreuil · Croix-de-Chavaux | part | S03, S16 |
| `images-module-1d/images-module-07-E7.6-facture-encaisser-refuse-sept-jours.html` | H. Perrin Responsable de l’établissement Montreuil · Croix-de-Chavaux | part | S02, S17 |
| `images-module-1d/images-module-07-E7.6-facture-envoyer-prefere-le-papier.html` | H. Perrin Responsable de l’établissement Montreuil · Croix-de-Chavaux | part | S02, S17 |
| `images-module-1d/images-module-07-E7.6-fiche-facture-devis-signe-hors-etablissement.html` | H. Perrin Responsable de l’établissement Montreuil · Croix-de-Chavaux | part | S02, S17 |
| `images-module-1d/images-module-08-E8.10-tableau-de-bord-location.html` | H. Perrin Responsable de l’établissement Lorient · Location | part | S22 |
| `images-module-1d/images-module-09-E9.13-telecharger-les-documents-etablissement.html` | H. Perrin Responsable de l’établissement Montreuil · Croix-de-Chavaux | claude | S10 |
| `images-module-1d/images-module-09-E9.13-telecharger-les-documents-societe.html` | S. Haddad Propriétaire · SAS Mobile Express | part | S10 |
| `images-module-1d/images-module-12-E12.1-nouveau-rachat-reprise.html` | H. Perrin Responsable de l’établissement Montreuil · Croix-de-Chavaux | claude | S27 |
| `images-module-1d/images-module-12-E12.6-fiche-objet.html` | H. Perrin Responsable de l’établissement Montreuil · Croix-de-Chavaux | part | S30 |
| `images-module-1d/images-module-12-E12.6-fiche-objet-renove.html` | H. Perrin Responsable de l’établissement Montreuil · Croix-de-Chavaux | part | S30 |
| `images-module-1d/images-module-21-E21.4-fiche-client-entrepreneur-individuel-anonymiser.html` | H. Perrin Responsable de l’établissement Montreuil · Croix-de-Chavaux | part | S01 |
| `images-module-1d/images-module-21-E21.4-fiche-client-entrepreneur-individuel-menu.html` | H. Perrin Responsable de l’établissement Montreuil · Croix-de-Chavaux | part | S01 |
| `images-module-1d/images-module-23-E23.1-fiche-facture-lien-devis-signe-hors-etablissement.html` | H. Perrin Responsable de l’établissement Montreuil · Croix-de-Chavaux | part | S02, S17 |
| `images-module-1d/images-module-26-E26.5-liste-devis-telephone.html` | H. Perrin Responsable de l’établissement Montreuil · Croix-de-Chavaux | part | S01 |
| `images-module-23/N23.3-page-publique-sept-jours.html` |  | claude | S17 |
| `images-module-23/R23.1-ventes-et-achats-encaissements-paiement-en-ligne.html` | Inès B. Membre du cabinet | cabinet | S24 |
| `images-module-11/C11.6-micro-entrepreneur-livres-seulement.html` | R. Lemoine Propriétaire · EI Atelier Lemoine | claude | T03 |
| `images-module-11/N11.13-livre-des-recettes.html` | R. Lemoine Propriétaire · EI Atelier Lemoine | claude | T03 |
| `images-module-1d/images-module-12-E12.1-consultations.html` | H. Perrin Responsable de l’établissement Montreuil · Croix-de-Chavaux | claude | T01 |
| `images-module-1d/images-module-12-E12.1-presenter-le-livre.html` | H. Perrin Responsable de l’établissement Montreuil · Croix-de-Chavaux | claude | T02 |

## Catalogue des changements

| Id | Point | Étiquette | Changement | Règles | Pages |
|---|---|---|---|---|---|
| R01 | QM46 | Changé | Colonne « Journal » des trois pièces F-2027-0412 (Bois du Jura, 1 840,00 €), F-2027-0413 (Quincaillerie Vallée, 426,00 €) et F-2027-0398 (Bois du Jura, 972,00 €) : « Facture d’achat AC-ATM » → « Charge CH ». Atelier Morel · Grands Champs n’a que « Chantiers » : ses pièces deviennent des charges, jamais une facture d’achat. | societe-et-etablissements.md l. 119 ; comptabilite.md l. 22 ; donnees-fixes-des-images.md l. 101 (QM46, option a) | 1 |
| R02 | QM46 | Changé | Ligne de l’écriture de Quincaillerie Martel : « 29/11 AC-ATM Facture Quincaillerie Martel QM-5631 AC-ATM 000118 · facture électronique reçue · Inès B., Cabinet Exemple Validée 223,80 € » → « 09/11 CH Charge Quincaillerie Martel QM-5631 CH 000049 · charge · Proposée par PILIQI, validée par Paul R. Validée 223,80 € » ; la ligne passe à sa place dans l’ordre des dates (sous les écritures plus récentes). La date d’une écriture générée est celle de son document, ici la pièce du 09/11/2027. | societe-et-etablissements.md l. 119 ; comptabilite.md l. 22 ; donnees-fixes-des-images.md l. 101 (QM46, option a) ; comptabilite.md l. 25 ; production-comptable-du-cabinet.md l. 23 | 6 |
| R03 | QM46 | Changé | Fiche de l’écriture : « AC-ATM 000118 » → « CH 000049 » (fil d’Ariane, titre et « Journal et numéro ») ; « Facture Quincaillerie Martel QM-5631 » → « Charge Quincaillerie Martel QM-5631 » ; « Date de l’écriture 10/11/2027 » → « Date de l’écriture 09/11/2027 » (la date de sa pièce ; « Date d’origine 09/11/2027 » reste) ; « Pièce Facture électronique QM-5631 du 09/11/2027 » → « Pièce QM-5631 du 09/11/2027 · déposée par le client » (comme R16.3) ; « 602000 Achats d’approvisionnements » → « 606300 Fournitures d’entretien et de petit équipement » ; « Saisie le 10/11/2027 à 09:42 par Inès B., Cabinet Exemple Brouillard proposé depuis la facture reçue » → « Proposée par PILIQI depuis la charge » (une écriture générée naît validée, jamais au brouillard) ; « Validée le 10/11/2027 à 10:05 par Inès B., Cabinet Exemple Rôle : collaboratrice comptable » → « Validée le 10/11/2027 à 10:05 par Paul R., Cabinet Exemple Rôle : chef de mission » ; « (partiel) du 29/11/2027 Paiement BQ01 000431 de 100,00 € · il reste 123,80 € à lettrer » → « (total) du 25/11/2027 Paiement BQ01 000431 de 223,80 € », le règlement du 25/11/2027 que montre la comptabilité de la société (E16.1). | societe-et-etablissements.md l. 119 ; comptabilite.md l. 22 ; donnees-fixes-des-images.md l. 101 (QM46, option a) ; comptabilite.md l. 25 ; production-comptable-du-cabinet.md l. 23 ; donnees-fixes-des-images.md l. 121 | 1 |
| R04 | QM46 | Retiré | Dans « Journaux » de la fiche du dossier 0427 : « AC-ATM Achats · » ; la liste devient « VT-ATM Ventes · CH Charges · BQ01 Banque · TV TVA · OD Opérations diverses · IN Inventaire · AN À-nouveaux ». | societe-et-etablissements.md l. 119 ; comptabilite.md l. 22 ; donnees-fixes-des-images.md l. 101 (QM46, option a) ; comptabilite.md l. 50 | 5 |
| R05 | QM46 | Changé | Calcul de la TVA de novembre de 0427 : la ligne « − TVA récupérée sur les achats de marchandises 1 695,30 € » part et son montant passe dans la ligne des charges, dont « 1 036,00 € » → « 2 731,30 € » (ligne 20 de la CA3 : 2 731 €, inchangée ; TVA à payer 7 854,70 €, inchangée). Sans « Revente d’articles », Atelier Morel n’a pas d’achats de marchandises : ses matières sont des charges. | societe-et-etablissements.md l. 119 ; comptabilite.md l. 22 ; donnees-fixes-des-images.md l. 101 (QM46, option a) | 22 |
| R06 | QM46 | Changé | Question sur une pièce : « Facture d’achat n° 2027-1184 · Martel Bois » → « Pièce n° 2027-1184 · Martel Bois » (facture du fournisseur déposée, qui deviendra une charge). | societe-et-etablissements.md l. 119 ; comptabilite.md l. 22 ; donnees-fixes-des-images.md l. 101 (QM46, option a) | 25 |
| R07 | QM46 | Changé | Écriture de Quincaillerie Martel : « 28/11 CH Quincaillerie Martel QM-5631 » → « 09/11 CH Quincaillerie Martel QM-5631 » (date de sa pièce, comme R16.3, R16.6 et N16.6) ; la ligne passe à sa place dans l’ordre des dates, sous celle du 18/11 (honoraires de novembre). | comptabilite.md l. 25 ; donnees-fixes-des-images.md l. 101 | 5 |
| R08 | QM46 | Données fixes | Balance âgée des fournisseurs au 03/12/2027 : la ligne « Quincaillerie Martel QM-5631 · 09/11 223,80 – – – 223,80 » part (réglée le 25/11/2027, E16.1, N16.6) ; une ligne « Cabinet Exemple FAC-CAB-2027-000289 · 18/11 1 068,00 – – – 1 068,00 » s’ajoute (honoraires de novembre, restant dus, échéance 25/12/2027) ; « Total 27 094,79 – 3 793,21 – 30 888,00 » → « Total 27 938,99 – 3 793,21 – 31 732,20 » ; « Fournisseurs (401000) 8 688,00 € » → « Fournisseurs (401000) 9 532,20 € » ; « 30 888,00 € à payer » → « 31 732,20 € à payer ». La ligne nouvelle des données fixes remplace les montants de la ligne 100. | donnees-fixes-des-images.md l. 99 et l. 100 ; donnees-fixes-des-images.md l. 121 ; paiements-et-avoirs.md l. 72 | 1 |
| R09 | QM46 | Retiré | Dans la liste des pièces de 0427 : la ligne « Quincaillerie Martel QM-5631 09/11 · Déposée par le client 223,80 € » (charge validée le 10/11/2027, N16.6) ; « À traiter 8 Comptabilisées 0 Rejetées 0 Toutes 8 » → « À traiter 7 Comptabilisées 0 Rejetées 0 Toutes 7 ». Aussi « · journal des achats et journal des ventes, novembre 2027 » → « · journal des ventes, novembre 2027 » et « Écriture proposée · journal des achats » → « Écriture proposée · journal des charges (CH) » : Atelier Morel n’a pas de journal d’achats. | comptabilite.md l. 22 ; societe-et-etablissements.md l. 119 ; comptabilite.md l. 22 ; donnees-fixes-des-images.md l. 101 (QM46, option a) | 2 |
| R0A | QM46 | Changé | Lien avec le client : « Invitation du cabinet acceptée · demandé par Claire D. · accepté par le propriétaire de la société » → « Demande de rattachement acceptée · demandée par Claire D. · acceptée par le propriétaire de la société » : la société était déjà inscrite (0427 validée le 02/01/2027, liée le 11/01 ; Troc inscrite le 01/02, validée le 03/02) ; l’invitation d’un SIREN déjà pris devient une demande de rattachement, et seule l’invitation d’un SIREN libre vaut validation. | cabinets.md l. 76, l. 78 et l. 80 ; m01.js l. 50, l. 54 et l. 74 | 9 |
| R10 | QM48 | Changé | Liste « Vos factures d’honoraires » de 0427 : « CE-2027-11-0427 novembre 1 068,00 € Prélevée le 25 » → « FAC-CAB-2027-000289 novembre 1 068,00 € Restant dû » ; « CE-2027-10-0427 octobre 1 068,00 € Prélevée le 25 » → « FAC-CAB-2027-000262 octobre 1 068,00 € Payée le 26/11 » ; « CE-2027-09-0427 septembre 1 068,00 € Prélevée le 25 » → « FAC-CAB-2027-000236 septembre 1 068,00 € Payée le 26/10 » ; « CE-2027-08-0427 août 1 068,00 € Prélevée le 25 » → « FAC-CAB-2027-000209 août 1 068,00 € Payée le 26/09 » ; « CE-2027-07-0427 juillet 1 068,00 € Prélevée le 25 » → « FAC-CAB-2027-000183 juillet 1 068,00 € Payée le 26/08 » (numéros et états de R17.4 et F17.12-F17.13-097 ; octobre : QM71, option a). Le cabinet note le paiement reçu par prélèvement ; une facture dont l’échéance n’est pas passée est « Restant dû ». | documents-de-vente.md l. 27, l. 28 et l. 33 ; production-comptable-du-cabinet.md l. 28 ; donnees-fixes-des-images.md l. 88 (QM48, option a) ; production-comptable-du-cabinet.md l. 29 ; paiements-et-avoirs.md l. 72 et l. 73 ; equipe-du-cabinet.md l. 42 ; donnees-fixes-des-images.md l. 120 | 7 |
| R11 | QM48 | Changé | Honoraires d’octobre de 0427 : « FAC-CAB-2027-000262 octobre 890,00 € En retard de 8 jours 1 068,00 € · échéance 25/11 » → « FAC-CAB-2027-000262 octobre 890,00 € Payée le 26/11 · prélèvement » (prélèvement du 25/11/2027 dans la comptabilité de la société, E16.1 ; QM71, option a) ; « dont 1 780,00 € HT restant dû (2 factures) » → « dont 890,00 € HT restant dû (1 facture) ». | production-comptable-du-cabinet.md l. 29 ; paiements-et-avoirs.md l. 72 et l. 73 ; equipe-du-cabinet.md l. 42 ; donnees-fixes-des-images.md l. 120 | 2 |
| R12 | QM48 | Changé | Honoraires d’octobre de 0427 : « FAC-CAB-2027-000262 octobre 1 068,00 € En retard de 8 jours » → « FAC-CAB-2027-000262 octobre 1 068,00 € Payée le 26/11 » (QM71, option a). | production-comptable-du-cabinet.md l. 29 ; paiements-et-avoirs.md l. 72 et l. 73 ; donnees-fixes-des-images.md l. 120 | 1 |
| R13 | QM48 | Changé | Numéro de la facture d’honoraires de novembre de SAS Mobile Express : « CE-2027-11-0641 » → « FAC-CAB-2027-000293 », partout sur la page (charge « Pièce du 18/11/2027 », liste des factures d’achat, régularisations du prorata) : la facture de Cabinet Exemple · Lyon 2e prend le numéro suivant de sa série « FAC » ; montants inchangés (1 320,00 € TTC, 220,00 € de TVA). | documents-de-vente.md l. 27, l. 28 et l. 33 ; production-comptable-du-cabinet.md l. 28 ; donnees-fixes-des-images.md l. 88 (QM48, option a) ; donnees-fixes-des-images.md l. 120 | 44 |
| R14 | QM48 | Changé | Numéro de la facture d’honoraires de novembre de SARL Troc Multimédia : « CE-2027-11-0655 » → « FAC-CAB-2027-000291 », le numéro que montrent déjà les pages F17.12 de la même charge (780,00 € TTC, 130,00 € de TVA). | documents-de-vente.md l. 27, l. 28 et l. 33 ; production-comptable-du-cabinet.md l. 28 ; donnees-fixes-des-images.md l. 88 (QM48, option a) ; donnees-fixes-des-images.md l. 120 | 5 |
| R15 | QM48 | Changé | Facture reçue de Cabinet Exemple du 19/11/2027 (Montreuil · Croix-de-Chavaux, 450,00 € HT, 90,00 € de TVA, 540,00 € TTC) : « CE-2027-1147 » → « FAC-CAB-2027-000294 », partout sur la page, titre compris (QM70, option a). | documents-de-vente.md l. 27, l. 28 et l. 33 ; production-comptable-du-cabinet.md l. 28 ; donnees-fixes-des-images.md l. 88 (QM48, option a) ; donnees-fixes-des-images.md l. 120 | 5 |
| R17 | QM48 | Données fixes | Désignation de la facture FAC-CAB-2027-000294 : « Honoraires de la mission courante, novembre 2027 : tenue des comptes et déclaration de TVA » → « Honoraires complémentaires, novembre 2027 : tenue de la comptabilité de Montreuil · Croix-de-Chavaux » (ligne de la facture et « Lignes et totaux par taux ») ; là où la page l’écrit, « Mission de novembre 2027 » devient « Honoraires complémentaires de novembre 2027 ». Le forfait de novembre de SAS Mobile Express est la facture FAC-CAB-2027-000293 (QM70, option a). | donnees-fixes-des-images.md l. 120 | 3 |
| R16 | QM48 | Données fixes | Honoraires de décembre de 0633 : « Forfait mensuel 650,00 € » → « Forfait mensuel 780,00 € » sur la ligne de « 0633 Lebrun Mobile », le forfait de la facture FAC-CAB-2027-000290 (780,00 € HT, 936,00 € TTC, N13.4 et R14.2). | donnees-fixes-des-images.md l. 94 ; donnees-fixes-des-images.md l. 120 | 7 |
| R20 | QM51 | Changé | En-tête du dossier 0702 : l’onglet « Comptabilité » devient « Écritures » et « Comptes » ; « Tenue dans PILIQI Vous tenez la comptabilité de la société, dans son propre grand livre. » → « Tenue par mon cabinet Vous tenez la comptabilité dans votre dossier ; le FEC que vous remettez devient celui de la société. », comme N13.4-comptabilite-sans-signataire et R16.1-synthese-sans-signataire. | donnees-fixes-des-images.md l. 102 (QM51, option a) ; production-comptable-du-cabinet.md l. 16 ; comptabilite.md l. 16 | 3 |
| R21 | 0702 | Données fixes | Mission de 0702 : « Tenue de la comptabilité des 2 établissements et TVA mensuelle » → « Tenue de la comptabilité des 5 établissements et TVA mensuelle » ; « Honoraires 950 € HT par mois (2 établissements, OSS) » → « Honoraires 780 € HT par mois (5 établissements, OSS) », le forfait de la facture FAC-CAB-2027-000292 et de R16.1 ; « Tenue par mon cabinet » couvre tous les établissements de la société. | donnees-fixes-des-images.md l. 102 ; comptabilite.md l. 16 ; m01.js l. 101 à l. 105 | 4 |
| R22 | 0702 | Données fixes | Équipe du dossier 0702 : « CD Claire D. Expert-comptable signataire · propriétaire du cabinet » part ; le dossier n’a pas de signataire au 03/12/2027 (équipe PR IB ML SV, comme sur R13.4). | donnees-fixes-des-images.md l. 102 ; equipe-du-cabinet.md l. 32 | 4 |
| R23 | 0702 | Données fixes | Ligne du dossier 0702 dans la liste des dossiers : « 007 788 995 · 2 établissements ouverts » → « 007 788 995 · 5 établissements ouverts » : en « Tenue par mon cabinet », le lien ouvre tous les établissements de la société (Lyon · Les Halles, Fort-de-France, Marigot, Gustavia, Saint-Pierre). | m01.js l. 101 à l. 105 ; comptabilite.md l. 16 ; donnees-fixes-des-images.md l. 102 | 44 |
| R2B | 0702 | Données fixes | Ligne du dossier 0512 dans la liste des dossiers : « 002 233 443 · 2 établissements ouverts » → « 002 233 443 · 1 établissement ouvert » : SARL Hôtel des Tilleuls n’a qu’un établissement, Hôtel des Tilleuls (HTL). | m01.js l. 94 | 42 |
| R24 | 0702 | Données fixes | Activité sur le dossier 0702 : les lignes « PR Paul R. a préparé la DSN de novembre (prête à déposer) 01/12 à 10:15 » et « CD Claire D. a signé la lettre de mission 2028 et l’a envoyée pour signature 02/12 à 16:20 » sont celles du dossier 0427 (mêmes jours et heures sur R13.1 et R17.4) ; elles laissent la place à une ligne de 0702 : « PR Paul R. a saisi le brouillon n° 77 (Reclassement des frais de transport de novembre) 03/12 à 08:40 ». | donnees-fixes-des-images.md l. 102 ; missions-du-cabinet.md l. 15 et l. 21 ; donnees-fixes-des-images.md l. 123 | 1 |
| R25 | 0702 | Données fixes | Activité sur le dossier 0633 : les lignes « PR Paul R. a préparé la DSN de novembre (prête à déposer) 01/12 à 10:15 » et « CD Claire D. a signé la lettre de mission 2028 et l’a envoyée pour signature 02/12 à 16:20 » sont celles du dossier 0427 (mêmes jours et heures sur R13.1 et R17.4), et la lettre de 0633 ne prévoit pas la paie, faite par un prestataire ; elles laissent la place à une ligne de 0633 : « IB Inès B. a saisi l’écriture de paie de novembre (PA-11, journal de paie du prestataire) au brouillard 01/12 à 10:15 ». | donnees-fixes-des-images.md l. 106 ; missions-du-cabinet.md l. 15 et l. 22 ; donnees-fixes-des-images.md l. 123 | 1 |
| R26 | 0702 | Données fixes | Avatars de l’équipe du dossier 0702 : « PR IB ML » → « PR IB ML SV » : Sarah V. est la gestionnaire de paie du dossier, dont la lettre de mission prévoit la paie (QM72, option a ; R13.4, N18.2-cabinet-dossier-sans-signataire). | donnees-fixes-des-images.md l. 123 ; donnees-fixes-des-images.md l. 66 et l. 81 ; equipe-du-cabinet.md l. 25 | 18 |
| R27 | 0702 | Données fixes | Pièces du dossier 0702 : la page montre les pièces de SAS Atelier Morel ; elles deviennent celles de SAS Maison Ferrand : « Scierie Durand AV-27-0091 » → « Transports Rapides du Rhône AV-TRR-27-0091 » (liste et pièce choisie) ; « Télécom Pro TP-11-2027 » → « Télécom Pro TP-11-2027-MF » ; « Outillage Pro Lyon OPL-77812 » → « Froid Pro Lyon FPL-2027-4410 » ; « Scierie Durand SD-27-1184 04/11 · Déposée par le client 3 744,00 € » → « Domaine des Terres Dorées DTD-2027-118 16/11 · Déposée par le client 3 600,00 € » (doublon de la facture d’achat validée) ; « Quincaillerie Martel QM-5631 » → « Emballages du Rhône ER-27-5631 » ; « Énergie Locale EL-2027-118843 » → « Énergie Locale EL-2027-118871 » ; « Client SAS Atelier Morel » → « Client SAS Maison Ferrand » ; « Avoir : planches de chêne retournées (défaut de séchage) » → « Avoir : livraison du 12/11/2027 facturée deux fois » ; « 401000 Fournisseurs Scierie Durand » → « 401000 Fournisseurs Transports Rapides du Rhône » ; « 601000 Achats de matières premières » → « 624100 Transports sur achats » ; « Écriture proposée · journal des achats » → « Écriture proposée · journal des charges (CH) » (une pièce devient une charge). | donnees-fixes-des-images.md l. 102 ; donnees-fixes-des-images.md l. 123 ; comptabilite.md l. 22 | 1 |
| R30 | 0427 | Changé | Forme des numéros de facture d’Atelier Morel · Grands Champs : chaque « F2027-0NNN » → « FAC-ATM-2027-000NNN » (par exemple « F2027-0214 » → « FAC-ATM-2027-000214 », « F2027-0188 » → « FAC-ATM-2027-000188 ») et chaque pièce « 2027-VT-ATM-0NNN » → « FAC-ATM-2027-000NNN », partout sur la page. | documents-de-vente.md l. 27, l. 28, l. 33 et l. 37 | 23 |
| R31 | 0427 | Données fixes | Date de la facture FAC-ATM-2027-000214 (Crèche Les Lutins, 4 980,00 €) : « 30/11 VT-ATM Facture F2027-0214 » → « 02/12 VT-ATM Facture FAC-ATM-2027-000214 » (date de R16.5, R16.6, N16.3 et des pages du plan Q), la ligne passant à sa place dans l’ordre des dates ; et sur la même ligne « Générée par PILIQI » → « Proposée par PILIQI, validée par Inès B. » : en « Tenue par mon cabinet », un rôle du cabinet valide chaque proposition. | donnees-fixes-des-images.md l. 122 ; production-comptable-du-cabinet.md l. 23 ; comptabilite.md l. 25 | 6 |
| R32 | 0427 | Données fixes | Date de la facture FAC-ATM-2027-000214 dans la comptabilité de la société : « 29/11 VT-ATM Crèche Les Lutins » → « 02/12 VT-ATM Crèche Les Lutins », la ligne passant à sa place dans l’ordre des dates. | donnees-fixes-des-images.md l. 122 ; comptabilite.md l. 25 | 3 |
| S01 | QM64 | Données fixes | Devis de Montreuil dans l’ordre de leurs dates (table donnees-fixes-des-images.md l. 125) : « DEV-MTR-2027-000078 » (SAS Nettoyage Pro Est, créé le 14/10/2027, 223,90 €) → « DEV-MTR-2027-000069 » ; « DEV-MTR-2027-000077 » (Place de marché en ligne, 24/10/2027) → « DEV-MTR-2027-000070 » ; « DEV-MTR-2027-000075 » (Opérateur Mobile Exemple, 07/11/2027) → « DEV-MTR-2027-000072 » ; « DEV-MTR-2027-000076 » (Éco-organisme (bonus réparation), 21/11/2027) → « DEV-MTR-2027-000073 ». Les quatre remplacements se font ensemble ; une liste triée par numéro remet ses lignes dans l’ordre des numéros. | documents-de-vente.md l. 27 et l. 33 ; documents-de-vente.md l. 31 ; devis.md l. 27 | 24 |
| S02 | QM64 | Données fixes | Devis de Julien Leroy (créé le 29/11/2027, accepté le 01/12/2027) : « DEV-MTR-2027-000072 » → « DEV-MTR-2027-000077 ». | documents-de-vente.md l. 27 et l. 33 ; devis.md l. 27 ; donnees-fixes-des-images.md l. 125 | 5 |
| S03 | QM64 | Données fixes | Devis de Marion Lefèvre (accepté le 01/12/2027) : « DEV-MTR-2027-000073 » → « DEV-MTR-2027-000081 » (devis émis le 01/12/2027). | documents-de-vente.md l. 27 et l. 33 ; devis.md l. 27 ; donnees-fixes-des-images.md l. 125 | 1 |
| S04 | QM64 | Données fixes | Devis de Camille Roux de 1 249,00 € TTC (acompte RAC-MTR-2027-000009 reçu le 28/11/2027) : « DEV-MTR-2027-000081 » → « DEV-MTR-2027-000076 ». | documents-de-vente.md l. 27 et l. 33 ; devis.md l. 27 ; donnees-fixes-des-images.md l. 125 | 6 |
| S05 | QM64 | Données fixes | Devis de SAS Nettoyage Pro Est du 23/11/2027 montré par son lien : « DEV-MTR-2027-000081 du 23/11/2027 » → « DEV-MTR-2027-000075 du 23/11/2027 » (000081 est un devis du 01/12/2027). | documents-de-vente.md l. 27 et l. 33 ; devis.md l. 27 ; donnees-fixes-des-images.md l. 125 | 1 |
| S04b | QM64 | Données fixes | Bande : la ligne qui donne « DEV-MTR-2027-000081 du 28/11/2027 » comme dernier devis émis avant DEV-MTR-2027-000082 reste, et une nouvelle ligne dit qu’elle ne vaut plus pour la date : DEV-MTR-2027-000081 est le devis de Marion Lefèvre du 01/12/2027 ; DEV-MTR-2027-000082 du 02/12/2027 le suit bien. L’écran ne change pas pour ce point. | documents-de-vente.md l. 27 et l. 33 ; devis.md l. 27 ; donnees-fixes-des-images.md l. 125 | 1 |
| S06 | QM64 | Données fixes | Devis de SAS Nettoyage Pro Est à 1 800,00 € TTC, dont 300,00 € d’acompte déjà reçus : « DEV-MTR-2027-000082 » → « DEV-MTR-2027-000083 » (devis du 03/12/2027 ; 000082 est la nouvelle version de 000074 émise le 02/12/2027, ligne 119). | documents-de-vente.md l. 27 et l. 33 ; devis.md l. 22 et l. 27 ; donnees-fixes-des-images.md l. 119 ; donnees-fixes-des-images.md l. 125 | 1 |
| S07 | QM64 | Données fixes | Facture FAC-MTR-2027-000394 (SAS Nettoyage Pro Est, du 19/11/2027) : « Devis d’origine DEV-MTR-2027-000079 » → « Devis d’origine DEV-MTR-2027-000068 » (000079 est le devis de Camille Roux du 29/11/2027) ; « RAC-MTR-2027-000010 » → « RAC-MTR-2027-000008 » (reçu d’acompte du 12/11/2027, avant RAC-MTR-2027-000009 du 28/11/2027). | documents-de-vente.md l. 27 et l. 33 ; documents-de-vente.md l. 31 ; donnees-fixes-des-images.md l. 125 | 1 |
| S10 | QM64 | Données fixes | « FAC-MTR-2027-000393 » → « FAC-MTR-2027-000394 » sur les lignes de la facture du 19/11/2027 de SAS Nettoyage Pro Est (000393 est la facture du 06/11/2027 d’Éco-organisme (bonus réparation)). | documents-de-vente.md l. 27 et l. 33 ; donnees-fixes-des-images.md l. 124 | 2 |
| S11 | QM64 | Données fixes | Facture du 27/11/2027 d’Opérateur Mobile Exemple (157,51 €, payée par chèque le 30/11/2027) : « FAC-MTR-2027-000393 » → « FAC-MTR-2027-000397 », sur la ligne de la facture et sur celle de son paiement. | documents-de-vente.md l. 27 et l. 33 ; donnees-fixes-des-images.md l. 124 | 7 |
| S12 | QM64 | Données fixes | « FAC-MTR-2027-000394 27/11/2027 SAS Nettoyage Pro Est 295,10 € » → « FAC-MTR-2027-000394 19/11/2027 SAS Nettoyage Pro Est 295,10 € » ; « FAC-PAR-2027-000212 02/12/2027 SAS Nettoyage Pro Est 1 180,40 € » → « FAC-PAR-2027-000333 02/12/2027 SAS Nettoyage Pro Est 1 180,40 € » ; chaque ligne à sa place dans l’ordre des dates. | documents-de-vente.md l. 27 et l. 33 ; donnees-fixes-des-images.md l. 124 ; donnees-fixes-des-images.md l. 126 | 1 |
| S13 | QM64 | Données fixes | Facture de Place de marché en ligne (2 123,50 €) de Paris 11e : « FAC-PAR-2027-000212 » → « FAC-PAR-2027-000321 » (facture du 23/11/2027 ; 000212 précède FAC-PAR-2027-000301 du 02/11/2027). | documents-de-vente.md l. 27 et l. 33 ; donnees-fixes-des-images.md l. 126 | 4 |
| S14 | QM64 | Données fixes | Export de Sunrise Trading Ltd payé : « FAC-MTR-2027-000385 » → « FAC-MTR-2027-000399 » et « Émise le 15/11/2027 à 10:40 » → « Émise le 30/11/2027 à 10:40 » (000385 est la facture du 15/09/2027 d’Opérateur Mobile Exemple, et aucun numéro n’est libre entre 000393 du 06/11 et 000394 du 19/11). | documents-de-vente.md l. 27 et l. 33 ; donnees-fixes-des-images.md l. 124 | 1 |
| S15 | QM64 | Données fixes | Onglet « Preuves à fournir » : « FAC-MTR-2027-000385 Sunrise Trading Ltd 15/11/2027 Export Preuve de sortie 18 jours » → « FAC-MTR-2027-000399 Sunrise Trading Ltd 30/11/2027 Export Preuve de sortie 3 jours ». | documents-de-vente.md l. 27 et l. 33 ; territoires-et-ventes-hors-de-france.md l. 85 et l. 97 ; donnees-fixes-des-images.md l. 124 | 2 |
| S15b | QM64 | Données fixes | « FAC-MTR-2027-000370 Pacific Gadgets Pty 29/10/2027 Export Preuve de sortie 35 jours » → « FAC-MTR-2027-000370 Pacific Gadgets Pty 29/08/2027 Export Preuve de sortie 96 jours » ; « FAC-MTR-2027-000366 Parts Lyon BV 18/10/2027 Livraison intracommunautaire Attendue avant le 10/11/2027 en retard depuis le 11/11 » → « FAC-MTR-2027-000366 Parts Lyon BV 18/08/2027 Livraison intracommunautaire Attendue avant le 10/09/2027 en retard depuis le 11/09 ». Un numéro inférieur à 000384 (du 08/09/2027) a une date d’avant le 08/09/2027 ; les compteurs ne changent pas. | documents-de-vente.md l. 27 et l. 33 ; territoires-et-ventes-hors-de-france.md l. 85, l. 86 et l. 97 ; donnees-fixes-des-images.md l. 124 | 1 |
| S16 | QM64 | Données fixes | Facture de Marion Lefèvre émise le 02/12/2027 à 14:12 : « FAC-MTR-2027-000415 » → « FAC-MTR-2027-000410 » (000413 à 000415 sont du 03/12/2027). | documents-de-vente.md l. 27 et l. 33 ; donnees-fixes-des-images.md l. 124 | 1 |
| S17 | QM64 | Données fixes | Facture de Julien Leroy (devis signé hors de l’établissement) : « FAC-MTR-2027-000413 » → « FAC-MTR-2027-000415 » ; là où la page la date : « Émise le 02/12/2027 à 14:12 » → « Émise le 03/12/2027 à 14:12 », son échéance « 01/01/2028 » → « 02/01/2028 » et « À régler avant le 03/01/2028 » → « À régler avant le 02/01/2028 » (30 jours après l’émission). FAC-MTR-2027-000412 est émise par l’API le 03/12/2027 à 09:07, et 000413 est la facture d’Atelier Mobile Bruxelles SRL du 03/12/2027 à 09:14. | documents-de-vente.md l. 27 et l. 33 ; documents-de-vente.md l. 22 ; donnees-fixes-des-images.md l. 124 | 5 |
| S17b | QM64 | Données fixes | Envoi du 03/12/2027 à 14:12 à compta@sasnettoyagepr.example, en attente de 15:00 : « FAC-MTR-2027-000413 » → « FAC-MTR-2027-000416 » (facture de SAS Nettoyage Pro Est émise le 03/12/2027 à 14:12 ; 000413 est la facture d’Atelier Mobile Bruxelles SRL, 000415 celle de Julien Leroy). | documents-de-vente.md l. 27 et l. 33 ; donnees-fixes-des-images.md l. 124 | 1 |
| S18 | QM64 | Données fixes | Vérifications VIES d’Atelier Mobile Bruxelles SRL : ligne du 03/12/2027 à 09:14, « FAC-MTR-2027-000401 » → « FAC-MTR-2027-000413 » (facture émise après 000412 du 03/12/2027 à 09:07) ; ligne du 14/09/2027 à 10:41, faite à la création du client (« Client depuis le 14/09/2027 »), « FAC-MTR-2027-000312 » → « Aucun » (une facture du 14/09/2027 n’a pas de numéro libre entre 000384 du 08/09 et 000385 du 15/09). | documents-de-vente.md l. 27 et l. 33 ; donnees-fixes-des-images.md l. 124 | 1 |
| S19 | QM64 | Données fixes | Envoi du 01/12/2027 à 17:48 à SAS Nettoyage Pro Est : « FAC-MTR-2027-000412 » → « FAC-MTR-2027-000408 » (000412 est émise par l’API le 03/12/2027 à 09:07). | documents-de-vente.md l. 27 et l. 33 ; donnees-fixes-des-images.md l. 124 | 2 |
| S20 | QM64 | Données fixes | Factures d’Opérateur Mobile Exemple de novembre qui deviennent des factures de Paris 11e (QM74, option a ; aucun numéro de Montreuil n’est libre à leurs dates) : « VT-MTR 000368 FAC-MTR-2027-000364 Facture FAC-MTR-2027-000364 » → « VT-PAR 000305 FAC-PAR-2027-000304 Facture FAC-PAR-2027-000304 » (05/11/2027) ; « VT-MTR 000374 FAC-MTR-2027-000370 Facture FAC-MTR-2027-000370 » → « VT-PAR 000309 FAC-PAR-2027-000308 Facture FAC-PAR-2027-000308 » (10/11/2027). Dates, montants, lettres et soldes ne changent pas. | documents-de-vente.md l. 27 et l. 33 ; donnees-fixes-des-images.md l. 124 ; donnees-fixes-des-images.md l. 126 | 3 |
| S20b | QM64 | Données fixes | Suite de la même correction : « VT-MTR 000386 FAC-MTR-2027-000383 Facture FAC-MTR-2027-000383 » → « VT-PAR 000319 FAC-PAR-2027-000318 Facture FAC-PAR-2027-000318 » (19/11/2027) ; « CA-VIR-MTR 000217 PAI-MTR-2027-000370 Paiement de FAC-MTR-2027-000370 » → « CA-VIR-PAR 000188 PAI-PAR-2027-000308 Paiement de FAC-PAR-2027-000308 » (20/11/2027). | documents-de-vente.md l. 27 et l. 33 ; donnees-fixes-des-images.md l. 124 ; donnees-fixes-des-images.md l. 126 | 2 |
| S21 | QM64 | Données fixes | Grand livre de Montreuil (QM74, option a) : les cinq lignes de factures du 22/11 au 26/11/2027 (000384 Éco-organisme 210,57, 000386 Place de marché en ligne 185,24, 000387 Lemoine et Fils 303,17, 000389 Éco-organisme 55,74, 000390 Delmas Services 150,69) ne tiennent pas dans la série : entre 000394 du 19/11 et 000398 du 29/11 ne restent que 000395 du 22/11 et 000396 du 24/11. Après « Solde d’ouverture 322 697,38 C », les lignes sont, dans l’ordre : la facture « 22/11/2027 VT-MTR 000388 FAC-MTR-2027-000395 Facture FAC-MTR-2027-000395 · Opérateur Mobile Exemple », crédit 1 310,67 (Total HT de C9.1-facture-refusee-annuler-et-refaire), solde 324 008,05 C ; la ligne de caisse du 22/11/2027 (CA-ESP-MTR 000249), crédit 492,36, solde 324 500,41 C ; la ligne de caisse du 23/11/2027 (CA-ESP-MTR 000250), crédit 585,84, solde 325 086,25 C ; la facture « 24/11/2027 VT-MTR 000392 FAC-MTR-2027-000396 Facture FAC-MTR-2027-000396 · Éco-organisme (bonus réparation) », crédit 1 607,58 (1 929,10 € TTC à 20 %), solde 326 693,83 C ; la ligne de caisse du 24/11/2027 (CA-ESP-MTR 000251), crédit 560,92, solde 327 254,75 C ; la ligne de caisse du 25/11/2027 (CA-ESP-MTR 000252), crédit 691,80, solde 327 946,55 C. Les libellés des lignes de caisse restent ceux de la page (le plan I en change les numéros de clôture). Les lignes de factures VT-MTR 000390, 000391 (23/11) et 000394 (26/11) partent ; chaque solde suivant, dès la ligne de caisse du 26/11/2027 (CA-ESP-MTR 000253), le total des crédits et le solde de fin de la page augmentent de 2 012,84 €. | documents-de-vente.md l. 27 et l. 33 ; donnees-fixes-des-images.md l. 124 | 1 |
| S22 | QM64 | Données fixes | Facture de location en retard du tableau de bord de la location : « FAC-LOR-2027-000391 » → « FAC-LOR-2027-000199 » (Opérateur Mobile Exemple, 1 353,20 €, échue le 22/11/2027 ; la série FAC-LOR en est à 000198 le 01/11/2027). | documents-de-vente.md l. 27 et l. 33 ; donnees-fixes-des-images.md l. 126 | 1 |
| S23 | QM64 | Données fixes | Devis de chantier de l’attestation annuelle : « DEV-RRN-2027-000078 » (14/10/2027) → « DEV-RRN-2027-000070 », avant DEV-RRN-2027-000074 du 23/11/2027. | documents-de-vente.md l. 27 et l. 33 ; documents-de-vente.md l. 31 ; donnees-fixes-des-images.md l. 126 | 1 |
| S24 | QM64 | Changé | Forme des numéros de facture de Lyon 3e : chaque « FAC-LYN-2027-0NNN » s’écrit « FAC-LYN-2027-000NNN » (0118, 0121 et 0124, là où la page les montre). Les deux lignes de FAC-LYN-2027-000121 (paiement en ligne du 05/11, contre-passation du 07/11) sont justes. | documents-de-vente.md l. 33 ; donnees-fixes-des-images.md l. 126 | 2 |
| S25 | QM64 | Données fixes | Règlement du 02/11/2027 à Accessoires Pro Distribution (3 755,58 €) : « Règlement de ACH-MTR-2027-000089 · Accessoires Pro Distribution » → « Règlement de ACH-MTR-2027-000085 · Accessoires Pro Distribution » (ACH-MTR-2027-000084 est la facture d’achat du livre de police de E12.1-mention-correction ; ACH-MTR-2027-000089 est la facture d’achat F63759 de Reconditionneur Atlantique, 2 143,97 €, du 22/11/2027). | donnees-fixes-des-images.md l. 126 (un numéro de facture d’achat désigne une seule facture ; aucune règle de série n’est écrite pour elles) | 3 |
| S27 | QM64 | Données fixes | Vente réglée par la reprise : « FAC-MTR-2027-000123 » → « FAC-MTR-2027-000417 » (facture du 03/12/2027, 589,00 € ; 000123 serait d’avant le 06/07/2027). | documents-de-vente.md l. 27 et l. 33 ; donnees-fixes-des-images.md l. 124 | 1 |
| S28 | QM64 | Données fixes | Facture d’un ticket déjà transformé (N6.1 et N6.2 : ticket TK-MTR-2027-008192 du 03/12/2027 à 09:07 ; E6.10 : même refus) : « FAC-MTR-2027-000397 » → « FAC-MTR-2027-000418 » (000397 est la facture du 27/11/2027 d’Opérateur Mobile Exemple, et une facture du 03/12/2027 suit 000398 du 29/11/2027). | documents-de-vente.md l. 27 et l. 33 ; donnees-fixes-des-images.md l. 124 | 3 |
| S29 | QM64 | Données fixes | Facture reçue de Distrimobile France validée : « Distrimobile France · ACH-MTR-2027-000090 » → « Distrimobile France · ACH-MTR-2027-000094 » (ACH-MTR-2027-000090 est la facture GM-DE-78110 de Mobilteile Großhandel GmbH, E5.4 et N5.6). | donnees-fixes-des-images.md l. 126 | 2 |
| S30 | QM64 | Données fixes | Facture d’achat de l’objet inscrit au livre de police : « ACH-MTR-2027-000090 » → « ACH-MTR-2027-000095 », partout sur la page (prix d’achat 320,00 €, entrée en stock du 03/12/2027). | donnees-fixes-des-images.md l. 126 ; livre-de-police-et-occasion.md l. 55 | 3 |
| S31 | QM64 | Données fixes | Relance du 02/12/2027 à 14:30 à SAS Nettoyage Pro Est (QM75, option a) : « FAC-MTR-2027-000388 Relance 1 compta@sasnettoyagepr.example » → « FAC-MTR-2027-000384 Relance 1 compta@sasnettoyagepr.example » (000388 est la facture d’Éco-organisme (bonus réparation) du 06/10/2027, pas encore échue ; 000384 de SAS Nettoyage Pro Est est échue le 23/10/2027). | documents-de-vente.md l. 27 et l. 33 ; paiements-et-avoirs.md l. 72 ; donnees-fixes-des-images.md l. 124 | 5 |
| S32 | QM64 | Données fixes | Modèle de relance après un chèque rejeté (QM75, option a) : « Relance : facture FAC-MTR-2027-000388 de Mobile Express » → « Relance : facture FAC-MTR-2027-000384 de Mobile Express » ; « La facture n° FAC-MTR-2027-000388 du 25/10/2027, d’un montant de 240,00 € TTC, échue le 25/11/2027, reste à régler : restant dû 240,00 € » → « La facture n° FAC-MTR-2027-000384 du 08/09/2027, d’un montant de 1 184,40 € TTC, échue le 23/10/2027, reste à régler : restant dû 1 184,40 € ». Le chèque n° 0482915 rejeté le 02/12/2027 reste. | documents-de-vente.md l. 27 et l. 33 ; documents-de-vente.md l. 22 ; donnees-fixes-des-images.md l. 124 | 1 |
| S26 | QM64 | Changé | Forme des numéros d’acceptation en ligne de Montreuil : chaque « ACC-MTR-2027-0NNN » s’écrit « ACC-MTR-2027-000NNN » (0004 et 0005, là où la page les montre). | documents-de-vente.md l. 31 et l. 33 | 11 |
| T01 | Restes | Données fixes | « Téléchargement · période du 05/01/2027 au 02/12/2027 » → « Téléchargement · période du 08/01/2027 au 02/12/2027 » : le livre de police de Montreuil s’ouvre le 08/01/2027, et une période téléchargée ne commence pas avant lui. | donnees-fixes-des-images.md l. 127 | 1 |
| T02 | Restes | Données fixes | « Adresse de l’établissement du 08/01/2027 au 03/12/2027 : 14 rue de Paris, 93100 Montreuil » → « Adresse de l’établissement du 08/01/2027 au 03/12/2027 : 4 place de la Croix-de-Chavaux, 93100 Montreuil » (l’adresse des autres pages ; la date du 08/01/2027 vient déjà du plan I). | donnees-fixes-des-images.md l. 127 | 1 |
| T03 | Restes | Changé | « AVO-ATL-2027-000004 » → « AV-ATL-2027-000004 » : la série des avoirs s’écrit « AV ». | documents-de-vente.md l. 30 et l. 33 | 2 |
| T04 | Restes | Données fixes | « LP-2027-311 70,00 € Déposée par le client » → « LP-2027-311 70,00 € Créée par le livre de police » : le rachat à un particulier crée lui-même sa facture d’achat, validée. | livre-de-police-et-occasion.md l. 55 ; donnees-fixes-des-images.md l. 109 | 2 |
