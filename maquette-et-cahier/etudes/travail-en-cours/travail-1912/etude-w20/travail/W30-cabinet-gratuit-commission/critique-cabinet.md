# W30 · Critique de complétude : cabinet gratuit, seulement avec ses clients liés

Relecture critique des trois relevés du cabinet (`releve-regles-cabinet.md`, `releve-ecrans-cabinet.md` et `.tsv`, `releve-cahier-plan-cabinet.md`), de `deontologie-gratuite-sans-condition.md` et de `decisions-de-claude.md`, contre la décision de l'éditeur (`../W28-abonnement/decision-editeur-23-12-gratuit-et-commission.md`, dernières sections du 23/12 et du 24/12) et contre les règles du dépôt. Rien n'est corrigé ailleurs que dans ce fichier.

## Base

- Les trois relevés citent le commit `3ca2e9b3`. Depuis, le lot W29 est commité (`84734c3d`, le propriétaire vend et facture d'office, cases « Je vends moi-même ici » et « Je facture moi-même ici » retirées). Les preuves ci-dessous sont lues à `84734c3d`.
- W29 a remplacé ses lignes en place et n'a ajouté qu'en fin de fichier (`production-comptable-du-cabinet.md`, l. 40 et 41 ; `lois-a-relire.md`, l. 204) : les numéros de ligne des relevés tiennent ; leurs citations des lignes changées par W29 sont périmées (point C1).
- Sens retenu : décision de l'éditeur, puis options a de Claude Q8 à Q11 (`decisions-de-claude.md`) ; questions d'argent P1 à P8 acceptées le 24/12, dont le retrait des « trois mois offerts » au client invité.
- Gravité : « bloquant » = les règles ne peuvent pas s'écrire sans contradiction ou sans un choix encore ouvert ; « à compléter » = un oubli à réparer en écrivant, sans choix de fond.

## Synthèse

- 8 bloquants (K1 à K8) : 5 se règlent par une option a déjà en vigueur ou par une décision de Claude (K1 à K4, K6) ; 3 demandent l'éditeur (K5 pour le départ d'un cabinet, K7, K8).
- 23 points à compléter (C1 à C23).
- 4 questions à l'éditeur (E1 à E4).
- PO4 (lettre et honoraires du foyer fiscal), bloquant dans le relevé des règles, est déjà tranché par W29 : `missions-du-cabinet.md`, l. 47, dit maintenant « Sa lettre de mission et ses honoraires se tiennent hors de PILIQI, sans fiche client ni facture dans un établissement du cabinet ». Il sort des bloquants ; l'entrée B9 du relevé est périmée.

## 1. Bloquants

### K1 · La résiliation du client : trois règles écrites disent le contraire de Q11 a

- Gravité : bloquant pour écrire les règles.
- Preuve :
  - Q11 a (`decisions-de-claude.md`) : « La résiliation ou le retrait de la fonction mettent fin au lien ».
  - `abonnements-formules.md`, l. 29 : « La suspension et la résiliation ne retirent aucune fonction : le lien ou la déclaration qui dure continue en lecture ».
  - `cabinet-hors-des-etablissements.md`, l. 33 : « Tant que le lien ou la déclaration dure, la lecture, le suivi et les questions continuent dans une société suspendue ou résiliée ».
  - `isolation-cabinets.md`, l. 33 : le cabinet lit « le seul état de la société d'un client lié (active, suspendue, résiliée, close) », relevé en D4 comme « vérifiée et laissée », à tort.
  - Les deux premières lignes manquent au relevé des règles.
- Conséquence : sans réécriture, un client qui a résilié, donc quitté PILIQI, reste « lié » ; le cabinet continue d'y travailler et de lui facturer, contre la décision de l'éditeur.
- Ce qu'il faut faire : réécrire les trois lignes, qui sont des décisions de Claude, sous Q11 a, sans question à l'éditeur ; passer D4 en « à changer ».
- Option a :
  - la résiliation finit le lien le jour où elle prend effet, dans la transaction de la tâche qui l'applique, avec tous les effets d'une fin décidée du côté du client, comme le retrait de « Votre comptable » (`abonnements-formules.md`, l. 45) ;
  - la suspension (impayé, suspension par l'éditeur) garde le lien en lecture, avec le bandeau de son état (PO14 du relevé) ;
  - l'état lu par le cabinet devient « active, suspendue » ; une société close finit le lien comme une société résiliée ;
  - la déclaration d'un expert-comptable hors de PILIQI n'est pas un lien d'un cabinet : elle peut continuer en lecture dans une société résiliée, comme aujourd'hui ; la réécriture sépare les deux cas.

### K2 · Le refus de la mission ne doit pas être retiré (A21, A51)

- Gravité : bloquant (les entrées A21 et A51 retireraient une règle encore nécessaire).
- Preuve :
  - A21 (`equipe-du-cabinet.md`, l. 76) et A51 (`conservation-et-effacements.md`, l. 34) proposent de retirer « ou le refus de la mission », au motif que le refus vient avant toute invitation.
  - Or un lien naît sans vigilance préalable dans PILIQI dans deux cas :
    - la déclaration devient un lien « d'elle-même, sans demande ni réponse » (`cabinets.md`, l. 89 ; `isolation-cabinets.md`, l. 62, chaque heure) ;
    - la société désigne elle-même un cabinet, qui accepte (`cabinets.md`, l. 55).
  - `equipe-du-cabinet.md`, l. 30, fait porter la vigilance sur la « décision d'accepter ou de garder la mission » ; la table `dossiers_cabinet` du cahier garde `fin_relation_le` « ou refus de la mission ».
- Ce qu'il faut faire : garder « ou le refus de la mission » dans les deux lignes, et dire ce que le refus fait au lien.
- Option a :
  - le refus noté dans le dossier, par le propriétaire ou le signataire, met fin au lien par le geste existant de fin du lien ; le dossier passe « au lien terminé » ; les cinq ans partent de la date du refus ;
  - une demande de la société que le cabinet refuse avant de l'accepter ne laisse rien dans PILIQI (aucun dossier, Q8 a) : sa vigilance éventuelle reste hors de PILIQI.

### K3 · `cabinets.md`, l. 48, oublié : établissements et activités choisis à l'invitation

- Gravité : bloquant (contradiction entre la règle écrite, Q8 a et les trois relevés).
- Preuve :
  - `cabinets.md`, l. 48 : « En invitant, le cabinet choisit aussi, dans la liste des établissements actifs du SIREN au répertoire Sirene, ceux que la société gérera dans PILIQI (au moins un) et leurs activités ».
  - Q8 a ne nomme que « SIREN et adresse e-mail » ; N2 (fenêtre « Inviter un client ») ne cite ni les établissements ni les activités.
  - Le relevé des règles n'a aucune entrée pour la l. 48 ; le relevé des écrans la laisse ouverte (point 1) ; le relevé du cahier la garde (PO5 a).
  - `cabinets.md`, l. 53 : une demande de rattachement part « sans les établissements choisis par le cabinet ».
- Ce qu'il faut faire : écrire le choix dans N2 et relire la l. 48 avec Q8 a.
- Option a :
  - la fenêtre « Inviter un client » garde le choix des établissements et de leurs activités, lus au seul répertoire Sirene, jamais dans PILIQI ;
  - la fenêtre est la même que le SIREN soit inscrit ou non, pour ne rien révéler avant l'envoi ; pour une demande de rattachement, ces choix ne servent pas (l. 53), la société réglant ce que le lien ouvre ;
  - l'adresse e-mail, sans dossier où se ranger, vit dans l'invitation et s'efface avec elle (`conservation-et-effacements.md`, l. 30) ; le téléphone se retire de l'invitation, le propriétaire complétant sa société à l'activation (PO7 a, Q8 a) ; la l. 51 (« L'e-mail et le téléphone que le cabinet a saisis dans son dossier ») se réécrit (A7).

### K4 · L'établissement de facturation : trois relevés, trois réponses

- Gravité : bloquant (la colonne `dossiers_cabinet.etablissement_facturation_id` est obligatoire, et la fiche client, chaque facture et `soldes_comptes_dossier_jour` la prennent pour clé).
- Preuve :
  - `equipe-du-cabinet.md`, l. 63 : « choisi par le propriétaire à la création du dossier » ; avec Q8 a, le dossier naît à l'acceptation, geste du client (invitation) ou de PILIQI seul (rattachement d'une déclaration, `cabinets.md`, l. 89) : le propriétaire du cabinet n'est pas là.
  - Relevé des règles, PO2 : choisi dans la fenêtre « Inviter un client » ; siège d'office pour un rattachement.
  - Relevé des écrans, groupe (b) : « l'établissement d'honoraires se choisit après l'acceptation ».
  - Relevé du cahier, PO1 a : fenêtre d'invitation ; pour une demande, à l'acceptation, le siège en attendant.
- Ce qu'il faut faire : une seule règle, reprise dans les trois relevés.
- Option a :
  - invitation : choisi dans « Inviter un client », proposé d'office quand le cabinet n'en a qu'un, gardé dans l'invitation ;
  - demande de la société acceptée par le cabinet (l. 55) : choisi dans la fenêtre d'acceptation ;
  - rattachement automatique d'une déclaration (l. 89) : le siège du cabinet d'office, ou son seul établissement actif, que le propriétaire change ensuite ;
  - dossier au lien terminé relié par un nouveau lien : il garde le sien s'il est encore ouvert, sinon la règle ci-dessus.

### K5 · L'abonnement et le départ d'un cabinet : PO11 a contre PO6 a

- Gravité : bloquant (deux relevés se contredisent, et des règles écrites supposent l'un des deux).
- Preuve :
  - Relevé des règles, PO11 a : une ligne d'abonnement sans prix, qui porte la résiliation, la suspension, la réactivation et la facture mensuelle des commissions (P5, acceptée).
  - Relevé du cahier, PO6 a : aucune ligne `abonnements` pour un cabinet, écrans « Résilier » retirés.
  - Règles écrites : `cabinets.md`, l. 34 (« sa suspension ou sa résiliation suspend seulement l'accès ») ; `conservation-et-effacements.md`, l. 52 (export complet « d'une société ou d'un cabinet qui part », après la résiliation) ; `abonnements.md`, l. 20 (suspension, résiliation et réactivation au niveau de la société).
  - P1 à P8 acceptés : la commission se facture chaque mois au cabinet aussi ; il lui faut un rattachement de facturation.
  - Relevé des écrans, point 4 : le moyen de paiement y est dit « non tranché », alors que P1 est accepté (commission retenue par Stripe, aucun moyen à saisir).
- Ce qu'il faut faire : un seul modèle dans les règles, le cahier et les écrans ; dire comment un cabinet quitte PILIQI.
- Option a :
  - PO11 a : une ligne sans prix, qui garde la résiliation, la suspension par l'éditeur, la réactivation et porte la facture des commissions, sans moyen de paiement ni écran « Votre abonnement commence » ;
  - le cahier garde la ligne et adapte les écrans « Résilier » en « Quitter PILIQI », avec l'export complet ;
  - la résiliation d'un cabinet, une fois effective, met fin à tous ses liens, clients prévenus (question E4, parce que la l. 34 dit aujourd'hui le contraire et qu'aucune option a ne la tranche).

### K6 · Aucune table ne relie la fiche client au dossier ; seules les factures nées de « Honoraires à facturer » le portent

- Gravité : bloquant pour écrire N3 et les tables.
- Preuve :
  - Cahier, `dossiers_cabinet.md` : `lien_id` et `etablissement_facturation_id`, aucune référence à une fiche client ; `clients.md` et `factures.md` : aucune référence au dossier ; seule `honoraires_a_facturer` porte (societe_id, dossier_id) et (etablissement_id, facture_id), pour les seules factures émises depuis une proposition, jamais pour une facture tapée dans l'établissement.
  - Relevé du cahier, l. 24 : « Aucune colonne de `clients` ne change ; garde à ajouter : dans l'établissement d'un cabinet, fiche client de client et nouvelle facture seulement avec un lien actif » ; la base ne peut pas savoir de quel lien relève une fiche.
  - `isolation-cabinets.md`, l. 40 : l'onglet « Mission » lit les factures « filtrée[s] par cet établissement et par la fiche client du dossier » ; « la fiche client du dossier » n'existe dans aucune table.
  - `equipe-du-cabinet.md`, l. 63 : un changement d'établissement « vaut pour les factures suivantes » ; une fiche ne se copie jamais d'un établissement à l'autre (`catalogue.md`, l. 80) : après un changement, une nouvelle fiche naît, et les anciennes factures, dans l'ancien établissement, sortent de l'onglet « Mission », alors que Q9 a les veut corrigeables, payables et relançables.
- Ce qu'il faut faire : ajouter la référence dans le cahier et dans `tables-de-la-base.md`, puis écrire N3 sur elle.
- Option a :
  - une référence composée de la fiche client vers le dossier (fiche d'un établissement d'un cabinet vers un dossier de sa société : clé composée (societe_id, dossier_id) vers l'unicité (societe_id, id)), unique par établissement : une fiche relève d'un seul dossier, un dossier a au plus une fiche par établissement du cabinet ;
  - un déclencheur refuse, dans un établissement d'un cabinet, toute fiche client sans dossier et toute nouvelle facture dont le dossier n'a pas de lien actif, hors la seule facture de K7 si l'éditeur l'accepte (E1), en relisant le lien sous un verrou partagé, pour qu'une fin du lien concurrente attende (test du groupe `concurrence`) ;
  - l'onglet « Mission » lit les factures de toutes les fiches du dossier, anciens établissements compris ;
  - `app:verifier-isolation` contrôle la nouvelle référence.

### K7 · PO1 : provision et travail faits avant la fin du lien

- Gravité : bloquant (exception à Q9 a « aucune nouvelle facture », que seul l'éditeur peut écrire).
- Preuve :
  - Relevé des règles, PO1 ; `paiements-et-avoirs.md`, l. 48 (provision de la lettre de mission) ; lignes réécrites par W29 : `equipe-du-cabinet.md`, l. 67 (le forfait « et sa facture au début ou à la fin de chacune » de ses périodes) et `production-comptable-du-cabinet.md`, l. 28 (« début ou fin de la période, que fixe la lettre »).
  - Un forfait facturé à la fin de sa période, le temps passé du dernier mois et une provision reçue ne trouvent plus de facture si le lien finit avant.
- Ce qu'il faut faire : soumettre à l'éditeur (question E1).
- Option a : pour un dossier au lien terminé, « Honoraires à facturer » ne propose plus que les honoraires des périodes et du travail antérieurs à la fin du lien, en une facture qui impute la provision ; à défaut de facture, la provision se rembourse, remboursement noté ; rien d'autre ne s'émet.

### K8 · PO3 : natures déposées par le cabinet que la place n'a jamais comptées

- Gravité : bloquant (la décision du 24/12 dit « chaque document », `place-des-documents.md`, l. 14, exclut des natures pour tous).
- Preuve : relevé des règles, PO3, C23, C27.
- Ce qu'il faut faire : soumettre à l'éditeur (question E2).
- Option a : un dépôt du cabinet suit la même règle par nature qu'un dépôt du client (déclarations et accusés, paie, décisions des associés ne comptent jamais) ; tous les autres dépôts du cabinet comptent, sans jamais se refuser.

## 2. À compléter

Gravité de tous ces points : à compléter. Quand un point n'a pas de ligne « Option a », son « À faire » est l'option a recommandée.

### C1 · Relevés à remettre sur `84734c3d`

- Preuve : les citations de B2 (`cabinets.md`, l. 24), B4 (`inscription-et-verification.md`, l. 71), B5 et B6 (`equipe-du-cabinet.md`, l. 65 et 67), B7 et D12 (`production-comptable-du-cabinet.md`, l. 28 et 29), B9 (`missions-du-cabinet.md`, l. 47), D27 et D28 (`.claude/feuille-de-route.md`, l. 15 et 16) sont celles d'avant W29.
- À faire : recopier ces citations depuis le commit actuel ; marquer B9 et PO4 « tranchés par W29 » ; relire avec eux A19, A29, A46, B3, B6 et C33, que le relevé rattachait à PO4.

### C2 · « Seulement ses clients liés » n'est écrit dans aucune règle

- Preuve : le message du commit W29 dit qu'un cabinet facture « à ses seuls clients liés » ; aucune ligne de `CLAUDE.md` ni de `.claude/rules/` ne le dit (recherche de « seuls clients liés », « ses clients liés »).
- À faire : écrire N3 (voir K6) et, comme la règle vaut partout, un rappel court dans `CLAUDE.md` (« Rappels qui valent partout »), près du rappel du propriétaire (l. 107).
- Option a : « Un cabinet ne travaille et ne facture dans PILIQI qu'avec ses clients liés par « Votre comptable » ; un client hors de PILIQI n'y a ni dossier, ni fiche client, ni facture (`cabinets.md`, `equipe-du-cabinet.md`). »

### C3 · Créer un client « depuis la vente » dans un établissement d'un cabinet

- Preuve : `catalogue.md`, l. 75 (« Toute l'équipe qui en a le droit crée un client depuis la vente, dans une fenêtre, sans la quitter ») est absent des relevés ; l. 76 (import, B13) et l. 80 (« se recrée ou s'y importe ») y touchent aussi.
- À faire : dans un établissement d'un cabinet, aucune fiche ne se crée depuis la vente, l'import ou la liste des clients.
- Option a : la fiche d'un client d'un cabinet naît seulement depuis le dossier lié (lettre de mission ou « Honoraires à facturer ») ; « Nouveau client », la fenêtre de la vente et l'import s'ôtent des écrans d'un établissement d'un cabinet.

### C4 · Portée exacte de la garde N3

- Preuve : N3 parle des « factures d'honoraires » ; un établissement d'un cabinet émet aussi une facture tapée à la main et des factures d'acompte.
- À faire : dire que N3 vaut pour toute nouvelle facture d'un établissement d'un cabinet, quel que soit son chemin, hors la seule facture de K7 si l'éditeur l'accepte (E1) ; l'avoir d'une facture déjà émise reste permis (Q9 a).
- Option a : comme dit ; refus du serveur et de la base, même message dans tous les cas (voir C17).

### C5 · Lecture seule du dossier au lien terminé : à garantir par la base

- Preuve : Q9 a et N4 décrivent la lecture seule ; aucune entrée ne la porte dans `tables-de-la-base.md` ni dans le cahier.
- À faire : un déclencheur refuse toute écriture de production sur un dossier au lien terminé, hors les exceptions écrites (note de la fin de la relation, PO15 ; avoirs, paiements et relances des factures déjà émises ; la seule facture de K7 si l'éditeur l'accepte, E1) ; tests des cas permis et refusés, et de la concurrence entre une écriture et la fin du lien.

### C6 · Crédit du client et avoir d'un client au lien terminé

- Preuve : `paiements-et-avoirs.md`, l. 50 : le crédit du client est « imputé d'office » sur une facture suivante ; après la fin du lien, il n'y en aura plus.
- Option a : le crédit s'impute sur une facture déjà émise et encore due, sinon se rembourse, remboursement noté ; l'« À faire » du propriétaire du cabinet le rappelle tant qu'il reste un crédit.

### C7 · Fin du lien et fin de la relation (vigilance, cinq ans)

- Preuve : `equipe-du-cabinet.md`, l. 76 : les cinq ans partent de la fin de la relation, que l'« À faire » demande à la fin d'un lien ; la relation peut continuer hors de PILIQI.
- Option a : l'« À faire » propose « La relation a pris fin le JJ/MM/AAAA » ou « La relation continue hors de PILIQI » ; dans le second cas, les cinq ans ne partent pas et la note reste possible plus tard sur le dossier en lecture seule (PO15) ; les revues annuelles de la vigilance du dossier s'arrêtent.

### C8 · Production en cours à la fin du lien

- Preuve : `production-comptable-du-cabinet.md`, l. 20 : chaque mois se fige pour toujours au plus tard le dernier jour du mois qui le suit ; Q9 a met le dossier en lecture seule.
- Option a : le figement automatique continue, ce n'est pas un geste ; le FEC, les téléchargements et l'export du dossier restent possibles ; l'exercice inachevé se termine hors de PILIQI ; les échéances du dossier s'arrêtent ; la copie des échanges à la société se fait comme aujourd'hui (`echanges-cabinet-client.md`, l. 29).

### C9 · Client qui part puis revient

- Preuve : `abonnements.md`, l. 81 (une société résiliée non effacée se réactive ; une société effacée ou révoquée ne se réactive pas, une nouvelle inscription du même SIREN crée une autre société) ; `inscription-et-verification.md`, l. 60 ; relevé des règles, PO10.
- Option a :
  - un nouveau lien, avec la même société ou avec une nouvelle société du même SIREN, relie le dossier au lien terminé de ce SIREN dans le cabinet, avec son historique, sans jamais lire les données de l'ancienne société ;
  - l'équipe se recompose (PO10) ; l'ancienne vigilance garde son propre délai ; l'identification se refait avant la nouvelle lettre, qui se signe de nouveau dans « Mon cabinet » ;
  - une invitation refusée par un ancien client laisse son dossier au lien terminé tel qu'il est.

### C10 · Établissement de facturation d'un dossier au lien terminé, et fermeture de cet établissement

- Preuve : `equipe-du-cabinet.md`, l. 63 (changement par le propriétaire) ; `documents-de-vente.md`, l. 58 (un établissement fermé est en lecture seule).
- Option a : le changement est refusé sur un dossier au lien terminé (il ferait naître une fiche sans lien) ; les factures déjà émises restent dans leur établissement ; si cet établissement se ferme avec des factures dues, elles suivent la règle générale d'un établissement fermé, à relire en écrivant pour vérifier qu'elle permet encore de noter un paiement et de faire un avoir.

### C11 · Lettres de mission papier des clients existants

- Preuve : Q8 a retire le dépôt d'une lettre signée hors de PILIQI ; « Honoraires à facturer » ne propose que depuis une lettre signée (`production-comptable-du-cabinet.md`, l. 28).
- Option a : le client lié signe de nouveau sa lettre dans « Mon cabinet » ; l'ancienne lettre papier se dépose comme pièce du dossier, sans valoir signature ; aucun honoraire ne se propose avant cette signature (question E3, parce que cela touche tous les cabinets qui arrivent avec leurs clients).

### C12 · Information du client et mot « gratuit »

- Preuve : `deontologie-gratuite-sans-condition.md`, § 4.1 à 4.3 ; le relevé des règles ne porte ni le texte de la page d'invitation (`cabinets.md`, l. 52, seulement « ricochet ») ni la réserve de « gratuit ».
- À faire :
  - écrire le texte qui informe le client sur la page de son invitation (§ 4.3) ;
  - partout où « gratuit » s'écrit (conditions générales, page d'abonnement du cabinet, sommaire `CLAUDE.md`, l. 68, entrée C1), dire au même endroit la commission de 0,20 € HT par paiement en ligne (code de la consommation, L. 121-4, 19°, et L. 121-5, à relire sur Légifrance avant le lot).

### C13 · Énoncés périmés dans les études

- Preuve :
  - « trois mois offerts » dits « pas encore décidé » ou « en attente » : `deontologie-gratuite-sans-condition.md`, § 7.6 ; relevé des écrans, point 2 ; relevé du cahier, § 5 ;
  - moyen de paiement du cabinet dit « non tranché » : relevé des écrans, point 4.
- À faire : P8 et P1 sont acceptés (24/12) : les « trois mois offerts » se retirent des écrans et du cahier ; aucun moyen de paiement ne se saisit pour un cabinet.

### C14 · Devis dans un établissement d'un cabinet

- Preuve : `cabinets.md`, l. 100 : un établissement d'un cabinet n'a « ni devis, facture répétée » ; le relevé des écrans laisse la question ouverte (point 5) et garde « Nouveau devis » (N26.1, l. 295 du relevé) et « Devis » dans le menu de référence (l. 288).
- À faire : fermer le point 5 ; retirer « Nouveau devis » et « Devis » de ces écrans ; le même menu cite encore « a coché Je vends moi-même ici » (commun W29).

### C15 · Tailles des fichiers de règles

- Preuve (`LC_ALL=C.UTF-8 wc -m`, au commit `84734c3d`) : `cabinets.md` 39 463 (537 de marge) ; `lois-a-relire.md` 39 611 (389) ; `vitesse-et-tables-de-totaux.md` 37 810 ; `tables-de-la-base.md` 37 448.
- À faire : partager `lois-a-relire.md` avant d'y ajouter les entrées de W30 (code de la consommation, L. 121-4, 19°, et L. 121-5 ; le reste est déjà en S228 et W29-1), avec le tableau de `CLAUDE.md` et les chemins (`paths`) mis à jour ; dans `cabinets.md`, W30 doit retirer plus qu'il n'ajoute, sinon partager le fichier.

### C16 · Foyer fiscal (Q10 a en vigueur)

- Preuve : cahier, `dossiers_cabinet.md`, l. 17 : un dossier est « une entreprise par son SIREN, ou le foyer fiscal d'un dirigeant » ; relevé des écrans, point 3 (foyer de plusieurs dossiers) ; relevé des règles, PO9.
- À faire : le foyer n'est plus une ligne de dossier à part, mais une fiche rattachée au dossier d'un client lié, qui suit son lien (lecture seule à sa fin).
- Option a : un seul dossier lié de rattachement, que le propriétaire change pour un autre dossier lié du même dirigeant ; le foyer garde sa propre équipe (PO9 a) ; sa lettre et ses honoraires restent hors de PILIQI (W29, `missions-du-cabinet.md`, l. 47).

### C17 · Isolation

- La recherche au répertoire Sirene de la fenêtre « Inviter un client » ne lit jamais PILIQI (K3).
- L'envoi d'une invitation pour un SIREN inscrit apprend au cabinet qu'il l'est : exception déjà écrite, `isolation-et-lectures.md`, l. 91 et suivantes (« À l'invitation d'un cabinet d'expertise comptable, le fait que le SIREN invité est déjà inscrit, appris par ce cabinet […], sans rien d'autre de la société tant que son propriétaire n'a pas accepté ») et l. 83 ; `cabinets.md`, l. 53, ajoute que le cabinet ne connaît alors « que le SIREN qu'il a saisi ». La l. 83 dit aussi « jamais quand il crée un dossier, qui ne lit aucune société inscrite » : ce passage tombe avec la création d'un dossier sans lien (A39) ; la réécriture garde l'exception et ses limites mot pour mot.
- Le refus de N3 dit le même message quel que soit le motif (pas de dossier, lien fini, société inconnue), sans nommer la société ni son état.
- L'état « En attente » d'une invitation (`cabinets.md`, l. 52) révèle que la société est validée : c'est déjà permis, à garder tel quel.
- La référence fiche–dossier (K6) passe par des clés composées, jamais par un `id` montré à l'écran.

### C18 · Clause « client particulier » de la lettre de mission

- Preuve : `equipe-du-cabinet.md`, l. 67 (réécrite par W29) : « pour un client particulier le médiateur de la consommation du cabinet » ; après W30, un client d'un cabinet dans PILIQI est une société liée, et la lettre du foyer est hors de PILIQI.
- À faire : relire la clause en écrivant ; option a : la garder, inoffensive, pour un entrepreneur individuel lié dont la lettre couvrirait aussi une mission privée.

### C19 · Invitation d'un SIREN qui n'est pas inscrit

- Preuve : `cabinets.md`, l. 44 à 52.
- À faire : dire ce que devient une invitation ouverte quand le même SIREN s'inscrit par la page publique avant l'acceptation.
- Option a : l'invitation devient une demande de rattachement à la validation de la société, comme si le SIREN était déjà inscrit à l'envoi (l. 53), sans les établissements choisis par le cabinet.

### C20 · Sources douteuses de l'étude de déontologie

- D13 (article d'un blog sur le 81e Congrès) et D12 (FAQ d'un conseil régional) sont secondaires ; la norme de 2021 n'a pas été lue sur Légifrance ; la version de L. 442-1 citée n'a pas été vérifiée à sa date.
- À faire : ne rien écrire dans les règles sur ces seules sources ; relire les textes officiels avant le lot (entrées de `lois-a-relire.md`).

### C21 · Écrans et tables oubliés

- Écrans : fenêtre d'acceptation d'une demande par le cabinet avec l'établissement de facturation (K4) ; « À faire » de la fin du lien à deux choix (C7) ; « Quitter PILIQI » du cabinet (K5) ; refus de N3 (C4) ; changement du dossier de rattachement du foyer (C16).
- Tables : référence fiche–dossier (K6) ; établissement de facturation dans `invitations_cabinet` (K4), sans téléphone (K3) ; ligne d'abonnement sans prix du cabinet (K5).

### C22 · Lignes communes avec W29

- Lignes changées par W29 et touchées par W30 : `cabinets.md`, l. 24 et 25 (B2) ; `equipe-du-cabinet.md`, l. 65 (B5) et l. 67 (B6, C18) ; `inscription-et-verification.md`, l. 71 (B4) ; `production-comptable-du-cabinet.md`, l. 28 et 29 (B7, D12, K7) ; `missions-du-cabinet.md`, l. 47 (B9, PO4 tranché) ; `.claude/feuille-de-route.md`, l. 15 et 16 (D27, D28) ; `CLAUDE.md`, l. 107 (rappel, C2).
- Non changées par W29 mais à relire avec lui : `equipe-du-cabinet.md`, l. 63 (K4, K6), absente de la proposition de W29 ; menu de référence du relevé des écrans, l. 288 (C14).
- `catalogue.md`, l. 75 (C3) n'est pas dans W29.

### C23 · Vigilance et lettre de mission avant le lien

- Preuve : Q8 a (vigilance du premier contact faite hors de PILIQI, puis déposée dans le dossier ; lettre signée dans « Mon cabinet ») ; `equipe-du-cabinet.md`, l. 34 (sans signataire valable, seuls la collecte, la saisie en brouillard et les questions sont permises) et l. 76 (cinq ans).
- Option a :
  - invitation refusée, retirée ou expirée : aucun dossier ne naît ; la vigilance déjà faite reste hors de PILIQI, et le cabinet la conserve lui-même cinq ans ; l'aide de la fenêtre « Inviter un client » le dit ;
  - invitation acceptée : la vigilance du premier contact se dépose dans le dossier avec sa date réelle, saisie, jamais la date du dépôt, qui reste notée à part ;
  - entre la naissance du lien et la signature de la lettre : le cabinet collecte les pièces et prépare la lettre ; « Honoraires à facturer » ne propose rien avant la signature.

## 3. Questions à l'éditeur

- E1 (K7) : après la fin du lien, le cabinet peut-il encore émettre une seule facture des honoraires dus pour la période et le travail d'avant la fin, qui impute la provision ? Option a : oui, cette seule facture ; sinon, la provision se rembourse, remboursement noté.
- E2 (K8) : les déclarations, la paie et les décisions des associés que le cabinet dépose chez son client comptent-elles dans la place du client ? Option a : non, comme quand le client les dépose lui-même ; tous les autres dépôts du cabinet comptent.
- E3 (C11) : un client qui arrive avec une lettre de mission papier doit-il la signer de nouveau dans « Mon cabinet » ? Option a : oui ; l'ancienne lettre papier se dépose comme pièce du dossier, sans valoir signature, et aucun honoraire ne se propose avant cette signature.
- E4 (K5) : comment un cabinet quitte-t-il PILIQI ? Option a : une ligne d'abonnement sans prix, un geste « Quitter PILIQI » avec l'export complet, et la fin de tous ses liens, clients prévenus, au jour où le départ prend effet.
