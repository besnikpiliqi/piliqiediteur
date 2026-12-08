# `tests/Feature/Filament/RessourcesServiesParPiliqiTest.php`

- **Sort du fichier** : adapter
- **Module** : tests généraux (11)
- **Objet** : Désignation des fiches, pages refusées, ressources servies par PILIQI.
- **Tests** : 11 ; **assertions** (développées dans les aides) : 57 ; sorts : adapter 11

## `test_chaque_panneau_charge_la_police_servie_par_piliqi`

- **Ligne** : 34
- **Sort** : adapter
- **Module** : tests généraux
- **Clé** : `tests/Browser/Socle/AutresSitesTest` · `test_aucune_page_ne_demande_un_autre_site`
- **Données de départ** : préparation : DataProvider ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->get($page)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $reponse->assertOk()
2. ->assertSee('href="'.asset(PoliceServieParPiliqi::FEUILLE_DE_STYLE).'"', false)
3. $reponse->assertDontSee('fonts.bunny.net')
4. $this->assertFileExists(public_path(PoliceServieParPiliqi::FEUILLE_DE_STYLE))
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_chaque_panneau_sert_la_feuille_des_rangees_choisies_publiee_telle_quelle`

- **Ligne** : 51
- **Sort** : adapter
- **Module** : tests généraux
- **Clé** : `tests/Browser/Socle/AutresSitesTest` · `test_aucune_page_ne_demande_un_autre_site`
- **Entrée à créer** : `tests/Feature/Filament/RessourcesServiesParPiliqiTest` · `test_chaque_panneau_sert_la_feuille_des_rangees_choisies_publiee_telle_quelle` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : préparation : DataProvider ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->get($page)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. ->assertOk()
2. ->assertSee('css/app/rangees-choisies.css', false)
3. $this->assertFileEquals(resource_path('css/rangees-choisies.css'), public_path('css/app/rangees-choisies.css'))
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_chaque_panneau_sert_la_feuille_des_tableaux_publiee_telle_quelle`

- **Ligne** : 63
- **Sort** : adapter
- **Module** : tests généraux
- **Clé** : `tests/Browser/Socle/AutresSitesTest` · `test_aucune_page_ne_demande_un_autre_site`
- **Entrée à créer** : `tests/Feature/Filament/RessourcesServiesParPiliqiTest` · `test_chaque_panneau_sert_la_feuille_des_tableaux_publiee_telle_quelle` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : préparation : DataProvider ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->get($page)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. ->assertOk()
2. ->assertSee('css/app/tableaux.css', false)
3. $this->assertFileEquals(resource_path('css/tableaux.css'), public_path('css/app/tableaux.css'))
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_chaque_panneau_sert_la_feuille_des_fenetres_de_selection_publiee_telle_quelle`

- **Ligne** : 75
- **Sort** : adapter
- **Module** : tests généraux
- **Clé** : `tests/Browser/Socle/AutresSitesTest` · `test_aucune_page_ne_demande_un_autre_site`
- **Entrée à créer** : `tests/Feature/Filament/RessourcesServiesParPiliqiTest` · `test_chaque_panneau_sert_la_feuille_des_fenetres_de_selection_publiee_telle_quelle` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : préparation : DataProvider ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->get($page)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. ->assertOk()
2. ->assertSee('css/app/fenetres-de-selection.css', false)
3. $this->assertFileEquals(resource_path('css/fenetres-de-selection.css'), public_path('css/app/fenetres-de-selection.css'))
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_chaque_panneau_sert_la_feuille_des_graphiques_publiee_telle_quelle`

- **Ligne** : 88
- **Sort** : adapter
- **Module** : tests généraux
- **Clé** : `tests/Browser/Socle/AutresSitesTest` · `test_aucune_page_ne_demande_un_autre_site`
- **Entrée à créer** : `tests/Feature/Filament/RessourcesServiesParPiliqiTest` · `test_chaque_panneau_sert_la_feuille_des_graphiques_publiee_telle_quelle` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : préparation : DataProvider ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->get($page)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. ->assertOk()
2. ->assertSee('css/app/graphiques.css', false)
3. $this->assertFileEquals(resource_path('css/graphiques.css'), public_path('css/app/graphiques.css'))
4. $this->assertFileExists(public_path('js/filament/widgets/components/chart.js'))
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_chaque_panneau_sert_la_feuille_des_charges_publiee_telle_quelle`

- **Ligne** : 102
- **Sort** : adapter
- **Module** : tests généraux
- **Clé** : `tests/Browser/Socle/AutresSitesTest` · `test_aucune_page_ne_demande_un_autre_site`
- **Entrée à créer** : `tests/Feature/Filament/RessourcesServiesParPiliqiTest` · `test_chaque_panneau_sert_la_feuille_des_charges_publiee_telle_quelle` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : préparation : DataProvider ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->get($page)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. ->assertOk()
2. ->assertSee('css/app/charges.css', false)
3. $this->assertFileEquals(resource_path('css/charges.css'), public_path('css/app/charges.css'))
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_chaque_panneau_sert_la_feuille_de_l_arrondi_du_prix_de_vente_publiee_telle_quelle`

- **Ligne** : 114
- **Sort** : adapter
- **Module** : tests généraux
- **Clé** : `tests/Browser/Socle/AutresSitesTest` · `test_aucune_page_ne_demande_un_autre_site`
- **Entrée à créer** : `tests/Feature/Filament/RessourcesServiesParPiliqiTest` · `test_chaque_panneau_sert_la_feuille_de_l_arrondi_du_prix_de_vente_publiee_telle_quelle` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : préparation : DataProvider ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->get($page)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. ->assertOk()
2. ->assertSee('css/app/arrondi-du-prix-de-vente.css', false)
3. $this->assertFileEquals(resource_path('css/arrondi-du-prix-de-vente.css'), public_path('css/app/arrondi-du-prix-de-vente.css'))
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_chaque_panneau_sert_la_feuille_des_deux_modes_publiee_telle_quelle`

- **Ligne** : 127
- **Sort** : adapter
- **Module** : tests généraux
- **Clé** : `tests/Browser/Socle/AutresSitesTest` · `test_aucune_page_ne_demande_un_autre_site`
- **Entrée à créer** : `tests/Feature/Filament/RessourcesServiesParPiliqiTest` · `test_chaque_panneau_sert_la_feuille_des_deux_modes_publiee_telle_quelle` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : préparation : DataProvider ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->get($page)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. ->assertOk()
2. ->assertSee('css/app/deux-modes.css', false)
3. $this->assertFileEquals(resource_path('css/deux-modes.css'), public_path('css/app/deux-modes.css'))
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_chaque_panneau_sert_la_feuille_des_releves_de_caisse_publiee_telle_quelle`

- **Ligne** : 140
- **Sort** : adapter
- **Module** : tests généraux
- **Clé** : `tests/Browser/Socle/AutresSitesTest` · `test_aucune_page_ne_demande_un_autre_site`
- **Entrée à créer** : `tests/Feature/Filament/RessourcesServiesParPiliqiTest` · `test_chaque_panneau_sert_la_feuille_des_releves_de_caisse_publiee_telle_quelle` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : préparation : DataProvider ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->get($page)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. ->assertOk()
2. ->assertSee('css/app/releves-de-caisse.css', false)
3. $this->assertFileEquals(resource_path('css/releves-de-caisse.css'), public_path('css/app/releves-de-caisse.css'))
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_initiales_sont_la_premiere_lettre_des_deux_premiers_mots`

- **Ligne** : 161
- **Sort** : adapter
- **Module** : tests généraux
- **Clé** : `tests/Feature/Socle/PolitiqueDeContenuTest` · `test_en_tetes_de_chaque_page`
- **Entrée à créer** : `tests/Feature/Filament/RessourcesServiesParPiliqiTest` · `test_les_initiales_sont_la_premiere_lettre_des_deux_premiers_mots` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : préparation : DataProvider ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (3) :

~~~~~
1. $this->assertSame($initiales, InitialesDuCompte::initiales($nom))
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_image_des_initiales_est_dessinee_dans_l_adresse_sans_aucune_requete`

- **Ligne** : 166
- **Sort** : adapter
- **Module** : tests généraux
- **Clé** : `tests/Browser/Socle/AutresSitesTest` · `test_aucune_page_ne_demande_un_autre_site`
- **Données de départ** : fabriques : `User` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `(new InitialesDuCompte)`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertStringStartsWith('data:image/svg+xml;base64,', $adresse)
2. $this->assertNotFalse($svg)
3. $this->assertNotFalse(simplexml_load_string($svg), 'L\'image est un SVG bien formé, même avec un nom qui contient < et >.')
4. $this->assertStringContainsString('>L&lt;</text>', $svg)
5. $this->assertStringNotContainsString('ui-avatars.com', $adresse)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
