# `tests/Feature/Tenancy/RequeteDuModeleTest.php`

- **Sort du fichier** : adapter
- **Module** : tests généraux (5)
- **Objet** : Outils techniques communs.
- **Tests** : 5 ; **assertions** (développées dans les aides) : 28 ; sorts : adapter 1, garder 4

## `test_la_requete_d_un_modele_sur_sa_table_est_rendue_elle_meme_inchangee`

- **Ligne** : 25
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Feature/Tenancy/ModelesEtScopesTest` · `test_chaque_modele_porte_le_trait_de_sa_portee`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (6) :

~~~~~
1. $this->assertSame($requete, $lue)
2. $this->assertInstanceOf(Client::class, $lue->getModel())
3. $this->assertSame('clients', $lue->getQuery()->from)
4. $this->assertSame($conditions, $lue->getQuery()->wheres)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_requete_d_un_autre_modele_est_refusee`

- **Ligne** : 38
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Feature/Tenancy/ModelesEtScopesTest` · `test_chaque_modele_porte_le_trait_de_sa_portee`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (4) :

~~~~~
1. $this->expectException(UnexpectedValueException::class)
2. $this->expectExceptionMessage(sprintf(RequeteDuModele::REFUS, Client::class, Produit::class, 'produits'))
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_requete_qui_lit_la_table_sous_un_autre_nom_est_refusee_et_reste_inchangee`

- **Ligne** : 46
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Feature/Tenancy/ModelesEtScopesTest` · `test_sans_contexte_actif_aucune_ligne_ne_se_lit`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (5) :

~~~~~
1. $this->fail('Une requête qui lit la table sous un autre nom aurait dû être refusée.')
2. $this->assertSame(sprintf(RequeteDuModele::REFUS, Client::class, Client::class, 'clients as laravel_reserved_0'), $refus->getMessage())
3. $this->assertSame('clients as laravel_reserved_0', $requete->getQuery()->from)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_sous_requete_d_une_relation_vers_soi_meme_est_rendue_elle_meme_inchangee`

- **Ligne** : 60
- **Sort** : adapter
- **Module** : tests généraux
- **Clé** : `tests/Feature/Tenancy/ModelesEtScopesTest` · `test_le_scope_cache_les_autres_en_lecture_ecriture_et_suppression`
- **Données de départ** : aides : `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertCount(1, $lues)
3. $this->assertSame($elleMeme, $lue)
4. $this->assertSame('factures as '.$tableDuModele, $avant)
5. $this->assertSame($avant, $apres)
6. $this->assertStringStartsWith('laravel_reserved_', $tableDuModele)
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_requete_qui_n_est_pas_celle_d_une_relation_vers_soi_meme_est_refusee`

- **Ligne** : 83
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Feature/Tenancy/ModelesEtScopesTest` · `test_cles_de_portee_hors_de_fillable`
- **Entrée à créer** : `tests/Feature/Tenancy/RequeteDuModeleTest` · `test_une_requete_qui_n_est_pas_celle_d_une_relation_vers_soi_meme_est_refusee` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (5) :

~~~~~
1. $this->fail("La requête sur {$table} aurait dû être refusée.")
2. $this->assertSame(sprintf(RequeteDuModele::REFUS_SOI_MEME, $classe, $requete->getModel()::class, $table), $refus->getMessage())
3. $this->assertSame($table, $requete->getQuery()->from)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
