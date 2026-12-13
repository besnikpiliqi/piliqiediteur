# Étude de complétude · Partie 21 · Données personnelles, conservation et effacements

Faite le 13/12/2026, sans rien modifier, sur :
- la maquette de la branche `claude/sauvegarde-maquette-cahier` (commit 9baa024d, qui porte l'étude de la partie 20) ;
- les règles du dépôt au commit 4a45f99e. Les règles des parties 2 à 18 y sont installées. Celles des parties 19 et 20 s'écrivaient encore : leurs études font foi là où les règles se taisent, sauf les questions Q20.1 à Q20.9, dont rien n'est retenu ici. Les numéros de lignes cités sont ceux de ce commit, sauf les places et les tailles des lignes de règle (section 6).

Pendant l'étude, deux commits sont arrivés, vérifiés avant de rendre l'étude :
- dans le dépôt, 8ae6d321, les règles de la partie 19 :
  - elles ne changent aucune décision de cette étude ;
  - elles ajoutent à la liste fermée l'effacement du fichier d'un import, trente jours après ;
  - elles font garder l'origine d'un client importé, que l'export d'une personne donne désormais (D2) ;
  - elles décalent des lignes citées : `caisse-et-clotures.md` (+1 à partir de l. 112, +2 à partir de l. 116), `emails-audit-fichiers.md` (+2 à partir de l. 79), `developpement.md` (+7 à partir de l. 75), `livre-de-police-et-occasion.md` (+1 à partir de l. 76) ;
  - les places et les tailles de la section 6 sont données à ce commit ;
- dans la maquette, 4fe54df5, les cahiers 1, 2, 4 et 5 de la partie 19 :
  - stock et imports ;
  - `clients.import_fichier_id` ;
  - l'état de R46 ;
  - R300 à R309.

  Aucun ne touche L80, S11, R23, R25, R27, R183, `salaries` ni `pieces_paie`.

Le plan à 26 modules (module 21, « Données personnelles, conservation et effacements ») est lu sur la branche `claude/sauvegarde-modules-etapes` (commit 4b7c5f4d), qui seule le porte. C'est le cas aussi de :
- sa table `demandes_donnees_personnelles` ;
- ses décisions DP1 à DP3 (`cahier/4` de la même branche, l. 2071, 2106 et 2138) ;
- ses propositions RP2 (recherche d'une personne dans la société) et RP3 (ajouts à la liste fermée).

Le `cahier/2` courant (249 fichiers au commit 4fe54df5) n'a ni `demandes_donnees_personnelles` ni `journaux_systeme`. Le `cahier/4` courant n'a ni DP1, ni DP2, ni DP3.

Lu pour l'étude :

- `CLAUDE.md`.
- Les règles :
  - en entier : `isolation-et-lectures.md`, `isolation-cabinets.md`, `caisse-et-clotures.md` (« Conservation et effacements », l. 107 à 128), `emails-audit-fichiers.md` (l. 14 à 106) ;
  - par recherche sur les données personnelles, la conservation, l'effacement, la paie, la santé, les mineurs, les pièces d'identité, les témoins et les services extérieurs :
    - `catalogue.md` (l. 24 à 33), `comptes-et-equipe.md` (l. 20, 26 à 28, 64 à 71), `connexion-et-securite.md` (l. 42 à 73), `developpement.md` (l. 87 à 103), `outillage.md` (l. 70 à 73) ;
    - `ecrans.md` (l. 38 et 39), `demonstration.md` (l. 28 et 29), `missions-du-cabinet.md` (l. 15 à 47), `equipe-du-cabinet.md` (l. 44, 47, 61, 62, 67, 70), `echanges-cabinet-client.md` (l. 21, 25) ;
    - `production-comptable-du-cabinet.md` (l. 26), `livre-de-police-et-occasion.md` (l. 20 à 49, 78 à 82), `hebergement-chantiers-location.md` (l. 29 à 56), `inscription-et-verification.md` (l. 30 à 58), `cabinets.md` (l. 21 à 26, 52, 53, 100), `societe-et-etablissements.md` (l. 18 à 23, 119), `prix-et-tva.md` (l. 130), `facture-electronique.md` (l. 22), `declaration-de-tva.md` (l. 29 à 32), `tableau-de-bord.md` (l. 42).
- Le plan à 26 modules : le module 21 en entier (objet, étape 0, table, nettoyage, déclencheurs, DP1 à DP3, gestes, « Écrans à créer », corrections, cas de référence, tests) ; l'objet du module 24 (résiliation) et du module 25 (AD1, accès de l'éditeur, réquisitions).
- `cahier/1` : l. 142 et 149, l. 227 (RG-LI-10), l. 398, l. 1117 (RG-M19-03), l. 1362 (ENF-16), § 32 « Réversibilité au départ ».
- `cahier/2` : `clients`, `salaries`, `lignes_paie_mois`, `pieces_paie`, `variables_paie`, et la liste des 239 fichiers.
- `cahier/4` : S11, LP3, S22, D5, EQ5, R23, R24, R25, R27, R28, R38, R46, R102, R105, R183, R184.
- `cahier/5` : L80, et la liste des lots L78 à L84.
- `CONTRADICTIONS.md` : S161.
- `PARTIES-ET-ECRANS.md` : la partie 21 n'a aucun écran rangé.
- `cahier/9-site-public/pages-legales.md` : PC0 à PC18, CG1 à CG13, CT0 à CT6, ML1 à ML6.
- Les études :
  - 2 : R10 à R14, Q10, sections 9.0 à 9.4 ;
  - 4 : M4.15, M4.22, Q4.5, Q4.6, N4.5, N4.6, E4.1, E4.3 ;
  - 6 : l. 229, PC6.1 à PC6.4 ;
  - 7 : l. 261 ;
  - 8 : l. 256 ;
  - 9 : l. 234 ;
  - 12 : M12.8, F12.3, F12.8 ;
  - 13 : M13.7 à M13.9 ;
  - 14 : l. 267, M14.4 ;
  - 15 : l. 212, M15.1, M15.5 ;
  - 18 : D1, E18.1, E18.3, M18.52, IL18.1 à IL18.4 ;
  - 19 : D5, IL19.1 à IL19.3 ;
  - 20 : en entier, comme premier modèle, avec 18 et 19.
  - Q16.1, Q16.2, Q17.7, Q18.2 et Q18.4 ne sont lues que pour n'y rien bâtir.
- Le code de la maquette :
  - `app-fin3.js` (l. 627, `lpView`) ;
  - `app-livre.js` (l. 194, 1040, 1053) ;
  - `app-fin4.js` (l. 283) ;
  - aucun geste de demande, d'export d'une personne, de registre, de violation ni de départ dans `maquette/demo/*.js`.
- Les images :
  - `modeles/ecrans/societe/` : 075, 084, 100, 101, 102 ;
  - `en-cours/images-module-04/` : N4.5-donnees-personnelles-du-client, N4.5-anonymiser-la-fiche ;
  - `en-cours/images-module-2b/` : P16-profil-telecharger-mes-donnees, N10-politique-de-confidentialite, EM11-violation-de-donnees, N13-aide-et-contact ;
  - par leur LISEZMOI : modules 4, 12, 16 et 2b.
- Les textes de droit de la section 8, lus le 13/12/2026.

Décisions de l'éditeur appliquées :

- Écrans :
  - les écrans de la société et des établissements tirés de la maquette unique se gardent tels quels, complétés seulement de ce qu'une règle exige, à leur style, sans rien retirer ni changer d'autre (13/12/2026) ;
  - les écrans de l'espace du cabinet se modernisent (10/12/2026, confirmée le 13/12/2026) ;
  - les écrans nouveaux se dessinent au style nouveau de `ecrans.md` (09/12/2026) ; chaque image est acceptée sauf refus de l'éditeur (13/12/2026).
- PILIQI ne fait aucune opération de banque (12/12/2026).
- Le cabinet lié et l'expert-comptable déclaré ont les mêmes droits ; seule la place change (12/12/2026).
- On dit « établissement », jamais « magasin » (07/12/2026).
- L'isolation des établissements est stricte.
- L'éditeur n'a jamais à répondre : chaque question porte une option a recommandée, qui s'applique sans réponse, la plus sûre pour la société, les personnes et l'éditeur. Elle ne remplace jamais une décision écrite de l'éditeur ; une question qui en contredit une reste ouverte (13/12/2026).

Repères utilisés :

- M21.1 à M21.44 : manques.
- D1 à D9 : décisions de droit de cette étude, à numéroter dans `cahier/4` par le coordinateur.
- Q21.1 à Q21.6 : questions à l'éditeur.
- Écrans :
  - E21.1 à E21.6 : écrans existants de la société, des établissements ou d'une étude acceptée, complétés ;
  - R21.1 et R21.2 : écrans du cabinet, à moderniser ;
  - N21.1 à N21.11 : écrans nouveaux ;
  - F21.1 à F21.4 : défauts ;
  - EM21.1 à EM21.4 : e-mails.
- IL21.1 à IL21.7 : lignes d'isolation à écrire ; LR21.1 à LR21.5 : lignes de règle à écrire.
- C21.1 à C21.8 : contradictions.
- [S1] à [S16] : sources (section 8).
- PC21.n, CG21.n et CT21.n : phrases pour les pages légales (section 9).
- Repères d'autres textes :
  - « cahier/4 · R46 » est une entrée existante ;
  - « D3 de l'étude de la partie 20 » est un repère d'une autre étude ;
  - « DP1 du plan » est une décision de la branche, qui n'est pas dans le `cahier/4` courant.

Vocabulaire :

- La « personne » est la personne physique dont PILIQI garde une donnée. C'est par exemple :
  - un client particulier ou entrepreneur individuel, ou le contact d'un client professionnel ou d'un fournisseur ;
  - un salarié, ou un vendeur ou un déposant du livre de police ;
  - un voyageur, un locataire, ou le signataire d'un devis ;
  - un membre d'une équipe ou d'un cabinet, ou un associé ;
  - un membre d'un foyer fiscal, ou un bénéficiaire effectif.
- Une « demande » est l'exercice par une personne d'un des droits des articles 15 à 21 du RGPD [S1].
- L'« export d'une personne » est le fichier qui répond à une demande d'accès ou de portabilité. L'« export complet » est celui d'une société qui part (`outillage.md`, l. 73).
- La « fonction unique des effacements » est la seule fonction qui efface, chaque effacement de la liste fermée à son échéance (étude de la partie 15, l. 212). Le plan l'appelle `planificateur.effacer`.

Ce que couvre la partie 21, et où c'est défini :

| Sujet | Définition lue | Ce qu'elle en dit |
|---|---|---|
| Demandes des personnes | Plan, module 21 (objet, DP1, table `demandes_donnees_personnelles`, gestes `donnees_client.*`) ; `cahier/5` L80 ; `catalogue.md`, l. 27 et 33 ; `comptes-et-equipe.md`, l. 28 | Export et anonymisation d'un client, notés dans son établissement, avec une échéance à un mois ; rien pour les autres personnes ; aucun registre dans les règles |
| Durées et effacements | `caisse-et-clotures.md`, l. 107 à 128 ; `emails-audit-fichiers.md`, l. 92 à 106 ; plan, DP2, DP3, RP3, S161 | Dix ans sans purge, une liste fermée d'effacements, une seconde liste de durées (inscription, connexion) ; page « Conservation » à créer |
| Rôles et contrat | `comptes-et-equipe.md`, l. 26 ; `equipe-du-cabinet.md`, l. 67 ; `cahier/1`, l. 149, ENF-16 ; cahier/4 · R23, R183 | Responsable des comptes et de la connexion, sous-traitant de la société ; le contrat de sous-traitance, le registre et la liste des sous-traitants manquent (CG12 attend son texte) |
| Violation | `developpement.md`, l. 103 ; cahier/4 · R27 ; EM11 (module 2b) | Procédure de l'éditeur ; ce que reçoit la société n'est pas dit |
| Fin d'un compte, d'un lien, d'un abonnement, d'une société | `emails-audit-fichiers.md`, l. 105 ; `isolation-cabinets.md`, l. 76 et 77 ; `caisse-et-clotures.md`, l. 128 ; `outillage.md`, l. 73 ; cahier/4 · S11 | Durées et export complet décidés ; ni l'instruction ni l'attestation de départ n'ont d'écran |
| Traceurs, hébergement, transferts | `ecrans.md`, l. 39 ; `demonstration.md`, l. 29 ; `outillage.md`, l. 70 et 71 | Aucun bandeau, témoins de connexion seuls ; Scaleway à Paris ; prestataire d'e-mail encore à nommer |
| Écrans à créer | Plan, module 21, « Écrans à créer » ; `PARTIES-ET-ECRANS.md` (aucun écran rangé) | « Données personnelles » d'une fiche client ; page « Conservation » ; « À faire » d'une demande et d'une fiche sans document |

## 1. En bref

- **La conservation est réglée ; les demandes des personnes ne le sont pas.**
  - Ce que les règles tiennent :
    - dix ans sans purge, puis une liste fermée d'effacements ;
    - les rôles : responsable des comptes, de la connexion et de la vérification, sous-traitant de chaque société ;
    - la fiche d'un client : export, anonymisation, alerte après trois ans sans document ;
    - les témoins, l'hébergement en France et la réversibilité.
  - Ce qui manque :
    - le chemin d'une demande : aucun registre, aucune échéance, rien pour qui n'est pas client ;
    - le contrat de sous-traitance et la liste des sous-traitants ;
    - les registres des traitements ;
    - ce que reçoit une société touchée par une violation ;
    - ce qui suit les dix ans ;
    - les états et l'attestation du départ.
  - DP2 et DP3 du plan sont déjà tenues par les règles. Le plan note les demandes dans l'établissement (C21.5) et efface l'identité du vendeur du livre le 2038-01-01, contre la règle installée (C21.1).
- **Manques : 44** (section 3) :
  - 24 de droit, dont M21.24, qui ferme tous les renvois faits à la partie 21 par les études 6, 7, 8, 9, 14 et 15 ;
  - 17 besoins des professionnels ;
  - 1 d'écrans et d'états, avec le tableau des douze états ;
  - 1 d'isolation, qui couvre sept lectures nouvelles ;
  - aucun de vitesse à part, mais un tableau de la vitesse ;
  - 1 pour le lot du code : quatre tables nouvelles, des colonnes sur `clients` et `societes`.
- **Neuf décisions de droit (section 4)** :
  - D1 : la demande se note dans « Données personnelles » de l'espace de la société, ou depuis la fiche d'un client.
    - Échéance à un mois, au même quantième : reçue le 31/01/2027, échue le 28/02/2027. La prolongation de deux mois se note avant l'échéance.
    - Réponse en PDF ; aucune copie de pièce d'identité.
    - La demande et sa réponse se gardent cinq ans ; l'export d'une personne, sept jours.
    - Sources : RGPD, art. 12 et 15 [S1] ; C. civ., art. 2224 [S11].
  - D2 : ce que donne chaque droit.
    - L'export se fait en CSV et PDF dans un ZIP. Il donne l'origine d'une fiche importée (art. 15, § 1, g).
    - La rectification passe par la fiche ; un document émis se corrige par un avoir.
    - L'anonymisation laisse ce que la loi garde ; la limitation donne l'état « Utilisation limitée ».
    - Un entrepreneur individuel s'anonymise comme un particulier. Le contact d'un client professionnel s'efface trois ans après le dernier document, délai de la CNIL pour la prospection repris par analogie.
    - La société prévient son cabinet.
    - Sources : art. 17 à 21 [S1].
  - D3 : une demande reçue par l'éditeur sur les données d'une société va à la seule société nommée, par son SIREN ou sa dénomination exacte.
    - L'éditeur ne fait aucune recherche.
    - Sa phrase ne dit jamais si l'entreprise est sur PILIQI.
    - Source : art. 28, § 3, a et e [S1].
  - D4 : le contrat de sous-traitance, annexé aux conditions générales, suit les clauses types (UE) 2021/915, clause 7.7, option 2.
    - La liste des sous-traitants est publique ; tout changement s'annonce trente jours avant.
    - Aucun sous-traitant hors de l'Union.
    - Sous-traitants : Scaleway, le prestataire d'e-mail et le partenaire EDI. SUPER PDP est un destinataire choisi par la société.
    - Sources : art. 28 et 44 à 46 [S1] ; [S7].
  - D5 : l'éditeur tient deux registres ; la société reçoit un registre prérempli de ses traitements dans PILIQI, en PDF. Source : art. 30 [S1].
  - D6 : la société touchée par une violation est prévenue dans les 24 heures.
    - L'avis se complète par étapes et reste dans « Violations signalées ».
    - Il ne nomme ni ne compte une autre société.
    - Sources : art. 33 [S1] ; [S6].
  - D7 : le numéro de sécurité sociale n'est jamais lu, extrait, affiché ni cherché ; aucune copie de pièce d'identité ; aucun service ne s'adresse à un mineur. Sources : décret n° 2019-341 [S12] ; loi n° 78-17, art. 45 [S2].
  - D8 : la liste fermée des effacements reçoit quatre lignes :
    - les demandes et l'export d'une personne ;
    - le contact d'un client professionnel ;
    - l'exercice clos depuis dix ans, effacé sur l'accord du propriétaire ;
    - le renvoi aux durées de l'inscription, de la vérification et de la connexion.
  - D9 : le départ d'une société.
    - Son état devient « Résiliée · conservation légale ».
    - Le propriétaire choisit « Effacer maintenant » ou « Garder jusqu'aux délais légaux ».
    - La société effacée se réduit à sa ligne ; une attestation de départ est remise.
    - Sources : art. 28, § 3, g [S1] ; [S7], clause 10.
- **Six questions (section 5).** L'option a, recommandée, s'applique sans réponse ; aucune ne contredit une décision écrite de l'éditeur.
  - Q21.1 : les demandes se tiennent dans l'espace de la société, pour le propriétaire et l'administrateur de tous les établissements ; la fiche d'un client garde « Noter une demande ».
  - Q21.2 : l'anonymisation est refusée tant qu'une facture est due, qu'un devis attend sa réponse ou qu'un brouillon existe.
  - Q21.3, le point à étudier : l'administrateur d'une sélection qui a l'autorisation « Paie » ouvre « Rémunérations », filtrée sur ses seuls établissements employeurs. C'est la seule page des finances qu'il ouvre.
    - Cette option suit `comptes-et-equipe.md`, l. 70, règle sans la mention « décision de Claude », donc décision de l'éditeur. Elle réécrit la l. 65, une décision de Claude du 13/12/2026 (LR21.5).
    - L'option b réserverait la case « Paie » ; elle restreindrait la l. 70 et ne s'appliquerait donc pas sans réponse.
  - Q21.4 : au bout des dix ans, l'« À faire » propose l'effacement d'un exercice ; rien ne s'efface sans l'accord du propriétaire.
  - Q21.5 : PILIQI ne reçoit jamais l'identité d'un patient.
  - Q21.6 : l'éditeur désigne un délégué à la protection des données.
- **Écrans (section 6).**
  - 6 écrans existants complétés (E21.1 à E21.6) :
    - les cartes de l'« À faire » de 075 ;
    - la colonne « Paie » de 101 ;
    - le filtre et « Pièces d'un salarié » de 084 ;
    - la fiche d'un client, N4.5 et E4.3 ;
    - N13 ;
    - N10.
  - 2 écrans du cabinet à moderniser :
    - R21.1, l'entrée « Données personnelles » de son menu ;
    - R21.2, « Pièces d'un salarié » dans 222.
  - 11 écrans nouveaux (N21.1 à N21.11) :
    - la page « Données personnelles » ;
    - la fenêtre « Noter une demande » ;
    - la fiche d'une demande ;
    - le PDF de la réponse ;
    - le registre prérempli ;
    - l'onglet « Conservation » ;
    - « Violations signalées » ;
    - « Après votre départ » ;
    - l'attestation de départ ;
    - les pages publiques du contrat et des sous-traitants ;
    - « Pièces d'un salarié ».
  - 4 e-mails (EM21.1 à EM21.4).
  - 4 défauts (F21.1 à F21.4), dont F21.1 : la maquette dit que le cabinet voit l'identité du livre de police, ce que `cabinets.md`, l. 21, interdit.
  - Images vues : 075, 084, 100, 101, 102, les deux images de N4.5, P16, N10, EM11 et N13. E4.3, 212 et 222 ne sont vues que par leur LISEZMOI ou par une étude antérieure.
- **Huit contradictions (section 7)**, dont :
  - C21.1, l'identité du vendeur : le plan et L80 contre la règle installée ;
  - C21.4, la liste fermée qui ignore les durées de la connexion ;
  - C21.5, des demandes notées par établissement ;
  - C21.6, la paie de l'administrateur d'une sélection.
- **Parité.** Le cabinet lié et l'expert-comptable déclaré ne répondent jamais à la place de la société et ne lisent jamais l'identité du livre de police.
  - Chacun prépare les pièces d'un salarié pour l'employeur, au même périmètre : l'un dans « Paie » du dossier (R21.2), l'autre dans « Rémunérations » sous le partage « paie » (E21.3).
  - Chacun est nommé destinataire dans le registre prérempli.
  - Le cabinet, société lui-même, a sa propre page « Données personnelles » pour ses dossiers (R21.1).
- **Isolation.**
  - Les sept lectures nouvelles (IL21.1 à IL21.7) vont dans un fichier nouveau, `donnees-personnelles.md` (LR21.1) :
    - les demandes et la recherche dans la société ;
    - l'export d'une personne ;
    - les pièces d'un salarié ;
    - la fonction unique des effacements ;
    - l'avis d'une violation ;
    - la transmission par l'éditeur ;
    - le registre prérempli.
  - `isolation-et-lectures.md` ne reçoit qu'un renvoi de 240 caractères (LR21.2).
  - `isolation-cabinets.md` est écarté : c'est la part « cabinets et liens » des lectures.
  - Aucune recherche ne traverse deux sociétés. Chaque export, avis et attestation se désigne par son uuid.
- **Vitesse.**
  - Aucune table de totaux nouvelle.
  - Index nouveaux :
    - sur `demandes_personnes` ;
    - sur l'adresse e-mail en minuscules de `clients` ;
    - sur le nom du vendeur de `rachats` ;
    - sur le nom du salarié de `pieces_paie`.
  - Exports et effacements en arrière-plan, une société à la fois.
- **Taille des règles**, au commit 8ae6d321, avec les lignes de l'étude 20 et de cette étude :
  - Fichier nouveau `donnees-personnelles.md` : 9 025 caractères ; une ligne s'ajoute au tableau de `CLAUDE.md`, écrite par le coordinateur.
  - `isolation-et-lectures.md` : 39 888.
  - `caisse-et-clotures.md` : 31 039.
  - `catalogue.md` : 26 806.
  - `comptes-et-equipe.md` : 27 014.
  - Aucun fichier ne dépasse 40 000 caractères. Mais `isolation-et-lectures.md` n'a plus que 112 caractères de marge : toute ligne d'isolation à venir va dans le fichier de son thème.
- **Ce qui reste incertain.**
  - Lus en résumé seulement : le décret « cadre NIR », l'arrêt Latombe et son pourvoi, le référentiel HDS et les guides de la CNIL.
  - Le statut de SUPER PDP ; le délégué obligatoire ou non ; les 24 heures de l'avis de violation.
  - Le prestataire d'e-mail n'est pas encore nommé.

## 2. Ce qui est complet

### 2.1 Où chacun lit et agit : le cabinet lié et l'expert-comptable déclaré, geste par geste

Ni le cabinet lié ni l'expert-comptable déclaré ne répondent jamais à la place de la société, qui répond des données qu'elle tient (`equipe-du-cabinet.md`, l. 67). La table dit où chacun agit quand un geste de la partie le touche.

| Geste | Cabinet lié : où | Expert-comptable déclaré : où | Condition | Règle | Maquette | Écart |
|---|---|---|---|---|---|---|
| Recevoir une demande d'une personne sur les données de la société | Il ne la note pas ; il la fait suivre par un fil de « Mon cabinet » | Il ne la note pas ; il la fait suivre par un message de « Mon cabinet » | — | `equipe-du-cabinet.md`, l. 67 | Aucune | Aucun geste ne lui manque ; la société la note (M21.1) |
| Préparer les pièces de paie d'un salarié qui en demande copie à son employeur | Espace du cabinet, dossier, « Paie », pour le gestionnaire de paie et le signataire | Espace de la société, « Rémunérations », sous le partage « paie » | Partage « paie » ; établissements employeurs ouverts par le lien ou la déclaration | `missions-du-cabinet.md`, l. 15 à 47 ; `isolation-cabinets.md`, l. 27 | 222 (cabinet), 084 (société) : aucun export par salarié | M21.24, R21.2, E21.3, IL21.3 |
| Lire les données des salariés | Dossier, « Paie », gestionnaire de paie et signataire seuls | « Rémunérations », sous le partage « paie » | Chaque ouverture d'une pièce au journal d'audit | `equipe-du-cabinet.md`, l. 44 ; `comptes-et-equipe.md`, l. 65 et 70 | 222, 084 | Aucun |
| Lire l'identité d'un vendeur du livre de police | Jamais : la pièce d'achat et son bon, sans le numéro de la pièce d'identité | Jamais, de même | — | `cabinets.md`, l. 21 et 22 | `app-fin3.js`, l. 627, et `app-livre.js`, l. 1040 et 1053 disent le contraire | F21.1 |
| Être prévenu d'une violation | Pour les données du cabinet et de ses dossiers, dans l'espace du cabinet (le cabinet est une société) | Pour son compte, par l'e-mail EM11 si le risque est élevé | — | `developpement.md`, l. 103 | EM11 | M21.16, N21.7 |
| Répondre d'une demande sur un dossier du cabinet (vigilance, écritures, livrables) | Espace du cabinet, « Données personnelles » du cabinet, par son propriétaire | Hors PILIQI : il n'y tient aucun dossier | — | `equipe-du-cabinet.md`, l. 67 et 70 | Aucune | N21.1 (même page dans l'espace du cabinet) |
| Fin du lien ou retrait de la déclaration | Rien ne s'efface ; la copie des échanges se fait ; la vigilance garde cinq ans | Les comptes se ferment ; rien ne s'efface | — | `isolation-cabinets.md`, l. 76 et 77 ; `echanges-cabinet-client.md`, l. 25 ; `caisse-et-clotures.md`, l. 121 | Écrans des parties 13 à 15 | Aucun |
| Être nommé dans le registre des traitements de la société | Comme destinataire, sous les partages accordés | Comme destinataire, sous les cases de sa déclaration | Lien actif ou déclaration en cours | — | Aucune | N21.5 |

### 2.2 Ce que les règles tiennent déjà, et ce que la maquette en montre

| Point | Règle | Maquette | Ce qui manque |
|---|---|---|---|
| Rôles : responsable des comptes, de la connexion et de la vérification ; sous-traitant de la société | `comptes-et-equipe.md`, l. 26 ; `equipe-du-cabinet.md`, l. 67 | N10 (module 2b) | Le contrat de sous-traitance (M21.10) |
| Information courte à l'inscription, au code du courrier, à la première connexion | `comptes-et-equipe.md`, l. 27 | Écrans du module 2 | Rien |
| Droits sur le compte : « Aide et contact », réponse dans le mois, « Télécharger mes données » | `comptes-et-equipe.md`, l. 28 ; `connexion-et-securite.md`, l. 44 à 50 | N13, P16 (module 2b) | La phrase de N13 pour une donnée d'une société (E21.5) |
| Fiche client : liste fermée des champs, « Notes » bornées, export, anonymisation, « Fiches à anonymiser » après trois ans | `catalogue.md`, l. 26, 27 et 33 | N4.5, N4.6, E4.1, E4.3 (module 4) | Le registre et l'échéance (M21.1), la limitation (M21.6), les clients professionnels (M21.4), le refus d'une fiche qui doit encore (M21.5) |
| DP2 du plan : alerte des fiches sans document, sans purge automatique | `catalogue.md`, l. 33 | N4.6 | Rien : DP2 est tenue |
| DP3 du plan : inscription jamais validée, effacée cinq ans après sa clôture | `emails-audit-fichiers.md`, l. 94 | P3 (module 2b) | Rien : DP3 est tenue |
| Durées de l'inscription, de la vérification et de la connexion | `emails-audit-fichiers.md`, l. 92 à 106 ; cahier/4 · R25 | N10 | Le renvoi de la liste fermée (C21.4) |
| Dix ans sans purge, puis la liste fermée des effacements | `caisse-et-clotures.md`, l. 107 à 128 | F12.8 (livre de police) | Ce qui suit les dix ans (M21.15) ; les demandes et leur export (M21.17) |
| Livre de police : aucune copie de la pièce, identité effacée dix ans après l'inscription, au jour anniversaire | `livre-de-police-et-occasion.md`, l. 34 et 45 ; `caisse-et-clotures.md`, l. 109 et 122 | F12.3, F12.8, C12.8 (module 12) | Rien |
| Paie : jamais de motif médical, aucune remise aux salariés, pièces gardées dix ans | `missions-du-cabinet.md`, l. 19 à 23 ; `caisse-et-clotures.md`, l. 111 | E18.1, E18.3 (étude 18) | Le numéro de sécurité sociale dans les fichiers (M21.18) |
| Vigilance anti-blanchiment : cinq ans après la fin de la relation | `equipe-du-cabinet.md`, l. 70 ; `caisse-et-clotures.md`, l. 121 | Étude 13 | Rien |
| Échanges : dix ans, puis la fonction unique des effacements | `echanges-cabinet-client.md`, l. 25 | Étude 15 | La fonction unique se nomme (IL21.4) |
| Violation : registre, CNIL en 72 heures, chaque société prévenue, personnes en cas de risque élevé | `developpement.md`, l. 103 ; cahier/4 · R27 | EM11 | Ce que la société reçoit et garde (M21.16) |
| Hébergement en France, chez Scaleway, à Paris | `outillage.md`, l. 70 et 71 | N9 (module 2b) | Le prestataire d'e-mail et la liste des sous-traitants (M21.11) |
| Réversibilité : export complet sous 30 jours, attestation de départ | `outillage.md`, l. 73 ; `caisse-et-clotures.md`, l. 128 | Aucune | L'instruction, l'attestation et les états (M21.22) |
| Aucun bandeau : témoins de connexion et de sécurité seuls ; démonstration sans traceur ; e-mails sans pixel | `ecrans.md`, l. 39 ; `demonstration.md`, l. 28 et 29 ; `emails-audit-fichiers.md`, l. 14 à 33 | N12 (module 2b) | Rien |
| Adresses IP gardées à part, effacées au bout d'un an | `emails-audit-fichiers.md`, l. 44 ; `caisse-et-clotures.md`, l. 113 | N10 | Rien ; le PC6.1 de l'étude 6 se complète (tableau 3.1) |

## 3. Ce qui manque

### 3.1 Le droit

**Les demandes des personnes**

- **M21.1 · Aucun registre des demandes.** Les règles donnent à la société les gestes qui répondent (« Exporter ses données », l'anonymisation), mais rien ne garde la demande.
  - Ce qui manque : sa date de réception, son échéance, son état, sa réponse.
  - Pourtant :
    - le responsable informe la personne des mesures prises « dans un délai d'un mois à compter de la réception de la demande », prolongeable de deux mois, la personne en étant informée dans le premier mois (art. 12, § 3 [S1]) ;
    - sans suite, il dit pourquoi et rappelle la réclamation et le recours (art. 12, § 4 [S1]).
  - La CNIL admet de garder la réponse « à des fins de preuve, dans la limite du délai de prescription applicable » [S5], soit cinq ans (C. civ., art. 2224 [S11]).
  - Le plan tient une table par établissement ; le `cahier/2` courant n'en a aucune. → D1, Q21.1, N21.1 à N21.4.
- **M21.2 · La société est un seul responsable, ses établissements non.** Une personne écrit à l'entreprise, non à un établissement.
  - Le plan note la demande « dans l'établissement du client ». Il propose seulement en RP2 une recherche dans toute la société, pour le propriétaire.
  - Une demande d'accès vise toutes les données de la personne chez ce responsable (art. 15 [S1]). → Q21.1, IL21.1.
- **M21.3 · Les autres personnes n'ont aucun chemin.** Seul le client particulier a ses gestes. N'en ont aucun :
  - le contact d'un fournisseur (D3 de l'étude de la partie 20) ;
  - le contact d'un client professionnel et le client entrepreneur individuel (M21.4) ;
  - le salarié (pièces et montants de paie) ;
  - le vendeur ou le déposant du livre de police ;
  - le voyageur d'un séjour, le locataire, le signataire d'un devis ;
  - la personne qui reçoit un ticket par e-mail ;
  - le membre d'une équipe, dont le nom reste figé sur les documents ;
  - l'associé, le membre d'un foyer fiscal, le bénéficiaire effectif.

  → D2.
- **M21.4 · Client professionnel et entrepreneur individuel.** Le nom de contact d'un client professionnel, et la fiche entière d'un entrepreneur individuel, sont des données personnelles.
  - L'anonymisation et « Fiches à anonymiser » ne visent que le particulier (`catalogue.md`, l. 33). Le contact d'un fournisseur s'efface trois ans après l'archivage de sa fiche (D3 de l'étude de la partie 20).
  - Rien n'efface le contact d'un client professionnel, ni la fiche d'un entrepreneur individuel. → D2, LR21.3, LR21.4.
- **M21.5 · Effacer la fiche d'un client qui doit encore.** Le droit à l'effacement cède devant « la constatation, l'exercice ou la défense de droits en justice » (art. 17, § 3, e [S1]).
  - Le plan (DP1) refuse l'anonymisation tant qu'une facture est due, un devis en cours ou un brouillon ouvert ; la règle se tait. → Q21.2.
- **M21.6 · La limitation n'a pas d'état.** La personne obtient la limitation pendant la vérification de l'exactitude contestée, ou quand elle s'oppose à l'effacement (art. 18, § 1 [S1]).
  - Les données ne se traitent alors plus, hors la conservation (art. 18, § 2 [S1]).
  - Aucune fiche ne peut être « limitée ». → D2, LR21.4.
- **M21.7 · Rectifier une donnée d'un document émis.** Une facture émise ne change jamais (décision de l'éditeur du 12/12/2026). La réponse à une rectification doit dire :
  - que la fiche se corrige ;
  - que le document reste tel qu'il a été émis, et qu'une erreur s'y corrige par un avoir et un nouveau document (`documents-de-vente.md`).

  → D2.
- **M21.8 · La portabilité et son format.** Les données fournies se donnent « dans un format structuré, couramment utilisé et lisible par machine » (art. 20, § 1 [S1]).
  - La règle exporte en CSV et en PDF (`catalogue.md`, l. 27) ; le plan, en JSON et en CSV dans un ZIP. → C21.3.
- **M21.9 · Prévenir les destinataires.** Le responsable notifie à chaque destinataire une rectification, un effacement ou une limitation (art. 19 [S1]).
  - Le cabinet lié lit en direct, mais garde ses propres travaux. La règle ne dit pas que la société le prévient. → D2.

**Le contrat, les registres, le délégué**

- **M21.10 · Le contrat de sous-traitance n'existe pas.** L'article 28, § 3 [S1] demande un contrat qui fixe l'objet, la durée, la nature, la finalité, les données, les personnes, et les huit engagements a à h.
  - CG12 de `cahier/9-site-public/pages-legales.md` attend son texte ; ENF-16 de `cahier/1` le demande.
  - La Commission a publié des clauses types pour ce contrat (décision d'exécution (UE) 2021/915 [S7]). → D4, CG21.1 à CG21.6.
- **M21.11 · Les sous-traitants ultérieurs.** Un sous-traitant n'en recrute un autre qu'avec l'autorisation écrite du responsable ; une autorisation générale l'oblige à annoncer chaque changement, pour que le responsable puisse s'y opposer (art. 28, § 2 [S1]).
  - Aucune liste n'est publiée. Le prestataire d'e-mail est encore à nommer (PC7). → D4, N21.10.
- **M21.12 · Les registres.** Chaque responsable tient le registre de ses traitements, et chaque sous-traitant celui des traitements faits pour ses clients (art. 30, § 1 et 2 [S1]).
  - L'exemption des entreprises de moins de 250 personnes ne vaut pas pour un traitement « qui n'est pas occasionnel » (art. 30, § 5 [S1]) : la gestion des clients d'un commerce ne l'est pas.
  - La société a besoin du sien ; rien ne l'aide à le tenir. → D5, N21.5.
- **M21.13 · Le délégué à la protection des données.** Il est obligatoire quand les activités de base consistent en un traitement à grande échelle de données de l'article 9 (art. 37, § 1, c [S1]).
  - Les absences « maladie » des variables de paie de milliers de salariés pourraient en être (`missions-du-cabinet.md`, l. 23), mais la paie n'est pas l'activité de base de PILIQI.
  - Le point est incertain. → Q21.6.

**Les durées**

- **M21.14 · La liste fermée et la seconde liste.** « Seules s'effacent » ouvre la liste fermée de `caisse-et-clotures.md` (l. 112).
  - `emails-audit-fichiers.md`, l. 92 à 106, efface d'autres données, que la liste fermée ne nomme pas : compte retiré, inscription close, réponses brutes des registres, postes reconnus.
  - → C21.4, LR21.3.
- **M21.15 · Après les dix ans.** Les documents « se conservent 10 ans, sans aucune purge » (`caisse-et-clotures.md`, l. 108), mais rien ne dit ce qui les suit.
  - Or les données ne se gardent pas au-delà de « la durée nécessaire au regard des finalités » (art. 5, § 1, e [S1]).
  - Les livres et les pièces se gardent dix ans (C. com., L. 123-22 [S9]) ; ce que l'administration peut contrôler, six ans (LPF, L. 102 B [S10]). → Q21.4.
- **M21.16 · Ce que reçoit la société touchée par une violation.**
  - Le sous-traitant la notifie au responsable « dans les meilleurs délais » (art. 33, § 2 [S1]), pour que celui-ci notifie la CNIL dans les 72 heures (art. 33, § 1 [S1]).
  - Il le fait avec la nature, les personnes et les enregistrements touchés, les conséquences et les mesures (art. 33, § 3), au besoin par étapes (art. 33, § 4 [S1]).
  - Le responsable documente toute violation (art. 33, § 5 [S1]). La CNIL le rappelle [S6].
  - La règle dit seulement qu'un e-mail et l'« À faire » préviennent la société. → D6, N21.7, EM21.2.
- **M21.17 · Les données des demandes elles-mêmes.**
  - Ce que dit la CNIL [S5] :
    - les informations de la demande se gardent « jusqu'à ce que le responsable de traitement donne suite » ;
    - la réponse se garde comme preuve pendant la prescription ;
    - un justificatif d'identité ne se demande qu'en cas de « doute raisonnable » (art. 12, § 6 [S1]) et se supprime « dès qu'il a été fait droit à la demande ».
  - L'export d'une personne n'a pas de durée dans la liste fermée. → D1, D8, LR21.3.

**Les données protégées**

- **M21.18 · Le numéro de sécurité sociale.** Aucune colonne ne le porte : `salaries` « ne se crée pas » (étude 18, Q18.1, option recommandée).
  - Il est pourtant dans le fichier de la DSN et dans les bulletins déposés (`pieces_paie`).
  - Le décret n° 2019-341 permet aux employeurs et à leurs tiers mandatés de l'utiliser pour la paie et les déclarations sociales (art. 2). La CNIL rappelle qu'il n'autorise pas tout traitement, et qu'un prestataire agit « sur instruction » sous un contrat de l'article 28 [S12].
  - Les États peuvent encadrer le numéro national (art. 87 [S1]). Aucune règle ne dit que PILIQI ne le lit jamais. → D7.
- **M21.19 · Les patients.** Une profession de santé ou une pharmacie peut vendre par PILIQI à une personne nommée (`prix-et-tva.md`, l. 130 ; `societe-et-etablissements.md`, l. 119).
  - Une facture de soins nominative peut révéler une prise en charge, donc une donnée de santé (art. 4, 15, et 9 [S1] ; CNIL, « Qu'est-ce qu'une donnée de santé ? », lu en résumé [S13]).
  - L'hébergement de telles données par un tiers demande la certification HDS (référentiel de l'Agence du numérique en santé, lu en résumé [S13]).
  - Pour le relevé BNC, `production-comptable-du-cabinet.md`, l. 26, dit déjà « PILIQI n'y reçoit jamais l'identité d'un patient ». → Q21.5.
- **M21.20 · Les mineurs.** L'article 45 de la loi n° 78-17 [S2] ne vaut que pour l'offre directe d'un service de la société de l'information sur le consentement : PILIQI n'en fait aucune à un mineur.
  - Les données d'un mineur n'y sont que celles qu'exige le livre de police (`livre-de-police-et-occasion.md`, l. 32) et le nombre des exonérés d'un séjour, sans identité (CGCT, L. 2333-34, III [S14]).
  - Aucune règle ne le dit. → D7.
- **M21.21 · La pièce d'identité.** Le livre de police n'en garde aucune copie (l. 34), et les pièces de la vérification s'effacent à la décision.
  - Pour une demande, aucune règle n'interdit d'en demander une copie, que la CNIL limite au doute raisonnable [S5]. → D1.

**La fin**

- **M21.22 · La fin de la relation n'a ni état ni écran.** La règle dit l'export complet sous trente jours, l'attestation de départ, puis l'effacement aussitôt sur instruction écrite, sinon au terme de chaque délai (`outillage.md`, l. 73 ; `caisse-et-clotures.md`, l. 128).
  - Ce qui manque :
    - les états « Résiliée · conservation légale » et « Effacée » ;
    - l'instruction ;
    - ce qui reste d'une société effacée, sa ligne et son SIREN que lit `isolation-et-lectures.md`, l. 117.
  - L'article 28, § 3, g [S1] demande au sous-traitant de supprimer ou de renvoyer « selon le choix du responsable ».
  - Les clauses types font certifier la suppression [S7]. → D9, N21.8, N21.9.
- **M21.23 · Fin d'un compte et d'un lien.** Décidées : compte retiré, cinq ans (`emails-audit-fichiers.md`, l. 105) ; fin du lien (`isolation-cabinets.md`, l. 76 et 77). Rien ne manque.

**Les renvois des études précédentes**

- **M21.24 · Les renvois faits à la partie 21.** Six études ont laissé à la partie 21 une donnée et sa durée. Chacune reçoit ici sa réponse :

| Renvoi | Ce qui est demandé | Réponse | Où |
|---|---|---|---|
| Étude 6, l. 229 et PC6.1 | Adresse e-mail d'un ticket, déclaration de non-résident, traces techniques du journal des événements ; « [durée fixée par la partie 21] » | Adresse IP et navigateur : un an (`caisse-et-clotures.md`, l. 113) ; adresse e-mail d'un ticket et déclaration : avec leur document, dix ans | PC21.4 complète PC6.1 |
| Étude 7, l. 261 | Page du lien d'un devis, rétractation, envois : nom tapé, adresse e-mail, instant, aucun pixel | Gardés avec le devis ou le contrat, dix ans ; personne : le signataire, dans l'export d'une personne | D2, PC21.5 |
| Étude 8, l. 256 | Séjours (personnes, exonérés et leur motif), signataires des certifications, locataires et leurs contrats | Séjour : nombres et motifs, sans identité des voyageurs autres que le client ; signataires et locataires : avec leur document, dix ans ; personne : dans l'export | D2, D7, PC21.6 |
| Étude 9, l. 234 | Données des factures transmises à SUPER PDP et à l'administration ; signataire de l'accord formel | SUPER PDP est un destinataire désigné par la société, non un sous-traitant de PILIQI ; registre de la société | D4, D5, PC21.7 |
| Étude 14, l. 267 | Bon de rachat et contrat de dépôt gardés après l'effacement de l'identité | Tenu par `caisse-et-clotures.md`, l. 124 | Rien |
| Étude 15, l. 212 | La fonction unique des effacements | Nommée et décrite | IL21.4 |

### 3.2 Les besoins des professionnels

- **Le propriétaire d'une société.**
  - M21.25 : savoir quelles demandes sont ouvertes et quand chacune échoit, sans fouiller chaque établissement.
  - M21.26 : répondre en une lettre qui dit ce qui est gardé et pourquoi, sans inventer le droit (N21.4).
  - M21.27 : tenir son registre des traitements sans repartir de zéro (N21.5).
  - M21.28 : savoir, à son départ, ce qui reste et jusqu'à quand (N21.8, N21.9).
- **Le gérant d'un établissement (responsable).**
  - M21.29 : noter une demande reçue au comptoir, depuis la fiche du client, sans voir les autres établissements (E21.4).
  - M21.30 : savoir pourquoi l'anonymisation est refusée (Q21.2).
- **Le comptable de la société** (l'administrateur de tous les établissements, coché aux finances).
  - M21.31 : préparer l'export d'une personne pour tous les établissements (IL21.2).
- **L'expert-comptable et le cabinet lié.**
  - M21.32 : aider l'employeur à répondre à un salarié qui veut copie de ses bulletins, sans lire d'autres établissements que ceux du lien (R21.2, IL21.3).
  - M21.33 : répondre des demandes sur ses propres dossiers (vigilance, travaux), dans l'espace du cabinet (N21.1).
  - M21.34 : être prévenu d'une rectification ou d'un effacement qui touche ses travaux (art. 19 [S1] ; D2).
- **Le délégué à la protection des données d'une société.**
  - M21.35 : un registre qui dise ce que PILIQI fait, avec quels sous-traitants et quelles mesures (N21.5) ;
  - M21.36 : les avis de violation, gardés et datés (N21.7) ;
  - M21.37 : le contrat de sous-traitance, versionné (CG21.1).
- **L'éditeur.**
  - M21.38 : transmettre une demande reçue à tort sans chercher la personne nulle part (D3, IL21.6) ;
  - M21.39 : tenir ses deux registres et sa liste de sous-traitants (D4, D5) ;
  - M21.40 : prévenir chaque société touchée par une violation sans en nommer une autre (IL21.5).
- **L'administrateur d'une sélection d'établissements qui a l'autorisation « Paie ».**
  - M21.41 : il doit lire la paie de ses établissements employeurs (`comptes-et-equipe.md`, l. 70 et 71), mais « Rémunérations » et les pièces de paie ne s'ouvrent qu'à l'administrateur de tous les établissements (l. 65). Aucun écran ne lui montre ce que la règle lui donne. → Q21.3, C21.6.

### 3.3 Les écrans et leurs états

| État | Où il se montre | Ce qui manque |
|---|---|---|
| Demande reçue, prolongée, faite, faite en partie, refusée | N21.1, N21.3 | Tout (M21.1) |
| Demande à moins de huit jours de son échéance, ou échue | « À faire » de l'espace de la société (E21.1) ; EM21.1 | Tout |
| Export d'une personne prêt, puis expiré au septième jour | N21.3 | Tout |
| Fiche anonymisée | E4.3 (module 4) | Rien |
| Fiche en « Utilisation limitée » | Fiche client (E21.4) | Tout (M21.6) |
| Anonymisation refusée : facture due, devis en cours, brouillon | N4.5 (E21.4) | Le message (Q21.2) |
| Compte fermé | C5 (module 2b) | Rien |
| Société résiliée, en conservation légale | Bandeau de l'espace de la société (module 24) ; N21.8 | L'instruction et la durée restante (M21.22) |
| Société effacée | E-mail de l'attestation (EM21.4) ; aucune connexion | Tout |
| Violation signalée à la société | N21.7, « À faire » (E21.1), EM21.2 | Tout (M21.16) |
| Exercice clos depuis dix ans, effacement proposé | « À faire » (E21.1) ; N21.6 | Tout (Q21.4) |
| Sous-traitant ultérieur annoncé, trente jours avant | « À faire » ; EM21.3 | Tout (D4) |

- **M21.42 · Le plan dessine la demande dans la fiche du client.** La personne qui n'est pas cliente n'y entre pas (M21.3). La page de la société, N21.1, tient toutes les demandes. La fiche garde « Noter une demande », qui en ouvre une liée à elle.

### 3.4 L'isolation

- **M21.43 · Les lectures nouvelles de la partie.** Chacune lit hors de la portée d'un établissement, ou par une tâche, et doit avoir sa ligne. Aucune ne l'a :
  - le registre des demandes et la recherche d'une personne dans toute la société (IL21.1) ;
  - l'export d'une personne (IL21.2) ;
  - l'export des pièces de paie d'un salarié par le cabinet ou l'expert-comptable (IL21.3) ;
  - la fonction unique des effacements (IL21.4) ;
  - l'avis d'une violation à chaque société (IL21.5) ;
  - la transmission d'une demande par l'éditeur (IL21.6) ;
  - le registre prérempli de la société (IL21.7).

  Elles vont dans un fichier nouveau, `donnees-personnelles.md` (LR21.1). `isolation-et-lectures.md` n'a plus que 352 caractères de marge après les études 19 et 20 : il ne reçoit que la ligne qui renvoie au fichier nouveau (LR21.2, 240 caractères).
  - `isolation-cabinets.md` est la part « cabinets et liens » des lectures ; les effacements, les exports et les violations d'une société y seraient hors de leur thème.
- Ce que l'isolation exige ici, et que les lignes portent :
  - une donnée d'un établissement ne se lit ni ne s'écrit jamais depuis un autre : la recherche se fait dans l'espace de la société, jamais dans un établissement ;
  - une demande se traite dans la société qui tient la donnée : PILIQI ne cherche jamais une personne dans plusieurs sociétés, ni ne relie deux fiches de deux sociétés ;
  - la phrase de l'éditeur ne dit pas si l'entreprise nommée est sur PILIQI (D3) ;
  - aucun écran ne montre un autre établissement ou une autre société : l'avis d'une violation ne nomme ni ne compte les autres sociétés touchées ;
  - l'export d'une personne et l'attestation de départ se désignent par leur uuid, jamais par un id ni un chemin devinable ;
  - un responsable ne voit, dans son établissement, que les demandes notées depuis une fiche de son établissement.

### 3.5 La vitesse

Les effacements et les exports se font en arrière-plan, par lots, filtrés par société, ou par établissement pour une donnée d'établissement.

| Ce que l'écran montre | Écran | Table ou index lu | Écrit quand | Au cahier 2 |
|---|---|---|---|---|
| Demandes ouvertes et leur échéance | N21.1, « À faire » | `demandes_personnes` sur (societe_id, etat, echeance_le) | À la note, à chaque changement d'état | Non : table à écrire (M21.44) |
| Personnes trouvées par la recherche | N21.3 | `clients` sur (etablissement_id, nom) et un index sur l'adresse e-mail en minuscules ; `contacts_fournisseurs` (étude 20) ; vingt par page | — | `clients` oui, index à ajouter ; `contacts_fournisseurs` sur la branche seulement |
| Lignes du livre d'une personne | N21.3 | `rachats` sur (etablissement_id, nom du vendeur), pour qui lit le livre | — | `rachats` oui, index à ajouter |
| Pièces de paie d'un salarié | N21.3, R21.2 | `pieces_paie` sur (societe_id, etablissement_id, salarie_nom) | Au dépôt | Oui, index à ajouter |
| Export d'une personne et son état | N21.3 | `exports_personnes` sur (societe_id, uuid) | À la préparation, à l'effacement | Non : table à écrire |
| Violations signalées | N21.7 | `violations_signalees` sur (societe_id, signalee_le) | À l'avis de l'éditeur | Non : table à écrire |
| Registre prérempli | N21.5 | Activités des établissements, partages du lien, référentiel des sous-traitants | À la demande du PDF | `etablissements` oui ; `sous_traitants_ulterieurs` non (référentiel du site) |
| Exercices clos depuis dix ans | « À faire » | `exercices` sur (societe_id, clos_le) | Chaque nuit | Oui |
| Durées affichées | N21.6 | Aucune : texte versionné | — | — |

### 3.6 Le lot du code

- **M21.44 · Tables à écrire dans `cahier/2` avant le code.**
  - `demandes_personnes` (société) remplace `demandes_donnees_personnelles` du plan (établissement). Ses colonnes :
    - uuid, personne nommée, natures (ensemble fermé), reçue le, canal ;
    - échéance, prolongée le et son motif, état, motifs des données gardées ;
    - réponse (PDF et empreinte), auteur de chaque geste, établissements visés ;
    - fiche d'origine (client, en clé composée (etablissement_id, client_id)) ;
    - unicité (societe_id, id) ; effacée cinq ans après la réponse.
  - `exports_personnes` (société) : uuid, demande, établissements, fichier et empreinte, préparé le, effacé le, auteur.
  - `violations_signalees` (société) : uuid, avis de l'éditeur, dates, contenu par étapes, lu le, lu par.
  - `clients` : `anonymise_le` (plan) et `limitee_le`, `limitee_motif`, `limitation_levee_le`.
  - `societes` : `etat_donnees` (`active`, `conservation_legale`, `effacee`), `instruction_depart` et sa date.
  - `sous_traitants_ulterieurs` : référentiel du site, versionné et daté, sans donnée d'une société.
  - Chaque table de société entre dans `app:verifier-isolation`.
- **Gestes**, chacun avec son jeton, au journal d'audit, chaque fiche relue dans sa portée avant toute écriture :
  - `demande_personne.noter`, `.prolonger`, `.rechercher`, `.exporter`, `.repondre` ;
  - `client.limiter`, `client.lever_limitation` ; `client.anonymiser` (existant, avec le refus de Q21.2 a) ;
  - `exercice.effacer` (accord du propriétaire, Q21.4 a) ;
  - `depart.instruire` ;
  - `violation.lire` ;
  - `paie.exporter_salarie` (cabinet et expert-comptable).
- **Services simulés** : l'antivirus (fichier d'export) ; le planificateur, pour la fonction unique des effacements ; l'envoi d'e-mail.
- **Données fictives** :
  - une demande reçue à huit jours de son échéance ;
  - une demande prolongée ;
  - une demande faite en partie (livre de police gardé) ;
  - une demande refusée (facture due) ;
  - une fiche limitée ;
  - un avis de violation à deux étapes ;
  - une société résiliée en conservation légale ;
  - un exercice clos depuis dix ans et un jour.
- **Tests**, dans `tests/Feature/DonneesPersonnelles` et `tests/Browser/DonneesPersonnelles` :
  - échéance :
    - reçue le 31/01/2027 : le 28/02/2027 ;
    - reçue le 31/01/2028 : le 29/02/2028 ;
    - reçue le 15/03/2027 : le 15/04/2027 ;
    - prolongation refusée après l'échéance ;
  - l'anonymisation refusée la veille du dernier paiement, permise le jour même ;
  - l'export : il ne contient que les établissements choisis et la personne demandée ; il est effacé au septième jour, pas au sixième ; il est refusé à un responsable pour un autre établissement ;
  - l'isolation :
    - une demande d'un autre établissement n'est jamais lue depuis un établissement ;
    - une recherche ne trouve rien dans une autre société ;
    - l'avis d'une violation ne nomme aucune autre société ;
  - la paie : l'administrateur d'une sélection ne lit que ses établissements employeurs (Q21.3 a) ;
  - le livre de police : chaque ligne lue par la recherche entre au journal des consultations ;
  - l'identité d'une ligne du livre inscrite le 26/11/2027 :
    - est lue le 25/11/2037 ;
    - est effacée le 26/11/2037 (`livre-de-police-et-occasion.md`, l. 45 ; jamais le 2038-01-01 du plan, C21.1) ;
  - groupe `concurrence` :
    - un effacement et une lecture de la même fiche ;
    - deux réponses à la même demande ;
    - deux instructions de départ ;
  - navigateur : chaque geste de N21.1 à N21.8, E21.1 à E21.4, R21.2, avec le passage du clair au sombre.
- **Lot** : L80 de `cahier/5`, dont l'« Entrée » reçoit ces tables et ces gestes, et dont les marques « À revoir » se lèvent par cette étude (C21.1, C21.2).

## 4. Décisions de droit

Chaque décision ne porte que sur un point qu'aucune règle ne tranche. Son texte est prêt à entrer dans `cahier/4`, que le coordinateur numérote.

### Texte de D1

```markdown
## D1 · Les demandes des personnes : un registre de la société, une échéance, une réponse écrite

**Question.** Où une société note-t-elle la demande d'une personne qui exerce ses droits, comment PILIQI en suit-il le délai, et que garde-t-il de la demande et de sa réponse ?

**Décision de Claude.**
- La société répond des données de son activité ; PILIQI l'aide sans répondre à sa place ni écrire à la personne.
- La demande se note dans la page « Données personnelles » de l'espace de la société. Seuls le propriétaire et l'administrateur de tous les établissements y ont accès (Q21.1 a). Un responsable peut aussi la noter depuis la fiche d'un client, par « Noter une demande ».
- Elle porte la personne, ses natures (accès, rectification, effacement, limitation, opposition, portabilité), sa date de réception et son canal.
- L'échéance est la réception plus un mois, au même quantième, ou au dernier jour du mois qui n'en a pas, en jours civils de la société. Une prolongation de deux mois au plus se note avant l'échéance, avec son motif, et la lettre qui l'annonce se prépare.
- États : « Reçue », « Prolongée », « Faite », « Faite en partie », « Refusée ». Une donnée gardée porte son motif.
- La réponse est un PDF daté, téléchargé et envoyé par la société.
- PILIQI ne demande ni ne garde aucune copie d'une pièce d'identité.
- La demande et sa réponse s'effacent cinq ans après la réponse. L'export d'une personne s'efface au septième jour.

**Pourquoi**
- Le responsable répond « dans un délai d'un mois à compter de la réception de la demande », prolongeable de deux mois, la personne en étant informée dans le premier mois. Sans suite, il dit pourquoi, avec la réclamation à la CNIL et le recours au juge (RGPD, art. 12, § 3 et 4).
- Une personne écrit à l'entreprise, seul responsable, et non à un établissement : la demande d'accès vise toutes ses données chez ce responsable (art. 15).
- Un justificatif d'identité ne se demande qu'en cas de doute raisonnable (art. 12, § 6) ; la CNIL veut qu'il soit supprimé « dès qu'il a été fait droit à la demande ». Elle admet de garder la réponse « à des fins de preuve, dans la limite du délai de prescription applicable » (référentiel « Gestion des activités commerciales »).
- Les actions personnelles se prescrivent par cinq ans (C. civ., art. 2224).
- Les registres de la société et l'échéance au même quantième suivent le cas de référence du plan (reçue le 2027-01-31, échéance le 2027-02-28).

**Ce que PILIQI fait**
1. La page « Données personnelles » de l'espace de la société : la liste des demandes, leurs états et leurs échéances. La même page existe dans l'espace d'un cabinet, pour ses propres dossiers.
2. « Noter une demande », depuis la page ou depuis la fiche d'un client.
3. La fiche d'une demande offre :
   - la recherche de la personne dans les établissements (IL21.1) ;
   - l'export d'une personne (IL21.2) ;
   - les gestes de chaque droit (D2) ;
   - la prolongation et la réponse.
4. L'« À faire » montre chaque demande ouverte. À huit jours de l'échéance, un e-mail prévient le propriétaire (EM21.1).
5. La réponse en PDF dit ce qui a été fait, ce qui est gardé, pourquoi et jusqu'à quand ; elle rappelle la réclamation à la CNIL et le recours au juge.
6. La fonction unique des effacements efface la demande et sa réponse cinq ans après la réponse, et l'export au septième jour.
7. Règles : `donnees-personnelles.md` (LR21.1), `caisse-et-clotures.md` (LR21.3).

**Ce sur quoi repose la décision (à confirmer)**
- RGPD, art. 12, § 3, 4 et 6, et art. 15 : lus mot pour mot le 13/12/2026 (EUR-Lex, version française).
- CNIL, référentiel « Gestion des activités commerciales » : relu le 13/12/2026 (copie de l'étude 20), passages sur l'exercice des droits et les pièces d'identité.
- Code civil, art. 2224, édition du 29/07/2026 de codes.droit.org : lu le 13/12/2026.
- Le calcul du mois au même quantième suit le plan ; le règlement (CEE, Euratom) n° 1182/71 sur les délais n'est pas relu.

**Questions au professionnel**
- Cinq ans après la réponse est-il la bonne durée de preuve d'une demande ?
- Le délai d'un mois court-il de la réception, même quand la société doit d'abord lever un doute sur l'identité ?

**État.** Décision prise le 13/12/2026 (étude de complétude de la partie 21), sous Q21.1 a. Règles à écrire (LR21.1, LR21.3). Maquette : N21.1 à N21.4, E21.1, E21.4. Réponse d'un professionnel : en attente.
```

### Texte de D2

```markdown
## D2 · Ce que fait chaque droit, personne par personne

**Question.** Pour chaque personne dont PILIQI garde une donnée pour une société, que donnent l'accès, la rectification, l'effacement, la limitation, l'opposition et la portabilité, et que garde la loi ?

**Décision de Claude.**
- Accès et portabilité : l'export d'une personne, pour les établissements choisis, en CSV et en PDF dans un ZIP. Il contient :
  - ses fiches (client, contact d'un fournisseur), avec l'origine d'une fiche créée par un import (date, source déclarée ; D5 de l'étude de la partie 19) ;
  - la liste de ses documents avec leurs PDF (ventes, devis et leur page de réponse, contrats de location, séjours dont elle est le client) ;
  - ses lignes du livre de police, pour qui lit le livre ;
  - ses pièces de paie, pour qui lit la paie.
- Rectification : la fiche se corrige. Un document émis ne change jamais : une erreur s'y corrige par un avoir et un nouveau document.
- Effacement et opposition : la fiche s'anonymise. Ce que la loi oblige à garder reste, et la réponse le dit :
  - les documents, dix ans ;
  - l'identité du livre de police, dix ans après l'inscription ;
  - les pièces de paie, dix ans ;
  - les échanges, dix ans.
- L'anonymisation est refusée tant que le client a une facture due, un devis envoyé sans réponse ou un brouillon (Q21.2 a).
- Limitation : la fiche prend « Utilisation limitée », avec son motif. Elle ne se choisit plus sur un document nouveau, hors l'avoir d'un de ses documents, jusqu'à sa levée notée.
- La fiche d'un client entrepreneur individuel s'anonymise comme celle d'un particulier, son SIREN restant.
- Le nom de contact d'un client professionnel s'efface trois ans après le dernier document, paiement ou changement de la fiche.
- La société prévient son cabinet lié ou son expert-comptable déclaré d'une rectification ou d'un effacement par un message. PILIQI le lui propose à la réponse.
- Les autres personnes ont la même réponse : leurs données sont dans des documents que la loi garde, et l'export les montre.
  - Cela vaut pour le salarié, le voyageur, le locataire, le signataire d'un devis, le destinataire d'un ticket et le membre d'une équipe nommé sur un document.
  - Pour le membre d'une équipe, son compte relève de l'éditeur (`comptes-et-equipe.md`, l. 26).

**Pourquoi**
- L'effacement cède à l'obligation légale et à la défense d'un droit en justice (RGPD, art. 17, § 3, b et e).
- La limitation suspend tout traitement hors la conservation (art. 18, § 1 et 2).
- Des données qui ne viennent pas de la personne, l'accès donne « toute information disponible quant à leur source » (art. 15, § 1, g) : c'est l'origine d'un client importé.
- La portabilité veut un format « structuré, couramment utilisé et lisible par machine » (art. 20, § 1) : le CSV l'est.
- Le responsable notifie la rectification, l'effacement ou la limitation à chaque destinataire (art. 19).
- L'opposition vaut contre un traitement fondé sur l'intérêt légitime (art. 21, § 1). PILIQI ne fait aucune prospection : l'opposition à la garde d'une fiche se traite comme son effacement.
- Aucun texte ne fixe la durée du nom de contact d'un client professionnel.
  - Le référentiel de la CNIL « Gestion des activités commerciales » garde les données nécessaires au contrat pendant la relation, puis en archive, sous une obligation légale ou pour la preuve, « dans la limite du délai de prescription applicable ».
  - Il garde « les données des clients utilisées à des fins de prospection commerciale » « pendant la relation commerciale, puis pour une durée de trois ans à compter de la fin de la relation commerciale ».
  - PILIQI ne fait aucune prospection : il reprend ces trois ans par analogie, la fin de la relation mesurée au dernier document, paiement ou changement de la fiche. Les documents, où le nom figure, restent dix ans.
  - Le contact d'un fournisseur a le même délai, compté de l'archivage de sa fiche (D3 de l'étude de la partie 20).

**Ce que PILIQI fait**
1. La fiche d'une demande propose, pour chaque fiche trouvée, les gestes de ses natures.
2. « Limiter l'utilisation » et « Lever la limitation » sur la fiche d'un client.
3. La fiche d'un entrepreneur individuel entre dans « Fiches à anonymiser ». Le nom de contact d'un client professionnel s'efface seul, à son terme.
4. La réponse liste, par catégorie, ce qui est gardé et son texte de loi.
5. Règles : `catalogue.md` (LR21.4), `donnees-personnelles.md` (LR21.1), `caisse-et-clotures.md` (LR21.3).

**Ce sur quoi repose la décision (à confirmer)**
- RGPD, art. 15, § 1, g, et art. 17 à 21 : lus mot pour mot le 13/12/2026 (EUR-Lex).
- CNIL, référentiel « Gestion des activités commerciales » : relu le 13/12/2026 (copie de l'étude 20), passage sur les durées de conservation des données des clients et des prospects.
- Code de commerce, L. 123-22 ; LPF, L. 102 B ; code pénal, R. 321-6-1 ; code du travail, L. 3243-4 : lus le 13/12/2026 (codes.droit.org).

**Questions au professionnel**
- Un devis envoyé sans réponse justifie-t-il de refuser l'effacement, ou seulement une facture due ?
- La limitation doit-elle empêcher aussi les relances d'une facture due ?
- Trois ans après la fin de la relation conviennent-ils pour le nom de contact d'un client professionnel, ou faut-il cinq ans, la prescription des obligations entre commerçants (C. com., L. 110-4, cité par l'étude 20, non relu ici) ?

**État.** Décision prise le 13/12/2026 (étude de complétude de la partie 21), sous Q21.2 a. Règles à écrire (LR21.1, LR21.3, LR21.4). Maquette : N21.3, E21.4. Réponse d'un professionnel : en attente.
```

### Texte de D3

```markdown
## D3 · Une demande qui arrive à l'éditeur

**Question.** Que fait l'éditeur d'une demande qu'une personne lui adresse sur des données qu'une société tient dans PILIQI ?

**Décision de Claude.**
- Pour les données dont il est responsable (comptes, connexion, double authentification, vérification, preuve des conditions), l'éditeur répond lui-même dans le mois (`comptes-et-equipe.md`, l. 28).
- Pour les données d'une société, il transmet la demande à la société que la personne nomme, désignée par son SIREN ou sa dénomination exacte. Elle arrive dans son « À faire », et un e-mail prévient le propriétaire (EM21.3).
- Il ne cherche jamais la personne dans les données d'une société, ni dans plusieurs.
- Il répond à la personne : « Si cette entreprise utilise PILIQI, nous lui avons transmis votre demande : c'est elle qui vous répond. »

**Pourquoi**
- Le sous-traitant aide le responsable à répondre aux demandes (RGPD, art. 28, § 3, e). Il ne traite que sur instruction (art. 28, § 3, a) : il ne fouille pas une société pour une personne.
- La phrase ne dit pas si l'entreprise est sur PILIQI. Aucun écran ni aucun message ne laisse deviner l'existence d'une société (`CLAUDE.md`, « Produit »).

**Ce que PILIQI fait**
1. Une procédure de l'éditeur, « Transmettre une demande », dans son espace (partie 25) : SIREN ou dénomination, texte de la demande.
2. La demande s'écrit dans l'« À faire » de la seule société désignée (IL21.6). La société la note ensuite comme toute demande (D1).
3. Chaque transmission s'inscrit au journal de l'éditeur.

**Ce sur quoi repose la décision (à confirmer)**
- RGPD, art. 28, § 3, a et e : lus mot pour mot le 13/12/2026 (EUR-Lex).

**Questions au professionnel**
- L'éditeur doit-il garder la demande transmise, et combien de temps ?

**État.** Décision prise le 13/12/2026 (étude de complétude de la partie 21). Règle à écrire (LR21.1). Écran : procédure de l'éditeur (partie 25) ; EM21.3. Réponse d'un professionnel : en attente.
```

### Texte de D4

```markdown
## D4 · Le contrat de sous-traitance et les sous-traitants ultérieurs

**Question.** Quel contrat lie l'éditeur à chaque société pour les données qu'il traite pour elle, et comment la société connaît-elle et accepte-t-elle les sous-traitants de PILIQI ?

**Décision de Claude.**
- Le contrat de sous-traitance est une annexe des conditions générales, acceptée avec elles par le propriétaire à l'inscription, et de nouveau à chaque version.
- Il reprend les clauses types de la décision d'exécution (UE) 2021/915, avec l'autorisation générale des sous-traitants ultérieurs (clause 7.7, option 2).
- Leur liste est publique : nom, service, lieu des données. Un ajout ou un remplacement s'annonce trente jours avant, par e-mail au propriétaire et dans son « À faire » ; la société peut s'y opposer et résilier sans frais.
- PILIQI n'a aucun sous-traitant ultérieur hors de l'Union européenne.
- Ce qu'il traite pour la société, et à quel titre :
  - sous-traitants ultérieurs : Scaleway (hébergement et sauvegardes, Paris), le prestataire d'e-mail (à nommer, dans l'Union) et le partenaire EDI de la télétransmission de la CA3 ;
  - pour les traitements dont l'éditeur est responsable, ce sont ses propres prestataires (vérification par l'INSEE et l'INPI, envoi recommandé, annuaire de l'Ordre) ;
  - SUPER PDP est la plateforme agréée que la société désigne par son accord formel : c'est un destinataire choisi par elle, non un sous-traitant de PILIQI ;
  - l'antivirus tourne sur les serveurs de PILIQI : ce n'est pas un service extérieur.

**Pourquoi**
- Le traitement par un sous-traitant est régi par un contrat qui fixe l'objet, la durée, la nature, la finalité, les données et les personnes, et les engagements a à h (RGPD, art. 28, § 3).
- Une autorisation générale oblige le sous-traitant à informer de tout ajout ou remplacement, pour que le responsable puisse s'y opposer (art. 28, § 2).
- Le contrat peut reposer sur les clauses types de la Commission (art. 28, § 6 et 7 ; décision d'exécution (UE) 2021/915). Elles prévoient la notification des violations (clause 9), et la suppression ou le renvoi des données au choix du responsable à la fin (clause 10).
- La CNIL déconseille de commencer une prestation avant ce contrat (guide du sous-traitant, 2017).
- Un transfert hors de l'Union demande une décision d'adéquation ou des garanties (art. 44 à 46). Le cadre des États-Unis (décision du 10/07/2023) a été confirmé par le Tribunal (T-553/23, 03/09/2025), mais un pourvoi est pendant (C-703/25 P). Ne rien transférer évite ce risque.
- L'accord formel qui désigne la plateforme agréée se signe par le représentant légal (`facture-electronique.md`, l. 22).

**Ce que PILIQI fait**
1. Le contrat (CG21.1 à CG21.6) et la page publique « Sous-traitants de PILIQI » (N21.10).
2. L'annonce d'un changement : e-mail et « À faire », trente jours avant (EM21.3).
3. La liste versionnée et datée, sans donnée d'une société (`sous_traitants_ulterieurs`).
4. Règles : `donnees-personnelles.md` (LR21.1) ; `outillage.md`, l. 71, déjà en accord.

**Ce sur quoi repose la décision (à confirmer)**
- RGPD, art. 28 et 44 à 46 : lus mot pour mot le 13/12/2026 (EUR-Lex).
- Décision d'exécution (UE) 2021/915 du 04/06/2021 : lue le 13/12/2026 (EUR-Lex, résumé de l'outil de lecture, avec des citations courtes).
- CNIL, « Guide du sous-traitant » (septembre 2017) : lu en résumé le 13/12/2026, par recherche.
- Tribunal de l'Union, T-553/23, Latombe, 03/09/2025, et pourvoi C-703/25 P du 31/10/2025 : lus en résumé le 13/12/2026 (EUR-Lex, par recherche). L'issue du pourvoi n'est pas connue.

**Questions au professionnel**
- Trente jours de préavis suffisent-ils ?
- SUPER PDP est-il bien un destinataire désigné par la société, et non un sous-traitant ultérieur de PILIQI ?

**État.** Décision prise le 13/12/2026 (étude de complétude de la partie 21). Règle à écrire (LR21.1). Pages légales : CG21.1 à CG21.6, N21.10. Réponse d'un professionnel : en attente.
```

### Texte de D5

```markdown
## D5 · Les registres des traitements

**Question.** Quels registres tient l'éditeur, et comment PILIQI aide-t-il la société à tenir le sien ?

**Décision de Claude.**
- L'éditeur tient deux registres, écrits et versionnés dans le dépôt de l'éditeur :
  - celui de ses traitements : comptes, connexion, vérification, abonnements, site public ;
  - celui des catégories de traitements qu'il fait pour les sociétés.
- « Données personnelles » donne à la société, en PDF, le registre prérempli des traitements qu'elle fait dans PILIQI, d'après les activités de ses établissements et les partages de son lien :
  - ventes et clients ; caisse ; devis à distance ;
  - livre de police ; hébergement et taxe de séjour ; location ;
  - achats et fournisseurs ; paie ; équipe.
- Chaque traitement y porte ses finalités, ses personnes, ses données, ses destinataires (cabinet lié, expert-comptable déclaré, plateforme agréée, administration, sous-traitants de PILIQI), ses durées et les mesures de sécurité de PILIQI.
- La société le complète de ce qu'elle fait hors de PILIQI.

**Pourquoi**
- Chaque responsable tient le registre de ses traitements, avec les mentions a à g ; chaque sous-traitant, celui des catégories de traitements faits pour chacun de ses clients (RGPD, art. 30, § 1 et 2). La CNIL dit qu'un sous-traitant qui est aussi responsable en tient deux.
- L'exemption des moins de 250 personnes ne vaut pas pour un traitement qui n'est pas occasionnel (art. 30, § 5) : la gestion des clients d'un commerce ne l'est pas.
- Le sous-traitant aide le responsable à respecter ses obligations (art. 28, § 3, f).

**Ce que PILIQI fait**
1. « Registre des traitements » dans « Données personnelles » : un PDF daté (N21.5), préparé à la demande, sans donnée d'une personne (IL21.7).
2. Ses durées sont celles des règles. Sa liste de sous-traitants est celle de D4.

**Ce sur quoi repose la décision (à confirmer)**
- RGPD, art. 28, § 3, f, et art. 30 : lus mot pour mot le 13/12/2026 (EUR-Lex).
- CNIL, « Guide du sous-traitant » (2017) : lu en résumé le 13/12/2026.

**Questions au professionnel**
- Le registre prérempli doit-il aussi porter une analyse des risques pour les traitements du livre de police et de la paie ?

**État.** Décision prise le 13/12/2026 (étude de complétude de la partie 21). Règle à écrire (LR21.1). Maquette : N21.5. Réponse d'un professionnel : en attente.
```

### Texte de D6

```markdown
## D6 · La violation de données, du côté de la société

**Question.** Quand une violation touche des données que PILIQI traite pour une société, que reçoit la société, quand, et que garde-t-elle ?

**Décision de Claude.**
- PILIQI prévient chaque société touchée dans les 24 heures de sa connaissance de la violation, par un e-mail à son propriétaire et dans son « À faire » (EM21.2).
- L'avis dit ce qu'il sait de ce que demande l'article 33, § 3 :
  - la nature de la violation ;
  - les catégories et le nombre approximatif de personnes et d'enregistrements ;
  - les conséquences probables ;
  - les mesures prises ;
  - le point de contact.

  Il se complète par étapes, chaque étape datée.
- Chaque avis reste dans « Données personnelles », « Violations signalées », lu et daté : c'est la documentation de la société.
- L'avis ne nomme ni ne compte jamais une autre société touchée.

**Pourquoi**
- Le sous-traitant notifie au responsable « dans les meilleurs délais » (RGPD, art. 33, § 2). Le responsable notifie la CNIL « si possible, 72 heures au plus tard après en avoir pris connaissance » (art. 33, § 1) : vingt-quatre heures lui en laissent quarante-huit.
- Les informations peuvent venir par étapes (art. 33, § 4). Le responsable documente toute violation (art. 33, § 5) ; la CNIL rappelle qu'une violation non notifiée se documente aussi.
- Les clauses types prévoient cette notification (décision d'exécution (UE) 2021/915, clause 9).

**Ce que PILIQI fait**
1. La procédure de l'éditeur (`developpement.md`, l. 103 ; partie 25) écrit l'avis de chaque société, une société à la fois (IL21.5).
2. « Violations signalées » (N21.7) : la liste des avis et de leurs étapes.
3. La société notifie elle-même la CNIL quand elle le doit, par le téléservice de la CNIL.

**Ce sur quoi repose la décision (à confirmer)**
- RGPD, art. 4, 12), 33 et 34 : lus mot pour mot le 13/12/2026 (EUR-Lex).
- CNIL, « Notifier une violation de données personnelles » (24/05/2018) : lu le 13/12/2026.

**Questions au professionnel**
- Vingt-quatre heures sont-elles tenables pour l'éditeur, la nuit et le week-end ?

**État.** Décision prise le 13/12/2026 (étude de complétude de la partie 21) ; complète cahier/4 · R27. Règle à écrire (LR21.1). Maquette : N21.7, EM21.2. Réponse d'un professionnel : en attente.
```

### Texte de D7

```markdown
## D7 · Les données protégées : numéro de sécurité sociale, pièce d'identité, mineurs

**Question.** Que fait PILIQI du numéro de sécurité sociale des salariés, des pièces d'identité et des données d'un mineur ?

**Décision de Claude.**
- Le numéro de sécurité sociale (NIR) n'est que dans les fichiers de paie déposés (DSN, bulletins). PILIQI ne le lit, ne l'extrait, ne l'affiche ni ne le cherche jamais. Il n'a aucune colonne, et la recherche d'une personne ne le prend pas.
- PILIQI ne demande ni ne garde aucune copie d'une pièce d'identité, hors les pièces déposées pour la procédure de vérification de l'éditeur, effacées à sa décision. Le livre de police garde la nature, le numéro, la date et l'autorité de la pièce, jamais une copie.
- Aucun service de PILIQI ne s'adresse à un mineur. Les données d'un mineur ne sont que :
  - celles qu'exige le livre de police : la case de majorité, et la personne qui consent, présente, avec sa pièce ;
  - le nombre des exonérés d'un séjour, sans identité.

**Pourquoi**
- Le décret n° 2019-341 permet aux employeurs et à leurs tiers mandatés d'utiliser le NIR pour leurs déclarations sociales et leur paie (art. 2). La CNIL rappelle qu'il n'autorise pas tout traitement, que la minimisation s'applique, et qu'un prestataire agit sur instruction (« Le décret cadre NIR en questions »). Les États peuvent encadrer le numéro national (RGPD, art. 87).
- Le référentiel de la CNIL sur les ressources humaines garde les éléments d'identification du salarié six ans glissants après la DSN. PILIQI garde les pièces de paie dix ans (`caisse-et-clotures.md`, l. 111).
- Le livre de police exige l'identité du vendeur et de qui consent pour un mineur (code pénal, R. 321-3 et R. 321-5). Il en interdit la copie au-delà de ce qui est demandé (`livre-de-police-et-occasion.md`, l. 34).
- L'article 45 de la loi n° 78-17 ne vise que le consentement d'un mineur à un service de la société de l'information qui lui est offert directement. PILIQI n'en offre aucun.
- L'état de la taxe de séjour ne porte que des nombres de personnes et de nuitées (CGCT, L. 2333-34, III).

**Ce que PILIQI fait**
1. Aucune colonne, aucun index et aucun journal ne porte le NIR. Les fichiers de paie restent chiffrés au repos, chaque ouverture au journal d'audit (`emails-audit-fichiers.md`, l. 37).
2. La recherche d'une personne (IL21.1) cherche par nom et adresse e-mail seulement.
3. La politique de confidentialité le dit (PC21.8, PC21.9).
4. Règle : `donnees-personnelles.md` (LR21.1).

**Ce sur quoi repose la décision (à confirmer)**
- Décret n° 2019-341, art. 2 : lu en résumé le 13/12/2026 (Légifrance refuse la lecture automatique ; page de la CNIL du 11/05/2020 lue).
- CNIL, référentiel « Gestion des ressources humaines » (02/04/2026, mis à jour le 20/05/2026) : lu en résumé le 13/12/2026.
- Loi n° 78-17, art. 45 et 82 : lus en résumé le 13/12/2026 (texte de la CNIL, version du 15/11/2024).
- Code pénal, R. 321-6-1 (édition du 20/11/2026) et CGCT, L. 2333-34 (édition du 29/11/2026) : lus le 13/12/2026.

**Questions au professionnel**
- Un éditeur qui garde la DSN et les bulletins sans en lire le NIR est-il un « tiers mandaté » au sens de l'article 2 du décret ?

**État.** Décision prise le 13/12/2026 (étude de complétude de la partie 21) ; complète cahier/4 · R183. Règle à écrire (LR21.1). Réponse d'un professionnel : en attente.
```

### Texte de D8

```markdown
## D8 · La liste fermée des effacements reçoit les durées de la partie 21

**Question.** Que doit ajouter la liste fermée des effacements de « Caisse et clôtures » pour que tout ce que la partie 21 efface y figure ?

**Décision de Claude.** La liste fermée reçoit quatre lignes :
- les demandes et leurs réponses, cinq ans après la réponse, et l'export d'une personne, au septième jour ;
- le nom de contact d'un client professionnel, trois ans après le dernier document, paiement ou changement de sa fiche ;
- les documents, pièces, échanges et journaux d'un exercice clos depuis dix ans, sur l'accord du propriétaire (Q21.4 a) ;
- le renvoi aux durées de l'inscription, de la vérification et de la connexion de « E-mails, journal d'audit, téléchargements, fichiers reçus ».

**Pourquoi**
- « Seules s'effacent » (`caisse-et-clotures.md`, l. 112) interdit tout effacement absent de la liste.
- Les données ne se gardent pas au-delà de leur finalité (RGPD, art. 5, § 1, e).

**Ce que PILIQI fait**
1. La fonction unique des effacements (IL21.4) tient chaque ligne, une portée à la fois, au journal des tâches.
2. Règle : `caisse-et-clotures.md` (LR21.3).

**Ce sur quoi repose la décision (à confirmer)**
- RGPD, art. 5, § 1, e : lu le 13/12/2026 (EUR-Lex). Code civil, art. 2224 : lu le 13/12/2026.

**Questions au professionnel**
- Aucune autre que celles de D1, D2 et Q21.4.

**État.** Décision prise le 13/12/2026 (étude de complétude de la partie 21). Règle à écrire (LR21.3). Réponse d'un professionnel : en attente.
```

### Texte de D9

```markdown
## D9 · Le départ d'une société : états, instruction, attestation

**Question.** Une fois une société résiliée, que voit-elle, qui choisit le sort de ses données, et que reste-t-il d'une société effacée ?

**Décision de Claude.**
- La société résiliée lit « Résiliée · conservation légale ». Son espace reste en lecture seule (`societe-et-etablissements.md`, l. 18 à 23).
- L'export complet prêt, le propriétaire choisit :
  - « Effacer maintenant », par la double authentification et le nom de la société retapé ;
  - ou « Garder jusqu'aux délais légaux ».

  Sans choix, la donnée se garde jusqu'à son délai (`caisse-et-clotures.md`, l. 128).
- La société effacée ne garde que sa ligne : SIREN, dates d'inscription, de résiliation et d'effacement. Le SIREN sert à ne jamais redonner un numéro d'établissement (`isolation-et-lectures.md`, l. 117).
- L'attestation de départ se télécharge depuis l'e-mail qui l'annonce, par un lien désigné par son uuid, valable 30 jours (EM21.4).
- Chaque choix s'inscrit au journal de l'éditeur, gardé avec ses propres pièces.

**Pourquoi**
- Au terme de la prestation, le sous-traitant supprime ou renvoie les données « selon le choix du responsable du traitement », sauf conservation exigée par la loi (RGPD, art. 28, § 3, g).
- Les clauses types font certifier la suppression (décision d'exécution (UE) 2021/915, clause 10).
- La réversibilité est déjà décidée (`outillage.md`, l. 73).

**Ce que PILIQI fait**
1. N21.8 : « Après votre départ », l'export complet et le choix.
2. N21.9 : l'attestation de départ, en PDF. Pour chaque catégorie, elle dit ce qui est effacé, ce qui est gardé, pourquoi et jusqu'à quand.
3. Règle : `donnees-personnelles.md` (LR21.1).

**Ce sur quoi repose la décision (à confirmer)**
- RGPD, art. 28, § 3, g : lu le 13/12/2026. Décision d'exécution (UE) 2021/915, clause 10 : lue le 13/12/2026 (résumé de l'outil de lecture).

**Questions au professionnel**
- Une société qui a choisi « Garder jusqu'aux délais légaux » peut-elle encore choisir l'effacement plus tard ?

**État.** Décision prise le 13/12/2026 (étude de complétude de la partie 21) ; complète cahier/4 · S11. Règle à écrire (LR21.1). Maquette : N21.8, N21.9, EM21.4. Réponse d'un professionnel : en attente.
```

### Compléments d'entrées existantes de `cahier/4`

- **R46 (données personnelles d'un client).**
  - Ce que PILIQI fait, nouveau point : « L'anonymisation est refusée tant que le client a une facture due, un devis envoyé sans réponse ou un brouillon ; une fiche se limite ; un client entrepreneur individuel s'anonymise comme un particulier ; le nom de contact d'un client professionnel s'efface trois ans après le dernier document (D2 de l'étude de la partie 21). »
  - État : « Complétée le 13/12/2026 (étude de complétude de la partie 21). »
- **R25 (durées de l'inscription, de la vérification et de la connexion).**
  - Ce que PILIQI fait, nouveau point : « La liste fermée de « Caisse et clôtures » renvoie à ces durées (D8 de l'étude de la partie 21). »
- **R27 (violation de données).**
  - Questions au professionnel, réponse proposée : « La société est prévenue de toute violation qui touche ses données, dans les 24 heures (D6 de l'étude de la partie 21). »
  - État : « Complétée le 13/12/2026. »
- **R23 (rôles).**
  - Ce que PILIQI fait, nouveau point : « Le contrat de sous-traitance, annexe des conditions générales, reprend les clauses types (UE) 2021/915 (D4 de l'étude de la partie 21). »
- **R183 (données du lien).**
  - Ce que PILIQI fait, nouveau point : « Le NIR n'est que dans les fichiers de paie : PILIQI ne le lit jamais (D7 de l'étude de la partie 21). »
- **S11 (départ).**
  - Ce que PILIQI fait, nouveau point : « États « Résiliée · conservation légale » et « Effacée » ; instruction du propriétaire ; attestation de départ (D9 de l'étude de la partie 21). »
- **S22 (identité du vendeur).**
  - Aucun complément. La règle installée (dix ans après l'inscription, au jour anniversaire) l'emporte sur le cas du plan et de L80 (C21.1).

### Lignes du tableau récapitulatif

| Repère | Sujet | Décision | Règles | Maquette |
|---|---|---|---|---|
| D1 | Demandes des personnes | Registre de la société, échéance à un mois, réponse en PDF, cinq ans | `donnees-personnelles.md`, `caisse-et-clotures.md` | N21.1 à N21.4, E21.1, E21.4 |
| D2 | Chaque droit | Export, rectification par avoir, anonymisation, limitation, contacts professionnels | `catalogue.md`, `donnees-personnelles.md` | N21.3, E21.4 |
| D3 | Demande reçue par l'éditeur | Transmise à la société nommée, sans recherche | `donnees-personnelles.md` | EM21.3, partie 25 |
| D4 | Contrat de sous-traitance | Clauses types 2021/915, option 2, trente jours, rien hors de l'Union | `donnees-personnelles.md` | CG21.1 à CG21.6, N21.10 |
| D5 | Registres | Deux registres de l'éditeur ; registre prérempli de la société | `donnees-personnelles.md` | N21.5 |
| D6 | Violation côté société | Avis en 24 heures, par étapes, gardé | `donnees-personnelles.md` | N21.7, EM21.2 |
| D7 | Données protégées | NIR jamais lu ; aucune copie de pièce ; mineurs | `donnees-personnelles.md` | PC21.8, PC21.9 |
| D8 | Liste fermée | Quatre lignes nouvelles | `caisse-et-clotures.md` | N21.6 |
| D9 | Départ | États, instruction, attestation | `donnees-personnelles.md` | N21.8, N21.9, EM21.4 |

## 5. Questions à l'éditeur

Chaque question porte une option a recommandée, qui s'applique sans réponse. Aucune ne contredit une décision écrite de l'éditeur, sauf ce que dit Q21.3 b.

### Q21.1 · Où se tient la liste des demandes d'une personne ?

**Écrans.** N21.1 à N21.3 ; E21.4.

**Le contexte.**
- La société est un seul responsable : une personne lui écrit, non à un établissement (M21.2).
- Le plan note la demande dans l'établissement du client, et propose seulement (RP2) une recherche dans toute la société pour le propriétaire.

**Les options.**
- **a. Recommandée : dans l'espace de la société, page « Données personnelles », pour le propriétaire et l'administrateur de tous les établissements.**
  - Le responsable d'un établissement note une demande depuis la fiche d'un client ; il ne voit que les demandes nées dans son établissement.
  - La recherche de la personne lit tous les établissements de la société, au journal d'audit (IL21.1).
  - Conséquences : une table de société, une page, une ligne d'isolation ; la réponse couvre toute la société.
- **b. Dans chaque établissement, comme le plan.**
  - Conséquences : rien de nouveau hors de l'établissement. La société répond établissement par établissement, au risque d'oublier une donnée ; une personne qui n'est pas cliente n'a pas de place.
- **c. Aucune liste : seulement les gestes existants** (export et anonymisation de la fiche).
  - Conséquences : rien à coder. Aucune échéance n'est suivie ; la société ne peut prouver sa réponse.

### Q21.2 · Anonymiser la fiche d'un client qui doit encore ?

**Écrans.** N4.5 (E21.4) ; N21.3.

**Le contexte.**
- Le droit à l'effacement cède devant la défense d'un droit en justice (art. 17, § 3, e [S1]).
- Le plan (DP1) refuse l'anonymisation tant qu'une facture est due, un devis en cours ou un brouillon ouvert ; la règle se tait.
- Les documents émis gardent de toute façon l'identité dix ans.

**Les options.**
- **a. Recommandée : refusée tant que le client a une facture due, un devis envoyé sans réponse ou un brouillon,** avec le message « Ce client a une facture due, un devis en cours ou un brouillon : sa fiche s'anonymisera une fois réglés ou clos. »
  - La demande passe « Faite en partie », avec ce motif ; l'« À faire » rappelle la fiche au dernier paiement.
  - Conséquences : un contrôle dans le geste existant ; les relances et le recouvrement gardent leurs coordonnées.
- **b. Toujours permise.**
  - Conséquences : la société perd l'adresse e-mail de ses relances et l'adresse de son recouvrement, alors que la loi lui permet de les garder.

### Q21.3 · L'administrateur d'une sélection d'établissements qui a l'autorisation « Paie » : où lit-il la paie ?

**Écrans.** 084 « Rémunérations » (E21.3) ; 101 « Comptes et rôles » (E21.2).

**Le contexte.**
- Décision de l'éditeur : la paie se lit par le propriétaire « et par les comptes à qui il coche l'autorisation de société « Paie » » (`comptes-et-equipe.md`, l. 70). Cette ligne, écrite le 08/12/2026 (commit a1de4c1f), ne porte pas la mention « décision de Claude » : elle compte comme une décision de l'éditeur, comme toute règle sans cette mention.
- Un compte « Paie » ne lit la paie que des établissements employeurs de sa portée (l. 71). `variables_paie.saisie_par` admet un tel compte.
- Mais « Rémunérations » et les pièces de paie ne s'ouvrent qu'à l'administrateur de tous les établissements (l. 65), et « Mon cabinet » de même (l. 64).
- L'administrateur d'une sélection coché « Paie » n'a donc aucun écran pour lire ce que la règle lui donne (C21.6). Ce sont des données de salariés : moins de lecteurs, c'est moins de risque.

**Les options.**
- **a. Recommandée : « Rémunérations » s'ouvre aussi à l'administrateur d'une sélection coché « Paie », seule page des finances qu'il ouvre, pour les seuls établissements employeurs de sa portée.**
  - Ce qu'il y lit : les tuiles et les pièces de ses établissements, chaque ouverture au journal d'audit. Il n'ouvre ni « Mon cabinet » ni les échanges « Paie ».
  - Conséquences :
    - l. 65 se réécrit (LR21.5) ;
    - l. 70 et l. 71 restent telles quelles, comme la décision de l'éditeur ;
    - une requête filtrée par les établissements de sa portée, dans la société, sans ligne d'isolation nouvelle (la paie est une donnée de la société, `isolation-et-lectures.md`, l. 36) ;
    - les tests de la portée.
- **b. La case « Paie » ne se coche qu'au propriétaire et à l'administrateur de tous les établissements.**
  - Conséquences :
    - le moins de lecteurs possible ;
    - l. 71 devient sans objet ;
    - mais cette option restreint la décision de l'éditeur de la l. 70, qui laisse le propriétaire cocher « Paie » à tout compte. Choisie par l'éditeur, elle serait sa nouvelle décision ; recommandée sans réponse, elle ne s'appliquerait pas, et la question resterait ouverte.
- **c. Rien ne change.**
  - Conséquences : une case qui ne donne rien ; une règle qui donne ce qu'aucun écran ne montre.

### Q21.4 · Au bout des dix ans, que deviennent les documents d'un exercice ?

**Écrans.** « À faire » de l'espace de la société (E21.1) ; N21.6.

**Le contexte.**
- Les documents, registres et journaux « se conservent 10 ans, sans aucune purge » (`caisse-et-clotures.md`, l. 108) ; rien ne dit ce qui les suit.
- Les données ne se gardent pas au-delà de leur finalité (art. 5, § 1, e [S1]) ; la loi comptable demande dix ans (C. com., L. 123-22 [S9]).
- La société, responsable, décide de ses données ; elle peut avoir un litige en cours.

**Les options.**
- **a. Recommandée : l'« À faire » propose au propriétaire l'effacement d'un exercice clos depuis dix ans** (documents, pièces, échanges et journaux).
  - Rien ne s'efface sans son accord, inscrit au journal d'audit. Un exercice gardé se repropose chaque année.
  - Conséquences : une ligne de la liste fermée (LR21.3) ; une carte, une fenêtre de confirmation ; la chaîne d'empreintes ne couvre que ce qui reste, comme au livre de police.
- **b. Effacé d'office le lendemain du dixième anniversaire de la clôture.**
  - Conséquences : la durée est tenue sans geste ; la société perd une pièce dont elle aurait besoin pour un litige.
- **c. Gardé tant que la société est cliente.**
  - Conséquences : rien à coder ; des données gardées sans finalité, contre l'article 5.

### Q21.5 · Les professions de santé : PILIQI garde-t-il le nom des patients ?

**Écrans.** Fiche client et « Créer Facture » d'un établissement qui vend des soins (partie 4) ; aide.

**Le contexte.**
- Une facture de soins nominative peut révéler une prise en charge, donc une donnée de santé (art. 9 [S1] ; [S13]).
- Les héberger pour un tiers demande la certification HDS ([S13], lu en résumé), que PILIQI n'a pas.
- Les règles disent déjà « PILIQI n'y reçoit jamais l'identité d'un patient » pour le relevé BNC (`production-comptable-du-cabinet.md`, l. 26), et laissent les feuilles de soins au logiciel agréé SESAM-Vitale (`societe-et-etablissements.md`, l. 119).

**Les options.**
- **a. Recommandée : PILIQI ne reçoit jamais l'identité d'un patient.**
  - Dans un établissement qui vend des soins à finalité thérapeutique (motif d'exonération de `prix-et-tva.md`, l. 130), une vente à un particulier se fait sans fiche nominative.
  - L'aide dit que la note d'honoraires nominative se fait dans le logiciel de soins.
  - Conséquences : un contrôle sur la fiche et sur le document ; aucune donnée de santé hébergée ; une gêne pour un praticien qui voudrait tout facturer dans PILIQI.
- **b. L'éditeur fait certifier PILIQI HDS.**
  - Conséquences : un audit et un coût pour l'éditeur ; tout reste permis.
- **c. Rien ne change.**
  - Conséquences : un risque de données de santé hébergées sans certification.

### Q21.6 · L'éditeur désigne-t-il un délégué à la protection des données ?

**Écrans.** Pages légales (PC21.1).

**Le contexte.**
- Le délégué est obligatoire quand les activités de base sont un traitement à grande échelle de données de l'article 9 (art. 37, § 1, c [S1]).
- La paie déposée porte des absences « maladie » de nombreux salariés, mais elle n'est pas l'activité de base de PILIQI : l'obligation est incertaine (M21.13).

**Les options.**
- **a. Recommandée : un délégué désigné, interne ou externe, nommé dans la politique de confidentialité et au registre.**
  - Conséquences : un coût pour l'éditeur ; un point de contact que les sociétés et la CNIL attendent ; aucun risque de défaut de désignation.
- **b. Un point de contact « Données personnelles » seulement.**
  - Conséquences : moins de coût ; un risque si la CNIL juge l'obligation remplie.

## 6. Écrans

### Ce qui vaut pour tous les écrans de la partie (dit ici une seule fois)

- **Écrans existants (E).** Ils viennent de la maquette unique, ou d'une étude dont l'image est acceptée. Ils se gardent tels quels, à leur style, et ne reçoivent que ce qu'une règle exige, sans rien retirer ni changer d'autre (décision du 13/12/2026).
  - Sur la page de relecture, chacun montre « Tel qu'il est » à côté de « Ce que je vais faire ».
- **Écrans du cabinet (R).** Ils se modernisent au style nouveau.
- **Écrans nouveaux (N).** Ils se dessinent au style de `ecrans.md` (en-tête de page, sections à titre, tableaux, fenêtres), en clair et en sombre, à 1280 et 390 px. « Image à faire accepter. »
- **Accès.**
  - « Données personnelles » de l'espace de la société : le propriétaire et l'administrateur de tous les établissements.
  - Dans l'espace d'un cabinet : son propriétaire.
  - Dans un établissement : le responsable voit les demandes nées d'une fiche de son établissement ; le vendeur, le cabinet lié et l'expert-comptable déclaré ne voient jamais une demande.
- **Gestes.**
  - Chaque geste qui écrit porte un jeton, relit sa fiche dans sa portée avant d'écrire, et s'inscrit au journal d'audit, sans la donnée effacée.
  - Trier, filtrer une liste déjà lue, ouvrir un bloc déjà chargé ou passer d'un onglet chargé à l'autre ne change que l'affichage et n'appelle pas le serveur.
  - Chaque geste a son test en navigateur.
- **Désignation.** Une demande, un export, un avis et une attestation se désignent par leur uuid. Un uuid d'ailleurs répond « Demande introuvable dans la société. », comme un uuid inconnu.
- **Lecture seule** (société suspendue, résiliée ou révoquée) : les demandes se lisent, se notent et se répondent encore. Les obligations envers les personnes survivent (`societe-et-etablissements.md`, l. 18 à 23).
  - Hors de l'anonymisation d'une fiche, aucun geste n'écrit dans les données de l'activité.

### Écrans existants complétés

#### E21.1 · 075 « Tableau de bord » de l'espace de la société (cartes de l'« À faire »)

- **Image « Tel qu'il est »** : `modeles/ecrans/societe/075-bonjour-j-morel.webp` (vue).
- **Tel qu'il est** :
  - « Bonjour J. Morel » ;
  - quatre tuiles (solde bancaire, ventes de novembre, clients à encaisser, fournisseurs à payer) ;
  - « Mon cabinet » et ses deux demandes ;
  - « Chiffre d'affaires par mois » ;
  - « Prochaines échéances ».
- **Ajout**, ce que les règles exigent (LR21.1, LR21.3), au style des cartes de l'écran, pour le propriétaire et l'administrateur de tous les établissements, chacune absente quand elle est vide :
  - « Données personnelles · 2 demandes ouvertes · la prochaine échoit le 28/02/2027 », avec « Ouvrir » ; la puce « Dans 8 jours » ou « Échue » ;
  - « Violation de données signalée par PILIQI le JJ/MM/AAAA · Lire l'avis » (D6) ;
  - « Exercice 2017 clos depuis dix ans : ses documents peuvent s'effacer » (« Voir », Q21.4 a) ;
  - « Nouveau sous-traitant de PILIQI à partir du JJ/MM/AAAA : [nom], [service] » (D4).
- **Retiré** : rien.
- **Vitesse** : `demandes_personnes` sur (societe_id, etat, echeance_le) ; `violations_signalees` sur (societe_id, lu_le) ; `exercices` sur (societe_id, clos_le).

#### E21.2 · 101 « Comptes et rôles » (sous Q21.3 a)

- **Image « Tel qu'il est »** : `modeles/ecrans/societe/101-comptes-et-roles.webp` (vue).
- **Tel qu'il est** :
  - le tableau « Les personnes de la société » (Personne, Rôle, Magasins, Charges, TVA, Mon cabinet, Accord sur la TVA), avec J. Morel, propriétaire ;
  - « Le cabinet lié » et l'encart « Ce que le cabinet ne peut jamais faire ».
- **Ajout** : la colonne « Paie » (« Oui » / « — »).
  - Pour un administrateur d'une sélection coché « Paie », la cellule dit « Ses établissements » et sa bulle « Il lit la paie de ses seuls établissements employeurs, dans « Rémunérations ». » (LR21.5).
- **Changé** : rien de plus dans cette partie.
  - « Magasins » relève du vocabulaire (décision du 07/12/2026). L'en-tête se corrige par l'étude qui tient cet écran, non ici.
- **Retiré** : rien.

#### E21.3 · 084 « Rémunérations » (sous Q21.3 a ; complète E18.3 de l'étude 18)

- **Image « Tel qu'il est »** : `modeles/ecrans/societe/084-remunerations.webp` (vue).
- **Tel qu'il est** : « Rémunérations · La paie est faite par le cabinet. » ; l'encart « Paie faite par le cabinet », avec « Ouvrir la paie ». E18.3 y ajoute les tuiles, les pièces par mois et l'état des DSN.
- **Ajout** :
  - pour l'administrateur d'une sélection coché « Paie », le filtre « Vos établissements employeurs », sans autre établissement ; « Ouvrir la paie » ne se montre pas (« Mon cabinet » lui reste fermé) ;
  - « Pièces d'un salarié », pour qui lit la paie et pour l'expert-comptable déclaré sous le partage « paie ». Il prépare, pour un nom choisi dans les pièces déposées, le ZIP de ses bulletins, en sept jours au plus (IL21.3).
- **Retiré** : rien.
- **Vitesse** : `totaux_paie_mois` sur (societe_id, etablissement_id, mois) ; `pieces_paie` sur (societe_id, etablissement_id, salarie_nom).

#### E21.4 · Fiche d'un client : N4.5 « Données personnelles du client » et E4.3 (module 4)

- **Images « Tel qu'il est »** :
  - `en-cours/images-module-04/N4.5-donnees-personnelles-du-client-clair-1280.webp` (vue) ;
  - `en-cours/images-module-04/E4.3-fiche-client-anonymisee-clair-1280.webp` (par son LISEZMOI).
- **Tel qu'il est (N4.5)** :
  - la fenêtre du menu « ⋯ » d'un particulier : Fiche, Documents émis, Dernière activité ;
  - « Les documents émis se gardent dix ans » ;
  - « Exporter ses données » et « Anonymiser la fiche ».
- **Ajout** :
  - « Noter une demande », qui ouvre N21.2 avec la fiche déjà choisie ;
  - les demandes nées de cette fiche (date, natures, échéance, état) ;
  - « Limiter l'utilisation » ou, sur une fiche limitée, « Lever la limitation » (D2) ;
  - le refus de l'anonymisation, en alerte : « Ce client a une facture due, un devis en cours ou un brouillon : sa fiche s'anonymisera une fois réglés ou clos. » (Q21.2 a).
- **Ajout (E4.3)** : sur une fiche limitée, le bandeau « Utilisation limitée depuis le JJ/MM/AAAA : [motif]. Elle ne se choisit plus sur un document nouveau. »
  - La fiche d'un entrepreneur individuel reçoit le même menu que celle d'un particulier.
- **Retiré** : rien.

#### E21.5 · N13 « Aide et contact » (module 2b)

- **Image « Tel qu'il est »** : `en-cours/images-module-2b/N13-aide-et-contact-clair-1280.webp` (vue).
- **Tel qu'il est** : la carte « Exercer mes droits sur mes données » dit : « Accès, rectification, effacement : écrivez-nous ; ou téléchargez vos données depuis votre profil. »
- **Changé** (D3) : « Vos données de compte : téléchargez-les depuis votre profil, ou écrivez-nous. Vos données chez une entreprise qui utilise PILIQI : écrivez-lui, c'est elle qui répond ; si vous nous écrivez en la nommant, nous lui transmettons votre demande. »
- **Retiré** : rien d'autre.

#### E21.6 · N10 « Politique de confidentialité » (module 2b)

- **Image « Tel qu'il est »** : `en-cours/images-module-2b/N10-politique-de-confidentialite-clair-1280.webp` (vue).
- **Tel qu'il est** : sections « Responsable », « Vos données » (tableau), « D'où viennent », « Qui reçoit », « Vos droits », « Sécurité », « Comptes ouverts par la société ».
- **Ajout** : les sections et les phrases de PC21.1 à PC21.10 (section 9). Ce sont :
  - le délégué ;
  - ce que PILIQI fait pour les sociétés ;
  - les sous-traitants et le lien vers N21.10 ;
  - les durées nouvelles ;
  - les données protégées ;
  - la demande à une entreprise.
- **Retiré** : rien.

### Écrans du cabinet à moderniser

#### R21.1 · Menu de l'espace du cabinet : « Données personnelles » du cabinet

- **Image « Tel qu'il est »** : `modeles/ecrans/cabinet/212-identite-du-cabinet.webp` (menu du cabinet ; non ouverte pour cette étude, jugée sur le menu de 212).
- **Ce que je vais faire** : une entrée « Données personnelles » au menu du cabinet, pour son propriétaire. Elle ouvre N21.1 dans l'espace du cabinet : les demandes sur les dossiers du cabinet, son registre, ses violations signalées et sa conservation (vigilance cinq ans ; le reste dix ans).

#### R21.2 · 222 « Paie et DSN » d'un dossier

- **Image « Tel qu'il est »** : `modeles/ecrans/cabinet/222-atelier-morel-paie-et-dsn.webp` (vue par l'étude 18 ; non rouverte).
- **Ce que je vais faire** :
  - « Pièces d'un salarié », pour le gestionnaire de paie et le signataire : le nom choisi dans les pièces déposées, les établissements employeurs du lien, le ZIP de ses bulletins (IL21.3) ;
  - la phrase « Les fichiers de la DSN et les bulletins contiennent le numéro de sécurité sociale des salariés : PILIQI ne le lit jamais. » (D7).

### Écrans nouveaux

**N21.1 · Page « Données personnelles » (espace de la société ; la même dans l'espace d'un cabinet)**

- Où : menu de l'espace de la société, après « Journal d'audit ». « Image à faire accepter. »
- Onglets :
  - « Demandes » : la liste (personne, natures, reçue le, échéance, état) ; filtres « Ouvertes », « Faites », « Refusées » ; « Noter une demande » ;
  - « Registre des traitements » (N21.5) ;
  - « Conservation » (N21.6) ;
  - « Violations signalées » (N21.7) ;
  - « Sous-traitants de PILIQI », avec le lien vers la page publique N21.10 ;
  - « Contrat de sous-traitance » : version acceptée, date, qui l'a acceptée, PDF.
- État vide : « Aucune demande. Quand une personne vous demande ses données, notez-la ici : PILIQI suit son échéance. »

**N21.2 · Fenêtre « Noter une demande »**

- Personne (nom ; adresse e-mail ou postale) ; natures (cases : accès, rectification, effacement, limitation, opposition, portabilité) ; reçue le (le jour même proposé, jamais une date à venir) ; canal (e-mail, courrier, au comptoir, transmise par PILIQI).
- L'échéance s'affiche en direct dans le navigateur, sans appel au serveur : « À répondre au plus tard le 28/02/2027. » (reçue le 31/01/2027)
- Refus : une date à venir, « La date de réception ne peut pas être à venir. » ; aucune nature cochée, « Cochez au moins une demande. ».

**N21.3 · Fiche d'une demande**

- En-tête : personne, natures, reçue le, échéance et sa puce, état.
- « Rechercher la personne » (IL21.1) : nom ou adresse e-mail. Résultats par établissement (fiches clients, contacts des fournisseurs) ; pour qui les lit, les lignes du livre et les pièces de paie. Chaque résultat a sa case.
- Gestes :
  - « Préparer l'export » (ZIP ; « Prêt · valable jusqu'au JJ/MM » ; « Expiré ») ;
  - « Ouvrir la fiche » (rectifier) ;
  - « Anonymiser » ;
  - « Limiter » ;
  - « Prolonger de deux mois » (motif obligatoire ; refusé après l'échéance : « L'échéance est passée : la prolongation devait se noter avant. ») ;
  - « Préparer la réponse » (N21.4) ;
  - « Prévenir mon cabinet » (un message prérempli dans « Mon cabinet »).
- État final : « Faite », « Faite en partie » ou « Refusée », avec le motif de chaque donnée gardée.

**N21.4 · PDF « Réponse à votre demande »**

- En-tête de la société (identité, adresse) ; la personne ; la date de la demande et celle de la réponse.
- « Ce que nous avons fait » ; « Ce que nous gardons, pourquoi et jusqu'à quand » (par catégorie, avec son texte de loi) ; l'export joint, s'il y en a un.
- « Vous pouvez adresser une réclamation à la CNIL (www.cnil.fr) ou saisir le juge. »
- Aucune marque PILIQI.

**N21.5 · PDF « Registre des traitements faits dans PILIQI »**

- Une page par traitement : finalités, personnes, données, destinataires, durées, mesures de sécurité.
- Les sections vides sont marquées « À compléter par la société » ; la version et la date figurent en pied.

**N21.6 · Onglet « Conservation »**

- Le tableau des durées (S161 corrigé) :
  - documents, registres et journaux : dix ans ;
  - adresse IP et navigateur : un an ;
  - vérification : la relation et cinq ans ;
  - livre de police : dix ans après l'inscription ;
  - vigilance : cinq ans après la fin de la relation ;
  - demandes : cinq ans après la réponse ;
  - export d'une personne : sept jours.
- Les exercices clos depuis dix ans, avec « Effacer » (Q21.4 a). La confirmation retape l'année et passe par la double authentification.

**N21.7 · « Violations signalées »**

- La liste des avis (date, nature, état « Lu » ou « Non lu »). La fiche d'un avis porte ses étapes datées, les données touchées dans la société, les mesures prises et le contact.
- « Marquer comme lu » s'inscrit au journal d'audit.

**N21.8 · « Après votre départ »** (espace d'une société résiliée)

- Le bandeau « Résiliée · conservation légale ». L'export complet : « En préparation · prêt au plus tard le JJ/MM » ; puis « Prêt », avec « Télécharger ».
- Le choix « Effacer maintenant » ou « Garder jusqu'aux délais légaux », avec ce que chacun garde.

**N21.9 · PDF « Attestation de départ »**

- Par catégorie : effacé le, gardé jusqu'au, pourquoi.
- La signature de l'éditeur ; l'uuid de l'attestation.

**N21.10 · Pages publiques « Contrat de sous-traitance » et « Sous-traitants de PILIQI »**

- Le contrat versionné (CG21.1 à CG21.6). La liste (nom, service, lieu des données, depuis le), et les changements annoncés.
- Le pied des pages publiques, comme N9 à N13.

**N21.11 · Écran nouveau du cabinet : « Pièces d'un salarié »**

- La fenêtre partagée par R21.2 et E21.3 : le nom, les mois, les établissements employeurs ouverts ; « Préparer » ; « Prêt · valable sept jours ».

### Défauts

| Repère | Où | Ce qui ne va pas | Correction |
|---|---|---|---|
| F21.1 | `app-fin3.js`, l. 627 (`lpView`, livre de police de l'espace de la société : 077, 198, 202, 206) ; `app-livre.js`, l. 1040 et 1053 | « Données personnelles : visibles seulement par la société et son cabinet » ; or le cabinet lié et l'expert-comptable déclaré ne lisent jamais l'identité du livre (`cabinets.md`, l. 21) | « Données personnelles : visibles seulement par la société ; jamais par son cabinet. » ; à vérifier contre F12.3 de l'étude 12, qui corrige l. 194 |
| F21.2 | `app-fin3.js`, l. 627 | « conservées pendant la durée légale », sans dire laquelle | « effacées dix ans après l'inscription, au jour anniversaire » (`livre-de-police-et-occasion.md`, l. 45) |
| F21.3 | `cahier/5` L80 (« Ce que le lot écrit », « Calculs ») ; plan, module 21, cas de référence | Identité du vendeur effacée « le lendemain du dixième anniversaire de la clôture de l'exercice » (2038-01-01) ; « journal des accès 5 ans » | Suivre la règle installée ; S161 corrigé par l'étude 2 (C21.1, C21.2) |
| F21.4 | `cahier/1`, l. 1395 (« Réversibilité au départ ») | « données supprimées ensuite avec une attestation », sans choix de la société | Suivre `caisse-et-clotures.md`, l. 128 (C21.7) |

### Messages et « À faire » de la partie

| Où | Texte | Repère |
|---|---|---|
| « À faire » de la société | « Données personnelles · [n] demandes ouvertes · la prochaine échoit le [date] » | D1 |
| E-mail EM21.1 au propriétaire | Objet « Une demande sur des données personnelles échoit le [date] » ; corps : la personne, les natures, l'échéance, « Ouvrir la demande » | D1 |
| E-mail EM21.2 au propriétaire | Objet « PILIQI vous signale une violation de données » ; corps : ce qui est connu, la date, « Lire l'avis », « Vous devrez peut-être la notifier à la CNIL dans les 72 heures. » | D6 |
| E-mail EM21.3 au propriétaire | Objet « Une demande vous a été transmise par PILIQI » ou « Nouveau sous-traitant de PILIQI à partir du [date] » | D3, D4 |
| E-mail EM21.4 au propriétaire d'une société qui part | Objet « Votre attestation de départ » ; lien valable 30 jours | D9 |
| Fiche client | « Ce client a une facture due, un devis en cours ou un brouillon : sa fiche s'anonymisera une fois réglés ou clos. » | Q21.2 a |
| Fiche d'une demande | « L'échéance est passée : la prolongation devait se noter avant. » | D1 |
| Une demande d'ailleurs | « Demande introuvable dans la société. » | Isolation |

### Lignes d'isolation à écrire

Toutes vont dans le fichier nouveau `donnees-personnelles.md`, section « Lectures permises hors portée » (LR21.1). `isolation-et-lectures.md` ne reçoit que le renvoi LR21.2.

| Repère | Lecture | Filtre | Texte |
|---|---|---|---|
| IL21.1 | Demandes de la société ; recherche d'une personne dans tous ses établissements | Société ; établissements où le compte lit le livre ou la paie ; journal d'audit et journal des consultations du livre | Premier point de la section (LR21.1) |
| IL21.2 | Export d'une personne | Société, uuid des fiches, établissement par établissement ; uuid ; 7 jours | Deuxième point |
| IL21.3 | Pièces de paie d'un salarié, par le cabinet lié ou l'expert-comptable déclaré | Lien actif ou déclaration en cours, établissements employeurs ouverts | Troisième point |
| IL21.4 | Fonction unique des effacements | Une portée à la fois, filtre explicite, journal des tâches | Quatrième point |
| IL21.5 | Avis d'une violation | Une société à la fois ; aucune autre nommée ni comptée | Cinquième point |
| IL21.6 | Demande transmise par l'éditeur | La seule société du SIREN ou de la dénomination exacte | Sixième point |
| IL21.7 | Registre prérempli | Activités et partages de la société ; aucune donnée d'une personne | Septième point |

### Lignes de règle à écrire

Tailles mesurées par `LC_ALL=C.UTF-8 wc -m` au commit 8ae6d321, où les règles de la partie 19 sont écrites, puis avec les lignes de l'étude 20, encore à écrire :
- `isolation-et-lectures.md` : 38 557 mesurés ; la partie 19 n'y a rien ajouté. Avec les lignes des études 19 et 20, 39 648 annoncés par le coordinateur, chiffre gardé ici comme le plus haut ;
- `caisse-et-clotures.md` : 29 787 mesurés ; 30 153 avec LR20.6 (366) ;
- `catalogue.md` : 24 229 mesurés ; 26 096 avec LR20.1 (1 867) ;
- `comptes-et-equipe.md` : 26 816 mesurés ; l'étude 20 n'y ajoute rien.

Les places sont données au même commit 8ae6d321. Les autres numéros de lignes de l'étude restent ceux du commit 4a45f99e (en-tête).

Les textes exacts sont dans `etude-p21/lr/` du dossier de travail, recopiés ci-dessous.

| Repère | Fichier et place | Texte | Taille après |
|---|---|---|---|
| LR21.1 | Fichier nouveau `.claude/rules/donnees-personnelles.md`, avec ses `paths` ; une ligne au tableau de `CLAUDE.md`, que le coordinateur écrit | Le texte entier ci-dessous (D1 à D9, Q21.1 à Q21.6 a, IL21.1 à IL21.7) | 9 025 |
| LR21.2 | `isolation-et-lectures.md`, après l. 112 (deux espaces) | « - Données personnelles (demandes des personnes, recherche et export d'une personne, effacements planifiés, avis d'une violation, demande reçue par l'éditeur) : voir `donnees-personnelles.md`, dont chaque lecture fait partie de celles-ci. » | 39 888 (240 de plus, sous les 352 de marge) |
| LR21.3 | `caisse-et-clotures.md`, après l. 127 (fiche d'un client particulier anonymisée) et la ligne de LR20.6 (six espaces) ; quatre lignes | Les quatre lignes de D8 (texte ci-dessous) | 31 039 (886 de plus) |
| LR21.4 | `catalogue.md`, après l. 33 (quatre espaces) | Refus de l'anonymisation, entrepreneur individuel, contact d'un client professionnel, limitation (texte ci-dessous) | 26 806 (710 de plus) |
| LR21.5 | `comptes-et-equipe.md`, l. 65, mots remplacés | « ne s'ouvrent qu'au propriétaire et à l'administrateur de tous les établissements qui a aussi l'autorisation « Paie », jamais au seul titre des finances ni de « Paie » » devient « ne s'ouvrent qu'au propriétaire et à l'administrateur qui a aussi l'autorisation « Paie » : celui de tous les établissements, parmi les finances ; celui d'une sélection, seule page des finances qu'il ouvre, pour les seuls établissements employeurs de sa portée (décision de Claude, option recommandée, 13/12/2026) ; jamais au seul titre des finances ni de « Paie » » | 27 014 (198 de plus) |

Aucun fichier ne dépasse 40 000 caractères ; aucun ne se partage. Un fichier nouveau « Données personnelles » se justifie :
- les règles du RGPD sont aujourd'hui en sept fichiers ;
- `isolation-et-lectures.md` n'a plus de place ;
- `isolation-cabinets.md` est la part « cabinets et liens » des lectures.

Le fichier nouveau ne recopie aucune règle existante : il renvoie à chacune.

**Texte de LR21.1** (`donnees-personnelles.md`) :

```markdown
---
paths:
  - "app/Domain/DonneesPersonnelles/**"
  - "app/Filament/**/DonneesPersonnelles/**"
  - "tests/Feature/DonneesPersonnelles/**"
  - "tests/Browser/DonneesPersonnelles/**"
  - "**/*{DonneesPersonnelles,DemandePersonne,Anonymis,Effacement,Conservation,Violation,SousTraitant,RegistreTraitements,Depart}*"
  - "**/*{DonneesPersonnelles,DemandePersonne,Anonymis,Effacement,Conservation,Violation,SousTraitant,RegistreTraitements,Depart}*/**"
---
# Données personnelles

Décisions de l'éditeur : elles s'appliquent à tout le code ; une nouvelle décision de ce thème s'ajoute ici, courte et claire, sans la discussion qui l'a amenée. Ce que d'autres thèmes tiennent ne se répète pas ici : rôles et information (« Comptes et équipe »), données d'un compte (« Connexion et sécurité des comptes »), fiche d'un client (« Clients, produits, fournisseurs »), durées de l'inscription et de la connexion (« E-mails, journal d'audit, téléchargements, fichiers reçus »), liste fermée des effacements (« Caisse et clôtures »), procédure de violation (`developpement.md`), hébergement et réversibilité (`outillage.md`), témoins (`ecrans.md`). La section « Lectures permises hors portée » fait partie des lectures permises de « Isolation des sociétés et des établissements ».

## Décisions de l'éditeur

- Demandes des personnes (décision de Claude, option recommandée, 13/12/2026) :
  - La société répond des données de son activité ; PILIQI l'aide, sans jamais répondre à sa place ni écrire à la personne.
  - Une demande (accès, rectification, effacement, limitation, opposition, portabilité) se note dans « Données personnelles » de l'espace de la société, par le propriétaire ou l'administrateur de tous les établissements, ou depuis la fiche d'un client, par le propriétaire ou un responsable de l'établissement : personne, natures, date de réception, canal.
  - L'échéance est la réception plus un mois, au même quantième, ou au dernier jour du mois qui n'en a pas (reçue le 31/01/2027 : le 28/02/2027), en jours civils de la société ; une prolongation de deux mois au plus se note avant l'échéance, avec son motif (RGPD, art. 12, § 3).
  - États : « Reçue », « Prolongée », « Faite », « Faite en partie », « Refusée » ; chaque donnée gardée porte son motif (obligation légale et son texte, facture due, défense d'un droit), et la réponse dit la réclamation à la CNIL et le recours au juge (art. 12, § 4).
  - L'« À faire » de l'espace de la société montre chaque demande ouverte ; à huit jours de l'échéance, un e-mail prévient le propriétaire.
  - La réponse est un PDF daté (fait, gardé, pourquoi, jusqu'à quand) que la société télécharge et envoie elle-même.
  - PILIQI ne demande ni ne garde aucune copie d'une pièce d'identité : en cas de doute, la société pose ses questions à la personne (art. 12, § 6).
- Ce que fait chaque droit (décision de Claude du 13/12/2026) :
  - accès et portabilité : l'export d'une personne réunit, pour les établissements choisis, ses fiches, avec l'origine d'une fiche importée (RGPD, art. 15, § 1, g), la liste de ses documents et leurs PDF, ses lignes du livre de police pour qui lit le livre, ses pièces de paie pour qui lit la paie, en CSV et PDF dans un ZIP ;
  - rectification : la fiche se corrige ; un document émis ne change jamais : une erreur s'y corrige par un avoir et un nouveau document (voir « Documents de vente ») ;
  - effacement et opposition : la fiche s'anonymise (voir « Clients, produits, fournisseurs ») ; ce que la loi oblige à garder reste, et la réponse le dit ;
  - limitation : la fiche prend « Utilisation limitée » (voir « Clients, produits, fournisseurs ») ;
  - chaque geste s'inscrit au journal d'audit de la société, sans la donnée effacée ; la société prévient son cabinet lié ou son expert-comptable déclaré d'une rectification ou d'un effacement par un message (art. 19).
- Demande reçue par l'éditeur (décision de Claude du 13/12/2026) : pour les données dont il est responsable (comptes, connexion, vérification), il répond dans le mois ; pour les données d'une société, il transmet la demande à la société que la personne nomme, sans jamais chercher la personne dans une société, et lui répond seulement : « Si cette entreprise utilise PILIQI, nous lui avons transmis votre demande : c'est elle qui vous répond. »
- Contrat de sous-traitance (décision de Claude du 13/12/2026) : annexe des conditions générales, acceptée avec elles par le propriétaire ; il reprend les clauses types de la décision d'exécution (UE) 2021/915, autorisation générale des sous-traitants ultérieurs (option 2) ; leur liste est publique, et tout ajout ou remplacement s'annonce trente jours avant, par e-mail au propriétaire et dans son « À faire », la société pouvant s'y opposer et résilier sans frais.
  - PILIQI n'a aucun sous-traitant ultérieur hors de l'Union européenne.
- Registres (décision de Claude du 13/12/2026) : l'éditeur tient le registre de ses traitements et celui des traitements qu'il fait pour les sociétés (RGPD, art. 30, § 1 et 2) ; « Données personnelles » donne à la société, en PDF, le registre prérempli des traitements qu'elle fait dans PILIQI (finalités, personnes, données, destinataires, durées, mesures de sécurité), à compléter par elle.
- Violation, du côté de la société (décision de Claude du 13/12/2026) : PILIQI prévient chaque société touchée dans les 24 heures de sa connaissance de la violation, avec ce qu'il sait de ce que demande l'article 33, § 3, complété par étapes ; chaque avis reste dans « Données personnelles », « Violations signalées », comme sa documentation.
- Données protégées (décision de Claude du 13/12/2026) :
  - le numéro de sécurité sociale des salariés n'est que dans les fichiers de paie déposés : PILIQI ne le lit, ne l'extrait, ne l'affiche ni ne le cherche jamais (décret n° 2019-341, art. 2) ;
  - PILIQI ne reçoit jamais l'identité d'un patient : dans un établissement qui vend des soins à finalité thérapeutique, une vente à un particulier n'a pas de fiche nominative (décision de Claude, option recommandée, 13/12/2026) ;
  - aucun service de PILIQI ne s'adresse à un mineur ; les données d'un mineur ne sont que celles qu'exige le livre de police et le nombre des exonérés d'un séjour.
- Au bout des dix ans (décision de Claude, option recommandée, 13/12/2026) : l'« À faire » propose au propriétaire l'effacement des documents, pièces, échanges et journaux d'un exercice clos depuis dix ans ; rien ne s'efface sans son accord, inscrit au journal d'audit.
- Départ (décision de Claude du 13/12/2026) : la société résiliée lit « Résiliée · conservation légale » ; l'export complet prêt, son propriétaire choisit « Effacer maintenant » ou « Garder jusqu'aux délais légaux » ; effacée, la société ne garde que sa ligne (SIREN, dates) ; l'attestation de départ se télécharge depuis l'e-mail qui l'annonce.
- L'éditeur désigne un délégué à la protection des données, nommé dans la politique de confidentialité (décision de Claude, option recommandée, 13/12/2026).

## Lectures permises hors portée

- Dans l'espace de la société, pour le propriétaire et l'administrateur de tous les établissements : les demandes de la société, chacune avec les établissements qu'elle vise ; la recherche d'une personne par son nom ou son adresse e-mail parmi les fiches clients de tous les établissements et les contacts des fournisseurs (nom, établissement, uuid, nombre de documents), et, pour qui les lit, parmi les lignes du livre de police et les pièces de paie des établissements où il les lit ; chaque recherche au journal d'audit, chaque ligne du livre au journal des consultations de son livre (décision de Claude, option recommandée, 13/12/2026).
- L'export d'une personne, préparé par une tâche filtrée par la société et par les uuid des fiches choisies, établissement par établissement, désigné par son uuid, lu par qui l'a préparé tant que ses droits le permettent, effacé au septième jour.
- Pour le gestionnaire de paie et le signataire d'un dossier, et pour l'expert-comptable déclaré sous le partage « paie », l'export des pièces de paie d'un salarié nommé, lues dans la société cliente par le lien actif ou la déclaration en cours, filtrées par la société et ses établissements employeurs ouverts, au journal d'audit de la société.
- La fonction unique des effacements : une tâche qui travaille une portée à la fois (établissement, société ou cabinet), chaque requête filtrée explicitement par elle, chaque passage au journal des tâches.
- L'avis d'une violation, écrit dans l'« À faire » et envoyé au propriétaire de chaque société touchée, une société à la fois ; il ne nomme ni ne compte jamais une autre société.
- Pour l'éditeur, la seule société que désigne le SIREN ou la dénomination exacte donnés par une personne (dénomination, état, propriétaire à prévenir), pour lui transmettre une demande dans son « À faire ».
- Pour le registre prérempli de la société, les activités cochées de ses établissements et les partages de son lien ou de sa déclaration, sans aucune donnée d'une personne.
```

**Texte de LR21.3** (`caisse-et-clotures.md`, après l. 125 et LR20.6) :

```markdown
      - les demandes des personnes et leurs réponses, cinq ans après la réponse (C. civ., art. 2224), et l'export d'une personne, au septième jour (voir « Données personnelles ») (décision de Claude du 13/12/2026) ;
      - le nom de contact d'un client professionnel, trois ans après le dernier document, paiement ou changement de sa fiche (voir « Clients, produits, fournisseurs ») (décision de Claude du 13/12/2026) ;
      - les documents, pièces, échanges et journaux d'un exercice clos depuis dix ans, sur l'accord du propriétaire (voir « Données personnelles ») (décision de Claude, option recommandée, 13/12/2026) ;
      - les données de l'inscription, de la vérification et de la connexion, chacune au terme que lui donne « Durées de conservation de l'inscription, de la vérification et de la connexion » (voir « E-mails, journal d'audit, téléchargements, fichiers reçus ») ;
```

**Texte de LR21.4** (`catalogue.md`, après l. 33) :

```markdown
    - L'anonymisation est refusée tant que le client a une facture due, un devis envoyé sans réponse ou un document en brouillon : « Ce client a une facture due, un devis en cours ou un brouillon : sa fiche s'anonymisera une fois réglés ou clos. » ; la fiche d'un client entrepreneur individuel s'anonymise de même, son SIREN restant ; le nom de contact d'un client professionnel s'efface trois ans après le dernier document, paiement ou changement de la fiche ; « Limiter l'utilisation » met une fiche en « Utilisation limitée », avec son motif, jusqu'à sa levée notée : elle ne se choisit plus sur un document nouveau, hors l'avoir d'un de ses documents (décision de Claude, option recommandée, 13/12/2026).
```

## 7. Contradictions

- **C21.1 · L'identité du vendeur : le plan et L80 contre la règle installée.**
  - Ce que disent le plan et L80 :
    - `cahier/5` L80 (« Ce que le lot écrit », « Calculs ») efface l'identité « le lendemain du dixième anniversaire de la clôture de l'exercice de son inscription » ;
    - le plan (module 21, cas de référence) donne « une ligne du livre de police d'un exercice clos le 2027-12-31 perd l'identité du vendeur le 2038-01-01 ».
  - La règle installée dit « dix ans après son inscription, le jour anniversaire » (`livre-de-police-et-occasion.md`, l. 45 ; `caisse-et-clotures.md`, l. 122), après l'étude 12 (M12.8).
  - Recommandation : la règle l'emporte. L80 et le cas du plan se corrigent : une ligne inscrite le 26/11/2027 perd l'identité le 26/11/2037. Aucun test ne reprend 2038-01-01.
- **C21.2 · « Journal des accès 5 ans » (S161, L80).**
  - `CONTRADICTIONS.md`, S161, et L80 affichent « journal des accès 5 ans ». L'étude 2 a corrigé S161 en « adresse IP et navigateur : 1 an » (`emails-audit-fichiers.md`, l. 99 ; `caisse-et-clotures.md`, l. 113).
  - Les entrées d'audit de gestion des accès s'effacent après cinq ans (l. 118) : deux durées distinctes.
  - Recommandation : N21.6 affiche les deux, chacune avec son nom ; la marque « À revoir » de L80 se lève par cette étude.
- **C21.3 · Le format de l'export d'un client.** La règle donne CSV et PDF (`catalogue.md`, l. 27), le plan JSON et CSV dans un ZIP.
  - Recommandation : CSV et PDF dans un ZIP. Le CSV répond à l'article 20 [S1] ; le PDF se lit sans outil ; le JSON n'ajoute rien.
- **C21.4 · « Seules s'effacent » et la seconde liste.** La liste fermée (`caisse-et-clotures.md`, l. 112 à 128) ne nomme pas plusieurs effacements que `emails-audit-fichiers.md`, l. 92 à 106, fait :
  - compte retiré ;
  - inscription close ;
  - réponses brutes des registres ;
  - postes reconnus ;
  - codes et liens.

  Recommandation : la liste fermée renvoie à ces durées (LR21.3, quatrième ligne).
- **C21.5 · Où se note une demande.** Le plan note la demande dans l'établissement du client (table d'établissement), alors que la société est le seul responsable.
  - Recommandation : Q21.1 a ; `demandes_personnes`, de société, remplace la table du plan.
- **C21.6 · La paie d'un administrateur d'une sélection.** `comptes-et-equipe.md`, l. 65, ne donne « Rémunérations » qu'à l'administrateur de tous les établissements. Les l. 70 (règle sans la mention « décision de Claude », donc de l'éditeur) et 71 donnent la paie de ses établissements à tout compte coché « Paie ».
  - Recommandation : Q21.3 a.
- **C21.7 · `cahier/1`, réversibilité.** « Données supprimées ensuite avec une attestation » (l. 1395) ne laisse pas le choix que donne la règle (« aussitôt sur son instruction écrite, sinon chacune au terme de son délai légal », `caisse-et-clotures.md`, l. 128).
  - Recommandation : la règle l'emporte (D9).
- **C21.8 · DP1 du plan et la règle.** DP1 refuse l'anonymisation d'un client qui doit encore ; `catalogue.md`, l. 33, se tait. DP1 n'est pas dans le `cahier/4` courant.
  - Recommandation : Q21.2 a, qui reprend DP1.

## 8. Sources lues

- **[S1] Règlement (UE) 2016/679 (RGPD)**, version française d'EUR-Lex (copie de l'étude 19 du 13/12/2026), relu le 13/12/2026.
  - Mot pour mot : art. 4, 12) ; 5, § 1, e ; 8, § 1 ; 9, § 1 et 2, a et b ; 12 ; 14, § 5 ; 15 ; 17 ; 18 ; 19 ; 20 ; 21 ; 23, § 1 ; 24, § 1 ; 28 ; 30 ; 32, § 1 et 2 ; 33 ; 34 ; 35, § 1 à 5 ; 36, § 1 ; 37, § 1 à 3 ; 44 ; 45, § 1 et 2 ; 46, § 1 et 2 ; 49, § 1, a et b ; 87.
  - Cités sans relecture pour cette étude : art. 6 et 13 (lus par les études 19 et 20).
- **[S2] Loi n° 78-17 du 06/01/1978** : texte publié par la CNIL (version du 15/11/2024), lu le 13/12/2026 par l'outil de lecture.
  - Art. 45 et 82 : en résumé, avec des citations courtes.
  - Art. 30 (NIR) : seulement son début. Légifrance refuse la lecture automatique.
- **[S3] CNIL, « Cookies et autres traceurs : que dit la loi ? »** (29/09/2020) : lu le 13/12/2026. C'est la liste des traceurs dispensés de consentement (authentification et sa sécurité, panier, équilibrage de charge, choix de l'utilisateur).
  - Les numéros des délibérations des lignes directrices et de la recommandation du 17/09/2020 ne sont pas relus.
- **[S4] CNIL, guide « Les durées de conservation »** (juillet 2020) : copie de l'étude 20, non relue en entier pour cette étude.
- **[S5] CNIL, référentiel « Gestion des activités commerciales »** : copie de l'étude 20, relue le 13/12/2026 (exercice des droits, pièce d'identité, conservation de la réponse, canal dédié).
- **[S6] CNIL, « Notifier une violation de données personnelles »** (24/05/2018) : lu le 13/12/2026.
- **[S7] Décision d'exécution (UE) 2021/915 de la Commission du 04/06/2021** (clauses contractuelles types entre responsables et sous-traitants) : EUR-Lex, lue le 13/12/2026 par l'outil de lecture (résumé et citations courtes : clauses 7.1, 7.7 options 1 et 2, 8, 9, 10 ; annexes I à IV).
- **[S8] CNIL, « Guide du sous-traitant »** (septembre 2017) : lu en résumé le 13/12/2026, par recherche (contrat, sous-traitants ultérieurs, registre, deux registres).
- **[S9] Code de commerce**, édition du 01/12/2026 (codes.droit.org) : L. 123-22, lu le 13/12/2026.
- **[S10] Livre des procédures fiscales**, édition de la copie de l'étude 20 (codes.droit.org) : L. 102 B, I, lu le 13/12/2026. **Code général des impôts** : art. 286, I, 3° bis, lu le 13/12/2026.
- **[S11] Code civil**, édition du 29/07/2026 (codes.droit.org) : art. 2224, lu le 13/12/2026.
- **[S12] CNIL, « Numéro d'inscription des personnes dans le secteur social : le décret « cadre NIR » en questions »** (11/05/2020) : lu le 13/12/2026.
  - Décret n° 2019-341, art. 2 : lu en résumé, par recherche (Légifrance refuse la lecture automatique).
  - CNIL, référentiel « Gestion des ressources humaines » (02/04/2026, mis à jour le 20/05/2026) : lu en résumé, par recherche.
- **[S13] CNIL, « Qu'est-ce qu'une donnée de santé ? »**, et l'Agence du numérique en santé, référentiel HDS : lus en résumé le 13/12/2026, par recherche, sans le texte de L. 1111-8 du code de la santé publique, non relu.
- **[S14] Code général des collectivités territoriales**, édition du 29/11/2026 (copie de l'étude 8) : L. 2333-34, III, lu le 13/12/2026. **Code monétaire et financier**, édition du 20/11/2026 : L. 561-12, lu le 13/12/2026.
- **[S15] Code du travail**, édition du 06/12/2026 (copie de l'étude 18) : L. 1221-13, R. 1221-26, L. 3243-4 et D. 3243-8, lus le 13/12/2026.
  - PILIQI ne tient aucun registre unique du personnel. Il ne remet aucun bulletin : D. 3243-8, sur la mise à disposition des bulletins électroniques pendant cinquante ans, ne le vise pas.
- **[S16] Code pénal**, édition du 20/11/2026 (copie de l'étude 12) : R. 321-6-1, relu le 13/12/2026. R. 321-3, R. 321-5 et R. 635-4 sont cités d'après les règles installées (`caisse-et-clotures.md`, l. 109 ; `livre-de-police-et-occasion.md`, l. 32 et 35), sans relecture.
- **Tribunal de l'Union, T-553/23, Latombe c. Commission, 03/09/2025, et pourvoi C-703/25 P du 31/10/2025** : lus en résumé le 13/12/2026, par recherche sur EUR-Lex. Décision d'adéquation (UE) 2023/1795 du 10/07/2023 : non relue. L'issue du pourvoi n'est pas connue.
- **Non lus** : le règlement n° 1182/71 sur les délais ; L. 1111-8 du code de la santé publique ; les délibérations n° 2020-091 et 2020-092 de la CNIL dans leur texte.

## 9. Pour les pages légales du site public

À copier dans `cahier/9-site-public/pages-legales.md`, sous un titre « Partie 21 · Données personnelles, conservation et effacements ». Mêmes conventions que les parties 2 à 20 : **Page**, **Phrase**, **Source**, **Vient de**. Les crochets sont ce que l'éditeur remplit.

### 9.1 Politique de confidentialité

**PC21.1 · Le délégué à la protection des données**
- Page : politique de confidentialité, « Responsable ».
- Phrase : « Notre délégué à la protection des données : [nom ou organisme], [adresse e-mail]. »
- Source : RGPD, art. 37 et 13, § 1, b [S1].
- Vient de : Q21.6 a.

**PC21.2 · Ce que nous faisons pour les entreprises**
- Page : politique de confidentialité, nouvelle partie « Les données que nous traitons pour les entreprises ».
- Phrase : « Pour les données de leur activité (clients, ventes, achats, livre de police, paie), chaque entreprise est responsable et PILIQI est son sous-traitant : nous ne les traitons que sur ses instructions, selon notre contrat de sous-traitance. »
- Source : RGPD, art. 28 [S1] ; [S7].
- Vient de : D4.

**PC21.3 · Vos données chez une entreprise**
- Page : politique de confidentialité, « Vos droits ».
- Phrase : « Si une entreprise qui utilise PILIQI détient vos données, adressez-lui votre demande : c'est elle qui vous répond. Si vous nous écrivez en la nommant, nous lui transmettons votre demande, sans chercher vos données. »
- Source : RGPD, art. 12 et 28, § 3, e [S1].
- Vient de : D3.

**PC21.4 · Le ticket envoyé par e-mail et les traces techniques** (complète PC6.1 et PC6.2)
- Page : politique de confidentialité, « Les données que nous traitons pour les entreprises ».
- Phrase : « L'adresse IP et le navigateur de chaque geste se gardent un an. L'adresse e-mail donnée pour un ticket, et la déclaration d'un client sans domicile fiscal en France, se gardent avec le document, dix ans. »
- Source : RGPD, art. 5, § 1, e [S1] ; C. com., L. 123-22 [S9].
- Vient de : M21.24 (étude 6).

**PC21.5 · La réponse à un devis et la rétractation**
- Page : politique de confidentialité, même partie.
- Phrase : « Quand vous répondez à un devis ou renoncez à un contrat par le lien reçu, l'entreprise garde votre nom, votre adresse e-mail et l'instant, avec son devis ou son contrat, dix ans. »
- Source : RGPD, art. 13, § 2, a [S1].
- Vient de : M21.24 (étude 7).

**PC21.6 · Les séjours et les locations**
- Page : politique de confidentialité, même partie.
- Phrase : « Pour un séjour, l'hôtel ne note dans PILIQI que le nombre de personnes et d'exonérés, et leur motif, jamais leur identité. Une location garde le contrat et son locataire avec le document, dix ans. »
- Source : CGCT, L. 2333-34, III [S14] ; RGPD, art. 5, § 1, c [S1].
- Vient de : M21.24 (étude 8).

**PC21.7 · Les factures électroniques**
- Page : politique de confidentialité, « Qui reçoit ».
- Phrase : « Les factures que l'entreprise émet ou reçoit passent par la plateforme agréée qu'elle a désignée, [SUPER PDP], puis par l'administration fiscale, comme la loi le prévoit. »
- Source : CGI, art. 289 bis ; RGPD, art. 13, § 1, e [S1].
- Vient de : M21.24 (étude 9).

**PC21.8 · Le numéro de sécurité sociale**
- Page : politique de confidentialité, partie « Paie ».
- Phrase : « Les fichiers de paie déposés contiennent le numéro de sécurité sociale des salariés : PILIQI les garde chiffrés et ne lit, n'extrait ni n'affiche jamais ce numéro. »
- Source : décret n° 2019-341, art. 2 [S12] ; RGPD, art. 87 [S1].
- Vient de : D7.

**PC21.9 · Pièces d'identité, mineurs, patients**
- Page : politique de confidentialité, « Les données que nous traitons pour les entreprises ».
- Phrase : « PILIQI ne garde aucune copie de pièce d'identité. Aucun de ses services ne s'adresse à un mineur. Il ne reçoit jamais l'identité d'un patient. »
- Source : code pénal, R. 321-3 [S16] ; loi n° 78-17, art. 45 [S2] ; RGPD, art. 9 [S1].
- Vient de : D7, Q21.5 a.

**PC21.10 · Les durées nouvelles**
- Page : politique de confidentialité, tableau des durées.
- Phrase (lignes) :
  - « Demande d'exercice de vos droits et sa réponse : cinq ans après la réponse. »
  - « Fichier de vos données préparé pour vous : sept jours. »
  - « Nom de contact d'une entreprise cliente : trois ans après son dernier document, paiement ou changement de sa fiche. »
  - « Documents d'un exercice : dix ans, puis effacés quand l'entreprise l'accepte. »
- Source : C. civ., art. 2224 [S11] ; RGPD, art. 5, § 1, e [S1].
- Vient de : D8, Q21.4 a.

### 9.2 Conditions générales : le contrat de sous-traitance (remplit CG12)

**CG21.1 · Objet et durée** : « Le présent contrat fixe les conditions dans lesquelles [éditeur] traite, pour le compte de la société, les données personnelles de son activité, pendant la durée de son abonnement et jusqu'à la livraison de son export complet. » Source : RGPD, art. 28, § 3 [S1] ; [S7], clauses 1 et 6. Vient de : D4.

**CG21.2 · Instructions et confidentialité** : « Nous ne traitons ces données que sur vos instructions documentées, que sont l'usage de PILIQI et ses réglages. Nous vous prévenons si une instruction nous paraît contraire à la loi. Chaque personne qui y accède s'est engagée à la confidentialité. » Source : art. 28, § 3, a et b [S1] ; [S7], clause 7.1. Vient de : D4.

**CG21.3 · Sous-traitants ultérieurs** : « Vous nous autorisez à recourir aux sous-traitants de la liste publiée [lien]. Nous vous annonçons tout ajout ou remplacement trente jours avant, par e-mail : vous pouvez vous y opposer et résilier sans frais. Aucun ne traite vos données hors de l'Union européenne. » Source : art. 28, § 2 et 4 [S1] ; [S7], clause 7.7, option 2. Vient de : D4.

**CG21.4 · Aide** : « Nous vous aidons à répondre aux demandes des personnes, par la page « Données personnelles ». Nous vous donnons le registre prérempli de vos traitements dans PILIQI et vous prévenons de toute violation dans les 24 heures. » Source : art. 28, § 3, e et f ; 33, § 2 [S1] ; [S7], clauses 8 et 9. Vient de : D1, D5, D6.

**CG21.5 · Fin du contrat** : « À la fin, nous vous livrons l'export complet dans les 30 jours. Puis, selon votre choix, nous effaçons vos données aussitôt, ou chacune au terme de son délai légal. Nous vous remettons une attestation de départ. » Source : art. 28, § 3, g [S1] ; [S7], clause 10 ; `outillage.md`, l. 73. Vient de : D9.

**CG21.6 · Audits** : « Nous mettons à votre disposition les informations qui démontrent le respect de ce contrat, et permettons les audits que vous ou un auditeur mandaté menez, sur rendez-vous. » Source : art. 28, § 3, h [S1]. Vient de : D4.

### 9.3 Mentions légales et cookies

- **CT21.1** : aucun témoin nouveau. Les pages de la partie (N21.1 à N21.10) n'en posent aucun, et les témoins de CT0 à CT6 restent les seuls (`ecrans.md`, l. 39 ; [S3]).
- Mentions légales : rien de nouveau. Scaleway reste l'hébergeur de ML4.

## 10. Pour les pages de présentation du site public

À écrire, dans `cahier/9-site-public/pages-de-presentation.md`, sous « Partie 21 » :
- « Vos données restent les vôtres : vous les exportez quand vous voulez, et à votre départ, nous vous livrons tout, puis nous effaçons ce que vous nous dites d'effacer. » (D9 ; `outillage.md`, l. 73).
- « Une demande de données d'un de vos clients ? PILIQI la suit pour vous, avec son échéance, et prépare votre réponse. » (D1).
- « Hébergé en France, chez Scaleway, sans aucun sous-traitant hors de l'Union européenne. » (`outillage.md`, l. 71 ; D4).

À ne pas écrire :
- « conforme au RGPD », « certifié » ou « garanti », qu'aucune certification ne prouve ;
- toute phrase qui dirait que PILIQI répond aux personnes à la place de l'entreprise ;
- toute phrase sur des données de santé (Q21.5 a).

