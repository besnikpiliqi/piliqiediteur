---
paths:
  - "app/Domain/Tva/**/CreditDeTva*"
  - "app/Domain/Tva/**/Prorata*"
  - "app/Domain/Tva/**/RemboursementCreditTva*"
  - "app/Filament/Societe/**/CreditDeTva*"
  - "app/Filament/Societe/**/Prorata*"
  - "tests/**/CreditDeTva*"
  - "tests/**/Prorata*"
  - "database/migrations/*_create_credits_de_tva_table.php"
  - "database/migrations/*_create_prorata_deduction_table.php"
  - "database/migrations/*_create_remboursements_credit_tva_table.php"
---

# Crédit de TVA et prorata

Société mixte et prorata de déduction, report du crédit de TVA et demandes de remboursement, crédit de TVA de départ et sa vérification.

## Boutons qui l’ouvrent

- « Crédit de TVA, remboursement et prorata (depuis « TVA ») » (page hors menu) : Qui voit la TVA de la société : propriétaire, administrateur de tous les établissements et, dans le dossier, le comptable
- « Indiquer mon crédit de TVA de départ » (page hors menu) : Propriétaire et comptable qui voit la TVA de la société, aussi depuis l’administration de la société d’un cabinet

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Noter la décision | N10.2 | La fenêtre, avec la double authentification, note la décision du service des impôts sur la demande de remboursement, avec ses parts. | `remboursements_credit_tva`, `ecritures`, `lignes_ecriture`, `soldes_comptes_jour`, `lignes_a_lettrer`, `fichiers_en_controle_societe`, `declarations_fiscales` | PRR32, PRR33, CPT26 |
| Corriger avec un motif | N10.3 | La fenêtre corrige le prorata définitif avec un motif, et les régularisations se recalculent depuis lui. | `prorata_deduction`, `tva_collectee_des_cadeaux`, `ecritures`, `lignes_ecriture`, `soldes_comptes_jour`, `lignes_a_lettrer` | PRR18, CPT58 |
| Enregistrer (crédit de départ) | N10.3, N17.1, N3.5, R13.1 | Enregistre le crédit de TVA de départ saisi ou modifié. | `credits_de_tva` | PRR42, PRR43, PRR45 |
| Enregistrer (prorata prévisionnel) | N10.3, N17.1, N3.5, R13.1 | Enregistre les ventes prévues et le prorata prévisionnel de l’année. | `prorata_deduction` | PRR17 |
| Donner mon accord | N17.1 | La fenêtre, avec la double authentification, donne l’accord du propriétaire sur la CA3 préparée, avec le compte et le montant de chaque télérèglement. | `declarations_fiscales` | DTV36, DTV48 |
| Poser une question | N17.1 | La fenêtre pose au comptable une question à la place de l’accord, avec la double authentification. | `declarations_fiscales` | DTV36 |
| Descendre | N3.5 | Descend une carte de graphique et garde l’ordre choisi. | `users` | TDB79 |
| Retirer | N3.5 | Retire une carte de graphique et garde le choix. | `users` | TDB79 |
| Monter | N3.5 | Monte une carte de graphique et garde l’ordre choisi. | `users` | TDB79 |
| Confirmer le prorata définitif | N10.3 | Confirme le prorata définitif : chaque ligne mixte de l’année reçoit sa régularisation. | `prorata_deduction`, `tva_collectee_des_cadeaux`, `ecritures`, `lignes_ecriture`, `soldes_comptes_jour`, `lignes_a_lettrer` | PRR18, CPT58 |
| Le dire non représentatif | N10.3 | Dit le prorata de l’année précédente non représentatif : le prévisionnel s’applique. | `prorata_deduction` | PRR17 |
| Enregistrer la correction | N10.3 | Dans la fenêtre de « Corriger avec un motif », enregistre le prorata corrigé. | `prorata_deduction`, `tva_collectee_des_cadeaux`, `ecritures`, `lignes_ecriture`, `soldes_comptes_jour`, `lignes_a_lettrer` | PRR18, CPT58 |

### Sans effet

- Choisir le régime de TVA
- Télécharger
- Télécharger le détail
- Modifier
- Saisir le prévisionnel
- Indiquer mon crédit de TVA
- Saisir
- Saisir le code du courrier recommandé
- Ajouter un établissement
- Ajouter votre équipe
- Modifier mon crédit de TVA
- Connecter

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| N10.2 | `images-module-10/N10.2-aucune-demande`, `images-module-10/N10.2-decision-notee`, `images-module-10/N10.2-fenetre-noter-la-decision`, `images-module-10/N10.2-fenetre-parts-differentes`, `images-module-10/N10.2-fenetre-periode-sans-la-part`, `images-module-10/N10.2-janvier-credit-de-l-annee`, `images-module-10/N10.2-remboursement-demande`, `images-module-10/N10.2-remboursement-sous-le-seuil`, `images-module-10/N10.2-societe-suspendue` | Remboursement du crédit de TVA ; La demande ; La décision notée ; Historique |
| N10.3 | `images-module-10/N10.3-fenetre-corriger-avec-un-motif`, `images-module-10/N10.3-fenetre-modifier-credit-tva-depart`, `images-module-10/N10.3-fenetre-modifier-credit-tva-depart-apres`, `images-module-10/N10.3-fenetre-previsionnel`, `images-module-10/N10.3-immobilisations`, `images-module-10/N10.3-prorata-definitif-a-confirmer`, `images-module-10/N10.3-prorata-en-cours`, `images-module-10/N10.3-prorata-premiere-annee`, `images-module-10/N10.3-prorata-regularisation-en-baisse` | TVA ; Prorata définitif de 2027 ; TVA de novembre 2027 · CA3 ; Déclaration CA3 · calculée en direct depuis la comptabilité ; Comment ce montant est calculé ; Règles appliquées ; Votre crédit de TVA ;… |
| N17.1 | `images-module-17/N17.1-saisie-ou-modification-credit-tva-societe-son-pr`, `images-module-17/N17.1-saisie-ou-modification-credit-tva-societe-son-pr-apres` | TVA ; TVA de novembre 2027 · CA3 ; Déclaration CA3 · calculée en direct depuis la comptabilité ; Comment ce montant est calculé ; Règles appliquées ; Votre crédit de TVA ; Déclarations de TVA 2027 |
| N3.5 | `images-module-03/N3.5-saisie-ou-modification-credit-tva-depart-societe`, `images-module-03/N3.5-saisie-ou-modification-credit-tva-depart-societe-apres` | LEBRUN MOBILE ; Bonjour N. Lebrun ; À faire ; Vos premières étapes ; Chiffre d’affaires HT par mois ; TVA à payer par mois (estimation) ; Chiffre d’affaires par établissement ; Vérification de la soc… |
| R13.1 | `images-module-13/R13.1-credit-de-tva-de-depart-societe-du-cabinet`, `images-module-13/R13.1-credit-de-tva-de-depart-societe-du-cabinet-apres` | Cabinet Exemple ; Bonjour Claire D. ; À faire ; Vérification de la société ; Vos établissements |

## Boutons qui ouvrent

- « i » (N10.2)
- « Votre TVA avant PILIQI : avez-vous un crédit de TVA ? » (N3.5) : N3.5 · Indiquer mon crédit de TVA · PILIQI
- « Voir les chiffres » (N3.5)

## Mène à

- `acces/connexion` : « Déconnexion »
- `cabinet/accueil` : « Annuler », « Fermer »
- `cabinet/echanges` : « Poser une question »
- `etablissement/factures` : « 2 »
- `etablissement/tableau-de-bord` : « 2 brouillons de facture · 1 devis qui expire · 1 achat à valider · 1 pièce du fournisseur… »
- `societe/cabinet-comptable` : « Cabinet Exemple »
- `societe/comptes` : « Ajouter votre équipe »
- `societe/declaration-ca3` : « Annuler », « Donner mon accord », « Fermer », « TVA »
- `societe/etablissements` : « Ajouter un établissement »
- `societe/integrations` : « Connecter »
- `societe/tableau-de-bord` : « Annuler », « Fermer »
- `societe/tva` : « Annuler », « Fermer »
- `societe/verification` : « Saisir le code du courrier recommandé »

## Tables

- `credits_de_tva` : le crédit de TVA de départ, lu sur une déclaration que la société a déposée, d'où part la chaîne du report.
- `prorata_deduction` : le prorata de déduction d'une société mixte pour une année civile, prévisionnel puis définitif.
- `remboursements_credit_tva` : la demande de remboursement d'un crédit de TVA que porte la ligne 26 d'une déclaration, et la décision du service des impôts.

## Lot

- L35

## Fichiers communs

- `commun/isolation`, `commun/isolation-espace-de-la-societe`, `commun/developpement-et-securite`, `commun/ecrans-et-gestes`, `commun/emails-audit-et-fichiers`, `commun/conservation`, `commun/vitesse-et-tables-de-totaux`, `commun/outillage`, `commun/demandes-repetees`, `commun/ecritures-comptables`, `commun/versions-des-regles-fiscales`, `commun/organisation`, `commun/tables-de-la-base`, `commun/securite-de-la-base`, `commun/fichiers-recus-et-place`, `commun/fonctions-de-la-societe`, `commun/ce-que-voit-un-cabinet`

## Règles

### Prorata et crédit de TVA

- [PRR12] Société mixte : prorata de déduction (bases dont la TVA est devenue exigible, arrondi par excès et prévisionnel de la première année, comme l'impose la loi)
  - [PRR13] Est mixte une société au réel normal ou au régime simplifié agricole qui a déclaré au moins un motif d'exonération sans droit à déduction (voir « Prix et TVA des ventes ») ; aucune autre n'a de prorata ; il vient avec la fonction « Charges » et s'ouvre depuis la page « Charges » comme depuis la page « TVA » (décision de Claude, option recommandée).
  - [PRR14] Chaque ligne de ses charges dit à quelles ventes elle sert : aux ventes taxées (sa TVA déductible proposée reste celle de sa nature), aux ventes exonérées par un motif sans droit à déduction (aucune) ou aux deux, « mixte », proposé d'office (celle de sa nature × le prorata), avec une phrase grise qui le dit.
  - [PRR15] Le prorata d'une année civile est le rapport de deux sommes en centimes, sur les bases hors TVA de tous ses établissements dont la TVA est devenue exigible dans l'année (CIBS L. 223-12), comptées comme les compte `TvaDeLaPeriode` : une livraison de biens à sa livraison, un service à chacun de ses encaissements, par sa base gardée, ou à sa facture sous l'option pour les débits, une opération exonérée au moment où sa TVA l'aurait été, avoirs déduits à la date où ils minorent la TVA ; celles qui ne portent pas un motif d'exonération sans droit à déduction, ce que dit le motif (export, livraison intracommunautaire et ventes exonérées d'office en Guadeloupe, en Martinique et à La Réunion, pain et riz et produits de première nécessité, qui ouvrent droit à déduction, BOI-TVA-GEO-20-20, § 3, comprises), sur toutes ; ni les débours, ni la taxe de séjour, ni les dépôts de garantie, ni les ventes d'un établissement hors des territoires de la TVA n'y entrent ; une vente sur la marge y entre pour tout son chiffre d'affaires hors taxe, jamais pour sa seule marge (CGI, ann. II, art. 206, IV, 2, 9° ; BOI-TVA-DED-20-10-20, § 80) (un service facturé le 15/12/2027 et payé le 10/01/2028 compte en 2028) (décision de Claude, option recommandée).
  - [PRR16] Le prorata est le rapport de ses deux sommes, arrondi par excès au centième (directive 2006/112/CE, art. 175 ; CGI, annexe II, art. 206, V, 2, relu avec la partie réglementaire du CIBS au lot qui le code) ; la TVA déductible d'une ligne mixte est sa TVA × le pourcentage de sa nature × ce prorata, arrondie une seule fois (60 000,00 € de ventes taxées et 40 000,00 € d'exonérées : 60 % ; 6 012 000,00 € et 3 988 000,00 € : 0,6012, soit 61 % ; une électricité mixte de 240,00 € TTC à 20 % porte 40,00 € de TVA, dont 24,00 € déductibles à 60 %, 24,40 € à 61 %).
  - [PRR17] En cours d'année, une ligne prend le prorata de l'année précédente ; sans lui (première année, année précédente sans vente), ou quand qui valide les charges le dit non représentatif, elle prend le prorata prévisionnel (L. 226-7) : les deux sommes prévues de l'année, saisies par qui valide les charges, PILIQI proposant celles des ventes de l'année en cours ; aucune ligne mixte ne se valide avant qu'il existe (prévisionnel de 60 % : un ordinateur mixte qui porte 200,00 € de TVA en déduit 120,00 €).
  - [PRR18] L'année finie, le prorata définitif se calcule ; qui valide les charges le confirme, ou le corrige avec un motif, ce que son « À faire » demande ; sa confirmation crée, pour chaque ligne mixte de l'année, une régularisation qui la désigne, sur la déclaration en cours : sa TVA déductible au prorata définitif, arrondie une fois, moins celle déjà déduite, jamais une TVA recalculée sur un total ; une année sans aucune vente garde le prorata que ses lignes ont pris, sans régularisation (décision de Claude, option recommandée) ; elle se fait au plus tard sur la déclaration déposée avant le 25 avril de l'année suivante, délai relu au lot qui le code.
  - [PRR19] L'option de L. 223-15 et les secteurs distincts de L. 223-16 et suivants ne sont pas gérés : une société qui y est tenue corrige le prorata définitif avec un motif ; PILIQI compte toute vente comme son activité habituelle (L. 223-13), et une opération que L. 223-14 exclut du calcul se retire par la même correction.
  - [PRR20] Le prorata, le prévisionnel, la marque « mixte » et la TVA déductible d'une ligne mixte ne se voient et ne se changent que par qui voit la TVA de la société, dans l'espace de la société ou le dossier du client ; pour tout autre compte, une ligne mixte montre sa TVA sans part déductible (« TVA déductible fixée par la société »), et les totaux qui la comptent le disent.
  - [PRR21] Le prorata, son prévisionnel, ses confirmations et ses régularisations sont des données de la société (`BelongsToSociete`), lues sur les ventes de ses seuls établissements, filtrées par `societe_id` ; chaque geste porte son jeton de demande répétée et s'inscrit au journal d'audit de la société (catégorie « opérations »).
  - [PRR22] Chaque immobilisation d'une société mixte, ligne de charge cochée « Immobilisation », se liste sur la carte du prorata avec « Régularisation annuelle à faire par votre comptable jusqu'en [année] », la cinquième année de la période qui commence l'année de son acquisition, la vingtième pour un immeuble (CGI, ann. II, art. 207, II ; BOI-TVA-DED-60-10, § 20) ; PILIQI ne calcule pas cette régularisation (décision de Claude, option recommandée).
- [PRR23] Report du crédit de TVA
  - [PRR24] Au réel normal, le crédit de TVA se reporte.
  - [PRR25] Pour chaque période (le mois, ou le trimestre civil au trimestriel, ses trois mois additionnés), la TVA de la période moins le crédit reporté de la période d'avant est, positive, la TVA à payer, négative, le crédit à reporter sur la période suivante.
  - [PRR26] Le crédit reporté d'une période (ligne 22 de sa CA3) est la ligne 27 de la CA3 déposée ou notée de la période d'avant (crédit à reporter), ou, pour la période qui suit celle de la déclaration de départ, le crédit de départ ; la chaîne calculée ne sert qu'aux périodes dont la CA3 n'est ni déposée ni notée, en repartant de la dernière, et un écart entre elle et une CA3 déposée ou notée s'affiche.
  - [PRR27] La réelle et l'estimation ont chacune leur chaîne, en centimes, sans jamais recalculer la TVA d'un total.
  - [PRR28] L'estimation d'une période se montre dès qu'elle change son résultat, par ses charges à valider ou par le crédit estimé qu'une période d'avant lui reporte, jamais pour une période déclarée ni pour celle de la déclaration de départ.
  - [PRR29] La chaîne part de la période de l'arrivée de la société dans PILIQI (le jour de sa création), quelle que soit la période affichée, lit pour chaque période le régime en vigueur et se calcule à chaque affichage, rien n'étant gardé d'autre que les déclarations du crédit de départ et les CA3 déposées ou notées.
  - [PRR30] Au trimestriel, le résultat d'un trimestre compte toujours ses trois mois (ceux déjà commencés pour le trimestre en cours), quel que soit le mois choisi ou la fin de la période affichée.
  - [PRR31] Le report du crédit ne se montre que sur une TVA qui compte toute la société (tous ses établissements des territoires de la TVA, et ses charges de « Toute la société »), jamais dans le panneau d'un établissement ni sur un seul établissement choisi, qui disent « sans le report du crédit de TVA ».
  - [PRR32] Une demande de remboursement (ligne 26) sort son montant de la chaîne du report, avec ses états : demandée, accordée, refusée, annulée (voir ci-dessous) ; tant que le lot du code de la TVA ne l'a pas codée, les remboursements de crédit demandés n'y sont pas, ce que dit une phrase grise.
  - [PRR33] La part d'un remboursement refusée pour irrecevabilité de la demande en la forme, seuil non atteint compris, revient au crédit à reporter, sur la ligne 22 de la déclaration qui suit la décision de rejet ; une part refusée au fond ne revient pas ; une part que le service des impôts impute sur une dette fiscale de la société est accordée, sans être versée, et se note à part (notice 3310-CA3, ligne 22 ; CGI, ann. II, art. 242-0 E) ; son écriture, au journal `TV`, à la date de la décision, crédite `44583` des parts non versées : au débit, `44567` pour la part refusée en la forme, `6352` pour la part refusée au fond et le compte de la dette pour la part imputée, l'opération de banque soldant la part versée ; la décision se note, par le propriétaire ou le comptable qui voit la TVA de la société comme pour une CA3 notée, avec la réponse de l'administration, pièce facultative contrôlée comme tout fichier reçu, et dit la période dont la CA3 reprend la part refusée en la forme : une période déjà notée, dont la ligne 27 la comprend, ou une période pas encore déclarée, dont la CA3 que PILIQI prépare la reprend sur sa ligne 22, une préparation pas encore télétransmise revenant alors à reprendre ; une CA3 déjà déposée ou notée ne change jamais ; quand la ligne 26 d'une période change (une CA3 télétransmise qui remplace une note), sa demande s'annule avec sa décision, gardées en historique, et une nouvelle demande naît du nouveau montant (décision de Claude).
  - [PRR34] Seuil d'une demande, au réel normal (CGI, ann. II, art. 242-0 C ; notice 3310-CA3, ligne 26) : au moins 760 € au titre d'un mois de janvier à novembre ou d'un des trois premiers trimestres, au moins 150 € au titre de décembre ou du quatrième trimestre ; la CA3 que prépare le comptable refuse une ligne 26 sous ce seuil : « Un remboursement demande au moins 760 € en cours d'année, ou 150 € sur la déclaration de décembre ou du quatrième trimestre. » ; une CA3 déposée ou notée garde la sienne, avec cet avertissement, sa demande pouvant être refusée en la forme ; le crédit demandé ne s'impute plus (art. 242-0 E) ; une seule demande non annulée par période (décision de Claude) ; la demande se fait par le formulaire n° 3519, que PILIQI prépare avec la CA3 : il part avec elle quand elle se télétransmet, et se joint à celle que la société dépose elle-même (BOI-TVA-DECLA-20-30-10-20).
  - [PRR35] Au choix d'un régime sans TVA, la fenêtre du choix dit, sans montant, que le crédit de TVA qui reste peut être remboursé en entier, sur demande au service des impôts (CGI, ann. II, art. 242-0 G) ; la page TVA, vide sous ces régimes, n'en dit rien (décision de Claude).
- [PRR36] Crédit de TVA de départ
  - [PRR37] La société indique le crédit de TVA de l'une de ses déclarations déposées, pour une période de son choix depuis celle de son arrivée, une fois cette période terminée : son solde, négatif pour un crédit, 0 € sans crédit.
  - [PRR38] Un solde positif est refusé : « Une TVA à payer de votre déclaration a été payée avec elle : elle ne se reporte pas. Saisissez votre crédit en négatif, ou 0 € si vous n'en avez pas. »
  - [PRR39] La déclaration la plus récente de la cadence du régime en vigueur à sa période sert de point de départ : sa période prend ce crédit pour crédit à reporter, et chaque période suivante part de lui.
  - [PRR40] Une société à l'exercice décalé (voir « TVA exigible et régimes de TVA », « Fin du régime simplifié ») prend pour déclaration de départ sa dernière CA12E : son crédit à reporter est le crédit de départ, et la chaîne part de sa première CA3.
  - [PRR41] Tant qu'aucune n'est indiquée, la TVA est une estimation sans crédit déclaré, et rien ne se bloque.
  - [PRR42] L'indiquent et le changent le propriétaire et le comptable qui voit la TVA de la société (voir « Déclaration de TVA », « Page « TVA » ») : dans le cabinet lié, son propriétaire et, dans l'équipe du dossier de ce client, le signataire, le chef de mission et le collaborateur comptable ; ou l'expert-comptable déclaré ; jamais un administrateur, un responsable, un vendeur ni un observateur (condition de la TVA de la société : décision de Claude).
  - [PRR43] Le comptable le confirme ou le corrige avec un motif obligatoire, et ce qu'il saisit naît vérifié.
  - [PRR44] Quand la société a une CA3 notée de la période d'avant son arrivée, PILIQI compare le crédit de départ à sa ligne 27 et montre l'écart au comptable (décision de Claude).
  - [PRR45] Saisi par le propriétaire, il est « à vérifier par votre comptable » quand la société en a un, « non vérifié par un comptable » sinon, son état se lisant à chaque affichage ; il repasse à vérifier quand le propriétaire le change.
  - [PRR46] Chaque geste porte son jeton de demande répétée et s'inscrit au journal d'audit de la société (catégorie « opérations », anciennes et nouvelles valeurs) ; une déclaration ne s'efface jamais (la base le garantit).
  - [PRR47] Une société suspendue, résiliée, révoquée ou close ne fait plus que les consulter, et rien ne lui demande plus d'en indiquer une.
  - [PRR48] Une société membre d'un assujetti unique n'en a pas, le représentant du groupe déclarant sa TVA (la base le refuse aussi).
  - [PRR49] La période de l'arrivée, commencée avant PILIQI : la page TVA estime la seule part passée dans PILIQI, marquée « partielle », et dit que la société et son comptable complètent le reste hors de PILIQI.
