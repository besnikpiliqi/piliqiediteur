# `tests/Feature/Filament/ModifierProfilTest.php`

- **Sort du fichier** : adapter
- **Module** : 2 (21)
- **Objet** : Profil : nom, adresse et mot de passe de chacun.
- **Tests** : 21 ; **assertions** (développées dans les aides) : 172 ; sorts : adapter 21

## `test_la_page_de_profil_souvre_depuis_le_panneau`

- **Ligne** : 53
- **Sort** : adapter
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : aides : `creerVendeur()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($vendeur)`.
- **Geste** : `$this->creerVendeur()`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ModifierProfilTest::creerVendeur() → TestCase::ouvrirUneSociete()
2. ->assertSee('Mot de passe actuel')
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_nouvelle_adresse_ne_prend_effet_qu_apres_confirmation_et_l_ancienne_est_prevenue`

- **Ligne** : 71
- **Sort** : adapter
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : fabriques : `User` ; aides : `creerProprietaire()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($proprietaire)` ; constantes lues : `MOT_DE_PASSE_DU_PROPRIETAIRE`.
- **Geste** : `$this->creerProprietaire()` ; `Livewire::test(ModifierProfil::class)` ; `->fillForm([ 'name' => 'Jeanne Martin', 'email' => 'jeanne.martin@example.test', 'mot_de_passe_actuel' => self::MOT_DE_PASSE_DU_PROPRIETAIRE, ])` ; `->call('save')` ; `$this->get(route('profil.adresse.afficher', ['jeton' => $jeton]))` ; `$this->post(route('profil.adresse.confirmer', ['jeton' => $jeton]))`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (24) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ModifierProfilTest::creerProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertHasNoFormErrors()
3. ->assertFormSet(['email' => 'jeanne@example.test'])
4. $this->assertSame(['Jeanne Martin', 'jeanne@example.test'], [$proprietaire->name, $proprietaire->email])
5. $this->assertTrue(Auth::validate(['login' => 'jeanne@example.test', 'password' => self::MOT_DE_PASSE_DU_PROPRIETAIRE]))
6. Mail::assertSent(ConfirmationNouvelleAdresseMail::class, function (ConfirmationNouvelleAdresseMail $mail) use ($adresse, &$lien): bool { if (! $mail->hasTo($adresse)) { return false; } $lien = $mail->lien; return true; }) ⟵ ModifierProfilTest::jetonEnvoyeA()
7. Mail::assertNotSent(AdresseChangeeMail::class)
8. ->assertOk()
9. ->assertSeeText('jeanne.martin@example.test')
10. $this->assertSame('jeanne@example.test', $proprietaire->refresh()->email)
11. ->assertOk()
12. ->assertSeeText('Votre adresse de connexion est désormais jeanne.martin@example.test')
13. $this->assertSame('jeanne.martin@example.test', $proprietaire->email)
14. $this->assertNull($proprietaire->nouvelle_adresse)
15. $this->assertTrue(Hash::check(self::MOT_DE_PASSE_DU_PROPRIETAIRE, $proprietaire->password))
16. $this->assertTrue(Auth::validate(['login' => 'jeanne.martin@example.test', 'password' => self::MOT_DE_PASSE_DU_PROPRIETAIRE]))
17. $this->assertFalse(Auth::validate(['login' => 'jeanne@example.test', 'password' => self::MOT_DE_PASSE_DU_PROPRIETAIRE]))
18. $this->assertDatabaseMissing('password_reset_tokens', ['email' => 'jeanne@example.test'])
19. $this->assertDatabaseHas('password_reset_tokens', ['email' => 'autre@example.test'])
20. Mail::assertSent(AdresseChangeeMail::class, fn (AdresseChangeeMail $mail): bool => $mail->hasTo('jeanne@example.test') && $mail->nom === 'Jeanne Martin')
21. $this->assertSame(['compte' => ['id' => $proprietaire->id, 'nom' => 'Jeanne Martin']], $entree->nouvelles_valeurs)
22. $this->assertStringNotContainsString('example.test', json_encode([$entree->anciennes_valeurs, $entree->nouvelles_valeurs]))
23. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
24. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_lien_de_confirmation_expire_ou_rejoue_est_refuse`

- **Ligne** : 119
- **Sort** : adapter
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : aides : `creerProprietaire()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; `$this->travel(DemanderUneNouvelleAdresseAction::DUREE_DE_VALIDITE_EN_HEURES)` ; `$this->travel(1)` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->creerProprietaire()` ; `app(DemanderUneNouvelleAdresseAction::class)` ; `->handle($proprietaire, 'premiere@example.test')` ; `->handle($proprietaire, 'seconde@example.test')` ; `$this->get(route('profil.adresse.afficher', ['jeton' => $remplace]))` ; `$this->post(route('profil.adresse.confirmer', ['jeton' => $remplace]))` ; `$this->post(route('profil.adresse.confirmer', ['jeton' => $valable]))` ; `->handle($proprietaire->refresh(), 'troisieme@example.test')` ….
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (15) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ModifierProfilTest::creerProprietaire() → TestCase::ouvrirUneSociete()
2. Mail::assertSent(ConfirmationNouvelleAdresseMail::class, function (ConfirmationNouvelleAdresseMail $mail) use ($adresse, &$lien): bool { if (! $mail->hasTo($adresse)) { return false; } $lien = $mail->lien; return true; }) ⟵ ModifierProfilTest::jetonEnvoyeA()
3. Mail::assertSent(ConfirmationNouvelleAdresseMail::class, function (ConfirmationNouvelleAdresseMail $mail) use ($adresse, &$lien): bool { if (! $mail->hasTo($adresse)) { return false; } $lien = $mail->lien; return true; }) ⟵ ModifierProfilTest::jetonEnvoyeA()
4. ->assertStatus(410)
5. ->assertSeeText(ConfirmerNouvelleAdresseAction::MESSAGE_LIEN_INVALIDE)
6. $this->assertSame('jeanne@example.test', $proprietaire->refresh()->email)
7. ->assertOk()
8. $this->assertSame('seconde@example.test', $proprietaire->refresh()->email)
9. ->assertSeeText(ConfirmerNouvelleAdresseAction::MESSAGE_LIEN_INVALIDE)
10. Mail::assertSent(ConfirmationNouvelleAdresseMail::class, function (ConfirmationNouvelleAdresseMail $mail) use ($adresse, &$lien): bool { if (! $mail->hasTo($adresse)) { return false; } $lien = $mail->lien; return true; }) ⟵ ModifierProfilTest::jetonEnvoyeA()
11. ->assertStatus(410)
12. $this->assertThrows(fn () => app(ConfirmerNouvelleAdresseAction::class)->handle($expire), AuthorizationException::class, ConfirmerNouvelleAdresseAction::MESSAGE_LIEN_INVALIDE)
13. $this->assertSame('seconde@example.test', $proprietaire->refresh()->email)
14. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
15. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_confirmer_une_nouvelle_adresse_pose_sa_date_de_confirmation_et_seul_le_proprietaire_en_demande`

- **Ligne** : 153
- **Sort** : adapter
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : aides : `creerProprietaire()`, `membre()`, `magasinDe()` ; horloge : `$this->travelTo(self::aParis('2026-10-15 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->creerProprietaire()` ; `app(DemanderUneNouvelleAdresseAction::class)` ; `->handle($proprietaire, 'jeanne.martin@example.test')` ; `app(ConfirmerNouvelleAdresseAction::class)` ; `->handle($this->jetonEnvoyeA('jeanne.martin@example.test'))` ; `->handle($vendeur, 'paul@example.test')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ModifierProfilTest::creerProprietaire() → TestCase::ouvrirUneSociete()
2. Mail::assertSent(ConfirmationNouvelleAdresseMail::class, function (ConfirmationNouvelleAdresseMail $mail) use ($adresse, &$lien): bool { if (! $mail->hasTo($adresse)) { return false; } $lien = $mail->lien; return true; }) ⟵ ModifierProfilTest::jetonEnvoyeA()
3. $this->assertSame($enUtc($attendu), $obtenu === null ? null : $enUtc($obtenu), $message) ⟵ TestCase::assertMemeInstant()
4. $this->assertMemeInstant(self::aParis('2026-10-15 10:00:00'), $proprietaire->refresh()->email_verified_at)
5. $this->assertThrows(fn () => app(DemanderUneNouvelleAdresseAction::class)->handle($vendeur, 'paul@example.test'), LogicException::class, 'Seuls le propriétaire et l\'expert-comptable de la société ont une adresse à confirmer.')
6. Mail::assertNotSent(ConfirmationNouvelleAdresseMail::class, fn (ConfirmationNouvelleAdresseMail $mail): bool => $mail->hasTo('paul@example.test'))
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_adresse_prise_avant_la_confirmation_est_refusee_sans_rien_changer`

- **Ligne** : 174
- **Sort** : adapter
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : fabriques : `User` ; aides : `creerProprietaire()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->creerProprietaire()` ; `app(DemanderUneNouvelleAdresseAction::class)` ; `->handle($proprietaire, 'convoitee@example.test')` ; `$this->post(route('profil.adresse.confirmer', ['jeton' => $jeton]))`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ModifierProfilTest::creerProprietaire() → TestCase::ouvrirUneSociete()
2. Mail::assertSent(ConfirmationNouvelleAdresseMail::class, function (ConfirmationNouvelleAdresseMail $mail) use ($adresse, &$lien): bool { if (! $mail->hasTo($adresse)) { return false; } $lien = $mail->lien; return true; }) ⟵ ModifierProfilTest::jetonEnvoyeA()
3. ->assertSeeText(ConfirmerNouvelleAdresseAction::MESSAGE_ADRESSE_INUTILISABLE)
4. $this->assertSame(['jeanne@example.test', null], [$proprietaire->email, $proprietaire->nouvelle_adresse])
5. $this->assertEquals($verifieeLe, $proprietaire->email_verified_at)
6. $this->assertNull(ConfirmerNouvelleAdresseAction::compteEnAttente($jeton))
7. $this->assertSame([], $this->entreesDAudit($proprietaire->societe, ActionAuditee::AdresseDeConnexionChangee))
8. Mail::assertNotSent(AdresseChangeeMail::class)
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_nouvelle_adresse_au_dela_du_debit_des_e_mails_est_refusee_sans_rien_changer`

- **Ligne** : 199
- **Sort** : adapter
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : aides : `creerProprietaire()`, `administrateurPretAReprendre()`, `magasinDe()` ; horloge : `$this->travelTo(self::aParis('2026-10-15 10:00:00'))` ; comptes : `$this->actingAs($proprietaire)` ; constantes lues : `MOT_DE_PASSE_DU_PROPRIETAIRE`.
- **Geste** : `$this->creerProprietaire()` ; `app(DemanderLaTransmissionDeLaProprieteAction::class)` ; `->handle($proprietaire, $administrateur, self::MOT_DE_PASSE_DU_PROPRIETAIRE)` ; `Livewire::test(ModifierProfil::class)` ; `->fillForm([ 'name' => 'Jeanne Martin', 'email' => 'jeanne.martin@example.test', 'mot_de_passe_actuel' => self::MOT_DE_PASSE_DU_PROPRIETAIRE, ])` ; `->call('save')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ModifierProfilTest::creerProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertHasErrors(['data.email'])
3. $this->assertSame(['Trop d\'e-mails envoyés en une heure : réessayez dans 60 minute(s).'], $page->errors()->get('data.email'))
4. $this->assertSame(DebitDesEmails::PAR_HEURE_ET_PAR_PERSONNE, $envoyes)
5. $this->assertSame('Jeanne Dupont', $proprietaire->name)
6. $this->assertSame([$adresse, null], [$proprietaire->email, $proprietaire->nouvelle_adresse])
7. Mail::assertNotSent(ConfirmationNouvelleAdresseMail::class)
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_lien_de_confirmation_qui_ne_part_pas_n_annonce_aucune_adresse_en_attente`

- **Ligne** : 235
- **Sort** : adapter
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : aides : `creerProprietaire()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($proprietaire)` ; constantes lues : `MOT_DE_PASSE_DU_PROPRIETAIRE`.
- **Geste** : `$this->creerProprietaire()` ; `Livewire::test(ModifierProfil::class)` ; `->fillForm([ 'email' => 'jeanne.martin@example.test', 'mot_de_passe_actuel' => self::MOT_DE_PASSE_DU_PROPRIETAIRE, ])` ; `->call('save')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ModifierProfilTest::creerProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertHasErrors(['data.email'])
3. ->assertDontSee('Nouvelle adresse en attente')
4. $this->assertSame(['L\'e-mail qui confirme votre nouvelle adresse n\'est pas parti : le serveur d\'envoi ne répond pas. Votre adresse ne change pas : réessayez dans quelques minutes.'], $page->errors()->get('data.email'))
5. $this->assertSame([null, null, null], [$proprietaire->nouvelle_adresse, $proprietaire->nouvelle_adresse_jeton_hache, $proprietaire->nouvelle_adresse_expire_le])
6. $this->assertSame(['jeanne@example.test', null], [$proprietaire->email, $proprietaire->nouvelle_adresse])
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_changer_son_nom_et_son_adresse_sans_le_mot_de_passe_actuel_est_refuse`

- **Ligne** : 268
- **Sort** : adapter
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : aides : `creerVendeur()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($vendeur)`.
- **Geste** : `$this->creerVendeur()` ; `Livewire::test(ModifierProfil::class)` ; `->fillForm([ 'name' => 'Paul Martin', 'email' => 'paul.martin@example.test', ])` ; `->call('save')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ModifierProfilTest::creerVendeur() → TestCase::ouvrirUneSociete()
2. ->assertHasFormErrors(['mot_de_passe_actuel' => 'Saisissez votre mot de passe actuel.'])
3. $this->assertSame('Paul', $vendeur->name)
4. $this->assertSame('paul@example.test', $vendeur->email)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_adresse_deja_prise_est_refusee`

- **Ligne** : 305
- **Sort** : adapter
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : préparation : DataProvider ; fabriques : `User` ; aides : `creerProprietaire()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($proprietaire)` ; constantes lues : `MOT_DE_PASSE_DU_PROPRIETAIRE`.
- **Geste** : `$this->creerProprietaire()` ; `Livewire::test(ModifierProfil::class)` ; `->fillForm([ 'email' => 'prise@example.test', 'mot_de_passe_actuel' => self::MOT_DE_PASSE_DU_PROPRIETAIRE, ])` ; `->call('save')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ModifierProfilTest::creerProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertHasFormErrors(['email' => 'Cette adresse e-mail ne peut pas être utilisée.'])
3. $this->assertSame(['jeanne@example.test', null], [$proprietaire->fresh()->email, $proprietaire->fresh()->nouvelle_adresse])
4. Mail::assertNothingSent()
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_adresse_deja_prise_sous_une_autre_casse_est_refusee`

- **Ligne** : 328
- **Sort** : adapter
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : fabriques : `User` ; aides : `creerProprietaire()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($proprietaire)` ; constantes lues : `MOT_DE_PASSE_DU_PROPRIETAIRE`.
- **Geste** : `$this->creerProprietaire()` ; `Livewire::test(ModifierProfil::class)` ; `->fillForm([ 'email' => ' PRISE@Example.test ', 'mot_de_passe_actuel' => self::MOT_DE_PASSE_DU_PROPRIETAIRE, ])` ; `->call('save')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ModifierProfilTest::creerProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertHasFormErrors(['email' => 'Cette adresse e-mail ne peut pas être utilisée.'])
3. $this->assertSame('jeanne@example.test', $proprietaire->fresh()->email)
4. Mail::assertNothingSent()
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_adresse_de_contact_s_enregistre_sans_confirmation_et_peut_etre_celle_d_un_autre_compte`

- **Ligne** : 353
- **Sort** : adapter
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : aides : `creerVendeur()`, `membre()`, `magasinDe()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($vendeur)`.
- **Geste** : `$this->creerVendeur()` ; `Livewire::test(ModifierProfil::class)` ; `->fillForm(['email' => $saisie, 'mot_de_passe_actuel' => self::MOT_DE_PASSE_CHOISI])` ; `->call('save')` ; `->fillForm(['email' => '', 'mot_de_passe_actuel' => self::MOT_DE_PASSE_CHOISI])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (11) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ModifierProfilTest::creerVendeur() → TestCase::ouvrirUneSociete()
2. ->assertSee('Adresse e-mail de contact (facultative)')
3. ->assertHasNoFormErrors()
4. $this->assertSame([$enregistree, null], [$vendeur->refresh()->email, $vendeur->nouvelle_adresse])
5. $this->assertFalse(Auth::validate(['login' => $enregistree, 'password' => self::MOT_DE_PASSE_CHOISI]))
6. ->assertHasNoFormErrors()
7. $this->assertNull($vendeur->refresh()->email)
8. $this->assertSame(['boutique@example.test', $adresseDuProprietaire], [$collegue->refresh()->email, $proprietaire->refresh()->email])
9. Mail::assertNothingSent()
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_identifiant_se_lit_dans_le_profil_et_ne_se_modifie_pas`

- **Ligne** : 387
- **Sort** : adapter
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : aides : `creerVendeur()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($vendeur)`.
- **Geste** : `$this->creerVendeur()` ; `$this->get('/app/profile')` ; `Livewire::test(ModifierProfil::class)` ; `->set('data.identifiant', '48210937')` ; `->fillForm(['mot_de_passe_actuel' => self::MOT_DE_PASSE_CHOISI])` ; `->call('save')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ModifierProfilTest::creerVendeur() → TestCase::ouvrirUneSociete()
2. ->assertSee('Votre identifiant de connexion')
3. ->assertSee($identifiant)
4. ->assertHasNoFormErrors()
5. $this->assertSame($identifiant, $vendeur->refresh()->identifiantDeConnexion())
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_mot_de_passe_egal_a_l_identifiant_qui_le_contient_trop_court_ou_trivial_est_refuse`

- **Ligne** : 408
- **Sort** : adapter
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : aides : `compteAuMotDePasseIdentifiant()`, `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($compte)`.
- **Geste** : `Livewire::test(ModifierProfil::class)` ; `->fillForm(['password' => (string) $motDePasse, 'passwordConfirmation' => (string) $motDePasse, 'mot_de_passe_actuel' => $identifiant])` ; `->call('save')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertHasFormErrors(['password'])
3. $this->assertContains($message, $page->errors()->get('data.password'), (string) $motDePasse)
4. $this->assertTrue($compte->refresh()->mot_de_passe_est_l_identifiant)
5. $this->assertTrue(Hash::check($identifiant, $compte->password))
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_profil_rappelle_que_le_mot_de_passe_est_encore_l_identifiant`

- **Ligne** : 437
- **Sort** : adapter
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : aides : `compteAuMotDePasseIdentifiant()`, `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($compte)`.
- **Geste** : `Livewire::test(ModifierProfil::class)` ; `->fillForm(['password' => 'mon-propre-mot', 'passwordConfirmation' => 'mon-propre-mot', 'mot_de_passe_actuel' => $identifiant])` ; `->call('save')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertSee(ModifierProfil::RAPPEL_IDENTIFIANT)
3. ->assertHasNoFormErrors()
4. $this->assertFalse($compte->refresh()->mot_de_passe_est_l_identifiant)
5. ->assertDontSee(ModifierProfil::RAPPEL_IDENTIFIANT)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_nom_vide_est_refuse`

- **Ligne** : 452
- **Sort** : adapter
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : aides : `creerVendeur()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($vendeur)`.
- **Geste** : `$this->creerVendeur()` ; `Livewire::test(ModifierProfil::class)` ; `->fillForm([ 'name' => '', 'mot_de_passe_actuel' => self::MOT_DE_PASSE_CHOISI, ])` ; `->call('save')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ModifierProfilTest::creerVendeur() → TestCase::ouvrirUneSociete()
2. ->assertHasFormErrors(['name' => 'Le champ nom est obligatoire.'])
3. $this->assertSame('Paul', $vendeur->fresh()->name)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_profil_d_un_vendeur_ne_marque_obligatoire_que_le_mot_de_passe_actuel_et_la_confirmation_d_un_nouveau_mot_de_passe`

- **Ligne** : 475
- **Sort** : adapter
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : aides : `creerVendeur()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($this->creerVendeur())`.
- **Geste** : `$this->creerVendeur()` ; `Livewire::test(ModifierProfil::class)` ; `->fillForm(['password' => 'nouveau-mot-de-passe'])`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (12) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ModifierProfilTest::creerVendeur() → TestCase::ouvrirUneSociete()
2. $this->assertMatchesRegularExpression('/'.preg_quote(e($libelle), '/').$asterisque.'/u', $html, "Le champ « {$libelle} » ne porte pas l'astérisque des champs obligatoires.") ⟵ TestCase::assertAsterisquesDesChamps()
3. $this->assertStringContainsString(e($libelle), $html, "Le champ « {$libelle} » n'est pas sur la page.") ⟵ TestCase::assertAsterisquesDesChamps()
4. $this->assertDoesNotMatchRegularExpression('/'.preg_quote(e($libelle), '/').$asterisque.'/u', $html, "Le champ facultatif « {$libelle} » porte l'astérisque des champs obligatoires.") ⟵ TestCase::assertAsterisquesDesChamps()
5. $this->assertAsterisquesDesChamps($page->html(), ['Mot de passe actuel'], ['Nouveau mot de passe'])
6. $this->assertStringNotContainsString('Confirmer le nouveau mot de passe', $page->html())
7. $this->assertMatchesRegularExpression('/'.preg_quote(e($libelle), '/').$asterisque.'/u', $html, "Le champ « {$libelle} » ne porte pas l'astérisque des champs obligatoires.") ⟵ TestCase::assertAsterisquesDesChamps()
8. $this->assertStringContainsString(e($libelle), $html, "Le champ « {$libelle} » n'est pas sur la page.") ⟵ TestCase::assertAsterisquesDesChamps()
9. $this->assertDoesNotMatchRegularExpression('/'.preg_quote(e($libelle), '/').$asterisque.'/u', $html, "Le champ facultatif « {$libelle} » porte l'astérisque des champs obligatoires.") ⟵ TestCase::assertAsterisquesDesChamps()
10. $this->assertAsterisquesDesChamps($page->html(), ['Mot de passe actuel', 'Confirmer le nouveau mot de passe'], ['Nouveau mot de passe'])
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_membre_change_son_mot_de_passe_avec_son_mot_de_passe_actuel`

- **Ligne** : 487
- **Sort** : adapter
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : aides : `creerVendeur()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($vendeur)`.
- **Geste** : `$this->creerVendeur()` ; `Livewire::test(ModifierProfil::class)` ; `->fillForm([ 'password' => 'nouveau-mot-de-passe', 'passwordConfirmation' => 'nouveau-mot-de-passe', 'mot_de_passe_actuel' => self::MOT_DE_PASSE_CHOI…` ; `->call('save')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ModifierProfilTest::creerVendeur() → TestCase::ouvrirUneSociete()
2. ->assertHasNoFormErrors()
3. $this->assertTrue(Hash::check('nouveau-mot-de-passe', $vendeur->fresh()->password))
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_changer_son_mot_de_passe_ferme_ses_autres_sessions`

- **Ligne** : 509
- **Sort** : adapter
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : aides : `creerVendeur()`, `ouvrirUneSessionAilleurs()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($vendeur)`.
- **Geste** : `$this->creerVendeur()` ; `Livewire::test(ModifierProfil::class)` ; `->fillForm([ 'password' => 'nouveau-mot-de-passe', 'passwordConfirmation' => 'nouveau-mot-de-passe', 'mot_de_passe_actuel' => self::MOT_DE_PASSE_CHOI…` ; `->call('save')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ModifierProfilTest::creerVendeur() → TestCase::ouvrirUneSociete()
2. ->assertHasNoFormErrors()
3. $this->assertDatabaseMissing('sessions', ['id' => $ailleurs])
4. $this->assertNotSame('jeton-de-l-autre-appareil', $vendeur->refresh()->getRememberToken())
5. $this->assertAuthenticatedAs($vendeur)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_changer_son_mot_de_passe_sans_le_mot_de_passe_actuel_est_refuse`

- **Ligne** : 529
- **Sort** : adapter
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : aides : `creerVendeur()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($vendeur)`.
- **Geste** : `$this->creerVendeur()` ; `Livewire::test(ModifierProfil::class)` ; `->fillForm([ 'password' => 'nouveau-mot-de-passe', 'passwordConfirmation' => 'nouveau-mot-de-passe', ])` ; `->call('save')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ModifierProfilTest::creerVendeur() → TestCase::ouvrirUneSociete()
2. ->assertHasFormErrors(['mot_de_passe_actuel' => 'Saisissez votre mot de passe actuel.'])
3. $this->assertTrue(Hash::check(self::MOT_DE_PASSE_CHOISI, $vendeur->fresh()->password))
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_enregistrer_sans_nouveau_mot_de_passe_garde_l_ancien`

- **Ligne** : 549
- **Sort** : adapter
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : aides : `creerVendeur()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($vendeur)`.
- **Geste** : `$this->creerVendeur()` ; `Livewire::test(ModifierProfil::class)` ; `->fillForm(['mot_de_passe_actuel' => self::MOT_DE_PASSE_CHOISI])` ; `->call('save')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ModifierProfilTest::creerVendeur() → TestCase::ouvrirUneSociete()
2. ->assertHasNoFormErrors()
3. $this->assertTrue(Hash::check(self::MOT_DE_PASSE_CHOISI, $vendeur->fresh()->password))
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_mot_de_passe_actuel_faux_est_refuse`

- **Ligne** : 562
- **Sort** : adapter
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : aides : `creerVendeur()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($vendeur)`.
- **Geste** : `$this->creerVendeur()` ; `Livewire::test(ModifierProfil::class)` ; `->fillForm([ 'password' => 'nouveau-mot-de-passe', 'passwordConfirmation' => 'nouveau-mot-de-passe', 'mot_de_passe_actuel' => 'devine-au-hasard', ])` ; `->call('save')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ModifierProfilTest::creerVendeur() → TestCase::ouvrirUneSociete()
2. ->assertHasFormErrors(['mot_de_passe_actuel' => 'Le mot de passe actuel est incorrect.'])
3. $this->assertTrue(Hash::check(self::MOT_DE_PASSE_CHOISI, $vendeur->fresh()->password))
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
