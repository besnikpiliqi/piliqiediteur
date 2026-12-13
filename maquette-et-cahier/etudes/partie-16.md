# Étude de complétude · partie 16 : production comptable du cabinet, première partie (M01 à M07)

Faite le 13/12/2026 sur la maquette de la branche `claude/sauvegarde-maquette-cahier` (commit e1f6d5f1, lue sans rien modifier ; le commit 0436cfe3 du même jour ne change ni les écrans ni les lignes de la partie 16 de `PARTIES-ET-ECRANS.md`), et sur les règles du dépôt au commit 9f3bb93d (règles de la partie 14, écrites le 13/12/2026 à 13 h 50 pendant l'étude : `cabinets.md`, `isolation-cabinets.md`, `isolation-et-lectures.md`, `developpement.md`, `paiements-et-avoirs.md`, `emails-audit-fichiers.md`, `caisse-et-clotures.md`, `charges-et-tva.md`, `declaration-de-tva.md`). Les numéros de ligne des règles sont ceux du commit 9f3bb93d ; ceux que portent les pages N13.4 de la partie 13 (« `cabinets.md` l. 32 », « l. 75 ») sont ceux du commit 2e1afefb et deviennent l. 40 et l. 83 (F16.16).

Lu pour l'étude :

- les écrans de la partie (`PARTIES-ET-ECRANS.md`, liste des 229) :
  - espace du cabinet, tous « (d) à moderniser » : synthèse 111, 123, 135, 142, 156, 170, 184 ; fiche 112, 124, 136, 143, 157, 171, 185 (point discuté D17) ; pièces 113, 125, 144, 158, 172, 186 (point D18) ; banque 115, 127, 137, 147, 161, 175, 189 ; écritures 116, 128, 148, 162, 176, 190 ; comptes 117, 129, 149, 163, 177, 191 ; journal d'audit des dossiers 221 (point D28) ;
  - espace de la société et maquette unique, « (c) » : 093 « Comptabilité » de « Mon cabinet » et son jumeau 045 de la liste des 86, les synthèses 070 à 076, le journal d'audit 079 ;
- les images vues : 111, 112, 113, 115, 116, 117, 125, 137, 142, 162, 221 et `societe/093-comptabilite.webp`, et les douze pages N13.4 de `en-cours/images-module-13/` (tenue dans PILIQI, assistante au brouillard, double authentification, exercice clos, lien insuffisant, lien terminé, sans signataire, remise du FEC, tenue par mon cabinet : écritures, banque, comptes, contrôles). Les autres images de la partie ne sont pas ouvertes : elles sont jugées sur leurs jumelles (même fonction, autres données) et sur leur code ; 147, 148 et 149 le sont sur N13.4, qui les a déjà modernisées. 045, 070 à 076 et 079 n'ont pas d'image propre : elles se jugent sur 093, sur 111 à 184 et sur 221 ;
- le code, lu par fonction :
  - `maquette/demo/app-cab.js` : `tSyn` (l. 260), `synBnc`, `inviteBlock`, `tPieces` (l. 325), `pieceRow`, `pieceDetail`, `docPreviewBase`, `proposalBase`, `immoBox`, `bkCheck`, `F.book`, `A.rejpc`, `A.askpc`, `F.bkask`, `tBanque` (l. 497), `bankAct`, `sgText`, `bankNotShared`, `A.bkman`, `tRecDep` ;
  - `app-cab2.js` : `tEcr`, `A.newE`, `F.newE`, `tComptes`, `balView`, `glView`, `agedView`, `A.relance` ;
  - `app-fin2.js` : `cabAudit` (l. 186), `dosTabs`, `DOSV`, `cabDos`, `MIR_T`, `dosHead` ; `app-fin4.js` : `pgFiche` (l. 289), `permDocs`, `lienFicheHtml` ; `app-soc.js` : `mcCompta` (l. 321), `kpis`, `monthly` ;
- `cahier/1` : § 5 à 11 (M01 à M07) ; `cahier/2` : `partie-13-production-comptable-du-cabinet.md` et les tables `ecritures`, `lignes_ecriture`, `pieces_dossier`, `exercices_dossier`, `periodes_comptables`, `journaux_dossier`, `comptes_dossier`, `tiers_dossier`, `lettrages`, `lignes_lettrage`, `operations_bancaires_dossier`, `releves_bancaires`, `rapprochements_bancaires`, `comptes_bancaires_dossier`, `comptes_bancaires_societe`, `operations_bancaires`, `propositions_ecriture`, `regles_affectation`, `modeles_ecriture`, `imports_ecritures`, `pcg_comptes`, `fec_generes`, `echeances_dossier`, `temps_passes`, `suivis_pieces_cabinet`, `dossiers_cabinet`, `parametres_fiscaux_dossier` ; `cahier/4` : R94 à R102, R170, R173, R180 à R185, R200 à R203 ; `cahier/5` : L37, L51, § 3.9 (L53 à L59) ; le plan à 26 modules de la branche `claude/sauvegarde-modules-etapes` (module 16, lots L53 à L59) ;
- les règles, lues en entier : `CLAUDE.md`, `comptabilite.md`, `cabinets.md`, `equipe-du-cabinet.md`, `isolation-et-lectures.md`, `isolation-cabinets.md`, `ecrans.md`, `nouveau-piliqi.md`, `organisation-du-travail.md` ; par recherche ciblée : `charges-et-tva.md`, `prix-et-tva-des-achats.md`, `achats-et-stock.md`, `facture-electronique.md`, `comptes-et-equipe.md`, `emails-audit-fichiers.md`, `caisse-et-clotures.md`, `paiements-et-avoirs.md`, `tableau-de-bord.md`, `developpement.md`, `connexion-et-securite.md` ;
- les études des parties 10 (N10.5, E10.7, F10.7, M10.39, C5), 11 (M11.29, M11.30, M11.40 à M11.49, N11.1 à N11.14, E11.6, Q11.2, C1 à C4), 13 (N13.4, M13.30, M13.32, R13.6, F13.20, F13.21), 14 (tableau de parité, E14.4, N14.1, N14.3, M14.21, C14.5, C14.6) et 15 (N15.4, F15.13, D1 à D3), et, pour ce qu'elles touchent ici, 5 (achats) et 9 (factures reçues), citées sans les refaire.

Cinq décisions de l'éditeur s'appliquent à toute l'étude :

- 10/12/2026, confirmée le 13/12/2026 : les écrans de l'espace du cabinet se modernisent, au style des écrans nouveaux (`ecrans.md`), avec toutes leurs fonctionnalités et ce qui leur manque. Ici : les 39 onglets des sept dossiers et 221.
- 13/12/2026 : les écrans de l'espace de la société venus avec la maquette unique se gardent tels quels (ici 093 et 045 ; 070 à 076 et 079, que la consigne range avec eux, sont dans l'espace du cabinet de la liste des 86 : C16.5) et ne se complètent que de ce qu'une règle exige, à leur aspect, sans rien en retirer ni en changer.
- 12/12/2026, écrite dans `cabinets.md`, l. 15 : le cabinet lié et l'expert-comptable déclaré ont les mêmes droits sur la société, comptabilité et FEC compris ; seule leur place change. Le cabinet lié travaille depuis l'espace de son cabinet, dans le dossier de son client ; l'expert-comptable déclaré travaille dans l'espace de la société, où il voit et fait ce que le cabinet lié voit et fait dans le sien, de la même façon. Le tableau 2.1 vérifie chaque geste de production.
- 13/12/2026 : l'éditeur n'est jamais obligé de répondre ; l'option a de chaque question s'applique sans réponse. Une recommandation ne remplace jamais une décision de l'éditeur déjà écrite : une question qui la touche reste ouverte, et l'étude le dit.
- 13/12/2026 : sur la page de revue, tout écran qui touche un écran existant se montre « Tel qu'il est » à côté de « Ce que je vais faire » ; chaque entrée de la section 6 donne le chemin de son image dans `modeles/ecrans/` et la liste précise de ce qui change.

Repères utilisés dans tout le texte :

- M16.1 à M16.58 : manques ;
- D1 à D6 : décisions de droit de cette étude, à numéroter dans `cahier/4` par le coordinateur ; « cahier/4 · R94 » : une entrée existante ; « Q11.2 de l'étude de la partie 11 » : un repère d'une autre étude ;
- Q16.1 à Q16.7 : questions pour l'éditeur ;
- R16.1 à R16.7 : écrans existants de l'espace du cabinet, modernisés ; E16.1 à E16.3 : écrans existants de l'espace de la société, gardés et complétés ; N16.1 à N16.6 : écrans nouveaux ; F16.1 à F16.22 : défauts ;
- C16.1 à C16.8 : contradictions ;
- [S1] à [S10] : sources (section 8) ; PC16.n et CG16.n : lignes pour les pages légales (section 9).

« Société » désigne l'entreprise inscrite à PILIQI, « établissement » chacun de ses SIRET ; « client », la société qu'un cabinet suit ; « dossier », sa fiche de travail dans le cabinet. « Comptable » désigne, comme dans `charges-et-tva.md`, le cabinet lié ou l'expert-comptable déclaré. « Tenue » désigne le choix que fait le propriétaire pour chaque exercice (`comptabilite.md`, l. 14 à 17) : « Tenue dans PILIQI », « Tenue par mon cabinet », « Tenue hors de PILIQI par mon expert-comptable ».

### Ce que couvrent M01 à M07

Définitions de `cahier/1` (§ 5 à 11), reprises par le plan à 26 modules (module 16, lots L53 à L59) et par `cahier/5` (§ 3.9) ; M02 et M07, que `PARTIES-ET-ECRANS.md` ne nomme pas, sont établies d'après ces trois textes et le code.

| Mission | Ce qu'elle fait (`cahier/1`) | Exigences | Lot (`cahier/5`) | Écrans de la maquette | Code |
|---|---|---|---|---|---|
| M01 · Dossiers et paramétrage | le portefeuille, la fiche du dossier en sept onglets (Identité, Fiscal, Comptable, Mission, Banques, Accès, Liaison), l'assistant de création, les exercices | EF-M01-01 à 18 (EF-M01-18 : la fiche sur une seule page, la même du côté de la société), RG-M01-01 à 06, E-M01-01 à 03 | L53 | synthèse et fiche des sept dossiers | `tSyn`, `pgFiche` |
| M02 · Plan comptable, tiers et journaux | le plan de comptes du dossier, ses fiches de tiers, ses journaux et ses périodes | EF-M02-01 à 11, RG-M02-01 à 04, E-M02-01 à 03 | L54 | « Comptes » | `tComptes` |
| M03 · Collecte et pré-comptabilisation | la file des pièces, leur lecture, leur proposition d'écriture, les pièces manquantes | EF-M03-01 à 11, RG-M03 | L56 | « Pièces » | `tPieces`, `proposalBase` |
| M04 · Saisie | la saisie des écritures, guidée ou au kilomètre, les modèles et abonnements, l'import | EF-M04-01 à 13, RG-M04 | L55 | « Écritures » | `tEcr`, `F.newE` |
| M05 · Banque | les relevés, l'affectation des opérations, les règles, le rapprochement | EF-M05-01 à 11, RG-M05-01 à 04 | L57 | « Banque » (« Recettes et dépenses » pour un BNC) | `tBanque`, `tRecDep` |
| M06 · Lettrage, tiers, balance âgée | le lettrage des comptes de tiers, à la main et automatique, la balance âgée | EF-M06-01 à 10 | L58 | dans « Comptes » | `agedView`, `glView` |
| M07 · Consultations et éditions | consultation de compte, journal, centralisateur, grand livre, balance, recherche d'écritures | EF-M07-01 à 08 | L59 | dans « Comptes » et « Écritures » | `balView`, `glView` |

Le journal d'audit des dossiers (221, point D28) est la piste de la production de M01 à M07 ; `cahier/5` le range en L51.

## 1. En bref

- **Même comptabilité ou seconde comptabilité : les règles le tranchent, selon la tenue de l'exercice.**
  - « Tenue dans PILIQI » : il n'y a qu'une comptabilité, celle de la société. Le cabinet lié la tient depuis le dossier de son client, dans les tables de la société, chaque écriture visant le lien et son auteur (`comptabilite.md`, l. 18 à 20 ; `cabinets.md`, l. 40 ; `isolation-cabinets.md`, l. 28 ; `isolation-et-lectures.md`, l. 29 et 89) ; le dossier n'en garde aucune copie. L'expert-comptable déclaré tient la même, sur les mêmes lignes, depuis l'espace de la société.
  - « Tenue par mon cabinet » : c'est une seconde comptabilité, donnée du cabinet (`cabinets.md`, l. 38 ; `isolation-et-lectures.md`, l. 31), bâtie dans le dossier à partir des seules pièces que le lien ouvre ; son FEC, remis, devient celui de la société et s'y copie (`comptabilite.md`, l. 16 ; `cabinets.md`, l. 40). Les écritures générées de la société restent ses écritures de gestion, jamais son livre-journal (`comptabilite.md`, l. 32). Elle n'existe qu'avec un cabinet lié (`cabinets.md`, l. 16).
  - Dossier d'un client qui n'est pas sur PILIQI (Dr A. K., 0388) : la seule comptabilité est celle du dossier, production du cabinet.
  - Seul reste ouvert le client lié dont l'exercice est « Tenue hors de PILIQI » : les règles ne disent pas si son dossier tient une comptabilité (Q16.1).
  - `cabinets.md`, l. 38, range « écritures, rapprochements » dans la production du cabinet sans distinguer la tenue ; la vue miroir (`isolation-cabinets.md`, l. 46) montre « écritures, banque et lettrage ». En « Tenue dans PILIQI », ce ne sont pas des données du cabinet : C16.1 propose la phrase qui le dit.
- **Parité entre le cabinet lié et l'expert-comptable déclaré : tenue pour la comptabilité de la société, avec deux trous.** Chaque geste (affecter une pièce, saisir, valider, corriger, rapprocher, lettrer, figer, clôturer, produire le FEC) se fait sur les mêmes lignes, l'un dans le dossier, l'autre dans l'espace de la société (tableau 2.1). Les rôles du dossier ne font que partager le travail à l'intérieur du cabinet ; l'expert-comptable déclaré n'en a pas, et ce n'est pas une rupture de parité. Manquent : une page « Pièces » de l'expert-comptable déclaré, pour affecter les justificatifs déposés et les factures électroniques reçues (N16.1), et le chemin d'une facture reçue de matières premières vers une écriture, pour l'un comme pour l'autre (D4). La « Tenue par mon cabinet » reste propre au cabinet lié (`cabinets.md`, l. 16).
- **58 manques** : droit 9, besoins des professionnels 11, écrans et états 21, isolation 6, vitesse 6, lot du code 5.
- **Six décisions de droit (section 4)** :
  - D1 : chaque écriture saisie s'appuie sur une pièce (PCG, art. 1032-1 et 1032-2 ; C. com., R. 123-174) ;
  - D2 : le compte d'attente `4711` se solde avant la clôture (PCG, art. 1214-47) ;
  - D3 : le rapprochement bancaire et le lettrage sont une pratique, pas une obligation ; la clôture avertit, elle ne bloque pas ;
  - D4 : la facture reçue de matières premières s'importe en charge, d'un type « Matières premières et fournitures » (`601`) ou « Autres approvisionnements » (`602`), sans produit ni stock ;
  - D5 : une écriture au brouillard peut être déséquilibrée, jamais une écriture validée ; elle ne se valide qu'équilibrée et avec sa pièce ;
  - D6 : « Recettes et dépenses » d'un dossier BNC n'est pas le livre-journal de l'art. 99 du CGI.
  Et la correspondance des articles du PCG, en complément de `cahier/4` · R94 : les articles 911-1 à 912-3 que cite la consigne sont ceux d'avant le règlement ANC n° 2022-06 ; ils sont aujourd'hui 1011-1 à 1021-3 (section 4).
- **Sept questions (section 5)**, l'option a recommandée : Q16.1 comptabilité du dossier d'un client lié « Tenue hors de PILIQI » ; Q16.2 tuiles et graphique de la synthèse ; Q16.3 l'onglet « Pièces » quand la comptabilité est tenue dans PILIQI ; Q16.4 écritures du dossier tirées des documents de PILIQI en « Tenue par mon cabinet » ; Q16.5 copie au rattachement d'un exercice tenu dans PILIQI ; Q16.6 brouillard d'un autre ; Q16.7 comptes de ventes et d'achats selon la nature (701, 704, 601). Q16.2 touche `cabinets.md`, l. 24, décision de l'éditeur : elle reste ouverte tant qu'il ne l'a pas lue.
- **Écrans** : 7 entrées R16 pour 40 écrans du cabinet (147, 148 et 149 déjà modernisés par N13.4, prolongés ici), 3 entrées E16 : 093 et 045 (espace de la société, gardés et complétés) ; 070 à 076 et 079 (espace du cabinet de la liste des 86, mêmes adresses que R16.1 et R16.7, modernisés avec eux : C16.5), 6 écrans nouveaux N16, 22 défauts F16, 8 contradictions C16.
- **Vitesse** : la synthèse, le rapprochement, la balance et le grand livre lisent des soldes par compte et par jour ; ni la société ni le dossier n'en ont au `cahier/2` (`soldes_des_comptes_jour`, M11.43, proposée par l'étude 11 et non écrite ; `soldes_comptes_dossier_jour`, M16.48). Les comptes à lettrer, les brouillards et les pièces à affecter du dossier n'ont pas d'index partiel (M16.49 à M16.51).
- **Isolation** : il manque la ligne de la copie du FEC remis dans la société (M16.42) ; les tables du dossier ne lient pas leurs lignes au même dossier (M16.44) ; 221 montre ce que fait le client, que le cabinet ne lit jamais (F16.9).
- **Taille des règles** : `cabinets.md` (35 105 caractères) et `isolation-et-lectures.md` (35 157) approchent du plafond ; les lignes de la partie 16 vont dans `comptabilite.md` (23 169), `isolation-cabinets.md` (14 875), `equipe-du-cabinet.md` (14 843) et `developpement.md` (18 167), aucun partage n'étant nécessaire.

## 2. Ce qui est complet

### 2.1 Qui fait quoi, et où : le cabinet lié et l'expert-comptable déclaré, geste par geste

Les droits sur la société sont les mêmes (`cabinets.md`, l. 15). Dans le cabinet, les rôles du dossier partagent ces droits entre les membres (`comptabilite.md`, l. 20 ; `equipe-du-cabinet.md`, l. 34 à 38) ; l'expert-comptable déclaré n'a pas de rôles : chacun de ses comptes a tous les gestes du cabinet pris ensemble. Ce n'est pas une rupture de parité. « Mêmes données » veut dire les mêmes lignes des mêmes tables de la société ; seul l'auteur diffère (compte du cabinet visé par (cabinet_id, user_id), compte de la société par (societe_id, user_id)).

| Geste | Cabinet lié (espace du cabinet, dossier du client) | Expert-comptable déclaré (espace de la société) | Mêmes données, même façon ? |
|---|---|---|---|
| Lire les pièces | « Ventes et achats » du dossier (R14.1 de l'étude 14) | « Ventes et achats » de la société (N14.1) | Oui (`cabinets.md`, l. 36) |
| Affecter une pièce : justificatif déposé, facture électronique reçue | onglet « Pièces » (R16.3) | aucune page | **Non** : N16.1 et M16.12 |
| Affecter une pièce : facture reçue de frais, en charge | « Charges » du dossier, case « Charges » | « Charges » de la société | Oui (`charges-et-tva.md`) |
| Affecter une pièce : facture reçue de matières premières | aucun chemin | aucun chemin | **Non, des deux côtés** : D4, M16.5 |
| Saisir une écriture | « Comptabilité › Saisir une écriture » du dossier (N13.4, rôles assistant et au-dessus) | « Comptabilité › Saisir » (N11.3) | Oui, `ecritures_de_la_societe` |
| Valider, extourner | « Comptabilité › Écritures » (collaborateur comptable et au-dessus) | « Comptabilité › Écritures » (N11.2) | Oui ; la pièce (D1) et l'équilibre (D5) à ajouter des deux côtés |
| Affecter une opération bancaire | « Comptabilité › Affecter une opération » (collaborateur comptable) ; « Banque » du dossier pour lire les relevés partagés | « Comptabilité › Affecter une opération » (N11.7) ; « Banque de la société » (N10.5) | Oui, `affectations_bancaires` (M11.45) |
| Rapprocher (état de rapprochement) | aucun état daté en « Tenue dans PILIQI » | aucun | **Non, des deux côtés** : D3, M16.21 |
| Lettrer | « Comptabilité › Lettrage » (collaborateur comptable) | « Comptabilité › Lettrage » (N11.6) | Oui, `lettrages_de_la_societe` |
| Figer un mois, travaux d'inventaire, FEC | chef de mission, code de double authentification pour le FEC | chacun de ses comptes, même code | Oui (`comptabilite.md`, l. 18 à 20) |
| Arrêter les comptes, clôturer | signataire, code de double authentification | chacun de ses comptes, même code | Oui ; L2 de l'étude 11 reste à l'éditeur (`cahier/4` · R173) |
| Corriger une écriture validée | extourne liée, puis nouvelle écriture | idem | Oui (`comptabilite.md`, l. 25) |
| Tenir l'exercice dans son propre outil | « Tenue par mon cabinet » : la comptabilité du dossier (R16.3 à R16.6) | « Tenue hors de PILIQI » : l'export des écritures de gestion | Différence voulue (`cabinets.md`, l. 16) |
| Voir le journal de sa production | 221 « Journal des dossiers », filtré par ses dossiers (R16.7) | « Bonjour » et les fils de la société ; jamais le journal d'audit (`cabinets.md`, l. 96) | Différence voulue : le déclaré n'a pas de production à lui |

### 2.2 Ce qui est décidé et dessiné

- Qui tient la comptabilité d'un exercice « Tenue dans PILIQI », à quelles conditions d'accès, avec quels rôles et quelle double authentification : `comptabilite.md`, l. 18 à 21 ; `cahier/4` · R173.
- Les écritures de la société : ajout seul, générées nées validées, saisies nées au brouillard, numérotation continue par journal, mois figé, opération tardive, éditions en PDF : `comptabilite.md`, l. 22 à 32 ; `cahier/4` · R94. Le plan de comptes non personnalisé de la société : `comptabilite.md`, l. 33 ; `cahier/4` · R170. Le FEC : l. 55 à 60, R97.
- La banque de la société par import de fichiers, sans service extérieur, et son partage en lecture seule : `comptabilite.md`, l. 78 à 81.
- Ce que le cabinet lit du client et où : `isolation-cabinets.md`, l. 18 à 35 ; ce que la société voit de la production (vue miroir) : l. 44 à 48.
- Les rôles du dossier, le geste refusé et son message, le dossier sans signataire : `equipe-du-cabinet.md`, l. 32 à 41 ; dessinés par N13.2 et N13.4.
- L'écran « Comptabilité » du client lié dans l'espace du cabinet, ses états (tenue dans PILIQI, assistante au brouillard, double authentification, exercice clos, lien insuffisant, lien terminé, sans signataire) et la remise du FEC : N13.4, que la partie 16 prolonge sans le refaire ; 147, 148, 149 et 152 y sont déjà modernisés pour Lebrun Mobile.
- Les pages de la comptabilité de la société (N11.1 à N11.14), au style de l'espace de la société, que le cabinet retrouve dans le dossier au style du cabinet (N13.4).
- L'« À faire » de la comptabilité et qui le reçoit : `tableau-de-bord.md`, l. 44 et 45 ; à l'accueil du cabinet, sans montant : `isolation-cabinets.md`, l. 32.
- Les jetons de la comptabilité : `paiements-et-avoirs.md`, l. 94 ; ceux des dossiers et des liens : l. 97.
- La conservation dix ans de la comptabilité : `caisse-et-clotures.md` ; `cahier/4` · R102.

## 3. Ce qui manque

Chaque manque dit où il se règle : décision de droit (D), question (Q), écran (R, E, N), défaut (F), ligne de règle ou de base.

### 3.1 Droit

- **M16.1 · Pièce de chaque écriture saisie.** Les règles disent la pièce d'une écriture générée (numéro et date du document) et contrôlent `PieceRef` avant la remise du FEC (`comptabilite.md`, l. 24 et 59), mais rien n'exige qu'une écriture saisie s'appuie sur une pièce au moment de sa validation (PCG, art. 1032-1 et 1032-2 ; C. com., R. 123-174) : D1.
- **M16.2 · Compte d'attente.** `4711` « opérations bancaires à classer » existe (`comptabilite.md`, l. 52), mais aucune règle ne dit quand il doit être soldé ; le PCG le veut exceptionnel, imputé « dans les moindres délais possibles » et reclassé en fin d'exercice (art. 1214-47) : D2.
- **M16.3 · Rapprochement bancaire.** `comptabilite.md`, l. 12, l'annonce ; la l. 80 dit seulement que PILIQI propose chaque rapprochement. Aucune règle ne dit ce qu'est l'état de rapprochement, à quelle date il se fait, ni ce que la clôture en fait : D3.
- **M16.4 · Lettrage.** Aucune règle ne dit comment un lettrage s'enregistre sans toucher une écriture validée, ce que devient un délettrage, ni ce que le FEC porte dans `EcritureLet` et `DateLet` (A. 47 A-1 : « à blanc si non utilisé ») : D3.
- **M16.5 · Facture reçue de matières premières.** Elle « reste une facture reçue, à consulter, refuser ou contester, puis à comptabiliser à l'étape 5 » (`facture-electronique.md`, l. 43 ; `achats-et-stock.md`, l. 23) ; l'étape 5 est faite (partie 11), mais aucune règle ne dit comment elle entre dans la comptabilité : ni facture d'achat (marchandises seulement), ni charge (frais seulement). La TVA de la facture n'est donc jamais déduite par PILIQI : D4.
- **M16.6 · Brouillard et équilibre.** Les règles ne disent pas si un brouillard peut être enregistré déséquilibré ; le PCG exige la partie double de toute écriture (art. 1031-1) ; `cahier/2` ne contrôle l'équilibre qu'à la validation (`ecritures_equilibree_a_la_validation`) : D5.
- **M16.7 · Dossier BNC.** « Recettes et dépenses » du Dr A. K. (137, `tRecDep`) se bâtit sur les lignes de la banque ; le livre-journal de l'art. 99 du CGI doit porter, « quelle que soit la profession exercée, l'identité déclarée par le client ainsi que le montant, la date et la forme du versement des honoraires », ce qu'une ligne de banque ne dit pas : D6.
- **M16.8 · Comptes selon la nature de l'opération.** « Les opérations sont enregistrées dans les comptes dont l'intitulé correspond à leur nature » (PCG, art. 1011-5) ; les ventes de produits finis vont en `701`, les travaux en `704` (art. 1222-70), les matières premières en `601`. `comptabilite.md`, l. 34 et 39, ne connaît que `707`, `706` et `607` : un fabricant (Atelier Morel) ou un établissement « Chantiers » y enregistre ses ventes sous un intitulé qui n'est pas le leur. Règle contre loi : Q16.7 et C16.2.
- **M16.9 · Numérotation des articles du PCG.** `cahier/4` · R94 cite le recueil de l'ANC de 2025 ; les articles 911-1 à 912-3 qu'on trouve encore dans le cahier des charges et dans les consignes sont ceux d'avant le règlement n° 2022-06 (911-1 est aujourd'hui le tableau de financement) : complément de R94 (section 4).

### 3.2 Besoins des professionnels

- **M16.10 · Expert-comptable, collaborateur : voir la tenue de chaque dossier.** La synthèse ne dit pas la tenue de l'exercice en cours (« Tenue dans PILIQI », « Tenue par mon cabinet », « Tenue hors de PILIQI », dossier non lié), alors que tout l'onglet en dépend : R16.1.
- **M16.11 · Fiche : les sections « Comptable » et « Banques ».** EF-M01 demande sept onglets ; la fiche (112) n'a ni les exercices et leur tenue, ni le plan de comptes du dossier, ni ses journaux, ni ses comptes bancaires et leur mode d'entrée (relevés partagés, import) : R16.2.
- **M16.12 · Expert-comptable déclaré : affecter ses pièces.** Il lit les justificatifs déposés et les factures électroniques reçues (`cabinets.md`, l. 37), mais n'a aucune page pour en faire une charge, les joindre à une écriture ou les classer ; le cabinet lié l'a dans « Pièces » : N16.1.
- **M16.13 · Collaborateur : savoir ce qui est déjà comptabilisé.** En « Tenue dans PILIQI », les documents de PILIQI (factures, Z, factures d'achat, charges) ont déjà leur écriture générée ; « Pièces » ne doit montrer que ce qui en attend une : Q16.3.
- **M16.14 · Collaborateur : propositions en « Tenue par mon cabinet ».** Les règles ne disent pas si les écritures du dossier tirées des documents de PILIQI naissent seules ou proposées : Q16.4.
- **M16.15 · Chef de mission : relevé manquant.** Aucun écran ne dit, compte par compte, le dernier relevé importé ni le mois qui manque ; `bankNotShared` montre « Novembre : relevé non reçu » pour un seul cas : R16.4 et N16.4.
- **M16.16 · Collaborateur : balance âgée et lettrage automatique.** E-M06-02 et 03 « attendent l'écran de la maquette » (`cahier/5`, L58) ; `agedView` existe, sans lettrage automatique ni délettrage : N16.3.
- **M16.17 · Collaborateur : éditions.** Le journal, le centralisateur mensuel, le grand livre et la balance en PDF et en tableur (EF-M07, S112) n'ont pas d'écran : N16.5.
- **M16.18 · Saisie guidée.** `F.newE` enregistre directement une écriture validée de quatre lignes, sans brouillard, sans pièce, sans contrôle du mois ni de l'exercice : N16.2 et F16.8.
- **M16.19 · Chef d'entreprise client : voir la tenue de son exercice.** 093 dit « Tenue par le cabinet » pour tout client ; en « Tenue dans PILIQI », sa comptabilité est la sienne et se lit dans « Comptabilité » de son espace (N11) : E16.1.
- **M16.20 · Expert-comptable déclaré : rien ne manque à sa synthèse.** Sa page « Bonjour » n'a jamais de chiffre clé (`cabinets.md`, l. 97) ; il lit les soldes dans « Comptabilité » (093 et N11). Le cabinet lié n'a pas plus si Q16.2 a s'applique. Rien à ajouter, la parité tient par 093.

### 3.3 Écrans et états

Les états que demande la consigne, écran par écran.

- **M16.21 · Rapprochement en écart.** L'état de rapprochement de 115 (solde du relevé, opérations pas encore comptabilisées, chèques émis, solde du 512, écart) existe dans le dossier ; il n'est ni daté par relevé, ni gardé, ni expliqué quand l'écart n'est pas nul, et il n'existe pas en « Tenue dans PILIQI » : R16.4, N16.4, D3.
- **M16.22 · Relevé bancaire manquant.** État « Aucun relevé ne couvre le [date] » à ajouter au compte bancaire (R16.4) et à la clôture (D3).
- **M16.23 · Compte d'attente non soldé.** Contrôle et blocage de la clôture (D2) : à ajouter à 152 « Contrôles » (déjà « Compte d'attente 471 · Soldé » dans N13.4, à renommer `4711` en « Tenue dans PILIQI ») et à la clôture (N11.10 et son pendant du cabinet).
- **M16.24 · Écriture déséquilibrée.** Le brouillard montre « Déséquilibrée : il manque [montant] au [débit | crédit] » et n'offre pas « Valider » (D5) : N16.2.
- **M16.25 · Pièce sans écriture.** « Pièces » montre « À traiter » ; il manque, à la clôture d'un mois, la liste des pièces du mois sans écriture (152 « Pièces reçues non comptabilisées » le compte, sans renvoi) : R16.3.
- **M16.26 · Écriture sans pièce.** Le brouillard sans pièce dit « Pièce à indiquer » (D1) : N16.2.
- **M16.27 · Lettrage partiel.** `cahier/2` le prévoit (code en minuscules) ; aucun écran ne le montre : N16.3.
- **M16.28 · Exercice clos.** Dessiné par N13.4 pour la comptabilité de la société ; à reprendre dans « Écritures », « Comptes » et « Banque » du dossier en « Tenue par mon cabinet » : R16.4 à R16.6.
- **M16.29 · Période verrouillée (mois figé).** N13.4 montre les mois figés ; le dossier (148, 116) n'a ni la bande des mois ni « Figer [mois] », ni le message de l'opération tardive : R16.5.
- **M16.30 · Lien suspendu.** Une société suspendue (`isolation-cabinets.md`, l. 29 ; `cabinets.md`) n'est dessinée ni dans la synthèse ni dans les onglets du dossier : R16.1, bandeau commun (section 6).
- **M16.31 · Lien terminé.** Dessiné par N13.4 (« Comptabilité ») ; à étendre aux autres onglets : la production du dossier reste en lecture, rien du client ne se lit plus (`cabinets.md`, l. 86 ; `equipe-du-cabinet.md`, l. 55).
- **M16.32 · Déclaration retirée.** L'expert-comptable déclaré dont la déclaration est retirée ne se connecte plus à la société ; son travail reste à la société (`cabinets.md`). Aucun écran de la partie ne le montre côté société : E16.1 (ligne « Tenue par [nom], expert-comptable déclaré, jusqu'au JJ/MM/AAAA »).
- **M16.33 · Membre sans rôle dans le dossier.** « Page introuvable. » (`equipe-du-cabinet.md`, l. 41), dessiné par N13.2 ; s'applique aux sept onglets de la partie et à 221 (aucune ligne d'un dossier sans rôle).
- **M16.34 · Rôle qui ne permet pas le geste.** N13.4 le dessine pour « Comptabilité » ; à étendre à « Pièces » (valider l'écriture), « Banque » (valider, affecter), « Écritures » (nouvelle écriture, valider), « Comptes » (lettrer) : R16.3 à R16.6.
- **M16.35 · Dossier sans signataire.** Dessiné par N13.4 ; à étendre à « Pièces » et « Banque » (validation refusée, brouillard permis).
- **M16.36 · Lien insuffisant.** Dessiné par N13.4 pour « Comptabilité » ; à étendre à la synthèse (tuiles absentes) et à « Banque » (banque non partagée, 125 : « Banque non partagée »).
- **M16.37 · Banque non partagée.** `bankNotShared` et `shareCallout` existent ; le texte promet que les relevés « arrivent d'un coup et sont catégorisés automatiquement », ce que PILIQI ne fait pas (`comptabilite.md`, l. 79 et 80) : F16.10.
- **M16.38 · Journal des dossiers.** 221 n'a ni période, ni filtre par dossier, ni pages ; il montre tous les dossiers à paul et ines : R16.7.
- **M16.39 · La synthèse et la TVA.** La tuile « TVA de novembre » ou « TVA du 4e trimestre » se lit par `TvaDeLaPeriode` ; elle n'est permise que si le comptable « voit la TVA de la société » (`isolation-et-lectures.md`, l. 38 ; `charges-et-tva.md` ; `declaration-de-tva.md`) : R16.1.
- **M16.40 · Honoraires et rentabilité.** La synthèse (« Mission 2027 · 890 € HT par mois ») et la fiche (honoraires, budget temps) les montrent à toute l'équipe : F16.2.
- **M16.41 · Dossier permanent.** La ligne « Pièce d'identité du dirigeant et bénéficiaires effectifs » dit l'état de la vigilance à toute l'équipe et dans la vue miroir : F16.3.

### 3.4 Isolation

- **M16.42 · Copie du FEC remis.** `comptabilite.md`, l. 16, copie dans la société le FEC que le cabinet remet ; aucune ligne de `isolation-cabinets.md` (« Liens ») ne permet cette écriture depuis le contexte du cabinet. Ligne IL16.1.
- **M16.43 · « Tenue par mon cabinet » : ce que le dossier lit.** Si les écritures du dossier se proposent depuis les documents (Q16.4 a), le dossier lit les pièces que le lien ouvre (`isolation-cabinets.md`, l. 23), jamais les écritures de gestion de la société ; la règle ne le dit pas : ligne IL16.2.
- **M16.44 · Un dossier, ses lignes.** Les tables du dossier visent leurs voisines par (societe_id, x) : rien n'empêche une ligne d'écriture de citer le compte, le tiers ou l'exercice d'un autre dossier du même cabinet, alors que chaque dossier est isolé (`isolation-et-lectures.md`, l. 39). Clés (societe_id, dossier_id, x) vers une unicité (societe_id, dossier_id, id), et contrôle de la nuit : ligne de règle LR16.6, base M16.54.
- **M16.45 · uuid.** `pieces_dossier`, `ecritures`, `lignes_ecriture`, `lettrages`, `operations_bancaires_dossier`, `releves_bancaires`, `rapprochements_bancaires`, `comptes_dossier`, `tiers_dossier`, `exercices_dossier` n'ont pas d'uuid, alors que chacune se désigne dans un écran ou une adresse (`isolation-et-lectures.md`, l. 21 à 24) ; `dossiers_cabinet` en a un : base M16.54.
- **M16.46 · Nom d'un tiers.** Un compte auxiliaire du dossier se nomme comme le nom écrit sur la pièce (`cabinets.md`, l. 19) ; `tiers_dossier` d'un client lié ne doit jamais se remplir depuis la fiche du client ou du fournisseur : ligne IL16.3.
- **M16.47 · Journal des dossiers.** 221 se lit par dossier et par rôle (`isolation-et-lectures.md`, l. 39 ; `equipe-du-cabinet.md`, l. 44) et ne montre jamais ce que le client a fait dans sa société (`cabinets.md`, l. 19, « ni le journal d'audit ») ; seuls les événements de liaison et les échanges des tables du lien y entrent : ligne LR16.4, F16.9.

### 3.5 Vitesse

Chaque compteur, la table ou l'index qu'il lit ; en gras, ce qui manque au `cahier/2`.

| Compteur ou liste | Comptabilité de la société (« Tenue dans PILIQI ») | Comptabilité du dossier (« Tenue par mon cabinet », dossier non lié) |
|---|---|---|
| Tuiles de la synthèse, compte de résultat de 093, graphique du chiffre d'affaires | **`soldes_des_comptes_jour`** (M11.43, non écrite) | **`soldes_comptes_dossier_jour`** (M16.48) |
| Pièces à affecter | `totaux_pieces_jour` et l'index de `suivis_pieces_cabinet` (`developpement.md`, l. 57 et 58) ; justificatifs déposés « À traiter » sur leur index partiel | **index partiel de `pieces_dossier` (societe_id, dossier_id, date) où statut à traiter ou proposée** (M16.50) |
| Écritures à valider (brouillards) | **index partiel des brouillards de `ecritures_de_la_societe`** (table proposée par l'étude 11, M11.40 à M11.49, à écrire avec elle) | **index partiel de `ecritures` (societe_id, dossier_id, exercice_id) où statut = 'brouillard'** (M16.49) |
| Opérations à affecter | index partiel des opérations non affectées (`developpement.md`, l. 60) | **index partiel de `operations_bancaires_dossier` (societe_id, dossier_id, compte, date) où statut = 'a_affecter'** (M16.50) |
| Écart du rapprochement | dernier relevé du compte (une ligne) et solde du `512` dans les soldes | idem, dans `releves_bancaires` et `soldes_comptes_dossier_jour` |
| Comptes à lettrer, balance âgée | **file des lignes non lettrées** (M16.51) | **file des lignes non lettrées** (M16.51) |
| Balance | soldes sommés par compte sur la période | idem |
| Grand livre | solde d'ouverture dans les soldes, lignes sur l'index (compte, date), 50 par page | idem |
| Écritures (liste) | index (journal, date), 40 par page | index (societe_id, dossier_id, journal_id, date), 40 par page |
| 221 Journal des dossiers | — | **index (societe_id, dossier_id, cree_le) du journal d'audit du cabinet, période bornée** (M16.52) |

- **M16.48 · Soldes du dossier.** `soldes_comptes_dossier_jour` (societe_id, dossier_id, exercice_id, compte_id, jour : débit, crédit), écrite dans la transaction de chaque validation, comme `soldes_des_comptes_jour` pour la société ; un brouillard n'y entre jamais.
- **M16.49 · Brouillards.** Index partiels des seules écritures au brouillard, de la société et du dossier.
- **M16.50 · Files du dossier.** Index partiels des pièces à affecter et des opérations à affecter du dossier.
- **M16.51 · Lignes non lettrées.** Une ligne validée ne change plus : le lettrage ne peut pas l'annoter. Une file `lignes_a_lettrer` (societe_id, dossier_id ou société, compte, tiers, ligne, date, montant), remplie à la validation de chaque ligne d'un compte de tiers, vidée au lettrage complet, remplie de nouveau au délettrage, donne les comptes à lettrer et la balance âgée sans lire les écritures ; l'historique reste dans `lettrages` (ajout seul).
- **M16.52 · Journal des dossiers.** Index (societe_id, dossier_id, cree_le) ; la page lit une période bornée, 50 lignes par page, et ne compte jamais tout le journal.
- **M16.53 · Graphique de la synthèse.** `monthly()` et `kpis()` relisent toutes les écritures (F16.7) ; le code lit les soldes des comptes `70` par mois, ou, pour le chiffre d'affaires d'un client lié, `totaux_ventes_taux_jour` (`developpement.md`, l. 63 ; `cabinets.md`, l. 20).

### 3.6 Pour le lot du code

- **M16.54 · Base du dossier.** uuid (M16.45), clés au dossier (M16.44), soldes (M16.48), index (M16.49 à M16.52) : à écrire au `cahier/2`, partie 13, avant L53.
- **M16.55 · Un seul code pour les deux comptabilités.** La saisie, la validation, l'extourne, le lettrage, le figement et les contrôles de D1 à D5 valent pour la comptabilité de la société et pour celle du dossier ; L55 à L59 les écrivent une fois, en services qui prennent la comptabilité visée (société ou dossier), et les testent des deux côtés, l'expert-comptable déclaré dans la société et le cabinet lié dans le dossier sur les mêmes lignes.
- **M16.56 · Le lot de la comptabilité de la société ouverte au cabinet.** Aucun lot de `cahier/5` ne construit N13.4 (la comptabilité de la société lue et tenue depuis le dossier) : il se range en L55 à L59, chacun pour sa page, ou dans un lot à ajouter après L49 et L37.
- **M16.57 · `cahier/5`, L37.** Son test « le cabinet lié ne l'exporte pas (il produit le sien, L65) » contredit `comptabilite.md`, l. 13, et `cabinets.md`, l. 40 : C16.4.
- **M16.58 · Recettes du `cahier/1`.** R10 à R13 et R22, R23 se jouent sur le dossier ; il manque les mêmes recettes sur la comptabilité de la société tenue par le cabinet lié et par l'expert-comptable déclaré (parité), et un cas de D2 (clôture refusée, `4711` non soldé).

## 4. Décisions de droit

Six décisions, là où aucune règle ne tranche, puis les compléments d'entrées existantes. Chaque texte est prêt à copier dans `cahier/4` ; les numéros définitifs sont ceux que le coordinateur leur donne. Les textes de loi sont lus le 13/12/2026 : le code de commerce dans l'édition de codes.droit.org du 01/12/2026, le livre des procédures fiscales (arrêtés compris) dans celle du 27/11/2026, le code général des impôts dans celle du 21/11/2026, le plan comptable général dans la version du 1er janvier 2026 publiée par l'ANC et, pour l'ancienne numérotation, le recueil des normes comptables de l'ANC du 1er janvier 2022 ; Légifrance refuse la lecture automatique (réponse 403).

Deux points de la consigne ne demandent pas de décision nouvelle :

- l'intangibilité des écritures validées, la procédure de clôture et la chronologie : `comptabilite.md`, l. 22 à 30, les règle déjà (`cahier/4` · R94) ; la relecture des textes ne change rien, sauf les sources (complément de R94 ci-dessous) ;
- le FEC : `comptabilite.md`, l. 55 à 60 (`cahier/4` · R97) ; la partie 16 ne produit que des écritures, dont D1, D3 et D5 règlent ce que le FEC en reprend.

### Texte de D1

```markdown
## D1 · La pièce de chaque écriture saisie

**Question.** Une écriture saisie dans la comptabilité de la société ou dans celle d'un dossier du cabinet (opération diverse, opération de banque sans document, paie, emprunt, inventaire) peut-elle se valider sans pièce justificative ?

**Décision de Claude : non. Une écriture saisie ne se valide qu'avec sa pièce ; le brouillard peut rester sans pièce.**
- La pièce est, au choix de qui saisit : un document de PILIQI de sa portée, désigné par son uuid ; un fichier reçu (justificatif déposé, facture électronique reçue, fichier joint à l'écriture), contrôlé comme tout fichier reçu et gardé tel quel ; une opération bancaire importée ; ou, pour une écriture sans pièce extérieure (à-nouveaux, travaux d'inventaire, extourne, dotation, reclassement), une pièce interne que PILIQI numérote dans une suite propre à chaque exercice (« PI-2027-0001 ») et qui garde son libellé et son calcul.
- `PieceRef` et `PieceDate` se remplissent à la validation : référence et date de la pièce, ou de la pièce interne. Une même pièce peut appuyer plusieurs écritures.
- Qui saisit sans pièce lit, au lieu de « Valider » : « Indiquez la pièce de cette écriture : un document, un fichier ou une pièce interne. »

**Pourquoi**

- « Tout enregistrement comptable précise l'origine, le contenu et l'imputation de chaque donnée, ainsi que les références de la pièce justificative qui l'appuie » (PCG, art. 1032-1 ; C. com., R. 123-174) ; « chaque écriture s'appuie sur une pièce justificative datée, établie sur papier ou sur un support assurant la fiabilité, la conservation et la restitution en clair de son contenu pendant les délais requis » (PCG, art. 1032-2).
- L'organisation du système « permet de reconstituer à partir des pièces justificatives appuyant les données entrées, les éléments des comptes » (PCG, art. 1011-3).
- La piste d'audit fiable permet de « justifier toute opération par une pièce d'origine » ; elle est fiable « lorsque l'administration peut établir le lien entre les pièces justificatives » (BOFiP, BOI-TVA-DECLA-30-20-30-20, § 130 et 150) ; les extraits de compte établis par des tiers en font partie (§ 140).
- Le FEC porte pour chaque écriture « la référence de la pièce justificative » et « la date de la pièce justificative » (LPF, A. 47 A-1, champs 9 et 10) ; une écriture sans pièce prend une valeur conventionnelle, décrite dans la description du fichier (BOI-CF-IOR-60-40-20, § 180 et 190) : la pièce interne en est une.

**Ce que PILIQI fait**

1. La saisie (N16.2 dans le dossier, N11.3 dans la société, la page de N13.4 dans le dossier d'un client lié) a un champ « Pièce » : document, fichier, opération bancaire ou pièce interne.
2. Le brouillard s'enregistre sans pièce et dit « Pièce à indiquer » ; la validation la refuse sans elle, et la base aussi (`PieceRef` non vide à la validation).
3. La pièce interne se numérote sans trou par exercice, dans la transaction de la validation ; elle s'édite en PDF avec son libellé et son calcul.
4. Un fichier joint suit « Fichiers reçus » (antivirus, empreinte, dix ans) et se lit par qui lit l'écriture.
5. La documentation de la comptabilité (`comptabilite.md`, « Documentation ») dit les pièces internes et leur suite.
6. Règles : `comptabilite.md` (« Écritures »), ligne LR16.1.

**Sources**

- PCG, version du 1er janvier 2026 (ANC), lu le 13/12/2026 : art. 1011-3, 1032-1, 1032-2.
- Code de commerce, édition de codes.droit.org du 01/12/2026, lu le 13/12/2026 : R. 123-174.
- LPF, édition de codes.droit.org du 27/11/2026, partie Arrêtés, lu le 13/12/2026 : A. 47 A-1, VII, champs 9 et 10.
- BOFiP, BOI-TVA-DECLA-30-20-30-20 (version du 07/02/2018, en vigueur), § 130, 140, 150, lu en résumé le 13/12/2026 ; BOI-CF-IOR-60-40-20 (version du 07/06/2017), § 180 et 190, lu en résumé le 13/12/2026.

**Questions au professionnel**

- Une pièce interne numérotée, avec son libellé et son calcul, suffit-elle aux écritures d'inventaire et aux reclassements, ou faut-il y joindre un document signé ?
- La paie d'un prestataire extérieur (journal de paie reçu) est-elle une pièce suffisante pour l'écriture de paie, sans les bulletins ?

**État.** Décision prise le 13/12/2026 (étude de complétude de la partie 16). Règles à compléter (`comptabilite.md`). Maquette : N16.2. Réponse d'un professionnel : en attente.
```

### Texte de D2

```markdown
## D2 · Le compte d'attente `4711` se solde avant la clôture

**Question.** Combien de temps une opération bancaire peut-elle rester au compte d'attente `4711` « opérations bancaires à classer », et la clôture de l'exercice peut-elle se faire s'il n'est pas soldé ?

**Décision de Claude.**
- Une opération bancaire ne va en `4711` que par le geste « Mettre en attente » de « Affecter une opération », avec un motif écrit ; jamais d'elle-même.
- Chaque opération en attente depuis la fin du mois qui suit son mois entre à l'« À faire » de qui tient la comptabilité (« [n] opérations bancaires attendent leur compte depuis plus d'un mois. »).
- La clôture de l'exercice est refusée tant que `4711` n'est pas soldé : « Le compte 4711 n'est pas soldé : [n] opérations à classer avant la clôture. » Les travaux d'inventaire restent ouverts pour les classer.
- Il en va de même, dans un dossier du cabinet, du compte d'attente de son plan de comptes.

**Pourquoi**

- « Les opérations qui ne peuvent pas être imputées de façon certaine à un compte déterminé au moment où elles sont enregistrées ou qui exigent une information complémentaire, sont inscrites provisoirement dans les subdivisions 471 à 473 » ; « ce procédé de comptabilisation ne sera utilisé qu'à titre exceptionnel. Toute opération portée au compte 47 sera imputée au compte définitif dans les moindres délais possibles » ; « les opérations inscrites dans ces comptes sont reclassées en fin d'exercice parmi les comptes figurant au modèle de bilan » (PCG, art. 1214-47).
- Le compte `47` n'a pas de poste au bilan : un solde non reclassé fausserait les comptes annuels et la table de passage de la liasse (`cahier/4` · R99, R100).

**Ce que PILIQI fait**

1. « Affecter une opération » (N11.7 et sa page dans le dossier) a « Mettre en attente », motif obligatoire ; `A.bkman` ne propose jamais `4711` par défaut (F16.12).
2. Le contrôle « Compte d'attente » de 152 lit le solde de `4711` dans les soldes ; l'« À faire » compte les opérations en attente sur leur index partiel.
3. La clôture lit le solde et refuse ; le refus s'inscrit au journal d'audit.
4. Règles : `comptabilite.md` (« Banque », « Clôture »), ligne LR16.2 ; `tableau-de-bord.md` (« À faire » de la comptabilité).

**Sources**

- PCG, version du 1er janvier 2026 (ANC), lu le 13/12/2026 : art. 1214-47.

**Questions au professionnel**

- Un mois après la fin du mois de l'opération est-il le bon délai pour l'« À faire », ou faut-il le relier au figement du mois ?
- Faut-il refuser la clôture, ou seulement l'arrêté des comptes, quand `4711` n'est pas soldé ?

**État.** Décision prise le 13/12/2026 (étude de complétude de la partie 16). Règles à compléter. Maquette : 152 (déjà « Compte d'attente 471 », à nommer `4711` en « Tenue dans PILIQI »), clôture. Réponse d'un professionnel : en attente.
```

### Texte de D3

```markdown
## D3 · Rapprochement bancaire et lettrage : ce que la loi demande, ce que PILIQI fait

**Question.** Le rapprochement bancaire et le lettrage sont-ils des obligations ? Que garde PILIQI de l'un et de l'autre, et que fait la clôture d'un écart ou d'un lettrage partiel ?

**Décision de Claude.**
- Aucun texte ne nomme le rapprochement bancaire ni le lettrage : ce sont des pratiques. La loi demande de justifier à l'inventaire l'existence et la valeur de chaque élément d'actif et de passif, dont le solde de chaque compte bancaire et de chaque compte de tiers ; le FEC porte le lettrage quand il existe. PILIQI les tient donc comme les moyens de cette justification, sans en faire une condition de la clôture.
- État de rapprochement : pour chaque compte bancaire et chaque relevé importé, à la date de fin du relevé : solde du relevé ; opérations du relevé pas encore affectées ; écritures du compte de banque absentes du relevé (chèques émis non débités, remises non créditées) ; solde du compte de banque ; écart. Il se calcule à la lecture ; « Arrêter l'état au JJ/MM » le garde, en ajout seul, avec son auteur et, si l'écart n'est pas nul, l'explication écrite de qui l'arrête.
- Lettrage : une ligne d'une table de lettrages, jamais une écriture modifiée ; il ne réunit que des lignes validées d'un même compte et d'un même compte auxiliaire ; total (code en majuscules) ou partiel (code en minuscules) ; un délettrage est une nouvelle ligne qui annule la précédente, l'historique restant entier. Le paiement d'une facture, l'avoir imputé et le crédit d'avoir utilisé, que PILIQI relie déjà à leur facture, se lettrent d'eux-mêmes, au nom de « PILIQI » ; tout autre lettrage est proposé, jamais créé seul.
- FEC : `EcritureLet` porte le code du lettrage en vigueur le jour de la production, `DateLet` sa date ; à blanc pour une ligne non lettrée.
- Clôture : elle montre, pour chaque compte bancaire, l'état de rapprochement au dernier jour de l'exercice et, pour les comptes de tiers, les lignes non lettrées ; un compte bancaire sans relevé qui couvre ce jour, ou un écart sans explication, demande une confirmation écrite (« Je clôture sans état de rapprochement justifié pour [compte] »), gardée au journal d'audit ; un lettrage partiel ne demande rien.

**Pourquoi**

- « L'inventaire est le contrôle annuel de l'existence et de la valeur de tous les éléments d'actif et de passif à la date de clôture » ; ses données sont « organisées de manière à justifier le contenu et le mode d'évaluation de chacun des postes du bilan » (C. com., R. 123-177 ; PCG, art. 1021-3).
- Le FEC porte « le lettrage de l'écriture comptable (à blanc si non utilisé) » et « la date de lettrage (à blanc si non utilisé) » ; ses écritures « sont classées par ordre chronologique de validation » (LPF, A. 47 A-1, VII, champs 14 et 15) ; la date de lettrage est celle de la validation du lettrage (BOI-CF-IOR-60-40-20, § 240, lu en résumé).
- Une écriture validée ne se modifie plus (PCG, art. 1031-3) : le lettrage ne peut donc pas s'écrire dans la ligne.
- Les extraits de compte établis par des tiers sont des pièces de la piste d'audit (BOI-TVA-DECLA-30-20-30-20, § 140).

**Ce que PILIQI fait**

1. « Banque » du dossier (R16.4) et « Affecter une opération » de la société montrent l'état de rapprochement de chaque relevé et « Arrêter l'état au JJ/MM » ; un compte sans relevé pour un mois passé dit « Aucun relevé ne couvre le [date] pour le compte [nom]. ».
2. « Lettrage » (N11.6, N16.3) : lettrage à la main, propositions, lettrage partiel, délettrage, historique.
3. Le FEC remplit `EcritureLet` et `DateLet` depuis la table des lettrages.
4. La clôture montre les états de rapprochement et les lignes non lettrées, et demande la confirmation écrite du cas sans état justifié.
5. Règles : `comptabilite.md` (« Banque », « Lettrage »), ligne LR16.3.

**Sources**

- Code de commerce, édition de codes.droit.org du 01/12/2026, lu le 13/12/2026 : R. 123-177.
- PCG, version du 1er janvier 2026 (ANC), lu le 13/12/2026 : art. 1021-3, 1031-3.
- LPF, édition de codes.droit.org du 27/11/2026, partie Arrêtés, lu le 13/12/2026 : A. 47 A-1, VII.
- BOFiP, BOI-CF-IOR-60-40-20 (version du 07/06/2017), § 70 et 240 ; BOI-TVA-DECLA-30-20-30-20 (version du 07/02/2018), § 140 : lus en résumé le 13/12/2026.

**Questions au professionnel**

- La confirmation écrite suffit-elle quand un compte bancaire n'a pas d'état de rapprochement justifié à la clôture, ou la clôture doit-elle être refusée ?
- Le lettrage automatique d'un paiement avec sa facture, au nom de PILIQI, convient-il au cabinet qui tient la comptabilité ?

**État.** Décision prise le 13/12/2026 (étude de complétude de la partie 16). Règles à compléter. Base : `rapprochements_bancaires` (dossier) existe ; celle de la société s'écrit avec les tables de l'étude 11. Maquette : R16.4, N16.3, N16.4. Réponse d'un professionnel : en attente.
```

### Texte de D4

```markdown
## D4 · La facture reçue de matières premières s'importe en charge

**Question.** Comment une facture reçue de matières premières ou d'approvisionnements, qui « reste une facture reçue … puis à comptabiliser à l'étape 5 » (`facture-electronique.md`), entre-t-elle dans la comptabilité de la société, et sa TVA dans la CA3 ?

**Décision de Claude.**
- Elle s'importe en charge, comme une facture de frais, sous un type de charge « Matières premières et fournitures » (`601`) ou « Autres approvisionnements » (`602`), ajoutés à la table datée des types de charge ; la TVA déductible va en `44566`, le fournisseur en `401` ; elle ne crée jamais de produit ni d'entrée en stock.
- Le stock de matières premières à la clôture est une écriture d'inventaire saisie (`31` contre `6031`), avec sa pièce interne (D1) ; PILIQI ne le compte pas.
- Le geste est celui des charges : le propriétaire et qui a la case « Charges : voir, ajouter, saisir et valider », donc le cabinet lié comme l'expert-comptable déclaré.

**Pourquoi**

- « Les opérations sont enregistrées dans les comptes dont l'intitulé correspond à leur nature » (PCG, art. 1011-5) ; le PCG range les matières premières en `601` « Achats stockés - Matières premières et fournitures » et leur stock en `31` et `6031` (art. 1121-1, liste des comptes).
- La TVA d'une facture d'achat ne se déduit que sur la facture (CGI, art. 271, lu par `charges-et-tva.md`) ; la charge validée l'emporte déjà dans la CA3 par `TvaDeLaPeriode`, ce qu'une écriture saisie ne ferait pas, la CA3 se calculant depuis les documents.
- La facture reçue est la pièce de l'écriture, qui garde le lien de la piste d'audit (CGI, art. 289, VII, 1° ; BOI-TVA-DECLA-30-20-30-20, § 150).

**Ce que PILIQI fait**

1. Dans « Factures reçues » de l'établissement et dans « Pièces » du comptable, une facture de matières premières a « Importer en charge », comme une facture de frais (`facture-electronique.md`, l. 45).
2. La table datée des types de charge reçoit les deux types, avec leur compte.
3. La charge validée donne son écriture générée au journal `CH`.
4. Règles : les lignes 43 de `facture-electronique.md` et 23 de `achats-et-stock.md` sont dans la partie « Décisions de l'éditeur », sans marque « décision de Claude » (l. 23 sous la décision du 08/12/2026) : leurs mots restent, D4 les complète seulement, en disant comment la facture se comptabilise ; `charges-et-tva.md` reçoit les deux types ; ligne LR16.5.

**Sources**

- PCG, version du 1er janvier 2026 (ANC), lu le 13/12/2026 : art. 1011-5 ; liste des comptes (`601`, `602`, `6031`, `31`).
- CGI, édition de codes.droit.org du 21/11/2026, lu le 13/12/2026 : art. 289, VII, 1°.
- BOFiP, BOI-TVA-DECLA-30-20-30-20 (version du 07/02/2018), § 150, lu en résumé le 13/12/2026.

**Questions au professionnel**

- Un fabricant qui tient un stock de matières premières doit-il le suivre en quantités dans PILIQI, ou l'écriture d'inventaire saisie suffit-elle ?

**État.** Décision prise le 13/12/2026 (étude de complétude de la partie 16). Règles à compléter (`facture-electronique.md`, `achats-et-stock.md`, `charges-et-tva.md`). Maquette : « Factures reçues » (partie 9) et « Pièces » (R16.3, N16.1). Réponse d'un professionnel : en attente.
```

### Texte de D5

```markdown
## D5 · Brouillard, équilibre et validation d'une écriture saisie

**Question.** Un brouillard peut-il s'enregistrer déséquilibré ? Qu'exige la validation ?

**Décision de Claude.**
- Un brouillard s'enregistre tel qu'il est, déséquilibré ou sans pièce : la liste le marque « Déséquilibrée : il manque [montant] au [débit | crédit]. » ou « Pièce à indiquer ». Il n'entre ni dans un état, ni dans les soldes, ni dans le FEC (`comptabilite.md`, l. 25).
- La validation exige : au moins deux lignes ; chaque ligne d'un seul côté et non nulle ; le total du débit égal au total du crédit au centime ; des comptes de la liste en vigueur (ou du plan du dossier) ; un compte auxiliaire sur chaque ligne d'un compte de tiers ; la pièce (D1) ; une date dans un exercice ouvert, ramenée au premier jour du premier mois ouvert si son mois est figé (`comptabilite.md`, l. 28). La base refuse toute validation qui manque l'une d'elles.
- La date de validation est le jour où le brouillard devient définitif ; le numéro se donne à ce moment.

**Pourquoi**

- « Les écritures sont passées selon le système dit "en partie double" […] une écriture qui établit une équivalence entre ce qui est porté au débit et ce qui est porté au crédit » (PCG, art. 1031-1).
- Le caractère définitif est assuré « par une procédure de validation, qui interdit toute modification ou suppression de l'enregistrement » (PCG, art. 1031-3) ; la date de validation est celle où une écriture saisie au brouillard devient définitive (BOI-CF-IOR-60-40-20, § 250, lu en résumé).
- Le FEC classe les écritures « par ordre chronologique de validation » (LPF, A. 47 A-1, VII).

**Ce que PILIQI fait**

1. Totaux et écart se calculent dans la page, sans appel au serveur (`cahier/5`, L55) ; « Valider » n'apparaît que si tout est rempli.
2. Le déclencheur de validation contrôle l'équilibre, la pièce, les comptes et la période (`cahier/2` : `ecritures_equilibree_a_la_validation`, `ecritures_periode_ouverte`, à compléter de la pièce).
3. Qui modifie le brouillard d'un autre : Q16.6.
4. Règles : `comptabilite.md` (« Écritures »), ligne LR16.1.

**Sources**

- PCG, version du 1er janvier 2026 (ANC), lu le 13/12/2026 : art. 1031-1, 1031-3, 1031-4.
- LPF, édition de codes.droit.org du 27/11/2026, partie Arrêtés, lu le 13/12/2026 : A. 47 A-1, VII.
- BOFiP, BOI-CF-IOR-60-40-20 (version du 07/06/2017), § 250, lu en résumé le 13/12/2026.

**Questions au professionnel**

- Faut-il un délai au-delà duquel un brouillard ancien s'annonce à l'« À faire » (par exemple au figement de son mois) ?

**État.** Décision prise le 13/12/2026 (étude de complétude de la partie 16). Règles à compléter. Maquette : N16.2 ; N13.4 (brouillard de l'assistante). Réponse d'un professionnel : en attente.
```

### Texte de D6

```markdown
## D6 · « Recettes et dépenses » d'un dossier BNC n'est pas le livre-journal de l'article 99

**Question.** La page « Recettes et dépenses » d'un dossier au régime de la déclaration contrôlée (137, Dr A. K.), bâtie sur les lignes de la banque, tient-elle lieu du livre-journal des recettes et des dépenses ?

**Décision de Claude : non.**
- La page est un outil du cabinet pour préparer la 2035 : elle classe les lignes de la banque par catégorie, chaque classement proposé par PILIQI et validé par un rôle qui valide, jamais fait seul.
- Elle le dit : « Ce relevé ne remplace pas votre livre-journal des recettes et des dépenses : il ne dit ni l'identité de chaque client ni la forme de chaque versement. »
- PILIQI ne reçoit jamais l'identité des patients d'un professionnel de santé ; le livre-journal reste celui du professionnel.
- Le document des immobilisations (date d'acquisition, prix de revient, amortissements, cession) se tient dans le dossier, sur ses immobilisations.

**Pourquoi**

- Les contribuables au régime de la déclaration contrôlée « sont tenus d'avoir un livre-journal servi au jour le jour et présentant le détail de leurs recettes et de leurs dépenses professionnelles » ; il « comporte, quelle que soit la profession exercée, l'identité déclarée par le client ainsi que le montant, la date et la forme du versement des honoraires » ; ils tiennent aussi un document des éléments d'actif et de leurs amortissements (CGI, art. 99, dans sa rédaction issue de la loi n° 2026-103 du 19/02/2026, art. 126).
- Une ligne de banque ne dit ni l'identité du client, ni chaque versement quand il s'agit d'une remise ou d'un virement groupé (Assurance maladie).

**Ce que PILIQI fait**

1. 137 (R16.4) dit la phrase ci-dessus et ne promet aucun classement automatique (F16.10).
2. Chaque classement est une proposition ; le valider s'inscrit au journal des dossiers.
3. Règles : `cabinets.md` ou `equipe-du-cabinet.md` (dossiers non liés), ligne LR16.7.

**Sources**

- CGI, édition de codes.droit.org du 21/11/2026, lu le 13/12/2026 : art. 99.

**Questions au professionnel**

- Le cabinet qui tient la comptabilité d'un professionnel de santé peut-il tenir lui-même le livre-journal de l'art. 99, et à quelles conditions de secret ?

**État.** Décision prise le 13/12/2026 (étude de complétude de la partie 16). Règles à compléter. Maquette : R16.4 (137). Réponse d'un professionnel : en attente.
```

### Complément de cahier/4 · R94 (à ajouter à l'entrée existante)

- **Ce sur quoi repose la décision, à compléter par :** « PCG, version du 1er janvier 2026 publiée par l'ANC, relu le 13/12/2026 : art. 1011-1 à 1011-5, 1021-1 à 1021-3, 1031-1 à 1031-4, 1032-1 et 1032-2, au même texte que la version de 2025. Ces articles portaient avant le règlement ANC n° 2022-06 les numéros 911-1 à 911-5, 912-1 à 912-3, 921-1 à 921-4, 922-1 et 922-2 (recueil des normes comptables de l'ANC du 1er janvier 2022, lu le 13/12/2026, p. 513) : un texte qui cite encore « art. 911-1 à 912-3 » vise les articles 1011-1 à 1021-3 ; l'article 911-1 en vigueur est le tableau de financement. Le LPF (L. 47 A, I) renvoie encore aux « articles 420-1 et suivants du plan comptable général », ancienne numérotation sans effet sur la règle. Code de commerce, édition de codes.droit.org du 01/12/2026, lu le 13/12/2026 : R. 123-173 dit « identifiés et datés dès leur établissement », sans « numérotés », que le PCG (art. 1021-1) ajoute ; PILIQI suit le PCG. »
- **État, à compléter par :** « Complétée le 13/12/2026 (étude de complétude de la partie 16). »

### Complément de cahier/4 · R97 (à ajouter à l'entrée existante)

- **Ce sur quoi repose la décision, à compléter par :** « LPF, A. 47 A-1, VII, lu mot pour mot le 13/12/2026 dans l'édition de codes.droit.org du 27/11/2026 (partie Arrêtés) : écritures « classées par ordre chronologique de validation », « après opérations d'inventaire, hors écritures de centralisation et hors écritures de solde des comptes de charges et de produits » ; `CompAuxNum`, `CompAuxLib`, `EcritureLet`, `DateLet`, `Montantdevise` et `Idevise` « à blanc si non utilisé(s) ». »
- **Ce que PILIQI fait, nouveau point :** « Le FEC qu'un cabinet lié remet en « Tenue par mon cabinet » passe les mêmes contrôles avant la remise ; sa copie dans la société garde le fichier, son empreinte, sa description, l'exercice, l'auteur et la date (ligne d'isolation IL16.1 de l'étude de la partie 16). Le nom d'un compte auxiliaire (`CompAuxLib`) est celui que la comptabilité tient, jamais lu dans la fiche du client ou du fournisseur par un compte du cabinet (IL16.3). »
- **État, à compléter par :** « Complétée le 13/12/2026 (étude de complétude de la partie 16). »

### Complément de cahier/4 · R170 (à ajouter à l'entrée existante)

- **Ce que PILIQI fait, nouveau point :** « Le plan non personnalisé est celui de la comptabilité de la société. La comptabilité d'un dossier du cabinet (« Tenue par mon cabinet », dossier non lié) suit le plan standard de son cabinet, que le propriétaire du cabinet règle (`equipe-du-cabinet.md`, « méthodes du cabinet ») ; le FEC qu'il remet porte les comptes de ce plan. Les comptes de nature (`701`, `704`, `601`) : Q16.7 de l'étude de la partie 16. »
- **État, à compléter par :** « Complétée le 13/12/2026 (étude de complétude de la partie 16). »

### Complément de cahier/4 · R173 (à ajouter à l'entrée existante)

- **Ce que PILIQI fait, nouveau point :** « Chaque geste de la tenue se fait sur les mêmes lignes de la comptabilité de la société, par le cabinet lié dans le dossier et par l'expert-comptable déclaré dans l'espace de la société (tableau 2.1 de l'étude de la partie 16) ; les rôles du dossier ne partagent que le travail interne du cabinet. »
- **État, à compléter par :** « Complétée le 13/12/2026 (étude de complétude de la partie 16). »

### Lignes du tableau récapitulatif

```markdown
| D1 | Pièce de chaque écriture saisie | Validation refusée sans pièce : document de PILIQI, fichier reçu, opération bancaire ou pièce interne numérotée par exercice ; brouillard permis sans pièce | `comptabilite.md` | Décision prise le 13/12/2026 (partie 16) ; règles à écrire ; maquette à faire (N16.2) ; réponse en attente |
| D2 | Compte d'attente `4711` | Mise en attente par geste et motif ; « À faire » après le mois qui suit ; clôture refusée tant qu'il n'est pas soldé | `comptabilite.md`, `tableau-de-bord.md` | Décision prise le 13/12/2026 (partie 16) ; règles à écrire ; réponse en attente |
| D3 | Rapprochement bancaire et lettrage | Pratiques, pas obligations ; état de rapprochement par relevé, arrêté et expliqué ; lettrage en table à part, ajout seul, automatique pour les paiements reliés ; FEC `EcritureLet`, `DateLet` ; la clôture avertit et demande une confirmation écrite | `comptabilite.md` | Décision prise le 13/12/2026 (partie 16) ; règles à écrire ; maquette à faire (R16.4, N16.3, N16.4) ; réponse en attente |
| D4 | Facture reçue de matières premières | Importée en charge, types `601` et `602` ; jamais de produit ni de stock ; stock de clôture par écriture d'inventaire | `facture-electronique.md`, `achats-et-stock.md`, `charges-et-tva.md` | Décision prise le 13/12/2026 (partie 16) ; règles à écrire ; réponse en attente |
| D5 | Brouillard, équilibre, validation | Brouillard libre ; validation : deux lignes, équilibre au centime, comptes valides, auxiliaire, pièce, période ouverte | `comptabilite.md` | Décision prise le 13/12/2026 (partie 16) ; règles à écrire ; maquette à faire (N16.2) ; réponse en attente |
| D6 | « Recettes et dépenses » d'un dossier BNC | Outil du cabinet, jamais le livre-journal de l'art. 99 ; classements proposés ; aucune identité de patient | `equipe-du-cabinet.md` | Décision prise le 13/12/2026 (partie 16) ; règles à écrire ; maquette à faire (R16.4) ; réponse en attente |
```

## 5. Questions pour l'éditeur

Chaque question a trois options au plus ; l'option a est recommandée et s'applique sans réponse, sauf Q16.2, qui touche une décision de l'éditeur déjà écrite et reste ouverte.

### Q16.1 · Le dossier d'un client lié dont l'exercice est « Tenue hors de PILIQI » tient-il une comptabilité ?

Le propriétaire peut choisir « Tenue hors de PILIQI par mon expert-comptable » même avec un cabinet lié, par exemple quand son lien n'ouvre pas tout ce que demande la « Tenue par mon cabinet » (`comptabilite.md`, l. 16 et 17). Les règles ne disent pas si le dossier du cabinet tient alors une comptabilité.

- **a (recommandée) : oui, comme un dossier non lié.** Le dossier tient sa comptabilité, production du cabinet, avec les pages de la « Tenue par mon cabinet » (R16.3 à R16.6) ; ses pièces sont celles que le lien ouvre et celles que le cabinet importe (relevés, factures déposées). Le bandeau dit « Tenue hors de PILIQI : la société ne reçoit pas de FEC dans PILIQI ; vous le lui remettez vous-même. » Aucune remise ni copie dans la société. Conséquence : un seul outil pour tous les dossiers ; rien ne change pour la société.
- **b : non.** « Comptabilité » dit « La société tient cet exercice hors de PILIQI » ; le cabinet exporte les écritures de gestion, si le lien les lui ouvre, et travaille ailleurs. Conséquence : le cabinet a deux outils pour ses clients liés.
- **c : la « Tenue hors de PILIQI » n'est plus offerte avec un cabinet lié.** Conséquence : contredit `comptabilite.md`, l. 14 à 17, qui l'offre à toute société ; le propriétaire dont le lien est insuffisant n'a plus que « Tenue dans PILIQI ».

### Q16.2 · La synthèse du dossier garde-t-elle ses tuiles et son graphique ?

Les synthèses (111, 142 et leurs jumelles) montrent le chiffre d'affaires, le résultat provisoire, la trésorerie, les clients à encaisser, les fournisseurs à payer, la TVA de la période et le chiffre d'affaires par mois. `cabinets.md`, l. 24 (décision de l'éditeur) : « Ni le cabinet lié ni l'expert-comptable déclaré ne voient les chiffres clés ni les graphiques du tableau de bord de leur client : ils ont dans leur espace ce dont ils ont besoin. » Ces tuiles ne sont pas celles du tableau de bord : elles se lisent dans la comptabilité que le comptable tient, et 093 les montre déjà à la société et, par lui, à l'expert-comptable déclaré (E14.4).

- **a (recommandée) : les garder, lues dans la comptabilité.** En « Tenue dans PILIQI », dans les soldes de la comptabilité de la société, que le cabinet lit déjà (`isolation-cabinets.md`, l. 28) ; en « Tenue par mon cabinet » et pour un dossier non lié, dans ceux du dossier. Chaque tuile dit « selon la comptabilité au [date] » ; la TVA seulement quand le comptable voit la TVA de la société ; rien quand le lien est insuffisant ; seulement pour les rôles qui lisent la comptabilité. Conséquence : parité avec 093 ; lecture de soldes, jamais des ventes du jour.
- **b : les retirer.** La synthèse garde l'avancement, les échéances, l'équipe, les contrôles, la mission et l'activité ; les chiffres par mois restent dans « Ventes et achats » (`cabinets.md`, l. 20). Conséquence : lecture stricte de l. 24.
- **c : un tableau des chiffres par mois, sans tuiles ni graphique.** Les ventes, achats, charges, TVA et stock de `cabinets.md`, l. 20.

Cette question touche une décision de l'éditeur : elle reste ouverte. R16.1 est dessiné avec a, marqué « Q16.2 », pour que l'éditeur le voie ; s'il lit l. 24 comme couvrant ces tuiles, b s'applique.

### Q16.3 · Que montre l'onglet « Pièces » quand l'exercice est « Tenue dans PILIQI » ?

- **a (recommandée) : les seules pièces qui attendent un geste.** Justificatifs déposés, factures électroniques reçues pas encore importées (frais, matières premières : D4), pièces de paie, d'emprunt ou de juridique déposées. Chacune devient une charge (case « Charges »), la pièce d'une écriture saisie (D1) ou d'une opération bancaire, ou se classe (motif écrit) ou part en question au client. Les documents de PILIQI (factures, tickets et Z, paiements, avoirs, factures d'achat, charges validées) n'y sont pas : ils ont leur écriture générée ; une ligne dit « [n] documents de PILIQI comptabilisés d'eux-mêmes ce mois » (`totaux_pieces_jour`) et mène à « Ventes et achats ». Aucune pièce ne devient une facture d'achat (`achats-et-stock.md`, l. 23). La même page sert l'expert-comptable déclaré (N16.1). Conséquence : pas de double pointage des documents de PILIQI.
- **b : toutes les pièces, documents de PILIQI compris**, ceux-ci marqués « Comptabilisée par PILIQI ». Conséquence : doublon avec « Ventes et achats ».
- **c : pas d'onglet « Pièces » en « Tenue dans PILIQI »** ; les dépôts se traitent depuis les échanges (partie 15) et « Charges ». Conséquence : pas de file unique de ce qui reste à faire.

### Q16.4 · En « Tenue par mon cabinet », les écritures du dossier tirées des documents de PILIQI naissent-elles seules ?

- **a (recommandée) : proposées, prêtes à valider.** Chaque document que le lien ouvre donne dans « Pièces » du dossier une proposition bâtie par les mêmes règles de génération que la comptabilité de la société (code commun), depuis le document lui-même, jamais depuis les écritures de la société (IL16.2) ; un rôle qui valide les valide d'un geste, par journal et par mois (« Valider les 15 propositions prêtes »). Le « 15 factures … comptabilisées automatiquement » de 113 devient « 15 propositions prêtes ». Conséquence : le cabinet répond de chaque écriture de son FEC, validée par lui.
- **b : automatiques.** Les écritures naissent validées dans le dossier, au nom de « PILIQI ». Conséquence : le FEC remis porte des écritures que personne du cabinet n'a validées.
- **c : rien de proposé.** Le cabinet saisit ou importe. Conséquence : travail en double.

### Q16.5 · Au rattachement, que devient la copie d'un exercice tenu dans PILIQI ?

`cabinets.md`, l. 105 (décision du 09/12/2026), copie dans le dossier « la comptabilité générale de chaque exercice » que l'expert-comptable déclaré a tenue dans l'espace de la société. Pour un exercice « Tenue dans PILIQI », le cabinet lié la lit déjà dans la société (`isolation-cabinets.md`, l. 28) : la copie en fait une seconde version.

- **a (recommandée) : une archive en lecture seule.** La copie se fait, comme le veut l. 105, et se marque « Copie du JJ/MM/AAAA : la comptabilité de la société fait foi » ; aucune écriture ne s'y ajoute. L'exercice en cours se tient selon le choix du propriétaire : dans la société (« Tenue dans PILIQI »), ou dans le dossier (« Tenue par mon cabinet »), qui part alors des à-nouveaux du dernier exercice clos. Conséquence : jamais deux comptabilités vivantes d'un même exercice.
- **b : pas de copie des exercices tenus dans PILIQI**, seulement des charges et des déclarations. Conséquence : contredit l. 105 ; la question resterait ouverte.
- **c : la copie devient la comptabilité du dossier.** Conséquence : deux versions vivantes d'un même exercice.

### Q16.6 · Qui modifie ou supprime le brouillard d'un autre ?

`comptabilite.md`, l. 25 : « une écriture saisie […] naît au brouillard, que qui tient la comptabilité modifie ou supprime ». Le propriétaire, l'expert-comptable déclaré et les membres du cabinet lié tiennent la même comptabilité ; l'assistant n'y saisit qu'au brouillard.

- **a (recommandée) : son auteur et qui peut valider.** Le propriétaire, chaque compte de l'expert-comptable déclaré, et, dans le cabinet lié, le collaborateur comptable, le chef de mission et le signataire ; l'assistant ne touche que les siens. Le brouillard dit son auteur et, s'il a changé, « modifié par [nom] le JJ/MM » ; chaque changement s'inscrit au journal d'audit de la société. Conséquence : le travail de l'assistant se reprend sans se perdre.
- **b : son auteur seul ;** les autres le valident tel quel ou le refusent avec un motif. Conséquence : un brouillard d'un membre absent bloque la période.
- **c : quiconque tient la comptabilité, assistant compris.** Conséquence : l'assistant peut défaire le travail d'un autre.

### Q16.7 · Les ventes de produits fabriqués, les travaux et les matières premières vont-ils sur leurs comptes de nature ?

`comptabilite.md`, l. 34 et 39 (décision de Claude du 12/12/2026) : les ventes vont en `707` ou `706`, les achats en `607`. Le PCG veut chaque opération sur le compte de sa nature (art. 1011-5) et range les ventes de produits finis en `701`, les travaux en `704` (art. 1222-70). Un fabricant (Atelier Morel, menuiserie) ou un établissement « Chantiers » voit ses ventes en ventes de marchandises : son compte de résultat montre une marge commerciale qui n'en est pas une, et la liasse aussi (C16.2).

- **a (recommandée) : ajouter `701` et `704` à la liste datée.** `701` pour une ligne d'un produit marqué « Fabriqué par l'établissement » (champ du catalogue à ajouter), `704` pour une ligne de travaux d'un établissement « Chantiers » ; `601` et `602` par D4 ; la liste se date, rien d'enregistré ne change (`comptabilite.md`, l. 31). Conséquence : comptes annuels justes ; un champ de plus au produit.
- **b : garder `707` et `706`,** la documentation le disant, le cabinet reclassant par écriture d'inventaire. Conséquence : un reclassement à chaque clôture.
- **c : `701` pour tout établissement qui coche une activité de fabrication,** sans champ du produit. Conséquence : une revente du même établissement part en `701` à tort.

## 6. Écrans à moderniser, écrans de la société à compléter, écrans nouveaux et défauts

Images « Tel qu'il est » : `maquette-et-cahier/modeles/ecrans/`. Dans chaque entrée, « Changé », « Ajout » et « Retiré » disent ce qui change, avec la raison ; tout le reste de l'écran se garde.

### Ce qui vaut pour les sept onglets d'un dossier (dit ici une seule fois)

- **Changé** : le style de l'espace du cabinet (cartes, pastilles, tableaux qui deviennent des fiches au téléphone), comme N13.4 ; le fil d'Ariane « Clients › Dossier 0427 » devient « Dossiers › Dossier 0427 » et le menu prend les noms de R13.1 (Accueil, Dossiers, Membres et équipes) ; l'état du lien prend les noms de R13.3 (« Non lié », « Invitation envoyée », « Lié », « Lien terminé ») au lieu de « Espace client non relié » (F16.21).
- **Ajout** :
  - sous l'en-tête, le bandeau de la tenue de l'exercice en cours, comme N13.4 : « Tenue dans PILIQI · Vous tenez la comptabilité de la société, dans son propre grand livre. », « Tenue par mon cabinet · Vous tenez la comptabilité dans votre dossier ; le FEC que vous remettez devient celui de la société. », « Tenue hors de PILIQI » (Q16.1 a), « Client non lié · La comptabilité est celle de votre dossier. » ;
  - la ligne « Votre rôle dans ce dossier : [rôle] » (`equipe-du-cabinet.md`, l. 41) ;
  - les bannières d'état, une seule à la fois, la plus forte d'abord : « Le lien avec [client] a pris fin le JJ/MM/AAAA » (N13.4 : production en lecture, rien du client) ; « La société [client] est suspendue » (`isolation-cabinets.md`, l. 29 : lecture seule, aucun geste) ; « Ce dossier n'a pas de signataire » (N13.2) ; « Le lien ne vous ouvre pas tout ce que demande la tenue de la comptabilité » (N13.4) ;
  - les onglets selon la tenue : en « Tenue dans PILIQI », « Comptabilité » (N13.4) remplace « Écritures » et « Comptes » ; sinon « Écritures » et « Comptes » restent. « Stock et occasions » est déjà retiré (partie 14).
- **Retiré** : le bandeau « Écran proposé par le cahier des charges » (F16.1) ; un membre sans rôle dans le dossier lit « Page introuvable. » (N13.2).

### Écrans de l'espace du cabinet, modernisés (7 entrées pour 40 écrans)

#### R16.1 · Synthèse du dossier

- **Images « Tel qu'il est »** : `cabinet/111-atelier-morel-synthese.webp` (vue), `cabinet/142-lebrun-mobile-synthese.webp` (vue), `cabinet/123-hotel-des-tilleuls-synthese.webp`, `cabinet/135-dr-a-k-synthese.webp`, `cabinet/156-mobile-express-synthese.webp`, `cabinet/170-troc-multimedia-synthese.webp`, `cabinet/184-maison-ferrand-synthese.webp` (non ouvertes, même fonction `tSyn` ; 135 passe par `synBnc` et `inviteBlock`). Jumelles de la liste des 86 : 070 à 076 (E16.2).
- **Tel qu'il est (111, 142)** : tuiles « Chiffre d'affaires 2027 », « Résultat provisoire », « Trésorerie », « Clients à encaisser », « Fournisseurs à payer », « TVA de novembre » ou « du 4e trimestre » ; graphique du chiffre d'affaires par mois (2026 en info-bulle pour 0427) ; « Avancement de novembre » (pièces, banque, TVA) ; « Prochaines échéances » (quatre, « Tout voir ») ; « Équipe du dossier » ; « Contrôles en continu » ; « Mission 2027 » avec les honoraires par mois ; « Activité sur le dossier ».
- **Changé** :
  - les tuiles et le graphique se lisent dans les soldes de la comptabilité que le comptable tient et disent « selon la comptabilité au [date] » (Q16.2 a, marqué « Q16.2 » sur l'image) ; la tuile TVA ne se montre que si le comptable voit la TVA de la société (M16.39, F16.18) ;
  - « Comptable au quotidien » devient « Collaborateur comptable » (F16.4) ;
  - dans « Contrôles en continu », « 13 opérations à traiter · écart 22 218,19 € » devient « 13 opérations à affecter · écart du rapprochement 0,00 € » (F16.17) ; « Banque · 23 / 36 opérations rapprochées » devient « opérations affectées » ;
  - la date du jour remplace le 30/11 écrit en dur (F16.6).
- **Ajout** :
  - la tenue de l'exercice en cours et du précédent, avec l'état de chacun (ouvert, dernier mois figé, clos le JJ/MM/AAAA) (M16.10) ;
  - dans « Prochaines échéances », les entrées de l'« À faire » de la comptabilité : « Le mois de [mois] se fige de lui-même le JJ/MM. », « L'exercice s'est terminé le JJ/MM/AAAA : sa clôture est à faire. » (`tableau-de-bord.md`, l. 44), « [n] opérations bancaires attendent leur compte depuis plus d'un mois. » (D2) ;
  - lien insuffisant : à la place des tuiles, « Le lien ne vous ouvre pas tout ce que demande la tenue de la comptabilité. » (M16.36) ;
  - pour 135 (BNC) : la phrase de D6 sous « Recettes et dépenses ».
- **Retiré** : les honoraires de « Mission 2027 » (« 890 € HT par mois », « 780 € HT par mois ») pour les rôles qui ne les lisent pas, seuls le propriétaire, le signataire et le chef de mission les gardant (F16.2) ; la liste des missions reste.
- **Vitesse** : tuiles et graphique dans `soldes_des_comptes_jour` ou `soldes_comptes_dossier_jour` ; avancement des pièces dans `totaux_pieces_jour` et l'index des suivis ; avancement de la banque sur l'index partiel des opérations non affectées ; échéances sur (societe_id, dossier_id, date), vingt jours (`developpement.md`, l. 61) ; activité sur M16.52, huit lignes.

#### R16.2 · Fiche du dossier (point D17)

- **Images « Tel qu'il est »** : `cabinet/112-atelier-morel-fiche.webp` (vue), `cabinet/124-hotel-des-tilleuls-fiche.webp`, `cabinet/136-dr-a-k-fiche.webp`, `cabinet/143-lebrun-mobile-fiche.webp`, `cabinet/157-mobile-express-fiche.webp`, `cabinet/171-troc-multimedia-fiche.webp`, `cabinet/185-maison-ferrand-fiche.webp` (non ouvertes, même fonction `pgFiche`).
- **Tel qu'il est (112)** : cartes « Identité », « Fiscalité », « Mission et équipe » (honoraires, budget temps 118,5 h sur 142, « Gérer l'équipe »), « Social », « Lien avec le client » (puces Factures, Pièces, Banque, Paie, Juridique, « 5 autorisations accordées », « Mettre fin au lien »), « Dossier permanent » 6/6, « Prochaines obligations ». En vue miroir : « La fiche que tient votre cabinet, à l'identique ».
- **Changé** :
  - « Lien avec le client » montre les huit cases, les établissements ouverts et les cinq partages tels que le client les règle (`cabinets.md`, l. 18 et 37), au lieu des puces (F16.5) ; « Mettre fin au lien » suit R13.3 (code de double authentification) ;
  - l'identité légale et les réglages fiscaux communs d'un client lié se lisent dans la société par le lien (`isolation-cabinets.md`, l. 20), avec « lu le [date] » ; ceux d'un dossier non lié se saisissent.
- **Ajout** :
  - une carte « Comptabilité » (M16.11) : exercices (dates, tenue, état, dernier mois figé), plan de comptes (« Plan de la société, tenu par PILIQI » en « Tenue dans PILIQI » ; plan standard du cabinet sinon, LR16.9), journaux ;
  - une carte « Banques » : comptes bancaires (banque, IBAN masqué sauf les quatre derniers chiffres), mode d'entrée des relevés (« partagés par la société » ou « importés par le cabinet »), dernier relevé et relevé manquant (M16.15) ;
  - la ligne du rôle et le bouton « Gérer l'équipe » au propriétaire seul (N13.2).
- **Retiré** :
  - honoraires et budget temps pour les rôles qui ne les lisent pas (F16.2) ;
  - dans « Dossier permanent », la ligne « Pièce d'identité du dirigeant et bénéficiaires effectifs » et son état, qui passent dans la vigilance du dossier, lue par le signataire, le responsable du dispositif et le propriétaire, jamais en vue miroir (F16.3).
- **Vitesse** : une fiche, une ligne par carte ; les exercices et les comptes bancaires du dossier, quelques lignes chacun.

#### R16.3 · Pièces (point D18)

- **Images « Tel qu'il est »** : `cabinet/113-atelier-morel-pieces.webp` (vue), `cabinet/125-hotel-des-tilleuls-pieces.webp` (vue), `cabinet/144-lebrun-mobile-pieces.webp`, `cabinet/158-mobile-express-pieces.webp`, `cabinet/172-troc-multimedia-pieces.webp`, `cabinet/186-maison-ferrand-pieces.webp` (non ouvertes, même fonction `tPieces`).
- **Tel qu'il est (113, 125)** : filtres « À traiter », « Comptabilisées », « Rejetées », « Toutes » ; « [n] factures de novembre déjà comptabilisées automatiquement (plateforme agréée, ventes Piliqi) » ; liste des pièces (origine « Photo (application mobile) » ou « Déposée par le client », puces « Lecture 84 % », « Doublon », « Immobilisation », « Avoir ») ; détail : la pièce avec ses zones lues, l'« Écriture proposée » (journal, comptes, débit, crédit, « Équilibrée et conforme au total du Z »), « Valider l'écriture », « Rejeter », « Poser une question », l'encadré d'immobilisation et « Rapprocher aussi l'opération bancaire ».
- **Changé** :
  - « Tenue dans PILIQI » : la liste ne garde que les pièces qui attendent un geste (Q16.3 a) ; les gestes deviennent « Importer en charge » (frais, matières premières : D4), « Joindre à une écriture » (D1), « Joindre à une opération bancaire », « Classer sans écriture » (motif écrit), « Poser une question » ; la proposition montre les comptes de la société (`6…`, `44566`, `401` et l'auxiliaire tel qu'écrit sur la pièce) et son journal (`CH`) ;
  - « Tenue par mon cabinet » et dossier non lié : « [n] factures … comptabilisées automatiquement » devient « [n] propositions prêtes · Valider » par journal et par mois (Q16.4 a, F16.13) ;
  - le Z d'un établissement qui encaisse dans PILIQI n'arrive jamais en photo : il est la clôture de caisse lue sous « Clôtures de caisse : voir » ; la photo d'un Z reste pour un dossier non lié (F16.14).
- **Ajout** :
  - les gestes selon le rôle (« Valider » au collaborateur comptable et au-dessus ; l'assistant propose au brouillard ; la consultation lit) et le refus « Votre rôle dans ce dossier ne permet pas de valider. » (M16.34) ; sans signataire, « Valider » sous cadenas (M16.35) ;
  - filtres « Mois » et « Établissement » (établissements ouverts seulement) ;
  - à la fin d'un mois, « [n] pièces de [mois] sans écriture » (M16.25) ; exercice clos : lecture seule.
- **Retiré** : rien d'autre que le bandeau. La puce « Lecture 84 % » se garde, marquée « attend le choix de l'éditeur (S115) » (`cahier/5`, L56).
- **Vitesse** : pièces à traiter sur l'index partiel de M16.50 (dossier) ou les justificatifs déposés « À traiter » sur leur index (société) ; documents de PILIQI du mois dans `totaux_pieces_jour` ; 50 par page.

#### R16.4 · Banque (et « Recettes et dépenses » d'un BNC)

- **Images « Tel qu'il est »** : `cabinet/115-atelier-morel-banque.webp` (vue), `cabinet/137-dr-a-k-recettes-et-depenses.webp` (vue), `cabinet/127-hotel-des-tilleuls-banque.webp`, `cabinet/161-mobile-express-banque.webp`, `cabinet/175-troc-multimedia-banque.webp`, `cabinet/189-maison-ferrand-banque.webp` (non ouvertes, même fonction `tBanque`) ; `cabinet/147-lebrun-mobile-banque.webp`, déjà modernisé par N13.4 (`en-cours/images-module-13/N13.4-comptabilite-tenue-par-le-cabinet-banque.html`), que cette entrée prolonge.
- **Tel qu'il est (115)** : filtres « À traiter 10 », « Rapprochées 24 », « Toutes 34 » ; « Valider les 4 propositions prêtes » ; chaque opération avec sa proposition (compte, règle, pièce, lettrage automatique) et « Valider », « Affecter », « Voir la pièce », « Demander au client » ; « État de rapprochement » (solde du relevé 93 488,17 €, opérations pas encore comptabilisées −19 302,51 €, chèques émis −1 260,00 €, solde du 512 72 925,66 €, écart 0,00 €) ; encadré « En clair ». **137** : « Espace client non relié », « Le Dr A. K. n'a pas encore relié son espace Piliqi », trois promesses, « Inviter le Dr A. K. à relier son espace ».
- **Changé** :
  - « Tenue dans PILIQI » : l'onglet lit les relevés que la société importe et partage (N10.5, au style du cabinet) ; « Affecter » mène à « Comptabilité › Affecter une opération » (N13.4) ; ni le cabinet ni l'expert-comptable déclaré n'importent un relevé de la société (`comptabilite.md`, l. 79) ;
  - « Rapprochées » devient « Affectées » ; « Affecter » propose « Mettre en attente » (motif) et jamais `471000` par défaut (D2, F16.12) ;
  - 137 : la promesse « les onze mois de relevés arrivent d'un coup et sont catégorisés automatiquement » devient « Une fois relié, et la banque partagée, vous lisez les relevés que le Dr A. K. importe ; PILIQI propose une catégorie pour chaque opération, que vous validez. » (F16.10) ; « Espace client non relié » devient « Non lié ».
- **Ajout** :
  - un choix du compte bancaire, avec « Dernier relevé : JJ/MM/AAAA » et l'état « Aucun relevé ne couvre le [date] » (M16.15, M16.22) ;
  - l'état de rapprochement de chaque relevé, daté, avec « Arrêter l'état au JJ/MM » et, si l'écart n'est pas nul, l'explication écrite ; la liste des états arrêtés (D3, M16.21) ;
  - pour un dossier non lié ou une banque non partagée, « Importer un relevé » (N16.4) ;
  - les gestes selon le rôle (comme N13.4) ; sans signataire, « Valider » sous cadenas ; exercice clos, lecture ;
  - 137 : la phrase de D6 ; « Recettes et dépenses » garde ses catégories de la 2035, chaque catégorie proposée et validée.
- **Retiré** : rien d'autre que le bandeau.
- **Vitesse** : opérations à affecter sur l'index partiel (`developpement.md`, l. 60, ou M16.50) ; état de rapprochement : une ligne du relevé et le solde du compte de banque dans les soldes ; 50 opérations par page.

#### R16.5 · Écritures

- **Images « Tel qu'il est »** : `cabinet/116-atelier-morel-ecritures.webp` (vue), `cabinet/162-mobile-express-ecritures.webp` (vue), `cabinet/128-hotel-des-tilleuls-ecritures.webp`, `cabinet/176-troc-multimedia-ecritures.webp`, `cabinet/190-maison-ferrand-ecritures.webp` (non ouvertes, même fonction `tEcr`) ; `cabinet/148-lebrun-mobile-ecritures.webp`, déjà modernisé par N13.4.
- **Tel qu'il est (116, 162)** : filtres « Journal », « Mois », « Rechercher » ; « Nouvelle écriture » ; « 117 écritures · 4 348 431,41 € au débit » ; chaque écriture avec sa date, son journal (PA, BQ, VT, AC), son libellé, son origine (« Facture émise dans Piliqi par la société », « Facture électronique reçue (plateforme agréée) », « Pièce déposée par le client », « REL-11 · Comptabilisée ») et son montant ; « Afficher 40 de plus ».
- **Changé** :
  - « Tenue dans PILIQI » : l'onglet est « Comptabilité » (N13.4) ;
  - le rachat du livre de police dit « Bon de rachat · livre de police n° … » au lieu de « Facture émise dans Piliqi par la société » (F16.15) ;
  - le total de l'en-tête se lit dans les soldes, jamais en additionnant les lignes (F16.7).
- **Ajout** (comme N13.4, pour la « Tenue par mon cabinet », hors de PILIQI et le dossier non lié) :
  - l'état de chaque écriture (« Brouillard », « Validée », « Extournée ») et son auteur « [nom], [cabinet] » ou « Proposée par PILIQI, validée par [nom] » (Q16.4 a) ; un brouillard « Déséquilibrée » ou « Pièce à indiquer » (D5, D1) ;
  - la bande des mois de l'exercice (« Figé », « Ouvert ») et « Figer [mois] » au chef de mission (M16.29) ;
  - le filtre « État » et le compteur des brouillards ;
  - « Nouvelle écriture » ouvre N16.2 ; une écriture ouvre N16.6 (pièce, lignes, extourne) ;
  - la carte « Remise du FEC à la société » en « Tenue par mon cabinet » (N13.4) ; « Produire le FEC du dossier » pour un dossier non lié ou hors de PILIQI, sans remise ;
  - exercice clos, lien terminé, sans signataire, comme N13.4.
- **Retiré** : rien d'autre que le bandeau.
- **Vitesse** : 40 écritures par page sur l'index (societe_id, dossier_id, journal_id, date) ; brouillards sur M16.49 ; total de l'en-tête dans les soldes.

#### R16.6 · Comptes (M02, M06, M07)

- **Images « Tel qu'il est »** : `cabinet/117-atelier-morel-comptes.webp` (vue), `cabinet/129-hotel-des-tilleuls-comptes.webp`, `cabinet/163-mobile-express-comptes.webp`, `cabinet/177-troc-multimedia-comptes.webp`, `cabinet/191-maison-ferrand-comptes.webp` (non ouvertes, même fonction `tComptes`) ; `cabinet/149-lebrun-mobile-comptes.webp`, déjà modernisé par N13.4.
- **Tel qu'il est (117)** : onglets « Balance », « Grand livre », « Clients », « Fournisseurs » ; « Balance générale au 03/12/2027 » par classe, comptes à six chiffres du plan du dossier (`445710` « TVA collectée (20 %) », `601000`, `701000`, `704000`, `706000`, `310000`, `331000`, `455100`…) ; « Balance équilibrée ». « Clients » et « Fournisseurs » : balance âgée et « Proposer une relance ».
- **Changé** :
  - « Tenue dans PILIQI » : « Grand livre », « Balance » et « Lettrage » de « Comptabilité » (N13.4), aux comptes de la société ;
  - « Proposer une relance » devient « Demander à la société de relancer », une question au client (partie 15), jamais un envoi au client du client (F16.22) ; la date du jour remplace le 10/12/2027 écrit en dur (F16.6).
- **Ajout** :
  - le choix de la période (exercice, du … au …) ; la balance à six colonnes (ouverture, mouvements, clôture) ; le grand livre avec son solde d'ouverture et « Aucun mouvement sur ce compte pendant la période. » (`comptabilite.md`, l. 30) ;
  - « Lettrage » (N16.3) et « Éditions » (N16.5) ;
  - le compte d'attente non soldé, signalé (D2) ; exercice clos, lecture.
- **Retiré** : rien d'autre que le bandeau. Les comptes `701000` et `704000` de 117 sont ceux du plan du dossier, tenu par le cabinet : ce n'est pas un défaut (Q16.7 ne touche que la comptabilité de la société).
- **Vitesse** : balance dans les soldes sommés sur la période ; grand livre, 50 lignes par page sur l'index (compte, date), ouverture dans les soldes ; balance âgée et comptes à lettrer dans `lignes_a_lettrer` (M16.51).

#### R16.7 · Journal des dossiers (point D28)

- **Image « Tel qu'il est »** : `cabinet/221-journal-d-audit.webp` (vue). Jumelle de la liste des 86 : 079 (E16.3).
- **Tel qu'il est** : titre « Journal d'audit » ; « Chaque action faite sur un dossier, par le cabinet comme par le client, horodatée et conservée. Rien ne s'efface : une correction est une nouvelle ligne. » ; « Dernières actions » : seize lignes de tous les dossiers, chacune avec son auteur, sa pastille de dossier, sa date ; ni période, ni filtre, ni pages ; ouvert à claire, paul et ines.
- **Changé** :
  - le titre devient « Journal des dossiers », comme le menu de N13.4 ; le journal d'audit du cabinet entier reste 215 (R13.6), au propriétaire ;
  - le texte devient « Chaque action de l'équipe sur vos dossiers, et chaque événement du lien, horodatés et conservés. Rien ne s'efface : une correction est une nouvelle ligne. » ;
  - chaque membre ne lit que les dossiers où il a un rôle, le propriétaire tous (LR16.4, F16.9) ; ce que fait le client n'y entre que par les tables du lien (réponse, pièce déposée, accord sur une CA3, fin du lien), jamais par le journal d'audit de la société.
- **Ajout** : période (du … au …, trois mois au plus par lecture), filtres « Dossier », « Membre », « Nature » (pièces, écritures, banque, lettrage, figement, FEC, clôture, équipe, lien) ; 50 lignes par page ; chaque ligne mène à l'objet (écriture, pièce, relevé) désigné par son uuid.
- **Retiré** : le bandeau ; les lignes des dossiers où le lecteur n'a pas de rôle.
- **Vitesse** : index (societe_id, dossier_id, cree_le), période bornée (M16.52).

### Écrans de l'espace de la société et de la liste des 86, gardés et complétés (3 entrées)

#### E16.1 · 093 « Comptabilité » de « Mon cabinet » (et 045, même adresse, liste des 86)

- **Image « Tel qu'il est »** : `societe/093-comptabilite.webp` (vue) ; 045 n'a pas d'image propre.
- **Tel qu'il est** : « Mon cabinet · Cabinet Exemple » ; « Comptabilité · Tenue par le cabinet, consultable par vous à tout moment. Les chiffres se mettent à jour à chaque écriture. » ; tuiles (chiffre d'affaires, résultat provisoire, trésorerie, clients à encaisser, fournisseurs à payer) ; « Chiffre d'affaires par mois » ; « Compte de résultat simplifié au 30/11 » ; « Clients en retard de paiement » ; « Dernières écritures du cabinet » (journal, libellé, origine, « Comptabilisée »).
- **Ajout**, ce que les règles exigent, à l'aspect de l'écran :
  - sous le titre, la tenue de l'exercice : « Tenue par le cabinet » seulement en « Tenue par mon cabinet » ; en « Tenue dans PILIQI », « Tenue dans PILIQI, avec [cabinet] » et le lien « Ouvrir ma comptabilité » vers « Comptabilité » de l'espace de la société (N11.1) ; en « Tenue hors de PILIQI », « Tenue hors de PILIQI par [cabinet] » (`comptabilite.md`, l. 14 à 17 ; F16.11 ; M16.19) ;
  - avec un expert-comptable déclaré (E14.4) : « Tenue dans PILIQI, avec [nom], expert-comptable déclaré par la société » ; après le retrait de la déclaration : « Tenue jusqu'au JJ/MM/AAAA par [nom], expert-comptable déclaré » (M16.32) ;
  - dans « Dernières écritures du cabinet », l'auteur « [nom], [cabinet] » et, pour un brouillard du dossier, « en cours » au lieu de « Comptabilisée » (`isolation-cabinets.md`, l. 46) ;
  - à la fin du lien avant la clôture d'un exercice « Tenue par mon cabinet » : « Le lien a pris fin : l'exercice [AAAA] se reprend dans PILIQI. » (`comptabilite.md`, l. 16) ; après une remise : « FEC de l'exercice [AAAA] remis par [cabinet] le JJ/MM/AAAA » et son téléchargement (IL16.1).
- **Retiré, changé** : rien.
- **Vitesse** : tuiles, graphique et compte de résultat dans les soldes (`soldes_des_comptes_jour` ou ceux du dossier, lus par le lien) ; clients en retard sur `totaux_a_encaisser` et l'index des factures en retard de la société ; dernières écritures, dix lignes sur l'index (date) ; `kpis()` et `monthly()` ne se codent pas tels quels (F16.7).

#### E16.2 · 070 à 076, synthèses (liste des 86)

- **Image** : aucune propre ; jumelles 111, 123, 135, 142, 156, 170 et 184 (R16.1), même adresse `{"v":"dos","t":"syn"}`.
- Ce sont des écrans de l'espace du cabinet, que la liste des 229 marque « (d) à moderniser » et la liste des 86 « (c) gardé tel quel » (C16.5). La décision du 10/12/2026 les modernise : R16.1 s'applique.
- Si l'éditeur les garde tels quels, ce que les règles exigent au minimum : honoraires cachés aux rôles qui ne les lisent pas (`equipe-du-cabinet.md`, l. 39) ; nom du rôle « Collaborateur comptable » (l. 35) ; ligne « Votre rôle dans ce dossier » et « Page introuvable. » (l. 41) ; tuile TVA sous condition (`isolation-et-lectures.md`, l. 38) ; bandeau de la tenue (`comptabilite.md`, l. 14 à 17) ; Q16.2 pour les tuiles.

#### E16.3 · 079, journal d'audit (liste des 86)

- **Image** : aucune propre ; jumelle 221 (R16.7), même adresse `{"v":"audit"}`.
- Écran de l'espace du cabinet, « (c) » ici, « (d) » dans la liste des 229 (C16.5) : R16.7 s'applique.
- Si l'éditeur le garde tel quel, au minimum : lignes filtrées par les dossiers du lecteur (`isolation-et-lectures.md`, l. 39 ; `equipe-du-cabinet.md`, l. 40 et 44), aucune action lue dans le journal d'audit de la société cliente (`cabinets.md`, l. 19), période bornée (`developpement.md`, l. 61).

### Écrans nouveaux (6)

- **N16.1 · « Pièces » de l'expert-comptable déclaré (espace de la société).** La page de R16.3 en « Tenue dans PILIQI », au style de l'espace de la société, dans le menu de l'expert-comptable déclaré (N14.3), quand ses partages lui ouvrent les justificatifs déposés ou les factures électroniques reçues : mêmes listes, mêmes gestes (« Importer en charge » si sa déclaration accorde « Charges », « Joindre à une écriture » si elle lui ouvre la comptabilité, « Classer sans écriture », « Poser une question »), même proposition. États : déclaration retirée (plus d'accès), accès incomplets (« Votre déclaration ne vous ouvre pas [ce qui manque]. Seul le propriétaire de [société] peut l'ouvrir. »), exercice clos. Règles : `cabinets.md`, l. 96 (ajouter « Pièces » à ses pages, LR16.10) ; parité (`cabinets.md`, l. 15). Image à faire accepter.
- **N16.2 · Saisir une écriture du dossier.** Journal, date, pièce (document, fichier, opération bancaire, pièce interne : D1), libellé, lignes (compte, auxiliaire, libellé, débit, crédit) ; totaux et écart calculés dans la page, sans appel au serveur ; « Enregistrer au brouillard » pour tous les rôles qui saisissent, « Valider » pour ceux qui valident, quand tout est rempli (D5) ; « Le mois de [mois] est figé : l'écriture s'enregistrera au [JJ/MM/AAAA], avec sa date d'origine. » ; exercice clos refusé. La page de la société (N11.3) et celle de N13.4 reçoivent le même champ « Pièce » et les mêmes contrôles. Modèles et abonnements (E-M04-03) et import (E-M04-04) : non dessinés ici, `cahier/5` les marque « Attend l'écran de la maquette ».
- **N16.3 · Lettrage et balance âgée du dossier.** Choix du compte de tiers ; lignes non lettrées ; sélection et « Lettrer » (total ou partiel, code et reste à lettrer : « Ce lettrage est partiel : il reste [montant] à lettrer. ») ; propositions de PILIQI (même montant, même référence) ; « Délettrer », avec l'historique ; balance âgée par tranches (0 à 30, 31 à 60, 61 à 90, plus de 90 jours) ; « Demander à la société de relancer » (partie 15). Rôles : collaborateur comptable et au-dessus. La page « Lettrage » de la société (N11.6) a les mêmes gestes, sans balance âgée nouvelle.
- **N16.4 · Relevés et états de rapprochement du dossier.** « Importer un relevé » (CAMT.053, OFX, CFONB 120 ou CSV, comme `comptabilite.md`, l. 79 ; antivirus, empreinte ; « Ce relevé a déjà été importé. ») pour un dossier non lié, hors de PILIQI, ou un client qui ne partage pas sa banque ; contrôle de continuité (« Il manque un relevé entre le JJ/MM et le JJ/MM : son solde de début n'est pas le solde de fin du précédent. ») ; liste des relevés par compte ; états de rapprochement arrêtés, avec leur explication (D3). Aucun service extérieur (EBICS, agrégateur) : S116 attend l'éditeur (`cahier/5`, L57).
- **N16.5 · Éditions du dossier.** Livre-journal, centralisateur mensuel, grand livre, balance, balance âgée, pour une période, en PDF et en tableur (EF-M07, S112) ; chaque édition s'inscrit au journal des dossiers et, pour la comptabilité de la société, au journal d'audit de la société (`emails-audit-fichiers.md`, l. 68) ; la centralisation est une édition, jamais une écriture (`comptabilite.md`, l. 29).
- **N16.6 · Fiche d'une écriture.** Journal, numéro, date, date de survenance, pièce (ouvrable si le lecteur la voit), lignes, auteur, dates de saisie et de validation, lettrage de chaque ligne, extourne liée (« Extourner » pour les rôles qui valident, puis « Saisir la correction »), historique du brouillard (Q16.6). Désignée par son uuid.

### Défauts à proposer à l'éditeur

| Repère | Écran | Défaut | Ce qui l'exige |
|---|---|---|---|
| F16.1 | 111 à 191, 221 | Bandeau « Écran proposé par le cahier des charges » | Démonstration, ne se code pas (comme la partie 13) |
| F16.2 | 111, 142 (« Mission 2027 »), 112 (« Mission et équipe ») | Honoraires et budget temps montrés à toute l'équipe | `equipe-du-cabinet.md`, l. 39 |
| F16.3 | 112 (« Dossier permanent »), vue miroir | « Pièce d'identité du dirigeant et bénéficiaires effectifs » dit l'état de la vigilance à toute l'équipe et au client | `equipe-du-cabinet.md`, l. 42 ; `isolation-cabinets.md`, l. 46 |
| F16.4 | 111, 142 | « Comptable au quotidien », qui n'est pas un rôle | `equipe-du-cabinet.md`, l. 35 |
| F16.5 | 112 | « Lien avec le client » : puces Factures, Pièces, Banque, Paie, Juridique et « 5 autorisations » au lieu des huit cases et des partages | `cabinets.md`, l. 18 et 37 |
| F16.6 | `tSyn` (`kpis(d, '2027-11-30')`), `A.askpc`, `F.bkask`, `A.relance` (`2027-12-10`) | Dates écrites en dur | comme F15.13 |
| F16.7 | `kpis()`, `monthly()`, en-tête de `tEcr` | Relisent toutes les écritures à chaque affichage | `developpement.md` (vitesse) ; M16.48 |
| F16.8 | `A.newE`, `F.newE` (116 « Nouvelle écriture ») | Écriture enregistrée validée d'emblée, sans brouillard, sans pièce, sans contrôle du mois | `comptabilite.md`, l. 23 à 28 ; D1, D5 |
| F16.9 | 221 (`cabAudit`) | Tous les dossiers, sans période, filtre ni pages ; actions du client montrées | `cabinets.md`, l. 19 ; `equipe-du-cabinet.md`, l. 40 et 44 ; `isolation-et-lectures.md`, l. 39 ; `developpement.md`, l. 61 |
| F16.10 | 137, `inviteBlock` | « les onze mois de relevés arrivent d'un coup et sont catégorisés automatiquement » | `comptabilite.md`, l. 79 et 80 ; D6 |
| F16.11 | 093 | « Tenue par le cabinet » quelle que soit la tenue | `comptabilite.md`, l. 14 à 17 |
| F16.12 | `A.bkman` | `471000` proposé par défaut pour une recette sans pièce | `comptabilite.md`, l. 52 ; D2 |
| F16.13 | 113, 125 | « [n] factures … déjà comptabilisées automatiquement » | Q16.3, Q16.4 |
| F16.14 | 125 | Z de caisse d'un client lié reçu en photo ; taxe de séjour proposée en `467100` | `cabinets.md`, l. 18 ; `comptabilite.md`, l. 34 (`4471`) en « Tenue dans PILIQI » |
| F16.15 | 162 | Rachat du livre de police présenté comme « Facture émise dans Piliqi par la société » | `cahier/4` · R200 ; `isolation-cabinets.md`, l. 23 |
| F16.16 | N13.4 « Tenue dans PILIQI » (partie 13) | Comptes d'un plan de dossier (`622600`, `445660`, `401000`), journaux `PA` et `BQ`, honoraire du cabinet saisi au journal `AC` ; renvois aux l. 32 et 75 de `cabinets.md` | `comptabilite.md`, l. 33 à 39 (`6226`, `44566`, `401` et auxiliaire ; `CH`, `BQ01`, `OD`) ; `facture-electronique.md`, l. 48 (l'honoraire passe par une charge, écriture générée) ; l. 40 et 83 au commit 9f3bb93d |
| F16.17 | 111, 142, N13.4 « Contrôles » | « 13 opérations à traiter · écart 22 218,19 € » : ce montant est celui des opérations non affectées ; l'écart de l'état est nul (49 885,18 − 22 218,19 = 27 666,99, solde du 512) | D3 |
| F16.18 | 111, 142 | Tuile TVA sans condition | `isolation-et-lectures.md`, l. 38 ; `charges-et-tva.md` |
| F16.19 | `cahier/2`, partie 13 | Tables du dossier sans uuid ni clé au dossier ; ni soldes ni index partiels | `isolation-et-lectures.md`, l. 21 à 24 et 39 ; M16.44 à M16.52 |
| F16.20 | `cahier/5`, L37 et L53 | Le cabinet lié « ne l'exporte pas (il produit le sien, L65) » ; la fiche d'un dossier lié « jamais lue en direct » | `comptabilite.md`, l. 13 ; `cabinets.md`, l. 40 ; `isolation-cabinets.md`, l. 20 ; C16.4 |
| F16.21 | 135, 137 | « Espace client non relié » | noms d'état de R13.3 |
| F16.22 | 117 (`agedView`, `A.relance`) | « Proposer une relance » sans dire qu'elle passe par la société | `cabinets.md`, l. 19 ; partie 15 |

### Messages et « À faire » de la partie

| Message | Où | D'où |
|---|---|---|
| « Indiquez la pièce de cette écriture : un document, un fichier ou une pièce interne. » | N16.2, N11.3, N13.4 | D1 |
| « Déséquilibrée : il manque [montant] au [débit \| crédit]. » | brouillard, N16.2 | D5 |
| « Le mois de [mois] est figé : l'écriture s'enregistrera au [JJ/MM/AAAA], avec sa date d'origine. » | N16.2 | `comptabilite.md`, l. 28 |
| « L'exercice [AAAA] a été clos le JJ/MM/AAAA : il se lit, il ne se modifie plus. » | tous les onglets | N13.4 |
| « Le compte 4711 n'est pas soldé : [n] opérations à classer avant la clôture. » | clôture | D2 |
| « [n] opérations bancaires attendent leur compte depuis plus d'un mois. » | « À faire » de qui tient la comptabilité | D2 |
| « Aucun relevé ne couvre le [date] pour le compte [nom]. » | R16.4, clôture | D3 |
| « Il manque un relevé entre le JJ/MM et le JJ/MM : son solde de début n'est pas le solde de fin du précédent. » | N16.4 | D3 |
| « Ce relevé a déjà été importé. » | N16.4 | `comptabilite.md`, l. 79 |
| « Je clôture sans état de rapprochement justifié pour [compte]. » (case à cocher) | clôture | D3 |
| « Ce lettrage est partiel : il reste [montant] à lettrer. » | N16.3 | D3 |
| « [n] pièces de [mois] sans écriture » | R16.3 | M16.25 |
| « Votre rôle dans ce dossier ne permet pas de [geste]. » | R16.3 à R16.6, N16.2 à N16.6 | `equipe-du-cabinet.md`, l. 41 |
| « Ce relevé ne remplace pas votre livre-journal des recettes et des dépenses : il ne dit ni l'identité de chaque client ni la forme de chaque versement. » | 137 | D6 |
| « Votre déclaration ne vous ouvre pas [ce qui manque]. Seul le propriétaire de [société] peut l'ouvrir. » | N16.1 | `comptabilite.md`, l. 19 |
| « Copie du JJ/MM/AAAA : la comptabilité de la société fait foi. » | exercice copié au rattachement | Q16.5 a |

### Lignes d'isolation à écrire

Dans `isolation-cabinets.md` (14 875 caractères au commit 9f3bb93d ; 16 143 caractères après les quatre lignes, sous le plafond, sans partage).

- **IL16.1** (section « Liens », après l. 57) : « à la remise du FEC d'un exercice « Tenue par mon cabinet », le fichier, son empreinte, sa description, l'exercice, le nom de son auteur et la date, copiés dans la société cliente depuis le contexte du cabinet, par le lien actif, filtrés par le dossier et l'exercice (décision de Claude du 13/12/2026) ; »
- **IL16.2** (« Espace d'un cabinet », après l. 28) : « en « Tenue par mon cabinet », les propositions d'écritures du dossier se bâtissent depuis les seules pièces de « Ventes et achats » que le lien ouvre, jamais depuis les écritures de la société (décision de Claude, option recommandée, 13/12/2026) ; »
- **IL16.3** (même endroit) : « le nom d'un compte auxiliaire, dans la comptabilité de la société comme dans un dossier, est celui qu'écrit sa dernière pièce, gardé par la comptabilité, jamais lu dans la fiche du client ou du fournisseur par un compte du cabinet ou de l'expert-comptable déclaré (décision de Claude du 13/12/2026) ; »
- **IL16.4** (même endroit, avec Q16.2 a) : « dans la synthèse du dossier d'un client lié dont le cabinet tient la comptabilité dans PILIQI, pour les rôles qui la lisent, ses soldes à une date (chiffre d'affaires, résultat provisoire, trésorerie, clients, fournisseurs, chiffre d'affaires par mois), lus dans `soldes_des_comptes_jour` par le lien actif (décision de Claude, option recommandée, 13/12/2026) ; »

### Lignes de règle à écrire

Mesures au commit 9f3bb93d, `LC_ALL=C.UTF-8 wc -m` ; la longueur de chaque ligne est comptée de la même façon.

| Repère | Fichier et place | Texte | Taille du fichier après |
|---|---|---|---|
| LR16.1 | `comptabilite.md` (23 169), « Écritures », après l. 25 | « Une écriture saisie ne se valide qu'avec sa pièce : un document de PILIQI de la portée de qui saisit, désigné par son uuid, un fichier reçu (justificatif déposé, facture électronique reçue, fichier joint), une opération bancaire importée ou une pièce interne que PILIQI numérote sans trou par exercice (« PI-AAAA-0001 ») avec son libellé et son calcul ; le brouillard s'enregistre sans pièce ou déséquilibré, marqué « Pièce à indiquer » ou « Déséquilibrée » ; la validation exige au moins deux lignes, chacune d'un seul côté et non nulle, l'équilibre au centime, des comptes de la liste en vigueur, un compte auxiliaire sur chaque ligne de tiers et une date d'un exercice ouvert, ce que la base garantit ; le brouillard d'un autre se modifie par son auteur et par qui peut valider (PCG, art. 1031-1, 1032-1 et 1032-2 ; C. com., R. 123-174) (décision de Claude du 13/12/2026). » | 24 049 (ligne de 880) |
| LR16.2 | `comptabilite.md`, « Banque » | « Une opération bancaire ne va en `4711` que par « Mettre en attente », avec un motif ; en attente depuis la fin du mois qui suit son mois, elle entre à l'« À faire » de qui tient la comptabilité ; la clôture de l'exercice est refusée tant que `4711` n'est pas soldé, comme celle d'un dossier du cabinet tant que son compte d'attente ne l'est pas (PCG, art. 1214-47) (décision de Claude du 13/12/2026). » | 24 454 (ligne de 405) |
| LR16.3 | `comptabilite.md`, « Banque » | « Rapprochement et lettrage, que la loi n'impose pas (C. com., R. 123-177 ; LPF, A. 47 A-1) : pour chaque compte bancaire et chaque relevé, l'état de rapprochement (solde du relevé, opérations non affectées, écritures absentes du relevé, solde du compte de banque, écart) se calcule à la lecture et se garde par « Arrêter l'état », avec l'explication d'un écart non nul ; un lettrage est une ligne à part, en ajout seul, de lignes validées d'un même compte et d'un même auxiliaire, total ou partiel, un délettrage étant une nouvelle ligne ; le paiement, l'avoir imputé et le crédit d'avoir utilisé se lettrent d'eux-mêmes avec leur facture, au nom de PILIQI, tout autre lettrage étant proposé ; le FEC porte dans `EcritureLet` et `DateLet` le lettrage en vigueur le jour de sa production ; la clôture montre les états au dernier jour et les lignes non lettrées, et demande une confirmation écrite pour un compte sans état justifié (décision de Claude du 13/12/2026). » | 25 423 (ligne de 969) |
| LR16.9 | `comptabilite.md`, après l. 33 | « La comptabilité d'un dossier du cabinet (« Tenue par mon cabinet », hors de PILIQI, dossier non lié) suit le plan standard de son cabinet (voir « Équipe et dossiers du cabinet ») ; « aucun plan de comptes ne se personnalise » ne vaut que pour la comptabilité de la société (décision de Claude du 13/12/2026). » | 25 736 (ligne de 313) |
| LR16.4 | `equipe-du-cabinet.md` (14 843), après l. 44 | « Le journal des dossiers montre à chaque membre, pour une période bornée, 50 lignes par page, les actions de l'équipe sur les dossiers où il a un rôle (le propriétaire sur tous) et les événements des tables du lien (question, réponse, pièce déposée, accord, fin du lien), jamais le journal d'audit de la société cliente (décision de Claude du 13/12/2026). » | 15 204 |
| LR16.7 | `equipe-du-cabinet.md`, dossiers | « « Recettes et dépenses » d'un dossier au régime de la déclaration contrôlée classe les lignes de banque, chaque classement proposé par PILIQI et validé par un rôle qui valide ; la page dit qu'elle ne remplace pas le livre-journal de l'art. 99 du CGI ; PILIQI n'y reçoit jamais l'identité des patients (décision de Claude du 13/12/2026). » | 15 545 |
| LR16.5 | `facture-electronique.md` (32 752), l. 43 ; `achats-et-stock.md` (21 784), l. 23 ; `charges-et-tva.md` (29 540), types de charge | l. 43, mots gardés, ajout après « puis à comptabiliser à l'étape 5 » : « , par « Importer en charge », d'un type « Matières premières et fournitures » (`601`) ou « Autres approvisionnements » (`602`) (voir « Charges et TVA » ; décision de Claude du 13/12/2026) » ; l. 23, mots gardés, ajout après « la comptabilité de l'étape 5 » : « (leur facture reçue s'importe en charge, leur stock de clôture est une écriture d'inventaire : voir « Charges et TVA », « Comptabilité de la société ») » ; types de charge : « `601` Matières premières et fournitures et `602` Autres approvisionnements, sans produit ni stock (décision de Claude du 13/12/2026) » | `facture-electronique.md` 32 939, `achats-et-stock.md` 21 936, `charges-et-tva.md` 29 675 |
| LR16.6 | `developpement.md` (18 167), « Tables de totaux et comptes de l'espace du cabinet », après l. 61 | « comptabilité d'un dossier : chaque table vise ses voisines du même dossier par (societe_id, dossier_id, x) vers une unicité (societe_id, dossier_id, id), ce que `app:verifier-isolation` contrôle ; `soldes_comptes_dossier_jour` (dossier, exercice, compte, jour : débit, crédit), écrite à chaque validation, et `soldes_des_comptes_jour` pour la société, que lisent la synthèse, la balance, le grand livre et l'écart du rapprochement ; index partiels des brouillards, des pièces et des opérations à affecter ; file `lignes_a_lettrer` des lignes de tiers non lettrées, pour les comptes à lettrer et la balance âgée ; aucune de ces lectures ne parcourt les écritures (décision de Claude du 13/12/2026). » | 18 871 |
| LR16.8 | `cabinets.md` (35 105, plus environ 1 200 de l'étude 15), l. 38 ; `isolation-cabinets.md`, l. 46 | l. 38 : « (dossiers, exercices, écritures, rapprochements, révision, livrables, équipe du dossier) » devient « (dossiers, exercices, comptabilité des dossiers en « Tenue par mon cabinet », hors de PILIQI ou non liés, révision, livrables, équipe du dossier ; en « Tenue dans PILIQI », les écritures que le cabinet passe sont celles de la société) » ; l. 46 : « exercices, écritures (brouillards marqués « en cours »), banque et lettrage » devient « exercices, écritures de la comptabilité du dossier (brouillards marqués « en cours »), banque et lettrage » (C16.1) | `cabinets.md` environ 36 451 ; `isolation-cabinets.md` +30 |
| LR16.10 | `cabinets.md`, l. 96 | « sa page « Bonjour », « Ventes et achats », » devient « sa page « Bonjour », « Ventes et achats », « Pièces », » (N16.1) | `cabinets.md` environ 36 463 |

Aucune ligne de la partie 16 ne va dans `isolation-et-lectures.md` (35 157) ; `cabinets.md` ne reçoit que LR16.8 et LR16.10, quelques dizaines de caractères.

## 7. Contradictions

- **C16.1 · Production du cabinet et comptabilité de la société (règle contre règle, rédaction).** `cabinets.md`, l. 38, range « écritures, rapprochements » dans la production du cabinet, donnée du cabinet ; `isolation-cabinets.md`, l. 46, montre en vue miroir « écritures (brouillards marqués « en cours »), banque et lettrage ». En « Tenue dans PILIQI », les écritures que le cabinet passe sont celles de la société, dans ses tables (`comptabilite.md`, l. 18 à 20 ; `cabinets.md`, l. 40 ; `isolation-cabinets.md`, l. 28) : ce ne sont pas des données du cabinet, et la vue miroir n'a pas à les montrer, la société les lisant dans sa propre comptabilité. **Recommandation** : LR16.8 précise les deux lignes, sans rien changer à ce que l'éditeur a décidé.
- **C16.2 · Comptes des ventes et des achats (règle contre loi).** `comptabilite.md`, l. 34 et 39 : `707`, `706`, `607` ; PCG, art. 1011-5 et 1222-70 : chaque opération au compte de sa nature, `701` pour les produits finis, `704` pour les travaux, `601` pour les matières premières. **Recommandation** : Q16.7 a et D4.
- **C16.3 · Copie au rattachement d'un exercice tenu dans PILIQI (règle contre règle).** `cabinets.md`, l. 105, copie dans le dossier la comptabilité de chaque exercice ; pour un exercice « Tenue dans PILIQI », elle double la comptabilité que le cabinet lit déjà dans la société (`isolation-cabinets.md`, l. 28). **Recommandation** : Q16.5 a, une archive en lecture seule.
- **C16.4 · `cahier/5` contre les règles.** L37 : « seul le propriétaire ou l'expert-comptable déclaré l'exporte ; le cabinet lié ne l'exporte pas (il produit le sien, L65) » ; `comptabilite.md`, l. 13, et `cabinets.md`, l. 40 : le cabinet lié produit le FEC de la société depuis le dossier. L53 : « la fiche d'un dossier lié reprend les coordonnées copiées à l'activation, jamais lues en direct » ; `isolation-cabinets.md`, l. 20 : l'identité légale et les réglages fiscaux communs se lisent dans la société par le lien. **Recommandation** : les règles priment ; L37 et L53 se corrigent à la prochaine mise à jour de `cahier/5` (F16.20).
- **C16.5 · 070 à 076 et 079 : gardés ou modernisés ?** `PARTIES-ET-ECRANS.md`, l. 390 à 414, les range dans l'« Espace cabinet (panneau `cabinet`) » de la liste des 86 et les marque « (c) maquette unique, gardé tel quel », alors que leurs jumeaux de la liste des 229, à la même adresse (111 à 184, 221 ; l. 198 à 308), sont « (d) à moderniser » ; la consigne de cette étude les range parmi les écrans « de la société ou de la maquette unique (gardés tels quels) ». L'état « (c) » est un rangement de Claude (`nouveau-piliqi.md`, l. 25), pas une décision de l'éditeur ; la décision du 13/12/2026 ne garde que les écrans de l'espace de la société ; ce sont des écrans de l'espace du cabinet, que la décision du 10/12/2026, confirmée le 13/12/2026, modernise. Comme C14.5 de l'étude 14 et C15.3 de l'étude 15. **Recommandation** : comme C14.5 et C15.3, l'état (d) vaut pour les deux numéros, les lignes 070 à 076 et 079 passent à « (d) à moderniser », et R16.1 et R16.7 s'appliquent ; aucune décision de l'éditeur n'est remplacée. E16.2 et E16.3 disent le minimum si l'éditeur les garde.
- **C16.6 · Connexion bancaire (cahier contre règle).** `cahier/1`, EF-M05-01 (EBICS, DSP2), `cahier/2` : `comptes_bancaires_dossier.mode_releve` (« connexion_societe », « ebics », « import »), `comptes_bancaires_societe.connexion_id` et la table `connexions_bancaires` (partie 11, connexion à un agrégateur bancaire) ; `comptabilite.md`, l. 79 : la banque de la société entre par l'import de ses relevés, « sans aucun service extérieur ni clé de banque ». Rejoint C5 de l'étude 10. **Recommandation** : « connexion_societe » devient « relevés partagés par la société » ; `connexion_id` ne se remplit jamais ; « ebics » attend S116 (`cahier/5`, L57). `cahier/1` et `cahier/2` se corrigent à leur prochaine mise à jour, comme pour C5 de l'étude 10.
- **C16.7 · Clôture provisoire (cahier contre loi et règle).** `cahier/1`, EF-M02-10, et `cahier/2` : `periodes_comptables.etat` et `exercices_dossier.etat` « cloture_provisoire », qui se rouvre ; PCG, art. 1031-4 : la procédure de clôture fige la chronologie et garantit l'intangibilité « au plus tard avant l'expiration de la période suivante » ; `comptabilite.md`, l. 27 : un mois figé ne reçoit plus d'écriture. Un dossier dont le FEC devient celui de la société (« Tenue par mon cabinet ») ne peut pas rouvrir un mois. **Recommandation** : la période d'un dossier se fige comme celle de la société, de façon définitive, de son geste ou d'elle-même au plus tard le dernier jour du mois qui suit ; un « verrou de travail » réversible peut exister avant, sans tenir lieu de clôture. `cahier/1` (EF-M02-10) et `cahier/2` (`periodes_comptables`, `exercices_dossier`) se corrigent à leur prochaine mise à jour.
- **C16.8 · Plan à 26 modules contre les règles.** Branche `claude/sauvegarde-modules-etapes` : le dossier « ne lit jamais `ecritures_societe` », « aucun geste du cabinet n'écrit dans la comptabilité de la société », et les écritures générées ne s'enregistrent jamais (D20 de ce plan) ; `comptabilite.md`, l. 18 à 24 et 32, et `isolation-cabinets.md`, l. 28, disent le contraire depuis le 12/12/2026. **Recommandation** : les règles priment ; le plan sauvegardé ne se suit pas sur ces points.

N'est pas compté comme contradiction : « aucun plan de comptes ne se personnalise » (`comptabilite.md`, l. 33) et les plans standards du cabinet (`equipe-du-cabinet.md`, l. 44) visent deux comptabilités différentes ; LR16.9 et le complément de `cahier/4` · R170 (section 4) l'écrivent. `comptes_dossier` (`cahier/2`) reste la table du plan d'un dossier, jamais de la comptabilité de la société.

## 8. Sources lues

- [S1] Code de commerce, édition de codes.droit.org du 01/12/2026 (dernière modification du 29/11/2026), lu le 13/12/2026 : L. 123-12 ; R. 123-172 à R. 123-180 (R. 123-173 dans sa rédaction du décret n° 2015-903).
- [S2] Plan comptable général (règlement ANC n° 2014-03 modifié), version du 1er janvier 2026, PDF publié par l'ANC, lu le 13/12/2026 : art. 911-1 (tableau de financement), 1011-1 à 1011-5, 1021-1 à 1021-3, 1031-1 à 1031-4, 1032-1, 1032-2, 1214-47, 1222-70 ; liste des comptes (`31`, `47`, `60`, `6031`, `70`).
- [S3] Recueil des normes comptables françaises de l'ANC, version du 1er janvier 2022, lu le 13/12/2026 : art. 911-1 à 911-5, 912-1 à 912-3, 921-1 à 921-4, 922-1, 922-2 (p. 513), pour la correspondance avec [S2].
- [S4] Livre des procédures fiscales, édition de codes.droit.org du 27/11/2026, lu le 13/12/2026 : L. 47 A, I ; A. 47 A-1, VII (tableau des dix-huit champs, « à blanc si non utilisé », « ordre chronologique de validation »).
- [S5] Code général des impôts, édition de codes.droit.org du 21/11/2026, lu le 13/12/2026 : art. 99 (rédaction issue de la loi n° 2026-103 du 19/02/2026, art. 126), art. 289, V et VII.
- [S6] BOFiP, BOI-TVA-DECLA-30-20-30-20, version du 07/02/2018 (la page n'en signale pas de plus récente), lu en résumé le 13/12/2026 (citations de moins de 125 caractères) : § 1, 70, 90, 130, 140, 150, 170, 210.
- [S7] BOFiP, BOI-CF-IOR-60-40-20, version du 07/06/2017, lu en résumé le 13/12/2026 : § 40, 60, 63, 70, 100, 110, 180, 190, 240, 250.
- [S8] Ordonnance n° 45-2138, art. 2 (« tenir, centraliser, ouvrir, arrêter ») : non relue ici, citée par `cahier/4` · R173 (lue le 13/12/2026).
- [S9] Normes de l'Ordre (NP 2300, présentation des comptes ; modèle de lettre de mission) : non lues dans leur texte ; une recherche du 13/12/2026 n'a donné que des résumés de sites de cabinets et de supports de cours. Rien de la partie 16 n'en dépend : la mission et ses travaux sont dans la lettre de mission (partie 17) ; les écrans de la partie montrent la mission (« Mission 2027 ») sans la définir.
- [S10] Recherche du 13/12/2026 sur la renumérotation du règlement ANC n° 2022-06 : aucune table de correspondance lue ; la correspondance de la section 4 vient de la comparaison mot pour mot de [S2] et [S3].

Non lus : Légifrance (réponse 403 à la lecture automatique) ; le texte de l'art. 271 du CGI (cité par `charges-et-tva.md`, non relu) ; les normes de l'Ordre ([S9]).

Lus aussi, sans être des sources de droit : `cahier/1`, § 5 à 11 ; `cahier/2`, partie 13 et ses tables ; `cahier/4`, R94 à R102, R170, R173, R180 à R185, R200 à R203 ; `cahier/5`, L37, L51, L53 à L59 ; le plan à 26 modules ; les études des parties 10, 11, 13, 14 et 15 ; les pages N13.4 de `en-cours/images-module-13/`.

## 9. Pour les pages légales du site public

À copier dans `cahier/9-site-public/pages-legales.md`.

### 9.1 Mentions légales

Rien de nouveau.

### 9.2 Politique de confidentialité

- **PC16.1 · Votre comptabilité et votre expert-comptable.** « Quand votre expert-comptable, cabinet inscrit à PILIQI ou expert-comptable que vous avez déclaré, tient votre comptabilité dans PILIQI, il écrit dans la comptabilité de votre société : chaque écriture porte son nom et celui de son cabinet, et se garde dix ans. Quand votre cabinet la tient dans son propre dossier, ce dossier est le sien ; le fichier des écritures comptables qu'il vous remet se copie dans votre société, avec son empreinte, son auteur et sa date. »
- **PC16.2 · Ce que votre expert-comptable ne reçoit pas.** « Votre expert-comptable ne lit jamais vos fiches clients ni fournisseurs : un nom n'apparaît dans la comptabilité que tel qu'il est écrit sur la pièce. Quand un cabinet suit dans PILIQI un professionnel de santé qui n'y est pas inscrit, ses « Recettes et dépenses » ne reçoivent jamais l'identité de ses patients. » (D6, LR16.7)

### 9.3 Conditions générales d'utilisation

- **CG16.1 · Pièces et relevés.** « La société fournit les pièces de sa comptabilité et importe elle-même ses relevés bancaires ; PILIQI ne se connecte à aucune banque. PILIQI propose des écritures, des rapprochements et des lettrages ; seule la personne qui tient la comptabilité valide une écriture qu'elle a saisie. » (avec D1, D3)
- **CG16.2 · Qui répond de la comptabilité.** « La société répond de sa comptabilité ; quand elle la confie à un expert-comptable, celui-ci répond des écritures qu'il valide. PILIQI fournit l'outil : il contrôle l'équilibre, la pièce et l'ordre des écritures, et garde chaque écriture validée telle qu'elle a été enregistrée. »

### 9.4 Cookies et traceurs

Rien de nouveau.

## 10. Pour les pages de présentation du site public

À copier dans `cahier/9-site-public/`, page « Pour les cabinets » et page « Comptabilité ».

- « Votre expert-comptable travaille dans votre comptabilité, pas dans une copie : ce qu'il valide, vous le voyez. » (comptabilité tenue dans PILIQI)
- « Une écriture validée ne change plus : chaque correction est une nouvelle écriture, liée à la première. »
- « Chaque écriture a sa pièce, à portée de clic. »
- « Vos relevés bancaires s'importent en un fichier ; PILIQI propose chaque rapprochement, sans jamais se connecter à votre banque. »
- Pour les cabinets : « Pièces, banque, écritures, lettrage et éditions, dans chaque dossier, selon le rôle de chacun ; le FEC remis devient celui du client. »
- À ne pas écrire : « catégorisé automatiquement », « comptabilisé automatiquement » (Q16.3, Q16.4, F16.10), ni rien qui laisse croire que PILIQI se connecte à une banque.
