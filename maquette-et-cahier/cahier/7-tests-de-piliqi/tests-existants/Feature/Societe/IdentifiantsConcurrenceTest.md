# `tests/Feature/Societe/IdentifiantsConcurrenceTest.php`

- **Sort du fichier** : adapter
- **Module** : 1 (4)
- **Objet** : Société, établissements, équipe, comptes et journal d'audit.
- **Tests** : 4 ; **assertions** (développées dans les aides) : 41 ; sorts : adapter 4

## `test_deux_creations_simultanees_dans_deux_societes_qui_tirent_le_meme_identifiant_aboutissent_toutes_deux`

- **Ligne** : 54
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/IdentifiantDeConnexionConcurrenceTest` · `test_deux_tirages_du_meme_identifiant`
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `VALEUR_DISPUTEE`, `VALEUR_DE_REPLI`.
- **Geste** : `app(TenantContext::class)` ; `app(CreerMembreAction::class)` ; `->handle(User::query()->findOrFail($autreProprietaireId), $magasin, ['name' => 'Second'], RoleMagasin::Vendeur)` ; `->handle($this->proprietaireDe($magasin), $magasin, ['name' => 'Premier'], RoleMagasin::Vendeur)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (11) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
3. $this->fail("Au bout de {$limite} s, l'autre processus tourne sans attendre de verrou que tient le test : l'opération concurrente ne passerait pas après celle du test.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ IdentifiantsConcurrenceTest::concurrencerDesQueLaRequeteVerrouille() → TestCase::attendreQueLeProcessusAttendeUnVerrou()
4. $this->assertInstanceOf(InvokedProcess::class, $concurrente) ⟵ IdentifiantsConcurrenceTest::attendreLaReussite()
5. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ IdentifiantsConcurrenceTest::attendreLaReussite() → TestCase::attendreLeProcessusConcurrent()
6. $this->assertTrue($resultat->successful(), $resultat->errorOutput()) ⟵ IdentifiantsConcurrenceTest::attendreLaReussite()
7. $this->assertSame([(string) self::VALEUR_DISPUTEE, (string) self::VALEUR_DE_REPLI], [$premier->identifiantDeConnexion(), $second->identifiantDeConnexion()])
8. $this->assertSame([(int) $magasin->societe_id, (int) $autre->societe_id], [(int) $premier->societe_id, (int) $second->societe_id])
9. $this->assertSame(1, Affectation::query()->withoutGlobalScopes()->where('user_id', $second->id)->count())
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_deux_creations_simultanees_du_meme_jeton_ne_creent_qu_un_compte`

- **Ligne** : 84
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/IdentifiantDeConnexionConcurrenceTest` · `test_deux_tirages_du_meme_identifiant`
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `app(CreerMembreAction::class)` ; `->handle(User::query()->findOrFail($proprietaireId), $magasin, ['name' => 'Paul Martin'], RoleMagasin::Vendeur, null, $jeton)` ; `->handle($proprietaire, $magasin, ['name' => 'Paul Martin'], RoleMagasin::Vendeur, null, $jeton)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->fail("Au bout de {$limite} s, l'autre processus tourne sans attendre de verrou que tient le test : l'opération concurrente ne passerait pas après celle du test.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::concurrencerDesQueLeRegistreEstVerrouille() → TestCase::attendreQueLeProcessusAttendeUnVerrou()
3. $this->assertInstanceOf(InvokedProcess::class, $concurrente)
4. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::attendreLeProcessusConcurrent()
5. $this->assertTrue($resultat->successful(), $resultat->errorOutput())
6. $this->assertSame((string) $compte->id, $resultat->output())
7. $this->assertSame(1, User::query()->where('societe_id', $magasin->societe_id)->where('name', 'Paul Martin')->count())
8. $this->assertSame(1, Identifiant::query()->withoutGlobalScopes()->where('jeton_de_creation', $jeton)->count())
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_deux_retrogradations_simultanees_d_un_administrateur_n_ecrivent_qu_un_magasin_de_rattachement`

- **Ligne** : 115
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/IdentifiantDeConnexionConcurrenceTest` · `test_deux_tirages_du_meme_identifiant`
- **Entrée à créer** : `tests/Feature/Societe/IdentifiantsConcurrenceTest` · `test_deux_retrogradations_simultanees_d_un_administrateur_n_ecrivent_qu_un_etablissement_de_rattachement` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `proprietaireDe()`, `administrateur()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ChangerLeRoleDeSocieteAction::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->fail("Au bout de {$limite} s, l'autre processus tourne sans attendre de verrou que tient le test : l'opération concurrente ne passerait pas après celle du test.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::concurrencerDesQueLeRegistreEstVerrouille() → TestCase::attendreQueLeProcessusAttendeUnVerrou()
3. $this->assertStringContainsString(ChangerLeRoleDeSocieteAction::MESSAGE_DEJA_CE_ROLE, $this->attendreLEchec($concurrente))
4. $this->assertInstanceOf(InvokedProcess::class, $concurrente) ⟵ IdentifiantsConcurrenceTest::attendreLEchec()
5. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ IdentifiantsConcurrenceTest::attendreLEchec() → TestCase::attendreLeProcessusConcurrent()
6. $this->assertFalse($resultat->successful(), 'L\'opération concurrente aurait dû être refusée.') ⟵ IdentifiantsConcurrenceTest::attendreLEchec()
7. $this->assertSame([RoleSociete::Membre, (int) $magasin->id], [$administrateur->refresh()->role_societe, (int) $administrateur->magasinDeSonIdentifiant()?->id])
8. $this->assertSame([(int) $magasin->id], Affectation::query()->where('user_id', $administrateur->id)->pluck('magasin_id')->map(fn ($id): int => (int) $id)->all())
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_des_creations_simultanees_d_un_meme_auteur_ne_depassent_pas_la_limite_du_jour`

- **Ligne** : 141
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/IdentifiantDeConnexionConcurrenceTest` · `test_deux_tirages_du_meme_identifiant`
- **Entrée à créer** : `tests/Feature/Societe/IdentifiantsConcurrenceTest` · `test_des_creations_simultanees_d_un_meme_auteur_ne_depassent_pas_la_limite_du_jour` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : fabriques : `User (membreDe)` ; aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-10-12 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `app(CreerMembreAction::class)` ; `->handle(User::query()->findOrFail($proprietaireId), $magasin, ['name' => 'Second'], RoleMagasin::Vendeur, null, (string) Str::uuid())` ; `->handle($proprietaire, $magasin, ['name' => 'Premier'], RoleMagasin::Vendeur, null, (string) Str::uuid())`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->fail("Au bout de {$limite} s, l'autre processus tourne sans attendre de verrou que tient le test : l'opération concurrente ne passerait pas après celle du test.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::concurrencerDesQueLeRegistreEstVerrouille() → TestCase::attendreQueLeProcessusAttendeUnVerrou()
3. $this->assertStringContainsString(CreationDesComptes::messageDeLaLimite($limite), $this->attendreLEchec($concurrente))
4. $this->assertInstanceOf(InvokedProcess::class, $concurrente) ⟵ IdentifiantsConcurrenceTest::attendreLEchec()
5. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ IdentifiantsConcurrenceTest::attendreLEchec() → TestCase::attendreLeProcessusConcurrent()
6. $this->assertFalse($resultat->successful(), 'L\'opération concurrente aurait dû être refusée.') ⟵ IdentifiantsConcurrenceTest::attendreLEchec()
7. $this->assertSame($limite, User::query()->where('cree_par', $proprietaire->id)->count())
8. $this->assertFalse(User::query()->where('name', 'Second')->exists())
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
