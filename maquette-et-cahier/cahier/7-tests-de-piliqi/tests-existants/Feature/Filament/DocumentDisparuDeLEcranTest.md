# `tests/Feature/Filament/DocumentDisparuDeLEcranTest.php`

- **Sort du fichier** : adapter
- **Module** : 26 (5)
- **Objet** : Écrans communs (fenêtres de sélection, liens, tableaux des fiches).
- **Tests** : 5 ; **assertions** (développées dans les aides) : 38 ; sorts : adapter 5

## `test_un_geste_sur_la_page_d_un_document_supprime_entre_temps_revient_a_la_liste_qui_dit_pourquoi`

- **Ligne** : 117
- **Sort** : adapter
- **Module** : 26
- **Clé** : à reprendre par le module 26
- **Données de départ** : préparation : setUp, DataProvider ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($this->responsable)`.
- **Geste** : `$this->get($ressource::getUrl($cle, ['record' => $enregistrement], tenant: $this->magasin))` ; `app(ComponentRegistry::class)` ; `$this->get($liste)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. ->assertOk()
3. $this->fail("Aucun composant {$nomDuComposant} dans la page.") ⟵ TestCase::instantaneLivewire()
4. $reponse->assertOk()
5. ->assertJsonPath('components.0.effects.redirect', $liste)
6. $this->assertSame($instantane, $reponse->json('components.0.snapshot'))
7. ->assertOk()
8. ->assertSee($refus)
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_adresse_d_un_brouillon_supprime_reste_introuvable`

- **Ligne** : 138
- **Sort** : adapter
- **Module** : 26
- **Clé** : à reprendre par le module 26
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `responsableDeTest()`, `facture()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($this->responsable)`.
- **Geste** : `$this->get($ressource::getUrl('edit', ['record' => $brouillon], tenant: $this->magasin))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. ->assertNotFound()
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_fenetre_ouverte_sur_une_ligne_supprimee_entre_temps_se_ferme_et_la_liste_le_dit`

- **Ligne** : 169
- **Sort** : adapter
- **Module** : 26
- **Clé** : à reprendre par le module 26
- **Données de départ** : préparation : setUp, DataProvider ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($this->responsable)`.
- **Geste** : `Livewire::test($liste)` ; `->mountTableAction($bouton, $enregistrement)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. ->assertTableActionMounted($bouton)
3. ->assertHasNoErrors()
4. ->assertNotified($liste::LIGNE_DISPARUE)
5. ->assertSet('mountedTableActions', [])
6. ->assertSet('mountedTableActionRecord', null)
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_bouton_d_une_ligne_supprimee_entre_temps_le_dit`

- **Ligne** : 192
- **Sort** : adapter
- **Module** : 26
- **Clé** : à reprendre par le module 26
- **Données de départ** : préparation : setUp, DataProvider ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($this->responsable)`.
- **Geste** : `Livewire::test($liste)` ; `->call('mountTableAction', $bouton, (string) $enregistrement->getKey())`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. ->assertCanSeeTableRecords([$enregistrement])
3. ->assertNotified($liste::LIGNE_DISPARUE)
4. ->assertSet('mountedTableActions', [])
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_enregistrement_d_une_fiche_archivee_entre_temps_est_refuse_et_le_dit`

- **Ligne** : 230
- **Sort** : adapter
- **Module** : 26
- **Clé** : à reprendre par le module 26
- **Données de départ** : préparation : setUp, DataProvider ; fabriques : `Client`, `Fournisseur`, `Produit` ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($this->responsable)`.
- **Geste** : `$this->get($ressource::getUrl('edit', ['record' => $fiche], tenant: $this->magasin))` ; `app(ComponentRegistry::class)` ; `$this->archiverLeFournisseurDeLaSociete($archivee)` ; `app(ArchiverUneFicheAction::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. ->assertOk()
3. $this->fail("Aucun composant {$nomDuComposant} dans la page.") ⟵ TestCase::instantaneLivewire()
4. $reponse->assertOk()
5. ->assertJsonMissingPath('components.0.effects.redirect')
6. $this->assertSame([$fiche instanceof Fournisseur ? ModifierUneFicheAction::REFUS_FOURNISSEUR_ARCHIVE : ModifierUneFicheAction::REFUS_ARCHIVEE], collect(session('filament.notifications'))->pluck('title')->all())
7. $this->assertTrue($fiche->fresh()->trashed())
8. $this->assertSame($avant, $fiche->fresh()->getAttribute($champ))
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
