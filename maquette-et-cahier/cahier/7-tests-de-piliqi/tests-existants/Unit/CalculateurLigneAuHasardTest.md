# `tests/Unit/CalculateurLigneAuHasardTest.php`

- **Sort du fichier** : garder
- **Module** : 6 (10)
- **Objet** : Calcul des ventes et des paiements.
- **Tests** : 10 ; **assertions** (développées dans les aides) : 41 ; sorts : garder 10

## `test_le_pu_ht_affiche_est_exact_sur_tous_les_prix_de_0_01_a_100_euros`

- **Ligne** : 86
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `TAUX`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (2) :

~~~~~
1. $this->assertSame($ttcCentimes - $this->tvaDuTtcAttendue($ttcCentimes, $taux), $ht, "TTC {$this->texte($ttcCentimes)} à {$taux} %")
2. $this->assertSame(70000, $verifications)
~~~~~

## `test_la_conversion_ht_vers_ttc_est_exacte_sur_tous_les_prix_de_0_01_a_100_euros`

- **Ligne** : 106
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `TAUX`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (2) :

~~~~~
1. $this->assertSame($this->ttcDepuisHtAttendu($htCentimes, $taux), $ttc, "HT {$this->texte($htCentimes)} à {$taux} %")
2. $this->assertSame(70000, $verifications)
~~~~~

## `test_larrondi_au_centime_est_exact_sur_tous_les_demi_centimes_jusqua_100_euros`

- **Ligne** : 129
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (3) :

~~~~~
1. $this->assertSame($attendu, SaisieDecimale::enCentiemes($texte), $texte)
2. $this->assertSame($attendu, SaisieDecimale::enCentiemes((float) $texte), "{$texte} en flottant")
3. $this->assertSame(30003, $verifications)
~~~~~

## `test_10000_lignes_aleatoires_egalent_le_calcul_exact`

- **Ligne** : 155
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `GRAINE`.
- **Geste** : `(new Mt19937(self::GRAINE))`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (1) :

~~~~~
1. $this->assertSame($attendus, self::triplet($montants), $this->decrire($ligne))
~~~~~

## `test_2000_ventes_aleatoires_se_calculent_ligne_par_ligne_et_taux_par_taux_sur_leur_ttc`

- **Ligne** : 190
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `GRAINE`.
- **Geste** : `(new Mt19937(self::GRAINE + 1))`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (10) :

~~~~~
1. $this->assertSame($sansTva ? $ht : $nets[$index], $ttc, "TTC de la ligne {$index} : {$cas}")
2. $this->assertSame($ttc - $ht, $tva, "TVA de la ligne {$index} : {$cas}")
3. $this->assertGreaterThanOrEqual(0, $ht, "HT de la ligne {$index} : {$cas}")
4. $this->assertGreaterThanOrEqual(0, $tva, "TVA de la ligne {$index} : {$cas}")
5. $this->assertTrue($exact->minus($ht)->abs()->isLessThan(1), "HT de la ligne {$index} à plus d'un centime de sa part exacte : {$cas}")
6. $this->assertLessThanOrEqual(1, abs($tvaDeLaLigne - $tvaDeSonTtc), "TVA de la ligne {$index} à plus d'un centime de celle de son TTC : {$cas}")
7. $this->assertSame($tvaDuTaux, $tva, "TVA du taux {$tauxDuPrix} : {$cas}")
8. $this->assertSame(abs($ecartsParTaux[$tauxDuPrix] - $tvaDuTaux), $ajusteesParTaux[$tauxDuPrix], "lignes ajustées du taux {$tauxDuPrix} : {$cas}")
9. $this->assertSame($parTauxFacture, self::triplets($vente['taux']), "montants par taux : {$cas}")
10. $this->assertSame([array_sum(array_column($parTauxFacture, 0)), array_sum(array_column($parTauxFacture, 1)), array_sum(array_column($parTauxFacture, 2)),], self::triplet($vente['total']), "total : {$cas}")
~~~~~

## `test_2000_achats_aleatoires_ont_la_tva_du_total_ht_de_chaque_taux`

- **Ligne** : 260
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `GRAINE`.
- **Geste** : `(new Mt19937(self::GRAINE + 4))`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (6) :

~~~~~
1. $this->assertSame($net, $montants['montant_ht'], "HT : {$cas}")
2. $this->assertSame($montants['montant_ht'] + $montants['montant_tva'], $montants['montant_ttc'], "TTC : {$cas}")
3. $this->assertGreaterThanOrEqual(0, $montants['montant_tva'], "TVA : {$cas}")
4. $this->assertLessThanOrEqual(1, abs($montants['montant_tva'] - $this->tvaAttendue($net, $taux[$index])), "TVA : {$cas}")
5. $this->assertSame($this->tvaAttendue($ht, (string) $tauxDuTotal), $tvaParTaux[$tauxDuTotal], "facture n° {$i}, taux {$tauxDuTotal} %")
6. $this->assertSame([array_sum($htParTaux), array_sum($tvaParTaux), array_sum($htParTaux) + array_sum($tvaParTaux)], self::triplet($achat['total']), "facture n° {$i}")
~~~~~

## `test_2000_factures_aleatoires_totalisent_exactement_leurs_lignes`

- **Ligne** : 307
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `GRAINE`.
- **Geste** : `(new Mt19937(self::GRAINE + 3))`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (2) :

~~~~~
1. $this->assertSame([array_sum(array_column($montants, 'montant_ht')), array_sum(array_column($montants, 'montant_tva')), array_sum(array_column($montants, 'montant_ttc')),], [$totaux['total_ht'], $totaux['total_tva'], $totaux['total_ttc']], $cas)
2. $this->assertSame($totaux['total_ttc'], $totaux['total_ht'] + $totaux['total_tva'], $cas)
~~~~~

## `test_2000_series_de_retours_creditent_exactement_la_ligne`

- **Ligne** : 348
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `GRAINE`, `TAUX`.
- **Geste** : `(new Mt19937(self::GRAINE + 2))`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (4) :

~~~~~
1. $this->assertGreaterThanOrEqual(0, $valeur, "{$montant} négatif : {$cas}")
2. $this->assertSame($retour['montant_ht'] + $retour['montant_tva'], $retour['montant_ttc'], "TTC du retour : {$cas}")
3. $this->assertSame($sansTva ? [min($net - $tvaAuPrix, $vendue['montant_ht']), 0] : [$net - ($tva = min($vendue['montant_tva'], max($net - $vendue['montant_ht'], $tvaAuPrix))), $tva], [$rendu['montant_ht'], $rendu['montant_tva']], "cumul de {$rendus} : {$cas}")
4. $this->assertSame([$vendue['montant_ht'], $vendue['montant_tva']], [$rendu['montant_ht'], $rendu['montant_tva']], "total : {$cas}")
~~~~~

## `test_2000_ventes_creditees_par_des_avoirs_successifs_de_plusieurs_lignes_gardent_les_bornes_de_chaque_ligne`

- **Ligne** : 407
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `GRAINE`, `TAUX`.
- **Geste** : `(new Mt19937(self::GRAINE + 6))`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (8) :

~~~~~
1. $this->assertGreaterThanOrEqual(0, min($montants['montant_ht'], $montants['montant_tva']), "montant négatif : {$cas}")
2. $this->assertSame($montants['montant_ht'] + $montants['montant_tva'], $montants['montant_ttc'], "TTC de la ligne d'avoir : {$cas}")
3. $this->assertLessThan(200_000_000, $ecartAuPuHt, "HT de la ligne d'avoir à deux centimes ou plus de ses articles x le PU HT : {$cas}")
4. $this->assertSame(0, $montants['montant_tva'], $cas)
5. $this->assertLessThanOrEqual(1, abs($montants['montant_tva'] - $this->tvaDuTtcAttendue($montants['montant_ttc'], $taux[$rang])), "TVA de l'avoir qui solde la ligne : {$cas}")
6. $this->assertLessThanOrEqual(1, abs($resteTva - $this->tvaDuTtcAttendue($resteHt + $resteTva, $taux[$rang])), "TVA de ce qui reste de la ligne : {$cas}")
7. $this->assertSame([$vendue['quantite'], $vendue['montant_ht'], $vendue['montant_tva']], array_values($rendus[$rang]), "vente n° {$i}, ligne {$rang} : les avoirs rendent exactement la ligne")
8. $this->assertGreaterThan(10000, $lignesDAvoir)
~~~~~

## `test_2000_series_de_retours_au_fournisseur_creditent_exactement_la_ligne`

- **Ligne** : 492
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `GRAINE`, `TAUX`.
- **Geste** : `(new Mt19937(self::GRAINE + 5))`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (3) :

~~~~~
1. $this->assertGreaterThanOrEqual(0, $valeur, "{$montant} négatif : {$cas}")
2. $this->assertSame([$ht, min($achetee['montant_tva'], $this->tvaAttendue($ht, $taux))], [$rendu['montant_ht'], $rendu['montant_tva']], "cumul de {$rendus} : {$cas}")
3. $this->assertSame([$achetee['montant_ht'], $achetee['montant_tva']], [$rendu['montant_ht'], $rendu['montant_tva']], "total : {$cas}")
~~~~~
