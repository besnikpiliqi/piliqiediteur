# `tests/Feature/CaisseSecurisee/DeclencheursDeProtectionTest.php`

- **Sort du fichier** : adapter
- **Module** : 6 (3)
- **Objet** : Caisse sécurisée : registre, signature, JET, intégrité.
- **Tests** : 3 ; **assertions** (développées dans les aides) : 11 ; sorts : adapter 1, garder 2

## `test_une_table_protegee_ne_se_vide_pas`

- **Ligne** : 68
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : DataProvider ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `DB::table('table_protegee')`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (4) :

~~~~~
1. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('table_protegee')->truncate()), QueryException::class, 'table_protegee : ')
2. $this->assertSame(['conservée'], DB::table('table_protegee')->pluck('valeur')->all())
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_insertion_en_conflit_ne_reecrit_aucune_ligne_d_une_table_qui_refuse_toute_modification`

- **Ligne** : 92
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : DataProvider ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `DB::table('table_protegee')` ; `DB::statement("INSERT INTO table_protegee (id, valeur) VALUES (1, 'remplacée') ON CONFLICT (id) DO UPDATE SET valeur = excluded.valeur")`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (4) :

~~~~~
1. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::statement("INSERT INTO table_protegee (id, valeur) VALUES (1, 'remplacée') ON CONFLICT (id) DO UPDATE SET valeur = excluded.valeur")), QueryException::class, $refus,)
2. $this->assertSame(['conservée'], DB::table('table_protegee')->pluck('valeur')->all())
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_nom_de_table_qui_n_est_pas_un_identifiant_simple_est_refuse`

- **Ligne** : 111
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->assertThrows(fn () => DeclencheursDeProtection::ajoutSeul('enregistrements_fiscaux; DROP TABLE magasins'), InvalidArgumentException::class, 'Nom de table invalide pour un déclencheur : enregistrements_fiscaux; DROP TABLE magasins.',)
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
