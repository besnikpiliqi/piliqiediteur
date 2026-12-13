# Étude de complétude · partie 13 : cabinets, équipe du cabinet et lien avec le client

Faite le 13/12/2026 sur la maquette de la branche `claude/sauvegarde-maquette-cahier` (commit 1824c28f, lue sans rien modifier) :

- les écrans de la partie (`PARTIES-ET-ECRANS.md`) : 099 « Liaison et partage » et 103 « Cabinet comptable » (espace de la société, « (c) maquette unique, gardé tel quel »), 110 « Bonjour Claire », 209 « Cabinet Exemple », 210 « Collaborateurs », 212 « Identité du cabinet », 213 « Clients », 215 « Journal d'audit » et 219 « Équipe et droits » (espace du cabinet, « (d) à moderniser ») ; points discutés D15, D16, D24 et D27 ; les neuf images vues ;
- leur code, lu par fonction : `maquette/demo/app-cabr.js` (305 lignes : `VERIF_CAB`, `facturesAEncaisser`, `ETAPES_CAB`, `etapesCab`, `maDemonstrationCab`, `ligneClientDuTableau`, `pgDashCab`, `pgVerifCab`, `pgIdentiteCab`), `app-cabr2.js` (435 lignes : `actionsClient`, `pgFicheClient`, `pgGraphiquesClient`, `A.cabconfier`, `A.cabfinlien`, `A.cabetab`, `pgCollaborateurs`, `pgCollaborateur`, `A.colconf`, `pgInvitations`, `A.cabinviter`, `auditDeDepartCab`, `pgAuditCab`), `app-cabcli.js` (247 lignes : `equipeDuDossier`, `FILTRES_CCL`, la liste des clients), `app-cab.js` (586 lignes : `ROLE`, `cabHome`, `RK`, `cabTeam`, `tSyn`, `tBanque`, l. 279 à 303), `app-cab2.js` (`tEcr`, `A.newE`, `tComptes`, `balView`), `app-soc.js` (`mcLiaison`, écran 099), `app-real4.js` (238 lignes : `pgSocCabinet`, écran 103, `A.cabfin`, `A.cabinv`, la déclaration et la recherche des cabinets) ;
- `cahier/2-base-de-donnees` : `partie-03-cabinet-et-dossiers.md` et ses tables (`cabinets`, `dossiers_cabinet`, `equipes_dossier`, `liens_cabinet`, `invitations_cabinet`, `etablissements_cabinet`, `autorisations_cabinet`, `referentiel_autorisations_cabinet`, `partages_dossier`, `referentiel_partages_dossier`, `comptes_expert_comptable`, `honoraires_dossier`, `temps_passes`, `vigilances_lcbft`, `beneficiaires_effectifs`, `lettres_mission`, `signatures_electroniques`, `echeances_dossier`) ;
- `cahier/4` : LP1, R20, R23, R39, EQ1 à EQ15 et le tableau récapitulatif, S11, S12, D14 ; `cahier/5`, lots L46 à L52 ; `ETUDE-EQUIPE-CABINET.md` (dont le § 5.1, fusion de 210 et 219) ; `COMPTES.md` ; `CONTRADICTIONS.md`, Q2, Q3, S11, S12, S127 à S131 ;
- les règles, lues en entier : `CLAUDE.md`, `cabinets.md`, `societe-et-etablissements.md`, `inscription-et-verification.md`, et les lignes changées par le commit a7bf4431 (décision de l'éditeur du 12/12/2026 sur le cabinet lié et l'expert-comptable déclaré, écrite le 13/12/2026 dans `cabinets.md`, `comptabilite.md`, `isolation-et-lectures.md`, `connexion-et-securite.md`, `emails-audit-fichiers.md` et `tableau-de-bord.md`) ; lues par recherche ciblée sur le cabinet, l'équipe, le lien et leurs lectures : `isolation-et-lectures.md`, `comptes-et-equipe.md`, `connexion-et-securite.md`, `comptabilite.md`, `charges-et-tva.md`, `tableau-de-bord.md`, `emails-audit-fichiers.md`, `demonstration.md`, `ecrans.md`, `developpement.md`, `nouveau-piliqi.md` ;
- les études des parties 2 (Q1, Q16, D9, A14 et A15 de 211), 3 (F3.1, F3.4, E3.14), 4 (Q4.8), 9 (E9.14, F9.4), 10 (C5, M10.26), 11 (Q11.2, C1 à C4, M11.52, F11.10) et 12 (F12.13, C5), citées sans les refaire.

Les numéros d'écrans sont ceux de la galerie (`PARTIES-ET-ECRANS.md`, liste des 229), comme dans les études précédentes.

Trois décisions de l'éditeur s'appliquent à toute l'étude :

- 10/12/2026 : les écrans de l'espace du cabinet se modernisent, au style des écrans nouveaux, avec toutes leurs fonctionnalités et ce qui leur manque. 110, 209, 210, 212, 213, 215 et 219 sont donc redessinés (R13.1 à R13.6). 099 et 103 sont des écrans de l'espace de la société : ils se gardent tels quels et ne se complètent que de ce qui leur manque (E13.1, E13.2).
- 12/12/2026, écrite dans les règles par le commit a7bf4431 : le cabinet lié et l'expert-comptable déclaré ont les mêmes droits sur la société, comptabilité de la société et FEC compris ; seule change la place : le cabinet lié travaille depuis l'espace de son cabinet, où il voit la société de son client dans le dossier de ce client ; l'expert-comptable déclaré travaille directement dans l'espace de la société, où il voit et fait ce que le cabinet lié voit et fait dans son espace. La double authentification reste obligatoire pour tout compte d'un cabinet, est proposée à l'expert-comptable déclaré, et est exigée de l'un comme de l'autre pour clôturer un exercice et produire le FEC (`cabinets.md`, `comptabilite.md`, `connexion-et-securite.md`). La consigne de cette étude décrivait d'abord les places à l'envers ; le coordinateur l'a corrigée le 13/12/2026, et l'étude suit le texte des règles.
- 13/12/2026 : l'éditeur n'est jamais obligé de répondre ; l'option a recommandée de chaque question s'applique sans réponse.

Repères utilisés dans tout le texte :

- M13.1 à M13.49 : manques ;
- D1 à D4 : décisions de droit de cette étude, à numéroter dans `cahier/4` par le coordinateur ; « cahier/4 · EQ5 » : une entrée existante ; « Q11.2 de l'étude de la partie 11 » : un repère d'une autre étude ;
- Q13.1 à Q13.4 : questions pour l'éditeur ;
- R13.1 à R13.6 : écrans existants de l'espace du cabinet, redessinés ; E13.1 et E13.2 : écrans existants de l'espace de la société, gardés et complétés ; N13.1 à N13.4 : écrans nouveaux ; F13.1 à F13.21 : défauts ;
- C13.1 à C13.7 : contradictions ;
- [S1] à [S9] : sources (section 8).

« Société » désigne l'entreprise inscrite à PILIQI, « établissement » chacun de ses SIRET ; un cabinet est une société de type « Cabinet d'expertise comptable », avec ses propres établissements. « Client » désigne la société qu'un cabinet suit ; « dossier », la fiche de travail que le cabinet tient pour elle, liée ou non. « Membre du cabinet » remplace « collaborateur », mot des écrans actuels, cité tel quel. L'image 209 dit encore « Magasins » : le défaut renvoie à F3.4 de l'étude de la partie 3. La partie couvre l'espace du cabinet hors de la production des dossiers : son tableau de bord et son accueil, ses dossiers et leurs états, ses invitations et ses liens, son équipe, les qualités et les rôles, son identité et sa vérification à l'Ordre, son journal d'audit ; et, du côté du client, la page du lien (099) et la page « Cabinet comptable » (103), avec la déclaration de l'expert-comptable. Ce que le lien ouvre est la partie 14, les échanges et « Mon cabinet » la partie 15, la production des dossiers (lettre de mission, vigilance, écritures, révision, clôture, livrables, honoraires) les parties 16 et 17 : l'étude ne les cite que pour ce que la partie 13 leur impose, hors la comptabilité du client tenue dans le dossier, que le coordinateur a demandé d'ajouter ici (N13.4).

## 1. En bref

**Les règles du cabinet sont parmi les plus complètes de PILIQI : vérification à l'Ordre, isolation de chaque dossier, rôles, qualités et signataire, invitations et demandes, déclaration de l'expert-comptable, fin du lien, et depuis le 12/12/2026 les mêmes droits pour le cabinet lié et l'expert-comptable déclaré. Ce qui manque est surtout ce que la loi ajoute autour du lien (mandat de télétransmission et partenaire EDI, reprise par un confrère, fin de mission, rôles RGPD, conservation de la vigilance), les écrans de l'équipe (qualités, rôles, équipe du dossier, signataire, responsable du dispositif), qu'aucune image ne dessine encore, et les tables de totaux du tableau de bord du cabinet. Les écrans actuels de l'espace du cabinet sont les plus éloignés des règles : matrice de droits modifiable, « Clients confiés », un membre qui invite un client, « Mot de passe : l'identifiant », carte de démonstration, heures du dossier montrées à toute l'équipe.**

- **49 manques :** droit 10, besoins des professionnels 8, écrans et états 14, pour le lot du code 17.
- Les plus lourds :
  - aucun écran ne dessine la qualité des membres, leurs rôles par dossier, le signataire et le responsable du dispositif anti-blanchiment, alors que les règles les décident en détail (M13.23 à M13.26, N13.1, N13.2) ;
  - la télétransmission « au titre du mandat du signataire » n'a ni partenaire EDI, ni information du client, ni règle sur ses identifiants des impôts (M13.3, M13.4, D2, Q13.1) ;
  - le changement de cabinet et la fin de mission : ni avis au cabinet quitté, ni rappel du devoir d'informer le confrère, ni ce que chacun garde dit sur l'écran (M13.5, M13.6, D3) ;
  - la vigilance anti-blanchiment gardée dix ans sans purge, quand la loi dit cinq ans après la fin de la relation (M13.8, C13.2) ;
  - la comptabilité du client lié, tenue dans le dossier selon les rôles depuis le 12/12/2026, n'a pas d'écran : les onglets actuels « Écritures », « Comptes » et « Banque » du dossier tiennent une comptabilité propre au cabinet, sans brouillard, sans validation ni double authentification (M13.32, N13.4) ;
  - aucune table de totaux pour les pièces traitées du mois, le temps passé et les charges à valider, et `facturesAEncaisser` parcourt tous les documents (M13.43 à M13.45, F13.4) ;
  - `isolation-et-lectures.md` a 39 379 caractères : les six lignes que demande la partie le font passer au-delà de 40 000 ; il se partage en deux (M13.46).
- 4 décisions de droit :
  - D1 : l'expert-comptable déclaré, dont PILIQI ne vérifie pas la qualité, n'est jamais présenté comme inscrit à l'Ordre et ne signe, n'atteste ni ne vise rien dans PILIQI ;
  - D2 : la télétransmission d'un cabinet lié passe par un partenaire EDI nommé, le client en est informé au lien, et PILIQI ne demande ni ne garde jamais les identifiants de l'espace professionnel du client ;
  - D3 : changement de cabinet et fin de mission : le cabinet quitté est prévenu sans connaître le suivant, le nouveau cabinet coche qu'il a informé son prédécesseur, les pièces ne quittent jamais la société, rien ne se retient pour des honoraires impayés ;
  - D4 : rôles RGPD du lien (PILIQI sous-traitant de chaque société, le cabinet responsable de sa production et de sa vigilance, sous-traitant de son client pour la paie) et rappel du secret aux membres.
- Compléments de `cahier/4` : EQ5 (texte de L. 561-12 lu, cinq ans), EQ8 (BOFiP, partenaire EDI), EQ12 (L. 561-5, IV), EQ15 (ordonnance, art. 21 lu), S11 (départ d'un cabinet), R39 (ordonnance, art. 3 et 7 lus).
- 4 questions pour l'éditeur, avec mon choix par défaut :
  - Q13.1 : un partenaire EDI agréé, fournisseur externe derrière une interface, nommé sur la page de la CA3 et dans le modèle de lettre de mission (a) ;
  - Q13.2 : 110 et 209 fondus en un seul accueil du cabinet, dont les blocs suivent le rôle de chacun (a) ;
  - Q13.3 : chaque dossier porte l'établissement du cabinet où il se facture, choisi par le propriétaire (a) ;
  - Q13.4 : un rappel du secret professionnel et de la discrétion, lu et accepté une fois par chaque membre du cabinet à sa première connexion (a).
- Écrans : 6 entrées redessinées pour 7 écrans (R13.1 à R13.6 : 209, 110, 213, 210 et 219 fondus en « Membres et équipes », 212, 215) ; 2 écrans de la société gardés et complétés (E13.1 : 099, E13.2 : 103) ; 4 écrans nouveaux (N13.1 « Fiche d'un membre », N13.2 « Équipe du dossier » et sa bannière, N13.3 « Retirer un membre », N13.4 « Comptabilité » du dossier d'un client lié) ; les neuf images vues.
- 21 défauts, dont la carte « Ma démonstration » (F13.1), les factures à encaisser lues dans tous les documents (F13.4), le montant et l'auteur du crédit de TVA au tableau de bord (F13.5), « Mot de passe : l'identifiant » (F13.7), la matrice de droits et l'invitation par un membre (F13.9, F13.11), les heures du dossier montrées à tous (F13.13), les auteurs des vérifications inversés au journal (F13.14), « Ont accès à votre société » qui liste tout le cabinet (F13.17), la fin du lien sans double authentification (F13.19), l'établissement du client ouvert depuis le cabinet (F13.20).
- 7 contradictions, toutes entre les règles et les documents de travail du cahier : la décision du 12/12/2026 face au cahier 2 et au cahier 5 (C13.1), la vigilance gardée dix ans (C13.2), « un cabinet n'a pas d'établissement » (C13.3), le type des invitations (C13.4), les rôles d'`equipes_dossier` (C13.5), la matrice de L47 et « Inviter par SIREN » de L48 (C13.6), le contrôle de nuit de `liens_cabinet` (C13.7).
- Ce qui reste incertain :
  - le décret n° 2012-432 n'est lu nulle part mot pour mot : Légifrance refuse la lecture automatique, et la commande qui l'aurait lue a été refusée ; les art. 147, 148 et 151 sont lus à travers `ETUDE-EQUIPE-CABINET.md`, les art. 163 et 168 seulement en résumé (D3) ; ses articles sur la publicité et l'indépendance ne sont pas lus ;
  - l'ordonnance n° 45-2138 est lue dans une version en vigueur au 10/01/2022, dernière modification du 06/11/2020 : une modification plus récente n'est pas vérifiée ;
  - le partenaire EDI : le BOFiP et les fiches d'impots.gouv.fr ne sont lus qu'en résumé ; le choix d'un partenaire, son agrément et son coût sont à l'éditeur (Q13.1) ;
  - la conservation de la vigilance : L. 561-12 est lu mot pour mot, mais ni le référentiel de la CNIL sur la lutte contre le blanchiment, ni la norme anti-blanchiment de l'Ordre (NPLAB) ne sont lus (C13.2) ;
  - la qualification RGPD du cabinet (responsable du traitement ou sous-traitant selon la mission) n'est lue qu'en résumé de commentaires, sans le guide de l'Ordre (D4).

## 2. Ce qui est complet

Ce que les règles décident et que la maquette dessine déjà, pour le Cabinet Exemple (Claire D., propriétaire ; Paul R., Inès B., Sarah V. et Marc L., membres) et ses clients liés.

| Point | Où c'est décidé | Où c'est dessiné | Conformité |
|---|---|---|---|
| Un cabinet est une société de type « Cabinet d'expertise comptable », 69.20Y ou 69.20Z contrôlé avant tout courrier, validée par le courrier recommandé | `cabinets.md`, `inscription-et-verification.md` | Partie 2 (211 « Vérification du cabinet ») ; 209, bloc « Vérification du cabinet » | En partie : 69.20Z seul (F13.2) ; les états avant la vérification manquent (M13.19) |
| Inscription au tableau de l'Ordre vérifiée par l'annuaire, sinon par l'éditeur, voie réelle dite | `cabinets.md` ; cahier/4 · R39 | 211 (partie 2) ; 215 (événements) | En partie : auteurs inversés au journal (F13.14) |
| Un cabinet non vérifié n'invite, ne lie ni ne lit aucun client | `cabinets.md` | `TEXTE_NON_VERIFIE` (app-cabr.js) | Conforme au texte ; l'écran d'un cabinet non vérifié n'est pas dessiné (M13.19) |
| Le cabinet n'ouvre jamais un établissement de son client ; il lit les pièces sous huit cases | `cabinets.md`, `isolation-et-lectures.md` | 099 (cases du client), 103 | En partie : `A.cabetab` ouvre encore un établissement (F13.20) |
| Seul le propriétaire du cabinet invite, demande, accepte, refuse, retire et met fin au lien | `cabinets.md` | `estProprietaireCab()` pour « Mettre fin au lien », « Inviter par SIREN » (app-cabcli.js, l. 234) | En partie : « Nouveau client » et l'invitation du Dr A. K. ouverts à Paul R. (F13.11) |
| Invitation d'un SIREN libre : établissements choisis par le cabinet, activation par la personne, société validée sans courrier | `cabinets.md` | « Inviter un client » (`A.cabinviter`), invitations de 213 | En partie : le choix des établissements n'est pas dessiné à l'invitation (M13.21) |
| SIREN déjà inscrit : demande de rattachement ; SIREN d'un cabinet inscrit : « Ce SIREN ne peut pas être invité par votre cabinet. » | `cabinets.md`, `isolation-et-lectures.md` | `pgInvitations` | Conforme |
| Le propriétaire du client désigne un cabinet vérifié, cherché par SIREN ou par nom, vingt au plus | `cabinets.md`, `isolation-et-lectures.md` | 103, « Désigner votre cabinet » (`CABINETS_VERIFIES`, `.slice(0, 20)`) | Conforme |
| Cases, établissements ouverts et partages réglés par le seul propriétaire du client | `cabinets.md` | 099 (bascules), 103 (formulaire des cases) | En partie : « Factures électroniques : reçues et émises » (F9.4 de l'étude de la partie 9, repris) |
| Déclaration de l'expert-comptable par le SIREN de son cabinet, dénomination lue au répertoire, comptes de la société par personne, lien de 7 jours | `cabinets.md`, `connexion-et-securite.md` | 103, « Déclarer votre expert-comptable », « L'inviter à créer son espace » | En partie : la liste des personnes déclarées et l'état de leurs comptes manquent (M13.27) |
| Un seul cabinet à la fois ; en lier ou en déclarer un autre met fin au précédent, après une confirmation qui le nomme | `cabinets.md` | 103 (« Déclarer un autre expert-comptable ») | En partie : la confirmation ne dit pas ce que chacun garde (M13.28) |
| Fin du lien : accès arrêté aussitôt, inscrit aux deux journaux d'audit | `cabinets.md` | `A.cabfinlien` (cabinet), `A.cabfin` (103) | En partie : sans double authentification (F13.19) ; sans ce qui reste (M13.28) |
| Factures à encaisser du client au tableau de bord : nombre, restant dû, retard, sans nom ni numéro | `isolation-et-lectures.md` | 209, colonne « Factures à encaisser » (`ligneClientDuTableau`) | Conforme à l'écran ; lu dans tous les documents (F13.4) |
| Crédit de TVA de départ à vérifier : le seul fait, au tableau de bord | `isolation-et-lectures.md` | 209, « Crédit de TVA de départ à vérifier » | Conforme sur 209 ; 110 montre le montant et l'auteur (F13.5) |
| Ni chiffres clés ni graphiques du client pour le cabinet | `cabinets.md`, `tableau-de-bord.md` | 209 sans graphique | En partie : « Graphiques » dans la fiche du client (F13.21) |
| Propriété d'un cabinet transmise à un membre actif | `cabinets.md`, `comptes-et-equipe.md` | Partie 1 (transmission de la propriété) | Hors de cette partie |
| Avis, jamais refus, quand les membres non inscrits dépassent quinze fois les inscrits | `cabinets.md` ; cahier/4 · EQ4 | Aucun | Manque (M13.23) |
| La vigilance d'un dossier lue par le signataire, le responsable du dispositif et le propriétaire, jamais par le client | `cabinets.md`, `isolation-et-lectures.md` | Partie 16 ou 17 (vigilance) | Hors de cette partie ; la désignation du responsable manque ici (M13.26) |
| Identification du client avant la lettre de mission ; vérification pendant l'entrée en relation quand le risque paraît faible | `cabinets.md` ; cahier/4 · EQ12 ; CMF, L. 561-5, I et IV [S4] | Partie 16 ou 17 | Conforme au droit : l'invitation et le lien précèdent la lettre de mission sans la remplacer |
| Un membre non inscrit au tableau travaille sous la direction et la responsabilité du signataire inscrit : sans signataire valable, le dossier n'accepte que la collecte, le brouillard et les questions ; l'avis des quinze membres non inscrits par membre inscrit | `cabinets.md` ; cahier/4 · EQ3, EQ4 ; ordonnance, art. 20 (« sans être inscrit au tableau de l'ordre en son propre nom et sous sa responsabilité » ; « la direction suivie de ces travaux ») ; art. 22 (l'expert-comptable inscrit ne peut être salarié que « chez un autre membre de l'ordre » ou des employeurs qu'il énumère) [S1] | Aucun écran (bannière de N13.2, avis de R13.4) | Conforme au droit lu ; écrans manquants (M13.25, M13.23) |
| Un membre ne voit que les dossiers où il a un rôle ; « Page introuvable. » pour un autre | `cabinets.md`, `isolation-et-lectures.md`, `ecrans.md` | Aucun écran de l'équipe ne le montre | Manque (M13.24, N13.2) |

## 3. Ce qui manque

Chaque manque dit ce qui manque, puis où l'étude le traite.

### 3.1 Droit

- **M13.1 · Les mêmes droits, écrits le 13/12/2026, ne sont pas encore partout.** Les règles disent depuis le commit a7bf4431 que le cabinet lié et l'expert-comptable déclaré ont les mêmes droits sur la société, comptabilité et FEC compris, seule la place changeant (`cabinets.md`, `comptabilite.md`). Le cahier 2 (`comptes_expert_comptable` : « lecture seule, ni suivi des pièces ni questions »), le cahier 5 (L50, test de cette lecture seule) et la maquette (103, N13.4) disent encore l'ancien état. → C13.1, N13.4.
- **M13.2 · L'expert-comptable déclaré n'a pas de qualité vérifiée.** « Nul ne peut porter le titre d'expert-comptable […] s'il n'est inscrit au tableau de l'ordre » (ordonnance n° 45-2138, art. 3, I) ; exerce illégalement celui qui, « sans être inscrit au tableau de l'ordre en son propre nom et sous sa responsabilité, exécute habituellement des travaux prévus par les deux premiers alinéas de l'article 2 » (art. 20) [S1]. PILIQI contrôle seulement que le SIREN déclaré a le code 69.20Y ou 69.20Z (`cabinets.md`), jamais l'inscription de la personne. Les mêmes droits que le cabinet lié ne disent pas ce que PILIQI affiche pour lui ni ce qu'il signe. → D1.
- **M13.3 · La télétransmission n'a ni partenaire EDI ni information du client.** Les règles télétransmettent la CA3 et la DSN « au titre du mandat du signataire » (`cabinets.md`, `charges-et-tva.md`). Le mandat implicite couvre, pour l'administration fiscale, « l'adhésion aux téléprocédures et le choix d'un partenaire EDI » (décret n° 2012-432, art. 151, al. 4, lu à travers `ETUDE-EQUIPE-CABINET.md`) [S2] ; seul un partenaire EDI transmet, et le client choisit qui télétransmet, le partenaire mandaté devant au moins être informé (BOI-DJC-EXPC-20-40-20, § 20 et 40, lu en résumé) [S5]. Aucune règle ne nomme le partenaire ni ne dit comment le client l'apprend. → D2, Q13.1.
- **M13.4 · L'espace professionnel du client.** Sur impots.gouv.fr, chaque cabinet a son propre espace professionnel ; le client y donne à son comptable un accès par délégation, total ou partiel, et le cabinet ne doit pas créer d'espace avec les identifiants de son client [S6]. Aucune règle ne dit que PILIQI ne demande jamais ces identifiants, ni où le cabinet note la délégation reçue. → D2.
- **M13.5 · La reprise d'un client par un confrère.** Le professionnel appelé à remplacer un confrère doit l'en informer avant d'accepter la mission (décret n° 2012-432, art. 163, lu seulement en résumé) [S2]. Les règles font seulement « en lier ou en déclarer un autre met fin au précédent » (`cabinets.md`) : ni avis au cabinet quitté, ni rappel au nouveau. → D3.
- **M13.6 · La fin de mission.** Le droit de rétention d'un professionnel impayé se limite à ses propres travaux, après information du président du conseil régional, et les documents remis par le client lui sont toujours rendus (décret n° 2012-432, art. 168, lu en résumé ; Cass. 1re civ., 14/09/2022, n° 21-18.211, lu en résumé) [S2] [S7]. Les règles disent ce que chacun garde à la fin du lien (`cabinets.md`), mais rien n'empêche un écran de retenir un livrable pour un impayé, et la confirmation de fin ne le dit pas. → D3, M13.28.
- **M13.7 · Qui répond des données du lien.** « Le cabinet est responsable du traitement des données de ses dossiers » (`cabinets.md`) ; cahier/4 · S11 et R23 font de PILIQI le sous-traitant de chaque société. Rien ne dit le rôle du cabinet pour les données qu'il lit chez son client par le lien, ni pour la paie, qu'il traite pour le compte du client : un sous-traitant agit sur « instruction documentée du responsable du traitement », sous un contrat qui prévoit la confidentialité et le sort des données à la fin (RGPD, art. 28, § 3, a, b et g) [S3]. → D4.
- **M13.8 · La conservation de la vigilance anti-blanchiment.** Les experts-comptables sont soumis à la lutte contre le blanchiment (CMF, L. 561-2, 12°) et conservent « pendant cinq ans à compter de la clôture de leurs comptes ou de la cessation de leurs relations avec eux les documents et informations […] relatifs à leurs relations d'affaires […] ainsi qu'aux mesures de vigilance mises en œuvre », « sous réserve de dispositions plus contraignantes » (L. 561-12) [S4]. cahier/4 · EQ5 et `cabinets.md` gardent tout le dossier dix ans « sans purge », vigilance comprise, et EQ5 laisse « à confirmer au regard du RGPD ». → complément de cahier/4 · EQ5, C13.2.
- **M13.9 · Le secret des membres du cabinet.** L'ordonnance soumet au secret professionnel les experts-comptables, les salariés autorisés des articles 83 ter et 83 quater, les stagiaires et les professionnels à accès partiel (art. 21) [S1] ; les autres membres n'y sont pas nommés : leur discrétion vient du professionnel, qui s'assure qu'ils « ont une compétence appropriée » et respectent la déontologie (décret, art. 147 et 148, lus à travers `ETUDE-EQUIPE-CABINET.md`) [S2], et du contrat du sous-traitant, qui veille à ce que les personnes autorisées « se soient engagées à respecter la confidentialité » (RGPD, art. 28, § 3, b) [S3]. Aucune règle ne le rappelle au membre. → D4, Q13.4.
- **M13.10 · Ce que PILIQI montre et garde de l'identification du client.** Le cabinet identifie son client et le bénéficiaire effectif, et vérifie leur identité avant d'entrer en relation, ou pendant l'entrée en relation quand le risque paraît faible (CMF, L. 561-5, I et IV) [S4]. Le cabinet lit l'identité légale de son client lié, lue au registre national des entreprises ou au répertoire Sirene (`isolation-et-lectures.md`), mais rien ne lui permet de la reprendre dans la vigilance du dossier avec sa source et sa date, et PILIQI ne lit pas le registre des bénéficiaires effectifs. → complément de cahier/4 · EQ12 ; parties 16 et 17 (vigilance).

### 3.2 Besoins des professionnels

- **M13.11 · L'expert-comptable signataire.** Il signe seul la lettre de mission, l'attestation, les rapports, fait la clôture définitive et tient la vigilance (`cabinets.md`). Il a besoin de la liste de ses dossiers à risque : sans lettre de mission signée, vigilance à revoir, signature attendue, clôture à faire, qualité qui arrive à son terme. Aucun écran ne la donne ; 110 mêle les priorités de toute l'équipe. → R13.2.
- **M13.12 · Le petit cabinet.** Un expert-comptable seul, ou avec un ou deux membres, compose l'équipe de chaque dossier à la main, puisque l'acceptation d'un lien crée le dossier « sans équipe » (`cabinets.md`). Il a besoin qu'on lui propose une équipe : lui-même signataire quand sa qualité est vérifiée, et la reprise de l'équipe d'un autre dossier, chaque proposition restant à valider. → N13.2.
- **M13.13 · Le cabinet de plusieurs établissements.** Un cabinet a son siège et ses bureaux, chacun établissement où il facture ses honoraires (`cabinets.md`) ; rien ne dit dans quel établissement se facture un dossier, ni ne filtre les dossiers par bureau. → Q13.3, R13.3.
- **M13.14 · Le départ d'un membre.** Un membre retiré perd ses rôles dans la même transaction (`cabinets.md`) : ses dossiers restent sans signataire ou sans chef de mission, sans que le propriétaire l'ait vu avant de valider. Il a besoin de voir les dossiers touchés et de remplacer le membre dans chacun, dans le même geste. → N13.3.
- **M13.15 · Le membre du cabinet.** Il ne voit que ses dossiers (`cabinets.md`) : il a besoin de « Mes dossiers », avec son rôle sur chaque ligne, et de savoir pourquoi un geste lui est refusé (« Votre rôle dans ce dossier ne permet pas de valider. »). Ni 213, ni 110 ne montrent son rôle. → R13.2, R13.3.
- **M13.16 · Le responsable du dispositif anti-blanchiment.** Il est désigné par le propriétaire, un à la fois, et lit la fiche et la vigilance de tous les dossiers (`cabinets.md`). Aucun écran ne le désigne ni ne lui montre les revues échues de tous les dossiers ; 219 ne le connaît pas. → R13.4 ; parties 16 et 17 (registre de la vigilance).
- **M13.17 · Le chef d'entreprise client.** Il veut savoir qui, au cabinet, voit sa société (103 montre tout le cabinet, F13.17), ce que son cabinet peut faire (099), ce qu'il garde s'il change de cabinet, et pouvoir changer sans perdre sa comptabilité. → E13.1, E13.2, D3.
- **M13.18 · L'expert-comptable déclaré et le propriétaire qui le déclare.** Le propriétaire crée un compte par personne déclarée, suspend, réactive, retire, réintègre et redonne l'accès (`cabinets.md`) ; 103 n'a pas la liste de ces personnes ni l'état de leur compte (lien envoyé, lien expiré, actif, suspendu, retiré), ni le rappel que la double authentification leur est proposée et sera exigée pour clôturer et produire le FEC. → E13.2.

### 3.3 Écrans et états

- **M13.19 · Les états du cabinet sur son tableau de bord.** 209 ne dessine que le cabinet validé, contrôlé et vérifié. Manquent : inscription qui attend son code, code d'activité à contrôler par l'éditeur, inscription à l'Ordre à déclarer, en attente de l'éditeur, refusée, radiation constatée, cabinet suspendu, résilié, révoqué, SIREN corrigé (vérifications à refaire, liens sans accès), chacun avec ce qu'il permet (dossiers non liés seulement, fin des liens, retrait des invitations). → R13.1.
- **M13.20 · Les états d'un dossier.** Un dossier est « non lié », « en invitation », « lié » ou « au lien terminé » (`cabinets.md`). 213 filtre « Tous », « Reliés », « En attente de liaison », « Non reliés » (`FILTRES_CCL`) : « Lien terminé » manque, et « En attente de liaison » mêle invitation et demande. → R13.3.
- **M13.21 · Les états d'une invitation ou d'une demande.** Envoyée, acceptée, refusée, expirée (7 jours), retirée, rendue caduque par PILIQI, non activée ; à l'invitation d'un SIREN libre, le choix des établissements et de leurs activités, lus au répertoire Sirene (`cabinets.md`). L'écran du cabinet ne dit jamais pourquoi une invitation est close ou non activée : le cabinet « voit seulement que l'invitation n'est pas activée » (`cabinets.md`), et la caducité n'est qu'un geste de PILIQI (`isolation-et-lectures.md`). Ni le choix ni les états « Close » et « Non activée » ne sont dessinés. → R13.3.
- **M13.22 · Les limites des invitations.** Au plus 50 invitations et demandes par jour et par cabinet ; une nouvelle invitation après un refus, ou une nouvelle demande après un refus, un retrait ou une expiration, seulement après 7 jours (`cabinets.md`). Aucun message ne les dit. → R13.3, messages de la section 6.
- **M13.23 · La qualité des membres et sa vérification.** Expert-comptable inscrit, salarié autorisé d'une association de gestion et de comptabilité, professionnel à accès partiel, stagiaire ou aucune ; n° d'inscription, conseil régional ; vérifiée, en attente, refusée, radiée ou suspendue ; l'avis des quinze membres non inscrits (`cabinets.md`). Ni 210 ni 219 ne la montrent. → R13.4, N13.1.
- **M13.24 · L'équipe du dossier.** Rôles (signataire, chef de mission, collaborateur comptable, assistant, consultation ; gestionnaire de paie et juriste en plus), un signataire et un chef de mission au plus, signataire seulement parmi les qualités vérifiées (`cabinets.md`). La maquette ne connaît que « Clients confiés » et une matrice de droits. → N13.2.
- **M13.25 · Le dossier sans signataire.** Il n'accepte que la collecte, le brouillard et les questions ; le propriétaire en est prévenu dans son « À faire » (`cabinets.md`). Ni la bannière du dossier, ni l'entrée de l'« À faire » ne sont dessinées. → N13.2, R13.1.
- **M13.26 · Le responsable du dispositif anti-blanchiment.** Sa désignation, « le propriétaire tant que personne n'est désigné », son remplacement. → R13.4.
- **M13.27 · 103 et l'expert-comptable déclaré.** La liste des personnes déclarées, l'état de chaque compte et ses gestes ; « Ont accès à votre société » limité à l'équipe du dossier avec la qualité vérifiée du signataire (`isolation-et-lectures.md`). → E13.2, F13.17.
- **M13.28 · La fin du lien.** La confirmation, des deux côtés, dit seulement que l'accès s'arrête. Il manque ce que chacun garde (`cabinets.md` : le cabinet son dossier de révision et ses livrables en lecture ; le client les livrables remis et les CA3 déposées pour lui ; en « Tenue par mon cabinet », la reprise de l'exercice dans PILIQI, `comptabilite.md`), et la double authentification, exigée pour gérer le lien (`connexion-et-securite.md`). → R13.3, E13.2, D3.
- **M13.29 · L'identité du cabinet.** 212 n'a ni le n° d'inscription au tableau de l'Ordre, ni le conseil régional, ni l'état de la vérification, que chaque document signé et la page « Mon cabinet » du client montrent (`cabinets.md`, `isolation-et-lectures.md`). → R13.5.
- **M13.30 · Le journal d'audit du cabinet.** Chaque geste sur un rôle ou une qualité s'y inscrit avec qui, quand, avant, après (`cabinets.md`) ; 215 n'a ni ces événements, ni filtre par membre ou par dossier, ni la période bornée qu'exige la vitesse. → R13.6.
- **M13.31 · Deux accueils pour les mêmes comptes.** 110 « Bonjour Claire » et 209 « Cabinet Exemple » s'ouvrent aux mêmes cinq comptes, chacun avec ses tuiles et sa liste (D16, D24). → Q13.2.
- **M13.32 · La comptabilité du client lié dans le dossier.** Depuis le 12/12/2026, le cabinet lié tient, dans le dossier de son client, la comptabilité de la société « Tenue dans PILIQI » : l'assistant saisit au brouillard ; le collaborateur comptable saisit, valide, extourne, lettre et affecte la banque ; le chef de mission fige les mois, valide les travaux d'inventaire et produit le FEC ; le signataire arrête les comptes et clôture l'exercice ; la consultation lit ; sans signataire valable, ni validation, ni clôture, ni FEC ; double authentification pour la clôture et le FEC ; seulement quand le lien ouvre ce que demande la « Tenue par mon cabinet » (`comptabilite.md`, `isolation-et-lectures.md`). Les onglets « Banque » (147), « Écritures » (148) et « Comptes » (149) du dossier tiennent une comptabilité propre au cabinet, sans ces états ni ces rôles. → N13.4.

### 3.4 Pour le lot du code

Principe commun :

- chaque ligne (dossier, invitation, demande, lien, membre, qualité, rôle, compte de l'expert-comptable déclaré, événement du journal) se désigne par son uuid, jamais par son `id` (`isolation-et-lectures.md`) ;
- une action qui reçoit un dossier, un membre, une qualité ou un rôle déjà chargés les relit dans le cabinet actif avant toute écriture ; une action sur le lien, du côté du client, relit le lien dans la société active ;
- chaque geste sur une qualité, un rôle, le responsable du dispositif, une invitation, une demande ou un lien s'inscrit au journal d'audit du cabinet (qui, quand, avant, après), et, pour un lien, à celui du client ;
- les tables de totaux sont écrites par la base dans la transaction de l'opération qui les change, depuis les montants et les états enregistrés, et vérifiées chaque nuit (`developpement.md`, « Vitesse ») ; une table d'une société cliente se lit depuis le cabinet par le lien actif, filtrée par les établissements ouverts ; une table du cabinet est `BelongsToSociete` sur le cabinet.

`cahier/2` décrit le cabinet dans sa partie 3 ; `cabinets`, `equipes_dossier`, `comptes_expert_comptable`, `etablissements_cabinet` et `autorisations_cabinet` n'ont pas d'`uuid` ; aucune table ne garde la qualité des membres, le responsable du dispositif, les établissements choisis à l'invitation, l'établissement de facturation d'un dossier, ni aucun total du cabinet.

| Repère | Table ou colonne | Ce qui manque | Isolation | Unicités | Jeton |
|---|---|---|---|---|---|
| M13.33 | `cabinets`, `equipes_dossier`, `comptes_expert_comptable` | `uuid` (une ligne de l'équipe se retire, un compte de l'expert-comptable déclaré se suspend, depuis un écran) | Inchangée | `uuid` unique | — |
| M13.34 | `qualites_membres_cabinet` (nouvelle) | Compte du cabinet (clé composée (societe_id, user_id)), qualité (`expert_comptable_inscrit`, `salarie_autorise_agc`, `acces_partiel`, `stagiaire`, `aucune`), forme d'exercice de l'inscrit (`individuel`, `associe`, `salarie`, `mandataire_social`), n° d'inscription, conseil régional, état (`declaree`, `en_attente`, `verifiee`, `refusee`, `radiee`, `suspendue`), voie et date de la vérification, fichier de la preuve ; historique en ajout seul | `BelongsToSociete` (le cabinet) ; la base refuse une ligne dans une société qui n'est pas un cabinet | (societe_id, numero_inscription) parmi les qualités en cours, jamais dans tout le logiciel ; une qualité en cours par compte | Déclaration, vérification |
| M13.35 | `cabinets` | `responsable_dispositif_user_id` (clé composée (societe_id, user_id) vers un membre actif ; vide = le propriétaire) | `BelongsToSociete` | — | Désignation |
| M13.36 | `equipes_dossier` | Rôles `signataire`, `chef_de_mission`, `collaborateur_comptable`, `assistant`, `consultation`, un seul par personne et par dossier ; colonnes à part `gestionnaire_paie` et `juriste`, qui s'y ajoutent ; retrait de `acces` et de `comptable` (C13.5) | `BelongsToSociete` ; clés composées vers le dossier et le compte | Un signataire au plus et un chef de mission au plus par dossier (index uniques partiels) ; (societe_id, dossier_id, user_id) | Chaque geste |
| M13.37 | `equipes_dossier` (déclencheurs) | Le signataire n'est accepté qu'avec une qualité `expert_comptable_inscrit` ou `salarie_autorise_agc` en état `verifiee` ; la radiation ou la suspension d'une qualité retire, dans la même transaction, chaque rôle de signataire du compte ; le retrait d'un membre retire ses rôles | Déclencheurs écrits dans le contexte du cabinet | — | — |
| M13.38 | `invitations_cabinet` et `invitations_cabinet_etablissements` (nouvelle) | Contrainte `type_activite IN ('commerce','services')` retirée (C13.4) ; les établissements choisis (NIC, nom, adresse lus au répertoire, activités proposées et confirmées) ; états `caduque` et `non_activee` | Invitation : `BelongsToSociete` (le cabinet) ; ses établissements, clé composée (societe_id, invitation_id) | Une invitation ouverte par (cabinet, SIREN) (déjà) | Envoi, retrait |
| M13.39 | `dossiers_cabinet` | `etablissement_facturation_id`, clé composée (societe_id, etablissement_id) vers un établissement du cabinet (Q13.3) | `BelongsToSociete` | — | — |
| M13.40 | `liens_cabinet` (contrôle de nuit) | Le contrôle « Compte cité » compare `u.societe_id <> t.societe_id` alors que le déclencheur accepte un compte du cabinet (`cabinet_id`) : à réécrire sur la même condition que le déclencheur (C13.7) | Filtre explicite par société (protocole, point 2) | — | — |
| M13.41 | `comptes_expert_comptable` | Note « lecture seule, ni suivi des pièces ni questions » à remplacer par les droits du 12/12/2026 ; colonne de l'état du lien du mot de passe (`envoye`, `expire`, `choisi`) lue par 103 (E13.2) | `BelongsToSociete` (la société cliente) | — | — |
| M13.42 | `honoraires_dossier` | Note « un cabinet n'a pas d'établissement » retirée ; l'honoraire vise l'établissement de facturation du dossier (C13.3) | `BelongsToSociete` | — | — |
| M13.43 | `totaux_pieces_lien_mois` (nouvelle) | Par (societe_id, lien_id, etablissement_id, mois, journal) : pièces, « À traiter », « Question », « Traitée » ; écrite à la naissance de chaque pièce que les cases ouvrent et à chaque changement de son suivi | Table de la société cliente (`BelongsToSociete`), lue depuis le cabinet par le lien actif et les établissements ouverts | (societe_id, lien_id, etablissement_id, mois, journal) | — |
| M13.44 | `totaux_temps_dossier_mois` (nouvelle) | Par (societe_id du cabinet, dossier_id, mois, user_id) : minutes saisies ; budget du mois tiré de la lettre de mission | `BelongsToSociete` (le cabinet) | (societe_id, dossier_id, mois, user_id) | — |
| M13.45 | Compte des charges à valider | Le nombre de charges « à valider » par société cliente et par établissement ou « Toute la société », dans la table que demande C5 de l'étude de la partie 10, lu par le lien | Celle de la partie 10 | Celles de la partie 10 | — |
| M13.46 | `isolation-et-lectures.md` | Six lignes (section 6, « Lignes d'isolation ») ; le fichier a 39 379 caractères et dépasse 40 000 avec elles : il se partage en deux (« Lectures permises » et « Lectures d'un cabinet et de l'expert-comptable de la société »), le tableau de `CLAUDE.md` et les `paths` mis à jour | — | — | — |
| M13.47 | `app:verifier-isolation` | Ajouter `qualites_membres_cabinet`, `invitations_cabinet_etablissements`, `totaux_pieces_lien_mois`, `totaux_temps_dossier_mois`, et la colonne `responsable_dispositif_user_id` | — | — | — |
| M13.48 | Tests | Deux signataires donnés en même temps au même dossier (groupe `concurrence`) ; radiation constatée pendant une signature ; rôle donné à un membre pendant son retrait ; invitation acceptée pendant son retrait ; 50e et 51e invitations du jour envoyées ensemble ; 7 jours moins une seconde et plus une seconde ; fin du lien pendant une requête d'un membre ; un membre sans rôle qui ouvre un dossier (« Page introuvable. ») ; un compte d'un autre cabinet ; un expert-comptable déclaré d'une autre société ; chaque geste de R13.1 à R13.6, E13.1, E13.2 et N13.1 à N13.4 en navigateur | — | — | — |
| M13.49 | Listes | Dossiers : 50 par page, index (societe_id, etat, denomination) et filtre par établissement de facturation ; membres : index (societe_id, statut, nom) ; journal d'audit : période bornée, index (societe_id, cree_le) ; invitations : index (societe_id, etat, expire_le) | — | — | — |

**Données personnelles des membres du cabinet et des personnes déclarées.**

- Ce qu'on garde : pour un membre, ce que PILIQI garde de tout compte (nom, adresse e-mail, identifiant), sa qualité, son n° d'inscription et son conseil régional, la preuve de la vérification (copie de la page de l'annuaire ou attestation), ses rôles et leur historique, son temps passé ; pour une personne déclarée par une société, son nom et son adresse e-mail professionnelle.
- Combien de temps : dossiers, équipes, rôles et leur historique, dix ans (`cabinets.md`) ; la preuve de l'Ordre, toute la relation puis cinq ans (`emails-audit-fichiers.md`) ; les adresses IP, un an (`emails-audit-fichiers.md`) ; la vigilance, selon C13.2.
- Qui la voit : le propriétaire du cabinet, toute l'équipe ; le client ne voit que le nom et le rôle de chaque membre de l'équipe de son dossier, et la qualité vérifiée, le n° et le conseil régional du signataire, jamais une qualité déclarée et non vérifiée (`isolation-et-lectures.md`) ; la personne déclarée est vue par le seul propriétaire de la société qui la déclare.
- Qui en répond : le cabinet pour ses membres et ses dossiers, la société pour les personnes qu'elle déclare ; PILIQI est leur sous-traitant (D4).

**Vitesse : chaque chiffre et sa table.**

| Chiffre | Écran | Table de totaux | Grain | Mise à jour |
|---|---|---|---|---|
| Factures à encaisser : nombre, restant dû, dont en retard | 209 (colonne), R13.1 | `totaux_a_encaisser` (`developpement.md`), lue par le lien, établissements ouverts avec « Factures : voir toutes celles de l'établissement » | établissement × vendeur × jour d'échéance × facture ou retenue de garantie | émission, paiement, contre-passation, imputation d'un avoir ; le retard se calcule à la lecture |
| Charges à valider | 209, 110 | Celle de C5 de l'étude de la partie 10 (M13.45) | société cliente × établissement ou « Toute la société » × état | saisie, validation, annulation d'une charge |
| Crédit de TVA de départ à vérifier | 209 | Aucune : la seule déclaration la plus récente de la société, lue par l'index (societe_id, declare_le) | — | — |
| Pièces du mois et part traitée | 213 (colonne « Novembre »), 110 (« À traiter », « Pièces à comptabiliser ») | `totaux_pieces_lien_mois` (M13.43) | société cliente × lien × établissement × mois × journal | naissance d'une pièce ouverte par une case ; chaque changement de son suivi |
| Opérations bancaires à affecter | 110 | Total à créer avec la banque de la société (parties 10 et 16, M10.26 de l'étude de la partie 10) : nombre d'opérations non affectées par compte bancaire | société cliente × compte bancaire | arrivée d'une opération, affectation, annulation |
| Échéances des vingt prochains jours | 110 | Aucune : `echeances_dossier` lue par l'index (societe_id, dossier_id, date), bornée aux dossiers du membre et à vingt jours | — | — |
| Temps passé contre budget | 213 (colonne « Équipe »), R13.3 | `totaux_temps_dossier_mois` (M13.44) | cabinet × dossier × mois × membre | saisie, correction ou retrait d'un temps passé |
| Entrées de l'« À faire » de la comptabilité de chaque client tenu par le cabinet | R13.1, R13.2 | Aucune : les entrées de l'« À faire » de la comptabilité de la société (partie 11), lues par le lien, bornées aux dossiers du membre | — | — |
| Nombre de dossiers, d'invitations ouvertes, de demandes reçues | R13.1, R13.3 | Aucune : comptes sur les index (societe_id, etat) de `dossiers_cabinet`, `invitations_cabinet` et `liens_cabinet` | — | — |

`cahier/2` n'a ni `totaux_pieces_lien_mois` ni `totaux_temps_dossier_mois` ; la table des charges est celle que la partie 10 a déjà demandée.

## 4. Décisions de droit

Quatre décisions, là où aucune règle ne tranche, puis les compléments d'entrées existantes. Chaque texte est prêt à copier dans `cahier/4` ; les numéros définitifs sont ceux que le coordinateur leur donne. Le décret n° 2012-432 n'est lu nulle part mot pour mot (Légifrance refuse la lecture automatique) : chaque décision qui s'y appuie le dit.

### Texte de D1

```markdown
## D1 · L'expert-comptable déclaré : mêmes droits, sans qualité vérifiée

**Question.** L'expert-comptable déclaré a, depuis le 12/12/2026, les mêmes droits que le cabinet lié sur la société. PILIQI ne vérifie pourtant ni son inscription au tableau de l'Ordre ni sa qualité. Comment PILIQI le présente-t-il, et que signe-t-il ?

**Décision de Claude : PILIQI ne présente jamais une personne déclarée comme inscrite à l'Ordre, et ne lui fait rien signer, attester ni viser. Ses gestes sont ceux de la comptabilité de la société ; ceux qui demandent un signataire vérifié n'existent qu'avec un cabinet lié.**

**Pourquoi**

- « Nul ne peut porter le titre d'expert-comptable […] s'il n'est inscrit au tableau de l'ordre » (ordonnance n° 45-2138, art. 3, I).
- Exerce illégalement la profession celui qui, « sans être inscrit au tableau de l'ordre en son propre nom et sous sa responsabilité, exécute habituellement des travaux prévus par les deux premiers alinéas de l'article 2 » (art. 20) : tenir, centraliser, ouvrir, arrêter, surveiller, redresser et consolider les comptabilités d'entreprises auxquelles il n'est pas lié par un contrat de travail (art. 2).
- PILIQI contrôle seulement que le SIREN déclaré a le code d'activité 69.20Y ou 69.20Z ; la dénomination se lit au répertoire Sirene, et les personnes sont celles que le propriétaire nomme (`cabinets.md`).
- La société reste libre de confier sa comptabilité à qui elle veut ; PILIQI ne peut que ne rien affirmer qu'il n'a pas vérifié.

**Ce que PILIQI fait**

1. Partout, l'expert-comptable déclaré se nomme « [nom], expert-comptable déclaré par la société » suivi de la dénomination lue au répertoire Sirene le jour de la déclaration (règle existante) ; jamais « expert-comptable inscrit », jamais un n° d'inscription ni un conseil régional.
2. Sur 103, sous chaque personne déclarée : « Qualité non vérifiée par PILIQI. » ; avec un lien d'aide qui explique comment le cabinet peut s'inscrire et se faire vérifier, et ce que cela ajoute (équipe, signataire, télétransmission).
3. Les comptes annuels et la liasse que le propriétaire ou l'expert-comptable déclaré produisent dans l'espace de la société ne portent aucun bloc de signature, aucune attestation de présentation ni aucun visa ; le pied de leurs PDF dit « Établi dans PILIQI par [nom], [qualité dans PILIQI], le JJ/MM/AAAA ». Le FEC garde son format fixé, sans aucune mention ajoutée ; qui l'a produit s'inscrit au journal d'audit de la société (règle existante).
4. Ni la télétransmission, ni la signature d'une lettre de mission, ni le visa de révision ne s'offrent à l'expert-comptable déclaré (règle existante : « N'existent qu'avec un cabinet lié ») ; il note les CA3 qu'il dépose hors de PILIQI.
5. Règles : `cabinets.md` (« L'expert-comptable de la société », « Pour chaque personne »), `comptabilite.md` (FEC, comptes annuels).

**Sources**

- Ordonnance n° 45-2138 du 19/09/1945, version en vigueur au 10/01/2022 (dernière modification du 06/11/2020), PDF du ministère de l'Enseignement supérieur et de la Recherche converti en texte : art. 2, 3, 20, lus le 13/12/2026.

**Questions au professionnel**

- Une personne qui tient habituellement la comptabilité d'une société dans PILIQI, sans contrat de travail avec elle, et qui n'est pas inscrite, exerce-t-elle illégalement ? PILIQI doit-il demander au propriétaire de certifier que la personne déclarée est inscrite ?
- Le pied « Établi dans PILIQI par », sur les PDF des comptes annuels et de la liasse, suffit-il pour des comptes qu'aucun expert-comptable n'a présentés ?

**État.** Décision prise le 13/12/2026 (étude de complétude de la partie 13). Règles à compléter (`cabinets.md`). Maquette à compléter (E13.2). Réponse d'un professionnel : en attente.
```

### Texte de D2

```markdown
## D2 · Télétransmission d'un cabinet lié : partenaire EDI, information du client, espace professionnel

**Question.** Par qui passe la CA3 qu'un cabinet lié télétransmet depuis PILIQI, comment le client le sait-il, et que fait PILIQI des accès du client à son espace professionnel sur impots.gouv.fr ?

**Décision de Claude : la télétransmission passe par un partenaire EDI nommé (Q13.1), au titre du mandat du signataire ; le client l'apprend au lien et à chaque accord ; PILIQI ne demande ni ne garde jamais les identifiants de l'espace professionnel du client ni ceux du cabinet.**

**Pourquoi**

- Le mandat implicite du professionnel inscrit couvre, pour l'administration fiscale, « l'adhésion aux téléprocédures et le choix d'un partenaire EDI » (décret n° 2012-432, art. 151, al. 4, lu à travers `ETUDE-EQUIPE-CABINET.md`).
- Seul un partenaire EDI transmet des données fiscales par la procédure EDI ; le client choisit qui télétransmet, et le partenaire mandaté doit au moins en être informé (BOI-DJC-EXPC-20-40-20, en vigueur depuis le 12/05/2021, § 20 et 40, lu en résumé).
- Sur impots.gouv.fr, chaque cabinet a son propre espace professionnel ; le client lui ouvre un accès par délégation, total ou partiel ; un cabinet ne crée jamais un espace avec les identifiants de son client (fiches « Espaces professionnels et délégations », « Désigner des délégataires », « Cabinets comptables », lues en résumé).
- Les règles télétransmettent déjà « au titre du mandat du signataire », « rien ne partant sans signataire valable », et après l'accord du propriétaire du client avec la double authentification (`cabinets.md`, `charges-et-tva.md`).

**Ce que PILIQI fait**

1. La page de la CA3 du dossier et l'accord du client nomment le partenaire EDI : « Télétransmise par [partenaire EDI] au titre du mandat de [nom du signataire], expert-comptable inscrit. »
2. Au lien, 099 dit au client, dans « Ce que le cabinet peut faire » : « Votre cabinet peut télétransmettre vos déclarations de TVA, après votre accord pour chacune, par [partenaire EDI]. Vous les retrouvez ensuite dans votre espace professionnel sur impots.gouv.fr. »
3. Le modèle de lettre de mission du cabinet (partie 17) porte le partenaire EDI et le mandat de télétransmission ; une télétransmission refuse un dossier sans lettre de mission signée des deux côtés : « Signez d'abord la lettre de mission : la télétransmission se fait au titre du mandat qu'elle précise. »
4. Aucun champ, aucun écran ni aucune table ne reçoit un identifiant, un mot de passe ou un code d'accès à impots.gouv.fr ou à net-entreprises.fr ; l'aide le dit.
5. Le dossier porte, si le cabinet le veut, « Délégation reçue sur l'espace professionnel du client » (date, services délégués, texte court), pour mémoire, sans effet sur aucun geste.
6. Un client dont la société déclare elle-même (sans cabinet lié, ou avec un expert-comptable déclaré) note sa CA3 déposée (règle existante) ; PILIQI ne télétransmet que pour un cabinet lié.
7. Règles : `cabinets.md` (« Signataire »), `charges-et-tva.md` (« Déclaration de TVA (CA3) »).

**Sources**

- Décret n° 2012-432 du 30/03/2012, art. 151 : lu à travers `ETUDE-EQUIPE-CABINET.md` ; Légifrance refuse la lecture automatique.
- BOFiP, BOI-DJC-EXPC-20-40-20-20210512, lu en résumé le 13/12/2026.
- impots.gouv.fr, fiches citées, lues en résumé le 13/12/2026.

**Questions au professionnel**

- La lettre de mission doit-elle désigner le partenaire EDI, ou le mandat implicite suffit-il ?
- Le client doit-il signer un mandat EDI propre, en plus de la lettre de mission ?

**État.** Décision prise le 13/12/2026 (étude de complétude de la partie 13). Choix du partenaire : Q13.1. Règles à compléter (`cabinets.md`, `charges-et-tva.md`). Maquette à compléter (E13.1, partie 17). Réponse d'un professionnel : en attente.
```

### Texte de D3

```markdown
## D3 · Changement de cabinet et fin de mission

**Question.** Quand une société quitte son cabinet pour un autre, ou met fin à sa mission, que dit PILIQI à chacun, que garde chacun, et que peut retenir le cabinet impayé ?

**Décision de Claude : le cabinet quitté est prévenu que le lien a pris fin à l'initiative du client, sans jamais apprendre qui le remplace ; le nouveau cabinet coche, dans la lettre de mission, qu'il a informé le confrère précédent ; les pièces ne quittent jamais la société ; aucun écran de PILIQI ne retient un livrable ni un accès pour des honoraires impayés.**

**Pourquoi**

- Le professionnel appelé à succéder à un confrère l'en informe avant d'accepter la mission (décret n° 2012-432, art. 163, lu en résumé).
- Le droit de rétention du professionnel impayé se limite à ses propres travaux, après information du président du conseil régional ; les documents que le client lui a remis lui sont rendus (art. 168, lu en résumé ; Cass. 1re civ., 14/09/2022, n° 21-18.211, lu en résumé).
- Dans PILIQI, les pièces sont dans la société du client et le cabinet ne les lit que par le lien ; la production du cabinet est sa donnée ; un livrable remis se copie chez le client et lui reste (`cabinets.md`).
- Révéler au cabinet quitté le nom du suivant, ou au nouveau le nom du précédent, serait une lecture d'une autre société que `isolation-et-lectures.md` ne permet pas ; le devoir d'informer pèse sur le nouveau cabinet, qui l'apprend de son client.

**Ce que PILIQI fait**

1. Quand le propriétaire du client lie ou déclare un autre cabinet, la confirmation nomme le cabinet quitté (règle existante) et dit : « Votre cabinet actuel perd tout accès dès maintenant. Il garde ses propres travaux ; vous gardez vos pièces, votre comptabilité tenue dans PILIQI, les livrables qu'il vous a remis et les déclarations de TVA déposées pour vous. »
2. Le propriétaire du cabinet quitté reçoit un avis dans l'« À faire » de son cabinet et par e-mail : « Le lien avec [dénomination du client] (SIREN [SIREN]) a pris fin le JJ/MM/AAAA à l'initiative du client. » ; jamais le nom d'un autre cabinet ni le fait qu'il y en a un.
3. La lettre de mission d'un nouveau dossier (partie 17) porte la case « Ce client avait un autre expert-comptable : je l'ai informé de ma mission (décret n° 2012-432, art. 163) » ou « Ce client n'avait pas d'autre expert-comptable », l'une ou l'autre exigée avant la signature, inscrite au journal du dossier.
4. À la fin du lien, quelle qu'en soit la cause, le cabinet garde en lecture son dossier de révision et ses livrables, le client garde ses pièces, sa comptabilité tenue dans PILIQI, les livrables remis et les CA3 déposées (règle existante) ; un exercice en « Tenue par mon cabinet » non remis se reprend dans PILIQI (`comptabilite.md`).
5. Aucun geste de PILIQI ne lie un accès, une remise ou une copie au paiement des honoraires : une facture d'honoraires impayée se relance comme toute facture, dans l'établissement du cabinet.
6. Règles : `cabinets.md` (« un cabinet à la fois », « fin du lien »), `isolation-et-lectures.md` (ligne de l'avis au cabinet quitté, section 6).

**Sources**

- Décret n° 2012-432, art. 163 et 168 : lus seulement en résumé (commentaire d'un cabinet d'avocats et arrêt de la Cour de cassation du 14/09/2022, n° 21-18.211, en résumé), le 13/12/2026.

**Questions au professionnel**

- L'information du confrère précédent se prouve-t-elle par une case dans la lettre de mission, ou faut-il garder l'écrit envoyé ?
- Un cabinet impayé peut-il refuser de remettre le FEC d'un exercice qu'il a tenu en « Tenue par mon cabinet » ?

**État.** Décision prise le 13/12/2026 (étude de complétude de la partie 13). Règles à compléter (`cabinets.md`, `isolation-et-lectures.md`). Maquette à compléter (R13.3, E13.2). Réponse d'un professionnel : en attente.
```

### Texte de D4

```markdown
## D4 · Qui répond des données du lien, et le secret des membres du cabinet

**Question.** Pour les données qu'un cabinet lit chez son client et celles qu'il garde dans ses dossiers, qui est responsable du traitement, qui est sous-traitant, et comment PILIQI rappelle-t-il le secret aux membres du cabinet ?

**Décision de Claude : PILIQI est le sous-traitant de chaque société, cabinet compris. Chaque société est responsable des données qu'elle tient ; le cabinet est responsable de sa production et de sa vigilance ; pour la paie, il traite pour le compte de son client, sous les clauses de l'article 28 du RGPD que porte le modèle de lettre de mission. Chaque membre du cabinet reçoit le rappel du secret à sa première connexion (Q13.4).**

**Pourquoi**

- Le sous-traitant traite sur « instruction documentée du responsable du traitement », veille à ce que les personnes autorisées « se soient engagées à respecter la confidentialité » et, « selon le choix du responsable du traitement, supprime toutes les données […] ou les renvoie » à la fin de la prestation (RGPD, art. 28, § 3, a, b et g).
- Un sous-traitant qui détermine les finalités et les moyens d'un traitement est responsable de ce traitement (art. 28, § 10) ; deux responsables qui les déterminent ensemble sont responsables conjoints et définissent leurs obligations par un accord (art. 26, § 1).
- Le cabinet est déjà « responsable du traitement des données de ses dossiers » (`cabinets.md`) ; sa vigilance répond à sa propre obligation légale (CMF, L. 561-2, 12°, L. 561-5) ; la paie se fait pour le client, qui reste employeur.
- Le secret professionnel ne nomme pas tous les membres (ordonnance, art. 21) ; leur discrétion vient du professionnel (décret, art. 147 et 148, lus à travers `ETUDE-EQUIPE-CABINET.md`).

**Ce que PILIQI fait**

1. Les conditions de PILIQI disent que PILIQI est le sous-traitant de chaque société et de chaque cabinet (cahier/4 · S11, R23).
2. Les données d'une société cliente restent sous sa responsabilité ; le cabinet les lit par le lien pour sa mission ; ce qu'il en tire et garde dans son dossier (écritures, révision, livrables, vigilance, temps passé) est sous la sienne.
3. Le modèle de lettre de mission (partie 17) porte, pour une mission de paie, les clauses de l'article 28, § 3 : instructions du client, confidentialité, sécurité, sous-traitant ultérieur (PILIQI), aide au client, sort des données à la fin, audits.
4. À la première connexion d'un membre du cabinet, après la mise en service de la double authentification, le rappel du secret et de la discrétion s'affiche une fois ; « J'ai lu » s'inscrit au journal d'audit du cabinet (Q13.4).
5. À la fin du lien, l'accès aux données du client s'arrête aussitôt (règle existante) ; la paie que le cabinet tenait pour lui reste dans la société du client.
6. Règles : `cabinets.md` (« Dossiers du cabinet »), `connexion-et-securite.md` (première connexion), `emails-audit-fichiers.md`.

**Sources**

- Règlement (UE) 2016/679, EUR-Lex, art. 26, § 1 et 3, art. 28, § 1, 3 et 10, lus par extraits le 13/12/2026.
- Ordonnance n° 45-2138, art. 21, lu le 13/12/2026.
- Qualification du cabinet en responsable du traitement ou en sous-traitant selon la mission : commentaires lus en résumé ; le guide de l'Ordre sur le RGPD n'est pas lu.

**Questions au professionnel**

- Pour la tenue de la comptabilité d'un client, le cabinet est-il responsable du traitement ou sous-traitant du client ?
- Le rappel du secret à la première connexion d'un membre suffit-il à l'engagement de confidentialité que demande l'article 28, § 3, b ?

**État.** Décision prise le 13/12/2026 (étude de complétude de la partie 13). Rappel du secret : Q13.4. Règles à compléter (`cabinets.md`). Pages légales : PC13.1 à PC13.3. Réponse d'un professionnel : en attente.
```

### Complément de cahier/4 · EQ5 (à ajouter à l'entrée existante)

- **Ce sur quoi repose la décision, à compléter par :** « CMF, L. 561-12, lu mot pour mot le 13/12/2026 (édition du 20/11/2026) : « Sous réserve de dispositions plus contraignantes, les personnes mentionnées à l'article L. 561-2 conservent pendant cinq ans à compter de la clôture de leurs comptes ou de la cessation de leurs relations avec eux les documents et informations, quel qu'en soit le support, relatifs à leurs relations d'affaires ou clients occasionnels, ainsi qu'aux mesures de vigilance mises en œuvre. » Aucune disposition lue n'impose plus de cinq ans pour la vigilance ; les dix ans du code de commerce visent les livres et pièces comptables. »
- **Questions au professionnel, nouvelle question :** « Après cinq ans, la vigilance d'un client parti doit-elle s'effacer (RGPD, art. 5, 1, c et e), ou la responsabilité du cabinet justifie-t-elle de la garder dix ans ? »
- **État, à compléter par :** « Revue le 13/12/2026 (étude de complétude de la partie 13) : proposition de C13.2 (cinq ans après la fin de la relation, puis effacement), qui attend l'accord de l'éditeur. »

### Complément de cahier/4 · EQ8 (à ajouter à l'entrée existante)

- **Ce que PILIQI fait, nouveaux points :** « 6. La télétransmission passe par le partenaire EDI que nomme Q13.1 ; la page de la CA3 et l'accord du client le nomment (D2). 7. Une télétransmission refuse un dossier sans lettre de mission signée des deux côtés (D2). 8. PILIQI ne reçoit jamais les identifiants de l'espace professionnel du client (D2). »
- **Ce sur quoi repose la décision, à compléter par :** « BOI-DJC-EXPC-20-40-20 (en vigueur depuis le 12/05/2021), § 20 et 40, lu en résumé le 13/12/2026 : seul un partenaire EDI transmet ; le client choisit qui télétransmet. »
- **État, à compléter par :** « Complétée le 13/12/2026 (étude de complétude de la partie 13). »

### Complément de cahier/4 · EQ12 (à ajouter à l'entrée existante)

- **Ce que PILIQI fait, nouveau point :** « La vigilance du dossier d'un client lié propose de reprendre, d'un geste, l'identité légale lue au registre national des entreprises ou au répertoire Sirene, avec sa source et sa date ; le bénéficiaire effectif se saisit, PILIQI ne lisant pas son registre (M13.10). »
- **Ce sur quoi repose la décision, à compléter par :** « CMF, L. 561-5, I et IV, lu le 13/12/2026 (édition du 20/11/2026) : identification et vérification avant l'entrée en relation ; vérification pendant l'entrée en relation quand le risque de blanchiment paraît faible. »
- **État, à compléter par :** « Complétée le 13/12/2026 (étude de complétude de la partie 13). »

### Complément de cahier/4 · EQ15 (à ajouter à l'entrée existante)

- **Ce que PILIQI fait, nouveau point :** « 5. Chaque membre du cabinet lit, à sa première connexion, le rappel du secret professionnel et de la discrétion, et l'accepte une fois ; l'acceptation s'inscrit au journal d'audit du cabinet (D4, Q13.4). »
- **Ce sur quoi repose la décision, à compléter par :** « Ordonnance n° 45-2138, art. 21, lu le 13/12/2026 : le secret professionnel y est imposé aux experts-comptables, aux salariés des articles 83 ter et 83 quater, aux experts-comptables stagiaires et aux professionnels à accès partiel ; les autres membres d'un cabinet n'y sont pas nommés. »
- **État, à compléter par :** « Complétée le 13/12/2026 (étude de complétude de la partie 13). »

### Complément de cahier/4 · S11 (à ajouter à l'entrée existante)

- **Ce que PILIQI fait, nouveau point :** « Un cabinet qui quitte PILIQI reçoit, dans son export, ses dossiers, leurs équipes, leur production et leur vigilance ; ses liens prennent fin, chaque client prévenu, et chaque client garde ses pièces, sa comptabilité, les livrables remis et les CA3 déposées (D3). »
- **Questions au professionnel, nouvelle question :** « La vigilance d'un dossier se rend-elle au cabinet qui part, ou s'efface-t-elle chez PILIQI au terme de L. 561-12 ? »
- **État, à compléter par :** « Complétée le 13/12/2026 (étude de complétude de la partie 13). »

### Complément de cahier/4 · R39 (à ajouter à l'entrée existante)

- **Ce sur quoi repose la décision, à compléter par :** « Ordonnance n° 45-2138, lue le 13/12/2026 dans sa version en vigueur au 10/01/2022 : art. 3, I (titre réservé aux inscrits) ; art. 7, I (sociétés d'expertise comptable inscrites, plus des deux tiers des droits de vote détenus par des experts-comptables) ; art. 7 ter, I (les associations de gestion et de comptabilité ne sont pas membres de l'Ordre). Un cabinet vérifié à l'Ordre est donc une personne inscrite ou une société inscrite ; une association de gestion et de comptabilité, inscrite à part, ne se vérifie pas comme un cabinet. »
- **Questions au professionnel, nouvelle question :** « Une association de gestion et de comptabilité, dont le code d'activité est 69.20Y ou 69.20Z, peut-elle s'inscrire comme cabinet dans PILIQI, et par quelle vérification ? »
- **État, à compléter par :** « Complétée le 13/12/2026 (étude de complétude de la partie 13). »

### Lignes du tableau récapitulatif

```markdown
| D1 | Expert-comptable déclaré sans qualité vérifiée | Jamais présenté comme inscrit ; « Qualité non vérifiée par PILIQI » ; ni signature, ni attestation, ni visa ; pied « Établi dans PILIQI par » sur les PDF des comptes annuels et de la liasse, jamais dans le FEC | `cabinets.md`, `comptabilite.md` | Décision prise le 13/12/2026 ; réponse en attente |
| D2 | Télétransmission d'un cabinet lié | Partenaire EDI nommé ; client informé au lien et à l'accord ; lettre de mission signée exigée ; aucun identifiant des impôts reçu | `cabinets.md`, `charges-et-tva.md` | Décision prise le 13/12/2026 ; Q13.1 ; réponse en attente |
| D3 | Changement de cabinet et fin de mission | Avis au cabinet quitté sans le suivant ; case de l'information du confrère ; pièces jamais hors de la société ; rien retenu pour un impayé | `cabinets.md`, `isolation-et-lectures.md` | Décision prise le 13/12/2026 ; réponse en attente |
| D4 | Rôles RGPD du lien, secret des membres | PILIQI sous-traitant de chaque société ; cabinet responsable de sa production et de sa vigilance, sous-traitant pour la paie ; rappel du secret à la première connexion | `cabinets.md`, `connexion-et-securite.md` | Décision prise le 13/12/2026 ; Q13.4 ; réponse en attente |
```

## 5. Questions pour l'éditeur

Quatre choix de produit restent ; l'option a est mon choix par défaut, et s'applique sans réponse (décision de l'éditeur du 13/12/2026). La place du cabinet lié et de l'expert-comptable déclaré, et leur double authentification, ne sont plus des questions : les règles les tranchent depuis le commit a7bf4431.

### Q13.1 · Par quel partenaire EDI le cabinet lié télétransmet-il ?

**Écran changé.** Page de la CA3 du dossier (partie 17), accord du client (partie 10), 099 (« Ce que le cabinet peut faire »), modèle de lettre de mission (partie 17).

**Le contexte.**

- Les règles télétransmettent la CA3 et la DSN depuis le dossier, au titre du mandat du signataire, après l'accord du client (`cabinets.md`, `charges-et-tva.md`) ; aucune ne dit par où.
- Seul un partenaire EDI agréé transmet par la procédure EDI (BOI-DJC-EXPC-20-40-20, § 20, lu en résumé) [S5] ; le mandat implicite couvre le choix d'un partenaire EDI (décret, art. 151, al. 4) [S2].
- Les autres fournisseurs externes de PILIQI (INSEE, INPI, La Poste, annuaire de l'Ordre, SUPER PDP, antivirus) sont derrière une interface, avec une implémentation factice pour les tests (`inscription-et-verification.md`).

**Les options.**

- **a. Recommandée : un partenaire EDI agréé, fournisseur externe choisi par l'éditeur, derrière une interface comme les autres, nommé sur la page de la CA3, dans l'accord du client, sur 099 et dans le modèle de lettre de mission.**
  - Conséquences :
    - le cabinet n'a rien à brancher ; l'accusé de la DGFiP revient par l'interface, comme la règle le prévoit déjà ;
    - un contrat entre l'éditeur et le partenaire, un coût par déclaration à inclure dans l'abonnement (étape 12) ;
    - les tests passent par l'implémentation factice ; l'agrément et les formats (EDI-TVA, puis EDI-TDFC si la liasse se transmet un jour) sont ceux du partenaire.
- **b. PILIQI devient lui-même partenaire EDI.**
  - Conséquences : une procédure d'agrément auprès de la DGFiP, des tests de conformité, une astreinte ; aucune télétransmission avant l'agrément ; plus de maîtrise ensuite.
- **c. PILIQI produit le fichier de la CA3, et le cabinet le transmet par son propre partenaire ou dans son espace professionnel.**
  - Conséquences : rien à contracter ; l'accusé ne revient plus de lui-même : le cabinet le note, comme une CA3 notée ; la règle « l'accusé de la DGFiP revient dans les deux espaces » change ; le geste « télétransmettre » disparaît.

### Q13.2 · Un seul accueil pour l'équipe du cabinet ?

**Écran changé.** 110 « Bonjour Claire » (`cabHome`) et 209 « Cabinet Exemple » (`pgDashCab`) ; points discutés D16 et D24.

**Le contexte.**

- Les règles prévoient « un tableau de bord qui réunit ses clients liés dans la limite de ce que chacun autorise » (`cabinets.md`), et y envoient les entrées de l'« À faire » de la comptabilité d'un client tenue par le cabinet (`tableau-de-bord.md`) ; elles ne parlent que d'un tableau de bord.
- La maquette en a deux, ouverts aux mêmes cinq comptes : 209 (étapes, démonstration, vérification, « Vos clients » avec factures à encaisser et charges) et 110 (« Bonjour Claire », tuiles À traiter, Pièces à comptabiliser, Opérations bancaires, Échéances, priorités, échéances, activité récente de l'équipe).
- Les deux sont à moderniser (décision de l'éditeur du 10/12/2026).

**Les options.**

- **a. Recommandée : un seul accueil, « Accueil », dont les blocs suivent le rôle de chacun : étapes et vérification pour le propriétaire tant qu'elles restent ; « À faire » (dossiers sans signataire, invitations qui expirent, demandes reçues, entrées de la comptabilité) ; « Mes dossiers » avec les tuiles de 110, bornées aux dossiers du membre ; « Vos clients » avec les colonnes de 209, selon les rôles qui lisent les pièces.**
  - Conséquences :
    - une seule page à dessiner, à tester et à tenir rapide ; les tuiles de 110 et les colonnes de 209 lisent les mêmes tables (section 3, « Vitesse ») ;
    - chaque bloc se cache pour qui n'a pas le rôle ; l'assistant et la consultation n'ont que « Mes dossiers » ;
    - 110 et 209 se fondent dans R13.1 ; R13.2 décrit ce que 110 y apporte.
- **b. Deux pages : « Accueil » (110) pour chaque membre, ses dossiers et ses priorités ; « Tableau de bord du cabinet » (209) pour le propriétaire seul, ses étapes et tous ses clients.**
  - Conséquences : deux pages à dessiner ; le membre n'a plus les factures à encaisser de ses clients ; le propriétaire passe de l'une à l'autre.
- **c. Garder les deux pages, ouvertes à tous, chacune modernisée.**
  - Conséquences : deux pages qui lisent les mêmes chiffres ; deux fois les tests de lecture ; le doute, pour l'équipe, sur la page qui fait foi.

### Q13.3 · Dans quel établissement du cabinet se facture un dossier ?

**Écran changé.** 213 (colonne et filtre « Établissement »), fiche du dossier (partie 16), lettre de mission et honoraires (partie 17).

**Le contexte.**

- Un cabinet a au moins un établissement, son siège, et ses bureaux s'il en a plusieurs ; il y facture ses honoraires ; la fiche client de son établissement se crée depuis la lettre de mission du dossier (`cabinets.md`).
- Aucune règle ne dit quel établissement facture un dossier ; `dossiers_cabinet` n'a pas de colonne pour lui ; `honoraires_dossier` dit encore qu'un cabinet n'a pas d'établissement (C13.3).

**Les options.**

- **a. Recommandée : chaque dossier porte un établissement de facturation, choisi par le propriétaire à la création du dossier, proposé d'office quand le cabinet n'en a qu'un, modifiable par lui ; la fiche client et chaque facture d'honoraires se font dans cet établissement.**
  - Conséquences :
    - 213 se filtre par établissement ; un cabinet à plusieurs bureaux voit les dossiers de chacun ;
    - un changement d'établissement vaut pour les factures suivantes, jamais pour une facture émise ; la fiche client se crée dans le nouvel établissement à la première facture ;
    - la colonne `etablissement_facturation_id` (M13.39) ; aucun membre ne voit, à ce seul titre, la caisse de l'établissement.
- **b. L'établissement se choisit à chaque facture d'honoraires.**
  - Conséquences : rien à ajouter au dossier ; aucun filtre par bureau ; une fiche client par établissement qui a facturé.
- **c. Les dossiers se facturent toujours au siège.**
  - Conséquences : le plus simple ; un cabinet qui facture depuis ses bureaux ne peut plus.

### Q13.4 · Faut-il rappeler le secret professionnel à chaque membre du cabinet ?

**Écran changé.** Première connexion d'un membre du cabinet, après la mise en service de la double authentification (partie 2) ; N13.1 (fiche d'un membre).

**Le contexte.**

- Le secret professionnel de l'ordonnance ne nomme pas tous les membres d'un cabinet (art. 21) [S1] ; leur discrétion vient du professionnel (décret, art. 147 et 148) [S2] ; un sous-traitant veille à ce que les personnes autorisées se soient engagées à la confidentialité (RGPD, art. 28, § 3, b) [S3].
- PILIQI ne demande aujourd'hui rien de tel ; la mise en service de la double authentification passe déjà avant toute autre page à la première connexion d'un compte d'un cabinet (`connexion-et-securite.md`).

**Les options.**

- **a. Recommandée : un rappel court, montré une fois à la première connexion d'un membre, après la double authentification : ce qu'il voit, ce qu'il ne doit jamais transmettre, que chaque lecture est tracée ; bouton « J'ai lu », inscrit au journal d'audit du cabinet ; la fiche du membre dit la date.**
  - Conséquences :
    - le cabinet peut montrer que chacun a été prévenu ;
    - un écran de plus à dessiner, un test en navigateur ;
    - le texte se change par l'éditeur ; un changement le remontre à chacun.
- **b. Un engagement de confidentialité à cocher, sans lequel le compte ne s'ouvre pas.**
  - Conséquences : plus fort ; un membre qui refuse reste bloqué, le propriétaire doit le retirer ; le texte engage le cabinet et doit être relu par un juriste.
- **c. Rien dans PILIQI : le cabinet fait signer ses membres hors de PILIQI.**
  - Conséquences : aucun écran ; aucune trace dans PILIQI.

## 6. Écrans à redessiner, écrans de la société à compléter, écrans nouveaux et défauts

Les écrans de l'espace du cabinet se modernisent (décision de l'éditeur du 10/12/2026) : chacun garde toutes ses fonctionnalités, reçoit ce qui lui manque, et prend le style des écrans nouveaux de la maquette, celui que `app-cabr.js` et `app-cabr2.js` ont déjà commencé (`fiPage`, en-tête et fil d'Ariane ; sections `fiSec` avec leur icône ; boutons `fiBtn` ; fenêtres `fiModal` et `fiConfirm` ; tableaux `pg-t` qui deviennent des cartes sur un téléphone ; puces d'état ; aucun bandeau « Écran proposé »). 099 et 103, écrans de l'espace de la société, se gardent tels quels et se complètent seulement, dans leur propre style.

Accès commun :

- L'espace du cabinet s'ouvre au propriétaire et aux membres du cabinet. Un membre ne voit que les dossiers où il a un rôle, et dans chacun ce que ses rôles ouvrent ; un dossier hors de son équipe répond « Page introuvable. » (`ecrans.md`). Le propriétaire voit tous les dossiers en lecture, hors les données personnelles des salariés.
- Un cabinet qui n'est pas validé, contrôlé 69.20Y ou 69.20Z, vérifié à l'Ordre et actif ne montre que ses dossiers non liés, et au propriétaire la fin de ses liens et le retrait de ses invitations et demandes ouvertes ; suspendu, résilié ou révoqué, il suit la lecture seule d'une société (`cabinets.md`, `societe-et-etablissements.md`).
- Aucun écran ne désigne une ligne par son `id`, seulement par son uuid ; le mot « établissement » est le seul employé ; la version des règles fiscales reste en bas du menu (`ecrans.md`).
- Aucun écran du cabinet ne montre un chiffre clé ni un graphique d'un client (`cabinets.md`, `tableau-de-bord.md`).

### Écrans de l'espace du cabinet, redessinés (6 entrées pour 7 écrans : images 110, 209, 210, 212, 213, 215 et 219 vues)

Chaque entrée dit l'écran tel qu'il est, ce qu'il garde, ce qui lui manque, ce qui y est faux (renvoi aux défauts) et son nouveau style.

**R13.1 · 209 « Cabinet Exemple », tableau de bord du cabinet (avec 110 selon Q13.2 a)**

- **Route et partie.** `{"v":"c","t":"dash"}` ; comptes claire, paul, ines, sarah, marc ; partie 13 ; point discuté D24 ; image 209 vue ; code `pgDashCab`, `etapesCab`, `maDemonstrationCab`, `ligneClientDuTableau`, `facturesAEncaisser` (app-cabr.js).
- **Tel qu'il est.**
  - En-tête « Bonjour » avec « Déconnexion » ; « Vos étapes » pour le propriétaire (code du courrier, « Faire contrôler votre code d'activité 69.20Z », Ordre, « Créer vos collaborateurs », « Inviter vos clients », « Ouvrir ma démonstration »), chacune « Faite » ou « À faire ».
  - Carte « Ma démonstration ».
  - « Vérification du cabinet » : « Votre cabinet est validé, contrôlé 69.20Z et vérifié à l'Ordre : il peut inviter et lier ses clients. », SIREN.
  - « Vos clients » : Client, SIREN, Statut (« Validée », écrit dans le code), Fin d'exercice, « Magasins » sur l'image (« Établissements » dans le code ; 0 pour Atelier Morel et Hôtel des Tilleuls), Factures à encaisser (« 3 · 1 240,00 €, dont 410,00 € en retard »), Charges (« 2 charges à valider », « Crédit de TVA de départ à vérifier »), Lié depuis ; « Aucun client lié ne vous est ouvert pour le moment. ».
- **Ce qu'il garde.** Les étapes du propriétaire, la vérification, la liste des clients liés et ses colonnes « Factures à encaisser », « Charges », « Fin d'exercice » et « Lié depuis », le lien vers les charges à valider et le crédit de TVA à vérifier.
- **Ce qui lui manque.**
  - Les étapes de la règle : « Déclarer la qualité de vos membres » et « Composer l'équipe de chaque dossier » (`cabinets.md`) ; l'étape des experts-comptables qui reste tant qu'aucune qualité d'inscrit ou de salarié autorisé n'est vérifiée (F13.2).
  - Les états du cabinet avant et après la vérification (M13.19), chacun avec son texte et ce qu'il permet ; pour un cabinet suspendu, révoqué ou radié, le bandeau qui le dit.
  - Un bloc « À faire » : dossiers sans signataire (« Le dossier [dénomination] n'a pas de signataire : ni validation, ni CA3, ni clôture. »), demandes de lien reçues, invitations qui expirent dans deux jours, invitations non activées, qualités en attente ou radiées, avis des quinze membres non inscrits, entrées de l'« À faire » de la comptabilité des clients que le cabinet tient (`tableau-de-bord.md`), dossiers dont la vigilance est à revoir pour le propriétaire et le responsable du dispositif.
  - Dans « Vos clients » : l'état de la société (active, suspendue, résiliée, close), à la place de « Validée » écrit en dur, par une ligne d'isolation nouvelle (section 6, « Lignes d'isolation ») ; le rôle du membre sur chaque ligne ; le nombre d'établissements ouverts au lien, jamais 0 (F13.3) ; un filtre par établissement de facturation (Q13.3) ; la pagination.
  - Avec Q13.2 a, les tuiles de 110, bornées aux dossiers du membre (R13.2).
- **Ce qui y est faux.** F13.1 (démonstration), F13.2 (étapes), F13.3 (« 0 » et « Validée »), F13.4 (factures lues dans tous les documents) ; F3.4 de l'étude de la partie 3 (« Magasins »), repris.
- **Nouveau style.** Page « Accueil » : en-tête sans « Bonjour » ni « Déconnexion » (le menu du compte les porte) ; un rang de tuiles (« À faire », « Pièces à traiter », « Opérations à affecter », « Échéances des 20 jours ») ; section « Vos étapes » repliée une fois faites ; section « À faire » en liste à puces d'état ; section « Vos clients » en tableau `pg-t`, cartes sur un téléphone.
- **Qui le voit.** Propriétaire : tout ; membre : ses dossiers, et dans « Vos clients » les colonnes que son rôle lit (factures à encaisser pour les rôles qui lisent les pièces, charges pour ceux qui lisent les charges) ; jamais un dossier hors de son équipe.

**R13.2 · 110 « Bonjour Claire », accueil de l'équipe (fondu dans R13.1 selon Q13.2 a)**

- **Route et partie.** `{"v":"home"}` ; comptes claire, paul, ines, sarah, marc ; partie 13 ; point discuté D16 ; image 110 vue ; code `cabHome` (app-cab.js, l. 99).
- **Tel qu'il est.**
  - Bandeau « Proposé » ; « Bonjour Claire » ; tuiles « À traiter » 30, « Pièces à comptabiliser » 50, « Opérations bancaires » 67, « Échéances sous 20 jours » 24 · 81 858 € ;
  - « Priorités » : par client, dont « Crédit de TVA de départ à vérifier (600,00 € saisis par J. Masson) » ;
  - « Échéances » : par client et par déclaration, dont « Reversement aux déposants » ;
  - « Activité récente de l'équipe ».
- **Ce qu'il garde.** Les tuiles, les priorités et les échéances, chacune menant à son dossier.
- **Ce qui lui manque.**
  - Chaque nombre borné aux dossiers du membre et à ce que son rôle lit (M13.15) : l'assistant et la consultation ne voient ni les charges à valider ni les opérations bancaires ; le gestionnaire de paie voit ses échéances de paie, pas les pièces.
  - Le rôle du membre à côté de chaque dossier ; pour le signataire, « Mes signatures » : lettres de mission à signer, clôtures définitives à faire, vigilances à revoir (M13.11).
  - Les entrées de l'« À faire » de la comptabilité de chaque client tenu par le cabinet (`tableau-de-bord.md`).
  - Les tables qui portent chaque tuile (section 3, « Vitesse »).
- **Ce qui y est faux.** F13.5 (montant et auteur du crédit de TVA), F13.6 (activité de toute l'équipe ; reversement aux déposants, déjà F12.13 de l'étude de la partie 12).
- **Nouveau style.** Celui de R13.1, dont il devient les tuiles et le bloc « Mes dossiers » (Q13.2 a) ; avec Q13.2 b, une page « Accueil » au même style, le tableau de bord étant au propriétaire seul.
- **Qui le voit.** Chaque membre, pour ses dossiers ; le propriétaire, pour tous.

**R13.3 · 213 « Clients », liste des dossiers**

- **Route et partie.** `{"v":"c","t":"clients"}` ; comptes claire, paul, ines, sarah, marc ; partie 13 ; image 213 vue ; code de la liste (app-cabcli.js, `FILTRES_CCL`, l. 234), `actionsClient`, `pgFicheClient`, `A.cabfinlien` (app-cabr2.js).
- **Tel qu'il est.**
  - Filtres « Tous », « Reliés », « En attente de liaison », « Non reliés » ; boutons « Nouveau client » (`can('invite', 1)`) et « Inviter par SIREN » (propriétaire).
  - Colonnes : client, « Espace client », « Novembre » (part des pièces traitées), TVA, « Prochaine échéance », « Équipe » (avatars et « 118,5 h sur 142 h ») ; un bloc des invitations et demandes ; « Mettre fin au lien » pour le propriétaire.
  - Fiche d'un client (`pgFicheClient`) : actions « Graphiques », « Confier », « Mettre fin au lien ».
- **Ce qu'il garde.** La liste de tous les dossiers, liés ou non, la part traitée du mois, la TVA, la prochaine échéance, l'équipe, les invitations et demandes, la fin du lien par le propriétaire.
- **Ce qui lui manque.**
  - L'état de chaque dossier : « Non lié », « Invitation envoyée », « Lié », « Lien terminé » ; le filtre « Lien terminé » (M13.20) ; « Lié » à la place de « Relié ».
  - Pour une invitation : le choix des établissements du répertoire Sirene et de leurs activités à l'envoi, l'adresse et le SIREN, l'expiration, les états « Refusée », « Expirée », « Retirée », « Close » (rendue caduque, sans raison) et « Non activée » (sans raison) (M13.21) ; les messages des limites (M13.22).
  - Pour une demande de lien reçue : dénomination, SIREN, ville du siège, « Accepter » et « Refuser » (propriétaire), avec la double authentification.
  - « Nouveau dossier » (propriétaire seul) : SIREN, dénomination saisie, établissement de facturation (Q13.3), sans aucune lecture des sociétés inscrites ; « Inviter sur PILIQI » depuis la fiche du dossier.
  - « Mettre fin au lien » : la confirmation qui dit ce que chacun garde (M13.28, D3), la double authentification.
  - Pour chaque ligne : le rôle du membre ; l'état de la société cliente (ligne d'isolation nouvelle) ; le filtre par établissement de facturation ; 50 lignes par page.
- **Ce qui y est faux.** F13.11 (« Nouveau client » d'un membre), F13.12 (« Inviter par SIREN » hors d'un dossier), F13.13 (heures vues de toute l'équipe), F13.20 (`A.cabetab`), F13.21 (« Graphiques »).
- **Nouveau style.** Page « Dossiers » : puces de filtre par état et sélecteur d'établissement ; tableau `pg-t` (Dossier, SIREN, État, Mon rôle, Pièces du mois, Prochaine échéance, Équipe) ; section « Invitations et demandes » à part, avec puces d'état et dates d'expiration ; fenêtres « Nouveau dossier », « Inviter sur PILIQI » et « Mettre fin au lien » en `fiModal` et `fiConfirm`.
- **Qui le voit.** Propriétaire : tous les dossiers, les invitations et les demandes, et seuls leurs gestes ; membre : ses dossiers, sans invitation ni demande ; la colonne du temps passé, seulement au signataire et au chef de mission pour leur dossier, et au propriétaire.

**R13.4 · 210 « Collaborateurs » et 219 « Équipe et droits », fondus en « Membres et équipes »**

- **Route et partie.** 210 : `{"v":"c","t":"collab"}`, compte claire ; 219 : `{"v":"team"}`, comptes claire, paul, ines, sarah, marc ; partie 13 ; images 210 et 219 vues ; code `pgCollaborateurs`, `pgCollaborateur`, `A.colconf` (app-cabr2.js), `ROLE`, `RK`, `cabTeam` (app-cab.js) ; fusion prévue par `ETUDE-EQUIPE-CABINET.md`, § 5.1, dont aucune image n'est encore dessinée.
- **Tel qu'il est.**
  - 210 : tableau Nom, Identifiant, Statut, « Clients confiés », « À surveiller » ; L. Garnier « Mot de passe : l'identifiant » ; fiche d'un collaborateur (« Encore l'identifiant : la personne ne peut pas se connecter avant de choisir le sien ») ; gestes « Retirer du cabinet », « Clients confiés ».
  - 219 : une matrice de droits par personne (« Production comptable », « Télétransmission (EDI) », « Signature des missions », « Paie et DSN », « Juridique », « Inviter un client », validation), modifiable, « Inviter un client : Autorisé » pour Paul R. ; rôles « Expert-comptable signataire », « Chef de mission », « Comptable au quotidien », « Gestionnaire de paie », « Juriste », « Accès au dossier ».
- **Ce qu'il garde.** La liste des membres, leur identifiant et leur statut, la création, la suspension, la réactivation, le retrait et la réintégration, l'accès redonné, la vue de qui fait quoi dans chaque dossier.
- **Ce qui lui manque.**
  - La qualité de chaque membre et du propriétaire, son état de vérification, son n° d'inscription et son conseil régional (M13.23) ; « Déclarer la qualité » (propriétaire, double authentification), qui ouvre N13.1.
  - Les rôles de chaque membre par dossier (signataire, chef de mission, collaborateur comptable, assistant, consultation ; gestionnaire de paie, juriste), en lecture, chaque ligne menant à N13.2 (M13.24).
  - Le responsable du dispositif anti-blanchiment : son nom, ou « Le propriétaire, tant que personne n'est désigné » ; « Désigner » et « Remplacer » (propriétaire), parmi les membres actifs (M13.26).
  - L'avis : « Vos membres non inscrits qui ont un rôle comptable dépassent quinze fois vos membres inscrits et vérifiés. » (`cabinets.md`, cahier/4 · EQ4).
  - « Retirer du cabinet » qui ouvre N13.3 (M13.14) ; « Redonner l'accès » en présence du membre, sur l'écran du propriétaire (`connexion-et-securite.md`).
  - L'état de la double authentification de chaque membre (« À mettre en service », « En service »), sans jamais la désactiver.
- **Ce qui y est faux.** F13.7 (« Mot de passe : l'identifiant »), F13.8 (« Clients confiés »), F13.9 (matrice de droits), F13.10 (rôles).
- **Nouveau style.** Page « Membres et équipes » à deux onglets : « Membres » (tableau Nom, Qualité et son état, Rôles, Double authentification, Statut ; « Nouveau membre » pour le propriétaire) et « Équipes des dossiers » (tableau Dossier, Signataire, Chef de mission, Autres rôles, avec la bannière « Sans signataire ») ; section « Responsable du dispositif anti-blanchiment » sous les membres.
- **Qui le voit.** Le propriétaire, avec tous les gestes ; un membre, en lecture, les membres du cabinet (nom et rôles dans ses propres dossiers seulement) et les équipes de ses dossiers ; jamais une qualité déclarée et non vérifiée hors du cabinet.

**R13.5 · 212 « Identité du cabinet »**

- **Route et partie.** `{"v":"c","t":"id"}` ; compte claire ; partie 13 ; image 212 vue ; code `pgIdentiteCab` (app-cabr.js).
- **Tel qu'il est.** Déjà au style des écrans nouveaux (`fiPage`, `fiSec`) : « Identité légale » (SIREN et type d'activité en lecture seule ; raison sociale, forme juridique, libellé exact de la forme, capital social, capital variable, immatriculation, n° de TVA, modifiables par le propriétaire) ; « Siège social » (adresse, complément, code postal, ville) ; « Enregistrer », chaque changement inscrit au journal d'audit avec avant et après ; en lecture seule pour un membre.
- **Ce qu'il garde.** Tout : l'identité légale du cabinet, comme celle de toute société, sa forme, son siège, son journal des changements.
- **Ce qui lui manque.**
  - Le n° d'inscription du cabinet au tableau de l'Ordre et son conseil régional, que porte chaque document signé (`cabinets.md`) ; l'état et la voie de la vérification (« Vérifiée le JJ/MM/AAAA par l'éditeur, sur l'annuaire de l'Ordre »), avec un lien vers 211 « Vérification du cabinet » (partie 2) (M13.29).
  - Le code d'activité lu au répertoire Sirene, 69.20Y ou 69.20Z avec sa nomenclature, et son contrôle (`inscription-et-verification.md`).
  - Les établissements du cabinet, en lecture, avec un lien vers l'espace d'administration où ils se gèrent.
- **Ce qui y est faux.** Rien d'autre que ce qui manque.
- **Nouveau style.** Celui qu'il a déjà ; trois sections s'ajoutent sous « Siège social » : « Inscription à l'Ordre » (n°, conseil régional, état, voie, date), « Code d'activité », « Établissements ».
- **Qui le voit.** Le propriétaire, qui seul modifie et déclare l'inscription à l'Ordre ; les membres en lecture (`inscription-et-verification.md` : « Vérification du cabinet » en lecture à tout membre).

**R13.6 · 215 « Journal d'audit » du cabinet**

- **Route et partie.** `{"v":"c","t":"audit"}` ; compte claire ; partie 13 ; point discuté D27 ; image 215 vue ; code `auditDeDepartCab`, `pgAuditCab`, `pgAuditCabView` (app-cabr2.js).
- **Tel qu'il est.** Une liste : date, catégorie « Accès », action, auteur, cible ; événements « Inscription à l'Ordre vérifiée · Le système », « Code d'activité contrôlé · L'éditeur », « Collaborateur du cabinet créé », « Clients confiés à un collaborateur modifiés », « Invitation d'un client envoyée », « Rattachement à un cabinet demandé » et « refusé », « Compte retiré de la société ».
- **Ce qu'il garde.** Chaque événement d'accès, de vérification, d'invitation et de lien, avec son auteur et sa cible.
- **Ce qui lui manque.**
  - Les événements de la règle : chaque geste sur une qualité ou un rôle, avec avant et après (`cabinets.md`) ; la désignation du responsable du dispositif ; les fins de lien, des deux côtés ; la copie du travail de l'expert-comptable déclaré au rattachement ; les rappels du secret acceptés (Q13.4) (M13.30).
  - Des filtres par période (obligatoire, bornée), par membre, par dossier, par catégorie ; la lecture par pages.
  - Le modèle du journal de la société (102, partie 1), comme le dit D27.
- **Ce qui y est faux.** F13.14 (auteurs des vérifications), F13.15 (événements de l'ancien modèle).
- **Nouveau style.** Celui du journal d'audit de la société (102), au style des écrans nouveaux : filtres en tête, tableau Date, Qui, Quoi, Sur quoi, Avant, Après ; « Télécharger » la période en CSV pour le propriétaire.
- **Qui le voit.** Le propriétaire seul (`cabinets.md`) ; l'historique d'un dossier reste lisible par son équipe, dans le dossier (partie 16).

### Écrans de l'espace de la société, gardés et complétés (2 entrées : images 099 et 103 vues)

**E13.1 · 099 « Liaison et partage »**

- **Route et partie.** `{"v":"mc","t":"liaison"}` ; comptes jmorel, srenaud, drak, nlebrun, shaddad, lfontaine, jmasson, cferrand ; partie 13 ; image 099 vue ; code `mcLiaison` (app-soc.js, l. 434) ; « (c) maquette unique, gardé tel quel ».
- **Ce qu'il est.** Les bascules des cinq partages du dossier (banque en lecture seule, justificatifs déposés, factures électroniques, paie, juridique) ; « Ce que le cabinet peut faire » ; l'équipe du cabinet (« expert-comptable : Claire D. · chef de mission : Paul R. ») ; l'historique des changements.
- **Verdict.** Incomplet ; se garde tel quel et se complète.
- **Ce qui manque.**
  - L'équipe du dossier lue par le lien : nom et rôle de chaque membre, avec la qualité vérifiée, le n° d'inscription et le conseil régional du signataire ; « Votre dossier n'a pas encore de signataire : votre cabinet ne peut ni valider, ni déclarer, ni clôturer. » quand il n'en a pas (F13.16).
  - Dans « Ce que le cabinet peut faire » : la comptabilité de la société, quand le lien ouvre ce que demande la tenue (« Votre cabinet peut tenir votre comptabilité dans PILIQI, et produire votre FEC. ») ; la télétransmission par le partenaire EDI, après l'accord du propriétaire (D2) ; ce qu'il ne fait jamais (vendre, ouvrir un établissement, voir le livre de police, les fiches et les devis).
  - Le même écran pour l'expert-comptable déclaré, dont les partages sont réglés de la même façon depuis le 12/12/2026 (`cabinets.md`) : « Votre expert-comptable déclaré » à la place de « Votre cabinet », sans équipe ni télétransmission.
  - Chaque bascule et chaque enregistrement redemandent le code de la double authentification (`connexion-et-securite.md`, gérer le lien).
- **Ce qui y est faux.** F13.16 ; « Factures électroniques : reçues et émises » (F9.4 de l'étude de la partie 9, repris).
- **Qui le voit.** Le propriétaire, avec ses gestes ; l'administrateur de tous les établissements, en lecture (`comptes-et-equipe.md`).

**E13.2 · 103 « Cabinet comptable »**

- **Route et partie.** `{"v":"s","t":"cab"}` ; comptes nlebrun, shaddad, jmasson, cferrand ; partie 13 ; point discuté D15 ; image 103 vue ; code `pgSocCabinet`, `A.cabfin`, `A.cabinv` (app-real4.js) ; « (c) maquette unique, gardé tel quel ».
- **Ce qu'il est.**
  - « Votre cabinet : Cabinet Exemple » : SIREN, ville, n° d'inscription à l'Ordre, « Lié depuis », « Ont accès à votre société : » (tout le cabinet), le formulaire des huit cases et des établissements ouverts (« Magasins » sur l'image, « Établissements » dans le code), « Enregistrer », « Mettre fin au lien ».
  - « Demandes en cours » (« expire le JJ/MM/AAAA », « Retirer ») ; « Déclarer votre expert-comptable » ou « Déclarer un autre expert-comptable » ; « Désigner votre cabinet » (recherche par SIREN ou par nom, vingt au plus, « Demander le lien ») ; « L'inviter à créer son espace ».
- **Verdict.** Incomplet ; se garde tel quel et se complète.
- **Ce qui manque.**
  - L'état de vérification du cabinet lié à côté de son n° d'inscription (`isolation-et-lectures.md`).
  - « Ont accès à votre société » : l'équipe du dossier seule, nom et rôle, avec la qualité vérifiée du signataire (F13.17).
  - Pour une déclaration : la liste des personnes déclarées, chacune avec « Qualité non vérifiée par PILIQI » (D1), l'état de son compte (« Lien envoyé le JJ/MM, expire le JJ/MM », « Lien expiré », « Actif », « Suspendu », « Retiré ») et ses gestes, au propriétaire seul : « Ajouter une personne », « Suspendre », « Réactiver », « Retirer », « Réintégrer », « Corriger l'adresse » (avant le choix du mot de passe), « Envoyer un nouveau lien » ; le rappel que la double authentification leur est proposée et sera exigée pour clôturer un exercice et produire le FEC (M13.18, M13.27).
  - Sous les cases : ce que demande la tenue de la comptabilité par l'expert-comptable (tous les établissements, présents et futurs, les cases des factures, des paiements, des avoirs, des clôtures, des factures d'achat, des avoirs fournisseur et des charges, la banque en lecture seule), avec ce qui manque à cocher (`comptabilite.md`).
  - « Mettre fin au lien », « Déclarer un autre expert-comptable » et « Demander le lien » à un autre cabinet : la confirmation qui dit ce que chacun garde (D3, M13.28) et le code de la double authentification (F13.19).
- **Ce qui y est faux.** F13.17, F13.19 ; F3.4 de l'étude de la partie 3 (« Magasins » sur l'image), repris.
- **Qui le voit.** Le propriétaire seul pour les gestes (`cabinets.md`) ; l'administrateur de tous les établissements, en lecture, le cabinet lié et ses cases.

### Écrans nouveaux (4)

Chacun au style des écrans nouveaux ; images à faire accepter par l'éditeur avant tout code (protocole, point 8).

**N13.1 · « Fiche d'un membre » (espace du cabinet, depuis « Membres et équipes »)**

- **Pourquoi un écran nouveau.** `pgCollaborateur` montre un compte et ses « Clients confiés » ; la qualité, sa vérification, les rôles par dossier, le responsable du dispositif et le rappel du secret n'ont aucune place (M13.23, M13.26, Q13.4). `ETUDE-EQUIPE-CABINET.md`, § 5.1, le prévoit.
- **Ce qu'il montre.**
  - En-tête : nom, identifiant, adresse e-mail, statut (actif, suspendu, retiré), double authentification (« En service », « À mettre en service ») ; « Rappel du secret lu le JJ/MM/AAAA » (Q13.4 a).
  - « Qualité » : qualité déclarée (expert-comptable inscrit, avec sa forme d'exercice ; salarié autorisé d'une association de gestion et de comptabilité ; professionnel à accès partiel ; stagiaire ; aucune), n° d'inscription, conseil régional, attestation jointe, état (« Déclarée », « En attente de l'éditeur », « Vérifiée le JJ/MM/AAAA, sur l'annuaire de l'Ordre », « Refusée », « Radiée ou suspendue le JJ/MM/AAAA »), historique ; « Déclarer » ou « Changer », au propriétaire seul, avec la double authentification.
  - « Rôles dans les dossiers » : chaque dossier, son rôle, paie et juriste s'il les a ; lien vers N13.2 ; « Responsable du dispositif anti-blanchiment » s'il l'est.
  - « Dans les établissements du cabinet » : les autorisations d'établissement que le propriétaire lui coche, jamais précochées (`cabinets.md`).
  - Gestes du propriétaire : « Suspendre », « Réactiver », « Retirer du cabinet » (N13.3), « Réintégrer » (sans aucun rôle), « Redonner l'accès » (en présence du membre, qui tape lui-même son mot de passe).
- **États.** Membre sans rôle (« Ce membre n'a aucun rôle : il ne voit aucun dossier. ») ; qualité radiée (« La radiation a retiré ses rôles de signataire le JJ/MM/AAAA : [dossiers]. ») ; membre suspendu (« Ses rôles restent ; il ne se connecte plus. »).
- **Qui le voit.** Le propriétaire ; le membre voit sa propre fiche en lecture ; aucun autre membre.

**N13.2 · Fenêtre « Équipe du dossier » et bannière « Ce dossier n'a pas de signataire » (espace du cabinet)**

- **Pourquoi un écran nouveau.** L'équipe de chaque dossier est le cœur des règles du cabinet (`cabinets.md`), et la maquette n'a que « Confier » un client à un collaborateur ; `equipeDuDossier` fait du propriétaire le signataire d'office (F13.18). `ETUDE-EQUIPE-CABINET.md`, § 5.1, le prévoit.
- **Ce qu'il montre.**
  - Ouverte depuis la fiche du dossier (partie 16), l'onglet « Équipes des dossiers » de R13.4 et l'« À faire » de R13.1, par le propriétaire seul.
  - « Signataire » : un menu des seuls membres et du propriétaire dont la qualité d'expert-comptable inscrit ou de salarié autorisé est vérifiée et en cours ; les autres, grisés, avec la raison (« Qualité non vérifiée », « Stagiaire », « Accès partiel »).
  - « Chef de mission » : un au plus.
  - « Autres membres » : chaque membre avec un rôle (collaborateur comptable, assistant, consultation), un seul par personne, et les cases « Gestionnaire de paie » et « Juriste ».
  - Propositions, jamais appliquées sans validation (M13.12) : « Me désigner signataire » quand le propriétaire a une qualité vérifiée ; « Reprendre l'équipe de… » (un autre dossier) ; l'aide de chaque rôle (ce qu'il fait, ce qu'il lit).
  - « Enregistrer » ; chaque changement s'inscrit au journal d'audit du cabinet (avant, après) et à l'historique du dossier ; l'équipe change pour le client dans 099 et « Mon cabinet ».
- **Bannière du dossier.** « Ce dossier n'a pas de signataire : seules la collecte des pièces, la saisie en brouillard et les questions au client sont possibles. » ; « Composer l'équipe » pour le propriétaire ; les autres membres lisent « Demandez au propriétaire du cabinet de désigner un signataire. »
- **États et refus.** Deux signataires enregistrés en même temps : le second reçoit « Ce dossier a déjà un signataire : rechargez l'équipe. » ; un signataire dont la qualité vient d'être radiée : « Cette personne n'a plus de qualité vérifiée : elle ne peut pas signer. »
- **Qui le voit.** Le propriétaire, avec les gestes ; l'équipe du dossier, en lecture dans la fiche du dossier.

**N13.3 · Fenêtre « Retirer un membre » (espace du cabinet)**

- **Pourquoi un écran nouveau.** Retirer un membre lui retire tous ses rôles dans la même transaction (`cabinets.md`) ; sans cette fenêtre, ses dossiers restent sans signataire ou sans chef de mission sans que le propriétaire l'ait vu (M13.14).
- **Ce qu'il montre.** Le nom du membre ; la liste des dossiers où il a un rôle, signataire et chef de mission en tête ; pour chacun, un menu « Remplacer par » (les seuls membres admissibles pour ce rôle) ou « Laisser vide », avec « Ce dossier n'aura plus de signataire. » ; « Retirer du cabinet », qui remplace et retire dans une seule transaction, inscrite au journal d'audit.
- **Qui le voit.** Le propriétaire seul.

**N13.4 · « Comptabilité » du dossier d'un client lié (espace du cabinet, onglet du dossier)**

- **Pourquoi un écran nouveau.** Depuis le 12/12/2026, le cabinet lié tient la comptabilité de son client « Tenue dans PILIQI » depuis le dossier de ce client, selon les rôles du dossier, avec la double authentification pour la clôture et le FEC (`comptabilite.md`, `isolation-et-lectures.md`) ; aucun écran du dossier ne le permet (M13.32). Demandé par le coordinateur le 13/12/2026.
- **Tel qu'il est (écrans existants qu'il touche).**
  - 148 « Lebrun Mobile · Écritures » (`{"v":"dos","d":"0633","t":"ecr"}`, partie 16, « (d) à moderniser » ; code `tEcr`, app-cab2.js) : filtres « Journal », « Mois » (« Toute l'année 2027 »), « Rechercher » (libellé, pièce, compte, tiers) ; « Nouvelle écriture » derrière le droit `prod` de la matrice (journal OD, AC, VT ou BQ, date, n° de pièce, libellé, quatre lignes compte, débit, crédit, équilibre affiché) ; liste des écritures dépliables, 40 par page ; une seule comptabilité par dossier, celle du cabinet (`S.E`), sans brouillard, sans validation, sans auteur.
  - 149 « Lebrun Mobile · Comptes » (`t:"comptes"`, partie 16 ; `tComptes`, `balView`, `glView`) : puces « Balance », « Grand livre », « Clients », « Fournisseurs » ; balance par classe au jour de la maquette.
  - 147 « Lebrun Mobile · Banque » (`t:"banque"`, partie 16 ; `tBanque`, app-cab.js, l. 497) : affectation et rapprochement des opérations (M05), lu par son titre seulement.
  - 152 « Contrôles » et la clôture du dossier (partie 17) : révision et contrôles.
  - Aucun ne dit quelle comptabilité il tient (celle de la société ou celle du dossier), ni ne suit les rôles, ni ne demande la double authentification.
- **Ce qu'il montre.**
  - Un bandeau qui dit la tenue de l'exercice choisi, lue dans la société (`comptabilite.md`) : « Tenue dans PILIQI : vous tenez la comptabilité de la société, dans son propre grand livre. » ou « Tenue par mon cabinet : vous tenez la comptabilité dans votre dossier ; le FEC que vous remettez devient celui de la société. » ; un menu des exercices.
  - En « Tenue dans PILIQI », les pages de la comptabilité de la société, au style de l'espace du cabinet : « Écritures », « Saisir une écriture », « Grand livre », « Balance », « Lettrage », « Affecter une opération », « Immobilisations », « Travaux d'inventaire », « Clôture de l'exercice », « Comptes annuels et liasse », « Fichier des écritures comptables » (mêmes contenus que N11.2 à N11.12 de l'étude de la partie 11) ; chaque écriture d'un compte du cabinet porte son auteur « [nom], [cabinet] ».
  - En « Tenue par mon cabinet », les écrans 147, 148 et 149 modernisés, sur la comptabilité du dossier, et la remise du FEC à la société.
  - Les gestes selon le rôle : l'assistant saisit au brouillard ; le collaborateur comptable saisit, valide, extourne, lettre et affecte la banque ; le chef de mission fige les mois, valide les travaux d'inventaire et produit le FEC ; le signataire arrête les comptes et clôture l'exercice ; la consultation lit ; un bouton absent pour un rôle ne se montre pas, et le serveur refuse le geste : « Votre rôle dans ce dossier ne permet pas de valider. ».
  - La double authentification redemandée pour clôturer et pour produire le FEC, même sur un appareil de confiance (`connexion-et-securite.md`).
- **États.** Sans signataire valable : bannière de N13.2, ni validation, ni clôture, ni FEC ; lien qui n'ouvre pas ce que demande la tenue : « Le lien ne vous ouvre pas tout ce que demande la tenue de la comptabilité : [ce qui manque]. Seul le propriétaire de [client] peut l'ouvrir. », sans aucune écriture montrée ; exercice clos : lecture seule ; lien terminé : plus aucun accès en « Tenue dans PILIQI », le dossier en lecture en « Tenue par mon cabinet » (`cabinets.md`) ; société suspendue ou résiliée : lecture seule.
- **Qui le voit.** Le propriétaire du cabinet en lecture ; les membres de l'équipe du dossier selon leurs rôles ; ni le gestionnaire de paie ni le juriste à ce seul titre ; jamais un membre hors de l'équipe (« Page introuvable. »).

### Défauts à proposer à l'éditeur

Ce qui est faux sur un écran existant, et non manquant. Pour les écrans de l'espace du cabinet, la correction se fait dans le redessin (R13.1 à R13.6) ; pour 099 et 103, elle garde l'aspect de l'écran, seuls le texte, la liste, les données ou le comportement en cause changeant. Chacune attend l'accord de l'éditeur ; selon `nouveau-piliqi.md`, chaque défaut se propose comme une question dont la correction est la recommandation. F3.4 de l'étude de la partie 3 (« Magasins »), F9.4 de l'étude de la partie 9 (factures électroniques émises dans 099) et F12.13 de l'étude de la partie 12 (dépôt-vente vu du cabinet) valent aussi ici : repris, non comptés.

| Repère | Écrans | Ce qui est faux | Source | Proposition |
|---|---|---|---|---|
| F13.1 | 209 (`maDemonstrationCab`, `ETAPES_CAB.demo`) | Carte « Ma démonstration » et étape « Ouvrir ma démonstration ». | `demonstration.md` (la démonstration publique est la maquette ; aucune démonstration propre à un cabinet) | Retirer la carte et l'étape. |
| F13.2 | 209 (`ETAPES_CAB`, bloc « Vérification du cabinet »), `TEXTE_NON_VERIFIE` (app-cabr.js), refus de la déclaration (app-real4.js, l. 195) | Étapes « Faire contrôler votre code d'activité 69.20Z » et « Créer vos collaborateurs » ; ni « déclarer ses experts-comptables », ni « composer l'équipe de chaque dossier » ; « contrôlé 69.20Z » et « (69.20Z) » seuls dans les textes. | `cabinets.md` (étapes : code du courrier, inscription à l'Ordre, créer ses membres et déclarer ses experts-comptables, inviter ses clients, composer l'équipe de chaque dossier ; 69.20Y ou 69.20Z) | Les étapes de la règle dans son ordre, le code d'activité étant contrôlé avant le courrier ; « 69.20Y ou 69.20Z » partout. |
| F13.3 | 209 (`ligneClientDuTableau`) ; image 209 | « Statut : Validée » écrit dans le code pour tout client ; « 0 » établissement pour Atelier Morel et Hôtel des Tilleuls. | `cabinets.md` (un lien ouvre tous les établissements ou une sélection d'au moins un) ; `isolation-et-lectures.md` (aucune lecture de l'état de la société au tableau de bord) | L'état de la société par la ligne d'isolation nouvelle ; le nombre d'établissements ouverts, jamais 0 ; données corrigées. |
| F13.4 | 209 (`facturesAEncaisser`, app-cabr.js, l. 112) | Parcourt tous les documents de chaque établissement ouvert (`M.docs`) et recalcule leur reste dû. | `developpement.md` (« Vitesse » : chiffres lus dans des tables de totaux ; `totaux_a_encaisser`) | Lire `totaux_a_encaisser` par le lien. |
| F13.5 | 110 (`cabHome`) ; image 110 | « Crédit de TVA de départ à vérifier (600,00 € saisis par J. Masson) ». | `isolation-et-lectures.md` (au tableau de bord du cabinet, « le seul fait que la plus récente attend sa vérification ») | « Crédit de TVA de départ à vérifier », sans montant ni auteur ; le détail dans les charges du dossier, pour qui les lit. |
| F13.6 | 110 | « Activité récente de l'équipe » de tous les dossiers, montrée à chaque membre ; échéance « Reversement aux déposants ». | `cabinets.md`, `isolation-et-lectures.md` (chaque dossier isolé ; un membre ne voit que ses dossiers) ; F12.13 de l'étude de la partie 12 | L'activité des seuls dossiers du membre ; retirer l'échéance des déposants. |
| F13.7 | 210 (`pgCollaborateur`, données de L. Garnier, `mdpId: true`) | « Mot de passe : l'identifiant » ; « Encore l'identifiant : la personne ne peut pas se connecter avant de choisir le sien ». | `cabinets.md`, `connexion-et-securite.md` (le membre choisit son mot de passe en sa présence, sur l'écran du propriétaire ; il n'ouvre jamais son compte avec son identifiant) | Retirer cet état : un membre créé a déjà choisi son mot de passe. |
| F13.8 | 210, 213, 215 (`A.colconf`, `A.cabconfier`, `confiesDe`, événements d'audit) | « Clients confiés », « Confier », « Clients confiés à un collaborateur modifiés ». | `cabinets.md` (équipe de chaque dossier, rôles, composée par le propriétaire) ; `CONTRADICTIONS.md`, S128 | L'équipe du dossier (N13.2) ; les événements « Rôle donné », « Rôle retiré », avec avant et après. |
| F13.9 | 219 (`cabTeam`, `RK`, app-cab.js, l. 156 et 157) | Une matrice de droits par personne, modifiable : « Production comptable », « Télétransmission (EDI) », « Signature des missions », « Paie et DSN », « Juridique », « Inviter un client » (« Autorisé » pour Paul R.). | `cabinets.md` (« aucun rôle ne donne de rôle » ; les droits suivent le rôle ; seul le propriétaire invite ; seul le signataire vérifié signe) | Retirer la matrice ; l'aide de chaque rôle dit ce qu'il fait. |
| F13.10 | 219 (`ROLE`, app-cab.js, l. 19) | « Expert-comptable signataire », « Comptable au quotidien », « Accès au dossier » ; ni assistant, ni consultation, ni responsable du dispositif. | `cabinets.md` (signataire, chef de mission, collaborateur comptable, assistant, consultation ; gestionnaire de paie, juriste ; responsable du dispositif) | Les noms et les rôles de la règle. |
| F13.11 | 213 (app-cabcli.js, l. 234) ; dossier (app-cab.js, l. 279 à 303) | « Nouveau client » derrière `can('invite', 1)` ; « Inviter le Dr A. K. à relier son espace » et « Relancer » ouverts à Paul R. | `cabinets.md` (seul le propriétaire crée un dossier, invite et demande) | Au seul propriétaire. |
| F13.12 | 213 (« Inviter par SIREN ») | Une invitation lancée depuis la liste, hors d'un dossier. | `cabinets.md` (« Il invite depuis le dossier du client ») | « Nouveau dossier » dans la liste ; « Inviter sur PILIQI » dans la fiche du dossier. |
| F13.13 | 213 (colonne « Équipe ») ; image 213 | « 118,5 h sur 142 h » montré à tout membre. | `cabinets.md` (temps passé lu par le signataire et le chef de mission pour leur dossier, par le propriétaire pour tout) | La colonne aux seuls signataire, chef de mission et propriétaire. |
| F13.14 | 215 (`auditDeDepartCab`) ; image 215 | « Inscription à l'Ordre vérifiée · Le système » et « Code d'activité contrôlé · L'éditeur ». | `cabinets.md` (code contrôlé au répertoire avant tout courrier, l'éditeur seulement pour un code absent ou d'une autre nomenclature ; l'Ordre vérifié par l'éditeur faute d'accès automatique, l'écran disant la voie réelle) ; cahier/4 · R39 | « Code d'activité contrôlé · PILIQI, au répertoire Sirene » ; « Inscription à l'Ordre vérifiée · L'éditeur, sur l'annuaire de l'Ordre ». |
| F13.15 | 215 | « Collaborateur du cabinet créé » ; « Compte retiré de la société » pour un membre du cabinet. | `cabinets.md` (membre du cabinet ; retiré du cabinet) | « Membre du cabinet créé » ; « Membre retiré du cabinet ». |
| F13.16 | 099 (`mcLiaison`) | « expert-comptable : Claire D. · chef de mission : Paul R. » écrit dans le code. | `isolation-et-lectures.md` (l'équipe du dossier lue par le lien, avec la qualité vérifiée du signataire) | Lire l'équipe du dossier. |
| F13.17 | 103 (`pgSocCabinet`) ; image 103 | « Ont accès à votre société » liste tous les membres du cabinet. | `isolation-et-lectures.md` (jamais un autre dossier ni le reste de l'équipe du cabinet) ; `CONTRADICTIONS.md`, S128 | L'équipe du dossier seule, nom et rôle. |
| F13.18 | Équipe d'un dossier (`equipeDuDossier`, app-cabcli.js, l. 35) | Le propriétaire est signataire d'office de chaque dossier lié ; `equipeEnRoles` le met aussi en chef de mission par défaut. | `cabinets.md` (le dossier naît sans équipe ; le propriétaire la compose ; signataire seulement avec une qualité vérifiée) | L'équipe telle que le propriétaire la compose (N13.2), une proposition à valider au plus. |
| F13.19 | 103 (`A.cabfin`, formulaire des cases), dossier (`A.cabfinlien`) | Mettre fin au lien et enregistrer les cases sans code de double authentification. | `connexion-et-securite.md` (exigée pour gérer le lien avec un cabinet, redemandée même sur un appareil de confiance) | Demander le code avant la fin et avant l'enregistrement. |
| F13.20 | Fiche d'un client (`A.cabetab`, app-cabr2.js, l. 100) | Ouvre un établissement du client depuis le cabinet (`go` vers le panneau de l'établissement). | `cabinets.md`, `isolation-et-lectures.md` (aucun compte d'un cabinet n'ouvre le panneau d'un établissement d'un client ; le serveur le refuse) | Retirer le geste ; les pièces se lisent dans « Ventes et achats » du dossier (partie 14). |
| F13.21 | Fiche d'un client (`actionsClient`, `pgGraphiquesClient`, app-cabr2.js, l. 12, 47 et 59) | « Graphiques » et une page « Tableau de bord de [client] ». | `cabinets.md`, `tableau-de-bord.md` (ni chiffres clés ni graphiques du client pour le cabinet) | Retirer le lien et la page. |

### Messages et « À faire » de la partie

| Texte | Qui le voit | Où | Jamais | Vient de |
|---|---|---|---|---|
| « Le dossier [dénomination] n'a pas de signataire : ni validation, ni CA3, ni clôture. » | Propriétaire du cabinet | « À faire » de R13.1 | Membre | `cabinets.md` |
| « Ce dossier n'a pas de signataire : seules la collecte des pièces, la saisie en brouillard et les questions au client sont possibles. » | Équipe du dossier | Bannière du dossier (N13.2) | Dossier avec signataire valable | `cabinets.md` |
| « Ce dossier a déjà un signataire : rechargez l'équipe. » | Propriétaire | N13.2 | — | M13.36 |
| « Cette personne n'a plus de qualité vérifiée : elle ne peut pas signer. » | Propriétaire | N13.2 | — | `cabinets.md` |
| « Vos membres non inscrits qui ont un rôle comptable dépassent quinze fois vos membres inscrits et vérifiés. » | Propriétaire | R13.4 | Membre ; sous le seuil | `cabinets.md` ; cahier/4 · EQ4 |
| « Votre rôle dans ce dossier ne permet pas de [geste]. » | Membre | Dossier, N13.4 | — | `cabinets.md` |
| « Vous avez envoyé 50 invitations et demandes aujourd'hui : la suivante pourra partir demain. » | Propriétaire | R13.3 | — | `cabinets.md` |
| « Ce SIREN a refusé votre invitation le JJ/MM/AAAA : vous pourrez l'inviter de nouveau à partir du JJ/MM/AAAA. » | Propriétaire | R13.3 | — | `cabinets.md` |
| « Invitation non activée. » | Propriétaire | R13.3 | La raison (l'adresse déjà prise n'est dite qu'à la personne invitée) | `cabinets.md` |
| « Ce SIREN ne peut pas être invité par votre cabinet. » | Propriétaire | R13.3 | — | `cabinets.md` (texte existant) |
| « Le lien avec [dénomination] (SIREN [SIREN]) a pris fin le JJ/MM/AAAA à l'initiative du client. » | Propriétaire du cabinet quitté | « À faire » de R13.1, e-mail | Le nom d'un autre cabinet | D3 |
| « Votre cabinet actuel perd tout accès dès maintenant. Il garde ses propres travaux ; vous gardez vos pièces, votre comptabilité tenue dans PILIQI, les livrables qu'il vous a remis et les déclarations de TVA déposées pour vous. » | Propriétaire du client | E13.2, confirmation | — | D3 |
| « Qualité non vérifiée par PILIQI. » | Propriétaire du client | E13.2, sous chaque personne déclarée | — | D1 |
| « Votre cabinet peut télétransmettre vos déclarations de TVA, après votre accord pour chacune, par [partenaire EDI]. » | Propriétaire, administrateur de tous les établissements | E13.1 | Expert-comptable déclaré | D2 |
| « Signez d'abord la lettre de mission : la télétransmission se fait au titre du mandat qu'elle précise. » | Chef de mission, signataire | CA3 du dossier (partie 17) | — | D2 |
| « Le lien ne vous ouvre pas tout ce que demande la tenue de la comptabilité : [ce qui manque]. Seul le propriétaire de [client] peut l'ouvrir. » | Équipe du dossier | N13.4 | — | `comptabilite.md` |
| « Crédit de TVA de départ à vérifier » | Propriétaire, membres qui lisent les charges | R13.1, R13.2 | Montant, auteur | `isolation-et-lectures.md` |

### Lignes d'isolation à écrire

À ajouter à `isolation-et-lectures.md`, qui se partage en deux avant (M13.46) ; chaque ligne se lit par le lien actif, filtrée par les établissements ouverts, limitée aux colonnes nommées.

Sous « Espace d'un cabinet d'expertise comptable vérifié et actif » :

```markdown
    - dans l'espace du cabinet (tableau de bord, liste des dossiers, dossier et sa comptabilité), pour le propriétaire et les membres de l'équipe du dossier, le seul état de la société d'un client lié (active, suspendue, résiliée, close), lu dans la société par le lien actif (décision de Claude du 13/12/2026) ;
    - au tableau de bord et dans la liste des dossiers, pour le propriétaire et les membres dont le rôle lit les pièces, de chacun des établissements que le client ouvre au lien, le nombre des pièces du mois et, parmi elles, celles « À traiter », « Question » et « Traitée », lus dans `totaux_pieces_lien_mois` par le lien actif, sans aucun nom ni numéro de pièce (décision de Claude du 13/12/2026) ;
    - au tableau de bord du cabinet, pour le propriétaire et les membres de l'équipe du dossier qui lisent les charges, le nombre de charges à valider d'un client lié qui lui accorde « Charges : voir, ajouter, saisir et valider », par établissement ouvert et pour « Toute la société », lu dans les totaux des charges de la société par le lien actif (décision de Claude du 13/12/2026) ;
    - au tableau de bord du cabinet, pour le propriétaire et les membres de l'équipe du dossier dont le rôle tient la comptabilité, les entrées de l'« À faire » de la comptabilité d'un client lié dont le cabinet tient la comptabilité (nature, exercice, période), sans aucun montant, lues par le lien actif (décision de Claude du 13/12/2026) ;
    - sous le partage « banque en lecture seule », pour le propriétaire et les rôles comptables du dossier, le nombre d'opérations non affectées de chaque compte bancaire d'un client lié, lu dans les totaux de la banque de la société par le lien actif (décision de Claude du 13/12/2026) ;
```

Sous « Liens entre cabinets et sociétés » :

```markdown
    - à la fin d'un lien décidée du côté du client, pour prévenir le propriétaire du cabinet, la dénomination et le SIREN du client et la date de la fin, écrits dans l'« À faire » du cabinet depuis le contexte du cabinet, jamais le cabinet ni l'expert-comptable que le client lie ou déclare ensuite (décision de Claude du 13/12/2026) ;
```

## 7. Contradictions

Seules les contradictions entre deux textes sont ici ; un écran qui contredit une règle est un défaut (F13.1 à F13.21). La place du cabinet lié et de l'expert-comptable déclaré, que la consigne de cette étude décrivait d'abord à l'envers, est tranchée par les règles (commit a7bf4431) et n'est pas reprise ; les lignes des règles que la décision du 12/12/2026 rendait fausses (`cabinets.md`, `comptabilite.md`, `isolation-et-lectures.md`, `connexion-et-securite.md`) sont déjà corrigées par ce commit. Le protocole veut qu'une contradiction se soumette à l'éditeur : chaque proposition attend son accord.

**C13.1 · La décision du 12/12/2026 et les documents de travail qu'elle n'a pas encore touchés**

- `cabinets.md` (commit a7bf4431) : l'expert-comptable déclaré lit les pièces sur « Ventes et achats » de l'espace de la société, « la même que celle du dossier d'un cabinet lié : trois vues, suivi des pièces, questions au client et export CSV de chaque journal » ; il ouvre aussi la comptabilité de la société et ses partages.
- `cahier/2`, `comptes_expert_comptable` : « lecture seule, ni suivi des pièces ni questions ».
- `cahier/5`, L50 : un test de cette lecture seule (« ni suivi des pièces, ni questions »).
- `cahier/2`, tables du suivi des pièces et des questions : elles visent le lien par (societe_id, lien_id), sans voie pour une déclaration, alors que `isolation-et-lectures.md` parle désormais des « tables de son lien ou de sa déclaration ».
- Proposition : la note de `comptes_expert_comptable` et le test de L50 suivent la règle ; les tables du suivi des pièces, des questions, des pièces déposées et des partages visent le lien ou la déclaration (une clé composée vers l'un ou l'autre, la base exigeant exactement un des deux).

**C13.2 · La vigilance anti-blanchiment gardée dix ans**

- `cabinets.md` : « Dossiers, équipes, rôles et leur historique se gardent dix ans, sans purge » ; cahier/4 · EQ5 : « dix ans, comme tout le dossier de travail du cabinet », « à confirmer au regard du RGPD ».
- CMF, L. 561-12 : conservation « pendant cinq ans à compter de […] la cessation de leurs relations avec eux » des documents et informations relatifs aux relations d'affaires « ainsi qu'aux mesures de vigilance mises en œuvre », « sous réserve de dispositions plus contraignantes » [S4] ; RGPD, art. 5, 1, c et e : données limitées au nécessaire et gardées le temps nécessaire [S3]. Aucune disposition lue n'impose plus pour la vigilance ; les dix ans du code de commerce visent les livres et les pièces comptables.
- Proposition : la vigilance d'un dossier (identification du client et du bénéficiaire effectif, pièces d'identité et extraits, niveau de risque, décisions, accords du responsable du dispositif) s'efface cinq ans après la fin de la relation, par une fonction unique inscrite au journal d'audit du cabinet, que la liste fermée des effacements de `caisse-et-clotures.md` reçoit ; le reste du dossier garde ses dix ans ; la fin de la relation est la fin du lien ou, pour un dossier non lié, la date que le propriétaire note à la fin de la mission. À relire par un professionnel (complément de cahier/4 · EQ5).

**C13.3 · « Un cabinet n'a pas d'établissement »**

- `cabinets.md` et `inscription-et-verification.md` (décision du 08/12/2026) : un cabinet naît avec au moins un établissement et y facture ses honoraires.
- `cahier/2`, `honoraires_dossier` : note « un cabinet n'a pas d'établissement » ; `cahier/5`, L47 : « Un cabinet n'a ni établissement ».
- Proposition : retirer les deux phrases ; l'honoraire vise l'établissement de facturation du dossier (Q13.3, M13.42).

**C13.4 · Le type d'activité d'une société invitée**

- `inscription-et-verification.md` : deux types, « Entreprise » et « Cabinet d'expertise comptable » ; une société invitée par un cabinet est du type « Entreprise » ; `cabinets.md` : le cabinet choisit en invitant les établissements que la société gérera et leurs activités.
- `cahier/2`, `invitations_cabinet` : contrainte `type_activite IN ('commerce','services')`, et aucune colonne ni table pour les établissements choisis.
- Proposition : retirer la contrainte (le type est toujours « Entreprise ») ; ajouter `invitations_cabinet_etablissements` (M13.38).

**C13.5 · Les rôles d'`equipes_dossier`**

- `cabinets.md` : signataire, chef de mission, collaborateur comptable, assistant et consultation, un par personne et par dossier ; gestionnaire de paie et juriste s'y ajoutent ; un seul signataire, un chef de mission au plus ; signataire seulement avec une qualité vérifiée.
- `cahier/2`, `equipes_dossier` : rôles `('signataire','chef_de_mission','comptable','paie','juriste','acces')`, un rôle par ligne, aucune unicité du signataire, « à revoir après l'étude de l'équipe ».
- Proposition : M13.36 et M13.37.

**C13.6 · La matrice de COMPTES.md et l'invitation hors d'un dossier dans le cahier 5**

- `cabinets.md` : « aucun rôle ne donne de rôle » ; les droits d'un membre suivent ses rôles dans chaque dossier ; seul le propriétaire crée un dossier et invite, depuis le dossier du client.
- `cahier/5`, L47 : la matrice de droits de `COMPTES.md` et les « clients confiés » ; L48 : « Inviter sur PILIQI » et « Inviter par SIREN », ce dernier depuis la liste.
- Proposition : L47 et L48 suivent la règle (équipe par dossier, N13.2 ; invitation depuis le dossier) ; `COMPTES.md` garde ses comptes et perd sa matrice.

**C13.7 · Le contrôle de nuit de `liens_cabinet`**

- `cahier/2`, `liens_cabinet` : le déclencheur accepte, comme compte cité par un lien, un compte de la société cliente ou un compte du cabinet (`cabinet_id`) ; le contrôle de nuit « Compte cité » signale tout compte dont `u.societe_id <> t.societe_id`.
- Chaque lien dont un compte du cabinet est cité serait donc signalé chaque nuit, et l'éditeur prévenu à tort (`developpement.md`).
- Proposition : le contrôle reprend la condition du déclencheur (compte de la société cliente ou du cabinet du lien) (M13.40).

## 8. Sources lues

Toutes lues ou cherchées le 13/12/2026, sauf mention. Légifrance refuse la lecture automatique, et la commande qui aurait lu le décret n° 2012-432 a été refusée : elle n'a pas été contournée. Ce qu'un résumé ne dit pas n'est pas une preuve d'absence.

- **[S1] Ordonnance n° 45-2138 du 19/09/1945**, version en vigueur au 10/01/2022 (dernière modification du 06/11/2020), PDF du ministère de l'Enseignement supérieur et de la Recherche converti en texte — lu : art. 2 (missions), 3, I (titre), 7, I (sociétés d'expertise comptable), 7 ter, I (associations de gestion et de comptabilité), 20 (exercice illégal), 21 (secret professionnel), 22 (incompatibilités), 83 ter et 83 quater (salariés autorisés). Une modification postérieure au 06/11/2020 n'est pas vérifiée.
- **[S2] Décret n° 2012-432 du 30/03/2012** — non lu mot pour mot : art. 147, 148 et 151 lus à travers `ETUDE-EQUIPE-CABINET.md` ; art. 163 (information du confrère) et 168 (droit de rétention) lus seulement en résumé (commentaire d'un cabinet d'avocats) ; art. 132 et 133 (rapport entre membres inscrits et non inscrits) à travers cahier/4 · EQ4 ; ses articles sur la publicité et l'indépendance non lus.
- **[S3] Règlement (UE) 2016/679 (RGPD)**, EUR-Lex — lu par extraits : art. 5, 1, c et e ; art. 26, § 1 et 3 ; art. 28, § 1, 3 (a, b, g) et 10.
- **[S4] Code monétaire et financier**, édition du 20/11/2026 (copie locale convertie en texte) — lu : L. 561-2, 12° ; L. 561-5, I à V ; L. 561-12, mot pour mot.
- **[S5] BOFiP, BOI-DJC-EXPC-20-40-20-20210512** (en vigueur depuis le 12/05/2021) — lu en résumé : § 20 (seul un partenaire EDI transmet), § 40 (le client choisit qui télétransmet ; information du partenaire mandaté).
- **[S6] impots.gouv.fr**, fiches « Espaces professionnels et délégations », « Désigner des délégataires », « Cabinets comptables » — lues en résumé : un espace professionnel par cabinet, délégation par l'administrateur du client, aucun espace créé avec les identifiants du client.
- **[S7] Cour de cassation, 1re chambre civile, 14/09/2022, n° 21-18.211** — lu en résumé : droit de rétention de l'expert-comptable limité à ses travaux.
- **[S8] Référentiel normatif de l'Ordre** (septembre 2022, copie locale) — consulté : il ne reproduit ni l'ordonnance ni le décret ; la NPLAB n'y est pas lue.
- **[S9] Refus et textes non lus** : Légifrance (lecture automatique refusée) ; décret n° 2012-432 mot pour mot ; référentiel de la CNIL sur la lutte contre le blanchiment ; guide de l'Ordre sur le RGPD ; partie réglementaire du CMF (R. 561-5 et suivants) ; cahier des charges EDI-TVA de la DGFiP.

## 9. Pour les pages légales du site public

À copier dans `cahier/9-site-public/pages-legales.md`, sous un titre « Partie 13 · Cabinets, équipe du cabinet et lien avec le client ». Mêmes conventions que les parties 2 à 12 : **Page**, **Phrase**, **Source**, **Vient de** ; crochets pour ce que l'éditeur remplit ; « Conditionnel » pour ce qui dépend d'une option. Pour les données de ses membres et de ses dossiers, le cabinet est responsable du traitement et PILIQI son sous-traitant ; pour les personnes qu'une société déclare comme son expert-comptable, la société.

### 9.1 Mentions légales

Rien de propre à la partie.

### 9.2 Politique de confidentialité

**PC13.1 · Les membres d'un cabinet d'expertise comptable**
- Page : politique de confidentialité, partie « Les données que nos clients nous confient ».
- Phrase : « Quand un cabinet d'expertise comptable utilise PILIQI, il y crée un compte pour chacun de ses membres : nom, adresse e-mail, identifiant, qualité (expert-comptable inscrit à l'Ordre, salarié autorisé, stagiaire…), n° d'inscription et conseil régional, rôles dans chaque dossier et temps passé. Le cabinet en est responsable ; PILIQI les traite pour lui. La qualité d'un expert-comptable se vérifie dans l'annuaire public de l'Ordre ou sur son attestation, dont PILIQI garde la preuve pendant toute la relation, puis cinq ans. Le client d'un cabinet ne voit que le nom et le rôle des membres qui travaillent sur son dossier, et la qualité vérifiée de celui qui signe. »
- Source : RGPD, art. 6 (1, b et c), 13 et 28 [S3] ; ordonnance n° 45-2138, art. 3 [S1].
- Vient de : `cabinets.md` ; `emails-audit-fichiers.md` ; `isolation-et-lectures.md` ; D4.

**PC13.2 · Les personnes déclarées comme expert-comptable d'une société**
- Page : politique de confidentialité, partie « Les données que nos clients nous confient ».
- Phrase : « Une société peut déclarer les personnes du cabinet qui tient sa comptabilité quand ce cabinet n'utilise pas encore PILIQI : elle leur crée un compte avec leur nom et leur adresse e-mail professionnelle, et PILIQI leur envoie un lien pour choisir leur mot de passe. La société en est responsable. Le jour où le cabinet s'inscrit et se fait vérifier, ces comptes se ferment et la personne travaille depuis l'espace de son cabinet ; elle en est prévenue par e-mail. »
- Source : RGPD, art. 14 et 28 [S3].
- Vient de : `cabinets.md` (« la déclaration de l'expert-comptable »).

**PC13.3 · Ce qu'un cabinet lit chez son client**
- Page : politique de confidentialité, partie « Les données que nos clients nous confient ».
- Phrase : « Quand une société lie son cabinet d'expertise comptable, le cabinet lit, pour sa mission, les pièces et les données que la société lui ouvre, et rien d'autre ; la société reste responsable de ses données. Ce que le cabinet en tire pour sa mission (sa comptabilité, ses travaux, sa vigilance contre le blanchiment) est sous sa propre responsabilité ; pour la paie, il agit pour le compte de la société. À la fin du lien, son accès s'arrête aussitôt. »
- Source : RGPD, art. 26 et 28 [S3] ; CMF, L. 561-2 et L. 561-5 [S4].
- Vient de : `cabinets.md` ; D3 ; D4.

**PC13.4 · La vigilance contre le blanchiment**
- Page : politique de confidentialité, partie « Les données que nos clients nous confient ».
- Phrase : « [Conditionnel C13.2] Un cabinet d'expertise comptable doit identifier son client et ses bénéficiaires effectifs avant de travailler pour lui. Ces informations ne sont lues que par l'expert-comptable qui signe le dossier, le responsable du dispositif du cabinet et son dirigeant, jamais par le client ; elles se gardent cinq ans après la fin de la relation, puis s'effacent. »
- Source : CMF, L. 561-5 et L. 561-12 [S4] ; RGPD, art. 5 (1, e) [S3].
- Vient de : `cabinets.md` ; C13.2 ; cahier/4 · EQ5.

### 9.3 Conditions générales d'utilisation

**CG13.1 · Le cabinet, ses membres et ses dossiers**
- Page : conditions générales d'utilisation, partie « Cabinets d'expertise comptable ».
- Phrase : « PILIQI vérifie l'inscription de votre cabinet au tableau de l'Ordre et la qualité de vos experts-comptables avant toute signature ; il ne vérifie ni leur compétence, ni leur indépendance, ni leur assurance. Votre cabinet compose l'équipe de chaque dossier et répond du travail de ses membres ; un dossier sans signataire vérifié ne valide, ne déclare et ne clôture rien. »
- Source : ordonnance n° 45-2138, art. 3, 20 et 22 [S1] ; décret n° 2012-432, art. 148 [S2].
- Vient de : `cabinets.md`.

**CG13.2 · La télétransmission**
- Page : conditions générales d'utilisation, partie « Cabinets d'expertise comptable ».
- Phrase : « [Conditionnel Q13.1 a] Votre cabinet télétransmet les déclarations de TVA de ses clients par [partenaire EDI], au titre du mandat de l'expert-comptable qui signe le dossier, après l'accord de chaque client. PILIQI ne demande ni ne garde jamais les identifiants d'un espace professionnel sur impots.gouv.fr. »
- Source : BOI-DJC-EXPC-20-40-20 [S5] ; décret n° 2012-432, art. 151 [S2].
- Vient de : D2 ; Q13.1.

**CG13.3 · La fin d'un lien et le changement de cabinet**
- Page : conditions générales d'utilisation, partie « Cabinets d'expertise comptable ».
- Phrase : « Le cabinet comme son client peuvent mettre fin à leur lien à tout moment ; l'accès du cabinet s'arrête aussitôt. Le cabinet garde ses propres travaux ; la société garde ses pièces, sa comptabilité tenue dans PILIQI, les livrables remis et les déclarations déposées pour elle. Le cabinet quitté n'apprend jamais qui le remplace ; le nouveau cabinet reste tenu d'informer son prédécesseur. »
- Source : décret n° 2012-432, art. 163 et 168 [S2].
- Vient de : `cabinets.md` ; D3.

**CG13.4 · Ce que PILIQI ne fait pas pour un cabinet**
- Page : conditions générales d'utilisation, partie « Cabinets d'expertise comptable ».
- Phrase : « PILIQI ne fait aucune déclaration de soupçon et n'a aucun champ pour en garder la trace ; il ne contrôle ni la publicité, ni l'indépendance, ni les incompatibilités de votre cabinet ; il prévient quand vos membres non inscrits dépassent quinze fois vos membres inscrits, sans rien refuser. Ces obligations restent celles de votre cabinet. »
- Source : CMF, L. 561-2 [S4] ; ordonnance n° 45-2138, art. 22 [S1].
- Vient de : `cabinets.md`.

### 9.4 Cookies et traceurs

Rien de propre à la partie.

## 10. Pour les pages de présentation du site public

Chaque phrase est prête pour la page. Elle ne dit que ce que les règles tiennent, et chacune porte sa règle d'origine. Les phrases conditionnelles ne s'écrivent que si l'éditeur retient la décision dite. Aucune ne dit PILIQI « conforme » aux normes de l'Ordre, que l'étude n'a pas lues.

**Votre cabinet dans PILIQI**

- « Votre cabinet est vérifié à l'Ordre une fois, puis vos clients vous trouvent et vous lient en quelques gestes. »
  - Règle : `cabinets.md`.
- « Vous invitez un client par son SIREN : son espace se crée avec les établissements que vous choisissez, sans courrier ni attente. »
  - Règle : `cabinets.md`, `inscription-et-verification.md`.
- « Chaque dossier a son équipe : un signataire, un chef de mission, et chacun ne voit que ses dossiers. »
  - Règle : `cabinets.md`.
- « Un dossier sans expert-comptable signataire ne valide, ne déclare et ne clôture rien. »
  - Règle : `cabinets.md`.

**Ce que vous voyez de vos clients**

- « Vous lisez les pièces de vos clients sans jamais entrer dans leurs établissements, selon ce que chacun vous ouvre. »
  - Règle : `cabinets.md`, `isolation-et-lectures.md`.
- « Vous tenez la comptabilité de votre client dans PILIQI, depuis son dossier, chaque membre selon son rôle. »
  - Règle : `cabinets.md`, `comptabilite.md`.
- « La clôture et le FEC demandent toujours le code de votre double authentification. »
  - Règle : `connexion-et-securite.md`, `comptabilite.md`.
- « [Conditionnel Q13.1 a] Vous télétransmettez la déclaration de TVA de votre client dès son accord, sans quitter PILIQI. »
  - Règle : `charges-et-tva.md` ; D2.

**Pour le chef d'entreprise**

- « Que son cabinet ait ou non son espace dans PILIQI, votre expert-comptable a les mêmes droits sur votre société : ceux que vous lui ouvrez. »
  - Règle : `cabinets.md` (décision de l'éditeur du 12/12/2026).
- « Vous voyez qui travaille sur votre dossier, et la qualité vérifiée de l'expert-comptable qui le signe. »
  - Règle : `isolation-et-lectures.md`.
- « Vous changez de cabinet quand vous voulez : vos pièces, votre comptabilité tenue dans PILIQI et les livrables remis restent chez vous. »
  - Règle : `cabinets.md` ; D3.
