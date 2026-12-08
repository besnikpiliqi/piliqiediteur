# `tests/Feature/ProcessusConcurrentTest.php`

- **Sort du fichier** : garder
- **Module** : tests généraux (2)
- **Objet** : Outillage et protections communs.
- **Tests** : 2 ; **assertions** (développées dans les aides) : 16 ; sorts : garder 2

## `test_un_processus_bloque_au_dela_de_sa_limite_echoue_avec_l_etat_de_la_base_et_sa_sortie`

- **Ligne** : 25
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Feature/Concurrence/HarnaisConcurrenceTest` · `test_deux_processus_reels_se_croisent_sur_postgresql`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `VERROU`.
- **Geste** : `DB::select('select pg_advisory_lock(?)', [self::VERROU])` ; `DB::select('select pg_advisory_unlock(?)', [self::VERROU])`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (10) :

~~~~~
1. $this->fail("Au bout de {$limite} s, l'autre processus tourne sans attendre de verrou que tient le test : l'opération concurrente ne passerait pas après celle du test.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::attendreQueLeProcessusAttendeUnVerrou()
2. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::attendreLeProcessusConcurrent()
3. $this->assertNotNull($echec, 'Le processus bloqué aurait dû faire échouer l\'attente.')
4. $this->assertStringContainsString('L\'autre processus n\'a pas fini en 2 s.', $echec)
5. $this->assertMatchesRegularExpression('/attente Lock\/advisory, bloquée par \{\d+\} : select pg_advisory_lock/', $echec)
6. $this->assertMatchesRegularExpression('/- pid \d+ attend un verrou advisory ExclusiveLock/', $echec)
7. $this->assertMatchesRegularExpression('/amorçage : \d+ ms\nconnexion à la base : \d+ ms/', $echec)
8. $this->assertFalse($processus->running())
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_processus_qui_n_attend_aucun_verrou_fait_echouer_l_attente_du_verrou`

- **Ligne** : 51
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Feature/Concurrence/HarnaisConcurrenceTest` · `test_deux_processus_reels_se_croisent_sur_postgresql`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (6) :

~~~~~
1. $this->fail("Au bout de {$limite} s, l'autre processus tourne sans attendre de verrou que tient le test : l'opération concurrente ne passerait pas après celle du test.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::attendreQueLeProcessusAttendeUnVerrou()
2. $this->assertNotNull($echec, 'Un processus qui n\'attend aucun verrou ne doit pas laisser le test continuer comme s\'il l\'attendait.')
3. $this->assertStringContainsString('Au bout de 2 s, l\'autre processus tourne sans attendre de verrou que tient le test', $echec)
4. $this->assertFalse($processus->running())
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
