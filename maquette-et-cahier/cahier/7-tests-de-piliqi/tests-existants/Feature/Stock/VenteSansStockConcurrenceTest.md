# `tests/Feature/Stock/VenteSansStockConcurrenceTest.php`

- **Sort du fichier** : adapter
- **Module** : 5 (2)
- **Objet** : Achats, avoirs des fournisseurs et stock.
- **Tests** : 2 ; **assertions** (développées dans les aides) : 22 ; sorts : adapter 2

## `test_deux_ventes_simultanees_de_la_derniere_unite_sans_autorisation_n_en_laissent_passer_qu_une`

- **Ligne** : 37
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : aides : `ouvrirUneSociete()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `->set(Magasin::query()->findOrFail($magasinId))` ; `app(VerificateurIntegrite::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (11) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->fail("Au bout de {$limite} s, l'autre processus tourne sans attendre de verrou que tient le test : l'opération concurrente ne passerait pas après celle du test.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::concurrencerDesQueLeRegistreEstVerrouille() → TestCase::attendreQueLeProcessusAttendeUnVerrou()
3. $this->assertInstanceOf(InvokedProcess::class, $concurrente)
4. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::attendreLeProcessusConcurrent()
5. $this->assertFalse($resultat->successful())
6. $this->assertStringContainsString('Stock insuffisant : Câble USB, reste 0, demandé 1.', $resultat->errorOutput())
7. $this->assertSame([(int) $premier->id], Facture::query()->whereNotNull('numero')->pluck('cree_par')->map(fn (mixed $id): int => (int) $id)->all())
8. $this->assertSame([0, 1], [$produit->fresh()->stock_quantite, MouvementStock::query()->where('type', 'vente')->count()])
9. $this->assertSame([], app(VerificateurIntegrite::class)->verifier($magasin)->anomalies())
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_deux_ventes_simultanees_avec_autorisation_passent_toutes_deux_et_le_stock_reste_coherent`

- **Ligne** : 63
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : aides : `ouvrirUneSociete()`, `responsableDeTest()`, `responsable()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `->set(Magasin::query()->findOrFail($magasinId))` ; `app(VerificateurIntegrite::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (11) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->fail("Au bout de {$limite} s, l'autre processus tourne sans attendre de verrou que tient le test : l'opération concurrente ne passerait pas après celle du test.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::concurrencerDesQueLeRegistreEstVerrouille() → TestCase::attendreQueLeProcessusAttendeUnVerrou()
3. $this->assertInstanceOf(InvokedProcess::class, $concurrente)
4. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::attendreLeProcessusConcurrent()
5. $this->assertTrue($resultat->successful(), $resultat->errorOutput())
6. $this->assertSame(2, Facture::query()->whereNotNull('numero')->count())
7. $this->assertSame([-2, -2], [$produit->fresh()->stock_quantite, -MouvementStock::query()->where('produit_id', $produitId)->where('type', 'vente')->sum('quantite')])
8. $this->assertSame([[0], [-1]], array_map(fn ($entree): array => array_column($entree->nouvelles_valeurs['produits'], 'stock_avant'), $this->entreesDAudit($magasin->societe, ActionAuditee::VenteSansStock)))
9. $this->assertSame([], app(VerificateurIntegrite::class)->verifier($magasin)->anomalies())
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
