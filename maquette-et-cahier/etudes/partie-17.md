# Étude de complétude · partie 17 : production comptable du cabinet, seconde partie (déclarations, révision, clôture, livrables, honoraires)

Faite le 13/12/2026 sur la maquette de la branche `claude/sauvegarde-maquette-cahier` (commit d27a2e2a, lue sans rien modifier ; le commit f507786e qui le précède a passé à « (d) à moderniser » les 25 écrans de l'espace du cabinet de la liste des 86, dont 068, comme le recommandaient C14.5, C15.3 et C16.5), et sur les règles du dépôt au commit f3d7815c (« Partie 16 : règles de la production comptable du cabinet », écrit à 15 h 02 pendant l'étude : il crée `production-comptable-du-cabinet.md`, partie « production comptable » de `cabinets.md` mise à part pour la taille, et écrit les lignes de la partie 16 dans `comptabilite.md`, `cabinets.md`, `isolation-cabinets.md`, `isolation-et-lectures.md`, `developpement.md` et huit autres fichiers de règles, et sa ligne au tableau de `CLAUDE.md` ; il suit 22c90a87, qui ne change que `cabinets.md` : information du président du conseil régional avant toute rétention des travaux, décret n° 2012-432, art. 168). Les numéros de ligne et les tailles des règles sont ceux du commit f3d7815c ; les citations écrites avant lui ont été renumérotées. La branche de la maquette a reçu pendant l'étude les commits 756de337 à bd0d11ff (partie 14 recapturée ; `cahier/1`, EF-M02-10 ; `cahier/2`, tables de la comptabilité d'un dossier et en-tête de sa partie 13 ; `cahier/4`, R240 à R248 ; `cahier/5`, L37 et L53 ; images de la partie 15) : aucun ne touche les écrans de la partie 17, les fiches des tables de sa production ni L60 à L69 ; l'en-tête de la partie 13 du `cahier/2` dit désormais que chaque table du dossier vise son dossier et qu'une ligne désignée dans un écran a son uuid, ce que les fiches des tables de la production ne portent pas encore (F17.23).

Lu pour l'étude :

- les écrans de la partie (`PARTIES-ET-ECRANS.md`) :
  - liste des 229, espace du cabinet, tous « (d) à moderniser » : onglet « TVA » 118, 130, 150, 164, 178, 192 (point discuté D20) ; « Contrôles » 119, 131, 139, 152, 166, 180, 193 ; « Mission » 121, 133, 140, 154, 168, 182, 195 (point D21) ; « Déclaration 2035 » 138 ; « Échéancier » 217 ;
  - liste des 229, espace de la société, « (c) maquette unique, gardé tel quel » : 094 « Déclarations » (point D12) et 097 « Mission et honoraires » (point D13) de « Mon cabinet » ;
  - liste des 86 : 046 et 049, jumeaux de 094 et 097 (mêmes adresses), et 068, jumeau de 217, déjà « (d) » ;
  - aucun autre écran n'est rangé en partie 17 : « Conseil et IS » (120…), « Juridique » (096, 223 à 229) sont en partie 18, « À traiter » (216) en partie 15, « Veille et mises à jour » (220) en partie 3 ;
- les images vues : `cabinet/118-atelier-morel-tva.webp`, `cabinet/119-atelier-morel-controles.webp`, `cabinet/121-atelier-morel-mission.webp`, `cabinet/138-dr-a-k-declaration-2035.webp`, `cabinet/217-echeancier.webp`, `societe/094-declarations.webp`, `societe/097-mission-et-honoraires.webp`, `societe/083-impots-et-taxes.webp` (partie 10, pour la parité), et, dans `en-cours/`, les pages N13.4 « Tenue par mon cabinet · contrôles » (152 déjà modernisé) et « Remise du FEC » de `images-module-13/`, et la page N14.4 « Ventes dans l'Union et e-reporting · cabinet » de `images-module-14/`. Les autres images de la partie (130, 150, 164, 178, 192 ; 131, 139, 166, 180, 193 ; 133, 140, 154, 168, 182, 195) ne sont pas ouvertes : elles se jugent sur leurs jumelles (même fonction, autres données) et sur leur code. 046, 049 et 068 de la liste des 86 n'ont pas d'image propre (les fichiers `046-…`, `049-…` et `068-…` de `modeles/ecrans/` sont ceux de la liste des 229) : elles se jugent sur 094, 097 et 217 ;
- le code, lu par fonction :
  - `maquette/demo/app-cab2.js` : `tTva` (l. 150 à 214), `tCtrl` (l. 215 à 221), `tBnc` (l. 366), `tMission` (l. 382 à 420, `signState`, `A.signcab`), `tEch` (l. 422) ;
  - `app-cab.js` : `cabEch` (l. 128), `cabTeam` (matrice des droits `RK`, dont « Télétransmission » et « Signature »), `cabParams` ;
  - `app-soc.js` : `mcDecl` (l. 354), `mcJur`, `mcMission` (l. 417), `teamHtml` ; `app-fin2.js` : `tvaClient`, `mcDecl` (l. 470 à 500, celle qui s'exécute), `A.tvaok` ;
  - `controls()` (`app-fin.js`, l. 273) et `controlsBase` (`app-core.js`, l. 402) ne sont pas lus : les contrôles se jugent sur 119 et sur N13.4 ;
- `cahier/1` : § 12 à 21 (M08 à M17) ; `cahier/2` : `partie-13-production-comptable-du-cabinet.md` et les tables `echeances_dossier`, `declarations_fiscales`, `lettres_mission`, `honoraires_dossier`, `temps_passes`, `documents_remis`, `cycles_revision`, `revisions_cycle`, `controles_revision`, `visas_revision`, `points_en_suspens`, `clotures_exercice_dossier`, `exercices_dossier`, `credits_de_tva`, `remboursements_credit_tva`, `factures` ; `cahier/4` : S11, S15, S16, R20, R37, R99, R100, R102, R171, R173, R180 à R185, EQ1, EQ3, EQ5, EQ8 à EQ10, EQ12, R203, R220 à R224 ; `cahier/5` : § 3.9, L60 à L70 ; le plan à 26 modules de la branche `claude/sauvegarde-modules-etapes` (module 17, copie de travail `etude-p17/plan-26.md`, l. 3021 à 3112) ;
- les règles, lues en entier : `CLAUDE.md`, `declaration-de-tva.md`, `comptabilite.md`, `cabinets.md`, `equipe-du-cabinet.md`, `isolation-cabinets.md`, `tva-exigible-et-regimes.md`, `production-comptable-du-cabinet.md` ; par recherche ciblée : `charges-et-tva.md` (crédit, remboursement, l. 85 à 106), `isolation-et-lectures.md` (l. 22, 40 et 89), `comptes-et-equipe.md` (gestes réservés, l. 87 ; attestations), `tableau-de-bord.md` (l. 42 à 45), `developpement.md` (l. 55 à 64 et 74 à 79), `outillage.md` (services extérieurs, l. 28 ; CIBS, l. 73), `facture-electronique.md` (l. 43 et 49), `documents-de-vente.md`, `echanges-cabinet-client.md`, `emails-audit-fichiers.md`, `caisse-et-clotures.md`, `paiements-et-avoirs.md`, `connexion-et-securite.md`, `ecrans.md`, `nouveau-piliqi.md`, `organisation-du-travail.md` ;
- les études des parties 3 (E3.10, E3.12, E3.13, F3.15, M13), 10 (N10.1, N10.2, E10.3, E10.5, Q10.3, M10.36), 11 (N11.8 à N11.12, D6, D7, D9, Q11.4), 13 (N13.4, Q13.1, Q13.3, D2 à D4), 14 (tableau de parité, l. 88 et 89 ; N14.4 ; E14.2), 15 et 16 (D1 à D6, Q16.1 à Q16.7, F16.2, F16.4, F16.10, F16.17, F16.21, C16.5, C16.7, IL16.1, LR16.1 à LR16.10), citées sans les refaire.

Cinq décisions de l'éditeur s'appliquent à toute l'étude :

- 10/12/2026, confirmée le 13/12/2026 : les écrans de l'espace du cabinet se modernisent, au style des écrans nouveaux (`ecrans.md`), avec toutes leurs fonctionnalités et ce qui leur manque. Ici : les 20 onglets des sept dossiers, 138 et 217 (068).
- 13/12/2026 : les écrans de l'espace de la société venus avec la maquette unique se gardent tels quels (ici 094 et 097, et leurs jumeaux 046 et 049) et ne se complètent que de ce qu'une règle exige, à leur aspect, sans rien en retirer ni en changer.
- 12/12/2026, écrite dans `cabinets.md`, l. 15 : le cabinet lié et l'expert-comptable déclaré ont les mêmes droits sur la société ; seule leur place change. Le cabinet lié travaille depuis l'espace de son cabinet, dans le dossier de son client ; l'expert-comptable déclaré travaille dans l'espace de la société, où il voit et fait ce que le cabinet lié voit et fait dans le sien, de la même façon. Le tableau 2.1 vérifie chaque geste de production de la partie.
- 13/12/2026 : l'éditeur n'est jamais obligé de répondre ; l'option a de chaque question s'applique sans réponse. Une recommandation ne remplace jamais une décision de l'éditeur déjà écrite : une question qui la touche reste ouverte, et l'étude le dit (Q17.7).
- 13/12/2026 : sur la page de revue, tout écran qui touche un écran existant se montre « Tel qu'il est » à côté de « Ce que je vais faire » ; chaque entrée de la section 6 donne le chemin de son image dans `modeles/ecrans/` et la liste précise de ce qui change.

Repères utilisés dans tout le texte :

- M17.1 à M17.64 : manques ;
- D1 à D6 : décisions de droit de cette étude, à numéroter dans `cahier/4` par le coordinateur ; « cahier/4 · R99 » : une entrée existante ; « Q16.1 de l'étude de la partie 16 » : un repère d'une autre étude ;
- Q17.1 à Q17.9 : questions pour l'éditeur ;
- R17.1 à R17.5 : écrans existants de l'espace du cabinet, modernisés ; E17.1 et E17.2 : écrans existants de l'espace de la société, gardés et complétés ; N17.1 à N17.10 : écrans nouveaux ; F17.1 à F17.25 : défauts ;
- IL17.1 à IL17.7 : lignes d'isolation ; LR17.1 à LR17.14 : lignes de règle ;
- C17.1 à C17.9 : contradictions ;
- [S1] à [S12] : sources (section 8) ; PC17.n et CG17.n : lignes pour les pages légales (section 9).

« Société » désigne l'entreprise inscrite à PILIQI, « établissement » chacun de ses SIRET ; « client », la société qu'un cabinet suit ; « dossier », sa fiche de travail dans le cabinet. « Comptable » désigne, comme dans `charges-et-tva.md`, le cabinet lié ou l'expert-comptable déclaré. « Tenue » désigne le choix que fait le propriétaire pour chaque exercice (`comptabilite.md`, l. 14 à 17) : « Tenue dans PILIQI », « Tenue par mon cabinet », « Tenue hors de PILIQI par mon expert-comptable ». Comme l'a établi l'étude 16, il n'y a qu'une comptabilité en « Tenue dans PILIQI », celle de la société, que le cabinet lié tient depuis le dossier ; en « Tenue par mon cabinet » et pour un dossier non lié, la comptabilité est celle du dossier, production du cabinet.

### Ce que couvrent M08 à M17

Définitions de `cahier/1` (§ 12 à 21), reprises par le plan à 26 modules (module 17) et par `cahier/5` (§ 3.9, L60 à L69). M18 (vue miroir et fin de liaison, L70) est celle de la partie 15 ; M19 à M25, de la partie 18.

| Mission | Ce qu'elle fait (`cahier/1`, phrase d'ouverture citée) | Exigences | Lot (`cahier/5`) | Écrans de la maquette | Code |
|---|---|---|---|---|---|
| M08 · TVA et déclarations courantes | « Chaque déclaration se calcule depuis les comptes, garde le lien entre chaque case et ses comptes, génère son écriture et part par EDI avec suivi des accusés. » | EF-M08-01 à 21 (EF-M08-07 télétransmission et télérèglement par un partenaire EDI, compte de prélèvement ; EF-M08-08 acomptes 2571 et solde 2572 d'IS), RG-M08-01 à 04 (RG-M08-02 rectificative), E-M08-01 à 03 | L60 | « TVA » des dossiers, 094, 217 | `tTva`, `mcDecl`, `cabEch` |
| M09 · Immobilisations et amortissements | « Le fichier des immobilisations calcule les plans d'amortissement, génère les dotations et les sorties, et remplit les tableaux 2054, 2055 et 2033-C de la liasse. » | EF-M09-01 à 12, RG-M09-01 à 04, E-M09-01 à 03 | L61 | aucun écran propre (N11.8 pour la société) | `immoBox` (dans « Pièces ») |
| M10 · Travaux d'inventaire et extournes | « L'assistant d'inventaire propose les écritures de fin d'exercice, les fait valider une à une et génère seul les extournes du premier jour de l'exercice suivant, pour qu'aucune ne soit oubliée. » | EF-M10-01 à 09, RG-M10-01 à 03 | L62 | aucun (N11.9 pour la société) | — |
| M11 · Révision et supervision | « La révision s'organise par cycles, avec une feuille maîtresse par cycle. Un cycle n'est terminé que lorsque chaque solde significatif est justifié et visé. » | EF-M11-01 à 13, RG-M11-01 à 03, E-M11-01 à 04 | L63 | « Contrôles » des dossiers | `tCtrl`, `controls()` |
| M12 · Clôture, à-nouveaux, affectation du résultat | « La clôture définitive est irréversible : elle n'est possible qu'après une liste de contrôles bloquants, et elle génère seule le résultat et les à-nouveaux. » | EF-M12-01 à 08 (EF-M12-02 contrôles bloquants, EF-M12-05 à-nouveaux provisoires), RG-M12-01 à 04 | L64 | aucun (N11.10 pour la société) | — |
| M13 · FEC | « Piliqi génère pour tout exercice un FEC conforme à l'article A47 A-1 du LPF, le contrôle avant remise et sait importer le FEC d'un autre logiciel. » | EF-M13-01 à 07, RG-M13-01 et 02 | L65 | « Remise du FEC » de N13.4 | — |
| M14 · Liasse fiscale, déclarations annuelles et EDI-TDFC | « La liasse se remplit depuis la balance grâce à une table de correspondance livrée pour chaque millésime, se contrôle, puis part en EDI-TDFC. » | EF-M14-01 à 10 (EF-M14-06 télétransmission EDI-TDFC par un partenaire ; EF-M14-07 délai), RG-M14-01 et 02 | L66 | 138 (2035) ; « Conseil et IS » en partie 18 | `tBnc` |
| M15 · Plaquette, états financiers et attestation | « La plaquette se génère depuis les données de la clôture, aux modèles du PCG en vigueur et à la présentation du cabinet ; l'expert-comptable signe l'attestation électroniquement. » | EF-M15-01 à 09 (EF-M15-04 NP 2300 et 2400 ; EF-M15-07 publication avec accusé de lecture), RG-M15-01 à 03 (RG-M15-02 attestation après le visa), E-M15-01 et 02 | L67 | aucun | — |
| M16 · Approbation et dépôt au greffe | « Piliqi prépare les actes annuels simples et surveille les délais : assemblée dans les 6 mois de la clôture, puis dépôt au greffe dans le mois (papier) ou les deux mois (en ligne) qui suivent. » | EF-M16-01 à 05 (EF-M16-05 « transmission directe si une interface est disponible »), RG-M16-01 et 02 | L68 | « Juridique » (partie 18), 097 (« Qui fait quoi ») | `mcJur` |
| M17 · Gestion interne du cabinet | « La gestion interne suit, pour chaque dossier et sur tout le portefeuille, la lettre de mission, l'avancement de la production, les échéances, le temps passé et les honoraires. » | EF-M17-01 à 09 (EF-M17-05 dont « prélèvement SEPA »), RG-M17-01 (dossier en rouge sans lettre signée) et 02 (alerte au chef de mission), E-M17-01 à 03 | L69 | « Mission » des dossiers, 097, 217 | `tMission`, `mcMission`, `cabEch` |

Le plan à 26 modules range les mêmes missions au module 17, avec les lots LP-41 (fiche client depuis la lettre de mission), LP-49, LP-66 à LP-68, l'assistant de clôture en six étapes (AM-7), l'échéancier lu dans `echeances_dossier` de tous les dossiers où le membre a un rôle, et « Honoraires à facturer » (TA 7.1). Il renvoie encore à `charges-et-tva.md` pour le circuit de la CA3, aujourd'hui dans `declaration-de-tva.md`.

## 1. En bref

- **Qui dépose la CA3, qui paie la TVA : les règles tranchent le dépôt, rien ne dit le paiement.**
  - Le cabinet lié prépare la CA3 dans le dossier, le chef de mission la valide et l'envoie au client, le propriétaire donne l'accord avec la double authentification, le chef de mission la télétransmet par le partenaire EDI de PILIQI au titre du mandat du signataire, après la signature de la lettre de mission des deux côtés ; à l'accusé, la CA3 se copie dans la société (`declaration-de-tva.md`, l. 27 à 37 ; `equipe-du-cabinet.md`, l. 30 et 31 ; `isolation-cabinets.md`, l. 63).
  - L'expert-comptable déclaré, comme le propriétaire, note la CA3 qu'il a déposée hors de PILIQI (l. 38 à 40) : même ligne de la société, copiée ou notée.
  - Manquent : la CA3 rejetée et la rectificative (D1) et le paiement de la TVA due, que 118 dit « Prélevé sur le compte de la société à l'échéance » sans compte ni règle : un télérèglement ne se dissocie pas de sa télédéclaration (CGI, art. 1695 quater ; cahier des charges EDI-TVA de la DGFiP) ; D2 le joint à la CA3, sur un compte que la société a déclaré dans son espace professionnel et que le propriétaire choisit dans son accord.
- **Parité entre le cabinet lié et l'expert-comptable déclaré : tenue pour les déclarations et la comptabilité de la société, avec deux trous.** La CA3, le crédit, la clôture, les comptes annuels, la liasse et le FEC se font sur les mêmes lignes de la société (tableau 2.1). Les différences voulues sont écrites : seul le cabinet lié télétransmet et demande l'accord ; la révision par cycles et ses visas, l'attestation, la lettre de mission, le temps passé et les honoraires sont la production du cabinet (`cabinets.md`, l. 38 ; `comptabilite.md`, l. 71). Manquent à l'expert-comptable déclaré : les échéances (« Impôts et taxes » n'est pas dans ses pages, `cabinets.md`, l. 98 : Q17.2) et les contrôles de la comptabilité de la société (Q17.3, N17.9).
- **64 manques** : droit 13, besoins des professionnels 11, écrans et états 20, isolation 9, vitesse 6, lot du code 5.
- **Six décisions de droit (section 4)** :
  - D1 : une CA3 rejetée se reprend et se renvoie pour accord ; jusqu'à la date limite de substitution, un nouveau dépôt remplace le précédent ; ensuite, la correction est une rectificative complète de la même période, liée à la première, avec un nouvel accord ;
  - D2 : la TVA due se paie par le télérèglement joint à la CA3 télétransmise, sur un à trois comptes que la société a déclarés dans son espace professionnel, choisis par le propriétaire dans son accord ; PILIQI ne déplace aucun fonds et le cabinet ne paie rien ;
  - D3 : les échéances d'un dossier se lisent dans une table datée par millésime, date légale et date du calendrier fiscal publié, « à confirmer » jusqu'à sa publication, jamais un montant que PILIQI estimerait ;
  - D4 : la lettre de mission porte ce que l'art. 151 du décret n° 2012-432 exige, se signe par le signataire puis par le propriétaire du client, chacun avec la double authentification, et se fige ; sans elle, rien ne se télétransmet ni ne s'atteste ;
  - D5 : la facture d'honoraires est une facture ordinaire de l'établissement de facturation, dans sa série, avec la mention du tableau de l'Ordre ; « Honoraires à facturer » la prépare, un membre autorisé à vendre l'émet ;
  - D6 : les livrables de fin d'exercice (comptes annuels, attestation, liasse) se remettent au client et s'y copient ; l'attestation ne se signe qu'après l'arrêté et le visa de niveau 3 ; PILIQI ne dépose ni la liasse ni les comptes au greffe : le cabinet note le dépôt qu'il a fait.
  Et huit compléments d'entrées existantes de `cahier/4` (R20, R37, R99, R100, R102, R185, EQ10, S11).
- **Neuf questions (section 5)**, l'option a recommandée : Q17.1 ce que le client lit du temps passé ; Q17.2 les échéances de l'expert-comptable déclaré ; Q17.3 les contrôles de la comptabilité de la société ; Q17.4 la liasse et la 2035 hors de PILIQI ; Q17.5 qui signe la lettre de mission pour le client ; Q17.6 comment les honoraires se facturent ; Q17.7 l'arrêté des comptes ; Q17.8 la CA3 d'un dossier non lié ; Q17.9 la CA3 quand le lien n'ouvre pas toute la TVA. Q17.7 touche une décision de l'éditeur (`cahier/4` · R99, R173) : elle reste ouverte.
- **Écrans** : 5 entrées R17 pour 22 écrans du cabinet (152 déjà modernisé par N13.4, prolongé ici ; 068 avec 217), 2 entrées E17 pour 094 et 097 (et 046, 049), 10 écrans nouveaux N17 (dont N17.9 et N17.10 pour l'expert-comptable déclaré), 25 défauts F17, 9 contradictions C17.
- **Vitesse** : l'échéancier, les déclarations à préparer, les contrôles en anomalie et les honoraires impayés n'ont pas d'index au `cahier/2` ; « PILIQI relance ces contrôles à chaque nouvelle écriture » (119, N13.4) relit les écritures sans fin ; 217 montre sept mois d'un coup alors que `developpement.md`, l. 61, borne les échéances à vingt jours ; `honoraires_a_facturer` et `ca3_societe` manquent au `cahier/2`.
- **Isolation** : sept écritures ou lectures hors de la société courante n'ont pas leur ligne : l'accord du propriétaire sur une CA3, sa signature de la lettre de mission, la copie d'un livrable remis, les échéances remises à « Mon cabinet » et à « Impôts et taxes », le temps passé de la vue miroir, le compte de télérèglement, les factures d'honoraires lues dans l'onglet « Mission » (IL17.1 à IL17.7).
- **Taille des règles** (mesurée au commit f3d7815c, avant et après les lignes de la section 6) : `declaration-de-tva.md` 14 896 puis 16 955 caractères ; `production-comptable-du-cabinet.md` 5 045 puis 7 052 (honoraires, échéances, livrables) ; `equipe-du-cabinet.md` 15 705 puis 16 474 ; `comptabilite.md` 29 023 puis 29 849 ; `isolation-cabinets.md` 18 257 puis 20 898 ; `developpement.md` 21 461 puis 22 452 ; `tableau-de-bord.md` 16 558 puis 17 116 ; `cabinets.md` 37 340 puis 37 457 (LR17.11, quelques mots) ; `isolation-et-lectures.md` 36 810 puis 36 999 (LR17.13, une fin de phrase). Tous restent sous 40 000 : aucun partage.

## 2. Ce qui est complet

### 2.1 Qui fait quoi, et où : le cabinet lié et l'expert-comptable déclaré, geste par geste

Les droits sur la société sont les mêmes (`cabinets.md`, l. 15). Dans le cabinet, les rôles du dossier partagent ces droits entre les membres (`equipe-du-cabinet.md`, l. 26 à 39) ; l'expert-comptable déclaré n'a pas de rôles. « Mêmes données » veut dire les mêmes lignes des mêmes tables de la société.

| Geste | Cabinet lié (espace du cabinet, dossier du client) | Expert-comptable déclaré (espace de la société) | Mêmes données, même façon ? |
|---|---|---|---|
| Préparer la CA3 | onglet « TVA » du dossier (R17.1) : collaborateur comptable ou chef de mission ; le chef de mission la valide et l'envoie au client | ne la prépare pas dans PILIQI : la page « TVA » de la société lui montre l'estimation et le crédit (`declaration-de-tva.md`, l. 24 et 27) | Différence voulue (l. 27 ; étude 14, l. 88 et 89 du tableau de parité) |
| Obtenir l'accord de la société | le propriétaire du client l'accorde ou pose une question, avec la double authentification (l. 34) | sans objet : il déclare lui-même, hors de PILIQI | Différence voulue |
| Déposer la CA3 | télétransmise par le partenaire EDI de PILIQI au titre du mandat du signataire ; copiée dans la société à l'accusé (l. 28 à 30) | « Noter une CA3 » (N10.1), avec la double authentification (l. 38 et 39) | Oui : la même ligne de la société, copiée ou notée, ancre la chaîne du crédit (l. 40) |
| Corriger une CA3 déposée | rien n'est écrit | nouvelle note de la même période, avec un motif, la dernière valant (l. 39) | **Non, côté cabinet** : D1 |
| Payer la TVA due | « Prélevé sur le compte de la société » (118), sans règle | hors de PILIQI | **Non, côté cabinet** : D2 ; ensuite, différence voulue |
| Crédit de TVA, remboursement | lignes 26 et 27 de la CA3 ; décision notée sur le remboursement (`charges-et-tva.md`, l. 85 à 106) | les mêmes, notés | Oui |
| Échéances de la société | « Échéancier » (217) et dossier ; remises à « Impôts et taxes » de la société (`comptabilite.md`, l. 97) | aucune page : « Impôts et taxes » n'est pas dans ses pages (`cabinets.md`, l. 98) | **Non** : Q17.2 |
| Immobilisations, travaux d'inventaire (M09, M10) | comptabilité de la société depuis le dossier (N13.4) ou du dossier | comptabilité de la société (N11.8, N11.9) | Oui, en « Tenue dans PILIQI » |
| Contrôler la comptabilité | onglet « Contrôles » (R17.2) | aucune page | **Non** : Q17.3, N17.9 |
| Réviser par cycles, viser | onglet « Contrôles », visas de niveau 1 à 3 selon le rôle (`equipe-du-cabinet.md`, l. 28, 34, 35) | sans objet : la révision est la production du cabinet (`cabinets.md`, l. 38) | Différence voulue |
| Clôturer l'exercice | signataire, double authentification (N17.1, depuis le dossier) | chacun de ses comptes, même code (N11.10) | Oui (`comptabilite.md`, l. 18 à 20) ; D2 et D3 de l'étude 16 |
| Arrêter les comptes annuels | qui tient la comptabilité (`comptabilite.md`, l. 70) | idem | Oui ; Q17.7, ouverte |
| Produire et remettre le FEC | chef de mission ou signataire, code de double authentification (N13.4) | chacun de ses comptes, même code | Oui (`comptabilite.md`, l. 60 à 65) |
| Préparer la liasse | comptabilité de la société (N11.11) ; du dossier sinon (N17.2) | N11.11 | Oui, en « Tenue dans PILIQI » |
| Déposer la liasse, la 2035 | hors de PILIQI, dépôt noté (Q17.4 a, N17.2) | hors de PILIQI, dépôt noté (N17.10) | Oui avec Q17.4 a ; aujourd'hui rien n'est noté d'un côté ni de l'autre |
| Remettre un livrable | « Remettre au client » : copié dans la société (`cabinets.md`, l. 38 ; N17.3) | les comptes annuels sont déjà dans la société, sans bloc de signature ni attestation (`comptabilite.md`, l. 71) | Différence voulue (`cabinets.md`, l. 102 : jamais présenté comme inscrit) |
| Signer une lettre de mission | signataire (N17.6) puis propriétaire du client (N17.7) | hors de PILIQI | Différence voulue : PILIQI ne vérifie pas sa qualité (`cabinets.md`, l. 102) |
| Noter un temps | chaque membre, le sien (N17.4) | sans objet | Différence voulue : production du cabinet |
| Facturer des honoraires | établissement de facturation du dossier (N17.5 ; `equipe-du-cabinet.md`, l. 55) | dans son propre outil | Différence voulue ; la facture arrive chez le client par sa plateforme agréée dans les deux cas (`cabinets.md`, l. 53) |
| Lire ses honoraires, côté client | 097 « Mission et honoraires » (E17.2), factures reçues du cabinet lié | factures reçues de son fournisseur | Oui : facture reçue, charge « à valider » (`facture-electronique.md`, l. 49) |

### 2.2 Ce qui est décidé et dessiné

- Le circuit de la CA3 préparée par le cabinet lié, l'accord du propriétaire, la télétransmission par le partenaire EDI au titre du mandat du signataire, la lettre de mission signée exigée, aucun identifiant de l'espace professionnel, la copie à l'accusé : `declaration-de-tva.md`, l. 27 à 37 ; `equipe-du-cabinet.md`, l. 30 et 31 ; `isolation-cabinets.md`, l. 63 ; `cahier/4` · R20, R181, R185, EQ8.
- La CA3 notée par une société sans cabinet lié et par l'expert-comptable déclaré : l. 38 à 40 ; N10.1 de l'étude 10. L'échéance « vers le JJ », jamais un jour fixe : l. 32 ; R37. Le retard de dépôt : l. 33 ; `tableau-de-bord.md`, l. 43. La société suspendue ou résiliée : l. 41.
- Le crédit de TVA, son report, son remboursement et la décision notée : `charges-et-tva.md`, l. 85 à 106 ; ce que le cabinet en lit : `isolation-cabinets.md`, l. 21.
- La fin du régime simplifié, la dernière CA12 et le message de quatre dates d'un exercice ouvert en 2026 : `tva-exigible-et-regimes.md`, l. 85 à 94 ; `cahier/4` · S15. Le rythme de la CA3 : l. 76 à 83 ; S16. Le régime simplifié agricole : l. 66.
- La clôture, l'arrêté, les comptes annuels sans signature dans l'espace de la société, le rappel du dépôt au greffe, la liasse préparée et jamais transmise : `comptabilite.md`, l. 67 à 74 ; R99, R100, R171. Ce que montre « Impôts et taxes » : l. 97.
- Les rôles du dossier pour la CA3, la révision, la clôture, la publication des livrables, la signature, la vigilance, l'établissement de facturation, l'information du prédécesseur (art. 163), la fin du lien et ce que chacun garde : `equipe-du-cabinet.md`, l. 26 à 60 ; `cabinets.md`, l. 87 à 91 ; R182, EQ1, EQ3, EQ10, EQ12.
- Les honoraires facturés dans l'établissement du cabinet comme toute facture, la fiche client depuis la lettre de mission, la facture reçue par la plateforme agréée du client, aucun accès lié au paiement : `cabinets.md`, l. 49 à 53 et 90 ; `facture-electronique.md`, l. 49 ; `isolation-cabinets.md`, l. 37.
- La vue miroir de la production, déclarations, révision, clôture, temps passé et livrables compris : `isolation-cabinets.md`, l. 48 ; ce que le cabinet lit pour préparer la CA3 : l. 21 et 26.
- Le temps passé et ses totaux : `developpement.md`, l. 59 ; les listes et les échéances bornées : l. 61 ; les soldes des comptes de la société et d'un dossier : l. 74 à 79.
- Les blocs « TVA sur la marge », « Ventes dans l'Union » et « E-reporting du mois » de l'onglet « TVA » : N14.4 de l'étude 14, que R17.1 reprend sans les refaire. La remise du FEC : N13.4. Les contrôles de 152 : N13.4.

## 3. Ce qui manque

Chaque manque dit où il se règle : décision de droit (D), question (Q), écran (R, E, N), défaut (F), ligne de règle (LR), d'isolation (IL) ou de base.

### 3.1 Droit

- **M17.1 · CA3 rejetée.** `declaration-de-tva.md`, l. 41, dit seulement qu'« une transmission rejetée ne compt[e] pas comme une CA3 déposée ». Ni l'état de la CA3, ni ce qui se refait, ni l'accord à redonner, ni ce que voit le client ne sont écrits : D1.
- **M17.2 · CA3 rectificative.** Aucune règle. Une déclaration est rectificative « dès lors qu'une déclaration a déjà été déposée pour la période » (BOI-TVA-DECLA-20-20-20-10, § 230) ; en EDI, avant la date limite de substitution, un nouveau dépôt remplace le précédent ; après, il est rectificatif et complet (cahier des charges EDI-TVA, vol. II) : D1. `cahier/1`, RG-M08-02, la prévoit ; `declarations_fiscales` n'a ni l'état ni le lien vers la déclaration corrigée (M17.52).
- **M17.3 · Paiement de la TVA due.** 118 dit « Prélevé sur le compte de la société à l'échéance » ; `cahier/1`, EF-M08-07, prévoit un « compte de prélèvement » ; aucune règle ne dit qui paie, sur quel compte, avec quel accord. La TVA se paie par télérèglement (CGI, art. 1695 quater), qui ne se dissocie jamais de sa télédéclaration : D2.
- **M17.4 · Échéances des déclarations.** Seule la CA3 a sa règle (« vers le JJ », l. 32) ; la liasse (2065, 2031, 2033, 2035), le relevé de solde de l'IS, les acomptes, la dernière CA12, l'approbation et le dépôt des comptes n'ont ni date, ni source, ni état : D3.
- **M17.5 · Contenu de la lettre de mission.** Les règles disent qui la signe, la vigilance préalable, la case de l'art. 163 et les clauses de l'art. 28 du RGPD (`equipe-du-cabinet.md`, l. 27, 29, 56, 59), pas ce qu'elle doit contenir (décret n° 2012-432, art. 151 : mission, droits et obligations, renvoi aux règles professionnelles, mandat et son étendue, durée), ni ses versions, ni son effet sur la production : D4.
- **M17.6 · Signature du client.** Aucune règle ne dit qui signe la lettre de mission pour le client, ni comment ; 097 offre « Lire et signer » : D4, Q17.5.
- **M17.7 · Mentions de la facture d'honoraires.** Le titre d'expert-comptable se suit de la mention du tableau de sa circonscription (ordonnance n° 45-2138, art. 18) ; les règles ne le disent pour aucun document du cabinet : D5.
- **M17.8 · Numérotation des factures d'honoraires.** La facture est une facture de l'établissement (`cabinets.md`, l. 49) ; 121 et 097 la numérotent par dossier (« CE-2027-11-0427 ») : D5, F17.12.
- **M17.9 · Attestation et livrables de fin d'exercice.** `cahier/1`, RG-M15-02 : l'attestation ne se signe qu'après le visa ; les règles ne disent ni l'ordre (arrêté, visa de niveau 3, signature), ni ce qui se remet, ni sa copie dans la société au-delà de `cabinets.md`, l. 38 : D6.
- **M17.10 · Approbation et dépôt des comptes.** `comptabilite.md`, l. 72, rappelle le dépôt au propriétaire ; rien ne dit ce que fait le cabinet qui dépose pour son client hors de PILIQI (C. com., L. 232-21 à L. 232-23), ni comment le rappel s'arrête : D6.
- **M17.11 · Liasse et 2035 déposées par le cabinet.** `comptabilite.md`, l. 74 : PILIQI ne transmet jamais la liasse ; le dossier n'a aucun moyen de noter le dépôt que le cabinet a fait, et `cahier/1`, EF-M14-06, et `cahier/5`, L66, prévoient encore l'EDI-TDFC : Q17.4, C17.2.
- **M17.12 · Arrêté des comptes.** C. com., L. 232-1, I : « le conseil d'administration, le directoire ou les gérants dressent l'inventaire, les comptes annuels » ; `comptabilite.md`, l. 70 : « par qui tient la comptabilité » : Q17.7 (ouverte), C17.3, `cahier/4` · R99.
- **M17.13 · Conservation.** Dix ans pour les dossiers et les livrables (`equipe-du-cabinet.md`, l. 60) ; le LPF, L. 102 B, lu dans l'édition du 27/11/2026, dit encore six ans, que `cahier/4` · R102 règle par la loi n° 2026-534 : complément de R102.

### 3.2 Besoins des professionnels

- **M17.14 · Expert-comptable signataire.** Il lui faut une seule page qui dise, pour un exercice, ce qui reste avant de clôturer et de signer : contrôles bloquants, cycles visés au niveau 2, visa de niveau 3, comptes arrêtés, FEC produit : N17.1, R17.2.
- **M17.15 · Collaborateur comptable.** Il prépare la CA3 sans la valider ni l'envoyer (`equipe-du-cabinet.md`, l. 35) ; 118 lui offre le même bouton qu'au chef de mission et ne dit pas ce qu'attend la période (charges à valider, pièces « Question ») : R17.1, F17.5.
- **M17.16 · Chef de mission.** Il lui faut, sur ses dossiers, la liste des déclarations à préparer, en attente d'accord, rejetées et des échéances passées sans dépôt : R17.5.
- **M17.17 · Expert-comptable déclaré.** Ses pages (`cabinets.md`, l. 98) n'ont ni échéances ni contrôles de la comptabilité qu'il tient, ni moyen de noter la liasse qu'il a déposée : Q17.2, Q17.3, N17.9, N17.10.
- **M17.18 · Chef d'entreprise client.** Il lui faut comprendre ce qu'il accepte (les lignes de la CA3 expliquées existent sur sa page « TVA »), choisir le compte qui paie (D2), signer sa lettre de mission (N17.7), lire ses échéances (094), recevoir ses livrables et ses factures d'honoraires (097) : E17.1, E17.2.
- **M17.19 · Saisir son temps.** Chacun saisit son temps passé (`equipe-du-cabinet.md`, l. 39) ; aucun écran ne le permet, 121 ne montre que des totaux : N17.4.
- **M17.20 · Honoraires à facturer.** Prévu par le plan (TA 7.1) et `cahier/5`, L69, sans écran : N17.5, Q17.6.
- **M17.21 · Budget dépassé.** `cahier/1`, RG-M17-02 : alerte au chef de mission quand le temps dépasse le budget ; aucun écran ni aucune règle : R17.4, LR17.10.
- **M17.22 · Dossier non lié.** Le Dr A. K. (0388) n'est pas sur PILIQI ; sa 2035 se prépare dans la comptabilité du dossier, que 138 cache derrière l'invitation : R17.3, F17.14. La CA3 d'un dossier non lié : Q17.8.
- **M17.23 · Lettre d'un client qui n'est pas sur PILIQI.** Elle se signe hors de PILIQI ; le dossier garde son PDF signé : D4.
- **M17.24 · Livrables en « Tenue par mon cabinet ».** Les comptes annuels et la liasse du dossier deviennent ceux de la société à la remise, comme le FEC (`comptabilite.md`, l. 16) ; `documents_remis` n'a ni `comptes_annuels` ni `fec` parmi ses natures : D6, C17.5.

### 3.3 Écrans et états

Les états que demande la consigne, écran par écran.

- **M17.25 · Échéance passée.** 217 et 094 ne montrent pas une échéance passée sans dépôt enregistré ; l'« À faire » de la société le dit pour la CA3 (`tableau-de-bord.md`, l. 43) : R17.5, E17.1, D3 (« Échéance passée : aucun dépôt n'est enregistré dans PILIQI. »).
- **M17.26 · Déclaration à préparer.** 118 montre « État À préparer » ; il manque le nombre des CA3 à préparer de l'équipe (R17.5) et, sur l'accueil du cabinet, l'entrée de l'« À faire » (partie 15, R15.2).
- **M17.27 · En attente de l'accord du client.** Les six étapes de 118 le montrent ; il manque la date de l'envoi, la relance et, côté client, l'entrée de l'« À faire » du propriétaire (l. 36), que 094 ne montre pas : R17.1, E17.1.
- **M17.28 · Déposée.** « Télétransmise par [partenaire EDI] au titre du mandat de [nom], [qualité] » (l. 29) et l'accusé ne se lisent ni sur 118 ni sur 094 : R17.1, E17.1.
- **M17.29 · Rejetée.** Aucun écran : R17.1 (motif de la DGFiP, « Reprendre la déclaration »), E17.1, D1.
- **M17.30 · Rectificative.** Aucun écran : R17.1, D1.
- **M17.31 · Crédit de TVA.** Dessiné sur 118 (bandeau et bloc du crédit) et décidé (`charges-et-tva.md`, l. 85 à 106) ; il manque la ligne 26 (remboursement demandé) et la décision notée dans le tableau des déclarations de l'année : R17.1.
- **M17.32 · Régime simplifié et annuel.** La dernière CA12 de 2026 (au plus tard le 04/05/2027), la dernière CA12E d'un exercice ouvert en 2026, le message de quatre dates et la CA12A du régime simplifié agricole (`tva-exigible-et-regimes.md`, l. 66 et 85 à 94) ne sont dessinés ni dans l'onglet « TVA » ni dans 217 : R17.1, R17.5 ; 094 : E3.12 de l'étude 3.
- **M17.33 · Exercice à clôturer.** « L'exercice s'est terminé le JJ/MM/AAAA : sa clôture est à faire. » (`tableau-de-bord.md`, l. 44) n'est sur aucun écran de la partie ; l'assistant de clôture du dossier n'existe pas : N17.1, R17.2.
- **M17.34 · Contrôle en anomalie.** Dessiné (119, N13.4) ; il manque ce qu'une anomalie bloque (la clôture, pour les contrôles bloquants) et la date du calcul : R17.2.
- **M17.35 · Livrable remis.** Aucun écran du cabinet ne remet un livrable ; 097 et 094 ne montrent ni ce qui a été remis ni quand : N17.3, E17.1.
- **M17.36 · Lettre de mission non signée.** 121 montre « Le client · en attente » pour 2028 ; il manque le dossier sans lettre signée (RG-M17-01) et ses effets : télétransmission refusée (l. 30), attestation refusée (D4) : R17.4, R17.1.
- **M17.37 · Honoraires impayés.** 121 et 097 ne montrent que des factures « Payée » ; il manque le restant dû et le retard, et la relance qui se fait dans l'établissement du cabinet (`cabinets.md`, l. 90) : R17.4, E17.2.
- **M17.38 · Lien suspendu ou terminé.** Société suspendue ou résiliée : plus aucune CA3 ne se prépare, ne se télétransmet ni ne se note (l. 41) ; lien terminé : le cabinet garde ses travaux en lecture, le client ses livrables remis et ses CA3 déposées (`cabinets.md`, l. 88 ; `equipe-du-cabinet.md`, l. 58). Aucun onglet de la partie ne le dessine : bandeau commun (section 6).
- **M17.39 · Déclaration de l'expert-comptable retirée.** Ses CA3 notées et ses comptes arrêtés restent à la société ; ses pages se ferment. Aucun écran de la partie ne le montre : E17.1 (« CA3 notée par [nom], expert-comptable déclaré jusqu'au JJ/MM/AAAA »).
- **M17.40 · Membre sans rôle dans le dossier.** « Page introuvable. » (`equipe-du-cabinet.md`, l. 41), dessiné par N13.2 ; 217 (`cabEch`) filtre par prénom (« sarah » ne voit que le social, « marc » que le juridique) au lieu des rôles : R17.5, F17.24.
- **M17.41 · Rôle qui ne permet pas le geste.** Préparer, valider et envoyer, télétransmettre, viser à chaque niveau, clôturer, signer, saisir le temps, lire les honoraires : chacun selon les rôles (l. 26 à 39), avec « Votre rôle dans ce dossier ne permet pas de [geste]. » : R17.1, R17.2, R17.4. Un dossier sans chef de mission (« un au plus », `equipe-du-cabinet.md`, l. 34) n'a personne qui valide, envoie ou télétransmette la CA3 : aucune règle ne dit qui le fait alors ; R17.1 le montre (« Ce dossier n'a pas de chef de mission : la CA3 se prépare, mais ne se valide ni ne s'envoie. »), et le point reste à trancher avant le lot L60.
- **M17.42 · Dossier sans signataire.** Ni CA3 envoyée ou télétransmise, ni visa, ni clôture, ni remise, ni signature (l. 32) ; aucun onglet de la partie ne le montre : bandeau commun.
- **M17.43 · Lien qui n'ouvre pas toute la TVA de la société.** Le cabinet ne voit alors que la TVA des établissements et charges qu'il voit (`declaration-de-tva.md`, l. 23) ; les règles ne disent pas si la CA3 se prépare encore : Q17.9.
- **M17.44 · Dossier non lié, client « Tenue hors de PILIQI ».** La 2035 (138) et la CA3 d'un dossier non lié n'ont pas d'état propre : R17.3, Q17.8 ; Q16.1 de l'étude 16 pour la comptabilité.

### 3.4 Isolation

- **M17.45 · Accord du propriétaire sur une CA3.** Le propriétaire du client donne son accord ou pose une question sur une CA3 du dossier, donnée du cabinet ; `isolation-cabinets.md`, l. 52, limite ses écritures dans le cabinet à ses messages, réponses et dépôts (« il n'y lit et n'y écrit rien d'autre du cabinet ») ; l. 48 ne lui ouvre que la lecture des « déclarations en préparation et leur accord ». Ligne IL17.1.
- **M17.46 · Signature de la lettre de mission par le client.** Même cas : IL17.2.
- **M17.47 · Livrable remis.** `cabinets.md`, l. 38, le copie dans la société ; aucune ligne de « Liens » ne permet cette écriture depuis le contexte du cabinet, ni la lecture par le cabinet de la date où le client l'a ouvert : IL17.3 (comme IL16.1 pour le FEC).
- **M17.48 · Échéances remises.** `comptabilite.md`, l. 97 : « Impôts et taxes » montre les échéances « remises par le cabinet lié » ; 094 lit les échéances du dossier : aucune ligne ne permet ni l'une ni l'autre : IL17.4.
- **M17.49 · Temps passé dans la vue miroir.** `isolation-cabinets.md`, l. 48, montre « temps passé » au client ; `equipe-du-cabinet.md`, l. 39, n'en ouvre la lecture qu'au signataire et au chef de mission dans le cabinet ; 121 dit que « le client ne voit pas le temps passé » : Q17.1, IL17.5, C17.1.
- **M17.50 · Compte de télérèglement.** Donnée de la société (D2), lue par la tâche du partenaire EDI au moment de la télétransmission, montrée au cabinet par ses quatre derniers chiffres (comme `isolation-et-lectures.md`, l. 89, pour la banque) : IL17.6.
- **M17.51 · Factures d'honoraires dans l'onglet « Mission ».** Elles sont des documents de l'établissement de facturation, qu'il n'ouvre « à aucun membre, à ce seul titre » (`equipe-du-cabinet.md`, l. 55) ; l'onglet les lit pour le signataire et le chef de mission (l. 39) : IL17.7.
- **M17.52 · uuid.** `declarations_fiscales`, `echeances_dossier`, `lettres_mission`, `documents_remis`, `temps_passes`, `honoraires_dossier`, `revisions_cycle`, `controles_revision`, `visas_revision`, `points_en_suspens`, `clotures_exercice_dossier` n'ont pas d'uuid, alors que chacune se désigne dans un écran ou une adresse (`isolation-et-lectures.md`, l. 22) : base, à écrire au `cahier/2`.
- **M17.53 · Un dossier, ses lignes.** Ces tables visent leurs voisines par (societe_id, x) : comme M16.44, clés (societe_id, dossier_id, x) vers une unicité (societe_id, dossier_id, id), contrôlées par `app:verifier-isolation` ; `isolation-et-lectures.md`, l. 40, écrite au commit f3d7815c, ne nomme que les tables de la comptabilité d'un dossier : LR17.13 l'étend à celles de sa production, LR17.9 en donne les index.

### 3.5 Vitesse

Chaque compteur, la table ou l'index qu'il lit ; en gras, ce qui manque au `cahier/2`.

| Compteur ou liste | Table ou index |
|---|---|
| Échéancier du cabinet (217), échéances d'un dossier | **index partiel de `echeances_dossier` (societe_id, due_le) où statut = 'a_faire'**, et (societe_id, dossier_id, due_le) ; vingt jours par page, comme `developpement.md`, l. 61, le borne |
| Déclarations à préparer, en attente d'accord, rejetées | **index partiel de `declarations_fiscales` (societe_id, statut, due_le) où statut dans ('en_preparation', 'a_accorder', 'question', 'rejetee')** |
| Déclarations de l'année d'un dossier | **index (societe_id, dossier_id, nature, periode_debut)** de `declarations_fiscales`, douze lignes au plus |
| Contrôles en anomalie | **`controles_revision` avec la date du calcul et l'exercice, index partiel (societe_id, dossier_id, exercice_id) où resultat dans ('anomalie', 'a_surveiller')** ; calculés à la demande et au figement d'un mois, sur les soldes (`soldes_comptes_jour` ou `soldes_comptes_dossier_jour`, `developpement.md`, l. 75 et 76), jamais à chaque écriture |
| Cycles à viser | index de `revisions_cycle` (societe_id, dossier_id, exercice_id, statut) |
| Temps passé, budget | `totaux_temps_jour` (`developpement.md`, l. 59), **avec la mission dans sa clé (LR17.14)** ; le budget dans la lettre de mission |
| Honoraires impayés d'un dossier | `totaux_a_encaisser` (`developpement.md`), par facture, filtré par le client du dossier : **index de `factures` (etablissement_id, client_id, date)**, absent du `cahier/2` |
| Honoraires à facturer | **table `honoraires_a_facturer`**, absente du `cahier/2` (`cahier/5`, L69, la dit « reportée dans `cahier/2` (3.2) ») ; index partiel des lignes « à émettre » |
| CA3 copiée dans la société | **table `ca3_societe`** (plan à 26 modules ; M10.36 de l'étude 10), absente du `cahier/2` |

- **M17.54 · Échéancier.** Index partiel des seules échéances à faire ; une page lit vingt jours de ses dossiers (`developpement.md`, l. 61), jamais toutes les échéances (F17.21).
- **M17.55 · Files des déclarations.** Index partiel des déclarations qui attendent un geste.
- **M17.56 · Contrôles.** « PILIQI relance ces contrôles à chaque nouvelle écriture » (119, N13.4) relit les soldes à chaque écriture de chaque dossier ; les contrôles se calculent quand on ouvre l'onglet après un changement de période, au figement d'un mois et par « Relancer les contrôles », sur les soldes, et se gardent avec leur date (F17.7).
- **M17.57 · Temps.** `totaux_temps_jour` n'a pas la mission (`developpement.md`, l. 59) et ne se lit que dans l'espace du cabinet : LR17.14 y ajoute la mission et ouvre son total par mission et par mois à « Mon cabinet » (Q17.1 a) ; le temps d'un exercice additionne ses jours.
- **M17.58 · Honoraires impayés.** Index de `factures` par client du dossier ; le restant dû se lit dans `totaux_a_encaisser`.
- **M17.59 · Tables absentes.** `honoraires_a_facturer` et `ca3_societe` à écrire au `cahier/2` (C17.9).

### 3.6 Pour le lot du code

- **M17.60 · `cahier/5`, L60 et L66.** L60 attend « le choix de l'éditeur : partenaire EDI » : R185 l'a tranché (option recommandée du 13/12/2026) ; L66 attend un « partenaire EDI-TDFC », que `comptabilite.md`, l. 74, et R171 écartent (C17.2, Q17.4).
- **M17.61 · Une seule CA3 de la société.** La copie à l'accusé (cabinet lié) et la note (propriétaire, expert-comptable déclaré) écrivent la même table (`ca3_societe`), avec leur origine ; L60 et le lot de N10.1 l'écrivent une fois et la testent des deux côtés, rectificative comprise (D1).
- **M17.62 · Signature.** L67 et L69 attendent « le choix de l'éditeur : signature électronique eIDAS (S116) » ; sans ce service, la signature est celle de EQ10 (nom, qualité, n° d'inscription, double authentification, empreinte), que les lots codent ; un service accepté plus tard s'y ajoute (`outillage.md`, l. 28).
- **M17.63 · Révision.** L63 attend l'écran de la revue analytique et de la supervision (E-M11-03, E-M11-04) : R17.2 les dessine dans « Contrôles ».
- **M17.64 · Recettes.** R09, R21 et R24 existent ; il manque : une CA3 rejetée puis reprise et une rectificative après la date limite de substitution (D1) ; une CA3 à payer avec deux comptes (D2) ; les dates 2027 et 2028 de la liasse (04/05/2027 et 19/05/2027 ; 03/05/2028 et 18/05/2028 : D3) ; une facture d'honoraires dans la série de l'établissement (D5) ; la parité, la même CA3 copiée ou notée.

## 4. Décisions de droit

Six décisions, là où aucune règle ne tranche, puis les compléments d'entrées existantes. Chaque texte est prêt à copier dans `cahier/4` ; les numéros définitifs sont ceux que le coordinateur leur donne. Les textes de loi sont lus le 13/12/2026 : le code général des impôts dans l'édition de codes.droit.org du 21/11/2026, le code de commerce dans celle du 01/12/2026, le livre des procédures fiscales dans celle du 27/11/2026, l'ordonnance n° 45-2138 dans sa version du 10/01/2022 (fichier de l'étude 14) et le décret n° 2012-432 dans le code de déontologie du Conseil national de l'Ordre, édition de janvier 2024 (fichier de l'étude 15) ; Légifrance refuse la lecture automatique (réponse 403).

Trois points de la consigne ne demandent pas de décision nouvelle :

- qui dépose la CA3 et comment (cabinet lié, mandat du signataire, partenaire EDI, accord du propriétaire, lettre de mission signée, aucun identifiant) : `declaration-de-tva.md`, l. 27 à 37, et `cahier/4` · R20, R181, R185, EQ8 le règlent ; D1 et D2 n'en traitent que ce qui manque ;
- la clôture, l'arrêté, les comptes annuels et la liasse préparés dans PILIQI : `comptabilite.md`, l. 67 à 74 (R99, R100, R171) ; seul l'arrêté par les dirigeants reste à l'éditeur (Q17.7) ;
- la fin du régime simplifié et le rythme de la CA3 : `tva-exigible-et-regimes.md`, l. 76 à 94 (S15, S16).

### Texte de D1

```markdown
## D1 · CA3 rejetée et CA3 rectificative

**Question.** Que devient une CA3 que le cabinet lié a télétransmise et que la DGFiP rejette, et comment se corrige une CA3 déjà déposée ?

**Décision de Claude.**
- Rejet : le compte rendu du partenaire EDI ou de la DGFiP revient avec son motif ; la CA3 devient « Rejetée », le motif lu dans le dossier et sur la page « TVA » de la société ; elle ne compte pas comme déposée et ne se copie pas dans la société. L'accord donné tombe ; le chef de mission « Reprend la déclaration », qui redevient « Préparée », se corrige si le motif le demande et se renvoie pour accord ; l'« À faire » du propriétaire et celui de l'équipe le disent. Après l'échéance, le nouveau dépôt est hors délai, ce que la page dit, sans jamais calculer de majoration ni d'intérêt.
- Jusqu'à la date limite de substitution (troisième jour avant la date limite de dépôt), un nouveau dépôt de la même période remplace le précédent, télérèglement compris : il suit le même circuit (préparée, envoyée, accord, télétransmise) et la page dit « Remplace le dépôt du JJ/MM ». Le dépôt remplacé reste dans l'historique, marqué « Remplacé ».
- Après cette date, la correction d'une CA3 déposée est une déclaration rectificative de la même période, complète (toutes les lignes de la période, pas seulement l'écart), liée à la déclaration qu'elle corrige, préparée, validée, envoyée pour accord et télétransmise comme toute CA3 ; elle se marque « Rectificative de la CA3 du JJ/MM ». Une rectificative qui baisse le montant dû n'annule pas un paiement déjà fait : le trop-versé se rembourse par le service des impôts, ce que la page dit.
- Un montant en retard d'une période déclarée continue d'aller sur la CA3 en cours (`tva-exigible-et-regimes.md`, « Retard ») ; quand la TVA ainsi régularisée sur une même période dépasse 4 000 € de droits, la page le dit et propose la rectificative de cette période.
- À l'accusé d'une CA3 de remplacement ou d'une rectificative, la copie de la société pour cette période devient celle-ci ; la précédente reste lisible, marquée « Remplacée » ; la chaîne du crédit repart de la ligne 27 de la dernière acceptée.
- Une CA3 notée se corrige comme aujourd'hui, par une nouvelle note de la même période avec un motif (`declaration-de-tva.md`, « CA3 notée »).

**Pourquoi**

- « Une déclaration est dite rectificative dès lors qu'une déclaration a déjà été déposée pour la période concernée » ; elle est « expressément présentée comme une déclaration rectificative » (BOI-TVA-DECLA-20-20-20-10, § 230 et 250).
- La régularisation sur une déclaration ultérieure n'est admise que lorsque « le montant de TVA rectifié au titre de cet exercice est inférieur ou égal à 4 000 € en droits » (§ 240 et 245) ; au-delà, la rectificative de la période.
- En EDI, la date limite de substitution est « la troisième journée précédant la date limite de dépôt » ; avant elle, « seul le dernier est retenu, tous les précédents étant réputés n'avoir jamais été transmis » ; après elle, le dépôt est rectificatif et « doit donc comporter toutes les informations relatives à la période » (cahier des charges EDI-TVA, vol. II, § 2.1.3.5 « Les dépôts initiaux » et 2.1.3.6 « Les dépôts ultérieurs »).
- La télédéclaration se fait jusqu'à la date limite de l'art. 287 du CGI ; au-delà, elle est prise en compte avec la mention « Dépôt hors délai » (BOI, § 160) ; PILIQI ne calcule jamais de pénalité (`declaration-de-tva.md`, l. 33).

**Ce que PILIQI fait**

1. `declarations_fiscales` reçoit les états « rejetee », « remplacee » et « rectificative », le motif du rejet, et la déclaration corrigée ou remplacée (clé au même dossier) ; la base refuse une rectificative sans déclaration acceptée de la même période.
2. Le compte rendu du partenaire EDI, rejet ou accusé, est un fichier reçu (antivirus, empreinte, dix ans), joint à la déclaration.
3. La page de la CA3 du dossier montre les états, le motif, « Reprendre la déclaration » (chef de mission) et l'historique des dépôts de la période ; la page « TVA » de la société, les mêmes, en lecture, et l'accord à redonner.
4. La copie dans la société (`ca3_societe`) garde chaque version, la dernière acceptée valant ; aucune n'est jamais effacée.
5. Chaque geste porte son jeton de demande répétée et s'inscrit au journal d'audit de la société et au journal du dossier.
6. Règles : `declaration-de-tva.md` (« Déclaration de TVA (CA3) »), ligne LR17.1, dont la dernière phrase complète « Retard » de `tva-exigible-et-regimes.md`, l. 24, sans le changer (C17.8).

**Sources**

- BOFiP, BOI-TVA-DECLA-20-20-20-10 (publié le 03/06/2015), § 160, 200, 230, 240, 245, 250, lu en résumé le 13/12/2026 (citations courtes ; la page ne répondait plus à une seconde lecture le même jour).
- DGFiP, cahier des charges EDI-TVA, volume II « EDI-TVA et paiement », version 1.0-2021 (juin 2021), PDF lu en entier le 13/12/2026 : § 2.1.3.5 (« Les dépôts initiaux » : « Reconnaissance du droit à l'erreur », date limite de substitution), § 2.1.3.6 (« Les dépôts ultérieurs »).
- CGI, édition de codes.droit.org du 21/11/2026, lu le 13/12/2026 : art. 287 (texte d'avant le 01/01/2027) et art. 1649 quater B quater, III.

**Questions au professionnel**

- Le seuil de 4 000 € de droits du § 245 vaut-il pour toute omission d'une CA3 mensuelle, ou seulement pour les régularisations qu'il vise ?
- Après un rejet, faut-il un nouvel accord du client quand la déclaration reprise ne change aucun montant ?

**État.** Décision prise le 13/12/2026 (étude de complétude de la partie 17). Règles à compléter (`declaration-de-tva.md`). Maquette : R17.1, E17.1. Réponse d'un professionnel : en attente.
```

### Texte de D2

```markdown
## D2 · Le paiement de la TVA due : le télérèglement joint à la CA3

**Question.** Quand le cabinet lié télétransmet une CA3 qui porte de la TVA à payer, qui paie, sur quel compte, et que fait PILIQI ?

**Décision de Claude.**
- La TVA due se paie par le télérèglement joint à la CA3 télétransmise, jamais à part : la télédéclaration et son paiement partent ensemble, par le partenaire EDI de PILIQI, au titre du mandat du signataire.
- Le compte débité est un compte de la société, qu'elle a déclaré dans son espace professionnel sur impots.gouv.fr et pour lequel elle a signé auprès de sa banque le mandat de prélèvement SEPA interentreprises de la DGFiP : PILIQI ne le vérifie pas et le dit.
- La société enregistre ces comptes (au plus trois) dans ses réglages fiscaux : titulaire, IBAN et BIC, par le propriétaire seul, avec la double authentification ; ils se lisent masqués, les quatre derniers chiffres seulement, par qui voit la TVA de la société, et par le cabinet lié. Ils ne sont pas un réglage fiscal commun : les lectures et la note au dossier que ces réglages ouvrent au cabinet lié et à l'expert-comptable déclaré (`isolation-cabinets.md`, l. 20 et 64 ; `cabinets.md`, l. 98) ne les portent jamais ; un changement se dit dans le dossier « Comptes de paiement des impôts modifiés », avec les quatre derniers chiffres.
- Le propriétaire choisit, dans la fenêtre de son accord, le compte et le montant de chaque télérèglement (un à trois, dont la somme est au plus la TVA due ; un paiement partiel est permis et la page dit le reste à payer par lui) ; sans compte enregistré, l'accord dit « Enregistrez d'abord le compte qui paiera la TVA. » et ne se donne pas.
- La DGFiP prélève à l'échéance, jamais avant ; PILIQI ne déplace aucun fonds, ne reçoit aucun code d'accès bancaire, et le cabinet ne paie aucune dette de son client. Le prélèvement apparaît dans la banque de la société comme toute opération importée.
- Une CA3 notée (sans cabinet lié, ou par l'expert-comptable déclaré) se paie hors de PILIQI : la note dit seulement le montant dû.

**Pourquoi**

- « Les redevables acquittent la taxe sur la valeur ajoutée […] par télérèglement » (CGI, art. 1695 quater) ; les déclarations de TVA se souscrivent par voie électronique (art. 1649 quater B quater, III).
- « Le paiement par télérèglement ne peut pas être dissocié de la télédéclaration » ; « un télérèglement n'étant possible qu'associé à une télédéclaration » ; il se fait par prélèvement SEPA interentreprises « à partir de un à trois comptes financiers, dont [le redevable] doit assurer la provision », comptes déclarés dans l'espace professionnel ; « Le compte bancaire du redevable n'est donc jamais débité avant la date d'échéance » ; le paiement peut être partiel (cahier des charges EDI-TVA, vol. II, introduction, § 2.1.1.2.2, 2.1.4.1, notas 1 à 4, et 2.1.4.2.2).
- « Tout télérèglement en EDI doit être associé à la télédéclaration correspondante » (BOI-TVA-DECLA-20-20-20-10, § 200).
- Le professionnel ne paie les dettes de son client que sur un mandat spécial, par virement, avec des codes d'accès aux comptes en ligne du client (ordonnance n° 45-2138, art. 22 ; décret n° 2012-432, art. 151-3) ; PILIQI n'en reçoit jamais (`declaration-de-tva.md`, l. 30). Ici, le débiteur est la société, par son propre mandat SEPA : le cabinet transmet la déclaration et l'ordre qui l'accompagne.

**Ce que PILIQI fait**

1. Réglages fiscaux de la société : « Comptes de paiement des impôts » (un à trois), à part des réglages fiscaux communs, propriétaire seul, double authentification, jeton de demande répétée, journal d'audit ; IBAN contrôlé (clé), gardé chiffré.
2. Fenêtre de l'accord sur la CA3 : le montant dû, le ou les comptes masqués, le montant de chacun, et la phrase « La DGFiP prélèvera [montant] sur le compte •••• [4 chiffres] à l'échéance, par le mandat de prélèvement que votre société a signé avec sa banque. »
3. La tâche du partenaire EDI lit l'IBAN au moment de la télétransmission, depuis le contexte de la société (ligne d'isolation IL17.6) ; le dossier ne le garde jamais.
4. Ligne 32 de la page de la CA3 : « Payée par télérèglement à l'échéance : •••• [4 chiffres] » ; partiel : « dont [montant] à payer par la société ».
5. Règles : `declaration-de-tva.md`, ligne LR17.2 ; `isolation-cabinets.md`, IL17.6.

**Sources**

- CGI, édition de codes.droit.org du 21/11/2026, lu le 13/12/2026 : art. 1649 quater B quater, III ; art. 1695 quater (rédaction de la loi n° 2011-1978).
- DGFiP, cahier des charges EDI-TVA, vol. II, version 1.0-2021, lu le 13/12/2026 : introduction, § 2.1.1.2.2, 2.1.4.1 (notas 1 à 4), 2.1.4.2.2 (comptes déclarés et mandat SEPA dans l'espace professionnel), 2.1.4.2.3.3 (annulation, « exclut tout droit à remboursement »).
- BOFiP, BOI-TVA-DECLA-20-20-20-10, § 200, lu en résumé le 13/12/2026.
- Ordonnance n° 45-2138, art. 22 (version du 10/01/2022), et décret n° 2012-432, art. 151-3 (code de déontologie, édition de janvier 2024), lus le 13/12/2026.

**Questions au professionnel**

- La transmission du télérèglement joint à la CA3 relève-t-elle du mandat implicite de l'art. 22 de l'ordonnance, ou faut-il le mandat spécial de l'art. 151-3 dans la lettre de mission ?
- Le cahier des charges de 2021 est-il encore celui que suivent les partenaires EDI en 2027, après le passage au CIBS ?

**État.** Décision prise le 13/12/2026 (étude de complétude de la partie 17). Règles à compléter (`declaration-de-tva.md`, `isolation-cabinets.md`). Maquette : R17.1, N17.8. Réponse d'un professionnel : en attente.
```

### Texte de D3

```markdown
## D3 · Les échéances des déclarations d'un dossier et de la société

**Question.** Comment PILIQI connaît-il et montre-t-il les dates des déclarations qu'un cabinet dépose pour son client (liasse, 2031, 2035, impôt sur les sociétés, dernière CA12, approbation et dépôt des comptes) ?

**Décision de Claude.**
- Une table du calendrier fiscal, datée par millésime, donne pour chaque déclaration sa règle légale, sa date pour un exercice clos au 31 décembre, la date du calendrier fiscal publié quand il l'est, et sa source avec sa date de lecture ; elle se relit chaque année (« Veille et mises à jour »). Tant que le calendrier de l'année n'est pas publié, l'échéance dit « date légale : JJ/MM/AAAA, à confirmer au calendrier fiscal [année] ».
- Dates : déclaration de résultat de l'impôt sur les sociétés et sa liasse dans les trois mois de la clôture, ou le deuxième jour ouvré qui suit le 1er mai pour une clôture au 31 décembre, plus le délai que l'administration accorde aux téléprocédures (quinze jours calendaires dans le calendrier de mai 2027) ; déclarations 2031 et 2035, le deuxième jour ouvré qui suit le 1er avril, prorogé chaque année par l'administration, jamais au-delà du 1er juillet : la date retenue est celle du calendrier publié ; acomptes d'impôt sur les sociétés les 15 mars, 15 juin, 15 septembre et 15 décembre ; relevé de solde le 15 du quatrième mois qui suit la clôture, le 15 mai pour une clôture au 31 décembre ; dernière CA12 de 2026 au plus tard le 04/05/2027, dernière CA12E dans les trois mois de la clôture ; approbation des comptes dans les six mois de la clôture (selon les statuts pour une SAS) ; dépôt au greffe dans le mois de l'approbation, deux mois en ligne. La CA3 garde sa règle : « vers le JJ » (`declaration-de-tva.md`, « Échéance »).
- Chaque échéance d'un dossier est « à faire », « faite » (liée à la déclaration acceptée, copiée ou notée, ou au dépôt noté) ou « sans objet » (avec un motif) ; un montant ne s'y lit que s'il vient d'une déclaration préparée, copiée ou notée, ou d'un montant que le cabinet a calculé et remis (acomptes d'impôt sur les sociétés) ; PILIQI n'estime ni l'impôt sur les sociétés ni la cotisation foncière des entreprises (`comptabilite.md`, l. 97).
- Une échéance passée sans dépôt entre dans l'« À faire » du chef de mission du dossier, et à défaut de son signataire : « [Déclaration] de [période] : l'échéance du JJ/MM est passée et aucun dépôt n'est enregistré. »
- Les échéances fiscales et juridiques du dossier d'un client lié se remettent à la société : elles se lisent dans « Impôts et taxes » et dans « Déclarations » de « Mon cabinet », marquées « remise par [cabinet] ».

**Pourquoi**

- « La déclaration du bénéfice ou du déficit est faite dans les trois mois de la clôture de l'exercice » ; pour une clôture au 31 décembre, « au plus tard le deuxième jour ouvré suivant le 1er mai » (CGI, art. 223, 1).
- Les déclarations de résultat des BIC et des BNC (art. 53 A et 97) suivent l'art. 175 : « au plus tard le deuxième jour ouvré suivant le 1er avril », délai « prorogé chaque année selon un calendrier et des modalités fixés par l'administration », jamais au-delà du 1er juillet : la date ne se calcule pas, elle se lit dans le calendrier.
- Acomptes « au plus tard les 15 mars, 15 juin, 15 septembre et 15 décembre » ; relevé de solde « au plus tard le 15 du quatrième mois qui suit la clôture », « le 15 mai » pour une clôture au 31 décembre (art. 1668, 1 et 2).
- Calendrier fiscal de mai 2027 (impots.gouv.fr) : déclaration 2065 « à partir du 04 mai », avec un « délai supplémentaire de 15 jours calendaires accordé aux utilisateurs des téléprocédures » ; relevé de solde 2572 au 18 mai.
- Approbation dans les six mois de la clôture (C. com., L. 223-26 pour la SARL, L. 225-100 pour la SA ; L. 227-9 renvoie aux statuts de la SAS) ; dépôt « dans le mois suivant l'approbation », « dans les deux mois » par voie électronique (L. 232-22, L. 232-23).

**Ce que PILIQI fait**

1. Une table `calendrier_fiscal` (millésime, nature, règle, date pour une clôture au 31 décembre, date publiée, source, lue le), écrite par l'éditeur, relue à chaque calendrier annuel ; jamais une date en dur dans le code.
2. `echeances_dossier` se remplit à la création de chaque exercice d'un dossier, d'après ses régimes ; chaque ligne avec son état, sa déclaration liée et, pour une échéance « sans objet », son motif.
3. L'échéancier du cabinet (R17.5) et celui d'un dossier lisent ces lignes ; 094 et « Impôts et taxes » de la société les lisent par le lien (ligne d'isolation IL17.4).
4. Exemples : exercice 2026 clos au 31/12/2026, liasse au 04/05/2027, 19/05/2027 en téléprocédure ; exercice 2027, 03/05/2028 et 18/05/2028, « à confirmer au calendrier fiscal 2028 ».
5. Règles : `production-comptable-du-cabinet.md` (nouveau point « Échéances d'un dossier »), ligne LR17.6 ; `comptabilite.md` (« Impôts et taxes », l. 97), rien de plus ; `tableau-de-bord.md`, LR17.10 ; `developpement.md`, LR17.9 ; `isolation-cabinets.md`, IL17.4.

**Sources**

- CGI, édition de codes.droit.org du 21/11/2026, lu le 13/12/2026 : art. 53 A, 97, 175, 223, 1, 1668, 1 et 2.
- Code de commerce, édition de codes.droit.org du 01/12/2026, lu le 13/12/2026 : L. 223-26, L. 225-100, L. 227-9, L. 232-21 à L. 232-23.
- impots.gouv.fr, calendrier fiscal de mai 2027, lu le 13/12/2026 (les dates des 2031 et 2035 n'y figurent pas : à lire au calendrier d'avril et de mai de chaque année).

**Questions au professionnel**

- Le délai de quinze jours des téléprocédures vaut-il chaque année, ou faut-il l'attendre au calendrier publié ?
- Pour une SAS dont les statuts ne disent rien, le délai de six mois est-il celui à rappeler ?

**État.** Décision prise le 13/12/2026 (étude de complétude de la partie 17). Règles à compléter. Maquette : R17.5, E17.1. Réponse d'un professionnel : en attente.
```

### Texte de D4

```markdown
## D4 · La lettre de mission : contenu, signature, effets

**Question.** Que porte la lettre de mission d'un dossier, qui la signe et comment, et que change-t-elle à la production ?

**Décision de Claude.**
- Contenu, au modèle du cabinet que règle son propriétaire : l'identité du cabinet, son titre suivi de la mention du tableau de l'Ordre de sa circonscription ; le client ; chaque mission et ce qu'elle comprend ; les droits et obligations de chacun (pièces à fournir, délais) ; le renvoi aux règles professionnelles de l'Ordre ; le mandat et son étendue, dont la télétransmission des CA3 par le partenaire EDI de PILIQI, nommé, après l'accord du client, et le télérèglement qui les accompagne, et, s'il y en a, les autres déclarations que le cabinet dépose hors de PILIQI ; la durée et son renouvellement ; les honoraires (forfait, temps passé, honoraires complémentaires, périodicité, budget de temps) ; la case de l'art. 163 ; pour la paie, les clauses de l'art. 28 du RGPD.
- Versions : chaque lettre est une version datée (« Lettre de mission 2028 ») ; signée des deux côtés, elle se fige avec l'empreinte de son PDF ; un changement est une nouvelle version, qui remplace la précédente pour l'avenir, la précédente restant lisible.
- Signature : le signataire signe d'abord, avec la double authentification redemandée, une fois enregistrées l'identification du client, son niveau de risque et la case de l'art. 163 ; puis la lettre part au client, que son propriétaire signe dans « Mon cabinet » avec la double authentification, son nom et sa qualité tapés (Q17.5). La signature est celle de `cahier/4` · EQ10, tant que l'éditeur n'a pas accepté de service de signature électronique qualifiée.
- Client qui n'est pas sur PILIQI : la lettre se signe hors de PILIQI ; le signataire dépose le PDF signé (fichier reçu) et la date de signature du client ; la page dit « Signée hors de PILIQI le JJ/MM/AAAA ».
- Effets : tant qu'aucune lettre n'est signée des deux côtés, le dossier se marque « Lettre de mission non signée », aucune CA3 ne se télétransmet (`declaration-de-tva.md`, l. 30) et aucune attestation ne se signe (D6) ; la collecte, la saisie, la révision et les questions continuent.
- La lettre signée se copie dans la société, comme un livrable remis, au moment de la signature du client ; elle reste aux deux à la fin du lien.

**Pourquoi**

- « Un contrat écrit définissant leur mission et précisant les droits et obligations de chacune des parties » ; il « fait référence aux règles professionnelles » ; il « fait état, le cas échéant, du mandat » dont « l'étendue […] est précisée dans la lettre de mission » ; la durée du mandat, à défaut, « est réputée correspondre à la durée pour laquelle la lettre de mission est signée » (décret n° 2012-432, art. 151).
- Le mandat implicite vise aussi « à choisir et à mandater un partenaire […] en matière de télétransmission de déclarations fiscales » (art. 151) ; le mandat implicite est une « présomption simple » (ordonnance n° 45-2138, art. 22) : la lettre le rend lisible au client.
- Les honoraires sont « fixés librement » selon « l'importance des diligences », « la difficulté des cas », « les frais exposés » et « la notoriété » (art. 158) ; l'information du prédécesseur : art. 163 (`equipe-du-cabinet.md`, l. 56).
- Le titre se suit « de la mention du tableau de la circonscription où ils sont inscrits » (ordonnance, art. 18).

**Ce que PILIQI fait**

1. Les modèles de lettre du cabinet (propriétaire, `equipe-du-cabinet.md`, l. 44) avec les rubriques ci-dessus, dont celles que PILIQI remplit (partenaire EDI, mention du tableau, case de l'art. 163) ; les champs vides se signalent avant la signature.
2. `lettres_mission` reçoit l'uuid, l'état (brouillon, signée par le cabinet, signée, remplacée), la case de l'art. 163, la qualité figée du signataire, le partenaire EDI nommé, le mode de signature du client (dans PILIQI ou hors de PILIQI) et l'établissement de facturation.
3. N17.6 (signataire) et N17.7 (client) ; « Lettre de mission non signée » sur le dossier et dans l'« À faire » du signataire et du propriétaire du cabinet.
4. Chaque signature porte son jeton de demande répétée et s'inscrit au journal du dossier et, pour le client, au journal d'audit de la société.
5. Règles : `equipe-du-cabinet.md` (« Dossiers du cabinet »), ligne LR17.4 ; `isolation-cabinets.md`, IL17.2.

**Sources**

- Décret n° 2012-432, code de déontologie du Conseil national de l'Ordre (édition de janvier 2024), lu le 13/12/2026 : art. 151, 151-1 à 151-4, 158, 163.
- Ordonnance n° 45-2138, version du 10/01/2022, lue le 13/12/2026 : art. 18 et 22.
- Décrets n° 2025-483 du 30/05/2025 (assurance de la structure, attestation annuelle) et n° 2025-506 du 10/06/2025 (radiation, art. 106, 116, 125, 161 du décret n° 2012-432) : lus en résumé le 13/12/2026 ; ni l'un ni l'autre ne touche la lettre de mission ni les honoraires d'après ces résumés.
- Norme professionnelle de l'Ordre sur la lettre de mission et NP 2300 : non lues dans leur texte.

**Questions au professionnel**

- Le modèle doit-il reprendre les rubriques de la norme de l'Ordre sur la lettre de mission au-delà de l'art. 151 ?
- Une signature électronique simple, avec la double authentification et l'empreinte du PDF, suffit-elle pour la lettre et pour le mandat de télétransmission ?

**État.** Décision prise le 13/12/2026 (étude de complétude de la partie 17). Règles à compléter (`equipe-du-cabinet.md`). Maquette : R17.4, N17.6, N17.7, E17.2. Réponse d'un professionnel : en attente.
```

### Texte de D5

```markdown
## D5 · La facture d'honoraires du cabinet

**Question.** Comment le cabinet facture-t-il ses honoraires dans PILIQI, avec quelles mentions, et que se passe-t-il quand ils ne sont pas payés ?

**Décision de Claude.**
- La facture d'honoraires est une facture ordinaire de l'établissement de facturation du dossier : même moteur, même série continue de l'établissement, jamais une série par dossier ni un numéro qui porte celui du dossier ; même calcul ligne par ligne ; mêmes mentions obligatoires que toute facture (`documents-de-vente.md`) ; facture électronique par la plateforme agréée du cabinet.
- Mentions propres : la dénomination du cabinet suivie de « inscrite au tableau de l'Ordre des experts-comptables de [conseil régional] » et de son n° d'inscription, quand son inscription est vérifiée ; l'assureur et le numéro de police seulement si le cabinet les a saisis dans son identité, mention permise et non obligatoire.
- « Honoraires à facturer » (Q17.6) prépare les factures depuis chaque lettre de mission signée : le forfait à chaque période, le temps passé valorisé d'une mission au temps, les honoraires complémentaires saisis ; un membre autorisé à vendre dans l'établissement de facturation, ou le propriétaire qui y vend lui-même, émet chaque facture ; rien ne s'émet seul.
- Impayé : la facture se relance comme toute facture de l'établissement ; aucun accès, aucune remise, aucune copie ni la fin d'un lien ne dépend de son paiement (`cabinets.md`, l. 90).
- Dans le dossier, le signataire et le chef de mission lisent les factures d'honoraires de ce client : numéro, date, montant, restant dû, retard ; le client les lit comme les factures reçues de ce fournisseur.

**Pourquoi**

- Le cabinet « facture ses honoraires avec le même moteur que toute vente de PILIQI (numérotation de l'établissement, calcul ligne par ligne, avoirs, paiements, relances, caisse sécurisée et clôtures, facture électronique) » (`cabinets.md`, l. 49) ; la fiche client se crée depuis la lettre de mission (l. 51) ; l'établissement de facturation est celui du dossier (`equipe-du-cabinet.md`, l. 55).
- Ordonnance n° 45-2138, art. 18 : le titre se suit de la mention du tableau de la circonscription.
- Décret n° 2012-432, art. 154 : la mention de l'assureur fait partie des mentions permises ; art. 158 : honoraires fixés librement ; art. 159 : conciliation par le président du conseil régional en cas de différend, hors de PILIQI ; art. 168 : rétention après information du président du conseil régional, hors de PILIQI (`cabinets.md`, l. 90).

**Ce que PILIQI fait**

1. N17.5 « Honoraires à facturer » dans l'espace du cabinet : les lignes à émettre par dossier et par période, « Émettre » (facture préremplie dans l'établissement de facturation), « Mettre de côté » avec un motif.
2. La table `honoraires_a_facturer` (dossier, lettre de mission, période, nature, montant HT, état « à émettre », « émise » avec l'uuid de la facture, « mise de côté »), à écrire au `cahier/2`.
3. L'identité du cabinet affiche la mention du tableau sur ses factures, ses lettres de mission et ses livrables, dès que son inscription est vérifiée.
4. L'onglet « Mission » lit les factures du client sur l'index (établissement, client, date) et `totaux_a_encaisser` (ligne d'isolation IL17.7).
5. Règles : `production-comptable-du-cabinet.md` (nouveau point « Honoraires du cabinet »), ligne LR17.5 ; `isolation-cabinets.md`, IL17.7 ; `cabinets.md`, rien de plus.

**Sources**

- Ordonnance n° 45-2138, art. 18, lue le 13/12/2026 ; décret n° 2012-432 (édition de janvier 2024), art. 154, 158, 159 et 168, lus le 13/12/2026.

**Questions au professionnel**

- La mention du tableau de l'Ordre sur la facture d'une société d'expertise comptable suffit-elle, sans le nom de l'expert-comptable signataire ?

**État.** Décision prise le 13/12/2026 (étude de complétude de la partie 17). Règles à compléter. Maquette : R17.4, N17.5, E17.2. Réponse d'un professionnel : en attente.
```

### Texte de D6

```markdown
## D6 · Les livrables de fin d'exercice, l'approbation et le dépôt des comptes

**Question.** Comment le cabinet remet-il au client ses livrables de fin d'exercice (comptes annuels, plaquette, attestation, liasse), dans quel ordre, et que fait PILIQI de l'approbation et du dépôt des comptes ?

**Décision de Claude.**
- Ordre : les comptes arrêtés (`comptabilite.md`, « Comptes annuels » ; Q17.7) ; la révision visée au niveau 3 par le signataire ; l'attestation, signée par le signataire seul, avec la double authentification, seulement alors et seulement avec une lettre de mission signée (D4) ; la remise.
- « Remettre au client » (chef de mission ou signataire) copie dans la société chaque livrable choisi (comptes annuels, plaquette, attestation, liasse et son accusé, FEC), son PDF et son empreinte, l'exercice, le nom de qui remet et la date ; la société lit « Remis le JJ/MM/AAAA par [nom], [cabinet] » ; le cabinet lit la date de la première ouverture par un compte de la société. Un livrable remis ne change plus : une correction est un nouveau livrable qui « remplace celui du JJ/MM », le précédent restant lisible.
- En « Tenue par mon cabinet », les comptes annuels et la liasse remis deviennent ceux de la société, comme le FEC ; en « Tenue dans PILIQI », les comptes annuels sont ceux de la société, et l'attestation du cabinet cite l'empreinte du PDF des comptes arrêtés qu'elle accompagne.
- PILIQI ne dépose ni la liasse ni les comptes : le cabinet qui les dépose hors de PILIQI note dans le dossier « Déposée le JJ/MM/AAAA » avec l'accusé ou le récépissé du greffe en pièce jointe ; la note marque l'échéance « faite » (D3), se remet au client et arrête le rappel de son « À faire » ; le propriétaire peut aussi noter lui-même le dépôt qu'il a fait.
- L'« À faire » du propriétaire, après l'arrêté, rappelle l'approbation dans les six mois de la clôture et le dépôt dans le mois qui suit (deux mois en ligne), et la confidentialité que permet la catégorie de la société : aucune publicité des comptes d'une micro-entreprise, aucune du compte de résultat d'une petite entreprise, une présentation simplifiée pour une moyenne entreprise.

**Pourquoi**

- « À la clôture de chaque exercice le conseil d'administration, le directoire ou les gérants dressent l'inventaire, les comptes annuels » (C. com., L. 232-1, I, rédaction de la loi n° 2025-391) ; comptes annuels : L. 123-12 à L. 123-14.
- Dépôt « dans le mois suivant l'approbation […] ou dans les deux mois suivant cette approbation lorsque ce dépôt est effectué par voie électronique » (L. 232-22, L. 232-23) ; confidentialité : L. 232-25.
- L'attestation ne se signe qu'après le visa (`cahier/1`, RG-M15-02) ; le signataire vise au niveau 3 et signe seul l'attestation (`equipe-du-cabinet.md`, l. 27 et 28) ; un livrable remis se copie dans la société et lui reste (`cabinets.md`, l. 38).
- La norme de présentation des comptes (NP 2300) n'est pas lue dans son texte : la forme de l'attestation reste au professionnel.

**Ce que PILIQI fait**

1. N17.3 : composer les livrables, signer l'attestation, « Remettre au client » ; N17.2 : noter le dépôt de la liasse ou de la 2035.
2. `documents_remis` reçoit les natures `comptes_annuels` et `fec`, l'uuid, l'empreinte, l'exercice, le livrable remplacé et la date de première ouverture par la société.
3. L'« À faire » du propriétaire (approbation, dépôt, confidentialité) s'arrête quand le dépôt est noté, par lui ou par le cabinet.
4. Règles : `production-comptable-du-cabinet.md` (nouveau point « Livrables de fin d'exercice »), ligne LR17.7 ; `comptabilite.md` (« Comptes annuels »), LR17.8 ; `tableau-de-bord.md`, LR17.10 ; `isolation-cabinets.md`, IL17.3.

**Sources**

- Code de commerce, édition de codes.droit.org du 01/12/2026, lu le 13/12/2026 : L. 123-12 à L. 123-14, L. 123-22, L. 232-1, L. 232-21 à L. 232-23, L. 232-25.
- NP 2300 (arrêté du 01/09/2016) : lue en résumé seulement.

**Questions au professionnel**

- L'attestation de présentation peut-elle être signée avant que les dirigeants aient arrêté les comptes (Q17.7) ?
- Le cabinet qui dépose les comptes au greffe pour son client doit-il en garder autre chose que le récépissé ?

**État.** Décision prise le 13/12/2026 (étude de complétude de la partie 17). Règles à compléter. Maquette : N17.2, N17.3, E17.1, E17.2. Réponse d'un professionnel : en attente.
```

### Complément de cahier/4 · R20 (à ajouter à l'entrée existante)

- **Ce que PILIQI fait, nouveau point :** « Une transmission rejetée ne se copie jamais dans la société. À l'accusé d'une CA3 de remplacement (avant la date limite de substitution) ou d'une rectificative, la copie de la période devient celle-ci ; la précédente reste lisible, marquée « Remplacée », et la chaîne du crédit repart de la ligne 27 de la dernière acceptée (D1 de l'étude de la partie 17). La copie porte aussi le télérèglement joint (compte masqué, montant) (D2). »
- **État, à compléter par :** « Complétée le 13/12/2026 (étude de complétude de la partie 17). »

### Complément de cahier/4 · R37 (à ajouter à l'entrée existante)

- **Ce sur quoi repose la décision, à compléter par :** « DGFiP, cahier des charges EDI-TVA, vol. II, version 1.0-2021, lu le 13/12/2026 : la date limite de dépôt est propre à chaque redevable, la date limite de paiement coïncide avec elle, et la date limite de substitution est « la troisième journée précédant la date limite de dépôt » ; PILIQI, qui ne la connaît pas, garde « vers le JJ ». »
- **Ce que PILIQI fait, nouveau point :** « Quand la société a saisi son jour habituel, la page de la CA3 du dossier dit aussi « Un nouveau dépôt remplace le précédent jusqu'au [JJ − 3] environ ; ensuite, une correction est une rectificative. » ; sans jour saisi, la phrase dit « jusqu'à trois jours avant votre date limite ». »
- **État, à compléter par :** « Complétée le 13/12/2026 (étude de complétude de la partie 17). »

### Complément de cahier/4 · R99 (à ajouter à l'entrée existante)

- **Ce sur quoi repose la décision, à compléter par :** « Code de commerce, édition de codes.droit.org du 01/12/2026, lu le 13/12/2026 : L. 123-12 ; L. 232-1, I (rédaction de la loi n° 2025-391 du 30/04/2025) : « le conseil d'administration, le directoire ou les gérants dressent l'inventaire, les comptes annuels » ; L. 223-26 et L. 225-100 (approbation dans les six mois), L. 227-9 (SAS : les statuts) ; L. 232-21 à L. 232-23 (dépôt dans le mois de l'approbation, deux mois par voie électronique) ; L. 232-25 (confidentialité). »
- **Ce que PILIQI fait, nouveau point :** « Le rappel du propriétaire dit aussi le délai d'approbation (six mois après la clôture, selon les statuts pour une SAS) ; il s'arrête quand le dépôt est noté, par le propriétaire ou par le cabinet qui l'a fait hors de PILIQI, avec le récépissé (D6 de l'étude de la partie 17). La question L2 (le propriétaire seul arrête les comptes) reste ouverte : Q17.7 de l'étude de la partie 17. »
- **État, à compléter par :** « Complétée le 13/12/2026 (étude de complétude de la partie 17). »

### Complément de cahier/4 · R100 (à ajouter à l'entrée existante)

- **Ce sur quoi repose la décision, à compléter par :** « CGI, édition de codes.droit.org du 21/11/2026, lu le 13/12/2026 : art. 53 A et 97 (déclarations de résultat aux conditions des art. 172 et 175), art. 175 (deuxième jour ouvré suivant le 1er avril, prorogé chaque année par l'administration, jamais au-delà du 1er juillet), art. 223, 1 (deuxième jour ouvré suivant le 1er mai pour une clôture au 31 décembre). Calendrier fiscal de mai 2027, lu le 13/12/2026 : quinze jours calendaires de plus pour les téléprocédures. »
- **Ce que PILIQI fait, nouveau point :** « Le cabinet lié ou l'expert-comptable déclaré qui dépose la liasse ou la 2035 hors de PILIQI note le dépôt (date, accusé en pièce jointe) ; la note marque l'échéance « faite » et, dans un dossier, se remet au client avec la liasse (D3 et D6, Q17.4 de l'étude de la partie 17). »
- **État, à compléter par :** « Complétée le 13/12/2026 (étude de complétude de la partie 17). »

### Complément de cahier/4 · R102 (à ajouter à l'entrée existante)

- **Ce sur quoi repose la décision, à compléter par :** « LPF, édition de codes.droit.org du 27/11/2026, relu le 13/12/2026 : L. 102 B y dit encore « six ans » ; l'édition ne reprend pas l'article 36 de la loi n° 2026-534 qu'applique cette entrée ; la durée de dix ans de PILIQI, plus longue, ne change pas. Les dossiers, livrables, lettres de mission, temps passés et factures d'honoraires d'un cabinet se gardent dix ans (`equipe-du-cabinet.md`, l. 60 ; C. com., L. 123-22). »
- **État, à compléter par :** « Complétée le 13/12/2026 (étude de complétude de la partie 17). »

### Complément de cahier/4 · R185 (à ajouter à l'entrée existante)

- **Ce sur quoi repose la décision, à compléter par :** « DGFiP, cahier des charges EDI-TVA, volume II « EDI-TVA et paiement », version 1.0-2021 (juin 2021), lu en entier le 13/12/2026 : le télérèglement ne se dissocie jamais de la télédéclaration ; prélèvement SEPA interentreprises, un à trois comptes déclarés par le redevable dans son espace professionnel avec son mandat SEPA ; date limite de substitution ; dépôt rectificatif complet. La ligne « Cahier des charges EDI-TVA de la DGFiP : non lu » de cette entrée tombe pour le volume II ; les volumes de formats (messages EDIFACT) restent non lus. »
- **Ce que PILIQI fait, nouveau point :** « Le partenaire transmet avec chaque CA3 le télérèglement que le propriétaire a choisi dans son accord (D2 de l'étude de la partie 17) ; ses comptes rendus, rejet ou accusé, reviennent par son interface (D1). »
- **Questions au professionnel, à compléter par :** « La transmission du télérèglement joint à la CA3 demande-t-elle, dans la lettre de mission, le mandat spécial de l'art. 151-3 du décret n° 2012-432 ? »
- **État, à compléter par :** « Complétée le 13/12/2026 (étude de complétude de la partie 17). »

### Complément de cahier/4 · EQ10 (à ajouter à l'entrée existante)

- **Ce que PILIQI fait, nouveau point :** « Tant que l'éditeur n'a pas accepté de service de signature électronique qualifiée (`outillage.md`, services extérieurs ; `cahier/5`, L67 et L69), la signature d'un document du cabinet est celle-ci, avec la double authentification et l'empreinte du PDF. Le propriétaire du client signe sa lettre de mission de la même façon, son nom et sa qualité tapés (Q17.5 de l'étude de la partie 17). Une lettre signée hors de PILIQI se dépose en PDF, avec la date de la signature du client. »
- **État, à compléter par :** « Complétée le 13/12/2026 (étude de complétude de la partie 17). »

### Complément de cahier/4 · S11 (à ajouter à l'entrée existante)

- **Ce que PILIQI fait, nouveau point :** « À la fin du lien, la société garde les livrables remis, les lettres de mission signées, les CA3 déposées pour elle et les dépôts notés (liasse, comptes) ; le cabinet garde son dossier, ses déclarations, sa révision, ses temps passés et ses factures d'honoraires, documents de son établissement (`cabinets.md`, l. 88 ; `equipe-du-cabinet.md`, l. 58) ; une facture impayée reste à relancer dans son établissement, sans rien retenir dans PILIQI (`cabinets.md`, l. 90). »
- **État, à compléter par :** « Complétée le 13/12/2026 (étude de complétude de la partie 17). »

### Lignes du tableau récapitulatif

```markdown
| D1 | CA3 rejetée et rectificative | Rejetée : motif, accord à redonner, rien de copié ; avant la date limite de substitution, nouveau dépôt qui remplace ; après, rectificative complète liée, nouvel accord ; régularisation au-delà de 4 000 € de droits signalée | `declaration-de-tva.md`, `tva-exigible-et-regimes.md` | Décision prise le 13/12/2026 (partie 17) ; règles à écrire ; maquette à faire (R17.1, E17.1) ; réponse en attente |
| D2 | Paiement de la TVA due | Télérèglement joint à la CA3 télétransmise ; un à trois comptes de la société déclarés dans son espace professionnel, choisis par le propriétaire dans son accord ; prélèvement à l'échéance ; PILIQI ne déplace aucun fonds | `declaration-de-tva.md`, `isolation-cabinets.md` | Décision prise le 13/12/2026 (partie 17) ; règles à écrire ; maquette à faire (R17.1, N17.8) ; réponse en attente |
| D3 | Échéances des déclarations | Table du calendrier fiscal datée par millésime, date légale et date publiée, « à confirmer » ; états à faire, faite, sans objet ; montants seulement déclarés ou remis ; alerte au chef de mission ; remise à la société | `production-comptable-du-cabinet.md`, `tableau-de-bord.md`, `developpement.md`, `isolation-cabinets.md` | Décision prise le 13/12/2026 (partie 17) ; règles à écrire ; maquette à faire (R17.5, E17.1) ; réponse en attente |
| D4 | Lettre de mission | Contenu de l'art. 151, versions figées, signature du signataire puis du propriétaire avec la double authentification, client hors de PILIQI en PDF ; sans elle, ni télétransmission ni attestation | `equipe-du-cabinet.md`, `isolation-cabinets.md` | Décision prise le 13/12/2026 (partie 17) ; règles à écrire ; maquette à faire (R17.4, N17.6, N17.7) ; réponse en attente |
| D5 | Facture d'honoraires | Facture ordinaire de l'établissement de facturation, sa série ; mention du tableau de l'Ordre ; « Honoraires à facturer » prépare, un membre autorisé émet ; impayé relancé, rien de bloqué | `production-comptable-du-cabinet.md`, `isolation-cabinets.md` | Décision prise le 13/12/2026 (partie 17) ; règles à écrire ; maquette à faire (R17.4, N17.5) ; réponse en attente |
| D6 | Livrables, approbation et dépôt | Arrêté, visa 3, attestation, remise copiée dans la société ; livrable remis figé ; dépôt de la liasse et des comptes fait hors de PILIQI, noté avec son accusé ; rappel d'approbation et de dépôt | `production-comptable-du-cabinet.md`, `comptabilite.md`, `tableau-de-bord.md`, `isolation-cabinets.md` | Décision prise le 13/12/2026 (partie 17) ; règles à écrire ; maquette à faire (N17.2, N17.3) ; réponse en attente |
```

## 5. Questions pour l'éditeur

Chaque question a trois options au plus ; l'option a est recommandée et s'applique sans réponse, sauf Q17.7, qui touche une décision de l'éditeur déjà écrite et reste ouverte.

### Q17.1 · Que lit le client du temps passé sur son dossier ?

`isolation-cabinets.md`, l. 48 (décision de Claude) montre « temps passé » au client dans la vue miroir ; `equipe-du-cabinet.md`, l. 39, n'en ouvre la lecture dans le cabinet qu'au signataire et au chef de mission ; 121 dit au contraire « Interne au cabinet : le client ne voit pas le temps passé », et `cabTeam` « il ne voit jamais […] le temps passé par personne ».

- **a (recommandée) : un total par mission et par mois, face au budget de la lettre de mission, sans le détail par membre.** Lu dans `totaux_temps_jour`, additionné par mission et par mois, jamais par membre (LR17.14). Conséquence : le client voit l'effort facturé sans rien apprendre de l'organisation du cabinet (l. 48 l'exclut) ; 121 change sa phrase (F17.8).
- **b : rien.** « Temps passé » sort de la vue miroir. Conséquence : une ligne de règle à changer ; le client ne peut pas rapprocher ses honoraires au temps du temps passé.
- **c : le détail par membre et par jour.** Conséquence : le client lit l'organisation du cabinet, que l. 48 exclut.

### Q17.2 · Où l'expert-comptable déclaré lit-il et note-t-il les échéances de la société ?

« Impôts et taxes » (083, partie 10) montre les échéances « notées par la société ou remises par le cabinet lié » (`comptabilite.md`, l. 97) ; elle n'est pas dans les pages de l'expert-comptable déclaré (`cabinets.md`, l. 98). Le cabinet lié a l'échéancier ; l'expert-comptable déclaré n'a rien.

- **a (recommandée) : « Impôts et taxes » s'ajoute à ses pages ; il y lit et y note les échéances de la société comme le cabinet lié les remet, et y note ses dépôts (N17.10).** Conséquence : parité (`cabinets.md`, l. 15) ; une page de plus dans `cabinets.md`, l. 98 (LR17.11) ; 083 reste telle qu'elle est, E10.5 de l'étude 10 la complétant.
- **b : une page « Échéances » à lui, au style de l'espace de la société.** Conséquence : deux pages pour les mêmes lignes.
- **c : rien ; il tient ses échéances dans son propre outil.** Conséquence : la parité est rompue, et l'« À faire » du retard de CA3 reste seul.

### Q17.3 · Les contrôles de la comptabilité de la société ont-ils leur page dans l'espace de la société ?

En « Tenue dans PILIQI », le cabinet lié contrôle la comptabilité de la société depuis l'onglet « Contrôles » du dossier (N13.4, R17.2) ; le propriétaire et l'expert-comptable déclaré, qui tiennent la même comptabilité, n'ont aucune page de contrôles.

- **a (recommandée) : « Contrôles » dans la comptabilité de la société (N17.9, LR17.12), pour qui tient la comptabilité, avec les mêmes contrôles calculés de la même façon, sans cycles ni visas.** Les cycles et les visas restent la révision du cabinet, sa production (`cabinets.md`, l. 38). Conséquence : parité ; un seul code de contrôles pour les deux comptabilités (M16.55 de l'étude 16).
- **b : les contrôles seulement dans le dossier.** Conséquence : l'expert-comptable déclaré n'en a pas ; parité rompue.
- **c : les contrôles aussi sur le tableau de bord du propriétaire.** Conséquence : une lecture de plus à chaque ouverture du tableau de bord (`developpement.md`, vitesse), pour un chiffre que seul qui tient la comptabilité sait corriger.

### Q17.4 · La liasse et la 2035 d'un dossier passent-elles par le partenaire EDI de PILIQI ?

`comptabilite.md`, l. 74 (décision de Claude, option recommandée) : PILIQI ne transmet jamais la liasse de la société ; `cahier/1`, EF-M14-06, et `cahier/5`, L66, prévoient l'EDI-TDFC ; 217 et `tBnc` disent « Télétransmise par le cabinet ».

- **a (recommandée) : non ; le cabinet dépose la liasse ou la 2035 hors de PILIQI, par sa propre voie, et note dans le dossier la date et l'accusé (N17.2), que PILIQI remet au client avec la liasse.** Conséquence : une seule voie de transmission dans PILIQI, celle de la CA3 ; aucune nouvelle convention avec un partenaire EDI-TDFC ; L66 perd sa marque « Attend le choix de l'éditeur ».
- **b : oui, par le partenaire EDI de PILIQI, après l'accord du client.** Conséquence : contredit l. 74 et `cahier/4` · R171 ; une convention et des formats de plus.
- **c : PILIQI produit le fichier EDI-TDFC que le cabinet transmet par son partenaire.** Conséquence : un format annuel de plus à tenir, sans accusé dans PILIQI.

### Q17.5 · Qui signe la lettre de mission pour le client, et comment ?

Aucune règle ne le dit ; du côté du client, seul le propriétaire désigne, accepte, règle et met fin au lien (`cabinets.md`, l. 79) ; 097 offre « Lire et signer ».

- **a (recommandée) : le propriétaire seul, dans « Mon cabinet », avec la double authentification, son nom et sa qualité (président, gérant…) tapés ; la lettre signée se copie dans la société (N17.7).** Conséquence : la même personne qui lie le cabinet engage la société ; aucune dépendance à un service extérieur.
- **b : le propriétaire ou l'administrateur de tous les établissements.** Conséquence : un administrateur engagerait la société dans un contrat, ce que les règles ne lui donnent pour aucun autre contrat.
- **c : une signature électronique qualifiée par un service extérieur.** Conséquence : un service à soumettre à l'éditeur (`outillage.md`, l. 28) ; sans lui, rien ne se signe.

### Q17.6 · Comment les honoraires se facturent-ils ?

- **a (recommandée) : « Honoraires à facturer » propose, un membre autorisé à vendre émet.** Chaque lettre signée donne ses lignes (forfait par période, temps passé d'une mission au temps, honoraires complémentaires) ; « Émettre » ouvre la facture préremplie dans l'établissement de facturation ; plusieurs factures prêtes s'émettent d'un geste, chacune avec son jeton. Conséquence : rien ne part sans un geste ; la facture reste une facture ordinaire (D5).
- **b : émission automatique à chaque période du forfait.** Conséquence : une facture émise sans geste d'un compte autorisé à vendre, ce que les règles de vente ne prévoient pas (`comptes-et-equipe.md`, « Ventes »).
- **c : aucune proposition ; le cabinet tape chaque facture dans son établissement.** Conséquence : pas de lien entre la lettre et la facture ; oublis possibles.

### Q17.7 · Qui arrête les comptes annuels d'une société ?

`comptabilite.md`, l. 70 : « Arrêter les comptes », par qui tient la comptabilité ; `cahier/4` · R99 rattache ce point à la décision de l'éditeur du 12/12/2026 (R173). C. com., L. 232-1, I : « le conseil d'administration, le directoire ou les gérants dressent l'inventaire, les comptes annuels ». La question L2 de l'étude 11 reste ouverte.

- **a (recommandée) : deux gestes.** Le geste de l. 70 reste à qui tient la comptabilité et fige les comptes ; le propriétaire enregistre ensuite, avec la double authentification, « Comptes arrêtés par [organe : gérant, président, conseil d'administration] le JJ/MM/AAAA », qui fait partir le rappel d'approbation (D6) ; l'attestation du cabinet peut se signer dès les comptes figés. Conséquence : l. 70 garde son sens ; la société porte l'acte que la loi donne à ses dirigeants.
- **b : le propriétaire seul arrête** (question L2). Conséquence : l. 70 change ; le comptable prépare et fige, le propriétaire arrête.
- **c : rien ne change** ; le geste du comptable vaut arrêté, le dirigeant l'ayant mandaté. Conséquence : à confirmer par un professionnel (R99).

Cette question touche une décision de l'éditeur : elle reste ouverte. N17.3 est dessiné avec a, marqué « Q17.7 », pour que l'éditeur le voie.

### Q17.8 · La CA3 d'un dossier non lié se prépare-t-elle et se télétransmet-elle par PILIQI ?

Le circuit de la CA3 suppose un client lié, dont le propriétaire donne l'accord dans PILIQI (`declaration-de-tva.md`, l. 27 et 34). Un dossier non lié (client qui n'est pas sur PILIQI) tient sa comptabilité dans le dossier (étude 16).

- **a (recommandée) : préparée dans le dossier, déposée hors de PILIQI, notée.** La CA3 se calcule depuis la comptabilité du dossier, se valide par le chef de mission, et le cabinet la dépose par sa propre voie ; il note le dépôt et l'accusé. Aucune télétransmission par le partenaire de PILIQI, faute d'accord du client dans PILIQI. Conséquence : un seul circuit d'accord, celui du client lié (LR17.3).
- **b : télétransmise par le partenaire de PILIQI, sur un accord écrit du client déposé en PDF.** Conséquence : un accord que PILIQI ne peut pas vérifier ; la double authentification du propriétaire n'existe pas.
- **c : pas de CA3 pour un dossier non lié.** Conséquence : le cabinet prépare la TVA de ces clients ailleurs.

### Q17.9 · La CA3 se prépare-t-elle quand le lien n'ouvre pas toute la TVA de la société ?

Un cabinet dont le lien ne couvre pas tous les établissements, ou n'accorde pas « Charges : voir, ajouter, saisir et valider », ne voit que la TVA de ce qu'il voit, sans le report du crédit (`declaration-de-tva.md`, l. 23) ; les règles ne disent pas si la CA3 se prépare encore.

- **a (recommandée) : non.** L'onglet « TVA » dit « Le lien ne vous ouvre pas toute la TVA de la société : la CA3 ne se prépare pas ici. Seul le propriétaire de [client] peut l'ouvrir. » ; la page « TVA » de la société le dit au propriétaire. Conséquence : aucune CA3 partielle ne part au nom de la société (LR17.3).
- **b : préparée sur ce que le cabinet voit, avec un avertissement.** Conséquence : une CA3 fausse peut partir après un accord mal compris.
- **c : préparée, sans télétransmission.** Conséquence : un travail que personne ne peut déposer tel quel.

## 6. Écrans à moderniser, écrans de la société à compléter, écrans nouveaux et défauts

Images « Tel qu'il est » : `maquette-et-cahier/modeles/ecrans/`. Dans chaque entrée, « Changé », « Ajout » et « Retiré » disent ce qui change, avec la raison ; tout le reste de l'écran se garde.

### Ce qui vaut pour les onglets « TVA », « Contrôles » et « Mission » des sept dossiers, et pour 138 (dit ici une seule fois)

- **Changé** : ce que dit l'étude 16 pour tous les onglets d'un dossier (style de N13.4, fil d'Ariane « Dossiers › Dossier 0427 », menu de R13.1, noms d'état de R13.3, bandeau de la tenue de l'exercice) vaut ici sans être redit.
- **Ajout** :
  - la ligne « Votre rôle dans ce dossier : [rôle] » (`equipe-du-cabinet.md`, l. 41) ; un geste que le rôle n'ouvre pas n'est pas offert et, demandé quand même, se refuse avec « Votre rôle dans ce dossier ne permet pas de [geste]. » ;
  - les bannières d'état, une seule à la fois, la plus forte d'abord : « Le lien avec [client] a pris fin le JJ/MM/AAAA » (production en lecture ; ni CA3, ni accord, ni remise : `cabinets.md`, l. 88 ; `equipe-du-cabinet.md`, l. 58) ; « La société [client] est suspendue : aucune CA3 ne se prépare, ne se télétransmet ni ne se note dans PILIQI. » (`declaration-de-tva.md`, l. 41) ; « Ce dossier n'a pas de signataire : ni CA3 envoyée ou télétransmise, ni visa, ni clôture, ni remise. » (`equipe-du-cabinet.md`, l. 32) ; « Lettre de mission non signée : la télétransmission et l'attestation attendent sa signature des deux côtés. » (D4) ; « Le lien ne vous ouvre pas toute la TVA de la société » (onglet « TVA » seulement, Q17.9) ;
  - en tête de « Contrôles » et de « Mission », le choix de l'exercice (en cours, précédent tant qu'il n'est pas clos).
- **Retiré** : le bandeau « Écran proposé par le cahier des charges » (F17.1) ; un membre sans rôle dans le dossier lit « Page introuvable. » (N13.2).

### Écrans de l'espace du cabinet, modernisés (5 entrées pour 22 écrans)

#### R17.1 · TVA (point D20)

- **Images « Tel qu'il est »** : `cabinet/118-atelier-morel-tva.webp` (vue), `cabinet/130-hotel-des-tilleuls-tva.webp`, `cabinet/150-lebrun-mobile-tva.webp`, `cabinet/164-mobile-express-tva.webp`, `cabinet/178-troc-multimedia-tva.webp`, `cabinet/192-maison-ferrand-tva.webp` (non ouvertes, même fonction `tTva`) ; les blocs de N14.4 (`en-cours/images-module-14/N14.4-ventes-dans-l-union-et-e-reporting-cabinet-clair-1280.webp`, vue).
- **Tel qu'il est (118)** :
  - bandeau « Crédit de TVA de la déclaration de janvier 2027, ou d'une plus récente, à indiquer » et « Indiquer le crédit de TVA » ;
  - « TVA de novembre 2027 · CA3 · échéance le mardi 21 décembre 2027 », « Montant à payer 7 854,70 € » ;
  - tuiles « Selon la comptabilité » (7 854,70 €, « écritures validées »), « Avec les pièces en attente » (6 464,44 €, « 8 pièces pas encore validées »), « État de la déclaration · À préparer », « Échéance 21/12/2027 · Dans 18 jours » ;
  - les six étapes (À préparer, Préparée, Envoyée au client, Accord du client, Télétransmise, Accusé DGFiP) ; l'alerte « 8 pièces de la période pas encore comptabilisées » et « Voir les pièces » ; « Préparer la déclaration » ;
  - « Déclaration CA3 · calculée en direct depuis la comptabilité » (lignes A1, 08, 16, 19, 20, 22, 23, 28, 32 ; ligne 32 « Total à payer · Prélevé sur le compte de la société à l'échéance ») ; « Comment ce montant est calculé » (« Chiffre d'affaires déclaré = chiffre d'affaires comptabilisé, à chaque période ») ; « Règles appliquées » ;
  - « Le crédit de TVA de la société » (montant à indiquer, refus d'un montant positif) ; « Déclarations de TVA 2027 » (période, ventes HT, collectée, déductible, payée ou crédit, coche).
- **Changé** :
  - l'échéance dit « vers le 21 », avec la bulle de `declaration-de-tva.md`, l. 32, ou « à la date de votre espace professionnel sur impots.gouv.fr » sans jour saisi ; la tuile « Échéance » de même (F17.2) ;
  - « calculée en direct depuis la comptabilité » devient « TVA de la période, calculée par PILIQI sur les ventes et les charges enregistrées » ; la tuile « Selon la comptabilité » devient « Estimation de la période » ; la tuile « Avec les pièces en attente » devient « Charges à valider : [n] », sans montant, avec « Leur TVA n'entre dans la déclaration qu'une fois validées. » (F17.3 ; `declaration-de-tva.md`, l. 42 ; `tva-exigible-et-regimes.md`, l. 15 ; `isolation-cabinets.md`, l. 33) ;
  - ligne 32 : « Prélevé sur le compte de la société à l'échéance » devient, avant l'accord, « Payé par le télérèglement joint à la déclaration, sur le compte que [propriétaire] choisira dans son accord » et, après, « Télérèglement joint : [montant] sur le compte •••• [4 chiffres] » (F17.4, D2) ;
  - « Préparer la déclaration » au collaborateur comptable et au chef de mission ; « Valider et envoyer au client » et « Télétransmettre » au chef de mission seul, au titre du mandat du signataire (F17.5 ; `equipe-du-cabinet.md`, l. 30, 34 et 35).
- **Ajout** :
  - les blocs « TVA sur la marge », « Ventes dans l'Union » et « E-reporting du mois » de N14.4, à leur place sous la déclaration, tels qu'ils sont dessinés ;
  - sous chaque étape, sa date et son auteur (préparée par, envoyée le, accord de [nom] le, télétransmise le, accusé n°) ; à l'étape « Télétransmise » : « Télétransmise par [partenaire EDI] au titre du mandat de [nom du signataire], [sa qualité vérifiée]. » (`declaration-de-tva.md`, l. 29) ; à l'étape « Accord du client », la question du propriétaire quand il en pose une à la place (l. 34) et « Relancer le client » (message du dossier, partie 15) ;
  - les états de D1 : « Rejetée » avec le motif et « Reprendre la déclaration » ; « Remplace le dépôt du JJ/MM » ; « Rectificative de la CA3 du JJ/MM » ; l'historique des dépôts de la période, le dépôt remplacé marqué « Remplacé » ; la phrase de la date limite de substitution (complément de R37) ; après l'échéance, « Ce dépôt sera enregistré hors délai par la DGFiP. », sans montant de pénalité ; au-delà de 4 000 € de droits régularisés sur une période déclarée, la proposition de sa rectificative ;
  - près de « Télétransmettre », le refus de `declaration-de-tva.md`, l. 30 : « Signez d'abord la lettre de mission : la télétransmission se fait au titre du mandat qu'elle précise. » ;
  - dans le bloc du crédit et dans « Déclarations de TVA 2027 » : la ligne 26 (remboursement demandé) et la décision notée (`charges-et-tva.md`, l. 85 à 106) ; pour chaque période, « Déposée le JJ/MM », « copiée » ou « notée par [nom] », « Rejetée » ou « Rectificative » (M17.31) ;
  - selon le régime : « TVA du [n]e trimestre » au trimestriel ; la dernière CA12 de 2026, à déposer au plus tard le 04/05/2027, et la dernière CA12E, qui se traitent dans la comptabilité (`tva-exigible-et-regimes.md`, l. 86 à 88) ; le message de quatre dates d'un exercice ouvert en 2026 et clos en 2027 (l. 89 à 93) ; la CA12A du régime simplifié agricole (l. 66) (M17.32) ;
  - lien qui n'ouvre pas toute la TVA : à la place de la déclaration, « Le lien ne vous ouvre pas toute la TVA de la société : la CA3 ne se prépare pas ici. Seul le propriétaire de [client] peut l'ouvrir. » (Q17.9 a) ;
  - dossier non lié : la CA3 se prépare et se valide dans le dossier ; à la place de l'envoi et de la télétransmission, « Noter le dépôt » (date, accusé en pièce jointe) (Q17.8 a).
- **Retiré** : rien d'autre que le bandeau et le montant « Avec les pièces en attente ».
- **Vitesse** : l'estimation par `TvaDeLaPeriode`, sur les tables de totaux ; les charges à valider sur leur index partiel (`developpement.md`, l. 60) ; les déclarations de l'année sur (societe_id, dossier_id, nature, periode_debut), douze lignes au plus ; le crédit, dans la dernière CA3 acceptée.

#### R17.2 · Contrôles et révision

- **Images « Tel qu'il est »** : `cabinet/119-atelier-morel-controles.webp` (vue), `cabinet/131-hotel-des-tilleuls-controles.webp`, `cabinet/139-dr-a-k-controles.webp`, `cabinet/166-mobile-express-controles.webp`, `cabinet/180-troc-multimedia-controles.webp`, `cabinet/193-maison-ferrand-controles.webp` (non ouvertes, même fonction `tCtrl`) ; 152 est déjà modernisé par N13.4 (`en-cours/images-module-13/N13.4-comptabilite-tenue-par-le-cabinet-controles-clair-1280.webp`, vue), que R17.2 prolonge.
- **Tel qu'il est (119)** : tuiles « Satisfaisants 4 », « À surveiller 3 », « Anomalies 2 » ; « EN CLAIR · Piliqi relance ces contrôles à chaque nouvelle écriture : une anomalie corrigée disparaît aussitôt, sans attendre la clôture. » ; groupes « Achats et fournisseurs » (pièces reçues non comptabilisées, factures en double, fournisseurs en solde débiteur), « Trésorerie » (« Rapprochement bancaire au 30/11 · 9 opérations à traiter · écart 20 562,51 € » ; « Compte d'attente 471 · Soldé »), « Ventes et clients » (créances échues depuis plus de 30 jours), « Immobilisations », « Personnel », « État : TVA et IS » (« CA3 déposées = chiffre d'affaires comptabilisé (écart 0 €) ») ; « Corriger » sur chaque ligne. N13.4 (152) : trois compteurs, le même « EN CLAIR », « Corriger » aux seuls rôles qui écrivent.
- **Changé** :
  - « EN CLAIR · Piliqi relance ces contrôles à chaque nouvelle écriture… » devient « Contrôles calculés le JJ/MM/AAAA à HH:MM, sur les soldes au [date]. » et le bouton « Relancer les contrôles » ; ils se recalculent aussi à l'ouverture de l'onglet après un changement et au figement d'un mois (F17.7, M17.56) ;
  - « 9 opérations à traiter · écart 20 562,51 € » devient « 9 opérations à affecter · écart du rapprochement [montant de l'état] » (F17.6 ; `comptabilite.md`, l. 89 et 90) ;
  - « Compte d'attente 471 » devient « Compte d'attente 4711 » (`comptabilite.md`, l. 88).
- **Ajout** :
  - sur chaque contrôle que la clôture exige (compte d'attente soldé, aucun brouillard, chaque mois figé, balance équilibrée), la marque « Bloque la clôture » ; le rapprochement sans état justifié ne bloque pas : il demande la confirmation écrite de `comptabilite.md`, l. 94, à la clôture (M17.34 ; C17.4) ;
  - une partie « Révision » : les cycles de l'exercice, chacun avec sa feuille maîtresse (comptes, solde de l'exercice et du précédent, variation, justification, pièces jointes) et ses visas de niveau 1 (collaborateur comptable), 2 (chef de mission) et 3 (signataire), « Viser » offert selon le rôle (`equipe-du-cabinet.md`, l. 28, 34 et 35) ; la revue analytique (variations au-delà du seuil du cabinet, E-M11-03) ; les points en suspens, chacun avec sa question au client (partie 15) ; la supervision du chef de mission (E-M11-04) (M17.63) ;
  - une carte « Clôture de l'exercice [AAAA] » : ce qui reste (contrôles bloquants, cycles visés au niveau 2, visa de niveau 3, comptes arrêtés, FEC produit) et « Ouvrir la clôture » (N17.1) (M17.14, M17.33) ;
  - « Corriger » aux seuls rôles qui écrivent, comme N13.4 ; exercice clos : lecture seule.
- **Retiré** : rien d'autre que le bandeau.
- **Vitesse** : `controles_revision` gardés avec la date de leur calcul, comptés sur leur index partiel ; calculés sur `soldes_comptes_jour` ou `soldes_comptes_dossier_jour` (`developpement.md`, l. 75 et 76), jamais à chaque écriture ; cycles sur l'index de `revisions_cycle` (LR17.9).

#### R17.3 · Déclaration 2035 (138)

- **Image « Tel qu'il est »** : `cabinet/138-dr-a-k-declaration-2035.webp` (vue) ; fonctions `tBnc` (l. 366) et `inviteBlock`.
- **Tel qu'il est** : dossier 0388 « Dr A. K., médecin · Médecin généraliste, secteur 1 · sans salarié · BNC (2035) · exonéré de TVA », « Espace client non relié » ; onglets « Synthèse », « Fiche », « Recettes et dépenses », « Déclaration 2035 », « Contrôles », « Mission », « Échanges » ; une seule carte, « Le Dr A. K. n'a pas encore relié son espace Piliqi », avec trois coches (« les onze mois de relevés arrivent d'un coup et sont catégorisés automatiquement… », « Le cabinet ne peut faire aucun paiement. », « La déclaration 2035 se prépare au fil de l'eau… ») et « Inviter le Dr A. K. à relier son espace ».
- **Changé** :
  - l'onglet montre la 2035 de l'exercice, préparée dans la comptabilité du dossier, depuis « Recettes et dépenses » classé et validé (`production-comptable-du-cabinet.md`, l. 16 et 26) ; l'invitation devient un bandeau au-dessus, sans la phrase « catégorisés automatiquement » (F17.14) ;
  - « Espace client non relié » devient « Non lié » (R13.3).
- **Ajout** :
  - les rubriques de la 2035 et de ses annexes (recettes, dépenses par nature, amortissements tirés du document des immobilisations du dossier, résultat), chaque case avec ses lignes, les cases que PILIQI ne sait pas remplir restant à saisir ;
  - l'état (à préparer, préparée, visée, déposée hors de PILIQI le JJ/MM/AAAA) et « Noter le dépôt » (date, accusé en pièce jointe), au chef de mission et au signataire (Q17.4 a) ;
  - l'échéance lue dans la table du calendrier fiscal : « date légale : deuxième jour ouvré après le 1er avril, prorogée chaque année ; à confirmer au calendrier fiscal [année] », jamais une date écrite en dur (D3 ; F17.15) ;
  - pour ce client non lié, « Télécharger » (PDF et tableur), sans remise dans PILIQI.
- **Retiré** : rien d'autre que le bandeau et la phrase dite.
- **Vitesse** : un exercice ; les totaux des rubriques sur `soldes_comptes_dossier_jour`.

#### R17.4 · Mission (point D21)

- **Images « Tel qu'il est »** : `cabinet/121-atelier-morel-mission.webp` (vue), `cabinet/133-hotel-des-tilleuls-mission.webp`, `cabinet/140-dr-a-k-mission.webp`, `cabinet/154-lebrun-mobile-mission.webp`, `cabinet/168-mobile-express-mission.webp`, `cabinet/182-troc-multimedia-mission.webp`, `cabinet/195-maison-ferrand-mission.webp` (non ouvertes, même fonction `tMission`).
- **Tel qu'il est (121)** : « Lettre de mission » (présentation des comptes annuels, paie et DSN, juridique annuel ; « Honoraires 890 € HT par mois » ; « Lettre 2027 · Signée le 12/01/2027 ») ; « Lettre de mission 2028 » (« Cabinet Exemple (Claire D.) · Signée 02/12 à 16:20 », « Le client · En attente », « EN CLAIR · Nouveauté 2028 : pilotage de la facturation électronique et du e-reporting… Honoraires inchangés. ») ; « Temps passé en 2027 · 118,5 h sur 142 h budgétées », barre et temps de chaque membre, « Interne au cabinet : le client ne voit pas le temps passé. » ; « Honoraires facturés · 11 factures de 890 € HT, prélevées le 25 du mois : 9 790 € HT depuis janvier » et la table (CE-2027-11-0427… « Payée »).
- **Changé** :
  - le bloc de signature : « Signée le 02/12/2027 à 16:20 par Claire D., expert-comptable, n° d'inscription [n], tableau de l'Ordre de [conseil régional] » ; côté client, « Signée le JJ/MM/AAAA par [nom], [qualité tapée] » ou « Signée hors de PILIQI le JJ/MM/AAAA » (F17.10 ; `equipe-du-cabinet.md`, l. 27 ; D4) ;
  - « Interne au cabinet : le client ne voit pas le temps passé. » devient « Le client voit le total par mission et par mois, jamais le détail par membre. » (Q17.1 a ; F17.8) ;
  - les numéros des factures sont ceux de la série de l'établissement de facturation (F17.12, D5) ; « prélevées le 25 du mois » devient « [n] factures : [montant] HT depuis janvier, dont [montant] restant dû » ; l'état de chaque facture est celui de ses paiements enregistrés (F17.13).
- **Ajout** :
  - l'état de chaque lettre (brouillon, signée par le cabinet, signée des deux côtés, signée hors de PILIQI, remplacée), ses versions et le PDF signé ; « Lettre de mission non signée » et ses effets (RG-M17-01 ; D4) ; « Rédiger » et « Signer pour le cabinet » au signataire seul, avec la double authentification et ses préalables (N17.6 ; F17.11) ;
  - dans la liste des missions, la ligne du mandat : « Télétransmission des CA3 par [partenaire EDI], télérèglement joint, après l'accord du client pour chacune » (D2, D4) ;
  - le temps par mission et par mois face au budget, et l'alerte « Le temps passé de l'exercice [AAAA] dépasse le budget de la lettre de mission : [n] h sur [n] h. » (RG-M17-02 ; LR17.10) ; « Saisir mon temps » (N17.4) pour chaque membre ;
  - dans les honoraires, « Restant dû » et « En retard de [n] jours » (IL17.7), « Honoraires à facturer » (N17.5) ; la relance se fait dans l'établissement de facturation, sans rien retenir (`cabinets.md`, l. 90).
- **Retiré** : le temps de chaque membre et les honoraires pour les rôles qui ne les lisent pas ; seuls le propriétaire, le signataire et le chef de mission les gardent (F17.9 ; `equipe-du-cabinet.md`, l. 39) ; chaque membre garde son propre temps.
- **Vitesse** : `totaux_temps_jour` par dossier et par mission (`developpement.md`, l. 59 ; LR17.14) ; factures du client sur l'index (établissement, client, date), restant dû dans `totaux_a_encaisser` ; la lettre en vigueur, une ligne.

#### R17.5 · Échéancier (217, et 068 de la liste des 86)

- **Image « Tel qu'il est »** : `cabinet/217-echeancier.webp` (vue) ; 068 n'a pas d'image propre (même adresse, `cabEch`).
- **Tel qu'il est** : « Échéancier · Toutes les échéances fiscales, sociales et juridiques de vos clients, calculées selon les règles 2027. » ; filtres « Toutes 53 », « Social 6 », « Fiscal 37 », « Juridique 6 », « Local 1 », « Ventes 3 » ; décembre 2027, janvier, mai et juin 2028 sur une page ; chaque ligne : date, code du dossier, intitulé, sous-titre, montant, état (« Fait », « Dans 7 jours », « Planifié ») ; par exemple « E-reporting des ventes aux particuliers (novembre) · Transmis automatiquement par la plateforme agréée à partir des Z de caisse · Fait », « Remboursement des bonus réparation de novembre », « Reversement aux déposants (objets vendus en novembre) », « DSN de novembre et cotisations sociales · 13 463 € · Déposée par le cabinet · prélèvement automatique », « Acompte d'impôt sur les sociétés n°4 · Dispense possible… (à confirmer avec le cabinet) », « CFE 2027 (solde) », « TVA de novembre (CA3) · Estimation à date · Préparée par le cabinet, télétransmise après votre accord », « Liasse fiscale 2027 (2065 et annexes) · 03 mai 2028 · Télétransmise par le cabinet · délai jusqu'au 18/05/2028 en EDI », « Déclaration 2035 des revenus 2027 », « Déclaration de revenus (2042 C PRO) · date selon le calendrier 2028 », « Approbation des comptes 2027 · Dans les 6 mois de la clôture ».
- **Changé** :
  - le sous-titre devient « Les échéances des dossiers où vous avez un rôle, d'après le calendrier fiscal [année] lu le JJ/MM/AAAA ; une date pas encore publiée est à confirmer. » (F17.19 ; D3) ;
  - vingt jours par page, avec « Vingt jours précédents » et « Vingt jours suivants », les échéances passées sans dépôt en tête (F17.21 ; M17.54 ; `developpement.md`, l. 61) ;
  - les lignes suivent les rôles du membre (la paie au gestionnaire de paie, le juridique au juriste, le fiscal aux rôles comptables), jamais son prénom (F17.24 ; `equipe-du-cabinet.md`, l. 38 et 40) ;
  - « télétransmise après votre accord » devient « télétransmise après l'accord de [client] » ; « à confirmer avec le cabinet » devient « à décider par le cabinet » (F17.16) ;
  - la CA3 : « vers le JJ » (F17.2) et l'état de la déclaration (à préparer, en attente de l'accord, rejetée, déposée le JJ/MM) ;
  - les montants : seulement ceux d'une déclaration préparée, copiée ou notée, ou calculés et remis par le cabinet, et pour les seuls rôles qui les lisent (la DSN au gestionnaire de paie) ; plus d'« Estimation à date » (F17.18 ; D3) ;
  - la liasse et la 2035 : « Dépôt par le cabinet, hors de PILIQI, à noter » ; la date « 03/05/2028, à confirmer au calendrier fiscal 2028 » (F17.20 ; Q17.4 a ; D3).
- **Ajout** :
  - en tête, les files du membre : « [n] CA3 à préparer · [n] en attente d'accord · [n] rejetées · [n] échéances passées » (M17.16) ;
  - les états de D3 : à faire, faite (liée à la déclaration ou au dépôt noté), sans objet (avec son motif), passée sans dépôt (« l'échéance du JJ/MM est passée et aucun dépôt n'est enregistré ») (M17.25) ;
  - les natures de D3 qui manquent : dépôt des comptes au greffe après l'approbation ; dans l'échéancier de 2027, la dernière CA12 de 2026 (au plus tard le 04/05/2027), la dernière CA12E et la CA12A (M17.32) ;
  - filtres « Dossier » et « Rôle » ; sur chaque ligne, « Ouvrir le dossier ».
- **Retiré** : les lignes de gestion des établissements du client, que rien n'ouvre au cabinet (« Remboursement des bonus réparation », « Reversement aux déposants ») ; l'e-reporting ne se garde que pour les rôles qui préparent la TVA, comme N14.4 le montre (F17.17).
- **Vitesse** : index partiel des échéances à faire (societe_id, due_le) et (societe_id, dossier_id, due_le), vingt jours par page (`developpement.md`, l. 61) ; files comptées sur l'index partiel de `declarations_fiscales` (LR17.9).

### Écrans de l'espace de la société et de la liste des 86, gardés et complétés (2 entrées)

#### E17.1 · 094 « Déclarations » de « Mon cabinet » (et 046, même adresse, liste des 86)

- **Image « Tel qu'il est »** : `societe/094-declarations.webp` (vue) ; 046 n'a pas d'image propre.
- **Tel qu'il est** : « Mon cabinet · Cabinet Exemple » ; « Déclarations · Ce que le cabinet déclare pour vous, et quand. Rien ne part sans votre accord pour la TVA. » ; carte « TVA de novembre · novembre 2027 » (six étapes ; « Le cabinet prépare votre déclaration à partir de la comptabilité de novembre. Vous la recevrez pour accord. » ; « Ouvrir ma page TVA ») ; « Impôt sur les sociétés 2027 » (acomptes du 15/03, 15/06, 15/09 « Payé », du 15/12 « À payer », solde du 15/05/2028 « Calculé à la clôture » ; « EN CLAIR · Avant le 15 décembre, le cabinet estime votre impôt 2027… ») ; « Vos déclarations de TVA 2027 » ; « Autres échéances » (DSN, acompte, CFE, DSN de décembre, « Liasse fiscale 2027 (2065 et annexes) · Télétransmise par le cabinet · délai jusqu'au 18/05/2028 en EDI », solde de l'impôt, approbation des comptes) ; « EN CLAIR · Depuis le 1er janvier 2027, le régime simplifié de TVA (CA12) n'existe plus : votre TVA est déclarée chaque mois (CA3). »
- **Ajout**, ce que les règles exigent, à l'aspect de l'écran :
  - dans la carte de la TVA : la date de chaque étape ; « En attente de votre accord » et « Donner mon accord », qui ouvre la fenêtre de N17.8 (propriétaire seul) ; « Télétransmise par [partenaire EDI] au titre du mandat de [nom], [qualité] » et l'accusé (`declaration-de-tva.md`, l. 29) ; « Rejetée le JJ/MM : [motif]. Le cabinet la reprend ; votre accord vous sera redemandé. » ; « Rectificative de la CA3 du JJ/MM » (D1) ; « Prélèvement prévu : [montant] sur le compte •••• [4 chiffres] à l'échéance » (D2) ;
  - dans « Vos déclarations de TVA 2027 », sous chaque période, « Déposée le JJ/MM » ou « Notée par [nom], expert-comptable déclaré jusqu'au JJ/MM/AAAA » (M17.39) ou « Remplacée » ;
  - dans « Autres échéances » : « remise par Cabinet Exemple » sous chaque ligne (D3, IL17.4) ; « Faite » avec le dépôt noté ; « Échéance passée : aucun dépôt n'est enregistré dans PILIQI. » ; une date pas encore publiée suivie de « à confirmer au calendrier fiscal 2028 » ; sous la liasse déposée, « Déposée le JJ/MM/AAAA par le cabinet · accusé » ; après l'approbation, la ligne « Dépôt des comptes au greffe », et « Déposés le JJ/MM/AAAA · récépissé » quand le dépôt est noté (D6).
- **Retiré, changé** : rien.
- **Vitesse** : la CA3 en cours, une ligne ; les déclarations de l'année, douze lignes ; les échéances à venir du dossier sur (societe_id, dossier_id, due_le), lues par le lien.

#### E17.2 · 097 « Mission et honoraires » de « Mon cabinet » (et 049, même adresse, liste des 86)

- **Image « Tel qu'il est »** : `societe/097-mission-et-honoraires.webp` (vue) ; 049 n'a pas d'image propre.
- **Tel qu'il est** : « Mission et honoraires · Ce que le cabinet fait pour vous, ce qu'il attend de vous, et ce que cela coûte. » ; « Votre lettre de mission » (trois missions, « Honoraires 890 € HT par mois », « Lettre 2027 · Signée le 12/01/2027 ») ; « Lettre de mission 2028 » (« Cabinet Exemple (Claire D.) · Signée 02/12 à 16:20 », « Le client · En attente », « Lire et signer ») ; « Qui fait quoi » (le cabinet, vous) ; « Votre équipe » (Claire D. « Expert-comptable signataire · propriétaire du cabinet », Paul R. « Chef de mission », Inès B. « Comptable au quotidien », Sarah V. « Gestionnaire de paie », Marc L. « Juriste ») ; « Vos factures d'honoraires » (CE-2027-11-0427…, « Montant TTC 1 068,00 € », « Prélevée le 25 »).
- **Ajout**, ce que les règles exigent, à l'aspect de l'écran :
  - sous Claire D. : « Inscrite au tableau de l'Ordre de [conseil régional], n° [n] » (`isolation-cabinets.md`, l. 47 ; ordonnance n° 45-2138, art. 18) ;
  - « Lire et signer » ouvre N17.7, au propriétaire seul, l'administrateur de tous les établissements lisant ; après la signature, « Signée le JJ/MM/AAAA par [nom], [qualité] » et « Télécharger la lettre signée » (D4, IL17.2) ;
  - dans « Votre lettre de mission », la ligne du mandat : « Votre cabinet télétransmet vos CA3 par [partenaire EDI], après votre accord pour chacune, avec le télérèglement que vous choisissez. » (`declaration-de-tva.md`, l. 29 ; D2) ;
  - une carte « Temps passé sur votre dossier » : le total par mission et par mois, face au budget de la lettre (Q17.1 a, IL17.5) ;
  - dans « Vos factures d'honoraires » : « Restant dû » et « En retard de [n] jours ».
- **Changé, ce qu'une règle exige** : « Comptable au quotidien » devient « Collaborateur comptable » (`equipe-du-cabinet.md`, l. 35 ; F17.22) ; l'état « Prélevée le 25 » devient celui de la charge reçue (« À valider », « Validée », « Payée le JJ/MM ») (`facture-electronique.md`, l. 49 ; F17.13).
- **Retiré** : rien.
- **Vitesse** : la lettre en vigueur et la précédente ; l'équipe du dossier, quelques lignes ; les factures reçues de ce fournisseur sur leur index, dix par page ; le temps dans `totaux_temps_jour`, additionné par mission et par mois, lu par le lien actif (LR17.14, IL17.5).

### Écrans nouveaux (10)

- **N17.1 · Clôture de l'exercice du dossier (assistant en six étapes, AM-7).** 1. Contrôles bloquants (compte d'attente soldé, aucun brouillard, chaque mois figé, balance équilibrée) ; 2. rapprochements et lettrages au dernier jour, avec la confirmation écrite « Je clôture sans état de rapprochement justifié pour [compte] » (`comptabilite.md`, l. 94) ; 3. travaux d'inventaire et extournes (N11.9) ; 4. révision visée (cycles au niveau 2, visa de niveau 3) ; 5. comptes arrêtés (`comptabilite.md`, l. 70 ; marqué « Q17.7 ») ; 6. clôture définitive par le signataire seul, avec la double authentification redemandée (`equipe-du-cabinet.md`, l. 17 et 28), résultat, à-nouveaux et FEC. En « Tenue dans PILIQI », la clôture est celle de la société (N11.10), même code, ouverte depuis le dossier. États : sans signataire (cadenas), société suspendue ou résiliée (« ne clôture plus d'exercice dans PILIQI », l. 41 de `declaration-de-tva.md`), lien terminé (lecture), exercice clos. Messages : « La clôture est refusée tant que [contrôle] reste en anomalie. » Image à faire accepter.
- **N17.2 · Liasse et déclarations annuelles du dossier.** Pour un dossier « Tenue par mon cabinet » ou non lié (en « Tenue dans PILIQI », la liasse est celle de la société, N11.11) : 2065 et 2033 ou série 2050, 2031, 2035 (R17.3), chaque case avec ses comptes, par la table de correspondance du millésime (`comptabilite.md`, l. 73), les cases inconnues à saisir ; relevés d'acompte et de solde de l'impôt sur les sociétés calculés par le cabinet et remis (D3) ; états à préparer, préparée, visée, déposée ; « Noter le dépôt » (date, accusé en pièce jointe, fichier reçu), au chef de mission et au signataire ; la page dit « PILIQI ne transmet pas la liasse : déposez-la par votre propre voie, puis notez le dépôt. » (Q17.4 a). Image à faire accepter.
- **N17.3 · Comptes annuels, plaquette, attestation et remise.** Composer les livrables de l'exercice (comptes annuels de N11.11 ou du dossier, plaquette au modèle du cabinet, attestation de présentation) ; « Signer l'attestation » au signataire seul, avec la double authentification, refusé avant les comptes arrêtés, le visa de niveau 3 et la lettre de mission signée (« L'attestation ne se signe qu'après les comptes arrêtés, la révision visée au niveau 3 et la lettre de mission signée. ») ; « Remettre au client » (chef de mission ou signataire ; C17.6), livrable par livrable, avec leur empreinte ; ensuite « Remis le JJ/MM/AAAA par [nom] » et « Ouvert par la société le JJ/MM/AAAA » (IL17.3) ; une correction « Remplace celui du JJ/MM ». L'arrêté par les dirigeants est dessiné avec Q17.7 a et marqué « Q17.7 ». Client non lié : téléchargement seul. Image à faire accepter.
- **N17.4 · Temps passé.** Chaque membre saisit son temps (dossier, mission, date, durée, note), le corrige ou le retire ; la durée se contrôle dans la page sans appel au serveur ; sa semaine se lit en liste ; le signataire et le chef de mission lisent le temps de leur dossier par membre, par mission et par mois, face au budget (`equipe-du-cabinet.md`, l. 39 ; `developpement.md`, l. 59 ; LR17.14). Chaque saisie porte son jeton de demande répétée. Image à faire accepter.
- **N17.5 · Honoraires à facturer.** Dans l'espace du cabinet, pour le propriétaire et les membres autorisés à vendre dans l'établissement de facturation : les lignes à émettre par dossier et par période (forfait, temps d'une mission au temps, honoraires complémentaires), « Émettre » (facture préremplie dans l'établissement), « Émettre les [n] factures prêtes », chacune avec son jeton, « Mettre de côté » avec un motif ; filtre par établissement de facturation ; 50 lignes par page (D5, Q17.6 a). Image à faire accepter.
- **N17.6 · Lettre de mission : rédaction et signature du cabinet.** Le modèle du cabinet et ses rubriques (D4) ; les champs vides signalés ; les préalables (identification du client, niveau de risque, case de l'art. 163) ; « Signer pour le cabinet » au signataire seul, avec la double authentification ; « Envoyer au client » ; pour un client hors de PILIQI, « Déposer la lettre signée hors de PILIQI » (PDF, date de signature du client) ; la liste des versions. Image à faire accepter.
- **N17.7 · Lettre de mission : signature du client (espace de la société).** Depuis « Lire et signer » de 097 : le PDF, le résumé (missions, honoraires, mandat de télétransmission par [partenaire EDI]), le nom et la qualité tapés, la case « J'ai lu la lettre de mission et je l'accepte au nom de [société]. », la double authentification, « Signer » ; « Poser une question au cabinet » (partie 15) ; un autre compte lit « Seul le propriétaire de la société signe la lettre de mission. » (Q17.5 a). Image à faire accepter.
- **N17.8 · Comptes de paiement des impôts et accord sur une CA3 (espace de la société).** Dans les réglages fiscaux, une section « Comptes de paiement des impôts », à part des réglages fiscaux communs que lisent le cabinet lié et l'expert-comptable déclaré (un à trois : titulaire, IBAN, BIC, lus masqués), au propriétaire seul, avec la double authentification, et la phrase « PILIQI ne vérifie pas ce compte : il doit être déclaré dans votre espace professionnel sur impots.gouv.fr, avec le mandat de prélèvement signé auprès de votre banque. » ; dans la fenêtre de l'accord de la page « TVA » (partie 10), le montant dû, le choix des comptes et du montant de chacun, « Reste à payer par vous : [montant] », la phrase « La DGFiP prélèvera [montant] sur le compte •••• [4 chiffres] à l'échéance, par le mandat de prélèvement que votre société a signé avec sa banque. », « Donner mon accord » ou « Poser une question » ; sans compte, « Enregistrez d'abord le compte qui paiera la TVA. » (D2). Image à faire accepter.
- **N17.9 · « Contrôles » de la comptabilité de la société (espace de la société).** Pour qui tient la comptabilité (propriétaire, expert-comptable déclaré, et le cabinet lié par N13.4) : les contrôles de R17.2, calculés de la même façon, sans cycles ni visas ; « Calculés le JJ/MM/AAAA à HH:MM · Relancer les contrôles » ; « Corriger » mène à la page concernée ; la marque « Bloque la clôture » ; choix de l'exercice (Q17.3 a ; `cabinets.md`, l. 98, LR17.11). Image à faire accepter.
- **N17.10 · Dépôts notés et échéances de la société, pour l'expert-comptable déclaré et le propriétaire.** Depuis « Impôts et taxes » (083, partie 10, complété par E10.5 de l'étude 10), la fenêtre « Noter un dépôt » : nature (liasse, 2031 ou 2035, comptes au greffe), date, accusé ou récépissé en pièce jointe ; la note marque l'échéance « faite » et arrête le rappel de l'« À faire » (D6) ; l'expert-comptable déclaré lit les échéances de la société comme le cabinet lié les remet (Q17.2 a, Q17.4 a). Image à faire accepter.

### Défauts à proposer à l'éditeur

| Repère | Écran | Défaut | Ce qui l'exige |
|---|---|---|---|
| F17.1 | 118 à 195, 138, 217 | Bandeau « Écran proposé par le cahier des charges » | Démonstration, ne se code pas (comme F16.1) |
| F17.2 | 118 (« échéance le mardi 21 décembre 2027 », tuile « Échéance »), 217 | Jour fixe de la CA3 | `declaration-de-tva.md`, l. 32 ; `cahier/4` · R37 |
| F17.3 | 118 | « Déclaration CA3 · calculée en direct depuis la comptabilité », tuile « Selon la comptabilité », montant « Avec les pièces en attente » | `declaration-de-tva.md`, l. 42 ; `tva-exigible-et-regimes.md`, l. 15 (`TvaDeLaPeriode`) |
| F17.4 | 118, ligne 32 | « Prélevé sur le compte de la société à l'échéance », sans compte ni choix du client | CGI, art. 1695 quater ; D2 |
| F17.5 | 118 (`tTva`), `cabTeam` (matrice `RK`) | « Préparer », « Valider et envoyer » et « Télétransmettre » sous un même droit ; « Télétransmission réservée à Paul R. et Claire D. », par des noms | `equipe-du-cabinet.md`, l. 30, 34 et 35 |
| F17.6 | 119 (« 9 opérations à traiter · écart 20 562,51 € »), N13.4 | Montant des opérations non affectées donné pour l'écart du rapprochement | `comptabilite.md`, l. 89 et 90 ; comme F16.17 |
| F17.7 | 119, N13.4 | « Piliqi relance ces contrôles à chaque nouvelle écriture » | `developpement.md`, l. 74 (aucune lecture ne parcourt les écritures) ; M17.56 |
| F17.8 | 121, `cabTeam` | « Interne au cabinet : le client ne voit pas le temps passé » | `isolation-cabinets.md`, l. 48 ; `cahier/2`, `temps_passes` ; Q17.1, C17.1 |
| F17.9 | 121 | Temps de chaque membre et honoraires montrés à toute l'équipe du dossier | `equipe-du-cabinet.md`, l. 39 ; comme F16.2 |
| F17.10 | 121, 097 (« Cabinet Exemple (Claire D.) · Signée 02/12 à 16:20 ») | Signature sans qualité, n° d'inscription ni conseil régional | `equipe-du-cabinet.md`, l. 27 ; `cahier/4` · EQ10 ; ordonnance n° 45-2138, art. 18 |
| F17.11 | `A.signcab` | Signature du cabinet sans double authentification, sans vérifier la vigilance ni la case de l'art. 163 | `equipe-du-cabinet.md`, l. 17, 29 et 56 ; D4 |
| F17.12 | 121, 097 (« CE-2027-11-0427 »), N13.4 (« CE-2027-11-0633 ») | Factures d'honoraires numérotées par dossier | `cabinets.md`, l. 49 ; D5 |
| F17.13 | 121 (« prélevées le 25 du mois »), 097 (« Prélevée le 25 ») | Paiement des honoraires donné pour acquis, sans paiement enregistré | `paiements-et-avoirs.md`, l. 16 ; `facture-electronique.md`, l. 49 ; C17.7 |
| F17.14 | 138, `inviteBlock` | 2035 cachée derrière l'invitation ; « les onze mois de relevés arrivent d'un coup et sont catégorisés automatiquement » | `production-comptable-du-cabinet.md`, l. 16 et 26 ; comme F16.10 |
| F17.15 | `tBnc` | Date de la 2035 et télétransmission écrites en dur (18/05/2028) | D3 ; `comptabilite.md`, l. 74 ; comme F16.6 |
| F17.16 | 217 (« télétransmise après votre accord », « à confirmer avec le cabinet ») | Phrases de l'espace de la société dans l'espace du cabinet | l'échéancier s'adresse au cabinet ; `declaration-de-tva.md`, l. 27 |
| F17.17 | 217 | Lignes de gestion des établissements du client (« Remboursement des bonus réparation », « Reversement aux déposants ») et e-reporting lu sans condition | `isolation-cabinets.md`, l. 18 à 37 (aucune ligne ne les ouvre) ; N14.4 |
| F17.18 | 217 | Montants de DSN, d'acomptes, de CFE et « Estimation à date » de la TVA, pour tous les rôles et sans source | `comptabilite.md`, l. 97 ; `equipe-du-cabinet.md`, l. 38 ; D3 |
| F17.19 | 217 | « calculées selon les règles 2027 » | D3 (calendrier daté, source lue) |
| F17.20 | 217 | Liasse et 2035 « Télétransmise par le cabinet · délai jusqu'au 18/05/2028 en EDI », date donnée pour sûre | `comptabilite.md`, l. 74 ; Q17.4 ; D3 |
| F17.21 | 217 | Sept mois (décembre 2027 à juin 2028) et 53 lignes sur une page | `developpement.md`, l. 61 ; M17.54 |
| F17.22 | 097 (« Votre équipe ») | « Comptable au quotidien », qui n'est pas un rôle ; signataire sans n° d'inscription ni conseil régional | `equipe-du-cabinet.md`, l. 35 ; `isolation-cabinets.md`, l. 47 ; comme F16.4 |
| F17.23 | `cahier/2`, partie 13 | Fiches des tables de la production sans uuid ni index partiels, que l'en-tête de la partie 13 demande depuis le commit 835b41ba ; ni `fec` ni `comptes_annuels` dans `documents_remis` ; aucun lien d'une rectificative à la CA3 corrigée ; `ca3_societe` et `honoraires_a_facturer` absentes | `isolation-et-lectures.md`, l. 22 et 40 ; `developpement.md`, l. 74 ; M17.52, M17.59 ; C17.5, C17.9 |
| F17.24 | `cabEch` (217) | Lignes filtrées par prénom (`S.per === 'sarah'`, `'marc'`) | `equipe-du-cabinet.md`, l. 38, 40 et 41 ; M17.40 |
| F17.25 | `cahier/1` (EF-M08-07, EF-M14-06, EF-M16-05, EF-M17-05), `cahier/5` (L60, L66) | EDI-TDFC, transmission directe au greffe, prélèvement SEPA des honoraires, « compte de prélèvement » | `comptabilite.md`, l. 72 et 74 ; D2 ; C17.2, C17.7 |

### Messages et « À faire » de la partie

| Message | Où | D'où |
|---|---|---|
| « Rejetée par la DGFiP le JJ/MM : [motif]. Reprenez la déclaration et renvoyez-la pour accord. » | R17.1 | D1 |
| « Rejetée le JJ/MM : [motif]. Le cabinet la reprend ; votre accord vous sera redemandé. » | E17.1, page « TVA » de la société | D1 |
| « Remplace le dépôt du JJ/MM. » ; « Rectificative de la CA3 du JJ/MM. » | R17.1, E17.1 | D1 |
| « Un nouveau dépôt remplace le précédent jusqu'au [JJ − 3] environ ; ensuite, une correction est une rectificative. » | R17.1 | complément de R37 |
| « Ce dépôt sera enregistré hors délai par la DGFiP. » | R17.1 | D1 |
| « La TVA régularisée sur [période] dépasse 4 000 € de droits : déposez plutôt une rectificative de cette période. » | R17.1 | D1 |
| « Une rectificative qui baisse le montant dû ne rembourse pas un paiement déjà fait : le trop-versé se demande au service des impôts. » | R17.1, N17.8 | D1 |
| « La DGFiP prélèvera [montant] sur le compte •••• [4 chiffres] à l'échéance, par le mandat de prélèvement que votre société a signé avec sa banque. » | N17.8 | D2 |
| « Enregistrez d'abord le compte qui paiera la TVA. » | N17.8 | D2 |
| « PILIQI ne vérifie pas ce compte : il doit être déclaré dans votre espace professionnel sur impots.gouv.fr, avec le mandat de prélèvement signé auprès de votre banque. » | N17.8 | D2 |
| « Reste à payer par vous : [montant]. » | N17.8 | D2 |
| « Signez d'abord la lettre de mission : la télétransmission se fait au titre du mandat qu'elle précise. » | R17.1 | `declaration-de-tva.md`, l. 30 |
| « Le lien ne vous ouvre pas toute la TVA de la société : la CA3 ne se prépare pas ici. Seul le propriétaire de [client] peut l'ouvrir. » | R17.1 | Q17.9 a |
| « [Déclaration] de [période] : l'échéance du JJ/MM est passée et aucun dépôt n'est enregistré. » | « À faire » du chef de mission, ou du signataire ; R17.5 | D3, LR17.10 |
| « Échéance passée : aucun dépôt n'est enregistré dans PILIQI. » | E17.1, « Impôts et taxes » | D3 |
| « date légale : JJ/MM/AAAA, à confirmer au calendrier fiscal [année] » | R17.3, R17.5, E17.1 | D3 |
| « Lettre de mission non signée : la télétransmission et l'attestation attendent sa signature des deux côtés. » | bandeau du dossier, R17.4, « À faire » du signataire | D4, LR17.10 |
| « Signée hors de PILIQI le JJ/MM/AAAA » | R17.4 | D4 |
| « Seul le propriétaire de la société signe la lettre de mission. » | N17.7 | Q17.5 a |
| « Le temps passé de l'exercice [AAAA] dépasse le budget de la lettre de mission : [n] h sur [n] h. » | « À faire » du chef de mission, R17.4 | RG-M17-02, LR17.10 |
| « Contrôles calculés le JJ/MM/AAAA à HH:MM, sur les soldes au [date]. » | R17.2, N17.9 | M17.56 |
| « La clôture est refusée tant que [contrôle] reste en anomalie. » | N17.1 | EF-M12-02, M17.34 |
| « L'attestation ne se signe qu'après les comptes arrêtés, la révision visée au niveau 3 et la lettre de mission signée. » | N17.3 | D6 |
| « Remis le JJ/MM/AAAA par [nom], [cabinet] » ; « Remplace celui du JJ/MM » | N17.3, documents de la société | D6 |
| « PILIQI ne transmet pas la liasse : déposez-la par votre propre voie, puis notez le dépôt. » | N17.2 | Q17.4 a ; `comptabilite.md`, l. 74 |
| « Déposée le JJ/MM/AAAA » (accusé, récépissé) | N17.2, N17.10, E17.1 | D6 |
| « CA3 notée par [nom], expert-comptable déclaré jusqu'au JJ/MM/AAAA » | E17.1, page « TVA » de la société | M17.39 |
| « Votre rôle dans ce dossier ne permet pas de [geste]. » | R17.1 à R17.5, N17.1 à N17.6 | `equipe-du-cabinet.md`, l. 41 |
### Lignes d'isolation à écrire

Dans `isolation-cabinets.md` (18 257 caractères au commit f3d7815c ; 20 898 après les six lignes et le changement de IL17.5, sous le plafond, sans partage). Chacune se place au même niveau que ses voisines (quatre espaces).

- **IL17.1** (« « Mon cabinet » d'une société liée », après l. 52) : « l'accord du propriétaire d'un client lié sur une CA3 de son dossier, ou sa question à la place, et le choix du compte et du montant de chaque télérèglement, écrits depuis le contexte de la société sur la déclaration du dossier, filtrée par le lien actif et la déclaration, l'auteur visé par (societe_id, user_id) (décision de Claude du 13/12/2026) ; »
- **IL17.2** (même endroit) : « la signature de la lettre de mission par le propriétaire d'un client lié, écrite depuis le contexte de la société sur la lettre du dossier, filtrée par le lien actif et la lettre, puis la lettre signée, son PDF et son empreinte, copiés dans la société comme un livrable remis (décision de Claude du 13/12/2026) ; »
- **IL17.3** (« Liens entre cabinets et sociétés », après l. 60) : « à la remise d'un livrable (comptes annuels, plaquette, attestation, liasse et son accusé, FEC, dépôt noté), son PDF, son empreinte, sa nature, l'exercice, le nom de qui le remet et la date, lus dans le cabinet, filtrés par le dossier et le lien actif, et copiés dans la société cliente par une tâche de PILIQI ; la date de sa première ouverture par un compte de la société, écrite depuis son contexte sur la ligne du lien et lue par l'équipe du dossier (décision de Claude du 13/12/2026) ; »
- **IL17.4** (« « Mon cabinet » d'une société liée », après l. 48) : « les échéances fiscales et juridiques du dossier (nature, période, date, état, montant déclaré ou remis), lues par le lien actif dans « Déclarations » de « Mon cabinet » et dans « Impôts et taxes », marquées « remise par [cabinet] », pour qui y voit la TVA de la société (décision de Claude du 13/12/2026) ; »
- **IL17.5** (l. 48, mots gardés) : « temps passé » devient « temps passé (son seul total par mission et par mois, face au budget de la lettre de mission, jamais par membre ; décision de Claude, option recommandée, 13/12/2026) » (Q17.1 a ; 153 caractères de plus ; LR17.14 en donne la lecture).
- **IL17.6** (« Liens entre cabinets et sociétés », après l. 63) : « au moment de télétransmettre une CA3, le compte que le propriétaire a choisi (titulaire, IBAN, BIC), lu dans la société par la tâche du partenaire EDI, depuis son contexte, filtré par la déclaration et le lien actif, jamais gardé dans le cabinet, l'équipe du dossier n'en lisant que les quatre derniers chiffres ; ni les réglages fiscaux communs que lit le cabinet (l. 20), ni leur note au dossier (l. 64) ne portent ces comptes, dont un changement ne s'y dit que par « Comptes de paiement des impôts modifiés » et les quatre derniers chiffres (décision de Claude du 13/12/2026) ; »
- **IL17.7** (« Espace d'un cabinet », après l. 37) : « dans l'onglet « Mission » d'un dossier, pour le propriétaire, le signataire et le chef de mission, les factures d'honoraires de ce client dans l'établissement de facturation (numéro, date, montant, restant dû, retard), lues sur l'index (établissement, client, date) et dans `totaux_a_encaisser`, sans ouvrir à ce titre les autres documents ni la caisse de cet établissement (décision de Claude du 13/12/2026) ; »

Aucune autre ligne d'isolation : l'expert-comptable déclaré lit et écrit dans l'espace de la société, dans sa propre portée (`cabinets.md`, l. 98) ; N17.9 et N17.10 n'en demandent pas.

### Lignes de règle à écrire

Mesures au commit f3d7815c, `LC_ALL=C.UTF-8 wc -m` ; la longueur de chaque ligne est comptée de la même façon, avec son retrait et son retour à la ligne. LR17.5 à LR17.7 vont dans `production-comptable-du-cabinet.md`, partie « production comptable » de `cabinets.md` : les honoraires, les échéances et les livrables sont de la production du cabinet (`cabinets.md`, l. 38).

| Repère | Fichier et place | Texte | Taille du fichier après |
|---|---|---|---|
| LR17.1 | `declaration-de-tva.md` (14 896), « Déclaration de TVA (CA3) », après l. 35, sous-point (six espaces) | « Rejet et correction (décision de Claude du 13/12/2026) : une CA3 dont le partenaire EDI ou la DGFiP rejette la transmission devient « Rejetée », avec son motif, dans le dossier et sur la page « TVA » ; l'accord donné tombe, rien ne se copie dans la société, et le chef de mission la reprend et la renvoie pour accord ; jusqu'à la date limite de substitution, troisième jour avant la date limite de dépôt, un nouveau dépôt de la même période remplace le précédent, télérèglement compris ; après, la correction est une rectificative complète de la même période, liée à celle qu'elle corrige, avec un nouvel accord ; la copie de la société devient la dernière acceptée, les précédentes restant lisibles ; quand la TVA d'une période déclarée régularisée sur la CA3 en cours dépasse 4 000 € de droits, la page propose la rectificative (BOI-TVA-DECLA-20-20-20-10, § 230 à 250). » | 15 776 (ligne de 880) |
| LR17.2 | `declaration-de-tva.md`, même endroit, après l. 34 (quatre espaces) | « Paiement (décision de Claude du 13/12/2026) : la TVA due d'une CA3 télétransmise se paie par le télérèglement joint, jamais à part, prélevé par la DGFiP à l'échéance sur un à trois comptes de la société déclarés dans son espace professionnel, avec son mandat SEPA interentreprises ; le propriétaire les enregistre, à part des réglages fiscaux communs, avec la double authentification, et choisit dans son accord le compte et le montant de chacun, un paiement partiel laissant le reste à sa charge ; ils se lisent par leurs quatre derniers chiffres, jamais en entier par le cabinet lié ni par l'expert-comptable déclaré, et leur changement se dit au dossier « Comptes de paiement des impôts modifiés » ; PILIQI ne déplace aucun fonds et le cabinet ne paie aucune dette de son client (CGI, art. 1695 quater ; cahier des charges EDI-TVA de la DGFiP, vol. II). » | 16 639 (ligne de 863) |
| LR17.3 | `declaration-de-tva.md`, après l. 27, sous-point (six espaces) ; Q17.8 a et Q17.9 a | « Le cabinet ne prépare pas la CA3 d'un client lié dont il ne voit pas la TVA de la société (voir « Page « TVA » ») ; celle d'un dossier non lié se prépare dans la comptabilité du dossier et se dépose hors de PILIQI, le cabinet notant le dépôt et l'accusé (décision de Claude, option recommandée, 13/12/2026). » | 16 955 (ligne de 316) |
| LR17.4 | `equipe-du-cabinet.md` (15 705), « Dossiers du cabinet », après l. 56 (deux espaces) | « La lettre de mission, au modèle du cabinet, porte les missions, les droits et obligations de chacun, le renvoi aux règles de l'Ordre, le mandat et son étendue (dont la télétransmission des CA3 par le partenaire EDI nommé et leur télérèglement), sa durée, les honoraires et le budget de temps ; chaque version signée des deux côtés se fige avec l'empreinte de son PDF ; le signataire signe d'abord, puis le propriétaire du client dans « Mon cabinet », chacun avec la double authentification, la qualité du second tapée ; un client hors de PILIQI signe hors de PILIQI, son PDF signé déposé ; la lettre signée se copie dans la société ; sans elle, ni télétransmission ni attestation (décret n° 2012-432, art. 151) (décision de Claude, option recommandée, 13/12/2026). » | 16 474 (ligne de 769) |
| LR17.5 | `production-comptable-du-cabinet.md` (5 045), après l. 26, nouveau point | « Honoraires du cabinet (décision de Claude, option recommandée, 13/12/2026) : « Honoraires à facturer » propose, depuis chaque lettre de mission signée, le forfait de chaque période, le temps d'une mission au temps et les honoraires complémentaires saisis ; un compte autorisé à vendre dans l'établissement de facturation émet chaque facture, jamais seule, dans la série de l'établissement ; le titre du cabinet y est suivi de la mention du tableau de l'Ordre de sa circonscription (ordonnance n° 45-2138, art. 18) ; le signataire et le chef de mission lisent dans le dossier les factures de ce client, leur restant dû et leur retard. » | 5 681 (ligne de 636) |
| LR17.6 | `production-comptable-du-cabinet.md`, après LR17.5, nouveau point | « Échéances d'un dossier (décision de Claude du 13/12/2026) : chaque dossier a ses échéances, nées de ses régimes et datées par une table du calendrier fiscal par millésime (règle légale, date publiée, source), « à confirmer » tant que le calendrier n'est pas publié ; chacune est à faire, faite ou sans objet avec un motif, ne porte que le montant d'une déclaration préparée, copiée ou notée ou d'un calcul remis par le cabinet et, passée sans dépôt, entre dans l'« À faire » du chef de mission ou, sans lui, du signataire ; celles d'un client lié se remettent à sa société. » | 6 257 (ligne de 576) |
| LR17.7 | `production-comptable-du-cabinet.md`, après LR17.6, nouveau point | « Livrables de fin d'exercice (décision de Claude du 13/12/2026) : le chef de mission ou le signataire remet au client les livrables de l'exercice (comptes annuels, plaquette, attestation, liasse et son accusé, FEC), copiés dans sa société et figés, une correction étant un nouveau livrable qui remplace le précédent ; l'attestation ne se signe qu'après les comptes arrêtés, la révision visée au niveau 3 et la lettre de mission signée ; PILIQI ne dépose ni la liasse, ni la 2035, ni les comptes au greffe : le cabinet qui les dépose hors de PILIQI en note la date et l'accusé ou le récépissé, qui marquent l'échéance faite et se remettent au client. » | 6 908 (ligne de 651) |
| LR17.8 | `comptabilite.md` (29 023), « Comptes annuels », après l. 72 (deux espaces) | « En « Tenue par mon cabinet », les comptes annuels et la liasse que le cabinet remet deviennent ceux de la société, comme son FEC ; le propriétaire ou l'expert-comptable déclaré note le dépôt de la liasse ou des comptes fait hors de PILIQI (date, accusé ou récépissé) ; le rappel du propriétaire dit aussi l'approbation dans les six mois de la clôture, selon les statuts pour une SAS, et s'arrête au dépôt noté, par lui ou par le cabinet (C. com., L. 223-26, L. 232-21 à L. 232-23) (décision de Claude du 13/12/2026). » | 29 544 (ligne de 521) |
| LR17.12 | `comptabilite.md`, après l. 94 (fin de « Banque »), nouveau point ; Q17.3 a | « Contrôles de la comptabilité de la société (décision de Claude, option recommandée, 13/12/2026) : la comptabilité de la société a une page « Contrôles », pour qui la tient, avec les contrôles du dossier calculés de la même façon sur ses soldes, sans cycles ni visas, qui restent la révision du cabinet. » | 29 849 (ligne de 305) |
| LR17.9 | `developpement.md` (21 461), sous « Comptabilité de la société et comptabilité d'un dossier du cabinet », après l. 79 (quatre espaces) | « production d'un dossier (décision de Claude du 13/12/2026) : échéances à faire sur un index partiel (societe_id, due_le), lues vingt jours par page dans l'« Échéancier », et sur (societe_id, dossier_id, due_le) ; déclarations qui attendent un geste sur un index partiel (societe_id, statut, due_le) ; contrôles de révision gardés avec la date de leur calcul, calculés sur les soldes à l'ouverture après un changement, au figement d'un mois et à la demande, jamais à chaque écriture, comptés sur un index partiel des anomalies ; honoraires à facturer sur un index partiel des lignes à émettre ; factures d'honoraires d'un client sur (établissement, client, date), leur restant dû dans `totaux_a_encaisser` ; ces tables visent leur dossier par (societe_id, dossier_id, x). » | 22 238 (ligne de 777) |
| LR17.14 | `developpement.md`, l. 59 (`totaux_temps_jour`), mots gardés ; Q17.1 a | après « membre visé par (societe_id, user_id) », ajout de « , mission visée par (societe_id, mission_id) » ; après « jamais dans le panneau de l'établissement », ajout de «  ; dans « Mon cabinet » d'un client lié, par le lien actif, seul son total par mission et par mois, jamais par membre (décision de Claude, option recommandée, 13/12/2026) » | 22 452 (214 caractères de plus) |
| LR17.10 | `tableau-de-bord.md` (16 558), après l. 45 (deux espaces) | « Espace du cabinet (décision de Claude du 13/12/2026) : l'« À faire » du chef de mission, et sans lui du signataire, dit chaque échéance passée sans dépôt (« [Déclaration] de [période] : l'échéance du JJ/MM est passée et aucun dépôt n'est enregistré. »), chaque CA3 rejetée, chaque lettre de mission non signée des deux côtés et le temps passé d'un exercice qui dépasse le budget de sa lettre ; celui du propriétaire de la société, une lettre de mission à signer et, après l'arrêté, l'approbation et le dépôt des comptes jusqu'à ce qu'un dépôt soit noté. » | 17 116 (ligne de 558) |
| LR17.11 | `cabinets.md` (37 340), l. 98, mots gardés, ajout après « la TVA et la comptabilité de la société, » ; Q17.2 a et Q17.3 a | « « Impôts et taxes » et les « Contrôles » de cette comptabilité (décision de Claude, option recommandée, 13/12/2026), » | 37 457 (ligne de 117) |
| LR17.13 | `isolation-et-lectures.md` (36 810), l. 40, mots gardés, ajout après « états de rapprochement, soldes) » | « , et celles de sa production (déclarations, échéances, révision, clôture, livrables, lettres de mission, temps passés, honoraires à facturer) (production : décision de Claude du 13/12/2026) » | 36 999 (ligne de 189) |

L'en-tête de `production-comptable-du-cabinet.md` reçoit aussi, au début des deux motifs de `paths` (l. 6 et 7), « Echeance,LettreDeMission,Honoraire,Livrable,Revision,Cloture,TempsPasse, » (72 caractères chacun), pour que ces règles se chargent avec le code de la production : 7 052 caractères au total.

## 7. Contradictions

- **C17.1 · Le temps passé et le client (maquette contre règle et cahier).** 121 dit « Interne au cabinet : le client ne voit pas le temps passé », et `cabTeam` « il ne voit jamais […] le temps passé par personne » ; `isolation-cabinets.md`, l. 48, montre « temps passé » au client dans la vue miroir, et `cahier/2` (`temps_passes`) le dit « lu aussi par le client lié » ; `equipe-du-cabinet.md`, l. 39, n'en ouvre la lecture dans le cabinet qu'au signataire et au chef de mission. Aucune règle ne dit à quel détail. **Recommandation** : Q17.1 a ; IL17.5 précise l. 48 (un total par mission et par mois) ; 121 change sa phrase (F17.8).
- **C17.2 · EDI-TDFC (cahier contre règle).** `cahier/1`, EF-M14-06 (liasse « part en EDI-TDFC » par un partenaire), EF-M08-08 (relevés d'acompte et de solde de l'impôt sur les sociétés télétransmis), et `cahier/5`, L66 (« Attend le choix de l'éditeur : partenaire EDI-TDFC (S116) ») ; `comptabilite.md`, l. 74, et `cahier/4` · R171 : PILIQI ne transmet jamais la liasse. **Recommandation** : Q17.4 a ; les règles priment ; EF-M14-06, EF-M08-08 et L66 se corrigent à la prochaine mise à jour de `cahier/1` et `cahier/5` (F17.25).
- **C17.3 · L'arrêté des comptes (règle contre loi).** `comptabilite.md`, l. 70 : « Arrêter les comptes », par qui tient la comptabilité ; C. com., L. 232-1, I : « le conseil d'administration, le directoire ou les gérants dressent l'inventaire, les comptes annuels ». **Recommandation** : Q17.7 a (deux gestes) ; la question touche une décision de l'éditeur (`cahier/4` · R99, R173) et reste ouverte ; l. 70 ne change pas sans sa réponse.
- **C17.4 · Rapprochement et clôture (cahier contre règle).** `cahier/1`, EF-M12-02, range « banques rapprochées » parmi les contrôles bloquants de la clôture ; `comptabilite.md`, l. 94 (D3 de l'étude 16) : un compte bancaire sans état justifié demande une confirmation écrite, sans bloquer. **Recommandation** : la règle prime ; R17.2 et N17.1 la suivent ; EF-M12-02 se corrige à la prochaine mise à jour de `cahier/1`.
- **C17.5 · Les natures des livrables (cahier contre règle).** `cahier/2`, `documents_remis`, n'a ni `fec` ni `comptes_annuels` parmi ses natures ; `production-comptable-du-cabinet.md`, l. 24, copie le FEC remis dans la société, et D6 les comptes annuels. **Recommandation** : les natures s'ajoutent au `cahier/2` (F17.23).
- **C17.6 · « Publier » ou « remettre » (règle contre règle, rédaction).** `equipe-du-cabinet.md`, l. 34 : le chef de mission « publie les livrables » ; `cahier/1`, EF-M15-07 (publication avec accusé de lecture) et `cahier/2` (`publiee_le`) ; `cabinets.md`, l. 38 : « Un livrable remis au client se copie dans la société ». **Recommandation** : un seul geste, « Remettre au client », qui copie le livrable et garde la date de sa première ouverture (accusé de lecture, IL17.3) ; « publie » de l. 34 se lit « remet », sans rien changer à la décision ; LR17.7 le dit.
- **C17.7 · Prélèvement des honoraires (cahier contre règle).** `cahier/1`, EF-M17-05, prévoit le « prélèvement SEPA » des honoraires ; PILIQI ne fait aucune opération de banque (`comptabilite.md`, l. 85 : « sans aucun service extérieur ni clé de banque » ; `CLAUDE.md`, rappel sur les avoirs) ; 121 et 097 disent « prélevées le 25 ». **Recommandation** : le cabinet prélève hors de PILIQI s'il le veut, et PILIQI note le paiement reçu, au mode « prélèvement » (`paiements-et-avoirs.md`, l. 16) ; EF-M17-05 se corrige (F17.13, F17.25).
- **C17.8 · Régularisation sur la CA3 en cours (règle contre doctrine).** `tva-exigible-et-regimes.md`, l. 24 (« Retard ») porte tout montant d'une période déclarée sur la CA3 en cours ; le BOFiP n'admet cette régularisation que jusqu'à 4 000 € de droits rectifiés au titre d'un exercice, au-delà une rectificative de la période (BOI-TVA-DECLA-20-20-20-10, § 240 et 245). **Recommandation** : l. 24 se garde (décision de Claude) ; la dernière phrase de LR17.1 fait proposer la rectificative au-delà du seuil ; la portée exacte du seuil va au professionnel (D1).
- **C17.9 · Tables annoncées et absentes (cahier contre cahier et règles).** `cahier/5`, L69, dit `honoraires_a_facturer` « reportés dans `cahier/2` (3.2) », où elle n'est pas ; `ca3_societe`, citée par le plan à 26 modules et par M10.36 de l'étude 10, n'y est pas non plus, alors que `declaration-de-tva.md`, l. 28, et `isolation-cabinets.md`, l. 63, copient la CA3 dans la société. **Recommandation** : les deux tables s'écrivent au `cahier/2` à sa prochaine mise à jour (F17.23, M17.59).

## 8. Sources lues

- [S1] Code général des impôts, édition de codes.droit.org du 21/11/2026, lu le 13/12/2026 : art. 53 A, 97, 175, 223, 1, 287 (texte d'avant le 01/01/2027), 1649 quater B quater, 1668, 1 et 2, 1695 quater (rédaction de la loi n° 2011-1978).
- [S2] Code de commerce, édition de codes.droit.org du 01/12/2026, lu le 13/12/2026 : L. 123-12 à L. 123-14, L. 123-22, L. 223-26, L. 225-100, L. 227-9, L. 232-1 (rédaction de la loi n° 2025-391 du 30/04/2025), L. 232-21 à L. 232-23, L. 232-25.
- [S3] Livre des procédures fiscales, édition de codes.droit.org du 27/11/2026, relu le 13/12/2026 : L. 102 B (« six ans » ; l'édition ne reprend pas la loi n° 2026-534).
- [S4] Ordonnance n° 45-2138 du 19/09/1945, version du 10/01/2022 (fichier de l'étude 14), lue le 13/12/2026 : art. 18 et 22.
- [S5] Décret n° 2012-432 du 30/03/2012, dans le code de déontologie du Conseil national de l'Ordre des experts-comptables, édition de janvier 2024 (fichier de l'étude 15), lu le 13/12/2026 : art. 150, 151, 151-1 à 151-4, 154 à 160, 163, 168.
- [S6] Décret n° 2025-483 du 30/05/2025 (assurance de la structure, attestation annuelle) : lu en résumé le 13/12/2026.
- [S7] Décret n° 2025-506 du 10/06/2025 (radiation ; art. 106, 116, 125 et 161 du décret n° 2012-432) : lu en résumé le 13/12/2026.
- [S8] BOFiP, BOI-TVA-DECLA-20-20-20-10, publié le 03/06/2015, lu en résumé le 13/12/2026 (citations courtes) : § 160, 200, 230, 240, 245, 250 ; la page ne répondait plus à une seconde lecture le même jour.
- [S9] DGFiP, cahier des charges EDI-TVA, volume II « EDI-TVA et paiement », version 1.0-2021 (juin 2021), PDF lu en entier le 13/12/2026 : introduction ; § 2.1.1.2.2 ; 2.1.3.5 « Les dépôts initiaux » ; 2.1.3.6 « Les dépôts ultérieurs » ; 2.1.4.1 (notas 1 à 4) ; 2.1.4.2.2 ; 2.1.4.2.3.3.
- [S10] impots.gouv.fr, calendrier fiscal de mai 2027, lu le 13/12/2026 : déclaration 2065 « à partir du 04 mai », délai supplémentaire de quinze jours calendaires pour les téléprocédures, relevé de solde 2572.
- [S11] Normes de l'Ordre (NP 2300, présentation des comptes, arrêté du 01/09/2016 ; norme sur la lettre de mission) : non lues dans leur texte ; résumés seulement. La forme de l'attestation et les rubriques du modèle de lettre restent au professionnel (D4, D6).
- [S12] Code des impositions sur les biens et services : non relu ici ; `outillage.md`, l. 73, et M13 de l'étude 3 en disent l'état. Les dates et les formats de cette étude viennent de [S1], [S9] et [S10] ; que le cahier des charges de 2021 vaille encore après le passage au CIBS est une question au professionnel (D2).

Non lus : Légifrance (réponse 403 à la lecture automatique) ; les autres volumes du cahier des charges EDI-TVA (formats des messages) ; les dates 2027 et 2028 des déclarations 2031 et 2035, absentes du calendrier de mai 2027 ; BOI-DJC-EXPC-20-40-20, cité par `declaration-de-tva.md`, l. 29, non relu ; les normes de l'Ordre ([S11]).

Lus aussi, sans être des sources de droit : `cahier/1`, § 12 à 21 ; `cahier/2`, partie 13 et ses tables ; `cahier/4`, S11, S15, S16, R20, R37, R99, R100, R102, R171, R173, R180 à R185, EQ1, EQ3, EQ5, EQ8 à EQ10, EQ12, R203, R220 à R224 ; `cahier/5`, § 3.9, L60 à L70 ; le plan à 26 modules (module 17) ; les études des parties 3, 10, 11, 13, 14, 15 et 16 ; les pages N13.4 et N14.4 de `en-cours/`.

## 9. Pour les pages légales du site public

À copier dans `cahier/9-site-public/pages-legales.md`.

### 9.1 Mentions légales

Rien de nouveau.

### 9.2 Politique de confidentialité

- **PC17.1 · Vos déclarations de TVA et leur paiement.** « Quand votre cabinet, inscrit à PILIQI, télétransmet votre déclaration de TVA après votre accord, PILIQI la confie, avec son paiement, à son partenaire EDI, [nom], qui la transmet à la DGFiP : il reçoit la déclaration, l'identité de votre société et le compte que vous avez choisi pour le paiement (titulaire, IBAN, BIC). PILIQI garde votre accord, la déclaration et l'accusé de la DGFiP dix ans ; votre cabinet ne lit que les quatre derniers chiffres du compte. » (D2, IL17.6)
- **PC17.2 · Votre lettre de mission.** « Quand vous signez dans PILIQI la lettre de mission de votre cabinet, PILIQI garde votre nom, la qualité que vous avez indiquée, la date et l'heure de votre signature et l'empreinte du document signé, dix ans, dans votre société et dans le dossier de votre cabinet. » (D4, IL17.2)
- **PC17.3 · Le temps et les honoraires de votre cabinet.** « Le temps que l'équipe de votre cabinet passe sur votre dossier est une donnée de votre cabinet : vous en lisez le total par mission et par mois, jamais le détail par personne. » (Q17.1 a, IL17.5)

### 9.3 Conditions générales d'utilisation

- **CG17.1 · Paiement des impôts.** « PILIQI ne paie aucun impôt et ne déplace aucun fonds : la DGFiP prélève la TVA due, à l'échéance, sur le compte que votre société a déclaré dans son espace professionnel, par le mandat de prélèvement qu'elle a signé avec sa banque. La société s'assure que ce compte est déclaré et approvisionné. » (D2)
- **CG17.2 · Déclarations annuelles et comptes.** « PILIQI ne transmet ni la liasse fiscale, ni la déclaration 2035, ni les comptes annuels au greffe : la société ou son expert-comptable les dépose, puis peut en noter le dépôt dans PILIQI. Les dates d'échéance affichées viennent du calendrier fiscal publié ; une date pas encore publiée est marquée « à confirmer ». » (D3, D6, Q17.4 a)
- **CG17.3 · Honoraires du cabinet.** « Les honoraires d'un cabinet se règlent entre lui et son client ; dans PILIQI, aucun accès, aucune remise de document ni la fin d'un lien ne dépend de leur paiement. » (D5 ; `cabinets.md`, l. 90)

### 9.4 Cookies et traceurs

Rien de nouveau.

## 10. Pour les pages de présentation du site public

À copier dans `cahier/9-site-public/`, page « Pour les cabinets » et page « Votre expert-comptable ».

- Pour les cabinets : « La TVA de vos clients, préparée dans leur dossier, acceptée par eux en un geste, télétransmise avec son paiement. »
- Pour les cabinets : « La révision par cycles, visée à trois niveaux ; la clôture quand chaque contrôle est vert. »
- Pour les cabinets : « Les échéances de tous vos dossiers, mois par mois, d'après le calendrier fiscal publié. »
- Pour les cabinets : « Une lettre de mission signée des deux côtés dans PILIQI ; rien ne part sans elle. »
- Pour les cabinets : « Vos honoraires facturés depuis la lettre de mission, dans votre propre établissement, comme toute facture. »
- Pour les sociétés : « Votre cabinet vous envoie chaque déclaration de TVA pour accord ; vous choisissez le compte qui la paiera. »
- Pour les sociétés : « Les comptes, la liasse et le FEC que votre cabinet vous remet restent chez vous, même après la fin du lien. »
- À ne pas écrire : « télétransmise par PILIQI » pour la liasse, la 2035 ou les comptes ; « prélevé automatiquement » ; « calculé en direct » ; « contrôles relancés à chaque écriture » ; ni rien qui laisse croire que PILIQI paie un impôt, prélève des honoraires ou dépose au greffe (C17.2, C17.7, F17.3, F17.7).
