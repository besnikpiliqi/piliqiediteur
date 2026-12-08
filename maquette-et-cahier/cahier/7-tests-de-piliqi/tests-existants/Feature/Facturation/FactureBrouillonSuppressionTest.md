# `tests/Feature/Facturation/FactureBrouillonSuppressionTest.php`

- **Sort du fichier** : adapter
- **Module** : 6 (2)
- **Objet** : Ventes, factures, avoirs, paiements, caisse et clôtures.
- **Tests** : 2 ; **assertions** (développées dans les aides) : 10 ; sorts : adapter 2

## `test_le_createur_peut_supprimer_son_propre_brouillon`

- **Ligne** : 22
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client`, `Produit` ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($createur)`.
- **Geste** : `app(CreerFactureAction::class)` ; `->handle($createur, $client, [ ['produit_id' => $produit->id, 'quantite' => 1], ])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertTrue($createur->can('delete', $facture))
3. $this->assertTrue($createur->can('deleteAny', Facture::class))
4. $this->assertModelMissing($facture)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_supprimer_un_brouillon_supprime_aussi_ses_lignes`

- **Ligne** : 43
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `User`, `Client`, `Produit` ; aides : `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($proprietaire)`.
- **Geste** : `app(CreerFactureAction::class)` ; `->handle(self::auteur(), $client, [ ['produit_id' => $produit->id, 'quantite' => 1], ])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertModelMissing($ligne)
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
