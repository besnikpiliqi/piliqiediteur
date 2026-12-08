# `tests/Feature/Demonstration/LienDeLaDemonstrationTest.php`

- **Sort du fichier** : retirer
- **Module** : 19 (3)
- **Objet** : Site de démonstration (copies, bases modèles, lien, messages signés) : supprimé par le premier lot.
- **Tests** : 3 ; **assertions** (développées dans les aides) : 25 ; sorts : retirer 3

## `test_le_lien_a_256_bits_en_base64url_et_la_base_ne_garde_que_son_empreinte`

- **Ligne** : 47
- **Sort** : retirer
- **Module** : 19
- **Clé** : —
- **Données de départ** : préparation : setUp ; aides : `proprietaireDe()`, `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(DemanderUneDemonstrationAction::class)` ; `->handle($proprietaire, $jeton, null)` ; `app(TenantContext::class)` ; `app(RenouvelerLeLienDeLaDemonstrationAction::class)` ; `->handle($proprietaire, 'password', (string) Str::uuid())`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertMatchesRegularExpression('/^[A-Za-z0-9_-]{43}$/', $lien)
3. $this->assertSame(32, strlen((string) base64_decode(strtr($lien, '-_', '+/'), true)))
4. $this->assertSame([], $this->colonnesQuiContiennent($lien), 'Le lien ne s\'écrit nulle part dans la base.')
5. $this->assertSame(Demonstration::empreinteDuLien((string) $renouvelee->lien), Demonstration::query()->withoutGlobalScopes()->value('empreinte_du_lien'))
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_carte_rend_le_lien_dans_la_seule_reponse_du_geste_sans_cache_et_jamais_dans_son_instantane`

- **Ligne** : 68
- **Sort** : retirer
- **Module** : 19
- **Clé** : —
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($proprietaire)`.
- **Geste** : `Livewire::test(MaDemonstration::class, ['societe' => $magasin->societe])` ; `->callAction('creer')` ; `->call('$refresh')` ; `->set(AjouterLesEnTetesDeSecurite::SANS_CACHE, true)` ; `(new AjouterLesEnTetesDeSecurite)` ; `->handle($requete, fn (): Response => new Response('ok'))`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertMatchesRegularExpression('~^'.preg_quote(self::ORIGINE_DE_LA_DEMONSTRATION, '~').'/d#[A-Za-z0-9_-]{43}$~', $adresse)
3. $this->assertTrue(request()->attributes->get(AjouterLesEnTetesDeSecurite::SANS_CACHE))
4. $this->assertStringNotContainsString($lien, (string) json_encode($carte->snapshot))
5. $this->assertStringNotContainsString($lien, (string) json_encode($suivante->snapshot))
6. $this->assertSame([], $this->colonnesQuiContiennent($lien))
7. $this->assertStringContainsString('no-store', (string) $reponse->headers->get('Cache-Control'))
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_travail_de_l_e_mail_est_chiffre_et_ne_laisse_aucune_ligne_apres_son_dernier_echec`

- **Ligne** : 93
- **Sort** : retirer
- **Module** : 19
- **Clé** : —
- **Données de départ** : préparation : setUp ; aides : `proprietaireDe()`, `ouvrirUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-11-18 10:00:00'))` ; `$this->travelTo(self::aParis('2026-11-18 '.$heure))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(DemanderUneDemonstrationAction::class)` ; `->handle($proprietaire, null, null)` ; `Artisan::call('queue:work', ['connection' => 'database', '--queue' => 'demonstration', '--once' => true, '--sleep' => 0, '--tries' => 3])`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (9) :

~~~~~
1. $this->assertContains(ShouldBeEncrypted::class, class_implements(EnvoyerLeLienDeLaDemonstration::class))
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
3. $this->assertSame([], $this->colonnesQuiContiennent((string) $creee->lien), 'La table jobs ne garde le lien que chiffré.')
4. $this->assertGreaterThan(0, DB::table('jobs')->where('queue', 'demonstration')->count())
5. $this->assertSame(0, DB::table('failed_jobs')->count())
6. $this->assertSame(0, DB::table('jobs')->where('payload', 'like', '%EnvoyerLeLienDeLaDemonstration%')->count())
7. $this->assertContains(EnvoyerLeLienDeLaDemonstration::MESSAGE_NON_PARTI, $avis)
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
