# Étude de complétude · partie 14 : ce que le lien ouvre, lectures du cabinet et de l'expert-comptable déclaré

Faite le 13/12/2026 sur la maquette de la branche `claude/sauvegarde-maquette-cahier` (commit 8f59ac97, lue sans rien modifier), et sur les règles du dépôt au commit fb4ee7f1 (options recommandées des parties 2 à 12 appliquées, `isolation-et-lectures.md` partagé en deux le 13/12/2026, les lectures des cabinets passant dans `isolation-cabinets.md`, la déclaration de TVA dans `declaration-de-tva.md`) :

- les écrans de la partie (`PARTIES-ET-ECRANS.md`), tous de l'espace du cabinet et tous « (d) à moderniser » :
  - « Charges » d'un dossier : 114, 126, 146, 160, 174, 188 (point discuté D19) ;
  - « Ventes et achats » d'un dossier : 145, 159, 173, 187 ;
  - « Stock et occasions » d'un dossier : 151, 165, 179, et ses sous-onglets 197 à 208 (point discuté D23) ;
  - « Télécharger les documents » du cabinet : 214 (point discuté D26) ;
- les images vues : 114, 145, 146, 151, 159, 173, 187, 200, 206 et 214, et 209 et 213 pour les chiffres que la partie leur donne. 126, 160, 174 et 188 sont jugées sur 114 et 146, dont elles sont les jumelles (même fonction `pgCharges(d, r, 'cab')`, autres données) ; 165 et 179 sur 151 ; 197 à 199, 201 à 205, 207 et 208 sur 200 et 206 (même fonction `pgStock(d, r, 'cab')`). Les écrans de la société que l'expert-comptable déclaré ouvre (075, 080, 081, 092, 093, 100, 106, 108) sont lus par leur code et par les études des parties 10 et 11, sans revoir leurs images ;
- leur code, lu par fonction :
  - `maquette/demo/app-compta.js` : `cptAcces`, `cptVoitLesEtablissements`, `piecesDuEtablissement`, `piecesDuClient`, `cptStatuts`, `tVentesAchats`, `cptFiltres`, `cptMois`, `cptJournaux`, `colonnesDuJournal`, `cptMoisParMois`, `cptATraiter`, `A.cptcsv`, `F.cptq`, `A.cptvoir`, `cptRedirige` ;
  - `app-zip.js` (`boutonZip`, `A.cptzip`, l. 340 à 380), `app-fin2.js` (`dosTabs`, `DOSV`, l. 190 à 206), `app-cabr.js` (`autorisationsCab`, `typeActivite`, `etablissementsOuverts`), `app-cabr2.js` (`actionsClient`, `pgChargesClient`, `clientsTelechargeables`, `pgTelechargerCab`), `app-session.js` (rôle `ec`) ;
- `cahier/2` : `partie-03-cabinet-et-dossiers.md` (`liens_cabinet`, `autorisations_cabinet`, `partages_dossier`, `comptes_expert_comptable`, `telechargements_documents`), `partie-04-ventes-et-achats-vus-par-le-cabinet.md` (`suivis_pieces_cabinet`, `questions_pieces`), `journal_audit`, `partie-14-echanges-cabinet-client.md` ; `cahier/4` : LP1, EQ6, EQ15, S12, R173 ;
- les règles, lues en entier : `CLAUDE.md`, `cabinets.md`, `isolation-et-lectures.md`, `isolation-cabinets.md`, `comptabilite.md`, `ecrans.md`, `nouveau-piliqi.md`, `organisation-du-travail.md`, et les lignes changées par les commits a7bf4431, ece8f659 et fb4ee7f1 ; lues par recherche ciblée : `charges-et-tva.md`, `declaration-de-tva.md`, `tva-exigible-et-regimes.md`, `emails-audit-fichiers.md`, `achats-et-stock.md`, `livre-de-police-et-occasion.md`, `facture-electronique.md`, `tableau-de-bord.md`, `developpement.md` (« Vitesse »), `comptes-et-equipe.md`, `connexion-et-securite.md` ;
- les études des parties 3 (F3.4), 10 (C5, M10.45), 11 (F11.7 à F11.9, N11.1 à N11.14), 12 (M12.38, F12.13, C5) et 13 (écrite le 13/12/2026 : D1, D4, M13.43, M13.45, M13.46, F13.3 à F13.5, F13.20, F13.21, C13.1, N13.4, Q13.4 et ses lignes d'isolation), citées sans les refaire.

Les numéros d'écrans sont ceux de la galerie (`PARTIES-ET-ECRANS.md`, liste des 229). Les numéros de ligne des règles sont ceux du commit fb4ee7f1.

Trois décisions de l'éditeur s'appliquent à toute l'étude :

- 10/12/2026 : les écrans de l'espace du cabinet se modernisent, au style des écrans nouveaux, avec toutes leurs fonctionnalités et ce qui leur manque. Ceux de l'espace de la société se gardent tels quels et ne se complètent que de ce qu'une règle exige.
- 12/12/2026, écrite par le commit a7bf4431 : le cabinet lié et l'expert-comptable déclaré ont les mêmes droits sur la société, comptabilité et FEC compris ; seule change la place. Le cabinet lié travaille depuis l'espace de son cabinet, dans le dossier de son client ; l'expert-comptable déclaré travaille dans l'espace de la société, où il voit et fait ce que le cabinet lié voit et fait dans le sien, de la même façon (`cabinets.md`, l. 15). La double authentification est obligatoire pour un compte d'un cabinet, proposée à l'expert-comptable déclaré, exigée des deux pour clôturer et produire le FEC. C'est le fil de l'étude : pour chaque lecture, où le cabinet lié la fait, où l'expert-comptable déclaré la fait, et s'ils voient bien la même chose sous les mêmes huit cases, les mêmes établissements ouverts et les mêmes partages.
- 13/12/2026 : l'éditeur n'est jamais obligé de répondre ; l'option a recommandée de chaque question s'applique sans réponse.

Repères utilisés dans tout le texte :

- M14.1 à M14.37 : manques ;
- D1 et D2 : décisions de droit de cette étude, à numéroter dans `cahier/4` par le coordinateur ; « cahier/4 · LP1 » : une entrée existante ; « F12.13 de l'étude de la partie 12 » : un repère d'une autre étude ;
- Q14.1 à Q14.4 : questions pour l'éditeur ;
- R14.1 à R14.4 : écrans existants de l'espace du cabinet, redessinés ou retirés ; E14.1 à E14.4 : écrans existants de l'espace de la société, gardés et complétés pour l'expert-comptable déclaré ; N14.1 à N14.4 : écrans nouveaux ; F14.1 à F14.13 : défauts ;
- C14.1 à C14.6 : contradictions ;
- [S1] à [S6] : sources (section 8).

« Société » désigne l'entreprise inscrite à PILIQI, « établissement » chacun de ses SIRET ; « client », la société qu'un cabinet suit ; « dossier », sa fiche de travail dans le cabinet. « Comptable » désigne, comme dans `charges-et-tva.md`, le cabinet lié ou l'expert-comptable déclaré. Les images disent encore « magasin » ; le code dit déjà « établissement » (`tVentesAchats` : « Seulement les pièces comptables des établissements ») : les images sont plus anciennes que le code, et le défaut renvoie à F3.4 de l'étude de la partie 3. La partie couvre ce que le lien ou la déclaration ouvre au comptable : les pièces des établissements (« Ventes et achats » et son suivi), le stock et les chiffres, les charges vues du comptable, les lectures de la TVA de la société, les téléchargements, et, pour l'expert-comptable déclaré, la liste de ses pages dans l'espace de la société. Le lien lui-même, l'équipe du cabinet et le tableau de bord du cabinet sont la partie 13 ; les échanges et « Mon cabinet » la partie 15 ; la production, la CA3 préparée et la comptabilité tenue dans le dossier les parties 13 (N13.4), 16 et 17 : l'étude ne les cite que pour ce que la partie 14 leur impose.

## 1. En bref

**Ce que le lien ouvre est l'une des parties les mieux décidées de PILIQI : huit cases, établissements et partages, trois vues de « Ventes et achats », stock et chiffres sans case, et depuis le 12/12/2026 les mêmes droits pour le cabinet lié et l'expert-comptable déclaré, seule la place changeant. Ce qui manque est surtout la place de chaque lecture pour l'un et pour l'autre (trois lectures de la TVA écrites « dans l'espace de la société », où le cabinet lié n'entre pas ; aucune page dessinée pour l'expert-comptable déclaré), les pièces nées du livre de police, ce qui sort de PILIQI quand les droits changent, et des écrans du cabinet qui montrent ce que les règles interdisent (le livre, le registre, la pièce d'identité).**

- **37 manques :** droit 5, besoins des professionnels 9, écrans et états 11, pour le lot du code 12.
- Les plus lourds :
  - la TVA sur la marge, les ventes dans l'Union et l'e-reporting sont écrites « dans l'espace de la société » : le cabinet lié, qui n'y entre pas, n'a aucune place pour les lire ; le crédit de TVA de départ a deux conditions selon que le comptable est lié ou déclaré (M14.17, N14.4, C14.1, C14.2) ;
  - l'expert-comptable déclaré n'a aucune page dessinée : ni « Ventes et achats », que la règle veut en écran neuf, ni accueil (le seul accueil de la société est fait de chiffres clés et de graphiques, qu'il ne voit pas), et la liste fermée de ses pages en oublie quatre (M14.11, M14.15, N14.1, N14.3, C14.6) ;
  - « Stock et occasions » du dossier (15 écrans) montre le livre de police, le registre des objets et la pièce d'identité des vendeurs, interdits au comptable : l'onglet se retire, et ce qu'il avait de permis passe dans « Mois par mois », l'état du stock à une date et le bloc de la marge (R14.3, N14.2, N14.4) ;
  - « Ventes et achats » : journaux qui ne suivent pas ceux de la comptabilité, tickets qu'on n'ouvre pas, encaissements hors du suivi, export et ZIP faits dans le navigateur sans journal d'audit, TVA par taux qui additionne métropole et DOM (F14.2 à F14.8, Q14.1, Q14.2) ;
  - un ZIP préparé reste téléchargeable sept jours même après la fin du lien ou le retrait d'une case (M14.4, D2) ;
  - le contrat de dépôt, le paiement d'un rachat et le règlement d'un déposant n'ont aucune règle de lecture pour le comptable (M14.1 à M14.3, D1) ;
  - le suivi des pièces laisse de côté les encaissements et les règlements du livre, et le retour d'une pièce à « À traiter » n'a ni règle ni historique (M14.8, M14.26 ; la clé vers le lien ou la déclaration est C13.1 de l'étude de la partie 13, précisée : une déclaration est déjà une ligne de `liens_cabinet`) ; aucune table de totaux nouvelle n'est nécessaire, une colonne de plus à `totaux_pieces_lien_mois` suffit (M14.32, « Vitesse »).
- 2 décisions de droit :
  - D1 : le comptable lit chaque pièce d'achat née du livre avec la pièce signée qui la justifie (bon de rachat, contrat de dépôt), jamais avec le numéro de la pièce d'identité, et le paiement d'un rachat ou le règlement d'un déposant sous « Factures d'achat » ; il ne lit jamais le livre ;
  - D2 : les droits se relisent au clic comme à la préparation ; tout retrait rend aussitôt caducs les téléchargements prêts qu'il touche ; chaque téléchargement s'inscrit au journal d'audit du client.
- Compléments de `cahier/4` : LP1 (code pénal lu : aucun texte ne donne au comptable la lecture du registre ; réponse à « Le cabinet doit-il voir l'identité du vendeur ? » : non), EQ6 (ordonnance, art. 21 lu).
- 4 questions pour l'éditeur, avec mon choix par défaut :
  - Q14.1 : quatre journaux qui suivent ceux de la comptabilité (Ventes, Achats, Encaissements par mode, Clôtures de caisse), chaque ligne avec son code de journal (a) ;
  - Q14.2 : export au choix en CSV pour tableur français ou en XLSX, mêmes colonnes, sans formule (a) ;
  - Q14.3 : le suivi et les questions restent sur leur lien ou leur déclaration ; au rattachement ils continuent, un nouveau cabinet repart de pièces « À traiter » (a) ;
  - Q14.4 : une page « Bonjour » de l'expert-comptable déclaré, faite de son « À faire » et des chiffres que voit le tableau de bord du cabinet, sans chiffre clé ni graphique (a).
- Écrans : 4 entrées pour les 26 écrans de la partie (R14.1 « Ventes et achats » : 145, 159, 173, 187 ; R14.2 « Charges » : 114, 126, 146, 160, 174, 188 ; R14.3 « Stock et occasions » : 151, 165, 179, 197 à 208, retiré ; R14.4 « Télécharger les documents » : 214) ; 4 entrées pour les écrans de la société gardés et complétés pour l'expert-comptable déclaré (E14.1 : 080 ; E14.2 : 081 ; E14.3 : 108 ; E14.4 : 092, 093, 100, 106) ; 4 écrans nouveaux (N14.1 « Ventes et achats » de l'espace de la société, N14.2 « État du stock à une date » d'un client, N14.3 accueil et menu de l'expert-comptable déclaré, N14.4 TVA sur la marge, ventes dans l'Union et e-reporting lues par le comptable) ; 10 images de la partie vues (114, 145, 146, 151, 159, 173, 187, 200, 206, 214), les 16 autres jugées sur leur jumelle.
- 13 défauts, dont le bandeau « Écran proposé » (F14.1), les tickets qu'on n'ouvre pas (F14.2), l'export et le ZIP faits dans le navigateur (F14.3, F14.4), le 2,1 % de métropole et des DOM additionnés (F14.8), les types de charge montrés au cabinet (F14.9), l'onglet « Ventes et achats » absent chez deux clients et « Charges » réservé à l'IS (F14.11, F14.12), le téléchargement ouvert à l'assistant et à la consultation (F14.13) ; repris sans être comptés : F3.4, F11.7 à F11.9, F12.13, F13.3, F13.20, F13.21.
- 6 contradictions : le crédit de TVA, l. 102 contre l. 103 (C14.1) ; trois lectures de la TVA placées « dans l'espace de la société » pour le cabinet lié (C14.2) ; « ni de la marge » de M12.38 contre la règle (C14.3) ; un onglet « Stock et chiffres » que rien ne décide (C14.4) ; 214 et 064, un écran, deux états (C14.5) ; la liste fermée des pages de l'expert-comptable déclaré (C14.6).
- Pages légales : PC14.1, PC14.2, CG14.1 à CG14.3. Lignes d'isolation : trois dans `isolation-cabinets.md`, un complément de sa l. 45, une ligne et quatre corrections dans `isolation-et-lectures.md` (section 6).
- Ce qui reste incertain :
  - les art. 25 et 28 du RGPD ne sont lus qu'en résumé ; le décret n° 2012-432, les arrêtés pris pour R. 321-8 du code pénal et le BOFiP du FEC ne sont pas lus (Légifrance refuse la lecture automatique) ;
  - l'ordonnance n° 45-2138 est lue dans sa version en vigueur au 10/01/2022 : une modification plus récente n'est pas vérifiée ;
  - le point de départ des dix ans de L. 123-22 pour un bon de rachat dont l'identité s'efface au bout de dix ans (D1, M14.3) est retenu sans texte qui le tranche ;
  - les noms des totaux de la marge, de l'Union et de l'e-reporting viennent des parties 7, 9 et 12, dont les tables ne sont pas encore nommées partout (M14.31) ;
  - 16 images de la partie ne sont jugées que sur leur jumelle, et les écrans de la société (080, 081, 092, 093, 100, 106, 108) ne sont pas revus en image, seulement par leurs études.

## 2. Ce qui est complet

### 2.1 Où chacun lit : le cabinet lié et l'expert-comptable déclaré, lecture par lecture

La règle du 12/12/2026 demande que les deux voient la même chose ; ce tableau dit, pour chaque lecture, la place de l'un et de l'autre, la condition qui vaut pour les deux, la règle, ce que la maquette montre et l'écart. « EC » désigne l'expert-comptable déclaré. Les rôles du cabinet sont ceux de `cabinets.md`, l. 110 à 116 ; chaque rôle a les droits de ceux qui le suivent (l. 103).

| Lecture | Cabinet lié : où, et quels rôles | EC : où | Condition commune | Règle | Maquette aujourd'hui | Écart |
|---|---|---|---|---|---|---|
| Pièces des établissements, trois vues (« Journaux », « Mois par mois », « Suivi des pièces ») | Dossier, onglet « Ventes et achats » ; signataire, chef de mission, collaborateur comptable, assistant, consultation | Page « Ventes et achats » de l'espace de la société ; chaque personne déclarée | Case de chaque journal ; établissements ouverts (tous, ou la sélection) | `cabinets.md`, l. 17 à 28 ; `isolation-cabinets.md`, l. 23 ; `isolation-et-lectures.md`, l. 76 | Cabinet : 145, 159, 173, 187. EC : rien (le rôle `ec` n'a aucun droit, aucun compte de démonstration ne l'a) | EC sans page (M14.15, N14.1) ; deux clients liés sans onglet (F14.11) |
| Marquer une pièce « Traitée » | Collaborateur comptable, chef de mission, signataire | Chaque personne déclarée | Pièce lisible | `cabinets.md`, l. 24, 112 | Cabinet : oui (`cptATraiter`, « Marquer traitées ») | Table réservée au cabinet (M14.26, C13.1 de l'étude de la partie 13) ; revenir en arrière, réponses, pièce tardive : rien n'est dit (M14.8) |
| Poser une question au client sur une pièce | Les mêmes et l'assistant | Chaque personne déclarée | Pièce lisible ; répond tout compte de la société qui voit la pièce | `cabinets.md`, l. 24, 27, 113 | Cabinet : oui (`F.cptq`) | Comme ci-dessus |
| Export CSV d'un journal | Les rôles qui lisent les pièces | Chaque personne déclarée | Case du journal ; inscrit au journal d'audit du client | `cabinets.md`, l. 24, 32 | Fait dans le navigateur, sans journal d'audit (F14.3) | Format non écrit (M14.7, Q14.2) |
| ZIP du mois d'un journal | Propriétaire, signataire, chef de mission, collaborateur comptable | Chaque personne déclarée | Case « Documents : télécharger les documents par période » | `cabinets.md`, l. 25, 116 ; `emails-audit-fichiers.md`, l. 60 ; `isolation-et-lectures.md`, l. 91 et 92 | ZIP fait aussitôt (F14.4) | Lien de 7 jours après la fin des droits (M14.4, D2) |
| Stock de chaque établissement ouvert (quantités et valeur à toute date) | « Ventes et achats » du dossier, sans case | « Ventes et achats » de la société, « le même stock » | Établissements ouverts | `cabinets.md`, l. 20 ; `isolation-cabinets.md`, l. 23 ; `isolation-et-lectures.md`, l. 76 | Rien ; « Stock et occasions » montre le registre et le livre (F12.13) | M14.16, N14.2 |
| Chiffres du client par mois et par année (ventes, achats, charges, TVA, stock) | « Mois par mois », sans case | Même vue | Établissements ouverts | Mêmes lignes | Par mois seulement, relu dans les pièces (F14.5) | Année absente (M14.10) |
| Charges | Dossier, onglet « Charges » ; collaborateur comptable, chef de mission, signataire valident ; assistant saisit ; consultation lit ; propriétaire lit | Page « Charges » (080) | Case « Charges : voir, ajouter, saisir et valider » ; établissements ouverts et « Toute la société » | `charges-et-tva.md`, l. 12, 19, 20 ; `isolation-et-lectures.md`, l. 97 et 98 | Cabinet : 114, 126, 146, 160, 174, 188. EC : 080 existe, sans compte qui l'ouvre | Types de charge montrés au cabinet (F14.9) ; « votre tableau de bord » (F14.10) ; onglet absent hors IS (F14.12) |
| « N charges à valider » | Tableau de bord du cabinet, colonne « Charges » | En tête de la page des charges | Case « Charges » | `charges-et-tva.md`, l. 48 | 209 ; 080 sans l'en-tête de l'EC | M13.45 de l'étude de la partie 13 ; E14.1 |
| Crédit de TVA de départ | Page du dossier et onglet « TVA », et au tableau de bord le seul fait qu'il attend | Haut de la page TVA | Pour le cabinet : case « Charges » ; pour l'EC : aucune | `isolation-et-lectures.md`, l. 102 et 103 ; `declaration-de-tva.md`, l. 15 à 20 | 209 ; 146 (bloc du report) | Asymétrie (C14.1) |
| Page TVA de la société, TVA de la période | Dossier, onglet « TVA » (partie 17) | Page « TVA » (081) | « Qui voit la TVA de la société » | `declaration-de-tva.md`, l. 22 ; `charges-et-tva.md`, l. 114 | 150, 164… (partie 17) ; 081 | Condition non définie pour un comptable (M14.12) |
| CA3 | Préparée, validée, télétransmise dans le dossier (partie 17) | Notée, avec la double authentification | — | `cabinets.md`, l. 16 ; `declaration-de-tva.md`, l. 26, 35 et 36 | Partie 17 | Différence voulue par la règle : la télétransmission n'existe qu'avec un cabinet lié |
| TVA sur la marge par mois et par taux, sans objet | Aucune place écrite | « Dans l'espace de la société, pour qui y voit la TVA » : page non dite (079 est une page du livre, que l'EC n'ouvre pas) | Établissements dans un territoire de la TVA | `isolation-et-lectures.md`, l. 78 | 200, 204, 208 dans « Stock et occasions » du cabinet | C14.2, C14.3, N14.4 |
| Ventes dans l'Union du mois | « Dans l'espace de la société » : impossible pour un compte du cabinet | Page « Ventes dans l'Union » de la société | Déclaration ou lien sur tous les établissements | `isolation-et-lectures.md`, l. 74 | Rien | C14.2, N14.4 |
| Journées et périodes d'e-reporting | Comme ci-dessus | Page de la société | Comme ci-dessus | `isolation-et-lectures.md`, l. 81 | Rien | C14.2, N14.4 |
| Banque | Dossier, onglet « Banque » ; rôles comptables | Page « Banque » (092) | Partage « banque en lecture seule » ; relevés importés | `isolation-et-lectures.md`, l. 85 ; `isolation-cabinets.md`, l. 24 ; `comptabilite.md` (« Banque ») | Cabinet : 147 et suivants, banque propre au cabinet (partie 16, N13.4) | Partie 16 |
| Justificatifs déposés, factures électroniques reçues | Dossier, rôles comptables (« Pièces », D18, partie 16) | Les pages où la société les tient | Partage correspondant | `cabinets.md`, l. 29 ; `isolation-cabinets.md`, l. 24 | Parties 15 et 16 | Hors de la partie |
| Paie, juridique | Gestionnaire de paie, juriste, signataire | Les pages où la société les tient | Partage correspondant | Mêmes lignes | Partie 18 | Hors de la partie |
| Comptabilité de la société, FEC | Dossier (N13.4), selon les rôles | Page « Comptabilité » (093, N11.1 à N11.14) | Tous les établissements, sept cases, banque (`comptabilite.md`, l. 19) ; double authentification pour clôturer et produire le FEC | `comptabilite.md`, l. 13, 18 à 20 ; `isolation-cabinets.md`, l. 25 | Partie 13 (N13.4) et partie 11 | Hors de la partie, sauf l'accès de l'EC (N14.3) |
| Téléchargement des documents par période | Espace du cabinet, « Télécharger les documents » (214) ; propriétaire, signataire, chef de mission, collaborateur comptable | Page « Télécharger les documents » (108), établissements de la déclaration | Case « Documents » | `isolation-et-lectures.md`, l. 89 à 92 ; `cabinets.md`, l. 116 | 214 ouvert sans regarder le rôle (F14.13) ; 108 sans EC | R14.4, E14.3, D2 |
| Identité légale, type d'activité, réglages fiscaux communs | Dossier, « Fiche » (partie 13) | 100 et 106, en lecture seule | — | `isolation-cabinets.md`, l. 20 ; `cabinets.md`, l. 82 | 112, 124… ; 100, 106 | E14.4 |
| Réglage fiscal signalé | Fil et « À faire » du dossier, pour qui prépare la TVA | « À faire » de l'EC | — | `cabinets.md`, l. 74 ; `isolation-cabinets.md`, l. 47 | Rien | L'EC n'a pas d'« À faire » (M14.11, N14.3) |
| Factures à encaisser (nombre, restant dû, retard) | Tableau de bord du cabinet | Rien d'écrit | Case « Factures » | `isolation-cabinets.md`, l. 22 | 209 | M14.11, N14.3 |
| Chiffres clés et graphiques du tableau de bord du client | Jamais | Jamais | — | `cabinets.md`, l. 23 ; `isolation-et-lectures.md`, l. 95 | « Graphiques » dans la fiche d'un client (F13.21) ; 075, seul accueil de la société, en est fait | M14.11 |
| Livre de police, registre des objets, pièce d'identité du vendeur | Jamais | Jamais | — | `cabinets.md`, l. 21 ; `isolation-et-lectures.md`, l. 80 ; `livre-de-police-et-occasion.md` (« Lecture du livre ») | 151, 197 à 208 | F12.13 de l'étude de la partie 12 ; R14.3 |

Sur toutes les lectures, les deux voient la même chose sous les mêmes conditions, hors la CA3 (écart voulu), le crédit de TVA (C14.1) et les trois lectures de TVA que les règles placent « dans l'espace de la société » sans place pour le cabinet lié (C14.2).

### 2.2 Ce qui est décidé et dessiné

| Point | Où c'est décidé | Où c'est dessiné | Conformité |
|---|---|---|---|
| Aucun compte d'un cabinet ni de l'expert-comptable déclaré n'ouvre un établissement d'un client ; le serveur le refuse | `cabinets.md`, l. 15 et 17 ; `charges-et-tva.md`, l. 12 | `cptRedirige` renvoie vers « Ventes et achats » | Conforme ; `A.cabetab` ouvre encore un établissement (F13.20) |
| Huit cases, référentiel fermé, toutes cochées sauf le téléchargement | `cabinets.md`, l. 18 | `cptAcces`, note « Non accordé par le client : … » | Conforme dans le code ; les images sont plus anciennes |
| Un nom n'apparaît que tel qu'il est écrit sur la pièce ; ni fiche, ni devis, ni registre de la caisse | `cabinets.md`, l. 19 ; `isolation-cabinets.md`, l. 23 | 145 et suivants (« Nom sur la pièce ») | Conforme |
| Trois vues, trois états d'une pièce | `cabinets.md`, l. 24 | 145 (onglets « Journaux », « Mois par mois », « Suivi des pièces ») ; `cptStatuts` | Conforme, hors les encaissements laissés hors du suivi (F14.7) |
| Rachat lu sous « Factures d'achat », avec son bon signé, sans numéro de pièce d'identité ; alerte seulement si le bon manque ou si une correction touche une ligne traitée | `cabinets.md`, l. 21, 25, 26 ; cahier/4 · LP1 | `pdfDuBonDeRachat` ; colonne « Pièce jointe » des achats | Conforme dans « Ventes et achats » ; non conforme dans « Stock et occasions » (F12.13) |
| La facture d'achat d'un rachat à un entrepreneur individuel ou à une personne morale reste sa pièce du prix | `livre-de-police-et-occasion.md` (qualité de la personne qui vend, option recommandée du 13/12/2026) | — | Rien à dessiner : une facture d'achat comme une autre |
| Les questions se répondent par tout compte de la société qui voit la pièce | `cabinets.md`, l. 27 | `F.cptq` prévient la société | Conforme ; la réponse est la partie 15 |
| Charges : mêmes droits, même page pour le cabinet et l'EC, partage des gestes selon les rôles, circuit, renvoi avec un mot | `charges-et-tva.md`, l. 12 à 48 | 114 et suivants | En partie : F14.9, F14.10, F14.12 |
| Téléchargement : calendrier, types, raccourci « Exercice en cours », préparation en arrière-plan, lien de 7 jours, apostrophe devant une formule, journal d'audit | `emails-audit-fichiers.md`, l. 45 à 66 | 214 | En partie : F11.7 à F11.9 de l'étude de la partie 11 (repris), F14.13 |
| Ni chiffres clés ni graphiques au comptable | `cabinets.md`, l. 23 | 209 sans graphique | En partie : F13.21 de l'étude de la partie 13 |
| Le livre de police ne se lit jamais par le cabinet lié ni par l'expert-comptable déclaré | `livre-de-police-et-occasion.md` (« Lecture du livre », 13/12/2026) ; `isolation-et-lectures.md`, l. 80 | 151, 197 à 208 le montrent | Non conforme : F12.13 ; textes de loi lus, complément de cahier/4 · LP1 (section 4) |
| Chaque export s'inscrit au journal d'audit du client, au nom du compte du cabinet ; la table l'accepte | `cabinets.md`, l. 24 ; `cahier/2`, `journal_audit` (déclencheur `journal_audit_auteur_de_la_societe_ou_de_son_cabinet`) | — | Conforme dans le cahier 2 ; absent du code (F14.3) |
| Au rattachement d'une déclaration à son cabinet, le travail de l'EC (comptabilité, charges, déclarations de TVA) se copie dans le dossier | `cabinets.md`, l. 89 ; `isolation-cabinets.md`, l. 45 | — | Conforme, hors le suivi des pièces et les questions (M14.9, Q14.3) |

## 3. Ce qui manque

Chaque manque dit ce qui n'est ni décidé ni dessiné, puis où il se règle (→).

### 3.1 Droit

- **M14.1 · Le contrat de dépôt lu par le comptable.** À la vente d'un objet en dépôt, PILIQI crée la facture d'achat « Créée par le dépôt-vente », au nom du déposant (`livre-de-police-et-occasion.md`, l. 81). Le comptable la lit sous « Factures d'achat ». Sa pièce est le contrat de dépôt, signé et « joint à la ligne comme le bon de rachat » (l. 80). Mais seule la règle du bon de rachat écarte le numéro de la pièce d'identité (l. 41 ; `cabinets.md`, l. 21 et 25). Le contrat reprend l'identité du déposant inscrite au livre (code pénal, R. 321-3, 1° [S2]). Rien ne dit ce que le comptable en lit. → D1.
- **M14.2 · Le règlement d'un rachat et d'un déposant n'a pas de case.** Le paiement d'un rachat et le règlement d'un déposant se notent avec leur mode, leur date et leur référence, et en espèces sortent de la caisse (`livre-de-police-et-occasion.md`, l. 53 et 83). Le prix et le mode de règlement figurent au registre (code pénal, R. 321-5, 1° [S2]). La case « Paiements : voir » vise les paiements des clients (`cabinets.md`, l. 18), et `suivis_pieces_cabinet` n'a pas de colonne pour eux. Le comptable en a besoin pour justifier la sortie de la caisse et solder le fournisseur. → D1.
- **M14.3 · Le bon de rachat après l'effacement de l'identité.** L'identité du vendeur s'efface de la ligne du livre dix ans après son inscription (`livre-de-police-et-occasion.md`, l. 45 ; code pénal, R. 321-6-1 : « dix ans à compter de leur enregistrement » [S2]). Le bon de rachat signé, joint à la pièce d'achat, porte le nom et le domicile du vendeur. Pièce justificative, il se garde dix ans (C. com., L. 123-22 [S3]), compté en pratique depuis la clôture de l'exercice. Il peut donc devoir durer jusqu'à un an de plus que l'identité de la ligne. Aucune règle ne dit si le bon s'efface avec elle. → D1.
- **M14.4 · Ce qui sort de PILIQI quand les droits changent.** Un ZIP préparé donne un lien valable 7 jours (`emails-audit-fichiers.md`, l. 60). Rien ne dit ce que devient ce lien si, avant le clic, le lien ou la déclaration prend fin, si la case « Documents » ou un établissement est retiré, ou si le compte est suspendu. La règle « chacun ne reçoit que les documents qu'il peut voir » (l. 62) se lit à la préparation, pas au clic. Le RGPD veut des données limitées au nécessaire (art. 5, 1, c [S5]) et un sous-traitant qui n'agit que sur instruction documentée du responsable (art. 28, 3, a [S5]) ; PILIQI est le sous-traitant de la société (D4 de l'étude de la partie 13). Le retrait d'une case est une instruction nouvelle. → D2.
- **M14.5 · Un export de « Ventes et achats » n'est pas un FEC.** Le FEC est la copie des fichiers des écritures comptables que le contribuable remet au contrôle (LPF, L. 47 A, I [S4]), et PILIQI ne le produit que depuis la comptabilité (`comptabilite.md`, l. 13 ; `emails-audit-fichiers.md`, l. 50). L'export de gestion de la « Tenue hors de PILIQI » se fait déjà « sans le nom légal d'un FEC » (`comptabilite.md`, l. 17). Rien ne le dit pour les CSV des journaux de « Ventes et achats », qu'un expert-comptable importera dans son logiciel. → R14.1, N14.1 : nom de fichier `ventes-AAAA-MM-<code de l'établissement>.csv` (ou `achats`, `encaissements`, `clotures`), jamais « FEC », et une première ligne de colonnes nommées en français.

### 3.2 Besoins des professionnels

Quatre lecteurs : l'expert-comptable inscrit qui signe, le membre du cabinet qui traite les pièces, l'expert-comptable déclaré qui n'utilise pas PILIQI pour son cabinet, et le chef d'entreprise qui règle les accès.

- **M14.6 · Les journaux de « Ventes et achats » ne sont pas ceux de la comptabilité.** La comptabilité de PILIQI tient par établissement `VT` (ventes), `AC` (achats) et une caisse par mode (`CA-ESP`, `CA-CB`, …), et, pour la société, `CH` (charges) (`comptabilite.md`, l. 44). « Ventes et achats » montre cinq onglets : Ventes, Achats, Avoirs, Encaissements, Clôtures de caisse (`JOURNAUX_CPT`). « Avoirs » mêle les avoirs des clients et ceux des fournisseurs (`colonnesDuJournal`), et « Encaissements » ne sépare pas les modes. L'expert-comptable qui saisit dans son propre logiciel importe un journal à la fois : un CSV qui mêle ventes et achats ne s'importe pas tel quel. → Q14.1.
- **M14.7 · Le format des exports n'est écrit nulle part.** `cabinets.md` dit « export CSV de chaque journal » (l. 24) ; `emails-audit-fichiers.md` veut que les listes s'exportent en CSV et en XLSX (l. 65), avec l'apostrophe devant une formule (l. 66). Rien ne fixe le séparateur, l'encodage, les décimales, le format des dates, les colonnes, ni la présence du code du journal et de l'établissement. Le CSV de la maquette (`A.cptcsv`) met un point-virgule, sans apostrophe ni journal d'audit (F14.3). → Q14.2.
- **M14.8 · Le suivi d'une pièce ne dit pas tout son chemin.** La règle donne trois états et deux gestes (« Traitée », question) (`cabinets.md`, l. 24) ; les rôles disent qui les fait (l. 112 et 113). Restent à écrire :
  - revenir de « Traitée » à « À traiter » (une erreur de clic), par qui peut marquer, inscrit au journal du suivi ;
  - ce que fait la réponse du client : la pièce reste « Question » jusqu'à ce que le comptable la marque « Traitée » ou repose une question ; la réponse se signale dans l'« À faire » de qui a posé la question ;
  - une pièce qui arrive dans un mois déjà tout traité (facture d'achat validée en retard, avoir sur une facture traitée, clôture d'un jour oublié) : elle naît « À traiter », et l'« À faire » du comptable le dit (« 2 pièces nouvelles en octobre 2027, mois déjà traité ») ;
  - une mention de correction sur un rachat déjà traité, une pièce jointe ajoutée ensuite à une facture d'achat : la pièce repasse « À traiter » (la règle ne le dit que pour l'alerte du rachat, l. 26) ;
  - le suivi ne change jamais la pièce, et la société ne le voit que par la vue miroir (partie 15).
  → R14.1, N14.1, section 6 (messages), M14.26.
- **M14.9 · Le suivi et les questions quand le comptable change.** À son rattachement, la déclaration « devient d'elle-même son lien » (`cabinets.md`, l. 86), et le dossier reçoit une copie du travail de l'expert-comptable déclaré : comptabilité, charges, déclarations de TVA (l. 89 ; `isolation-cabinets.md`, l. 45). Le suivi des pièces et les questions n'y sont pas. Rien ne dit non plus ce qu'ils deviennent quand la société lie un autre cabinet ou met fin au lien. Un nouveau comptable qui reçoit tout « À traiter » reprend des mois déjà faits ; un suivi transmis à un autre cabinet lui montre le travail d'un confrère. → Q14.3.
- **M14.10 · Les chiffres « par année » n'ont pas de vue.** La règle ouvre les chiffres du client « par mois et par année » (`cabinets.md`, l. 20) ; « Mois par mois » ne montre qu'un mois (`cptMoisParMois`). L'expert-comptable raisonne par exercice, qui n'est pas toujours l'année civile (`emails-audit-fichiers.md`, l. 46, raccourci « Exercice en cours »). Proposition : dans « Mois par mois », un choix « Mois » ou « Exercice » ; l'exercice montre ses mois en lignes et son total, l'exercice en cours s'arrêtant au mois en cours. → R14.1, N14.1.
- **M14.11 · L'expert-comptable déclaré n'a ni accueil ni « À faire ».** Les règles lui donnent un « À faire » (`cabinets.md`, l. 74 : réglage fiscal signalé ; `charges-et-tva.md`, l. 48 : « N charges à valider » en tête de la page des charges ; `declaration-de-tva.md`, l. 20 : crédit de départ à vérifier en haut de la page TVA). Elles lui interdisent les chiffres clés et les graphiques (`cabinets.md`, l. 23). Or le seul accueil de la société, 075 « Bonjour », est fait de chiffres clés et de graphiques. Le cabinet lié, lui, a un tableau de bord par client (factures à encaisser, charges à valider, crédit à vérifier, part traitée du mois : `isolation-cabinets.md`, l. 22, et lignes de l'étude de la partie 13). Pour voir « la même chose », l'expert-comptable déclaré a besoin de ces mêmes chiffres pour la seule société qui le déclare. → N14.3, Q14.4.
- **M14.12 · « Qui voit la TVA de la société » n'est pas défini pour un comptable.** La page TVA se montre « au comptable » (`declaration-de-tva.md`, l. 22) ; la CA3 se note par « l'expert-comptable déclaré qui voit la TVA de la société » (l. 36) ; « Ventes dans l'Union » et l'e-reporting demandent une déclaration ou un lien sur tous les établissements (`isolation-et-lectures.md`, l. 74 et 81) ; le montant du crédit ne se montre pas « à un comptable à qui il manque un établissement ou les charges » (`declaration-de-tva.md`, l. 16). Proposition, qui réunit ces lignes : un comptable voit la TVA de la société quand son lien ou sa déclaration ouvre tous les établissements, présents et futurs, et la case « Charges » ; sinon, la page TVA montre la TVA de ce qu'il voit, « sans le report du crédit de TVA » (`charges-et-tva.md`, l. 92), et il ne note aucune CA3. → règles à compléter (`declaration-de-tva.md`), E14.2.
- **M14.13 · Le chef d'entreprise ne voit pas ce que voit son comptable.** Il règle les huit cases, les établissements et les partages sur 099 et 103 (partie 13, E13.1 et E13.2). Rien ne lui dit, en clair, ce que ces choix ouvrent (« Votre expert-comptable voit les factures, les paiements… de Paris 11e et Montreuil ; il ne voit jamais vos fiches clients, vos devis ni votre livre de police »). Rien ne dit non plus que fermer une case ferme la comptabilité tenue par lui (`comptabilite.md`, l. 19). Les exports de son comptable sont dans son journal d'audit, sans filtre pour les retrouver. Ce que la partie 14 impose à la partie 13 : sous les cases de 099 et 103, une phrase « Ce que voit votre expert-comptable », tirée des cases cochées ; un avertissement avant de fermer une case dont la comptabilité dépend ; dans 102 « Journal d'audit », un filtre « Exports de mon expert-comptable ». → E13.1 et E13.2 de l'étude de la partie 13.
- **M14.14 · Les alertes du suivi.** Seules sont écrites l'alerte du rachat (`cabinets.md`, l. 26) et « N charges à valider » (`charges-et-tva.md`, l. 48). Le membre qui traite les pièces a besoin, dans son « À faire » : « Réponse de [nom] sur la facture d'achat n° … », « N pièces nouvelles dans un mois déjà traité », « Bon de rachat manquant : rachat n° [numéro d'ordre] ». Elles vont à qui a posé la question ou à l'équipe du dossier dont le rôle marque les pièces ; pour l'expert-comptable déclaré, à ses personnes. Aucune ne nomme un client ou un fournisseur hors de la pièce. → section 6 (messages).

### 3.3 Écrans et états

- **M14.15 · Les pages de l'expert-comptable déclaré ne sont pas dessinées.** `cabinets.md` lui ouvre « Ventes et achats », les charges, la TVA et la comptabilité de la société, ce que ses partages ouvrent, et, en lecture seule, l'identité légale, le type d'activité et les réglages fiscaux communs (l. 82). La page « Ventes et achats » de l'espace de la société est un écran neuf (l. 28). La maquette n'a aucun compte expert-comptable : le rôle `ec` de `app-session.js` a tous ses droits à 0. La liste de la l. 82 est fermée (« n'ouvre de l'espace de la société que ses pages ») et oublie quatre pages que d'autres règles lui ouvrent (C14.6). → N14.1, N14.3, E14.1 à E14.4, C14.6.
- **M14.16 · Le stock à une date n'a pas d'écran pour le comptable.** La règle le lui ouvre sans case (`cabinets.md`, l. 20) et dit qu'il lit l'« État du stock à une date » par cette lecture (`achats-et-stock.md`, l. 69). Aucun écran ne le montre au comptable. « Stock et occasions » (151) montre le registre des objets et le livre, que les règles lui interdisent (F12.13 de l'étude de la partie 12). → N14.2, R14.3.
- **M14.17 · La TVA sur la marge, les ventes dans l'Union et l'e-reporting n'ont pas de place pour le comptable.** Les trois lectures sont écrites « dans l'espace de la société » (`isolation-et-lectures.md`, l. 74, 78, 81) : le cabinet lié n'y entre jamais, et l'expert-comptable déclaré n'a pas de page dite pour la marge (079, « TVA sur marge », est une page de « Stock et occasions », hors de ses pages). Le cabinet lié en a besoin pour préparer la CA3 (marge HT en ligne A1, base de la ligne 08 : 200, « En clair »). → C14.2, C14.3, N14.4.
- **M14.18 · Huit cases fermées.** Le client peut tout décocher (`cabinets.md`, l. 18). Ce qui reste est écrit : le stock et les chiffres, « sans case » (l. 20), et les partages. Ce que montrent alors « Journaux » et « Suivi des pièces » ne l'est pas. Proposition : « Votre client ne vous ouvre aucune pièce. Vous voyez ses chiffres et son stock. » ; « Mois par mois » reste, avec ses chiffres et le stock ; aucun bouton d'export ni de ZIP. → R14.1, N14.1.
- **M14.19 · Une case fermée.** L'onglet du journal reste visible, grisé, avec « Non accordé par [client]. » (le code le dit déjà en une note : « Non accordé par le client : … ») ; ses pièces ne se lisent plus, ni par le lien, ni dans un ZIP prêt (D2). Le suivi et les questions déjà faits se gardent sans se montrer, et reviennent si la case se rouvre. Une question ouverte sur une pièce dont la case se ferme reste lisible par la société, qui peut encore y répondre ; le comptable ne la voit plus. → R14.1, N14.1.
- **M14.20 · Un établissement retiré du lien ou de la déclaration.** Il n'est plus ni listé, ni lu, ni compté (`isolation-cabinets.md`, l. 23). Le filtre des établissements de « Ventes et achats » ne se montre qu'avec au moins deux établissements ouverts (`cptFiltres`, conforme). « Ce client n'ouvre aucun établissement à votre cabinet. » (`tVentesAchats`) ne peut pas arriver : un lien ouvre au moins un établissement (`cabinets.md`). Le message ne sert donc qu'aux deux clients mal saisis de la démonstration (F14.11). → R14.1.
- **M14.21 · Un partage retiré.** La page qu'il ouvre disparaît du dossier ou de la liste des pages de l'expert-comptable déclaré. La comptabilité, qui demande la banque, se ferme avec le message de l'étude de la partie 13 (« Le lien ne vous ouvre pas tout ce que demande la tenue de la comptabilité : [ce qui manque]. »). Rien d'autre n'est à dessiner dans la partie 14.
- **M14.22 · Lien terminé, cabinet qui n'est plus vérifié, société suspendue ou résiliée.**
  - Lien terminé : l'accès s'arrête aussitôt (`cabinets.md`, l. 75) ; le dossier reste, marqué « lien terminé » (`isolation-cabinets.md`, l. 48), sans onglet « Ventes et achats » ni « Charges », les pièces étant des données de la société. Un ZIP prêt ne se télécharge plus (D2).
  - Cabinet qui n'est plus vérifié : les lectures de l'espace du cabinet supposent un cabinet « vérifié et actif » (`isolation-cabinets.md`, l. 18) ; il ne garde que la liste de ses liens actifs, pour y mettre fin (l. 30). Proposition, en tête de chaque dossier : « Votre cabinet n'est plus vérifié : les pièces de vos clients ne se lisent plus. » Il ne doit dire ni pourquoi ni depuis quand, au-delà de ce que dit la page de vérification (partie 2).
  - Société suspendue, résiliée, révoquée ou close : elle ne fait plus que consulter ses charges (`charges-et-tva.md`, l. 46). Rien n'est écrit pour « Ventes et achats ». Proposition : la lecture, le suivi et les questions restent tant que le lien est actif, puisqu'ils ne changent aucune pièce et que le comptable doit encore finir l'exercice ; un bandeau dit l'état de la société, lu par la ligne d'isolation de l'étude de la partie 13.
  → R14.1, R14.2, N14.1.
- **M14.23 · Déclaration retirée, compte de l'expert-comptable déclaré suspendu ou retiré.** Le compte suspendu ou retiré perd aussitôt toutes ses sessions, comme tout compte (`connexion-et-securite.md`, l. 75), et l'écran de connexion ne dit que « Ce compte ne peut pas se connecter. », après un mot de passe juste (l. 28), jamais que la déclaration est retirée. Son suivi et ses questions restent à la société (Q14.3). Rien à dessiner hors des écrans de connexion (partie 2).
- **M14.24 · Exercice clos, mois figé.** Le suivi n'est pas la comptabilité : il ne change aucune écriture. Proposition : un mois figé ou un exercice clos se dit par un bandeau gris (« Exercice 2027 clos le 31/03/2028 ») ; le suivi et les questions restent permis, pour la révision et le dossier de l'exercice suivant. → R14.1, N14.1.
- **M14.25 · Aucune pièce, client nouveau, mois en cours.**
  - Un mois sans pièce : « Aucune pièce dans ce journal pour novembre 2027. » (le code le dit déjà).
  - Le choix du mois va du premier mois d'activité au mois en cours (`cptMois`). Avec plusieurs exercices, il faut un choix de l'exercice et des flèches, plutôt qu'une rangée sans fin de boutons.
  - Un client nouveau : ses pièces d'avant le lien se lisent toutes, la règle ne bornant pas la date (`cabinets.md`, l. 20).
  - Le mois en cours : marqué « en cours », la journée non encore clôturée dite « Journée du JJ/MM pas encore clôturée », sans rien lire de la caisse (`cptMoisParMois` le fait déjà sans lire le registre).
  → R14.1, N14.1.

### 3.4 Pour le lot du code

Principe commun :

- chaque ligne (pièce suivie, question, export, téléchargement) se désigne par son uuid, jamais par son `id` (`isolation-et-lectures.md`) ;
- chaque lecture du comptable se filtre, dans la requête comme dans la politique, par le lien actif ou la déclaration en cours, la case du journal et les établissements ouverts (`isolation-cabinets.md`, l. 23 ; `isolation-et-lectures.md`, l. 76) ; une lecture depuis l'espace du cabinet contourne `SocieteScope` et filtre donc explicitement par (societe_id, lien_id) (protocole, point 2) ;
- une action qui reçoit une pièce déjà chargée (marquer, questionner, exporter) la relit par le lien et la case avant toute écriture (protocole, point 2) ;
- chaque geste (marquer une ou plusieurs pièces, revenir en arrière, poser une question, exporter, préparer un ZIP) porte un jeton unique lié au contenu de la demande et s'inscrit au journal d'audit du client, au nom du compte qui l'a fait (`cabinets.md`, l. 24 ; `cahier/2`, `journal_audit`, qui accepte déjà un compte du cabinet lié) ;
- les chiffres se lisent dans les tables de totaux, jamais dans les documents (`developpement.md`, « Vitesse »).

`cahier/2` décrit le suivi et les questions dans sa partie 4. `suivis_pieces_cabinet` exige un `cabinet_id` non nul et un auteur compte du cabinet ((cabinet_id, traitee_par) → users) ; `questions_pieces` de même pour son auteur. C13.1 de l'étude de la partie 13 demande qu'elles visent « le lien ou la déclaration ». Précision de la partie 14 : une déclaration est déjà une ligne de `liens_cabinet` (état `declare`, `cabinet_id` vide, `siren_cabinet`). La clé (societe_id, lien_id) suffit donc ; seuls l'auteur et `cabinet_id` bloquent.

| Repère | Table ou colonne | Ce qui manque | Isolation | Unicités | Jeton |
|---|---|---|---|---|---|
| M14.26 | `suivis_pieces_cabinet` (à renommer `suivis_pieces_comptable`) et `questions_pieces` | `uuid` ; `cabinet_id` facultatif, rempli pour un lien, vide pour une déclaration ; auteur par une seule des deux clés composées (cabinet_id, auteur_id) → users (societe_id, id) ou (societe_id, auteur_id) → users (societe_id, id), un compte de la société au rôle d'expert-comptable, la base exigeant exactement l'une ; colonnes `rachat_paiement_id` et `reglement_deposant_id` (D1), avec la contrainte `num_nonnulls(...) = 1` étendue ; historique des états en ajout seul (`suivis_pieces_etats` : état, auteur, instant, motif d'un retour à « À traiter ») | `BelongsToSociete` (société cliente) ; lecture filtrée par le lien et les établissements ouverts ; le déclencheur `suivis_pieces_cabinet_lien_actif_et_case_cochee` vaut aussi pour une déclaration en cours | `une_par_piece` gardée, par (lien_id, …) | Marquer, revenir, questionner |
| M14.27 | `liens_cabinet` | Rien de nouveau ; vérifier que le passage de `declare` à `actif` au rattachement garde la même ligne (`cabinets.md`, l. 86 : la déclaration « devient » le lien), sinon Q14.3 demande de reporter le suivi sur la nouvelle ligne dans la même transaction | `BelongsToSociete` | — | — |
| M14.28 | `telechargements_documents` | Droits relus au clic (lien ou déclaration en cours, case « Documents », établissements encore ouverts, compte actif) ; état `expire_par_retrait` ; tâche qui, dans la transaction de la fin du lien, du retrait de la case, d'un établissement ou de la suspension du compte, rend caduques les téléchargements prêts du lien et efface leur fichier ; chaque téléchargement (clic), en plus de la préparation, au journal d'audit du client (D2) | `BelongsToSociete` ; la tâche travaille depuis le contexte de la société, filtrée par elle | — | Préparation |
| M14.29 | Export d'un journal (sans table) | Aucun fichier gardé : l'entrée du journal d'audit du client dit le lien, l'auteur, le journal, les établissements, le mois ou l'exercice, le format et le nombre de lignes, jamais le contenu ; le fichier se construit à la demande, par une requête filtrée et paginée par lots | Journal d'audit de la société cliente | — | Export |
| M14.30 | Lecture du stock | L'« État du stock à une date » d'un établissement ouvert, lu par le lien dans la quantité et la valeur gardées après chaque mouvement (`achats-et-stock.md`, l. 52 et 68), jamais en rejouant le grand livre ; colonnes de la fenêtre de la société (référence, nom, quantité, coût moyen, valeur HT, dernière vente) ; la valeur totale par jour dans `totaux_stock_jour` | Lecture permise à écrire (section 6) ; filtre par (societe_id, etablissement_id) des établissements ouverts | — | — |
| M14.31 | Totaux de la marge, de l'Union et de l'e-reporting | Lus par le lien depuis les totaux que les parties 7, 9 et 12 définissent (totaux du jour de la marge par taux ; totaux par mois des ventes dans l'Union ; totaux du jour de l'e-reporting) ; aucune table nouvelle | Lectures permises à écrire (C14.2) | — | — |
| M14.32 | `totaux_pieces_lien_mois` (M13.43 de l'étude de la partie 13) | Une colonne `sans_fichier` (factures d'achat sans pièce jointe, rachats sans bon signé), pour l'indicateur « À vérifier » de « Mois par mois », au lieu de relire les pièces ; la table, clé (societe_id, lien_id, …), sert aussi à une déclaration | `BelongsToSociete` | Celles de M13.43 | — |
| M14.33 | Index des journaux | Pièces d'un journal lues par établissement et par mois, 50 par page, triées par date puis numéro : index (etablissement_id, date, id) sur `factures`, `avoirs`, `paiements`, `clotures_caisse`, `factures_achat`, `avoirs_fournisseur`, `rachats` ; les tickets lus par leur clôture du jour (index (etablissement_id, cloture_caisse_id)) ; l'en-tête d'un journal lit ses totaux, jamais la somme des lignes de la page | Filtre par (societe_id, etablissement_id) | — | — |
| M14.34 | `app:verifier-isolation` | Ajouter `suivis_pieces_etats` et les colonnes nouvelles de M14.26 ; contrôler qu'aucun suivi ni question d'une déclaration ne cite un compte qui n'est pas de la société, et qu'aucun suivi d'un lien ne cite un compte d'un autre cabinet que celui du lien | — | — | — |
| M14.35 | Tests (protocole, point 3) | Voir la liste sous ce tableau | — | — | — |
| M14.36 | Règles à compléter | `cabinets.md` (suivi : M14.8, Q14.3 ; journaux et format : Q14.1, Q14.2 ; accueil de l'EC : Q14.4) ; `emails-audit-fichiers.md` (D2) ; `livre-de-police-et-occasion.md` (D1) ; `declaration-de-tva.md` (M14.12) ; `isolation-cabinets.md` et `isolation-et-lectures.md` (section 6) ; `cabinets.md`, l. 82 (C14.6) | — | — | — |
| M14.37 | Tailles des fichiers de règles | Le partage que demandait M13.46 de l'étude de la partie 13 est fait (commit fb4ee7f1) : le 13/12/2026, `wc -m` donne 34 112 caractères pour `isolation-et-lectures.md` et 9 955 pour `isolation-cabinets.md`, que les lignes de la section 6 et celles de l'étude de la partie 13 laissent sous 40 000. `cabinets.md` a 37 222 caractères : les lignes de Q14.1 à Q14.4, de M14.8 et de C14.6, ajoutées à celles de l'étude de la partie 13, peuvent le faire passer au-delà de 40 000 ; il se mesure avant d'écrire et se partage s'il le faut (`CLAUDE.md`, « Où sont les règles ») | — | — | — |

Tests ciblés (`tests/Feature/Cabinets`, `tests/Browser`, groupe `concurrence`) :

- cas permis et refusés, pour chaque rôle du dossier et pour l'expert-comptable déclaré : la consultation ne marque ni ne questionne ; l'assistant questionne sans marquer ; l'assistant et la consultation n'ont ni ZIP ni page « Télécharger les documents » ; une personne déclarée marque, questionne et exporte ;
- isolation : une pièce d'un établissement non ouvert, d'un journal dont la case est fermée, d'une autre société, d'un autre client du même cabinet, d'un autre dossier du même membre (« Page introuvable. ») ; une personne déclarée d'une autre société ; un compte d'un autre cabinet ; un compte du cabinet qui demande l'adresse d'un établissement du client (refus du serveur) ; un uuid de pièce d'une autre société dans la demande de suivi ;
- limites : le 50e et le 51e élément d'une page ; un mois de 31 jours et février d'une année bissextile pour le CSV ; le lien de 7 jours à 7 jours moins une seconde et plus une seconde ; un texte qui commence par `=`, `+`, `-` ou `@` dans un CSV et un XLSX ;
- concurrence : deux membres marquent la même pièce en même temps (un seul passage, l'autre relit l'état) ; le client ferme une case pendant qu'un membre exporte ; la fin du lien pendant la préparation d'un ZIP ; un clic sur un ZIP prêt après la fin du lien (refusé) ; une question posée pendant que la case se ferme ; le rattachement d'une déclaration pendant qu'une personne déclarée marque une pièce ;
- navigateur : chaque geste de R14.1, R14.2, R14.4, E14.1 à E14.4 et N14.1 à N14.4 (changer de vue, de mois, d'exercice, d'établissement, de journal sans appeler le serveur quand les données sont déjà là ; marquer ; revenir ; questionner ; exporter ; préparer le ZIP ; ouvrir un ticket depuis sa clôture ; ouvrir l'état du stock à une date).

**Données personnelles que lit le comptable.**

- Ce qu'il lit : le nom d'un client ou d'un fournisseur tel qu'il est écrit sur la pièce (un particulier y figure parfois) ; sur un rachat ou un dépôt, le bon ou le contrat signé (nom, domicile, nature de la pièce d'identité, numéro d'ordre au livre, jamais le numéro de la pièce) ; les libellés de la banque, sous le partage ; les noms des comptes de la société qui répondent aux questions.
- Combien de temps : les pièces sont des données de la société, gardées dix ans (C. com., L. 123-22 [S3] ; `caisse-et-clotures.md`) ; le suivi et les questions, comme le dossier, dix ans ; un ZIP préparé, 7 jours, puis son fichier s'efface ; l'adresse IP des actions sensibles du cabinet, un an (`emails-audit-fichiers.md`).
- Qui le voit : le comptable sous ses cases ; dans le cabinet, les rôles qui lisent les pièces ; jamais un autre client du cabinet.
- Qui en répond : la société, responsable du traitement de ses pièces ; PILIQI, son sous-traitant ; le cabinet, responsable de ce qu'il exporte pour sa mission (D4 de l'étude de la partie 13).

**Vitesse : chaque chiffre de la partie et sa table.** Les chiffres du tableau de bord du cabinet (209) et de la liste des clients (213) sont dans l'étude de la partie 13 (factures à encaisser : `totaux_a_encaisser` ; charges à valider : M13.45 ; part traitée du mois : `totaux_pieces_lien_mois`, M13.43) ; ils ne sont pas repris.

| Chiffre | Écran | Table de totaux | Grain | Mise à jour |
|---|---|---|---|---|
| Ventes HT, TVA collectée par taux et par territoire | « Mois par mois » (R14.1, N14.1), en-tête du journal des ventes | `totaux_ventes_taux_jour` | établissement × jour × taux | émission d'une facture, clôture du jour (tickets), avoir |
| Encaissé, par mode | « Mois par mois », en-tête du journal des encaissements | `totaux_encaissements_jour` | établissement × jour × mode | paiement, contre-passation, remboursement noté |
| Achats HT, TVA déductible | « Mois par mois », en-tête du journal des achats | `totaux_achats_jour` | établissement × jour × taux | validation d'une facture d'achat, d'un avoir fournisseur, d'un rachat, d'une facture du dépôt-vente |
| Charges validées, TVA récupérée, à valider, renvoyées | R14.2, E14.1, « Mois par mois » | Table des charges de la société (C5 et M10.45 de l'étude de la partie 10) | société × établissement ou « Toute la société » × jour × état | saisie, validation, correction, renvoi, avoir d'une charge |
| TVA du mois, réelle et estimée ; écart de TVA | « Mois par mois », R14.2 | `TvaDeLaPeriode`, lue depuis les totaux ci-dessus | société × période | à chaque affichage, depuis les totaux (`tva-exigible-et-regimes.md`) |
| Valeur du stock en fin de mois | « Mois par mois » | `totaux_stock_jour` | établissement × jour | chaque mouvement de stock |
| État du stock à une date (lignes) | N14.2 | Aucune : quantité et valeur gardées après le dernier mouvement de chaque produit à cette date (`achats-et-stock.md`, l. 52) | produit × date | chaque mouvement |
| TVA sur la marge par mois et par taux | N14.4 | Totaux du jour de la marge (partie 12) | établissement × jour × taux | vente d'un objet sur la marge, avoir |
| Ventes dans l'Union du mois | N14.4 | Totaux par mois des ventes dans l'Union (partie 7) | société × mois × numéro de TVA du client | émission, avoir |
| Journées et périodes d'e-reporting | N14.4 | Totaux du jour de l'e-reporting (partie 9) | établissement × jour × catégorie × taux | émission, encaissement d'un service, dépôt |
| Nombre de pièces par journal, part traitée, « À vérifier » | onglets des journaux, « Suivi des pièces », « Mois par mois » | `totaux_pieces_lien_mois` (M13.43), avec la colonne `sans_fichier` (M14.32) | société cliente × lien × établissement × mois × journal | naissance d'une pièce ouverte par une case ; chaque changement de son suivi ; ajout d'une pièce jointe |
| Nombre de documents de la période | 214, E14.3 | Aucune : un compte sur l'index de chaque type, borné à la période et aux établissements, la liste paginée par 50 | — | — |

Aucune table de totaux nouvelle ; une colonne de plus à `totaux_pieces_lien_mois` (M14.32). `cahier/2` n'a encore aucune des tables de totaux de `developpement.md` (déjà relevé par les parties 10, 11 et 13).

## 4. Décisions de droit

Deux décisions, là où aucune règle ne tranche, puis les compléments d'entrées existantes. Chaque texte est prêt à copier dans `cahier/4` ; les numéros définitifs sont ceux que le coordinateur leur donne. Les textes de loi sont lus le 13/12/2026 dans les éditions de codes.droit.org (Légifrance refuse la lecture automatique : réponse 403) et sur le site de la CNIL ; ce qui n'est lu qu'en résumé est dit.

La question de la consigne sur le livre de police (« qui peut le consulter ; l'expert-comptable peut-il le lire ? ») ne demande pas de décision nouvelle : la règle du 13/12/2026 (« Lecture du livre ») l'interdit déjà au cabinet lié et à l'expert-comptable déclaré. Les textes lus la confirment et répondent à la question ouverte de cahier/4 · LP1 : voir son complément plus bas.

### Texte de D1

```markdown
## D1 · Les pièces nées du livre de police, lues par le comptable

**Question.** Le comptable (cabinet lié ou expert-comptable déclaré) lit un rachat sous « Factures d'achat », avec son bon de rachat signé, sans le numéro de la pièce d'identité. Que lit-il de la facture d'achat « Créée par le dépôt-vente » et de son contrat de dépôt, du paiement d'un rachat et du règlement d'un déposant ? Et que devient le bon quand l'identité du vendeur s'efface du livre ?

**Décision de Claude : le comptable lit chaque pièce d'achat née du livre avec la pièce signée qui la justifie, toujours sans le numéro de la pièce d'identité ; il lit le paiement d'un rachat et le règlement d'un déposant sous la case « Factures d'achat » ; le bon et le contrat se gardent comme pièces justificatives tant que la loi comptable le demande, même après l'effacement de l'identité de la ligne du livre.**

**Pourquoi**

- Le registre porte l'identité de qui vend ou dépose, « ainsi que la nature, le numéro et la date de délivrance de la pièce d'identité produite » (code pénal, R. 321-3, 1°), et « le prix d'achat et le mode de règlement de chaque objet » ou, pour un dépôt, « une estimation de la valeur vénale » (R. 321-5, 1°). Ces données servent à identifier les objets et les personnes (art. 321-7) ; aucun texte lu ne les ouvre à l'expert-comptable.
- Les données doivent être « adéquates, pertinentes et limitées à ce qui est nécessaire au regard des finalités pour lesquelles elles sont traitées » (RGPD, art. 5, 1, c). La tenue de la comptabilité demande le prix, le mode et la date du règlement, et une pièce qui les justifie ; elle ne demande pas le numéro d'une pièce d'identité.
- « Les documents comptables et les pièces justificatives sont conservés pendant dix ans » (C. com., L. 123-22). Les pièces des opérations ouvrant droit à déduction se gardent six ans (LPF, L. 102 B, I). Le bon de rachat et le contrat de dépôt sont des pièces justificatives d'un achat à un particulier, qui ne fait pas de facture (cahier/4 · LP1).
- L'identité inscrite au registre informatisé se garde « dix ans à compter de leur enregistrement » (code pénal, R. 321-6-1) : c'est la durée du registre, pas celle de la pièce comptable, qui court en pratique depuis la clôture de l'exercice.

**Ce que PILIQI fait**

1. La facture d'achat « Créée par le dépôt-vente » se lit sous « Factures d'achat », au nom du déposant tel qu'il est écrit, avec son contrat de dépôt signé, qui imprime, comme le bon de rachat, la nature de la pièce et « Relevée au livre de police n° [numéro d'ordre] », jamais son numéro ; le ZIP des achats contient ce contrat.
2. Le paiement d'un rachat et le règlement d'un déposant (montant, mode, date, référence, et pour les espèces la caisse et sa clôture) se lisent sur leur pièce d'achat, sous la même case « Factures d'achat », et se suivent comme une pièce : « À traiter », « Question », « Traitée ». Le document de restitution d'un invendu, sans argent, ne se lit pas.
3. Le comptable est alerté quand le contrat de dépôt signé manque, comme pour le bon de rachat.
4. Quand l'identité du vendeur ou du déposant s'efface de la ligne du livre, le bon ou le contrat signé reste joint à la pièce d'achat jusqu'au terme des dix ans de la pièce comptable, compté depuis la clôture de l'exercice de la pièce ; il s'efface alors avec elle, par la fonction unique des effacements (partie 21) ; jusque-là, il ne se lit que par qui voit la pièce.
5. Règles : `livre-de-police-et-occasion.md` (contrat de dépôt ; effacement de l'identité), `cabinets.md` (« Un rachat au livre de police »), `isolation-cabinets.md` (lecture de la section 6 de l'étude).

**Sources**

- Code pénal, édition de codes.droit.org du 20/11/2026 (dernière modification du 26/08/2026), lu le 13/12/2026 : 321-7, R. 321-3, R. 321-5, R. 321-6-1.
- Code de commerce, édition du 01/12/2026, lu le 13/12/2026 : L. 123-22.
- Livre des procédures fiscales, édition du 27/11/2026, lu le 13/12/2026 : L. 102 B, I.
- Règlement (UE) 2016/679, site de la CNIL, lu le 13/12/2026 : art. 5, 1, c.

**Questions au professionnel**

- Le contrat de dépôt signé suffit-il comme pièce justificative de la somme due au déposant, ou faut-il un reçu du déposant à son règlement ?
- Le point de départ des dix ans de L. 123-22 pour une pièce justificative est-il la clôture de l'exercice, ou la date de la pièce ?

**État.** Décision prise le 13/12/2026 (étude de complétude de la partie 14). Règles à compléter (`livre-de-police-et-occasion.md`, `cabinets.md`, `isolation-cabinets.md`). Base à compléter (M14.26). Pages légales : PC14.1. Réponse d'un professionnel : en attente.
```

### Texte de D2

```markdown
## D2 · Ce que le comptable emporte : droits relus à chaque téléchargement

**Question.** Le comptable exporte des CSV et prépare des ZIP, valables 7 jours. Si le client met fin au lien ou à la déclaration, ferme la case « Documents » ou un établissement, ou suspend le compte, entre la préparation et le clic, le fichier préparé se télécharge-t-il encore ?

**Décision de Claude : non. Les droits se relisent au clic comme à la préparation ; tout retrait rend aussitôt caducs les téléchargements prêts qu'il touche, dont le fichier s'efface ; chaque téléchargement, et pas seulement sa préparation, s'inscrit au journal d'audit du client.**

**Pourquoi**

- PILIQI traite les pièces de la société pour elle : le sous-traitant ne traite les données « que sur instruction documentée du responsable du traitement » (RGPD, art. 28, 3, a, lu en résumé), et, au terme de la prestation, les supprime ou les renvoie (art. 28, 3, g, lu en résumé). Retirer une case ou mettre fin au lien est une instruction nouvelle de la société.
- Les données doivent rester « limitées à ce qui est nécessaire au regard des finalités » (art. 5, 1, c) et ne pas être conservées plus longtemps que nécessaire (art. 5, 1, e) ; un ZIP prêt hors des droits n'a plus de finalité.
- La règle dit déjà que l'accès s'arrête aussitôt à la fin du lien, chaque session le perdant à sa requête suivante (`cabinets.md`), et que chacun ne reçoit que les documents qu'il peut voir (`emails-audit-fichiers.md`).

**Ce que PILIQI fait**

1. Au clic sur un téléchargement prêt, PILIQI relit le lien ou la déclaration, la case « Documents », les établissements ouverts et l'état du compte ; si l'un manque : « Ce téléchargement n'est plus disponible : vos accès ont changé. » ; rien d'autre n'est dit.
2. Dans la transaction de la fin du lien ou de la déclaration, du retrait de la case « Documents » ou d'un établissement, et de la suspension ou du retrait du compte, les téléchargements prêts qu'elle touche passent « Expiré », et leur fichier s'efface par la tâche des fichiers ; un CSV d'un journal, construit à la demande, ne se garde jamais.
3. Le journal d'audit du client inscrit la préparation et chaque téléchargement (qui, quand, quoi, jamais le contenu) ; le propriétaire du client les retrouve par le filtre « Exports de mon expert-comptable » (M14.13).
4. La liste « Vos téléchargements des sept derniers jours » montre un téléchargement expiré avec son état, sans lien.
5. Règles : `emails-audit-fichiers.md` (« Téléchargement des documents par période »), `cabinets.md` (fin du lien).

**Sources**

- Règlement (UE) 2016/679, site de la CNIL, lu le 13/12/2026 : art. 5, 1, c et e, mot pour mot ; art. 28, 3, a et g, en résumé.

**Questions au professionnel**

- Un cabinet qui a déjà téléchargé un ZIP avant la fin du lien peut-il le garder pour son dossier de travail, et combien de temps ?

**État.** Décision prise le 13/12/2026 (étude de complétude de la partie 14). Règles à compléter (`emails-audit-fichiers.md`). Base à compléter (M14.28). Pages légales : PC14.2, CG14.2. Réponse d'un professionnel : en attente.
```

### Complément de cahier/4 · LP1 (à ajouter à l'entrée existante)

- **Ce sur quoi repose la décision, à compléter par :** « Code pénal (édition du 20/11/2026), lu le 13/12/2026. Aucun article ne dit qui consulte le registre d'objets mobiliers d'un établissement : R. 321-7 met les obligations à la charge des dirigeants d'une personne morale ; R. 321-1 dit que le récépissé de la déclaration préalable « doit être présenté à toute réquisition des services de police et de gendarmerie, des services fiscaux, des douanes ainsi que des services de la concurrence, de la consommation et de la répression des fraudes » ; l'article 321-8 punit le fait « de refuser de présenter ce registre à l'autorité compétente » ; R. 321-10 dit le registre « tenu à la disposition » des mêmes services, mais pour les seules manifestations publiques. Aucun texte ne donne de place à l'expert-comptable, ni ne la lui interdit. L'exclusion repose sur la minimisation (RGPD, art. 5, 1, c, lu mot pour mot) : la comptabilité demande le prix et le mode de règlement (R. 321-5, 1°), que le bon de rachat signé porte ; elle ne demande ni l'identité au-delà du nom et du domicile du bon, ni le numéro de la pièce d'identité. »
- **Questions au professionnel, réponse à la troisième question :** « Le cabinet ne voit pas l'identité du vendeur au livre ; il voit le bon de rachat signé, qui porte le nom, le domicile, la nature de la pièce et le numéro d'ordre, jamais le numéro de la pièce (règle du 12/12/2026) ; le livre ne se lit jamais par le cabinet lié ni par l'expert-comptable déclaré (règle du 13/12/2026). La question reste posée pour confirmation. »
- **Ce que PILIQI fait, nouveau point :** « 5. Le contrat de dépôt et le règlement d'un déposant suivent la même règle (D1 de l'étude de la partie 14). »
- **État, à compléter par :** « Complétée le 13/12/2026 (étude de complétude de la partie 14). »

### Complément de cahier/4 · EQ6 (à ajouter à l'entrée existante)

- **Ce sur quoi repose la décision, à compléter par :** « Ordonnance n° 45-2138, art. 21, lu le 13/12/2026 (version en vigueur au 10/01/2022) : « Sous réserve de toute disposition législative contraire, les experts comptables, les salariés mentionnés à l'article 83 ter et à l'article 83 quater, les experts comptables stagiaires et les professionnels ayant été autorisés à exercer partiellement l'activité d'expertise comptable sont tenus au secret professionnel dans les conditions et sous les peines fixées par l'article 226-13 du code pénal. » L'article ne règle pas ce qu'un membre du cabinet voit d'un client : dans PILIQI, c'est l'équipe du dossier et ses rôles (`cabinets.md`), sous les cases du client. Un export CSV ou un ZIP qui sort de PILIQI reste sous le secret du cabinet ; PILIQI l'inscrit au journal d'audit du client (D2 de l'étude de la partie 14). »
- **État, à compléter par :** « Complétée le 13/12/2026 (étude de complétude de la partie 14). »

### Lignes du tableau récapitulatif

```markdown
| D1 | Pièces nées du livre de police, lues par le comptable | Contrat de dépôt lu comme le bon de rachat, sans numéro de pièce ; paiement d'un rachat et règlement d'un déposant sous « Factures d'achat », suivis ; bon et contrat gardés jusqu'au terme de la pièce comptable | `livre-de-police-et-occasion.md`, `cabinets.md`, `isolation-cabinets.md` | Décision prise le 13/12/2026 ; réponse en attente |
| D2 | Ce que le comptable emporte | Droits relus au clic ; retrait qui rend caducs les téléchargements prêts et efface leur fichier ; chaque téléchargement au journal d'audit du client | `emails-audit-fichiers.md`, `cabinets.md` | Décision prise le 13/12/2026 ; réponse en attente |
```

## 5. Questions pour l'éditeur

Quatre choix de produit restent ; l'option a est mon choix par défaut, et s'applique sans réponse (décision de l'éditeur du 13/12/2026). Aucune ne revient sur une décision écrite de l'éditeur : la place de chacun, les huit cases, les trois vues et les mêmes droits sont tranchés par les règles.

### Q14.1 · Les journaux de « Ventes et achats » suivent-ils ceux de la comptabilité ?

**Écran changé.** « Journaux » de « Ventes et achats », dans le dossier (R14.1) et dans l'espace de la société (N14.1) ; l'export CSV de chaque journal.

**Le contexte.**

- La comptabilité de PILIQI tient, par établissement, un journal des ventes `VT`, un journal des achats `AC` et une caisse par mode de paiement (`comptabilite.md`, l. 44).
- La maquette montre cinq onglets : Ventes, Achats, Avoirs (clients et fournisseurs mêlés), Encaissements (tous modes), Clôtures de caisse.
- Un expert-comptable qui n'utilise pas PILIQI pour son cabinet importe dans son logiciel un journal à la fois (M14.6).

**Les options.**

- **a. Recommandée : quatre journaux qui suivent ceux de la comptabilité : « Ventes » (factures, tickets réunis par clôture du jour, avoirs des clients), « Achats » (factures d'achat, rachats, factures du dépôt-vente, avoirs fournisseur), « Encaissements » (un filtre par mode, comme les caisses `CA-…`) et « Clôtures de caisse » ; chaque ligne dit son code de journal (`VT-MTR`, `AC-MTR`, `CA-ESP-MTR`).**
  - Conséquences :
    - un CSV par journal et par mode s'importe tel quel dans un logiciel comptable ;
    - un avoir se lit dans le journal de sa facture, comme en comptabilité ;
    - l'onglet « Avoirs » disparaît ; la case « Avoirs : voir » ouvre les avoirs dans « Ventes », la case « Avoirs fournisseur : voir » dans « Achats » ; un avoir dont la case est fermée ne se montre pas, même si sa facture se montre.
- **b. Les cinq onglets de la maquette, tels quels.**
  - Conséquences : rien à redessiner ; l'onglet « Avoirs » mêle deux journaux comptables, et son CSV doit se couper à la main avant un import.
- **c. Un onglet par code de journal de la comptabilité (`VT-MTR`, `AC-MTR`, `CA-ESP-MTR`, …).**
  - Conséquences : la correspondance la plus exacte ; une rangée d'onglets très longue pour une société de plusieurs établissements, et des codes que le membre qui trie les pièces lit mal.

### Q14.2 · Quel format pour les exports des journaux ?

**Écran changé.** Bouton « Exporter » de chaque journal (R14.1, N14.1).

**Le contexte.**

- La règle demande un CSV par journal (`cabinets.md`, l. 24) ; les listes s'exportent en CSV et en XLSX, avec l'apostrophe devant un texte qui commence comme une formule (`emails-audit-fichiers.md`, l. 65 et 66).
- Rien ne fixe le séparateur, l'encodage, les décimales ni les dates (M14.7).

**Les options.**

- **a. Recommandée : deux formats au choix, CSV pour un tableur français (UTF-8 avec BOM, point-virgule, virgule décimale, dates JJ/MM/AAAA) et XLSX (montants en vrais nombres, aucune formule) ; mêmes colonnes : code du journal, établissement (code et nom), date, numéro de la pièce, nom tel qu'il est écrit sur la pièce, libellé, HT, TVA par taux, TTC, mode (encaissements), état du suivi ; une ligne par pièce, et, pour les ventes au comptoir, une ligne par clôture du jour.**
  - Conséquences :
    - le fichier s'ouvre sans réglage dans un tableur français ; le XLSX évite les erreurs de lecture des nombres ;
    - un logiciel qui attend un autre format demande à l'expert-comptable une mise en forme ; l'export de gestion au format du FEC reste pour la « Tenue hors de PILIQI » (`comptabilite.md`, l. 17).
- **b. Un CSV international seul (virgule, point décimal, dates AAAA-MM-JJ).**
  - Conséquences : lu par tous les logiciels ; un tableur français l'ouvre mal sans import guidé.
- **c. Le CSV de la maquette seul (point-virgule), sans XLSX.**
  - Conséquences : le plus simple ; contraire à `emails-audit-fichiers.md`, qui veut aussi le XLSX pour les listes.

### Q14.3 · Que deviennent le suivi des pièces et les questions quand le comptable change ?

**Écran changé.** « Suivi des pièces » (R14.1, N14.1) ; la fenêtre de confirmation d'un rattachement, d'un nouveau lien ou d'une fin de lien (partie 13, E13.1 et E13.2).

**Le contexte.**

- Au rattachement, la déclaration devient le lien, et le dossier reçoit une copie de la comptabilité, des charges et des déclarations de TVA de l'expert-comptable déclaré (`cabinets.md`, l. 86 et 89), pas son suivi des pièces ni ses questions (M14.9).
- Le suivi est un travail du comptable sur les pièces de la société ; les questions sont des échanges avec la société.

**Les options.**

- **a. Recommandée : le suivi et les questions appartiennent à leur lien ou à leur déclaration. Au rattachement, qui garde la même ligne, ils continuent tels quels, leurs auteurs nommés « [nom], expert-comptable déclaré ». Un nouveau lien avec un autre cabinet part de pièces toutes « À traiter », sauf celles des exercices clos, qui naissent « Traitée » sans auteur, avec « Avant votre lien ». Le suivi d'un lien terminé ne se lit plus par personne ; ses questions et leurs réponses restent lisibles par la société, qui les a reçues.**
  - Conséquences :
    - l'expert-comptable déclaré qui rejoint PILIQI avec son cabinet ne perd rien ;
    - un nouveau cabinet ne voit jamais le travail d'un confrère ; il ne reprend pas les exercices clos ;
    - la société garde ses échanges.
- **b. Le suivi est à la société et passe à chaque nouveau comptable.**
  - Conséquences : le nouveau cabinet sait ce qui est fait ; il voit le travail et les questions d'un autre cabinet, ce que le secret de chacun déconseille.
- **c. Le suivi s'efface à chaque changement.**
  - Conséquences : le plus simple ; au rattachement, l'expert-comptable déclaré reprend tout « À traiter ».

### Q14.4 · Quel accueil pour l'expert-comptable déclaré ?

**Écran changé.** La page qui s'ouvre à la connexion d'une personne déclarée, et son menu (N14.3).

**Le contexte.**

- Le seul accueil de la société, 075 « Bonjour », est fait de chiffres clés et de graphiques, que l'expert-comptable déclaré ne voit jamais (`cabinets.md`, l. 23).
- Les règles lui donnent un « À faire » (réglage fiscal signalé, charges à valider, crédit de départ à vérifier) ; le cabinet lié a un tableau de bord avec, par client, les factures à encaisser, les charges à valider et la part traitée du mois (M14.11).

**Les options.**

- **a. Recommandée : une page « Bonjour » de l'expert-comptable déclaré, au style de 080 et 081 : son « À faire » (pièces à traiter du mois, réponses reçues, charges à valider, crédit de départ à vérifier, CA3 à noter, réglages fiscaux signalés), puis les chiffres du tableau de bord du cabinet pour cette société (factures à encaisser par établissement de la déclaration, part traitée du mois, charges à valider), sans chiffre clé ni graphique ; son menu liste ses seules pages.**
  - Conséquences :
    - il voit ce que voit le cabinet lié pour un client, comme la règle du 12/12/2026 le demande ;
    - une page nouvelle à dessiner et à tester ; des lignes d'isolation (section 6).
- **b. Il arrive directement sur « Ventes et achats », l'« À faire » réparti en tête de chaque page.**
  - Conséquences : rien de nouveau à dessiner ; ses tâches restent éparpillées, et il ne voit pas les factures à encaisser que le cabinet lié voit.
- **c. 075 sans ses chiffres clés ni ses graphiques.**
  - Conséquences : peu de dessin ; une page presque vide, qui ne dit pas ce qu'il a à faire.

## 6. Écrans à redessiner, écrans de la société à compléter, écrans nouveaux et défauts

Les écrans de l'espace du cabinet se modernisent (décision de l'éditeur du 10/12/2026). Chacun garde toutes ses fonctionnalités, reçoit ce qui lui manque et prend le style des écrans nouveaux : celui que `app-cabr.js` et `app-cabr2.js` ont commencé, et que les entrées R13.1 à R13.6 de l'étude de la partie 13 décrivent (`fiPage`, sections `fiSec`, boutons `fiBtn`, fenêtres `fiModal`, tableaux `pg-t` en cartes sur un téléphone, puces d'état, aucun bandeau « Écran proposé »). Chaque entrée montre l'image « Tel qu'il est » (chemin dans `modeles/ecrans/`) à côté de « Ce que je vais faire » (décision de l'éditeur du 13/12/2026). Les écrans de l'espace de la société se gardent tels quels et ne se complètent que de ce qu'une règle exige, dans leur aspect. Les écrans nouveaux de l'espace de la société prennent le style des images acceptées 080 et 081, jamais le style modernisé du cabinet (convention de l'étude de la partie 11).

Accès commun :

- Le cabinet lié : son propriétaire, en lecture, et les membres de l'équipe du dossier selon leurs rôles ; un dossier hors de l'équipe d'un membre répond « Page introuvable. » (`ecrans.md`) ; un cabinet qui n'est plus vérifié et actif ne lit plus rien de ses clients (`isolation-cabinets.md`, l. 18 et 30).
- L'expert-comptable déclaré : chaque personne déclarée, compte de la société au rôle d'expert-comptable, sur ses seules pages (`cabinets.md`, l. 82), sous les huit cases, les établissements et les partages de la déclaration.
- Aucun d'eux n'ouvre le panneau d'un établissement du client ; le serveur le refuse (`cabinets.md`, l. 17).
- Aucun écran ne désigne une ligne par son `id`, seulement par son uuid ; le seul mot employé est « établissement » ; aucun écran ne montre un chiffre clé ni un graphique du tableau de bord du client.

### Écrans de l'espace du cabinet, redessinés ou retirés (4 entrées pour 26 écrans)

**R14.1 · « Ventes et achats » du dossier (145, 159, 173, 187)**

- **Route et partie.** `{"v":"dos","d":"…","t":"vach"}` ; comptes claire, paul, ines, sarah ; partie 14 ; images 145, 159, 173 et 187 vues ; code `tVentesAchats`, `cptJournaux`, `cptMoisParMois`, `cptATraiter`, `A.cptcsv`, `A.cptzip`, `A.cptvoir`, `F.cptq` (app-compta.js, app-zip.js).
- **Images « Tel qu'il est ».** `modeles/ecrans/cabinet/145-lebrun-mobile-ventes-et-achats.webp`, `modeles/ecrans/cabinet/159-mobile-express-ventes-et-achats.webp`, `modeles/ecrans/cabinet/173-troc-multimedia-ventes-et-achats.webp`, `modeles/ecrans/cabinet/187-maison-ferrand-ventes-et-achats.webp`.
- **Tel qu'il est.**
  - Bandeau « Écran proposé par le cahier des charges » ; en-tête du dossier et ses onglets ; trois vues « Journaux », « Mois par mois », « Suivi des pièces » ; « Seulement les pièces comptables des magasins : ni la liste des clients, ni celle des fournisseurs. » (image ; « établissements » dans le code).
  - Choix du mois (trois mois sur l'image), filtre « Tous les magasins / Lyon / Fort-de-France » (187) ; onglets Ventes, Achats, Avoirs, Encaissements, Clôtures de caisse, chacun avec son nombre.
  - Tableau « Date, Pièce, Magasin, Libellé, Nom sur la pièce, HT, TVA, TTC » (la colonne « Magasin » avec plusieurs établissements) ; une ligne par clôture du jour (« 23 tickets au comptoir ») ; total ; « TVA collectée par taux » (20 %, 8,5 %, 5,5 %, 2,1 % additionnés entre Lyon et Fort-de-France sur 187 ; 20 % seulement sur 159).
  - Boutons « Factures du mois (ZIP) », cadenassé sans la case « Documents » (145), et « Exporter (CSV) ».
  - « Mois par mois » (code) : Ventes HT, TVA collectée, Achats HT, TVA déductible, Écart de TVA, Encaissé, et par établissement « À vérifier ». « Suivi des pièces » (code) : À traiter, Question au client, Traitée, sélection multiple, « Marquer traitées », « Poser une question ».
- **Ce qu'il garde.** Les trois vues, les états, la sélection multiple, la question au client, le nom tel qu'il est écrit sur la pièce, la note « ni la liste des clients, ni celle des fournisseurs », le cadenas du ZIP sans la case « Documents », une ligne par clôture du jour pour les tickets, le choix du mois et de l'établissement, la fenêtre de lecture d'une pièce.
- **Ce qui lui manque.**
  - Les journaux de Q14.1 a (Ventes, Achats, Encaissements par mode, Clôtures de caisse), chaque ligne avec son code de journal (M14.6).
  - Depuis une clôture du jour, la liste de ses tickets, chacun ouvrable en lecture avec son PDF (F14.2).
  - « Mois par mois » : le choix « Mois » ou « Exercice » (M14.10) ; la TVA collectée par taux et par territoire, et la TVA sur la marge par taux (F14.8) ; la valeur du stock en fin de mois de chaque établissement ouvert, et « Voir l'état du stock à une date » (N14.2) ; les charges validées et à valider du mois (sans case, `cabinets.md`, l. 20) ; « À vérifier » lu dans `totaux_pieces_lien_mois` (M14.32), sans les brouillons d'achat (F14.6).
  - « Suivi des pièces » : les encaissements (F14.7) ; le paiement d'un rachat et le règlement d'un déposant (D1) ; « Remettre à traiter » ; l'état « Réponse reçue » sous « Question » ; les pièces nouvelles d'un mois déjà traité (M14.8).
  - Export : le choix CSV ou XLSX et les colonnes de Q14.2 a ; le nom de fichier qui n'est pas celui d'un FEC (M14.5) ; l'inscription au journal d'audit du client (F14.3).
  - ZIP du mois : la préparation en arrière-plan et le lien de 7 jours (`emails-audit-fichiers.md`, l. 60), pour chaque journal, encaissements et clôtures compris, avec les bons de rachat et les contrats de dépôt (D1) ; le bouton seulement pour le propriétaire, le signataire, le chef de mission et le collaborateur comptable (`cabinets.md`, l. 116) ; les droits relus au clic (D2).
  - Les états de M14.18 à M14.25 (cases fermées, établissement retiré, lien terminé, cabinet qui n'est plus vérifié, société suspendue, exercice clos, mois sans pièce), chacun avec son texte.
- **Ce qui y est faux.** F14.1 à F14.8, F14.11 ; F3.4 de l'étude de la partie 3 (« magasins » sur les images), repris.
- **Ce que je vais faire.**
  1. Retirer le bandeau « Écran proposé » ; écrire « établissements » partout.
  2. Remplacer les cinq onglets par les journaux de Q14.1 a, chacun avec son nombre de pièces du mois, lu dans `totaux_pieces_lien_mois`.
  3. Ajouter, sous chaque ligne de clôture du jour, « Voir les N tickets », qui ouvre la liste et chaque ticket.
  4. Couper « TVA collectée par taux » par territoire (« 2,1 % · métropole » et « 2,1 % · Guadeloupe, Martinique, La Réunion »), et ajouter « Marge à 20 % » quand l'établissement vend sur la marge.
  5. Dans « Mois par mois », ajouter le choix « Mois / Exercice », le stock en fin de mois, les charges, et le lien vers l'état du stock à une date.
  6. Dans « Suivi des pièces », ajouter les encaissements, les règlements du livre, « Remettre à traiter » et « Réponse reçue ».
  7. Remplacer « Exporter (CSV) » par « Exporter » (CSV ou XLSX), et « Factures du mois (ZIP) » par « Préparer le ZIP du mois », qui renvoie à « Vos téléchargements ».
  8. Dessiner les états vides et fermés.
- **Nouveau style.** Trois vues en boutons segmentés ; une barre de filtres (exercice et mois avec flèches, établissement) ; les journaux en onglets à puces de nombre ; le tableau `pg-t`, en cartes sur un téléphone ; la fenêtre d'une pièce en `fiModal`, avec son PDF, son suivi et ses questions.
- **Qui le voit.** Le propriétaire, en lecture ; le signataire, le chef de mission et le collaborateur comptable marquent ; l'assistant questionne sans marquer ; la consultation lit (`cabinets.md`, l. 112 à 114) ; chacun sous les cases et les établissements du lien.

**R14.2 · « Charges » du dossier (114, 126, 146, 160, 174, 188)**

- **Route et partie.** `{"v":"dos","d":"…","t":"charges"}` ; comptes claire, paul, ines, sarah ; partie 14 ; point discuté D19 ; images 114 et 146 vues, 126, 160, 174 et 188 jugées sur elles ; code `pgCharges(d, r, 'cab')`, `pgChargesClient`, `dosTabs` (app-fin2.js).
- **Images « Tel qu'il est ».** `modeles/ecrans/cabinet/114-atelier-morel-charges.webp`, `modeles/ecrans/cabinet/126-hotel-des-tilleuls-charges.webp`, `modeles/ecrans/cabinet/146-lebrun-mobile-charges.webp`, `modeles/ecrans/cabinet/160-mobile-express-charges.webp`, `modeles/ecrans/cabinet/174-troc-multimedia-charges.webp`, `modeles/ecrans/cabinet/188-maison-ferrand-charges.webp`.
- **Tel qu'il est.**
  - Bandeau « Écran proposé » ; tuiles « Charges validées en 2027 », « TVA récupérée », « À valider · Déposées, à vous de valider », « Renvoyées à la société » ; choix de la période, de la vue, de l'établissement (146), « Télécharger ».
  - Boutons « Ajouter une charge », « Types de charge », « Ajouter un type ».
  - « Ce qui est déjà saisi » : tableau type × mois, avec sa légende (pièce sans chiffres, à valider, validée, renvoyée au client, rien de saisi).
  - « Charges de novembre 2027 » : état (« Validée par le cabinet »), type et date, fournisseur et n°, origine (« Plateforme agréée », « Saisie du client · J. Morel », « Saisie du comptable »), TTC, TVA déductible ; « Valider », modifier, renvoyer, supprimer pour une charge à valider, « Corriger » pour une validée ; total du mois.
  - « La TVA du mois · Telle que votre tableau de bord la compte » : collectée, déductible, du mois réelle et estimée ; « TVA du mois après le report du crédit ».
- **Ce qu'il garde.** Tout ce que décide `charges-et-tva.md`, l. 12 à 50 : les tuiles, le tableau type × mois, la liste du mois, le circuit (valider, renvoyer avec un mot, corriger par une extourne, supprimer avant la validation), le téléchargement de l'état des charges, la TVA du mois et le report du crédit quand la TVA compte toute la société.
- **Ce qui lui manque.**
  - Les gestes selon le rôle du membre : l'assistant saisit sans valider, la consultation lit, le propriétaire lit et agit selon le rôle qu'il se donne ; sans signataire valable, aucune validation, avec le bandeau de l'étude de la partie 13 (`charges-et-tva.md`, l. 20).
  - L'onglet pour tout client lié qui ouvre la case « Charges », société à l'impôt sur le revenu comprise (F14.12).
  - « Sans le report du crédit de TVA » au lieu de « TVA du mois après le report du crédit » quand le lien n'ouvre pas tous les établissements des territoires de la TVA (`charges-et-tva.md`, l. 92). Le bloc du crédit de départ n'est pas ici : il est sur la page du dossier et dans l'onglet « TVA » (`declaration-de-tva.md`, l. 15 et 18 ; partie 17).
- **Ce qui y est faux.** F14.1, F14.9, F14.10, F14.12.
- **Ce que je vais faire.**
  1. Retirer le bandeau ; retirer « Types de charge » et « Ajouter un type », réglages de la société que le comptable ne touche pas (`charges-et-tva.md`, l. 29).
  2. Écrire « La TVA du mois, telle que la société la compte » (côté du comptable : « la société », `declaration-de-tva.md`, l. 17).
  3. Montrer les boutons selon le rôle ; ajouter le bandeau « Ce dossier n'a pas de signataire ».
  4. Écrire « Sans le report du crédit de TVA » quand le lien n'ouvre pas tous les établissements.
  5. Donner l'onglet à Dr A. K. (BNC) et à tout client lié avec la case.
- **Nouveau style.** Tuiles en rang ; tableau type × mois avec puces d'état ; liste du mois en `pg-t`, cartes sur un téléphone ; fenêtres « Ajouter une charge », « Renvoyer », « Corriger » en `fiModal`.
- **Qui le voit.** Le propriétaire, en lecture ; le signataire, le chef de mission et le collaborateur comptable valident ; l'assistant saisit ; la consultation lit ; seulement avec la case « Charges : voir, ajouter, saisir et valider » (`isolation-et-lectures.md`, l. 97).

**R14.3 · « Stock et occasions » du dossier (151, 165, 179 et 197 à 208) : retiré**

- **Route et partie.** `{"v":"dos","d":"…","t":"stock"}` et ses sous-onglets `x` = `reg`, `lp`, `dep`, `marge` ; comptes claire, paul, ines, sarah, marc ; partie 14 ; point discuté D23 ; images 151, 200 et 206 vues, les autres jugées sur elles ; code `pgStock(d, r, 'cab')`, `dosTabs` (`SEED.REG[d]`).
- **Images « Tel qu'il est ».** `modeles/ecrans/cabinet/151-lebrun-mobile-stock-et-occasions.webp`, `…/165-mobile-express-stock-et-occasions.webp`, `…/179-troc-multimedia-stock-et-occasions.webp`, et `…/197-mobile-express-stock-et-occasions-registre-des-obj.webp` à `…/208-lebrun-mobile-stock-et-occasions-tva-sur-marge.webp` (dossier `modeles/ecrans/cabinet/`).
- **Tel qu'il est.** « Registre des objets, livre de police et TVA sur marge : les mêmes registres que dans l'espace de la société » ; registre des objets avec leurs IMEI ; livre de police avec l'identité, le domicile et le numéro de la pièce de chaque vendeur, « Présenter le livre », colonne « Contrôle », « 1 rachat sans pièce d'identité… La société a été sollicitée » ; dépôt-vente ; « TVA sur marge par mois » (objets vendus, prix de vente TTC, prix d'achat, marge TTC, TVA sur marge, marge HT) avec l'encadré « TVA sur marge : registre et caisses » et « En clair » (lignes A1, E2 et 08 de la CA3).
- **Verdict.** L'onglet sort de l'espace du cabinet, avec ses douze sous-onglets : le livre, le registre des objets, les dépôts et la pièce d'identité ne se lisent jamais par le comptable (`cabinets.md`, l. 21 ; `livre-de-police-et-occasion.md`, « Lecture du livre » ; F12.13 de l'étude de la partie 12).
- **Ce qui en reste, ailleurs.**
  - La valeur et les quantités du stock : « Mois par mois » de R14.1 et l'état du stock à une date (N14.2).
  - Le tableau « TVA sur marge par mois », sans objet, sans prix d'achat d'un objet, coupé par taux, sans l'encadré « registre et caisses » : le bloc « TVA sur la marge » de N14.4 (C14.3).
  - Les rachats et les dépôts : sous « Achats » de R14.1, avec leur bon ou leur contrat (D1).
- **Ce que je vais faire.** Retirer l'onglet et ses sous-onglets ; montrer l'image « Tel qu'il est » à côté des trois endroits où leur contenu permis se retrouve (R14.1, N14.2, N14.4).

**R14.4 · « Télécharger les documents » du cabinet (214)**

- **Route et partie.** `{"v":"c","t":"dl"}` ; comptes claire, paul, ines, marc ; partie 14 ; point discuté D26 ; image 214 vue ; code `pgTelechargerCab`, `clientsTelechargeables` (app-cabr2.js, l. 269).
- **Image « Tel qu'il est ».** `modeles/ecrans/cabinet/214-telecharger-les-documents.webp`.
- **Tel qu'il est.** Choix du client (« MOBILE EXPRESS (839204517) ») ; raccourcis Ce mois, Mois dernier, Trimestre en cours, Trimestre dernier, Exercice en cours, Exercice précédent ; dates de début et de fin (écrites mois avant jour) ; types, origine des achats, charges validées ou toutes, cases des établissements dont « Toute la société (charges sans magasin) » ; 1 482 documents en tableau « Type, Magasin, Numéro, Date, Tiers, TTC », « Page 1 sur 60 » ; « Pièce manquante » sur des charges ; « PDF (ZIP) » ou « Récapitulatif (CSV) » ; « Vos téléchargements des sept derniers jours ».
- **Ce qu'il garde.** Tout ce que décide `emails-audit-fichiers.md`, l. 45 à 63, et la liste des clients qui accordent la case « Documents ».
- **Ce qui lui manque.**
  - La liste des clients bornée aux dossiers du membre où son rôle télécharge : propriétaire, signataire, chef de mission, collaborateur comptable (F14.13).
  - Le type « État du stock à une date » pour chaque établissement ouvert qui a coché « Revente d'articles » (`emails-audit-fichiers.md`, l. 51 ; `achats-et-stock.md`, l. 69), chez les clients qui accordent la case « Documents » ; chez les autres, le comptable le lit sans case depuis « Mois par mois » (N14.2).
  - Les rachats et les factures du dépôt-vente dans l'origine des achats, avec leur bon ou leur contrat (D1).
  - Un téléchargement expiré par un retrait de droits, avec son état (D2).
- **Ce qui y est faux.** F14.13 ; F11.7 (« Exercice en cours » sur l'année civile), F11.8 (« Pièce manquante » parmi les charges validées) et F11.9 (dates mois avant jour) de l'étude de la partie 11, repris ; F3.4 (« magasin »), repris.
- **Ce que je vais faire.**
  1. Écrire les dates jour avant mois et « établissement » partout ; borner « Exercice en cours » à l'exercice de la société.
  2. Ne lister que les clients du membre où son rôle télécharge.
  3. Ajouter le type « État du stock à une date » et l'origine « Rachat » et « Dépôt-vente ».
  4. Montrer « Expiré » dans « Vos téléchargements », sans lien.
- **Nouveau style.** Page `fiPage` ; filtres en section ; tableau `pg-t` paginé ; choix du format en boutons segmentés ; liste des téléchargements en puces d'état.
- **Qui le voit.** Le propriétaire et, pour chaque dossier, le signataire, le chef de mission et le collaborateur comptable (`cabinets.md`, l. 116 ; `isolation-et-lectures.md`, l. 92).

### Écrans de l'espace de la société, gardés et complétés pour l'expert-comptable déclaré (4 entrées)

Ces écrans existent pour le propriétaire. Ils ne changent pas d'aspect ; ils s'ouvrent aux personnes déclarées sous les mêmes conditions que le cabinet lié, et ne se complètent que de ce qu'une règle exige.

**E14.1 · 080 « Charges »**

- **Route et partie.** `{"v":"s","t":"charges"}` ; « (c) maquette unique, gardé tel quel » ; partie 10 (étude de la partie 10).
- **Ce qui manque pour l'expert-comptable déclaré.** En tête, « N charges à valider », pièces sans chiffres comprises (`charges-et-tva.md`, l. 48) ; ses gestes de comptable (valider, renvoyer, corriger) ; sans « Types de charge » ni « Ajouter un type » (l. 29) ; seulement les établissements de sa déclaration et « Toute la société », sous la case « Charges » (`isolation-et-lectures.md`, l. 98) ; « La TVA du mois, telle que la société la compte » (`declaration-de-tva.md`, l. 17) ; « Sans le report du crédit de TVA » quand la déclaration n'ouvre pas tous les établissements (`charges-et-tva.md`, l. 92).
- **Qui le voit.** Chaque personne déclarée, avec la case « Charges ».

**E14.2 · 081 « TVA »**

- **Route et partie.** `{"v":"s","t":"tva"}` ; « (c) maquette unique, gardé tel quel » ; partie 10.
- **Ce qui manque pour l'expert-comptable déclaré.** Le crédit de départ à vérifier en haut de la page, avec « Confirmer » et « Corriger » (`declaration-de-tva.md`, l. 15 à 20) ; « Noter une CA3 », avec la double authentification, quand il voit la TVA de la société (l. 36 ; M14.12) ; le bloc « TVA sur la marge » de N14.4, et deux liens vers « Ventes dans l'Union » et l'e-reporting quand sa déclaration couvre tous les établissements ; sans un établissement ou sans les charges, « sans le report du crédit de TVA » et aucune CA3 à noter.
- **Qui le voit.** Chaque personne déclarée (`declaration-de-tva.md`, l. 22).

**E14.3 · 108 « Télécharger les documents »**

- **Route et partie.** `{"v":"s","t":"dl"}` ; « (c) maquette unique, gardé tel quel » ; partie 11 (étude de la partie 11).
- **Ce qui manque pour l'expert-comptable déclaré.** Les seuls établissements de sa déclaration et les charges de « Toute la société » (`isolation-et-lectures.md`, l. 91 ; `emails-audit-fichiers.md`, l. 57), avec la case « Documents » ; l'état du stock à une date ; un téléchargement expiré (D2).
- **Qui le voit.** Chaque personne déclarée à qui la déclaration accorde la case « Documents ».

**E14.4 · 092 « Banque », 093 « Comptabilité », 100 « Identité et paramètres fiscaux », 106 « Paramètres fiscaux de la société »**

- **Route et partie.** Espace de la société ; « (c) maquette unique, gardé tel quel » ; parties 10, 11 et 3.
- **Ce qui manque pour l'expert-comptable déclaré.** 092 sous le partage « banque en lecture seule », sans import de relevé, que seuls le propriétaire et l'administrateur de tous les établissements déposent (`comptabilite.md`, « Banque ») ; 093 avec ses gestes de qui tient la comptabilité, et, quand la déclaration n'ouvre pas ce que demande la tenue, la page qui dit au propriétaire quels accès manquent (`comptabilite.md`, l. 19 ; N11.1 à N11.14 de l'étude de la partie 11) ; 100 et 106 en lecture seule, sans aucun bouton (`cabinets.md`, l. 82).
- **Qui le voit.** Chaque personne déclarée, selon ses partages et ses cases.

### Écrans nouveaux (4)

Chacun à faire accepter par l'éditeur avant tout code (protocole, point 8).

**N14.1 · « Ventes et achats » de l'espace de la société (expert-comptable déclaré)**

- **Pourquoi un écran nouveau.** La règle le demande (`cabinets.md`, l. 28 : « écran neuf, image à faire accepter ») ; aucune page de la société ne montre les pièces des établissements sous les huit cases.
- **Accès.** Chaque personne déclarée ; jamais le propriétaire ni un autre compte de la société, qui lisent leurs documents dans leurs établissements et sur « Ventes » et « Recettes ».
- **Contenu.** Le même que R14.1 (Q14.1 a, Q14.2 a), pour les établissements de la déclaration : trois vues, journaux, suivi et questions, « Mois par mois » par mois ou par exercice, avec le stock et le lien vers l'état du stock à une date (N14.2), l'export et le ZIP du mois.
- **Boutons.** « Marquer traitée », « Remettre à traiter », « Poser une question », « Exporter », « Préparer le ZIP du mois » ; aucun geste qui change une pièce.
- **États.** Ceux de M14.18 à M14.25, avec « votre déclaration » au lieu de « votre lien » ; déclaration retirée : la page ne s'ouvre plus, le compte étant retiré.
- **Style.** Celui de 080 et 081 : en-tête de page de la société, sections à titre, tableau de la maquette unique, sans les puces ni les cartes du cabinet modernisé.

**N14.2 · « État du stock à une date » d'un client (cabinet lié et expert-comptable déclaré)**

- **Pourquoi un écran nouveau.** La règle ouvre au comptable le stock « quantités et valeur à toute date » (`cabinets.md`, l. 20) et l'état du stock à une date (`achats-et-stock.md`, l. 69) ; aucune fenêtre ne s'ouvre pour lui, la fenêtre de la société partant de « Produits » et de « Télécharger les documents » d'un établissement.
- **Accès.** Depuis « Mois par mois » (R14.1, N14.1), « Voir l'état du stock à une date », et depuis le téléchargement (R14.4, E14.3) ; pour tout rôle qui lit les pièces et pour chaque personne déclarée, sans case.
- **Contenu.** Établissement ouvert choisi (un à la fois), parmi ceux qui suivent un stock ; la date (la fin du dernier exercice proposée, jamais une date à venir) ; le tableau de la fenêtre de la société : référence, nom, quantité, coût moyen, valeur HT, dernière vente, puis le total ; les quantités négatives à part, à 0 € ; « Quantités du grand livre, sans comptage » tant qu'aucun comptage n'est validé (`achats-et-stock.md`, l. 66 à 68). Un objet d'occasion s'y lit à son prix d'achat, sans numéro de série ni rien du livre ; un objet « en dépôt » n'y entre pas (`achats-et-stock.md`, l. 67).
- **Boutons.** « Télécharger en PDF », « Télécharger en Excel » (inscrits au journal d'audit du client) ; « Fermer ».
- **États.** Établissement sans produit suivi en stock : « Aucun produit suivi en stock à cette date. » ; établissement non ouvert : jamais dans la liste.
- **Style.** Une fenêtre `fiModal` dans l'espace du cabinet ; la fenêtre de la société telle quelle pour l'expert-comptable déclaré.

**N14.3 · Accueil et menu de l'expert-comptable déclaré (espace de la société)**

- **Pourquoi un écran nouveau.** M14.11 et Q14.4 a ; le menu de la société ne connaît pas ce rôle.
- **Accès.** Chaque personne déclarée, à sa connexion ; la double authentification proposée à la première connexion (`cabinets.md`, l. 15), exigée pour clôturer et produire le FEC.
- **Contenu.**
  - En-tête : « Bonjour [prénom] » ; « Expert-comptable déclaré par [dénomination] » ; le cabinet lu au répertoire Sirene, sans qualité vérifiée (D1 de l'étude de la partie 13).
  - « À faire » : « N pièces à traiter en [mois] », « Réponse de [nom] sur [pièce] », « N charges à valider », « Crédit de TVA de départ à vérifier », « CA3 de [période] à noter », « Pour information : régime de TVA … enregistré par [nom] le JJ/MM/AAAA », chacune menant à sa page.
  - « La société » : par établissement de la déclaration, les factures à encaisser (nombre, restant dû, dont en retard), avec la case « Factures » ; la part traitée du mois ; les charges à valider. Aucun chiffre clé, aucun graphique.
  - Menu : « Bonjour », « Ventes et achats », « Charges », « TVA », « Comptabilité » (quand la déclaration ouvre ce que demande la tenue, sinon absente, et la page « Comptabilité » du propriétaire dit ce qui manque), « Banque » (partage), « Justificatifs » et « Factures reçues » (partages), « Paie » et « Juridique » (partages), « Télécharger les documents » (case « Documents »), « La société » (identité et paramètres fiscaux, en lecture seule), et en bas le compte et la version des règles.
- **Boutons.** Aucun en dehors des liens des entrées.
- **États.** Rien à faire : « Rien à faire pour le moment. » ; déclaration sans établissement accessible : impossible (une déclaration ouvre au moins un établissement).
- **Style.** Celui de 075 et 089 (« Bonjour », « À faire ») de la maquette unique, sans les cartes de chiffres clés.

**N14.4 · Lectures de la TVA de la société par le comptable : TVA sur la marge, ventes dans l'Union, e-reporting**

- **Pourquoi un écran nouveau.** M14.17 ; C14.2 et C14.3.
- **Où.** Pour le cabinet lié, trois blocs de l'onglet « TVA » du dossier (partie 17, qui le redessine). Pour l'expert-comptable déclaré, les pages de l'espace de la société que les règles nomment déjà : la TVA sur la marge en bloc de 081 « TVA » (E14.2), la liste mensuelle sur la page « Ventes dans l'Union » (`isolation-et-lectures.md`, l. 74 ; partie 7), les périodes d'e-reporting sur la page de la partie 9 ; 081 y renvoie par deux liens.
- **Accès.** Pour le cabinet lié, les membres de l'équipe du dossier qui préparent la TVA (collaborateur comptable, chef de mission, signataire) et le propriétaire en lecture ; pour l'expert-comptable déclaré, chaque personne déclarée. La marge : établissements ouverts situés dans un territoire de la TVA. L'Union et l'e-reporting : seulement quand le lien ou la déclaration ouvre tous les établissements (`isolation-et-lectures.md`, l. 74 et 81).
- **Contenu.**
  - « TVA sur la marge » : par mois et par taux, TTC, base, TVA, HT de la marge, part hors marge, objets vendus (nombre seulement), lus dans les totaux du jour, sans objet, client ni document (`isolation-et-lectures.md`, l. 78), et le relevé de la marge globale ; les lignes de la CA3 où vont la marge HT et le prix d'achat (« En clair » de 200, gardé) ; jamais l'encadré « registre et caisses ».
  - « Ventes dans l'Union » : le mois à déclarer, la liste par numéro de TVA du client (montant HT, régularisations des avoirs), sans établissement ni numéro de document (l. 74).
  - « E-reporting » : les périodes du SIREN, leur échéance, leur état, le motif d'un rejet ; les journées réunies (date, catégorie, taux, base, TVA, encaissements de services par taux), sans nom de client ni numéro de document (l. 81).
- **Boutons.** « Télécharger » (PDF et Excel) pour chaque bloc, inscrit au journal d'audit du client.
- **États.** Lien sur une sélection d'établissements : « Votre client ne vous ouvre pas tous ses établissements : ses ventes dans l'Union et son e-reporting ne se lisent pas ici. » ; aucun établissement sur la marge : le bloc n'apparaît pas.
- **Style.** Sections de l'onglet « TVA » modernisé dans le dossier ; sections de 081 pour l'expert-comptable déclaré.

### Défauts à proposer à l'éditeur

Ce qui est faux sur un écran existant, et non manquant. La correction se fait dans le redessin (R14.1 à R14.4). Selon `nouveau-piliqi.md`, chaque défaut se propose comme une question dont la correction est la recommandation. Sont repris sans être comptés : F3.4 de l'étude de la partie 3 (« magasin ») ; F11.7, F11.8 et F11.9 de l'étude de la partie 11 (214) ; F12.13 de l'étude de la partie 12 (« Stock et occasions » du cabinet) ; F13.3 (« 0 » établissement pour Atelier Morel et Hôtel des Tilleuls), F13.20 (`A.cabetab` ouvre un établissement) et F13.21 (« Graphiques » d'un client) de l'étude de la partie 13.

| Repère | Écrans | Ce qui est faux | Source | Proposition |
|---|---|---|---|---|
| F14.1 | 114, 145, 146, 151, 159, 173, 187, 200, 206 (images vues) | Bandeau « Écran proposé par le cahier des charges : il n'existe pas encore dans PILIQI » | `nouveau-piliqi.md` (les écrans de la maquette sont les écrans de PILIQI) | Retirer le bandeau. |
| F14.2 | R14.1 (`A.cptvoir`, `piecesDuEtablissement`) | Un ticket ne s'ouvre pas : « Le détail ticket par ticket reste dans la caisse sécurisée » | `cabinets.md`, l. 18 (« Factures : voir toutes celles de l'établissement » (tickets compris)) ; `isolation-cabinets.md`, l. 23 (« factures et tickets ») | Une ligne par clôture du jour (`comptabilite.md`, l. 33), et la liste de ses tickets, chacun ouvrable avec son PDF. |
| F14.3 | R14.1 (`A.cptcsv`) | Le CSV se fait dans le navigateur, sans apostrophe devant un texte qui commence comme une formule, sans entrée au journal d'audit du client | `cabinets.md`, l. 24 ; `emails-audit-fichiers.md`, l. 66 | Export par le serveur, apostrophe, entrée au journal d'audit (M14.29). |
| F14.4 | R14.1 (`A.cptzip`, `boutonZip`, app-zip.js) | Le ZIP du mois se fait aussitôt, sans préparation ni lien de 7 jours ; aucun ZIP pour les encaissements ni pour les clôtures | `emails-audit-fichiers.md`, l. 47 et 60 | La préparation du téléchargement par période, pour chaque journal (relevé des encaissements, clôtures du jour). |
| F14.5 | R14.1 (`cptMoisParMois`) | Les indicateurs du mois relisent toutes les pièces de chaque établissement | `developpement.md` (« Vitesse ») | Lire les tables de totaux (section 3, « Vitesse »). |
| F14.6 | R14.1 (`cptMoisParMois`, « À vérifier ») | Compte les factures d'achat encore en brouillon chez le client, qu'aucune case n'ouvre | `isolation-cabinets.md`, l. 23 (pièces sous les cases ; une facture d'achat en brouillon n'est pas une pièce) | Ne compter que les pièces que le lien ouvre (M14.32). |
| F14.7 | R14.1 (`cptATraiter`) | Le suivi des pièces laisse de côté les encaissements | `cabinets.md`, l. 24 (« chaque pièce y est “À traiter”, “Question” ou “Traitée” ») | Ajouter les encaissements, et les règlements du livre (D1). |
| F14.8 | 187, 159 (« TVA collectée par taux ») | 187 additionne le 2,1 % de Lyon et celui de Fort-de-France, qui vont sur deux lignes de la CA3 (T6 et 11) ; 159 n'a aucune ligne de la marge chez un client qui vend de l'occasion | `declaration-de-tva.md` (lignes par taux et par territoire) ; `isolation-et-lectures.md`, l. 78 | Une ligne par taux et par territoire ; une ligne « Marge » par taux. |
| F14.9 | R14.2 (114 et suivants) | « Types de charge » et « Ajouter un type » montrés au cabinet | `charges-et-tva.md`, l. 29 (« jamais par le comptable ») | Retirer les deux boutons du dossier et pour l'expert-comptable déclaré. |
| F14.10 | R14.2 (114 et suivants) | « La TVA du mois · Telle que votre tableau de bord la compte » : le cabinet ne voit pas le tableau de bord du client, et parle de « la société » | `cabinets.md`, l. 23 ; `declaration-de-tva.md`, l. 17 | « La TVA du mois, telle que la société la compte ». |
| F14.11 | R14.1 pour Atelier Morel (0427) et Hôtel des Tilleuls (0512) (`cptVoitLesEtablissements`, `autorisationsCab`, `typeActivite`) | Pas d'onglet « Ventes et achats » : il exige `DOS[d].shop` ; une société « de services » perd les cases des achats ; `typeActivite` dit encore « Commerce ou atelier » ou « Services » | `inscription-et-verification.md` (types « Entreprise » et « Cabinet d'expertise comptable » seuls, décision du 08/12/2026) ; `cabinets.md`, l. 18 et 20 (huit cases pour tout lien) | L'onglet et les huit cases pour tout client lié ; données de démonstration corrigées (avec F13.3). |
| F14.12 | Dossier de Dr A. K. (0388) (`dosTabs`, `D.kind === 'is'`, app-fin2.js) | L'onglet « Charges » n'existe que pour une société à l'impôt sur les sociétés | `charges-et-tva.md`, l. 12 (« dans toute société », « la même pour chaque client lié ») | L'onglet pour tout client lié qui ouvre la case « Charges ». |
| F14.13 | 214 (`clientsTelechargeables`, app-cabr2.js, l. 269) | La liste des clients ne regarde que le lien, la case et les établissements, pas le rôle du membre dans le dossier : l'assistant et la consultation y ont accès | `cabinets.md`, l. 116 ; `isolation-et-lectures.md`, l. 92 | Ne lister que les dossiers où le rôle du membre télécharge. |

### Messages et « À faire » de la partie

| Texte | Qui le voit | Où | Jamais | Vient de |
|---|---|---|---|---|
| « Seulement les pièces comptables des établissements : ni la liste des clients, ni celle des fournisseurs. » | Comptable | R14.1, N14.1 | — | Code existant |
| « Non accordé par [client] : [journaux]. » | Comptable | R14.1, N14.1, en tête | — | `cabinets.md`, l. 18 ; code existant |
| « Votre client ne vous ouvre aucune pièce. Vous voyez ses chiffres et son stock. » | Comptable | R14.1, N14.1 | — | M14.18 |
| « Aucune pièce dans ce journal pour [mois]. » | Comptable | R14.1, N14.1 | — | Code existant |
| « Journée du JJ/MM pas encore clôturée. » | Comptable | « Mois par mois » | Rien de la caisse ou de son registre | M14.25 |
| « Exercice [année] clos le JJ/MM/AAAA. » | Comptable | R14.1, N14.1, bandeau gris | — | M14.24 |
| « Votre cabinet n'est plus vérifié : les pièces de vos clients ne se lisent plus. » | Équipe du cabinet | En tête de chaque dossier lié | La raison | M14.22 |
| « Le lien avec [dénomination] a pris fin le JJ/MM/AAAA. » | Équipe du dossier | En tête du dossier | Le cabinet suivant | `isolation-cabinets.md`, l. 48 ; D3 de l'étude de la partie 13 |
| « [Dénomination] est [suspendue / résiliée] : vous lisez ses pièces ; elle n'en crée plus. » | Comptable | R14.1, N14.1, bandeau | — | M14.22 |
| « Réponse de [nom] sur [pièce n°] » | Qui a posé la question | « À faire » du cabinet (R13.1), de l'EC (N14.3) | Un autre dossier | M14.14 |
| « N pièces nouvelles en [mois], mois déjà traité » | Rôles qui marquent ; personnes déclarées | « À faire » | — | M14.8, M14.14 |
| « Bon de rachat manquant : rachat n° [numéro d'ordre] » ; « Contrat de dépôt manquant : dépôt n° [numéro d'ordre] » | Rôles qui marquent ; personnes déclarées | « À faire » | L'identité du vendeur | `cabinets.md`, l. 26 ; D1 |
| « Correction sur le rachat n° [numéro d'ordre], déjà traité » | Rôles qui marquent ; personnes déclarées | « À faire » | L'identité du vendeur | `cabinets.md`, l. 26 |
| « Ce téléchargement n'est plus disponible : vos accès ont changé. » | Comptable | « Vos téléchargements » | Quel accès | D2 |
| « Votre client ne vous ouvre pas tous ses établissements : ses ventes dans l'Union et son e-reporting ne se lisent pas ici. » | Comptable | N14.4 | Le nombre d'établissements fermés | N14.4 |
| « La TVA du mois, telle que la société la compte » | Comptable | R14.2, E14.1 | « votre » | F14.10 |
| « Ce que voit votre expert-comptable : … ; il ne voit jamais vos fiches clients, vos devis, votre livre de police. » | Propriétaire du client | 099, 103 (partie 13) | — | M14.13 |
| « Rien à faire pour le moment. » | Personne déclarée | N14.3 | — | Q14.4 |

### Lignes d'isolation à écrire

Chaque ligne se lit par le lien actif ou la déclaration en cours, filtrée par la case et les établissements ouverts, limitée aux colonnes nommées.

Dans `isolation-cabinets.md`, sous « Espace d'un cabinet d'expertise comptable vérifié et actif » :

```markdown
    - dans « Ventes et achats » du dossier d'un client lié, sous la case « Factures d'achat : voir », la facture d'achat « Créée par le dépôt-vente » avec son contrat de dépôt signé, qui ne porte jamais le numéro de la pièce d'identité du déposant, et, sur chaque rachat et chaque facture du dépôt-vente, son paiement noté (montant, mode, date, référence, caisse pour les espèces) ; jamais le document de restitution ni rien du livre (décision de Claude du 13/12/2026) ;
    - dans « Ventes et achats » du dossier, pour les rôles qui lisent les pièces, l'état du stock à une date de chaque établissement ouvert (référence, nom du produit ce jour-là, quantité, coût moyen, valeur HT, dernière vente, total), lu dans la quantité et la valeur gardées après le dernier mouvement de chaque produit, jamais la fiche du produit, son fournisseur, son prix de vente ni le numéro de série d'un objet (décision de Claude du 13/12/2026) ;
    - dans l'onglet « TVA » du dossier d'un client lié, pour le propriétaire et les membres de l'équipe du dossier qui préparent la TVA, la TVA sur la marge de chaque mois et de chaque taux des établissements ouverts situés dans un territoire de la TVA, aux colonnes et aux conditions de « Isolation des sociétés et des établissements, lectures permises hors portée », et, seulement quand le lien ouvre tous les établissements, la liste mensuelle des ventes dans l'Union et les journées et périodes d'e-reporting de la société, aux mêmes colonnes, lues dans les mêmes totaux par le lien actif (décision de Claude du 13/12/2026) ;
```

Dans `isolation-cabinets.md`, la ligne du rattachement (l. 45) se complète :

```markdown
      le suivi des pièces et les questions de la déclaration restant sur la même ligne de lien, avec leurs auteurs (décision de Claude, option recommandée de Q14.3, 13/12/2026) ;
```

Dans `isolation-et-lectures.md` :

```markdown
    - dans l'espace de la société, pour l'expert-comptable déclaré, sur sa page d'accueil, de chacun des établissements de sa déclaration ouvert avec « Factures : voir toutes celles de l'établissement », le nombre, le restant dû et le retard des factures à encaisser, lus dans `totaux_a_encaisser`, sans nom de client ni numéro de document, et, de chacun des établissements de sa déclaration, le nombre des pièces du mois « À traiter », « Question » et « Traitée », lu dans les totaux des pièces de la déclaration (décision de Claude, option recommandée de Q14.4, 13/12/2026) ;
```

Et quatre lignes s'y corrigent (C14.1 et C14.2) :

- l. 74 et l. 81 : « dans l'espace de la société, par qui y voit la TVA de la société, l'expert-comptable déclaré seulement si sa déclaration couvre tous les établissements de la société ; pour le cabinet lié, dans le dossier (voir `isolation-cabinets.md`) » ;
- l. 78 : « dans l'espace de la société, sur la page « TVA », pour qui y voit la TVA de la société, l'expert-comptable déclaré compris ; pour le cabinet lié, dans le dossier (voir `isolation-cabinets.md`) » ;
- l. 103 : « pour l'expert-comptable déclaré, celles de sa société, sous la même autorisation ».

## 7. Contradictions

Seules les contradictions entre deux textes sont ici ; un écran qui contredit une règle est un défaut (F14.1 à F14.13). Ce que l'étude de la partie 13 a relevé (C13.1 : les tables du suivi et des questions visent le lien ou la déclaration) n'est pas repris.

**C14.1 · Le crédit de TVA de départ : la même lecture, deux conditions**

- `isolation-et-lectures.md`, l. 102 : le cabinet lié lit les déclarations du crédit de TVA d'un client « qui lui accorde « Charges : voir, ajouter, saisir et valider » ».
- `isolation-et-lectures.md`, l. 103 : l'expert-comptable déclaré lit « celles de sa société », sans condition.
- `cabinets.md`, l. 15 : « l'un et l'autre ont les mêmes droits sur la société » ; `declaration-de-tva.md`, l. 16 : « à un comptable à qui il manque un établissement ou les charges, il se montre sans le montant ni le bouton ».
- Proposition : la l. 103 devient « pour l'expert-comptable déclaré, celles de sa société, sous la même autorisation », comme la l. 98 pour ses charges.

**C14.2 · Trois lectures de la TVA placées « dans l'espace de la société », où le cabinet lié n'entre pas**

- `isolation-et-lectures.md`, l. 74 (ventes dans l'Union) et l. 81 (e-reporting) : « dans l'espace de la société, par qui y voit la TVA de la société, l'expert-comptable déclaré ou le cabinet lié seulement si sa déclaration ou son lien couvre tous les établissements » ; l. 78 (TVA sur la marge) : « dans l'espace de la société, pour qui y voit la TVA de la société ».
- `cabinets.md`, l. 15 et 17 : le cabinet lié travaille depuis l'espace de son cabinet, dans le dossier de son client, et n'ouvre jamais un établissement ni l'espace de la société ; `isolation-cabinets.md` ne donne au dossier aucune de ces trois lectures.
- Proposition : chaque ligne garde sa lecture dans l'espace de la société pour l'expert-comptable déclaré, et la lecture du cabinet lié s'écrit dans `isolation-cabinets.md`, dans l'onglet « TVA » du dossier, aux mêmes colonnes et conditions (section 6, « Lignes d'isolation à écrire » ; N14.4).

**C14.3 · « Ni de la marge » : l'étude de la partie 12 contre la règle**

- Étude de la partie 12, M12.38 : ce que la partie 12 impose aux écrans du cabinet : « aucune page du livre, du registre, des dépôts ni de la marge ».
- `isolation-et-lectures.md`, l. 78 : la TVA sur la marge de chaque mois et de chaque taux se lit par qui voit la TVA de la société ; `cabinets.md`, l. 20 : le comptable voit sans case les chiffres de la TVA de son client.
- Proposition : M12.38 se lit « aucune page du livre, du registre ni des dépôts » ; la TVA sur la marge, sans objet ni document, se lit dans le bloc de N14.4, jamais sous la forme de 200 et 206 (objets, prix d'achat de chaque objet, encadré « registre et caisses »). La règle prime sur l'étude (`nouveau-piliqi.md`).

**C14.4 · Le point discuté D23 et un onglet « Stock et chiffres » que rien ne décide**

- `PARTIES-ET-ECRANS.md`, D23 : « Lecture par le cabinet des registres d'occasion du client (LP-39), à côté de « Stock et chiffres » que crée le module 14 ».
- `cabinets.md`, l. 24, et `isolation-cabinets.md`, l. 23 : le stock et les chiffres du client se lisent « dans « Ventes et achats » du dossier », qui a trois vues ; aucune règle ne crée un onglet « Stock et chiffres ».
- Proposition : pas d'onglet « Stock et chiffres » ; le stock et les chiffres se lisent dans « Mois par mois » et dans l'état du stock à une date (R14.1, N14.2) ; D23 se marque « à retirer » (C5 de l'étude de la partie 12, R14.3).

**C14.5 · Le même écran 214 / 064 a deux états**

- `PARTIES-ET-ECRANS.md`, l. 301 : 214 « Télécharger les documents », route `{"v":"c","t":"dl"}`, « (d) à moderniser », jumeau 064.
- `PARTIES-ET-ECRANS.md`, l. 399 (espace du cabinet de la maquette unique) : 064 « Télécharger les documents », même route, « (c) maquette unique, gardé tel quel », jumeau 214.
- Décision de l'éditeur du 10/12/2026 : les écrans de l'espace du cabinet se modernisent.
- Proposition : l'état (d) vaut pour les deux numéros ; la ligne 064 de l'espace du cabinet passe à « (d) à moderniser », et R14.4 vaut pour elle.

**C14.6 · La liste fermée des pages de l'expert-comptable déclaré**

- `cabinets.md`, l. 82 : ce compte « n'ouvre de l'espace de la société que ses pages : « Ventes et achats », les charges, la TVA et la comptabilité de la société, ce que ses partages lui ouvrent […], et, en lecture seule, son identité légale, son type d'activité et ses réglages fiscaux communs ».
- `isolation-et-lectures.md`, l. 74 : la page « Ventes dans l'Union » de l'espace de la société, pour l'expert-comptable déclaré dont la déclaration couvre tous les établissements ; l. 81 : les périodes d'e-reporting, au même ; l. 91 : le téléchargement des documents par période, « pour l'expert-comptable déclaré à qui sa déclaration l'accorde ».
- Proposition : la liste de la l. 82 ajoute « Ventes dans l'Union » et l'e-reporting (quand la déclaration couvre tous les établissements), « Télécharger les documents » (avec la case « Documents ») et, selon Q14.4, la page « Bonjour » de l'expert-comptable déclaré (N14.3).

## 8. Sources lues

Toutes lues le 13/12/2026, sauf mention. Légifrance refuse la lecture automatique (réponse 403) : elle n'a pas été contournée ; les codes ont été lus dans des éditions consolidées publiques converties en texte. Ce qu'un résumé ne dit pas n'est pas une preuve d'absence.

- **[S1] Ordonnance n° 45-2138 du 19/09/1945**, version en vigueur au 10/01/2022, PDF du ministère de l'Enseignement supérieur et de la Recherche converti en texte — lu mot pour mot : art. 21 (secret professionnel des experts-comptables, des salariés des art. 83 ter et 83 quater, des experts-comptables stagiaires et des professionnels à accès partiel).
- **[S2] Code pénal**, édition de codes.droit.org du 20/11/2026 (dernière modification du 26/08/2026) — lu mot pour mot : 321-7 (registre tenu jour par jour), 321-8 (al. 2 : refus de présenter le registre « à l'autorité compétente »), R. 321-1 (récépissé présenté aux services de police, de gendarmerie, des impôts, des douanes et de la concurrence), R. 321-3 et R. 321-5 (contenu du registre), R. 321-6 et R. 321-6-1 (conservation dix ans « à compter de leur enregistrement »), R. 321-7 (dirigeants d'une personne morale), R. 321-10 (manifestations). Aucun de ces articles ne dit qui d'autre consulte le registre, ni ne parle de l'expert-comptable.
- **[S3] Code de commerce**, édition du 01/12/2026 — lu : L. 123-22 (documents comptables et pièces justificatives conservés dix ans).
- **[S4] Livre des procédures fiscales**, édition du 27/11/2026 — lu : L. 47 A, I (copie des fichiers des écritures comptables remise au contrôle), L. 102 B, I (conservation six ans), L. 102 C.
- **[S5] Règlement (UE) 2016/679 (RGPD)**, site de la CNIL — lu mot pour mot : art. 5, 1, b, c et e, et 5, 2 ; lus en résumé : art. 25, 2 (protection des données par défaut) et art. 28, 1, 2 et 3 (a, b, c, e, g, h).
- **[S6] Refus et textes non lus** : Légifrance (lecture automatique refusée) ; décret n° 2012-432 du 30/03/2012 (code de déontologie des experts-comptables) ; arrêtés pris pour R. 321-8 du code pénal (modèle du registre) ; BOFiP du fichier des écritures comptables (BOI-CF-IOR-60-40) ; texte mot pour mot des art. 25 et 28 du RGPD.

## 9. Pour les pages légales du site public

À copier dans `cahier/9-site-public/pages-legales.md`, sous un titre « Partie 14 · Ce que le lien ouvre : lectures du cabinet et de l'expert-comptable déclaré ». Mêmes conventions que les parties 2 à 13 : **Page**, **Phrase**, **Source**, **Vient de** ; crochets pour ce que l'éditeur remplit ; « Conditionnel » pour ce qui dépend d'une option. Les rôles de PILIQI et du cabinet au regard du RGPD sont ceux de D4 de l'étude de la partie 13 : cette partie ne les refait pas.

### 9.1 Mentions légales

Rien de propre à la partie.

### 9.2 Politique de confidentialité

**PC14.1 · Ce que lit l'expert-comptable d'une société**
- Page : politique de confidentialité, partie « Les données que nos clients nous confient ».
- Phrase : « L'expert-comptable d'une société, cabinet lié ou expert-comptable déclaré, lit seulement les pièces que la société lui ouvre (factures, tickets, paiements, avoirs, clôtures de caisse, factures d'achat, avoirs de ses fournisseurs, charges), dans les seuls établissements qu'elle choisit, avec le nom du client ou du fournisseur tel qu'il est écrit sur chaque pièce. Il ne voit jamais les fiches des clients, les devis, le livre de police, ni l'identité ou la pièce d'identité d'une personne qui vend un objet d'occasion : le bon de rachat qu'il lit ne porte jamais le numéro de cette pièce. »
- Source : RGPD, art. 5 (1, c) et 25 (2) [S5] ; code pénal, R. 321-3 et R. 321-5 [S2].
- Vient de : `cabinets.md`, l. 17 à 21 ; `isolation-cabinets.md`, l. 23 ; `livre-de-police-et-occasion.md` ; D1.

**PC14.2 · Les téléchargements de l'expert-comptable**
- Page : politique de confidentialité, partie « Les données que nos clients nous confient ».
- Phrase : « Chaque export et chaque téléchargement de l'expert-comptable s'inscrit au journal d'audit de la société, avec la date, la période et le compte qui l'a fait, jamais son contenu. Un téléchargement préparé reste disponible sept jours, et cesse aussitôt si la société change ce qu'elle ouvre à son expert-comptable ou met fin au lien. »
- Source : RGPD, art. 5 (1, e et 2) et 28 (3) [S5].
- Vient de : `emails-audit-fichiers.md`, l. 59 à 62 ; `cabinets.md`, l. 24 et 25 ; D2.

### 9.3 Conditions générales d'utilisation

**CG14.1 · La société choisit ce que voit son expert-comptable**
- Page : conditions générales d'utilisation, partie « Votre expert-comptable ».
- Phrase : « Vous choisissez ce que voit votre expert-comptable : les sortes de pièces, les établissements, et ce que vous lui partagez (banque, justificatifs, factures reçues, paie, juridique). Vous pouvez le changer à tout moment ; le changement vaut aussitôt. Sans case, il lit le stock et les chiffres de votre société par mois et par année ; il ne voit jamais vos chiffres clés ni vos graphiques. »
- Source : RGPD, art. 28 (3, a) [S5].
- Vient de : `cabinets.md`, l. 15 à 23 et 29 ; `isolation-cabinets.md`, l. 23 et 24.

**CG14.2 · Ce qui sort de PILIQI**
- Page : conditions générales d'utilisation, partie « Cabinets d'expertise comptable ».
- Phrase : « Les exports et les téléchargements que vous faites pour un client sortent de PILIQI sous votre responsabilité et sous votre secret professionnel. PILIQI relit vos droits à chaque téléchargement : un téléchargement préparé avant un changement des accès de votre client ne se télécharge plus. »
- Source : ordonnance n° 45-2138, art. 21 [S1] ; RGPD, art. 28 (3, b) [S5].
- Vient de : `emails-audit-fichiers.md`, l. 60 ; D2 ; cahier/4 · EQ6.

**CG14.3 · Un export n'est pas un fichier des écritures comptables**
- Page : conditions générales d'utilisation, partie « Cabinets d'expertise comptable ».
- Phrase : « Les exports des journaux de « Ventes et achats » servent à votre travail ; ils ne remplacent pas le fichier des écritures comptables (FEC) que l'administration peut demander, que PILIQI ne produit que pour une comptabilité tenue dans PILIQI. »
- Source : LPF, L. 47 A, I [S4].
- Vient de : `comptabilite.md`, l. 13 et 17 ; M14.5.

### 9.4 Cookies et traceurs

Rien de propre à la partie.

## 10. Pour les pages de présentation du site public

Chaque phrase est prête pour la page. Elle ne dit que ce que les règles tiennent, et chacune porte sa règle d'origine. Les phrases conditionnelles ne s'écrivent que si l'éditeur retient la décision dite.

**Pour le cabinet**

- « Les pièces de vos clients arrivent d'elles-mêmes dans leur dossier, journal par journal, chacune avec son PDF. »
  - Règle : `cabinets.md`, l. 18 et 24 ; `isolation-cabinets.md`, l. 23.
- « Marquez chaque pièce traitée, posez votre question au client sur la pièce même, et voyez ce qui reste à traiter mois par mois. »
  - Règle : `cabinets.md`, l. 24 et 27.
- « Le stock de votre client, à la date que vous voulez, en PDF ou en Excel, sans lui demander d'inventaire. »
  - Règle : `cabinets.md`, l. 20 ; `achats-et-stock.md`, l. 65 à 70.
- « [Conditionnel Q14.2 a] Chaque journal s'exporte en CSV ou en Excel ; les PDF d'un mois arrivent en un ZIP. »
  - Règle : `cabinets.md`, l. 24 et 25 ; Q14.2.

**Pour la société**

- « Vous choisissez ce que votre expert-comptable voit, établissement par établissement, et vous le changez quand vous voulez. »
  - Règle : `cabinets.md`, l. 18 et 29.
- « Votre expert-comptable ne voit jamais vos fiches clients, vos devis ni votre livre de police. »
  - Règle : `cabinets.md`, l. 19 et 21.
- « Votre cabinet n'utilise pas encore PILIQI ? Déclarez-le : il travaille dans votre espace avec les mêmes droits, et retrouve son travail le jour où son cabinet, vérifié dans PILIQI, vous est rattaché. »
  - Règle : `cabinets.md`, l. 15 et 89 ; `isolation-cabinets.md`, l. 41 et 45.
- « Chaque export de votre expert-comptable est noté dans votre journal d'audit. »
  - Règle : `cabinets.md`, l. 24 ; `emails-audit-fichiers.md`.
