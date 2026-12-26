# Règles tirées de l'étude des caisses

Étude du plan à part des caisses, réduite le 19/12/2026 (nouveau-piliqi.md l. 41 : le zéro erreur vaut pour le code, pas pour la maquette ; quand une image et une règle diffèrent, le code suit la règle).

Ce fichier trie les décisions de l'étude :
- celles qui sont des règles pour le code ;
- celles qui ne sont que des données d'exemple.

Les règles de /home/user/piliqiediteur/.claude/rules/ ont été relues le 19/12/2026, en lecture seule, au commit 23c780f5 de la branche claude/saas-invoice-editor-architecture-q6eizh. Chaque renvoi « fichier l. N » vise ces fichiers à ce commit.

## 1. Règles écrites le 19/12/2026

Les six règles sont écrites (commit 23c780f5), chacune ajoutée à la fin de son fichier, au premier niveau (« - »), et datée « décision de Claude, option recommandée, 19/12/2026 » : R1 charges-et-tva.md l. 133 ; R2 caisse-et-clotures.md l. 154 ; R3 ecrans.md l. 106 ; R4 caisse-et-clotures.md l. 155 ; R5 declaration-de-tva.md l. 74 ; R6 comptabilite.md l. 111. Chaque ligne ci-dessous est relue à ce commit. R4 et R5 y ont chacune une phrase de plus que la ligne proposée (la loi que cite R4 ; l'article du CGI que cite R5). Le plan K cite ces lignes dans les changements qu'elles fondent.

### R1 · Assurance sans TVA, et hors du prorata (QM129, QM195)

- **Avant le 19/12/2026** : aucune règle ne dit si une prime d'assurance porte une TVA.
  - charges-et-tva.md l. 37 permet une ligne « sans TVA ».
  - charges-et-tva.md l. 70 prend la TVA telle que l'écrit la pièce.
  - charges-et-tva.md l. 61 à 69 donne la TVA déductible proposée par nature, sans nature « assurance ».
  - charges-et-tva.md l. 83 propose « mixte » d'office pour chaque ligne d'une société mixte. l. 87 régularise chaque ligne mixte, sans exclure une ligne sans TVA.
- **Écrite** : charges-et-tva.md l. 133, au commit 23c780f5 (relue) ; le fichier compte 34 799 caractères, sous 40 000.
- **Ligne écrite** : « Assurances (décision de Claude, option recommandée, 19/12/2026) : une prime d'assurance se propose sans TVA, les opérations d'assurance et de réassurance étant exonérées (CGI, art. 261 C, 2° ; BOI-TVA-CHAMP-30-10-70 ; article du CIBS relu au lot qui le code) ; la taxe sur les conventions d'assurance que porte la pièce (CGI, art. 991) n'est pas une TVA et reste dans le montant de la ligne. Une ligne sans TVA ou à 0 % n'est jamais « mixte » et n'entre dans aucune régularisation du prorata. »
- **Source** : CGI, art. 261 C, 2°, que cite la doctrine BOI-TVA-CHAMP-30-10-70. La page de Légifrance a refusé la lecture (403). L'article du CIBS qui reprend cette exonération depuis la recodification n'a pas été trouvé : il est à relire au lot qui le code, comme le font déjà charges-et-tva.md l. 85 et declaration-de-tva.md l. 63. Pour la taxe sur les conventions d'assurance : CGI, art. 991 ; BOI-TCAS.
- **Effet sur la maquette** : F4.12 garde 410,00 € sans TVA. Sur N10.3, la ligne « Assurances » part des régularisations du prorata (lot K3 du plan réduit).
- **Dans le plan K** : le plan cite charges-et-tva.md l. 133 sur les quatre changements du prorata de N10.3 (K267, K268, K269, K270, lot K3).

### R2 · Paiement noté hors de la caisse (QM117)

- **Avant le 19/12/2026** : caisse-et-clotures.md ne dit pas où va un paiement saisi hors d'une caisse personnelle.
  - l. 18 met au nom du vendeur les ventes et les encaissements de sa caisse.
  - l. 44 traite le seul paiement en ligne.
  - l. 57 met chaque paiement dans la clôture du jour de sa saisie.
  - Le cas d'un virement ou d'un chèque noté depuis la fiche d'une facture n'est pas tranché. comptabilite.md l. 92 ouvre pourtant le geste « Encaisser » depuis un virement rapproché.
- **Écrite** : caisse-et-clotures.md l. 154, au commit 23c780f5 (relue) ; le fichier compte 37 294 caractères, sous 40 000.
- **Ligne écrite** : « Paiement noté hors de la caisse (décision de Claude, option recommandée, 19/12/2026) : un paiement de facture noté depuis sa fiche ou depuis un rapprochement bancaire, et non à la caisse (virement, chèque reçu par courrier, acompte reçu à distance), n'entre dans aucune caisse personnelle, comme un paiement en ligne : seulement dans la clôture du jour de sa saisie, sous son mode ; la page des relevés le montre à part, « Hors des caisses », par journée, pour que les relevés et l'« Encaissé » de la clôture se recoupent. »
- **Source** : aucune loi ne la fixe. C'est un choix de fonctionnement, que l'éditeur tranche. Il prolonge caisse-et-clotures.md l. 44 et l. 57.
- **Dans le plan K** : aucun changement du plan ne la cite : les notes « Hors des caisses » sous les relevés sont parties avec la réduction (accord entre pages), et l’option légère n’ajoute aucune ligne de relevé.

### R3 · Compteurs, pied et total d'une liste (QM118, QM125)

- **Avant le 19/12/2026** :
  - ecrans.md l. 33 charge les lignes de la période d'une liste et fait filtrer, chercher et changer de page sans appeler le serveur.
  - developpement.md l. 36 lit une liste par pages.
  - Aucune règle ne dit ce que comptent les tuiles, l'onglet actif, le pied et le total d'une liste filtrée ou mise en pages. Les images se contredisent sur ce point : F6.12 et E6.2-factures-nature-et-recherche.
- **Écrite** : ecrans.md l. 106, au commit 23c780f5 (relue) ; le fichier compte 31 209 caractères, sous 40 000.
- **Ligne écrite** : « Compteurs d'une liste (décision de Claude, option recommandée, 19/12/2026) : les tuiles au-dessus d'une liste suivent sa période, jamais sa recherche ni ses filtres, et ne sont marquées choisies que si rien d'autre ne filtre la liste ; l'onglet actif, le pied (« de 1 à 25 sur N ») et le total de la liste comptent toutes ses lignes filtrées de la période, jamais la seule page montrée. »
- **Source** : aucune loi. Elle découle de ecrans.md l. 33 et de developpement.md l. 36 : le total d'une liste lue par pages se lit en base, sur toute la période filtrée.
- **Dans le plan K** : l’option légère du plan K l’applique à chaque liste du lot K1 (période, tuiles, onglet, pied et total suivent les seules lignes montrées ; la tuile « Ventes » ne se marque plus choisie sur E9.3 et E6.2-factures-nature-et-recherche) : 142 changements la citent.

### R4 · Suites du registre signé (QM127)

- **Avant le 19/12/2026** :
  - caisse-et-clotures.md l. 76 signe le contenu du ticket Z, « séquences comprises », au journal des événements.
  - caisse-et-clotures.md l. 66 cite la loi.
  - Aucune règle ne dit quelles suites tient le registre signé, ni comment sa liste les montre. Les images E6.8 montrent six suites.
- **Écrite** : caisse-et-clotures.md l. 155, au commit 23c780f5 (relue) ; le fichier compte 37 294 caractères, sous 40 000.
- **Ligne écrite** : « Registre signé (décision de Claude, option recommandée, 19/12/2026) : il tient six suites, chacune numérotée sans trou et chaînée par l'empreinte de sa ligne précédente : tickets, factures, avoirs, paiements, clôtures, événements ; sa liste les montre ensemble, dans l'ordre de leurs horodatages, et son pied compte la somme des six. La loi (CGI, art. 286, I, 3° bis ; CIBS, art. L. 216-40) demande l'inaltérabilité, la sécurisation, la conservation et l'archivage, pas un nombre de suites. »
- **Source** : CGI, art. 286, I, 3° bis, et CIBS, art. L. 216-40, tels que les cite caisse-et-clotures.md l. 66. La loi demande l'inaltérabilité, la sécurisation, la conservation et l'archivage, et non un nombre de suites : les six suites sont un choix, que l'éditeur tranche. Sans cette ligne, le code suivrait l'image E6.8.
- **Dans le plan K** : registres du lot K1 (E6.8-registre-attestation-et-archives, E6.8-registre-chaine-rompue, E26.5-liste-registre-telephone) : séquences du 03/12 renumérotées dans leurs suites ; 3 changements la citent (K167, K172, K177).

### R5 · Ventes faites hors de PILIQI après l'arrivée de la société (QM138)

- **Avant le 19/12/2026** :
  - charges-et-tva.md l. 118 traite la seule période de l'arrivée (estimation « partielle »).
  - tva-exigible-et-regimes.md l. 30 réserve le lettrage du cabinet aux ventes faites hors de PILIQI.
  - declaration-de-tva.md l. 57 fait reprendre à la CA3 les montants enregistrés.
  - Aucune règle ne dit comment se fait et se montre la CA3 d'une période d'après l'arrivée où la société vend encore hors de PILIQI. Le cas est courant : aucune vente réelle n'a lieu dans PILIQI avant la validation de la société (CLAUDE.md, rappels). Dans l'exemple, la société est arrivée le 06/01/2027 et a fait sa première vente dans PILIQI le 20/03/2027.
- **Écrite** : declaration-de-tva.md l. 74, au commit 23c780f5 (relue) ; le fichier compte 23 257 caractères, sous 40 000.
- **Ligne écrite** : « Ventes faites hors de PILIQI après l'arrivée (décision de Claude, option recommandée, 19/12/2026) : pour une période où la société, déjà dans PILIQI, vend encore hors de PILIQI (avant sa validation ou sa première vente dans PILIQI), la page « TVA » marque l'estimation « partielle », comme pour la période de l'arrivée (charges-et-tva.md) ; la CA3 que prépare le cabinet lié reprend aussi les écritures de ces ventes qu'il a saisies et lettrées, et une phrase grise sous les déclarations de l'année dit d'où viennent ses montants ; sans cabinet lié, la CA3 se note. La CA3 déclare toutes les opérations de la période (CGI, art. 287, 1 ; article du CIBS relu au lot qui le code). »
- **Source** : la CA3 déclare toutes les opérations de la période (CGI, art. 287, 1 ; article du CIBS relu au lot qui le code). Elle s'appuie aussi sur tva-exigible-et-regimes.md l. 30 et sur declaration-de-tva.md l. 52.
- **Dans le plan K** : aucun changement du plan ne la cite : aucune page du plan ne montre la CA3 d’une période où la société vendait encore hors de PILIQI.

### R6 · Échéance de la CA3 dans « Trésorerie » (QM199)

- **Avant le 19/12/2026** : comptabilite.md l. 105 montre dans « Trésorerie » « la TVA estimée par `TvaDeLaPeriode` et les échéances que PILIQI connaît (la CA3, au jour saisi) ». La règle ne dit pas quel montant porte l'échéance quand le cabinet lié a déjà préparé la CA3 : sa ligne 32 en euros, ou l'estimation. Les images se contredisent : F10.3 montre l'estimation arrondie, E10.4 la CA3.
- **Écrite** : comptabilite.md l. 111, au commit 23c780f5 (relue) ; le fichier compte 36 491 caractères, sous 40 000.
- **Ligne écrite** : « Trésorerie et CA3 (décision de Claude, option recommandée, 19/12/2026) : l'échéance « TVA de [mois] (CA3) » montre la ligne 32 de la CA3 que le cabinet lié a préparée, dès qu'elle existe, sinon l'estimation de `TvaDeLaPeriode` arrondie à l'euro ; la ligne « TVA de [mois] (estimation) » montre toujours l'estimation, en centimes, charges à valider comprises. »
- **Source** : aucune loi. Elle découle de comptabilite.md l. 105, de declaration-de-tva.md l. 66 et l. 68 à 71, et de charges-et-tva.md l. 97.
- **Dans le plan K** : N10.7-tresorerie-semaines-a-venir (lot K3) : l’échéance « TVA de novembre » de la semaine 4, 17 018,00 €, ligne 32 de la CA3 préparée par le cabinet lié ; le changement K283 la cite.

## 2. Décisions de l'étude déjà écrites dans les règles

| Décision de l'étude | Règle écrite (relue) |
|---|---|
| QM136 · lignes E1 (exportations) et F2 (livraisons intracommunautaires) de la CA3 | declaration-de-tva.md l. 63 |
| QM191 · CA3 en euros : chaque ligne arrondie une fois, totaux = sommes des lignes arrondies, 28 = 16 − 23 (juillet 10 228 €, août 9 177 €, F10.10 11 262 €) | declaration-de-tva.md l. 66, l. 68 à 71 |
| Échéance « vers le JJ », jamais un jour fixe | declaration-de-tva.md l. 34 |
| QM190 · télérèglement de la ligne 32, 32 = 28 | declaration-de-tva.md l. 49 et l. 66 |
| QM193 · TVA d'un service exigible à son encaissement ; compte 44585 | tva-exigible-et-regimes.md l. 19 ; comptabilite.md l. 57 |
| Estimation avec les pièces en attente (11 242,73 €) | charges-et-tva.md l. 97 |
| TVA autoliquidée due et déductible à la fois | charges-et-tva.md l. 78 |
| TVA déductible = TVA de la pièce du fournisseur (base de R1) | charges-et-tva.md l. 70 |
| QM115 · avoirs dans les grands totaux ; réel (avoirs en moins) et absolu (avoirs en plus) | caisse-et-clotures.md l. 49 et l. 68 |
| QM116 · un paiement compte dans la clôture du jour de sa saisie | caisse-et-clotures.md l. 57 ; paiements-et-avoirs.md l. 21 |
| QM120 · paiement en ligne : dans la clôture, mode « Paiement en ligne », hors des caisses, jamais une vente | caisse-et-clotures.md l. 44, l. 57, l. 68 ; integrations-et-paiement-en-ligne.md l. 17 |
| QM123 · ticket transformé : avoir d'annulation et facture dans la clôture du jour du geste | caisse-et-clotures.md l. 61 |
| QM130 · un ticket Z chaque jour, dimanches compris | caisse-et-clotures.md l. 47 |
| QM128 · base de l'e-reporting = net des ventes aux particuliers de la clôture | caisse-et-clotures.md l. 51 et l. 81 |
| QM128 · date d'obligation (PME : 01/09/2027) et rattrapage depuis cette date, rien avant | facture-electronique.md l. 17 et l. 101 ; taille de l'entreprise choisie par la société : societe-et-etablissements.md l. 73 |
| QM133 · paiements de particuliers pour des services, par jour d'encaissement | facture-electronique.md l. 56 |
| QM134 · catégories TNT1 (export) et TMA1 (marge) | facture-electronique.md l. 88, l. 98 et l. 99 ; territoires-et-ventes-hors-de-france.md l. 61 ; caisse-et-clotures.md l. 52 |
| Pas d'espèces au-delà de 1 000,00 € TTC (règle qui a servi à QM137, retirée) | paiements-et-avoirs.md l. 26 |
| Libellé du mois d'une liste = période de ses lignes (« Mois : Décembre 2027 » au-dessus des écritures du 03/12) | ecrans.md l. 33 |

## 3. Décisions de l'étude qui ne sont que des données d'exemple (aucune règle)

Ces questions fixent des montants, des dates, des noms ou des historiques. Depuis le 19/12/2026, ils ne s'accordent plus d'une page à l'autre (nouveau-piliqi.md l. 41) :
- QM119, QM121, QM122, QM124, QM126 ;
- QM131, QM132, QM135, QM139 (voie 2) ;
- QM192, QM194, QM196 (abandonnée), QM197, QM198.

Il n'y a rien à y écrire pour le code.

QM137 est retirée : FAC-PAR-2027-000321 est payée par virement le 24/11/2027, comme le disent la l. 128 des données fixes et N10.6.
