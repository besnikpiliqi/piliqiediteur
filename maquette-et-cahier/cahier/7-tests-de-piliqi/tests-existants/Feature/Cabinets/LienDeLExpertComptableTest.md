# `tests/Feature/Cabinets/LienDeLExpertComptableTest.php`

- **Sort du fichier** : adapter
- **Module** : 14 (31)
- **Objet** : Expert-comptable déclaré de la société et ses lectures.
- **Tests** : 31 ; **assertions** (développées dans les aides) : 276 ; sorts : adapter 30, retirer 1

## `test_le_lien_part_apres_la_transaction_a_l_adresse_saisie_sans_identifiant_ni_mot_de_passe`

- **Ligne** : 79
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `ouvrirUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-11-03 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(RepertoireSirene::class)` ; `$this->declarerSonExpertComptable($magasin)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. Mail::assertSent(LienDuMotDePasseDeLExpertComptableMail::class, function (LienDuMotDePasseDeLExpertComptableMail $mail) use ($compte): bool { $rendu = $mail->render(); return $mail->hasTo('marc.petit@petit-associes.test') && str_contains($rendu, 'cabinet CABINET PETIT ET ASSOCIES') && str_contains($rendu, '10/11/2026 à 10:00') && ! str_contains($rendu, (string) $compte->identifiantDeConnexion()) && ! str_contains($rendu, 'password'); })
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_lien_vaut_sept_jours_a_la_meme_heure_de_paris_meme_au_changement_d_heure`

- **Ligne** : 98
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `ouvrirUneSociete()` ; horloge : `$this->travelTo(self::aParis('2027-03-27 10:00:00'))` ; `$this->travelTo(self::aParis('2027-04-03 10:00:01'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->declarerSonExpertComptable($magasin)` ; `$this->get(route('experts-comptables.lien.afficher', ['jeton' => $this->jetonDuDernierLienDExpertComptable()]))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame($enUtc($attendu), $obtenu === null ? null : $enUtc($obtenu), $message) ⟵ TestCase::assertMemeInstant()
3. $this->assertMemeInstant(self::aParis('2027-04-03 10:00:00'), $ligne->jeton_expire_le)
4. ->assertStatus(410)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_ouvrir_le_lien_n_ecrit_rien_et_ne_montre_ni_l_identifiant_ni_l_adresse_ni_le_proprietaire`

- **Ligne** : 111
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->declarerSonExpertComptable($magasin)` ; `$this->get(route('experts-comptables.lien.afficher', ['jeton' => $this->jetonDuDernierLienDExpertComptable()]))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (11) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $page->assertOk()
3. ->assertSee('Bienvenue Marc Petit.')
4. ->assertSee('SIREN '.$magasin->societe->siren)
5. $page->assertDontSee((string) $compte->identifiantDeConnexion())
6. ->assertDontSee('marc.petit@petit-associes.test')
7. ->assertDontSee($this->proprietaireDe($magasin)->name)
8. $this->assertSame($avant, $this->instantaneDesTables('users', 'comptes_expert_comptable', 'liens_cabinet'))
9. $this->assertGuest()
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_choisir_son_mot_de_passe_consomme_le_lien_connecte_la_personne_et_montre_son_identifiant`

- **Ligne** : 125
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->declarerSonExpertComptable($magasin)` ; `$this->post(route('experts-comptables.lien.choisir', ['jeton' => $jeton]), ['password' => self::MOT_DE_PASSE_CHOISI, 'password_confirmation' => self:…` ; `$this->get(route('experts-comptables.lien.afficher', ['jeton' => $jeton]))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (13) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertRedirect()
3. ->assertHeader('Referrer-Policy', 'no-referrer')
4. $this->assertAuthenticatedAs($compte)
5. $this->assertTrue(Hash::check(self::MOT_DE_PASSE_CHOISI, $compte->fresh()->password))
6. $this->assertNull($ligne->jeton_expire_le)
7. $this->assertNotNull($ligne->mot_de_passe_choisi_le)
8. $this->assertStringContainsString((string) $compte->identifiantDeConnexion(), json_encode(session('filament.notifications'), JSON_THROW_ON_ERROR))
9. $this->assertNotNull($compte->fresh()->premiere_connexion_le)
10. ->assertStatus(410)
11. ->assertSee(LienDeLExpertComptableInvalideException::MESSAGE)
12. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
13. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_sans_magasin_le_mot_de_passe_choisi_mene_a_l_accueil_du_panneau_des_magasins`

- **Ligne** : 147
- **Sort** : retirer
- **Module** : 14
- **Clé** : —
- **Données de départ** : aides : `inscrireUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->saisirLeCodeDuCourrier($societe)` ; `$this->declarerSonExpertComptable($societe->fresh())` ; `$this->post(route('experts-comptables.lien.choisir', ['jeton' => $this->jetonDuDernierLienDExpertComptable()]), ['password' => self::MOT_DE_PASSE_CHO…` ; `$this->get(route('filament.app.tenant'))`.
- **Raison du retrait** : le test part d'une société inscrite sans aucun établissement : cet état n'existe plus (`societe-et-etablissements.md`, « Société et établissements » : « naît avec au moins un établissement (décision du 08/12/2026) » ; module 1, `tests/Feature/Inscription/PremierEtablissementTest` · `test_etablissements_choisis_a_l_inscription` (« au moins un »)).
- **Ce que les assertions deviennent** : l'inscription crée le ou les établissements cochés (module 1, `PremierEtablissementTest`) ; aucun écran ni aucune redirection « aucun établissement » ne sert à une société ; le cas réel qui reste, un compte sans établissement actif (tous fermés, ou aucun dans sa portée), est celui des tests « sans établissement actif ».
- **Assertions** (6) :

~~~~~
1. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
2. ->assertRedirect(route('filament.app.tenant'))
3. $this->assertAuthenticatedAs($compte)
4. ->assertRedirect(route('filament.app.aucun-magasin'))
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_mot_de_passe_choisi_suit_la_regle_et_ne_contient_pas_l_identifiant`

- **Ligne** : 160
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->declarerSonExpertComptable($magasin)` ; `$this->post(route('experts-comptables.lien.choisir', ['jeton' => $jeton]), ['password' => $mauvais, 'password_confirmation' => $mauvais])` ; `$this->post(route('experts-comptables.lien.choisir', ['jeton' => $jeton]), ['password' => self::MOT_DE_PASSE_CHOISI, 'password_confirmation' => 'autr…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertOk()
3. $this->assertGuest()
4. ->assertOk()
5. $this->assertGuest()
6. $this->assertNotNull(CompteExpertComptable::query()->withoutGlobalScopes()->where('user_id', $compte->id)->firstOrFail()->jeton_expire_le)
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_lien_expire_deja_servi_remplace_ou_inconnu_rend_la_meme_page_neutre`

- **Ligne** : 177
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `ouvrirUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-11-03 10:00:00'))` ; `$this->travelTo(self::aParis('2026-11-10 10:00:01'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->declarerSonExpertComptable($magasin)` ; `$this->get(route('experts-comptables.lien.afficher', ['jeton' => str_repeat('a', 64)]))` ; `$this->post(route('experts-comptables.lien.choisir', ['jeton' => str_repeat('a', 64)]), ['password' => self::MOT_DE_PASSE_CHOISI, 'password_confirmat…` ; `$this->get(route('experts-comptables.lien.afficher', ['jeton' => $jeton]))` ; `$this->post(route('experts-comptables.lien.choisir', ['jeton' => $jeton]), ['password' => self::MOT_DE_PASSE_CHOISI, 'password_confirmation' => self:…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertStatus(410)
3. ->assertSee(LienDeLExpertComptableInvalideException::MESSAGE)
4. ->assertStatus(410)
5. ->assertStatus(410)
6. ->assertSee(LienDeLExpertComptableInvalideException::MESSAGE)
7. ->assertStatus(410)
8. $this->assertGuest()
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_page_du_lien_ne_transmet_pas_son_adresse`

- **Ligne** : 193
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->declarerSonExpertComptable($magasin)` ; `$this->get(route('experts-comptables.lien.afficher', ['jeton' => $this->jetonDuDernierLienDExpertComptable()]))` ; `$this->get(route('experts-comptables.lien.afficher', ['jeton' => str_repeat('b', 64)]))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertHeader('Referrer-Policy', 'no-referrer')
3. ->assertSee('<meta name="referrer" content="no-referrer">', false)
4. ->assertHeader('Referrer-Policy', 'no-referrer')
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_champ_du_mot_de_passe_de_la_page_du_lien_porte_l_asterisque_des_champs_obligatoires`

- **Ligne** : 204
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->declarerSonExpertComptable($magasin)` ; `$this->get(route('experts-comptables.lien.afficher', ['jeton' => $this->jetonDuDernierLienDExpertComptable()]))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertMatchesRegularExpression('/'.preg_quote(e($libelle), '/').$asterisque.'/u', $html, "Le champ « {$libelle} » ne porte pas l'astérisque des champs obligatoires.") ⟵ TestCase::assertAsterisquesDesChamps()
3. $this->assertStringContainsString(e($libelle), $html, "Le champ « {$libelle} » n'est pas sur la page.") ⟵ TestCase::assertAsterisquesDesChamps()
4. $this->assertDoesNotMatchRegularExpression('/'.preg_quote(e($libelle), '/').$asterisque.'/u', $html, "Le champ facultatif « {$libelle} » porte l'astérisque des champs obligatoires.") ⟵ TestCase::assertAsterisquesDesChamps()
5. $this->assertAsterisquesDesChamps((string) $html, ['Votre mot de passe', 'Confirmez votre mot de passe'])
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_expert_comptable_ne_se_connecte_jamais_avec_son_adresse_ni_avec_son_identifiant_pour_mot_de_passe`

- **Ligne** : 214
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->seConnecter('marc.petit@petit-associes.test', self::MOT_DE_PASSE_CHOISI)` ; `$this->seConnecter($identifiant, $identifiant)` ; `$this->seConnecter($identifiant, self::MOT_DE_PASSE_CHOISI)`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame([Connexion::MESSAGE_ECHEC], $this->seConnecter('marc.petit@petit-associes.test', self::MOT_DE_PASSE_CHOISI)->errors()->get('data.login'))
3. $this->assertGuest()
4. $this->assertStringStartsWith(Connexion::MESSAGE_ECHEC, (string) ($this->seConnecter($identifiant, $identifiant)->errors()->get('data.login')[0] ?? ''))
5. $this->assertGuest()
6. ->assertHasNoErrors()
7. $this->assertAuthenticatedAs($compte)
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_panne_de_la_messagerie_efface_le_lien_et_previent_le_proprietaire`

- **Ligne** : 229
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `app(DeclarerSonExpertComptableAction::class)` ; `->handle($this->proprietaireDe($magasin), $magasin->societe, [ 'siren' => FauxRepertoireSirene::SIREN_CABINET, 'name' => 'Marc Petit', 'email' => 'ma…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => app(DeclarerSonExpertComptableAction::class)->handle($this->proprietaireDe($magasin), $magasin->societe, ['siren' => FauxRepertoireSirene::SIREN_CABINET, 'name' => 'Marc Petit', 'email' => 'marc.petit@petit-associes.test', 'email_confirmation' => 'marc.petit@petit-associes.test', 'autorisations' => PermissionRegistry::casesDuCabinet(PermissionRegistry::parDefautDuCabinet($magasin->societe->type_activite)),], 'password'), CourrielNonParti::class)
3. $this->assertNull(CompteExpertComptable::query()->withoutGlobalScopes()->where('user_id', $compte->id)->firstOrFail()->jeton_expire_le)
4. $this->assertSame(1, $this->proprietaireDe($magasin)->notifications()->where('type', AvisDeLEquipe::class)->where('data->title', 'E-mail non envoyé')->count())
5. $this->assertSame(1, DB::table('liens_cabinet')->where('etat', 'declare')->count())
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_nouveau_lien_coupe_l_ancien_mot_de_passe_l_ancien_lien_et_les_sessions`

- **Ligne** : 262
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-12-15 16:05:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `DB::table('sessions')` ; `app(RedonnerLAccesAction::class)` ; `app(TenantContext::class)` ; `$this->post(route('experts-comptables.lien.choisir', ['jeton' => $nouveau]), ['password' => 'Autre-Mot-2026!', 'password_confirmation' => 'Autre-Mot-…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (15) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertTrue(app(RedonnerLAccesAction::class)->parUnNouveauLien($proprietaire, $compte, (string) Str::uuid()))
3. $this->assertFalse(Hash::check(self::MOT_DE_PASSE_CHOISI, $compte->password))
4. $this->assertFalse($compte->mot_de_passe_est_l_identifiant)
5. $this->assertSame(ModeDAccesRedonne::Lien, $compte->acces_redonne_mode)
6. $this->assertSame(0, DB::table('sessions')->where('user_id', $compte->id)->count())
7. $this->assertSame($enUtc($attendu), $obtenu === null ? null : $enUtc($obtenu), $message) ⟵ TestCase::assertMemeInstant()
8. $this->assertMemeInstant(self::aParis('2026-12-22 16:05:00'), $ligne->jeton_expire_le)
9. Mail::assertSent(LienDuMotDePasseDeLExpertComptableMail::class, fn (LienDuMotDePasseDeLExpertComptableMail $mail): bool => str_contains($mail->render(), "Votre accès a été redonné par {$proprietaire->name}"))
10. $this->assertSame(ModeDAccesRedonne::Lien->value, app(TenantContext::class)->runAsSociete($magasin->societe, fn () => EntreeAudit::query()->where('action', ActionAuditee::AccesRedonne->value)->latest('id')->firstOrFail()->nouvelles_valeurs['mode'] ?? null))
11. ->assertRedirect()
12. $this->assertAuthenticatedAs($compte)
13. $this->assertTrue(Hash::check('Autre-Mot-2026!', $compte->fresh()->password))
14. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
15. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_acces_redonne_en_presence_marche_et_en_absence_est_refuse_pour_un_expert_comptable`

- **Ligne** : 288
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-11-05 09:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->declarerSonExpertComptable($magasin)` ; `app(RedonnerLAccesAction::class)` ; `->handle($proprietaire, $compte, false)` ; `->handle($proprietaire, $compte, true, self::MOT_DE_PASSE_CHOISI, (string) Str::uuid())`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (11) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => app(RedonnerLAccesAction::class)->handle($proprietaire, $compte, false), LogicException::class, RedonnerLAccesAction::MESSAGE_EXPERT_COMPTABLE)
3. $this->assertNotNull(CompteExpertComptable::query()->withoutGlobalScopes()->where('user_id', $compte->id)->firstOrFail()->jeton_expire_le)
4. $this->assertTrue(app(RedonnerLAccesAction::class)->handle($proprietaire, $compte, true, self::MOT_DE_PASSE_CHOISI, (string) Str::uuid()))
5. $this->assertNull($ligne->jeton_expire_le)
6. $this->assertSame($enUtc($attendu), $obtenu === null ? null : $enUtc($obtenu), $message) ⟵ TestCase::assertMemeInstant()
7. $this->assertMemeInstant(self::aParis('2026-11-05 09:00:00'), $ligne->mot_de_passe_choisi_le)
8. $this->assertSame(ModeDAccesRedonne::Presence, $compte->fresh()->acces_redonne_mode)
9. $this->assertTrue(Hash::check(self::MOT_DE_PASSE_CHOISI, $compte->fresh()->password))
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_renvoi_repete_avec_le_meme_jeton_d_ecran_n_envoie_qu_un_lien`

- **Ligne** : 307
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(RedonnerLAccesAction::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertTrue(app(RedonnerLAccesAction::class)->parUnNouveauLien($proprietaire, $compte, $jeton))
3. $this->assertFalse(app(RedonnerLAccesAction::class)->parUnNouveauLien($proprietaire, $compte->fresh(), $jeton))
4. $this->assertSame($avant + 1, Mail::sent(LienDuMotDePasseDeLExpertComptableMail::class)->count())
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_au_plus_cinq_liens_par_jour_et_par_compte`

- **Ligne** : 321
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-11-05 09:00:00'))` ; `$this->travelTo(self::aParis('2026-11-06 09:00:01'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(RedonnerLAccesAction::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertTrue(app(RedonnerLAccesAction::class)->parUnNouveauLien($proprietaire, $compte->fresh(), (string) Str::uuid()))
3. $this->assertThrows(fn () => app(RedonnerLAccesAction::class)->parUnNouveauLien($proprietaire, $compte->fresh(), (string) Str::uuid()), LogicException::class, RedonnerLAccesAction::MESSAGE_TROP_DE_LIENS)
4. $this->assertTrue(app(RedonnerLAccesAction::class)->parUnNouveauLien($proprietaire, $compte->fresh(), (string) Str::uuid()))
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_proprietaire_corrige_l_adresse_tant_que_la_personne_n_a_pas_choisi_son_mot_de_passe`

- **Ligne** : 338
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->declarerSonExpertComptable($magasin, nom: 'Sophie Lenoir', email: 'sophie.lenoit@petit-associes.test')` ; `->handle($proprietaire, $compte, 'sophie.lenoir@petit-associes.test', 'sophie.lenoir@petit-associes.test', 'mauvais')` ; `->handle($proprietaire, $compte, 'sophie.lenoir@petit-associes.test', 'autre@petit-associes.test', 'password')` ; `->handle($proprietaire, $compte, 'Sophie.Lenoir@petit-associes.test', 'Sophie.Lenoir@petit-associes.test', 'password')` ; `->handle($proprietaire, $compte->fresh(), 'sophie.lenoir@petit-associes.test', 'sophie.lenoir@petit-associes.test', 'password')` ; `$this->get(route('experts-comptables.lien.afficher', ['jeton' => $premier]))` ; `$this->get(route('experts-comptables.lien.afficher', ['jeton' => $this->jetonDuDernierLienDExpertComptable()]))` ; `app(TenantContext::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (12) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => $action->handle($proprietaire, $compte, 'sophie.lenoir@petit-associes.test', 'sophie.lenoir@petit-associes.test', 'mauvais'), LogicException::class, MotDePasseRedemande::MESSAGE)
3. $this->assertThrows(fn () => $action->handle($proprietaire, $compte, 'sophie.lenoir@petit-associes.test', 'autre@petit-associes.test', 'password'), ValidationException::class)
4. $this->assertTrue($action->handle($proprietaire, $compte, 'Sophie.Lenoir@petit-associes.test', 'Sophie.Lenoir@petit-associes.test', 'password'))
5. $this->assertFalse($action->handle($proprietaire, $compte->fresh(), 'sophie.lenoir@petit-associes.test', 'sophie.lenoir@petit-associes.test', 'password'))
6. $this->assertSame('sophie.lenoir@petit-associes.test', $compte->fresh()->email)
7. Mail::assertSent(LienDuMotDePasseDeLExpertComptableMail::class, fn (LienDuMotDePasseDeLExpertComptableMail $mail): bool => $mail->hasTo('sophie.lenoir@petit-associes.test'))
8. ->assertStatus(410)
9. ->assertOk()
10. $this->assertStringNotContainsString('sophie.lenoir', json_encode($entree->nouvelles_valeurs, JSON_THROW_ON_ERROR))
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_adresse_ne_se_corrige_plus_une_fois_le_mot_de_passe_choisi_meme_sans_connexion`

- **Ligne** : 359
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CorrigerLAdresseDeLExpertComptableAction::class)` ; `->handle($this->proprietaireDe($magasin), $compte, 'autre@petit-associes.test', 'autre@petit-associes.test', 'password')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => app(CorrigerLAdresseDeLExpertComptableAction::class)->handle($this->proprietaireDe($magasin), $compte, 'autre@petit-associes.test', 'autre@petit-associes.test', 'password'), LogicException::class, CorrigerLAdresseDeLExpertComptableAction::MESSAGE_MOT_DE_PASSE_DEJA_CHOISI,)
3. $this->assertSame('marc.petit@petit-associes.test', $compte->fresh()->email)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_profil_garde_l_adresse_obligatoire_d_un_expert_comptable`

- **Ligne** : 373
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($compte)`.
- **Geste** : `Livewire::test(ModifierProfil::class)` ; `->fillForm(['email' => '', 'mot_de_passe_actuel' => self::MOT_DE_PASSE_CHOISI])` ; `->call('save')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertSee(ModifierProfil::AIDE_ADRESSE_EXPERT_COMPTABLE)
3. ->assertHasFormErrors(['email' => 'required'])
4. $this->assertSame('marc.petit@petit-associes.test', $compte->fresh()->email)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_page_du_lien_de_la_nouvelle_adresse_d_un_expert_comptable_ne_parle_pas_de_connexion`

- **Ligne** : 395
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($compte)`.
- **Geste** : `Livewire::test(ModifierProfil::class)` ; `->fillForm(['email' => 'm.petit@petit-associes.test', 'mot_de_passe_actuel' => self::MOT_DE_PASSE_CHOISI])` ; `->call('save')` ; `app(TenantContext::class)` ; `$this->get(route('profil.adresse.afficher', ['jeton' => $jeton]))` ; `$this->post(route('profil.adresse.confirmer', ['jeton' => $jeton]))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (12) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertHasNoFormErrors()
3. ->assertOk()
4. ->assertSeeText('Confirmez m.petit@petit-associes.test comme nouvelle adresse professionnelle de votre compte')
5. ->assertSeeText('Confirmer ma nouvelle adresse')
6. ->assertDontSeeText('adresse de connexion')
7. ->assertOk()
8. ->assertSeeText('Votre adresse professionnelle est désormais m.petit@petit-associes.test')
9. ->assertDontSeeText('adresse de connexion')
10. $this->assertSame('m.petit@petit-associes.test', $compte->fresh()->email)
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_nouvelle_adresse_d_un_expert_comptable_attend_son_lien_et_l_ancienne_est_prevenue`

- **Ligne** : 421
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($compte)`.
- **Geste** : `Livewire::test(ModifierProfil::class)` ; `->fillForm(['email' => 'm.petit@petit-associes.test', 'mot_de_passe_actuel' => self::MOT_DE_PASSE_CHOISI])` ; `->call('save')` ; `app(TenantContext::class)` ; `app(ConfirmerNouvelleAdresseAction::class)` ; `->handle(Str::afterLast($confirmation->lien, '/'))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (13) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertHasNoFormErrors()
3. $this->assertSame('marc.petit@petit-associes.test', $compte->fresh()->email)
4. $this->assertSame('m.petit@petit-associes.test', $compte->fresh()->nouvelle_adresse)
5. $this->assertNotNull($confirmation)
6. $this->assertTrue($confirmation->hasTo('m.petit@petit-associes.test'))
7. $this->assertStringNotContainsString('adresse de connexion', $confirmation->render())
8. $this->assertSame('m.petit@petit-associes.test', $compte->fresh()->email)
9. $this->assertNull($compte->fresh()->email_verified_at)
10. Mail::assertSent(AdresseChangeeMail::class, fn (AdresseChangeeMail $mail): bool => $mail->hasTo('marc.petit@petit-associes.test') && ! $mail->adresseDeConnexion)
11. $this->assertSame(1, app(TenantContext::class)->runAsSociete($magasin->societe, fn () => EntreeAudit::query()->where('action', ActionAuditee::AdresseDExpertComptableChangee->value)->count()))
12. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
13. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_depuis_sa_fiche_le_proprietaire_envoie_un_nouveau_lien_corrige_l_adresse_et_reintegre_l_expert_comptable`

- **Ligne** : 451
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `ouvrirUneSociete()`, `ajouterUnExpertComptable()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->declarerSonExpertComptable($magasin, nom: 'Sophie Lenoir', email: 'sophie.lenoit@petit-associes.test')` ; `Livewire::test(FicheDuMembre::class, ['record' => $sophie->getRouteKey()])` ; `->callAction('corrigerLAdresse', ['email' => 'sophie.lenoir@petit-associes.test', 'email_confirmation' => 'sophie.lenoir@petit-associes.test', 'mot_d…` ; `->callMountedAction()` ; `->callAction('redonnerLAcces', ['mode' => 'lien'])` ; `Livewire::test(FicheDuMembre::class, ['record' => $marc->getRouteKey()])` ; `->callAction('retirerDeLaSociete')` ; `->callAction('reintegrer')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (13) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertActionHidden('changerLeRoleDeSociete')
3. ->assertActionHidden('transmettreLaPropriete')
4. ->assertActionMounted(['corrigerLAdresse', 'confirmerLaCorrection'])
5. ->assertSeeHtml('<strong>sophie.lenoir@petit-associes.test</strong>')
6. ->assertNotified('Adresse corrigée : un nouveau lien est parti à la nouvelle adresse.')
7. $this->assertSame('sophie.lenoir@petit-associes.test', $sophie->fresh()->email)
8. ->assertNotified('Accès redonné : un nouveau lien, valable 7 jours, est parti à sophie.lenoir@petit-associes.test.')
9. $this->assertSame(ModeDAccesRedonne::Lien, $sophie->fresh()->acces_redonne_mode)
10. $this->assertSame(StatutCompte::Retire, $marc->fresh()->statut)
11. $this->assertSame(StatutCompte::Actif, $marc->fresh()->statut)
12. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
13. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_fenetres_suspendre_et_retirer_d_un_expert_comptable_disent_son_lien_et_la_derniere_personne`

- **Ligne** : 480
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `ouvrirUneSociete()`, `ajouterUnExpertComptable()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->declarerSonExpertComptable($magasin)` ; `Livewire::test(FicheDuMembre::class, ['record' => $marc->getRouteKey()])` ; `->mountAction('suspendre')` ; `->mountAction('retirerDeLaSociete')` ; `app(ChoisirLeMotDePasseDeLExpertComptableAction::class)` ; `->handle($this->jetonDuDernierLienDExpertComptable(), self::MOT_DE_PASSE_CHOISI, self::MOT_DE_PASSE_CHOISI)` ; `Livewire::test(FicheDuMembre::class, ['record' => $sophie->getRouteKey()])` ; `->callAction('retirerDeLaSociete')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertSee('Son lien en cours ne vaudra plus.')
3. ->assertSee('la société pourra le réintégrer')
4. ->assertDontSee('C\'est la dernière personne de votre expert-comptable déclaré')
5. ->assertDontSee('Son lien en cours ne vaudra plus.')
6. ->assertSee('C\'est la dernière personne de votre expert-comptable déclaré : la retirer met fin à la déclaration.')
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_liste_de_l_equipe_montre_l_expert_comptable_et_l_etat_de_son_lien_au_proprietaire_seul`

- **Ligne** : 507
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `ouvrirUneSociete()`, `administrateur()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-11-05 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(RepertoireSirene::class)` ; `$this->declarerSonExpertComptable($magasin)` ; `Livewire::test(ListMembres::class)` ; `Livewire::test(FicheDuMembre::class, ['record' => $marc->getRouteKey()])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (13) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertCanSeeTableRecords([$marc])
3. ->assertSee('Expert-comptable déclaré · cabinet CABINET PETIT ET ASSOCIES')
4. ->assertSee('Lien valable jusqu\'au 12/11/2026')
5. ->assertSee('Mot de passe pas encore choisi')
6. ->assertSee('Tous les magasins (expert-comptable)')
7. ->assertSee('Adresse e-mail professionnelle (reçoit les liens de son mot de passe)')
8. ->assertSee('Pas encore choisi')
9. ->assertSee('Autorisations de l\'expert-comptable')
10. ->assertSee('Clients : voir')
11. ->assertCanNotSeeTableRecords([$marc])
12. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
13. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_suivre_le_lien_depuis_la_session_d_un_autre_compte_ferme_d_abord_cette_session`

- **Ligne** : 550
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `ouvrirUneSociete()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($vendeur)`.
- **Geste** : `$this->declarerSonExpertComptable($magasin)` ; `$this->post(route('experts-comptables.lien.choisir', ['jeton' => $jeton]), ['password' => self::MOT_DE_PASSE_CHOISI, 'password_confirmation' => self:…` ; `app(TenantContext::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertOk()
3. ->assertRedirect()
4. $this->assertAuthenticatedAs($compte)
5. $this->assertCount(1, $fins)
6. $this->assertSame($vendeur->id, $fins->sole()->contenuSigne()['operateur']['id'])
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_lien_d_un_compte_suspendu_ou_retire_d_une_declaration_terminee_ou_d_une_societe_revoquee_ne_sert_plus`

- **Ligne** : 566
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()`, `ajouterUnExpertComptable()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->declarerSonExpertComptable($magasin)` ; `app(ChangerStatutCompteAction::class)` ; `app(TenantContext::class)` ; `$this->get(route('experts-comptables.lien.afficher', ['jeton' => $jeton]))` ; `$this->post(route('experts-comptables.lien.choisir', ['jeton' => $jeton]), ['password' => self::MOT_DE_PASSE_CHOISI, 'password_confirmation' => self:…` ; `$this->get(route('experts-comptables.lien.afficher', ['jeton' => $dePaul]))` ; `app(MettreFinAuLienAction::class)` ; `->handle($proprietaire, $declaration)` ….
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (14) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertStatus(410)
3. ->assertSee(LienDeLExpertComptableInvalideException::MESSAGE)
4. ->assertStatus(410)
5. ->assertOk()
6. ->assertStatus(410)
7. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
8. ->assertOk()
9. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::revoquerLaSociete() → TestCase::codeDuCourrier()
10. ->assertStatus(410)
11. ->assertStatus(410)
12. $this->assertGuest()
13. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
14. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_page_du_lien_ferme_les_autres_sessions_du_compte`

- **Ligne** : 604
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->declarerSonExpertComptable($magasin)` ; `DB::table('sessions')` ; `$this->post(route('experts-comptables.lien.choisir', ['jeton' => $this->jetonDuDernierLienDExpertComptable()]), ['password' => self::MOT_DE_PASSE_CHO…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertRedirect()
3. $this->assertSame([], DB::table('sessions')->where('id', 'session-ouverte-ailleurs')->pluck('id')->all())
4. $this->assertSame(['session-d-un-autre-compte'], DB::table('sessions')->where('id', 'session-d-un-autre-compte')->pluck('id')->all())
5. $this->assertAuthenticatedAs($compte)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_mot_de_passe_oublie_n_ouvre_jamais_un_compte_d_expert_comptable_meme_quand_son_adresse_est_l_adresse_de_connexion_d_un_proprietaire`

- **Ligne** : 625
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()`, `ajouterUnExpertComptable()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; `$this->travel(2)` ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(DemandeDeLien::class)` ; `->fillForm(['email' => $adresse])` ; `->call('request')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (12) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
3. $this->assertNotSame('', $adresseDeConnexion)
4. ->assertHasNoFormErrors()
5. ->assertNotified(DemandeDeLien::REPONSE)
6. Notification::assertNothingSentTo($marc)
7. Notification::assertNothingSentTo($ines)
8. Notification::assertSentTo($proprietaireDAilleurs, LienPourChoisirSonMotDePasse::class)
9. Notification::assertSentTimes(LienPourChoisirSonMotDePasse::class, 1)
10. $this->assertSame(0, DB::table('password_reset_tokens')->where('email', 'marc.petit@petit-associes.test')->count())
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_acces_redonne_par_un_lien_s_affiche_a_la_personne_et_sur_sa_fiche_avec_son_mode`

- **Ligne** : 650
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-12-15 16:05:00'))` ; `$this->travelTo(self::aParis('2026-12-16 09:30:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(RedonnerLAccesAction::class)` ; `$this->post(route('experts-comptables.lien.choisir', ['jeton' => $this->jetonDuDernierLienDExpertComptable()]), ['password' => 'Autre-Mot-2026!', 'pa…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertTrue(app(RedonnerLAccesAction::class)->parUnNouveauLien($proprietaire, $compte, (string) Str::uuid()))
3. $this->assertSame("Le 16/12/2026 à 09:30 par {$proprietaire->name}, par un lien envoyé à son adresse", MembreResource::accesRedonne($compte->fresh()))
4. ->assertRedirect()
5. $this->assertAuthenticatedAs($compte)
6. $this->assertStringContainsString("Votre accès a été redonné le 16/12/2026 à 09:30 par {$proprietaire->name}, par un lien envoyé à votre adresse.", $avis)
7. $this->assertSame("Le 16/12/2026 à 09:30 par {$proprietaire->name}, par un lien envoyé à son adresse", MembreResource::accesRedonne($compte->fresh()))
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_e_mail_qui_ne_peut_plus_partir_au_moment_de_l_envoi_previent_le_proprietaire`

- **Ligne** : 675
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()`, `administrateur()` ; horloge : `$this->travelTo(self::aParis('2026-11-03 10:00:00'))` ; `$this->travelTo(self::aParis('2026-11-10 10:00:01'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->declarerSonExpertComptable($magasin)` ; `app(EnvoiDesLiensDesExpertsComptables::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame($envoyes, count(Mail::sent(LienDuMotDePasseDeLExpertComptableMail::class)))
3. $this->assertCount(2, $avis)
4. $this->assertStringContainsString("Le lien de Marc Petit n'est pas parti", (string) $avis->first()->data['body'])
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_chaque_lien_compte_dans_les_e_mails_du_proprietaire`

- **Ligne** : 695
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()`, `ajouterUnExpertComptable()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->declarerSonExpertComptable($magasin)` ; `app(RedonnerLAccesAction::class)` ; `app(TenantContext::class)` ; `app(CorrigerLAdresseDeLExpertComptableAction::class)` ; `->handle($proprietaire, $ines->fresh(), 'ines@petit-associes.test', 'ines@petit-associes.test', 'password')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame(4, RateLimiter::attempts($cle))
3. $this->assertThrows(fn () => $this->ajouterUnExpertComptable($magasin->societe, 'Paul Roux', 'paul.roux@petit-associes.test'), LogicException::class, 'Trop d\'e-mails envoyés en une heure')
4. $this->assertSame($envoyes, count(Mail::sent(LienDuMotDePasseDeLExpertComptableMail::class)))
5. $this->assertSame(0, User::query()->where('name', 'Paul Roux')->count())
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_premiere_connexion_de_l_expert_comptable_previent_le_proprietaire`

- **Ligne** : 718
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->declarerSonExpertComptable($magasin)` ; `$this->post(route('experts-comptables.lien.choisir', ['jeton' => $this->jetonDuDernierLienDExpertComptable()]), ['password' => self::MOT_DE_PASSE_CHO…` ; `app(SuiviDesConnexions::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertRedirect()
3. $this->assertCount(1, $avis)
4. $this->assertSame("{$compte->name} s'est connecté à son compte pour la première fois.", $avis->sole()->data['body'])
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
