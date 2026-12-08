# `tests/Unit/ReglementComptantTest.php`

- **Sort du fichier** : garder
- **Module** : 6 (3)
- **Objet** : Calcul des ventes et des paiements.
- **Tests** : 3 ; **assertions** (développées dans les aides) : 15 ; sorts : garder 3

## `test_a_la_caisse_le_prelevement_est_refuse_et_hors_de_la_caisse_chaque_mode_regle`

- **Ligne** : 24
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (5) :

~~~~~
1. $this->assertSame($message, $refus->getMessage()) ⟵ ReglementComptantTest::assertRefuse()
2. $this->fail("Le règlement devait être refusé : {$message}") ⟵ ReglementComptantTest::assertRefuse()
3. $this->assertRefuse(fn () => new ReglementComptant([new PartDeReglement(ModePaiement::Especes, 500), new PartDeReglement(ModePaiement::Prelevement, 100)]), 'Le prélèvement ne règle pas une vente à la caisse.')
4. $this->assertSame([true, 750], [$aLaCaisse->aLaCaisse, $aLaCaisse->totalDesParts()])
5. $this->assertSame([false, 1000, [ModePaiement::Prelevement, ModePaiement::Virement]], [$horsDeLaCaisse->aLaCaisse, $horsDeLaCaisse->totalDesParts(), array_map(fn (PartDeReglement $part): ModePaiement => $part->mode, $horsDeLaCaisse->parts),])
~~~~~

## `test_un_mode_ne_regle_qu_une_part_et_un_bon_d_avoir_ne_se_presente_qu_a_la_caisse`

- **Ligne** : 44
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `(new ReglementComptant([], [' av-lyon1-2026-000002 ', 'AV-LYON1-2026-000001']))`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (7) :

~~~~~
1. $this->assertSame($message, $refus->getMessage()) ⟵ ReglementComptantTest::assertRefuse()
2. $this->fail("Le règlement devait être refusé : {$message}") ⟵ ReglementComptantTest::assertRefuse()
3. $this->assertRefuse(fn () => new ReglementComptant([new PartDeReglement(ModePaiement::Cheque, 500), new PartDeReglement(ModePaiement::Cheque, 100)]), 'Chaque mode ne règle qu\'une part du règlement.')
4. $this->assertSame($message, $refus->getMessage()) ⟵ ReglementComptantTest::assertRefuse()
5. $this->fail("Le règlement devait être refusé : {$message}") ⟵ ReglementComptantTest::assertRefuse()
6. $this->assertRefuse(fn () => new ReglementComptant([new PartDeReglement(ModePaiement::Virement, 500)], ['AV-LYON1-2026-000001'], false), Avoir::BON_D_AVOIR_HORS_DE_LA_CAISSE)
7. $this->assertSame(['AV-LYON1-2026-000002', 'AV-LYON1-2026-000001'], (new ReglementComptant([], [' av-lyon1-2026-000002 ', 'AV-LYON1-2026-000001']))->bonsDAvoir)
~~~~~

## `test_l_ecart_entre_les_parts_et_ce_qui_reste_a_payer_se_dit_en_euros`

- **Ligne** : 52
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (3) :

~~~~~
1. $this->assertSame('Il reste 12,50 € à répartir.', ReglementComptant::ecartEntre(1000, 2250))
2. $this->assertSame('Les parts dépassent le total de 0,01 €.', ReglementComptant::ecartEntre(2251, 2250))
3. $this->assertNull(ReglementComptant::ecartEntre(2250, 2250))
~~~~~
