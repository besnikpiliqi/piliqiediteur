# `tests/Feature/Societe/AdresseDeConnexionDuProprietaireTest.php`

- **Sort du fichier** : adapter
- **Module** : 2 (13)
- **Objet** : Inscription, vérification de la société et connexion du propriétaire.
- **Tests** : 13 ; **assertions** (développées dans les aides) : 141 ; sorts : adapter 8, garder 5

## `test_l_adresse_choisie_en_saisissant_le_code_n_ouvre_rien_avant_son_lien`

- **Ligne** : 87
- **Sort** : adapter
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : préparation : setUp ; aides : `inscrireUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-10-15 10:00:00'))` ; comptes : `$this->seConnecter(self::ADRESSE_CHOISIE)` ; `$this->seConnecter('personne@exemple.fr')` ; `$this->seConnecter((string) $nouveau->identifiantDeConnexion())` ; constantes lues : `ADRESSE_CHOISIE`.
- **Geste** : `$this->saisirLeCodeCommeUneAutrePersonne($societe, 'Representante@Exemple.FR')` ; `Livewire::test(DemandeDeLien::class)` ; `->fillForm(['email' => self::ADRESSE_CHOISIE])` ; `->call('request')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (14) :

~~~~~
1. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::saisirLeCodeCommeUneAutrePersonne() → TestCase::codeDuCourrier()
2. $this->assertSame([null, null, self::ADRESSE_CHOISIE, self::aParis('2026-10-16 10:00:00')->getTimestamp(), false], [$nouveau->email, $nouveau->email_verified_at, $nouveau->nouvelle_adresse, $nouveau->nouvelle_adresse_expire_le?->getTimestamp(), $nouveau->aUneAdresseDeConnexion()],)
3. $this->assertTrue($lien->premiereAdresse)
4. $this->assertStringContainsString('en étant connecté à ce compte', $lien->render())
5. $this->assertSame([Connexion::MESSAGE_ECHEC], $this->seConnecter(self::ADRESSE_CHOISIE)->errors()->get('data.login'))
6. $this->assertSame([Connexion::MESSAGE_ECHEC], $this->seConnecter('personne@exemple.fr')->errors()->get('data.login'))
7. $this->assertGuest()
8. ->assertNotified(DemandeDeLien::REPONSE)
9. Notification::assertNotSentTo($nouveau, LienPourChoisirSonMotDePasse::class)
10. $this->assertSame(0, DB::table('password_reset_tokens')->count())
11. ->assertHasNoErrors()
12. $this->assertAuthenticatedAs($nouveau)
13. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
14. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_page_du_code_montre_a_l_autre_personne_le_lien_en_attente_et_son_identifiant`

- **Ligne** : 121
- **Sort** : adapter
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : préparation : setUp ; aides : `inscrireUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `ADRESSE_CHOISIE`.
- **Geste** : `app(TenantContext::class)` ; `$this->post(route('code.saisir'), ['siren' => $societe->siren, 'code' => $code, 'email' => self::ADRESSE_CHOISIE, 'password' => self::MOT_DE_PASSE_CH…`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::codeDuCourrier()
2. $reponse->assertRedirect(TableauDeBord::getUrl(panel: 'societe', tenant: $societe))
3. $this->assertAuthenticatedAs($proprietaire)
4. $this->assertSame('Confirmez votre adresse de connexion', $avis['title'])
5. $this->assertStringContainsString(self::ADRESSE_CHOISIE, $avis['body'])
6. $this->assertStringContainsString((string) $proprietaire->identifiantDeConnexion(), $avis['body'])
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_lien_qui_ne_part_pas_a_la_saisie_du_code_laisse_la_personne_connectee_avec_son_identifiant`

- **Ligne** : 148
- **Sort** : adapter
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : préparation : setUp ; aides : `inscrireUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-10-15 10:00:00'))` ; comptes : `$this->actingAs($proprietaire)` ; constantes lues : `ADRESSE_CHOISIE`.
- **Geste** : `app(TenantContext::class)` ; `$this->post(route('code.saisir'), ['siren' => $societe->siren, 'code' => $code, 'email' => self::ADRESSE_CHOISIE, 'password' => self::MOT_DE_PASSE_CH…` ; `Livewire::test(ModifierProfil::class)` ; `->fillForm(['email' => self::ADRESSE_CHOISIE, 'mot_de_passe_actuel' => self::MOT_DE_PASSE_CHOISI])` ; `->call('save')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (17) :

~~~~~
1. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::codeDuCourrier()
2. $reponse->assertRedirect(TableauDeBord::getUrl(panel: 'societe', tenant: $societe))
3. $this->assertAuthenticatedAs($proprietaire)
4. $this->assertTrue($societe->fresh()->estValidee())
5. Exceptions::assertReported(CourrielNonParti::class)
6. $this->assertSame([null, null, null], [$proprietaire->email, $proprietaire->nouvelle_adresse, $proprietaire->nouvelle_adresse_jeton_hache])
7. $this->assertStringContainsString('Le lien de confirmation n\'a pas pu être envoyé à '.self::ADRESSE_CHOISIE, $avis['body'])
8. $this->assertStringContainsString((string) $proprietaire->identifiantDeConnexion(), $avis['body'])
9. $this->assertStringContainsString('dans votre profil', $avis['body'])
10. ->assertSee('Votre compte n\'a pas encore d\'adresse de connexion : saisissez-la ici et enregistrez')
11. ->assertDontSee('le lien envoyé à')
12. ->assertHasNoFormErrors()
13. $this->assertInstanceOf(ConfirmationNouvelleAdresseMail::class, $mail, "Aucun lien de confirmation n'est parti à {$adresse}.") ⟵ TestCase::jetonDeLAdresseEnAttente()
14. ->assertOk()
15. $this->assertSame(self::ADRESSE_CHOISIE, $proprietaire->refresh()->email)
16. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
17. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_lien_de_l_adresse_choisie_ne_se_suit_que_connecte_a_ce_compte`

- **Ligne** : 196
- **Sort** : adapter
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : préparation : setUp ; aides : `inscrireUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-10-15 10:00:00'))` ; comptes : `$this->actingAs($autreProprietaire)` ; `$this->actingAs($nouveau)` ; constantes lues : `ADRESSE_CHOISIE`.
- **Geste** : `$this->saisirLeCodeCommeUneAutrePersonne($societe, self::ADRESSE_CHOISIE)` ; `$this->get($lien)` ; `$this->post(route('profil.adresse.confirmer', ['jeton' => $jeton]))` ; `Livewire::test(DemandeDeLien::class)` ; `->fillForm(['email' => self::ADRESSE_CHOISIE])` ; `->call('request')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (24) :

~~~~~
1. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::saisirLeCodeCommeUneAutrePersonne() → TestCase::codeDuCourrier()
2. $this->assertInstanceOf(ConfirmationNouvelleAdresseMail::class, $mail, "Aucun lien de confirmation n'est parti à {$adresse}.") ⟵ TestCase::jetonDeLAdresseEnAttente()
3. ->assertOk()
4. ->assertSeeText(ConfirmerNouvelleAdresseAction::MESSAGE_CONNEXION_REQUISE)
5. ->assertSee(Filament::getPanel('app')->getLoginUrl())
6. ->assertDontSee('Confirmer mon adresse')
7. ->assertSessionHas('url.intended', $lien)
8. ->assertSeeText(ConfirmerNouvelleAdresseAction::MESSAGE_CONNEXION_REQUISE)
9. ->assertSeeText(ConfirmerNouvelleAdresseAction::MESSAGE_CONNEXION_REQUISE)
10. ->assertSeeText(ConfirmerNouvelleAdresseAction::MESSAGE_CONNEXION_REQUISE)
11. $this->assertSame([null, self::ADRESSE_CHOISIE], [$nouveau->refresh()->email, $nouveau->nouvelle_adresse])
12. $this->assertSame('autre@exemple.fr', $autreProprietaire->refresh()->email)
13. ->assertOk()
14. ->assertSee('Confirmer mon adresse')
15. ->assertOk()
16. ->assertSeeText('Votre adresse de connexion est désormais '.self::ADRESSE_CHOISIE)
17. $this->assertSame([self::ADRESSE_CHOISIE, self::aParis('2026-10-15 10:00:00')->getTimestamp(), null, true], [$nouveau->email, $nouveau->email_verified_at?->getTimestamp(), $nouveau->nouvelle_adresse, $nouveau->aUneAdresseDeConnexion()])
18. Mail::assertNotSent(AdresseChangeeMail::class)
19. $this->assertSame(['compte' => ['id' => $nouveau->id, 'nom' => $nouveau->name]], $entree->nouvelles_valeurs)
20. $this->assertTrue(Auth::validate(['login' => self::ADRESSE_CHOISIE, 'password' => self::MOT_DE_PASSE_CHOISI]))
21. ->assertNotified(DemandeDeLien::REPONSE)
22. Notification::assertSentTo($nouveau, LienPourChoisirSonMotDePasse::class)
23. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
24. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_adresse_prise_par_un_autre_proprietaire_avant_la_confirmation_est_refusee`

- **Ligne** : 242
- **Sort** : garder
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : préparation : setUp ; aides : `inscrireUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($nouveau)` ; constantes lues : `ADRESSE_CHOISIE`.
- **Geste** : `$this->saisirLeCodeCommeUneAutrePersonne($societe, self::ADRESSE_CHOISIE)`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (9) :

~~~~~
1. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::saisirLeCodeCommeUneAutrePersonne() → TestCase::codeDuCourrier()
2. $this->assertInstanceOf(ConfirmationNouvelleAdresseMail::class, $mail, "Aucun lien de confirmation n'est parti à {$adresse}.") ⟵ TestCase::jetonDeLAdresseEnAttente()
3. ->assertSeeText(ConfirmerNouvelleAdresseAction::MESSAGE_ADRESSE_INUTILISABLE)
4. $this->assertSame([null, null], [$nouveau->email, $nouveau->nouvelle_adresse])
5. $this->assertNull(ConfirmerNouvelleAdresseAction::compteEnAttente($jeton))
6. $this->assertSame(self::ADRESSE_CHOISIE, $autre->proprietaire()->sole()->email)
7. $this->assertSame([], $this->entreesDAudit($societe, ActionAuditee::AdresseDeConnexionChangee))
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_lien_expire_se_redemande_depuis_le_profil`

- **Ligne** : 264
- **Sort** : adapter
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : préparation : setUp ; aides : `inscrireUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-10-15 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-16 10:01:00'))` ; comptes : `$this->actingAs($nouveau)` ; constantes lues : `ADRESSE_CHOISIE`.
- **Geste** : `$this->saisirLeCodeCommeUneAutrePersonne($societe, self::ADRESSE_CHOISIE)` ; `Livewire::test(ModifierProfil::class)` ; `->fillForm(['email' => self::ADRESSE_CHOISIE, 'mot_de_passe_actuel' => self::MOT_DE_PASSE_CHOISI])` ; `->call('save')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (13) :

~~~~~
1. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::saisirLeCodeCommeUneAutrePersonne() → TestCase::codeDuCourrier()
2. $this->assertInstanceOf(ConfirmationNouvelleAdresseMail::class, $mail, "Aucun lien de confirmation n'est parti à {$adresse}.") ⟵ TestCase::jetonDeLAdresseEnAttente()
3. ->assertStatus(410)
4. ->assertSee('Le lien envoyé à '.self::ADRESSE_CHOISIE.' a expiré')
5. ->assertHasNoFormErrors()
6. $this->assertInstanceOf(ConfirmationNouvelleAdresseMail::class, $mail, "Aucun lien de confirmation n'est parti à {$adresse}.") ⟵ TestCase::jetonDeLAdresseEnAttente()
7. $this->assertNotSame($expire, $nouveauJeton)
8. $this->assertSame($enUtc($attendu), $obtenu === null ? null : $enUtc($obtenu), $message) ⟵ TestCase::assertMemeInstant()
9. $this->assertMemeInstant(self::aParis('2026-10-17 10:01:00'), $nouveau->refresh()->nouvelle_adresse_expire_le)
10. ->assertOk()
11. $this->assertSame(self::ADRESSE_CHOISIE, $nouveau->refresh()->email)
12. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
13. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_cloture_sans_code_retire_l_adresse_de_connexion_et_le_compte_s_ouvre_par_son_identifiant`

- **Ligne** : 297
- **Sort** : adapter
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : préparation : setUp ; aides : `inscrireUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-10-05 10:00:00'))` ; `$this->travelTo(self::aParis('2026-11-04 10:00:00'))` ; comptes : `$this->seConnecter('jeanne@exemple.fr')` ; `$this->seConnecter((string) $proprietaire->identifiantDeConnexion())`.
- **Geste** : `app(DemanderUneNouvelleAdresseAction::class)` ; `->handle($proprietaire, 'jeanne.nouvelle@exemple.fr')` ; `app(TenantContext::class)` ; `$this->artisan('app:clore-inscriptions-sans-code')` ; `Livewire::test(DemandeDeLien::class)` ; `->fillForm(['email' => 'jeanne@exemple.fr'])` ; `->call('request')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (16) :

~~~~~
1. $this->assertInstanceOf(ConfirmationNouvelleAdresseMail::class, $mail, "Aucun lien de confirmation n'est parti à {$adresse}.") ⟵ TestCase::jetonDeLAdresseEnAttente()
2. ->expectsOutput('1 inscription(s) close(s).')
3. ->assertSuccessful()
4. $this->assertSame([null, null, null, null, true, StatutCompte::Actif], [$proprietaire->email, $proprietaire->email_verified_at, $proprietaire->nouvelle_adresse, $proprietaire->nouvelle_adresse_jeton_hache, $proprietaire->estProprietaire(), $proprietaire->statut],)
5. $this->assertSame(0, DB::table('password_reset_tokens')->count())
6. $this->assertNull(ConfirmerNouvelleAdresseAction::compteEnAttente($jeton))
7. $this->assertSame(['compte' => ['id' => $proprietaire->id, 'nom' => $proprietaire->name]], $retrait->nouvelles_valeurs)
8. $this->assertStringNotContainsString('exemple.fr', (string) json_encode([$retrait->anciennes_valeurs, $retrait->nouvelles_valeurs]))
9. $this->assertStringContainsString('Votre adresse e-mail n\'est plus une adresse de connexion', $proprietaire->notifications()->sole()->data['body'])
10. $this->assertSame([Connexion::MESSAGE_ECHEC], $this->seConnecter('jeanne@exemple.fr')->errors()->get('data.login'))
11. ->assertNotified(DemandeDeLien::REPONSE)
12. Notification::assertNotSentTo($proprietaire, LienPourChoisirSonMotDePasse::class)
13. ->assertHasNoErrors()
14. $this->assertAuthenticatedAs($proprietaire)
15. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
16. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_cloture_previent_par_e_mail_l_adresse_retiree_sans_dire_l_identifiant`

- **Ligne** : 338
- **Sort** : garder
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : préparation : setUp ; aides : `inscrireUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-10-05 10:00:00'))` ; `$this->travelTo(self::aParis('2026-11-04 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `$this->artisan('app:clore-inscriptions-sans-code')`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (9) :

~~~~~
1. ->expectsOutput('1 inscription(s) close(s).')
2. ->assertSuccessful()
3. $this->assertSame('aucun code saisi dans les trente jours du dernier courrier', $avis->motif)
4. $this->assertStringContainsString('elle peut servir à une nouvelle inscription', $texte)
5. $this->assertStringContainsString(route('filament.app.auth.register'), $texte)
6. $this->assertStringContainsString('ne s\'ouvre plus qu\'avec son identifiant de connexion, que montre son profil', $texte)
7. $this->assertStringNotContainsString($identifiant, $texte)
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_e_mail_de_cloture_qui_ne_part_pas_n_empeche_pas_la_cloture`

- **Ligne** : 363
- **Sort** : garder
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : préparation : setUp ; aides : `inscrireUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-10-05 10:00:00'))` ; `$this->travelTo(self::aParis('2026-11-04 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `$this->artisan('app:clore-inscriptions-sans-code')`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (7) :

~~~~~
1. ->expectsOutput('1 inscription(s) close(s).')
2. ->assertSuccessful()
3. Exceptions::assertReported(TransportException::class)
4. $this->assertTrue($societe->fresh()->estClose())
5. $this->assertNull($proprietaire->refresh()->email)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_adresse_en_attente_ne_se_confirme_pas_dans_une_inscription_close`

- **Ligne** : 386
- **Sort** : garder
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : préparation : setUp ; aides : `inscrireUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : `$this->actingAs($proprietaire)`.
- **Geste** : `app(TenantContext::class)` ; `app(CloreLInscriptionAction::class)` ; `app(DemanderUneNouvelleAdresseAction::class)`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (5) :

~~~~~
1. ->assertSeeText(DemanderUneNouvelleAdresseAction::MESSAGE_INSCRIPTION_CLOSE)
2. $this->assertSame([null, null, null], [$proprietaire->email, $proprietaire->nouvelle_adresse, $proprietaire->nouvelle_adresse_jeton_hache])
3. $this->assertNull(ConfirmerNouvelleAdresseAction::compteEnAttente($jeton))
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_refus_de_l_editeur_retire_aussi_l_adresse_de_connexion`

- **Ligne** : 411
- **Sort** : garder
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : préparation : setUp ; aides : `inscrireUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `app(CloreLInscriptionAction::class)`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (6) :

~~~~~
1. $this->assertSame(MotifCloture::Refus, $societe->fresh()->motif_cloture)
2. $this->assertSame([null, false], [$proprietaire->refresh()->email, Auth::validate(['login' => 'jeanne@exemple.fr', 'password' => self::MOT_DE_PASSE_CHOISI])])
3. $this->assertSame(['alice'], $retrait->operateur['operateurs'])
4. Mail::assertSent(InscriptionCloseMail::class, fn (InscriptionCloseMail $mail): bool => $mail->hasTo('jeanne@exemple.fr') && $mail->motif === 'refus de l\'éditeur')
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_nouvelle_inscription_avec_l_adresse_d_une_inscription_close_reussit`

- **Ligne** : 433
- **Sort** : adapter
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : préparation : setUp ; aides : `inscrireUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `app(CloreLInscriptionAction::class)` ; `app(CreerSocieteAction::class)` ; `->handle((string) $close->siren, TypeDActivite::Commerce, 'Jeanne@Exemple.FR', self::MOT_DE_PASSE_CHOISI)`.
- **Ce qui change** :
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertTrue($nouvelle->attendSonCode())
2. $this->assertSame(['jeanne@exemple.fr', true], [$proprietaire->email, $proprietaire->aUneAdresseDeConnexion()])
3. $this->assertNotSame($ancien->id, $proprietaire->id)
4. $this->assertSame([null, true], [$ancien->refresh()->email, Auth::validate(['login' => (string) $ancien->identifiantDeConnexion(), 'password' => self::MOT_DE_PASSE_CHOISI])])
5. $this->assertTrue(Auth::validate(['login' => 'jeanne@exemple.fr', 'password' => self::MOT_DE_PASSE_CHOISI]))
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_proprietaire_d_une_inscription_close_ne_demande_plus_d_adresse_de_connexion`

- **Ligne** : 457
- **Sort** : adapter
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : préparation : setUp ; aides : `inscrireUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : `$this->actingAs($proprietaire->refresh())`.
- **Geste** : `app(TenantContext::class)` ; `app(CloreLInscriptionAction::class)` ; `Livewire::test(ModifierProfil::class)` ; `app(DemanderUneNouvelleAdresseAction::class)` ; `->handle($proprietaire, 'jeanne@exemple.fr')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. ->assertSee(DemanderUneNouvelleAdresseAction::MESSAGE_INSCRIPTION_CLOSE)
2. $this->assertThrows(fn () => app(DemanderUneNouvelleAdresseAction::class)->handle($proprietaire, 'jeanne@exemple.fr'), LogicException::class, DemanderUneNouvelleAdresseAction::MESSAGE_INSCRIPTION_CLOSE)
3. Mail::assertNotSent(ConfirmationNouvelleAdresseMail::class)
4. $this->assertSame([null, null], [$proprietaire->refresh()->email, $proprietaire->nouvelle_adresse])
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
