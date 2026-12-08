# `tests/Feature/Tenancy/CleDuModeleTest.php`

- **Sort du fichier** : adapter
- **Module** : tests généraux (3)
- **Objet** : Outils techniques communs.
- **Tests** : 3 ; **assertions** (développées dans les aides) : 16 ; sorts : adapter 3

## `test_la_cle_d_un_enregistrement_en_base_est_rendue_en_entier`

- **Ligne** : 21
- **Sort** : adapter
- **Module** : tests généraux
- **Clé** : `tests/Feature/Tenancy/DesignationParUuidTest` · `test_aucune_reponse_ne_porte_d_id`
- **Données de départ** : aides : `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `(new Magasin)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertIsInt($cle)
3. $this->assertSame($cle, CleDuModele::de($magasin))
4. $this->assertSame($cle, CleDuModele::de((new Magasin)->setRawAttributes(['id' => (string) $cle])))
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_cles_de_plusieurs_enregistrements_sont_rendues_dans_leur_ordre`

- **Ligne** : 31
- **Sort** : adapter
- **Module** : tests généraux
- **Clé** : `tests/Feature/Tenancy/DesignationParUuidTest` · `test_aucune_reponse_ne_porte_d_id`
- **Entrée à créer** : `tests/Feature/Tenancy/CleDuModeleTest` · `test_les_cles_de_plusieurs_enregistrements_sont_rendues_dans_leur_ordre` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : aides : `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `(new Magasin)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame([CleDuModele::de($autre), CleDuModele::de($magasin)], CleDuModele::desModeles([$autre, $magasin]))
3. $this->assertSame([], CleDuModele::desModeles([]))
4. $this->expectException(UnexpectedValueException::class)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_modele_qui_n_est_pas_en_base_est_refuse`

- **Ligne** : 44
- **Sort** : adapter
- **Module** : tests généraux
- **Clé** : `tests/Feature/Tenancy/DesignationParUuidTest` · `test_chaque_modele_se_designe_par_son_uuid`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `(new Magasin)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->expectException(UnexpectedValueException::class)
2. $this->expectExceptionMessage(sprintf(CleDuModele::REFUS, Magasin::class, 'null'))
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
