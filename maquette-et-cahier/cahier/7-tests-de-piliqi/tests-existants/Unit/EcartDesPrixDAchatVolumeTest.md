# `tests/Unit/EcartDesPrixDAchatVolumeTest.php`

- **Sort du fichier** : garder
- **Module** : 11 (1)
- **Objet** : Calculs et dessin des cartes du tableau de bord.
- **Tests** : 1 ; **assertions** (développées dans les aides) : 5 ; sorts : garder 1

## `test_le_calcul_de_12_000_achats_donne_des_lectures_de_taille_bornee`

- **Ligne** : 59
- **Sort** : garder
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : aides : `produits()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `TAILLE_MAXIMALE_DU_MOIS`, `TAILLE_MAXIMALE_DE_LA_PERIODE`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (5) :

~~~~~
1. $this->assertSame(12000, array_sum(array_map(fn (array $produit): int => count($produit['achats']), $produits)))
2. $this->assertGreaterThan(100_000, $tailleDuMois, 'La lecture du mois porte bien le calcul de ses 300 produits.')
3. $this->assertLessThanOrEqual(self::TAILLE_MAXIMALE_DU_MOIS, $tailleDuMois)
4. $this->assertGreaterThan(1_000_000, $tailleDeLaPeriode, 'La lecture de la période porte bien le calcul de ses achats.')
5. $this->assertLessThanOrEqual(self::TAILLE_MAXIMALE_DE_LA_PERIODE, $tailleDeLaPeriode)
~~~~~
