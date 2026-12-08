# `tests/Feature/Facturation/MarquerFacturesEnRetardConcurrenceTest.php`

- **Sort du fichier** : adapter
- **Module** : 7 (2)
- **Objet** : Devis, envois, relances, preuves d'opération et ventes hors de France.
- **Tests** : 2 ; **assertions** (développées dans les aides) : 26 ; sorts : adapter 2

## `test_une_facture_payee_pendant_le_passage_en_retard_n_est_annoncee_que_si_elle_est_passee_en_retard`

- **Ligne** : 78
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : préparation : DataProvider ; aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-10-01 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-06 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `->set($magasin)` ; `app(VerificateurIntegrite::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (11) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->fail("Au bout de {$limite} s, l'autre processus tourne sans attendre de verrou que tient le test : l'opération concurrente ne passerait pas après celle du test.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ MarquerFacturesEnRetardConcurrenceTest::concurrencerApresLaPremiereMiseEnRetard() → TestCase::attendreQueLeProcessusAttendeUnVerrou()
3. $this->fail("Au bout de {$limite} s, l'autre processus tourne sans attendre de verrou que tient le test : l'opération concurrente ne passerait pas après celle du test.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::concurrencerDesQueLaLigneEstVerrouillee() → TestCase::attendreQueLeProcessusAttendeUnVerrou()
4. $this->assertInstanceOf(InvokedProcess::class, $concurrente)
5. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::attendreLeProcessusConcurrent()
6. $this->assertTrue($resultat->successful(), $resultat->errorOutput())
7. $this->assertSame([StatutFacture::Payee, StatutFacture::EnRetard], [$payee->fresh()->statut, $autre->fresh()->statut])
8. $this->assertSame($leRetardDAbord ? ['Ma Boutique : 2 factures passées en retard', "Échéance dépassée sans règlement complet : {$payee->numero}, {$autre->numero}."] : ['Ma Boutique : 1 facture passée en retard', "Échéance dépassée sans règlement complet : {$autre->numero}."], [$notification->data['title'], $notification->data['body']])
9. $this->assertSame([], app(VerificateurIntegrite::class)->verifier($magasin)->anomalies())
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_passage_en_retard_et_un_autre_geste_simultanes_passent_l_un_apres_l_autre_sans_interblocage`

- **Ligne** : 149
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : préparation : DataProvider ; aides : `ouvrirUneSociete()`, `preparer()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-10-01 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-06 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `->set($magasin->fresh())` ; `$this->verifierLeGeste($geste, $parametres)` ; `app(VerificateurIntegrite::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (15) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->fail("Au bout de {$limite} s, l'autre processus tourne sans attendre de verrou que tient le test : l'opération concurrente ne passerait pas après celle du test.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ MarquerFacturesEnRetardConcurrenceTest::concurrencerApresLaPremiereMiseEnRetard() → TestCase::attendreQueLeProcessusAttendeUnVerrou()
3. $this->fail("Au bout de {$limite} s, l'autre processus tourne sans attendre de verrou que tient le test : l'opération concurrente ne passerait pas après celle du test.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::concurrencerDesQueLaLigneEstVerrouillee() → TestCase::attendreQueLeProcessusAttendeUnVerrou()
4. $this->assertInstanceOf(InvokedProcess::class, $concurrente)
5. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::attendreLeProcessusConcurrent()
6. $this->assertTrue($resultat->successful(), $resultat->errorOutput())
7. $this->assertSame(StatutMagasin::Ferme, $magasin->statut) ⟵ MarquerFacturesEnRetardConcurrenceTest::verifierLeGeste()
8. $this->assertSame(StatutMagasin::Actif, $magasin->statut) ⟵ MarquerFacturesEnRetardConcurrenceTest::verifierLeGeste()
9. $this->assertSame(StatutFacture::Emise, Facture::query()->findOrFail($parametres['id'])->statut) ⟵ MarquerFacturesEnRetardConcurrenceTest::verifierLeGeste()
10. $this->assertSame(StatutFactureAchat::Validee, FactureAchat::query()->findOrFail($parametres['id'])->statut) ⟵ MarquerFacturesEnRetardConcurrenceTest::verifierLeGeste()
11. $this->assertSame(StatutFacture::EnRetard, $echu->fresh()->statut)
12. $this->assertSame("Échéance dépassée sans règlement complet : {$echu->numero}.", $notification->data['body'])
13. $this->assertSame([], app(VerificateurIntegrite::class)->verifier($magasin)->anomalies())
14. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
15. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
