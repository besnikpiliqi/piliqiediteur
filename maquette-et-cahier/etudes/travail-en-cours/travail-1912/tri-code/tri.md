# Tri des écrans qui manquent pour le code

Début : Sun Dec 20 03:50:00 UTC 2026 · fin : Sun Dec 20 04:18:26 UTC 2026 (`date -u`).

Règles lues : `.claude/rules/*.md` au commit 03499939 (lu par `git show`). Chaque citation de `tri.json` est contrôlée par `gen.py` : le texte cité se trouve mot pour mot à la ligne donnée, au commit 03499939 comme dans les règles actuelles du dépôt. Chaque page d'exemple existe et porte le libellé de son bouton ; une page corrigée à part (`images-module-1d/`, puis `images-module-1c/`) remplace l'originale.

## Nombre d'écrans par classe

| Classe | Écrans |
|---|---|
| A (décidé) | 24 |
| B (décidé en partie) | 12 |
| C (rien ne décide) | 3 |
| exclu | 1 |
| question ouverte | 2 |
| Total | 42 |

« Boutons » : somme des boutons comptés dans les rapports des parties citées ; une partie qui ne donne pas de nombre n'y compte pas.

## Les écrans

| Id | Écran | Parties | Boutons | Classe | Question |
|---|---|---|---|---|---|
| T01 | Indiquer un établissement comme principal (« siège ») : confirmation et effet | 19, 24, 09, 25, 1 | 27 | B | QW15-1 |
| T02 | Changer le SIRET d'un établissement (déménagement) | 25, 1, 09, 19, 24 | 9 | A | — |
| T03 | « Vérifié après appel » sur une facture reçue avec un autre compte (carte « Comptes bancaires à vérifier ») | 1c, 25, 20, 23, 24 | 18 | A | — |
| T04 | Profil après « Retirer » un appareil de confiance | 2, 2b | 21 | A | — |
| T05 | Liste des modèles de factures répétées (« Modèles répétés ») | 06, 26 | 6 | A | — |
| T06 | Résultat de « Vérifier la signature » d'une clôture du mois, de l'exercice ou d'une fin anticipée | 06 | 3 | C | QW15-2 |
| T07 | Détail d'une ligne du registre signé (« Afficher ») | 06 | 15 | C | QW15-3 |
| T08 | Export du journal ou du registre de la caisse (« Exporter le journal (CSV) ») | 26, 06 | 4 | A | — |
| T09 | « Annuler la nomination » et « Garder » (nomination d'un responsable par un administrateur) | 26, 05, 09, 10, 11, 19, 20, 21, 23, 24, 25 | 60 | A | — |
| T10 | « Créer ma démonstration » (démonstration propre à la société) | 10, 11, 09, 20, 23, 24, 1c, 05, 26 | 17 | exclu | — |
| T11 | Confirmation « Supprimer » une charge à valider | 20, 20b, 09, 17, 10 | 115 | A | — |
| T12 | Fenêtre « Ajouter un type de charge » | 09, 09-exemples, 20, 20b, 10 | 25 | B | QW15-4 |
| T13 | Confirmation « Supprimer un type » de charge | 09, 09-exemples, 20, 20b | 25 | A | — |
| T14 | Lecture de la pièce d'une charge (« Voir la pièce ») | 09, 17 | 28 | A | — |
| T15 | Page « Justificatifs » du menu de l'expert-comptable déclaré | 16, 2, 2b, 17, 18 | 11 | B | QW15-5 |
| T16 | Page « Portefeuille » de l'espace du cabinet | 16, 1c, 13, 17, 18 | 53 | B | QW15-6 |
| T17 | Frais importés en charge depuis une pièce, côté cabinet | 16 | 3 | A | — |
| T18 | Choisir l'écriture à laquelle joindre une pièce | 16 | 2 | A | — |
| T19 | Choisir l'opération bancaire à laquelle joindre une pièce | 16 | 2 | B | QW15-15 |
| T20 | Classer une pièce sans écriture, motif demandé | 16 | 3 | A | — |
| T21 | Fenêtre « Affecter » d'un remboursement à rapprocher | 11 | 18 | B | QW15-7 |
| T22 | Travail d'inventaire marqué « Sans objet » | 11 | 12 | B | QW15-8 |
| T23 | Fenêtre « Valider » des dotations aux amortissements | 11 | 4 | A | — |
| T24 | Dossier après « Valider cette équipe » proposée | 13 | 1 | A | — |
| T25 | Fenêtre « Inviter son expert-comptable à créer son espace PILIQI » | 13 | 8 | B | QW15-9 |
| T26 | « Relancer le client » pour son accord sur une CA3 | 17 | 1 | B | QW15-10 |
| T27 | Feuille maîtresse d'un cycle de révision | 17 | 1 | C | QW15-11 |
| T28 | Corriger ou retirer une saisie de temps (« Mon temps ») | 17 | 12 | B | QW15-12 |
| T29 | Confirmation « Retirer » un compte de paiement des impôts | 17 | 4 | A | — |
| T30 | Comptes arrêtés après « Enregistrer l'arrêté » (Q17.7, option a de la page) | 17 | 1 | ouverte | — |
| T31 | DSN télétransmise par PILIQI (Q18.2) | 18 | 0 | ouverte | — |
| T32 | « Clore » une question ou une demande du comptable | 20 | 2 | A | — |
| T33 | « Clore le fil » de messages | 20 | 1 | B | QW15-13 |
| T34 | Lettre de prolongation du délai de réponse (aperçu du PDF) | 21 | 1 | B | QW15-14 |
| T35 | « Voir le message envoyé » d'un envoi « Reçu de paiement » | 23 | 12 | A | — |
| T36 | « En savoir plus sur ces traceurs » (page publique du lien de paiement) | 23 | 1 | A | — |
| T37 | Caisse après « Abandonner la vente » avant ou pendant une maintenance | 26 | 2 | A | — |
| T38 | Fichier de l'état du stock à une date (PDF ou Excel) | 05 | 3 | A | — |
| T39 | Export de la liste des produits (« Exporter (CSV ou Excel) ») | 05 | 4 | A | — |
| T40 | Page d'aide ouverte par « En savoir plus » (SP14-aide) | 06 | 1 | A | — |
| T41 | Confirmations du menu « ⋯ » d'un compte : Redonner l'accès, Suspendre, Retirer de la société, Nommer responsable, Réactiver | 1 | 72 | A | — |
| T42 | Point à part : « Revente d'articles » verrouillée à Lyon (C3) et décochée à Lyon (A-modification-decocher-revente) | 1 | 0 | A | — |

## Questions à l'éditeur (option a recommandée)

- **QW15-1 · Ce que change l'établissement principal indiqué** (T01, B). Option a : Une simple indication, un seul établissement principal à la fois par société (unicité en base) : il ne change ni le siège lu au répertoire Sirene, ni le territoire du siège, ni l'établissement compris du forfait, et ne sert que là où une règle le nomme (lieux de la déclaration du livre de police, R. 321-2) ; un établissement cédé ne le devient pas ; le changement se confirme et s'inscrit au journal d'audit de la société avec l'ancien et le nouveau ; l'écran dit « établissement principal », jamais « siège ». Option b : L'établissement principal indiqué devient le siège pour PILIQI : il remplace le siège lu au répertoire Sirene pour le territoire du siège et pour l'établissement compris du forfait. Texte prêt : `societe-et-etablissements.md`, ligne 96.
- **QW15-2 · Résultat de « Vérifier la signature » d'une clôture** (T06, C). Option a : Pour qui lit la clôture, le serveur recalcule son empreinte, vérifie sa signature et son chaînage à la clôture précédente, sans rien écrire d'autre que l'alerte d'une rupture ; la fiche dit « Signature vérifiée le JJ/MM/AAAA à HH:MM : intacte. » ou la rupture trouvée, qui prévient aussi l'éditeur, comme la chaîne du livre de police. Option b : Pas de bouton : la signature ne se vérifie que par les archives signées remises à la société et par la vérification de chaque nuit. Texte prêt : `caisse-et-clotures.md`, ligne 64.
- **QW15-3 · Ce que montre « Afficher » d'une ligne du registre signé** (T07, C). Option a : « Afficher » ouvre la fiche de la ligne, lue par son uuid dans l'établissement actif, sans rien écrire : suite, numéro, horodatage, opérateur, document désigné par son numéro (un lien vers sa fiche seulement pour qui la lit), empreinte entière, empreinte de la ligne précédente et signature entière. Option b : Pas de détail : la liste montre déjà ce qu'une ligne porte, le bouton disparaît, et les empreintes entières ne se lisent que dans les archives signées. Texte prêt : `caisse-et-clotures.md`, ligne 120.
- **QW15-4 · Champs d'un type de charge ajouté par la société** (T12, B). Option a : Le type de la société se crée par son nom, unique dans la société, sous un type de PILIQI qu'il précise et dont il reprend, sans les changer, le compte, la nature, biens ou services et la marque « achat » ; création, archivage et suppression avec jeton et journal d'audit. Option b : Chaque propriété se choisit librement : compte de charge, nature proposée, biens ou services, marque « achat ». Texte prêt : `charges-et-tva.md`, ligne 31.
- **QW15-5 · Page « Justificatifs » de l'expert-comptable déclaré** (T15, B). Option a : « Justificatifs » liste en lecture, par mois, les dépôts de la société que le compte lit (ceux d'une demande que le compte lit et, sous le partage « justificatifs déposés », ceux faits hors d'une demande), avec leur état (nouveau, utilisé, retiré), chaque fichier se téléchargeant en pièce jointe ; leurs gestes se font depuis « Pièces ». Option b : Pas de page : l'entrée quitte le menu ; les dépôts se lisent seulement dans « Pièces » tant qu'ils attendent un geste, et dans « Échanges ». Texte prêt : `cabinet-hors-des-etablissements.md`, ligne 38.
- **QW15-6 · Contenu de la page « Portefeuille » du cabinet** (T16, B). Option a : « Portefeuille » est la liste des dossiers du membre, seule entrée de menu de cette liste (« Dossiers » s'y fond) : les seuls dossiers où ses rôles l'ouvrent, chacun avec ce que la liste des dossiers lit (état de la société d'un client lié, pièces du mois par case, « Question » et « Traitée »), sans autre chiffre. Option b : « Portefeuille » est une page de synthèse à part (honoraires, budgets, échéances par dossier), à côté de la liste « Dossiers ». Texte prêt : `ecrans.md`, ligne 100.
- **QW15-7 · Fenêtre « Affecter » d'un remboursement à rapprocher** (T21, B). Option a : « Affecter » propose les opérations de débit non affectées, du même montant, datées du jour du remboursement ou après, d'un compte de banque que la personne voit ; l'affectation écrit au débit le compte que le remboursement a crédité (`4684`, `5115` ou `5118`) contre le compte de la banque, se lettre avec le remboursement, qui quitte la liste ; jeton et journal d'audit, comme toute affectation. Option b : Pas de geste depuis la liste : le remboursement se solde seulement depuis la banque, par une écriture saisie. Texte prêt : `comptabilite-cloture-banque-et-tresorerie.md`, ligne 38.
- **QW15-8 · « Sans objet » sur un travail d'inventaire** (T22, B). Option a : « Sans objet », avec un motif écrit, ne se donne qu'aux travaux que PILIQI ne calcule pas (charges et produits constatés d'avance, factures non parvenues ou à établir, dépréciations, provisions), par qui valide les travaux d'inventaire, avec jeton et journal d'audit, et se reprend jusqu'à l'arrêté des comptes ; le stock et les dotations proposés se valident ou se corrigent seulement, un stock nul se validant à zéro. Option b : « Sans objet » s'offre à tout travail, stock et dotations compris, avec un motif écrit. Texte prêt : `comptabilite-cloture-banque-et-tresorerie.md`, ligne 30.
- **QW15-9 · Invitation de l'expert-comptable à créer son espace** (T25, B). Option a : Le propriétaire seul saisit une adresse ; l'e-mail de PILIQI nomme la société et mène à la page publique d'inscription d'un cabinet, sans aucun lien qui ouvre la société ; une invitation par adresse et par 7 × 24 heures, comptée dans les plafonds d'e-mails, avec jeton et journal d'audit ; le cabinet qui s'inscrit ne se lie pas de lui-même : la société le désigne ensuite. Option b : Pas d'e-mail de PILIQI : la fenêtre donne un texte et le lien de la page publique, que le propriétaire copie et envoie lui-même. Texte prêt : `cabinets.md`, ligne 73.
- **QW15-10 · « Relancer le client » pour l'accord sur une CA3** (T26, B). Option a : Le chef de mission relance à la main, une fois par jour au plus et par CA3 : le même avis part au propriétaire (cloche et e-mail sans contenu) ; aucune relance automatique ; jeton et journal d'audit comme tout geste du circuit. Option b : Pas de relance de l'accord : le cabinet écrit au client par un fil de messages. Texte prêt : `declaration-de-tva.md`, ligne 36.
- **QW15-11 · Feuille maîtresse d'un cycle de révision** (T27, C). Option a : La feuille maîtresse ne se dessine ni ne se code tant que l'éditeur n'a pas défini les cycles de révision, comme leur réglage (QW13-2) ; le bouton ne paraît pas d'ici là. Option b : Une page en lecture par cycle, sur une liste de cycles fixée par PILIQI : comptes du cycle aux soldes N et N-1 et leur écart, contrôles du cycle (même code que la page « Contrôles »), questions et visas. Texte prêt : `equipe-du-cabinet.md`, ligne 52.
- **QW15-12 · Corriger ou retirer une saisie de temps** (T28, B). Option a : Chaque membre corrige ou retire ses seules saisies, en ajout seul : la correction garde l'ancienne valeur, le retrait marque la saisie « Retirée le JJ/MM/AAAA » sans l'effacer ; un temps repris dans une facture d'honoraires émise ne se corrige ni ne se retire. Option b : Le chef de mission et le signataire corrigent et retirent aussi les temps des membres de leur dossier. Texte prêt : `equipe-du-cabinet.md`, ligne 43.
- **QW15-13 · Qui clôt un fil de messages, et ce que devient un fil clos** (T33, B). Option a : Comme les demandes et les questions : du côté du comptable, tout membre de l'équipe du dossier sauf la consultation, ou l'expert-comptable déclaré ; la société ne clôt pas un fil ; un fil clos se lit sans plus recevoir de message, marqué « Fil clos le JJ/MM/AAAA par [nom] », et un nouveau fil reprend le sujet. Option b : Les deux côtés clôturent et rouvrent un fil. Texte prêt : `echanges-cabinet-client.md`, ligne 19.
- **QW15-14 · Lettre de prolongation du délai de réponse** (T34, B). Option a : Un PDF daté que la société télécharge et envoie elle-même, comme la réponse : la société, la personne, la date de réception, les droits demandés, l'échéance d'origine, la nouvelle échéance et le motif, avec le renvoi à l'article 12, § 3, du RGPD ; préparé sous le jeton de la prolongation. Option b : PILIQI l'envoie par e-mail à la personne. Texte prêt : `donnees-personnelles.md`, ligne 21.
- **QW15-15 · Opérations proposées pour joindre une pièce à la banque** (T19, B). Option a : La fenêtre propose les opérations sans pièce des comptes de banque que la personne voit, celles du montant de la pièce d'abord, puis celles de son mois, avec une recherche faite dans la page ; le choix joint la pièce à l'opération et à l'écriture de son affectation, sans rien créer d'autre ; jeton et journal d'audit ; la pièce quitte « Pièces ». Option b : Toutes les opérations des comptes que la personne voit, sans tri ni proposition, avec une recherche. Texte prêt : `comptabilite-cloture-banque-et-tresorerie.md`, ligne 36.

Questions déjà ouvertes, non tranchées : Q17.7 (T30, arrêté des comptes) et Q18.2 (T31, DSN télétransmise par PILIQI).

## À savoir

- Q17.7 : la consigne ne nommait que Q18.2 comme ouverte. La page `images-module-17/Q17.7-arreter-les-comptes-option-a` dit elle-même « Question ouverte : ne s'applique pas », et l'étude `etudes/partie-17.md` (l. 77) la garde ouverte : classée « ouverte », sans options ; la règle en vigueur (`comptabilite-cloture-banque-et-tresorerie.md` l. 15) s'applique d'ici là.
- T23 et N11.9 : la note de la page des travaux d'inventaire dit « hors l'écriture du stock, s'extourne d'elle-même ». Aucune règle ne fait extourner d'elles-mêmes les écritures d'inventaire, et des dotations aux amortissements ne s'extournent pas : à corriger sur la page ou à soumettre, ce n'est pas un écran manquant.
- T42 (point à part) : les règles tranchent (`activites-et-limites.md` l. 19 à 21 et 43). C3 et A-modification-decocher-revente montrent Lyon avec deux jeux de données différents : la contradiction est dans les données fictives de la maquette.
- La plupart des écrans que les rapports marquaient « pour le code » sont décidés par une règle (24 en classe A). Le rapport de la partie 5 n'avait pas vu `achats-et-stock.md` l. 83 (colonnes et formats de l'état du stock) ni `emails-audit-fichiers.md` l. 77 à 79 (exports des listes) ; ceux des parties 1c, 23, 24 et 25 citaient `catalogue.md` l. 105, qui vise l'enregistrement d'un compte bancaire et non « Vérifié ».
- T08 : la page dit « Exporter le journal (CSV) » ; la règle donne CSV et XLSX.
- T35 : le texte proposé par défaut d'un e-mail d'envoi n'est fixé par aucune règle ; l'écran montre le texte gardé avec l'envoi.
- Taille des fichiers de règles après tous les textes de l'option a, en caractères (UTF-8), depuis le commit 03499939 : tous restent sous 40 000 ; le plus gros, `charges-et-tva.md`, passe de 37 173 à 37 600, `cabinets.md` de 36 722 à 37 223. Attention : `wc -m` sans réglage UTF-8 (locale C) compte des octets ; `comptabilite.md` fait 39 020 caractères, et aucun texte ne le vise.
- T15 : « Justificatifs » est bien une entrée du menu (bouton `ni`, comme « Banque »), pas un intitulé de groupe. T09 : la carte de `E9.8-a-faire-de-la-societe` dit « K. Benali a été nommé responsable de Paris 11e · Oberkampf par L. Fontaine », comme la règle.
- T19 : classé B (QW15-15) parce qu'aucune règle ne dit quelles opérations se proposent, alors que T18 a sa liste (brouillards « Pièce à indiquer »).
- T35 : sur E23.1, le « Reçu de paiement » part à l'adresse du client ; s'il partait de lui-même après un paiement par Stripe, la page contredirait `integrations-et-paiement-en-ligne.md` l. 50 (« Les e-mails de ce fichier vont à des comptes de la société, jamais aux clients ») ; envoyé par un membre, `emails-audit-fichiers.md` l. 25 le couvre.
- Le dépôt a bougé pendant le tri : le commit 921ef351 (« Règles : écrans qui manquent pour le code (QW15-1 à QW15-14) ») a déjà écrit dans les règles les textes de la première version de `tri.json`. Sont identiques : QW15-1 à QW15-4, QW15-7 à QW15-11 et QW15-14. Diffèrent : QW15-5 (« qu'il lit » réécrit sans pronom), QW15-12 (« Chacun » devenu « Chaque membre »), QW15-6 et QW15-13 (réécrits dans le commit, autrement que dans `tri.json`), et QW15-15 est nouvelle (cible `comptabilite-cloture-banque-et-tresorerie.md` l. 36). Les citations de `tri.json` se lisent toujours aux mêmes lignes.

## Ce qui n'a pas pu être vérifié

- Les nombres de boutons viennent des rapports ; ceux de la partie 1 (SIRET, principal), de la partie 5 et de la partie 10 (nomination, démonstration) et de Q18.2 n'y sont pas donnés.
- Les pages d'exemple existent et portent le libellé du bouton, mais leur texte n'a été lu en entier que pour quelques-unes (C3, A-modification-decocher-revente, N11.9, N26.2, R15.1 en partie 20, E23.1, E9.8, N16.1).
- T01, T41 : le droit du propriétaire se déduit de son droit de gérer tout compte et tout établissement ; aucune ligne ne le redit pour l'établissement principal.
- Aucun test lancé, aucun site consulté, rien d'écrit hors de `tri-code/`.
