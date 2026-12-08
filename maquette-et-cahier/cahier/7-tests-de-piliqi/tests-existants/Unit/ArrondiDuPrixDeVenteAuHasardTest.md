# `tests/Unit/ArrondiDuPrixDeVenteAuHasardTest.php`

- **Sort du fichier** : garder
- **Module** : 5 (1)
- **Objet** : Barème du prix de vente et ses arrondis (paramètres des produits).
- **Tests** : 1 ; **assertions** (développées dans les aides) : 7 ; sorts : garder 1

## `test_chaque_formule_sur_300_prix_tires_au_hasard_contre_un_calcul_independant`

- **Ligne** : 49
- **Sort** : garder
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : DataProvider ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `GRAINE`, `TIRAGES`, `TAUX`.
- **Geste** : `(new Mt19937(self::GRAINE + $pas))` ; `(new BaremePrixDeVente([], $benefice, $formule))`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (7) :

~~~~~
1. $this->assertSame($attendu, $prix['prix_vente_ttc'], $cas)
2. $this->assertSame($cible, $prix['prix_cible_ttc'], $cas)
3. $this->assertSame($laisseTelQuel, $prix['laisse_tel_quel'], $cas)
4. $this->assertTrue($prix['laisse_tel_quel'] || match ($formule) { ArrondiDuPrixDeVente::UnPrixEn9 => $prix['prix_vente_ttc'] % 1000 === 900, default => $prix['prix_vente_ttc'] % $pas === 0, }, "Le prix arrondi n'a pas la forme de la formule : {$cas}.",)
5. $this->assertLessThanOrEqual($limite, $ecart, $cas)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
