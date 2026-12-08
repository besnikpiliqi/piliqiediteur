# `tests/Unit/EcartDesPrixDAchatTest.php`

- **Sort du fichier** : garder
- **Module** : 11 (18)
- **Objet** : Calculs et dessin des cartes du tableau de bord.
- **Tests** : 18 ; **assertions** (développées dans les aides) : 80 ; sorts : garder 18

## `test_chaque_cas_limite_donne_le_texte_de_la_reference`

- **Ligne** : 288
- **Sort** : garder
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : préparation : DataProvider ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (1) :

~~~~~
1. $this->assertSame($attendu, self::resume($lecture))
~~~~~

## `test_le_premier_achat_est_le_premier_de_la_liste_meme_le_meme_jour`

- **Ligne** : 295
- **Sort** : garder
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (8) :

~~~~~
1. $this->assertSame(1000, $dansLOrdre['calculs'][0]['premiers'][0]['e']['c'])
2. $this->assertSame(400, $dansLOrdre['calculs'][0]['ecart'])
3. $this->assertSame(400, $dansLOrdre['calculDeLaPeriode']['ecart'])
4. $this->assertSame(1200, $alEnvers['calculs'][0]['premiers'][0]['e']['c'])
5. $this->assertSame(-200, $alEnvers['calculs'][0]['ecart'])
6. $this->assertSame(-200, $alEnvers['calculDeLaPeriode']['ecart'])
7. $this->assertSame(200, $alEnvers['calculs'][0]['baisses'])
8. $this->assertSame(0, $alEnvers['calculs'][0]['hausses'])
~~~~~

## `test_l_ecart_se_calcule_avec_la_quantite_de_l_achat_compare_jamais_celle_du_depart`

- **Ligne** : 310
- **Sort** : garder
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (3) :

~~~~~
1. $this->assertSame(300, $calcul['calculs'][0]['ecart'])
2. $this->assertSame(3000, $calcul['calculs'][0]['base'])
3. $this->assertSame(3300, $calcul['calculs'][0]['cout'])
~~~~~

## `test_les_achats_compares_comptent_ceux_au_meme_prix_et_la_base_n_a_jamais_le_depart`

- **Ligne** : 319
- **Sort** : garder
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (7) :

~~~~~
1. $this->assertSame(2, $mois['n'])
2. $this->assertSame(1, $mois['sans'])
3. $this->assertSame(10, $mois['hausses'])
4. $this->assertSame(200, $mois['base'])
5. $this->assertSame(210, $mois['cout'])
6. $this->assertSame(10, $mois['ecart'])
7. $this->assertCount(2, $mois['pas'])
~~~~~

## `test_les_deux_pourcentages_n_ont_pas_la_meme_base`

- **Ligne** : 334
- **Sort** : garder
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (8) :

~~~~~
1. $this->assertSame(400, $calcul['calculs'][3]['base'])
2. $this->assertSame(100, $calcul['calculs'][3]['ecart'])
3. $this->assertStringContainsString('+25,0 % sur les 2 achats comparés, qui valent 4,00'."\u{00A0}".'€ au prix', TextesDeLEcartDesPrixDAchat::lecture($calcul, 'avant', 3)['detail'])
4. $this->assertSame(150, $periode['ecart'])
5. $this->assertSame(500 + 550 + 200 + 300, $periode['montant'])
6. $this->assertSame(1400, $periode['base'])
7. $this->assertSame(['n' => 2, 'qte' => 7, 'montant' => 700], $periode['egaux'])
8. $this->assertStringStartsWith('+10,7 % par rapport au prix du premier achat de l’année.', TextesDeLEcartDesPrixDAchat::lecture($calcul, 'debut', 11)['detail'])
~~~~~

## `test_un_produit_achete_une_fois_par_mois_n_est_dans_aucun_mois_mais_dans_les_douze_mois`

- **Ligne** : 356
- **Sort** : garder
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (6) :

~~~~~
1. $this->assertSame([0, 0], [$calcul['calculs'][0]['n'], $calcul['calculs'][1]['n']])
2. $this->assertSame([1, 1], [$calcul['calculs'][0]['sans'], $calcul['calculs'][1]['sans']])
3. $this->assertSame(10, $calcul['calculDeLaPeriode']['ecart'])
4. $this->assertSame(1, $calcul['calculDeLaPeriode']['visibles'])
5. $this->assertSame(0, $calcul['calculDeLaPeriode']['uneFois'])
6. $this->assertSame(0, $calcul['calculDeLaPeriode']['memePrix'])
~~~~~

## `test_un_produit_sans_aucun_achat_n_est_compte_nulle_part`

- **Ligne** : 368
- **Sort** : garder
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (6) :

~~~~~
1. $this->assertSame(1, $periode['uneFois'])
2. $this->assertSame(1, $periode['memePrix'])
3. $this->assertSame(0, $periode['visibles'])
4. $this->assertSame(1, $periode['n'])
5. $this->assertSame(['A', 'B', 'C'], $calcul['produits'])
6. $this->assertStringContainsString('2 produits n’ont pas d’écart et ne sont pas comptés (1 acheté une seule fois, 1 toujours au même prix).', TextesDeLEcartDesPrixDAchat::lecture($calcul, 'debut', 11)['detail'])
~~~~~

## `test_les_produits_masques_d_un_mois_comptent_ceux_achetes_une_fois_comme_ceux_au_meme_prix`

- **Ligne** : 382
- **Sort** : garder
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (2) :

~~~~~
1. $this->assertStringEndsWith('apparaissent (2 produits sans écart sont masqués).', $notes[0])
2. $this->assertSame(4, $calcul['calculs'][0]['sans'])
~~~~~

## `test_la_ligne_somme_des_douze_mois_est_coloree_meme_a_zero`

- **Ligne** : 397
- **Sort** : garder
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (7) :

~~~~~
1. $this->assertSame('total', $somme['classe'])
2. $this->assertSame('Somme des douze mois', $somme['cellules'][0]['t'])
3. $this->assertSame(['0,00'."\u{00A0}".'€', 'plus'], [$somme['cellules'][1]['t'], $somme['cellules'][1]['c']])
4. $this->assertSame(['0,00'."\u{00A0}".'€', 'moins'], [$somme['cellules'][2]['t'], $somme['cellules'][2]['c']])
5. $this->assertSame(['0,00'."\u{00A0}".'€', ''], [$somme['cellules'][3]['t'], $somme['cellules'][3]['c']])
6. $this->assertSame('0', $somme['cellules'][4]['t'])
7. $this->assertSame(['—', 'tiret'], [$lecture['chiffres']['lignes'][0]['cellules'][1]['t'], $lecture['chiffres']['lignes'][0]['cellules'][1]['c']])
~~~~~

## `test_le_tableau_des_chiffres_n_existe_que_pour_l_affichage_par_mois`

- **Ligne** : 411
- **Sort** : garder
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($parMois['chiffres']['lien']['cache'])
2. $this->assertCount(13, $parMois['chiffres']['lignes'])
3. $this->assertNull($parMois['stats'])
4. $this->assertTrue($surDouzeMois['chiffres']['lien']['cache'])
5. $this->assertNull($surDouzeMois['chiffres']['lignes'])
6. $this->assertSame(['nomBase' => 'Payé en plus (hausses)', 'base' => "+0,10\u{00A0}€", 'nomCout' => 'Payé en moins (baisses)', 'cout' => "0,00\u{00A0}€"], $surDouzeMois['stats'])
7. $this->assertSame(['moisCachee' => true, 'periodeCachee' => false], $surDouzeMois['vues'])
8. $this->assertSame(['moisCachee' => false, 'periodeCachee' => true], $parMois['vues'])
~~~~~

## `test_le_singulier_est_celui_de_la_maquette_ne_est_pas_compte`

- **Ligne** : 428
- **Sort** : garder
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (1) :

~~~~~
1. $this->assertSame('1 produit n’a pas d’écart et ne est pas compté (1 acheté une seule fois).', $detail)
~~~~~

## `test_le_mois_choisi_ne_change_ni_le_calcul_ni_les_textes_des_douze_mois`

- **Ligne** : 435
- **Sort** : garder
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (5) :

~~~~~
1. $this->assertSame(0, $premier['mois'])
2. $this->assertSame(11, $dernier['mois'])
3. $this->assertSame($premier['detail'], $dernier['detail'])
4. $this->assertSame($premier['calcul'], $dernier['calcul'])
5. $this->assertSame($premier['grand'], $dernier['grand'])
~~~~~

## `test_une_entree_refusee_leve_une_exception_jamais_un_nombre_a_virgule`

- **Ligne** : 477
- **Sort** : garder
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : préparation : DataProvider ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (1) :

~~~~~
1. $this->expectException($exception)
~~~~~

## `test_les_sommes_qui_depassent_les_entiers_sont_refusees`

- **Ligne** : 484
- **Sort** : garder
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (1) :

~~~~~
1. $this->expectException(OverflowException::class)
~~~~~

## `test_une_periode_qui_n_a_pas_douze_mois_ou_un_mois_illisible_est_refuse`

- **Ligne** : 498
- **Sort** : garder
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (1) :

~~~~~
1. $this->fail('Une période de douze mois « AAAA-MM » est exigée.')
~~~~~

## `test_le_libelle_et_le_nom_court_de_chaque_mois_suivent_la_periode`

- **Ligne** : 510
- **Sort** : garder
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (4) :

~~~~~
1. $this->assertSame('janv. 2026', $calcul['mois'][0])
2. $this->assertSame('déc. 2026', $calcul['mois'][11])
3. $this->assertSame('janv.', $calcul['courts'][0])
4. $this->assertSame('janv. 2026 à déc. 2026', $calcul['periode'])
~~~~~

## `test_le_total_du_mois_est_la_somme_des_lignes_affichees_et_le_total_des_prix_moins_les_quantites_au_depart_est_l_ecart`

- **Ligne** : 520
- **Sort** : garder
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (8) :

~~~~~
1. $this->assertSame($mois['ecart'], $somme, "Jeu {$rang}, mois {$mois['k']} : le total du mois n'est pas la somme de ses lignes.")
2. $this->assertSame($mois['hausses'] - $mois['baisses'], $mois['ecart'])
3. $this->assertSame($mois['cout'] - $mois['base'], $mois['ecart'])
4. $this->assertSame($periode['hausses'] - $periode['baisses'], $periode['ecart'])
5. $this->assertSame($ligne['net'], $ligne['montant'] - $ligne['qte'] * $ligne['ref']['c'], "Jeu {$rang}, {$ligne['nom']} : total des prix − quantités × départ ≠ écart.")
6. $this->assertSame($periode['ecart'], array_sum(array_column($periode['lignes'], 'net')))
7. $this->assertSame($periode['montant'], array_sum(array_column($periode['lignes'], 'montant')))
8. $this->assertSame($periode['qte'], array_sum(array_column($periode['lignes'], 'qte')))
~~~~~

## `test_trois_cents_produits_et_douze_mille_achats_donnent_une_lecture_de_taille_bornee`

- **Ligne** : 551
- **Sort** : garder
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (3) :

~~~~~
1. $this->assertSame(12000, array_sum(array_map(fn (array $produit): int => count($produit['achats']), $produits)))
2. $this->assertLessThan(500000, strlen(json_encode(TextesDeLEcartDesPrixDAchat::lecture($calcul, 'avant', 11), JSON_THROW_ON_ERROR)))
3. $this->assertLessThan(4000000, strlen(json_encode(TextesDeLEcartDesPrixDAchat::lecture($calcul, 'debut', 11), JSON_THROW_ON_ERROR)))
~~~~~
