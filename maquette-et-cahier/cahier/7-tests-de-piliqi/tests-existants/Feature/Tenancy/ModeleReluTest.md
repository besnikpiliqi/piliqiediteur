# `tests/Feature/Tenancy/ModeleReluTest.php`

- **Sort du fichier** : adapter
- **Module** : tests généraux (2)
- **Objet** : Outils techniques communs.
- **Tests** : 2 ; **assertions** (développées dans les aides) : 13 ; sorts : adapter 2

## `test_un_modele_est_relu_a_jour_avec_les_relations_demandees`

- **Ligne** : 20
- **Sort** : adapter
- **Module** : tests généraux
- **Clé** : `tests/Feature/Tenancy/ModelesEtScopesTest` · `test_chaque_modele_porte_le_trait_de_sa_portee`
- **Données de départ** : aides : `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `DB::table('magasins')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertNotSame($magasin, $relu)
3. $this->assertTrue($relu->is($magasin))
4. $this->assertSame('Mon Atelier', $relu->nom)
5. $this->assertSame('Ma Boutique', $magasin->nom)
6. $this->assertTrue($relu->relationLoaded('societe'))
7. $this->assertFalse(ModeleRelu::de($magasin)->relationLoaded('societe'))
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_modele_qui_n_existe_pas_en_base_est_refuse`

- **Ligne** : 35
- **Sort** : adapter
- **Module** : tests généraux
- **Clé** : `tests/Feature/Tenancy/ModelesEtScopesTest` · `test_chaque_modele_porte_le_trait_de_sa_portee`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `(new Magasin)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->expectException(UnexpectedValueException::class)
2. $this->expectExceptionMessage(sprintf(ModeleRelu::REFUS, Magasin::class))
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
