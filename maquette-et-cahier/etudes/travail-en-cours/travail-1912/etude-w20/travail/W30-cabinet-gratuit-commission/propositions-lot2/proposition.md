# W30 · lot 2 · proposition de règles : le cabinet seulement avec ses clients liés, la fin du lien et le départ d'un cabinet

## Le sens du lot

1. Un cabinet d'expertise comptable ne travaille et ne facture dans PILIQI qu'avec ses clients liés : aucun dossier, aucune fiche client, aucune facture ni provision ne naît pour un client hors de PILIQI, que le cabinet gère et facture ailleurs. Le « dossier non lié » disparaît de toutes les règles où il se disait.
2. Un dossier n'a plus que deux états, « lié » et « au lien terminé ». Il naît seulement dans la transaction d'un lien (invitation acceptée avec « Votre comptable », demande acceptée, rattachement d'une déclaration), jamais à la main ; l'ancien dossier du même SIREN est relié et redevient « lié ». Le foyer fiscal d'un dirigeant se rattache au dossier d'un client lié et suit son lien.
3. Le cabinet invite par « Inviter un client » : SIREN, adresse e-mail, établissement de facturation, établissements et activités lus au seul répertoire Sirene, sans téléphone ni dossier. La page de l'invitation dit au client que le cabinet a PILIQI gratuit, hors la commission de ses propres paiements en ligne, que son abonnement permet au cabinet de suivre son dossier sans frais pour lui, et ce que coûte « Votre comptable », chaque prix lu au moment de l'affichage.
4. Garde « client lié » : dans un établissement du cabinet, une fiche client ne naît que « Depuis un dossier » lié, sans saisie à la main ni import, et toute facture, à sa naissance comme à son émission, exige la fiche d'un dossier dont le lien n'a pas pris fin ; l'identité de cette fiche ne se saisit jamais. Le serveur la relit sous verrou, avec un cabinet actif et vérifié, la base la garantit, et le refus dit toujours la même phrase, sans rien révéler.
5. Le cabinet facture ses honoraires à ses seuls clients liés. Une facture tapée (débours, travail ponctuel) se fait sans lettre de mission signée dans PILIQI ; « Honoraires à facturer » et la provision demandent la lettre signée des deux côtés dans PILIQI. Une lettre papier se signe de nouveau dans « Mon cabinet » et se dépose comme pièce, sans valoir signature.
6. Un lien prend fin aussi par la résiliation de la société cliente, la résolution de son contrat pour impayé, la fin de son abonnement par l'éditeur, la clôture de son inscription, le refus de la mission et le départ du cabinet, chacun le jour où il prend effet. La suspension du client garde le lien ; la déclaration d'un expert-comptable hors de PILIQI continue en lecture dans une société résiliée.
7. À la fin du lien, le dossier passe « au lien terminé », en lecture seule, gardé dix ans, et aucune facture ne naît ni ne s'émet plus, un brouillon se supprimant seulement (version stricte, question E1). Les factures déjà émises restent corrigeables par avoir, payables et relançables. La provision non imputée (la part encaissée d'un acompte) se répartit, notée une fois : la part rendue par un avoir d'acompte, la part gardée pour le travail d'avant la fin, facturé hors de PILIQI ; un « À faire » suit ce qui reste jusqu'au solde. Une facture d'acompte impayée s'annule par un avoir d'acompte.
8. La fin de la relation se note en deux choix (« La relation a pris fin le JJ/MM/AAAA » ou « La relation continue hors de PILIQI ») ; la vigilance anti-blanchiment se range par relation, une par lien, et chacune se garde cinq ans après sa fin ou après le refus de la mission ; « La relation continue hors de PILIQI » se redemande chaque année. La copie des échanges remise au client porte aussi les pièces que ses comptes y avaient jointes.
9. Un cabinet quitte PILIQI par « Quitter PILIQI », qui remplace pour lui « Résilier » : il voit ce qui reste à régler, ses liens durent jusqu'à la date d'effet, puis finissent tous ; chaque client est prévenu dès la confirmation, si le départ s'annule et au jour d'effet. Sa société passe en lecture seule, l'encaissement d'une facture encore due se déclarant ensuite hors de PILIQI, son export porte la vigilance de chaque dossier, et « Effacer maintenant » attend que chaque client ait reçu sa copie.
10. Deux fichiers naissent, `cabinets-suite.md` et `tables-de-la-base-suite.md`, `cabinets.md` et `tables-de-la-base.md` étant pleins ; quatre lois à relire (W30-9 à W30-12) vont dans `lois-a-relire-suite.md` ; chaque écran de ces règles attend son image acceptée.

## Comment lire ce document

- **89 entrées sur 31 fichiers.**
  - 78 lignes remplacées sur place, dont deux lignes du tableau de `CLAUDE.md` (l. 38 et 48) qui restent telles quelles et reçoivent, juste après elles, la ligne d'un fichier nouveau.
  - 9 lignes ajoutées à la fin d'un fichier : cinq dans `lois-a-relire-suite.md` (un titre et W30-9 à W30-12), deux dans `donnees-personnelles.md` (un titre et « Clients d'un cabinet »), une dans `production-comptable-du-cabinet.md` (« Fin du lien et honoraires ») et une dans `nouveau-piliqi.md` (écrans en attente d'image).
  - 2 fichiers nouveaux : `cabinets-suite.md` et `tables-de-la-base-suite.md`.
  - Parmi les lignes remplacées, 3 sont des entrées ajoutées par les corrections du tour 1, hors plan (voir « Corrections du tour 1 »), 1 par la correction du tour 6 (`isolation-et-lectures.md` l. 51, voir « Corrections du tour 6 ») et 1 par la correction du tour 7 (`isolation-cabinets.md` l. 44, voir « Corrections du tour 7 »).
  - Aucune ligne n'est retirée ni ajoutée au milieu d'un fichier de `.claude/rules/` : chaque ligne « à retirer » est remplacée sur place par la règle qui la remplace.
- **Source.** Le fichier exact est `proposition.json`, dans le même dossier. Chaque « avant » y est la ligne de la copie des règles au commit `348f0bf0` (lot 1 de W30 compris), mot pour mot. Rien n'est encore écrit dans le dépôt.
- **Contrôle.** `python3 -I outils/controle.py proposition.json`, sans option de groupe, répond :

  ```
  AUCUNE ERREUR
  ```

  Il vérifie notamment chaque « avant », les tailles (toutes sous 40 000 caractères), qu'il ne reste ni dossier non lié, ni « Inviter sur PILIQI », ni « Nouveau dossier », ni lettre « signée hors de PILIQI », ni « Je vends moi-même », ni « trois mois offerts », ni lien qui continue dans une société résiliée, ni foyer fiscal tenu à part ; les marques, les dates, les codes de l'étude et les citations de l'éditeur ; chaque renvoi ; les lignes du tableau de `CLAUDE.md` des deux fichiers nouveaux.
- **Fusion des deux groupes.**
  - Le groupe G1 (cabinets et leur suite, invitation, fin du lien et départ, isolation, abonnements, inscription, tables de la base, `CLAUDE.md`, lois à relire) apporte 41 entrées. Le groupe G2 (équipe et dossiers, production, missions, échanges, conservation, données personnelles, place des documents, catalogue, paiements, documents de vente, demandes répétées, e-mails, facture électronique, déclaration de TVA, méthodes, tableau de bord, écrans, nouveau PILIQI) en apporte 43.
  - Les deux groupes ne touchent aucun fichier commun : aucune ligne n'avait deux entrées. Les entrées gardent l'ordre de leur groupe ; les deux lignes de fin de `donnees-personnelles.md` restent dans l'ordre titre, puis règle.
  - Quatre points où les besoins des deux groupes se rejoignent sont réglés dans les lignes qu'ils touchent. La raison de chaque ligne touchée le dit (« À la fusion : … ») :
    1. **Crédit après la fin du lien.** `equipe-du-cabinet.md` l. 72 (G2) ne permettait que le remboursement noté du crédit de la provision. `cabinets-suite.md`, `tables-de-la-base-suite.md` (G1) et « Fin du lien et honoraires » (G2) permettent l'imputation et le remboursement noté de tout crédit. La ligne 72 dit maintenant les deux.
    2. **Vigilance au départ ou à la révocation du cabinet.** La fin de la relation se note dans le dossier (`equipe-du-cabinet.md` l. 76, G2). Or le départ et la révocation mettent la société du cabinet en lecture seule au jour où ses liens finissent (G1 et G2) : personne ne pouvait plus la noter, et l'effacement de la vigilance par PILIQI « à son terme » (QW30-8) n'avait pas de date. `cabinets-suite.md` (« Départ d'un cabinet ») dit maintenant que la date de la fin du lien en tient lieu pour PILIQI ; la ligne 76 y renvoie ; l'option a de QW30-8 le dit aussi dans `questions-lot2.md` (copie d'avant dans `avant-fusion/`). `conservation-et-effacements.md` l. 34, qui donne l'échéance de cet effacement, restait telle quelle à la fusion ; le tour 1 la met en accord : relation par relation, et la date de la fin du lien faute de fin notée.
    3. **Radiation de l'Ordre.** « Fin du lien et honoraires » (G2) ne met en lecture seule que la société d'un cabinet parti ou révoqué. Chez un cabinet radié, l'« À faire » de la provision ou du crédit naît donc. `cabinets-suite.md` dit que les gestes qui le ferment lui restent permis dans ses établissements. `cabinets.md` l. 35, qui ne laissait au cabinet qui n'est pas actif ou pas vérifié que la fin de ses liens et le retrait de ses invitations, ajoute « et faire sur ses factures les gestes permis le lien fini », avec son renvoi ; le tour 1 accorde aussi la l. 31 (« hors ses factures »).
    4. **Écrans en attente d'image.** La ligne de fin de `nouveau-piliqi.md` (G2) nomme aussi l'avis du départ dans l'« À faire » du client, la note du refus de la mission, le dossier qui naît d'un lien, « Depuis un dossier » et « Effacer maintenant » d'un cabinet parti.
  - Les tests de `cabinets-suite.md` couvrent aussi les points 2 et 3.
  - Les trois points que G2 laissait à régler hors de son groupe (`notes-G2.md`) le sont : la fin de la relation au départ (point 2), la radiation (point 3), et le passage « Close » des lignes d'« Honoraires à facturer », que le déclencheur de `tables-de-la-base-suite.md` laisse déjà passer dans la transaction de la fin du lien. Aucune règle n'écrit encore les états d'une telle ligne : la contrainte de ces états nommera « Close » (voir « Tables et base », plus bas).
  - La fusion se refait par `travail/fusionner.py`, qui lit `proposition-G1.json` et `proposition-G2.json` sans les changer, et ce document par `travail/ecrire_proposition_md.py`. Les corrections du tour 1 se refont ensuite par les scripts `travail/corriger_*tour1.py` (voir `reponses-tour1.md`).
- **Couverture.** `couverture-lot2.tsv` a 988 lignes, chacune avec son point ou sa raison : 670 lignes « laissée », chacune avec sa raison, 310 lignes qui citent un ou plusieurs points du plan, 5 lignes « correction du tour 1 », 2 lignes « correction du tour 6 » et 1 ligne « correction du tour 7 ».
  - Chacun des 83 points du plan est cité et a son entrée. L'entrée en plus est le titre « Décisions de l'éditeur (suite) » de `donnees-personnelles.md` : sans lui, la règle « Clients d'un cabinet », ajoutée à la fin, se lirait dans la section des lectures permises hors portée. Le tour 1 ajoute trois entrées hors plan : `conservation-et-effacements.md` l. 34 et `comptabilite.md` l. 17, que la couverture laissait, et `vitesse-et-tables-de-totaux.md` l. 19 ; leurs lignes de couverture citent la correction. Le tour 6 en ajoute une : `isolation-et-lectures.md` l. 51, que la couverture laissait ; ses deux lignes de couverture citent la correction. Le tour 7 en ajoute une : `isolation-cabinets.md` l. 44, qu'aucune ligne de couverture ne citait ; une ligne nouvelle, « correction du tour 7 », la cite.
  - Aucune ligne « laissée » ne vise une ligne que la proposition change, et chaque ligne changée est citée par la couverture.
  - La fusion ne touche que des lignes déjà changées par le lot (`cabinets.md` l. 35, `equipe-du-cabinet.md` l. 72 et 76, `cabinets-suite.md`, la fin de `nouveau-piliqi.md`).
- **Écarts au plan.** Ceux qui sont voulus sont dits dans la raison de chaque entrée et listés dans `notes-G1.md` et `notes-G2.md`. Les principaux :
  - « Aucune nouvelle fiche ni facture sans dossier lié » (`equipe-du-cabinet.md` l. 65) et « une fiche ne naît que du dossier d'un client lié » (`catalogue.md` l. 75) portent « décision de l'éditeur » : c'est sa décision, déjà marquée ainsi dans `cabinets.md` l. 26.
  - La marque de Claude n'est posée que sur la partie nouvelle d'une ligne, pour qu'une ligne restée décision de l'éditeur ne se lise pas comme une règle de Claude.
  - `equipe-du-cabinet.md` l. 63 : pour le rattachement d'une déclaration, l'établissement de facturation est le siège du cabinet s'il est ouvert, sinon « le plus ancien de ses établissements ouverts » et, sans établissement ouvert, le dernier fermé (tour 1) ; un dossier relié dont l'établissement est fermé prend celui du nouveau lien.
  - `cabinets-suite.md` marque à part les causes nouvelles de la fin d'un lien ; la révocation de la société n'y est que rappelée, `cabinets.md` l. 95 la disant déjà.
  - `tables-de-la-base-suite.md` déclare lui-même l'index des factures encore dues et celui des acomptes au reste non imputé, par établissement, que « Vitesse et tables de totaux » n'a pas.
- **Codes cités dans les raisons.** Ils n'apparaissent jamais dans les règles, hors QW30-6 à QW30-13 et W30-9 à W30-12, qui y sont des renvois.
  - Points du plan, par fichier : `ab` abonnements, `af` abonnements-formules, `ca` catalogue, `cb` cabinets, `CL` CLAUDE.md, `co` conservation-et-effacements, `dp` donnees-personnelles, `dr` demandes-repetees, `dt` declaration-de-tva, `dv` documents-de-vente, `ek` ecrans, `em` emails-audit-fichiers, `eq` equipe-du-cabinet, `ex` echanges-cabinet-client, `fe` facture-electronique, `hc` cabinet-hors-des-etablissements, `ic` isolation-cabinets, `il` isolation-et-lectures, `iv` inscription-et-verification, `ls` lois-a-relire-suite, `me` methodes-du-cabinet, `mi` missions-du-cabinet, `np` nouveau-piliqi, `pa` paiements-et-avoirs, `pd` place-des-documents, `pr` production-comptable-du-cabinet, `td` tableau-de-bord ; `NEW-…` : fichier nouveau ; `-fin-` : ligne ajoutée à la fin.
  - K1 à K7 : options a de Claude sur la fin du lien, l'invitation, l'établissement de facturation, le départ, la fiche reliée au dossier et les honoraires après la fin (`decisions-de-claude.md`, qui prime sur les relevés).
  - Q8 à Q11 : options a de Claude sur la naissance du dossier, la fin du lien, le foyer fiscal et « déjà sur PILIQI ».
  - C1 à C23 : points de la critique de la partie cabinet ; E1, E3 et E4 : ses questions encore ouvertes (E2 relève du lot 1).
  - PO1 à PO15, N1 à N10, A1 à A55 et B1 à B13 du relevé des règles du cabinet ; A1, A2 et B1 à B13 de la critique du plan (dite « critique du plan ») ; § 2.1 à 2.9 : critique du relevé.
  - DROIT-a à DROIT-e : points de droit du plan (fin du lien et honoraires, résiliation, vigilance, départ, données personnelles).
  - T1-1 à T1-31 : défauts de la relecture du tour 1, dans l'ordre de leur liste (`reponses-tour1.md`).
  - QW30-6 à QW30-13 : questions nouvelles de ce lot, chacune avec son option a, appliquée en attendant la réponse ; QW30-1 à QW30-5 sont celles du lot 1.
  - W30-9 à W30-12 : lois à relire, dans `lois-a-relire-suite.md`.

## À signaler à l'éditeur

Les questions ouvertes sont plus bas (« Les questions »). Ces points-ci se lisent avec les règles proposées.

- **Honoraires après la fin du lien (E1).** La version stricte est écrite, conforme à votre décision : aucune facture après la fin du lien. Le cabinet facture hors de PILIQI le travail fait avant la fin et y déduit la part de la provision qu'il garde ; seule la part qui n'est pas due se rend (Code civil, art. 1302, à relire : W30-10). L'option d'une seule dernière facture, après la fin, des honoraires d'avant la fin n'est pas écrite : elle changerait votre décision.
- **Facture d'un client lié sans lettre signée dans PILIQI (QW30-10).** Une facture tapée (débours, travail ponctuel) est permise à tout client lié ; seuls « Honoraires à facturer » et la provision attendent la lettre signée des deux côtés dans PILIQI. Cette option laisse facturer un client lié dont l'identification n'est pas encore notée dans PILIQI ; l'option b l'exige (décret n° 2012-432, art. 151 ; CMF, L. 561-5).
- **Lettre de mission papier (E3).** Le client la signe de nouveau dans « Mon cabinet » ; l'ancienne se dépose comme pièce, sans valoir signature, et aucun honoraire ne se propose avant la nouvelle signature.
- **Départ d'un cabinet (E4, QW30-7, QW30-8).** « Quitter PILIQI » remplace « Résilier », avec les mêmes gardes. Ce qui reste à régler se liste sans bloquer ; jusqu'à la date d'effet, le cabinet règle tout par les gestes ordinaires ; ensuite, tant que sa société est en lecture seule, le reste se règle hors de PILIQI. Son export porte la vigilance, qu'il garde lui-même cinq ans ; dans PILIQI, faute de fin de la relation notée, la date de la fin du lien en tient lieu (fusion, point 2), de même à la révocation du cabinet ; `conservation-et-effacements.md` l. 34 le dit, relation par relation (tour 1). Chaque client est prévenu dès la confirmation, avec la date d'effet, et un client lié après la confirmation l'est à la naissance du lien ; l'encaissement d'une facture encore due après cette date se déclare hors de PILIQI.
- **Cabinet radié de l'Ordre.** Ses liens finissent, mais sa société n'est pas en lecture seule : il note la répartition de ses provisions et solde ses crédits comme tout cabinet dont un lien a pris fin ; `cabinets.md` l. 31 et 35 le disent (fusion, point 3, et tour 1).
- **Invitation d'un SIREN qui s'inscrit lui-même (QW30-11).** Elle devient caduque dès la création de la société qui prend le SIREN, avant sa validation, « Close » sans la raison, comme le disent déjà les règles. En faire une demande de rattachement apprendrait l'inscription au cabinet sans envoi : c'est l'option b.
- **Exercice clos non remis à la fin du lien (QW30-12).** Le cabinet remet hors de PILIQI le FEC et les comptes qu'il n'a pas encore remis ; la confirmation de la fin du lien ne promet que ce qui est remis, et seul le message du départ dit que le reste se règle avec le cabinet hors de PILIQI, sans rien promettre en son nom.
- **Libellés d'un relevé importé dans un dossier BNC (QW30-13).** Les libellés des crédits se masquent, dès l'import pour un relevé importé et à l'affichage pour le partage de la banque, pour que PILIQI ne montre jamais l'identité d'un patient.
- **Foyer fiscal (QW30-9).** Il se rattache au dossier d'un client lié dont le dirigeant est celui du foyer, suit son lien et passe en lecture seule à sa fin ; seul le propriétaire du cabinet le rattache à un autre dossier lié. Il n'a ni fiche ni facture.
- **Pièces de la société dans la copie des échanges (QW30-6).** La copie remise à la fin du lien les porte ; elle ne compte jamais dans la place, et les pièces de la société restent comptées par leur ligne d'envoi jusqu'à leur effacement.
- **Deux fichiers nouveaux.** `cabinets.md` aura 39 989 caractères après le lot (11 de marge) : toute nouvelle règle du cabinet ira dans `cabinets-suite.md`. `tables-de-la-base.md` (39 991) ne prend plus rien : `tables-de-la-base-suite.md` le continue.
- **Lois à relire (W30-9 à W30-12).** Code monétaire et financier (L. 561-5, L. 561-8, L. 561-12, et L. 561-18, pas encore relu), Code civil (art. 1302 à 1302-3, 1352 à 1352-9), Code de commerce (L. 123-22), livre des procédures fiscales (L. 102 B, dont la version en vigueur au 01/01/2027 n'est pas encore lue), RGPD (art. 5, 14, 17 et 28) et décret n° 2012-432 (art. 151, 156, 157, 158, 163 et 168), chacun à relire sur sa source officielle avant le lot qui le code (L47, L48, L69, L70, L80 et L83).
- **Laissé tel quel.** `isolation-cabinets.md` l. 21 garde « l'état de suspension ou de résiliation » d'une société pour une CA3 : une résiliation à venir existe tant que le lien dure. La recopie du SIREN corrigé dans le dossier lié et ses fiches s'inscrit dans `isolation-cabinets.md` l. 77, sans ligne de plus.
- **Maquette.** Le dossier BNC du Dr A. K., « non lié » dans la maquette, devient un client lié ou ses écrans passent à un autre dossier BNC lié, à la vague C. Un établissement du cabinet n'a pas de devis (`cabinets.md` l. 100) : le bouton « Nouveau devis » de son établissement s'ôte.

## Corrections du tour 1

La relecture du tour 1 a relevé 31 défauts, numérotés ici T1-1 à T1-31 dans l'ordre de sa liste. Chacun est corrigé ; aucun n'est jugé faux. `reponses-tour1.md` dit, pour chacun, ce qui est fait, et la preuve des trois points où la correction ne prend pas la forme proposée (lignes vides avant les titres, invitation d'un SIREN qui s'inscrit, choix entre deux options). La copie d'avant est dans `avant-correction-tour1/`.

| Défaut | Correction | Entrées |
|---|---|---|
| T1-1 (bloquant) | Le cabinet qui n'est pas vérifié ou pas actif garde, « hors ses factures », les gestes permis le lien fini. | `cabinets.md` l. 31 et 35 |
| T1-2 | La page de l'invitation retrouve « Votre abonnement permet à [Cabinet] de suivre votre dossier dans PILIQI sans frais pour lui. » | `cabinets-suite.md` |
| T1-3 | Marque bornée au départ, forme courte qui rend 16 caractères ; `cabinets.md` passe à 39 969. | `cabinets.md` l. 34 |
| T1-4 | La vigilance de l'ancienne relation garde son propre délai. | `equipe-du-cabinet.md` l. 61 |
| T1-5 | Gestes permis tant que la société et l'établissement de la facture ne sont pas en lecture seule ; dans un établissement fermé, le reste se règle hors de PILIQI et sort de l'« À faire ». | `cabinets-suite.md`, `equipe-du-cabinet.md` l. 72, « Fin du lien et honoraires », `tables-de-la-base-suite.md` |
| T1-6 | Chiffre de la raison corrigé ; lignes vides refusées par l'outil, laissées. | raisons |
| T1-7 (bloquant) | La garde vise aussi l'émission ; un brouillon se supprime seulement ; tests. | `cabinets-suite.md`, `tables-de-la-base-suite.md`, `equipe-du-cabinet.md` l. 72, « Fin du lien et honoraires » |
| T1-8 (bloquant) | Identité de la fiche jamais saisie, `dossier_id` immuable, déclencheur, recopie du SIREN corrigé dans les fiches ; tests. | `cabinets-suite.md`, `tables-de-la-base-suite.md`, `catalogue.md` l. 75, `isolation-cabinets.md` l. 77 |
| T1-9 (bloquant) | Caducité gardée, « Close » sans la raison ; la conversion devient l'option b de QW30-11. | `cabinets-suite.md`, `questions-lot2.md` |
| T1-10 (bloquant) | Vigilance rangée par relation, une par lien ; seule s'efface celle d'une relation finie depuis cinq ans ; table des relations, une relation sans fin notée devenant « reprise » à la reliaison ; tests. | `equipe-du-cabinet.md` l. 76, `conservation-et-effacements.md` l. 34, `tables-de-la-base-suite.md`, `cabinets-suite.md` |
| T1-11 | Garde écrite en positif, fonction de verrou du lien nommée ; test sans la politique. | `tables-de-la-base-suite.md` |
| T1-12 | Le serveur exige aussi un cabinet actif et vérifié ; test après la correction du SIREN du cabinet. | `cabinets-suite.md` |
| T1-13 | Pas de client comptoir dans un établissement d'un cabinet ; test de sa création. | `tables-de-la-base-suite.md` |
| T1-14 | Montant à régler changé par incrément ; la fin du lien, la reliaison et chaque geste sur une fiche du dossier verrouillent le dossier en écriture avant d'en lire l'état ; contrôle de nuit nommé, limité aux dossiers au lien terminé d'un cabinet qui n'est pas en lecture seule ; tests de concurrence. | `tables-de-la-base-suite.md`, `vitesse-et-tables-de-totaux.md` l. 19, `cabinets-suite.md` |
| T1-15 | Table de la répartition en ajout seul, `BelongsToEtablissement`, RLS ; facture d'acompte impayée annulée par un avoir d'acompte ; tests. | `tables-de-la-base-suite.md`, « Fin du lien et honoraires », `cabinets-suite.md` |
| T1-16 | « Effacer maintenant » excepté du déclencheur du dossier au lien terminé ; test. | `tables-de-la-base-suite.md` |
| T1-17 | Sans établissement ouvert, le rattachement prend le dernier fermé ; test. | `equipe-du-cabinet.md` l. 63 |
| T1-18 | À la reliaison, la provision s'impute ou se constate par un avoir d'acompte, le montant revient à zéro ; tests. | `equipe-du-cabinet.md` l. 61, `tables-de-la-base-suite.md` |
| T1-19 | La correction du SIREN passe par le lien actif de la société ; l'index (client_societe_id) disparaît. | `tables-de-la-base-suite.md`, `isolation-cabinets.md` l. 77 |
| T1-20 | L'index des acomptes exclut la part gardée notée ; la part rendue reste comptée jusqu'à son avoir d'acompte. | `tables-de-la-base-suite.md` |
| T1-21 | Index partiel de l'« À faire » de la fin de la relation, sur la table des relations. | `tables-de-la-base-suite.md` |
| T1-22 | Notes de la fin de la relation, du choix et du refus avec leur jeton, au seul journal du cabinet ; motif jamais montré ; CMF, L. 561-18 à W30-9 ; test. | `demandes-repetees.md` l. 23, `cabinets-suite.md`, W30-9 |
| T1-23 | Verrous du départ ; paires de concurrence et gestes en navigateur ajoutés. | `cabinets-suite.md` |
| T1-24 | L'e-mail de l'invitation, ou sa page d'information, donne toutes les informations de l'art. 14, § 1 et 2 ; citations complétées. | `donnees-personnelles.md`, W30-12 |
| T1-25 | Chaque client prévenu dès la confirmation, à l'annulation et au jour d'effet. | `cabinets-suite.md`, `isolation-cabinets.md` l. 81, `nouveau-piliqi.md` |
| T1-26 | L'art. 163 quitte la règle d'« Effacer maintenant » et W30-12. | `cabinets-suite.md`, W30-12 |
| T1-27 | Art. 151 ajouté à W30-9 ; QW30-10 cite l'art. 151 et L. 561-5, dit ce que permet l'option a et propose une option b qui exige l'identification. | W30-9, `questions-lot2.md` |
| T1-28 | Rappel de chaque année de la relation qui continue hors de PILIQI ; `conservation-et-effacements.md` l. 34 mise en accord. | `equipe-du-cabinet.md` l. 72 et 76, `conservation-et-effacements.md` l. 34, `tables-de-la-base-suite.md` |
| T1-29 | La liste et l'e-mail du départ disent que l'encaissement d'une facture encore due après la date d'effet se déclare hors de PILIQI. | `cabinets-suite.md` |
| T1-30 | Libellés des crédits masqués, dès l'import pour un relevé importé et à l'affichage pour le partage (QW30-13) ; le relevé ne compte pas dans la place. | `production-comptable-du-cabinet.md` l. 27 |
| T1-31 | Exercice clos non remis à la fin du lien : remis hors de PILIQI (QW30-12) ; message du départ ajusté ; art. 163 à W30-10. | `comptabilite.md` l. 17, `cabinets-suite.md`, W30-10 |

## Corrections du tour 2

La relecture du tour 2 a relevé 8 défauts, tous non bloquants, numérotés ici T2-1 à T2-8 dans l'ordre de sa liste. Chacun est corrigé dans une entrée qui existait déjà : la proposition garde ses 87 entrées. Aucun n'est jugé faux. `reponses-tour2.md` dit, pour chacun, ce qui est fait, et pourquoi trois corrections prennent l'une des voies offertes ou une forme voisine (T2-2, T2-4 et T2-5). La copie d'avant est dans `avant-correction-tour2/`.

| Défaut | Correction | Entrées |
|---|---|---|
| T2-1 | Le montant à régler compte les seuls établissements du cabinet qui ne sont pas fermés ; la réouverture remet ce que la fermeture a retiré, la levée de la suspension et la réactivation le recalculent, le départ et la révocation le mettent à zéro dans tous les dossiers ; le contrôle de nuit et l'« À faire » ne le lisent pas tant que la société du cabinet est en lecture seule ; rien n'est jamais noté réglé dans un établissement fermé ; tests sans écart. | `tables-de-la-base-suite.md`, `cabinets-suite.md` (« Restent permis », départ, réactivation, tests), « Fin du lien et honoraires » |
| T2-2 | Ordre des verrous : société cliente, société du cabinet, lien, dossier, plusieurs dossiers par `id` croissant ; `verrouiller_lien_actif` avant le verrou du dossier ; le dossier, de niveau Cabinet, se verrouille par la politique de la société du cabinet, quel que soit le rôle du compte ; la fin décidée du côté du client depuis le contexte du cabinet ; tests, dont la paire fin du lien et facture qui impute une provision. | `tables-de-la-base-suite.md` (« Verrous d'un dossier »), `cabinets-suite.md` (« Verrous du départ », tests), `isolation-cabinets.md` l. 39 et 77, `CLAUDE.md` l. 38 |
| T2-3 | La naissance d'un lien relit la date d'un départ confirmé ; tout client lié après la confirmation reçoit l'avis à la naissance du lien ; la page de l'invitation, la page de rattachement, la fenêtre « Votre comptable » et celle où le cabinet accepte une demande disent la date ; la confirmation ne ferme aucune invitation ni demande ; tests et concurrence. | `cabinets-suite.md`, `isolation-cabinets.md` l. 81, `nouveau-piliqi.md` |
| T2-4 | À la reliaison, le montant à régler garde la seule part rendue déjà notée, lue sur l'index partiel des acomptes, jusqu'à son avoir d'acompte ; son « À faire » dure jusque-là ; test. | `equipe-du-cabinet.md` l. 61, `tables-de-la-base-suite.md`, « Fin du lien et honoraires », `cabinets-suite.md` |
| T2-5 | QW30-12, option a, récrite : seule la confirmation de la fin du lien dit ce que chacun garde, seul le message du départ parle de transmettre hors de PILIQI ; l'autre voie, la phrase ajoutée à la confirmation de la fin du lien, devient l'option c, non écrite (décret n° 2012-432, art. 168). | `questions-lot2.md` |
| T2-6 | La fiche d'un client lié change aussi d'identité par la recopie du SIREN corrigé de la société. | `catalogue.md` l. 75 |
| T2-7 | L'invitation devient caduque à la création de la société qui prend le SIREN, avant sa validation ; test ; QW30-11 mise en accord, et QW30-7 avec le montant recalculé à la réactivation (« tant que sa société est en lecture seule »). | `cabinets-suite.md`, `questions-lot2.md` |
| T2-8 | « hors ses factures (voir plus bas, décision de Claude) » ; `cabinets.md` passe à 39 989 caractères et ne prend plus rien. | `cabinets.md` l. 31 |

## Corrections du tour 3

La relecture du tour 3 a relevé 7 défauts, tous non bloquants, numérotés ici T3-1 à T3-7 dans l'ordre de sa liste (V2-1 à V2-7 de `verification-tour2.md`). Chacun est corrigé dans une entrée qui existait déjà : la proposition garde ses 87 entrées. T3-7 est jugé faux dans sa cause, mais juste dans son effet : sa correction est écrite sous une forme exacte. `reponses-tour3.md` en donne la preuve et dit, pour chaque défaut, ce qui est fait. La copie d'avant est dans `avant-correction-tour3/`.

| Défaut | Correction | Entrées |
|---|---|---|
| T3-1 | La mise à zéro du montant à régler au départ et à la révocation du cabinet est retirée. La fin d'un lien qu'ils causent tient la colonne comme toute fin d'un lien, et la tâche ne touche plus aux autres dossiers. La colonne reste exacte en lecture seule, sans être lue ni comparée, et la levée et la réactivation la recalculent. Cela annule la mise à zéro demandée au tour 1 (V1), qui n'a plus d'objet depuis T2-1. Tests : fermeture d'un établissement d'un cabinet parti ou révoqué, une provision y restant, puis réactivation sans écart ; réactivation pendant la tâche du départ (groupe `concurrence`). | `tables-de-la-base-suite.md` (« Lectures de la fin du lien »), `cabinets-suite.md` (« Verrous du départ », tests) |
| T3-2 | La fin du lien pose la colonne au montant d'un dossier au lien terminé, relu dans les documents de ses fiches, sans l'y ajouter. Une part rendue notée avant une reliaison n'est ainsi comptée qu'une fois. Test de la seconde fin du lien avant l'avoir d'acompte. | `tables-de-la-base-suite.md`, `equipe-du-cabinet.md` l. 61 |
| T3-3 | Le message du jour d'effet du départ dit « ce qu'il ne vous a pas encore remis se règle avec lui hors de PILIQI », sans promettre de remise au nom du cabinet. QW30-12, option a, mise en accord ; option c récrite : l'art. 168 du décret n° 2012-432 demande au cabinet d'informer d'abord le président du conseil régional de l'ordre. | `cabinets-suite.md` (« Départ d'un cabinet »), `questions-lot2.md` |
| T3-4 | `isolation-cabinets.md` l. 40 nomme les lectures qui tiennent le montant à régler : fin du lien (celle que décide le client comprise), reliaison, levée de la suspension, réactivation et contrôle de chaque nuit. Chacune lit depuis le contexte de la société du cabinet, filtrée par elle, établissement par établissement, sur ses index, sans rien en montrer. | `isolation-cabinets.md` l. 40 |
| T3-5 | Le dossier se verrouille avant toute ligne des documents (acompte, facture, crédit) et avant la série de numérotation de l'établissement. Paire de concurrence de la note de la répartition et de l'avoir d'acompte du même acompte. | `tables-de-la-base-suite.md` (« Verrous d'un dossier »), `cabinets-suite.md` (tests) |
| T3-6 | La date d'un départ confirmé s'affiche aussi sur la fiche du cabinet choisi, dans la page où une société désigne elle-même un cabinet vérifié ; sa lecture, son écran en attente d'image et son test en navigateur. | `cabinets-suite.md`, `isolation-cabinets.md` l. 81, `nouveau-piliqi.md` |
| T3-7 | Un envoi du cabinet lié verrouille d'abord en partage la ligne de la société cliente dans `societes`, puis relit sous verrou le cabinet et le lien. La ligne que la fonction de la place verrouille en dernier est celle de la société dans `place_documents`, autre table, qui garde sa place. `vitesse-et-tables-de-totaux.md` ne change pas. Contradiction avec le lot 1 dite dans la raison. `isolation-cabinets.md` l. 33 nomme ce verrou. Paire de concurrence de la fin du lien et d'un envoi du cabinet. | `tables-de-la-base-suite.md` (« Verrous d'un dossier »), `isolation-cabinets.md` l. 33, `cabinets-suite.md` (tests) |

## Corrections du tour 4

La relecture du tour 4 a relevé 3 défauts, tous non bloquants, numérotés ici T4-1 à T4-3 dans l'ordre de sa liste (V3-1 à V3-3 de `verification-tour3.md`). Aucun n'est jugé faux. Chacun est corrigé, par la voie recommandée, dans une entrée qui existait déjà : la proposition garde ses 87 entrées, et seules `tables-de-la-base-suite.md` et `cabinets-suite.md` changent. Aucune question nouvelle : `questions-lot2.md` ne change pas. `reponses-tour4.md` dit, pour chaque défaut, ce qui est fait et pourquoi l'autre voie n'est pas prise. La copie d'avant est dans `avant-correction-tour4/`.

| Défaut | Correction | Entrées |
|---|---|---|
| T4-1 | La ligne de la société cliente que verrouillent d'abord les gestes qui créent, rattachent ou terminent un lien ou une déclaration se prend en `FOR NO KEY UPDATE`. La vérification d'une clé étrangère (`FOR KEY SHARE`) de tout geste du cabinet lié ou de l'expert-comptable déclaré qui écrit chez le client sous le lien ou la déclaration verrouillés en partage passe donc sans attendre : message, demande de documents, remise d'un livrable ou d'un FEC, CA3 déposée, dépôt de l'expert-comptable déclaré. Ces gestes s'excluent encore entre eux et excluent le `FOR SHARE` de l'envoi, dont la clause ne change pas. C'est la contradiction avec le lot 1 (T3-7), étendue à tous les gestes du cabinet. Tests : la fonction qui verrouille en partage la ligne de la société cliente pour l'envoi (permise, refusée à un compte sans lien actif, refusée sans sa politique) ; en concurrence, la fin du lien et chacun de ces gestes, la fin d'une déclaration et un dépôt de l'expert-comptable déclaré, sans interblocage. | `tables-de-la-base-suite.md` (« Verrous d'un dossier », tests), `cabinets-suite.md` (tests) |
| T4-2 | La tâche du départ ne finit que les liens nés avant que la société du cabinet passe « Résiliée », chacun dans sa propre transaction ; un lien né après une réactivation n'est jamais touché. Test de concurrence : réactivation pendant la tâche, puis naissance d'un lien, le lien neuf gardé sans avis du départ et les liens du départ tous finis, sans écart à la nuit. | `cabinets-suite.md` (« Verrous du départ », tests) |
| T4-3 | Paire de concurrence de la fin du lien et de la fermeture, puis de la réouverture, d'un établissement où le dossier a une fiche, sans écart à la nuit. | `cabinets-suite.md` (tests) |

## Corrections du tour 5

La relecture du tour 5 a relevé 3 défauts, tous non bloquants, numérotés ici T5-1 à T5-3 dans l'ordre de sa liste (V4-1 à V4-3 de `verification-tour4.md`). Aucun n'est jugé faux. Chacun est corrigé, par la voie recommandée, dans une entrée qui existait déjà : la proposition garde ses 87 entrées, et seules `tables-de-la-base-suite.md` et `cabinets-suite.md` changent. Aucune question nouvelle : `questions-lot2.md` ne change pas. `reponses-tour5.md` dit, pour chaque défaut, ce qui est fait, où le texte s'écarte de la lettre de la relecture et pourquoi l'autre voie n'est pas prise. La copie d'avant est dans `avant-correction-tour5/`.

| Défaut | Correction | Entrées |
|---|---|---|
| T5-1 | La ligne de la société du cabinet que verrouillent en écriture « Quitter PILIQI », son annulation, la tâche qui applique le départ ou la révocation, la levée de sa suspension et sa réactivation se prend en `FOR NO KEY UPDATE`, aucun de ces gestes ne changeant son `id` ni son `type`. La vérification d'une clé étrangère (`FOR KEY SHARE`) d'une ligne de niveau Cabinet ou du journal d'audit du cabinet passe donc sans attendre, et ces gestes excluent toujours le `FOR SHARE` de la naissance d'un lien, de l'envoi et de la vente du propriétaire. C'est T4-1 étendu à la société du cabinet. Tests de concurrence : la réactivation pendant la tâche du départ, « sans interblocage ni écart à la nuit » ; la tâche du départ et un retrait d'invitation ou un refus de demande par le cabinet ; la levée de la suspension du cabinet et une fin de lien décidée du côté du client, sans interblocage. | `tables-de-la-base-suite.md` (« Verrous d'un dossier »), `cabinets-suite.md` (tests) |
| T5-2 | Deux instants durables portent le critère des liens du départ : sur la ligne de la société d'un cabinet dans `societes`, l'instant du dernier passage « Résiliée », gardé à la réactivation ; sur `liens_cabinet`, l'instant où le lien est né, celui de son rattachement quand il vient d'une déclaration, écrit une seule fois et distinct de `created_at`. Chacun est en `timestamptz` à la microseconde, écrit par le geste à l'horloge de la base (`clock_timestamp()`), après le verrou de la ligne de la société du cabinet : l'ordre des deux verrous, qui s'excluent, donne l'ordre des deux instants. Tests : en concurrence, la tâche du départ et une naissance qui tient déjà le verrou partagé, ce lien fini par la tâche ; au départ, la tâche arrêtée puis reprise après une réactivation, qui ne finit que les liens nés avant le passage. | `cabinets-suite.md` (« Verrous du départ », tests), `tables-de-la-base-suite.md` (« Instants du départ d'un cabinet », à la fin du fichier) |
| T5-3 | L'avis à la naissance d'un lien n'est dû que pour un départ confirmé qui n'a pas encore pris effet : la naissance relit la date du départ « s'il est confirmé et n'a pas encore pris effet », et l'avis va au client « lié après la confirmation et avant que le départ prenne effet », le jour d'effet compris, le départ prenant effet à la fin du jour choisi. Test au départ : un client lié ce jour-là prévenu à la naissance. | `cabinets-suite.md` (« Verrous du départ », « Départ d'un cabinet », tests) |

## Corrections du tour 6

La relecture du tour 6 a relevé 6 défauts, tous non bloquants, numérotés ici T6-1 à T6-6 dans l'ordre de sa liste (V5-1 à V5-6 de `verification-tour5.md`). Aucun n'est jugé faux. Chacun est corrigé par sa voie recommandée, sans question nouvelle : `questions-lot2.md` ne change pas. La proposition passe de 87 à 88 entrées : `isolation-et-lectures.md` l. 51, que la couverture laissait, est remplacée sur place par une entrée ajoutée à la fin de la liste, et ses deux lignes de `couverture-lot2.tsv` citent la correction. Changent aussi `cabinets-suite.md`, `tables-de-la-base-suite.md` et `isolation-cabinets.md` l. 39 et 81. `reponses-tour6.md` dit, pour chaque défaut, ce qui est fait et où le texte s'écarte de la lettre de la relecture, avec la raison. La copie d'avant est dans `avant-correction-tour6/`.

| Défaut | Correction | Entrées |
|---|---|---|
| T6-1 | Un lien né avant le dernier passage « Résiliée » de son cabinet ne s'ouvre plus au cabinet, même avant que la tâche l'ait fini : `verrouiller_lien_actif` ne le rend pas, et la relecture du lien de toute lecture et de tout geste du cabinet chez ce client, la liste de ses clients liés comprise, le tient pour fini. Ces deux lectures comparent l'instant de la naissance du lien à celui du dernier passage « Résiliée » de la société du cabinet, s'il y en a eu un : « ne précède pas », et non « suit », pour qu'un cabinet jamais parti, dont l'instant du passage est nul, garde ses liens. La tâche et les gestes du client ne changent pas. Test au départ : entre une réactivation et la reprise de la tâche, une facture, un message, un dépôt et une lecture du cabinet sur un lien du départ refusés avec le message d'un lien fini, puis ce lien fini par la tâche ; un lien né après la réactivation et ceux d'un cabinet jamais parti ouverts. | `cabinets-suite.md` (« Verrous du départ », tests), `tables-de-la-base-suite.md` (« Instants du départ d'un cabinet »), `isolation-et-lectures.md` l. 51 (entrée ajoutée), `isolation-cabinets.md` l. 39 |
| T6-2 | La naissance d'un lien est refusée depuis l'effet d'un départ jusqu'à la réactivation, même avant que la tâche passe la société « Résiliée ». Test au départ : au premier instant du lendemain du jour d'effet, la tâche pas encore passée, la naissance refusée par chaque chemin. | `cabinets-suite.md` (« Verrous du départ », tests) |
| T6-3 | Une contrainte de contrôle nommée exige l'instant de la naissance sur toute ligne de `liens_cabinet` qui n'est pas une déclaration et l'interdit sur une déclaration ; un déclencheur nommé refuse de le changer une fois écrit ; une contrainte de contrôle nommée interdit l'instant du passage sur une société qui n'est pas un cabinet. Ces contraintes, ce déclencheur et ces comparaisons ont leurs tests, dont un lien né par chaque chemin, rattachement par la tâche de chaque heure compris, qui porte son instant. | `tables-de-la-base-suite.md` (« Instants du départ d'un cabinet ») |
| T6-4 | L'instant de la naissance de chaque lien, que lit la tâche du départ, est nommé parmi les champs de sa lecture permise hors portée, dans la liste « (identifiant, client, état, origine) », pour les seuls liens et au seul départ ; la garde « client lié » et la relecture du lien par un compte du cabinet le nomment aussi. | `isolation-cabinets.md` l. 81 et 39, `isolation-et-lectures.md` l. 51 |
| T6-5 | L'invitation et la demande de lien prennent place dans l'ordre des verrous, entre la société du cabinet et le lien ; la paire de concurrence « départ et naissance d'un lien » dit « sans interblocage ». | `tables-de-la-base-suite.md` (« Verrous d'un dossier »), `cabinets-suite.md` (tests) |
| T6-6 | Deux tests de concurrence fixent l'ordre où commencent les deux transactions, le seul qui distingue `now()` de `clock_timestamp()` : la tâche du départ dont la transaction commence avant celle d'une naissance, jugée au dernier instant du jour d'effet, qui tient déjà le verrou partagé, ce lien fini par la tâche ; une naissance dont la transaction commence avant celle du passage et qui n'obtient ce verrou qu'après une réactivation, ce lien gardé par la tâche qui tourne encore. | `cabinets-suite.md` (tests) |

## Corrections du tour 7

La relecture du tour 7 a relevé 4 défauts, tous non bloquants, numérotés ici T7-1 à T7-4 dans l'ordre de sa liste (V6-1 à V6-4 de `verification-tour6.md`). Aucun n'est jugé faux. Chacun est corrigé par sa voie recommandée, sans question nouvelle : `questions-lot2.md` ne change pas. La proposition passe de 88 à 89 entrées : `isolation-cabinets.md` l. 44, qu'aucune ligne de couverture ne citait, est remplacée sur place par une entrée ajoutée à la fin de la liste, et une ligne nouvelle de `couverture-lot2.tsv`, « correction du tour 7 », la cite. Changent aussi `cabinets-suite.md` (l. 48, 64 et 66), `tables-de-la-base-suite.md` (l. 16 et 27), `isolation-cabinets.md` l. 39 et 81 et `isolation-et-lectures.md` l. 51 ; chacun des deux fichiers nouveaux garde son nombre de lignes. Les écarts de la lettre et leurs preuves sont dans `reponses-tour7.md`.

| Défaut | Correction | Entrées |
|---|---|---|
| T7-1 | La relecture du lien vérifie d'abord, pour tout compte, cabinet ou expert-comptable déclaré, que le lien est actif, que la case ou le partage est encore accordé, que le lien ouvre encore l'établissement visé et que le rôle du compte l'autorise encore, puis, pour un compte du cabinet seul, que l'instant de la naissance du lien ne précède pas le dernier passage « Résiliée » de la société du cabinet. « L'instant de sa naissance » devient « l'instant de la naissance du lien » (`isolation-et-lectures.md` l. 51) et « l'instant de la naissance de ce lien » (`isolation-cabinets.md` l. 39). La liste des liens actifs du propriétaire d'un cabinet nomme l'instant de la naissance du lien parmi ses champs (`isolation-cabinets.md` l. 44). | `isolation-et-lectures.md` l. 51, `isolation-cabinets.md` l. 39 et 44 |
| T7-2 | Le déclencheur du dossier au lien terminé refuse de même, avec les mêmes exceptions, les écritures sur un dossier encore lié dont le lien est né avant le dernier passage « Résiliée » de la société du cabinet, hors celles d'un compte de la société cliente, qui trouve le lien actif jusqu'à ce que la tâche le finisse ; il lit l'instant de la naissance du lien que le dossier recopie, la même valeur, dans la transaction du lien et à chaque reliaison, et qu'un déclencheur nommé garde. La naissance d'un lien nouveau entre ce cabinet et ce client met d'abord fin à ce lien du départ, dans la transaction de cette naissance, comme le ferait la tâche, puis relie le dossier ; les deux instants qu'elle compare sont nommés parmi les lectures du départ. Tests : écriture de production et ligne d'« Honoraires à facturer » refusées sur le dossier d'un lien du départ que la tâche n'a pas encore fini, même par une requête forgée, réponse du client acceptée tant que ce lien n'est pas fini, lien nouveau sans erreur technique ; concurrence de la réactivation, d'une naissance et de la tâche, le lien du départ fini une seule fois. | `tables-de-la-base-suite.md` (« Dossier au lien terminé », « Instants du départ d'un cabinet »), `cabinets-suite.md` (« Verrous du départ », tests), `isolation-cabinets.md` l. 81 |
| T7-3 | Un déclencheur nommé refuse qu'un cabinet passe « Résiliée » sans que l'instant de ce passage soit écrit dans la même transaction, ainsi que l'effacement de cet instant ou son changement hors d'un tel passage. La phrase des tests dit « ces déclencheurs » et gagne le passage sans son instant, refusé, et l'instant gardé à la réactivation. | `tables-de-la-base-suite.md` (« Instants du départ d'un cabinet ») |
| T7-4 | Un cabinet dont le départ a pris effet n'est plus actif, même avant que la tâche passe sa société « Résiliée », jusqu'à sa réactivation : comme toute fiche, toute facture et tout geste chez le client exigent déjà un cabinet actif, plus rien ne s'en fait après le jour d'effet, et la naissance d'un lien reste refusée. Tests : une facture permise au dernier instant du jour d'effet et refusée au premier instant du lendemain, la tâche pas encore passée, avec le message de son propre état ; « départ et facture au jour d'effet » dans la concurrence. | `cabinets-suite.md` (« Verrous du départ », tests) |

## Tailles des fichiers touchés

| Fichier | Entrées | Avant (caractères) | Après (caractères) | Marge |
|---|---|---|---|---|
| `CLAUDE.md` | 4 | 23 362 | 24 251 | 15 749 |
| `.claude/rules/abonnements-formules.md` | 3 | 37 173 | 37 519 | 2 481 |
| `.claude/rules/abonnements.md` | 1 | 38 202 | 38 412 | 1 588 |
| `.claude/rules/cabinet-hors-des-etablissements.md` | 2 | 17 114 | 17 382 | 22 618 |
| `.claude/rules/cabinets-suite.md` | 1 | nouveau | 25 121 | 14 879 |
| `.claude/rules/cabinets.md` | 12 | 39 452 | 39 989 | 11 |
| `.claude/rules/catalogue.md` | 3 | 31 932 | 32 458 | 7 542 |
| `.claude/rules/comptabilite.md` | 1 | 28 345 | 28 652 | 11 348 |
| `.claude/rules/conservation-et-effacements.md` | 2 | 13 849 | 14 101 | 25 899 |
| `.claude/rules/declaration-de-tva.md` | 1 | 25 385 | 25 167 | 14 833 |
| `.claude/rules/demandes-repetees.md` | 3 | 21 417 | 22 114 | 17 886 |
| `.claude/rules/documents-de-vente.md` | 1 | 32 790 | 32 999 | 7 001 |
| `.claude/rules/donnees-personnelles.md` | 3 | 18 952 | 20 752 | 19 248 |
| `.claude/rules/echanges-cabinet-client.md` | 1 | 9 886 | 10 047 | 29 953 |
| `.claude/rules/ecrans.md` | 1 | 35 636 | 35 662 | 4 338 |
| `.claude/rules/emails-audit-fichiers.md` | 1 | 34 115 | 34 139 | 5 861 |
| `.claude/rules/equipe-du-cabinet.md` | 12 | 25 610 | 30 862 | 9 138 |
| `.claude/rules/facture-electronique.md` | 1 | 36 126 | 36 214 | 3 786 |
| `.claude/rules/inscription-et-verification.md` | 1 | 16 004 | 16 029 | 23 971 |
| `.claude/rules/isolation-cabinets.md` | 9 | 30 488 | 34 824 | 5 176 |
| `.claude/rules/isolation-et-lectures.md` | 4 | 30 006 | 30 291 | 9 709 |
| `.claude/rules/lois-a-relire-suite.md` | 5 | 5 559 | 8 183 | 31 817 |
| `.claude/rules/methodes-du-cabinet.md` | 1 | 19 442 | 19 423 | 20 577 |
| `.claude/rules/missions-du-cabinet.md` | 2 | 20 088 | 20 350 | 19 650 |
| `.claude/rules/nouveau-piliqi.md` | 1 | 17 477 | 18 934 | 21 066 |
| `.claude/rules/paiements-et-avoirs.md` | 1 | 23 639 | 23 791 | 16 209 |
| `.claude/rules/place-des-documents.md` | 2 | 25 537 | 25 772 | 14 228 |
| `.claude/rules/production-comptable-du-cabinet.md` | 7 | 18 019 | 21 057 | 18 943 |
| `.claude/rules/tableau-de-bord.md` | 1 | 27 073 | 27 403 | 12 597 |
| `.claude/rules/tables-de-la-base-suite.md` | 1 | nouveau | 19 257 | 20 743 |
| `.claude/rules/vitesse-et-tables-de-totaux.md` | 1 | 39 817 | 39 907 | 93 |

## Les changements, fichier par fichier

Pour chaque ligne, dans l'ordre :

1. **Ce qui change** : chaque passage retiré (−) et ajouté (+), avec les mots qui le précèdent.
2. **Avant** et **Après** : les deux lignes entières.
3. **Raison** : pourquoi la ligne change, avec la décision ou l'option suivie ; « À la fusion : … » dit ce que la fusion des deux groupes y a ajouté, « Tour 1 : … » ce que la correction du tour 1 y a changé (défauts T1-1 à T1-31), « Tour 2 : … » ce que la correction du tour 2 y a changé (défauts T2-1 à T2-8), « Tour 3 : … » ce que la correction du tour 3 y a changé (défauts T3-1 à T3-7), « Tour 4 : … » ce que la correction du tour 4 y a changé (défauts T4-1 à T4-3), « Tour 5 : … » ce que la correction du tour 5 y a changé (défauts T5-1 à T5-3), « Tour 6 : … » ce que la correction du tour 6 y a changé ou ajouté (défauts T6-1 à T6-6), « Tour 7 : … » ce que la correction du tour 7 y a changé ou ajouté (défauts T7-1 à T7-4).

Pour un fichier nouveau, son contenu entier est donné. Le point du plan (`plan-lot2.json`) est noté entre crochets.

### `CLAUDE.md`

#### Ligne 38 [CL38]

**Ce qui change**

- la ligne reste telle quelle ; + la ligne du tableau ajoutée juste après elle (voir « Après »).

**Avant**

> | Tables de la base, suite de « Développement » : fiche de création de chaque table, niveaux, clés composées, unicités, contraintes de contrôle, index, sécurité au niveau des lignes (RLS), rôles et droits de la base, déclencheurs, ordre de création, tests de chaque table, champs remplissables des modèles | `tables-de-la-base.md` |

**Après**

> | Tables de la base, suite de « Développement » : fiche de création de chaque table, niveaux, clés composées, unicités, contraintes de contrôle, index, sécurité au niveau des lignes (RLS), rôles et droits de la base, déclencheurs, ordre de création, tests de chaque table, champs remplissables des modèles | `tables-de-la-base.md` |
> | Tables de la base, suite : fiche client d'un cabinet reliée à son dossier, garde « client lié », dossier au lien terminé, dossiers et invitations du cabinet, relations d'un dossier et leur vigilance, foyer fiscal rattaché, répartition d'une provision à la fin du lien, verrous d'un dossier, lectures de la fin du lien et du départ d'un cabinet | `tables-de-la-base-suite.md` |

**Raison** : Fichier nouveau tables-de-la-base-suite.md : sa ligne du tableau, juste après celle de tables-de-la-base.md, qui reste telle quelle (une ligne du tableau qui devient deux). Tour 1 (T1-10) : la suite nomme aussi les relations d'un dossier, auxquelles se rattache la vigilance. Tour 2 (T2-2) : la suite nomme aussi les verrous d'un dossier.

#### Ligne 48 [CL48]

**Ce qui change**

- la ligne reste telle quelle ; + la ligne du tableau ajoutée juste après elle (voir « Après »).

**Avant**

> | Cabinets d'expertise comptable et expert-comptable déclaré, PILIQI gratuit, sans condition ni limite, hors la commission de chaque paiement en ligne, ce que voit un cabinet (seules les fonctions qui lui servent, jamais de caisse) | `cabinets.md` |

**Après**

> | Cabinets d'expertise comptable et expert-comptable déclaré, PILIQI gratuit, sans condition ni limite, hors la commission de chaque paiement en ligne, ce que voit un cabinet (seules les fonctions qui lui servent, jamais de caisse) | `cabinets.md` |
> | Cabinets d'expertise comptable, suite : seulement ses clients liés et leur garde, invitation d'un client et sa page, causes, messages et effets de la fin d'un lien, départ d'un cabinet (« Quitter PILIQI »), tests | `cabinets-suite.md` |

**Raison** : Fichier nouveau cabinets-suite.md : sa ligne du tableau, juste après celle de cabinets.md (texte du lot 1), qui reste telle quelle (une ligne du tableau qui devient deux).

#### Ligne 98 [CL98]

**Ce qui change**

- après « …un établissement, où il facture ses » : − « honoraires, et qui suit ses clients » ; + « honoraires à ses seuls clients liés, et qui ne suit que ses clients liés, »

**Avant**

> - Logiciel indépendant (SaaS) vendu à des entreprises — sociétés ou entrepreneurs individuels, un SIREN chacune, appelées « sociétés » dans le logiciel — pour leurs établissements (un SIRET chacun), chacune du type choisi à son inscription, « Entreprise » ou « Cabinet d'expertise comptable », chaque établissement d'une entreprise avec les activités qu'il coche, celui d'un cabinet sans aucune : son créateur en est l'éditeur, il n'a ni société ni établissement. Un cabinet d'expertise comptable y est une société de type « Cabinet d'expertise comptable », qui a, comme toute société, au moins un établissement, où il facture ses honoraires, et qui suit ses clients sans jamais ouvrir leurs établissements (voir « Cabinets d'expertise comptable »).

**Après**

> - Logiciel indépendant (SaaS) vendu à des entreprises — sociétés ou entrepreneurs individuels, un SIREN chacune, appelées « sociétés » dans le logiciel — pour leurs établissements (un SIRET chacun), chacune du type choisi à son inscription, « Entreprise » ou « Cabinet d'expertise comptable », chaque établissement d'une entreprise avec les activités qu'il coche, celui d'un cabinet sans aucune : son créateur en est l'éditeur, il n'a ni société ni établissement. Un cabinet d'expertise comptable y est une société de type « Cabinet d'expertise comptable », qui a, comme toute société, au moins un établissement, où il facture ses honoraires à ses seuls clients liés, et qui ne suit que ses clients liés, sans jamais ouvrir leurs établissements (voir « Cabinets d'expertise comptable »).

**Raison** : Décision de l'éditeur : un cabinet ne travaille et ne facture qu'avec ses clients liés (B1) ; sommaire, sans marque.

#### Ligne 109 [CL109]

**Ce qui change**

- après « …les autorisations des autres comptes (`comptes-et-equipe.md`, » : − « `cabinets.md`). » ; + « `cabinets.md`) ; un cabinet ne travaille et ne facture dans PILIQI qu'avec ses clients liés par « Votre comptable » : aucun dossier, aucune fiche ni aucune facture ne naît pour un client hors de PILIQI (`cabinets-suite.md`, `equipe-du-cabinet.md`). »

**Avant**

> - Le propriétaire vend, facture et encaisse d'office dans chaque établissement de sa société, sans rien cocher (dans un cabinet, il y facture, sans caisse personnelle, son registre sécurisé et ses clôtures restant), et coche les autorisations des autres comptes (`comptes-et-equipe.md`, `cabinets.md`).

**Après**

> - Le propriétaire vend, facture et encaisse d'office dans chaque établissement de sa société, sans rien cocher (dans un cabinet, il y facture, sans caisse personnelle, son registre sécurisé et ses clôtures restant), et coche les autorisations des autres comptes (`comptes-et-equipe.md`, `cabinets.md`) ; un cabinet ne travaille et ne facture dans PILIQI qu'avec ses clients liés par « Votre comptable » : aucun dossier, aucune fiche ni aucune facture ne naît pour un client hors de PILIQI (`cabinets-suite.md`, `equipe-du-cabinet.md`).

**Raison** : C2, option a : le rappel « seulement ses clients liés » se fond dans la ligne du propriétaire, sans ajouter de ligne ; décision de l'éditeur ; rappel du sommaire, sans marque.

### `.claude/rules/abonnements-formules.md`

#### Ligne 28 [af28]

**Ce qui change**

- après « …jour où le retrait prend effet, » : − « le cabinet gardant son dossier, sans lien » ; + « son dossier chez le cabinet passant « au lien terminé » »

**Avant**

> - « Votre comptable » ajoute le cabinet lié ou l'expert-comptable déclaré, ce qu'il voit, choisi par la société, les échanges (messages, questions sur une pièce, demandes de documents, avis par la cloche et par e-mail, « À faire », copie à la fin du lien) et « Mon cabinet » (livrables, échéances, lettre de mission) ; sans elle, ni lien ni déclaration : la société donne à son comptable ses documents et ses écritures exportés, et déclare sa TVA elle-même ; avec elle, ce que le comptable lit ou fait suit les autres fonctions prises (ci-dessous, « Liens entre les fonctions ») ; une société qui la retire voit son lien ou sa déclaration finir le jour où le retrait prend effet, le cabinet gardant son dossier, sans lien ; une société invitée par son cabinet a « Votre comptable » cochée d'office sur la page de son invitation ; si elle la décoche, elle est validée sans lien, son invitation « En attente », sans expiration, le cabinet la voyant « En attente », sans la raison, jusqu'à ce qu'elle ajoute « Votre comptable », qui fait naître le lien, ou que l'invitation prenne fin (voir « Cabinets d'expertise comptable », « Sur la page de son invitation ») (décision de l'éditeur, précisée par Claude, option recommandée).

**Après**

> - « Votre comptable » ajoute le cabinet lié ou l'expert-comptable déclaré, ce qu'il voit, choisi par la société, les échanges (messages, questions sur une pièce, demandes de documents, avis par la cloche et par e-mail, « À faire », copie à la fin du lien) et « Mon cabinet » (livrables, échéances, lettre de mission) ; sans elle, ni lien ni déclaration : la société donne à son comptable ses documents et ses écritures exportés, et déclare sa TVA elle-même ; avec elle, ce que le comptable lit ou fait suit les autres fonctions prises (ci-dessous, « Liens entre les fonctions ») ; une société qui la retire voit son lien ou sa déclaration finir le jour où le retrait prend effet, son dossier chez le cabinet passant « au lien terminé » ; une société invitée par son cabinet a « Votre comptable » cochée d'office sur la page de son invitation ; si elle la décoche, elle est validée sans lien, son invitation « En attente », sans expiration, le cabinet la voyant « En attente », sans la raison, jusqu'à ce qu'elle ajoute « Votre comptable », qui fait naître le lien, ou que l'invitation prenne fin (voir « Cabinets d'expertise comptable », « Sur la page de son invitation ») (décision de l'éditeur, précisée par Claude, option recommandée).

**Raison** : Point af28 laissé par le lot 1 : décision de l'éditeur, option A (un dossier naît d'un lien et passe « au lien terminé » à sa fin) ; A49, C33 du relevé général ; le reste de la ligne (invitation « En attente ») et sa marque ne changent pas.

#### Ligne 29 [af29]

**Ce qui change**

- après « …résiliation ne retirent aucune fonction : » : + « dans une société suspendue, »
- après « …hors des établissements de son client » : + « ») ; la résiliation, le jour où elle prend effet, met fin au lien, la déclaration continuant en lecture (voir `cabinets-suite.md`, « Causes de la fin d'un lien »

**Avant**

> - La suspension et la résiliation ne retirent aucune fonction : le lien ou la déclaration qui dure continue en lecture (voir « Le cabinet hors des établissements de son client ») ; une société résiliée ne déclare plus, ne désigne plus et n'accepte plus de demande ; une société sans « Votre comptable » qui veut désigner un cabinet voit « « Votre comptable » n'est pas dans votre abonnement. », le propriétaire y voyant « Ajouter cette fonction » ; une demande de rattachement qu'elle reçoit propose « Ajouter « Votre comptable » et accepter », un seul geste (voir « Cabinets d'expertise comptable », « Une demande de rattachement reçue ») ; la demande reste ouverte pendant son délai (décision de Claude, option recommandée).

**Après**

> - La suspension et la résiliation ne retirent aucune fonction : dans une société suspendue, le lien ou la déclaration qui dure continue en lecture (voir « Le cabinet hors des établissements de son client ») ; la résiliation, le jour où elle prend effet, met fin au lien, la déclaration continuant en lecture (voir `cabinets-suite.md`, « Causes de la fin d'un lien ») ; une société résiliée ne déclare plus, ne désigne plus et n'accepte plus de demande ; une société sans « Votre comptable » qui veut désigner un cabinet voit « « Votre comptable » n'est pas dans votre abonnement. », le propriétaire y voyant « Ajouter cette fonction » ; une demande de rattachement qu'elle reçoit propose « Ajouter « Votre comptable » et accepter », un seul geste (voir « Cabinets d'expertise comptable », « Une demande de rattachement reçue ») ; la demande reste ouverte pendant son délai (décision de Claude, option recommandée).

**Raison** : K1, option a : la résiliation d'une société met fin au lien le jour où elle prend effet, la déclaration d'un expert-comptable hors de PILIQI continuant en lecture ; la marque de la ligne, décision de Claude, option recommandée, couvre l'ajout.

#### Ligne 46 [af46]

**Ce qui change**

- après « …revivre ni lien, ni déclaration, ni » : − « tenue » ; + « tenue, et réactiver une société résiliée ne fait revivre aucun lien »
- après « …ou d'une déclaration, relie le dossier » : − « existant du cabinet » ; + « au lien terminé de ce SIREN dans le cabinet, s'il en a un, qui redevient « lié » avec son historique, »

**Avant**

> - Reprendre « Votre comptable » ou « Comptabilité » ne fait revivre ni lien, ni déclaration, ni tenue : un nouveau lien naît d'une invitation, d'une demande ou d'une déclaration, relie le dossier existant du cabinet et part de pièces « À traiter », hors celles des exercices clos ; un exercice passé « Tenue hors de PILIQI » par le retrait le reste jusqu'à sa clôture (décision de Claude, option recommandée).

**Après**

> - Reprendre « Votre comptable » ou « Comptabilité » ne fait revivre ni lien, ni déclaration, ni tenue, et réactiver une société résiliée ne fait revivre aucun lien : un nouveau lien naît d'une invitation, d'une demande ou d'une déclaration, relie le dossier au lien terminé de ce SIREN dans le cabinet, s'il en a un, qui redevient « lié » avec son historique, et part de pièces « À traiter », hors celles des exercices clos ; un exercice passé « Tenue hors de PILIQI » par le retrait le reste jusqu'à sa clôture (décision de Claude, option recommandée).

**Raison** : A50, PO10 a, C9 a : la réactivation d'une société résiliée ne fait revivre aucun lien, et le nouveau lien relie le dossier au lien terminé du même SIREN (equipe-du-cabinet.md, point eq61). La réactivation ne vise que le lien : la déclaration continue en lecture dans une société résiliée (K1), elle n'a donc pas à revivre. La marque de la ligne, décision de Claude, option recommandée, couvre l'ajout.

### `.claude/rules/abonnements.md`

#### Ligne 78 [ab78] — questions : E4

**Ce qui change**

- après « …qu'une fois la résiliation prise effet » : − « (décision » ; + « ; pour un cabinet, le geste s'appelle « Quitter PILIQI » et met fin à tous ses liens (voir `cabinets-suite.md`, « Départ d'un cabinet ») (« Quitter PILIQI » : décision de Claude, option recommandée ; le reste : décision »

**Avant**

>   - La société résilie à tout moment, en ligne, sans frais ni préavis : le propriétaire seul, la double authentification redemandée, le nom de la société retapé ; payée chaque mois, la résiliation prend effet à la fin du jour qu'il choisit, aujourd'hui ou plus tard, les jours comptés s'arrêtant ce jour-là, et la dernière facture part le 1er du mois suivant ; payée à l'année, elle prend effet à la fin de l'année payée, tout restant ouvert jusque-là, ou plus tôt, au jour qu'il choisit, sans remboursement des jours qui restent ; une résiliation à venir s'annule jusqu'à sa date ; un e-mail la confirme, avec la date de fin et ses effets ; l'export complet se demande à tout moment ; le départ (« Effacer maintenant » ou « Garder jusqu'aux délais légaux », voir « Données personnelles », « Départ ») ne s'ouvre qu'une fois la résiliation prise effet (décision de l'éditeur, précisée par Claude, option recommandée).

**Après**

>   - La société résilie à tout moment, en ligne, sans frais ni préavis : le propriétaire seul, la double authentification redemandée, le nom de la société retapé ; payée chaque mois, la résiliation prend effet à la fin du jour qu'il choisit, aujourd'hui ou plus tard, les jours comptés s'arrêtant ce jour-là, et la dernière facture part le 1er du mois suivant ; payée à l'année, elle prend effet à la fin de l'année payée, tout restant ouvert jusque-là, ou plus tôt, au jour qu'il choisit, sans remboursement des jours qui restent ; une résiliation à venir s'annule jusqu'à sa date ; un e-mail la confirme, avec la date de fin et ses effets ; l'export complet se demande à tout moment ; le départ (« Effacer maintenant » ou « Garder jusqu'aux délais légaux », voir « Données personnelles », « Départ ») ne s'ouvre qu'une fois la résiliation prise effet ; pour un cabinet, le geste s'appelle « Quitter PILIQI » et met fin à tous ses liens (voir `cabinets-suite.md`, « Départ d'un cabinet ») (« Quitter PILIQI » : décision de Claude, option recommandée ; le reste : décision de l'éditeur, précisée par Claude, option recommandée).

**Raison** : K5 et E4, option a appliquée en attendant la réponse : pour un cabinet, sans prix ni moyen de paiement, « Résilier » devient « Quitter PILIQI », qui met fin à tous ses liens ; une seule marque partagée, la partie nouvelle étant de Claude et le reste gardant sa marque de l'éditeur.

### `.claude/rules/cabinet-hors-des-etablissements.md`

#### Ligne 33 [hc33]

**Ce qui change**

- après « …questions continuent dans une société suspendue » : − « ou » ; + « et, pour la seule déclaration, dans une société »
- après « …bandeau disant son état (décision de » : − « Claude). » ; + « Claude) ; la résiliation de la société met fin à son lien le jour où elle prend effet (voir `cabinets-suite.md`, « Causes de la fin d'un lien ») (décision de Claude, option recommandée). »

**Avant**

>     - Tant que le lien ou la déclaration dure, la lecture, le suivi et les questions continuent dans une société suspendue ou résiliée, un bandeau disant son état (décision de Claude).

**Après**

>     - Tant que le lien ou la déclaration dure, la lecture, le suivi et les questions continuent dans une société suspendue et, pour la seule déclaration, dans une société résiliée, un bandeau disant son état (décision de Claude) ; la résiliation de la société met fin à son lien le jour où elle prend effet (voir `cabinets-suite.md`, « Causes de la fin d'un lien ») (décision de Claude, option recommandée).

**Raison** : K1, option a de Claude : la résiliation d'une société cliente met fin au lien le jour où elle prend effet ; la suspension garde le lien en lecture ; la déclaration d'un expert-comptable hors de PILIQI continue en lecture dans une société résiliée. Le bandeau reste attaché à la société suspendue ou résiliée, la marque existante reste, la partie nouvelle porte sa marque.

#### Ligne 40 [hc40]

**Ce qui change**

- après « …la comptabilité de ses dossiers : » : − « dossiers non liés et »
- après « …« Tenue par mon cabinet » » : − « d'un client lié » ; + « de ses clients liés, gardés en lecture seule quand le dossier est au lien terminé »

**Avant**

>     - En « Tenue dans PILIQI », les écritures que le cabinet passe sont celles de la société, dans sa comptabilité (`comptabilite.md`), jamais une production du cabinet ; la production comptable du cabinet est la comptabilité de ses dossiers : dossiers non liés et exercices « Tenue par mon cabinet » d'un client lié (décision de Claude).

**Après**

>     - En « Tenue dans PILIQI », les écritures que le cabinet passe sont celles de la société, dans sa comptabilité (`comptabilite.md`), jamais une production du cabinet ; la production comptable du cabinet est la comptabilité de ses dossiers : exercices « Tenue par mon cabinet » de ses clients liés, gardés en lecture seule quand le dossier est au lien terminé (décision de Claude).

**Raison** : Décision de l'éditeur, option A : plus de dossier « non lié » (A32) ; un dossier au lien terminé est en lecture seule (Q9, equipe-du-cabinet.md, point eq72).

### `.claude/rules/cabinets-suite.md`

#### Fichier nouveau [NEW-cabinets-suite] — questions : QW30-7, QW30-8, QW30-10, E1, E4, QW30-11, QW30-12

En-tête (clé `paths`) :

```yaml
---
paths:
  - "app/Domain/Cabinets/**"
  - "app/Filament/Cabinet/**"
  - "tests/Feature/Cabinets/**"
  - "**/*{Cabinet,ExpertComptable,Comptable,Ordre,Invitation,Rattachement,Dossier,Qualite,Vigilance,Signataire}*"
  - "**/*{Cabinet,ExpertComptable,Comptable,Ordre,Invitation,Rattachement,Dossier,Qualite,Vigilance,Signataire}*/**"
---
```

Contenu :

> # Cabinets d'expertise comptable, suite
>
> Suite de « Cabinets d'expertise comptable » (`cabinets.md`), mise à part pour rester sous 40 000 caractères : ses règles sont de celles-là, avec la même priorité ; une nouvelle décision de ce thème s'écrit ici, à la place de celle qu'elle change.
>
> ## Seulement ses clients liés
>
> - Un cabinet ne travaille et ne facture dans PILIQI qu'avec ses clients liés : aucun dossier, aucune fiche client, aucune facture ni aucune provision ne naît pour un client hors de PILIQI (décision de l'éditeur).
> - Un client lié est une société dont le lien avec le cabinet, né par « Votre comptable » ou du rattachement d'une déclaration, n'a pas pris fin ; un client suspendu reste lié et se facture, seule la fin du lien l'empêche ; d'un ancien client restent au cabinet son dossier au lien terminé, sa fiche et ses factures déjà émises (voir « Équipe et dossiers du cabinet ») (décision de Claude, option recommandée).
> - Le moteur de vente d'un établissement du cabinet n'encaisse que les factures du cabinet, jamais pour le compte d'un client (décision de Claude, option recommandée).
> - Garde « client lié » : dans un établissement d'un cabinet, toute nouvelle fiche client exige un dossier dont le lien n'a pas pris fin, et toute facture, quel que soit son chemin (« Honoraires à facturer », facture tapée, facture ou reçu d'acompte de la provision), à sa naissance comme à son émission, une fiche reliée à un tel dossier ; la fiche naît seulement par « Depuis un dossier », sans saisie à la main ni import ; à la fin du lien, un brouillon de facture du dossier ne s'émet plus et se supprime seulement (décision de Claude, option recommandée).
> - Fiche d'un client lié : sa dénomination, son SIREN et son adresse ne se saisissent jamais, ni à sa naissance, ni par « Clients : modifier » ; seuls « Reprendre l'identité du dossier » et la recopie du SIREN corrigé d'une société (voir « Tables de la base, suite ») les changent ; sa référence à son dossier ne change jamais (décision de Claude, option recommandée).
> - Un dossier lié a sa fiche et ses factures tapées sans lettre de mission signée dans PILIQI ; seuls « Honoraires à facturer » et la provision demandent la lettre signée des deux côtés dans PILIQI (décision de Claude, option recommandée, QW30-10).
> - Le serveur relit la garde dans la transaction de l'écriture, la ligne du lien verrouillée en partage, par la seule lecture que permet `isolation-cabinets.md`, et la base la garantit (voir « Tables de la base, suite ») ; il exige aussi, pour toute fiche et toute facture, un cabinet actif et vérifié (voir `cabinets.md`, « Un cabinet validé ») ; la garde ne lit que les dossiers et les liens du cabinet, jamais une société inscrite (décision de Claude, option recommandée).
> - Le refus de la garde dit toujours « Seul un client lié à votre cabinet a une fiche et des factures ici. », quel que soit le motif qui tient au client (pas de dossier, lien fini, SIREN inscrit ou non, SIREN d'un cabinet), sans nommer la société ni son état ; au cabinet qui n'est pas actif ou pas vérifié, le refus dit son propre état (décision de Claude, option recommandée).
> - Restent permis, même le lien fini, y compris au cabinet radié de l'Ordre ou qui n'est plus vérifié, tant que sa société et l'établissement de la facture ne sont pas en lecture seule : sur une facture déjà émise, l'avoir, le paiement noté, le lien de paiement et la relance ; sur une provision non imputée, la note de sa répartition et l'avoir d'acompte de la part rendue ; sur un crédit, son imputation et son remboursement noté ; tant que cet établissement est fermé, ce qui y reste sort de l'« À faire », sans jamais être noté réglé, et y revient à sa réouverture (voir « Production comptable du cabinet ») (décision de Claude, option recommandée).
>
> ## Invitation d'un client
>
> - La fenêtre « Inviter un client » demande le SIREN, l'adresse e-mail à laquelle part le lien, l'établissement de facturation du cabinet, proposé d'office quand le cabinet n'en a qu'un, et les établissements et leurs activités, choisis dans la liste lue au seul répertoire Sirene, puis redemande le mot de passe ; elle est la même que le SIREN soit inscrit ou non et ne demande aucun téléphone (décision de Claude, option recommandée).
> - Son aide dit qu'une invitation refusée, retirée ou expirée ne laisse aucun dossier, et que la vigilance déjà faite reste alors au cabinet, qui la garde lui-même cinq ans (décision de Claude, option recommandée).
> - La liste des invitations montre les invitations ouvertes et « En attente », sans dossier ; aucun dossier ne se crée à la main : un dossier naît seulement dans la transaction d'un lien (voir « Équipe et dossiers du cabinet ») (décision de Claude, option recommandée).
> - Une invitation ouverte d'un SIREN qui s'inscrit lui-même avant de l'accepter devient caduque à la création de la société qui prend ce SIREN, dans sa transaction, avant sa validation, « Close » pour le cabinet, sans la raison (voir `isolation-cabinets.md`, « pour les rendre caduques ») ; le cabinet n'apprend l'inscription qu'en invitant de nouveau ce SIREN par « Inviter un client », l'invitation devenant alors une demande de rattachement (voir « Équipe et dossiers du cabinet ») (décision de Claude, option recommandée, QW30-11).
> - Au-dessus du bouton de la page de l'invitation, un texte informe le client : « [Cabinet] utilise PILIQI gratuitement, hors une commission de [prix] HT sur chacun de ses propres paiements en ligne, et ne reçoit rien de l'éditeur pour vous inviter. Votre abonnement permet à [Cabinet] de suivre votre dossier dans PILIQI sans frais pour lui. Vous payez votre abonnement, dont « Votre comptable » ([prix] HT par mois). Vous pouvez refuser. Si vous retirez « Votre comptable » ou changez de cabinet, vous gardez votre compte et vos données. » ; chaque prix est lu au moment de l'affichage, jamais écrit dans le code (voir « Commission du paiement en ligne », « Annonce ») (décision de Claude, option recommandée).
>
> ## Causes de la fin d'un lien
>
> - Un lien prend fin par le geste du propriétaire du client ou de celui du cabinet, le lien ou la déclaration d'un autre cabinet, le retrait de « Votre comptable » (voir « Abonnements · forfait et fonctions »), la clôture de l'inscription d'une société non validée, la révocation de la société, la révocation ou la radiation du cabinet (voir `cabinets.md`), le refus de la mission, le départ du cabinet (ci-dessous), et la résiliation de la société cliente, la résolution de son contrat pour impayé et la fin de son abonnement par l'éditeur sans faute de sa part (voir « Abonnements »), chacune le jour où elle prend effet, dans la transaction de la tâche qui l'applique, comme le retrait de la fonction (résiliation, résolution, fin par l'éditeur, clôture de l'inscription, refus de la mission et départ : décision de Claude, option recommandée ; les autres causes : voir leur règle).
> - La résiliation, la résolution du contrat, la fin de l'abonnement par l'éditeur et la clôture de l'inscription de la société cliente ont, comme sa révocation (voir `cabinets.md`), les effets d'une fin décidée du côté du client ; le message au cabinet suit la puce ci-dessous (décision de Claude, option recommandée).
> - Le refus de la mission, noté dans le dossier par le propriétaire ou le signataire du cabinet, met fin au lien : le dossier passe « au lien terminé » et les cinq ans de la vigilance partent de la date du refus ; la société n'en lit que la fin du lien, comme une fin décidée du côté du cabinet, jamais son motif, ni à son journal d'audit, ni dans un message, ni dans son « À faire » (décision de Claude, option recommandée).
> - Dans une société cliente suspendue, pour impayé ou par l'éditeur, le lien dure, la lecture, le suivi et les questions continuant, un bandeau disant son état (voir « Le cabinet hors des établissements de son client ») ; la déclaration d'un expert-comptable hors de PILIQI n'est pas un lien et continue en lecture dans une société résiliée (décision de Claude, option recommandée).
> - Le propriétaire du cabinet reçoit le message « à l'initiative du client » (voir `cabinets.md`, « À toute fin d'un lien décidée du côté du client ») pour le geste du propriétaire du client, le retrait de « Votre comptable », la résiliation que la société a demandée et le lien ou la déclaration d'un autre cabinet ; il reçoit « Le lien avec [dénomination] (SIREN [SIREN]) a pris fin le JJ/MM/AAAA. » pour la révocation de la société, la résolution de son contrat pour impayé, la fin de son abonnement par l'éditeur sans faute de sa part et la clôture de l'inscription d'une société non validée (décision de Claude, option recommandée).
>
> ## Effets de la fin d'un lien
>
> - À la fin d'un lien, le dossier passe « au lien terminé », la fin de la relation se note et la vigilance se garde (voir « Équipe et dossiers du cabinet ») ; les honoraires, la provision et le crédit suivent « Production comptable du cabinet » ; la société reçoit la copie de ses échanges (voir « Échanges entre le comptable et la société ») ; ni la réactivation d'une société résiliée ni la reprise de « Votre comptable » ne fait revivre un lien (décision de Claude, option recommandée).
>
> ## Départ d'un cabinet
>
> - Un cabinet quitte PILIQI par « Quitter PILIQI », qui remplace pour lui « Résilier », avec les gardes de la résiliation : son propriétaire seul, la double authentification redemandée, le nom du cabinet retapé ; le départ prend effet à la fin du jour choisi, aujourd'hui ou plus tard, s'annule jusque-là, et l'export complet se demande à tout moment (décision de Claude, option recommandée).
> - Verrous du départ : la naissance d'un lien, par tout chemin, verrouille en partage, après la ligne de la société cliente (voir `cabinets.md`), celle de la société du cabinet, et relit qu'il est actif et la date de son départ s'il est confirmé et n'a pas encore pris effet, un cabinet dont le départ a pris effet n'étant plus actif (voir `cabinets.md`), même avant que la tâche passe sa société « Résiliée », jusqu'à sa réactivation ; « Quitter PILIQI », son annulation et la tâche qui applique le départ la verrouillent en écriture ; cette tâche passe la société du cabinet « Résiliée » et rend « Close » ses invitations et demandes ouvertes, puis met fin aux seuls liens nés avant que la société du cabinet passe « Résiliée », chacun dans sa propre transaction, qui verrouille la société cliente, puis le lien, puis le dossier, et tient son montant à régler, comme toute fin d'un lien, sans toucher aux autres dossiers (voir « Tables de la base, suite », « Verrous d'un dossier ») ; un lien né après une réactivation n'est jamais touché ; un lien né avant le dernier passage « Résiliée » de son cabinet ne s'ouvre plus au cabinet, même avant que la tâche l'ait fini : `verrouiller_lien_actif` ne le rend pas, et la relecture du lien de toute lecture et de tout geste du cabinet chez ce client, la liste de ses clients liés comprise, le tient pour fini ; la naissance d'un lien nouveau entre ce cabinet et ce client met d'abord fin à ce lien du départ, dans la transaction de cette naissance, comme le ferait la tâche, avec les effets d'une fin décidée du côté du cabinet, puis relie le dossier de ce client au lien nouveau, dans l'ordre des verrous (voir « Tables de la base, suite », « Verrous d'un dossier ») ; l'instant de la naissance d'un lien et celui du passage « Résiliée » se prennent à l'horloge de la base (`clock_timestamp()`), chacun après le verrou de la ligne de la société du cabinet, et celui du passage reste gardé après une réactivation (voir « Tables de la base, suite », « Instants du départ d'un cabinet ») (décision de Claude, option recommandée).
> - Avant la confirmation, et dans l'e-mail qui la confirme, PILIQI liste sans bloquer le départ les provisions non imputées, les crédits de clients, les factures encore dues et les invitations et demandes ouvertes, chacun lu sur son index (voir « Tables de la base, suite »), et dit que le paiement d'une facture encore due après la date d'effet ne se note plus dans PILIQI : le cabinet le note et en déclare l'encaissement hors de PILIQI (voir « Facture électronique (SUPER PDP) », « Encaissement des services », règle que relit le lot qui code le départ) (décision de Claude, option recommandée, QW30-7).
> - Jusqu'à la date d'effet, les liens durent : le cabinet facture et impute ses provisions, ou les constate par un avoir d'acompte, et impute ou rembourse les crédits, par les gestes ordinaires ; au jour où le départ prend effet, sa société passe en lecture seule et, tant qu'elle l'est, ce qui reste se règle hors de PILIQI, sans note de répartition ni « À faire » (décision de Claude, option recommandée, QW30-7).
> - L'export complet porte la vigilance de chaque dossier, avec ses dates, que le cabinet garde lui-même cinq ans après la fin de la relation ou le refus de la mission (CMF, L. 561-12) ; au départ comme à la révocation du cabinet, qui met sa société en lecture seule, la date où le lien prend fin tient lieu, pour l'effacement de la vigilance que garde PILIQI, de la fin de la relation que personne n'a notée, et s'écrit sur la relation de ce lien (voir « Équipe et dossiers du cabinet ») (décision de Claude, option recommandée, QW30-8).
> - Dès la confirmation du départ, le propriétaire de chaque client lié lit dans son « À faire » et par e-mail « Votre cabinet [dénomination] quitte PILIQI le JJ/MM/AAAA : votre lien avec lui prendra fin ce jour-là. », et, si le départ s'annule, « Votre cabinet [dénomination] ne quitte plus PILIQI : votre lien continue. » ; le propriétaire de tout client lié après la confirmation et avant que le départ prenne effet lit le premier de ces avis à la naissance du lien, et, jusqu'au jour d'effet, la page de l'invitation, la page de rattachement, la fenêtre où une société ajoute « Votre comptable » et, dans la page où une société désigne elle-même un cabinet vérifié, la fiche du cabinet choisi disent « [Cabinet] quitte PILIQI le JJ/MM/AAAA : un lien avec lui prendrait fin ce jour-là. », et la fenêtre où le cabinet accepte une demande « Votre cabinet quitte PILIQI le JJ/MM/AAAA : ce lien prendrait fin ce jour-là. », la confirmation ne fermant aucune invitation ni demande ; au jour où le départ prend effet, chaque lien finit avec les effets d'une fin décidée du côté du cabinet (ci-dessus, « Verrous du départ »), chaque invitation et demande ouverte passe « Close », et le propriétaire de chaque client lit dans son « À faire » et par e-mail « Votre cabinet [dénomination] a quitté PILIQI : votre lien avec lui a pris fin le JJ/MM/AAAA. Vous gardez vos pièces, la comptabilité de votre société, les livrables et FEC déjà remis et les CA3 déposées pour vous ; ce qu'il ne vous a pas encore remis se règle avec lui hors de PILIQI. » (décret n° 2012-432, art. 156) (décision de Claude, option recommandée).
> - Après son effet, la société du cabinet est « Résiliée », en lecture seule comme toute société résiliée ; « Effacer maintenant » ne s'ouvre qu'une fois toutes les copies de fin de lien remises (voir « Données personnelles », « Départ »), et un cabinet réactivé ne retrouve aucun lien (RGPD, art. 28, § 3, g), le montant à régler de ses dossiers se recalculant à la réactivation (voir « Tables de la base, suite ») (décision de Claude, option recommandée).
>
> ## Tests
>
> - Chaque règle de ce fichier, et celles de la fin du lien et du dossier relié dans « Équipe et dossiers du cabinet » et « Production comptable du cabinet », a ses tests ciblés (décision de Claude, option recommandée) :
>   - chaque cause de la fin d'un lien et son message, la résolution pour impayé, la fin de l'abonnement par l'éditeur et le refus de la mission compris, dont le motif n'est jamais montré à la société (journal d'audit, message, « À faire ») ;
>   - la garde « client lié » : fiche et facture permises pour un client lié, suspendu compris, et refusées sans dossier, lien fini, SIREN inscrit, non inscrit ou d'un cabinet, toujours avec le même message ; émission refusée après la fin du lien d'un brouillon fait pendant le lien, qui se supprime seulement ; facture refusée au cabinet dont le SIREN est corrigé, son lien encore actif, et au cabinet qui n'est pas actif ; « Nouveau client » d'un établissement du cabinet sans saisie à la main ni import ; une fiche et une facture tapée d'un dossier lié sans lettre signée, « Honoraires à facturer » et la provision refusés sans elle ;
>   - la fiche d'un client lié : dénomination, SIREN, adresse et référence au dossier jamais changés à la main, même par une requête forgée, « Reprendre l'identité du dossier » permis, le SIREN corrigé d'une société recopié dans le dossier et ses fiches ;
>   - la répartition d'une provision non imputée : part rendue et part gardée dont la somme égale le reste, refus d'une somme différente d'un centime de part et d'autre, d'une part négative et d'une seconde note ; avoir d'acompte de la part rendue, comptée dans le montant à régler jusqu'à cet avoir ; facture d'acompte impayée annulée par un avoir d'acompte, sans répartition, et acompte payé en partie dont seule la part encaissée se répartit, après l'avoir de son reste dû ; crédit imputé ou remboursé ; « À faire » fermé quand tout est noté et le crédit soldé, ouvert tant qu'il reste un centime, sans ce qui reste dans un établissement du cabinet fermé, qui y revient à sa réouverture ;
>   - l'invitation d'un SIREN qui s'inscrit avant de l'accepter, rendue caduque dès la création de la société, avant sa validation, et montrée « Close » sans la raison, puis l'invitation nouvelle de ce SIREN devenue demande de rattachement, et la page de l'invitation, chaque prix lu au moment de l'affichage ;
>   - les limites du jour d'effet d'une résiliation et d'un départ : dernier instant du jour et premier du lendemain, en instants UTC, au calendrier du siège ;
>   - le départ : sa liste et son e-mail, avec l'encaissement à déclarer hors de PILIQI, son annulation avant la date d'effet, chaque client prévenu à la confirmation, à l'annulation et au jour d'effet, chaque lien fini dans sa propre transaction, la tâche arrêtée puis reprise après une réactivation ne finissant que les liens nés avant le passage « Résiliée », et, entre la réactivation et la reprise, une facture, un message, un dépôt et une lecture du cabinet sur un lien du départ que la tâche n'a pas encore fini refusés avec le message d'un lien fini, puis ce lien fini par la tâche, un lien né après la réactivation et ceux d'un cabinet jamais passé « Résiliée » restant ouverts au cabinet, une écriture de production et une ligne d'« Honoraires à facturer » du cabinet sur le dossier d'un lien du départ que la tâche n'a pas encore fini refusées, même par une requête forgée, une réponse du client à une question de ce dossier acceptée tant que ce lien n'est pas fini, et un lien nouveau avec ce client qui met d'abord fin au lien du départ, puis relie son dossier, sans erreur technique, chaque invitation et demande « Close » ; un client lié après la confirmation et avant que le départ prenne effet, le jour d'effet compris, par chaque chemin, prévenu à la naissance du lien, et, au premier instant du lendemain du jour d'effet, la tâche pas encore passée, la naissance refusée par chaque chemin, et une facture du cabinet permise au dernier instant du jour d'effet et refusée au premier instant du lendemain, la tâche pas encore passée, avec le message de son propre état, la date du départ sur la page de l'invitation, la page de rattachement, la fenêtre où une société ajoute « Votre comptable », la fiche du cabinet choisi dans la page où une société désigne elle-même un cabinet et la fenêtre où le cabinet accepte une demande, aucune invitation ni demande fermée à la confirmation ; le montant à régler de chaque dossier dont le départ ou la révocation finit le lien tenu comme à toute fin d'un lien, celui d'un dossier au lien fini plus tôt inchangé, et, pour un cabinet parti, recalculé à la réactivation sans écart à la nuit ; la fermeture d'un établissement d'un cabinet parti ou révoqué, une provision non imputée y restant, permise et sans erreur, puis, pour le cabinet parti, la réactivation sans écart ; le départ ou la révocation du cabinet avec une provision non imputée, sans note ni « À faire », la liste du départ la montrant avant ; après le départ ou la révocation, la vigilance d'une relation sans fin notée gardée la veille des cinq ans comptés depuis la fin du lien et effacée le jour même, celle d'une relation dont la fin est notée comptée depuis cette date ; « Effacer maintenant » d'un cabinet parti, que le déclencheur du dossier au lien terminé laisse passer ; après la radiation, la note de la répartition, l'avoir d'acompte et l'imputation ou le remboursement noté d'un crédit permis, l'« À faire » né puis fermé ;
>   - le dossier : rattachement d'une déclaration quand le cabinet n'a aucun établissement ouvert, au dernier fermé ; reliaison qui ramène le montant à régler et son « À faire » à la seule part rendue déjà notée, jusqu'à son avoir d'acompte, la provision dont la répartition restait à noter imputée sur une facture du nouveau lien ou constatée par un avoir d'acompte, la part gardée jamais imputée ; vigilance rangée par relation : celle de la relation en cours gardée après l'échéance de l'ancienne, l'ancienne effacée à son terme, celle d'une relation sans fin notée suivant la nouvelle, l'ancienne relation, reprise, sortie de l'« À faire » et de son rappel ; « La relation continue hors de PILIQI » redemandée chaque année à la date du choix ;
>   - la concurrence (groupe `concurrence`) : fin du lien et émission d'un brouillon déjà fait, fin du lien et note de la répartition, fin du lien et imputation d'un crédit, fin du lien et avoir, reliaison et avoir, fin du lien et écriture de production du dossier, fin du lien et correction du SIREN de la société, départ et naissance d'un lien (acceptation d'une invitation ou d'une demande, rattachement d'une déclaration, ajout de « Votre comptable » sur une invitation « En attente »), sans interblocage, départ et facture au jour d'effet, la facture émise ou refusée selon l'ordre, confirmation du départ et acceptation d'une invitation, le client prévenu une seule fois, fin du lien et facture qui impute une provision, note de la répartition et avoir d'acompte du même acompte, fin du lien et envoi d'un document du cabinet chez son client, l'envoi accepté ou refusé selon l'ordre, fin du lien et un message, une demande de documents, la remise d'un livrable ou d'un FEC ou une CA3 déposée par le cabinet pour son client, fin d'une déclaration et un dépôt de l'expert-comptable déclaré, sans interblocage, réactivation d'un cabinet parti pendant la tâche du départ, puis naissance d'un lien, le lien neuf gardé sans aucun avis du départ et les liens du départ tous finis, sans interblocage ni écart à la nuit, réactivation d'un cabinet parti, puis naissance d'un lien nouveau avec un client dont le lien du départ n'est pas encore fini, et tâche du départ, le lien du départ fini une seule fois, sans interblocage, tâche du départ et retrait d'une invitation ou refus d'une demande par le cabinet, levée de la suspension du cabinet et fin d'un lien décidée du côté du client, sans interblocage, tâche du départ, dont la transaction commence avant celle de la naissance, et naissance d'un lien, jugée au dernier instant du jour d'effet, qui tient déjà le verrou partagé de la société du cabinet, ce lien fini par la tâche, naissance d'un lien dont la transaction commence avant celle du passage « Résiliée » et qui n'obtient le verrou partagé de la société du cabinet qu'après une réactivation, ce lien gardé par la tâche qui tourne encore, fin du lien et fermeture, puis fin du lien et réouverture, d'un établissement où le dossier a une fiche, sans écart à la nuit, fermeture d'un établissement et avoir sur une facture de cet établissement, deux « Depuis un dossier » du même dossier dans le même établissement, deux notes de la même répartition, en même temps ;
>   - l'isolation : fiche d'un autre établissement du cabinet, dossier d'un autre cabinet, client d'un autre cabinet ;
>   - en navigateur (`tests/Browser`), chaque geste de la fenêtre « Inviter un client », de la liste des invitations, de la page de l'invitation, de « Reprendre l'identité du dossier », des deux choix de l'« À faire » de la fin de la relation et de son rappel, de la note du refus de la mission, de la répartition d'une provision, notée depuis sa facture ou son reçu d'acompte, de « Quitter PILIQI », et la date d'un départ confirmé sur la page de l'invitation, la page de rattachement, la fenêtre où une société ajoute « Votre comptable », la fiche du cabinet choisi dans la page où une société désigne elle-même un cabinet et la fenêtre où le cabinet accepte une demande.

**Raison** : Fichier nouveau, suite de cabinets.md (39 989 caractères après le lot, trop plein pour ces règles) : clé paths identique à celle de cabinets.md, ligne du tableau de CLAUDE.md (point CL48). Contenu : première puce, décision de l'éditeur (option A : le cabinet ne travaille et ne facture qu'avec ses clients liés, rien ne naît pour un client hors de PILIQI) ; le reste, options a de Claude marquées « option recommandée » : définition du client lié et client suspendu (Q11, C2, N5), garde « client lié » et son refus (N3, C4, C17, PO14, critique-du-releve § 2.6), fiche et facture tapée sans lettre signée (QW30-10, option a), fenêtre « Inviter un client » et invitation d'un SIREN qui s'inscrit (K3, K4, N2, PO2 a, C23 ; C19 posée en QW30-11), texte de la page de l'invitation avec la commission et chaque prix lu à l'affichage (C12, étude de déontologie § 4.3), causes et messages de la fin d'un lien (K1, K2, C6 à C9, critique du plan B7), effets par renvois (N10), départ d'un cabinet (K5, E4 option a, QW30-7 et QW30-8 options a ; DROIT-a et DROIT-d : décret n° 2012-432, art. 156, RGPD, art. 28, § 3, g), tests de toutes ces règles (protocole n° 3). Aucun prix écrit : chaque prix est lu à l'affichage. À la fusion : (1) départ et révocation du cabinet : sa société passe en lecture seule au jour où les liens finissent, si bien que personne ne peut plus noter la fin de la relation que demande `equipe-du-cabinet.md` (l. 76, G2) ; sans date, l'effacement de la vigilance par PILIQI « à son terme » (QW30-8, option a) n'aurait jamais lieu ; la date où le lien prend fin en tient lieu pour PILIQI, le cabinet gardant lui-même la vigilance de son export cinq ans après la fin réelle de la relation ; (2) radiation de l'Ordre : la société du cabinet radié n'est pas en lecture seule (« Fin du lien et honoraires » ne vise que le départ et la révocation), l'« À faire » de la provision ou du crédit y naît donc, et la puce des gestes permis dit qu'ils le restent dans ses établissements ; `cabinets.md` l. 35, qui ne laissait au cabinet qui n'est plus vérifié que la fin de ses liens et le retrait de ses invitations, y renvoie maintenant ; (3) les tests de ces deux points s'ajoutent à la liste « Tests ». Tour 1 : (T1-1) « Restent permis » s'accorde avec `cabinets.md` l. 31, qui dit maintenant « hors ses factures » ; (T1-2) la page de l'invitation retrouve la phrase « Votre abonnement permet à [Cabinet] de suivre votre dossier dans PILIQI sans frais pour lui » (C12, étude de déontologie § 4.3), sans prix ; (T1-5) les gestes permis le lien fini demandent aussi que l'établissement de la facture ne soit pas en lecture seule (`societe-et-etablissements.md` l. 18), et ce qui reste dans un établissement fermé se règle hors de PILIQI, l'« À faire » se fermant pour lui (C10, option a) ; (T1-7) la garde vise l'émission d'un brouillon, numéroté seulement à son émission (`documents-de-vente.md` l. 25), et un brouillon du dossier se supprime seulement à la fin du lien, sans entrée nouvelle dans la liste fermée des effacements ; (T1-8) l'identité de la fiche d'un client lié ne se saisit jamais et sa référence au dossier ne change pas, malgré « Clients : modifier » (`catalogue.md` l. 28) ; (T1-9) l'invitation d'un SIREN qui s'inscrit lui-même devient caduque, « Close » sans la raison, comme le disent déjà `isolation-cabinets.md` l. 65 et `cabinets.md` l. 46 : C19, option a de la critique, que `decisions-de-claude.md` retient, en ferait une demande de rattachement, contre `equipe-du-cabinet.md` l. 60 (décision de l'éditeur : seul l'envoi apprend au cabinet l'inscription) et `isolation-et-lectures.md` l. 83, sans écriture hors portée prévue ; une recommandation ne remplaçant jamais une décision de l'éditeur déjà écrite, la conversion devient l'option b de QW30-11 ; (T1-12) le serveur exige aussi un cabinet actif et vérifié (`cabinets.md` l. 33 et 35), et le refus qui tient au cabinet dit son propre état ; (T1-22) la société ne lit jamais le motif d'un refus de la mission (CMF, L. 561-18, à relire : W30-9) ; (T1-23) verrous du départ : la naissance d'un lien verrouille en partage la société du cabinet après la société cliente (`cabinets.md` l. 42 la verrouille « d'abord »), le départ la verrouille en écriture, puis finit chaque lien dans sa propre transaction, dans le même ordre que toute fin d'un lien, ce qui évite tout interblocage ; paires de concurrence et gestes en navigateur ajoutés ; (T1-25) chaque client est prévenu dès la confirmation, avec la date d'effet, à l'annulation et au jour d'effet (décret n° 2012-432, art. 156) ; (T1-26) « Effacer maintenant » ne s'appuie que sur le RGPD, art. 28, § 3, g, l'art. 163, dernier alinéa, visant la transmission du dossier au successeur ; (T1-29) la liste et l'e-mail du départ disent que l'encaissement d'une facture encore due après la date d'effet se déclare hors de PILIQI (`facture-electronique.md` l. 52 à 54) ; (T1-31) le message du départ ne promet plus que ce qui est remis et dit que le cabinet transmet le reste hors de PILIQI (QW30-12) ; (T1-10, T1-17, T1-18, T1-28) tests de la vigilance par relation, du rattachement sans établissement ouvert, de la reliaison et du rappel de chaque année. `cabinets.md` passe à 39 969 caractères (T1-1 et T1-3). Tour 2 : (T2-1) « Restent permis » : ce qui reste dans un établissement fermé sort de l'« À faire » tant qu'il l'est et y revient à sa réouverture, jamais noté réglé, la fermeture pouvant être temporaire ; au départ, le reste se règle hors de PILIQI tant que la société est en lecture seule, et la réactivation recalcule le montant à régler ; (T2-2) la fin d'un lien du départ verrouille aussi le dossier, après le lien, et la tâche met à zéro les autres dossiers ; (T2-3) la naissance d'un lien relit, sous le verrou partagé de la société du cabinet, la date d'un départ confirmé : tout client lié après la confirmation reçoit son avis à la naissance du lien, par tout chemin (rattachement d'une déclaration et demande acceptée par le cabinet compris), et les trois pages où un client décide d'un lien, comme la fenêtre où le cabinet accepte une demande, disent la date ; la confirmation ne ferme aucune invitation ni demande, ce qui ne se déferait pas si le départ s'annulait ; (T2-7) l'invitation devient caduque à la création de la société qui prend le SIREN, dans sa transaction (`inscription-et-verification.md` l. 40 ; `isolation-cabinets.md` l. 65, « désormais inscrit »), et non plus à sa validation ; (T2-4) test de la reliaison ; tests et paires de concurrence de chacun. Le chiffre de `cabinets.md` après le lot passe à 39 989 avec T2-8. Tour 3 : (T3-1) la tâche du départ ne met plus à zéro le montant à régler des autres dossiers : chaque fin d'un lien le tient comme toute fin d'un lien (`tables-de-la-base-suite.md`, « Lectures de la fin du lien »), ce qui annule la mise à zéro du tour 2 ; tests de la fermeture d'un établissement d'un cabinet parti ou révoqué, une provision y restant, et de la réactivation pendant la tâche du départ (un cabinet révoqué ne se réactive pas, `abonnements.md` l. 81) ; (T3-3) le message du jour d'effet ne promet plus de remise au nom du cabinet : ce qu'il n'a pas encore remis « se règle avec lui hors de PILIQI », le cabinet pouvant envisager de retenir ses travaux faute de paiement de ses honoraires, après en avoir informé le président du conseil régional de l'ordre (décret n° 2012-432, art. 168 ; `cabinets.md` l. 71), en accord avec QW30-12, option a ; (T3-5, T3-7) paires de concurrence de la note de la répartition et de l'avoir d'acompte du même acompte, et de la fin du lien et d'un envoi du cabinet chez son client ; (T3-6) la date d'un départ confirmé s'affiche aussi sur la fiche du cabinet choisi dans la page où une société désigne elle-même un cabinet vérifié (`cabinets.md` l. 55, plein, d'où sa place ici), qui sans elle n'apprenait le départ qu'après l'acceptation du cabinet ; tests du geste, en navigateur compris. Tour 4 : (T4-1) paires de concurrence de la fin du lien et d'un message, d'une demande de documents, de la remise d'un livrable ou d'un FEC ou d'une CA3 déposée par le cabinet, et de la fin d'une déclaration et d'un dépôt de l'expert-comptable déclaré, sans interblocage, la ligne de la société cliente que tiennent d'abord les gestes d'un lien se prenant en `FOR NO KEY UPDATE` (`tables-de-la-base-suite.md`, « Verrous d'un dossier ») ; (T4-2) la tâche du départ ne finit que les liens nés avant que la société du cabinet passe « Résiliée » : le départ ne vise que les liens qui existent au jour d'effet (K5, E4), et « un cabinet réactivé ne retrouve aucun lien » (l. 53) veut que ceux-là finissent tous, même après une réactivation le jour même (`abonnements.md` l. 81) ; aucun lien ne naît tant que la société est « Résiliée », la naissance relisant que le cabinet est actif, et ce critère se recalcule si la tâche s'arrête puis reprend ; un lien né après une réactivation n'est jamais touché et son client ne reçoit aucun avis du départ (l. 48 et 52 : voir Tour 5, T5-3) ; l'autre voie, refuser la réactivation d'un cabinet parti tant qu'un lien du départ reste à finir, changerait la réactivation le jour même et demanderait une alerte nouvelle et son image ; test de concurrence de la réactivation pendant la tâche, puis de la naissance d'un lien ; (T4-3) paire de concurrence de la fin du lien et de la fermeture, puis de la réouverture, d'un établissement où le dossier a une fiche, sans écart à la nuit, la fin du lien posant la colonne du montant à régler selon l'état des établissements qu'elle lit (T3-2). Tour 5 : (T5-1) paires de concurrence, sans interblocage, la ligne de la société du cabinet que verrouillent en écriture « Quitter PILIQI », son annulation, la tâche du départ ou de la révocation, la levée de la suspension et la réactivation se prenant en `FOR NO KEY UPDATE` (`tables-de-la-base-suite.md`, « Verrous d'un dossier ») : la réactivation pendant la tâche du départ, désormais « sans interblocage ni écart à la nuit », la tâche du départ et un retrait d'invitation ou un refus de demande par le cabinet, et la levée de la suspension du cabinet et une fin de lien décidée du côté du client, course que la relecture nomme avec les deux autres ; (T5-2) l. 48 : l'instant de la naissance d'un lien et celui du passage « Résiliée » se prennent à l'horloge de la base (`clock_timestamp()`), chacun après le verrou de la ligne de la société du cabinet, celui du passage restant gardé après une réactivation : l'ordre des deux verrous, qui s'excluent, donne l'ordre des deux instants, et le critère se relit si la tâche s'arrête puis reprend ; la clause suit « un lien né après une réactivation n'est jamais touché », au lieu d'être mise juste après « Résiliée », pour que « chacun dans sa propre transaction, qui verrouille la société cliente » reste attaché aux liens ; les deux colonnes sont déclarées dans `tables-de-la-base-suite.md` (« Instants du départ d'un cabinet ») ; tests : en concurrence (l. 66), la tâche du départ et une naissance qui tient déjà le verrou partagé de la société du cabinet, ce lien fini par la tâche ; au départ (l. 64), la tâche arrêtée puis reprise après une réactivation, qui ne finit que les liens nés avant le passage ; (T5-3) l'avis à la naissance d'un lien n'est dû que pour un départ confirmé qui n'a pas encore pris effet : l. 48, « s'il est confirmé et n'a pas encore pris effet », et l. 52, « lié après la confirmation et avant que le départ prenne effet » ; la relecture proposait « avant le jour d'effet », mais le départ prend effet à la fin du jour choisi (l. 47) : un client lié ce jour-là, dont le lien finit le soir même, doit être prévenu, comme les pages qui disent la date jusqu'au jour d'effet, et la borne est celle de la l. 48 ; un client lié après une réactivation ne lit plus d'avis à la naissance, ce que teste déjà la l. 66 ; la raison du tour 4 disait à tort que la l. 52 suivait la l. 48 pour cet avis : son renvoi à « Verrous du départ » ne vaut que pour l'avis du jour d'effet ; test au départ (l. 64) : un client lié après la confirmation et avant que le départ prenne effet, le jour d'effet compris, prévenu à la naissance. Tour 6 : (T6-1) l. 48 : un lien né avant le dernier passage « Résiliée » de son cabinet ne s'ouvre plus au cabinet, même avant que la tâche l'ait fini : la tâche passe la société du cabinet « Résiliée » dans sa première transaction puis finit les liens un par un, et le propriétaire peut réactiver dès ce passage, le jour même (`abonnements.md` l. 81), le cabinet redevenant actif (`cabinets.md` l. 35) ; tant que la tâche n'avait pas atteint un lien du départ, `verrouiller_lien_actif` le rendait et la relecture du lien (`isolation-et-lectures.md` l. 51) le trouvait actif : le cabinet réactivé pouvait lire chez ce client, y écrire et lui facturer après le jour où ce lien devait finir, contre K5, la l. 53 (« un cabinet réactivé ne retrouve aucun lien ») et E1, version stricte ; la phrase commence par le lien qu'elle vise, et non par « tant que la tâche ne l'a pas fini », qui, placé après « un lien né après une réactivation n'est jamais touché », se serait rattaché à ce lien-là ; la tâche et les gestes du client ne changent pas ; la comparaison des deux instants est dans `tables-de-la-base-suite.md` (« Instants du départ d'un cabinet ») et la relecture la nomme à `isolation-et-lectures.md` l. 51 ; test au départ (l. 64) : entre la réactivation et la reprise de la tâche, une facture, un message, un dépôt et une lecture du cabinet sur un lien du départ refusés avec le message d'un lien fini, puis ce lien fini par la tâche, et, de l'autre côté de la limite, un lien né après la réactivation et ceux d'un cabinet jamais passé « Résiliée » ouverts ; l'autre voie, laisser la réactivation finir elle-même les liens du départ qui restent, allongerait la réactivation et toucherait à « le jour même » (`abonnements.md` l. 81) : elle n'est pas prise ; (T6-2) l. 48 : la naissance est refusée depuis l'effet d'un départ jusqu'à la réactivation, même avant que la tâche passe la société « Résiliée » : le départ prend effet à la fin du jour choisi (l. 47), mais la société n'est écrite « Résiliée » que par la tâche, qui passe après ; lu sur l'état écrit, un lien né dans cet intervalle ne recevait aucun avis à sa naissance, le départ ayant pris effet, et la tâche le finissait quelques minutes plus tard en écrivant au client une date de fin antérieure à sa naissance, contre K5 (« clients prévenus ») et la l. 53 ; « jusqu'à la réactivation » est nécessaire : sans cette borne, un départ déjà effectif refuserait toute naissance après une réactivation, contre la fin de la l. 48 et le test de la l. 66 ; l'avis de la l. 52 reste juste, toute naissance permise avant une réactivation l'étant avant l'effet ; test au départ (l. 64) : au premier instant du lendemain du jour d'effet, la tâche pas encore passée, la naissance refusée par chaque chemin, l'autre côté de la limite que fixe déjà « le jour d'effet compris » ; (T6-5) l. 66 : « sans interblocage » pour la paire « départ et naissance d'un lien », l'invitation et la demande de lien prenant place dans l'ordre des verrous, entre la société du cabinet et le lien (`tables-de-la-base-suite.md`, « Verrous d'un dossier ») ; (T6-6) l. 66 : `now()` donne l'heure du début de la transaction, si bien que seul l'ordre où commencent les deux transactions distingue `now()` de `clock_timestamp()` ; les deux tests le fixent : la tâche du départ dont la transaction commence avant celle d'une naissance qui tient déjà le verrou partagé, ce lien fini par la tâche, et une naissance dont la transaction commence avant celle du passage et qui n'obtient ce verrou qu'après une réactivation, ce lien gardé par la tâche qui tourne encore ; écart de la lettre : le premier test dit la naissance « jugée au dernier instant du jour d'effet » : la tâche ne commence qu'après l'effet, si bien qu'une naissance dont la transaction commence après la sienne est elle aussi jugée après l'effet et, depuis T6-2, refusée ; le test fige l'heure de l'application de la naissance au dernier instant du jour d'effet, comme le permet `outillage.md` l. 66, pendant que l'ordre des transactions est celui de la base : c'est l'écart d'horloge entre un serveur de l'application et la base que `clock_timestamp()` rend sans effet ; ce test remplace celui du tour 5, qui ne fixait pas l'ordre des deux transactions ; décisions techniques, sans argent ni droit d'un tiers : aucune question. Tour 7 : (T7-4) l. 48 : un cabinet dont le départ a pris effet n'est plus actif (`cabinets.md`), même avant que la tâche passe sa société « Résiliée », jusqu'à sa réactivation : le jour d'effet est la date de fin annoncée au client (« prendra fin ce jour-là », puis « a pris fin le JJ/MM/AAAA »), mais la société du cabinet n'est écrite « Résiliée » que par la tâche, qui passe après ; le cabinet, encore actif dans cet intervalle, pouvait émettre une facture datée du lendemain, après la fin annoncée, contre E1, version stricte, et la l. 50 (« au jour où le départ prend effet, sa société passe en lecture seule ») ; une seule définition suffit : le serveur exige déjà un cabinet actif et vérifié pour toute fiche et toute facture (l. 21) et `cabinets.md` un cabinet actif pour toute lecture et tout geste chez le client, et la l. 22 dit le message ; la naissance, qui relit qu'il est actif, reste refusée ; c'est la remarque R1 de `reponses-tour6.md`, réglée ; test au départ (l. 64) : une facture permise au dernier instant du jour d'effet et refusée au premier instant du lendemain, la tâche pas encore passée, avec le message de son propre état ; test de concurrence (l. 66) : « départ et facture au jour d'effet », que `proposition.md` annonçait sans règle, la facture émise ou refusée selon l'ordre ; (T7-2) l. 48 : après une réactivation, la liste tient pour non lié un client dont le lien du départ n'est pas encore fini, si bien que le cabinet peut l'inviter, l'invitation devenant une demande de rattachement ; si le client acceptait avant la tâche, l'index unique partiel « au plus un lien actif » (`cabinets.md` l. 42) et l'unicité (societe_id, siren) des dossiers s'y opposaient, le dossier encore « lié » n'étant pas relié (`equipe-du-cabinet.md` l. 61) et `cabinets.md` l. 41 ne faisant finir le lien précédent que par le lien d'un autre cabinet : le cas finissait en erreur technique ; la naissance d'un lien nouveau entre ce cabinet et ce client met donc d'abord fin à ce lien du départ, comme le ferait la tâche, avec les effets d'une fin décidée du côté du cabinet, puis relie le dossier, dans l'ordre des verrous (`tables-de-la-base-suite.md`, « Verrous d'un dossier ») : c'est `cabinets.md` l. 41 étendu au même cabinet ; la tâche, qui ne finit que les liens actifs, passe ensuite ce lien sans y toucher ; écart de la lettre : « dans la transaction de cette naissance » au lieu de « dans sa propre transaction », que la même ligne emploie pour la transaction de chaque lien de la tâche ; l'autre voie, refuser la naissance avec un message au cabinet et au client, n'est pas prise : elle laisserait au client et au cabinet un geste à refaire, et la voie prise ne fait que ce que la tâche aurait fait quelques minutes plus tard, sans changer aucune décision de l'éditeur ni toucher à l'argent ou au droit d'un tiers ; tests au départ (l. 64) : une écriture de production et une ligne d'« Honoraires à facturer » du cabinet refusées sur le dossier d'un lien du départ que la tâche n'a pas encore fini, même par une requête forgée, une réponse du client acceptée tant que ce lien n'est pas fini, de l'autre côté de la limite, et un lien nouveau avec ce client qui met d'abord fin au lien du départ, puis relie son dossier, sans erreur technique ; test de concurrence (l. 66) : réactivation, puis naissance d'un lien nouveau avec un client dont le lien du départ n'est pas encore fini, et tâche du départ, le lien du départ fini une seule fois, sans interblocage ; décisions techniques, sans argent ni droit d'un tiers : aucune question.

### `.claude/rules/cabinets.md`

#### Ligne 17 [cb17]

**Ce qui change**

- après « …établissements de son client : voir » : − « `cabinet-hors-des-etablissements.md`, où ce fichier s'est partagé le 15/12/2026 pour rester sous 40 000 caractères. » ; + « `cabinet-hors-des-etablissements.md` ; seulement ses clients liés, invitation d'un client, fin d'un lien et départ d'un cabinet : voir `cabinets-suite.md`. »

**Avant**

> - Le cabinet hors des établissements de son client : voir `cabinet-hors-des-etablissements.md`, où ce fichier s'est partagé le 15/12/2026 pour rester sous 40 000 caractères.

**Après**

> - Le cabinet hors des établissements de son client : voir `cabinet-hors-des-etablissements.md` ; seulement ses clients liés, invitation d'un client, fin d'un lien et départ d'un cabinet : voir `cabinets-suite.md`.

**Raison** : Renvoi seul vers le fichier nouveau cabinets-suite.md (règle des fichiers sous 40 000 caractères : renvoi seulement s'il y a la place) ; la phrase d'historique (date du partage) se retire, aucun fichier ne gardant d'historique ; « Le cabinet hors des établissements de son client : voir `cabinet-hors-des-etablissements.md` » reste mot pour mot. Texte exact du plan (écart +40).

#### Ligne 24 [cb24]

**Ce qui change**

- après « …activité, et y facture ses honoraires » : + « à ses seuls clients liés »

**Avant**

>   - Établissement et honoraires : comme toute société, un cabinet naît avec au moins un établissement (son siège, et ses bureaux s'il en a plusieurs), sans aucune activité, et y facture ses honoraires comme le font les experts-comptables, avec le même moteur que toute vente de PILIQI (numérotation de l'établissement, calcul ligne par ligne, avoirs, paiements, relances, caisse sécurisée et clôtures, facture électronique par sa plateforme agréée), sans caisse ni rien de ce que lui retire « Ce que voit un cabinet », ci-dessous (décision de l'éditeur, précisée par Claude, option recommandée).

**Après**

>   - Établissement et honoraires : comme toute société, un cabinet naît avec au moins un établissement (son siège, et ses bureaux s'il en a plusieurs), sans aucune activité, et y facture ses honoraires à ses seuls clients liés comme le font les experts-comptables, avec le même moteur que toute vente de PILIQI (numérotation de l'établissement, calcul ligne par ligne, avoirs, paiements, relances, caisse sécurisée et clôtures, facture électronique par sa plateforme agréée), sans caisse ni rien de ce que lui retire « Ce que voit un cabinet », ci-dessous (décision de l'éditeur, précisée par Claude, option recommandée).

**Raison** : Décision de l'éditeur : le cabinet facture ses honoraires à ses seuls clients liés (B2, C2) ; la marque de la ligne, décision de l'éditeur précisée par Claude, couvre l'ajout ; « Établissement et honoraires » reste. Texte exact du plan (écart +25).

#### Ligne 26 [cb26] — questions : QW30-10

**Ce qui change**

- après « …La fiche client de son établissement » : − « se crée depuis la lettre de mission du dossier, » ; + « ne naît que du dossier d'un client lié (décision de l'éditeur), »
- après « …client (dénomination, SIREN, adresse) lue dans » : − « le dossier et, pour un client lié, dans son identité légale, ou se tape pour un client qui n'est pas sur PILIQI. Dans un établissement du cabinet, » ; + « son identité légale ; »
- après « …du cabinet, « Nouveau client » » : − « propose d'abord » ; + « n'y propose que »
- après « …d'abord « Depuis un dossier », » : − « la » ; + « sans »
- après « …», la saisie à la main » : − « restant possible » ; + « ni import (voir `cabinets-suite.md`) »
- après « …restant possible (décision de Claude, option » : − « recommandée). » ; + « recommandée, QW30-10). »

**Avant**

>     - La fiche client de son établissement se crée depuis la lettre de mission du dossier, avec l'identité du client (dénomination, SIREN, adresse) lue dans le dossier et, pour un client lié, dans son identité légale, ou se tape pour un client qui n'est pas sur PILIQI. Dans un établissement du cabinet, « Nouveau client » propose d'abord « Depuis un dossier », la saisie à la main restant possible (décision de Claude, option recommandée).

**Après**

>     - La fiche client de son établissement ne naît que du dossier d'un client lié (décision de l'éditeur), avec l'identité du client (dénomination, SIREN, adresse) lue dans son identité légale ; « Nouveau client » n'y propose que « Depuis un dossier », sans saisie à la main ni import (voir `cabinets-suite.md`) (décision de Claude, option recommandée, QW30-10).

**Raison** : Décision de l'éditeur, option A : aucune fiche hors des clients liés (la fiche ne naît que du dossier d'un client lié) ; QW30-10, option a : la fiche naît du dossier, sans lettre de mission signée dans PILIQI ; la saisie à la main et l'import disparaissent (A1, C3, N3). Texte exact du plan (écart -78).

#### Ligne 31 [cb31]

**Ce qui change**

- après « …  - Un cabinet validé » : − « crée et travaille ses dossiers non liés avant sa vérification » ; + « n'a, avant sa première vérification, ni dossier ni client lié »
- après « …invitations et demandes de lien encore » : − « ouvertes. » ; + « ouvertes, hors ses factures (voir plus bas, décision de Claude). »

**Avant**

>   - Un cabinet validé crée et travaille ses dossiers non liés avant sa vérification ; tant qu'il n'est pas validé, contrôlé 69.20Y ou 69.20Z, vérifié à l'Ordre et actif, il n'invite, ne lie ni ne lit aucun client, et son propriétaire peut seulement mettre fin à ses liens et retirer ses invitations et demandes de lien encore ouvertes. Suspendu ou fermé, il suit aussi les règles de la suspension et de la fermeture d'une société.

**Après**

>   - Un cabinet validé n'a, avant sa première vérification, ni dossier ni client lié ; tant qu'il n'est pas validé, contrôlé 69.20Y ou 69.20Z, vérifié à l'Ordre et actif, il n'invite, ne lie ni ne lit aucun client, et son propriétaire peut seulement mettre fin à ses liens et retirer ses invitations et demandes de lien encore ouvertes, hors ses factures (voir plus bas, décision de Claude). Suspendu ou fermé, il suit aussi les règles de la suspension et de la fermeture d'une société.

**Raison** : Décision de l'éditeur, option A : aucun dossier hors d'un lien, et aucun lien avant la vérification (même ligne) ; « première » couvre la vérification refaite après une correction du SIREN, ses liens restant (l. 33) ; « Un cabinet validé », cité par la l. 35, reste (A3, PO6, critique du plan B1). Texte exact du plan (écart 0). Tour 1 (T1-1, bloquant) : la ligne, règle sans marque, ne laissait au cabinet qui n'est pas vérifié à l'Ordre et actif que la fin de ses liens et le retrait de ses invitations ; la l. 35 et « Restent permis » de `cabinets-suite.md` lui permettent les gestes sur ses factures une fois le lien fini (avoir, paiement noté, répartition d'une provision, avoir d'acompte, crédit imputé ou remboursé) ; sans « hors ses factures », la règle sans marque primait et l'« À faire » de la provision ou du crédit d'un cabinet radié ne se fermait jamais. Le renvoi « voir plus bas » mène à la l. 35, qui porte la marque de Claude. Tour 2 (T2-8) : « hors ses factures » est une décision de Claude ajoutée dans une ligne sans marque ; elle porte maintenant sa marque, pour ne pas se lire comme venant de l'éditeur ; `cabinets.md` passe à 39 989 caractères et ne prend plus rien.

#### Ligne 34 [cb34] — questions : E4

**Ce qui change**

- après « …et cabinet prévenus ; sa suspension » : − « ou sa résiliation suspend seulement l'accès. » ; + « suspend seulement l'accès ; son départ : voir `cabinets-suite.md` (départ : décision de Claude, option recommandée). »

**Avant**

>   - Sa révocation, ou sa radiation de l'Ordre constatée par l'éditeur, met fin à tous ses liens, clients et cabinet prévenus ; sa suspension ou sa résiliation suspend seulement l'accès.

**Après**

>   - Sa révocation, ou sa radiation de l'Ordre constatée par l'éditeur, met fin à tous ses liens, clients et cabinet prévenus ; sa suspension suspend seulement l'accès ; son départ : voir `cabinets-suite.md` (départ : décision de Claude, option recommandée).

**Raison** : K5 et E4, option a appliquée en attendant la réponse : le cabinet n'a plus de « Résilier » ; son départ (« Quitter PILIQI ») met fin à tous ses liens, le détail étant dans cabinets-suite.md, « Départ d'un cabinet » ; sa suspension suspend seulement l'accès, comme avant. Texte exact du plan (écart +88). Tour 1 (T1-3) : la marque est bornée au départ (« départ : décision de Claude, option recommandée »), pour que la révocation, la radiation et la suspension restent lues comme règles de l'éditeur et qu'une réponse à E4 ne fasse récrire que le départ ; l'option a d'E4, qui remplace la part « résiliation » d'une règle de l'éditeur, est écrite parce que la tâche le commande et qu'E4 le pose à l'éditeur ; la forme courte renvoie à `cabinets-suite.md`, « Départ d'un cabinet », et rend 16 caractères à `cabinets.md` pour la l. 31.

#### Ligne 35 [cb35]

**Ce qui change**

- après « …plus que mettre fin à ses » : − « liens et » ; + « liens, »
- après « …ouvertes (ci-dessus, « Un cabinet validé » : − « crée et travaille » ; + « ») et faire sur ses factures les gestes permis le lien fini (voir `cabinets-suite.md`, « Seulement ses clients liés »

**Avant**

>     - Un lien est actif de sa naissance (acceptation d'une invitation ou d'une demande, rattachement d'une déclaration, ajout de « Votre comptable » par une société dont l'invitation est « En attente ») à sa fin ; un cabinet est actif quand il n'est ni suspendu, ni résilié, ni révoqué, ni clos, ni effacé, le seul fait qu'aucun de ses établissements n'est ouvert ne le rendant jamais inactif (voir « Abonnements · forfait et fonctions », « Un cabinet d'expertise comptable ») ; une lecture ou un geste du cabinet chez son client exige un lien actif et un cabinet actif, et un signataire valable du dossier pour ceux que les règles en font dépendre (voir « Équipe et dossiers du cabinet », « Signataire » et « Sans signataire valable ») ; d'un cabinet qui n'est pas actif ou pas vérifié, envers ses clients, son propriétaire ne fait plus que mettre fin à ses liens et retirer ses invitations et demandes de lien encore ouvertes (ci-dessus, « Un cabinet validé crée et travaille ») (décision de Claude, option recommandée).

**Après**

>     - Un lien est actif de sa naissance (acceptation d'une invitation ou d'une demande, rattachement d'une déclaration, ajout de « Votre comptable » par une société dont l'invitation est « En attente ») à sa fin ; un cabinet est actif quand il n'est ni suspendu, ni résilié, ni révoqué, ni clos, ni effacé, le seul fait qu'aucun de ses établissements n'est ouvert ne le rendant jamais inactif (voir « Abonnements · forfait et fonctions », « Un cabinet d'expertise comptable ») ; une lecture ou un geste du cabinet chez son client exige un lien actif et un cabinet actif, et un signataire valable du dossier pour ceux que les règles en font dépendre (voir « Équipe et dossiers du cabinet », « Signataire » et « Sans signataire valable ») ; d'un cabinet qui n'est pas actif ou pas vérifié, envers ses clients, son propriétaire ne fait plus que mettre fin à ses liens, retirer ses invitations et demandes de lien encore ouvertes (ci-dessus, « Un cabinet validé ») et faire sur ses factures les gestes permis le lien fini (voir `cabinets-suite.md`, « Seulement ses clients liés ») (décision de Claude, option recommandée).

**Raison** : Seul le renvoi final change, parce que la l. 31 change (point cb31) : « (ci-dessus, « Un cabinet validé ») » ; la part du lot 1 et les marques restent (A4). Texte exact du plan (écart -18). À la fusion : un cabinet radié de l'Ordre n'est plus vérifié, et ses liens prennent fin ; sa société n'est pas en lecture seule (« Fin du lien et honoraires » ne vise que le départ et la révocation), l'« À faire » de la provision ou du crédit y naît donc ; la ligne, qui ne lui laissait que la fin de ses liens et le retrait de ses invitations, aurait refusé les gestes qui le ferment (note de la répartition, avoir d'acompte, imputation et remboursement noté d'un crédit), que `cabinets-suite.md` laisse permis ; elle y renvoie, sous la même marque, qui reste celle du lot 1. Tour 1 (T1-1) : la l. 31 dit maintenant « hors ses factures (voir plus bas) », qui mène ici : les deux lignes s'accordent.

#### Ligne 39 [cb39]

**Ce qui change**

- après « …compris : ses dossiers, liés ou » : − « non, » ; + « au lien terminé, »

**Avant**

>   - L'espace du cabinet est un panneau à lui, distinct de l'espace d'administration d'une société et du panneau d'un établissement, le sien compris : ses dossiers, liés ou non, avec leur production et, pour un client lié, ses pièces dans « Ventes et achats » ; un tableau de bord qui réunit ses clients liés dans la limite de ce que chacun autorise ; son équipe ; ses invitations et ses liens. Il n'ouvre jamais un établissement d'un client.

**Après**

>   - L'espace du cabinet est un panneau à lui, distinct de l'espace d'administration d'une société et du panneau d'un établissement, le sien compris : ses dossiers, liés ou au lien terminé, avec leur production et, pour un client lié, ses pièces dans « Ventes et achats » ; un tableau de bord qui réunit ses clients liés dans la limite de ce que chacun autorise ; son équipe ; ses invitations et ses liens. Il n'ouvre jamais un établissement d'un client.

**Raison** : Décision de l'éditeur, option A : plus de dossier « non lié » ; un dossier est lié ou au lien terminé (A5, N4). Texte exact du plan (écart +12).

#### Ligne 43 [cb43]

**Ce qui change**

- après « …demande et met fin à un » : − « lien. » ; + « lien, que le signataire finit aussi par le refus de la mission (voir `cabinets-suite.md`) (décision de Claude, option recommandée). »

**Avant**

>   - Du côté du cabinet, seul son propriétaire voit les invitations et les demandes, invite, demande, accepte, refuse, retire une invitation ou une demande et met fin à un lien.

**Après**

>   - Du côté du cabinet, seul son propriétaire voit les invitations et les demandes, invite, demande, accepte, refuse, retire une invitation ou une demande et met fin à un lien, que le signataire finit aussi par le refus de la mission (voir `cabinets-suite.md`) (décision de Claude, option recommandée).

**Raison** : K2, option a : le refus de la mission, noté par le propriétaire ou le signataire, met fin au lien ; les causes de la fin et leurs messages sont dans cabinets-suite.md, « Causes de la fin d'un lien ». Texte exact du plan (écart +126).

#### Ligne 44 [cb44]

**Ce qui change**

- après « …  - Il invite » : − « depuis le dossier du client, » ; + « par « Inviter un client », »
- après « …dossier du client, uniquement par son » : − « SIREN et » ; + « SIREN, »
- après « …l'adresse e-mail à laquelle part le » : − « lien, » ; + « lien et l'établissement de facturation de son futur dossier (décision de l'éditeur, précisée par Claude, option recommandée), »

**Avant**

>   - Il invite depuis le dossier du client, uniquement par son SIREN et l'adresse e-mail à laquelle part le lien, en redonnant son mot de passe ; l'e-mail nomme le cabinet qui invite, et la personne qui reçoit le lien accepte ou refuse. Un cabinet a au plus une invitation ouverte par SIREN, sans aucune unicité dans tout le logiciel.

**Après**

>   - Il invite par « Inviter un client », uniquement par son SIREN, l'adresse e-mail à laquelle part le lien et l'établissement de facturation de son futur dossier (décision de l'éditeur, précisée par Claude, option recommandée), en redonnant son mot de passe ; l'e-mail nomme le cabinet qui invite, et la personne qui reçoit le lien accepte ou refuse. Un cabinet a au plus une invitation ouverte par SIREN, sans aucune unicité dans tout le logiciel.

**Raison** : Décision de l'éditeur (aucun dossier avant le lien), précisée par Claude (K3, K4, PO2 a, N2) : on invite par « Inviter un client », par le SIREN, l'adresse e-mail et l'établissement de facturation du futur dossier ; « uniquement » reste ; le reste du détail (proposé d'office, même fenêtre, aucun téléphone) est dans cabinets-suite.md. Texte exact du plan (écart +116).

#### Ligne 51 [cb51]

**Ce qui change**

- après « …», décision de Claude, option recommandée). » : − « L'e-mail et le téléphone que le cabinet a saisis dans son dossier ne remplissent que ce que ces registres ne donnent pas » ; + « L'adresse de l'invitation ne remplit que l'adresse e-mail »
- après « …ne donnent pas ; la personne » : − « les » ; + « la »
- après « …voit à l'activation, et le propriétaire » : − « les » ; + « la »
- après « …où il complète ce qui manque » : − « encore. » ; + « encore (décision de l'éditeur, précisée par Claude, option recommandée). »

**Avant**

>     - Les données légales de la société (dénomination, forme juridique, capital, immatriculation, adresse du siège, représentant légal, n° de TVA calculé depuis le SIREN) sont lues au registre national des entreprises (INPI) au moment de l'acceptation ou, quand il ne connaît pas l'entreprise, au répertoire Sirene, un registre injoignable faisant seulement réessayer plus tard (« Le registre des entreprises ne répond pas : rien n’a été créé. Réessayez plus tard. », décision de Claude, option recommandée). L'e-mail et le téléphone que le cabinet a saisis dans son dossier ne remplissent que ce que ces registres ne donnent pas ; la personne les voit à l'activation, et le propriétaire les corrige ensuite dans sa société, où il complète ce qui manque encore.

**Après**

>     - Les données légales de la société (dénomination, forme juridique, capital, immatriculation, adresse du siège, représentant légal, n° de TVA calculé depuis le SIREN) sont lues au registre national des entreprises (INPI) au moment de l'acceptation ou, quand il ne connaît pas l'entreprise, au répertoire Sirene, un registre injoignable faisant seulement réessayer plus tard (« Le registre des entreprises ne répond pas : rien n’a été créé. Réessayez plus tard. », décision de Claude, option recommandée). L'adresse de l'invitation ne remplit que l'adresse e-mail ; la personne la voit à l'activation, et le propriétaire la corrige ensuite dans sa société, où il complète ce qui manque encore (décision de l'éditeur, précisée par Claude, option recommandée).

**Raison** : Décision de l'éditeur (aucun dossier avant le lien), précisée par Claude (K3, PO7 a) : l'invitation ne porte plus de téléphone, seule son adresse remplit l'adresse e-mail de la société ; la marque du message du registre reste (A7). Texte exact du plan (écart 0).

#### Ligne 71 [cb71] — questions : E1

**Ce qui change**

- après « …comme toute facture, dans l'établissement du » : − « cabinet » ; + « cabinet, même après la fin du lien (décision de Claude, option recommandée) »

**Avant**

>     - Aucun geste de PILIQI ne lie un accès, une remise, une copie ni la fin d'un lien au paiement des honoraires : une facture d'honoraires impayée se relance comme toute facture, dans l'établissement du cabinet ; la rétention de ses travaux faute de paiement, que le cabinet ne peut envisager qu'après en avoir informé le président du conseil régional de l'ordre (décret n° 2012-432, art. 168), se règle hors de PILIQI (décision de Claude).

**Après**

>     - Aucun geste de PILIQI ne lie un accès, une remise, une copie ni la fin d'un lien au paiement des honoraires : une facture d'honoraires impayée se relance comme toute facture, dans l'établissement du cabinet, même après la fin du lien (décision de Claude, option recommandée) ; la rétention de ses travaux faute de paiement, que le cabinet ne peut envisager qu'après en avoir informé le président du conseil régional de l'ordre (décret n° 2012-432, art. 168), se règle hors de PILIQI (décision de Claude).

**Raison** : Fin du lien et honoraires (K7, E1 version stricte, option a de Claude) : une facture déjà émise reste relançable après la fin du lien ; la marque existante reste en fin de ligne (A10). Texte exact du plan (écart +68).

#### Ligne 101 [cb101]

**Ce qui change**

- après « …  - Il garde : » : − « clients, » ; + « clients liés, »

**Avant**

>   - Il garde : clients, factures d'honoraires et provisions sur honoraires, avoirs, paiements (espèces notées depuis la facture, sous leurs plafonds, dans « Hors des caisses »), relances, débours, services, « Factures d'achat » réduite aux factures reçues, notes de frais et indemnités kilométriques, caisse sécurisée (« Registre sécurisé ») et « Clôtures » faites d'elles-mêmes, e-reporting, facture électronique, paiement en ligne, « Équipe de l'établissement », « Réglages des factures » (les paramètres « Factures et devis » de tout établissement, sans ce qui touche aux devis), « Télécharger les documents » (factures, avoirs, paiements, clôtures, factures reçues) et « Données personnelles » ; la loi lui garde le registre et les clôtures dès qu'il note le paiement d'un particulier (CGI, art. 286, I, 3° bis) et les espèces, qu'il ne peut refuser (code pénal, R. 642-3).

**Après**

>   - Il garde : clients liés, factures d'honoraires et provisions sur honoraires, avoirs, paiements (espèces notées depuis la facture, sous leurs plafonds, dans « Hors des caisses »), relances, débours, services, « Factures d'achat » réduite aux factures reçues, notes de frais et indemnités kilométriques, caisse sécurisée (« Registre sécurisé ») et « Clôtures » faites d'elles-mêmes, e-reporting, facture électronique, paiement en ligne, « Équipe de l'établissement », « Réglages des factures » (les paramètres « Factures et devis » de tout établissement, sans ce qui touche aux devis), « Télécharger les documents » (factures, avoirs, paiements, clôtures, factures reçues) et « Données personnelles » ; la loi lui garde le registre et les clôtures dès qu'il note le paiement d'un particulier (CGI, art. 286, I, 3° bis) et les espèces, qu'il ne peut refuser (code pénal, R. 642-3).

**Raison** : Décision de l'éditeur : le cabinet ne facture que ses clients liés (B3, C2, C18 a) ; la phrase de la loi (registre, clôtures, espèces) reste, un entrepreneur individuel lié pouvant payer comme particulier. Texte exact du plan (écart +5).

### `.claude/rules/catalogue.md`

#### Ligne 75 [ca75]

**Ce qui change**

- après « …vente, dans une fenêtre, sans la » : − « quitter. » ; + « quitter, hors un établissement d'un cabinet d'expertise comptable, où une fiche ne naît que du dossier d'un client lié et n'en change l'identité que par « Reprendre l'identité du dossier » ou la recopie du SIREN corrigé de la société (voir « Cabinets d'expertise comptable ») (décision de l'éditeur, précisée par Claude, option recommandée). »

**Avant**

>   - Toute l'équipe qui en a le droit crée un client depuis la vente, dans une fenêtre, sans la quitter.

**Après**

>   - Toute l'équipe qui en a le droit crée un client depuis la vente, dans une fenêtre, sans la quitter, hors un établissement d'un cabinet d'expertise comptable, où une fiche ne naît que du dossier d'un client lié et n'en change l'identité que par « Reprendre l'identité du dossier » ou la recopie du SIREN corrigé de la société (voir « Cabinets d'expertise comptable ») (décision de l'éditeur, précisée par Claude, option recommandée).

**Raison** : Plan ca75 (C3, option a ; décision de l'éditeur, option A : aucune fiche hors des clients liés). Écart avec la marque du plan : la naissance de la fiche du seul dossier d'un client lié est la décision de l'éditeur (cabinets.md, cb26) ; Claude en règle le chemin. Le début de la ligne, sans marque, reste décision de l'éditeur. Tour 1 (T1-8) : dans un établissement d'un cabinet, l'identité d'une fiche ne se saisit jamais, malgré « Clients : modifier » (l. 28) : seul « Reprendre l'identité du dossier » la change (`cabinets-suite.md`, « Fiche d'un client lié »). Tour 2 (T2-6) : la recopie du SIREN corrigé de la société, que permettent `cabinets-suite.md` (« Fiche d'un client lié ») et `tables-de-la-base-suite.md` (« Le SIREN d'un dossier lié »), change aussi l'identité de la fiche.

#### Ligne 76 [ca76]

**Ce qui change**

- après « …les règles des fichiers reçus ; » : + « dans un établissement d'un cabinet d'expertise comptable, seuls les services s'importent, jamais les clients ; »

**Avant**

>   - Import (décision de Claude, option recommandée) : les clients et les services s'importent par un fichier CSV dans un établissement, les fournisseurs dans l'espace de la société, par qui peut les créer : un modèle à télécharger, un aperçu ligne par ligne, les doublons signalés comme à la saisie, les lignes en erreur écartées avec leur raison, puis « Importer » ; le fichier suit les règles des fichiers reçus ; un produit suivi en stock ne s'importe jamais.

**Après**

>   - Import (décision de Claude, option recommandée) : les clients et les services s'importent par un fichier CSV dans un établissement, les fournisseurs dans l'espace de la société, par qui peut les créer : un modèle à télécharger, un aperçu ligne par ligne, les doublons signalés comme à la saisie, les lignes en erreur écartées avec leur raison, puis « Importer » ; le fichier suit les règles des fichiers reçus ; dans un établissement d'un cabinet d'expertise comptable, seuls les services s'importent, jamais les clients ; un produit suivi en stock ne s'importe jamais.

**Raison** : Plan ca76 (B13 ; C3, option a ; même règle que cabinets.md, cb26 : « Nouveau client » sans saisie à la main ni import). La marque de tête « (décision de Claude, option recommandée) » couvre la ligne.

#### Ligne 80 [ca80]

**Ce qui change**

- après « …le client s'y recrée ou s'y » : − « importe » ; + « importe, et, dans un établissement d'un cabinet, ne s'y recrée que depuis son dossier lié »

**Avant**

>   - Une fiche de client ne se copie jamais d'un établissement à un autre : le client s'y recrée ou s'y importe (décision de Claude, option recommandée).

**Après**

>   - Une fiche de client ne se copie jamais d'un établissement à un autre : le client s'y recrée ou s'y importe, et, dans un établissement d'un cabinet, ne s'y recrée que depuis son dossier lié (décision de Claude, option recommandée).

**Raison** : Plan ca80 (C3, option a ; D21). « ne s'y recrée que » plutôt que « se recrée » : l'import n'y est pas permis (ca76). La ligne entière est déjà « (décision de Claude, option recommandée) ».

### `.claude/rules/comptabilite.md`

#### Ligne 17 [correction du tour 1, hors plan] — questions : QW30-12

**Ce qui change**

- après « …reprend tout l'exercice dans PILIQI ; » : + « si le lien prend fin après la clôture, avant la remise du FEC et des comptes annuels de l'exercice, le cabinet les lui remet hors de PILIQI, le dossier au lien terminé ne remettant plus rien (décret n° 2012-432, art. 156 et 163) (exercice clos non remis : décision de Claude, option recommandée, QW30-12) ; »

**Avant**

>   - « Tenue par mon cabinet », seulement avec « Votre comptable » et quand le lien ouvre au cabinet tous les établissements, présents et futurs, les cases des factures, des paiements, des avoirs, des clôtures de caisse, des factures d'achat, des avoirs fournisseur et des charges, et le partage de la banque en lecture seule : le dossier du cabinet bâtit ses écritures à partir des seules pièces que le lien lui ouvre ; la société ne saisit ni ne clôture rien de cet exercice, et son FEC est celui que le cabinet lui remet, copié dans la société à la remise ; si le lien prend fin avant la clôture, ou si le propriétaire retire l'un de ces accès après une confirmation qui le dit, la société reprend tout l'exercice dans PILIQI ;

**Après**

>   - « Tenue par mon cabinet », seulement avec « Votre comptable » et quand le lien ouvre au cabinet tous les établissements, présents et futurs, les cases des factures, des paiements, des avoirs, des clôtures de caisse, des factures d'achat, des avoirs fournisseur et des charges, et le partage de la banque en lecture seule : le dossier du cabinet bâtit ses écritures à partir des seules pièces que le lien lui ouvre ; la société ne saisit ni ne clôture rien de cet exercice, et son FEC est celui que le cabinet lui remet, copié dans la société à la remise ; si le lien prend fin avant la clôture, ou si le propriétaire retire l'un de ces accès après une confirmation qui le dit, la société reprend tout l'exercice dans PILIQI ; si le lien prend fin après la clôture, avant la remise du FEC et des comptes annuels de l'exercice, le cabinet les lui remet hors de PILIQI, le dossier au lien terminé ne remettant plus rien (décret n° 2012-432, art. 156 et 163) (exercice clos non remis : décision de Claude, option recommandée, QW30-12) ;

**Raison** : Tour 1 (T1-31) : « Tenue par mon cabinet » ne réglait que la fin du lien avant la clôture ; pour un exercice clos dont le FEC et les comptes ne sont pas encore remis, le dossier au lien terminé, en lecture seule (`equipe-du-cabinet.md` l. 72), ne remet plus rien (déclencheur de `tables-de-la-base-suite.md`) : le cabinet les remet au client hors de PILIQI, ce qui garde le dossier en lecture seule et ne fait travailler le cabinet dans PILIQI qu'avec ses clients liés ; la remise dans PILIQI après la fin du lien, qui demanderait une écriture hors portée nouvelle, est l'option b de QW30-12. Le message du départ (`cabinets-suite.md`) ne promet plus que ce qui est remis. La marque est bornée à la partie nouvelle.

### `.claude/rules/conservation-et-effacements.md`

#### Ligne 34 [correction du tour 1, hors plan] — questions : QW30-8

**Ce qui change**

- après « …vigilance anti-blanchiment d'un dossier d'un cabinet, » : + « relation par relation, »
- après « …ou le refus de la mission, » : − « notée dans le dossier » ; + « notés pour cette relation, ou, au départ ou à la révocation du cabinet, faute de fin notée, après la date où son lien a pris fin »

**Avant**

>       - la vigilance anti-blanchiment d'un dossier d'un cabinet, cinq ans après la fin de la relation avec le client ou le refus de la mission, notée dans le dossier (voir « Équipe et dossiers du cabinet »), par une seule fonction, inscrite au journal d'audit du cabinet, la tâche planifiée qui efface filtrant explicitement par cabinet ; le reste du dossier garde ses dix ans (CMF, L. 561-12 ; règlement (UE) 2024/1624, art. 77, à partir du 10/07/2027) (décision de Claude, option recommandée) ;

**Après**

>       - la vigilance anti-blanchiment d'un dossier d'un cabinet, relation par relation, cinq ans après la fin de la relation avec le client ou le refus de la mission, notés pour cette relation, ou, au départ ou à la révocation du cabinet, faute de fin notée, après la date où son lien a pris fin (voir « Équipe et dossiers du cabinet »), par une seule fonction, inscrite au journal d'audit du cabinet, la tâche planifiée qui efface filtrant explicitement par cabinet ; le reste du dossier garde ses dix ans (CMF, L. 561-12 ; règlement (UE) 2024/1624, art. 77, à partir du 10/07/2027) (décision de Claude, option recommandée) ;

**Raison** : Tour 1 (T1-10, T1-28) : l'échéance de l'effacement de la vigilance suit la règle d'`equipe-du-cabinet.md` l. 76 : la vigilance se range par relation, une par lien du dossier, et seule s'efface celle d'une relation finie depuis cinq ans (CMF, L. 561-12) ; « notée dans le dossier » laissait croire à une seule date par dossier, qui aurait fait effacer trop tôt la vigilance d'un dossier relié ; au départ ou à la révocation du cabinet, faute de fin notée, la date où le lien a pris fin en tient lieu (`cabinets-suite.md`, « Départ d'un cabinet », QW30-8, option a). La couverture du lot laissait cette ligne (relevé A51) : le tour 1 la change, la marque de la ligne, « décision de Claude, option recommandée », couvrant le changement.

#### Ligne 52 [co52] — questions : E4

**Ce qui change**

- après « …d'une société ou d'un cabinet qui » : − « part, » ; + « part (pour un cabinet, une fois tous ses liens finis et la copie de fin de lien remise à chaque client), »
- après « …: décision de Claude ; réception » : + « et départ d'un cabinet »

**Avant**

>       - après la livraison de l'export complet d'une société ou d'un cabinet qui part, ses données : aussitôt sur son instruction écrite, qui se donne une fois finie la réception de ses factures après la résiliation (voir « Abonnements »), sinon chacune au terme de son délai légal, gardée jusque-là en lecture seule ; PILIQI ne garde que ses propres pièces (factures et avoirs de PILIQI avec leurs paiements, leurs relances, l'abonnement, ses suspensions et les références d'un moyen de paiement, comptabilité, attestation de l'éditeur délivrée, attestation de départ), et la ligne de la société et celles de ses établissements, vidées comme le dit « Données personnelles », « Départ » (ligne gardée et pièces de PILIQI : décision de Claude ; réception : décision de Claude, option recommandée).

**Après**

>       - après la livraison de l'export complet d'une société ou d'un cabinet qui part (pour un cabinet, une fois tous ses liens finis et la copie de fin de lien remise à chaque client), ses données : aussitôt sur son instruction écrite, qui se donne une fois finie la réception de ses factures après la résiliation (voir « Abonnements »), sinon chacune au terme de son délai légal, gardée jusque-là en lecture seule ; PILIQI ne garde que ses propres pièces (factures et avoirs de PILIQI avec leurs paiements, leurs relances, l'abonnement, ses suspensions et les références d'un moyen de paiement, comptabilité, attestation de l'éditeur délivrée, attestation de départ), et la ligne de la société et celles de ses établissements, vidées comme le dit « Données personnelles », « Départ » (ligne gardée et pièces de PILIQI : décision de Claude ; réception et départ d'un cabinet : décision de Claude, option recommandée).

**Raison** : Plan co52 (K5 ; E4, option a, « Quitter PILIQI », en attendant la réponse ; B23 ; DROIT-d). Marque existante étendue à la seule partie nouvelle.

### `.claude/rules/declaration-de-tva.md`

#### Ligne 32 [dt32]

**Ce qui change**

- après « …le dit à son propriétaire ; » : − « la CA3 d'un dossier non lié se prépare dans la comptabilité du dossier et se valide comme toute CA3, puis se dépose hors de PILIQI par la voie du cabinet, jamais par le partenaire EDI de PILIQI faute d'accord du client dans PILIQI, et le cabinet en note le dépôt et l'accusé » ; + « aucune CA3 ne se prépare pour un dossier au lien terminé »

**Avant**

>       - Le cabinet ne prépare pas la CA3 d'un client lié dont il ne voit pas la TVA de la société (voir « Page « TVA » ») : l'onglet « TVA » du dossier dit « Le lien ne vous ouvre pas toute la TVA de la société : la CA3 ne se prépare pas ici. Seul le propriétaire de [client] peut l'ouvrir. », et la page « TVA » de la société le dit à son propriétaire ; la CA3 d'un dossier non lié se prépare dans la comptabilité du dossier et se valide comme toute CA3, puis se dépose hors de PILIQI par la voie du cabinet, jamais par le partenaire EDI de PILIQI faute d'accord du client dans PILIQI, et le cabinet en note le dépôt et l'accusé (décision de Claude, option recommandée).

**Après**

>       - Le cabinet ne prépare pas la CA3 d'un client lié dont il ne voit pas la TVA de la société (voir « Page « TVA » ») : l'onglet « TVA » du dossier dit « Le lien ne vous ouvre pas toute la TVA de la société : la CA3 ne se prépare pas ici. Seul le propriétaire de [client] peut l'ouvrir. », et la page « TVA » de la société le dit à son propriétaire ; aucune CA3 ne se prépare pour un dossier au lien terminé (décision de Claude, option recommandée).

**Raison** : Plan dt32 (A41 ; N4 ; décision de l'éditeur, option A). La marque existante reste.

### `.claude/rules/demandes-repetees.md`

#### Ligne 23 [dr23]

**Ce qui change**

- après « …aussi celui du client) : la » : − « création » ; + « composition de l'équipe »
- après « …: la création d'un dossier d'un » : − « cabinet, la composition de son équipe » ; + « cabinet »
- après « …la note de la fin de » : − « sa mission » ; + « la relation, le choix « La relation continue hors de PILIQI » et la note du refus de la mission, ces trois au seul journal du cabinet, la société ne lisant au sien que la fin du lien, jamais son motif (notes de la relation et du refus : décision de Claude, option recommandée) »
- après « …des partages, la fin d'un lien » : + « ; la note de la répartition d'une provision non imputée à la fin du lien, l'avoir d'acompte de sa part rendue portant le jeton de son émission, « Quitter PILIQI » et son annulation (répartition et départ : décision de Claude, option recommandée) »
- après « …d'une déclaration (un lien actif par » : − « société) » ; + « société), la naissance d'un dossier (unicité (cabinet, SIREN), dans la transaction du lien) »

**Avant**

>   - Portent aussi chacun leur jeton unique, lié au contenu de la demande, et s'inscrivent au journal d'audit de la société où ils se font (celui du cabinet et, pour un geste sur un lien, aussi celui du client) : la création d'un dossier d'un cabinet, la composition de son équipe et chaque rôle donné ou retiré (remplacements faits au retrait d'un membre compris), le changement de son établissement de facturation, la note de la fin de sa mission ; l'envoi d'une invitation ou d'une demande de lien et leur retrait, l'acceptation ou le refus de l'une ou de l'autre, le réglage des cases, des établissements ouverts et des partages, la fin d'un lien ; la création d'un membre du cabinet, sa suspension, sa réactivation, son retrait et sa réintégration ; la déclaration d'une qualité et la décision sur sa vérification ; la désignation du responsable du dispositif ; la déclaration de l'expert-comptable d'une société et chaque geste sur les comptes de ses personnes ; sont protégés par leur unicité ou leur état le « J'ai lu » du rappel du secret (un par compte et par version du texte), la case de l'information du confrère (une par lettre de mission), le rattachement d'une déclaration (un lien actif par société) et la caducité d'une invitation (par son état) (décision de Claude).

**Après**

>   - Portent aussi chacun leur jeton unique, lié au contenu de la demande, et s'inscrivent au journal d'audit de la société où ils se font (celui du cabinet et, pour un geste sur un lien, aussi celui du client) : la composition de l'équipe d'un dossier d'un cabinet et chaque rôle donné ou retiré (remplacements faits au retrait d'un membre compris), le changement de son établissement de facturation, la note de la fin de la relation, le choix « La relation continue hors de PILIQI » et la note du refus de la mission, ces trois au seul journal du cabinet, la société ne lisant au sien que la fin du lien, jamais son motif (notes de la relation et du refus : décision de Claude, option recommandée) ; l'envoi d'une invitation ou d'une demande de lien et leur retrait, l'acceptation ou le refus de l'une ou de l'autre, le réglage des cases, des établissements ouverts et des partages, la fin d'un lien ; la note de la répartition d'une provision non imputée à la fin du lien, l'avoir d'acompte de sa part rendue portant le jeton de son émission, « Quitter PILIQI » et son annulation (répartition et départ : décision de Claude, option recommandée) ; la création d'un membre du cabinet, sa suspension, sa réactivation, son retrait et sa réintégration ; la déclaration d'une qualité et la décision sur sa vérification ; la désignation du responsable du dispositif ; la déclaration de l'expert-comptable d'une société et chaque geste sur les comptes de ses personnes ; sont protégés par leur unicité ou leur état le « J'ai lu » du rappel du secret (un par compte et par version du texte), la case de l'information du confrère (une par lettre de mission), le rattachement d'une déclaration (un lien actif par société), la naissance d'un dossier (unicité (cabinet, SIREN), dans la transaction du lien) et la caducité d'une invitation (par son état) (décision de Claude).

**Raison** : Plan dr23 (A43 ; N1 ; K5 ; critique du plan, défaut A2) : aucun dossier ne se crée à la main, sa naissance est protégée par son unicité ; « la composition de l'équipe d'un dossier d'un cabinet » redonne leur sens à « son établissement » et « sa mission » qui suivent. La marque « (décision de Claude) » reste ; départ et répartition : marque nommée, décision de Claude, option recommandée. Tour 1 (T1-22) : la note de la fin de la relation, son choix « continue hors de PILIQI » et la note du refus de la mission ont leur jeton et leur entrée au journal du cabinet ; la fin du lien qu'entraîne le refus s'inscrit au journal des deux sociétés (`cabinets.md` l. 68), mais la société n'en lit jamais le motif (CMF, L. 561-18, interdiction de révéler une déclaration de soupçon, à relire : W30-9).

#### Ligne 26 [dr26] — questions : E3

**Ce qui change**

- après « …le client, et le dépôt d'une » : − « lettre signée hors de PILIQI » ; + « ancienne lettre de mission papier comme pièce du dossier »

**Avant**

>   - Portent aussi chacun leur jeton unique, lié au contenu de la demande, et s'inscrivent au journal d'audit de la société où ils se font (celui du cabinet et, pour un geste sur un lien, aussi celui du client) : chaque geste du circuit d'une CA3, sa reprise après un rejet, son remplacement et sa rectificative ; l'enregistrement, le changement et le retrait d'un compte de paiement des impôts ; la signature d'une lettre de mission, par le signataire ou par le client, et le dépôt d'une lettre signée hors de PILIQI ; la saisie, la correction et le retrait d'un temps passé ; « Mettre de côté » une ligne d'« Honoraires à facturer », la facture émise depuis elle portant le jeton de son émission ; une échéance marquée « sans objet » et la note d'un dépôt ; la signature de l'attestation et « Remettre au client » ; sont protégés par leur unicité une ligne d'« Honoraires à facturer » par lettre, mission, nature et période, une copie dans la société par livrable remis et par CA3 acceptée, et une seule CA3 acceptée en vigueur par période de la société (décision de Claude).

**Après**

>   - Portent aussi chacun leur jeton unique, lié au contenu de la demande, et s'inscrivent au journal d'audit de la société où ils se font (celui du cabinet et, pour un geste sur un lien, aussi celui du client) : chaque geste du circuit d'une CA3, sa reprise après un rejet, son remplacement et sa rectificative ; l'enregistrement, le changement et le retrait d'un compte de paiement des impôts ; la signature d'une lettre de mission, par le signataire ou par le client, et le dépôt d'une ancienne lettre de mission papier comme pièce du dossier ; la saisie, la correction et le retrait d'un temps passé ; « Mettre de côté » une ligne d'« Honoraires à facturer », la facture émise depuis elle portant le jeton de son émission ; une échéance marquée « sans objet » et la note d'un dépôt ; la signature de l'attestation et « Remettre au client » ; sont protégés par leur unicité une ligne d'« Honoraires à facturer » par lettre, mission, nature et période, une copie dans la société par livrable remis et par CA3 acceptée, et une seule CA3 acceptée en vigueur par période de la société (décision de Claude).

**Raison** : Plan dr26 (A44 ; E3, option a). Aucune marque nouvelle.

#### Ligne 27 [dr27] — questions : QW30-9

**Ce qui change**

- après « …création d'un dossier de foyer fiscal » : + « depuis le dossier d'un client lié, le changement de son dossier de rattachement »
- après « …ou d'une échéance dans ce dossier » : + « de foyer »

**Avant**

>   - Portent aussi chacun leur jeton unique, lié au contenu de la demande, et s'inscrivent au journal d'audit de la société où ils se font (celui du cabinet et, pour un geste sur un lien, aussi celui du client) : le dépôt des pièces de paie d'un mois et son remplacement, l'envoi des variables du mois, la note du dépôt d'une DSN ou de son rejet, la saisie d'un associé ou d'un réglage juridique, le dépôt d'une décision des associés, la note d'une distribution, d'un paiement à un associé, d'une dispense de prélèvement et d'une 2777, la note d'une formalité, la préparation, l'enregistrement et la remise d'une estimation de l'impôt sur les sociétés et la note de celle de l'expert-comptable déclaré, la note d'un paiement fait sous mandat, la création d'un dossier de foyer fiscal et le dépôt d'une pièce, d'une note ou d'une échéance dans ce dossier ; la copie dans la société d'une estimation, d'une note de conseil ou d'un projet remis est protégée par l'unicité de sa source, et une distribution par sa décision (voir « Autres missions du cabinet ») (décision de Claude). Portent de même leur jeton et s'inscrivent au journal d'audit du cabinet : la création, le changement, la désactivation et la réactivation d'une méthode du cabinet ou d'une règle d'affectation d'un dossier, et le changement de l'ordre des règles ; dans un dossier, le brouillard créé depuis un modèle, la validation d'une proposition d'une règle, la fixation du seuil de signification, la justification d'une ligne d'une feuille maîtresse, l'explication d'un contrôle, la marque d'une diligence, la question posée depuis une feuille, sa conclusion, chaque visa, la réouverture d'une feuille, la préparation d'une lettre de mission, chaque changement de ses textes et « Repartir du modèle » ; une version visée d'une feuille est protégée par son unicité (feuille, niveau, version) (voir « Méthodes du cabinet ») (décision de Claude, d'après la pratique des cabinets et NP 2300, A8).

**Après**

>   - Portent aussi chacun leur jeton unique, lié au contenu de la demande, et s'inscrivent au journal d'audit de la société où ils se font (celui du cabinet et, pour un geste sur un lien, aussi celui du client) : le dépôt des pièces de paie d'un mois et son remplacement, l'envoi des variables du mois, la note du dépôt d'une DSN ou de son rejet, la saisie d'un associé ou d'un réglage juridique, le dépôt d'une décision des associés, la note d'une distribution, d'un paiement à un associé, d'une dispense de prélèvement et d'une 2777, la note d'une formalité, la préparation, l'enregistrement et la remise d'une estimation de l'impôt sur les sociétés et la note de celle de l'expert-comptable déclaré, la note d'un paiement fait sous mandat, la création d'un dossier de foyer fiscal depuis le dossier d'un client lié, le changement de son dossier de rattachement et le dépôt d'une pièce, d'une note ou d'une échéance dans ce dossier de foyer ; la copie dans la société d'une estimation, d'une note de conseil ou d'un projet remis est protégée par l'unicité de sa source, et une distribution par sa décision (voir « Autres missions du cabinet ») (décision de Claude). Portent de même leur jeton et s'inscrivent au journal d'audit du cabinet : la création, le changement, la désactivation et la réactivation d'une méthode du cabinet ou d'une règle d'affectation d'un dossier, et le changement de l'ordre des règles ; dans un dossier, le brouillard créé depuis un modèle, la validation d'une proposition d'une règle, la fixation du seuil de signification, la justification d'une ligne d'une feuille maîtresse, l'explication d'un contrôle, la marque d'une diligence, la question posée depuis une feuille, sa conclusion, chaque visa, la réouverture d'une feuille, la préparation d'une lettre de mission, chaque changement de ses textes et « Repartir du modèle » ; une version visée d'une feuille est protégée par son unicité (feuille, niveau, version) (voir « Méthodes du cabinet ») (décision de Claude, d'après la pratique des cabinets et NP 2300, A8).

**Raison** : Plan dr27 (A45 ; C16, option a ; QW30-9, option a). « dans ce dossier de foyer » évite l'ambiguïté avec le dossier du client. Aucune marque nouvelle (le rattachement est marqué dans missions-du-cabinet.md).

### `.claude/rules/documents-de-vente.md`

#### Ligne 109 [dv109] — questions : E1

**Ce qui change**

- après « …devis, l'acompte est la provision sur » : − « honoraires » ; + « honoraires, reçue pour un dossier lié seulement »
- après « …déduit la facture de la période » : + « ; à la fin du lien, la provision non imputée se répartit entre une part rendue et une part gardée (voir « Production comptable du cabinet », « Fin du lien et honoraires ») »

**Avant**

>     - Tout acompte reçu avant la facture s'enregistre, dans la caisse sécurisée de l'établissement qui l'encaisse, et désigne toujours le devis qu'il paie, fait au besoin le jour de sa saisie pour un paiement reçu avant tout document de sa vente (voir « Paiements et avoirs, demandes répétées », « Acompte »). Dans un établissement d'un cabinet d'expertise comptable, qui n'a pas de devis, l'acompte est la provision sur honoraires : il désigne la version signée de la lettre de mission du dossier, donnée de la société du cabinet visée par sa clé composée (societe_id, …), se propose dans « Honoraires à facturer » et donne la même facture ou le même reçu d'acompte, que déduit la facture de la période (décision de Claude, option recommandée).

**Après**

>     - Tout acompte reçu avant la facture s'enregistre, dans la caisse sécurisée de l'établissement qui l'encaisse, et désigne toujours le devis qu'il paie, fait au besoin le jour de sa saisie pour un paiement reçu avant tout document de sa vente (voir « Paiements et avoirs, demandes répétées », « Acompte »). Dans un établissement d'un cabinet d'expertise comptable, qui n'a pas de devis, l'acompte est la provision sur honoraires, reçue pour un dossier lié seulement : il désigne la version signée de la lettre de mission du dossier, donnée de la société du cabinet visée par sa clé composée (societe_id, …), se propose dans « Honoraires à facturer » et donne la même facture ou le même reçu d'acompte, que déduit la facture de la période ; à la fin du lien, la provision non imputée se répartit entre une part rendue et une part gardée (voir « Production comptable du cabinet », « Fin du lien et honoraires ») (décision de Claude, option recommandée).

**Raison** : Plan dv109 (B12 ; N3 ; E1, version stricte ; critique du plan, défaut A2 : seule la part non due se rend). La marque existante couvre l'ajout.

### `.claude/rules/donnees-personnelles.md`

#### Ligne 49 [dp49] — questions : QW30-8, E4

**Ce qui change**

- après « …légaux », le choix par défaut » : + « ; un cabinet parti par « Quitter PILIQI » lit de même « Résiliée · conservation légale », son export complet porte la vigilance de chaque dossier, avec ses dates, qu'il garde lui-même cinq ans (CMF, L. 561-12), « Effacer maintenant » ne s'ouvre pour lui qu'une fois la copie de fin de lien remise à chaque client et sa confirmation lui rappelle cette garde (cabinet qui part : décision de Claude, option recommandée, QW30-8) »

**Avant**

> - Départ (décision de Claude) : la société résiliée lit « Résiliée · conservation légale » ; l'export complet livré (voir « Outillage », « Réversibilité »), son propriétaire choisit, par la double authentification et le nom de la société retapé, « Effacer maintenant », son instruction écrite, ou « Garder jusqu'aux délais légaux », le choix par défaut ; chaque choix s'inscrit au journal de l'éditeur ; effacée, la société garde sa ligne et celles de ses établissements, jamais supprimées, vidées de tout sauf le SIREN, les SIRET, les codes d'établissement et les dates d'inscription, de résiliation et d'effacement, pour qu'aucun numéro ne soit redonné (voir « Isolation des sociétés et des établissements, lectures permises hors portée ») ; PILIQI ne garde que ses propres pièces et les preuves de la vérification à leur terme (voir « Conservation et effacements ») ; l'attestation de départ se télécharge depuis l'e-mail qui l'annonce, par un lien désigné par son uuid, valable 30 jours (RGPD, art. 28, § 3, g ; décision d'exécution (UE) 2021/915, clause 10, d).

**Après**

> - Départ (décision de Claude) : la société résiliée lit « Résiliée · conservation légale » ; l'export complet livré (voir « Outillage », « Réversibilité »), son propriétaire choisit, par la double authentification et le nom de la société retapé, « Effacer maintenant », son instruction écrite, ou « Garder jusqu'aux délais légaux », le choix par défaut ; un cabinet parti par « Quitter PILIQI » lit de même « Résiliée · conservation légale », son export complet porte la vigilance de chaque dossier, avec ses dates, qu'il garde lui-même cinq ans (CMF, L. 561-12), « Effacer maintenant » ne s'ouvre pour lui qu'une fois la copie de fin de lien remise à chaque client et sa confirmation lui rappelle cette garde (cabinet qui part : décision de Claude, option recommandée, QW30-8) ; chaque choix s'inscrit au journal de l'éditeur ; effacée, la société garde sa ligne et celles de ses établissements, jamais supprimées, vidées de tout sauf le SIREN, les SIRET, les codes d'établissement et les dates d'inscription, de résiliation et d'effacement, pour qu'aucun numéro ne soit redonné (voir « Isolation des sociétés et des établissements, lectures permises hors portée ») ; PILIQI ne garde que ses propres pièces et les preuves de la vérification à leur terme (voir « Conservation et effacements ») ; l'attestation de départ se télécharge depuis l'e-mail qui l'annonce, par un lien désigné par son uuid, valable 30 jours (RGPD, art. 28, § 3, g ; décision d'exécution (UE) 2021/915, clause 10, d).

**Raison** : Plan dp49 (K5 ; E4, option a ; QW30-8, option a ; DROIT-d). Placé après les deux choix, et non après « Résiliée · conservation légale » comme le disait le plan, pour que « Effacer maintenant » soit nommé avant d'être repris ; « avec ses dates » vient de l'option a de QW30-8 ; la condition de la copie remise suit conservation-et-effacements.md (co52). La ligne est « (décision de Claude) » : marque nommée sur la seule partie nouvelle.

#### Ligne ajoutée à la fin du fichier [titre ajouté par G2 (hors plan)]

**Après**

> ## Décisions de l'éditeur (suite)

**Raison** : Titre de section ajouté juste avant la ligne nouvelle « Clients d'un cabinet » (plan dp-fin-1), qui ne s'ajoute qu'en fin de fichier : la dernière section de donnees-personnelles.md est « Lectures permises hors portée », dont chaque ligne est une lecture permise hors de l'établissement ou de la société ; sans ce titre, la règle des clients d'un cabinet s'y lirait comme une lecture hors portée. Même forme que le titre « (suite) » de lois-a-relire-suite.md ; une ligne de titre ajoutée en fin de fichier, comme le titre de section du plan ls-fin-0. Sans marque : titre, sans règle. Tour 1 (T1-6) : une ligne vide avant ce titre se proposerait comme une ligne « fin » vide, que l'outil de contrôle refuse (« apres » vide), et un saut de ligne dans « apres » est refusé de même : le titre suit donc la ligne de liste ; en Markdown (CommonMark), un titre ATX interrompt la liste et se lit comme un titre.

#### Ligne ajoutée à la fin du fichier [dp-fin-1]

**Après**

> - Clients d'un cabinet : PILIQI ne tient, pour un cabinet, de données que des sociétés qui sont ou ont été ses clients liés, et de leurs dossiers (décision de l'éditeur) ; avant l'acceptation, il n'en tient que le SIREN, l'adresse e-mail de l'invitation et les établissements et activités choisis au répertoire Sirene, effacés avec l'invitation (voir « Conservation et effacements ») ; l'e-mail de l'invitation, ou la page d'information à laquelle il renvoie, donne au nom du cabinet, responsable de ces données, toutes les informations de l'article 14, § 1 et 2, du RGPD qui s'appliquent : l'identité et les coordonnées du cabinet et de son délégué à la protection des données s'il en a un, la finalité et la base juridique, ses intérêts légitimes quand ils en sont la base, les catégories de données, leurs destinataires, dont PILIQI, son sous-traitant, la durée de leur conservation, les droits de la personne, dont celui d'introduire une réclamation auprès de la CNIL, et la source des données (le cabinet et le répertoire Sirene) ; il renvoie, pour ce que PILIQI traite pour le cabinet, à la politique de confidentialité de PILIQI ; hors son invitation, un cabinet n'ajoute dans PILIQI aucune donnée d'une société qui ne lui est pas liée (RGPD, art. 5, § 1, c et e, et 14, § 1 et 2, et § 3, b) (décision de Claude, option recommandée).

**Raison** : Plan dp-fin-1 (DROIT-e : RGPD, art. 5 et 14, texte officiel ; décision de l'éditeur, option A ; critique du plan, défaut B13). Ligne nouvelle, que cite lois-a-relire-suite.md (W30-12) par ses premiers mots « Clients d'un cabinet ». « et activités » suit la fenêtre « Inviter un client » (établissements et activités lus au répertoire Sirene) ; l'effacement de l'invitation est celui de conservation-et-effacements.md (invitations d'un cabinet). Marques : données des seuls clients liés : décision de l'éditeur ; le reste : décision de Claude, option recommandée. « sont ou ont été ses clients liés » garde dans la règle les dossiers au lien terminé, gardés dix ans (equipe-du-cabinet.md) ; la dernière phrase vise ce que le cabinet ajoute, hors son invitation, jamais ce qui se conserve. Tour 1 (T1-24) : l'art. 14 du RGPD demande aussi la base juridique (§ 1, c), les catégories (§ 1, d), les destinataires, dont PILIQI (§ 1, e), les intérêts légitimes (§ 2, b), la réclamation auprès d'une autorité de contrôle (§ 2, e) et la source (§ 2, f) ; l'e-mail, ou sa page d'information (second niveau), les donne toutes au nom du cabinet, responsable ; la citation devient « 14, § 1 et 2, et § 3, b », comme W30-12 (texte officiel relu par la relecture du lot).

### `.claude/rules/echanges-cabinet-client.md`

#### Ligne 29 [ex29] — questions : QW30-6

**Ce qui change**

- après « …pièces que le cabinet lui avait » : − « jointes), » ; + « jointes et celles que ses propres comptes y avaient jointes, toutes copiées), »
- après « …confirmation de la fin le dit » : − « (décision » ; + « (pièces jointes par ses comptes : décision de Claude, option recommandée, QW30-6 ; le reste : décision »

**Avant**

>   - À la fin du lien, une tâche de PILIQI, lancée dans la transaction de la fin, remet à la société une copie figée de ses échanges, un PDF « Échanges avec [dénomination du cabinet] du JJ/MM/AAAA au JJ/MM/AAAA » (fils et messages, demandes et questions du dossier avec leurs réponses et leurs dates, liste des dépôts, pièces que le cabinet lui avait jointes), rangée comme un livrable remis et gardée dix ans ; les échanges « Paie » vont dans une copie à part, lue par les seuls comptes de la société qui lisent la paie ; la confirmation de la fin le dit (décision de Claude, option recommandée).

**Après**

>   - À la fin du lien, une tâche de PILIQI, lancée dans la transaction de la fin, remet à la société une copie figée de ses échanges, un PDF « Échanges avec [dénomination du cabinet] du JJ/MM/AAAA au JJ/MM/AAAA » (fils et messages, demandes et questions du dossier avec leurs réponses et leurs dates, liste des dépôts, pièces que le cabinet lui avait jointes et celles que ses propres comptes y avaient jointes, toutes copiées), rangée comme un livrable remis et gardée dix ans ; les échanges « Paie » vont dans une copie à part, lue par les seuls comptes de la société qui lisent la paie ; la confirmation de la fin le dit (pièces jointes par ses comptes : décision de Claude, option recommandée, QW30-6 ; le reste : décision de Claude, option recommandée).

**Raison** : Plan ex29 (QW30-6, option a, suite de QW30-2 ; point de la fusion du lot 1) : rangées dans les tables du cabinet, les pièces que la société avait jointes ne lui seraient plus lisibles après la fin du lien ; la copie les porte. Elle ne compte pas dans la place (place-des-documents.md, pd14). Marque étendue avec le renvoi à la question ouverte.

### `.claude/rules/ecrans.md`

#### Ligne 100 [ek100]

**Ce qui change**

- après « …les pages de gestion du propriétaire » : − « (nouveau dossier ou client, » ; + « (invitations et demandes, avec « Inviter un client », »

**Avant**

>   - Dans l'espace du cabinet, le menu est le même pour chaque membre, sans les pages de gestion du propriétaire (nouveau dossier ou client, comptes des membres, journal d'audit du cabinet, abonnement, données personnelles, assistance) ; chaque page, « Portefeuille » et « Télécharger les documents » compris, n'y montre que les dossiers où ses rôles l'ouvrent, et « Membres et équipes » et « Identité du cabinet » s'y lisent sans aucun geste (voir « Équipe et dossiers du cabinet ») (décision de Claude, option recommandée). « Portefeuille » liste les seuls dossiers où le membre tient lui-même un rôle, chacun avec son rôle et ce que lit la liste « Dossiers » (voir « Isolation : lectures permises aux cabinets et entre cabinets et sociétés »), sans autre chiffre ; « Dossiers » reste la liste de tous les dossiers qu'il ouvre, tous pour le propriétaire, et les deux entrées restent au menu (décision de Claude, option recommandée).

**Après**

>   - Dans l'espace du cabinet, le menu est le même pour chaque membre, sans les pages de gestion du propriétaire (invitations et demandes, avec « Inviter un client », comptes des membres, journal d'audit du cabinet, abonnement, données personnelles, assistance) ; chaque page, « Portefeuille » et « Télécharger les documents » compris, n'y montre que les dossiers où ses rôles l'ouvrent, et « Membres et équipes » et « Identité du cabinet » s'y lisent sans aucun geste (voir « Équipe et dossiers du cabinet ») (décision de Claude, option recommandée). « Portefeuille » liste les seuls dossiers où le membre tient lui-même un rôle, chacun avec son rôle et ce que lit la liste « Dossiers » (voir « Isolation : lectures permises aux cabinets et entre cabinets et sociétés »), sans autre chiffre ; « Dossiers » reste la liste de tous les dossiers qu'il ouvre, tous pour le propriétaire, et les deux entrées restent au menu (décision de Claude, option recommandée).

**Raison** : Plan ek100 (A48 ; N2) : aucun dossier ne se crée à la main ; la page de gestion du propriétaire devient celle des invitations et des demandes ; « abonnement » reste. Aucune marque nouvelle.

### `.claude/rules/emails-audit-fichiers.md`

#### Ligne 86 [em86] — questions : E3

**Ce qui change**

- après « …EDI d'une CA3 (rejet ou accusé), » : − « la » ; + « l'ancienne »
- après « …ou accusé), la lettre de mission » : − « signée hors de PILIQI » ; + « papier déposée comme pièce du dossier »

**Avant**

>   - Sont aussi des fichiers reçus, contrôlés de même, le compte rendu du partenaire EDI d'une CA3 (rejet ou accusé), la lettre de mission signée hors de PILIQI et l'accusé ou le récépissé d'un dépôt noté (liasse, déclaration de résultats, comptes déposés au greffe) (décision de Claude).

**Après**

>   - Sont aussi des fichiers reçus, contrôlés de même, le compte rendu du partenaire EDI d'une CA3 (rejet ou accusé), l'ancienne lettre de mission papier déposée comme pièce du dossier et l'accusé ou le récépissé d'un dépôt noté (liasse, déclaration de résultats, comptes déposés au greffe) (décision de Claude).

**Raison** : Plan em86 (A46 ; E3, option a). Aucune marque nouvelle.

### `.claude/rules/equipe-du-cabinet.md`

#### Ligne 16 [eq16]

**Ce qui change**

- après « …donne et retire tous les rôles, » : − « crée les dossiers et »
- après « …les dossiers et compose l'équipe de » : − « chacun » ; + « chaque dossier, né d'un lien »

**Avant**

>   - Le propriétaire seul crée, suspend, réactive, retire et réintègre les comptes des membres du cabinet et leur redonne l'accès, selon les règles des comptes de PILIQI (identifiant de 8 chiffres ; le membre choisit toujours son mot de passe en sa présence, sur l'écran du propriétaire, à la création de son compte ou quand celui-ci lui redonne l'accès, et n'ouvre jamais son compte avec son identifiant). Il déclare la qualité de chacun, donne et retire tous les rôles, crée les dossiers et compose l'équipe de chacun ; aucun rôle ne donne de rôle.

**Après**

>   - Le propriétaire seul crée, suspend, réactive, retire et réintègre les comptes des membres du cabinet et leur redonne l'accès, selon les règles des comptes de PILIQI (identifiant de 8 chiffres ; le membre choisit toujours son mot de passe en sa présence, sur l'écran du propriétaire, à la création de son compte ou quand celui-ci lui redonne l'accès, et n'ouvre jamais son compte avec son identifiant). Il déclare la qualité de chacun, donne et retire tous les rôles, compose l'équipe de chaque dossier, né d'un lien ; aucun rôle ne donne de rôle.

**Raison** : Plan eq16 (A11 ; N1) : aucun dossier ne se crée à la main, il naît dans la transaction d'un lien (option A de l'éditeur : seulement ses clients liés) ; le propriétaire en compose l'équipe. Aucune marque nouvelle : la ligne ne change que qui fait quoi.

#### Ligne 30 [eq30]

**Ce qui change**

- après « …l'identification et le niveau de risque » : − « enregistrés. » ; + « enregistrés ; la vigilance du premier contact, faite avant l'invitation, s'enregistre dans le dossier né du lien avec sa date réelle, saisie, la date de l'enregistrement restant notée à part ; une invitation refusée, retirée ou expirée ne laisse aucun dossier, et le cabinet garde lui-même cette vigilance (vigilance du premier contact : décision de Claude, option recommandée). »

**Avant**

>     - Il tient la vigilance anti-blanchiment du dossier : identification du client et de son bénéficiaire effectif, niveau de risque, décision d'accepter ou de garder la mission ; la lettre de mission ne se signe qu'une fois l'identification et le niveau de risque enregistrés. Pour une personne politiquement exposée ou un pays listé, accepter ou garder la mission demande en plus l'accord du responsable du dispositif ou du propriétaire, inscrit au journal du dossier. Le niveau de risque se choisit, sans valeur précochée, parmi « Faible », « Moyen » et « Élevé » ; PILIQI montre à côté, sans choix, la vigilance qui en suit : « Vigilance standard » pour « Faible » et « Moyen », « Vigilance renforcée » pour « Élevé » et, quel que soit le niveau, pour une personne politiquement exposée ou un pays listé ; un niveau changé à une revue demande un motif, gardé avec elle ; PILIQI n'a ni vigilance simplifiée, ni grille de critères, ni score : le signataire choisit le niveau et consigne ses diligences dans la vigilance du dossier (NPLAB, § 21, 22, 35, 36 et 41, A20 et A22 ; code monétaire et financier, L. 561-10 et L. 561-10-1) (décision de Claude, option recommandée).

**Après**

>     - Il tient la vigilance anti-blanchiment du dossier : identification du client et de son bénéficiaire effectif, niveau de risque, décision d'accepter ou de garder la mission ; la lettre de mission ne se signe qu'une fois l'identification et le niveau de risque enregistrés ; la vigilance du premier contact, faite avant l'invitation, s'enregistre dans le dossier né du lien avec sa date réelle, saisie, la date de l'enregistrement restant notée à part ; une invitation refusée, retirée ou expirée ne laisse aucun dossier, et le cabinet garde lui-même cette vigilance (vigilance du premier contact : décision de Claude, option recommandée). Pour une personne politiquement exposée ou un pays listé, accepter ou garder la mission demande en plus l'accord du responsable du dispositif ou du propriétaire, inscrit au journal du dossier. Le niveau de risque se choisit, sans valeur précochée, parmi « Faible », « Moyen » et « Élevé » ; PILIQI montre à côté, sans choix, la vigilance qui en suit : « Vigilance standard » pour « Faible » et « Moyen », « Vigilance renforcée » pour « Élevé » et, quel que soit le niveau, pour une personne politiquement exposée ou un pays listé ; un niveau changé à une revue demande un motif, gardé avec elle ; PILIQI n'a ni vigilance simplifiée, ni grille de critères, ni score : le signataire choisit le niveau et consigne ses diligences dans la vigilance du dossier (NPLAB, § 21, 22, 35, 36 et 41, A20 et A22 ; code monétaire et financier, L. 561-10 et L. 561-10-1) (décision de Claude, option recommandée).

**Raison** : Plan eq30 (A13 ; C23, option a ; Q8) : sans dossier avant le lien, la vigilance faite avant l'invitation entre dans le dossier né du lien avec sa date réelle ; l'ordre « vigilance, puis signature » reste. Marque nommée sur la seule partie nouvelle, placée au milieu de la ligne ; la marque de fin de ligne reste.

#### Ligne 44 [eq44]

**Ce qui change**

- après « …factures d'honoraires de ce client dans » : − « l'établissement de facturation » ; + « chaque établissement du cabinet où le dossier a une fiche »
- après « …autres documents ni la caisse de » : − « cet établissement » ; + « ces établissements »

**Avant**

>     - Dans l'onglet « Mission » du dossier, le signataire et le chef de mission lisent aussi les factures d'honoraires de ce client dans l'établissement de facturation (numéro, date, montant, restant dû, retard), sans que cela leur ouvre les autres documents ni la caisse de cet établissement (voir « Isolation : lectures permises aux cabinets et entre cabinets et sociétés ») (décision de Claude).

**Après**

>     - Dans l'onglet « Mission » du dossier, le signataire et le chef de mission lisent aussi les factures d'honoraires de ce client dans chaque établissement du cabinet où le dossier a une fiche (numéro, date, montant, restant dû, retard), sans que cela leur ouvre les autres documents ni la caisse de ces établissements (voir « Isolation : lectures permises aux cabinets et entre cabinets et sociétés ») (décision de Claude).

**Raison** : Plan eq44 (critique du plan, défaut B8 ; K6, option a) : un dossier peut avoir une fiche dans plusieurs établissements de facturation (historique, l. 64) ; l'onglet « Mission » les lit toutes, comme isolation-cabinets.md (ic40). La marque « (décision de Claude) » reste.

#### Ligne 59 [eq59] — questions : QW30-9

**Ce qui change**

- après « …Dossiers du cabinet : un cabinet » : − « tient ses dossiers par SIREN, liés ou non, et, à part, » ; + « ne tient de dossier que d'une société qui est ou a été son client lié, un par SIREN, « lié » ou « au lien terminé » (décision de l'éditeur) ; aucun dossier ne se crée à la main : il naît seulement dans la transaction d'un lien (décision de Claude, option recommandée) ; »
- après « …à part, le foyer fiscal d'un » : − « dirigeant, avec sa propre équipe ; seul le propriétaire crée un dossier. » ; + « dirigeant se rattache au dossier d'un client lié (voir « Autres missions du cabinet ») (décision de Claude, option recommandée, QW30-9). »

**Avant**

> - Dossiers du cabinet : un cabinet tient ses dossiers par SIREN, liés ou non, et, à part, le foyer fiscal d'un dirigeant, avec sa propre équipe ; seul le propriétaire crée un dossier. Le SIREN d'un dossier est unique dans le cabinet seulement, jamais dans tout le logiciel. Aucun dossier ne se crée au SIREN du cabinet lui-même, dont la comptabilité se tient dans l'espace de sa société (voir « Comptabilité de la société ») (décision de Claude, option recommandée).

**Après**

> - Dossiers du cabinet : un cabinet ne tient de dossier que d'une société qui est ou a été son client lié, un par SIREN, « lié » ou « au lien terminé » (décision de l'éditeur) ; aucun dossier ne se crée à la main : il naît seulement dans la transaction d'un lien (décision de Claude, option recommandée) ; le foyer fiscal d'un dirigeant se rattache au dossier d'un client lié (voir « Autres missions du cabinet ») (décision de Claude, option recommandée, QW30-9). Le SIREN d'un dossier est unique dans le cabinet seulement, jamais dans tout le logiciel. Aucun dossier ne se crée au SIREN du cabinet lui-même, dont la comptabilité se tient dans l'espace de sa société (voir « Comptabilité de la société ») (décision de Claude, option recommandée).

**Raison** : Plan eq59 (décision de l'éditeur, option A : aucun dossier, aucune fiche, aucune facture hors des clients liés ; A14 ; N5 ; N6 ; C16) : « liés ou non », le foyer « à part » et « seul le propriétaire crée un dossier » disparaissent ; « Dossiers du cabinet », l'unicité du SIREN dans le cabinet seulement et le refus du SIREN du cabinet restent mot pour mot. Marques : décision de l'éditeur sur les seuls clients liés ; naissance par le lien (Q8) et foyer rattaché (QW30-9, option a) : décision de Claude, option recommandée ; la marque de fin reste.

#### Ligne 60 [eq60]

**Ce qui change**

- après « …  - » : − « Créer un dossier ne lit jamais les sociétés inscrites : le dossier naît non lié et ne contient que ce que le cabinet saisit. Seul le geste « Inviter sur PILIQI » apprend » ; + « Seul l'envoi d'une invitation par « Inviter un client » apprend au cabinet »
- après « …être invité par votre cabinet. » » : − « et le dossier reste non lié. » ; + « ; une invitation refusée, retirée ou expirée ne fait naître aucun dossier (invitation sans dossier : décision de Claude, option recommandée ; le reste : décision de l'éditeur). »

**Avant**

>   - Créer un dossier ne lit jamais les sociétés inscrites : le dossier naît non lié et ne contient que ce que le cabinet saisit. Seul le geste « Inviter sur PILIQI » apprend que le SIREN est inscrit, l'invitation devenant alors une demande de rattachement ; pour le SIREN d'une société inscrite comme cabinet, l'invitation reçoit le refus « Ce SIREN ne peut pas être invité par votre cabinet. » et le dossier reste non lié.

**Après**

>   - Seul l'envoi d'une invitation par « Inviter un client » apprend au cabinet que le SIREN est inscrit, l'invitation devenant alors une demande de rattachement ; pour le SIREN d'une société inscrite comme cabinet, l'invitation reçoit le refus « Ce SIREN ne peut pas être invité par votre cabinet. » ; une invitation refusée, retirée ou expirée ne fait naître aucun dossier (invitation sans dossier : décision de Claude, option recommandée ; le reste : décision de l'éditeur).

**Raison** : Plan eq60 (A15 ; N2 ; C23) : ligne « à retirer » (création d'un dossier non lié) remplacée sur place par la règle qui en reste : seul l'envoi de « Inviter un client » révèle un SIREN inscrit ; message de refus gardé mot pour mot. La ligne n'avait pas de marque, donc décision de l'éditeur, qui reste pour son début et se dit ; marque de Claude nommée sur la seule dernière phrase.

#### Ligne 61 [eq61]

**Ce qui change**

- après « …  - Un dossier est » : − « non lié, en invitation, lié ou au lien terminé. L'acceptation d'un lien et le » ; + « « lié » ou « au lien terminé ». Il naît, sans équipe, dans la transaction qui fait naître le lien : acceptation d'une invitation avec « Votre comptable », ajout de « Votre comptable » par une société dont l'invitation est « En attente », acceptation d'une demande ou »
- après « …lien et le rattachement d'une déclaration » : − « créent le dossier de ce SIREN, ou relient celui qui existe, sans équipe » ; + « ; un dossier au lien terminé du même SIREN y est relié et redevient « lié », avec son historique et ses travaux, sans jamais lire les données de l'ancienne société quand une nouvelle société du même SIREN s'est inscrite, son équipe se recomposant, l'identification du client se refaisant, la vigilance de l'ancienne relation gardant son propre délai quand sa fin est notée (plus bas, « La vigilance anti-blanchiment ») et une nouvelle lettre de mission se signant dans « Mon cabinet » ; à la reliaison, le montant à régler depuis la fin du lien revient à la seule part rendue déjà notée, qui reste dans l'« À faire » jusqu'à son avoir d'acompte, comptée une seule fois si le lien prend fin de nouveau, et l'« À faire » se ferme pour le reste : la provision dont la répartition restait à noter s'impute sur une facture du nouveau lien ou se constate par un avoir d'acompte, et une part gardée ne s'impute jamais (voir « Tables de la base, suite ») ; aucun dossier ne naît d'une invitation envoyée, refusée, retirée ou expirée, ni d'une validation sans « Votre comptable » ; une invitation refusée par un ancien client laisse son dossier tel quel ; l'unicité (cabinet, SIREN) tient deux naissances en même temps (voir « Tables de la base, suite ») »
- après « …existe, sans équipe ; le propriétaire » : − « la compose. » ; + « compose l'équipe (deux états et équipe composée par le propriétaire : décision de l'éditeur ; le reste : décision de Claude, option recommandée). »

**Avant**

>   - Un dossier est non lié, en invitation, lié ou au lien terminé. L'acceptation d'un lien et le rattachement d'une déclaration créent le dossier de ce SIREN, ou relient celui qui existe, sans équipe ; le propriétaire la compose.

**Après**

>   - Un dossier est « lié » ou « au lien terminé ». Il naît, sans équipe, dans la transaction qui fait naître le lien : acceptation d'une invitation avec « Votre comptable », ajout de « Votre comptable » par une société dont l'invitation est « En attente », acceptation d'une demande ou rattachement d'une déclaration ; un dossier au lien terminé du même SIREN y est relié et redevient « lié », avec son historique et ses travaux, sans jamais lire les données de l'ancienne société quand une nouvelle société du même SIREN s'est inscrite, son équipe se recomposant, l'identification du client se refaisant, la vigilance de l'ancienne relation gardant son propre délai quand sa fin est notée (plus bas, « La vigilance anti-blanchiment ») et une nouvelle lettre de mission se signant dans « Mon cabinet » ; à la reliaison, le montant à régler depuis la fin du lien revient à la seule part rendue déjà notée, qui reste dans l'« À faire » jusqu'à son avoir d'acompte, comptée une seule fois si le lien prend fin de nouveau, et l'« À faire » se ferme pour le reste : la provision dont la répartition restait à noter s'impute sur une facture du nouveau lien ou se constate par un avoir d'acompte, et une part gardée ne s'impute jamais (voir « Tables de la base, suite ») ; aucun dossier ne naît d'une invitation envoyée, refusée, retirée ou expirée, ni d'une validation sans « Votre comptable » ; une invitation refusée par un ancien client laisse son dossier tel quel ; l'unicité (cabinet, SIREN) tient deux naissances en même temps (voir « Tables de la base, suite ») ; le propriétaire compose l'équipe (deux états et équipe composée par le propriétaire : décision de l'éditeur ; le reste : décision de Claude, option recommandée).

**Raison** : Plan eq61 (N1 ; A16 ; PO10, option a ; C9, option a ; décision de l'éditeur, option A : plus d'état « non lié » ni « en invitation ») : le dossier naît dans la transaction du lien et un ancien dossier se relie. La ligne n'avait pas de marque : les deux états et l'équipe composée par le propriétaire restent décision de l'éditeur ; naissance, retour d'un ancien client, invitations sans dossier et unicité : décision de Claude, option recommandée, marque nommée pour ne pas changer celle du reste. Tour 1 : (T1-4) C9, option a, écrite en entier : la vigilance de l'ancienne relation garde son propre délai, la règle de la l. 76 disant qu'une relation sans fin notée se poursuit dans la nouvelle ; (T1-18) à la reliaison, la note de la répartition étant refusée tant que le lien dure, la provision encore à répartir s'impute ou se constate par un avoir d'acompte, le montant à régler revient à zéro et l'« À faire » se ferme ; une part gardée ne s'impute jamais, sinon elle serait déduite deux fois. Tour 2 (T2-4) : une part rendue déjà notée, somme due au client, garde son rappel après la reliaison, jusqu'à son avoir d'acompte (`tables-de-la-base-suite.md`, « Lectures de la fin du lien »). Tour 3 (T3-2) : une nouvelle fin du lien pose le montant à régler au montant relu dans les documents, au lieu de l'y ajouter, et compte donc une seule fois la part rendue notée avant la reliaison (`tables-de-la-base-suite.md`, « Lectures de la fin du lien »).

#### Ligne 63 [eq63]

**Ce qui change**

- après « …du cabinet, choisi par le propriétaire » : − « à la création du dossier, » ; + « dans « Inviter un client » ou, pour une demande de la société, dans la fenêtre où il l'accepte, »
- après « …d'office quand le cabinet n'en a » : − « qu'un, et que lui seul change » ; + « qu'un ; pour le rattachement d'une déclaration, le siège du cabinet s'il est ouvert, sinon le plus ancien de ses établissements ouverts et, s'il n'en a aucun d'ouvert, le dernier qu'il a fermé, aucune fiche ni facture ne s'y faisant jusqu'à ce que le propriétaire en choisisse un ouvert ; un dossier relié garde le sien s'il est encore ouvert, sinon prend celui du nouveau lien ; lui seul le change, jamais sur un dossier au lien terminé »

**Avant**

>   - Chaque dossier porte un établissement de facturation du cabinet, choisi par le propriétaire à la création du dossier, proposé d'office quand le cabinet n'en a qu'un, et que lui seul change ; la fiche client et chaque facture d'honoraires du dossier se font dans cet établissement ; un changement vaut pour les factures suivantes, jamais pour une facture émise, et n'ouvre à aucun membre, à ce seul titre, la caisse ni les documents de cet établissement (décision de Claude, option recommandée).

**Après**

>   - Chaque dossier porte un établissement de facturation du cabinet, choisi par le propriétaire dans « Inviter un client » ou, pour une demande de la société, dans la fenêtre où il l'accepte, proposé d'office quand le cabinet n'en a qu'un ; pour le rattachement d'une déclaration, le siège du cabinet s'il est ouvert, sinon le plus ancien de ses établissements ouverts et, s'il n'en a aucun d'ouvert, le dernier qu'il a fermé, aucune fiche ni facture ne s'y faisant jusqu'à ce que le propriétaire en choisisse un ouvert ; un dossier relié garde le sien s'il est encore ouvert, sinon prend celui du nouveau lien ; lui seul le change, jamais sur un dossier au lien terminé ; la fiche client et chaque facture d'honoraires du dossier se font dans cet établissement ; un changement vaut pour les factures suivantes, jamais pour une facture émise, et n'ouvre à aucun membre, à ce seul titre, la caisse ni les documents de cet établissement (décision de Claude, option recommandée).

**Raison** : Plan eq63 (K4, option a ; A17 ; PO2, option a ; C10, option a) : le dossier ne se crée plus à la main, l'établissement de facturation se choisit à l'invitation, à l'acceptation d'une demande ou d'office au rattachement d'une déclaration. « Premier établissement ouvert » du plan écrit « le plus ancien de ses établissements ouverts » pour être sans ambiguïté, et le dossier relié dont l'établissement est fermé prend celui du nouveau lien (même option). La ligne entière est déjà « (décision de Claude, option recommandée) », qui couvre l'ajout. Tour 1 (T1-17) : un cabinet sans établissement ouvert reste actif (`cabinets.md` l. 35) et l'établissement de facturation est exigé dès la naissance (`tables-de-la-base-suite.md`) : le rattachement d'une déclaration, automatique, prend le dernier établissement fermé, plutôt que d'attendre, ce qui retarderait le lien du client ; son test est dans `cabinets-suite.md`.

#### Ligne 64 [eq64]

**Ce qui change**

- après « …établissement ou reprend celle qui y » : − « existe » ; + « existe, chaque fiche portant la référence de son dossier (voir « Tables de la base, suite ») »
- après « …Mission » lit les factures de » : − « chaque ligne de l'historique, » ; + « toutes les fiches du dossier, »

**Avant**

>     - Le dossier garde l'historique de ses établissements de facturation, en ajout seul (établissement, fiche client visée par (etablissement_id, client_id), date) ; changer d'établissement crée, dans la même transaction, la fiche client dans le nouvel établissement ou reprend celle qui y existe ; l'onglet « Mission » lit les factures de chaque ligne de l'historique, chacune filtrée par son établissement et sa fiche (décision de Claude, option recommandée).

**Après**

>     - Le dossier garde l'historique de ses établissements de facturation, en ajout seul (établissement, fiche client visée par (etablissement_id, client_id), date) ; changer d'établissement crée, dans la même transaction, la fiche client dans le nouvel établissement ou reprend celle qui y existe, chaque fiche portant la référence de son dossier (voir « Tables de la base, suite ») ; l'onglet « Mission » lit les factures de toutes les fiches du dossier, chacune filtrée par son établissement et sa fiche (décision de Claude, option recommandée).

**Raison** : Plan eq64 (K6, option a ; D3) : la fiche client porte une référence composée vers son dossier ; l'onglet « Mission » lit toutes les fiches du dossier, comme isolation-cabinets.md (ic40). La ligne entière est déjà « (décision de Claude, option recommandée) ».

#### Ligne 65 [eq65]

**Ce qui change**

- après « …- La fiche client d'un dossier » : + « lié »
- après « …dans cet établissement, comme toute facture » : + « ; aucune nouvelle fiche ni facture sans dossier lié (voir `cabinets-suite.md`, « Seulement ses clients liés ») »
- après « …« Facturer » : décision de » : − « Claude). » ; + « Claude ; aucune fiche ni facture sans dossier lié : décision de l'éditeur). »

**Avant**

>     - La fiche client d'un dossier se crée par le propriétaire du cabinet ou par un membre de l'équipe du dossier qui a, dans l'établissement de facturation, l'autorisation de créer un client ; la facture d'honoraires s'émet par le propriétaire du cabinet ou par un membre à qui il coche « Facturer » dans cet établissement, comme toute facture (fiche client : décision de Claude, option recommandée ; « Facturer » : décision de Claude).

**Après**

>     - La fiche client d'un dossier lié se crée par le propriétaire du cabinet ou par un membre de l'équipe du dossier qui a, dans l'établissement de facturation, l'autorisation de créer un client ; la facture d'honoraires s'émet par le propriétaire du cabinet ou par un membre à qui il coche « Facturer » dans cet établissement, comme toute facture ; aucune nouvelle fiche ni facture sans dossier lié (voir `cabinets-suite.md`, « Seulement ses clients liés ») (fiche client : décision de Claude, option recommandée ; « Facturer » : décision de Claude ; aucune fiche ni facture sans dossier lié : décision de l'éditeur).

**Raison** : Plan eq65 (B5 ; N3 ; C4 ; décision de l'éditeur, option A : aucune fiche ni facture hors des clients liés). Écart avec la marque du plan : « aucune nouvelle fiche ni facture sans dossier lié » est la décision de l'éditeur (cabinets.md la marque ainsi, point cb26), d'où « décision de l'éditeur » sur cette seule partie ; « nouvelle » parce que les fiches et factures déjà nées restent après la fin du lien. Les marques existantes restent.

#### Ligne 69 [eq69] — questions : E3

**Ce qui change**

- après « …mission. ») ; un client qui » : − « n'est pas sur PILIQI la signe hors de PILIQI, le signataire déposant le PDF signé et la date de cette signature, et la page dit « Signée hors de PILIQI le JJ/MM/AAAA » » ; + « arrive avec une lettre de mission papier la signe de nouveau dans « Mon cabinet » ; l'ancienne lettre papier se dépose comme pièce du dossier, avec sa date, sans valoir signature, et aucun honoraire ne se propose avant la nouvelle signature (voir « Production comptable du cabinet ») »
- après « …le JJ/MM/AAAA » (signature du client » : + « et lettre papier »

**Avant**

>     - Le signataire signe d'abord, avec la double authentification redemandée, une fois enregistrés l'identification du client, son niveau de risque et la case de l'article 163 ; puis seul le propriétaire du client la signe, dans « Mon cabinet », avec la double authentification, son nom et sa qualité (président, gérant…) tapés (« Seul le propriétaire de la société signe la lettre de mission. ») ; un client qui n'est pas sur PILIQI la signe hors de PILIQI, le signataire déposant le PDF signé et la date de cette signature, et la page dit « Signée hors de PILIQI le JJ/MM/AAAA » (signature du client : décision de Claude, option recommandée).

**Après**

>     - Le signataire signe d'abord, avec la double authentification redemandée, une fois enregistrés l'identification du client, son niveau de risque et la case de l'article 163 ; puis seul le propriétaire du client la signe, dans « Mon cabinet », avec la double authentification, son nom et sa qualité (président, gérant…) tapés (« Seul le propriétaire de la société signe la lettre de mission. ») ; un client qui arrive avec une lettre de mission papier la signe de nouveau dans « Mon cabinet » ; l'ancienne lettre papier se dépose comme pièce du dossier, avec sa date, sans valoir signature, et aucun honoraire ne se propose avant la nouvelle signature (voir « Production comptable du cabinet ») (signature du client et lettre papier : décision de Claude, option recommandée).

**Raison** : Plan eq69 (A19 ; C11 ; E3, option a appliquée en attendant la réponse de l'éditeur) : le client hors de PILIQI n'existe plus ; la lettre papier d'un client lié se signe de nouveau dans « Mon cabinet ». La marque existante s'étend à la lettre papier, sans code de question.

#### Ligne 72 [eq72] — questions : E1

**Ce qui change**

- après « …aux partages du client : le » : − « cabinet garde en lecture son dossier de révision et ses livrables, et » ; + « dossier passe « au lien terminé », en lecture seule, gardé dix ans, sans plus aucune facture (décision de l'éditeur) ; son équipe le lit selon ses rôles, dossier de révision, production, livrables, FEC, téléchargements et export compris ; ses mois se figent encore d'eux-mêmes et l'exercice inachevé se termine hors de PILIQI ; s'y refusent tout geste de production, toute échéance nouvelle, toute ligne d'« Honoraires à facturer », facture, émission d'un brouillon de facture, qui se supprime seulement, provision, dépôt, question ou lettre de mission et tout changement d'établissement de facturation ; restent permis la note de la fin de la relation et, tant que la société du cabinet et l'établissement de la facture ne sont pas en lecture seule (voir `cabinets-suite.md`, « Restent permis »), sur une facture déjà émise l'avoir, le paiement noté, le lien de paiement et la relance, sur une provision non imputée, la note de sa répartition et l'avoir d'acompte de sa part rendue, et, sur un crédit, son imputation et son remboursement noté ; le dossier ne fait plus naître d'entrée dans l'« À faire » de l'espace du cabinet, hors la fin de la relation à noter, son rappel de chaque année et la provision ou le crédit à régler (voir « Production comptable du cabinet ») (décision de Claude, option recommandée) ; »

**Avant**

>   - À la fin d'un lien, le dossier et son équipe restent au cabinet, sans plus aucun accès aux pièces ni aux partages du client : le cabinet garde en lecture son dossier de révision et ses livrables, et le client garde les livrables qui lui ont été remis et les CA3 déposées pour lui (voir « Déclaration de TVA »).

**Après**

>   - À la fin d'un lien, le dossier et son équipe restent au cabinet, sans plus aucun accès aux pièces ni aux partages du client : le dossier passe « au lien terminé », en lecture seule, gardé dix ans, sans plus aucune facture (décision de l'éditeur) ; son équipe le lit selon ses rôles, dossier de révision, production, livrables, FEC, téléchargements et export compris ; ses mois se figent encore d'eux-mêmes et l'exercice inachevé se termine hors de PILIQI ; s'y refusent tout geste de production, toute échéance nouvelle, toute ligne d'« Honoraires à facturer », facture, émission d'un brouillon de facture, qui se supprime seulement, provision, dépôt, question ou lettre de mission et tout changement d'établissement de facturation ; restent permis la note de la fin de la relation et, tant que la société du cabinet et l'établissement de la facture ne sont pas en lecture seule (voir `cabinets-suite.md`, « Restent permis »), sur une facture déjà émise l'avoir, le paiement noté, le lien de paiement et la relance, sur une provision non imputée, la note de sa répartition et l'avoir d'acompte de sa part rendue, et, sur un crédit, son imputation et son remboursement noté ; le dossier ne fait plus naître d'entrée dans l'« À faire » de l'espace du cabinet, hors la fin de la relation à noter, son rappel de chaque année et la provision ou le crédit à régler (voir « Production comptable du cabinet ») (décision de Claude, option recommandée) ; le client garde les livrables qui lui ont été remis et les CA3 déposées pour lui (voir « Déclaration de TVA »).

**Raison** : Plan eq72 (décision de l'éditeur : dossier au lien terminé en lecture seule, aucune nouvelle facture ; A20 ; N4 ; PO15, option a ; C8, option a ; C10, option a ; E1, version stricte en attendant la réponse ; critique du plan, défaut A2). Gardés : « sans plus aucun accès aux pièces ni aux partages du client », le dossier de révision et les livrables en lecture, et « le client garde les livrables qui lui ont été remis et les CA3 déposées pour lui (voir « Déclaration de TVA ») », qui reste sans marque (décision de l'éditeur). L'« À faire » est limité à l'espace du cabinet : les factures émises restent relançables (pr30). Marques : lecture seule et aucune facture : décision de l'éditeur ; lecture par l'équipe, figement, gestes refusés et permis, « À faire » : décision de Claude, option recommandée. À la fusion : les gestes permis sur un crédit après la fin du lien sont ceux de `cabinets-suite.md` (« Restent permis, même le lien fini »), de la garde de `tables-de-la-base-suite.md` et de la ligne « Fin du lien et honoraires » : son imputation sur une facture encore due et son remboursement noté, pour tout crédit du client ; la ligne ne nommait que le remboursement noté du crédit de la provision, ce qui aurait refusé l'imputation que les trois autres règles demandent. Tour 1 : (T1-7) l'émission d'un brouillon est refusée, le brouillon se supprimant seulement ; (T1-5) les gestes permis demandent que l'établissement de la facture ne soit pas en lecture seule (`societe-et-etablissements.md` l. 18), comme le dit « Restent permis » ; (T1-28) le rappel de chaque année de la relation qui continue hors de PILIQI.

#### Ligne 76 [eq76] — questions : QW30-8

**Ce qui change**

- après « …de la mission, puis s'efface ; » : + « elle se range par relation, une par lien du dossier, chaque nouveau lien ouvrant une relation sans date de fin : seule s'efface la vigilance d'une relation finie depuis cinq ans, et celle d'une relation sans fin notée au jour d'une reliaison se poursuit dans la nouvelle, l'ancienne, reprise, sortant de l'« À faire » ; »
- après « …le propriétaire ou le signataire note » : − « dans le dossier, » ; + « pour la relation qu'elle termine, »
- après « …demande à la fin d'un lien » : + « en deux choix, « La relation a pris fin le JJ/MM/AAAA » ou « La relation continue hors de PILIQI » ; dans le second, les cinq ans ne partent pas, les revues s'arrêtent, la note reste possible plus tard sur le dossier au lien terminé et l'« À faire » la redemande chaque année à la date du choix ; le refus de la mission, noté par le propriétaire ou le signataire, met fin au lien et fait partir les cinq ans de sa date ; au départ ou à la révocation du cabinet, voir `cabinets-suite.md`, « Départ d'un cabinet » ; tables et index : voir « Tables de la base, suite » »

**Avant**

>     - La vigilance anti-blanchiment d'un dossier (identification du client et de son bénéficiaire effectif, copies et extraits, niveau de risque, revues, décisions, accords du responsable du dispositif) se garde cinq ans après la fin de la relation avec le client ou le refus de la mission, puis s'efface ; la fin de la relation est la date que le propriétaire ou le signataire note dans le dossier, et que l'« À faire » du propriétaire lui demande à la fin d'un lien (CMF, L. 561-12 ; règlement (UE) 2024/1624, art. 77, à partir du 10/07/2027 ; RGPD, art. 5, § 1, e) (décision de Claude, option recommandée).

**Après**

>     - La vigilance anti-blanchiment d'un dossier (identification du client et de son bénéficiaire effectif, copies et extraits, niveau de risque, revues, décisions, accords du responsable du dispositif) se garde cinq ans après la fin de la relation avec le client ou le refus de la mission, puis s'efface ; elle se range par relation, une par lien du dossier, chaque nouveau lien ouvrant une relation sans date de fin : seule s'efface la vigilance d'une relation finie depuis cinq ans, et celle d'une relation sans fin notée au jour d'une reliaison se poursuit dans la nouvelle, l'ancienne, reprise, sortant de l'« À faire » ; la fin de la relation est la date que le propriétaire ou le signataire note pour la relation qu'elle termine, et que l'« À faire » du propriétaire lui demande à la fin d'un lien en deux choix, « La relation a pris fin le JJ/MM/AAAA » ou « La relation continue hors de PILIQI » ; dans le second, les cinq ans ne partent pas, les revues s'arrêtent, la note reste possible plus tard sur le dossier au lien terminé et l'« À faire » la redemande chaque année à la date du choix ; le refus de la mission, noté par le propriétaire ou le signataire, met fin au lien et fait partir les cinq ans de sa date ; au départ ou à la révocation du cabinet, voir `cabinets-suite.md`, « Départ d'un cabinet » ; tables et index : voir « Tables de la base, suite » (CMF, L. 561-12 ; règlement (UE) 2024/1624, art. 77, à partir du 10/07/2027 ; RGPD, art. 5, § 1, e) (décision de Claude, option recommandée).

**Raison** : Plan eq76 (K2, option a ; A21, « retirer le refus » écarté par K2 ; C7, option a ; PO15, option a ; DROIT-c : CMF, L. 561-12, cinq ans après la cessation de la relation). « se garde cinq ans après la fin de la relation avec le client ou le refus de la mission », cité par lois-a-relire.md, reste mot pour mot. « Revues annuelles » du plan devient « les revues » : leur délai se règle en mois par le cabinet, sans défaut (l. 51). La ligne entière est déjà « (décision de Claude, option recommandée) ». À la fusion : renvoi vers `cabinets-suite.md`, « Départ d'un cabinet », où la date de la fin du lien tient lieu, pour l'effacement de la vigilance par PILIQI, de la fin de la relation que personne ne peut plus noter quand le départ ou la révocation met la société du cabinet en lecture seule (QW30-8, option a). Tour 1 : (T1-10, bloquant) la vigilance se range par relation et la fin se note pour chaque relation : à la reliaison, la date de fin de l'ancienne relation, notée dans le dossier, aurait fait effacer l'identification refaite pour la relation en cours cinq ans après l'ancienne fin, contre le CMF, L. 561-12 (cinq ans à compter de la cessation de la relation) ; seule s'efface la vigilance d'une relation finie depuis cinq ans, un nouveau lien ouvre une relation sans date de fin, et une relation sans fin notée au jour de la reliaison se poursuit dans la nouvelle ; (T1-28) avec « La relation continue hors de PILIQI », l'« À faire » redemande la fin chaque année (RGPD, art. 5, § 1, e) ; (T1-21) les index de ces « À faire » sont nommés dans `tables-de-la-base-suite.md`, « Relations d'un dossier ». `conservation-et-effacements.md` l. 34 est mise en accord (entrée du tour 1).

### `.claude/rules/facture-electronique.md`

#### Ligne 28 [fe28]

**Ce qui change**

- après « …  - Le cabinet » : − « peut recevoir, pour ses dossiers non liés, les factures d'une ou de plusieurs autres plateformes agréées (UBL, CII, Factur-X). » ; + « ne reçoit, pour ses clients, aucune facture d'une autre plateforme agréée : il ne lit les factures d'un client lié que par ce que le lien lui ouvre (voir « Cabinets d'expertise comptable ») (décision de l'éditeur). »

**Avant**

>   - Le cabinet peut recevoir, pour ses dossiers non liés, les factures d'une ou de plusieurs autres plateformes agréées (UBL, CII, Factur-X).

**Après**

>   - Le cabinet ne reçoit, pour ses clients, aucune facture d'une autre plateforme agréée : il ne lit les factures d'un client lié que par ce que le lien lui ouvre (voir « Cabinets d'expertise comptable ») (décision de l'éditeur).

**Raison** : Plan fe28 (A40 ; décision de l'éditeur, option A : plus de dossier non lié) : ligne « à retirer » remplacée sur place par la règle qui en reste. Limité aux factures du client : le cabinet dépose aussi lui-même des pièces dans un dossier (relevé importé, lettre papier). Marque « (décision de l'éditeur) » ajoutée, comme le demande le plan, la ligne n'en ayant pas.

### `.claude/rules/inscription-et-verification.md`

#### Ligne 71 [iv71]

**Ce qui change**

- après « …activité, et y facture ses honoraires » : + « à ses seuls clients liés »

**Avant**

>   - Un cabinet d'expertise comptable a ses établissements, créés à l'inscription comme ceux de toute société, sans aucune activité, et y facture ses honoraires avec le moteur de vente de toutes les sociétés (numérotation de l'établissement, calcul ligne par ligne, avoirs, paiements, relances, caisse sécurisée et clôtures, facture électronique) ; sa page du lien d'inscription ne montre ni activité, ni caisse, ni étape de vente, son propriétaire facturant d'office dans chaque établissement du cabinet, et qui facture dans ces établissements suit « Cabinets d'expertise comptable » et « Comptes et équipe » (décision de l'éditeur, précisée par Claude, option recommandée).

**Après**

>   - Un cabinet d'expertise comptable a ses établissements, créés à l'inscription comme ceux de toute société, sans aucune activité, et y facture ses honoraires à ses seuls clients liés avec le moteur de vente de toutes les sociétés (numérotation de l'établissement, calcul ligne par ligne, avoirs, paiements, relances, caisse sécurisée et clôtures, facture électronique) ; sa page du lien d'inscription ne montre ni activité, ni caisse, ni étape de vente, son propriétaire facturant d'office dans chaque établissement du cabinet, et qui facture dans ces établissements suit « Cabinets d'expertise comptable » et « Comptes et équipe » (décision de l'éditeur, précisée par Claude, option recommandée).

**Raison** : Décision de l'éditeur : le cabinet facture ses honoraires à ses seuls clients liés (B4) ; la marque de la ligne couvre l'ajout ; le reste (W29) ne change pas.

### `.claude/rules/isolation-cabinets.md`

#### Ligne 33 [ic33]

**Ce qui change**

- après « …de la société d'un client lié » : − « (active, suspendue, résiliée, close), » ; + « (active ou suspendue), »
- après « …société que pose son geste, après » : + « le verrou en partage de la ligne de cette société dans `societes`, dont rien ne lui est rendu, puis »
- après « …après la relecture sous verrou du » : − « lien » ; + « cabinet »
- après « …verrou du lien actif et du » : − « cabinet actif » ; + « lien actif (voir « Tables de la base, suite », « Verrous d'un dossier ») »

**Avant**

>     - dans l'espace du cabinet (accueil, liste des dossiers, dossier et sa comptabilité), pour le propriétaire et les membres de l'équipe du dossier, le seul état de la société d'un client lié (active, suspendue, résiliée, close), lu dans la société par le lien actif (décision de Claude), et, pour régler ce que le cabinet y voit et y fait, le seul fait qu'elle a pris ce jour-là « Comptabilité », « Charges » ou « TVA en temps réel », lu dans `fonctions_societe` par le lien actif, jamais ses dates, ses prix, ses options, sa place des documents ni ses autres fonctions (décision de Claude, option recommandée) ; le cabinet écrit aussi, par le lien actif, dans la place des documents de la société d'un client lié, la seule taille d'un fichier qu'il dépose chez elle et qui y compte (pièce d'une charge ou d'une note de frais ; voir « Place des documents déposés »), par la seule fonction de la base `SECURITY DEFINER` qui ajoute un envoi, appelée dans le contexte de cette société que pose son geste, après la relecture sous verrou du lien actif et du cabinet actif ; elle ne lui rend que l'acceptation de l'envoi, jamais la place, un pourcentage ni un seuil, et l'envoi s'inscrit au journal d'audit de la société ; le dépôt de l'expert-comptable déclaré, fait dans l'espace de la société, s'ajoute de même à `place_documents` de cette société, dans son contexte, par la même fonction, sans jamais s'y refuser (dépôt compté chez le client : décision de l'éditeur ; le reste : décision de Claude, option recommandée) ;

**Après**

>     - dans l'espace du cabinet (accueil, liste des dossiers, dossier et sa comptabilité), pour le propriétaire et les membres de l'équipe du dossier, le seul état de la société d'un client lié (active ou suspendue), lu dans la société par le lien actif (décision de Claude), et, pour régler ce que le cabinet y voit et y fait, le seul fait qu'elle a pris ce jour-là « Comptabilité », « Charges » ou « TVA en temps réel », lu dans `fonctions_societe` par le lien actif, jamais ses dates, ses prix, ses options, sa place des documents ni ses autres fonctions (décision de Claude, option recommandée) ; le cabinet écrit aussi, par le lien actif, dans la place des documents de la société d'un client lié, la seule taille d'un fichier qu'il dépose chez elle et qui y compte (pièce d'une charge ou d'une note de frais ; voir « Place des documents déposés »), par la seule fonction de la base `SECURITY DEFINER` qui ajoute un envoi, appelée dans le contexte de cette société que pose son geste, après le verrou en partage de la ligne de cette société dans `societes`, dont rien ne lui est rendu, puis la relecture sous verrou du cabinet actif et du lien actif (voir « Tables de la base, suite », « Verrous d'un dossier ») ; elle ne lui rend que l'acceptation de l'envoi, jamais la place, un pourcentage ni un seuil, et l'envoi s'inscrit au journal d'audit de la société ; le dépôt de l'expert-comptable déclaré, fait dans l'espace de la société, s'ajoute de même à `place_documents` de cette société, dans son contexte, par la même fonction, sans jamais s'y refuser (dépôt compté chez le client : décision de l'éditeur ; le reste : décision de Claude, option recommandée) ;

**Raison** : K1 : la résiliation et la clôture d'une société cliente mettent fin au lien, qui ne lit donc plus qu'une société active ou suspendue (D4 passé « à changer ») ; le reste de la ligne, dont le texte du lot 1 sur la place, ne change pas. Tour 3 (T3-7) : contradiction avec le lot 1, dont le texte sur la place change donc ici : l'envoi du cabinet lié chez son client verrouille d'abord en partage la ligne de la société cliente dans `societes`, comme la fin d'un lien la verrouille d'abord (`cabinets.md` l. 42), puis relit le cabinet et le lien, dans l'ordre de `tables-de-la-base-suite.md` (« Verrous d'un dossier ») ; ce verrou d'une ligne d'une autre portée est nommé ici, la liste ne permettant que ce qu'elle nomme ; la ligne de `place_documents` reste la dernière.

#### Ligne 39 [ic39] — questions : QW30-10

**Ce qui change**

- après « …fiche client d'un client lié depuis » : − « la lettre de mission de »
- après « …la reprendre (décision de Claude, option » : − « recommandée), » ; + « recommandée, QW30-10), »
- après « …l'équipe de ce dossier qui le » : − « fait » ; + « fait, et, pour la garde « client lié », le seul état du lien du dossier de la fiche et l'instant de la naissance de ce lien (voir « Tables de la base, suite », « Instants du départ d'un cabinet »), relus dans le cabinet sous verrou partagé dans la transaction de l'écriture, puis, pour qui fait un geste sur une fiche du dossier, même sans rôle dans le dossier, l'état et le montant à régler du dossier, sous son verrou, sans les lui montrer (voir « Tables de la base, suite », « Verrous d'un dossier »), jamais rien d'une société inscrite (voir `cabinets-suite.md`, « Seulement ses clients liés ») (décision de Claude, option recommandée) »

**Avant**

>     - dans un établissement du cabinet, pour créer la fiche client d'un client lié depuis la lettre de mission de son dossier, ou la reprendre (décision de Claude, option recommandée), son identité légale (dénomination, SIREN, n° de TVA, adresse du siège), copiée dans la fiche au moment du geste, pour le propriétaire et le membre de l'équipe de ce dossier qui le fait ;

**Après**

>     - dans un établissement du cabinet, pour créer la fiche client d'un client lié depuis son dossier, ou la reprendre (décision de Claude, option recommandée, QW30-10), son identité légale (dénomination, SIREN, n° de TVA, adresse du siège), copiée dans la fiche au moment du geste, pour le propriétaire et le membre de l'équipe de ce dossier qui le fait, et, pour la garde « client lié », le seul état du lien du dossier de la fiche et l'instant de la naissance de ce lien (voir « Tables de la base, suite », « Instants du départ d'un cabinet »), relus dans le cabinet sous verrou partagé dans la transaction de l'écriture, puis, pour qui fait un geste sur une fiche du dossier, même sans rôle dans le dossier, l'état et le montant à régler du dossier, sous son verrou, sans les lui montrer (voir « Tables de la base, suite », « Verrous d'un dossier »), jamais rien d'une société inscrite (voir `cabinets-suite.md`, « Seulement ses clients liés ») (décision de Claude, option recommandée) ;

**Raison** : QW30-10, option a : la fiche naît du dossier, sans lettre de mission signée dans PILIQI (même règle que cabinets.md, point cb26) ; lecture de la garde « client lié » (B10, N3, critique-du-releve § 2.6), marquée sur la seule partie nouvelle. Tour 2 (T2-2) : le compte qui facture ou fait un autre geste sur une fiche, même sans rôle dans le dossier, verrouille le dossier et n'en lit que l'état et le montant à régler, par la politique de la société du cabinet. Tour 6 : (T6-1, T6-4) depuis T6-1, `verrouiller_lien_actif`, que la garde « client lié » appelle (`tables-de-la-base-suite.md`, « Garde « client lié » »), compare l'instant de la naissance du lien à celui du dernier passage « Résiliée » de la société du cabinet et ne rend pas un lien né avant ce passage ; la garde lit donc, de la ligne du lien, qui appartient à la société cliente, son état et cet instant ; la relecture de T6-4 nomme l'instant que lit la tâche du départ, et la même raison (`isolation-et-lectures.md` l. 57 : lecture limitée aux champs nécessaires) veut qu'il soit nommé ici ; la garde se fait dans un établissement du cabinet, et non chez le client : `isolation-et-lectures.md` l. 51 ne la couvre pas ; l'instant du passage est sur la ligne de la société du cabinet, lue dans son propre contexte, sans lecture hors portée ; décision technique : aucune question. Tour 7 : (T7-1) dans « l'instant de sa naissance », « sa » pouvait viser la fiche, le dossier ou le lien : la ligne dit « l'instant de la naissance de ce lien » ; décision technique : aucune question.

#### Ligne 40 [ic40] — questions : QW30-7

**Ce qui change**

- après « …mission, les factures d'honoraires de ce » : − « client dans l'établissement de facturation du dossier » ; + « client, de toutes les fiches du dossier, dans chaque établissement de facturation qu'il a eu »
- après « …dû, retard), lues par une requête » : − « filtrée par cet » ; + « filtrée, pour chaque fiche, par son »
- après « …par cet établissement et par la » : − « fiche client du dossier, » ; + « fiche, que la référence de la fiche vers le dossier désigne, »
- après « …autres documents ni la caisse de » : − « cet établissement (décision de Claude). » ; + « ces établissements (décision de Claude) ; de même, dans l'espace du cabinet, pour son propriétaire, l'« À faire » « [Client] : [montant] de provision ou de crédit reste à régler depuis la fin du lien. », qui lit le seul montant que le dossier en garde, et la liste de « Quitter PILIQI », qui lit dans chaque établissement du cabinet, l'un après l'autre, les provisions non imputées, les crédits et les factures encore dues de ses clients, sur leurs index (voir « Tables de la base, suite »), sans ouvrir les autres documents ni la caisse ; de même, sans rien en montrer, les provisions non imputées, les factures d'acompte impayées et les crédits des fiches de chaque dossier, que lisent, pour tenir son montant à régler, la fin du lien, celle que décide le client comprise, la reliaison, la levée de la suspension et la réactivation de la société du cabinet, et le contrôle de chaque nuit de ce montant, chacun depuis le contexte de la société du cabinet, filtré par elle, établissement par établissement, sur ses index (voir « Tables de la base, suite », « Lectures de la fin du lien ») (décision de Claude, option recommandée). »

**Avant**

>     - dans l'onglet « Mission » d'un dossier, pour le propriétaire, le signataire et le chef de mission, les factures d'honoraires de ce client dans l'établissement de facturation du dossier (numéro, date, montant, restant dû, retard), lues par une requête filtrée par cet établissement et par la fiche client du dossier, sur l'index (etablissement_id, client_id, date) et dans `totaux_a_encaisser`, sans ouvrir à ce titre les autres documents ni la caisse de cet établissement (décision de Claude).

**Après**

>     - dans l'onglet « Mission » d'un dossier, pour le propriétaire, le signataire et le chef de mission, les factures d'honoraires de ce client, de toutes les fiches du dossier, dans chaque établissement de facturation qu'il a eu (numéro, date, montant, restant dû, retard), lues par une requête filtrée, pour chaque fiche, par son établissement et par la fiche, que la référence de la fiche vers le dossier désigne, sur l'index (etablissement_id, client_id, date) et dans `totaux_a_encaisser`, sans ouvrir à ce titre les autres documents ni la caisse de ces établissements (décision de Claude) ; de même, dans l'espace du cabinet, pour son propriétaire, l'« À faire » « [Client] : [montant] de provision ou de crédit reste à régler depuis la fin du lien. », qui lit le seul montant que le dossier en garde, et la liste de « Quitter PILIQI », qui lit dans chaque établissement du cabinet, l'un après l'autre, les provisions non imputées, les crédits et les factures encore dues de ses clients, sur leurs index (voir « Tables de la base, suite »), sans ouvrir les autres documents ni la caisse ; de même, sans rien en montrer, les provisions non imputées, les factures d'acompte impayées et les crédits des fiches de chaque dossier, que lisent, pour tenir son montant à régler, la fin du lien, celle que décide le client comprise, la reliaison, la levée de la suspension et la réactivation de la société du cabinet, et le contrôle de chaque nuit de ce montant, chacun depuis le contexte de la société du cabinet, filtré par elle, établissement par établissement, sur ses index (voir « Tables de la base, suite », « Lectures de la fin du lien ») (décision de Claude, option recommandée).

**Raison** : K6, option a : l'onglet « Mission » lit les factures de toutes les fiches du dossier, chacune dans son établissement (D5 passé « à changer », même règle que equipe-du-cabinet.md, points eq44 et eq64) ; lectures de l'« À faire » de la provision ou du crédit et de la liste de « Quitter PILIQI » (critique du plan, défaut B10 ; QW30-7, option a), marquées sur la seule partie nouvelle ; la marque existante reste. Tour 3 (T3-4) : les lectures qui tiennent le montant à régler d'un dossier (fin du lien, celle que décide le client comprise, reliaison, levée de la suspension, réactivation) et son contrôle de chaque nuit lisent les documents de tous les établissements du cabinet hors de l'`EtablissementScope` ; elles sont nommées ici, comme `isolation-espace-de-la-societe.md` l. 54 nomme celles des tâches de la comptabilité : depuis le contexte de la société du cabinet, filtrées par elle, établissement par établissement, sur les index de `tables-de-la-base-suite.md`, sans rien en montrer ; la l. 77 ne nomme que l'écriture du dossier.

#### Ligne 44 [correction du tour 7, hors plan]

**Ce qui change**

- après « …liens actifs (dénomination, SIREN, date du » : − « lien), » ; + « lien et instant de la naissance du lien, voir « Tables de la base, suite », « Instants du départ d'un cabinet »), »
- après « …mettre fin (décision de Claude, option » : − « recommandée). » ; + « recommandée ; instant de la naissance : décision de Claude). »

**Avant**

>     - même quand son cabinet n'est plus vérifié ou n'est plus actif, la liste de ses liens actifs (dénomination, SIREN, date du lien), pour y mettre fin (décision de Claude, option recommandée).

**Après**

>     - même quand son cabinet n'est plus vérifié ou n'est plus actif, la liste de ses liens actifs (dénomination, SIREN, date du lien et instant de la naissance du lien, voir « Tables de la base, suite », « Instants du départ d'un cabinet »), pour y mettre fin (décision de Claude, option recommandée ; instant de la naissance : décision de Claude).

**Raison** : Tour 7 : (T7-1) entrée ajoutée par la correction du tour 7 : la liste des liens actifs que lit le propriétaire d'un cabinet, même quand son cabinet n'est plus vérifié ou n'est plus actif, est remplacée sur place ; depuis T6-1, la liste des clients liés du cabinet tient pour fini un lien né avant le dernier passage « Résiliée » de sa société (`cabinets-suite.md`, « Verrous du départ ») : elle lit donc, sur la ligne de chaque lien, qui appartient à la société cliente (`isolation-et-lectures.md` l. 46), l'instant de sa naissance, que la liste des champs ne nommait pas ; par la raison même de T6-4 (`isolation-et-lectures.md` l. 57 : lecture limitée aux champs nécessaires), il y est nommé ; l'instant du passage est sur la ligne de la société du cabinet, lue dans son propre contexte ; la marque d'avant reste, et la partie nouvelle porte la sienne ; décision technique : aucune question.

#### Ligne 49 [ic49]

**Ce qui change**

- après « …est inscrit (nul sinon), sens, état, » : − « dates » ; + « dates, adresse e-mail de l'invitation, établissement de facturation choisi (clé composée (societe_id, etablissement_id) vers un établissement du cabinet), établissements et activités choisis au répertoire Sirene, sans téléphone ni dossier »

**Avant**

>   - Les invitations et demandes de lien sont une table du cabinet (`BelongsToSociete` sur le cabinet) : SIREN invité, `client_societe_id` quand ce SIREN est inscrit (nul sinon), sens, état, dates ; la société lit et répond aux siennes par une requête filtrée explicitement par `client_societe_id` égal à la société active, limitée aux colonnes de « Pour le propriétaire d'une société » ; au plus une demande ouverte par (cabinet, SIREN), par un index unique partiel (décision de Claude, option recommandée).

**Après**

>   - Les invitations et demandes de lien sont une table du cabinet (`BelongsToSociete` sur le cabinet) : SIREN invité, `client_societe_id` quand ce SIREN est inscrit (nul sinon), sens, état, dates, adresse e-mail de l'invitation, établissement de facturation choisi (clé composée (societe_id, etablissement_id) vers un établissement du cabinet), établissements et activités choisis au répertoire Sirene, sans téléphone ni dossier ; la société lit et répond aux siennes par une requête filtrée explicitement par `client_societe_id` égal à la société active, limitée aux colonnes de « Pour le propriétaire d'une société » ; au plus une demande ouverte par (cabinet, SIREN), par un index unique partiel (décision de Claude, option recommandée).

**Raison** : K3, K4, PO2 a, PO7 a (A33) : colonnes de l'invitation sans dossier ni téléphone ; la lecture de la société reste limitée aux colonnes nommées et l'index unique partiel (cabinet, SIREN) reste ; la marque de la ligne, décision de Claude, option recommandée, couvre l'ajout.

#### Ligne 54 [ic54] — questions : QW30-9

**Ce qui change**

- après « …jamais le foyer fiscal d'un dirigeant, » : − « dossier du cabinet sans lien avec la société » ; + « donnée du cabinet rattachée au dossier »
- après « …(voir « Autres missions du cabinet » : − « ») » ; + « », QW30-9) »

**Avant**

>     - les données de paie, pour les seuls comptes que désigne « Comptes et équipe » ; jamais le foyer fiscal d'un dirigeant, dossier du cabinet sans lien avec la société (voir « Autres missions du cabinet ») (décision de Claude, option recommandée) ;

**Après**

>     - les données de paie, pour les seuls comptes que désigne « Comptes et équipe » ; jamais le foyer fiscal d'un dirigeant, donnée du cabinet rattachée au dossier (voir « Autres missions du cabinet », QW30-9) (décision de Claude, option recommandée) ;

**Raison** : QW30-9, option a : le foyer fiscal d'un dirigeant se rattache au dossier d'un client lié et reste une donnée du cabinet, que la société ne lit jamais (A34, N6, C16 a) ; la marque existante reste ; le renvoi à la question reste tant qu'elle est ouverte.

#### Ligne 77 [ic77]

**Ce qui change**

- après « …d'un lien décidée du côté du » : − « client, » ; + « client ou née d'une cause qui touche sa société (résiliation, résolution du contrat pour impayé, fin de l'abonnement par l'éditeur, clôture de l'inscription, révocation), »
- après « …du cabinet qu'il relie (identifiant seulement), » : − « marqué « » ; + « verrouillé après le lien, passé « au »
- après « …seulement), marqué « lien terminé » » : + « et son montant à régler tenu »
- après « …terminé » depuis le contexte du » : − « cabinet » ; + « cabinet, sans rien en rendre à la société (causes qui touchent sa société : décision de Claude, option recommandée) ; de même, à la correction du SIREN d'une société par la procédure de l'éditeur, le dossier du cabinet dont le lien avec elle n'a pas pris fin (identifiant et SIREN seulement), trouvé par le lien actif de la société, puis mis au nouveau SIREN, avec les fiches client de ce dossier, depuis le contexte de ce cabinet, filtré par lui (voir « Tables de la base, suite ») (décision de Claude, option recommandée) »

**Avant**

>     - à la fin d'un lien décidée du côté du client, le dossier du cabinet qu'il relie (identifiant seulement), marqué « lien terminé » depuis le contexte du cabinet ;

**Après**

>     - à la fin d'un lien décidée du côté du client ou née d'une cause qui touche sa société (résiliation, résolution du contrat pour impayé, fin de l'abonnement par l'éditeur, clôture de l'inscription, révocation), le dossier du cabinet qu'il relie (identifiant seulement), verrouillé après le lien, passé « au lien terminé » et son montant à régler tenu depuis le contexte du cabinet, sans rien en rendre à la société (causes qui touchent sa société : décision de Claude, option recommandée) ; de même, à la correction du SIREN d'une société par la procédure de l'éditeur, le dossier du cabinet dont le lien avec elle n'a pas pris fin (identifiant et SIREN seulement), trouvé par le lien actif de la société, puis mis au nouveau SIREN, avec les fiches client de ce dossier, depuis le contexte de ce cabinet, filtré par lui (voir « Tables de la base, suite ») (décision de Claude, option recommandée) ;

**Raison** : K1, option a, et critique du plan B7 : la résiliation, la résolution du contrat, la fin de l'abonnement par l'éditeur, la clôture et la révocation de la société cliente finissent aussi le lien (A36) ; « passé « au lien terminé » » nomme l'état du dossier (equipe-du-cabinet.md, l. 61, N4) ; la partie nouvelle porte sa marque. La même ligne inscrit la lecture hors portée de la recopie du SIREN corrigé dans les dossiers liés (tables-de-la-base-suite.md, point de la critique du plan sur le SIREN corrigé), seule lecture nouvelle de cette règle, sans ligne de plus : la liste ne permet que les lectures qu'elle nomme. Tour 1 : (T1-19) le dossier se trouve par le lien actif de la société, sur un index mené par la société, l'index (client_societe_id) disparaissant ; (T1-8) le SIREN corrigé se recopie aussi dans les fiches client du dossier, données du cabinet écrites depuis son contexte. Tour 2 (T2-2) : la fin décidée du côté du client verrouille le dossier après le lien et tient son montant à régler depuis le contexte du cabinet, dans l'ordre de `tables-de-la-base-suite.md` (« Verrous d'un dossier »), sans rien en rendre à la société.

#### Ligne 78 [ic78] — questions : QW30-6

**Ce qui change**

- après « …liste des dépôts, pièces jointes du » : − « cabinet), » ; + « cabinet et celles que les comptes de la société y ont mises), »
- après « …à part (décision de Claude, option » : − « recommandée) » ; + « recommandée, QW30-6 pour les pièces jointes de la société) »

**Avant**

>     - à la fin d'un lien, la copie figée des échanges du dossier (fils et messages, demandes et questions du dossier avec leurs réponses, liste des dépôts, pièces jointes du cabinet), lue dans le cabinet, filtrée par le dossier et le lien, et écrite dans la société cliente comme un livrable remis, depuis son contexte, par une tâche de PILIQI, jamais par un geste du cabinet, les échanges « Paie » dans une copie à part (décision de Claude, option recommandée) ;

**Après**

>     - à la fin d'un lien, la copie figée des échanges du dossier (fils et messages, demandes et questions du dossier avec leurs réponses, liste des dépôts, pièces jointes du cabinet et celles que les comptes de la société y ont mises), lue dans le cabinet, filtrée par le dossier et le lien, et écrite dans la société cliente comme un livrable remis, depuis son contexte, par une tâche de PILIQI, jamais par un geste du cabinet, les échanges « Paie » dans une copie à part (décision de Claude, option recommandée, QW30-6 pour les pièces jointes de la société) ;

**Raison** : QW30-6, option a (suite de QW30-2) : la copie de fin de lien porte aussi les pièces que les comptes de la société avaient jointes ; elle ne compte pas dans la place (place-des-documents.md, point pd14 du groupe G2).

#### Ligne 81 [ic81] — questions : E4

**Ce qui change**

- après « …à la révocation d'un cabinet par » : − « l'éditeur ou » ; + « l'éditeur, »
- après « …au constat de sa radiation de » : − « l'Ordre, » ; + « l'Ordre ou au jour où son départ (« Quitter PILIQI ») prend effet, »
- après « …ses liens actifs et, à sa » : − « révocation, » ; + « révocation ou à son départ, »
- après « …lien en cours (identifiant, client, état, » : − « origine), » ; + « origine et, au départ, l'instant de la naissance de chaque lien ; voir « Tables de la base, suite », « Instants du départ d'un cabinet »), »
- après « …client, état, origine), pour y mettre » : − « fin. » ; + « fin, et le propriétaire de chaque client, pour le prévenir, de même dès la confirmation du départ et à son annulation, depuis le contexte de sa société ; entre la confirmation et l'effet du départ, sa date, pour la page de l'invitation, la page de rattachement, la fenêtre où une société ajoute « Votre comptable » et la fiche du cabinet choisi dans la page où une société désigne elle-même un cabinet vérifié, et le propriétaire de chaque client lié pendant ce temps, pour le prévenir à la naissance du lien ; après la réactivation du cabinet, à la naissance d'un lien nouveau avec un client dont le lien du départ n'est pas encore fini, l'instant du dernier passage « Résiliée » du cabinet et celui de la naissance du lien du départ, pour mettre d'abord fin à ce lien du départ (voir `cabinets-suite.md`, « Verrous du départ ») (départ et client prévenu : décision de Claude, option recommandée ; instants à la naissance d'un lien nouveau : décision de Claude). »

**Avant**

>     - à la révocation d'un cabinet par l'éditeur ou au constat de sa radiation de l'Ordre, ses liens actifs et, à sa révocation, ses demandes de lien en cours (identifiant, client, état, origine), pour y mettre fin.

**Après**

>     - à la révocation d'un cabinet par l'éditeur, au constat de sa radiation de l'Ordre ou au jour où son départ (« Quitter PILIQI ») prend effet, ses liens actifs et, à sa révocation ou à son départ, ses demandes de lien en cours (identifiant, client, état, origine et, au départ, l'instant de la naissance de chaque lien ; voir « Tables de la base, suite », « Instants du départ d'un cabinet »), pour y mettre fin, et le propriétaire de chaque client, pour le prévenir, de même dès la confirmation du départ et à son annulation, depuis le contexte de sa société ; entre la confirmation et l'effet du départ, sa date, pour la page de l'invitation, la page de rattachement, la fenêtre où une société ajoute « Votre comptable » et la fiche du cabinet choisi dans la page où une société désigne elle-même un cabinet vérifié, et le propriétaire de chaque client lié pendant ce temps, pour le prévenir à la naissance du lien ; après la réactivation du cabinet, à la naissance d'un lien nouveau avec un client dont le lien du départ n'est pas encore fini, l'instant du dernier passage « Résiliée » du cabinet et celui de la naissance du lien du départ, pour mettre d'abord fin à ce lien du départ (voir `cabinets-suite.md`, « Verrous du départ ») (départ et client prévenu : décision de Claude, option recommandée ; instants à la naissance d'un lien nouveau : décision de Claude).

**Raison** : K5 et E4, option a appliquée en attendant la réponse : au jour où le départ prend effet, tous les liens finissent, les invitations et demandes ouvertes passent « Close » (cabinets-suite.md, « Départ d'un cabinet ») et chaque client est prévenu ; la ligne n'avait pas de marque : seule la partie nouvelle porte la sienne. Tour 1 (T1-25) : chaque client est prévenu dès la confirmation du départ et à son annulation, pas seulement au jour d'effet (`cabinets-suite.md`, « Départ d'un cabinet » ; décret n° 2012-432, art. 156). Tour 2 (T2-3) : la date d'un départ confirmé se lit pour les pages où un lien se décide et pour prévenir le client lié après la confirmation (`cabinets-suite.md`, « Départ d'un cabinet »). Tour 3 (T3-6) : la date d'un départ confirmé se lit aussi pour la fiche du cabinet choisi dans la page où une société désigne elle-même un cabinet vérifié (`cabinets.md` l. 55), qui sans elle n'apprenait le départ qu'après l'acceptation du cabinet (`cabinets-suite.md`, « Départ d'un cabinet »). Tour 6 : (T6-4) la ligne d'un lien appartient à la société cliente (`isolation-et-lectures.md` l. 46), et la tâche du départ lit, en plus de l'identifiant, du client, de l'état et de l'origine, l'instant de la naissance de chaque lien, pour ne finir que ceux qui sont nés avant le passage « Résiliée » (`tables-de-la-base-suite.md`, « Instants du départ d'un cabinet ») ; `isolation-et-lectures.md` l. 57 veut chaque lecture hors portée limitée aux champs nécessaires : l'instant est nommé parmi eux ; écart de la lettre : la relecture proposait « ses liens actifs, avec, au départ, l'instant de leur naissance (…), et, à sa révocation ou à son départ, ses demandes de lien en cours (identifiant, client, état, origine) » ; ainsi placé, l'ajout aurait détaché des liens la liste « (identifiant, client, état, origine) », qui ne se serait plus lue que pour les demandes, et la ligne aurait perdu la limite des champs des liens ; l'instant est donc ajouté dans cette liste, pour les seuls liens et au seul départ ; la relecture du lien par un geste du cabinet le nomme à `isolation-et-lectures.md` l. 51 (T6-1) ; décision technique : aucune question. Tour 7 : (T7-2) la naissance d'un lien nouveau entre un cabinet réactivé et un client dont le lien du départ n'est pas encore fini met d'abord fin à ce lien (`cabinets-suite.md`, « Verrous du départ ») ; pour le reconnaître, elle compare l'instant de sa naissance, sur la ligne du lien, qui appartient à la société cliente (`isolation-et-lectures.md` l. 46), à l'instant du dernier passage « Résiliée » du cabinet, sur la ligne de la société du cabinet : l'une des deux est hors de la portée de qui fait le geste, le client qui accepte ou le cabinet qui accepte une demande ; par la raison de T6-4 et de T7-1 (`isolation-et-lectures.md` l. 57 : lecture limitée aux champs nécessaires), les deux instants sont nommés, avec le seul usage de cette lecture ; ce n'est pas une règle nouvelle, c'est la lecture que fait la correction de T7-2, nommée là où la liste des lectures du départ l'exige ; décision technique : aucune question.

### `.claude/rules/isolation-et-lectures.md`

#### Ligne 36 [il36]

**Ce qui change**

- après « …dispositif anti-blanchiment, ses dossiers, liés ou » : − « non, » ; + « au lien terminé, »

**Avant**

>   - du côté d'un cabinet : sa vérification à l'Ordre, ses invitations, la qualité de ses membres, son responsable du dispositif anti-blanchiment, ses dossiers, liés ou non, leurs équipes et leurs rôles, la vigilance anti-blanchiment et les signatures de chaque dossier, et toute sa production (exercices, écritures, révision, livrables, honoraires, temps passé, questions, demandes de documents, messages), la base refusant chacune de ces lignes dans une société qui n'est pas un cabinet ;

**Après**

>   - du côté d'un cabinet : sa vérification à l'Ordre, ses invitations, la qualité de ses membres, son responsable du dispositif anti-blanchiment, ses dossiers, liés ou au lien terminé, leurs équipes et leurs rôles, la vigilance anti-blanchiment et les signatures de chaque dossier, et toute sa production (exercices, écritures, révision, livrables, honoraires, temps passé, questions, demandes de documents, messages), la base refusant chacune de ces lignes dans une société qui n'est pas un cabinet ;

**Raison** : Décision de l'éditeur, option A : plus de dossier « non lié » (A37).

#### Ligne 51 [correction du tour 6, hors plan]

**Ce qui change**

- après « …que le rôle du compte l'autorise » : − « encore » ; + « encore, et, pour un compte du cabinet, que l'instant de la naissance du lien ne précède pas le dernier passage « Résiliée » de la société du cabinet, s'il y en a eu un (voir « Tables de la base, suite », « Instants du départ d'un cabinet ») »
- après « …groupe `concurrence` (décision de Claude, option » : − « recommandée). » ; + « recommandée ; instant de la naissance : décision de Claude). »

**Avant**

>   - Tout geste d'un compte du cabinet ou de l'expert-comptable déclaré qui lit ou écrit chez le client relit, dans sa transaction, la ligne du lien, verrouillée en partage, et vérifie qu'il est actif, que la case ou le partage est encore accordé, que le lien ouvre encore l'établissement visé et que le rôle du compte l'autorise encore ; la fin du lien, le retrait d'une case, d'un partage ou d'un établissement et le changement d'un rôle verrouillent la ligne du lien en écriture ; chaque paire a son test du groupe `concurrence` (décision de Claude, option recommandée).

**Après**

>   - Tout geste d'un compte du cabinet ou de l'expert-comptable déclaré qui lit ou écrit chez le client relit, dans sa transaction, la ligne du lien, verrouillée en partage, et vérifie qu'il est actif, que la case ou le partage est encore accordé, que le lien ouvre encore l'établissement visé et que le rôle du compte l'autorise encore, et, pour un compte du cabinet, que l'instant de la naissance du lien ne précède pas le dernier passage « Résiliée » de la société du cabinet, s'il y en a eu un (voir « Tables de la base, suite », « Instants du départ d'un cabinet ») ; la fin du lien, le retrait d'une case, d'un partage ou d'un établissement et le changement d'un rôle verrouillent la ligne du lien en écriture ; chaque paire a son test du groupe `concurrence` (décision de Claude, option recommandée ; instant de la naissance : décision de Claude).

**Raison** : Tour 6 : (T6-1, T6-4) entrée ajoutée par la correction du tour 6 : la ligne de la relecture du lien par tout geste du cabinet chez son client, que la couverture laissait (relevé D7), est remplacée sur place ; après une réactivation, un lien du départ que la tâche n'a pas encore fini restait actif, et le cabinet réactivé pouvait lire chez ce client, y écrire et lui facturer après le jour où ce lien devait finir, contre K5, « un cabinet réactivé ne retrouve aucun lien » (`cabinets-suite.md`, « Départ d'un cabinet ») et E1, version stricte ; pour un compte du cabinet, la relecture vérifie aussi que l'instant de la naissance du lien ne précède pas le dernier passage « Résiliée » de la société du cabinet (`tables-de-la-base-suite.md`, « Instants du départ d'un cabinet ») ; « ne précède pas » et « s'il y en a eu un » plutôt que « suit » : l'instant du passage est nul pour un cabinet qui n'est jamais parti, et une comparaison avec nul fermerait en SQL tous ses liens ; c'est aussi le complément exact du critère de la tâche du départ ; l'expert-comptable déclaré, qui n'a pas de société de cabinet, ne change pas ; la lecture de cet instant, sur la ligne du lien, qui appartient à la société cliente (l. 46), est ainsi nommée, comme le veut la l. 57 ; « relit, dans sa transaction, la ligne du lien », que cite `tables-de-la-base-suite.md`, reste ; la marque d'avant reste, et la partie nouvelle porte la sienne, décision technique sans question. Tour 7 : (T7-1) placée juste après « vérifie qu'il est actif », la clause « pour un compte du cabinet » pouvait se lire comme portant aussi sur la case ou le partage, l'établissement visé et le rôle, que l'expert-comptable déclaré n'aurait plus eu à vérifier, alors qu'ils valent pour lui comme pour le cabinet (`cabinets.md` l. 61) ; elle vient donc après les trois vérifications communes, qui gardent leurs mots ; « l'instant de sa naissance », juste après « un compte du cabinet », pouvait se lire comme la naissance du compte : la ligne dit « l'instant de la naissance du lien » ; la règle et la marque ne changent pas ; décision technique : aucune question.

#### Ligne 72 [il72]

**Ce qui change**

- après « …activités que le cabinet a choisis) » : − « et, de son dossier, le seul e-mail et le seul téléphone saisis par le cabinet, copiés » ; + « et la seule adresse e-mail de l'invitation, copiée »

**Avant**

>     - l'invitation d'un cabinet que désigne son lien (le cabinet qui invite, le SIREN, les établissements et les activités que le cabinet a choisis) et, de son dossier, le seul e-mail et le seul téléphone saisis par le cabinet, copiés à l'activation dans la société qui naît ; à l'activation, le seul fait que l'adresse de l'invitation est déjà l'adresse de connexion d'un propriétaire, qui la fait refuser sans rien dire d'autre ;

**Après**

>     - l'invitation d'un cabinet que désigne son lien (le cabinet qui invite, le SIREN, les établissements et les activités que le cabinet a choisis) et la seule adresse e-mail de l'invitation, copiée à l'activation dans la société qui naît ; à l'activation, le seul fait que l'adresse de l'invitation est déjà l'adresse de connexion d'un propriétaire, qui la fait refuser sans rien dire d'autre ;

**Raison** : Décision de l'éditeur (aucun dossier avant le lien) et K3, PO7 a : l'invitation n'a plus de téléphone, seule son adresse e-mail se copie à l'activation (A38 ; même règle que cabinets.md, point cb51).

#### Ligne 83 [il83]

**Ce qui change**

- après « …le cabinet qui invite ce SIREN » : − « (jamais quand il crée un dossier, qui ne lit aucune société inscrite) » ; + « (seulement à l'envoi par « Inviter un client », dont la fenêtre ne lit que le répertoire Sirene) »

**Avant**

>     - l'existence d'une autre inscription (sans jamais son identité), y compris pour le cabinet qui invite ce SIREN (jamais quand il crée un dossier, qui ne lit aucune société inscrite) et pour la personne qui reçoit le lien de sa demande de rattachement, la demande allant alors au propriétaire de la société inscrite, sans que le cabinet en apprenne rien d'autre tant que le lien n'est pas actif ;

**Après**

>     - l'existence d'une autre inscription (sans jamais son identité), y compris pour le cabinet qui invite ce SIREN (seulement à l'envoi par « Inviter un client », dont la fenêtre ne lit que le répertoire Sirene) et pour la personne qui reçoit le lien de sa demande de rattachement, la demande allant alors au propriétaire de la société inscrite, sans que le cabinet en apprenne rien d'autre tant que le lien n'est pas actif ;

**Raison** : Décision de l'éditeur (aucun dossier avant le lien) : aucun dossier ne se crée à la main ; seul l'envoi de l'invitation apprend que le SIREN est inscrit (A39, C17, K3) ; le reste de l'exception, ses limites et ses mots restent.

### `.claude/rules/lois-a-relire-suite.md`

#### Ligne ajoutée à la fin du fichier [ls-fin-0]

**Après**

> ### Cabinet : seulement ses clients liés, fin du lien et départ (lots L47, L48, L69, L70, L80 et L83)

**Raison** : Titre de la section des entrées nouvelles, en fin de lois-a-relire-suite.md (lois-a-relire.md ne prend plus rien) ; lots du plan de construction (cahier/5) : L47 équipe, L48 dossiers, invitations et liens, L69 honoraires et provision, L70 fin de liaison, L80 données personnelles et conservation, L83 abonnements et départ (critique du plan, défaut B4). Tour 1 (T1-6) : une ligne vide avant ce titre se proposerait comme une ligne « fin » vide, que l'outil de contrôle refuse (« apres » vide) : le titre suit la ligne de liste W30-8 ; en Markdown (CommonMark), un titre ATX interrompt la liste et se lit comme un titre.

#### Ligne ajoutée à la fin du fichier [ls-fin-9]

**Après**

> - **W30-9** · Code monétaire et financier, L. 561-5, L. 561-8, L. 561-12 et L. 561-18 (ce dernier pas encore relu), et décret n° 2012-432, art. 151, 156 et 157 : identification avant la relation, lettre de mission écrite, refus ou fin de la relation faute d'identification ou par conflit, cinq ans de conservation à compter de la cessation de la relation, la date du refus servant de départ pour un refus de la mission, ce que le cabinet ne peut révéler au client d'une déclaration de soupçon (motif d'un refus de la mission jamais montré à la société). Lots L47, L48, L69 et L70. Règles : `equipe-du-cabinet.md`, « se garde cinq ans après la fin » ; `cabinets-suite.md`, « Causes de la fin d'un lien » et « Seulement ses clients liés » ; `demandes-repetees.md`, « la note du refus de la mission ».

**Raison** : DROIT-b et DROIT-c (CMF, L. 561-5, L. 561-8, L. 561-12 ; décret n° 2012-432, art. 156 et 157, lus dans l'archive LEGI de la DILA) ; critique-du-releve § 2.4 ; critique du plan, défaut B4 : à relire sur sa source officielle avant les lots qui codent la vigilance et le refus de la mission. Tour 1 : (T1-27) le décret n° 2012-432, art. 151 (contrat écrit : la lettre de mission), s'ajoute, cité par QW30-10 avec le CMF, L. 561-5 ; (T1-22) le CMF, L. 561-18 (interdiction de révéler une déclaration de soupçon), qui fonde le motif du refus de la mission jamais montré à la société, s'ajoute, pas encore relu sur sa source officielle (la relecture n'a pu l'ouvrir).

#### Ligne ajoutée à la fin du fichier [ls-fin-10]

**Après**

> - **W30-10** · Code civil, art. 1302 à 1302-3 et 1352 à 1352-9 (restitution de ce qui a été reçu sans être dû, intérêts d'une somme rendue), et décret n° 2012-432, art. 156, 158, 163, dernier alinéa, et 168 : mission interrompue, honoraires libres, transmission du dossier, rétention des travaux faute de paiement, provision non imputée à la fin du lien dont seule la part non due se rend, et fondement de cette restitution (contrat ou paiement de l'indu). Lots L69 et L70. Règles : `production-comptable-du-cabinet.md`, « Fin du lien et honoraires » ; `comptabilite.md`, « avant la remise du FEC et des comptes annuels ».

**Raison** : DROIT-a (C. civ., art. 1302, 1302-3, 1352-6 ; décret n° 2012-432, art. 156, 158 et 168) ; critique du plan, défauts A2 et B4 : le fondement de la restitution de la part non due de la provision reste à relire avant les lots L69 et L70. Tour 1 (T1-31) : le FEC et les comptes d'un exercice clos, pas encore remis à la fin du lien, se remettent hors de PILIQI (`comptabilite.md` l. 17) : décret n° 2012-432, art. 156 (mission interrompue sans préjudice pour le client) et art. 163, dernier alinéa (transmission du dossier), qui quitte W30-12 (T1-26).

#### Ligne ajoutée à la fin du fichier [ls-fin-11]

**Après**

> - **W30-11** · Code de commerce, L. 123-22 (dix ans des documents comptables et des pièces justificatives : la durée du dossier au lien terminé), livre des procédures fiscales, L. 102 B (six ans dans la version lue, en vigueur au 24/12/2026 ; la version en vigueur au 01/01/2027, non lue, se relit : la durée du dossier se revoit si elle dépasse dix ans), et RGPD, art. 5, § 1, e, et 17, § 3, b et e : dix ans des écritures et pièces d'un dossier au lien terminé, cinq ans de la vigilance, effacements à leur terme. Lots L70 et L80. Règles : `equipe-du-cabinet.md`, « Dossiers, équipes, rôles et leur historique » ; `conservation-et-effacements.md`.

**Raison** : DROIT-b (C. com., L. 123-22 ; LPF, L. 102 B, version du 01/01/2027 non lue ; RGPD, art. 5 et 17) ; critique du plan, défauts B4 et B12 : la version à venir de L. 102 B se relit avant les lots L70 et L80.

#### Ligne ajoutée à la fin du fichier [ls-fin-12]

**Après**

> - **W30-12** · RGPD, art. 5, § 1, c, 14, § 1 et 2, et § 3, b, 17, § 1, a, et 28, § 3, g : données des seuls clients liés, adresse de l'invitation et information à la première communication (toutes les informations de l'article 14, au nom du cabinet, responsable), départ d'un cabinet (rendre ou effacer). Lots L48, L80 et L83. Règles : `donnees-personnelles.md`, « Départ » et « Clients d'un cabinet » ; `cabinets-suite.md`, « Départ d'un cabinet ».

**Raison** : DROIT-d et DROIT-e (RGPD, art. 5, 14, 17 et 28) ; critique du plan, défauts B4 et B13. Tour 1 : (T1-24) l'information de l'invitation suit tout l'art. 14, § 1 et 2 ; (T1-26) l'art. 163, dernier alinéa, ne fonde pas l'attente des copies avant « Effacer maintenant » : il quitte cette entrée, la règle ne citant plus que le RGPD, art. 28, § 3, g ; il passe à W30-10 pour la transmission des travaux non remis.

### `.claude/rules/methodes-du-cabinet.md`

#### Ligne 21 [me21]

**Ce qui change**

- après « …que dans la comptabilité d'un dossier » : − « (client non lié, ou exercice » ; + « (exercice »

**Avant**

>   - Les modèles d'écritures et les règles d'affectation ne valent que dans la comptabilité d'un dossier (client non lié, ou exercice « Tenue par mon cabinet »), jamais dans celle d'une société, en « Tenue dans PILIQI » comme ailleurs ; la révision vaut pour chaque exercice dont le cabinet tient la comptabilité dans PILIQI, celle de son dossier ou celle de la société ; aucune méthode n'existe pour l'expert-comptable déclaré (décision de Claude, option recommandée, d'après la pratique des cabinets et PCG, art. 1121-1).

**Après**

>   - Les modèles d'écritures et les règles d'affectation ne valent que dans la comptabilité d'un dossier (exercice « Tenue par mon cabinet »), jamais dans celle d'une société, en « Tenue dans PILIQI » comme ailleurs ; la révision vaut pour chaque exercice dont le cabinet tient la comptabilité dans PILIQI, celle de son dossier ou celle de la société ; aucune méthode n'existe pour l'expert-comptable déclaré (décision de Claude, option recommandée, d'après la pratique des cabinets et PCG, art. 1121-1).

**Raison** : Plan me21 (A42 ; décision de l'éditeur, option A). Aucune marque nouvelle.

### `.claude/rules/missions-du-cabinet.md`

#### Ligne 18 [mi18]

**Ce qui change**

- après « …sa production, remise en copie ; » : − « pour un dossier non lié, la paie et » ; + « un dossier au lien terminé ne lit plus rien de la paie ni de »
- après « …la paie et la vie sociale » : − « sont des données du cabinet, avec les mêmes gestes, sans remise. » ; + « de la société, le cabinet gardant en lecture ses propres travaux. »

**Avant**

> - Où vivent la paie et la vie sociale (décision de Claude, option recommandée) : les faits de la société (pièces de paie, montants de chaque salarié, totaux du mois, DSN et leurs états, associés, décisions des associés, distributions et leurs 2777) sont des lignes de la société cliente ; le propriétaire, l'expert-comptable déclaré dans l'espace de la société et, par le lien actif, le cabinet lié sous les partages « paie » et « juridique » les déposent et les notent, la société les gardant à la fin du lien ou de la déclaration (voir « Isolation : lectures permises aux cabinets et entre cabinets et sociétés »). Les travaux du cabinet (estimations de l'impôt sur les sociétés, projets d'actes, notes de conseil) sont sa production, remise en copie ; pour un dossier non lié, la paie et la vie sociale sont des données du cabinet, avec les mêmes gestes, sans remise.

**Après**

> - Où vivent la paie et la vie sociale (décision de Claude, option recommandée) : les faits de la société (pièces de paie, montants de chaque salarié, totaux du mois, DSN et leurs états, associés, décisions des associés, distributions et leurs 2777) sont des lignes de la société cliente ; le propriétaire, l'expert-comptable déclaré dans l'espace de la société et, par le lien actif, le cabinet lié sous les partages « paie » et « juridique » les déposent et les notent, la société les gardant à la fin du lien ou de la déclaration (voir « Isolation : lectures permises aux cabinets et entre cabinets et sociétés »). Les travaux du cabinet (estimations de l'impôt sur les sociétés, projets d'actes, notes de conseil) sont sa production, remise en copie ; un dossier au lien terminé ne lit plus rien de la paie ni de la vie sociale de la société, le cabinet gardant en lecture ses propres travaux.

**Raison** : Plan mi18 (décision de l'éditeur, option A ; A28) : plus de dossier non lié ; la phrase dit ce qui reste au dossier au lien terminé, sans le « en » ambigu du plan. La marque de tête « (décision de Claude, option recommandée) » couvre la ligne.

#### Ligne 46 [mi46] — questions : QW30-9

**Ce qui change**

- après « …; ce que tient son dossier » : + « et son rattachement »
- après « …dossier : décision de Claude, option » : − « recommandée) » ; + « recommandée, QW30-9) »
- après « …recommandée) : le dossier du foyer, » : − « que le cabinet tient à part de ses dossiers par SIREN, avec sa propre équipe » ; + « rattaché au dossier d'un client lié dont le dirigeant est celui du foyer, a sa propre équipe, que le rattachement n'élargit pas ; seul le propriétaire du cabinet le rattache à un autre dossier lié ; il suit le lien de son dossier de rattachement et passe en lecture seule à sa fin »
- après « …cabinet », « Dossiers du cabinet » : − « »), » ; + « ») ; il »

**Avant**

> - Foyer fiscal d'un dirigeant (décision de Claude ; ce que tient son dossier : décision de Claude, option recommandée) : le dossier du foyer, que le cabinet tient à part de ses dossiers par SIREN, avec sa propre équipe (voir « Équipe et dossiers du cabinet », « Dossiers du cabinet »), est une donnée du cabinet ; il se lit par les membres de cette équipe selon leurs rôles et par le propriétaire du cabinet, chaque consultation inscrite au journal d'audit du cabinet, et rien de la société ne s'y lit.

**Après**

> - Foyer fiscal d'un dirigeant (décision de Claude ; ce que tient son dossier et son rattachement : décision de Claude, option recommandée, QW30-9) : le dossier du foyer, rattaché au dossier d'un client lié dont le dirigeant est celui du foyer, a sa propre équipe, que le rattachement n'élargit pas ; seul le propriétaire du cabinet le rattache à un autre dossier lié ; il suit le lien de son dossier de rattachement et passe en lecture seule à sa fin (voir « Équipe et dossiers du cabinet », « Dossiers du cabinet ») ; il est une donnée du cabinet ; il se lit par les membres de cette équipe selon leurs rôles et par le propriétaire du cabinet, chaque consultation inscrite au journal d'audit du cabinet, et rien de la société ne s'y lit.

**Raison** : Plan mi46 (Q10, option a ; QW30-9, option a, en attendant la réponse ; A29 ; N6 ; C16, option a ; PO9, option a ; critique du plan, défaut B11) : le foyer n'est plus tenu à part, il se rattache au dossier d'un client lié et en suit le lien. Gardés : « Foyer fiscal d'un dirigeant », la marque existante, « est une donnée du cabinet » (ici « il est une donnée du cabinet ») et la phrase des lectures, « rien de la société ne s'y lit » ; le renvoi « Équipe et dossiers du cabinet », « Dossiers du cabinet » se lit encore (eq59).

### `.claude/rules/nouveau-piliqi.md`

#### Ligne ajoutée à la fin du fichier [np-fin-1]

**Après**

> - Écrans du cabinet seulement avec ses clients liés en attente d'image : la fenêtre « Inviter un client » et la liste des invitations, la fenêtre d'acceptation d'une demande avec l'établissement de facturation, le texte d'information de la page de l'invitation, le refus de la garde « client lié », le dossier au lien terminé (bandeau, gestes refusés), l'« À faire » à deux choix de la fin de la relation, son rappel de chaque année et celui de la provision ou du crédit à régler, la fenêtre de la répartition d'une provision non imputée, le dépôt d'une ancienne lettre papier, le changement du dossier de rattachement d'un foyer fiscal, « Quitter PILIQI » avec sa liste de ce qui reste à régler et son e-mail aux clients, l'avis du départ dans l'« À faire » de chaque client, à la confirmation, à l'annulation, au jour d'effet et à la naissance d'un lien après la confirmation, la date du départ sur la page de l'invitation, la page de rattachement, la fenêtre où une société ajoute « Votre comptable », la fiche du cabinet choisi dans la page où une société désigne elle-même un cabinet et la fenêtre où le cabinet accepte une demande, la note du refus de la mission, les libellés masqués des crédits de « Recettes et dépenses », le dossier qui naît d'un lien, « Depuis un dossier », seul choix de « Nouveau client » dans un établissement du cabinet, et « Effacer maintenant » d'un cabinet parti : aucun ne se code avant son image acceptée par l'éditeur.

**Raison** : Plan np-fin-1 (C21 ; N2 ; N10 ; protocole de rigueur, n° 8 : un écran ne se code qu'une fois son image acceptée). Règle d'organisation, sans marque, sur le modèle de la ligne des écrans de la commission (lot 1). Fichier non nommé dans la tâche, rangé dans G2 par le plan. À la fusion : la liste nomme aussi les écrans que demandent `cabinets-suite.md` (avis du départ au client, refus de la mission, « Depuis un dossier ») et les lignes de G2 (dossier qui naît d'un lien, « Effacer maintenant » d'un cabinet parti, `donnees-personnelles.md` l. 49), qu'elle ne nommait pas. Tour 1 (T1-25, T1-28, T1-30) : l'avis du départ aux clients dès la confirmation et à l'annulation, le rappel de chaque année de la relation qui continue hors de PILIQI et les libellés masqués des crédits attendent aussi leur image. Tour 2 (T2-3) : l'avis au client lié après la confirmation du départ et la date du départ sur les pages où un lien se décide attendent aussi leur image. Tour 3 (T3-6) : la date du départ sur la fiche du cabinet choisi, dans la page où une société désigne elle-même un cabinet, attend aussi son image.

### `.claude/rules/paiements-et-avoirs.md`

#### Ligne 48 [pa48] — questions : E1

**Ce qui change**

- après « …devis, la provision sur honoraires se » : − « reçoit » ; + « reçoit, pour un dossier lié seulement, »
- après « …la version en vigueur, signée, de » : − « la » ; + « sa »
- après « …signée, de la lettre de mission » : − « du dossier »
- après « …de vente », « Acomptes ») » : + « ; à la fin du lien, la provision non imputée se répartit (voir « Production comptable du cabinet », « Fin du lien et honoraires ») »

**Avant**

>     - Un acompte ne se reçoit que sur un devis émis ou accepté, ni refusé, ni expiré, ni rétracté, ni remplacé, ni transformé : « Ce devis ne peut plus recevoir d'acompte : il est [état]. » ; le devis fait pour un paiement reçu avant tout document s'émet (« Émettre ») dans le même geste que l'enregistrement de l'acompte, avec toutes les mentions d'un devis, et son acceptation se note ensuite comme toute réponse notée (décision de Claude, option recommandée). Dans un établissement d'un cabinet d'expertise comptable, qui n'a pas de devis, la provision sur honoraires se reçoit sur la version en vigueur, signée, de la lettre de mission du dossier ; une version remplacée la refuse : « Cette lettre de mission est remplacée : la provision se reçoit sur sa version en vigueur. » (voir « Documents de vente », « Acomptes ») (décision de Claude, option recommandée).

**Après**

>     - Un acompte ne se reçoit que sur un devis émis ou accepté, ni refusé, ni expiré, ni rétracté, ni remplacé, ni transformé : « Ce devis ne peut plus recevoir d'acompte : il est [état]. » ; le devis fait pour un paiement reçu avant tout document s'émet (« Émettre ») dans le même geste que l'enregistrement de l'acompte, avec toutes les mentions d'un devis, et son acceptation se note ensuite comme toute réponse notée (décision de Claude, option recommandée). Dans un établissement d'un cabinet d'expertise comptable, qui n'a pas de devis, la provision sur honoraires se reçoit, pour un dossier lié seulement, sur la version en vigueur, signée, de sa lettre de mission ; une version remplacée la refuse : « Cette lettre de mission est remplacée : la provision se reçoit sur sa version en vigueur. » (voir « Documents de vente », « Acomptes ») ; à la fin du lien, la provision non imputée se répartit (voir « Production comptable du cabinet », « Fin du lien et honoraires ») (décision de Claude, option recommandée).

**Raison** : Plan pa48 (B11 ; N3 ; E1, version stricte ; décision de l'éditeur : honoraires aux seuls clients liés). La marque existante couvre l'ajout.

### `.claude/rules/place-des-documents.md`

#### Ligne 14 [pd14] — questions : QW30-6

**Ce qui change**

- après « …exports, export complet du départ) ; » : + « la copie figée des échanges remise à la fin d'un lien, pièces jointes copiées comprises, celles de la société restant comptées par leur ligne d'envoi (QW30-6) ; »

**Avant**

>   - Ne comptent jamais dans la place de la société, même déposés par son cabinet lié ou son expert-comptable déclaré, et ne s'y refusent donc jamais faute de place : les documents faits par PILIQI et leurs copies (PDF, copie nettoyée d'une photo, JPEG d'un HEIC, PDF des photos d'une facture papier ou d'un envoi « Une seule pièce », état d'un trajet) ; les factures électroniques reçues et les fichiers de la plateforme, même devenus la pièce d'une charge, et les factures de PILIQI ; la pièce d'un avoir sur une charge validée et la pièce lisible que joint « Corriger » (voir « Charges et TVA ») ; la pièce jointe à une charge déjà enregistrée avec l'autoliquidation, lue sur la charge enregistrée à la réception du fichier, jamais sur le formulaire ; les fichiers prêts à télécharger (documents par période, exports, export complet du départ) ; les fichiers d'import et les relevés bancaires ; les pièces de la vérification de la société ; tout autre fichier reçu (livre de police, bon de rachat signé compris, même devenu la pièce de l'achat du rachat, contrat de dépôt, casse et don, assurance, chantiers, devis et rétractation, carte grise, logo, preuve d'exportation, pièce d'un réglage fiscal, fichier joint à une écriture, déclarations et accusés, pièces de paie (bulletins, journal de paie, DSN et son compte rendu), jamais la pièce jointe qu'un compte de la société met dans un échange « Paie », qui compte (ci-dessus, « Comptent, seuls »), décisions des associés) (décision de Claude, option recommandée).

**Après**

>   - Ne comptent jamais dans la place de la société, même déposés par son cabinet lié ou son expert-comptable déclaré, et ne s'y refusent donc jamais faute de place : les documents faits par PILIQI et leurs copies (PDF, copie nettoyée d'une photo, JPEG d'un HEIC, PDF des photos d'une facture papier ou d'un envoi « Une seule pièce », état d'un trajet) ; les factures électroniques reçues et les fichiers de la plateforme, même devenus la pièce d'une charge, et les factures de PILIQI ; la pièce d'un avoir sur une charge validée et la pièce lisible que joint « Corriger » (voir « Charges et TVA ») ; la pièce jointe à une charge déjà enregistrée avec l'autoliquidation, lue sur la charge enregistrée à la réception du fichier, jamais sur le formulaire ; les fichiers prêts à télécharger (documents par période, exports, export complet du départ) ; la copie figée des échanges remise à la fin d'un lien, pièces jointes copiées comprises, celles de la société restant comptées par leur ligne d'envoi (QW30-6) ; les fichiers d'import et les relevés bancaires ; les pièces de la vérification de la société ; tout autre fichier reçu (livre de police, bon de rachat signé compris, même devenu la pièce de l'achat du rachat, contrat de dépôt, casse et don, assurance, chantiers, devis et rétractation, carte grise, logo, preuve d'exportation, pièce d'un réglage fiscal, fichier joint à une écriture, déclarations et accusés, pièces de paie (bulletins, journal de paie, DSN et son compte rendu), jamais la pièce jointe qu'un compte de la société met dans un échange « Paie », qui compte (ci-dessus, « Comptent, seuls »), décisions des associés) (décision de Claude, option recommandée).

**Raison** : Plan pd14 (point de la fusion du lot 1 : copie de fin de lien non nommée ; QW30-6, option a) : la copie est un document copié par PILIQI, qui ne compte jamais ; les pièces de la société restent comptées par leur ligne d'envoi (QW30-2, l. 13). La ligne entière est déjà « (décision de Claude, option recommandée) » : seul le renvoi à la question ouverte s'ajoute.

#### Ligne 24 [pd24]

**Ce qui change**

- après « …en lecture seule, ne dépose plus » : − « rien » ; + « rien, ni par elle-même ni par son cabinet lié ou son expert-comptable déclaré, »

**Avant**

> - La place suit la société (décision de Claude, option recommandée) : les fichiers d'un établissement fermé, cédé ou passé à la cession restent à la société et restent comptés, rien ne passant à l'acquéreur ; une société suspendue ou résiliée, en lecture seule, ne dépose plus rien et reçoit toujours ses factures électroniques ; le retrait d'une fonction n'efface jamais rien (voir « Abonnements · forfait et fonctions », « Retirer une fonction n'efface rien ») ; « Effacer maintenant » remet la place à zéro sans supprimer sa ligne, gardée comme celle de la société (voir « Données personnelles », « Départ ») ; avec « Garder jusqu'aux délais légaux », chaque effacement à son terme la baisse.

**Après**

> - La place suit la société (décision de Claude, option recommandée) : les fichiers d'un établissement fermé, cédé ou passé à la cession restent à la société et restent comptés, rien ne passant à l'acquéreur ; une société suspendue ou résiliée, en lecture seule, ne dépose plus rien, ni par elle-même ni par son cabinet lié ou son expert-comptable déclaré, et reçoit toujours ses factures électroniques ; le retrait d'une fonction n'efface jamais rien (voir « Abonnements · forfait et fonctions », « Retirer une fonction n'efface rien ») ; « Effacer maintenant » remet la place à zéro sans supprimer sa ligne, gardée comme celle de la société (voir « Données personnelles », « Départ ») ; avec « Garder jusqu'aux délais légaux », chaque effacement à son terme la baisse.

**Raison** : Plan pd24 (point de la fusion du lot 1 : dépôt du cabinet chez un client suspendu ; K1 : la suspension garde le lien en lecture). La marque de tête « (décision de Claude, option recommandée) » couvre la ligne.

### `.claude/rules/production-comptable-du-cabinet.md`

#### Ligne 16 [pr16]

**Ce qui change**

- après « …dans le dossier la comptabilité d'un » : − « client non lié et, pour un client lié, celle d'un »
- après « …« Tenue par mon cabinet » » : + « d'un client lié »

**Avant**

>   - Le cabinet tient dans le dossier la comptabilité d'un client non lié et, pour un client lié, celle d'un exercice « Tenue par mon cabinet » ; en « Tenue dans PILIQI », il tient la comptabilité de la société, sans copie de travail dans le dossier (voir « Comptabilité de la société ») ; la copie du rattachement d'un expert-comptable déclaré n'en est qu'une archive en lecture seule (voir « Cabinets d'expertise comptable ») ; en « Tenue hors de PILIQI par mon expert-comptable », il n'en tient aucune (voir « Comptabilité de la société »).

**Après**

>   - Le cabinet tient dans le dossier la comptabilité d'un exercice « Tenue par mon cabinet » d'un client lié ; en « Tenue dans PILIQI », il tient la comptabilité de la société, sans copie de travail dans le dossier (voir « Comptabilité de la société ») ; la copie du rattachement d'un expert-comptable déclaré n'en est qu'une archive en lecture seule (voir « Cabinets d'expertise comptable ») ; en « Tenue hors de PILIQI par mon expert-comptable », il n'en tient aucune (voir « Comptabilité de la société »).

**Raison** : Plan pr16 (décision de l'éditeur, option A : plus de client non lié ; A22). Aucune marque nouvelle.

#### Ligne 27 [pr27] — questions : QW30-13

**Ce qui change**

- après « …validé par un rôle qui valide » : + « ; ses lignes viennent du partage de la banque du client lié ou, sans ce partage, d'un relevé importé dans le dossier, seul cas où un dossier importe un relevé, qui ne compte pas dans la place du client (voir « Place des documents déposés ») (source des lignes : décision de Claude, option recommandée) ; les libellés des crédits s'y masquent, dès l'import pour un relevé importé et à l'affichage pour le partage, seuls restant leur date, leur montant et leur mode (libellés masqués : décision de Claude, option recommandée, QW30-13) »

**Avant**

> - « Recettes et dépenses » d'un dossier au régime de la déclaration contrôlée est un outil du cabinet pour préparer la déclaration de résultats : il classe les lignes de banque, chaque classement proposé par PILIQI et validé par un rôle qui valide ; il n'est jamais le livre-journal de l'article 99 du CGI, que le client tient, et la page le dit : « Ce relevé ne remplace pas votre livre-journal des recettes et des dépenses : il ne dit ni l'identité de chaque client ni la forme de chaque versement. » ; PILIQI n'y reçoit jamais l'identité d'un patient ni d'un client du professionnel ; le document des immobilisations et des amortissements se garde dans le dossier, avec ses pièces (CGI, art. 99) (décision de Claude).

**Après**

> - « Recettes et dépenses » d'un dossier au régime de la déclaration contrôlée est un outil du cabinet pour préparer la déclaration de résultats : il classe les lignes de banque, chaque classement proposé par PILIQI et validé par un rôle qui valide ; ses lignes viennent du partage de la banque du client lié ou, sans ce partage, d'un relevé importé dans le dossier, seul cas où un dossier importe un relevé, qui ne compte pas dans la place du client (voir « Place des documents déposés ») (source des lignes : décision de Claude, option recommandée) ; les libellés des crédits s'y masquent, dès l'import pour un relevé importé et à l'affichage pour le partage, seuls restant leur date, leur montant et leur mode (libellés masqués : décision de Claude, option recommandée, QW30-13) ; il n'est jamais le livre-journal de l'article 99 du CGI, que le client tient, et la page le dit : « Ce relevé ne remplace pas votre livre-journal des recettes et des dépenses : il ne dit ni l'identité de chaque client ni la forme de chaque versement. » ; PILIQI n'y reçoit jamais l'identité d'un patient ni d'un client du professionnel ; le document des immobilisations et des amortissements se garde dans le dossier, avec ses pièces (CGI, art. 99) (décision de Claude).

**Raison** : Plan pr27 (PO8, option a ; A24) : l'import d'un relevé dans un dossier servait au client non lié ; il ne reste que pour « Recettes et dépenses » d'un client lié sans partage de la banque. La ligne est « (décision de Claude) » : marque nommée sur la seule partie nouvelle. Tour 1 (T1-30) : les libellés de banque portent le nom de qui paie, souvent un patient ; pour que « PILIQI n'y reçoit jamais l'identité d'un patient ni d'un client du professionnel » reste vrai, les libellés des crédits se masquent, dès l'import pour un relevé importé et à l'affichage pour le partage de la banque, dont les libellés portent les mêmes noms ; retirer la phrase toucherait au secret dû aux patients, droit d'un tiers : c'est l'option b de QW30-13 ; le relevé importé ne compte pas dans la place, `place-des-documents.md` l. 14 excluant déjà « les relevés bancaires ».

#### Ligne 28 [pr28] — questions : E1, E3

**Ce qui change**

- après « …» de l'espace du cabinet propose, » : + « pour un dossier lié seulement, »
- après « …propose, depuis chaque lettre de mission » : − « signée, » ; + « signée des deux côtés dans PILIQI, »
- après « …Équipe et dossiers du cabinet ») » : + « ; à la fin du lien, voir ci-dessous, « Fin du lien et honoraires » »

**Avant**

> - Honoraires du cabinet (décision de Claude, option recommandée) : la page « Honoraires à facturer » de l'espace du cabinet propose, depuis chaque lettre de mission signée, le forfait de chaque période (au montant et à la date, début ou fin de la période, que fixe la lettre, PILIQI ne le partageant jamais ; chaque mensualité est une facture ordinaire qui imprime sa période « du … au … » (CGI, ann. II, art. 242 nonies A) ; facturée au début de sa période, elle suit la période à échoir d'une facture répétée (voir « Documents de vente », « Factures répétées »), sa TVA, sous l'option pour les débits, étant exigible au mois de sa facture (voir « TVA exigible et régimes de TVA »)), la provision que prévoit la lettre, le temps passé d'une mission au temps, le travail en plus convenu par écrit avec le client et l'honoraire complémentaire lié à un résultat fixé d'avance que la lettre prévoit, ces deux derniers saisis par « Ajouter des honoraires » par le propriétaire, le signataire ou le chef de mission du dossier, avec la date et la pièce de l'accord écrit, et inscrits au journal du dossier ; l'honoraire lié à un résultat ne se propose ni ne se saisit jamais sur une mission de tenue, centralisation, ouverture, arrêté, surveillance, redressement ou consolidation des comptabilités, de révision ou d'attestation des comptes, ni sur une mission qui participe à la détermination de l'assiette fiscale ou sociale du client (ordonnance n° 45-2138, art. 2 et 24) ; « Émettre » ouvre la facture préremplie dans l'établissement de facturation du dossier, qu'émet un compte autorisé à y facturer, jamais seule, plusieurs factures prêtes pouvant s'émettre d'un geste, chacune avec son jeton ; « Mettre de côté » demande un motif, et la ligne passe dans l'onglet « Mises de côté », d'où « Remettre à facturer » la rend ; une ligne au temps passé reste « À préciser » jusqu'à ce que « Préciser et émettre » confirme ses heures, lues dans les saisies de temps de la période, au taux de la lettre de mission ; l'onglet « Rentabilité » montre la rentabilité de chaque dossier, à qui peut la lire (voir « Équipe et dossiers du cabinet ») (onglets et noms : décision de Claude, option recommandée).

**Après**

> - Honoraires du cabinet (décision de Claude, option recommandée) : la page « Honoraires à facturer » de l'espace du cabinet propose, pour un dossier lié seulement, depuis chaque lettre de mission signée des deux côtés dans PILIQI, le forfait de chaque période (au montant et à la date, début ou fin de la période, que fixe la lettre, PILIQI ne le partageant jamais ; chaque mensualité est une facture ordinaire qui imprime sa période « du … au … » (CGI, ann. II, art. 242 nonies A) ; facturée au début de sa période, elle suit la période à échoir d'une facture répétée (voir « Documents de vente », « Factures répétées »), sa TVA, sous l'option pour les débits, étant exigible au mois de sa facture (voir « TVA exigible et régimes de TVA »)), la provision que prévoit la lettre, le temps passé d'une mission au temps, le travail en plus convenu par écrit avec le client et l'honoraire complémentaire lié à un résultat fixé d'avance que la lettre prévoit, ces deux derniers saisis par « Ajouter des honoraires » par le propriétaire, le signataire ou le chef de mission du dossier, avec la date et la pièce de l'accord écrit, et inscrits au journal du dossier ; l'honoraire lié à un résultat ne se propose ni ne se saisit jamais sur une mission de tenue, centralisation, ouverture, arrêté, surveillance, redressement ou consolidation des comptabilités, de révision ou d'attestation des comptes, ni sur une mission qui participe à la détermination de l'assiette fiscale ou sociale du client (ordonnance n° 45-2138, art. 2 et 24) ; « Émettre » ouvre la facture préremplie dans l'établissement de facturation du dossier, qu'émet un compte autorisé à y facturer, jamais seule, plusieurs factures prêtes pouvant s'émettre d'un geste, chacune avec son jeton ; « Mettre de côté » demande un motif, et la ligne passe dans l'onglet « Mises de côté », d'où « Remettre à facturer » la rend ; une ligne au temps passé reste « À préciser » jusqu'à ce que « Préciser et émettre » confirme ses heures, lues dans les saisies de temps de la période, au taux de la lettre de mission ; l'onglet « Rentabilité » montre la rentabilité de chaque dossier, à qui peut la lire (voir « Équipe et dossiers du cabinet ») ; à la fin du lien, voir ci-dessous, « Fin du lien et honoraires » (onglets et noms : décision de Claude, option recommandée).

**Raison** : Plan pr28 (B7 ; N3 ; E3, option a : aucun honoraire ne se propose avant la signature dans PILIQI ; E1, version stricte) : honoraires aux seuls clients liés (décision de l'éditeur). Le reste de la ligne (texte de W29) ne change pas ; sa marque de tête « (décision de Claude, option recommandée) » couvre l'ajout. Le renvoi vise la ligne nouvelle de ce fichier (pr-fin-1).

#### Ligne 30 [pr30] — questions : E1

**Ce qui change**

- après « …relance comme toute facture de l'établissement, » : + « même après la fin du lien (décision de Claude, option recommandée), »

**Avant**

>   - Un cabinet qui prélève ses honoraires le fait hors de PILIQI, par sa banque : PILIQI note le paiement reçu au mode « prélèvement » (voir « Paiements et avoirs, demandes répétées ») ; une facture impayée se relance comme toute facture de l'établissement, sans rien bloquer (voir « Cabinets d'expertise comptable ») (décision de Claude).

**Après**

>   - Un cabinet qui prélève ses honoraires le fait hors de PILIQI, par sa banque : PILIQI note le paiement reçu au mode « prélèvement » (voir « Paiements et avoirs, demandes répétées ») ; une facture impayée se relance comme toute facture de l'établissement, même après la fin du lien (décision de Claude, option recommandée), sans rien bloquer (voir « Cabinets d'expertise comptable ») (décision de Claude).

**Raison** : Plan pr30 (B8 ; Q9 et E1, version stricte : les factures déjà émises restent relançables). Le plan ne demandait pas de marque ; la relance après la fin du lien est l'option recommandée d'une question sans réponse, marquée comme dans cabinets.md (cb71) ; la marque « (décision de Claude) » de la ligne reste.

#### Ligne 31 [pr31]

**Ce qui change**

- après « …création de chaque exercice d'après ses » : − « régimes » ; + « régimes, jamais pour un dossier au lien terminé, »

**Avant**

> - Échéances d'un dossier (décision de Claude) : chaque dossier a ses échéances fiscales et juridiques, nées à la création de chaque exercice d'après ses régimes et datées par le calendrier fiscal, référentiel du site par millésime (voir « Outillage », « Référentiels du site »), jamais par une date écrite dans le code ; tant que le calendrier de l'année n'est pas publié, l'échéance dit « date légale : JJ/MM/AAAA, à confirmer au calendrier fiscal [année] » ; la CA3 garde sa règle (voir « Déclaration de TVA », « Échéance »). La déclaration du guichet unique (OSS) d'un client inscrit est une échéance du dossier, au dernier jour du mois qui suit chaque trimestre, « faite » à son dépôt noté (voir « Guichet unique OSS ») (décision de Claude, option recommandée).

**Après**

> - Échéances d'un dossier (décision de Claude) : chaque dossier a ses échéances fiscales et juridiques, nées à la création de chaque exercice d'après ses régimes, jamais pour un dossier au lien terminé, et datées par le calendrier fiscal, référentiel du site par millésime (voir « Outillage », « Référentiels du site »), jamais par une date écrite dans le code ; tant que le calendrier de l'année n'est pas publié, l'échéance dit « date légale : JJ/MM/AAAA, à confirmer au calendrier fiscal [année] » ; la CA3 garde sa règle (voir « Déclaration de TVA », « Échéance »). La déclaration du guichet unique (OSS) d'un client inscrit est une échéance du dossier, au dernier jour du mois qui suit chaque trimestre, « faite » à son dépôt noté (voir « Guichet unique OSS ») (décision de Claude, option recommandée).

**Raison** : Plan pr31 (A25 ; N4 ; décision de l'éditeur : dossier au lien terminé en lecture seule). Aucune marque nouvelle.

#### Ligne 33 [pr33]

**Ce qui change**

- après « …  - Passée sans dépôt, » : + « hors celle d'un dossier au lien terminé, qui s'arrête, »

**Avant**

>   - Passée sans dépôt, elle entre dans l'« À faire » du chef de mission du dossier, et sans lui du signataire (voir « Vendeurs et tableau de bord ») ; celles d'un client lié se remettent à sa société, qui les lit dans « Impôts et taxes » et dans « Déclarations » de « Mon cabinet », marquées « remise par [cabinet] ».

**Après**

>   - Passée sans dépôt, hors celle d'un dossier au lien terminé, qui s'arrête, elle entre dans l'« À faire » du chef de mission du dossier, et sans lui du signataire (voir « Vendeurs et tableau de bord ») ; celles d'un client lié se remettent à sa société, qui les lit dans « Impôts et taxes » et dans « Déclarations » de « Mon cabinet », marquées « remise par [cabinet] ».

**Raison** : Plan pr33 (A26 ; C8, option a). Aucune marque nouvelle.

#### Ligne ajoutée à la fin du fichier [pr-fin-1] — questions : E1, QW30-7

**Après**

> - Fin du lien et honoraires (aucune facture après la fin du lien : décision de l'éditeur ; départ ou révocation du cabinet : décision de Claude, option recommandée, QW30-7 ; le reste : décision de Claude, option recommandée) : après la fin du lien, aucune facture d'honoraires, facture ou reçu d'acompte, provision ni ligne d'« Honoraires à facturer » ne naît ni ne s'émet plus pour le dossier, un brouillon se supprimant seulement, et ses lignes à facturer, « À préciser » ou « Mises de côté » passent « Close » ; pour chaque provision non imputée, le propriétaire du cabinet ou un membre qui a « Facturer » dans l'établissement de l'acompte note une seule fois, depuis sa facture ou son reçu d'acompte, avec la date et l'auteur, la part que le cabinet rend et celle qu'il garde, dont la somme est le reste non imputé ; le reste dû d'une facture d'acompte encore impayée ne se répartit pas : il s'annule d'abord par un avoir d'acompte ; la part rendue se constate par un avoir d'acompte (voir « Prix et TVA des ventes », « Acomptes »), dont le crédit, comme tout crédit du client, s'impute sur ses factures encore dues ou se rembourse, le remboursement noté (voir « Paiements et avoirs, demandes répétées ») ; la part gardée, pour des honoraires d'avant la fin facturés hors de PILIQI, reste sur sa facture ou son reçu d'acompte, que la facture tenue hors de PILIQI déduit ; un crédit ne se garde jamais : il s'impute ou se rembourse ; tant qu'une répartition reste à noter, une part rendue à constater, même après une reliaison, une facture d'acompte à annuler ou un crédit à solder, l'« À faire » du propriétaire du cabinet dit « [Client] : [montant] de provision ou de crédit reste à régler depuis la fin du lien. » ; les factures déjà émises restent corrigeables par avoir, payables et relançables ; quand le lien prend fin par le départ ou la révocation du cabinet, sa société passe au même instant en lecture seule : tant qu'elle l'est, rien ne se note, aucune entrée de l'« À faire » ne se lit et ce qui reste se règle hors de PILIQI (voir `cabinets-suite.md`, « Départ d'un cabinet ») ; de même, tant qu'un établissement du cabinet est fermé, ce qui y reste sort de l'« À faire », sans jamais être noté réglé, et y revient à sa réouverture.

**Raison** : Plan pr-fin-1 (K7 corrigé ; E1, version stricte en attendant la réponse de l'éditeur ; C6, option a ; B11 ; B12 ; DROIT-a : C. civ., art. 1302, seul ce qui n'est pas dû se rend ; critique du plan, défaut A2 ; QW30-7, option a, pour le départ). Ligne nouvelle en fin de fichier, que citent pr28, pa48, dv109 et lois-a-relire-suite.md (W30-10) par ses premiers mots « Fin du lien et honoraires ». Qui note la répartition (propriétaire ou membre qui a « Facturer » dans l'établissement de l'acompte) suit la règle de toute facture du cabinet (equipe-du-cabinet.md, l. 65). Les états « À préciser » et « Mises de côté » sont ceux de l'onglet de « Honoraires à facturer » ; « à facturer » reste sans guillemets, faute d'onglet de ce nom. Marques : aucune facture après la fin : décision de l'éditeur ; le reste : décision de Claude, option recommandée. La phrase des factures déjà émises précède celle du départ ou de la révocation, qui met la société du cabinet en lecture seule et l'emporte donc sur elle. Tour 1 : (T1-7) aucune facture ne s'émet plus après la fin du lien, un brouillon se supprimant seulement ; (T1-15) une facture d'acompte impayée ne se répartit pas et s'annule par un avoir d'acompte, l'« À faire » la suivant jusque-là, comme une part rendue notée jusqu'à son avoir d'acompte ; (T1-5) ce qui reste dans un établissement du cabinet qui se ferme, en lecture seule (`societe-et-etablissements.md` l. 18), se règle hors de PILIQI, comme au départ (C10, option a). Tour 2 : (T2-1) rien n'est réglé pour toujours dans un établissement fermé, sa fermeture pouvant être temporaire (`societe-et-etablissements.md` l. 22 et 26), ni dans une société du cabinet en lecture seule, que sa réactivation rouvre ; (T2-4) la part rendue notée reste dans l'« À faire » après une reliaison, jusqu'à son avoir d'acompte.

### `.claude/rules/tableau-de-bord.md`

#### Ligne 50 [td50]

**Ce qui change**

- après « …h sur [n] h. ») ; » : + « un dossier au lien terminé n'en fait plus naître aucune : de lui, le propriétaire du cabinet ne lit plus que la fin de la relation à noter (voir « Équipe et dossiers du cabinet ») et la provision ou le crédit à régler (voir « Production comptable du cabinet ») (dossier au lien terminé : décision de Claude, option recommandée) ; »

**Avant**

>   - Production du cabinet, dans l'« À faire » (décision de Claude) : au tableau de bord du cabinet, le chef de mission d'un dossier, et sans lui son signataire, lit chaque échéance passée sans dépôt (« [Déclaration] de [période] : l'échéance du JJ/MM est passée et aucun dépôt n'est enregistré. »), chaque CA3 rejetée, la lettre de mission non signée des deux côtés, que lisent aussi le signataire et le propriétaire du cabinet, et le temps passé d'un exercice qui dépasse le budget de sa lettre (« Le temps passé de l'exercice [AAAA] dépasse le budget de la lettre de mission : [n] h sur [n] h. ») ; dans l'espace de la société, le propriétaire d'un client lié lit la lettre de mission à signer et la CA3 rejetée dont son accord sera redemandé.

**Après**

>   - Production du cabinet, dans l'« À faire » (décision de Claude) : au tableau de bord du cabinet, le chef de mission d'un dossier, et sans lui son signataire, lit chaque échéance passée sans dépôt (« [Déclaration] de [période] : l'échéance du JJ/MM est passée et aucun dépôt n'est enregistré. »), chaque CA3 rejetée, la lettre de mission non signée des deux côtés, que lisent aussi le signataire et le propriétaire du cabinet, et le temps passé d'un exercice qui dépasse le budget de sa lettre (« Le temps passé de l'exercice [AAAA] dépasse le budget de la lettre de mission : [n] h sur [n] h. ») ; un dossier au lien terminé n'en fait plus naître aucune : de lui, le propriétaire du cabinet ne lit plus que la fin de la relation à noter (voir « Équipe et dossiers du cabinet ») et la provision ou le crédit à régler (voir « Production comptable du cabinet ») (dossier au lien terminé : décision de Claude, option recommandée) ; dans l'espace de la société, le propriétaire d'un client lié lit la lettre de mission à signer et la CA3 rejetée dont son accord sera redemandé.

**Raison** : Plan td50 (A52 ; N4 ; C6 ; C7 ; critique du plan, défaut A2). La ligne est « (décision de Claude) » : marque nommée sur la seule partie nouvelle.

### `.claude/rules/tables-de-la-base-suite.md`

#### Fichier nouveau [NEW-tables-de-la-base-suite] — questions : E1, QW30-9

En-tête (clé `paths`) :

```yaml
---
paths:
  - "app/**"
  - "config/database.php"
  - "database/**"
  - "tests/**"
---
```

Contenu :

> # Tables de la base, suite
>
> Suite de « Tables de la base » (`tables-de-la-base.md`), mise à part pour rester sous 40 000 caractères : ses règles sont de celles-là, avec la même priorité ; une nouvelle décision de ce thème s'écrit ici, à la place de celle qu'elle change.
>
> ## Cabinet : seulement ses clients liés
>
> - Fiche client : elle porte `societe_id`, `type_societe` et `dossier_id` ; la clé (societe_id, type_societe) → societes (id, type), vers l'unicité (id, type) de `societes`, comme une table d'un seul type de société (voir « Tables de la base », « Niveaux ») ; la clé composée (societe_id, dossier_id) → dossiers (societe_id, id), référence vers une table de la même société depuis une table d'un établissement ; la contrainte de contrôle nommée « (type_societe = 'cabinet') = (dossier_id IS NOT NULL) », qui exige la référence dans un établissement d'un cabinet et l'interdit partout ailleurs ; l'unicité (etablissement_id, dossier_id), un dossier ayant au plus une fiche par établissement du cabinet ; un établissement d'un cabinet, sans caisse, n'a pas de client comptoir, que la contrainte interdit ; un déclencheur nommé refuse tout changement de `dossier_id` et, à la naissance de la fiche comme à tout changement de sa dénomination, de son SIREN ou de son adresse, un SIREN qui n'est pas celui de son dossier ; la référence ne se montre jamais, la fiche et le dossier se désignant à l'écran par leur uuid (décision de Claude, option recommandée).
> - Garde « client lié » : dans un établissement d'un cabinet, un déclencheur nommé exige, pour toute nouvelle fiche client et pour toute facture, facture d'acompte ou reçu d'acompte, à sa naissance comme à son émission (passage de brouillon à émise et attribution du numéro), que la fonction de verrou du lien, `verrouiller_lien_actif`, faite comme le dit `tables-de-la-base.md` (« se verrouille par une fonction de la base faite pour cela »), rende la ligne du lien actif du dossier, verrouillée en partage ; aucune ligne rendue vaut refus, et la fin du lien verrouille cette ligne en écriture, dans l'ordre des verrous (ci-dessous, « Verrous d'un dossier ») ; à la fin du lien, un brouillon du dossier se supprime seulement ; restent permis l'avoir, avoir d'acompte de la part rendue compris, le paiement, le lien de paiement, la relance, l'imputation et le remboursement noté d'un crédit, et la note de la répartition d'une provision non imputée (décision de Claude, option recommandée).
> - Dossier au lien terminé : un déclencheur nommé refuse toute écriture dans les tables de production du dossier et du foyer fiscal qui lui est rattaché (écritures, révision, échéances, honoraires à facturer, livrables, dépôts, questions, lettres de mission), hors la note de la fin de la relation ou du refus de la mission, le passage « Close » de ses honoraires à facturer dans la transaction de la fin du lien, le figement de ses mois, qui se fait de lui-même, la tenue de son montant à régler (ci-dessous), sa reliaison à un nouveau lien, le rattachement de son foyer fiscal à un autre dossier lié par le propriétaire du cabinet, l'effacement que demande « Effacer maintenant », fait par la fonction du rôle des migrations, et les effacements à leur terme ; il refuse de même ces écritures, avec les mêmes exceptions, hors celles d'un compte de la société cliente, pour un dossier encore lié dont le lien est né avant le dernier passage « Résiliée » de la société du cabinet, d'après l'instant de la naissance de ce lien que le dossier recopie (ci-dessous, « Instants du départ d'un cabinet ») (décision de Claude, option recommandée ; dossier d'un lien du départ : décision de Claude).
> - Dossiers du cabinet : une contrainte de contrôle nommée n'admet que deux états, « lié » et « au lien terminé » ; l'unicité (societe_id, siren) tient deux naissances du même SIREN en même temps ; les colonnes `lien_id` et `client_societe_id`, jamais nulles, le dossier naissant dans la transaction de son lien, ont la clé (societe_id, lien_id, client_societe_id) → liens_cabinet (cabinet_id, id, societe_id) ; un dossier au lien terminé garde son dernier lien, et un dossier relié prend le nouveau dans la même transaction ; l'établissement de facturation, par (societe_id, etablissement_id) → etablissements (societe_id, id), est exigé dès la naissance ; l'index (societe_id, lien_id) trouve le dossier d'un lien (décision de Claude, option recommandée).
> - Verrous d'un dossier : un geste qui verrouille plusieurs lignes parmi la société cliente, la société du cabinet, l'invitation ou la demande de lien, le lien et le dossier les verrouille dans cet ordre, plusieurs dossiers par `id` croissant, et le dossier avant toute ligne des documents (acompte, facture, crédit) que le geste verrouille et avant la série de numérotation de l'établissement ; un geste qui fait naître ou émet une facture appelle donc `verrouiller_lien_actif` avant de verrouiller le dossier ; un envoi du cabinet lié chez son client verrouille en partage, avant toute écriture, la ligne de la société cliente dans `societes`, comme une ligne d'une autre portée (voir « Tables de la base », « se verrouille par une fonction de la base faite pour cela »), puis relit sous verrou le cabinet actif, puis le lien actif, la ligne de la société dans `place_documents`, autre table, restant la dernière (voir « Place des documents déposés », « se verrouille en dernier ») ; la ligne de la société cliente que verrouillent d'abord les gestes qui créent, rattachent ou terminent un lien ou une déclaration (voir `cabinets.md`, « verrouille d'abord la ligne de la société ») se prend en `FOR NO KEY UPDATE`, qui laisse passer la vérification d'une clé étrangère (`FOR KEY SHARE`) de tout geste du cabinet lié ou de l'expert-comptable déclaré qui écrit chez le client sous le lien ou la déclaration verrouillés en partage (voir « Isolation des sociétés et des établissements, lectures permises hors portée », « relit, dans sa transaction, la ligne du lien ») ; de même, la ligne de la société du cabinet que verrouillent en écriture « Quitter PILIQI », son annulation, la tâche qui applique le départ ou la révocation, la levée de sa suspension et sa réactivation (voir `cabinets-suite.md`, « Verrous du départ ») se prend en `FOR NO KEY UPDATE`, aucun de ces gestes ne changeant son `id` ni son `type` ; le dossier, table de niveau Cabinet (voir « Tables de la base », « Niveaux »), se verrouille et s'écrit par la politique de la société du cabinet, que porte le contexte de chacun de ses établissements (voir « Tables de la base », « une ligne de sa propre portée »), pour tout compte qui y fait le geste, rôle dans le dossier ou non, son établissement de facturation ne limitant ni sa lecture ni son verrou ; la fin d'un lien décidée du côté du client le verrouille depuis le contexte du cabinet (voir `isolation-cabinets.md`, « depuis le contexte du cabinet ») ; aucune ligne rendue au verrou d'un dossier vaut refus (décision de Claude).
> - Relations d'un dossier : une table du cabinet (`BelongsToSociete`), une ligne par lien du dossier, née sans date de fin dans la transaction de ce lien, par les clés composées (societe_id, dossier_id) → dossiers (societe_id, id) et (societe_id, lien_id, client_societe_id) → liens_cabinet (cabinet_id, id, societe_id), unique par (societe_id, lien_id) ; elle porte la date où son lien a pris fin et, par une contrainte nommée, une seule issue : la fin de la relation notée, « continue hors de PILIQI » avec la date du choix, le refus de la mission ou, quand une reliaison la trouve sans fin notée, « reprise par la nouvelle relation », écrite dans la transaction du nouveau lien ; chaque pièce de la vigilance (identification, revues, décisions) porte la référence composée de sa relation, et passe, à la reliaison, de la relation reprise à la nouvelle ; l'« À faire » de la fin de la relation à noter se lit sur un index partiel (societe_id) des relations au lien fini sans aucune issue, son rappel de chaque année sur un index partiel (societe_id, date du choix) des seules relations qui continuent hors de PILIQI, une relation reprise sortant des deux (décision de Claude, option recommandée).
> - Le SIREN d'un dossier lié suit celui de sa société : la correction d'un SIREN par la procédure de l'éditeur le recopie, dans sa transaction et depuis le contexte du cabinet (voir `isolation-cabinets.md`, « à la correction du SIREN d'une société »), dans le dossier dont le lien avec cette société n'a pas pris fin et dans les fiches client de ce dossier, filtrées par le cabinet et le dossier ; le lien actif de la société se lit sur l'index unique partiel de la table des liens, mené par la société (voir `cabinets.md`, « au plus un lien actif »), le dossier sur l'index (societe_id, lien_id) et ses fiches par l'historique de ses établissements de facturation, chacune dans son établissement ; l'unicité (societe_id, siren) refuse une collision, que la procédure dit à l'éditeur ; un dossier au lien terminé garde son SIREN, sans rien apprendre de la société (décision de Claude, option recommandée).
> - Invitations et demandes de lien du cabinet : elles ont les colonnes de l'adresse e-mail de l'invitation, de l'établissement de facturation choisi, par (societe_id, etablissement_id) → etablissements (societe_id, id), un établissement du cabinet, et des établissements et activités choisis au répertoire Sirene ; aucune colonne de téléphone ni de dossier (décision de Claude, option recommandée).
> - Foyer fiscal d'un dirigeant : il se rattache au dossier d'un client lié par la clé composée (societe_id, dossier_id) → dossiers (societe_id, id), jamais nulle ; un déclencheur nommé refuse qu'il naisse sur un dossier au lien terminé ou y passe (décision de Claude, option recommandée, QW30-9).
> - Répartition d'une provision non imputée à la fin du lien : une table de niveau Établissement du cabinet (`BelongsToEtablissement`, sécurité au niveau des lignes, contrôlée par `app:verifier-isolation`), en ajout seul, le rôle de PILIQI n'y ayant que `SELECT` et `INSERT` ; une ligne par acompte, par la clé composée (etablissement_id, acompte_id) → (etablissement_id, id) de l'acompte et l'unicité (etablissement_id, acompte_id) ; la part rendue et la part gardée en centimes, chacune positive ou nulle par une contrainte nommée ; la date et l'auteur ; la provision non imputée est la part encaissée d'un acompte qui ne s'est imputée sur aucune facture : le reste dû d'une facture d'acompte encore impayée ne se répartit pas et s'annule d'abord par un avoir d'acompte ; la note recopie sur l'acompte, dans sa transaction, sa date et la part gardée, colonnes de suivi que le déclencheur d'un document émis ne fige pas, comme son reste non imputé ; un acompte dont la répartition est notée ne s'impute plus jamais, même après une reliaison, sa part rendue se constatant par un avoir d'acompte ; un déclencheur nommé refuse la ligne quand le lien du dossier n'a pas pris fin, quand la société du cabinet ou l'établissement de l'acompte est en lecture seule, quand l'acompte a encore un reste dû, ou quand la somme des deux parts n'est pas le reste non imputé de l'acompte, relu sous verrou dans la transaction de la note (décision de Claude, option recommandée).
> - Lectures de la fin du lien, chacune sur son index : un index partiel (etablissement_id, client_id) des seuls acomptes dont le reste non imputé dépasse la part gardée notée, nulle tant que rien n'est noté ; sur le dossier, la colonne du montant à régler depuis la fin du lien, en centimes, positive ou nulle par une contrainte nommée : pour un dossier au lien terminé, le reste non imputé des acomptes hors la part gardée notée, part rendue comprise jusqu'à son avoir d'acompte, le reste dû des factures d'acompte impayées et les crédits de ses fiches ; pour un dossier lié, ses seules parts rendues notées qui attendent leur avoir d'acompte ; chacun compté dans les seuls établissements du cabinet qui ne sont pas fermés, temporairement, pour cessation ou pour cession, la suspension seule d'un établissement ne l'en retirant pas ; la fin du lien, quelle qu'en soit la cause, départ et révocation du cabinet compris, la pose au montant d'un dossier au lien terminé, relu dans les documents de ses fiches, sans l'ajouter à ce qu'elle porte déjà ; les autres gestes la changent par incrément dans leur transaction (note de la répartition, avoir, imputation, remboursement noté, fermeture d'un établissement du cabinet, qui en retire ce qui y reste, et sa réouverture, qui l'y remet, relu dans ses documents) ; la reliaison la ramène aux parts rendues notées qui attendent leur avoir d'acompte, lues fiche par fiche sur l'index partiel ci-dessus ; la levée de la suspension de la société du cabinet et sa réactivation la recalculent depuis ces documents, dans leur transaction, depuis le contexte du cabinet ; la tâche qui applique le départ ou la révocation du cabinet ne touche qu'aux dossiers dont elle finit le lien, la colonne restant exacte, sans être lue ni comparée, tant que la société du cabinet est en lecture seule ; chacun de ces gestes verrouille en écriture la ligne de chaque dossier qu'il touche, lié ou au lien terminé, la fermeture et la réouverture celle de chaque dossier qui a une fiche dans l'établissement, puis relit l'état de l'établissement et du dossier avant de changer la colonne (ci-dessus, « Verrous d'un dossier ») ; contrôlée par la vérification d'intégrité de chaque nuit (voir « Vitesse et tables de totaux », « La vérification d'intégrité de chaque nuit »), qui ne la lit pas tant que la société du cabinet est en lecture seule, et sinon la compare, pour chaque dossier, à ces documents ; un index partiel (societe_id) de ses seules lignes non nulles, que lit, hors le temps où la société du cabinet est en lecture seule, l'« À faire » « [Client] : [montant] de provision ou de crédit reste à régler depuis la fin du lien. » ; ce qui reste dans un établissement fermé n'est jamais noté réglé et revient à sa réouverture ; les crédits de chaque fiche, lus dans `totaux_avoirs_ouverts` (décision de Claude, option recommandée).
> - Liste de « Quitter PILIQI » : chaque établissement du cabinet se lit l'un après l'autre, les acomptes au reste non imputé sur l'index partiel ci-dessus, les crédits dans `totaux_avoirs_ouverts`, les factures encore dues sur un index partiel (etablissement_id, client_id) des seules factures au reste dû non nul, et les invitations et demandes ouvertes sur (societe_id, etat, expire_le) (décision de Claude, option recommandée).
> - `app:verifier-isolation` contrôle chacune de ces clés, contraintes et références ; la garde lit le dossier par l'unicité (societe_id, id) et le lien par l'unicité (cabinet_id, id, societe_id), qui lui sert d'index ; chaque clé, contrainte, déclencheur et index a ses tests (permis, refusé, limites de part et d'autre, concurrence dans le groupe `concurrence`), et chaque lecture de la fin du lien et du départ le sien, qui vérifie qu'elle passe par son index ; s'y ajoutent : la création d'un établissement d'un cabinet, sans client comptoir ; la garde sans la politique de la fonction de verrou du lien, qui refuse ; la fonction qui verrouille en partage la ligne de la société cliente pour l'envoi du cabinet lié, permise, refusée à un compte sans lien actif avec cette société, et refusée sans sa politique ; tout changement de `dossier_id` et tout SIREN d'une fiche différent de celui de son dossier refusés, même par une requête forgée ; la table de la répartition sans `UPDATE` ni `DELETE` ; « Effacer maintenant » d'un cabinet parti, que le déclencheur du dossier au lien terminé laisse passer ; le verrou d'un dossier par un compte sans rôle dans le dossier, depuis un ancien établissement de facturation compris, permis, et sans la politique de la société du cabinet, qui ne rend aucune ligne et refuse ; la vérification de la nuit sans écart après la suspension de la société du cabinet puis sa levée, le départ ou la révocation avec un dossier au lien déjà terminé, la fermeture puis la réouverture d'un établissement, sa fermeture pendant sa suspension par l'éditeur puis sa réouverture après la levée, et la réactivation d'un cabinet parti ; la reliaison avec une part rendue notée, comptée jusqu'à son avoir d'acompte, puis une seconde fin du lien avant cet avoir, la part comptée une seule fois, sans écart à la nuit, et sortie à l'avoir d'acompte ; la vigilance d'une relation en cours gardée après l'échéance de l'ancienne, l'ancienne effacée à son terme (décision de Claude, option recommandée).
> - Instants du départ d'un cabinet : la ligne de la société d'un cabinet dans `societes` porte l'instant de son dernier passage « Résiliée », nul si elle n'est jamais passée « Résiliée », gardé à sa réactivation et remplacé par un passage suivant ; la ligne d'un lien dans `liens_cabinet` porte l'instant où le lien est né, celui de son rattachement quand il vient d'une déclaration, nul tant que la ligne n'est qu'une déclaration, écrit une seule fois et distinct de son `created_at` ; chacun en `timestamptz` à la microseconde, écrit par le geste lui-même, sans heure par défaut en base, à l'horloge de la base (`clock_timestamp()`), pris après le verrou de la ligne de la société du cabinet, en partage pour la naissance, en écriture pour le passage, si bien que l'ordre des deux verrous, qui s'excluent, donne l'ordre des deux instants ; le dossier recopie l'instant de la naissance de son lien, la même valeur, jamais un second appel de l'horloge, dans la transaction de ce lien et à chaque reliaison, dans une colonne jamais nulle ; une contrainte de contrôle nommée exige l'instant de la naissance sur toute ligne de `liens_cabinet` qui n'est pas une déclaration et l'interdit sur une déclaration, un déclencheur nommé refuse de le changer une fois écrit, un déclencheur nommé refuse de changer la copie du dossier hors d'une reliaison, une contrainte de contrôle nommée interdit l'instant du passage sur une société qui n'est pas un cabinet, et un déclencheur nommé refuse qu'un cabinet passe « Résiliée » sans que l'instant de ce passage soit écrit dans la même transaction, ainsi que l'effacement de cet instant ou son changement hors d'un tel passage ; la tâche du départ ne finit que les liens actifs dont l'instant de naissance précède celui du passage, et, pour le cabinet, `verrouiller_lien_actif` et la relecture du lien de toute lecture et de tout geste du cabinet chez son client comparent l'instant de la naissance du lien à celui du dernier passage « Résiliée » de la société du cabinet, s'il y en a eu un, ligne du cabinet lue dans son propre contexte, et tiennent pour fini un lien né avant ce passage, même avant que la tâche l'ait fini (voir `cabinets-suite.md`, « Verrous du départ ») ; ces contraintes, ces déclencheurs et ces comparaisons ont leurs tests, dont un lien né par chaque chemin, rattachement par la tâche de chaque heure compris, qui porte son instant, son dossier, relié compris, portant la même valeur, le lien d'un cabinet jamais passé « Résiliée », qui reste ouvert, un passage « Résiliée » sans son instant refusé, et l'instant du passage gardé, ni effacé ni changé, à la réactivation (décision de Claude).

**Raison** : Fichier nouveau, suite de tables-de-la-base.md (39 991 caractères, plein) : clé paths identique, ligne du tableau de CLAUDE.md (point CL38). Options a de Claude marquées « option recommandée » : référence composée de la fiche client d'un cabinet vers son dossier, unique par établissement, avec type_societe et la contrainte nommée (K6, critique du plan B6) ; déclencheur de la garde « client lié », version stricte d'E1 (aucune facture après la fin du lien, sans « la seule facture ») ; déclencheur du dossier au lien terminé, avec les écritures que les autres règles demandent (clôture des honoraires à facturer, montant à régler, reliaison, figement) ; dossiers, leurs deux états, leur lien et le SIREN suivi depuis le contexte de chaque cabinet (C5, N9, N1, critique du plan B5) ; colonnes des invitations (K3, K4) ; foyer fiscal rattaché (QW30-9, option a ; N6, C16) ; répartition d'une provision non imputée (K7 corrigé, critique du plan A2) ; lectures de la fin du lien et du départ, chacune sur son index nommé, l'index des factures dues par établissement étant déclaré ici faute d'index par établissement dans « Vitesse et tables de totaux » (critique du plan B10) ; contrôles de app:verifier-isolation et tests (protocole n° 2 et 3). Le déclencheur du dossier au lien terminé laisse le propriétaire rattacher son foyer fiscal à un autre dossier lié (missions-du-cabinet.md, point du groupe G2 sur le foyer) ; la recopie du SIREN renvoie à la lecture que isolation-cabinets.md permet (point ic77). Tour 1 : (T1-7) la garde vise aussi l'émission (passage de brouillon à émise, attribution du numéro), un brouillon se supprimant seulement à la fin du lien ; (T1-8) un déclencheur refuse tout changement de `dossier_id` et un SIREN de fiche différent de celui du dossier, et la correction du SIREN le recopie dans les fiches du dossier ; (T1-10, T1-21, T1-28) table des relations d'un dossier, une par lien, à laquelle se rattache la vigilance, une relation sans fin notée à la reliaison devenant « reprise par la nouvelle relation » et sortant de l'« À faire » et de son rappel, avec l'index de l'« À faire » de la fin de la relation et celui du rappel de chaque année (CMF, L. 561-12 : cinq ans après la cessation de chaque relation) ; (T1-11) la garde est écrite en positif, la fonction de verrou du lien nommée (`tables-de-la-base.md` l. 141 et 165 à 167), aucune ligne rendue valant refus, avec son test sans la politique ; (T1-13) pas de client comptoir dans un établissement d'un cabinet, que la contrainte interdit, avec le test de sa création ; (T1-14) la colonne du montant à régler change par incrément ; la fin du lien, la reliaison et chaque geste sur une fiche du dossier verrouillent le dossier en écriture avant d'en lire l'état, lié ou non, ce qui ferme la course ; son contrôle de nuit est nommé et ne compare qu'un dossier au lien terminé d'un cabinet qui n'est pas en lecture seule, la colonne étant attendue nulle ailleurs (« Vitesse et tables de totaux », dont la l. 19 la cite) ; (T1-15) la table de la répartition est en ajout seul, `BelongsToEtablissement`, avec RLS et `app:verifier-isolation` ; une facture d'acompte impayée s'annule par un avoir d'acompte, sans se répartir ; (T1-16) « Effacer maintenant » passe le déclencheur du dossier au lien terminé ; (T1-18) la reliaison remet la colonne à zéro, nulle tant que le dossier est lié, et une part gardée ne s'impute jamais ; (T1-19) la correction du SIREN passe par le lien actif de la société (index unique partiel de la table des liens, mené par la société, que dit `cabinets.md` l. 42), puis (societe_id, lien_id) : l'index (client_societe_id), qui n'était pas mené par la société (`tables-de-la-base.md` l. 99), disparaît ; (T1-20) l'index des acomptes au reste non imputé exclut la part gardée notée, la note recopiant sa date et la part gardée sur l'acompte, puisqu'un index partiel ne lit que les colonnes de sa table, et la part rendue reste comptée jusqu'à son avoir d'acompte ; ces colonnes de suivi ne sont pas figées, comme le reste non imputé (`tables-de-la-base.md` l. 178 ne fige que ce que les règles disent figé) ; (T1-5) la fermeture de l'établissement retire de la colonne ce qui y reste. Tour 2 : (T2-1) le contrôle de nuit du montant à régler suit l'état du cabinet et des établissements : il ne lit pas la colonne tant que la société du cabinet est en lecture seule, l'« À faire » non plus ; un seul prédicat dit ce qui compte, les établissements qui ne sont pas fermés (`societe-et-etablissements.md` l. 107 : l'établissement cédé est fermé pour cession), la suspension seule d'un établissement ne retirant rien, ce qui évite de soustraire deux fois un établissement suspendu puis fermé (`administration-de-l-editeur.md` l. 57-58) ; la réouverture remet, depuis les seuls documents de cet établissement, ce que la fermeture a retiré, celui qui rouvre pouvant ne pas lire les autres établissements du cabinet ; la levée de la suspension et la réactivation recalculent tout depuis le contexte du cabinet ; le départ et la révocation mettent à zéro tous les dossiers, lien fini plus tôt compris, un dossier par transaction ; la radiation n'y entre pas, la société du cabinet n'étant pas en lecture seule ; rien n'est jamais noté réglé dans un établissement fermé, la fermeture pouvant n'être que temporaire (`societe-et-etablissements.md` l. 22 et 26) ; `vitesse-et-tables-de-totaux.md` l. 19 renvoie ici et ne change pas. (T2-2) ordre des verrous de tout geste qui en prend plusieurs (société cliente, société du cabinet, lien, dossier, plusieurs dossiers par `id` croissant), `verrouiller_lien_actif` appelée avant le verrou du dossier, ce qui ôte l'interblocage entre la fin du lien et une facture qui impute une provision ; contexte : la politique de la société du cabinet, le dossier étant une table de niveau Cabinet, lisible et verrouillable dans le contexte de chacun de ses établissements (`tables-de-la-base.md` l. 34, 39, 120-121, 125 et 166), son établissement de facturation ne limitant rien, et la fin décidée du côté du client le verrouille depuis le contexte du cabinet, que `isolation-cabinets.md` l. 77 nomme déjà : aucune fonction nouvelle ; aucune ligne rendue vaut refus, comme pour le lien (T1-11). (T2-4) le montant d'un dossier lié garde ses seules parts rendues notées qui attendent leur avoir d'acompte, lues à la reliaison sur l'index partiel des acomptes, fiche par fiche : l'« À faire » de la part rendue dure ainsi jusqu'à son avoir d'acompte et se lit toujours sur l'index (societe_id) du dossier, sans lire toutes les provisions des clients liés ni compter deux fois une part rendue (voir `reponses-tour2.md`). Tests de chacun de ces cas. Tour 3 : (T3-1) la mise à zéro du montant à régler au départ et à la révocation du cabinet est retirée : la fin d'un lien qu'ils causent tient la colonne comme toute fin d'un lien, et la tâche ne touche plus aux autres dossiers ; cela annule la mise à zéro demandée au tour 1 (V1 de `verification-tour1.md`), qui n'a plus d'objet depuis T2-1, ni la nuit ni l'« À faire » ne lisant la colonne tant que la société du cabinet est en lecture seule ; la colonne y reste exacte, si bien que la fermeture d'un établissement, permise dans une société résiliée ou révoquée (`societe-et-etablissements.md` l. 21), en retire ce qui y reste sans passer sous zéro, et qu'une réactivation pendant la tâche du départ (`abonnements.md` l. 81) ne laisse aucun écart ; la levée et la réactivation la recalculent toujours. (T3-2) La fin du lien pose la colonne au montant relu dans les documents de ses fiches au lieu de l'y ajouter : une part rendue notée avant une reliaison, déjà dans la colonne du dossier lié, n'est comptée qu'une fois à une seconde fin du lien ; test. (T3-5) Le dossier se verrouille avant toute ligne des documents et avant la série de numérotation ; `documents-de-vente.md` l. 36 ne fixe que le verrou de la série, à l'émission. (T3-7) Contradiction avec le lot 1 réglée : un envoi du cabinet lié (`vitesse-et-tables-de-totaux.md` l. 97) relit sous verrou le lien actif avant d'écrire, alors que la fin d'un lien verrouille d'abord la ligne de la société cliente dans `societes` (`cabinets.md` l. 42) puis le lien ; une écriture de l'envoi dont la clé vise cette société y prend un verrou partagé, qui attend la fin du lien pendant que celle-ci attend le lien ; l'envoi verrouille donc d'abord en partage cette ligne ; la ligne que la fonction de la place verrouille en dernier est celle de la société dans `place_documents` (`place-des-documents.md` l. 16), autre table, qui garde sa place, et `vitesse-et-tables-de-totaux.md` ne change pas (voir `reponses-tour3.md`). Tour 4 : (T4-1) contradiction avec le lot 1 (T3-7), étendue à tous les gestes du cabinet : tout geste d'un compte du cabinet ou de l'expert-comptable déclaré qui écrit chez le client tient le lien ou la déclaration en partage (`isolation-et-lectures.md` l. 51), qu'il s'agisse d'un message, d'une demande de documents, de la remise d'un livrable ou d'un FEC, d'une CA3 déposée ou du dépôt de l'expert-comptable déclaré, et une ligne qu'il écrit dont la clé étrangère vise la société cliente dans `societes` y prend `FOR KEY SHARE`, que bloque un `FOR UPDATE`, pendant que la fin du lien ou de la déclaration tient d'abord cette ligne (`cabinets.md` l. 42) puis attend le lien ; les gestes qui créent, rattachent ou terminent un lien ou une déclaration la prennent donc en `FOR NO KEY UPDATE`, que traverse la vérification d'une clé étrangère et qui exclut toujours un autre `FOR NO KEY UPDATE` et le `FOR SHARE` de l'envoi (documentation de PostgreSQL, « Explicit Locking », table des verrous de ligne) : ces gestes s'excluent encore entre eux, l'ordre de l'envoi fixé au tour 3 reste, le cycle se ferme pour tout geste sans verrou de plus, et la règle vaut pour l'expert-comptable déclaré, qui dépose dans l'espace de la société ; la clause de l'envoi ne change pas, ni `isolation-cabinets.md`, aucune lecture n'étant ajoutée ; test de la fonction qui verrouille en partage la ligne de la société cliente pour l'envoi (permise, refusée à un compte sans lien actif, refusée sans sa politique), comme celle du verrou du lien ; les paires de concurrence sont dans `cabinets-suite.md` (« Tests »). Tour 5 : (T5-1) T4-1 étendu à la société du cabinet : « Quitter PILIQI », son annulation, la tâche qui applique le départ ou la révocation, la levée de la suspension et la réactivation verrouillent en écriture la ligne de la société du cabinet, et une ligne d'une table de niveau Cabinet, par sa clé (societe_id, type_societe) → societes (id, type) (`tables-de-la-base.md` l. 39), ou du journal d'audit de la société (`emails-audit-fichiers.md` l. 38) y vérifie sa clé en `FOR KEY SHARE`, que seul `FOR UPDATE` bloque ; pris en `FOR UPDATE`, ce verrou pourrait interbloquer la réactivation, ou la levée de la suspension, qui tient la société du cabinet puis attend chaque dossier (l. 24), avec une transaction de la tâche du départ, ou une fin de lien décidée du côté du client, qui tient la société cliente, le lien et le dossier puis écrit une ligne qui vise la société du cabinet, et la tâche du départ, qui tient la société du cabinet puis attend les invitations et demandes ouvertes, avec un retrait d'invitation ou un refus de demande par le cabinet, qui tient l'invitation ou la demande puis écrit une ligne qui vise la société du cabinet ; PostgreSQL rendrait alors une erreur technique ; `FOR NO KEY UPDATE` laisse passer ces vérifications et exclut toujours le `FOR SHARE` de la naissance d'un lien, celui de l'envoi, qui relit le cabinet actif sous verrou, et le verrou partagé de la vente du propriétaire (documentation de PostgreSQL, « Explicit Locking », table des verrous de ligne) ; aucun de ces gestes ne change `id` ni `type` ; l'autre voie, une règle pour toute ligne de `societes` verrouillée en écriture, couvrirait aussi la transmission de la propriété et la correction du SIREN, et déborde donc le lot 2 ; décision technique, sans argent ni droit d'un tiers : aucune question ; les paires de concurrence sont dans `cabinets-suite.md` (« Tests ») ; (T5-2) « Instants du départ d'un cabinet », ajouté à la fin du fichier pour que les numéros de ligne cités ne bougent pas : le critère « liens nés avant que la société du cabinet passe « Résiliée » » (`cabinets-suite.md`, « Verrous du départ ») demande deux instants durables, que rien ne fixait ; avec `now()`, l'heure du début de la transaction, une naissance qui tient déjà le verrou partagé quand la tâche commence porterait un instant plus tard que le passage, et la tâche ne finirait jamais ce lien, contre K5 et « un cabinet réactivé ne retrouve aucun lien », et une naissance qui n'obtient ce verrou qu'après une réactivation porterait un instant plus tôt que le passage, et la tâche finirait ce lien neuf ; pris à l'horloge de la base (`clock_timestamp()`), une seule horloge, après le verrou de la ligne de la société du cabinet, que la naissance prend en partage et le passage en écriture, les deux instants suivent l'ordre des deux verrous, qui s'excluent ; à la microseconde, parce qu'à la seconde (`timestamptz(0)`) une naissance et le passage de la même seconde seraient égaux et le lien né juste avant le passage resterait ; l'instant de la naissance est distinct de `created_at`, que l'application remplit à son heure ; pour un lien né du rattachement d'une déclaration, qui partage la table des liens (`cabinets.md`, « au plus un lien actif ou une déclaration en cours », et « la déclaration devient d'elle-même son lien »), c'est l'instant du rattachement, écrit une seule fois, la ligne d'une simple déclaration n'en portant aucun : une déclaration faite avant le départ et rattachée après une réactivation n'est donc pas finie ; seule la ligne de la société d'un cabinet porte l'instant du passage ; le geste écrit lui-même chaque instant, aucune heure par défaut en base (`outillage.md` l. 42) ; l'instant du passage reste après une réactivation, si bien que le critère se relit si la tâche s'arrête puis reprend, et un passage suivant le remplace, un second départ finissant les liens nés avant lui ; les tests ne comparent que l'ordre de deux instants de la base, sans dépendre de l'heure réelle (`outillage.md` l. 66) ; l'autre voie, noter les liens du départ dans la transaction du passage, ajouterait une écriture sur chaque lien prise à rebours de l'ordre de « Verrous d'un dossier » (société cliente, société du cabinet, lien) ; décision technique, sans argent ni droit d'un tiers : aucune question. Tour 6 : (T6-5) l. 18 : l'invitation et la demande de lien prennent place dans l'ordre des verrous, entre la société du cabinet et le lien : la tâche du départ tient la société du cabinet en `FOR NO KEY UPDATE` puis attend chaque invitation et demande ouverte pour la passer « Close » (`cabinets-suite.md`, « Verrous du départ ») ; une acceptation d'une invitation ou d'une demande, ou l'ajout de « Votre comptable » sur une invitation « En attente », verrouille la société cliente (`cabinets.md` l. 42), puis la société du cabinet en `FOR SHARE`, qui entre en conflit avec `FOR NO KEY UPDATE` ; si elle verrouillait l'invitation avant la société du cabinet, elle tiendrait l'invitation en attendant la société du cabinet, pendant que la tâche tiendrait la société du cabinet en attendant l'invitation, et PostgreSQL rendrait une erreur technique ; l'ordre de la ligne l'exclut ; décision technique, sans argent ni droit d'un tiers : aucune question ; (T6-3) l. 27 : les deux instants ont leurs contraintes et leur déclencheur nommés, comme chaque autre puce du fichier : un lien actif dont l'instant de naissance resterait nul, par un chemin de naissance qui l'oublierait (le rattachement par la tâche de chaque heure, par exemple), ne serait jamais fini par la tâche, « nul < instant du passage » n'étant jamais vrai en SQL, sans erreur ni alerte, contre K5 ; un instant récrit plus tard ferait de même ; les règles générales (`tables-de-la-base.md` l. 83-84 et l. 178) ne disent ni la condition ni le test ; l'instant du passage n'a de sens que sur la société d'un cabinet ; la puce, venue après la l. 26, dit elle-même ses tests ; écart de la lettre : la clause des contraintes suit « donne l'ordre des deux instants » au lieu de « distinct de son `created_at` », pour que « chacun en `timestamptz` à la microseconde » reste attaché aux deux instants et non aux contraintes, et la phrase des tests dit « ces contraintes, ce déclencheur et ces comparaisons ont leurs tests » au lieu de « chacun a ses tests », qui ne disait pas de quoi ; le lien d'un cabinet jamais passé « Résiliée », qui reste ouvert, est l'autre côté de la limite (protocole n° 3) ; (T6-1) l. 27 : `verrouiller_lien_actif` et la relecture du lien de toute lecture et de tout geste du cabinet chez son client comparent l'instant de la naissance du lien à celui du dernier passage « Résiliée » de la société du cabinet, sa propre ligne, lue dans son contexte : après une réactivation, un lien du départ que la tâche n'a pas encore fini restait actif, et le cabinet réactivé pouvait lire chez ce client, y écrire et lui facturer après le jour où ce lien devait finir, contre K5, « un cabinet réactivé ne retrouve aucun lien » (`cabinets-suite.md`, « Départ d'un cabinet ») et E1, version stricte ; « s'il y en a eu un » : l'instant du passage est nul pour un cabinet qui n'est jamais parti, et une comparaison avec nul fermerait en SQL tous ses liens ; la règle est le complément exact du critère de la tâche (« précède »), si bien qu'aucun lien n'est à la fois gardé par la tâche et fermé au cabinet, ni l'inverse ; seuls les gestes du cabinet changent : la tâche, qui verrouille le lien en écriture, et les gestes du client trouvent toujours le lien actif jusqu'à ce que la tâche le finisse ; décision technique, sans argent ni droit d'un tiers : aucune question. Tour 7 : (T7-2) l. 16 : après une réactivation, le déclencheur du dossier au lien terminé ne regardait que l'état du dossier, encore « lié » tant que la tâche n'a pas fini son lien du départ : le cabinet réactivé pouvait encore écrire, par une requête forgée, la production de ce dossier dans ses propres tables (révision, échéances, lignes d'« Honoraires à facturer », livrables, lettres de mission, écritures), contre `cabinets-suite.md` (« un cabinet réactivé ne retrouve aucun lien ») et `equipe-du-cabinet.md` l. 72 ; le déclencheur refuse de même ces écritures pour un dossier encore lié dont le lien est né avant le dernier passage « Résiliée » ; écarts de la lettre : « avec les mêmes exceptions », sans quoi le déclencheur bloquerait la tâche elle-même (passage « Close » des honoraires à facturer, tenue du montant à régler) et la reliaison du dossier par la naissance d'un lien nouveau ; « hors celles d'un compte de la société cliente » : le client écrit dans des tables du dossier, depuis son contexte, ses réponses, son accord sur une CA3 et la signature de la lettre de mission (`isolation-cabinets.md` l. 58 à 60), et ses gestes trouvent le lien actif jusqu'à ce que la tâche le finisse (`cabinets-suite.md`, « Verrous du départ ») : à la lettre, ces gestes, admis par l'application, auraient buté sur le déclencheur, en erreur technique ; l. 27 : le dossier recopie l'instant de la naissance de son lien, la même valeur, dans la transaction du lien et à chaque reliaison, plutôt qu'une lecture nouvelle de la ligne du lien, qui appartient à la société cliente : le déclencheur ne lit ainsi que le dossier et la ligne de la société du cabinet, dans son propre contexte ; un déclencheur nommé garde la copie, que seule la reliaison change ; (T7-3) l. 27 : un déclencheur nommé refuse qu'un cabinet passe « Résiliée » sans que l'instant de ce passage soit écrit dans la même transaction, ainsi que l'effacement de cet instant ou son changement hors d'un tel passage : un instant nul voulant dire « jamais parti », un passage écrit sans son instant ou un instant effacé à la réactivation laissait la tâche ne finir aucun lien et rouvrait au cabinet réactivé tous les liens du départ, sans erreur ; un déclencheur et non une contrainte de contrôle, qui ne lit pas une autre ligne (`tables-de-la-base.md` l. 90), l'état pouvant être tenu hors de la ligne de `societes` ; « ce déclencheur » devient « ces déclencheurs » dans la phrase des tests, qui gagne la copie du dossier, le passage sans son instant refusé et l'instant gardé à la réactivation ; décisions techniques, sans argent ni droit d'un tiers : aucune question.

### `.claude/rules/vitesse-et-tables-de-totaux.md`

#### Ligne 19 [correction du tour 1, hors plan]

**Ce qui change**

- après « …d'intégrité de chaque nuit compare chaque » : − « total » ; + « total, le montant à régler d'un dossier du cabinet compris (voir « Tables de la base, suite »), »

**Avant**

>   - La vérification d'intégrité de chaque nuit compare chaque total à ses documents et à ses écritures enregistrés, qui ne changent jamais ; un écart ne vient que d'une erreur de PILIQI, jamais d'un geste de la société ni de son comptable : la même nuit, PILIQI refait, sous verrou, une portée à la fois, les totaux en écart depuis ces montants enregistrés, sans recalculer aucune TVA, et les vérifie de nouveau ; pendant 30 jours, la page qui les montre dit, à qui la voit, « Les totaux de cette page ont été refaits cette nuit depuis vos documents et vos écritures : un écart de [montant] a été corrigé. Vos documents et vos écritures n'ont pas changé. Un fichier téléchargé avant le JJ/MM/AAAA peut porter l'ancien total. », et, pour un total de la comptabilité (balance, grand livre), l'« À faire » de qui tient la comptabilité le dit aussi ; tant que la reprise échoue, la page dit « Contrôle échoué : ces totaux sont en cours de correction. Vos documents et vos écritures ne sont pas touchés. », ses fichiers ne se téléchargent pas (« Ce fichier se télécharge après la correction de ses totaux. ») et la reprise se refait chaque nuit ; l'éditeur l'apprend par les journaux du système, jamais par un écran de la société (voir « Écrans », « Une alerte d'intégrité »).

**Après**

>   - La vérification d'intégrité de chaque nuit compare chaque total, le montant à régler d'un dossier du cabinet compris (voir « Tables de la base, suite »), à ses documents et à ses écritures enregistrés, qui ne changent jamais ; un écart ne vient que d'une erreur de PILIQI, jamais d'un geste de la société ni de son comptable : la même nuit, PILIQI refait, sous verrou, une portée à la fois, les totaux en écart depuis ces montants enregistrés, sans recalculer aucune TVA, et les vérifie de nouveau ; pendant 30 jours, la page qui les montre dit, à qui la voit, « Les totaux de cette page ont été refaits cette nuit depuis vos documents et vos écritures : un écart de [montant] a été corrigé. Vos documents et vos écritures n'ont pas changé. Un fichier téléchargé avant le JJ/MM/AAAA peut porter l'ancien total. », et, pour un total de la comptabilité (balance, grand livre), l'« À faire » de qui tient la comptabilité le dit aussi ; tant que la reprise échoue, la page dit « Contrôle échoué : ces totaux sont en cours de correction. Vos documents et vos écritures ne sont pas touchés. », ses fichiers ne se téléchargent pas (« Ce fichier se télécharge après la correction de ses totaux. ») et la reprise se refait chaque nuit ; l'éditeur l'apprend par les journaux du système, jamais par un écran de la société (voir « Écrans », « Une alerte d'intégrité »).

**Raison** : Tour 1 (T1-14) : le contrôle de nuit de la colonne du montant à régler d'un dossier du cabinet (`tables-de-la-base-suite.md`, « Lectures de la fin du lien ») est nommé là où se dit la vérification d'intégrité de chaque nuit ; renvoi court, le fichier n'ayant que 183 caractères de marge.

## Les marques

Une marque qui ne dit que « (décision de l'éditeur) » porte votre décision : le cabinet ne travaille et ne facture qu'avec ses clients liés, et un client hors de PILIQI n'a rien dans PILIQI (ni dossier, ni fiche, ni facture).

Les options de Claude sont marquées de deux façons :

- « (décision de Claude, option recommandée) » pour une question restée sans réponse ;
- « (décision de Claude) » pour un choix de Claude.

Sur une ligne qui mêle les deux, la marque se partage : « ([partie] : décision de l'éditeur ; le reste : décision de Claude…) ». Les lignes du tableau de `CLAUDE.md`, les titres, les entrées des lois à relire et les lignes qui ne disent que des renvois n'ont pas de marque.

Voici, ligne par ligne, chaque marque que la proposition ajoute ou change. Pour un fichier nouveau, elles y sont toutes, avec le début de leur règle et sa section.

| Fichier, ligne (ou section d'un fichier nouveau) | Marque ajoutée ou changée |
|---|---|
| `abonnements.md` : 78 | (« Quitter PILIQI » : décision de Claude, option recommandée ; le reste : décision de l'éditeur, précisée par Claude, option recommandée) |
| `cabinet-hors-des-etablissements.md` : 33 | (décision de Claude, option recommandée) |
| `cabinets-suite.md`, « Seulement ses clients liés » : « Un cabinet ne travaille et ne facture… » | (décision de l'éditeur) |
| `cabinets-suite.md`, « Seulement ses clients liés » : « Un client lié est une société dont… » | (décision de Claude, option recommandée) |
| `cabinets-suite.md`, « Seulement ses clients liés » : « Le moteur de vente d'un établissement du… » | (décision de Claude, option recommandée) |
| `cabinets-suite.md`, « Seulement ses clients liés » : « Garde « client lié » : dans… » | (décision de Claude, option recommandée) |
| `cabinets-suite.md`, « Seulement ses clients liés » : « Fiche d'un client lié : sa dénomination,… » | (décision de Claude, option recommandée) |
| `cabinets-suite.md`, « Seulement ses clients liés » : « Un dossier lié a sa fiche et… » | (décision de Claude, option recommandée, QW30-10) |
| `cabinets-suite.md`, « Seulement ses clients liés » : « Le serveur relit la garde dans la… » | (décision de Claude, option recommandée) |
| `cabinets-suite.md`, « Seulement ses clients liés » : « Le refus de la garde dit toujours… » | (décision de Claude, option recommandée) |
| `cabinets-suite.md`, « Seulement ses clients liés » : « Restent permis, même le lien fini, y… » | (décision de Claude, option recommandée) |
| `cabinets-suite.md`, « Invitation d'un client » : « La fenêtre « Inviter un client »… » | (décision de Claude, option recommandée) |
| `cabinets-suite.md`, « Invitation d'un client » : « Son aide dit qu'une invitation refusée, retirée… » | (décision de Claude, option recommandée) |
| `cabinets-suite.md`, « Invitation d'un client » : « La liste des invitations montre les invitations… » | (décision de Claude, option recommandée) |
| `cabinets-suite.md`, « Invitation d'un client » : « Une invitation ouverte d'un SIREN qui s'inscrit… » | (décision de Claude, option recommandée, QW30-11) |
| `cabinets-suite.md`, « Invitation d'un client » : « Au-dessus du bouton de la page de… » | (décision de Claude, option recommandée) |
| `cabinets-suite.md`, « Causes de la fin d'un lien » : « Un lien prend fin par le geste… » | (résiliation, résolution, fin par l'éditeur, clôture de l'inscription, refus de la mission et départ : décision de Claude, option recommandée ; les autres causes : voir leur règle) |
| `cabinets-suite.md`, « Causes de la fin d'un lien » : « La résiliation, la résolution du contrat, la… » | (décision de Claude, option recommandée) |
| `cabinets-suite.md`, « Causes de la fin d'un lien » : « Le refus de la mission, noté dans… » | (décision de Claude, option recommandée) |
| `cabinets-suite.md`, « Causes de la fin d'un lien » : « Dans une société cliente suspendue, pour impayé… » | (décision de Claude, option recommandée) |
| `cabinets-suite.md`, « Causes de la fin d'un lien » : « Le propriétaire du cabinet reçoit le message… » | (décision de Claude, option recommandée) |
| `cabinets-suite.md`, « Effets de la fin d'un lien » : « À la fin d'un lien, le dossier… » | (décision de Claude, option recommandée) |
| `cabinets-suite.md`, « Départ d'un cabinet » : « Un cabinet quitte PILIQI par « Quitter… » | (décision de Claude, option recommandée) |
| `cabinets-suite.md`, « Départ d'un cabinet » : « Verrous du départ : la naissance d'un… » | (décision de Claude, option recommandée) |
| `cabinets-suite.md`, « Départ d'un cabinet » : « Avant la confirmation, et dans l'e-mail qui… » | (décision de Claude, option recommandée, QW30-7) |
| `cabinets-suite.md`, « Départ d'un cabinet » : « Jusqu'à la date d'effet, les liens durent… » | (décision de Claude, option recommandée, QW30-7) |
| `cabinets-suite.md`, « Départ d'un cabinet » : « L'export complet porte la vigilance de chaque… » | (décision de Claude, option recommandée, QW30-8) |
| `cabinets-suite.md`, « Départ d'un cabinet » : « Dès la confirmation du départ, le propriétaire… » | (décision de Claude, option recommandée) |
| `cabinets-suite.md`, « Départ d'un cabinet » : « Après son effet, la société du cabinet… » | (décision de Claude, option recommandée) |
| `cabinets-suite.md`, « Tests » : « Chaque règle de ce fichier, et celles… » | (décision de Claude, option recommandée) |
| `cabinets.md` : 26 | (décision de l'éditeur) |
| `cabinets.md` : 26 | (décision de Claude, option recommandée, QW30-10) |
| `cabinets.md` : 31 | (voir plus bas, décision de Claude) |
| `cabinets.md` : 34 | (départ : décision de Claude, option recommandée) |
| `cabinets.md` : 43 | (décision de Claude, option recommandée) |
| `cabinets.md` : 44 | (décision de l'éditeur, précisée par Claude, option recommandée) |
| `cabinets.md` : 51 | (décision de l'éditeur, précisée par Claude, option recommandée) |
| `cabinets.md` : 71 | (décision de Claude, option recommandée) |
| `catalogue.md` : 75 | (décision de l'éditeur, précisée par Claude, option recommandée) |
| `comptabilite.md` : 17 | (exercice clos non remis : décision de Claude, option recommandée, QW30-12) |
| `conservation-et-effacements.md` : 52 | (ligne gardée et pièces de PILIQI : décision de Claude ; réception et départ d'un cabinet : décision de Claude, option recommandée) |
| `demandes-repetees.md` : 23 | (notes de la relation et du refus : décision de Claude, option recommandée) |
| `demandes-repetees.md` : 23 | (répartition et départ : décision de Claude, option recommandée) |
| `donnees-personnelles.md` : 49 | (cabinet qui part : décision de Claude, option recommandée, QW30-8) |
| `donnees-personnelles.md` : fin | (décision de l'éditeur) |
| `donnees-personnelles.md` : fin | (décision de Claude, option recommandée) |
| `echanges-cabinet-client.md` : 29 | (pièces jointes par ses comptes : décision de Claude, option recommandée, QW30-6 ; le reste : décision de Claude, option recommandée) |
| `equipe-du-cabinet.md` : 30 | (vigilance du premier contact : décision de Claude, option recommandée) |
| `equipe-du-cabinet.md` : 59 | (décision de l'éditeur) |
| `equipe-du-cabinet.md` : 59 | (décision de Claude, option recommandée) |
| `equipe-du-cabinet.md` : 59 | (décision de Claude, option recommandée, QW30-9) |
| `equipe-du-cabinet.md` : 60 | (invitation sans dossier : décision de Claude, option recommandée ; le reste : décision de l'éditeur) |
| `equipe-du-cabinet.md` : 61 | (deux états et équipe composée par le propriétaire : décision de l'éditeur ; le reste : décision de Claude, option recommandée) |
| `equipe-du-cabinet.md` : 65 | (fiche client : décision de Claude, option recommandée ; « Facturer » : décision de Claude ; aucune fiche ni facture sans dossier lié : décision de l'éditeur) |
| `equipe-du-cabinet.md` : 69 | (signature du client et lettre papier : décision de Claude, option recommandée) |
| `equipe-du-cabinet.md` : 72 | (décision de l'éditeur) |
| `equipe-du-cabinet.md` : 72 | (décision de Claude, option recommandée) |
| `facture-electronique.md` : 28 | (décision de l'éditeur) |
| `isolation-cabinets.md` : 39 | (décision de Claude, option recommandée, QW30-10) |
| `isolation-cabinets.md` : 40 | (décision de Claude, option recommandée) |
| `isolation-cabinets.md` : 44 | (décision de Claude, option recommandée ; instant de la naissance : décision de Claude) |
| `isolation-cabinets.md` : 77 | (causes qui touchent sa société : décision de Claude, option recommandée) |
| `isolation-cabinets.md` : 77 | (décision de Claude, option recommandée) |
| `isolation-cabinets.md` : 78 | (décision de Claude, option recommandée, QW30-6 pour les pièces jointes de la société) |
| `isolation-cabinets.md` : 81 | (départ et client prévenu : décision de Claude, option recommandée ; instants à la naissance d'un lien nouveau : décision de Claude) |
| `isolation-et-lectures.md` : 51 | (décision de Claude, option recommandée ; instant de la naissance : décision de Claude) |
| `missions-du-cabinet.md` : 46 | (décision de Claude ; ce que tient son dossier et son rattachement : décision de Claude, option recommandée, QW30-9) |
| `production-comptable-du-cabinet.md` : 27 | (source des lignes : décision de Claude, option recommandée) |
| `production-comptable-du-cabinet.md` : 27 | (libellés masqués : décision de Claude, option recommandée, QW30-13) |
| `production-comptable-du-cabinet.md` : 30 | (décision de Claude, option recommandée) |
| `production-comptable-du-cabinet.md` : fin | (aucune facture après la fin du lien : décision de l'éditeur ; départ ou révocation du cabinet : décision de Claude, option recommandée, QW30-7 ; le reste : décision de Claude, option recommandée) |
| `tableau-de-bord.md` : 50 | (dossier au lien terminé : décision de Claude, option recommandée) |
| `tables-de-la-base-suite.md`, « Cabinet : seulement ses clients liés » : « Fiche client : elle porte `societe_id`, `type_societe`… » | (décision de Claude, option recommandée) |
| `tables-de-la-base-suite.md`, « Cabinet : seulement ses clients liés » : « Garde « client lié » : dans… » | (décision de Claude, option recommandée) |
| `tables-de-la-base-suite.md`, « Cabinet : seulement ses clients liés » : « Dossier au lien terminé : un déclencheur… » | (décision de Claude, option recommandée ; dossier d'un lien du départ : décision de Claude) |
| `tables-de-la-base-suite.md`, « Cabinet : seulement ses clients liés » : « Dossiers du cabinet : une contrainte de… » | (décision de Claude, option recommandée) |
| `tables-de-la-base-suite.md`, « Cabinet : seulement ses clients liés » : « Verrous d'un dossier : un geste qui… » | (décision de Claude) |
| `tables-de-la-base-suite.md`, « Cabinet : seulement ses clients liés » : « Relations d'un dossier : une table du… » | (décision de Claude, option recommandée) |
| `tables-de-la-base-suite.md`, « Cabinet : seulement ses clients liés » : « Le SIREN d'un dossier lié suit celui… » | (décision de Claude, option recommandée) |
| `tables-de-la-base-suite.md`, « Cabinet : seulement ses clients liés » : « Invitations et demandes de lien du cabinet… » | (décision de Claude, option recommandée) |
| `tables-de-la-base-suite.md`, « Cabinet : seulement ses clients liés » : « Foyer fiscal d'un dirigeant : il se… » | (décision de Claude, option recommandée, QW30-9) |
| `tables-de-la-base-suite.md`, « Cabinet : seulement ses clients liés » : « Répartition d'une provision non imputée à la… » | (décision de Claude, option recommandée) |
| `tables-de-la-base-suite.md`, « Cabinet : seulement ses clients liés » : « Lectures de la fin du lien, chacune… » | (décision de Claude, option recommandée) |
| `tables-de-la-base-suite.md`, « Cabinet : seulement ses clients liés » : « Liste de « Quitter PILIQI » :… » | (décision de Claude, option recommandée) |
| `tables-de-la-base-suite.md`, « Cabinet : seulement ses clients liés » : « `app:verifier-isolation` contrôle chacune de ces clés, contraintes… » | (décision de Claude, option recommandée) |
| `tables-de-la-base-suite.md`, « Cabinet : seulement ses clients liés » : « Instants du départ d'un cabinet : la… » | (décision de Claude) |

## Les questions

Huit questions nouvelles (QW30-6 à QW30-13) et trois questions de la critique du cabinet (E1, E3 et E4) restent ouvertes. Chacune a l'option que les règles appliquent en attendant votre réponse, marquée « (décision de Claude, option recommandée) ». La fusion a précisé l'option a de QW30-8 : faute de fin de la relation notée, la date de la fin du lien tient lieu de fin pour l'effacement de la vigilance par PILIQI. Le tour 1 ajoute QW30-11 à QW30-13, précise QW30-7, QW30-8 et E4, et ajoute à QW30-10 une option b qui exige l'identification du client.

Le tableau dit quelles entrées appliquent chaque question ; le texte qui suit est celui de `questions-lot2.md`.

| Question | Entrées qui l'appliquent ou la citent |
|---|---|
| QW30-6 | `echanges-cabinet-client.md` l. 29, `isolation-cabinets.md` l. 78, `place-des-documents.md` l. 14 |
| QW30-7 | `cabinets-suite.md` (nouveau), `isolation-cabinets.md` l. 40, `production-comptable-du-cabinet.md` fin |
| QW30-8 | `cabinets-suite.md` (nouveau), `conservation-et-effacements.md` l. 34, `donnees-personnelles.md` l. 49, `equipe-du-cabinet.md` l. 76 |
| QW30-9 | `demandes-repetees.md` l. 27, `equipe-du-cabinet.md` l. 59, `isolation-cabinets.md` l. 54, `missions-du-cabinet.md` l. 46, `tables-de-la-base-suite.md` (nouveau) |
| QW30-10 | `cabinets-suite.md` (nouveau), `cabinets.md` l. 26, `isolation-cabinets.md` l. 39 |
| QW30-11 | `cabinets-suite.md` (nouveau) |
| QW30-12 | `cabinets-suite.md` (nouveau), `comptabilite.md` l. 17 |
| QW30-13 | `production-comptable-du-cabinet.md` l. 27 |
| E1 | `cabinets-suite.md` (nouveau), `cabinets.md` l. 71, `documents-de-vente.md` l. 109, `equipe-du-cabinet.md` l. 72, `paiements-et-avoirs.md` l. 48, `production-comptable-du-cabinet.md` fin, `production-comptable-du-cabinet.md` l. 28, `production-comptable-du-cabinet.md` l. 30, `tables-de-la-base-suite.md` (nouveau) |
| E3 | `demandes-repetees.md` l. 26, `emails-audit-fichiers.md` l. 86, `equipe-du-cabinet.md` l. 69, `production-comptable-du-cabinet.md` l. 28 |
| E4 | `abonnements.md` l. 78, `cabinets-suite.md` (nouveau), `cabinets.md` l. 34, `conservation-et-effacements.md` l. 52, `donnees-personnelles.md` l. 49, `isolation-cabinets.md` l. 81 |

Huit questions nouvelles restent ouvertes pour le lot 2 (QW30-6 à QW30-13). Chacune a son option a, recommandée, que les propositions appliquent en attendant la réponse, marquée « (décision de Claude, option recommandée) ». Les questions E1, E3 et E4 de la critique du cabinet restent posées, avec ce que les propositions écrivent en attendant ; E2 appartient au lot 1.

### QW30-6 · Les pièces jointes de la société dans la copie des échanges remise à la fin du lien

**Le fait.** À la fin d'un lien, la société reçoit une copie figée de ses échanges avec le cabinet (messages, demandes de documents, questions du dossier). Les règles disent qu'elle porte les pièces que le cabinet lui avait jointes. Elles ne disent rien des pièces que les comptes de la société avaient elles-mêmes jointes : rangées dans les tables du cabinet, elles ne lui seraient plus lisibles après la fin du lien. Au lot 1, QW30-2 compte ces pièces dans la place de la société, par leur ligne d'envoi, et renvoie au lot 2 la question de leur copie.

**Options.**

- **a) (recommandée)** La copie porte aussi les pièces que les comptes de la société avaient jointes. La copie entière est un document copié par PILIQI et ne compte jamais dans la place ; les pièces de la société restent comptées par leur ligne d'envoi jusqu'à leur effacement, à dix ans, comme le dit QW30-2. La société garde ainsi tout ce qu'elle a échangé, sans payer deux fois la même place.
- **b)** La copie ne porte que les pièces du cabinet, comme aujourd'hui. La société perd l'accès aux pièces qu'elle a jointes elle-même, alors qu'elle les a payées dans sa place.
- **c)** La copie porte les pièces de la société et compte dans sa place, à la place de leurs lignes d'envoi. Le compte de la place change alors à la fin de chaque lien, sans geste de la société, ce que les règles de la place évitent partout ailleurs.

### QW30-7 · Ce qui reste à régler quand un cabinet quitte PILIQI

**Le fait.** Un cabinet quitte PILIQI par « Quitter PILIQI » (question E4). À ce moment, il peut lui rester des provisions non imputées, des crédits de clients, des factures d'honoraires encore dues, des invitations ou des demandes ouvertes. Après le départ, sa société passe en lecture seule, comme une société résiliée : il ne peut plus noter de remboursement ni de paiement dans PILIQI.

**Options.**

- **a) (recommandée)** Avant la confirmation, la fenêtre de « Quitter PILIQI » liste ces éléments, sans bloquer le départ, et l'e-mail qui confirme le départ les redit, avec ce fait : le paiement d'une facture encore due après la date d'effet ne se note plus dans PILIQI, et son encaissement se déclare hors de PILIQI. Dès la confirmation, chaque client est prévenu de la date d'effet ; il l'est de nouveau si le départ s'annule, puis au jour d'effet. Jusqu'à la date d'effet, qu'il choisit, ses liens durent : il règle ces éléments par les gestes ordinaires (facture qui impute une provision, avoir d'acompte, crédit imputé ou remboursement noté). Ce qui reste au jour du départ se règle hors de PILIQI, sans note dans PILIQI, tant que sa société est en lecture seule ; après le départ, tout se lit encore, en lecture seule, jusqu'à « Effacer maintenant » ou la fin de la conservation légale.
- **b)** Refuser le départ tant qu'il reste une provision, un crédit ou une facture due. Le cabinet ne pourrait pas partir tant qu'un client ne paie pas une facture, ce qui le retiendrait dans PILIQI contre son gré, sans rien gagner pour le client.
- **c)** Ne rien dire. Le cabinet risque d'oublier une provision ou un crédit à régler, et le client n'a plus rien dans PILIQI qui la rappelle.

### QW30-8 · La vigilance des dossiers quand un cabinet quitte PILIQI

**Le fait.** Le cabinet doit garder cinq ans, après la fin de la relation avec chaque client ou le refus de la mission, les documents de son identification et de sa vigilance (Code monétaire et financier, L. 561-12, à relire sur sa source officielle avant le lot qui le code). Dans PILIQI, ils sont rangés dans le dossier de chaque client. Quand le cabinet quitte PILIQI, il peut demander « Effacer maintenant » après l'export complet (« Données personnelles », « Départ »).

**Options.**

- **a) (recommandée)** L'export complet du départ porte la vigilance de chaque dossier, avec ses dates ; la confirmation de « Effacer maintenant » dit au cabinet qu'il garde lui-même ces documents cinq ans. PILIQI n'efface la vigilance qu'à la demande du cabinet, après la remise de l'export, ou à son terme, relation par relation : un client parti puis revenu a une relation par lien, et seule s'efface la vigilance d'une relation finie depuis cinq ans. Comme la société du cabinet passe en lecture seule au jour du départ, personne ne peut plus y noter la fin de la relation : pour l'effacement par PILIQI, la date où le lien prend fin en tient lieu, de même à la révocation du cabinet, le cabinet gardant lui-même son export cinq ans après la fin réelle de la relation.
- **b)** Refuser « Effacer maintenant » tant qu'une vigilance n'a pas atteint ses cinq ans. PILIQI garderait alors pour le cabinet, contre son gré, des données qu'il a le droit de reprendre et de garder lui-même.
- **c)** Effacer la vigilance avec le reste, sans rien dire. Le cabinet pourrait perdre des documents qu'il doit garder.

### QW30-9 · Le foyer fiscal d'un dirigeant

**Le fait.** Le cabinet peut tenir dans PILIQI le foyer fiscal d'un dirigeant : ses pièces, ses notes et ses échéances, la lettre de mission et les honoraires de cette mission restant hors de PILIQI. Le dirigeant est une personne privée, qui n'est pas une société sur PILIQI. Votre décision : le cabinet ne travaille dans PILIQI qu'avec ses clients déjà sur PILIQI.

**Options.**

- **a) (recommandée)** Le foyer se rattache au dossier d'un client lié dont il est le dirigeant ; il suit le lien de ce dossier et passe en lecture seule quand ce lien prend fin ; il n'a ni fiche ni facture. Le cabinet garde, pour la société cliente, le suivi personnel de son dirigeant, qui sert souvent la même mission (rémunération, dividendes), sans aucun client hors de PILIQI.
- **b)** Retirer le foyer fiscal de PILIQI : le cabinet le tient entièrement hors de PILIQI.

### QW30-10 · Facturer un client lié avant que sa lettre de mission soit signée dans PILIQI

**Le fait.** Un client lié peut ne pas avoir encore signé sa lettre de mission dans PILIQI, par exemple quand sa lettre papier attend la nouvelle signature (question E3). Les règles laissent le cabinet facturer des débours « que le client ait ou non une lettre de mission », alors que la fiche client de l'établissement du cabinet se créait depuis la lettre de mission. Deux textes touchent ce point, à relire sur leur source officielle avant le lot qui le code (W30-9) : le décret n° 2012-432, art. 151, demande un contrat écrit (la lettre de mission) ; le Code monétaire et financier, L. 561-5, demande l'identification du client avant d'entrer en relation d'affaires.

**Options.**

- **a) (recommandée)** Tout dossier lié peut avoir sa fiche client, créée depuis le dossier, et recevoir une facture tapée à la main (débours, travail ponctuel), sans lettre signée dans PILIQI ; seuls « Honoraires à facturer » et la provision demandent la lettre signée dans PILIQI. La lettre de mission est un contrat qui peut exister hors de PILIQI, et rien ne justifie d'empêcher la facture d'un client lié. Cette option laisse facturer un client lié dont l'identification n'est pas encore notée dans PILIQI : le cabinet en répond, l'identification pouvant être faite hors de PILIQI puis déposée dans le dossier.
- **b)** La fiche et la facture tapée restent permises sans lettre signée dans PILIQI, mais seulement une fois l'identification du client et son niveau de risque enregistrés dans le dossier. PILIQI s'assure alors qu'aucune facture ne part avant l'identification ; un débours urgent attend cet enregistrement.
- **c)** Ni fiche ni facture avant la lettre signée dans PILIQI : le cabinet facture hors de PILIQI le travail d'avant cette signature.

### QW30-11 · L'invitation d'un SIREN qui s'inscrit lui-même avant de l'accepter

**Le fait.** Un cabinet invite le SIREN d'une entreprise qui n'est pas inscrite. Avant d'accepter l'invitation, l'entreprise s'inscrit elle-même par la page publique : sa société prend le SIREN dès sa création, avant sa validation. Vos règles disent que seul l'envoi d'une invitation par « Inviter un client » apprend au cabinet que le SIREN est inscrit, et les règles d'aujourd'hui rendent caduques les invitations ouvertes des cabinets pour un SIREN désormais inscrit. La critique de la partie cabinet proposait d'en faire une demande de rattachement.

**Options.**

- **a) (recommandée, écrite en attendant)** L'invitation devient caduque à la création de la société qui prend le SIREN, avant sa validation, et le cabinet la voit « Close », sans la raison. S'il invite de nouveau ce SIREN par « Inviter un client », il apprend alors l'inscription et l'invitation devient une demande de rattachement, adressée au propriétaire de la société. Cela suit votre décision : le cabinet n'apprend l'inscription qu'à l'envoi.
- **b)** L'invitation devient d'elle-même une demande de rattachement, adressée à la société qui a pris le SIREN, sans les établissements choisis par le cabinet. Le cabinet n'a rien à renvoyer, mais il apprend l'inscription sans avoir rien envoyé, ce qui change votre décision. Il faudrait aussi une écriture nouvelle hors de la société (l'identifiant de l'invitation et la société qui la reçoit, écrits depuis le contexte de la société), montrer au cabinet sa ligne inchangée jusqu'à la réponse, et les tests de la conversion, de l'isolation et de la concurrence avec le retrait de l'invitation.

### QW30-12 · Le FEC et les comptes d'un exercice clos que le cabinet n'a pas encore remis à la fin du lien

**Le fait.** En « Tenue par mon cabinet », le cabinet remet à la société le FEC et les comptes annuels de chaque exercice. Si le lien prend fin après la clôture d'un exercice et avant cette remise, le dossier passe « au lien terminé », en lecture seule : il ne remet plus rien dans PILIQI. Le décret n° 2012-432, art. 156, demande au cabinet qui interrompt sa mission de s'efforcer de ne pas porter préjudice au client.

**Options.**

- **a) (recommandée, écrite en attendant)** Le cabinet remet ce FEC et ces comptes au client hors de PILIQI. Le dossier reste en lecture seule, et le cabinet ne travaille dans PILIQI qu'avec ses clients liés. La confirmation de la fin du lien dit seulement ce que chacun garde, dont les livrables déjà remis, sans rien promettre d'autre ; le message du départ dit seulement, en plus, que ce que le cabinet n'a pas encore remis se règle avec lui hors de PILIQI, sans rien promettre en son nom.
- **b)** Permettre « Remettre au client » après la fin du lien, pour les livrables d'un exercice clos avant cette fin. Le client garde tout dans PILIQI, mais le cabinet écrirait chez une société qui n'est plus son client, ce qui change votre décision et demande une écriture nouvelle hors de son cabinet, avec ses tests d'isolation.
- **c)** La confirmation de la fin du lien dit aussi que le cabinet transmet hors de PILIQI ce qu'il n'a pas encore remis. Le client sait à qui s'adresser, mais PILIQI promettrait, au nom du cabinet, une remise que le cabinet peut retenir faute de paiement de ses honoraires, le décret n° 2012-432, art. 168, lui demandant d'en informer d'abord le président du conseil régional de l'ordre : elle n'est donc pas écrite en attendant votre réponse.

### QW30-13 · Les noms de ceux qui paient, dans « Recettes et dépenses » d'un dossier au régime de la déclaration contrôlée

**Le fait.** « Recettes et dépenses » classe les lignes de banque d'un professionnel libéral, par le partage de sa banque ou par un relevé importé dans le dossier. Les règles disent que PILIQI n'y reçoit jamais l'identité d'un patient ni d'un client du professionnel. Le lot ajoute le relevé importé, quand le client ne partage pas sa banque. Or le libellé d'un virement reçu, importé ou partagé, porte souvent le nom de celui qui paie.

**Options.**

- **a) (recommandée, écrite en attendant)** Les libellés des crédits se masquent : dès l'import pour un relevé importé, à l'affichage pour le partage de la banque. Seuls restent leur date, leur montant et leur mode. Le secret dû aux patients est gardé ; le classement des recettes se fait sur la date, le montant et le mode.
- **b)** Garder les libellés et retirer la phrase. Le classement est plus facile, mais PILIQI montre au cabinet le nom de ceux qui paient, souvent des patients.

### E1 · Les honoraires après la fin du lien

**Le fait.** Votre décision : aucune facture hors des clients liés. À la fin d'un lien, le cabinet peut avoir fait un travail qu'il n'a pas encore facturé, et une provision qu'il n'a pas encore imputée.

**La conséquence.** Sans facture après la fin du lien, cette provision ne peut plus s'imputer sur une facture de PILIQI. Or la loi n'oblige à rendre que ce qui n'est pas dû (Code civil, art. 1302) : une partie de la provision peut payer un travail fait avant la fin. Rendre toute la provision ferait rendre au cabinet une somme qui lui est due, ou noter un remboursement qui n'a pas eu lieu.

**Ce que les propositions écrivent en attendant votre réponse.** Aucune facture après la fin du lien. Le cabinet note, avec la date, comment se répartit la provision non imputée :
- la part qu'il rend se constate par un avoir d'acompte, dont le crédit s'impute sur les factures encore dues ou se rembourse, le remboursement noté ;
- la part qu'il garde pour le travail d'avant la fin reste sur sa facture ou son reçu d'acompte, et la facture qu'il tient hors de PILIQI la déduit.

Son « À faire » se ferme quand tout est noté et le crédit soldé. Les factures déjà émises restent corrigeables par avoir, payables et relançables.

**Options.**

- **a)** Permettre une seule dernière facture, après la fin du lien, des honoraires dus pour la période et le travail d'avant la fin, qui impute la provision ; aucune autre facture ni provision ensuite. C'était l'option a de la critique ; elle n'est pas écrite, parce qu'elle change votre décision.
- **b) (écrite en attendant)** La version stricte ci-dessus : le cabinet facture ce travail hors de PILIQI, en déduisant la part de la provision qu'il garde.

### E3 · Un client qui arrive avec une lettre de mission papier

**Le fait.** Un cabinet qui arrive dans PILIQI avec ses clients a souvent une lettre de mission signée sur papier. Les règles permettaient de la déposer comme « Signée hors de PILIQI », pour un client qui n'était pas sur PILIQI ; ce client n'existe plus.

**Options.**

- **a) (recommandée, écrite en attendant)** Le client lié signe de nouveau sa lettre dans « Mon cabinet » ; l'ancienne lettre papier se dépose comme pièce du dossier, avec sa date, sans valoir signature ; aucun honoraire ne se propose avant cette signature.
- **b)** L'ancienne lettre papier, déposée, vaut signature pour un client lié. Les honoraires se proposeraient alors sur un document que le client n'a jamais vu dans PILIQI, et deux sortes de lettres signées coexisteraient.

### E4 · Comment un cabinet quitte PILIQI

**Le fait.** Un cabinet n'a plus de prix ni de moyen de paiement : « Résilier » ne veut plus rien dire pour lui. La règle disait aussi que sa résiliation suspendait seulement l'accès, ses liens restant.

**Options.**

- **a) (recommandée, écrite en attendant)** Une ligne d'abonnement sans prix ; un geste « Quitter PILIQI », avec les gardes de la résiliation (propriétaire seul, double authentification redemandée, nom du cabinet retapé) et l'export complet ; chaque client prévenu dès la confirmation, avec la date d'effet, et de nouveau si le départ s'annule ; au jour où le départ prend effet, tous ses liens finissent, chaque client prévenu dans son « À faire » et par e-mail ; l'encaissement d'une facture encore due après cette date se déclare hors de PILIQI.
- **b)** Garder « Résilier » et laisser ses liens en lecture. Les clients garderaient un lien avec un cabinet qui n'a plus accès à rien, jusqu'à ce qu'ils y mettent fin eux-mêmes, et rien ne les en préviendrait.

## Écrans, tables et tests que ces règles demanderont

Rien n'est dessiné ici. Chaque écran nouveau ou changé attend son image acceptée par l'éditeur avant d'être codé (protocole n° 8 ; ligne de fin de `nouveau-piliqi.md`). Chaque geste a son test en navigateur (protocole n° 3). Les pages de la maquette sont nommées d'après `releve-ecrans-cabinet.md` ; là où ce relevé et `decisions-de-claude.md` diffèrent, les décisions priment.

### Écrans

**Espace du cabinet : invitations et naissance du dossier**

- Le menu de l'espace du cabinet perd « Nouveau dossier » ; la page de gestion du propriétaire « Invitations et demandes » porte « Inviter un client » (`ecrans.md` l. 100).
- La fenêtre « Inviter un client », ouverte depuis la liste, sans dossier : SIREN, adresse e-mail, établissement de facturation (proposé d'office quand le cabinet n'en a qu'un), établissements et activités choisis dans la liste lue au seul répertoire Sirene, mot de passe redemandé ; la même fenêtre que le SIREN soit inscrit ou non ; son aide (une invitation refusée, retirée ou expirée ne laisse aucun dossier ; la vigilance faite reste au cabinet, cinq ans) ; le refus « Ce SIREN ne peut pas être invité par votre cabinet. » pour un SIREN de cabinet.
- La liste des invitations et demandes : ouvertes, « En attente », « Close », sans dossier ; retirer une invitation, accepter ou refuser une demande ; la vue d'un membre, sans ces gestes.
- La fenêtre d'acceptation d'une demande de la société, avec le choix de l'établissement de facturation.
- Le dossier qui naît d'un lien : vide, équipe à composer, vigilance du premier contact à enregistrer avec sa date réelle, lettre de mission à signer ; le dossier relié d'un ancien client, avec son historique, son équipe à recomposer et son identification à refaire.
- L'accueil et la liste d'un cabinet sans aucun client lié, état vide qui mène à « Inviter un client ».
- « Recettes et dépenses » d'un dossier au régime de la déclaration contrôlée : les crédits sans libellé, du relevé importé comme du partage de la banque.
- Le foyer fiscal : sa création depuis le dossier d'un client lié, le changement de son dossier de rattachement par le propriétaire, sa lecture seule à la fin du lien.

**Établissement du cabinet et honoraires**

- « Nouveau client » n'offre que « Depuis un dossier » (ni saisie à la main, ni import) ; la fiche d'un client lié n'a aucun champ d'identité à modifier, seulement « Reprendre l'identité du dossier » ; l'import n'y prend que des services ; le choix du client d'une facture ne propose que les fiches des dossiers liés.
- Le refus de la garde « client lié » : « Seul un client lié à votre cabinet a une fiche et des factures ici. », toujours le même pour un motif qui tient au client ; au cabinet qui n'est pas actif ou pas vérifié, son propre état.
- « Honoraires à facturer » : seuls les dossiers liés dont la lettre est signée des deux côtés dans PILIQI ; les lignes d'un dossier au lien terminé passées « Close ».
- La facture d'un client au lien terminé : avoir, paiement noté, lien de paiement et relance permis ; « Nouvelle facture » et l'émission d'un brouillon refusées avec leur alerte, le brouillon se supprimant seulement.
- La fenêtre de la répartition d'une provision non imputée, depuis sa facture ou son reçu d'acompte : part rendue, part gardée, leur somme égale au reste ; puis l'avoir d'acompte de la part rendue, l'imputation ou le remboursement noté du crédit.
- Le dépôt de l'ancienne lettre de mission papier comme pièce du dossier, avec sa date, sans valoir signature ; la lettre à signer de nouveau dans « Mon cabinet ».
- L'onglet « Mission » du dossier : les factures de toutes les fiches du dossier, dans chaque établissement de facturation qu'il a eu.

**Fin du lien**

- Le dossier au lien terminé : bandeau « Lien terminé » (jamais « Client non lié »), lecture seule selon les rôles, gestes refusés (production, échéance, honoraires, facture, provision, dépôt, question, lettre de mission, changement d'établissement) ; les onglets qui n'ont pas encore de dessin (Fiche, Pièces, Charges, Banque, Contrôles, Mission, Conseil et IS).
- La note du refus de la mission, par le propriétaire ou le signataire, qui met fin au lien.
- L'« À faire » du propriétaire du cabinet : la fin de la relation en deux choix (« La relation a pris fin le JJ/MM/AAAA », « La relation continue hors de PILIQI ») ; et son rappel de chaque année quand la relation continue hors de PILIQI ; « [Client] : [montant] de provision ou de crédit reste à régler depuis la fin du lien. »
- Les deux messages au cabinet : « à l'initiative du client », et « Le lien avec [dénomination] (SIREN [SIREN]) a pris fin le JJ/MM/AAAA. » (révocation, résolution, fin par l'éditeur, clôture de l'inscription).
- Ce que voit le cabinet d'un client suspendu (bandeau, lien qui dure) et d'un client résilié ou qui a retiré « Votre comptable » (dossier au lien terminé).

**Départ d'un cabinet**

- « Quitter PILIQI » sur la page « Abonnement » du cabinet, à la place de « Résilier » : jour d'effet, double authentification, nom du cabinet retapé, liste de ce qui reste à régler (provisions non imputées, crédits, factures encore dues, invitations et demandes ouvertes), annulation jusqu'à la date d'effet, l'encaissement d'une facture encore due après cette date à déclarer hors de PILIQI ; l'e-mail qui confirme le départ, avec la même liste.
- L'avis du départ dans l'« À faire » de chaque client et son e-mail, à la confirmation (« Votre cabinet [dénomination] quitte PILIQI le JJ/MM/AAAA… »), à l'annulation et au jour d'effet (« Votre cabinet [dénomination] a quitté PILIQI… »), et à la naissance d'un lien après la confirmation ; la date du départ sur la page de l'invitation, la page de rattachement, la fenêtre où une société ajoute « Votre comptable », la fiche du cabinet choisi dans la page où une société désigne elle-même un cabinet et la fenêtre où le cabinet accepte une demande.
- Après le départ : « Résiliée · conservation légale » ; « Effacer maintenant » ouvert seulement quand chaque client a reçu sa copie de fin de lien, sa confirmation rappelant que le cabinet garde lui-même la vigilance cinq ans.

**Côté société**

- La page de l'invitation : le texte d'information au-dessus du bouton (gratuité du cabinet hors la commission de ses paiements en ligne, abonnement qui permet au cabinet de suivre le dossier sans frais pour lui, « Votre comptable » à son prix, refus possible, compte et données gardés), chaque prix lu au moment de l'affichage.
- La copie des échanges à la fin du lien, avec les pièces que ses comptes y avaient jointes.

**Pages de la maquette à retirer ou à récrire** (relevé des écrans du cabinet, groupes (a) à (d))

- À retirer : la fenêtre « Nouveau dossier » (R13.3) ; le dossier qui « reste non lié » après le refus d'une demande (N13.1) ; la demande de lien refusée sur un dossier non lié (N16.1) ; la lettre de mission signée hors de PILIQI (N17.6, R17.4) ; pour le cabinet, les fenêtres « changer votre formule » et « passer à l'année » (N24.1).
- À récrire : la fenêtre de résiliation du cabinet en « Quitter PILIQI » (N24.1) ; la liste des dossiers sans compteur « Non liés » ; la mise en place du dossier, qui commence à l'acceptation (F9.4, R9.4) ; le dossier juste après l'acceptation (N13.1) ; le retrait d'une invitation (N13.3, N24.1) ; « Honoraires à facturer » sans la ligne du dossier non lié (N17.5) ; le menu de l'établissement du cabinet (REF-13) et son panneau (N26.1), sans « Nouveau devis » ; l'en-tête « Lien terminé » des onglets du dossier au lien terminé (R18.1, F26.22).
- À garder : les écrans du dossier au lien terminé déjà en lecture seule et la fin du lien vue par la société (groupe (d)).

### Tables et base

- **Fiche client d'un établissement du cabinet** (`clients`) : `societe_id`, `type_societe`, `dossier_id` ; clé (societe_id, type_societe) vers l'unicité (id, type) de `societes` ; clé composée (societe_id, dossier_id) vers `dossiers_cabinet` (societe_id, id) ; contrainte nommée « (type_societe = 'cabinet') = (dossier_id IS NOT NULL) » ; unicité (etablissement_id, dossier_id) ; déclencheur nommé qui refuse tout changement de `dossier_id` et un SIREN différent de celui du dossier ; pas de client comptoir dans un établissement du cabinet ; la référence jamais montrée, uuid seulement à l'écran.
- **Garde « client lié »** : déclencheur nommé sur les fiches, les factures, les factures d'acompte et les reçus d'acompte d'un établissement du cabinet, à leur naissance et à leur émission, qui exige la ligne du lien actif, rendue verrouillée en partage par la fonction de verrou du lien `verrouiller_lien_actif` (aucune ligne rendue vaut refus ; la fin du lien la verrouille en écriture) ; il laisse passer l'avoir (avoir d'acompte compris), le paiement, le lien de paiement, la relance, l'imputation et le remboursement noté d'un crédit, et la note de la répartition.
- **`dossiers_cabinet`** : deux états seulement, « lié » et « au lien terminé » (contrainte nommée ; les états `non_lie` et `invitation_en_cours` du cahier disparaissent) ; unicité (societe_id, siren) ; `lien_id` et `client_societe_id` jamais nuls, clé (societe_id, lien_id, client_societe_id) vers `liens_cabinet` (cabinet_id, id, societe_id) ; établissement de facturation exigé dès la naissance, par (societe_id, etablissement_id) ; historique des établissements de facturation en ajout seul ; colonne du montant à régler depuis la fin du lien, en centimes, positive ou nulle, limitée pour un dossier lié à ses parts rendues notées qui attendent leur avoir d'acompte, comptée dans les seuls établissements qui ne sont pas fermés, posée par la fin du lien, quelle qu'en soit la cause, au montant relu dans les documents, sans l'y ajouter, changée par incrément par les autres gestes (fermeture et réouverture d'un établissement comprises), recalculée à la levée d'une suspension et à la réactivation du cabinet, jamais mise à zéro au départ ni à la révocation, chaque geste verrouillant le dossier en écriture avant d'en lire l'état, contrôlée chaque nuit sauf tant que la société du cabinet est en lecture seule, avec l'index partiel (societe_id) de ses seules lignes non nulles ; index (societe_id, lien_id), qui trouve le dossier du lien actif d'une société, lu sur l'index unique partiel de la table des liens, pour la recopie du SIREN corrigé.
- **Dossier au lien terminé** : déclencheur nommé qui refuse toute écriture dans les tables de production du dossier et de son foyer fiscal, hors la note de la fin de la relation ou du refus de la mission, le passage « Close » de ses lignes d'« Honoraires à facturer » dans la transaction de la fin du lien, le figement de ses mois, la tenue du montant à régler, sa reliaison à un nouveau lien, le rattachement du foyer à un autre dossier lié, l'effacement que demande « Effacer maintenant » et les effacements à leur terme ; il refuse de même ces écritures, avec les mêmes exceptions, hors celles d'un compte de la société cliente, pour un dossier encore lié dont le lien est né avant le dernier passage « Résiliée » de la société du cabinet, d'après l'instant de la naissance de ce lien que le dossier recopie.
- **Relations d'un dossier** (table nouvelle, du cabinet) : une ligne par lien, née sans date de fin, unique par (societe_id, lien_id) ; une seule issue : la fin notée, « continue hors de PILIQI » avec la date du choix, le refus de la mission ou « reprise par la nouvelle relation » à la reliaison ; chaque pièce de la vigilance porte sa relation ; index partiels de l'« À faire » de la fin de la relation et de son rappel de chaque année.
- **`honoraires_a_facturer`** : aucune règle n'écrit la liste des états d'une ligne ; le cahier la tient (`2-base-de-donnees/honoraires_a_facturer.md` : `a_emettre`, `emise`, `mise_de_cote`, contrainte `honoraires_a_facturer_etat_connu`). Cette contrainte et celles qui en dépendent (motif, ligne traitée) recevront l'état « Close », écrit seulement dans la transaction de la fin du lien ; le déclencheur du cahier perd « ou par le client hors de PILIQI » et refuse toute ligne nouvelle après la fin du lien.
- **`invitations_cabinet`** et ses établissements : adresse e-mail de l'invitation, établissement de facturation choisi (clé composée vers un établissement du cabinet), établissements et activités choisis au répertoire Sirene ; plus de `dossier_id` ni de téléphone ; index (societe_id, etat, expire_le) ; au plus une invitation ouverte par (cabinet, SIREN), index unique partiel.
- **`foyers_fiscaux`** : clé composée (societe_id, dossier_id) vers le dossier d'un client lié, jamais nulle ; déclencheur nommé qui refuse sa naissance sur un dossier au lien terminé ou son passage vers lui.
- **Répartition d'une provision non imputée** (table nouvelle, de niveau Établissement du cabinet, en ajout seul, `SELECT` et `INSERT` seulement, `BelongsToEtablissement`, avec RLS et `app:verifier-isolation`) : une ligne par acompte, clé composée (etablissement_id, acompte_id), unicité (etablissement_id, acompte_id) ; part rendue et part gardée en centimes, chacune positive ou nulle ; date et auteur ; la note recopie sa date et la part gardée sur l'acompte, colonnes de suivi non figées ; déclencheur nommé qui la refuse quand le lien n'a pas pris fin, quand la société du cabinet ou l'établissement de l'acompte est en lecture seule, quand l'acompte a encore un reste dû, ou quand la somme des parts n'est pas le reste non imputé, relu sous verrou.
- **Index des lectures de la fin du lien et du départ** : index partiel (etablissement_id, client_id) des acomptes dont le reste non imputé dépasse la part gardée notée ; index partiel (etablissement_id, client_id) des factures au reste dû non nul ; crédits lus dans `totaux_avoirs_ouverts`.
- **Colonnes `dossier_id` retirées** (relevé du cahier) de `dsn_societe`, `reglages_missions_societe`, `totaux_paie_mois`, `associes`, `decisions_associes` et `distributions` : la paie et la vie sociale vivent toujours dans la société cliente ; `etablissement_id` y devient obligatoire là où le relevé le dit ; `pieces_dossier.origine` perd `plateforme_agreee`.
- **Vigilance** : son effacement, relation par relation, par une seule fonction, filtrée par cabinet, cinq ans après la fin de la relation notée ou le refus de la mission, ou, au départ et à la révocation du cabinet, après la date de la fin du lien quand rien n'est noté.
- **Journaux et jetons** : la note de la fin de la relation, le choix « continue hors de PILIQI » et la note du refus de la mission, au seul journal du cabinet ; la note de la répartition, « Quitter PILIQI » et son annulation, la création d'un foyer depuis le dossier d'un client lié et le changement de son dossier de rattachement, le dépôt d'une ancienne lettre papier ; la naissance d'un dossier protégée par l'unicité (societe_id, siren), dans la transaction du lien.
- **Verrous du départ** : la naissance d'un lien verrouille en partage la société du cabinet, après la société cliente, et relit qu'il est actif et la date d'un départ confirmé qui n'a pas encore pris effet, un cabinet dont le départ a pris effet n'étant plus actif, même avant que la tâche passe sa société « Résiliée », jusqu'à sa réactivation ; « Quitter PILIQI », son annulation et la tâche du départ la verrouillent en écriture, en `FOR NO KEY UPDATE` ; seuls les liens nés avant que la société du cabinet passe « Résiliée » finissent, chacun dans sa propre transaction, qui verrouille la société cliente, le lien puis le dossier, et tient le montant à régler de son dossier, sans toucher aux autres dossiers ; un lien né après une réactivation n'est jamais touché ; un lien né avant le dernier passage « Résiliée » de son cabinet ne s'ouvre plus au cabinet, même avant que la tâche l'ait fini (`verrouiller_lien_actif` ne le rend pas, la relecture du lien le tient pour fini), et la naissance d'un lien nouveau entre ce cabinet et ce client met d'abord fin à ce lien du départ, dans la transaction de cette naissance, avec les effets d'une fin décidée du côté du cabinet, puis relie le dossier ; l'instant de la naissance d'un lien et celui du passage « Résiliée » se prennent à l'horloge de la base (`clock_timestamp()`), après le verrou de la société du cabinet, celui du passage gardé après une réactivation.
- **Verrous d'un dossier** : ordre société cliente, société du cabinet, invitation ou demande de lien, lien, dossier, plusieurs dossiers par `id` croissant ; le dossier avant toute ligne des documents (acompte, facture, crédit) et avant la série de numérotation ; `verrouiller_lien_actif` appelée avant le verrou du dossier ; un envoi du cabinet lié verrouille d'abord en partage la ligne de la société cliente dans `societes`, puis relit sous verrou le cabinet et le lien, la ligne de la société dans `place_documents` restant la dernière ; la ligne de la société cliente que verrouillent d'abord les gestes qui créent, rattachent ou terminent un lien ou une déclaration se prend en `FOR NO KEY UPDATE`, qui laisse passer la vérification d'une clé étrangère (`FOR KEY SHARE`) de tout geste du cabinet lié ou de l'expert-comptable déclaré qui écrit chez le client sous le lien ou la déclaration verrouillés en partage ; de même, la ligne de la société du cabinet que verrouillent en écriture « Quitter PILIQI », son annulation, la tâche du départ ou de la révocation, la levée de sa suspension et sa réactivation se prend en `FOR NO KEY UPDATE`, aucun de ces gestes ne changeant son `id` ni son `type` ; le dossier, table de niveau Cabinet, verrouillé et écrit par la politique de la société du cabinet, dans le contexte de chacun de ses établissements, quel que soit son établissement de facturation ; aucune ligne rendue vaut refus.
- **Instants du départ d'un cabinet** : sur la ligne de la société d'un cabinet dans `societes`, l'instant du dernier passage « Résiliée », nul si elle n'est jamais passée « Résiliée », gardé à sa réactivation et remplacé par un passage suivant ; sur `liens_cabinet`, l'instant où le lien est né, celui de son rattachement quand il vient d'une déclaration, nul tant que la ligne n'est qu'une déclaration, écrit une seule fois et distinct de `created_at` ; chacun en `timestamptz` à la microseconde, écrit par le geste à l'horloge de la base (`clock_timestamp()`), sans heure par défaut en base, après le verrou de la ligne de la société du cabinet, en partage pour la naissance, en écriture pour le passage ; le dossier recopie l'instant de la naissance de son lien, la même valeur, dans la transaction du lien et à chaque reliaison ; contrainte nommée qui exige l'instant de la naissance sur toute ligne qui n'est pas une déclaration et l'interdit sur une déclaration, déclencheur nommé qui refuse de le changer une fois écrit, déclencheur nommé qui refuse de changer la copie du dossier hors d'une reliaison, contrainte nommée qui interdit l'instant du passage sur une société qui n'est pas un cabinet, déclencheur nommé qui refuse qu'un cabinet passe « Résiliée » sans que l'instant de ce passage soit écrit dans la même transaction, ainsi que l'effacement de cet instant ou son changement hors d'un tel passage ; la tâche du départ ne finit que les liens actifs nés avant le passage, et `verrouiller_lien_actif` et la relecture du lien par un compte du cabinet tiennent pour fini, pour le cabinet, un lien né avant le dernier passage, s'il y en a eu un ; l'instant de la naissance est nommé parmi les champs que lisent la tâche du départ, la garde « client lié », cette relecture, la liste des liens actifs du propriétaire du cabinet et la naissance d'un lien nouveau après une réactivation, qui lit aussi l'instant du passage (`isolation-cabinets.md` l. 39, 44 et 81, `isolation-et-lectures.md` l. 51).
- **`app:verifier-isolation`** : chaque clé, contrainte et référence nouvelle ci-dessus.

### Tests

Ils reprennent les listes « Tests » de `cabinets-suite.md` et de `tables-de-la-base-suite.md`, et les règles de G2 qu'elles ne couvrent pas.

- **Naissance du dossier** : dans la transaction de chaque sorte de lien ; aucune naissance d'une invitation envoyée, refusée, retirée ou expirée, ni d'une validation sans « Votre comptable » ; reliaison d'un dossier au lien terminé du même SIREN, sans rien lire de l'ancienne société quand une nouvelle s'est inscrite ; deux naissances du même SIREN en même temps (groupe `concurrence`) ; l'établissement de facturation de chaque cas (choisi, siège ouvert, plus ancien établissement ouvert, dernier fermé quand aucun n'est ouvert, dossier relié qui garde le sien ou prend le nouveau) ; la vigilance du premier contact avec sa date réelle et sa date d'enregistrement.
- **Invitation** : la fenêtre identique pour un SIREN inscrit ou non ; le SIREN d'un cabinet refusé ; un SIREN qui s'inscrit avant d'accepter : invitation caduque dès la création de la société, avant sa validation, « Close » sans la raison, puis invitation nouvelle devenue demande de rattachement ; la page de l'invitation, chaque prix lu au moment de l'affichage.
- **Garde « client lié »** : fiche et facture permises pour un client lié, suspendu compris ; refusées sans dossier, lien fini, SIREN inscrit, non inscrit ou d'un cabinet, toujours avec le même message ; « Nouveau client » sans saisie ni import ; import de clients refusé, de services permis ; facture tapée sans lettre signée permise ; « Honoraires à facturer » et provision refusés sans lettre signée des deux côtés ; émission d'un brouillon refusée après la fin du lien ; facture refusée au cabinet qui n'est pas actif ou pas vérifié ; fiche d'un client lié jamais changée à la main, même par une requête forgée ; garde sans la politique de la fonction de verrou, qui refuse ; création d'un établissement du cabinet, sans client comptoir.
- **Fin du lien** : chaque cause et son message ; le jour d'effet d'une résiliation et d'un départ, dernier instant du jour et premier du lendemain, en UTC, au calendrier du siège ; les lignes d'« Honoraires à facturer » passées « Close » ; chaque geste refusé et chaque geste permis sur le dossier au lien terminé ; aucune échéance née ni d'« À faire » d'une échéance passée ; aucune CA3 préparée ; la paie et la vie sociale plus lues ; la copie des échanges avec les pièces de la société, hors de la place.
- **Provision et crédit** : répartition dont la somme égale le reste, refus d'un centime de part et d'autre, d'une part négative et d'une seconde note ; avoir d'acompte de la part rendue ; crédit imputé ou remboursé ; « À faire » fermé au dernier centime soldé, ouvert tant qu'il en reste un, sans ce qui reste dans un établissement fermé, qui y revient à sa réouverture ; facture d'acompte impayée annulée par un avoir d'acompte ; part rendue comptée jusqu'à son avoir d'acompte ; table de la répartition sans `UPDATE` ni `DELETE` ; reliaison qui ramène le montant à la part rendue déjà notée, jusqu'à son avoir d'acompte ; contrôle de nuit du montant à régler, sans écart après la suspension de la société du cabinet puis sa levée, un départ ou une révocation avec un dossier au lien déjà terminé, la fermeture puis la réouverture d'un établissement, sa fermeture pendant sa suspension par l'éditeur, et la réactivation d'un cabinet parti ; verrou du dossier par un compte sans rôle dans le dossier, depuis un ancien établissement de facturation compris, et sans la politique de la société du cabinet, qui refuse ; seconde fin du lien après une reliaison, la part rendue notée comptée une seule fois, sans écart à la nuit ; fermeture d'un établissement d'un cabinet parti ou révoqué, une provision y restant, permise et sans erreur, puis réactivation du cabinet parti sans écart.
- **Fin de la relation et vigilance** : les deux choix de l'« À faire » ; « La relation continue hors de PILIQI » sans départ des cinq ans, revues arrêtées, note possible plus tard ; refus de la mission qui fait partir les cinq ans de sa date, son motif jamais montré à la société ; vigilance rangée par relation, celle de la relation en cours gardée après l'échéance de l'ancienne ; ancienne relation, reprise, sortie de l'« À faire » et de son rappel ; rappel de chaque année ; effacement la veille gardé, le jour même fait.
- **Lettre papier** : dépôt comme pièce, contrôlé comme tout fichier reçu, sans valoir signature ; honoraires refusés avant la nouvelle signature.
- **Foyer fiscal** : création sur un dossier lié, refusée sur un dossier au lien terminé ; rattachement changé par le seul propriétaire ; lecture seule à la fin du lien ; équipe que le rattachement n'élargit pas.
- **Départ et révocation du cabinet** : liste du départ, avec l'encaissement à déclarer hors de PILIQI, annulation avant la date d'effet, chaque lien fini dans sa propre transaction, la tâche arrêtée puis reprise après une réactivation ne finissant que les liens nés avant le passage « Résiliée », et, entre la réactivation et la reprise, une facture, un message, un dépôt et une lecture du cabinet sur un lien du départ que la tâche n'a pas encore fini refusés avec le message d'un lien fini, puis ce lien fini par la tâche, un lien né après la réactivation et ceux d'un cabinet jamais passé « Résiliée » restant ouverts au cabinet, une écriture de production et une ligne d'« Honoraires à facturer » du cabinet sur le dossier d'un lien du départ que la tâche n'a pas encore fini refusées, même par une requête forgée, une réponse du client acceptée tant que ce lien n'est pas fini, un lien nouveau avec ce client qui met d'abord fin au lien du départ, puis relie son dossier, sans erreur technique, chaque invitation et demande « Close », chaque client prévenu à la confirmation, à l'annulation et au jour d'effet ; un client lié après la confirmation et avant que le départ prenne effet, le jour d'effet compris, par chaque chemin, prévenu à la naissance du lien, et, au premier instant du lendemain du jour d'effet, la tâche pas encore passée, la naissance refusée par chaque chemin, une facture du cabinet permise au dernier instant du jour d'effet et refusée au premier instant du lendemain, la tâche pas encore passée, avec le message de son propre état, la date du départ sur les pages où un lien se décide, aucune invitation fermée à la confirmation ; « Effacer maintenant » que le déclencheur du dossier au lien terminé laisse passer ; une provision non imputée sans note ni « À faire » ; « Effacer maintenant » fermé tant qu'une copie de fin de lien manque ; vigilance sans fin de la relation notée effacée cinq ans après la fin du lien.
- **Radiation** : note de la répartition, avoir d'acompte, imputation ou remboursement noté d'un crédit permis ; « À faire » né puis fermé.
- **Place des documents** : aucun dépôt du cabinet lié ni de l'expert-comptable déclaré chez une société suspendue ou résiliée ; fonction qui verrouille en partage la ligne de la société cliente pour l'envoi du cabinet lié, permise, refusée à un compte sans lien actif avec cette société et sans sa politique.
- **Isolation** : fiche d'un autre établissement du cabinet, dossier d'un autre cabinet, client d'un autre cabinet ; recopie du SIREN corrigé seulement dans le dossier lié et ses fiches, depuis le contexte du cabinet ; à la fin d'un lien côté client, l'identifiant du dossier seul ; « Inviter un client » qui ne lit que le répertoire Sirene ; chaque lecture de la fin du lien et du départ sur son index ; les lectures qui tiennent le montant à régler (fin du lien, reliaison, levée de la suspension, réactivation, contrôle de chaque nuit) depuis le contexte de la société du cabinet, établissement par établissement.
- **Concurrence** (groupe `concurrence`) : fin du lien et émission d'un brouillon ; fin du lien et note de la répartition, imputation, avoir, écriture de production ou correction du SIREN ; deux naissances du même SIREN ; départ et naissance d'un lien, sans interblocage ; confirmation du départ et acceptation d'une invitation ; fin du lien et facture qui impute une provision, sans interblocage ; note de la répartition et avoir d'acompte du même acompte ; fin du lien et envoi d'un document du cabinet chez son client, sans interblocage ; fin du lien et un message, une demande de documents, la remise d'un livrable ou d'un FEC ou une CA3 déposée par le cabinet, et fin d'une déclaration et dépôt de l'expert-comptable déclaré, sans interblocage ; réactivation d'un cabinet parti pendant la tâche du départ, puis naissance d'un lien, le lien neuf gardé sans avis du départ et les liens du départ tous finis, sans interblocage ni écart ; réactivation, puis naissance d'un lien nouveau avec un client dont le lien du départ n'est pas encore fini, et tâche du départ, le lien du départ fini une seule fois, sans interblocage ; tâche du départ et retrait d'une invitation ou refus d'une demande par le cabinet, et levée de la suspension du cabinet et fin d'un lien décidée du côté du client, sans interblocage ; tâche du départ, dont la transaction commence avant celle de la naissance, et naissance d'un lien, jugée au dernier instant du jour d'effet, qui tient déjà le verrou partagé de la société du cabinet, ce lien fini par la tâche ; naissance d'un lien dont la transaction commence avant celle du passage « Résiliée » et qui n'obtient le verrou partagé de la société du cabinet qu'après une réactivation, ce lien gardé par la tâche qui tourne encore ; fin du lien et fermeture, puis réouverture, d'un établissement où le dossier a une fiche, sans écart ; fermeture d'un établissement et avoir ; deux « Depuis un dossier » du même dossier ; deux notes de la même répartition ; départ et facture au jour d'effet, la facture émise ou refusée selon l'ordre.
- **Navigateur** (`tests/Browser`) : chaque geste de chaque écran ci-dessus, dont « Inviter un client », la liste des invitations, la page de l'invitation, « Reprendre l'identité du dossier », la répartition d'une provision, notée depuis sa facture ou son reçu d'acompte, l'« À faire » à deux choix et son rappel de chaque année, le refus de la mission, le dépôt d'une lettre papier, le rattachement d'un foyer, « Quitter PILIQI », la date d'un départ confirmé sur la page de l'invitation, la page de rattachement, la fenêtre « Votre comptable », la fiche du cabinet choisi dans la page où une société désigne elle-même un cabinet et la fenêtre où le cabinet accepte une demande, et « Effacer maintenant » d'un cabinet parti.

### Lots du plan touchés

D'après le relevé du cahier et du plan (`releve-cahier-plan-cabinet.md`) et les lois à relire : L38 et L56 (autres plateformes pour les dossiers non liés, retirées), L47 et L48 (vigilance, dossiers et invitations), L53 (fiche du dossier, sans l'assistant de création), L61 (immobilisations du dossier), L69 et L70 (honoraires et fin du lien), L72 et L74 (missions et foyer fiscal rattaché), L80 (conservation), L83 et L90 (abonnement et départ du cabinet), CT3 (tests transverses : un dossier au lien terminé à la place d'un dossier d'un client hors de PILIQI).
