# `tests/Feature/Facturation/TransmissionPdpTest.php`

- **Sort du fichier** : adapter
- **Module** : 9 (15)
- **Objet** : Facture électronique et e-reporting.
- **Tests** : 15 ; **assertions** (développées dans les aides) : 114 ; sorts : adapter 15

## `test_une_facture_a_un_client_professionnel_avec_mandat_actif_declenche_la_transmission`

- **Ligne** : 66
- **Sort** : adapter
- **Module** : 9
- **Clé** : à reprendre par le module 9
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `MandatPdp`, `Client (professionnel)` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFacturePour($client)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. Queue::assertPushed(SubmitFactureToPdpJob::class, fn ($job) => $job->factureId === $facture->id)
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_facture_a_un_client_particulier_ne_declenche_jamais_la_transmission`

- **Ligne** : 77
- **Sort** : adapter
- **Module** : 9
- **Clé** : à reprendre par le module 9
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `MandatPdp`, `Client` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFacturePour($client)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. Queue::assertNotPushed(SubmitFactureToPdpJob::class)
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_sans_mandat_actif_rien_nest_transmis_meme_pour_un_client_professionnel`

- **Ligne** : 88
- **Sort** : adapter
- **Module** : 9
- **Clé** : à reprendre par le module 9
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client (professionnel)` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFacturePour($client)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. Queue::assertNotPushed(SubmitFactureToPdpJob::class)
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_mandat_revoque_bloque_aussi_la_transmission`

- **Ligne** : 99
- **Sort** : adapter
- **Module** : 9
- **Clé** : à reprendre par le module 9
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `MandatPdp (revoque)`, `Client (professionnel)` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFacturePour($client)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. Queue::assertNotPushed(SubmitFactureToPdpJob::class)
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_job_execute_reellement_cree_une_transmission_acceptee_via_la_fake_gateway`

- **Ligne** : 110
- **Sort** : adapter
- **Module** : 9
- **Clé** : à reprendre par le module 9
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `MandatPdp`, `Client (professionnel)` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFacturePour($client)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertNotNull($transmission)
2. $this->assertSame(StatutTransmissionPdp::Acceptee, $transmission->statut)
3. $this->assertNotNull($transmission->transmission_externe_id)
4. $this->assertSame(1, $transmission->evenements()->count())
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_job_est_idempotent_si_rejoue_sur_une_facture_deja_transmise`

- **Ligne** : 127
- **Sort** : adapter
- **Module** : 9
- **Clé** : à reprendre par le module 9
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `MandatPdp`, `Client (professionnel)` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFacturePour($client)` ; `(new SubmitFactureToPdpJob($this->magasin->id, $facture->id))` ; `->handle(app(PdpGatewayInterface::class))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertSame(1, $facture->transmissionsPdp()->count())
2. $this->assertSame(1, $facture->transmissionsPdp()->count())
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_panne_reseau_au_premier_essai_est_reprise_au_suivant_avec_la_meme_reference`

- **Ligne** : 233
- **Sort** : adapter
- **Module** : 9
- **Clé** : à reprendre par le module 9
- **Données de départ** : préparation : setUp ; fabriques : `Magasin` ; aides : `factureATransmettre()`, `poserLaPasserelle()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `->handle($passerelle)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (14) :

~~~~~
1. Queue::assertPushed(SubmitFactureToPdpJob::class, fn ($job) => $job->factureId === $facture->id) ⟵ TransmissionPdpTest::factureATransmettre()
2. $this->assertThrows(fn () => $job->handle($passerelle), ConnectionException::class, 'cURL error 7')
3. $this->assertSame(1, $facture->transmissionsPdp()->count()) ⟵ TransmissionPdpTest::transmissionDe()
4. $this->assertSame(StatutTransmissionPdp::Soumise, $transmission->statut)
5. $this->assertNull($transmission->message_erreur)
6. $this->assertNull($transmission->code_erreur)
7. $this->assertStringNotContainsString('cURL', (string) json_encode($transmission->evenements()->pluck('charge_utile')))
8. $this->assertSame(1, $facture->transmissionsPdp()->count()) ⟵ TransmissionPdpTest::transmissionDe()
9. $this->assertSame(StatutTransmissionPdp::Acceptee, $transmission->statut)
10. $this->assertSame("EXT-{$transmission->reference_depot}", $transmission->transmission_externe_id)
11. $this->assertSame([$transmission->reference_depot, $transmission->reference_depot], $passerelle->referencesDeposees)
12. $this->assertSame(1, $passerelle->recherches)
13. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
14. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_depot_recu_avant_la_panne_n_est_jamais_redepose`

- **Ligne** : 261
- **Sort** : adapter
- **Module** : 9
- **Clé** : à reprendre par le module 9
- **Données de départ** : préparation : setUp ; fabriques : `Magasin` ; aides : `factureATransmettre()`, `poserLaPasserelle()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `->handle($passerelle)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. Queue::assertPushed(SubmitFactureToPdpJob::class, fn ($job) => $job->factureId === $facture->id) ⟵ TransmissionPdpTest::factureATransmettre()
2. $this->assertThrows(fn () => $job->handle($passerelle), ConnectionException::class)
3. $this->assertSame(1, $facture->transmissionsPdp()->count()) ⟵ TransmissionPdpTest::transmissionDe()
4. $this->assertSame(StatutTransmissionPdp::Acceptee, $transmission->statut)
5. $this->assertSame("EXT-{$transmission->reference_depot}", $transmission->transmission_externe_id)
6. $this->assertCount(1, $passerelle->referencesDeposees)
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_echec_de_toutes_les_tentatives_passe_en_echec_technique`

- **Ligne** : 287
- **Sort** : adapter
- **Module** : 9
- **Clé** : à reprendre par le module 9
- **Données de départ** : préparation : setUp ; fabriques : `Magasin` ; aides : `factureATransmettre()`, `poserLaPasserelle()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `->handle($passerelle)` ; `(new ConnectionException('cURL error 28: Operation timed out after 30001 milliseconds'))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (9) :

~~~~~
1. Queue::assertPushed(SubmitFactureToPdpJob::class, fn ($job) => $job->factureId === $facture->id) ⟵ TransmissionPdpTest::factureATransmettre()
2. $this->assertThrows(fn () => $job->handle($passerelle), ConnectionException::class)
3. $this->assertSame(1, $facture->transmissionsPdp()->count()) ⟵ TransmissionPdpTest::transmissionDe()
4. $this->assertSame(StatutTransmissionPdp::EchecTechnique, $transmission->statut)
5. $this->assertSame('Non transmise : incident technique', $transmission->statut->getLabel())
6. $this->assertSame("La plateforme agréée n'a pas pu être jointe après plusieurs tentatives : c'est un incident technique, pas un refus de la facture. PILIQI la relance chaque heure, sous la même référence, sans jamais la déposer deux fois.", $transmission->message_erreur)
7. $this->assertStringNotContainsString('cURL', (string) json_encode($transmission->evenements()->get()->toArray()))
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_rejet_de_la_plateforme_reste_final`

- **Ligne** : 308
- **Sort** : adapter
- **Module** : 9
- **Clé** : à reprendre par le module 9
- **Données de départ** : préparation : setUp ; fabriques : `Magasin` ; aides : `factureATransmettre()`, `poserLaPasserelle()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `->handle($passerelle)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (10) :

~~~~~
1. Queue::assertPushed(SubmitFactureToPdpJob::class, fn ($job) => $job->factureId === $facture->id) ⟵ TransmissionPdpTest::factureATransmettre()
2. $this->assertSame(1, $facture->transmissionsPdp()->count()) ⟵ TransmissionPdpTest::transmissionDe()
3. $this->assertSame(StatutTransmissionPdp::Rejetee, $transmission->statut)
4. $this->assertSame('Rejetée par la plateforme', $transmission->statut->getLabel())
5. $this->assertSame('BR-FR-12', $transmission->code_erreur)
6. $this->assertSame('Le SIREN de l\'acheteur est absent.', $transmission->message_erreur)
7. $this->assertCount(1, $passerelle->referencesDeposees)
8. $this->assertSame(0, $passerelle->recherches)
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_echec_technique_previent_le_proprietaire_et_les_administrateurs_qui_suivent_la_plateforme_une_seule_fois`

- **Ligne** : 350
- **Sort** : adapter
- **Module** : 9
- **Clé** : à reprendre par le module 9
- **Données de départ** : préparation : setUp ; fabriques : `Magasin` ; aides : `proprietaireDe()`, `administrateur()`, `membre()`, `factureEnEchecTechnique()`, `poserLaPasserelle()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `->handle($this->poserLaPasserelle([self::panne()]))` ; `(new ConnectionException('cURL error 7: Failed to connect'))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (10) :

~~~~~
1. Queue::assertPushed(SubmitFactureToPdpJob::class, fn ($job) => $job->factureId === $facture->id) ⟵ TransmissionPdpTest::factureEnEchecTechnique() → TransmissionPdpTest::factureATransmettre()
2. $this->assertThrows(fn () => $job->handle($this->poserLaPasserelle([self::panne()])), ConnectionException::class) ⟵ TransmissionPdpTest::factureEnEchecTechnique()
3. $this->assertSame(StatutTransmissionPdp::EchecTechnique, $this->transmissionDe($facture)->statut) ⟵ TransmissionPdpTest::factureEnEchecTechnique()
4. $this->assertSame(1, $facture->transmissionsPdp()->count()) ⟵ TransmissionPdpTest::factureEnEchecTechnique() → TransmissionPdpTest::transmissionDe()
5. $this->assertThrows(fn () => $job->handle($this->poserLaPasserelle([self::panne()])), ConnectionException::class)
6. Notification::assertSentToTimes($prevenu, TransmissionNonAboutie::class, 1)
7. Notification::assertNotSentTo($tenuALEcart, TransmissionNonAboutie::class)
8. Notification::assertSentTo($proprietaire, TransmissionNonAboutie::class, fn (TransmissionNonAboutie $avis): bool => $avis->facture->is($facture) && $avis->toDatabase($proprietaire)['title'] === "{$this->magasin->nom} : Facture {$facture->numero} non transmise à la plateforme agréée")
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_relance_a_la_main_est_permise_au_proprietaire_et_aux_administrateurs_qui_suivent_la_plateforme`

- **Ligne** : 378
- **Sort** : adapter
- **Module** : 9
- **Clé** : à reprendre par le module 9
- **Données de départ** : préparation : setUp ; fabriques : `Magasin` ; aides : `proprietaireDe()`, `administrateur()`, `membre()`, `factureEnEchecTechnique()`, `poserLaPasserelle()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `->handle($refuse, $facture)` ; `->handle($permis, $facture)` ; `(new SubmitFactureToPdpJob($this->magasin->id, $facture->id))` ; `->handle(app(PdpGatewayInterface::class))` ; `->handle($proprietaire, $facture)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (14) :

~~~~~
1. Queue::assertPushed(SubmitFactureToPdpJob::class, fn ($job) => $job->factureId === $facture->id) ⟵ TransmissionPdpTest::factureEnEchecTechnique() → TransmissionPdpTest::factureATransmettre()
2. $this->assertThrows(fn () => $job->handle($this->poserLaPasserelle([self::panne()])), ConnectionException::class) ⟵ TransmissionPdpTest::factureEnEchecTechnique()
3. $this->assertSame(StatutTransmissionPdp::EchecTechnique, $this->transmissionDe($facture)->statut) ⟵ TransmissionPdpTest::factureEnEchecTechnique()
4. $this->assertSame(1, $facture->transmissionsPdp()->count()) ⟵ TransmissionPdpTest::factureEnEchecTechnique() → TransmissionPdpTest::transmissionDe()
5. $this->assertFalse(RelancerLaTransmissionAction::permiseA($refuse, $facture))
6. $this->assertThrows(fn () => $relancer->handle($refuse, $facture), AuthorizationException::class)
7. Queue::assertPushed(SubmitFactureToPdpJob::class, 1)
8. $this->assertTrue(RelancerLaTransmissionAction::permiseA($permis, $facture))
9. Queue::assertPushed(SubmitFactureToPdpJob::class, fn ($job) => $job->factureId === $facture->id && $job->magasinId === $this->magasin->id)
10. $this->assertSame(StatutTransmissionPdp::Acceptee, $this->transmissionDe($facture)->statut)
11. $this->assertSame(1, $facture->transmissionsPdp()->count()) ⟵ TransmissionPdpTest::transmissionDe()
12. $this->assertThrows(fn () => $relancer->handle($proprietaire, $facture), LogicException::class, RelancerLaTransmissionAction::REFUS_RIEN_A_RELANCER)
13. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
14. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_relance_de_chaque_heure_reprend_les_transmissions_en_echec_de_chaque_magasin`

- **Ligne** : 414
- **Sort** : adapter
- **Module** : 9
- **Clé** : à reprendre par le module 9
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client (professionnel)`, `MandatPdp` ; aides : `factureEnEchecTechnique()`, `poserLaPasserelle()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFacturePour(Client::factory()->professionnel()->create())` ; `(new SubmitFactureToPdpJob($this->magasin->id, $acceptee->id))` ; `->handle($this->poserLaPasserelle([self::accepte()]))` ; `app(TenantContext::class)` ; `->set($autreMagasin)` ; `->handle($this->poserLaPasserelle([self::panne()]))` ; `(new ConnectionException('cURL error 7: Failed to connect'))` ; `$this->artisan(RelancerTransmissionsPdp::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (12) :

~~~~~
1. Queue::assertPushed(SubmitFactureToPdpJob::class, fn ($job) => $job->factureId === $facture->id) ⟵ TransmissionPdpTest::factureEnEchecTechnique() → TransmissionPdpTest::factureATransmettre()
2. $this->assertThrows(fn () => $job->handle($this->poserLaPasserelle([self::panne()])), ConnectionException::class) ⟵ TransmissionPdpTest::factureEnEchecTechnique()
3. $this->assertSame(StatutTransmissionPdp::EchecTechnique, $this->transmissionDe($facture)->statut) ⟵ TransmissionPdpTest::factureEnEchecTechnique()
4. $this->assertSame(1, $facture->transmissionsPdp()->count()) ⟵ TransmissionPdpTest::factureEnEchecTechnique() → TransmissionPdpTest::transmissionDe()
5. $this->assertThrows(fn () => $job->handle($this->poserLaPasserelle([self::panne()])), ConnectionException::class)
6. ->expectsOutput('2 transmission(s) relancée(s).')
7. ->assertSuccessful()
8. Queue::assertPushed(SubmitFactureToPdpJob::class, 2)
9. Queue::assertPushed(SubmitFactureToPdpJob::class, fn ($job) => $job->factureId === $enEchec->id && $job->magasinId === $this->magasin->id)
10. Queue::assertPushed(SubmitFactureToPdpJob::class, fn ($job) => $job->factureId === $ailleurs->id && $job->magasinId === $autreMagasin->id)
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_passerelle_factice_rejette_le_prochain_depot_quand_on_le_lui_demande`

- **Ligne** : 443
- **Sort** : adapter
- **Module** : 9
- **Clé** : à reprendre par le module 9
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `MandatPdp`, `Client (professionnel)` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFacturePour(Client::factory()->professionnel()->create())`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertSame(1, $facture->transmissionsPdp()->count()) ⟵ TransmissionPdpTest::transmissionDe()
2. $this->assertSame(1, $facture->transmissionsPdp()->count()) ⟵ TransmissionPdpTest::transmissionDe()
3. $this->assertSame([StatutTransmissionPdp::Rejetee, 'BR-FR-10', 'Le SIREN de l\'acheteur ne figure pas à l\'annuaire.'], [$rejetee->statut, $rejetee->code_erreur, $rejetee->message_erreur])
4. $this->assertSame(StatutTransmissionPdp::Acceptee, $acceptee->statut)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_passerelle_factice_injoignable_ne_repond_plus_jusqu_a_son_retour`

- **Ligne** : 461
- **Sort** : adapter
- **Module** : 9
- **Clé** : à reprendre par le module 9
- **Données de départ** : préparation : setUp ; fabriques : `Magasin` ; aides : `factureATransmettre()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `->handle($passerelle)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (9) :

~~~~~
1. Queue::assertPushed(SubmitFactureToPdpJob::class, fn ($job) => $job->factureId === $facture->id) ⟵ TransmissionPdpTest::factureATransmettre()
2. $this->assertThrows(fn () => $job->handle($passerelle), ConnectionException::class, 'Connection refused')
3. $this->assertSame(StatutTransmissionPdp::Soumise, $this->transmissionDe($facture)->statut)
4. $this->assertSame(1, $facture->transmissionsPdp()->count()) ⟵ TransmissionPdpTest::transmissionDe()
5. $this->assertThrows(fn () => $job->handle($passerelle), ConnectionException::class, 'Connection refused')
6. $this->assertSame(StatutTransmissionPdp::Acceptee, $this->transmissionDe($facture)->statut)
7. $this->assertSame(1, $facture->transmissionsPdp()->count()) ⟵ TransmissionPdpTest::transmissionDe()
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
