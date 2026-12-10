# Étude de complétude · partie 10 : charges, TVA de la société, crédit de TVA, banque de la société

Faite le 10/12/2026 sur la maquette de la branche `claude/sauvegarde-maquette-cahier` (lue sans rien modifier) :

- les écrans de la partie (`PARTIES-ET-ECRANS.md`) : 002 et 041 « Charges de l'établissement », 080 « Charges », 081 « TVA », 082 « Trésorerie », 083 « Impôts et taxes », 087 « Achats et dépenses », 092 « Banque » ; images vues : 002, 080, 081, 082, 083, 087, 092 ; 041, même écran que 002 dans un autre établissement, lu par son code ;
- leur code : `maquette/demo/app-real2.js` (`pgCharges`, la page réelle, qui remplace celle de `app-fin3.js`, chargée avant elle), `app-fin3.js` (`pgTva`), `app-fin2.js` (`pgTreso`, `pgImpots`, `mcBank`, `tvaClient`), `app-soc.js` (`socAchats`, `socBanque`, `socBkState`), `app-etab.js` (route des charges de l'établissement) ;
- `cahier/2-base-de-donnees` : `partie-10-charges-et-tva.md`, `charges.md`, `lignes_de_charge.md`, `pieces_de_charge.md`, `types_de_charge_de_la_societe.md`, `credits_de_tva.md`, `remboursements_credit_tva.md`, `regimes_tva_societe.md`, `partie-11-banque-de-la-societe.md` (`connexions_bancaires`, `comptes_bancaires_societe`, `operations_bancaires`), `releves_bancaires.md`, `rapprochements_bancaires.md`, `declarations_fiscales.md`, `valeurs_declaration.md` ;
- `cahier/4` : S15, S16, S18, S19, R4, R12, R14, R19 à R22, R35, R37, R60, D3, D11 ; `cahier/5`, lots L34, L35, L36 et L57 ;
- les règles, lues en entier : `CLAUDE.md`, `charges-et-tva.md` (relue après sa dernière modification), `tva-exigible-et-regimes.md`, `prix-et-tva.md`, `prix-et-tva-des-achats.md`, `hebergement-chantiers-location.md`, `comptabilite.md`, `nouveau-piliqi.md` ; lues par recherche ciblée sur les charges, la TVA de la société, la banque et leurs lectures : `achats-et-stock.md`, `paiements-et-avoirs.md`, `societe-et-etablissements.md`, `territoires-et-ventes-hors-de-france.md`, `cabinets.md`, `comptes-et-equipe.md`, `tableau-de-bord.md`, `emails-audit-fichiers.md`, `facture-electronique.md`, `ecrans.md`, `isolation-et-lectures.md`, `outillage.md`, `developpement.md` ;
- les études des parties 3 (E3.10, F3.4, F3.15, D9), 4 (E4.12, F4.1), 5 (E5.13, F5.5, F5.12), 7 (N7.8, N7.9), 8 et 9 (D1, D5, E9.7), citées sans les refaire.

Les numéros d'écrans sont ceux de la galerie (`PARTIES-ET-ECRANS.md`), comme dans les études précédentes.

Repères utilisés dans tout le texte :

- M10.1 à M10.45 : manques ;
- D1 à D4 : décisions de droit de cette étude, à numéroter dans `cahier/4` par le coordinateur ; « cahier/4 · R14 » : une entrée existante ; « D9 de l'étude de la partie 3 » : une décision d'une autre étude ;
- Q10.1 à Q10.4 : questions pour l'éditeur ;
- N10.1 à N10.5 : nouveaux écrans ; E10.1 à E10.7 : écrans existants analysés ; F10.1 à F10.13 : défauts ;
- C1 à C5 : contradictions ;
- [S1] à [S11] : sources (section 8).

« Société » désigne l'entreprise cliente de PILIQI, « établissement » chacun de ses SIRET. « Comptable » désigne, comme dans `charges-et-tva.md`, le cabinet lié ou l'expert-comptable déclaré. La partie couvre les charges, la TVA de la société (CA3, crédit, report, remboursement, prorata), les pages « Trésorerie », « Impôts et taxes » et « Achats et dépenses » de l'espace de la société, et la banque de la société (point discuté D11 de `PARTIES-ET-ECRANS.md` : la partie 11 n'y ajoute que l'affectation comptable de chaque opération). Les onglets « Charges », « TVA » et « Banque » des dossiers du cabinet restent aux parties 14, 16 et 17 (points D19 et D20).

## 1. En bref

**La partie a ses règles de fond : les charges, leur circuit, la TVA de chaque période, le report du crédit, le crédit de départ, le circuit de la CA3, la CA3 notée, le prorata. Il lui manque surtout le rangement de la CA3 tel que la notice de 2026 l'impose : les avoirs et les retards n'ont pas de ligne, aucune charge ne dit si elle est une immobilisation ni de quelle autoliquidation elle relève, et la ligne 26 n'a d'écran nulle part. La banque de la société n'a aucune source tant qu'aucun service extérieur n'est accepté, alors que la comptabilité « Tenue par mon cabinet » exige son partage. Les écrans 080 et 081 sont beaux et presque complets pour une société simple, mais montrent deux estimations différentes de la même TVA, une CA3 en centimes « calculée depuis la comptabilité », et des pourcentages de déduction plus pauvres que la règle.**

- **45 manques :** droit 16, besoins des professionnels 7, écrans et états 9, pour le lot du code 13.
- Les plus lourds :
  - la CA3 range chaque montant sur sa ligne de la notice de 2026, avoirs et retards compris, sans jamais de montant négatif (M10.2 à M10.5, D1, D2, C3) ;
  - la nature de l'autoliquidation d'une charge, qui choisit ses lignes A2, A3, B2, B4 et 17 (M10.6, M10.7, D3) ;
  - les immobilisations, la ligne 19 et leur régularisation sur cinq ou vingt ans dans une société mixte (M10.1, M10.12, Q10.1) ;
  - la banque sans service extérieur : import des relevés et rapprochement avec les paiements, les charges et les CA3 (M10.17 à M10.19, Q10.2, C4) ;
  - l'isolation : les charges, la banque, les CA3 notées et les remboursements manquent à la liste des données de la société (M10.40).
- 4 décisions de droit :
  - D1 : les lignes de la CA3 que PILIQI remplit, une par une, d'après la notice de 2026 ;
  - D2 : avoirs, contre-passations, avoirs fournisseur et retards sur la CA3 (B5, F8, 15, 21, 2C, 5B), jamais de montant négatif ;
  - D3 : la nature de l'autoliquidation d'une charge, et le bien acheté dans l'Union, qui est une acquisition intracommunautaire ;
  - D4 : retard de dépôt ou de paiement : ce que PILIQI dit (intérêt de 0,20 % par mois, majorations de 10 % et de 5 %), sans jamais le calculer.
- Compléments de `cahier/4` : R14 (ligne 15), R21 (seuils, janvier, perte de la qualité de redevable), R60 (ligne 21), S18 (ligne de la livraison assimilée des cadeaux, hôtel du personnel), S19 (fournisseur qui a opté pour les débits).
- 4 questions pour l'éditeur, avec mon choix par défaut :
  - Q10.1 : une case « Immobilisation » sur la ligne de charge, ligne 19, et la régularisation d'une société mixte listée sans être calculée (a) ;
  - Q10.2 : la banque par import de relevés, sans service extérieur, avec un rapprochement qui propose et ne crée rien (a) ;
  - Q10.3 : « Trésorerie » et « Impôts et taxes » ne gardent que ce que PILIQI tient ; l'impôt sur les sociétés et la CFE passent aux missions du cabinet (a) ;
  - Q10.4 : « Reprendre une charge du mois précédent », comme nouvelle charge avec sa propre pièce (a).
- 5 nouveaux écrans : « Noter une CA3 », « Remboursement du crédit de TVA », « Prorata de déduction », « Mes notes de frais », « Banque de la société » avec relevés et rapprochement.
- Écrans existants : 7 entrées analysées pour 8 écrans (images 002, 080, 081, 082, 083, 087 et 092 vues ; 041 lue par son code) : 7 incomplètes.
- 13 défauts, dont deux estimations de la TVA de novembre et deux ventilations de sa TVA déductible (F10.3), la CA3 en centimes (F10.1), « calculée depuis la comptabilité » (F10.2), aucun cadeau jamais déductible (F10.9), un dépôt-vente au nom du déposant contraire à la règle (F10.11) et une autoliquidation dite « sans effet » sur la TVA à payer (F10.13).
- 5 contradictions : le fondement de l'autoliquidation à l'importation (C1), les charges de Saint-Martin (C2), les lignes de taux nettes des avoirs (C3), le partage de la banque sans banque (C4), les totaux des charges de « Toute la société » (C5).
- Ce qui reste incertain :
  - les numéros de lignes de la notice de 2027, pas encore publiée le 10/12/2026 : D1 et D2 se relisent au lot qui les code ;
  - les articles du CIBS en vigueur au 01/01/2027 (livre de la TVA) : absents de l'édition du 05/12/2026 qu'on peut lire, cités d'après `cahier/4` · S18 et D3 ;
  - le seuil de 73 € des cadeaux, lu dans l'arrêté (« par objet et par an pour un même bénéficiaire »), le cumul par bénéficiaire lu seulement en résumé ;
  - l'hôtel du personnel en déplacement, que la maquette dit non déductible et que la règle ne nomme pas (complément de S18) ;
  - la durée de 180 jours du consentement bancaire, lue en résumé ;
  - qui note la décision d'un remboursement (N10.2) : proposition de cette étude, aucune règle ne le dit ;
  - la compensation d'un avoir du mois même de sa vente sur la ligne de son taux, que D2 laisse au professionnel.

## 2. Ce qui est complet

Ce que les règles décident et que la maquette dessine déjà, au moins pour une société au réel normal avec un cabinet lié.

| Point | Où c'est décidé | Où c'est dessiné | Conformité |
|---|---|---|---|
| Page « Charges » de la société et « Charges de l'établissement », totaux de l'année, grille type × mois, liste du mois | `charges-et-tva.md` | 080, 002, 041 | Conforme, hors F10.8, F10.9 et le mot « magasin » (F3.4, F4.1, F5.12) |
| Circuit d'une charge : à valider, pièce sans chiffres, renvoyée, validée | `charges-et-tva.md` | 080, 002 (pastilles, « Écrire les chiffres ») | Conforme |
| Qui ajoute, qui valide (personne de la société ne valide) | `comptes-et-equipe.md`, `charges-et-tva.md` | 080 (« À valider par le cabinet », « Validée par le cabinet ») | Conforme |
| Mois de TVA proposé : pièce pour un bien, paiement pour un service | `charges-et-tva.md` | `moisPropose` (app-real2.js) | Conforme, hors le fournisseur qui a opté pour les débits (complément de S19) |
| Carburant d'un véhicule de tourisme à 80 %, véhicule utilitaire à 100 % | `charges-et-tva.md` ; CGI 298, 4 [S3] | 080, 002 (« 16,80 € sur 21,00 € ») | En partie : ni GPL, ni carburéacteur, ni électricité (F10.9) |
| TVA du mois réelle et estimée, avec les charges à valider | `tva-exigible-et-regimes.md` | 080 (« La TVA du mois ») | En partie : F10.3 |
| Seul le comptable et le propriétaire voient la TVA à payer ; le responsable, la TVA de ses charges | `comptes-et-equipe.md`, `charges-et-tva.md` | 002 (« Les seules charges que vous voyez ») | Conforme |
| Crédit de TVA de départ, refusé s'il est positif | `charges-et-tva.md` | 081 (bloc « Votre crédit de TVA ») | Conforme |
| Report du crédit, ligne 22 depuis la ligne 27 | `charges-et-tva.md` ; notice, ligne 27 [S1] | 081 (ligne 22), 080 (tableau du report) | Conforme |
| Circuit de la CA3 avec un cabinet lié, accord du propriétaire | `charges-et-tva.md`, `cabinets.md` | 081 (six étapes, « Donner mon accord ») | Conforme, hors l'échéance (F3.15) |
| Lignes de taux de la CA3 par territoire | `charges-et-tva.md` ; notice, lignes 08 à T6 [S1] | 081 (08, 9B, 09, 10, 11) | Conforme pour les taux montrés ; F10.1 pour l'arrondi |
| Fin du régime simplifié, CA3 trimestrielle à 1 000 000 € | `tva-exigible-et-regimes.md` | `pgTva` (« régime simplifié supprimé au 1er janvier 2027 ») | Conforme |
| Pièces des charges dans le téléchargement par période | `emails-audit-fichiers.md` | 080 (« Télécharger ») | Conforme |
| Doublons charge et achat dans « Achats à vérifier » | `tableau-de-bord.md`, `achats-et-stock.md` | N5.9 de l'étude de la partie 5 | Dessiné dans cette étude-là |

## 3. Ce qui manque

Chaque manque dit ce qui manque, puis où l'étude le traite.

### 3.1 Droit

- **M10.1 · Aucune charge ne dit qu'elle est une immobilisation.** La notice sépare la TVA déductible des « biens constituant des immobilisations » (ligne 19) de celle des « autres biens et services » (ligne 20), chacune arrondie à l'euro [S1]. Ni `charges` ni `lignes_de_charge` n'ont de quoi le savoir, et la règle ne nomme jamais la ligne 19 ; 081 la montre pourtant à 3 700,00 €. → D1, Q10.1.
- **M10.2 · La CA3 de la règle ne range que les ventes par taux, la marge, les débours et la sous-traitance.** Restent sans ligne : la cession d'un bien d'investissement (case « Cession d'un bien d'investissement de la société » de la ligne de vente, `societe-et-etablissements.md`) et la livraison assimilée d'un cadeau (A2), les services achetés à un prestataire non établi en France (A3), les acquisitions intracommunautaires (B2, 17), les achats autoliquidés de l'article 283-1 (B4), les importations (A4, I1 à I6, 24), les exportations (E1), les opérations exonérées, la part hors marge et les services rendus à un preneur établi à l'étranger (E2), les livraisons intracommunautaires (F2), la taxe des ventes à Monaco (18), le coefficient de taxation de la société mixte (22A), les anciens taux (13), et les totaux 16, 23, 25, 28 et 32 [S1]. → D1.
- **M10.3 · Les avoirs des clients et les contre-passations n'ont pas de ligne.** La notice range les avoirs consentis aux clients en B5 (base) et leur TVA en ligne 21, « dont régularisation de TVA collectée », sans changer les autres lignes du cadre A et « ne pas mentionner de montants négatifs » ; de même la TVA d'un chèque impayé sous le paiement d'après les encaissements, et celle d'une vente impayée ou annulée [S1]. La règle met chaque base sur « la ligne de son taux », nette des avoirs. → D2, C3.
- **M10.4 · L'avoir d'un fournisseur n'a pas de ligne.** La « réception de factures d'avoirs des fournisseurs » est un reversement en ligne 15, comme la variation du pourcentage de déduction et la déduction opérée à tort [S1]. La règle réduit la TVA déductible du mois de la note (cahier/4 · R14), sans dire la ligne. → D2, complément de R14.
- **M10.5 · Les retards n'ont pas leur ligne.** `tva-exigible-et-regimes.md` reporte un montant tardif sur la déclaration en cours, « sur la ligne que sa notice donne aux régularisations, relue au lot ». La notice de 2026 donne : 5B pour une insuffisance (TVA due oubliée), 2C pour un excédent, 21 pour une déduction omise depuis le 1er janvier de la deuxième année précédente, avec, pour 2C et 5B, la nature de l'erreur, la déclaration concernée et le calcul dans le cadre réservé à la correspondance [S1]. → D2.
- **M10.6 · Une charge autoliquidée ne dit pas de quelle autoliquidation elle relève.** `charges` n'a que `fournisseur_hors_france` ; la règle autoliquide « fournisseur établi hors de France, ou sous-traitant ». Or chaque cas a ses lignes : service d'un prestataire non établi (A3), bien ou service de l'article 283-1 (B4), bien expédié depuis l'Union (B2 et 17), sous-traitance (A2). Une TVA autoliquidée non déclarée coûte une amende de 5 % des droits à déduction non déclarés (CGI 1788 A, 4) [S3]. → D3.
- **M10.7 · Un bien acheté à un fournisseur de l'Union et saisi en charge est une acquisition intracommunautaire.** Sa TVA est exigible au plus tard le 15 du mois qui suit la livraison, sur la ligne B2 et la ligne 17 (`achats-et-stock.md` le dit pour les marchandises, pas pour une charge) ; elle entre aussi dans l'e-reporting « in » (`facture-electronique.md`). → D3.
- **M10.8 · Le fournisseur qui a opté pour les débits.** Le droit à déduction naît quand la taxe devient exigible chez le fournisseur (CGI 271, I, 2) [S3] : pour un service dont la facture porte « Option pour le paiement de la taxe d'après les débits » (ann. II, 242 nonies A, 11° bis) [S4], c'est le mois de la facture, pas celui du paiement. La règle propose toujours le mois du paiement pour un service. → complément de S19.
- **M10.9 · La TVA collectée sur les cadeaux déjà déduits n'a pas de ligne.** cahier/4 · S18 laisse la ligne « non vérifiée ». La notice range les livraisons à soi-même imposables en A2 [S1], leur taxe sur la ligne de leur taux. → complément de S18.
- **M10.10 · Le remboursement du crédit n'a ni seuil ni période.** Au réel normal, une demande dès 760 € sur une CA3 de janvier à novembre ou des trois premiers trimestres ; 150 € pour la demande annuelle, au titre de décembre ou du quatrième trimestre, déposée en janvier (ann. II, 242-0 C) ; le crédit demandé ne s'impute plus (242-0 E) ; une société qui perd la qualité de redevable peut demander tout son crédit (242-0 G) [S1], [S4]. Rien de cela dans la règle ni dans `remboursements_credit_tva`. → complément de R21, N10.2.
- **M10.11 · Le retard de dépôt ou de paiement n'est dit nulle part.** La règle dit seulement « que des intérêts de retard peuvent être dus ». Intérêt de 0,20 % par mois depuis le premier jour du mois qui suit l'échéance (CGI 1727, III et IV), majoration de 10 % pour un dépôt tardif (1728), de 5 % pour un paiement tardif, sauf quand le dépôt tardif s'accompagne du paiement de tous les droits (1731, 2) [S3]. → D4.
- **M10.12 · La régularisation des immobilisations d'une société mixte.** Pour un bien immobilisé, la taxe déduite se régularise chaque année pendant cinq ans (vingt pour un immeuble), avant le 25 avril de l'année suivante, sauf si l'écart des coefficients n'excède pas un dixième (ann. II, 207, II) [S4]. La règle régularise chaque ligne une fois, au prorata définitif. → Q10.1.
- **M10.13 · Les charges de Saint-Martin ne donnent pas ce que demande l'état de la TGCA.** L'état reprend « les achats et charges auprès de fournisseurs établis hors de Saint-Martin, HT et taxe de leurs pièces » (art. 263, 5, b) ; mais une charge de Saint-Martin se saisit « sans TVA », la taxe de sa pièce entrant dans son montant. → C2.
- **M10.14 · Le fondement de l'autoliquidation à l'importation est périmé dans une règle.** `achats-et-stock.md` cite « CGI, art. 1695, II, jusqu'au 31/12/2026 » ; dans l'édition du CGI du 21/11/2026, le II de 1695 est abrogé, et la taxe à l'importation de l'assujetti se déclare sur la déclaration de l'article 287 (293 A) [S3]. → C1.
- **M10.15 · Les taux d'une charge sont ceux de la métropole continentale.** `TAUX_CH` et la contrainte de `lignes_de_charge` n'ont ni 13 % ni 0,9 % (Corse), ni 1,75 % ni 1,05 % (Guadeloupe, Martinique, La Réunion), et mêlent « 0 % » et « sans TVA », que la règle distingue (charge d'un établissement hors des territoires de la TVA). → F10.8.
- **M10.16 · L'hôtel du personnel en déplacement.** La loi exclut « la fourniture à titre gratuit du logement des dirigeants ou du personnel » (ann. II, 206, IV, 2, 2°) [S4] ; la règle dit « logement fourni sans contrepartie », la maquette « Logement ou hôtel des dirigeants et du personnel ». Le sort d'une nuit d'hôtel en déplacement n'est écrit nulle part. → complément de S18.

### 3.2 Besoins des professionnels

- **M10.17 · La banque n'a aucune source.** `outillage.md` soumet l'agrégateur bancaire à l'éditeur (cahier/5, S116) ; tant qu'il n'est pas accepté, aucun relevé n'entre dans PILIQI. Or `comptabilite.md` tient le rapprochement bancaire et exige « le partage de la banque en lecture seule » pour « Tenue par mon cabinet », et le cabinet sait déjà lire des relevés CFONB 120, CAMT.053, OFX et CSV (`releves_bancaires`). → Q10.2, C4.
- **M10.18 · Rien ne relie une opération de la banque à PILIQI.** Un virement reçu « VIR SEPA AGENCE LUMEN F2027-0201 » désigne une facture ; un prélèvement « PRLV SEPA ENERGIE LOCALE EL-2027-118843 » une charge ; « PRLV DGFIP TVA 10/2027 » une CA3 (092). La date d'un virement est le jour où il arrive au crédit du compte (`paiements-et-avoirs.md`) : la banque la donne. → Q10.2, N10.5.
- **M10.19 · Les recettes sans document de PILIQI.** `societe-et-etablissements.md` : « les recettes de l'Assurance maladie arrivent par la banque, où PILIQI les rapproche » ; « Recettes » les montre. Aucune table ni aucun écran ne les tient. → Q10.2.
- **M10.20 · « Trésorerie » et « Impôts et taxes » n'ont pas de règle.** Le plan (L36) et `CONTRADICTIONS.md` (partie 8) le disent : soldes de la comptabilité du cabinet, impôt sur les sociétés estimé, CFE, acomptes. → Q10.3.
- **M10.21 · Les charges qui reviennent chaque mois.** Loyer, téléphone, abonnements : 080 montre une ligne par mois pour chacune, saisie à la main. → Q10.4.
- **M10.22 · Les notes de frais du vendeur n'ont pas d'écran.** La règle donne au vendeur « Charges : déposer mes notes de frais », sans TVA ni validation ; aucune image ne le montre. → N10.4.
- **M10.23 · La société ne sait pas si sa CA3 est payée.** 081 montre « Payée ou crédit », sans date ni rapprochement ; 092 montre le prélèvement « PRLV DGFIP TVA ». → Q10.2, E10.3.

### 3.3 Écrans et états

- **M10.24 · 080 ne saisit pas la nature de chaque ligne.** La nature suit le type de la charge, pour toute la pièce (`natureCh`, `partDeduite`) : ni nature par ligne, ni bénéficiaire d'un cadeau, ni carburant (gazole et essence, GPL et gaz naturel, carburéacteur, électricité ; seule la case « Véhicule utilitaire (100 %) » existe), ni « mixte », ni nature de l'autoliquidation (D3), ni immobilisation (Q10.1). → E10.1.
- **M10.25 · 080 n'a ni l'avoir d'un fournisseur sur une charge, ni tous ses états de société.** Pas de société suspendue (consultation seule) ; parmi les régimes sans TVA, `sansTvaCh` ne connaît que la franchise en base et l'activité exonérée, pas le remboursement forfaitaire agricole ; pas d'établissement de Saint-Martin « sans TVA ». « Corriger » (extourne et charge nouvelle) et « Validée par le propriétaire » existent déjà dans le code. → E10.1.
- **M10.26 · Une société sans cabinet lié ne peut pas noter sa CA3.** La règle le prévoit ; aucun écran (le mot « notée » n'est pas dans la maquette). → N10.1.
- **M10.27 · La ligne 26 n'a aucun écran.** Ni la demande, ni la décision notée et ses parts (cahier/4 · R21). → N10.2, F10.4.
- **M10.28 · Le prorata de la société mixte n'a aucun écran.** Prévisionnel, définitif, confirmation et régularisation (le mot « prorata » n'est pas dans la maquette). → N10.3.
- **M10.29 · 081 n'a qu'un état.** Ni la société au remboursement forfaitaire agricole (liste des encaissements), ni le régime simplifié agricole (déclaration annuelle), ni la page « TVA et TGCA », ni le lien « Ventes dans l'Union » (N7.9 de l'étude de la partie 7), ni les états de E3.10 de l'étude de la partie 3. → E10.3.
- **M10.30 · 081 ne montre ni les lignes de régularisation ni le message du retard.** → E10.3, D2.
- **M10.31 · 092 suppose un cabinet lié et une banque connectée.** Ni l'état sans cabinet, ni plusieurs comptes, ni la fin du consentement de la banque, ni l'import d'un relevé. → E10.7, N10.5.
- **M10.32 · 002 et 041 n'ont pas l'état du vendeur.** Le vendeur qui a « Charges : déposer mes notes de frais » ne voit que les siennes. → N10.4, E10.2.

### 3.4 Pour le lot du code

Principe commun :

- chaque ligne se désigne par son uuid, jamais par son `id` (`isolation-et-lectures.md`) ;
- une action qui reçoit une charge ou un remboursement déjà chargés les relit dans la société active avant toute écriture ;
- une charge validée, une CA3 notée, une décision notée et une opération de banque ne changent plus : on ajoute (extourne, nouvelle note, nouvelle décision) ;
- chaque geste s'inscrit au journal d'audit de la société, avec la valeur avant et après.

| Repère | Table ou colonne | Ce qui manque | Isolation | Unicités | Jeton |
|---|---|---|---|---|---|
| M10.33 | `lignes_de_charge` | `uuid` ; `nature` (liste fermée de la règle, dont les exceptions : véhicule revendu neuf, gardien logé, contrat permanent de transport) ; `carburant` (gazole_essence, gpl_gnv, carbureacteur, electricite) ; `usage` (taxe, exonere, mixte) ; `beneficiaire` (texte, exigé pour un cadeau) ; `immobilisation` (selon Q10.1) ; `pourcentage_deduction` gardé ; contrainte `taux` élargie à 1300, 90, 175, 105, et « sans TVA » distinct de 0 | `BelongsToSociete` ; clé (societe_id, charge_id) | (societe_id, uuid) | — |
| M10.34 | `charges` | `autoliquidation` (aucune, service_hors_france, bien_union, article_283_1, sous_traitance) à la place de `fournisseur_hors_france` (D3) ; pour Saint-Martin, `ht_piece` et `taxe_piece` (C2) | inchangée | inchangées | — |
| M10.35 | `remboursements_credit_tva` | état `annulee` ; parts de la décision (versée, imputée, refusée en la forme, refusée au fond), période qui reprend la part refusée en la forme ; cadence `annuelle` ; contrôle des seuils (760 €, 150 €) ; l'unicité (societe_id, cadence, periode) empêche une nouvelle demande après annulation : la limiter aux demandes non annulées | `BelongsToSociete` | (societe_id, cadence, periode) parmi les non annulées | demande, décision, annulation |
| M10.36 | aucune | table des CA3 notées et copiées (période, lignes 26 et 27, TVA nette due, date de dépôt, accusé, motif d'une nouvelle note, origine : notée ou copiée du cabinet) ; la règle et `isolation-et-lectures.md` la décrivent, `cahier/2` ne l'a pas | `BelongsToSociete` | (societe_id, periode, rang) ; la dernière vaut | CA3 notée (déjà dans `paiements-et-avoirs.md`) |
| M10.37 | aucune | table du prorata (année, prévisionnel ou définitif, numérateur et dénominateur en centimes, confirmé par, régularisations par ligne), citée par le plan (L35, `prorata_deduction`) | `BelongsToSociete` | (societe_id, annee, nature) | prorata prévisionnel (déjà listé) ; confirmation du définitif |
| M10.38 | `regimes_tva_societe` | jour habituel de dépôt de la CA3 (D9 de l'étude de la partie 3, `charges-et-tva.md`) | inchangée | — | — |
| M10.39 | banque | `uuid` sur `comptes_bancaires_societe` et `operations_bancaires` ; selon Q10.2 : relevés importés de la société (format, empreinte, période, soldes), rapprochements (opération, document visé par son établissement et son uuid, montant, qui, quand), recettes sans document | `BelongsToSociete` ; un rapprochement vise un document d'un établissement par (societe_id, etablissement_id) puis (etablissement_id, document_id) ; l'IBAN reste chiffré par la clé de l'application (`iban_chiffre`), seuls ses quatre derniers caractères s'affichent (`iban_fin`) ; selon Q10.2 b ou c, les clés de l'agrégateur sont dans les secrets de l'environnement, jamais dans le dépôt ni en clair dans la base (`developpement.md`, « Sécurité ») | relevé : (societe_id, empreinte) ; opération : (compte, reference_externe) ; un rapprochement actif par opération et par document | import ; rapprochement ; annulation d'un rapprochement |

- **M10.40 · Isolation.** `isolation-et-lectures.md` ne liste parmi les données de la société ni les charges, ni la banque, ni les CA3 notées, ni les remboursements, ni le prorata. Il faut y écrire :
  - les charges et leurs pièces, `BelongsToSociete`, dont le panneau d'un établissement ne lit que celles de cet établissement (et, pour un vendeur, ses seules notes de frais), jamais celles de « Toute la société » ;
  - la banque de la société, lue dans son espace par qui voit les finances (`comptes-et-equipe.md`), jamais dans un établissement ;
  - selon Q10.2, la lecture, pour proposer un rapprochement, des factures, paiements et charges des établissements de la portée de la personne (numéro, date, montant TTC, restant dû), comme les écrans « Ventes » et « Recettes » ; le paiement qui en naît reste un geste de l'établissement, par un compte autorisé à encaisser.
- **M10.41 · Jetons.** À ajouter à la liste de `paiements-et-avoirs.md` : la demande de remboursement notée, sa décision et son annulation ; l'import d'un relevé ; le rapprochement et son annulation ; la confirmation du prorata définitif. Le dépôt d'une note de frais est protégé par l'empreinte de sa pièce.

| Geste | Écran | Jeton | Note |
|---|---|---|---|
| Ajouter une charge, écrire ses chiffres | 080, 002 | non : protégée par son état et par le refus des doublons | Existant |
| Valider, renvoyer, corriger une charge | 080, dossier du cabinet | non : protégée par son état | Corriger = extourne et nouvelle charge |
| Noter une CA3 | N10.1 | oui | Double authentification |
| Noter une demande, une décision, une annulation de remboursement | N10.2 | oui | Journal d'audit |
| Confirmer le prorata définitif | N10.3 | oui | Comptable |
| Déposer une note de frais | N10.4 | non : empreinte de la pièce, comparée aux seules notes du vendeur | Vendeur |
| Importer un relevé | N10.5 | oui | Antivirus, empreinte |
| Rapprocher, annuler un rapprochement | N10.5 | oui | Ne crée aucun paiement |

- **M10.42 · Tâches planifiées** (heure de Paris, jamais entre 2 h et 3 h) :
  - le 1er janvier, pour une société au réel normal dont la dernière CA3 de l'année a une ligne 27 d'au moins 150 €, « À faire » : demande annuelle possible en janvier ;
  - le 1er avril, pour une société mixte, « À faire » : prorata définitif à confirmer et régularisations à déposer avant le 25 avril ;
  - chaque nuit, la carte « Achats à vérifier » (existe) ;
  - selon Q10.2 b ou c, 15 jours avant la fin du consentement de la banque, « À faire » du propriétaire.
- **M10.43 · `app:verifier-isolation`.** Les tables nouvelles (CA3 notées, prorata, relevés et rapprochements de la société) : `societe_id` non nul, clés composées, aucune clé vers un établissement sans (societe_id, etablissement_id).
- **M10.44 · Concurrence** (groupe `concurrence`) : deux validations de la même charge ; deux notes de la même période de CA3 ; deux décisions sur le même remboursement ; deux rapprochements de la même opération, ou du même paiement par deux opérations ; une charge validée pendant que sa période se note.
- **M10.45 · Aucune table de totaux pour les charges ni pour la TVA.** Les tuiles de l'année et la grille « type de charge × mois » de 080 et 002, comme les cartes de la TVA de 080, 081 et 082, relisent toutes les charges ou tous les montants de la période. `developpement.md` veut des totaux en centimes, écrits dans la même transaction que la charge, la validation, l'extourne ou l'avoir qui les change, et lus par l'écran ; il veut aussi que chaque table de totaux soit une table d'établissement, alors que les charges de « Toute la société » n'en ont pas. Proposition : `totaux_charges_mois` (société, établissement ou « Toute la société », type, mois, état, HT, TVA, TVA déductible, en centimes), `BelongsToSociete`, chaque lecture filtrée par la portée de la personne ; la TVA d'une période déclarée reprend sa CA3, comme le dit la règle. → C5.

Tests à ajouter à ceux du plan (L34, L35) :

- avoir d'un client de 120,00 € TTC à 20 %, émis en mars sur une facture de février déclarée : B5 100 €, ligne 21 20 € dont régularisation 20 €, ligne 08 de mars inchangée ;
- avoir d'un fournisseur de 60,00 € TTC à 20 % sur une charge déduite en février : ligne 15 de 10 € sur la CA3 du mois de la note ;
- virement de 1 200,00 € TTC à 20 % reçu le 28/02, saisi le 20/03 après le dépôt de février : ligne 5B de 200 € en mars, et la mention du cadre de correspondance (exemple de `tva-exigible-et-regimes.md`) ;
- crédit de 759 € en juin : ligne 26 refusée (« Au moins 760 € pour un remboursement en cours d'année ») ; 760 € accepté ; 149 € en décembre refusé, 150 € accepté ;
- charge d'un logiciel de 1 000,00 € HT d'un prestataire irlandais, autoliquidée : A3 1 000 €, ligne 08 200 €, ligne 20 200 € ;
- trois cadeaux de 30,00 € TTC au même client : A2 50 €, ligne 08 10 € (exemple de S18) ;
- isolation : un responsable ne lit jamais une charge de « Toute la société » ; un rapprochement ne propose jamais un document d'un établissement hors de la portée.

Ce que la partie 10 attend des autres parties et leur prépare :

- partie 5 (achats) : les acquisitions et importations validées, au mois de leur exigibilité, pour B2, 17, A4, I1 à I6 et 24 ;
- parties 6 et 7 : les avoirs et contre-passations, avec leur période d'origine, pour B5, F8 et 21 ; les ventes à un client de Monaco, pour la ligne 18 ;
- partie 9 : la répartition des encaissements, la même que l'e-reporting (D5 de l'étude de la partie 9) ; la date de valeur d'un paiement rapproché de la banque ;
- partie 11 : l'affectation comptable de chaque opération de banque et l'écriture de liquidation de chaque CA3 ;
- partie 16 (cabinet) : les relevés importés par la société, lus par le cabinet sous le partage « banque en lecture seule ».

## 4. Décisions de droit

Quatre décisions, là où aucune règle ne tranche, puis les compléments d'entrées existantes. Chaque texte est prêt à copier dans `cahier/4` ; les numéros définitifs sont ceux que le coordinateur leur donne.

### Texte de D1

```markdown
## D1 · Les lignes de la CA3 que PILIQI remplit

**Question.** Sur quelle ligne de la déclaration n° 3310-CA3 PILIQI porte-t-il chaque montant qu'il connaît ?

**Décision de Claude : chaque montant enregistré va sur la ligne que la notice en vigueur lui donne ; PILIQI ne remplit que les lignes qu'il peut justifier par ses pièces, laisse vides les autres et le dit.**

**Pourquoi**

- La règle ne range que les ventes par taux, la marge, les débours et la sous-traitance ; une CA3 qui oublie une autoliquidation coûte une amende de 5 % des droits à déduction non déclarés (CGI 1788 A, 4).
- La notice de 2026 (n° 50449#29) sépare les cadres A (opérations), B (taxe due, taxe déductible, crédit) et les lignes de régularisation ; la TVA déductible de chaque catégorie s'arrondit à l'euro (lignes 19 et 20).

**Ce que PILIQI fait**

1. Cadre A, opérations imposables : A1, le HT des ventes taxables de la période (marge comprise, comme la règle le dit) ; A2, la cession d'un bien d'investissement (case de la ligne de vente), la charge de sous-traitance autoliquidée et la livraison assimilée d'un cadeau ; A3, la charge d'un service d'un prestataire non établi en France ; A4, les importations validées ; B2, les acquisitions intracommunautaires (achats de marchandises et charges de biens, D3) ; B4, les achats autoliquidés de l'article 283-1 ; B5, voir D2.
2. Cadre A, opérations non taxées : E1, les exportations hors de l'Union et vers un département d'outre-mer, détaxe visée comprise ; E2, les lignes exonérées par un motif, la part hors marge, les services rendus à un preneur établi à l'étranger et la vente du sous-traitant ; F2, les livraisons intracommunautaires ; F8, voir D2. E3 reste vide : PILIQI refuse la vente à distance au-delà du seuil (`territoires-et-ventes-hors-de-france.md`).
3. Taxe due : chaque taux sur sa ligne (règle existante) ; les importations sur la ligne I de leur taux (I1 à I6) ; 13, les montants d'un taux qui n'est plus dans la liste datée à la date de la déclaration ; 15, 5B : voir D2 ; 17, la taxe des acquisitions de B2 ; 18, la taxe des ventes à un client établi à Monaco ; 16, le total.
4. Taxe déductible : 19, la TVA déductible des lignes de charge cochées « Immobilisation » (Q10.1) ; 20, toute autre, achats de marchandises compris ; 21 et 2C : voir D2 ; 22, la ligne 27 de la déclaration précédente (règle existante) ; 22A, pour une société mixte, son prorata de l'année, en pourcentage ; 23, le total ; 24, la TVA déductible des importations.
5. Résultat : 25 = 23 − 16 si positif ; 26, la demande de remboursement (N10.2) ; 27 = 25 − 26 ; 28 = 16 − 23 si positif ; 29 reste vide, PILIQI ne calcule aucune taxe assimilée de l'annexe 3310-A, ce qu'une phrase grise dit ; 32 = 28 + 29.
6. Les lignes des produits pétroliers, de l'accise sur les énergies (TD, X, Y, Z, M) et du groupe TVA (AA, AB, Y6) restent vides ; la société qui en relève les remplit elle-même, ce que dit l'aide.
7. Le rangement est une table datée, relue à chaque notice ; celle de 2027 se relit avant le lot qui la code.

**Sources**

- Notice n° 3310-NOT-CA3-SD, n° 50449#29 (impots.gouv.fr, fichier 3310-ca3-sd_5426.pdf), lue le 10/12/2026 : lignes A1 à A5, B2 à B5, E1 à E6, F1, F2, F8, 08 à 13, I1 à I6, 15 à 29, 2C, 2E, 5B, 22A, 32.
- CGI, art. 1788 A, 4 et 293 A (édition du 21/11/2026, codes.droit.org), lus le 10/12/2026.

**État.** Décision prise le 10/12/2026 (étude de complétude de la partie 10). Règles à compléter (`charges-et-tva.md`, « Déclaration de TVA (CA3) »). Maquette à mettre à jour (E10.3). Réponse d'un professionnel : en attente.
```

### Texte de D2

```markdown
## D2 · Avoirs, contre-passations, avoirs fournisseur et retards sur la CA3

**Question.** Où vont, sur la CA3, la TVA rendue à un client, la TVA déduite à rendre et un montant arrivé après le dépôt de sa période ?

**Décision de Claude : jamais un montant négatif sur une ligne ; chaque correction va sur la ligne de régularisation que la notice lui donne, avec sa mention dans le cadre de correspondance.**

**Pourquoi**

- La notice range les avoirs consentis aux clients en B5 (opérations taxées) ou F8 (opérations non taxées), qui « ne doivent pas conduire à modifier les montants figurant aux autres lignes du cadre A », sans « montants négatifs » ; leur TVA en ligne 21, « dont régularisation de TVA collectée ».
- La ligne 21 reçoit aussi la TVA d'un chèque impayé sous le paiement d'après les encaissements et celle d'une vente impayée, résiliée ou annulée ; la ligne 15, le reversement de la TVA déduite à la réception d'un avoir d'un fournisseur ; la ligne 5B, les insuffisances ; la ligne 2C, les excédents ; la ligne 21, une déduction omise depuis le 1er janvier de la deuxième année précédente.
- Pour 2C et 5B, la notice exige dans le cadre réservé à la correspondance la nature de l'erreur, la déclaration concernée et le calcul.

**Ce que PILIQI fait**

1. Les montants d'une période se gardent par événement (vente, encaissement, avoir, contre-passation, achat, charge, avoir fournisseur), avec leur mois d'origine ; la CA3 les additionne par ligne.
2. Tout avoir consenti à un client, sur des biens, une ligne sur la marge ou des services, ne réduit jamais la ligne de son taux : à la date où il minore la TVA selon les règles (`tva-exigible-et-regimes.md`, `prix-et-tva.md`, « Acomptes » ; pour des services, la répartition des encaissements), sa base va en B5 (ou F8 pour une opération non taxée) et sa TVA en ligne 21, au « dont régularisation de TVA collectée ».
3. De même, une part négative de la répartition des encaissements à une contre-passation, ou à l'utilisation sur une autre vente du crédit qu'un avoir a laissé au client : sa base en B5 (ou F8) et sa TVA en ligne 21, au « dont ». Qu'un avoir du mois même de sa vente puisse se compenser sur la ligne du taux reste une question au professionnel.
4. L'avoir d'un fournisseur sur un achat ou une charge, et la régularisation négative du prorata, vont en ligne 15 ; une régularisation positive du prorata, en ligne 21.
5. Un montant tardif (`tva-exigible-et-regimes.md`, « Retard ») va : TVA due en ligne 5B ; TVA déductible en ligne 21, si sa période d'origine n'est pas antérieure au 1er janvier de la deuxième année précédente, sinon nulle part, avec un message ; excédent déclaré, en ligne 2C.
6. L'excédent de la taxe portée à la base × le taux (« Sommes à ajouter », règle existante) va en ligne 5B.
7. Pour chaque montant en 2C ou 5B, PILIQI prépare le texte du cadre de correspondance : « Régularisation de [mois] : [nature], [montant] €, déclaration de [période]. », que le comptable relit.
8. Le message du retard de la page TVA nomme la ligne et le mois d'origine.

**Sources**

- Notice n° 50449#29, lue le 10/12/2026 : lignes B5, F8, 15, 5B, 21, 2C.
- Exemple de `tva-exigible-et-regimes.md` (virement du 28/02 saisi le 20/03) : 200 € en ligne 5B de mars.

**État.** Décision prise le 10/12/2026 (étude de complétude de la partie 10). Règles à corriger (`charges-et-tva.md`, « Elle reprend les montants enregistrés » ; `tva-exigible-et-regimes.md`, « Retard ») : voir C3. Maquette à mettre à jour (E10.3). Réponse d'un professionnel : en attente.
```

### Texte de D3

```markdown
## D3 · La nature de l'autoliquidation d'une charge

**Question.** Quand une charge est autoliquidée, de quel cas relève-t-elle, et qu'est-ce que cela change ?

**Décision de Claude : la charge autoliquidée choisit sa nature dans une liste fermée de quatre cas ; un bien expédié depuis l'Union est une acquisition intracommunautaire, avec son exigibilité.**

**Pourquoi**

- Chaque cas a ses lignes : A3 pour un service d'un prestataire non établi en France (283-2) ; B4 pour un bien ou un service de l'article 283-1, deuxième alinéa ; B2 et 17 pour une acquisition intracommunautaire ; A2 pour la sous-traitance de travaux (283-2 nonies).
- La TVA d'une acquisition est exigible au plus tard le 15 du mois qui suit la livraison (notice, ligne B2 ; règle des achats) ; celle d'un service, au mois de son paiement ou de sa facture selon le cas.
- Une TVA autoliquidée non déclarée est sanctionnée de 5 % des droits à déduction non déclarés (CGI 1788 A, 4).

**Ce que PILIQI fait**

1. « Autoliquidation » se choisit sur la charge parmi : « Service d'un prestataire établi hors de France », « Bien expédié d'un autre pays de l'Union », « Bien ou service situé en France, fournisseur non établi en France » et « Sous-traitance de travaux (la pièce porte « Autoliquidation ») ».
2. Le mois de TVA proposé est : pour un bien de l'Union, le mois de la facture, au plus tard celui qui suit la livraison, comme pour un achat de marchandises ; pour les autres, la règle des biens et des services.
3. La TVA se calcule sur le HT de chaque taux et se déduit selon la nature de la ligne (règle existante) ; les lignes de la CA3 suivent D1.
4. Une charge de bien expédié d'un autre pays de l'Union, ou de service d'un prestataire non établi en France dont la TVA est autoliquidée, entre dans l'e-reporting « in » ; une charge de B4 ou de sous-traitance n'y entre pas (`facture-electronique.md`).
5. En franchise en base, au remboursement forfaitaire agricole et en activité exonérée, la phrase grise existante dit de déclarer soi-même (règle existante).

**Sources**

- Notice n° 50449#29, lignes A2, A3, B2, B4, 17, lue le 10/12/2026.
- CGI, art. 1788 A, 4 (édition du 21/11/2026), lu le 10/12/2026.

**État.** Décision prise le 10/12/2026 (étude de complétude de la partie 10). Règles à compléter (`charges-et-tva.md`, « Ajouter une charge »). Maquette à mettre à jour (E10.1). Réponse d'un professionnel : en attente.
```

### Texte de D4

```markdown
## D4 · Retard de dépôt ou de paiement de la CA3 : ce que PILIQI dit

**Question.** Que dit PILIQI quand une CA3 est déposée ou payée en retard, ou qu'un montant d'une période déjà déclarée arrive ?

**Décision de Claude : PILIQI dit les sanctions et l'intérêt que la loi prévoit, sans jamais les calculer ni les ajouter à la CA3.**

**Pourquoi**

- Intérêt de retard de 0,20 % par mois, compté du premier jour du mois qui suit celui où l'impôt devait être payé jusqu'au dernier jour du mois du paiement (CGI 1727, III et IV, 1).
- Majoration de 10 % pour un dépôt tardif sans mise en demeure, 40 % après (1728, 1).
- Majoration de 5 % pour un paiement tardif, qui ne s'applique pas quand le dépôt tardif s'accompagne du paiement de tous les droits (1731, 1 et 2).
- Le montant dépend de l'échéance propre à la société, que PILIQI ne connaît que par le jour saisi (D9 de l'étude de la partie 3) : il ne peut pas calculer juste.

**Ce que PILIQI fait**

1. Passé le jour de dépôt saisi, sans CA3 déposée, notée ni copiée, l'« À faire » de qui voit la TVA de la société dit, quand l'estimation de la période est une TVA à payer : « CA3 de [période] pas encore déposée : un dépôt tardif entraîne une majoration de 10 % et un intérêt de 0,20 % par mois (CGI, art. 1727 et 1728). » ; pour un crédit ou une TVA nulle, seulement « CA3 de [période] pas encore déposée. », ces majorations et cet intérêt portant sur les droits dus.
2. Sans jour saisi, il ne dit rien de daté.
3. Le message du retard de la page TVA (règle existante) ajoute, pour une TVA due : « Un intérêt de retard de 0,20 % par mois peut être dû (CGI, art. 1727). »
4. Aucun montant de pénalité ni d'intérêt n'entre dans une CA3, une estimation ou une carte.

**Sources**

- CGI, art. 1727, 1728 et 1731 (édition du 21/11/2026, codes.droit.org), lus le 10/12/2026.

**État.** Décision prise le 10/12/2026 (étude de complétude de la partie 10). Règles à compléter (`charges-et-tva.md`, « Déclaration de TVA (CA3) » ; `tableau-de-bord.md`, « À faire »). Maquette à mettre à jour (E10.3). Réponse d'un professionnel : en attente (sans question de droit).
```

### Complément de cahier/4 · R14 (à ajouter à l'entrée existante)

- **Ce que PILIQI fait, nouveau point :** « Sur la CA3, la TVA rendue par l'avoir d'un fournisseur va en ligne 15, au mois de la note, jamais en moins sur la ligne 20 (D2). »
- **Ce sur quoi repose la décision, à compléter par :** « Notice n° 50449#29, ligne 15 : « réception de factures d'avoirs des fournisseurs » (lue le 10/12/2026). »
- **État, à compléter par :** « Complétée le 10/12/2026 (étude de complétude de la partie 10). »

### Complément de cahier/4 · R21 (à ajouter à l'entrée existante)

- **Ce que PILIQI fait, nouveaux points :**
  - « Une demande de remboursement se note sur une CA3 dont la ligne 25 est positive : au moins 760 € au titre d'un mois de janvier à novembre ou d'un des trois premiers trimestres ; au moins 150 € au titre de décembre ou du quatrième trimestre, CA3 déposée en janvier. En dessous, la note est refusée : « Un remboursement demande au moins 760 € en cours d'année, ou 150 € pour l'année, sur la déclaration de décembre ou du quatrième trimestre. » »
  - « Le crédit demandé sort de la chaîne du report dès la note : il ne s'impute plus. »
  - « Une société qui quitte un régime taxé (franchise, remboursement forfaitaire agricole, activité exonérée, fin d'activité) voit, sur sa page TVA, que tout son crédit peut être remboursé, avec le formulaire n° 3519. »
  - « Une demande annulée ne bloque pas une nouvelle demande de la même période (M10.35). »
- **Ce sur quoi repose la décision, à compléter par :** « CGI, ann. II, art. 242-0 A, 242-0 C (I et II), 242-0 E et 242-0 G (édition du 29/07/2026), lus le 10/12/2026 ; notice n° 50449#29, ligne 26 ; impots.gouv.fr, « Comment faire ma demande de remboursement de crédit de TVA ? », modifiée le 15/10/2026, lue en résumé le 10/12/2026 (formulaire n° 3519 au réel normal ; seuil de 760 € dès 2027 pour les anciennes entreprises au régime simplifié). »
- **Questions au professionnel, à compléter par :** « Le délai pour demander un crédit non demandé en janvier (réclamation jusqu'au 31 décembre de la deuxième année, selon des résumés ; LPF non relu) ; la liste des factures jointe à une première demande. »
- **État, à compléter par :** « Complétée le 10/12/2026 (étude de complétude de la partie 10). »

### Complément de cahier/4 · R60 (à ajouter à l'entrée existante)

- **Ce que PILIQI fait, nouveau point :** « La contre-passation d'un chèque impayé, dans une période déjà déclarée ou non, rend sa TVA de services sur la CA3 en ligne 21, au « dont régularisation de TVA collectée », sa base en B5 (D2). »
- **Ce sur quoi repose la décision, à compléter par :** « Notice n° 50449#29, ligne 21 : « la taxe acquittée par les entreprises soumises au paiement de la TVA d'après les encaissements et correspondant à des chèques non provisionnés » (lue le 10/12/2026). »
- **État, à compléter par :** « Complétée le 10/12/2026 (étude de complétude de la partie 10). »

### Complément de cahier/4 · S18 (à ajouter à l'entrée existante)

- **Ce que PILIQI fait, nouveaux points :**
  - « La TVA collectée sur les cadeaux déjà déduits se déclare comme une livraison assimilée : sa base en A2, sa taxe sur la ligne de son taux (D1). »
  - « Le carburant d'une ligne se choisit parmi gazole et essence (80 %), GPL et gaz naturel (50 %), carburéacteur (0 %) et électricité (100 %). »
- **Ce sur quoi repose la décision, à compléter par :** « Notice n° 50449#29, ligne A2 (« autres livraisons à soi-même […] imposables ») ; CGI, ann. IV, art. 28-00 A : « valeur unitaire n'excède pas 73 € toutes taxes comprises par objet et par an pour un même bénéficiaire » (édition du 01/12/2026) ; ann. II, art. 206, IV, 2, 2° à 8° (édition du 29/07/2026) ; CGI, art. 298, 4, 1° (édition du 21/11/2026) : 50 % pour le GPL et le gaz naturel, exclusion des carburéacteurs ; tous lus le 10/12/2026. Le cumul de plusieurs cadeaux au même bénéficiaire sur l'année : lu en résumé (recherche du 10/12/2026), BOFiP non relu. »
- **Questions au professionnel, à compléter par :** « Une nuit d'hôtel d'un salarié en déplacement relève-t-elle de l'exclusion du logement du personnel (la maquette le dit ; la règle ne nomme que le logement fourni sans contrepartie) ? »
- **État, à compléter par :** « Complétée le 10/12/2026 (étude de complétude de la partie 10). »

### Complément de cahier/4 · S19 (à ajouter à l'entrée existante)

- **Ce que PILIQI fait, nouveau point :** « Une charge de services dont la pièce porte « Option pour le paiement de la taxe d'après les débits » se coche « Fournisseur qui a opté pour les débits » : son mois de TVA proposé est celui de la pièce, sans « à confirmer au paiement ». »
- **Ce sur quoi repose la décision, à compléter par :** « CGI, art. 271, I, 2 (« Le droit à déduction prend naissance lorsque la taxe déductible devient exigible chez le redevable ») (édition du 21/11/2026) ; ann. II, art. 242 nonies A, 11° bis (édition du 29/07/2026) ; lus le 10/12/2026. »
- **État, à compléter par :** « Complétée le 10/12/2026 (étude de complétude de la partie 10). »

### Lignes du tableau récapitulatif

```markdown
| D1 | Lignes de la CA3 que PILIQI remplit | Chaque montant sur la ligne de la notice en vigueur (A1 à F8, 08 à 32) ; lignes vides dites ; table datée relue à chaque notice | `charges-et-tva.md` | Décision prise le 10/12/2026 ; règles et maquette à mettre à jour ; réponse en attente |
| D2 | Avoirs, contre-passations, avoirs fournisseur et retards sur la CA3 | Jamais de montant négatif ; B5, F8 et 21 pour les avoirs et contre-passations, 15 pour les avoirs fournisseur, 5B, 21 et 2C pour les retards, avec la mention du cadre de correspondance | `charges-et-tva.md`, `tva-exigible-et-regimes.md` | Décision prise le 10/12/2026 ; règles à corriger (C3) ; réponse en attente |
| D3 | Nature de l'autoliquidation d'une charge | Quatre cas (A3, B2 et 17, B4, A2) ; un bien de l'Union est une acquisition intracommunautaire | `charges-et-tva.md` | Décision prise le 10/12/2026 ; règles et maquette à mettre à jour ; réponse en attente |
| D4 | Retard de dépôt ou de paiement de la CA3 | Messages de l'intérêt (0,20 % par mois) et des majorations (10 %, 5 %), jamais calculés | `charges-et-tva.md`, `tableau-de-bord.md` | Décision prise le 10/12/2026 ; sans question de droit |
```

## 5. Questions pour l'éditeur

Quatre choix de produit ; l'option a est mon choix par défaut.

### Q10.1 · Une charge peut-elle être une immobilisation ?

**Écran changé.** 080 et 002 (ligne de charge), 081 (lignes 19 et 20, N10.3).

**Le contexte.**

- La CA3 sépare la TVA des immobilisations (ligne 19) des autres (ligne 20) ; 081 montre déjà 3 700,00 € en ligne 19.
- Une société mixte régularise la TVA d'une immobilisation chaque année pendant cinq ans (vingt pour un immeuble), avant le 25 avril, sauf écart d'un dixième au plus (ann. II, 207, II).
- La comptabilité (étape 5) tient les immobilisations et leurs amortissements (`comptabilite.md`).

**Les options.**

- **a. Recommandée : une case « Immobilisation » sur la ligne de charge, sans calcul de régularisation.**
  - Conséquences :
    - sa TVA déductible va en ligne 19 (D1), ce que le comptable vérifie à la validation ;
    - dans une société mixte, chaque immobilisation se liste sur la carte du prorata (N10.3), avec « Régularisation annuelle à faire par votre comptable jusqu'en [année] » ;
    - la comptabilité de l'étape 5 reprend la case pour créer l'immobilisation.
- **b. La case, et PILIQI calcule la régularisation annuelle.**
  - Conséquences : un cinquième ou un vingtième par an, depuis le prorata de chaque année ; une table de plus et des tests sur cinq ou vingt ans ; utile aux seules sociétés mixtes.
- **c. Pas de case : toute la TVA déductible va en ligne 20.**
  - Conséquences : la ligne 19 reste vide ; le comptable la corrige hors de PILIQI ; 081 change.

### Q10.2 · Comment la banque de la société entre-t-elle dans PILIQI ?

**Écran changé.** 092 (devient N10.5), 082, « Recettes ».

**Le contexte.**

- Aucun service extérieur n'est accepté, l'agrégateur bancaire compris (`outillage.md`, S116) ; `ecrans.md` n'autorise aucun formulaire vers un autre site.
- « Tenue par mon cabinet » exige le partage de la banque (`comptabilite.md`, C4).
- Le cabinet lit déjà des relevés CFONB 120, CAMT.053, OFX et CSV (`releves_bancaires`, partie 13).
- L'accès par un prestataire d'information sur les comptes demande une authentification forte renouvelée tous les 180 jours (règlement délégué (UE) 2018/389, modifié par le règlement 2022/2360, lu en résumé).

**Les options.**

- **a. Recommandée : la société importe ses relevés, et PILIQI propose les rapprochements sans rien créer.**
  - Conséquences :
    - le propriétaire ou l'administrateur de tous les établissements dépose un fichier CAMT.053, OFX, CFONB 120 ou CSV (antivirus, empreinte, doublon refusé) ;
    - chaque opération se propose contre une facture et son restant dû, une charge ou une CA3, de la portée de la personne (M10.40) ; un virement rapproché d'une facture ouvre le geste « Encaisser » de l'établissement, prérempli à la date de l'opération, par un compte autorisé ;
    - les recettes sans document (Assurance maladie, plateformes) se marquent et vont dans « Recettes » ;
    - le partage « banque en lecture seule » ouvre ces relevés au cabinet ; aucune clé de banque n'existe.
- **b. Attendre l'agrégateur.**
  - Conséquences : rien avant l'acceptation du service ; « Tenue par mon cabinet » impossible jusque-là ; consentement à renouveler tous les 180 jours, rappelé dans l'« À faire » ; les clés de l'agrégateur dans les secrets de l'environnement, jamais dans le dépôt ni en clair dans la base.
- **c. Les deux : l'import d'abord, l'agrégateur quand il sera accepté.**
  - Conséquences : deux sources dans la même table, l'opération gardant sa source ; doublons entre relevé et synchronisation à écarter par la référence de la banque.

### Q10.3 · Que gardent « Trésorerie » et « Impôts et taxes » ?

**Écran changé.** 082, 083.

**Le contexte.**

- Aucune règle ne les décrit (plan L36 ; `CONTRADICTIONS.md`, partie 8).
- 082 lit des soldes de la comptabilité du cabinet ; 083 estime l'impôt sur les sociétés et liste la CFE, l'acompte et la liasse, préparés par le cabinet.
- 083 se contredit (F10.12).

**Les options.**

- **a. Recommandée : ne garder que ce que PILIQI tient.**
  - Conséquences :
    - « Trésorerie » montre le solde de la banque (Q10.2), les espèces des caisses, les factures à encaisser des établissements de la portée, la TVA estimée de `TvaDeLaPeriode`, et les échéances que PILIQI connaît (CA3 vers le jour saisi) ;
    - « Impôts et taxes » ne montre que les échéances notées par la société ou remises par le cabinet lié ;
    - l'estimation de l'impôt sur les sociétés et la CFE passent aux missions du cabinet (partie 18).
- **b. Garder les deux pages telles quelles et écrire leur règle.**
  - Conséquences : un calcul de l'impôt sur les sociétés à tenir à jour chaque année ; des montants que PILIQI ne peut pas vérifier sans la comptabilité de l'étape 5.
- **c. Retirer les deux pages.**
  - Conséquences : la société n'a plus de vue de sa trésorerie ; les échéances restent dans l'« À faire ».

### Q10.4 · Une charge peut-elle se reprendre d'un mois à l'autre ?

**Écran changé.** 080, 002 (menu « ⋯ » d'une charge).

**Le contexte.**

- Loyer, téléphone, abonnements : une charge par mois, chacune avec sa pièce (080).
- Une charge sans pièce ne se valide pas (`charges-et-tva.md`).

**Les options.**

- **a. Recommandée : « Reprendre ce mois-ci » sur une charge.**
  - Conséquences : une nouvelle charge « à valider » avec le type, le fournisseur, l'établissement et les lignes de l'ancienne, au mois choisi, sans pièce ni numéro, que la pièce du mois complète ; un doublon reste refusé.
- **b. Des charges récurrentes créées chaque mois par PILIQI.**
  - Conséquences : une tâche planifiée et une table de plus ; des charges sans pièce qui s'accumulent quand la société oublie.
- **c. Rien de plus.**
  - Conséquences : la saisie reste entière chaque mois.

## 6. Écrans nouveaux à dessiner, analyse des écrans existants et défauts à proposer

Les écrans nouveaux suivent le style des images acceptées : cartes à icône, chiffres mis en avant, puces d'état (« À valider », « Validée », « Renvoyée », « Déposée », « Notée », « Copiée du cabinet », « Demandé », « Accordé », « Refusé », « Annulé », « Prévisionnel », « Définitif », « À confirmer », « Importé », « À rapprocher », « Rapprochée », « Recette sans document »), filtres en pastilles, menu « ⋯ », peu de texte, explications dans les bulles « i », vert dans l'espace de la société, indigo dans le panneau d'un établissement. Les messages entre guillemets entrent au catalogue. Un geste qui ne change que l'affichage (pastille, mois, filtre, « Afficher plus » d'une liste déjà lue) n'appelle jamais le serveur ; les chiffres clés lisent des tables de totaux (M10.45), jamais toutes les charges ni toutes les opérations.

Accès commun :

- La page TVA et ses écrans (N10.1 à N10.3) se montrent au propriétaire, à l'administrateur de tous les établissements et au comptable, jamais à un administrateur d'une sélection d'établissements, à un responsable, à un vendeur ni à un observateur (règle existante) ; la banque (N10.5), « Trésorerie » et « Impôts et taxes » à qui voit les finances de la société (`comptes-et-equipe.md`).
- Aucun écran de la partie, hors 002, 041 et N10.4, ne s'ouvre dans un établissement ; aucun compte d'un cabinet ni l'expert-comptable déclaré n'entre dans un établissement d'un client (`charges-et-tva.md`).
- Une société en franchise en base, au remboursement forfaitaire agricole, en activité exonérée, ou dont aucun établissement n'est dans un territoire de la TVA, ne voit aucune TVA, ni carte, ni ligne, ni zéro (règle existante) ; une société suspendue, résiliée, révoquée ou close lit tout et ne fait plus aucun geste.
- Aucun écran ne désigne une ligne par son `id`, seulement par son uuid. Le mot « établissement » est le seul employé.

### N10.1 · Fenêtre « Noter une CA3 » (partie 10, espace de la société, depuis 081)

- **Accès.** Propriétaire, et expert-comptable déclaré qui voit la TVA de la société, avec la double authentification (règle existante) ; une société avec un cabinet lié ne la voit que pour une période finie avant la levée d'une suspension (règle existante).
- **Contenu.**
  - Période : la liste des périodes finies du rythme en vigueur, sans CA3 déposée ni copiée ; une période déjà notée se choisit pour une nouvelle note, avec un motif obligatoire.
  - À côté, en lecture : l'estimation de PILIQI pour la période (TVA due, déductible, crédit reporté), pour comparer.
  - Champs : TVA nette due (ligne 28) ou crédit (ligne 25), puis, pour un crédit, remboursement demandé (ligne 26) et crédit à reporter (ligne 27), en euros entiers ; date de dépôt ; accusé de réception de la DGFiP (PDF, contrôlé comme une pièce).
- **Boutons.** « Noter la CA3 » (double authentification) ; « Annuler ».
- **États.**
  - TVA due et crédit saisis ensemble : « Une déclaration a soit une TVA à payer, soit un crédit : pas les deux. »
  - Lignes 26 et 27 dont la somme n'égale pas la ligne 25 : « Le remboursement demandé et le crédit à reporter font ensemble le crédit de la déclaration. »
  - Ligne 26 sous son seuil : message du complément de R21.
  - Date de dépôt avant la fin de la période : « Une CA3 se dépose après la fin de sa période. »
  - Écart avec l'estimation : la note s'enregistre, et l'écart s'affiche sur 081 (règle existante).
  - Nouvelle note : « La dernière note vaut ; l'ancienne reste dans l'historique. »

### N10.2 · « Remboursement du crédit de TVA » (partie 10, espace de la société ; fiche ouverte depuis la ligne 26 de 081)

- **Accès.** Lecture : qui voit la TVA de la société. « Noter la décision » : le propriétaire et le comptable qui a « Charges : voir, ajouter, saisir et valider », comme pour le crédit de départ (proposition de cette étude, aucune règle ne nomme qui note la décision).
- **Contenu.**
  - La demande : période, montant de la ligne 26, CA3 qui la porte (déposée, notée ou copiée), formulaire n° 3519 joint, état.
  - La décision notée : date, pièce de l'administration, parts (versée, imputée sur une dette fiscale, refusée en la forme, refusée au fond), période qui reprend la part refusée en la forme (cahier/4 · R21).
  - L'historique : les demandes annulées quand la ligne 26 de leur période a changé, barrées, avec leur décision.
  - Bulle « i » : les seuils (760 € en cours d'année, 150 € sur la déclaration de décembre ou du quatrième trimestre), le crédit demandé qui ne se reporte plus, la société qui quitte un régime taxé (complément de R21).
- **Boutons.** « Noter la décision » (fenêtre des parts, chaque part en centimes, leur somme égale à la demande) ; « Télécharger » (pièces).
- **États.**
  - Aucune demande : « Aucun remboursement demandé. Le crédit se reporte de lui-même d'une déclaration à l'autre. »
  - Janvier, crédit de l'année d'au moins 150 € : « Votre crédit de TVA de [année] est de [montant] € : vous pouvez en demander le remboursement sur la déclaration de décembre (ou du quatrième trimestre), déposée en janvier. »
  - Parts dont la somme n'égale pas la demande : « Les parts de la décision font ensemble le montant demandé. »
  - Période choisie déjà déclarée sans la part refusée dans sa ligne 27 : « Cette déclaration ne reprend pas la part refusée : choisissez la période qui la reprend. »

### N10.3 · Carte « Prorata de déduction » (partie 10, page TVA de la société, société mixte seulement)

- **Accès.** Qui voit la TVA de la société ; « Saisir le prévisionnel », « Le dire non représentatif », « Confirmer » et « Corriger avec un motif » : qui valide les charges (règle existante).
- **Contenu.**
  - Prorata de l'année en cours : celui de l'année précédente, ou le prévisionnel, avec ses deux sommes en euros et son pourcentage arrondi par excès au centième.
  - Prorata définitif de l'année finie : ventes ouvrant droit à déduction, toutes les ventes, pourcentage, état (« À confirmer », « Confirmé le … par … », « Corrigé : [motif] »).
  - Régularisations : une ligne par ligne mixte de l'année (charge, TVA déjà déduite, TVA au prorata définitif, écart), leur total et la ligne de la CA3 qui le porte (15 si négatif, 21 si positif, D2).
  - Selon Q10.1 a : les immobilisations des années précédentes, avec « Régularisation annuelle à faire par votre comptable jusqu'en [année] ».
- **Boutons.** « Saisir le prévisionnel » ; « Le dire non représentatif » ; « Confirmer le prorata définitif » ; « Corriger avec un motif » ; « Télécharger le détail » (PDF et tableur).
- **États.**
  - Société non mixte : carte absente.
  - Première année sans prévisionnel : « Aucune ligne mixte ne se valide avant le prorata prévisionnel. »
  - Du 1er janvier au 25 avril, définitif non confirmé : « Prorata définitif de [année] à confirmer : ses régularisations se déclarent au plus tard sur la déclaration déposée avant le 25 avril. »
  - Pour tout autre compte que ceux qui voient la TVA de la société : rien, et les lignes mixtes disent « TVA déductible fixée par la société » (règle existante).

### N10.4 · « Mes notes de frais » (partie 10, panneau de l'établissement, à la place de 002 pour un vendeur)

- **Accès.** Le vendeur à qui « Charges : déposer mes notes de frais » est cochée, dans l'établissement où il l'a ; il ne voit que ses notes, sans TVA ni validation (règle existante).
- **Contenu.** Ses notes : date, objet, montant TTC, pièce, puce (« Déposée », « Renvoyée » et le mot de qui l'a renvoyée).
- **Boutons.** « Déposer une note de frais » (photo ou PDF, date, objet, montant TTC ; la note naît « à valider » dans les charges de l'établissement) ; sur une note renvoyée, « Remplacer la pièce ».
- **États.** Aucune note : « Vos notes de frais déposées ici vont à la société pour être remboursées et validées. » ; pièce déjà déposée parmi les notes de ce vendeur (même empreinte, comparée à ses seules notes, pour ne rien révéler d'autre) : « Cette pièce est déjà déposée. » ; société suspendue ou établissement fermé : liste en lecture seule, sans dépôt.

### N10.5 · « Banque de la société » (partie 10, espace de la société, sous « Finances » ; remplace 092 selon Q10.2 a)

- **Accès.** Qui voit les finances de la société ; jamais dans un établissement ; le cabinet lié la lit dans son dossier quand la banque lui est partagée en lecture seule.
- **Contenu.**
  - Comptes : banque, IBAN masqué (quatre derniers chiffres), solde au dernier relevé et sa date, puce « Partagé avec le cabinet · lecture seule » ou « Non partagé ».
  - Relevés importés : période, format, nombre d'opérations, importé par, le.
  - Opérations : date, libellé, montant, puce (« À rapprocher », « Rapprochée » avec le document et son établissement, « Recette sans document »), filtres en pastilles.
  - Propositions de rapprochement : pour une opération, les factures et leur restant dû, les charges et les CA3 du même montant ou de la même référence, des seuls établissements de la portée de la personne.
- **Boutons.** « Importer un relevé » ; « Rapprocher » (une proposition, ou une recherche) ; « Annuler le rapprochement » ; « Recette sans document » (nature, note) ; « Partager avec mon cabinet » (propriétaire) ; « Télécharger ».
- **États.**
  - Aucun relevé : « Importez le relevé de votre compte professionnel (CAMT.053, OFX, CFONB 120 ou CSV) : PILIQI vous proposera de le rapprocher de vos factures, de vos charges et de vos déclarations. »
  - Relevé déjà importé : « Ce relevé est déjà importé. »
  - Fichier illisible : « Ce fichier n'est pas un relevé lisible (CAMT.053, OFX, CFONB 120 ou CSV). »
  - Opérations déjà présentes d'un relevé qui en chevauche un autre : écartées par leur référence de la banque, avec « N opérations déjà importées ont été écartées. »
  - Virement rapproché d'une facture encore due : « Rapprochée de la facture [numéro] : son encaissement se note dans son établissement, à la date de l'opération. » ; le lien n'est montré qu'à qui peut y encaisser.
  - Selon Q10.2 b ou c, consentement qui expire : « L'accès de PILIQI à votre banque prend fin le JJ/MM : renouvelez-le. »

### Analyse des écrans existants (7 entrées pour 8 écrans : images 002, 080, 081, 082, 083, 087 et 092 vues ; 041 lu par son code)

Chaque entrée ne liste que ce qui manque à l'écran ; il ne se redessine pas (décision de l'éditeur du 09/12/2026).

**E10.1 · 080 (ECRANS 032) « Charges » de la société**

- **Route et partie.** `{"v":"fin","t":"charges"}` ; partie 10 ; image vue (SAS Atelier Morel, vue par son président) et code (`pgCharges`, app-real2.js).
- **Verdict.** Incomplet.
- **Ce qui manque.**
  - En tête : la part non récupérable de l'année et « dont M pièces sans chiffres » (règle « Page des charges »).
  - Dans « Ajouter une charge » : la nature de chaque ligne et ses exceptions, le bénéficiaire d'un cadeau, le carburant (quatre choix), « mixte » pour une société mixte, « Immobilisation » (Q10.1), la nature de l'autoliquidation (D3), « Fournisseur qui a opté pour les débits » (complément de S19) ; pour un établissement de Saint-Martin, selon C2, le HT et la taxe de la pièce.
  - L'avoir d'un fournisseur sur une charge validée : « Ajouter un avoir » dans le menu « ⋯ », l'avoir montré sous sa charge, en moins.
  - « Reprendre ce mois-ci » (Q10.4).
  - États : société suspendue (consultation seule, sans « Ajouter une charge ») ; remboursement forfaitaire agricole (aucune TVA déductible, phrase grise) ; société mixte sans prorata (message de N10.3).
  - Sous « La TVA du mois » : le lien vers la carte du prorata (N10.3) ; dans le tableau du report, la colonne « dont remboursement demandé » quand le lot l'aura codé (F10.5).
- **Défauts.** F10.3, F10.5, F10.8, F10.9, F10.13 ; F4.12 de l'étude de la partie 4 ; la charge née d'une facture reçue : E9.7 de l'étude de la partie 9.

**E10.2 · 002 et 041 (ECRANS 026) « Charges de l'établissement »**

- **Route et partie.** `{"v":"m","g":"MTR","t":"charges"}` (002, responsable de Montreuil, image vue), `{"v":"m","g":"LYO","t":"charges"}` (041, même écran à Lyon, lu par son code) ; partie 10.
- **Verdict.** Incomplet.
- **Ce qui manque.**
  - Pour un vendeur qui a « Charges : déposer mes notes de frais » : N10.4 à la place de la page.
  - Les champs de ligne de E10.1, sans la part déductible d'une ligne mixte (« TVA déductible fixée par la société »).
  - L'établissement fermé ou cédé : lecture seule, avec « Les charges de cet établissement se déposent désormais dans l'espace de la société. » (règle existante).
- **Défauts.** F10.8, F10.9, F10.13 ; « Charges du magasin » : F4.1 et F5.12 des études des parties 4 et 5.

**E10.3 · 081 (ECRANS 033) « TVA »**

- **Route et partie.** `{"v":"fin","t":"tva"}` ; partie 10 ; image vue (SAS Atelier Morel, cabinet lié, CA3 mensuelle) et code (`pgTva`, app-fin3.js).
- **Verdict.** Incomplet.
- **Ce qui manque.**
  - Les lignes de D1 et de D2 dès qu'elles portent un montant (A2, A3, A4, B2, B4, B5, E1, E2, F2, F8, I1 à I6, 13, 15, 17, 18, 21 et son « dont », 2C, 5B, 22A, 24), chacune avec ce qu'elle veut dire ; une ligne sans montant ne s'affiche pas.
  - La ligne 26 et le lien vers N10.2 (F10.4).
  - Le texte du cadre de correspondance préparé (D2, point 7).
  - Le message du retard, avec la ligne et le mois d'origine, et la phrase de D4.
  - Sans cabinet lié : les CA3 notées de l'année et « Noter une CA3 » (N10.1) à la place du circuit ; « Copiée du cabinet » sur une CA3 télétransmise par le cabinet lié.
  - Dans « Déclarations de TVA 2027 » : la date de dépôt, l'origine (télétransmise, notée, copiée), et, selon Q10.2, le paiement rapproché de la banque (M10.23) ; « Payée ou crédit » en deux colonnes, « À payer » et « Crédit ».
  - La carte « Prorata de déduction » d'une société mixte (N10.3).
  - États : remboursement forfaitaire agricole (liste des encaissements, règle existante) ; régime simplifié agricole (déclaration annuelle, TVA de chaque mois) ; « TVA et TGCA » avec l'état de la TGCA ; société suspendue (lecture seule, « Votre société déclare sa TVA elle-même hors de PILIQI. ») ; lien « Ventes dans l'Union » (N7.9 de l'étude de la partie 7) ; les états de E3.10 de l'étude de la partie 3.
- **Défauts.** F10.1, F10.2, F10.3, F10.4, F10.10, F10.11 ; F3.15 de l'étude de la partie 3.

**E10.4 · 082 (ECRANS 034) « Trésorerie »**

- **Route et partie.** `{"v":"fin","t":"treso"}` ; partie 10 ; image vue.
- **Verdict.** Incomplet : aucune règle ne la décrit (Q10.3).
- **Ce qui manque.** Selon Q10.3 a : le solde de la banque au dernier relevé (N10.5) ; les espèces des caisses et les factures à encaisser des seuls établissements de la portée de la personne, lues dans leurs tables de totaux ; la TVA estimée de `TvaDeLaPeriode` ; les échéances que PILIQI connaît (CA3 vers le jour saisi, remboursement demandé). L'état d'une société sans cabinet lié ni relevé ; « Les montants viennent de la comptabilité tenue par le cabinet » ne vaut qu'avec « Tenue par mon cabinet ».
- **Défauts.** F10.3 ; F3.15 de l'étude de la partie 3.

**E10.5 · 083 (ECRANS 035) « Impôts et taxes »**

- **Route et partie.** `{"v":"fin","t":"impots"}` ; partie 10 ; image vue.
- **Verdict.** Incomplet : aucune règle ne la décrit (Q10.3).
- **Ce qui manque.** Selon Q10.3 a : les seules échéances que PILIQI tient ou que la société note (CA3, reversement de la taxe de séjour de chaque établissement « Hébergement » de la portée à la date de sa délibération, échéance notée par la société ou remise par le cabinet lié : titre, date, montant, pièce, « Payée » rapprochée de la banque) ; l'estimation de l'impôt sur les sociétés et la CFE passent aux missions du cabinet (partie 18).
- **Défauts.** F10.12 ; F3.15 de l'étude de la partie 3.

**E10.6 · 087 (ECRANS 039) « Achats et dépenses »**

- **Route et partie.** `{"v":"achats"}` ; partie 10 ; image vue et code (`socAchats`, app-soc.js).
- **Verdict.** Incomplet pour la partie 10.
- **Ce qui manque.** Les charges de 080, des établissements de la portée et de « Toute la société » pour qui les voit, avec leur état (« À valider », « Renvoyée », « Validée par … ») et leurs avoirs, chaque ligne menant à la charge ; l'origine « Note de frais » ; sans cabinet lié, l'état de la charge à la place de la colonne « Au cabinet », qui lit la comptabilité du cabinet. Les achats de marchandises : E5.13 de l'étude de la partie 5 ; les factures reçues : E9.7 de l'étude de la partie 9.
- **Défauts.** Aucun propre à la partie 10.

**E10.7 · 092 (ECRANS 044) « Banque »**

- **Route et partie.** `{"v":"mc","t":"banque"}` ; partie 10 (point discuté D11) ; image vue et code (`socBanque`, `socBkState`, app-soc.js).
- **Verdict.** Incomplet ; selon Q10.2 a, remplacé par N10.5.
- **Ce qui manque.** Plusieurs comptes ; l'import d'un relevé ; le rapprochement par la société avec une facture, une charge ou une CA3 ; « Recette sans document » ; l'état d'une société sans cabinet lié (ses opérations y restent « En cours au cabinet ») ; l'état sans aucun relevé ; selon Q10.2 b ou c, la fin du consentement.
- **Défauts.** F10.6, F10.7.

### Défauts à proposer à l'éditeur

Ce qui est faux sur un écran existant, et non manquant. Chaque correction garde l'aspect de l'écran : seuls le texte, la liste ou le comportement en cause changent. Chacune attend l'accord de l'éditeur. F3.4, F4.1 et F5.12 des études des parties 3, 4 et 5 (« magasin »), F3.15 (échéance fixe) et F4.12 (fournisseurs proposés) valent aussi ici : repris, non comptés.

| Repère | Écrans | Ce qui est faux | Source | Proposition |
|---|---|---|---|---|
| F10.1 | 081 (tableau de la CA3) | Les lignes sont en centimes (« 71 430,00 € », « 2 731,30 € », « 7 854,70 € »), alors que la liste « Déclarations de TVA 2027 » est en euros. | Notice [S1] (montants en euros) ; `prix-et-tva.md`, « Sommes enregistrées » (CA3 arrondie à l'euro, taxe de chaque ligne au plus haut de la taxe enregistrée et de la base × le taux) | Chaque ligne de la CA3 à l'euro ; les cartes de l'estimation gardent leurs centimes. |
| F10.2 | 081 | « Déclaration CA3 · calculée en direct depuis la comptabilité », « Le cabinet prépare la déclaration à partir de la comptabilité », carte « Selon la comptabilité », « Chiffre d'affaires déclaré = chiffre d'affaires comptabilisé, à chaque période ». | `tva-exigible-et-regimes.md` (`TvaDeLaPeriode`, seule fonction ; « la CA3 reprend la répartition des encaissements […] ; le lettrage du cabinet ne sert qu'aux ventes faites hors de PILIQI ») | « calculée depuis vos ventes, vos achats et vos charges enregistrés dans PILIQI » ; carte « Pièces validées » ; retirer l'égalité. |
| F10.3 | 080 (« La TVA du mois »), 081 (cartes, « Comment ce montant est calculé »), 082 (carte de la TVA) | Deux estimations de la TVA de novembre : 7 712,64 € sur 080 (142,06 € de TVA des charges à valider), 6 464,44 € sur 081 (« 8 pièces pas encore validées ») et 082. Et la même TVA déductible de 6 431,30 € ventilée de deux façons : achats 5 298,00 € et charges 1 133,30 € sur 080, dont la liste de novembre donne bien 1 133,30 € de charges validées ; marchandises 1 695,30 €, charges 1 036,00 € et investissements 3 700,00 € sur 081. | `tva-exigible-et-regimes.md` (`TvaDeLaPeriode`, seule fonction pour tous les écrans ; « Estimée : avec aussi les charges à valider ») | Une seule estimation, de la même fonction, sur les trois écrans, avec la même ventilation : achats de marchandises, charges, immobilisations (selon Q10.1). |
| F10.4 | 081 (`pgTva`, app-fin3.js, lignes 25 et 27) | Ligne 27 « Reporté sur la déclaration suivante, ou remboursé sur demande », sans ligne 26 : le remboursement est promis sans écran ni seuil. | Notice [S1], lignes 25 à 27 ; `charges-et-tva.md` (« Report du crédit ») ; cahier/4 · R21 | Ligne 26 quand elle porte un montant, avec le lien vers N10.2 ; aide de la ligne 27 : « Reporté sur la déclaration suivante. » |
| F10.5 | 080 (`SANS_LES_REMBOURSEMENTS`, app-real2.js) | « Sans les remboursements de crédit de TVA demandés : ils se noteront avec l'état de TVA. » : une demande se fait sur la CA3, ligne 26, pas sur un état. | `charges-et-tva.md` (« Report du crédit », phrase grise tant que le lot ne l'a pas codée) ; notice [S1], ligne 26 | Avant le lot : « Sans les remboursements de crédit de TVA demandés, que la ligne 26 de la déclaration portera. » ; après : la colonne de E10.1. |
| F10.6 | 092 | « Votre compte professionnel, synchronisé chaque jour. » ; « Solde au [aujourd'hui] ». Aucun service ne synchronise la banque. | `outillage.md` (agrégateur bancaire soumis à l'éditeur) ; Q10.2 | « Relevés importés jusqu'au JJ/MM/AAAA » ; « Solde au dernier relevé ». |
| F10.7 | 092 | Page rangée sous « Mon cabinet » (`{"v":"mc","t":"banque"}`), avec « Rapprochée par le cabinet » et « En cours au cabinet » pour toute opération : la banque est à la société, cabinet ou non. | Point discuté D11 de `PARTIES-ET-ECRANS.md` ; `comptabilite.md` ; Q10.2 | « Banque » sous « Finances » de l'espace de la société (N10.5) ; les états du cabinet en plus quand la banque lui est partagée. |
| F10.8 | 080, 002 (`TAUX_CH`, app-real2.js) ; `cahier/2`, contrainte des taux de `lignes_de_charge` | Les mêmes taux partout (20, 10, 8,5, 5,5, 2,1 et « 0 % ou sans TVA ») : ni 13 % ni 0,9 %, ni 1,75 % ni 1,05 %, et « 0 % » confondu avec « sans TVA ». | `charges-et-tva.md` (« pris dans la liste datée des taux en vigueur à la date de la pièce […], ou 0 % ou sans TVA (seulement « sans TVA » pour un établissement hors des territoires de la TVA) ») ; `prix-et-tva.md` (« Taux de TVA ») ; F5.5 de l'étude de la partie 5 pour les ventes | La liste datée des trois territoires de taxation ; « 0 % » et « Sans TVA » distincts ; « Sans TVA » seul pour un établissement hors des territoires de la TVA. |
| F10.9 | 080, 002 (`partDeduite`, `TX_CH.CADEAUX`, `TX_CH.UTIL`, app-real2.js) | Un cadeau n'est jamais déductible (« à corriger par le comptable si c'est le cas ») ; le carburant, 80 % ou 100 % seulement ; véhicule de tourisme, « hébergement » et transport de personnes à 0 € sans leurs exceptions ; la nature suit le type de toute la pièce. | `charges-et-tva.md` (« Propositions ») ; ann. II, 206, IV, 2 [S4] ; ann. IV, 28-00 A [S5] ; CGI, 298, 4 [S3] | Nature par ligne et ses exceptions (M10.24, M10.33) ; cadeau déductible tant que le cumul du bénéficiaire ne dépasse pas 73 € TTC ; quatre carburants. |
| F10.10 | 081 (« Règles appliquées ») | « Gazole et essence des véhicules de tourisme : 80 % » seulement ; « Logement ou hôtel des dirigeants et du personnel ». | `charges-et-tva.md` (carburants, « logement fourni sans contrepartie ») ; complément de S18 | Les quatre carburants ; « Logement fourni sans contrepartie aux dirigeants ou au personnel », tant que l'hôtel en déplacement n'est pas tranché. |
| F10.11 | 081 (`pgTva`, app-fin3.js, aides des lignes) | « Dépôt-vente au nom du déposant (mandat…) : seule la commission… est taxée » ; ventes à distance « portée en ligne E3 ». | `prix-et-tva.md` (« un objet déposé se vend seulement au nom de l'établissement, sur la marge, jamais au nom du déposant à la commission ») ; `charges-et-tva.md` (vente à distance d'un petit vendeur sur la ligne de son taux) ; `territoires-et-ventes-hors-de-france.md` (refus au-delà du seuil) | Retirer les deux phrases ; dire la marge (A1, base de la ligne du taux, part hors marge en E2) et la ligne du taux. |
| F10.12 | 083 | Le quatrième acompte d'impôt sur les sociétés vaut 800 € sur sa carte et 3 470 € dans les échéances. | Incohérence de l'écran | Selon Q10.3 a, l'estimation quitte la page ; sinon, un seul montant. |
| F10.13 | 080, 002 (`TX_CH.HF` et calcul de la TVA déductible d'une ligne autoliquidée, app-real2.js) | « Autoliquidation : […] sa TVA est à la fois due et déductible, sans effet sur la TVA à payer », et le code déduit toute la TVA d'une ligne autoliquidée, quel que soit son type (cadeau, véhicule de tourisme). | `charges-et-tva.md` (« se déduit comme celle de toute ligne, selon sa nature […] ; elle n'a donc d'effet sur la TVA à payer que par sa part non déductible ») | « Autoliquidation : la ligne se saisit HT ; sa TVA est due en entier et se déduit selon sa nature : seule sa part non déductible pèse sur la TVA à payer. » ; déduction selon la nature. |

### Messages et « À faire » du module

| Texte | Qui le voit | Où | Jamais | Vient de |
|---|---|---|---|---|
| « CA3 de [période] pas encore déposée : un dépôt tardif entraîne une majoration de 10 % et un intérêt de 0,20 % par mois (CGI, art. 1727 et 1728). » | Qui voit la TVA de la société | « À faire » de la société | Établissement ; sans jour de dépôt saisi ; période déposée, notée ou copiée ; estimation en crédit ou nulle | D4 |
| « CA3 de [période] pas encore déposée. » | Qui voit la TVA de la société | « À faire » de la société | Établissement ; sans jour de dépôt saisi ; estimation d'une TVA à payer | D4 |
| « Un intérêt de retard de 0,20 % par mois peut être dû (CGI, art. 1727). » | Qui voit la TVA de la société | Message du retard, 081 | Établissement ; montant à déduire | D4 ; règle existante |
| « Régularisation de [mois] : [nature], [montant] €, déclaration de [période]. » | Comptable ; propriétaire | 081, CA3 préparée | Établissement | D2 |
| « Une déclaration a soit une TVA à payer, soit un crédit : pas les deux. » | Qui note | N10.1 | — | D1 |
| « Un remboursement demande au moins 760 € en cours d'année, ou 150 € pour l'année, sur la déclaration de décembre ou du quatrième trimestre. » | Qui note | N10.1, N10.2 | — | Complément de R21 |
| « Votre crédit de TVA de [année] est de [montant] € : vous pouvez en demander le remboursement sur la déclaration de décembre (ou du quatrième trimestre), déposée en janvier. » | Propriétaire ; comptable | « À faire » de la société en janvier, N10.2 | Crédit sous 150 € ; établissement | Complément de R21 ; M10.42 |
| « Votre société quitte un régime taxé : tout son crédit de TVA peut être remboursé (formulaire n° 3519). » | Propriétaire ; comptable | 081, N10.2 | Établissement | Complément de R21 |
| « Prorata définitif de [année] à confirmer : ses régularisations se déclarent au plus tard sur la déclaration déposée avant le 25 avril. » | Qui valide les charges | « À faire », N10.3 | Société non mixte ; établissement | M10.42 ; règle existante |
| « Aucune ligne mixte ne se valide avant le prorata prévisionnel. » | Qui valide les charges | 080, N10.3 | Société non mixte | Règle existante |
| « Autoliquidation : la ligne se saisit HT ; sa TVA est due en entier et se déduit selon sa nature : seule sa part non déductible pèse sur la TVA à payer. » | Qui saisit une charge | 080, 002 | Régime sans TVA | F10.13 |
| « Cette pièce est déjà déposée. » | Vendeur | N10.4 | — | N10.4 |
| « Ce relevé est déjà importé. » | Qui voit les finances | N10.5 | Établissement | M10.39 |
| « Ce fichier n'est pas un relevé lisible (CAMT.053, OFX, CFONB 120 ou CSV). » | Qui voit les finances | N10.5 | Établissement | Q10.2 a |
| « Rapprochée de la facture [numéro] : son encaissement se note dans son établissement, à la date de l'opération. » | Qui voit les finances et la facture | N10.5 | Facture hors de la portée | Q10.2 a ; `paiements-et-avoirs.md` |
| « L'accès de PILIQI à votre banque prend fin le JJ/MM : renouvelez-le. » | Propriétaire | « À faire » de la société | Q10.2 a | Q10.2 b ou c ; M10.42 |

## 7. Contradictions

Seules les contradictions entre deux textes sont ici ; un écran qui contredit une règle est un défaut (F10.1 à F10.13). Le protocole veut qu'une contradiction se soumette à l'éditeur : chaque proposition attend son accord.

**C1 · Le fondement de l'autoliquidation à l'importation**

- `achats-et-stock.md` : « la TVA est autoliquidée, due et déductible au mois de la déclaration (CGI, art. 1695, II, jusqu'au 31/12/2026 ; CIBS, art. L. 218-2, dès le 01/01/2027) ».
- CGI, édition du 21/11/2026 : « II. – (Abrogé). » ; le I de 1695 ne laisse à la douane que la taxe des importations d'une personne non assujettie et non identifiée ; l'assujetti identifié déclare la taxe due sur la déclaration de l'article 287 (287, 1 ; 293 A, 3) [S3], que la notice range en A4, I1 à I6 et 24 [S1].
- Le calcul ne change pas ; seule la citation est périmée.
- Proposition : citer « CGI, art. 287 et 293 A, jusqu'au 31/12/2026 » ; l'article du CIBS se relit au lot qui le code (le livre de la TVA manque à l'édition lisible, [S6]).

**C2 · Les charges de Saint-Martin**

- `tva-exigible-et-regimes.md` : les charges d'un établissement hors des territoires de la TVA sont « saisies « sans TVA » (la TVA, la TGCA ou la taxe qu'écrit leur pièce entrant dans le montant de la charge […]) » ; `charges-et-tva.md` : « seulement « sans TVA » pour un établissement hors des territoires de la TVA ».
- `territoires-et-ventes-hors-de-france.md`, état de la TGCA : « les achats et charges auprès de fournisseurs établis hors de Saint-Martin, HT et taxe de leurs pièces (art. 263, 5, b) ».
- Une charge saisie « sans TVA », taxe comprise dans son montant, ne garde ni son HT ni sa taxe : l'état de la TGCA ne peut pas les reprendre.
- Options pour l'éditeur :
  - **a. Recommandée :** une charge d'un établissement de Saint-Martin garde, en plus de son montant « sans TVA », le HT et la taxe de sa pièce (`ht_piece`, `taxe_piece`, M10.34), qui ne servent qu'à l'état de la TGCA, jamais à `TvaDeLaPeriode`.
  - **b.** L'état de la TGCA ne reprend que les achats de marchandises (`achats-et-stock.md`) ; ses charges s'ajoutent à la main.

**C3 · Les lignes de taux nettes des avoirs**

- `charges-et-tva.md`, « Déclaration de TVA (CA3) » : elle « reprend les montants enregistrés que compte `TvaDeLaPeriode` : chaque base et chaque taxe sur la ligne de son taux et de son territoire » ; `tva-exigible-et-regimes.md` : TVA collectée « des ventes nettes des avoirs », et la répartition garde des parts négatives (« l'avoir déclarant − 18,00 € et − 3,00 € »).
- Notice de 2026, ligne B5 : « Le montant qui figure ligne B5 est une régularisation qui ne doit pas conduire à modifier les montants figurant aux autres lignes du cadre A. Le complément de TVA déductible sera compris dans le montant indiqué à la ligne 21 […] » ; « ne pas mentionner de « montants négatifs » » ; de même F8 [S1].
- Une CA3 nette des avoirs ne suit pas la notice ; un mois où les avoirs d'un taux dépassent ses ventes donnerait une ligne négative.
- Proposition : D2 : l'estimation reste nette (`TvaDeLaPeriode` ne change pas) ; la CA3 porte les ventes du mois sur leurs lignes et les parts négatives en B5 ou F8 et en ligne 21.

**C4 · Le partage de la banque sans banque**

- `comptabilite.md` : « Tenue par mon cabinet » ouvre au cabinet les pièces de la société « et le partage de la banque en lecture seule ».
- `outillage.md` : l'agrégateur bancaire, comme chaque service extérieur, « se soumet à l'éditeur, un par un » ; aucun n'est accepté ; `ecrans.md` n'autorise aucun formulaire vers un autre site ; cahier/5 · L57 attend le choix S116.
- Tant que rien n'est accepté, le partage exigé partage une banque vide.
- Proposition : Q10.2 a : le partage porte sur les relevés que la société importe ; d'ici là, le cabinet lit les relevés qu'il reçoit (`releves_bancaires`, partie 13), ce que dit l'aide de « Tenue par mon cabinet ».

**C5 · Les totaux des charges de « Toute la société »**

- `developpement.md`, « Vitesse » : « Chaque table de totaux est une table d'établissement (`BelongsToEtablissement`, clés composées) ; la vue de la société n'additionne que les établissements où la personne voit tous les documents. »
- `charges-et-tva.md` : « Les charges sont des données de la société (`BelongsToSociete`), de « Toute la société » ou d'un établissement » ; les totaux de la page portent « sur toutes celles que la personne voit ».
- Les charges de « Toute la société » n'ont pas d'établissement où ranger leurs totaux ; un responsable voit les charges de son établissement sans en voir tous les documents.
- Proposition : M10.45 : une table de totaux de la société (`BelongsToSociete`, établissement facultatif, clé composée (societe_id, etablissement_id) quand il est donné), lue selon la portée des charges ; `developpement.md` en écrit l'exception pour les données de la société.

## 8. Sources lues

Toutes lues ou cherchées le 10/12/2026. Les codes se lisent dans les éditions XML et PDF de codes.droit.org (Légifrance refuse la lecture automatique) ; les articles de TVA s'y lisent dans le CGI et ses annexes, en vigueur jusqu'au 31/12/2026. Les PDF d'impots.gouv.fr se lisent convertis en texte.

- **[S1] Notice de la déclaration n° 3310-CA3-SD, n° 50449#29, millésime 2026** (impots.gouv.fr, fichier `3310-ca3-sd_5426.pdf`, converti en texte) — lue : cadre A (A1 à A5, B1 à B5, E1 à E6, F1 à F8), lignes 08 à 13, T1 à T6, TC, I1 à I6, 15, 5B, 16 à 29, 2C, 2E, 22A, 32 ; paragraphes de l'amende de 1788 A, 4.
- **[S2] Même notice, n° 50449#27, millésime 2024** (mars 2024), lue lors de l'étude de la partie 8 — comparée à [S1] pour les lignes A2, 15, 5B, 21, 22 et 2C : textes identiques.
- **[S3] Code général des impôts**, édition du 21/11/2026 (codes.droit.org) — lu : 271 (I, 2), 287 (1 et 2), 293 A, 298 (4, 1°), 1695, 1727 (III et IV), 1728 (1), 1731 (1 et 2), 1788 A (4).
- **[S4] Code général des impôts, annexe II**, édition du 29/07/2026 (codes.droit.org) — lue : 206 (IV, 2, 2° à 8° ; V, 2), 207 (II), 242-0 A, 242-0 C (I et II), 242-0 D, 242-0 E, 242-0 G, 242 nonies A (11° bis) ; 242-0 B et 242-0 F : absents.
- **[S5] Code général des impôts, annexe IV**, édition du 01/12/2026 (codes.droit.org) — lue : 28-00 A.
- **[S6] Code des impositions sur les biens et services**, édition du 05/12/2026, dernière modification du 10/10/2026 (codes.droit.org, PDF) — sans le livre de la TVA ; L. 213-59, L. 218-2, L. 223-12 à L. 223-16 et L. 226-7 restent cités d'après les règles et cahier/4 · S18 et D3, non relus.
- **[S7] impots.gouv.fr, « Comment faire ma demande de remboursement de crédit de TVA ? »**, page modifiée le 15/10/2026 — lue en résumé : formulaire n° 3519, seuils, seuil de 760 € dès 2027 pour les anciennes entreprises au régime simplifié.
- **[S8] BOFiP, cadeaux de faible valeur (BOI-TVA-DED-30-30-40)** — non relu : résumés d'une recherche du 10/12/2026 sur le cumul par bénéficiaire et par an.
- **[S9] Règlement délégué (UE) 2018/389, modifié par le règlement délégué (UE) 2022/2360** — lu en résumé : authentification forte renouvelée tous les 180 jours pour l'accès d'un prestataire d'information sur les comptes.
- **[S10] Formats de relevés CFONB 120, ISO 20022 CAMT.053 et OFX** — non lus, cités d'après `cahier/2` (`releves_bancaires`).
- **[S11] Refus et textes non lus** : Légifrance — lecture automatique refusée ; notice de la CA3 de 2027 — pas publiée le 10/12/2026 (recherche) ; notice du formulaire n° 3519 de 2026 — non trouvée ; livre des procédures fiscales (délai de réclamation, R*196-1) — non lu ; service-public.fr — en maintenance le 10/12/2026.

## 9. Pour les pages légales du site public

À copier dans `cahier/9-site-public/pages-legales.md`, sous un titre « Partie 10 · Charges, TVA de la société, crédit de TVA, banque de la société ». Mêmes conventions que les parties 2 à 9 : **Page**, **Phrase**, **Source**, **Vient de** ; crochets pour ce que l'éditeur remplit ; « Conditionnel » pour ce qui dépend d'une option.

### 9.1 Mentions légales

Rien de propre à la partie.

### 9.2 Politique de confidentialité

**PC10.1 · Les relevés de votre banque**
- Page : politique de confidentialité, partie « Ce que nous gardons ».
- Phrase : « [Conditionnel Q10.2, option a] Quand vous importez un relevé de votre compte professionnel, PILIQI garde ses opérations (date, libellé, montant, référence), votre numéro de compte masqué et le fichier, pour rapprocher vos paiements, vos charges et vos déclarations. Il ne se connecte jamais à votre banque et ne garde aucun identifiant bancaire. Les libellés peuvent nommer vos clients ou vos fournisseurs : seules les personnes de votre société qui voient vos finances les lisent, et votre cabinet si vous lui partagez votre banque. »
- [Conditionnel Q10.2, option b ou c : « PILIQI lit vos comptes par [prestataire d'information sur les comptes, raison sociale et agrément], avec votre consentement, renouvelé tous les 180 jours. »]
- Source : RGPD, art. 5, 6 (1, b et c) et 13 ; règlement délégué (UE) 2018/389 [S9].
- Vient de : Q10.2 ; M10.39, M10.40.

**PC10.2 · Les notes de frais**
- Page : politique de confidentialité, partie « Les données des membres de votre équipe ».
- Phrase : « Les notes de frais qu'un membre de votre équipe dépose (pièce, date, objet, montant) sont gardées avec les charges de la société, dix ans, et lues par le propriétaire, les personnes qui voient les charges de son établissement et le comptable de la société. »
- Source : RGPD, art. 13 ; conservation de dix ans (`caisse-et-clotures.md`).
- Vient de : N10.4 ; `charges-et-tva.md`.

### 9.3 Conditions générales d'utilisation

**CG10.1 · Votre TVA et vos déclarations**
- Page : conditions générales d'utilisation, partie « TVA ».
- Phrase : « PILIQI calcule la TVA de chaque période à partir des ventes, des achats et des charges enregistrés et prépare les lignes de votre déclaration. Avec un cabinet relié, la déclaration part après votre accord ; sans cabinet, vous la déposez vous-même sur impots.gouv.fr et la notez dans PILIQI. Vous restez responsable de vos déclarations, de leurs délais et de leur paiement : PILIQI vous prévient d'un retard, mais ne calcule ni n'assume aucun intérêt de retard ni aucune majoration. »
- Source : CGI, art. 287, 1727, 1728 et 1731 [S3].
- Vient de : D1, D2, D4 ; `charges-et-tva.md`.

**CG10.2 · Ce que PILIQI ne déclare pas**
- Page : conditions générales d'utilisation, partie « TVA ».
- Phrase : « PILIQI ne remplit ni les lignes des produits pétroliers et de l'accise sur les énergies, ni celles d'un groupe TVA, ni l'annexe 3310-A ; il ne déclare aucune TVA autoliquidée d'une société en franchise, au remboursement forfaitaire agricole ou en activité exonérée. [Conditionnel Q10.1, option a : « Il liste, sans la calculer, la régularisation annuelle de la TVA des immobilisations d'une société qui fait des opérations exonérées. »] Vous ou votre comptable les déclarez. »
- Source : notice n° 50449#29 [S1] ; CGI, ann. II, art. 207 [S4].
- Vient de : D1 ; Q10.1 ; `charges-et-tva.md`.

**CG10.3 · Le remboursement du crédit de TVA**
- Page : conditions générales d'utilisation, partie « TVA ».
- Phrase : « Une demande de remboursement de crédit de TVA se fait sur votre déclaration, avec le formulaire n° 3519. PILIQI vous dit quand elle est possible, suit son état et la décision que vous notez ; il ne la dépose pas à votre place hors de la déclaration et ne garantit pas son issue. »
- Source : CGI, ann. II, art. 242-0 A, 242-0 C et 242-0 E [S4] ; impots.gouv.fr [S7].
- Vient de : complément de R21 ; N10.2.

**CG10.4 · Votre banque**
- Page : conditions générales d'utilisation, partie « Banque ».
- Phrase : « [Conditionnel Q10.2, option a] PILIQI lit les relevés que vous importez. Un rapprochement est une proposition que vous confirmez : il ne crée ni paiement ni écriture, et PILIQI n'initie jamais de virement. »
- Source : `ecrans.md` (aucun formulaire vers un autre site) ; `outillage.md` (services extérieurs).
- Vient de : Q10.2 ; N10.5.

### 9.4 Cookies et traceurs

Rien de propre à la partie : l'import d'un relevé se fait dans la session de PILIQI, sans traceur d'un tiers.

## 10. Pour les pages de présentation du site public

Chaque phrase est prête pour la page. Elle ne dit que ce que les règles tiennent, et chacune porte sa règle d'origine. Les phrases conditionnelles ne s'écrivent que si l'éditeur retient l'option dite.

**Vos charges**

- « Déposez la pièce : PILIQI propose la TVA à déduire selon la nature de la dépense, et votre comptable valide. »
  - Règle : `charges-et-tva.md`.
- « Cadeaux, carburant, véhicules : la part déductible proposée suit la loi, ligne par ligne, avec la raison écrite à côté. »
  - Règle : `charges-et-tva.md` (« Propositions ») ; complément de S18.
- « Vos vendeurs déposent leurs notes de frais depuis leur établissement. »
  - Règle : `charges-et-tva.md` ; `comptes-et-equipe.md`.
- [Conditionnel Q10.4, option a] « Le loyer ou l'abonnement du mois dernier se reprend d'un geste. »
  - Règle : Q10.4.

**Votre TVA**

- « La TVA de chaque mois, calculée en direct sur vos ventes, vos achats et vos charges, avec son estimation tant que des pièces attendent. »
  - Règle : `tva-exigible-et-regimes.md`.
- « Chaque ligne de votre déclaration expliquée : vous voyez ce que votre comptable déclare. »
  - Règle : `charges-et-tva.md` (page « TVA ») ; D1.
- « Votre comptable prépare la déclaration ; elle ne part qu'avec votre accord. »
  - Règle : `charges-et-tva.md` ; `cabinets.md`.
- « Votre crédit de TVA se reporte tout seul d'une déclaration à l'autre. »
  - Règle : `charges-et-tva.md` (« Report du crédit »).

**Votre banque**

- [Conditionnel Q10.2, option a] « Importez vos relevés : PILIQI vous propose de les rapprocher de vos factures, de vos charges et de vos déclarations. »
  - Règle : Q10.2.
