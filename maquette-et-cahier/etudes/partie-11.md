# Étude de complétude · partie 11 : tableaux de bord, graphiques, téléchargements par période, comptabilité de la société

Faite le 12/12/2026 sur la maquette de la branche `claude/sauvegarde-maquette-cahier` (lue sans rien modifier) :

- les écrans de la partie (`PARTIES-ET-ECRANS.md`) : 001 et 040 « Tableau de bord » d'un établissement (responsable), 028 « Tableau de bord » d'un vendeur, 014 et 053 « Télécharger les documents » d'un établissement, 075 « Bonjour » (accueil de la société, point discuté D9), 108 « Télécharger les documents » de la société ; et 093 « Comptabilité », rangé à la partie 16 mais seul écran où la société voit sa comptabilité, analysé ici pour ce qu'elle en voit ; images vues : 001, 014, 028, 040, 053, 075, 093 et 108. La banque (092, point discuté D11) reste à la partie 10, qui reçoit ici l'affectation comptable de chaque opération (N11.7) ; « Déclarations » (094, point discuté D12) reste à la partie 17 ;
- leur code : `maquette/demo/app-dash.js` (`pgEtabDash`, `graphiquesDuEtablissement`, `dbAFaire`, `dbNet`, `dbEcart`, `dbAEncaisser`, `dbVoit`), `app-real3.js` (`pgSocDash`, `chiffresCles`, `voitLesGraphiques`, `grilleDesGraphiques`, `barresSvg`), `app-real4.js` (`pgTelecharger`, `bornesDuRaccourci`), `app-etab2.js` (pièces des charges téléchargées), `app-fin2.js` (`socDash`, état de l'image 075), `app-soc.js` (`mcCompta`) ;
- `cahier/2-base-de-donnees` : `partie-12-tableau-de-bord-et-notifications.md`, `preferences_tableau_de_bord.md`, `telechargements_documents.md`, et, pour comparer, les tables comptables du dossier du cabinet (`partie-13-production-comptable-du-cabinet.md`, `exercices_dossier.md`, `journaux_dossier.md`, `ecritures.md`, `lignes_ecriture.md`, `lettrages.md`, `lignes_lettrage.md`, `immobilisations.md`, `fec_generes.md`) : aucune table de totaux, aucune table comptable de la société ;
- `cahier/4` : S11, D12, R10, R14, R33, R51 et R89 (écrite le 12/12/2026) ; `cahier/5`, lots L28, L29, L36 et L37 ;
- les règles, lues en entier : `CLAUDE.md`, `tableau-de-bord.md`, `comptabilite.md`, `nouveau-piliqi.md` (relue après sa modification du 12/12/2026) ; lues par recherche ciblée sur les tableaux de bord, les totaux, les téléchargements, la comptabilité et leurs lectures : `developpement.md` (« Vitesse »), `emails-audit-fichiers.md`, `comptes-et-equipe.md`, `charges-et-tva.md`, `cabinets.md`, `isolation-et-lectures.md`, `paiements-et-avoirs.md` (relue après sa modification du 12/12/2026), `caisse-et-clotures.md`, `achats-et-stock.md`, `facture-electronique.md`, `tva-exigible-et-regimes.md`, `documents-de-vente.md`, `ecrans.md`, `outillage.md` ;
- comme documents de travail, jamais comme règles : le texte de règle RP6 du plan comptable mis de côté (« Comptabilité de la société », avec ses questions QE8, QE14 à QE16 et QE19 à QE24) ;
- les études des parties 3 (E3.8, F3.4), 4 (M4.48, M4.49, F4.1), 5 (M5.48, E5.11, E5.12, N5.9, F5.12), 6 (M6.39, N6.9, E6.4, E6.10, E6.14), 7 (E7.9), 8 (M8.54, E8.10, E8.11), 9 (M9.42, E9.8, E9.13) et 10 (M10.36, M10.45, N10.5, Q10.1 à Q10.3, F10.6, C5), citées sans les refaire.

Deux décisions de l'éditeur du 12/12/2026 s'appliquent à toute l'étude : la comptabilité de la société ne se modernise pas, ses écrans existants se gardent et se complètent seulement (Q11.1, `nouveau-piliqi.md`) ; le vendeur rend au client par un avoir ou par un remboursement, que PILIQI note avec son mode sans faire aucune opération de banque (`paiements-et-avoirs.md`, cahier/4 · R89), dont cette étude tire l'écriture, les totaux et les téléchargements (D3).

Les numéros d'écrans sont ceux de la galerie (`PARTIES-ET-ECRANS.md`, liste des 229), comme dans les études précédentes.

Repères utilisés dans tout le texte :

- M11.1 à M11.57 : manques ;
- D1 à D10 : décisions de droit de cette étude, à numéroter dans `cahier/4` par le coordinateur ; « cahier/4 · R51 » : une entrée existante ; « M6.39 de l'étude de la partie 6 » : un repère d'une autre étude ;
- Q11.1 (tranchée par l'éditeur le 12/12/2026) et Q11.2 à Q11.4 : questions pour l'éditeur ;
- N11.1 à N11.14 : nouveaux écrans ; E11.1 à E11.6 : écrans existants analysés ; F11.1 à F11.10 : défauts ;
- C1 à C4 : contradictions ;
- [S1] à [S9] : sources (section 8).

« Société » désigne l'entreprise cliente de PILIQI, « établissement » chacun de ses SIRET ; les écrans qui disent encore « magasin » sont cités tels quels, et le défaut renvoie à F3.4. « Qui tient la comptabilité » désigne, selon Q11.2, le propriétaire ou l'expert-comptable déclaré pour un exercice en « Tenue dans PILIQI » ; « comptable » désigne, comme dans `charges-et-tva.md`, le cabinet lié ou l'expert-comptable déclaré. La partie couvre le tableau de bord de chaque établissement et celui de la société, leurs chiffres clés et leurs graphiques, les téléchargements des documents d'une période, et la comptabilité générale de la société (étape 5) en « Tenue dans PILIQI » ; la production comptable du cabinet reste aux parties 16 et 17.

## 1. En bref

**La partie a ses règles de tableau de bord, et la maquette les dessine presque toutes : « À faire », « Aujourd'hui », quatre chiffres clés, dix-neuf graphiques à choisir et filtrer sans appeler le serveur, téléchargements d'une période avec leurs pièces. Il lui manque surtout la comptabilité de la société elle-même : `comptabilite.md` dit que PILIQI la tient, mais rien ne dit qu'une écriture s'enregistre, se numérote, se valide et se fige, ni ce que sont le grand livre, la balance, le lettrage, la clôture, le FEC, les comptes annuels ou la liasse, et aucun écran ne les montre hors de la carte « Tenue par le cabinet » de 093. Aucun graphique ni aucun chiffre clé n'a sa table de totaux au cahier 2 : chacun la reçoit ici, avec son grain et le moment où elle s'écrit. Les écrans existants sont proches des règles, mais « À surveiller » n'existe pas, « Exercice en cours » suit l'année civile, la TVA estimée se montre à qui ne doit pas la voir et 108 écrit ses dates mois avant jour.**

- **57 manques :** droit 13, besoins des professionnels 8, écrans et états 9, pour le lot du code 27.
- Les plus lourds :
  - les écritures de la société enregistrées en ajout seul, numérotées, validées, les mois figés et centralisés (M11.1 à M11.3, D1, D2) ;
  - le FEC, les comptes annuels, la liasse et le bilan d'ouverture, décrits par leur seul nom (M11.7 à M11.10, D4, D6 à D8) ;
  - qui tient la comptabilité, alors que l'expert-comptable déclaré, qui doit produire le FEC, n'a pas de page « Comptabilité » (M11.14, Q11.2, C1, C2) ;
  - une table de totaux pour chaque graphique et chaque chiffre clé, aucune n'étant au cahier 2 (M11.31 à M11.51) ;
  - le remboursement noté, sans écriture, sans total et sans ligne dans les téléchargements (M11.13, D3).
- 10 décisions de droit :
  - D1 : écritures enregistrées en ajout seul, numérotées sans trou par journal, validées ; chaque mois figé au plus tard le 1er du deuxième mois qui le suit ; une opération tardive va au premier jour ouvert, avec sa date de survenance ;
  - D2 : une écriture par document, la caisse par clôture du jour ; les comptes du PCG en vigueur et les subdivisions de PILIQI, dans une table datée ;
  - D3 : le remboursement noté : `411` contre `530` en espèces, `5115` par carte, `5118` en ligne, ou `4674` « Remboursements aux clients à rapprocher » par chèque ou par virement, à sa date, compté à part des encaissements, à rapprocher de la banque sauf en espèces, avec sa ligne au relevé des encaissements et au livre des recettes ;
  - D4 : le FEC en dix-huit champs, d'un exercice clos, contrôlé avant sa remise, avec sa description ; la colonne de l'établissement (19e) posée au professionnel ;
  - D5 : la documentation de la comptabilité, rédigée et datée par PILIQI, une version par changement de règle ;
  - D6 : les comptes annuels au modèle de la taille de la société, arrêtés dans PILIQI ; le dépôt et la déclaration de confidentialité rappelés, jamais faits ;
  - D7 : la liasse fiscale préparée depuis la balance, jamais transmise par PILIQI ;
  - D8 : le bilan d'ouverture du premier exercice tenu dans PILIQI, importé d'un FEC ou d'une balance, ou saisi ; un exercice commencé avant l'arrivée se tient hors de PILIQI ;
  - D9 : les documents comptables gardés dix ans, dans l'export complet, avec la liste des effacements ;
  - D10 : le micro-entrepreneur n'a que ses livres, ni clôture, ni comptes annuels, ni liasse ; le registre des achats reprend aussi les charges d'achat.
- Compléments de `cahier/4` : S11 (la comptabilité dans l'export complet), D12 (registre des achats, remboursement au livre des recettes), R89 (écriture, totaux et téléchargements du remboursement), R33 (exercice décalé), R51 (stock à l'inventaire).
- Q11.1 tranchée par l'éditeur le 12/12/2026 (réponse a) : la comptabilité de la société ne se modernise pas.
- 3 questions pour l'éditeur, avec mon choix par défaut :
  - Q11.2 : le propriétaire et l'expert-comptable déclaré tiennent la comptabilité, l'administrateur de tous les établissements la lit (a) ;
  - Q11.3 : aucun plan de comptes personnalisable (a) ;
  - Q11.4 : PILIQI prépare la liasse et ne la transmet pas (a).
- 14 nouveaux écrans : « Tenue de l'exercice », « Écritures », « Saisir une écriture », « Grand livre », « Balance », « Lettrage », « Affecter une opération » et « Remboursements à rapprocher » (ajoutés à N10.5), « Immobilisations », « Travaux d'inventaire », « Clôture de l'exercice » en six étapes, « Comptes annuels et liasse », « Fichier des écritures comptables », « Livre des recettes et registre des achats », « Bilan d'ouverture » ; tous au style des écrans acceptés de l'espace de la société, jamais au style modernisé du cabinet.
- Écrans existants : 6 entrées analysées pour 8 écrans (images 001, 014, 028, 040, 053, 075, 093 et 108 vues) : toutes incomplètes ; aucune ne montre le tableau de bord du propriétaire dans un établissement.
- 10 défauts, dont « À faire » sans boutons ni « À surveiller » (F11.2), la TVA estimée montrée à qui voit une partie seulement de la société (F11.4), le chiffre clé des achats toujours montré (F11.6), « Exercice en cours » sur l'année civile (F11.7), des charges dites « Pièce manquante » parmi les charges validées (F11.8), les dates de 108 en mois/jour (F11.9) et un tableau de bord d'établissement prévu pour un compte du cabinet (F11.10).
- 4 contradictions : les pages de l'expert-comptable déclaré et sa comptabilité (C1), la lecture des écritures de tous les établissements limitée à l'export (C2), les charges de « Toute la société » dans le panneau d'un établissement (C3), les totaux de la société (C4, extension de C5 de la partie 10). Celle entre « rien n'est remboursé » et la décision du 12/12/2026 est levée par les règles réécrites le même jour.
- Ce qui reste incertain :
  - le format du FEC lu par extraits dans le BOFiP (BOI-CF-IOR-60-40-20) : la 19e colonne de l'établissement, que le BOFiP ouvre aux comptabilités par établissement, attend le professionnel (D4) ;
  - les modes de dépôt de la liasse et ses formulaires, lus en résumé (D7, Q11.4) ; le millésime 2027 de la liasse n'est pas lu ;
  - l'édition du LPF du 01/10/2026 dit encore six ans à L. 102 B : les dix ans de la loi n° 2026-534 n'y sont pas reportés (D9, S11) ;
  - le règlement ANC n° 2022-06, lu en résumé, son effet lu dans le PCG consolidé ;
  - le contenu exact du registre des achats d'un restaurateur ou d'un hébergeur, charges d'achat comprises (D10) ;
  - le compte d'un remboursement par chèque ou par virement, subdivision `4674` de `467`, de `511` ou compte `512` (D3) ;
  - la numérotation des écritures par journal plutôt que continue pour toute la société (D1) ;
  - les délais d'approbation des comptes et de dépôt de la déclaration de résultat, non lus ([S9]) : D6 pose au professionnel la question de leur entrée dans l'« À faire », et le lot les lit avant de les citer.

## 2. Ce qui est complet

Ce que les règles décident et que la maquette dessine déjà, pour un établissement de revente et pour une société avec un cabinet lié.

| Point | Où c'est décidé | Où c'est dessiné | Conformité |
|---|---|---|---|
| « Bonjour », puis le rôle de la personne | `tableau-de-bord.md` | 001, 028, 040 (« Responsable du magasin de Montreuil », « Vendeur du magasin Vincennes · Château ») | Conforme, hors le mot « magasin » (F3.4, F4.1, F5.12) |
| Raccourcis selon les droits (« Caisse », « Nouvelle facture », « Nouveau devis ») | `tableau-de-bord.md` | 001, 028, 040 | En partie : F11.1 |
| « Aujourd'hui » : ventes du jour TTC puis HT, nombre de tickets et de factures, avoir déduit, encaissé par mode, panier moyen TTC, « Ma caisse » | `tableau-de-bord.md` | 001, 028 (« 5,00 € TTC · 4,17 € HT · 2 tickets, 0 facture · 1 avoir déduit »), 040 | En partie : M11.24, F11.3 |
| Chiffre d'affaires ou « Mes ventes » de la semaine, du mois et de l'année, avec l'écart arrêté au même jour | `tableau-de-bord.md` | 001, 028 (« − 3 % », « − 7 % »), 040 ; `dbEcart` (app-dash.js) | Conforme à l'écran ; sa lecture : F11.3 |
| Dernières ventes, stock à surveiller | `tableau-de-bord.md` | 001, 028 (« Mes dernières ventes »), 040 ; `dbStock` | Conforme ; la lecture du stock : E5.11 de l'étude de la partie 5 |
| Filtres d'urgence (« Tout », « Urgent », « En attente », « Pour information ») sans appel au serveur | `tableau-de-bord.md` | `dbAFaire` (`A.dbfilt = affichage(…)`) | Conforme dans le code ; la partie « À surveiller » manque (M11.22) |
| Aucun menu n'affiche de nombre | `tableau-de-bord.md` | 001, 014, 028, 040, 053, 075, 108 | Conforme |
| Ni graphique ni chiffre clé pour un vendeur, ni pour un responsable sans la case | `tableau-de-bord.md`, `comptes-et-equipe.md` | 028, 001, 040 (aucun graphique) | Conforme |
| Les dix-neuf graphiques, leurs cartes (type, « Monter », « Descendre », croix, « Voir les chiffres »), « Ajouter un graphique », « Comparer avec l'année précédente » | `tableau-de-bord.md` | `GRAPHIQUES`, `carteGraphique`, `grilleDesGraphiques` (app-real3.js), espace de la société | En partie : quatre graphiques dessinés, les quinze autres disent « La maquette n'a pas les données » ; F11.4, F11.5, F11.6 |
| Période « 12 derniers mois » par défaut, « Année 2027 (exercice en cours) » quand l'exercice finit en décembre | `tableau-de-bord.md` | `grilleDesGraphiques` | Conforme |
| Aucun filtre d'établissement dans le panneau d'un établissement | `tableau-de-bord.md` | `pgEtabDash` | Conforme |
| Changer la période, l'établissement, la comparaison, l'ordre ou retirer une carte, sans appel au serveur | `tableau-de-bord.md` (décision du 09/12/2026) | `CH.grper`, `CH.gretab`, `CH.grcmp`, `A.grmonte`, `A.grretire` (tous par `affichage`) | Conforme ; la maquette ne retient pas les préférences, ce que fait la base (`preferences_tableau_de_bord`) |
| Totaux de chaque établissement dans l'espace d'administration, sans nom de client | `tableau-de-bord.md`, `isolation-et-lectures.md` | `pgSocDash` (« Vos établissements » : SIRET, état, à encaisser, restant dû, dont en retard, à faire) | En partie : M11.26 ; les nombres « À faire » y sont tirés au hasard par la maquette (`tirage`) |
| Téléchargement par période : calendrier, types, origine des achats, « Seulement ceux dont la pièce du fournisseur manque », charges validées ou toutes, PDF (ZIP) ou récapitulatif (CSV), préparation en arrière-plan, lien de sept jours, liste des sept derniers jours | `emails-audit-fichiers.md` | 014, 053, 108 | En partie : M11.27, F11.7, F11.8, F11.9 |
| Charges choisies par leur mois de TVA | `emails-audit-fichiers.md` | 108 (« celles des mois que la période touche, même en partie ») | Conforme |
| Jours du calendrier de chaque établissement | `caisse-et-clotures.md`, `emails-audit-fichiers.md` | 108 (« Les jours sont ceux du calendrier de chaque magasin ») | Conforme, hors « magasin » |
| Chaque téléchargement au journal d'audit | `emails-audit-fichiers.md` | `A.dlgo` (« Documents téléchargés par période », app-real4.js) | Conforme |
| Consultation de la comptabilité tenue par le cabinet | `comptabilite.md`, `cabinets.md` | 093 (« Tenue par le cabinet, consultable par vous à tout moment ») | Conforme pour cet état ; l'écran est analysé à la partie 16 |
| « Achats à vérifier », médiateur, plateforme agréée, ventes dans l'Union dans l'« À faire » de la société | `tableau-de-bord.md` | N5.9 (étude de la partie 5), E7.9, E9.8 | Dessinés ou demandés dans ces études-là |

## 3. Ce qui manque

Chaque manque dit ce qui manque, puis où l'étude le traite.

### 3.1 Droit

- **M11.1 · Les écritures de la société ne sont ni gardées, ni numérotées, ni validées.** `comptabilite.md` dit que PILIQI tient « écritures générées depuis chaque document et écritures saisies », sans dire si elles s'enregistrent ; cahier/5 · L37 attend « leurs tables, ou la décision qu'ils se calculent depuis les documents » ; le travail mis de côté (`plan-comptable-rp6.md`) les calcule « à chaque lecture depuis les montants enregistrés » et ne les garde « dans aucune table ». Or des documents informatiques ne tiennent lieu de livre-journal que s'ils sont « identifiés, numérotés et datés dès leur établissement » (PCG, art. 1021-1 ; C. com., R. 123-173) ; le caractère définitif vient d'une « procédure de validation, qui interdit toute modification ou suppression de l'enregistrement » (PCG, art. 1031-3) ; le FEC classe les écritures « dans l'ordre chronologique de validation » (LPF, A. 47 A-1, VII) et les numérote « sans rupture ni inversion » (BOFiP, § 40 et 100) [S1] [S2] [S5] [S7]. Une écriture recalculée à chaque lecture n'a ni numéro stable ni date de validation, et elle changerait si une règle de génération changeait. → D1.
- **M11.2 · Aucune clôture des périodes.** « Une procédure de clôture destinée à figer la chronologie et à garantir l'intangibilité des enregistrements est mise en œuvre au plus tard avant l'expiration de la période suivante » ; une opération d'une période figée « est enregistrée à la date du premier jour de la période non encore clôturée, avec mention expresse de sa date de survenance » (PCG, art. 1031-4) [S5]. Aucune règle ne fige un mois de la comptabilité ; seules les clôtures de la caisse existent (`caisse-et-clotures.md`), qui ne sont pas celles du livre-journal. → D1.
- **M11.3 · Le livre-journal ne centralise pas ses journaux.** Les journaux auxiliaires (un par établissement et par nature, d'après RP6) sont « centralisés au moins mensuellement sur le livre-journal et le grand livre » (PCG, art. 1021-2 ; C. com., R. 123-176), alors que le FEC se donne « hors écritures de centralisation » (A. 47 A-1, VII ; BOFiP, § 60 et 63). Les deux se concilient : la centralisation est une édition, jamais une écriture enregistrée ; aucune règle ne le dit. → D1.
- **M11.4 · Aucune documentation des procédures comptables.** « Une documentation décrivant les procédures et l'organisation comptables est établie […] ; cette documentation est conservée aussi longtemps qu'est exigée la présentation des documents comptables » (PCG, art. 1011-2 ; C. com., R. 123-172) ; une comptabilité informatisée donne accès « à la documentation relative aux analyses, à la programmation et à l'exécution des traitements » (PCG, art. 1011-4 ; LPF, L. 13, IV) [S1] [S2] [S5]. PILIQI, qui génère les écritures, est seul à savoir comment : sans cette documentation, la société ne peut pas la présenter. → D5.
- **M11.5 · Ce qui justifie une écriture de la caisse.** Les ventes au ticket se comptent par milliers (108 liste 385 documents pour un mois d'un seul établissement, presque tous des tickets du client comptoir). Le droit admet la récapitulation : « Les opérations de même nature, réalisées en un même lieu et au cours d'une même journée, peuvent être récapitulées sur une pièce justificative unique » (PCG, art. 1032-2) ; l'enregistrement « par récapitulation au moins mensuelle […] à la condition de conserver tous les documents permettant de vérifier ces opérations jour par jour, opération par opération » (art. 1031-2 ; C. com., R. 123-174) ; le BOFiP accepte les écritures agrégées issues d'applications métiers (§ 65) [S5] [S7]. Aucune règle ne dit le grain des écritures générées. → D2.
- **M11.6 · Le plan de comptes n'est écrit nulle part.** `comptabilite.md` nomme un « plan de comptes » sans le décrire ; le travail mis de côté propose le PCG 2026 et une liste de subdivisions de PILIQI (`530`, `5115` à `5118`, `4216`, `4471`, `4671`, `4672`, `4673`, `4681`, `4452`, `44573`, `44574`, `44583`). Le PCG consolidé au 01/01/2026 intègre le règlement n° 2022-06, applicable aux exercices ouverts depuis le 01/01/2025 : `657` et `757` portent les cessions d'immobilisations, `658` s'intitule « Pénalités et autres charges » et `758` « Indemnités et autres produits » [S5] [S6]. L'entité « établit un plan de comptes conforme » et peut le subdiviser ; « La compensation des comptes est interdite » (PCG, art. 1011-5) [S5]. → D2, Q11.3.
- **M11.7 · Le FEC n'est décrit que par son nom.** cahier/5 · L37 dit « 18 champs, nom `<SIREN>FEC<AAAAMMJJ>.txt` » ; RP6 ajoute une 19e colonne `CodeEtbt`. Le format (A. 47 A-1), l'ordre de validation, la reprise des soldes en premiers numéros, `PieceRef` toujours rempli, le lettrage, la description jointe, le délai de remise (L. 47 A, au début de la vérification ; L. 47 AA, quinze jours pour un examen de comptabilité) et la sanction (CGI, art. 1729 D : 5 000 €, ou une majoration de 10 % si elle est plus forte) n'entrent dans aucune règle [S2] [S4] [S7]. → D4.
- **M11.8 · Les comptes annuels n'ont ni modèle ni circuit.** Le modèle dépend de la taille : système de base, système abrégé pour une petite entreprise (PCG, art. 811-5), aucune annexe pour une micro-entreprise, qui écrit alors des mentions à la suite du bilan (art. 811-7 ; C. com., L. 123-16-1), annexe abrégée d'une personne morale au régime simplifié (art. 811-8 ; L. 123-25) ; seuils de D. 123-200 (micro : 450 000 € de bilan, 900 000 € de chiffre d'affaires, 10 salariés ; petite : 7 500 000 €, 15 000 000 €, 50), deux sur trois, deux exercices de suite [S1] [S5]. Le dépôt au greffe et la déclaration de confidentialité (L. 232-21 à L. 232-25) sont des gestes de la société, qu'aucune règle ne situe. → D6.
- **M11.9 · La liasse fiscale n'a ni forme ni dépôt.** `comptabilite.md` met « comptes annuels et liasse fiscale » dans ce que PILIQI tient. La déclaration de résultat et ses annexes (CGI, art. 53 A) se souscrivent par voie électronique (art. 1649 quater B quater, I et II) ; le régime réel simplifié des bénéfices reste en vigueur (art. 302 septies A bis, seuils renvoyés au CIBS, L. 162-4), indépendant de la fin du régime simplifié de TVA ; les modes de dépôt (EFI dans l'espace professionnel, EDI ou EDI-TDFC par un partenaire) ne sont lus qu'en résumé [S4] [S8]. Rien ne dit si PILIQI transmet. → D7, Q11.4.
- **M11.10 · Le premier exercice tenu dans PILIQI n'a pas de bilan d'ouverture.** « Le bilan d'ouverture d'un exercice doit correspondre au bilan de clôture de l'exercice précédent » (C. com., L. 123-19) ; le FEC comporte « les écritures d'enregistrement du bilan d'ouverture », en premiers numéros (BOFiP, § 50 et 100) [S1] [S7]. Une société qui arrive en cours de vie avec un autre logiciel n'a aucun moyen de reprendre ses soldes. → D8.
- **M11.11 · La conservation des documents comptables n'est écrite que pour la caisse.** « Les documents comptables et les pièces justificatives sont conservés pendant dix ans » (C. com., L. 123-22) ; le droit de communication passe de six à dix ans pour les documents dont le délai expire après le 01/01/2027 (loi n° 2026-534, art. 36), alors que l'édition consolidée du LPF du 01/10/2026 dit encore « six ans » à l'article L. 102 B [S1] [S2] [S3]. Le FEC produit, sa description, les comptes annuels et les états de clôture ne sont nommés dans aucune liste de conservation (`caisse-et-clotures.md`). → D9, complément de S11.
- **M11.12 · Le micro-entrepreneur et le restaurateur.** Un micro-entrepreneur n'établit pas de comptes annuels (C. com., L. 123-28) et ne dépose aucune liasse (CGI, art. 50-0) : `comptabilite.md` lui promet pourtant « comptes annuels et liasse fiscale ». Son registre des achats est dû « lorsque leur commerce principal est de vendre des marchandises, objets, fournitures et denrées à emporter ou à consommer sur place, ou de fournir le logement » (L. 123-28) : un restaurateur y est tenu ; or PILIQI tire ce registre des factures d'achat validées (`emails-audit-fichiers.md`), qui ne portent que les marchandises revendues (`achats-et-stock.md`) : le registre d'un restaurateur sans « Revente d'articles » serait vide [S1] [S4]. → D10, complément de D12.
- **M11.13 · Le remboursement noté (décision de l'éditeur du 12/12/2026) n'a ni écriture, ni total, ni ligne dans les téléchargements.** Le vendeur coche, sur l'avoir, « Avoir » ou « Remboursement » ; pour un remboursement (espèces, carte bancaire, chèque, virement, paiement en ligne), PILIQI ne fait aucune opération de banque : il note le remboursement, son mode, sa date, son montant et sa référence, et le comptable le rapproche de la banque. Les règles écrites le 12/12/2026 (`paiements-et-avoirs.md`, `caisse-et-clotures.md`, `tva-exigible-et-regimes.md`, `facture-electronique.md`, `documents-de-vente.md` ; cahier/4 · R89) disent le geste, le jeton, la caisse, la TVA et le reçu « RR ». Il manque, pour la partie 11 : l'écriture et le compte de chaque mode, le total du jour par mode, le compte des avoirs non utilisés, le relevé des encaissements, le livre des recettes du micro-entrepreneur, la liste des remboursements à rapprocher. → D3.

### 3.2 Besoins des professionnels

- **M11.14 · Qui tient la comptabilité en « Tenue dans PILIQI » ?** `comptabilite.md` donne le FEC au propriétaire et à l'expert-comptable déclaré, mais ne dit pas qui saisit, valide, affecte la banque, fait l'inventaire et clôture ; `cabinets.md` ne laisse à l'expert-comptable déclaré que « Ventes et achats », les charges et la TVA. Le commerçant sans comptable doit pouvoir tout faire ; l'expert-comptable déclaré aussi. → Q11.2, C1.
- **M11.15 · La tenue de chaque exercice n'a pas d'écran.** Le propriétaire la choisit « depuis l'espace de sa société » (`comptabilite.md`) ; les conditions de « Tenue par mon cabinet » (tous les établissements présents et futurs, sept cases, banque partagée) et la reprise dans PILIQI quand le lien prend fin ne se voient nulle part. → N11.1.
- **M11.16 · Le commerçant sans comptable ne sait pas clôturer.** Factures non parvenues, avoirs à recevoir, charges et produits constatés d'avance, stock de clôture (que l'état du stock à une date prépare, cahier/4 · R51), dépréciations, provisions, dotations aux amortissements : il lui faut une liste guidée, que PILIQI pré-remplit depuis ce qu'il connaît. → N11.8, N11.9, N11.10.
- **M11.17 · L'expert-comptable a besoin de ses outils.** Journaux et écritures, saisie d'opérations diverses, grand livre, balance, lettrage des comptes de tiers : aucun n'existe dans l'espace de la société. → N11.2 à N11.6.
- **M11.18 · La banque ne rejoint pas les écritures.** L'étude de la partie 10 renvoie ici « l'affectation comptable de chaque opération de banque » (N10.5) ; le remboursement noté du 12/12/2026 ajoute une liste de remboursements à rapprocher. → N11.7.
- **M11.19 · Restaurateur et hébergeur.** Une ligne « Sur place » d'un établissement « Restauration » est une prestation de services (`prix-et-tva.md`) : son produit va en `706`, jamais en `707` ; la taxe de séjour collectée n'est pas un produit (`4471`) ; un dépôt de garantie reçu est une dette (`165`, `1651` « Dépôts »), son indemnité gardée un produit (`758`) ; les arrhes et acomptes, des avances (`4191`) [S5]. Aucune règle ne range ces opérations. → D2.
- **M11.20 · Artisan.** La retenue de garantie d'une facture de situation a son compte (`4117` « Clients - Retenues de garantie ») [S5] ; la sous-traitance autoliquidée (`4452` ou `44573` du travail mis de côté) et les avoirs fournisseur sur charge (cahier/4 · R14) ont leur écriture ; aucune règle ne les range. → D2.
- **M11.21 · Le propriétaire n'a pas de tableau de bord d'établissement dessiné.** Les images 001 et 040 sont celles de responsables sans la case des graphiques ; aucune image ne montre ce que voit le propriétaire dans un établissement : quatre chiffres clés, filtres, dix-neuf graphiques, « À surveiller » de l'équipe, et, là où il a coché « Je vends moi-même ici », ses propres ventes « à faire ». → E11.1.

### 3.3 Écrans et états

- **M11.22 · « À surveiller » n'existe nulle part ; « À faire » n'a pas les boutons des gestes.** 001, 028 et 040 n'ont qu'un bloc « À faire », chaque ligne avec « Voir » ; 075 n'a ni l'un ni l'autre (E3.8 de l'étude de la partie 3). → E11.1, E11.2, E11.5.
- **M11.23 · Le tableau de bord d'un établissement avec ses graphiques n'est pas dessiné.** `pgEtabDash` n'affiche qu'un graphique (`graphiquesDuEtablissement`, « Chiffre d'affaires HT par mois ») quand la personne a la case ; ni chiffres clés, ni filtres, ni cartes. → E11.1.
- **M11.24 · « Aujourd'hui » est incomplet.** Ni dépôts de garantie reçus et rendus à part (établissement « Location » ou « Hébergement »), ni état des caisses de l'établissement pour le responsable, ni remboursements notés par mode (M11.13). → E11.1, E11.2.
- **M11.25 · Les factures à encaisser sont incomplètes.** `dbAEncaisser` ne se montre qu'à qui voit toutes les factures : ni celles du vendeur qui encaisse les siennes, ni les factures dont un paiement a été contre-passé, ni la retenue de garantie comptée à part et jamais en retard. → E11.1, E11.2.
- **M11.26 · Les avoirs non utilisés ne se montrent nulle part.** Ni au tableau de bord d'un établissement (bons d'avoir du client comptoir, crédits des clients), ni, en nombre et montant par établissement, dans l'espace d'administration (`tableau-de-bord.md`, `isolation-et-lectures.md`). → E11.1, E11.5.
- **M11.27 · Les téléchargements n'ont pas tous leurs types.** Ni état de la taxe de séjour (« Hébergement »), ni état du stock à une date (« Revente d'articles », sans la case du téléchargement), ni livre des recettes ni registre des achats (micro-entrepreneur ; cahier/5 · L28 attend leur écran), ni remboursements dans le relevé des encaissements, ni FEC ni écritures de gestion (L37 attend « l'export comptable de la société dans 108 »). → E11.3, E11.4, N11.12, N11.13.
- **M11.28 · 075 montre un espace « proposé » qui n'est pas celui des règles.** Ses tuiles lisent la comptabilité du cabinet ; il n'a ni « À faire » ni « À surveiller » (E3.8), ni les quatre chiffres clés, ni les filtres, ni la tenue de l'exercice. → E11.5.
- **M11.29 · 093 ne connaît que « Tenue par le cabinet ».** Sous la décision de l'éditeur du 12/12/2026 (Q11.1, réponse a), c'est l'écran existant de la comptabilité de la société : il se garde et se complète des états « Tenue dans PILIQI » et « Tenue hors de PILIQI ». → E11.6.
- **M11.30 · La comptabilité tenue dans PILIQI n'a aucun écran.** Ni journaux, ni saisie, ni grand livre, ni balance, ni lettrage, ni immobilisations, ni inventaire, ni clôture, ni comptes annuels, ni liasse, ni FEC, ni bilan d'ouverture. → N11.1 à N11.14.

### 3.4 Pour le lot du code

Principe commun :

- chaque ligne se désigne par son uuid, jamais par son `id` (`isolation-et-lectures.md`) ;
- une action qui reçoit une écriture, une période, un exercice ou une affectation déjà chargés les relit dans la société active avant toute écriture ;
- une écriture validée, une période figée, un exercice clos, un FEC produit et des comptes annuels arrêtés ne changent plus : on ajoute (extourne, écriture à la période ouverte, nouvelle production) ;
- chaque geste de la comptabilité s'inscrit au journal d'audit de la société, avec la valeur avant et après ;
- les tables de totaux sont écrites par la base dans la transaction de l'opération qui les change, depuis les montants enregistrés, sans recalculer une TVA, et vérifiées chaque nuit (`developpement.md`, « Vitesse ») ; elles ne servent qu'à l'affichage et ne remplacent jamais une clôture ni une écriture ;
- le jour d'un total est celui du calendrier de l'établissement (`caisse-et-clotures.md`) ; un mois, un trimestre, un exercice ou les 12 derniers mois s'additionnent depuis les jours, ce qui couvre l'écart « arrêté au même jour » et un premier exercice qui commence en cours de mois.

`cahier/2` n'a aucune table de totaux, et ses tables de comptabilité (`ecritures`, `lignes_ecriture`, `periodes_comptables`, `fec_generes`, `lettrages`, `immobilisations`, `rapprochements_bancaires`, `journaux_dossier`, `comptes_dossier`, `exercices_dossier`, `travaux_inventaire`…) sont celles du dossier d'un cabinet (partie 13) : la comptabilité de la société n'y a aucune table.

| Repère | Table ou colonne | Ce qui manque | Isolation | Unicités | Jeton |
|---|---|---|---|---|---|
| M11.31 | `totaux_ventes_jour` (M6.39 de l'étude de la partie 6, étendue) | Par (établissement, jour, vendeur) : HT et TTC nets des avoirs ; nombre de tickets, de factures et d'avoirs ; HT et TTC des avoirs ; HT des particuliers et des professionnels ; HT des articles et des services ; HT et coût de sortie des articles suivis en stock (le coût moyen que garde le mouvement du grand livre du stock, `achats-et-stock.md`) ; débours, taxe de séjour et dépôts de garantie jamais comptés | `BelongsToEtablissement` ; clé (etablissement_id, vendeur_id) vers les comptes de l'établissement | (etablissement_id, jour, vendeur_id) | — (écrite avec le document) |
| M11.32 | `totaux_ventes_taux_jour` | Par (établissement, jour, territoire, taux, nature livraison ou service) : base HT et TVA nettes, encaissements de services ; le lot la fond dans `totaux_ereporting_jour` (M9.42 de l'étude de la partie 9) si leurs grains sont les mêmes | `BelongsToEtablissement` | (etablissement_id, jour, territoire, taux, nature) | — |
| M11.33 | `totaux_encaissements_jour` | Par (établissement, jour, vendeur, mode) : encaissé, contre-passé, crédit d'avoir utilisé, remboursé (M11.13), dépôts de garantie reçus, rendus et gardés à part | `BelongsToEtablissement` | (etablissement_id, jour, vendeur_id, mode) | — |
| M11.34 | `totaux_produits_jour` | Par (établissement, jour, produit) : quantité nette, HT net, coût de sortie | `BelongsToEtablissement` ; clé (etablissement_id, produit_id) | (etablissement_id, jour, produit_id) | — |
| M11.35 | `totaux_clients_jour` (avec M4.48 de l'étude de la partie 4) | Par (établissement, jour, client) : HT net facturé | `BelongsToEtablissement` ; clé (etablissement_id, client_id) | (etablissement_id, jour, client_id) | — |
| M11.36 | `totaux_achats_jour` (avec M4.49) | Par (établissement, jour, fournisseur) : HT des factures d'achat validées, HT des avoirs fournisseur émis, TVA déductible par taux | `BelongsToEtablissement` ; clé (societe_id, fournisseur_id) vers la fiche de la société | (etablissement_id, jour, fournisseur_id) | — |
| M11.37 | `totaux_stock_jour` (avec M5.48 de l'étude de la partie 5) | Par (établissement, jour) : valeur du stock à la fin du jour, une ligne pour chaque jour qui a un mouvement ; la valeur d'un mois se lit à la dernière ligne du mois | `BelongsToEtablissement` | (etablissement_id, jour) | — |
| M11.38 | `totaux_a_encaisser` | Par (établissement, vendeur, jour d'échéance, nature : facture ou retenue de garantie) : nombre, restant dû, dont contre-passé ; le retard et l'ancienneté se calculent à la lecture depuis la date du jour, aucun total ne changeant quand une facture devient en retard | `BelongsToEtablissement` | (etablissement_id, vendeur_id, echeance, nature) | — |
| M11.39 | `totaux_avoirs_ouverts` | Par (établissement, nature : bon d'avoir du client comptoir ou crédit d'un client) : nombre et montant restant ; un remboursement noté retire l'avoir des avoirs non utilisés | `BelongsToEtablissement` | (etablissement_id, nature) | — |
| M11.40 | `exercices_de_la_societe`, `tenues_d_exercice` | Exercice (début, fin lue de la date de fin d'exercice gardée, cahier/4 · R33), état (ouvert, en clôture, clos), tenue datée en ajout seul (« dans PILIQI », « par mon cabinet », « hors de PILIQI »), motif d'une reprise, qui, quand | `BelongsToSociete` | (societe_id, debut) ; une tenue en vigueur par exercice | choix de la tenue ; reprise |
| M11.41 | `journaux_de_la_societe`, `ecritures_de_la_societe`, `lignes_d_ecriture_de_la_societe` | Journal (code, nature, établissement facultatif) ; écriture (journal, numéro, date, date de survenance, pièce et date de pièce, document d'origine par (etablissement_id, type, uuid), origine : générée ou saisie, état : brouillard ou validée, date de validation, extourne de, qui) ; ligne (compte, auxiliaire, libellé, débit, crédit en centimes, établissement, lettrage) ; la base refuse une écriture déséquilibrée, une écriture validée modifiée ou supprimée, un trou de numéro (D1) | `BelongsToSociete` ; une ligne qui nomme un établissement le fait par (societe_id, etablissement_id) ; un document d'origine se désigne par (etablissement_id, uuid), jamais par son `id` | journal : (societe_id, code) ; écriture : (societe_id, exercice_id, journal_id, numero) parmi les validées ; une écriture générée par (societe_id, type d'origine, document) | saisie, validation, extourne |
| M11.42 | `periodes_comptables_de_la_societe` | Mois de l'exercice, état (ouvert, figé), figé par qui ou par PILIQI, quand | `BelongsToSociete` | (societe_id, exercice_id, mois) | figer une période |
| M11.43 | `soldes_des_comptes_jour` | Par (société, établissement facultatif, jour, compte, auxiliaire) : débit et crédit en centimes, écrits avec chaque écriture validée ; ils servent à la balance, au grand livre, aux tuiles de 093 et 075 ; c'est une table de totaux de la société : C5 de l'étude de la partie 10 | `BelongsToSociete` ; (societe_id, etablissement_id) quand il est donné | (societe_id, etablissement_id, jour, compte, auxiliaire) | — |
| M11.44 | `lettrages_de_la_societe` | Code de lettrage, lignes lettrées, date du lettrage, qui ; un lettrage se défait, jamais une ligne | `BelongsToSociete` | (societe_id, compte, auxiliaire, code) | lettrer ; délettrer |
| M11.45 | `affectations_bancaires` | Opération de banque (N10.5), parts dont la somme égale l'opération, chacune vers un document par (etablissement_id, uuid), un remboursement noté ou un compte ; contre-passée, jamais effacée ; l'écriture au journal de la banque | `BelongsToSociete` ; un document visé par (societe_id, etablissement_id) puis (etablissement_id, document) | une affectation active par part | affecter ; contre-passer |
| M11.46 | `immobilisations_de_la_societe`, `annuites_d_amortissement_de_la_societe` | Fiche (charge d'origine selon Q10.1 de l'étude de la partie 10, date de mise en service, valeur, mode et durée), plan, dotations, sortie ou cession (ligne « Cession d'un bien d'investissement de la société ») | `BelongsToSociete` | (societe_id, uuid) | création ; sortie |
| M11.47 | `travaux_d_inventaire_de_la_societe` | Nature (facture non parvenue, avoir à recevoir, charge ou produit constaté d'avance, provision, dépréciation, stock), montant, pièce, écriture d'inventaire et son extourne à l'ouverture | `BelongsToSociete` | (societe_id, exercice_id, uuid) | validation |
| M11.48 | `fichiers_des_ecritures_de_la_societe`, `comptes_annuels_de_la_societe`, `liasses_de_la_societe` | FEC produit (exercice, date d'arrêté, nom, empreinte, contrôle, description jointe, qui) ; comptes annuels arrêtés (modèle, PDF, empreinte) ; liasse préparée (formulaires, PDF, tableur) ; tout gardé dix ans (D9) | `BelongsToSociete` | FEC : (societe_id, exercice_id, rang) | production |
| M11.49 | `bilans_d_ouverture` | Source (FEC importé, balance importée, saisie), empreinte du fichier, date, état, écriture d'à-nouveaux qui en naît | `BelongsToSociete` | (societe_id, exercice_id) | import ; validation |
| M11.50 | `telechargements_documents` | Types nouveaux : état de la taxe de séjour, livre des recettes, registre des achats, écritures de gestion (« Tenue hors de PILIQI ») ; le FEC n'y entre pas (M11.48) | inchangée (`BelongsToSociete`, établissements de la portée) | inchangées | inchangé |
| M11.51 | remboursements notés (table de la partie 6 ou 7) | Ce que la partie 11 lit : établissement, jour, mode, montant, avoir et client, vendeur, état « à rapprocher » ou « rapproché » (affectation) | `BelongsToEtablissement` | (etablissement_id, uuid) | remboursement (M11.53) |

Chaque graphique et chaque chiffre clé, et ce qu'il lit (tous à créer : aucune de ces tables n'est au cahier 2) :

| Graphique ou chiffre | Table lue | Grain | Mise à jour |
|---|---|---|---|
| Chiffre clé « CA HT du mois » et sa variation sur un an | `totaux_ventes_jour` (M11.31) | établissement × jour | émission d'un ticket, d'une facture, d'un avoir |
| Chiffre clé « Achats HT nets », quand le tableau compte un établissement « Revente d'articles » | `totaux_achats_jour` (M11.36) | établissement × jour × fournisseur | validation d'une facture d'achat, émission d'un avoir fournisseur |
| Chiffre clé « TVA à payer (estimation) » et graphique de la TVA | `TvaDeLaPeriode`, qui lit `totaux_ventes_taux_jour` (M11.32, encaissements de services compris), `totaux_achats_jour`, `totaux_charges_mois` (M10.45 de l'étude de la partie 10) et, pour une période déclarée, sa CA3 notée ou copiée (M10.36) | société × mois × taux | chaque émission, encaissement, validation ; la CA3 à sa note |
| Chiffre clé « Restant dû des clients », sa part en retard ; graphique des factures à encaisser par ancienneté | `totaux_a_encaisser` (M11.38) | établissement × vendeur × jour d'échéance | émission, paiement, contre-passation, avoir imputé, remboursement noté |
| Ventes (`ca_mois`), ventes et achats (`ventes_achats`), chiffre d'affaires par an ou par exercice (`ca_an`), par établissement (`ca_etab`, espace de la société seulement) | `totaux_ventes_jour`, `totaux_achats_jour` | établissement × jour | comme leurs tables |
| Marge brute des articles suivis (`marge`) | `totaux_ventes_jour` (HT et coût de sortie des articles suivis) | établissement × jour | sortie de stock de la vente ou de l'avoir ; le coût est celui que garde le mouvement, jamais rejoué |
| Par taux (`taux`) | `totaux_ventes_taux_jour` | établissement × jour × taux | émission |
| Particuliers et professionnels (`part_pro`), articles et services (`art_serv`), nombre de ventes et panier moyen (`panier`), avoirs (`avoirs`), jours de la semaine (`jours`) | `totaux_ventes_jour` | établissement × jour (le jour de la semaine se lit à la lecture) | émission |
| Encaissements par mode (`modes`) | `totaux_encaissements_jour` (M11.33), remboursements à part | établissement × jour × mode | paiement, contre-passation, remboursement noté |
| Meilleurs produits (`produits`) | `totaux_produits_jour` (M11.34) | établissement × jour × produit | émission |
| Meilleurs clients (`clients`), à qui voit les fiches clients seulement | `totaux_clients_jour` (M11.35) | établissement × jour × client | émission |
| Meilleurs fournisseurs (`fournisseurs`) | `totaux_achats_jour` | établissement × jour × fournisseur | validation |
| Valeur du stock (`stock`) | `totaux_stock_jour` (M11.37) | établissement × jour | chaque mouvement du grand livre du stock |
| Écart des prix d'achat (`ecart`) | les lignes des factures d'achat validées de la période, par la seule lecture permise (`isolation-et-lectures.md`) | ligne d'achat | validation |
| « Aujourd'hui » | `totaux_ventes_jour`, `totaux_encaissements_jour` du jour ; dépôts de garantie de `totaux_activites_jour` (M8.54 de l'étude de la partie 8) ; état des caisses lu dans les caisses ouvertes | établissement × jour (× vendeur) | émission, paiement, remboursement, ouverture et fermeture de caisse |
| Semaine, mois, année et leurs écarts | `totaux_ventes_jour` | établissement × jour (× vendeur) | émission |
| Avoirs non utilisés (établissement et espace d'administration) | `totaux_avoirs_ouverts` (M11.39) | établissement × nature | avoir, utilisation, remboursement noté |
| Tuiles de 075 et de 093 en « Tenue dans PILIQI » (trésorerie, résultat provisoire, fournisseurs à payer) | `soldes_des_comptes_jour` (M11.43) | société × établissement × jour × compte | chaque écriture validée |

- **M11.52 · Isolation.** À écrire dans `isolation-et-lectures.md` :
  - la lecture, dans l'espace de la société, des écritures, des soldes et des documents d'origine de tous les établissements par qui tient la comptabilité (Q11.2), pour les journaux, le grand livre, la balance, le lettrage, l'inventaire et la clôture, alors que la règle ne la permet que « pour l'export comptable de la société » (C2) ;
  - la liste des remboursements à rapprocher (M11.51), lue par qui affecte la banque, sans rien d'un établissement hors de sa portée ;
  - les avoirs non utilisés et les totaux de chaque table de cette étude ne se lisent, dans l'espace de la société, que pour les établissements où la personne voit tous les documents qu'ils comptent (règle « Vitesse ») ;
  - dans le panneau d'un établissement, aucune écriture, aucun solde ni aucun total de la société ne se montre : un responsable n'y voit jamais la comptabilité.
- **M11.53 · Jetons.** Le remboursement noté a déjà le sien (`paiements-et-avoirs.md`, « Demandes répétées », écrit le 12/12/2026). À ajouter à la liste : la validation d'une écriture saisie ; l'extourne ; l'affectation bancaire et sa contre-passation ; figer une période ; chaque étape de la clôture de l'exercice ; la production du FEC ; le choix de la tenue et la reprise ; l'import du bilan d'ouverture.

| Geste | Écran | Jeton | Note |
|---|---|---|---|
| Choisir la tenue, reprendre l'exercice | N11.1 | oui | Propriétaire, double authentification |
| Saisir, valider, extourner une écriture | N11.2, N11.3 | oui pour valider et extourner | Brouillard modifiable sans jeton |
| Lettrer, délettrer | N11.6 | non : protégé par l'état des lignes | Contrôle d'égalité au centime |
| Affecter une opération, contre-passer | N11.7 | oui | Ne crée aucun paiement |
| Figer une période | N11.2 | oui | Irréversible |
| Clôturer l'exercice, générer les à-nouveaux | N11.10 | oui, une par étape | Double authentification |
| Produire le FEC | N11.12 | oui | Préparé en arrière-plan |
| Importer le bilan d'ouverture | N11.14 | oui | Antivirus, empreinte |
| Noter un remboursement | écran de l'avoir (parties 6 et 7) | oui (celui de l'avoir) | Aucun paiement bancaire |

- **M11.54 · Tâches planifiées** (heure de Paris, jamais entre 2 h et 3 h) :
  - le 1er de chaque mois, figer le mois avant-dernier de chaque exercice tenu dans PILIQI qui ne l'est pas encore (PCG, art. 1031-4 ; D1), et prévenir 5 jours avant qui tient la comptabilité ;
  - chaque nuit, la vérification d'intégrité de chaque table de totaux et des soldes des comptes, et l'équilibre de chaque journal ;
  - le lendemain de la fin d'un exercice, l'« À faire » « Exercice [année] terminé : travaux d'inventaire et clôture à faire » ;
  - effacement du fichier d'un téléchargement au 7e jour (existe) ; jamais d'un FEC produit, gardé dix ans.
- **M11.55 · `app:verifier-isolation`.** Les tables nouvelles (M11.31 à M11.49) : `etablissement_id` ou `societe_id` non nul selon leur portée ; clés composées ; aucune clé d'une table de la société vers un document d'établissement sans (societe_id, etablissement_id) ; aucune table de totaux sans sa portée.
- **M11.56 · Concurrence** (groupe `concurrence`) : deux ventes du même jour qui écrivent la même ligne de totaux ; deux validations qui prennent le numéro suivant du même journal (aucun trou, aucun doublon) ; un document validé pendant que son mois se fige (son écriture va au premier jour du mois ouvert) ; deux affectations de la même opération ; deux productions du FEC du même exercice ; un remboursement noté deux fois (jeton) ; une clôture d'exercice pendant une saisie.
- **M11.57 · Le plan de construction.** L37 ne couvre que les écritures générées, le plan de comptes et le FEC : le lettrage, la banque, le grand livre, la balance, les immobilisations, l'inventaire, la clôture, les comptes annuels, la liasse, le bilan d'ouverture, le contrôle du FEC et la documentation (`comptabilite.md`) n'ont aucun lot. Le test de L29 « changer la période ou l'établissement : appel au serveur, qui retient le choix du compte » contredit `tableau-de-bord.md` (décision de l'éditeur du 09/12/2026 : tout se fait dans le navigateur, les préférences s'enregistrent en arrière-plan) : la règle prime, le lot l'applique.

Tests à ajouter à ceux du plan (L28, L29, L36, L37) :

- une facture de 120,00 € TTC à 20 % émise le 15/03 à Montreuil : écriture au journal `VT` de l'établissement, `411` débit 120,00, `707` crédit 100,00, `445711` crédit 20,00, numéro suivant du journal, validée le jour même ;
- la clôture du jour de 18 tickets (dont un « Sur place » de 33,00 € TTC à 10 % dans un établissement « Restauration ») : une écriture au journal de caisse, `706` crédit 30,00 et `445712` crédit 3,00 pour la ligne sur place, chaque mode sur son compte, la clôture pour pièce ;
- un avoir de 24,00 € TTC avec remboursement noté en espèces : `411` débit 24,00 et `530` crédit 24,00 au journal `CA-ESP` ; aucun avoir non utilisé ; une ligne « Remboursement · Espèces · − 24,00 € » au relevé des encaissements et au livre des recettes d'un micro-entrepreneur ;
- le même par carte : `5115` crédit 24,00 ; la liste « Remboursements à rapprocher » le montre jusqu'à son affectation ;
- une facture d'achat du 28/02 validée le 02/04 après que février est figé : écriture datée du 01/04 (ou du premier jour ouvert), date de survenance 28/02 ;
- FEC : nom `<SIREN>FEC<AAAAMMJJ>.txt`, première ligne des noms de champs, à-nouveaux en premiers numéros, ordre de validation, aucun total de centralisation, totaux égaux à la balance ;
- totaux : une vente puis son avoir le même jour laissent le CA du jour à zéro ; la nuit, un total faussé à la main est signalé ;
- graphiques : une société dont un établissement est hors des territoires de la TVA, filtrée sur lui seul, n'a aucun chiffre de TVA, pas même zéro ;
- isolation : un responsable n'ouvre jamais la comptabilité ; un administrateur d'une sélection ne lit dans la balance aucun établissement hors de sa portée (selon Q11.2) ;
- navigateur : chaque geste de 001, 014, 028, 040, 053, 075, 093, 108 et de N11.1 à N11.14.

Ce que la partie 11 attend des autres parties et leur prépare :

- partie 5 (achats et stock) : le coût de sortie gardé par chaque mouvement de vente ; l'état du stock à une date, qui propose la ligne `37` de l'inventaire (cahier/4 · R51) ;
- partie 6 (caisse et avoirs) : la clôture du jour comme pièce de l'écriture de la caisse ; le remboursement noté, déjà compté par mode dans la clôture du jour et le relevé de caisse (`caisse-et-clotures.md`, cahier/4 · R89), et son écran (N6.9, E6.4 et E6.10 à redessiner selon R89) ; `totaux_ventes_jour` (M6.39) étendue ;
- parties 9 et 10 : l'effet d'un remboursement sur la TVA exigible et sur l'e-reporting des paiements, déjà écrit le 12/12/2026 (`tva-exigible-et-regimes.md`, `facture-electronique.md`), que les totaux de la partie 11 reprennent sans le recalculer ;
- partie 8 (activités) : taxe de séjour, dépôts de garantie, retenues de garantie et leurs totaux (M8.54) ;
- partie 9 : `totaux_ereporting_jour` (M9.42) pour la TVA ; les factures reçues de frais, « à comptabiliser à l'étape 5 » (`facture-electronique.md`) ;
- partie 10 : la banque de la société (N10.5) que l'affectation complète ; les CA3 notées (M10.36) et leur écriture de liquidation ; les charges validées et leur écriture ; `totaux_charges_mois` (M10.45) ;
- parties 13 et 16 (cabinet) : la copie du travail de l'expert-comptable déclaré au rattachement (`cabinets.md`) et le FEC remis en « Tenue par mon cabinet », copié dans la société.

## 4. Décisions de droit

Dix décisions, là où aucune règle ne tranche, puis les compléments d'entrées existantes. Chaque texte est prêt à copier dans `cahier/4` ; les numéros définitifs sont ceux que le coordinateur leur donne. Les comptes cités sont ceux du PCG consolidé au 01/01/2026 [S5] et, pour les subdivisions de PILIQI, ceux du travail mis de côté (`plan-comptable-rp6.md`), repris tels quels.

### Texte de D1

```markdown
## D1 · Écritures de la société : enregistrées, numérotées, validées, périodes figées

**Question.** Les écritures que PILIQI tire des documents se gardent-elles, ou se calculent-elles à chaque lecture ? Comment deviennent-elles définitives ?

**Décision de Claude : chaque écriture s'enregistre une seule fois, en ajout seul, numérotée et datée dès sa création ; une écriture générée est validée à sa création, une écriture saisie passe par le brouillard ; chaque mois se fige au plus tard à la fin du mois suivant ; une opération d'un mois figé s'enregistre au premier jour du mois ouvert, avec sa date de survenance.**

**Pourquoi**

- Des documents informatiques tiennent lieu de livre-journal et de grand livre « s'ils sont identifiés, numérotés et datés dès leur établissement par des moyens offrant toute garantie en matière de preuve » (PCG, art. 1021-1 ; C. com., R. 123-173).
- « Le caractère définitif des enregistrements du livre-journal est assuré […] par une procédure de validation, qui interdit toute modification ou suppression de l'enregistrement » (PCG, art. 1031-3).
- « Une procédure de clôture destinée à figer la chronologie et à garantir l'intangibilité des enregistrements est mise en œuvre au plus tard avant l'expiration de la période suivante » ; l'opération d'une période figée « est enregistrée à la date du premier jour de la période non encore clôturée, avec mention expresse de sa date de survenance » (PCG, art. 1031-4).
- Le FEC classe les écritures dans l'ordre de leur validation et les numérote « sans rupture ni inversion », numérotation « unique sur l'ensemble du fichier ou […] propre à chaque journal » ; sans brouillard, la date de validation est celle de la comptabilisation (LPF, A. 47 A-1, VII ; BOFiP, § 40, 100 et 250).
- Une écriture recalculée à chaque lecture (proposition du travail mis de côté) n'a ni numéro stable ni date de validation, change si une règle de génération change, et oblige à relire tous les documents, ce que la règle « Vitesse » interdit.

**Ce que PILIQI fait**

1. L'écriture générée d'un document ou d'un événement (émission, validation, paiement, contre-passation, avoir, remboursement noté, clôture du jour, CA3 notée ou copiée, décision sur un remboursement de crédit de TVA, affectation bancaire) s'enregistre dans la même transaction que lui : son journal, sa date (celle du document, dans le calendrier de son établissement), sa pièce (numéro et date du document), ses lignes en centimes, le document d'origine désigné par son établissement et son uuid. Elle est validée à sa création : sa date de validation est le jour de son enregistrement.
2. Chaque journal a, pour chaque exercice, une numérotation continue, attribuée dans l'ordre de validation ; la base refuse un trou, un doublon et toute modification d'une écriture validée.
3. Une écriture saisie (opérations diverses, inventaire, à-nouveaux, opération de banque sans document) naît au brouillard, modifiable et supprimable par qui tient la comptabilité ; validée, elle ne change plus. Une erreur se corrige par une extourne liée, puis une nouvelle écriture.
4. Chaque mois de l'exercice se fige d'un geste de qui tient la comptabilité, ou de lui-même le 1er du deuxième mois qui le suit ; un mois se fige quand ses écritures sont équilibrées et numérotées ; un brouillard d'un mois figé, validé plus tard, prend la date du premier jour du mois ouvert.
5. Un document dont la date tombe dans un mois figé (facture d'achat validée tard, charge validée après coup) a son écriture datée du premier jour du premier mois ouvert ; sa date de survenance reste sur l'écriture (`PieceDate` du FEC) et dans son libellé (« Opération du JJ/MM/AAAA »).
6. Le livre-journal et le grand livre s'éditent en PDF, chaque journal auxiliaire centralisé chaque mois par compte (PCG, art. 1021-2 ; R. 123-176) ; la centralisation est une édition, jamais une écriture enregistrée, et le FEC n'en a aucune.
7. Une règle de génération qui change ne touche aucune écriture enregistrée : elle vaut pour les documents qui la suivent, et la documentation (D5) garde chaque version.
8. Les écritures générées s'enregistrent quelle que soit la tenue de l'exercice : en « Tenue par mon cabinet » et « Tenue hors de PILIQI », ce sont les écritures de gestion de la société, que lit l'export « hors de PILIQI », jamais son livre-journal.

**Sources**

- Plan comptable général, règlement ANC n° 2014-03, version consolidée au 1er janvier 2026 (anc.gouv.fr, PDF) : art. 1021-1, 1021-2, 1031-1 à 1031-4, 1032-1, lus le 12/12/2026.
- Code de commerce, édition du 29/11/2026 (codes.droit.org) : R. 123-173, R. 123-174, R. 123-176, lus le 12/12/2026.
- Livre des procédures fiscales, édition du 01/10/2026 (codes.droit.org) : A. 47 A-1, VII, lu le 12/12/2026.
- BOFiP, BOI-CF-IOR-60-40-20-20170607, § 40, 60, 63, 100 et 250 : lus le 12/12/2026 par extraits (lecture automatique résumée).

**Questions au professionnel**

- Une numérotation par journal et par exercice, avec sept journaux de caisse par établissement, convient-elle au contrôle, ou faut-il une numérotation unique pour tout le FEC ?
- Figer chaque mois de lui-même le 1er du deuxième mois qui le suit respecte-t-il « avant l'expiration de la période suivante » ?

**État.** Décision prise le 12/12/2026 (étude de complétude de la partie 11). Règles à compléter (`comptabilite.md`). Cahier 2 à compléter (M11.41, M11.42). Réponse d'un professionnel : en attente.
```

### Texte de D2

```markdown
## D2 · Écritures générées : une par document, la caisse par clôture du jour, leurs comptes

**Question.** Quelle écriture PILIQI tire-t-il de chaque document, à quel grain, et sur quels comptes ?

**Décision de Claude : une écriture par facture, avoir, paiement ou contre-passation d'une facture, facture d'achat, avoir fournisseur, charge, déclaration de TVA et affectation bancaire ; une écriture par clôture du jour pour les tickets ; les comptes du PCG en vigueur, avec la liste écrite des subdivisions de PILIQI.**

**Pourquoi**

- « Les opérations de même nature, réalisées en un même lieu et au cours d'une même journée, peuvent être récapitulées sur une pièce justificative unique » (PCG, art. 1032-2) ; l'enregistrement par récapitulation est permis « à la condition de conserver tous les documents permettant de vérifier ces opérations jour par jour, opération par opération » (art. 1031-2 ; C. com., R. 123-174). La clôture du jour (ticket Z) est cette pièce, et l'archive de la caisse garde chaque ticket dix ans (`caisse-et-clotures.md`).
- Le BOFiP accepte, dans le FEC, les écritures agrégées issues des applications métiers dont le détail reste dans ces applications (§ 65).
- Une facture nomme son client : son écriture va au compte auxiliaire du client, pour le lettrage ; un ticket du client comptoir n'a pas de client à suivre.
- « L'entité établit un plan de comptes conforme » au PCG ; elle peut le subdiviser ; « La compensation des comptes est interdite » (PCG, art. 1011-5). Le PCG de 2026 intègre le règlement n° 2022-06 (comptes `657`, `757`, `658` « Pénalités et autres charges », `758` « Indemnités et autres produits »).

**Ce que PILIQI fait**

1. Facture : `411` du client (auxiliaire `C` et uuid court) au débit du TTC ; au crédit, chaque ligne sur le compte de sa nature : `707` les marchandises, `706` les prestations de services et toute ligne « Sur place » d'un établissement « Restauration » (`prix-et-tva.md`), `7085` les frais de port facturés ; la TVA de chaque taux sur sa subdivision de `44571` (`445711` pour 20 %, `445712` pour 10 %, et ainsi de suite, liste datée) ; les débours en `4671`, la taxe de séjour en `4471`, jamais en produit ; une retenue de garantie en `4117` au lieu de `411`.
2. Avoir : les comptes de la vente qu'il corrige, en sens inverse ; un geste commercial sans retour, en `709`.
3. Paiement d'une facture : le compte de son mode au débit (`530` espèces de l'établissement, `5112` chèques, `5115` cartes, `5116` virements et prélèvements, `5117` titres-restaurant et chèques-vacances, `5118` paiements en ligne), `411` du client au crédit ; une contre-passation, l'inverse ; l'utilisation d'un crédit d'avoir, `411` contre `411`, sans mouvement de trésorerie.
4. Clôture du jour : une écriture au journal de caisse de l'établissement, pièce le ticket Z, avec, pour les tickets du jour, les ventes par compte de nature et la TVA par taux, les encaissements par mode, les avoirs, les crédits d'avoir créés et utilisés, sur le compte du client comptoir ; jamais les remboursements notés, qui ont chacun leur écriture (D3) : la clôture les compte par mode, ce qui contrôle ces écritures sans les refaire ; un ticket transformé en facture sort du ticket et entre dans la facture (cahier/4 · R10).
5. Acompte et arrhes reçus avant la facture : `4191` ; dépôt de garantie reçu : `1651`, rendu au débit, gardé en `758` (cahier/4, entrées de la partie 8).
6. Facture d'achat : `607` (marchandises revendues) au débit du HT, `44566` de la TVA déductible, `401` du fournisseur (auxiliaire `F`) au crédit ; avoir fournisseur, l'inverse ; acquisition et autoliquidation, `4452` ou `44573` (travail mis de côté).
7. Charge validée : son compte de charge selon son type (table datée des types de charge de la partie 10), la part de TVA déductible en `44566`, la part non déductible dans la charge, `401` ou `4216` (note de frais) au crédit.
8. Déclaration de TVA notée ou copiée : son écriture de liquidation au journal `TV`, ses montants lus de la déclaration, jamais des soldes (`charges-et-tva.md`) ; l'écart d'arrondi à l'euro sur le compte d'écart paramétrable (`658` ou `758`).
9. Journaux : par établissement, `VT` (ventes), `AC` (achats), caisse par mode (`CA-ESP`, `CA-CB`, `CA-CHQ`, `CA-VIR`, `CA-TR`, `CA-DG`, `CA-EL`), suffixés du code de l'établissement ; pour la société, `CH` (charges), `BQ01`… (un par compte bancaire), `TV`, `OD`, `IN` (inventaire), `AN` (à-nouveaux).
10. La liste des comptes et des subdivisions de PILIQI est une table datée, écrite dans `comptabilite.md` ; un changement du PCG s'y date et ne touche aucune écriture enregistrée. Elle reprend les subdivisions du travail mis de côté (M11.6) et y ajoute `4674` « Remboursements aux clients à rapprocher » (D3).

**Sources**

- Plan comptable général consolidé au 1er janvier 2026 (anc.gouv.fr) : art. 1011-5, 1031-2, 1032-2 et plan de comptes de l'art. 1121-1 (comptes `165`, `1651`, `397`, `401`, `4097`, `4098`, `408`, `411`, `4117`, `418`, `4191`, `4198`, `4452`, `44566`, `44571`, `4458`, `467`, `471`, `486`, `487`, `5112`, `512`, `53`, `58`, `6037`, `657`, `658`, `706`, `707`, `7085`, `709`, `757`, `758`), lus le 12/12/2026.
- Règlement ANC n° 2022-06 : lu en résumé (recherche du 12/12/2026) ; son effet se lit dans le PCG consolidé.
- Code de commerce, R. 123-174 (édition du 29/11/2026), lu le 12/12/2026.
- BOFiP, BOI-CF-IOR-60-40-20, § 65 : lu par extraits le 12/12/2026.

**Questions au professionnel**

- L'écriture récapitulative de la clôture du jour suffit-elle pour les tickets, le détail restant dans l'archive de la caisse ?
- Le compte d'une charge se tire-t-il bien de son type, ou faut-il un compte par ligne ?

**État.** Décision prise le 12/12/2026 (étude de complétude de la partie 11). Règles à compléter (`comptabilite.md`, plan de comptes et schéma de chaque écriture). Réponse d'un professionnel : en attente.
```

### Texte de D3

```markdown
## D3 · Le remboursement noté : écriture, totaux, téléchargements

**Question.** Quand le vendeur rend au client par un remboursement plutôt que par un avoir à utiliser (décision de l'éditeur du 12/12/2026), comment PILIQI le compte-t-il, sans faire aucun paiement ?

**Décision de Claude : l'avoir s'émet toujours ; le remboursement noté solde son crédit au crédit de la caisse en espèces, du compte d'attente de la carte ou du paiement en ligne, ou du compte `4674` « Remboursements aux clients à rapprocher » par chèque ou par virement ; il se compte à part des encaissements, partout ; il attend son rapprochement avec la banque, sauf en espèces.**

**Pourquoi**

- L'avoir corrige la facture ou le ticket : c'est lui qui réduit le chiffre d'affaires et la TVA (`documents-de-vente.md`, `paiements-et-avoirs.md`) ; le remboursement n'est que la façon de rendre le crédit qu'il crée.
- PILIQI ne fait aucun paiement bancaire : le virement, le remboursement par carte ou le chèque partent hors de PILIQI, et la banque seule dit quand.
- « La compensation des comptes est interdite » (PCG, art. 1011-5) : un remboursement ne se déduit pas en silence des encaissements du même mode.
- Le livre des recettes d'un micro-entrepreneur suit les recettes perçues et distingue les espèces (C. com., L. 123-28 et D. 123-205-1) : un remboursement les réduit, à sa date.

**Ce que PILIQI fait**

1. Le geste est celui des règles écrites le 12/12/2026 (cahier/4 · R89) : sur l'avoir, les cases « Avoir » ou « Remboursement », avec le mode (espèces, carte bancaire, chèque, virement, paiement en ligne), la date et la référence, ou plus tard « Rembourser » depuis le crédit qui reste ou un bon d'avoir ; son propre jeton ; opération signée et chaînée de la caisse sécurisée, inscrite au journal d'audit. La partie 11 n'y ajoute que ce qui suit.
2. Écriture, à la date du remboursement : `411` du client (ou du client comptoir) au débit ; au crédit : `530` en espèces, au journal `CA-ESP` de l'établissement ; `5115` par carte et `5118` pour un paiement en ligne, au journal de caisse du mode, parce que la banque de l'acquéreur ou le prestataire de paiement retient le remboursement sur ce qu'il verse, que ces comptes attendent déjà ; par chèque ou par virement, `4674` « Remboursements aux clients à rapprocher », subdivision de PILIQI ouverte sous `467`, au journal de caisse du mode (`CA-CHQ`, `CA-VIR`) de l'établissement, jamais `5112` ni `5116`, qui reçoivent les chèques et les virements encaissés (le compte `511` « Valeurs à l'encaissement » est débité des chèques et des effets remis à l'encaissement : PCG, art. 1215-51). L'opération de la banque qui le paie s'y affecte ensuite (N11.7) et solde le compte crédité. Un remboursement noté par erreur, contre-passé (`paiements-et-avoirs.md`), donne l'écriture inverse, liée à la première, jamais un effacement.
3. En espèces, le remboursement sort de la caisse : la clôture du jour et le relevé de la caisse le comptent déjà par mode, à part des encaissements (`caisse-et-clotures.md`). Chaque remboursement n'a que son écriture du point 2 : l'écriture de la clôture du jour ne le reprend jamais (D2, point 4), et le compte par mode de la clôture sert de contrôle. L'avoir d'un ticket, passé dans l'écriture de la clôture au compte du client comptoir, et son remboursement, débité à ce même compte, se soldent ainsi l'un l'autre.
4. Totaux : `totaux_encaissements_jour` garde le remboursé par mode, à part de l'encaissé ; l'avoir remboursé n'entre jamais dans les avoirs non utilisés ; « Aujourd'hui » dit « Remboursé : [montant] € · [mode] » sous l'encaissé ; le graphique des encaissements par mode montre les remboursements à part.
5. Téléchargements : le relevé des encaissements et son récapitulatif CSV ont une ligne par remboursement (date, établissement, avoir, reçu « RR » s'il y en a un, client tel qu'il est écrit sur l'avoir, mode, référence, montant en négatif, « À rapprocher » ou « Rapproché ») ; le livre des recettes du micro-entrepreneur, une ligne négative à sa date, les espèces distinguées ; les reçus de remboursement (série « RR ») entrent dans les documents de la période avec les reçus de paiement ; le PDF de l'avoir garde ce qu'il a imprimé à son émission (`documents-de-vente.md`).
6. Liste « Remboursements à rapprocher » (N11.7) : chaque remboursement hors espèces sans affectation bancaire ; au-delà de 30 jours, une entrée de l'« À faire » de qui affecte la banque.
7. L'effet d'un remboursement sur la TVA exigible d'après les encaissements et sur l'e-reporting des paiements est déjà écrit (`tva-exigible-et-regimes.md`, `facture-electronique.md`, le 12/12/2026) : les totaux de la TVA du jour (`totaux_ereporting_jour`, M9.42) le comptent au jour du remboursement, et la partie 11 les lit sans rien recalculer.

**Sources**

- Décision de l'éditeur du 12/12/2026 et règles écrites le même jour (`paiements-et-avoirs.md`, « Retours et remboursements » ; cahier/4 · R89).
- Plan comptable général consolidé au 1er janvier 2026 : art. 1011-5, 1214-46 (subdivisions de `467` et `468` pour les opérations dont le solde peut être débiteur ou créditeur), 1214-47 (comptes d'attente, à titre exceptionnel) et 1215-51 (`511`, valeurs à l'encaissement) ; comptes `411`, `467`, `511`, `5112`, `53` (art. 1121-1), lus le 12/12/2026.
- Code de commerce, L. 123-28 et D. 123-205-1 (édition du 29/11/2026), lus le 12/12/2026.

**Questions au professionnel**

- Pour un remboursement par chèque émis ou par virement, la subdivision `4674` de `467`, soldée par l'affectation de la banque, convient-elle, ou une subdivision de `511`, ou le compte `512` de la banque choisie dès la note, serait-elle préférable ?
- Pour un remboursement par carte ou en ligne, le crédit du compte d'attente du mode (`5115`, `5118`), soldé par la remise nette de l'acquéreur ou du prestataire, convient-il ?

**État.** Décision prise le 12/12/2026 (étude de complétude de la partie 11), d'après la décision de l'éditeur du même jour. Le geste, la caisse et la TVA sont déjà écrits (cahier/4 · R89). Règles à compléter pour l'écriture, les totaux et les téléchargements (`comptabilite.md`, `tableau-de-bord.md`, `emails-audit-fichiers.md`). Maquette : l'écran de l'avoir se redessine avec la partie 6 (R89) ; les écrans de la partie 11, selon E11.1 à E11.4. Réponse d'un professionnel : en attente.
```

### Texte de D4

```markdown
## D4 · Le FEC de la société : contenu, contrôle, remise

**Question.** Que contient le fichier des écritures comptables que PILIQI produit, et comment s'assure-t-il qu'il est conforme ?

**Décision de Claude : un FEC par exercice clos tenu dans PILIQI, aux dix-huit champs de l'article A. 47 A-1, nommé `<SIREN>FEC<AAAAMMJJ>.txt` à la date de clôture, contrôlé avant d'être remis, accompagné de sa description, gardé dix ans avec son empreinte.**

**Pourquoi**

- La comptabilité informatisée se présente sous forme de fichiers dématérialisés « dès le début des opérations de contrôle » (LPF, L. 47 A, I) ; pour un examen de comptabilité, dans les quinze jours de la demande (L. 47 AA).
- Le format est fixé par l'article A. 47 A-1 : un fichier par exercice, les écritures dans l'ordre chronologique de validation, après les opérations d'inventaire, « hors écritures de centralisation et hors écritures de solde des comptes de charges et de produits », les écritures de reprise des soldes en premiers numéros, une première ligne des noms de champs, les dates au format AAAAMMJJ.
- Le défaut de présentation conforme coûte 5 000 €, ou une majoration de 10 % des droits rappelés si elle est plus forte (CGI, art. 1729 D) ; l'absence de documents comptables, 10 000 € (art. 1734).
- `PieceRef` se remplit toujours, d'une valeur convenue pour les à-nouveaux ; `EcritureLet` et `DateLet` donnent le lettrage et sa date ; `ValidDate` la date de validation (BOFiP, § 180, 240 et 250).
- Le BOFiP ajoute une 19e colonne (code de l'établissement) quand le fichier réunit plusieurs établissements (§ 410) ; PILIQI tient une seule comptabilité de la société et donne l'établissement dans le code de chaque journal.

**Ce que PILIQI fait**

1. Dix-huit champs, dans l'ordre de l'article : `JournalCode`, `JournalLib`, `EcritureNum`, `EcritureDate`, `CompteNum`, `CompteLib`, `CompAuxNum`, `CompAuxLib`, `PieceRef`, `PieceDate`, `EcritureLib`, `Debit`, `Credit`, `EcritureLet`, `DateLet`, `ValidDate`, `Montantdevise`, `Idevise` ; séparateur tabulation ; l'établissement dans `JournalCode` (`VT-MTR`) et `JournalLib`.
2. À-nouveaux en tête (`AN`), puis toutes les écritures générées, saisies et d'inventaire, dans l'ordre de validation ; aucune écriture de centralisation ni de solde des comptes de gestion ; aucun brouillard.
3. Le FEC ne se produit que pour un exercice clos (N11.10) ; pour un exercice ouvert, l'extraction au même format s'appelle « Écritures de l'exercice en cours » et ne porte pas le nom d'un FEC.
4. Contrôle avant la remise : chaque écriture équilibrée ; numéros continus par journal ; dates dans l'exercice ; `PieceRef` rempli ; totaux égaux à la balance de clôture ; aucune ligne sans compte. Un contrôle qui échoue arrête la production et dit quoi : « Le journal VT-MTR saute du numéro 812 au 814 : la production s'arrête. » (cas qui ne doit jamais se produire, la base refusant le trou).
5. La description du fichier (champs, journaux, codes, valeurs convenues) se joint en PDF, avec la documentation de D5.
6. Chaque FEC produit se garde avec son empreinte, sa date, qui l'a produit et son contrôle ; une nouvelle production du même exercice donne le même fichier, les écritures étant enregistrées ; chaque téléchargement s'inscrit au journal d'audit (règle existante).
7. Produit et téléchargé par le propriétaire ou l'expert-comptable déclaré (règle existante) ; en « Tenue par mon cabinet », le FEC remis par le cabinet se copie et se garde de même.

**Sources**

- Livre des procédures fiscales, édition du 01/10/2026 (codes.droit.org) : L. 13 (IV), L. 47 A, L. 47 AA, A. 47 A-1, lus le 12/12/2026.
- Code général des impôts, édition du 21/11/2026 : art. 1729 D et 1734, lus le 12/12/2026.
- BOFiP, BOI-CF-IOR-60-40-20-20170607, § 20, 40, 50, 60, 63, 100, 180, 240, 250 et 410 : lus par extraits le 12/12/2026.

**Questions au professionnel**

- Pour une société dont chaque journal porte le code de son établissement, la 19e colonne `CodeEtbt` du § 410 est-elle attendue, ou les dix-huit champs suffisent-ils ? (La proposition du travail mis de côté l'ajoutait ; cahier/5 · L37 dit dix-huit.)

**État.** Décision prise le 12/12/2026 (étude de complétude de la partie 11). Règles à compléter (`comptabilite.md`). Réponse d'un professionnel : en attente.
```

### Texte de D5

```markdown
## D5 · La documentation de la comptabilité tenue par PILIQI

**Question.** Qui établit la documentation des procédures comptables, quand PILIQI génère les écritures ?

**Décision de Claude : PILIQI la rédige et la date, une version par changement de ses règles de génération ; chaque société la télécharge, et elle se garde dix ans.**

**Pourquoi**

- « Une documentation décrivant les procédures et l'organisation comptables est établie en vue de permettre la compréhension et le contrôle du système de traitement ; cette documentation est conservée aussi longtemps qu'est exigée la présentation des documents comptables auxquels elle se rapporte » (PCG, art. 1011-2 ; C. com., R. 123-172).
- La comptabilité informatisée « implique l'accès à la documentation relative aux analyses, à la programmation et à l'exécution des traitements » (PCG, art. 1011-4 ; LPF, L. 13, IV).
- Seul PILIQI sait comment il génère les écritures.

**Ce que PILIQI fait**

1. « Comptabilité tenue par PILIQI · description » : plan de comptes et subdivisions, journaux, schéma de chaque écriture générée (D2, D3), numérotation et validation (D1), périodes, clôture, à-nouveaux, contenu du FEC (D4), conservation (D9).
2. Chaque version est datée ; la page dit celle qui vaut pour chaque exercice.
3. Elle se télécharge depuis la comptabilité de la société (N11.12) et entre dans l'export complet au départ de la société (cahier/4 · S11).

**Sources**

- Plan comptable général consolidé au 1er janvier 2026 : art. 1011-2 et 1011-4, lus le 12/12/2026.
- Code de commerce, R. 123-172 (édition du 29/11/2026) ; LPF, L. 13, IV (édition du 01/10/2026), lus le 12/12/2026.

**État.** Décision prise le 12/12/2026 (étude de complétude de la partie 11). Règles à compléter (`comptabilite.md`). Sans question de droit.
```

### Texte de D6

```markdown
## D6 · Les comptes annuels : modèle selon la taille, arrêté, dépôt

**Question.** Quels comptes annuels PILIQI prépare-t-il, et que fait-il de leur dépôt ?

**Décision de Claude : PILIQI propose le modèle que la taille de la société permet, prépare le bilan, le compte de résultat et l'annexe ou les mentions qui en tiennent lieu, depuis la balance de clôture ; la société les arrête, les approuve et les dépose elle-même ; PILIQI le lui rappelle et lui dit la confidentialité qu'elle peut demander.**

**Pourquoi**

- Les comptes annuels comprennent le bilan, le compte de résultat et une annexe (C. com., L. 123-12 ; PCG, art. 811-1) ; chaque poste donne le montant de l'exercice précédent (art. 811-3).
- Une petite entreprise peut adopter le système abrégé (L. 123-16 ; PCG, art. 811-5) ; une micro-entreprise peut ne pas établir d'annexe, et écrit alors des mentions à la suite du bilan (L. 123-16-1 ; PCG, art. 811-7) ; une personne physique au régime réel simplifié peut ne pas établir d'annexe, une personne morale au même régime présente une annexe abrégée (L. 123-25 ; PCG, art. 811-8).
- Seuils : micro-entreprise, 450 000 € de bilan, 900 000 € de chiffre d'affaires net, 10 salariés ; petite entreprise, 7 500 000 €, 15 000 000 €, 50 ; deux sur trois, et un changement ne vaut qu'après deux exercices de suite (D. 123-200 ; L. 123-16).
- Le dépôt au greffe se fait dans le mois qui suit l'approbation, deux mois par voie électronique (L. 232-21 à L. 232-23) ; une micro-entreprise peut déclarer ses comptes non publics, une petite entreprise demander que son compte de résultat ne le soit pas, une moyenne ne publier qu'un bilan simplifié (L. 232-25 ; PCG, art. 812-1).

**Ce que PILIQI fait**

1. À la clôture (N11.10), PILIQI propose la taille d'après le bilan et le chiffre d'affaires net de l'exercice et du précédent ; le nombre moyen de salariés, qu'il ne connaît pas, se saisit.
2. Il prépare, en PDF et en tableur, le bilan et le compte de résultat du modèle choisi, avec la colonne de l'exercice précédent (vide et dite pour le premier exercice dont il n'a que le bilan d'ouverture, D8), et l'annexe ou les mentions de l'art. 811-7, dont il pré-remplit ce qu'il sait (règlement appliqué) et laisse le reste à saisir.
3. « Arrêter les comptes » : qui tient la comptabilité (Q11.2) les fige ; ils ne changent plus, et une correction passe par l'exercice suivant.
4. L'« À faire » du propriétaire dit le dépôt et la confidentialité possible, sans jamais déposer à sa place ; un entrepreneur individuel n'a aucun dépôt.

**Sources**

- Code de commerce, édition du 29/11/2026 : L. 123-12, L. 123-16, L. 123-16-1, L. 123-25, L. 232-21, L. 232-22, L. 232-25, D. 123-200, lus le 12/12/2026 ; R. 123-111-1 (modèle de déclaration de confidentialité), lu le 12/12/2026.
- Plan comptable général consolidé au 1er janvier 2026 : art. 811-1 à 811-12 et 812-1, lus le 12/12/2026.

**Questions au professionnel**

- Le délai d'approbation des comptes (six mois après la clôture pour une SARL ou une SA, d'après des résumés) doit-il entrer dans l'« À faire » ?

**État.** Décision prise le 12/12/2026 (étude de complétude de la partie 11). Règles à compléter (`comptabilite.md`). Réponse d'un professionnel : en attente.
```

### Texte de D7

```markdown
## D7 · La liasse fiscale : préparée, jamais transmise par PILIQI

**Question.** Que veut dire « liasse fiscale » dans ce que PILIQI tient (`comptabilite.md`) : la préparer, ou la déposer ?

**Décision de Claude : PILIQI prépare les tableaux de la liasse depuis la balance de clôture et les donne à la société ; il ne transmet rien à l'administration, faute d'être partenaire EDI (Q11.4).**

**Pourquoi**

- La déclaration de résultat et ses annexes se souscrivent chaque année (CGI, art. 53 A), par voie électronique (art. 1649 quater B quater, I et II).
- Le régime réel simplifié des bénéfices existe toujours (art. 302 septies A bis, seuils renvoyés au CIBS, L. 162-4) : sa fin pour la TVA au 01/01/2027 ne le touche pas. Il appelle les tableaux 2033-A à 2033-G, le réel normal les tableaux 2050 à 2059 (lu en résumé).
- Les modes de dépôt sont la saisie dans l'espace professionnel (EFI), ouverte au régime simplifié, et le dépôt par un partenaire EDI (EDI-TDFC), seul possible au réel normal (lu en résumé) : PILIQI n'est pas partenaire, et tout service extérieur se soumet à l'éditeur (`outillage.md`).

**Ce que PILIQI fait**

1. Une table datée, par millésime, range chaque compte de la balance sur sa case de chaque tableau ; elle se relit chaque année.
2. Après l'arrêté des comptes (D6), « Préparer la liasse » donne les tableaux du régime de la société, en PDF et en tableur, chaque case avec les comptes qui la forment ; les cases que PILIQI ne sait pas remplir (déficits reportables, réintégrations fiscales, plus-values) restent à saisir, ce qu'une phrase grise dit.
3. La société la dépose elle-même dans son espace professionnel, ou son expert-comptable par son partenaire EDI ; PILIQI ne garde que la liasse préparée, dix ans.
4. Un micro-entrepreneur n'a pas de liasse (D10).

**Sources**

- Code général des impôts, édition du 21/11/2026 : art. 50-0, 53 A, 302 septies A bis, 1649 quater B quater, lus le 12/12/2026.
- Formulaires et modes de dépôt de la liasse : lus en résumé le 12/12/2026 (recherches ; sites non officiels et fiche « Régime simplifié d'imposition · déclarer le résultat » d'impots.gouv.fr vue seulement dans les résultats d'une recherche).

**Questions au professionnel**

- Les tableaux 2033 et 2050 du millésime 2027 changent-ils la table de passage ?

**État.** Décision prise le 12/12/2026 (étude de complétude de la partie 11). Règles à compléter (`comptabilite.md`), selon Q11.4. Réponse d'un professionnel : en attente.
```

### Texte de D8

```markdown
## D8 · Le bilan d'ouverture du premier exercice tenu dans PILIQI

**Question.** Comment une société qui tenait sa comptabilité ailleurs commence-t-elle un exercice dans PILIQI ?

**Décision de Claude : le premier exercice tenu dans PILIQI commence avec un bilan d'ouverture égal au bilan de clôture précédent, repris d'un FEC ou d'une balance importés, ou saisi ; un exercice commencé avant l'arrivée dans PILIQI reste tenu hors de PILIQI.**

**Pourquoi**

- « Le bilan d'ouverture d'un exercice doit correspondre au bilan de clôture de l'exercice précédent » (C. com., L. 123-19).
- Le FEC comporte les écritures du bilan d'ouverture, en premiers numéros (BOFiP, § 50 et 100), `PieceRef` rempli d'une valeur convenue (§ 180).
- Un exercice se présente en un seul fichier, un exercice partagé entre deux logiciels n'étant admis qu'à des conditions (BOFiP, § 400, lu par extraits).

**Ce que PILIQI fait**

1. Société créée dans PILIQI : aucun bilan d'ouverture ; les apports se saisissent en opérations diverses.
2. Société qui arrive : l'exercice en cours à son arrivée est « Tenue hors de PILIQI » (ou « Tenue par mon cabinet »), ce que N11.1 dit ; le premier exercice suivant peut être « Tenue dans PILIQI ».
3. « Bilan d'ouverture » (N11.14) : import du FEC de l'exercice précédent (PILIQI en lit les soldes des classes 1 à 5, par compte et par compte auxiliaire), import d'une balance (compte, libellé, auxiliaire, débit, crédit), ou saisie ; contrôle d'équilibre ; le résultat de l'exercice précédent reste en `12` jusqu'à son affectation.
4. Validé par qui tient la comptabilité, il donne l'écriture d'à-nouveaux au journal `AN`, en premiers numéros, `PieceRef` « Bilan d'ouverture » ; aucune écriture validée de l'exercice ne précède sa validation.
5. Les comptes de tiers repris gardent leurs auxiliaires, pour le lettrage des factures émises avant l'ouverture.

**Sources**

- Code de commerce, L. 123-19 (édition du 29/11/2026), lu le 12/12/2026.
- BOFiP, BOI-CF-IOR-60-40-20, § 50, 100, 110, 180 et 400 : lus par extraits le 12/12/2026.

**Questions au professionnel**

- Pour une société qui arrive en cours d'exercice, la reprise des écritures des mois déjà tenus ailleurs, dans le même exercice, vaut-elle mieux que la tenue hors de PILIQI de cet exercice ?

**État.** Décision prise le 12/12/2026 (étude de complétude de la partie 11). Règles à compléter (`comptabilite.md`). Réponse d'un professionnel : en attente.
```

### Texte de D9

```markdown
## D9 · Conservation des documents comptables de la société

**Question.** Combien de temps PILIQI garde-t-il les écritures, le FEC, les comptes annuels et les pièces de la comptabilité d'une société ?

**Décision de Claude : dix ans, comme les pièces de la caisse ; ils entrent dans l'export complet au départ et dans la liste fermée des effacements.**

**Pourquoi**

- « Les documents comptables et les pièces justificatives sont conservés pendant dix ans » (C. com., L. 123-22).
- Le droit de communication de l'administration passe de six à dix ans pour les documents dont le délai expire après le 01/01/2027 (loi n° 2026-534 du 25/06/2026, art. 36) ; l'édition consolidée du LPF du 01/10/2026 dit encore « six ans » à l'article L. 102 B.
- La documentation se garde aussi longtemps que les documents qu'elle décrit (PCG, art. 1011-2).

**Ce que PILIQI fait**

1. Écritures, journaux et grand livre édités, balance, FEC produits et leur description, documentation (D5), états d'inventaire, comptes annuels arrêtés, liasse préparée, bilan d'ouverture et ses fichiers : gardés dix ans à compter de la clôture de l'exercice qu'ils concernent (point de départ à confirmer, cahier/4 · S11).
2. Ils entrent dans l'export complet de la société qui part (S11) et dans la liste fermée des effacements de `caisse-et-clotures.md`.

**Sources**

- Code de commerce, L. 123-22 (édition du 29/11/2026), lu le 12/12/2026.
- LPF, L. 102 B (édition du 01/10/2026), lu le 12/12/2026 ; loi n° 2026-534 du 25/06/2026, art. 36 (Journal officiel du 26/06/2026), lue le 12/12/2026 dans la copie texte du Journal officiel.
- Plan comptable général consolidé au 1er janvier 2026 : art. 1011-2, lu le 12/12/2026.

**État.** Décision prise le 12/12/2026 (étude de complétude de la partie 11). Règles à compléter (`caisse-et-clotures.md`, « Conservation et effacements »). Question de droit : celle de S11 (point de départ).
```

### Texte de D10

```markdown
## D10 · Micro-entrepreneur : ses livres, ni comptes annuels ni liasse

**Question.** Que PILIQI tient-il pour un micro-entrepreneur, à qui `comptabilite.md` promet comme à toute société « comptes annuels et liasse fiscale » ?

**Décision de Claude : ses livres obligatoires (livre des recettes, registre des achats) sont les documents qu'il doit ; PILIQI garde ses écritures générées, sans jamais lui proposer de clôture, de comptes annuels ni de liasse ; son registre des achats reprend aussi les achats de denrées et de fournitures entrés en charges.**

**Pourquoi**

- Le micro-entrepreneur « peut ne pas établir de comptes annuels » ; il tient un livre des recettes et, « lorsque [son] commerce principal est de vendre des marchandises, objets, fournitures et denrées à emporter ou à consommer sur place, ou de fournir le logement », un registre des achats récapitulé par année (C. com., L. 123-28 ; D. 123-205-1).
- Il ne dépose aucune déclaration de résultat de BIC : son chiffre d'affaires se déclare sur sa déclaration de revenus (CGI, art. 50-0).
- Un restaurateur achète des denrées et un hébergeur des fournitures, qui entrent par la page des charges (`achats-et-stock.md`) : un registre tiré des seules factures d'achat serait vide pour eux.

**Ce que PILIQI fait**

1. La comptabilité d'un micro-entrepreneur montre ses deux livres, par période, et ses écritures générées en consultation ; ni clôture, ni inventaire, ni comptes annuels, ni liasse, ni FEC proposé (son extraction au format du FEC reste possible, sans ce nom).
2. Le registre des achats reprend, dans l'ordre chronologique, récapitulé par année : les factures d'achat validées et leurs avoirs fournisseur, et les charges validées dont le type est un achat de marchandises, de denrées ou de fournitures (liste des types de charge marqués « achat » dans la table de la partie 10) ; pour chacune, date, fournisseur, référence de la pièce, montant et mode de règlement quand PILIQI le connaît.
3. Le livre des recettes reprend les remboursements notés en négatif (D3).
4. Le passage au régime réel (dépassement des seuils) ouvre la tenue complète au premier exercice de ce régime, ce que dit l'« À faire ».

**Sources**

- Code de commerce, L. 123-28 et D. 123-205-1 (édition du 29/11/2026), lus le 12/12/2026.
- Code général des impôts, art. 50-0 (édition du 21/11/2026), lu le 12/12/2026.

**Questions au professionnel**

- Les charges d'achat de denrées et de fournitures entrent-elles bien dans le registre des achats d'un restaurateur ou d'un hébergeur ?

**État.** Décision prise le 12/12/2026 (étude de complétude de la partie 11). Règles à compléter (`comptabilite.md`, `emails-audit-fichiers.md`). Réponse d'un professionnel : en attente.
```

### Complément de cahier/4 · S11 (à ajouter à l'entrée existante)

- **Ce que PILIQI fait, nouveau point :** « L'export complet contient aussi la comptabilité de la société : le FEC de chaque exercice clos tenu dans PILIQI et sa description, les écritures de l'exercice en cours au format du FEC, la documentation de chaque version (D5), les comptes annuels arrêtés, les liasses préparées et les états d'inventaire (D9). »
- **Ce sur quoi repose la décision, à compléter par :** « Code de commerce, L. 123-22, relu le 12/12/2026 (édition du 29/11/2026). LPF, L. 102 B, édition consolidée du 01/10/2026 : dit encore « six ans » ; la loi n° 2026-534, art. 36, qui porte le délai à dix ans, n'y est pas encore reportée. »
- **État, à compléter par :** « Complétée le 12/12/2026 (étude de complétude de la partie 11). »

### Complément de cahier/4 · D12 (à ajouter à l'entrée existante)

- **Ce que PILIQI fait, nouveaux points :**
  - « Le registre des achats reprend aussi les charges validées dont le type est un achat de marchandises, de denrées ou de fournitures, pour le restaurateur et l'hébergeur qui n'ont pas coché « Revente d'articles » (D10). »
  - « Un remboursement noté entre au livre des recettes en négatif, à sa date, avec son mode, les espèces distinguées (D3). »
- **Ce sur quoi repose la décision, à compléter par :** « Code de commerce, L. 123-28 (« marchandises, objets, fournitures et denrées à emporter ou à consommer sur place, ou de fournir le logement »), relu le 12/12/2026. »
- **État, à compléter par :** « Complétée le 12/12/2026 (étude de complétude de la partie 11). »

### Complément de cahier/4 · R89 (à ajouter à l'entrée existante)

- **Ce que PILIQI fait, nouveau point :** « 7. Comptabilité, totaux et téléchargements : l'écriture `411` contre `530` en espèces, `5115` par carte, `5118` en ligne, ou `4674` « Remboursements aux clients à rapprocher » par chèque ou par virement, à la date du remboursement, et son écriture inverse s'il est contre-passé ; le remboursé du jour par mode dans `totaux_encaissements_jour`, à part de l'encaissé ; une ligne par remboursement dans le relevé des encaissements et son CSV, et en négatif au livre des recettes ; la liste « Remboursements à rapprocher » de qui affecte la banque (étude de la partie 11, D3). »
- **Ce sur quoi repose la décision, à compléter par :** « Plan comptable général consolidé au 1er janvier 2026, art. 1011-5 (pas de compensation), 1214-46 et 1215-51 ; Code de commerce, L. 123-28 et D. 123-205-1, relus le 12/12/2026. »
- **État, à compléter par :** « Complétée le 12/12/2026 (étude de complétude de la partie 11). »

### Complément de cahier/4 · R33 (à ajouter à l'entrée existante)

- **Ce que PILIQI fait, nouveau point :** « La date de fin de l'exercice en cours borne aussi l'exercice comptable de la société, le choix « Exercice en cours » des graphiques et le raccourci « Exercice en cours » des téléchargements (F11.7), jamais l'année civile quand l'exercice est décalé. »
- **État, à compléter par :** « Complétée le 12/12/2026 (étude de complétude de la partie 11). »

### Complément de cahier/4 · R51 (à ajouter à l'entrée existante)

- **Ce que PILIQI fait, nouveau point :** « À la clôture, les travaux d'inventaire (N11.9) proposent la ligne du stock de marchandises de chaque établissement (`37`, variation en `6037`) depuis l'état du stock à la date de clôture ; qui tient la comptabilité la valide ou la corrige d'après le comptage ; une dépréciation se saisit en `397` (PCG, art. 1121-1, lu le 12/12/2026). »
- **État, à compléter par :** « Complétée le 12/12/2026 (étude de complétude de la partie 11). »

### Lignes du tableau récapitulatif

```markdown
| D1 | Écritures de la société enregistrées, numérotées, validées ; périodes figées | Ajout seul ; numérotation continue par journal ; brouillard pour les seules saisies ; mois figé au plus tard le 1er du deuxième mois ; opération tardive au premier jour ouvert avec sa date de survenance | `comptabilite.md` | Décision prise le 12/12/2026 ; règles à compléter ; réponse en attente |
| D2 | Écritures générées et leurs comptes | Une écriture par document ; tickets par clôture du jour ; PCG 2026 et subdivisions de PILIQI en table datée | `comptabilite.md` | Décision prise le 12/12/2026 ; règles à compléter ; réponse en attente |
| D3 | Remboursement noté | L'avoir s'émet toujours ; `411` contre `530`, `5115`, `5118`, ou `4674` par chèque ou virement ; compté à part des encaissements ; à rapprocher sauf en espèces ; relevé et livre des recettes | `comptabilite.md`, `tableau-de-bord.md`, `emails-audit-fichiers.md` | Décision prise le 12/12/2026 d'après la décision de l'éditeur ; geste, caisse et TVA déjà écrits (R89) ; règles à compléter ; réponse en attente |
| D4 | FEC de la société | Dix-huit champs ; exercice clos seulement ; contrôle avant la remise ; description jointe ; gardé avec son empreinte | `comptabilite.md` | Décision prise le 12/12/2026 ; 19e colonne en question ; réponse en attente |
| D5 | Documentation de la comptabilité | Rédigée et datée par PILIQI, une version par changement de règle | `comptabilite.md` | Décision prise le 12/12/2026 ; sans question de droit |
| D6 | Comptes annuels | Modèle selon la taille ; arrêtés dans PILIQI ; dépôt et confidentialité rappelés, jamais faits | `comptabilite.md` | Décision prise le 12/12/2026 ; réponse en attente |
| D7 | Liasse fiscale | Préparée depuis la balance ; jamais transmise par PILIQI | `comptabilite.md` | Décision prise le 12/12/2026 ; selon Q11.4 ; réponse en attente |
| D8 | Bilan d'ouverture | Import d'un FEC ou d'une balance, ou saisie ; exercice commencé avant l'arrivée tenu hors de PILIQI | `comptabilite.md` | Décision prise le 12/12/2026 ; réponse en attente |
| D9 | Conservation des documents comptables | Dix ans ; export complet ; liste des effacements | `caisse-et-clotures.md` | Décision prise le 12/12/2026 ; question de S11 |
| D10 | Micro-entrepreneur | Livres seulement ; ni clôture, ni comptes annuels, ni liasse ; registre des achats avec les charges d'achat | `comptabilite.md`, `emails-audit-fichiers.md` | Décision prise le 12/12/2026 ; réponse en attente |
```

## 5. Questions pour l'éditeur

### Q11.1 · Tranchée par l'éditeur le 12/12/2026 : la comptabilité de la société ne se modernise pas

La consigne posait la question de savoir si la décision du 10/12/2026 (« je veux moderniser, donc toute la partie comptable », sur un écran de l'espace du cabinet) valait aussi pour la comptabilité de la société. L'éditeur a répondu a : seuls les écrans de l'espace du cabinet se modernisent ; les écrans existants de la comptabilité de la société (075, 093, 108) se gardent et se complètent seulement, dans leur aspect. Ce qui n'a aucun écran (N11.1 à N11.14) se dessine au style des images acceptées de l'espace de la société (080, 081), jamais au style modernisé du cabinet. Décision déjà écrite dans `nouveau-piliqi.md` le 12/12/2026, à la suite de l'exception de l'espace du cabinet.

Trois choix de produit restent ; l'option a est mon choix par défaut.

### Q11.2 · Qui tient la comptabilité de la société en « Tenue dans PILIQI » ?

**Écran changé.** N11.1 à N11.14 ; 093 ; la liste des pages de l'expert-comptable déclaré.

**Le contexte.**

- `comptabilite.md` donne la production du FEC au propriétaire et à l'expert-comptable déclaré, jamais au cabinet lié ; elle ne dit pas qui saisit, valide, affecte la banque, fait l'inventaire et clôture.
- `cabinets.md` n'ouvre à l'expert-comptable déclaré que « Ventes et achats », les charges et la TVA (C1) ; pour les charges, le propriétaire ne valide que quand aucun comptable ne le fait (`charges-et-tva.md`).
- L'administrateur de tous les établissements lit déjà, dans « Mon cabinet », ce que voit le propriétaire (`comptes-et-equipe.md`).
- Le travail mis de côté (QE15) proposait le propriétaire et l'expert-comptable déclaré seuls.

**Les options.**

- **a. Recommandée : le propriétaire et l'expert-comptable déclaré tiennent la comptabilité ; l'administrateur de tous les établissements la lit.**
  - Conséquences :
    - saisir, valider, extourner, lettrer, affecter la banque, figer un mois, faire l'inventaire, arrêter les comptes, clôturer et produire le FEC : eux seuls, avec la double authentification pour la clôture et le FEC ;
    - `cabinets.md` ajoute « Comptabilité » aux pages de l'expert-comptable déclaré (C1), et `isolation-et-lectures.md` la lecture des écritures de tous les établissements de sa déclaration (C2) ;
    - avec un expert-comptable déclaré actif, les entrées de l'« À faire » de la comptabilité vont à lui ; le propriétaire les a dans « À surveiller » ;
    - jamais un responsable, un vendeur, un observateur, un administrateur d'une sélection ni un compte du cabinet lié.
- **b. La même chose, plus une autorisation « Comptabilité : tenir » que le propriétaire coche à un administrateur de tous les établissements.**
  - Conséquences : une autorisation de plus au référentiel, jamais précochée, au journal d'audit ; utile à une société qui a un comptable salarié ; le FEC reste au propriétaire et à l'expert-comptable déclaré (règle existante).
- **c. Comme les charges : l'expert-comptable déclaré seul quand il en a un, sinon le propriétaire.**
  - Conséquences : le propriétaire ne fait plus rien dès qu'il déclare un expert-comptable, même pour corriger une affectation de banque ; cohérent avec les charges, mais il perd la main sur sa clôture.

### Q11.3 · Le plan de comptes se personnalise-t-il ?

**Écran changé.** N11.3, N11.4, N11.5, N11.14.

**Le contexte.**

- L'entité « établit un plan de comptes conforme » au PCG et peut le subdiviser (PCG, art. 1011-5) [S5].
- Les écritures générées suivent une table de PILIQI (D2) ; un compte choisi par la société pour une écriture générée changerait la documentation (D5) d'une société à l'autre.
- Un bilan d'ouverture importé d'un autre logiciel porte ses propres subdivisions (N11.14).
- Le travail mis de côté (QE8) proposait : aucun plan personnalisable.

**Les options.**

- **a. Recommandée : aucun plan personnalisable : les comptes du PCG en vigueur, les subdivisions de PILIQI et les comptes auxiliaires des clients et des fournisseurs.**
  - Conséquences : un FEC et une documentation identiques d'une société à l'autre ; une subdivision importée se range sur un compte de PILIQI au bilan d'ouverture ; l'expert-comptable précise par le libellé ou l'auxiliaire.
- **b. La société crée des subdivisions d'un compte du plan, pour ses seules écritures saisies.**
  - Conséquences : une table de comptes de la société, des subdivisions jamais utilisées par les écritures générées ; la balance et le FEC les montrent ; un contrôle refuse une subdivision qui ne commence pas par son compte.
- **c. Un plan réglable, chaque type de charge et chaque nature de vente sur le compte que choisit la société.**
  - Conséquences : la table de génération devient propre à chaque société ; la documentation (D5) et les tests se multiplient ; risque d'erreur de rangement sans comptable.

### Q11.4 · PILIQI transmet-il la liasse fiscale ?

**Écran changé.** N11.11.

**Le contexte.**

- `comptabilite.md` met la liasse fiscale dans ce que PILIQI tient, sans dire s'il la dépose.
- La liasse se dépose par voie électronique : saisie dans l'espace professionnel au régime simplifié, partenaire EDI au réel normal (lu en résumé) [S4] [S8].
- Tout service extérieur se soumet à l'éditeur, un par un (`outillage.md`) ; aucun n'est accepté.

**Les options.**

- **a. Recommandée : PILIQI prépare les tableaux et ne transmet rien (D7).**
  - Conséquences : la société recopie les cases dans son espace professionnel, ou son expert-comptable les dépose par son partenaire ; aucune habilitation à demander.
- **b. PILIQI devient partenaire EDI, ou passe par un partenaire, pour transmettre la liasse.**
  - Conséquences : un service extérieur à choisir et à soumettre ; les accusés de réception à garder ; la double authentification du propriétaire pour chaque envoi ; un lot de plus.
- **c. La liasse sort de ce que PILIQI tient.**
  - Conséquences : `comptabilite.md` se corrige ; N11.11 ne garde que les comptes annuels.

## 6. Écrans nouveaux à dessiner, analyse des écrans existants et défauts à proposer

Les écrans nouveaux suivent le style des images acceptées de l'espace de la société (080, 081) : cartes à icône, chiffres mis en avant, puces d'état (« Brouillard », « Validée », « Extournée », « Ouvert », « Figé », « En clôture », « Clos », « Lettrée », « À rapprocher », « Rapproché », « À classer », « Contrôlé », « Arrêtés », « Préparée », « Produit »), filtres en pastilles, menu « ⋯ », peu de texte, explications dans les bulles « i », vert dans l'espace de la société, indigo dans le panneau d'un établissement ; jamais le style modernisé de l'espace du cabinet (Q11.1, décision de l'éditeur du 12/12/2026). Les messages entre guillemets entrent au catalogue. Un geste qui ne change que l'affichage (pastille, filtre, déplier une écriture, changer le compte du grand livre parmi ceux déjà lus) n'appelle pas le serveur.

Accès commun :

- La comptabilité (N11.1 à N11.12, N11.14) se tient dans l'espace de la société, par qui la tient selon Q11.2, et se lit par l'administrateur de tous les établissements ; jamais dans le panneau d'un établissement, jamais par un responsable, un vendeur, un observateur ni un compte du cabinet lié ; le FEC, par le propriétaire et l'expert-comptable déclaré seulement (règle existante).
- Une société suspendue, résiliée, révoquée ou close lit tout et ne fait plus aucun geste ; un exercice « Tenue par mon cabinet » ne montre que 093 dans son état actuel et le FEC remis ; un exercice « Tenue hors de PILIQI » ne montre que l'export des écritures de gestion (N11.12) ; un micro-entrepreneur, ses livres (D10).
- Aucun écran ne désigne une ligne par son `id`, seulement par son uuid ; une pièce mène au document dans son établissement seulement pour qui peut l'y ouvrir. Le mot « établissement » est le seul employé.

### N11.1 · « Tenue de l'exercice » (partie 11, espace de la société ; carte en tête de 093 et fenêtre « Changer la tenue »)

- **Accès.** Lecture : qui voit la comptabilité. Choix et reprise : le propriétaire, avec la double authentification (règle existante).
- **Contenu.**
  - L'exercice en cours et le suivant : dates, tenue, depuis quand, qui l'a choisie.
  - Pour « Tenue par mon cabinet » : les conditions, chacune cochée ou non (tous les établissements, présents et futurs ; factures ; paiements ; avoirs ; clôtures de caisse ; factures d'achat ; avoirs fournisseur ; charges ; banque partagée en lecture seule).
  - Pour un exercice commencé avant l'arrivée dans PILIQI : « Tenue hors de PILIQI », seul choix avec « Tenue par mon cabinet » (D8).
- **Boutons.** « Choisir cette tenue » ; « Reprendre l'exercice dans PILIQI » ; « Annuler ».
- **États.**
  - Conditions manquantes : « Votre cabinet n'a pas accès à : [liste]. La tenue par votre cabinet demande tous ces accès. »
  - Reprise : « Toute la comptabilité de cet exercice se reprend dans PILIQI, depuis son premier jour. Votre cabinet garde son dossier. »
  - Fin du lien avant la clôture : « Le lien avec votre cabinet a pris fin : l'exercice [dates] se reprend dans PILIQI. » (règle existante)
  - Exercice clos : « Exercice clos : sa tenue ne change plus. »

### N11.2 · « Écritures » (partie 11, espace de la société, sous « Comptabilité »)

- **Accès.** Qui voit la comptabilité ; gestes : qui la tient (Q11.2).
- **Contenu.**
  - Bandeau des mois de l'exercice, chacun « Ouvert » ou « Figé ».
  - Filtres : journal (`VT-MTR`, `CA-ESP-LYO`, `CH`, `BQ01`, `OD`…), mois, état, établissement (« Toute la société » ou un établissement de la portée), recherche (pièce, compte, montant).
  - Liste par pages : numéro, date, journal, pièce, libellé, débit, crédit, état ; une écriture se déplie sur ses lignes ; la pièce mène au document.
- **Boutons.** « Saisir une écriture » (N11.3) ; « Figer [mois] » ; « Extourner » (menu « ⋯ » d'une écriture saisie validée) ; « Télécharger le livre-journal » (PDF du mois, centralisé par journal, D1).
- **États.**
  - Brouillards dans le mois à figer : « 3 brouillards en mars : validez-les ou supprimez-les avant de figer le mois. »
  - Figer : « Mars se fige : aucune écriture n'y entrera plus. Une opération de mars arrivée plus tard prendra le 1er jour du mois ouvert. »
  - Mois figé de lui-même : « Figé par PILIQI le 01/05 (au plus tard avant la fin du mois suivant). »
  - Exercice d'une autre tenue : « Cet exercice est tenu par votre cabinet : voici vos écritures de gestion ; sa comptabilité est dans son dossier. »

### N11.3 · « Saisir une écriture » (partie 11, fenêtre ouverte depuis N11.2)

- **Accès.** Qui tient la comptabilité.
- **Contenu.** Journal (`OD`, `IN`, `BQ01`… ; jamais un journal de documents) ; date, dans un mois ouvert ; pièce (référence, fichier facultatif contrôlé comme une pièce) ; lignes : compte (recherche dans le plan), auxiliaire, libellé, débit, crédit ; total des débits, des crédits et l'écart, calculés dans le navigateur.
- **Boutons.** « Enregistrer au brouillard » ; « Valider » (jeton) ; « Annuler ».
- **États.**
  - « L'écriture n'est pas équilibrée : il manque 12,40 € au crédit. »
  - « Ce compte n'est pas dans le plan de comptes. » (Q11.3)
  - Date dans un mois figé : « Mars est figé : l'écriture prend le 1er avril, avec sa date de survenance. »
  - Validée : « Écriture OD 000127 validée. Elle ne se modifie plus : une erreur se corrige par une extourne. »

### N11.4 · « Grand livre » (partie 11, espace de la société, sous « Comptabilité »)

- **Accès.** Qui voit la comptabilité.
- **Contenu.** Compte ou plage de comptes, auxiliaire, période, établissement ; pour chaque compte : solde d'ouverture (lu dans `soldes_des_comptes_jour`), puis les lignes par pages (date, journal, numéro, pièce, libellé, débit, crédit, solde progressif, lettrage), totaux.
- **Boutons.** « Télécharger » (PDF, CSV, XLSX, formules désamorcées).
- **États.** « Aucun mouvement sur ce compte pendant la période. »

### N11.5 · « Balance » (partie 11, espace de la société, sous « Comptabilité »)

- **Accès.** Qui voit la comptabilité.
- **Contenu.** Période, établissement, niveau (comptes ou comptes auxiliaires) ; solde d'ouverture, mouvements au débit et au crédit, solde ; totaux, puce « Équilibrée ». Lue dans `soldes_des_comptes_jour`, jamais dans les écritures.
- **Boutons.** « Télécharger » (PDF, CSV, XLSX) ; un clic sur un compte ouvre son grand livre (N11.4).
- **États.** Écart trouvé par la vérification de la nuit : « Écart de [montant] entre la balance et les écritures : l'éditeur est prévenu. »

### N11.6 · « Lettrage » (partie 11, espace de la société, sous « Comptabilité »)

- **Accès.** Qui tient la comptabilité.
- **Contenu.** Compte de tiers (`411`, `4117`, `401`, `4191`…) et auxiliaire ; lignes non lettrées, puis lettrées ; somme des lignes choisies, dans le navigateur. PILIQI lettre de lui-même une facture et les paiements ou avoirs qui la soldent.
- **Boutons.** « Lettrer » ; « Délettrer » ; « Proposer » (mêmes montants, même pièce).
- **États.** « Les lignes choisies ne s'équilibrent pas : écart de 0,40 €. » ; « Tout est lettré sur ce compte. »

### N11.7 · « Affecter une opération » et « Remboursements à rapprocher » (partie 11, ajoutés à N10.5 « Banque de la société »)

- **Accès.** Qui tient la comptabilité ; lecture : qui voit les finances (étude de la partie 10).
- **Contenu.**
  - Fenêtre d'une opération : date, libellé, montant ; parts, chacune vers une facture, une charge, une CA3, une remise de carte, un remboursement noté ou un compte ; propositions (même montant, numéro lu dans le libellé) parmi les seuls documents de la portée ; une opération sans document va en `4711`, puce « À classer ».
  - Liste « Remboursements à rapprocher » (D3) : date, établissement, avoir, mode, montant, âge.
- **Boutons.** « Affecter » (jeton) ; « Ajouter une part » ; « Contre-passer l'affectation » (jeton, motif).
- **États.**
  - « Les parts font 1 180,00 € ; l'opération 1 200,00 €. »
  - « Remboursement de 24,00 € par carte du 12/11 : toujours pas rapproché de la banque. » (au-delà de 30 jours)
  - Aucune banque (Q10.2 de l'étude de la partie 10) : « Importez un relevé de votre banque pour affecter ses opérations. »

### N11.8 · « Immobilisations » (partie 11, espace de la société, sous « Comptabilité »)

- **Accès.** Qui tient la comptabilité ; lecture : qui voit la comptabilité.
- **Contenu.** Liste : libellé, date de mise en service, valeur HT, mode et durée d'amortissement, cumul, valeur nette ; fiche : plan d'amortissement année par année, charge d'origine (Q10.1 de l'étude de la partie 10), sortie ou cession et sa ligne de vente « Cession d'un bien d'investissement de la société ».
- **Boutons.** « Ajouter une immobilisation » ; « Sortir ou céder » ; « Télécharger le tableau des immobilisations ».
- **États.** « Indiquez la date de mise en service : l'amortissement en part. » ; « Dotations de [année] : proposées dans les travaux d'inventaire. »

### N11.9 · « Travaux d'inventaire » (partie 11, espace de la société, sous « Comptabilité » ; étape 3 de N11.10)

- **Accès.** Qui tient la comptabilité.
- **Contenu.** Une liste guidée, une ligne par travail, chacune avec le montant proposé, sa pièce et son état (« À faire », « Validé », « Sans objet ») :
  - factures non parvenues et avoirs à recevoir (`408`, `4098`) ; factures à établir et avoirs à établir (`418`, `4198`) ;
  - charges et produits constatés d'avance (`486`, `487`), proposés depuis les charges qui couvrent une période au-delà de la clôture et les factures dont la date de prestation la suit ;
  - stock de marchandises de chaque établissement (`37`, `6037`), depuis l'état du stock à la date de clôture (complément de R51) ; dépréciation (`397`) ;
  - créances douteuses, provisions, dotations aux amortissements (N11.8) ;
  - régularisations de TVA (`44586`, `44587`), sauf en franchise en base, au remboursement forfaitaire agricole ou en activité exonérée.
- **Boutons.** « Valider » ; « Sans objet » ; « Ajouter un travail ».
- **États.** Chaque écriture d'inventaire s'extourne d'elle-même au premier jour de l'exercice suivant, ce que dit la bulle « i ».

### N11.10 · « Clôture de l'exercice » (partie 11, espace de la société, sous « Comptabilité »)

- **Accès.** Qui tient la comptabilité ; double authentification à la dernière étape.
- **Contenu.** Six étapes, chacune avec son état :
  1. tous les mois figés, aucun brouillard ;
  2. toutes les opérations de banque affectées, `4711` soldé ;
  3. travaux d'inventaire validés (N11.9) ;
  4. balance contrôlée (N11.5) ;
  5. comptes annuels arrêtés (N11.11) ;
  6. clôture : FEC produit (N11.12), à-nouveaux de l'exercice suivant au journal `AN`.
- **Boutons.** « Étape suivante » ; « Clôturer l'exercice » (jeton).
- **États.**
  - « Il reste à classer en 4711 : 3 opérations, 412,80 €. »
  - « Mars et avril ne sont pas figés. »
  - « Exercice clos le 15/04/2028 par [nom]. Ses écritures, son FEC et ses comptes ne changent plus. »

### N11.11 · « Comptes annuels et liasse » (partie 11, espace de la société, sous « Comptabilité »)

- **Accès.** Qui tient la comptabilité ; lecture : qui voit la comptabilité.
- **Contenu.**
  - Taille proposée (bilan, chiffre d'affaires net, nombre moyen de salariés à saisir) et modèle : base, abrégé, micro-entreprise (D6).
  - Bilan, compte de résultat, colonne de l'exercice précédent ; annexe, ou mentions à la suite du bilan (PCG, art. 811-7), à compléter.
  - Liasse : tableaux 2033 ou 2050 selon le régime, chaque case avec les comptes qui la forment ; cases à saisir signalées (D7).
  - Rappel du dépôt et de la confidentialité possible.
- **Boutons.** « Arrêter les comptes » (jeton) ; « Préparer la liasse » ; « Télécharger » (PDF, tableur).
- **États.**
  - « Premier exercice tenu dans PILIQI : le compte de résultat de l'exercice précédent n'est pas repris. »
  - « Votre société peut déclarer ses comptes non publics lors de leur dépôt au greffe (micro-entreprise). »
  - Entrepreneur individuel : « Aucun dépôt au greffe pour un entrepreneur individuel. »
  - Selon Q11.4 a : « PILIQI ne transmet pas la liasse : déposez-la dans votre espace professionnel, ou par votre expert-comptable. »

### N11.12 · « Fichier des écritures comptables » (partie 11, espace de la société, sous « Comptabilité » ; lien depuis 108)

- **Accès.** Le propriétaire et l'expert-comptable déclaré (règle existante) ; jamais un compte du cabinet lié.
- **Contenu.**
  - Pour chaque exercice clos tenu dans PILIQI : le FEC produit (date, qui, empreinte, puce « Contrôlé »), sa description et la version de la documentation (D5).
  - Exercice ouvert : « Écritures de l'exercice en cours » au même format, sans le nom d'un FEC.
  - « Tenue hors de PILIQI » : « Écritures de gestion (format du FEC) », par période (`comptabilite.md`).
  - « Tenue par mon cabinet » : « FEC remis par votre cabinet le JJ/MM/AAAA ».
- **Boutons.** « Produire le FEC » (jeton, en arrière-plan) ; « Télécharger » ; « Télécharger la description ».
- **États.**
  - Exercice non clos : « Le FEC se produit pour un exercice clos. »
  - Contrôle échoué : la raison, et « La production s'arrête : l'éditeur est prévenu. »
  - Prêt : notification ; chaque téléchargement au journal d'audit.

### N11.13 · « Livre des recettes et registre des achats » (partie 11, dans 014, 053 et 108, pour un micro-entrepreneur)

- **Accès.** Le propriétaire, et qui a « télécharger les documents par période » ; seulement pour une société au régime de la micro-entreprise.
- **Contenu.**
  - Livre des recettes : date, référence de la pièce, client tel qu'il est écrit, nature, montant, mode, les espèces dans une colonne à part ; les ventes de moins de 76 € regroupées par jour ; les remboursements en négatif (D3).
  - Registre des achats, récapitulé par année : date, fournisseur, référence de la pièce, montant, mode quand PILIQI le connaît ; factures d'achat, avoirs fournisseur et charges d'achat (D10).
- **Boutons.** « Télécharger (PDF) » ; « Télécharger (tableur) ».
- **États.** Registre absent pour une activité de services seule : « Votre activité ne demande pas de registre des achats. »

### N11.14 · « Bilan d'ouverture » (partie 11, espace de la société, sous « Comptabilité », avant la première écriture validée du premier exercice tenu dans PILIQI)

- **Accès.** Qui tient la comptabilité.
- **Contenu.** Source : FEC de l'exercice précédent, balance (CSV), ou saisie ; fichier déposé (contrôlé comme une pièce, empreinte) ; aperçu des comptes, auxiliaires et soldes ; correspondance d'un compte inconnu vers un compte du plan (Q11.3 a) ; résultat de l'exercice précédent en `12`.
- **Boutons.** « Importer » (jeton) ; « Valider le bilan d'ouverture » (jeton) ; « Recommencer ».
- **États.**
  - « Le bilan importé n'est pas équilibré : écart de 85,00 €. »
  - « Le compte 4011002 n'est pas dans le plan : choisissez son compte. »
  - « Ce fichier est déjà importé. »
  - Validé : « Bilan d'ouverture validé : écriture AN 000001. »

### Analyse des écrans existants (6 entrées pour 8 écrans : images 001, 014, 028, 040, 053, 075, 093 et 108 vues)

Chaque entrée ne liste que ce qui manque à l'écran ; il ne se redessine pas (décision de l'éditeur du 09/12/2026, et du 12/12/2026 pour la comptabilité de la société).

**E11.1 · 001 et 040 « Tableau de bord » d'un établissement (responsable), et l'état du propriétaire**

- **Route et partie.** `{"v":"m","g":"MTR","t":"dash"}` (H. Perrin, Montreuil), `{"v":"m","g":"LYO","t":"dash"}` (M. Joseph, Lyon) ; partie 11 ; images vues ; code `pgEtabDash` (app-dash.js) et `graphiquesDuEtablissement`.
- **Verdict.** Incomplet.
- **Ce qui manque.**
  - « À faire » avec le bouton du geste (« Émettre », « Valider », « Facturer », « Fermer ma caisse »), et « À surveiller » à part, avec « Voir » seul, tous deux sous les filtres d'urgence (M11.22).
  - L'état du responsable à qui le propriétaire coche les graphiques, et celui du propriétaire : quatre chiffres clés (jamais la TVA pour un responsable), période, « Comparer avec l'année précédente », « Ajouter un graphique », cartes en deux colonnes, phrase grise des établissements non comptés ; « Écart des prix d'achat » seulement dans un établissement « Revente d'articles » (M11.23).
  - Le propriétaire qui a coché « Je vends moi-même ici » : ses ventes et sa caisse « à faire » (M11.21).
  - « Aujourd'hui » : dépôts de garantie reçus et rendus à part ; l'état de toutes les caisses de l'établissement ; « Remboursé » par mode, sous l'encaissé (D3).
  - Factures à encaisser : dont un paiement contre-passé ; retenue de garantie à part, jamais en retard (M11.25).
  - Avoirs non utilisés : nombre et montant (M11.26).
  - Les lignes d'activité de E8.10 (étude de la partie 8) et les factures rejetées de E9.8 (étude de la partie 9), citées sans les refaire.
  - États : établissement fermé ou cédé (lecture seule), société suspendue, avant la validation de la société ou le choix du régime (E3.8 de l'étude de la partie 3).
- **Défauts.** F11.1, F11.2, F11.3, F11.10 ; « magasin » (F3.4, F5.12).

**E11.2 · 028 « Tableau de bord » d'un vendeur**

- **Route et partie.** `{"v":"m","g":"VIN","t":"dash"}` (T. Girard, Vincennes) ; partie 11 ; image vue ; code `pgEtabDash`.
- **Verdict.** Incomplet.
- **Ce qui manque.**
  - Le bouton du geste sur chacune de ses entrées : « Reprendre » (brouillon), « Relancer » (devis qui expire), « Facturer » (devis accepté), « Fermer ma caisse ».
  - Ses factures à encaisser, quand il peut encaisser (nombre, restant dû, en retard, contre-passées).
  - « Remboursé » par mode dans ses encaissements du jour (D3).
- **Défauts.** F11.1, F11.2 ; « magasin » (F3.4).

**E11.3 · 014 et 053 « Télécharger les documents » d'un établissement**

- **Route et partie.** `{"v":"m","g":"MTR","t":"dl"}` (H. Perrin), `{"v":"m","g":"LYO","t":"dl"}` (M. Joseph) ; partie 11 ; images vues ; code `pgTelecharger` (app-real4.js), adapté par app-etab2.js.
- **Verdict.** Incomplet.
- **Ce qui manque.**
  - Types : état de la taxe de séjour (« Hébergement ») ; livre des recettes et registre des achats (N11.13) ; remboursements dans le relevé des encaissements (D3).
  - « État du stock à une date » pour qui a « Produits : voir la valeur totale du stock », sans la case du téléchargement (E5.12 de l'étude de la partie 5).
  - Fichiers des factures reçues et rapports de validation (E9.13 de l'étude de la partie 9), états des activités (E8.11 de l'étude de la partie 8), cités sans les refaire.
  - La colonne « Établissement » ne dit rien dans le panneau d'un seul établissement : elle peut s'ôter (simple remarque).
- **Défauts.** F11.7, F11.8 ; « magasin » (F3.4).

**E11.4 · 108 « Télécharger les documents » de la société**

- **Route et partie.** `{"v":"s","t":"dl"}` (N. Lebrun, SAS Lebrun Mobile) ; partie 11 ; image vue ; code `pgTelecharger`.
- **Verdict.** Incomplet.
- **Ce qui manque.**
  - Une carte « Comptabilité » qui mène au FEC (N11.12), aux écritures de gestion en « Tenue hors de PILIQI » et à la documentation (D5) ; cahier/5 · L37 attend « l'export comptable de la société dans 108 ».
  - L'état du stock à une date de chaque établissement de la portée où la personne voit la valeur du stock (`isolation-et-lectures.md`) ; l'état de la taxe de séjour de chaque établissement « Hébergement » ; le livre des recettes et le registre des achats (N11.13).
  - Remboursements dans le relevé des encaissements (D3).
  - L'état d'une société sans établissement « Revente d'articles » ou sans charge, et la phrase du service des tâches après deux minutes (règle existante).
- **Défauts.** F11.7, F11.8, F11.9 ; « Magasins », « magasin » (F3.4).

**E11.5 · 075 « Bonjour » (accueil de la société)**

- **Route et partie.** `{"v":"acc"}` ; partie 11 (point discuté D9 de `PARTIES-ET-ECRANS.md`) ; image vue (J. Morel, SAS Atelier Morel, « Espace client (proposé) ») ; code `socDash` (app-fin2.js) pour l'état de l'image, `pgSocDash` (app-real3.js) pour les autres.
- **Verdict.** Incomplet.
- **Ce qui manque.**
  - « À faire » et « À surveiller » de la société (E3.8 de l'étude de la partie 3).
  - Pour le propriétaire et l'administrateur à qui il coche les graphiques : les quatre chiffres clés, les filtres (dont « Tous mes établissements » ou un seul) et les cartes ; `pgSocDash` les a, l'image non.
  - « Vos établissements » : avoirs non utilisés (nombre, montant) ; factures rejetées, refusées ou non transmises (E9.8) ; nombres « À faire » par groupe, lus et non tirés au hasard.
  - La tenue de l'exercice en cours (N11.1), en une ligne.
  - En « Tenue dans PILIQI », les tuiles « Clients à encaisser » et « Ventes de novembre » lues dans `totaux_a_encaisser` et `totaux_ventes_jour`, « Fournisseurs à payer » dans `soldes_des_comptes_jour` ; « Solde bancaire » dans le dernier relevé importé (F10.6 de l'étude de la partie 10).
  - « Prochaines échéances » : selon Q10.3 de l'étude de la partie 10 ; le dépôt des comptes annuels quand ils sont arrêtés (D6).
- **Défauts.** F10.6 (repris) ; aucun nouveau.

**E11.6 · 093 « Comptabilité » (la comptabilité de la société, vue par le client)**

- **Route et partie.** `{"v":"mc","t":"compta"}` ; rangé en partie 16, comme la banque l'était en partie 10 (point D11 de `PARTIES-ET-ECRANS.md`) : la partie 11 n'y ajoute que les états « Tenue dans PILIQI » et « Tenue hors de PILIQI » ; image vue ; code `mcCompta` (app-soc.js).
- **Verdict.** Incomplet pour la partie 11 ; son état « Tenue par le cabinet » s'analyse à la partie 16.
- **Ce qui manque.**
  - La carte « Tenue de l'exercice » en tête (N11.1).
  - En « Tenue dans PILIQI » : la page sous « Finances » de l'espace de la société, et non sous « Mon cabinet » ; le sous-titre « Tenue dans PILIQI » ; les mêmes tuiles (chiffre d'affaires, résultat provisoire, trésorerie, clients à encaisser, fournisseurs à payer), le chiffre d'affaires par mois et le compte de résultat simplifié lus dans `soldes_des_comptes_jour` ; « Dernières écritures » de la société ; les liens vers N11.2 à N11.14 ; les entrées de l'« À faire » de la comptabilité.
  - En « Tenue hors de PILIQI » : la seule carte de l'export des écritures de gestion (N11.12).
  - Pour un micro-entrepreneur : ses livres (N11.13) à la place des tuiles.
- **Défauts.** Aucun nouveau pour la partie 11.

### Défauts à proposer à l'éditeur

Ce qui est faux sur un écran existant, et non manquant. Chaque correction garde l'aspect de l'écran : seuls le texte, la liste ou le comportement en cause changent. Chacune attend l'accord de l'éditeur. F3.4, F4.1 et F5.12 des études des parties 3, 4 et 5 (« magasin ») et F10.6 de l'étude de la partie 10 valent aussi ici : repris, non comptés.

| Repère | Écrans | Ce qui est faux | Source | Proposition |
|---|---|---|---|---|
| F11.1 | 001, 028, 040 (`pgEtabDash`) | « Déconnexion » est rangé parmi les raccourcis, à côté de « Caisse » et « Nouvelle facture ». | `tableau-de-bord.md` (raccourcis : « Caisse », « Nouvelle facture », « Nouveau devis », « Facture d'achat ») | Retirer « Déconnexion » des raccourcis ; elle reste dans le menu du compte. |
| F11.2 | 001, 028, 040 (`dbAFaire`) | Un seul bloc « À faire », chaque ligne avec « Voir », qu'elle soit un geste de la personne ou de son équipe. | `tableau-de-bord.md` (« À faire » avec le bouton du geste ; « À surveiller » avec « Voir » pour seul bouton ; deux parties) | Deux parties, et le bouton du geste sur chaque ligne de « À faire » (E11.1, E11.2). |
| F11.3 | 001, 028, 040 (`dbNet`, `M.docs.filter`, app-dash.js) | « Aujourd'hui » et les chiffres de la semaine, du mois et de l'année relisent tous les documents. | `developpement.md`, « Vitesse » ; E6.14 de l'étude de la partie 6, qui le renvoie ici | Lire `totaux_ventes_jour` et `totaux_encaissements_jour` (M11.31, M11.33). |
| F11.4 | Graphiques de 075 et du panneau (`voitLesGraphiques`, `chiffresCles`, app-real3.js) | Tout administrateur voit les graphiques, sans la case ; un administrateur d'une sélection voit la carte « TVA à payer ». | `comptes-et-equipe.md` (« Tableau de bord : voir les graphiques », jamais précochée) ; `tableau-de-bord.md` (TVA pour le propriétaire et l'administrateur de tous les établissements seulement) | Graphiques avec la case seulement ; TVA au propriétaire et à l'administrateur de tous les établissements. |
| F11.5 | Graphiques (`barresSvg`, carte `tva_mois`, `chiffresCles`) | Une valeur négative se dessine à zéro (`Math.max(0, v)`) : un mois où les avoirs dépassent les ventes, ou un crédit de TVA, disparaissent ; la bulle de la TVA dit « L'état de TVA officiel, avec l'exigibilité des services […], viendra avec la comptabilité ». | `tableau-de-bord.md` (la TVA du graphique est celle de `TvaDeLaPeriode`, exigibilité des services comprise) ; `charges-et-tva.md` | Barres sous l'axe pour un négatif, « Crédit » pour une TVA négative ; bulle : « Estimation calculée comme la TVA de la période : livraisons au mois de leur livraison, services au mois de leurs encaissements. » |
| F11.6 | Graphiques (`chiffresCles`) | Le chiffre clé « Achats HT du mois » se montre toujours. | `tableau-de-bord.md` (« quand le tableau compte au moins un établissement qui a coché « Revente d'articles » ») | Ne le montrer qu'à cette condition. |
| F11.7 | 014, 053, 108 (`bornesDuRaccourci('exercice')`, app-real4.js) | « Exercice en cours » et « Exercice précédent » donnent l'année civile, quel que soit le mois de fin d'exercice. | `caisse-et-clotures.md` (date de fin de l'exercice en cours, jamais le seul mois) ; cahier/4 · R33 | Bornes lues de la date de fin d'exercice gardée (complément de R33). |
| F11.8 | 014, 053, 108 (`pm: !x.fn`, app-etab2.js) | Des charges dites « Pièce manquante » quand « Seulement les charges validées » est choisi (« ACP-2027-11 », « SCI-LOY-11-2027 »). | `charges-et-tva.md` (« La pièce […] obligatoire pour valider ») | Une charge validée a toujours sa pièce ; « Manquante » ne se lit que sur une charge non validée, avec « Toutes les charges ». |
| F11.9 | 108 | Dates « Du 11/01/2027 » « Au 11/30/2027 » dans l'ordre mois/jour, sur un écran tout en français. | Aucune règle écrite ne fixe le format des dates ; incohérence avec l'interface en français | « Du 01/11/2027 » « Au 30/11/2027 » : date affichée JJ/MM/AAAA. |
| F11.10 | Panneau d'un établissement (`dbVoit`, `D.cab`, app-dash.js) | La maquette prévoit la vue d'un tableau de bord d'établissement par un compte du cabinet. | `cabinets.md`, `tableau-de-bord.md` (un compte d'un cabinet lié n'entre jamais dans un établissement d'un client) | Retirer cette vue. |

### Messages et « À faire » du module

| Texte | Qui le voit | Où | Jamais | Vient de |
|---|---|---|---|---|
| « Remboursé : [montant] € · [mode] » | Qui voit les encaissements du jour | « Aujourd'hui » (001, 028, 040) | Jour sans remboursement | D3 |
| « Remboursement de [montant] € par [mode] du JJ/MM : toujours pas rapproché de la banque. » | Qui tient la comptabilité | « À faire » de la société, N11.7 | Espèces ; moins de 30 jours ; établissement | D3 |
| « [N] brouillards en [mois] : validez-les ou supprimez-les avant de figer le mois. » | Qui tient la comptabilité | N11.2 | Établissement | D1 |
| « [Mois] se fige le JJ/MM : validez ses brouillards d'ici là. » | Qui tient la comptabilité | « À faire » de la société, 5 jours avant | Mois sans brouillard ; autre tenue | D1 ; M11.54 |
| « [Mois] est figé : l'écriture prend le 1er [mois ouvert], avec sa date de survenance. » | Qui saisit | N11.3 | — | D1 |
| « L'écriture n'est pas équilibrée : il manque [montant] € au [débit ou crédit]. » | Qui saisit | N11.3 | — | D1 |
| « Exercice [année] terminé : travaux d'inventaire et clôture à faire. » | Qui tient la comptabilité | « À faire » de la société | Autre tenue ; micro-entrepreneur | M11.54 |
| « Il reste à classer en 4711 : [N] opérations, [montant] €. » | Qui tient la comptabilité | N11.10, « À faire » | Établissement | D2 ; N11.7 |
| « Le FEC se produit pour un exercice clos. » | Propriétaire, expert-comptable déclaré | N11.12 | Compte du cabinet lié | D4 |
| « Comptes [année] arrêtés : déposez-les au greffe dans le mois qui suit leur approbation (deux mois par voie électronique). » | Propriétaire | « À faire » de la société | Entrepreneur individuel ; établissement | D6 |
| « Votre société peut déclarer ses comptes non publics lors de leur dépôt (micro-entreprise). » | Propriétaire | N11.11 | Société d'un groupe ; société qui ne remplit pas les seuils | D6 |
| « PILIQI ne transmet pas la liasse : déposez-la dans votre espace professionnel, ou par votre expert-comptable. » | Qui voit la comptabilité | N11.11 | Micro-entrepreneur | D7 ; Q11.4 a |
| « Premier exercice tenu dans PILIQI : indiquez votre bilan d'ouverture avant la première clôture. » | Qui tient la comptabilité | « À faire » de la société, N11.14 | Société créée dans PILIQI | D8 |
| « Votre cabinet n'a pas accès à : [liste]. La tenue par votre cabinet demande tous ces accès. » | Propriétaire | N11.1 | — | `comptabilite.md` |
| « Le lien avec votre cabinet a pris fin : l'exercice [dates] se reprend dans PILIQI. » | Propriétaire ; qui tient la comptabilité | « À faire » de la société, N11.1 | Exercice clos | `comptabilite.md` |
| « Votre activité ne demande pas de registre des achats. » | Micro-entrepreneur | N11.13 | — | D10 |
| « Écart de [montant] entre la balance et les écritures : l'éditeur est prévenu. » | Qui voit la comptabilité | N11.5 | — | `developpement.md` (vérification de la nuit) |
| « Les lignes choisies ne s'équilibrent pas : écart de [montant] €. » | Qui lettre | N11.6 | — | N11.6 |
| « Les parts font [montant] € ; l'opération [montant] €. » | Qui affecte | N11.7 | — | N11.7 |

## 7. Contradictions

Seules les contradictions entre deux textes sont ici ; un écran qui contredit une règle est un défaut (F11.1 à F11.10). La proposition du travail mis de côté de calculer les écritures à chaque lecture n'est pas une règle : D1 la tranche. Le test de cahier/5 · L29 qui appelle le serveur au changement de période est un document de travail que la règle prime : il est noté pour le lot (M11.57). Le protocole veut qu'une contradiction se soumette à l'éditeur : chaque proposition attend son accord. La contradiction entre « rien n'est remboursé » et la décision de l'éditeur du 12/12/2026 sur le remboursement est levée : les règles ont été réécrites le même jour (`paiements-et-avoirs.md`, `CLAUDE.md` ; cahier/4 · R89).

**C1 · Les pages de l'expert-comptable déclaré et sa comptabilité**

- `cabinets.md` : le compte de l'expert-comptable déclaré « n'ouvre de l'espace de la société que ses pages : « Ventes et achats », les charges et la TVA de la société, et, en lecture seule, son identité légale, son type d'activité et ses réglages fiscaux communs ».
- `comptabilite.md` : « Le FEC de la société se produit et se télécharge par le propriétaire ou par l'expert-comptable déclaré » ; `cabinets.md` : « L'export comptable de l'étape 5 reste au propriétaire du client et à l'expert-comptable déclaré », et, au rattachement, le dossier du cabinet reçoit « une copie de tout le travail que l'expert-comptable déclaré a fait dans l'espace de la société : la comptabilité générale de chaque exercice (écritures, lettrages, immobilisations, clôtures, comptes annuels, FEC) ».
- L'expert-comptable déclaré doit produire un FEC et tenir une comptabilité dans des pages qui ne lui sont pas ouvertes.
- Proposition : Q11.2 a : « Comptabilité » s'ajoute à ses pages, avec ce que sa déclaration lui ouvre.

**C2 · La lecture des écritures de tous les établissements**

- `isolation-et-lectures.md` ne permet de lire, dans la société, « les écritures et les documents de tous ses établissements » que « pour l'export comptable de la société produit par le propriétaire ou par l'expert-comptable de la société ».
- `comptabilite.md` : PILIQI tient « toute la comptabilité générale » : lettrage, rapprochement bancaire, grand livre, balance, clôture, qui lisent les écritures de tous les établissements bien au-delà de l'export.
- Proposition : M11.52 : la lecture s'étend aux pages de la comptabilité (N11.2 à N11.14), pour qui la tient ou la lit selon Q11.2, limitée aux établissements de sa portée ou de sa déclaration.

**C3 · Les charges de « Toute la société » dans le panneau d'un établissement**

- `emails-audit-fichiers.md` : les charges de « Toute la société » se téléchargent « pour qui les voit dans l'espace de la société, du cabinet ou, dans le panneau d'un établissement, pour l'expert-comptable déclaré ».
- `cabinets.md` : le compte de l'expert-comptable déclaré « n'ouvre aucun établissement » ; il « n'entre plus dans les établissements » et lit les pièces sur la page « Ventes et achats » de l'espace de la société.
- Proposition : « … ou, dans l'espace de la société, pour l'expert-comptable déclaré » ; le panneau d'un établissement ne montre jamais les charges de « Toute la société ».

**C4 · Les totaux de la société**

- C5 de l'étude de la partie 10 (totaux des charges de « Toute la société ») vaut aussi pour les soldes des comptes (M11.43) : `developpement.md` veut que chaque table de totaux soit une table d'établissement, alors que la balance de la société a des écritures sans établissement (charges, banque, TVA, opérations diverses).
- Proposition : la même exception que la partie 10 : une table de totaux de la société (`BelongsToSociete`, établissement facultatif), lue selon la portée.

## 8. Sources lues

Toutes lues ou cherchées le 12/12/2026, sauf mention. Les codes se lisent dans les éditions XML de codes.droit.org (Légifrance refuse la lecture automatique) ; le PCG, dans sa version consolidée publiée par l'Autorité des normes comptables, convertie en texte.

- **[S1] Code de commerce**, édition du 29/11/2026 (codes.droit.org, XML) — lu : L. 123-12 à L. 123-20, L. 123-22, L. 123-25 à L. 123-28, L. 232-21, L. 232-22, L. 232-25, D. 123-200, D. 123-205-1, R. 123-111-1, R. 123-172 à R. 123-179.
- **[S2] Livre des procédures fiscales**, édition du 01/10/2026 (codes.droit.org, XML) — lu : L. 13 (IV), L. 47 A, L. 47 AA, L. 102 B (qui dit encore six ans), L. 169, A. 47 A-1.
- **[S3] Loi n° 2026-534 du 25/06/2026**, art. 36 (Journal officiel du 26/06/2026) — lue le 12/12/2026 en entier, dans la copie texte du Journal officiel téléchargée le 10/12/2026 pour les règles de la caisse : au I de L. 102 B du LPF, « doivent être conservés pendant un délai de six » devient « sont conservés pendant un délai de dix » ; « Le présent article s'applique aux documents et aux pièces dont le délai de conservation expire après le 1er janvier 2027 » (II).
- **[S4] Code général des impôts**, édition du 21/11/2026 (codes.droit.org, XML) — lu : 50-0, 53 A, 54, 286 (I, 3° et 3° bis), 302 septies A bis, 1649 quater B quater, 1729 D, 1734.
- **[S5] Plan comptable général**, règlement ANC n° 2014-03, version consolidée au 1er janvier 2026 (anc.gouv.fr, PDF converti en texte) — lu : 811-1 à 811-12, 812-1, 1011-1 à 1011-5, 1021-1 à 1021-3, 1031-1 à 1031-4, 1032-1, 1032-2, cadre comptable (1111-1) et plan de comptes (1121-1) des classes 1 à 7 cités. Les intitulés de `657`, `757`, `658` et `758` y sont ceux du règlement n° 2022-06.
- **[S6] Règlement ANC n° 2022-06** (modernisation des états financiers) — lu en résumé : applicable aux exercices ouverts depuis le 01/01/2025 ; résultat exceptionnel redéfini ; transferts de charges supprimés. Son effet se lit dans [S5].
- **[S7] BOFiP, BOI-CF-IOR-60-40-20-20170607** (format du fichier des écritures comptables), version en vigueur depuis le 07/06/2017 — lu par extraits, la lecture automatique de la page étant résumée : § 20, 40, 50, 60, 63, 65, 70, 100, 110, 160, 170, 180, 240, 250, 380, 400, 410 et 420.
- **[S8] Liasse fiscale : formulaires et modes de dépôt** — lus en résumé (recherches) : 2033-A à 2033-G au régime simplifié, 2050 à 2059 au réel normal ; EFI dans l'espace professionnel au régime simplifié, EDI-TDFC par un partenaire au réel normal ; sources non officielles et fiche d'impots.gouv.fr « Régime simplifié d'imposition · déclarer le résultat » vue seulement dans les résultats.
- **[S9] Refus et textes non lus** : Légifrance — lecture automatique refusée ; délai d'approbation des comptes (C. com., L. 223-26 et L. 225-100) — non lu ; délai de dépôt de la déclaration de résultat (CGI, art. 223 et 175) — non lu ; fiche F23266 de service-public.fr — non relue (D12 repose sur L. 123-28 et D. 123-205-1, relus) ; règlements de l'ANC de 2026 pas encore homologués — non lus, le lot relit le PCG consolidé à sa date.

## 9. Pour les pages légales du site public

À copier dans `cahier/9-site-public/pages-legales.md`, sous un titre « Partie 11 · Tableaux de bord, graphiques, téléchargements par période, comptabilité de la société ». Mêmes conventions que les parties 2 à 10 : **Page**, **Phrase**, **Source**, **Vient de** ; crochets pour ce que l'éditeur remplit ; « Conditionnel » pour ce qui dépend d'une option.

### 9.1 Mentions légales

Rien de propre à la partie.

### 9.2 Politique de confidentialité

**PC11.1 · Vos préférences du tableau de bord**
- Page : politique de confidentialité, partie « Ce que nous gardons ».
- Phrase : « PILIQI garde, pour chaque compte, les graphiques qu'il affiche, leur ordre, leur type et ses filtres, pour les lui remontrer. Ces préférences ne servent à rien d'autre et ne se montrent à personne d'autre. »
- Source : RGPD, art. 5 (1, b et c) et 13.
- Vient de : `tableau-de-bord.md` ; `preferences_tableau_de_bord`.

**PC11.2 · Vos téléchargements**
- Page : politique de confidentialité, partie « Ce que nous gardons ».
- Phrase : « Quand vous téléchargez vos documents d'une période, PILIQI prépare le fichier en arrière-plan, avec les seuls documents que vous pouvez voir, et vous donne un lien valable sept jours ; chaque téléchargement s'inscrit au journal d'audit de votre société. »
- Source : RGPD, art. 5 (1, e) et 32.
- Vient de : `emails-audit-fichiers.md`, `caisse-et-clotures.md`.

**PC11.3 · La comptabilité de votre société**
- Page : politique de confidentialité, partie « Ce que nous gardons ».
- Phrase : « Les écritures de votre comptabilité nomment vos clients et vos fournisseurs. PILIQI les garde dix ans après la clôture de chaque exercice, comme la loi oblige votre société à garder ses documents comptables, et ne les montre qu'aux personnes de votre société qui tiennent ou lisent la comptabilité, et à votre expert-comptable déclaré ; votre cabinet lié n'en voit que ce que vous lui ouvrez. »
- Source : Code de commerce, L. 123-22 [S1] ; LPF, L. 102 B et loi n° 2026-534, art. 36 [S2] [S3] ; RGPD, art. 5 (1, e).
- Vient de : D9 ; Q11.2.

**PC11.4 · Les remboursements notés**
- Page : politique de confidentialité, partie « Ce que nous gardons ».
- Phrase : « Quand un établissement rembourse un client, PILIQI garde la date, le montant, le mode, la référence de l'opération (numéro du virement, du chèque ou de l'opération) et l'avoir qui le justifie ; il ne garde aucune donnée de carte ni aucun numéro de compte du client, et ne fait lui-même aucun paiement. »
- Source : RGPD, art. 5 (1, c).
- Vient de : D3 ; décision de l'éditeur du 12/12/2026 ; `paiements-et-avoirs.md`.

### 9.3 Conditions générales d'utilisation

**CG11.1 · La comptabilité tenue dans PILIQI**
- Page : conditions générales d'utilisation, partie « Comptabilité ».
- Phrase : « PILIQI enregistre les écritures de votre société depuis vos documents, les numérote, les valide et fige chaque mois au plus tard à la fin du mois qui le suit, puis vous aide à clôturer l'exercice et produit votre fichier des écritures comptables. Votre société reste tenue de sa comptabilité, de ses comptes annuels et de leur dépôt : PILIQI ne dépose rien au greffe ni à l'administration. »
- Source : Code de commerce, L. 123-12 et L. 232-21 à L. 232-25 [S1] ; PCG, art. 1031-3 et 1031-4 [S5].
- Vient de : D1, D4, D6.

**CG11.2 · La liasse fiscale**
- Page : conditions générales d'utilisation, partie « Comptabilité ».
- Phrase : « [Conditionnel Q11.4, option a] PILIQI prépare les tableaux de votre liasse fiscale depuis votre balance ; certaines cases restent à remplir par vous ou votre expert-comptable. PILIQI ne transmet pas la liasse : vous la déposez dans votre espace professionnel, ou votre expert-comptable par son partenaire. »
- Source : CGI, art. 53 A et 1649 quater B quater [S4].
- Vient de : D7 ; Q11.4.

**CG11.3 · Les remboursements**
- Page : conditions générales d'utilisation, partie « Ventes et avoirs ».
- Phrase : « PILIQI n'effectue aucun remboursement : quand vous rendez de l'argent à un client, par carte, virement, chèque ou espèces, vous le faites vous-même et PILIQI le note, pour votre caisse et votre comptabilité. »
- Source : décision de l'éditeur du 12/12/2026.
- Vient de : D3 ; cahier/4 · R89.

**CG11.4 · Les graphiques et les estimations**
- Page : conditions générales d'utilisation, partie « Tableau de bord ».
- Phrase : « Les chiffres et les graphiques du tableau de bord résument vos documents enregistrés ; la TVA qu'ils montrent est une estimation, et seule votre déclaration engage votre société. »
- Source : `tableau-de-bord.md` (« toujours dite « estimation » »).
- Vient de : `tableau-de-bord.md`.

**CG11.5 · Le micro-entrepreneur**
- Page : conditions générales d'utilisation, partie « Comptabilité ».
- Phrase : « Pour un micro-entrepreneur, PILIQI produit le livre des recettes et, quand la loi le demande, le registre des achats, depuis ses ventes, ses achats et ses charges enregistrés ; il ne prépare ni comptes annuels ni liasse, que la loi ne lui demande pas. »
- Source : Code de commerce, L. 123-28 et D. 123-205-1 [S1] ; CGI, art. 50-0 [S4].
- Vient de : D10 ; cahier/4 · D12.

### 9.4 Cookies et traceurs

Rien de propre à la partie : les préférences des graphiques se gardent en base, jamais dans un témoin, et les fichiers se téléchargent dans la session de PILIQI.

## 10. Pour les pages de présentation du site public

Chaque phrase est prête pour la page. Elle ne dit que ce que les règles tiennent, et chacune porte sa règle d'origine. Les phrases conditionnelles ne s'écrivent que si l'éditeur retient l'option dite.

**Votre tableau de bord**

- « En ouvrant PILIQI, chacun voit ce qu'il a à faire, avec le bouton pour le faire, et ce que son équipe doit faire. »
  - Règle : `tableau-de-bord.md`.
- « Les ventes du jour, l'encaissé par mode et l'état des caisses, dès l'ouverture. »
  - Règle : `tableau-de-bord.md`.
- « Dix-neuf graphiques à choisir, filtrer et comparer d'un clic, sans attendre. »
  - Règle : `tableau-de-bord.md` (dix-neuf graphiques ; une seule lecture à l'ouverture, décision de l'éditeur du 09/12/2026) ; `developpement.md`, « Vitesse ».
- « Le propriétaire choisit qui voit les graphiques : jamais un vendeur. »
  - Règle : `comptes-et-equipe.md`.

**Vos documents**

- « Tous les documents d'une période, ventes, avoirs, achats, clôtures et charges avec leurs pièces, en un fichier, prêt pour votre comptable ou un contrôle. »
  - Règle : `emails-audit-fichiers.md`.
- « Micro-entrepreneur : votre livre des recettes et votre registre des achats se font tout seuls. »
  - Règle : `emails-audit-fichiers.md` ; D10.

**Votre comptabilité**

- « Chaque vente, chaque achat, chaque charge devient une écriture, numérotée et validée : votre comptabilité se tient pendant que vous travaillez. »
  - Règle : `comptabilite.md` ; D1, D2.
- « Grand livre, balance, lettrage, immobilisations et clôture guidée, pour vous ou pour votre expert-comptable. »
  - Règle : `comptabilite.md` ; [Conditionnel Q11.2, option a ou b].
- « Votre fichier des écritures comptables, contrôlé avant d'être remis, prêt pour l'administration. »
  - Règle : `comptabilite.md` ; D4.
- « Avec votre cabinet, ou sans lui : vous choisissez, exercice par exercice, qui tient votre comptabilité. »
  - Règle : `comptabilite.md`.
- [Conditionnel Q11.4, option a] « Vos comptes annuels et les tableaux de votre liasse fiscale, préparés depuis votre balance. »
  - Règle : D6, D7.
- « Un remboursement à un client se note avec son mode : votre comptable le retrouve en banque. »
  - Règle : décision de l'éditeur du 12/12/2026 ; D3.
