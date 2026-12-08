# `tests/Unit/CalculateurLigneTest.php`

- **Sort du fichier** : adapter
- **Module** : 6 (69)
- **Objet** : Calcul des ventes et des paiements.
- **Tests** : 69 ; **assertions** (développées dans les aides) : 286 ; sorts : adapter 1, garder 68

## `test_la_valeur_d_un_stock_au_cout_moyen_s_arrondit_une_seule_fois`

- **Ligne** : 161
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (2) :

~~~~~
1. $this->assertSame(['montant_ht' => 9000, 'montant_tva' => 1800, 'montant_ttc' => 10800], $calculateur->valeurAuCoutMoyen(2000, 450, 2000))
2. $this->assertSame(['montant_ht' => 2145, 'montant_tva' => 429, 'montant_ttc' => 2574], $calculateur->valeurAuCoutMoyen(1, 214545, 2000))
~~~~~

## `test_cinquante_euros_ttc_a_vingt_pour_cent_font_41_67_ht_et_8_33_de_tva`

- **Ligne** : 175
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (3) :

~~~~~
1. $this->assertSame([[4167, 833, 5000]], self::triplets($vente['lignes']))
2. $this->assertSame([2000 => [4167, 833, 5000]], self::triplets($vente['taux']))
3. $this->assertSame([4167, 833, 5000], self::triplet($vente['total']))
~~~~~

## `test_le_meme_total_donne_les_memes_montants_quel_que_soit_le_decoupage`

- **Ligne** : 193
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (4) :

~~~~~
1. $this->assertSame([4167, 833, 5000], self::triplet($enUneLigne['total']))
2. $this->assertSame([4167, 833, 5000], self::triplet($enDeuxArticles['total']))
3. $this->assertSame([4167, 833, 5000], self::triplet($enDeuxLignes['total']))
4. $this->assertSame([[2084, 416, 2500], [2083, 417, 2500]], self::triplets($enDeuxLignes['lignes']))
~~~~~

## `test_trente_cinq_euros_en_deux_articles_font_5_83_de_tva`

- **Ligne** : 209
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (1) :

~~~~~
1. $this->assertSame([2917, 583, 3500], self::triplet($vente['total']))
~~~~~

## `test_le_ttc_paye_est_toujours_la_somme_des_prix`

- **Ligne** : 224
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (4) :

~~~~~
1. $this->assertSame([832, 167, 999], self::triplet($calculateur->chiffrerUneVente([self::ligneDeVente(999)])['total']))
2. $this->assertSame([247, 50, 297], self::triplet($calculateur->chiffrerUneVente([self::ligneDeVente(99, 3)])['total']))
3. $this->assertSame([[9, 1, 10], [8, 2, 10], [8, 2, 10]], self::triplets($troisLignes['lignes']))
4. $this->assertSame([25, 5, 30], self::triplet($troisLignes['total']))
~~~~~

## `test_plusieurs_taux_se_calculent_chacun_sur_son_ttc`

- **Ligne** : 249
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (5) :

~~~~~
1. $this->assertSame([[83, 17, 100], [853, 47, 900], [334, 66, 400]], self::triplets($panier['lignes']))
2. $this->assertSame([2000 => [417, 83, 500], 550 => [853, 47, 900]], self::triplets($panier['taux']))
3. $this->assertSame([1270, 130, 1400], self::triplet($panier['total']))
4. $this->assertSame([[3518, 352, 3870], [756, 42, 798], [1666, 333, 1999]], self::triplets($courses['lignes']))
5. $this->assertSame([5940, 727, 6667], self::triplet($courses['total']))
~~~~~

## `test_une_remise_s_arrondit_une_fois_sur_le_ttc_de_la_ligne`

- **Ligne** : 269
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (2) :

~~~~~
1. $this->assertSame([3750, 750, 4500], self::triplet($calculateur->chiffrerUneVente([self::ligneDeVente(5000, 1, 2000, 1000)])['total']))
2. $this->assertSame([2122, 425, 2547], self::triplet($calculateur->chiffrerUneVente([self::ligneDeVente(999, 3, 2000, 1500)])['total']))
~~~~~

## `test_un_demi_centime_exact_arrondit_la_tva_au_centime_superieur`

- **Ligne** : 285
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (3) :

~~~~~
1. $this->assertSame([247, 50, 297], self::triplet($calculateur->chiffrerUneVente([self::ligneDeVente(297)])['total']))
2. $this->assertSame([87, 18, 105], self::triplet($calculateur->chiffrerUneVente([self::ligneDeVente(105)])['total']))
3. $this->assertSame([832, 167, 999], self::triplet($calculateur->chiffrerUneVente([self::ligneDeVente(999)])['total']))
~~~~~

## `test_le_centime_d_ecart_d_un_taux_va_a_la_ligne_dont_la_tva_est_la_plus_arrondie`

- **Ligne** : 306
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (4) :

~~~~~
1. $this->assertSame([[9, 1, 10], [4, 1, 5], [8, 2, 10]], self::triplets($dixCinqDix['lignes']))
2. $this->assertSame([[4, 1, 5], [9, 1, 10], [8, 2, 10]], self::triplets($cinqDixDix['lignes']))
3. $this->assertSame([21, 4, 25], self::triplet($dixCinqDix['total']))
4. $this->assertSame([21, 4, 25], self::triplet($cinqDixDix['total']))
~~~~~

## `test_a_egalite_le_centime_va_a_la_ligne_au_plus_gros_ttc`

- **Ligne** : 327
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (2) :

~~~~~
1. $this->assertSame([[8, 2, 10], [34, 6, 40]], self::triplets($vente['lignes']))
2. $this->assertSame([42, 8, 50], self::triplet($vente['total']))
~~~~~

## `test_une_somme_trop_basse_ajoute_un_centime_de_tva`

- **Ligne** : 343
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (2) :

~~~~~
1. $this->assertSame([[85, 18, 103], [86, 17, 103], [86, 17, 103]], self::triplets($vente['lignes']))
2. $this->assertSame([257, 52, 309], self::triplet($vente['total']))
~~~~~

## `test_hors_tva_francaise_le_client_paie_le_ht_de_chaque_taux_et_en_franchise_le_prix_ttc`

- **Ligne** : 358
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (4) :

~~~~~
1. $this->assertSame([6667, 0, 6667], self::triplet($export['total']))
2. $this->assertSame([[83333, 0, 83333], [1000, 0, 1000]], self::triplets($deuxTaux['lignes']))
3. $this->assertSame([0 => [84333, 0, 84333]], self::triplets($deuxTaux['taux']))
4. $this->assertSame([8000, 0, 8000], self::triplet($franchise['total']))
~~~~~

## `test_la_tva_d_une_ligne_seule_s_arrondit_une_seule_fois_sur_son_ttc`

- **Ligne** : 403
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : DataProvider ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (1) :

~~~~~
1. $this->assertSame($htAttendu, $this->calculateur()->chiffrerUneVente([self::ligneDeVente($prixTtc, $quantite, $taux, $remise)])['lignes'][0]['montant_ht'])
~~~~~

## `test_la_facture_du_magasin_totalise_85_ht_15_tva_100_ttc`

- **Ligne** : 417
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (2) :

~~~~~
1. $this->assertSame([[6667, 1333, 8000], [1000, 0, 1000], [833, 167, 1000]], self::triplets($vente['lignes']))
2. $this->assertSame([8500, 1500, 10000], self::triplet($vente['total']))
~~~~~

## `test_une_remise_sur_plusieurs_articles_reste_exacte_au_centime`

- **Ligne** : 429
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (1) :

~~~~~
1. $this->assertSame([3746, 749, 4495], self::triplet($this->calculateur()->chiffrerUneVente([self::ligneDeVente(999, 5, 2000, 1000)])['total']))
~~~~~

## `test_une_remise_en_pourcentage_sapplique_a_la_vente_comme_a_lachat`

- **Ligne** : 434
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (2) :

~~~~~
1. $this->assertSame([9000, 1800, 10800], self::triplet($this->calculateur()->chiffrerUneVente([self::ligneDeVente(12000, 1, 2000, 1000)])['total']))
2. $this->assertSame([9000, 1800, 10800], self::triplet($this->calculateur()->chiffrerUnAchat([self::ligneDAchat(10000, 1, 2000, 1000)])['total']))
~~~~~

## `test_les_retours_partiels_rendent_le_calcul_de_la_vente_encadre_par_la_ligne`

- **Ligne** : 452
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (3) :

~~~~~
1. $this->assertSame([[3333, 667, 4000], [3334, 666, 4000]], $this->retoursDeVente($cables, [1, 2]))
2. $this->assertSame([[82, 17, 99], [83, 16, 99], [82, 17, 99]], $this->retoursDeVente($stylos, [1, 2, 3]))
3. $this->assertSame([[707, 142, 849], [1415, 283, 1698]], $this->retoursDeVente($piles, [1, 3]))
~~~~~

## `test_un_retour_rend_le_calcul_de_la_vente_sur_les_articles_rendus`

- **Ligne** : 469
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (4) :

~~~~~
1. $this->assertSame([41667, 8333, 50000], self::triplet($this->calculateur()->retourDeLigne($ligne, 500, $rienRendu)))
2. $this->assertSame([83, 17, 100], self::triplet($this->calculateur()->retourDeLigne($ligne, 1, $rienRendu)))
3. $this->assertSame([167, 33, 200], self::triplet($this->calculateur()->retourDeLigne($ligne, 2, $rienRendu)))
4. $this->assertSame([83333, 16667, 100000], self::triplet($this->calculateur()->retourDeLigne($ligne, 1000, $rienRendu)))
~~~~~

## `test_un_retour_ne_rend_jamais_plus_que_la_tva_de_la_ligne`

- **Ligne** : 490
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (2) :

~~~~~
1. $this->assertSame([[4, 0, 4], [3, 1, 4]], self::triplets($vente['lignes']))
2. $this->assertSame([[3, 0, 3], [1, 0, 1]], $this->retoursDeVente($ligne, [3, 4]))
~~~~~

## `test_aucun_retour_ne_rend_un_montant_negatif`

- **Ligne** : 509
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (2) :

~~~~~
1. $this->assertSame([[1, 0, 1], [1, 1, 2], [1, 0, 1], [2, 0, 2], [1, 0, 1], [1, 1, 2], [1, 0, 1], [2, 0, 2], [1, 0, 1], [1, 1, 2]], $retours)
2. $this->assertSame([12, 3, 15], [array_sum(array_column($retours, 0)), array_sum(array_column($retours, 1)), array_sum(array_column($retours, 2))])
~~~~~

## `test_un_avoir_ramene_la_tva_de_son_taux_sur_une_ligne_rendue_en_partie`

- **Ligne** : 530
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (3) :

~~~~~
1. $this->assertSame([[2084, 416, 2500], [2083, 417, 2500]], self::triplets($premier['lignes']))
2. $this->assertSame([2000 => [4167, 833, 5000]], self::triplets($premier['taux']))
3. $this->assertSame([[2083, 417, 2500]], self::triplets($second['lignes']))
~~~~~

## `test_un_avoir_qui_ne_rend_que_des_lignes_entieres_en_garde_les_montants`

- **Ligne** : 560
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (3) :

~~~~~
1. $this->assertSame([2084, 416, 2500], self::triplet($dUneLigne['total']))
2. $this->assertSame([[2084, 416, 2500], [2083, 417, 2500]], self::triplets($deToutLaFacture['lignes']))
3. $this->assertSame([4167, 833, 5000], self::triplet($deToutLaFacture['total']))
~~~~~

## `test_un_avoir_de_plusieurs_lignes_entieres_additionne_leurs_ecarts`

- **Ligne** : 588
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (3) :

~~~~~
1. $this->assertSame([...array_fill(0, 3, [2084, 416, 2500]), ...array_fill(0, 6, [2083, 417, 2500])], self::triplets($vente['lignes']))
2. $this->assertSame(array_fill(0, 3, [2084, 416, 2500]), self::triplets($avoir['lignes']))
3. $this->assertSame([6252, 1248, 7500], self::triplet($avoir['total']))
~~~~~

## `test_des_avoirs_successifs_ne_reportent_pas_leurs_centimes_sur_celui_qui_solde_la_ligne`

- **Ligne** : 629
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (4) :

~~~~~
1. $this->assertSame([[24, 2, 26], [24, 2, 26], [23, 3, 26], [24, 2, 26], [24, 2, 26], [23, 3, 26], [23, 3, 26]], $avoirsDesSachets)
2. $this->assertSame([[195, 11, 206], [195, 11, 206], [195, 11, 206], [196, 10, 206], [195, 11, 206], [197, 10, 207]], $avoirsDesPiles)
3. $this->assertSame([165, 17], [array_sum(array_column($avoirsDesSachets, 0)), array_sum(array_column($avoirsDesSachets, 1))])
4. $this->assertSame([1173, 64], [array_sum(array_column($avoirsDesPiles, 0)), array_sum(array_column($avoirsDesPiles, 1))])
~~~~~

## `test_apres_un_centime_d_ajustement_aucun_retour_ne_rend_un_montant_negatif`

- **Ligne** : 654
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (3) :

~~~~~
1. $this->assertSame([[0, 1, 1], [2, 0, 2]], self::triplets($avoir['lignes']))
2. $this->assertSame([1, 0, 1], self::triplet($this->calculateur()->retourDeLigne($troisArticles, 2, ['montant_ht' => 0, 'montant_tva' => 1])))
3. $this->assertSame([1, 0, 1], self::triplet($this->calculateur()->retourDeLigne($troisArticles, 3, ['montant_ht' => 1, 'montant_tva' => 1])))
~~~~~

## `test_les_retours_d_une_ligne_sans_tva_francaise_se_calculent_au_taux_du_prix`

- **Ligne** : 676
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (2) :

~~~~~
1. $this->assertSame([41667, 0, 41667], self::triplet($this->calculateur()->retourDeLigne($ligne, 500, $rienRendu)))
2. $this->assertSame([83333, 0, 83333], self::triplet($this->calculateur()->retourDeLigne($ligne, 1000, $rienRendu)))
~~~~~

## `test_un_retour_hors_de_la_quantite_de_la_ligne_est_refuse`

- **Ligne** : 685
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (12) :

~~~~~
1. $this->assertSame($message, $refus->getMessage()) ⟵ CalculateurLigneTest::assertRefuse()
2. $this->fail("Le calcul devait être refusé : {$message}") ⟵ CalculateurLigneTest::assertRefuse()
3. $this->assertRefuse(fn () => $this->calculateur()->retourDeLigne($vendue, 0, $rienRendu), 'Un retour rend entre 1 article et la quantité de la ligne.')
4. $this->assertSame($message, $refus->getMessage()) ⟵ CalculateurLigneTest::assertRefuse()
5. $this->fail("Le calcul devait être refusé : {$message}") ⟵ CalculateurLigneTest::assertRefuse()
6. $this->assertRefuse(fn () => $this->calculateur()->retourDeLigne($vendue, 3, $rienRendu), 'Un retour rend entre 1 article et la quantité de la ligne.')
7. $this->assertSame($message, $refus->getMessage()) ⟵ CalculateurLigneTest::assertRefuse()
8. $this->fail("Le calcul devait être refusé : {$message}") ⟵ CalculateurLigneTest::assertRefuse()
9. $this->assertRefuse(fn () => $this->calculateur()->retourDAchat($achetee, 0, $rienRendu), 'Un retour rend entre 1 article et la quantité de la ligne.')
10. $this->assertSame($message, $refus->getMessage()) ⟵ CalculateurLigneTest::assertRefuse()
11. $this->fail("Le calcul devait être refusé : {$message}") ⟵ CalculateurLigneTest::assertRefuse()
12. $this->assertRefuse(fn () => $this->calculateur()->retourDAchat($achetee, 3, $rienRendu), 'Un retour rend entre 1 article et la quantité de la ligne.')
~~~~~

## `test_la_tva_d_un_achat_se_calcule_sur_le_total_ht_de_chaque_taux`

- **Ligne** : 708
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (7) :

~~~~~
1. $this->assertSame([[1001, 200, 1201], [1001, 200, 1201], [1001, 201, 1202]], self::triplets($troisLignes['lignes']))
2. $this->assertSame([3003, 601, 3604], self::triplet($troisLignes['total']))
3. $this->assertSame([[1001, 200, 1201], [1000, 55, 1055], [1001, 200, 1201], [1000, 55, 1055], [1001, 201, 1202]], self::triplets($deuxTaux['lignes']))
4. $this->assertSame([2000 => [3003, 601, 3604], 550 => [2000, 110, 2110]], self::triplets($deuxTaux['taux']))
5. $this->assertSame([5003, 711, 5714], self::triplet($deuxTaux['total']))
6. $this->assertSame([1, 1, 1], array_column($calculateur->chiffrerUnAchat([self::ligneDAchat(7), self::ligneDAchat(3), self::ligneDAchat(7)])['lignes'], 'montant_tva'))
7. $this->assertSame([1, 2, 0], array_column($calculateur->chiffrerUnAchat([self::ligneDAchat(7), self::ligneDAchat(7), self::ligneDAchat(3)])['lignes'], 'montant_tva'))
~~~~~

## `test_un_achat_part_du_pu_ht_du_fournisseur`

- **Ligne** : 731
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (3) :

~~~~~
1. $this->assertSame([[1180, 236, 1416], [16825, 3365, 20190]], self::triplets($facture['lignes']))
2. $this->assertSame([18005, 3601, 21606], self::triplet($facture['total']))
3. $this->assertSame([1497, 299, 1796], self::triplet($calculateur->chiffrerUnAchat([self::ligneDAchat(499, 3)])['total']))
~~~~~

## `test_un_retour_au_fournisseur_rend_sa_part_sans_depasser_la_ligne`

- **Ligne** : 752
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (3) :

~~~~~
1. $this->assertSame([3003, 601, 3604], self::triplet($facture['lignes'][2]))
2. $this->assertSame([[1001, 200, 1201], [1001, 200, 1201], [1001, 201, 1202]], $this->retoursDAchat($ecrans, [1, 2, 3]))
3. $this->assertSame([[3, 0, 3], [1, 0, 1]], $this->retoursDAchat($vis, [3, 4]))
~~~~~

## `test_des_retours_dachat_un_par_un_ne_creditent_jamais_de_tva_negative`

- **Ligne** : 770
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (2) :

~~~~~
1. $this->assertSame([3, 2, 3, 2, 3, 3, 2, 3, 2, 3], array_column($retours, 1))
2. $this->assertSame([130, 26, 156], [array_sum(array_column($retours, 0)), array_sum(array_column($retours, 1)), array_sum(array_column($retours, 2))])
~~~~~

## `test_la_tva_ecrite_par_le_fournisseur_se_repartit_par_cumul_au_prorata_du_ht`

- **Ligne** : 789
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (2) :

~~~~~
1. $this->assertSame([[1001, 200, 1201], [1001, 199, 1200], [1001, 201, 1202]], self::triplets($achat['lignes']))
2. $this->assertSame([3003, 600, 3603, 601], [...self::triplet($achat['taux'][2000]), $achat['taux'][2000]['montant_tva_calcule']])
~~~~~

## `test_ce_que_la_derniere_ligne_ne_peut_recevoir_remonte_sur_les_precedentes`

- **Ligne** : 807
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (1) :

~~~~~
1. $this->assertSame(['premiere' => [1000, 500, 1500], 'seconde' => [1000, 1000, 2000], 'autre taux' => [1000, 55, 1055]], array_map(self::triplet(...), $lignes))
~~~~~

## `test_le_ht_qu_ecrit_la_note_d_avoir_fait_la_tva_proposee_d_un_retour_au_fournisseur`

- **Ligne** : 833
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (11) :

~~~~~
1. $this->assertSame(['montant_ht' => 4000, 'montant_tva' => 800, 'montant_ttc' => 4800, 'montant_ht_calcule' => 4000], $calculateur->retourDAchat($cables, 2, $rienRendu))
2. $this->assertSame(['montant_ht' => 500, 'montant_tva' => 100, 'montant_ttc' => 600, 'montant_ht_calcule' => 4000], $calculateur->retourDAchat($cables, 2, $rienRendu, 500))
3. $this->assertSame(['montant_ht' => 4500, 'montant_tva' => 900, 'montant_ttc' => 5400, 'montant_ht_calcule' => 4000], $calculateur->retourDAchat($cables, 2, $rienRendu, 4500))
4. $this->assertSame([2000, 400, 2400], self::triplet($calculateur->retourDAchat($cables, 3, ['montant_ht' => 500, 'montant_tva' => 100], 2000)))
5. $this->assertSame([15000, 2000, 17000], self::triplet($calculateur->retourDAchat($cables, 2, $rienRendu, 15000)))
6. $this->assertSame([200, 200, 400], self::triplet($calculateur->retourDAchat($cables, 3, ['montant_ht' => 5900, 'montant_tva' => 0], 200)))
7. $this->assertSame([1001, 201, 1202], self::triplet($calculateur->retourDAchat($derniere, 1, $rienRendu, 1001)))
8. $this->assertSame([1000, 200, 1200], self::triplet($calculateur->retourDAchat($derniere, 1, $rienRendu, 1000)))
9. $this->assertSame($message, $refus->getMessage()) ⟵ CalculateurLigneTest::assertRefuse()
10. $this->fail("Le calcul devait être refusé : {$message}") ⟵ CalculateurLigneTest::assertRefuse()
11. $this->assertRefuse(fn () => $calculateur->retourDAchat($cables, 2, $rienRendu, -100), CalculateurLigne::REFUS_HT_NEGATIF)
~~~~~

## `test_le_calcul_n_accepte_pas_de_flottant`

- **Ligne** : 857
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (12) :

~~~~~
1. $this->assertSame($message, $refus->getMessage()) ⟵ CalculateurLigneTest::assertRefuse()
2. $this->fail("Le calcul devait être refusé : {$message}") ⟵ CalculateurLigneTest::assertRefuse()
3. $this->assertRefuse(fn () => $calculateur->chiffrerUneVente([[...self::ligneDeVente(2500), 'prix_unitaire_ttc' => 25.0]]), $message)
4. $this->assertSame($message, $refus->getMessage()) ⟵ CalculateurLigneTest::assertRefuse()
5. $this->fail("Le calcul devait être refusé : {$message}") ⟵ CalculateurLigneTest::assertRefuse()
6. $this->assertRefuse(fn () => $calculateur->chiffrerUnAchat([[...self::ligneDAchat(1001), 'taux_tva' => 20.0]]), $message)
7. $this->assertSame($message, $refus->getMessage()) ⟵ CalculateurLigneTest::assertRefuse()
8. $this->fail("Le calcul devait être refusé : {$message}") ⟵ CalculateurLigneTest::assertRefuse()
9. $this->assertRefuse(fn () => $calculateur->retourDeLigne([...self::ligneDeVente(4000, 2), 'montant_ht' => 66.67, 'montant_tva' => 1333], 1, $rienRendu), $message)
10. $this->assertSame($message, $refus->getMessage()) ⟵ CalculateurLigneTest::assertRefuse()
11. $this->fail("Le calcul devait être refusé : {$message}") ⟵ CalculateurLigneTest::assertRefuse()
12. $this->assertRefuse(fn () => $calculateur->retourDAchat([...self::ligneDAchat(1001, 2), 'montant_ht' => 2002, 'montant_tva' => 400], 1, ['montant_ht' => 10.01, 'montant_tva' => 0]), $message)
~~~~~

## `test_le_pu_ht_affiche_d_une_vente_est_le_pu_ttc_moins_la_tva_d_un_article_arrondie`

- **Ligne** : 878
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (3) :

~~~~~
1. $this->assertSame([832, 833, 82, 3333], [$this->calculateur()->prixUnitaireHtAffiche(999, 2000), $this->calculateur()->prixUnitaireHtAffiche(1000, 2000), $this->calculateur()->prixUnitaireHtAffiche(99, 2000), $this->calculateur()->prixUnitaireHtAffiche(4000, 2000),])
2. $this->assertSame([948, 909, 33], [$this->calculateur()->prixUnitaireHtAffiche(1000, 550), $this->calculateur()->prixUnitaireHtAffiche(1000, 1000), $this->calculateur()->prixUnitaireHtAffiche(35, 550),])
3. $this->assertSame('8,32 €', $this->calculateur()->prixUnitaireHtAfficheEnEuros(999, 2000))
~~~~~

## `test_le_pu_ht_se_calcule_avec_au_plus_six_decimales`

- **Ligne** : 902
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (1) :

~~~~~
1. $this->assertSame([833333, 10000000, 8325000, 9478673, 7813, 4999999999995000], [$calculateur->prixUnitaireHtExact(100, 2000), $calculateur->prixUnitaireHtExact(1200, 2000), $calculateur->prixUnitaireHtExact(999, 2000), $calculateur->prixUnitaireHtExact(1000, 550), $calculateur->prixUnitaireHtExact(1, 2800), $calculateur->prixUnitaireHtExact(999999999999, 10000),],)
~~~~~

## `test_un_pu_ht_au_millionieme_se_lit_et_s_ecrit_comme_sa_colonne_et_se_montre_au_centime_dans_un_champ`

- **Ligne** : 927
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (6) :

~~~~~
1. $this->assertSame([833333, 10010000, 12000000], [$calculateur->enMillioniemes('0.833333'), $calculateur->enMillioniemes('10.01'), $calculateur->enMillioniemes(12)])
2. $this->assertSame(['0.833333', '10.000000'], [$calculateur->enDecimalAuMillionieme(833333), $calculateur->enDecimalAuMillionieme(10000000)])
3. $this->assertSame(['0.83', '8.33', '8.32', '12.00', '54.17'], array_map($calculateur->prixUnitaireDansUnChamp(...), [833333, 8325000, 8324999, 12000000, 54166667]),)
4. $this->assertSame($message, $refus->getMessage()) ⟵ CalculateurLigneTest::assertRefuse()
5. $this->fail("Le calcul devait être refusé : {$message}") ⟵ CalculateurLigneTest::assertRefuse()
6. $this->assertRefuse(fn () => $calculateur->enMillioniemes($illisible), 'Prix illisible : une chaîne décimale exacte (six décimales au plus) ou un entier est attendu.')
~~~~~

## `test_un_prix_unitaire_s_affiche_au_centime_un_demi_centime_au_centime_superieur`

- **Ligne** : 951
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (2) :

~~~~~
1. $this->assertSame(['54,17 €', '8,33 €', '8,32 €', '0,83 €', '1,01 €', '1 000,00 €', '-8,33 €'], array_map($calculateur->prixUnitaireAffiche(...), [54166667, 8325000, 8324999, 833333, 1005000, 1000000000, -8325000]),)
2. $this->assertSame([5417, 833, 833], [$calculateur->prixUnitaireAuCentime(54166667), $calculateur->prixUnitaireAuCentime(8325000), $calculateur->prixUnitaireAuCentime(8334999)])
~~~~~

## `test_un_pu_ht_s_affiche_tel_qu_il_est_enregistre_sans_zero_inutile_au_dela_de_deux_decimales`

- **Ligne** : 974
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (3) :

~~~~~
1. $this->assertSame([8333333, 8325000, 10550000, 15071090, 825000, 1040833333, 45000000], $millioniemes)
2. $this->assertSame(['8,333333 €', '8,325 €', '10,55 €', '15,07109 €', '0,825 €', '1 040,833333 €', '45,00 €'], array_map($calculateur->prixUnitaireExact(...), $millioniemes),)
3. $this->assertSame(['8.333333', '8.325', '10.55', '15.07109', '0.825', '1040.833333', '45.00'], array_map($calculateur->prixUnitaireExactEnDecimal(...), $millioniemes),)
~~~~~

## `test_un_montant_saisi_s_arrondit_au_centime_sans_le_piege_du_flottant`

- **Ligne** : 1004
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (2) :

~~~~~
1. $this->assertSame(833, SaisieDecimale::enCentiemes('8.325'))
2. $this->assertSame(833, SaisieDecimale::enCentiemes(8.325))
~~~~~

## `test_totaliser_ne_derive_jamais_meme_sur_un_grand_nombre_de_lignes`

- **Ligne** : 1010
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (1) :

~~~~~
1. $this->assertSame(10000, $total['total_ttc'])
~~~~~

## `test_un_taux_ou_une_remise_hors_bornes_est_refuse`

- **Ligne** : 1056
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : DataProvider ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (2) :

~~~~~
1. $this->expectException(InvalidArgumentException::class)
2. $this->expectExceptionMessage($message)
~~~~~

## `test_les_bornes_0_et_100_restent_acceptees`

- **Ligne** : 1064
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (3) :

~~~~~
1. $this->assertSame(1000, $this->calculateur()->prixUnitaireHtAffiche(1000, 0))
2. $this->assertSame([1000, 1000, 2000], self::triplet($this->calculateur()->chiffrerUnAchat([self::ligneDAchat(1000, 1, 10000)])['total']))
3. $this->assertSame([0, 0, 0], self::triplet($this->calculateur()->chiffrerUneVente([self::ligneDeVente(1200, 3, 2000, 10000)])['total']))
~~~~~

## `test_le_cout_net_dun_article_achete_ne_sarrondit_pas_au_centime`

- **Ligne** : 1077
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (6) :

~~~~~
1. $this->assertSame(10030, $this->calculateur()->coutUnitaireNet(1180000, 1500))
2. $this->assertSame(73471, $this->calculateur()->coutUnitaireNet(8330000, 1000, 200))
3. $this->assertSame(882000, $this->calculateur()->coutUnitaireNet(90000000, 0, 200))
4. $this->assertSame(0, $this->calculateur()->coutUnitaireNet(90000000, 10000))
5. $this->assertSame(99999999999900, $this->calculateur()->coutUnitaireNet(9999999999990000, 0))
6. $this->assertSame(80749999999919, $this->calculateur()->coutUnitaireNet(9999999999990000, 1500, 500))
~~~~~

## `test_le_cout_net_en_centimes_ne_s_arrondit_qu_une_fois`

- **Ligne** : 1096
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (12) :

~~~~~
1. $this->assertSame(40050, $c->coutUnitaireNet(4004950, 0), 'Le dix-millième du stock : 400,5 centimes déjà arrondis.')
2. $this->assertSame(400, $c->coutUnitaireNetEnCentimes(4004950, 0))
3. $this->assertSame(401, $c->coutUnitaireNetEnCentimes(4005000, 0))
4. $this->assertSame(400, $c->coutUnitaireNetEnCentimes(4004999, 0))
5. $this->assertSame(401, $c->coutUnitaireNetEnCentimes(5000000, 1990), '5,00 € remisés de 19,90 % : 4,005 €.')
6. $this->assertSame(401, $c->coutUnitaireNetEnCentimes(5000000, 0, 1990), '5,00 € escomptés de 19,90 % : 4,005 €.')
7. $this->assertSame(735, $c->coutUnitaireNetEnCentimes(8330000, 1000, 200), '8,33 € remisés de 10 % puis escomptés de 2 % : 7,34706 €.')
8. $this->assertSame(0, $c->coutUnitaireNetEnCentimes(90000000, 10000))
9. $this->assertSame(0, $c->coutUnitaireNetEnCentimes(90000000, 0, 10000))
10. $this->assertSame(0, $c->coutUnitaireNetEnCentimes(0, 1500, 500))
11. $this->assertSame(1, $c->coutUnitaireNetEnCentimes(5000, 0), 'Un demi-centime exact va au centime supérieur.')
12. $this->assertSame(0, $c->coutUnitaireNetEnCentimes(4999, 0))
~~~~~

## `test_le_cout_net_en_centimes_est_exact_jusqu_au_plus_grand_prix`

- **Ligne** : 1121
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (2) :

~~~~~
1. $this->assertSame($exact, $c->coutUnitaireNetEnCentimes($prix, $remise, $escompte), "PU {$prix}, remise {$remise}, escompte {$escompte}")
2. $this->assertSame(100000000000000, $c->coutUnitaireNetEnCentimes(999999999999999999, 0))
~~~~~

## `test_le_cout_net_en_centimes_refuse_ce_que_refuse_le_cout_au_dix_millieme`

- **Ligne** : 1157
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : DataProvider ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (3) :

~~~~~
1. $this->assertSame($message, $refus->getMessage()) ⟵ CalculateurLigneTest::assertRefuse()
2. $this->fail("Le calcul devait être refusé : {$message}") ⟵ CalculateurLigneTest::assertRefuse()
3. $this->assertRefuse(fn () => $calcul($this->calculateur()), $message)
~~~~~

## `test_le_cout_du_ht_ecrit_en_centimes_ne_s_arrondit_qu_une_fois`

- **Ligne** : 1169
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (9) :

~~~~~
1. $this->assertSame(401, $c->coutUnitaireDuHtEnCentimes(801, 2))
2. $this->assertSame(40050, $c->coutUnitaireDuHt(8009999, 20000), 'Le dix-millième du stock : 400,49995 centimes arrondis à 400,5.')
3. $this->assertSame(400, $c->coutUnitaireDuHtEnCentimes(8009999, 20000))
4. $this->assertSame(333, $c->coutUnitaireDuHtEnCentimes(1000, 3))
5. $this->assertSame(325, $c->coutUnitaireDuHtEnCentimes(1000, 3, 250), '10,00 € HT pour 3 articles, 2,5 % d\'escompte : 3,25 €.')
6. $this->assertSame(0, $c->coutUnitaireDuHtEnCentimes(1000, 3, 10000))
7. $this->assertSame(0, $c->coutUnitaireDuHtEnCentimes(0, 5))
8. $this->assertSame(1, $c->coutUnitaireDuHtEnCentimes(1, 2), 'Un demi-centime exact va au centime supérieur.')
9. $this->assertSame(0, $c->coutUnitaireDuHtEnCentimes(1, 3))
~~~~~

## `test_le_benefice_dun_article_ne_sarrondit_qu_une_fois`

- **Ligne** : 1189
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (2) :

~~~~~
1. $this->assertSame(1000, $this->calculateur()->beneficeUnitaire(1100, 10050))
2. $this->assertSame(953, $this->calculateur()->beneficeUnitaire(1000, 4700))
~~~~~

## `test_le_taux_de_marque_ne_s_arrondit_qu_une_fois`

- **Ligne** : 1205
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (6) :

~~~~~
1. $this->assertSame(6001, $this->calculateur()->tauxDeMarque(1250, 2083))
2. $this->assertSame(-480, $this->calculateur()->tauxDeMarque(-100, 2083))
3. $this->assertSame(625, $this->calculateur()->tauxDeMarque(100, 1600))
4. $this->assertSame(3, $this->calculateur()->tauxDeMarque(1, 4000))
5. $this->assertSame(-3, $this->calculateur()->tauxDeMarque(-1, 4000))
6. $this->assertNull($this->calculateur()->tauxDeMarque(500, 0))
~~~~~

## `test_le_prix_de_vente_ttc_ne_sarrondit_qu_une_fois`

- **Ligne** : 1222
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (3) :

~~~~~
1. $this->assertSame(121, $this->calculateur()->prixTtcArrondi(10042, 2000))
2. $this->assertSame(6000, $this->calculateur()->prixTtcArrondi(541663, 2000, pasCentimes: 1000))
3. $this->assertSame(7000, $this->calculateur()->prixTtcArrondi(541667, 2000, pasCentimes: 1000))
~~~~~

## `test_le_prix_ttc_exact_n_est_jamais_arrondi`

- **Ligne** : 1236
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (9) :

~~~~~
1. $this->assertSame(56_400_000, $this->calculateur()->prixTtcExact(4700, 2000))
2. $this->assertSame(1_049_500_000, $this->calculateur()->prixTtcExact(104950, 0))
3. $this->assertSame(1_049_604_000, $this->calculateur()->prixTtcExact(87467, 2000), '8,7467 x 1,2 = 10,49604 €.')
4. $this->assertSame($message, $refus->getMessage()) ⟵ CalculateurLigneTest::assertRefuse()
5. $this->fail("Le calcul devait être refusé : {$message}") ⟵ CalculateurLigneTest::assertRefuse()
6. $this->assertRefuse(fn () => $this->calculateur()->prixTtcExact(100000, 10100), 'Le taux de TVA doit être compris entre 0 et 100 %.')
7. $this->assertSame($message, $refus->getMessage()) ⟵ CalculateurLigneTest::assertRefuse()
8. $this->fail("Le calcul devait être refusé : {$message}") ⟵ CalculateurLigneTest::assertRefuse()
9. $this->assertRefuse(fn () => $this->calculateur()->prixTtcExact(100_000_000_000_000, 2000), 'Montant hors limites.')
~~~~~

## `test_le_cout_moyen_pondere_compte_les_lots_offerts_a_zero`

- **Ligne** : 1251
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (5) :

~~~~~
1. $this->assertSame(30000, $this->calculateur()->coutMoyenPondere([['quantite' => 10, 'cout_unitaire' => 20000], ['quantite' => 20, 'cout_unitaire' => 35000]]))
2. $this->assertSame(15714, $this->calculateur()->coutMoyenPondere([['quantite' => 3, 'cout_unitaire' => 10000], ['quantite' => 4, 'cout_unitaire' => 20000]]))
3. $this->assertSame(0, $this->calculateur()->coutMoyenPondere([['quantite' => 0, 'cout_unitaire' => 50000], ['quantite' => 10, 'cout_unitaire' => 0]]))
4. $this->assertNull($this->calculateur()->coutMoyenPondere([['quantite' => 0, 'cout_unitaire' => 50000]]))
5. $this->assertNull($this->calculateur()->coutMoyenPondere([]))
~~~~~

## `test_un_lot_de_quantite_ou_de_cout_negatif_est_refuse`

- **Ligne** : 1261
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (6) :

~~~~~
1. $this->assertSame($message, $refus->getMessage()) ⟵ CalculateurLigneTest::assertRefuse()
2. $this->fail("Le calcul devait être refusé : {$message}") ⟵ CalculateurLigneTest::assertRefuse()
3. $this->assertRefuse(fn () => $this->calculateur()->coutMoyenPondere([['quantite' => -1, 'cout_unitaire' => 50000], ['quantite' => 10, 'cout_unitaire' => 50000]]), 'Un lot de stock ne peut avoir ni quantité ni coût négatif.',)
4. $this->assertSame($message, $refus->getMessage()) ⟵ CalculateurLigneTest::assertRefuse()
5. $this->fail("Le calcul devait être refusé : {$message}") ⟵ CalculateurLigneTest::assertRefuse()
6. $this->assertRefuse(fn () => $this->calculateur()->coutMoyenPondere([['quantite' => 10, 'cout_unitaire' => -5000]]), 'Un lot de stock ne peut avoir ni quantité ni coût négatif.',)
~~~~~

## `test_le_cout_moyen_apres_une_sortie_a_un_autre_cout`

- **Ligne** : 1295
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : DataProvider ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (1) :

~~~~~
1. $this->assertSame($attendu, $this->calculateur()->coutMoyenApresUneSortie($stock, $coutMoyen, $quantite, $coutUnitaire))
~~~~~

## `test_une_sortie_de_quantite_ou_de_cout_negatif_est_refusee`

- **Ligne** : 1314
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : DataProvider ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (3) :

~~~~~
1. $this->assertSame($message, $refus->getMessage()) ⟵ CalculateurLigneTest::assertRefuse()
2. $this->fail("Le calcul devait être refusé : {$message}") ⟵ CalculateurLigneTest::assertRefuse()
3. $this->assertRefuse(fn () => $this->calculateur()->coutMoyenApresUneSortie($stock, $coutMoyen, $quantite, $coutUnitaire), 'Un lot de stock ne peut avoir ni quantité ni coût négatif.',)
~~~~~

## `test_sommer_compte_au_centime_exact`

- **Ligne** : 1329
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (5) :

~~~~~
1. $this->assertSame(30, $this->calculateur()->sommer(['0.10', '0.20']))
2. $this->assertSame(10000, $this->calculateur()->sommer(array_fill(0, 1000, '0.10')))
3. $this->assertSame(1667, $this->calculateur()->sommer([50]) - $this->calculateur()->sommer(['33.33']))
4. $this->assertSame(-1000, $this->calculateur()->sommer(['40.00']) - $this->calculateur()->sommer(['30.00', 20]))
5. $this->assertSame(0, $this->calculateur()->sommer([null, '']))
~~~~~

## `test_une_colonne_decimale_se_lit_en_centiemes_exacts`

- **Ligne** : 1343
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (9) :

~~~~~
1. $this->assertSame(12000, $this->calculateur()->enCentiemes('120.00'))
2. $this->assertSame(-5, $this->calculateur()->enCentiemes('-0.05'))
3. $this->assertSame(50, $this->calculateur()->enCentiemes('0.5'))
4. $this->assertSame(700, $this->calculateur()->enCentiemes('7'))
5. $this->assertSame(750, $this->calculateur()->enCentiemes('0007.5'))
6. $this->assertSame(0, $this->calculateur()->enCentiemes('-0.00'))
7. $this->assertSame(999999999999, $this->calculateur()->enCentiemes('9999999999.99'))
8. $this->assertSame(2000, $this->calculateur()->enCentiemes(20))
9. $this->assertSame(-300, $this->calculateur()->enCentiemes(-3))
~~~~~

## `test_une_ecriture_inexacte_ne_se_lit_pas_en_centiemes`

- **Ligne** : 1384
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : DataProvider ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (2) :

~~~~~
1. $this->expectException(InvalidArgumentException::class)
2. $this->expectExceptionMessage('Montant illisible : une chaîne décimale exacte (deux décimales au plus) ou un entier est attendu.')
~~~~~

## `test_un_montant_au_dela_de_la_borne_ne_se_lit_pas_en_centiemes`

- **Ligne** : 1396
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (14) :

~~~~~
1. $this->assertSame(99999999999999, $this->calculateur()->enCentiemes('999999999999.99'))
2. $this->assertSame(-99999999999999, $this->calculateur()->enCentiemes('-999999999999.99'))
3. $this->assertSame($message, $refus->getMessage()) ⟵ CalculateurLigneTest::assertRefuse()
4. $this->fail("Le calcul devait être refusé : {$message}") ⟵ CalculateurLigneTest::assertRefuse()
5. $this->assertRefuse(fn () => $this->calculateur()->enCentiemes('1000000000000.00'), 'Montant hors limites.')
6. $this->assertSame($message, $refus->getMessage()) ⟵ CalculateurLigneTest::assertRefuse()
7. $this->fail("Le calcul devait être refusé : {$message}") ⟵ CalculateurLigneTest::assertRefuse()
8. $this->assertRefuse(fn () => $this->calculateur()->enCentiemes('-99999999999999999999.00'), 'Montant hors limites.')
9. $this->assertSame($message, $refus->getMessage()) ⟵ CalculateurLigneTest::assertRefuse()
10. $this->fail("Le calcul devait être refusé : {$message}") ⟵ CalculateurLigneTest::assertRefuse()
11. $this->assertRefuse(fn () => $this->calculateur()->enCentiemes(1_000_000_000_000), 'Montant hors limites.')
12. $this->assertSame($message, $refus->getMessage()) ⟵ CalculateurLigneTest::assertRefuse()
13. $this->fail("Le calcul devait être refusé : {$message}") ⟵ CalculateurLigneTest::assertRefuse()
14. $this->assertRefuse(fn () => $this->calculateur()->enCentiemes(PHP_INT_MAX), 'Montant hors limites.')
~~~~~

## `test_des_centiemes_s_ecrivent_comme_une_colonne_decimale`

- **Ligne** : 1406
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (9) :

~~~~~
1. $this->assertSame('120.00', $this->calculateur()->enDecimal(12000))
2. $this->assertSame('-0.05', $this->calculateur()->enDecimal(-5))
3. $this->assertSame('0.07', $this->calculateur()->enDecimal(7))
4. $this->assertSame('0.00', $this->calculateur()->enDecimal(0))
5. $this->assertSame('-12.30', $this->calculateur()->enDecimal(-1230))
6. $this->assertSame('9999999999.99', $this->calculateur()->enDecimal(999999999999))
7. $this->assertSame($message, $refus->getMessage()) ⟵ CalculateurLigneTest::assertRefuse()
8. $this->fail("Le calcul devait être refusé : {$message}") ⟵ CalculateurLigneTest::assertRefuse()
9. $this->assertRefuse(fn () => $this->calculateur()->enDecimal(PHP_INT_MIN), 'Montant hors limites.')
~~~~~

## `test_des_centiemes_s_ecrivent_en_euros`

- **Ligne** : 1423
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (8) :

~~~~~
1. $this->assertSame('1 234,50 €', $this->calculateur()->enEuros(123450))
2. $this->assertSame('-0,05 €', $this->calculateur()->enEuros(-5))
3. $this->assertSame('0,00 €', $this->calculateur()->enEuros(0))
4. $this->assertSame('-1 234 567,08 €', $this->calculateur()->enEuros(-123456708))
5. $this->assertSame('9 999 999 999,99 €', $this->calculateur()->enEuros(999999999999))
6. $this->assertSame($message, $refus->getMessage()) ⟵ CalculateurLigneTest::assertRefuse()
7. $this->fail("Le calcul devait être refusé : {$message}") ⟵ CalculateurLigneTest::assertRefuse()
8. $this->assertRefuse(fn () => $this->calculateur()->enEuros(PHP_INT_MIN), 'Montant hors limites.')
~~~~~

## `test_un_montant_se_repartit_au_prorata_en_cumul`

- **Ligne** : 1441
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (3) :

~~~~~
1. $this->assertSame(['service_20' => 3752, 'service_10' => 1250], $this->calculateur()->repartirAuProrata(5002, ['service_20' => 12000, 'service_10' => 4000]))
2. $this->assertSame([33, 34, 33], $this->calculateur()->repartirAuProrata(100, [1, 1, 1]))
3. $this->assertSame([2551, 449], $this->calculateur()->repartirAuProrata(3000, [6000, 1055]))
~~~~~

## `test_une_repartition_sans_poids_ne_donne_rien_et_un_poids_negatif_est_refuse`

- **Ligne** : 1451
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (5) :

~~~~~
1. $this->assertSame(['a' => 0, 'b' => 0], $this->calculateur()->repartirAuProrata(5000, ['a' => 0, 'b' => 0]))
2. $this->assertSame([], $this->calculateur()->repartirAuProrata(5000, []))
3. $this->assertSame($message, $refus->getMessage()) ⟵ CalculateurLigneTest::assertRefuse()
4. $this->fail("Le calcul devait être refusé : {$message}") ⟵ CalculateurLigneTest::assertRefuse()
5. $this->assertRefuse(fn () => $this->calculateur()->repartirAuProrata(100, [100, -1]), 'Un poids de la répartition ne peut pas être négatif.')
~~~~~

## `test_les_quinze_lignes_de_l_exemple_montre_a_l_editeur`

- **Ligne** : 1477
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (3) :

~~~~~
1. $this->assertSame([[1667, 333, 2000], [832, 167, 999], [3165, 633, 3798], [83333, 16667, 100000], [3014, 166, 3180], [6727, 673, 7400], [1500, 300, 1800], [13500, 2700, 16200], [21667, 4333, 26000], [1536, 84, 1620], [2100, 210, 2310], [2063, 412, 2475], [11867, 2373, 14240], [104083, 20817, 124900], [2032, 203, 2235],], self::triplets($vente['lignes']))
2. $this->assertSame([2000 => [243677, 48735, 292412], 550 => [4550, 250, 4800], 1000 => [10859, 1086, 11945]], self::triplets($vente['taux']))
3. $this->assertSame([259086, 50071, 309157], self::triplet($vente['total']))
~~~~~

## `test_le_pu_ht_exact_retombe_a_moins_de_deux_centimes_meme_sur_une_ligne_ajustee`

- **Ligne** : 1530
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (6) :

~~~~~
1. $this->assertSame([83333, 16667, 100000], self::triplet($centBougies['lignes'][0]))
2. $this->assertSame(8333333, $calculateur->prixUnitaireHtExact(1000, 2000))
3. $this->assertTrue($calculateur->puHtRetombeSurLeHt(100, 8333333, 0, 83333))
4. $this->assertSame([[8334, 1666, 10000], [3, 1, 4]], self::triplets($ajustee['lignes']))
5. $this->assertSame(8333, $calculateur->prixUnitaireHtExact(1, 2000))
6. $this->assertTrue($calculateur->puHtRetombeSurLeHt(10000, 8333, 0, 8334))
~~~~~

## `test_le_pu_ht_retombe_sur_le_ht_de_la_ligne_a_moins_de_deux_centimes`

- **Ligne** : 1552
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (5) :

~~~~~
1. $this->assertTrue($this->calculateur()->puHtRetombeSurLeHt(1000, 833333, 0, 83333))
2. $this->assertFalse($this->calculateur()->puHtRetombeSurLeHt(100000, 833333, 0, 8333333))
3. $this->assertTrue($this->calculateur()->puHtRetombeSurLeHt(4, 54166667, 1000, 19500))
4. $this->assertTrue($this->calculateur()->puHtRetombeSurLeHt(1, 1000000, 0, 101))
5. $this->assertFalse($this->calculateur()->puHtRetombeSurLeHt(1, 1000000, 0, 102))
~~~~~

## `test_le_pu_ht_du_montant_d_une_ligne_retombe_sur_son_ht`

- **Ligne** : 1569
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (3) :

~~~~~
1. $this->assertSame([6944400, 6944444, 54166667, 313], [$this->calculateur()->prixUnitaireHtDuMontant(69444, 100, 0), $this->calculateur()->prixUnitaireHtDuMontant(6944444, 10000, 0), $this->calculateur()->prixUnitaireHtDuMontant(19500, 4, 1000), $this->calculateur()->prixUnitaireHtDuMontant(1, 32, 0),])
2. $this->assertTrue($this->calculateur()->puHtRetombeSurLeHt(4, 54166667, 1000, 19500))
3. $this->assertNull($this->calculateur()->prixUnitaireHtDuMontant(0, 3, 10000))
~~~~~
