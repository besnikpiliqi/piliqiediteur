# `tests/Feature/Catalogue/OrigineDesProduitsTest.php`

- **Sort du fichier** : adapter
- **Module** : 5 (4)
- **Objet** : Produits.
- **Tests** : 4 ; **assertions** (développées dans les aides) : 26 ; sorts : adapter 2, garder 2

## `test_un_produit_cree_hors_d_un_achat_ou_d_un_inventaire_est_refuse`

- **Ligne** : 41
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : aides : `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `REFUS`.
- **Geste** : `(new Produit(['reference' => 'ECR-1', 'nom' => 'Écran', 'prix_vente_ttc' => 10, 'taux_tva' => 20]))` ; `app(OrigineDesProduits::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => Produit::query()->create(['nom' => 'Écran', 'prix_vente_ttc' => 10, 'taux_tva' => 20]), LogicException::class, self::REFUS)
3. $this->assertThrows(fn () => (new Produit(['reference' => 'ECR-1', 'nom' => 'Écran', 'prix_vente_ttc' => 10, 'taux_tva' => 20]))->save(), LogicException::class, self::REFUS)
4. $this->assertSame(0, Produit::withTrashed()->count())
5. $this->assertFalse(SequenceDocument::query()->where('magasin_id', $magasin->id)->where('type_document', TypeDocument::Produit->value)->exists())
6. $this->assertNull(app(OrigineDesProduits::class)->ouverte())
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_valider_un_achat_cree_ses_produits`

- **Ligne** : 58
- **Sort** : garder
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `Fournisseur` ; aides : `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `REFUS`.
- **Geste** : `app(CreerFactureAchatAction::class)` ; `->handle(self::auteur(), $fournisseur, [ ['produit' => ['nom' => 'Câble USB-C', 'reference' => 'CBL-USBC', 'prix_vente_ttc' => 10, 'taux_tva' => 20],…` ; `->handle(self::auteur(), $fournisseur, [ ['produit' => ['nom' => 'Autre câble', 'reference' => 'cbl-usbc', 'prix_vente_ttc' => 12, 'taux_tva' => 20],…` ; `app(ValiderFactureAchatAction::class)` ; `->handle(self::auteur(), $brouillon)` ; `->handle(self::auteur(), $refuse)` ; `app(OrigineDesProduits::class)`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame(0, Produit::query()->count())
3. $this->assertThrows(fn () => app(ValiderFactureAchatAction::class)->handle(self::auteur(), $refuse), InvalidArgumentException::class, 'La référence « cbl-usbc » est déjà celle d\'un autre produit.')
4. $this->assertSame(['CBL-USBC', $fournisseur->id, '2.0000', 3], [$cable->reference, $cable->fournisseur_id, $cable->cmup_ht, $cable->stock_quantite])
5. $this->assertNull(app(OrigineDesProduits::class)->ouverte())
6. $this->assertThrows(fn () => Produit::query()->create(['nom' => 'Écran', 'prix_vente_ttc' => 10, 'taux_tva' => 20]), LogicException::class, self::REFUS)
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_valider_un_inventaire_d_ouverture_cree_ses_produits`

- **Ligne** : 83
- **Sort** : garder
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : aides : `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerInventaireOuvertureAction::class)` ; `->handle(self::auteur(), [ ['produit' => ['nom' => 'Carnet A5', 'reference' => 'CARNET-A5', 'prix_vente_ttc' => '4.90', 'taux_tva' => '20'], 'quantit…` ; `app(ValiderInventaireOuvertureAction::class)` ; `->handle(self::auteur(), $brouillon)` ; `app(OrigineDesProduits::class)`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame(0, Produit::query()->count())
3. $this->assertSame(['CARNET-A5', null, '2.0000', 10], [$carnet->reference, $carnet->fournisseur_id, $carnet->cmup_ht, $carnet->stock_quantite])
4. $this->assertNull(app(OrigineDesProduits::class)->ouverte())
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_requete_livewire_forgee_vers_la_creation_d_un_produit_ne_cree_rien`

- **Ligne** : 103
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `User` ; aides : `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($proprietaire)`.
- **Geste** : `Livewire::test(ListProduits::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame(0, Produit::withTrashed()->count())
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
