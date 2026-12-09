# `tests/Feature/Facturation/RegularisationDUneFactureConcurrenceTest.php`

- **Sort du fichier** : adapter
- **Module** : 25 (5)
- **Objet** : Régularisation après la correction du SIREN par l'éditeur.
- **Tests** : 5 ; **assertions** (développées dans les aides) : 58 ; sorts : adapter 5

## `test_deux_avoirs_de_regularisation_simultanes_de_la_meme_facture_n_en_emettent_qu_un`

- **Ligne** : 61
- **Sort** : adapter
- **Module** : 25
- **Clé** : à reprendre par le module 25
- **Données de départ** : préparation : setUp ; aides : `factureDUneSocieteCorrigee()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-11-02 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `->set(Magasin::query()->findOrFail($magasinId))` ; `app(FaireLAvoirDeRegularisationAction::class)` ; `->handle(User::query()->findOrFail($proprietaireId), Facture::query()->findOrFail($factureId))` ; `->handle($proprietaire, $facture)` ; `app(VerificateurIntegrite::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (12) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ RegularisationDUneFactureConcurrenceTest::factureDUneSocieteCorrigee() → TestCase::ouvrirUneSociete()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ RegularisationDUneFactureConcurrenceTest::factureDUneSocieteCorrigee() → TestCase::corrigerLeSirenParLEditeur() → TestCase::codeDuCourrier()
3. $this->fail("Au bout de {$limite} s, l'autre processus tourne sans attendre de verrou que tient le test : l'opération concurrente ne passerait pas après celle du test.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::concurrencerDesQueLeRegistreEstVerrouille() → TestCase::attendreQueLeProcessusAttendeUnVerrou()
4. $this->assertInstanceOf(InvokedProcess::class, $concurrente)
5. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::attendreLeProcessusConcurrent()
6. $this->assertTrue($resultat->failed())
7. $this->assertStringContainsString(RegularisationDUneFacture::REFUS_AVOIR_DEJA_EMIS, $resultat->errorOutput())
8. $this->assertSame([$avoir->id], Avoir::query()->pluck('id')->all())
9. $this->assertSame([[$facture->id, '240.00']], AvoirAllocation::query()->get()->map(fn (AvoirAllocation $allocation): array => [(int) $allocation->facture_id, $allocation->montant_alloue])->all())
10. $this->assertSame([], app(VerificateurIntegrite::class)->verifier($magasin->fresh())->anomalies())
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_deux_factures_rectificatives_simultanees_de_la_meme_facture_n_en_emettent_qu_une`

- **Ligne** : 86
- **Sort** : adapter
- **Module** : 25
- **Clé** : à reprendre par le module 25
- **Données de départ** : préparation : setUp ; aides : `factureDUneSocieteCorrigee()`, `responsableDeTest()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-11-02 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(FaireLAvoirDeRegularisationAction::class)` ; `->handle($this->proprietaireDe($magasin), $facture)` ; `app(TenantContext::class)` ; `->set($magasin)` ; `app(EmettreLaFactureRectificativeAction::class)` ; `->handle(self::responsableDeTest($magasin), Facture::query()->findOrFail($factureId))` ; `->handle($responsable, $facture->fresh())` ; `app(VerificateurIntegrite::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (11) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ RegularisationDUneFactureConcurrenceTest::factureDUneSocieteCorrigee() → TestCase::ouvrirUneSociete()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ RegularisationDUneFactureConcurrenceTest::factureDUneSocieteCorrigee() → TestCase::corrigerLeSirenParLEditeur() → TestCase::codeDuCourrier()
3. $this->fail("Au bout de {$limite} s, l'autre processus tourne sans attendre de verrou que tient le test : l'opération concurrente ne passerait pas après celle du test.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::concurrencerDesQueLeRegistreEstVerrouille() → TestCase::attendreQueLeProcessusAttendeUnVerrou()
4. $this->assertInstanceOf(InvokedProcess::class, $concurrente)
5. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::attendreLeProcessusConcurrent()
6. $this->assertTrue($resultat->failed())
7. $this->assertStringContainsString(RegularisationDUneFacture::REFUS_RECTIFICATIVE_DEJA_EMISE, $resultat->errorOutput())
8. $this->assertSame([$rectificative->id], Facture::query()->whereNotNull('facture_rectifiee_id')->pluck('id')->all())
9. $this->assertSame([], app(VerificateurIntegrite::class)->verifier($magasin->fresh())->anomalies())
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_avoir_et_la_rectificative_simultanes_reglent_une_seule_fois_la_rectificative`

- **Ligne** : 117
- **Sort** : adapter
- **Module** : 25
- **Clé** : à reprendre par le module 25
- **Données de départ** : préparation : setUp ; aides : `factureDUneSocieteCorrigee()`, `responsableDeTest()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-11-02 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(EnregistrerPaiementAction::class)` ; `->handle(self::responsableDeTest($magasin), $facture->client, [ 'mode_paiement' => ModePaiement::Virement->value, 'montant' => '240.00', 'recu_le' =>…` ; `app(TenantContext::class)` ; `->set($magasin)` ; `app(EmettreLaFactureRectificativeAction::class)` ; `->handle(self::responsableDeTest($magasin), Facture::query()->findOrFail($factureId))` ; `app(FaireLAvoirDeRegularisationAction::class)` ; `->handle($this->proprietaireDe($magasin), $facture->fresh())` ….
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (11) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ RegularisationDUneFactureConcurrenceTest::factureDUneSocieteCorrigee() → TestCase::ouvrirUneSociete()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ RegularisationDUneFactureConcurrenceTest::factureDUneSocieteCorrigee() → TestCase::corrigerLeSirenParLEditeur() → TestCase::codeDuCourrier()
3. $this->fail("Au bout de {$limite} s, l'autre processus tourne sans attendre de verrou que tient le test : l'opération concurrente ne passerait pas après celle du test.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::concurrencerDesQueLeRegistreEstVerrouille() → TestCase::attendreQueLeProcessusAttendeUnVerrou()
4. $this->assertInstanceOf(InvokedProcess::class, $concurrente)
5. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::attendreLeProcessusConcurrent()
6. $this->assertTrue($resultat->successful(), $resultat->errorOutput())
7. $this->assertSame([[$rectificative->id, '240.00']], AvoirAllocation::query()->where('avoir_id', $avoir->id)->get()->map(fn (AvoirAllocation $allocation): array => [(int) $allocation->facture_id, $allocation->montant_alloue])->all())
8. $this->assertSame([StatutFacture::Payee, 0], [$rectificative->statut, $avoir->fresh()->creditEnCentimes()])
9. $this->assertSame([], app(VerificateurIntegrite::class)->verifier($magasin->fresh())->anomalies())
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_rectificative_demandee_avant_l_avoir_au_meme_instant_est_refusee`

- **Ligne** : 153
- **Sort** : adapter
- **Module** : 25
- **Clé** : à reprendre par le module 25
- **Données de départ** : préparation : setUp ; aides : `factureDUneSocieteCorrigee()`, `proprietaireDe()`, `responsableDeTest()` ; horloge : `$this->travelTo(self::aParis('2026-11-02 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `->set(Magasin::query()->findOrFail($magasinId))` ; `app(FaireLAvoirDeRegularisationAction::class)` ; `->handle(User::query()->findOrFail($proprietaireId), Facture::query()->findOrFail($factureId))` ; `app(EmettreLaFactureRectificativeAction::class)` ; `->handle(self::responsableDeTest($magasin), $facture->fresh())` ; `app(VerificateurIntegrite::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (13) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ RegularisationDUneFactureConcurrenceTest::factureDUneSocieteCorrigee() → TestCase::ouvrirUneSociete()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ RegularisationDUneFactureConcurrenceTest::factureDUneSocieteCorrigee() → TestCase::corrigerLeSirenParLEditeur() → TestCase::codeDuCourrier()
3. $this->fail("Au bout de {$limite} s, l'autre processus tourne sans attendre de verrou que tient le test : l'opération concurrente ne passerait pas après celle du test.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::concurrencerDesQueLeRegistreEstVerrouille() → TestCase::attendreQueLeProcessusAttendeUnVerrou()
4. $this->assertThrows(fn () => app(EmettreLaFactureRectificativeAction::class)->handle(self::responsableDeTest($magasin), $facture->fresh()), LogicException::class, sprintf(RegularisationDUneFacture::REFUS_RECTIFICATIVE_AVANT_L_AVOIR, $facture->numero))
5. $this->assertInstanceOf(InvokedProcess::class, $concurrente)
6. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::attendreLeProcessusConcurrent()
7. $this->assertTrue($resultat->successful(), $resultat->errorOutput())
8. $this->assertSame(0, Facture::query()->whereNotNull('facture_rectifiee_id')->count())
9. $this->assertSame([[$rectificative->id, '240.00']], $this->imputationsDe($avoir))
10. $this->assertSame([StatutFacture::Payee, 0], [$rectificative->fresh()->statut, $avoir->fresh()->creditEnCentimes()])
11. $this->assertSame([], app(VerificateurIntegrite::class)->verifier($magasin->fresh())->anomalies())
12. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
13. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_deux_contre_passations_simultanees_reportent_le_credit_une_seule_fois`

- **Ligne** : 189
- **Sort** : adapter
- **Module** : 25
- **Clé** : à reprendre par le module 25
- **Données de départ** : préparation : setUp ; aides : `factureDUneSocieteCorrigee()`, `proprietaireDe()`, `responsableDeTest()` ; horloge : `$this->travelTo(self::aParis('2026-11-02 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(FaireLAvoirDeRegularisationAction::class)` ; `->handle($proprietaire, $facture->fresh())` ; `app(EmettreLaFactureRectificativeAction::class)` ; `->handle(self::responsableDeTest($magasin), $facture->fresh())` ; `app(TenantContext::class)` ; `->set(Magasin::query()->findOrFail($magasinId))` ; `app(ContrePasserPaiementAction::class)` ; `->handle(User::query()->findOrFail($proprietaireId), Paiement::query()->findOrFail($centId), 'Chèque impayé')` ….
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (11) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ RegularisationDUneFactureConcurrenceTest::factureDUneSocieteCorrigee() → TestCase::ouvrirUneSociete()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ RegularisationDUneFactureConcurrenceTest::factureDUneSocieteCorrigee() → TestCase::corrigerLeSirenParLEditeur() → TestCase::codeDuCourrier()
3. $this->fail("Au bout de {$limite} s, l'autre processus tourne sans attendre de verrou que tient le test : l'opération concurrente ne passerait pas après celle du test.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::concurrencerDesQueLeRegistreEstVerrouille() → TestCase::attendreQueLeProcessusAttendeUnVerrou()
4. $this->assertInstanceOf(InvokedProcess::class, $concurrente)
5. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::attendreLeProcessusConcurrent()
6. $this->assertTrue($resultat->successful(), $resultat->errorOutput())
7. $this->assertSame([60000, 0], [$netSur($facture->id), $netSur($rectificative->id)])
8. $this->assertSame([StatutFacture::Payee, 0, 60000, 0], [$facture->fresh()->statut, $facture->fresh()->resteDuEnCentimes(), $rectificative->fresh()->resteDuEnCentimes(), $avoir->fresh()->creditEnCentimes()])
9. $this->assertSame([], app(VerificateurIntegrite::class)->verifier($magasin->fresh())->anomalies())
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
