# `tests/Feature/Societe/ConnexionsConcurrenceTest.php`

- **Sort du fichier** : adapter
- **Module** : 1 (3)
- **Objet** : Société, établissements, équipe, comptes et journal d'audit.
- **Tests** : 3 ; **assertions** (développées dans les aides) : 27 ; sorts : adapter 3

## `test_des_echecs_simultanes_sur_un_meme_identifiant_sont_tous_comptes`

- **Ligne** : 52
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/IdentifiantDeConnexionConcurrenceTest` · `test_deux_tirages_du_meme_identifiant`
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `ADRESSE_DU_MAGASIN`, `PROCESSUS`.
- **Geste** : `app(LimitationDesConnexions::class)` ; `DB::transaction(function () use ($cle, $echouer): array { DB::table('cache')->where('key', config('cache.prefix').$cle)->lockForUpdate()->sole(); $pr…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->fail("Les {$nombre} processus n'attendent pas tous le verrou du compteur.") ⟵ ConnexionsConcurrenceTest::attendreQueTantDeProcessusAttendentUnVerrou()
3. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::attendreLeProcessusConcurrent()
4. $this->assertTrue($resultat->successful(), $resultat->errorOutput())
5. $this->assertSame(self::PROCESSUS, $limitation->compteDe($cle))
6. $this->assertGreaterThan(0, $limitation->attente($saisie, self::ADRESSE_DU_MAGASIN, false))
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_des_connexions_reussies_simultanees_depuis_une_meme_adresse_ne_font_jamais_attendre`

- **Ligne** : 88
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/ConnexionTest` · `test_limite_de_debit_des_essais_de_connexion`
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `PROCESSUS`, `ADRESSE_DU_MAGASIN`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::attendreLeProcessusConcurrent()
3. $this->assertTrue($resultat->successful(), $resultat->errorOutput())
4. $this->assertSame(0, $limitation->attente($saisie, self::ADRESSE_DU_MAGASIN, false), $saisie)
5. $this->assertSame(0, $limitation->compteDe($limitation->cle('adresse', self::ADRESSE_DU_MAGASIN)))
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_connexion_concurrente_d_un_acces_redonne_ne_laisse_aucune_session_valable_avec_l_ancien_mot_de_passe`

- **Ligne** : 130
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/ConnexionTest` · `test_limite_de_debit_des_essais_de_connexion`
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `responsable()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(RedonnerLAccesAction::class)` ; `->handle($responsable, $vendeur, true, 'un-mot-de-passe-solide', (string) Str::uuid())` ; `$this->withSession([Auth::guard('web')->getName() => $vendeur->id, 'password_hash_web' => $empreinteDeLaSession])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (12) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::attendreLeProcessusConcurrent()
3. $this->assertInstanceOf(InvokedProcess::class, $concurrente)
4. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::attendreLeProcessusConcurrent()
5. $this->assertTrue($resultat->successful(), $resultat->errorOutput())
6. $this->assertNotSame($vendeur->refresh()->getAuthPassword(), $empreinteDeLaSession)
7. ->assertRedirect()
8. $this->assertGuest()
9. $this->assertFalse(Auth::guard('web')->validate(['login' => $saisie, 'password' => self::MOT_DE_PASSE_CHOISI]))
10. $this->assertTrue(Auth::guard('web')->validate(['login' => $saisie, 'password' => 'un-mot-de-passe-solide']))
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
