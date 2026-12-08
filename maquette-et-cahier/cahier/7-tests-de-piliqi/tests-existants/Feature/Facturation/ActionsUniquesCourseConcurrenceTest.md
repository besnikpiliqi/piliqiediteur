# `tests/Feature/Facturation/ActionsUniquesCourseConcurrenceTest.php`

- **Sort du fichier** : garder
- **Module** : tests généraux (3)
- **Objet** : Demandes répétées : jeton unique de chaque geste.
- **Tests** : 3 ; **assertions** (développées dans les aides) : 23 ; sorts : garder 3

## `test_la_demande_qui_perd_la_course_est_annulee_et_rend_le_resultat_de_l_autre`

- **Ligne** : 37
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Feature/Tenancy/DemandesRepeteesConcurrenceTest` · `test_deux_demandes_au_meme_jeton_n_ecrivent_qu_une_fois`
- **Données de départ** : aides : `uneAutreDemandeDuMemeJeton()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `PARAMETRES`, `ACTION`.
- **Geste** : `app(ActionsUniques::class)` ; `->executer($autre['jeton'], self::ACTION, Client::class, $auteur, self::PARAMETRES, static fn (): null => null, fn (): Client => $this->pendantLAutre…`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ActionsUniquesCourseConcurrenceTest::uneAutreDemandeDuMemeJeton() → TestCase::ouvrirUneSociete()
2. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ ActionsUniquesCourseConcurrenceTest::pendantLAutreDemande() → TestCase::attendreLeProcessusConcurrent()
3. $this->assertTrue($resultat->successful(), $resultat->errorOutput()) ⟵ ActionsUniquesCourseConcurrenceTest::pendantLAutreDemande()
4. $this->assertTrue($resultat->is($resultatDeLAutre))
5. $this->assertSame([0, 1], [Client::query()->where('nom', 'Client de la demande qui perd')->count(), ActionTraitee::query()->count()])
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_etape_qui_perd_la_course_est_annulee_et_rend_le_resultat_de_l_autre_deja_enregistre`

- **Ligne** : 47
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Feature/Tenancy/DemandesRepeteesConcurrenceTest` · `test_deux_demandes_au_meme_jeton_n_ecrivent_qu_une_fois`
- **Données de départ** : aides : `uneAutreDemandeDuMemeJeton()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `PARAMETRES`, `ACTION`.
- **Geste** : `app(ActionsUniques::class)`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ActionsUniquesCourseConcurrenceTest::uneAutreDemandeDuMemeJeton() → TestCase::ouvrirUneSociete()
2. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ ActionsUniquesCourseConcurrenceTest::pendantLAutreDemande() → TestCase::attendreLeProcessusConcurrent()
3. $this->assertTrue($resultat->successful(), $resultat->errorOutput()) ⟵ ActionsUniquesCourseConcurrenceTest::pendantLAutreDemande()
4. $this->assertInstanceOf(Client::class, $resultat['resultat'])
5. $this->assertTrue($resultat['resultat']->is($resultatDeLAutre))
6. $this->assertTrue($resultat['deja_enregistree'])
7. $this->assertSame([0, 1], [Client::query()->where('nom', 'Client de la demande qui perd')->count(), ActionTraitee::query()->count()])
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_demande_qui_perd_la_course_contre_une_demande_differente_est_refusee_et_annulee`

- **Ligne** : 59
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Feature/Tenancy/DemandesRepeteesConcurrenceTest` · `test_deux_demandes_au_meme_jeton_n_ecrivent_qu_une_fois`
- **Données de départ** : aides : `uneAutreDemandeDuMemeJeton()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `ACTION`, `PARAMETRES`.
- **Geste** : `app(ActionsUniques::class)` ; `->executer($autre['jeton'], self::ACTION, Client::class, $auteur, self::PARAMETRES, static fn (): null => null, fn (): Client => $this->pendantLAutre…`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ActionsUniquesCourseConcurrenceTest::uneAutreDemandeDuMemeJeton() → TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => app(ActionsUniques::class)->executer($autre['jeton'], self::ACTION, Client::class, $auteur, self::PARAMETRES, static fn (): null => null, fn (): Client => $this->pendantLAutreDemande($autre['operation'])), LogicException::class, ActionsUniques::REFUS,)
3. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ ActionsUniquesCourseConcurrenceTest::pendantLAutreDemande() → TestCase::attendreLeProcessusConcurrent()
4. $this->assertTrue($resultat->successful(), $resultat->errorOutput()) ⟵ ActionsUniquesCourseConcurrenceTest::pendantLAutreDemande()
5. $this->assertSame([0, 1], [Client::query()->where('nom', 'Client de la demande qui perd')->count(), ActionTraitee::query()->count()])
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
