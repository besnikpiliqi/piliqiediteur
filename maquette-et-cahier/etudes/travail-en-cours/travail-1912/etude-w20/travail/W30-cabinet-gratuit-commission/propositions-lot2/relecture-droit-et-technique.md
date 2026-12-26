# W30 · lot 2 · relecture adverse : droit, base, isolation, sécurité, vitesse, tests

Relecture sans correction de `proposition.json` (84 entrées, 29 fichiers), `proposition.md` et `questions-lot2.md`, contre les règles au commit 348f0bf0 de la copie `regles-w30`, `decisions-de-claude.md` et la décision de l'éditeur du 23/12 (cabinet gratuit, seulement ses clients liés). `plan-lot2.json` n'a été consulté que sur des points précis, sans être relu en entier.

**Verdict : quatre défauts bloquants et vingt-deux non bloquants.**

- Les « avant », les tailles, les fichiers nouveaux et les renvois mécaniques sont justes.
- Les défauts sont de fond : deux trous dans la garde « client lié », une contradiction du lot avec lui-même sur l'invitation, et la vigilance d'un dossier relié qui s'efface trop tôt.

## Méthode

1. **Contrôle de chaque entrée.**
   - Chaque entrée a été appliquée à `git show 348f0bf0:<fichier>` par un script à part (`scratchpad/verif_lot2.py`).
   - Chaque « avant » est exactement la ligne visée.
   - Chaque fichier reste sous 40 000 caractères, comme le dit le tableau de `proposition.md` :

     | Fichier | Caractères |
     |---|---|
     | cabinets.md | 39 950 (marge de 50) |
     | abonnements.md | 38 412 |
     | abonnements-formules.md | 37 519 |
     | facture-electronique.md | 36 214 |
     | ecrans.md | 35 662 |
     | isolation-cabinets.md | 32 580 |
     | equipe-du-cabinet.md | 29 432 |
     | CLAUDE.md | 24 187 |
     | cabinets-suite.md | 13 288 |
     | lois-a-relire-suite.md | 7 801 |
     | tables-de-la-base-suite.md | 7 035 |

2. **Texte fusionné.**
   - Les 84 entrées ont été appliquées à une copie des règles (`scratchpad/relecture-lot2-fusion/regles`).
   - Chaque défaut a été vérifié sur ce texte fusionné, pour qu'une autre ligne du lot ne le règle pas déjà.
   - Les numéros de ligne sont ceux du texte fusionné. Pour un fichier qui existait déjà, ce sont aussi ceux de 348f0bf0, puisqu'aucune ligne n'est ajoutée au milieu.
3. **Sources.** Les sources de droit ont été relues sur leur texte officiel (liste à la fin). Aucun test n'a été lancé. Rien n'a été écrit hors de ce dossier.

## Ce qui est juste

- **Fichiers nouveaux** (`cabinets-suite.md`, `tables-de-la-base-suite.md`) :
  - chacun a sa clé `paths`, sa phrase d'en-tête de « suite » et sa ligne dans le tableau de `CLAUDE.md` ;
  - aucune ligne n'est ajoutée au milieu d'un fichier ;
  - `lois-a-relire.md` ne reçoit rien : W30-9 à W30-12 vont dans `lois-a-relire-suite.md`.
- **Contenu interdit absent** : aucun code d'étude (K, C, E, PO, N), aucune adresse e-mail, aucun identifiant de modèle. Aucun prix n'est écrit : « [prix] » est lu à l'affichage.
- **Questions** : QW30-6 à QW30-10 sont nouvelles ; E1, E3 et E4 gardent leur code.
- **Décisions de l'éditeur suivies** :
  - aucun dossier, aucune fiche, aucune facture pour un client hors de PILIQI ;
  - deux états du dossier ;
  - dépôts du cabinet comptés dans la place du client.
- **Isolation** :
  - ic39 : état du lien relu sous verrou partagé ;
  - ic40 : lectures par établissement, sur index ;
  - ic77 : causes de fin qui touchent la société ;
  - ic78 : copie avec les pièces de la société ;
  - ic81 : départ ;
  - af28 du lot 1 est bien remplacé ;
  - K1 : la résiliation met fin au lien, la déclaration continue en lecture.
- **Demandes répétées** : jetons et journal d'audit pour la note de répartition, l'avoir d'acompte de la part rendue, « Quitter PILIQI » et son annulation, le rattachement du foyer et le dépôt de la lettre papier. Deux gestes manquent (voir N12).
- **Citations exactes** :
  - décret n° 2012-432, art. 156, 157, 158 et 168, et art. 163, dernier alinéa (texte exact, mais fondement faible : voir N17) ;
  - CMF, L. 561-5, L. 561-8 et L. 561-12 ;
  - C. com., L. 123-22 ;
  - C. civ., art. 1302 à 1302-3 et 1352 à 1352-9 ;
  - RGPD, art. 5, 17 et 28, § 3, g.

## Défauts bloquants

### B1 · Une facture brouillon faite pendant le lien s'émet après sa fin

- **Où** : `tables-de-la-base-suite.md`, l. 15 (garde) ; `cabinets-suite.md`, l. 18 et 20 ; `production-comptable-du-cabinet.md`, l. 42.
- **Preuve** :
  - la garde ne vise que la naissance : elle « refuse […] toute nouvelle facture, facture d'acompte ou reçu d'acompte » ;
  - or `documents-de-vente.md`, l. 25 dit : « Une facture brouillon n'a pas de numéro : elle est numérotée à son émission. Un brouillon se modifie […]. » L'émission change une ligne qui existe déjà : ce n'est pas une naissance ;
  - le test de concurrence de `cabinets-suite.md`, l. 62 nomme bien « fin du lien et émission d'une facture », mais ni la garde ni le déclencheur ne couvrent l'émission d'un brouillon. Le test ne passerait qu'en codant ce que la règle ne dit pas.
- **Effet** : un brouillon fait la veille de la fin du lien s'émet le lendemain. On a une facture après la fin du lien, contre la décision de l'éditeur (`production-comptable-du-cabinet.md`, l. 42 : « aucune facture après la fin du lien ») et contre E1 dans sa version stricte.
- **Correction** :
  1. La garde (règle et déclencheur) vise aussi l'émission de la facture, de la facture d'acompte et du reçu d'acompte : le passage de brouillon à émise et l'attribution du numéro, pas seulement l'insertion.
  2. Dire ce que deviennent les brouillons du dossier à la fin du lien. Soit ils restent et peuvent seulement se supprimer, sans jamais s'émettre ; soit ils s'effacent dans la transaction de la fin.
  3. Tests :
     - brouillon fait pendant le lien, émission refusée après la fin, avec le message de la garde ;
     - concurrence entre la fin du lien et l'émission d'un brouillon qui existe déjà.

### B2 · La fiche d'un client lié se modifie à la main et sert à facturer un client hors de PILIQI

- **Où** : `cabinets.md`, l. 26 et 27 ; `cabinets-suite.md`, l. 18 ; `tables-de-la-base-suite.md`, l. 14.
- **Preuve** :
  - la fiche naît « Depuis un dossier », avec l'identité légale du client ;
  - mais aucune règle ne fige sa dénomination, son SIREN, son adresse ni sa référence au dossier ;
  - `catalogue.md`, l. 28 : modifier un client suit la case « Clients : modifier » ;
  - le déclencheur ne contrôle que `dossier_id IS NOT NULL` et le lien du dossier.
- **Effet** : un membre qui a « Clients : modifier » renomme la fiche d'un client lié et change son SIREN et son adresse. Il facture alors un tiers hors de PILIQI au travers d'un dossier lié. La décision de l'éditeur est contournée sans que la base le voie.
- **Correction** :
  1. Dans un établissement d'un cabinet, la dénomination, le SIREN et l'adresse de facturation de la fiche ne se saisissent jamais. Seul « Reprendre l'identité du dossier » les change.
  2. `dossier_id` ne change jamais après la naissance de la fiche.
  3. Un déclencheur nommé :
     - refuse toute mise à jour de `dossier_id` ;
     - à la naissance de la fiche et à tout changement de ses colonnes d'identité, refuse un SIREN qui n'est pas celui de son dossier.
  4. La correction du SIREN par la procédure de l'éditeur (`tables-de-la-base-suite.md`, l. 18) recopie le SIREN dans les fiches du dossier lié, dans la même transaction. Sinon le dossier et sa fiche divergent.
  5. Tests :
     - modification refusée, même par une requête forgée ;
     - SIREN différent refusé ;
     - « Reprendre » permis ;
     - correction du SIREN recopiée dans les fiches.

### B3 · L'invitation qui devient une demande de rattachement contredit ce que le lot écrit ailleurs

- **Où** : `cabinets-suite.md`, l. 29 (nouvelle, C19 option a). Elle contredit :
  - `equipe-du-cabinet.md`, l. 60, réécrite par ce même lot ;
  - `isolation-et-lectures.md`, l. 83.
- **Preuves** :
  - l. 29 nouvelle : « Une invitation ouverte d'un SIREN qui s'inscrit lui-même avant de l'accepter devient, à la validation de la société, une demande de rattachement, comme si le SIREN était inscrit à l'envoi ».
  - `equipe-du-cabinet.md`, l. 60, réécrite par le lot. Sa partie « le reste » est une décision de l'éditeur : « Seul l'envoi d'une invitation par « Inviter un client » apprend au cabinet que le SIREN est inscrit, l'invitation devenant alors une demande de rattachement ».
  - `isolation-et-lectures.md`, l. 83 dit de même : le cabinet n'apprend l'autre inscription que « seulement à l'envoi par « Inviter un client » ».
  - Conséquence : si le cabinet voit son invitation devenir une demande, il apprend l'inscription à un autre moment que l'envoi. Le lot se contredit lui-même, sur un point tranché par l'éditeur.
  - Aucune lecture ni écriture hors portée n'est ajoutée pour cette conversion. Pourtant, la validation de la société devrait écrire `client_societe_id` dans une ligne du cabinet. `isolation-cabinets.md`, l. 65 ne permet à ce moment que de rendre caduques « les invitations ouvertes d'autres cabinets ». Une invitation caduque se montre « Close », sans la raison (`cabinets.md`, l. 46). C'est un mécanisme qui ne révèle rien, que la l. 29 n'utilise pas.
- **Correction** :
  1. Soumettre le choix à l'éditeur (QW30-11), puisque la l. 60 vient de lui.
  2. Si la conversion n'est pas retenue : rendre l'invitation caduque, montrée « Close » sans la raison, et retirer la l. 29.
  3. Si la conversion est retenue :
     - ajouter à `isolation-cabinets.md` l'écriture hors portée, limitée à l'identifiant de l'invitation et au `client_societe_id`, faite depuis le contexte de la société validée ;
     - dire que le cabinet voit sa ligne inchangée jusqu'à la réponse de la société ;
     - mettre d'accord la l. 60 et la l. 83.
  4. Tests :
     - la conversion ;
     - l'isolation : le cabinet n'apprend rien avant la réponse ;
     - la concurrence entre la validation de la société et le retrait de l'invitation.

### B4 · La vigilance refaite d'un dossier relié s'efface cinq ans après l'ancienne fin de la relation

- **Où** :
  - `equipe-du-cabinet.md`, l. 61 (dossier relié, « l'identification du client se refaisant ») et l. 76 (date de fin de la relation, notée dans le dossier) ;
  - `conservation-et-effacements.md`, l. 34 (effacement « cinq ans après la fin de la relation […], notée dans le dossier »).
- **Preuve** : la date de fin de la relation est une note du dossier, et la purge efface la vigilance du dossier cinq ans après elle. À la reliaison, rien n'efface ni ne remplace cette date.
- **Effet** : prenons un client parti en 2027, la fin notée, puis relié en 2029. Son identification refaite en 2029 s'efface en 2032, alors que la relation est en cours. C'est contraire au CMF, L. 561-12 : conservation « pendant cinq ans à compter de la clôture de leurs comptes ou de la cessation de leurs relations ». La perte d'une donnée imposée par la loi ne se rattrape pas.
- **Correction** :
  1. Chaque élément de vigilance porte le lien, c'est-à-dire la relation, qu'il sert. La date de fin se note par relation.
  2. La purge n'efface que la vigilance d'une relation finie depuis cinq ans.
  3. À la reliaison, la nouvelle relation n'a pas de date de fin.
  4. Tests :
     - vigilance d'une relation reliée gardée après l'ancienne échéance ;
     - vigilance de l'ancienne relation effacée à son terme.

## Défauts non bloquants

### Base et sécurité

**N1 · Garde écrite en négatif, sans fonction de verrou.**
- `tables-de-la-base-suite.md`, l. 15 : « refuse […] dont le dossier a un lien qui a pris fin, en relisant la ligne du lien sous verrou partagé ».
- Or `tables-de-la-base.md` (l. 141, 165 à 167) dit que verrouiller une ligne d'une autre portée passe par une fonction faite pour cela, avec les politiques du rôle des migrations. Sans elles, PostgreSQL ne verrouille ni ne rend aucune ligne, sans erreur. Une garde écrite en négatif laisse alors passer.
- Correction :
  - écrire en positif : « exige un lien actif, rendu verrouillé par la fonction de verrou du lien ; aucune ligne rendue vaut refus » ;
  - nommer cette fonction ;
  - test : sans la politique, la garde refuse.

**N2 · Cabinet non vérifié ou inactif dont les liens durent.**
- `cabinets.md`, l. 33 : après une correction du SIREN, « ses liens restent, sans aucun accès ».
- `cabinets.md`, l. 35 : il ne fait plus, sur ses factures, que les gestes permis une fois le lien fini.
- La garde de la base ne contrôle que la fin du lien.
- Correction :
  - dire que la relecture du serveur (`cabinets-suite.md`, l. 20) exige aussi un cabinet actif et vérifié ;
  - test : facture refusée au cabinet dont le SIREN est corrigé, son lien encore actif.

**N3 · Fiche client et client comptoir.**
- La contrainte « (type_societe = 'cabinet') = (dossier_id IS NOT NULL) » (`tables-de-la-base-suite.md`, l. 14) interdit toute fiche sans dossier dans un établissement d'un cabinet.
- Le code actuel crée un client comptoir à la création de chaque établissement (`CreerEtablissementAction`).
- Correction : dire qu'un établissement d'un cabinet, qui n'a pas de caisse, n'a pas de client comptoir ; tester la création d'un établissement de cabinet.

**N4 · « Montant à régler » et concurrence.**
- `tables-de-la-base-suite.md`, l. 22 : la colonne se tient dans la transaction de la fin du lien, de la note, de l'avoir, de l'imputation et du remboursement.
- Mais ces gestes, permis une fois le lien fini, ne verrouillent ni le lien ni le dossier. Une imputation qui commence avant la fin et finit après laisse un montant faux jusqu'au contrôle de la nuit.
- Correction :
  - chaque geste qui change la colonne verrouille la ligne du dossier en écriture, et la fin du lien aussi ;
  - la colonne change par incrément, jamais recalculée sur une lecture ancienne ;
  - tests du groupe `concurrence` : fin du lien et imputation, fin du lien et avoir ;
  - nommer ce contrôle de la nuit dans la liste des contrôles des tables de totaux.

**N5 · Table de la répartition.**
- `tables-de-la-base-suite.md`, l. 21 ne dit pas :
  - qu'elle est en ajout seul : le rôle de PILIQI n'y a que `SELECT` et `INSERT`, ni `UPDATE` ni `DELETE` ;
  - qu'elle utilise `BelongsToEtablissement`, a sa sécurité au niveau des lignes (RLS) et est contrôlée par `app:verifier-isolation` ;
  - qu'une « provision non imputée » est un acompte encaissé.
- Une facture d'acompte encore impayée à la fin du lien ne se « rend » pas : elle s'annule par un avoir d'acompte. Le dire et le tester.

**N6 · Le déclencheur du dossier au lien terminé refuserait « Effacer maintenant ».**
- `tables-de-la-base-suite.md`, l. 16 n'excepte que « les effacements à leur terme ».
- Or `donnees-personnelles.md`, l. 49 et `cabinets-suite.md`, l. 51 ouvrent « Effacer maintenant » à un cabinet parti, avant ces termes.
- Correction : ajouter à l'exception l'effacement demandé par « Effacer maintenant », fait par la fonction du rôle des migrations, avec son test.

**N7 · Établissement de facturation exigé dès la naissance.**
- `tables-de-la-base-suite.md`, l. 17 l'exige.
- `equipe-du-cabinet.md`, l. 63, au rattachement d'une déclaration, prend « le siège du cabinet s'il est ouvert, sinon le plus ancien de ses établissements ouverts ». Rien n'est dit quand aucun n'est ouvert.
- Pourtant, `cabinets.md`, l. 35 garde actif un cabinet sans établissement ouvert. La contrainte ferait échouer la tâche.
- Correction : dire que le rattachement attend, avec un « À faire » du propriétaire, ou qu'il prend le dernier établissement fermé ; tester ce cas.

**N8 · Dossier relié : montant à régler et répartition.**
- `equipe-du-cabinet.md`, l. 61 ne dit pas ce que deviennent, à la reliaison, le montant à régler et l'« À faire ».
- La note de répartition est refusée dès que le lien du dossier n'a pas pris fin (`tables-de-la-base-suite.md`, l. 21).
- Correction :
  - à la reliaison, la répartition encore à noter se règle par imputation ou par avoir ;
  - la colonne se remet au juste montant ;
  - tests de ces deux points.

### Isolation et vitesse

**N9 · Index de la correction du SIREN.**
- `tables-de-la-base-suite.md`, l. 18 lit les dossiers « sur l'index partiel (client_societe_id) des dossiers liés », qui n'est pas mené par la société.
- `tables-de-la-base.md`, l. 99 exige un index mené par la société, sauf les exceptions nommées.
- Correction, au choix :
  - nommer cet index comme exception (tâche qui parcourt toutes les sociétés, lue par sa seule fonction) ;
  - ou trouver les liens par `liens_cabinet`, puis chaque dossier par (cabinet, lien).

**N10 · Liste de « Quitter PILIQI ».**
- `tables-de-la-base-suite.md`, l. 23 lit « les acomptes au reste non imputé ».
- Or la part gardée reste pour toujours sur l'acompte (`production-comptable-du-cabinet.md`, l. 42). La liste et l'index partiel grossissent donc avec des acomptes déjà réglés.
- Correction : l'index partiel exclut les acomptes dont la répartition est notée, ou la liste les montre à part.

**N11 · « À faire » de la fin de la relation à noter : aucun index nommé.**
- Correction : le nommer, par exemple un index partiel (societe_id) des dossiers au lien terminé sans date de fin notée.

**N12 · Refus de la mission et note de la fin de la relation.**
- Le refus de la mission met fin au lien, et la fin s'inscrit au journal d'audit des deux sociétés (`cabinets.md`, l. 68).
- Correction :
  - la société ne lit que « le lien a pris fin », jamais le motif ;
  - ajouter à W30-9 le CMF, L. 561-18 (interdiction de divulguer), non relu ici ;
  - test : le motif n'apparaît jamais du côté de la société.
- `demandes-repetees.md`, l. 23 ne nomme ni la note du refus de la mission ni la note de la fin de la relation. Correction : les ajouter, chacune avec son jeton et son entrée au journal d'audit du cabinet.

### Concurrence et tests

**N13 · Paires de concurrence manquantes (`cabinets-suite.md`, l. 62).**
- Départ du cabinet et naissance d'un lien (acceptation d'une invitation, rattachement, ajout de « Votre comptable » sur une invitation « En attente »). La naissance d'un lien verrouille en partage la ligne de la société du cabinet et vérifie de nouveau que le cabinet est actif ; le départ la verrouille en écriture.
- Deux « Depuis un dossier » du même dossier dans le même établissement : l'unicité doit tenir, à tester.
- Correction du SIREN et fin du lien.
- Écriture de production du dossier et fin du lien.
- Deux notes de la même répartition.

**N14 · Gestes en navigateur à ajouter.**
- « Reprendre l'identité du dossier ».
- Les deux choix de l'« À faire » de la fin de la relation.
- La note du refus de la mission.
- La note de la répartition depuis la facture d'acompte.

### Droit

**N15 · RGPD, art. 14 : e-mail de l'invitation.**
- `donnees-personnelles.md`, l. 66 ne fait dire à l'e-mail que l'identité du cabinet, ses coordonnées, la finalité, la durée et les droits. L'art. 14 demande aussi :
  - la base juridique (§ 1, c) ;
  - les catégories de données (§ 1, d) ;
  - les destinataires, dont PILIQI comme sous-traitant (§ 1, e) ;
  - les intérêts légitimes, s'il y a lieu (§ 2, b) ;
  - le droit d'introduire une réclamation auprès d'une autorité de contrôle (§ 2, e) ;
  - la source de l'adresse (§ 2, f).
- Une information en deux niveaux est possible. Mais la règle doit dire que le second niveau donne tout cela, et au nom du cabinet, responsable du traitement.
- Correction : compléter la phrase, puis les citations de la l. 66 et de W30-12 (« 14, § 1 et 2 »).

**N16 · Départ et décret n° 2012-432, art. 156.**
- `cabinets-suite.md`, l. 50 : les clients ne sont prévenus qu'au jour d'effet, même quand la date a été choisie des semaines avant.
- L'art. 156 demande, en cas d'interruption, de s'efforcer de ne pas porter préjudice au client.
- Correction : prévenir chaque client dès la confirmation, avec la date d'effet, puis au jour d'effet ; le prévenir de nouveau si le départ est annulé.

**N17 · Art. 163, dernier alinéa, cité pour « Effacer maintenant ».**
- `cabinets-suite.md`, l. 51 cite ce texte : « Le prédécesseur favorise, avec l'accord du client ou adhérent, la transmission du dossier ». Il vise la transmission au successeur, pas l'attente des copies avant un effacement.
- Le fondement exact est le RGPD, art. 28, § 3, g.
- Correction : garder l'art. 163 seulement comme appui, ou le retirer.

**N18 · QW30-10 : facture tapée sans lettre signée dans PILIQI.**
- W30-9 cite déjà le CMF, L. 561-5, mais pas le décret n° 2012-432, art. 151 (contrat écrit).
- La question QW30-10 ne cite ni l'un ni l'autre.
- Correction :
  - ajouter l'art. 151 à W30-9 ;
  - dire à l'éditeur, dans la question, que l'option a laisse facturer un client lié dont l'identification n'est pas notée dans PILIQI ;
  - proposer en option b une facture tapée qui exige l'identification notée.

**N19 · Vigilance « La relation continue hors de PILIQI ».**
- `equipe-du-cabinet.md`, l. 76 : les cinq ans ne partent jamais tant que personne ne note la fin, alors que le dossier n'est plus suivi dans PILIQI (RGPD, art. 5, § 1, e).
- Correction :
  - un rappel annuel dans l'« À faire » du propriétaire ;
  - mettre `conservation-et-effacements.md`, l. 34, qui dit encore « notée dans le dossier », en accord avec la date de fin du lien au départ ou à la révocation.

**N20 · Encaissements après le départ.**
- Après le départ, la société du cabinet est en lecture seule : le paiement d'une facture de prestation encore due ne se note plus.
- Or `facture-electronique.md`, l. 52 à 54 fait du statut « Encaissée » la donnée de paiement à transmettre pour une prestation.
- Correction :
  - le dire dans la liste et dans l'e-mail du départ : « les encaissements à venir se déclarent hors de PILIQI » ;
  - le lot qui le code relit la règle de l'e-reporting.

**N21 · BNC : relevé importé.**
- `production-comptable-du-cabinet.md`, l. 27 ajoute « un relevé importé dans le dossier » et garde « PILIQI n'y reçoit jamais l'identité d'un patient ni d'un client du professionnel ».
- Or les libellés de banque portent le nom de celui qui paie.
- Correction :
  - dire que les libellés des crédits importés sont masqués à l'import, ou retirer la phrase ;
  - dire si l'import compte dans la place du client.

**N22 · « Tenue par mon cabinet » d'un exercice clos dont le FEC n'est pas remis à la fin du lien.**
- `comptabilite.md`, l. 17 règle seulement la fin du lien avant la clôture : la société reprend tout l'exercice dans PILIQI.
- Pour un exercice clos dont le FEC et les comptes ne sont pas encore remis, le déclencheur du dossier au lien terminé (`tables-de-la-base-suite.md`, l. 16) bloque la remise. Le message du départ (`cabinets-suite.md`, l. 50) promet pourtant « votre comptabilité tenue dans PILIQI ».
- Correction :
  - permettre la remise des livrables d'un exercice clos après la fin du lien, ou dire que le cabinet les transmet hors de PILIQI (décret n° 2012-432, art. 156 et 163) ;
  - ajuster le message du départ.

### Points à montrer, sans défaut

- **LPF, L. 102 B** : la version qui entre en vigueur le 01/01/2027 existe dans l'archive LEGI et n'a pas été lue. W30-11 le dit déjà, et les dix ans de L. 123-22 l'emportent.
- **E1, version stricte** : la question devrait dire à l'éditeur qu'après la fin du lien, une facture fausse s'annule par un avoir mais ne se réémet pas dans PILIQI.
- **`cabinets.md`, l. 101** (« dès qu'il note le paiement d'un particulier ») : devenu théorique, puisque seules des sociétés sont liées ; inoffensif.

## Sources relues

- **Décret n° 2012-432** :
  - art. 151, 155, 156, 157, 159, 160, 163 et 168 : recueil officiel « Réglementation de l'expertise comptable » de l'Ordre (mars 2024) et archive LEGI de la DILA ;
  - art. 158 : relu seulement dans le recueil de l'Ordre, pas dans l'extrait LEGI.
- **Archive LEGI de la DILA**, version en vigueur au 24/12/2026 :
  - CMF, L. 561-2, L. 561-5, L. 561-8 et L. 561-12 ;
  - C. com., L. 123-22 ;
  - LPF, L. 102 B ;
  - C. civ., art. 1302 à 1302-3, 1352 à 1352-9 et 2224.
- **RGPD**, texte officiel français : art. 5, 14, 17 et 28.
- **Non relus** : CMF, L. 561-18, et LPF, L. 102 B dans sa version du 01/01/2027. Légifrance a refusé l'accès (403) et EUR-Lex n'a pas répondu.
