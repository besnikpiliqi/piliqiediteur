# W31 — Même travail pour le cabinet lié et l'expert-comptable déclaré

État de départ : `regles-w30-fusion`. Chaque ligne citée l'est avec son numéro sur cet état. Les changements sont appliqués à une copie, `w31/regles-copie/`, et leur liste complète est dans `w31/modifs.diff` et dans `releve.tsv`.

L'idée en une phrase : la société a une seule comptabilité, un seul jeu d'échanges, une seule CA3 par période et une seule liste d'échéances, dans ses propres tables. Le cabinet lié et l'expert-comptable déclaré y travaillent de la même façon, sur les mêmes écrans. Ce qui change, c'est seulement le compte qui écrit : un compte du cabinet ou un compte de l'expert-comptable déclaré.

Exemple suivi dans tout le document :
- La SARL Fleurs du Port (SIREN 123 456 789) déclare le 01/02/2027 son expert-comptable, Mme Durand.
- Le 10/09/2027, le cabinet de Mme Durand, Cabinet A, s'inscrit dans PILIQI et il est vérifié.
- Le 01/07/2028, la société quitte Cabinet A et déclare M. Martin, qui n'est pas dans PILIQI.

## (a) Le rattachement, pas à pas, sans aucune copie

1. Le 01/02/2027, le propriétaire déclare Mme Durand. PILIQI écrit une ligne dans `liens_cabinet`, avec l'état « déclaré » et sans `cabinet_id`. Le compte de Mme Durand est un compte de la société.
2. De février à septembre 2027, Mme Durand travaille dans la société :
   - elle saisit 312 écritures ;
   - elle prépare 2 CA3 ;
   - elle ouvre 9 échanges (fils, demandes, questions).

   Chaque ligne est dans une table de la société. Elle porte le lien (societe_id, lien_id) et son auteur, `auteur_id`, qui est le compte de Mme Durand.
3. Le 10/09/2027, Cabinet A est vérifié. La même ligne de `liens_cabinet` passe à l'état « actif » et reçoit `cabinet_id` = Cabinet A. Les comptes de Mme Durand sont retirés, mais leur historique reste.
4. Le cabinet lit tout par cette ligne, qui est la même : les 312 écritures, les 2 CA3 et les 9 échanges.
   - Rien ne se copie, rien ne se ferme, aucune écriture ne bouge.
   - Chaque ligne garde son auteur, nommé « Mme Durand, expert-comptable déclaré par la société ».
5. Ce que Mme Durand avait laissé ouvert reste ouvert. Une demande sans réponse passe au chef de mission du dossier, ou au signataire s'il n'y a pas de chef de mission (echanges-cabinet-client.md l. 20).
6. L'exercice 2027 garde sa tenue (cabinets.md l. 93).
7. Le rattachement s'inscrit au journal d'audit des deux sociétés.

Ce qui disparaît : la copie de tout le travail dans le dossier (ancienne l. 92 de cabinets.md), l'archive « Copie du JJ/MM/AAAA » (l. 93), les quatre tables d'échanges de la déclaration et leurs déclencheurs.

## (b) La table commune des échanges

- **Niveau** : Lien. Ce sont des tables de la société cliente : `fils_messages`, `messages`, `demandes_documents`, `questions_dossier`, `pieces_jointes_cabinet`, `lectures_fils`, et, comme déjà, `suivis_pieces_cabinet`, `questions_pieces`, `pieces_deposees` et `variables_paie`.
- **Clés** :
  - Chaque ligne vise son lien ou sa déclaration par (societe_id, lien_id) → liens_cabinet (societe_id, id).
  - Écrite par un compte du cabinet, elle vise aussi (societe_id, lien_id, cabinet_id) → liens_cabinet (societe_id, id, cabinet_id), et son auteur par (cabinet_id, auteur_cabinet_id) → users (societe_id, id).
  - Écrite par un compte de la société, l'expert-comptable déclaré compris, son auteur est visé par (societe_id, auteur_id) → users (societe_id, id).
  - Une contrainte nommée exige exactement un auteur, hors un message de PILIQI, marqué comme tel, sans auteur (fin du lien, avis d'un accusé de la DGFiP). `cabinet_id` est rempli si et seulement si l'auteur est du cabinet.
  - Un message vise son fil par (societe_id, fil_id, lien_id). Un dépôt vise sa demande par (societe_id, lien_id, demande_id) → demandes_documents (societe_id, lien_id, id) : il porte le lien de sa demande, et l'ancien cabinet ne lit par son lien que les dépôts de ce lien.
  - C'est la forme déjà écrite à tables-de-la-base.md l. 50 pour une ligne de la société cliente.
- **Lien ou déclaration** : c'est la même ligne de `liens_cabinet`. Un échange né sous la déclaration garde son `lien_id` après le rattachement, sans aucune écriture.
- **Qui lit, pendant le lien ou la déclaration** :
  - la société : son propriétaire et l'administrateur de tous les établissements, sur sa page « Échanges », et les comptes qui lisent la paie pour un échange « Paie » ;
  - le comptable actif : il lit tous les échanges de la société, ceux de ses prédécesseurs compris, sur la même page ; dans le cabinet, seuls les membres de l'équipe du dossier les lisent.
- **Qui lit, après la fin** :
  - La société lit tout, toujours, et le comptable suivant aussi.
  - L'équipe d'un dossier au lien terminé lit encore, en lecture seule, les échanges de son lien, quel qu'en soit l'auteur, jusqu'à leur terme de dix ans ou jusqu'à l'effacement de la société, comme toute donnée de la société. Cela comprend ceux nés sous la déclaration avant le rattachement, qui ont le même `lien_id`. Elle lit par (societe_id, lien_id), le lien étant à ce cabinet, et jamais ceux d'un autre lien ni d'une autre déclaration (isolation-cabinets.md l. 31).
  - Le filtre ne se fait pas sur `cabinet_id` : cette colonne n'est remplie que quand l'auteur est du cabinet, et elle cacherait les réponses de la société.
  - L'expert-comptable déclaré retiré ne lit plus rien : ses comptes sont des comptes de la société, et ils sont retirés.
- **Copie de fin de lien** : elle n'est plus utile, donc elle est retirée. Les échanges restent à la société, sur sa page.
  - La seule chose qui se fait à la fin : les fils, les demandes et les questions encore ouverts passent « Close, lien terminé » et restent lisibles.
  - Ce qui disparaît aussi :
    - le PDF de la copie figée et son geste « Effacer maintenant » qui l'attendait ;
    - les natures « échanges » de `documents_remis` ;
    - la ligne d'envoi gardée d'une pièce jointe chez le cabinet : toute pièce jointe est désormais rangée et comptée chez la société.
- **Isolation** :
  - Un compte du cabinet n'écrit et ne lit que par un lien actif et sur les dossiers qu'il voit, ou en lecture seule sur les lignes des tables des échanges de son lien terminé. La politique de lecture le dit (tables-de-la-base-suite.md, ligne ajoutée « Tables communes ») : pour les seules tables des échanges (fils, messages, demandes de documents, questions, dépôts qui y répondent, pièces jointes, lectures des fils), PILIQI donne aussi à la base les liens terminés du cabinet, qui n'y lit que les lignes de ces liens ; tables-de-la-base.md l. 125 le dit aussi : « ses liens actifs et leurs sociétés clientes et, pour les seules tables des échanges, ses liens terminés ». La comptabilité, le suivi des pièces et toute autre table restent fermés à un lien terminé.
  - `app:verifier-isolation` contrôle chaque table qui porte deux sociétés.
  - Rien ne passe d'une société à une autre.

## (c) Liste fermée des différences admises

1. La télétransmission de la CA3 par le cabinet lié, au titre du mandat d'un signataire vérifié : PILIQI ne télétransmet que pour un professionnel inscrit et vérifié, qui porte le mandat (BOI-DJC-EXPC-20-40-20, déjà cité aux règles).
2. Les outils internes du cabinet, que la société ne voit pas, hors ce qu'il lui remet et la lettre de mission qu'elle signe. Chacun sert à l'organisation du cabinet, pas à la comptabilité de la société :
   - l'équipe et les rôles du dossier : ils disent qui, dans le cabinet, fait quoi, alors que l'expert-comptable déclaré n'a que ses personnes ;
   - le temps passé : c'est la mesure du travail du cabinet, qui sert à ses honoraires ;
   - les honoraires : avec la lettre de mission, c'est le contrat du cabinet avec son client, que le client signe et garde (décret n° 2012-432, art. 151) ;
   - la vigilance : c'est l'obligation propre du cabinet contre le blanchiment, sur ses clients ;
   - les méthodes (modèles d'écritures, règles d'affectation) : ce sont les habitudes de travail du cabinet, qui ne proposent qu'à ses membres et n'écrivent que des écritures de la société ;
   - la révision et les visas, avec l'attestation et la plaquette qu'il signe : c'est le dossier de travail qui prouve les diligences du cabinet (NP 2300, A9) ; seul un inscrit vérifié signe l'attestation (ordonnance n° 45-2138, art. 3, I, et 20) ; remises, l'attestation et la plaquette s'écrivent dans la société et lui restent ;
   - l'échéancier de ses dossiers : il réunit les échéances de tous ses clients, chacune lue dans sa société ;
   - l'accueil du cabinet : c'est la page où il retrouve tous ses dossiers.

Suites de la loi, qui ne sont pas des choix :
- Seul un expert-comptable inscrit signe une attestation ou un visa (ordonnance n° 45-2138, art. 3, I, et 20, déjà cités aux règles).
- La lettre de mission est signée par le client (décret n° 2012-432, art. 151).

Ce qui n'est plus une différence :
- la « Tenue par mon cabinet » : elle devient « Tenue par mon expert-comptable », ouverte aux deux ;
- la vue miroir « Mon cabinet » et « Le dossier vu par le cabinet » ;
- les avis des échanges, avec leur plafond à part ;
- « Recettes et dépenses » : il n'était pas dans la liste de l'éditeur, il devient commun ;
- l'ouverture des missions selon la lettre de mission : elle suit le partage, comme pour le déclaré.

En attente de Q2 : la double authentification, obligatoire pour un compte d'un cabinet et proposée à l'expert-comptable déclaré ; la copie garde le texte de l'éditeur tant qu'il n'a pas répondu.

Règles qui faisaient dépendre une vue de la société de la présence ou du type de son comptable, et qui sont retirées ou changées :
- « Mon cabinet » et « Mon expert-comptable » sont réunis en une seule page « Mon expert-comptable » (comptes-et-equipe.md l. 67, ecrans.md l. 105) ;
- le groupe « Le dossier vu par le cabinet » (ecrans.md l. 105) ;
- la lecture du temps passé dans « Mon cabinet » (vitesse-et-tables-de-totaux.md l. 39, equipe-du-cabinet.md l. 45) ;
- l'équipe du dossier montrée au client (isolation-cabinets.md l. 51) ;
- la révision lue par le client (isolation-cabinets.md l. 52, methodes-du-cabinet.md l. 55) ;
- les échéances « remises par le cabinet » au lieu des échéances de la société (comptabilite-cloture-banque-et-tresorerie.md l. 51) ;
- la page « TVA » qui change selon qu'il y a un cabinet lié ou non (declaration-de-tva.md l. 24, consigne de l'éditeur : « la société voit pareil avec ou sans ») ;
- les écritures « que lit l'export hors de PILIQI » en « Tenue par mon cabinet » (comptabilite.md l. 38) ;
- le plan de comptes du dossier (comptabilite.md l. 39).

## (d) Tables retirées ou fondues, et nouveau compte

Compte de départ : 330 lignes dans `plan-parties/donnees/tables-par-partie.tsv`, dont 39 déjà retirées (partie « retirée »). Il reste donc **291 tables**.

Retirées ou fondues (11) :

| Table | Devient | Raison |
|---|---|---|
| `fils_declaration` | fondue dans `fils_messages` | même échange, une seule table pour les deux comptables |
| `messages_declaration` | fondue dans `messages` | idem |
| `demandes_declaration` | fondue dans `demandes_documents` | idem |
| `questions_dossier_declaration` | fondue dans `questions_dossier` | idem |
| `comptes_bancaires_dossier` | retirée, `comptes_bancaires_societe` suffit | une seule banque |
| `operations_bancaires_dossier` | retirée, `operations_bancaires` suffit | une seule banque |
| `soldes_comptes_dossier_jour` | retirée, `soldes_comptes_jour` suffit | un seul solde |
| `propositions_ecriture` | retirée | les écritures générées sont le livre-journal ; une vente ne compte pas deux fois |
| `parametres_fiscaux_dossier` | retirée | les réglages fiscaux sont ceux de la société |
| `ca3_societe` | fondue dans `declarations_fiscales` | une seule CA3 par période, sans copie |
| `estimations_is_societe` | fondue dans `estimations_is` | une seule estimation, sans copie |

`pieces_dossier` ne se retire plus : elle reste au cabinet, réduite à ses fichiers propres (justificatifs de ses feuilles de travail, pièces du foyer fiscal, fichiers que son équipe dépose dans ses dossiers), sans la file de pré-comptabilisation ni clé vers la société.

**Nouveau compte : 291 − 11 = 280 tables.** Ce compte ne comprend pas les tables de la société que le relevé D a trouvées absentes du plan (comptes annuels, liasses préparées, bilans d'ouverture, pièces internes, documentation), qui sont à ajouter au plan.

La pièce d'une écriture, d'une immobilisation ou d'un travail d'inventaire perd `piece_dossier_id` et vise une ligne de la société : un document de PILIQI (`factures`, `factures_achat`), une charge (`pieces_de_charge`), une pièce déposée (`pieces_deposees`) ou une pièce interne, dans la table que le relevé D demande d'ajouter.

Passées du niveau Cabinet au niveau Société (22), avec `BelongsToSociete`, sans `dossier_id`, et des clés (societe_id, …) :
- `ecritures`, `lignes_ecriture`, `periodes_comptables` ;
- `journaux` (ex `journaux_dossier`), `comptes` (ex `comptes_dossier`), `tiers` (ex `tiers_dossier`) ;
- `lettrages`, `lignes_lettrage`, `releves_bancaires`, `rapprochements_bancaires` ;
- `exercices` (ex `exercices_dossier`, qui porte la tenue), `clotures_exercice` (ex `clotures_exercice_dossier`) ;
- `fec_generes`, `imports_ecritures`, `travaux_inventaire`, `immobilisations`, `annuites_amortissement` ;
- `declarations_fiscales`, `valeurs_declaration`, `echeances` (ex `echeances_dossier`), `estimations_is` ;
- `formalites`, comme `decisions_associes`, sans `dossier_id` ni `operation_id` : notée avec son récépissé par le propriétaire ou par le comptable qui a le partage « juridique » (`missions-du-cabinet.md` l. 36) ; la société la garde au départ de son comptable, et le suivant la lit.

`lignes_a_lettrer` reste au niveau Société seul.

Passées au niveau Lien de la société cliente : `fils_messages`, `messages`, `demandes_documents`, `questions_dossier`, `pieces_jointes_cabinet`, `lectures_fils`.

Gardées au cabinet, comme outils internes, sans clé vers une table passée à la société :
- révision : `revisions_cycle`, `visas_revision`, `feuilles_travail`, `points_en_suspens`, `controles_revision` (résultat d'un contrôle d'un cycle ; la page « Contrôles » de la société se calcule sur ses soldes, sans table) ;
- méthodes : `cycles_revision`, `modeles_ecriture`, `regles_affectation`, `correspondances_liasse_cabinet` ;
- livrables et actes : `plaquettes`, `attestations`, `lettres_mission`, `transmissions_edi`, `paiements_sous_mandat` (acte du cabinet au titre du mandat de sa lettre de mission) ;
- missions : `operations_juridiques` (préparation d'un acte ; la décision signée est une ligne de `decisions_associes`), `travaux_conseil` (sans « publie » dans `statut` ni `publie_le` : la note remise est une pièce jointe d'un échange), `chronologies_controle`, `foyers_fiscaux` et `membres_foyer` (dossier du cabinet, jamais donnée de la société) ;
- organisation : `dossiers_cabinet`, `equipes_dossier`, `missions_dossier`, `taches_dossier`, `temps_passes`, `totaux_temps_jour`, `honoraires_dossier`, `honoraires_a_facturer`, `vigilances_lcbft`, `beneficiaires_effectifs`, `invitations_cabinet`, `invitations_cabinet_etablissements` ;
- fichiers : `pieces_dossier`, réduite (ci-dessus).

Clés retirées de ces outils :
- vers `exercices_dossier` : `revisions_cycle.exercice_id`, `points_en_suspens.exercice_id` et `reporte_vers_exercice_id`, `plaquettes.exercice_id` ; l'exercice se vise par sa date de clôture, copiée (`isolation-cabinets.md` l. 30) ;
- vers `declarations_fiscales` : `transmissions_edi.declaration_id` ; la CA3 se vise par le lien et son uuid (`isolation-cabinets.md` l. 73 nouvelle) ;
- vers `questions_dossier` : `points_en_suspens.question_id` ; la question se vise par son uuid ;
- vers `pieces_dossier` : `feuilles_travail.piece_dossier_id` et `chronologies_controle.piece_dossier_id` ; une pièce de la société se cite par son uuid.

## (e) Un cabinet lié quitte PILIQI, puis la société déclare le même expert-comptable, et l'inverse

Pour garder la chronologie de l'exemple, ce cas prend une autre société : la SAS Boulangerie du Quai (SIREN 987 654 321), cliente de Cabinet B, où travaille Mme Leroy, expert-comptable.

**Le cabinet part.**
- Le 31/03/2029, Cabinet B résilie son compte PILIQI. Ses liens prennent fin.
- Ce jour-là, l'exercice 2029 de la SAS Boulangerie du Quai, encore ouvert et « Tenue par mon expert-comptable », passe « Tenue dans PILIQI ». Les exercices clos gardent leur tenue.
- Le 02/04/2029, la société déclare Mme Leroy. Son SIREN se déclare, puisque le cabinet n'est plus actif (cabinets.md l. 76).
- Mme Leroy lit aussitôt tout ce que la société a, ce que Cabinet B a fait compris, sans copie : les écritures, les CA3, les échéances, les échanges et le suivi des pièces.
- L'équipe de Cabinet B, tant que son compte résilié reste lisible, lit encore en lecture seule les échanges de son ancien lien. Elle ne lit rien d'autre.

**L'inverse.**
- Une société déclare Mme Leroy. Puis Cabinet B s'inscrit et il est vérifié : c'est le rattachement de la section (a), sur la même ligne de `liens_cabinet`, sans copie.
- Si Cabinet B partait plus tard et que la société redéclarait Mme Leroy, ce serait une nouvelle ligne de `liens_cabinet`, qui lit tout. Il n'y a toujours rien à copier.

## (f) Lignes des règles à changer

Sur `regles-w30-fusion`. Chaque ligne est remplacée à sa place. Les trois ajouts vont à la fin de leur fichier.

Pour chaque ligne, on donne :
- son « avant » exact : la ligne entière quand elle change toute, sinon le morceau qui change, contrôlé mot pour mot par `w31/appliquer.py` ;
- son « après » ;
- la marque du texte nouveau : sans marque pour ce que l'éditeur vient de dire, « (décision de Claude) », ou « (précisée par Claude) » pour un détail que Claude a réglé.

Quand un texte de Claude entre dans une ligne de l'éditeur, sa marque est écrite juste après lui. La copie appliquée est `w31/regles-copie/`, et le différentiel est `w31/modifs.diff`.

Taille de chaque fichier changé, en caractères (avant → après) ; tous restent sous 40 000 :
- `CLAUDE.md` : 24298 → 24320
- `cabinets.md` : 39944 → 39718
- `cabinets-suite.md` : 23581 → 25489
- `echanges-cabinet-client.md` : 10047 → 8966
- `production-comptable-du-cabinet.md` : 21039 → 20021
- `comptabilite.md` : 28652 → 28136
- `comptabilite-cloture-banque-et-tresorerie.md` : 25359 → 25211
- `declaration-de-tva.md` : 25167 → 25443
- `isolation-espace-de-la-societe.md` : 25586 → 25631
- `isolation-et-lectures.md` : 30103 → 29889
- `isolation-cabinets.md` : 34256 → 31244
- `methodes-du-cabinet.md` : 19423 → 19120
- `missions-du-cabinet.md` : 20495 → 20569
- `equipe-du-cabinet.md` : 30862 → 30866
- `cabinet-hors-des-etablissements.md` : 17382 → 17139
- `comptes-et-equipe.md` : 30531 → 30532
- `ecrans.md` : 35662 → 35595
- `abonnements-formules.md` : 37737 → 37629
- `place-des-documents.md` : 25772 → 24397
- `donnees-personnelles.md` : 20752 → 20679
- `demandes-repetees.md` : 21767 → 21421
- `conservation-et-effacements.md` : 14051 → 13561
- `tableau-de-bord.md` : 27403 → 27398
- `prorata-et-credit-de-tva.md` : 12240 → 12250
- `tva-exigible-et-regimes.md` : 23419 → 23390
- `facture-electronique.md` : 36214 → 36211
- `charges-et-tva.md` : 27794 → 27789
- `regime-micro-et-reel.md` : 10883 → 10878
- `guichet-unique-oss.md` : 26561 → 26585
- `inscription-et-verification.md` : 16029 → 16038
- `achats-et-stock.md` : 35568 → 35630
- `nouveau-piliqi.md` : 19034 → 19028
- `lois-a-relire.md` : 39657 → 39669
- `lois-a-relire-suite.md` : 12524 → 12532
- `tables-de-la-base-suite.md` : 16314 → 18399
- `tables-de-la-base.md` : 38816 → 38897
- `vitesse-et-tables-de-totaux.md` : 39907 → 39114
- `outillage.md` : 18851 → 18836
- `connexion-et-securite.md` : 25302 → 25335
- `emails-audit-fichiers.md` : 34095 → 33957

Le détail ôté de `cabinets.md` va en fin de `cabinets-suite.md` (« Même travail », « Tests du même travail »), et celui des tables va en fin de `tables-de-la-base-suite.md` (« Tables communes »).

### `CLAUDE.md`

- l. 42 [sans marque] : « (espace du cabinet, « Mon cabinet », liens) » → « (espace du cabinet, « Mon expert-comptable », liens) »
- l. 55 [sans marque] : « messagerie, demandes de documents, questions du dossier, dépôts et leur retrait, échanges « Paie », avis et relances, échanges de l'expert-comptable déclaré, conservation, copie à la fin du lien » → « tables communes au cabinet lié et à l'expert-comptable déclaré, messagerie, demandes de documents, questions du dossier, dépôts et leur retrait, échanges « Paie », avis et relances, conservation, lecture après la fin »
- l. 56 [sans marque] : « comptabilité d'un dossier, mois figés, propositions de la « Tenue par mon cabinet », FEC d'un dossier, recettes et dépenses d'un BNC, honoraires du cabinet, échéances d'un dossier, livrables de fin d'exercice » → « comptabilité de la société tenue par son comptable, « Tenue par mon expert-comptable », FEC, recettes et dépenses d'un BNC, honoraires du cabinet, échéances de la société, livrables de fin d'exercice »

### `cabinets.md`

- l. 15 [sans marque] : « La double authentification reste offerte » → « Les deux font le même travail, sur les mêmes tables de la société et les mêmes écrans. La double authentification reste offerte »
- l. 16 [sans marque] : ligne entière. Avant : « - N'existent qu'avec un cabinet lié, faute d'espace du cabinet de l'expert-comptable déclaré dans PILIQI : la « Tenue par mon cabinet », quand le client a « Comptabilité », l'équipe et les rôles du dossier, sa production et sa vue miroir (« Mon cabinet »), et la télétransmission de la CA3 au titre du mandat d'un signataire vérifié, quand le client a « TVA en temps réel » et « Charges » ; l'expert-comptable déclaré note, quand le client a « TVA en temps réel », les CA3 qu'il dépose hors de PILIQI (voir « Déclaration de TVA ») (décision de Claude) ; une DSN ne part pas de PILIQI tant que l'éditeur n'en a pas choisi le canal, et celle qui est déposée hors de PILIQI se note (voir « Autres missions du cabinet », « DSN ») ; les échanges avec la société (messages, demandes de documents, questions du dossier) existent avec l'un comme avec l'autre (voir « Échanges entre le comptable et la société ») (échanges : décision de Claude, option recommandée) (décision de Claude, option recommandée). ». Après : « Seules différences : la télétransmission de la CA3 au titre du mandat d'un signataire vérifié, quand le client a « TVA en temps réel » et « Charges », et les outils internes du cabinet (équipe et rôles du dossier, temps passé, honoraires, vigilance, méthodes, révision et visas, avec l'attestation et la plaquette qu'il signe, échéancier de ses dossiers, accueil), que la société ne voit pas, hors ce qu'il lui remet et la lettre de mission qu'elle signe ; tout le reste, « Tenue par mon expert-comptable » et échanges compris, est commun (voir `cabinets-suite.md`, « Même travail ») ; une DSN ne part pas de PILIQI tant que l'éditeur n'en a pas choisi le canal, et celle qui est déposée hors de PILIQI se note (voir « Autres missions du cabinet », « DSN ») (DSN : décision de Claude). »
- l. 52 [sans marque] : « le propriétaire les règle ensuite dans « Mon cabinet » » → « le propriétaire les règle ensuite dans « Mon expert-comptable » »
- l. 59 [sans marque] : « voit « Mon cabinet » en lecture » → « voit « Mon expert-comptable » en lecture »
- l. 67 [(décision de Claude)] : « par un message de PILIQI dans le fil de son dossier » → « par un message de PILIQI dans ses échanges avec son comptable »
- l. 69 [(décision de Claude)] : « le cabinet quitté perd tout accès aussitôt et garde ses propres travaux ; la société garde ses pièces, sa comptabilité tenue dans PILIQI, les livrables remis et les CA3 déposées pour elle » → « le comptable quitté perd tout accès aussitôt, un cabinet lisant encore les échanges de son lien, et garde ses outils internes ; la société garde tout ce qu'il a fait chez elle, sans copie »
- l. 70 [(décision de Claude)] : « le propriétaire du cabinet quitté reçoit » → « le propriétaire du cabinet quitté, ou chaque personne de l'expert-comptable déclaré, reçoit »
- l. 74 [(décision de Claude)] : « en redonnant son mot de passe » → « avec le code de sa double authentification »
- l. 76 [(précisée par Claude)] : « Le SIREN d'un cabinet déjà vérifié dans PILIQI ne se déclare pas : la société le désigne. » → « Le SIREN d'un cabinet vérifié et actif dans PILIQI ne se déclare pas : la société le désigne ; celui d'un cabinet parti se déclare (précisée par Claude). »
- l. 80 [(décision de Claude)] : « réglages fiscaux signalés, entrées de la comptabilité qu'il tient » → « réglages fiscaux signalés, échéances passées sans dépôt, entrées de la comptabilité qu'il tient »
- l. 83 [sans marque] : « comme le cabinet lié a l'échéancier et les contrôles du dossier » → « les mêmes que lit le cabinet lié »
- l. 88 [(décision de Claude)] : « quand le propriétaire retire sa dernière personne non retirée. » → « quand le propriétaire retire sa dernière personne non retirée, ou que celle-ci la quitte d'elle-même, comme un cabinet met fin à son lien (décision de Claude). »
- l. 92 [sans marque] : ligne entière. Avant : « - À ce rattachement, le dossier du client dans le cabinet reçoit une copie de tout le travail que l'expert-comptable déclaré a fait dans l'espace de la société, ce que les fonctions de la société y ont fait naître : la comptabilité générale de chaque exercice (écritures, lettrages, immobilisations, clôtures, comptes annuels, FEC), les charges et les déclarations de TVA. Le cabinet reprend ainsi le dossier complet de son client ; la copie s'inscrit au journal d'audit des deux sociétés, et la tenue de l'exercice en cours reste au choix du propriétaire (`comptabilite.md`). ». Après : « À ce rattachement, rien ne se copie : la ligne de la déclaration devient celle du lien, et le cabinet lit et poursuit, sur les mêmes tables de la société, tout ce que l'expert-comptable déclaré a fait (comptabilité de chaque exercice, charges, CA3, échéances, estimations, échanges, suivi des pièces), chaque ligne gardant son auteur ; le rattachement s'inscrit au journal d'audit des deux sociétés. »
- l. 93 [(précisée par Claude)] : ligne entière. Avant : « - La copie d'un exercice « Tenue dans PILIQI » est une archive en lecture seule du dossier, datée « Copie du JJ/MM/AAAA : la comptabilité de la société fait foi », où ne s'ajoute aucune écriture ; un exercice que le propriétaire confie ensuite en « Tenue par mon cabinet » part des à-nouveaux du dernier exercice clos (décision de Claude, option recommandée). ». Après : « Chaque exercice garde sa tenue, et ce que l'expert-comptable déclaré a laissé ouvert (brouillards, demandes, questions, fils) reste ouvert pour le cabinet (précisée par Claude). »

### `cabinets-suite.md`

- l. 38 [(décision de Claude)] : retirer «  ; la déclaration d'un expert-comptable hors de PILIQI n'est pas un lien et continue en lecture dans une société résiliée »
- l. 43 [(décision de Claude)] : «  ; la société reçoit la copie de ses échanges (voir « Échanges entre le comptable et la société ») » → «  ; la société garde ses échanges, que le cabinet lit encore (voir « Échanges entre le comptable et la société ») »
- l. 52 [(décision de Claude)] : « Vous gardez vos pièces, la comptabilité de votre société, les livrables et FEC déjà remis et les CA3 déposées pour vous » → « Vous gardez tout ce qu'il a fait pour vous dans PILIQI »
- l. 53 [(décision de Claude)] : « « Effacer maintenant » ne s'ouvre qu'une fois toutes les copies de fin de lien remises (voir « Données personnelles », « Départ »), et » → « « Effacer maintenant » suit « Données personnelles », « Départ », et »
- l. 65 [(décision de Claude)] : « - le dossier : rattachement d'une déclaration quand » → « - le dossier : rattachement d'une déclaration sans aucune copie (ci-dessous, « Tests du même travail ») (décision de Claude) ; rattachement quand »
- l. 66 [(décision de Claude)] : « fin du lien et écriture de production du dossier » → « fin du lien et écriture du cabinet dans la comptabilité de la société » ; puis « la remise d'un livrable ou d'un FEC ou une CA3 déposée par le cabinet pour son client » → « la remise d'un livrable ou une CA3 déposée par le cabinet pour son client » ; puis marque (décision de Claude) écrite après le texte nouveau
- l. 69 [sans marque] : ajout en fin de fichier : « - Même travail : la comptabilité, les CA3, les échéances, les estimations de l'impôt sur les sociétés, les échanges, le suivi des pièces et les dépôts sont des lignes de la société, communes au cabinet lié et à l'expert-comptable déclaré, chacune avec son auteur (voir `cabinets.md`, « Chaque action ») ; le comptable actif les lit toutes, celles de ses prédécesseurs comprises, jamais un outil interne d'un autre cabinet ; au rattachement, à la fin et au changement de comptable, rien ne se copie, aucune écriture ne bouge, et seuls se ferment les fils, les demandes et les questions ouverts d'un comptable parti (« Close, lien terminé ») ; la société voit les mêmes pages, avec les mêmes données, avec un cabinet lié, un expert-comptable déclaré ou sans comptable. »
- l. 70 [(décision de Claude)] : ajout en fin de fichier : « - Tests du même travail (décision de Claude) : chaque table commune écrite par un compte de la société, par l'expert-comptable déclaré et par un compte du cabinet, la base exigeant un seul auteur ; le rattachement sans copie, chaque exercice, CA3, échéance, échange et suivi de pièce de la déclaration lu et poursuivi par le cabinet, sa tenue gardée ; après la fin d'un lien, l'ancien cabinet qui lit, en lecture seule, les seuls échanges de son lien, quel qu'en soit l'auteur, ceux de la déclaration rattachée compris, refusé sur ceux d'un autre lien ou d'une autre déclaration et sur toute autre table ; un message de PILIQI sans auteur, et l'expert-comptable déclaré retiré qui ne lit plus rien ; le comptable suivant qui lit tout, prédécesseurs compris ; un exercice « Tenue par mon expert-comptable » qui passe « Tenue dans PILIQI » à la fin du lien, aucune écriture déplacée ; « Échanges », « Mon expert-comptable » et chaque page de la comptabilité et de la TVA, en navigateur (`tests/Browser`), les mêmes avec un cabinet lié, un expert-comptable déclaré et sans comptable ; la concurrence (groupe `concurrence`) : rattachement et écriture du déclaré, fin du lien et message, fin du lien et validation d'une écriture du cabinet, sans interblocage. »

### `echanges-cabinet-client.md`

- l. 16 [sans marque] : ligne entière. Avant : « - Messagerie : un fil par sujet, rattaché au dossier ; un compte du cabinet ne lit que les fils des dossiers qu'il voit ; du côté de la société, les fils se lisent selon les droits sur « Mon cabinet » (voir « Comptes et équipe »). ». Après : « Messagerie : un fil par sujet ; les échanges sont des lignes de la société, les mêmes pour le cabinet lié et l'expert-comptable déclaré, chacune visant le lien ou la déclaration de son temps ; un compte du cabinet ne les lit que dans les dossiers qu'il voit ; la société les lit sur sa page « Échanges », par les comptes que désigne « Comptes et équipe ». »
- l. 17 [(décision de Claude)] : « ou, à la fin du lien, « Close, lien terminé » » → « ou, à la fin du lien ou de la déclaration, « Close, lien terminé » »
- l. 18 [sans marque] : «  ; pour l'expert-comptable déclaré, l'avis et la relance sont des avis de PILIQI aux autres comptes de la société, dans les plafonds de la société, jamais un e-mail signé de lui » → «  ; pour l'un et l'autre comptable, ce sont des avis de PILIQI, jamais un e-mail signé de lui »
- l. 19 [sans marque] : « Du côté du cabinet, tout membre de l'équipe du dossier écrit » → « L'expert-comptable déclaré et, du côté du cabinet, tout membre de l'équipe du dossier écrit »
- l. 20 [(précisée par Claude)] : « Les demandes ouvertes d'un membre retiré de l'équipe restent ouvertes » → « Les demandes ouvertes d'un membre retiré de l'équipe, ou d'un compte de l'expert-comptable déclaré retiré au rattachement, restent ouvertes »
- l. 21 [sans marque] : « parmi ceux qui ouvrent « Mon cabinet » ou « Mon expert-comptable » » → « parmi ceux qui ouvrent « Échanges » »
- l. 22 [sans marque] : « L'expert-comptable déclaré lit et écrit » → « Le comptable, cabinet lié ou expert-comptable déclaré, lit et écrit »
- l. 23 [sans marque] : ligne entière. Avant : « - L'expert-comptable déclaré a les mêmes échanges que le cabinet lié (fils de messages, demandes de documents, questions du dossier, dépôts à l'endroit d'une demande), qu'il fait depuis une page « Échanges » de l'espace de la société, gardés dans des tables de sa déclaration, données de la société ; la société lui répond sur « Mon expert-comptable », fait comme « Mon cabinet » et ouvert aux mêmes comptes (voir « Comptes et équipe ») ; au rattachement de la déclaration, ses échanges se copient dans le dossier du cabinet avec son travail, et la société garde les siens (décision de Claude, option recommandée). ». Après : « L'expert-comptable déclaré a les mêmes échanges que le cabinet lié, dans les mêmes tables de la société et sur la même page « Échanges », que la société lit de même (voir « Comptes et équipe ») ; au rattachement de la déclaration, rien ne se copie ni ne se ferme : le cabinet poursuit chaque échange. »
- l. 24 [(précisée par Claude)] : ligne entière. Avant : « - Au rattachement, chaque fil, demande et question du dossier ouverts de la déclaration se ferment du côté de la société, marqués « Repris par [cabinet] le JJ/MM/AAAA », et continuent seulement dans leur copie du dossier, à laquelle la société répond dans « Mon cabinet » ; les copies portent le nom et la qualité de leurs auteurs, écrits, sans clé vers les comptes retirés (décision de Claude, option recommandée). ». Après : « Chaque échange garde son auteur, nommé comme le dit « Cabinets d'expertise comptable », « Chaque action » ; un compte retiré de l'expert-comptable déclaré reste nommé sur ce qu'il a écrit (précisée par Claude). »
- l. 27 [(décision de Claude)] : « chacun garde ses lignes : le cabinet sa production (fils, messages, demandes, questions du dossier, ses pièces jointes), lue par l'équipe du dossier en lecture seule après la fin du lien, la société les tables de son lien ou de sa déclaration (questions sur ses pièces et leurs réponses, dépôts) ; un membre retiré ne lit plus rien, son nom restant sur ce qu'il a écrit, suivi de « ne fait plus partie de l'équipe du dossier » ; au retrait de la déclaration, le propriétaire de la société lit encore ses échanges, en lecture ; un nouveau cabinet ne lit jamais les échanges du précédent, et la société lui dépose ce qu'elle veut » → « tous sont des lignes de la société, qui les lit avec ou sans comptable ; le comptable actif les lit tous, ceux de ses prédécesseurs compris ; après la fin, l'équipe d'un dossier au lien terminé lit encore, en lecture seule, les seuls échanges de ce lien, jusqu'à leur terme, et l'expert-comptable déclaré, ses comptes retirés, plus rien ; un membre retiré ne lit plus rien, son nom restant sur ce qu'il a écrit, suivi de « ne fait plus partie de l'équipe du dossier » »
- l. 29 [sans marque] : ligne entière. Avant : « - À la fin du lien, une tâche de PILIQI, lancée dans la transaction de la fin, remet à la société une copie figée de ses échanges, un PDF « Échanges avec [dénomination du cabinet] du JJ/MM/AAAA au JJ/MM/AAAA » (fils et messages, demandes et questions du dossier avec leurs réponses et leurs dates, liste des dépôts, pièces que le cabinet lui avait jointes et celles que ses propres comptes y avaient jointes, toutes copiées), rangée comme un livrable remis et gardée dix ans ; les échanges « Paie » vont dans une copie à part, lue par les seuls comptes de la société qui lisent la paie ; la confirmation de la fin le dit (pièces jointes par ses comptes : décision de Claude, option recommandée, QW30-6 ; le reste : décision de Claude, option recommandée). ». Après : « À la fin du lien ou de la déclaration, rien ne se copie : la société garde tous ses échanges sur sa page « Échanges », où le comptable suivant les lit ; la confirmation de la fin le dit. »

### `production-comptable-du-cabinet.md`

- l. 15 [sans marque] : « Comptabilité d'un dossier du cabinet (suite » → « Comptabilité d'un client du cabinet (suite »
- l. 16 [sans marque] : ligne entière. Avant : « - Le cabinet tient dans le dossier la comptabilité d'un exercice « Tenue par mon cabinet » d'un client lié ; en « Tenue dans PILIQI », il tient la comptabilité de la société, sans copie de travail dans le dossier (voir « Comptabilité de la société ») ; la copie du rattachement d'un expert-comptable déclaré n'en est qu'une archive en lecture seule (voir « Cabinets d'expertise comptable ») ; en « Tenue hors de PILIQI par mon expert-comptable », il n'en tient aucune (voir « Comptabilité de la société »). ». Après : « Le cabinet, comme l'expert-comptable déclaré, tient la comptabilité de la société cliente dans les tables de la société, en « Tenue dans PILIQI » ou en « Tenue par mon expert-comptable », sans aucune copie dans le dossier ; en « Tenue hors de PILIQI », il n'en tient aucune (voir « Comptabilité de la société »). »
- l. 17 [(décision de Claude)] : ligne entière. Avant : « - Cette comptabilité suit le même code et les mêmes règles que celle de la société (voir « Comptabilité de la société », « Écritures » et « FEC de la société », et `comptabilite-cloture-banque-et-tresorerie.md`, « Banque ») : brouillard et validation, pièce de chaque écriture saisie, numérotation, compte d'attente soldé avant la clôture, rapprochement et lettrage, contrôles du FEC ; ses gestes suivent les rôles du dossier et s'inscrivent au journal d'audit du cabinet. ». Après : « Ses gestes suivent les rôles du dossier (voir « Comptabilité de la société », « Dans le cabinet lié ») et s'inscrivent au journal d'audit de la société et à celui du cabinet. » ; puis marque (décision de Claude) écrite après le texte nouveau
- l. 18 [(décision de Claude)] : ligne entière. Avant : « - Son plan de comptes est le plan standard du cabinet, que son propriétaire règle (voir « Équipe et dossiers du cabinet ») ; la comptabilité de la société a son propre plan, la liste de PILIQI complétée de ses subdivisions (voir `comptabilite-cloture-banque-et-tresorerie.md`, « Plan de comptes de la société »). ». Après : « Le plan de comptes est celui de la société (voir `comptabilite-cloture-banque-et-tresorerie.md`, « Plan de comptes de la société ») ; le plan standard du cabinet n'est qu'une méthode qui propose ses subdivisions (voir « Méthodes du cabinet »). » ; puis marque (décision de Claude) écrite après le texte nouveau
- l. 19 [(décision de Claude)] : ligne entière. Avant : « - Le plan standard d'un cabinet part de la liste datée des comptes de PILIQI, qu'il garde entière et complète de ses subdivisions ; pour chaque compte de PILIQI, le propriétaire peut désigner l'une de ses subdivisions comme compte des propositions, dans une table datée du cabinet, en ajout seul ; une proposition prend ce compte, sinon celui de PILIQI ; un compte de PILIQI ne se retire jamais d'un plan standard, ce que la base garantit ; dans un dossier, « la liste en vigueur » est le plan du dossier (décision de Claude, option recommandée). ». Après : « Le plan standard d'un cabinet part de la liste datée des comptes de PILIQI, qu'il complète de ses subdivisions ; quand une écriture d'un membre prend une subdivision qui manque au plan de la société, elle s'y crée, au nom de son auteur ; un compte de PILIQI ne se retire jamais d'un plan standard (décision de Claude, option recommandée). »
- l. 20 [(décision de Claude)] : ligne entière. Avant : « - Chacun de ses mois se fige pour toujours, comme ceux de la société, d'un geste du chef de mission ou de lui-même au plus tard le dernier jour du mois qui le suit (PCG, art. 1031-4) ; un verrou de travail, que le cabinet pose et lève avant ce jour, n'est jamais une clôture. ». Après : « Ses mois sont ceux de la société et se figent comme le dit « Comptabilité de la société » (PCG, art. 1031-4) ; un verrou de travail, que le comptable pose et lève avant le figement, n'est jamais une clôture. » ; puis marque (décision de Claude) écrite après le texte nouveau
- l. 21 [(décision de Claude)] : ligne entière. Avant : « - Le nom d'un compte auxiliaire du dossier (`CompAuxLib`) est celui qu'écrit sa dernière pièce, jamais lu dans la fiche d'un client ou d'un fournisseur de la société cliente (voir « Isolation : lectures permises aux cabinets et entre cabinets et sociétés »). ». Après : « Le cabinet ne garde pour lui aucune écriture du client : sa révision garde les soldes copiés à chaque visa (voir « Méthodes du cabinet »), seule trace de la comptabilité dans son dossier de travail (décision de Claude). »
- l. 22 [(décision de Claude)] : ligne entière. Avant : « - Elle se garde dix ans à compter de la clôture de l'exercice qu'elle concerne (écritures, pièces, relevés importés, états de rapprochement arrêtés, lettrages, FEC produits et leur description), comme celle de la société (voir « Conservation et effacements »). Modèles d'écritures, règles d'affectation, cycles de révision, seuil de signification, feuilles maîtresses et visas d'un dossier : voir `methodes-du-cabinet.md` (« Méthodes du cabinet ») (décision de Claude, d'après la pratique des cabinets et NP 2300, A9). ». Après : « Elle se garde dix ans dans la société, comme toute sa comptabilité (voir « Conservation et effacements »), la fin du lien n'en effaçant rien. Modèles d'écritures, règles d'affectation, cycles de révision, seuil de signification, feuilles maîtresses et visas d'un dossier : voir `methodes-du-cabinet.md` (« Méthodes du cabinet ») (décision de Claude, d'après la pratique des cabinets et NP 2300, A9). »
- l. 23 [sans marque] : « - « Tenue par mon cabinet », avec » → « - « Tenue par mon expert-comptable », avec »
- l. 24 [(décision de Claude)] : ligne entière. Avant : « - Chaque document de PILIQI que le lien ouvre donne, dans « Pièces » du dossier, une proposition d'écriture bâtie depuis le document lui-même par les règles de génération de la comptabilité de la société, jamais depuis ses écritures ; un rôle qui valide la valide, seule ou par lot d'un journal et d'un mois (« Valider les [n] propositions prêtes ») ; le cabinet répond ainsi de chaque écriture du FEC qu'il remet. ». Après : « Les écritures générées des documents de PILIQI sont celles de cet exercice, comme en « Tenue dans PILIQI » : le comptable les contrôle et les corrige par une écriture saisie, jamais par une écriture refaite depuis le document, qui compterait deux fois la même vente ; il répond ainsi de chaque écriture du FEC de la société qu'il produit (décision de Claude). »
- l. 25 [sans marque] : ligne entière. Avant : « - Le FEC de l'exercice passe, avant sa remise, les contrôles du FEC de la société ; sa copie dans la société garde le fichier, son empreinte, sa description, l'exercice, le nom de son auteur et la date, et la société le lit « FEC de l'exercice [AAAA] remis par [cabinet] le JJ/MM/AAAA » (décision de Claude). ». Après : « Le FEC de l'exercice est celui de la société (voir « Comptabilité de la société », « Un FEC par exercice clos »), produit par le comptable avec ses contrôles ; rien ne se copie. »
- l. 26 [sans marque] : « FEC d'un dossier : il suit » → « FEC de la société, quel que soit qui la tient : il suit » ; puis « il se bâtit sur les écritures validées du dossier » → « il se bâtit sur les écritures validées de la société »
- l. 27 [(décision de Claude)] : « d'un dossier au régime de la déclaration contrôlée est un outil du cabinet pour préparer » → « d'une société au régime de la déclaration contrôlée est un outil de son comptable, cabinet lié ou expert-comptable déclaré, pour préparer » ; puis « ses lignes viennent du partage de la banque du client lié ou, sans ce partage, d'un relevé importé dans le dossier, seul cas où un dossier importe un relevé, qui ne compte pas dans la place du client » → « ses lignes, lignes de la société, viennent du partage de la banque ou, sans ce partage, d'un relevé que le comptable importe pour cet outil seul, rangé dans les relevés de la société, marqué pour lui, sans nourrir la banque ni le rapprochement, et qui ne compte pas dans la place de la société » ; puis « se garde dans le dossier, avec ses pièces » → « se garde dans la société, avec ses pièces »
- l. 31 [(décision de Claude)] : « Échéances d'un dossier (décision de Claude) : chaque dossier a ses échéances fiscales et juridiques, nées à la création de chaque exercice d'après ses régimes, jamais pour un dossier au lien terminé, et datées » → « Échéances de la société (décision de Claude) : chaque société a ses échéances fiscales et juridiques, lignes de la société, nées à la création de chaque exercice d'après ses régimes, avec ou sans comptable, et datées » ; puis « est une échéance du dossier, au dernier jour » → « est une échéance de la société, au dernier jour »
- l. 32 [sans marque] : « (liée à la déclaration acceptée, copiée ou notée, ou au dépôt noté) » → « (liée à la déclaration acceptée ou notée, ou au dépôt noté) » ; puis « d'une déclaration préparée, copiée ou notée, ou d'un calcul que le cabinet a remis (acomptes de l'impôt sur les sociétés) » → « d'une déclaration préparée ou notée, ou d'une estimation du comptable (acomptes de l'impôt sur les sociétés) »
- l. 33 [(décision de Claude)] : ligne entière. Avant : « - Passée sans dépôt, hors celle d'un dossier au lien terminé, qui s'arrête, elle entre dans l'« À faire » du chef de mission du dossier, et sans lui du signataire (voir « Vendeurs et tableau de bord ») ; celles d'un client lié se remettent à sa société, qui les lit dans « Impôts et taxes » et dans « Déclarations » de « Mon cabinet », marquées « remise par [cabinet] ». ». Après : « Passée sans dépôt, elle entre dans l'« À faire » du comptable (dans le cabinet lié, du chef de mission du dossier, et sans lui du signataire ; voir « Vendeurs et tableau de bord ») et, sans comptable, du propriétaire ; la société les lit toutes dans « Impôts et taxes », avec ou sans comptable. » ; puis marque (décision de Claude) écrite après le texte nouveau
- l. 37 [(décision de Claude)] : « copie dans la société chaque livrable choisi de l'exercice (comptes annuels, plaquette, attestation, liasse et son accusé, FEC, dépôt noté), son PDF et son empreinte » → « écrit dans la société la plaquette et l'attestation de l'exercice, leur PDF et leur empreinte, les comptes annuels, la liasse, le FEC et le dépôt noté étant déjà les siens » ; puis marque (décision de Claude) écrite après le texte nouveau
- l. 38 [sans marque] : ligne entière. Avant : « - En « Tenue par mon cabinet », les comptes annuels et la liasse remis deviennent ceux de la société, comme son FEC ; en « Tenue dans PILIQI », les comptes annuels sont ceux de la société, et l'attestation du cabinet cite l'empreinte du PDF des comptes arrêtés qu'elle accompagne. ». Après : « Les comptes annuels, la liasse et le FEC sont toujours ceux de la société, quelle que soit la tenue de l'exercice ; l'attestation du cabinet cite l'empreinte du PDF des comptes arrêtés qu'elle accompagne. »
- l. 39 [sans marque] : « le cabinet qui les dépose hors de PILIQI note dans le dossier « Déposée le JJ/MM/AAAA » » → « qui les dépose hors de PILIQI, comptable ou propriétaire, note sur l'échéance de la société « Déposée le JJ/MM/AAAA » » ; puis « la note marque l'échéance « faite », se remet au client et arrête » → « la note marque l'échéance « faite » et arrête »

### `comptabilite.md`

- l. 8 [sans marque] : « la production comptable d'un cabinet pour ses clients » → « le travail du comptable de la société, cabinet lié ou expert-comptable déclaré »
- l. 12 [sans marque] : « même sans cabinet lié, » → « avec ou sans comptable, »
- l. 13 [sans marque] : « (ci-dessous, « Tenue hors de PILIQI par mon expert-comptable ») » → « (ci-dessous, « Tenue hors de PILIQI ») »
- l. 14 [sans marque] : retirer « , où il produit aussi les écritures et le FEC de son dossier »
- l. 15 [sans marque] : « il la tient seul, sans « Tenue par mon cabinet », la troisième tenue s'y appelant « Tenue hors de PILIQI » » → « il la tient seul, sans « Tenue par mon expert-comptable » »
- l. 16 [(précisée par Claude)] : « « Tenue dans PILIQI », par défaut ; » → « « Tenue dans PILIQI », par défaut ; un exercice « tenu dans PILIQI » est en « Tenue dans PILIQI » ou en « Tenue par mon expert-comptable » (précisée par Claude) ; »
- l. 17 [sans marque] : ligne entière. Avant : « - « Tenue par mon cabinet », seulement avec « Votre comptable » et quand le lien ouvre au cabinet tous les établissements, présents et futurs, les cases des factures, des paiements, des avoirs, des clôtures de caisse, des factures d'achat, des avoirs fournisseur et des charges, et le partage de la banque en lecture seule : le dossier du cabinet bâtit ses écritures à partir des seules pièces que le lien lui ouvre ; la société ne saisit ni ne clôture rien de cet exercice, et son FEC est celui que le cabinet lui remet, copié dans la société à la remise ; si le lien prend fin avant la clôture, ou si le propriétaire retire l'un de ces accès après une confirmation qui le dit, la société reprend tout l'exercice dans PILIQI ; si le lien prend fin après la clôture, avant la remise du FEC et des comptes annuels de l'exercice, le cabinet les lui remet hors de PILIQI, le dossier au lien terminé ne remettant plus rien (décret n° 2012-432, art. 156 et 163) (exercice clos non remis : décision de Claude, option recommandée, QW30-12) ; ». Après : « « Tenue par mon expert-comptable », avec un cabinet lié ou un expert-comptable déclaré qui a les accès de la règle ci-dessous (« L'expert-comptable de la société ») : ce seul comptable saisit, valide et clôture l'exercice, dans les tables de la société ; le propriétaire n'y saisit ni n'y clôture rien ; son FEC est celui de la société, que ce comptable produit ; à la fin du lien ou de la déclaration, ou au retrait de l'un de ces accès après une confirmation qui le dit, l'exercice encore ouvert passe « Tenue dans PILIQI » et un exercice clos garde sa tenue, son FEC manquant se produisant par le propriétaire, sans qu'aucune écriture ne bouge (fin du lien : précisée par Claude) ; »
- l. 18 [sans marque] : « « Tenue hors de PILIQI par mon expert-comptable » : » → « « Tenue hors de PILIQI » : » ; puis « pour cet expert-comptable » → « pour le comptable de la société »
- l. 19 [sans marque] : « Tiennent la comptabilité d'un exercice « Tenue dans PILIQI » (saisir » → « Tiennent la comptabilité d'un exercice (saisir » ; puis « des règles qui suivent, le propriétaire et l'expert-comptable de la société, déclaré ou cabinet lié, avec » → « des règles qui suivent, en « Tenue dans PILIQI » le propriétaire et l'expert-comptable de la société, déclaré ou cabinet lié, en « Tenue par mon expert-comptable » ce seul comptable, avec »
- l. 20 [sans marque] : « ce que demande la « Tenue par mon cabinet » : » → « ce que demande la « Tenue par mon expert-comptable » : »
- l. 26 [sans marque] : « CA3 notée ou copiée » → « CA3 notée ou télétransmise »
- l. 38 [sans marque] : « en « Tenue par mon cabinet » et « Tenue hors de PILIQI », ce sont les écritures de gestion de la société, que lit l'export « hors de PILIQI », jamais son livre-journal » → « en « Tenue hors de PILIQI », ce sont les écritures de gestion de la société, que lit son export, jamais son livre-journal »
- l. 39 [sans marque] : « ), celui d'un dossier du cabinet le plan standard de son cabinet (voir « Production comptable du cabinet ») : » → « ), quel que soit le comptable : »
- l. 52 [sans marque] : « déclaration de TVA notée ou copiée » → « déclaration de TVA notée ou télétransmise » ; puis « (ci-dessus, « Tenue hors de PILIQI par mon expert-comptable ») » → « (ci-dessus, « Tenue hors de PILIQI ») »
- l. 76 [sans marque] : retirer «  ; en « Tenue par mon cabinet », le FEC remis par le cabinet se garde de même »

### `comptabilite-cloture-banque-et-tresorerie.md`

- l. 16 [(décision de Claude)] : « préparés dans l'espace de la société, par le propriétaire ou l'expert-comptable déclaré, ne portent » → « préparés dans la société, par le propriétaire ou par son comptable, ne portent »
- l. 20 [sans marque] : ligne entière. Avant : « - En « Tenue par mon cabinet », les comptes annuels et la liasse que le cabinet remet deviennent ceux de la société, comme son FEC (voir « Production comptable du cabinet », « Livrables de fin d'exercice ») (décision de Claude). ». Après : « Les comptes annuels, la liasse et le FEC sont ceux de la société, quelle que soit la tenue de l'exercice et quel que soit le comptable qui les établit (voir « Production comptable du cabinet », « Livrables de fin d'exercice »). »
- l. 23 [sans marque] : «  ; dans le dossier d'un cabinet lié, le cabinet le note de même et le remet à la société » → «  ; le cabinet lié le note de même, sur la même échéance de la société »
- l. 24 [(précisée par Claude)] : « le premier exercice « Tenue dans PILIQI » d'une société » → « le premier exercice tenu dans PILIQI d'une société »
- l. 33 [(précisée par Claude)] : « dans un exercice « Tenue dans PILIQI » seulement » → « dans un exercice tenu dans PILIQI seulement »
- l. 47 [(décision de Claude)] : « avec les contrôles du dossier d'un cabinet, calculés par le même code et de la même façon sur ses soldes, sans cycles ni visas » → « la même pour tous ceux qui la tiennent, calculée sur ses soldes, sans cycles ni visas »
- l. 51 [(décision de Claude)] : « ne montre que les échéances notées par la société ou remises par le cabinet lié » → « montre les échéances de la société, avec ou sans comptable (voir « Production comptable du cabinet », « Échéances de la société ») » ; puis marque (décision de Claude) écrite après le texte nouveau
- l. 52 [sans marque] : « L'expert-comptable déclaré l'ouvre aussi : il y lit les échéances de la société, y note celles qu'il suit et les dépôts qu'il fait hors de PILIQI, comme le cabinet lié les remet ; » → « Le comptable, cabinet lié ou expert-comptable déclaré, l'ouvre aussi : il y lit les échéances de la société, y ajoute celles qu'il suit et y note les dépôts qu'il fait hors de PILIQI, comme le propriétaire ; »
- l. 53 [sans marque] : « que le cabinet lié a remise ou que l'expert-comptable déclaré a notée » → « que le comptable a enregistrée »
- l. 54 [sans marque] : « la ligne 32 de la CA3 que le cabinet lié a préparée » → « la ligne 32 de la CA3 que le comptable a préparée »
- l. 55 [sans marque] : « : en « Tenue dans PILIQI », la liste datée » → « : la liste datée » ; puis «  ; il reste à la société à la fin d'un lien avec un cabinet » → «  ; il reste à la société, quel que soit son comptable »
- l. 59 [sans marque] : retirer « , comme dans le plan standard d'un cabinet (voir « Production comptable du cabinet ») »

### `declaration-de-tva.md`

- l. 22 [sans marque] : « (préparer, envoyer pour accord, transmettre : le cabinet ; donner son accord : la société) » → « (préparer et envoyer pour accord : le comptable ; donner son accord : la société ; télétransmettre : le cabinet lié ; noter un dépôt fait hors de PILIQI : le comptable ou le propriétaire) »
- l. 24 [sans marque] : ligne entière. Avant : « - Elle porte le bloc du crédit de TVA ; avec un cabinet lié, aussi la CA3 de la période, avec son échéance, les étapes de son circuit et chaque ligne avec ce qu'elle veut dire, puis les déclarations de TVA de l'année ; sans cabinet lié, les CA3 notées de l'année et le bouton qui en note une. ». Après : « Elle porte le bloc du crédit de TVA, la CA3 de la période et ses lignes, avec son échéance et ce que veut dire chaque ligne, les étapes de son circuit quand un comptable la prépare, puis les CA3 de l'année, télétransmises ou notées, et le bouton qui en note une, les mêmes avec ou sans comptable. »
- l. 27 [sans marque] : ligne entière. Avant : « - Le cabinet lié prépare la CA3 de la société dans le dossier de ce client : le collaborateur comptable ou le chef de mission la prépare, le chef de mission la valide et l'envoie au client pour accord, et elle se télétransmet après cet accord, au titre du mandat du signataire, rien ne partant sans signataire valable (voir « Cabinets d'expertise comptable ») ; une société sans cabinet lié ne la prépare pas dans PILIQI : elle voit l'estimation et son crédit, déclare hors de PILIQI, puis note sa CA3 déposée (voir « CA3 notée »). ». Après : « Le comptable de la société, cabinet lié ou expert-comptable déclaré, prépare la CA3, une seule par période dans les tables de la société : dans le cabinet lié, le collaborateur comptable ou le chef de mission la prépare, le chef de mission la valide et l'envoie au client pour accord ; elle se télétransmet ensuite par le cabinet lié seul, au titre du mandat du signataire, rien ne partant sans signataire valable (voir « Cabinets d'expertise comptable »), ou se dépose hors de PILIQI et se note (voir « CA3 notée ») ; sans comptable, la société lit la même CA3 et ses lignes, préparées par PILIQI, la dépose hors de PILIQI et la note (voir « CA3 notée »). »
- l. 28 [(décision de Claude)] : « PILIQI copie dans la société la CA3 que le cabinet lié a télétransmise pour elle (période, ligne 26, ligne 27, TVA nette due, date de dépôt, accusé) : sa comptabilité en tire l'écriture de liquidation, et la copie lui reste à la fin du lien » → « PILIQI écrit sur la CA3 de la société que le cabinet lié a télétransmise sa date de dépôt et son accusé : sa comptabilité en tire l'écriture de liquidation, et la CA3 lui reste à la fin du lien »
- l. 29 [sans marque] : « et « Mon cabinet » dit au client » → « et « Mon expert-comptable » dit au client »
- l. 30 [sans marque; (décision de Claude)] : « par la voie du cabinet ou de la société » → « par la voie du comptable ou de la société » ; puis « « Échéances d'un dossier » » → « « Échéances de la société » »
- l. 32 [sans marque] : « Le cabinet ne prépare pas la CA3 d'un client lié dont il ne voit pas la TVA de la société » → « Le comptable ne prépare pas la CA3 d'une société dont il ne voit pas toute la TVA » ; puis « aucune CA3 ne se prépare pour un dossier au lien terminé » → « aucune CA3 ne se prépare après la fin du lien ou de la déclaration »
- l. 33 [sans marque] : ligne entière. Avant : « - Circuit : à préparer, préparée, validée et envoyée au client, accord du client, télétransmise, accusé de réception de la DGFiP. ». Après : « Circuit : à préparer, préparée, validée et envoyée au client, accord du client, puis télétransmise et accusé de réception de la DGFiP, ou déposée hors de PILIQI et notée. »
- l. 36 [sans marque; (décision de Claude)] : « sur une CA3 préparée par le cabinet lié » → « sur une CA3 préparée par son comptable » ; puis « le chef de mission la télétransmet dès l'accord, et l'accusé de la DGFiP revient dans les deux espaces » → « le chef de mission du cabinet lié la télétransmet dès l'accord, l'accusé de la DGFiP revenant sur la CA3 de la société » ; puis « Tant que l'accord manque, le chef de mission le relance » → « Tant que l'accord manque, le comptable le relance »
- l. 38 [sans marque] : « le cabinet la recalcule » → « le comptable la recalcule »
- l. 40 [(décision de Claude)] : « déposée, rien ne se copie dans la société et l'accord donné tombe » → « déposée et l'accord donné tombe (décision de Claude) »
- l. 43 [(décision de Claude)] : « la copie de la période dans la société devient celle-ci » → « la CA3 en vigueur de la période devient celle-ci » ; puis marque (décision de Claude) écrite après le texte nouveau
- l. 47 [(décision de Claude)] : « dans sa note au dossier : » → « dans sa note aux échanges (décision de Claude) : »
- l. 52 [sans marque] : « une société sans cabinet lié qui a « TVA en temps réel », ainsi qu'un cabinet d'expertise comptable pour sa propre TVA, note chaque CA3 qu'elle a déposée hors de PILIQI » → « une société qui a « TVA en temps réel », ainsi qu'un cabinet d'expertise comptable pour sa propre TVA, note chaque CA3 déposée hors de PILIQI »
- l. 53 [sans marque] : « Seuls le propriétaire et l'expert-comptable déclaré qui voit la TVA de la société la notent » → « Seuls le propriétaire et le comptable qui voit la TVA de la société, cabinet lié ou expert-comptable déclaré, la notent »
- l. 66 [sans marque] : « que le cabinet saisit lui-même » → « que le comptable saisit lui-même »
- l. 74 [sans marque] : « la CA3 que prépare le cabinet lié reprend » → « la CA3 que prépare le comptable reprend »

### `isolation-espace-de-la-societe.md`

- l. 34 [(décision de Claude)] : « notées par elle ou copiées à l'accusé de la CA3 que le cabinet lié a télétransmise pour elle » → « préparées par son comptable, télétransmises par son cabinet lié ou notées » ; puis marque (décision de Claude) écrite après le texte nouveau
- l. 35 [(décision de Claude)] : « origine (notée ou copiée) » → « origine (notée ou télétransmise) »
- l. 36 [(décision de Claude)] : « chaque version d'une période copiée à l'accusé » → « chaque version télétransmise d'une période »
- l. 54 [sans marque] : « et pour le cabinet lié dans le dossier de ce client » → « et pour son comptable, cabinet lié dans le dossier de ce client ou expert-comptable déclaré »

### `isolation-et-lectures.md`

- l. 33 [(décision de Claude)] : « ses CA3 notées ou copiées » → « ses CA3, préparées, télétransmises ou notées, ses échéances et ses estimations de l'impôt sur les sociétés »
- l. 34 [sans marque] : « lignes à lettrer et FEC remis par le cabinet (décision de Claude) » → « lignes à lettrer, quel que soit qui la tient (décision de Claude) »
- l. 35 [sans marque] : « et les tables de son lien ou de sa déclaration (suivi des pièces et questions du cabinet sur ses pièces, pièces déposées, livrables remis, variables de paie) et, pour une déclaration, ses fils de messages, ses messages, ses demandes de documents et ses questions du dossier, l'auteur visé par (societe_id, user_id) (déclaration : décision de Claude, option recommandée) » → « et ses échanges avec son comptable, les mêmes pour le cabinet lié et l'expert-comptable déclaré (fils, messages, demandes de documents, questions, suivi des pièces, dépôts, livrables remis, variables de paie), chacun visant son lien ou sa déclaration et son auteur (voir `tables-de-la-base-suite.md`, « Tables communes ») »
- l. 36 [sans marque] : « et toute sa production (exercices, écritures, révision, livrables, honoraires, temps passé, questions, demandes de documents, messages) » → « et ses outils internes (révision et visas, méthodes, livrables avant leur remise, honoraires, temps passé, transmissions des CA3) »
- l. 44 [sans marque] : « Font exception les tables du dossier (fils, messages, demandes et questions du dossier, lettres de mission, livrables avant leur copie) : elles sont du cabinet » → « Font exception les lettres de mission et les livrables avant leur remise : ils sont du cabinet » ; puis « aux conditions de « Mon cabinet » ; les dépôts de la société, même à l'endroit d'une demande, restent des tables de la société cliente ; les échanges d'une déclaration sont des tables de la société. » → « aux conditions de « Mon expert-comptable » ; les échanges, la comptabilité, les CA3, les échéances et les estimations de l'impôt, communs au cabinet lié et à l'expert-comptable déclaré, sont des tables de la société. »
- l. 46 [(décision de Claude)] : « Un dépôt de la société qui répond à une demande de documents du cabinet, ligne de la société sur le lien, vise sa demande par (cabinet_id, lien_id, demande_id), vers l'unicité (societe_id, lien_id, id) des demandes du dossier » → « Un dépôt qui répond à une demande de documents vise sa demande par (societe_id, lien_id, demande_id), vers l'unicité (societe_id, lien_id, id) des demandes, l'un et l'autre lignes de la société »
- l. 49 [(décision de Claude)] : « Les tables de la comptabilité d'un dossier (exercices, journaux, comptes, tiers, pièces, propositions, écritures et leurs lignes, lettrages, relevés, opérations bancaires, états de rapprochement, soldes), et celles de sa production (déclarations, échéances, révision, clôture, livrables, lettres de mission, temps passés, honoraires à facturer) (production : décision de Claude), visent » → « Les tables des outils internes d'un dossier (révision et visas, feuilles de travail, livrables avant leur remise, lettres de mission, temps passés, honoraires à facturer, transmissions des CA3) visent »
- l. 51 [sans marque] : « et vérifie qu'il est actif, » → « et vérifie que le lien est actif ou la déclaration en cours, »
- l. 54 [(décision de Claude)] : « l'échéance du dossier ou de la société » → « l'échéance de la société » ; puis « « Échéances d'un dossier » » → « « Échéances de la société » »
- l. 80 [sans marque] : « « Mon cabinet » d'une société liée » → « « Mon expert-comptable » d'une société »

### `isolation-cabinets.md`

- l. 21 [(décision de Claude)] : « le seul fait qu'elle a noté une CA3 pour une période, et chaque remboursement demandé par une CA3 de la société, télétransmise par le cabinet ou notée » → « ses CA3, préparées, télétransmises ou notées, et chaque remboursement demandé par l'une d'elles » ; puis marque (décision de Claude) écrite après le texte nouveau
- l. 30 [(précisée par Claude)] : « dans la révision d'un exercice « Tenue dans PILIQI » de ce client » → « dans la révision d'un exercice de ce client tenu dans PILIQI »
- l. 31 [(décision de Claude)] : ligne entière. Avant : « - en « Tenue par mon cabinet », pour les rôles comptables du dossier, les pièces de « Ventes et achats » que le lien ouvre, d'où se bâtissent les propositions d'écritures du dossier, jamais les écritures de la société (décision de Claude, option recommandée) ; ». Après : « après la fin d'un lien, pour l'équipe du dossier au lien terminé, en lecture seule et jusqu'à leur terme, les échanges de ce lien, quel qu'en soit l'auteur, ceux nés sous la déclaration avant le rattachement compris (fils, messages, demandes, questions, dépôts qui y répondent, pièces jointes), lus dans la société cliente par (societe_id, lien_id), le lien étant à ce cabinet, jamais ceux d'un autre lien ni d'une autre déclaration (décision de Claude) ; »
- l. 32 [sans marque] : « dans la comptabilité de la société comme dans un dossier, » → « dans la comptabilité de la société, »
- l. 48 [(précisée par Claude)] : « qui refuse de déclarer un cabinet vérifié et invite à le désigner » → « qui refuse de déclarer un cabinet vérifié et actif et invite à le désigner (précisée par Claude) »
- l. 50 [sans marque] : ligne entière. Avant : « - « Mon cabinet » d'une société liée, tant que le lien est actif, pour son propriétaire et, en lecture, l'administrateur de tous les établissements (voir « Comptes et équipe »), lu par le lien et limité aux colonnes nommées : ». Après : « « Mon expert-comptable » d'une société, pour son propriétaire et, en lecture, l'administrateur de tous les établissements (voir « Comptes et équipe »), lu par le lien ou la déclaration et limité aux colonnes nommées : »
- l. 51 [sans marque] : «  ; de l'équipe du dossier de la société, le nom et le rôle de chaque membre, avec la qualité vérifiée, le n° d'inscription et le conseil régional du signataire ; jamais une qualité déclarée et non vérifiée, un autre dossier ni le reste de l'équipe du cabinet » → «  ; le nom, la qualité vérifiée, le n° d'inscription et le conseil régional du signataire que nomment la lettre de mission et le mandat de télétransmission ; jamais l'équipe du cabinet »
- l. 52 [sans marque] : ligne entière. Avant : « - la production que le cabinet tient sur ce seul dossier (vue miroir) : exercices, écritures de la comptabilité du dossier (brouillards marqués « en cours » ; comptabilité du dossier : décision de Claude), banque et lettrage, déclarations en préparation et leur accord, révision, clôture, temps passé (son seul total par mission et par mois, face au budget de la lettre de mission, jamais par membre ; décision de Claude, option recommandée), livrables en cours, questions et demandes de documents ; jamais la vigilance anti-blanchiment, la rentabilité, les notes internes ni l'organisation du cabinet ; de la révision, seulement ce que dit « Méthodes du cabinet », « Dans la vue miroir de « Mon cabinet » » (décision de Claude, option recommandée, d'après la pratique des cabinets et NP 2300, § 16) ; ». Après : « rien du travail interne du cabinet (équipe, rôles, temps passé, honoraires à facturer, vigilance, méthodes, révision, visas, échéancier) : ce que le comptable fait chez la société se lit sur les pages de la société, les mêmes avec ou sans comptable ; »
- l. 53 [(décision de Claude)] : ligne entière. Avant : « - les échéances fiscales et juridiques du dossier (nature, période, date, état, montant déclaré ou remis), lues par le lien actif dans « Déclarations » de « Mon cabinet » et dans « Impôts et taxes », marquées « remise par [cabinet] », pour qui voit la TVA de la société (décision de Claude) ; ». Après : « les échéances, les CA3, les estimations de l'impôt sur les sociétés et les dépôts notés sont des lignes de la société, lues sur ses pages par qui y voit sa TVA, avec leur auteur, quel que soit le comptable qui les a écrites (décision de Claude) ; »
- l. 55 [sans marque] : « que le cabinet dépose sous le partage « paie » » → « que le comptable dépose sous le partage « paie » »
- l. 56 [sans marque] : « les fils de messages du dossier, selon les droits sur « Mon cabinet » ; » → « les échanges avec son comptable, lignes de la société, sur sa page « Échanges », selon « Comptes et équipe » ; »
- l. 58 [(décision de Claude)] : ligne entière. Avant : « - le propriétaire y écrit dans le dossier de son cabinet lié, par le lien actif, ses messages et ses réponses aux demandes et aux questions du dossier, les comptes qui lisent la paie y lisant un échange « Paie » sans y écrire (voir « Échanges entre le comptable et la société ») : chaque ligne, table du cabinet, vise le dossier par (societe_id, dossier_id), le lien par (societe_id, lien_id, client_societe_id) et son auteur par (client_societe_id, user_id) de la société cliente (voir « Isolation des sociétés et des établissements, lectures permises hors portée », « Une ligne qui cite deux sociétés »), la base exigeant exactement un auteur, compte du cabinet ou compte de la société du lien ; ses dépôts, même à l'endroit d'une demande, sont des lignes de sa société sur le lien ; chaque pièce jointe qu'il met dans un message, une réponse, une demande ou une question du dossier, « Paie » compris, compte dans la place de sa société, jamais dans celle du cabinet, et s'y refuse place pleine, avec son message, sans que rien ne s'écrive chez le cabinet : sa taille s'ajoute à `place_documents` de sa société, dans son contexte, par la fonction de la base qui ajoute un envoi, avant toute ligne du cabinet, et sa ligne d'envoi, ligne de sa société qui seule la compte, se garde dix ans après son écriture (voir « Place des documents déposés », « Conservation et effacements », QW30-2) ; il n'y écrit rien d'autre du cabinet hors l'accord et la signature des deux lignes qui suivent, et n'en lit que ce que nomment les lignes de « Mon cabinet » (décision de Claude, option recommandée) ; ». Après : « le propriétaire y écrit ses messages et ses réponses aux demandes et aux questions, les comptes qui lisent la paie y lisant un échange « Paie » sans y écrire (voir « Échanges entre le comptable et la société ») : chaque échange est une ligne de la société, dont l'auteur est un compte de la société, l'expert-comptable déclaré compris, ou un compte du cabinet (voir `tables-de-la-base-suite.md`, « Tables communes ») ; chaque pièce jointe compte dans la place de la société, quel que soit son auteur (voir « Place des documents déposés ») (décision de Claude). »
- l. 59 [(décision de Claude)] : « sur une CA3 de son dossier, ou sa question à la place, et son choix du compte de paiement des impôts (son uuid et ses quatre derniers chiffres, sans clé vers la société) et du montant de chaque télérèglement, écrits depuis le contexte de la société sur la déclaration du dossier, filtrée par le lien actif et la déclaration, l'auteur visé par (client_societe_id, user_id) » → « sur une CA3 que son comptable a préparée, ou sa question à la place, et son choix du compte de paiement des impôts et du montant de chaque télérèglement, lignes de la société sur sa CA3, que le cabinet lit par le lien actif pour la télétransmettre »
- l. 66 [sans marque] : ligne entière. Avant : « - au rattachement d'une déclaration à son cabinet, d'elle-même ou par le propriétaire de la société qui désigne ce cabinet ou accepte sa demande, le travail que l'expert-comptable déclaré a fait dans l'espace de la société (comptabilité générale de chaque exercice, charges, déclarations de TVA), lu depuis le contexte de la société et copié dans le dossier de ce client, sans aucune autre lecture de la société ; le suivi des pièces et les questions de la déclaration restent sur la même ligne de lien, avec leurs auteurs, sans copie (décision de Claude, option recommandée) ; ». Après : « au rattachement d'une déclaration à son cabinet, d'elle-même ou par le propriétaire de la société qui désigne ce cabinet ou accepte sa demande, la ligne de la déclaration devient celle du lien, et le cabinet lit par elle, comme tout cabinet lié, tout ce que l'expert-comptable déclaré a fait dans la société, sans aucune copie ; »
- l. 67 [sans marque] : ligne entière. Avant : « - au même rattachement, les fils, messages, demandes et questions du dossier de la déclaration, avec leurs pièces jointes et leurs auteurs, nommés « [nom], expert-comptable déclaré », lus depuis le contexte de la société et copiés dans le dossier, la société gardant les siens ; les questions sur les pièces et les dépôts n'y sont pas copiés, et restent sur la ligne du lien (décision de Claude, option recommandée) ; ». Après : « le cabinet qui suit un autre comptable lit de même, par son lien actif, tout ce que la société a, le travail de ses prédécesseurs compris, jamais un outil interne d'un autre cabinet ; »
- l. 68 [(décision de Claude)] : ligne entière. Avant : « - à la remise du FEC d'un exercice « Tenue par mon cabinet », le fichier, son empreinte, sa description, l'exercice, le nom de son auteur et la date, lus dans le cabinet, filtrés par le dossier et l'exercice, et copiés dans la société cliente du lien actif, depuis son contexte, par une tâche de PILIQI, jamais par un geste du cabinet (décision de Claude) ; ». Après : « aucune remise ne copie le FEC, les comptes annuels, la liasse, une CA3, une échéance ni une estimation : ce sont des lignes de la société, écrites par le comptable dans ses tables (décision de Claude) ; »
- l. 69 [(décision de Claude)] : « à la remise d'un livrable (comptes annuels, plaquette, attestation, liasse et son accusé, dépôt noté ; le FEC suivant la ligne qui précède) et à la signature » → « à la remise d'une plaquette ou d'une attestation, documents du cabinet, et à la signature »
- l. 70 [(décision de Claude)] : ligne entière. Avant : « - à la remise d'une estimation de l'impôt sur les sociétés, d'une note de conseil ou d'un projet de décision des associés préparé par le cabinet, le fichier, son empreinte, sa nature, son exercice, le nom de son auteur et la date, et pour une estimation ses montants (impôt, acomptes versés, solde estimé et sa date), lus dans le cabinet, filtrés par le dossier et le lien actif, et copiés dans la société cliente, depuis son contexte, par une tâche de PILIQI, jamais par un geste du cabinet (décision de Claude) ; ». Après : « une note de conseil ou un projet de décision des associés que prépare le cabinet se remet comme pièce jointe d'un échange, ligne de la société ; une estimation de l'impôt sur les sociétés est une ligne de la société, que le comptable écrit (voir « Autres missions du cabinet ») (décision de Claude) ; »
- l. 73 [(décision de Claude)] : ligne entière. Avant : « - à l'accusé de la DGFiP d'une CA3 que le cabinet lié a télétransmise pour un client, la transmission, sa déclaration et ses cases (période, ligne 26, ligne 27, TVA nette due, acomptes imputés, date de dépôt, accusé), lues dans le cabinet, filtrées par lui et par la transmission, et copiées dans la société cliente du lien, depuis son contexte, par une tâche de PILIQI, jamais par un geste du cabinet ; ». Après : « à l'accusé de la DGFiP d'une CA3 que le cabinet lié a télétransmise pour un client, sa date de dépôt et son accusé, écrits sur la CA3 de la société par une tâche de PILIQI, depuis son contexte, par le lien, la transmission restant au cabinet, qui vise la CA3 par le lien et son uuid ; » ; puis marque (décision de Claude) écrite après le texte nouveau
- l. 74 [(décision de Claude)] : ligne entière. Avant : « - de même, à l'accusé d'une CA3 qui en remplace une autre ou la rectifie, sa copie, la copie précédente de la période restant dans la société, marquée « Remplacée » ; à un rejet, l'état « Rejetée » et son motif, lus par le lien actif pour la page « TVA » de la société, sans rien copier (décision de Claude) ; ». Après : « de même, à l'accusé d'une CA3 qui en remplace une autre ou la rectifie, la précédente de la période restant, marquée « Remplacée » ; à un rejet, l'état « Rejetée » et son motif, écrits de même (décision de Claude) ; »
- l. 76 [(décision de Claude)] : « écrits par une tâche de PILIQI dans le fil et l'« À faire » de son dossier, depuis le contexte du cabinet, par le lien actif » → « écrits par une tâche de PILIQI dans les échanges de la société, depuis son contexte, et dans l'« À faire » du dossier, depuis le contexte du cabinet, par le lien actif »
- l. 78 [sans marque] : ligne entière. Avant : « - à la fin d'un lien, la copie figée des échanges du dossier (fils et messages, demandes et questions du dossier avec leurs réponses, liste des dépôts, pièces jointes du cabinet et celles que les comptes de la société y ont mises), lue dans le cabinet, filtrée par le dossier et le lien, et écrite dans la société cliente comme un livrable remis, depuis son contexte, par une tâche de PILIQI, jamais par un geste du cabinet, les échanges « Paie » dans une copie à part (décision de Claude, option recommandée, QW30-6 pour les pièces jointes de la société) ; ». Après : « à la fin d'un lien ou d'une déclaration, rien ne se copie : les échanges, la comptabilité, les CA3, les échéances et les pièces restent à la société, et le cabinet ne lit plus que les échanges de son lien (plus haut) ; »

### `methodes-du-cabinet.md`

- l. 21 [(décision de Claude)] : ligne entière. Avant : « - Les modèles d'écritures et les règles d'affectation ne valent que dans la comptabilité d'un dossier (exercice « Tenue par mon cabinet »), jamais dans celle d'une société, en « Tenue dans PILIQI » comme ailleurs ; la révision vaut pour chaque exercice dont le cabinet tient la comptabilité dans PILIQI, celle de son dossier ou celle de la société ; aucune méthode n'existe pour l'expert-comptable déclaré (décision de Claude, option recommandée, d'après la pratique des cabinets et PCG, art. 1121-1). ». Après : « Les modèles d'écritures et les règles d'affectation du cabinet valent dans la comptabilité de la société que le cabinet tient, en « Tenue dans PILIQI » comme en « Tenue par mon expert-comptable », et ne proposent qu'à ses membres ; la révision vaut pour chaque exercice dont il tient la comptabilité ; ce sont des outils internes du cabinet, que l'expert-comptable déclaré n'a pas et que la société ne voit pas (décision de Claude, option recommandée, d'après la pratique des cabinets et PCG, art. 1121-1). »
- l. 43 [sans marque] : « dans les soldes du dossier ou, en « Tenue dans PILIQI », dans ceux de la société par le lien actif » → « dans les soldes de la société, par le lien actif »
- l. 55 [sans marque] : ligne entière. Avant : « - Dans la vue miroir de « Mon cabinet », le client lié lit de la révision ses feuilles (comptes, soldes, variations, états), leurs visas et les questions qui lui sont posées, jamais les justifications, les renvois, les diligences, les explications des contrôles, les conclusions, la note de synthèse ni le seuil de signification, notes internes du cabinet (décision de Claude, option recommandée, d'après la pratique des cabinets et NP 2300, § 16). ». Après : « La société ne lit rien de la révision, outil interne du cabinet ; une question que la révision pose au client passe par les échanges (voir « Échanges entre le comptable et la société »). »

### `missions-du-cabinet.md`

- l. 15 [sans marque; (décision de Claude)] : « leur page ne s'ouvre que quand la lettre de mission signée prévoit la mission et, pour un client lié, quand il accorde le partage correspondant (paie, juridique). Sinon l'onglet, montré à qui le lirait, dit ce qui manque, sans rien lire du client : « La lettre de mission de ce dossier ne prévoit pas [la paie / le juridique / le conseil]. », « [Client] ne partage pas » → « leur page ne s'ouvre que quand le client accorde le partage correspondant (paie, juridique), comme pour l'expert-comptable déclaré. Sinon l'onglet, montré à qui le lirait, dit ce qui manque, sans rien lire du client : « [Client] ne partage pas » ; puis « aux mêmes conditions (mission prévue et, pour un client lié, partage accordé) » → « aux mêmes conditions (partage accordé) » ; puis « aux rôles qui tiennent la comptabilité du dossier » → « aux rôles qui tiennent la comptabilité du client »
- l. 18 [(décision de Claude)] : « Les travaux du cabinet (estimations de l'impôt sur les sociétés, projets d'actes, notes de conseil) sont sa production, remise en copie ; un dossier au lien terminé ne lit plus rien de la paie ni de la vie sociale de la société, le cabinet gardant en lecture ses propres travaux. » → « L'estimation de l'impôt sur les sociétés est aussi une ligne de la société (ci-dessous, « Impôt sur les sociétés ») ; un projet d'acte ou une note de conseil du cabinet se remet comme pièce jointe d'un échange ; un dossier au lien terminé ne lit plus rien de la paie ni de la vie sociale de la société. »
- l. 27 [(décision de Claude)] : « « Échéances d'un dossier » » → « « Échéances de la société » »
- l. 34 [(décision de Claude)] : « le projet que prépare le cabinet est sa production, remis en copie. » → « le projet que prépare le comptable se remet comme pièce jointe d'un échange. » ; puis marque (décision de Claude) écrite après le texte nouveau
- l. 35 [sans marque] : « le propriétaire et le juriste du dossier lisent » → « le propriétaire, le juriste du dossier et l'expert-comptable déclaré qui a le partage « juridique » lisent »
- l. 43 [sans marque] : « Dans le dossier, le collaborateur comptable ou le chef de mission la prépare » → « Le comptable la prépare, dans le cabinet lié le collaborateur comptable ou le chef de mission du dossier, » ; puis « le taux réduit ne s'applique que si le cabinet coche » → « le taux réduit ne s'applique que si le comptable coche »
- l. 44 [sans marque] : « Les acomptes sont ceux que le cabinet a calculés » → « Les acomptes sont ceux que le comptable a calculés »
- l. 45 [sans marque] : ligne entière. Avant : « - Le chef de mission ou le signataire remet l'estimation ; une estimation remise ne change plus, une nouvelle la remplace, la précédente restant lisible. La société la lit sous « Impôts et taxes » : « Estimation de [cabinet] du JJ/MM/AAAA : impôt [montant], acomptes versés [montant], solde estimé [montant] au JJ/MM/AAAA. » ; l'expert-comptable déclaré y note la sienne, « Estimation de [nom], expert-comptable déclaré ». ». Après : « Le comptable enregistre l'estimation, dans le cabinet lié le chef de mission ou le signataire ; c'est une ligne de la société, la même pour l'un et l'autre comptable ; une estimation enregistrée ne change plus, une nouvelle la remplace, la précédente restant lisible. La société la lit sous « Impôts et taxes » : « Estimation de [auteur] du JJ/MM/AAAA : impôt [montant], acomptes versés [montant], solde estimé [montant] au JJ/MM/AAAA. », l'auteur nommé comme le dit « Cabinets d'expertise comptable ». »
- l. 48 [(décision de Claude)] : « « Conseil et IS » tient l'estimation de l'impôt sur les sociétés et les notes de conseil du cabinet, remises en PDF avec elle » → « « Conseil et IS » tient l'estimation de l'impôt sur les sociétés, ligne de la société, et les notes de conseil du cabinet, remises comme pièces jointes d'un échange » ; puis « ne sont que des échéances du dossier » → « ne sont que des échéances de la société »
- l. 50 [(décision de Claude)] : « de tous les dossiers qui ont la mission juridique, en lecture, pour un client lié sous le partage « juridique » » → « de tous les dossiers dont le client accorde le partage « juridique », en lecture »

### `equipe-du-cabinet.md`

- l. 36 [(décision de Claude)] : « remet les livrables au client (« Remettre au client », un seul geste, qui copie chaque livrable dans la société » → « remet la plaquette et l'attestation au client (« Remettre au client », un seul geste, qui les écrit dans la société »
- l. 45 [sans marque] : ligne entière. Avant : « - Le client lié ne lit du temps passé que son total par mission et par mois, face au budget de la lettre de mission, jamais par membre ni par jour (décision de Claude, option recommandée). ». Après : « Le client ne lit jamais le temps passé, outil interne du cabinet ; le budget se lit dans la lettre de mission qu'il signe. »
- l. 61 [sans marque] : « se signant dans « Mon cabinet » » → « se signant dans « Mon expert-comptable » »
- l. 69 [sans marque] : « dans « Mon cabinet » » → « dans « Mon expert-comptable » »
- l. 72 [sans marque; (décision de Claude)] : « son équipe le lit selon ses rôles, dossier de révision, production, livrables, FEC, téléchargements et export compris ; ses mois se figent encore d'eux-mêmes et l'exercice inachevé se termine hors de PILIQI ; s'y refusent tout geste de production, toute échéance nouvelle, » → « son équipe le lit selon ses rôles, dossier de révision, livrables remis, échanges de son lien, téléchargements et export compris, jamais plus rien d'autre de la société ; s'y refusent tout geste de révision, » ; puis «  ; le client garde les livrables qui lui ont été remis et les CA3 déposées pour lui (voir « Déclaration de TVA »). » → «  ; le client garde tout ce que le cabinet a fait chez lui. »
- l. 73 [(décision de Claude)] : « (écritures, révision, livrables, vigilance, temps passé) » → « (révision et feuilles de travail, livrables, vigilance, temps passé), les écritures qu'il passe étant celles de la société »
- l. 75 [sans marque] : ligne entière. Avant : « - Les échanges avec le client (fils, messages, demandes, questions du dossier et leurs pièces jointes) se gardent de même, dix ans à compter de leur écriture ; un membre retiré ne les lit plus, son nom restant sur ce qu'il a écrit, et un nouveau cabinet ne lit jamais ceux du précédent (voir « Échanges entre le comptable et la société ») (décision de Claude). ». Après : « Les échanges avec le client (fils, messages, demandes, questions et leurs pièces jointes) sont des lignes de la société, gardées dix ans à compter de leur écriture ; l'équipe d'un dossier au lien terminé lit encore ceux de son lien, en lecture seule ; un membre retiré ne les lit plus, son nom restant sur ce qu'il a écrit ; le comptable suivant les lit tous (voir « Échanges entre le comptable et la société ») (lecture après la fin : décision de Claude). »
- l. 77 [(décision de Claude)] : « les temps passés, les échéances, les déclarations et leurs comptes rendus, la révision » → « les temps passés, les transmissions des CA3 et leurs comptes rendus, la révision »

### `cabinet-hors-des-etablissements.md`

- l. 33 [(décision de Claude)] : « dans une société suspendue et, pour la seule déclaration, dans une société résiliée, un bandeau » → « dans une société suspendue, un bandeau » ; puis « met fin à son lien le jour où elle prend effet » → « met fin à son lien ou à sa déclaration le jour où elle prend effet »
- l. 35 [sans marque] : ligne entière. Avant : « - Le suivi et les questions appartiennent à leur lien ou à leur déclaration : au rattachement, qui garde la même ligne, ils continuent tels quels, leurs auteurs nommés « [nom], expert-comptable déclaré » ; un nouveau lien ou une nouvelle déclaration, hors rattachement, part de pièces toutes « À traiter », hors celles des exercices clos à sa naissance, qui se lisent « Traitée », sans auteur, avec « Avant votre lien » ; le suivi d'un lien ou d'une déclaration terminé ne se lit plus par personne, et ses questions et leurs réponses restent lisibles par la société. ». Après : « Le suivi des pièces et les questions sont des lignes de la société, chacune avec son auteur : au rattachement, qui garde la même ligne de lien, ils continuent tels quels ; le comptable suivant les reprend tels qu'ils sont, une pièce déjà traitée restant « Traitée », avec son auteur ; une pièce d'un exercice clos à la naissance du premier lien ou de la première déclaration de la société se lit « Traitée », sans auteur, avec « Avant votre lien » ; à la fin d'un lien ou d'une déclaration, ses questions ouvertes passent « Close, lien terminé » et restent lisibles par la société et par le comptable suivant. »
- l. 39 [sans marque] : ligne entière. Avant : « - La production du cabinet (dossiers, exercices, écritures, rapprochements, révision, livrables, équipe du dossier) est une donnée du cabinet. Tant que le lien est actif, le client lié la lit en lecture seule, sur les mêmes écrans (vue miroir), sauf la vigilance anti-blanchiment, la rentabilité et les notes internes du cabinet ; les données de paie ne s'y lisent que par les comptes que désigne « Comptes et équipe », et le foyer fiscal d'un dirigeant, dossier du cabinet, ne s'y lit jamais (voir « Autres missions du cabinet »). Un livrable remis au client se copie dans la société du client au moment de la remise et lui reste à la fin du lien (décision de Claude, option recommandée). ». Après : « Les outils internes du cabinet (dossiers, équipe du dossier, révision et visas, temps passé, honoraires, vigilance, méthodes, échéancier) sont des données du cabinet, que le client ne lit jamais ; tout ce que le cabinet fait chez le client (comptabilité, CA3, échéances, estimations, échanges, pièces) est une donnée du client, sur ses pages, les mêmes avec ou sans comptable ; les données de paie ne s'y lisent que par les comptes que désigne « Comptes et équipe », et le foyer fiscal d'un dirigeant, dossier du cabinet, ne s'y lit jamais (voir « Autres missions du cabinet ») ; la plaquette et l'attestation remises s'écrivent dans la société et lui restent (remise : décision de Claude, option recommandée). »
- l. 40 [sans marque] : ligne entière. Avant : « - En « Tenue dans PILIQI », les écritures que le cabinet passe sont celles de la société, dans sa comptabilité (`comptabilite.md`), jamais une production du cabinet ; la production comptable du cabinet est la comptabilité de ses dossiers : exercices « Tenue par mon cabinet » de ses clients liés, gardés en lecture seule quand le dossier est au lien terminé (décision de Claude). ». Après : « Les écritures que le comptable passe, en « Tenue dans PILIQI » comme en « Tenue par mon expert-comptable », sont celles de la société, dans sa comptabilité (`comptabilite.md`) ; le cabinet n'a aucune comptabilité à lui pour un client. »
- l. 42 [sans marque] : « Comptabilité des dossiers du cabinet : voir » → « Travail comptable du cabinet pour ses clients : voir »
- l. 44 [sans marque] : « La comptabilité de la société en « Tenue dans PILIQI », son FEC » → « La comptabilité de la société, son FEC » ; puis « aux conditions de `comptabilite.md` ; en « Tenue par mon cabinet », le cabinet lié produit ses écritures et son FEC dans son dossier, FEC qui est celui de la société (`comptabilite.md`) ; » → « aux conditions de `comptabilite.md`, selon la tenue de chaque exercice ; »

### `comptes-et-equipe.md`

- l. 64 [sans marque] : « Finances, TVA de la société et « Mon cabinet » s'ouvrent » → « Finances, TVA de la société, « Échanges » et « Mon expert-comptable » s'ouvrent »
- l. 66 [sans marque] : « Dans « Mon cabinet », l'administrateur de tous les établissements lit ce que voit le propriétaire, fils de messages compris, » → « Dans « Mon expert-comptable » et « Échanges », l'administrateur de tous les établissements lit ce que voit le propriétaire, »
- l. 67 [sans marque] : ligne entière. Avant : « - « Mon expert-comptable », où la société échange avec son expert-comptable déclaré, s'ouvre aux mêmes comptes que « Mon cabinet », de la même façon (décision de Claude, option recommandée). ». Après : « « Mon expert-comptable » et « Échanges » sont les mêmes pages avec un cabinet lié, un expert-comptable déclaré ou sans comptable, ouvertes aux mêmes comptes. »
- l. 69 [sans marque] : « une question du cabinet sur une pièce » → « une question du comptable sur une pièce »
- l. 96 [sans marque] : « préparée par le cabinet lié » → « préparée par son comptable »
- l. 98 [sans marque] : « dans « Mon cabinet », de la lettre de mission » → « dans « Mon expert-comptable », de la lettre de mission »

### `ecrans.md`

- l. 102 [sans marque] : « sans « Cabinet comptable », « Mon cabinet », « Les caisses » » → « sans « Mon expert-comptable », « Échanges », « Les caisses » »
- l. 105 [sans marque] : ligne entière. Avant : « - Espace de la société d'une société liée : « Cabinet comptable », où le propriétaire désigne, déclare, règle et met fin au lien, n'est qu'à lui ; le groupe « Mon cabinet », en fin de menu, sans marque ni note, s'ouvre au propriétaire et, en lecture, à l'administrateur de tous les établissements, avec, dans cet ordre, « Vue d'ensemble », « Messages », « Documents », « Comptabilité », « Déclarations », « Paie » (pour qui lit la paie, quand la lettre de mission la prévoit), « Juridique » (quand elle le prévoit), « Mission et honoraires », « Le dossier vu par le cabinet » et « Liaison et partage » ; « Banque » et « Trésorerie » ne sont que dans « Finances », « Contrôles » que dans « Comptabilité », et « Stock et occasions », hors de « Mon cabinet », suit « Fournisseurs » pour qui la lit, cabinet lié ou non (décision de Claude, option recommandée). ». Après : « Espace de la société, avec « Votre comptable » : « Mon expert-comptable », où le propriétaire désigne un cabinet, déclare un expert-comptable, règle les partages, signe la lettre de mission d'un cabinet lié et met fin, s'ouvre au propriétaire et, en lecture, à l'administrateur de tous les établissements, puis « Échanges », pour les mêmes comptes ; les autres pages (« Comptabilité », « Contrôles », « TVA », « Impôts et taxes », « Banque », « Trésorerie », « Rémunérations », « Recettes et dépenses » d'une société à la déclaration contrôlée) sont les mêmes avec un cabinet lié, un expert-comptable déclaré ou sans comptable, et aucune ne montre un outil interne du cabinet ; « Stock et occasions » suit « Fournisseurs » pour qui la lit (menu : décision de Claude, option recommandée). »

### `abonnements-formules.md`

- l. 22 [sans marque] : « déposée par la société hors de PILIQI puis notée » → « déposée hors de PILIQI puis notée » ; puis « ou par son cabinet lié (ci-dessous » → « ou télétransmise par son cabinet lié (ci-dessous »
- l. 23 [sans marque] : « « Tenue dans PILIQI », ou « Tenue par mon cabinet » avec « Votre comptable » ; sans elle, chaque exercice est « Tenue hors de PILIQI par mon expert-comptable » » → « « Tenue dans PILIQI », ou « Tenue par mon expert-comptable » avec « Votre comptable » ; sans elle, chaque exercice est « Tenue hors de PILIQI » »
- l. 28 [sans marque] : « « À faire », copie à la fin du lien) et « Mon cabinet » (livrables, échéances, lettre de mission) » → « « À faire ») et « Mon expert-comptable » (choix du comptable, partages, livrables remis, lettre de mission d'un cabinet lié) »
- l. 29 [(décision de Claude)] : « met fin au lien, la déclaration continuant en lecture (voir » → « met fin au lien ou à la déclaration (voir »
- l. 30 [sans marque] : « l'entrée « Cabinet comptable » ne se montre » → « l'entrée « Mon expert-comptable » ne se montre » ; puis « (charges, CA3, comptabilité, copie des échanges) » → « (charges, CA3, comptabilité, échanges) »
- l. 32 [sans marque] : « le cabinet lié ne prépare et ne télétransmet la CA3 qu'avec « Votre comptable », « TVA en temps réel » et « Charges » ; « Mon cabinet » n'a les écritures et leur révision qu'avec « Comptabilité » ; » → « le comptable ne prépare la CA3, et le cabinet lié ne la télétransmet, qu'avec « Votre comptable », « TVA en temps réel » et « Charges » ; »
- l. 44 [sans marque] : « « Tenue hors de PILIQI par mon expert-comptable » le jour » → « « Tenue hors de PILIQI » le jour » ; puis « le lien du cabinet finit le jour où le retrait prend effet, avec la copie des échanges (voir » → « le lien ou la déclaration finit le jour où le retrait prend effet, la société gardant ses échanges (voir »
- l. 45 [sans marque] : « (copie des échanges, téléchargements « Expiré », » → « (téléchargements « Expiré », »

### `place-des-documents.md`

- l. 13 [(décision de Claude)] : « les dépôts et les pièces jointes que la société met elle-même dans les échanges qu'elle garde (dépôts, même à l'endroit d'une demande de son cabinet, réponses aux questions sur ses pièces, échanges avec l'expert-comptable déclaré) ; les pièces jointes que ses comptes mettent dans un fil, un message, une demande ou une question du dossier de son cabinet, « Paie » compris, rangées chez le cabinet mais comptées chez elle par leur ligne d'envoi, qu'elle garde dix ans (voir « Conservation et effacements » ; ci-dessous, « Cabinet d'expertise comptable ») ; » → « les dépôts et les pièces jointes des échanges avec son comptable, « Paie » compris, tous rangés chez elle ; » ; puis « (pièce d'une charge ou d'une note de frais, fichier d'un livrable » → « (pièce d'une charge ou d'une note de frais, pièce jointe d'un échange, fichier d'un livrable » ; puis «  ; pièces jointes de la société dans les échanges de son cabinet : décision de Claude, option recommandée, QW30-2 ; » → «  ; pièces jointes des échanges : décision de Claude ; »
- l. 14 [sans marque] : retirer «  ; la copie figée des échanges remise à la fin d'un lien, pièces jointes copiées comprises, celles de la société restant comptées par leur ligne d'envoi (QW30-6) »
- l. 17 [(décision de Claude)] : retirer «  ; et dans celle qui efface, dix ans après son écriture, par la fonction unique des effacements, dans le contexte de la société, sans rien lire chez le cabinet, la ligne d'envoi gardée d'une pièce jointe qu'un compte de la société a mise dans un échange du dossier de son cabinet, seule à la compter (voir « Conservation et effacements ») » ; puis «  ; ligne d'envoi d'une pièce jointe d'un échange du cabinet : décision de Claude, option recommandée, QW30-2) » → « ) »
- l. 25 [(décision de Claude)] : « ses propres pièces, les pièces jointes de ses échanges, jamais celles qu'y mettent ses clients, qui comptent dans leur place (ci-dessus, « Comptent, seuls »), et les fichiers que son équipe dépose dans ses dossiers » → « ses propres pièces et les fichiers que son équipe dépose dans ses dossiers, jamais les pièces jointes des échanges avec un client, rangées et comptées chez lui » ; puis « pièces jointes de ses clients comptées chez eux : décision de Claude, option recommandée, QW30-2 » → « pièces jointes des échanges comptées chez le client : décision de Claude »
- l. 26 [(décision de Claude)] : «  ; la pièce jointe d'un compte de la société dans un fil, un message, une demande ou une question du dossier de son cabinet, comptée chez la société par sa ligne d'envoi, jamais dans la place du cabinet, refusée place pleine avec son message, sans rien écrire chez le cabinet, et comptée dans la somme de la nuit sans rien lire chez le cabinet, sa ligne d'envoi gardée au-delà des 30 jours, puis effacée dix ans après son écriture, sa place rendue, sans rien lire chez le cabinet ; » → «  ; la pièce jointe d'un compte de la société dans un échange avec son comptable, comptée chez elle et refusée place pleine avec son message, et celle d'un compte du cabinet ou de l'expert-comptable déclaré, comptée chez la société sans refus, jamais dans la place du cabinet ; »

### `donnees-personnelles.md`

- l. 49 [(décision de Claude)] : « , « Effacer maintenant » ne s'ouvre pour lui qu'une fois la copie de fin de lien remise à chaque client et sa confirmation lui rappelle cette garde » → «  et la confirmation de son « Effacer maintenant » lui rappelle cette garde »

### `demandes-repetees.md`

- l. 19 [(décision de Claude)] : « ou, copiée à l'accusé de la DGFiP, protégée » → « ou, à l'accusé de la DGFiP d'une CA3 télétransmise, protégée »
- l. 20 [(décision de Claude)] : «  ; dans la comptabilité d'un dossier du cabinet, les mêmes gestes portent de même leur jeton et s'inscrivent au journal d'audit du cabinet (délettrage, relevé et dossier : décision de Claude) » → «  ; faits par un compte du cabinet, ils s'inscrivent aussi au journal d'audit du cabinet (délettrage et relevé : décision de Claude) »
- l. 25 [sans marque] : « , la copie figée des échanges à la fin d'un lien et la copie des échanges d'une déclaration à son rattachement (une de chacune par lien) ; » → «  ; »
- l. 26 [(décision de Claude)] : « une copie dans la société par livrable remis et par CA3 acceptée, et une seule » → « une copie dans la société par livrable remis, et une seule »
- l. 27 [sans marque; (décision de Claude)] : « la préparation, l'enregistrement et la remise d'une estimation de l'impôt sur les sociétés et la note de celle de l'expert-comptable déclaré » → « la préparation et l'enregistrement d'une estimation de l'impôt sur les sociétés, par l'un ou l'autre comptable » ; puis «  ; la copie dans la société d'une estimation, d'une note de conseil ou d'un projet remis est protégée par l'unicité de sa source, et une distribution par sa décision » → «  ; une distribution est protégée par sa décision »

### `conservation-et-effacements.md`

- l. 18 [sans marque] : « , lettrages et FEC remis par le cabinet) se garde » → «  et lettrages), quel que soit qui la tient, se garde »
- l. 41 [(décision de Claude)] : « , hors la ligne d'envoi d'une pièce jointe acceptée qu'un compte de la société a mise dans un échange du dossier de son cabinet, qui seule la compte dans la place de la société et s'efface dix ans après son écriture, par la fonction unique des effacements, dans le contexte de la société, sa place rendue, sans rien lire chez le cabinet (voir « Place des documents déposés », QW30-2) (décision de Claude ; fichier jamais joint et ligne d'envoi d'une pièce jointe d'un échange du cabinet : décision de Claude, option recommandée) » → «  (décision de Claude ; fichier jamais joint : décision de Claude, option recommandée) »
- l. 52 [(décision de Claude)] : « (pour un cabinet, une fois tous ses liens finis et la copie de fin de lien remise à chaque client) » → « (pour un cabinet, une fois tous ses liens finis) »

### `tableau-de-bord.md`

- l. 46 [sans marque] : « la dernière CA3 déposée, notée ou copiée » → « la dernière CA3 déposée ou notée »
- l. 47 [(précisée par Claude)] : « d'un exercice « Tenue dans PILIQI » » → « d'un exercice tenu dans PILIQI »
- l. 48 [sans marque] : « Avec un expert-comptable déclaré actif ou un cabinet lié qui tient la comptabilité » → « Avec un comptable actif qui tient la comptabilité, cabinet lié ou expert-comptable déclaré »

### `prorata-et-credit-de-tva.md`

- l. 33 [sans marque] : « une CA3 déjà déposée, notée ou copiée ne change jamais » → « une CA3 déjà déposée ou notée ne change jamais » ; puis « (une copie qui remplace une note) » → « (une CA3 télétransmise qui remplace une note) »
- l. 34 [sans marque] : « la CA3 que prépare le cabinet lié refuse » → « la CA3 que prépare le comptable refuse » ; puis « une CA3 déposée, notée ou copiée garde la sienne » → « une CA3 déposée ou notée garde la sienne »
- l. 44 [(décision de Claude)] : ligne entière. Avant : « - Quand la comptabilité du cabinet lié a la déclaration d'avant l'arrivée, PILIQI compare le crédit de départ à sa ligne 27 et montre l'écart au comptable. ». Après : « Quand la société a une CA3 notée de la période d'avant son arrivée, PILIQI compare le crédit de départ à sa ligne 27 et montre l'écart au comptable. » ; puis marque (décision de Claude) écrite après le texte nouveau

### `tva-exigible-et-regimes.md`

- l. 30 [sans marque] : « le lettrage du cabinet ne sert qu'aux ventes faites hors de PILIQI » → « le lettrage de la comptabilité ne sert qu'aux ventes faites hors de PILIQI »
- l. 70 [sans marque] : « ni dans une période qui a une CA3 déposée, notée ou copiée du cabinet lié » → « ni dans une période qui a une CA3 déposée ou notée »
- l. 87 [sans marque] : « se traite dans la comptabilité de la société ou du cabinet » → « se traite dans la comptabilité de la société »

### `facture-electronique.md`

- l. 63 [sans marque] : « la TVA à payer et la CA3 du cabinet la reprennent, et le lettrage du cabinet ne sert » → « la TVA à payer et la CA3 la reprennent, et le lettrage de la comptabilité ne sert »

### `charges-et-tva.md`

- l. 38 [(précisée par Claude)] : « dans un exercice « Tenue dans PILIQI » seulement » → « dans un exercice tenu dans PILIQI seulement »

### `regime-micro-et-reel.md`

- l. 31 [(précisée par Claude)] : « dans un exercice « Tenue dans PILIQI » » → « dans un exercice tenu dans PILIQI »

### `guichet-unique-oss.md`

- l. 88 [(décision de Claude)] : « et ses échéances dans celles du dossier » → « et ses échéances dans celles de la société » ; puis marque (décision de Claude) écrite après le texte nouveau

### `inscription-et-verification.md`

- l. 62 [sans marque] : « dans « Mon cabinet » et dans le modèle » → « dans « Mon expert-comptable » et dans le modèle »

### `achats-et-stock.md`

- l. 68 [(précisée par Claude)] : « et un cabinet lié ne l'a jamais » → « et le comptable, cabinet lié ou expert-comptable déclaré, ne l'a jamais » ; puis marque (précisée par Claude) écrite après le texte nouveau

### `nouveau-piliqi.md`

- l. 21 [sans marque] : « celle de chaque société (étape 5) comme la production comptable d'un cabinet » → « celle de chaque société (étape 5), tenue par elle ou par son comptable »

### `lois-a-relire.md`

- l. 121 [sans marque] : « « FEC d'un dossier : il suit » » → « « FEC de la société, quel que soit » »
- l. 150 [sans marque] : « « Chacun de ses mois se fige » » → « « Ses mois sont ceux de la société » »

### `lois-a-relire-suite.md`

- l. 27 [sans marque] : « dix ans des écritures et pièces d'un dossier au lien terminé » → « dix ans de la révision et des livrables d'un dossier au lien terminé »

### `tables-de-la-base-suite.md`

- l. 16 [(décision de Claude)] : « (écritures, révision, échéances, honoraires à facturer, livrables, dépôts, questions, lettres de mission) » → « (révision, honoraires à facturer, livrables, lettres de mission) » ; puis retirer « le figement de ses mois, qui se fait de lui-même,  »
- l. 27 [(décision de Claude)] : ajout en fin de fichier : « - Tables communes au cabinet lié et à l'expert-comptable déclaré (décision de Claude) : la comptabilité (exercices et leur tenue, journaux, comptes, tiers, écritures et leurs lignes, mois figés, lettrages, relevés, états de rapprochement, clôtures, FEC, imports, travaux d'inventaire, immobilisations), les CA3 et leurs valeurs, les échéances, les estimations de l'impôt sur les sociétés et les formalités sont de niveau Société ; les échanges (fils, messages, demandes de documents, questions, suivi des pièces, dépôts, pièces jointes, lectures des fils) sont de niveau Lien, tables de la société cliente. Chaque échange a les clés et les deux colonnes d'auteur d'une ligne de la société cliente (voir `tables-de-la-base.md`, « Lien »), `auteur_id` pour un compte de la société, l'expert-comptable déclaré compris, `auteur_cabinet_id` pour un compte du cabinet, `cabinet_id` rempli si et seulement si l'auteur est du cabinet, une contrainte nommée exigeant exactement un auteur, hors un message de PILIQI, marqué comme tel, sans auteur ; un message vise son fil par (societe_id, fil_id, lien_id) → fils_messages (societe_id, id, lien_id), et un dépôt sa demande par (societe_id, lien_id, demande_id) → demandes_documents (societe_id, lien_id, id). Dans l'espace d'un cabinet, PILIQI dit aussi à la base ses liens terminés, pour les seules tables des échanges (fils, messages, demandes de documents, questions, dépôts qui y répondent, pièces jointes, lectures des fils) ; la politique de lecture du rôle de PILIQI ouvre les tables communes à la société, au cabinet par ses liens actifs (toutes les lignes de la société cliente) et, en lecture seule, les seules tables des échanges à un cabinet sur les lignes de ses liens terminés, quel qu'en soit l'auteur ; `app:verifier-isolation` contrôle chaque table qui porte deux sociétés. Retirées : fils_declaration, messages_declaration, demandes_declaration, questions_dossier_declaration, comptes_bancaires_dossier, operations_bancaires_dossier, soldes_comptes_dossier_jour, propositions_ecriture, parametres_fiscaux_dossier, ca3_societe (fondue dans declarations_fiscales) et estimations_is_societe (fondue dans estimations_is). »

### `tables-de-la-base.md`

- l. 125 [(décision de Claude)] : « et leurs sociétés clientes ; » → « et leurs sociétés clientes et, pour les seules tables des échanges, ses liens terminés (décision de Claude) ; »

### `vitesse-et-tables-de-totaux.md`

- l. 18 [sans marque] : « `lignes_a_lettrer`, table de la société, ou du cabinet pour un dossier (ci-dessous » → « `lignes_a_lettrer`, table de la société (ci-dessous »
- l. 38 [(décision de Claude)] : « sur l'index de `suivis_pieces_cabinet` (lien, établissement, jour de la pièce, état), bornés au mois et aux dossiers montrés, un mois d'un exercice clos à la naissance du lien ou de la déclaration comptant toutes ses pièces « Traitée », sans ligne de suivi » → « sur l'index de `suivis_pieces_cabinet` (établissement, jour de la pièce, état), une ligne par pièce quel que soit le comptable, bornés au mois et aux dossiers montrés, un mois d'un exercice clos à la naissance du premier lien ou de la première déclaration de la société comptant toutes ses pièces « Traitée », sans ligne de suivi (décision de Claude) »
- l. 39 [sans marque] : « jamais dans le panneau de l'établissement ; dans « Mon cabinet » d'un client lié, par le lien actif, seul son total par mission et par mois, jamais par membre (décision de Claude, option recommandée) ; le budget » → « jamais par le client ; le budget »
- l. 42 [(décision de Claude)] : « production d'un dossier (décision de Claude) : déclarations qui attendent un geste » → « travail d'un dossier (décision de Claude) : CA3 d'un client qui attendent un geste, lues par le lien, » ; puis « dans `soldes_comptes_dossier_jour` ou, par le lien actif, dans `soldes_comptes_jour`, sur (dossier ou établissement, exercice, compte) » → « par le lien actif, dans `soldes_comptes_jour`, sur (établissement, exercice, compte) »
- l. 44 [(décision de Claude)] : ligne entière. Avant : « - demandes de documents et questions du dossier ouvertes, sur (societe_id, dossier_id, statut, echeance), les retards lus sur la date attendue, chaque demande du dossier portant son lien (`lien_id`) et l'unicité (societe_id, lien_id, id) que vise un dépôt (décision de Claude, option recommandée) ; de même pour celles d'une déclaration, sur (societe_id, lien_id, statut, echeance) ; ». Après : « demandes de documents et questions ouvertes, lignes de la société, sur (societe_id, statut, echeance), les retards lus sur la date attendue, le cabinet les lisant par ses liens actifs ; un dépôt vise sa demande par (societe_id, lien_id, demande_id) (décision de Claude, option recommandée) ; »
- l. 46 [(décision de Claude)] : « un dépôt vise sa demande par (cabinet_id, lien_id, demande_id) » → « un dépôt vise sa demande par (societe_id, lien_id, demande_id) »
- l. 47 [(décision de Claude)] : ligne entière. Avant : « - fils non lus, sur (societe_id, dossier_id, dernier_message_le) des fils ouverts, comparé à `lectures_fils` (fil, compte, dernier message lu, instant), une ligne par compte et par fil, de la société du compte qui lit, visant le fil par (societe_id, fil_id) pour un compte du cabinet, par (cabinet_id, lien_id, fil_id) et le lien par (societe_id, lien_id, cabinet_id) pour un compte de la société cliente, et, pour une déclaration, par (societe_id, fil_id), écrite ou mise à jour à l'ouverture du fil ; on compte des fils, jamais des messages (décision de Claude, option recommandée) ; ». Après : « fils non lus, sur (societe_id, dernier_message_le) des fils ouverts, comparé à `lectures_fils` (fil, compte, dernier message lu, instant), table de la société du fil, une ligne par compte et par fil, le compte visé par (societe_id, user_id) ou, pour un compte du cabinet, par (cabinet_id, user_id) avec le lien par (societe_id, lien_id, cabinet_id), écrite ou mise à jour à l'ouverture du fil ; on compte des fils, jamais des messages (décision de Claude, option recommandée) ; »
- l. 68 [sans marque] : « Comptabilité de la société et comptabilité d'un dossier du cabinet (décision de Claude) : » → « Comptabilité de la société, quel que soit qui la tient (décision de Claude) : »
- l. 70 [sans marque] : ligne entière. Avant : « - `soldes_comptes_dossier_jour` (établissement de facturation du dossier, dossier visé par (societe_id, dossier_id), exercice, compte, compte auxiliaire, jour) : de même pour un dossier ; le changement de l'établissement de facturation du dossier y déplace ses lignes dans sa transaction ; ». Après : « aucune table de soldes à part pour un comptable : le cabinet lit `soldes_comptes_jour` de la société par le lien actif ; »
- l. 71 [sans marque] : « opérations à affecter, de la société comme d'un dossier, se comptent » → « opérations à affecter de la société se comptent » ; puis « filtré par la société ou par le dossier ; » → « filtré par la société ; »
- l. 72 [sans marque] : « (table de la société, ou du cabinet pour un dossier, `BelongsToSociete`, sans établissement, le dossier visé par (societe_id, dossier_id), contrôlée » → « (table de la société, `BelongsToSociete`, sans établissement, contrôlée »
- l. 73 [sans marque] : « sur (societe_id, journal, date) ou (societe_id, dossier_id, journal, date) » → « sur (societe_id, journal, date) »
- l. 97 [(décision de Claude)] : retirer « , hors celle d'une pièce jointe que la société met dans un échange du dossier de son cabinet, seule à la compter »

### `outillage.md`

- l. 59 [(décision de Claude)] : « « Échéances d'un dossier » » → « « Échéances de la société » » ; puis « pour chaque déclaration d'un dossier ou de la société » → « pour chaque déclaration de la société »

### `connexion-et-securite.md`

- l. 47 [(décision de Claude)] : « lien avec un cabinet) » → « choix du comptable de la société) » ; puis marque (décision de Claude) écrite après le texte nouveau

### `emails-audit-fichiers.md`

- l. 15 [sans marque] : retirer « , hors l'avis d'un échange de l'expert-comptable déclaré (ci-dessous, « L'e-mail d'un échange entre le comptable et la société ») »
- l. 33 [sans marque] : «  ; celui de l'expert-comptable déclaré est un avis de PILIQI aux comptes de la société, dans les plafonds de la société (voir » → «  ; pour l'un et l'autre comptable, c'est un avis de PILIQI aux comptes de la société (voir »
- l. 91 [(décision de Claude)] : « de la société ou d'un dossier du cabinet » → « de la société ou, pour « Recettes et dépenses », par son comptable »

## (g) Écrans de la maquette touchés, à redessiner ensuite

**Espace de la société : les mêmes écrans avec un cabinet lié, avec un expert-comptable déclaré, ou sans comptable.**
- « Mon expert-comptable » (partie `societe/cabinet-comptable`) est une seule page. Elle remplace « Mon cabinet » et l'ancienne « Mon expert-comptable ». On y fait :
  - désigner un cabinet ou déclarer un expert-comptable ;
  - régler les partages ;
  - signer la lettre de mission d'un cabinet lié ;
  - mettre fin.
  
  `societe/vue-d-ensemble` (« Vue d'ensemble (Mon cabinet) ») se retire : ses lignes vont sur les pages de la société.
- « Échanges » est une nouvelle page de la société, la même pour les deux comptables. Chaque message est signé de son auteur. Les échanges des comptables précédents y restent.
- `societe/bonjour` (expert-comptable déclaré) : on ajoute « échéances passées sans dépôt ».
- `societe/tenue-de-l-exercice` montre trois tenues : « Tenue dans PILIQI », « Tenue par mon expert-comptable » et « Tenue hors de PILIQI ».
- `societe/tva`, `societe/declaration-ca3` : la même CA3 préparée par l'un ou l'autre comptable. On y montre « Télétransmise » seulement pour un cabinet lié, et plus aucune « copie ».
- `societe/impots-et-taxes` : les échéances de la société, avec ou sans comptable, et l'estimation de l'impôt « de [auteur] ».
- `societe/controles`, `societe/ecritures`, `societe/comptes`, `societe/banque`, `societe/lettrage`, `societe/cloture-de-l-exercice`, `societe/fichier-des-ecritures` : chaque mention « remis par le cabinet » ou « Tenue par mon cabinet » se retire, et l'auteur de chaque écriture se montre.
- « Recettes et dépenses » d'une société à la déclaration contrôlée devient une page de la société, commune aux deux comptables.

**Vague C : écrans de l'espace du cabinet qui deviennent communs.** Ce sont les écrans de la société ci-dessus, ouverts par le lien, que l'expert-comptable déclaré ouvre déjà dans la société :
- `cabinet/ecritures`, `cabinet/comptes`, `cabinet/banque`, `cabinet/bilan-d-ouverture`, `cabinet/pieces` ;
- `cabinet/recettes-et-depenses`, `cabinet/declaration` (2035), `cabinet/echanges` ;
- `cabinet/controles` : la clôture devient `societe/cloture-de-l-exercice`, la révision reste au cabinet ;
- « Paie et DSN » et « Juridique » du dossier sont les écrans « Rémunérations » et « Associés et dividendes » de la société.

Restent propres au cabinet :
- `cabinet/fiche` et `cabinet/synthese`, comme accueil du dossier ; dans `cabinet/fiche`, la tenue et les réglages fiscaux se lisent sur les pages de la société ;
- `cabinet/echeancier`, qui lit les échéances de la société ;
- `cabinet/mission` ;
- la révision et les visas ;
- `cabinet/conseil-et-is` : l'estimation de l'impôt y est une ligne de la société, et les notes de conseil y sont des pièces jointes d'un échange.

**Rattachement.**
- `images-module-15/N15.4-rattachement-au-cabinet.html` : le bandeau dira « Le cabinet voit et poursuit tout ce que votre expert-comptable a fait ; rien n'est copié. »
- `images-module-16/R16.5-ecritures-copie-au-rattachement` : l'écran se retire.

**Après la fin.**
- L'ancien cabinet garde, dans le dossier au lien terminé, l'onglet « Échanges » en lecture seule et ses outils internes. Il n'a plus aucun onglet de comptabilité.
- Côté société, rien ne change à l'écran : seul le nom du comptable actif change.

## (h) Une seule comptabilité

- **Tables de la comptabilité de la société** : les 21 tables passées au niveau Société dans la section (d), hors `formalites`, avec celles qui l'étaient déjà (`soldes_comptes_jour`, `operations_bancaires`, `comptes_bancaires_societe`, `lignes_a_lettrer`) et celles que le plan doit ajouter (comptes annuels, liasses, bilan d'ouverture, documentation). Il n'y en a pas d'autres. Le propriétaire, l'expert-comptable déclaré et le cabinet lié y écrivent, chacun selon la tenue de l'exercice et ses droits.
- **« Recettes et dépenses »** : sans le partage de la banque, le relevé que le comptable importe se range dans `releves_bancaires` de la société, marqué pour cet outil. Il ne nourrit ni la banque ni le rapprochement, et il ne compte pas dans la place de la société.
- **Les tables de comptabilité du cabinet** :
  - Celles qui ne font que doubler une table de la société se retirent : soldes, propositions, banque et réglages fiscaux du dossier.
  - Les autres passent à la société ; les contrôles de la révision restent au cabinet.
  - Aucune écriture d'un client n'est gardée chez le cabinet.
- **La tenue est un simple état de l'exercice**, une colonne de `exercices`. Elle dit qui saisit et qui clôture :
  - « Tenue dans PILIQI » : le propriétaire et le comptable ;
  - « Tenue par mon expert-comptable » : le comptable seul, cabinet lié ou expert-comptable déclaré ;
  - « Tenue hors de PILIQI » : personne ; c'est l'export des écritures de gestion.
  
  À la fin du lien ou de la déclaration, un exercice ouvert en « Tenue par mon expert-comptable » passe « Tenue dans PILIQI ». Aucune écriture ne bouge.
- **Ce que le cabinet garde pour lui, et pourquoi** :
  - sa révision : cycles, visas, contrôles, feuilles maîtresses avec les soldes copiés à chaque visa ;
  - la plaquette et l'attestation qu'il a signées ;
  - ses fichiers propres, dans `pieces_dossier` réduite ;
  - le temps passé, les honoraires, la vigilance et les lettres de mission ;
  - en lecture seule, les échanges de son lien.
  
  C'est son dossier de travail, qui prouve les diligences d'un professionnel inscrit (NP 2300, A9, déjà citée aux règles). Aucune obligation trouvée ne lui demande de garder une copie des écritures de son client : les soldes copiés au visa disent sur quoi il a travaillé.

**Exemple chiffré.**
- **Exercice 2027 (01/01 au 31/12/2027), « Tenue par mon expert-comptable ».**
  - Mme Durand, déclarée, saisit jusqu'au 10/09/2027. Cabinet A, rattaché, poursuit sur les mêmes lignes.
  - Le 15/03/2027, une facture de 1 200,00 € TTC (1 000,00 € HT + 200,00 € de TVA à 20 %) donne une seule écriture générée au journal des ventes :
    - 411 au débit : 1 200,00 ;
    - 706 au crédit : 1 000,00 ;
    - 44571 au crédit : 200,00.
    
    Avant, elle existait deux fois : l'écriture générée de la société et une « proposition » validée dans le dossier. Le FEC de la société et celui du dossier pouvaient alors différer.
  - Cabinet A clôture le 20/03/2028 et produit le FEC `123456789FEC20271231`. C'est celui de la société, et il ne se copie nulle part.
  - Il garde sa feuille maîtresse « Ventes » : 706 = 84 000,00 €, copié au visa du 15/03/2028.
- **Exercice 2028, « Tenue dans PILIQI »**, choisie par le propriétaire le 02/01/2028 à la création de l'exercice. Le propriétaire et Cabinet A y saisissent.
- **Le 01/07/2028, changement de comptable.** Le propriétaire met fin au lien de Cabinet A et déclare M. Martin.
  - L'exercice 2028 reste « Tenue dans PILIQI ».
  - M. Martin lit toutes les écritures de 2027 et de 2028, chacune avec son auteur : « Mme Durand, expert-comptable déclaré par la société », « Paul Roux, Cabinet A », ou le propriétaire.
  - Il clôture 2028 en mars 2029 et produit `123456789FEC20281231`.
  - Aucune écriture ne bouge. Cabinet A ne lit plus que les échanges de son lien, en lecture seule.

