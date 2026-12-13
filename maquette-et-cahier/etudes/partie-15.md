# Étude de complétude · partie 15 : échanges entre le cabinet et le client lié (M18) et « Mon cabinet »

Faite le 13/12/2026 sur la maquette de la branche `claude/sauvegarde-maquette-cahier` (commit e1f6d5f1, lue sans rien modifier), et sur les règles du dépôt au commit 2e1afefb (règles de la partie 13 écrites le 13/12/2026 pendant l'étude : `equipe-du-cabinet.md` créé, l'équipe et les dossiers sortis de `cabinets.md` ; `isolation-cabinets.md`, `developpement.md`, `paiements-et-avoirs.md`, `emails-audit-fichiers.md` et `caisse-et-clotures.md` changés) :

- les écrans de la partie (`PARTIES-ET-ECRANS.md`) :
  - espace du cabinet, tous « (d) à moderniser » : l'onglet « Échanges » des dossiers 122, 134, 141, 155, 169, 183 et 196 (point discuté D22) ; 216 « À traiter » ; 218 « Messagerie » ;
  - espace de la société, tous « (c) maquette unique » : 088 « Vue d'ensemble », 089 « À faire », 090 « Messages » et 091 « Documents » de « Mon cabinet », et 098 « SAS Atelier Morel », la vue miroir ;
- les images vues : 122, 141, 216, 218, 088, 089, 090, 091 et 098 ; pour ce que la partie leur impose, 075 « Bonjour J. Morel » (société), 001 « Tableau de bord » et 018 « Factures d'achat » (établissement de Montreuil). 134, 155, 169, 183 et 196 sont jugées sur 122 et 141, dont elles sont les jumelles (même fonction `tEch`, autres données) ;
- leur code, lu par fonction :
  - `maquette/demo/app-cab.js` : `REQ_TY`, `REQ_ST`, `teamHtml`, `cabQueue` (l. 115), `cabMsgs` (l. 141), `thread`, `A.askpc`, `F.askpc` ;
  - `app-cab2.js` (l. 418 à 443) : `reqCab`, `tEch`, `A.reqclose`, `F.newreq`, `F.msg` ;
  - `app-soc.js` : `mcHead`, `SOC_ST`, `mcNotLinked`, `mcOver`, `mcTodo`, `reqBodyBase`, `answerForm`, `F.answer`, `mcMsg`, `mcDocs` ;
  - `app-fin2.js` (menu « Mon cabinet », `viewCab`, `MIR_T`, `MIR_A`, `MIR_F`, `sanitize`, `mirView`, `askModal`, `F.ask`), `app-core.js` (`tasksBase`, l. 481), `app-fin.js` (`tasks`, l. 329), `app-ui.js` (`navItem`, l. 149), `app-cabr.js` (`viewCab`, l. 176, et son bandeau « Écran proposé »), `app-compta.js` (`F.cptq`), `app-real4.js` (`pgSocCabinet`, l. 129) ;
- `cahier/2` : `partie-14-echanges-cabinet-client.md` et les tables `fils_messages`, `messages`, `questions_dossier`, `demandes_documents`, `questions_pieces`, `suivis_pieces_cabinet`, `pieces_deposees`, `documents_remis`, `notifications` ; `echanges_interfaces`, lue aussi, est le journal des échanges de la société avec les services extérieurs (S111, partie 2) et ne touche pas la partie 15 malgré son nom ;
- `cahier/1`, § 22 (M18 : E-M18-01 à 05, EF-M18-04, 05, 10, 11, 13 à 17, RG-M18-02, 05, 06, RG-LI-05, 09, 10) ; `cahier/4` : S11, S26, EQ5, EQ6, EQ15, R180 à R185 ; `cahier/5` : L49, L50, L52, L56, L70 ;
- les règles, lues en entier : `CLAUDE.md`, `cabinets.md`, `equipe-du-cabinet.md`, `isolation-et-lectures.md`, `isolation-cabinets.md`, `comptes-et-equipe.md`, `emails-audit-fichiers.md`, `tableau-de-bord.md`, `ecrans.md`, `nouveau-piliqi.md`, `organisation-du-travail.md` ; lues par recherche ciblée : `connexion-et-securite.md`, `achats-et-stock.md`, `charges-et-tva.md`, `comptabilite.md`, `caisse-et-clotures.md` (« Conservation et effacements »), `developpement.md` (« Vitesse », tables de l'espace du cabinet), `paiements-et-avoirs.md` (jetons) ;
- les études des parties 2 (V7, E19, C12), 3 (Q3.1, Q3.4, F3.4), 10 (charges renvoyées, F10.7), 11 (E11.1, E11.2, E11.5, F11.2), 13 (Q13.2, Q13.4, R13.1, R13.2, M13.43, C13.1, F13.3, F13.20, F13.21) et 14 (Q14.3, Q14.4, M14.8, M14.14, M14.19, M14.23, M14.26, N14.1, N14.3, C14.5, C14.6), citées sans les refaire.

Les numéros d'écrans sont ceux de la galerie (`PARTIES-ET-ECRANS.md`, liste des 229). Les numéros de ligne des règles sont ceux du commit 2e1afefb.

Cinq décisions de l'éditeur s'appliquent à toute l'étude :

- 10/12/2026, confirmée le 13/12/2026 : les écrans de l'espace du cabinet se modernisent, au style des écrans nouveaux (`ecrans.md`), avec toutes leurs fonctionnalités et ce qui leur manque. Ici : l'onglet « Échanges » des sept dossiers, 216 et 218.
- 13/12/2026 : les écrans de l'espace de la société venus avec la maquette unique se gardent tels quels (088, 089, 090, 091, 098), et ne se complètent que de ce qu'une règle exige, à leur aspect, sans rien en retirer ni en changer (`ecrans.md`, l. 17). Il en va de même des écrans de l'établissement que la partie touche (001, 007, 018 et leurs voisins).
- 12/12/2026, écrite dans `cabinets.md`, l. 15 : le cabinet lié et l'expert-comptable déclaré ont les mêmes droits sur la société ; seule leur place change. Le cabinet lié travaille depuis l'espace de son cabinet, dans le dossier de son client ; l'expert-comptable déclaré travaille dans l'espace de la société, où il voit et fait ce que le cabinet lié voit et fait dans le sien. C'est le fil de l'étude : pour chaque échange (question sur une pièce, question du dossier, demande de document, message, dépôt, charge renvoyée), où le cabinet lié le fait, où l'expert-comptable déclaré le fait, et où la société répond (section 2.1).
- 13/12/2026 : l'éditeur n'est jamais obligé de répondre ; l'option a de chaque question s'applique sans réponse. Une recommandation ne remplace jamais une décision de l'éditeur déjà écrite : une question qui la contredit reste ouverte, et l'étude le dit.
- 13/12/2026 : sur la page de revue, tout écran qui touche un écran existant se montre « Tel qu'il est » à côté de « Ce que je vais faire » ; chaque entrée de la section 6 donne le chemin de son image dans `modeles/ecrans/` et la liste précise de ce qui change.

Repères utilisés dans tout le texte :

- M15.1 à M15.42 : manques ;
- D1 à D3 : décisions de droit de cette étude, à numéroter dans `cahier/4` par le coordinateur ; « cahier/4 · EQ15 » : une entrée existante ; « Q14.3 de l'étude de la partie 14 » : un repère d'une autre étude ;
- Q15.1 à Q15.6 : questions pour l'éditeur ;
- R15.1 à R15.3 : écrans existants de l'espace du cabinet, redessinés ; E15.1 à E15.7 : écrans existants de l'espace de la société et de l'établissement, gardés et complétés ; N15.1 à N15.5 : écrans nouveaux ; F15.1 à F15.14 : défauts ;
- C15.1 à C15.6 : contradictions ;
- [S1] à [S9] : sources (section 8) ; PC15.n et CG15.n : lignes pour les pages légales (section 9).

« Société » désigne l'entreprise inscrite à PILIQI, « établissement » chacun de ses SIRET ; « client », la société qu'un cabinet suit ; « dossier », sa fiche de travail dans le cabinet. « Comptable » désigne, comme dans `charges-et-tva.md`, le cabinet lié ou l'expert-comptable déclaré. « Échange » désigne ici chacune des six choses qui passent entre le comptable et la société : la question sur une pièce d'un établissement (`questions_pieces`), la question du dossier (sur une pièce déposée, une opération bancaire, une écriture ou la révision, `questions_dossier`), la demande de document (`demandes_documents`), le message (`fils_messages`, `messages`), le dépôt d'une pièce par la société (`pieces_deposees`) et la charge renvoyée avec un mot (`charges-et-tva.md`, l. 41 à 43). Les images et le code parlent encore de « magasin » par endroits (075, 001, 018 : « Responsable du magasin », « Charges du magasin ») : le défaut renvoie à F3.4 de l'étude de la partie 3. La partie couvre les échanges et « Mon cabinet » ; le lien lui-même et l'équipe du dossier sont la partie 13, les lectures que le lien ouvre la partie 14, la production et la vue miroir de chaque onglet les parties 16 et 17 : l'étude ne les cite que pour ce que la partie 15 leur impose.

## 1. En bref

**Les échanges sont la partie la moins décidée du lien : la règle tient en trois lignes (`cabinets.md`, l. 27 et 31 ; `comptes-et-equipe.md`, l. 66), décisions de l'éditeur qui ne disent ni le lieu ni le détail, et la maquette en montre une version d'avant ces règles : une seule conversation par dossier, des demandes sans cible ni relance, aucun endroit où l'équipe d'un établissement répond à une question sur sa pièce, et rien du tout pour l'expert-comptable déclaré, à qui une décision de Claude du 13/12/2026 refuse la messagerie alors que l'éditeur lui donne les mêmes droits qu'au cabinet lié.**

- **42 manques :** droit 6, besoins des professionnels 11, écrans et états 13, pour le lot du code 12.
- Les plus lourds :
  - la question sur une pièce d'un établissement (posée depuis « Ventes et achats ») n'arrive nulle part : `F.cptq` prévient le propriétaire et l'envoie sur 103 « Cabinet comptable », qui ne la montre pas ; la règle veut que tout compte qui voit la pièce réponde, responsables et vendeurs compris, qui n'ont pas « Mon cabinet » : il faut un bloc sur la fiche de la pièce, une entrée de l'« À faire » de l'établissement et une ligne d'isolation (M15.13, E15.6, F15.5) ;
  - l'expert-comptable déclaré n'a ni message, ni demande de document, ni question du dossier, ni dépôt reçu à l'endroit d'une demande : `cabinets.md`, l. 16 (décision de Claude) le refuse, contre la l. 15 (décision de l'éditeur) ; l'étude recommande la parité, par des tables de la déclaration et une page « Échanges » dans l'espace de la société (C15.1, Q15.1, N15.1) ;
  - « Un fil par sujet » (`cabinets.md`, l. 31) n'est dessiné nulle part : 090, 218 et l'onglet « Échanges » montrent une seule conversation par dossier ; il manque la liste des fils, le sujet, le fil né d'une demande ou d'une pièce, la clôture, l'état lu ou non lu, et les pièces jointes du côté du cabinet (M15.10, M15.11, R15.1, R15.3, E15.3) ;
  - 216 « À traiter » rassemble ce qui reste à faire hors de l'accueil, contre `tableau-de-bord.md`, l. 30 ; 089 aussi, mais elle se garde comme la « liste filtrée » où mène le bloc « Mon cabinet » de 075 (C15.2, Q15.2) ;
  - les demandes de documents n'ont ni texte, ni échéance, ni cible, ni état « Annulée » ou « Je n'ai pas ce document », ni relance décrite ; une réponse ne remonte pas à la pièce ou à l'opération qu'elle justifie (RG-M18-02) (M15.8, M15.9, M15.15, Q15.3) ;
  - rien ne dit combien de temps se gardent les messages et les demandes, ce que la société en garde à la fin du lien (ce sont des données du cabinet), ni qui lit un fil qui parle de la paie (M15.1 à M15.3, D1, D2, Q15.4) ;
  - aucune règle ne borne la taille ni le nombre des fichiers joints (M15.4, D3) ;
  - aucune table de totaux nouvelle n'est nécessaire : chaque nombre de la partie se compte sur un index partiel des seules lignes en attente (`developpement.md`, l. 60) ; il manque l'état « lu » des fils, une table de lecture par compte (M15.33, « Vitesse »).
- 3 décisions de droit :
  - D1 : les échanges se gardent dix ans, sans purge, comme le dossier ; la fin du lien ne les efface pas ; chacun garde ses lignes (le cabinet sa production, la société ses dépôts, ses réponses sur ses pièces et ce que Q15.4 lui remet) ; un membre retiré ne les lit plus, son nom y reste ;
  - D2 : un fil, une demande ou une question qui touche la paie se marque « Paie » et ne se lit, des deux côtés, que par ceux qui lisent la paie ;
  - D3 : chaque fichier joint pèse au plus 10 Mo, dix fichiers au plus par envoi, des types de `emails-audit-fichiers.md` ; une photo de facture papier déposée suit la l. 79 de cette règle.
- Compléments de `cahier/4` : EQ15 (secret entre membres : décret n° 2012-432, art. 147 et 148, lus), S11 (L. 102 B du LPF lu dans une édition du 27/11/2026 qui dit encore six ans : à revoir), R182 (art. 163 et 168 du décret, lus en entier).
- 6 questions pour l'éditeur, avec mon choix par défaut :
  - Q15.1 : l'expert-comptable déclaré a les mêmes échanges que le cabinet lié (messages, demandes, questions du dossier, dépôts), gardés dans des tables de la déclaration et copiés dans le dossier au rattachement (a) ;
  - Q15.2 : 216 « À traiter » se fond dans l'« À faire » de l'accueil du cabinet (R13.1), ses filtres par dossier et par urgence gardés (a) ;
  - Q15.3 : chaque échange prévient par la cloche et par un e-mail ; la relance se fait à la main, une par jour et par échange au plus ; aucune relance ne part d'elle-même (a) ;
  - Q15.4 : à la fin du lien, la société reçoit une copie figée de ses échanges, remise comme un livrable (a) ;
  - Q15.5 : un dépôt pas encore utilisé se retire de la vue du comptable ; le fichier reste gardé dix ans (a) ;
  - Q15.6 : du côté du cabinet, écrit dans les échanges tout membre de l'équipe du dossier sauf la consultation ; le propriétaire du cabinet lit sans écrire (a).
- Écrans : 3 entrées pour les 9 écrans du cabinet (R15.1 « Échanges » : 122, 134, 141, 155, 169, 183, 196 ; R15.2 « À traiter » : 216, fondu dans R13.1 ; R15.3 « Messagerie » : 218) ; 7 entrées pour les écrans de la société et de l'établissement gardés et complétés (E15.1 à E15.5 : 088, 089, 090, 091, 098 ; E15.6 : fiche et listes des pièces de l'établissement et son « À faire » ; E15.7 : le bloc « Mon cabinet » de 075) ; 5 écrans nouveaux (N15.1 « Échanges » de l'expert-comptable déclaré, N15.2 fenêtre « Nouvelle demande au client », N15.3 fenêtre « Répondre », N15.4 « Vos échanges avec votre expert-comptable » du côté de la société, N15.5 « Questions de votre comptable » de l'établissement).
- 14 défauts, dont le bandeau « Écran proposé » (F15.1), « toute l'équipe du cabinet les voit » (F15.2), une seule conversation par dossier (F15.3), la question sur une pièce envoyée sur une page qui ne la montre pas (F15.5), la vue miroir où l'administrateur agit alors qu'il ne fait que lire (F15.7), la date « 12/10/2027 » pour le 10/12/2027 (F15.9), le dossier non relié dans la messagerie (F15.10) ; repris sans être comptés : F3.4, F13.20, F13.21.
- 6 contradictions : `cabinets.md`, l. 15 contre l. 16 (C15.1) ; 216 et 089 contre `tableau-de-bord.md`, l. 30 (C15.2) ; 067 et 069 « maquette unique » contre 216 et 218 « à moderniser » (C15.3, même cas que C14.5) ; le nom du cabinet joint à chaque action contre le panneau d'un établissement qui ne révèle aucune autre société (C15.4) ; la société qui répond dans des tables du cabinet sans ligne d'isolation (C15.5) ; `pieces_deposees` qui efface un fichier avant les dix ans de la règle (C15.6).
- Pages légales : PC15.1 à PC15.3, CG15.1 et CG15.2. Lignes d'isolation : quatre dans `isolation-cabinets.md`, deux compléments dans `isolation-et-lectures.md` (l. 30 et 38) (section 6).
- Ce qui reste incertain :
  - l'art. L. 102 B du LPF, lu dans l'édition de codes.droit.org du 27/11/2026, dit encore six ans, quand `cahier/4` (S11) lit dix ans par la loi n° 2026-534 pour les délais qui expirent après le 01/01/2027, lue seulement dans des commentaires : l'édition peut ne pas montrer encore une rédaction à venir ; D1 n'en dépend pas (L. 123-22 du code de commerce et la règle du dossier donnent dix ans) ;
  - le RGPD (art. 5, 13, 17, 28, 32), la page de la CNIL sur les durées de conservation et le BOFiP de la numérisation (BOI-CF-COM-10-10-30) ne sont lus qu'en résumé ; Légifrance refuse la lecture automatique ;
  - le décret n° 2012-432 est lu dans l'édition du Conseil national de l'Ordre de janvier 2024 : un changement plus récent n'est pas vérifié ; l'ordonnance n° 45-2138 dans sa version en vigueur au 10/01/2022 ;
  - la parité de Q15.1 a demande des tables de la déclaration à côté de celles du cabinet ; une seule table pour les deux contredirait `isolation-et-lectures.md`, l. 31, décision de l'éditeur, et n'est pas proposée ;
  - 134, 155, 169, 183 et 196 ne sont jugées que sur 122 et 141 ; la fiche d'une pièce de l'établissement, où N15.5 se place, n'a pas d'image dans la galerie.

## 2. Ce qui est complet

### 2.1 Où chacun échange : le cabinet lié, l'expert-comptable déclaré et la société, échange par échange

| Échange | Le cabinet lié le fait | L'expert-comptable déclaré le fait | La société répond ou le lit | Même façon ? |
|---|---|---|---|---|
| Question sur une pièce d'un établissement | « Ventes et achats » du dossier, vue « Suivi des pièces », « Poser une question » (R14.1 de l'étude de la partie 14 ; `cabinets.md`, l. 24) | « Ventes et achats » de l'espace de la société, même vue (N14.1 ; `cabinets.md`, l. 28) | Tout compte qui voit la pièce, « prévenu et relancé » (`cabinets.md`, l. 27 ; `comptes-et-equipe.md`, l. 66) : aucun écran ne le montre (M15.13, F15.5) ; avec cette étude, sur la fiche de la pièce dans le panneau de l'établissement (N15.5, E15.6) | Oui par la règle ; la table `questions_pieces` vise déjà le lien ou la déclaration (C13.1, appliquée au cahier 2) ; non à l'écran, faute de lieu de réponse |
| Question du dossier (pièce déposée, opération bancaire, écriture, révision) | Onglet « Pièces » du dossier (`F.askpc`), onglet « Échanges » (`F.newreq`, type « Question »), révision (partie 16) | Rien : `questions_dossier` est une table du cabinet, que la base refuse dans une société qui n'est pas un cabinet (`isolation-et-lectures.md`, l. 31) | Le propriétaire, dans 089 « À faire » (`mcTodo`) | Non (C15.1, Q15.1) |
| Demande de document | Onglet « Échanges » (« Nouvelle demande au client ») ; l'assistant « demande des pièces au client » (`equipe-du-cabinet.md`, l. 36) | Rien, pour la même raison | Le propriétaire, dans 089, par `answerForm` (texte et un fichier) | Non (C15.1, Q15.1) |
| Message | Onglet « Échanges » (« Messages avec [dirigeant] »), 218 « Messagerie » | Rien : « sa messagerie » n'existe qu'avec un cabinet lié (`cabinets.md`, l. 16, décision de Claude du 13/12/2026) | Le propriétaire écrit, l'administrateur de tous les établissements lit (`comptes-et-equipe.md`, l. 65), dans 090 « Messages » | Non (C15.1, Q15.1) |
| Dépôt d'une pièce par la société | Le cabinet la lit dans « Documents » du dossier et à l'endroit de la demande, selon le partage « justificatifs déposés » (`cabinets.md`, l. 29) | Il lit les justificatifs déposés dans l'espace de la société, selon le même partage (`cabinets.md`, l. 29) | Le propriétaire dépose dans 091 « Documents » ou en réponse dans 089 | En partie : la société sans cabinet lié n'a pas 091 ; sa pièce de charge passe par « Charges » (091 le dit déjà pour l'IS : « Une facture, un ticket de dépense ? ») |
| Charge renvoyée avec un mot | « Charges » du dossier (R14.2) | « Charges » de l'espace de la société (`charges-et-tva.md`, l. 19) | Qui l'a déposée, dans « Charges », et l'entrée « N charges renvoyées par votre comptable » (`charges-et-tva.md`, l. 49) | Oui (étude de la partie 10) |
| Message de PILIQI sur un réglage fiscal | Écrit dans le fil du dossier et dans l'« À faire » du cabinet (`cabinets.md`, l. 76 ; `isolation-cabinets.md`, l. 53) | Dans son « À faire » seulement, faute de fil | — | Presque : l'expert-comptable déclaré n'a pas la trace dans un fil (Q15.1 a la lui donne) |

### 2.2 Ce qui est décidé et dessiné

| Décision | Règle | Écran | Dessiné ? |
|---|---|---|---|
| Un fil par sujet, rattaché au dossier ; un compte du cabinet ne lit que les fils des dossiers qu'il voit ; la société les lit selon ses droits sur « Mon cabinet » | `cabinets.md`, l. 31 ; `isolation-et-lectures.md`, l. 38 ; `isolation-cabinets.md`, l. 45 | 090, 218, « Échanges » | Non : une seule conversation par dossier (F15.3) ; 218 dit que « toute l'équipe du cabinet les voit » (F15.2) |
| La société répond aux questions sur ses pièces, par un texte ou une pièce jointe, tout compte qui voit la pièce | `cabinets.md`, l. 27 ; `comptes-et-equipe.md`, l. 66 | aucun | Non (F15.5) |
| « Mon cabinet » : le propriétaire, et en lecture l'administrateur de tous les établissements ; seul le propriétaire accepte, règle et met fin | `cabinets.md`, l. 69 ; `comptes-et-equipe.md`, l. 64 et 65 ; `isolation-cabinets.md`, l. 41 | 088 à 099 | En partie : la vue miroir laisse l'administrateur agir (F15.7) |
| La vue miroir : la production du dossier en lecture seule, sauf la vigilance, la rentabilité et les notes internes, tant que le lien est actif | `cabinets.md`, l. 30 ; `isolation-cabinets.md`, l. 43 | 098 et ses onglets | Oui (`mirView`, `sanitize`, `socLock`) ; l'onglet « Échanges » du miroir écrit (`MIR_F`) : voir E15.5 |
| Un membre ne voit que les dossiers où il a un rôle ; l'assistant demande des pièces et pose des questions ; la consultation lit | `equipe-du-cabinet.md`, l. 33 à 41 | 216, 218, « Échanges » | En partie : 216 et 218 montrent tous les dossiers à tous les comptes |
| Un dossier sans signataire garde la collecte, le brouillard et les questions au client | `equipe-du-cabinet.md`, l. 32 | « Échanges » | Oui, rien n'y bloque les échanges |
| Le cabinet quitté, le dossier « lien terminé » ; un nouveau cabinet ne lit rien de la révision du précédent | `cabinets.md`, l. 77 à 79 ; `isolation-cabinets.md`, l. 54 et 55 ; RG-LI-09 ; Q14.3 a de l'étude de la partie 14 | aucun | Non (M15.19) |
| Les comptes de l'expert-comptable déclaré appartiennent à la société, et n'ouvrent aucun de ses établissements | `isolation-et-lectures.md`, l. 39 ; `cabinets.md`, l. 87 | — | Sans objet ici : ses avis à la société sont des avis de PILIQI à des comptes de la même société (M15.16) |
| Plafonds des e-mails du cabinet : 60 par heure et par compte, 200 par heure et par cabinet, une relance par jour et par question | `emails-audit-fichiers.md`, l. 29 | — | Rien ne montre ni la relance ni son plafond (M15.23) |
| Fichiers reçus : type lu dans le contenu, HEIC converti, PDF dangereux refusé, antivirus au dépôt et au téléchargement, gardés dix ans octet pour octet, téléchargés en pièce jointe | `emails-audit-fichiers.md`, l. 70 à 83 (« pièces du cabinet et de la société, pièces jointes des messages ») | 089, 091 | En partie : `accept=".pdf,image/*"` (F15.8), aucun message de refus |
| La cloche : cartes d'avis, lue toutes les 30 secondes | `ecrans.md`, l. 43 à 49 | 075 (pastille « 2 ») | Oui |
| Aucun menu n'affiche de nombre | `tableau-de-bord.md`, l. 30 | menus de « Mon cabinet » et du cabinet | Oui : `navItem` ignore le nombre qu'on lui passe (`todo`, `unreadMsg`) ; aucune image n'en montre |
| Le cabinet n'ouvre jamais un établissement de son client | `cabinets.md`, l. 17 | « Échanges » | Oui ici ; `A.cabetab` ailleurs (F13.20) |
| Les comptes de l'expert-comptable déclaré appartiennent à la société | `isolation-et-lectures.md`, l. 39 | — | Sans objet : ses échanges sont des données de la société (Q15.1) |

## 3. Ce qui manque

Chaque manque dit l'écran ou la table qu'il touche, et renvoie à la décision, à la question ou à l'entrée de la section 6 qui le traite.

### 3.1 Droit

- **M15.1 · La durée des échanges.** `caisse-et-clotures.md`, l. 108, garde dix ans « les documents, registres, journaux des événements et le journal d'audit » ; `equipe-du-cabinet.md`, l. 59, garde dix ans « dossiers, équipes, rôles et leur historique ». Ni l'une ni l'autre ne nomme les messages, les demandes, les questions ni les dépôts, qui ne sont pas dans la liste fermée de ce qui s'efface (`caisse-et-clotures.md`, l. 111 à 121). Le RGPD veut une durée pour chaque donnée (art. 5, § 1, e). → D1.
- **M15.2 · Ce que chacun garde à la fin du lien.** Les messages, les demandes et les questions du dossier sont une production du cabinet (`isolation-et-lectures.md`, l. 31) ; la société ne les lit que « tant que le lien est actif » (`isolation-cabinets.md`, l. 41). À la fin, elle perd ses propres messages et les demandes auxquelles elle a répondu, alors qu'elle garde les livrables remis (`cabinets.md`, l. 30) et ses dépôts (`isolation-et-lectures.md`, l. 30). → D1, Q15.4.
- **M15.3 · Les échanges qui parlent de la paie.** Les données de paie ne se lisent que par le gestionnaire de paie et le signataire du côté du cabinet (`equipe-du-cabinet.md`, l. 40), par le propriétaire et l'administrateur qui a l'autorisation « Paie » du côté de la société (`comptes-et-equipe.md`, l. 65 et 67). Un message, une demande ou une question est un texte libre, avec ses pièces jointes (bulletin, arrêt de travail, contrat) : rien ne le range à part, et toute l'équipe du dossier le lit. → D2.
- **M15.4 · La taille et le nombre des fichiers joints.** `emails-audit-fichiers.md` règle le type, l'antivirus et la conservation, pas la taille ni le nombre ; l'image acceptée V7 de l'étude de la partie 2 dit « 10 Mo au plus » pour les pièces de la vérification (E19, C12). → D3.
- **M15.5 · L'information des personnes dont le nom passe dans les échanges.** Le nom de qui répond (`repondue_par_nom`), de qui dépose (`deposee_par_nom`), de qui écrit (`auteur_id_nom`) part au cabinet ; un salarié de l'établissement qui répond sur sa pièce ne le sait pas forcément. L'information revient à la société, responsable du traitement, et au cabinet pour ce qu'il garde (`equipe-du-cabinet.md`, l. 58 ; RGPD, art. 13 et 28, lus en résumé). → PC15.1, PC15.2 ; la phrase courte de la première connexion (`comptes-et-equipe.md`, l. 27) le dit déjà pour les données du compte, il suffit d'y ajouter les échanges (section 9).
- **M15.6 · La photo d'une facture papier déposée en réponse.** `emails-audit-fichiers.md`, l. 79, range la photo d'une facture papier dans un PDF, avec son empreinte, et rappelle à la société les conditions qui dépendent d'elle avant de jeter le papier. Le formulaire de réponse (`answerForm`) et le dépôt de 091 ne demandent pas si la pièce est une facture papier, et ne montrent pas ce rappel. → D3 (dernier point), N15.3.

### 3.2 Besoins des professionnels

- **M15.7 · L'expert-comptable : voir d'un coup d'œil ce qui attend le client et ce qui est revenu.** Par dossier : demandes ouvertes, en retard, réponses reçues pas encore traitées, dépôts nouveaux, messages non lus. 216 le fait pour tous les dossiers, hors de l'accueil (C15.2) ; l'onglet « Échanges » ne le résume pas. → R15.1 (bandeau de nombres), R15.2.
- **M15.8 · Le collaborateur : une demande précise.** La maquette n'a qu'« Objet », « Message » et « Réponse attendue avant le » ; `demandes_documents` a une cible (`operation_bancaire`, `piece_manquante`, `question_revision`, `ecriture`) que l'écran ne propose pas ; EF-M18-13 veut le dépôt « à l'endroit de la demande ». Il faut choisir la cible (une opération bancaire non justifiée, une écriture, une pièce), demander plusieurs pièces d'un coup (une ligne par pièce manquante, une demande chacune), et voir la demande depuis sa cible. → N15.2.
- **M15.9 · Le collaborateur : après la réponse.** Les gestes existent (« Comptabiliser la pièce jointe », « Catégoriser l'opération », « Rapprocher la banque », « Revoir la pièce », « Clore ») ; il manque « Redemander » quand la pièce ne convient pas, avec un mot obligatoire (comme la charge renvoyée), et le passage « Reçue » → « Traitée » de RG-M18-06, que la maquette appelle « Fait » ou « Clos » sans les distinguer. → R15.1.
- **M15.10 · Des pièces jointes dans les deux sens.** Le cabinet ne peut joindre un document à un message (un projet de lettre, un tableau à remplir) ; `messages` n'a qu'une pièce déposée par le client. → M15.36, R15.1, R15.3.
- **M15.11 · Un fil par sujet.** Liste des fils du dossier, sujet obligatoire, fil ouvert depuis une demande, une question ou un écran du miroir (« Poser une question sur cet écran »), clôture et réouverture, recherche dans les sujets. → R15.1, R15.3, E15.3, E15.5.
- **M15.12 · L'expert-comptable déclaré : les mêmes échanges.** Il pose des questions sur les pièces (N14.1) et renvoie des charges ; il ne peut ni écrire à la société, ni lui demander un document, ni poser une question sur une opération bancaire ou une écriture de la comptabilité qu'il tient dans la société. → C15.1, Q15.1, N15.1, N15.4.
- **M15.13 · L'équipe qui répond : responsable, vendeur, administrateur d'un établissement.** La règle les fait répondre sur les pièces qu'ils voient ; ils n'ont pas « Mon cabinet ». Il leur faut l'entrée « Comptable · N questions de votre comptable sur vos pièces » dans l'« À faire » de leur tableau de bord, la liste filtrée des pièces en question, et sur la fiche de la pièce la question, la réponse et la pièce jointe. → E15.6, N15.5.
- **M15.14 · Le chef d'entreprise : répondre depuis son téléphone.** Une photo de plusieurs pages rangée dans un seul PDF (EF-M18-05), plusieurs fichiers par réponse, et la réponse « Je n'ai pas ce document » avec un mot. `answerForm` prend un seul fichier. → N15.3, D3.
- **M15.15 · Le chef d'entreprise : répondre autrement que par le document demandé.** « Je n'ai pas ce document » (la demande passe « Sans document », le cabinet décide), « Poser une question en retour » (seul le type « tva » l'a, par un message), et voir la demande dans le fil qu'elle a ouvert. → N15.3, E15.2.
- **M15.16 · Les avis.** Qui reçoit quoi, par la cloche et par e-mail, n'est écrit nulle part : la règle dit « prévenu et relancé » (`cabinets.md`, l. 27). Pour l'expert-comptable déclaré, dont les comptes appartiennent à la société (`isolation-et-lectures.md`, l. 39), l'avis et la relance sont des avis de PILIQI à d'autres comptes de la même société : ni e-mail du cabinet (il n'en a pas, et les plafonds de `emails-audit-fichiers.md`, l. 29, visent « chaque compte du cabinet »), ni e-mail signé de lui ; ils restent dans les plafonds de la société (l. 14). → Q15.3.
- **M15.17 · Retrouver un échange.** Recherche dans les sujets des fils et dans les objets des demandes, filtres « Non lus », « En attente du client », « En retard », « Réponse reçue », par dossier, sur un index et jamais en lisant les messages. → R15.3, M15.41.

### 3.3 Écrans et états

- **M15.18 · Cabinet qui n'est plus vérifié et actif, société suspendue ou résiliée.** Le cabinet ne lit plus rien de ses clients (`isolation-cabinets.md`, l. 18) ; la société suspendue n'opère plus. Ni « Échanges », ni 218, ni « Mon cabinet » ne disent pourquoi rien ne s'envoie. Texte proposé, côté cabinet : « Votre cabinet n'est plus vérifié : vous ne pouvez plus échanger avec vos clients. » ; côté société : « Votre cabinet ne peut plus travailler sur votre dossier pour le moment. Vos dépôts et vos réponses restent dans votre société. » → R15.1, R15.3, E15.1.
- **M15.19 · Lien terminé.** Côté cabinet, le dossier « lien terminé » (`isolation-cabinets.md`, l. 54) : fils, demandes et questions en lecture seule, « Nouvelle demande » et « Écrire » retirés, bandeau « Lien terminé le JJ/MM/AAAA : les échanges restent lisibles par l'équipe du dossier ; rien ne part plus au client. » ; les demandes ouvertes passent « Close, lien terminé ». Côté société, « Mon cabinet » disparaît (`mcNotLinked`), et la copie de Q15.4 a se lit dans « Documents ». → R15.1, E15.4.
- **M15.20 · Déclaration retirée.** Les comptes de l'expert-comptable déclaré se ferment ; ses échanges, données de la société (Q15.1 a), restent lisibles par le propriétaire, en lecture, sous « Anciens échanges avec votre expert-comptable ». Au rattachement, ils passent dans le dossier du cabinet et la société garde les siens (`cabinets.md`, l. 95, complété par D1). → N15.4.
- **M15.21 · Membre retiré de l'équipe du dossier.** Ses messages gardent son nom, suivi de « ne fait plus partie de l'équipe du dossier » ; ses demandes ouvertes restent ouvertes et reviennent au chef de mission ; il ne lit plus rien du dossier (`equipe-du-cabinet.md`, l. 47 et 48). → R15.1.
- **M15.22 · Question ou demande sans réponse.** Après la date attendue, « En retard depuis le JJ/MM/AAAA » (la maquette a « En retard · »), entrée « Urgent » de l'« À faire » du client et de l'accueil du cabinet ; sans date, « Sans réponse depuis N jours » après sept jours. → E15.2, R15.1.
- **M15.23 · Relance.** Bouton « Relancer » ; après une relance du jour, « Déjà relancé aujourd'hui : prochaine relance possible demain. » ; nombre et dates des relances sur la demande. → Q15.3, R15.1.
- **M15.24 · Pièce refusée.** Par le contrôle des fichiers : « Ce fichier n'est pas un PDF, un JPEG, un PNG ou une photo d'iPhone : il n'a pas été envoyé. », « Ce PDF contient du code ou un formulaire : enregistrez-le de nouveau en PDF depuis votre logiciel, ou imprimez-le en PDF, puis renvoyez-le. » (`emails-audit-fichiers.md`, l. 75), « L'antivirus a trouvé un problème dans ce fichier : il n'a pas été envoyé. », « Le contrôle des fichiers est indisponible : réessayez dans quelques minutes. » (antivirus injoignable, l. 80). Par le comptable : « Redemander » avec son mot (M15.9). → N15.3, R15.1.
- **M15.25 · Fichier trop lourd, trop de fichiers.** « Ce fichier pèse 14,2 Mo : 10 Mo au plus. Prenez une photo par page ou réduisez le PDF. » ; « Dix fichiers au plus par envoi. » ; dit avant l'envoi, dans le navigateur, et vérifié de nouveau par le serveur. → D3, N15.3.
- **M15.26 · Fil vide, dossier sans échange.** « Aucun message dans ce fil. » ; « Aucun échange avec ce client pour le moment. Une demande ou un message ouvre le premier fil. » ; 218 sans dossier lié : « Aucun client lié ne vous est ouvert pour le moment. » ; 089 sans demande : « Votre cabinet n'attend rien de vous pour le moment. » (la maquette a déjà « Rien à traiter. Tout est à jour. » pour 216). → R15.1, R15.3, E15.2.
- **M15.27 · Client sans droit de répondre.** L'administrateur de tous les établissements lit « Mon cabinet » sans répondre ni écrire (`cabinets.md`, l. 69) : formulaires remplacés par « Seul le propriétaire répond aux demandes du cabinet. » et, dans les messages, « Seul le propriétaire écrit au cabinet. » ; un compte de l'établissement qui ne voit pas la pièce ne voit pas sa question (`comptes-et-equipe.md`, l. 66). → E15.2, E15.3, E15.5.
- **M15.28 · Dossier non relié.** 141 le dit déjà (« Échanges indisponibles » et l'invitation) ; 218 le liste encore comme une conversation (F15.10). → R15.3.
- **M15.29 · Fil « Paie » ouvert sans le droit de lire la paie.** « Ce fil concerne la paie : seuls les comptes qui lisent la paie l'ouvrent. » ; le fil n'apparaît pas dans la liste de qui ne le lit pas, et aucun nombre ne le compte pour lui. → D2, R15.3, E15.3.
- **M15.30 · Demande annulée par le cabinet.** `REQ_ST` a « Annulé », `demandes_documents` ne l'a pas ; la demande annulée reste dans « Déjà traité » de 089 avec « Annulée par [nom] le JJ/MM/AAAA ». → R15.1, E15.2, M15.37.

### 3.4 Pour le lot du code

- **M15.31 · Les uuids.** Aucune des tables `fils_messages`, `messages`, `questions_dossier`, `demandes_documents`, `questions_pieces`, `pieces_deposees` n'a d'uuid ; chaque écran les désigne pourtant dans une adresse ou un bouton (`isolation-et-lectures.md`, l. 22).
- **M15.32 · Les clés des tables du cabinet vers le client.** `fils_messages.ouvert_par` et `messages.auteur_id` visent « un compte du cabinet ou du client lié » par une clé simple ; `isolation-et-lectures.md`, l. 37, veut (cabinet_id, user_id) pour un compte du cabinet ; un compte du client se vise par (client_societe_id, user_id), la base exigeant exactement l'un des deux. `fils_messages` n'a pas de `lien_id` ; `questions_dossier` et `demandes_documents` ont un pont `client_societe_id` sans clé composée vers le lien.
- **M15.33 · L'état « lu ».** Aucune table ne dit ce qu'un compte a lu : il faut `lectures_fils` (fil, compte, dernier message lu, instant), une ligne par compte et par fil, écrite à l'ouverture du fil, de la société du compte qui lit (cabinet ou client), visant le fil par (cabinet_id, fil_id). C'est elle, avec `fils_messages.dernier_message_le`, qui porte « Non lus ».
- **M15.34 · `fils_messages`.** Ajouter `lien_id` (le lien du dossier au moment de l'ouverture), `nature` (`general` ou `paie`, D2), `objet_type` et `objet_id` (demande, question, pièce déposée, écran du miroir), `dernier_message_le` (pour trier et compter les non lus), `clos_par`.
- **M15.35 · `messages`.** Auteur par l'une des deux clés composées (M15.32) ; ajouter le document joint par le cabinet (M15.36) ; une ligne de PILIQI (réglage fiscal, `cabinets.md`, l. 76) sans auteur, `auteur_type = 'piliqi'`.
- **M15.36 · Les pièces jointes du cabinet.** Une table `pieces_jointes_cabinet` (cabinet, dossier, fichier reçu contrôlé comme toute pièce, empreinte, taille, type, déposée par), visée par `messages` ; jamais copiée dans la société cliente, sauf dans la copie de Q15.4 a.
- **M15.37 · `demandes_documents`.** Ajouter `texte`, `echeance` (date au calendrier du territoire du siège du client), `statut` élargi (`demandee`, `recue`, `sans_document`, `traitee`, `annulee`, `close_lien_termine`), `relances` (nombre) à côté de `relancee_le`, `annulee_par`, `motif_redemande`, `fil_id` ; la cible par sa clé composée vers une ligne du client par le lien, jamais par `cible_id` seul (`isolation-et-lectures.md`, l. 37).
- **M15.38 · `questions_pieces` et `questions_dossier`.** Ajouter l'uuid, l'état (`posee`, `repondue`, `close`), `echeance`, `relancee_le`, `relances` ; plusieurs pièces jointes par réponse (table de liaison vers `pieces_deposees`) ; la réponse remonte à sa cible (RG-M18-02) : pour une pièce d'un établissement, `suivis_pieces_cabinet.statut` passe de `question` à « Réponse reçue » (M14.8 de l'étude de la partie 14), sans changer la pièce ; `pieces_deposees` reçoit `utilisee_le` (la première suite que le comptable lui donne : comptabilisée, rapprochée, jointe à une écriture) et `retiree_le`, `retiree_par` (Q15.5), et sa colonne `chemin` ne se vide qu'au bout des dix ans (C15.6).
- **M15.39 · Les tables de la déclaration (Q15.1 a).** `fils_declaration`, `messages_declaration`, `demandes_declaration`, `questions_dossier_declaration` : mêmes colonnes que leurs jumelles du cabinet, de la société (`BelongsToSociete`), visant la déclaration par (societe_id, lien_id) et les comptes de l'expert-comptable par (societe_id, user_id) ; au rattachement, copiées dans le dossier du cabinet dans la transaction de `cabinets.md`, l. 95, et gardées dans la société. Chacune entre dans `php artisan app:verifier-isolation`.
- **M15.40 · Les jetons.** Aucun geste d'échange n'en porte : l'envoi d'un message, la création, la relance, l'annulation et la clôture d'une demande ou d'une question, la réponse, le dépôt, « Redemander », « Sans document », le retrait d'un dépôt (Q15.5). Ligne à ajouter à `paiements-et-avoirs.md` (section 6, « Lignes de règle à écrire »).
- **M15.41 · Les index des nombres (« Vitesse »).** Section suivante ; aucune table de totaux nouvelle.
- **M15.42 · Les tests.** Pour chaque échange et chaque côté (cabinet lié, expert-comptable déclaré, société, établissement) : permis et refusés par rôle (les sept rôles du cabinet, propriétaire, administrateur de tous les établissements, responsable, vendeur, expert-comptable déclaré) ; isolation (un fil, une demande ou une question d'un autre dossier, d'un autre client, d'un autre cabinet, d'un autre établissement, désigné par son uuid : « Page introuvable. ») ; lien terminé, cabinet non vérifié, déclaration retirée, membre retiré ; plafonds d'e-mails et relance d'un jour ; fichiers (11 Mo refusé, 10 Mo accepté, onze fichiers refusés, dix acceptés, PDF à JavaScript, antivirus injoignable) ; concurrence (deux réponses à la même demande, deux relances le même jour, une réponse pendant la fin du lien, deux copies au rattachement) ; en navigateur, chaque geste des écrans de la section 6, l'ouverture d'un fil déjà chargé et les filtres sans appel au serveur (`ecrans.md`, l. 26).

**Vitesse : ce que lit chaque nombre de la partie** (`developpement.md`, l. 56 à 60 : « les nombres d'une file de travail […] se comptent sur un index partiel des seules lignes en attente ») :

| Nombre | Écran | Ce qu'il lit | Index (à écrire au cahier 2) |
|---|---|---|---|
| Demandes ouvertes, en retard, réponses reçues, par dossier | R15.1, R15.2 (accueil), 218 | `demandes_documents` et `questions_dossier` en attente | partiel `(societe_id, dossier_id, statut, echeance) WHERE statut IN ('demandee','recue','sans_document')` sur chacune ; borné aux dossiers où le membre a un rôle |
| Questions sur les pièces sans réponse, réponses reçues | R14.1, R15.1, 089, N15.5, « À faire » de l'établissement | `questions_pieces` en attente, rejointe à `suivis_pieces_cabinet` par l'établissement | partiel `(societe_id, lien_id, etablissement_id, statut) WHERE statut IN ('posee','repondue')` sur `questions_pieces`, avec l'établissement recopié du suivi ; filtré par les établissements ouverts au lien et, dans l'établissement, par les pièces que le compte voit |
| Fils non lus | R15.1, R15.3, 090, accueil du cabinet, N14.3 | `fils_messages.dernier_message_le` comparé à `lectures_fils` du compte | `(societe_id, dossier_id, dernier_message_le) WHERE clos_le IS NULL` sur `fils_messages` ; clé primaire `(fil_id, user_id)` de `lectures_fils` ; on compte des fils, jamais des messages |
| « Ce que le cabinet attend de vous » (« N en attente ») | 088, 089, 075 | les demandes et questions ouvertes du lien | les index ci-dessus, filtrés par (societe client, lien_id) |
| Dépôts nouveaux pas encore vus du cabinet | R15.1, accueil | `pieces_deposees` sans suite | partiel `(societe_id, lien_id, created_at) WHERE utilisee_le IS NULL AND retiree_le IS NULL` (deux colonnes à ajouter à `pieces_deposees` : la première suite donnée par le comptable, M15.38 ; le retrait, Q15.5) |
| Pièces du mois « Question » | R14.1, accueil | index de `suivis_pieces_cabinet` (`developpement.md`, l. 58) | existant |

Aucune table de totaux de la partie 15 n'est nécessaire : chaque nombre compte des lignes en attente, peu nombreuses, sur un index partiel ; aucun ne lit l'historique des messages. M13.43 de l'étude de la partie 13 (`totaux_pieces_lien_mois`) est remplacé dans les règles par `totaux_pieces_jour` et l'index de `suivis_pieces_cabinet` (`developpement.md`, l. 57 et 58) : la partie 15 n'y ajoute rien.

**Lots du plan de construction** (`cahier/5`) : les tables d'échange sont au lot L52 (« Messagerie et « Mon cabinet » » : `questions_dossier`, `demandes_documents`, `fils_messages`, `messages`), `questions_pieces` au lot L49, `pieces_deposees` au lot L56, `documents_remis` au lot L67, la fin du lien et la vue miroir au lot L70. L'étude y ajoute : `lectures_fils` et `pieces_jointes_cabinet` au lot L52 ; les tables de la déclaration (M15.39) au lot L52, après L50 qui crée les comptes de l'expert-comptable déclaré ; N15.5 et E15.6 (la réponse dans le panneau de l'établissement) au lot L52, qui suit L49 ; la copie de Q15.4 a au lot L70 ; D3 au lot L56. Le point discuté D22 (« 15 ou 17 ») se tranche pour la partie 15 : `tEch` est l'écran des demandes et des messages du module M18, et la mention du lot 17 vise l'échéancier.

## 4. Décisions de droit

Trois décisions, là où aucune règle ne tranche, puis les compléments d'entrées existantes. Chaque texte est prêt à copier dans `cahier/4` ; les numéros définitifs sont ceux que le coordinateur leur donne. Les textes de loi sont lus le 13/12/2026 dans les éditions de codes.droit.org (Légifrance refuse la lecture automatique : réponse 403), dans l'édition du code de déontologie publiée par le Conseil national de l'Ordre (janvier 2024) et, en résumé seulement, sur le site de la CNIL et le BOFiP ; ce qui n'est lu qu'en résumé est dit.

Deux points de la consigne ne demandent pas de décision nouvelle :

- la valeur d'un document déposé comme pièce comptable : `emails-audit-fichiers.md`, l. 76 et 79, la règle déjà (fichier gardé tel quel dix ans avec son empreinte ; photo d'une facture papier rangée dans un PDF sans traitement, avec le rappel des conditions qui dépendent de la société). D3 dit seulement comment un dépôt en réponse y passe. L'art. 289 du CGI et BOI-TVA-DECLA-30-20-30 ne sont pas relus ; le BOFiP de la numérisation (BOI-CF-COM-10-10-30, § 110 à 130) n'est lu qu'en résumé ;
- la recherche de virus et les types : `emails-audit-fichiers.md`, l. 73 à 80, les règle pour « pièces du cabinet et de la société, pièces jointes des messages ». D3 ne règle que la taille et le nombre.

### Texte de D1

```markdown
## D1 · Les échanges entre le comptable et la société : durée, et ce que chacun garde

**Question.** Combien de temps se gardent les questions, les demandes de documents, les messages et les pièces déposées entre un cabinet et son client, ou entre une société et son expert-comptable déclaré ? Qui les lit après le retrait d'un membre, la fin du lien, le retrait d'une déclaration ou l'arrivée d'un nouveau cabinet ?

**Décision de Claude : les échanges se gardent dix ans à compter de leur écriture, sans purge, même après la fin du lien, le retrait de la déclaration ou le retrait d'un membre, hors les effacements de « Caisse et clôtures » ; chacun garde ses lignes : le cabinet sa production (fils, messages, demandes, questions du dossier, ses pièces jointes), la société les tables de son lien ou de sa déclaration (questions sur ses pièces et leurs réponses, pièces déposées) ; un membre retiré ne lit plus rien et son nom reste sur ce qu'il a écrit ; un nouveau cabinet ne lit jamais les échanges du précédent.**

**Pourquoi**

- « Les documents comptables et les pièces justificatives sont conservés pendant dix ans » (C. com., L. 123-22). Une pièce déposée en réponse à une demande est le plus souvent une pièce justificative ; la règle des fichiers reçus la garde déjà dix ans, octet pour octet (`emails-audit-fichiers.md`, l. 76).
- Les livres, registres, documents ou pièces sur lesquels s'exerce le contrôle de l'administration se gardent six ans (LPF, L. 102 B, I, dans sa rédaction en vigueur au 27/11/2026) ; `cahier/4` · S11 lit dix ans pour les délais qui expirent après le 01/01/2027 (loi n° 2026-534, lue seulement dans un commentaire) : dix ans couvrent l'une et l'autre lecture.
- « Les actions personnelles ou mobilières se prescrivent par cinq ans à compter du jour où le titulaire d'un droit a connu ou aurait dû connaître les faits lui permettant de l'exercer » (C. civ., 2224) : ce que le cabinet a demandé, ce que le client a répondu et quand, sont la preuve de l'un et de l'autre ; le point de départ pouvant être tardif, la durée du dossier lui-même (dix ans, `equipe-du-cabinet.md`, l. 59) est retenue.
- Les experts-comptables et leurs salariés « sont tenus au secret professionnel dans les conditions et sous les peines fixées par l'article 226-13 du code pénal » (ordonnance n° 45-2138, art. 21) ; la révélation « est punie d'un an d'emprisonnement et de 15 000 euros d'amende » (code pénal, 226-13). Ils sont soumis « à un devoir de discrétion dans l'utilisation de toutes les informations dont elles ont connaissance dans le cadre de leur activité » (décret n° 2012-432, art. 147), et s'assurent que leurs collaborateurs le respectent (art. 148) : un échange ne se lit que par qui en a besoin, et plus par un membre retiré.
- Appelé à remplacer un confrère, le professionnel l'en informe, et « le prédécesseur favorise, avec l'accord du client ou adhérent, la transmission du dossier » (décret n° 2012-432, art. 163) : la transmission est un geste du cabinet quitté et du client, hors de PILIQI ; PILIQI n'ouvre jamais au nouveau cabinet ce que l'ancien a écrit (RG-LI-09 ; Q14.3 a de l'étude de la partie 14).
- Les données ne se gardent pas plus longtemps que nécessaire (RGPD, art. 5, § 1, e) ; le droit à l'effacement ne s'applique pas à ce qu'une obligation légale fait garder, ni à ce qui sert à la constatation, à l'exercice ou à la défense de droits en justice (art. 17, § 3, b et e) : lus en résumé sur le site de la CNIL.

**Ce que PILIQI fait**

1. Chaque question, demande, message, réponse et pièce déposée se garde dix ans à compter de son écriture, sans purge ; la fin du lien, le retrait de la déclaration et le retrait d'un membre n'effacent rien ; au terme, la fonction unique des effacements (partie 21) l'efface, inscrite au journal d'audit de la société qui la tient.
2. Du côté du cabinet : l'équipe du dossier lit les échanges selon ses rôles (D2 pour la paie) ; après la fin du lien, en lecture seule, comme la révision et les livrables (`equipe-du-cabinet.md`, l. 57) ; un membre retiré ne lit plus rien, son nom reste sur ses messages et ses demandes, suivi de « ne fait plus partie de l'équipe du dossier ».
3. Du côté de la société : ses pièces déposées, les questions sur ses pièces et leurs réponses restent dans sa société, lisibles comme ses pièces ; les messages et les demandes, données du cabinet, se lisent dans « Mon cabinet » tant que le lien est actif ; à la fin, la société garde ce que Q15.4 lui remet.
4. L'expert-comptable déclaré : ses échanges sont des données de la société (Q15.1 a) ; au retrait de la déclaration, ses comptes se ferment et le propriétaire les lit en lecture ; au rattachement, ils se copient dans le dossier du cabinet, avec la comptabilité (`cabinets.md`, l. 95), et la société garde les siens.
5. Un nouveau cabinet, lié après un autre, ne lit rien des échanges du précédent ; la société lui transmet ce qu'elle veut en le déposant.
6. Aucun écran ne propose d'effacer un échange avant son terme ; la politique de confidentialité dit la durée et sa raison (PC15.2).
7. Règles : `equipe-du-cabinet.md` (l. 59, complétée), `cabinets.md` (après la l. 31), `isolation-cabinets.md` (section 6 de l'étude).

**Sources**

- Code de commerce, édition de codes.droit.org du 01/12/2026, lu le 13/12/2026 : L. 123-22.
- Livre des procédures fiscales, édition du 27/11/2026, lu le 13/12/2026 : L. 102 B, I.
- Code civil, édition XML de codes.droit.org mise à jour le 29/07/2026, lu le 10/12/2026 et relu le 13/12/2026 : 2224.
- Ordonnance n° 45-2138, version en vigueur au 10/01/2022 (texte publié par le ministère de l'Enseignement supérieur), lue le 13/12/2026 : art. 21.
- Code pénal, édition du 20/11/2026, lu le 13/12/2026 : 226-13.
- Décret n° 2012-432, code de déontologie, édition du Conseil national de l'Ordre de janvier 2024, lu le 13/12/2026 : art. 147, 148, 163.
- Règlement (UE) 2016/679, site de la CNIL, lu en résumé le 13/12/2026 : art. 5, § 1, e ; art. 17, § 3, b et e.

**Questions au professionnel**

- Dix ans à compter de l'écriture conviennent-ils aux échanges qui ne sont pas des pièces justificatives (messages, demandes restées sans réponse), ou faut-il une durée plus courte, cinq ans après la fin de la mission ?
- Le cabinet quitté doit-il pouvoir remettre au nouveau cabinet, avec l'accord du client, une copie de ses échanges, au titre de l'art. 163 ?

**État.** Décision prise le 13/12/2026 (étude de complétude de la partie 15). Règles à compléter (`equipe-du-cabinet.md`, `cabinets.md`, `isolation-cabinets.md`). Base à compléter (M15.31 à M15.39). Pages légales : PC15.2. Réponse d'un professionnel : en attente.
```

### Texte de D2

```markdown
## D2 · Les échanges qui touchent la paie

**Question.** Les données de paie ne se lisent que par certains comptes, des deux côtés. Un message, une demande ou une question est un texte libre, avec des pièces jointes : qui lit un échange qui parle d'un salarié (bulletin, arrêt de travail, contrat, variable de paie) ?

**Décision de Claude : un fil, une demande ou une question du dossier qui touche la paie porte la marque « Paie » ; il ne se lit et ne s'écrit, des deux côtés, que par les comptes qui lisent la paie ; la marque se met à l'ouverture ou plus tard, jamais ne s'enlève.**

**Pourquoi**

- Le secret professionnel (ordonnance n° 45-2138, art. 21) et le devoir de discrétion (décret n° 2012-432, art. 147, que les collaborateurs respectent, art. 148) bornent ce que chaque membre lit à ce que sa mission demande ; `equipe-du-cabinet.md`, l. 40, réserve déjà les données personnelles des salariés au gestionnaire de paie et au signataire, `comptes-et-equipe.md`, l. 65 et 67, aux comptes de la société qui ont l'autorisation « Paie ».
- Les données sont « limitées à ce qui est nécessaire » et traitées de façon à garantir leur sécurité et leur confidentialité (RGPD, art. 5, § 1, c et f) ; le responsable et le sous-traitant mettent en œuvre les mesures qui garantissent la confidentialité (art. 32, § 1, b) : lus en résumé sur le site de la CNIL. Un fil ouvert à toute l'équipe serait une voie autour de la règle de la paie.

**Ce que PILIQI fait**

1. Un fil, une demande ou une question ouverts depuis la paie du dossier ou depuis une variable de paie portent la marque « Paie » d'eux-mêmes ; tout autre se marque à l'ouverture par une case « Concerne la paie », ou plus tard par « Passer en Paie » ; la marque ne s'enlève jamais, chaque pose inscrite au journal d'audit de la société qui tient l'échange.
2. Du côté du cabinet, un échange « Paie » ne se lit et ne s'écrit que par le gestionnaire de paie et le signataire du dossier ; le propriétaire du cabinet ne le lit pas, comme les autres données personnelles des salariés (`equipe-du-cabinet.md`, l. 40). Du côté de la société, par les comptes qui lisent la paie (`comptes-et-equipe.md`, l. 65 et 67).
3. Pour qui ne le lit pas, l'échange n'apparaît ni dans les listes, ni dans les nombres, ni dans l'« À faire » ; son adresse répond « Page introuvable. ».
4. Une pièce jointe à un échange « Paie » suit la même règle, y compris dans « Documents » de « Mon cabinet ».
5. Règles : `cabinets.md` (après la l. 31), `isolation-et-lectures.md` (l. 38, complétée).

**Sources**

- Ordonnance n° 45-2138 (version en vigueur au 10/01/2022), art. 21, lue le 13/12/2026.
- Décret n° 2012-432, édition du Conseil national de l'Ordre de janvier 2024, art. 147 et 148, lus le 13/12/2026.
- Règlement (UE) 2016/679, site de la CNIL, lu en résumé le 13/12/2026 : art. 5, § 1, c et f ; art. 32, § 1, b.

**Questions au professionnel**

- Le chef de mission d'un dossier doit-il lire les échanges sur la paie, même sans le rôle de gestionnaire de paie ?

**État.** Décision prise le 13/12/2026 (étude de complétude de la partie 15). Règles à compléter (`cabinets.md`, `isolation-et-lectures.md`). Base à compléter (M15.34). Réponse d'un professionnel : en attente.
```

### Texte de D3

```markdown
## D3 · Les fichiers joints aux échanges : taille, nombre, plusieurs pages

**Question.** Les règles des fichiers reçus disent le type, l'antivirus et la conservation, pas la taille ni le nombre. Combien de fichiers, de quel poids, dans une réponse, un dépôt ou un message ? Comment une facture de plusieurs pages, prise en photo, devient-elle une seule pièce ?

**Décision de Claude : 10 Mo au plus par fichier, dix fichiers au plus par envoi (message, réponse, dépôt), des types de « Fichiers reçus » ; les photos d'un même envoi marquées « Une seule pièce » se rangent, dans leur ordre, dans un seul PDF, sans traitement, chaque photo gardée telle qu'elle est reçue ; une photo de facture papier suit la règle des fichiers reçus.**

**Pourquoi**

- Aucune règle ne fixe de taille ; l'image acceptée V7 de l'étude de la partie 2 dit déjà « Formats acceptés : PDF, JPG, PNG, 10 Mo au plus » pour les pièces de la vérification : la même limite évite deux messages pour une même chose.
- Une photo de téléphone pèse quelques mégaoctets, un PDF de facture moins d'un ; dix fichiers couvrent une facture de plusieurs pages et ses annexes, et bornent le travail de l'antivirus, qui passe au dépôt et au téléchargement (`emails-audit-fichiers.md`, l. 80).
- Le fichier reçu se garde tel quel, octet pour octet (`emails-audit-fichiers.md`, l. 76) : le PDF fait de plusieurs photos est une copie de travail à côté des photos reçues, jamais à leur place.
- La photo d'une facture papier rangée dans un PDF, son empreinte et son horodatage, et le rappel des conditions de la copie (`emails-audit-fichiers.md`, l. 79) répondent à la numérisation des factures papier (BOI-CF-COM-10-10-30, § 110 à 130, lu en résumé).

**Ce que PILIQI fait**

1. Le navigateur refuse, avant l'envoi et sans appeler le serveur, un fichier de plus de 10 Mo (« Ce fichier pèse 14,2 Mo : 10 Mo au plus. Prenez une photo par page ou réduisez le PDF. ») et un onzième fichier (« Dix fichiers au plus par envoi. ») ; le serveur vérifie de nouveau et refuse de même, chaque refus au journal d'audit.
2. Les autres refus disent leur raison : type (« Ce fichier n'est pas un PDF, un JPEG, un PNG ou une photo d'iPhone. »), PDF dangereux (texte de `emails-audit-fichiers.md`, l. 75), antivirus (« L'antivirus a trouvé un problème dans ce fichier : il n'a pas été envoyé. »), antivirus injoignable (« Le contrôle des fichiers est indisponible : réessayez dans quelques minutes. »).
3. « Une seule pièce » (case, cochée d'office quand l'envoi ne contient que des photos) range les photos dans un PDF, dans l'ordre choisi, sans traitement de l'image.
4. Dans une réponse ou un dépôt, la case « C'est une facture papier » montre le rappel de `emails-audit-fichiers.md`, l. 79, avant l'envoi.
5. Règle : `emails-audit-fichiers.md` (« Fichiers reçus », une ligne).

**Sources**

- Étude de complétude de la partie 2, V7 (image acceptée par l'éditeur), relue le 13/12/2026.
- BOI-CF-COM-10-10-30, § 110 à 130 (version du 03/09/2025), lu en résumé le 13/12/2026.

**Questions au professionnel**

- Aucune : ce sont des limites techniques ; la valeur de la copie relève de la règle existante.

**État.** Décision prise le 13/12/2026 (étude de complétude de la partie 15). Règle à compléter (`emails-audit-fichiers.md`). Écrans : N15.3, E15.2, E15.4.
```

### Complément de cahier/4 · EQ15 (à ajouter à l'entrée existante)

- **Ce sur quoi repose la décision, à compléter par :** « Décret n° 2012-432, art. 147 et 148, lus le 13/12/2026 dans l'édition du code de déontologie du Conseil national de l'Ordre (janvier 2024) : art. 147, « Sans préjudice de l'obligation au secret professionnel, les personnes mentionnées à l'article 141 sont soumises à un devoir de discrétion dans l'utilisation de toutes les informations dont elles ont connaissance dans le cadre de leur activité » ; art. 148, elles s'assurent que leurs collaborateurs « respectent les règles énoncées aux articles 142, 144, 146 et 147 ». »
- **Ce que PILIQI fait, nouveau point :** « 5. Les échanges avec le client (fils, demandes, questions du dossier) suivent les dossiers et les rôles ; un échange marqué « Paie » ne se lit que par le gestionnaire de paie et le signataire (D2 de l'étude de la partie 15). »
- **État, à compléter par :** « Complétée le 13/12/2026 (étude de complétude de la partie 15). »

### Complément de cahier/4 · R182 (à ajouter à l'entrée existante)

- **Ce sur quoi repose la décision, à remplacer la ligne « non lus mot pour mot » par :** « Décret n° 2012-432, art. 163 et 168, lus mot pour mot le 13/12/2026 dans l'édition du code de déontologie du Conseil national de l'Ordre (janvier 2024) : art. 163, la personne appelée à remplacer un confrère « ne peu[t] accepter [sa] mission qu'après en avoir informé ce dernier », et « Le prédécesseur favorise, avec l'accord du client ou adhérent, la transmission du dossier » ; art. 168, elle informe le président du conseil régional « de tout litige contractuel qui les conduit à envisager de procéder à la rétention des travaux effectués faute de paiement des honoraires ». Une rédaction postérieure à janvier 2024 n'est pas vérifiée. »
- **Ce que PILIQI fait, nouveau point :** « Le nouveau cabinet ne lit aucun échange du précédent ; la transmission se fait par les dépôts du client (D1 de l'étude de la partie 15). »
- **État, à compléter par :** « Complétée le 13/12/2026 (étude de complétude de la partie 15). »

### Complément de cahier/4 · S11 (à ajouter à l'entrée existante)

- **Ce sur quoi repose la décision, à compléter par :** « LPF, L. 102 B, I, lu le 13/12/2026 dans l'édition de codes.droit.org du 27/11/2026 : « six ans à compter de la date de la dernière opération mentionnée sur les livres ou registres ou de la date à laquelle les documents ou pièces ont été établis ». La rédaction à dix ans de la loi n° 2026-534 n'y figure pas encore ; si elle n'entre en vigueur que le 01/01/2027, c'est attendu ; à vérifier sur le Journal officiel. Les durées de PILIQI n'en dépendent pas : L. 123-22 du code de commerce (lu le même jour, édition du 01/12/2026) donne dix ans. »
- **État, à compléter par :** « Complétée le 13/12/2026 (étude de complétude de la partie 15). »

### Lignes du tableau récapitulatif

```markdown
| D1 | Échanges entre le comptable et la société : durée, et ce que chacun garde | Dix ans à compter de l'écriture, sans purge ; le cabinet garde sa production, la société ses dépôts et les questions sur ses pièces ; membre retiré sans lecture, nom gardé ; nouveau cabinet sans lecture du précédent | `equipe-du-cabinet.md`, `cabinets.md`, `isolation-cabinets.md` | Décision prise le 13/12/2026 ; réponse en attente |
| D2 | Échanges qui touchent la paie | Marque « Paie », jamais retirée ; lecture et écriture par les seuls comptes qui lisent la paie, des deux côtés | `cabinets.md`, `isolation-et-lectures.md` | Décision prise le 13/12/2026 ; réponse en attente |
| D3 | Fichiers joints aux échanges | 10 Mo par fichier, dix par envoi ; photos rangées en un PDF sans traitement, chacune gardée telle quelle ; rappel de la facture papier | `emails-audit-fichiers.md` | Décision prise le 13/12/2026 |
```

## 5. Questions pour l'éditeur

Six questions. L'option a, recommandée, s'applique sans réponse. Aucune ne remplace une décision de l'éditeur déjà écrite : Q15.1 a change une décision de Claude (`cabinets.md`, l. 16) pour suivre une décision de l'éditeur (l. 15) ; Q15.2 a et Q15.4 a suivent les règles telles qu'elles sont ; les options qui demanderaient de changer une règle le disent.

### Q15.1 · L'expert-comptable déclaré échange-t-il avec la société comme le cabinet lié ?

**Écrans changés.** N15.1 « Échanges » de l'expert-comptable déclaré et N15.4 « Vos échanges avec votre expert-comptable » (nouveaux) ; N14.3 de l'étude de la partie 14 (son accueil), qui reçoit les nombres des échanges.

**Le contexte.**

- L'éditeur a décidé le 12/12/2026 que le cabinet lié et l'expert-comptable déclaré ont les mêmes droits sur la société, seule la place changeant (`cabinets.md`, l. 15).
- Le 13/12/2026, une décision de Claude a écrit que « sa messagerie » n'existe qu'avec un cabinet lié, « faute d'espace du cabinet de l'expert-comptable déclaré dans PILIQI » (l. 16). Les demandes de documents et les questions du dossier sont des tables du cabinet, que la base refuse dans une société qui n'est pas un cabinet (`isolation-et-lectures.md`, l. 31) : l'expert-comptable déclaré n'en a donc pas non plus.
- Il garde la question sur une pièce (`cabinets.md`, l. 27 et 28) et la charge renvoyée avec un mot (`charges-et-tva.md`, l. 41 à 43). Il tient pourtant la comptabilité de la société (`cabinets.md`, l. 87) : il a besoin de demander la facture d'une opération bancaire ou de poser une question sur une écriture comme le cabinet lié.
- Ses comptes appartiennent à la société (`isolation-et-lectures.md`, l. 39) : ce qu'il écrit est une donnée de la société, sans lecture hors d'elle.

**Les options.**

- **a. Recommandée : les mêmes échanges que le cabinet lié (fils de messages, demandes de documents, questions du dossier, dépôt à l'endroit d'une demande), gardés dans des tables de la déclaration, de la société ; il les fait depuis une page « Échanges » de l'espace de la société (N15.1) ; la société lui répond sur des pages faites comme 089, 090 et 091 (N15.4) ; au rattachement, ils se copient dans le dossier du cabinet avec la comptabilité, et la société garde les siens.**
  - Conséquences :
    - la parité de la l. 15 est tenue pour chaque échange (section 2.1) ; la l. 16 perd « sa messagerie » ; la l. 31 de `isolation-et-lectures.md` ne change pas (les tables du cabinet restent refusées hors d'un cabinet) ; sa l. 30 s'allonge des tables de la déclaration ;
    - quatre tables de plus (M15.39), chacune dans `app:verifier-isolation` ; les mêmes composants d'écran des deux côtés ; les mêmes tests, joués deux fois (lien, déclaration) ;
    - ses comptes appartenant à la société (`isolation-et-lectures.md`, l. 39), avis et relances sont des avis de PILIQI à d'autres comptes de la même société, dans ses plafonds (`emails-audit-fichiers.md`, l. 14), jamais un e-mail signé de lui.
- **b. Garder la l. 16 : l'expert-comptable déclaré n'a que la question sur une pièce et la charge renvoyée ; pour tout le reste, il écrit à la société hors de PILIQI.**
  - Conséquences : rien à construire ; la parité de la l. 15 reste rompue pour trois échanges sur six ; au rattachement, le cabinet ne reçoit aucune trace de ce qui a été demandé et répondu.
- **c. Les demandes de documents et les questions du dossier, sans messages libres.**
  - Conséquences : l'essentiel de la collecte des pièces ; deux tables au lieu de quatre ; la parité reste rompue pour les messages, et le réglage fiscal (`cabinets.md`, l. 76) n'a toujours pas de fil où s'écrire.

### Q15.2 · Que devient « À traiter » (216) ?

**Écran changé.** 216 « À traiter » (`cabQueue`) ; R13.1 de l'étude de la partie 13, « Accueil » du cabinet.

**Le contexte.**

- 216 rassemble, pour tous les dossiers, ce qui reste à faire (« Réponse reçue », « Crédit de TVA de départ à vérifier », échéances), rangé en « Urgent », « Cette semaine », « À planifier », avec un filtre par dossier.
- « Le tableau de bord est le seul endroit où se rassemble ce qui reste à faire » (`tableau-de-bord.md`, l. 30) ; l'accueil du cabinet a son « À faire » (`cabinets.md`, l. 53 ; R13.1, selon Q13.2 a de l'étude de la partie 13).
- 216 est « (d) à moderniser » ; il garde toutes ses fonctionnalités, que l'accueil peut porter : les filtres d'urgence de l'« À faire » sont déjà décidés (`tableau-de-bord.md`, l. 22).

**Les options.**

- **a. Recommandée : 216 se fond dans l'« À faire » de l'accueil du cabinet ; ses entrées deviennent des lignes de l'« À faire » (« 3 réponses reçues · SAS Atelier Morel », « 2 demandes en retard · Lebrun Mobile »), chacune menant à l'onglet « Échanges » du dossier filtré ; ses puces par dossier deviennent un filtre de l'« À faire », à côté de « Tout », « Urgent », « En attente » et « Pour information », sans appel au serveur ; l'entrée de menu « À traiter » disparaît.**
  - Conséquences : une seule page où l'équipe voit ce qui reste ; la règle tenue ; un écran de moins à dessiner et à tester ; les nombres se lisent sur les index de la section 3.
- **b. 216 devient la « liste filtrée » où mène l'entrée « N échanges à traiter » de l'accueil, sans entrée de menu.**
  - Conséquences : la règle tenue (`tableau-de-bord.md`, l. 19, permet la liste filtrée) ; deux écrans à dessiner ; l'équipe garde la vue « Urgent / Cette semaine / À planifier ».
- **c. Garder 216 avec son entrée de menu.**
  - Conséquences : contredit la l. 30 de `tableau-de-bord.md` : l'éditeur la change s'il la choisit ; deux endroits qui rassemblent la même chose.

### Q15.3 · Comment la société est-elle prévenue et relancée ?

**Écrans changés.** R15.1 (bouton « Relancer »), E15.2, N15.5 ; la cloche (`ecrans.md`, l. 43 à 49).

**Le contexte.**

- La règle dit « prévenu et relancé » (`cabinets.md`, l. 27), et borne les e-mails du cabinet à « une relance par jour et par question » (`emails-audit-fichiers.md`, l. 29), sans dire si la relance part seule.
- Pour un devis, l'éditeur a décidé qu'« aucun rappel de devis ne part de lui-même » : « Rappeler au client », à la main, une fois par jour au plus (`emails-audit-fichiers.md`, l. 25).
- Un e-mail sort de PILIQI : le secret (ordonnance n° 45-2138, art. 21) et la sécurité demandent qu'il ne porte ni le texte de l'échange ni la pièce.

**Les options.**

- **a. Recommandée : chaque nouvel échange prévient par la cloche chaque compte qui peut y répondre, et par un e-mail sans contenu (« Votre comptable vous a posé une question. Connectez-vous à PILIQI pour y répondre. ») ; la relance se fait à la main, « Relancer », une fois par jour au plus et par échange, et renvoie le même avis ; aucune relance ne part d'elle-même ; après la date attendue, l'échange passe « En retard » dans l'« À faire » de la société et dans l'accueil du cabinet.**
  - Conséquences : même logique que le devis ; le comptable décide de l'insistance ; aucun texte ni pièce dans un e-mail ; les plafonds de `emails-audit-fichiers.md` (l. 14 et 29) bornent le reste ; pour l'expert-comptable déclaré, dont les comptes appartiennent à la société (`isolation-et-lectures.md`, l. 39), l'e-mail est un avis de PILIQI aux autres comptes de la société, dans ses plafonds (l. 14).
- **b. Une relance automatique : un e-mail le lendemain de la date attendue, puis tous les sept jours, trois au plus.**
  - Conséquences : moins de travail pour le cabinet ; des e-mails que personne n'a décidés, à l'opposé du choix fait pour les devis ; une tâche planifiée de plus, filtrée par lien.
- **c. La cloche seule, sans e-mail.**
  - Conséquences : rien ne sort de PILIQI ; le client qui ne se connecte pas ne sait rien ; « prévenu » se réduit à la cloche et à l'« À faire ».

### Q15.4 · Que garde la société de ses échanges à la fin du lien ?

**Écrans changés.** E15.4 (« Documents » de « Mon cabinet ») ; après la fin, la liste des documents de la société où le livrable remis se range (partie 13).

**Le contexte.**

- Les messages, les demandes et les questions du dossier sont des données du cabinet (`isolation-et-lectures.md`, l. 31) ; la société ne les lit que tant que le lien est actif (`isolation-cabinets.md`, l. 41) ; elle garde ses dépôts et les questions sur ses pièces (l. 30).
- Un livrable remis se copie dans la société au moment de la remise et lui reste à la fin du lien (`cabinets.md`, l. 30) : c'est le seul précédent d'une donnée du cabinet que la société garde.
- À la fin du lien, la société perd ses propres messages, et la trace de ce qu'on lui a demandé et de ce qu'elle a répondu.

**Les options.**

- **a. Recommandée : à la fin du lien, une tâche de PILIQI, dans la transaction de la fin, remet à la société une copie figée de ses échanges (un PDF « Échanges avec [dénomination du cabinet] du JJ/MM/AAAA au JJ/MM/AAAA » : fils et messages, demandes et questions du dossier avec leurs réponses et leurs dates, liste des pièces déposées, et les pièces que le cabinet lui avait jointes), rangée comme un livrable remis ; les échanges « Paie » dans une copie à part, lue par les seuls comptes qui lisent la paie (D2).**
  - Conséquences : la société garde la trace de sa relation, sans lire la production du cabinet ; une ligne d'isolation (la copie écrite dans la société, comme le livrable remis) ; la copie se garde dix ans (D1) ; la confirmation de la fin le dit (`cabinets.md`, l. 78).
- **b. Rien de plus : la société garde ses dépôts et les questions sur ses pièces ; les messages et les demandes restent au cabinet.**
  - Conséquences : rien à construire ; la société perd ses propres mots ; elle peut, avant la fin, demander au cabinet une copie hors de PILIQI.
- **c. La société continue de lire ses fils en lecture seule après la fin du lien.**
  - Conséquences : contredit `isolation-cabinets.md`, l. 41 (« tant que le lien est actif ») et demande une lecture de plus dans les données d'un cabinet quitté ; l'éditeur la change s'il la choisit.

### Q15.5 · Un dépôt se retire-t-il ?

**Écrans changés.** E15.4 (« Vos dépôts »), N15.4.

**Le contexte.**

- RG-LI-05 du cahier 1 interdit de supprimer un document comptabilisé, la demande devenant une question ; le déclencheur `pieces_deposees_gardee_une_fois_comptabilisee` du cahier 2 laisse donc supprimer un dépôt pas encore utilisé.
- « Le fichier reçu se garde tel quel, octet pour octet, […] pendant 10 ans » et « ne change jamais » (`emails-audit-fichiers.md`, l. 76).
- Une charge déposée se supprime avant sa validation par qui l'a déposée ou qui la valide (`charges-et-tva.md`, l. 43).

**Les options.**

- **a. Recommandée : « Retirer » tant que le comptable n'a rien fait du dépôt ; il quitte les listes et les nombres du comptable, reste dans « Vos dépôts » de la société comme « Retiré par [nom] le JJ/MM/AAAA », et son fichier se garde dix ans, comme tout fichier reçu ; une fois utilisé, « Retirer » disparaît et la société écrit au comptable.**
  - Conséquences : l'erreur de dépôt se corrige sans rien effacer ; la règle des fichiers reçus tenue ; le déclencheur du cahier 2 change (le retrait est un état, jamais un effacement) (C15.6).
- **b. Aucun retrait : un dépôt fait par erreur se signale par un message.**
  - Conséquences : rien à construire ; le comptable voit la pièce fausse et la traite peut-être.
- **c. Un effacement réel avant usage.**
  - Conséquences : contredit `emails-audit-fichiers.md`, l. 76 : l'éditeur la change s'il la choisit.

### Q15.6 · Qui écrit dans les échanges, du côté du cabinet ?

**Écrans changés.** R15.1, R15.3.

**Le contexte.**

- Le collaborateur « pose les questions », l'assistant « demande des pièces au client et lui pose des questions », la consultation lit (`equipe-du-cabinet.md`, l. 33 à 38) ; le propriétaire du cabinet lit tous les dossiers en lecture (l. 40). Rien ne dit qui écrit un message, relance, annule ou clôt.

**Les options.**

- **a. Recommandée : tout membre de l'équipe du dossier écrit des messages, crée, relance et clôt les demandes et les questions, sauf la consultation, qui lit ; les échanges « Paie » ne s'écrivent que par le gestionnaire de paie et le signataire (D2) ; le propriétaire du cabinet lit sans écrire dans un dossier où il n'a pas de rôle ; une demande s'annule par son auteur, le chef de mission ou le signataire.**
  - Conséquences : chacun échange dans son métier ; la consultation reste en lecture, comme partout ; le propriétaire ne parle pas au client d'un dossier qu'il ne suit pas.
- **b. Seuls le signataire, le chef de mission et le collaborateur écrivent des messages ; l'assistant crée des demandes et des questions (l. 36) sans écrire de message.**
  - Conséquences : moins de voix devant le client ; l'assistant qui collecte les pièces ne peut pas répondre à « Laquelle ? ».
- **c. Tous les membres de l'équipe, consultation comprise.**
  - Conséquences : contredit la lecture seule de la consultation (`equipe-du-cabinet.md`) : l'éditeur la change s'il la choisit.

## 6. Écrans à redessiner, écrans de la société à compléter, écrans nouveaux et défauts

Les écrans de l'espace du cabinet se modernisent (décision de l'éditeur du 10/12/2026, confirmée le 13/12/2026). Chacun garde toutes ses fonctionnalités, reçoit ce qui lui manque et prend le style des écrans nouveaux que les entrées R13.1 à R13.6 de l'étude de la partie 13 décrivent (`fiPage`, sections `fiSec`, boutons `fiBtn`, fenêtres `fiModal` et `fiConfirm`, tableaux `pg-t` en cartes sur un téléphone, puces d'état, aucun bandeau « Écran proposé »). Les écrans de l'espace de la société et de l'établissement se gardent tels quels : ils ne reçoivent que ce qu'une règle exige, à leur aspect (`ecrans.md`, l. 17) ; « Ce que je vais faire » n'y retire ni n'y change rien. Les écrans nouveaux de l'espace de la société prennent l'aspect de 089 et 090 (espace de la société, vert) ; ceux du panneau de l'établissement, celui de 018.

Accès commun :

- Le cabinet lié : les membres de l'équipe du dossier selon leurs rôles (Q15.6 a), le propriétaire du cabinet en lecture ; un dossier hors de l'équipe d'un membre répond « Page introuvable. » (`ecrans.md`) ; un cabinet qui n'est plus vérifié et actif ne lit plus rien de ses clients (`isolation-cabinets.md`, l. 18).
- L'expert-comptable déclaré : chaque personne déclarée, compte de la société au rôle d'expert-comptable, sur ses seules pages (`cabinets.md`, l. 87), sous les huit cases, les établissements et les partages de la déclaration.
- La société : son propriétaire répond et écrit ; l'administrateur de tous les établissements lit « Mon cabinet », fils compris (`comptes-et-equipe.md`, l. 65) ; tout compte qui voit une pièce répond à la question qui la vise (l. 66) ; les échanges « Paie » pour les seuls comptes qui lisent la paie (D2).
- Aucun écran ne désigne une ligne par son `id`, seulement par son uuid ; chaque geste qui écrit porte son jeton (M15.40) ; le seul mot employé est « établissement ».

### Écrans de l'espace du cabinet, redessinés (3 entrées pour 9 écrans)

**R15.1 · « Échanges » du dossier (122, 134, 141, 155, 169, 183, 196)**

- **Route et partie.** `{"v":"dos","d":"0427","t":"echanges"}` (122 ; 0512 pour 134, 0388 pour 141, et de même pour les autres) ; comptes claire, paul, ines, sarah, marc ; partie 15 ; point discuté D22 ; images 122 et 141 vues, 134, 155, 169, 183 et 196 jugées sur elles ; code `tEch`, `reqCab`, `A.reqclose`, `F.newreq`, `F.msg` (app-cab2.js, l. 418 à 443), `thread`, `REQ_TY`, `REQ_ST` (app-cab.js).
- **Images « Tel qu'il est ».** `modeles/ecrans/cabinet/122-atelier-morel-echanges.webp`, `modeles/ecrans/cabinet/134-hotel-des-tilleuls-echanges.webp`, `modeles/ecrans/cabinet/141-dr-a-k-echanges.webp`, `modeles/ecrans/cabinet/155-lebrun-mobile-echanges.webp`, `modeles/ecrans/cabinet/169-mobile-express-echanges.webp`, `modeles/ecrans/cabinet/183-troc-multimedia-echanges.webp`, `modeles/ecrans/cabinet/196-maison-ferrand-echanges.webp`.
- **Tel qu'il est.**
  - Bandeau « Écran proposé » ; en-tête du dossier et ses onglets.
  - Colonne « Demandes au client » : une carte par demande, avec son type en puce (« Signature », « Question », « Banque », « TVA », « Partage », « Relance », « Relevé », « Charge »), son état (« En attente du client », « Réponse reçue », « Fait », « Clos », « Annulé »), son auteur, sa date attendue, la réponse et ses pièces jointes, et selon le type « Comptabiliser la pièce jointe », « Catégoriser l'opération », « Rapprocher la banque », « Voir les pièces », « Revoir la pièce », « Clore » (122 : « Lettre de mission 2028 à signer », « Avenant au crédit-bail du fourgon »).
  - Carte « Nouvelle demande au client », pour qui produit : « Objet », « Message », « Réponse attendue avant le » (« 12/10/2027 » à l'image), « Envoyer ».
  - Colonne « Messages avec [dirigeant] » : une seule conversation, bulles, « Écrire un message… », « Envoyer ».
  - Dossier non relié (141) : « Échanges indisponibles » et le bloc « Inviter le Dr A. K. à relier son espace ».
- **Ce qu'il garde.** Les demandes et leurs types, leurs états, leur auteur et leur date, la réponse avec ses pièces jointes et chacun des gestes qui suivent la réponse ; la nouvelle demande et sa date attendue ; les messages avec le client ; le cas du dossier non relié et son invitation.
- **Ce qui lui manque.**
  - Un rang de nombres en haut : « En attente du client », « En retard », « Réponse reçue », « Non lus », lus sur les index de la section 3 (M15.7).
  - Les fils : liste des fils du dossier (sujet, dernier message, non lu, « Paie »), « Nouveau fil » avec un sujet obligatoire, un fil ouvert par chaque demande et chaque question, la clôture et la réouverture, la pièce jointe du cabinet (M15.10, M15.11, D2).
  - La demande : la fenêtre N15.2 (cible, plusieurs pièces, texte, date) à la place de la carte (M15.8) ; « Relancer » avec son plafond et ses dates (M15.23, Q15.3 a) ; « Redemander » avec un mot ; « Annuler » ; l'état « Sans document » ; la différence « Reçue » / « Traitée » (M15.9, F15.12).
  - Les questions sur les pièces des établissements posées depuis « Ventes et achats » (R14.1), en lecture ici, avec leur réponse et un lien vers la pièce (M15.13).
  - Les états : lien terminé, cabinet non vérifié, membre retiré, échange en retard, fil vide (M15.18, M15.19, M15.21, M15.22, M15.26).
- **Ce qui y est faux.** F15.1, F15.3, F15.9, F15.12, F15.13.
- **Ce que je vais faire.**
  1. Retirer le bandeau « Écran proposé ».
  2. Ajouter en haut le rang de nombres (« En attente du client », « En retard », « Réponse reçue », « Non lus »), chacun filtrant la page sans appel au serveur.
  3. Remplacer la colonne « Messages avec [dirigeant] » par la liste des fils et le fil ouvert (sujet, messages, pièces jointes des deux côtés, « Écrire », « Joindre », « Clore le fil »), et ajouter « Nouveau fil » avec sujet et case « Concerne la paie ».
  4. Remplacer la carte « Nouvelle demande au client » par le bouton « Nouvelle demande », qui ouvre N15.2.
  5. Ajouter sur chaque demande « Relancer » (grisé avec « Déjà relancé aujourd'hui » après une relance du jour), « Redemander », « Annuler », le nombre de relances, l'état « Sans document », et séparer « Reçue » de « Traitée ».
  6. Ajouter la section « Questions sur les pièces » (lecture, lien vers la pièce dans R14.1).
  7. Dessiner les états : lien terminé (bandeau et lecture seule), cabinet non vérifié, membre retiré (« ne fait plus partie de l'équipe du dossier »), en retard, fil vide, dossier non relié (gardé tel qu'il est, au nouveau style).
- **Nouveau style.** `fiPage` en deux colonnes sur un grand écran (« Demandes et questions » à gauche, « Fils » à droite), une seule colonne à onglets sur un téléphone ; chaque demande en carte avec puce de type et puce d'état ; le fil en liste de messages, la zone d'écriture fixée en bas ; la date au format JJ/MM/AAAA.
- **Qui le voit.** L'équipe du dossier selon Q15.6 a ; le propriétaire du cabinet, en lecture ; les échanges « Paie » pour le gestionnaire de paie et le signataire (D2) ; jamais un dossier hors de l'équipe du membre.

**R15.2 · 216 « À traiter » (fondu dans l'« À faire » de l'accueil du cabinet, R13.1, selon Q15.2 a)**

- **Route et partie.** `{"v":"queue"}` ; comptes claire, paul, ines ; partie 15 ; image 216 vue ; code `cabQueue` (app-cab.js, l. 115), `tasks` (app-fin.js, l. 329, et sa surcharge dans app-cabcli.js, l. 78), `tasksBase` (app-core.js, l. 481).
- **Image « Tel qu'il est ».** `modeles/ecrans/cabinet/216-a-traiter.webp`.
- **Tel qu'il est.**
  - Bandeau « Écran proposé » ; titre « À traiter », sous-titre « Calculé en direct à partir de l'état des dossiers : une action faite disparaît de la liste. ».
  - Puces par dossier avec leur nombre (« Tous 30 », puis un nombre par client).
  - Trois groupes : « Urgent » (4, dont « Réponse reçue : Z de caisse du 22 au 30 novembre » et « Crédit de TVA de départ à vérifier (600,00 € saisis par J. Masson) »), « Cette semaine » (15), « À planifier » (11) ; « Ouvrir » sur chaque ligne ; « Rien à traiter. Tout est à jour. » quand tout est fait.
- **Ce qu'il garde.** Le calcul à l'affichage, le filtre par dossier, le rangement par urgence, « Ouvrir » vers le dossier, le texte de la liste vide.
- **Ce qui lui manque.** Les échanges en retard et les dépôts nouveaux (seule « Réponse reçue » y entre, `tasksBase`) ; les messages non lus ; les bornes du rôle (l'assistant ne voit pas les charges à valider ; les échanges « Paie » pour les seuls rôles de paie) ; les dossiers de l'équipe du membre seulement (F15.4).
- **Ce qui y est faux.** F15.1, F15.4 ; F13.5 de l'étude de la partie 13 (montant et auteur du crédit de TVA), repris.
- **Ce que je vais faire (Q15.2 a).**
  1. Ne plus dessiner 216 ni son entrée de menu.
  2. Porter ses lignes dans l'« À faire » de R13.1 : « N réponses reçues », « N demandes en retard », « N dépôts nouveaux », « N fils non lus », par dossier, chacune menant à R15.1 filtré.
  3. Ajouter à l'« À faire » de R13.1 le filtre par dossier de 216 (puces avec leur nombre), à côté de « Tout », « Urgent », « En attente » et « Pour information », sans appel au serveur ; garder « Rien à traiter. Tout est à jour. » pour la liste vide.
  4. Avec Q15.2 b, dessiner 216 au nouveau style comme liste filtrée, sans entrée de menu.
- **Nouveau style.** Celui de l'« À faire » de R13.1 : lignes à puce d'urgence, catégorie, phrase et nombre, bouton du geste ou « Voir ».
- **Qui le voit.** Chaque membre, pour les dossiers de son équipe et ce que ses rôles lisent ; le propriétaire du cabinet, tous les dossiers, sans les échanges « Paie ».

**R15.3 · 218 « Messagerie »**

- **Route et partie.** `{"v":"msgs"}` ; comptes claire, paul, ines, sarah, marc ; partie 15 ; image 218 vue ; code `cabMsgs` (app-cab.js, l. 141), `thread`, `F.msg`.
- **Image « Tel qu'il est ».** `modeles/ecrans/cabinet/218-messagerie.webp`.
- **Tel qu'il est.**
  - Bandeau « Écran proposé » ; sous-titre « Les messages sont rattachés au dossier : toute l'équipe du cabinet les voit, le client les retrouve dans « Mon cabinet ». ».
  - À gauche, une conversation par dossier (sept), avec le dernier message, « Aucun message » (Lebrun), « Espace non relié » (Dr A. K.).
  - À droite, la conversation choisie, « Écrire un message… », « Envoyer » ; pour un dossier non relié, « Messagerie indisponible ».
- **Ce qu'il garde.** La liste des dossiers avec leur dernier message, la conversation à droite, l'écriture, le rattachement au dossier et le rappel que le client lit les messages dans « Mon cabinet ».
- **Ce qui lui manque.** Les fils par sujet (M15.11) ; « Non lus » et la recherche dans les sujets (M15.17) ; les pièces jointes (M15.10) ; la marque « Paie » (D2) ; les états du lien terminé et du cabinet non vérifié (M15.18, M15.19) ; la liste vide (M15.26).
- **Ce qui y est faux.** F15.1, F15.2, F15.3, F15.4, F15.10.
- **Ce que je vais faire.**
  1. Retirer le bandeau « Écran proposé ».
  2. Remplacer le sous-titre par « Les messages sont rattachés au dossier : l'équipe du dossier les voit, le client les retrouve dans « Mon cabinet ». ».
  3. Remplacer la liste par dossier par la liste des fils (dossier, sujet, dernier message, non lu, « Paie »), avec les filtres « Tous », « Non lus », « Mes dossiers » et un dossier, et la recherche dans les sujets.
  4. À droite, le fil choisi au style de R15.1 (pièces jointes, « Clore le fil ») ; « Nouveau fil » qui demande le dossier puis le sujet.
  5. Ne lister que les dossiers liés (le dossier non relié a son invitation dans R15.1) ; dessiner la liste vide et les états du lien.
- **Nouveau style.** Deux volets sur un grand écran, un seul sur un téléphone (la liste, puis le fil, avec « Retour ») ; puces « Non lu » et « Paie » ; la zone d'écriture fixée en bas.
- **Qui le voit.** Chaque membre, pour les fils des dossiers de son équipe ; le propriétaire du cabinet, en lecture, sans les fils « Paie » ; la consultation, en lecture (Q15.6 a).

### Écrans de l'espace de la société et de l'établissement, gardés et complétés (7 entrées)

**E15.1 · 088 « Vue d'ensemble » de « Mon cabinet »**

- **Route et partie.** `{"v":"mc","t":"over"}` ; comptes jmorel, srenaud, drak, nlebrun, shaddad, lfontaine, jmasson, cferrand ; partie 15 ; image vue ; code `mcHead`, `mcOver` (app-soc.js).
- **Image « Tel qu'il est ».** `modeles/ecrans/societe/088-vue-d-ensemble.webp`.
- **Tel qu'il est.** En-tête « Mon cabinet · Cabinet Exemple » ; « Ce que le cabinet attend de vous » (quatre demandes au plus) et la puce « N en attente » ; « Où en est votre comptabilité » ; « Votre équipe au cabinet » et « Écrire un message » ; « Prochaines échéances » ; « Vos chiffres, tenus par le cabinet » ; « Fil d'activité du dossier ».
- **Ce qu'une règle exige d'y ajouter.**
  - Les questions sur les pièces que le propriétaire voit, comptées dans « N en attente » et listées avec les demandes (`cabinets.md`, l. 27) ;
  - pour l'administrateur de tous les établissements, qui lit : « Écrire un message » caché, remplacé par « Seul le propriétaire écrit au cabinet. » (`cabinets.md`, l. 69 ; F15.7) ;
  - le bandeau du cabinet qui n'est plus vérifié (M15.18).
- **Ce que je vais faire.** Ajouter les questions sur les pièces dans « Ce que le cabinet attend de vous » et dans son nombre ; pour l'administrateur, montrer la phrase à la place du bouton ; ajouter le bandeau du cabinet non vérifié. Rien d'autre ne change ; « Cabinet Exemple » est une donnée de la démonstration.

**E15.2 · 089 « À faire » de « Mon cabinet »**

- **Route et partie.** `{"v":"mc","t":"todo"}` ; comptes jmorel, srenaud, nlebrun, shaddad, lfontaine, jmasson, cferrand ; partie 15 ; image vue ; code `mcTodo`, `reqBodyBase`, `answerForm`, `F.answer` (app-soc.js).
- **Image « Tel qu'il est ».** `modeles/ecrans/societe/089-a-faire.webp`.
- **Tel qu'il est.** Une carte par demande, avec son type, son auteur, la puce « En retard · » ou « Avant le » ; selon le type, « Lire et signer » (signature), « Donner mon accord » et « Poser une question » (TVA), le partage, la relance, ou le formulaire de réponse (« Votre réponse », « Joindre un fichier », la case « Joindre l'exemple », « Envoyer la réponse ») ; « Déjà traité », les huit dernières.
- **Ce qu'une règle exige d'y ajouter.**
  - Les questions sur les pièces que le compte voit, chacune avec la pièce visée par son numéro et son établissement, et le même formulaire (`cabinets.md`, l. 27) ;
  - plusieurs fichiers, dix au plus, 10 Mo chacun, « Une seule pièce » et « C'est une facture papier » (D3) ; les messages de refus (M15.24, M15.25) ;
  - « Je n'ai pas ce document », avec un mot (M15.15) ; la relance reçue (« Relancé le JJ/MM/AAAA ») (Q15.3 a) ; l'état « Annulée » dans « Déjà traité » (M15.30) ;
  - pour l'administrateur, qui lit : formulaires et boutons cachés, remplacés par « Seul le propriétaire répond aux demandes du cabinet. » ; les questions sur les pièces qu'il voit gardent leur formulaire (`comptes-et-equipe.md`, l. 66) ;
  - les échanges « Paie » pour les seuls comptes qui lisent la paie (D2) ;
  - la liste vide : « Votre cabinet n'attend rien de vous pour le moment. » (M15.26).
- **Ce que je vais faire.** Ajouter ces cartes, ces champs, ces états et ces textes au formulaire et aux cartes tels qu'ils sont ; ne pas reproduire « Joindre l'exemple », élément de démonstration (F15.14) ; « Déjà traité » garde ses huit lignes et reçoit « Voir tout » (pagination de `ecrans.md`, l. 31). Rien n'est retiré.

**E15.3 · 090 « Messages » de « Mon cabinet »**

- **Route et partie.** `{"v":"mc","t":"msg"}` ; mêmes comptes que 089 ; partie 15 ; image vue ; code `mcMsg` (app-soc.js).
- **Image « Tel qu'il est ».** `modeles/ecrans/societe/090-messages.webp`.
- **Tel qu'il est.** « Vos échanges avec le cabinet : toute l'équipe affectée à votre dossier les voit. » ; une carte « Conversation avec le Cabinet Exemple » (messages et zone d'écriture) ; une carte « Votre équipe ».
- **Ce qu'une règle exige d'y ajouter.**
  - Au-dessus de la carte de conversation, la liste des fils (sujet, dernier message, non lu), « Nouveau fil » avec un sujet ; la carte de conversation devient celle du fil ouvert, avec ses pièces jointes (`cabinets.md`, l. 31) ;
  - les fils « Paie » pour les seuls comptes qui lisent la paie (D2) ;
  - pour l'administrateur : lecture, « Seul le propriétaire écrit au cabinet. » à la place de la zone d'écriture (`cabinets.md`, l. 69) ;
  - le fil vide, le cabinet non vérifié.
- **Ce que je vais faire.** Ajouter la liste des fils au-dessus de la carte, qui garde son aspect et montre le fil choisi ; ajouter les pièces jointes, la marque « Paie », la phrase de l'administrateur et les états. La phrase d'en-tête, qui ne dit pas que le propriétaire du cabinet lit aussi, est F15.11 : elle ne change qu'avec l'accord de l'éditeur.

**E15.4 · 091 « Documents » de « Mon cabinet »**

- **Route et partie.** `{"v":"mc","t":"docs"}` ; mêmes comptes que 089 ; partie 15 ; image vue ; code `mcDocs`, `uploadCard` (app-soc.js).
- **Image « Tel qu'il est ».** `modeles/ecrans/societe/091-documents.webp`.
- **Tel qu'il est.** Pour une société à l'IS, la carte « Une facture, un ticket de dépense ? » (« Ajouter une charge », « Ouvrir les charges ») ; sinon la carte de dépôt ; « Vos dépôts » (« Comptabilisé », « Non retenu », « Reçu par le cabinet ») ; « Documents du cabinet » et « Ouvrir ».
- **Ce qu'une règle exige d'y ajouter.**
  - Dix fichiers au plus, 10 Mo chacun, « Une seule pièce », « C'est une facture papier », messages de refus (D3) ;
  - « Retirer » sur un dépôt pas encore utilisé, et l'état « Retiré » (Q15.5 a) ;
  - à la fin du lien, la copie des échanges, dans les documents de la société (Q15.4 a) ;
  - les dépôts et les documents « Paie » pour les seuls comptes qui lisent la paie (D2) ;
  - pour l'administrateur : lecture, sans dépôt (`cabinets.md`, l. 69).
- **Ce que je vais faire.** Ajouter ces champs, ce bouton, cet état et ces textes aux cartes telles qu'elles sont. Rien n'est retiré.

**E15.5 · 098 « SAS Atelier Morel », la vue miroir**

- **Route et partie.** `{"v":"mir"}` et ses onglets ; mêmes comptes que 089 ; partie 15 (et 16, 17 pour chaque onglet) ; image vue ; code `viewCab`, `MIR_T`, `MIR_A`, `MIR_F`, `sanitize`, `mirView`, `askModal`, `F.ask` (app-fin2.js).
- **Image « Tel qu'il est ».** `modeles/ecrans/societe/098-sas-atelier-morel.webp`.
- **Tel qu'il est.** Bandeau « Lecture seule · … » ; « Poser une question sur cet écran » ; onglets du dossier (dont « Échanges ») ; la synthèse (graphique, avancement, équipe, contrôles, mission, activité).
- **Ce qu'une règle exige d'y ajouter.**
  - « Poser une question sur cet écran » ouvre un fil dont le sujet est le nom de l'écran, et non un message dans la conversation unique (`cabinets.md`, l. 31 ; F15.6) ;
  - l'onglet « Échanges » du miroir en lecture seule, comme tout le miroir (`cabinets.md`, l. 30), avec « Répondre dans « Messages » » qui mène à 090 (F15.7) ;
  - pour l'administrateur : ni « Poser une question sur cet écran », ni « Répondre » (`cabinets.md`, l. 69) ;
  - les échanges « Paie » pour les seuls comptes qui lisent la paie (D2).
- **Ce que je vais faire.** Garder le bouton et le bandeau ; faire ouvrir au bouton un fil (fenêtre « Sujet » prérempli, « Message ») ; rendre l'onglet « Échanges » du miroir en lecture seule avec le lien vers 090 ; cacher ces gestes à l'administrateur. Rien d'autre ne change.

**E15.6 · Les pièces de l'établissement et son « À faire » : la question de votre comptable**

- **Route et partie.** Panneau de l'établissement : tableau de bord (001, 028, 040), listes des factures (007, 033, 046), avoirs (008, 034, 047), paiements (009, 035, 048), clôtures de caisse (011, 050), factures d'achat (018, 057), avoirs fournisseur (019, 058), et la fiche de chaque pièce, ouverte par l'œil de la liste, sans image dans la galerie ; écrans d'autres parties, complétés pour la partie 15 ; images 001 et 018 vues.
- **Images « Tel qu'il est ».** `modeles/ecrans/etablissement/001-tableau-de-bord-etablissement-mtr.webp`, `modeles/ecrans/etablissement/018-factures-d-achat-etablissement-mtr.webp`, et pour les listes jumelles `007-factures-etablissement-mtr.webp`, `008-avoirs-etablissement-mtr.webp`, `009-paiements-etablissement-mtr.webp`, `011-clotures-de-caisse-etablissement-mtr.webp`, `019-avoirs-fournisseur-etablissement-mtr.webp` (même dossier).
- **Tel qu'il est.** 001 : « À faire » avec ses filtres « Tout », « Urgent », « En attente », « Pour information » et ses lignes (« 1 facture d'achat à valider », « 1 pièce du fournisseur manquante »), chacune avec « Voir ». 018 : compteurs (« Factures d'achat », « À valider », « Pièce manquante », « Ce mois-ci »), filtres « Statut », « Fournisseur », « Source », « Période », puces d'état (« Validée », « Pièce manquante », « Brouillon »), l'œil.
- **Ce qu'une règle exige d'y ajouter** (`cabinets.md`, l. 27 ; `comptes-et-equipe.md`, l. 66 ; `tableau-de-bord.md`, l. 16 à 22).
  - Dans l'« À faire » du tableau de bord, pour chaque compte qui voit des pièces en question : « Comptable · N questions de votre comptable sur vos pièces », « Urgent » après la date attendue, menant à la liste filtrée N15.5.
  - Dans chaque liste de pièces : la puce « Question du comptable » à côté de l'état, et la valeur « Question du comptable » du filtre « Statut ».
  - Sur la fiche de la pièce : le bloc N15.5 (la question, la réponse, ses pièces jointes).
  - L'auteur s'y dit « votre comptable », suivi du nom de la personne, jamais du nom du cabinet (C15.4), comme « N charges renvoyées par votre comptable » (`charges-et-tva.md`, l. 49).
- **Ce que je vais faire.** Ajouter la ligne de l'« À faire », la puce, la valeur du filtre et le bloc de la fiche ; rien n'est retiré ni changé.

**E15.7 · Le bloc « Mon cabinet » de 075 « Bonjour J. Morel »**

- **Route et partie.** `{"v":"acc"}` ; partie 11 ; image vue ; pour ce que la partie 15 lui impose.
- **Image « Tel qu'il est ».** `modeles/ecrans/societe/075-bonjour-j-morel.webp`.
- **Tel qu'il est.** Bloc « Mon cabinet » : « 2 demandes du cabinet vous attendent : », chaque demande avec sa puce (« Question », « Signature »), son auteur (« Inès B. · avant le 10/12 ») et « Répondre » ; « Ouvrir « Mon cabinet » ».
- **Ce qu'une règle exige d'y ajouter.** Les questions sur les pièces du propriétaire, comptées avec les demandes ; « En retard » après la date attendue ; pour l'administrateur, « Voir » à la place de « Répondre » (`tableau-de-bord.md`, l. 18) ; avec Q15.1 a et une société sans cabinet lié, le même bloc nommé « Mon expert-comptable », menant à N15.4.
- **Ce que je vais faire.** Ajouter ces lignes, cette puce et ce bouton au bloc tel qu'il est ; ce bloc reste l'entrée du tableau de bord, et 089 la liste filtrée où il mène (C15.2).

### Écrans nouveaux (5)

**N15.1 · « Échanges » de l'expert-comptable déclaré (espace de la société, selon Q15.1 a)**

- **Pour qui.** Chaque personne déclarée, compte de la société au rôle d'expert-comptable.
- **Où.** Une page de son menu, à côté de « Ventes et achats » (N14.1) et de son accueil (N14.3 de l'étude de la partie 14), qui reçoit les nombres de la page.
- **Ce qu'elle montre.** La même chose que R15.1, au style des écrans de la société : nombres en haut, « Demandes et questions », « Fils », « Nouvelle demande » (N15.2), « Nouveau fil », les questions sur les pièces posées depuis N14.1, en lecture ; l'en-tête dit « Échanges avec [dénomination de la société] ».
- **États.** Déclaration retirée (ses comptes fermés : la page n'existe plus pour lui) ; rattachement (« Vos échanges sont passés dans le dossier de votre cabinet. », la page n'existe plus) ; fil vide ; en retard.
- **Ce qu'elle ne montre jamais.** Un autre client de l'expert-comptable, ni rien d'une autre société.

**N15.2 · Fenêtre « Nouvelle demande au client » (R15.1, N15.1)**

- **Champs.** Type (« Document », « Question ») ; cible, facultative (une opération bancaire non justifiée, une écriture, une pièce déposée, un point de révision, choisis dans une liste qui lit seulement ce que le lien ou la déclaration ouvre, chacun par son uuid) ; « Objet » ; « Texte » ; « Réponse attendue avant le » (JJ/MM/AAAA, au plus tôt demain) ; « Concerne la paie » (D2) ; « Plusieurs pièces » : une ligne par pièce manquante, chacune devenant sa demande.
- **Gestes.** « Envoyer » (jeton, avis de Q15.3 a) ; « Annuler » ; refus clairs (« Choisissez une date à venir. », « L'objet est obligatoire. »).
- **Au clavier.** `fiModal` (`ecrans.md`, l. 40).

**N15.3 · Fenêtre « Répondre » (089, 090, N15.4, N15.5)**

- **Champs.** « Votre réponse » ; « Joindre des fichiers » (dix au plus, 10 Mo chacun, PDF, JPEG, PNG ou photo d'iPhone) ; « Une seule pièce » ; « C'est une facture papier » et son rappel ; « Je n'ai pas ce document », avec un mot obligatoire.
- **États.** Fichier trop lourd, onzième fichier, type refusé, PDF dangereux, antivirus, antivirus injoignable (textes de D3) ; envoi en cours ; envoyé (« Votre réponse est partie à votre comptable. »).
- **Au clavier.** `fiModal` ; sur un téléphone, l'appareil photo proposé par le champ de fichier.

**N15.4 · « Vos échanges avec votre expert-comptable » (espace de la société, société sans cabinet lié, selon Q15.1 a)**

- **Pour qui.** Le propriétaire ; l'administrateur de tous les établissements, en lecture (comme « Mon cabinet ») ; les échanges « Paie » pour les comptes qui lisent la paie.
- **Où.** Une entrée « Mon expert-comptable » du menu de l'espace de la société, avec trois vues « À faire », « Messages », « Documents », à l'aspect de 089, 090 et 091.
- **En-tête.** Le nom de la personne déclarée, « expert-comptable déclaré par la société » et la dénomination Sirene du SIREN déclaré (`cabinets.md`, l. 75), avec « Qualité non vérifiée par PILIQI. » pour le propriétaire (l. 88).
- **États.** Déclaration retirée : « Anciens échanges avec votre expert-comptable », en lecture ; rattachement : « Vos échanges continuent avec [cabinet] dans « Mon cabinet ». », les anciens en lecture.

**N15.5 · « Questions de votre comptable » (panneau de l'établissement)**

- **Pour qui.** Tout compte de l'établissement qui voit au moins une pièce en question ; il ne voit que les questions des pièces qu'il voit (`comptes-et-equipe.md`, l. 66).
- **Liste filtrée.** Où mène la ligne de l'« À faire » : chaque pièce (numéro, date, montant), la question, la date attendue, « Répondre » ; l'adresse ne porte que des uuids.
- **Bloc de la fiche.** « Question de votre comptable · [nom de la personne] · JJ/MM/AAAA » ; la réponse et ses pièces jointes une fois donnée (« Répondu par [nom] le JJ/MM/AAAA ») ; « Répondre » (N15.3).
- **États.** Lien terminé ou déclaration retirée : la question reste, en lecture, avec « Votre comptable ne suit plus cette pièce. » ; pièce d'un établissement fermé au lien : la question reste, en lecture.
- **Ce qu'il ne montre jamais.** Le nom du cabinet, ni rien d'un autre établissement (C15.4).

### Défauts à proposer à l'éditeur

Chaque défaut se propose comme une question, la correction en recommandation (`nouveau-piliqi.md`).

| Repère | Où (écran, code) | Ce qui ne va pas | Règle | Correction recommandée |
|---|---|---|---|---|
| F15.1 | 122 à 196, 216, 218 (`viewCab`, app-cabr.js, l. 176) | Bandeau « Écran proposé ». | `ecrans.md`, l. 19 | Retiré. |
| F15.2 | 218 (`cabMsgs`) ; image 218 | « toute l'équipe du cabinet les voit ». | `cabinets.md`, l. 31 ; `isolation-et-lectures.md`, l. 38 ; `equipe-du-cabinet.md`, l. 40 | « l'équipe du dossier les voit ». |
| F15.3 | 090, 218, « Échanges » (`mcMsg`, `cabMsgs`, `thread`) | Une seule conversation par dossier. | `cabinets.md`, l. 31 (« un fil par sujet ») | Fils par sujet (R15.1, R15.3, E15.3). |
| F15.4 | 216, 218 (`dosVisible`, app-cabcli.js, l. 72 à 77) | Un dossier lié se montre à tout membre du cabinet, qu'il soit ou non dans son équipe ; seul le dossier non relié est borné à l'équipe. M13.15 de l'étude de la partie 13 dit le besoin (« Il ne voit que ses dossiers ») sans relever ce code. | `equipe-du-cabinet.md`, l. 40 ; `isolation-et-lectures.md`, l. 38 | Tout dossier borné à l'équipe ; le propriétaire en lecture. |
| F15.5 | « Ventes et achats » (`F.cptq`, app-compta.js) → 103 (`pgSocCabinet`) | La question sur une pièce prévient le propriétaire seul et l'envoie sur 103, qui ne la montre pas ; personne ne peut y répondre. | `cabinets.md`, l. 27 ; `comptes-et-equipe.md`, l. 66 | N15.5, E15.6, E15.2. |
| F15.6 | 098 (`askModal`, `F.ask`) | « Poser une question sur cet écran » écrit « [écran] texte » dans la conversation unique. | `cabinets.md`, l. 31 | Un fil dont le sujet est l'écran. |
| F15.7 | 098 (`MIR_F` : `msg`, `ecrf` ; `MIR_A` : `answerq`, jamais définie), 088, 089, 090 | Le bandeau dit « Lecture seule », mais l'onglet « Échanges » du miroir écrit ; l'administrateur de tous les établissements, qui lit, a les mêmes formulaires que le propriétaire ; un geste du miroir appelle une action qui n'existe pas. | `cabinets.md`, l. 30 et 69 ; `comptes-et-equipe.md`, l. 65 | Miroir en lecture seule, écriture dans 090 ; gestes cachés à l'administrateur ; `answerq` retiré. |
| F15.8 | 089, 091 (`answerForm`, `uploadCard`) | `accept=".pdf,image/*"` propose toute image (GIF, WebP, SVG) ; un seul fichier. | `emails-audit-fichiers.md`, l. 73 et 74 ; D3 | PDF, JPEG, PNG, HEIC ; dix fichiers. |
| F15.9 | 122 (champ « Réponse attendue avant le ») ; image 122 | « 12/10/2027 » pour le 10/12/2027 : le champ de date s'affiche au format du navigateur. | Dates au format français (`ecrans.md`) | Page en `lang="fr"` et date affichée JJ/MM/AAAA partout. |
| F15.10 | 218 (`cabMsgs`) ; image 218 | Le dossier non relié (Dr A. K.) figure dans la messagerie, avec « Messagerie indisponible ». | `cabinets.md`, l. 16 (messagerie d'un lien) | Seulement les dossiers liés ; l'invitation reste dans R15.1. |
| F15.11 | 090 (`mcMsg`) ; image 090 | « toute l'équipe affectée à votre dossier les voit » tait la lecture du propriétaire du cabinet. | `equipe-du-cabinet.md`, l. 40 | « l'équipe affectée à votre dossier et, en lecture, le propriétaire du cabinet les voient. » (changement de texte d'un écran de la maquette unique : seulement avec l'accord de l'éditeur). |
| F15.12 | « Échanges », 089 (`REQ_ST`) ; cahier 2, `demandes_documents` | « Fait » et « Clos » sans différence ; « Annulé » absent de la base ; « Reçue » et « Traitée » de RG-M18-06 absents de l'écran. | RG-M18-06 | États de M15.37, les mêmes à l'écran et en base. |
| F15.13 | `F.askpc` (app-cab.js, l. 311 et 465), `F.newreq`, relances (app-cab2.js, l. 112) | La date attendue par défaut est écrite dans le code (« 2027-12-10 »). | Le calendrier du territoire (`caisse-et-clotures.md`) | Aujourd'hui plus sept jours, au calendrier du siège du client, modifiable. |
| F15.14 | 089 (`answerForm`) ; image 089 | La case « Joindre l'exemple « … » » est un élément de démonstration. | `ecrans.md`, l. 19 | Non reproduite par le code ; l'image ne change pas. |

Repris sans être comptés : F3.4 de l'étude de la partie 3 (« magasin » sur 001, 018 et 075), F13.20 (`A.cabetab`) et F13.21 (« Graphiques ») de l'étude de la partie 13, F13.5 (montant et auteur du crédit de TVA, sur 216).

### Messages et « À faire » de la partie

| Où | Texte | Pour qui |
|---|---|---|
| Accueil du cabinet, « À faire » | « [Dossier] · N réponses reçues » ; « [Dossier] · N demandes en retard » ; « [Dossier] · N dépôts nouveaux » ; « [Dossier] · N fils non lus » | L'équipe du dossier, selon ses rôles |
| « À faire » de l'établissement | « Comptable · N questions de votre comptable sur vos pièces » | Chaque compte qui voit ces pièces |
| Bloc « Mon cabinet » de 075 | « N demandes du cabinet vous attendent : » (existant), questions sur les pièces comprises | Propriétaire ; administrateur avec « Voir » |
| Accueil de l'expert-comptable déclaré (N14.3) | « N réponses reçues », « N demandes en retard », « N messages non lus » | Chaque personne déclarée |
| Cloche | « [Nom] vous a posé une question. » ; « [Nom] vous demande un document. » ; « Nouveau message de [nom] : [sujet]. » ; « [Nom] a répondu : [objet]. » ; « [Nom] vous a relancé : [objet]. » | Qui peut répondre ou agir |
| E-mail (Q15.3 a) | « Votre comptable vous a posé une question. Connectez-vous à PILIQI pour y répondre. » ; « Vous avez un nouveau message de votre comptable. Connectez-vous à PILIQI pour le lire. » (jamais le texte ni la pièce) | Le propriétaire ; pour une question sur une pièce, les comptes qui la voient |
| Refus | « Seul le propriétaire répond aux demandes du cabinet. » ; « Seul le propriétaire écrit au cabinet. » ; « Votre rôle dans ce dossier ne permet pas d'écrire au client. » (`equipe-du-cabinet.md`, l. 41) ; « Ce fil concerne la paie : seuls les comptes qui lisent la paie l'ouvrent. » ; « Déjà relancé aujourd'hui : prochaine relance possible demain. » ; « Ce lien a pris fin : rien ne part plus au client. » | Selon le cas |
| Fichiers | Textes de D3 | Qui envoie |

### Lignes d'isolation à écrire

Mesures avant ajout (`LC_ALL=C.UTF-8 wc -m`, commit 2e1afefb) : `isolation-cabinets.md` 12 062 caractères ; `isolation-et-lectures.md` 32 839. Les lignes vont dans `isolation-cabinets.md`, qui a la place : quatre lignes de 181 à 380 caractères, mesurées une à une, soit environ 1 250 caractères avec leurs tirets et le titre de la section nouvelle (13 300 après) ; `isolation-et-lectures.md` ne reçoit que deux compléments courts (environ 200 caractères, 33 050 après).

- `isolation-cabinets.md`, sous « Mon cabinet » (après la l. 45) :
  - « le propriétaire y écrit dans le dossier de son cabinet lié, par le lien actif : ses messages, ses réponses aux demandes et aux questions du dossier, chaque ligne visée par (cabinet_id, dossier_id) et le lien du client, son auteur par (societe_id, user_id) du client ; il n'y lit et n'y écrit rien d'autre du cabinet (décision de Claude du 13/12/2026, étude de la partie 15). » (C15.5)
- `isolation-cabinets.md`, sous « Liens entre cabinets et sociétés » :
  - « à la fin d'un lien, la copie figée des échanges du dossier, écrite par une tâche de PILIQI dans la société du client comme un livrable remis, les échanges « Paie » à part (décision de Claude du 13/12/2026, étude de la partie 15). » (Q15.4 a)
  - « au rattachement d'une déclaration, ses échanges avec l'expert-comptable déclaré, copiés dans le dossier avec son travail (décision de Claude du 13/12/2026, étude de la partie 15). » (Q15.1 a, D1)
- `isolation-cabinets.md`, nouvelle section « Panneau d'un établissement d'un client » :
  - « le panneau d'un établissement lit, pour chaque pièce que le compte voit, la question du comptable qui la vise et sa réponse, par (societe_id, lien_id) et (etablissement_id, x_id) ; il nomme l'auteur « votre comptable » suivi du nom de la personne, jamais le cabinet ; il ne lit rien d'autre du lien ni de la déclaration (décision de Claude du 13/12/2026, étude de la partie 15). » (M15.13, C15.4)
- `isolation-et-lectures.md`, l. 30 : ajouter aux « tables de son lien ou de sa déclaration » « et, pour une déclaration, ses fils, messages, demandes et questions du dossier (Q15.1 a) » ; l. 38 : ajouter « les échanges marqués « Paie » ne se lisant que par le gestionnaire de paie et le signataire (D2) ».

### Lignes de règle à écrire

Mesures avant ajout, au commit 2e1afefb : `cabinets.md` 29 008 ; `equipe-du-cabinet.md` 14 843 ; `emails-audit-fichiers.md` 19 137 ; `paiements-et-avoirs.md` 28 788 ; `tableau-de-bord.md` 16 273. Aucune ne dépasse 40 000 avec ces lignes : aucun fichier à partager. `cabinets.md` reçoit quatre lignes de 167 à 478 caractères, mesurées une à une, soit environ 1 200 caractères avec leurs attributions (30 200 après) : la règle des échanges y tient sous « Messagerie » (l. 31) ; si les parties 16 et 17 y ajoutent plus de 8 000 caractères, la section « Échanges et messagerie » (l. 27, 31 et ces lignes) partira dans un fichier `echanges-cabinet-client.md`, à créer alors avec son chemin dans le tableau de `CLAUDE.md`.

- `cabinets.md`, l. 16 : retirer « sa messagerie » (Q15.1 a), et ajouter après la l. 31 : « L'expert-comptable déclaré échange de la même façon depuis la page « Échanges » de l'espace de la société ; ses échanges sont des tables de la déclaration, copiées dans le dossier au rattachement (décision de Claude du 13/12/2026, Q15.1 a). »
- `cabinets.md`, après la l. 31 :
  - « Échanges : questions sur les pièces, questions du dossier, demandes de documents (cible, texte, date attendue ; « Reçue », « Sans document », « Traitée », « Annulée »), messages et dépôts ; chaque échange prévient par la cloche et par un e-mail sans contenu ; la relance se fait à la main, une par jour et par échange au plus, aucune ne part d'elle-même (Q15.3 a) ; écrit tout membre de l'équipe du dossier sauf la consultation, le propriétaire du cabinet lit (Q15.6 a). »
  - « Un échange qui touche la paie porte la marque « Paie », jamais retirée, et ne se lit et ne s'écrit que par les comptes qui lisent la paie, des deux côtés (D2). »
  - « Un dépôt se retire tant que le comptable n'en a rien fait ; son fichier se garde (Q15.5 a). À la fin du lien, la société reçoit une copie figée de ses échanges, rangée comme un livrable remis (Q15.4 a). »
- `equipe-du-cabinet.md`, l. 59 : « Dossiers, équipes, rôles, échanges avec le client (fils, messages, demandes, questions et leurs pièces jointes) et leur historique se gardent dix ans… » ; et : « Un membre retiré ne lit plus les échanges ; son nom reste sur ce qu'il a écrit ; un nouveau cabinet ne lit jamais les échanges du précédent (D1). »
- `emails-audit-fichiers.md`, « Fichiers reçus » : « 10 Mo au plus par fichier, dix fichiers au plus par envoi ; les photos d'un envoi marquées « Une seule pièce » se rangent dans un PDF sans traitement, chacune gardée telle qu'elle est reçue (D3). »
- `paiements-et-avoirs.md`, après la l. 97 : « Portent aussi chacun leur jeton unique, lié au contenu de la demande : l'envoi d'un message, l'ouverture et la clôture d'un fil, la création, la relance, l'annulation, la clôture et « Redemander » d'une demande ou d'une question, la réponse, « Sans document », le dépôt et son retrait ; s'inscrivent au journal d'audit la marque « Paie », l'annulation et le retrait (décision de Claude du 13/12/2026). »
- `tableau-de-bord.md` : rien ; Q15.2 a applique sa l. 30.

## 7. Contradictions

**C15.1 · Les mêmes droits, sauf la messagerie**

- `cabinets.md`, l. 15 (décision de l'éditeur du 12/12/2026) : le cabinet lié et l'expert-comptable déclaré « ont les mêmes droits sur la société » ; seule change la place.
- `cabinets.md`, l. 16 (décision de Claude du 13/12/2026) : « sa messagerie » n'existe qu'avec un cabinet lié, « faute d'espace du cabinet de l'expert-comptable déclaré dans PILIQI ».
- `isolation-et-lectures.md`, l. 31 : questions, demandes de documents et messages sont une production du cabinet, que la base refuse dans une société qui n'est pas un cabinet ; l'expert-comptable déclaré n'a donc ni demandes ni questions du dossier non plus.
- La raison de la l. 16 (pas d'espace du cabinet) vaut pour la vue miroir et la télétransmission, pas pour les échanges, qui peuvent se faire dans l'espace de la société comme « Ventes et achats » (N14.1).
- Proposition : Q15.1 a ; la l. 16 perd « sa messagerie » ; la l. 31 de `isolation-et-lectures.md` ne change pas, les échanges de l'expert-comptable déclaré étant des tables de la déclaration (l. 30, complétée). Si l'éditeur choisit Q15.1 b, la l. 15 gagne l'exception écrite.

**C15.2 · Ce qui reste à faire, rassemblé hors du tableau de bord**

- `tableau-de-bord.md`, l. 30 : « Le tableau de bord est le seul endroit où se rassemble ce qui reste à faire » ; l. 19 : une ligne mène à la fiche ou « à la liste filtrée qui montre exactement ces documents ».
- 216 « À traiter » rassemble, hors de l'accueil, ce qui reste à faire de tous les dossiers ; 089 « À faire » de « Mon cabinet » rassemble ce que le cabinet attend de la société.
- 089 est un écran de la maquette unique, gardé tel quel (décision du 13/12/2026) ; le bloc « Mon cabinet » de 075 en est l'entrée au tableau de bord, et 089 la liste filtrée de la l. 19 : la règle est tenue sans rien changer.
- 216 est un écran du cabinet, à moderniser : Q15.2 a le fond dans l'« À faire » de l'accueil.

**C15.3 · Deux états pour 216 / 067 et 218 / 069**

- `PARTIES-ET-ECRANS.md`, l. 303 et 305 : 216 « À traiter » et 218 « Messagerie », « (d) à moderniser », jumeaux 067 et 069.
- `PARTIES-ET-ECRANS.md`, l. 402 et 404 (espace du cabinet de la maquette unique) : 067 et 069, mêmes routes, « (c) maquette unique, gardé tel quel ».
- Décision de l'éditeur du 10/12/2026, confirmée le 13/12/2026 : les écrans de l'espace du cabinet se modernisent.
- Proposition : comme C14.5 de l'étude de la partie 14, l'état (d) vaut pour les deux numéros ; les lignes 067 et 069 passent à « (d) à moderniser », et R15.2 et R15.3 valent pour elles.

**C15.4 · Le nom du cabinet dans le panneau d'un établissement**

- `cabinets.md`, l. 75 : chaque action d'un compte du cabinet chez un client « se fait en son nom, suivi du nom du cabinet ».
- `CLAUDE.md` (« Produit ») : aucun écran ni aucun message du panneau d'un établissement ne laisse deviner qu'il existe d'autres sociétés.
- La question sur une pièce se lit désormais dans le panneau de l'établissement (E15.6, N15.5) : le nom du cabinet, autre société, y paraîtrait.
- `cabinets.md`, l. 88 : PILIQI ne présente jamais une personne déclarée comme inscrite au tableau de l'Ordre ; `charges-et-tva.md`, l. 49, dit déjà « votre comptable ».
- Proposition : dans le panneau d'un établissement, l'auteur se dit « votre comptable » (le mot de `charges-et-tva.md`, qui vaut pour le cabinet lié comme pour l'expert-comptable déclaré), suivi du nom de la personne ; le nom du cabinet reste dans l'espace de la société (« Mon cabinet »), au journal d'audit et dans l'espace du cabinet ; ligne d'isolation de la section 6.

**C15.5 · La société écrit dans les tables du cabinet sans ligne d'isolation**

- `cahier/2` : `questions_dossier.repondue_par` (« compte du client lié »), `messages.auteur_id` et `fils_messages.ouvert_par` (« compte du cabinet ou du client lié »), `demandes_documents.piece_deposee_id` : le client écrit dans des tables du cabinet.
- `isolation-cabinets.md`, l. 41 à 45 : « Mon cabinet » ne donne au client que des lectures ; aucune ligne ne lui permet d'écrire dans le dossier de son cabinet.
- Proposition : la ligne d'isolation de la section 6 (« le propriétaire y écrit dans le dossier de son cabinet lié… »), avec les clés composées de M15.32.

**C15.6 · Un dépôt qu'on efface avant les dix ans**

- `cahier/2`, `pieces_deposees` : `chemin` « vide une fois effacé » ; le déclencheur `pieces_deposees_gardee_une_fois_comptabilisee` laisse effacer un dépôt pas encore comptabilisé (RG-LI-05 du cahier 1).
- `emails-audit-fichiers.md`, l. 76 : le fichier reçu se garde « tel quel, octet pour octet, […] pendant 10 ans » et « ne change jamais ».
- Proposition : Q15.5 a (le retrait est un état ; le fichier reste) ; le déclencheur devient « aucun effacement avant le terme », `chemin` ne se vide que par la fonction unique des effacements (M15.38).

## 8. Sources lues

- [S1] Code de commerce, édition de codes.droit.org du 01/12/2026, lu le 13/12/2026 : L. 123-22.
- [S2] Livre des procédures fiscales, édition de codes.droit.org du 27/11/2026, lu le 13/12/2026 : L. 102 B, I (six ans dans cette édition).
- [S3] Code civil, édition XML de codes.droit.org mise à jour le 29/07/2026, téléchargée le 10/12/2026 et relue le 13/12/2026 : 2224.
- [S4] Ordonnance n° 45-2138 du 19 septembre 1945, version en vigueur au 10/01/2022, texte publié par le ministère de l'Enseignement supérieur, lu le 13/12/2026 : art. 21.
- [S5] Code pénal, édition de codes.droit.org du 20/11/2026, lu le 13/12/2026 : 226-13, 226-14.
- [S6] Décret n° 2012-432 du 30 mars 2012, code de déontologie, édition du Conseil national de l'Ordre de janvier 2024, publiée sur le site d'un conseil régional de l'Ordre, lu mot pour mot le 13/12/2026 : art. 141, 147, 148, 151, 163, 168.
- [S7] Règlement (UE) 2016/679, chapitres II, III et IV sur cnil.fr, lu en résumé le 13/12/2026 : art. 5, § 1, c, e, f et § 2 ; art. 13, § 2, a ; art. 17, § 1, a et § 3, b et e ; art. 28, § 3, b, c et g ; art. 32, § 1, b et d.
- [S8] CNIL, « Les durées de conservation des données », lu en résumé le 13/12/2026 (base active, archivage intermédiaire à accès restreint, suppression).
- [S9] BOFiP, BOI-CF-COM-10-10-30 (version du 03/09/2025), § 110 à 130, lu en résumé le 13/12/2026.

Non lus : Légifrance (réponse 403 à la lecture automatique) ; la page d'une académie qui reproduisait l'ordonnance (bloquée) ; l'art. 289 du CGI et BOI-TVA-DECLA-30-20-30, inutiles ici (la règle des fichiers reçus tranche) ; la loi n° 2026-534 (lue par `cahier/4` · S11 dans un commentaire seulement) ; une rédaction du décret n° 2012-432 postérieure à janvier 2024.

Lus aussi, sans être des sources de droit : `cahier/1`, § 22 ; `cahier/2`, les tables de la section d'en-tête ; `cahier/4`, S11, S26, EQ5, EQ6, EQ15, R180 à R185 ; `cahier/5`, L49, L50, L52, L56, L67, L70 ; les études des parties 2, 3, 10, 11, 13 et 14.

## 9. Pour les pages légales du site public

À copier dans `cahier/9-site-public/pages-legales.md`.

### 9.1 Mentions légales

Rien de nouveau.

### 9.2 Politique de confidentialité

- **PC15.1 · Les échanges avec votre expert-comptable.** « Quand votre société travaille avec un cabinet d'expertise comptable inscrit à PILIQI, ou avec l'expert-comptable qu'elle a déclaré, PILIQI garde vos échanges : questions, demandes de documents, messages et pièces déposées, avec le nom de la personne qui les a écrits ou envoyés et leur date. Les lisent, du côté du cabinet, les seuls membres de l'équipe de votre dossier, selon leur rôle, et le dirigeant du cabinet, en lecture ; du côté de votre société, son propriétaire et, en lecture, l'administrateur de tous ses établissements ; une question sur une pièce, chaque compte qui voit cette pièce. Les échanges qui touchent la paie ne se lisent que par les personnes qui lisent la paie. Votre société, responsable de ce qu'elle dépose, informe ses salariés dont le nom ou les données passent dans ces échanges ; le cabinet est responsable de ce qu'il garde ; PILIQI les traite pour leur compte. »
- **PC15.2 · Combien de temps.** « Les échanges se gardent dix ans à compter de leur écriture, comme les pièces comptables, même après la fin de la relation avec le cabinet : ils peuvent servir de preuve. Ils ne s'effacent pas avant ce terme, l'effacement ne s'appliquant pas à ce qu'une obligation légale fait garder ni à ce qui sert à défendre des droits en justice. À la fin du lien avec un cabinet, votre société reçoit une copie de ses échanges ; le cabinet garde les siens, en lecture ; une personne qui quitte l'équipe du dossier ne les lit plus ; un nouveau cabinet ne lit jamais les échanges du précédent. » (avec Q15.4 a)
- **PC15.3 · Les fichiers et les avis.** « Un fichier joint à un échange est contrôlé avant d'être gardé : PDF, JPEG, PNG ou photo d'iPhone, 10 Mo au plus, dix par envoi, recherche de virus au dépôt et au téléchargement. Il se garde tel qu'il a été reçu ; une photo s'affiche dans une copie sans ses métadonnées, position comprise. Les e-mails que PILIQI envoie pour vous prévenir d'un échange ne contiennent jamais son texte ni ses pièces. »

### 9.3 Conditions générales d'utilisation

- **CG15.1 · Ce que vous déposez.** « La société n'envoie dans un échange que ce que sa comptabilité demande. Elle répond de ce qu'elle dépose et de l'information de ses salariés. Un dépôt se retire tant que le comptable n'en a rien fait ; il reste alors gardé, sans plus être montré au comptable. » (avec Q15.5 a)
- **CG15.2 · Avis et relances.** « PILIQI prévient par la cloche et par un e-mail sans contenu ; aucune relance ne part d'elle-même : c'est le comptable qui relance, une fois par jour au plus et par échange, dans les limites d'envoi de PILIQI. » (avec Q15.3 a)

### 9.4 Cookies et traceurs

Rien de nouveau : aucun pixel ni lien de pistage dans les e-mails (`emails-audit-fichiers.md`, l. 24).

## 10. Pour les pages de présentation du site public

À copier dans `cahier/9-site-public/pages-de-presentation.md`, une fois les questions tranchées.

- Pour les sociétés : « Une question de votre comptable sur une facture ? Vous y répondez depuis la facture elle-même, avec une photo prise sur votre téléphone. » ; « Tout ce que votre comptable attend de vous, au même endroit, avec la date attendue. » ; « Avec un cabinet inscrit à PILIQI comme avec l'expert-comptable que vous déclarez, les mêmes échanges. » (avec Q15.1 a)
- Pour les cabinets : « Un fil par sujet, rattaché au dossier, lu par l'équipe du dossier seulement. » ; « Une demande précise : la pièce ou l'opération visée, la date attendue, la relance quand vous la décidez. » ; « Les réponses de vos clients arrivent dans votre accueil, avec ce qui reste à faire. »
- Pour tous : « Aucun document dans un e-mail : PILIQI vous prévient, vous lisez dans PILIQI. »

