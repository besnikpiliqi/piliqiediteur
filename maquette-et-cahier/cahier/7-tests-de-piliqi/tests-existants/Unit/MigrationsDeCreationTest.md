# `tests/Unit/MigrationsDeCreationTest.php`

- **Sort du fichier** : garder
- **Module** : tests généraux (2)
- **Objet** : Une seule migration de création par table.
- **Tests** : 2 ; **assertions** (développées dans les aides) : 2 ; sorts : garder 2

## `test_chaque_table_est_definie_par_sa_seule_migration_de_creation`

- **Ligne** : 30
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Feature/Tenancy/SchemaReelTest` · `test_chaque_table_est_dans_regles_d_isolation`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (1) :

~~~~~
1. $this->assertSame([], $fautes)
~~~~~

## `test_la_regle_refuse_une_migration_qui_change_une_table_d_une_autre`

- **Ligne** : 66
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Feature/Tenancy/SchemaReelTest` · `test_chaque_table_est_dans_regles_d_isolation`
- **Données de départ** : préparation : DataProvider ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (1) :

~~~~~
1. $this->assertSame($attendues, self::fautesDeLaMigration($nom, $code, self::tablesCreees($code)))
~~~~~
