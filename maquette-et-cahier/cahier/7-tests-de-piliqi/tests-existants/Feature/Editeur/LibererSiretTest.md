# `tests/Feature/Editeur/LibererSiretTest.php`

- **Sort du fichier** : adapter
- **Module** : 19 (7)
- **Objet** : Procédures de l'éditeur.
- **Tests** : 7 ; **assertions** (développées dans les aides) : 97 ; sorts : adapter 6, garder 1

## `test_un_siret_saisi_par_erreur_libere_sert_au_magasin_qui_doit_le_porter`

- **Ligne** : 64
- **Sort** : adapter
- **Module** : 19
- **Clé** : à reprendre par le module 19
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `proprietaireDe()`, `creerLeMagasinSur()` ; horloge : `$this->travelTo(self::aParis('2026-11-02 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ChangerSiretAction::class)` ; `->handle($this->proprietaireDe($boutique), $boutique->fresh(), substr($bonSiret, 9), 'password')` ; `$this->creerLeMagasinSur($societe, $siretErrone)` ; `app(LibererUnSiretSaisiParErreurAction::class)` ; `->handle($societe->fresh(), $siretErrone, $this->editeur())`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (13) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => $this->creerLeMagasinSur($societe, $siretErrone), fn (ValidationException $refus): bool => $refus->errors() === ['nic' => [SiretsDesMagasins::MESSAGE_SIRET_RESERVE]],)
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ LibererSiretTest::prouverLaRemiseDuCourrier() → TestCase::codeDuCourrier()
4. $this->assertFalse(SiretsDesMagasins::estReserve($siretErrone))
5. $this->assertSame(['editeur', ['motif' => LibererUnSiretSaisiParErreurAction::MOTIF, 'siret' => $siretErrone]], [$entree->origine, $entree->nouvelles_valeurs])
6. $this->assertSame($signatures, $this->signaturesDuRegistre($boutique))
7. $this->assertSame(1, User::query() ->where('societe_id', $societe->id) ->where('role_societe', RoleSociete::Proprietaire->value) ->where('statut', StatutCompte::Actif->value) ->count()) ⟵ TestCase::assertUnSeulProprietaireActif()
8. $this->assertUnSeulProprietaireActif($societe)
9. $this->assertSame($siretErrone, (string) $entrepot->siret)
10. $this->assertTrue(SiretsDesMagasins::estReserve($siretErrone))
11. $this->assertSame($bonSiret, (string) $boutique->fresh()->siret)
12. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
13. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_code_de_liberation_ne_vaut_que_pour_son_siret_une_fois_et_trente_jours`

- **Ligne** : 97
- **Sort** : adapter
- **Module** : 19
- **Clé** : à reprendre par le module 19
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-11-02 10:00:00'))` ; `$this->travelTo(self::aParis('2026-11-03 10:00:00'))` ; `$this->travelTo(self::aParis('2026-12-03 10:00:01'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ChangerSiretAction::class)` ; `->handle($this->proprietaireDe($boutique), $boutique->fresh(), substr($second, 9), 'password')` ; `->handle($this->proprietaireDe($boutique), $boutique->fresh(), substr(IdentifiantsInsee::avecSaCle($societe->siren.'0008'), 9), 'password')` ; `app(LibererUnSiretSaisiParErreurAction::class)` ; `->handle($societe->fresh(), $second, $this->editeur())` ; `->handle($societe->fresh(), $premier, $this->editeur())`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (11) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ LibererSiretTest::prouverLaRemiseDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertThrows(fn () => app(LibererUnSiretSaisiParErreurAction::class)->handle($societe->fresh(), $second, $this->editeur()), VerificationRefuseeException::class, LibererUnSiretSaisiParErreurAction::MESSAGE_SANS_CODE)
4. $this->assertThrows(fn () => app(LibererUnSiretSaisiParErreurAction::class)->handle($societe->fresh(), $second, $this->editeur()), VerificationRefuseeException::class, LibererUnSiretSaisiParErreurAction::MESSAGE_SANS_CODE)
5. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ LibererSiretTest::prouverLaRemiseDuCourrier() → TestCase::codeDuCourrier()
6. $this->assertThrows(fn () => app(LibererUnSiretSaisiParErreurAction::class)->handle($societe->fresh(), $second, $this->editeur()), VerificationRefuseeException::class, LibererUnSiretSaisiParErreurAction::MESSAGE_SANS_CODE)
7. $this->assertFalse(SiretsDesMagasins::estReserve($premier))
8. $this->assertTrue(SiretsDesMagasins::estReserve($second))
9. $this->assertCount(1, $this->entreesDAudit($societe, ActionAuditee::SiretLibere))
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_siret_d_un_magasin_cede_se_libere`

- **Ligne** : 125
- **Sort** : adapter
- **Module** : 19
- **Clé** : à reprendre par le module 19
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-11-02 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `app(FermerMagasinAction::class)` ; `->handle($this->proprietaireDe($magasin), $magasin->fresh(), MotifFermeture::Cession, 'password', $magasin->nom)` ; `app(LibererUnSiretSaisiParErreurAction::class)` ; `->handle($societe->fresh(), $siret, $this->editeur())`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ LibererSiretTest::prouverLaRemiseDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertFalse(SiretsDesMagasins::estReserve($siret))
4. $this->assertTrue($magasin->fresh()->aEteCede())
5. $this->assertNotNull($magasin->fresh()->siret_libere_le)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_liberation_d_un_siret_ne_s_efface_ni_ne_change_en_base`

- **Ligne** : 148
- **Sort** : adapter
- **Module** : 19
- **Clé** : à reprendre par le module 19
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-11-02 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `app(FermerMagasinAction::class)` ; `->handle($this->proprietaireDe($magasin), $magasin->fresh(), MotifFermeture::Cession, 'password', $magasin->nom)` ; `app(LibererUnSiretSaisiParErreurAction::class)` ; `->handle($societe->fresh(), $siret, $this->editeur())` ; `DB::table('magasins')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ LibererSiretTest::prouverLaRemiseDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('magasins')->where('id', $magasin->id)->update(['siret_libere_le' => $autreValeur])), QueryException::class, 'magasins.siret_libere_le : valeur figée, changement refusé',)
4. $this->assertNotNull($libereLe)
5. $this->assertSame($libereLe, DB::table('magasins')->where('id', $magasin->id)->value('siret_libere_le'))
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_commande_libere_le_siret_et_refuse_sans_confirmation_ni_deux_operateurs_authentifies`

- **Ligne** : 177
- **Sort** : adapter
- **Module** : 19
- **Clé** : à reprendre par le module 19
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-11-02 10:00:00'))` ; comptes : ceux des aides, ou aucun ; constantes lues : `JUSTIFICATION`, `PIECE`.
- **Geste** : `app(ChangerSiretAction::class)` ; `->handle($this->proprietaireDe($boutique), $boutique->fresh(), substr(IdentifiantsInsee::avecSaCle($societe->siren.'0007'), 9), 'password')` ; `$this->lancerUneProcedureDeLEditeur('editeur:siret:liberer', $societe, [...$parametres, '--confirmer' => '000000018'], [])` ; `$this->lancerUneProcedureDeLEditeur('editeur:siret:liberer', $societe, [...$parametres, '--confirmer' => null, '--no-interaction' => true], [])` ; `$this->lancerUneProcedureDeLEditeur('editeur:siret:liberer', $societe, [...$parametres, '--no-interaction' => true], [])` ; `$this->lancerUneProcedureDeLEditeur('editeur:siret:liberer', $societe, $parametres, [['mallory', 'secret-de-mallory']], 2)` ; `$this->lancerUneProcedureDeLEditeur('editeur:siret:liberer', $societe, $parametres, [['bruno', 'secret-de-bruno'], ['bruno', 'secret-de-bruno']], 2)` ; `$this->lancerUneProcedureDeLEditeur('editeur:siret:liberer', $societe, $parametres, [['alice', 'secret-d-alice'], ['bruno', 'secret-de-bruno']], 2)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (34) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ LibererSiretTest::prouverLaRemiseDuCourrier() → TestCase::codeDuCourrier()
3. $pendante->expectsQuestion("Nom de l'opérateur{$suffixe}", $nom) ⟵ TestCase::lancerUneProcedureDeLEditeur()
4. ->expectsQuestion("Secret de l'opérateur{$suffixe}", $secret) ⟵ TestCase::lancerUneProcedureDeLEditeur()
5. ->expectsOutputToContain('Confirmation absente ou différente : rien n\'est fait.')
6. ->assertFailed()
7. $pendante->expectsQuestion("Nom de l'opérateur{$suffixe}", $nom) ⟵ TestCase::lancerUneProcedureDeLEditeur()
8. ->expectsQuestion("Secret de l'opérateur{$suffixe}", $secret) ⟵ TestCase::lancerUneProcedureDeLEditeur()
9. ->expectsOutputToContain('Confirmation absente ou différente : rien n\'est fait.')
10. ->assertFailed()
11. $pendante->expectsQuestion("Nom de l'opérateur{$suffixe}", $nom) ⟵ TestCase::lancerUneProcedureDeLEditeur()
12. ->expectsQuestion("Secret de l'opérateur{$suffixe}", $secret) ⟵ TestCase::lancerUneProcedureDeLEditeur()
13. ->expectsOutputToContain('ne se lance que dans un terminal interactif')
14. ->assertFailed()
15. $pendante->expectsQuestion("Nom de l'opérateur{$suffixe}", $nom) ⟵ TestCase::lancerUneProcedureDeLEditeur()
16. ->expectsQuestion("Secret de l'opérateur{$suffixe}", $secret) ⟵ TestCase::lancerUneProcedureDeLEditeur()
17. ->expectsOutputToContain(RegistreDesOperateurs::MESSAGE_REFUS)
18. ->assertFailed()
19. $pendante->expectsQuestion("Nom de l'opérateur{$suffixe}", $nom) ⟵ TestCase::lancerUneProcedureDeLEditeur()
20. ->expectsQuestion("Secret de l'opérateur{$suffixe}", $secret) ⟵ TestCase::lancerUneProcedureDeLEditeur()
21. ->expectsOutputToContain('Cette procédure exige deux opérateurs distincts : rien n\'est fait.')
22. ->assertFailed()
23. $this->assertTrue(SiretsDesMagasins::estReserve($siretErrone))
24. $this->assertSame([], $this->entreesDAudit($societe, ActionAuditee::SiretLibere))
25. $pendante->expectsQuestion("Nom de l'opérateur{$suffixe}", $nom) ⟵ TestCase::lancerUneProcedureDeLEditeur()
26. ->expectsQuestion("Secret de l'opérateur{$suffixe}", $secret) ⟵ TestCase::lancerUneProcedureDeLEditeur()
27. ->expectsOutputToContain("SIRET {$siretErrone} libéré (magasin {$boutique->code}) : il peut se réserver pour le magasin qui doit le porter.")
28. ->assertSuccessful()
29. $this->assertFalse(SiretsDesMagasins::estReserve($siretErrone))
30. $this->assertSame(['alice', 'bruno'], $entree->operateur['operateurs'])
31. $this->assertSame(1, User::query() ->where('societe_id', $societe->id) ->where('role_societe', RoleSociete::Proprietaire->value) ->where('statut', StatutCompte::Actif->value) ->count()) ⟵ TestCase::assertUnSeulProprietaireActif()
32. $this->assertUnSeulProprietaireActif($societe)
33. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
34. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_siret_d_un_magasin_ouvert_ne_se_libere_pas_ni_sans_le_code_ni_sans_deux_operateurs`

- **Ligne** : 218
- **Sort** : adapter
- **Module** : 19
- **Clé** : à reprendre par le module 19
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-11-02 10:00:00'))` ; comptes : ceux des aides, ou aucun ; constantes lues : `JUSTIFICATION`, `PIECE`.
- **Geste** : `app(LibererUnSiretSaisiParErreurAction::class)` ; `->handle($societe->fresh(), $siret, $this->editeur())` ; `->handle($societe->fresh(), $siret, new InterventionDeLEditeur(self::JUSTIFICATION, self::PIECE, ['alice']))` ; `->handle($societe->fresh(), IdentifiantsInsee::avecSaCle($societe->siren.'00099'), $this->editeur())`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => app(LibererUnSiretSaisiParErreurAction::class)->handle($societe->fresh(), $siret, $this->editeur()), VerificationRefuseeException::class, LibererUnSiretSaisiParErreurAction::MESSAGE_SANS_CODE)
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ LibererSiretTest::prouverLaRemiseDuCourrier() → TestCase::codeDuCourrier()
4. $this->assertThrows(fn () => app(LibererUnSiretSaisiParErreurAction::class)->handle($societe->fresh(), $siret, new InterventionDeLEditeur(self::JUSTIFICATION, self::PIECE, ['alice'])), VerificationRefuseeException::class, LibererUnSiretSaisiParErreurAction::MESSAGE_DEUX_OPERATEURS)
5. $this->assertThrows(fn () => app(LibererUnSiretSaisiParErreurAction::class)->handle($societe->fresh(), $siret, $this->editeur()), LogicException::class, LibererUnSiretSaisiParErreurAction::MESSAGE_ENCORE_UTILISE)
6. $this->assertThrows(fn () => app(LibererUnSiretSaisiParErreurAction::class)->handle($societe->fresh(), IdentifiantsInsee::avecSaCle($societe->siren.'00099'), $this->editeur()), LogicException::class, LibererUnSiretSaisiParErreurAction::MESSAGE_PAS_RESERVE)
7. $this->assertTrue(SiretsDesMagasins::estReserve($siret))
8. $this->assertSame([], $this->entreesDAudit($societe, ActionAuditee::SiretLibere))
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_courrier_de_liberation_designe_son_siret_et_part_a_son_titulaire`

- **Ligne** : 240
- **Sort** : garder
- **Module** : 19
- **Clé** : à reprendre par le module 19
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-11-02 10:00:00'))` ; comptes : ceux des aides, ou aucun ; constantes lues : `JUSTIFICATION`, `PIECE`.
- **Geste** : `$this->lancerUneProcedureDeLEditeur('editeur:courrier:envoyer', $societe, $parametres, [])` ; `app(EnvoyerCodeDeConfirmationAction::class)` ; `$this->lancerUneProcedureDeLEditeur('editeur:courrier:envoyer', $societe, [...$parametres, '--confirmer' => $siret], [['alice', 'secret-d-alice']])` ; `app(TenantContext::class)`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (15) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $pendante->expectsQuestion("Nom de l'opérateur{$suffixe}", $nom) ⟵ TestCase::lancerUneProcedureDeLEditeur()
3. ->expectsQuestion("Secret de l'opérateur{$suffixe}", $secret) ⟵ TestCase::lancerUneProcedureDeLEditeur()
4. ->expectsOutputToContain("Il part à la société elle-même (SIREN {$societe->siren}), titulaire de ce SIRET ; destinataire officiel : Jeanne DUPONT, ENTREPRISE {$societe->siren}")
5. ->expectsQuestion("Retapez le SIRET à libérer {$siret} pour confirmer", (string) $societe->siren)
6. ->assertFailed()
7. $this->assertThrows(fn () => app(EnvoyerCodeDeConfirmationAction::class)->parLEditeur($societe->fresh(), MotifCode::LiberationSiret, $this->editeur(), siretALiberer: IdentifiantsInsee::avecSaCle($societe->siren.'00099')), VerificationRefuseeException::class, EnvoyerCodeDeConfirmationAction::MESSAGE_SIRET_A_LIBERER)
8. $this->assertThrows(fn () => app(EnvoyerCodeDeConfirmationAction::class)->parLEditeur($societe->fresh(), MotifCode::LiberationSiret, $this->editeur()), VerificationRefuseeException::class, EnvoyerCodeDeConfirmationAction::MESSAGE_SIRET_A_LIBERER)
9. $pendante->expectsQuestion("Nom de l'opérateur{$suffixe}", $nom) ⟵ TestCase::lancerUneProcedureDeLEditeur()
10. ->expectsQuestion("Secret de l'opérateur{$suffixe}", $secret) ⟵ TestCase::lancerUneProcedureDeLEditeur()
11. ->expectsOutputToContain('Courrier parti')
12. ->assertSuccessful()
13. $this->assertSame([(string) $societe->siren, $siret], [$courrier->siren, $courrier->siret])
14. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
15. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
