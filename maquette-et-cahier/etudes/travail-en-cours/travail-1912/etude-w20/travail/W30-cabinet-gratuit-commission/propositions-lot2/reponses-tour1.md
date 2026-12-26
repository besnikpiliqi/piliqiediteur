# W30 · lot 2 · réponses au tour 1 de la relecture

Les 31 défauts de la relecture sont numérotés ici T1-1 à T1-31, dans l'ordre de sa liste. Chacun est corrigé dans `proposition.json`, `questions-lot2.md` et `proposition.md`. La copie d'avant est dans `avant-correction-tour1/`.

Aucun défaut n'est jugé faux. Trois corrections ne prennent pas la forme proposée, ou choisissent entre deux options ; leur preuve est dans la première partie. La seconde partie dit, pour chaque défaut, ce qui est fait.

Le contrôle (`python3 -I outils/controle.py proposition.json`) répond « AUCUNE ERREUR ». La proposition a 87 entrées : les 84 d'avant et trois nouvelles. Tailles après le lot : `cabinets.md` 39 969 caractères, `vitesse-et-tables-de-totaux.md` 39 907, `cabinets-suite.md` 18 503, `tables-de-la-base-suite.md` 11 536 ; aucun fichier ne dépasse 40 000.

Les corrections se refont depuis la copie d'avant par trois scripts : `travail/corriger_tour1.py` (avec `travail/corriger_tour1_suite.py`), `travail/corriger_questions_tour1.py` et `travail/corriger_textes_tour1.py`. `travail/ecrire_proposition_md.py` refait ensuite `proposition.md`. Relancer `travail/fusionner.py` seul perdrait ces corrections.

## Preuves des corrections qui ne prennent pas la forme proposée

### T1-6 · Lignes vides avant les titres ajoutés en fin de fichier

La correction disait : « Ajouter une ligne vide avant chaque titre si l'outil d'application l'accepte, sinon laisser. » L'outil ne l'accepte pas, et les titres restent donc sans ligne vide.

- `outils/controle.py` refuse une entrée « fin » dont « apres » est vide (message « « apres » vide »).
- Il refuse aussi un saut de ligne dans « apres », hors une entrée « nouveau » et une ligne du tableau de `CLAUDE.md` qui devient plusieurs. Une ligne vide ne peut donc s'ajouter ni seule, ni dans l'entrée du titre.

Le titre se lit quand même comme un titre. En Markdown (CommonMark), un titre ATX (`##`, `###`) en début de ligne interrompt un paragraphe, et la ligne qui le porte n'est pas une ligne de continuation de la liste : elle ferme la liste.

Le chiffre faux de la raison de l'entrée 13 est corrigé : 39 969 caractères pour `cabinets.md` après le lot, avec T1-1 et T1-3. Les raisons des deux titres le disent aussi.

### T1-9 · Invitation d'un SIREN qui s'inscrit lui-même avant de l'accepter

La correction offrait deux voies : poser le choix à l'éditeur (QW30-11), ou garder la caducité et retirer la l. 29.

L'une des deux options touche au droit d'un tiers. La conversion en demande apprend au cabinet qu'une société s'est inscrite sans qu'il ait rien envoyé. Elle change aussi une décision de l'éditeur déjà écrite :

- `equipe-du-cabinet.md` l. 60 (« le reste : décision de l'éditeur ») dit : « Seul l'envoi d'une invitation par « Inviter un client » apprend au cabinet que le SIREN est inscrit » ;
- `isolation-et-lectures.md` l. 83 dit de même : « seulement à l'envoi ».

La caducité ne change aucune décision. Elle est déjà dans les règles :

- `isolation-cabinets.md` l. 65 lit les invitations ouvertes d'un SIREN désormais inscrit « pour les rendre caduques » ;
- `cabinets.md` l. 46 montre une invitation caduque « Close », sans la raison.

C'est elle qui est écrite (`cabinets-suite.md`, « Invitation d'un client »), et la conversion devient l'option b de QW30-11.

`decisions-de-claude.md` retient les options a de C1 à C23 de la critique, dont C19 a, qui est cette conversion. Mais `organisation-du-travail.md` dit qu'une recommandation ne remplace jamais une décision de l'éditeur déjà écrite. C19 a reste donc une question, et n'est pas écrite.

La ligne n'est pas retirée mais récrite, puisque `cabinets-suite.md` est un fichier nouveau. Elle rappelle la caducité avec son renvoi. Elle dit aussi le seul chemin par lequel le cabinet apprend l'inscription : l'envoi d'une nouvelle invitation, déjà dit par `equipe-du-cabinet.md` l. 60. Son test est changé de même.

### Défauts à deux options : l'option appliquée

Les options qui touchent à l'argent ou au droit d'un tiers suivent la consigne : est appliquée celle qui ne change aucune décision de l'éditeur, et l'autre est posée en question.

- **T1-7 (brouillons à la fin du lien).** Le brouillon « se supprime seulement ». La règle actuelle permet déjà de le supprimer (`documents-de-vente.md` l. 25 : il « se supprime en entier d'un seul geste »). L'effacer dans la transaction de la fin du lien ajouterait un effacement à la liste fermée de `conservation-et-effacements.md`.
- **T1-17 (rattachement sans établissement ouvert).** Le rattachement prend le dernier établissement fermé, sans y faire de fiche ni de facture tant que le propriétaire n'en choisit pas un ouvert. Le rattachement d'une déclaration se fait de lui-même : attendre retarderait le lien du client.
- **T1-19 (index de la correction du SIREN).** La correction passe par le lien actif de la société, puis par le dossier sur (societe_id, lien_id). Le lien actif se lit sur l'index unique partiel de la table des liens, mené par la société, que dit déjà `cabinets.md` l. 42. Elle ne nomme donc aucune exception de plus à `tables-de-la-base.md` l. 99.
- **T1-20 (acomptes déjà répartis).** La part gardée notée est exclue de l'index partiel, qui ne garde que les acomptes dont le reste non imputé la dépasse. Comme un index partiel ne lit que les colonnes de sa table, la note recopie sa date et la part gardée sur l'acompte, dans sa transaction. Ce sont des colonnes de suivi, que le déclencheur d'un document émis ne fige pas, comme le reste non imputé : `tables-de-la-base.md` l. 178 ne fige que ce que les règles disent figé. La part rendue notée reste ainsi comptée, dans l'index, le montant à régler et l'« À faire », jusqu'à son avoir d'acompte, qui est un geste à part.
- **T1-26 (art. 163).** L'article est retiré de la règle d'« Effacer maintenant » et de W30-12, qui ne citent plus que le RGPD, art. 28, § 3, g. Il passe à W30-10, pour la transmission des travaux non remis (T1-31).
- **T1-30 (libellés d'un relevé importé).** Les libellés des crédits sont masqués, dès l'import pour un relevé importé et à l'affichage pour le partage de la banque, ce qui garde « PILIQI n'y reçoit jamais l'identité d'un patient ». La règle vise tout l'écran : sans le partage, la phrase resterait fausse pour les lignes partagées, dont les libellés portent les mêmes noms. Retirer la phrase toucherait au secret dû aux patients : c'est l'option b de QW30-13.
- **T1-31 (exercice clos non remis).** Le cabinet remet le FEC et les comptes hors de PILIQI : le dossier au lien terminé reste en lecture seule, et le cabinet ne travaille dans PILIQI qu'avec ses clients liés. La remise dans PILIQI après la fin du lien est l'option b de QW30-12.

## Ce qui est fait, défaut par défaut

- **T1-1 (bloquant).** `cabinets.md` l. 31 dit : « …encore ouvertes, hors ses factures (voir plus bas). » ; la l. 35 et « Restent permis » de `cabinets-suite.md` s'y accordent.
- **T1-2.** La page de l'invitation retrouve, entre la première phrase et « Vous payez votre abonnement… » : « Votre abonnement permet à [Cabinet] de suivre votre dossier dans PILIQI sans frais pour lui. »
- **T1-3.** `cabinets.md` l. 34 finit par « ; son départ : voir `cabinets-suite.md` (départ : décision de Claude, option recommandée). »
- **T1-4.** `equipe-du-cabinet.md` l. 61 : « la vigilance de l'ancienne relation gardant son propre délai quand sa fin est notée ».
- **T1-5.** Les gestes permis le lien fini demandent que la société et l'établissement de la facture ne soient pas en lecture seule. Dans un établissement fermé, ce qui reste se règle hors de PILIQI et sort de l'« À faire », comme au départ du cabinet. C'est dit dans « Restent permis », `equipe-du-cabinet.md` l. 72, « Fin du lien et honoraires » et `tables-de-la-base-suite.md` (déclencheur de la répartition et colonne du montant à régler).
- **T1-6.** Voir la première partie.
- **T1-7 (bloquant).** La garde, règle et déclencheur, vise la naissance et l'émission de la facture, de la facture d'acompte et du reçu d'acompte (passage de brouillon à émise et attribution du numéro). À la fin du lien, un brouillon se supprime seulement. Tests : émission refusée après la fin du lien, et concurrence entre la fin du lien et l'émission d'un brouillon déjà fait.
- **T1-8 (bloquant).** Dans un établissement d'un cabinet, la dénomination, le SIREN et l'adresse d'une fiche ne se saisissent jamais ; seuls « Reprendre l'identité du dossier » et la recopie du SIREN corrigé les changent. `dossier_id` ne change jamais. Un déclencheur nommé refuse tout changement de `dossier_id` et tout SIREN différent de celui du dossier. La correction du SIREN le recopie dans les fiches du dossier (`tables-de-la-base-suite.md`, `isolation-cabinets.md` l. 77). `catalogue.md` l. 75 le rappelle. Tests : refus même par une requête forgée, et recopie à la correction.
- **T1-9 (bloquant).** Voir la première partie ; QW30-11 est ajoutée.
- **T1-10 (bloquant).** La vigilance se range par relation, une par lien du dossier, dans une table « Relations d'un dossier » (`tables-de-la-base-suite.md`) ; la fin se note pour chaque relation. Seule s'efface la vigilance d'une relation finie depuis cinq ans. Un nouveau lien ouvre une relation sans date de fin, et une relation sans fin notée au jour d'une reliaison se poursuit dans la nouvelle : elle prend l'issue « reprise par la nouvelle relation », dans la transaction du nouveau lien, et sort de l'« À faire » et de son rappel. C'est dit dans `equipe-du-cabinet.md` l. 76 et `conservation-et-effacements.md` l. 34. Tests : vigilance de la relation en cours gardée après l'échéance de l'ancienne, et ancienne vigilance effacée à son terme.
- **T1-11.** La garde est écrite en positif : la fonction de verrou du lien, `verrouiller_lien_actif`, faite comme le dit `tables-de-la-base.md` (« se verrouille par une fonction de la base faite pour cela »), doit rendre la ligne du lien actif ; aucune ligne rendue vaut refus. Test sans la politique.
- **T1-12.** Le serveur exige aussi un cabinet actif et vérifié. Le refus qui tient au cabinet dit son propre état. Test : facture refusée après la correction du SIREN du cabinet, son lien encore actif.
- **T1-13.** Un établissement d'un cabinet, sans caisse, n'a pas de client comptoir, que la contrainte interdit. Test de la création d'un établissement d'un cabinet.
- **T1-14.** La fin du lien, la reliaison et chaque geste sur une fiche du dossier (avoir, imputation, remboursement noté, note de la répartition) verrouillent en écriture la ligne du dossier, lié ou au lien terminé, avant d'en lire l'état ; la colonne change par incrément. Un geste fait pendant le lien prend donc aussi le verrou, ce qui ferme la course avec la fin du lien. Le contrôle de nuit est nommé dans `tables-de-la-base-suite.md` et dans `vitesse-et-tables-de-totaux.md` l. 19, par une entrée nouvelle. Il compare la colonne aux documents pour un dossier au lien terminé d'un cabinet qui n'est pas en lecture seule, et l'attend nulle pour tout autre dossier. Tests de concurrence : fin du lien et imputation, fin du lien et avoir, reliaison et avoir.
- **T1-15.** La table de la répartition est en ajout seul : `SELECT` et `INSERT` seulement, `BelongsToEtablissement`, avec RLS, contrôlée par `app:verifier-isolation`. Une provision non imputée est la part encaissée d'un acompte. Le reste dû d'une facture d'acompte impayée ne se répartit pas : il s'annule d'abord par un avoir d'acompte, et le déclencheur refuse la note tant que l'acompte a un reste dû. Tests ajoutés.
- **T1-16.** L'exception du déclencheur du dossier au lien terminé comprend l'effacement que demande « Effacer maintenant », fait par la fonction du rôle des migrations. Test ajouté.
- **T1-17.** Voir la première partie (`equipe-du-cabinet.md` l. 63). Test ajouté.
- **T1-18.** À la reliaison, le montant à régler revient à zéro et son « À faire » se ferme. La provision dont la répartition restait à noter s'impute sur une facture du nouveau lien ou se constate par un avoir d'acompte ; une part rendue déjà notée se constate par son avoir d'acompte ; une part gardée ne s'impute jamais. La colonne est nulle tant que le dossier est lié. Tests ajoutés.
- **T1-19.** Voir la première partie ; l'index (client_societe_id) disparaît partout.
- **T1-20.** Voir la première partie.
- **T1-21.** Un index partiel (societe_id) des relations au lien fini sans aucune issue sert l'« À faire » de la fin de la relation à noter. Un index partiel (societe_id, date du choix) sert son rappel de chaque année.
- **T1-22.** La note de la fin de la relation, le choix « La relation continue hors de PILIQI » et la note du refus de la mission ont chacun leur jeton et s'inscrivent au seul journal du cabinet (`demandes-repetees.md` l. 23). La société ne lit que la fin du lien, jamais son motif. W30-9 ajoute le CMF, L. 561-18, pas encore relu. Test : le motif n'est jamais montré à la société (journal d'audit, message, « À faire »).
- **T1-23.** Une puce « Verrous du départ » est ajoutée :
  - la naissance d'un lien verrouille en partage la société du cabinet, après la société cliente (`cabinets.md` l. 42), et relit que le cabinet est actif ;
  - « Quitter PILIQI », son annulation et la tâche du départ la verrouillent en écriture ;
  - chaque lien finit dans sa propre transaction, dans l'ordre de toute fin d'un lien.

  Paires de concurrence ajoutées : départ et naissance d'un lien, deux « Depuis un dossier » du même dossier, fin du lien et correction du SIREN, fin du lien et écriture de production, deux notes de la même répartition. Gestes en navigateur ajoutés : « Reprendre l'identité du dossier », les deux choix de la fin de la relation et leur rappel, le refus de la mission, la note de la répartition depuis sa facture ou son reçu d'acompte.
- **T1-24.** L'e-mail de l'invitation, ou la page d'information à laquelle il renvoie, donne au nom du cabinet toutes les informations de l'art. 14, § 1 et 2, du RGPD :
  - l'identité et les coordonnées du cabinet, et de son délégué s'il en a un ;
  - la finalité et la base juridique, et ses intérêts légitimes quand ils en sont la base ;
  - les catégories de données et leurs destinataires, dont PILIQI ;
  - la durée de conservation ;
  - les droits de la personne, dont la réclamation auprès de la CNIL ;
  - la source des données.

  Les citations de la règle et de W30-12 deviennent « 14, § 1 et 2, et § 3, b ».
- **T1-25.** Chaque client est prévenu dès la confirmation, avec la date d'effet, puis si le départ s'annule, puis au jour d'effet. C'est dit dans `cabinets-suite.md`, `isolation-cabinets.md` l. 81 et la fin de `nouveau-piliqi.md`.
- **T1-26.** Voir la première partie.
- **T1-27.** W30-9 ajoute le décret n° 2012-432, art. 151. QW30-10 cite l'art. 151 et le CMF, L. 561-5, et dit que l'option a laisse facturer un client lié dont l'identification n'est pas notée. Elle propose une option b qui l'exige ; l'ancienne option b devient c.
- **T1-28.** L'« À faire » redemande chaque année, à la date du choix, la fin d'une relation qui continue hors de PILIQI (`equipe-du-cabinet.md` l. 72 et 76). `conservation-et-effacements.md` l. 34 est mise en accord : relation par relation, et, au départ ou à la révocation du cabinet, faute de fin notée, la date où le lien a pris fin. La couverture laissait cette ligne ; sa ligne de couverture cite la correction.
- **T1-29.** La liste et l'e-mail du départ disent que le paiement d'une facture encore due après la date d'effet ne se note plus dans PILIQI, et que son encaissement se déclare hors de PILIQI. Le renvoi va à « Facture électronique (SUPER PDP) », « Encaissement des services », règle que relit le lot qui code le départ.
- **T1-30.** Voir la première partie. Le relevé importé ne compte pas dans la place du client : `place-des-documents.md` l. 14 exclut déjà « les relevés bancaires ».
- **T1-31.** `comptabilite.md` l. 17, par une entrée nouvelle : si le lien prend fin après la clôture, avant la remise du FEC et des comptes annuels, le cabinet les remet hors de PILIQI (décret n° 2012-432, art. 156 et 163 ; marque bornée, QW30-12). Le message du départ dit : « Vous gardez vos pièces, la comptabilité de votre société, les livrables et FEC déjà remis et les CA3 déposées pour vous ; votre cabinet vous transmet hors de PILIQI ce qu'il ne vous a pas encore remis. » W30-10 cite l'art. 163, dernier alinéa, et renvoie à cette règle.

## Questions nouvelles du tour 1

- **QW30-11.** L'invitation d'un SIREN qui s'inscrit lui-même avant de l'accepter : a) caducité, écrite ; b) conversion en demande de rattachement.
- **QW30-12.** Le FEC et les comptes d'un exercice clos non remis à la fin du lien : a) remis hors de PILIQI, écrite ; b) remise dans PILIQI après la fin du lien.
- **QW30-13.** Les libellés des crédits dans « Recettes et dépenses » : a) masqués, dès l'import et à l'affichage du partage, écrite ; b) phrase retirée.

QW30-7, QW30-8, QW30-10 et E4 sont précisées dans `questions-lot2.md`.
