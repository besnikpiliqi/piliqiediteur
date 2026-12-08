# `tests/Unit/CalculateurLigneLimitesTest.php`

- **Sort du fichier** : garder
- **Module** : 6 (17)
- **Objet** : Calcul des ventes et des paiements.
- **Tests** : 17 ; **assertions** (développées dans les aides) : 127 ; sorts : garder 17

## `test_chaque_borne_refuse_sa_valeur_exacte`

- **Ligne** : 85
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `BORNE_DES_CENTIMES`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (22) :

~~~~~
1. $this->assertSame($message, $refus->getMessage()) ⟵ CalculateurLigneLimitesTest::assertRefuse()
2. $this->fail("Le calcul devait être refusé : {$message}") ⟵ CalculateurLigneLimitesTest::assertRefuse()
3. $this->assertRefuse(fn () => $c->enDecimal(self::BORNE_DES_CENTIMES), 'Montant hors limites.')
4. $this->assertSame($message, $refus->getMessage()) ⟵ CalculateurLigneLimitesTest::assertRefuse()
5. $this->fail("Le calcul devait être refusé : {$message}") ⟵ CalculateurLigneLimitesTest::assertRefuse()
6. $this->assertRefuse(fn () => $c->enDecimal(-self::BORNE_DES_CENTIMES), 'Montant hors limites.')
7. $this->assertSame($message, $refus->getMessage()) ⟵ CalculateurLigneLimitesTest::assertRefuse()
8. $this->fail("Le calcul devait être refusé : {$message}") ⟵ CalculateurLigneLimitesTest::assertRefuse()
9. $this->assertRefuse(fn () => $c->chiffrerUneVente([self::ligneDeVente(10_000_000_000_000, 10, 2000, 1000)]), 'Montant hors limites.')
10. $this->assertSame($message, $refus->getMessage()) ⟵ CalculateurLigneLimitesTest::assertRefuse()
11. $this->fail("Le calcul devait être refusé : {$message}") ⟵ CalculateurLigneLimitesTest::assertRefuse()
12. $this->assertRefuse(fn () => $c->chiffrerUneVente([self::ligneDeVente(50_000_000_000_000), self::ligneDeVente(50_000_000_000_000)]), 'Montant hors limites.')
13. $this->assertSame($message, $refus->getMessage()) ⟵ CalculateurLigneLimitesTest::assertRefuse()
14. $this->fail("Le calcul devait être refusé : {$message}") ⟵ CalculateurLigneLimitesTest::assertRefuse()
15. $this->assertRefuse(fn () => $c->chiffrerUneVente([[...self::ligneDeVente(1000), 'taux_tva_du_prix' => self::BORNE_DES_CENTIMES]]), 'Montant hors limites.')
16. $this->assertSame($message, $refus->getMessage()) ⟵ CalculateurLigneLimitesTest::assertRefuse()
17. $this->fail("Le calcul devait être refusé : {$message}") ⟵ CalculateurLigneLimitesTest::assertRefuse()
18. $this->assertRefuse(fn () => $c->chiffrerUnAchat([self::ligneDAchat(100_000_000_000_000_000, 10, 2000, 1000)]), 'Montant hors limites.')
19. $this->assertSame($message, $refus->getMessage()) ⟵ CalculateurLigneLimitesTest::assertRefuse()
20. $this->fail("Le calcul devait être refusé : {$message}") ⟵ CalculateurLigneLimitesTest::assertRefuse()
21. $this->assertRefuse(fn () => SaisieDecimale::enCentiemes(1e12), 'Montant hors limites.')
22. $this->assertSame(99_999_999_999_999, $c->chiffrerUneVente([self::ligneDeVente(99_999_999_999_999, 1, 0)])['total']['montant_ttc'])
~~~~~

## `test_les_plus_grandes_ecritures_permises_se_lisent_entieres`

- **Ligne** : 106
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (10) :

~~~~~
1. $this->assertSame(999_999_999_999_999_999, $c->enMillioniemes('999999999999.999999'))
2. $this->assertSame(1_500_000, $c->enMillioniemes('0000000000001.5'))
3. $this->assertSame(150, $c->enCentiemes('0000000000001.50'))
4. $this->assertSame('1000000.000000', $c->enDecimalAuMillionieme(1_000_000_000_000))
5. $this->assertSame('0.000000', $c->enDecimalAuMillionieme(0))
6. $this->assertSame(-12_500_000, $c->enMillioniemes('-12.5'))
7. $this->assertSame($message, $refus->getMessage()) ⟵ CalculateurLigneLimitesTest::assertRefuse()
8. $this->fail("Le calcul devait être refusé : {$message}") ⟵ CalculateurLigneLimitesTest::assertRefuse()
9. $this->assertRefuse(fn () => $c->enMillioniemes("1.5\n"), 'Prix illisible : une chaîne décimale exacte (six décimales au plus) ou un entier est attendu.')
10. $this->assertSame(['5,5 %', '20 %', '0 %'], [CalculateurLigne::tauxEnTexte(550), CalculateurLigne::tauxEnTexte(2000), CalculateurLigne::tauxEnTexte(0)])
~~~~~

## `test_un_montant_nul_se_calcule_sans_refus`

- **Ligne** : 125
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (4) :

~~~~~
1. $this->assertSame(['montant_ht' => 0, 'montant_tva' => 0, 'montant_ttc' => 0], $c->chiffrerUneVente([self::ligneDeVente(0, 3)])['total'])
2. $this->assertSame(['montant_ht' => 0, 'montant_tva' => 0, 'montant_ttc' => 0], $c->chiffrerUnAchat([self::ligneDAchat(0, 3)])['total'])
3. $this->assertSame(['montant_ht' => 0, 'montant_tva' => 0, 'montant_ttc' => 0], $c->chiffrerUnAchat([[...self::ligneDAchat(5_000_000), 'montant_ht' => 0]])['total'])
4. $this->assertSame(['montant_ht' => 2, 'montant_tva' => 0, 'montant_ttc' => 2], $c->chiffrerUnAchat([self::ligneDAchat(10_000, 2)])['total'])
~~~~~

## `test_chaque_ligne_d_un_achat_rend_le_ht_propose_a_cote_du_ht_retenu`

- **Ligne** : 141
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (1) :

~~~~~
1. $this->assertSame([['montant_ht' => 3003, 'montant_tva' => 601, 'montant_ttc' => 3604, 'montant_ht_calcule' => 3003], ['montant_ht' => 990, 'montant_tva' => 198, 'montant_ttc' => 1188, 'montant_ht_calcule' => 1000],], $achat['lignes'])
~~~~~

## `test_une_tva_ecrite_impossible_est_refusee_et_une_tva_egale_a_la_base_acceptee`

- **Ligne** : 156
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (20) :

~~~~~
1. $this->assertSame($message, $refus->getMessage()) ⟵ CalculateurLigneLimitesTest::assertRefuse()
2. $this->fail("Le calcul devait être refusé : {$message}") ⟵ CalculateurLigneLimitesTest::assertRefuse()
3. $this->assertRefuse(fn () => $c->chiffrerUnAchat([$dix], [2000 => -1]), 'La TVA à 20 % ne peut pas être négative.')
4. $this->assertSame($message, $refus->getMessage()) ⟵ CalculateurLigneLimitesTest::assertRefuse()
5. $this->fail("Le calcul devait être refusé : {$message}") ⟵ CalculateurLigneLimitesTest::assertRefuse()
6. $this->assertRefuse(fn () => $c->chiffrerUnAchat([self::ligneDAchat(10_000_000, 1, 0)], [0 => 5]), CalculateurLigne::REFUS_TVA_A_ZERO)
7. $this->assertSame($message, $refus->getMessage()) ⟵ CalculateurLigneLimitesTest::assertRefuse()
8. $this->fail("Le calcul devait être refusé : {$message}") ⟵ CalculateurLigneLimitesTest::assertRefuse()
9. $this->assertRefuse(fn () => $c->chiffrerUnAchat([$dix], [2000 => 1001]), 'La TVA à 20 % (10,01 €) ne peut pas dépasser sa base (10,00 €).')
10. $this->assertSame(1000, $c->chiffrerUnAchat([$dix], [2000 => 1000])['taux'][2000]['montant_tva'])
11. $this->assertSame($message, $refus->getMessage()) ⟵ CalculateurLigneLimitesTest::assertRefuse()
12. $this->fail("Le calcul devait être refusé : {$message}") ⟵ CalculateurLigneLimitesTest::assertRefuse()
13. $this->assertRefuse(fn () => $c->repartirUneTvaRetenue([self::part(1000, 200)], 2000, -1), 'La TVA à 20 % ne peut pas être négative.')
14. $this->assertSame($message, $refus->getMessage()) ⟵ CalculateurLigneLimitesTest::assertRefuse()
15. $this->fail("Le calcul devait être refusé : {$message}") ⟵ CalculateurLigneLimitesTest::assertRefuse()
16. $this->assertRefuse(fn () => $c->repartirUneTvaRetenue([self::part(1000, 0, 0)], 0, 1), CalculateurLigne::REFUS_TVA_A_ZERO)
17. $this->assertSame($message, $refus->getMessage()) ⟵ CalculateurLigneLimitesTest::assertRefuse()
18. $this->fail("Le calcul devait être refusé : {$message}") ⟵ CalculateurLigneLimitesTest::assertRefuse()
19. $this->assertRefuse(fn () => $c->repartirUneTvaRetenue([self::part(1000, 200)], 2000, 1001), 'La TVA à 20 % (10,01 €) ne peut pas dépasser sa base (10,00 €).')
20. $this->assertSame([1000], self::tva($c->repartirUneTvaRetenue([self::part(1000, 200)], 2000, 1000)))
~~~~~

## `test_une_tva_retenue_egale_a_la_somme_des_propositions_ne_change_rien`

- **Ligne** : 176
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (1) :

~~~~~
1. $this->assertSame([200, 200], self::tva($this->calculateur()->repartirUneTvaRetenue([self::part(1000, 200), self::part(1000, 200)], 2000, 400)))
~~~~~

## `test_l_ecart_d_une_tva_retenue_se_reporte_d_une_ligne_a_l_autre`

- **Ligne** : 194
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (9) :

~~~~~
1. $this->assertSame([1, 0], self::tva($c->repartirUneTvaRetenue([self::part(1, 0), self::part(1, 0)], 2000, 1)))
2. $this->assertSame([0], self::tva($c->repartirUneTvaRetenue([self::part(0, 5)], 2000, 0)))
3. $this->assertSame([2, 3], self::tva($c->repartirUneTvaRetenue([self::part(2, 2), self::part(10, 0)], 2000, 5)))
4. $this->assertSame([0, 0], self::tva($c->repartirUneTvaRetenue([self::part(10, 0), self::part(10, 2)], 2000, 0)))
5. $this->assertSame([0, 0], self::tva($c->repartirUneTvaRetenue([self::part(10, 5), self::part(10, 0)], 2000, 0)))
6. $this->assertSame([5, 6, 1], self::tva($c->repartirUneTvaRetenue([self::part(10, 0), self::part(10, 0), self::part(1, 1)], 2000, 12)))
7. $this->assertSame([7, 0, 12, 10], self::tva($c->repartirUneTvaRetenue([self::part(8, 0), self::part(0, 0), self::part(12, 2), self::part(10, 8)], 2000, 29)))
8. $this->assertSame([0, 0, 1], self::tva($c->repartirUneTvaRetenue([self::part(10, 0), self::part(10, 0), self::part(10, 5)], 2000, 1)))
9. $this->assertSame([4, 0, 7], self::tva($c->repartirUneTvaRetenue([self::part(7, 5), self::part(6, 0), self::part(12, 9)], 2000, 11)))
~~~~~

## `test_une_part_negative_d_un_demi_centime_s_arrondit_en_s_eloignant_de_zero`

- **Ligne** : 216
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (1) :

~~~~~
1. $this->assertSame([0, 1], self::tva($this->calculateur()->repartirUneTvaRetenue([self::part(1, 1), self::part(1, 1)], 2000, 1)))
~~~~~

## `test_la_part_d_une_base_d_un_centime_retire_toute_la_tva_proposee_en_trop`

- **Ligne** : 229
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (1) :

~~~~~
1. $this->assertSame([0], self::tva($this->calculateur()->repartirUneTvaRetenue([self::part(1, 3)], 2000, 0)))
~~~~~

## `test_un_retour_au_fournisseur_ne_propose_jamais_un_montant_negatif`

- **Ligne** : 242
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (4) :

~~~~~
1. $this->assertSame($rien, $c->retourDAchat($cables, 2, ['montant_ht' => 5000, 'montant_tva' => 1000]))
2. $this->assertSame($rien, $c->retourDAchat($cables, 2, ['montant_ht' => 4000, 'montant_tva' => 800]))
3. $this->assertSame(['montant_ht' => 100, 'montant_tva' => 0, 'montant_ttc' => 100, 'montant_ht_calcule' => 3900], $c->retourDAchat($cables, 2, ['montant_ht' => 100, 'montant_tva' => 900], 100))
4. $this->assertSame(['montant_ht' => 100, 'montant_tva' => 0, 'montant_ttc' => 100, 'montant_ht_calcule' => 3900], $c->retourDAchat($cables, 2, ['montant_ht' => 100, 'montant_tva' => 40], 100))
~~~~~

## `test_le_ht_d_un_achat_s_arrondit_une_fois_au_centime`

- **Ligne** : 262
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (5) :

~~~~~
1. $this->assertSame(1, $ht(10_001, 1, 1))
2. $this->assertSame(1, $ht(25_000, 1, 6000))
3. $this->assertSame(2_060_369_237, $ht(59_210_095_998, 648, 4630))
4. $this->assertSame(940_371_898, $ht(88_418_129_245, 159, 3311))
5. $this->assertSame(131_204_071, $ht(13_506_364_996, 288, 6627))
~~~~~

## `test_les_couts_et_les_prix_tombent_au_bon_dix_millieme_et_au_bon_centime`

- **Ligne** : 282
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (13) :

~~~~~
1. $this->assertSame(100000000, $c->coutUnitaireNet(10000000000, 0))
2. $this->assertSame(70442877906719, $c->coutUnitaireNet(8911180000850000, 1500, 700))
3. $this->assertSame(59933575354109, $c->coutUnitaireNet(9035666418530000, 3300, 100))
4. $this->assertSame(15762485459273, $c->coutUnitaireNet(7005549093010000, 7500, 1000))
5. $this->assertSame(7677477, $c->beneficeUnitaire(7741616, 6413893))
6. $this->assertSame(33890, $c->coutMoyenPondere([['quantite' => 41, 'cout_unitaire' => 20943], ['quantite' => 14, 'cout_unitaire' => 98097], ['quantite' => 21, 'cout_unitaire' => 16361]]))
7. $this->assertSame(['montant_ht' => 10000, 'montant_tva' => 2000, 'montant_ttc' => 12000], $c->valeurAuCoutMoyen(1, 1000000, 2000))
8. $this->assertSame(['montant_ht' => 1000000, 'montant_tva' => 200000, 'montant_ttc' => 1200000], $c->valeurAuCoutMoyen(100, 1000000, 2000))
9. $this->assertSame(21990, $c->prixTtcArrondi(1832540, 2000))
10. $this->assertSame(2000, $c->prixTtcArrondi(100000, 10000))
11. $this->assertSame($message, $refus->getMessage()) ⟵ CalculateurLigneLimitesTest::assertRefuse()
12. $this->fail("Le calcul devait être refusé : {$message}") ⟵ CalculateurLigneLimitesTest::assertRefuse()
13. $this->assertRefuse(fn () => $c->valeurAuCoutMoyen(1, 1000000, 10100), 'Le taux de TVA doit être compris entre 0 et 100 %.')
~~~~~

## `test_le_cout_unitaire_et_le_prix_d_un_achat_se_lisent_au_bon_chiffre`

- **Ligne** : 310
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (3) :

~~~~~
1. $this->assertSame([33333, 32500, 6667], [$c->coutUnitaireDuHt(1000, 3), $c->coutUnitaireDuHt(1000, 3, 250), $c->coutUnitaireDuHt(200, 3)])
2. $this->assertSame(['0,1234 €', '1 234,50 €', '-12,50 €', '-0,1234 €', '0,00 €', '1 000 000,00 €', '999 999,999999 €'], array_map($c->prixUnitaireExact(...), [123400, 1234500000, -12500000, -123400, 0, 1_000_000_000_000, 999_999_999_999]),)
3. $this->assertSame(['0.1234', '12.50', '8.333333', '-0.05', '0.00'], array_map($c->prixUnitaireExactEnDecimal(...), [123400, 12500000, 8333333, -50000, 0]),)
~~~~~

## `test_le_cout_moyen_apres_une_sortie_accepte_des_valeurs_nulles`

- **Ligne** : 331
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (4) :

~~~~~
1. $this->assertNull($c->coutMoyenApresUneSortie(0, 60000, 0, 100000))
2. $this->assertSame(60000, $c->coutMoyenApresUneSortie(20, 60000, 0, 100000))
3. $this->assertSame(40000, $c->coutMoyenApresUneSortie(10, 20000, 5, 0))
4. $this->assertSame(0, $c->coutMoyenApresUneSortie(10, 0, 5, 0))
~~~~~

## `test_les_conversions_en_centimes_arrondissent_au_bon_endroit`

- **Ligne** : 350
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (4) :

~~~~~
1. $this->assertSame(-1250, $c->sommer([null]) - $c->sommer(['12.50']))
2. $this->assertSame(0, SaisieDecimale::enCentiemes($sousLeDemiCentime))
3. $this->assertSame(101, SaisieDecimale::enCentiemes(1.005))
4. $this->assertSame(101, SaisieDecimale::enCentiemes('1.005'))
~~~~~

## `test_une_ecriture_se_lit_chiffre_a_chiffre_jusqu_a_douze_chiffres_entiers`

- **Ligne** : 372
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (24) :

~~~~~
1. $this->assertSame([150, -5, -1250, 0, 99_999_999_999_999], [$c->enCentiemes('1.5'), $c->enCentiemes('-0.05'), $c->enCentiemes('-12.5'), $c->enCentiemes('-0'), $c->enCentiemes('999999999999.99')])
2. $this->assertSame([1_500_000, -50_000, 999_999_999_999_000_000], [$c->enMillioniemes('1.5'), $c->enMillioniemes('-0.05'), $c->enMillioniemes('999999999999')])
3. $this->assertSame([99_999_999_999_900, -99_999_999_999_900, 999_999_999_999_000_000], [$c->enCentiemes(999_999_999_999), $c->enCentiemes(-999_999_999_999), $c->enMillioniemes(999_999_999_999)])
4. $this->assertSame($message, $refus->getMessage()) ⟵ CalculateurLigneLimitesTest::assertRefuse()
5. $this->fail("Le calcul devait être refusé : {$message}") ⟵ CalculateurLigneLimitesTest::assertRefuse()
6. $this->assertRefuse(fn () => $c->enCentiemes('1000000000000'), 'Montant hors limites.')
7. $this->assertSame($message, $refus->getMessage()) ⟵ CalculateurLigneLimitesTest::assertRefuse()
8. $this->fail("Le calcul devait être refusé : {$message}") ⟵ CalculateurLigneLimitesTest::assertRefuse()
9. $this->assertRefuse(fn () => $c->enCentiemes('-1000000000000.00'), 'Montant hors limites.')
10. $this->assertSame($message, $refus->getMessage()) ⟵ CalculateurLigneLimitesTest::assertRefuse()
11. $this->fail("Le calcul devait être refusé : {$message}") ⟵ CalculateurLigneLimitesTest::assertRefuse()
12. $this->assertRefuse(fn () => $c->enMillioniemes('1000000000000'), 'Montant hors limites.')
13. $this->assertSame($message, $refus->getMessage()) ⟵ CalculateurLigneLimitesTest::assertRefuse()
14. $this->fail("Le calcul devait être refusé : {$message}") ⟵ CalculateurLigneLimitesTest::assertRefuse()
15. $this->assertRefuse(fn () => $c->enMillioniemes(1_000_000_000_000), 'Montant hors limites.')
16. $this->assertSame($message, $refus->getMessage()) ⟵ CalculateurLigneLimitesTest::assertRefuse()
17. $this->fail("Le calcul devait être refusé : {$message}") ⟵ CalculateurLigneLimitesTest::assertRefuse()
18. $this->assertRefuse(fn () => $c->enMillioniemes(-1_000_000_000_000), 'Montant hors limites.')
19. $this->assertSame($message, $refus->getMessage()) ⟵ CalculateurLigneLimitesTest::assertRefuse()
20. $this->fail("Le calcul devait être refusé : {$message}") ⟵ CalculateurLigneLimitesTest::assertRefuse()
21. $this->assertRefuse(fn () => $c->enCentiemes("1.50\n"), 'Montant illisible : une chaîne décimale exacte (deux décimales au plus) ou un entier est attendu.')
22. $this->assertSame($message, $refus->getMessage()) ⟵ CalculateurLigneLimitesTest::assertRefuse()
23. $this->fail("Le calcul devait être refusé : {$message}") ⟵ CalculateurLigneLimitesTest::assertRefuse()
24. $this->assertRefuse(fn () => $c->enMillioniemes('x1.5'), 'Prix illisible : une chaîne décimale exacte (six décimales au plus) ou un entier est attendu.')
~~~~~

## `test_le_dernier_article_d_un_stock_sans_valeur_restante_vaut_zero`

- **Ligne** : 393
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (1) :

~~~~~
1. $this->assertSame([0, 0, 15000], [$c->coutMoyenApresUneSortie(2, 0, 1, 0), $c->coutMoyenApresUneSortie(2, 10000, 1, 50000), $c->coutMoyenApresUneSortie(2, 20000, 1, 25000),])
~~~~~
