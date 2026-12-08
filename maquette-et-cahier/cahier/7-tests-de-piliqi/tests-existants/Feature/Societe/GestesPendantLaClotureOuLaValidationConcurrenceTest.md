# `tests/Feature/Societe/GestesPendantLaClotureOuLaValidationConcurrenceTest.php`

- **Sort du fichier** : adapter
- **Module** : 2 (3)
- **Objet** : Clôture d'une inscription par l'éditeur pendant un geste.
- **Tests** : 3 ; **assertions** (développées dans les aides) : 34 ; sorts : adapter 3

## `test_un_geste_simultane_au_refus_de_l_inscription_passe_avant_elle_ou_est_refuse_apres`

- **Ligne** : 119
- **Sort** : adapter
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : préparation : DataProvider ; aides : `inscrireUneSociete()`, `creerLeMagasinDuSiege()`, `preparer()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `INSCRIPTION_CLOSE`.
- **Geste** : `$this->creerLeMagasinDuSiege($societe)` ; `app(TenantContext::class)` ; `->set($magasin)` ; `app(CloreLInscriptionAction::class)` ; `->set($magasin->fresh())`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (15) :

~~~~~
1. $this->fail("Au bout de {$limite} s, l'autre processus tourne sans attendre de verrou que tient le test : l'opération concurrente ne passerait pas après celle du test.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::concurrencerDesQueLaLigneEstVerrouillee() → TestCase::attendreQueLeProcessusAttendeUnVerrou()
2. $this->assertInstanceOf(InvokedProcess::class, $concurrente)
3. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::attendreLeProcessusConcurrent()
4. $this->assertSame(! $leGesteDAbord, $resultat->failed(), $resultat->errorOutput())
5. $this->assertTrue(Societe::query()->findOrFail($societeId)->estClose())
6. $this->assertTrue($this->valide($geste, $documentId))
7. $this->assertCount(1, $cloture) ⟵ GestesPendantLaClotureOuLaValidationConcurrenceTest::assertGesteInscritAvantLaCloture()
8. $this->assertCount(1, $validation) ⟵ GestesPendantLaClotureOuLaValidationConcurrenceTest::assertGesteInscritAvantLaCloture()
9. $this->assertLessThan($cloture[0]->id, $validation[0]->id) ⟵ GestesPendantLaClotureOuLaValidationConcurrenceTest::assertGesteInscritAvantLaCloture()
10. $this->assertGesteInscritAvantLaCloture($geste, $societe)
11. $this->assertStringContainsString(self::INSCRIPTION_CLOSE, $resultat->errorOutput())
12. $this->assertFalse($this->valide($geste, $documentId))
13. $this->assertSame(0, Produit::query()->where('reference', 'CARNET-A5')->count())
14. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
15. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_facture_d_achat_validee_pendant_la_saisie_du_code_passe_avant_ou_apres_elle_sans_interblocage`

- **Ligne** : 167
- **Sort** : adapter
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : préparation : DataProvider ; aides : `inscrireUneSociete()`, `creerLeMagasinDuSiege()`, `preparer()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->creerLeMagasinDuSiege($societe)` ; `app(TenantContext::class)` ; `->set($magasin)` ; `app(SaisirCodeDeConfirmationAction::class)` ; `->handle($siren, $code, $email, self::MOT_DE_PASSE_CHOISI, '', '127.0.0.1')` ; `->set($magasin->fresh())`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (10) :

~~~~~
1. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::codeDuCourrier()
2. $this->fail("Au bout de {$limite} s, l'autre processus tourne sans attendre de verrou que tient le test : l'opération concurrente ne passerait pas après celle du test.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::concurrencerDesQueLaLigneEstVerrouillee() → TestCase::attendreQueLeProcessusAttendeUnVerrou()
3. $this->assertInstanceOf(InvokedProcess::class, $concurrente)
4. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::attendreLeProcessusConcurrent()
5. $this->assertTrue($resultat->successful(), $resultat->errorOutput())
6. $this->assertTrue(Societe::query()->findOrFail($societe->id)->estValidee())
7. $this->assertTrue($this->valide('validerUneFactureDAchat', $factureAchatId))
8. $this->assertSame(10, Produit::query()->where('reference', 'CARNET-A5')->sole()->stock_quantite)
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_geste_du_proprietaire_pendant_la_saisie_du_code_passe_avant_ou_apres_elle_sans_interblocage`

- **Ligne** : 238
- **Sort** : adapter
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : préparation : DataProvider ; aides : `inscrireUneSociete()`, `creerLeMagasinDuSiege()`, `preparer()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->creerLeMagasinDuSiege($societe)` ; `app(TenantContext::class)` ; `->set($magasin)` ; `app(SaisirCodeDeConfirmationAction::class)` ; `->handle($siren, $code, $email, self::MOT_DE_PASSE_CHOISI, '', '127.0.0.1')` ; `->set($magasin->fresh())`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (9) :

~~~~~
1. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::codeDuCourrier()
2. $this->fail("Au bout de {$limite} s, l'autre processus tourne sans attendre de verrou que tient le test : l'opération concurrente ne passerait pas après celle du test.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::concurrencerDesQueLaLigneEstVerrouillee() → TestCase::attendreQueLeProcessusAttendeUnVerrou()
3. $this->assertInstanceOf(InvokedProcess::class, $concurrente)
4. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::attendreLeProcessusConcurrent()
5. $this->assertTrue($resultat->successful(), $resultat->errorOutput())
6. $this->assertTrue(Societe::query()->findOrFail($societe->id)->estValidee())
7. $this->assertTrue($this->valide($geste, $documentId))
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
