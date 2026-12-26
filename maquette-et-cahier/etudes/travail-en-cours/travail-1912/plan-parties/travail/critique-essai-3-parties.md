# Critique finale des trois parties d'essai

Parties : `sortie/societe/charges`, `sortie/etablissement/factures` et `sortie/etablissement/tableau-de-bord`, avec leurs annexes, `.noms.tsv` et `.tables-proposees.json`.

Lu contre :
- les règles au commit 84734c3d (W29) ;
- `donnees/noms-partages.tsv`, `donnees/parties.json`, `donnees/regles-par-partie.tsv` ;
- `outils/assembler.py` et `outils/fusionner_propositions.py` ;
- `cahier/5` (ordre des lots, § 3.1).

Rien n'a été corrigé. L'assembleur n'a pas été lancé, parce qu'il écrit `parties/` et `porte-assemblage.txt` : ses résultats viennent des sorties des vérificateurs.

## Verdict

En l'état, aucune des trois parties ne peut servir de modèle. Trois raisons :
- aucune ne passe la porte d'assemblage ;
- elles se contredisent sur les écritures générées, sur la TVA d'une période et sur les conventions de la base ;
- deux d'entre elles portent encore l'ancienne règle du propriétaire, d'avant W29.

Le tableau de bord a été déclaré « ok:true » à tort : il a été vérifié avant le commit W29.

La forme reste bonne et mérite d'être gardée : les fiches de tables, les essais SQL, les tests par geste et la section 8 du tableau de bord.

Le refus se lève quand ces points sont réglés, dans l'ordre :
1. fusion du registre, puis porte à 0 ;
2. un seul nom et un seul propriétaire pour les écritures générées ;
3. un seul contrat pour `TvaDeLaPeriode` ;
4. conventions de la base fixées dans `commun/tables-de-la-base`, puis reprises par les trois parties ;
5. W29 appliqué à factures et au tableau de bord ;
6. « arrive avec Lxx » ajouté dans factures et charges ;
7. étapes d'émission complètes.

## A. Bloquants pour servir de modèle

### A1. Aucune partie ne passe la porte d'assemblage
- **Fichiers** : les trois parties, `donnees/noms-partages.tsv`, `outils/fusionner_propositions.py` et `outils/assembler.py:375` à `:392` et `:417`.
- **Preuve** :
  - l'assembleur relève « nom absent de donnees/noms-partages.tsv » 14 fois pour charges, 47 pour factures et 26 pour le tableau de bord, et sort en code 1 ;
  - le registre ne compte que 8 noms : il n'a pas reçu les noms des trois essais, alors que `fusionner_propositions.py` existe pour cela ;
  - l'assembleur n'affiche que les 4 000 premiers caractères de la porte (`[:4000]`, ligne 417) : avec 47 problèmes, la fin ne s'affiche pas, alors que la consigne est de « lire sa sortie à l'écran ».
- **Correction** :
  - Claude lance la fusion, d'abord sans `--ecrire`, et règle ce qu'elle signale ;
  - A2, A3 et B1 se règlent à la main : d'après son code, la fusion n'y verrait aucun conflit (deux noms différents pour A2, aucun propriétaire qui fixe la signature pour A3) ;
  - il relance ensuite la porte des trois parties jusqu'à 0 ;
  - l'assembleur doit afficher la porte en entier et l'écrire dans une porte propre à chaque partie.

### A2. Écritures générées : deux noms, deux propriétaires, une seule comptabilité
- **Fichiers** : `factures.md:39` et `:101`, `factures.donnees-3.md:99` ; `charges.md:74`, `charges.donnees-4.md:124` à `:175` (trou 5 de charges).
- **Preuve** :
  - factures prend `GenererEcriture` à `cabinet/ecritures`, et écrit `ecritures` et `lignes_ecriture` ;
  - charges prend `GenererLesEcritures` à `societe/ecritures`, et signale que `ecritures` est une table du cabinet (niveau « Cabinet », L53 à L65) ;
  - `societe/ecritures` ne possède que `soldes_comptes_jour` ;
  - les ventes d'une société et ses charges iraient donc dans deux journaux tenus par deux parties, alors qu'il faut un seul FEC par SIREN ;
  - factures ne voit pas le problème de niveau que charges relève.
- **Correction** :
  - un seul nom (`GenererLesEcritures`) et un seul propriétaire (`societe/ecritures`), avec un seul contrat : document, lignes, journal, date ;
  - le même point ouvert dans les deux parties : tables d'écritures de la société, distinctes de celles d'un dossier du cabinet, ou une seule table de niveau « Société ou dossier » ;
  - option (a) appliquée en attendant, et lot de la génération noté ;
  - `factures.md`, étape 8, cite alors ce nom.

### A3. `TvaDeLaPeriode` : trois contrats pour une fonction que la règle veut unique
- **Fichiers** : `charges.noms.tsv`, `tableau-de-bord.noms.tsv`, `factures.noms.tsv` ; `charges.donnees-3.md` (champs « TVA déductible », « TVA du mois », « TVA à payer »).
- **Preuve** :
  - les trois signatures diffèrent :
    - charges : « (société, établissement ou Toute la société, mois) : collectée, déductible et achats du mois » ;
    - tableau de bord : « nom à confirmer : collectée moins déductible d'une période, filtrable par établissement » ;
    - factures : « nom à confirmer : TVA d'une période, qui lit aussi regularisations_detaxe » ;
  - `tva-exigible-et-regimes.md:15` dit pourtant : « `TvaDeLaPeriode` est la seule fonction qui donne la TVA d'une période à tous les écrans : l'estimation tant que la période n'est pas déclarée, puis le montant de sa CA3 déposée » ;
  - charges additionne lui-même la TVA déductible des charges validées et calcule « TVA à payer » ;
  - la fusion ne verrait pas ce conflit : aucune des trois parties n'est propriétaire, et la première signature lue (celle de factures) serait gardée sans rien dire.
- **Correction** :
  - un seul contrat, demandé à `societe/tva` (L35) : (société, portée « établissement » ou « Toute la société », période) ;
  - il rend la collectée, la déductible des achats, la déductible des charges (validées, et à part celles en attente), les régularisations, le montant réel ou estimé à payer, la CA3 déposée et l'écart ;
  - charges et le tableau de bord l'appellent sans rien additionner eux-mêmes ;
  - les trois `.noms.tsv` portent la même signature, mot pour mot.

### A4. Chaque partie réécrit ses propres « règles communes » de la base
- **Fichiers** : `charges.donnees.md:7` à `:38`, `factures.donnees.md:7` à `:29`, `tables-de-la-base.md:50` et `:78`.
- **Ce qui concorde** : les réglages de session `piliqi.*`, lus par `NULLIF(current_setting(…, true), '')` ; les rôles `piliqi_migrations`, `piliqi_app` et `piliqi_controle` ; `ENABLE` et `FORCE` ; les clés `RESTRICT`.
- **Preuve des écarts** :
  - **auteurs écrits par le cabinet chez le client** :
    - charges nomme ses colonnes `X_par_id`, `X_par_cabinet_id`, `X_cabinet_id`, `X_lien_id` et `X_par_nom` ;
    - la règle, pour la ligne de la société cliente que le cabinet peut écrire, nomme `auteur_id` et `auteur_cabinet_id`, avec une contrainte qui en exige exactement une (`tables-de-la-base.md:50`) ;
    - le `cree_par` de factures n'est pas visé par cette ligne ;
  - **instants** : charges écrit `timestamptz(0)` (20 fois) ; factures écrit `timestamptz` sans jamais donner la précision, alors que `tables-de-la-base.md:78` veut que la fiche la dise ;
  - **politiques** : le texte de la condition et les noms diffèrent. Charges a une portée P-L et une portée P-E, avec le cas `etablissement_id IS NULL` ; factures a `<table>_lecture`, `_ajout` et `_modification`. Une partie de l'écart vient de la différence de niveau (société et établissement contre établissement seul), mais aucune forme commune n'est fixée ;
  - factures dit lui-même : « Noms et réglages provisoires, à aligner sur le fichier commun de la base (section 9, point 16) ».
- **Pourquoi c'est bloquant** : 148 parties copieraient l'une ou l'autre forme, ou en inventeraient une troisième.
- **Correction** :
  - écrire d'abord `commun/tables-de-la-base` (aujourd'hui sans table, sans lot et sans bouton), avec les réglages de session, les rôles, la forme et le nom des politiques pour chaque niveau, les colonnes d'auteur selon `tables-de-la-base.md:50`, la précision des instants, la forme des noms de contraintes et les fonctions communes ;
  - chaque partie le cite au lieu de réécrire ses « règles communes » ;
  - les trois parties s'alignent dessus.

### A5. W29 n'est pas appliqué dans factures ni dans le tableau de bord
- **Fichiers et preuve** :
  - **tableau de bord** (nouveau constat ; son bilan dit « ok:true ») : `tableau-de-bord.md:42`, `:109` et `:125`, `tableau-de-bord.donnees.md:10`, `:28`, `:35` et `:87`, `tableau-de-bord.ecrans.md:57` (P+ et P−), `:115` et `:117`, `tableau-de-bord.ecrans-2.md:331`.
    - Ces lignes parlent encore du « propriétaire avec et sans « Je vends moi-même ici » ».
    - `donnees.md:87` place cette case dans `affectations`, alors que factures la met dans `etablissements.proprietaire_vend`. Les deux sont caducs.
  - **État des caisses du tableau de bord** : « dernier relevé de chaque vendeur affecté » (`tableau-de-bord.donnees-2.md:42` et `:75`). Or le propriétaire n'a pas d'affectation et, d'après `caisse-et-clotures.md:18`, il a une caisse personnelle dans chaque établissement. Le décompte des « caisses encore ouvertes » oublie donc sa caisse.
  - **factures** (B1 de son bilan, toujours ouvert) :
    - `factures.md:12`, `:33` (étape 2), `factures.donnees.md:18`, `factures.donnees-4.md:65`, `factures.ecrans.md:7`, point 19 ;
    - surtout, la règle dit : « chaque vente (ticket ou facture), encaissement ou ouverture de caisse du compte du propriétaire relit d'abord, avant toute autre écriture, sous un verrou partagé de cette ligne posé par une fonction de la base faite pour cela […], qu'il en est encore le propriétaire […], chaque paire avec son test du groupe `concurrence` » (`comptes-et-equipe.md:103`) ;
    - l'émission n'a pourtant ni cette étape ni ce test (émission contre transmission de la propriété).
  - Une fois assemblée, la section des règles (le nouveau texte) contredit les sections 3, 5 et 7 de ces deux parties.
- **Correction** :
  - reprendre les deux parties sur W29 : droits P, A, R, V et O sans case ;
  - dans factures, garde du propriétaire avec relecture sous verrou, avant toute autre écriture, et ses tests de concurrence ;
  - pour l'état des caisses, lire les vendeurs affectés plus le propriétaire, et l'administrateur qui vend dans sa portée ;
  - corriger le bilan du tableau de bord.

### A6. Étapes de l'émission incomplètes (factures)
- **Fichier** : `factures.md:32` à `:41`.
- **Preuve** :
  - `InscrireEvenement` (etablissement/caisse-securisee) figure dans « Noms partagés » (`factures.md:99`) et dans « Tables écrites » (`factures.donnees-3.md:88` : « traces_evenements … émission d'un ticket ou d'une facture ») ;
  - il manque pourtant aux étapes 1 à 10, qui sont la recette suivie par le développeur ;
  - la relecture du propriétaire sous verrou (A5) en manque aussi.
- **Correction** :
  - ajouter une étape « chaîne signée de la caisse » (`InscrireEvenement`, dans la transaction), à la place que fixe la partie `etablissement/caisse-securisee` ;
  - ajouter, avant l'étape 1 (le jeton est déjà une écriture), la relecture du propriétaire sous verrou, « avant toute autre écriture » (`comptes-et-equipe.md:103`), ou dire pourquoi le jeton fait exception ;
  - vérifier, pour chaque ligne des « Tables écrites », qu'une étape l'écrit.

### A7. Appels à des lots plus tardifs sans dire ce qui se passe d'ici là (factures, charges)
- **Fichiers** : `factures.md`, section 8 (L21 : « L13, L15, L16, L17, L20 ; suit L91 ») ; `charges.md`, section 8 (« L34 … avant L35 »).
- **Preuve** (ordre de `cahier/5` § 3.1 : … L20 → L21 → L22 … L34 → L100 → L35 → L36 → L37 … L48 → L49 → L50 … L102 → L103 → L104 → L105 → L53) :
  - L21 appelle `RegistreAEncaisser` (L22), `Transmettre` (L38 à L40), `GenererEcriture` (L53 et suivants) et `verrouiller_lien_du_cabinet` (L48 à L50) ;
  - L34 appelle `TvaDeLaPeriode` (L35), `GenererLesEcritures` (L37), `verrouiller_lien_du_cabinet` (L48 à L50) et `CreerUneImmobilisationAction` (L104) ;
  - ni l'une ni l'autre ne dit si l'appel attend son lot, s'il est caché ou s'il est provisoire ;
  - le lot ne peut donc pas être codé ni passer sa CI tel quel ;
  - le tableau de bord, lui, le dit (« Arrivent avec le lot de leur source, ses tests compris : chiffre clé et graphique de la TVA avec L35 … »).
- **Correction** :
  - dans la section 8 de chaque partie, une ligne par nom pris, avec son lot ;
  - pour chaque nom d'un lot plus tardif : « arrive avec Lxx, ses tests compris ; d'ici là, … » (bouton caché, étape absente, ou ajout à la transaction dans le lot de la source).

### A8. Citations `fichier.md:N` qui ne mèneront plus nulle part une fois le plan en place
- **Fichiers** : les trois parties, soit 654 citations ; `organisation-du-travail.md:55` ; la remarque de `decoupage/autres.json` (« Le fichier d'une partie remplace les fichiers de thème »).
- **Preuve** :
  - 652 des 654 citations visent une ligne que le découpage range dans une partie ;
  - le plan doit remplacer les fichiers de thème « en une fois » ;
  - aucun outil ne réécrit ces renvois : l'assembleur ne réécrit que des chemins (`assembler.py:132`) ;
  - deux formes coexistent : 577 en `f.md:N` et 77 en `` `f.md`:N `` ;
  - `isolation-et-lectures.md:20` (`factures.donnees-3.md:51`) vise une ligne vide (sans doute `:21`).
- **Correction** :
  - une seule forme, l'identifiant de la règle ;
  - l'assembleur la remplace par « partie, titre du bloc » de la partie qui porte la ligne ;
  - la porte refuse une citation vers une ligne vide ou inexistante.

## B. À améliorer

1. **Autres signatures divergentes**
   - `EnregistrerJeton` a deux signatures pour deux tables : charges écrit « (société, geste, jeton, contenu) … `actions_traitees_de_la_societe` », factures « (jeton, contenu) … `actions_traitees` ». Correction : un seul nom avec un paramètre de portée, ou deux noms dans `commun/demandes-repetees`.
   - `GardeDesFonctions` est « nom à confirmer » dans le tableau de bord.
   - Le texte de `InscrireAuJournal` diffère d'une partie à l'autre.
   - `TableDeTotaux` est donné court dans factures et en entier dans le tableau de bord (`table()`, `cle()`, `ajouter()`, `lirePeriode()`).
   - `RegistreDesTotaux` est « fixé » dans le tableau de bord et « demandé » au registre.
   - `factures_chercher_par_nom` n'a pas de lot au registre.
   - Correction : la signature du propriétaire, copiée mot pour mot.
2. **Contrats fournis par le tableau de bord que personne ne prend**
   - `SourceDeLAFaire` (« chaque partie qui tient des données d'une entrée l'implémente ») et `CompteursDesListes` (`tableau-de-bord.md:74`, `tableau-de-bord.noms.tsv:5-6`) ne figurent dans aucun « Noms partagés » de factures ni de charges.
   - Pourtant, factures nourrit « Preuves et visas à suivre » et les impayés, et charges nourrit la vue « À valider » et l'« À faire » (`charges.donnees-3.md:66`).
   - Correction : chaque partie source prend `SourceDeLAFaire` et dit son entrée, avec son index et son test.
3. **Index et table demandés qui manquent chez le propriétaire**
   - Le tableau de bord demande à factures `factures_client_ouvertes_idx` et `etats_preuve_facture_a_suivre_idx` (`tableau-de-bord.donnees-2.md:32` à `:66`, `:57`). Le premier est absent des fiches de factures. La table `etats_preuve_facture` n'est proposée que dans le JSON du tableau de bord, alors que `factures.md`, point 2, la dit « déjà proposée par tableau-de-bord, reprise telle quelle » : ni fiche ni JSON chez son propriétaire.
   - La fusion l'accepterait, parce qu'elle ne vérifie pas que la partie qui propose une table en est le propriétaire.
4. **Tables proposées en double**
   - `attestations_assurance_etablissements` est au niveau Société chez factures et Établissement chez le tableau de bord, avec une autre unicité.
   - `attestations_assurance` a deux copies, et celle du tableau de bord n'a pas l'unicité du uuid, `analysee_le` ni `ajoutee_par`.
   - `preparations_modele_repete` est proposée par les deux parties.
   - Correction : seule la partie propriétaire propose ; les autres demandent.
5. **Clé de `totaux_ventes_taux_jour` mal recopiée**
   - Le tableau de bord donne l'unicité « (etablissement_id, jour, territoire, taux, nature) » (`tableau-de-bord.donnees.md:59`).
   - Chez le propriétaire, la clé est `NULLS NOT DISTINCT (…, taux_tva, nature, pays, type_oss, trimestre_corrige)` (`factures.donnees-2.md:188`).
   - La clé courte n'est donc pas unique : une lecture qui suppose une ligne par taux et par jour en trouvera plusieurs (lignes du guichet unique), et en perdra ou en doublera selon la façon de lire.
   - Correction : citer la clé exacte et regrouper par taux dans la lecture du graphique.
6. **`fins_exercice`** (point 13 du tableau de bord)
   - La proposition se tient : aucune table de `cahier/2` ne garde la date datée en ajout seul que demande `caisse-et-clotures.md:95`.
   - Reste à régler :
     - c'est une table de niveau société, confiée à une partie d'établissement (`etablissement/clotures-de-caisse`) ;
     - le point ne dit pas comment elle se partage le changement légal avec `changements_fin_exercice` (`cahier/2`, L26, qui a `fin_exercice_en_cours_avant` et `apres`).
   - Correction : propriétaire de niveau société, et une phrase qui dit laquelle des deux tables écrit le changement légal.
7. **Défauts connus du tableau de bord encore ouverts**
   - `reprises_totaux_societe` vise `dossiers (societe_id, id)` au lieu de `dossiers_cabinet` (JSON et essai).
   - « 81 lectures, dont 80 avec leur plan » (`tableau-de-bord.donnees-2.md`).
   - Correction : les squelettes des essais reprennent le nom exact du propriétaire.
8. **`verrouiller_lien_du_cabinet` sans paramètres au registre**
   - Le registre dit seulement « verrou de la ligne du lien (FOR SHARE, VOLATILE) ».
   - charges (`charges.donnees-4.md:108`) et factures (`factures.donnees-3.md:16`) donnent tous deux `(p_lien uuid, p_compte bigint, p_case text, p_etablissement uuid, p_geste text)` ; seul charges donne le retour `(lien_id, societe_id, tous_les_etablissements, etablissements)`.
   - Correction : signature et retour au registre, avec le lot L48.
9. **Forme**
   - La section 4 de factures n'a pas les sous-titres « ### Tables de la partie » et « ### Tables d'autres parties ».
   - La section 9 de charges (9 questions et 12 trous) tient en une ligne par point, sans recommandation ni option (a) rédigées.
   - Le point 19 de factures n'a pas de recommandation.
   - Les relectures que le tableau de bord doit faire après W29 et W30 sont seulement dans `tableau-de-bord.corrections-3.md:53`, que l'assemblage ne reprend pas.
10. **W30** (pas encore dans les règles) : où il tombera
    - Seul factures (point 21, K1) le note dans un fichier assemblé.
    - Il touche :
      - dans le tableau de bord, le point 2, la ligne « Paiement par lien » de « Fonction × bloc » (`tableau-de-bord.md:58`) et les entrées Stripe ;
      - dans factures, `factures.ecrans.md:34-35` et `:94` (K1 gardé par `GardeDesFonctions`, sous la fonction « Paiement par lien ») ;
      - dans charges, « Place des documents » (`charges.ecrans.md:21` à `:27`, « Ne comptent jamais : … ce que dépose le cabinet lié »). À confirmer : une note relayée, dont l'auteur n'est pas établi, annonce l'inverse (le dépôt du cabinet compterait chez le client sans jamais refuser le cabinet). Si c'est confirmé, il faudra un second mode de `compte_dans_la_place`.
    - Correction : un point ouvert dans chaque partie concernée, qui dit ce qui changera.
11. **Divers**
    - Le même trou sur les chemins figure trois fois (trou 11 de charges, point 11 de factures, point 11 du tableau de bord) : il faut un seul point, rangé dans un fichier commun.
    - Pour les fournisseurs vus depuis le panneau, le tableau de bord cite `isolation-espace-de-la-societe.md:60` « (forme) » ; `isolation-et-lectures.md:38` convient mieux.
    - La citation de `isolation-cabinets.md:33` pour `fonctions_societe` est faible (charges).
    - Une trentaine de noms n'ont pas de lot (toutes les fonctions de `commun/tables-de-la-base`, `EnregistrerJeton`, `InscrireAuJournal`, `GenererEcriture`, `EmettreAvoirAction`, `SortirDuStock`, `compte_dans_la_place`, …).
    - En-têtes des `.noms.tsv` : charges écrit `nom\t…`, les deux autres `# nom`.
    - Marge de taille : les trois fichiers principaux sont à moins de 310 caractères des 36 000 visés (35 957, 35 828 et 35 693) ; la moindre règle allongée les fera passer au-dessus.
12. **Assembleur lancé sans argument** : son filtre n'exclut que `\.(relecture|corrections)\.md$`, si bien que `charges.corrections-2.md`, `-3` et `-4` seraient pris pour des parties.

## B bis. Ce qui manque encore à un développeur, partie par partie

Recherche faite par mots-clés et à partir des constats ci-dessus, pas en relisant chaque bouton un par un : une case « rien relevé » ne veut pas dire que tout a été vérifié.

| | Bouton ou geste sans effet décidé | Liste ou lecture sans index prouvé | Test qui manque | Droit flou |
|---|---|---|---|---|
| charges | Appels à L35, L37, L48 à L50 et L104 sans comportement d'ici là (A7) | 33 index sans EXPLAIN (N2) | Limite de l'avoir (B1 du bilan) ; contrat unique de `TvaDeLaPeriode` (A3) | Expert-comptable déclaré qui écrit sans déclaration (N1) ; colonnes d'auteur du cabinet (A4) |
| factures | Appels à L22, L38 à L40, L48 à L50 et L53 sans comportement d'ici là (A7) ; K1 « Paiement par lien » en attente de W30 (point 21) | `factures_client_ouvertes_idx` absent (demandé par le tableau de bord) ; deux preuves d'index (bilan) | Concurrence entre l'émission et la transmission de la propriété (W29) ; chaîne signée dans les étapes (A6) | P « avec « Je vends moi-même ici » », caduc (A5) ; point 19 sans recommandation |
| tableau de bord | Ligne « Paiement par lien » de « Fonction × bloc », en attente de W30 | 80 lectures sur 81 avec leur plan ; état des caisses (point 9, trou) | État des caisses qui compte la caisse du propriétaire (A5) | P+ et P− (`tableau-de-bord.ecrans.md:57`), caducs |

Aucun « à décider » ni « à confirmer » relevé dans les annexes d'écrans des trois parties.

## C. Défauts des bilans encore ouverts (rappel, non comptés plus haut)

- **charges**
  - B1 : la limite de l'avoir (« ne rend jamais plus que ce qui reste ») n'est toujours pas écrite.
  - N1 : l'expert-comptable écrit sans déclaration.
  - N2 : 33 index sans EXPLAIN.
- **factures**
  - B1 : W29 (voir A5).
  - Points restants : point 19, `production-comptable-du-cabinet.md:29`, deux preuves d'index.
- **tableau de bord** : les 3 points non bloquants de son bilan, auxquels s'ajoute A5.

## D. Ce que CONSIGNES.md doit ajouter pour les 148 autres parties

1. **Ordre de lancement**
   - Avant les 148 parties :
     - écrire W30 dans les règles ;
     - écrire `commun/tables-de-la-base` (conventions de A4), avec un lot de socle pour ses fonctions ;
     - lancer la fusion des trois essais et régler leurs conflits.
   - Sinon, chaque partie réinventera ces noms.
2. **Format des `.noms.tsv`**
   - Sept colonnes, en-tête `# nom\tsorte\tsignature\tpartie\tlot\tetat\tsource`, lot obligatoire.
   - Le fichier est identique à la section « Noms partagés ».
   - Un nom pris recopie la signature de son propriétaire mot pour mot. Tout écart devient une « demande de changement » en section 9.
3. **Contrôle de la fusion**
   - Elle signale aussi un conflit entre deux parties qui prennent le même nom avec deux signatures, même si le propriétaire n'a encore rien fixé (aujourd'hui, la première signature lue gagne sans rien dire).
   - Elle refuse qu'une partie propose une table dont elle n'est pas propriétaire.
4. **Propriétaire d'une action d'écriture** : c'est le propriétaire de la table dans `tables-par-partie.tsv`. La porte vérifie chaque ligne des « Tables écrites ».
5. **Registre des tables proposées** : une entrée par table, avec un niveau et un propriétaire uniques. Une partie ne propose que pour elle-même ; pour une autre, elle fait une demande.
6. **Registre des index demandés** : chaque index demandé est vérifié contre la fiche de son propriétaire, et l'unicité citée doit être identique à celle de la fiche.
7. **Colonnes lues** : écrites entre accents graves, avec leur nom exact, et comparées à la fiche du propriétaire.
8. **Commit des règles** : chaque partie note le commit des règles contre lequel elle a été écrite. La porte liste les identifiants cités qui ont changé depuis et en exige la relecture (cela aurait attrapé W29 dans le tableau de bord).
9. **Citations** : une seule forme (l'identifiant), avec le préfixe `cahier/2/` pour un fichier du cahier. La porte vérifie que la ligne existe et n'est pas vide, et l'assembleur la réécrit en « partie, bloc » (A8).
10. **Section 8**
    - Pour chaque nom pris, son lot, et « arrive avec Lxx ; d'ici là … » quand il vient plus tard.
    - La porte compare les lots selon l'ordre de `cahier/5` § 3.1, jamais selon leur numéro.
11. **Étapes d'un geste qui écrit** : chaque ligne des « Tables écrites » est écrite par une étape numérotée, et chaque garde de règle (propriétaire, fonction, lien) a son étape et son test de concurrence.
12. **Droits** : une liste fermée de rôles (P, A, R, V, O, membre du cabinet, expert-comptable déclaré), sans variante du type P+ ou P−.
13. **Section 9**
    - Chaque point est rédigé en phrases complètes : constat, règle citée, recommandation, option (a) appliquée en attendant.
    - Une décision annoncée mais pas encore dans les règles (W30) y figure avec son effet, jamais seulement dans un fichier de travail.
14. **Plan des annexes, fixé**
    - `.donnees` : tables de la partie, puis tables d'autres parties.
    - `.donnees-N` : index et lectures, avec leur EXPLAIN.
    - `.ecrans` : écrans et droits.
    - `.ecrans-N` : tests.
    - La section 4 porte des sous-titres fixes.
15. **Essais SQL** : les squelettes des tables d'autres parties reprennent le nom et la clé exacts du propriétaire. Chaque index d'écran a son EXPLAIN ; tout autre index est justifié, comme clé ou comme lecture de la nuit.
16. **Outils**
    - L'assembleur affiche la porte en entier et écrit une porte par partie.
    - Son filtre exclut `corrections(-N)?`.
    - Une marge de taille d'au moins 1 500 caractères sous les 36 000.
17. **Contrats communs**
    - Toute partie qui nourrit l'« À faire », une liste à compteurs ou une table de totaux prend le contrat fourni (`SourceDeLAFaire`, `CompteursDesListes`, `TableDeTotaux`).
    - La porte le vérifie à partir des entrées de `commun/a-faire`.

## Résumé

Les trois parties montrent une forme qui vaut la peine d'être gardée : fiches complètes, essais SQL, tests par geste, et, dans le tableau de bord, une section 8 qui dit quand arrive chaque source. Aucune ne peut pourtant encore servir de modèle.

Huit bloquants :
1. la porte n'est pas passée, faute de fusion du registre (14, 47 et 26 noms absents) ;
2. les écritures générées ont deux noms et deux propriétaires ;
3. `TvaDeLaPeriode` a trois contrats, et charges recalcule lui-même la TVA ;
4. les conventions de la base diffèrent entre charges, factures et la règle ;
5. W29 n'est pas appliqué dans factures ni dans le tableau de bord (ce dernier est « ok » à tort), et l'état des caisses oublie la caisse du propriétaire ;
6. l'émission oublie la chaîne signée de la caisse et la relecture du propriétaire « avant toute autre écriture » ;
7. factures et charges appellent des lots plus tardifs sans dire ce qui se passe d'ici là ;
8. 654 citations qu'aucun outil ne réécrira quand le plan remplacera les fichiers de thème.

Avant les 148 autres parties :
- écrire W30 dans les règles ;
- écrire `commun/tables-de-la-base` ;
- fusionner le registre ;
- compléter CONSIGNES.md et l'outillage (fusion qui signale les signatures divergentes, propriétaire seul à proposer ses tables, registre des index, commit des règles noté, citations par identifiant, lots selon l'ordre de `cahier/5`, plan d'annexes fixé, porte affichée en entier).
