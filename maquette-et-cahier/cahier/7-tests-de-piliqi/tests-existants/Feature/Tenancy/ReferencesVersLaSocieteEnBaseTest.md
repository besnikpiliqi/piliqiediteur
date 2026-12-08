# `tests/Feature/Tenancy/ReferencesVersLaSocieteEnBaseTest.php`

- **Sort du fichier** : adapter
- **Module** : tests généraux (3)
- **Objet** : Isolation par la base, les modèles et la vérification de nuit.
- **Tests** : 3 ; **assertions** (développées dans les aides) : 22 ; sorts : adapter 3

## `test_toute_reference_d_une_table_d_un_magasin_vers_une_fiche_de_societe_est_une_cle_composee`

- **Ligne** : 113
- **Sort** : adapter
- **Module** : tests généraux
- **Clé** : `tests/Feature/Tenancy/SchemaReelTest` · `test_cles_composees_vers_une_fiche_de_la_societe`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertGreaterThanOrEqual(4, count($references), 'Le catalogue doit décrire toutes les références d\'un magasin vers une fiche de sa société.')
2. $this->assertContains('produits.fournisseur_id → fournisseurs', $designees)
3. $this->assertContains('factures_achat.fournisseur_id → fournisseurs', $designees)
4. $this->assertContains('charges.type_de_la_societe_id → types_de_charge_de_la_societe', $designees)
5. $this->assertSame([], self::nonComposees($references), 'Ces références ne gardent pas la fiche visée dans la même société.')
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_toute_reference_d_une_fiche_de_societe_vers_un_magasin_est_une_cle_composee`

- **Ligne** : 125
- **Sort** : adapter
- **Module** : tests généraux
- **Clé** : `tests/Feature/Tenancy/SchemaReelTest` · `test_cles_composees_vers_une_fiche_de_la_societe`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertGreaterThanOrEqual(2, count($references), 'Le catalogue doit décrire les magasins d\'écriture des fiches de la société.')
2. $this->assertContains('fournisseurs.cree_dans_magasin_id', $designees)
3. $this->assertContains('fournisseurs.modifie_dans_magasin_id', $designees)
4. $this->assertSame([], self::nonComposees($references), 'Ces références ne gardent pas le magasin visé dans la même société.')
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_table_des_fournisseurs_est_de_la_societe_et_retient_ses_magasins_d_ecriture`

- **Ligne** : 142
- **Sort** : adapter
- **Module** : tests généraux
- **Clé** : `tests/Feature/Tenancy/SchemaReelTest` · `test_cabinet_sans_cle_vers_une_table_d_etablissement`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `DB::select(<<<'SQL' select (select string_agg(a.attname, ',' order by k.ordre) from unnest(i.indkey::int2[]) with ordinality k(numero, ordre) join pg…` ; `DB::select(<<<'SQL' select column_name as nom, is_nullable as nullable from information_schema.columns where table_schema = 'public' and table_name =…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (9) :

~~~~~
1. $this->assertContains('societe_id,id', $uniques)
2. $this->assertContains('societe_id,siret', $uniques)
3. $this->assertArrayNotHasKey('magasin_id', $nullables)
4. $this->assertArrayHasKey('societe_id', $nullables)
5. $this->assertFalse($nullables['societe_id'])
6. $this->assertTrue($nullables['cree_dans_magasin_id'], 'Nul veut dire « l\'espace de la société ».')
7. $this->assertTrue($nullables['modifie_dans_magasin_id'], 'Nul veut dire « l\'espace de la société ».')
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
