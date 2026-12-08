# `tests/Feature/Contacts/DoublonDUneFicheTest.php`

- **Sort du fichier** : garder
- **Module** : 4 (1)
- **Objet** : Clients et fournisseurs de la société, VIES.
- **Tests** : 1 ; **assertions** (développées dans les aides) : 6 ; sorts : garder 1

## `test_une_modification_qui_reprend_ce_qu_une_autre_fiche_porte_est_refusee_sans_rien_ecrire`

- **Ligne** : 72
- **Sort** : garder
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : préparation : setUp, DataProvider ; fabriques : `Fournisseur`, `Service`, `Produit` ; aides : `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ModifierUneFicheAction::class)` ; `->handle(self::auteur(), $fiche, FicheLue::de($fiche)->valeurs(), $saisie)`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => app(ModifierUneFicheAction::class)->handle(self::auteur(), $fiche, FicheLue::de($fiche)->valeurs(), $saisie), LogicException::class, $refus,)
3. $this->assertSame($avant, $fiche->fresh()->getAttribute($attribut))
4. $this->assertSame(2, $fiche::query()->count())
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
