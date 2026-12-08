# `tests/Feature/Stock/InventaireOuvertureConcurrenceTest.php`

- **Sort du fichier** : adapter
- **Module** : 5 (3)
- **Objet** : Achats, avoirs des fournisseurs et stock.
- **Tests** : 3 ; **assertions** (développées dans les aides) : 37 ; sorts : adapter 3

## `test_une_premiere_vente_simultanee_passe_avant_ou_apres_la_validation_d_un_inventaire`

- **Ligne** : 70
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : DataProvider ; fabriques : `Produit` ; aides : `ouvrirUneSociete()`, `valider()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerInventaireOuvertureAction::class)` ; `->handle(self::auteur(), [ ['produit' => ['nom' => 'Carnet A5', 'reference' => 'CARNET-A5', 'prix_vente_ttc' => '4.90', 'taux_tva' => '20'], 'quantit…` ; `app(TenantContext::class)` ; `->set($magasin)` ; `app(VerificateurIntegrite::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (14) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->fail("Au bout de {$limite} s, l'autre processus tourne sans attendre de verrou que tient le test : l'opération concurrente ne passerait pas après celle du test.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::concurrencerDesQueLeRegistreEstVerrouille() → TestCase::attendreQueLeProcessusAttendeUnVerrou()
3. $this->assertInstanceOf(InvokedProcess::class, $concurrente)
4. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::attendreLeProcessusConcurrent()
5. $this->assertSame(! $laValidationDAbord, $resultat->failed(), $resultat->errorOutput())
6. $this->assertSame(1, Facture::query()->count())
7. $this->assertSame(StatutInventaireOuverture::Valide, $inventaire->fresh()->statut)
8. $this->assertSame(10, Produit::query()->where('reference', 'CARNET-A5')->sole()->stock_quantite)
9. $this->assertStringContainsString('Ce magasin a déjà vendu : un inventaire d\'ouverture ne se saisit que jusqu\'à sa première vente.', $resultat->errorOutput())
10. $this->assertSame(StatutInventaireOuverture::Brouillon, $inventaire->fresh()->statut)
11. $this->assertSame(0, Produit::query()->where('reference', 'CARNET-A5')->count())
12. $this->assertSame([], app(VerificateurIntegrite::class)->verifier($magasin)->anomalies())
13. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
14. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_suppression_simultanee_passe_avant_ou_apres_la_validation_d_un_inventaire`

- **Ligne** : 122
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : DataProvider ; aides : `ouvrirUneSociete()`, `valider()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerInventaireOuvertureAction::class)` ; `->handle(self::auteur(), [ ['produit' => ['nom' => 'Carnet A5', 'reference' => 'CARNET-A5', 'prix_vente_ttc' => '4.90', 'taux_tva' => '20'], 'quantit…` ; `app(TenantContext::class)` ; `->set($magasin)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (12) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->fail("Au bout de {$limite} s, l'autre processus tourne sans attendre de verrou que tient le test : l'opération concurrente ne passerait pas après celle du test.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::concurrencerDesQueLaLigneEstVerrouillee() → TestCase::attendreQueLeProcessusAttendeUnVerrou()
3. $this->assertInstanceOf(InvokedProcess::class, $concurrente)
4. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::attendreLeProcessusConcurrent()
5. $this->assertTrue($resultat->failed(), $resultat->output())
6. $this->assertStringContainsString(InventaireOuverture::REFUS_VALIDE, $resultat->errorOutput())
7. $this->assertSame([StatutInventaireOuverture::Valide, 1], [$inventaire->fresh()->statut, $inventaire->lignes()->count()])
8. $this->assertSame([10, 1], [Produit::query()->where('reference', 'CARNET-A5')->sole()->stock_quantite, MouvementStock::query()->count()])
9. $this->assertStringContainsString(InventaireOuverture::REFUS_INTROUVABLE, $resultat->errorOutput())
10. $this->assertSame([0, 0, 0, 0], [InventaireOuverture::query()->count(), LigneInventaireOuverture::query()->count(), Produit::query()->count(), MouvementStock::query()->count()],)
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_brouillon_saisi_pendant_la_premiere_vente_passe_avant_elle_ou_est_refuse_apres`

- **Ligne** : 176
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : DataProvider ; fabriques : `Produit` ; aides : `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerInventaireOuvertureAction::class)` ; `->handle(self::auteur(), [self::carnets(10)])` ; `app(TenantContext::class)` ; `->set($magasin)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (11) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->fail("Au bout de {$limite} s, l'autre processus tourne sans attendre de verrou que tient le test : l'opération concurrente ne passerait pas après celle du test.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::concurrencerDesQueLeRegistreEstVerrouille() → TestCase::attendreQueLeProcessusAttendeUnVerrou()
3. $this->assertInstanceOf(InvokedProcess::class, $concurrente)
4. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::attendreLeProcessusConcurrent()
5. $this->assertSame(! $laSaisieDAbord, $resultat->failed(), $resultat->errorOutput())
6. $this->assertSame(1, Facture::query()->count())
7. $this->assertSame([12], $quantites)
8. $this->assertStringContainsString(InventaireOuverture::REFUS_APRES_LA_PREMIERE_VENTE, $resultat->errorOutput())
9. $this->assertSame($geste === 'modifier' ? [10] : [], $quantites)
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
