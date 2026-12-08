# `tests/Feature/Calendrier/IsolationDesCalendriersTest.php`

- **Sort du fichier** : adapter
- **Module** : 1 (5)
- **Objet** : Calendrier de chaque établissement et contenu signé.
- **Tests** : 5 ; **assertions** (développées dans les aides) : 59 ; sorts : adapter 5

## `test_un_passage_horaire_ne_clot_que_les_magasins_dont_le_minuit_est_passe`

- **Ligne** : 53
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Unit/Calendrier/CalendrierDesTerritoiresTest` · `test_minuit_de_chaque_territoire`
- **Données de départ** : aides : `magasin()` ; horloge : `$this->travelTo(self::aLHeureDe(Territoire::Martinique, '2026-11-16 18:00'))` ; `$this->travelTo(self::enUtc('2026-11-16 23:00:00'))` ; `$this->travelTo(self::enUtc('2026-11-17 04:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->vendreDans($paris)` ; `$this->vendreDans($martinique)` ; `$this->artisan('app:cloturer-caisses-automatiquement')` ; `app(TenantContext::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (14) :

~~~~~
1. $this->assertInstanceOf(FauxRepertoireSirene::class, $repertoire) ⟵ IsolationDesCalendriersTest::magasin() → TestCase::ouvrirUneSocieteSituee() → TestCase::repertoireSireneFactice()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ IsolationDesCalendriersTest::magasin() → TestCase::ouvrirUneSocieteSituee() → TestCase::ouvrirUneSociete()
3. $this->assertInstanceOf(FauxRepertoireSirene::class, $repertoire) ⟵ IsolationDesCalendriersTest::magasin() → TestCase::ouvrirUneSocieteSituee() → TestCase::repertoireSireneFactice()
4. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ IsolationDesCalendriersTest::magasin() → TestCase::ouvrirUneSocieteSituee() → TestCase::ouvrirUneSociete()
5. ->assertSuccessful()
6. $this->assertSame([['2026-11-16'], []], [$this->journeesCloturees($paris), $this->journeesCloturees($martinique)])
7. ->assertSuccessful()
8. $this->assertSame([['2026-11-16'], ['2026-11-16']], [$this->journeesCloturees($paris), $this->journeesCloturees($martinique)])
9. $this->assertSame([[$paris->id, 'Z-LYON1-2026-000001'], [$martinique->id, 'Z-FDF1-2026-000001']], $clotures->map(fn (ClotureCaisse $cloture): array => [$cloture->magasin_id, $cloture->numero])->all())
10. $this->assertSame(['TK-LYON1-2026-000001', 'TK-FDF1-2026-000001'], [$deParis->numero, $deLaMartinique->numero])
11. $this->assertSame([$paris->id, $martinique->id], EnregistrementFiscal::withoutGlobalScopes()->whereIn('magasin_id', [$paris->id, $martinique->id])->where('type', (string) CodeEvenement::CloturePeriode->value)->orderBy('id')->pluck('magasin_id')->all(),)
12. $this->assertSame([$clotures[0]->id, $clotures[1]->id], [app(TenantContext::class)->runAs($paris, fn (): ?int => $deParis->fresh()->cloture_caisse_id), app(TenantContext::class)->runAs($martinique, fn (): ?int => $deLaMartinique->fresh()->cloture_caisse_id),])
13. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
14. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_caisses_de_la_societe_ne_lisent_que_les_magasins_de_la_portee_quel_que_soit_leur_fuseau`

- **Ligne** : 88
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Unit/Calendrier/CalendrierDesTerritoiresTest` · `test_societe_et_journal_a_l_heure_de_paris`
- **Données de départ** : aides : `magasin()`, `ouvrirUnAutreMagasinSitue()`, `administrateur()` ; horloge : `$this->travelTo(self::enUtc('2026-07-15 02:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CaissesDeLaSociete::class)` ; `Livewire::test(LesCaisses::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A10 : le texte vérifié devient le message du catalogue de la maquette, celui de l'entrée du cahier (`messages-fr.json`).
- **Assertions** (12) :

~~~~~
1. $this->assertInstanceOf(FauxRepertoireSirene::class, $repertoire) ⟵ IsolationDesCalendriersTest::magasin() → TestCase::ouvrirUneSocieteSituee() → TestCase::repertoireSireneFactice()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ IsolationDesCalendriersTest::magasin() → TestCase::ouvrirUneSocieteSituee() → TestCase::ouvrirUneSociete()
3. $this->assertInstanceOf(FauxRepertoireSirene::class, $repertoire) ⟵ TestCase::ouvrirUnAutreMagasinSitue() → TestCase::repertoireSireneFactice()
4. $this->assertInstanceOf(FauxRepertoireSirene::class, $repertoire) ⟵ IsolationDesCalendriersTest::magasin() → TestCase::ouvrirUneSocieteSituee() → TestCase::repertoireSireneFactice()
5. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ IsolationDesCalendriersTest::magasin() → TestCase::ouvrirUneSocieteSituee() → TestCase::ouvrirUneSociete()
6. $this->assertSame([$paris->id], $lus)
7. $this->assertNotContains($guadeloupe->id, $lus)
8. $this->assertNotContains($ailleurs->id, $lus)
9. ->assertSee('Boutique de Paris (PAR1) — journée du 15/07/2026')
10. ->assertDontSee(['Pointe-à-Pitre', 'PTP1', 'Fort-de-France', 'FDF1', 'heure de la Guadeloupe'])
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_calendrier_d_un_document_est_celui_de_son_magasin_et_jamais_celui_du_contexte`

- **Ligne** : 117
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Unit/Calendrier/CalendrierDesTerritoiresTest` · `test_minuit_de_chaque_territoire`
- **Données de départ** : fabriques : `Client (professionnel)`, `Client` ; aides : `magasin()`, `ouvrirUnAutreMagasinSitue()`, `produit()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aLHeureDe(Territoire::Martinique, '2026-11-16 20:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `->set($martinique)` ; `app(EmettreFactureAction::class)` ; `->handle(self::auteur(), app(CreerFactureAction::class)->handle(self::auteur(), Client::factory()->professionnel()->create(['delai_paiement_jours' =>…` ; `app(CreerFactureAction::class)` ; `->handle(self::auteur(), Client::factory()->professionnel()->create(['delai_paiement_jours' => 0]), [['produit_id' => $this->produit()->id, 'quantite…` ; `app(CreerDevisAction::class)` ; `->handle(self::auteur(), Client::factory()->create(), [['produit_id' => $this->produit()->id, 'quantite' => 1]], ['date_validite' => '2026-11-16'])` ….
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A10 : le texte vérifié devient le message du catalogue de la maquette, celui de l'entrée du cahier (`messages-fr.json`).
- **Assertions** (11) :

~~~~~
1. $this->assertInstanceOf(FauxRepertoireSirene::class, $repertoire) ⟵ IsolationDesCalendriersTest::magasin() → TestCase::ouvrirUneSocieteSituee() → TestCase::repertoireSireneFactice()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ IsolationDesCalendriersTest::magasin() → TestCase::ouvrirUneSocieteSituee() → TestCase::ouvrirUneSociete()
3. $this->assertInstanceOf(FauxRepertoireSirene::class, $repertoire) ⟵ TestCase::ouvrirUnAutreMagasinSitue() → TestCase::repertoireSireneFactice()
4. $this->assertSame('2026-11-16', $facture->date_echeance)
5. $this->assertSame(0, app(FacturesAEncaisserDeLaSociete::class)->pour($this->proprietaireDe($martinique))[$martinique->id]['nombre_en_retard'])
6. $this->assertFalse($devis->estExpire())
7. $this->assertSame(StatutEnvoi::Envoye, app(TenantContext::class)->runAs($martinique, fn (): StatutEnvoi => $envoi->fresh()->statut))
8. $this->assertSame([], Mail::sent(DocumentMail::class)->sole()->attachments())
9. $this->assertStringContainsString('Émis le 16/11/2026', app(TenantContext::class)->runAs($reunion, fn (): string => app(DevisPdfGenerator::class)->html($devis)))
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_passage_horaire_sans_journee_due_ne_verrouille_aucun_registre`

- **Ligne** : 148
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Unit/Calendrier/CalendrierDesTerritoiresTest` · `test_minuit_de_chaque_territoire`
- **Entrée à créer** : `tests/Feature/Calendrier/IsolationDesCalendriersTest` · `test_un_passage_horaire_sans_journee_due_ne_verrouille_aucun_registre` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : fabriques : `Client` ; aides : `magasin()`, `membre()`, `produit()` ; horloge : `$this->travelTo(self::aLHeureDe(Territoire::Martinique, '2026-11-16 18:00'))` ; `$this->travelTo(self::enUtc('2026-11-17 04:00:00'))` ; `$this->travelTo(self::aLHeureDe(Territoire::Martinique, '2026-11-17 00:30'))` ; `$this->travelTo(self::enUtc('2026-11-17 05:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->vendreDans($martinique)` ; `$this->vendreDans($paris)` ; `$this->artisan('app:cloturer-caisses-automatiquement')` ; `app(TenantContext::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (11) :

~~~~~
1. $this->assertInstanceOf(FauxRepertoireSirene::class, $repertoire) ⟵ IsolationDesCalendriersTest::magasin() → TestCase::ouvrirUneSocieteSituee() → TestCase::repertoireSireneFactice()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ IsolationDesCalendriersTest::magasin() → TestCase::ouvrirUneSocieteSituee() → TestCase::ouvrirUneSociete()
3. $this->assertInstanceOf(FauxRepertoireSirene::class, $repertoire) ⟵ IsolationDesCalendriersTest::magasin() → TestCase::ouvrirUneSocieteSituee() → TestCase::repertoireSireneFactice()
4. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ IsolationDesCalendriersTest::magasin() → TestCase::ouvrirUneSocieteSituee() → TestCase::ouvrirUneSociete()
5. ->assertSuccessful()
6. ->expectsOutputToContain('0 clôture(s) automatique(s) effectuée(s).')
7. ->assertSuccessful()
8. $this->assertSame([], $verrous)
9. $this->assertSame([['2026-11-16'], ['2026-11-16']], [$this->journeesCloturees($martinique), $this->journeesCloturees($paris)])
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_verificateur_ne_signale_rien_pour_trois_magasins_de_trois_fuseaux`

- **Ligne** : 183
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Unit/Calendrier/CalendrierDesTerritoiresTest` · `test_minuit_de_chaque_territoire`
- **Entrée à créer** : `tests/Feature/Calendrier/IsolationDesCalendriersTest` · `test_le_verificateur_ne_signale_rien_pour_trois_etablissements_de_trois_fuseaux` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : aides : `magasin()`, `ouvrirUnAutreMagasinSitue()` ; horloge : `$this->travelTo(self::enUtc('2026-12-31 19:30:00'))` ; `$this->travelTo($instant)` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->artisan('app:cloturer-caisses-automatiquement')` ; `$this->vendreDans($magasin)` ; `app(TenantContext::class)` ; `$this->artisan('caisse:verifier', ['--complet' => true])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (11) :

~~~~~
1. $this->assertInstanceOf(FauxRepertoireSirene::class, $repertoire) ⟵ IsolationDesCalendriersTest::magasin() → TestCase::ouvrirUneSocieteSituee() → TestCase::repertoireSireneFactice()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ IsolationDesCalendriersTest::magasin() → TestCase::ouvrirUneSocieteSituee() → TestCase::ouvrirUneSociete()
3. $this->assertInstanceOf(FauxRepertoireSirene::class, $repertoire) ⟵ TestCase::ouvrirUnAutreMagasinSitue() → TestCase::repertoireSireneFactice()
4. $this->assertInstanceOf(FauxRepertoireSirene::class, $repertoire) ⟵ TestCase::ouvrirUnAutreMagasinSitue() → TestCase::repertoireSireneFactice()
5. ->assertSuccessful()
6. $this->assertSame(array_fill_keys(array_keys($magasins), ['2026-12-31']), array_map(fn (Magasin $magasin): array => $this->journeesCloturees($magasin), $magasins))
7. $this->assertSame(['PAR1' => [7, 12], 'FDF1' => [17, 2], 'RUN1' => [1, 18]], array_map(static fn (array $suite): array => [count(preg_grep('/-2026-/', $suite)), count(preg_grep('/-2027-/', $suite))], $numeros),)
8. ->expectsOutputToContain('Intégrité de la caisse sécurisée vérifiée : aucune anomalie.')
9. ->assertExitCode(0)
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
