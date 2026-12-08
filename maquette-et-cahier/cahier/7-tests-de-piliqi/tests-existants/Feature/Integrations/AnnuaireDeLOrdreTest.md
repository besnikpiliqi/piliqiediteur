# `tests/Feature/Integrations/AnnuaireDeLOrdreTest.php`

- **Sort du fichier** : garder
- **Module** : 13 (3)
- **Objet** : Annuaire de l'Ordre des experts-comptables.
- **Tests** : 3 ; **assertions** (développées dans les aides) : 16 ; sorts : garder 3

## `test_le_faux_annuaire_connait_le_cabinet_de_test_et_se_regle`

- **Ligne** : 25
- **Sort** : garder
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (8) :

~~~~~
1. $this->assertTrue($annuaire->estAutomatique())
2. $this->assertSame([FauxRepertoireSirene::SIREN_CABINET, FauxAnnuaireDeLOrdre::NUMERO_DU_CABINET_DE_TEST, FauxAnnuaireDeLOrdre::CONSEIL_DU_CABINET_DE_TEST, true], [$inscription->siren, $inscription->numero, $inscription->conseilRegional, $inscription->inscrite])
3. $this->assertNull($annuaire->inscription('000000018'))
4. $this->assertSame(['69-00042', true], [$annuaire->inscription('000000018')->numero, $annuaire->inscription('000000018')->inscrite])
5. $this->assertSame(['69-00042', false], [$annuaire->inscription('000000018')->numero, $annuaire->inscription('000000018')->inscrite])
6. $this->assertThrows(fn () => $annuaire->inscription(FauxRepertoireSirene::SIREN_CABINET), AnnuaireDeLOrdreIndisponibleException::class)
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_annuaire_tenu_par_l_editeur_n_est_pas_automatique_et_refuse_toute_lecture`

- **Ligne** : 45
- **Sort** : garder
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (5) :

~~~~~
1. $this->assertInstanceOf(AnnuaireTenuParLEditeur::class, $annuaire)
2. $this->assertFalse($annuaire->estAutomatique())
3. $this->assertThrows(fn () => $annuaire->inscription(FauxRepertoireSirene::SIREN_CABINET), LogicException::class)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_pilote_faux_de_l_ordre_est_refuse_en_production`

- **Ligne** : 56
- **Sort** : garder
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `(new SiteDePiliqiServiceProvider($this->app))`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (3) :

~~~~~
1. $this->assertThrows(fn () => (new SiteDePiliqiServiceProvider($this->app))->boot(), RuntimeException::class, 'Le fournisseur factice de « ordre » (pilote faux) ne sert jamais en production.')
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
