# `tests/Feature/Tenancy/LitteralSqlTest.php`

- **Sort du fichier** : garder
- **Module** : tests généraux (4)
- **Objet** : Outils techniques communs.
- **Tests** : 4 ; **assertions** (développées dans les aides) : 15 ; sorts : garder 4

## `test_postgresql_relit_tel_quel_le_texte_ecrit_entre_dollars`

- **Ligne** : 19
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Unit/Tenancy/ContournementsTest` · `test_chaque_contournement_est_une_lecture_permise`
- **Entrée à créer** : `tests/Feature/Tenancy/LitteralSqlTest` · `test_postgresql_relit_tel_quel_le_texte_ecrit_entre_dollars` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `DB::selectOne('SELECT '.LitteralSql::de('une pièce ne s\'efface que d\'un brouillon \\ ; fin').' AS texte')`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (4) :

~~~~~
1. $this->assertSame('$texte$une pièce ne s\'efface que d\'un brouillon \\ ; fin$texte$', LitteralSql::de('une pièce ne s\'efface que d\'un brouillon \\ ; fin'))
2. $this->assertSame('une pièce ne s\'efface que d\'un brouillon \\ ; fin', $relu->texte)
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_corps_d_une_fonction_entre_dollars_garde_le_texte_tel_quel`

- **Ligne** : 27
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Unit/Tenancy/ContournementsTest` · `test_chaque_contournement_est_une_lecture_permise`
- **Entrée à créer** : `tests/Feature/Tenancy/LitteralSqlTest` · `test_le_corps_d_une_fonction_entre_dollars_garde_le_texte_tel_quel` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `DB::unprepared('CREATE FUNCTION pg_temp.litteral_entre_dollars() RETURNS text LANGUAGE sql AS $$ SELECT '.LitteralSql::de('l\'apostrophe et la barre …` ; `DB::selectOne('SELECT pg_temp.litteral_entre_dollars() AS texte')`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (3) :

~~~~~
1. $this->assertSame('l\'apostrophe et la barre \\', $relu->texte)
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_texte_qui_contient_un_dollar_est_refuse`

- **Ligne** : 41
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Unit/Tenancy/ContournementsTest` · `test_chaque_contournement_est_une_lecture_permise`
- **Entrée à créer** : `tests/Feature/Tenancy/LitteralSqlTest` · `test_un_texte_qui_contient_un_dollar_est_refuse` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (4) :

~~~~~
1. $this->expectException(InvalidArgumentException::class)
2. $this->expectExceptionMessage(LitteralSql::REFUS_DOLLAR)
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_texte_vide_est_refuse`

- **Ligne** : 53
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Unit/Tenancy/ContournementsTest` · `test_chaque_contournement_est_une_lecture_permise`
- **Entrée à créer** : `tests/Feature/Tenancy/LitteralSqlTest` · `test_un_texte_vide_est_refuse` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (4) :

~~~~~
1. $this->expectException(InvalidArgumentException::class)
2. $this->expectExceptionMessage(LitteralSql::REFUS_VIDE)
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
