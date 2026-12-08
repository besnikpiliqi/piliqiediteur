# `tests/Feature/Filament/QuantiteDeLaLigneDAchatEnDirectTest.php`

- **Sort du fichier** : adapter
- **Module** : 5 (2)
- **Objet** : Écrans des produits, des achats et du stock.
- **Tests** : 2 ; **assertions** (développées dans les aides) : 11 ; sorts : adapter 2

## `test_la_quantite_de_la_fenetre_d_ajout_se_recalcule_pendant_la_frappe`

- **Ligne** : 36
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `Produit`, `Fournisseur` ; aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($this->proprietaireDe($magasin))`.
- **Geste** : `Livewire::test(CreateFactureAchat::class)` ; `->fillForm(['fournisseur_id' => Fournisseur::factory()->create()->id, 'date_facture' => '2026-01-15'])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertMatchesRegularExpression('/wire:model\.live\.unintrusive="[^"]*\.quantite"/', $html, 'La quantité doit se recalculer à chaque frappe, sans être réécrite pendant la frappe.',)
3. $this->assertDoesNotMatchRegularExpression('/wire:model\.(?:live\.)?blur="[^"]*\.quantite"/', $html, 'La quantité ne doit pas attendre la sortie du champ pour se recalculer.',)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_quantite_du_formulaire_de_ligne_est_calculee_en_direct_dans_les_deux_fenetres`

- **Ligne** : 77
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : DataProvider ; aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($this->proprietaireDe($magasin))`.
- **Geste** : `(new ReflectionMethod(FactureAchatResource::class, 'formulaireDeLigne'))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(TextInput::class, $quantite)
3. $this->assertTrue($quantite->isLive(), 'La quantité doit être liée au serveur.')
4. $this->assertFalse($quantite->isLiveOnBlur(), 'La quantité ne doit pas attendre la sortie du champ.')
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
