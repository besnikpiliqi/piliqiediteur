# Étude des écarts H : comptes et journaux, compteurs de l'« À faire », points laissés ouverts, montants des échéances

Étude seule, du 14/12/2026 : rien n'est changé dans la maquette, dans les règles, dans `m01.js` ni dans `donnees-fixes-des-images.md`. Les chemins des pages partent de `maquette-et-cahier/en-cours/` (EC). Les règles citées (« fichier.md l. N ») ont été relues ligne par ligne dans `/home/user/piliqiediteur/.claude/rules/`. Les pages `depart-*` ne sont pas étudiées.

## Résumé

- 180 pages changent, en 7 lots de 35 pages au plus : H1 13, H2 14, H3 30, H4a 35, H4b 27, H4c 35, H5 26.
- Façons : 79 écrans de l'espace du cabinet corrigés à leur place, 37 pages de Claude à leur place, 21 pages à part de 1d déjà existantes corrigées à leur place, 43 copies identiques à recopier. Aucune nouvelle page à part n'est à créer : chaque écran d'origine de l'espace de la société touché a déjà sa page à part dans `images-module-1d`, et l'écran d'origine ne change pas.
- Par point : point 1, 57 pages ; point 2, 11 pages (et leurs 11 copies) ; point 3, 16 pages ; point 4, 128 pages (une page peut relever de plusieurs points). Neuf pages de comptabilité restent hors du plan, en attendant QM43.
- Questions : QM37 à QM43, chacune avec son option a, recommandée, qui s'applique sans réponse.
- Le détail de chaque changement (texte avant et après, ligne de bande, règles) est dans le « Catalogue des changements » ; chaque page, son compte, sa façon et ses changements sont dans « Pages par lot » ; les copies dans « Copies à recopier ». Les mêmes données sont dans `plan.json` (`lots`, `changements`).

## Méthode et scripts

Tous sous `etude-ecarts-h/scripts/`, lancés avec `python3 -I` depuis `etude-ecarts-h` :

- `texte.py` : texte de chaque page (zones : tout, menu, en-tête, bande, corps, titre, entrées du menu) → `textes.json`.
- `cherche.py` : recherche d'une expression dans une zone des pages.
- `comptes.py`, `cellules.py`, `jetons.py`, `paires.py` : comptes et journaux montrés par chaque page (texte et cellules de tableau) → `comptes.json`, `cellules.json`, `liste-pages.txt` (221 pages qui montrent un compte ou un journal), `paires.tsv`.
- `afaire.py` : lignes de l'« À faire » de Claire D. et compteurs, comparés à R15.2 → `afaire.json`.
- `copies.py` : source de chaque copie (pages de 1c et 1d, pages « F…- » de Claude) et identité octet par octet (`filecmp`) → `copies.json` (640 copies, dont 259 identiques).
- `echeances.py` : échéances qui portent un montant, avec leur texte d'origine → `echeances.json`.
- `plan.py` : changements page par page, façon, lots ; écrit `plan.json` et la partie de ce plan qui suit la marque « TABLEAUX ».
- `voir.py` : lecture d'une page.

## Façons

- Écran d'origine de l'espace de la société (pages « E… », images acceptées de images-module-2, 2b, 2c, 2d et images-remises-*) : il ne change pas ; la correction se fait sur sa page à part `images-module-1d/<dossier>-<page>.html`, qui existe déjà pour toutes les pages de ce plan (façon « page à part (1d) »). Sa bande porte « Correction proposée » (consignes, point 4).
- Écran de l'espace du cabinet (marque « Espace du cabinet » dans l'en-tête), « E » comme « R », « N », « F » : corrigé à sa place (nouveau-piliqi.md l. 19 ; précédent E3.5).
- Page de Claude (« N », « R », « F », « Q », « C » de l'espace de la société, et copies « F…- » qui diffèrent de leur source) : corrigée à sa place.
- Copie identique à sa source (`cmp`) : recopiée après sa source, dans le même lot, avec ses quatre images, sans recapture ; une copie de copie après sa propre source.
- Une ligne de bande devenue fausse ne se retire pas : une ligne nouvelle dit qu'elle ne vaut plus.

## Point 1 · Comptes et journaux des écrans de comptabilité

### Règles

- Comptabilité de la société (stricte) : une écriture par facture, par paiement, par facture d'achat, par charge… et une par clôture du jour, le ticket Z pour pièce (comptabilite.md l. 38) ; une écriture générée naît validée avec son journal et la date de son document (l. 25) ; la clôture du jour s'écrit au journal de caisse de l'établissement (l. 43) ; facture d'achat : `607`, `44566`, `401` du fournisseur, un compte auxiliaire par fournisseur (l. 45) ; celle du livre de police ou du dépôt-vente : son prix en `607`, sans TVA déductible (l. 46) ; charge validée : le compte de son type, `44566`, `401` (l. 47) ; journaux : par établissement `VT`, `AC` et la caisse par mode (`CA-ESP`, `CA-CB`, `CA-CHQ`, `CA-VIR`, `CA-TR`, `CA-DG`, `CA-EL`), suffixés du code de l'établissement ; pour la société `CH`, `BQ01`…, `TV`, `OD`, `IN`, `AN` (l. 50) ; comptes : le PCG en vigueur et les subdivisions de PILIQI (l. 55), TVA collectée `445711` métropole continentale, `445712` Corse, `445713` Guadeloupe, Martinique et La Réunion, subdivisés par taux (l. 56), `530` caisse de chaque établissement, `5115` cartes à encaisser (l. 57), comptes du PCG sous leurs intitulés en vigueur (l. 60) ; la TVA d'une vente sur la marge va sur la subdivision de `44571` de son territoire et de son taux (l. 40).
- Une écriture saisie (OD, IN, AN, opération de banque sans document) naît au brouillard (l. 26) ; la paie s'écrit en OD depuis le journal de paie (missions-du-cabinet.md l. 22) ; une facture reçue de frais s'importe en charge (facture-electronique.md l. 43).
- Dépôt-vente : l'établissement vend l'objet en son nom, sur la marge (livre-de-police-et-occasion.md l. 80) ; à la vente, PILIQI crée la facture d'achat « Créée par le dépôt-vente », sans TVA, de la somme due au déposant (l. 84) ; « Régler le déposant » est le paiement de cette facture (l. 86).
- Dossier « Tenue par mon cabinet » : même code et mêmes règles que la comptabilité de la société (production-comptable-du-cabinet.md l. 17) ; le plan de comptes est le plan standard du cabinet, seul celui de la société ne se personnalise pas (l. 18) ; chaque proposition est bâtie depuis le document par les règles de génération de la société (l. 23). Les journaux ne sont donc pas ceux d'un plan du cabinet : ce sont ceux de comptabilite.md l. 50, que les règles de génération donnent à chaque écriture (l. 25). Ce point n'est pas une question.

### Société : table de passage

Sur toutes les pages de la comptabilité d'une société (Troc Multimédia, Mobile Express, Lebrun Mobile et les pages des dossiers « Tenue dans PILIQI »), les comptes de six chiffres deviennent ceux de la liste de PILIQI, sous l'intitulé du PCG (vérifié dans le PCG en vigueur) ou de la subdivision de PILIQI :

| Avant | Après |
|---|---|
| 401000 Fournisseurs · X | 401 Fournisseurs · X (compte auxiliaire du fournisseur) |
| 421000 | 421 Personnel - Rémunérations dues |
| 431000 | 431 Sécurité sociale |
| 437100 | 437 Autres organismes sociaux |
| 442100 | 4421 Prélèvements à la source (Impôt sur le revenu) |
| 445660 | 44566 TVA sur autres biens et services |
| 445712 « TVA collectée (20 %) » et 445713 « TVA collectée sur la marge » | une seule ligne 44571120 TVA collectée, métropole continentale, taux 20 % (QM37) |
| 511500 | 5115 Cartes à encaisser |
| 512000 | 512 Banques |
| 530000 | 530 Caisse |
| 607400, 607420 | 607 Achats de marchandises |
| 615000 | 615 Entretien et réparation |
| 622600 | 6226 Honoraires |
| 627000 | 627 Services bancaires et assimilés |
| 627800 | 6278 Autres frais et commissions sur prestations de services |
| 641100 | 6411 Salaires, appointements |
| 645100 | 6451 Cotisations à l'Urssaf |
| 645300 | 6453 Cotisations aux caisses de retraites |
| 707400, 707500, 707800 | 707 Ventes de marchandises |
| 706800 « Commissions de dépôt-vente », 467500 « Déposants » | retirés : l'objet en dépôt se vend sur la marge, au nom de l'établissement ; la somme due naît de la facture d'achat du dépôt (607 / 401 du déposant) |

Journaux de la société : « BQ » → « BQ01 » ; « PA » (paie) → « OD » ; « AC » → « AC-<code> » ; « VT » → « VT-<code> » ; une facture reçue de frais (honoraires) → « CH » ; un « Z de caisse » de plusieurs jours → une « Clôture du jour du JJ/MM/AAAA » au journal « CA-ESP-<code> » (QM38), pièce son ticket Z.

### Société : pages et blocs

- Bloc Troc Multimédia (marque « Z de caisse du 15 au 21/11 · Nantes »), vu par J. Masson, Jean P. et Inès B. : pages à part de 1d de E16.1 (tenue dans PILIQI, expert-comptable déclaré, après le retrait) et de E14.4, F16.11, Q17.7 (changements A1 à A6). La clôture du 21/11 devient « CA-ESP-NTE · Clôture du jour du 21/11/2027 · Nantes · Talensac » : 530 Caisse 416,26 et 5115 Cartes à encaisser 3 052,54 au débit ; 707 Ventes de marchandises 3 086,33 et 44571120 382,47 au crédit (3 468,80). Calcul : l'objet en dépôt s'est vendu 1 120,00 € TTC (784,00 dus au déposant, 280,00 de commission et 56,00 de sa TVA dans l'image d'origine) ; sa marge est 336,00 € TTC, sa TVA 56,00 €, son chiffre d'affaires 1 064,00 € ; 707 = 820,00 + 620,00 + 582,33 + 1 064,00 ; TVA = 288,00 (20 % de 1 440,00) + 38,47 + 56,00. La facture d'achat du dépôt s'ajoute (21/11, AC-NTE, 607 au débit 784,00, 401 du déposant au crédit 784,00).
- Rachats du livre de police (Troc n° 2027-824 à 826, Mobile Express n° 2027-306, 314, 315) : 607 / 401 du vendeur, au journal AC de l'établissement, et leur paiement en écriture à part (QM42) (A4, A9).
- Honoraires de Cabinet Exemple reçus par Troc : « AC » → « CH », 6226 650,00 / 44566 130,00 / 401 Cabinet Exemple 780,00 (A5).
- Mobile Express (E11.6, page à part, vue par S. Haddad) : même table de passage, journaux BQ01, OD, AC-MTR (A7 à A10).
- Comptabilité de Lebrun Mobile (dossier 0633, « Tenue dans PILIQI ») vue par le cabinet (marque « Z de caisse du 15 au 21/11 (boutique et atelier) ») : N13.4 tenue-dans-piliqi et double-authentification, F16.16-tenue-dans-piliqi et leurs trois F17.12 (A11 à A13). La liste des journaux devient celle de la règle (VT-LYN, AC-LYN, CA-ESP-LYN, CA-CB-LYN…, CH, BQ01, TV, OD, IN, AN), sans « PA » ; la place de marché groupée devient l'écriture d'une seule facture (329,00 €) ; le Z de plusieurs jours devient une clôture du jour, montant gardé. Les mêmes écritures montrées sous l'en-tête des dossiers 0427 et 0702 (huit pages), et l'exercice 2026 clos de 0633 (N13.4-comptabilite-exercice-clos), restent hors du plan : QM43.
- Fiches de dossier « Plan de la société, tenu par PILIQI » (R16.2-fiche-collaboratrice et ses variantes, Troc) : liste des journaux de la règle (A16).
- R16.4-banque-tenue-dans-piliqi (Troc) : « VIR DEPOSANTS … → 467500 » → « 401 Fournisseurs · déposants » ; 627000 → 627, 627800 → 6278 (A18). R16.5-ecritures-copie-au-rattachement : la copie d'un exercice « Tenue dans PILIQI » garde les comptes de la société : AC → CH, 615, 44566, 401 (A19) ; voir aussi QM41.
- Journaux de la société lus par le cabinet : R14.1-journal-clotures et R23.1 « CA-PAR », « CA-MTR », « CA-VIN » → « CA-ESP-… » (A20) ; R14.1-journal-ventes, lignes « Clôture du jour » « VT-LYO », « VT-FDF » → « CA-ESP-LYO », « CA-ESP-FDF » (A21) ; R14.1-avant-votre-lien « TIL » → « HTL », code de l'Hôtel des Tilleuls (m01.js l. 94) (A22).
- Conformes, sans changement : les pages de la partie 11 (N11.x : 44571120, CA-ESP-MTR, BQ01, CH, OD), F16.8, F16.12, F16.17-cloture, F16.23, N17.9, E23.7, C11.1, N16.1, R16.3-dans-piliqi, R14.1-suivi, R14.1-role-assistante, R14.1-achats, R14.1-journal-encaissements (le « CA » lu par le script est un bouton, pas un journal), N14.1. Des 221 pages qui montrent un compte ou un journal, 57 changent ; les autres sont conformes, ou sont les écrans d'origine dont la page à part change (E16.1 ×6, E14.4, E11.6), ou attendent QM43 (9 pages).

### Dossier du cabinet

- Le plan standard de Cabinet Exemple reste (comptes de six chiffres) ; seuls changent les journaux, qui sont ceux de la règle, et ce que les règles de génération de la société donnent aux propositions : Z de plusieurs jours → clôture du jour, ventes groupées → une écriture par facture, « PA » → « OD ».
- Dossier 0427 Atelier Morel (pages à part de E16.1 tenue-par-mon-cabinet, fec-remis, fin-du-lien ; N16.2 ×4, N16.3 ×2, N16.6, R16.5-brouillards, R16.6-grand-livre, N18.8, F18.19) : VT → VT-ATM, AC → AC-ATM, CH pour une facture reçue de frais, BQ → BQ01, PA → OD ; numéros « VT-ATM 000214 », « 2027-VT-ATM-0214 » (A23).
- Dossier 0633 Lebrun Mobile « Tenue par mon cabinet » (N13.4 remise-du-fec et tenue-par-le-cabinet-ecritures, et leurs F17.12) : propositions selon les règles de génération, journaux VT-LYN, AC-LYN, BQ01, CH (A14, A15).
- Cohérence du plan standard de Cabinet Exemple (données fixes) : « 445712 » → « 445710 » (N13.4 comptes) ; « 471 » → « 4711 » (N13.4 contrôles et F17.7) ; « 512100 » → « 512000 », « 531000 » → « 530000 » (N17.1, R17.2) ; « compte 512 » → « 512000 » (pages de banque des dossiers) ; la fiche du dossier ne dit plus « (six chiffres) », puisque le plan a aussi 4711 (A17, A24 à A27).

## Point 2 · Compteurs de l'« À faire » de Claire D.

- Référence : F18.2-R15.2-a-faire-du-cabinet, 44 entrées : « Tout 44 », « Urgent 8 », « En attente 22 », « Pour information 14 », « Tous les dossiers 44 », tuile « 44 · 8 urgentes ».
- Les bandes de R24.2, R25.2, N26.2 à N26.4, R26.1 et R26.2 disent que les lignes ajoutées en tête ne sont pas comptées, « comme le compteur 7 d'avant », en citant cabinets.md l. 67 : cette ligne ne le dit pas. Les règles disent le contraire : rien ne se masque (tableau-de-bord.md l. 22) ; « Tout » montre toutes les entrées (l. 23) ; ces entrées se montrent au propriétaire à l'accueil de l'espace du cabinet, et seul le bloc « Votre société » ne les compte pas (l. 90). Les lignes ajoutées comptent donc ; une ligne de bande nouvelle dit que l'ancienne ne vaut plus.
- La ligne « Aucun établissement ouvert : « Espace du cabinet » est compté » n'est pas une entrée de l'« À faire » : la liste des entrées de l'abonnement est fermée (l. 59 : moyen de paiement avant le 15, carte, mandat, facture en retard, suspension, changement de prix, plateforme agréée). Elle se retire de R24.2-accueil-du-cabinet-espace-du-cabinet ; la ligne « Espace du cabinet » se lit sur la page « Abonnement » (N24.1-abonnement-cabinet-espace-du-cabinet, « état d'exemple » déjà noté dans sa bande ; abonnements.md l. 27).
- L'entrée de l'ouverture en cours de l'éditeur porte « Fermer l'accès », pour le propriétaire seul (l. 60 ; administration-de-l-editeur.md l. 42) : « Voir l'accès » → « Fermer l'accès ».
- La ligne de la DSN de 0427 dit « DSN de novembre à déposer avant le 15/12 : à noter une fois déposée » sur ces pages et « Déposer la DSN de novembre (échéance 15/12) » sur R15.2 : c'est la même entrée, comptée une fois.

Nombres justes, page par page (catégories : QM39, option a) :

| Page | Lignes ajoutées | Tuile | Carte, « Tout », « Tous les dossiers » | Urgent | En attente | Pour information |
|---|---|---|---|---|---|---|
| R15.2 et F18.2-R15.2 (référence) | aucune | 44 · 8 urgentes | 44 | 8 | 22 | 14 |
| R24.2-accueil-du-cabinet-espace-du-cabinet | « Espace du cabinet » retirée | 44 · 8 urgentes | 44 | 8 | 22 | 14 |
| R24.2-accueil-du-cabinet-menu-et-a-faire | moyen de paiement avant le 15/12/2027 | 45 · 8 urgentes | 45 | 8 | 23 | 14 |
| R25.2-menu-du-cabinet-assistance-de-piliqi, N26.2-maintenance-bandeau-cabinet, N26.3-trop-de-demandes-cabinet, N26.4-connexion-cabinet-perdue, R26.1-menu-du-compte-du-cabinet-informations-legales, R26.1-menu-du-compte-du-cabinet-ouvert, R26.2-carte-de-notification-cabinet-ouverture-de-session, -trois-cartes, -une-carte | opposition jusqu'au 09/12/2027 ; ouverture en cours de l'éditeur ; moyen de paiement avant le 15/12/2027 | 47 · 9 urgentes | 47 | 9 | 23 | 15 |

Les puces des dossiers (Atelier Morel 9…) et le bloc « Votre société » ne changent pas. Les 11 copies de 1d de ces pages sont identiques et se recopient.

## Point 3 · Points laissés ouverts

- R16.5-ecritures-copie-au-rattachement et N15.4-rattachement-au-cabinet : l'histoire montrée est impossible. Jean P. est de Cabinet Voisin, déclaré par Troc le 15/02/2027 et retiré le 31/12/2027 (donnees-fixes-des-images.md l. 86) ; une déclaration ne devient un lien qu'avec le cabinet de son SIREN (cabinets.md l. 112 et l. 114) ; la copie se date du jour du rattachement (l. 115 et l. 116), alors que R16.5 date la copie du 05/02/2027, avant la déclaration, et montre Troc « Lié depuis le 01/02/2027 » à Cabinet Exemple. La date « Lié depuis le 01/02/2027 », sur une quarantaine de pages de Troc, est permise à elle seule (un lien peut exister avant la validation, cabinets.md l. 81) et ne change pas. Choix de l'illustration : QM41.
- Nadia Perret sur les pages « diffusion partielle » : les pages à part de 1d de V2 et V5 nomment « Nadia Perret » comme destinataire du courrier de SAS Lebrun Mobile ; le courrier va à son représentant légal, N. Lebrun (m01.js l. 66 ; donnees-fixes-des-images.md l. 87) ; la page ne montre que le nom et la commune (inscription-et-verification.md l. 27) : « Nadia Perret » → « N. Lebrun », « Lyon » reste (C6).
- Inès B., « Équipes des dossiers 6 » (R13.4-membres-vue-membre) : elle est dans l'équipe de 0427, 0512, 0633, 0641, 0655, 0702 et 0731 (lien terminé), que son menu compte aussi ; les équipes se gardent après la fin du lien (equipe-du-cabinet.md l. 57 et l. 68) : 6 → 7 (C7).
- Facture d'honoraires 000290 de Lebrun Mobile, « 18/11 » ou « 30/11 » : une écriture générée prend la date de son document (comptabilite.md l. 25) ; la pièce est du 18/11/2027 (R14.2 « Pièce du 18/11/2027 ») et novembre est ouvert (l. 33) : l'écriture se date du 18/11 et descend à sa place dans la liste (C2, C4). Ce point est rouvert par une règle (l. 25), non par une préférence. Sur les pages d'origine N13.4 et F16.16, la même pièce s'appelle « CE-2027-11-0633 » : elle devient « FAC-CAB-2027-000290 », comme sur les pages F17.12 (donnees-fixes-des-images.md l. 88 ; documents-de-vente.md l. 33) (C3).
- Chiffres de la page à part E16.1-comptabilite-apres-retrait-de-la-declaration (Troc) : la page montre l'état d'après le retrait du 31/12/2027, mais ses chiffres, son compte de résultat et ses écritures s'arrêtent au 30/11 ; les écritures de décembre existent (une par clôture du jour, l. 38). QM40.
- « Bois, panneaux, quincaillerie, petit matériel » pour SARL Troc Multimédia et SAS Mobile Express : texte d'Atelier Morel (menuiserie) ; Troc vend des biens d'occasion (47.79Z, m01.js l. 73 et l. 100) : « Marchandises neuves et objets d'occasion revendus » ; Mobile Express : « Téléphones, accessoires et pièces revendus » (A6, A10, données fixes).

## Point 4 · Montants des échéances

Règle : une échéance « ne porte un montant que d'une déclaration préparée, copiée ou notée, ou d'un calcul que le cabinet a remis (acomptes de l'impôt sur les sociétés) : PILIQI n'estime ni l'impôt sur les sociétés ni la cotisation foncière des entreprises » (production-comptable-du-cabinet.md l. 31) ; « Impôts et taxes » ne montre que les échéances notées par la société ou remises par le cabinet lié (comptabilite.md l. 104) ; l'estimation de l'impôt sur les sociétés n'est que celle que le cabinet remet ou que l'expert-comptable déclaré note (l. 106 ; missions-du-cabinet.md l. 44 et l. 45).

Inventaire (41 échéances distinctes avec un montant, `echeances.json`) :

| Échéance | Montants | Origine montrée | Décision |
|---|---|---|---|
| Acompte d'impôt sur les sociétés n°4 | 3 470, 2 850, 1 900, 3 942 | « Paiement en ligne préparé par le cabinet », « remise par Cabinet Exemple », « Relevé calculé et remis par le cabinet le 01/12/2027 », « Échéance remise par le cabinet lié » | garde son montant (calcul remis par le cabinet) |
| Acompte d'impôt sur les sociétés n°4 (0633) | 0 | « Dispense possible : les acomptes versés couvrent l'impôt estimé (à confirmer avec le cabinet) » | texte et « 0 € » retirés des pages de la société et des pages de 0655 : la société ne lit que l'estimation remise par le cabinet ou notée par l'expert-comptable déclaré (D3, 19 pages) ; sur l'échéancier du cabinet (E3.13-echeancier-sans-jour-de-depot, F3.15-echeancier-vers-le), la ligne de 0633 prend le texte de l'échéancier du chef de mission (R17.5), « (à décider par le cabinet) », sans « 0 € » : la feuille d'estimation du dossier (R18.1) propose la dispense sans l'avoir remise (missions-du-cabinet.md l. 44 et l. 45) (D5, 2 pages) |
| CFE 2027 (solde) | 1 846, 520, 640, 512, 2 960, 2 940, 2 060, 1 120 | « Avis dans l'espace professionnel », « Un avis par commune d'implantation », « prélèvement à l'échéance », aucune origine | montant retiré ; la ligne garde intitulé, date, texte et état (D1, D4, D6 à D10, D13) |
| CFE 2027 (solde), côté société | 1 846 | « remise par Cabinet Exemple » (E17.1) | montant retiré : l'échéance du dossier n'en a pas à remettre (D12) |
| CFE 2027 (solde) | 2 940 | « Échéance notée par la société · avis-cfe-2027.pdf » | garde son montant (notée par la société) |
| DSN de novembre et cotisations sociales | 13 463, 1 836, 8 710, 8 454, 2 733, 4 120 | déposée ou à déposer, calculée par le cabinet ou le prestataire de paie | garde son montant (déclaration préparée, copiée ou notée ; missions-du-cabinet.md l. 27 à l. 29) |
| TVA (CA3) de novembre, du 4e trimestre | 6 464, 6 507, 10 922,73, 16 309, 11 342, 249, 11 243, 1 463 | estimation à date, préparée par le cabinet, notée | garde son montant (`TvaDeLaPeriode`, tva-exigible-et-regimes.md l. 15) |
| Déclaration OSS du 4e trimestre | 520 | ligne « TVA de décembre (CA3) · Préparée par le cabinet · Planifié 31 janv. 2028 · Déclaration OSS » | gardé, douteux (voir « Douteux ») |

Tuiles : « Échéances des 20 jours · 24 · 81 858 € » → « 24 · 70 380 € » (R13.1 et toutes les pages qui la montrent, D2) ; « 23 · 68 395 € » (R13.2, chef de mission) → « 23 · 56 917 € » (D11). Vérifié : les 24 échéances (28 moins 4 « Fait ») font 81 858 € ; les sept soldes de CFE en font 11 478 € (1 846 + 2 960 + 512 + 640 + 2 940 + 520 + 2 060) ; 81 858 − 68 395 = 13 463, la DSN de 0427, seule échéance que Paul R. ne voit pas : ses 23 échéances comptent les sept CFE.

E3.11, E3.13 et F3.15 sont des écrans de l'espace du cabinet (marque dans l'en-tête) : corrigés à leur place.

## Questions

### QM37 · Numéro de la subdivision de la TVA collectée par taux

comptabilite.md l. 56 subdivise `445711` (métropole continentale) par taux, sans dire le numéro ; l. 40 met la TVA sur la marge sur la même subdivision de son territoire et de son taux, d'où une seule ligne pour Troc (445712 et 445713 y désignent la Corse et les DOM).
- a (recommandée, appliquée sans réponse) : « 44571120 TVA collectée, métropole continentale, taux 20 % », comme N11.2, N11.5 et N11.14, acceptées (9 pages).
- b : « 4457111 » (un chiffre par taux, dans l'ordre de la table des taux).

### QM38 · Journal de l'écriture de la clôture du jour

comptabilite.md l. 43 met la clôture au « journal de caisse de l'établissement », et l. 50 a un journal de caisse par mode ; l'écriture compte plusieurs modes.
- a (recommandée) : au journal « CA-ESP-<code> », avec tous les modes, comme N11.4 (« CA-ESP-MTR 000249 Z-MTR-2027-0249 Clôture du jour du 22/11/2027 »).
- b : une écriture par mode, chacune dans son journal « CA-<mode>-<code> ».

### QM39 · Catégorie d'urgence des lignes ajoutées de l'« À faire » du cabinet

tableau-de-bord.md l. 23 donne les filtres, sans dire où va chaque sorte d'entrée.
- a (recommandée) : opposition à une récupération (« Je m'oppose », jusqu'au 09/12/2027) → « Urgent » ; ouverture en cours de l'éditeur → « Pour information » ; moyen de paiement à ajouter avant le 15/12/2027 → « En attente ». Nombres : 45 (8, 23, 14) et 47 (9, 23, 15).
- b : les trois → « Urgent » (chacune a une date limite ou un geste). Nombres : 45 (9, 22, 14) et 47 (11, 22, 14).

### QM40 · Chiffres de la page à part E16.1-comptabilite-apres-retrait-de-la-declaration

La page montre l'état d'après le retrait du 31/12/2027 (donnees-fixes-des-images.md l. 86), avec les chiffres et les écritures du 30/11 ; aucune règle ne dit quel jour l'image montre.
- a (recommandée) : décembre s'ajoute, avec les données fixes de la section « Lignes à ajouter aux données fixes » (chiffre d'affaires de décembre 31 840,00 €, compte de résultat au 31/12, soldes au 31/12, dix écritures de décembre).
- b : les chiffres du 30/11 restent, la bande dit « état illustratif : chiffres de la base arrêtée au 30/11 » (nouveau-piliqi.md l. 34).

### QM41 · Histoire du rattachement de Troc Multimédia (R16.5-ecritures-copie-au-rattachement, N15.4-rattachement-au-cabinet)

Voir le point 3 : la déclaration de Jean P. ne peut devenir un lien qu'avec Cabinet Voisin, et la base la fait finir par un retrait. Un rattachement à Cabinet Exemple demanderait une personne déclarée de son SIREN avant sa vérification, ce que cabinets.md l. 99 rend impossible pour un cabinet déjà vérifié.
- a (recommandée) : R16.5 garde son image (avec les comptes du point 1) et reçoit une ligne de bande « état illustratif de la copie au rattachement, hors de l'histoire des données fixes » (C5) ; N15.4-rattachement : « Vos échanges continuent avec Cabinet Exemple » → « … avec Cabinet Voisin », et une ligne de bande « état illustratif, autre que celui de la base » (C8).
- b : aucune des deux pages ne change pour ce point.
- c : les deux pages et la quarantaine de pages « Lié depuis le 01/02/2027 » racontent une autre histoire (nouvelle personne déclarée, nouvelles dates) : non recommandée, contraire à donnees-fixes-des-images.md l. 86.

### QM42 · Forme de l'écriture du paiement d'un rachat du livre de police

Le paiement d'un rachat se note avec son mode, sa date et sa référence (livre-de-police-et-occasion.md l. 54) ; en espèces, il sort de la caisse et le relevé de la caisse le compte à part (caisse-et-clotures.md l. 27 et l. 41) ; un paiement a son écriture générée (comptabilite.md l. 38). La facture d'achat du rachat passe en 607 / 401 (l. 45 et l. 46). Seule la forme de l'écriture du paiement manque : l. 42 ne décrit que le paiement d'un client (`411`).
- a (recommandée) : l'écriture du paiement se montre juste au-dessus de son rachat, même date, même montant : en espèces, « CA-ESP-<code> · Paiement du rachat n° … en espèces », 401 du vendeur au débit, 530 au crédit ; par virement, « BQ01 · Paiement du rachat n° … », 401 au débit, 512 au crédit.
- b : la liste ne montre que l'écriture du rachat (607 / 401) ; la bande dit que le paiement a son écriture, non montrée.

### QM43 · Pages de comptabilité dont les écritures ne peuvent pas être celles du dossier montré

- Huit pages montrent les écritures de Lebrun Mobile (« boutique et atelier », téléphones, place de marché, pièce CE-2027-11-0633) sous l'en-tête d'un autre dossier : 0427 SAS Atelier Morel, menuiserie (N13.4-comptabilite-assistant-brouillard, F16.16-comptabilite-assistant et leurs F17.12) ; 0702 SAS Maison Ferrand, épicerie fine (N13.4-comptabilite-sans-signataire, F16.16-comptabilite-sans-signataire et leurs F17.12). L'en-tête ne peut pas devenir 0633 : l'assistante Sarah V. n'est pas dans l'équipe de 0633, et l'état « sans signataire » est celui de l'équipe de 0702.
- N13.4-comptabilite-exercice-clos montre l'exercice 2026 de Lebrun Mobile avec un « Z de caisse du 22 au 29/12 · Générée par PILIQI » du 29/12/2026 ; Lebrun Mobile est validée le 12/01/2027 (m01.js l. 50 : `age` est le nombre de jours depuis la validation ; l. 66 : 325 jours avant le 03/12/2027 ; même calcul que Troc, 303 jours, validée le 03/02/2027 d'après donnees-fixes-des-images.md l. 86) ; avant la validation, aucune opération commerciale réelle (inscription-et-verification.md l. 48).
- Donner à ces pages les journaux et les comptes du point 1 dessinerait une image fausse avec une ligne de bande qui cite une règle.
- a (recommandée) : les neuf pages restent hors de ce plan ; une étude à part leur donne des écritures qui peuvent exister (celles de chaque dossier montré, d'après ses données fixes ; pour 2026, des écritures saisies, sans Z généré par PILIQI), puis les comptes et les journaux du point 1.
- b : dans ce plan même, les huit pages prennent des écritures d'Atelier Morel et de Maison Ferrand à écrire aux données fixes, et le Z du 29/12/2026 devient une écriture saisie « OD · Ventes du 22 au 29/12/2026 (caisse d'avant PILIQI) », même montant.

## Lignes à ajouter aux données fixes

À écrire par l'appelant dans `donnees-fixes-des-images.md` avant le dessin (cette étude n'y touche pas) :

1. Comptabilité d'une société (« Tenue dans PILIQI ») : comptes de la liste de PILIQI (comptabilite.md l. 55 à l. 60), sans les zéros d'un plan à six chiffres ; TVA collectée « 44571120 » (QM37) ; clôture du jour au journal « CA-ESP-<code> » (QM38) ; journaux de comptabilite.md l. 50.
2. Plan standard de Cabinet Exemple (dossiers « Tenue par mon cabinet ») : comptes de six chiffres, sauf le compte d'attente 4711 ; 445710 TVA collectée (20 %), 512000 Banque principale, 530000 Caisse ; journaux de comptabilite.md l. 50 (production-comptable-du-cabinet.md l. 17, l. 18 et l. 23).
3. « Achats consommés » : SARL Troc Multimédia « Marchandises neuves et objets d'occasion revendus » ; SAS Mobile Express « Téléphones, accessoires et pièces revendus ».
4. Dépôt-vente de Troc, vente du 21/11/2027 : prix 1 120,00 € TTC, somme due au déposant 784,00 €, marge 336,00 € TTC, TVA de la marge 56,00 € ; facture d'achat « Créée par le dépôt-vente » du 21/11/2027 (AC-NTE, 607 / 401 du déposant, 784,00).
5. Honoraires de novembre de Lebrun Mobile : FAC-CAB-2027-000290 du 18/11/2027, écriture du 18/11.
6. Inès B. : équipes de sept dossiers (0427, 0512, 0633, 0641, 0655, 0702, 0731).
7. QM41, option a : R16.5-ecritures-copie-au-rattachement et N15.4-rattachement-au-cabinet sont des états illustratifs, hors de l'histoire de Troc et de Jean P. de la ligne 86.
8. QM40, option a · Troc Multimédia, décembre 2027 (page à part E16.1 après le retrait) :
   - chiffre d'affaires de décembre 31 840,00 € HT ; 2027 : 373 400,48 € (tuile « 373 400 € · De janvier à décembre ») ; étiquette du dernier mois « 31,84 k€ » sur « déc. » ;
   - compte de résultat simplifié au 31/12 : achats consommés 250 170,00 € (décembre 21 330,00) ; services extérieurs 48 860,56 € (4 071,72) ; salaires et charges sociales 61 404,00 € (5 117,00) ; charges financières 190,00 € (16,00) ; résultat provisoire 12 775,92 € (tuile « 12 776 € ») ; au 31/12, trésorerie 9 536 € (9 923 € au 30/11, banque −1 213,20 et caisse +826,00 par les écritures montrées, les autres mouvements de décembre se compensant), clients à encaisser 0 €, fournisseurs à payer 5 256 € (le rachat montré est payé) ;
   - dix dernières écritures, de la plus récente à la plus ancienne :

| Date | Journal | Libellé | Débit | Crédit |
|---|---|---|---|---|
| 31/12 | BQ01 | Salaires de décembre (virements) · 3 280,99 € | 421 3 280,99 | 512 3 280,99 |
| 31/12 | OD | Paie de décembre 2027 · journal de paie du prestataire (2 salariés) · 5 117,00 € | 6411 4 300,00 ; 6451 653,60 ; 6453 163,40 | 421 3 280,99 ; 431 1 315,80 ; 437 447,20 ; 4421 73,01 |
| 31/12 | CA-ESP-NTE | Clôture du jour du 31/12/2027 · Nantes · Talensac · 1 519,60 € | 530 312,40 ; 5115 1 207,20 | 707 1 266,33 ; 44571120 253,27 |
| 30/12 | CA-ESP-NTE | Clôture du jour du 30/12/2027 · Nantes · Talensac · 1 344,00 € | 530 260,40 ; 5115 1 083,60 | 707 1 120,00 ; 44571120 224,00 |
| 29/12 | BQ01 | Remise carte bancaire des clôtures du 27 et du 28/12 · 2 140,80 € | 512 2 140,80 | 5115 2 140,80 |
| 28/12 | CA-ESP-NTE | Clôture du jour du 28/12/2027 · Nantes · Talensac · 1 092,00 € | 530 216,00 ; 5115 876,00 | 707 910,00 ; 44571120 182,00 |
| 28/12 | CA-ESP-NTE | Paiement du rachat n° 2027-851 en espèces · 210,00 € (QM42) | 401 du vendeur 210,00 | 530 210,00 |
| 28/12 | AC-NTE | Rachat à un particulier · livre de police n° 2027-851 · Console PlayStation 5 · 825 Go · 210,00 € | 607 210,00 | 401 du vendeur 210,00 |
| 27/12 | CA-ESP-NTE | Clôture du jour du 27/12/2027 · Nantes · Talensac · 1 512,00 € | 530 247,20 ; 5115 1 264,80 | 707 1 260,00 ; 44571120 252,00 |
| 15/12 | BQ01 | Prélèvement à la source de novembre (DSN) · 73,01 € | 4421 73,01 | 512 73,01 |

   Contrôles : chaque écriture est équilibrée ; la TVA de chaque clôture est 20 % de sa ligne 707, arrondie au centime ; 1 264,80 + 876,00 = 2 140,80 ; 373 400,48 − 250 170,00 − 48 860,56 − 61 404,00 − 190,00 = 12 775,92 ; le n° 2027-851 suit le plus grand numéro de Troc employé dans la maquette (2027-831).

## Ordre et lots

Les lots ne dépendent pas l'un de l'autre ; dans un lot, chaque page se corrige et se capture avant ses copies, et une copie de copie après sa source. Chaque lot écrit son LISEZMOI comme les lots d'avant (`images-module-1d/LISEZMOI-ECH-<lot>.md`) et capture sous un nom à lui (`ECH-H1`, `ECH-H2`…).

| Lot | Pages | Contenu |
|---|---|---|
| H1 | 13 | Société Troc Multimédia et Mobile Express : pages à part de E16.1 ×3, E14.4 et E11.6 ; F16.11, Q17.7 ; fiches « Plan de la société » (R16.2-fiche-collaboratrice et ses variantes) ; R16.4-banque-tenue-dans-piliqi ; R16.5-ecritures-copie-au-rattachement (avec QM40 et QM41) |
| H2 | 14 | Lebrun Mobile (0633) : comptabilité de la société vue par le cabinet (N13.4 ×2, F16.16, F17.12 ×3), dossier « Tenue par mon cabinet » (N13.4 remise du FEC et écritures, leurs F17.12), journaux de la société lus par le cabinet (R14.1 ×3, R23.1) |
| H3 | 30 | Dossier 0427 « Tenue par mon cabinet » : journaux de la règle, plan standard de Cabinet Exemple (dont les fiches « Plan standard du cabinet »), pages de banque des dossiers |
| H4a | 35 | Montants des échéances, espace du cabinet (accueils, échéanciers, synthèses, fiches de dossier) |
| H4b | 27 | Montants des échéances, SAS Atelier Morel (« Mon cabinet », déclarations, impôts et taxes) |
| H4c | 35 | Montants des échéances, autres sociétés (Troc, Mobile Express, Lebrun) et administrateurs |
| H5 | 26 | Compteurs de l'« À faire » (11 pages et leurs 11 copies), Nadia Perret (V2, V5), Inès B. (R13.4), N15.4-rattachement (QM41) |

## Douteux, non vérifié

- R16.5-ecritures-copie-au-rattachement montre une copie de l'exercice 2026 de Troc (validée le 03/02/2027), faite d'une facture d'achat saisie : une écriture saisie après la validation sur un exercice 2026 encore ouvert reste possible ; laissé à QM41.
- Déclaration OSS du 4e trimestre, 520 € (« Préparée par le cabinet », 31 janv. 2028) : montant gardé comme déclaration préparée ; que ce soit bien une déclaration préparée n'a pas été vérifié page par page.
- Établissement des rachats n° 2027-306, 314 et 315 de Mobile Express : AC-MTR d'après donnees-fixes-des-images.md l. 13 (Montreuil a « Objets d'occasion ») ; Vincennes l'a aussi (m01.js l. 99) ; la page ne le dit pas.
- R14.2-charges-collaboratrice et R14.2-renvoyer-une-charge (pages d'origine) nomment aussi la pièce « CE-2027-11-0633 » ; hors des quatre points, elles ne sont pas dans ce plan.
- Q16.1-tenue-hors-de-piliqi-d-un-client-lie montre « VT » sur des écritures importées par le cabinet : journal du fichier importé, laissé tel quel ; aucune règle relue n'en parle.
- N13.4-comptabilite-lien-insuffisant et N13.4-comptabilite-lien-termine : aucun compte ni journal n'y a été trouvé par les scripts ; leur contenu n'a pas été relu à l'œil.
- Le contenu exact de chaque page N16.x n'a été relu que par le texte extrait ; une cellule de tableau dessinée autrement (image, icône) peut avoir échappé aux scripts.

<!-- TABLEAUX : écrits par scripts/plan.py, ne pas modifier à la main -->

## Catalogue des changements

Chaque changement a un numéro (A pour le point 1, B pour le point 2, C pour le point 3, D pour le point 4) ; les tableaux des lots ne donnent que les numéros. La ligne de bande à écrire est le texte du changement, précédé de son étiquette et suivi de ses règles entre parenthèses ; sur une page à part de 1d, la ligne commence par « Correction proposée » (consignes, point 4). « Pages » : nombre de pages du plan qui portent ce changement, copies comprises.

| N° | Étiquette | Changement (avant → après, et pourquoi) | Règles (vérifiées) | Pages |
|---|---|---|---|---|
| A1 | Changé | Comptes : chaque compte de la liste suit la table de passage (401000 → 401 Fournisseurs (compte auxiliaire du fournisseur) ; 421000 → 421 Personnel - Rémunérations dues ; 431000 → 431 Sécurité sociale ; 437100 → 437 Autres organismes sociaux ; 442100 → 4421 Prélèvements à la source (Impôt sur le revenu) ; 445660 → 44566 TVA sur autres biens et services ; 511500 → 5115 Cartes à encaisser ; 512000 → 512 Banques ; 530000 → 530 Caisse ; 607400 et 607420 → 607 Achats de marchandises ; 622600 → 6226 Honoraires ; 641100 → 6411 Salaires, appointements ; 645100 → 6451 Cotisations à l’Urssaf ; 645300 → 6453 Cotisations aux caisses de retraites ; 707400, 707500 et 707800 → 707 Ventes de marchandises), avec l’intitulé du PCG ou de la subdivision de PILIQI ; « 445712 TVA collectée (20 %) » et « 445713 TVA collectée sur la marge » deviennent une seule ligne « 44571120 TVA collectée, métropole continentale, taux 20 % » (QM37, option a). | comptabilite.md l. 38 ; comptabilite.md l. 55 ; comptabilite.md l. 56 ; comptabilite.md l. 57 ; comptabilite.md l. 60 ; comptabilite.md l. 40 ; comptabilite.md l. 43 | 6 |
| A2 | Changé | Journaux : « BQ » → « BQ01 » (salaires, prélèvement des honoraires, remise carte, prélèvement à la source) ; « PA Paie de novembre » → « OD » (écriture saisie depuis le journal de paie) ; « AC » des rachats → « AC-NTE ». | comptabilite.md l. 50 ; comptabilite.md l. 26 ; missions-du-cabinet.md l. 22 ; maquette/demo/fictif/m01.js l. 100 | 6 |
| A3 | Changé | Écriture « VT · Z de caisse du 15 au 21/11 · Nantes » → « CA-ESP-NTE · Clôture du jour du 21/11/2027 · Nantes · Talensac », pièce son ticket Z (QM38, option a), lignes : 530 Caisse 416,26 ; 5115 Cartes à encaisser 3 052,54 ; 707 Ventes de marchandises 3 086,33 ; 44571120 TVA collectée, métropole continentale, taux 20 % 382,47 (débit = crédit = 3 468,80). Les 280,00 de « 706800 Commissions de dépôt-vente » et les 784,00 de « 467500 Déposants » disparaissent : l’objet en dépôt se vend sur la marge, au nom de l’établissement ; la somme due au déposant naît de la facture d’achat « Créée par le dépôt-vente » (écriture ajoutée à la liste, 21/11, AC-NTE : 607 au débit 784,00 ; 401 du déposant au crédit 784,00). | comptabilite.md l. 38 ; comptabilite.md l. 40 ; comptabilite.md l. 43 ; comptabilite.md l. 46 ; comptabilite.md l. 50 ; livre-de-police-et-occasion.md l. 80 et l. 84 | 6 |
| A4 | Changé | Rachats du livre de police (n° 2027-824, 825, 826) : « 607400 ou 607420 au débit, 512000 ou 530000 au crédit » → « 607 Achats de marchandises au débit, 401 du vendeur (compte auxiliaire) au crédit » : la facture d’achat que crée le livre de police porte son prix en 607 et le fournisseur en 401. Son paiement s’ajoute juste au-dessus d’elle, écriture à part, même date, même montant (QM42, option a) : n° 2027-826 et 825, payés par la banque, « BQ01 · Paiement du rachat n° … » (401 du vendeur au débit, 512 Banque au crédit) ; n° 2027-824, payé en espèces, « CA-ESP-NTE · Paiement du rachat n° 2027-824 en espèces » (401 du vendeur au débit, 530 Caisse au crédit). | comptabilite.md l. 38 ; comptabilite.md l. 45 ; comptabilite.md l. 46 ; comptabilite.md l. 50 ; comptabilite.md l. 57 ; livre-de-police-et-occasion.md l. 54 ; caisse-et-clotures.md l. 27 et l. 41 | 6 |
| A5 | Changé | Écriture « AC · Cabinet Exemple · Honoraires de novembre (forfait mensuel) · facture électronique reçue » → journal « CH » : une facture reçue de frais s’importe en charge ; lignes 6226 Honoraires 650,00 ; 44566 TVA sur autres biens et services 130,00 ; 401 Fournisseurs · Cabinet Exemple 780,00. | comptabilite.md l. 47 ; comptabilite.md l. 50 ; facture-electronique.md l. 43 et l. 46 | 6 |
| A6 | Données fixes | Données fixes · « Achats consommés · Bois, panneaux, quincaillerie, petit matériel. » → « Achats consommés · Marchandises neuves et objets d’occasion revendus. » : SARL Troc Multimédia vend des biens d’occasion (47.79Z) dans un établissement « Revente d’articles » et « Objets d’occasion ». | maquette/demo/fictif/m01.js l. 73 ; maquette/demo/fictif/m01.js l. 100 ; nouveau-piliqi.md l. 34 | 6 |
| A7 | Changé | Comptes : chaque compte suit la table de passage (401000 → 401 Fournisseurs (compte auxiliaire du fournisseur) ; 421000 → 421 Personnel - Rémunérations dues ; 431000 → 431 Sécurité sociale ; 437100 → 437 Autres organismes sociaux ; 442100 → 4421 Prélèvements à la source (Impôt sur le revenu) ; 445660 → 44566 TVA sur autres biens et services ; 511500 → 5115 Cartes à encaisser ; 512000 → 512 Banques ; 530000 → 530 Caisse ; 607400 et 607420 → 607 Achats de marchandises ; 622600 → 6226 Honoraires ; 641100 → 6411 Salaires, appointements ; 645100 → 6451 Cotisations à l’Urssaf ; 645300 → 6453 Cotisations aux caisses de retraites ; 707400, 707500 et 707800 → 707 Ventes de marchandises) ; même écritures, mêmes montants. | comptabilite.md l. 38 ; comptabilite.md l. 55 ; comptabilite.md l. 56 ; comptabilite.md l. 57 ; comptabilite.md l. 60 | 1 |
| A8 | Changé | Journaux : « BQ » → « BQ01 » ; « PA Paie de novembre » → « OD » ; « AC » des rachats (livre de police de Montreuil) → « AC-MTR ». | comptabilite.md l. 50 ; comptabilite.md l. 26 ; missions-du-cabinet.md l. 22 ; donnees-fixes-des-images.md l. 13 | 1 |
| A9 | Changé | Rachats du livre de police (n° 2027-306, 314, 315) : « 607400 au débit, 530000 au crédit » → « 607 Achats de marchandises au débit, 401 du vendeur (compte auxiliaire) au crédit » ; son paiement en espèces s’ajoute juste au-dessus d’elle, écriture à part, même date, même montant : « CA-ESP-MTR · Paiement du rachat n° … en espèces » (401 du vendeur au débit, 530 Caisse au crédit) (QM42, option a). | comptabilite.md l. 38 ; comptabilite.md l. 45 ; comptabilite.md l. 46 ; comptabilite.md l. 50 ; comptabilite.md l. 57 ; livre-de-police-et-occasion.md l. 54 ; caisse-et-clotures.md l. 27 et l. 41 ; donnees-fixes-des-images.md l. 13 | 1 |
| A10 | Données fixes | Données fixes · « Achats consommés · Bois, panneaux, quincaillerie, petit matériel. » → « Achats consommés · Téléphones, accessoires et pièces revendus. » : SAS Mobile Express revend des téléphones et des objets d’occasion. | donnees-fixes-des-images.md l. 13 ; nouveau-piliqi.md l. 34 | 1 |
| A11 | Changé | Liste des journaux : « VT · Ventes, AC · Achats, BQ01 · Banque, PA · Paie, OD » (ou « … CH · Charges … IN · Inventaire ») → « VT-LYN · Ventes, AC-LYN · Achats, CA-ESP-LYN, CA-CB-LYN… · Caisse par mode, CH · Charges, BQ01 · Banque, TV · TVA, OD · Opérations diverses, IN · Inventaire, AN · À-nouveaux » : les journaux de la société sont ceux de la règle, un jeu VT, AC et caisse par mode pour chaque établissement, sans « PA ». | comptabilite.md l. 50 ; maquette/demo/fictif/m01.js l. 96 | 6 |
| A12 | Changé | Écritures : honoraires de Cabinet Exemple « AC » → « CH » (charge validée), lignes 6226 Honoraires, 44566 TVA sur autres biens et services, 401 Fournisseurs · Cabinet Exemple ; « BQ » → « BQ01 » ; « PA Paie de novembre » (brouillard) → « OD » ; « VT · Place de marché en ligne · ventes du 16 au 30/11 (6 téléphones…) » → l’écriture d’une seule facture : « VT-LYN · Facture … · vente sur place de marché en ligne (téléphone d’occasion, régime de la marge) », montant d’une vente (329,00 €) ; « VT · Z de caisse du 15 au 21/11 (boutique et atelier) » → « CA-ESP-LYN · Clôture du jour du 21/11/2027 », pièce son ticket Z (QM38, option a), montant gardé. | comptabilite.md l. 38 ; comptabilite.md l. 43 ; comptabilite.md l. 47 ; comptabilite.md l. 50 ; comptabilite.md l. 26 ; missions-du-cabinet.md l. 22 ; facture-electronique.md l. 43 | 6 |
| A13 | Changé | Comptes : 622600 → 6226 Honoraires, 445660 → 44566 TVA sur autres biens et services, 401000 → 401 Fournisseurs (aucun compte de six chiffres dans la comptabilité de la société). | comptabilite.md l. 38 ; comptabilite.md l. 55 ; comptabilite.md l. 56 ; comptabilite.md l. 57 ; comptabilite.md l. 60 | 6 |
| A14 | Changé | Écritures proposées depuis les documents : « VT · Place de marché en ligne · ventes du 16 au 30/11 » → l’écriture d’une seule facture (montant d’une vente, 329,00 €) ; « VT · Z de caisse du 15 au 21/11 (boutique et atelier) » → « Clôture du jour du 21/11/2027 », au journal de caisse de l’établissement (QM38, option a) ; « PA Paie de novembre » (brouillard) → « OD ». Les comptes de six chiffres restent : c’est le plan standard du cabinet. | production-comptable-du-cabinet.md l. 17 ; production-comptable-du-cabinet.md l. 18 ; production-comptable-du-cabinet.md l. 23 ; comptabilite.md l. 38 ; comptabilite.md l. 43 ; comptabilite.md l. 26 ; missions-du-cabinet.md l. 22 | 4 |
| A15 | Changé | Journaux : « VT », « AC », « BQ » → « VT-LYN », « AC-LYN », « BQ01 » ; « CH » pour la charge des honoraires : la comptabilité du dossier suit les mêmes règles que celle de la société, ses propositions sont bâties par ses règles de génération, qui donnent à chaque écriture son journal ; seul le plan de comptes est celui du cabinet. | production-comptable-du-cabinet.md l. 17 ; production-comptable-du-cabinet.md l. 18 ; production-comptable-du-cabinet.md l. 23 ; comptabilite.md l. 25 ; comptabilite.md l. 50 | 4 |
| A16 | Changé | Journaux de la fiche : « VT Ventes · AC Achats · CH Charges · BQ Banque · OD Opérations diverses · IN Inventaire » → « VT-NTE Ventes · AC-NTE Achats · CA-ESP-NTE, CA-CB-NTE… Caisse par mode · CH Charges · BQ01 Banque · TV TVA · OD Opérations diverses · IN Inventaire · AN À-nouveaux » : ce sont les journaux de la comptabilité de la société, tenue dans PILIQI. | comptabilite.md l. 50 ; maquette/demo/fictif/m01.js l. 100 | 4 |
| A17 | Données fixes | Données fixes · « Plan standard du cabinet (six chiffres), tenu par le cabinet » → « Plan standard du cabinet, tenu par le cabinet » : le plan de Cabinet Exemple a aussi le compte d’attente 4711 dans ses dossiers (R16.1, R16.4, R17.2, N17.1) ; journaux, ceux de la règle (mêmes règles que la société, propositions bâties par ses règles de génération) : « VT Ventes · AC Achats · BQ Banque · OD » → « VT-ATM Ventes · AC-ATM Achats · CH Charges · BQ01 Banque · TV TVA · OD Opérations diverses · IN Inventaire · AN À-nouveaux ». | production-comptable-du-cabinet.md l. 17 ; production-comptable-du-cabinet.md l. 18 ; production-comptable-du-cabinet.md l. 23 ; comptabilite.md l. 25 ; comptabilite.md l. 50 ; maquette/demo/fictif/m01.js l. 93 | 5 |
| A18 | Changé | « VIR DEPOSANTS DEPOT-VENTE 01-21/11 · −448,00 € · → 467500 Déposants : sommes à reverser » → « → 401 Fournisseurs · déposants (un compte auxiliaire par déposant) » : régler le déposant, c’est payer la facture d’achat du dépôt ; « 627000 Services bancaires » → « 627 Services bancaires et assimilés » ; « 627800 Commissions carte bancaire » → « 6278 Autres frais et commissions sur prestations de services ». | comptabilite.md l. 38 ; comptabilite.md l. 45 ; comptabilite.md l. 55 ; livre-de-police-et-occasion.md l. 84 et l. 86 | 1 |
| A19 | Changé | Écriture copiée de la comptabilité de la société : « AC » → « CH » (charge d’entretien) ; « 615000 Entretien et réparations » → « 615 Entretien et réparation » ; « 445660 » → « 44566 TVA sur autres biens et services » ; « 401000 » → « 401 Fournisseurs ». | comptabilite.md l. 38 ; comptabilite.md l. 47 ; comptabilite.md l. 50 ; cabinets.md l. 115 et l. 116 | 1 |
| A20 | Changé | Colonne « Journal » des clôtures : « CA-PAR », « CA-MTR », « CA-VIN » → « CA-ESP-PAR », « CA-ESP-MTR », « CA-ESP-VIN » (QM38, option a) : aucun journal « CA-<code> » n’existe ; la clôture du jour s’écrit au journal de caisse de l’établissement. | comptabilite.md l. 43 ; comptabilite.md l. 50 | 2 |
| A21 | Changé | Lignes « Clôture du jour » : « VT-LYO », « VT-FDF » → « CA-ESP-LYO », « CA-ESP-FDF » (QM38, option a) ; les factures gardent « VT-LYO ». | comptabilite.md l. 43 ; comptabilite.md l. 50 | 1 |
| A22 | Données fixes | Données fixes · « AC-TIL », « CA-CB-TIL », « T-TIL-2026-9001 » → « AC-HTL », « CA-CB-HTL », « T-HTL-2026-9001 » : le code de l’Hôtel des Tilleuls est HTL. | maquette/demo/fictif/m01.js l. 94 ; nouveau-piliqi.md l. 34 ; documents-de-vente.md l. 33 | 1 |
| A23 | Changé | Journaux du dossier 0427, ceux de la règle (mêmes règles que la société ; propositions bâties par ses règles de génération, qui donnent son journal à chaque écriture) : « VT » → « VT-ATM », « AC » → « AC-ATM » (« CH » pour une facture reçue de frais importée en charge), « BQ » → « BQ01 », « PA » → « OD » ; les numéros suivent (« VT-ATM 000214 », « 2027-VT-ATM-0214 ») ; « OD » et « AN » restent. Les comptes de six chiffres restent : plan standard du cabinet. | production-comptable-du-cabinet.md l. 17 ; production-comptable-du-cabinet.md l. 18 ; production-comptable-du-cabinet.md l. 23 ; comptabilite.md l. 25 ; comptabilite.md l. 50 ; comptabilite.md l. 26 ; missions-du-cabinet.md l. 22 | 14 |
| A24 | Données fixes | Données fixes · « 445712 TVA collectée (20 %) » → « 445710 TVA collectée (20 %) » : le plan standard de Cabinet Exemple nomme ce compte 445710 dans ses autres dossiers (E16.1, Atelier Morel). | production-comptable-du-cabinet.md l. 18 ; nouveau-piliqi.md l. 34 | 1 |
| A25 | Données fixes | Données fixes · « Compte d’attente 471 » → « Compte d’attente 4711 », le numéro de ce compte dans les autres dossiers de Cabinet Exemple (R16.1, R16.4, R17.2, N17.1). | production-comptable-du-cabinet.md l. 18 ; nouveau-piliqi.md l. 34 | 2 |
| A26 | Données fixes | Données fixes · « 512100 » → « 512000 » (« Banque principale ») et, s’il y est, « 531000 » → « 530000 » : le dossier 0427 nomme sa banque 512000 partout ailleurs (E16.1, N16.4, N16.6, R16.5), et la caisse est 530000 dans le plan du cabinet (N13.4). | production-comptable-du-cabinet.md l. 18 ; nouveau-piliqi.md l. 34 | 2 |
| A27 | Données fixes | Données fixes · « compte 512 » → « compte 512000 », et « 627000 », « 627800 », « 613200 » restent : dans un dossier, le compte de banque du plan standard de Cabinet Exemple est 512000. | production-comptable-du-cabinet.md l. 18 ; nouveau-piliqi.md l. 34 | 6 |
| B1 | Retiré | Retiré · la ligne « Aucun établissement ouvert : « Espace du cabinet » est compté. … Voir mon abonnement » de l’« À faire » : elle n’est pas une entrée de l’abonnement que la règle donne (moyen de paiement, carte, mandat, facture en retard, suspension, changement de prix, plateforme à désigner) ; la ligne « Espace du cabinet » se lit sur la page « Abonnement » (N24.1-abonnement-cabinet-espace-du-cabinet). Les compteurs restent 44 (tuile « 44 · 8 urgentes », carte, « Tout », « Tous les dossiers »). Bande : une ligne dit que la ligne « Ajout · dans l’« À faire », la ligne qui dit que l’« Espace du cabinet » est comptée… » ne vaut plus. | tableau-de-bord.md l. 59 ; tableau-de-bord.md l. 90 ; abonnements.md l. 27 | 1 |
| B2 | Changé | Compteurs : la ligne « Ajoutez un moyen de paiement… avant le 15/12/2027 » compte : tuile « 44 · 8 urgentes » → « 45 · 8 urgentes » ; carte « 44 » → « 45 » ; « Tout 44 » → « Tout 45 » ; « En attente 22 » → « En attente 23 » (QM39, option a) ; « Tous les dossiers 44 » → « Tous les dossiers 45 » ; « Urgent 8 », « Pour information 14 » et les puces des dossiers restent ; le bloc « Votre société » ne change pas. Changé · la ligne « les lignes que cette page ajoute en tête de l’« À faire » … ne sont pas comptées dans les 44 » ne vaut plus : « Tout » montre toutes les entrées, rien ne se masque, et seul le bloc « Votre société » ne compte pas ces entrées. | tableau-de-bord.md l. 22 ; tableau-de-bord.md l. 23 ; tableau-de-bord.md l. 59 ; tableau-de-bord.md l. 90 | 1 |
| B3 | Changé | Compteurs : les trois lignes du propriétaire comptent (opposition jusqu’au 09/12/2027 : « Urgent » ; accès de l’éditeur : « Pour information » ; moyen de paiement avant le 15/12/2027 : « En attente » ; QM39, option a) : tuile « 44 · 8 urgentes » → « 47 · 9 urgentes » ; carte « 44 » → « 47 » ; « Tout 44 » → « Tout 47 » ; « Urgent 8 » → « Urgent 9 » ; « En attente 22 » → « En attente 23 » ; « Pour information 14 » → « Pour information 15 » ; « Tous les dossiers 44 » → « Tous les dossiers 47 » ; les puces des dossiers et le bloc « Votre société » restent. Changé · la ligne « les lignes que cette page ajoute en tête de l’« À faire » … ne sont pas comptées dans les 44 » ne vaut plus : « Tout » montre toutes les entrées, rien ne se masque, et seul le bloc « Votre société » ne compte pas ces entrées. | tableau-de-bord.md l. 22 ; tableau-de-bord.md l. 23 ; tableau-de-bord.md l. 59 ; tableau-de-bord.md l. 90 | 9 |
| B4 | Changé | Changé · le bouton de la ligne « L’éditeur consulte votre cabinet en lecture seule jusqu’à 18 h. » : « Voir l’accès » → « Fermer l’accès » : l’entrée de l’ouverture en cours porte ce geste, que seul le propriétaire fait. | tableau-de-bord.md l. 60 ; administration-de-l-editeur.md l. 42 | 9 |
| C1 | Changé | QM40, option a · la page à part montre l’état d’après le retrait du 31/12/2027 avec décembre, dont les écritures existent (une écriture par clôture du jour, par facture, par paie) ; données fixes de décembre à ajouter (plan, « Lignes à ajouter aux données fixes ») : tuiles « Chiffre d’affaires 2027 · 373 400 € · De janvier à décembre », « Résultat provisoire 12 776 € » ; « Trésorerie 9 923 € » → « 9 536 € » (soldes au 31/12 : les écritures de décembre montrées y mènent, les autres mouvements de décembre se compensant) ; « Clients à encaisser 0 € » et « Fournisseurs à payer 5 256 € » valent encore au 31/12 ; graphique : barre « déc. » de 31 840,00 €, l’étiquette du dernier mois passe de « 9,02 k€ » (nov.) à « 31,84 k€ » (déc.) ; tableau : « décembre 31 840,00 € » au lieu de « — » ; « Compte de résultat simplifié au 30/11 » → « au 31/12 » : chiffre d’affaires « de janvier à décembre » 373 400,48 € ; achats consommés 250 170,00 € ; services extérieurs 48 860,56 € ; salaires et charges sociales 61 404,00 € ; charges financières 190,00 € ; résultat provisoire 12 775,92 € ; « Dernières écritures » : les dix écritures de décembre du plan (31/12 BQ01 salaires de décembre 3 280,99 ; 31/12 OD paie de décembre 5 117,00 ; 31/12, 30/12, 28/12 et 27/12 CA-ESP-NTE clôtures du jour 1 519,60, 1 344,00, 1 092,00 et 1 512,00 ; 29/12 BQ01 remise carte des clôtures du 27 et du 28/12 2 140,80 ; 28/12 AC-NTE rachat à un particulier n° 2027-851 (console PlayStation 5, 210,00 ; 607 au débit, 401 du vendeur au crédit) et, juste au-dessus, 28/12 CA-ESP-NTE paiement de ce rachat en espèces (210,00 ; 401 au débit, 530 au crédit ; QM42, option a) ; 15/12 BQ01 prélèvement à la source de novembre 73,01), comptes et journaux de la société (point 1). | comptabilite.md l. 25 ; comptabilite.md l. 38 ; comptabilite.md l. 43 ; cabinets.md l. 118 ; donnees-fixes-des-images.md l. 86 ; nouveau-piliqi.md l. 34 | 1 |
| C2 | Changé | Date de l’écriture des honoraires de novembre de Cabinet Exemple (FAC-CAB-2027-000290) : « 30/11 » → « 18/11 », la date de sa pièce (« Pièce du 18/11/2027 », R14.2) ; novembre est ouvert ; l’écriture descend à sa date dans la liste, après « 20/11 OD Extourne… », qui reste affichée. | comptabilite.md l. 25 ; comptabilite.md l. 33 | 6 |
| C3 | Données fixes | Données fixes · pièce des honoraires de novembre « CE-2027-11-0633 » → « FAC-CAB-2027-000290 », le numéro que montrent les pages F17.12 de la même écriture : les factures d’honoraires de Cabinet Exemple sont numérotées dans sa série « FAC » de l’année. | donnees-fixes-des-images.md l. 88 ; documents-de-vente.md l. 33 | 5 |
| C4 | Changé | Date de l’écriture des honoraires de novembre de Cabinet Exemple (FAC-CAB-2027-000290) : « 30/11 » → « 18/11 », la date de sa pièce ; l’écriture descend à sa date dans la liste. | comptabilite.md l. 25 ; comptabilite.md l. 33 ; production-comptable-du-cabinet.md l. 17 | 4 |
| C5 | Données fixes | QM41, option a · Données fixes · ligne de bande ajoutée : « état illustratif de la copie au rattachement, hors de l’histoire des données fixes : dans la base, Jean P. (Cabinet Voisin) est déclaré du 15/02/2027 au 31/12/2027 et sa déclaration finit par son retrait, sans rattachement ; une déclaration ne devient un lien qu’avec le cabinet de son SIREN ; la page ne montre que la forme de la copie (« Copie du JJ/MM/AAAA : la comptabilité de la société fait foi », aucune écriture ajoutée) ». L’image ne change pas pour cela (les changements du point 1 restent). | cabinets.md l. 112, l. 114, l. 115 et l. 116 ; donnees-fixes-des-images.md l. 86 | 1 |
| C6 | Données fixes | Données fixes · « Destinataire Nadia Perret » → « Destinataire N. Lebrun » ; « Commune Lyon » reste : le courrier de SAS Lebrun Mobile va à son représentant légal ; Nadia Perret est l’entrepreneur individuel de images-module-2b. | maquette/demo/fictif/m01.js l. 66 ; donnees-fixes-des-images.md l. 87 ; inscription-et-verification.md l. 27 ; societe-et-etablissements.md l. 40 | 2 |
| C7 | Données fixes | Données fixes · « Équipes des dossiers 6 » → « Équipes des dossiers 7 » : Inès B. est dans l’équipe de 0427, 0512, 0633, 0641, 0655, 0702 et 0731 (lien terminé), que son menu « Mes dossiers » compte aussi ; la vue du propriétaire compte de même les dossiers au lien terminé (« Équipes des dossiers 9 »). | equipe-du-cabinet.md l. 57 et l. 68 ; nouveau-piliqi.md l. 34 | 1 |
| C8 | Changé | QM41, option a · « Vos échanges continuent avec Cabinet Exemple dans « Mon cabinet ». » → « Vos échanges continuent avec Cabinet Voisin dans « Mon cabinet ». » : la déclaration de Jean P. ne devient un lien qu’avec le cabinet de son SIREN, Cabinet Voisin (en-tête « Mon expert-comptable · Cabinet Voisin ») ; ligne de bande « Données fixes · état illustratif, autre que celui de la base, où le propriétaire retire la déclaration le 31/12/2027 ». | cabinets.md l. 112, l. 114 et l. 115 ; donnees-fixes-des-images.md l. 86 | 1 |
| D1 | Retiré | Retiré · le montant « 1 846 € » de l’échéance « CFE 2027 (solde) » (« Avis dans l’espace professionnel · prélèvement à l’échéance ») : une échéance ne porte un montant que d’une déclaration préparée, copiée ou notée, ou d’un calcul d’acompte d’impôt sur les sociétés que le cabinet a remis ; PILIQI n’estime pas la CFE. La ligne garde son intitulé, sa date, son texte et son état, sans montant, comme « TVA de décembre (CA3) · Planifié ». | production-comptable-du-cabinet.md l. 31 ; comptabilite.md l. 104 | 92 |
| D2 | Changé | Changé · tuile « Échéances des 20 jours · 24 · 81 858 € pour vos dossiers » → « 24 · 70 380 € pour vos dossiers » : les sept soldes de CFE (1 846, 2 960, 512, 640, 2 940, 520 et 2 060 €, soit 11 478 €) n’ont plus de montant ; les 24 échéances restent. | production-comptable-du-cabinet.md l. 31 | 38 |
| D3 | Retiré | Retiré · « Dispense possible : les acomptes versés couvrent l’impôt estimé (à confirmer avec le cabinet) » et « 0 € » de « Acompte d’impôt sur les sociétés n°4 » : PILIQI n’estime ni n’établit l’impôt sur les sociétés ; la société ne lit que l’estimation que le cabinet remet ou que l’expert-comptable déclaré note, avec son auteur et sa date, et aucune n’est remise ni notée ici. La ligne garde son intitulé, sa date et son état « Planifié », sans texte d’origine ni montant. | production-comptable-du-cabinet.md l. 31 ; comptabilite.md l. 104 ; comptabilite.md l. 106 ; missions-du-cabinet.md l. 45 | 19 |
| D4 | Retiré | Retiré · le montant « 640 € » de l’échéance « CFE 2027 (solde) » (« Avis dans l’espace professionnel · prélèvement à l’échéance ») : une échéance ne porte un montant que d’une déclaration préparée, copiée ou notée, ou d’un calcul d’acompte d’impôt sur les sociétés que le cabinet a remis ; PILIQI n’estime pas la CFE. La ligne garde son intitulé, sa date, son texte et son état, sans montant, comme « TVA de décembre (CA3) · Planifié ». | production-comptable-du-cabinet.md l. 31 ; comptabilite.md l. 104 | 5 |
| D5 | Changé | Changé · « Dispense possible : les acomptes versés couvrent l’impôt estimé (à confirmer avec le cabinet) » → « Dispense possible : les acomptes versés couvrent l’impôt estimé (à décider par le cabinet) », comme l’échéancier du chef de mission (R17.5) : c’est la proposition de la feuille d’estimation du dossier 0633 (R18.1), que le cabinet n’a pas encore remise ; « 0 € » est retiré : l’échéance ne porte que le montant d’un calcul remis. La ligne garde son intitulé, sa date et son état « Planifié ». | production-comptable-du-cabinet.md l. 31 ; missions-du-cabinet.md l. 44 et l. 45 | 2 |
| D6 | Retiré | Retiré · le montant « 520 € » de l’échéance « CFE 2027 (solde) » (« Avis dans l’espace professionnel · prélèvement à l’échéance ») : une échéance ne porte un montant que d’une déclaration préparée, copiée ou notée, ou d’un calcul d’acompte d’impôt sur les sociétés que le cabinet a remis ; PILIQI n’estime pas la CFE. La ligne garde son intitulé, sa date, son texte et son état, sans montant, comme « TVA de décembre (CA3) · Planifié ». | production-comptable-du-cabinet.md l. 31 ; comptabilite.md l. 104 | 20 |
| D7 | Retiré | Retiré · le montant « 512 € » de l’échéance « CFE 2027 (solde) » (« Avis dans l’espace professionnel ») : une échéance ne porte un montant que d’une déclaration préparée, copiée ou notée, ou d’un calcul d’acompte d’impôt sur les sociétés que le cabinet a remis ; PILIQI n’estime pas la CFE. La ligne garde son intitulé, sa date, son texte et son état, sans montant, comme « TVA de décembre (CA3) · Planifié ». | production-comptable-du-cabinet.md l. 31 ; comptabilite.md l. 104 | 4 |
| D8 | Retiré | Retiré · le montant « 2 960 € » de l’échéance « CFE 2027 (solde) » (« Avis dans l’espace professionnel · prélèvement à l’échéance ») : une échéance ne porte un montant que d’une déclaration préparée, copiée ou notée, ou d’un calcul d’acompte d’impôt sur les sociétés que le cabinet a remis ; PILIQI n’estime pas la CFE. La ligne garde son intitulé, sa date, son texte et son état, sans montant, comme « TVA de décembre (CA3) · Planifié ». | production-comptable-du-cabinet.md l. 31 ; comptabilite.md l. 104 | 2 |
| D9 | Retiré | Retiré · le montant « 2 940 € » de l’échéance « CFE 2027 (solde) » (« Un avis par commune d’implantation · prélèvement à l’échéance ») : une échéance ne porte un montant que d’une déclaration préparée, copiée ou notée, ou d’un calcul d’acompte d’impôt sur les sociétés que le cabinet a remis ; PILIQI n’estime pas la CFE. La ligne garde son intitulé, sa date, son texte et son état, sans montant, comme « TVA de décembre (CA3) · Planifié ». | production-comptable-du-cabinet.md l. 31 ; comptabilite.md l. 104 | 8 |
| D10 | Retiré | Retiré · le montant « 2 060 € » de l’échéance « CFE 2027 (solde) » (« Un avis par commune d’implantation · prélèvement à l’échéance ») : une échéance ne porte un montant que d’une déclaration préparée, copiée ou notée, ou d’un calcul d’acompte d’impôt sur les sociétés que le cabinet a remis ; PILIQI n’estime pas la CFE. La ligne garde son intitulé, sa date, son texte et son état, sans montant, comme « TVA de décembre (CA3) · Planifié ». | production-comptable-du-cabinet.md l. 31 ; comptabilite.md l. 104 | 6 |
| D11 | Changé | Changé · tuile « Échéances des 20 jours · 23 · 68 395 € » → « 23 · 56 917 € » : les sept soldes de CFE (11 478 €) n’ont plus de montant. | production-comptable-du-cabinet.md l. 31 | 3 |
| D12 | Retiré | Retiré · le montant « 1 846 € » de l’échéance « CFE 2027 (solde) » (« Avis dans l’espace professionnel · prélèvement à l’échéance remise par Cabinet Exemple ») : une échéance ne porte un montant que d’une déclaration préparée, copiée ou notée, ou d’un calcul d’acompte d’impôt sur les sociétés que le cabinet a remis ; PILIQI n’estime pas la CFE. La ligne garde son intitulé, sa date, son texte et son état, sans montant, comme « TVA de décembre (CA3) · Planifié ». | production-comptable-du-cabinet.md l. 31 ; comptabilite.md l. 104 | 2 |
| D13 | Retiré | Retiré · le montant « 1 120 € » de l’échéance « CFE 2027 (solde) » (« Avis dans l’espace professionnel · prélèvement à l’échéance ») : une échéance ne porte un montant que d’une déclaration préparée, copiée ou notée, ou d’un calcul d’acompte d’impôt sur les sociétés que le cabinet a remis ; PILIQI n’estime pas la CFE. La ligne garde son intitulé, sa date, son texte et son état, sans montant, comme « TVA de décembre (CA3) · Planifié ». | production-comptable-du-cabinet.md l. 31 ; comptabilite.md l. 104 | 1 |

## Pages par lot

### Lot H1 · 13 pages (à sa place (cabinet) 5, à sa place (Claude) 2, copie 1, page à part (1d) 5)

| Page (depuis en-cours/) | Compte | Façon | Changements |
|---|---|---|---|
| `images-module-16/F16.11-comptabilite-sous-titre-tenue-dans-piliqi.html` | J. Masson Propriétaire · SARL Troc Multimédia | à sa place (Claude) | A1, A2, A3, A4, A5, A6 |
| `images-module-16/R16.2-fiche-collaboratrice.html` | Inès B. Membre du cabinet | à sa place (cabinet) | A16, D1 |
| `images-module-16/R16.4-banque-tenue-dans-piliqi.html` | Inès B. Membre du cabinet | à sa place (cabinet) | A18 |
| `images-module-16/R16.5-ecritures-copie-au-rattachement.html` | Claire D. Propriétaire du cabinet | à sa place (cabinet) | A19, C5 |
| `images-module-17/Q17.7-arreter-les-comptes-option-a.html` | J. Masson Propriétaire · SARL Troc Multimédia | à sa place (Claude) | A1, A2, A3, A4, A5, A6 |
| `images-module-18/F18.2-R16.2-fiche-collaboratrice.html` | Inès B. Membre du cabinet | à sa place (cabinet) | A16, D1 |
| `images-module-1d/images-module-11-E11.6-comptabilite-tenue-dans-piliqi.html` | S. Haddad Propriétaire · SAS Mobile Express | page à part (1d) | A7, A8, A9, A10 |
| `images-module-1d/images-module-14-E14.4-comptabilite-lecture-seule.html` | Jean P. Expert-comptable · Cabinet Voisin | page à part (1d) | A1, A2, A3, A4, A5, A6 |
| `images-module-1d/images-module-16-E16.1-comptabilite-apres-retrait-de-la-declaration.html` | J. Masson Propriétaire · SARL Troc Multimédia | page à part (1d) | A1, A2, A3, A4, A5, A6, C1 |
| `images-module-1d/images-module-16-E16.1-comptabilite-expert-comptable-declare.html` | J. Masson Propriétaire · SARL Troc Multimédia | page à part (1d) | A1, A2, A3, A4, A5, A6 |
| `images-module-1d/images-module-16-E16.1-comptabilite-tenue-dans-piliqi.html` | J. Masson Propriétaire · SARL Troc Multimédia | page à part (1d) | A1, A2, A3, A4, A5, A6 |
| `images-module-26/F26.2-fiche-collaboratrice-troc-multimedia.html` | Inès B. Membre du cabinet | à sa place (cabinet) | A16, D1 |
| `images-module-26b/F26.22-F26.2-fiche-collaboratrice-troc-multimedia.html` | Inès B. Membre du cabinet | copie de `images-module-26/F26.2-fiche-collaboratrice-troc-multimedia.html` | ceux de sa source, par la recopie (A16, D1 y sont) |

### Lot H2 · 14 pages (à sa place (cabinet) 14)

| Page (depuis en-cours/) | Compte | Façon | Changements |
|---|---|---|---|
| `images-module-13/N13.4-comptabilite-double-authentification.html` | Paul R. Membre du cabinet | à sa place (cabinet) | A11, A12, A13, C2, C3 |
| `images-module-13/N13.4-comptabilite-remise-du-fec.html` | Paul R. Membre du cabinet | à sa place (cabinet) | A14, A15, C4, C3 |
| `images-module-13/N13.4-comptabilite-tenue-dans-piliqi.html` | Paul R. Membre du cabinet | à sa place (cabinet) | A11, A12, A13, C2, C3 |
| `images-module-13/N13.4-comptabilite-tenue-par-le-cabinet-ecritures.html` | Paul R. Membre du cabinet | à sa place (cabinet) | A14, A15, C4, C3 |
| `images-module-14/R14.1-avant-votre-lien.html` | Inès B. Membre du cabinet | à sa place (cabinet) | A22 |
| `images-module-14/R14.1-journal-clotures.html` | Claire D. Propriétaire du cabinet | à sa place (cabinet) | A20 |
| `images-module-14/R14.1-journal-ventes.html` | Paul R. Membre du cabinet | à sa place (cabinet) | A21 |
| `images-module-16/F16.16-comptabilite-tenue-dans-piliqi.html` | Paul R. Membre du cabinet | à sa place (cabinet) | A11, A12, A13, C2, C3 |
| `images-module-17/F17.12-F16.16-comptabilite-tenue-dans-piliqi.html` | Paul R. Membre du cabinet | à sa place (cabinet) | A11, A12, A13, C2 |
| `images-module-17/F17.12-N13.4-comptabilite-double-authentification.html` | Paul R. Membre du cabinet | à sa place (cabinet) | A11, A12, A13, C2 |
| `images-module-17/F17.12-N13.4-comptabilite-remise-du-fec.html` | Paul R. Membre du cabinet | à sa place (cabinet) | A14, A15, C4 |
| `images-module-17/F17.12-N13.4-comptabilite-tenue-dans-piliqi.html` | Paul R. Membre du cabinet | à sa place (cabinet) | A11, A12, A13, C2 |
| `images-module-17/F17.12-N13.4-comptabilite-tenue-par-le-cabinet-ecritures.html` | Paul R. Membre du cabinet | à sa place (cabinet) | A14, A15, C4 |
| `images-module-23/R23.1-ventes-et-achats-clotures-paiement-en-ligne.html` | Claire D. Propriétaire du cabinet | à sa place (cabinet) | A20 |

### Lot H3 · 30 pages (à sa place (cabinet) 24, copie 3, page à part (1d) 3)

| Page (depuis en-cours/) | Compte | Façon | Changements |
|---|---|---|---|
| `images-module-13/N13.4-comptabilite-tenue-par-le-cabinet-banque.html` | Inès B. Membre du cabinet | à sa place (cabinet) | A27 |
| `images-module-13/N13.4-comptabilite-tenue-par-le-cabinet-comptes.html` | Inès B. Membre du cabinet | à sa place (cabinet) | A24 |
| `images-module-13/N13.4-comptabilite-tenue-par-le-cabinet-controles.html` | Inès B. Membre du cabinet | à sa place (cabinet) | A25 |
| `images-module-16/F16.17-banque-etat-de-rapprochement.html` | Inès B. Membre du cabinet | à sa place (cabinet) | A27 |
| `images-module-16/N16.2-saisie-ecriture-desequilibree.html` | Inès B. Membre du cabinet | à sa place (cabinet) | A23 |
| `images-module-16/N16.2-saisie-ecriture-mois-fige.html` | Inès B. Membre du cabinet | à sa place (cabinet) | A23 |
| `images-module-16/N16.2-saisie-ecriture-prete.html` | Inès B. Membre du cabinet | à sa place (cabinet) | A23 |
| `images-module-16/N16.2-saisie-ecriture-sans-piece.html` | Inès B. Membre du cabinet | à sa place (cabinet) | A23 |
| `images-module-16/N16.3-lettrage-partiel.html` | Inès B. Membre du cabinet | à sa place (cabinet) | A23 |
| `images-module-16/N16.3-lettrage-total.html` | Inès B. Membre du cabinet | à sa place (cabinet) | A23 |
| `images-module-16/N16.6-fiche-ecriture-validee.html` | Inès B. Membre du cabinet | à sa place (cabinet) | A23 |
| `images-module-16/R16.2-fiche-chef-de-mission.html` | Paul R. Membre du cabinet | à sa place (cabinet) | A17, D1 |
| `images-module-16/R16.4-banque-tenue-par-mon-cabinet.html` | Inès B. Membre du cabinet | à sa place (cabinet) | A27 |
| `images-module-16/R16.5-ecritures-brouillards.html` | Paul R. Membre du cabinet | à sa place (cabinet) | A23 |
| `images-module-16/R16.6-comptes-grand-livre.html` | Inès B. Membre du cabinet | à sa place (cabinet) | A23 |
| `images-module-17/F17.7-N13.4-comptabilite-tenue-par-le-cabinet-controles.html` | Inès B. Membre du cabinet | à sa place (cabinet) | A25 |
| `images-module-17/N17.1-cloture-etape-2-rapprochements-et-lettrages.html` | Claire D. Propriétaire du cabinet | à sa place (cabinet) | A26 |
| `images-module-17/R17.2-controles-exercice-clos.html` | Paul R. Membre du cabinet | à sa place (cabinet) | A26 |
| `images-module-18/F18.2-R16.2-fiche-chef-de-mission.html` | Paul R. Membre du cabinet | à sa place (cabinet) | A17, D1 |
| `images-module-18/N18.8-saisie-ecriture-de-paie.html` | Sarah V. Membre du cabinet | à sa place (cabinet) | A23 |
| `images-module-1d/images-module-16-E16.1-comptabilite-fec-remis.html` | J. Morel Propriétaire · SAS Atelier Morel | page à part (1d) | A23 |
| `images-module-1d/images-module-16-E16.1-comptabilite-fin-du-lien.html` | J. Morel Propriétaire · SAS Atelier Morel | page à part (1d) | A23 |
| `images-module-1d/images-module-16-E16.1-comptabilite-tenue-par-mon-cabinet.html` | J. Morel Propriétaire · SAS Atelier Morel | page à part (1d) | A23 |
| `images-module-23/R23.2-banque-versement-du-prestataire-a-affecter.html` | Inès B. Membre du cabinet | à sa place (cabinet) | A27 |
| `images-module-23/R23.2-banque-versement-du-prestataire-affecte.html` | Inès B. Membre du cabinet | à sa place (cabinet) | A27 |
| `images-module-26/F26.2-fiche-chef-de-mission-atelier-morel.html` | Paul R. Membre du cabinet | à sa place (cabinet) | A17, D1 |
| `images-module-26b/F18.19-saisie-ecriture-de-paie.html` | Sarah V. Membre du cabinet | à sa place (cabinet) | A23 |
| `images-module-26b/F14.11a-F26.2-fiche-chef-de-mission-atelier-morel.html` | Paul R. Membre du cabinet | copie de `images-module-26/F26.2-fiche-chef-de-mission-atelier-morel.html` | ceux de sa source, par la recopie (A17, D1 y sont) |
| `images-module-26b/F14.11a-R23.2-banque-versement-du-prestataire-affecte.html` | Inès B. Membre du cabinet | copie de `images-module-23/R23.2-banque-versement-du-prestataire-affecte.html` | ceux de sa source, par la recopie (A27 y sont) |
| `images-module-26b/F26.22-R16.2-fiche-chef-de-mission.html` | Paul R. Membre du cabinet | copie de `images-module-16/R16.2-fiche-chef-de-mission.html` | ceux de sa source, par la recopie (A17, D1 y sont) |

### Lot H4a · 35 pages (à sa place (cabinet) 24, copie 11)

| Page (depuis en-cours/) | Compte | Façon | Changements |
|---|---|---|---|
| `images-module-03/E3.11-dossier-fiche-fiscalite-reglages-de-la-societe.html` | Claire D. Propriétaire du cabinet | à sa place (cabinet) | D10 |
| `images-module-03/E3.13-a-traiter-changement-de-reglage-fiscal.html` | Claire D. Propriétaire du cabinet | à sa place (cabinet) | D1, D2 |
| `images-module-03/E3.13-echeancier-sans-jour-de-depot.html` | Claire D. Propriétaire du cabinet | à sa place (cabinet) | D5, D1, D6, D4, D7, D8, D9, D10 |
| `images-module-03/F3.15-a-traiter-echeance-vers-le.html` | Claire D. Propriétaire du cabinet | à sa place (cabinet) | D1, D2 |
| `images-module-03/F3.15-dossier-fiche-echeance-vers-le.html` | Claire D. Propriétaire du cabinet | à sa place (cabinet) | D10 |
| `images-module-03/F3.15-echeancier-vers-le.html` | Claire D. Propriétaire du cabinet | à sa place (cabinet) | D5, D1, D6, D4, D7, D8, D9, D10 |
| `images-module-13/R13.1-accueil-proprietaire.html` | Claire D. Propriétaire du cabinet | à sa place (cabinet) | D1, D2 |
| `images-module-13/R13.2-accueil-chef-de-mission.html` | Paul R. Membre du cabinet | à sa place (cabinet) | D1, D11 |
| `images-module-15/R15.2-a-faire-du-cabinet.html` | Claire D. Propriétaire du cabinet | à sa place (cabinet) | D1, D2 |
| `images-module-16/R16.1-synthese-client-non-lie.html` | Claire D. Propriétaire du cabinet | à sa place (cabinet) | D7 |
| `images-module-16/R16.1-synthese-sans-signataire.html` | Paul R. Membre du cabinet | à sa place (cabinet) | D4 |
| `images-module-16/R16.1-synthese-societe-suspendue.html` | Claire D. Propriétaire du cabinet | à sa place (cabinet) | D4 |
| `images-module-16/R16.1-synthese-tenue-dans-piliqi.html` | Inès B. Membre du cabinet | à sa place (cabinet) | D3, D6 |
| `images-module-16/R16.1-synthese-tenue-hors-de-piliqi.html` | Paul R. Membre du cabinet | à sa place (cabinet) | D13 |
| `images-module-16/R16.1-synthese-tenue-par-mon-cabinet.html` | Paul R. Membre du cabinet | à sa place (cabinet) | D1 |
| `images-module-17/F17.20-R16.1-synthese-client-non-lie.html` | Claire D. Propriétaire du cabinet | à sa place (cabinet) | D7 |
| `images-module-18/F18.2-R13.1-accueil-proprietaire.html` | Claire D. Propriétaire du cabinet | à sa place (cabinet) | D1, D2 |
| `images-module-18/F18.2-R13.2-accueil-chef-de-mission.html` | Paul R. Membre du cabinet | à sa place (cabinet) | D1, D11 |
| `images-module-18/F18.2-R15.2-a-faire-du-cabinet.html` | Claire D. Propriétaire du cabinet | à sa place (cabinet) | D1, D2 |
| `images-module-18/F18.9-R16.1-synthese-tenue-par-mon-cabinet.html` | Paul R. Membre du cabinet | à sa place (cabinet) | D1 |
| `images-module-21/R21.1-menu-du-cabinet-donnees-personnelles.html` | Claire D. Propriétaire du cabinet | à sa place (cabinet) | D1, D2 |
| `images-module-22/R22.1-menu-du-cabinet-api-et-webhooks.html` | Claire D. Propriétaire du cabinet | à sa place (cabinet) | D1, D2 |
| `images-module-26/F26.2-dossier-fiche-echeance-maison-ferrand.html` | Claire D. Propriétaire du cabinet | à sa place (cabinet) | D10 |
| `images-module-26/F26.2-dossier-fiche-fiscalite-maison-ferrand.html` | Claire D. Propriétaire du cabinet | à sa place (cabinet) | D10 |
| `images-module-1d/images-module-13-R13.1-accueil-proprietaire.html` | Claire D. Propriétaire du cabinet | copie de `images-module-13/R13.1-accueil-proprietaire.html` | ceux de sa source, par la recopie (D1, D2 y sont) |
| `images-module-1d/images-module-15-R15.2-a-faire-du-cabinet.html` | Claire D. Propriétaire du cabinet | copie de `images-module-15/R15.2-a-faire-du-cabinet.html` | ceux de sa source, par la recopie (D1, D2 y sont) |
| `images-module-1d/images-module-18-F18.2-R13.1-accueil-proprietaire.html` | Claire D. Propriétaire du cabinet | copie de `images-module-18/F18.2-R13.1-accueil-proprietaire.html` | ceux de sa source, par la recopie (D1, D2 y sont) |
| `images-module-1d/images-module-18-F18.2-R15.2-a-faire-du-cabinet.html` | Claire D. Propriétaire du cabinet | copie de `images-module-18/F18.2-R15.2-a-faire-du-cabinet.html` | ceux de sa source, par la recopie (D1, D2 y sont) |
| `images-module-1d/images-module-21-R21.1-menu-du-cabinet-donnees-personnelles.html` | Claire D. Propriétaire du cabinet | copie de `images-module-21/R21.1-menu-du-cabinet-donnees-personnelles.html` | ceux de sa source, par la recopie (D1, D2 y sont) |
| `images-module-1d/images-module-22-R22.1-menu-du-cabinet-api-et-webhooks.html` | Claire D. Propriétaire du cabinet | copie de `images-module-22/R22.1-menu-du-cabinet-api-et-webhooks.html` | ceux de sa source, par la recopie (D1, D2 y sont) |
| `images-module-26b/F14.11a-R16.1-synthese-tenue-par-mon-cabinet.html` | Paul R. Membre du cabinet | copie de `images-module-16/R16.1-synthese-tenue-par-mon-cabinet.html` | ceux de sa source, par la recopie (D1 y sont) |
| `images-module-26b/F26.22-R13.1-accueil-proprietaire.html` | Claire D. Propriétaire du cabinet | copie de `images-module-13/R13.1-accueil-proprietaire.html` | ceux de sa source, par la recopie (D1, D2 y sont) |
| `images-module-26b/F26.22-R13.2-accueil-chef-de-mission.html` | Paul R. Membre du cabinet | copie de `images-module-13/R13.2-accueil-chef-de-mission.html` | ceux de sa source, par la recopie (D1, D11 y sont) |
| `images-module-26b/F26.22-R16.1-synthese-tenue-dans-piliqi.html` | Inès B. Membre du cabinet | copie de `images-module-16/R16.1-synthese-tenue-dans-piliqi.html` | ceux de sa source, par la recopie (D3, D6 y sont) |
| `images-module-1d/images-module-26b-F26.22-R13.1-accueil-proprietaire.html` | Claire D. Propriétaire du cabinet | copie de `images-module-26b/F26.22-R13.1-accueil-proprietaire.html` | ceux de sa source, par la recopie (D1, D2 y sont) |

### Lot H4b · 27 pages (à sa place (Claude) 17, page à part (1d) 10)

| Page (depuis en-cours/) | Compte | Façon | Changements |
|---|---|---|---|
| `images-module-15/F15.6-098-poser-une-question.html` | J. Morel Propriétaire · SAS Atelier Morel | à sa place (Claude) | D1 |
| `images-module-17/F17.20-083-impots-et-taxes.html` | J. Morel Propriétaire · SAS Atelier Morel | à sa place (Claude) | D1 |
| `images-module-17/F17.20-094-declarations.html` | J. Morel Propriétaire · SAS Atelier Morel | à sa place (Claude) | D1 |
| `images-module-17/F17.22-E15.1-088-cabinet-non-verifie.html` | J. Morel Propriétaire · SAS Atelier Morel | à sa place (Claude) | D1 |
| `images-module-17/F17.22-E15.1-088-vue-d-ensemble.html` | J. Morel Propriétaire · SAS Atelier Morel | à sa place (Claude) | D1 |
| `images-module-17/F17.22-F15.6-098-poser-une-question.html` | J. Morel Propriétaire · SAS Atelier Morel | à sa place (Claude) | D1 |
| `images-module-18/F18.14-E17.1-declarations-accord-donne-et-prelevement-prevu.html` | J. Morel Propriétaire · SAS Atelier Morel | à sa place (Claude) | D1 |
| `images-module-18/F18.14-E17.1-declarations-depot-qui-remplace-et-rectificative.html` | J. Morel Propriétaire · SAS Atelier Morel | à sa place (Claude) | D1 |
| `images-module-18/F18.14-E17.1-declarations-en-attente-de-votre-accord.html` | J. Morel Propriétaire · SAS Atelier Morel | à sa place (Claude) | D1 |
| `images-module-18/F18.14-E17.1-declarations-rejetee-par-la-dgfip.html` | J. Morel Propriétaire · SAS Atelier Morel | à sa place (Claude) | D1 |
| `images-module-18/F18.14-E17.1-declarations-teletransmise-par-le-partenaire-edi.html` | J. Morel Propriétaire · SAS Atelier Morel | à sa place (Claude) | D1 |
| `images-module-18/F18.14-F17.20-094-declarations.html` | J. Morel Propriétaire · SAS Atelier Morel | à sa place (Claude) | D1 |
| `images-module-18/F18.8-F17.20-083-impots-et-taxes.html` | J. Morel Propriétaire · SAS Atelier Morel | à sa place (Claude) | D1 |
| `images-module-18/F18.9-E15.7-075-mon-cabinet.html` | J. Morel Propriétaire · SAS Atelier Morel | à sa place (Claude) | D1 |
| `images-module-18/F18.9-F17.22-E15.1-088-cabinet-non-verifie.html` | J. Morel Propriétaire · SAS Atelier Morel | à sa place (Claude) | D1 |
| `images-module-18/F18.9-F17.22-E15.1-088-vue-d-ensemble.html` | J. Morel Propriétaire · SAS Atelier Morel | à sa place (Claude) | D1 |
| `images-module-18/F18.9-F17.22-F15.6-098-poser-une-question.html` | J. Morel Propriétaire · SAS Atelier Morel | à sa place (Claude) | D1 |
| `images-module-1d/images-module-15-E15.1-088-cabinet-non-verifie.html` | J. Morel Propriétaire · SAS Atelier Morel | page à part (1d) | D1 |
| `images-module-1d/images-module-15-E15.1-088-vue-d-ensemble.html` | J. Morel Propriétaire · SAS Atelier Morel | page à part (1d) | D1 |
| `images-module-1d/images-module-15-E15.7-075-mon-cabinet.html` | J. Morel Propriétaire · SAS Atelier Morel | page à part (1d) | D1 |
| `images-module-1d/images-module-17-E17.1-declarations-accord-donne-et-prelevement-prevu.html` | J. Morel Propriétaire · SAS Atelier Morel | page à part (1d) | D1 |
| `images-module-1d/images-module-17-E17.1-declarations-autres-echeances.html` | J. Morel Propriétaire · SAS Atelier Morel | page à part (1d) | D12 |
| `images-module-1d/images-module-17-E17.1-declarations-depot-qui-remplace-et-rectificative.html` | J. Morel Propriétaire · SAS Atelier Morel | page à part (1d) | D1 |
| `images-module-1d/images-module-17-E17.1-declarations-en-attente-de-votre-accord.html` | J. Morel Propriétaire · SAS Atelier Morel | page à part (1d) | D1 |
| `images-module-1d/images-module-17-E17.1-declarations-liasse-deposee-et-comptes-au-greffe.html` | J. Morel Propriétaire · SAS Atelier Morel | page à part (1d) | D12 |
| `images-module-1d/images-module-17-E17.1-declarations-rejetee-par-la-dgfip.html` | J. Morel Propriétaire · SAS Atelier Morel | page à part (1d) | D1 |
| `images-module-1d/images-module-17-E17.1-declarations-teletransmise-par-le-partenaire-edi.html` | J. Morel Propriétaire · SAS Atelier Morel | page à part (1d) | D1 |

### Lot H4c · 35 pages (à sa place (Claude) 17, copie 17, page à part (1d) 1)

| Page (depuis en-cours/) | Compte | Façon | Changements |
|---|---|---|---|
| `images-module-10/F10.12-impots-et-taxes-quatrieme-acompte.html` | S. Haddad Propriétaire · SAS Mobile Express | à sa place (Claude) | D9 |
| `images-module-10/F10.3-tresorerie-estimation-unique.html` | S. Haddad Propriétaire · SAS Mobile Express | à sa place (Claude) | D9 |
| `images-module-15/F15.7-088-administrateur.html` | L. Fontaine Administrateur, tous les établissements · SAS Mobile Express | à sa place (Claude) | D9 |
| `images-module-15/F15.7-098-administrateur.html` | R. Lambert Administrateur, tous les établissements · SAS Atelier Morel | à sa place (Claude) | D1 |
| `images-module-17/F17.20-083-impots-et-taxes-troc-multimedia.html` | J. Masson Propriétaire · SARL Troc Multimédia | à sa place (Claude) | D3, D6 |
| `images-module-17/F17.22-F15.7-088-administrateur.html` | L. Fontaine Administrateur, tous les établissements · SAS Mobile Express | à sa place (Claude) | D9 |
| `images-module-17/F17.22-F15.7-098-administrateur.html` | R. Lambert Administrateur, tous les établissements · SAS Atelier Morel | à sa place (Claude) | D1 |
| `images-module-17/N17.10-impots-et-taxes-depot-note.html` | J. Masson Propriétaire · SARL Troc Multimédia | à sa place (Claude) | D3, D6 |
| `images-module-17/N17.10-impots-et-taxes-expert-comptable-declare.html` | Jean P. Expert-comptable · Cabinet Voisin | à sa place (Claude) | D3, D6 |
| `images-module-17/N17.10-impots-et-taxes-noter-un-depot-proprietaire.html` | J. Masson Propriétaire · SARL Troc Multimédia | à sa place (Claude) | D3, D6 |
| `images-module-17/N17.10-noter-un-depot-fenetre-expert-comptable-declare.html` | Jean P. Expert-comptable · Cabinet Voisin | à sa place (Claude) | D3, D6 |
| `images-module-17/N17.10-noter-un-depot-fenetre-proprietaire.html` | J. Masson Propriétaire · SARL Troc Multimédia | à sa place (Claude) | D3, D6 |
| `images-module-18/F18.8-F17.20-083-impots-et-taxes-troc-multimedia.html` | J. Masson Propriétaire · SARL Troc Multimédia | à sa place (Claude) | D3, D6 |
| `images-module-18/F18.8-N17.10-impots-et-taxes-expert-comptable-declare.html` | Jean P. Expert-comptable · Cabinet Voisin | à sa place (Claude) | D3, D6 |
| `images-module-18/F18.9-F17.22-F15.7-098-administrateur.html` | R. Lambert Administrateur, tous les établissements · SAS Atelier Morel | à sa place (Claude) | D1 |
| `images-module-1d/images-module-03-E3.12-declarations-cabinet-exercice-2026.html` | N. Lebrun Propriétaire · SAS Lebrun Mobile | page à part (1d) | D3, D4 |
| `images-module-22/F21b.2-F15.7-088-administrateur-bande.html` | L. Fontaine Administrateur, tous les établissements · SAS Mobile Express | à sa place (Claude) | D9 |
| `images-module-22/F21b.2-F15.7-098-administrateur-bande.html` | R. Lambert Administrateur, tous les établissements · SAS Atelier Morel | à sa place (Claude) | D1 |
| `images-module-1c/images-module-15-F15.7-098-administrateur.html` | R. Lambert Administrateur, tous les établissements · SAS Atelier Morel | copie de `images-module-15/F15.7-098-administrateur.html` | ceux de sa source, par la recopie (D1 y sont) |
| `images-module-1c/images-module-17-F17.22-F15.7-098-administrateur.html` | R. Lambert Administrateur, tous les établissements · SAS Atelier Morel | copie de `images-module-17/F17.22-F15.7-098-administrateur.html` | ceux de sa source, par la recopie (D1 y sont) |
| `images-module-1c/images-module-18-F18.9-F17.22-F15.7-098-administrateur.html` | R. Lambert Administrateur, tous les établissements · SAS Atelier Morel | copie de `images-module-18/F18.9-F17.22-F15.7-098-administrateur.html` | ceux de sa source, par la recopie (D1 y sont) |
| `images-module-1c/images-module-22-F21b.2-F15.7-098-administrateur-bande.html` | R. Lambert Administrateur, tous les établissements · SAS Atelier Morel | copie de `images-module-22/F21b.2-F15.7-098-administrateur-bande.html` | ceux de sa source, par la recopie (D1 y sont) |
| `images-module-1d/images-module-10-F10.12-impots-et-taxes-quatrieme-acompte.html` | S. Haddad Propriétaire · SAS Mobile Express | copie de `images-module-10/F10.12-impots-et-taxes-quatrieme-acompte.html` | ceux de sa source, par la recopie (D9 y sont) |
| `images-module-1d/images-module-15-F15.7-098-administrateur.html` | R. Lambert Administrateur, tous les établissements · SAS Atelier Morel | copie de `images-module-15/F15.7-098-administrateur.html` | ceux de sa source, par la recopie (D1 y sont) |
| `images-module-1d/images-module-17-F17.20-083-impots-et-taxes-troc-multimedia.html` | J. Masson Propriétaire · SARL Troc Multimédia | copie de `images-module-17/F17.20-083-impots-et-taxes-troc-multimedia.html` | ceux de sa source, par la recopie (D3, D6 y sont) |
| `images-module-1d/images-module-17-F17.22-F15.7-098-administrateur.html` | R. Lambert Administrateur, tous les établissements · SAS Atelier Morel | copie de `images-module-17/F17.22-F15.7-098-administrateur.html` | ceux de sa source, par la recopie (D1 y sont) |
| `images-module-1d/images-module-17-N17.10-impots-et-taxes-depot-note.html` | J. Masson Propriétaire · SARL Troc Multimédia | copie de `images-module-17/N17.10-impots-et-taxes-depot-note.html` | ceux de sa source, par la recopie (D3, D6 y sont) |
| `images-module-1d/images-module-17-N17.10-impots-et-taxes-expert-comptable-declare.html` | Jean P. Expert-comptable · Cabinet Voisin | copie de `images-module-17/N17.10-impots-et-taxes-expert-comptable-declare.html` | ceux de sa source, par la recopie (D3, D6 y sont) |
| `images-module-1d/images-module-17-N17.10-impots-et-taxes-noter-un-depot-proprietaire.html` | J. Masson Propriétaire · SARL Troc Multimédia | copie de `images-module-17/N17.10-impots-et-taxes-noter-un-depot-proprietaire.html` | ceux de sa source, par la recopie (D3, D6 y sont) |
| `images-module-1d/images-module-17-N17.10-noter-un-depot-fenetre-expert-comptable-declare.html` | Jean P. Expert-comptable · Cabinet Voisin | copie de `images-module-17/N17.10-noter-un-depot-fenetre-expert-comptable-declare.html` | ceux de sa source, par la recopie (D3, D6 y sont) |
| `images-module-1d/images-module-17-N17.10-noter-un-depot-fenetre-proprietaire.html` | J. Masson Propriétaire · SARL Troc Multimédia | copie de `images-module-17/N17.10-noter-un-depot-fenetre-proprietaire.html` | ceux de sa source, par la recopie (D3, D6 y sont) |
| `images-module-1d/images-module-18-F18.8-F17.20-083-impots-et-taxes-troc-multimedia.html` | J. Masson Propriétaire · SARL Troc Multimédia | copie de `images-module-18/F18.8-F17.20-083-impots-et-taxes-troc-multimedia.html` | ceux de sa source, par la recopie (D3, D6 y sont) |
| `images-module-1d/images-module-18-F18.8-N17.10-impots-et-taxes-expert-comptable-declare.html` | Jean P. Expert-comptable · Cabinet Voisin | copie de `images-module-18/F18.8-N17.10-impots-et-taxes-expert-comptable-declare.html` | ceux de sa source, par la recopie (D3, D6 y sont) |
| `images-module-1d/images-module-18-F18.9-F17.22-F15.7-098-administrateur.html` | R. Lambert Administrateur, tous les établissements · SAS Atelier Morel | copie de `images-module-18/F18.9-F17.22-F15.7-098-administrateur.html` | ceux de sa source, par la recopie (D1 y sont) |
| `images-module-1d/images-module-22-F21b.2-F15.7-098-administrateur-bande.html` | R. Lambert Administrateur, tous les établissements · SAS Atelier Morel | copie de `images-module-22/F21b.2-F15.7-098-administrateur-bande.html` | ceux de sa source, par la recopie (D1 y sont) |

### Lot H5 · 26 pages (à sa place (cabinet) 12, à sa place (Claude) 1, copie 11, page à part (1d) 2)

| Page (depuis en-cours/) | Compte | Façon | Changements |
|---|---|---|---|
| `images-module-13/R13.4-membres-vue-membre.html` | Inès B. Membre du cabinet | à sa place (cabinet) | C7 |
| `images-module-15/N15.4-rattachement-au-cabinet.html` | J. Masson Propriétaire · SARL Troc Multimédia | à sa place (Claude) | C8 |
| `images-module-1d/images-remises-p1-p2-V2-verification-attente-diffusion-partielle.html` | N. Lebrun Propriétaire · SAS Lebrun Mobile | page à part (1d) | C6 |
| `images-module-1d/images-remises-p1-p2-V5-nouveau-courrier-diffusion-partielle.html` | N. Lebrun Propriétaire · SAS Lebrun Mobile | page à part (1d) | C6 |
| `images-module-24/R24.2-accueil-du-cabinet-espace-du-cabinet.html` | Claire D. Propriétaire du cabinet | à sa place (cabinet) | B1, D1, D2 |
| `images-module-24/R24.2-accueil-du-cabinet-menu-et-a-faire.html` | Claire D. Propriétaire du cabinet | à sa place (cabinet) | B2, D1, D2 |
| `images-module-25/R25.2-menu-du-cabinet-assistance-de-piliqi.html` | Claire D. Propriétaire du cabinet | à sa place (cabinet) | B3, B4, D1, D2 |
| `images-module-26/N26.2-maintenance-bandeau-cabinet.html` | Claire D. Propriétaire du cabinet | à sa place (cabinet) | B3, B4, D1, D2 |
| `images-module-26/N26.3-trop-de-demandes-cabinet.html` | Claire D. Propriétaire du cabinet | à sa place (cabinet) | B3, B4, D1, D2 |
| `images-module-26/N26.4-connexion-cabinet-perdue.html` | Claire D. Propriétaire du cabinet | à sa place (cabinet) | B3, B4, D1, D2 |
| `images-module-26/R26.1-menu-du-compte-du-cabinet-informations-legales.html` | Claire D. Propriétaire du cabinet | à sa place (cabinet) | B3, B4, D1, D2 |
| `images-module-26/R26.1-menu-du-compte-du-cabinet-ouvert.html` | Claire D. Propriétaire du cabinet | à sa place (cabinet) | B3, B4, D1, D2 |
| `images-module-26/R26.2-carte-de-notification-cabinet-ouverture-de-session.html` | Claire D. Propriétaire du cabinet | à sa place (cabinet) | B3, B4, D1, D2 |
| `images-module-26/R26.2-carte-de-notification-cabinet-trois-cartes.html` | Claire D. Propriétaire du cabinet | à sa place (cabinet) | B3, B4, D1, D2 |
| `images-module-26/R26.2-carte-de-notification-cabinet-une-carte.html` | Claire D. Propriétaire du cabinet | à sa place (cabinet) | B3, B4, D1, D2 |
| `images-module-1d/images-module-24-R24.2-accueil-du-cabinet-espace-du-cabinet.html` | Claire D. Propriétaire du cabinet | copie de `images-module-24/R24.2-accueil-du-cabinet-espace-du-cabinet.html` | ceux de sa source, par la recopie (D1, D2 y sont) |
| `images-module-1d/images-module-24-R24.2-accueil-du-cabinet-menu-et-a-faire.html` | Claire D. Propriétaire du cabinet | copie de `images-module-24/R24.2-accueil-du-cabinet-menu-et-a-faire.html` | ceux de sa source, par la recopie (D1, D2 y sont) |
| `images-module-1d/images-module-25-R25.2-menu-du-cabinet-assistance-de-piliqi.html` | Claire D. Propriétaire du cabinet | copie de `images-module-25/R25.2-menu-du-cabinet-assistance-de-piliqi.html` | ceux de sa source, par la recopie (D1, D2 y sont) |
| `images-module-1d/images-module-26-N26.2-maintenance-bandeau-cabinet.html` | Claire D. Propriétaire du cabinet | copie de `images-module-26/N26.2-maintenance-bandeau-cabinet.html` | ceux de sa source, par la recopie (D1, D2 y sont) |
| `images-module-1d/images-module-26-N26.3-trop-de-demandes-cabinet.html` | Claire D. Propriétaire du cabinet | copie de `images-module-26/N26.3-trop-de-demandes-cabinet.html` | ceux de sa source, par la recopie (D1, D2 y sont) |
| `images-module-1d/images-module-26-N26.4-connexion-cabinet-perdue.html` | Claire D. Propriétaire du cabinet | copie de `images-module-26/N26.4-connexion-cabinet-perdue.html` | ceux de sa source, par la recopie (D1, D2 y sont) |
| `images-module-1d/images-module-26-R26.1-menu-du-compte-du-cabinet-informations-legales.html` | Claire D. Propriétaire du cabinet | copie de `images-module-26/R26.1-menu-du-compte-du-cabinet-informations-legales.html` | ceux de sa source, par la recopie (D1, D2 y sont) |
| `images-module-1d/images-module-26-R26.1-menu-du-compte-du-cabinet-ouvert.html` | Claire D. Propriétaire du cabinet | copie de `images-module-26/R26.1-menu-du-compte-du-cabinet-ouvert.html` | ceux de sa source, par la recopie (D1, D2 y sont) |
| `images-module-1d/images-module-26-R26.2-carte-de-notification-cabinet-ouverture-de-session.html` | Claire D. Propriétaire du cabinet | copie de `images-module-26/R26.2-carte-de-notification-cabinet-ouverture-de-session.html` | ceux de sa source, par la recopie (D1, D2 y sont) |
| `images-module-1d/images-module-26-R26.2-carte-de-notification-cabinet-trois-cartes.html` | Claire D. Propriétaire du cabinet | copie de `images-module-26/R26.2-carte-de-notification-cabinet-trois-cartes.html` | ceux de sa source, par la recopie (D1, D2 y sont) |
| `images-module-1d/images-module-26-R26.2-carte-de-notification-cabinet-une-carte.html` | Claire D. Propriétaire du cabinet | copie de `images-module-26/R26.2-carte-de-notification-cabinet-une-carte.html` | ceux de sa source, par la recopie (D1, D2 y sont) |

## Copies à recopier

Chaque copie se recopie (HTML par `cp`, puis ses quatre images WebP sous ses noms, sans recapture, et `cmp` pour vérifier) une fois sa source corrigée et capturée, dans le même lot ; une copie ne se corrige jamais à la main.

| Lot | Copie | Source |
|---|---|---|
| H1 | `images-module-26b/F26.22-F26.2-fiche-collaboratrice-troc-multimedia.html` | `images-module-26/F26.2-fiche-collaboratrice-troc-multimedia.html` |
| H3 | `images-module-26b/F14.11a-F26.2-fiche-chef-de-mission-atelier-morel.html` | `images-module-26/F26.2-fiche-chef-de-mission-atelier-morel.html` |
| H3 | `images-module-26b/F14.11a-R23.2-banque-versement-du-prestataire-affecte.html` | `images-module-23/R23.2-banque-versement-du-prestataire-affecte.html` |
| H3 | `images-module-26b/F26.22-R16.2-fiche-chef-de-mission.html` | `images-module-16/R16.2-fiche-chef-de-mission.html` |
| H4a | `images-module-1d/images-module-13-R13.1-accueil-proprietaire.html` | `images-module-13/R13.1-accueil-proprietaire.html` |
| H4a | `images-module-1d/images-module-15-R15.2-a-faire-du-cabinet.html` | `images-module-15/R15.2-a-faire-du-cabinet.html` |
| H4a | `images-module-1d/images-module-18-F18.2-R13.1-accueil-proprietaire.html` | `images-module-18/F18.2-R13.1-accueil-proprietaire.html` |
| H4a | `images-module-1d/images-module-18-F18.2-R15.2-a-faire-du-cabinet.html` | `images-module-18/F18.2-R15.2-a-faire-du-cabinet.html` |
| H4a | `images-module-1d/images-module-21-R21.1-menu-du-cabinet-donnees-personnelles.html` | `images-module-21/R21.1-menu-du-cabinet-donnees-personnelles.html` |
| H4a | `images-module-1d/images-module-22-R22.1-menu-du-cabinet-api-et-webhooks.html` | `images-module-22/R22.1-menu-du-cabinet-api-et-webhooks.html` |
| H4a | `images-module-26b/F14.11a-R16.1-synthese-tenue-par-mon-cabinet.html` | `images-module-16/R16.1-synthese-tenue-par-mon-cabinet.html` |
| H4a | `images-module-26b/F26.22-R13.1-accueil-proprietaire.html` | `images-module-13/R13.1-accueil-proprietaire.html` |
| H4a | `images-module-26b/F26.22-R13.2-accueil-chef-de-mission.html` | `images-module-13/R13.2-accueil-chef-de-mission.html` |
| H4a | `images-module-26b/F26.22-R16.1-synthese-tenue-dans-piliqi.html` | `images-module-16/R16.1-synthese-tenue-dans-piliqi.html` |
| H4a | `images-module-1d/images-module-26b-F26.22-R13.1-accueil-proprietaire.html` | `images-module-26b/F26.22-R13.1-accueil-proprietaire.html` |
| H4c | `images-module-1c/images-module-15-F15.7-098-administrateur.html` | `images-module-15/F15.7-098-administrateur.html` |
| H4c | `images-module-1c/images-module-17-F17.22-F15.7-098-administrateur.html` | `images-module-17/F17.22-F15.7-098-administrateur.html` |
| H4c | `images-module-1c/images-module-18-F18.9-F17.22-F15.7-098-administrateur.html` | `images-module-18/F18.9-F17.22-F15.7-098-administrateur.html` |
| H4c | `images-module-1c/images-module-22-F21b.2-F15.7-098-administrateur-bande.html` | `images-module-22/F21b.2-F15.7-098-administrateur-bande.html` |
| H4c | `images-module-1d/images-module-10-F10.12-impots-et-taxes-quatrieme-acompte.html` | `images-module-10/F10.12-impots-et-taxes-quatrieme-acompte.html` |
| H4c | `images-module-1d/images-module-15-F15.7-098-administrateur.html` | `images-module-15/F15.7-098-administrateur.html` |
| H4c | `images-module-1d/images-module-17-F17.20-083-impots-et-taxes-troc-multimedia.html` | `images-module-17/F17.20-083-impots-et-taxes-troc-multimedia.html` |
| H4c | `images-module-1d/images-module-17-F17.22-F15.7-098-administrateur.html` | `images-module-17/F17.22-F15.7-098-administrateur.html` |
| H4c | `images-module-1d/images-module-17-N17.10-impots-et-taxes-depot-note.html` | `images-module-17/N17.10-impots-et-taxes-depot-note.html` |
| H4c | `images-module-1d/images-module-17-N17.10-impots-et-taxes-expert-comptable-declare.html` | `images-module-17/N17.10-impots-et-taxes-expert-comptable-declare.html` |
| H4c | `images-module-1d/images-module-17-N17.10-impots-et-taxes-noter-un-depot-proprietaire.html` | `images-module-17/N17.10-impots-et-taxes-noter-un-depot-proprietaire.html` |
| H4c | `images-module-1d/images-module-17-N17.10-noter-un-depot-fenetre-expert-comptable-declare.html` | `images-module-17/N17.10-noter-un-depot-fenetre-expert-comptable-declare.html` |
| H4c | `images-module-1d/images-module-17-N17.10-noter-un-depot-fenetre-proprietaire.html` | `images-module-17/N17.10-noter-un-depot-fenetre-proprietaire.html` |
| H4c | `images-module-1d/images-module-18-F18.8-F17.20-083-impots-et-taxes-troc-multimedia.html` | `images-module-18/F18.8-F17.20-083-impots-et-taxes-troc-multimedia.html` |
| H4c | `images-module-1d/images-module-18-F18.8-N17.10-impots-et-taxes-expert-comptable-declare.html` | `images-module-18/F18.8-N17.10-impots-et-taxes-expert-comptable-declare.html` |
| H4c | `images-module-1d/images-module-18-F18.9-F17.22-F15.7-098-administrateur.html` | `images-module-18/F18.9-F17.22-F15.7-098-administrateur.html` |
| H4c | `images-module-1d/images-module-22-F21b.2-F15.7-098-administrateur-bande.html` | `images-module-22/F21b.2-F15.7-098-administrateur-bande.html` |
| H5 | `images-module-1d/images-module-24-R24.2-accueil-du-cabinet-espace-du-cabinet.html` | `images-module-24/R24.2-accueil-du-cabinet-espace-du-cabinet.html` |
| H5 | `images-module-1d/images-module-24-R24.2-accueil-du-cabinet-menu-et-a-faire.html` | `images-module-24/R24.2-accueil-du-cabinet-menu-et-a-faire.html` |
| H5 | `images-module-1d/images-module-25-R25.2-menu-du-cabinet-assistance-de-piliqi.html` | `images-module-25/R25.2-menu-du-cabinet-assistance-de-piliqi.html` |
| H5 | `images-module-1d/images-module-26-N26.2-maintenance-bandeau-cabinet.html` | `images-module-26/N26.2-maintenance-bandeau-cabinet.html` |
| H5 | `images-module-1d/images-module-26-N26.3-trop-de-demandes-cabinet.html` | `images-module-26/N26.3-trop-de-demandes-cabinet.html` |
| H5 | `images-module-1d/images-module-26-N26.4-connexion-cabinet-perdue.html` | `images-module-26/N26.4-connexion-cabinet-perdue.html` |
| H5 | `images-module-1d/images-module-26-R26.1-menu-du-compte-du-cabinet-informations-legales.html` | `images-module-26/R26.1-menu-du-compte-du-cabinet-informations-legales.html` |
| H5 | `images-module-1d/images-module-26-R26.1-menu-du-compte-du-cabinet-ouvert.html` | `images-module-26/R26.1-menu-du-compte-du-cabinet-ouvert.html` |
| H5 | `images-module-1d/images-module-26-R26.2-carte-de-notification-cabinet-ouverture-de-session.html` | `images-module-26/R26.2-carte-de-notification-cabinet-ouverture-de-session.html` |
| H5 | `images-module-1d/images-module-26-R26.2-carte-de-notification-cabinet-trois-cartes.html` | `images-module-26/R26.2-carte-de-notification-cabinet-trois-cartes.html` |
| H5 | `images-module-1d/images-module-26-R26.2-carte-de-notification-cabinet-une-carte.html` | `images-module-26/R26.2-carte-de-notification-cabinet-une-carte.html` |
