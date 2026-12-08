# `tests/Feature/Societe/TransfererProprieteTest.php`

- **Sort du fichier** : adapter
- **Module** : 1 (25)
- **Objet** : Société, établissements, équipe, comptes et journal d'audit.
- **Tests** : 25 ; **assertions** (développées dans les aides) : 259 ; sorts : adapter 25

## `test_le_proprietaire_transmet_la_propriete_a_un_administrateur_par_un_lien_sans_preuve_de_qualite`

- **Ligne** : 96
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/TransmettreLaProprieteTest` · `test_propriete_d_un_cabinet_transmise_a_un_membre_du_cabinet`
- **Données de départ** : aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `proprietaireDe()`, `administrateurPretAReprendre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `MOT_DE_PASSE_DU_PROPRIETAIRE`.
- **Geste** : `Livewire::test(FicheDuMembre::class, ['record' => $administrateur->getRouteKey()])` ; `->mountAction('transmettreLaPropriete')` ; `->callAction('transmettreLaPropriete', ['mot_de_passe' => self::MOT_DE_PASSE_DU_PROPRIETAIRE])` ; `$this->accepter($administrateur, $this->jetonDuDernierLienDeTransmission())`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A6 : le propriétaire vend là où il a coché « Je vends moi-même ici », le refus reste ailleurs (`comptes-et-equipe.md`).
  - A10 : le texte vérifié devient le message du catalogue de la maquette, celui de l'entrée du cahier (`messages-fr.json`).
- **Assertions** (18) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertSee('Il deviendra alors le propriétaire de la société, avec tous les droits sauf celui de vendre ; vous en deviendrez administrateur de tous les magasins, avec toutes les autorisations de magasin sauf celles de la vente')
3. ->assertActionVisible('transmettreLaPropriete')
4. ->assertHasNoActionErrors()
5. ->assertNotified('Un lien a été envoyé à l\'adresse de cet administrateur : la propriété ne passera que quand il l\'aura suivi.')
6. ->assertHasNoFormErrors() ⟵ TransfererProprieteTest::accepter()
7. ->assertNotified('Vous êtes désormais le propriétaire de la société.') ⟵ TransfererProprieteTest::accepter()
8. $this->assertSame(RoleSociete::Proprietaire, $administrateur->refresh()->role_societe)
9. $this->assertSame(RoleSociete::Administrateur, $proprietaire->refresh()->role_societe)
10. $this->assertTrue($this->proprietaireDe($magasin)->is($administrateur))
11. $this->assertSame(RoleSociete::Proprietaire->value, $siens['apres']['role_societe'], $chacun->nom)
12. $this->assertSame(RoleSociete::Administrateur->value, $anciens['apres']['role_societe'], $chacun->nom)
13. $this->assertSame(RoleSociete::Proprietaire->value, $entree->nouvelles_valeurs['droits'][$administrateur->id]['role_societe'])
14. $this->assertSame(RoleSociete::Administrateur->value, $entree->nouvelles_valeurs['droits'][$proprietaire->id]['role_societe'])
15. Notification::assertSentTo($administrateur, AvisDeLEquipe::class, fn (AvisDeLEquipe $avis): bool => $avis->titre === 'Vous êtes propriétaire' && str_contains($avis->texte, 'vous avez désormais tous les droits dans la société et dans chacun de ses magasins, sauf celui de vendre : le propriétaire supervise et contrôle.'))
16. Notification::assertSentTo($proprietaire, AvisDeLEquipe::class, fn (AvisDeLEquipe $avis): bool => $avis->titre === 'Propriété transmise' && str_contains($avis->texte, 'vous en êtes désormais administrateur de tous les magasins, avec toutes les autorisations de magasin sauf celles de la vente, que le nouveau propriétaire peut vous cocher, et toutes celles de la société.'))
17. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
18. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_transmission_ne_prend_effet_qu_au_lien_suivi_par_l_administrateur_connecte_a_son_compte`

- **Ligne** : 140
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/TransmettreLaProprieteTest` · `test_transmission_par_un_lien_de_24_heures`
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()`, `administrateurPretAReprendre()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($administrateur)`.
- **Geste** : `$this->demanderLaTransmission($proprietaire, $administrateur)` ; `$this->get(route('filament.societe.transmission', ['jeton' => $jeton]))` ; `Livewire::test(AccepterLaTransmission::class, ['jeton' => $jeton])` ; `->fillForm(['mot_de_passe' => 'pas-le-bon'])` ; `->call('accepter')` ; `->fillForm(['mot_de_passe' => self::MOT_DE_PASSE_CHOISI])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A6 : le propriétaire vend là où il a coché « Je vends moi-même ici », le refus reste ailleurs (`comptes-et-equipe.md`).
  - A10 : le texte vérifié devient le message du catalogue de la maquette, celui de l'entrée du cahier (`messages-fr.json`).
- **Assertions** (16) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertTrue($this->proprietaireDe($magasin)->is($proprietaire))
3. $this->assertSame([RoleSociete::Administrateur, []], [$administrateur->refresh()->role_societe, $this->entreesDAudit($magasin->societe, ActionAuditee::ProprieteTransferee)])
4. Mail::assertSent(TransmissionDeLaProprieteMail::class, fn (TransmissionDeLaProprieteMail $courriel): bool => $courriel->hasTo('repreneur@example.test') && $courriel->lien !== null)
5. ->assertRedirect()
6. $this->assertGuest()
7. ->assertOk()
8. ->assertSee('En confirmant, vous devenez le propriétaire de la société : vous aurez tous les droits dans la société et dans chacun de ses magasins, sauf celui de vendre, et votre adresse')
9. ->assertNotified(MotDePasseRedemande::MESSAGE)
10. $this->assertTrue($this->proprietaireDe($magasin)->is($proprietaire))
11. ->assertHasNoFormErrors()
12. ->assertRedirect()
13. $this->assertTrue($this->proprietaireDe($magasin)->is($administrateur))
14. $this->assertSame(['repreneur@example.test', true], [$administrateur->refresh()->email, $administrateur->email_verified_at !== null])
15. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
16. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_lien_de_transmission_expire_annule_deja_suivi_ou_ouvert_par_un_autre_compte_ne_change_rien`

- **Ligne** : 178
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/TransmettreLaProprieteTest` · `test_transmission_par_un_lien_de_24_heures`
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()`, `administrateurPretAReprendre()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; `$this->travel(TransmissionPropriete::DUREE_DE_VALIDITE_EN_HEURES + 1)` ; comptes : `$this->actingAs($autreAdministrateur)`.
- **Geste** : `$this->demanderLaTransmission($proprietaire, $administrateur)` ; `app(AccepterLaTransmissionDeLaProprieteAction::class)` ; `->handle($autreAdministrateur, $jeton, self::MOT_DE_PASSE_CHOISI)` ; `->handle($administrateur, $jeton, self::MOT_DE_PASSE_CHOISI)` ; `app(AnnulerLaTransmissionDeLaProprieteAction::class)` ; `->handle($proprietaire, $administrateur)` ; `->handle($administrateur->refresh(), $jeton, self::MOT_DE_PASSE_CHOISI)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (13) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertOk()
3. ->assertSee(AccepterLaTransmissionDeLaProprieteAction::MESSAGE_LIEN)
4. $this->assertThrows(fn () => app(AccepterLaTransmissionDeLaProprieteAction::class)->handle($autreAdministrateur, $jeton, self::MOT_DE_PASSE_CHOISI), LogicException::class, AccepterLaTransmissionDeLaProprieteAction::MESSAGE_LIEN)
5. $this->assertThrows(fn () => app(AccepterLaTransmissionDeLaProprieteAction::class)->handle($administrateur, $jeton, self::MOT_DE_PASSE_CHOISI), LogicException::class, AccepterLaTransmissionDeLaProprieteAction::MESSAGE_LIEN)
6. $this->assertThrows(fn () => app(AccepterLaTransmissionDeLaProprieteAction::class)->handle($administrateur, $jeton, self::MOT_DE_PASSE_CHOISI), LogicException::class, AccepterLaTransmissionDeLaProprieteAction::MESSAGE_LIEN)
7. $this->assertTrue($this->proprietaireDe($magasin)->is($proprietaire))
8. $this->assertCount(1, $this->entreesDAudit($magasin->societe, ActionAuditee::TransmissionAnnulee))
9. $this->assertThrows(fn () => app(AccepterLaTransmissionDeLaProprieteAction::class)->handle($administrateur->refresh(), $jeton, self::MOT_DE_PASSE_CHOISI), LogicException::class, AccepterLaTransmissionDeLaProprieteAction::MESSAGE_LIEN)
10. $this->assertTrue($this->proprietaireDe($magasin)->is($administrateur))
11. $this->assertCount(1, $this->entreesDAudit($magasin->societe, ActionAuditee::ProprieteTransferee))
12. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
13. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_transmission_demandee_ne_s_accepte_plus_dans_une_societe_revoquee`

- **Ligne** : 211
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/TransmettreLaProprieteTest` · `test_transmission_par_un_lien_de_24_heures`
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()`, `administrateurPretAReprendre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->demanderLaTransmission($proprietaire, $administrateur)` ; `app(AccepterLaTransmissionDeLaProprieteAction::class)` ; `->handle($administrateur, $jeton, self::MOT_DE_PASSE_CHOISI)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => app(AccepterLaTransmissionDeLaProprieteAction::class)->handle($administrateur, $jeton, self::MOT_DE_PASSE_CHOISI), LogicException::class, AccepterLaTransmissionDeLaProprieteAction::MESSAGE_LIEN)
3. $this->assertTrue($this->proprietaireDe($magasin)->is($proprietaire))
4. $this->assertSame([RoleSociete::Administrateur, RoleSociete::Proprietaire], [$administrateur->refresh()->role_societe, $proprietaire->refresh()->role_societe])
5. $this->assertNull(TransmissionPropriete::query()->where('destinataire_id', $administrateur->id)->sole()->acceptee_le)
6. $this->assertSame([], $this->entreesDAudit($magasin->societe, ActionAuditee::ProprieteTransferee))
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_transmission_demandee_avant_la_cloture_de_l_inscription_ne_s_accepte_plus_apres`

- **Ligne** : 235
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/TransmettreLaProprieteTest` · `test_transmission_par_un_lien_de_24_heures`
- **Données de départ** : aides : `inscrireUneSociete()`, `creerLeMagasinDuSiege()`, `administrateurPretAReprendre()` ; horloge : `$this->travelTo(self::aParis('2026-10-05 10:00:00'))` ; `$this->travelTo(self::aParis('2026-11-04 09:00:00'))` ; `$this->travelTo(self::aParis('2026-11-04 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->creerLeMagasinDuSiege($societe)` ; `$this->demanderLaTransmission($proprietaire, $administrateur, self::MOT_DE_PASSE_CHOISI)` ; `app(TenantContext::class)` ; `$this->artisan('app:clore-inscriptions-sans-code')` ; `app(AccepterLaTransmissionDeLaProprieteAction::class)` ; `->handle($administrateur->refresh(), $jeton, self::MOT_DE_PASSE_CHOISI)` ; `app(CreerSocieteAction::class)` ; `->handle((string) $societe->siren, TypeDActivite::Commerce, 'admin@exemple.fr', self::MOT_DE_PASSE_CHOISI)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (13) :

~~~~~
1. ->expectsOutput('1 inscription(s) close(s).')
2. ->assertSuccessful()
3. $this->assertNotNull(app(TenantContext::class)->runAsSociete($societe, fn () => TransmissionPropriete::query()->where('destinataire_id', $administrateur->id)->sole()->annulee_le))
4. $this->assertSame([null, ['destinataire' => ['id' => $administrateur->id, 'nom' => $administrateur->name]]], [$annulation->auteur_id, $annulation->nouvelles_valeurs])
5. Notification::assertSentTo($administrateur, AvisDeLEquipe::class, fn (AvisDeLEquipe $avis): bool => $avis->titre === 'Transmission de la propriété annulée' && str_contains($avis->texte, 'est close'))
6. $this->assertThrows(fn () => app(AccepterLaTransmissionDeLaProprieteAction::class)->handle($administrateur->refresh(), $jeton, self::MOT_DE_PASSE_CHOISI), LogicException::class, AccepterLaTransmissionDeLaProprieteAction::MESSAGE_LIEN)
7. $this->assertSame([RoleSociete::Proprietaire, null], [$proprietaire->refresh()->role_societe, $proprietaire->email])
8. $this->assertSame(RoleSociete::Administrateur, $administrateur->refresh()->role_societe)
9. $this->assertSame([], $this->entreesDAudit($societe, ActionAuditee::ProprieteTransferee))
10. $this->assertFalse(Auth::validate(['login' => 'admin@exemple.fr', 'password' => self::MOT_DE_PASSE_CHOISI]))
11. $this->assertSame('admin@exemple.fr', $nouvelle->proprietaire()->sole()->email)
12. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
13. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_propriete_d_une_inscription_close_ne_se_transmet_plus`

- **Ligne** : 270
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/TransmettreLaProprieteTest` · `test_propriete_d_un_cabinet_transmise_a_un_membre_du_cabinet`
- **Données de départ** : aides : `inscrireUneSociete()`, `creerLeMagasinDuSiege()`, `administrateurPretAReprendre()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->creerLeMagasinDuSiege($societe)` ; `app(TenantContext::class)` ; `app(CloreLInscriptionAction::class)` ; `Livewire::test(FicheDuMembre::class, ['record' => $administrateur->getRouteKey()])` ; `app(DemanderLaTransmissionDeLaProprieteAction::class)` ; `->handle($proprietaire, $administrateur, self::MOT_DE_PASSE_CHOISI)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. ->assertActionHidden('transmettreLaPropriete')
2. $this->assertThrows(fn () => app(DemanderLaTransmissionDeLaProprieteAction::class)->handle($proprietaire, $administrateur, self::MOT_DE_PASSE_CHOISI), LogicException::class, DemanderLaTransmissionDeLaProprieteAction::MESSAGE_INSCRIPTION_CLOSE)
3. $this->assertSame(0, app(TenantContext::class)->runAsSociete($societe, fn (): int => TransmissionPropriete::query()->count()))
4. Mail::assertNotSent(TransmissionDeLaProprieteMail::class)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_transmission_exige_un_administrateur_actif_qui_a_renseigne_lui_meme_son_adresse`

- **Ligne** : 294
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/TransmettreLaProprieteTest` · `test_propriete_d_un_cabinet_transmise_a_un_membre_du_cabinet`
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()`, `administrateurPretAReprendre()`, `administrateur()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `MOT_DE_PASSE_DU_PROPRIETAIRE`.
- **Geste** : `app(ChangerStatutCompteAction::class)` ; `app(DemanderLaTransmissionDeLaProprieteAction::class)` ; `->handle($proprietaire, $cible, self::MOT_DE_PASSE_DU_PROPRIETAIRE)` ; `$this->demanderLaTransmission($proprietaire, $administrateur)` ; `app(AccepterLaTransmissionDeLaProprieteAction::class)` ; `->handle($administrateur->refresh(), $jeton, self::MOT_DE_PASSE_CHOISI)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => app(DemanderLaTransmissionDeLaProprieteAction::class)->handle($proprietaire, $cible, self::MOT_DE_PASSE_DU_PROPRIETAIRE), $refus, $message)
3. Mail::assertNothingSent()
4. $this->assertSame(0, TransmissionPropriete::query()->count())
5. $this->assertThrows(fn () => app(AccepterLaTransmissionDeLaProprieteAction::class)->handle($administrateur->refresh(), $jeton, self::MOT_DE_PASSE_CHOISI), LogicException::class, DemanderLaTransmissionDeLaProprieteAction::MESSAGE_ADRESSE)
6. $this->assertThrows(fn () => app(AccepterLaTransmissionDeLaProprieteAction::class)->handle($administrateur->refresh(), $jeton, self::MOT_DE_PASSE_CHOISI), AuthorizationException::class, DemanderLaTransmissionDeLaProprieteAction::MESSAGE_ADMINISTRATEUR)
7. $this->assertTrue($this->proprietaireDe($magasin)->is($proprietaire))
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_transmission_exige_un_administrateur_qui_a_choisi_son_mot_de_passe`

- **Ligne** : 329
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/TransmettreLaProprieteTest` · `test_jamais_avec_un_mot_de_passe_egal_a_l_identifiant`
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()`, `administrateurPretAReprendre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `MOT_DE_PASSE_DU_PROPRIETAIRE`.
- **Geste** : `app(TenantContext::class)` ; `app(CreerAdministrateurAction::class)` ; `->handle($proprietaire, $magasin->societe, ['name' => 'Alix'], null, PermissionRegistry::modeleDeLAdministrateur(TypeDActivite::Commerce), Autorisati…` ; `app(DemanderLaTransmissionDeLaProprieteAction::class)` ; `->handle($proprietaire, $auMotDePasseIdentifiant->refresh(), self::MOT_DE_PASSE_DU_PROPRIETAIRE)` ; `$this->demanderLaTransmission($proprietaire, $administrateur)` ; `app(AccepterLaTransmissionDeLaProprieteAction::class)` ; `->handle($administrateur->refresh(), $jeton, $identifiant)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => app(DemanderLaTransmissionDeLaProprieteAction::class)->handle($proprietaire, $auMotDePasseIdentifiant->refresh(), self::MOT_DE_PASSE_DU_PROPRIETAIRE), LogicException::class, DemanderLaTransmissionDeLaProprieteAction::MESSAGE_MOT_DE_PASSE)
3. Mail::assertNothingSent()
4. $this->assertThrows(fn () => app(AccepterLaTransmissionDeLaProprieteAction::class)->handle($administrateur->refresh(), $jeton, $identifiant), LogicException::class, DemanderLaTransmissionDeLaProprieteAction::MESSAGE_MOT_DE_PASSE)
5. $this->assertTrue($this->proprietaireDe($magasin)->is($proprietaire))
6. $this->assertSame(RoleSociete::Administrateur, $administrateur->refresh()->role_societe)
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_transmission_refuse_l_adresse_du_proprietaire_actuel`

- **Ligne** : 355
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/TransmettreLaProprieteTest` · `test_un_seul_proprietaire_apres_la_transmission`
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()`, `administrateurPretAReprendre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `MOT_DE_PASSE_DU_PROPRIETAIRE`.
- **Geste** : `app(DemanderLaTransmissionDeLaProprieteAction::class)` ; `->handle($proprietaire, $administrateur, self::MOT_DE_PASSE_DU_PROPRIETAIRE)` ; `$this->demanderLaTransmission($proprietaire, $administrateur->refresh())` ; `app(AccepterLaTransmissionDeLaProprieteAction::class)` ; `->handle($administrateur->refresh(), $jeton, self::MOT_DE_PASSE_CHOISI)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => app(DemanderLaTransmissionDeLaProprieteAction::class)->handle($proprietaire, $administrateur, self::MOT_DE_PASSE_DU_PROPRIETAIRE), LogicException::class, DemanderLaTransmissionDeLaProprieteAction::MESSAGE_ADRESSE_DU_PROPRIETAIRE)
3. Mail::assertNothingSent()
4. $this->assertThrows(fn () => app(AccepterLaTransmissionDeLaProprieteAction::class)->handle($administrateur->refresh(), $jeton, self::MOT_DE_PASSE_CHOISI), LogicException::class, DemanderLaTransmissionDeLaProprieteAction::MESSAGE_ADRESSE_DU_PROPRIETAIRE)
5. $this->assertTrue($this->proprietaireDe($magasin)->is($proprietaire))
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_adresse_deja_utilisee_par_un_autre_proprietaire_ne_devient_pas_une_adresse_de_connexion_et_l_ecran_du_proprietaire_ne_le_revele_pas`

- **Ligne** : 381
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/TransmettreLaProprieteTest` · `test_propriete_d_un_cabinet_transmise_a_un_membre_du_cabinet`
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()`, `administrateurPretAReprendre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `MOT_DE_PASSE_DU_PROPRIETAIRE`.
- **Geste** : `Livewire::test(FicheDuMembre::class, ['record' => $administrateur->getRouteKey()])` ; `->callAction('transmettreLaPropriete', ['mot_de_passe' => self::MOT_DE_PASSE_DU_PROPRIETAIRE])` ; `$this->demanderLaTransmission($proprietaire, $administrateur->refresh())` ; `app(AccepterLaTransmissionDeLaProprieteAction::class)` ; `->handle($administrateur->refresh(), $jeton, self::MOT_DE_PASSE_CHOISI)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A10 : le texte vérifié devient le message du catalogue de la maquette, celui de l'entrée du cahier (`messages-fr.json`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
3. ->assertNotified('Un lien a été envoyé à l\'adresse de cet administrateur : la propriété ne passera que quand il l\'aura suivi.')
4. Mail::assertSent(TransmissionDeLaProprieteMail::class, fn (TransmissionDeLaProprieteMail $courriel): bool => $courriel->hasTo($proprietaireAilleurs->email) && $courriel->lien === null)
5. $this->assertThrows(fn () => app(AccepterLaTransmissionDeLaProprieteAction::class)->handle($administrateur->refresh(), $jeton, self::MOT_DE_PASSE_CHOISI), LogicException::class, AccepterLaTransmissionDeLaProprieteAction::MESSAGE_ADRESSE_PRISE)
6. $this->assertTrue($this->proprietaireDe($magasin)->is($proprietaire))
7. $this->assertSame(1, User::query()->where('role_societe', RoleSociete::Proprietaire->value)->where('email', 'repreneur@example.test')->count())
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_ancien_proprietaire_garde_son_identifiant_perd_le_rappel_et_ne_se_connecte_plus_par_son_adresse`

- **Ligne** : 412
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/TransmettreLaProprieteTest` · `test_un_seul_proprietaire_apres_la_transmission`
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()`, `ouvrirUneSessionAilleurs()`, `administrateurPretAReprendre()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->seConnecter($ancien->email, self::MOT_DE_PASSE_DU_PROPRIETAIRE)` ; `$this->seConnecter($identifiant, self::MOT_DE_PASSE_DU_PROPRIETAIRE)` ; constantes lues : `MOT_DE_PASSE_DU_PROPRIETAIRE`.
- **Geste** : `DB::table('password_reset_tokens')` ; `$this->transmettre($proprietaire, $administrateur)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (15) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame($identifiant, $ancien->identifiantDeConnexion())
3. $this->assertNull($ancien->email_verified_at)
4. $this->assertSame(0, DB::table('sessions')->where('user_id', $compte->getKey())->count(), 'Une session de ce compte reste ouverte.') ⟵ TestCase::assertSessionsFermees()
5. $this->assertNotSame('jeton-de-l-autre-appareil', $compte->refresh()->getRememberToken(), 'Le « se souvenir de moi » de ce compte vaut toujours.') ⟵ TestCase::assertSessionsFermees()
6. $this->assertSessionsFermees($ancien)
7. $this->assertNull(auth()->getProvider()->retrieveByToken($ancien->id, 'jeton-de-rappel-de-l-ancien-proprietaire'))
8. $this->assertNull(auth()->getProvider()->retrieveByToken($ancien->id, (string) $ancien->remember_token))
9. $this->assertSame(0, DB::table('password_reset_tokens')->where('email', $ancien->email)->count())
10. ->assertHasErrors(['data.login'])
11. $this->assertGuest()
12. ->assertHasNoErrors()
13. $this->assertAuthenticatedAs($ancien)
14. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
15. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_nouveau_proprietaire_se_connecte_par_son_adresse_ou_son_identifiant`

- **Ligne** : 437
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/TransmettreLaProprieteTest` · `test_jamais_avec_un_mot_de_passe_egal_a_l_identifiant`
- **Données de départ** : aides : `ouvrirUneSociete()`, `administrateurPretAReprendre()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->seConnecter('repreneur@example.test', self::MOT_DE_PASSE_CHOISI)` ; `$this->seConnecter($identifiant, self::MOT_DE_PASSE_CHOISI)`.
- **Geste** : `$this->transmettre($this->proprietaireDe($magasin), $administrateur)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertHasErrors(['data.login'])
3. $this->assertGuest()
4. ->assertHasNoErrors()
5. $this->assertAuthenticatedAs($administrateur->refresh())
6. ->assertHasNoErrors()
7. $this->assertAuthenticatedAs($administrateur)
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_demande_de_transmission_repetee_ne_renvoie_pas_de_second_lien`

- **Ligne** : 459
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/TransmettreLaProprieteTest` · `test_transmission_par_un_lien_de_24_heures`
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()`, `administrateurPretAReprendre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `MOT_DE_PASSE_DU_PROPRIETAIRE`.
- **Geste** : `app(DemanderLaTransmissionDeLaProprieteAction::class)` ; `->handle($proprietaire, $administrateur, self::MOT_DE_PASSE_DU_PROPRIETAIRE)` ; `app(AccepterLaTransmissionDeLaProprieteAction::class)` ; `->handle($administrateur, $this->jetonDuDernierLienDeTransmission(), self::MOT_DE_PASSE_CHOISI)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertTrue($premiere->is($seconde))
3. Mail::assertSentCount(1)
4. $this->assertSame(1, TransmissionPropriete::query()->count())
5. $this->assertCount(1, $this->entreesDAudit($magasin->societe, ActionAuditee::TransmissionDemandee))
6. $this->assertTrue($this->proprietaireDe($magasin)->is($administrateur))
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_renvoyer_le_lien_rend_le_premier_inutilisable`

- **Ligne** : 481
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/TransmettreLaProprieteTest` · `test_transmission_par_un_lien_de_24_heures`
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()`, `administrateurPretAReprendre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->demanderLaTransmission($proprietaire, $administrateur)` ; `Livewire::test(FicheDuMembre::class, ['record' => $administrateur->getRouteKey()])` ; `->callAction('renvoyerLeLienDeTransmission')` ; `app(AccepterLaTransmissionDeLaProprieteAction::class)` ; `->handle($administrateur, $premier, self::MOT_DE_PASSE_CHOISI)` ; `->handle($administrateur, $nouveau, self::MOT_DE_PASSE_CHOISI)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertActionHidden('transmettreLaPropriete')
3. ->assertHasNoActionErrors()
4. $this->assertNotSame($premier, $nouveau)
5. $this->assertSame([false, true], array_map(fn ($entree): bool => $entree->nouvelles_valeurs['lien_renvoye'], $this->entreesDAudit($magasin->societe, ActionAuditee::TransmissionDemandee)))
6. $this->assertThrows(fn () => app(AccepterLaTransmissionDeLaProprieteAction::class)->handle($administrateur, $premier, self::MOT_DE_PASSE_CHOISI), LogicException::class, AccepterLaTransmissionDeLaProprieteAction::MESSAGE_LIEN)
7. $this->assertTrue($this->proprietaireDe($magasin)->is($administrateur))
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_demande_pour_un_autre_administrateur_annule_la_precedente`

- **Ligne** : 506
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/TransmettreLaProprieteTest` · `test_propriete_d_un_cabinet_transmise_a_un_membre_du_cabinet`
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()`, `administrateurPretAReprendre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->demanderLaTransmission($proprietaire, $premier)` ; `$this->demanderLaTransmission($proprietaire, $second)` ; `app(AccepterLaTransmissionDeLaProprieteAction::class)` ; `->handle($premier, $jetonDuPremier, self::MOT_DE_PASSE_CHOISI)` ; `->handle($second, $jetonDuSecond, self::MOT_DE_PASSE_CHOISI)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertCount(1, $this->entreesDAudit($magasin->societe, ActionAuditee::TransmissionAnnulee))
3. $this->assertThrows(fn () => app(AccepterLaTransmissionDeLaProprieteAction::class)->handle($premier, $jetonDuPremier, self::MOT_DE_PASSE_CHOISI), LogicException::class, AccepterLaTransmissionDeLaProprieteAction::MESSAGE_LIEN)
4. $this->assertTrue($this->proprietaireDe($magasin)->is($second))
5. $this->assertSame(RoleSociete::Administrateur, $premier->refresh()->role_societe)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_mot_de_passe_est_redemande`

- **Ligne** : 527
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/TransmettreLaProprieteTest` · `test_jamais_avec_un_mot_de_passe_egal_a_l_identifiant`
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()`, `administrateurPretAReprendre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(FicheDuMembre::class, ['record' => $administrateur->getRouteKey()])` ; `->callAction('transmettreLaPropriete', ['mot_de_passe' => ''])` ; `->callAction('transmettreLaPropriete', ['mot_de_passe' => 'devine-au-hasard'])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertHasActionErrors(['mot_de_passe' => 'required'])
3. ->assertNotified(MotDePasseRedemande::MESSAGE)
4. Mail::assertNothingSent()
5. $this->assertSame(0, TransmissionPropriete::query()->count())
6. $this->assertTrue($this->proprietaireDe($magasin)->is($proprietaire))
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_chaque_societe_a_exactement_un_proprietaire_actif_apres_chaque_action_et_procedure`

- **Ligne** : 552
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/TransmettreLaProprieteTest` · `test_propriete_d_un_cabinet_transmise_a_un_membre_du_cabinet`
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()`, `administrateurPretAReprendre()`, `administrateur()`, `membre()`, `ajouterUnExpertComptable()`, `ouvrirUnCabinet()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `MOT_DE_PASSE_DU_PROPRIETAIRE`.
- **Geste** : `app(DemanderLaTransmissionDeLaProprieteAction::class)` ; `->handle($proprietaire, $sansAdresse, self::MOT_DE_PASSE_DU_PROPRIETAIRE)` ; `$this->transmettre($proprietaire, $premier)` ; `->handle($proprietaire->refresh(), $sansAdresse, self::MOT_DE_PASSE_DU_PROPRIETAIRE)` ; `$this->transmettre($premier->refresh(), $proprietaire->refresh(), self::MOT_DE_PASSE_CHOISI, self::MOT_DE_PASSE_DU_PROPRIETAIRE)` ; `app(ChangerStatutCompteAction::class)` ; `DB::table('users')` ; `$this->declarerSonExpertComptable($client)` ….
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (18) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => app(DemanderLaTransmissionDeLaProprieteAction::class)->handle($proprietaire, $sansAdresse, self::MOT_DE_PASSE_DU_PROPRIETAIRE), LogicException::class, DemanderLaTransmissionDeLaProprieteAction::MESSAGE_ADRESSE)
3. $this->assertTrue($unSeulProprietaireActif())
4. $this->assertTrue($unSeulProprietaireActif())
5. $this->assertThrows(fn () => app(DemanderLaTransmissionDeLaProprieteAction::class)->handle($proprietaire->refresh(), $sansAdresse, self::MOT_DE_PASSE_DU_PROPRIETAIRE), AuthorizationException::class, DemanderLaTransmissionDeLaProprieteAction::MESSAGE_PROPRIETAIRE_SEUL)
6. $this->assertTrue($unSeulProprietaireActif())
7. $this->assertTrue($this->proprietaireDe($magasin)->is($proprietaire))
8. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('users')->where('id', $retire->id)->update(['role_societe' => RoleSociete::Proprietaire->value, 'email_verified_at' => now()])), UniqueConstraintViolationException::class)
9. $this->assertTrue($unSeulProprietaireActif())
10. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
11. $this->assertSame(1, $proprietairesActifs($client->societe_id))
12. $this->assertSame(1, $proprietairesActifs($client->societe_id))
13. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
14. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
15. $this->assertSame([1, 1], [$proprietairesActifs($client->societe_id), $proprietairesActifs($cabinet->id)])
16. $this->assertSame([1, 1, 1], [$proprietairesActifs($client->societe_id), $proprietairesActifs($cabinet->id), $proprietairesActifs($magasin->societe_id)])
17. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
18. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_administrateur_ne_transmet_pas_la_propriete`

- **Ligne** : 588
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/TransmettreLaProprieteTest` · `test_propriete_d_un_cabinet_transmise_a_un_membre_du_cabinet`
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()`, `administrateurPretAReprendre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(DemanderLaTransmissionDeLaProprieteAction::class)` ; `->handle($administrateur, $autre, self::MOT_DE_PASSE_CHOISI)` ; `->handle($administrateur, $administrateur, self::MOT_DE_PASSE_CHOISI)` ; `app(AnnulerLaTransmissionDeLaProprieteAction::class)` ; `->handle($administrateur, $autre)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => app(DemanderLaTransmissionDeLaProprieteAction::class)->handle($administrateur, $autre, self::MOT_DE_PASSE_CHOISI), AuthorizationException::class, DemanderLaTransmissionDeLaProprieteAction::MESSAGE_PROPRIETAIRE_SEUL)
3. $this->assertThrows(fn () => app(DemanderLaTransmissionDeLaProprieteAction::class)->handle($administrateur, $administrateur, self::MOT_DE_PASSE_CHOISI), AuthorizationException::class, DemanderLaTransmissionDeLaProprieteAction::MESSAGE_PROPRIETAIRE_SEUL)
4. $this->assertThrows(fn () => app(AnnulerLaTransmissionDeLaProprieteAction::class)->handle($administrateur, $autre), AuthorizationException::class, DemanderLaTransmissionDeLaProprieteAction::MESSAGE_PROPRIETAIRE_SEUL)
5. $this->assertTrue($this->proprietaireDe($magasin)->is($proprietaire))
6. $this->assertSame([RoleSociete::Administrateur, RoleSociete::Administrateur], [$administrateur->refresh()->role_societe, $autre->refresh()->role_societe])
7. $this->assertSame(0, TransmissionPropriete::query()->count())
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_propriete_ne_va_ni_a_un_compte_d_une_autre_societe_ni_a_un_compte_suspendu_ni_a_un_simple_membre`

- **Ligne** : 610
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/TransmettreLaProprieteTest` · `test_propriete_d_un_cabinet_transmise_a_un_membre_du_cabinet`
- **Données de départ** : aides : `ouvrirUneSociete()`, `administrateurPretAReprendre()`, `proprietaireDe()`, `responsable()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `MOT_DE_PASSE_DU_PROPRIETAIRE`.
- **Geste** : `app(ChangerStatutCompteAction::class)` ; `app(DemanderLaTransmissionDeLaProprieteAction::class)` ; `->handle($proprietaire, $cible, self::MOT_DE_PASSE_DU_PROPRIETAIRE)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
3. $this->assertThrows(fn () => app(DemanderLaTransmissionDeLaProprieteAction::class)->handle($proprietaire, $cible, self::MOT_DE_PASSE_DU_PROPRIETAIRE), AuthorizationException::class)
4. $this->assertTrue($this->proprietaireDe($magasin)->is($proprietaire))
5. $this->assertSame(RoleSociete::Administrateur, $administrateurAilleurs->refresh()->role_societe)
6. $this->assertSame(RoleSociete::Membre, $responsable->refresh()->role_societe)
7. $this->assertSame(0, TransmissionPropriete::withoutGlobalScopes()->count())
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_nouveau_proprietaire_perd_ses_affectations_et_l_ancien_devient_administrateur_de_tous_les_magasins`

- **Ligne** : 637
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/TransmettreLaProprieteTest` · `test_un_seul_proprietaire_apres_la_transmission`
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()`, `administrateur()`, `ouvrirUnAutreMagasin()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->transmettre($proprietaire, $administrateur)` ; `app(TenantContext::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (12) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame(0, Affectation::query()->where('user_id', $administrateur->id)->count())
3. $this->assertSame(0, DB::table('autorisations_societe')->where('user_id', $administrateur->id)->count())
4. $this->assertNull($globale->magasin_id)
5. $this->assertNull($globale->role)
6. $this->assertEqualsCanonicalizing(PermissionRegistry::duProprietaire(TypeDActivite::Commerce), $globale->autorisations())
7. $this->assertEqualsCanonicalizing(AutorisationsSociete::toutes(), $proprietaire->autorisationsDeSociete())
8. $this->assertTrue($proprietaire->administreTousLesMagasins())
9. $this->assertTrue($proprietaire->refresh()->peutOuvrir($futur))
10. $this->assertEqualsCanonicalizing(PermissionRegistry::duProprietaire(TypeDActivite::Commerce), $proprietaire->autorisationsDans($futur))
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_ancien_proprietaire_devenu_administrateur_n_a_aucune_autorisation_de_vente`

- **Ligne** : 665
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/TransmettreLaProprieteTest` · `test_un_seul_proprietaire_apres_la_transmission`
- **Données de départ** : fabriques : `Client` ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `proprietaireDe()`, `administrateurPretAReprendre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->transmettre($proprietaire, $administrateur)` ; `app(CreerFactureAction::class)` ; `->handle($ancien, Client::factory()->create(), $this->lignes())` ; `$this->get(Caisse::getUrl(tenant: $magasin))` ; `app(ModifierAdministrateurAction::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
  - A6 : le propriétaire vend là où il a coché « Je vends moi-même ici », le refus reste ailleurs (`comptes-et-equipe.md`).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame([], array_values(array_intersect(PermissionRegistry::deVente(), $ancien->autorisationsDans($chacun))), $chacun->nom)
3. $this->assertFalse($ancien->tientUneCaisseDans($chacun), $chacun->nom)
4. $this->assertThrows(fn () => app(CreerFactureAction::class)->handle($ancien, Client::factory()->create(), $this->lignes()), AuthorizationException::class, LecteurDesDroits::REFUS)
5. $this->assertSame(0, Facture::query()->count())
6. ->assertForbidden()
7. $this->assertEqualsCanonicalizing(self::toutesCellesDUnCompteDeLaSociete(), $ancien->refresh()->autorisationsDans($autre))
8. $this->assertTrue($ancien->tientUneCaisseDans($autre))
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_nouveau_proprietaire_qui_avait_vendu_voit_sa_caisse_fermee_par_la_cloture_du_jour`

- **Ligne** : 696
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/TransmettreLaProprieteTest` · `test_transmission_attend_les_caisses_fermees`
- **Données de départ** : fabriques : `Client` ; aides : `ouvrirUneSociete()`, `proprietaireDe()`, `administrateurPretAReprendre()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->transmettre($proprietaire, $vendeur)` ; `app(VerificateurCaissesPersonnelles::class)` ; `Livewire::test(ListClotureCaisses::class)` ; `->callAction('cloturer')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
  - A6 : le propriétaire vend là où il a coché « Je vends moi-même ici », le refus reste ailleurs (`comptes-et-equipe.md`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertFalse($nouveau->tientUneCaisseDans($magasin))
3. $this->assertThrows(fn () => self::vendreAuComptant($nouveau, Client::factory()->create(), $this->lignes(), ModePaiement::Especes), AuthorizationException::class, LecteurDesDroits::REFUS)
4. $this->assertSame([$nouveau->id], app(VerificateurCaissesPersonnelles::class)->vendeursAvecCaisseOuverte(Calendrier::deParis()->aujourdhui())->modelKeys())
5. ->assertHasNoActionErrors()
6. $this->assertSame([$nouveau->id, ModeFermetureCaisse::Automatique, 1, '12.00'], [$releve->vendeur_id, $releve->mode_fermeture, $releve->nombre_ventes, $releve->total_ttc])
7. $this->assertSame([], app(VerificateurCaissesPersonnelles::class)->vendeursAvecCaisseOuverte(Calendrier::deParis()->aujourdhui())->all())
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_nouveau_proprietaire_ferme_lui_meme_sa_caisse_puis_contre_passe_dans_un_autre_magasin`

- **Ligne** : 728
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/TransmettreLaProprieteTest` · `test_transmission_attend_les_caisses_fermees`
- **Données de départ** : fabriques : `Client` ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `proprietaireDe()`, `administrateurPretAReprendre()`, `responsableDeTest()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `$this->transmettre($proprietaire, $vendeur)` ; `app(ContrePasserPaiementAction::class)` ; `->handle($nouveau, $paiement, 'Saisi par erreur')` ; `Livewire::test(ListClotureCaissePersonnelles::class)` ; `->callAction('fermer_ma_caisse')` ; `app(VerificateurCaissesPersonnelles::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (11) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows($contrePasser, LogicException::class, 'Fermez d\'abord votre caisse de Ma Boutique : vous n\'encaissez que dans un magasin à la fois.')
3. ->assertActionVisible('fermer_ma_caisse')
4. ->assertHasNoActionErrors()
5. $this->assertSame([$nouveau->id, ModeFermetureCaisse::Vendeur, $nouveau->id, 1, '12.00'], [$releve->vendeur_id, $releve->mode_fermeture, $releve->fermee_par, $releve->nombre_ventes, $releve->total_ttc])
6. ->assertActionHidden('fermer_ma_caisse')
7. $this->assertSame([$nouveau->id, $paiement->id, '-12.00'], [$contrePassation->cree_par, $contrePassation->contre_passe_paiement_id, $contrePassation->montant])
8. $this->assertSame([$responsableAilleurs->id], app(TenantContext::class)->runAs($autre, fn (): array => app(VerificateurCaissesPersonnelles::class)->vendeursAvecCaisseOuverte(Calendrier::deParis()->aujourdhui())->modelKeys()))
9. $this->assertSame([], app(VerificateurCaissesPersonnelles::class)->vendeursAvecCaisseOuverte(Calendrier::deParis()->aujourdhui())->all())
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_brouillon_de_l_administrateur_devenu_proprietaire_devient_a_son_emission_la_vente_de_qui_l_emet`

- **Ligne** : 775
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/TransmettreLaProprieteTest` · `test_un_seul_proprietaire_apres_la_transmission`
- **Données de départ** : fabriques : `Client` ; aides : `ouvrirUneSociete()`, `proprietaireDe()`, `administrateurPretAReprendre()`, `responsableDeTest()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(EmettreFactureAction::class)` ; `->handle($vendeur, app(CreerFactureAction::class)->handle($vendeur, Client::factory()->create(), $this->lignes()))` ; `app(CreerFactureAction::class)` ; `->handle($vendeur, Client::factory()->create(), $this->lignes())` ; `$this->transmettre($proprietaire, $vendeur)` ; `app(ModifierFactureAction::class)` ; `->handle($responsable, $brouillon->fresh(), $brouillon->client, $this->lignes())` ; `DB::table('factures')` ….
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame([$nouveau->id, StatutFacture::Brouillon], [$brouillon->fresh()->cree_par, $brouillon->fresh()->statut])
3. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('factures')->where('id', $brouillon->id)->update(['numero' => 'TIC-TEST-2026-000099', 'statut' => StatutFacture::Emise->value])), QueryException::class, GardesDeLaVente::MESSAGE)
4. $this->assertSame([$responsable->id, 'Responsable de test', StatutFacture::Emise], [$vente->cree_par, $vente->cree_par_nom, $vente->statut])
5. $this->assertSame([$responsable->id, $responsable->id], [$enregistrement->operateur_id, $enregistrement->contenuSigne()['donnees']['document']['cree_par']])
6. $this->assertSame([1, 1], [app(FermerSaCaisseAction::class)->apercu($nouveau)->nombre_ventes, app(FermerSaCaisseAction::class)->apercu($responsable)->nombre_ventes])
7. $this->assertEqualsCanonicalizing([$nouveau->id, $responsable->id], app(VerificateurCaissesPersonnelles::class)->vendeursAvecCaisseOuverte(Calendrier::deParis()->aujourdhui())->modelKeys())
8. $this->assertSame([$nouveau->id, StatutFacture::Payee], [$ticketDu->fresh()->cree_par, $ticketDu->fresh()->statut])
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_transfert_force_par_une_requete_livewire_d_un_administrateur_ne_change_rien`

- **Ligne** : 810
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/TransmettreLaProprieteTest` · `test_un_seul_proprietaire_apres_la_transmission`
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()`, `administrateurPretAReprendre()`, `responsable()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(FicheDuMembre::class, ['record' => $responsable->getRouteKey()])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertActionHidden('transmettreLaPropriete')
3. Mail::assertNothingSent()
4. $this->assertTrue($this->proprietaireDe($magasin)->is($proprietaire))
5. $this->assertSame(RoleSociete::Administrateur, $administrateur->refresh()->role_societe)
6. $this->assertSame([], $this->entreesDAudit($magasin->societe, ActionAuditee::TransmissionDemandee))
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
