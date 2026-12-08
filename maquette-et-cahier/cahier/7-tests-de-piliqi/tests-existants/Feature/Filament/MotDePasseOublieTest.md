# `tests/Feature/Filament/MotDePasseOublieTest.php`

- **Sort du fichier** : adapter
- **Module** : 2 (8)
- **Objet** : Mot de passe oublié du propriétaire.
- **Tests** : 8 ; **assertions** (développées dans les aides) : 52 ; sorts : adapter 8

## `test_la_page_de_connexion_propose_mot_de_passe_oublie`

- **Ligne** : 39
- **Sort** : adapter
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : préparation : setUp ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->get('/app/login')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (3) :

~~~~~
1. ->assertSee(route('filament.app.auth.password-reset.request'))
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_demande_envoie_un_lien_de_reinitialisation_au_proprietaire`

- **Ligne** : 45
- **Sort** : adapter
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : préparation : setUp ; aides : `proprietaire()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(DemandeDeLien::class)` ; `->fillForm(['email' => 'patron@boutique.test'])` ; `->call('request')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ MotDePasseOublieTest::proprietaire() → TestCase::ouvrirUneSociete()
2. ->assertHasNoFormErrors()
3. Notification::assertSentTo($proprietaire, LienPourChoisirSonMotDePasse::class, fn (LienPourChoisirSonMotDePasse $lien): bool => str_contains($lien->url, 'token='))
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_demande_avec_l_adresse_tapee_en_majuscules_envoie_le_lien`

- **Ligne** : 62
- **Sort** : adapter
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : préparation : setUp ; aides : `proprietaire()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(DemandeDeLien::class)` ; `->fillForm(['email' => 'Patron@Boutique.TEST'])` ; `->call('request')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ MotDePasseOublieTest::proprietaire() → TestCase::ouvrirUneSociete()
2. ->assertHasNoFormErrors()
3. Notification::assertSentTo($proprietaire, LienPourChoisirSonMotDePasse::class)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_demande_et_le_lien_recu_sont_rediges_en_francais`

- **Ligne** : 75
- **Sort** : adapter
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : préparation : setUp ; aides : `proprietaire()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(DemandeDeLien::class)` ; `->fillForm(['email' => 'patron@boutique.test'])` ; `->call('request')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (11) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ MotDePasseOublieTest::proprietaire() → TestCase::ouvrirUneSociete()
2. ->assertNotified(DemandeDeLien::REPONSE)
3. $this->assertSame('Choisissez votre mot de passe '.config('app.name'), $email->subject)
4. $this->assertStringContainsString('Un lien pour choisir votre mot de passe', $contenu)
5. $this->assertStringContainsString('Choisir mon mot de passe', $contenu)
6. $this->assertStringContainsString('Ce lien est valable 60 minutes.', $contenu)
7. $this->assertStringContainsString('Cordialement,', $contenu)
8. $this->assertStringNotContainsString('Reset Password', $contenu)
9. $this->assertStringNotContainsString('Regards', $contenu)
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_lien_recu_permet_de_choisir_un_nouveau_mot_de_passe`

- **Ligne** : 96
- **Sort** : adapter
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : préparation : setUp ; aides : `proprietaire()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(PageDuLien::class, ['email' => 'patron@boutique.test', 'token' => $jeton])` ; `->fillForm([ 'password' => 'nouveau-mot-de-passe', 'passwordConfirmation' => 'nouveau-mot-de-passe', ])` ; `->call('choisir')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ MotDePasseOublieTest::proprietaire() → TestCase::ouvrirUneSociete()
2. ->assertHasNoFormErrors()
3. ->assertRedirect(Filament::getLoginUrl())
4. $this->assertTrue(Hash::check('nouveau-mot-de-passe', $proprietaire->fresh()->password))
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_lien_invalide_est_refuse_avec_un_message_en_francais`

- **Ligne** : 113
- **Sort** : adapter
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : préparation : setUp ; aides : `proprietaire()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(PageDuLien::class, ['email' => 'patron@boutique.test', 'token' => 'jeton-invente'])` ; `->set('data.password', 'nouveau-mot-de-passe')` ; `->set('data.passwordConfirmation', 'nouveau-mot-de-passe')` ; `->call('choisir')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ MotDePasseOublieTest::proprietaire() → TestCase::ouvrirUneSociete()
2. ->assertSee(ChoisirSonMotDePasseParLeLienAction::MESSAGE_LIEN_INVALIDE)
3. ->assertNotified(ChoisirSonMotDePasseParLeLienAction::MESSAGE_LIEN_INVALIDE)
4. $this->assertTrue(Hash::check('mot-de-passe-actuel', $proprietaire->fresh()->password))
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_mot_de_passe_oublie_avec_l_adresse_d_un_compte_qui_n_est_pas_proprietaire_n_envoie_rien_et_repond_pareil`

- **Ligne** : 132
- **Sort** : adapter
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : préparation : setUp ; aides : `proprietaire()`, `membre()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; `$this->travel(2)` ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(DemandeDeLien::class)` ; `->fillForm(['email' => $adresse])` ; `->call('request')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ MotDePasseOublieTest::proprietaire() → TestCase::ouvrirUneSociete()
2. ->assertHasNoFormErrors()
3. ->assertNotified(DemandeDeLien::REPONSE)
4. Notification::assertNothingSentTo($vendeur)
5. Notification::assertSentTo($proprietaire, LienPourChoisirSonMotDePasse::class)
6. Notification::assertSentTimes(LienPourChoisirSonMotDePasse::class, 1)
7. $this->assertSame(0, DB::table('password_reset_tokens')->whereIn('email', ['vendeur@boutique.test', 'personne@boutique.test'])->count())
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_lien_d_un_proprietaire_ne_sert_plus_apres_la_transmission_de_la_propriete`

- **Ligne** : 159
- **Sort** : adapter
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : préparation : setUp ; aides : `proprietaire()`, `administrateurPretAReprendre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(AccepterLaTransmissionDeLaProprieteAction::class)` ; `->handle($administrateur, $this->demanderLaTransmission($proprietaire, $administrateur, 'mot-de-passe-actuel'), self::MOT_DE_PASSE_CHOISI)` ; `$this->demanderLaTransmission($proprietaire, $administrateur, 'mot-de-passe-actuel')` ; `Livewire::test(PageDuLien::class, ['email' => 'patron@boutique.test', 'token' => $jeton])` ; `app(ChoisirSonMotDePasseParLeLienAction::class)` ; `->handle($proprietaire->refresh(), $jeton, 'nouveau-mot-de-passe')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ MotDePasseOublieTest::proprietaire() → TestCase::ouvrirUneSociete()
2. ->assertSee(ChoisirSonMotDePasseParLeLienAction::MESSAGE_LIEN_INVALIDE)
3. ->assertActionHidden('choisir')
4. $this->assertThrows(fn () => app(ChoisirSonMotDePasseParLeLienAction::class)->handle($proprietaire->refresh(), $jeton, 'nouveau-mot-de-passe'), AuthorizationException::class, ChoisirSonMotDePasseParLeLienAction::MESSAGE_LIEN_INVALIDE)
5. $this->assertTrue(Hash::check('mot-de-passe-actuel', $proprietaire->refresh()->password))
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
