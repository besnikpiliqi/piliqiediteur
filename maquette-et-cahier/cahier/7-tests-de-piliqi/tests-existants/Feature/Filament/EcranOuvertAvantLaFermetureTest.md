# `tests/Feature/Filament/EcranOuvertAvantLaFermetureTest.php`

- **Sort du fichier** : adapter
- **Module** : 1 (5)
- **Objet** : Écrans du socle : établissement, équipe, notifications, panneaux.
- **Tests** : 5 ; **assertions** (développées dans les aides) : 61 ; sorts : adapter 5

## `test_un_bouton_confirme_apres_la_fermeture_du_magasin_est_refuse_et_le_dit`

- **Ligne** : 125
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/FermerUnEtablissementTest` · `test_etablissement_deja_ferme`
- **Données de départ** : préparation : DataProvider ; fabriques : `Fournisseur`, `Produit`, `Client` ; aides : `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `MAGASIN_FERME`.
- **Geste** : `app(FermerMagasinAction::class)` ; `->handle($this->proprietaireDe($magasin), Magasin::query()->findOrFail($magasin->id), MotifFermeture::Temporaire, 'password')` ; `app(TenantContext::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A10 : le texte vérifié devient le message du catalogue de la maquette, celui de l'entrée du cahier (`messages-fr.json`).
- **Assertions** (13) :

~~~~~
1. self::assertTrue($classe::query()->whereKey($document->getKey())->exists()) ⟵ fournisseur boutons()
2. self::assertFalse($fiche->fresh()->trashed()) ⟵ fournisseur boutons()
3. self::assertTrue($fiche->fresh()->trashed()) ⟵ fournisseur boutons()
4. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ EcranOuvertAvantLaFermetureTest::dansLaBoutique() → TestCase::ouvrirUneSociete()
5. $this->assertFalse(app(TenantContext::class)->magasin()->estFerme())
6. ->assertNotified($refus) ⟵ EcranOuvertAvantLaFermetureTest::confirmer()
7. ->assertNotified($refus) ⟵ EcranOuvertAvantLaFermetureTest::confirmer()
8. ->assertNotified('1 ligne cochée n\'a pas été supprimée') ⟵ EcranOuvertAvantLaFermetureTest::confirmer()
9. ->assertNotDispatched('deselectAllTableRecords') ⟵ EcranOuvertAvantLaFermetureTest::confirmer()
10. ->assertNotified('1 ligne cochée n\'a pas été archivée') ⟵ EcranOuvertAvantLaFermetureTest::confirmer()
11. ->assertNotDispatched('deselectAllTableRecords') ⟵ EcranOuvertAvantLaFermetureTest::confirmer()
12. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
13. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_bouton_confirme_apres_la_suspension_de_son_auteur_est_refuse_et_le_dit`

- **Ligne** : 144
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/DroitsDansLaTransactionConcurrenceTest` · `test_compte_suspendu_entre_le_controle_et_l_ecriture_refuse`
- **Données de départ** : préparation : DataProvider ; fabriques : `Fournisseur`, `Produit`, `Client` ; aides : `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ChangerStatutCompteAction::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A10 : le texte vérifié devient le message du catalogue de la maquette, celui de l'entrée du cahier (`messages-fr.json`).
- **Assertions** (13) :

~~~~~
1. self::assertTrue($classe::query()->whereKey($document->getKey())->exists()) ⟵ fournisseur boutons()
2. self::assertFalse($fiche->fresh()->trashed()) ⟵ fournisseur boutons()
3. self::assertTrue($fiche->fresh()->trashed()) ⟵ fournisseur boutons()
4. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ EcranOuvertAvantLaFermetureTest::dansLaBoutique() → TestCase::ouvrirUneSociete()
5. $this->assertTrue(auth()->user()->estActif())
6. ->assertNotified($refus) ⟵ EcranOuvertAvantLaFermetureTest::confirmer()
7. ->assertNotified($refus) ⟵ EcranOuvertAvantLaFermetureTest::confirmer()
8. ->assertNotified('1 ligne cochée n\'a pas été supprimée') ⟵ EcranOuvertAvantLaFermetureTest::confirmer()
9. ->assertNotDispatched('deselectAllTableRecords') ⟵ EcranOuvertAvantLaFermetureTest::confirmer()
10. ->assertNotified('1 ligne cochée n\'a pas été archivée') ⟵ EcranOuvertAvantLaFermetureTest::confirmer()
11. ->assertNotDispatched('deselectAllTableRecords') ⟵ EcranOuvertAvantLaFermetureTest::confirmer()
12. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
13. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_formulaire_enregistre_apres_la_fermeture_du_magasin_est_refuse_et_le_dit`

- **Ligne** : 199
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/FermerUnEtablissementTest` · `test_etablissement_deja_ferme`
- **Données de départ** : préparation : DataProvider ; fabriques : `Client`, `Fournisseur`, `Produit`, `Service` ; aides : `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `MAGASIN_FERME`.
- **Geste** : `app(FermerMagasinAction::class)` ; `->handle($this->proprietaireDe($magasin), Magasin::query()->findOrFail($magasin->id), MotifFermeture::Temporaire, 'password')` ; `app(TenantContext::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (10) :

~~~~~
1. self::assertSame(0, $classe::withoutGlobalScopes()->where('nom', $nom)->count()) ⟵ fournisseur formulaires()
2. self::assertSame(30, $magasin()->delai_paiement_jours) ⟵ fournisseur formulaires()
3. self::assertNull($magasin()->telephone) ⟵ fournisseur formulaires()
4. self::assertFalse($magasin()->prix_vente_automatique) ⟵ fournisseur formulaires()
5. self::assertFalse($magasin()->relances_automatiques) ⟵ fournisseur formulaires()
6. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ EcranOuvertAvantLaFermetureTest::dansLaBoutique() → TestCase::ouvrirUneSociete()
7. $this->assertFalse(app(TenantContext::class)->magasin()->estFerme())
8. ->assertNotified(self::MAGASIN_FERME)
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_formulaire_enregistre_apres_la_suspension_de_son_auteur_est_refuse_et_le_dit`

- **Ligne** : 217
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/DroitsDansLaTransactionConcurrenceTest` · `test_compte_suspendu_entre_le_controle_et_l_ecriture_refuse`
- **Données de départ** : préparation : DataProvider ; fabriques : `Client`, `Fournisseur`, `Produit`, `Service` ; aides : `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ChangerStatutCompteAction::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (10) :

~~~~~
1. self::assertSame(0, $classe::withoutGlobalScopes()->where('nom', $nom)->count()) ⟵ fournisseur formulaires()
2. self::assertSame(30, $magasin()->delai_paiement_jours) ⟵ fournisseur formulaires()
3. self::assertNull($magasin()->telephone) ⟵ fournisseur formulaires()
4. self::assertFalse($magasin()->prix_vente_automatique) ⟵ fournisseur formulaires()
5. self::assertFalse($magasin()->relances_automatiques) ⟵ fournisseur formulaires()
6. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ EcranOuvertAvantLaFermetureTest::dansLaBoutique() → TestCase::ouvrirUneSociete()
7. $this->assertTrue(auth()->user()->estActif())
8. ->assertNotified(LecteurDesDroits::REFUS)
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_formulaire_envoye_par_le_navigateur_apres_la_fermeture_revient_au_tableau_de_bord_qui_dit_pourquoi`

- **Ligne** : 267
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/FermerUnEtablissementTest` · `test_proprietaire_ferme_temporairement_ou_pour_cessation`
- **Données de départ** : préparation : DataProvider ; fabriques : `Client`, `Fournisseur`, `Produit` ; aides : `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `MAGASIN_FERME`.
- **Geste** : `$this->get($adresse($magasin))` ; `app(ComponentRegistry::class)` ; `app(FermerMagasinAction::class)` ; `->handle($this->proprietaireDe($magasin), Magasin::query()->findOrFail($magasin->id), MotifFermeture::Temporaire, 'password')` ; `$this->get($tableauDeBord)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (15) :

~~~~~
1. self::assertSame(0, $classe::withoutGlobalScopes()->where('nom', $nom)->count()) ⟵ fournisseur pagesEnvoyeesParLeNavigateur()
2. self::assertSame(30, $magasin()->delai_paiement_jours) ⟵ fournisseur pagesEnvoyeesParLeNavigateur()
3. self::assertNull($magasin()->telephone) ⟵ fournisseur pagesEnvoyeesParLeNavigateur()
4. self::assertFalse($magasin()->prix_vente_automatique) ⟵ fournisseur pagesEnvoyeesParLeNavigateur()
5. self::assertFalse($magasin()->relances_automatiques) ⟵ fournisseur pagesEnvoyeesParLeNavigateur()
6. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ EcranOuvertAvantLaFermetureTest::dansLaBoutique() → TestCase::ouvrirUneSociete()
7. $this->fail("Aucun composant {$nomDuComposant} dans la page.") ⟵ TestCase::instantaneLivewire()
8. ->assertOk()
9. $reponse->assertOk()
10. ->assertJsonPath('components.0.effects.redirect', $tableauDeBord)
11. $this->assertSame($instantane, $reponse->json('components.0.snapshot'))
12. ->assertOk()
13. ->assertSee(self::MAGASIN_FERME)
14. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
15. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
