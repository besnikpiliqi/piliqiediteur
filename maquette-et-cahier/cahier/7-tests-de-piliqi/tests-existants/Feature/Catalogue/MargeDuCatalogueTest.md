# `tests/Feature/Catalogue/MargeDuCatalogueTest.php`

- **Sort du fichier** : garder
- **Module** : 5 (1)
- **Objet** : Produits.
- **Tests** : 1 ; **assertions** (développées dans les aides) : 5 ; sorts : garder 1

## `test_en_franchise_en_base_le_prix_de_vente_est_tout_entier_hors_taxe`

- **Ligne** : 20
- **Sort** : garder
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `Produit` ; aides : `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame([2000, 83333, 43333, 5200], [$assujetti->tauxTva, $assujetti->prixVenteHt, $assujetti->beneficeUnitaireHt, $assujetti->tauxDeMarque])
3. $this->assertSame([0, 100000, 60000, 6000], [$enFranchise->tauxTva, $enFranchise->prixVenteHt, $enFranchise->beneficeUnitaireHt, $enFranchise->tauxDeMarque])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
