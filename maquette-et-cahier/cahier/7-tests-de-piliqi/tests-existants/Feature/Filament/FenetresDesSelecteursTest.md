# `tests/Feature/Filament/FenetresDesSelecteursTest.php`

- **Sort du fichier** : adapter
- **Module** : 26 (4)
- **Objet** : Écrans communs (fenêtres de sélection, liens, tableaux des fiches).
- **Tests** : 4 ; **assertions** (développées dans les aides) : 36 ; sorts : adapter 4

## `test_chaque_composant_livewire_de_l_application_se_retrouve_par_son_nom`

- **Ligne** : 49
- **Sort** : adapter
- **Module** : 26
- **Clé** : à reprendre par le module 26
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertSame($classe, ltrim($registre->getClass($registre->getName($classe)), '\\'), $classe)
2. $this->assertContains(SelecteurDeClients::class, $composants)
3. $this->assertContains(SelecteurDeProduits::class, $composants)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_chaque_composant_monte_par_une_vue_se_retrouve_par_son_nom`

- **Ligne** : 67
- **Sort** : adapter
- **Module** : 26
- **Clé** : à reprendre par le module 26
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertSame($classe, ltrim($registre->getClass($registre->getName($classe)), '\\'), $vue->getRelativePathname())
2. $this->assertContains(SelecteurDeClients::class, $classesMontees)
3. $this->assertContains(SelecteurDeProduits::class, $classesMontees)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_clic_dans_la_fenetre_des_clients_pose_le_client_choisi_dans_la_page`

- **Ligne** : 105
- **Sort** : adapter
- **Module** : 26
- **Clé** : à reprendre par le module 26
- **Données de départ** : préparation : DataProvider ; fabriques : `Client` ; aides : `ouvrirLeMagasinDuResponsable()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->get($adresse)` ; `app(ComponentRegistry::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (12) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FenetresDesSelecteursTest::ouvrirLeMagasinDuResponsable() → TestCase::ouvrirUneSociete()
2. $this->fail("Aucun composant {$nomDuComposant} dans la page.") ⟵ TestCase::instantaneLivewire()
3. ->assertOk()
4. ->assertOk()
5. $this->fail("Aucun composant {$nomDuComposant} dans la page.") ⟵ TestCase::instantaneLivewire()
6. $clic->assertOk()
7. $this->assertSame([['name' => SelecteurDeClients::EVENEMENT, 'params' => ['clientId' => $choisi->getKey()]]], $clic->json('components.0.effects.dispatches'))
8. $reception->assertOk()
9. $this->assertSame($choisi->getKey(), $etat['data']['client_id'])
10. $this->assertSame([], $etat['mountedFormComponentActions'])
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_clic_dans_la_fenetre_des_produits_puis_ajouter_pose_la_ligne_dans_la_page`

- **Ligne** : 128
- **Sort** : adapter
- **Module** : 26
- **Clé** : à reprendre par le module 26
- **Données de départ** : préparation : DataProvider ; fabriques : `Produit` ; aides : `ouvrirLeMagasinDuResponsable()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->get($adresse)` ; `app(ComponentRegistry::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (14) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FenetresDesSelecteursTest::ouvrirLeMagasinDuResponsable() → TestCase::ouvrirUneSociete()
2. $this->fail("Aucun composant {$nomDuComposant} dans la page.") ⟵ TestCase::instantaneLivewire()
3. ->assertOk()
4. ->assertOk()
5. $this->fail("Aucun composant {$nomDuComposant} dans la page.") ⟵ TestCase::instantaneLivewire()
6. $clic->assertOk()
7. $ajout->assertOk()
8. $this->assertSame([['name' => SelecteurDeProduits::EVENEMENT, 'params' => ['selection' => [['produit_id' => $bougie->getKey(), 'quantite' => 1]], 'envoi' => $envoi]]], $ajout->json('components.0.effects.dispatches'))
9. $reception->assertOk()
10. $this->assertCount(1, $lignesDeLaBougie)
11. $this->assertSame(1, (int) $lignesDeLaBougie[0]['quantite'])
12. $this->assertSame([], $etat['mountedFormComponentActions'])
13. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
14. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
