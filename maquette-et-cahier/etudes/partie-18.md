# Étude de complétude · partie 18 : autres missions du cabinet (M19 à M25) : paie, juridique, conseil, patrimoine

Faite le 13/12/2026 sur la maquette de la branche `claude/sauvegarde-maquette-cahier` (commit def05b5a, lue sans rien modifier) et sur les règles du dépôt au commit f3d7815c. Les numéros de ligne et les tailles des règles sont ceux de ce commit ; les lignes que les études 16 et 17 proposent sans qu'elles soient encore écrites sont comptées dans les tailles « après » (section 6, « Lignes de règle à écrire »).

Lu pour l'étude :

- les écrans de la partie (`PARTIES-ET-ECRANS.md`) :
  - liste des 229, espace du cabinet, tous « (d) à moderniser » : « Conseil et IS » 120, 132, 153, 167, 181, 194 ; « Paie et DSN » 222 ; « Juridique » des dossiers 223 à 228 ; « Juridique » du portefeuille 229 ;
  - liste des 229, espace de la société, « (c) maquette unique, gardé tel quel » : 084 « Rémunérations » et 085 « Associés et dividendes » (« Finances ») ; 095 « Paie » et 096 « Juridique » (« Mon cabinet ») ;
  - liste des 86 : 080 (jumeau de 222), 081 (229), 082 à 086 (223 à 226 et 228 ; 227 n'y a pas de jumeau), déjà « (d) » ; 036, 037, 047 et 048, jumeaux de 084, 085, 095 et 096 (mêmes adresses) ;
  - 094 « Déclarations » et 097 « Mission et honoraires », que le plan à 26 modules citait au module 18 (`mcDecl`, `mcMission`), sont en partie 17 (points discutés D12 et D13) : non repris ;
- les images vues : `cabinet/120-atelier-morel-conseil-et-is.webp`, `cabinet/132-hotel-des-tilleuls-conseil-et-is.webp`, `cabinet/222-atelier-morel-paie-et-dsn.webp`, `cabinet/223-atelier-morel-juridique.webp`, `cabinet/224-hotel-des-tilleuls-juridique.webp`, `cabinet/226-mobile-express-juridique.webp`, `cabinet/229-juridique.webp`, `societe/084-remunerations.webp`, `societe/085-associes-et-dividendes.webp`, `societe/096-juridique.webp`. `societe/095-paie.webp` est un fichier vide (0 octet) : l'écran se juge sur son code (`mcPaie`) (F18.1). Les images 153, 167, 181, 194, 225, 227 et 228 ne sont pas ouvertes : elles se jugent sur leurs jumelles (mêmes fonctions `tConseil` et `tJurD`, autres données). 080 à 086, 036, 037, 047 et 048 de la liste des 86 n'ont pas d'image propre (les fichiers `080-…` à `086-…` de `modeles/ecrans/societe/` et `036-…`, `037-…`, `047-…`, `048-…` de `modeles/ecrans/etablissement/` sont ceux de la liste des 229) : elles se jugent sur leurs jumelles ;
- le code, lu par fonction :
  - `maquette/demo/app-cab2.js` : `bulTable`, `decBuls`, `varsTable`, `tPaie`, `paieDec`, `A.dsn`, `A.paiecalc`, `A.paiepub`, `A.paierel` (l. 225 à 273) ; `tJurD`, `A.agprog`, `F.agprog` (l. 275 à 296) ; `isEst`, `isTxt`, `isRes`, `tConseil`, `I.iscalc`, `F.ispub` (l. 298 à 345) ;
  - `app-core.js` : `RIGHTS`, `can`, `DOS['0427']` (missions et équipe), partages du lien `S.L`, `S.paie`, `bulletin()`, `paieTot()`, `paieLines`, `isCalc` (l. 299), `echeancesBase`, entrées de l'« À faire » (l. 495 à 510) ;
  - `app-cab.js` : `RK` et `cabTeam` (l. 156), `cabParams`, `JUR` (l. 188), `cabJur` (l. 192), `dosTabsBase` (l. 205 à 225) ;
  - `app-fin2.js` : `JUR` complété (l. 13), `dosTabs`, `DOSV`, `MIR_T` (l. 192 à 202), `pgImpots`, `pgRemu`, `pgAssoc` (l. 445 à 470) ;
  - `app-soc.js` : `varsForm`, `mcPaie`, `F.vars` (l. 370 à 395), `mcJur` (l. 397), `WHO` ;
- `cahier/1` : § 23 à 29 (M19 à M25 ; la consigne disait § 12 à 21, qui sont M08 à M17), § 20 (M16), RG-DR-09 (l. 123), l. 287 (bandeau « Accès réservé »), ENF-23 ; `cahier/2` : `partie-15-autres-missions-du-cabinet.md` et les tables `salaries`, `contrats_travail`, `variables_paie`, `bulletins_paie`, `lignes_bulletin`, `declarations_sociales`, `associes`, `operations_juridiques`, `registres_juridiques`, `mouvements_titres`, `formalites`, `travaux_conseil`, `foyers_fiscaux`, `membres_foyer`, `revenus_foyer`, `beneficiaires_effectifs`, `parametres_paie`, `conventions_collectives`, `documents_remis`, `echeances_dossier`, `referentiel_autorisations_societe`, `referentiel_partages_dossier`, et l'index (« Écarts sans décision », point 2) ; `cahier/4` : EQ8, l'entrée du gestionnaire de paie (l. 1975 à 1997), R99, R171, R173, R180 à R185, R220 à R224 ; `cahier/5` : § 3.10, L71 à L77, « Écarts sans décision », point 2 ; le plan à 26 modules (module 18, `PLAN-BASE-DANS-LE-NAVIGATEUR.md` de la branche `claude/sauvegarde-modules-etapes`, copie de travail `etude-p18/plan-26-branche.md`, l. 3112 à 3175, identique à `etude-p17/plan-26.md`) ;
- les règles, lues en entier : `CLAUDE.md`, `cabinets.md`, `equipe-du-cabinet.md`, `isolation-cabinets.md`, `echanges-cabinet-client.md`, `production-comptable-du-cabinet.md` ; par recherche ciblée (paie, DSN, juridique, dividendes, impôt sur les sociétés, rémunération, foyer, associés, approbation, salariés) : `comptes-et-equipe.md` (l. 64 à 69), `comptabilite.md` (l. 14 à 19, 96 et 97), `isolation-et-lectures.md` (l. 30, 36 à 42), `charges-et-tva.md`, `societe-et-etablissements.md` (l. 63), `emails-audit-fichiers.md` (l. 37), `caisse-et-clotures.md`, `paiements-et-avoirs.md` (l. 99), `tableau-de-bord.md` (l. 42 à 46), `developpement.md` (l. 41 à 81), `ecrans.md` (l. 60), `declaration-de-tva.md`, `tva-exigible-et-regimes.md`, `connexion-et-securite.md`, `inscription-et-verification.md`, `nouveau-piliqi.md`, `organisation-du-travail.md` ;
- l'origine des lignes qui touchent la paie et le foyer fiscal : `git log -S` sur le dépôt des règles. « Chaque télétransmission et chaque dépôt de DSN du dossier se fait au titre de son mandat » (`equipe-du-cabinet.md`, l. 30) et « Paie et foyer fiscal du dirigeant : côté société, ils se lisent par le propriétaire et par les comptes à qui il coche l'autorisation de société « Paie » » (`comptes-et-equipe.md`, l. 69) viennent du commit a1de4c1f du 08/12/2026, « Règles des cabinets, des comptes et de l'isolation mises d'accord avec le nouveau PILIQI », sous « Équipe du cabinet (décision du 07/12/2026) » et sans mention « décision de Claude » : ce sont des décisions de l'éditeur ;
- les études des parties 2 à 17, par recherche ciblée, et en particulier 10 (Q10.3, E10.5, F10.12), 13 (D4, M13.3, M13.7, M13.24, M13.36, F13.9, F13.10), 14 (tableau de parité, l. 95 ; N14.3), 15 (D1, D2, E15.3), 16 (D1, Q16.1, Q16.2) et 17 (D3, D4, D6, Q17.2, Q17.7, F17.5, F17.23, IL17.3, IL17.4, LR17.5 à LR17.14), citées sans les refaire ; les `LISEZMOI.md` de `en-cours/images-module-13/` à `images-module-16/`.

Cinq décisions de l'éditeur s'appliquent à toute l'étude :

- 10/12/2026, confirmée le 13/12/2026 : les écrans de l'espace du cabinet se modernisent, au style des écrans nouveaux (`ecrans.md`), avec toutes leurs fonctionnalités et ce qui leur manque. Ici : les six onglets « Conseil et IS », « Paie et DSN », les six onglets « Juridique » et 229.
- 13/12/2026 : les écrans de l'espace de la société venus avec la maquette unique se gardent tels quels (ici 084, 085, 095, 096) et ne se complètent que de ce qu'une règle exige, à leur aspect, sans rien en retirer ni en changer sans une règle qui l'exige.
- 12/12/2026, écrite dans `cabinets.md`, l. 15 : le cabinet lié et l'expert-comptable déclaré ont les mêmes droits sur la société ; seule leur place change. Le tableau 2.1 vérifie chaque geste de la partie : paie, juridique, conseil, impôt sur les sociétés, rémunération, dividendes, patrimoine.
- Paie et foyer fiscal : côté société, le propriétaire et les comptes qui ont l'autorisation « Paie » (`comptes-et-equipe.md`, l. 69) ; côté cabinet, les rôles que désigne `cabinets.md` (`equipe-du-cabinet.md`, l. 38 et 40) ; un échange « Paie » suit `echanges-cabinet-client.md`, l. 21.
- 13/12/2026 : l'éditeur n'est jamais obligé de répondre ; l'option a de chaque question s'applique sans réponse. Une recommandation ne remplace jamais une décision de l'éditeur déjà écrite : une question qui la touche reste ouverte, et l'étude le dit (Q18.2, Q18.4). Q16.1, Q16.2 et Q17.7 restent ouvertes : rien ici ne se bâtit sur leur option a.

Repères utilisés dans tout le texte :

- M18.1 à M18.59 : manques ;
- D1 à D7 : décisions de droit de cette étude, à numéroter dans `cahier/4` par le coordinateur ; « cahier/4 · EQ8 » : une entrée existante ; « D3 de l'étude de la partie 17 » : un repère d'une autre étude ;
- Q18.1 à Q18.6 : questions pour l'éditeur ;
- R18.1 à R18.4 : écrans existants de l'espace du cabinet, modernisés ; E18.1 à E18.4 : écrans existants de l'espace de la société, gardés et complétés ; N18.1 à N18.7 : écrans nouveaux ; F18.1 à F18.24 : défauts ;
- IL18.1 à IL18.4 : lignes d'isolation ; LR18.1 à LR18.13 : lignes de règle ;
- C18.1 à C18.8 : contradictions ;
- [S1] à [S13] : sources (section 8) ; PC18.n et CG18.n : lignes pour les pages légales (section 9).

« Société » désigne l'entreprise inscrite à PILIQI, « établissement » chacun de ses SIRET ; « client », la société qu'un cabinet suit ; « dossier », sa fiche de travail dans le cabinet. « Comptable » désigne le cabinet lié ou l'expert-comptable déclaré. « Pièces de paie » désigne les bulletins, le journal de paie, la DSN et son compte rendu ; « vie sociale », l'approbation des comptes, les décisions des associés et les distributions.

### Ce que couvrent M19 à M25

Définitions de `cahier/1` (§ 23 à 29), reprises par le plan à 26 modules (module 18) et par `cahier/5` (§ 3.10, L71 à L77). La partie 18 couvre aussi la suite de M16 (approbation et dépôt au greffe), dont l'étude 17 a tranché le dépôt (D6).

| Mission | Ce qu'elle fait (`cahier/1`, phrase d'ouverture citée) | Exigences | Lot (`cahier/5`) | Écrans de la maquette | Code |
|---|---|---|---|---|---|
| M19 · Social et paie | « Le cabinet établit la paie de ses clients dans Piliqi : bulletins, DSN, embauches et départs. Les écritures de paie arrivent seules dans la comptabilité du dossier, et la société voit tout en lecture. » | E-M19-01 à 04 ; EF-M19-01 à 14 (02 calcul, 03 paramètres, 04 variables, 05 coffre-fort, 06 DSN au 5 ou au 15, 07 DSN événementielles, 08 DPAE et registre unique du personnel, 09 documents de sortie, 10 journal de paie, 11 dette de congés payés, 12 cohérence, 13 aides, 14 contrôle Urssaf) ; RG-M19-01 à 05 (02 double des bulletins cinq ans, 03 confidentialité, 04 nets égaux aux virements) ; R30, R31 | L71 (« Attend le choix de l'éditeur : dépôt des DSN et DPAE sur net-entreprises.fr, coffre-fort électronique du salarié, import des logiciels de paie ») | 222 (080), 095 (047), 084 (036) | `tPaie`, `mcPaie`, `pgRemu` |
| M20 · Juridique des sociétés | « Piliqi prépare les actes de la vie de la société, de la création à la dissolution, et dépose les formalités sur le guichet unique, obligatoire depuis le 1er janvier 2023. » | E-M20-01 à 03 ; EF-M20-01 à 11 (05 bénéficiaires effectifs, 07 guichet unique, 08 registres, 09 signature, 10 écriture proposée) ; RG-M20-01 à 03 ; R32 | L72 (attend le guichet unique, les supports d'annonces légales, la signature eIDAS) | 223 à 228 (082 à 086), 229 (081), 096 (048), 085 (037) | `tJurD`, `cabJur`, `mcJur`, `pgAssoc` |
| M21 · Conseil, prévisionnel et pilotage | « Les outils de conseil réutilisent la comptabilité du dossier : prévisionnel, simulations, tableaux de bord, dossiers de financement et d'évaluation, publiés dans l'espace société. » | EF-M21-01 à 10 (04 rémunération du dirigeant) ; RG-M21-01 à 03 ; R33 | L73 | 120, 132, 153, 167, 181, 194 | `tConseil`, `isEst`, `isCalc` |
| M22 · Fiscalité personnelle du dirigeant | « Le cabinet prépare la déclaration de revenus du dirigeant à partir de ce que Piliqi sait déjà : rémunération et dividendes versés par la société, résultats des autres activités suivies par le cabinet, revenus fonciers. » | EF-M22-01 à 10 (07 transmission « à confirmer », 09 IFI) ; RG-M22-01 à 03 ; R34 | L74 (« Ma déclaration de revenus » pour le seul dirigeant) | aucun | — |
| M23 · Missions particulières | « Au-delà des comptes annuels, le cabinet signe des attestations, conduit des missions d'assurance et assiste ses clients pendant un contrôle. Chaque mission a sa lettre de mission, son dossier de travail et son rapport. » | EF-M23-01 à 07 ; RG-M23-01 à 03 ; R35 | L75 | aucun | — |
| M24 · Secteurs particuliers | « Chaque dossier choisit son référentiel comptable ; Piliqi adapte alors le plan de comptes, les écrans, les états et les déclarations. » | EF-M24-01 à 06 (BNC, SCI, LMNP, associations, agricole, groupes) ; R36 | L76 | aucun (138, 2035, en partie 17) | — |
| M25 · Déclarations complémentaires | « Piliqi détecte, dossier par dossier, les déclarations moins courantes qui le concernent, les prépare depuis la comptabilité ou la paie et les place dans l'échéancier. » | EF-M25-01 à 04 (IFU 2561, 2777, DEB et EMEBI, taxes sur les véhicules, taxe sur les salaires 2502, CIR 2069-A ; 03 transmettre) ; RG-M25-01 et 02 ; R37 | L77 (attend le partenaire EDI et le portail de la douane) | aucun (085 pour la 2777) | — |

Le plan à 26 modules range ces missions au module 18 : 22 tables, le lot LP-50, les gestes `bulletin.calculer`, `bulletin.valider`, `dsn.deposer`, `operation_juridique.creer`, `registre.inscrire`, `mouvement_titres.inscrire`, `formalite.deposer`, `conseil.travail`, `foyer.creer`, `foyer.revenu`, `bien.ajouter`, les déclencheurs `variables_paie_d_un_lien_actif` et `foyers_fiscaux_d_un_dossier_foyer`, AM-11 (dividendes par associé, 2777, IFU ; dirigeant non salarié) et des tests de lecture de la paie par rôle. Aucune règle de `.claude/rules/` ne reprend ce périmètre : seules y sont écrites la télétransmission et le dépôt de la DSN au titre du mandat du signataire, la lecture de la paie et du juridique par rôle et par partage, et les échanges « Paie ».

## 1. En bref

- **La paie, d'abord : PILIQI ne calcule aucun bulletin d'après les règles en place, et son dépôt de la DSN est écrit sans canal.** Aucune règle ne dit que PILIQI calcule des bulletins ; `cahier/1` (M19) et le plan le prévoient, `cahier/5` (L71) laisse le choix à l'éditeur. Le dépôt de la DSN, lui, est écrit : « chaque dépôt de DSN du dossier se fait au titre de [l]e mandat [du signataire] et enregistre son nom ; sans signataire valable, rien ne part » (`equipe-du-cabinet.md`, l. 30, décision de l'éditeur du 07/12/2026), et seul un cabinet lié télétransmet « la CA3 et [l]a DSN » (`cabinets.md`, l. 16, décision de Claude) ; mais aucun partenaire DSN n'est choisi et PILIQI ne reçoit jamais d'identifiant net-entreprises.fr (l. 31). D'où deux questions : Q18.1 (calcul des bulletins), option a recommandée et appliquée : **PILIQI reçoit et range les pièces de paie produites ailleurs, en garde les montants par salarié repris du journal de paie, les totaux et l'écriture de paie, recueille les variables par les échanges « Paie »** ; Q18.2 (dépôt de la DSN), **qui reste ouverte** parce qu'elle touche l. 30 : rien ne se bâtit sur son option a, et les écrans ne dessinent que ce qui vaut dans toutes ses options (l'état de chaque DSN, « Noter le dépôt »).
- **Manques : 59** (section 3) : 12 de droit, 11 besoins des professionnels, 20 écrans et états, 9 d'isolation, 4 de vitesse, 3 pour le lot du code.
- **Sept décisions de droit (section 4)** :
  - D1 : les pièces de paie sont des pièces de la société, gardées dix ans (le double des bulletins jamais moins de cinq ans), jamais remises aux salariés par PILIQI, sans motif médical d'absence ;
  - D2 : DSN due le 5 ou le 15, reportée au jour ouvrable suivant ; états « à déposer », « déposée », « rejetée » ; dépôt noté ; les organismes prélèvent, PILIQI ne paie rien ;
  - D3 : approbation dans les six mois (SARL, SA, associé unique), selon les statuts pour une autre SAS ; le dépôt vaut approbation quand l'associé unique dirige seul ; registres légaux et signature des procès-verbaux hors de PILIQI ;
  - D4 : dividendes notés avec leur décision et leur mise en paiement (neuf mois au plus après la clôture) ; 2777 avant le 15 du mois suivant, IFU avant le 15 février, rappelés, jamais calculés ; avertissement sur les dividendes d'un dirigeant travailleur indépendant ;
  - D5 : l'estimation de l'impôt sur les sociétés est un travail du comptable : conditions du taux réduit confirmées, dispense d'acompte seulement si les acomptes couvrent l'impôt ; remise à la société, jamais calculée pour elle ;
  - D6 : un onglet de mission s'ouvre par le rôle, le partage et la mission de la lettre signée ; avertissement pour une mission juridique ou de conseil sans mission comptable (ordonnance n° 45-2138, art. 22, 2°) ;
  - D7 : le foyer fiscal d'un dirigeant se lit par l'équipe de son dossier et le propriétaire du cabinet, chaque consultation tracée ; ni impôt sur le revenu, ni IFI, ni télétransmission.
- **Six questions (section 5)**, l'option a recommandée : Q18.1 calcul des bulletins ; Q18.2 dépôt de la DSN (**reste ouverte**) ; Q18.3 où vivent la paie et la vie sociale de la société (lignes de la société) ; Q18.4 qui lit le foyer fiscal dans la société (**reste ouverte**, `comptes-et-equipe.md`, l. 69) ; Q18.5 ce que PILIQI tient du foyer fiscal et du patrimoine ; Q18.6 conseil et missions M23 à M25.
- **Écrans (section 6)** : 4 entrées à moderniser pour 14 écrans du cabinet (R18.1 « Conseil et IS » ×6, R18.2 « Paie et DSN », R18.3 « Juridique » ×6, R18.4 portefeuille juridique) ; 4 écrans de la société gardés et complétés (E18.1 095, E18.2 096, E18.3 084, E18.4 085) ; 7 écrans nouveaux (N18.1 à N18.7, dont N18.5 et N18.6 pour l'expert-comptable déclaré) ; 24 défauts (F18.1 à F18.24), dont l'image vide de 095, les bulletins nominatifs montrés au chef de mission (222), les onglets ouverts par une matrice de droits globale et non par les rôles, les partages et la lettre de mission, le dossier 0655 montré à un juriste qui n'y a pas de rôle (229), le taux réduit appliqué sans ses conditions et l'impôt sur les sociétés estimé pour la société (`pgImpots`).
- **Huit contradictions (section 7)**, dont C18.1 (`cahier/1` et le plan calculent la paie, `cahier/5` attend l'éditeur), C18.2 (dépôt de la DSN écrit sans canal), C18.4 (foyer fiscal lu par les comptes « Paie ») et C18.5 (exemple R37 de `cahier/5` sans les prélèvements sociaux de la 2777).
- **Parité** : avant cette étude, l'expert-comptable déclaré n'a aucune page pour la paie, la vie sociale, la rémunération ni les dividendes : 095 et 096 sont dans « Mon cabinet », qui n'existe qu'avec un cabinet lié, et 084 et 085 ne sont pas dans ses pages (`cabinets.md`, l. 98). Q18.3 a met la paie et la vie sociale sur les lignes de la société, où le cabinet lié écrit par le lien et l'expert-comptable déclaré dans l'espace de la société (N18.5, N18.6, LR18.8). Restent des différences voulues : la production (conseil, actes préparés, foyer fiscal) n'existe qu'avec un cabinet lié (`cabinets.md`, l. 16).
- **Isolation** : aucune table de la partie 15 du `cahier/2` n'a d'uuid ; 229 liste le dossier 0655 à un juriste qui n'y a pas de rôle, contre `isolation-et-lectures.md`, l. 39 ; 222 montre les données des salariés au chef de mission ; `documents_remis` laisse lire un bulletin remis à tout compte qui lit « Mon cabinet » ; l'autorisation « Paie » n'est bornée à aucune portée d'établissements (M18.52). Quatre lignes d'isolation (IL18.1 à IL18.4).
- **Vitesse** : une table de totaux manque, `totaux_paie_mois` ; les compteurs juridiques lisent `echeances_dossier` (D3 de l'étude 17), dont les natures s'étendent (2777, IFU, distribution) ; aucun compteur ne parcourt les bulletins.
- **Taille des règles** : les décisions de la partie vont dans un fichier nouveau, `missions-du-cabinet.md` (6 577 caractères avec son en-tête et ses `paths`), parce que `cabinets.md` est à 37 457 après l'étude 17 ; la ligne du tableau de `CLAUDE.md` est à écrire avec lui. Les autres fichiers touchés restent sous 40 000 : `cabinets.md` 37 705, `isolation-cabinets.md` 22 278, `comptabilite.md` 29 993, `developpement.md` 23 008, `tableau-de-bord.md` 17 862, `comptes-et-equipe.md` 25 911.

## 2. Ce qui est complet

### 2.1 Qui fait quoi, et où : le cabinet lié et l'expert-comptable déclaré, geste par geste

Les droits sur la société sont les mêmes (`cabinets.md`, l. 15). Dans le cabinet, les rôles du dossier partagent ces droits entre les membres (`equipe-du-cabinet.md`, l. 38 à 40 : gestionnaire de paie et signataire pour la paie, juriste et signataire pour le juridique) ; l'expert-comptable déclaré n'a pas de rôles, et toutes ses personnes lisent ce que ses partages ouvrent (`cabinets.md`, l. 37 et 98). « Mêmes données » veut dire : les mêmes lignes de la société, lues ou écrites de la même façon.

| Geste | Cabinet lié (espace du cabinet, dossier du client) | Expert-comptable déclaré (espace de la société) | Mêmes données, même façon ? |
|---|---|---|---|
| Recueillir les variables de paie | échange « Paie » du dossier, lu et écrit par le gestionnaire de paie et le signataire ; le propriétaire du client répond depuis 095 (`echanges-cabinet-client.md`, l. 21) | échange « Paie » de la déclaration, dans l'espace de la société (même règle) | Oui : mêmes tables d'échanges, même marque « Paie » (D2 de l'étude 15) |
| Calculer les bulletins | 222, « Calculer les bulletins » (`A.paiecalc`) ; aucune règle | rien | **Non** : Q18.1 ; avec l'option a, ni l'un ni l'autre ne calcule dans PILIQI |
| Déposer les pièces de paie | 222, « Publier » (`A.paiepub`), données du cabinet copiées dans `documents_remis` (`cahier/2`) | aucune page : 084 n'a pas de dépôt et n'est pas dans ses pages (`cabinets.md`, l. 98) | **Non** : Q18.3 a, N18.1, N18.5, LR18.8 |
| Comptabiliser la paie | `paieLines` passe l'écriture de paie (641100, 645100, 645300, 421000, 431000, 437100, 442100) | comptabilité de la société (N11.x de l'étude 11) | Oui en « Tenue dans PILIQI » : écriture saisie avec sa pièce (D1 de l'étude 16, Q16.1 ouverte : rien ne se bâtit sur son option a) |
| Déposer la DSN | 222, « Déposer la DSN » ; `equipe-du-cabinet.md`, l. 30 : au titre du mandat du signataire | hors de PILIQI, et rien pour le noter | Télétransmission : différence voulue (`cabinets.md`, l. 16) ; **note du dépôt : non**, N18.2 ; Q18.2 ouverte |
| Lire la paie | gestionnaire de paie et signataire ; le propriétaire du cabinet hors les données personnelles des salariés (`equipe-du-cabinet.md`, l. 38 et 40) | toutes ses personnes, sous le partage « paie » (`cabinets.md`, l. 37) | Oui sur les données ; la répartition par rôles n'existe que dans le cabinet (voulue) |
| Programmer l'approbation des comptes | 223, « Programmer » (`A.agprog`), juriste | rien | **Non** : D3, N18.6 |
| Préparer et faire signer la décision des associés | « Ordre du jour préparé automatiquement » (`A.agprog`) ; 096 : « vous signez en ligne » | rien | **Non** : D3 (la décision signée se dépose ; ni registre ni signature dans PILIQI), N18.3, N18.6 |
| Noter le dépôt des comptes au greffe | D6 et N17.2 de l'étude 17 | « Impôts et taxes » (Q17.2 a, N17.10 de l'étude 17) | Oui (étude 17) |
| Tenir la liste des associés et le capital | « Fiche juridique » de 223, lue dans `JUR`, donnée du cabinet | 085 ne s'ouvre qu'avec les finances (`sc.fin`) et n'est pas dans ses pages | **Non** : Q18.3 a, E18.4, N18.6 |
| Noter une distribution, la 2777 et l'IFU | « Affectation du résultat » en texte (223, 224) | rien | **Non** : D4, N18.3 |
| Estimer l'impôt sur les sociétés et ses acomptes | 120, « Publier dans l'espace du client » | rien ; « Impôts et taxes » s'ajoute à ses pages par Q17.2 a de l'étude 17 | **Non** aujourd'hui ; oui avec D5 et LR18.12 : la même ligne « Estimation de … » dans « Impôts et taxes » |
| Conseiller (pistes de rémunération et de dividendes, prévisionnel) | 120, « Pistes pour 2028 » | rien | Différence voulue : production du cabinet (`cabinets.md`, l. 16 et 38) ; Q18.6 |
| Tenir le foyer fiscal du dirigeant | dossier foyer, avec sa propre équipe (`equipe-du-cabinet.md`, l. 51) | rien | Différence voulue : il n'a pas d'espace de cabinet ; D7, Q18.5 |
| Lire la rémunération du dirigeant et la masse salariale | 222 et la comptabilité du dossier | 084 n'est pas dans ses pages | **Non** : E18.3, LR18.8 |

### 2.2 Ce qui est décidé

| Point | Règle | Maquette | Ce qui manque |
|---|---|---|---|
| Rôles gestionnaire de paie et juriste, qui s'ajoutent aux autres | `equipe-du-cabinet.md`, l. 25 et 38 | `RIGHTS` donne `paie` et `jur` par personne, pour tout le cabinet | Les onglets suivent la matrice, pas les rôles du dossier (F18.3) |
| Le signataire lit la paie et le juridique de son dossier | l. 38 | Claire D. a `paie` et `jur` à 2 | — |
| Le propriétaire du cabinet lit tout, hors les données personnelles des salariés, chaque consultation tracée | l. 40 ; `emails-audit-fichiers.md`, l. 37 | aucune différence entre totaux et bulletins | F18.2, R18.2 |
| Partages « paie » et « juridique » du client | `cabinets.md`, l. 37 ; `isolation-cabinets.md`, l. 27 | `S.L` : 0427 paie 1 et jur 1 ; 0512 paie 0 et jur 1 | Les onglets ne lisent pas les partages (F18.3) ; état « partage fermé » non dessiné |
| Échanges « Paie » | `echanges-cabinet-client.md`, l. 21 ; `isolation-et-lectures.md`, l. 39 ; `isolation-cabinets.md`, l. 51 | `F.vars` envoie les variables à « Sarah V. » ; E15.3 « 090 fil Paie » dessiné | Les variables du mois comme échange « Paie » (N18.4) |
| Autorisation de société « Paie » | `comptes-et-equipe.md`, l. 65, 67, 69 ; `referentiel_autorisations_societe` (`societe.paie`) | 095 au seul propriétaire ; 084 sous `sc.fin` | 084 aux finances et à « Paie » à la fois, et « Paie » bornée à la portée d'établissements du compte (F18.12, M18.52, LR18.9, LR18.13) |
| DSN au titre du mandat du signataire, sans identifiant net-entreprises | `equipe-du-cabinet.md`, l. 30 et 31 ; `cabinets.md`, l. 16 | « Dépôt réservé à Sarah V. et Claire D. » | Canal : Q18.2 ouverte |
| Sous-traitance de la paie (RGPD, art. 28) | `equipe-du-cabinet.md`, l. 59 ; D4 de l'étude 13 ; D4 de l'étude 17 (clauses dans la lettre de mission) | — | Ce que la société garde à la fin du lien n'est pas écrit (D4, point 5, de l'étude 13 n'est pas passé dans les règles) : IL18.4 |
| Pas d'estimation de l'impôt sur les sociétés par PILIQI pour la société | `comptabilite.md`, l. 97 ; D3 de l'étude 17 | `pgImpots` l'estime | F18.8 (F10.12 de l'étude 10) ; D5 |
| Dépôt des comptes noté, jamais fait par PILIQI | D6 de l'étude 17 | 096 : « dépose les comptes au greffe » | F18.10 |
| Échéances d'approbation et de dépôt dans `echeances_dossier` | D3 de l'étude 17 | `echeancesBase` (approbation au 30/06/2028) | Natures 2777, IFU, distribution (M18.54) |

## 3. Ce qui manque

Chaque manque dit où il se règle : décision de droit (D), question (Q), écran (R, E, N), défaut (F), ligne de règle (LR), d'isolation (IL) ou de base.

### 3.1 Droit

- **M18.1 · Le calcul des bulletins.** Aucune règle ne dit que PILIQI calcule une paie. `cahier/1` (M19, EF-M19-02 et 03 : calcul, paramètres, conventions collectives) et le plan (`bulletin.calculer`, « bulletin juste au centime ») le prévoient ; `cahier/5`, L71, laisse le choix à l'éditeur. Un moteur de paie suit chaque mois les taux, les plafonds, les conventions collectives et les cahiers techniques de la DSN ; une erreur touche le salaire d'une personne. → Q18.1, C18.1.
- **M18.2 · Le dépôt de la DSN.** `equipe-du-cabinet.md`, l. 30 (décision de l'éditeur du 07/12/2026), le fait partir « au titre de son mandat » ; `cabinets.md`, l. 16, réserve la télétransmission de « la CA3 et de la DSN » au cabinet lié ; aucun partenaire n'est choisi (`cahier/5`, L71) et PILIQI ne reçoit aucun identifiant net-entreprises.fr (l. 31). Le cabinet qui dépose pour son client est son « tiers déclarant », choisi par l'employeur, et sa mission est « réputée accomplie » par son premier dépôt (code de la sécurité sociale, R. 133-43) [S3]. → Q18.2 (reste ouverte), C18.2.
- **M18.3 · Les dates de la DSN.** Aucune règle. La DSN d'un mois est due « au plus tard aux dates mentionnées à l'article R. 243-6 » : le 5 du mois suivant pour un employeur d'au moins cinquante salariés qui paie dans le mois du travail, le 15 sinon ; un délai qui expire un jour férié ou non ouvré est « prorogé jusqu'au jour ouvrable suivant » ; elle se dépose chaque mois « même si aucune rémunération n'a été versée », jusqu'à la radiation du compte ; la fin d'un contrat et certains arrêts de travail se déclarent dans un délai d'au plus cinq jours ouvrés (R. 133-14, I et II ; R. 243-6, II) [S3]. La maquette porte la DSN de décembre au 17/01/2028 : le 15/01/2028 est un samedi, la date est juste. → D2.
- **M18.4 · Le bulletin et ce que l'employeur en garde.** L'employeur remet le bulletin ; sa remise électronique doit garantir « l'intégrité, la disponibilité pendant une durée fixée par décret et la confidentialité » et son accès par le compte personnel d'activité (C. trav., L. 3243-2) ; il en garde un double cinq ans (L. 3243-4) ; ses mentions sont fixées par R. 3243-1 [S4]. 095 dit « Vos salariés les reçoivent dans leur coffre-fort numérique » : PILIQI n'a ni coffre-fort ni lien avec le compte personnel d'activité. → D1, F18.9.
- **M18.5 · Les données sensibles de la paie.** Une absence pour maladie ou accident du travail touche la santé (RGPD, art. 9, lu en résumé ; l'art. 88 laisse au droit national le traitement des données des salariés). Les variables de 095 (« Absences (jours) ») n'en disent pas la nature ; aucune règle ne borne ce qui s'y écrit. → D1.
- **M18.6 · Le délai d'approbation selon la forme.** D3 de l'étude 17 écrit « six mois de la clôture (selon les statuts pour une SAS) ». Lu en plus : L. 227-1 écarte, pour la SAS, les art. L. 225-17 à L. 225-102, donc L. 225-100 ; pour une SAS ou une SARL à associé unique, l'approbation est due dans les six mois, et le dépôt au greffe des comptes signés dans ce délai « vaut approbation » quand l'associé unique, personne physique, est le seul gérant ou le président (L. 223-31, L. 227-9) [S2]. 0633 (SAS, associé unique) et 0655 (SARL, associé unique) sont dans ce cas. → D3.
- **M18.7 · Procès-verbaux et registres.** Le procès-verbal d'une assemblée porte des mentions fixées (R. 223-24 pour la SARL, R. 225-106 pour la SA) ; il s'établit sur un registre coté et paraphé, ou sous forme électronique avec « une signature électronique qui respecte au moins les exigences relatives à une signature électronique avancée » et un horodatage « offrant toute garantie de preuve » (R. 221-3) [S2]. La signature de PILIQI (double authentification et empreinte, `cahier/4` · EQ10) n'est pas une signature avancée au sens du règlement (UE) n° 910/2014 ; `cahier/5`, L72, attend un prestataire. 096 dit « vous signez en ligne ». → D3, F18.10.
- **M18.8 · Les dividendes.** Distribuable, priorité au bénéfice de l'exercice, capitaux propres préservés (C. com., L. 232-11) ; dividende après l'approbation, sauf acompte sur dividende sur un bilan certifié (L. 232-12) ; mise en paiement « dans un délai maximal de neuf mois après la clôture de l'exercice » (L. 232-13) [S2]. Aucune règle, aucun état « dividende décidé ». → D4.
- **M18.9 · La 2777 et l'IFU.** Le dividende versé à une personne physique domiciliée en France supporte un prélèvement de 12,8 % (CGI, art. 117 quater, I), versé « dans les quinze premiers jours du mois qui suit celui du paiement des revenus » (art. 1671 C) ; une dispense se demande avant le 30 novembre de l'année précédente (art. 242 quater) ; celui qui paie déclare les revenus et les bénéficiaires (art. 242 ter, l'IFU, déposé en principe le 15 février, date lue en résumé) [S1] ; la contribution sociale sur ces revenus est prélevée par celui qui les paie (code de la sécurité sociale, L. 136-7, I, 1°, et V), au taux de 10,6 % dans la version du 26/06/2026 de L. 136-8 (loi n° 2026-534), dont l'entrée en vigueur pour les revenus de 2026 n'est pas vérifiée [S3]. 085 n'en dit rien ; `cahier/5`, R37, ne porte que les 12,8 % (C18.5). → D4.
- **M18.10 · Les dividendes d'un dirigeant travailleur indépendant.** La part des dividendes « supérieure à 10 % d'un montant de référence constitué du capital social, primes d'émission incluses, […] et des sommes inscrites dans leurs comptes courants d'associés » entre dans l'assiette de ses cotisations (code de la sécurité sociale, L. 136-3, 2°) [S3]. 224 montre 20 000 € de dividendes pour la SARL de S. Renaud, gérant à 60 %, sans un mot. → D4, F18.13.
- **M18.11 · L'impôt sur les sociétés du dossier.** `isCalc` applique 15 % jusqu'à 42 500 € à tout dossier ; le taux réduit demande un chiffre d'affaires « n'excédant pas 10 millions d'euros » et un capital « entièrement libéré et détenu de manière continue pour 75 % au moins par des personnes physiques » (CGI, art. 219, I, b) [S1]. 120 propose « 4e acompte du 15/12 (limité) 800 € au lieu de 3 470 € » ; le texte lu ne prévoit que la dispense, quand « le montant des acomptes déjà versés […] est égal ou supérieur à la cotisation totale » (art. 1668, 4 bis) ; l'art. 1731 A ne vise que les entreprises de plus de 250 millions d'euros de chiffre d'affaires. → D5, F18.6, F18.7.
- **M18.12 · Le périmètre de la profession et les formalités.** L'expert-comptable ne donne des consultations et ne fait des travaux d'ordre juridique, fiscal ou social qu'à des entreprises où il assure « des missions d'ordre comptable ou d'accompagnement déclaratif et administratif de caractère permanent ou habituel », ou s'ils sont « directement liés aux travaux comptables dont ils sont chargés » ; les travaux « à caractère administratif ou technique, dans le domaine social et fiscal » n'ont pas cette condition (ordonnance n° 45-2138, art. 22, 1° et 2°) ; le contrat de mission précise le mandat (décret n° 2012-432, art. 151) ; un paiement de dettes du client demande un mandat spécial (art. 151-3) [S5][S6]. Les bénéficiaires effectifs se déclarent au registre du commerce et des sociétés par le guichet unique (CMF, L. 561-46) [S7] ; `cahier/1`, EF-M20-07, voulait que PILIQI y dépose. Rien de cela n'est écrit. → D6, D3.

### 3.2 Besoins des professionnels

- **M18.13 · L'expert-comptable signataire** veut voir, pour ses dossiers, les DSN du mois à déposer ou rejetées et les approbations en retard, sans ouvrir chaque dossier. → R18.4, LR18.10.
- **M18.14 · Le gestionnaire de paie** produit la paie dans son logiciel ; il veut déposer d'un geste les pièces du mois (bulletins, journal de paie, fichier DSN, compte rendu) et que les totaux se lisent du journal, sans ressaisie. → N18.1.
- **M18.15 · Le gestionnaire de paie** veut les variables du mois en tableau (primes, heures, absences, entrées et sorties), relancer le client avant sa date limite, et que la réponse arrive dans l'échange « Paie ». → N18.4.
- **M18.16 · Le gestionnaire de paie** suit les entrées (déclaration préalable à l'embauche, C. trav., L. 1221-10) et les sorties (fin de contrat dans les cinq jours ouvrés, R. 133-14, II) ; le client doit pouvoir les annoncer dans les variables. → N18.4.
- **M18.17 · Le juriste** veut le portefeuille des approbations et des dépôts de ses dossiers, par échéance, avec la forme de la société et le délai qui s'applique. → R18.4.
- **M18.18 · Le juriste** veut déposer la décision signée et noter l'affectation sans ressaisir le résultat, lu dans l'exercice clôturé. → N18.3.
- **M18.19 · Le collaborateur comptable et le chef de mission** veulent estimer l'impôt avant le 15/12, les acomptes versés lus dans la comptabilité, et dire au client s'il peut se dispenser du dernier. → R18.1.
- **M18.20 · L'expert-comptable déclaré** veut déposer les pièces de paie, noter la DSN, la vie sociale et les dividendes dans l'espace de la société, comme le cabinet lié. → N18.5, N18.6.
- **M18.21 · Le chef d'entreprise** veut savoir combien sera prélevé le 15 et par qui. → E18.1.
- **M18.22 · Le chef d'entreprise** veut comparer rémunération et dividendes : c'est du conseil, production du cabinet (Q18.6) ; PILIQI se borne à l'avertissement de D4.
- **M18.23 · Le dirigeant** veut retrouver chaque année ce que la société lui a versé (rémunération, dividendes, IFU) pour sa déclaration de revenus. → E18.3, E18.4, Q18.5.

### 3.3 Écrans et états

- **M18.24 · Mission non prévue par la lettre de mission** : les onglets s'ouvrent quand même (`dosTabsBase` regarde seulement `can()`). → D6 ; R18.1 à R18.3.
- **M18.25 · Partage « paie » ou « juridique » fermé** : 0512 (paie 0) n'a pas d'onglet « Paie et DSN », sans rien dire. → R18.2, R18.3.
- **M18.26 · Salarié entré ou sorti** : aucun état. → R18.2, N18.4.
- **M18.27 · Période de paie close** : les bulletins publiés de 222 ne se corrigent pas ; rien ne dit qu'un dépôt remplace le précédent. → N18.1.
- **M18.28 · DSN à déposer, déposée, rejetée** : la maquette n'a que « Prête » et « Déposée ». → R18.2, N18.2, E18.1.
- **M18.29 · Assemblée à convoquer** : « À programmer », sans forme selon les statuts ni délai de convocation. → R18.3.
- **M18.30 · Comptes non approuvés dans les six mois** : aucun état. → R18.3, R18.4, LR18.10.
- **M18.31 · Dépôt au greffe en retard** : aucun état (D6 de l'étude 17 en donne le rappel). → R18.3.
- **M18.32 · Acompte d'impôt sur les sociétés à payer, dispense** : seul « limité ». → R18.1.
- **M18.33 · Dividende décidé** : texte dans « Affectation du résultat », sans mise en paiement ni 2777. → R18.3, N18.3, E18.4.
- **M18.34 · Lien suspendu ou terminé, société suspendue** : aucun état sur les quatre onglets. → R18.1 à R18.3, E18.1, E18.2.
- **M18.35 · Déclaration de l'expert-comptable retirée** : ce qu'il a noté reste à la société ; ses pages se ferment. → N18.5, N18.6.
- **M18.36 · Membre sans rôle, ou rôle qui n'ouvre pas la mission** : « Page introuvable. » ou « Votre rôle dans ce dossier ne permet pas de [geste]. » (`equipe-du-cabinet.md`, l. 41). → R18.1 à R18.4.
- **M18.37 · Dossier sans signataire** : rien ne se remet, aucun dépôt ne se note au titre du mandat (l. 30 et 32). → R18.2, R18.3.
- **M18.38 · Société sans salarié** : la DSN reste due jusqu'à la radiation (R. 133-14, I). → R18.2, E18.3.
- **M18.39 · Associé unique dirigeant** : « Dépôt des comptes signés : vaut approbation ». → R18.3.
- **M18.40 · SAS à plusieurs associés** : le délai des statuts se saisit. → R18.3, N18.6.
- **M18.41 · Bandeau « Accès réservé »** : `cahier/1`, l. 287, veut qu'il « nomme qui peut les voir » ; la maquette nomme des personnes (« réservé à Sarah V. et Claire D. ») là où la règle nomme des rôles. → F18.4.
- **M18.42 · 095 sans image** (F18.1). → à recapturer.
- **M18.43 · Dossier non lié** : sa paie et sa vie sociale restent dans le dossier, données du cabinet, faute de société (Q18.3 a). → R18.2, R18.3.

### 3.4 Isolation

- **M18.44 · Aucune table de la partie 15 du `cahier/2` n'a d'uuid** (`bulletins_paie`, `declarations_sociales`, `associes`, `operations_juridiques`, `foyers_fiscaux`…), alors qu'un écran, une adresse ou un geste désigne chacune (`isolation-et-lectures.md` ; `cahier/2`, index, l. 59). → F18.17.
- **M18.45 · 229 liste le dossier 0655 à Marc L.**, juriste, qui n'y a pas de rôle (son menu ne liste que cinq dossiers) : `cabJur` prend tous les dossiers à l'impôt sur les sociétés, contre `isolation-et-lectures.md`, l. 39. → F18.5, R18.4.
- **M18.46 · 222 montre les bulletins par salarié au chef de mission** et s'ouvre au collaborateur comptable et au juriste (`PARTIES-ET-ECRANS.md` : paul, ines, sarah, marc), contre `equipe-du-cabinet.md`, l. 38 et 40. → F18.2.
- **M18.47 · `documents_remis`** ne réserve aux comptes qui lisent la paie que `echanges_paie` ; `bulletin_paie` et `dsn` se lisent par tout compte qui lit « Mon cabinet ». → IL18.2, F18.18.
- **M18.48 · Aucune ligne d'isolation** ne permet au cabinet lié d'écrire dans la société, sous les partages « paie » et « juridique », les lignes que Q18.3 a y met. → IL18.1.
- **M18.49 · La copie dans la société** d'une estimation d'impôt ou d'une décision préparée par le cabinet n'est écrite que pour le FEC et la CA3 (`isolation-cabinets.md`, l. 60 et 63) et, dans l'étude 17, pour les livrables (IL17.3). → IL18.3.
- **M18.50 · La fin du lien** : ce que la société garde de sa paie, de ses registres et de ses bénéficiaires effectifs attend l'éditeur (`cahier/5`, « Écarts sans décision », point 2 ; `cahier/2`, index, même point). → IL18.4, Q18.3.
- **M18.51 · Le foyer fiscal côté cabinet** : aucun rôle désigné ; `cabinets.md`, l. 38, renvoie à « Comptes et équipe », qui renvoie à « Cabinets d'expertise comptable » (`comptes-et-equipe.md`, l. 69). → D7, LR18.7 ; côté société : Q18.4.
- **M18.52 · L'autorisation « Paie » n'a pas de portée** : `comptes-et-equipe.md`, l. 69, ouvre la paie à tout compte à qui le propriétaire coche l'autorisation de société « Paie », sans la borner aux établissements de sa portée. « Rémunérations », sous les finances, et « Mon cabinet › Paie » restent fermés à un administrateur d'une sélection d'établissements (l. 64 et 65), mais « À faire » (LR18.10) lui montrerait les DSN de chaque SIRET employeur de la société, donc la paie d'établissements hors de sa portée, contre `CLAUDE.md` (« Produit » : « dans une société chaque établissement est strictement isolé » ; protocole de rigueur, point 2), qui prime sur les règles : la ligne se complète sans question à l'éditeur. Les pièces de paie, les lignes par salarié, les totaux et les DSN se filtrent par les SIRET employeurs des établissements de la portée du compte. → LR18.13, LR18.10, LR18.11.

### 3.5 Vitesse

Chaque compteur, la table ou l'index qu'il lit ; en gras, ce qui manque au `cahier/2`.

| Compteur ou liste | Table ou index |
|---|---|
| Tuiles de 222 et de 084 (effectif, brut, net, cotisations), carte « Novembre » de 095 | **`totaux_paie_mois` (société, mois, SIRET employeur)**, une ligne par mois et par SIRET, écrite au dépôt du journal de paie (LR18.11) |
| Tableau par salarié (222, 095, 084) | **`lignes_paie_mois` (societe_id, mois, SIRET employeur)**, une ligne par salarié et par mois, reprise du journal de paie déposé, lue pour le mois affiché et filtrée par la portée d'établissements du compte (M18.52) |
| Pièces de paie d'un mois (222, 095, 084) | **index (societe_id, mois, nature) de `pieces_paie`**, vingt lignes par page |
| DSN à déposer et rejetées (« À faire », R18.4) | **index partiel de `echeances_dossier` (societe_id, due_le) où statut = 'a_faire'** (étude 17), nature `dsn` ; côté société, **index partiel de `dsn_societe` (societe_id, due_le) où etat in ('a_deposer', 'rejetee')** |
| Portefeuille juridique (229) | `echeances_dossier`, natures `assemblee`, `depot_comptes`, **`distribution`, `declaration_2777`, `ifu`** (M18.54), filtré par les dossiers où le membre est juriste ou signataire, lus dans `equipes_dossier` (index (societe_id, user_id)) |
| Résultat au 30/11, acomptes versés (R18.1) | `soldes_comptes_jour` ou `soldes_comptes_dossier_jour` (`developpement.md`, l. 75 et 76), comptes 12, 444 et 695 |
| Comptes courants d'associés (085) | `soldes_comptes_jour`, compte 455, jamais `balances()` sur toutes les écritures (F18.22) |
| Distributions et 2777 (085, R18.3) | **`distributions` (societe_id, exercice)**, une ligne par décision, et ses lignes par associé |

- **M18.53 · `totaux_paie_mois` et `lignes_paie_mois`** n'existent pas ; les tuiles de 222 additionnent les bulletins (`paieTot`) et son tableau lit les bulletins calculés. → LR18.11.
- **M18.54 · `echeances_dossier`** n'a pas les natures `distribution`, `declaration_2777`, `ifu`, ni la DSN de la société hors d'un dossier. → `cahier/2`.
- **M18.55 · 229** doit lire l'index partiel de l'étude 17 et `equipes_dossier`, jamais tous les dossiers puis un filtre (F18.5).
- **M18.56 · 085** lit le solde du 455 par `balances(d)`, qui parcourt toute la comptabilité. → F18.22.

### 3.6 Pour le lot du code

- **M18.57 · `cahier/5`, L71 à L77**, se réécrivent selon les options a : L71 « pièces de paie, totaux, variables, DSN notée » (Q18.1 a ; Q18.2 ouverte) ; L72 « vie sociale notée, décisions déposées, distributions et 2777 » (D3, D4) ; L73 « estimation de l'impôt sur les sociétés remise » (D5) ; L74 « dossier foyer : pièces, notes, échéances » (Q18.5 a) ; L75 et L76 hors du premier PILIQI (Q18.6 a) ; L77 « échéances complémentaires notées » (Q18.6 a).
- **M18.58 · Le plan à 26 modules, module 18** : `bulletin.calculer` et `bulletin.valider` sortent (Q18.1 a) ; `dsn.deposer` attend Q18.2 ; `registre.inscrire`, `mouvement_titres.inscrire` et `formalite.deposer` sortent (D3, D6) ; entrent `paie.deposer`, `dsn.noter`, `decision.deposer`, `distribution.noter`, `declaration_2777.noter`, `is.estimer`, `is.remettre`, chacun avec son jeton unique lié au contenu (`paiements-et-avoirs.md`, liste des gestes) ; les tests du plan se gardent (paie lue par le gestionnaire et le signataire, pas par le juriste ; le propriétaire du cabinet sans les données personnelles ; un compte sans « Paie » ne lit rien ; dépôt refusé après la fin du lien), sauf « bulletin juste au centime », sans objet.
- **M18.59 · `cahier/2`, partie 15** : avec Q18.3 a, `associes`, les décisions et les distributions deviennent des tables de la société cliente (niveau Lien), `bulletins_paie`, `lignes_bulletin`, `salaries`, `contrats_travail`, `parametres_paie`, `conventions_collectives`, `registres_juridiques`, `mouvements_titres` et `formalites` sortent ; entrent `pieces_paie`, `lignes_paie_mois`, `totaux_paie_mois`, `dsn_societe`, `decisions_associes`, `distributions`, `lignes_distribution`, `estimations_is` (dossier, remise) ; chacune a son uuid ; `documents_remis` reçoit les natures `estimation_is` et `decision_associes`, et ses natures `bulletin_paie` et `dsn` ne servent plus pour un client lié, dont la paie se dépose dans la société (Q18.3 a) : gardées, elles ne se lisent que par les comptes qui lisent la paie (IL18.2) ; `echeances_dossier`, les natures de M18.54.

## 4. Décisions de droit

Sept décisions, là où aucune règle ne tranche, puis les compléments d'entrées existantes. Chaque texte est prêt à copier dans `cahier/4` ; les numéros définitifs sont ceux que le coordinateur leur donne. Les textes de loi sont lus le 13/12/2026, sur codes.droit.org : le code général des impôts dans l'édition du 21/11/2026, le code de commerce dans celle du 29/11/2026 (date de mise à jour du fichier lu ; l'étude 17 cite celle du 01/12/2026), le code de la sécurité sociale dans celle du 11/12/2026, le code du travail dans celle du 06/12/2026, le code monétaire et financier dans celle du 20/11/2026 ; l'ordonnance n° 45-2138 dans sa version du 10/01/2022 et le décret n° 2012-432 dans le code de déontologie de l'Ordre, édition de janvier 2024 (fichiers des études 14 et 15). Légifrance refuse la lecture automatique.

Deux points de la consigne ne demandent pas de décision nouvelle :

- le dépôt des comptes au greffe, noté et jamais fait par PILIQI, et le rappel de l'approbation : D3 et D6 de l'étude 17 ; D3 ici n'ajoute que ce qui dépend de la forme de la société ;
- qui lit les échanges « Paie » : `echanges-cabinet-client.md`, l. 21, et D2 de l'étude 15.

La question de la paie (calcul et dépôt) n'est pas une décision de droit : Q18.1 et Q18.2.

### Texte de D1

```markdown
## D1 · Les pièces de paie de la société : ce que PILIQI en garde, qui les lit, combien de temps

**Question.** Que garde PILIQI de la paie d'une société, pour qui, combien de temps, et remet-il les bulletins aux salariés ?

**Décision de Claude.**
- La paie d'une société est faite hors de PILIQI, par son cabinet, son expert-comptable ou son prestataire (Q18.1 a). La société garde dans PILIQI, sous « Paie », ses pièces de paie de chaque mois : les bulletins en PDF, le journal de paie, le fichier de la DSN et son compte rendu ; les montants de chaque salarié repris du journal de paie (nom, poste, brut, cotisations salariales, prélèvement à la source, net) ; et les totaux du mois qui en découlent (effectif, brut, cotisations salariales et patronales, prélèvement à la source, net, SIRET de l'établissement employeur).
- Déposent ces pièces : le propriétaire, l'expert-comptable déclaré, et, sous le partage « paie », le gestionnaire de paie ou le signataire du cabinet lié. Un dépôt du même mois remplace le précédent, qui reste lisible, marqué « Remplacé le JJ/MM/AAAA par [nom] ».
- Lisent les pièces : côté société, le propriétaire et les comptes qui ont l'autorisation « Paie », et l'expert-comptable déclaré sous le partage « paie » ; côté cabinet, le gestionnaire de paie et le signataire du dossier, le propriétaire du cabinet n'en lisant que les totaux. Chaque ouverture d'un bulletin s'inscrit au journal d'audit.
- PILIQI ne remet aucun bulletin à un salarié et ne tient aucun coffre-fort : la remise, papier ou électronique, reste à l'employeur et à son prestataire.
- Les variables du mois se recueillent par un échange « Paie » ; une absence n'y porte que sa nature utile à la paie (congés payés, maladie, accident du travail, autre) et ses dates, jamais un motif médical ni un certificat.
- Les pièces de paie se gardent dix ans, comme les autres pièces de la société, le journal de paie étant la pièce de l'écriture de paie ; le double des bulletins jamais moins de cinq ans. Elles restent à la société à la fin d'un lien.

**Pourquoi**

- « Lors du paiement du salaire, l'employeur remet […] une pièce justificative dite bulletin de paie » ; sa remise électronique doit garantir « l'intégrité, la disponibilité pendant une durée fixée par décret et la confidentialité des données ainsi que leur accessibilité » par le compte personnel d'activité (C. trav., L. 3243-2) : PILIQI n'offre pas ce service.
- « L'employeur conserve un double des bulletins de paie […] pendant cinq ans » (L. 3243-4) ; « les documents comptables et les pièces justificatives sont conservés pendant dix ans » (C. com., L. 123-22) ; le référentiel de la CNIL sur les durées de conservation en ressources humaines (avril 2026) distingue base active et archive intermédiaire : lu en résumé.
- Les données de santé ne se traitent que dans les cas de l'art. 9, § 2, du RGPD, dont les obligations de l'employeur (b) ; la minimisation (art. 5, § 1, c) borne la variable à ce que la paie demande (lus en résumé).
- La société est l'employeur et la responsable de ses données de paie ; le cabinet les traite pour son compte (`equipe-du-cabinet.md`, l. 59).

**Ce que PILIQI fait**

1. N18.1 « Déposer les pièces de paie du mois » ; E18.1, E18.3, N18.5 les montrent dans la société.
2. Tables de la société : `pieces_paie` (mois, nature, fichier, empreinte, auteur, remplacée par), `lignes_paie_mois` (mois, SIRET, salarié, poste, brut, cotisations salariales, prélèvement à la source, net : données personnelles des salariés, lues comme elles), `totaux_paie_mois` (LR18.11).
3. N18.4 : le tableau des variables, natures d'absence fermées, sans champ libre de motif.
4. Règles : `missions-du-cabinet.md`, LR18.2 ; `comptes-et-equipe.md`, LR18.9, LR18.13 ; `isolation-cabinets.md`, IL18.1, IL18.2, IL18.4 ; `developpement.md`, LR18.11.

**Sources**

- Code du travail, édition de codes.droit.org du 06/12/2026, lu le 13/12/2026 : L. 3243-2, L. 3243-4, R. 3243-1.
- Code de commerce, édition du 29/11/2026, lu le 13/12/2026 : L. 123-22.
- RGPD, art. 5, 9 et 88 : lus en résumé.
- CNIL, référentiel des durées de conservation en gestion des ressources humaines (2026) : lu en résumé (page de présentation).

**Questions au professionnel**

- Le double des bulletins doit-il s'effacer cinq ans après sa date, ou peut-il se garder dix ans avec le journal de paie ?
- Le journal de paie suffit-il comme pièce de l'écriture de paie, sans les bulletins (question de l'étude 16, D1) ?

**État.** Décision prise le 13/12/2026 (étude de complétude de la partie 18). Règles à écrire. Maquette : N18.1, N18.4, E18.1, E18.3, N18.5. Réponse d'un professionnel : en attente.
```

### Texte de D2

```markdown
## D2 · La DSN : échéances, états, dépôt noté, paiement des cotisations

**Question.** Quand la DSN d'une société est-elle due, quels états a-t-elle dans PILIQI, et qui paie les cotisations ?

**Décision de Claude.**
- La DSN d'un mois est due le 5 du mois suivant pour un employeur d'au moins cinquante salariés qui paie dans le mois du travail, le 15 sinon ; une échéance qui tombe un jour férié ou non ouvré passe au jour ouvrable suivant ; elle se dépose chaque mois, même sans salaire versé, tant que le compte de l'employeur n'est pas radié. L'effectif et le jour de paie se saisissent sur la société ; la table du calendrier (D3 de l'étude 17) porte la règle et sa source.
- Chaque DSN est « à déposer », « déposée » (date, compte rendu en pièce) ou « rejetée » (motif) ; une DSN rejetée revient « à déposer ».
- Un dépôt fait hors de PILIQI se note avec sa date et son compte rendu, par le propriétaire, par l'expert-comptable déclaré, ou, pour un client lié, par le gestionnaire de paie ou le signataire, au titre du mandat du signataire, dont le nom s'enregistre (`equipe-du-cabinet.md`, l. 30) ; un dossier sans signataire valable ne note rien (l. 32).
- Une DSN passée sans dépôt noté entre dans l'« À faire » de qui la note : « DSN de [mois] : l'échéance du JJ/MM est passée et aucun dépôt n'est noté. »
- Les organismes prélèvent les cotisations et le prélèvement à la source sur le compte de la société, d'après la DSN ; PILIQI ne paie rien et ne déplace aucun fonds. Un paiement fait par le cabinet sous mandat se note (D6).
- Qui dépose la DSN depuis PILIQI, et par quel canal, reste à l'éditeur (Q18.2).

**Pourquoi**

- La DSN « est adressée chaque mois au plus tard aux dates mentionnées à l'article R. 243-6 » ; « si le délai imparti […] expire un jour férié ou non ouvré, il est prorogé jusqu'au jour ouvrable suivant » ; elle « est accomplie chaque mois même si aucune rémunération n'a été versée » jusqu'à la radiation (code de la sécurité sociale, R. 133-14, I) ; la fin du contrat et certains arrêts se déclarent dans un délai « qui ne peut excéder cinq jours ouvrés » (II).
- Échéances : « le 5 de ce mois pour les employeurs dont l'effectif est d'au moins cinquante salariés et dont la paie est effectuée au cours du même mois que la période de travail ; le 15 de ce mois dans les autres cas » (R. 243-6, II).
- La DSN établit pour chaque salarié les rémunérations, cotisations et contributions « retenus ou établis pour la paie de chaque mois » (L. 133-5-3, I).
- Le tiers déclarant est « choisi par l'employeur » ; sa mission est « réputée accomplie » par son dépôt (R. 133-43).

**Ce que PILIQI fait**

1. N18.2 « Noter le dépôt de la DSN » ; R18.2, E18.1, N18.5 montrent l'état.
2. Table de la société `dsn_societe` (mois, SIRET, échéance, état, date, compte rendu, auteur, mandat du signataire) ; `echeances_dossier`, nature `dsn`, pour le dossier.
3. Entrées de l'« À faire » : LR18.10.
4. Règles : `missions-du-cabinet.md`, LR18.3 ; `tableau-de-bord.md`, LR18.10.

**Sources**

- Code de la sécurité sociale, édition de codes.droit.org du 11/12/2026, lu le 13/12/2026 : L. 133-5-3 ; R. 133-14 (rédaction du décret n° 2026-425 du 30/05/2026) ; R. 133-43 ; R. 243-6.

**Questions au professionnel**

- Le jour de paie et l'effectif moyen pour l'échéance du 5 : faut-il les relire chaque année, et à quelle date ?
- Les DSN événementielles (fin de contrat, arrêt) doivent-elles avoir leur propre état dans PILIQI, ou la note du dépôt suffit-elle ?

**État.** Décision prise le 13/12/2026 (étude de complétude de la partie 18). Règles à écrire. Maquette : R18.2, N18.2, E18.1, N18.5. Réponse d'un professionnel : en attente.
```

### Texte de D3

```markdown
## D3 · L'approbation des comptes et les décisions des associés

**Question.** Quel délai d'approbation PILIQI rappelle-t-il selon la forme de la société, que garde-t-il des décisions des associés, et tient-il les registres ?

**Décision de Claude.**
- Délai : six mois après la clôture pour une SARL, une SA et une société à associé unique ; pour une autre SAS, le délai que les statuts fixent, saisi sur la société, et, sans saisie, « six mois, à vérifier dans vos statuts ».
- Quand l'associé unique, personne physique, est le seul gérant ou le président, le dépôt au greffe des comptes signés dans le délai vaut approbation : l'échéance dit « Dépôt des comptes signés avant le JJ/MM/AAAA : il vaut approbation ».
- Forme : assemblée ; consultation écrite ou acte signé de tous les associés seulement si les statuts le prévoient, ce que confirme qui programme.
- PILIQI ne tient pas les registres légaux et ne fait signer aucun procès-verbal, faute de signature électronique avancée et d'horodatage acceptés par l'éditeur. La décision signée (procès-verbal, décision de l'associé unique, acte) se dépose en PDF sous « Juridique » de la société, avec sa date, sa forme et l'affectation du résultat, par le propriétaire, l'expert-comptable déclaré, ou le juriste ou le signataire du cabinet lié sous le partage « juridique ». Le projet que prépare le cabinet est sa production, remis en copie (IL18.3).
- Six mois après la clôture (pour une autre SAS, le délai saisi) sans décision déposée ni, pour l'associé unique dirigeant, dépôt noté, le propriétaire et le juriste lisent : « Les comptes [AAAA] ne sont pas approuvés : le délai de [six mois] après la clôture est passé. »
- Les formalités (dépôt des comptes, bénéficiaires effectifs, modifications) se font sur le guichet unique, hors de PILIQI, et se notent avec leur récépissé (D6 de l'étude 17).

**Pourquoi**

- SARL : approbation « dans le délai de six mois à compter de la clôture de l'exercice », référé ouvert au « ministère public ou [à] toute personne intéressée » (C. com., L. 223-26) ; consultation écrite ou acte unanime si « les statuts peuvent stipuler » (L. 223-27, rédaction de la loi n° 2024-537) ; associé unique : six mois, et « le dépôt […] des comptes annuels, dûment signés, vaut approbation » quand il est seul gérant (L. 223-31).
- SA : assemblée « dans les six mois de la clôture » (L. 225-100, I).
- SAS : L. 227-1 écarte les art. L. 225-17 à L. 225-102 ; « les statuts déterminent les décisions qui doivent être prises collectivement » ; associé unique : six mois, et le dépôt vaut approbation quand il est président (L. 227-9).
- Procès-verbal : mentions de R. 223-24 (SARL) et R. 225-106 (SA) ; registre coté et paraphé, ou électronique avec « une signature électronique avancée » et un horodatage « offrant toute garantie de preuve » (R. 221-3).
- Bénéficiaires effectifs : déclarés « au registre du commerce et des sociétés, par l'intermédiaire de l'organisme mentionné au deuxième alinéa de l'article L. 123-33 du code de commerce » (CMF, L. 561-46).

**Ce que PILIQI fait**

1. Sur la société : forme (déjà dans l'identité légale), associé unique oui ou non, dirigeant associé unique oui ou non, délai des statuts d'une SAS ; ces réglages se lisent par le cabinet lié sous le partage « juridique ».
2. Table de la société `decisions_associes` (exercice, nature, date, forme, PDF, empreinte, affectation, auteur).
3. R18.3, R18.4, N18.3, N18.6, E18.2 ; entrées de l'« À faire » : LR18.10.
4. Règles : `missions-du-cabinet.md`, LR18.4.

**Sources**

- Code de commerce, édition de codes.droit.org du 29/11/2026, lu le 13/12/2026 : L. 223-26, L. 223-27, L. 223-31, L. 225-100, L. 227-1, L. 227-9, R. 221-3, R. 223-24, R. 225-106.
- Code monétaire et financier, édition du 20/11/2026, lu le 13/12/2026 : L. 561-45-1, L. 561-46.
- Règlement (UE) n° 910/2014, art. 26 (signature avancée) : lu en résumé.

**Questions au professionnel**

- Pour une SAS dont les statuts ne disent rien du délai, faut-il rappeler six mois (même question que D3 de l'étude 17) ?
- Le cabinet qui tient le registre des décisions de son client le fait-il dans un outil à signature avancée qu'il faudrait relier à PILIQI ?

**État.** Décision prise le 13/12/2026 (étude de complétude de la partie 18). Règles à écrire. Maquette : R18.3, R18.4, N18.3, N18.6, E18.2. Réponse d'un professionnel : en attente.
```

### Texte de D4

```markdown
## D4 · Affectation du résultat, dividendes, 2777 et IFU

**Question.** Que note PILIQI d'une distribution de dividendes, que rappelle-t-il, et calcule-t-il le prélèvement ?

**Décision de Claude.**
- L'affectation du résultat, notée avec la décision (D3), propose d'abord la dotation à la réserve légale : un vingtième au moins du bénéfice diminué des pertes antérieures, tant que la réserve (compte 1061) n'atteint pas le dixième du capital.
- Une distribution se note avec la décision qui la prend (D3), après l'approbation des comptes, ou comme acompte sur dividende sur un bilan certifié ; le montant de chaque associé, proposé au prorata de ses titres et modifiable, avec un motif, quand les statuts répartissent autrement ; la date de mise en paiement, au plus tard neuf mois après la clôture : « Mise en paiement avant le JJ/MM/AAAA (neuf mois après la clôture). »
- États : « décidée », « payée le JJ/MM » (pour chaque associé), « 2777 déposée le JJ/MM ».
- À chaque paiement à une personne physique domiciliée en France, l'« À faire » rappelle « Dividendes payés le JJ/MM : déclaration 2777 et paiement avant le 15/MM », puis, en janvier, « IFU [année] à déposer avant le 15/02 ». La dispense de prélèvement d'un associé se note avec sa date (avant le 30 novembre de l'année précédente).
- PILIQI ne calcule ni le prélèvement de 12,8 % ni les prélèvements sociaux : il note les montants de la 2777 déposée (base, prélèvement, prélèvements sociaux) et sa pièce.
- Pour un dirigeant travailleur indépendant (gérant majoritaire de SARL, associé d'EURL ou de société de personnes soumise à l'impôt sur les sociétés), la note d'une distribution affiche : « Pour [nom], travailleur indépendant, la part des dividendes au-delà de 10 % du capital, des primes d'émission et de ses comptes courants d'associé est soumise aux cotisations sociales. » PILIQI ne calcule pas cette part.
- L'écriture d'affectation et de distribution se saisit dans la comptabilité, avec la décision pour pièce ; PILIQI la propose, jamais seule.

**Pourquoi**

- Réserve légale : « un prélèvement d'un vingtième au moins » sur le bénéfice diminué des pertes antérieures, qui « cesse d'être obligatoire, lorsque la réserve atteint le dixième du capital social » (C. com., L. 232-10, rédaction de l'ordonnance n° 2025-229).
- « Le bénéfice distribuable est constitué par le bénéfice de l'exercice, diminué des pertes antérieures […] » ; aucune distribution quand les capitaux propres deviendraient inférieurs au capital et aux réserves indisponibles (C. com., L. 232-11) ; dividendes « après approbation des comptes annuels », acompte sur un bilan « certifié par un commissaire aux comptes » (L. 232-12) ; « la mise en paiement des dividendes doit avoir lieu dans un délai maximal de neuf mois après la clôture de l'exercice » (L. 232-13).
- Prélèvement de 12,8 % sur les revenus distribués aux personnes physiques domiciliées en France, dispense sous condition de revenu fiscal de référence (CGI, art. 117 quater, I) ; demande avant le 30 novembre (art. 242 quater) ; versement « dans les quinze premiers jours du mois qui suit celui du paiement » (art. 1671 C) ; déclaration des bénéficiaires par celui qui paie (art. 242 ter) ; IFU en principe au 15 février (date lue en résumé).
- La contribution sociale sur ces revenus est prélevée par l'établissement payeur (code de la sécurité sociale, L. 136-7, I, 1°, et V) ; son taux, 10,6 % dans la version de L. 136-8 issue de la loi n° 2026-534 du 25/06/2026, change : PILIQI ne le code pas.
- Travailleur indépendant : L. 136-3, 2°.

**Ce que PILIQI fait**

1. N18.3 « Noter une distribution », E18.4, R18.3 ; tables de la société `distributions` et `lignes_distribution` (associé, montant, payé le, dispense, 2777).
2. `echeances_dossier` et l'« À faire » : natures `distribution`, `declaration_2777`, `ifu` (LR18.10).
3. Règles : `missions-du-cabinet.md`, LR18.5.

**Sources**

- Code de commerce, édition du 29/11/2026, lu le 13/12/2026 : L. 232-10, L. 232-11, L. 232-12, L. 232-13.
- CGI, édition du 21/11/2026, lu le 13/12/2026 : art. 117 quater, 242 ter, 242 quater, 1671 C, 200 A (taux de 12,8 %).
- Code de la sécurité sociale, édition du 11/12/2026, lu le 13/12/2026 : L. 136-3, L. 136-7, L. 136-8.
- Date de l'IFU : sites de professionnels, lus en résumé ; annexe III du CGI, art. 49 E : non lu.

**Questions au professionnel**

- La date d'entrée en vigueur du taux de 10,6 % pour les dividendes versés en 2026 et 2027 ?
- Faut-il rappeler l'IFU quand la 2777 a été déposée pour chaque paiement de l'année ?

**État.** Décision prise le 13/12/2026 (étude de complétude de la partie 18). Règles à écrire. Maquette : N18.3, E18.4, R18.3. Réponse d'un professionnel : en attente.
```

### Texte de D5

```markdown
## D5 · L'estimation de l'impôt sur les sociétés et de ses acomptes

**Question.** Qui estime l'impôt sur les sociétés d'un dossier, sur quels taux, que propose PILIQI pour le dernier acompte, et que lit la société ?

**Décision de Claude.**
- L'estimation est un travail du comptable, jamais un calcul de PILIQI pour la société (`comptabilite.md`, l. 97). Dans le dossier, le collaborateur comptable ou le chef de mission la prépare sur la comptabilité de l'exercice (résultat lu dans les soldes, réintégrations et déductions saisies), aux taux datés de l'exercice ; dans un dossier dont la comptabilité n'est pas tenue dans PILIQI, le résultat se saisit (Q16.1 de l'étude 16 reste ouverte : rien ici ne s'y appuie).
- Le taux réduit (15 % dans la limite de 42 500 € de bénéfice par période de douze mois) ne s'applique que si le cabinet coche les trois conditions : chiffre d'affaires de l'exercice, ramené à douze mois, d'au plus 10 millions d'euros, capital entièrement libéré, détenu de manière continue pour 75 % au moins par des personnes physiques ; sinon, le taux normal.
- Les acomptes sont ceux que le cabinet a calculés sur le dernier exercice clos (relevé 2571) ; les acomptes versés se lisent dans la comptabilité ou se notent. La dispense d'un acompte ne se propose que si les acomptes versés couvrent l'impôt estimé : « Les acomptes versés couvrent l'impôt estimé : le 4e acompte peut ne pas être versé. » PILIQI ne propose aucun acompte réduit.
- Le chef de mission ou le signataire remet l'estimation ; la société la lit sous « Impôts et taxes » : « Estimation de [cabinet] du JJ/MM/AAAA : impôt [montant], acomptes versés [montant], solde estimé [montant] au JJ/MM/AAAA. » L'expert-comptable déclaré y note la sienne, « Estimation de [nom], expert-comptable déclaré ».
- Une estimation remise ne change plus ; une nouvelle la remplace, la précédente restant lisible.

**Pourquoi**

- « Le taux normal de l'impôt est fixé à 25 % » ; taux de 15 % « dans la limite de 42 500 € de bénéfice imposable » pour les redevables au chiffre d'affaires « n'excédant pas 10 millions d'euros », au capital « entièrement libéré et détenu de manière continue pour 75 % au moins par des personnes physiques » (CGI, art. 219, I et I, b, rédaction de la loi n° 2026-103).
- Acomptes « déterminés à partir des résultats du dernier exercice clos », payés « au plus tard les 15 mars, 15 juin, 15 septembre et 15 décembre » (art. 1668, 1) ; dispense quand « le montant des acomptes déjà versés […] est égal ou supérieur à la cotisation totale » (art. 1668, 4 bis). Le texte lu ne prévoit pas d'acompte réduit ; l'art. 1731 A ne vise que les entreprises de plus de 250 millions d'euros de chiffre d'affaires.
- PILIQI n'estime pas l'impôt de la société (`comptabilite.md`, l. 97 ; D3 de l'étude 17).

**Ce que PILIQI fait**

1. R18.1 : la feuille d'estimation, les trois cases du taux réduit, la dispense, « Remettre au client ».
2. Table `estimations_is` du dossier (exercice, résultat, réintégrations, déductions, conditions cochées, impôt, acomptes, auteur, remise) ; copie dans la société à la remise (IL18.3).
3. « Impôts et taxes » (083, E10.5 de l'étude 10) lit la dernière estimation remise ou notée.
4. Règles : `missions-du-cabinet.md`, LR18.6 ; `comptabilite.md`, LR18.12.

**Sources**

- CGI, édition de codes.droit.org du 21/11/2026, lu le 13/12/2026 : art. 219 (I, b), 1668 (1 et 4 bis), 1731 A.
- BOFiP, BOI-IS-DECLA-20-10 : non lu (recherche sans la page en vigueur).

**Questions au professionnel**

- Un 4e acompte réduit au montant qui reste dû, plutôt que la dispense entière, est-il admis par la doctrine ?
- Les conditions du taux réduit doivent-elles se revérifier à chaque estimation, ou une fois par exercice ?

**État.** Décision prise le 13/12/2026 (étude de complétude de la partie 18). Règles à écrire. Maquette : R18.1 ; 083 (étude 10). Réponse d'un professionnel : en attente.
```

### Texte de D6

```markdown
## D6 · Les missions d'un dossier : lettre de mission, partages, rôles, et ce que la profession permet

**Question.** Quand un onglet de mission (paie, juridique, conseil et impôt sur les sociétés) s'ouvre-t-il dans un dossier, et que dit PILIQI d'une mission que la profession borne ?

**Décision de Claude.**
- Un onglet de mission s'ouvre quand trois conditions sont réunies : le rôle du membre la lit (`equipe-du-cabinet.md`, l. 38) ; pour un client lié, le partage correspondant est accordé (paie, juridique) ; la lettre de mission signée prévoit la mission. Sinon, l'onglet dit ce qui manque, sans rien lire du client : « La lettre de mission de ce dossier ne prévoit pas la paie. », « [Client] ne partage pas sa paie avec le cabinet. Seul son propriétaire peut l'ouvrir. » ; un rôle qui ne la lit pas ne voit pas l'onglet.
- « Conseil et IS » s'ouvre aux rôles qui tiennent la comptabilité du dossier ; ses pistes de conseil demandent la mission « Conseil » dans la lettre.
- Une mission juridique ou de conseil dans une lettre qui ne prévoit ni mission comptable ni accompagnement déclaratif permanent auprès du même client fait avertir le signataire à la signature de la lettre, sans bloquer : « Une consultation ou un travail d'ordre juridique, fiscal ou social n'est permis qu'auprès d'un client dont le cabinet tient une mission comptable ou d'accompagnement déclaratif permanente, ou s'il est directement lié aux travaux comptables du cabinet (ordonnance n° 45-2138, art. 22). » La paie seule n'est pas avertie : elle peut relever des travaux « à caractère administratif ou technique, dans le domaine social et fiscal » que l'art. 22, 1°, permet sans cette condition (question au professionnel ci-dessous).
- PILIQI ne paie aucune dette du client. Un paiement de cotisations ou d'impôt que le cabinet fait sous mandat spécial se note (date, montant, organisme, pièce) ; la lettre de mission porte ce mandat.

**Pourquoi**

- Le contrat écrit définit la mission et « fait état, le cas échéant, du mandat confié au professionnel » ; mandat implicite auprès des organismes de sécurité sociale (code de la sécurité sociale, R. 133-43 et R. 133-44) et de l'administration fiscale (décret n° 2012-432, art. 151) ; paiement des dettes sous « mandat spécial » (art. 151-3).
- L'art. 22 de l'ordonnance n° 45-2138 permet, « sans pouvoir en faire l'objet principal de leur activité », « 1° […] tous travaux et études à caractère administratif ou technique, dans le domaine social et fiscal » et « 2° Donner des consultations, effectuer toutes études ou tous travaux d'ordre juridique, fiscal ou social […] mais seulement s'il s'agit d'entreprises dans lesquelles ils assurent des missions d'ordre comptable ou d'accompagnement déclaratif et administratif de caractère permanent ou habituel ou dans la mesure où lesdits consultations, études, travaux ou avis sont directement liés aux travaux comptables dont ils sont chargés » ; il présume le mandat de l'expert-comptable devant l'administration fiscale et les organismes de sécurité sociale ; « la délivrance de fonds peut être effectuée lorsqu'elle correspond au paiement de dettes fiscales ou sociales pour lequel un mandat a été confié au professionnel ».
- Les rôles partagent ce que le client accorde, sans l'étendre (`equipe-du-cabinet.md`, l. 40).

**Ce que PILIQI fait**

1. R18.1 à R18.3 : les trois conditions avant tout affichage ; les messages ci-dessus. La mission se lit dans `missions_dossier` (types `social`, `juridique`, `conseil`, `foyer_fiscal`), reliée à sa lettre de mission signée (`lettre_mission_id`).
2. Lettre de mission (N17.6 de l'étude 17) : la liste des missions porte paie, juridique, conseil ; l'avertissement de l'art. 22 à la signature.
3. Règles : `missions-du-cabinet.md`, LR18.1.

**Sources**

- Ordonnance n° 45-2138, version du 10/01/2022, lue le 13/12/2026 : art. 2 et 22.
- Décret n° 2012-432, code de déontologie de l'Ordre, édition de janvier 2024, lu le 13/12/2026 : art. 151, 151-2, 151-3.
- Code de la sécurité sociale, édition du 11/12/2026, lu le 13/12/2026 : R. 133-43, R. 133-44.

**Questions au professionnel**

- La paie seule relève-t-elle du 1° de l'art. 22 (travaux « à caractère administratif ou technique, dans le domaine social »), permis sans mission comptable, ou du 2° (travaux d'ordre social), qui la demande ?
- Les décrets de 2025 (n° 2025-483 et 2025-506) changent-ils l'art. 151 ? (lus en résumé par l'étude 17 : non.)

**État.** Décision prise le 13/12/2026 (étude de complétude de la partie 18). Règles à écrire. Maquette : R18.1 à R18.3 ; N17.6. Réponse d'un professionnel : en attente.
```

### Texte de D7

```markdown
## D7 · Le foyer fiscal d'un dirigeant dans le cabinet

**Question.** Qui lit, dans le cabinet, le dossier du foyer fiscal d'un dirigeant, et que fait PILIQI de l'impôt sur le revenu et du patrimoine ?

**Décision de Claude.**
- Le dossier d'un foyer fiscal, que le cabinet tient à part de ses dossiers par SIREN, avec sa propre équipe (`equipe-du-cabinet.md`, l. 51), se lit par les membres de son équipe selon leurs rôles et par le propriétaire du cabinet (l. 40) ; chaque consultation s'inscrit au journal d'audit (`emails-audit-fichiers.md`, l. 37).
- Il ne tient que des pièces, des notes et des échéances (Q18.5 a) : PILIQI n'y calcule ni l'impôt sur le revenu ni l'impôt sur la fortune immobilière et ne télétransmet aucune déclaration de revenus ; la télétransmission comme tiers de confiance demande une lettre de mission propre, hors de PILIQI.
- Ce que la société a versé au dirigeant (rémunération, dividendes, IFU) se lit dans la société, sous « Rémunérations » et « Associés et dividendes », par les comptes qui les lisent (Q18.4 reste ouverte pour la lecture du foyer côté société).

**Pourquoi**

- `comptes-et-equipe.md`, l. 69, renvoie la lecture du foyer côté cabinet « aux rôles du dossier que désigne « Cabinets d'expertise comptable » », qui n'en désigne aucun (`cabinets.md`, l. 38) : D7 comble ce trou sans toucher l. 40.
- Tiers de confiance : une lettre de mission précise l'autorisation de télétransmettre la déclaration de revenus (décret n° 2012-432, art. 151-2) ; l'expert-comptable assiste les personnes physiques « dans leurs démarches déclaratives à finalité fiscale » (ordonnance n° 45-2138, art. 2).
- RG-DR-09 et ENF-23 de `cahier/1` réservent le foyer « aux rôles habilités » et tracent chaque consultation.

**Ce que PILIQI fait**

1. Dossier foyer (N18.7), sans SIREN, son équipe ; les documents que la société remet au dirigeant (bulletins, IFU, relevés de dividendes) s'y déposent comme pièces ; rien ne s'y lit de la société.
2. Règles : `missions-du-cabinet.md`, LR18.7.

**Sources**

- Ordonnance n° 45-2138, version du 10/01/2022 : art. 2 ; décret n° 2012-432, édition de janvier 2024 : art. 151-2. Lus le 13/12/2026.

**Questions au professionnel**

- Le propriétaire du cabinet doit-il lire le contenu d'un foyer fiscal où il n'a pas de rôle (ENF-23 le réserve aux rôles habilités) ?

**État.** Décision prise le 13/12/2026 (étude de complétude de la partie 18). Règles à écrire. Maquette : N18.7. Réponse d'un professionnel : en attente.
```

### Complément de cahier/4 · EQ8 (à ajouter à l'entrée existante)

- **Ce sur quoi repose la décision, à compléter par :** « Code de la sécurité sociale, édition de codes.droit.org du 11/12/2026, lu le 13/12/2026 : R. 133-43 (le tiers déclarant est choisi par l'employeur ; sa mission est réputée accomplie par son premier dépôt) ; R. 133-14 et R. 243-6 (DSN au 5 ou au 15, reportée au jour ouvrable suivant). Décret n° 2012-432, art. 151 : le mandat implicite couvre les démarches auprès des organismes de sécurité sociale (R. 133-43 et R. 133-44). »
- **Ce que PILIQI fait, nouveau point :** « Le calcul de la paie se fait hors de PILIQI (Q18.1 a de l'étude de la partie 18) ; le canal du dépôt de la DSN reste à l'éditeur (Q18.2, ouverte) : tant qu'il n'est pas choisi, rien ne part de PILIQI, et le dépôt fait hors de PILIQI se note au titre du mandat du signataire (D2). »
- **Questions au professionnel, à compléter par :** « Le cabinet tiers déclarant doit-il déposer avec son propre compte net-entreprises.fr, ou un partenaire de PILIQI peut-il déposer en son nom ? »
- **État, à compléter par :** « Complétée le 13/12/2026 (étude de complétude de la partie 18). »

### Complément de cahier/4 · R99 (à ajouter à l'entrée existante)

- **Ce sur quoi repose la décision, à compléter par :** « Code de commerce, édition de codes.droit.org du 29/11/2026, lu le 13/12/2026 : L. 223-31 et L. 227-9 (associé unique : six mois ; le dépôt des comptes signés vaut approbation quand il est le seul gérant ou le président) ; L. 227-1 (L. 225-100 ne s'applique pas à la SAS) ; L. 223-27 (consultation écrite si les statuts la prévoient). »
- **Ce que PILIQI fait, nouveau point :** « Le rappel dit, pour une société à associé unique dirigeant, « Dépôt des comptes signés avant le JJ/MM/AAAA : il vaut approbation » ; pour une SAS à plusieurs associés, le délai des statuts saisi sur la société (D3 de l'étude de la partie 18). »
- **État, à compléter par :** « Complétée le 13/12/2026 (étude de complétude de la partie 18). »

### Complément de cahier/4 · R183 (à ajouter à l'entrée existante)

- **Ce que PILIQI fait, nouveau point :** « Les variables de paie ne portent que la nature d'une absence utile à la paie, jamais un motif médical ni un certificat (RGPD, art. 9) ; PILIQI ne remet aucun bulletin aux salariés ; les pièces de paie restent à la société à la fin du lien (D1 de l'étude de la partie 18). »
- **État, à compléter par :** « Complétée le 13/12/2026 (étude de complétude de la partie 18). »

### Complément de cahier/4 · R221 (à ajouter à l'entrée existante)

- **Ce que PILIQI fait, nouveau point :** « Les variables du mois se demandent et se reçoivent par un échange « Paie », sous forme de tableau (salarié, primes, heures, absences par nature et dates, entrée ou sortie), avec la date limite que fixe le gestionnaire de paie et sa relance (N18.4 de l'étude de la partie 18). »
- **État, à compléter par :** « Complétée le 13/12/2026 (étude de complétude de la partie 18). »

### Complément de cahier/4 · S11 (à ajouter à l'entrée existante)

- **Ce que PILIQI fait, nouveau point :** « À la fin du lien, la société garde aussi ses pièces de paie, ses DSN notées, ses décisions des associés et ses distributions, que le cabinet y a déposées ou notées sous les partages « paie » et « juridique » (Q18.3 a et IL18.4 de l'étude de la partie 18) ; le cabinet garde ses estimations et ses projets d'actes, sa production. »
- **État, à compléter par :** « Complétée le 13/12/2026 (étude de complétude de la partie 18). »

### Lignes du tableau récapitulatif

```markdown
| D1 | Pièces de paie | Paie faite hors de PILIQI ; bulletins, journal, DSN et compte rendu, totaux du mois déposés dans la société ; lecture par « Paie », gestionnaire de paie et signataire, totaux pour le propriétaire du cabinet ; aucune remise aux salariés ; nature d'absence sans motif médical ; dix ans, cinq au moins pour le double | `missions-du-cabinet.md`, `comptes-et-equipe.md`, `isolation-cabinets.md`, `developpement.md` | Décision prise le 13/12/2026 (partie 18) ; règles à écrire ; maquette à faire (N18.1, N18.4, E18.1, E18.3, N18.5) ; réponse en attente |
| D2 | DSN | Le 5 ou le 15, jour ouvrable suivant ; due même sans salaire ; à déposer, déposée, rejetée ; dépôt noté au titre du mandat du signataire ; les organismes prélèvent ; canal : Q18.2 | `missions-du-cabinet.md`, `tableau-de-bord.md` | Décision prise le 13/12/2026 (partie 18) ; règles à écrire ; maquette à faire (R18.2, N18.2, E18.1) ; réponse en attente |
| D3 | Approbation et décisions des associés | Six mois (SARL, SA, associé unique), statuts (SAS) ; dépôt qui vaut approbation ; consultation écrite selon les statuts ; ni registre ni signature dans PILIQI ; décision signée déposée ; avertissement après six mois | `missions-du-cabinet.md` | Décision prise le 13/12/2026 (partie 18) ; règles à écrire ; maquette à faire (R18.3, R18.4, N18.3, N18.6) ; réponse en attente |
| D4 | Dividendes, 2777, IFU | Réserve légale proposée ; décision, montant par associé, mise en paiement sous neuf mois ; rappels de la 2777 et de l'IFU ; montants notés, jamais calculés ; avertissement pour le dirigeant travailleur indépendant | `missions-du-cabinet.md`, `tableau-de-bord.md` | Décision prise le 13/12/2026 (partie 18) ; règles à écrire ; maquette à faire (N18.3, E18.4) ; réponse en attente |
| D5 | Estimation de l'impôt sur les sociétés | Travail du comptable ; taux réduit sur trois conditions cochées ; dispense seulement ; remise lue sous « Impôts et taxes » | `missions-du-cabinet.md`, `comptabilite.md` | Décision prise le 13/12/2026 (partie 18) ; règles à écrire ; maquette à faire (R18.1) ; réponse en attente |
| D6 | Missions d'un dossier | Rôle, partage et lettre de mission ; avertissement de l'art. 22, 2°, pour une mission juridique ou de conseil sans mission comptable ; paiement sous mandat noté, jamais fait | `missions-du-cabinet.md` | Décision prise le 13/12/2026 (partie 18) ; règles à écrire ; maquette à faire (R18.1 à R18.3) ; réponse en attente |
| D7 | Foyer fiscal dans le cabinet | Équipe du dossier foyer et propriétaire, consultations tracées ; pièces, notes, échéances ; ni impôt calculé ni télétransmission | `missions-du-cabinet.md` | Décision prise le 13/12/2026 (partie 18) ; règles à écrire ; maquette à faire (N18.7) ; réponse en attente |
```

## 5. Questions pour l'éditeur

Chaque question a trois options au plus ; l'option a est recommandée et s'applique sans réponse, sauf Q18.2 et Q18.4, qui touchent une décision de l'éditeur déjà écrite et restent ouvertes.

### Q18.1 · PILIQI calcule-t-il les bulletins de paie ?

Aucune règle ne le dit. `cahier/1` (M19 : « Le cabinet établit la paie de ses clients dans Piliqi ») et le plan (`bulletin.calculer`) le prévoient ; `cahier/5`, L71, attend l'éditeur ; 222 dessine « Calculer les bulletins ». Un moteur de paie demande chaque mois les taux, plafonds et conventions collectives à jour, et le cahier technique de la DSN ; une erreur touche le salaire et les droits d'une personne.

- **a (recommandée) : non. PILIQI reçoit et range les pièces de paie produites dans le logiciel du cabinet, de l'expert-comptable ou du prestataire, en garde les montants par salarié repris du journal de paie et les totaux, recueille les variables par l'échange « Paie » et aide à saisir l'écriture de paie.** Conséquences : D1, N18.1, N18.4 ; 222 perd « Calculer les bulletins » et « Publier », remplacés par « Déposer les pièces du mois » (R18.2) ; `bulletins_paie`, `lignes_bulletin`, `salaries`, `contrats_travail`, `parametres_paie`, `conventions_collectives` sortent du `cahier/2` ; le modèle de 0512 (paie d'un prestataire comptabilisée) devient celui de tous ; parité complète avec l'expert-comptable déclaré.
- **b : oui, par un service de paie extérieur choisi par l'éditeur, derrière une interface.** Conséquences : un fournisseur de plus (`outillage.md`), ses données de salariés hors de PILIQI, un contrat de sous-traitance ultérieure ; la lettre de mission le nomme.
- **c : oui, un moteur de paie dans PILIQI (`cahier/1`, M19).** Conséquences : les tables de `cahier/2`, partie 15 et 16 ; une mise à jour à chaque changement de taux et de convention ; une responsabilité sur chaque bulletin.

### Q18.2 · Qui dépose la DSN, et par où ? (reste ouverte)

`equipe-du-cabinet.md`, l. 30, décision de l'éditeur du 07/12/2026 (commit a1de4c1f) : « Chaque télétransmission et chaque dépôt de DSN du dossier se fait au titre de son mandat et enregistre son nom ; sans signataire valable, rien ne part » ; `cabinets.md`, l. 16 (décision de Claude) range « la télétransmission […] de la DSN » parmi ce qui n'existe qu'avec un cabinet lié. Aucun canal n'est choisi (`cahier/5`, L71), et PILIQI ne reçoit jamais d'identifiant net-entreprises.fr (l. 31). La question touche l. 30 : elle reste ouverte et rien ne se bâtit sur son option a ; les écrans ne dessinent que ce qui vaut dans toutes les options (état de la DSN, « Noter le dépôt », N18.2).

- **a (recommandée) : PILIQI transmet, par un partenaire DSN choisi par l'éditeur derrière une interface, le fichier DSN que le logiciel de paie du cabinet produit, au titre du mandat du signataire, comme la CA3 (`cahier/4` · R181, R185) ; le compte rendu revient par l'interface ; tant que le partenaire n'est pas choisi, rien ne part et le dépôt fait hors de PILIQI se note (D2).** Conséquences : l. 30 et l. 16 restent telles quelles ; un fournisseur de plus ; le partenaire nommé au client et dans la lettre de mission.
- **b : PILIQI ne dépose jamais la DSN ; le cabinet, l'expert-comptable ou le prestataire la dépose hors de PILIQI et la note.** Conséquences : l. 30 se réécrit (« chaque dépôt de DSN noté du dossier enregistre le mandat de son signataire ») et l. 16 perd « et de la DSN » ; aucun fournisseur ; parité totale.
- **c : PILIQI calcule et dépose (avec Q18.1 c).** Conséquences : celles de Q18.1 c, plus la conformité au cahier technique de la DSN chaque année.

### Q18.3 · Où vivent la paie et la vie sociale de la société ?

`cahier/2` met `bulletins_paie`, `declarations_sociales`, `associes`, `operations_juridiques` et `registres_juridiques` dans la société du cabinet, et seulement une copie remise dans la société (`documents_remis`) ; son index et `cahier/5` (« Écarts sans décision », point 2) laissent à l'éditeur ce que la société garde à la fin du lien. Or l'employeur garde ses bulletins (C. trav., L. 3243-4), le cabinet traite la paie pour son compte (`equipe-du-cabinet.md`, l. 59), et l'expert-comptable déclaré, sans espace de cabinet, doit faire de même sur les mêmes données (`cabinets.md`, l. 15).

- **a (recommandée) : les faits de la société (pièces de paie, montants par salarié, totaux, DSN et leurs états, associés, décisions des associés, distributions, 2777) sont des lignes de la société cliente ; le cabinet lié les dépose et les note par le lien, sous les partages « paie » et « juridique » (IL18.1), l'expert-comptable déclaré dans l'espace de la société, le propriétaire aussi ; les travaux du cabinet (estimations, projets d'actes, notes de conseil) sont sa production, remise en copie (`cabinets.md`, l. 38).** Conséquences : parité ; la société garde tout à la fin du lien (IL18.4) ; un dossier non lié garde ces faits dans le dossier ; `cahier/2` change (M18.59).
- **b : garder `cahier/2` : tout dans le cabinet, une copie remise.** Conséquences : l'expert-comptable déclaré n'a nulle part où écrire ; à la fin du lien, seules les copies restent ; le changement de cabinet perd l'historique.
- **c : les deux, une ligne dans chaque.** Conséquences : deux vérités à tenir d'accord.

### Q18.4 · Qui lit le foyer fiscal du dirigeant dans l'espace de la société ? (reste ouverte)

`comptes-et-equipe.md`, l. 69, décision de l'éditeur du 07/12/2026 (commit a1de4c1f) : « Paie et foyer fiscal du dirigeant : côté société, ils se lisent par le propriétaire et par les comptes à qui il coche l'autorisation de société « Paie », et le foyer fiscal par le dirigeant concerné, pour le sien seul ». Le foyer d'un dirigeant (revenus du ménage, conjoint, patrimoine) est la donnée d'une personne, pas de la société ; `cahier/1`, RG-DR-09, le réserve « au dirigeant concerné » ou aux personnes désignées. La question touche l. 69 : elle reste ouverte.

- **a (recommandée) : le foyer fiscal ne se lit, dans la société, que par le dirigeant concerné, pour le sien ; l'autorisation « Paie » n'ouvre que la paie.** Conséquences : l. 69 se réécrit ; la minimisation (RGPD, art. 5) est tenue ; « Ma déclaration de revenus » (L74) au seul dirigeant.
- **b : garder l. 69.** Conséquences : un administrateur qui a « Paie » lit les revenus du ménage du dirigeant ; la politique de confidentialité doit le dire.
- **c : ni l'un ni l'autre : aucun foyer fiscal dans la société (avec Q18.5 a, les pièces du foyer restent dans le dossier foyer du cabinet).** Conséquences : la phrase de l. 69 sur le foyer tombe.

### Q18.5 · Que tient PILIQI du foyer fiscal et du patrimoine du dirigeant ?

`cahier/1`, M22, veut préparer la déclaration de revenus « à partir de ce que Piliqi sait déjà », l'IFI et les revenus fonciers (EF-M22-09) ; sa transmission est « à confirmer » (EF-M22-07). `equipe-du-cabinet.md`, l. 51 (décision de l'éditeur) fait tenir au cabinet « le foyer fiscal d'un dirigeant, avec sa propre équipe ». Un logiciel de facturation et de comptabilité d'entreprise n'a ni le barème de l'impôt sur le revenu, ni les revenus du ménage, ni le patrimoine.

- **a (recommandée) : le dossier foyer existe, comme l'écrit l. 51, et ne tient que des pièces, des notes et des échéances (déclaration de revenus, IFI) ; les documents que la société remet au dirigeant (bulletins, IFU, relevés de dividendes) s'y déposent comme pièces, et rien ne s'y lit de la société ; aucun calcul d'impôt, aucune télétransmission, aucun inventaire du patrimoine.** Conséquences : D7, N18.7 ; L74 se réduit ; `foyers_fiscaux`, `membres_foyer` gardés, `revenus_foyer` en notes, `biens_immobiliers` et `quotes_parts` sortent.
- **b : la déclaration de revenus préparée depuis PILIQI (cases 2DC, 2CK et 4BA du scénario R34 de `cahier/1`, § 33), sans transmission.** Conséquences : un barème et des formulaires à tenir chaque année ; des données du ménage dans PILIQI.
- **c : M22 complet (préparation, IFI, transmission comme tiers de confiance).** Conséquences : celles de b, plus un partenaire de télétransmission de l'impôt sur le revenu et la lettre de mission de l'art. 151-2.

### Q18.6 · Le conseil (M21) et les missions M23 à M25 : que fait le premier PILIQI ?

`cahier/1` décrit prévisionnel, simulations, tableaux de bord, dossiers de financement (M21), attestations particulières, missions d'assurance, assistance au contrôle (M23), référentiels BNC, SCI, LMNP, associations, agricole, groupes (M24), et déclarations complémentaires (M25 : IFU, 2777, DEB, EMEBI, taxes sur les véhicules, taxe sur les salaires, CIR). Aucune règle ne les reprend ; aucun écran n'existe hors « Conseil et IS ».

- **a (recommandée) : « Conseil et IS » tient l'estimation de l'impôt (D5) et des notes de conseil remises en PDF ; M23 se limite aux attestations remises comme livrables (D6 de l'étude 17) ; M24 sort du premier PILIQI, hors la 2035 (partie 17) ; M25 ne fait que des échéances de la table du calendrier, notées faites avec leur pièce (IFU, 2777, taxe sur les salaires, DEB et EMEBI), sans préparation ni transmission.** Conséquences : L73 réduit, L75 et L76 reportés, L77 réduit ; aucun écran nouveau pour M23 et M24.
- **b : M21 complet (prévisionnel, simulations de rémunération et de dividendes) dans le premier PILIQI.** Conséquences : des barèmes de cotisations du dirigeant à tenir ; des écrans à dessiner et à faire accepter.
- **c : tout `cahier/1`.** Conséquences : plusieurs lots de plus, des partenaires (douane, EDI) à choisir.

## 6. Écrans à moderniser, écrans de la société à compléter, écrans nouveaux et défauts

Images « Tel qu'il est » : `maquette-et-cahier/modeles/ecrans/`. Dans chaque entrée, « Changé », « Ajout » et « Retiré » disent ce qui change, avec la raison ; tout le reste de l'écran se garde. Les écrans de la société (E18) ne reçoivent que ce qu'une règle exige, écrite ou à écrire par les lignes de la section 6 (LR18, IL18), à l'aspect de l'écran.

### Ce qui vaut pour les onglets « Conseil et IS », « Paie et DSN » et « Juridique » des dossiers (dit ici une seule fois)

- **Changé** : ce que disent les études 16 et 17 pour tous les onglets d'un dossier (style de N13.4, fil d'Ariane « Dossiers › Dossier 0427 » au lieu de « Clients › Dossier 0427 », menu de R13.1, noms d'état de R13.3, que prend « Espace relié depuis le 11/01/2027 », bandeau de la tenue de l'exercice) vaut ici sans être redit.
- **Ajout** :
  - la ligne « Votre rôle dans ce dossier : [rôle] » (`equipe-du-cabinet.md`, l. 41) ; un geste que le rôle n'ouvre pas n'est pas offert et, demandé quand même, se refuse avec « Votre rôle dans ce dossier ne permet pas de [geste]. » ;
  - l'onglet ne paraît qu'aux trois conditions de D6 ; pour un rôle qui lit la mission, quand le partage ou la lettre manque, l'onglet reste et dit ce qui manque, sans rien lire du client : « [Client] ne partage pas sa paie avec le cabinet. Seul son propriétaire peut l'ouvrir. » (« son juridique » pour « Juridique ») ; « La lettre de mission de ce dossier ne prévoit pas [la paie / le juridique / le conseil]. » (D6 ; M18.24, M18.25) ;
  - les bannières d'état, une seule à la fois, la plus forte d'abord : « Le lien avec [client] a pris fin le JJ/MM/AAAA : [sa paie / son juridique] ne se lit plus ici. » (IL18.4) ; « La société [client] est suspendue. » (lecture seule) ; « Ce dossier n'a pas de signataire : rien ne se dépose, ne se note ni ne se remet. » (`equipe-du-cabinet.md`, l. 32) ; « Lettre de mission non signée » (D4 de l'étude 17) (M18.34, M18.37) ;
  - dossier non lié : la paie, la vie sociale et l'estimation de l'impôt sont des données du cabinet, avec les mêmes gestes, sans remise ni copie ; à la place de « Remettre au client », « Télécharger en PDF » (Q18.3 a ; M18.43).
- **Retiré** : le bandeau « Écran proposé par le cahier des charges » (F18.21) ; chaque bandeau qui nomme des personnes (« Dépôt réservé à Sarah V. et Claire D. », « Programmation réservée à Marc L. et Claire D. », « Publication réservée à Claire D. et Paul R. »), remplacé par le refus de `equipe-du-cabinet.md`, l. 41 (F18.4) ; un membre sans rôle dans le dossier lit « Page introuvable. » (N13.2).

### Écrans de l'espace du cabinet, modernisés (4 entrées pour 14 écrans)

#### R18.1 · Conseil et IS (120, 132, 153, 167, 181, 194)

- **Images « Tel qu'il est »** : `cabinet/120-atelier-morel-conseil-et-is.webp` (vue), `cabinet/132-hotel-des-tilleuls-conseil-et-is.webp` (vue), `cabinet/153-lebrun-mobile-conseil-et-is.webp`, `cabinet/167-mobile-express-conseil-et-is.webp`, `cabinet/181-troc-multimedia-conseil-et-is.webp`, `cabinet/194-maison-ferrand-conseil-et-is.webp` (non ouvertes, même fonction `tConseil`).
- **Tel qu'il est (120)** :
  - carte « Estimation de l'impôt sur les sociétés 2027 » : champs « Résultat estimé de décembre (€) » (6 695,72, « Par défaut : moyenne des 11 premiers mois »), « Amortissements de l'année (€) » (18 509,53, « Calculés à partir du tableau des immobilisations »), « Réintégrations fiscales (€) » (0,00, « Amendes, part non déductible… ») ;
  - le calcul : « Résultat comptable au 30/11 » 73 652,91 € ; « + Résultat estimé de décembre » ; « − Amortissements de l'année » ; « + Réintégrations fiscales » ; « Bénéfice fiscal estimé » 61 839,00 € ; « Impôt : 15 % jusqu'à 42 500 €, 25 % au-delà » 11 210,00 € ; « Acomptes déjà versés (mars, juin, septembre) » 10 410,00 € ; « 4e acompte du 15/12 (limité) » 800,00 € « au lieu de 3 470,00 € » ; « Solde estimé au 15/05/2028 » 0,00 € ;
  - « Message au client », texte prérempli (« … le 4e acompte du 15 décembre peut être limité à 800 € au lieu de 3 470 €, soit 2 670 € de trésorerie conservée. Nous cochons la case « minoration » du relevé d'acompte. Si l'impôt définitif dépasse cette estimation, une majoration de 5 % et l'intérêt de retard s'appliquent sur la différence… ») ; « Publier dans l'espace du client » ;
  - carte « Pistes pour 2028 » (trois coches : réserve de trésorerie pour le solde du 15/05/2028, comparer rémunération et dividendes, suivre le chantier en cours) et « EN CLAIR · Le conseil est une estimation : il est recalculé à la clôture avec les écritures d'inventaire » ;
  - 132 : SARL Hôtel des Tilleuls, résultat au 30/11 171 069,11 €, bénéfice estimé 138 621 €, impôt 30 405 €, acomptes versés 11 826 €, 4e acompte 3 942 €, solde 14 637 € au 15/05/2028.
- **Changé** :
  - « Impôt : 15 % jusqu'à 42 500 €, 25 % au-delà » devient « Impôt au taux réduit de 15 % jusqu'à 42 500 €, 25 % au-delà » seulement quand les trois conditions sont cochées, sinon « Impôt au taux normal de 25 % » ; les taux viennent de la table datée de l'exercice, avec leur source (« CGI, art. 219, version en vigueur à la clôture ») (D5 ; F18.6) ;
  - « 4e acompte du 15/12 (limité) 800,00 € au lieu de 3 470,00 € » devient « 4e acompte du 15/12 : 3 470,00 € » ; seulement quand les acomptes versés atteignent l'impôt estimé : « Dispense possible : les acomptes versés couvrent l'impôt estimé. » ; le message prérempli suit, sans « limité » ni « case « minoration » » (D5 ; F18.7) ;
  - « Acomptes déjà versés (mars, juin, septembre) » se lit dans la comptabilité du dossier (compte 444, « lus le JJ/MM ») ou se saisit quand elle n'est pas tenue dans PILIQI (Q16.1 reste ouverte) ;
  - « Publier dans l'espace du client » devient « Remettre au client », au chef de mission ou au signataire ; le collaborateur comptable et le chef de mission préparent et enregistrent (D5 ; C17.6 de l'étude 17) ;
  - « Pistes pour 2028 » devient « Notes de conseil » : un texte du cabinet, remis en PDF avec l'estimation, offert seulement quand la lettre de mission prévoit le conseil (D6, Q18.6 a) ; les trois coches restent comme exemple de texte.
- **Ajout** :
  - sous le calcul, les trois cases du taux réduit : « Chiffre d'affaires de l'exercice, ramené à douze mois, d'au plus 10 millions d'euros », « Capital entièrement libéré », « Capital détenu de manière continue pour 75 % au moins par des personnes physiques » (D5 ; M18.11) ;
  - l'historique : « Estimation du JJ/MM/AAAA par [nom] · remise le JJ/MM/AAAA par [nom] » ; une nouvelle estimation « remplace celle du JJ/MM », la précédente restant lisible (D5) ;
  - au client lié, après la remise : « Remise le JJ/MM/AAAA : [client] la lit sous « Impôts et taxes ». » (LR18.12, IL18.3) ;
  - pour l'avertissement du risque, la phrase se garde sans montant de pénalité, à confirmer par le professionnel (BOFiP non lu, [S11]).
- **Retiré** : le bandeau ; « (limité) », « au lieu de » et « Nous cochons la case « minoration » » ; « Publication réservée à Claire D. et Paul R. ».
- **Vitesse** : résultat, acomptes et impôt comptabilisé sur `soldes_comptes_jour` ou `soldes_comptes_dossier_jour` (`developpement.md`, l. 75 et 76 ; comptes 12, 444 et 695) ; la dernière estimation et la liste des dix précédentes sur (societe_id, dossier_id, exercice) de `estimations_is`.

#### R18.2 · Paie et DSN (222)

- **Image « Tel qu'il est »** : `cabinet/222-atelier-morel-paie-et-dsn.webp` (vue) ; 080 (liste des 86) n'a pas d'image propre.
- **Tel qu'il est** :
  - tuiles « Salariés 7 » (« 6 salariés et le président assimilé salarié »), « Brut de novembre 22 970 € », « Net versé le 29/11 17 144 € », « Charges patronales 7 637 € » ;
  - carte « DSN de novembre · échéance le 15/12 » : trois étapes (« Bulletins publiés le 26/11 », « DSN contrôlée, prête », « Déposée sur net-entreprises ») ; « Cotisations Urssaf 9 473,24 € », « Retraite complémentaire et prévoyance 3 187,16 € », « Prélèvement à la source 802,37 € », « Prélevé le 15/12 13 462,77 € » ; « Dépôt réservé à Sarah V. et Claire D. » (ou « Déposer la DSN », qui inscrit un accusé « DSN-… » « reçu de net-entreprises ») ;
  - carte « Décembre 2027 » : « En attente des variables de décembre » (« J. Morel indique primes, heures supplémentaires et absences dans « Mon cabinet › Paie » (ou envoie un document). Date limite : 20/12, bulletins prêts le 23/12, virements le 29/12. ») et « Relancer J. Morel » ; puis le tableau des variables et « Calculer les bulletins » ; puis les contrôles (« Net au moins égal au minimum légal », « Taux de prélèvement à la source à jour · Taux transmis par la DGFiP en retour de DSN ») et « Publier », qui passe l'écriture de paie au 31/12 et dit « les salariés les reçoivent dans leur coffre-fort numérique » ;
  - carte « Bulletins de novembre 2027 · publiés le 26/11 » : sept lignes (J. Morel, président assimilé salarié ; L. Garnier ; T. Bernard ; K. Diallo ; M. Petit ; N. Faure ; C. Roux), brut, cotisations salariales, prélèvement à la source, net versé, et le total.
- **Changé** :
  - l'onglet s'ouvre au gestionnaire de paie et au signataire du dossier, sous le partage « paie » et la paie de la lettre de mission ; le propriétaire du cabinet sans ces rôles n'y lit que les tuiles et l'état des DSN, jamais une pièce nominative ; le chef de mission, le collaborateur comptable et le juriste sans rôle de paie ne voient pas l'onglet (`equipe-du-cabinet.md`, l. 38 et 40 ; D6 ; F18.2, F18.3) ;
  - « Calculer les bulletins » et « Publier » deviennent « Déposer les pièces du mois » (N18.1) (Q18.1 a ; F18.11) ;
  - les étapes deviennent « Pièces déposées le JJ/MM par [nom] », « DSN à déposer avant le JJ/MM », « Déposée le JJ/MM · compte rendu » ou « Rejetée le JJ/MM : [motif] » ; « Déposer la DSN » devient « Noter le dépôt de la DSN » (N18.2), au gestionnaire de paie ou au signataire, « au titre du mandat de [signataire] » ; aucun bouton de télétransmission n'est dessiné tant que Q18.2 est ouverte (D2 ; F18.14) ;
  - « Prélevé le 15/12 » devient « Déclaré dans la DSN de novembre, prélevé par les organismes à l'échéance » (D2 : PILIQI ne paie rien) ;
  - les tuiles se lisent dans `totaux_paie_mois`, avec « d'après le journal de paie déposé le JJ/MM » (LR18.11) ;
  - « Bulletins de novembre 2027 · publiés le 26/11 » devient « Pièces de novembre 2027 · déposées le 26/11 par Sarah V. » : le journal de paie, le fichier DSN et son compte rendu ; le tableau par salarié se garde, lu dans les lignes du journal de paie déposé (`lignes_paie_mois`), avec « Ouvrir » sur le bulletin de chacun, chaque ouverture inscrite au journal d'audit (`emails-audit-fichiers.md`, l. 37) (D1) ;
  - « Relancer J. Morel » relance par l'échange « Paie » des variables (N18.4) ; le tableau des variables reçues est celui de N18.4.
- **Ajout** :
  - « Remplacé le JJ/MM/AAAA par [nom] » sur un dépôt remplacé du même mois, lisible (D1 ; M18.27) ;
  - les entrées et sorties annoncées dans les variables : « Entrée de [nom] le JJ/MM : la déclaration préalable à l'embauche se fait avant l'embauche. » ; « Sortie de [nom] le JJ/MM : la fin du contrat se déclare dans les cinq jours ouvrés. » (C. trav., L. 1221-10 ; code de la sécurité sociale, R. 133-14, II ; M18.16, M18.26) ;
  - un mois sans pièce ni salaire : « Aucune paie ce mois : la DSN reste due tant que le compte de l'employeur n'est pas radié. » (D2 ; M18.38) ;
  - l'historique des DSN des douze derniers mois, chacune avec son état.
- **Retiré** : le bandeau ; « Dépôt réservé à Sarah V. et Claire D. » ; « Calculer les bulletins », « Publier » et les contrôles de calcul ; « coffre-fort numérique » (F18.9).
- **Vitesse** : `totaux_paie_mois`, une ligne par mois et par SIRET ; les pièces d'un mois sur (societe_id, mois, nature), vingt par page ; les DSN des douze derniers mois sur (societe_id, mois) de `dsn_societe`.

#### R18.3 · Juridique des dossiers (223 à 228)

- **Images « Tel qu'il est »** : `cabinet/223-atelier-morel-juridique.webp` (vue), `cabinet/224-hotel-des-tilleuls-juridique.webp` (vue), `cabinet/226-mobile-express-juridique.webp` (vue), `cabinet/225-lebrun-mobile-juridique.webp`, `cabinet/227-troc-multimedia-juridique.webp`, `cabinet/228-maison-ferrand-juridique.webp` (non ouvertes, même fonction `tJurD`) ; 082 à 086 (liste des 86) n'ont pas d'image propre.
- **Tel qu'il est (223)** :
  - carte « Vie sociale » : « Approbation des comptes 2026 · décisions des associés » 24/06/2027 « Fait » ; « Affectation du résultat 2026 » « Bénéfice 2026 de 58 640 € affecté en autres réserves » ; « Dépôt des comptes 2026 au greffe » 15/07/2027 « Fait » ; « Approbation des comptes 2027 » « Avant le 30/06/2028 » « À programmer » ; « Programmation réservée à Marc L. et Claire D. » ;
  - au juriste, « Programmer l'approbation des comptes 2027 » ouvre une fenêtre : date (du 01/03 au 30/06/2028), forme (celle de 2026 ou « Consultation écrite des associés »), « Ordre du jour préparé automatiquement : approbation des comptes 2027, affectation du résultat. Dépôt au greffe dans le mois suivant (deux mois en ligne). » ;
  - carte « Fiche juridique » : forme et capital, dirigeant, associés (« J. Morel (85 %) et A. Morel (15 %) »), SIREN, siège, clôture, « Résultat 2027 provisoire 73 653 € au 30/11 » ;
  - 224 : SARL Hôtel des Tilleuls, « S. Renaud, gérant majoritaire », « S. Renaud (60 %) et M. Renaud (40 %) », « Assemblée générale ordinaire » du 28/06/2027, « 44 300 € en réserves, 20 000 € de dividendes », dépôt le 22/07/2027 ; 226 : SAS Mobile Express, « S. Haddad (70 %) et L. Fontaine (30 %) », décisions des associés du 25/06/2027, « 66 400 € en réserves, 30 000 € de dividendes », dépôt le 20/07/2027 ; 225 et 227 (code) : associé unique, « Décisions de l'associé unique ».
- **Changé** :
  - l'onglet s'ouvre au juriste et au signataire, sous le partage « juridique » et la mission juridique de la lettre ; le chef de mission sans rôle de juriste ne le voit pas (`equipe-du-cabinet.md`, l. 38 ; D6 ; F18.3) ;
  - « Approbation des comptes 2027 · Avant le 30/06/2028 » suit la forme (D3) : SARL, SA ou associé unique, « six mois après la clôture : avant le 30/06/2028 » ; SAS à plusieurs associés, « délai de vos statuts : avant le JJ/MM/AAAA » ou, sans délai saisi, « six mois, à vérifier dans les statuts » ; associé unique dirigeant (225, 227), « Dépôt des comptes signés avant le 30/06/2028 : il vaut approbation » (M18.39, M18.40 ; F18.16) ;
  - dans la fenêtre « Programmer » : la date se borne à la fin du délai de la société, non au 30/06 ; la consultation écrite et l'acte signé de tous les associés ne se proposent que si la société a coché « prévue par les statuts » ; « Ordre du jour préparé automatiquement » devient « Points à l'ordre du jour », proposés (approbation des comptes, affectation du résultat, rémunération du gérant pour une SARL) et modifiables (D3 ; F18.15) ;
  - « Affectation du résultat » devient le détail noté avec la décision : réserve légale, autres réserves, report à nouveau, dividendes (N18.3 ; D4) ;
  - « Associés » de la fiche se lit dans les associés de la société (nom, titres, pourcentage) (Q18.3 a) ; « Résultat 2027 provisoire » se garde.
- **Ajout** :
  - « Déposer la décision signée » (N18.3), au juriste et au signataire ; ensuite « Comptes 2027 approuvés le JJ/MM/AAAA · [forme] · décision déposée par [nom] » ;
  - pour chaque distribution : « Dividendes [AAAA] : [montant] décidés le JJ/MM/AAAA · mise en paiement avant le JJ/MM/AAAA · payés le JJ/MM · 2777 déposée le JJ/MM » ; « Noter une distribution » (N18.3) (D4 ; M18.33) ;
  - pour un dirigeant travailleur indépendant (224 : S. Renaud, gérant majoritaire), l'avertissement de D4 sous la distribution (F18.13) ;
  - six mois (ou le délai des statuts) passés sans décision déposée : « Les comptes [AAAA] ne sont pas approuvés : le délai est passé. » (D3 ; M18.30) ; le dépôt des comptes en retard, comme D6 de l'étude 17 (M18.31) ;
  - « Noter une formalité » (nature : modification, bénéficiaires effectifs, autre ; date ; récépissé), sur le modèle du dépôt noté de D6 de l'étude 17, avec « Les formalités se font sur le guichet unique, hors de PILIQI. » (D3) ;
  - les réglages juridiques de la société, lus sous le partage : associé unique, dirigeant associé unique, délai des statuts pour une SAS, consultation écrite prévue par les statuts (D3).
- **Retiré** : le bandeau ; « Programmation réservée à Marc L. et Claire D. » ; « Ordre du jour préparé automatiquement ».
- **Vitesse** : l'exercice en cours et le précédent ; les distributions des deux exercices sur (societe_id, exercice) de `distributions` ; les échéances juridiques sur `echeances_dossier` ; le résultat sur `soldes_comptes_dossier_jour`.

#### R18.4 · Juridique du portefeuille (229)

- **Image « Tel qu'il est »** : `cabinet/229-juridique.webp` (vue, compte de Marc L., juriste) ; 081 (liste des 86) n'a pas d'image propre.
- **Tel qu'il est** : « Juridique · Approbation des comptes, dépôt au greffe et registres des sociétés clientes. » ; carte « Approbation des comptes » : Société, Dirigeant, « Comptes 2026 » (« Approuvés le 24/06/2027 · déposés le 15/07/2027 »), « Comptes 2027 » (« À programmer avant le 30/06/2028 »), « Ouvrir », pour six dossiers, dont 0655 (SARL Troc Multimédia), absent du menu de Marc L., qui n'y a pas de rôle ; carte « Dernières actions · Aucune activité pour le moment ».
- **Changé** :
  - la liste ne montre que les dossiers où le membre est juriste ou signataire, et tous au propriétaire ; 0655 sort de la liste de Marc L. (`isolation-et-lectures.md`, l. 39 ; `equipe-du-cabinet.md`, l. 40 ; F18.5 ; M18.45) ;
  - « registres » sort du sous-titre : « Approbation des comptes, dépôt au greffe, dividendes et déclarations 2777 des sociétés de vos dossiers. » (D3 ; F18.20) ;
  - « Comptes 2027 » dit le délai de D3, et « Dépôt valant approbation » pour un associé unique dirigeant ; tri par échéance.
- **Ajout** :
  - une colonne « À faire » (approbation à programmer ou en retard, dépôt en retard, mise en paiement à venir, 2777 à déposer), lue dans `echeances_dossier` (D3, D4 ; M18.13, M18.17) ;
  - un dossier dont le partage « juridique » est fermé ou dont la lettre ne prévoit pas le juridique : sa ligne dit « Partage « juridique » non accordé » ou « Mission juridique non prévue », sans autre donnée ;
  - un filtre par état et vingt lignes par page ;
  - « Dernières actions » : le journal des seuls dossiers de la liste.
- **Retiré** : le bandeau ; le dossier 0655 dans la liste de Marc L.
- **Vitesse** : l'index partiel de `echeances_dossier` (societe_id, due_le) où le statut est « à faire » (étude 17), natures juridiques ; les dossiers du membre sur (societe_id, user_id) de `equipes_dossier` ; vingt lignes par page (M18.55).

### Écrans de l'espace de la société et de la liste des 86, gardés et complétés (4 entrées)

#### E18.1 · 095 « Paie » de « Mon cabinet » (et 047, même adresse, liste des 86)

- **Image « Tel qu'il est »** : `societe/095-paie.webp` est un fichier vide (0 octet) : l'écran se juge sur son code, `mcPaie` et `varsForm` (`app-soc.js`, l. 370 à 395), et l'image se refait (F18.1) ; 047 n'a pas d'image propre.
- **Tel qu'il est (code)** : en-tête « Paie · 7 salariés · bulletins, DSN et charges sociales gérés par Sarah V. » ; carte « Décembre 2027 : vos variables » : tableau (Salarié, « Prime (€) », « Heures sup. », « Absences (jours) »), « Message pour Sarah V. », « Envoyer les variables de décembre », « Avant le 20/12 · bulletins le 23/12 · virements le 29/12 » ; après l'envoi, « Variables envoyées le … » et le tableau ; après la publication, « Bulletins de décembre disponibles · Publiés … par Sarah V. Vos salariés les reçoivent dans leur coffre-fort numérique. Net à virer le 29/12 : … » ; carte « Novembre 2027 » : « 7 bulletins publiés le 26/11 », « Net versé le 29/11 », « DSN de novembre · Prête · dépôt avant le 15/12 » (ou « Déposée le … »), « Charges sociales prélevées le 15/12 », « EN CLAIR · Le 15 décembre, l'Urssaf, la caisse de retraite et la DGFiP (prélèvement à la source) prélèvent les montants déclarés dans la DSN de novembre. » ; carte « Bulletins de novembre 2027 ».
- **Ajout**, ce que les règles exigent, à l'aspect de l'écran :
  - dans le tableau des variables, pour chaque absence, sa nature (congés payés, maladie, accident du travail, autre) et ses dates, et les lignes « Entrée » et « Sortie » de N18.4, avec la phrase « N'indiquez jamais le motif médical d'une absence ni ne joignez de certificat. » (D1, LR18.2 ; M18.5) ;
  - dans « Novembre 2027 » : « Pièces déposées le 26/11 par Sarah V., gestionnaire de paie » ; l'état de la DSN (« À déposer avant le JJ/MM », « Déposée le JJ/MM au titre du mandat de [signataire], [qualité] », « Rejetée le JJ/MM : [motif] ») (D2, LR18.3) ; « Remplacé le JJ/MM/AAAA par [nom] » sur un dépôt remplacé (D1) ;
  - dans « Bulletins de novembre 2027 », sous le tableau, les pièces du mois (journal de paie, DSN, compte rendu), chaque ouverture inscrite au journal d'audit (`emails-audit-fichiers.md`, l. 37).
- **Changé, ce qu'une règle exige** (LR18.2 : PILIQI ne calcule aucun bulletin et n'en remet aucun) :
  - « Vos salariés les reçoivent dans leur coffre-fort numérique » devient « Remettez-les à vos salariés : PILIQI ne les leur envoie pas. » (D1 ; F18.9) ;
  - l'état « Sarah V. a calculé les bulletins : elle les contrôle avant de les publier. », qui suppose un calcul dans PILIQI, disparaît : « Sarah V. prépare les bulletins de décembre. » reste jusqu'au dépôt ; « Publiés … par Sarah V. » devient « Déposés … par Sarah V. » (Q18.1 a) ;
  - les tableaux par salarié se gardent, lus dans les lignes du journal de paie déposé (`lignes_paie_mois`).
- **Retiré** : rien d'autre.
- **Vitesse** : le mois en cours et le précédent ; les lignes par salarié sur (societe_id, mois, siret) de `lignes_paie_mois` ; les totaux dans `totaux_paie_mois` ; les pièces sur (societe_id, mois, nature), lues par le lien actif (`isolation-cabinets.md`, l. 27) et déposées par lui (IL18.1).

#### E18.2 · 096 « Juridique » de « Mon cabinet » (et 048, même adresse, liste des 86)

- **Image « Tel qu'il est »** : `societe/096-juridique.webp` (vue) ; 048 n'a pas d'image propre.
- **Tel qu'il est** : « Mon cabinet · Cabinet Exemple » ; « Juridique · La vie de votre société : approbation des comptes, dépôt au greffe, registres. » ; carte « Votre société » (forme, dirigeant, associés, SIREN, siège) ; carte « Approbation des comptes » (« Comptes 2026 approuvés » 24/06/2027 « Fait » ; « Affectation du résultat 2026 » ; « Dépôt au greffe » 15/07/2027 « Fait » ; « Approbation des comptes 2027 » « Avant le 30/06/2028 » « À programmer par le cabinet ») et « EN CLAIR · Le cabinet prépare les documents (rapport, procès-verbal, texte des décisions) et dépose les comptes au greffe : vous signez en ligne. » ; carte « Documents juridiques » (« Comptes annuels 2026 · récépissé de dépôt au greffe (compte de résultat confidentiel) » du 15/07/2027 ; « Procès-verbal des décisions des associés du 24/06/2027 »), « Ouvrir ».
- **Ajout**, ce que les règles exigent, à l'aspect de l'écran :
  - dans « Approbation des comptes », le délai de D3 (« Dépôt des comptes signés avant le JJ/MM/AAAA : il vaut approbation » pour un associé unique dirigeant) ; « Décision déposée le JJ/MM/AAAA par [nom] » ; la distribution et ses états (« décidés », « payés », « 2777 déposée ») (D3, D4, LR18.4, LR18.5) ;
  - l'avertissement de D4 pour un dirigeant travailleur indépendant, sous la distribution qui le concerne.
- **Changé, ce qu'une règle exige** :
  - l'« EN CLAIR » devient « Le cabinet prépare les documents (rapport, procès-verbal, texte des décisions) ; vous les signez hors de PILIQI, puis la décision signée est déposée ici. Le dépôt des comptes au greffe se fait sur le guichet unique et se note ici avec son récépissé. » (D3, LR18.4 ; D6 de l'étude 17 ; F18.10) ;
  - le sous-titre perd « registres » : « La vie de votre société : approbation des comptes, dépôt au greffe, dividendes. » (D3 : PILIQI ne tient pas les registres ; F18.20).
- **Retiré** : rien d'autre.
- **Vitesse** : l'exercice en cours et le précédent ; les documents juridiques sur leur index, dix par page.

#### E18.3 · 084 « Rémunérations » des finances (et 036, même adresse, liste des 86)

- **Image « Tel qu'il est »** : `societe/084-remunerations.webp` (vue, SAS Atelier Morel) ; la version d'un client dont la paie est faite par un prestataire (`maquette-et-cahier/modeles/comptes/srenaud/06-remunerations.webp`) n'est pas ouverte et se juge sur `pgRemu` ; 036 n'a pas d'image propre.
- **Tel qu'il est** : pour 0427, « Rémunérations · La paie est faite par le cabinet. » et l'encart « Paie faite par le cabinet · Bulletins, DSN et variables du mois sont dans « Mon cabinet › Paie ». » avec « Ouvrir la paie » ; pour un client dont la paie est faite par un prestataire (0512) : tuiles (salaires bruts, cotisations patronales, net versé, prélèvement à la source « Reversé avec la DSN »), « Ce que coûte la paie », « Déclarations sociales » et « La DSN est déposée par votre prestataire de paie ; le cabinet contrôle et comptabilise le journal de paie. » ; sans salarié, « Aucun salarié ». L'entrée s'ouvre sous les finances (`sc.fin`).
- **Changé, ce qu'une règle exige** : la page s'ouvre au propriétaire et aux comptes qui ont à la fois les finances et l'autorisation « Paie », c'est-à-dire aux administrateurs de tous les établissements à qui elle est cochée, jamais au seul titre des finances ni de « Paie », et à l'expert-comptable déclaré sous le partage « paie » (`comptes-et-equipe.md`, l. 64 et 69 ; LR18.8, LR18.9 ; F18.12).
- **Ajout**, ce que les règles exigent, à l'aspect de l'écran :
  - sous l'encart de 0427 comme sur la page d'un prestataire, les tuiles du dernier mois lues dans `totaux_paie_mois` et la liste des pièces de paie par mois, « Déposées le JJ/MM par [nom] » : la société les garde, même après la fin du lien (D1, IL18.4 ; M18.23) ;
  - l'état de chaque DSN des douze derniers mois (D2) ;
  - « Déposer les pièces du mois » (N18.1) et « Noter le dépôt de la DSN » (N18.2), au propriétaire et à l'expert-comptable déclaré (N18.5).
- **Retiré** : rien.
- **Vitesse** : `totaux_paie_mois` ; les pièces sur (societe_id, mois, nature), vingt par page ; les DSN sur (societe_id, mois).

#### E18.4 · 085 « Associés et dividendes » des finances (et 037, même adresse, liste des 86)

- **Image « Tel qu'il est »** : `societe/085-associes-et-dividendes.webp` (vue) ; 037 n'a pas d'image propre.
- **Tel qu'il est** : « Associés et dividendes · Le capital, les comptes courants et les distributions. » ; carte « Capital et associés » (forme et capital, associés, dirigeant, « Comptes courants d'associés 15 000,00 € ») ; carte « Dividendes » (« Résultat 2026 · Bénéfice 2026 de 58 640 € affecté en autres réserves » ; « Résultat 2027 · Distribution possible après l'approbation des comptes (avant le 30/06/2028) ») et « EN CLAIR · Les dividendes sont soumis au prélèvement forfaitaire unique (impôt et prélèvements sociaux), sauf option pour le barème progressif. Le cabinet compare avec vous rémunération et dividendes une fois le résultat connu. »
- **Changé, ce qu'une règle exige** : la page s'ouvre aussi à l'expert-comptable déclaré sous le partage « juridique » (LR18.8).
- **Ajout**, ce que les règles exigent, à l'aspect de l'écran :
  - dans « Capital et associés », chaque associé avec ses titres et son pourcentage, et les réglages juridiques (associé unique, dirigeant associé unique, délai des statuts, consultation écrite prévue) (D3) ;
  - dans « Dividendes », chaque décision et chaque distribution, avec la réserve légale proposée, « Mise en paiement avant le JJ/MM/AAAA (neuf mois après la clôture) », « Payés le JJ/MM » par associé, « 2777 déposée le JJ/MM » et ses montants notés, l'IFU de l'année ; « Déposer une décision signée » et « Noter une distribution » (N18.3) au propriétaire et à l'expert-comptable déclaré (D3, D4 ; N18.6 ; M18.33) ;
  - l'avertissement de D4 pour un dirigeant travailleur indépendant (0512 : S. Renaud, gérant majoritaire) (F18.13) ;
  - à la suite de l'« EN CLAIR » : « PILIQI ne calcule ni ce prélèvement ni les prélèvements sociaux : la société les déclare sur la 2777 et les paie avant le 15 du mois qui suit le paiement. » (D4, LR18.5 ; F18.13).
- **Retiré** : rien.
- **Vitesse** : le solde du compte 455 dans `soldes_comptes_jour`, jamais `balances()` sur toutes les écritures (F18.22) ; les distributions des deux derniers exercices sur (societe_id, exercice).

### Écrans nouveaux (7)

- **N18.1 · Déposer les pièces de paie du mois.** Depuis R18.2 (gestionnaire de paie, signataire), E18.3 et N18.5 (propriétaire, expert-comptable déclaré) : mois, SIRET de l'établissement employeur, fichiers (bulletins en PDF, un par salarié ou un seul fichier, journal de paie, fichier DSN, compte rendu) ; les lignes par salarié du journal de paie (nom, poste, brut, cotisations salariales, prélèvement à la source, net), saisies ou reprises d'un fichier tableur du journal dont les colonnes se font correspondre une fois par société, et les cotisations patronales du mois ; les totaux en découlent ; un écart entre le brut et le net plus les retenues est signalé dans la page, sans appel au serveur et sans bloquer ; un dépôt du même mois remplace le précédent, qui reste lisible, après la confirmation « Ce dépôt remplace celui du JJ/MM par [nom]. » ; « Saisir l'écriture de paie » ouvre la saisie avec le journal de paie pour pièce, jamais une écriture passée seule ; chaque dépôt porte son jeton de demande répétée et se refuse après la fin du lien (D1, D2 ; M18.14, M18.27). Image à faire accepter.
- **N18.2 · Noter le dépôt de la DSN.** Mois, SIRET, date du dépôt, compte rendu en pièce jointe, état (déposée, rejetée et son motif) ; pour le cabinet lié, « au titre du mandat de [signataire], [qualité] », refusé sans signataire valable ; pour l'expert-comptable déclaré, « Noté par [nom], expert-comptable déclaré » ; la note arrête le rappel de l'« À faire » (D2 ; Q18.2 ouverte : aucun envoi). Image à faire accepter.
- **N18.3 · Déposer une décision des associés et noter une distribution.** Exercice ; nature (approbation des comptes, autre) ; date ; forme (assemblée ; consultation écrite ou acte signé de tous, seulement si la société a coché « prévue par les statuts » ; décision de l'associé unique ; « dépôt des comptes valant approbation » pour un associé unique dirigeant) ; PDF signé ; affectation (réserve légale proposée, autres réserves, report à nouveau, dividendes) ; par associé, le montant proposé au prorata des titres, modifiable avec un motif ; date de mise en paiement, refusée au-delà de neuf mois après la clôture sauf décision de justice jointe ; ensuite « Noter le paiement » par associé, « Dispense de prélèvement demandée le JJ/MM/AAAA », « Noter la 2777 » (date, base, prélèvement, prélèvements sociaux, pièce) ; l'avertissement de D4 pour un dirigeant travailleur indépendant ; « Saisir l'écriture » d'affectation et de distribution, la décision pour pièce. Juriste et signataire (R18.3), propriétaire et expert-comptable déclaré (E18.4, N18.6) (D3, D4). Image à faire accepter.
- **N18.4 · Variables du mois (échange « Paie »).** Le gestionnaire de paie envoie la demande avec sa date limite et la relance ; le propriétaire remplit le tableau, repris du mois précédent (seul il écrit au comptable, `comptes-et-equipe.md`, l. 67 ; les comptes qui ont l'autorisation « Paie » le lisent) : salarié, prime, heures supplémentaires, absences (nature fermée : congés payés, maladie, accident du travail, autre ; dates), entrée (date, contrat), sortie (date, nature : fin de contrat à durée déterminée, démission, licenciement, rupture conventionnelle, autre) ; message ; pièces jointes ; jamais de motif médical ni de certificat ; l'envoi porte son jeton de demande répétée ; marqué « Paie », il ne se lit que par les comptes de la société qui lisent la paie et, dans le cabinet, par le gestionnaire de paie et le signataire (`echanges-cabinet-client.md`, l. 21 ; D1 ; M18.15, M18.16). Pour l'expert-comptable déclaré, la même demande dans les échanges de la déclaration. Image à faire accepter.
- **N18.5 · Paie de la société pour l'expert-comptable déclaré.** Sous le partage « paie », il ouvre « Rémunérations » (E18.3) comme le propriétaire : tuiles, pièces par mois, DSN et leurs états, « Déposer les pièces du mois » (N18.1), « Noter le dépôt de la DSN » (N18.2) ; ses dépôts disent « Déposé par [nom], expert-comptable déclaré » ; à la fin de sa déclaration, ce qu'il a déposé reste à la société et sa page se ferme (LR18.8 ; M18.20, M18.35). Image à faire accepter.
- **N18.6 · Vie sociale et associés pour l'expert-comptable déclaré.** Sous le partage « juridique », il ouvre « Associés et dividendes » (E18.4) comme le propriétaire : associés et réglages juridiques en lecture et en écriture, décisions déposées, distributions, 2777 et IFU (N18.3) ; les échéances juridiques dans « Impôts et taxes » (Q17.2 a de l'étude 17) ; à la fin de sa déclaration, tout reste à la société (LR18.8 ; M18.20, M18.35). Image à faire accepter.
- **N18.7 · Dossier d'un foyer fiscal (espace du cabinet).** Créé par le propriétaire du cabinet, sans SIREN, avec sa propre équipe (`equipe-du-cabinet.md`, l. 51) : fiche (dirigeant, membres du foyer : nom et lien), pièces (avis d'imposition, IFU reçus, déclarations faites hors de PILIQI), notes, échéances (déclaration de revenus, impôt sur la fortune immobilière) datées par la table du calendrier fiscal ; « Accès réservé à l'équipe de ce dossier et au propriétaire du cabinet ; chaque consultation est inscrite au journal d'audit. » ; les documents que la société remet au dirigeant (bulletins, IFU, relevés de dividendes) s'y déposent comme pièces ; ni calcul d'impôt, ni télétransmission, ni lecture de la société (D7, Q18.5 a). Image à faire accepter.

### Défauts à proposer à l'éditeur

| Repère | Écran | Défaut | Ce qui l'exige |
|---|---|---|---|
| F18.1 | 095 (`societe/095-paie.webp`) | Image vide (0 octet) | À recapturer ; l'écran se juge sur `mcPaie` (M18.42) |
| F18.2 | 222, `PARTIES-ET-ECRANS.md` | Bulletins par salarié montrés au chef de mission (`RIGHTS.paul.paie` à 1) ; l'écran listé aussi pour Inès B. et Marc L. | `equipe-du-cabinet.md`, l. 38 et 40 ; M18.46 |
| F18.3 | `dosTabsBase` (`app-cab.js`, l. 218 à 220) | Onglets ouverts par une matrice de droits valable pour tout le cabinet (`can('paie', 1)`, `can('jur', 1)`, `can('prod', 1)`), sans les rôles du dossier, les partages du client ni la lettre de mission ; « Paie et DSN » réservé à 0427 par son numéro | `equipe-du-cabinet.md`, l. 38 et 40 ; `cabinets.md`, l. 37 ; D6 ; M18.24, M18.25 |
| F18.4 | 120, 222, 223 à 228 | « Publication réservée à Claire D. et Paul R. », « Dépôt réservé à Sarah V. et Claire D. », « Programmation réservée à Marc L. et Claire D. », par des noms | `equipe-du-cabinet.md`, l. 41 ; comme F17.5 ; M18.41 |
| F18.5 | 229 (`cabJur`) | Tous les dossiers à l'impôt sur les sociétés listés à tout juriste, dont 0655, où Marc L. n'a pas de rôle (`EQUIPE_DE_BASE['0655']`) | `isolation-et-lectures.md`, l. 39 ; `equipe-du-cabinet.md`, l. 40 ; M18.45 |
| F18.6 | 120 à 194 (`isCalc`), 083 (`pgImpots`) | Taux réduit de 15 % appliqué à tout dossier, sans ses conditions | CGI, art. 219, I, b ; D5 ; M18.11 |
| F18.7 | 120 (`isEst`, `isTxt`) | « 4e acompte du 15/12 (limité) 800 € au lieu de 3 470 € » ; « case « minoration » », dont le nom n'est pas vérifié sur le relevé d'acompte | CGI, art. 1668, 4 bis (dispense seulement) ; D5 |
| F18.8 | 083 (`pgImpots`) | « Impôt sur les sociétés 2027 · Estimation au 30/11 » calculée par PILIQI pour la société | `comptabilite.md`, l. 97 ; F10.12 de l'étude 10 ; D5 |
| F18.9 | 222 (`paieDec`), 095 (`mcPaie`) | « Vos salariés les reçoivent dans leur coffre-fort numérique » | C. trav., L. 3243-2 ; D1 ; M18.4 |
| F18.10 | 096 (`mcJur`) | « Le cabinet […] dépose les comptes au greffe : vous signez en ligne. » | D6 de l'étude 17 ; C. com., R. 221-3 ; D3 ; M18.7 |
| F18.11 | 222 (`A.paiecalc`, `A.paiepub`, `decBuls`, `bulletin()`) | Bulletins calculés et publiés dans PILIQI, avec leurs contrôles | Q18.1 a ; `cahier/5`, L71 ; C18.1 |
| F18.12 | 084 (`pgRemu`, sous `sc.fin`) | « Rémunérations » ouvert par les finances, sans l'autorisation « Paie » | `comptes-et-equipe.md`, l. 64 et 69 ; LR18.9 |
| F18.13 | 224, 085 | 20 000 € de dividendes d'un gérant majoritaire (0512), sans l'avertissement des cotisations sociales ; à 085, rien sur la 2777, l'IFU ni la mise en paiement sous neuf mois | code de la sécurité sociale, L. 136-3, 2° ; C. com., L. 232-13 ; CGI, art. 117 quater, 242 ter ; D4 ; M18.9, M18.10 |
| F18.14 | 222 (`A.dsn`) | « Déposer la DSN » inscrit un accusé « reçu de net-entreprises », sans canal choisi ; ni état « rejetée » ni compte rendu | `equipe-du-cabinet.md`, l. 30 et 31 ; Q18.2 ; D2 ; M18.28 |
| F18.15 | 223 à 228 (`A.agprog`) | « Consultation écrite des associés » proposée sans condition des statuts ; date bornée au 30/06 quel que soit le délai ; « Ordre du jour préparé automatiquement » | C. com., L. 223-27, L. 227-1 ; D3 ; M18.29 |
| F18.16 | 225, 227 (associé unique) | Approbation et dépôt montrés comme deux étapes, sans « le dépôt vaut approbation » | C. com., L. 223-31, L. 227-9 ; D3 ; M18.39 |
| F18.17 | `cahier/2`, partie 15 | Aucune table de la partie n'a d'uuid | `isolation-et-lectures.md` ; comme F17.23 ; M18.44 |
| F18.18 | `cahier/2`, `documents_remis` | Natures `bulletin_paie` et `dsn` lisibles par tout compte qui lit « Mon cabinet » | `comptes-et-equipe.md`, l. 69 ; IL18.2 ; M18.47 |
| F18.19 | 222 (`A.paiepub` : `addEntry(… 'PA' …)`) | L'écriture de paie passée seule à la publication | `comptabilite.md`, l. 26 et 27 (une écriture saisie naît au brouillard, avec sa pièce) ; D1 de l'étude 16 ; N18.1 |
| F18.20 | 229, 096 (sous-titres), `cahier/2` (`registres_juridiques`) | « registres » : PILIQI ne tient pas les registres légaux | C. com., R. 221-3 ; D3 |
| F18.21 | 120 à 229 | Bandeau « Écran proposé par le cahier des charges » | Démonstration, ne se code pas (comme F17.1) |
| F18.22 | 085 (`pgAssoc`) | Solde du compte 455 par `balances(d)`, qui parcourt toute la comptabilité | `developpement.md`, l. 74 et 75 ; M18.56 |
| F18.23 | 095 (`varsForm`), 222 (`varsTable`) | Absences en jours sans nature ni dates ; ni entrée ni sortie | D1 ; RGPD, art. 5 et 9 ; M18.5, M18.16, M18.26 |
| F18.24 | `cahier/1` (EF-M19-02, 03 et 05, EF-M20-07 à 09, EF-M22-07), plan à 26 modules (`bulletin.calculer`, `registre.inscrire`, `formalite.deposer`) | Calcul de la paie, coffre-fort, dépôt au guichet unique, registres et signature dans PILIQI, transmission de la déclaration de revenus | Q18.1 a ; D1, D3 ; Q18.5 a ; C18.1, C18.8 ; M18.58 |

### Messages et « À faire » de la partie

| Message | Où | D'où |
|---|---|---|
| « [Client] ne partage pas sa paie avec le cabinet. Seul son propriétaire peut l'ouvrir. » (« son juridique ») | R18.2, R18.3, R18.4 | D6 ; `cabinets.md`, l. 37 |
| « La lettre de mission de ce dossier ne prévoit pas [la paie / le juridique / le conseil]. » | R18.1 à R18.4 | D6 |
| « Une consultation ou un travail d'ordre juridique, fiscal ou social n'est permis qu'auprès d'un client dont le cabinet tient une mission comptable ou d'accompagnement déclaratif permanente, ou s'il est directement lié aux travaux comptables du cabinet (ordonnance n° 45-2138, art. 22). » | N17.6 de l'étude 17, à la signature | D6 |
| « Votre rôle dans ce dossier ne permet pas de [geste]. » | R18.1 à R18.4, N18.1 à N18.4, N18.7 | `equipe-du-cabinet.md`, l. 41 |
| « DSN de [mois] à déposer avant le JJ/MM » ; « DSN de [mois] : l'échéance du JJ/MM est passée et aucun dépôt n'est noté. » ; « DSN de [mois] rejetée : [motif]. » | « À faire » (LR18.10), R18.2, E18.1, E18.3 | D2 |
| « Remplacé le JJ/MM/AAAA par [nom] » ; « Ce dépôt remplace celui du JJ/MM par [nom]. » | N18.1, R18.2, E18.1, E18.3 | D1 |
| « Aucune paie ce mois : la DSN reste due tant que le compte de l'employeur n'est pas radié. » | R18.2, E18.3 | D2 |
| « Entrée de [nom] le JJ/MM : la déclaration préalable à l'embauche se fait avant l'embauche. » ; « Sortie de [nom] le JJ/MM : la fin du contrat se déclare dans les cinq jours ouvrés. » | R18.2 | C. trav., L. 1221-10 ; R. 133-14, II |
| « N'indiquez jamais le motif médical d'une absence ni ne joignez de certificat. » | N18.4, E18.1 | D1 |
| « Remettez-les à vos salariés : PILIQI ne les leur envoie pas. » | E18.1 | D1 |
| « Comptes [AAAA] à approuver avant le JJ/MM/AAAA » ; « Les comptes [AAAA] ne sont pas approuvés : le délai est passé. » | « À faire », R18.3, R18.4, E18.2 | D3 |
| « Dépôt des comptes signés avant le JJ/MM/AAAA : il vaut approbation » | R18.3, R18.4, E18.2 | D3 |
| « Les formalités se font sur le guichet unique, hors de PILIQI. » | R18.3 | D3 |
| « Dividendes décidés le JJ/MM : mise en paiement avant le JJ/MM/AAAA » ; « Dividendes payés le JJ/MM : déclaration 2777 avant le 15/MM » ; « IFU [année] à déposer avant le 15/02 » | « À faire », R18.3, E18.4 | D4 |
| « Pour [nom], travailleur indépendant, la part des dividendes au-delà de 10 % du capital, des primes d'émission et de ses comptes courants d'associé est soumise aux cotisations sociales. » | N18.3, R18.3, E18.2, E18.4 | D4 |
| « PILIQI ne calcule ni ce prélèvement ni les prélèvements sociaux : la société les déclare sur la 2777 et les paie avant le 15 du mois qui suit le paiement. » | E18.4 | D4 |
| « Les acomptes versés couvrent l'impôt estimé : le 4e acompte peut ne pas être versé. » | R18.1, 083 | D5 |
| « Estimation de [cabinet] du JJ/MM/AAAA : impôt [montant], acomptes versés [montant], solde estimé [montant] au JJ/MM/AAAA. » ; « Estimation de [nom], expert-comptable déclaré » | 083 (E10.5 de l'étude 10) | D5 |
| « Accès réservé à l'équipe de ce dossier et au propriétaire du cabinet ; chaque consultation est inscrite au journal d'audit. » | N18.7 | D7 |

### Lignes d'isolation à écrire

Dans `isolation-cabinets.md` (18 257 caractères au commit f3d7815c ; 20 898 après les lignes de l'étude 17 ; 22 278 après ces quatre lignes, sous le plafond, sans partage). Chacune se place au même niveau que ses voisines.

- **IL18.1** (« Espace d'un cabinet », sous l. 27, six espaces, qui donne déjà la lecture ; Q18.3 a) : « sous les partages « paie » et « juridique », les mêmes rôles y écrivent par le lien actif : le gestionnaire de paie et le signataire déposent les pièces de paie et notent les DSN, le juriste et le signataire notent les associés, déposent les décisions et notent les distributions et leurs 2777, chaque ligne visant le lien par (societe_id, lien_id) et son auteur par (cabinet_id, user_id) (décision de Claude, option recommandée, 13/12/2026) ; » (452 caractères)
- **IL18.2** (« « Mon cabinet » d'une société liée », sous l. 49, six espaces) : « une pièce de paie remise par le cabinet (bulletin, DSN et son compte rendu), comme un échange « Paie », pour les seuls comptes de la société qui lisent la paie (décision de Claude du 13/12/2026) ; » (205 caractères). Avec Q18.3 a, le cabinet lié dépose la paie dans la société (IL18.1) et ne la remet plus par `documents_remis` ; la ligne reste un filet : si les natures `bulletin_paie` et `dsn` restent dans `documents_remis`, ou si l'éditeur choisit une autre option de Q18.3, une pièce de paie remise ne s'ouvre jamais à tout compte qui lit « Mon cabinet » (M18.47, M18.59).
- **IL18.3** (« Liens entre cabinets et sociétés », après l. 60, quatre espaces) : « à la remise d'une estimation de l'impôt sur les sociétés ou d'une décision des associés préparée par le cabinet, le fichier, son empreinte, sa nature, son exercice, le nom de son auteur et la date, lus dans le cabinet, filtrés par le dossier, et copiés dans la société cliente du lien actif, depuis son contexte, par une tâche de PILIQI, jamais par un geste du cabinet (décision de Claude du 13/12/2026) ; » (412 caractères)
- **IL18.4** (« Liens entre cabinets et sociétés », après l. 62, quatre espaces) : « à la fin d'un lien, rien de ce que le cabinet a écrit dans la société sous les partages « paie » et « juridique » ne se copie ni ne s'efface : la société le garde ; un dépôt, une variable de paie ou une note du cabinet arrivée après la fin se refuse (décision de Claude, option recommandée, 13/12/2026) ; » (311 caractères)

Aucune autre ligne d'isolation : l'expert-comptable déclaré lit et écrit dans l'espace de la société, dans sa propre portée (`cabinets.md`, l. 98, complétée par LR18.8) ; le dossier foyer (N18.7) est une donnée du cabinet, sans lecture de la société.

### Lignes de règle à écrire

Mesures au commit f3d7815c, `LC_ALL=C.UTF-8 wc -m` ; les tailles « après » comptent les lignes des études 16 et 17 qui ne sont pas encore écrites. La longueur de chaque ligne est comptée avec son retrait et son retour à la ligne ; un ajout dans une ligne existante, sans retour à la ligne.

LR18.1 à LR18.7 forment un fichier nouveau, `missions-du-cabinet.md`, partie « autres missions » de « Cabinets d'expertise comptable » : `cabinets.md` est à 37 457 caractères après l'étude 17 et ne peut recevoir 5 691 caractères de plus. En-tête (767 caractères, avec les `paths`) :

```markdown
---
paths:
  - "app/Domain/Cabinets/**"
  - "app/Filament/Cabinet/**"
  - "tests/Feature/Cabinets/**"
  - "**/*{Paie,Dsn,Juridique,Associe,DecisionAssocies,Distribution,Dividende,EstimationIs,Foyer,Mission}*"
  - "**/*{Paie,Dsn,Juridique,Associe,DecisionAssocies,Distribution,Dividende,EstimationIs,Foyer,Mission}*/**"
---
# Missions du cabinet : paie, juridique, impôt sur les sociétés, foyer fiscal

Décisions de l'éditeur : elles s'appliquent à tout le code ; une nouvelle décision de ce thème s'ajoute ici, courte et claire, sans la discussion qui l'a amenée. Ce fichier est la partie « autres missions » de « Cabinets d'expertise comptable », mise à part pour la taille ; ses règles sont de celles-là, et les deux se lisent ensemble.

## Décisions de l'éditeur
```

| Repère | Fichier et place | Texte | Taille du fichier après |
|---|---|---|---|
| LR18.1 | `missions-du-cabinet.md`, premier point | « Missions d'un dossier (décision de Claude du 13/12/2026) : les onglets « Paie et DSN », « Juridique » et « Conseil et IS » d'un dossier ne s'ouvrent qu'aux rôles qui les lisent, et, pour un client lié, quand il accorde le partage correspondant (paie, juridique) et que la lettre de mission signée prévoit la mission ; sinon l'onglet dit ce qui manque, sans rien lire du client. Une mission juridique ou de conseil sans mission comptable ou d'accompagnement déclaratif permanente auprès du même client fait avertir le signataire, sans bloquer (ordonnance n° 45-2138, art. 22, 2°). PILIQI ne paie aucune dette du client : un paiement que le cabinet fait sous mandat se note (décret n° 2012-432, art. 151-3). » | ligne de 708 |
| LR18.2 | même fichier, après LR18.1 ; Q18.1 a | « Paie (décision de Claude, option recommandée, 13/12/2026) : PILIQI ne calcule aucun bulletin ; la paie se fait dans le logiciel du cabinet, de l'expert-comptable ou du prestataire. La société garde sous « Paie » ses pièces de paie (bulletins en PDF, journal de paie, DSN et son compte rendu), les montants de chaque salarié repris du journal de paie (brut, cotisations salariales, prélèvement à la source, net) et les totaux de chaque mois (effectif, brut, cotisations salariales et patronales, prélèvement à la source, net), déposés par le propriétaire, par l'expert-comptable déclaré ou, sous le partage « paie », par le gestionnaire de paie ou le signataire du cabinet lié ; l'écriture de paie se saisit depuis le journal de paie, sa pièce. Les variables du mois se recueillent par un échange « Paie » ; une absence n'y porte que sa nature utile à la paie (congés payés, maladie, accident du travail, autre), jamais un motif médical ni un certificat (RGPD, art. 9). PILIQI ne remet aucun bulletin à un salarié. Les pièces de paie se gardent dix ans, le double des bulletins jamais moins de cinq ans (C. com., L. 123-22 ; C. trav., L. 3243-4), et restent à la société à la fin d'un lien. » | ligne de 1 192 |
| LR18.3 | même fichier, après LR18.2 ; Q18.2 reste ouverte | « DSN (décision de Claude du 13/12/2026) : la DSN d'un mois est due le 5 du mois suivant pour un employeur d'au moins cinquante salariés qui paie dans le mois du travail, le 15 sinon, reportée au jour ouvrable suivant un jour férié ou non ouvré, et se dépose chaque mois, même sans salaire, tant que le compte de l'employeur n'est pas radié (code de la sécurité sociale, R. 133-14 et R. 243-6). Chaque DSN est « à déposer », « déposée » ou « rejetée » ; un dépôt fait hors de PILIQI se note, avec sa date et son compte rendu, par le propriétaire, l'expert-comptable déclaré, ou le gestionnaire de paie ou le signataire du cabinet lié, au titre du mandat du signataire ; une DSN passée sans dépôt noté entre dans l'« À faire » de qui la note. Les organismes prélèvent les cotisations sur le compte de la société : PILIQI ne paie rien. » | ligne de 834 |
| LR18.4 | même fichier, après LR18.3 | « Approbation des comptes (décision de Claude du 13/12/2026) : six mois après la clôture pour une SARL, une SA et une société à associé unique, le délai des statuts pour une autre SAS ; quand l'associé unique est le seul gérant ou le président, le dépôt au greffe des comptes signés dans ce délai vaut approbation (C. com., L. 223-26, L. 223-31, L. 225-100, L. 227-1, L. 227-9) ; la consultation écrite ne se propose que si les statuts la prévoient (L. 223-27). PILIQI ne tient pas les registres légaux et ne fait signer aucun procès-verbal : la décision signée se dépose en PDF sous « Juridique » de la société, avec sa date, sa forme et l'affectation du résultat, par le propriétaire, l'expert-comptable déclaré, ou le juriste ou le signataire du cabinet lié sous le partage « juridique ». Des comptes non approuvés six mois après la clôture font avertir le propriétaire et le juriste. » | ligne de 888 |
| LR18.5 | même fichier, après LR18.4 | « Dividendes (décision de Claude du 13/12/2026) : l'affectation du résultat propose d'abord la dotation à la réserve légale ; une distribution se note avec la décision qui la prend, après l'approbation des comptes sauf acompte sur dividende, le montant de chaque associé et sa mise en paiement, au plus tard neuf mois après la clôture (C. com., L. 232-10 à L. 232-13). Chaque paiement à une personne physique domiciliée en France fait rappeler dans l'« À faire » la déclaration 2777 et son paiement avant le 15 du mois qui suit, puis l'IFU avant le 15 février (CGI, art. 117 quater, 242 ter, 1671 C) ; PILIQI ne calcule ni ce prélèvement ni les prélèvements sociaux : il note les montants de la 2777 déposée. Pour un dirigeant travailleur indépendant, PILIQI avertit, sans la calculer, que la part des dividendes au-delà de 10 % du capital, des primes d'émission et de ses comptes courants d'associé est soumise aux cotisations sociales (code de la sécurité sociale, L. 136-3). » | ligne de 978 |
| LR18.6 | même fichier, après LR18.5 | « Impôt sur les sociétés (décision de Claude du 13/12/2026) : l'estimation de l'impôt et de ses acomptes est un travail du comptable, jamais un calcul de PILIQI pour la société. Dans le dossier, le collaborateur comptable ou le chef de mission la prépare sur la comptabilité, aux taux datés de l'exercice : le taux réduit seulement si le cabinet confirme un chiffre d'affaires d'au plus 10 millions d'euros et un capital entièrement libéré, détenu pour 75 % au moins par des personnes physiques (CGI, art. 219, I, b) ; la dispense d'un acompte seulement si les acomptes versés couvrent l'impôt estimé (art. 1668, 4 bis). Le chef de mission ou le signataire la remet ; la société la lit sous « Impôts et taxes » comme « Estimation de [cabinet] du JJ/MM/AAAA », où l'expert-comptable déclaré note la sienne. » | ligne de 806 |
| LR18.7 | même fichier, après LR18.6 ; Q18.5 a | « Foyer fiscal d'un dirigeant (décision de Claude du 13/12/2026) : son dossier se lit par l'équipe de ce dossier, selon ses rôles, et par le propriétaire du cabinet, chaque consultation inscrite au journal d'audit ; il ne tient que des pièces, des notes et des échéances. PILIQI n'y calcule ni l'impôt sur le revenu ni l'impôt sur la fortune immobilière et ne télétransmet aucune déclaration de revenus. » | 6 577 (fichier nouveau ; ligne de 404) |
| LR18.8 | `cabinets.md` (37 340 ; 37 457 après l'étude 17), l. 98, mots gardés, ajout après « (« Comptabilité » et partages : décision de l'éditeur du 12/12/2026) » ; Q18.3 a | « , « Rémunérations » sous le partage « paie » et « Associés et dividendes » sous le partage « juridique », où il dépose les pièces de paie et note les dépôts, les décisions et les distributions comme le cabinet lié (décision de Claude du 13/12/2026) » | 37 705 (248 caractères de plus) |
| LR18.9 | `comptes-et-equipe.md` (25 540), l. 64, mots gardés, ajout après « à un vendeur ni à un observateur » | «  ; « Rémunérations » et les pièces de paie ne s'y ouvrent qu'au propriétaire et aux administrateurs de tous les établissements qui ont aussi l'autorisation « Paie » (décision de Claude du 13/12/2026) » | 25 739 (199 caractères de plus) |
| LR18.10 | `tableau-de-bord.md` (16 558 ; 17 116 après l'étude 17), après l. 45 (deux espaces) | « « À faire » des missions (décision de Claude du 13/12/2026) : pour qui lit la paie, et pour les seuls établissements de sa portée, « DSN de [mois] à déposer avant le JJ/MM » puis, l'échéance passée sans dépôt noté, « DSN de [mois] : l'échéance du JJ/MM est passée et aucun dépôt n'est noté. », et « DSN de [mois] rejetée : [motif]. » ; pour qui lit le juridique et le propriétaire, « Comptes [AAAA] à approuver avant le JJ/MM/AAAA » puis « Les comptes [AAAA] ne sont pas approuvés : le délai est passé. », « Dividendes décidés le JJ/MM : mise en paiement avant le JJ/MM/AAAA », « Dividendes payés le JJ/MM : déclaration 2777 avant le 15/MM » et, en janvier, « IFU [année] à déposer avant le 15/02 » ; chacune s'arrête quand le fait est noté. » | 17 862 (ligne de 746) |
| LR18.11 | `developpement.md` (21 461 ; 22 452 après l'étude 17), sous « Tables de totaux et comptes de l'espace du cabinet », après l. 59 (quatre espaces) | « Paie (décision de Claude du 13/12/2026) : `totaux_paie_mois` (société, mois, SIRET employeur copié du journal de paie : effectif, brut, cotisations salariales et patronales, prélèvement à la source, net) et `lignes_paie_mois` (société, mois, SIRET employeur, une ligne par salarié), écrites au dépôt du journal de paie, filtrées côté société par les SIRET de la portée du compte, lues par « Paie », « Rémunérations » et l'onglet « Paie et DSN » du dossier ; les pièces de paie d'un mois sur l'index (societe_id, mois, nature), vingt lignes par page. » | 23 008 (ligne de 556) |
| LR18.12 | `comptabilite.md` (29 023 ; 29 849 après l'étude 17), l. 97, mots gardés, ajout après « remises par le cabinet lié » | « , et l'estimation de l'impôt sur les sociétés que le cabinet lié remet ou que l'expert-comptable déclaré note (décision de Claude du 13/12/2026) » | 29 993 (144 caractères de plus) |
| LR18.13 | `comptes-et-equipe.md`, l. 69, mots gardés, ajout après « l'autorisation de société « Paie » » ; M18.52 : la ligne complète une décision de l'éditeur sans la changer, en y appliquant l'isolation des établissements que `CLAUDE.md` met au-dessus des règles (« Produit » ; protocole de rigueur, point 2) | « , chacun pour la paie des seuls établissements de sa portée, par leur SIRET employeur, « À faire » compris (isolation des établissements ; décision de Claude du 13/12/2026) » | 25 911 (172 caractères de plus, avec LR18.9) |

Avec le fichier nouveau, le tableau de `CLAUDE.md` reçoit une ligne, après celle des « Cabinets d'expertise comptable » : « | Autres missions du cabinet : paie et DSN, approbation des comptes et décisions des associés, dividendes, estimation de l'impôt sur les sociétés, foyer fiscal | `missions-du-cabinet.md` | ». `CLAUDE.md` n'a pas de plafond ; aucune ligne d'isolation ne va dans `isolation-et-lectures.md` (36 999 après l'étude 17).

## 7. Contradictions

- **C18.1 · Le calcul de la paie (cahier contre cahier).** `cahier/1`, M19 (« Le cabinet établit la paie de ses clients dans Piliqi »), EF-M19-02 et 03 (calcul, paramètres, conventions collectives), le plan à 26 modules (`bulletin.calculer`, « bulletin juste au centime ») et `cahier/4` · EQ8, point 4 (« Le gestionnaire de paie établit la paie et dépose la DSN ») font calculer la paie par PILIQI ; `cahier/5`, L71, laisse le choix à l'éditeur ; aucune règle ne le dit. **Recommandation** : Q18.1 a ; EF-M19-02, 03 et 05, le module 18 du plan et L71 se corrigent à la prochaine mise à jour du cahier ; EQ8, point 4, se lit « établit la paie hors de PILIQI » (complément de la section 4).
- **C18.2 · Le dépôt de la DSN (règle contre règle et cahier).** `equipe-du-cabinet.md`, l. 30 : « chaque dépôt de DSN du dossier se fait au titre de son mandat et enregistre son nom ; sans signataire valable, rien ne part » ; l. 31 : PILIQI ne reçoit jamais les identifiants de net-entreprises.fr ; `cabinets.md`, l. 16, range la télétransmission de la DSN parmi ce qui n'existe qu'avec un cabinet lié ; `cahier/5`, L71, n'a choisi aucun partenaire. La ligne 30 ne porte pas la mention « décision de Claude » et vient du commit a1de4c1f, sous « Équipe du cabinet (décision du 07/12/2026) », alors que `cahier/4` · EQ8 la présente comme une « Décision de Claude ». **Recommandation** : Q18.2 reste ouverte (la lecture la plus sûre : décision de l'éditeur) ; rien ne part de PILIQI tant qu'elle n'est pas tranchée ; le dépôt noté (N18.2) vaut dans toutes les options.
- **C18.3 · Qui lit le foyer fiscal dans le cabinet (règle contre règle, et cahier).** `comptes-et-equipe.md`, l. 69, renvoie la lecture du foyer côté cabinet « aux rôles du dossier que désigne « Cabinets d'expertise comptable » » ; `equipe-du-cabinet.md`, l. 38, ne désigne de rôles que pour la paie et le juridique, et l. 51 donne au foyer « sa propre équipe » sans dire qui y lit quoi ; `cahier/1`, ENF-23, limite l'accès « aux rôles habilités », plus étroit que l. 40, où le propriétaire du cabinet lit tous les dossiers. **Recommandation** : D7 et LR18.7 (l'équipe du dossier foyer selon ses rôles, et le propriétaire du cabinet, chaque consultation tracée) ; la question de D7 au professionnel dit si le propriétaire doit en être écarté.
- **C18.4 · Le foyer fiscal lu par les comptes « Paie » (règle contre loi).** `comptes-et-equipe.md`, l. 69 (décision de l'éditeur du 07/12/2026) : paie et foyer fiscal se lisent, côté société, par le propriétaire et par les comptes qui ont l'autorisation « Paie » ; les revenus et le patrimoine d'un ménage ne sont pas des données de la société, et la minimisation (RGPD, art. 5, § 1, c, lu en résumé) les borne à qui en a besoin. **Recommandation** : Q18.4, qui reste ouverte ; l. 69 ne change pas sans la réponse de l'éditeur.
- **C18.5 · La 2777 du scénario R37 (cahier contre loi).** `cahier/1`, § 33, et `cahier/5` (recette de L77) : « 2777 déposée le 05/08/2027 avec 5 120 de prélèvement forfaitaire non libératoire », pour 40 000 € de dividendes, sans les prélèvements sociaux, que l'établissement payeur prélève aussi (code de la sécurité sociale, L. 136-7, I, 1°, et V) ; avec D4, PILIQI ne calcule ni l'un ni les autres. **Recommandation** : R37 vérifie que la 2777 déposée est notée avec ses montants (base, prélèvement, prélèvements sociaux) et que son échéance est rappelée, non un montant calculé ; à corriger à la prochaine mise à jour du cahier.
- **C18.6 · Où vivent la paie et la vie sociale (cahier contre règle et loi).** `cahier/2`, partie 15, met `bulletins_paie`, `declarations_sociales`, `associes`, `operations_juridiques` et `registres_juridiques` dans la société du cabinet et n'en donne au client qu'une copie remise (`documents_remis`) ; or le cabinet lié et l'expert-comptable déclaré ont les mêmes droits sur la société (`cabinets.md`, l. 15), l'employeur garde le double des bulletins (C. trav., L. 3243-4), le cabinet traite la paie pour le compte de son client (`equipe-du-cabinet.md`, l. 59), et ce que la société garde à la fin du lien attend l'éditeur (`cahier/2`, index, et `cahier/5`, « Écarts sans décision », point 2). **Recommandation** : Q18.3 a ; `cahier/2` se corrige (M18.59).
- **C18.7 · Qui désigne les lecteurs de la paie côté société (cahier contre règle).** `cahier/1`, RG-DR-09 : « aux personnes que l'administrateur désigne ou au dirigeant concerné » ; `comptes-et-equipe.md`, l. 69 : les comptes « à qui il [le propriétaire] coche l'autorisation de société « Paie » » ; `cahier/1`, l. 287, veut un bandeau « Accès réservé » qui « nomme qui peut les voir », que la maquette remplit de prénoms. **Recommandation** : la règle prime : c'est le propriétaire qui coche ; un bandeau, s'il est gardé, nomme le rôle ou l'autorisation (« Réservé au propriétaire et aux comptes qui ont l'autorisation « Paie » »), jamais des personnes (F18.4) ; RG-DR-09 se corrige.
- **C18.8 · Guichet unique, registres, signature et coffre-fort (cahier contre règle et décision).** `cahier/1`, EF-M20-07 (PILIQI dépose les formalités sur le guichet unique), EF-M20-08 et 09 (registres tenus et signés dans PILIQI), EF-M19-05 (coffre-fort numérique du salarié), et `equipe-du-cabinet.md`, l. 38, qui range les « registres » dans ce que lit le juriste ; D6 de l'étude 17 (dépôt des comptes noté, jamais fait par PILIQI), D3 et D1 ici (ni registre, ni signature de procès-verbal, ni remise de bulletin). **Recommandation** : D1, D3 ; EF-M19-05 et EF-M20-07 à 09 se corrigent à la prochaine mise à jour de `cahier/1` ; « registres » de l. 38 ne lit rien de plus, puisqu'aucun registre n'existe dans PILIQI (F18.20).

## 8. Sources lues

- [S1] Code général des impôts, édition de codes.droit.org du 21/11/2026, lu le 13/12/2026 : art. 117 quater, 200 A, 219 (rédaction de la loi n° 2026-103 du 19/02/2026), 242 ter, 242 quater, 1586 quater, 1668 (1 et 4 bis), 1671 C, 1679 quinquies, 1681 septies, 1731 A.
- [S2] Code de commerce, édition de codes.droit.org du 29/11/2026, lu le 13/12/2026 : L. 123-22, L. 223-26, L. 223-27 (rédaction de la loi n° 2024-537), L. 223-31, L. 225-100, L. 227-1, L. 227-9 (rédaction de l'ordonnance n° 2025-229), L. 232-10 à L. 232-13, L. 232-22, R. 221-3, R. 223-24, R. 225-106.
- [S3] Code de la sécurité sociale, édition de codes.droit.org du 11/12/2026, lu le 13/12/2026 : L. 131-6, L. 133-5-3, L. 136-3, L. 136-7 (rédaction de la loi n° 2026-103), L. 136-8 (rédaction de la loi n° 2026-534 du 25/06/2026, art. 65), R. 133-14 (rédaction du décret n° 2026-425 du 30/05/2026), R. 133-43, R. 133-44, R. 243-6.
- [S4] Code du travail, édition de codes.droit.org du 06/12/2026, lu le 13/12/2026 : L. 1221-10, L. 1221-13, L. 3243-2, L. 3243-4, R. 3243-1.
- [S5] Ordonnance n° 45-2138 du 19/09/1945, version du 10/01/2022 (fichier de l'étude 15), lue le 13/12/2026 : art. 2 et 22.
- [S6] Décret n° 2012-432 du 30/03/2012, dans le code de déontologie du Conseil national de l'Ordre des experts-comptables, édition de janvier 2024 (fichier de l'étude 15), lu le 13/12/2026 : art. 151, 151-1, 151-2, 151-3, 151-4.
- [S7] Code monétaire et financier, édition de codes.droit.org du 20/11/2026, lu le 13/12/2026 : L. 561-45-1, L. 561-46.
- [S8] Règlement (UE) 2016/679 (RGPD), art. 5, 9, 28 et 88, et règlement (UE) n° 910/2014, art. 26 : lus en résumé le 13/12/2026, non relus dans leur texte.
- [S9] CNIL, référentiel des durées de conservation en gestion des ressources humaines (2026) : lu en résumé (page de présentation) le 13/12/2026.
- [S10] Date de dépôt de l'IFU (« en principe le 15 février » ; le 16/02/2026 l'an dernier) : sites de professionnels, lus en résumé le 13/12/2026 ; annexe III au CGI, art. 49 E : non lu ; aucune source officielle pour 2028.
- [S11] BOFiP, BOI-IS-DECLA-20-10 (acomptes de l'impôt sur les sociétés) : non lu, la page en vigueur n'a pas été trouvée ; la limitation du dernier acompte par la doctrine n'est donc pas vérifiée (question de D5).
- [S12] Table du calendrier fiscal par millésime : D3 de l'étude 17 et sa source ([S10] de l'étude 17, calendrier fiscal de mai 2027 sur impots.gouv.fr) ; les dates de la DSN viennent ici de [S3], non du calendrier.
- [S13] Loi n° 2026-534 du 25/06/2026, art. 65 (taux de 10,6 % de L. 136-8, I, 2°) : lue dans le code [S3] seulement ; sa date d'effet pour les revenus distribués en 2026 et 2027 n'est pas vérifiée (question de D4).

Jours vérifiés au calendrier : le 15/01/2028 est un samedi (DSN de décembre au lundi 17/01/2028, comme la maquette) ; le 15/12/2027, un mercredi ; le 15/02/2028, un mardi ; le 15/05/2028, un lundi ; le 30/06/2028, un vendredi.

Non lus : Légifrance (réponse 403 à la lecture automatique) ; le cahier technique de la DSN ; les formulaires 2571, 2572, 2777 et 2561 (la case « minoration » de 120 n'est pas vérifiée, F18.7) ; les conventions collectives ; le texte du RGPD et celui du référentiel de la CNIL ([S8], [S9]).

Lus aussi, sans être des sources de droit : `cahier/1`, § 20 et 23 à 29, § 33 (R30 à R37), RG-DR-09, l. 287, ENF-23 ; `cahier/2`, partie 15 et ses tables, `documents_remis`, `echeances_dossier`, `missions_dossier`, `referentiel_autorisations_societe`, `referentiel_partages_dossier`, index ; `cahier/4`, EQ8, EQ15, R99, R171, R173, R180 à R185, R220 à R224, S11 ; `cahier/5`, § 3.10, L71 à L77, recette de R34 et R37, « Écarts sans décision » ; le plan à 26 modules (module 18) ; les études des parties 10, 13 à 17.

## 9. Pour les pages légales du site public

À copier dans `cahier/9-site-public/pages-legales.md`.

### 9.1 Mentions légales

Rien de nouveau.

### 9.2 Politique de confidentialité

- **PC18.1 · La paie de vos salariés.** « Quand vous, votre expert-comptable ou votre cabinet déposez dans PILIQI les pièces de paie de votre société (bulletins, journal de paie, déclaration sociale nominative et son compte rendu), PILIQI les garde pour votre société, comme ses autres pièces, dix ans, avec les montants de chaque salarié repris du journal de paie. Elles ne se lisent que par vous, par les comptes à qui vous avez donné l'autorisation « Paie », chacun pour les établissements qu'il gère, par votre expert-comptable déclaré si vous lui partagez la paie, et, dans votre cabinet lié, par son gestionnaire de paie et son expert-comptable signataire ; chaque consultation d'un bulletin est inscrite au journal d'audit. Les variables du mois ne portent que la nature d'une absence, jamais son motif médical. PILIQI agit comme sous-traitant de votre société. » (D1, IL18.1, IL18.2)
- **PC18.2 · Vos associés et leurs dividendes.** « PILIQI garde, pour votre société, la liste de ses associés, ses décisions déposées et ses distributions de dividendes, avec les montants que vous notez ; votre cabinet lié et votre expert-comptable déclaré les lisent si vous leur partagez le juridique. » (D3, D4)
- **PC18.3 · Le foyer fiscal d'un dirigeant.** « Quand votre cabinet suit votre foyer fiscal dans PILIQI, les pièces et notes de ce dossier sont des données du cabinet, lues par l'équipe de ce dossier et par le propriétaire du cabinet, chaque consultation inscrite au journal d'audit ; PILIQI n'y calcule aucun impôt et ne transmet aucune déclaration. » (D7 ; à revoir selon la réponse à Q18.4)

### 9.3 Conditions générales d'utilisation

- **CG18.1 · Paie.** « PILIQI ne calcule aucun bulletin de paie, ne remet aucun bulletin aux salariés et ne tient aucun registre du personnel : l'employeur et le professionnel qui fait sa paie en répondent. PILIQI ne paie aucune cotisation : les organismes la prélèvent d'après la déclaration sociale nominative. » (D1, D2 ; Q18.1 a)
- **CG18.2 · Déclaration sociale nominative.** « Tant que l'éditeur n'a pas annoncé un service de dépôt, PILIQI ne dépose aucune déclaration sociale nominative : la société ou son professionnel la dépose sur net-entreprises.fr, puis peut en noter le dépôt dans PILIQI. » (Q18.2, ouverte : à réécrire selon la réponse)
- **CG18.3 · Vie de la société.** « PILIQI ne tient pas les registres légaux de la société, ne fait signer aucun procès-verbal et ne dépose aucune formalité : la société garde dans PILIQI ses décisions signées et note ses dépôts. Les délais affichés (approbation des comptes, mise en paiement des dividendes, déclaration 2777, IFU) sont des rappels ; la société vérifie ceux de ses statuts. » (D3, D4)
- **CG18.4 · Impôt sur les sociétés et dividendes.** « PILIQI n'estime pas l'impôt sur les sociétés et ne calcule ni le prélèvement ni les prélèvements sociaux sur les dividendes : l'estimation que vous lisez est celle de votre cabinet ou de votre expert-comptable, avec sa date. » (D4, D5)

### 9.4 Cookies et traceurs

Rien de nouveau.

## 10. Pour les pages de présentation du site public

À copier dans `cahier/9-site-public/`, page « Pour les cabinets » et page « Votre expert-comptable ».

- Pour les cabinets : « La paie de vos clients, faite dans votre logiciel, déposée dans leur espace : bulletins, journal et DSN, rangés mois par mois, lus par votre gestionnaire de paie et par eux seuls. »
- Pour les cabinets : « Les variables du mois demandées et reçues dans un échange « Paie », avec les entrées et les sorties. »
- Pour les cabinets : « Les approbations de comptes, les dividendes et les 2777 de tous vos dossiers, par échéance, selon la forme de chaque société. »
- Pour les cabinets : « L'estimation de l'impôt sur les sociétés, préparée dans le dossier et remise au client avant le 15 décembre. »
- Pour les sociétés : « Vos bulletins, vos DSN et vos décisions d'associés restent chez vous, même si vous changez d'expert-comptable. »
- Pour les sociétés : « Un rappel avant chaque échéance de votre vie sociale : approbation des comptes, mise en paiement des dividendes, déclaration 2777. »
- À ne pas écrire : « paie calculée par PILIQI », « DSN déposée par PILIQI », « coffre-fort numérique », « signez vos procès-verbaux en ligne », « formalités déposées au greffe par PILIQI », « registres tenus dans PILIQI », « impôt calculé automatiquement » (C18.1, C18.2, C18.8, F18.8 à F18.11).
