# `tests/Feature/Proprietes/AchatsEtStockAuHasardTest.php`

- **Sort du fichier** : adapter
- **Module** : 5 (2)
- **Objet** : Achats et stock tirés au hasard.
- **Tests** : 2 ; **assertions** (développées dans les aides) : 38 ; sorts : adapter 2

## `test_des_achats_retours_au_fournisseur_et_ventes_au_hasard_gardent_le_stock_coherent`

- **Ligne** : 92
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Produit`, `Fournisseur` ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : `$this->travelTo(self::aParis('2026-10-14 10:00:00'))` ; comptes : `$this->actingAs($this->responsable)` ; constantes lues : `GRAINE`, `NOMBRE_DE_CAS`.
- **Geste** : `$this->jouer($etape)` ; `$this->verifierLesRegles()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (18) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->fail(sprintf("Le cas n° %d (graine %d) ne tient pas une règle.\nPlus petit cas qui échoue :\n%s\nÉchec : %s\nÀ garder comme test nommé, puis à corriger.", $rang, $tirage->graine, var_export($minimal, true), $echecMinimal->getMessage(),)) ⟵ VerifieDesProprietes::pourChaqueCas()
3. $this->fail("Le produit {$produitId} n'est pas l'un des produits du test.") ⟵ AchatsEtStockAuHasardTest::jouer() → AchatsEtStockAuHasardTest::retourner() → AchatsEtStockAuHasardTest::rangDe()
4. $this->fail("Le produit {$produitId} n'est pas l'un des produits du test.") ⟵ AchatsEtStockAuHasardTest::jouer() → AchatsEtStockAuHasardTest::vendre() → AchatsEtStockAuHasardTest::rangDe()
5. $this->assertSame($centimes($document->total_ht), $document->lignes->sum(fn (LigneAchat|LigneAvoirFournisseur $ligne): int => $centimes($ligne->montant_ht)), "{$document->numero} : HT différent de ses lignes.") ⟵ AchatsEtStockAuHasardTest::verifierLesRegles()
6. $this->assertSame($centimes($document->total_tva), $document->lignes->sum(fn (LigneAchat|LigneAvoirFournisseur $ligne): int => $centimes($ligne->montant_tva)), "{$document->numero} : TVA différente de ses lignes.") ⟵ AchatsEtStockAuHasardTest::verifierLesRegles()
7. $this->assertSame($centimes($document->total_ht) + $centimes($document->total_tva), $centimes($document->total_ttc), "{$document->numero} : TTC différent de HT + TVA.") ⟵ AchatsEtStockAuHasardTest::verifierLesRegles()
8. $this->assertGreaterThanOrEqual(0, $centimes($document->total_tva), "{$document->numero} : TVA négative.") ⟵ AchatsEtStockAuHasardTest::verifierLesRegles()
9. $this->assertLessThanOrEqual($achetee->quantite, $retours->sum('quantite'), 'Un avoir fournisseur retourne plus d\'articles que la ligne n\'en a reçu.') ⟵ AchatsEtStockAuHasardTest::verifierLesRegles()
10. $this->assertLessThanOrEqual($centimes($achetee->montant_ht), $retours->sum(fn (LigneAvoirFournisseur $ligne): int => $centimes($ligne->montant_ht)), 'Un avoir fournisseur retourne plus de HT que la ligne.') ⟵ AchatsEtStockAuHasardTest::verifierLesRegles()
11. $this->assertLessThanOrEqual($centimes($achetee->montant_tva), $retours->sum(fn (LigneAvoirFournisseur $ligne): int => $centimes($ligne->montant_tva)), 'Un avoir fournisseur retourne plus de TVA que la ligne.') ⟵ AchatsEtStockAuHasardTest::verifierLesRegles()
12. $this->assertSame($mouvements->sum(fn (MouvementStock $mouvement): int => $mouvement->type->variation($mouvement->quantite)), (int) $produit->stock_quantite, "Le stock de {$produit->nom} n'est pas la somme de ses mouvements.") ⟵ AchatsEtStockAuHasardTest::verifierLesRegles()
13. $this->assertSame($recu - $retourne - $vendu, (int) $produit->stock_quantite, "Le stock de {$produit->nom} n'est pas ses réceptions moins ses retours et ses ventes.") ⟵ AchatsEtStockAuHasardTest::verifierLesRegles()
14. $this->assertSame($stock, (int) $produit->stock_quantite, "Le stock de {$produit->nom} n'est pas celui de ses entrées et sorties.") ⟵ AchatsEtStockAuHasardTest::verifierLesRegles()
15. $this->assertSame($cmup, self::enDixMilliemes($produit->cmup_ht), "Le coût moyen de {$produit->nom} n'est pas celui de ses entrées et sorties.") ⟵ AchatsEtStockAuHasardTest::verifierLesRegles()
16. $this->assertSame(self::diviserArrondi(max($stock, 0) * $cmup, 100), $calculateur->valeurAuCoutMoyen($stock, self::enDixMilliemes($produit->cmup_ht), $centimes($produit->taux_tva))['montant_ht'], "La valeur HT du stock de {$produit->nom} n'est pas son stock au coût moyen.",) ⟵ AchatsEtStockAuHasardTest::verifierLesRegles()
17. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
18. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_avoir_fournisseur_de_deux_lignes_sort_leur_stock_sans_une_requete_par_ligne`

- **Ligne** : 119
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Produit`, `Fournisseur` ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : `$this->travelTo(self::aParis('2026-10-14 10:00:00'))` ; comptes : `$this->actingAs($this->responsable)`.
- **Geste** : `$this->jouer(['geste' => 'achat', 'lignes' => [ ['produit' => 1, 'quantite' => 41, 'prix' => 1_398_138, 'remise' => 0], ['produit' => 0, 'quantite' =…` ; `$this->jouer(['geste' => 'retour', 'achat' => 6, 'pourcents' => [29, 51, 61, 2]])` ; `$this->verifierLesRegles()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (20) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->fail("Le produit {$produitId} n'est pas l'un des produits du test.") ⟵ AchatsEtStockAuHasardTest::jouer() → AchatsEtStockAuHasardTest::retourner() → AchatsEtStockAuHasardTest::rangDe()
3. $this->fail("Le produit {$produitId} n'est pas l'un des produits du test.") ⟵ AchatsEtStockAuHasardTest::jouer() → AchatsEtStockAuHasardTest::vendre() → AchatsEtStockAuHasardTest::rangDe()
4. $this->fail("Le produit {$produitId} n'est pas l'un des produits du test.") ⟵ AchatsEtStockAuHasardTest::jouer() → AchatsEtStockAuHasardTest::retourner() → AchatsEtStockAuHasardTest::rangDe()
5. $this->fail("Le produit {$produitId} n'est pas l'un des produits du test.") ⟵ AchatsEtStockAuHasardTest::jouer() → AchatsEtStockAuHasardTest::vendre() → AchatsEtStockAuHasardTest::rangDe()
6. $this->assertSame([11, 22], AvoirFournisseur::query()->sole()->lignes()->pluck('quantite')->map(fn ($quantite): int => (int) $quantite)->all())
7. $this->assertSame($centimes($document->total_ht), $document->lignes->sum(fn (LigneAchat|LigneAvoirFournisseur $ligne): int => $centimes($ligne->montant_ht)), "{$document->numero} : HT différent de ses lignes.") ⟵ AchatsEtStockAuHasardTest::verifierLesRegles()
8. $this->assertSame($centimes($document->total_tva), $document->lignes->sum(fn (LigneAchat|LigneAvoirFournisseur $ligne): int => $centimes($ligne->montant_tva)), "{$document->numero} : TVA différente de ses lignes.") ⟵ AchatsEtStockAuHasardTest::verifierLesRegles()
9. $this->assertSame($centimes($document->total_ht) + $centimes($document->total_tva), $centimes($document->total_ttc), "{$document->numero} : TTC différent de HT + TVA.") ⟵ AchatsEtStockAuHasardTest::verifierLesRegles()
10. $this->assertGreaterThanOrEqual(0, $centimes($document->total_tva), "{$document->numero} : TVA négative.") ⟵ AchatsEtStockAuHasardTest::verifierLesRegles()
11. $this->assertLessThanOrEqual($achetee->quantite, $retours->sum('quantite'), 'Un avoir fournisseur retourne plus d\'articles que la ligne n\'en a reçu.') ⟵ AchatsEtStockAuHasardTest::verifierLesRegles()
12. $this->assertLessThanOrEqual($centimes($achetee->montant_ht), $retours->sum(fn (LigneAvoirFournisseur $ligne): int => $centimes($ligne->montant_ht)), 'Un avoir fournisseur retourne plus de HT que la ligne.') ⟵ AchatsEtStockAuHasardTest::verifierLesRegles()
13. $this->assertLessThanOrEqual($centimes($achetee->montant_tva), $retours->sum(fn (LigneAvoirFournisseur $ligne): int => $centimes($ligne->montant_tva)), 'Un avoir fournisseur retourne plus de TVA que la ligne.') ⟵ AchatsEtStockAuHasardTest::verifierLesRegles()
14. $this->assertSame($mouvements->sum(fn (MouvementStock $mouvement): int => $mouvement->type->variation($mouvement->quantite)), (int) $produit->stock_quantite, "Le stock de {$produit->nom} n'est pas la somme de ses mouvements.") ⟵ AchatsEtStockAuHasardTest::verifierLesRegles()
15. $this->assertSame($recu - $retourne - $vendu, (int) $produit->stock_quantite, "Le stock de {$produit->nom} n'est pas ses réceptions moins ses retours et ses ventes.") ⟵ AchatsEtStockAuHasardTest::verifierLesRegles()
16. $this->assertSame($stock, (int) $produit->stock_quantite, "Le stock de {$produit->nom} n'est pas celui de ses entrées et sorties.") ⟵ AchatsEtStockAuHasardTest::verifierLesRegles()
17. $this->assertSame($cmup, self::enDixMilliemes($produit->cmup_ht), "Le coût moyen de {$produit->nom} n'est pas celui de ses entrées et sorties.") ⟵ AchatsEtStockAuHasardTest::verifierLesRegles()
18. $this->assertSame(self::diviserArrondi(max($stock, 0) * $cmup, 100), $calculateur->valeurAuCoutMoyen($stock, self::enDixMilliemes($produit->cmup_ht), $centimes($produit->taux_tva))['montant_ht'], "La valeur HT du stock de {$produit->nom} n'est pas son stock au coût moyen.",) ⟵ AchatsEtStockAuHasardTest::verifierLesRegles()
19. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
20. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
