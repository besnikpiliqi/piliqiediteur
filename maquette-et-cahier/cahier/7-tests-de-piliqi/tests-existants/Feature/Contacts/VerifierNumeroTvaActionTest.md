# `tests/Feature/Contacts/VerifierNumeroTvaActionTest.php`

- **Sort du fichier** : adapter
- **Module** : 4 (12)
- **Objet** : Clients et fournisseurs de la société, VIES.
- **Tests** : 12 ; **assertions** (développées dans les aides) : 62 ; sorts : adapter 12

## `test_un_numero_valide_conserve_la_consultation_et_son_numero_de_preuve`

- **Ligne** : 72
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : fabriques : `Client (etranger)` ; aides : `magasinIdentifie()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 14:32:10'))` ; comptes : ceux des aides, ou aucun ; constantes lues : `URL_VIES`.
- **Geste** : `app(VerifierNumeroTvaAction::class)` ; `->handle(self::auteur(), $client)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ VerifierNumeroTvaActionTest::magasinIdentifie() → TestCase::ouvrirUneSociete()
2. $this->assertSame(['client_id' => $client->id, 'numero_tva' => 'DE123456789', 'valide' => true, 'nom' => 'ACME GMBH', 'adresse' => "MUSTERSTRASSE 1\n10115 BERLIN", 'identifiant_consultation' => 'WAPIAAAAW1234567', 'consultee_le' => self::aParis('2026-10-09 14:32:10')->getTimestamp(), 'consultee_par' => $proprietaire->id,], [...$consultation->fresh()->only(['client_id', 'numero_tva', 'valide', 'nom', 'adresse', 'identifiant_consultation']), 'consultee_le' => $consultation->fresh()->consultee_le->getTimestamp(), 'consultee_par' => $consultation->fresh()->consultee_par,])
3. $this->assertSame(self::reponseVies(['name' => 'ACME GMBH', 'address' => "MUSTERSTRASSE 1\n10115 BERLIN"]), json_decode($consultation->fresh()->reponse, true))
4. $this->assertSame(Instant::enBase(self::enUtc('2026-10-09 12:32:10')), DB::table('consultations_vies')->value('consultee_le'))
5. Http::assertSent(fn (Request $requete): bool => $requete->url() === self::URL_VIES && $requete->method() === 'POST' && $requete->data() === ['countryCode' => 'DE', 'vatNumber' => '123456789', 'requesterMemberStateCode' => 'FR', 'requesterNumber' => '88100000009'])
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_numero_inconnu_conserve_une_consultation_invalide`

- **Ligne** : 103
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : fabriques : `Client (etranger)` ; aides : `magasinIdentifie()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `URL_VIES`.
- **Geste** : `app(VerifierNumeroTvaAction::class)` ; `->handle(self::auteur(), $client)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ VerifierNumeroTvaActionTest::magasinIdentifie() → TestCase::ouvrirUneSociete()
2. $this->assertSame(['numero_tva' => 'DE999999999', 'valide' => false, 'nom' => null, 'adresse' => null, 'identifiant_consultation' => 'WAPIAAAAW1234567'], $consultation->fresh()->only(['numero_tva', 'valide', 'nom', 'adresse', 'identifiant_consultation']),)
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_numero_que_vies_refuse_comme_mal_forme_conserve_une_consultation_invalide`

- **Ligne** : 122
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : fabriques : `Client (etranger)` ; aides : `magasinIdentifie()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `URL_VIES`.
- **Geste** : `app(VerifierNumeroTvaAction::class)` ; `->handle(self::auteur(), $client)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ VerifierNumeroTvaActionTest::magasinIdentifie() → TestCase::ouvrirUneSociete()
2. $this->assertSame(['numero_tva' => 'DE12345', 'valide' => false], $consultation->fresh()->only(['numero_tva', 'valide']))
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_numero_grec_s_interroge_avec_le_prefixe_el`

- **Ligne** : 134
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : fabriques : `Client (etranger)` ; aides : `magasinIdentifie()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `URL_VIES`.
- **Geste** : `app(VerifierNumeroTvaAction::class)` ; `->handle(self::auteur(), $client)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ VerifierNumeroTvaActionTest::magasinIdentifie() → TestCase::ouvrirUneSociete()
2. Http::assertSent(fn (Request $requete): bool => $requete['countryCode'] === 'EL' && $requete['vatNumber'] === '123456789')
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_magasin_sans_numero_de_tva_verifie_sans_s_identifier`

- **Ligne** : 150
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : fabriques : `User`, `Client (etranger)` ; aides : `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($proprietaire = User::factory()->create())` ; constantes lues : `URL_VIES`.
- **Geste** : `$this->reglerLaSociete($this->ouvrirUneSociete(['nom' => 'Ma Boutique'], $proprietaire), ['numero_tva' => null])` ; `app(VerifierNumeroTvaAction::class)` ; `->handle(self::auteur(), $client)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. Http::assertSent(fn (Request $requete): bool => $requete->data() === ['countryCode' => 'DE', 'vatNumber' => '123456789'])
3. $this->assertSame(['valide' => true, 'identifiant_consultation' => null], $consultation->fresh()->only(['valide', 'identifiant_consultation']))
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_reponse_qui_ne_dit_pas_si_le_numero_est_valide_n_est_pas_conservee`

- **Ligne** : 181
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : préparation : DataProvider ; fabriques : `Client (etranger)` ; aides : `magasinIdentifie()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `URL_VIES`, `MESSAGE_INDISPONIBLE`.
- **Geste** : `app(VerifierNumeroTvaAction::class)` ; `->handle(self::auteur(), $client)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ VerifierNumeroTvaActionTest::magasinIdentifie() → TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => app(VerifierNumeroTvaAction::class)->handle(self::auteur(), $client), ViesIndisponibleException::class, self::MESSAGE_INDISPONIBLE)
3. $this->assertSame(0, ConsultationVies::query()->count())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_vies_injoignable_est_reessaye_une_fois_puis_n_est_pas_conserve`

- **Ligne** : 197
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : fabriques : `Client (etranger)` ; aides : `magasinIdentifie()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `URL_VIES`, `MESSAGE_INDISPONIBLE`.
- **Geste** : `app(VerifierNumeroTvaAction::class)` ; `->handle(self::auteur(), $client)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ VerifierNumeroTvaActionTest::magasinIdentifie() → TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => app(VerifierNumeroTvaAction::class)->handle(self::auteur(), $client), ViesIndisponibleException::class, self::MESSAGE_INDISPONIBLE)
3. Sleep::assertSequence([Sleep::for(500)->milliseconds()])
4. $this->assertSame(0, ConsultationVies::query()->count())
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_journal_ne_garde_ni_le_numero_ni_la_reponse`

- **Ligne** : 215
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : fabriques : `Client (etranger)` ; aides : `magasinIdentifie()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `URL_VIES`.
- **Geste** : `app(VerifierNumeroTvaAction::class)` ; `->handle(self::auteur(), $client)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ VerifierNumeroTvaActionTest::magasinIdentifie() → TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => app(VerifierNumeroTvaAction::class)->handle(self::auteur(), $client), ViesIndisponibleException::class)
3. Log::shouldHaveReceived('warning')->once()->with('VIES n\'a pas pu vérifier un n° de TVA.', ['pays' => 'DE', 'statut_http' => 500, 'erreurs' => ['MS_UNAVAILABLE']])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_vies_qui_refuse_le_numero_du_magasin_le_fait_controler`

- **Ligne** : 228
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : fabriques : `Client (etranger)` ; aides : `magasinIdentifie()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `URL_VIES`.
- **Geste** : `app(VerifierNumeroTvaAction::class)` ; `->handle(self::auteur(), $client)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ VerifierNumeroTvaActionTest::magasinIdentifie() → TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => app(VerifierNumeroTvaAction::class)->handle(self::auteur(), $client), LogicException::class, 'VIES refuse le n° de TVA de la société, qui identifie chaque vérification : contrôlez-le dans Administration de la société > Identité. Sans n° de TVA vérifié, la vente reste à la TVA française.',)
3. $this->assertSame(0, ConsultationVies::query()->count())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_client_dont_le_numero_ne_se_verifie_pas_sur_vies_est_refuse_sans_interroger_vies`

- **Ligne** : 260
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : préparation : DataProvider ; fabriques : `Client`, `Client (etranger)` ; aides : `magasinIdentifie()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `URL_VIES`.
- **Geste** : `app(VerifierNumeroTvaAction::class)` ; `->handle(self::auteur(), $client)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ VerifierNumeroTvaActionTest::magasinIdentifie() → TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => app(VerifierNumeroTvaAction::class)->handle(self::auteur(), $client), InvalidArgumentException::class, $message)
3. Http::assertNothingSent()
4. $this->assertSame(0, ConsultationVies::query()->count())
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_client_d_un_autre_magasin_n_est_pas_verifie`

- **Ligne** : 278
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : fabriques : `Magasin`, `Client (etranger)` ; aides : `magasinIdentifie()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `URL_VIES`.
- **Geste** : `->set(Magasin::factory()->create())` ; `app(VerifierNumeroTvaAction::class)` ; `->handle(self::auteur(), $clientDUnAutreMagasin)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ VerifierNumeroTvaActionTest::magasinIdentifie() → TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => app(VerifierNumeroTvaAction::class)->handle(self::auteur(), $clientDUnAutreMagasin), ModelNotFoundException::class)
3. Http::assertNothingSent()
4. $this->assertSame(0, ConsultationVies::query()->withoutGlobalScope(MagasinScope::class)->count())
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_numero_verifie_est_celui_de_la_fiche_enregistree`

- **Ligne** : 298
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : fabriques : `Client (etranger)` ; aides : `magasinIdentifie()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `URL_VIES`.
- **Geste** : `app(VerifierNumeroTvaAction::class)` ; `->handle(self::auteur(), $client)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ VerifierNumeroTvaActionTest::magasinIdentifie() → TestCase::ouvrirUneSociete()
2. $this->assertSame('DE123456789', $consultation->numero_tva)
3. Http::assertSent(fn (Request $requete): bool => $requete['vatNumber'] === '123456789')
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
