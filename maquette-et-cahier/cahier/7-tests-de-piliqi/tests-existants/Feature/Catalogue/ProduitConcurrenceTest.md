# `tests/Feature/Catalogue/ProduitConcurrenceTest.php`

- **Sort du fichier** : adapter
- **Module** : 5 (1)
- **Objet** : Produits.
- **Tests** : 1 ; **assertions** (développées dans les aides) : 8 ; sorts : adapter 1

## `test_la_meme_reference_creee_au_meme_instant_par_deux_membres_est_refusee_au_second`

- **Ligne** : 28
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `Magasin`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `->set($magasin)` ; `DB::transaction(function () use (&$concurrente, $magasinId): void { Produit::factory()->create(['reference' => 'ABC']); $concurrente = $this->demarre…` ; `->set(Magasin::query()->findOrFail($magasinId))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->fail("Au bout de {$limite} s, l'autre processus tourne sans attendre de verrou que tient le test : l'opération concurrente ne passerait pas après celle du test.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::attendreQueLeProcessusAttendeUnVerrou()
2. $this->assertInstanceOf(InvokedProcess::class, $concurrente)
3. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::attendreLeProcessusConcurrent()
4. $this->assertTrue($resultat->failed())
5. $this->assertSame(InvalidArgumentException::class.' : La référence « abc » est déjà celle d\'un autre produit.', self::erreurDuProcessus($resultat))
6. $this->assertSame(['ABC'], Produit::query()->pluck('reference')->all())
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
