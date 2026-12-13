# Étude de complétude · Partie 25 · Administration de l'éditeur

Faite le 13/12/2026, sans rien modifier, sur :
- la maquette de la branche `claude/sauvegarde-maquette-cahier`, commencée au commit 6d723084 (« Étude de la partie 24 ») ; pendant l'étude sont arrivés les commits ad598ed9 (partie 23 : cahiers 1, 2, 4 et 5) et b9eb0ef8 (partie 22 : écrans) :
  - ils ne touchent aucun écran ni aucun texte de l'éditeur cité ici ;
  - ils décalent les entrées du `cahier/4` citées (R8, R23, R25, R39) et L84 du `cahier/5` (l. 2511 à 2528) ; ils rendent `transmissions_propriete` « à changer » (uuid de son lien, C23.2), sans toucher `demandee_par` ; les numéros cités sont ceux de b9eb0ef8 ;
- les règles du dépôt, commencées au commit 32bc84a4 (parties 2 à 22 installées). Pendant l'étude sont arrivés les commits d1de5144 (règles de la partie 23 ; `isolation-et-lectures.md` partagé, fichier nouveau `isolation-espace-de-la-societe.md`) et 891848cd (« Révoquer tous les jetons ») :
  - ils ne changent aucune décision de cette étude ;
  - ils décalent les lignes citées de `isolation-et-lectures.md` (l'éditeur, l. 116 → l. 69), `comptes-et-equipe.md` (+1 après la l. 93), `connexion-et-securite.md` (+1 après les l. 41 et 46), `caisse-et-clotures.md` (+1 après la l. 138), `developpement.md` (+5 après la l. 109, +1 après la l. 131), `donnees-personnelles.md` (+1 après les l. 38 et 41), `emails-audit-fichiers.md` (+1 après la l. 41), `paiements-et-avoirs.md` (+1 après les l. 19, 38 et 105) ; les numéros cités sont ceux de 891848cd, vérifiés sur chaque ancre citée ;
  - les tailles de la section 6 sont mesurées à 891848cd.
- Les lignes de l'étude 23 sont installées ; celles de l'étude 24 ne le sont pas encore : son étude fait foi là où les règles se taisent (option a de ses questions), sauf Q24.1, Q24.4 et Q24.5, ouvertes pour le code. Q16.1, Q16.2, Q17.7, Q18.2, Q18.4, C19.12, Q22.1, Q23.1 et Q23.6 à Q23.12 restent ouvertes : rien n'est bâti ici sur leur option a.

Le plan à 26 modules (module 25, « Administration de l'éditeur », lot L84, étape 13 de la feuille de route) est lu sur la branche `claude/sauvegarde-modules-etapes` (commit 4b7c5f4d), qui seule le porte, l. 3686 à 3784, avec sa liste « Écrans à créer » (connexion de l'éditeur ; tableau de bord (statistiques) ; sociétés, fiche d'une société ; établissements ; comptes ; abonnements et factures ; une page par procédure ; récupération ; ouvertures en cours ; journal de l'éditeur ; journaux système ; attestations ; et, dans l'espace de la société, « Assistance de PILIQI »). C'est le cas aussi :
- de ses six tables `operateurs_editeur`, `journal_editeur`, `ouvertures_editeur`, `recuperations_propriete`, `journaux_systeme`, `attestations_editeur`, décrites au `cahier/2` de la branche et absentes du `cahier/2` courant ;
- de AD1 (« Accès de l'éditeur aux données »), au `cahier/4` de la branche (l. 2247 à 2290), absent du `cahier/4` courant.

Le `cahier/2` courant n'a aucune table de l'éditeur. Il a déjà, pour cette partie : `societes` (statut actif, suspendue, resiliee, revoquee, sans motif de suspension), `etablissements` (statut, `suspendu_le`, déclencheur `etablissements_cede_ne_se_rouvre_pas`), `codes_confirmation`, `pieces_verification`, `transmissions_propriete`, `violations_signalees` (par société), `users`.

Lu pour l'étude :

- `CLAUDE.md` ; `.claude/feuille-de-route.md` (étape 13, l. 28).
- Les règles :
  - par passages : `isolation-et-lectures.md` (l. 46 à 86), `inscription-et-verification.md` (l. 25 à 34, 45 à 57), `donnees-personnelles.md` (l. 36, 41, 50), `outillage.md` (l. 27, 28, 46, 54), `societe-et-etablissements.md` (l. 18 à 27), `comptes-et-equipe.md` (l. 26, 65, 91 à 102), `connexion-et-securite.md` (l. 31 à 51, 79, 80), `developpement.md` (l. 37 à 40, 120 à 136), `emails-audit-fichiers.md` (l. 35 à 46, 98 à 112), `caisse-et-clotures.md` (l. 30, 77, 88 à 92, 115, 141, 142, 144 à 148), `paiements-et-avoirs.md` (l. 106), `cabinets.md` (l. 34) ; la taille de chacun.
- `cahier/1` : § 31, ENF-08, ENF-11, ENF-14, ENF-16.
- `cahier/2` : `0-index.md`, `transmissions_propriete.md`, `violations_signalees.md`, `societes.md`, `etablissements.md` ; sur la branche, les six tables du plan.
- `cahier/4` : S17 (l. 403), R8 (l. 2318), R23 (l. 2784), R25 (l. 2896), R39 (l. 3445), l. 9255 et 9478 (journal de l'éditeur) ; AD1 de la branche.
- `cahier/5` : 2.6 (l. 186 à 194), L84 (l. 2511 à 2528).
- `cahier/8` : les lignes de `RegistreDesOperateurs`, `config/editeur.php` et des commandes `editeur:*`.
- `cahier/9-site-public` : `idees-des-pages.md` (§ 7, idées 98 à 111, l. 667), `pages-legales.md` (CG12).
- `PARTIES-ET-ECRANS.md` : l. 33 et l. 453 (la partie 25 n'a aucun écran rangé), l. 508 (K6).
- Les études : 24 en entier, comme modèle ; 23 (en-tête) ; 22 (IL22.5) ; 21 (D3, D6, IL21.4 à IL21.6) ; 2 (D6, l. 884 ; K6, l. 962) ; 13 (M13.19, F13.14) ; 3 (F3.10), par leurs passages sur l'éditeur (grep).
- Le code existant (`/home/user/piliqiediteur`, commit 32bc84a4, que les deux commits de règles ne touchent pas) :
  - `app/Console/Commands/Editeur/` : seize commandes et la classe `ProcedureDeLEditeur` ;
  - `app/Domain/Tenancy/Services/RegistreDesOperateurs.php`, `app/Domain/Tenancy/Support/InterventionDeLEditeur.php`, `config/editeur.php` ;
  - les actions `AnnulerCessionAction`, `RetirerUnTicketZNonSigneAction`, `RevoquerSocieteAction`, `CorrigerSirenAction`, `LibererUnSiretSaisiParErreurAction`, `LibererLeSiretAction`, `CorrigerLeTerritoireAction`, `ChangerFinExerciceAction`, `CloreLInscriptionAction`, `EnvoyerCodeDeConfirmationAction`, `ExaminerSirenAction` et leurs messages ; `MotifCode` ; `AlerteEditeur` ; `JournalAudit` ;
  - `tests/Feature/Editeur/` (huit fichiers) ; aucune route ni aucun panneau de l'éditeur (panneaux App, Cabinet, Societe).
- Le code de la maquette : `app-m1.js` (l. 1060 à 1112, journal d'audit de la société) ; `app-cabr2.js` (l. 304) ; aucun espace de l'éditeur.
- Les images :
  - vues : `en-cours/images-module-2/K6-code-procedure-editeur-clair-1280.webp`, `en-cours/images-module-2/S1-societe-suspendue-clair-1280.webp`, `en-cours/images-module-2b/N13-aide-et-contact-recuperation-clair-1280.webp`, `en-cours/images-module-2b/D6-2fa-plus-de-code-proprietaire-clair-1280.webp`, `modeles/ecrans/societe/102-journal-d-audit.webp` ;
  - par le texte de leur page HTML : `en-cours/images-module-06/N6.7-attestation-a-signer.html` ;
  - non ouvertes, citées seulement comme image « Tel qu'il est » : `en-cours/images-module-2/S2-societe-resiliee-clair-1280.webp` (vue par l'étude 24), `en-cours/images-module-1/A-etablissements-clair-1280.png`, `modeles/ecrans/societe/075-bonjour-j-morel.webp`, `modeles/ecrans/cabinet/209-cabinet-exemple.webp`, `modeles/ecrans/cabinet/215-journal-d-audit.webp`, `modeles/ecrans/cabinet/221-journal-d-audit.webp`.
- Les textes de droit et les guides de la section 8, lus le 13/12/2026, chacun avec ce qui n'en est lu qu'en résumé.

Décisions de l'éditeur appliquées :

- Écrans :
  - les écrans de la société et des établissements tirés de la maquette unique se gardent tels quels, complétés seulement de ce qu'une règle exige, à leur style, sans rien retirer ni changer d'autre (13/12/2026) ;
  - les écrans de l'espace du cabinet se modernisent (10/12/2026) ;
  - les écrans nouveaux, dont tout l'espace de l'éditeur, se dessinent au style nouveau de `ecrans.md` (09/12/2026) ; chaque image est acceptée sauf refus de l'éditeur (13/12/2026) ;
  - un écran existant complété donne son image « Tel qu'il est » et la liste précise de ce qui change (13/12/2026) ;
  - les pages du site public se proposent en idées numérotées, acceptées une à une (09/12/2026) : la page « Sécurité et données » est en section 10, sans rien décider.
- PILIQI ne fait aucune opération de banque ; une facture émise ne change plus jamais ; rien ne se supprime (12/12/2026) : ni une société, ni un établissement, ni une ligne d'un journal ; seuls s'effacent, à leur terme, les éléments de la liste des effacements.
- Lecture seule d'une société suspendue, résiliée ou révoquée, et obligations qui survivent (10/12/2026, `societe-et-etablissements.md`, l. 18 à 21) ; une réouverture ne lève jamais une suspension de l'éditeur (l. 22).
- On dit « établissement », jamais « magasin » (07/12/2026) ; le mot ne paraît ici que dans les messages du code cités pour être réécrits (F25.2).
- L'isolation des sociétés et des établissements est stricte : chaque lecture de l'éditeur hors portée est écrite (IL25.1 à IL25.12) ; chaque ligne se désigne par son uuid ; aucune procédure ne dit à une société l'identité d'une autre.
- Chaque service extérieur se soumet à l'éditeur, un par un, avant le code (`outillage.md`, l. 27 et 28) : un outil extérieur d'administration, de surveillance ou de statistiques en est (Q25.7) ; sa question reste ouverte pour le code ; l'option a ne vaut que pour les images.
- L'éditeur n'a jamais à répondre : chaque question porte une option a recommandée, la plus sûre, qui s'applique sans réponse ; elle ne remplace jamais une décision écrite (13/12/2026) : Q25.10 oppose deux décisions écrites et reste ouverte.

Repères utilisés :

- M25.1 à M25.42 : manques.
- D1 à D9 : décisions de droit de cette étude, à numéroter dans `cahier/4` par le coordinateur.
- Q25.1 à Q25.10 : questions à l'éditeur.
- Écrans :
  - E25.1 à E25.9 : écrans existants de la société, des établissements ou d'une étude acceptée, complétés ;
  - R25.1 et R25.2 : écrans du cabinet, à moderniser ;
  - N25.1 à N25.20 : écrans nouveaux ;
  - F25.1 à F25.11 : défauts ;
  - EM25.1 à EM25.12 : e-mails ; « Courrier 1 » : le courrier recommandé de la récupération et du transfert.
- IL25.1 à IL25.12 : lignes d'isolation à écrire ; LR25.1 à LR25.12 : lignes de règle à écrire.
- C25.1 à C25.13 : contradictions.
- [S1] à [S12] : sources (section 8).
- PC25.1 à PC25.3, CS25.1 à CS25.4, CG25.1 à CG25.4, ML25.1, CT25.1 : phrases pour les pages légales (section 9) ; SE25.1 à SE25.8 : idées pour la page « Sécurité et données » (section 10).
- Repères d'autres textes : « cahier/4 · S17 » est une entrée existante ; « D6 de l'étude de la partie 21 » est un repère d'une autre étude ; « AD1 du plan » est de la branche, absent du `cahier/4` courant ; « idée 103 » est un numéro de `cahier/9-site-public/idees-des-pages.md`.

Vocabulaire :

- L'« espace de l'éditeur » est la partie de PILIQI, à son adresse propre, où travaillent les opérateurs ; aucune société ni aucun cabinet n'y entre.
- Un « opérateur » est une personne qui agit pour l'éditeur, avec son compte d'opérateur ; l'« administrateur de l'éditeur » est un opérateur qui gère aussi les opérateurs. Ni l'un ni l'autre n'est un compte d'une société.
- Une « procédure » est un acte exceptionnel de l'éditeur sur une société ou un établissement (les commandes `editeur:*` et celles de cette partie) ; un « geste à deux » est une procédure qu'un opérateur prépare et qu'un autre approuve.
- Le « journal de l'éditeur » est le journal, à part, de tous les actes de l'éditeur ; le « journal d'audit » reste celui de chaque société.
- Une « ouverture » est l'accès explicite, en lecture seule et limité dans le temps, de l'éditeur aux données métier d'une société ou d'un établissement.
- La « récupération » rend au propriétaire l'accès à son compte ; le « transfert forcé » donne la propriété à un autre compte ; l'« opposition » les arrête dans les sept jours qui suivent la saisie du code.
- « Suspendue par l'éditeur » est la suspension que l'éditeur décide, par opposition à « suspendue pour impayé » (étude 24).

Ce que couvre la partie 25, et où c'est défini :

| Sujet | Définition lue | Ce qu'elle en dit |
|---|---|---|
| Objet | Feuille de route, étape 13 (l. 28) ; plan, module 25, l. 3686 à 3700 | Comptes distincts de ceux des sociétés, opérateurs authentifiés ; sociétés, établissements, utilisateurs, abonnements, suspension (société ou établissement) ; écrans des procédures exceptionnelles reprises des commandes `editeur:*` ; récupération et transfert de propriété forcé (justificatif, code reçu par courrier recommandé à l'adresse officielle, opposition de 7 jours) ; statistiques, journaux système ; accès aux données d'un établissement seulement explicite et audité |
| Lot | `cahier/5`, L84 (l. 2511 à 2528) | Les écrans de l'éditeur ; « Entrée » : la lecture de l'éditeur ajoutée à `isolation-et-lectures.md` avant le code, les tables de l'éditeur écrites au `cahier/2` ; « Attend l'écran de la maquette : administration de l'éditeur (S139) » |
| Accès explicite et audité | `developpement.md`, l. 127 ; `cahier/1`, ENF-16 | « l'éditeur n'accède aux données métier d'une société que par un moyen explicite et audité » |
| Lecture de l'éditeur hors portée | `isolation-et-lectures.md`, l. 69 | « Éditeur : l'examen exceptionnel d'un SIREN. » |
| Journal de l'éditeur | `donnees-personnelles.md`, l. 36 et 50 ; `paiements-et-avoirs.md`, l. 106 ; `outillage.md`, l. 54 ; `cahier/4`, l. 9255 et 9478 | Transmissions, départ, notes de violation, référentiels : « au journal de l'éditeur » |
| Procédures existantes | Code (seize commandes) ; `societe-et-etablissements.md`, l. 27 ; `inscription-et-verification.md`, l. 45 à 47, 56 ; `caisse-et-clotures.md`, l. 77, 88 à 92, 141 | Clôture d'une inscription, pièces, courriers, révocation, SIRET, territoire, Ordre, SIREN, fin d'exercice, cession, ticket Z ; deux opérateurs pour cinq d'entre elles |
| Récupération | `connexion-et-securite.md`, l. 33, 37, 51, 79 | Le propriétaire qui a tout perdu passe par la procédure de récupération de l'éditeur, par courrier recommandé au siège |
| Transmission | `comptes-et-equipe.md`, l. 96 à 102 | Seul le propriétaire transmet, à un administrateur actif ; signature des attestations |
| Suspension, lecture seule | `societe-et-etablissements.md`, l. 18 à 22 | Lecture seule ; obligations qui survivent ; levée par l'éditeur seul |
| Attestation | `caisse-et-clotures.md`, l. 144 à 148 ; `cahier/4` · S17 | Une par établissement ; « caisse sécurisée » ; volet 2 signé par le représentant légal |
| Violation | `developpement.md`, l. 135 et 136 ; `donnees-personnelles.md`, l. 41 | Procédure de l'éditeur : registre, CNIL en 72 heures, sociétés en 24 heures |
| Responsable ou sous-traitant | `comptes-et-equipe.md`, l. 26 | L'éditeur, responsable des comptes, de la connexion, de la vérification et de leur journal ; sous-traitant pour l'activité |
| Abonnements | Étude 24 (M24.6, M24.17, M24.37, E24.2) | Avoir de PILIQI, virement reçu, vue du mois, « Suspendue par l'éditeur » : laissés à cette partie |
| Partie 26 (« Écrans communs et finition ») | `PARTIES-ET-ECRANS.md`, l. 34 ; plan, module 25, « Écrans à créer » | Ce que cette partie lui impose : l'espace de l'éditeur n'entre jamais dans la démonstration publique (`build.py --publique`, contrôle du module 26) ; « Page introuvable. », la session fermée, le bandeau de la lecture seule, la cloche et l'« À faire » valent aussi pour les écrans de cette partie ; rien d'autre |

## 1. En bref

- **Rien de l'espace de l'éditeur n'existe ; ses procédures existent en commandes, avec des opérateurs tirés d'une liste de l'environnement ; quatre règles s'appuient sur un journal de l'éditeur qui n'existe pas.**
  - Ce qui existe :
    - seize commandes `editeur:*` et leurs actions, deux opérateurs pour cinq d'entre elles, la justification et la pièce (`InterventionDeLEditeur`), l'inscription des actes au journal d'audit de la société, la page du code d'un courrier (K6) ;
    - les règles de la lecture seule et de la suspension (`societe-et-etablissements.md`, l. 18 à 22), de l'accès explicite et audité (`developpement.md`, l. 127), de la procédure de violation (l. 135), de l'attestation (`caisse-et-clotures.md`, l. 144 à 148) ;
    - dans la maquette, K6, S1, N13, D6, 102 et le journal d'audit de `app-m1.js` ; aucun écran rangé (`PARTIES-ET-ECRANS.md`, l. 453).
  - Ce qui manque : les comptes des opérateurs, le journal de l'éditeur, l'accès aux données, la récupération et le transfert forcé, la suspension par l'éditeur, les statistiques et journaux du système, l'attestation délivrée, et tous les écrans : un fichier nouveau `administration-de-l-editeur.md` (LR25.1).
  - Le plan (module 25) est repris, corrigé sur sept points : clés composées et chaîne du journal (F25.4), pièces chiffrées au lieu d'une empreinte (F25.5), transfert forcé hors de la transmission actuelle (F25.8), durée des journaux du système sans le décret n° 2021-1362 (F25.9), attestation par version majeure (F25.10), ouverture au niveau de la société (C25.10), réquisition cachée seulement sur interdiction expresse (C25.9) ; AD1 est remplacé par D3.
- **Manques : 42** (section 3) :
  - 27 de droit (comptes des opérateurs, journal, accès aux données, récupération et transfert, suspension, statistiques et journaux, attestation, procédures à l'écran, violations, NIS 2 et sécurité) ;
  - 7 besoins (propriétaire, administrateur, responsable et vendeur, cabinet et expert-comptable déclaré, opérateur, administrateur de l'éditeur, facturation laissée par l'étude 24) ;
  - 1 d'écrans et d'états, avec le tableau des états de onze objets ;
  - 3 d'isolation, qui couvrent douze lectures nouvelles ;
  - 1 de vitesse, avec son tableau ;
  - 3 pour le lot du code : ce que L84 écrit, treize tables corrigées ou nouvelles, ce qui se reprend du code et les tests.
- **Neuf décisions de droit (section 4)** :
  - D1 : des comptes d'opérateurs individuels, à part, double authentification sans SMS, sessions de 15 minutes sans geste et 8 heures au plus, deux rôles, deux personnes pour chaque geste grave, chacune dans sa session ; une commande du serveur crée les deux premiers comptes ; le dernier administrateur n'est jamais désactivé d'office. Sources : RGPD, art. 28, § 3, b, 29, 32 [S1] ; ANSSI PA-022 [S3] et PG-078 [S4].
  - D2 : le journal de l'éditeur, en ajout seul, chaîné ; dix ans, trois ans, un an selon la nature ; à la société, la nature, la date et la catégorie du motif, jamais l'opérateur ni la pièce. Sources : CNIL, délibération n° 2021-122 [S2] ; RGPD, art. 28, § 3, h [S1].
  - D3 : l'accès aux données par une ouverture (demande du propriétaire, incident sous instruction écrite, réquisition), en lecture seule, 24 heures au plus, chaque page inscrite, jamais les secrets ; la réquisition cachée seulement sur interdiction expresse de l'autorité. Sources : RGPD, art. 28, § 3, a, et 29 [S1] ; Code de procédure pénale, art. 11 et 60-1 [S9].
  - D4 : récupération et transfert forcé : demande avec justificatif, courrier au représentant légal, code, sept jours d'opposition du propriétaire et des administrateurs, deux opérateurs. Sources : feuille de route ; ANSSI PG-078, R30 [S4].
  - D5 : suspension par l'éditeur d'une société ou d'un établissement : motifs d'une liste fermée, mise en demeure de huit jours sauf urgence, notifiée le jour même, levée par l'éditeur seul. Sources : Code civil, art. 1219 et 1220 [S10].
  - D6 : statistiques en nombres du site, sans montant ni société, lus dans les totaux de la veille et les index d'état, jamais dans les documents ; journaux du système sans donnée personnelle, un an. Sources : RGPD, art. 28, § 10 [S1] ; CNIL, § 8 [S2].
  - D7 : l'attestation par établissement et par version majeure, au nom du représentant légal de l'éditeur, avec la date d'acquisition. Sources : BOFiP, § 370, 375, 380 [S8].
  - D8 : adresse, liste d'adresses IP, en-têtes, limites et alertes de l'espace ; NIS 2 non applicable à un éditeur sous les seuils, loi française non adoptée. Sources : directive (UE) 2022/2555 [S5] ; presse [S6] ; INSEE [S7] ; ANSSI [S3].
  - D9 : les procédures à l'écran par leurs actions, messages sans commande, aucune société n'apprend l'autre, le ticket Z retiré gardé au journal des événements, le registre des violations. Sources : BOFiP, § 90, 130, 140 [S8] ; RGPD, art. 33 [S1].
- **Dix questions (section 5), option a par défaut** :
  - Q25.1 : l'application d'authentification maintenant, une clé de sécurité à la production.
  - Q25.2 : un sous-domaine et une liste d'adresses IP, sans service extérieur.
  - Q25.3 : deux personnes toujours ; une seconde personne de confiance, compte limité à l'approbation.
  - Q25.4 : la réquisition cachée seulement sur interdiction expresse et écrite, jusqu'à son terme.
  - Q25.5 : dix ans pour les actes, trois ans pour les pages lues, un an pour les connexions.
  - Q25.6 : mise en demeure de huit jours avant une suspension, sauf urgence.
  - Q25.7 : aucun outil extérieur d'administration, de surveillance ou de statistiques ; **reste ouverte pour le code ; l'option a ne vaut que pour les images**.
  - Q25.8 : la propriété d'un transfert forcé au compte que désigne le représentant légal, administrateur actif ou compte nouveau.
  - Q25.9 : la fiche d'une société sans aucune donnée d'activité.
  - Q25.10 : l'annulation d'une cession gardée, la règle « ne se rouvre jamais » complétée ; **reste ouverte** (deux décisions écrites se contredisent, C25.3) ; l'option a ne vaut que pour les images.
- **Écrans (section 6)** :
  - à compléter : E25.1 à E25.9 (journal d'audit, société suspendue par l'éditeur, société révoquée, « Plus d'application ni de code », « Aide et contact », page du code, établissements, « À faire », attestation) ; images vues : K6, S1 (module 2), N13, D6 (module 2 b), 102 (société) ; N6.7 par le texte de sa page ; non ouvertes, citées « Tel qu'il est » : S2 (vue par l'étude 24), A-etablissements, 075 ;
  - à moderniser : R25.1 (journaux du cabinet, 215 et 221, non ouvertes) et R25.2 (menu du cabinet, 209, non ouverte) ;
  - nouveaux : N25.1 à N25.20 (connexion de l'opérateur, tableau de bord, sociétés, fiche d'une société et d'un compte, modèle d'une procédure, approbation, les procédures une par une, récupérations, suspension, ouvertures, journal de l'éditeur, journaux du système, opérateurs, attestations, abonnements, violations et demandes, statistiques ; côté société, « Assistance de PILIQI » et l'opposition) ;
  - e-mails : EM25.1 à EM25.12 et le courrier recommandé ;
  - défauts : F25.1 à F25.11, dont F25.1 (le texte de D6), F25.2 (messages qui nomment des commandes ou disent « magasin »), F25.3 (« Garde unique `web` »).
- **Contradictions : 13** (section 7), dont C25.3 (annulation d'une cession, ouverte), C25.4 (transfert forcé et transmission), C25.9 (réquisition) et C25.12 (table des statistiques et tables de totaux d'établissement).
- **Parité** : ni le cabinet lié ni l'expert-comptable déclaré n'ont de geste auprès de l'éditeur pour le client ; ils voient sa suspension, jamais son motif ni ses ouvertures ; le cabinet, pour son propre espace, a ce qu'a toute société (2.1).
- **Isolation** : douze lectures hors portée (IL25.1 à IL25.12), toutes dans le fichier nouveau ; la l. 69 de `isolation-et-lectures.md` devient un renvoi ; la fiche d'une société ne lit aucune table d'activité ; une révocation, une libération de SIRET ou une correction de SIREN ne disent à aucune société l'identité de l'autre ; la demande de récupération répond de même, SIREN inscrit ou non.
- **Vitesse** : recherche par SIREN et SIRET sur leurs unicités, par dénomination sur un index trigramme à ajouter, par adresse e-mail sur un index à ajouter ; files et journaux sur des index partiels ; statistiques sur une ligne par jour ; tables absentes du `cahier/2` courant.
- **Taille des règles** : le fichier nouveau `administration-de-l-editeur.md` fait 12 394 caractères ; `societe-et-etablissements.md` atteint 39 754 (39 777 avec LR24.3), sans place pour une autre ligne ; `isolation-et-lectures.md`, partagé, 20 042 ; aucun fichier ne dépasse 40 000.
- **Incertain** :
  - le décret n° 2021-1362, cité par le plan, n'est pas lu (page de contrôle), ni la LCEN après la loi SREN : PILIQI n'est probablement pas un hébergeur au sens de son article 6 ; l'année des journaux du système repose sur la CNIL (D6, F25.9) ;
  - l'article 11 du Code de procédure pénale tient-il au secret une entreprise requise, ou seule une interdiction expresse le fait-elle (D3, Q25.4) ;
  - la loi française de transposition de NIS 2 n'est connue que par la presse, et la recommandation 2003/361/CE n'est pas lue : le seuil de la petite entreprise est cité de mémoire (D8) ;
  - le droit de communication du Livre des procédures fiscales n'est pas lu (D3) ;
  - le retrait d'un ticket Z non signé, même son contenu gardé au journal des événements, reste à faire confirmer au regard du BOFiP, § 90 à 140 (D9) ;
  - la date de la validation comme date d'acquisition d'un logiciel en ligne, et le modèle présigné hors d'un « achat physique », sont à confirmer (D7) ;
  - les durées de D1 (15 minutes, 8 heures, 90 jours) et de D2 (trois ans pour les pages lues) sont des choix, ni la CNIL ni l'ANSSI n'en fixant de chiffre.

## 2. Ce qui est complet

### 2.1 Où chacun lit et agit : le cabinet lié et l'expert-comptable déclaré, geste par geste

L'espace de l'éditeur n'est ouvert qu'aux opérateurs de l'éditeur : aucun compte d'une société ni d'un cabinet n'y entre. Ce que le cabinet lié et l'expert-comptable déclaré voient des actes de l'éditeur est ce qu'en voit la société, à leur place, et jamais plus. Un cabinet est aussi une société : pour son propre espace, il a les mêmes écrans et les mêmes droits que toute société (« Assistance de PILIQI », journal du cabinet, opposition à une récupération).

| Geste | Cabinet lié : où | Expert-comptable déclaré : où | Condition | Règle | Maquette | Écart |
|---|---|---|---|---|---|---|
| Voir qu'un client est suspendu par l'éditeur, en lecture seule | Liste des clients et dossier du client, pastille « Suspendue » | Espace de la société, bandeau de la lecture seule | Lien actif | `cabinets.md`, l. 34 ; `societe-et-etablissements.md`, l. 18 à 21 | S1 (module 2) | Le motif n'y paraît pas (D5) ; aucun |
| Lire le motif d'une suspension du client | Jamais | Jamais | — | D5 : le motif est dit au propriétaire et aux administrateurs de tous les établissements | Rien | À écrire (LR25.1) |
| Lire au journal d'audit de la société un acte de l'éditeur | Jamais (le journal d'audit est au propriétaire seul) | Jamais | — | `emails-audit-fichiers.md`, l. 36 | 102 | Aucun |
| Lire au journal du cabinet un acte de l'éditeur sur le cabinet (contrôle du code d'activité, vérification de l'inscription à l'Ordre, révocation) | Propriétaire du cabinet, journal du cabinet | Sans objet | — | `emails-audit-fichiers.md`, l. 39 | 215, `app-cabr2.js`, l. 304 | Le bloc « Intervention de l'éditeur » manque (R25.1) |
| Demander, voir ou fermer une ouverture de l'éditeur sur les données du client | Jamais | Jamais | — | D3 : seul le propriétaire de la société l'ouvre et la ferme | Rien | À écrire (LR25.1) |
| Être prévenu d'une ouverture en cours chez le client | Jamais | Jamais | — | D3 : l'ouverture ne se dit qu'à la société | Rien | Aucun |
| Ouvrir l'accès de l'éditeur à l'espace de son propre cabinet | Propriétaire du cabinet, « Assistance de PILIQI » | Sans objet | Le cabinet est une société | D3 | Rien | R25.2 |
| S'opposer à la récupération du compte du propriétaire du client | Jamais | Jamais | — | D4 : seuls le propriétaire et les administrateurs de la société s'opposent | Rien | À écrire (LR25.1) |
| S'opposer à la récupération du compte du propriétaire de son propre cabinet | Propriétaire et administrateurs du cabinet | Sans objet | Le cabinet est une société | D4 | Rien | R25.2 |
| Transmettre à l'éditeur une demande d'une personne ou être prévenu d'une violation | Selon l'étude 21 (D3, D6) | Selon l'étude 21 | — | `donnees-personnelles.md`, l. 36 et 41 | Étude 21 (IL21.5, IL21.6) | Aucun ici |

Aucun geste de la partie ne rompt la parité : ni le cabinet lié ni l'expert-comptable déclaré n'ont de geste auprès de l'éditeur pour le compte du client.

### 2.2 Ce que les règles, le code et la maquette tiennent déjà

| Point | Règle | Code existant (commit 32bc84a4) | Maquette | Ce qui manque |
|---|---|---|---|---|
| L'éditeur n'accède aux données métier d'une société que par un moyen explicite et audité | `developpement.md`, l. 127 ; `cahier/1`, ENF-16 | Rien | Rien | Le moyen lui-même (D3) |
| Seule lecture de l'éditeur hors portée : l'examen exceptionnel d'un SIREN | `isolation-et-lectures.md`, l. 69 | `ExaminerSirenAction` | Rien | Toutes les autres lectures de l'éditeur (IL25.1 à IL25.12) |
| Procédures exceptionnelles de l'éditeur, deux opérateurs pour les plus graves, justification, pièce | Feuille de route, étape 13 ; `societe-et-etablissements.md`, l. 27 ; `inscription-et-verification.md`, l. 45 à 47, 56 ; `caisse-et-clotures.md`, l. 77, 141 | Seize commandes `editeur:*`, la classe `ProcedureDeLEditeur`, `InterventionDeLEditeur` (justification de 20 caractères au moins, pièce, opérateurs), `RegistreDesOperateurs` | K6 (code d'une procédure) | Les écrans (N25.6 à N25.10), des comptes d'opérateurs (D1), des messages sans commande (F25.2) |
| Acte de l'éditeur inscrit au journal d'audit de la société, origine « L'éditeur », sans ses détails chez l'autre partie | `emails-audit-fichiers.md`, l. 35 à 43 | `JournalAudit::inscrire(…, $editeur)`, bloc « Intervention de l'éditeur » de la vue Filament | 102 ; filtre « Origine : L'éditeur » (`app-m1.js`, l. 1060 à 1112) | Les libellés des actes de l'éditeur dans la maquette (F25.7) ; ce que la société lit du motif (D2) |
| Code d'un courrier de procédure : un code juste ne connecte personne | `inscription-et-verification.md`, l. 56 ; `MotifCode` | Pages `/code/{objet}/{siren?}`, dix essais par minute | K6 (module 2) | Le message de la récupération, avec l'opposition (E25.6) |
| Récupération de l'accès du propriétaire par courrier recommandé au siège | `connexion-et-securite.md`, l. 33, 37, 51, 79 | Rien (aucune commande) | N13, D6 (module 2 b) | La procédure entière (D4) ; le texte de D6 (F25.1) |
| Transfert forcé de la propriété, avec justificatif, code et sept jours d'opposition | Feuille de route, étape 13 ; `cahier/5`, L84 | Rien | Rien | Tout (D4) ; la contradiction avec la transmission (C25.4) |
| Suspension d'une société ou d'un établissement ; lecture seule ; levée par l'éditeur seul | `societe-et-etablissements.md`, l. 18 à 22 | `societes.statut` (suspendue) ; `etablissements.statut` (suspendu), `suspendu_le` | S1 (module 2) | Le geste de l'éditeur, son motif, son préavis, sa levée (D5) |
| Révocation d'une société qui a pris le SIREN d'un autre | `inscription-et-verification.md`, l. 56 | `RevoquerSocieteAction` (deux opérateurs, code de révocation saisi depuis moins de 30 jours) | S2 (module 2, vue par l'étude 24) | L'écran (N25.8), ce que voit chaque partie (D9) |
| Attestation de l'éditeur, une par établissement, « caisse sécurisée » | `caisse-et-clotures.md`, l. 144 à 148 ; `cahier/4` · S17 | Rien | N6.7 (module 06, non ouverte) | Le geste qui la délivre, sa version majeure, sa signature (D7) |
| Transmettre une demande d'une personne ; violation côté éditeur | `donnees-personnelles.md`, l. 36 ; `developpement.md`, l. 135 et 136 ; `paiements-et-avoirs.md`, l. 106 | Rien | Rien | Les écrans (N25.17), le registre des violations de l'éditeur (F25.6) |
| Alerte de l'éditeur (Z non signé, écart de la vérification de la nuit) | `caisse-et-clotures.md`, l. 77 ; `developpement.md`, l. 40 | `AlerteEditeur` (e-mail à `PILIQI_EDITEUR_EMAIL`, société désignée par son id et son SIREN) | Rien | L'alerte dans l'espace de l'éditeur, désignée par uuid (N25.2) |
| Référentiels du site tenus par l'éditeur, inscrits à son journal | `outillage.md`, l. 54 | Commandes de chargement (taux, codes) | Rien | Le journal de l'éditeur (D2) |
| Comptes de l'éditeur distincts de ceux des sociétés | Feuille de route, étape 13 ; `cahier/5`, 2.6 (l. 194) et L84 | Rien (opérateurs dans l'environnement) | Rien | Tout (D1) ; `cahier/5`, 2.6 dit « Garde unique `web` » (F25.3) |
| Double authentification ; sessions | `connexion-et-securite.md`, l. 31, 32, 43 ; `cahier/1`, ENF-08 | Pour les comptes des sociétés seulement | Modules 2 et 2 b | Celle des opérateurs (D1, Q25.1) |

## 3. Ce qui manque

### 3.1 Le droit

**Les comptes de l'éditeur**

- **M25.1 · Aucun compte d'opérateur n'existe.** Les opérateurs sont une liste de l'environnement (`EDITEUR_OPERATEURS`, nom et empreinte Argon2id), lue par `RegistreDesOperateurs`, dont le commentaire dit « limite assumée jusqu'à l'étape 13 ». L'auteur d'un acte s'enregistre par l'utilisateur du système et le nom de la machine (`InterventionDeLEditeur::operateur()`, `get_current_user()`, `gethostname()`), qui ne disent rien d'une personne sur le web. Toute personne qui agit sous l'autorité du sous-traitant ne traite les données que sur instruction [S1, art. 29 et 32, § 4] ; l'ANSSI demande des comptes d'administration individuels et dédiés, réservés aux seules actions d'administration [S3, R27, R29, R30] et un processus de gestion de ces comptes [S3, R32]. → D1.
- **M25.2 · L'espace de l'éditeur n'a ni garde, ni adresse, ni cookie à lui.** La feuille de route, L84 et la dernière ligne du `cahier/5`, 2.6 (l. 194 : « Les comptes de l'éditeur sont distincts de ceux des sociétés (L84) »), veulent des comptes distincts ; la première ligne du même 2.6 (l. 188) dit « Garde unique `web` » (F25.3). Une session d'une société ne doit jamais ouvrir l'espace de l'éditeur, ni l'inverse. → D1, D8.
- **M25.3 · Le second facteur des opérateurs n'est décidé nulle part.** L'ANSSI recommande pour les actions d'administration une authentification à deux facteurs [S3, R36], sans SMS [S4, R8], et un facteur de possession avec un composant de sécurité qualifié ou certifié [S4, R39] ; `connexion-et-securite.md`, l. 43, ne prévoit aucune clé WebAuthn avant la production. → D1, Q25.1.
- **M25.4 · La durée d'une session d'opérateur n'est pas fixée.** Les comptes des sociétés ont 12 heures d'inactivité et 16 heures au plus sur un poste reconnu, 2 heures et 12 heures au plus ailleurs (`connexion-et-securite.md`, l. 31) ; l'ANSSI demande de limiter la durée d'une session authentifiée [S4, R12] et le nombre d'essais dans le temps [S4, R10], sans rien dire de la cause d'un échec [S4, R14]. → D1.
- **M25.5 · Rôles, création, désactivation, revue et engagement des opérateurs.** Le moindre privilège [S3, R39], la révocation des facteurs [S4, R18], la révocation immédiate d'un mot de passe compromis [S4, R26], le délai d'expiration des mots de passe des comptes à privilèges [S4, R25] ; l'engagement de confidentialité de chaque personne autorisée [S1, art. 28, § 3, b]. Rien n'est écrit. → D1.
- **M25.6 · Les gestes à deux personnes ne tiennent pas sur le web.** La commande demande le secret du second opérateur sur le terminal du premier (`secret()`) ; sur le web, ce serait saisir le mot de passe d'un autre sur son écran. La liste des gestes graves n'existe que dans le code (cinq actions). Si l'éditeur n'a qu'un opérateur, aucun geste grave ne se fait. → D1, Q25.3.

**Le journal de l'éditeur**

- **M25.7 · Quatre règles s'appuient sur un journal de l'éditeur qui n'existe pas.** `donnees-personnelles.md`, l. 36 (« Transmettre une demande ») et l. 48 (départ) ; `paiements-et-avoirs.md`, l. 106 (transmission et violation) ; `outillage.md`, l. 54 (référentiels, « inscrite à son journal d'audit ») : un référentiel n'appartient à aucune société, son acte ne peut aller au journal d'une société. Ni le code ni le `cahier/2` courant n'ont ce journal ; le plan le décrit (`journal_editeur`), sans durée ni chaîne, avec des clés simples (F25.4). → D2, C25.1.
- **M25.8 · Contenu, protection et durée du journal.** La CNIL recommande de tracer l'auteur, l'horodatage, la nature et la référence de chaque opération [S2, § 6], de ranger les traces à part, en écriture seule [S2, § 7], de les garder de six mois à un an [S2, § 8], plus longtemps pour un contrôle interne documenté [S2, § 16], jusqu'à trois ans dans les cas courants [S2, § 19], de les horodater et signer [S2, § 12], de prévenir les personnes tracées [S2, § 13], de ne pas s'en servir à autre chose [S2, § 11]. Le `cahier/1` (ENF-14) dit dix ans pour la piste d'audit. Rien ne fixe la durée du journal de l'éditeur. → D2, Q25.5.
- **M25.9 · Ce que la société voit d'un acte de l'éditeur n'est pas dit de façon cohérente.** Le code cache le nom de l'opérateur, la justification et la pièce (bloc « Intervention de l'éditeur ») ; AD1 du plan montre au propriétaire le motif d'une ouverture ; la maquette n'a aucune action de l'éditeur dans le journal (F25.7). → D2, E25.1.

**L'accès aux données d'une société**

- **M25.10 · Aucun moyen d'accès explicite et audité n'existe.** `developpement.md`, l. 127, le pose ; la feuille de route le veut pour « les données d'un établissement » ; AD1 n'est qu'au `cahier/4` de la branche ; `isolation-et-lectures.md` ne connaît que l'examen d'un SIREN. → D3.
- **M25.11 · L'instruction documentée manque.** Le sous-traitant ne traite que sur instruction documentée du responsable [S1, art. 28, § 3, a] ; sans instruction, personne sous son autorité ne traite [S1, art. 29]. La demande du propriétaire en est une ; pour un incident, l'instruction doit être écrite d'avance au contrat de sous-traitance (CG12, `cahier/9-site-public/pages-legales.md`), avec la journalisation [S2, § 14]. → D3, CS25.1.
- **M25.12 · La réquisition d'une autorité.** Le sous-traitant tenu par la loi de traiter en informe le responsable avant, « sauf si le droit concerné interdit une telle information pour des motifs importants d'intérêt public » [S1, art. 28, § 3, a] ; toute personne qui concourt à une enquête ou à une instruction est tenue au secret [S9, art. 11] ; la réquisition oblige à remettre les informations, sous peine d'amende de 3 750 € [S9, art. 60-1, 77-1-1, 99-3]. AD1 la montre « toujours » au propriétaire. → D3, Q25.4, C25.9.
- **M25.13 · Le niveau de l'ouverture.** Le plan ouvre un établissement (`ouvertures_editeur.etablissement_id`) ; la comptabilité, les charges, la TVA, l'équipe et les réglages sont de la société : une ouverture d'établissement ne les montre pas. → D3, C25.10.
- **M25.14 · Ce que l'éditeur ne lit jamais n'est écrit nulle part** : les secrets (empreintes de mots de passe, secrets de double authentification, jetons), l'IBAN entier, les pièces d'identité et justificatifs déposés, les données des salariés et des foyers fiscaux, les messages échangés avec le cabinet. → D3.

**La récupération et le transfert forcé**

- **M25.15 · La procédure de récupération n'est écrite nulle part.** `connexion-et-securite.md` y renvoie quatre fois (l. 33, 37, 51, 79) ; la feuille de route impose le justificatif, le code reçu par courrier recommandé à l'adresse officielle et sept jours d'opposition ; aucune commande ne l'exécute ; l'ANSSI demande une méthode de recouvrement d'accès [S4, R30]. → D4.
- **M25.16 · L'image D6 promet ce que la procédure ne fait pas** : « Le code de ce courrier vous rendra l'accès et remettra à zéro votre double authentification. » Or un code juste ne connecte personne (K6, `inscription-et-verification.md`, l. 56) et l'opposition de sept jours vient avant toute remise à zéro. → F25.1, C25.2.
- **M25.17 · Le transfert forcé contredit la transmission** (`comptes-et-equipe.md`, l. 96 à 101 : seul le propriétaire transmet, à un administrateur actif, par un lien valable 24 heures) et ne peut passer par `transmissions_propriete`, dont `demandee_par` est obligatoire et désigne un compte (`users`) : un opérateur n'en est pas un. → D4, C25.4, F25.8.
- **M25.18 · Les pièces de la récupération.** Le plan ne garde que l'empreinte du justificatif : l'éditeur ne pourrait ni le relire ni le produire. `emails-audit-fichiers.md` garde les documents déposés pour l'éditeur 30 jours au plus et les preuves de la vérification toute la relation et 5 ans après. → D4, F25.5.

**La suspension par l'éditeur**

- **M25.19 · Ni motif, ni préavis, ni notification, ni levée.** « Une partie peut suspendre l'exécution de son obligation dès lors qu'il est manifeste que son cocontractant ne s'exécutera pas […]. Cette suspension doit être notifiée dans les meilleurs délais. » [S10, art. 1220] ; l'exception d'inexécution suppose une inexécution « suffisamment grave » [S10, art. 1219]. `societes` n'a pas de motif ; un établissement suspendu (`etablissements.statut`) n'a ni motif ni auteur ; `societe-et-etablissements.md`, l. 22, dit seulement qu'une réouverture ne lève pas la suspension de l'éditeur. → D5, Q25.6.

**Les statistiques et les journaux du système**

- **M25.20 · Les statistiques n'ont ni base ni limite.** Le sous-traitant qui détermine lui-même les finalités d'un traitement en devient responsable [S1, art. 28, § 10] : des statistiques tirées des données d'activité des sociétés, sans instruction, feraient de l'éditeur un responsable. `developpement.md`, l. 39, veut que chaque table de totaux soit une table d'établissement ; aucune table du site n'existe. → D6, C25.12.
- **M25.21 · Les journaux du système.** Sans donnée personnelle inutile [S2, § 18], un an au plus [S2, § 8]. Le plan fonde la durée d'un an sur le décret n° 2021-1362, qui vise les fournisseurs d'accès et les hébergeurs de la LCEN (art. 6) ; PILIQI, logiciel privé de gestion, n'en est probablement pas un ; le décret n'est pas lu. → D6, F25.9.

**L'attestation de l'éditeur**

- **M25.22 · Le plan délivre une attestation « par version », au nom d'un opérateur.** Le BOFiP : l'attestation est établie par l'éditeur ou son représentant légal [S8, § 370], dit la version et la date d'acquisition [S8, § 370], reste valable pour les versions mineures si elle nomme la racine de la version majeure, et une nouvelle est due à chaque version majeure [S8, § 380] ; un document prérempli et présigné par le représentant légal est admis [S8, § 370] ; l'activité d'éditeur doit être réelle [S8, § 375]. → D7, C25.7, F25.10.

**Les procédures de l'éditeur à l'écran**

- **M25.23 · Le retrait d'un ticket Z non signé ne garde pas son contenu.** `RetirerUnTicketZNonSigneAction` inscrit au journal des événements (JET 270 `ticket_z_non_signe`) et au journal d'audit le numéro, la journée et le nombre de documents détachés, puis supprime la ligne : les totaux du ticket Z retiré disparaissent. Le BOFiP veut des corrections par « plus » et « moins » et non la modification directe des données d'origine [S8, § 90], aucune suppression sans trace [S8, § 130], la restitution des données dans l'état de leur enregistrement d'origine [S8, § 140]. → D9 (le contenu entier gardé), question au professionnel (complément de S17).
- **M25.24 · Ce que voit chaque partie d'une révocation ou d'une libération de SIRET n'est pas écrit.** Le SIREN et le SIRET sont des unicités voulues dans tout le logiciel (`isolation-et-lectures.md`, l. 75 à 86) : ni la société révoquée ni celle qui reçoit le SIREN, ni le titulaire d'un SIRET libéré ni la société qui le réservait, n'apprennent l'identité de l'autre. → D9, IL25.9.
- **M25.25 · Le registre des violations de l'éditeur manque.** Le responsable documente toute violation, ses faits, ses effets et les mesures prises [S1, art. 33, § 5] ; le sous-traitant prévient le responsable dans les meilleurs délais [S1, art. 33, § 2] ; `developpement.md`, l. 135, pose la procédure ; le `cahier/2` n'a que `violations_signalees`, par société (F25.6). → D9.

**NIS 2 et la sécurité de l'espace**

- **M25.26 · L'application de NIS 2 n'est pas tranchée.** Les fournisseurs de services d'informatique en nuage sont à l'annexe I, point 8, « Infrastructure numérique » [S5] ; le considérant 33 y range le logiciel en tant que service ; la directive ne vise que les entreprises au moins moyennes [S5, art. 2, § 1], sauf les cas du § 2, b à e (seul prestataire d'un service essentiel, désignation…) ; la loi française de transposition n'est pas adoptée au 13/12/2026 (accord de la commission mixte paritaire le 10/12/2026, lu dans la presse [S6]). → D8.
- **M25.27 · La sécurité de l'espace de l'éditeur n'est écrite nulle part** : adresse à part, en-têtes, liste d'adresses IP, limites d'essais, alertes [S2, § 9], poste dédié [S3, R9, R10], journaux centralisés dans une zone à part [S3, R46, R47]. → D8, Q25.2, Q25.7.

### 3.2 Les besoins des professionnels

- **M25.28 · Le propriétaire** veut savoir ce que l'éditeur a fait sur sa société, quand et pourquoi ; ouvrir l'accès de l'assistance pour un problème, le voir en cours et le fermer ; être prévenu d'une récupération et s'y opposer ; comprendre une suspension et savoir qui la lève ; avoir l'attestation de chaque établissement à chaque version majeure. → E25.1 à E25.9, N25.19, N25.20.
- **M25.29 · L'administrateur de tous les établissements** est prévenu d'une récupération ou d'un transfert forcé et peut s'y opposer, pour protéger la société d'un usurpateur ; il voit la suspension et son motif ; il ne lit pas le journal d'audit. → D4, D5.
- **M25.30 · Le responsable d'un établissement et le vendeur** voient seulement le bandeau de la lecture seule, sans motif ni autre établissement. → E25.2, E25.7.
- **M25.31 · Le cabinet et l'expert-comptable déclaré** : 2.1 ; pour son propre espace, le cabinet a ce qu'a toute société. → R25.1, R25.2.
- **M25.32 · L'opérateur** veut trouver une société par SIREN, SIRET, dénomination ou adresse e-mail ; voir ce qui attend (courriers à traiter, pièces, codes saisis, oppositions qui finissent, alertes) ; faire chaque procédure sans commande, avec ce que verra la société avant de valider ; approuver le geste d'un autre. → N25.2 à N25.10.
- **M25.33 · L'administrateur de l'éditeur** crée, change et désactive les opérateurs, revoit leurs accès, lit le journal de l'éditeur, les journaux du système et les statistiques. → N25.12 à N25.14, N25.18.
- **M25.34 · La facturation de l'abonnement**, laissée par l'étude 24 (M24.37) : la vue du mois, l'avoir de PILIQI (M24.6), le virement reçu (M24.17), la suspension pour impayé et sa levée, la page d'une facture de PILIQI. → N25.16.

### 3.3 Les écrans et leurs états

- **M25.35 · Aucun écran de l'éditeur n'existe** (`PARTIES-ET-ECRANS.md`, l. 33 et l. 453 : zéro écran ; `cahier/5`, L84 : « Attend l'écran de la maquette : administration de l'éditeur (S139) »). Les états à dessiner :

| Objet | États | Où | Repère |
|---|---|---|---|
| Opérateur | Invité (mot de passe et double authentification à mettre en service) ; actif ; administrateur de l'éditeur ; désactivé ; à revoir (revue des accès due) ; mot de passe à changer | N25.1, N25.14 | D1 |
| Session d'opérateur | Ouverte ; inactive depuis 15 minutes (fermée) ; 8 heures atteintes (fermée) ; refusée (adresse IP hors de la liste) | N25.1 | D1, D8, Q25.2 |
| Geste à deux personnes | Préparé par le premier ; en attente du second (au plus 24 heures) ; approuvé et fait ; refusé par le second ; expiré ; refusé par le contrôle (la règle a changé entre-temps) | N25.6, N25.7 | D1, D9 |
| Société, vue de l'éditeur | Inscription en attente de son code ; validée ; suspendue pour impayé ; suspendue par l'éditeur ; résiliée (conservation légale) ; révoquée ; inscription close | N25.4 | D5, D9 |
| Établissement, vu de l'éditeur | Ouvert ; fermé (temporairement, pour cessation, cédé) ; suspendu par l'éditeur ; SIRET libéré | N25.4 | D5, D9 |
| Ouverture | Demandée par le propriétaire ; ouverte (jusqu'à HH h) ; fermée par le propriétaire ; fermée par l'opérateur ; échue ; refusée ; sous réquisition, cachée jusqu'au JJ/MM (Q25.4) | N25.11, N25.19 | D3 |
| Récupération ou transfert forcé | Demande reçue ; pièces à examiner ; refusée ; courrier envoyé ; code saisi, opposition jusqu'au JJ/MM HH h ; opposée ; à décider (deux opérateurs) ; faite ; abandonnée (code non saisi en 30 jours) | N25.9, N25.20, E25.6 | D4 |
| Suspension par l'éditeur | Mise en demeure envoyée (préavis jusqu'au JJ/MM) ; suspendue ; levée | N25.10, E25.2, E25.7 | D5 |
| Attestation | À délivrer (établissement validé sans attestation de la version majeure) ; délivrée ; volet 2 signé ; à renouveler (nouvelle version majeure) | N25.15, E25.9 | D7 |
| Alerte | Nouvelle ; lue ; traitée | N25.2, N25.13 | D6, D8 |
| Violation | Ouverte ; CNIL prévenue ; sociétés prévenues ; close | N25.17 | D9 |

### 3.4 L'isolation

- **M25.36 · Les lectures hors portée de la partie ne sont écrites nulle part.** `isolation-et-lectures.md`, l. 69, ne connaît que l'examen d'un SIREN. Elles vont dans le fichier nouveau `administration-de-l-editeur.md` (LR25.1), section « Lectures permises hors portée » : IL25.1 à IL25.12 (section 6). La l. 69 devient un renvoi (LR25.2).
- **M25.37 · Aucune procédure ne doit révéler une autre société.** Une unicité voulue (SIREN, SIRET réservé, identifiant de connexion, adresse e-mail de connexion d'un propriétaire) ne se révèle que dans les cas de `isolation-et-lectures.md`, l. 75 à 86 ; une révocation, une libération de SIRET, une correction de SIREN, une récupération ne disent à aucune des deux sociétés le nom ni le numéro de l'autre (D9, IL25.9).
- **M25.38 · Les e-mails et alertes désignent une société par son id.** `AlerteEditeur` écrit l'identifiant interne et le SIREN ; un lien de l'espace de l'éditeur et une page d'opposition désignent la société, l'établissement, la procédure par leur uuid seulement. → IL25.12.

### 3.5 La vitesse

- **M25.39 · Les tables et index de la partie manquent au `cahier/2` courant** (les six tables du plan ne sont qu'au `cahier/2` de la branche), avec l'index de recherche des dénominations et la table des statistiques. Aucun écran ne lit plus que ce qu'il montre.

| Ce que l'écran montre | Où | Table ou index lu | Écrit quand | Au cahier 2 |
|---|---|---|---|---|
| Recherche par SIREN | N25.3 | `societes` (siren, unique) | Inscription | Existe |
| Recherche par SIRET | N25.3 | `sirets_etablissements` (siret) puis la société par son id | Création, correction | Existe |
| Recherche par dénomination, 25 résultats | N25.3 | `societes` (denomination), index trigramme (`pg_trgm`) | Inscription, contrôle au répertoire | Index à ajouter |
| Recherche par adresse e-mail | N25.3 | `users` (email de connexion, unique pour un propriétaire ; adresse de contact sinon) ; index sur l'adresse en minuscules | Profil, transmission | Index à ajouter |
| Fiche d'une société, en tête | N25.4 | `societes` (une ligne par uuid) ; `etablissements` (societe_id) | — | Existe |
| Comptes d'une société | N25.4 | `users` (societe_id), 25 par page, sans aucune donnée d'activité | — | Existe |
| Procédures et ouvertures d'une société | N25.4 | `journal_editeur` (societe_id, cree_le desc) ; `ouvertures_editeur` (societe_id, statut) | Chaque acte | Branche seulement ; corrigées (M25.41) |
| File « À traiter » | N25.2 | `codes_confirmation` saisis non traités, index partiel ; `pieces_verification` à examiner, index partiel ; `recuperations_propriete` (statut, opposition_jusqu_au) ; `gestes_a_deux` (statut, expire_le) | Chaque saisie | Les deux premières existent, index partiels à ajouter ; les deux dernières, nouvelles |
| Journal de l'éditeur, 50 par page | N25.12 | `journal_editeur` (cree_le desc), filtres sur opérateur, action, société | Chaque acte | Branche seulement |
| Journaux du système, non lus d'abord | N25.13 | `journaux_systeme` (lu_le nul, cree_le desc), index partiel | Chaque alerte | Branche seulement |
| Statistiques | N25.18 | `statistiques_editeur_jour` (jour), une ligne par jour | Tâche de la nuit | Nouvelle |
| Tâche des statistiques de la nuit | Tâche | Par établissement : `totaux_ventes_jour` (etablissement_id, jour) de la veille, son nombre de documents ; `clotures_caisse` (etablissement_id, date_cloture) de la veille ; puis `societes`, `etablissements`, `users` par l'index de leur état et de leur dernière connexion | Chaque nuit | `totaux_ventes_jour` absente du `cahier/2` courant ; colonne du nombre de documents à prévoir ; index d'état à ajouter |
| Attestations à délivrer | N25.15 | `attestations_editeur` (etablissement_id, version_majeure), unique | Validation, version majeure | Branche seulement ; corrigée (F25.10) |
| Pages lues pendant une ouverture | N25.11, N25.19 | `lectures_ouverture` (ouverture_id, lue_le) | Chaque page | Nouvelle |

### 3.6 Le lot du code

- **M25.40 · Ce que L84 écrit** (les questions ouvertes répondues : Q25.7 ; Q24.1, Q24.4 et Q24.5 pour la facturation) :
  - les comptes des opérateurs, leur garde `editeur`, leur adresse et leur cookie à part, leur double authentification, leurs sessions (D1, D8) ; la commande du serveur qui crée les deux premiers comptes, seule entrée sans semis (D1, point 7) ;
  - les gestes à deux personnes, approuvés par le second opérateur dans sa propre session, double authentification redemandée, dans les 24 heures, jamais en saisissant le secret d'un autre ; un test de concurrence (deux approbations simultanées, une approbation pendant que la règle change) ;
  - le journal de l'éditeur (D2), les ouvertures (D3), la récupération et le transfert forcé (D4), la suspension (D5), les statistiques et journaux du système (D6), l'attestation (D7), chaque procédure à l'écran (D9) ;
  - `InterventionDeLEditeur` porte l'uuid de chaque opérateur au lieu de l'utilisateur du système et de la machine ;
  - les messages de refus, réécrits sans commande, sans option et sans l'ancien vocabulaire (F25.2, liste en section 6).
- **M25.41 · Les tables, corrigées du plan** :
  - `operateurs_editeur` (globale) : uuid ; identifiant ; nom ; adresse e-mail ; empreinte du mot de passe (Argon2id) ; secret de double authentification chiffré ; `est_administrateur` ; `engagement_confidentialite_le` ; `revu_le` ; `actif`, `desactive_le`, `desactive_par` ; le dernier administrateur actif ne se désactive pas (déclencheur du plan) ;
  - `sessions_editeur` (globale, à part de `sessions`) ;
  - `gestes_a_deux` (globale, nouvelle) : uuid ; action ; contenu de la demande et son empreinte ; société et établissement visés (clé composée) ; préparé par ; approuvé ou refusé par (différent, contrainte) ; expire_le ; statut ;
  - `journal_editeur` (globale) : celle du plan, avec la clé composée (societe_id, etablissement_id) vers `etablissements` (F25.4), la chaîne (empreinte de la ligne précédente, HMAC), `expire_le` selon la nature (D2), la pièce chiffrée référencée au lieu de sa seule empreinte (F25.5) ;
  - `ouvertures_editeur` : au niveau de la société (`BelongsToSociete`), établissement facultatif par clé composée (societe_id, etablissement_id) ; origine ; motif ; demandée par (compte de la société, ou opérateur) ; `reference_requisition` et `pieces` chiffrées ; `cachee_jusqu_au` (Q25.4) ; `ouverte_le`, `ferme_au_plus_tard_le`, `fermee_le`, `fermee_par` ;
  - `lectures_ouverture` (société, nouvelle) : ouverture, page, objet désigné par uuid, lue_le ; en ajout seul ;
  - `recuperations_propriete` (société) : celle du plan, avec les pièces chiffrées gardées 30 jours après la décision (F25.5), `compte_cible_id` (clé composée vers `users` de la société) ou l'adresse du nouveau compte, le lien vers `transmissions_propriete` ;
  - `transmissions_propriete` (déjà « à changer » au `cahier/2` pour l'uuid de son lien, C23.2) : `demandee_par` facultatif, `recuperation_id` facultatif, l'un des deux exactement (contrainte) ;
  - `suspensions_societe` (étude 24) : motif `impaye` ou `editeur`, plus `categorie_motif` (liste fermée de D5), `etablissement_id` facultatif par clé composée, `notifiee_le`, `levee_le`, `levee_par` ;
  - `journaux_systeme` (globale) : celle du plan, `expire_le` à un an ;
  - `attestations_editeur` (établissement) : `version_majeure` au lieu de `version_logiciel`, unique (etablissement_id, version_majeure) ; `date_acquisition` (date de la validation, ou de la création de l'établissement dans une société validée) ; `signataire` (nom du représentant légal de l'éditeur) au lieu de l'opérateur seul ;
  - `statistiques_editeur_jour` (globale, nouvelle) : jour ; des nombres seulement (C25.12, D6) ; si `totaux_ventes_jour`, encore absente du `cahier/2`, n'a pas de colonne du nombre de documents de la journée, elle la reçoit, écrite dans la même transaction que le document ;
  - `violations_editeur` (globale, nouvelle) : le registre de l'éditeur (F25.6) ; `violations_signalees` reste pour la société.
  - Isolation : `ouvertures_editeur`, `lectures_ouverture`, `recuperations_propriete` et `suspensions_societe` utilisent `BelongsToSociete` ; `attestations_editeur` utilise `BelongsToEtablissement` ; `operateurs_editeur`, `sessions_editeur`, `gestes_a_deux`, `journal_editeur`, `journaux_systeme`, `statistiques_editeur_jour` et `violations_editeur` entrent dans les tables globales de `app:verifier-isolation`, chacune avec sa raison.
- **M25.42 · Ce qui se reprend du code existant** : les seize commandes `editeur:*` et leurs actions restent la source des règles de chaque procédure ; l'écran appelle l'action, jamais une copie de ses contrôles ; les commandes restent pour les tâches de secours, derrière les mêmes comptes d'opérateurs. `RegistreDesOperateurs` et `config/editeur.php` (liste des opérateurs) se remplacent par `operateurs_editeur` (C25.6). Services simulés : aucun nouveau (le courrier recommandé et le répertoire Sirene ont déjà leur pilote `faux`). Tests de la CI : chaque procédure permise et refusée à l'écran ; un compte d'une société refusé sur chaque adresse de l'éditeur (« Page introuvable. ») ; un opérateur refusé sur chaque adresse d'une société ; l'opposition la veille et le jour de son terme, à la minute ; deux opérateurs qui approuvent le même geste en même temps (groupe `concurrence`) ; l'ouverture échue à 24 heures ; chaque page lue pendant une ouverture inscrite ; l'ouverture d'une société A ne lit rien de B ; le navigateur, chaque geste.

## 4. Décisions de droit

Neuf décisions, prises là où aucune règle ne décide. Chacune est écrite comme une entrée du `cahier/4`, à numéroter par le coordinateur. D3 remplace AD1 du plan, qui n'est qu'au `cahier/4` de la branche. Aucune ne fait appel à un service extérieur : un outil extérieur d'administration, de surveillance ou de statistiques attend Q25.7, qui reste ouverte pour le code.

### Texte de D1

```markdown
## D1 · Les opérateurs de l'éditeur : des comptes à eux, individuels, à double authentification, en sessions courtes, et deux personnes pour chaque geste grave

**Question.** Qui agit pour l'éditeur dans PILIQI, avec quel compte, quelle connexion, quels droits ? Comment se font les gestes qui exigent deux personnes ?

**Décision de Claude.** Chaque personne qui agit pour l'éditeur a son compte d'opérateur, à elle seule, dans une table à part des comptes des sociétés, avec sa garde, son adresse et son cookie. Elle se connecte par identifiant, mot de passe et double authentification sans SMS ; sa session se ferme après 15 minutes sans geste et au plus 8 heures après la connexion. Deux rôles : « Opérateur » et « Administrateur de l'éditeur ». Chaque geste grave se prépare par un opérateur et s'approuve par un autre, chacun dans sa session.

**Pourquoi**
- Le sous-traitant prend les mesures de sécurité appropriées ; toute personne physique qui agit sous son autorité et a accès aux données ne les traite que sur instruction [S1, art. 32, § 1 et § 4 ; art. 29].
- Chaque personne autorisée s'engage à la confidentialité [S1, art. 28, § 3, b].
- L'ANSSI recommande des comptes d'administration dédiés, individuels, réservés à l'administration, journalisés, gérés par un processus, au moindre privilège [S3, R27, R29, R30, R31, R32, R39], une authentification à deux facteurs pour les actions d'administration [S3, R36], sans SMS [S4, R8], une session de durée limitée [S4, R12], des essais limités dans le temps [S4, R10], aucun indice sur la cause d'un échec [S4, R14], la révocation des facteurs [S4, R18].
- Le code existant exige déjà deux opérateurs distincts pour cinq procédures ; sur le web, saisir le secret d'un autre sur son écran ruinerait la preuve des deux personnes.

**Ce que PILIQI fait**
1. Comptes : table `operateurs_editeur` ; aucun compte d'une société ni d'un cabinet n'entre dans l'espace de l'éditeur, aucun compte d'opérateur dans une société. L'administrateur de l'éditeur crée un compte par une invitation (lien valable 24 heures) ; la personne choisit son mot de passe (règles des propriétaires), met en service sa double authentification, puis lit et accepte l'engagement de confidentialité et l'avis de journalisation, datés.
2. Connexion : identifiant, mot de passe, code de l'application d'authentification (Q25.1 : une clé de sécurité exigée à la production) ; jamais de « Se souvenir de moi », d'appareil de confiance ni de poste reconnu ; dix essais par quart d'heure et par identifiant, puis une attente croissante ; un seul message d'échec, « Identifiant, mot de passe ou code incorrect. ».
3. Session : fermée après 15 minutes sans geste et 8 heures après la connexion ; la double authentification se redemande pour chaque geste grave et pour l'approbation d'un geste à deux.
4. Rôles : l'« Opérateur » cherche, lit les fiches, prépare et approuve les procédures, traite les courriers, ouvre un accès demandé ; l'« Administrateur de l'éditeur » fait aussi tout ce qui touche les opérateurs (créer, changer le rôle, désactiver, revoir), lit les journaux du système et les statistiques. Le dernier administrateur actif ne se désactive pas.
5. Gestes à deux personnes : révocation d'une société, correction d'un SIREN, libération d'un SIRET saisi par erreur, annulation d'une cession, retrait d'un ticket Z non signé, suspension et levée par l'éditeur, récupération et transfert forcé (décision finale), ouverture pour un incident ou une réquisition, avoir de PILIQI, création d'un opérateur, changement de rôle et désactivation. Le premier prépare (justification, pièce, aperçu de ce qui change) ; le second, un autre opérateur, approuve ou refuse depuis sa session, dans les 24 heures, double authentification redemandée ; à l'approbation, l'action relit tout et refait chacun de ses contrôles ; un geste expiré ne se fait pas.
6. Revue : chaque trimestre, l'administrateur de l'éditeur revoit chaque compte ; un compte non revu à temps se suspend ; un compte sans connexion depuis 90 jours se désactive ; le dernier administrateur actif n'est jamais suspendu ni désactivé d'office : chaque administrateur de l'éditeur reçoit une alerte à la place. Le mot de passe d'un opérateur change chaque année et à tout soupçon.
7. Premiers comptes : le semis n'existe plus (protocole, point 6) ; une commande du serveur crée le premier administrateur de l'éditeur et la seconde personne, par une invitation chacun, et ne marche que tant qu'il y a moins de deux opérateurs actifs ; chaque usage s'inscrit au journal de l'éditeur ; c'est la seule entrée hors d'un geste à deux.
8. Départ d'une personne : son compte se désactive le jour même ; ses sessions se ferment ; son nom reste dans le journal.
9. Règles : `administration-de-l-editeur.md` (LR25.1).

**Ce sur quoi repose la décision (à confirmer)**
- RGPD, art. 28, § 3, b, art. 29, art. 32 [S1].
- ANSSI, PA-022 v3.0 [S3] ; ANSSI, PG-078 [S4].
- Les durées (15 minutes, 8 heures, 90 jours, une revue par trimestre, un changement de mot de passe par an) sont des choix de Claude, ni la CNIL ni l'ANSSI n'en fixant de chiffre.

**Questions au professionnel**
- L'engagement de confidentialité signé dans l'application suffit-il, ou faut-il une clause du contrat de travail ou de prestation de chaque opérateur ?
- Le changement annuel du mot de passe d'un compte à privilèges reste-t-il recommandé avec une double authentification ?

**État.** Décision de Claude du 13/12/2026, à confirmer.
```

### Texte de D2

```markdown
## D2 · Le journal de l'éditeur : chaque acte de l'éditeur, en ajout seul, chaîné, gardé selon sa nature, et ce que la société en lit

**Question.** Où s'inscrivent les actes de l'éditeur, avec quoi, pour combien de temps, qui les lit, et que voit la société d'un acte sur elle ?

**Décision de Claude.** Un journal de l'éditeur, à part de tout journal d'une société, en ajout seul, chaîné et vérifié chaque nuit, lu seulement dans l'espace de l'éditeur. Chaque acte sur une société s'inscrit aussi à son journal d'audit, origine « L'éditeur », avec sa nature, sa date et la catégorie de son motif, jamais le nom de l'opérateur ni la pièce.

**Pourquoi**
- La CNIL recommande de tracer l'auteur, l'horodatage, la nature et la référence de chaque opération [S2, § 6], de ranger les traces à part, en écriture seule, accessibles sur stricte nécessité [S2, § 7], de les horodater et signer [S2, § 12], de prévenir les personnes tracées [S2, § 13], de ne pas s'en servir à autre chose [S2, § 11] ; de six mois à un an en général [S2, § 8], plus pour un contrôle interne documenté [S2, § 16], jusqu'à trois ans dans les cas courants [S2, § 19] ; jamais par la seule prescription pénale [S2, § 19].
- Le contrat de sous-traitance dit la journalisation [S2, § 14] et ce que l'éditeur fait pour la société [S1, art. 28, § 3, h] : la société doit pouvoir le vérifier.
- `donnees-personnelles.md`, l. 36 et 50, `paiements-et-avoirs.md`, l. 106, et `outillage.md`, l. 54, inscrivent déjà des actes à ce journal ; un acte sur un référentiel du site n'a pas de société.
- Nommer l'opérateur à la société exposerait une personne sans utilité pour la société ; la société sait que c'est l'éditeur, et l'éditeur répond de ses opérateurs.

**Ce que PILIQI fait**
1. Chaque ligne : l'instant, l'opérateur (et le second pour un geste à deux), l'action, la société et l'établissement visés par uuid, la justification, la pièce chiffrée, le résultat (« fait » ou « refusé » avec le motif du refus), l'adresse IP de l'opérateur, rangée à part ; l'empreinte HMAC-SHA256 de la ligne précédente.
2. Nature et durée (Q25.5) : les actes sur une société, une personne ou un référentiel se gardent dix ans, comme les données de la société qu'ils touchent (`caisse-et-clotures.md`, conservation) ; les connexions, échecs et sessions des opérateurs, un an ; les pages lues pendant une ouverture, trois ans ; l'adresse IP, un an. Chaque ligne porte son terme ; l'effacement passe par la fonction unique des effacements.
3. Chaque nuit, la chaîne se vérifie ; une rupture alerte chaque administrateur de l'éditeur.
4. Lecture : l'administrateur de l'éditeur lit tout ; l'opérateur lit les actes d'une société dans sa fiche ; personne ne modifie ni n'efface une ligne avant son terme.
5. Au journal d'audit de la société : la nature de l'acte, sa date, « L'éditeur » pour auteur, la catégorie du motif (« À la demande de votre société », « Erreur à corriger », « Sécurité », « Réquisition d'une autorité », « Décision de justice », « Impayé », « Fraude ou usage contraire aux conditions ») et ce qui a changé (valeur avant et après) ; ni le nom de l'opérateur, ni la justification entière, ni la pièce. La société qui veut la justification la demande à l'éditeur, qui la donne si aucune loi ne l'interdit.
6. Un acte qui touche deux sociétés (révocation, libération d'un SIRET, correction d'un SIREN) s'inscrit à chacune, sans le nom ni le numéro de l'autre (D9).
7. Règles : `administration-de-l-editeur.md` (LR25.1), `emails-audit-fichiers.md` (LR25.6).

**Ce sur quoi repose la décision (à confirmer)**
- CNIL, délibération n° 2021-122 du 14/10/2021 [S2].
- RGPD, art. 5, § 1, e (non relu ici), art. 28, § 3, h, art. 32 [S1].
- `cahier/1`, ENF-14 (piste d'audit inaltérable, dix ans).

**Questions au professionnel**
- Dix ans pour les actes de l'éditeur sur une société (durée de ses données) et trois ans pour les pages lues pendant une ouverture sont-ils proportionnés au sens de la délibération n° 2021-122, § 19 ?
- Le refus de donner le nom de l'opérateur à la société est-il compatible avec l'aide due au responsable (art. 28, § 3, h) ?

**État.** Décision de Claude du 13/12/2026, à confirmer.
```

### Texte de D3

```markdown
## D3 · L'accès de l'éditeur aux données d'une société : une ouverture, sur demande, pour un incident ou sur réquisition, en lecture seule, pour 24 heures au plus, chaque page inscrite

**Question.** Quand et comment l'éditeur lit-il les données métier d'une société ou d'un établissement, que lit-il, que ne lit-il jamais, et que voit la société ?

**Décision de Claude.** L'éditeur ne lit les données métier d'une société que par une ouverture : à la demande du propriétaire, pour un incident couvert par l'instruction écrite au contrat de sous-traitance, ou pour répondre à une réquisition d'une autorité. Elle vise l'espace de la société ou un établissement, se fait en lecture seule, par l'opérateur qui l'a ouverte, pour 24 heures au plus ; chaque page lue s'inscrit. Le propriétaire la voit, la suit et la ferme, sauf une réquisition qui interdit expressément de l'en informer, le temps de cette interdiction.

**Pourquoi**
- Le sous-traitant ne traite que sur instruction documentée du responsable, à moins d'y être tenu par la loi ; il l'informe alors avant, « sauf si le droit concerné interdit une telle information pour des motifs importants d'intérêt public » [S1, art. 28, § 3, a] ; sans instruction, personne ne traite [S1, art. 29].
- Toute personne qui concourt à la procédure au cours de l'enquête ou de l'instruction est tenue au secret professionnel [S9, art. 11] ; une réquisition oblige à remettre les informations, le refus étant puni de 3 750 € d'amende [S9, art. 60-1, 77-1-1, 99-3].
- `developpement.md`, l. 127 : « par un moyen explicite et audité » ; la feuille de route, étape 13, pour les données d'un établissement ; la comptabilité, les charges, la TVA, l'équipe et les réglages sont au niveau de la société.
- Ne lire que ce qu'il faut [RGPD, art. 5, § 1, c, non relu ici ; S1, art. 32, § 4].

**Ce que PILIQI fait**
1. Trois origines :
   - « À la demande de votre société » : le propriétaire, sur « Assistance de PILIQI », coche l'espace de la société ou un établissement, écrit le motif, confirme par sa double authentification ; l'ouverture commence quand un opérateur la prend, au plus tard sept jours après, sinon elle échoit ;
   - « Incident » : deux opérateurs, pour un incident de sécurité ou une panne qui touche la société, sous l'instruction écrite au contrat (CS25.1) ; le propriétaire est prévenu au début par e-mail, « À faire » et cloche ;
   - « Réquisition » : deux opérateurs, la réquisition déposée en pièce chiffrée avec sa référence ; la réponse est un export limité à ce qu'elle désigne, jamais une navigation ; le propriétaire est prévenu, sauf interdiction expresse écrite de l'autorité, le temps de cette interdiction (Q25.4), puis prévenu à son terme.
2. Pendant l'ouverture, l'opérateur voit les pages de la société ou de l'établissement en lecture seule, dans un cadre rouge « Lecture seule de l'éditeur · [motif] · jusqu'à HH h » ; aucun bouton d'écriture, aucun e-mail, aucun téléchargement hors de l'export d'une réquisition ; chaque page lue s'inscrit (`lectures_ouverture`), avec l'objet par son uuid.
3. Jamais lus, même pendant une ouverture : les empreintes de mot de passe, les secrets de double authentification, les jetons et les codes ; l'IBAN entier ; les pièces d'identité et justificatifs déposés par la société ; les données des salariés et des foyers fiscaux ; les messages entre la société et son cabinet ; la caisse personnelle d'un vendeur hors de ses totaux.
4. Fin : à 24 heures, au plus, du premier geste ; plus tôt par le propriétaire (« Fermer l'accès ») ou par l'opérateur. Une ouverture ne se prolonge pas : il en faut une autre.
5. Le propriétaire voit, dans « Assistance de PILIQI », chaque ouverture, son origine, son motif, son début, sa fin et la liste des pages lues ; son journal d'audit en porte le début, la fin et chaque page lue (catégorie « Accès de l'éditeur »).
6. Rien de la société ne se lit hors d'une ouverture, hors les lectures de la fiche de la société (N25.4), qui ne montrent aucune donnée d'activité (Q25.9).
7. Règles : `administration-de-l-editeur.md` (LR25.1), `developpement.md` (LR25.8).

**Ce sur quoi repose la décision (à confirmer)**
- RGPD, art. 28, § 3, a, art. 29, art. 32, § 4 [S1].
- Code de procédure pénale, art. 11, 60-1, 77-1-1, 99-3 [S9].
- La durée de 24 heures et le délai de sept jours sont des choix de Claude ; AD1 du plan donnait déjà 24 heures.

**Questions au professionnel**
- L'éditeur, requis, « concourt-il » à la procédure au sens de l'article 11 du Code de procédure pénale, ou seule une interdiction expresse de l'autorité l'empêche-t-elle d'informer la société ?
- Faut-il aussi prévoir le droit de communication de l'administration fiscale (Livre des procédures fiscales, non lu) comme origine d'une ouverture ?
- L'instruction écrite d'avance au contrat de sous-traitance pour les incidents suffit-elle comme « instruction documentée » ?

**État.** Décision de Claude du 13/12/2026, à confirmer ; remplace AD1 du plan.
```

### Texte de D4

```markdown
## D4 · Récupération de l'accès du propriétaire et transfert forcé de la propriété : justificatif, courrier recommandé au représentant légal, code saisi, sept jours d'opposition, deux opérateurs

**Question.** Comment une société qui a perdu l'accès de son propriétaire, ou dont le dirigeant a changé sans transmission, le retrouve-t-elle, sans qu'un usurpateur prenne la société ?

**Décision de Claude.** Deux procédures sur un même chemin : la « récupération » rend au propriétaire l'accès à son compte ; le « transfert forcé » donne la propriété à un autre compte. Chacune part d'une demande avec justificatif, passe par un courrier recommandé au représentant légal, à l'adresse officielle du siège, par le code saisi sur sa page, puis par sept jours où le propriétaire et chaque administrateur de tous les établissements peuvent s'opposer, et se termine par la décision de deux opérateurs.

**Pourquoi**
- La feuille de route (étape 13) l'impose : justificatif, code reçu par courrier recommandé à l'adresse officielle, délai d'opposition de 7 jours.
- `connexion-et-securite.md`, l. 33, 37, 51 et 79, y renvoie : personne d'autre ne redonne l'accès du propriétaire.
- Un code juste ne connecte personne (`inscription-et-verification.md`, l. 56 ; K6) : il prouve la remise du courrier au siège.
- L'ANSSI demande une méthode de recouvrement d'accès qui ne soit pas plus faible que l'authentification elle-même [S4, R30].
- `comptes-et-equipe.md`, l. 96 à 101, ne permet la transmission qu'au propriétaire : sans lui, seule une procédure de l'éditeur, plus forte, peut déplacer la propriété (C25.4).

**Ce que PILIQI fait**
1. Demande : depuis « Aide et contact » (N13), carte « Je n'ai plus accès au compte du propriétaire » ou « Le dirigeant a changé » ; le demandeur donne son nom, son adresse e-mail, le SIREN, la nature (récupération ou transfert forcé) et dépose un extrait Kbis (ou l'avis de situation au répertoire Sirene pour une entreprise individuelle ou une association) de moins de trois mois, une pièce d'identité et, s'il n'est pas le représentant légal, son mandat. La réponse ne dit jamais si le SIREN est inscrit : « Votre demande est reçue. Si une société de ce SIREN utilise PILIQI, l'éditeur vous répond sous dix jours. »
2. Examen : un opérateur compare les pièces au registre national des entreprises (ou au répertoire Sirene) ; refusée, la demande se clôt avec son motif, envoyé au demandeur ; les pièces se gardent chiffrées et s'effacent 30 jours après la décision.
3. Courrier : recommandé avec accusé de réception, au nom du représentant légal inscrit au registre, à l'adresse du siège au registre national des entreprises (au répertoire Sirene seulement pour une association que le registre ne connaît pas), jamais à une adresse donnée par le demandeur ; il dit la nature de la procédure, le code et sa page, la durée de 30 jours, les sept jours d'opposition, et « Si vous n'avez rien demandé, ne saisissez pas ce code et écrivez à l'éditeur. ».
4. Code saisi (K6), dans les 30 jours, sinon la procédure s'abandonne : aussitôt, le propriétaire (à son adresse de connexion) et chaque administrateur de tous les établissements reçoivent un e-mail, une ligne d'« À faire » et la cloche : « Une récupération de l'accès du propriétaire est en cours : sans opposition avant le JJ/MM à HH h, l'éditeur la termine. » et le bouton « Je m'oppose » ; un compte de la société qui s'oppose le fait connecté, double authentification redemandée.
5. Opposition : sept jours de 24 heures à compter de la saisie du code ; une opposition arrête la procédure, qui ne reprend que par une nouvelle demande ; la société et le demandeur en sont prévenus, sans le nom de qui s'est opposé.
6. Décision, après le septième jour, par deux opérateurs :
   - récupération : l'adresse de connexion du propriétaire change par un lien de confirmation envoyé à la nouvelle adresse du demandeur (valable 24 heures), sa double authentification se remet à zéro, ses appareils de confiance et ses sessions se ferment ; il la remet en service à sa connexion suivante ;
   - transfert forcé : la propriété passe au compte désigné par le représentant légal dans sa demande (Q25.8 : un administrateur actif de la société, sinon un compte nouveau créé pour lui par une invitation) ; l'ancien propriétaire devient administrateur, comme à une transmission ; une ligne de `transmissions_propriete` naît, liée à la procédure, sans demandeur de la société ; le nouveau propriétaire signe les attestations à la main (`comptes-et-equipe.md`, l. 102).
7. Une seule procédure en cours par société ; pendant elle, « Transmettre la propriété » et le changement de l'adresse de connexion du propriétaire sont refusés : « Une procédure de l'éditeur est en cours sur le compte du propriétaire. ».
8. Chaque étape s'inscrit au journal de l'éditeur et au journal d'audit de la société (D2).
9. Règles : `administration-de-l-editeur.md` (LR25.1), `comptes-et-equipe.md` (LR25.3), `connexion-et-securite.md` (LR25.4).

**Ce sur quoi repose la décision (à confirmer)**
- Feuille de route, étape 13 ; `inscription-et-verification.md`, l. 25 à 34 et 56.
- ANSSI, PG-078, R30 [S4].
- RGPD, art. 32 [S1].

**Questions au professionnel**
- Un transfert forcé décidé sur un extrait Kbis et un courrier au représentant légal, sans opposition, engage-t-il l'éditeur si le titulaire évincé conteste ?
- Faut-il garder les pièces plus de 30 jours après la décision, pour prouver la procédure en cas de litige ?

**État.** Décision de Claude du 13/12/2026, à confirmer.
```

### Texte de D5

```markdown
## D5 · La suspension par l'éditeur d'une société ou d'un établissement, et sa levée

**Question.** Pour quels motifs l'éditeur suspend-il une société ou un seul établissement, avec quel préavis, comment le dit-il, et qui lève la suspension ?

**Décision de Claude.** L'éditeur suspend, par deux opérateurs, une société ou un établissement pour un motif d'une liste fermée, après une mise en demeure de huit jours, sauf urgence ; la suspension se notifie le jour même au propriétaire et aux administrateurs de tous les établissements ; elle a les effets de la lecture seule ; seul l'éditeur la lève, par deux opérateurs ; une suspension pour impayé suit l'étude 24.

**Pourquoi**
- « Une partie peut suspendre l'exécution de son obligation dès lors qu'il est manifeste que son cocontractant ne s'exécutera pas à l'échéance et que les conséquences de cette inexécution sont suffisamment graves pour elle. Cette suspension doit être notifiée dans les meilleurs délais. » [S10, art. 1220] ; l'exception d'inexécution suppose une inexécution « suffisamment grave » [S10, art. 1219].
- `societe-et-etablissements.md`, l. 18 à 22 : lecture seule, obligations qui survivent ; une réouverture ne lève jamais une suspension de l'éditeur.
- L'étude 24 (D5) règle déjà l'impayé : cette décision ne touche que la suspension par l'éditeur.

**Ce que PILIQI fait**
1. Motifs (liste fermée) : « Sécurité » (compte compromis, attaque en cours), « Fraude ou usage contraire aux conditions », « Décision d'une autorité ou de justice », « Demande du représentant légal » (une société qui veut geler son activité) ; chacun avec sa justification et, sauf la demande, sa pièce.
2. Préavis : une mise en demeure de huit jours au propriétaire, par e-mail et « À faire », dit le motif et ce qu'il faut faire ; sans réponse ou sans correction, la suspension se fait. Sans préavis seulement pour la sécurité, une décision d'une autorité qui l'ordonne ou une fraude en cours (Q25.6).
3. Établissement seul : sa caisse, ses ventes et ses e-mails aux clients s'arrêtent ; le reste de la société continue ; son bandeau ne dit que « Cet établissement est suspendu par l'éditeur depuis le JJ/MM/AAAA. ».
4. Société : lecture seule de tous ses établissements (`societe-et-etablissements.md`, l. 18 à 21) ; la clôture automatique des journées, les exports et le départ restent possibles.
5. Notification le jour même, par e-mail et bandeau, au propriétaire et aux administrateurs de tous les établissements, avec la catégorie du motif et « Contacter l'éditeur » ; les autres comptes voient le seul bandeau ; le cabinet lié et l'expert-comptable déclaré voient « Suspendue ».
6. Levée : par deux opérateurs, avec sa justification ; notifiée de même ; jamais par une réouverture ni par un paiement (hors l'impayé). Les jours de suspension par l'éditeur, d'une société ou d'un établissement, ne se comptent pas dans l'abonnement, comme ceux de toute suspension (étude 24, D1, point 7).
7. Chaque geste au journal de l'éditeur et au journal d'audit de la société.
8. Règles : `administration-de-l-editeur.md` (LR25.1), `societe-et-etablissements.md` (LR25.5).

**Ce sur quoi repose la décision (à confirmer)**
- Code civil, art. 1219 et 1220 [S10].
- Conditions générales, partie « Suspension par l'éditeur » (CG25.2), à écrire par l'éditeur.
- Huit jours de préavis : choix de Claude.

**Questions au professionnel**
- Une suspension pour sécurité, sans faute de la société, peut-elle se fonder sur l'article 1220, ou seulement sur une clause des conditions générales ?
- Les jours d'une suspension pour sécurité, sans faute de la société, doivent-ils se rembourser ou seulement ne pas se compter ?

**État.** Décision de Claude du 13/12/2026, à confirmer.
```

### Texte de D6

```markdown
## D6 · Les statistiques de l'éditeur et les journaux du système

**Question.** Que peut savoir l'éditeur de l'usage de PILIQI, d'où le lit-il, et que gardent les journaux du système ?

**Décision de Claude.** Les statistiques ne sont que des comptes, pour tout le site, jamais un montant, jamais un nom ni un chiffre d'une société, jamais par société ; une tâche de la nuit les écrit dans une table du site. Les journaux du système ne portent aucune donnée personnelle et s'effacent au bout d'un an.

**Pourquoi**
- Un sous-traitant qui détermine lui-même les finalités d'un traitement en devient responsable [S1, art. 28, § 10] ; le chiffre d'affaires, les clients et les ventes d'une société sont traités pour elle seule.
- Les comptes du site (sociétés inscrites, validées, établissements ouverts) viennent des données dont l'éditeur est responsable (comptes, vérification : `comptes-et-equipe.md`, l. 26) et de son contrat ; un compte de documents, agrégé sur tout le site, sans aucune donnée personnelle, sert le fonctionnement du service ; il est dit au contrat (CS25.1).
- Les journaux du système : six mois à un an [S2, § 8], sans donnée excessive [S2, § 18]. Le plan fonde l'année sur le décret n° 2021-1362, qui vise les hébergeurs et les fournisseurs d'accès de la LCEN ; PILIQI n'en est probablement pas un ; le décret n'est pas lu (F25.9).
- `developpement.md`, l. 37 à 40 : les écrans lisent des tables de totaux, chaque table de totaux étant une table d'établissement (C25.12).

**Ce que PILIQI fait**
1. Table `statistiques_editeur_jour`, une ligne par jour : sociétés inscrites, validées, suspendues, résiliées, révoquées ; cabinets ; établissements ouverts, par territoire ; comptes actifs ; comptes avec double authentification ; comptes connectés dans la journée ; documents émis (nombre seul, tous types confondus) ; tickets Z produits ; procédures de l'éditeur ; ouvertures ; alertes. Aucun montant ; aucun nombre inférieur à 10 ne s'affiche par territoire (« moins de 10 »).
2. Chaque nombre vient d'une table de totaux ou d'un index, jamais d'une table de documents : les documents émis, de la ligne de la veille de `totaux_ventes_jour` de chaque établissement (son nombre de documents) ; les tickets Z, de `clotures_caisse` de la veille, qui sont eux-mêmes des totaux ; les sociétés, établissements et comptes, de `societes`, `etablissements` et `users` par l'index de leur état ; les comptes connectés, de la date de dernière connexion de `users`, par index ; les procédures, ouvertures et alertes, des tables de l'éditeur.
3. La tâche de la nuit, après la vérification d'intégrité, lit chaque établissement l'un après l'autre, par son identifiant, avec un filtre explicite, et ne garde que des nombres ; elle ne lit jamais une table de totaux par client, vendeur ou produit.
4. Les journaux du système (`journaux_systeme`) : source, gravité, résumé sans donnée personnelle, détail technique (sans corps de requête, sans adresse e-mail, sans identifiant de connexion), lu le et par ; `expire_le` un an après.
5. Les statistiques et les journaux du système ne se lisent que par l'administrateur de l'éditeur.
6. Règles : `administration-de-l-editeur.md` (LR25.1), `developpement.md` (LR25.9), `caisse-et-clotures.md` (LR25.7).

**Ce sur quoi repose la décision (à confirmer)**
- RGPD, art. 28, § 3, a et § 10 [S1].
- CNIL, délibération n° 2021-122, § 8 et § 18 [S2].

**Questions au professionnel**
- Le compte des documents émis, agrégé sur tout le site, est-il un traitement pour le compte des sociétés (à dire au contrat) ou de l'éditeur (à dire dans sa politique de confidentialité) ?
- PILIQI est-il, au sens de l'article 6 de la LCEN dans sa rédaction issue de la loi SREN (non lue), un hébergeur tenu de garder des données d'identification ?

**État.** Décision de Claude du 13/12/2026, à confirmer.
```

### Texte de D7

```markdown
## D7 · L'attestation de l'éditeur : une par établissement et par version majeure, établie au nom de son représentant légal

**Question.** Quand, pour quelle version et au nom de qui l'éditeur délivre-t-il l'attestation individuelle de la caisse ?

**Décision de Claude.** Une attestation par établissement et par version majeure de PILIQI, délivrée d'elle-même à la validation de la société ou à la création d'un établissement dans une société validée, puis à chaque version majeure ; établie au nom du représentant légal de l'éditeur, sur un modèle qu'il a signé une fois par version majeure.

**Pourquoi**
- L'attestation est individuelle, établie par l'éditeur ou son représentant légal ; un document prérempli et présigné par le représentant légal est admis, complété de l'identification de l'assujetti et de la date d'acquisition ; elle nomme le logiciel, sa version et la date d'acquisition [S8, § 370].
- Elle reste valable pour les versions mineures si elle nomme la racine de la version majeure et les subdivisions des versions mineures ; toute version majeure exige une nouvelle attestation [S8, § 380].
- `caisse-et-clotures.md`, l. 145 à 148 ; `cahier/4` · S17.

**Ce que PILIQI fait**
1. Le représentant légal de l'éditeur signe, dans l'espace de l'éditeur, le modèle de chaque version majeure (racine « 1 », versions mineures « 1.x ») ; son nom et sa qualité s'impriment sur chaque attestation.
2. À la validation d'une société, et à la création d'un établissement dans une société validée, PILIQI délivre l'attestation de chaque établissement, complétée de son identification, de la version majeure et de la date d'acquisition (date de la validation ou de la création).
3. À une nouvelle version majeure, chaque établissement ouvert reçoit sa nouvelle attestation le jour de sa mise en service ; l'ancienne reste téléchargeable.
4. Le PDF et son empreinte se gardent dix ans ; l'opérateur n'y intervient pas, sauf pour en redonner une copie ; « caisse sécurisée », jamais « certifiée ».
5. Le volet 2 se signe comme le dit `caisse-et-clotures.md`, l. 148.
6. Règles : `caisse-et-clotures.md` (LR25.7), `administration-de-l-editeur.md` (LR25.1).

**Ce sur quoi repose la décision (à confirmer)**
- BOI-TVA-DECLA-30-10-30-20260325, § 370, 375, 380 [S8].
- `cahier/4` · S17.

**Questions au professionnel**
- Pour un logiciel en ligne, la date de la validation de la société vaut-elle « date à laquelle le logiciel ou système a été acquis » ?
- Le modèle signé une fois par version majeure par le représentant légal, puis complété par PILIQI, entre-t-il dans le tempérament du § 370, prévu pour « l'achat physique du logiciel » ?

**État.** Décision de Claude du 13/12/2026, à confirmer ; complète S17.
```

### Texte de D8

```markdown
## D8 · La sécurité de l'espace de l'éditeur, et NIS 2

**Question.** Comment l'espace de l'éditeur se protège-t-il, et PILIQI est-il soumis à la directive NIS 2 ?

**Décision de Claude.** L'espace de l'éditeur a son adresse à part, ses en-têtes, sa liste d'adresses IP, ses limites d'essais et ses alertes, sans service extérieur. NIS 2 ne s'applique pas à un éditeur de moins de 50 personnes et de 10 millions d'euros au plus, sauf désignation ; PILIQI applique tout de même les mesures de l'ANSSI.

**Pourquoi**
- Les fournisseurs de services d'informatique en nuage sont à l'annexe I, point 8 (« Infrastructure numérique »), de la directive (UE) 2022/2555, et le considérant 33 y range le logiciel en tant que service [S5] ; la directive vise les entreprises « moyennes » et plus [S5, art. 2, § 1], sauf les cas du § 2, b à e ; la loi française de transposition n'est pas adoptée au 13/12/2026 [S6].
- L'ANSSI recommande un poste d'administration dédié [S3, R9], sans accès à Internet depuis ce poste [S3, R10], des journaux centralisés dans une zone à part [S3, R46, R47].
- La CNIL recommande des alertes sur les traces [S2, § 9].

**Ce que PILIQI fait**
1. Adresse : un sous-domaine propre à l'éditeur, jamais celui des sociétés ; ses cookies n'y valent que lui ; une adresse de l'éditeur ouverte sur le domaine des sociétés rend « Page introuvable. ».
2. Liste d'adresses IP : seules les adresses de la liste tenue par l'administrateur de l'éditeur ouvrent l'espace ; hors liste, « Page introuvable. » (Q25.2).
3. En-têtes : politique de sécurité du contenu stricte, sans aucun script extérieur ; aucune intégration en cadre ; transport sécurisé strict ; aucune mise en cache ; aucun référent envoyé.
4. Limites : dix essais de connexion par quart d'heure et par identifiant, trente par adresse IP ; chaque geste grave limité à dix par heure et par opérateur.
5. Alertes à chaque administrateur de l'éditeur, par e-mail et dans l'espace : connexion depuis une adresse IP nouvelle de la liste, cinq échecs de suite, rupture de la chaîne du journal, plus de 50 pages lues en une heure pendant une ouverture, geste à deux préparé hors des heures ouvrées.
6. Le poste de chaque opérateur sert à l'administration (une règle de l'éditeur, que PILIQI ne peut contrôler) ; l'avis de journalisation le rappelle.
7. Aucun outil extérieur d'administration, de surveillance ou de statistiques (Q25.7, ouverte pour le code).
8. Règles : `administration-de-l-editeur.md` (LR25.1), `outillage.md` (LR25.10).

**Ce sur quoi repose la décision (à confirmer)**
- Directive (UE) 2022/2555, art. 2, art. 6, annexe I, considérant 33 [S5] ; presse sur la transposition [S6] ; seuils de la PME lus à l'INSEE [S7], la recommandation 2003/361/CE non lue.
- ANSSI, PA-022 [S3] ; CNIL, délibération n° 2021-122 [S2].

**Questions au professionnel**
- La loi française de transposition, une fois promulguée, garde-t-elle les seuils de la directive pour les fournisseurs de services d'informatique en nuage ?
- L'éditeur, une fois au-dessus des seuils, serait-il « entité importante » : à quelle date et par quelle inscription ?

**État.** Décision de Claude du 13/12/2026, à confirmer ; à revoir à la promulgation de la loi.
```

### Texte de D9

```markdown
## D9 · Les procédures de l'éditeur à l'écran : mêmes contrôles, messages clairs, ce que voit chaque partie ; violations et demandes transmises

**Question.** Comment les procédures `editeur:*` passent-elles à l'écran, que voit chaque société touchée, et comment se tiennent le registre des violations et la transmission des demandes ?

**Décision de Claude.** Chaque procédure se fait à l'écran par l'action qui la fait aujourd'hui, avec ses contrôles, une justification de 20 caractères au moins, sa pièce gardée chiffrée et, pour un geste grave, deux opérateurs ; ses messages ne nomment ni commande ni option. Une procédure qui touche deux sociétés ne dit à aucune l'identité de l'autre. Le retrait d'un ticket Z non signé garde son contenu entier au journal des événements. L'éditeur tient le registre de ses violations.

**Pourquoi**
- Le code existant porte déjà les règles de chaque procédure ; un écran qui les recopierait divergerait.
- `isolation-et-lectures.md`, l. 75 à 86 : une unicité voulue ne se révèle que dans les cas listés.
- Le BOFiP veut des corrections par « plus » et « moins », sans modification directe des données d'origine, aucune suppression sans trace et la restitution des données dans leur état d'origine [S8, § 90, 130, 140].
- Le responsable documente toute violation [S1, art. 33, § 5] ; le sous-traitant prévient le responsable [S1, art. 33, § 2] ; `developpement.md`, l. 135 et 136.

**Ce que PILIQI fait**
1. Chaque procédure (N25.8) : une page qui dit la règle en une phrase, les champs, l'aperçu de ce qui changera et de ce que verra la société, la justification et la pièce ; le bouton « Préparer » (geste à deux) ou « Faire » ; l'action relit tout au moment de faire.
2. Révocation : la société révoquée lit « Votre société est révoquée : son SIREN n'était pas le vôtre. Vos documents restent consultables et téléchargeables. » ; l'entité correcte, quand elle s'inscrit, ne lit rien de la société révoquée.
3. Libération d'un SIRET : la société qui le réservait lit « Le SIRET de [établissement] a été libéré par l'éditeur. » ; son titulaire lit seulement que le SIRET est libre ; ni l'une ni l'autre ne lit le nom ou le SIREN de l'autre.
4. Correction d'un SIREN : la société lit « Votre SIREN a été corrigé par l'éditeur. » et son nouveau numéro ; l'autre inscription du même SIREN ne lit rien.
5. Retrait d'un ticket Z non signé : le journal des événements (JET 270 `ticket_z_non_signe`) garde, en plus du numéro, de la journée et du nombre de documents détachés, chaque total du ticket Z retiré, son grand total et son empreinte ; rien n'en disparaît.
6. Registre des violations de l'éditeur (`violations_editeur`) : la nature, les catégories et le nombre approximatif de personnes et d'enregistrements, les conséquences, les mesures, les dates (connue, CNIL prévenue, sociétés prévenues), le motif d'un retard ; la notification à chaque société suit l'étude 21 (D6).
7. Transmettre une demande : l'étude 21 (D3) ; l'écran ne montre que la société désignée par son SIREN ou sa dénomination exacte.
8. Règles : `administration-de-l-editeur.md` (LR25.1).

**Ce sur quoi repose la décision (à confirmer)**
- BOI-TVA-DECLA-30-10-30-20260325, § 90, 130, 140 [S8].
- RGPD, art. 33 [S1].
- Code existant, commit 32bc84a4.

**Questions au professionnel**
- Le retrait d'un ticket Z produit sans la clôture de sa journée, inscrit au journal des événements avec son contenu, respecte-t-il l'inaltérabilité, ou faut-il garder la ligne et l'annuler par une écriture « moins » ?

**État.** Décision de Claude du 13/12/2026, à confirmer.
```

### Compléments d'entrées existantes de `cahier/4`

| Entrée | Complément |
|---|---|
| S17 (l. 403, caisse sécurisée et attestation de l'éditeur) | Une attestation par établissement et par version majeure, au nom du représentant légal de l'éditeur, valable pour les versions mineures de sa racine, avec la date d'acquisition (D7, BOFiP § 370 et § 380) ; question au professionnel nouvelle : le retrait d'un ticket Z non signé, son contenu gardé au JET, respecte-t-il l'inaltérabilité (D9, § 90, 130, 140) ? |
| R8 (l. 2318, double authentification et appareil retenu) | Le propriétaire sans application ni code retrouve l'accès par la récupération de D4 : code du courrier, sept jours d'opposition, deux opérateurs ; jamais par le seul code |
| R23 (l. 2784, données de l'inscription et de la connexion) | L'éditeur est responsable de son journal, des comptes de ses opérateurs, des pièces d'une récupération et des statistiques du site ; il est sous-traitant pour les données lues pendant une ouverture (D2, D3, D6) |
| R25 (l. 2896, durées de conservation) | Pièces d'une récupération : 30 jours après la décision ; journal de l'éditeur : dix ans pour les actes, un an pour les connexions des opérateurs, trois ans pour les pages lues pendant une ouverture ; journaux du système : un an (D2, D4, D6) |
| R39 (l. 3445, inscription d'un cabinet à l'Ordre) | La décision de l'éditeur se prend sur l'écran de la procédure (N25.8), inscrite au journal de l'éditeur et au journal d'audit du cabinet (D2, D9) |

### Lignes du tableau récapitulatif

| Repère | Sujet | Décision | Règles | Maquette |
|---|---|---|---|---|
| D1 | Opérateurs de l'éditeur | Comptes individuels à part ; double authentification sans SMS ; 15 minutes et 8 heures ; deux rôles ; deux personnes pour chaque geste grave, chacune dans sa session | LR25.1 | N25.1, N25.7, N25.14 |
| D2 | Journal de l'éditeur | Ajout seul, chaîné, vérifié la nuit ; dix ans, un an, trois ans ; à la société : nature, date, catégorie du motif, jamais l'opérateur ni la pièce | LR25.1, LR25.6 | N25.12, E25.1, R25.1 |
| D3 | Accès aux données | Ouverture sur demande, pour un incident ou sur réquisition ; lecture seule, 24 heures, chaque page inscrite ; jamais les secrets ; la réquisition cachée seulement sur interdiction expresse | LR25.1, LR25.8 | N25.11, N25.19 |
| D4 | Récupération et transfert forcé | Justificatif ; courrier au représentant légal ; code ; sept jours d'opposition ; deux opérateurs | LR25.1, LR25.3, LR25.4 | N25.9, N25.20, E25.4 à E25.6 |
| D5 | Suspension par l'éditeur | Liste fermée de motifs ; huit jours de préavis sauf urgence ; notifiée le jour même ; levée par l'éditeur seul | LR25.1, LR25.5 | N25.10, E25.2, E25.7 |
| D6 | Statistiques et journaux du système | Comptes du site, sans montant ni société ; un an pour les journaux du système | LR25.1, LR25.7, LR25.9 | N25.13, N25.18 |
| D7 | Attestation de l'éditeur | Par établissement et par version majeure ; représentant légal ; date d'acquisition | LR25.1, LR25.7 | N25.15, E25.9 |
| D8 | Sécurité de l'espace ; NIS 2 | Adresse, IP, en-têtes, limites, alertes ; NIS 2 non applicable à un petit éditeur | LR25.1, LR25.10 | N25.1 |
| D9 | Procédures à l'écran | Mêmes actions ; messages sans commande ; aucune société n'apprend l'autre ; Z retiré gardé au JET ; registre des violations | LR25.1 | N25.8, N25.17 |

## 5. Questions à l'éditeur

Chaque question porte une option a recommandée, la plus sûre, qui s'applique sans réponse. Deux restent ouvertes : Q25.7 touche une décision écrite (`outillage.md`, l. 27 et 28 : chaque service extérieur se soumet à l'éditeur) ; Q25.10 oppose deux décisions écrites (la feuille de route et `societe-et-etablissements.md`, l. 25). Pour elles, l'option a ne vaut que pour les images.

### Q25.1 · Le second facteur des opérateurs

**Écrans.** N25.1, N25.14.

**Le contexte.** Les opérateurs ont le plus large accès de PILIQI. L'ANSSI recommande, pour un compte à privilèges, un facteur de possession avec un composant de sécurité qualifié ou certifié [S4, R39] ; `connexion-et-securite.md`, l. 43, ne prévoit aucune clé WebAuthn avant la production (décision de Claude, option recommandée).

**Les options.**
- **a. Recommandée : l'application d'authentification dès maintenant, une clé de sécurité (FIDO2) exigée de chaque opérateur à la mise en production, l'application restant en secours.**
  - Conséquences : rien ne change avant la production, comme le veut la l. 43 ; l'éditeur achète deux clés par opérateur ; l'écran de connexion a deux états.
- **b. Une clé de sécurité dès maintenant.**
  - Conséquences : contredit la l. 43 tant qu'elle n'est pas changée ; un paquet WebAuthn à soumettre (`outillage.md`, l. 27).
- **c. L'application seule, toujours.**
  - Conséquences : un second facteur que l'hameçonnage peut capter.

**État.** Option a par défaut.

### Q25.2 · L'adresse de l'espace de l'éditeur et la liste d'adresses IP

**Écrans.** N25.1, N25.14.

**Le contexte.** Une adresse à part et une liste d'adresses IP réduisent la surface ; elles supposent que l'éditeur travaille depuis des adresses fixes.

**Les options.**
- **a. Recommandée : un sous-domaine propre à l'éditeur et une liste d'adresses IP tenue dans l'espace par l'administrateur de l'éditeur, sans aucun service extérieur (ni réseau privé virtuel, ni bastion d'un prestataire).**
  - Conséquences : un opérateur hors de ses adresses ne travaille pas ; l'ajout d'une adresse est un geste à deux, inscrit au journal.
- **b. Le sous-domaine seul, sans liste d'adresses.**
  - Conséquences : l'espace reste joignable de partout, protégé par la seule authentification.
- **c. Un réseau privé virtuel ou un bastion d'un prestataire.**
  - Conséquences : un service extérieur, qui relève de Q25.7.

**État.** Option a par défaut.

### Q25.3 · Si l'éditeur n'a qu'un opérateur

**Écrans.** N25.6, N25.7, N25.14.

**Le contexte.** L'éditeur est aujourd'hui son créateur, seul ; le code exige deux opérateurs distincts pour cinq procédures, et D1 en ajoute. Avec un seul opérateur, aucun geste grave ne se fait.

**Les options.**
- **a. Recommandée : deux personnes toujours ; l'éditeur désigne une seconde personne de confiance (associé, expert-comptable, conseil), qui a un compte d'opérateur limité à l'approbation.**
  - Conséquences : la preuve des deux personnes reste entière ; la seconde personne signe l'engagement de confidentialité ; elle ne lit que le geste à approuver et ce qu'il touche ; hors du personnel de l'éditeur, elle agit sous son autorité par un contrat, ou elle est un sous-traitant ultérieur à inscrire à la liste et à annoncer aux sociétés [S1, art. 28, § 2 et § 4].
- **b. Un seul opérateur, chaque geste grave attendant 24 heures, avec un e-mail à une adresse de contrôle de l'éditeur.**
  - Conséquences : plus de preuve à deux ; le code existant change.
- **c. Un seul opérateur, sans délai.**
  - Conséquences : une seule personne peut révoquer, suspendre ou transférer une société.

**État.** Option a par défaut.

### Q25.4 · Une réquisition qui interdit d'informer la société

**Écrans.** N25.11, N25.19.

**Le contexte.** AD1 du plan montrait toujours l'ouverture au propriétaire. Le RGPD permet de ne pas informer quand le droit l'interdit pour des motifs importants d'intérêt public [S1, art. 28, § 3, a] ; l'article 11 du Code de procédure pénale tient au secret qui concourt à la procédure [S9].

**Les options.**
- **a. Recommandée : l'ouverture se cache au propriétaire seulement sur une interdiction expresse et écrite de l'autorité, déposée en pièce, jusqu'à la date qu'elle dit ou, à défaut, un an, puis l'éditeur redemande à l'autorité ; dès la fin de l'interdiction, le propriétaire est prévenu et lit l'ouverture.**
  - Conséquences : `ouvertures_editeur.cachee_jusqu_au` ; une alerte à l'administrateur de l'éditeur un mois avant ; la réponse est un export limité.
- **b. Toujours montrée (AD1).**
  - Conséquences : l'éditeur risque de violer un secret qui lui est imposé.
- **c. Jamais montrée.**
  - Conséquences : la société n'apprend jamais un accès à ses données, même après la procédure.

**État.** Option a par défaut ; question au professionnel dans D3.

### Q25.5 · Les durées du journal de l'éditeur

**Écrans.** N25.12, N25.19.

**Le contexte.** La CNIL recommande six mois à un an, jusqu'à trois ans dans les cas courants, plus quand le contrôle le justifie [S2, § 8, 16, 19] ; `cahier/1`, ENF-14, dit dix ans pour la piste d'audit ; les données de la société se gardent dix ans.

**Les options.**
- **a. Recommandée : dix ans pour les actes sur une société, une personne ou un référentiel ; trois ans pour les pages lues pendant une ouverture ; un an pour les connexions des opérateurs et les adresses IP.**
  - Conséquences : la société peut toujours prouver ce que l'éditeur a fait de ses données ; trois natures et trois termes.
- **b. Un an pour tout.**
  - Conséquences : un acte de l'éditeur sur une facture de dix ans ne se prouve plus.
- **c. Dix ans pour tout.**
  - Conséquences : des connexions gardées bien au-delà de la recommandation.

**État.** Option a par défaut.

### Q25.6 · Le préavis avant une suspension par l'éditeur

**Écrans.** N25.10, E25.2.

**Le contexte.** L'article 1220 du Code civil demande de notifier la suspension dans les meilleurs délais [S10] ; une suspension brutale coupe la caisse d'un commerce.

**Les options.**
- **a. Recommandée : une mise en demeure de huit jours, sauf pour la sécurité, une décision d'une autorité qui l'ordonne ou une fraude en cours, où la suspension est immédiate et notifiée le jour même.**
  - Conséquences : un état « Mise en demeure envoyée » ; une tâche qui suspend au terme, après la relecture de deux opérateurs.
- **b. Toujours immédiate, notifiée le jour même.**
  - Conséquences : plus simple ; plus de litiges.
- **c. Trente jours de préavis, sauf urgence.**
  - Conséquences : une fraude continue un mois.

**État.** Option a par défaut.

### Q25.7 · Des outils extérieurs d'administration, de surveillance ou de statistiques ?

**Écrans.** N25.2, N25.13, N25.18.

**Le contexte.** Un service de surveillance, de collecte de journaux, de statistiques de fréquentation, un bastion ou un réseau privé virtuel recevraient des données de PILIQI : `outillage.md`, l. 27 et 28, les soumet à l'éditeur un par un.

**Les options.**
- **a. Recommandée : aucun ; tout se fait dans PILIQI (journaux du système, alertes par e-mail, statistiques de la nuit).**
  - Conséquences : rien ne sort de PILIQI ; moins d'outillage pour suivre une panne.
- **b. Un outil de surveillance de la disponibilité, sans aucune donnée d'une société.**
  - Conséquences : un service à accepter et à inscrire au registre des sous-traitants s'il reçoit une donnée personnelle.
- **c. Un service de collecte de journaux et d'alertes.**
  - Conséquences : des journaux techniques hors de PILIQI ; contrat de sous-traitance, lieu d'hébergement.

**État.** Reste ouverte pour le code ; l'option a ne vaut que pour les images.

### Q25.8 · À qui va la propriété d'un transfert forcé ?

**Écrans.** N25.9, N13 (E25.5).

**Le contexte.** `comptes-et-equipe.md`, l. 96 à 101, ne transmet qu'à un administrateur actif ; dans un transfert forcé, le nouveau dirigeant n'a souvent aucun compte.

**Les options.**
- **a. Recommandée : au compte que le représentant légal désigne dans sa demande : un administrateur actif de la société, sinon un compte nouveau créé pour la personne qu'il nomme (lui-même ou son mandataire), par une invitation valable 24 heures, à une adresse différente de l'adresse de connexion de tout propriétaire.**
  - Conséquences : la règle de l'adresse unique tient ; l'ancien propriétaire devient administrateur.
- **b. Toujours à un compte nouveau du représentant légal.**
  - Conséquences : un administrateur de confiance ne peut pas devenir propriétaire.
- **c. Seulement à un administrateur actif.**
  - Conséquences : une société sans administrateur ne retrouve pas de propriétaire.

**État.** Option a par défaut.

### Q25.9 · Ce que la fiche d'une société montre à l'éditeur

**Écrans.** N25.4.

**Le contexte.** L'éditeur doit savoir qui joindre et quoi corriger ; il ne doit rien lire de l'activité sans ouverture (D3).

**Les options.**
- **a. Recommandée : l'identité (SIREN, dénomination, siège, type, état et dates), les établissements (nom, code, SIRET, territoire, activités, état), les comptes (nom, rôle, adresse de connexion du propriétaire, double authentification en service ou non, dernière connexion), la vérification, l'abonnement, les procédures et les ouvertures ; jamais un montant, un nombre de documents, un client, un produit.**
  - Conséquences : aucune lecture des tables de l'activité pour la fiche.
- **b. En plus, le nombre de documents émis par mois.**
  - Conséquences : une donnée de l'activité lue sans instruction ; à dire au contrat.
- **c. En plus, le chiffre d'affaires du mois.**
  - Conséquences : l'éditeur lit l'activité de chaque société ; responsable de ce traitement (art. 28, § 10).

**État.** Option a par défaut.

### Q25.10 · L'annulation d'une cession

**Écrans.** N25.8 (ligne « Annuler une cession »).

**Le contexte.** La feuille de route et le code (`AnnulerCessionAction`) annulent une cession enregistrée par erreur, avant toute opération qui la suit, par deux opérateurs : l'établissement reprend son ancien motif de fermeture ou devient « fermé temporairement », que la société peut rouvrir. `societe-et-etablissements.md`, l. 25, dit « Un établissement cédé ne se rouvre jamais. » et le `cahier/2` a le déclencheur `etablissements_cede_ne_se_rouvre_pas`. Deux décisions écrites se contredisent (C25.3).

**Les options.**
- **a. Recommandée : l'annulation reste, pour une cession enregistrée par erreur, avant toute opération qui la suit ; la l. 25 se complète : « sauf une cession annulée par la procédure de l'éditeur, qui n'a jamais eu lieu » ; le déclencheur laisse passer la seule annulation.**
  - Conséquences : l'erreur se corrige sans nouvel établissement ; la règle change.
- **b. Pas d'annulation : une cession saisie par erreur se corrige par un nouvel établissement.**
  - Conséquences : la feuille de route et le code changent ; l'établissement perd son code.
- **c. Annulation, l'établissement restant fermé pour cessation.**
  - Conséquences : l'annulation ne sert plus qu'au journal.

**État.** Reste ouverte : l'option a ne vaut que pour les images, l'écran marqué « Question ouverte ».

## 6. Écrans

### Ce qui vaut pour tous les écrans de la partie (dit ici une seule fois)

- L'espace de l'éditeur est nouveau : il se dessine au style nouveau de `ecrans.md` (modules 1 et 2), en clair et en sombre, à 1 280 et à 390 px ; les écrans existants de la société gardent leur aspect, complétés seulement ; ceux du cabinet se modernisent.
- L'espace de l'éditeur a son menu à lui : « Tableau de bord », « Sociétés », « À traiter », « Récupérations », « Ouvertures », « Abonnements », « Attestations », « Violations et demandes », « Journal de l'éditeur » ; pour l'administrateur de l'éditeur, aussi « Opérateurs », « Journaux du système », « Statistiques ». En tête, toujours : le nom de l'opérateur, son rôle, « Session jusqu'à HH:MM » et « Se déconnecter ».
- Chaque société, établissement, compte, procédure, ouverture se désigne par son uuid dans chaque adresse ; une adresse de l'éditeur ouverte par un compte d'une société, ou hors de la liste d'adresses IP, rend « Page introuvable. ».
- La fiche d'une société ne montre aucune donnée de son activité (Q25.9) ; l'activité ne se lit que dans une ouverture, dans le cadre rouge de D3.
- Un geste grave se « Prépare », puis attend « En attente d'un second opérateur » ; le second voit la demande dans « À traiter », relit l'aperçu et choisit « Approuver » ou « Refuser », double authentification redemandée ; le premier ne peut pas approuver le sien (le bouton ne se montre pas ; le serveur refuse : « Un autre opérateur doit approuver ce geste. »).
- Chaque procédure montre, avant de valider, « Ce que verra la société » : le texte exact de son journal d'audit, de son bandeau et de son e-mail.
- Chaque geste qui ne change que l'affichage (onglet, filtre, tri, détail d'une ligne, aperçu) n'appelle jamais le serveur (protocole, point 8).
- Les instants sont à l'heure de Paris dans l'espace de l'éditeur, avec le territoire de l'établissement quand il diffère ; dans la société, au calendrier de son territoire.
- Données fictives des images : opérateurs « Opérateur A » et « Opérateur B » (comptes fictifs `ed-admin`, `ed-ops` du plan), sociétés et SIREN fictifs de la maquette ; jamais une personne ou une société réelle.

### Écrans existants complétés

#### E25.1 · Journal d'audit de la société : les actes de l'éditeur

- **Image « Tel qu'il est »** : `modeles/ecrans/societe/102-journal-d-audit.webp` (vue) ; maquette `app-m1.js`, l. 1060 à 1112.
- **Tel qu'il est** : liste « Dernières actions » ; filtres Catégorie, Établissement, Origine (dont « L'éditeur ») ; colonnes Date, Catégorie, Action, Établissement, Auteur ; vue d'une entrée avec « Valeurs » et « Chaîne ».
- **Ajout** (après E24.11 de l'étude 24) :
  - une catégorie « Accès de l'éditeur » au filtre Catégorie ;
  - les actions de l'éditeur, auteur « L'éditeur » : « Inscription close », « Nouveau courrier envoyé », « Pièces examinées », « Société révoquée », « SIRET libéré », « Territoire corrigé », « SIREN corrigé », « Fin d'exercice changée », « Cession annulée », « Ticket Z non signé retiré », « Société suspendue par l'éditeur », « Établissement suspendu par l'éditeur », « Suspension levée », « Mise en demeure envoyée », « Récupération de l'accès du propriétaire : code saisi », « … opposée », « … faite », « Transfert de la propriété par l'éditeur », « Accès de l'éditeur ouvert », « Page lue par l'éditeur », « Accès de l'éditeur fermé », « Attestation délivrée », « Demande d'une personne transmise par l'éditeur », « Violation : avis de l'éditeur » ;
  - dans la vue d'une entrée de l'éditeur, un bloc « Intervention de l'éditeur » : la catégorie du motif (D2), la date, « Une question ? Contacter l'éditeur » ; jamais le nom de l'opérateur ni la pièce (F25.7).
- **Changé** : rien.
- **Retiré** : rien.
- **Vitesse** : rien de plus (index du journal existant).

#### E25.2 · Société suspendue par l'éditeur : motif, mise en demeure, levée

- **Image « Tel qu'il est »** : `en-cours/images-module-2/S1-societe-suspendue-clair-1280.webp` (vue).
- **Tel qu'il est** : pastille « Suspendue » ; bandeau rouge « Votre société est suspendue — Tous vos établissements sont en lecture seule… » ; cartes « Ce qui reste possible » et « Ce qui est arrêté » ; « Une question sur la suspension ? Contacter l'éditeur ».
- **Ajout** (après E24.2 de l'étude 24, qui ajoute la cause « impayé ») :
  - pastille « Suspendue par l'éditeur » ; sous le bandeau, pour le propriétaire et les administrateurs de tous les établissements : « Suspendue par l'éditeur le JJ/MM/AAAA · motif : [catégorie]. Seul l'éditeur peut lever cette suspension. » ; pour les autres comptes, le bandeau seul ;
  - avant la suspension, un bandeau orange « Mise en demeure de l'éditeur : [catégorie]. Sans réponse avant le JJ/MM/AAAA, votre société sera suspendue. » et « Répondre à l'éditeur » ;
  - après la levée, une fois, un bandeau vert « La suspension a été levée par l'éditeur le JJ/MM/AAAA. ».
- **Changé** : rien d'autre que E24.2.
- **Retiré** : rien.
- **Vitesse** : `suspensions_societe` (societe_id, levee_le nul), une ligne.

#### E25.3 · Société révoquée

- **Image « Tel qu'il est »** : `en-cours/images-module-2/S2-societe-resiliee-clair-1280.webp` (non ouverte par cette étude ; vue par l'étude 24, E24.3).
- **Tel qu'il est** (selon E24.3) : pastille « Résiliée le … », bandeau gris de la conservation, carte « Télécharger vos documents ».
- **Ajout** : la variante « Révoquée » : pastille « Révoquée le JJ/MM/AAAA » ; bandeau « Votre société est révoquée : son SIREN n'était pas le vôtre. Vos documents restent consultables et téléchargeables pendant leur durée légale. » ; ni le nom ni le SIREN d'une autre société ; « Contacter l'éditeur ».
- **Changé** : rien.
- **Retiré** : pour la variante révoquée, « Réactiver » (E24.3) ne se montre pas.
- **Vitesse** : rien de plus.

#### E25.4 · « Plus d'application ni de code » du propriétaire : la récupération, telle qu'elle se passe

- **Image « Tel qu'il est »** : `en-cours/images-module-2b/D6-2fa-plus-de-code-proprietaire-clair-1280.webp` (vue).
- **Tel qu'il est** : la page qui envoie le propriétaire vers la procédure de l'éditeur, avec « Le code de ce courrier vous rendra l'accès et remettra à zéro votre double authentification. ».
- **Ajout** : les étapes, numérotées : « 1. Vous faites la demande, avec un extrait Kbis de moins de trois mois et une pièce d'identité. 2. L'éditeur envoie un courrier recommandé au représentant légal, au siège. 3. Le code du courrier se saisit sur sa page. 4. Les administrateurs de la société sont prévenus : ils ont sept jours pour s'opposer. 5. L'éditeur termine, et vous écrit à votre nouvelle adresse. » ; « Faire la demande » (N13, E25.5).
- **Changé** : la phrase devient « Le code de ce courrier prouve que la demande vient de la société ; sept jours plus tard, sans opposition, l'éditeur vous rend l'accès et remet à zéro votre double authentification. » (F25.1).
- **Retiré** : rien d'autre.
- **Vitesse** : rien.

#### E25.5 · « Aide et contact » : la demande de récupération ou de transfert

- **Image « Tel qu'il est »** : `en-cours/images-module-2b/N13-aide-et-contact-recuperation-clair-1280.webp` (vue).
- **Tel qu'il est** : encadré « Récupération de l'accès du propriétaire… l'éditeur répond par courrier recommandé au représentant légal » ; quatre cartes, dont « Je n'ai plus accès au compte du propriétaire » ; « Nous écrire » par e-mail ou par courrier.
- **Ajout** :
  - une carte « Le dirigeant a changé » (transfert forcé) ;
  - pour les deux cartes, un formulaire de PILIQI : nom, adresse e-mail, SIREN, nature, pièces (extrait Kbis ou avis de situation de moins de trois mois, pièce d'identité, mandat s'il n'est pas le représentant légal), compte désigné pour un transfert (un administrateur par son nom, ou « Créer un compte pour moi », Q25.8) ;
  - la réponse, la même que le SIREN soit inscrit ou non : « Votre demande est reçue. Si une société de ce SIREN utilise PILIQI, l'éditeur vous répond sous dix jours. » ;
  - les étapes de E25.4.
- **Changé** : rien.
- **Retiré** : rien.
- **Vitesse** : une écriture ; aucune lecture de `societes` qui se verrait dans la réponse (même durée de réponse, travail en file).

#### E25.6 · Page du code d'une procédure : récupération et transfert

- **Image « Tel qu'il est »** : `en-cours/images-module-2/K6-code-procedure-editeur-clair-1280.webp` (vue).
- **Tel qu'il est** : « Objet du courrier : récupération de l'accès du propriétaire… l'éditeur poursuit ensuite la procédure et vous contacte » ; champs SIREN et Code ; « Valider » ; « Le code est reconnu : l'éditeur poursuit la procédure et vous contacte. ».
- **Ajout** : pour la récupération et le transfert forcé, après un code juste : « Le code est reconnu. Le propriétaire et les administrateurs de la société sont prévenus ; sans opposition avant le JJ/MM/AAAA à HH h, l'éditeur termine la procédure et vous écrit. » ; un code faux ou périmé garde le message d'aujourd'hui, sans rien dire de la société.
- **Changé** : rien.
- **Retiré** : rien.
- **Vitesse** : `codes_confirmation` (siren, motif), une ligne.

#### E25.7 · Établissements : « Suspendu par l'éditeur »

- **Image « Tel qu'il est »** : `en-cours/images-module-1/A-etablissements-clair-1280.png` (non ouverte).
- **Tel qu'il est** : la liste des établissements de la société, leur état.
- **Ajout** : la pastille « Suspendu par l'éditeur » ; en survol ou au toucher, « depuis le JJ/MM/AAAA · motif : [catégorie] » pour le propriétaire et les administrateurs de tous les établissements ; « Rouvrir » et « Fermer » ne se montrent pas sur un établissement suspendu ; dans l'établissement, le bandeau « Cet établissement est suspendu par l'éditeur depuis le JJ/MM/AAAA. ».
- **Changé** : rien.
- **Retiré** : rien.
- **Vitesse** : `etablissements` (statut), déjà lu.

#### E25.8 · Tableau de bord de la société : l'« À faire » des actes de l'éditeur

- **Image « Tel qu'il est »** : `modeles/ecrans/societe/075-bonjour-j-morel.webp` (non ouverte).
- **Tel qu'il est** : le tableau de bord, son « À faire ».
- **Ajout**, pour le propriétaire et les administrateurs de tous les établissements :
  - « Une récupération de l'accès du propriétaire est en cours : vous pouvez vous y opposer jusqu'au JJ/MM à HH h. » et « Je m'oppose » (N25.20) ;
  - pour le propriétaire seul : « L'éditeur consulte votre société en lecture seule jusqu'à HH h. » et « Voir l'accès » (N25.19) ;
  - « Mise en demeure de l'éditeur : répondez avant le JJ/MM. » (D5) ;
  - « Une nouvelle attestation de l'éditeur est prête pour [établissement] (version majeure N). » (D7).
- **Changé** : rien.
- **Retiré** : rien.
- **Vitesse** : `recuperations_propriete` (societe_id, statut) ; `ouvertures_editeur` (societe_id, statut) ; une ligne chacune.

#### E25.9 · Attestation de l'éditeur à signer : la version majeure et le signataire

- **Image « Tel qu'il est »** : `en-cours/images-module-06/N6.7-attestation-a-signer-clair-1280.webp` (non ouverte ; texte lu dans `N6.7-attestation-a-signer.html`).
- **Tel qu'il est** : « Attestation individuelle de l'éditeur » : Établissement, SIRET, « Version de PILIQI 1.4.0 », « Établie le 15/01/2027 », « Télécharger l'attestation (PDF) » ; « Volet 2 · signature du représentant légal », signataire, état « À signer », mot de passe, « Signer le volet 2 » ; « Ce que dit la loi ».
- **Ajout** : « Version majeure 1 (versions 1.x) » ; « Date d'acquisition : JJ/MM/AAAA » ; « Établie par [nom], représentant légal de [éditeur] » ; la liste des attestations de l'établissement, une par version majeure, l'ancienne téléchargeable.
- **Changé** : « Version de PILIQI 1.4.0 » devient « Version majeure 1 (versions 1.x), mise en service : 1.4.0 » (D7).
- **Retiré** : rien.
- **Vitesse** : `attestations_editeur` (etablissement_id).

### Écrans du cabinet à moderniser

#### R25.1 · Journal du cabinet et journal d'un dossier : les actes de l'éditeur

- **Images « Tel qu'il est »** : `modeles/ecrans/cabinet/215-journal-d-audit.webp` et `modeles/ecrans/cabinet/221-journal-d-audit.webp` (non ouvertes ; noms tirés de `PARTIES-ET-ECRANS.md`) ; maquette `app-cabr2.js`, l. 304 (« Code d'activité du cabinet contrôlé », auteur « L'éditeur »).
- **Ce que je vais faire** : au style nouveau, les actes de l'éditeur sur le cabinet (contrôle du code d'activité, vérification, refus ou radiation de l'inscription à l'Ordre, revérification annuelle, suspension, récupération, ouverture), auteur « L'éditeur », avec le bloc « Intervention de l'éditeur » de E25.1 ; le journal d'un dossier n'en montre aucun acte sur le client.

#### R25.2 · Menu du cabinet : « Assistance de PILIQI » et opposition

- **Image « Tel qu'il est »** : `modeles/ecrans/cabinet/209-cabinet-exemple.webp` (non ouverte).
- **Ce que je vais faire** : au style nouveau, le lien « Assistance de PILIQI » (N25.19, pour l'espace du cabinet) au propriétaire du cabinet ; dans l'« À faire » du propriétaire et des administrateurs du cabinet, les lignes de E25.8 ; la page d'opposition (N25.20) pour le cabinet.

### Écrans nouveaux

Chacun : « Image à faire accepter. » Ils reprennent toute la liste « Écrans à créer » du plan (N25.1 à N25.5, N25.8, N25.9, N25.11 à N25.13, N25.15, N25.16, N25.18, N25.19) et y ajoutent l'approbation d'un geste à deux (N25.7), la suspension (N25.10), les opérateurs (N25.14), les violations et demandes (N25.17) et l'opposition (N25.20). L'espace de l'éditeur n'entre jamais dans la démonstration publique.

**N25.1 · Connexion de l'opérateur, double authentification, avis de journalisation**

- Adresse de l'éditeur seulement. « Espace de l'éditeur » ; identifiant, mot de passe ; puis le code (ou, à la production, la clé, Q25.1) ; un seul message d'échec : « Identifiant, mot de passe ou code incorrect. » ; après dix essais : « Trop d'essais. Réessayez dans N minutes. ».
- À la première connexion : choix du mot de passe, mise en service de la double authentification, puis l'engagement de confidentialité et l'avis de journalisation (« Chacun de vos gestes et chaque page que vous lisez dans une société s'inscrivent au journal de l'éditeur. »), « J'accepte » daté.
- États : invité ; actif ; mot de passe à changer ; compte suspendu (« Votre compte est suspendu : voyez l'administrateur de l'éditeur. ») ; session fermée (« Votre session s'est fermée après 15 minutes sans geste. »).

**N25.2 · Tableau de bord de l'éditeur**

- Blocs : « À traiter » (nombre et lien : codes saisis, pièces à examiner, oppositions qui finissent dans 24 heures, gestes à approuver, demandes transmises, ouvertures demandées) ; « Alertes » (Z non signé, écart de la vérification de la nuit, rupture de chaîne, connexion inhabituelle), chacune avec la société par son nom et un lien par uuid ; « Aujourd'hui » (quelques comptes de N25.18).
- Vide : « Rien à traiter. ».

**N25.3 · Sociétés : liste et recherche**

- Un champ : SIREN (9 chiffres), SIRET (14 chiffres), dénomination (trois lettres au moins) ou adresse e-mail ; filtres rapides par état (en attente de code, validée, suspendue, résiliée, révoquée, close) et par type (entreprise, cabinet) ; 25 par page : dénomination, SIREN, type, état, nombre d'établissements, validée le.
- États : vide (« Aucune société. ») ; aucun résultat (« Aucune société ne répond à « … ». ») ; trop court (« Tapez trois lettres au moins. »).

**N25.4 · Fiche d'une société, côté éditeur**

- En tête : dénomination, SIREN, type, pastille de l'état, siège ; boutons selon l'état (« Préparer une suspension », « Lever la suspension », « Envoyer un courrier », « Ouvrir un accès »…).
- Onglets : « Identité et état » ; « Établissements » (nom, code, SIRET, territoire, activités, état, attestation ; « Suspendre cet établissement ») ; « Comptes » (nom, rôle, adresse de connexion du propriétaire, double authentification, dernière connexion ; jamais un mot de passe ni un secret) ; « Vérification » (courriers, codes, pièces) ; « Abonnement » (étude 24) ; « Procédures » (journal de l'éditeur de la société) ; « Ouvertures ».
- États : inscription en attente de son code ; validée ; suspendue pour impayé ; suspendue par l'éditeur ; mise en demeure ; résiliée ; révoquée ; inscription close. Rien de l'activité (Q25.9).

**N25.5 · Fiche d'un compte d'une société, côté éditeur**

- Nom, rôle, établissements autorisés, double authentification (en service, remise à zéro le…), sessions ouvertes (nombre), dernières connexions (date, sans adresse IP au-delà d'un an) ; aucun geste ici, hors « Préparer une récupération » pour le propriétaire.

**N25.6 · Modèle d'une procédure**

- Titre, la règle en une phrase, la société et l'établissement visés ; les champs propres ; « Justification » (20 caractères au moins) ; « Pièce » (PDF ou image, chiffrée) ; « Ce qui va changer » (avant, après) ; « Ce que verra la société » (journal, bandeau, e-mail) ; « Préparer » ou « Faire ».
- États : brouillon ; refusé par un contrôle (le message, en alerte claire) ; en attente d'un second opérateur ; fait.

**N25.7 · « À traiter » : approuver un geste à deux**

- Liste des gestes en attente : action, société, préparé par, il y a combien, expire à ; la page d'un geste : tout N25.6 en lecture, « Approuver » ou « Refuser » (motif), double authentification redemandée.
- États : en attente ; approuvé et fait ; refusé ; expiré ; refusé par le contrôle (« La situation a changé depuis la préparation : rien n'est fait. Préparez-le de nouveau. »).

**N25.8 · Les procédures, une par une**

| Procédure (règle ; code existant) | Champs | Contrôles et refus (à l'écran) | Deux opérateurs | Courrier ou e-mail | Ce que voit la société |
|---|---|---|---|---|---|
| Clore une inscription, pour refus ou type d'activité choisi par erreur (`inscription-et-verification.md`, l. 45 à 47 ; `CloreLInscriptionAction`) | Motif (« Refusée », « Type d'activité choisi par erreur ») | « Cette inscription n'attend plus de code : elle est déjà validée, close ou révoquée. » | Non | E-mail au propriétaire | Inscription close, motif ; SIREN libéré |
| Examiner les pièces déposées (`ExaminerLesPieces`, `ConsulterLesPieces`) | Décision, motif | Pièces illisibles ou incomplètes : « Les pièces ne permettent pas de décider : demandez-en d'autres. » | Non | E-mail au propriétaire | « Pièces examinées », décision |
| Envoyer un nouveau courrier, ou traiter à la main un courrier non reçu (`EnvoyerUnCourrier`) | Objet (vérification, récupération, libération d'un SIRET, révocation, examen d'un SIREN) ; SIREN ou SIRET visé selon l'objet | « Un nouveau courrier pourra être demandé à partir du JJ/MM, quinze jours après le premier. » ; « Le répertoire Sirene ne répond pas : le courrier n'est pas parti, réessayez dans quelques minutes. » | Non | Courrier recommandé | « Nouveau courrier envoyé » |
| Révoquer une société qui a pris le SIREN d'un autre (`RevoquerSocieteAction`) | — | « Cette société est déjà révoquée. » ; « Cette inscription n'est pas validée : elle se clôt, ce qui libère son SIREN. » ; « Le code de révocation n'a pas été saisi depuis moins de trente jours : envoyez d'abord le courrier au représentant légal, au siège. » | Oui | Courrier de révocation ; e-mail au propriétaire | E25.3 ; rien de l'autre entité |
| Libérer le SIRET d'un établissement fermé pour cessation, pour un nouvel établissement sur un autre territoire (`LibererLeSiretAction`) | Établissement | « Le SIRET de cet établissement est déjà libéré. » ; « Cet établissement n'est pas fermé pour cessation : la société le ferme d'abord. » ; « Cet établissement n'a encore numéroté aucun document : corrigez son territoire. » ; « Le répertoire Sirene situe l'établissement dans son territoire : son SIRET ne se libère pas. » | Non | E-mail au propriétaire | « SIRET libéré » |
| Libérer un SIRET saisi par erreur (`LibererUnSiretSaisiParErreur`) | SIRET | « Le code du courrier de libération n'a pas été saisi depuis moins de trente jours, ou il a déjà servi : envoyez d'abord le courrier au titulaire de ce SIRET, à son siège. » ; « Ce SIRET n'est réservé par aucun établissement de cette société. » ; « Ce SIRET est encore celui d'un établissement ouvert ou fermé temporairement. » | Oui | Courrier au titulaire ; e-mail au propriétaire | « Le SIRET de [établissement] a été libéré par l'éditeur. » ; rien du titulaire |
| Corriger le territoire d'un établissement sans document (`CorrigerLeTerritoireAction`) | Établissement | « Cet établissement a déjà numéroté des documents : son territoire ne se corrige plus ; la société le ferme pour cessation, puis l'éditeur libère son SIRET. » ; « Le répertoire Sirene situe l'établissement dans son territoire : rien à corriger. » | Non | E-mail au propriétaire | « Territoire corrigé » |
| Vérifier, refuser l'inscription d'un cabinet à l'Ordre, constater sa radiation, revérifier chaque année (`VerifierLInscriptionALOrdre`, `RefuserLInscriptionALOrdre`, `RetirerLInscriptionALOrdre` ; `cahier/4` · R39) | Voie (annuaire, attestation du conseil régional), motif | Selon les actions | Non | E-mail au propriétaire du cabinet | Journal du cabinet (R25.1) |
| Contrôler le type et le code d'activité (`inscription-et-verification.md`) | Décision | — | Non | E-mail au propriétaire | « Code d'activité contrôlé » |
| Examiner un SIREN (`ExaminerSirenAction`) | SIREN correct, décision (erreur, pas d'erreur) | « Cette société est révoquée : son SIREN ne s'examine ni ne se corrige plus. » ; « Le code d'examen n'a pas été saisi depuis moins de trente jours : envoyez d'abord le courrier au représentant légal de l'entité correcte, à son siège. » | Non | Courrier à l'entité correcte | Rien avant la correction |
| Corriger un SIREN, régularisation (`CorrigerSirenAction`) | Nouveau SIRET de chaque établissement ; n° de TVA ou « reste celui de l'assujetti unique » | « Aucun examen n'a conclu à une erreur pour ce SIREN : examinez-le d'abord. » ; « Chaque établissement ouvert ou fermé temporairement reçoit un nouveau SIRET, et un seul. » ; « Donnez le nouveau n° de TVA, ou confirmez qu'il reste celui de l'assujetti unique : pas les deux. » ; « Des factures ont été émises depuis l'examen : examinez de nouveau le SIREN. » | Oui | E-mail au propriétaire | « Votre SIREN a été corrigé par l'éditeur. » ; rien de l'autre inscription |
| Changer légalement la fin de l'exercice (`ChangerFinExerciceAction` ; `caisse-et-clotures.md`, l. 88 à 92) | Nouvelle fin, date de la décision, organe, expert-comptable consulté, dépôt au registre | Les messages de l'action, sans changement (aucune commande citée) ; « Un cabinet d'expertise comptable n'a pas d'exercice dans PILIQI : il n'a ni établissement de vente ni document de vente. » | Non | E-mail au propriétaire | « Fin d'exercice changée » |
| Annuler une cession (`AnnulerCessionAction`) — **question ouverte Q25.10** | Établissement | « Cet établissement n'a pas été cédé. » ; « Une opération a suivi la cession dans cet établissement (un document, un paiement ou un mouvement de stock) : la cession ne s'annule plus. » | Oui | E-mail au propriétaire | « Cession annulée » |
| Retirer un ticket Z non signé (`RetirerUnTicketZNonSigneAction` ; `caisse-et-clotures.md`, l. 77, 141) | Établissement, numéro du ticket Z | « Aucun ticket Z de ce numéro dans cet établissement. » ; « Ce ticket Z est signé par la clôture de sa journée : il ne se retire jamais. » | Oui | E-mail au propriétaire | « Ticket Z non signé retiré », puis le vrai ticket Z ; son contenu gardé (D9) |
| Transmettre une demande d'une personne (étude 21, D3) | SIREN ou dénomination exacte, demande | « Aucune société ne répond exactement : demandez à la personne le SIREN. » | Non | E-mail et « À faire » de la société | Étude 21 |
| Violation (N25.17 ; étude 21, D6) | Faits, effets, sociétés touchées | — | Non (deux pour clore) | Avis à chaque société touchée | Étude 21 |
| Charger un référentiel du site (`outillage.md`, l. 54) | Fichier, source, date de lecture | Le format et les dates (une ligne qui a servi ne change plus) | Non | — | Rien |
| Suspendre ou lever (N25.10) ; récupération et transfert (N25.9) ; ouverture (N25.11) ; avoir de PILIQI et virement reçu (N25.16) | Leur écran | Leur écran | Oui (sauf virement reçu) | Leur écran | Leur écran |

**N25.9 · Récupérations et transferts forcés**

- Liste : société, nature, état (D4), demandée le, échéance (code avant le…, opposition jusqu'au…) ; tri par échéance.
- Page d'une procédure : le demandeur (nom, adresse), les pièces (chiffrées, ouvertes dans la page, jamais téléchargées), la comparaison au registre national des entreprises (représentant légal inscrit, siège), « Refuser » (motif) ou « Envoyer le courrier » ; puis l'état du code, l'opposition et son compte à rebours ; puis « Préparer la décision » (geste à deux) ; le compte cible (Q25.8).
- États : de D4 ; « Opposée le JJ/MM » sans le nom de qui s'est opposé ; « Abandonnée (code non saisi en 30 jours) ».

**N25.10 · Suspendre une société ou un établissement, lever la suspension**

- Champs : la société ou l'établissement, le motif (liste fermée de D5), la justification, la pièce, « Sans préavis » (seulement pour les trois motifs d'urgence), la date de la mise en demeure ; l'aperçu de E25.2 ou E25.7.
- États : mise en demeure envoyée (terme le…) ; prête à suspendre ; suspendue ; levée.

**N25.11 · Ouvertures**

- Liste : société, établissement ou « Espace de la société », origine, motif, état, ouverte par, jusqu'à.
- « Ouvrir un accès » (incident, réquisition : geste à deux ; demande du propriétaire : « Prendre la demande »).
- Le cadre de lecture : bandeau rouge fixe « Lecture seule de l'éditeur · [société] · [motif] · jusqu'à HH:MM » et « Fermer l'accès » ; les pages de la société, sans aucun bouton d'écriture ; les pages interdites (D3, point 3) rendent « Cette page n'est jamais ouverte à l'éditeur. ».
- Réquisition : l'export limité (champs choisis, période), un PDF et un CSV, leur empreinte ; « Cachée à la société jusqu'au JJ/MM » sous Q25.4.
- États : demandée ; ouverte ; fermée par le propriétaire ; fermée par l'opérateur ; échue ; refusée ; cachée (réquisition).

**N25.12 · Journal de l'éditeur**

- 50 par page : instant, opérateur (et second), action, société (lien par uuid), résultat ; filtres (opérateur, action, société, période) ; la vue d'une ligne : justification, pièce, valeurs, chaîne (« Vérifiée cette nuit ») ; aucun geste d'écriture.

**N25.13 · Journaux du système**

- Administrateur de l'éditeur seul. Non lus d'abord : instant, source, gravité, résumé ; « Marquer comme lu » ; filtre par gravité ; « S'efface le JJ/MM/AAAA ».

**N25.14 · Opérateurs**

- Administrateur de l'éditeur seul. Liste : nom, identifiant, rôle, état, dernière connexion, revu le ; « Inviter un opérateur » (geste à deux) ; « Changer le rôle », « Désactiver » (geste à deux ; « Le dernier administrateur actif ne se désactive pas. ») ; « Revoir » (trimestriel) ; « Adresses IP autorisées » (Q25.2, geste à deux).

**N25.15 · Attestations de l'éditeur**

- Le modèle de chaque version majeure, son PDF et sa signature par le représentant légal (« Signer le modèle de la version majeure N ») ; la liste des attestations délivrées (établissement, société, version majeure, date d'acquisition, délivrée le) ; « Redonner une copie ».
- États : modèle à signer ; à délivrer ; délivrée ; à renouveler.

**N25.16 · Abonnements et factures de l'éditeur** (laissés par l'étude 24)

- Vue du mois : factures émises, payées, en retard, rejetées, suspensions pour impayé (M24.37) ; « Émettre un avoir de PILIQI » (geste à deux ; M24.6) ; « Noter un virement reçu » (M24.17) ; la page d'une facture de PILIQI (N24.6 de l'étude 24) ; la levée d'une suspension pour impayé se fait seule au paiement (étude 24, D5).
- Le code attend Q24.1, Q24.4 et Q24.5.

**N25.17 · Violations et demandes transmises**

- Violations : le registre (D9) ; une page par violation : faits, données, personnes et sociétés touchées (nombre), mesures, dates, « CNIL prévenue le », « Sociétés prévenues le » ; « Prévenir les sociétés touchées » ; clore (geste à deux).
- Demandes transmises : la liste (étude 21, D3), la société désignée, l'état.

**N25.18 · Statistiques**

- Administrateur de l'éditeur seul. Les comptes de D6, par jour, semaine, mois ; par territoire (« moins de 10 » sous dix) ; aucun montant, aucune société ; des graphiques de la table `statistiques_editeur_jour`, aucun appel au serveur pour changer de période déjà chargée.

**N25.19 · Côté société : « Assistance de PILIQI »**

- Propriétaire seul ; menu de la société (et du cabinet, R25.2). « Permettre à l'éditeur de consulter votre société en lecture seule, pour 24 heures au plus. » ; choix « Toute la société » ou un établissement ; motif ; double authentification ; « Ouvrir l'accès ».
- La liste des ouvertures : origine, motif, début, fin, « Pages lues » (liste : page, instant), « Fermer l'accès ».
- États : aucune ; demandée (« L'éditeur n'a pas encore commencé. ») ; en cours (« jusqu'à HH:MM ») ; fermée ; échue ; incident (« Ouvert par l'éditeur pour un incident le JJ/MM. ») ; réquisition révélée (« Ouvert le JJ/MM pour répondre à la réquisition d'une autorité. »).

**N25.20 · Côté société : s'opposer à une récupération ou à un transfert**

- Ouverte par le lien de l'e-mail ou l'« À faire », connecté, au propriétaire et aux administrateurs de tous les établissements ; « Une récupération de l'accès du propriétaire [ou : un transfert de la propriété] a été demandé. Le code du courrier a été saisi le JJ/MM. Sans opposition avant le JJ/MM à HH h, l'éditeur la termine. » ; « Je m'oppose » (double authentification) ; ni le nom du demandeur ni ses pièces.
- États : en cours ; opposée (« Vous vous êtes opposé le JJ/MM. La procédure est arrêtée. ») ; terminée ; arrêtée par un autre compte.

### Défauts

Chaque défaut se propose à l'éditeur avec son image corrigée, dessinée à part, comme une question dont la correction est la recommandation, qui s'applique sans réponse (`nouveau-piliqi.md`).

| Repère | Où | Ce qui ne va pas | Correction |
|---|---|---|---|
| F25.1 | Image D6 (`en-cours/images-module-2b/D6-2fa-plus-de-code-proprietaire-clair-1280.webp`) et son texte à l'étude 2 (l. 884) | « Le code de ce courrier vous rendra l'accès et remettra à zéro votre double authentification. » : un code juste ne connecte personne (K6) et sept jours d'opposition viennent avant (feuille de route, étape 13) | E25.4 : « Le code de ce courrier prouve que la demande vient de la société ; sept jours plus tard, sans opposition, l'éditeur vous rend l'accès et remet à zéro votre double authentification. » |
| F25.2 | Messages de refus des actions de l'éditeur (code, commit 32bc84a4) | Ils nomment des commandes et des options (`editeur:societe:clore`, `editeur:courrier:envoyer --motif=…`, `--decision=erreur`, `--siret=CODE:SIRET`, `--numero-tva`, `--assujetti-unique`, `--siren`, `type_errone`) et disent « magasin » | Réécrits pour l'écran (tableau ci-dessous) ; les commandes de secours gardent leur aide à part |
| F25.3 | `cahier/5`, 2.6 « Authentification », l. 188 | « Garde unique `web` », alors que la dernière ligne du même paragraphe (l. 194), la feuille de route et L84 veulent des comptes de l'éditeur distincts | « Deux gardes : `web` pour les comptes des sociétés et des cabinets, `editeur` pour les opérateurs (L84) » |
| F25.4 | Plan, `journal_editeur` (`cahier/2` de la branche) | `societe_id` et `etablissement_id` en clés simples ; ni chaîne ni terme | Clé composée (societe_id, etablissement_id) vers `etablissements` ; chaîne HMAC ; `expire_le` (M25.41) |
| F25.5 | Plan, `recuperations_propriete.justificatif_empreinte` | Seule l'empreinte du justificatif se garde : l'éditeur ne peut ni le relire ni le produire | Pièces chiffrées, effacées 30 jours après la décision (D4) |
| F25.6 | `cahier/2` courant | Pas de registre des violations de l'éditeur (art. 33, § 5) ; seulement `violations_signalees`, par société | Table `violations_editeur` (D9) |
| F25.7 | Maquette, journal d'audit de la société (`app-m1.js`, l. 1060 à 1112) | Le filtre « Origine : L'éditeur » existe, mais aucune action de l'éditeur ni le bloc « Intervention de l'éditeur » | E25.1 |
| F25.8 | Plan, transfert forcé par `transmissions_propriete` | `demandee_par` est obligatoire et désigne un compte (`users`) : un opérateur n'en est pas un | `demandee_par` facultatif, `recuperation_id`, l'un des deux exactement (M25.41) |
| F25.9 | Plan, `journaux_systeme` (« un an, décret n° 2021-1362 ») | Ce décret vise les fournisseurs d'accès et les hébergeurs de la LCEN (art. 6) ; il n'est pas lu, et PILIQI n'en est probablement pas un | Fonder l'année sur la CNIL, délibération n° 2021-122, § 8 (D6) ; question au professionnel |
| F25.10 | Plan, `attestations_editeur` (« une par version », unique (etablissement_id, version_logiciel), opérateur) | Une attestation vaut pour les versions mineures de sa racine ; une nouvelle n'est due qu'à une version majeure ; elle est établie par l'éditeur ou son représentant légal, avec la date d'acquisition (BOFiP § 370 et § 380) | `version_majeure`, `date_acquisition`, `signataire` (D7, M25.41) |
| F25.11 | `cahier/8`, `RegistreDesOperateurs` et `config/editeur.php` « garder (L09) » ; `cahier/5`, L84 « Code existant : aucun » | Deux contradictions avec le code (seize commandes et leurs actions existent) et avec D1 | `cahier/8` : « remplacer (L84) » ; L84 : « Code existant : les commandes `editeur:*` et leurs actions, reprises par les écrans » (C25.6) |

**Messages de refus réécrits pour l'écran** (F25.2). Le texte de gauche est celui du code ; celui de droite s'affiche en alerte claire. Les messages sans commande ni ancien vocabulaire ne changent pas.

| Action et constante | Aujourd'hui (extrait) | À l'écran |
|---|---|---|
| `RevoquerSocieteAction::MESSAGE_PAS_VALIDEE` | « … se clôt par editeur:societe:clore, ce qui libère son SIREN » | « Cette inscription n'est pas validée : elle se clôt, ce qui libère son SIREN. » |
| `RevoquerSocieteAction::MESSAGE_SANS_CODE` | « … envoyez d'abord le courrier (editeur:courrier:envoyer --motif=revocation) … » | « Le code de révocation n'a pas été saisi depuis moins de trente jours : envoyez d'abord le courrier au représentant légal, au siège ; son code, saisi sur sa page, prouve la remise. » |
| `CorrigerSirenAction::MESSAGE_SANS_EXAMEN` | « … (editeur:societe:examiner-siren --decision=erreur) » | « Aucun examen n'a conclu à une erreur pour ce SIREN : examinez-le d'abord. » |
| `CorrigerSirenAction::MESSAGE_SIRETS` | « Chaque magasin … (--siret=CODE:SIRET) … » | « Chaque établissement ouvert ou fermé temporairement reçoit un nouveau SIRET, et un seul : il en manque ou il y en a de trop. » |
| `CorrigerSirenAction::MESSAGE_SIRET_AUTRE_TERRITOIRE` | « … du magasin %s … passe par un nouveau magasin » | « Le nouveau SIRET de l'établissement %s est dans un autre territoire que le sien : un autre territoire passe par un nouvel établissement. » |
| `CorrigerSirenAction::MESSAGE_MAGASINS_CHANGES` | « Les magasins de la société ont changé … relancez-la » | « Les établissements de la société ont changé pendant la procédure : rien n'est corrigé, préparez-la de nouveau. » |
| `CorrigerSirenAction::MESSAGE_NUMERO_TVA_A_CONFIRMER` | « … (--numero-tva) … (--assujetti-unique) … » | « Le n° de TVA de la société (%s) n'est pas celui que formait son SIREN : donnez le nouveau, ou confirmez qu'il reste celui de l'assujetti unique dont elle est membre. Rien n'est corrigé. » |
| `CorrigerSirenAction::MESSAGE_NUMERO_TVA_OU_ASSUJETTI` | « … (--numero-tva) … (--assujetti-unique), pas les deux » | « Donnez le nouveau n° de TVA, ou confirmez que l'ancien reste celui de l'assujetti unique : pas les deux. » |
| `CorrigerSirenAction::MESSAGE_CODE_DEJA_EMIS` | « Le magasin %s ne peut pas numéroter … » | « L'établissement %s ne peut pas numéroter sous ce SIREN : une autre inscription de ce SIREN a déjà émis des documents sous son code. Rien n'est corrigé. » |
| `CorrigerSirenAction::MESSAGE_FACTURES_DEPUIS_L_EXAMEN` | « … examinez-le de nouveau (editeur:societe:examiner-siren --decision=erreur) … » | « Des factures ont été émises depuis l'examen du SIREN : examinez-le de nouveau. Rien n'est corrigé. » |
| `LibererUnSiretSaisiParErreurAction::MESSAGE_SANS_CODE` | « … (editeur:courrier:envoyer --motif=liberation_siret --siret=<SIRET>) … » | « Le code du courrier de libération n'a pas été saisi depuis moins de trente jours, ou il a déjà servi : envoyez d'abord le courrier au titulaire de ce SIRET, à son siège. » |
| `LibererUnSiretSaisiParErreurAction::MESSAGE_PAS_RESERVE`, `MESSAGE_ENCORE_UTILISE` | « … aucun magasin … » ; « … d'un magasin ouvert … » | « Ce SIRET n'est réservé par aucun établissement de cette société. » ; « Ce SIRET est encore celui d'un établissement ouvert ou fermé temporairement : la société lui donne d'abord son bon SIRET, ou le ferme pour cessation. » |
| `LibererLeSiretAction` (sept constantes) | « Le SIRET de ce magasin … » ; « … l'éditeur corrige son territoire (editeur:corriger-territoire) … » | « magasin » devient « établissement » ; « Cet établissement n'a numéroté aucun document : corrigez son territoire, sans nouvel établissement. » |
| `CorrigerLeTerritoireAction` (cinq constantes) | « … l'éditeur libère son SIRET (editeur:liberer-siret) pour un nouveau magasin … » | « magasin » devient « établissement » ; « … puis l'éditeur libère son SIRET pour un nouvel établissement sur le même établissement Sirene. » |
| `ChangerFinExerciceAction::MESSAGE_CABINET` | « … il n'a ni magasin ni document de vente » | « Un cabinet d'expertise comptable n'a pas d'exercice dans PILIQI : il n'a ni établissement de vente ni document de vente. » |
| `CloreLInscriptionAction::MESSAGE_MOTIF_INCONNU` | « Motif inconnu : refus ou type_errone. » | Ne s'affiche pas : l'écran offre une liste fermée (« Refusée », « Type d'activité choisi par erreur ») |
| `EnvoyerCodeDeConfirmationAction::MESSAGE_SIREN_DE_L_EXAMEN`, `MESSAGE_SIRET_A_LIBERER` | « … (--siren) … » ; « … (--siret), que réserve un magasin … » | « Le courrier de l'examen d'un SIREN part sous le SIREN de l'entité correcte, valide et différent de celui de la société. » ; « Le courrier de la libération d'un SIRET désigne le SIRET à libérer, que réserve un établissement de cette société. » |
| `ExaminerSirenAction::MESSAGE_PAS_VALIDEE`, `MESSAGE_SANS_CODE` | « … (editeur:societe:clore) … » ; « … (editeur:courrier:envoyer --motif=examen_siren --siren=<SIREN correct>) … » | « Cette société n'est pas validée : une inscription faite sous un SIREN erroné se clôt, ce qui libère ce SIREN. » ; « Le code d'examen n'a pas été saisi depuis moins de trente jours : envoyez d'abord le courrier au représentant légal de l'entité correcte, à son siège. » |
| `AnnulerCessionAction::MESSAGE_PAS_CEDE`, `MESSAGE_OPERATION_POSTERIEURE` ; `RetirerUnTicketZNonSigneAction::MESSAGE_INTROUVABLE` | « Ce magasin … » ; « … dans ce magasin … » | « magasin » devient « établissement » |
| Les cinq `MESSAGE_DEUX_OPERATEURS` | « … exige deux opérateurs distincts de l'éditeur. » | Ne s'affichent pas : l'écran prépare puis attend l'approbation ; un premier opérateur qui approuve le sien lit « Un autre opérateur doit approuver ce geste. » |

### Messages et « À faire » de la partie

| Où | Texte | Repère |
|---|---|---|
| « À faire » du propriétaire et des administrateurs de tous les établissements | « Une récupération de l'accès du propriétaire est en cours : vous pouvez vous y opposer jusqu'au JJ/MM à HH h. » ; « Un transfert de la propriété a été demandé : vous pouvez vous y opposer jusqu'au JJ/MM à HH h. » | D4 |
| idem | « Mise en demeure de l'éditeur : répondez avant le JJ/MM. » | D5 |
| « À faire » du propriétaire | « L'éditeur consulte votre société en lecture seule jusqu'à HH h. » ; « Une nouvelle attestation de l'éditeur est prête pour [établissement] (version majeure N). » | D3, D7 |
| Refus (serveur), espace de la société | « Une procédure de l'éditeur est en cours sur le compte du propriétaire. » (transmission, changement d'adresse) ; « Cet établissement est suspendu par l'éditeur : il ne se rouvre ni ne se ferme. » ; « Seul le propriétaire ouvre l'accès de l'éditeur. » | D4, D5, D3 |
| Refus (serveur), espace de l'éditeur | « Un autre opérateur doit approuver ce geste. » ; « La situation a changé depuis la préparation : rien n'est fait. Préparez-le de nouveau. » ; « Ce geste a expiré : préparez-le de nouveau. » ; « Le dernier administrateur actif ne se désactive pas. » ; « Une procédure est déjà en cours pour cette société. » ; « L'opposition court jusqu'au JJ/MM à HH h : la décision attend. » ; « Cette page n'est jamais ouverte à l'éditeur. » ; « Trop de gestes graves en une heure : réessayez plus tard. » | D1, D3, D4 |
| Connexion de l'opérateur | « Identifiant, mot de passe ou code incorrect. » ; « Trop d'essais. Réessayez dans N minutes. » ; « Votre session s'est fermée après 15 minutes sans geste. » | D1 |
| Demande de récupération (« Aide et contact ») | « Votre demande est reçue. Si une société de ce SIREN utilise PILIQI, l'éditeur vous répond sous dix jours. » | D4 |

**E-mails et courriers**

| Repère | À qui | Objet et contenu | Repère |
|---|---|---|---|
| EM25.1 | Propriétaire | « L'éditeur consulte votre société » : origine, motif, début, « jusqu'à HH h au plus », « Fermer l'accès » ; pour un incident, la nature de l'incident | D3 |
| EM25.2 | Propriétaire | « L'accès de l'éditeur est fermé » : début, fin, nombre de pages lues, « Voir les pages lues » | D3 |
| EM25.3 | Propriétaire, à la fin d'une interdiction | « Un accès de l'éditeur pour répondre à une autorité » : date, ce qui a été remis (catégories), sans le contenu de la réquisition | D3, Q25.4 |
| EM25.4 | Demandeur d'une récupération | « Votre demande est reçue » ; puis « Votre demande est refusée : [motif] » ou « Un courrier recommandé part au représentant légal, au siège » | D4 |
| EM25.5 | Propriétaire (adresse de connexion) et administrateurs de tous les établissements | « Récupération de l'accès du propriétaire en cours » (ou « Transfert de la propriété demandé ») : code saisi le JJ/MM, « Sans opposition avant le JJ/MM à HH h, l'éditeur la termine. », « Je m'oppose » ; « Si c'est votre demande, vous n'avez rien à faire. » | D4 |
| EM25.6 | Mêmes comptes et demandeur | « La procédure est arrêtée par une opposition » ; sans le nom de qui s'est opposé | D4 |
| EM25.7 | Nouvelle adresse du propriétaire ; puis tous les comptes prévenus | « Confirmez votre adresse de connexion » (lien valable 24 heures) ; puis « L'accès du propriétaire a été rendu » ou « La propriété de [société] a changé » | D4 |
| EM25.8 | Propriétaire | « Mise en demeure de l'éditeur » : catégorie du motif, ce qu'il faut faire, « avant le JJ/MM/AAAA », « Répondre à l'éditeur » | D5 |
| EM25.9 | Propriétaire et administrateurs de tous les établissements | « Votre société est suspendue par l'éditeur » (ou « L'établissement [nom] est suspendu ») : catégorie du motif, ce qui reste possible, « Contacter l'éditeur » ; « La suspension est levée » | D5 |
| EM25.10 | Propriétaire | « Votre SIREN a été corrigé », « Le SIRET de [établissement] a été libéré », « Votre société est révoquée », « Votre inscription est close » : ce qui change, jamais une autre société | D9 |
| EM25.11 | Chaque administrateur de l'éditeur | Alertes : connexion depuis une adresse IP nouvelle, cinq échecs de suite, rupture de chaîne, plus de 50 pages lues en une heure, geste préparé hors des heures ouvrées, Z non signé, écart de la nuit ; chaque société par son uuid | D8 |
| EM25.12 | Personne invitée comme opérateur | « Votre compte d'opérateur de l'éditeur » : lien valable 24 heures, sans identifiant de l'espace dans le corps | D1 |
| Courrier 1 | Représentant légal, au siège, en recommandé | « Récupération de l'accès du propriétaire » ou « Transfert de la propriété » : la demande (date, nom du demandeur), le code et sa page, « valable 30 jours », « Une fois le code saisi, les comptes de votre société ont sept jours pour s'opposer. », « Si vous n'avez rien demandé, ne saisissez pas ce code et écrivez à l'éditeur. » | D4 |

Les e-mails EM25.1 à EM25.10 vont à des comptes de la société, jamais à ses clients, même d'une société en lecture seule ; ils ne disent jamais le nom d'un établissement à un compte qui ne voit pas toute la société, ni rien d'une autre société.

### Lignes d'isolation à écrire

Toutes vont dans le fichier nouveau `administration-de-l-editeur.md`, section « Lectures permises hors portée » (LR25.1). `isolation-et-lectures.md` ne reçoit que le renvoi LR25.2, qui remplace sa l. 69.

| Repère | Lecture | Filtre | Texte |
|---|---|---|---|
| IL25.1 | Recherche des sociétés (N25.3) | Espace de l'éditeur seul ; `societes`, `sirets_etablissements`, `users` ; aucune donnée d'activité | Premier point |
| IL25.2 | Fiche d'une société, de ses établissements et comptes (N25.4, N25.5) | Par uuid ; aucune table d'activité (Q25.9) | Deuxième point |
| IL25.3 | Chaque procédure (N25.8) | Contexte de la seule société et du seul établissement désignés par uuid (`runAsSociete`, `runAs`) | Troisième point |
| IL25.4 | Ouverture (N25.11) | Lecture seule ; contexte de la société ou de l'établissement nommé ; le temps de l'ouverture ; jamais les pages interdites | Quatrième point |
| IL25.5 | File « À traiter », tableau de bord, alertes (N25.2, N25.7) | Seules lignes des codes saisis, des pièces, des procédures, des gestes et des alertes ; société par uuid | Cinquième point |
| IL25.6 | Journal de l'éditeur, journaux du système, statistiques, opérateurs, violations (N25.12 à N25.18) | Tables du site ; espace de l'éditeur seul | Sixième point |
| IL25.7 | Tâche des statistiques de la nuit | Chaque établissement l'un après l'autre, filtre explicite, nombres seulement, lus dans `totaux_ventes_jour` et `clotures_caisse` de la veille, jamais dans une table de documents ni dans une table de totaux par client, vendeur ou produit | Septième point |
| IL25.8 | Tâches de la nuit de l'éditeur | Une société ou un établissement à la fois, par son identifiant | Huitième point |
| IL25.9 | Procédures qui touchent deux sociétés (révocation, SIRET, SIREN) | Chaque société lit son seul résultat ; aucune ne lit l'identité de l'autre | Point « Procédures » du fichier |
| IL25.10 | Page d'opposition et e-mails de la récupération (N25.20, EM25.5) | La seule procédure de la société du compte connecté, par uuid, sans le demandeur | Neuvième point |
| IL25.11 | Demande de récupération (E25.5) | Même réponse et même délai, SIREN inscrit ou non ; travail en file | Dixième point |
| IL25.12 | Alertes et e-mails à l'éditeur (`AlerteEditeur`) | Société et établissement par uuid (et SIREN pour l'éditeur), jamais par l'identifiant interne | Cinquième point (alertes) ; M25.38 |

Les effacements du journal de l'éditeur, des journaux du système et des pièces d'une récupération passent par la fonction unique des effacements de l'étude 21 (IL21.4) : aucune ligne de plus.

### Lignes de règle à écrire

Tailles mesurées par `LC_ALL=C.UTF-8 wc -m` au commit 891848cd (règles des parties 22 et 23 installées, `isolation-et-lectures.md` partagé), sur des copies modifiées dans `etude-p25/lr/` du dossier de travail, effacées ensuite (le texte de LR25.1 y reste) ; puis avec les lignes de l'étude 24, encore à écrire, à leur taille mesurée par elle.

| Repère | Fichier et place | Texte | Taille après |
|---|---|---|---|
| LR25.1 | Fichier nouveau `.claude/rules/administration-de-l-editeur.md`, avec ses `paths` | Le texte entier ci-dessous (D1 à D9 ; Q25.1 à Q25.6, Q25.8 et Q25.9, option a ; IL25.1 à IL25.12 ; rien de Q25.7 ni de Q25.10, ouvertes) | 12 394 |
| LR25.2 | `isolation-et-lectures.md`, l. 69, ligne remplacée (deux espaces) | « - Éditeur : l'examen exceptionnel d'un SIREN. » devient « - Éditeur (examen exceptionnel d'un SIREN, recherche et fiche d'une société, procédures, ouvertures, file « À traiter », journaux, statistiques, opposition, tâches de la nuit) : voir `administration-de-l-editeur.md`, dont chaque lecture fait partie de celles-ci. » | 20 042 (217 de plus) ; 20 303 avec LR24.2 |
| LR25.3 | `comptes-et-equipe.md`, après la l. 101 (« L'ancien propriétaire devient administrateur… »), quatre espaces | « - Sans le propriétaire, la propriété ne passe à un autre compte que par le transfert forcé de l'éditeur ; pendant une récupération ou un transfert en cours, « Transmettre la propriété » est refusé (voir « Administration de l'éditeur »). » | 28 925 (241 de plus) ; 29 141 avec LR24.9 |
| LR25.4 | `connexion-et-securite.md`, l. 37, mots ajoutés | « par courrier recommandé au siège. » devient « par courrier recommandé au siège, après sept jours où ses administrateurs peuvent s'opposer (voir « Administration de l'éditeur »). » | 24 338 (98 de plus) ; 24 642 avec LR24.6 |
| LR25.5 | `societe-et-etablissements.md`, l. 22, mots ajoutés | « Une réouverture ne lève jamais une suspension décidée par l'éditeur. » devient « Une réouverture ne lève jamais une suspension décidée par l'éditeur, que seul l'éditeur lève (voir « Administration de l'éditeur »). » | 39 754 (64 de plus) ; 39 777 avec LR24.3 |
| LR25.6 | `emails-audit-fichiers.md`, après la l. 43 (« S'inscrivent aussi au journal d'audit de la société la connexion à la plateforme agréée… ») et après la ligne de LR24.8, deux espaces | « - S'inscrivent aussi au journal d'audit de la société chaque acte de l'éditeur sur elle, auteur « L'éditeur », avec sa nature, sa date, la catégorie de son motif et ce qui change, sans le nom de l'opérateur ni la pièce, et chaque accès de l'éditeur à ses données, pages lues comprises (voir « Administration de l'éditeur »). » | 27 946 (327 de plus) ; 28 166 avec LR24.8 |
| LR25.7 | `caisse-et-clotures.md`, l. 145, ligne remplacée ; et sous « Seules s'effacent » (l. 115), après la l. 141 (ticket Z retiré) et la ligne de LR24.7, six espaces | l. 145 : « - Une attestation de l'éditeur par établissement, même pour plusieurs établissements d'une même société. » devient « - Une attestation de l'éditeur par établissement et par version majeure de PILIQI, même pour plusieurs établissements d'une même société, établie au nom du représentant légal de l'éditeur, la date de la validation de la société, ou de la création de l'établissement, pour date d'acquisition (voir « Administration de l'éditeur »). » ; ligne ajoutée : « - les journaux du système, un an après leur écriture ; chaque ligne du journal de l'éditeur à son terme ; les pièces d'une récupération de l'accès du propriétaire, 30 jours après la décision (voir « Administration de l'éditeur ») ; » | 34 197 (464 de plus) ; 34 453 avec LR24.7 |
| LR25.8 | `developpement.md`, l. 127, mots ajoutés | « par un moyen explicite et audité ; » devient « par un moyen explicite et audité, l'ouverture (voir « Administration de l'éditeur ») ; » | 36 029 avec LR25.9 (224 de plus pour les deux) |
| LR25.9 | `developpement.md`, l. 39, phrase ajoutée (C25.12) | Après « … où la personne voit tous les documents. » : « Seule la table des statistiques de l'éditeur est du site : des nombres sans montant, écrits la nuit établissement par établissement (voir « Administration de l'éditeur »). » | idem |
| LR25.10 | `outillage.md`, l. 28, mots ajoutés dans la liste | Après « API publique REST avec webhooks et OAuth 2.0 » : « , outils extérieurs d'administration, de surveillance, de journaux ou de statistiques de l'éditeur » | 14 815 (98 de plus) |
| LR25.11 | `abonnements.md` (LR24.1 de l'étude 24), à la fin de sa liste, avant « Lectures permises hors portée » | « - Gestes de l'éditeur sur l'abonnement : l'avoir de PILIQI, le virement reçu, la suspension par l'éditeur et sa levée se font dans son espace, par deux opérateurs sauf le virement reçu (voir « Administration de l'éditeur »). » | 10 329 (225 de plus) |
| LR25.12 | `CLAUDE.md`, tableau « Où sont les règles », que le coordinateur écrit : après la ligne « Données personnelles » | « \| Administration de l'éditeur : opérateurs, journal de l'éditeur, accès aux données d'une société, récupération et transfert forcé, suspension par l'éditeur, procédures à l'écran, statistiques, journaux du système, sécurité de son espace \| `administration-de-l-editeur.md` \| » | — |

Aucun fichier ne dépasse 40 000 caractères. `societe-et-etablissements.md` (39 777 avec LR24.3) ne reçoit qu'un renvoi de 64 caractères : il n'a plus de place pour une autre ligne, et la prochaine règle de son thème appellera son partage. `isolation-et-lectures.md`, partagé par la partie 23, garde de la place (20 303 avec LR24.2).

Un fichier nouveau « Administration de l'éditeur » se justifie :
- ses règles touchent les comptes, la connexion, la société et les établissements, le journal d'audit, la caisse, la vitesse, l'outillage et l'isolation à la fois ; aucun de ces fichiers n'est son thème, et `societe-et-etablissements.md` (39 754) ne pourrait recevoir ses 12 394 caractères ;
- ses `paths` le chargent pour le seul code de l'espace et des procédures de l'éditeur ;
- il ne recopie aucune règle existante : il renvoie à la lecture seule, à la transmission, à la caisse, aux effacements et aux abonnements.

`donnees-personnelles.md` (l. 36 et 50), `paiements-et-avoirs.md` (l. 106) et `outillage.md` (l. 54) parlent déjà du journal de l'éditeur ou de « son journal d'audit » : ils ne changent pas ; le fichier nouveau le définit.

**Texte de LR25.1** (`administration-de-l-editeur.md`) :

```markdown
---
paths:
  - "app/Domain/Editeur/**"
  - "app/Console/Commands/Editeur/**"
  - "app/Filament/Editeur/**"
  - "app/Http/Controllers/Editeur/**"
  - "config/editeur.php"
  - "tests/Feature/Editeur/**"
  - "tests/Browser/Editeur/**"
  - "**/*{OperateurEditeur,JournalEditeur,OuvertureEditeur,RecuperationPropriete,GesteADeux,JournalSysteme,AttestationEditeur,StatistiquesEditeur,ViolationEditeur,InterventionDeLEditeur,ProcedureDeLEditeur}*"
---
# Administration de l'éditeur

Décisions de l'éditeur : elles s'appliquent à tout le code ; une nouvelle décision de ce thème s'ajoute ici, courte et claire, sans la discussion qui l'a amenée. Aucun outil extérieur d'administration, de surveillance, de journaux ou de statistiques n'entre dans PILIQI sans l'accord de l'éditeur (voir « Outillage »).

- Opérateurs (décision de Claude, option recommandée, 13/12/2026) :
  - Chaque personne qui agit pour l'éditeur a son compte d'opérateur, à elle seule, dans une table à part des comptes des sociétés, avec sa garde, son adresse et son cookie ; aucun compte d'une société n'entre dans l'espace de l'éditeur, aucun opérateur dans une société.
  - Deux rôles : « Opérateur » ; « Administrateur de l'éditeur », qui fait aussi tout ce qui touche les opérateurs et lit les journaux du système et les statistiques. Le dernier administrateur actif ne se désactive pas.
  - Un compte naît d'une invitation valable 24 heures ; la personne choisit son mot de passe, met en service sa double authentification, accepte l'engagement de confidentialité et l'avis de journalisation, datés.
  - Connexion : identifiant, mot de passe et code de l'application d'authentification, jamais de SMS ; une clé de sécurité exigée de chaque opérateur à la mise en production ; ni « Se souvenir de moi », ni appareil de confiance, ni poste reconnu ; dix essais par quart d'heure et par identifiant ; un seul message d'échec.
  - Session fermée après 15 minutes sans geste et 8 heures après la connexion ; double authentification redemandée pour chaque geste grave et chaque approbation.
  - Revue de chaque compte par trimestre, compte non revu suspendu ; compte sans connexion depuis 90 jours désactivé ; le dernier administrateur actif n'est jamais suspendu ni désactivé d'office, une alerte part à la place ; mot de passe changé chaque année et à tout soupçon ; compte d'une personne qui part désactivé le jour même.
  - Les deux premiers comptes naissent d'une commande du serveur, qui ne marche que tant qu'il y a moins de deux opérateurs actifs, chaque usage inscrit au journal de l'éditeur ; aucun semis ne crée d'opérateur.
  - Gestes à deux personnes : révocation d'une société, correction d'un SIREN, libération d'un SIRET saisi par erreur, annulation d'une cession, retrait d'un ticket Z non signé, suspension et levée, décision d'une récupération ou d'un transfert forcé, ouverture pour un incident ou une réquisition, avoir de PILIQI, liste d'adresses IP, invitation, changement de rôle et désactivation d'un opérateur. Un opérateur prépare ; un autre approuve ou refuse depuis sa session, dans les 24 heures ; l'action relit tout et refait ses contrôles à l'approbation ; jamais le secret d'un opérateur saisi par un autre. L'éditeur a toujours deux personnes ; la seconde peut n'avoir qu'un compte limité à l'approbation.
- Journal de l'éditeur (décision de Claude, option recommandée, 13/12/2026) :
  - Chaque acte de l'éditeur s'y inscrit, en ajout seul, chaîné (HMAC-SHA256), vérifié chaque nuit, une rupture alertant chaque administrateur de l'éditeur : instant, opérateurs, action, société et établissement par uuid, justification de 20 caractères au moins, pièce chiffrée, résultat ; l'adresse IP rangée à part.
  - Dix ans pour les actes sur une société, une personne ou un référentiel ; trois ans pour les pages lues pendant une ouverture ; un an pour les connexions des opérateurs et les adresses IP ; chaque ligne s'efface à son terme par la fonction unique des effacements.
  - Chaque acte sur une société s'inscrit aussi à son journal d'audit, auteur « L'éditeur », avec sa nature, sa date, la catégorie de son motif et ce qui change, jamais le nom de l'opérateur ni la pièce ; un acte qui touche deux sociétés s'inscrit à chacune sans rien de l'autre.
- Accès aux données d'une société (décision de Claude, option recommandée, 13/12/2026) :
  - L'éditeur ne lit les données métier d'une société que par une ouverture : à la demande du propriétaire (« Assistance de PILIQI », double authentification), pour un incident couvert par l'instruction écrite au contrat de sous-traitance (deux opérateurs, propriétaire prévenu au début), ou pour une réquisition d'une autorité (deux opérateurs, pièce déposée, réponse par un export limité à ce qu'elle désigne).
  - Elle vise l'espace de la société ou un établissement, en lecture seule, par l'opérateur qui l'a ouverte, 24 heures au plus, sans prolongation ; chaque page lue s'inscrit ; le propriétaire la voit, avec ses pages lues, et la ferme.
  - Jamais lus : empreintes de mot de passe, secrets de double authentification, jetons et codes, IBAN entier, pièces déposées par la société, données des salariés et des foyers fiscaux, messages entre la société et son cabinet.
  - Une réquisition ne se cache au propriétaire que sur l'interdiction expresse et écrite de l'autorité, déposée en pièce, jusqu'à la date qu'elle dit ou, à défaut, un an, puis l'éditeur redemande ; à la fin de l'interdiction, le propriétaire est prévenu.
  - Hors d'une ouverture, la fiche d'une société ne montre que son identité, ses établissements, ses comptes (sans secret), sa vérification, son abonnement, ses procédures et ses ouvertures : jamais un montant, un nombre de documents, un client ni un produit.
- Récupération de l'accès du propriétaire et transfert forcé de la propriété (décision de Claude, option recommandée, 13/12/2026) :
  - La demande se fait depuis « Aide et contact », avec un extrait Kbis (ou un avis de situation au répertoire Sirene) de moins de trois mois, une pièce d'identité et, s'il le faut, un mandat ; la réponse est la même, que le SIREN soit inscrit ou non ; les pièces se gardent chiffrées et s'effacent 30 jours après la décision.
  - Un courrier recommandé part au nom du représentant légal inscrit au registre, à l'adresse du siège au registre national des entreprises (au répertoire Sirene seulement pour une association que le registre ne connaît pas) ; son code se saisit dans les 30 jours, sinon la procédure s'abandonne ; un code juste ne connecte personne.
  - Dès le code saisi, le propriétaire et chaque administrateur de tous les établissements sont prévenus (e-mail, « À faire », cloche) ; chacun peut s'opposer pendant sept jours, connecté, double authentification redemandée ; une opposition arrête la procédure, sans dire qui s'est opposé.
  - Après sept jours, deux opérateurs décident : la récupération change l'adresse de connexion par un lien de confirmation valable 24 heures, remet à zéro la double authentification, retire les appareils de confiance, ferme les sessions ; le transfert forcé donne la propriété au compte que le représentant légal désigne, un administrateur actif ou un compte nouveau créé par une invitation, l'ancien propriétaire devenant administrateur comme à une transmission.
  - Une seule procédure en cours par société ; pendant elle, « Transmettre la propriété » et le changement de l'adresse de connexion du propriétaire sont refusés.
- Suspension par l'éditeur (décision de Claude, option recommandée, 13/12/2026) :
  - D'une société ou d'un seul établissement, par deux opérateurs, pour un motif d'une liste fermée : sécurité, fraude ou usage contraire aux conditions, décision d'une autorité ou de justice, demande du représentant légal ; justification et, sauf la demande, pièce.
  - Une mise en demeure de huit jours la précède, sauf pour la sécurité, une décision d'une autorité qui l'ordonne ou une fraude en cours ; elle se notifie le jour même au propriétaire et aux administrateurs de tous les établissements, avec la catégorie du motif ; les autres comptes ne voient que le bandeau.
  - Seul l'éditeur la lève, par deux opérateurs ; ni une réouverture ni un paiement ne la lèvent. Ses jours, d'une société ou d'un établissement, ne se comptent pas dans l'abonnement.
- Procédures (décision de Claude, option recommandée, 13/12/2026) :
  - Chaque procédure se fait à l'écran par l'action qui la porte, avec ses contrôles, sa justification et sa pièce ; l'écran montre avant de valider ce que verra la société ; ses messages ne nomment ni commande ni option ; les commandes restent pour le secours, derrière les mêmes comptes d'opérateurs.
  - Une révocation, une libération de SIRET ou une correction de SIREN ne disent à aucune des deux sociétés le nom ni le numéro de l'autre.
  - Le retrait d'un ticket Z non signé garde son contenu entier (totaux, grand total, empreinte) au journal des événements.
  - L'éditeur tient le registre de ses violations : faits, données et personnes touchées, conséquences, mesures, dates de la connaissance, de l'avis à la CNIL et de l'avis à chaque société.
- Attestation : délivrée d'elle-même par établissement et par version majeure, au nom du représentant légal de l'éditeur, qui signe le modèle de chaque version majeure (voir « Caisse et clôtures »).
- Statistiques et journaux du système (décision de Claude, option recommandée, 13/12/2026) :
  - Les statistiques ne sont que des nombres du site, jamais un montant, jamais une société, jamais par société ; un nombre inférieur à 10 par territoire s'affiche « moins de 10 » ; une tâche de la nuit les écrit, établissement par établissement, depuis les totaux de la veille (`totaux_ventes_jour`, tickets Z) et les index d'état, jamais depuis une table de documents ni une table de totaux par client, vendeur ou produit.
  - Les journaux du système ne portent aucune donnée personnelle et s'effacent un an après leur écriture.
  - Les statistiques et les journaux du système ne se lisent que par l'administrateur de l'éditeur.
- Sécurité de l'espace (décision de Claude, option recommandée, 13/12/2026) : un sous-domaine propre ; une liste d'adresses IP tenue par l'administrateur de l'éditeur, une adresse hors liste rendant « Page introuvable. » ; politique de sécurité du contenu stricte, sans script extérieur, sans cadre, transport sécurisé strict, aucune mise en cache ; dix gestes graves par heure et par opérateur ; alertes à chaque administrateur de l'éditeur (adresse IP nouvelle, cinq échecs de suite, rupture de chaîne, plus de 50 pages lues en une heure, geste préparé hors des heures ouvrées).
- L'espace de l'éditeur n'entre jamais dans la démonstration publique (voir « Démonstration »).
- NIS 2 ne s'applique pas tant que l'éditeur reste sous les seuils de l'entreprise moyenne, sauf désignation ; à revoir à la promulgation de la loi française.
- Lectures permises hors portée (chacune fait partie de celles de « Isolation et lectures ») :
  - la recherche des sociétés, par l'éditeur seul : `societes`, `sirets_etablissements`, `users`, sans aucune donnée d'activité ;
  - la fiche d'une société, de ses établissements et de ses comptes, par uuid, sans aucune table d'activité ;
  - chaque procédure, dans le contexte de la seule société et du seul établissement qu'elle désigne par uuid ;
  - une ouverture, en lecture seule, dans le contexte de la société ou de l'établissement nommé, le temps de l'ouverture ;
  - la file « À traiter », le tableau de bord et les alertes de l'éditeur : les seules lignes des codes saisis, des pièces, des procédures, des gestes et des alertes, chaque société désignée par uuid ;
  - le journal de l'éditeur, les journaux du système, les statistiques, les opérateurs et le registre des violations : tables du site, lues dans l'espace de l'éditeur seulement ;
  - la tâche des statistiques, chaque établissement l'un après l'autre, filtre explicite, nombres seulement ;
  - les tâches de la nuit de l'éditeur (chaîne du journal, terme des ouvertures, des codes et des oppositions, délivrance des attestations, effacements à leur terme), une société ou un établissement à la fois, par son identifiant ;
  - la page d'opposition et ses e-mails : la seule procédure de la société du compte connecté, par uuid, sans le nom du demandeur ;
  - la demande de récupération : la même réponse, dans le même délai, que le SIREN soit inscrit ou non.
```

## 7. Contradictions

| Repère | Entre | Ce qui se contredit | Ce que propose l'étude |
|---|---|---|---|
| C25.1 | `donnees-personnelles.md`, l. 36 et 50, `paiements-et-avoirs.md`, l. 106, `outillage.md`, l. 54 (le journal de l'éditeur, « son journal d'audit »), et le code et le `cahier/2` courant | Quatre règles inscrivent des actes à un journal qui n'existe pas ; un acte sur un référentiel du site n'a aucune société où s'inscrire | D2 ; LR25.1 ; table `journal_editeur` corrigée (M25.41) |
| C25.2 | Image D6 et l'étude 2 (l. 884 : « Le code de ce courrier vous rendra l'accès… »), et K6, `inscription-et-verification.md`, l. 56 (un code juste ne connecte personne), et la feuille de route (sept jours d'opposition) | Le texte promet l'accès au code ; la règle et la feuille de route mettent l'opposition puis la décision de l'éditeur entre les deux | F25.1, E25.4 |
| C25.3 | Feuille de route, étape 13, et `AnnulerCessionAction` (annuler une cession ; l'établissement redevient « fermé temporairement », que la société rouvre), et `societe-et-etablissements.md`, l. 25 (« Un établissement cédé ne se rouvre jamais. »), avec le déclencheur `etablissements_cede_ne_se_rouvre_pas` du `cahier/2` | Deux décisions écrites | Q25.10, **ouverte** ; l'écran se dessine, marqué « Question ouverte » |
| C25.4 | Feuille de route, étape 13 (transfert de propriété forcé), et `comptes-et-equipe.md`, l. 96 à 101 (seul le propriétaire transmet, à un administrateur actif, par un lien de 24 heures), avec `transmissions_propriete.demandee_par` obligatoire | Le transfert forcé se fait sans le propriétaire, parfois vers un compte nouveau, et sans demandeur parmi les comptes | D4 ; Q25.8 ; LR25.3 ; F25.8 |
| C25.5 | `cahier/5`, 2.6 (« Garde unique `web` »), et la dernière ligne du même 2.6 (l. 194), la feuille de route et L84 (comptes de l'éditeur distincts) | Une seule garde pour deux sortes de comptes | F25.3 ; D1 |
| C25.6 | `cahier/8` (`RegistreDesOperateurs` et `config/editeur.php` « garder (L09) ») et `cahier/5`, L84 (« Code existant : aucun »), et le code (seize commandes `editeur:*` et leurs actions) et D1 | Le `cahier/8` garde une liste d'opérateurs que L84 remplace ; L84 ignore un code qui existe | F25.11 |
| C25.7 | Plan, `attestations_editeur` (« une par version », unique par version) et `attestation.delivrer`, et le BOFiP, § 380 | Une attestation par version mineure, alors qu'une seule vaut pour les versions mineures de sa racine | D7 ; F25.10 ; LR25.7 |
| C25.8 | Plan, `journaux_systeme` (« un an, décret n° 2021-1362 »), et l'objet de ce décret (hébergeurs et fournisseurs d'accès de la LCEN, art. 6) | Une durée fondée sur un texte qui ne vise probablement pas PILIQI | D6 (CNIL, § 8) ; F25.9 ; question au professionnel |
| C25.9 | AD1 du plan (« PILIQI la montre toujours » au propriétaire), et RGPD, art. 28, § 3, a, et Code de procédure pénale, art. 11 | Montrer toujours peut violer un secret imposé à l'éditeur | D3 ; Q25.4 |
| C25.10 | Feuille de route, étape 13 (« accès aux données d'un établissement »), et plan (`ouvertures_editeur` par établissement), et les données de niveau société (comptabilité, charges, TVA, équipe, réglages) | Une ouverture d'établissement ne montre pas ce que l'assistance doit voir | D3 : l'ouverture vise l'espace de la société ou un établissement, toujours explicite et inscrite |
| C25.11 | `isolation-et-lectures.md`, l. 69 (une seule lecture de l'éditeur, l'examen d'un SIREN), et le code (chaque procédure travaille dans le contexte de la société qu'elle désigne ; `AlerteEditeur`) et le plan | Les lectures de l'éditeur ne sont pas toutes écrites | LR25.1, LR25.2 ; IL25.1 à IL25.12 |
| C25.12 | `developpement.md`, l. 39 (« Chaque table de totaux est une table d'établissement »), et les statistiques du site (feuille de route, étape 13) | Une table de nombres pour tout le site | D6 ; LR25.9 : la table des statistiques de l'éditeur, des nombres sans montant, est la seule du site |
| C25.13 | `cahier/1`, ENF-14 (piste d'audit, dix ans), et CNIL, délibération n° 2021-122, § 8 (six mois à un an) | Deux durées pour des traces | Q25.5 : dix ans pour les actes sur une société, un an pour les connexions, trois ans pour les pages lues |

## 8. Sources lues

Toutes lues le 13/12/2026. Ce qui n'est lu qu'en résumé est dit. Légifrance a refusé la lecture (403) : les codes français sont lus dans les éditions de codes.droit.org, copies datées du fonds LEGI ; EUR-Lex a rendu une page vide ou une page de contrôle, sauf pour NIS 2.

| Repère | Source | Ce qui en est lu |
|---|---|---|
| [S1] | Règlement (UE) 2016/679 (RGPD), chapitre IV, texte publié par la CNIL (cnil.fr, « Chapitre IV ») | Art. 28 (§ 1 à 10, dont § 3, a à h), 29, 30, 32 (§ 1, a à d, § 2, § 4), 33 (§ 1 à 5), lus mot à mot ; l'art. 5 n'est pas relu |
| [S2] | CNIL, délibération n° 2021-122 du 14/10/2021 portant adoption d'une recommandation relative à la journalisation (JORFTEXT000044272396), PDF | § 1 à 23, lus ; cités : § 6, 7, 8, 9, 11, 12, 13, 14, 16, 18, 19 |
| [S3] | ANSSI, « Recommandations relatives à l'administration sécurisée des systèmes d'information », ANSSI-PA-022, version 3.0 du 11/05/2021 | Liste des recommandations R1 à R63, lue ; cités : R9, R10, R27, R29, R30, R31, R32, R36, R39, R46, R47 |
| [S4] | ANSSI, « Recommandations relatives à l'authentification multifacteur et aux mots de passe », ANSSI-PG-078 du 08/10/2021 | Liste des recommandations, lue ; cités : R1, R2, R8, R9, R10, R12, R14, R18, R25, R26, R30, R39 |
| [S5] | Directive (UE) 2022/2555 (NIS 2), JO L 333 du 27/12/2022, EUR-Lex | Art. 2 (§ 1 et 2), art. 6 (définitions), annexe I (point 8, « Infrastructure numérique » : « Fournisseurs de services d’informatique en nuage »), considérant 33 (« logiciels services (SaaS) »), lus |
| [S6] | Le Monde Informatique, article du 11/12/2026 sur le projet de loi « résilience des infrastructures critiques et renforcement de la cybersécurité » | Accord de la commission mixte paritaire le 10/12/2026, loi non encore définitivement adoptée ; lu en résumé |
| [S7] | INSEE, définition « Petite et moyenne entreprise » (dernière mise à jour le 04/08/2026), décret n° 2008-1354 | PME : moins de 250 personnes, chiffre d'affaires d'au plus 50 M€ ou total de bilan d'au plus 43 M€ ; microentreprise : moins de 10 personnes, au plus 2 M€ ; lu par un outil de lecture, en résumé ; la recommandation 2003/361/CE n'est pas lue (EUR-Lex : page de contrôle), ni donc le seuil de la petite entreprise (moins de 50 personnes, 10 M€), cité de mémoire |
| [S8] | BOFiP, BOI-TVA-DECLA-30-10-30-20260325 (version du 25/03/2026) | § 70, 90, 100, 130, 140, 155, 270, 280, 290, 300, 370, 375, 380, 390, lus |
| [S9] | Code de procédure pénale, édition de codes.droit.org du 05/12/2026 (dernière modification le 04/12/2026) | Art. 11, 60-1, 77-1-1, 99-3, lus ; extraits gardés dans le dossier de travail |
| [S10] | Code civil, édition de codes.droit.org du 20/11/2026 (dernière modification le 29/07/2026) | Art. 1219 et 1220, lus |
| [S11] | Décret n° 2021-1362 (cité par le plan) | Non lu : la page a rendu une page de contrôle ; seul son objet est connu par la recherche (données d'identification que gardent les fournisseurs d'accès et les hébergeurs) |
| [S12] | Études des parties 2 (D6, l. 884 ; K6, l. 962), 21 (D3, D6, IL21.4 à IL21.6 ; RGPD, art. 28, lu sur EUR-Lex par elle), 22 (IL22.5), 23 et 24 (E24.2, E24.3, M24.6, M24.17, M24.37, LR24.1 à LR24.10) | Reprises, non refaites |

Non lus : la LCEN dans sa rédaction issue de la loi n° 2024-449 (SREN) ; le droit de communication du Livre des procédures fiscales ; les articles du Code pénal sur l'atteinte aux systèmes (323-1 à 323-3), seulement cités par le BOFiP (§ 90) ; le texte final de la loi de transposition de NIS 2.

## 9. Pour les pages légales du site public

À copier dans `cahier/9-site-public/pages-legales.md`, sous un titre « Partie 25 · Administration de l'éditeur ». Mêmes conventions que les parties 2 à 24 : **Page**, **Phrase**, **Source**, **Vient de**. Les crochets sont ce que l'éditeur remplit.

### 9.1 Politique de confidentialité

**PC25.1 · Les traces de ce que fait l'éditeur**
- Page : politique de confidentialité, partie « Les données que nous traitons pour notre propre compte ».
- Phrase : « Chaque geste des personnes de l'éditeur dans PILIQI s'inscrit à un journal protégé : qui, quand, quoi, sur quelle société. Ce journal sert à prouver ce que nous avons fait et à détecter un usage anormal ; il ne sert à rien d'autre. Ses lignes se gardent dix ans pour un acte sur une société, trois ans pour une page lue pendant un accès que vous avez ouvert, un an pour les connexions. »
- Source : RGPD, art. 32 [S1] ; CNIL, délibération n° 2021-122, § 6, 8, 11, 19 [S2].
- Vient de : D2.

**PC25.2 · Une demande de récupération de l'accès**
- Page : idem.
- Phrase : « Si vous nous demandez de récupérer l'accès du propriétaire de votre société ou d'en transférer la propriété, nous traitons votre nom, votre adresse e-mail, votre extrait Kbis, votre pièce d'identité et, le cas échéant, votre mandat, pour vérifier que la demande vient bien de la société. Ces pièces sont chiffrées et effacées 30 jours après notre décision ; la trace de la procédure se garde dix ans. »
- Source : RGPD, art. 6, 1, b et f (non relus ici) ; art. 32 [S1].
- Vient de : D4.

**PC25.3 · Nos statistiques et nos journaux techniques**
- Page : idem.
- Phrase : « Nos statistiques ne sont que des nombres pour tout PILIQI (sociétés, établissements, connexions, documents émis), jamais un montant ni une donnée d'une société. Nos journaux techniques ne contiennent aucune donnée personnelle et s'effacent au bout d'un an. »
- Source : RGPD, art. 28, § 10 [S1] ; CNIL, délibération n° 2021-122, § 8 [S2].
- Vient de : D6.

### 9.2 Contrat de sous-traitance (complément de CG12)

**CS25.1 · Les instructions de votre société pour l'accès de l'éditeur**
- Page : conditions générales, annexe « Sous-traitance des données » (CG12).
- Phrase : « Votre société nous donne pour instruction : de lire ses données en lecture seule, pour 24 heures au plus, quand son propriétaire nous ouvre l'accès depuis « Assistance de PILIQI » ; de les lire de même pour traiter un incident de sécurité ou une panne qui la touche, en prévenant son propriétaire au début ; de compter, sans aucune donnée personnelle ni montant, les documents émis par tous nos clients, pour faire fonctionner le service. Nous ne lisons jamais vos mots de passe, vos secrets de double authentification, l'IBAN entier, les pièces que vous déposez, les données de vos salariés et des foyers fiscaux, ni vos échanges avec votre cabinet. »
- Source : RGPD, art. 28, § 3, a, art. 29 [S1].
- Vient de : D3, D6.

**CS25.2 · Une demande d'une autorité**
- Page : idem.
- Phrase : « Si une autorité nous oblige à lui remettre des données de votre société, nous ne remettons que ce qu'elle désigne, et nous vous en informons avant, sauf si la loi ou l'autorité l'interdit ; dans ce cas, nous vous informons dès que l'interdiction prend fin. »
- Source : RGPD, art. 28, § 3, a [S1] ; Code de procédure pénale, art. 11 et 60-1 [S9].
- Vient de : D3, Q25.4.

**CS25.3 · Les personnes autorisées**
- Page : idem.
- Phrase : « Seules les personnes de l'éditeur qui en ont besoin ont un compte d'opérateur, à leur nom, avec double authentification ; chacune s'est engagée à la confidentialité ; les gestes les plus graves exigent deux personnes. »
- Source : RGPD, art. 28, § 3, b, art. 32, § 4 [S1].
- Vient de : D1.

**CS25.4 · La journalisation et ce que vous en voyez**
- Page : idem.
- Phrase : « Chaque accès et chaque acte de l'éditeur sur votre société s'inscrit à votre journal d'audit, avec sa nature, sa date et la catégorie de son motif, et chaque page lue pendant un accès ; sur demande, nous vous donnons la justification d'un acte, si aucune loi ne l'interdit. »
- Source : RGPD, art. 28, § 3, h [S1] ; CNIL, délibération n° 2021-122, § 14 [S2].
- Vient de : D2.

### 9.3 Conditions générales

**CG25.1 · La suspension par l'éditeur** : « Nous pouvons suspendre votre société, ou un de ses établissements, pour un motif de sécurité, une fraude ou un usage contraire à ces conditions, une décision d'une autorité ou de justice, ou à la demande de votre représentant légal. Sauf urgence (sécurité, fraude en cours, décision qui l'ordonne), nous vous mettons d'abord en demeure, avec huit jours pour répondre. Nous vous prévenons le jour même ; vos documents restent consultables et téléchargeables ; vos clôtures de caisse continuent ; seul l'éditeur lève la suspension. Les jours de suspension ne sont pas facturés. » Source : Code civil, art. 1219 et 1220 [S10]. Vient de : D5.

**CG25.2 · L'accès du propriétaire perdu, ou un dirigeant qui change** : « Si le propriétaire de votre société a perdu son accès, ou si votre dirigeant a changé sans transmettre la propriété, demandez-nous la récupération ou le transfert, avec un extrait Kbis de moins de trois mois et une pièce d'identité. Nous écrivons au représentant légal inscrit au registre, à l'adresse officielle de votre siège ; une fois le code du courrier saisi, les administrateurs de votre société ont sept jours pour s'opposer. [Responsabilité en cas de demande frauduleuse : à écrire par l'éditeur.] » Source : feuille de route, étape 13. Vient de : D4.

**CG25.3 · L'attestation de l'éditeur** : « Chaque établissement reçoit l'attestation individuelle de l'éditeur pour sa caisse sécurisée, à sa validation et à chaque version majeure de PILIQI, établie au nom de notre représentant légal ; elle couvre ce qui est enregistré dans PILIQI. » Source : BOFiP, § 370 et 380 [S8]. Vient de : D7.

**CG25.4 · La révocation** : « Une société inscrite sous un SIREN qui n'est pas le sien est révoquée après un courrier au représentant légal de l'entité titulaire ; ses documents restent consultables pendant leur durée légale ; nous ne disons à aucune des deux l'identité de l'autre. » Source : `inscription-et-verification.md`, l. 56. Vient de : D9.

### 9.4 Mentions légales et cookies

- **ML25.1** : rien de nouveau.
- **CT25.1** : l'espace de l'éditeur pose son seul cookie de session, sur son sous-domaine, que ne voient jamais les visiteurs du site ni les sociétés.

## 10. La page « Sécurité et données » du site public, en idées numérotées

À ajouter, dans `cahier/9-site-public/idees-des-pages.md`, au § 7 « Sécurité et données », à la suite des idées 98 à 111, pour que l'éditeur les accepte une à une ; rien n'est décidé ici. Chaque idée dit l'idée existante qu'elle complète.

- **SE25.1** (complète l'idée 103) : « L'éditeur ne lit les données de votre société que si vous lui ouvrez l'accès, pour 24 heures au plus, ou pour traiter un incident qui vous touche ; chaque page lue s'inscrit à votre journal, et vous fermez l'accès quand vous voulez. »
- **SE25.2** (complète l'idée 103) : « Les personnes de l'éditeur ont chacune leur compte, avec double authentification et des sessions courtes ; les gestes les plus graves demandent deux personnes. »
- **SE25.3** (complète l'idée 109) : « Chaque acte de l'éditeur sur votre société s'inscrit à votre journal d'audit. »
- **SE25.4** (complète l'idée 104) : « Le propriétaire a perdu son accès ? L'éditeur écrit au représentant légal, au siège, puis laisse sept jours à vos administrateurs pour s'opposer : personne ne prend votre société par un simple e-mail. »
- **SE25.5** (complète l'idée 110) : « Une suspension par l'éditeur est précédée d'une mise en demeure, sauf urgence ; vos clôtures et vos téléchargements restent toujours possibles. »
- **SE25.6** (complète l'idée 98, bloc « qui y accède ») : « Une autorité qui exige vos données ne reçoit que ce qu'elle désigne, et vous êtes prévenu, sauf si la loi l'interdit. »
- **SE25.7** (complète l'idée 98) : « Nos statistiques ne sont que des nombres pour tout PILIQI, jamais le chiffre d'une société. »
- **SE25.8 · Question** (complète l'idée 102) : publier chaque année le nombre d'accès de l'éditeur ouverts à la demande des sociétés, pour un incident et pour une autorité ?

À ne pas écrire :
- « personne chez PILIQI ne peut voir vos données » : une ouverture le permet ;
- « certifié », « ISO 27001 », « conforme NIS 2 », « audité par un tiers », « testé par des experts en intrusion » : rien de cela n'existe (`idees-des-pages.md`, l. 667 : l'audit est interne, le test d'intrusion n'a lieu que si l'éditeur le commande) ;
- « chiffrement de bout en bout » ;
- le nom d'un outil de surveillance ou de statistiques tant que Q25.7 reste ouverte.
