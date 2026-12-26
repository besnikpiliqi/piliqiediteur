# W30 · Critique de complétude du relevé

## Ce qui a été lu et vérifié

- Relevés lus en entier :
  - `releve-regles.md` ;
  - `releve-ecrans.md` et `releve-ecrans.tsv` (179 lignes, les mêmes pages que le `.md`) ;
  - `releve-cahier-plan-etude.md` ;
  - `recherche.md`.
- Décision lue en entier dans son dernier état : `../W28-abonnement/decision-editeur-23-12-gratuit-et-commission.md`, jusqu'à la section « Réponse de l'éditeur (23/12) : tout est gratuit pour le cabinet, et seulement avec les clients sur PILIQI ».
- Lu aussi : le relevé W29 (`../W29-proprietaire-vend/releve-regles.md`).
- Règles lues au commit `3ca2e9b3`, sans changement local.
- Greps larges dans `CLAUDE.md`, `.claude/rules/*.md` et `.claude/feuille-de-route.md`. Chaque ligne trouvée a été comparée aux 375 lignes que cite le relevé des règles. Termes cherchés :
  - « Paiement par lien », « paiement en ligne », Stripe, frais, commission, plateforme, Connect ;
  - « neuf fonctions », fonctions, 79 €, plafond, gratuit, « Offre cabinet » ;
  - « Votre comptable », « page dédiée », « selon son abonnement » ;
  - « non lié », « pas sur PILIQI », « hors de PILIQI », « sans lien », « foyer fiscal » ;
  - honoraires, invit, « lien actif », « Espace du cabinet », versement, `4711`, abonnement.
- Rien n'est modifié ailleurs que dans ce fichier.

Gravité de chaque point :

- **Bloquant** : les règles ne peuvent pas s'écrire avant une réponse ou une correction.
- **À compléter** : le point s'ajoute au relevé, ou se tranche pendant l'écriture.

## En bref

- **Pour la commission (C) et le forfait (F), le relevé est large et soigné.** Il couvre 150 lignes de règles, 179 pages et 222 mentions du cahier et de l'étude. Les lignes que le balayage n'a pas classées sont presque toutes d'un autre sens (plafond des espèces, plafonds du micro, remboursement forfaitaire agricole). Les exceptions sont nommées plus bas.
- **Pour le cabinet (G), il suit un sens remplacé.** Les quatre relevés reposent sur la première lecture : « a invité un client abonné, gère aussi ses clients hors de PILIQI ». La décision en vigueur est la dernière réponse de l'éditeur. Les relevés ne la prennent pas en compte :
  - tout PILIQI est gratuit pour un cabinet, sans condition ;
  - le cabinet ne travaille et ne facture dans PILIQI qu'avec ses clients liés ;
  - un client hors de PILIQI n'a rien dans PILIQI : ni dossier, ni fiche client, ni facture.
- **Avec cette décision, la partie G change de nature.** Il ne s'agit plus d'une condition de prix à ajouter : il faut retirer le dossier non lié partout. Il est présent dans 15 lignes de règles. S'y ajoutent 9 lignes qui dépendent du sort du foyer fiscal, 5 lignes de la facturation des honoraires, le cahier, le plan et la maquette. Aucun relevé ne le traite comme à retirer : tous le gardent, comme existant déjà ou comme conditionnel.
- **Résultat :**
  - six points bloquent l'écriture des règles ;
  - une vingtaine sont à compléter ;
  - trois lignes sont mal classées (`integrations-et-paiement-en-ligne.md:33`, `:43` et `:51`) ;
  - trois relevés donnent trois réponses différentes sur la facture et la TVA de la commission.

## 1. Bloquants

### B1 · La partie « cabinet » du relevé suit un sens remplacé ; le retrait du dossier non lié n'est pas relevé

**Preuve : les relevés posent tous une condition d'invitation**

- `releve-regles.md`, l. 13 : « à condition d'avoir invité au moins un client » ; le cabinet « gère aussi ses clients hors PILIQI ».
- `releve-ecrans.md`, partie (c) : « sous condition d'au moins un client invité » ; 44 pages « dossier non lié » y sont classées comme conditionnelles, donc gardées.
- `releve-cahier-plan-etude.md`, l. 5 : « s'il a invité au moins un client ».
- `recherche.md`, § 5.2 à 5.4, raisonne sur « invité » et « lien actif ».

**Preuve : la décision en vigueur dit le contraire**

La dernière réponse de l'éditeur, dans la décision : « tout PILIQI est gratuit pour un cabinet, sans condition de nombre » ; « un client hors de PILIQI n'a rien dans PILIQI : ni dossier, ni fiche client, ni facture ; le cabinet le gère et le facture ailleurs ».

**Ce qui tombe dans les relevés**

- Règles :
  - toute la condition de la gratuité : A25 à A38, B27 à B30, B40, C33, C36 et C37 ;
  - les points ouverts 3, 4, 5 et 6 ;
  - les lectures nouvelles de `abonnements.md:92` (A33) et de `isolation-cabinets.md:33` (B29), car le cabinet n'a plus à apprendre l'abonnement d'un client.
- Écrans :
  - PO5 et PO10 ;
  - M8, M9, M10 et M15 ;
  - « condition remplie » sur la page du cabinet et sur la fiche de l'éditeur (écran W28 n° 28).
- Cahier et étude :
  - points ouverts 4, 5 et 7 ;
  - table n° 14 (clients comptés) et nouveau motif de fin de période (table n° 7) ;
  - tests « condition gagnée » et « condition perdue ».

**Ce qui devient touché : lignes à retirer ou à réécrire**

Classement de chaque ligne, vérifié dans `releve-regles.md`.

| Ligne | Classement dans le relevé | Ce qu'elle dit et qui tombe |
|---|---|---|
| `cabinets.md:26` | D, « existe déjà » | Fiche client « se tape pour un client qui n'est pas sur PILIQI » ; « la saisie à la main restant possible ». |
| `cabinets.md:31` | C35, pour la condition seulement | « Un cabinet validé crée et travaille ses dossiers non liés avant sa vérification ». C35 garde les dossiers non liés. |
| `equipe-du-cabinet.md:59` | absente | Dossiers « liés ou non », et le foyer fiscal à part. |
| `equipe-du-cabinet.md:60` | D, « existe déjà » | « le dossier naît non lié et ne contient que ce que le cabinet saisit ». |
| `equipe-du-cabinet.md:61` | D, « inchangé » | État « non lié ». La ligne dit déjà que l'acceptation « crée le dossier de ce SIREN » : c'est la voie qui reste. |
| `equipe-du-cabinet.md:69` | D, « existe déjà » | « un client qui n'est pas sur PILIQI la signe hors de PILIQI » (lettre de mission). |
| `demandes-repetees.md:26` | absente | Jeton du « dépôt d'une lettre signée hors de PILIQI ». |
| `emails-audit-fichiers.md:86` | absente | « la lettre de mission signée hors de PILIQI », comme fichier reçu. |
| `production-comptable-du-cabinet.md:16` | D, « existe déjà » | « la comptabilité d'un client non lié ». |
| `missions-du-cabinet.md:18` | D, « existent déjà » | « pour un dossier non lié, la paie et la vie sociale sont des données du cabinet ». |
| `methodes-du-cabinet.md:21` | D, « sans rapport » | « client non lié, ou exercice « Tenue par mon cabinet » ». |
| `facture-electronique.md:28` | D, « existe déjà » | Factures reçues d'autres plateformes « pour ses dossiers non liés ». |
| `declaration-de-tva.md:32` | D, « sans rapport » | « la CA3 d'un dossier non lié se prépare dans la comptabilité du dossier ». |
| `cabinet-hors-des-etablissements.md:40` | D, « existent déjà » | « dossiers non liés et exercices « Tenue par mon cabinet » ». |
| `abonnements-formules.md:28` | C33, pour un autre passage | À la fin du lien, « le cabinet gardant son dossier, sans lien ». C33 ne vise que « Votre comptable » cochée d'office. |

Lignes de la facturation des honoraires, que W29 touche aussi : `cabinets.md:24` et `:25`, `equipe-du-cabinet.md:63` et `:65`, `inscription-et-verification.md:71`.

Lignes du foyer fiscal, toutes absentes du relevé, qui dépendent de Q10 :

- `equipe-du-cabinet.md:59` (déjà ci-dessus) et `missions-du-cabinet.md:46` ;
- `isolation-cabinets.md:54` et `cabinet-hors-des-etablissements.md:39` : le foyer, « dossier du cabinet », ne se lit jamais depuis la société ;
- `comptes-et-equipe.md:66` et `:70` : même règle, côté comptes ;
- `demandes-repetees.md:27` : jeton de « la création d'un dossier de foyer fiscal » ;
- `cabinet-hors-des-etablissements.md:43`, `missions-du-cabinet.md:11` et `CLAUDE.md:50` : le foyer nommé dans un sommaire.

Lignes vérifiées et sans rapport : `equipe-du-cabinet.md:31` (DSN déposée hors de PILIQI), `:49` (lecture de la vigilance), `:67` (contenu de la lettre de mission), `comptabilite.md:15` et `:38` (« Tenue hors de PILIQI »), `tva-exigible-et-regimes.md:30` (lettrage des ventes faites hors de PILIQI), le passage « validée sans lien » de `abonnements-formules.md:28` et de `cabinets.md:52` (société invitée qui n'a pas pris « Votre comptable »).

Hors des règles, les comptes bruts de `grep` (anciennes versions comprises) trouvent « non lié » :

- 40 fois dans 18 fichiers du cahier ;
- 873 fois dans 121 fichiers du plan ;
- 392 fois dans 219 pages de la maquette en cours.

**Conséquences que personne n'a relevées**

1. **Naissance du dossier.**
   - Aujourd'hui le cabinet invite « depuis le dossier du client » (`cabinets.md:44`), et ce dossier naît non lié (`equipe-du-cabinet.md:60`).
   - La décision exclut tout dossier pour un client hors de PILIQI. Il reste la voie que `equipe-du-cabinet.md:61` prévoit déjà : l'acceptation du lien « crée le dossier de ce SIREN ».
   - À dire : d'où part l'invitation (SIREN et adresse e-mail seulement), et ce que voit le cabinet tant qu'elle est ouverte.
2. **Vigilance et lettre de mission.**
   - L'identification du client et sa vigilance se font avant la relation d'affaires (CMF, L. 561-5, à relire). La lettre de mission se signe avant la mission.
   - Le cabinet les enregistre aujourd'hui dans le dossier (`equipe-du-cabinet.md:69`). Le client lié signe dans « Mon cabinet », qui n'existe qu'avec un cabinet lié (`cabinets.md:16`). Le client hors de PILIQI signe hors de PILIQI, et le signataire dépose le PDF signé.
   - Sans dossier avant l'acceptation, la vigilance du premier contact se fait hors de PILIQI, puis se dépose dans le dossier né du lien. Le client ne signe la lettre de mission qu'une fois lié.
   - Avec le dépôt du PDF signé hors de PILIQI (`equipe-du-cabinet.md:69`, `demandes-repetees.md:26`, `emails-audit-fichiers.md:86`) : se retire, ou reste pour une lettre signée avant le lien.
3. **Isolation à la création.**
   - `equipe-du-cabinet.md:60` : « Créer un dossier ne lit jamais les sociétés inscrites ». L'unicité du SIREN ne se révèle à aucun tiers (`CLAUDE.md`, n° 2).
   - Une garde « seulement les clients déjà sur PILIQI », posée à la création d'un dossier ou d'une fiche, dirait qu'un SIREN est inscrit. Seule l'acceptation du lien peut faire naître le travail.
4. **Fin du lien.**
   - `abonnements-formules.md:28` garde le dossier « sans lien ». La production est une donnée du cabinet (`cabinet-hors-des-etablissements.md:39`), et la conservation dure dix ans.
   - À dire : le dossier au lien terminé reste-t-il en lecture seule, sans geste nouveau ?
   - Les factures d'honoraires déjà émises doivent rester corrigeables par un avoir, encaissables et relançables, puisqu'une facture émise se corrige toujours par un avoir (`CLAUDE.md`).
5. **Facture d'honoraires.**
   - Le moteur de vente est celui de toutes les sociétés (`inscription-et-verification.md:71`). La garde « client lié seulement » se pose donc à la création de la fiche client et à l'émission, dans l'établissement du cabinet.
   - Elle lit l'état du lien depuis cet établissement. C'est une lecture nouvelle, à écrire dans `isolation-cabinets.md`.
   - « Nouveau client » à la main tombe dans un établissement d'un cabinet.
6. **Foyer fiscal d'un dirigeant.** Il n'a, par nature, aucun lien avec une société. Faut-il le retirer, ou le rattacher au dossier d'un client lié ?
7. **Cabinet avant sa vérification.** `cabinets.md:31` lui permettait de travailler ses dossiers non liés. Il ne lui reste que son équipe, ses méthodes et ses modèles.
8. **Client lié qui n'a pas pris la fonction.** La « Tenue par mon cabinet » n'existe que « quand le client a « Comptabilité » » (`cabinets.md:16`). Sans dossier non lié, un cabinet ne tient plus dans PILIQI la comptabilité d'un client lié qui n'a que « Votre comptable ». Cela change ce que le client doit acheter : question d'argent (P10).
9. **Client lié suspendu, en impayé ou résilié.** Reste-t-il « déjà sur PILIQI » ? Les règles de suspension du lien existent ; il faut le dire au même endroit.

**À faire**

- Refaire la partie G des quatre relevés sur la décision en vigueur. Elle devient : gratuité sans condition, et retrait du dossier non lié.
- Relever le cahier, le plan et la maquette pour « dossier non lié », « pas sur PILIQI » et « foyer fiscal ».
- Poser Q8 à Q12 (option a) et P10 (prix).

### B2 · Façon de prendre la commission, arrondi et TVA : les trois relevés se contredisent

**Preuve**

- `recherche.md`, § 2.3 : la retenue se fait en centimes entiers ; 0,20 € HT à 8,5 % font 0,217 €. Trois voies sont décrites, aucune n'est choisie.
- `releve-regles.md`, point ouvert 2 : facture du mois ou facture à part, territoire du siège ou de l'établissement. Tout reste ouvert.
- `releve-cahier-plan-etude.md` tranche pourtant :
  - « chaque ligne de commission au territoire de l'établissement » (l. 171, R401) ;
  - « une seule facture par société et par mois … les commissions y sont des lignes » (§ 2.3), avec l'objet `commission_paiement`.
- Territoire : `abonnements.md:51` lit le territoire d'une ligne « à la fin de la période facturée ». Une retenue, elle, se calcule au paiement. Un changement de territoire en cours de mois casse l'égalité entre ce qui est retenu et ce qui est facturé.
- Nature de la facture : `abonnements.md:43` dit que la facture du mois n'est « pas une facture périodique ». `recherche.md` (S15) fonde au contraire la facture des commissions sur la facture récapitulative (CGI, art. 289, I, 3). Ces deux qualifications sont à concilier si les commissions vont sur la même facture.
- Cabinet gratuit : il n'a ni jour compté ni facture du mois de l'abonnement. Ses commissions demandent donc une facture à elles.
- Comptes : `recherche.md` § 3 passe la commission retenue au débit du fournisseur PILIQI (`401`) au versement. A14 l'envoie vers la facture importée, ou en `4711`.

**À faire**

- Obtenir les réponses de l'éditeur à P1, P2 et P5.
- Ramener les trois relevés au même état : des points ouverts, sans rien trancher dans le relevé du cahier.
- Demander à l'expert-comptable de l'éditeur la nature de la facture, et le choix entre `401` et `4711`.

### B3 · Le coût montré dans un établissement : la règle, les relevés et la décision se contredisent

**Preuve**

- `abonnements.md:37` : « aucun écran d'un établissement ne montre l'abonnement, une facture de PILIQI ni le moyen de paiement ». Le relevé des règles en tire C22 et C47 : « vérifier que la page n'y montre ni prix ni bulle ».
- Le relevé des écrans met pourtant la commission dans :
  - l'en-tête de 30 pages « Paiement en ligne » d'un établissement ;
  - la fenêtre du lien (7 pages, PO8).
- La décision veut « l'écran « Paiement par lien » d'un établissement, qui annonce le coût ».
- Les conditions de Stripe Connect (S9, art. 3.1) demandent d'annoncer les frais de la plateforme « clearly and prominently ».
- Avec W29, le propriétaire et chaque compte autorisé à encaisser créent des liens : une annonce dans la fenêtre du lien est lue par des vendeurs.

**À faire**

- Poser Q1 (option a).
- Écrire l'exception à `abonnements.md:37` dans cette même règle.
- Mettre C22, C47 et PO8 d'accord.

### B4 · Ce qui fait naître une commission n'est pas défini, et trois classements sont faux

**Preuve**

- `integrations-et-paiement-en-ligne.md:45` : un litige gagné « est un nouveau paiement de la même facture ». Si la commission naît avec chaque paiement que PILIQI enregistre, elle se compte deux fois, alors que Stripe ne prend pas de nouveau frais.
- `:43`, classée D (« inchangé »), est mal classée. Un lien payé deux fois, ou un paiement au-delà du restant dû, donne deux paiements Stripe, ou un excédent rendu ensuite : deux commissions, ou une commission sur une somme rendue.
- `:51`, classée D (« aucun paiement, donc aucune commission »), est mal classée : la ligne dit l'inverse. Pendant la suspension, les passages déjà ouverts, les contestations et les litiges gagnés s'enregistrent encore.
- `:52` : dans un établissement fermé, ou après les clôtures finales, la notification se garde « sans rien enregistrer », alors que Stripe a déjà pris le frais. C55 voit le cas, sans réponse.
- `:33`, classée D, est mal classée. On paie par lien la facture d'acompte, puis la facture finale : cela fait deux commissions. Dans un cabinet, la provision sur honoraires est un acompte (`paiements-et-avoirs.md:48`, `documents-de-vente.md:109`).

**À faire**

- Reclasser `:33`, `:43` et `:51` en C.
- Poser P3 : ce qui compte, question d'argent.
- Poser Q2 : l'unité technique, le paiement chez Stripe, avec au plus une commission par paiement Stripe.

### B5 · Niveau et clés de la table des commissions

**Preuve**

- Les sources ne proposent pas le même niveau :
  - `releve-regles.md`, point 11 : « Société ou Éditeur » ;
  - la décision (« Plan ») : « niveau Société » ;
  - `releve-cahier-plan-etude.md` § 2.3 : une table de la société avec `etablissement_id`, et une clé `(etablissement_id, paiement_en_ligne_id)` vers une table d'établissement, « aucun précédent relevé ».
- Le protocole (`CLAUDE.md`, n° 2, « Clés ») ne prévoit que deux références : d'un établissement à un établissement, et d'un établissement à la société. Il ne dit rien d'une table de la société qui vise une table d'établissement.
- La commission naît dans la transaction du paiement, traité « depuis le contexte de son établissement » (`integrations-et-paiement-en-ligne.md:62`).
- La tâche de facturation lit déjà des comptes par établissement, une société à la fois (`abonnements.md:92`).
- L'identifiant Stripe qui porte l'unicité n'est pas nommé : session, paiement, charge ou frais `fee_…` ?

**À faire**

- Poser Q3 (option a : table d'établissement).
- Nommer l'objet Stripe qui porte l'unicité.
- Écrire la fiche de la table avant le reste de la base.

### B6 · Les questions d'argent ne sont pas encore posées

**Preuve**

- Ce que l'éditeur a déjà tranché, et qui ne se rediscute pas :
  - la commission vaut pour tout le monde, cabinet compris (« comme pour tout le monde ») ;
  - tout PILIQI est gratuit pour un cabinet ;
  - le plafond reste à 79 € tant qu'il ne dit rien d'autre.
- Ce qui reste ouvert et touche à l'argent :
  - la décision marque « option a » pour ce qu'est une transaction (« chaque paiement réussi par un lien »), mais les cas limites (acompte, litige gagné, paiement en double, trop-perçu, suspension) n'y sont pas ;
  - le remboursement et la contestation : « l'éditeur décide » ;
  - la façon de prendre la commission, sa facture et sa TVA (B2) ;
  - deux points que la décision laisse elle-même ouverts : le nombre de membres du cabinet et la place de ses documents.

**À faire**

- Poser P1 à P10 et P12 sans option recommandée. P11 est une confirmation, non bloquante.
- Ne rien écrire sur les points ouverts avant la réponse.

## 2. À compléter

### 2.1 Lignes de règles oubliées ou à reclasser (hors B1)

| Ligne | Classement | Ce qui manque |
|---|---|---|
| `vitesse-et-tables-de-totaux.md:97` | absente | « rend toujours oui … pour un cabinet … tant que son abonnement ne fixe pas sa place comprise » : jumelle de A39 (`place-des-documents.md:25`), même point ouvert 9. Elle suit P9. |
| `integrations-et-paiement-en-ligne.md:20` | A11, pour ce que PILIQI reçoit seulement | La liste fermée de ce que PILIQI envoie à Stripe (« que le numéro de la facture, le montant, la devise et le nom de l'établissement ») doit recevoir le montant du frais de la plateforme. |
| `integrations-et-paiement-en-ligne.md:33`, `:43`, `:51` | D | Voir B4. |
| `administration-de-l-editeur.md:32` | D | Le forfait propre fixe ses prix un à un, et la commission n'y est pas : P7. |
| `administration-de-l-editeur.md:73` | A22, en partie | « son tableau de bord ne sert qu'aux réglages … jamais … à lire ses paiements ». La page des frais perçus du tableau de bord Stripe de la plateforme liste chaque frais par compte connecté : voir 2.6. |
| `demandes-repetees.md:31` et `:32` | D | Deux gestes nouveaux portent un jeton : l'acceptation de la commission à la connexion, si Q1 a est retenue ; le remboursement d'une commission par l'éditeur, si P4 le prévoit. |
| `emails-audit-fichiers.md:49` | B40 | Ajouter l'acceptation de la commission au journal d'audit de la société. |
| `ecrans.md:68` | absente | La bulle « i » s'ouvre au toucher, au clic et au clavier, sans appel au serveur : la bulle du forfait suit cette règle. Le rappeler dans A2 et B1. |
| `tables-de-la-base.md:225` | absente | Titre « Tables de l'abonnement » : y ranger la fiche de la table des commissions et de ses totaux, ou sous « Paiement en ligne ». À dire avec Q3. |
| `cabinets.md:16` | absente | « N'existent qu'avec un cabinet lié … la « Tenue par mon cabinet », quand le client a « Comptabilité » » : voir B1, conséquence 8. |

### 2.2 Ce que le relevé demande et qui n'a pas d'objet

`developpement.md:18` : « aucune donnée réelle n'existe : on ne garde aucune trace d'un état antérieur ».

- Les demandes suivantes n'ont donc pas d'objet :
  - A6 : « fermer à sa date la ligne de « Paiement par lien » … et chaque période en cours de `fonctions_societe` » ;
  - B21 : « la ligne … se ferme, jamais supprimée » ;
  - B7 : « comment s'annonce sa première mise en place aux sociétés déjà abonnées » ;
  - `recherche.md`, point 12, et l'écran M4.
- Il en va de même pour le dossier non lié : aucun dossier existant à migrer.
- Il suffit que :
  - la ligne de « Paiement par lien » ne se crée jamais ;
  - l'état « non lié » n'entre jamais dans la table des dossiers ;
  - la commission entre dans la première version des conditions générales.
- La règle d'un changement futur de la commission reste à écrire (B6, P6).

### 2.3 Conséquences non tranchées

| Cas | Règle en vigueur | Ce qui manque | Question |
|---|---|---|---|
| Paiement remboursé, en tout ou en partie | `integrations:47` : la société rembourse dans son tableau de bord Stripe ; PILIQI ne fait que le signaler. | PILIQI ne peut pas demander `refund_application_fee` sur un remboursement qu'il ne fait pas. Rendre la commission demande un remboursement du frais par la plateforme (S5), donc un geste de l'éditeur : à deux ? avec journal et jeton ? La part proportionnelle tombe entre deux centimes. | P4 |
| Contestation perdue ou gagnée | `:45` | Stripe ne rend jamais le frais (S6). Un litige gagné est un nouveau paiement dans PILIQI. | P3, P4 |
| Paiement partiel | `:34` : le lien paie tout le restant dû, qui peut n'être qu'une petite part (après un autre mode, un avoir ou une contestation). | La commission est fixe, quel que soit le montant. Stripe impose un minimum pour un paiement en euros (0,50 €, à vérifier) et un frais toujours inférieur au montant (S1). Tests aux deux limites : restant dû au minimum, et juste au-dessous. | test, source |
| Acompte, provision sur honoraires | `:33` ; `paiements-et-avoirs.md:48` | Acompte puis facture finale : deux commissions. | P3 |
| Lien payé deux fois, trop-perçu | `:43`, `:39` | Deux paiements Stripe, ou un excédent rendu. | P3, P4 |
| Société ou établissement suspendu | `:51` ; `abonnements.md:28` (ces jours ne comptent pas) | Une commission est prise un jour qui ne compte pas. | P3 |
| Établissement fermé, clôtures finales | `:52` | Le frais est pris mais rien ne s'enregistre : la ligne de commission naît-elle quand même ? | P3, Q2 |
| Société en impayé | `abonnements.md:68` | Si la commission se facture à part (P1), son impayé suit-il la relance et la suspension ? Pour un cabinet, la suspension coupe tout accès à ses clients liés (`cabinets.md:35`), qui ont pourtant payé. | P8 |
| Facture d'honoraires d'un client dont le lien a pris fin | `cabinets.md:71` (une facture impayée se relance comme toute facture) | Avoir, paiement noté, relance et paiement par lien Stripe (avec sa commission) restent-ils permis après la fin du lien ? | Q9 |
| Territoire qui change en cours de mois | `abonnements.md:51` | La retenue se fait au taux du jour du paiement, la facture au taux de la fin du mois. | P2 |
| Paiement à l'année, forfait propre, prix gardés douze mois | `abonnements-formules.md:47` et `:48` ; `administration-de-l-editeur.md:32` | Rien ne dit si la commission suit ces règles. | P6, P7 |
| Compte Stripe débranché | `integrations:27` et `:46` | Plus aucun événement n'arrive : un remboursement fait chez Stripe n'est plus vu. La commission reste-t-elle due ? | P4 |

### 2.4 Sources manquantes ou douteuses dans `recherche.md`

**Textes jamais lus sur une source officielle**

- S27 (CMF, L. 112-12) vient d'un extrait de moteur de recherche : page non ouverte, numéro non vérifié.
- L. 314-1, III, 7° et L. 521-2 fondent tout « hors des services de paiement » (A10, A45), mais n'ont été lus dans aucun texte officiel (Légifrance refusé). Les lire avant d'écrire A10 et A45.
- CGI, art. 271 (déduction) : cité « non relu ».

**Sources faibles, à relire avant d'en tirer une règle**

- S23 : extrait de moteur de recherche.
- S18 : table de concordance d'un tiers.
- S26, S33 et S34 : sources non officielles.
- S35 : citation reprise de W28, page non relue.

**Points jamais cherchés**

- Le minimum de Stripe pour un paiement en euros, et la règle « frais inférieur au montant » pour un petit restant dû.
- Ce que Stripe fait du frais quand la société rembourse depuis son tableau de bord (non essayé, S5).
- Ce que montre la page des frais perçus du tableau de bord de la plateforme : description et références du paiement (voir 2.6).
- Les mentions du code de commerce pour une facture entre professionnels (L. 441-9 : date de règlement, pénalités, indemnité de 40 €) sur une facture des commissions déjà acquittée. S16 ne cite que le CGI.
- Les taxes locales de Saint-Martin, de Saint-Barthélemy et de Saint-Pierre-et-Miquelon sur un service venu de l'extérieur. La recherche le dit ; elles valent aussi pour l'abonnement.
- B1 : CMF, L. 561-5 (vigilance avant la relation) et L. 561-12 (conservation cinq ans), pour l'invitation refusée ou retirée.

### 2.5 Écrans manquants ou à retirer

- **Dossier non lié, sur la décision en vigueur.** Pages à retirer ou à réécrire, que le relevé des écrans garde comme « conditionnelles » :
  - les 44 pages déjà citées ;
  - les autres pages de la maquette qui contiennent « non lié » : le grep en trouve 219 au total, anciennes versions comprises, à trier ;
  - « Nouveau client » à la main dans un établissement d'un cabinet ;
  - factures reçues d'autres plateformes pour un dossier non lié ;
  - lettre de mission « signée hors de PILIQI ».
- **Dossier, écrans à dessiner :**
  - invitation ouverte (SIREN et adresse seulement, sans dossier) ;
  - dossier au lien terminé (lecture seule) ;
  - refus clair quand on veut facturer un client qui n'est pas lié ;
  - place du foyer fiscal (Q10).
- **Connexion du compte Stripe :** la case d'acceptation de la commission, si Q1 a est retenue, et son refus. Aucune règle ne la porte encore.
- **Espace de l'éditeur :** le geste qui rend une commission, si P4 le prévoit, sa confirmation à deux et son journal. M19 ne parle que de l'avoir.
- **Espace de la société :** le passage d'une ligne de la facture des commissions (M1) à la liste des commissions du mois (M2).
- **Page de l'abonnement du cabinet :** elle dit « gratuit », sans condition ni compteur de clients. Les écrans W28 de l'« Offre cabinet » (SP17 et son simulateur) se reprennent sur cette base.

### 2.6 Tables oubliées et risques d'isolation

**Tables**

- Remboursements de commission, si P4 prévoit de rendre : lignes en ajout seul (montant, date, identifiant Stripe unique du remboursement du frais `fr_…`).
- État de chaque commission (prise, facturée, rendue en partie, rendue), que M16 montre sans qu'aucune table le porte.
- Notifications du compte de la plateforme (`application_fee.*`), si Q5 b est retenue. L'unicité en vigueur est (`compte_paiement_en_ligne`, `evenement`), mais un événement de la plateforme n'a pas de compte connecté à lui : sa clé est à écrire.
- Prix daté de la commission : dans `tarifs_abonnement` ou dans une table à part. A6 le dit ; aucune ligne n'est à fermer (voir 2.2).
- Dossiers du cabinet :
  - l'état « non lié » sort de la contrainte de contrôle des états ;
  - les tables qui ne servaient qu'aux dossiers non liés sortent du plan, ou se rattachent à un dossier lié : comptabilité d'un dossier non lié, paie et vie sociale d'un dossier non lié, factures reçues d'autres plateformes ;
  - à dire selon Q10 : le foyer fiscal.
- Les tables de W28 qui portaient la condition de gratuité (n° 7 et n° 14) sortent du plan.

**Isolation**

- **Colonnes que lit l'éditeur.**
  - Le relevé des règles dit : « société, date, montant, identifiant du paiement, jamais le client ni la facture ».
  - La table proposée par le relevé du cahier porte aussi `etablissement_id`, `paiement_en_ligne_id` et `facture_editeur_id` : de là, une jointure mène à la facture et au client.
  - À écrire :
    - une fonction de la base qui ne rend que les colonnes nommées ;
    - aucune lecture directe de la table depuis l'espace de l'éditeur ;
    - un test d'isolation de cette fonction.
- **Identifiant Stripe à l'écran.**
  - Avec l'identifiant du paiement, un administrateur de la plateforme peut retrouver le paiement chez Stripe.
  - La page des frais perçus du tableau de bord de la plateforme liste chaque frais par compte connecté, contre `administration-de-l-editeur.md:73`.
  - PILIQI envoie à Stripe le numéro de la facture et le nom de l'établissement (`integrations:20`). À vérifier en mode test : se lisent-ils depuis cette page ?
  - Option a :
    - l'écran ne montre qu'une référence de PILIQI (uuid), jamais un identifiant Stripe ;
    - le tableau de bord de la plateforme ne sert qu'aux totaux.
- **Garde « clients sur PILIQI seulement »** (B1, conséquences 3 et 5).
  - Elle ne doit jamais apprendre au cabinet qu'un SIREN est inscrit avant l'invitation (`equipe-du-cabinet.md:60`, unicité du SIREN non révélée).
  - Elle lit l'état du lien depuis l'établissement de facturation du cabinet : la lecture est à écrire dans `isolation-cabinets.md`, avec son test.
- **Page des commissions de la société (M2).** Elle nomme l'établissement et la facture de chaque paiement. Elle ne se montre donc qu'à qui voit tous les établissements, comme la page « Abonnement » (`abonnements.md:37`).

### 2.7 Déontologie

- **La décision en vigueur n'est pas étudiée.**
  - La gratuité ne dépend plus d'aucun client amené : c'est le cas le moins risqué de `recherche.md` § 5.
  - Mais le cabinet ne peut se servir de PILIQI que pour des clients qui paient PILIQI. Il a donc intérêt à y faire venir ses clients.
  - La décision dit « le risque de déontologie disparaît ». Aucun texte lu ne le dit : selon le § 5.3, même une condition neutre « réduit [le risque] sans l'écarter » (ordonnance n° 45-2138, art. 24 ; décret n° 2012-432, art. 146 et 162).
  - Refaire le § 5 pour cette version, et réécrire la question à l'Ordre (§ 5.4).
- **Encaissement pour le compte d'un client.**
  - Encaisser pour un client sur le compte Stripe du cabinet est interdit (S31 ; ordonnance, art. 22).
  - Le cas tombe : le cabinet ne facture que ses honoraires, et seulement à ses clients liés.
  - L'écrire en une ligne, pour que le moteur de vente d'un cabinet n'encaisse que ses propres factures.
- **Information du client.** Le client doit-il savoir que son cabinet utilise PILIQI gratuitement, alors que lui paie « Votre comptable » (§ 5.4) ? La question reste sans réponse ; option a (Q12).

### 2.8 Lignes communes avec W29, en plus de celles du relevé

- **Facturation des honoraires** (déjà dans le relevé : `abonnements-formules.md:20`, `abonnements.md:34`, `cabinets.md:100`, `integrations…:34`). Sur la décision en vigueur, s'y ajoutent :
  - `cabinets.md:24` et `:26`, voisines de `cabinets.md:25` (W29, A8) : W30 retire la fiche tapée, W29 la case « Je facture moi-même ici » ;
  - `equipe-du-cabinet.md:63` et `:65`, et `inscription-et-verification.md:71`, que W29 touche (qui facture) : W30 y ajoute « client lié seulement ».
- **`administration-de-l-editeur.md` :** W29 touche la l. 51 (C28) ; W30 touche les l. 46, 69, 73 et 97 et ajoute l'écran. Même fichier, lignes différentes.
- **`tableau-de-bord.md` :** W29 touche les l. 15 et 33 ; W30 les l. 59 et 91.
- **Effet croisé :** avec W29, le propriétaire crée des liens partout sans case à cocher. L'annonce du coût (B3) est donc lue par plus de comptes.

### 2.9 Tailles des fichiers

- `integrations-et-paiement-en-ligne.md` fait 34 792 caractères. Le texte de la commission (définition, retenue, remboursement, contestation, événements, tests) dépassera vite la marge de 5 208 caractères.
- `abonnements-formules.md` fait 34 475 caractères.
- `cabinets.md` fait 39 471 caractères : retirer le dossier non lié libère de la place, mais la gratuité et la garde « client lié » doivent tenir dans 529 caractères de marge.
- Option a (Q7) : un fichier de règles à part pour la commission, avec ses `paths` et sa ligne au sommaire de `CLAUDE.md`.

## 3. Questions à l'éditeur

### 3.1 Prix et argent : réponse obligatoire, aucune option recommandée

- **P1. Façon de prendre la commission :**
  - retenue par Stripe sur chaque paiement, puis facture du mois déjà réglée ;
  - facture du mois, prélevée comme l'abonnement ;
  - autre.
- **P2. Si la commission est retenue : le montant dans un territoire à 8,5 %** (0,217 € TTC). Quatre façons possibles :
  - retenir 21 ou 22 centimes, et régler l'écart sur la facture du mois ;
  - retenir un montant qui varie pour suivre le total exact ;
  - retenir 0,20 € et facturer la TVA à part ;
  - autre.

  À dire aussi : le taux d'un paiement quand le territoire change en cours de mois.
- **P3. Ce qui compte comme une transaction.** Pour chacun de ces cas, une commission ou aucune :
  - paiement d'une facture d'acompte (ou d'une provision sur honoraires), puis de la facture finale ;
  - paiement qui couvre plusieurs factures (trop-perçu imputé) ;
  - deuxième paiement de la même facture ;
  - litige gagné (nouveau paiement dans PILIQI, aucun nouveau paiement chez Stripe) ;
  - paiement reçu pendant une suspension ;
  - paiement reçu dans un établissement fermé, ou après les clôtures finales.
- **P4. Paiement remboursé ou contesté.**
  - Cas visés : remboursement total, partiel ou d'un trop-perçu ; contestation perdue ou gagnée.
  - La commission est-elle rendue en tout, rendue au prorata, ou gardée ?
  - Qui la rend : l'éditeur, d'office ou sur demande ?
- **P5. Facture des commissions.**
  - Lignes sur la facture du mois de l'abonnement, ou facture à part ?
  - Une facture chaque mois pour une société payée à l'année ?
  - Facture d'un cabinet gratuit, qui n'a pas de facture d'abonnement ?
- **P6. La commission et les règles des prix.** Pour chaque règle, oui ou non :
  - remise de 15 % à l'année ;
  - prix gardé douze mois après la validation ;
  - préavis de trois mois avant une hausse ;
  - commission hors du plafond de 79 €, à confirmer.
- **P7. Forfait propre :** l'éditeur peut-il fixer pour une société une commission différente, 0 € compris ?
- **P8. Impayé de commissions, si elles se facturent à part :**
  - Relance, mise en demeure et suspension, comme pour l'abonnement ?
  - Pour un cabinet, la suspension coupe l'accès à tous ses clients liés (`cabinets.md:35`).
- **P9. Cabinet gratuit : les deux points que la décision laisse ouverts.**
  - Membres de l'équipe : sans limite, ou une limite de combien ?
  - Place des documents : sans limite, ou une place comprise de quelle taille ? Le choix commande aussi `vitesse-et-tables-de-totaux.md:97` et `place-des-documents.md:25`.
- **P10. Client lié qui n'a pas pris la fonction.**
  - Le cabinet ne tient la comptabilité d'un client lié que quand celui-ci a « Comptabilité » (`cabinets.md:16`). Il ne tient sa paie et sa vie sociale que sous les partages « paie » et « juridique » de ce client (`missions-du-cabinet.md:18`).
  - Sans dossier non lié, un client qui n'a que « Votre comptable » oblige son cabinet à tenir ses livres hors de PILIQI. Est-ce voulu ?
  - Sinon, quoi : le cabinet peut tenir dans le dossier la comptabilité d'un client lié sans « Comptabilité », ou « Votre comptable » comprend alors autre chose.
- **P11. Plafond (confirmation, non bloquante).** Il reste à 79 € HT par mois tant que l'éditeur ne dit rien d'autre. À lui signaler : sans « Paiement par lien », le forfait et les huit fonctions font 82 €. Le plafond ne joue plus que si une société prend tout, et pour 3 € au plus.
- **P12. Offre au client invité par son cabinet** (W28, QCAB5 : 3 mois offerts). La décision la range parmi ce qui « change » dans l'« Offre cabinet » à reprendre, sans dire si elle reste. Gardée, changée ou retirée ?

### 3.2 Autres questions : option a recommandée

- **Q1. Où s'annonce le coût.**
  - a) À ces endroits :
    - carte et page publique, avec la bulle « i » ;
    - conditions générales ;
    - fenêtre de connexion du compte Stripe, avec une case d'acceptation gardée (jeton, journal d'audit) ;
    - page « Intégrations » ;
    - page « Paiement en ligne » de l'établissement, lue par le propriétaire et le responsable (`ecrans.md:96`).

    Jamais dans la fenêtre du lien ni dans l'envoi, que lisent les vendeurs. L'exception s'écrit dans `abonnements.md:37`.
  - b) Aussi dans la fenêtre du lien.
  - c) Seulement dans l'espace de la société.
- **Q2. Unité technique de la commission.**
  - a) Le paiement chez Stripe, c'est-à-dire une session payée :
    - unicité dans la société sur sa référence Stripe ;
    - la commission s'écrit dans la transaction qui enregistre le paiement confirmé, ou seule si le paiement ne s'enregistre pas (`integrations:52`) ;
    - un litige gagné n'écrit pas de commission.
  - b) Chaque ligne de paiement de PILIQI.
- **Q3. Table des commissions.**
  - a) Une table d'établissement :
    - `BelongsToEtablissement`, avec `societe_id` ;
    - clé composée vers `paiements_en_ligne` ;
    - unicités dans l'établissement et dans la société ;
    - totaux du mois dans une table de la société ;
    - l'éditeur lit par une fonction de la base qui ne rend que la société (uuid), le mois, le nombre, le montant HT et l'état.
  - b) Une table de la société avec `etablissement_id`, sans précédent.
  - c) Une table de l'éditeur.
- **Q4. Écran de l'éditeur.**
  - a) Un onglet « Commissions » dans « Abonnements et factures », qui ne change aucune autre page :
    - il ne montre que la référence de PILIQI, jamais un identifiant Stripe ;
    - chaque lecture s'inscrit au journal de l'éditeur ;
    - le tableau de bord Stripe de la plateforme sert aux seuls totaux.
  - b) Une entrée de menu, qui change 147 pages.
- **Q5. Source de la commission.**
  - a) L'événement du paiement du compte connecté, puisque le frais est fixé à la création de la session. Les événements `application_fee.*` de la plateforme ne servent pas, ou seulement au rapprochement de chaque nuit.
  - b) Les événements de la plateforme.
- **Q6. Charge chez la société.**
  - a) Type « Frais bancaires », compte `6278`. La part du versement reste en `4711`, avec son propre motif, jusqu'à la facture du mois. À faire confirmer par un expert-comptable.
  - b) Fournisseur PILIQI `401` au versement (`recherche.md` § 3).
- **Q7. Fichier des règles.**
  - a) Un fichier de règles à part pour la commission, avec des renvois courts depuis `integrations-et-paiement-en-ligne.md`, `abonnements.md` et `administration-de-l-editeur.md`.
  - b) Tout dans les fichiers existants.
- **Q8. Naissance du dossier.**
  - a) Pas de dossier avant l'acceptation :
    - le cabinet invite depuis une fenêtre « Inviter un client », avec le SIREN et l'adresse e-mail seulement ;
    - l'invitation ouverte se lit dans la liste des invitations, sans dossier ;
    - le dossier naît à l'acceptation du lien, comme `equipe-du-cabinet.md:61` le prévoit déjà ;
    - la vigilance du premier contact se fait hors de PILIQI, puis se dépose dans le dossier né du lien ; le client signe la lettre de mission dans « Mon cabinet » ;
    - le dépôt d'une lettre signée hors de PILIQI se retire.

    Rien ne lit les sociétés inscrites avant le geste « Inviter ».
  - b) Un dossier « en invitation » qui tient le SIREN, l'adresse, l'identification, la vigilance et le projet de lettre de mission, gardé cinq ans en lecture seule si l'invitation est refusée ou retirée. C'est une exception à « ni dossier » de la décision : elle demande le oui de l'éditeur.
- **Q9. Fin du lien.**
  - a) Le dossier passe « au lien terminé », en lecture seule : production, livrables, copie des échanges, sans geste nouveau, gardé dix ans. Les factures d'honoraires déjà émises restent :
    - corrigeables par un avoir ;
    - payables (paiement noté, lien Stripe avec sa commission) ;
    - relançables.

    Aucune nouvelle facture.
  - b) Toute facture se bloque à la fin du lien (contraire à la règle des avoirs).
- **Q10. Foyer fiscal d'un dirigeant.**
  - a) Gardé, rattaché au dossier d'un client lié ; il suit son lien (lecture seule à la fin).
  - b) Retiré de PILIQI.
- **Q11. Ce que veut dire « déjà sur PILIQI ».**
  - a) Un lien actif par « Votre comptable ». Un client suspendu ou en impayé garde son lien selon les règles de suspension qui existent. Un client résilié, ou qui retire « Votre comptable », finit le lien (Q9).
  - b) Toute société abonnée, liée ou non.
- **Q12. Ordre des experts-comptables et information du client.**
  - a) Envoyer avant le lancement la question écrite de `recherche.md` § 5.4, réécrite pour la gratuité sans condition. Dire dans les conditions générales que l'accès du cabinet est gratuit.
  - b) Ne rien envoyer.
- **Q13. Texte de la bulle.**
  - a) « Chaque paiement réussi par un lien : 0,20 € HT pour PILIQI, en plus des frais de Stripe. » Partout, écrire « par paiement en ligne », pour ne pas confondre avec les factures en plus, à 0,20 € HT aussi.
  - b) Un autre texte.
