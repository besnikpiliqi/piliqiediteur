# `tests/Feature/Societe/PageDuLienTest.php`

- **Sort du fichier** : adapter
- **Module** : 2 (6)
- **Objet** : Inscription, vérification de la société et connexion du propriétaire.
- **Tests** : 6 ; **assertions** (développées dans les aides) : 50 ; sorts : adapter 6

## `test_la_page_de_lien_n_ouvre_aucune_session`

- **Ligne** : 41
- **Sort** : adapter
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : préparation : setUp ; aides : `proprietaireDe()`, `ouvrirUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-10-15 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->get(Filament::getPanel('app')->getResetPasswordUrl($jeton, $proprietaire))` ; `Livewire::test(PageDuLien::class, ['email' => $proprietaire->email, 'token' => $jeton])` ; `->fillForm(['password' => 'mon-nouveau-mot-de-passe', 'passwordConfirmation' => 'mon-nouveau-mot-de-passe'])` ; `->call('choisir')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (12) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertOk()
3. ->assertSee('Choisissez votre nouveau mot de passe.')
4. ->assertHasNoFormErrors()
5. ->assertRedirect(Filament::getLoginUrl())
6. $this->assertGuest()
7. $this->assertTrue(Hash::check('mon-nouveau-mot-de-passe', $proprietaire->password))
8. $this->assertSame($enUtc($attendu), $obtenu === null ? null : $enUtc($obtenu), $message) ⟵ TestCase::assertMemeInstant()
9. $this->assertMemeInstant(self::aParis('2026-10-15 10:00:00'), $proprietaire->email_verified_at)
10. $this->assertFalse(Password::broker()->tokenExists($proprietaire, $jeton))
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_mot_de_passe_de_la_page_du_lien_porte_l_asterisque_des_champs_obligatoires`

- **Ligne** : 67
- **Sort** : adapter
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : préparation : setUp ; aides : `proprietaireDe()`, `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(PageDuLien::class, ['email' => $proprietaire->email, 'token' => $jeton])`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertMatchesRegularExpression('/'.preg_quote(e($libelle), '/').$asterisque.'/u', $html, "Le champ « {$libelle} » ne porte pas l'astérisque des champs obligatoires.") ⟵ TestCase::assertAsterisquesDesChamps()
3. $this->assertStringContainsString(e($libelle), $html, "Le champ « {$libelle} » n'est pas sur la page.") ⟵ TestCase::assertAsterisquesDesChamps()
4. $this->assertDoesNotMatchRegularExpression('/'.preg_quote(e($libelle), '/').$asterisque.'/u', $html, "Le champ facultatif « {$libelle} » porte l'astérisque des champs obligatoires.") ⟵ TestCase::assertAsterisquesDesChamps()
5. $this->assertAsterisquesDesChamps($page->html(), ['Votre mot de passe', 'Confirmez-le'])
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_page_de_lien_repond_pareil_quel_que_soit_l_etat_du_compte`

- **Ligne** : 82
- **Sort** : adapter
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `proprietaireDe()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(PageDuLien::class, ['email' => $adresse, 'token' => $jeton])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertSee(ChoisirSonMotDePasseParLeLienAction::MESSAGE_LIEN_INVALIDE)
3. ->assertActionHidden('choisir')
4. ->assertFormFieldIsHidden('password')
5. $this->assertSame([null, null, null, null], $reponses)
6. $this->assertTrue(Hash::check(self::MOT_DE_PASSE_CHOISI, $vendeur->refresh()->password))
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_jeton_rejoue_ou_d_un_autre_compte_est_refuse_sur_la_page_de_lien`

- **Ligne** : 105
- **Sort** : adapter
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : préparation : setUp ; aides : `proprietaireDe()`, `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(PageDuLien::class, ['email' => $proprietaire->email, 'token' => $jeton])` ; `->fillForm(['password' => 'premier-mot-de-passe', 'passwordConfirmation' => 'premier-mot-de-passe'])` ; `->call('choisir')` ; `->set('data.password', 'second-mot-de-passe')` ; `->set('data.passwordConfirmation', 'second-mot-de-passe')` ; `Livewire::test(PageDuLien::class, ['email' => $proprietaire->email, 'token' => $jetonDeLAutre])` ; `->set('data.password', 'troisieme-mot-de-passe')` ; `->set('data.passwordConfirmation', 'troisieme-mot-de-passe')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
3. ->assertSee(ChoisirSonMotDePasseParLeLienAction::MESSAGE_LIEN_INVALIDE)
4. ->assertSee(ChoisirSonMotDePasseParLeLienAction::MESSAGE_LIEN_INVALIDE)
5. $this->assertTrue(Hash::check('premier-mot-de-passe', $proprietaire->refresh()->password))
6. $this->assertTrue(Hash::check('password', $autre->refresh()->password))
7. $this->assertTrue(Password::broker()->tokenExists($autre, $jetonDeLAutre))
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_mot_de_passe_choisi_sur_la_page_de_lien_suit_la_regle`

- **Ligne** : 136
- **Sort** : adapter
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : préparation : setUp ; aides : `proprietaireDe()`, `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(PageDuLien::class, ['email' => $proprietaire->email, 'token' => $jeton])` ; `->fillForm(['password' => (string) $motDePasse, 'passwordConfirmation' => (string) $motDePasse])` ; `->call('choisir')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertHasFormErrors(['password'])
3. $this->assertContains($message, $page->errors()->get('data.password'))
4. $this->assertTrue(Hash::check('password', $proprietaire->refresh()->password))
5. $this->assertTrue(Password::broker()->tokenExists($proprietaire, $jeton))
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_choisir_son_mot_de_passe_sur_la_page_de_lien_supprime_les_sessions_du_compte`

- **Ligne** : 159
- **Sort** : adapter
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : préparation : setUp ; aides : `proprietaireDe()`, `ouvrirUneSociete()`, `ouvrirUneSessionAilleurs()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(PageDuLien::class, ['email' => $proprietaire->email, 'token' => Password::broker()->createToken($proprietaire)])` ; `->fillForm(['password' => 'mon-nouveau-mot-de-passe', 'passwordConfirmation' => 'mon-nouveau-mot-de-passe'])` ; `->call('choisir')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame(0, DB::table('sessions')->where('user_id', $compte->getKey())->count(), 'Une session de ce compte reste ouverte.') ⟵ TestCase::assertSessionsFermees()
3. $this->assertNotSame('jeton-de-l-autre-appareil', $compte->refresh()->getRememberToken(), 'Le « se souvenir de moi » de ce compte vaut toujours.') ⟵ TestCase::assertSessionsFermees()
4. $this->assertSessionsFermees($proprietaire)
5. $this->assertInstanceOf(User::class, $proprietaire->refresh())
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
