# `tests/Feature/Stock/RetoursConcurrenceTest.php`

- **Sort du fichier** : adapter
- **Module** : 5 (2)
- **Objet** : Achats, avoirs des fournisseurs et stock.
- **Tests** : 2 ; **assertions** (développées dans les aides) : 20 ; sorts : adapter 2

## `test_deux_avoirs_fournisseur_simultanes_ne_retournent_jamais_plus_que_la_ligne_d_achat`

- **Ligne** : 56
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `Fournisseur` ; aides : `magasinAvecUnCarnet()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ValiderFactureAchatAction::class)` ; `->handle($responsable, app(CreerFactureAchatAction::class)->handle($responsable, Fournisseur::factory()->create(), [ ['produit_id' => $carnet->id, 'q…` ; `app(CreerFactureAchatAction::class)` ; `->handle($responsable, Fournisseur::factory()->create(), [ ['produit_id' => $carnet->id, 'quantite' => 5, 'prix_unitaire_ht' => '2'], ], ['date_factu…` ; `app(CreerAvoirFournisseurAction::class)` ; `->handle($responsable, $achat, [['ligne_achat_id' => $ligne->id, 'quantite' => 3]], 'Abîmés', 'AVF-1')` ; `->handle($responsable, $achat->fresh() ?? $achat, [['ligne_achat_id' => $ligne->id, 'quantite' => 3]], 'Abîmés', 'AVF-2')` ; `app(TenantContext::class)` ….
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ RetoursConcurrenceTest::magasinAvecUnCarnet() → TestCase::ouvrirUneSociete()
2. $this->fail("Au bout de {$limite} s, l'autre processus tourne sans attendre de verrou que tient le test : l'opération concurrente ne passerait pas après celle du test.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::concurrencerDesQueLaLigneEstVerrouillee() → TestCase::attendreQueLeProcessusAttendeUnVerrou()
3. $this->assertInstanceOf(InvokedProcess::class, $concurrente)
4. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::attendreLeProcessusConcurrent()
5. $this->assertFalse($resultat->successful())
6. $this->assertStringContainsString('il ne reste que 2 article(s) à retourner.', $resultat->errorOutput())
7. $this->assertSame([[3], 2], [MouvementStock::query()->where('type', TypeMouvementStock::RetourFournisseur->value)->pluck('quantite')->all(), $carnet->fresh()?->stock_quantite])
8. $this->assertNull($second->fresh()?->numero)
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_deux_avoirs_simultanes_sur_la_ligne_d_un_ticket_ne_rendent_jamais_plus_que_la_ligne`

- **Ligne** : 84
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `Fournisseur`, `Client` ; aides : `magasinAvecUnCarnet()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ValiderFactureAchatAction::class)` ; `->handle($responsable, app(CreerFactureAchatAction::class)->handle($responsable, Fournisseur::factory()->create(), [ ['produit_id' => $carnet->id, 'q…` ; `app(CreerFactureAchatAction::class)` ; `->handle($responsable, Fournisseur::factory()->create(), [ ['produit_id' => $carnet->id, 'quantite' => 10, 'prix_unitaire_ht' => '2'], ], ['date_fact…` ; `app(CreerAvoirAction::class)` ; `->handle($responsable, $client, [['ligne_facture_id' => $ligne->id, 'quantite' => 3]])` ; `app(TenantContext::class)` ; `->set(Magasin::query()->findOrFail($magasinId))` ….
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ RetoursConcurrenceTest::magasinAvecUnCarnet() → TestCase::ouvrirUneSociete()
2. $this->fail("Au bout de {$limite} s, l'autre processus tourne sans attendre de verrou que tient le test : l'opération concurrente ne passerait pas après celle du test.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::concurrencerDesQueLeRegistreEstVerrouille() → TestCase::attendreQueLeProcessusAttendeUnVerrou()
3. $this->assertInstanceOf(InvokedProcess::class, $concurrente)
4. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::attendreLeProcessusConcurrent()
5. $this->assertFalse($resultat->successful())
6. $this->assertStringContainsString('il ne reste que 2 article(s) à créditer.', $resultat->errorOutput())
7. $this->assertSame([[3], 8], [MouvementStock::query()->where('type', TypeMouvementStock::RetourClient->value)->pluck('quantite')->all(), $carnet->fresh()?->stock_quantite])
8. $this->assertNull($second->fresh()?->numero)
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
