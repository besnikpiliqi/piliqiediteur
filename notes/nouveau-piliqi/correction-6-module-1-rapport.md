# Correction 6 du module 1 : rapport

Copie : `/tmp/claude-0/s/776445562285/scratchpad/correction-6/copie`, branche `travail-correction-6` (aucun commit, aucun
push). Rien n'a été changé dans `CLAUDE.md`, `.claude/`, le registre (`cahier/7-tests-de-piliqi/registre.md`) ni le dépôt
principal. Les chemins ci-dessous partent de `maquette-et-cahier/`. Les scripts qui ont écrit les entrées du cahier sont
dans `correction-6/outils/` (`cahierlib.py`, `lot1_comptes.py` à `lot4_ecrans.py`, `c16.py`) ; les mutations dans
`correction-6/mut/` (une spécification `.json` et sa sortie `.out` chacune).

## 1. Textes pour le coordinateur

Aucune règle n'est à écrire pour que la construction passe. Six points sont à trancher ou à retoucher. Chacun porte, dans
le cahier, la marque « Attend le choix de l'éditeur » ou « Entrée : … » là où il le touche.

1. **`ecrans.md`, « Une erreur du code d'un écran affiche « Écran indisponible » »** : ce texte n'est pas au catalogue
   des messages (`maquette/demo/messages-fr.json`). Il est écrit en dur dans `repliDuRendu` (`maquette/demo/app-ui.js`,
   l. 96-101). L'entrée `EcranIndisponibleTest` cite le texte de la règle. Le coordinateur dit s'il entre au
   catalogue. S'il y entre, sa clé serait par exemple `page.ecran_indisponible`, et `CatalogueDesMessagesTest` impose
   alors la même clé à `lang/fr`.
2. **`societe-et-etablissements.md`, cession (« nom de l'établissement retapé »)** : les deux côtés ne comparent pas le
   nom de la même façon.
   - La base (`cession.verifier`) le compare exactement : majuscules, accents et espaces compris.
   - L'écran ôte les espaces de tête et de fin avant l'envoi (`fval`, `app-real.js` l. 139).
   - Texte proposé : « Le nom retapé se compare au nom de l'établissement tel qu'il est écrit, majuscules et accents
     compris ; seuls les espaces de tête et de fin sont ôtés. »
   - L'entrée `CederUnEtablissementTest` · `test_nom_retape_et_mot_de_passe_verifies_sans_rien_ecrire` refuse un nom
     en minuscules ou sans tiret.
3. **`ecrans.md` ou `societe-et-etablissements.md`, « Le menu et la palette d'un établissement ne montrent… »** : la
   règle ne dit pas ce que rend l'adresse tapée d'un écran d'une activité que l'établissement n'a pas cochée (par
   exemple « Factures d'achat » de `SPM`, « Hébergement » seul).
   - Aujourd'hui, la maquette affiche la page.
   - Deux choix : « Cette page n'est pas ouverte à votre compte. » ou « Page introuvable. ».
   - L'entrée `MenuEtPaletteTest` · `test_menu_selon_les_autorisations_et_les_activites` porte « Attend le choix de
     l'éditeur ».
4. **`outillage.md`, « une page qui montre des heures de plusieurs calendriers… »** : les libellés de l'heure des trois
   territoires ajoutés par L02 ne sont écrits nulle part.
   - Libellés retenus sur le modèle de la règle (« heure de la Martinique ») et avec les noms des territoires
     d'`outillage.md` : « heure de Saint-Martin », « heure de Saint-Barthélemy », « heure de Saint-Pierre-et-Miquelon ».
   - Où ils sont écrits : `tests-existants/Unit/CalendrierTest.md` et l'entrée
     `CalendrierDesTerritoiresTest` · `test_minuit_de_chaque_territoire`.
   - À confirmer, ou à écrire dans la règle.
5. **`comptes-et-equipe.md`** : deux textes restent à fixer.
   - Le texte de `refus.comptes.nomination_changee` a été écrit par la correction 5 et reste « à confirmer » (rapport 5,
     C5-8).
   - Les textes de refus de « Transmettre la propriété » ne sont qu'à l'écran (`refusDeLaTransmissionM1`, `app-m1.js`),
     hors du catalogue. L'entrée les cite avec « Entrée : la clé … que L12 ajoute ».
   - Le message qui refuse l'adresse de connexion du propriétaire d'une autre société reste « Attend le choix de
     l'éditeur ». Il ne doit rien révéler de l'autre société.
6. **`cahier/5`, L02** : le lot n'écrit encore que cinq territoires alors que L02 en a dix. L'entrée
   `test_minuit_de_chaque_territoire` le note déjà. Le coordinateur met L02 à jour.

Clés de `cahier/6` renommées par cette correction, pour qu'elles désignent les entrées écrites (C16 n'a plus de clé sans
entrée) :

- l. 304 : `tests/Feature/Authorization/TransmissionDeLaProprieteTest` → `tests/Feature/Authorization/TransmettreLaProprieteTest` (le nom des entrées existantes) ;
- l. 336 : `tests/Browser/Etablissements/CarteFermeeTest` → `tests/Browser/Etablissements/ListeDesEtablissementsTest` · `test_carte_ferme_le_jour_de_la_fin_de_sa_derniere_periode` ;
- l. 337 : `tests/Browser/Equipe/ComptesTest` → `tests/Browser/Comptes/PageComptesTest` (le fichier des tests de « Comptes ») ;
- l. 338 : `tests/Browser/Coquille/MessagesDeLaSessionTest` reçoit ses deux méthodes ;
- l. 339 : `tests/Browser/Coquille/EcranIndisponibleTest` reçoit sa méthode ;
- l. 343 : la seconde clé de `NominationAFaireTest` est écrite en entier (sa classe manquait).

## 2. Les points, un par un

### A1. Mots de passe de « Céder » et « Modifier le SIRET », vérifiés par la base

- **Code de la base** (`maquette/demo/base/gestes/m01.js`) :
  - l. 2014-2021 : les champs déclarés des deux gestes ;
  - l. 2028-2036, `gardeDeLaCession` :
    - seul le propriétaire cède (`refus.autorisation`, `proprietaire`) ;
    - la société doit être validée (`refus.etablissements.cession_avant_validation`) ;
    - un établissement déjà cédé est refusé (`refus.etablissements.deja_cede`) ;
    - l'établissement peut être ouvert ou déjà fermé ;
  - l. 2043-2047, `gardeDuChangementDeSiret` : la gestion des établissements avec l'accès à tous, une société active,
    un établissement ouvert ;
  - l. 2049-2068, le geste `cession.verifier`, dans cet ordre :
    - la garde ;
    - les champs non déclarés (`refus.base.structure`) ;
    - le nom retapé (`refus.etablissements.nom_retape`) ;
    - le mot de passe (`O.exigerLeMotDePasse` : « Le mot de passe est incorrect. ») ;
  - l. 2070-2085, le geste `changement_de_siret.verifier` : la garde, puis les champs, puis le mot de passe ;
  - les deux gestes n'écrivent rien, comme `transmission.verifier` (l. 1325) ;
  - l. 2175-2176 : les gardes des deux gestes, lues par les écrans (`gestesSurLEtablissement`).
- **Catalogue** (`maquette/demo/messages-fr.json`) : trois messages, `refus.etablissements.cession_avant_validation`
  (texte de la règle), `refus.etablissements.nom_retape` et `refus.etablissements.deja_cede`. Les deux derniers
  reprennent les textes que l'écran affichait déjà.
- **Écrans** (`maquette/demo/app-m1.js`) :
  - l. 91-98, `entreesDuMenuM1` : « Changer de SIRET » et « Céder » suivent la garde du geste (`gestes.includes(…)`),
    plus jamais une condition de l'écran ;
  - l. 1016, `F.m1siret` : envoie `changement_de_siret.verifier` avec le mot de passe ;
  - l. 1061, `F.m1ceder` : envoie `cession.verifier` avec le nom et le mot de passe.
- **Plan et tests de la base** :
  - `PLAN-BASE-DANS-LE-NAVIGATEUR.md` : une ligne pour les deux gestes ;
  - `maquette/demo/base/autorisations.js` : les commentaires de `gestesSurLEtablissement` ;
  - `tests/base/gestes-des-ecrans.test.js` et `tests/base/isolation.test.js` : les deux gestes dans leurs listes ;
  - `tests/base/attendus/gestes.json` : leurs attendus.
- **Tests** :
  - `maquette/tests/base/gestes.test.js`, l. 1704-1899, trois tests (l. 1717, 1756 et 1830) :
    - `cession.verifier`, le nom retapé et le mot de passe ;
    - `cession.verifier`, la garde : propriétaire seul, société validée, ouvert ou fermé, jamais deux fois, autre
      compte, autre société, autre espace ;
    - `changement_de_siret.verifier` : propriétaire et administrateur de tous, mot de passe faux ou absent, sélection,
      établissement fermé, société qui n'est plus active, autre société, autre espace ; le bouton suit la garde.
  - Les matrices `matrice : cession.verifier` et `matrice : changement_de_siret.verifier`, et « gestes hors de la
    portée ».
  - En navigateur, `maquette/tests/administrateur.js` :
    - l. 169, « Changer de SIRET » : un NIC faux ou inconnu est refusé ; un mot de passe absent ou faux est refusé par
      le serveur, sans rien écrire ;
    - l. 191-230 : le bouton suit la garde sur chaque carte et chaque fiche, pour chaque compte ;
    - l. 243, « Céder » : un nom faux, un mot de passe absent ou faux sont refusés par le serveur ;
    - l. 296, chaque condition ;
    - `maquette/tests/gestes-montres.js` l. 23-30 : « Changer de SIRET » et « Céder » se comptent sous leur geste.
- **Mutations** :
  - Base, 12 mutations, toutes tuées (`mut/a1-*.out` ; `mut/node-mutations-2.log`) : sans mot de passe, sans nom
    retapé, sans propriétaire, cession avant la validation, cession deux fois, champ non déclaré, hors de la portée
    (cession) ; sans mot de passe, sélection, établissement fermé, société qui n'est plus active, hors de la portée
    (SIRET).
  - En navigateur : `a1-bouton-ceder-sans-garde`, `a1-bouton-siret-sans-garde` et `a1-ceder-sans-mot-de-passe-envoye`
    (section 4).

### A2. Ctrl K dans le panneau d'un établissement

- **Code** :
  - `maquette/demo/app-fin2.js` l. 569-583, `ecransDuPanneauDeLaSession` : les écrans du menu de l'établissement de
    la session, lus dans le menu même, dans son ordre ;
  - l. 584-605, `paletteItems` : dans le panneau d'un établissement, ces écrans seuls, plus les trois entrées de la
    démonstration ; plus aucune page de la société.
  - `maquette/demo/app-etab.js` l. 276 : le groupe « Achats » (fournisseurs, factures d'achat, avoirs
    fournisseur, inventaire d'ouverture) n'est au menu, donc à la palette, que d'un établissement qui a coché
    « Revente d'articles ».
- **Test** : `maquette/tests/palette.js` (nouveau), ajouté à `maquette/run-all.sh` l. 25. Ce qu'il éprouve :
  - les panneaux du propriétaire et d'une administratrice par `espace.ouvrir`, d'un responsable et d'une vendeuse,
    d'une autre société, et d'une société sans menu ;
  - chacun sur la route de l'établissement et sur celle d'une page de la société ;
  - la palette égale au menu ; aucun écran de la société ; aucun autre établissement nommé ;
  - chaque écran proposé s'affiche ;
  - `SPM` sans « Achats », `FDF` avec ;
  - Ctrl K, la saisie, les flèches, Entrée, le clic et Échap, sans appel.
- **Mutations** : `a2-palette-pages-de-la-societe` (la palette reprend les pages de la société) et
  `a2-achats-sans-revente` (« Achats » sans « Revente d'articles ») (section 4).
- **Cabinet** : un compte d'un cabinet n'est jamais « dans le panneau d'un établissement » de la maquette
  (`dansLePanneauDUnEtablissement`, `app-real.js` l. 160, exige une session de société). Sa palette est celle de
  l'espace du cabinet ; voir la section 5.

### A3. Ancienne route de `tests/soc-mobile.js`

- `maquette/tests/soc-mobile.js` : les fiches (le compte de K. Benali, l'établissement `PAR`, une entrée du journal
  d'audit) se désignent par l'uuid que la base de la page leur donne, lu à l'exécution.
- Chaque route doit afficher sa page et son titre, jamais « Page introuvable. » ni « pas ouverte ». Avant, une route
  morte (`x: 'm41e'`) passait parce que le test ne regardait que le débordement.
- **Mutation** : `a3-ancienne-route` remet `x: 'm41e'` (section 4).

### A4. Un test et une mutation par correction

Voir A1 à A3. Les 18 mutations (12 de la base, 6 en navigateur) sont toutes tuées ; leur tableau est à
la section 4.

### B1. Les 12 lignes nouvelles du registre (C16)

Chaque ligne est citée par l'extrait exact du registre, écrit par `cahierlib.R()`, qui vérifie que la ligne nomme le
fichier de l'entrée.

| Ligne | Extrait | Entrées qui la citent |
|---|---|---|
| 563 | Dans l'« À faire » de l'espace de | `NommerUnResponsableTest` · `test_nomination_changee_depuis_l_affichage_refusee` ; `AnnulerUneNominationTest` (2, complétées) ; `AnnulerUneNominationConcurrenceTest` ; `NominationAFaireTest` (2) |
| 599 | Dans « Comptes », espace de la société, | `PremierMotDePasseTest` · `test_filtre_des_comptes_au_proprietaire_seul` ; `PageComptesTest` · `test_filtre_du_mot_de_passe_au_proprietaire_seul` |
| 612 | « Rôle et autorisations » et « Modifier | `CocherLesAutorisationsTest` · `test_etat_lu_change_depuis_l_ouverture_refuse` ; `PorteeDUnAdministrateurTest` · `test_portee_lue_changee_depuis_l_ouverture_refusee` ; leurs deux tests `…ConcurrenceTest` ; `DeuxOngletsTest` (2) |
| 618 | « Transmettre la propriété » ne se montre | `TransmettreLaProprieteTest` · `test_demande_controlee_dans_l_ordre_de_la_regle` et `test_mot_de_passe_incorrect_refuse_sans_rien_ecrire` ; `GestesDAdministrateurDesFichesTest` (2) |
| 845 | Une page qui désigne une fiche absente, ou | `tests-generaux` : `PagesRefuseesTest` · `test_fiche_d_un_autre_etablissement_page_introuvable` (complétée) ; module 1 : `PagesDeRefusTest` · `test_cinq_cas_une_seule_page_introuvable_jamais_acces_refuse` (complétée) |
| 846 | Dans le panneau d'un établissement, sur toute route, | `PagesDeLaSocieteDansUnEtablissementTest` · `test_page_de_la_societe_non_ouverte_sans_son_menu` (nouvelle) ; `EspacesDesGestesTest` · `test_geste_hors_de_son_espace_refuse` et `MenuEtPaletteTest` · `test_palette_ctrl_k_sans_appel_au_serveur` (complétées) |
| 847 | Un bouton suit la garde de son geste, | `tests-generaux` : `BoutonsSelonLaGardeTest` · `test_chaque_bouton_montre_si_et_seulement_si_le_serveur_accepte_le_geste` (nouvelle) ; module 1 : `GestesMontresEtAcceptesTest`, `GestesDAdministrateurDesFichesTest` (4), `ListeDesEtablissementsTest` · `test_menu_d_une_carte_selon_les_gestes_acceptes`, la nouvelle entrée du panneau |
| 848 | Une erreur du code d'un écran affiche « | `EcranIndisponibleTest` · `test_erreur_du_code_d_un_ecran_dit_ecran_indisponible_seul` |
| 849 | Un message bref (toast) ne s'affiche qu'à la | `MessagesDeLaSessionTest` · `test_changement_de_compte_d_espace_ou_d_etablissement_efface_les_messages` et `test_message_differe_ne_s_affiche_plus_apres_un_changement` |
| 1442 | La fermeture et la réouverture refusent tout champ | `FermerUnEtablissementTest` et `RouvrirUnEtablissementTest` · `test_champs_non_declares_refuses_avant_toute_lecture` ; les deux `test_repertoire_muet` ; `RepertoireMuetTest` |
| 1445 | « Céder » ne se montre qu'au propriétaire | `CederUnEtablissementTest` (3) ; `CederUnEtablissementConcurrenceTest` ; `ListeDesEtablissementsTest` · `test_menu_d_une_carte_selon_les_gestes_acceptes` ; `GestesDAdministrateurDesFichesTest` (2) |
| 1461 | La création contrôle tout ce qui est propre | `CreerUnEtablissementTest` · `test_controles_de_piliqi_avant_la_lecture_du_repertoire` (complétée) |

Résultat : C16 passe de 14 échecs à 0, et sa note « clés de cahier/6 sans entrée » disparaît.

### B2. Le tableau du rapport 5 (C4-1 à C5-8)

| Point | Où il est reporté |
|---|---|
| C4-1 | `CreerUnEtablissementTest` · `test_controles_de_piliqi_avant_la_lecture_du_repertoire`, complétée : code pris (tous statuts) avec un SIRET inconnu, fermé ou en diffusion partielle ; e-mail sans @ ou de 151 caractères ; voie ou complément de 256 ; code postal de 4 chiffres ; et les limites permises (150, 255, 5) |
| C4-3 | `FermerUnEtablissementTest` et `RouvrirUnEtablissementTest` · `test_champs_non_declares_refuses_avant_toute_lecture` |
| C4-6 | `CreerUnEtablissementTest` · `test_diffusion_partielle_d_un_entrepreneur_individuel_cache_l_enseigne` |
| C4-7 | `CreerUnEtablissementTest` et `RouvrirUnEtablissementTest` · `test_repertoire_muet` ; `RepertoireMuetTest` · `test_creation_et_reouverture_disent_la_panne` |
| C4-8 | `CreerUnEtablissementTest` et `ModifierUnEtablissementTest` · `test_voie_et_code_postal_obligatoires_en_diffusion_partielle` ; `ReglesDeLaBase/EtablissementTest` · `test_etablissements_adresse_en_diffusion_partielle` ; l'entrée périmée « sans voie… créé » est corrigée |
| C4-5, C5-1 | `PagesDeLaSocieteDansUnEtablissementTest` · `test_page_de_la_societe_non_ouverte_sans_son_menu` ; `EspacesDesGestesTest` complétée |
| C4-9 | `EcranIndisponibleTest` |
| C4-2 | `MessagesDeLaSessionTest` (2) |
| C4-12 | `DeuxOngletsTest` · `test_deux_comptes_dans_deux_navigateurs_ne_se_melangent_pas`, complétée (un rechargement garde la session, aucune ligne de plus au journal d'audit) |
| C4-4 | `GestesProposesTest` · `test_afficher_un_ecran_n_ecrit_rien`, complétée (même après les tâches différées ; aucune tâche posée) |
| C4-10 | `ListeDesEtablissementsTest` (Feature) · `test_jour_de_fermeture_au_calendrier_du_territoire`, nouvelle ; en navigateur, l'entrée fondue de B3 |
| C4-11 | `RoleEtAutorisationsTest` · `test_fenetre_au_milieu_de_l_ecran_sur_un_ordinateur`, complétée (1 440 px ; « L34 ajoute la fenêtre d'une case des charges ») ; le téléphone (640 et 390) était déjà dans `test_fenetre_plein_ecran_sur_un_telephone` |
| C4-13 | `AffichageSansAppelTest`, complétée (contrôles des fenêtres, champs qui ne font que montrer ; chaque gestionnaire essayé au moins une fois) |
| C4-14 | sans équivalent (outillage de la maquette) ; rien à écrire |
| C4-15, C5-2 | `FenetresAuClavierTest` · `test_tab_et_maj_tab_tournent_dans_la_fenetre`, complétée (arrêts calculés sur le DOM ; le résumé de la bulle « i » de « Rôle et autorisations ») |
| C4-16 | `DeuxOngletsTest` · `test_jeton_rejoue_…`, complétée : le même jeton et le même contenu par M. Joseph, autorisé au même geste, rendent `refus.jeton.autre_demande`, avec un seul compte créé |
| C4-17 | `GestesMontresEtAcceptesTest` · `test_chaque_geste_montre_…`, complétée : la fonction de la page appelée, jamais une copie ; céder, SIRET, portée, rôle, créer un administrateur, transmettre ; et `BoutonsSelonLaGardeTest` (tests généraux) |
| C4-18 | `CederUnEtablissementTest` (`test_seul_le_proprietaire…` complétée ; `test_nom_retape…` ; `test_un_etablissement_cede_ne_se_cede_plus`) ; `ListeDesEtablissementsTest` · `test_menu_d_une_carte…` |
| C4-18, C5-3 | `TransmettreLaProprieteTest` · `test_demande_controlee_dans_l_ordre_de_la_regle` |
| C5-3 | `TransmettreLaProprieteTest` · `test_mot_de_passe_incorrect_refuse_sans_rien_ecrire` ; `GestesDAdministrateurDesFichesTest` · `test_transmettre_mot_de_passe_verifie_par_le_serveur` |
| C4-19 | `PagesRefuseesTest` (tests généraux) et `PagesDeRefusTest` (module 1), complétées |
| C4-20, C5-8 | `NominationAFaireTest` (2) ; `AnnulerUneNominationTest` (2, complétées) ; `AnnulerUneNominationConcurrenceTest` |
| C5-8 | `NommerUnResponsableTest` · `test_nomination_changee_depuis_l_affichage_refusee` |
| C4-21, C5-7 | `CocherLesAutorisationsTest` et `PorteeDUnAdministrateurTest` (et leurs `…ConcurrenceTest`) ; `DeuxOngletsTest` (2) |
| C4-22, C5-5 | `PremierMotDePasseTest` · `test_filtre_des_comptes_au_proprietaire_seul` ; `PageComptesTest` · `test_filtre_du_mot_de_passe_au_proprietaire_seul` |
| C5-6 | sans équivalent (contrôle C9 de la maquette ; dans PILIQI, Blade et la CSP) ; rien à écrire |

Aucun doublon : chaque point qu'une entrée couvrait déjà est porté par cette entrée, complétée.

### B3. Le doublon « Fermé le »

- La maquette d'aujourd'hui (`maquette/tests/etablissements.js` l. 21-66) :
  - `GUS` dit « Fermé le 24/10/2027 », avec son icône, au calendrier de Saint-Barthélemy ;
  - la marque reste « Fermé temporairement » ;
  - la page est éprouvée à 1 280 et 390 px, en clair et en sombre ;
  - une carte sans `ferme_le` dit « Fermé » seul.
- `ListeDesEtablissementsTest` · `test_ferme_le_au_calendrier_de_l_etablissement` est retirée, avec sa note périmée
  « Attend l'écran de la maquette ». Sa clé n'était citée nulle part ailleurs.
- `test_carte_ferme_le_jour_de_la_fin_de_sa_derniere_periode` porte maintenant les deux. Ses règles réunies : la
  ligne 1443 du registre, `caisse-et-clotures.md`, `outillage.md` et `societe-et-etablissements.md` (fermeture).
  - `GUS` : la fin est posée à 2027-10-25T02:30:00Z, soit le 24 à Gustavia et le 25 à Paris et en UTC.
  - « Fermé » seul dans trois cas : sans période, sans territoire, et sans les deux.
  - Quatre affichages (deux largeurs, deux modes).
  - Variantes : un autre établissement et une autre société.
- `cahier/6` l. 336 désigne cette entrée.

### B4. `tests-existants/Unit/CalendrierTest.md`

- `test_chaque_territoire_a_son_fuseau` et `test_le_libelle_de_l_heure_nomme_le_territoire` passent de « garder » à
  « adapter ».
  - Code A13 : `Territoire::cases()` compte dix territoires.
  - Fuseaux : `America/Marigot`, `America/St_Barthelemy`, `America/Miquelon`.
  - Libellés : voir la section 1, point 4.
  - L'en-tête du fichier dit maintenant « adapter 3, garder 20 ».
- `tests-existants/0-index.md`, recompté par un script sur tous les fichiers de l'état des lieux :
  - par sort : garder 881 tests et 4 966 assertions ; adapter 4 448 tests et 43 960 assertions ;
  - module 1 : garder 138, adapter 775 ;
  - dossier `Unit` : garder 353, adapter 18 ;
  - code A13 : 3 tests ; sa description dit aussi le cas des dix territoires.
- `cahier/8-reprise-du-code-existant/tests-unit-et-appuis.md` l. 67 : le L02 de `tests/Unit/CalendrierTest.php` dit
  ce changement.
- L'entrée `CalendrierDesTerritoiresTest` · `test_minuit_de_chaque_territoire`, qui reprend ces deux tests, gagne les
  libellés des dix territoires et la règle d'`outillage.md` qui les nomme.
- C18 reste vert : les clés ne changent pas.

### B5. Les corrections de la partie A ont leurs entrées

- **A1** :
  - `CederUnEtablissementTest` : `test_seul_le_proprietaire…`, complétée avec sa route, le refus avant la validation et
    la règle 1445 ; `test_nom_retape_et_mot_de_passe_verifies_sans_rien_ecrire` ; `test_un_etablissement_cede_ne_se_cede_plus` ;
  - `CederUnEtablissementConcurrenceTest` ;
  - `ChangerLeSiretTest` : `test_mot_de_passe_incorrect_refuse_sans_rien_ecrire` et `test_qui_change_le_siret_et_quand`
    (nouvelles) ; `test_changement_de_siret_controle_au_repertoire` (complétée) ;
  - en navigateur, `GestesDAdministrateurDesFichesTest` : `test_ceder_…`, `test_changer_de_siret_…`, `test_transmettre_…`
    (nouvelles) ; `test_transmettre_changer_de_siret_indiquer_comme_principal_et_ceder_selon_la_garde` (complétée).
  - Les marques « Attend l'écran de la maquette » de ces entrées ne gardent que ce qui attend encore : l'écriture de la
    cession et du nouveau SIRET.
- **A2** :
  - `MenuEtPaletteTest` · `test_palette_ctrl_k_sans_appel_au_serveur` : chaque panneau, la palette égale au menu,
    aucune page de la société, `SPM` sans « Achats » ;
  - `MenuEtPaletteTest` · `test_menu_selon_les_autorisations_et_les_activites` : « Achats » seulement avec « Revente
    d'articles ».
- **A3** : `ModesEtLargeursTest` · `test_chaque_page_du_module_1_a_390_pixels_en_clair_et_en_sombre` : chaque fiche
  par un uuid lu dans la base ; une page de refus fait échouer au lieu d'être mesurée.

## 3. Entrées ajoutées, fondues et complétées

- **Ajoutées : 36 dans `module-01-socle.md` et 1 dans `tests-generaux.md`.**
  - `BoutonsSelonLaGardeTest` (tests généraux) ;
  - `PagesDeLaSocieteDansUnEtablissementTest`, `EcranIndisponibleTest`, `MessagesDeLaSessionTest` (2) ;
  - `ListeDesEtablissementsTest` (Feature) · `test_jour_de_fermeture_au_calendrier_du_territoire` ;
  - `NominationAFaireTest` (2), `NommerUnResponsableTest` (1), `AnnulerUneNominationConcurrenceTest` ;
  - `CocherLesAutorisationsTest` et sa concurrence, `PorteeDUnAdministrateurTest` et sa concurrence, `DeuxOngletsTest` (2) ;
  - `PremierMotDePasseTest` (1), `PageComptesTest` (1) ;
  - `TransmettreLaProprieteTest` (2), `GestesDAdministrateurDesFichesTest` (3) ;
  - `CederUnEtablissementTest` (2) et sa concurrence, `ChangerLeSiretTest` (2) ;
  - `FermerUnEtablissementTest` (1), `RouvrirUnEtablissementTest` (2), `CreerUnEtablissementTest` (3),
    `ModifierUnEtablissementTest` (1), `ReglesDeLaBase/EtablissementTest` (1), `RepertoireMuetTest` (1).
- **Fondue (B3)** : `test_ferme_le_au_calendrier_de_l_etablissement` dans
  `test_carte_ferme_le_jour_de_la_fin_de_sa_derniere_periode`.
- **Complétées : 22 dans le module 1 et 1 dans les tests généraux.**
  - `AnnulerUneNominationTest` (2), `EspacesDesGestesTest`, `GestesProposesTest` · `test_afficher_un_ecran_n_ecrit_rien` ;
  - `CreerUnEtablissementTest` (2), `CederUnEtablissementTest`, `ChangerLeSiretTest`, `CalendrierDesTerritoiresTest` ;
  - `MenuEtPaletteTest` (2), `ModesEtLargeursTest` (390 px), `ListeDesEtablissementsTest` (2),
    `RoleEtAutorisationsTest` (fenêtre) ;
  - `GestesMontresEtAcceptesTest`, `FenetresAuClavierTest` (Tab), `AffichageSansAppelTest`, `DeuxOngletsTest` (2),
    `PagesDeRefusTest`, `GestesDAdministrateurDesFichesTest` ;
  - `PagesRefuseesTest` (tests généraux).

## 4. Contrôle final

Les commandes de la consigne, lancées depuis `maquette-et-cahier/` sur l'état final de la copie :

| Contrôle | Résultat | Sortie |
|---|---|---|
| `python3 -B maquette/demo/build.py` | code 0, C0 à C18 passent, page de travail écrite (3 360 602 octets) | `notes/build-final.log` |
| `python3 -B maquette/demo/build.py --publique` | code 0, page publique écrite (3 360 601 octets) | `notes/build-final-publique.log` |
| C16 seul (`outils/c16.py`) | 0 échec (14 avant la correction) | |
| `node --test 'maquette/tests/base/*.test.js'` | 3 043 tests, 3 043 réussis, 0 échec | `notes/node-final.log` |
| `bash maquette/run-all.sh` | « TOUT EST VERT : reconstruction, base et 48 tests en navigateur », code 0 | `notes/run-all-2.log` |

- **Le run-all et l'état final.** Après la construction de `run-all.sh`, seul `module-01-socle.md` a encore changé.
  - La reconstruction finale rend les deux pages identiques octet pour octet (même sha256, `notes/sha-avant.txt`).
  - Les 48 tests en navigateur ont donc éprouvé les pages de l'état final.
- **Mutations.** Les 18 mutations sont toutes tuées, chacune avec son test qui échoue (code 1) : 12 de la base
  (`mut/node-mutations-2.log`) et 6 en navigateur (`mut/navigateur-mutations.log`).
  - Chaque mutation tourne sur une copie neuve (`essais/mut/NOM`), page reconstruite après le remplacement.
  - Le détail de chacune est dans `mut/NOM.out`.

| Mutation en navigateur | Remplacement | Test | Ce qui échoue |
|---|---|---|---|
| `a1-bouton-ceder-sans-garde` | « Céder » montré sans `cession.verifier` | `tests/administrateur.js` | L. Fontaine et L. Ferrand voient « Céder » ; la carte et la fiche ne suivent plus la garde |
| `a1-bouton-siret-sans-garde` | « Changer de SIRET » montré sans `changement_de_siret.verifier` | `tests/administrateur.js` | L. Ferrand (une sélection) et Gustavia (fermé) le montrent ; la carte et la fiche ne suivent plus la garde |
| `a1-ceder-sans-mot-de-passe-envoye` | l'écran n'envoie plus le mot de passe | `tests/administrateur.js` | la cession acceptée est refusée par le serveur ; les étapes suivantes échouent |
| `a2-palette-pages-de-la-societe` | la palette du panneau reprend les pages de la société | `tests/palette.js` | la palette n'est plus le menu ; elle a des écrans de la société |
| `a2-achats-sans-revente` | « Achats » au menu sans « Revente d'articles » | `tests/palette.js` | `SPM` (« Hébergement » seul) a « Fournisseurs », « Factures d'achat »… au menu et à la palette |
| `a3-ancienne-route` | la route `x: 'm41e'` remise | `tests/soc-mobile.js` | « 1 routes n'affichent pas leur page » |

- **Ce qui n'a pas bougé.**
  - Dépôt principal : `git -C /home/user/piliqiediteur status` est vide.
  - Copie : 23 fichiers modifiés et 1 nouveau (`maquette/tests/palette.js`), sans commit.
  - Ni `CLAUDE.md`, ni `.claude/`, ni le registre n'ont changé.

## 5. Ce qui reste, ou demande l'éditeur

1. **Choix de l'éditeur** (section 1) : la comparaison du nom retapé (point 2), l'adresse tapée d'un écran d'une
   activité non cochée (point 3), les libellés de l'heure des trois territoires (point 4), les textes de la nomination
   et de la transmission (point 5), « Écran indisponible » au catalogue (point 1).
2. **Écriture de la cession et du nouveau SIRET.**
   - `cession.verifier` et `changement_de_siret.verifier` vérifient et n'écrivent rien.
   - La cession acceptée reste gardée dans la page (`transition.etabst`), et le NIC se contrôle à l'écran, jusqu'aux
     gestes de leur module.
   - La base ne sait donc pas qu'un établissement est cédé. Le menu cache ses gestes par une condition de l'écran
     (`!cede`, `estCedeM1`). La garde `refus.etablissements.deja_cede` n'est éprouvée que par les tests de la base, sur
     une ligne posée par le test.
   - Quand le geste de la cession existera, `!cede` disparaîtra de `entreesDuMenuM1` au profit de la garde seule.
   - Les entrées du cahier gardent pour cela leur marque « Attend l'écran de la maquette ».
3. **Palette d'un compte de cabinet.** A2 ne touche que le panneau d'un établissement d'une société.
   - La palette de l'espace du cabinet (`paletteItems`, branche `sp === 'cab'`) reste celle d'avant : pages des dossiers
     et du cabinet.
   - Une session de cabinet n'est jamais « dans le panneau d'un établissement » : `dansLePanneauDUnEtablissement`
     exige `sp === 'soc'`.
   - Le panneau de l'établissement où le cabinet facture ses honoraires, s'il vient dans la maquette, devra avoir la
     même palette que celle d'A2.
4. **Sans équivalent dans PILIQI** : C4-14 (outillage de la maquette) et C5-6 (contrôle C9 de la maquette ; dans
   PILIQI, Blade et la CSP). Aucune entrée.
5. **C4-11** : la fenêtre d'une case des charges vient avec L34. L'entrée de « Rôle et autorisations » le note.
6. **`cahier/5`, L02** : cinq territoires au lieu de dix (section 1, point 6).
7. **Questions du rapport 5** (« Questions pour l'éditeur ou le coordinateur », « Images à soumettre à l'éditeur »).
   - Réglées par cette correction :
     - les mots de passe de « Céder » et « Modifier le SIRET » (A1) ;
     - la palette Ctrl K du panneau (A2) ;
     - l'ancienne route de `soc-mobile.js` (A3).
   - Toujours ouvertes, rien n'y a changé ici :
     - l'inventaire de `tests/hidden-actions.js` (91 écrans à 800 px, 22 à 1 280 px, aucun du module 1) : le garder
       sans attente pour le module 1 ? ;
     - les images de la carte de la nomination quand l'établissement est fermé (`c5/captures/p20-ferme-*`), toujours à
       soumettre ;
     - le texte de `refus.comptes.nomination_changee` (section 1, point 5).
   - Les autres « Textes pour le coordinateur » du rapport 5 ne sont pas touchés par cette correction.
