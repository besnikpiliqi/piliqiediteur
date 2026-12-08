# `tests/Feature/Facturation/ImputerAvoirSurSesFacturesActionConcurrenceTest.php`

- **Sort du fichier** : adapter
- **Module** : 6 (1)
- **Objet** : Ventes, factures, avoirs, paiements, caisse et clôtures.
- **Tests** : 1 ; **assertions** (développées dans les aides) : 10 ; sorts : adapter 1

## `test_deux_avoirs_simultanes_ne_reglent_jamais_deux_fois_le_meme_reste_du`

- **Ligne** : 71
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Magasin`, `Client (professionnel)` ; aides : `facture()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `->set($magasin)` ; `->set(Magasin::query()->findOrFail($magasinId))` ; `app(VerificateurIntegrite::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (10) :

~~~~~
1. $this->fail("Au bout de {$limite} s, l'autre processus tourne sans attendre de verrou que tient le test : l'opération concurrente ne passerait pas après celle du test.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::concurrencerDesQueLeRegistreEstVerrouille() → TestCase::attendreQueLeProcessusAttendeUnVerrou()
2. $this->assertInstanceOf(InvokedProcess::class, $concurrente)
3. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::attendreLeProcessusConcurrent()
4. $this->assertTrue($resultat->successful(), $resultat->errorOutput())
5. $this->assertSame([[$premier->id, '100.00'], [$second->id, '20.00']], AvoirAllocation::query()->where('facture_id', $impayee->id)->orderBy('id')->get()->map(fn (AvoirAllocation $allocation): array => [$allocation->avoir_id, $allocation->montant_alloue])->all(),)
6. $this->assertSame([StatutFacture::Payee, 12000, 0], [$impayee->statut, $impayee->montantCrediteParAvoirEnCentimes(), $impayee->montantRestantEnCentimes()])
7. $this->assertSame([0, 8000, 8000], [$premier->fresh()->creditEnCentimes(), $second->creditEnCentimes(), $dupont->soldeCrediteurEnCentimes()])
8. $this->assertSame([], app(VerificateurIntegrite::class)->verifier($magasin)->anomalies())
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
