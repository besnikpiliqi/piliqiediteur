# W30 : décisions de Claude, et questions d'argent posées à l'éditeur

Ce fichier repart de la critique du relevé (`critique-du-releve.md`) et de la dernière section du fichier de décision (`../W28-abonnement/decision-editeur-23-12-gratuit-et-commission.md`).

## Décisions de l'éditeur à appliquer

- Le cabinet a PILIQI gratuit, sans condition et sans limite de membres ni de place.
- Le cabinet ne travaille et ne facture dans PILIQI qu'avec ses clients déjà sur PILIQI.
- Un client hors de PILIQI n'a rien dans PILIQI.
- La commission est de 0,20 € HT par paiement Stripe, pour tout le monde.
- « Paiement par lien » entre dans le forfait.

Une conséquence est annoncée à l'éditeur : le dossier non lié disparaît. Les règles actuelles le permettent (equipe-du-cabinet.md l. 60-61 ; production-comptable-du-cabinet.md l. 16 ; cabinets.md l. 26 et l. 31).

## Options a de Claude

Chacune s'écrit dans les règles avec la marque « (décision de Claude, option recommandée) ». Numéros de la critique :

- **Q1. Annonce du coût.** Le coût s'annonce aux endroits suivants :
  - sur la carte et la page publique, avec la bulle « i » ;
  - dans les conditions générales ;
  - à la connexion du compte Stripe, avec une case d'acceptation, son jeton et son journal ;
  - sur la page « Intégrations » ;
  - sur la page « Paiement en ligne » de l'établissement, lue par le propriétaire et le responsable.

  Il ne s'annonce jamais dans la fenêtre du lien ni dans l'envoi. L'exception s'écrit à abonnements.md l. 37.
- **Q2. Unité de la commission.** C'est le paiement réussi chez Stripe (la session payée).
  - Elle est unique dans la société sur sa référence Stripe.
  - Elle s'écrit dans la transaction du paiement confirmé.
  - Rien de plus pour un litige gagné.
- **Q3. Table.**
  - La table des commissions est une table de l'établissement (`BelongsToEtablissement`, avec `societe_id`), avec une clé composée vers `paiements_en_ligne`.
  - Les totaux du mois vont dans une table de la société.
  - L'éditeur lit par une fonction de la base qui ne rend que des colonnes nommées : société (uuid), mois, nombre, montant, état.
- **Q4. Écran de l'éditeur.**
  - C'est un onglet « Commissions » dans « Abonnements et factures ».
  - Il ne montre que la référence PILIQI, jamais d'identifiant Stripe.
  - Chaque lecture va au journal de l'éditeur.
- **Q5. Source.**
  - La commission naît de l'événement de paiement du compte connecté.
  - Les événements `application_fee.*` servent au rapprochement de chaque nuit.
- **Q6. Comptes chez la société.**
  - La charge va en 6278 (« Frais bancaires »).
  - La part retenue sur le versement va en 4711, avec son motif, jusqu'à la facture.
  - C'est à faire confirmer par un expert-comptable (cahier/4).
- **Q7. Règles.** Un fichier de règles à part pour la commission, avec des renvois courts depuis les autres fichiers.
- **Q8. Naissance du dossier.**
  - Il n'y a aucun dossier avant l'acceptation. L'invitation se fait par SIREN et adresse seulement, et le dossier naît à l'acceptation.
  - La vigilance du premier contact se fait hors de PILIQI, puis se dépose dans le dossier.
  - La lettre de mission se signe dans « Mon cabinet ».
  - Rien ne lit les sociétés inscrites avant « Inviter ».
- **Q9. Fin du lien.**
  - Le dossier passe « au lien terminé », en lecture seule, gardé dix ans.
  - Les factures d'honoraires déjà émises restent corrigeables par avoir, payables et relançables.
  - Aucune nouvelle facture ne s'émet.
- **Q10. Foyer fiscal d'un dirigeant.** Il est gardé, rattaché au dossier d'un client lié, et suit son lien.
- **Q11. « Déjà sur PILIQI ».**
  - Cela veut dire un lien actif par « Votre comptable ».
  - Un client suspendu ou en impayé suit les règles de suspension qui existent.
  - La résiliation ou le retrait de la fonction mettent fin au lien.
- **Q12. Ordre des experts-comptables.**
  - Conseiller à l'éditeur une question écrite à l'Ordre, réécrite pour la gratuité sans condition.
  - Les conditions générales disent que l'accès du cabinet est gratuit.
- **Q13. Bulle.** Texte : « Chaque paiement réussi par un lien : 0,20 € HT pour PILIQI, en plus des frais de Stripe. » Partout, dire « par paiement en ligne », pour ne pas confondre avec les factures en plus.
- **P10.** Un client lié sans « Comptabilité » reste comme aujourd'hui : son cabinet ne tient pas ses livres dans PILIQI. La règle est déjà en vigueur, cabinets.md l. 16.
- **P9** est réglé par l'éditeur : membres et place sans limite.

## Questions d'argent : ACCEPTÉES par l'éditeur (24/12)

À la question « Est-ce que je prends mes recommandations pour ces 8 points, ou vous voulez en changer un ? », l'éditeur répond, mot pour mot : « oui tu prends ». Les huit points ci-dessous sont donc des décisions de l'éditeur, à écrire sans marque « décision de Claude ».


Aucune ne s'écrit avant sa réponse. La recommandation de Claude est donnée à chaque fois.

1. **Façon de prendre la commission (P1, P8).** Recommandé : Stripe la retient sur chaque paiement, puis PILIQI envoie une facture du mois, déjà réglée. Il n'y a alors ni impayé ni relance, y compris pour un cabinet gratuit.
2. **Montant retenu (P2).** Recommandé : 0,20 € HT plus la TVA du territoire de l'établissement, arrondie au centime, une ligne par paiement :
   - 0,24 € en métropole et en Corse ;
   - 0,22 € en Guadeloupe, en Martinique et à La Réunion ;
   - 0,20 € en Guyane, à Mayotte, à Saint-Martin, à Saint-Barthélemy et à Saint-Pierre-et-Miquelon (sans TVA, BOI-TVA-GEO-20-40).
3. **Ce qui compte (P3).** Recommandé :
   - chaque paiement réussi par un lien compte une fois : un acompte, puis le solde, font deux commissions ;
   - un paiement qui règle plusieurs factures en fait une ;
   - un litige gagné n'en fait pas.
4. **Remboursement ou contestation (P4).** Recommandé : la commission est gardée, comme Stripe garde ses propres frais. Ainsi, aucun avoir à faire.
5. **Facture des commissions (P5).** Recommandé : une facture à part, chaque mois, pour chaque société qui a eu au moins un paiement, cabinet compris, même pour une société payée à l'année.
6. **Remise à l'année, prix gardé, plafond (P6, P11).** Recommandé :
   - pas de remise de 15 % sur la commission ;
   - la commission est hors du plafond de 79 € ;
   - elle suit le prix gardé douze mois et le préavis de trois mois ;
   - le plafond reste à 79 €.
7. **Forfait propre (P7).** Recommandé : l'éditeur peut fixer une autre commission pour une société, 0 € compris.
8. **Trois mois offerts au client invité par son cabinet (P12, W28).** Recommandé : retirés. Rien ne dépend de qui invite qui.

## Après la critique de la partie cabinet (24/12) : ce fichier PRIME sur les relevés

Les relevés (`releve-regles.md`, `releve-regles-cabinet.md`, `releve-ecrans*.md`, `releve-cahier-plan*.md`) se contredisent par endroits et citent le commit 3ca2e9b3 : chaque « avant » se relit au commit en vigueur (84734c3d ou plus récent), jamais dans un relevé. Où ils divergent, ce qui suit tranche.

- Dossiers d'un client qui n'est pas sur PILIQI : l'éditeur a vu l'étude du marché (`marche-dossiers-hors-logiciel/synthese.md`) ; sa décision du 23/12 reste (option A : aucun dossier, aucune fiche, aucune facture hors des clients liés) tant qu'il ne dit pas autre chose.
- K1 · La résiliation d'une société finit le lien le jour où elle prend effet, avec les effets d'une fin décidée par le client (comme le retrait de « Votre comptable ») ; la suspension garde le lien en lecture ; une société close finit le lien comme une résiliée ; la déclaration d'un expert-comptable hors de PILIQI continue en lecture (décision de Claude, option recommandée).
- K2 · Le refus de la mission reste : noté dans le dossier, il met fin au lien, le dossier passe « au lien terminé », les cinq ans partent de la date du refus.
- K3 · À l'invitation, le cabinet choisit les établissements et les activités, lus au seul répertoire Sirene, jamais dans PILIQI, avec la même fenêtre que le SIREN soit inscrit ou non ; pas pour une demande de rattachement ; le téléphone se retire de l'invitation.
- K4 · Établissement de facturation : choisi dans « Inviter un client » (proposé d'office s'il n'y en a qu'un) ; pour une demande de la société, dans la fenêtre d'acceptation ; pour un rattachement automatique, l'établissement du siège d'office, que le propriétaire change ensuite ; un dossier relié garde le sien s'il est ouvert.
- K5 · Un cabinet a une ligne d'abonnement sans prix ni moyen de paiement ; « Résilier » devient « Quitter PILIQI », avec l'export complet ; au départ, tous ses liens finissent, clients prévenus, le jour où le départ prend effet (QW30 « départ d'un cabinet », option a).
- K6 · La fiche client d'un établissement d'un cabinet porte une référence composée vers son dossier (unique par établissement) ; un déclencheur refuse toute fiche sans dossier et toute nouvelle facture sans lien actif, en relisant le lien sous verrou partagé ; l'onglet « Mission » lit toutes les fiches du dossier ; app:verifier-isolation tenue à jour.
- K7 · Fin du lien et honoraires (question à l'éditeur, E1) : EN ATTENDANT sa réponse, la version stricte, conforme à sa décision du 23/12 : aucune facture après la fin du lien ; la provision non imputée se répartit, notée par le cabinet avec sa date : la part qu'il rend se constate par un avoir d'acompte, dont le crédit s'impute sur les factures encore dues ou se rembourse, remboursement noté ; la part qu'il garde pour des honoraires d'avant la fin, facturés hors de PILIQI, reste sur sa facture ou son reçu d'acompte, que la facture tenue hors de PILIQI déduit (C. civ., art. 1302 : seul ce qui n'est pas dû se rend) ; les factures déjà émises restent corrigeables par avoir, payables et relançables. L'option qui permettrait une dernière facture des honoraires d'avant la fin est présentée à l'éditeur, jamais écrite sans son accord.
- K8 · Place (E2) : les natures qui ne comptent jamais dans la place (place-des-documents.md l. 14 : déclarations et accusés, paie, décisions des associés…) ne comptent pas non plus quand le cabinet les dépose ; tous ses autres dépôts comptent chez le client et ne se refusent jamais (décision de Claude, option recommandée).
- E3 · Un client qui arrive avec une lettre de mission papier la signe de nouveau dans « Mon cabinet » ; la lettre papier se dépose comme pièce, sans valoir signature ; aucun honoraire ne se propose avant la signature (décision de Claude, option recommandée).
- E4 · voir K5.
- C1 à C23 de `critique-cabinet.md` : leurs options a sont retenues, avec ces précisions : C2 (écrire « seulement ses clients liés » dans les règles et un rappel dans CLAUDE.md près de la ligne du propriétaire) ; C12 (partout où s'écrit « gratuit », dire au même endroit la commission de 0,20 € HT) ; C13 (les « trois mois offerts » sont retirés : P8 accepté ; la commission est retenue par Stripe : P1 accepté, aucun moyen de paiement pour un cabinet) ; C15 (lois-a-relire.md ne se partage pas en déplaçant des lignes : les entrées nouvelles vont dans un second fichier, avec le tableau de CLAUDE.md et la phrase « lire au début de chaque lot » mis à jour) ; C20 (rien ne s'écrit sur une source douteuse seule).
- PO du relevé des règles du cabinet : PO4 est tranché par W29 (missions-du-cabinet.md l. 47) ; PO6 à PO15 : options a retenues.
- Lignes à retirer : aucune ligne ne disparaît au milieu d'un fichier ; une ligne à retirer est remplacée sur place par une règle nouvelle (N1 à N10) ou par la règle qui la remplace.
- Ordre : lot 1 (commission, « Paiement par lien » au forfait, gratuité du cabinet, place des dépôts du cabinet) d'abord ; lot 2 (fin du dossier non lié, honoraires aux seuls clients liés, K1 à K7) ensuite, ses « avant » relus après le commit du lot 1.
