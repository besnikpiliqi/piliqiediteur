# `tests/Feature/Qualite/PlafondsDeRequetesTest.php`

- **Sort du fichier** : adapter
- **Module** : tests généraux (7)
- **Objet** : Câblage, qualité, recherche et styles communs.
- **Tests** : 7 ; **assertions** (développées dans les aides) : 57 ; sorts : adapter 7

## `test_une_page_principale_lit_la_base_autant_de_fois_avec_deux_lignes_ou_huit`

- **Ligne** : 103
- **Sort** : adapter
- **Module** : tests généraux
- **Clé** : `tests/Browser/Socle/HarnaisDuNavigateurTest` · `test_le_compteur_de_requetes_compte_juste`
- **Entrée à créer** : `tests/Feature/Qualite/PlafondsDeRequetesTest` · `test_une_page_principale_lit_la_base_autant_de_fois_avec_deux_lignes_ou_huit` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : préparation : setUp, DataProvider ; aides : `ouvrirUneSociete()`, `responsableDeTest()`, `remplir()` ; horloge : `$this->travelTo(self::aParis('2026-10-01 10:00:00'))` ; comptes : `$this->actingAs($this->responsable)`.
- **Geste** : `$this->get($adresse)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. ->assertOk()
3. ->assertOk()
4. $this->assertSame($requetes[2], $requetes[8], "La page {$page} lit la base une fois de plus par ligne.")
5. $this->assertLessThanOrEqual($plafond, $requetes[8])
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_liste_des_ventes_a_l_export_lit_la_base_autant_de_fois_avec_deux_lignes_ou_huit`

- **Ligne** : 125
- **Sort** : adapter
- **Module** : tests généraux
- **Clé** : `tests/Browser/Socle/GestesDAffichageTest` · `test_chaque_geste_d_affichage_fait_zero_requete`
- **Entrée à créer** : `tests/Feature/Qualite/PlafondsDeRequetesTest` · `test_la_liste_des_ventes_a_l_export_lit_la_base_autant_de_fois_avec_deux_lignes_ou_huit` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : préparation : setUp ; fabriques : `Client`, `Produit` ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : `$this->travelTo(self::aParis('2026-10-01 10:00:00'))` ; comptes : `$this->actingAs($this->responsable)`.
- **Geste** : `app(CreerFactureAction::class)` ; `->handle($this->responsable, $client, [['produit_id' => $produit->getKey(), 'quantite' => 1]], [ 'nature_operation' => NatureOperation::ExportHorsUe,…` ; `app(CalculateurLigne::class)` ; `app(EmettreFactureAction::class)` ; `->handle($this->responsable, $brouillon, ReglementComptant::horsDeLaCaisse([$virement]))` ; `$this->get($adresse)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. ->assertOk()
3. ->assertSee('Preuve à fournir')
4. ->assertOk()
5. $this->assertSame($requetes[2], $requetes[8], 'La liste des ventes lit la base une fois de plus par vente à l\'export.')
6. $this->assertLessThanOrEqual(90, $requetes[8])
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_pdf_d_une_facture_lit_la_base_autant_de_fois_avec_deux_lignes_ou_vingt`

- **Ligne** : 149
- **Sort** : adapter
- **Module** : tests généraux
- **Clé** : `tests/Browser/Socle/HarnaisDuNavigateurTest` · `test_le_compteur_de_requetes_compte_juste`
- **Entrée à créer** : `tests/Feature/Qualite/PlafondsDeRequetesTest` · `test_le_pdf_d_une_facture_lit_la_base_autant_de_fois_avec_deux_lignes_ou_vingt` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : préparation : setUp ; fabriques : `Produit`, `Client` ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : `$this->travelTo(self::aParis('2026-10-01 10:00:00'))` ; comptes : `$this->actingAs($this->responsable)`.
- **Geste** : `app(FacturePdfGenerator::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertSame($requetes[2], $requetes[20], 'Le PDF lit la base une fois de plus par ligne.')
3. $this->assertLessThanOrEqual(40, $requetes[20])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_page_de_la_societe_lit_la_base_autant_de_fois_avec_un_magasin_ou_trois`

- **Ligne** : 185
- **Sort** : adapter
- **Module** : tests généraux
- **Clé** : `tests/Browser/Socle/HarnaisDuNavigateurTest` · `test_le_compteur_de_requetes_compte_juste`
- **Entrée à créer** : `tests/Feature/Qualite/PlafondsDeRequetesTest` · `test_une_page_de_la_societe_lit_la_base_autant_de_fois_avec_un_etablissement_ou_trois` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : préparation : setUp, DataProvider ; aides : `ouvrirUneSociete()`, `responsableDeTest()`, `proprietaireDe()`, `administrateur()`, `ouvrirUnAutreMagasin()`, `remplirLaCaisseEtLesFactures()` ; horloge : `$this->travelTo(self::aParis('2026-10-01 10:00:00'))` ; comptes : `$this->actingAs($this->responsable)` ; `$this->actingAs($compte)`.
- **Geste** : `app(TenantContext::class)` ; `$this->get($adresse)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. ->assertOk()
3. ->assertOk()
4. ->assertSee($magasins[$nombre - 1]->nom)
5. $this->assertSame($parNombre[1], $parNombre[3], "La page {$page} lit la base une fois de plus par magasin pour le {$role}.")
6. $this->assertLessThanOrEqual($plafond, $parNombre[3], $role)
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_page_des_charges_lit_la_base_autant_de_fois_avec_un_magasin_et_deux_charges_ou_trois_et_vingt`

- **Ligne** : 224
- **Sort** : adapter
- **Module** : tests généraux
- **Clé** : `tests/Browser/Socle/HarnaisDuNavigateurTest` · `test_le_compteur_de_requetes_compte_juste`
- **Entrée à créer** : `tests/Feature/Qualite/PlafondsDeRequetesTest` · `test_la_page_des_charges_lit_la_base_autant_de_fois_avec_un_etablissement_et_deux_charges_ou_trois_et_vingt` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `responsableDeTest()`, `proprietaireDe()`, `ouvrirUnAutreMagasin()` ; horloge : `$this->travelTo(self::aParis('2026-10-01 10:00:00'))` ; comptes : `$this->actingAs($this->responsable)` ; `$this->actingAs($proprietaire)`.
- **Geste** : `app(TenantContext::class)` ; `app(DeposerUneChargeAction::class)` ; `->handle($proprietaire, $societe, SaisieDeCharge::duFormulaire([ 'type' => 'piliqi:'.$types[$deposees % count($types)], 'fournisseur' => 'Fournisseur…` ; `$this->get($adresse)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. ->assertOk()
3. ->assertOk()
4. ->assertSee('Ce qui est déjà saisi')
5. ->assertSee('P-'.($nombreDeCharges - 1))
6. $this->assertSame($requetes[1], $requetes[3], 'La page des charges lit la base une fois de plus par magasin ou par charge.')
7. $this->assertLessThanOrEqual(45, $requetes[3])
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_tableau_de_bord_du_cabinet_lit_la_base_autant_de_fois_avec_un_client_ou_trois`

- **Ligne** : 268
- **Sort** : adapter
- **Module** : tests généraux
- **Clé** : `tests/Browser/Socle/GestesDAffichageTest` · `test_chaque_geste_d_affichage_fait_zero_requete`
- **Entrée à créer** : `tests/Feature/Qualite/PlafondsDeRequetesTest` · `test_le_tableau_de_bord_du_cabinet_lit_la_base_autant_de_fois_avec_un_client_ou_trois` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `responsableDeTest()`, `ouvrirUnCabinet()`, `proprietaireDuCabinet()`, `lierLeCabinet()`, `remplirLaCaisseEtLesFactures()` ; horloge : `$this->travelTo(self::aParis('2026-10-01 10:00:00'))` ; comptes : `$this->actingAs($this->responsable)` ; `$this->actingAs($proprietaire)`.
- **Geste** : `$this->lierLeCabinet($cabinet, $this->magasin)` ; `$this->lierLeCabinet($cabinet, $client)` ; `app(TenantContext::class)` ; `$this->get($adresse)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (11) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
5. ->assertOk()
6. ->assertOk()
7. ->assertSee($clients[$nombre - 1]->societe()->firstOrFail()->raison_sociale)
8. $this->assertSame($requetes[1], $requetes[3], 'Le tableau de bord du cabinet lit la base une fois de plus par client.')
9. $this->assertLessThanOrEqual(60, $requetes[3])
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_grille_des_graphiques_lit_la_base_autant_de_fois_avec_un_magasin_ou_trois`

- **Ligne** : 321
- **Sort** : adapter
- **Module** : tests généraux
- **Clé** : `tests/Browser/Socle/HarnaisDuNavigateurTest` · `test_le_compteur_de_requetes_compte_juste`
- **Entrée à créer** : `tests/Feature/Qualite/PlafondsDeRequetesTest` · `test_la_grille_des_graphiques_lit_la_base_autant_de_fois_avec_un_etablissement_ou_trois` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : préparation : setUp, DataProvider ; aides : `ouvrirUneSociete()`, `responsableDeTest()`, `proprietaireDe()`, `proprietaireDuCabinet()`, `ouvrirUnCabinet()`, `lierLeCabinet()`, `remplirLaCaisseEtLesFactures()`, `ouvrirUnAutreMagasin()` ; horloge : `$this->travelTo(self::aParis('2026-10-01 10:00:00'))` ; comptes : `$this->actingAs($this->responsable)`.
- **Geste** : `$this->lierLeCabinet($cabinet, $this->magasin)` ; `app(TenantContext::class)` ; `app(PreferencesDesGraphiques::class)` ; `Livewire::test(GrilleDesGraphiques::class, $parametres)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. ->assertSee('CA HT du mois')
5. ->assertSee('Valeur du stock au coût moyen')
6. $this->assertSame($requetes[1], $requetes[3], "La grille de l'écran {$ecran} lit la base une fois de plus par magasin.")
7. $this->assertLessThanOrEqual(45, $requetes[3], $ecran)
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
