# `tests/Feature/Facturation/FactureNeSePasSupprimeTest.php`

- **Sort du fichier** : adapter
- **Module** : 6 (4)
- **Objet** : Ventes, factures, avoirs, paiements, caisse et clôtures.
- **Tests** : 4 ; **assertions** (développées dans les aides) : 22 ; sorts : adapter 3, garder 1

## `test_meme_le_proprietaire_ne_peut_pas_supprimer_une_facture_emise`

- **Ligne** : 29
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `User`, `Client`, `Produit` ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($proprietaire)` ; `$this->actingAs($vendeur)`.
- **Geste** : `app(CreerFactureAction::class)` ; `->handle(self::auteur(), $client, [ ['produit_id' => $produit->id, 'quantite' => 1], ])` ; `app(EmettreFactureAction::class)` ; `->handle(self::auteur(), $facture)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire->can('delete', $facture))
3. $this->assertFalse($proprietaire->can('forceDelete', $facture))
4. $this->assertFalse($vendeur->can('delete', $facture))
5. $this->assertFalse($vendeur->can('forceDelete', $facture))
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_facture_corrigee_par_un_avoir_total_reste_definitivement_non_supprimable`

- **Ligne** : 52
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `User`, `Client`, `Produit` ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($proprietaire)` ; `$this->actingAs($vendeur)`.
- **Geste** : `app(CreerFactureAction::class)` ; `->handle(self::auteur(), $client, [ ['produit_id' => $produit->id, 'quantite' => 1], ])` ; `app(EmettreFactureAction::class)` ; `->handle(self::auteur(), $facture)` ; `app(EnregistrerAvoirAction::class)` ; `->handle(self::auteur(), $client, [ ['ligne_facture_id' => $facture->lignes->firstOrFail()->id, 'quantite' => 1], ], 'Erreur de saisie')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire->can('delete', $facture->fresh()))
3. $this->assertFalse($proprietaire->can('update', $facture->fresh()))
4. $this->assertFalse($vendeur->can('delete', $facture->fresh()))
5. $this->assertFalse($vendeur->can('update', $facture->fresh()))
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_modele_facture_ne_possede_aucune_capacite_de_suppression_douce`

- **Ligne** : 78
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (3) :

~~~~~
1. $this->assertFalse(method_exists(Facture::class, 'trashed'))
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_seul_le_brouillon_est_modifiable_pas_une_facture_emise`

- **Ligne** : 92
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client`, `Produit` ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($vendeur)`.
- **Geste** : `app(CreerFactureAction::class)` ; `->handle($vendeur, $client, [ ['produit_id' => $produit->id, 'quantite' => 1], ])` ; `app(EmettreFactureAction::class)` ; `->handle($vendeur, app(CreerFactureAction::class)->handle($vendeur, $client, [ ['produit_id' => $produit->id, 'quantite' => 1], ]) )`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertTrue($vendeur->can('update', $brouillon))
3. $this->assertFalse($vendeur->can('update', $emise))
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
