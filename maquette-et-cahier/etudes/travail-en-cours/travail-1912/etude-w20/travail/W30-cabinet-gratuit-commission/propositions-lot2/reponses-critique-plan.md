# W30 · lot 2 · réponses à la critique adverse du plan

Les seize défauts de `critique-plan-lot2.md` sont corrigés, aucun n'est rejeté :
- les deux défauts bloquants (A1, A2) ;
- les treize défauts non bloquants (B1 à B13) ;
- l'outil de contrôle (partie C).

Les remarques mineures sont corrigées aussi, sauf une, laissée avec sa raison.

Fichiers changés :
- `travail/generer_plan.py`, puis `plan-lot2.json` régénéré : 83 entrées, avec le nouveau point eq44 ;
- `travail/textes_cb.py`, nouveau : les textes exacts des douze points de `cabinets.md` ;
- `travail/generer_couverture.py`, puis `couverture-lot2.tsv` régénéré : 986 lignes, avec une ligne par défaut de la critique ;
- `questions-lot2.md` : QW30-9 et QW30-10 ajoutées, QW30-7 et E1 mis à jour ;
- `outils/controle.py`, `outils/fabriquer_essais.py` et `outils/essayer.py` ;
- dans `../decisions-de-claude.md`, la seule ligne K7, que la critique demande de corriger en premier.

## A1 · Budget de `cabinets.md`

**Correction.** Chaque point cb porte maintenant :
- son texte exact, dans le champ `apres_exact`, qui remplace la ligne entière ;
- son écart en caractères, marques comprises, dans le champ `ecart`.

`generer_plan.py` calcule ces écarts sur la ligne lue au dépôt et en fait la somme. Il s'arrête si cette somme dépasse 450.

La phrase fausse (« pas plus de 300 caractères ») est retirée. Chaque point dit maintenant le budget calculé.

| Point | Écart | Marque du texte ajouté |
|---|---|---|
| cb17 | +40 | aucune : un renvoi, sans règle |
| cb24 | +25 | celle de la ligne, « (décision de l'éditeur, précisée par Claude, option recommandée) », qui couvre l'ajout « à ses seuls clients liés » (décision de l'éditeur) |
| cb26 | −78 | « (décision de l'éditeur) » sur la naissance de la fiche, puis « (décision de Claude, option recommandée, QW30-10) » |
| cb31 | 0 | aucune (voir ci-dessous) |
| cb34 | +88 | « (décision de Claude, option recommandée) » |
| cb35 | −18 | celle de la ligne (seul le renvoi change) |
| cb39 | +12 | aucune (voir ci-dessous) |
| cb43 | +126 | « (décision de Claude, option recommandée) » |
| cb44 | +116 | « (décision de l'éditeur, précisée par Claude, option recommandée) » |
| cb51 | 0 | « (décision de l'éditeur, précisée par Claude, option recommandée) » |
| cb71 | +68 | « (décision de Claude, option recommandée) » sur l'ajout ; « (décision de Claude) » reste en fin de ligne |
| cb101 | +5 | aucune : « liés » applique la décision de l'éditeur |
| **Total** | **+384** | `cabinets.md` passe de 39 452 à 39 836 caractères (marge restante : 164) |

`outils/controle.py --partiel` passe les douze textes exacts sans erreur : c'est l'essai `bon-cabinets`. Il vérifie notamment :
- la ligne lue ;
- les restes ;
- les mots gardés « Un cabinet validé », « Établissement et honoraires » et « Le cabinet hors des établissements de son client : voir `cabinet-hors-des-etablissements.md` » ;
- les marques ;
- le renvoi « (ci-dessus, « Un cabinet validé ») ».

**Marques laissées sans « décision de Claude ».**
- **cb31.** « Un cabinet validé n'a, avant sa première vérification, ni dossier ni client lié » découle de deux décisions de l'éditeur : aucun dossier hors d'un lien, et aucun lien avant la vérification, dite dans la même ligne. Le relevé (PO6) la note comme voulue par la décision. La ligne reste donc une décision de l'éditeur.
- **cb39.** « au lien terminé » nomme l'état défini par eq72, qui porte sa propre marque. Retirer « non » applique la décision de l'éditeur. Ce changement n'ajoute aucune règle de Claude.
- **cb44 et cb51.** La marque de Claude seule serait fausse : la règle « aucun dossier avant le lien » est une décision de l'éditeur, que Claude précise. `controle.py` refuse d'ailleurs une marque « décision de Claude » ajoutée sans « décision de l'éditeur » quand la raison cite l'éditeur.

**Écart avec la correction proposée par la critique.** La critique proposait de réduire cb44 à « (voir `cabinets-suite.md`) ». cb44 garde « uniquement par son SIREN, l'adresse e-mail … et l'établissement de facturation », parce que ce « uniquement » est une garde qui doit se lire dans le fichier principal. Le reste du détail va dans `cabinets-suite.md` (3) :
- l'établissement proposé d'office ;
- la même fenêtre pour un SIREN inscrit ou non ;
- aucun téléphone.

Le budget le permet : la somme fait +384, sous 450.

## A2 · La provision non imputée : seule la part non due se rend

**K7 corrigé** (`decisions-de-claude.md`, l. 105). On remplace sur place ce passage :

> la provision non imputée se rembourse, remboursement noté ;

par celui-ci :

> la provision non imputée se répartit, notée par le cabinet avec sa date : la part qu'il rend se constate par un avoir d'acompte, dont le crédit s'impute sur les factures encore dues ou se rembourse, remboursement noté ; la part qu'il garde pour des honoraires d'avant la fin, facturés hors de PILIQI, reste sur sa facture ou son reçu d'acompte, que la facture tenue hors de PILIQI déduit (C. civ., art. 1302 : seul ce qui n'est pas dû se rend) ;

Le reste de la ligne ne change pas.

**Règle du plan** (pr-fin-1). Le cabinet note une seule fois, depuis la facture ou le reçu d'acompte, avec la date et l'auteur, la part qu'il rend et celle qu'il garde. Leur somme est le reste non imputé.
- La part rendue donne un avoir d'acompte. Son crédit s'impute sur les factures encore dues ou se rembourse, et le remboursement est noté.
- La part gardée reste sur la facture ou le reçu d'acompte. La facture tenue hors de PILIQI la déduit.
- Un crédit ne se garde jamais.
- L'« À faire » dit « … reste à régler depuis la fin du lien. ». Il se ferme quand tout est noté et que le crédit est soldé.
- Quand le lien prend fin par le départ ou la révocation du cabinet, sa société passe au même instant en lecture seule (`societe-et-etablissements.md`, l. 18 et 20). Rien ne se note alors, aucun « À faire » ne naît, et ce qui reste se règle hors de PILIQI. Jusqu'à la date d'effet de « Quitter PILIQI », les liens durent : le cabinet facture et impute ses provisions, ou fait un avoir d'acompte, par les gestes ordinaires. C'est écrit dans pr-fin-1, `cabinets-suite.md` (9) et (10), `tables-de-la-base-suite.md` (7) et (8) et QW30-7 (le fait et l'option a). Sans cette phrase, la note serait impossible avant la fin du lien et après, et l'« À faire » resterait ouvert.

Le même choix est reporté dans :
- eq72 (gestes permis) ;
- dv109, td50, np-fin-1 ;
- dr23 (jeton de la note ; l'avoir d'acompte porte celui de son émission) ;
- `cabinets-suite.md` : (2) gestes permis, (9) liste du départ, (10) tests ;
- `tables-de-la-base-suite.md` : (2), (7) la ligne de la répartition et sa garde, (8) ses lectures ;
- DROIT-a, ls-fin-10 et les raisons de la couverture ;
- QW30-7 ;
- E1 : le fait, puis un nouveau paragraphe « La conséquence » (la loi n'oblige à rendre que ce qui n'est pas dû, et la provision ne peut plus s'imputer dans PILIQI), puis ce qui s'écrit en attendant.

## B · Défauts non bloquants

- **B1.** cb31 dit « avant sa première vérification », pour couvrir le cas où une correction du SIREN refait la vérification (l. 33). L'écart reste nul.
- **B2.** `cabinets-suite.md` (3) dit maintenant « aucun dossier ne se crée à la main : un dossier naît seulement dans la transaction d'un lien ». L'outil reste strict sur « Nouveau dossier ». L'essai `bon-v1-suite` passe sans erreur.
- **B3.** `controle.py` lit maintenant de nouvelles formes de renvoi :
  - « voir « X » », « voir ci-dessus, « X » », « ci-dessous, « X » » : X doit être le titre d'un fichier de règles, nouveaux compris, ou se lire dans le fichier qui cite ou sa suite, hors des zones de renvoi ;
  - la forme inverse « « phrase » dans `x.md` » (ou « de » ou « ( ») ;
  - toute mention `x.md` ajoutée doit nommer un fichier qui existe à la fin ;
  - chaque élément qui suit un renvoi par « et « Y » » se lit comme le premier (par exemple « voir `donnees-personnelles.md`, « Départ » et « Clients d'un cabinet » », ou « voir « … » et « Tables de la base, suite » »).

  Les essais `t3-titre-mal-ecrit`, `t3b-second-titre-mal-ecrit`, `t4-forme-inverse`, `t4b-second-element-absent` et `mention-absente` échouent comme il faut.
- **B4.** Le titre de ls-fin-0 devient « (lots L47, L48, L69, L70, L80 et L83) ». Chaque entrée nomme ses lots (cahier/5) :

  | Entrée | Lots |
  |---|---|
  | W30-9 | L47, L48, L69 et L70 |
  | W30-10 | L69 et L70 |
  | W30-11 | L70 et L80 |
  | W30-12 | L48, L80 et L83 |
- **B5.** `tables-de-la-base-suite.md` :
  - (4) : `lien_id` et `client_societe_id`, jamais nulles, avec la clé (societe_id, lien_id, client_societe_id) vers l'unicité (cabinet_id, id, societe_id) de `liens_cabinet`. Le dossier n'a pas les deux colonnes d'auteur, puisqu'il naît dans la transaction du lien. Il garde son dernier lien, et un dossier relié prend le nouveau.
  - (9) remplace l'index faux « liens par (cabinet, dossier, état) » : la garde lit le dossier par (societe_id, id), puis le lien par l'unicité (cabinet_id, id, societe_id).
- **B6.** `tables-de-la-base-suite.md` (1) : la fiche porte `societe_id`, `type_societe` et `dossier_id`. On y ajoute :
  - la clé (societe_id, type_societe) → societes (id, type) ;
  - la contrainte nommée « (type_societe = 'cabinet') = (dossier_id IS NOT NULL) » ;
  - l'unicité (etablissement_id, dossier_id).
- **B7.** `cabinets-suite.md` (6) nomme deux nouvelles causes de fin : la résolution pour impayé (`abonnements.md`, l. 72) et la fin d'un abonnement par l'éditeur sans faute (l. 73). (7) leur donne le message neutre « Le lien avec [dénomination] (SIREN [SIREN]) a pris fin le JJ/MM/AAAA. » ; seule la résiliation que la société a demandée reçoit « à l'initiative du client ». (10) les teste.
- **B8.** Nouveau point eq44 : « dans chaque établissement du cabinet où le dossier a une fiche », et « ni la caisse de ces établissements ». La couverture range la ligne sous eq44. ic40 dit la même lecture.
- **B9.** On tranche par une nouvelle question, QW30-10.
  - Option a, recommandée et écrite : tout dossier lié a sa fiche, créée depuis le dossier, et peut recevoir une facture tapée sans lettre signée dans PILIQI. Seuls « Honoraires à facturer » et la provision demandent la lettre signée.
  - Elle est écrite dans cb26 (« depuis la lettre de mission du dossier » devient « du dossier »), dans ic39 (`isolation-cabinets.md`, l. 39 : « depuis la lettre de mission de son dossier » devient « depuis son dossier », avec QW30-10 dans la marque) et dans `cabinets-suite.md` (2) et (10). Aucune autre règle ne fait naître la fiche d'une lettre de mission.
  - `production-comptable-du-cabinet.md`, l. 40 (« que le client ait ou non une lettre de mission »), reste vraie avec cette option. La couverture le dit.
  - Option b : rien avant la lettre signée.
- **B10.** Nouvelle section (8) de `tables-de-la-base-suite.md` :
  - l'index partiel des factures et reçus d'acompte au reste non imputé non nul, sur (etablissement_id, client_id) ;
  - sur le dossier, la colonne du montant à régler depuis la fin du lien, tenue dans la transaction de chaque geste et contrôlée chaque nuit, avec un index partiel (societe_id) de ses lignes non nulles, que lit l'« À faire » ;
  - les crédits, lus dans `totaux_avoirs_ouverts` ;
  - pour « Quitter PILIQI », chaque établissement lu l'un après l'autre : les acomptes sur l'index partiel ci-dessus, les factures dues sur l'index partiel des factures non soldées, les invitations sur (societe_id, etat, expire_le).

  ic40 ajoute cette lecture aux lectures permises dans l'espace du cabinet. (9) teste chaque lecture sur son index.
- **B11.** Nouvelle question QW30-9 :
  - option a, recommandée : le foyer est rattaché au dossier d'un client lié ;
  - option b : le foyer est retiré.

  mi46 garde « décision de Claude, option recommandée », renvoie à QW30-9 et cite QW30-9 dans ses questions. `tables-de-la-base-suite.md` (6) la cite aussi.
- **B12.** DROIT-b et W30-11 disent que les dix ans du dossier au lien terminé viennent du C. com., L. 123-22. Ils dépassent les six ans de LPF, L. 102 B, dans la version lue (en vigueur au 24/12/2026). La version du 01/01/2027, non lue, se relit, et la durée du dossier se revoit seulement si elle dépassait dix ans : rien n'est affirmé de cette version.
  - Légifrance refuse la page à l'outil de lecture (défi de son pare-feu).
  - Le flux de l'archive complète LEGI de la DILA (version du 08/11/2026) a été lancé pour lire LEGIARTI000054566874. Il a été arrêté avant d'atteindre cet article. `generer_plan.py` le dit, et citerait cette version si sa lecture existait.
  - W30-11 la fait relire avant les lots L70 et L80.
  - Aucune règle ne dépend de cette version.
- **B13.** L'e-mail de l'invitation contient, dans dp-fin-1 et DROIT-e :
  - le nom du cabinet, responsable de ces données, avec ses coordonnées (RGPD, art. 14, § 1, a) ;
  - à quoi sert l'adresse (§ 1, c) ;
  - combien de temps elle se garde et les droits de la personne (§ 2, a et c) ;
  - un renvoi à la politique de confidentialité de PILIQI, pour ce que PILIQI traite pour le cabinet.

  L'information arrive au plus tard à la première communication (§ 3, b). dp-fin-1 porte aussi « (décision de l'éditeur) » sur sa première phrase (données des seuls clients liés), puisque sa source cite cette décision : sans elle, `controle.py` refuserait la ligne (essai `bon-fins`). Le texte a été relu sur le règlement de l'Office des publications. ls-fin-12 cite les mêmes paragraphes.

## Remarques mineures

- **« Lien qui n'a pas pris fin ».** Ces mots remplacent « lien actif » dans `cabinets-suite.md` (1) et (2) et dans `tables-de-la-base-suite.md` (2).
- **« [prix] HT ».** Ces mots remplacent « [prix HT] HT » dans `cabinets-suite.md` (5).
- **SIREN corrigé par la procédure de l'éditeur.** `tables-de-la-base-suite.md` (4) dit que le SIREN d'un dossier lié suit celui de sa société :
  - il est recopié dans la transaction de la correction, seulement dans les dossiers dont le lien n'a pas pris fin ;
  - ces dossiers sont lus sur l'index partiel (client_societe_id) des dossiers liés ;
  - l'unicité (societe_id, siren) refuse une collision, que la procédure dit à l'éditeur ;
  - un dossier au lien terminé garde son SIREN : un ancien cabinet n'apprend rien d'une société à laquelle il n'a plus accès.
- **Laissée : les qualificatifs « pour un client lié » devenus toujours vrais.** Ils restent dans `equipe-du-cabinet.md`, l. 50, `missions-du-cabinet.md`, l. 15 et 50, et `production-comptable-du-cabinet.md`, l. 33. La critique les juge sans contradiction. Une ligne de la couverture le note.

## C · Outil de contrôle

Changements de `outils/controle.py` :
- **Dates.**
  - On refuse une date en chiffres ou en lettres (« 24 décembre », « 1er janvier 2027 ») placée près de « décision », « réponse », « précision » ou « accord » « de l'éditeur » ou « de Claude », sans franchir « ; ( ) . ».
  - On refuse aussi une date après « accepté », « arrêté », « tranché », « validé », « décidé » ou « convenu » « le ».
  - « arrêté du 3 août 2013 », référence à un texte de loi, passe : c'est l'essai `bon-arrete-legal`.
- **Restes.** On ajoute « dossier sans lien », « dossier d'un client hors de PILIQI » et « dossier pour un prospect ».
- **Marques.** Une entrée « fin » ou « nouveau » dont la raison dit « décision de Claude » est refusée si son texte n'en porte aucune marque.
- **Renvois.** Voir B3.
  - Seuls les renvois ajoutés sont signalés.
  - Un renvoi qui se lisait avant et ne se lit plus reste signalé.
  - En `--partiel`, une cible absente (fichier qu'un autre groupe crée, titre « …, suite ») est rangée dans « autre groupe ».

Essais ajoutés : `essayer.py` attend le code 0 pour tout essai dont le nom commence par « bon- », et le code 1 pour les autres. `question-manquante` cite maintenant QW30-99, puisque QW30-9 existe.

| Essai | Faute glissée | Résultat |
|---|---|---|
| t2-date-en-lettres | « décision de l'éditeur, 24 décembre » | refusé |
| u4-arrete-le | « (arrêté le 24/12/2026) » | refusé |
| bon-arrete-legal | « (arrêté du 3 août 2013) » | passe |
| t3-titre-mal-ecrit | « voir « Autres misions du cabinet » » | refusé |
| t4-forme-inverse | « « phrase absente » dans `cabinets.md` » | refusé |
| t5-dossier-hors-piliqi | « dossier d'un client hors de PILIQI, sans lien » | refusé |
| t6-dossier-sans-lien | « un dossier sans lien pour un prospect » | refusé |
| t7-regle-de-claude-sans-marque | règle de Claude ajoutée sans marque | refusé |
| mention-absente | `fichier-qui-n-existe-pas.md` | refusé |
| bon-v1-suite | phrase de `cabinets-suite.md` (3), avec ses renvois | passe (`--partiel`) |
| bon-cabinets | les douze textes exacts de `cabinets.md` | passe (`--partiel`) |
| t3b-second-titre-mal-ecrit | « voir « Équipe et dossiers du cabinet » et « Autres misions du cabinet » » | refusé |
| t4b-second-element-absent | « `donnees-personnelles.md`, « Départ » et « phrase absente » » | refusé |
| bon-fins | les huit lignes « fin » du plan (ls-fin-0, ls-fin-9 à 12, pr-fin-1, dp-fin-1, np-fin-1), raison = source du point, avec pr16, seul reste d'un fichier qu'elles touchent | passe (`--partiel`) |

Résultats des commandes :
- `python3 -I outils/essayer.py` : les 35 essais et l'essai en mémoire de l'identifiant de modèle d'IA passent.
- `controle.py` sur le JSON vide (`outils/essais/vide.json`) : code 1, 38 restes. La sortie est identique à `travail/restes-vide.txt`. Les nouveaux motifs ne trouvent donc rien hors de ce que le plan change déjà.
- `controle.py` sur les faux JSON : code 1, avec le message attendu de chacun.
- `python3 -I outils/controle_plan.py plan-lot2.json couverture-lot2.tsv` : AUCUNE ERREUR (83 entrées, 5 points de droit, 986 lignes de couverture).
- Aucun texte prescrit par le plan ne garde de reste ni de date de décision. Les seules occurrences des motifs sont dans les « avant » cités, ou dans le point de droit DROIT-e, qui ne s'écrit dans aucune règle.
