# `tests/Feature/Facturation/PolitiqueDArrondiTest.php`

- **Sort du fichier** : adapter
- **Module** : 6 (10)
- **Objet** : Ventes, factures, avoirs, paiements, caisse et clôtures.
- **Tests** : 10 ; **assertions** (développées dans les aides) : 86 ; sorts : adapter 10

## `test_un_ticket_de_deux_articles_a_25_euros_porte_41_67_ht_sur_le_ticket_son_pdf_sa_fiche_et_la_cloture_qui_ne_compte_que_lui`

- **Ligne** : 137
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `magasin()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->vendreALaCaisse($this->comptoir(), [[$tshirt, 2]])` ; `Livewire::test(ViewFacture::class, ['record' => $ticket->getRouteKey()])` ; `app(CloturerCaisseAction::class)` ; `->handle(self::auteur(), $magasin, Calendrier::deParis()->jourDe($ticket->date_emission))` ; `app(ChiffreDAffaires::class)` ; `Livewire::test(FacturesApercu::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (17) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ PolitiqueDArrondiTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertSame(['41.67', '8.33', '50.00'], [$ticket->total_ht, $ticket->total_tva, $ticket->total_ttc])
3. $this->assertSame([['41.67', '8.33', '50.00']], $this->montantsDesLignes($ticket))
4. $this->assertSame([['ht' => 4167, 'tva' => 833, 'ttc' => 5000]], array_map(fn (array $ligne): array => Arr::only($ligne, ['ht', 'tva', 'ttc']), $signe['lignes']))
5. $this->assertSame([['taux' => 2000, 'ht' => 4167, 'tva' => 833, 'ttc' => 5000]], $signe['ventilation'])
6. $this->assertSame(['ht' => 4167, 'tva' => 833, 'ttc' => 5000], $signe['totaux'])
7. $this->assertStringContainsString('41,67 €', $pdf)
8. $this->assertStringContainsString('8,33 €', $pdf)
9. $this->assertStringNotContainsString('41,66 €', $pdf)
10. ->assertSee('41,67')
11. ->assertSee('8,33')
12. ->assertDontSee('41,66')
13. $this->assertSame(['41.67', '8.33', '50.00'], [$cloture->total_ht, $cloture->total_tva, $cloture->total_ttc])
14. $this->assertSame(['ht' => 4167, 'tva' => 833, 'ttc' => 5000, 'factures' => 1, 'avoirs' => 0], app(ChiffreDAffaires::class)->netSurPeriode($magasin->calendrier(), Calendrier::deParis()->aujourdhui(), Calendrier::deParis()->aujourdhui()))
15. ->assertSeeInOrder(['Cette semaine', '41,67 € HT', '50,00 € TTC · 1 facture'])
16. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
17. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_cinquante_euros_ttc_font_41_67_ht_a_l_ecran_et_sur_la_vente_quel_que_soit_le_decoupage_et_le_client`

- **Ligne** : 197
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : DataProvider ; fabriques : `Client (professionnel)` ; aides : `magasin()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(Caisse::class)` ; `->fillForm(['client_id' => $client->id, 'lignes' => $lignes, 'mode_paiement' => ModePaiement::Especes->value, 'montant_recu' => 50])` ; `->call('encaisser')` ; `Livewire::test(ViewFacture::class, ['record' => $vente->getRouteKey()])` ; `app(CloturerCaisseAction::class)` ; `->handle(self::auteur(), $magasin, Calendrier::deParis()->jourDe($vente->date_emission))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (14) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ PolitiqueDArrondiTest::magasin() → TestCase::ouvrirUneSociete()
2. ->assertSee('Total HT 41,67 € · TVA 8,33 € · Total TTC 50,00 €')
3. ->assertHasNoFormErrors()
4. $this->assertSame(['41.67', '8.33', '50.00'], [$vente->total_ht, $vente->total_tva, $vente->total_ttc])
5. $this->assertSame($lignesAttendues, $this->montantsDesLignes($vente))
6. $this->assertSame(['ht' => 4167, 'tva' => 833, 'ttc' => 5000], $this->documentSigne($vente)['totaux'])
7. $this->assertSame([['taux' => 2000, 'ht' => 4167, 'tva' => 833, 'ttc' => 5000]], $this->documentSigne($vente)['ventilation'])
8. $this->assertStringContainsString('41,67 €', $this->pdf($vente))
9. $this->assertStringNotContainsString('41,66 €', $this->pdf($vente))
10. ->assertSee('41,67')
11. ->assertSee('8,33')
12. $this->assertSame(['41.67', '8.33', '50.00'], [$cloture->total_ht, $cloture->total_tva, $cloture->total_ttc])
13. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
14. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_quatre_articles_a_65_euros_ttc_font_216_67_ht_et_43_33_de_tva_en_une_ou_quatre_lignes`

- **Ligne** : 266
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : DataProvider ; aides : `magasin()`, `facturerUnProfessionnel()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->vendreALaCaisse($this->comptoir(), $articles)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (15) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ PolitiqueDArrondiTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertSame(['216.67', '43.33', '260.00'], [$vente->total_ht, $vente->total_tva, $vente->total_ttc])
3. $this->assertSame($lignesAttendues, $this->montantsDesLignes($vente))
4. $this->assertSame(array_fill(0, count($quantites), '54.166667'), $vente->lignes()->orderBy('ordre')->pluck('prix_unitaire_ht')->all())
5. $this->assertSame(['ht' => 21667, 'tva' => 4333, 'ttc' => 26000], $signe['totaux'])
6. $this->assertSame([['taux' => 2000, 'ht' => 21667, 'tva' => 4333, 'ttc' => 26000]], $signe['ventilation'])
7. $this->assertSame(array_fill(0, count($quantites), 54166667), array_column($signe['lignes'], 'prix_unitaire_ht'))
8. $this->assertStringContainsString('216,67 €', $pdf)
9. $this->assertStringContainsString('43,33 €', $pdf)
10. $this->assertStringNotContainsString('216,68 €', $pdf)
11. $this->assertStringContainsString($professionnel ? '54,17 €' : '65,00 €', $pdf)
12. $this->assertSame(count($quantites), substr_count($pdf, 'PU HT exact : 54,166667 €'))
13. $this->assertStringNotContainsString('54,166667', $pdf)
14. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
15. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_deux_tickets_de_25_euros_font_41_66_ht_dans_la_cloture_qui_additionne_les_tickets`

- **Ligne** : 296
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `magasin()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->vendreALaCaisse($this->comptoir(), [[$tshirt, 1]])` ; `app(CloturerCaisseAction::class)` ; `->handle(self::auteur(), $magasin, Calendrier::deParis()->jourDe($premier->date_emission))` ; `app(ChiffreDAffaires::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ PolitiqueDArrondiTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertSame(['20.83', '4.17', '25.00'], [$premier->total_ht, $premier->total_tva, $premier->total_ttc])
3. $this->assertSame(['20.83', '4.17', '25.00'], [$second->total_ht, $second->total_tva, $second->total_ttc])
4. $this->assertSame(['41.66', '8.34', '50.00'], [$cloture->total_ht, $cloture->total_tva, $cloture->total_ttc])
5. $this->assertSame(['ht' => 4166, 'tva' => 834, 'ttc' => 5000, 'factures' => 2, 'avoirs' => 0], app(ChiffreDAffaires::class)->netSurPeriode($magasin->calendrier(), Calendrier::deParis()->aujourdhui(), Calendrier::deParis()->aujourdhui()))
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_meme_panier_donne_les_memes_montants_a_un_particulier_et_a_un_professionnel`

- **Ligne** : 321
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client` ; aides : `magasin()`, `facturerUnProfessionnel()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->vendreALaCaisse(Client::factory()->create(), $panier)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ PolitiqueDArrondiTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertSame([['20.83', '4.17', '25.00'], ['20.83', '4.17', '25.00'], ['8.33', '1.66', '9.99']], $this->montantsDesLignes($vente))
3. $this->assertSame([['taux_tva' => '20.00', 'montant_ht' => '49.99', 'montant_tva' => '10.00', 'montant_ttc' => '59.99']], $vente->ventilation_tva)
4. $this->assertSame(['49.99', '10.00', '59.99'], [$vente->total_ht, $vente->total_tva, $vente->total_ttc])
5. $this->assertStringStartsWith('TK-', $ticket->numero)
6. $this->assertStringStartsWith('FAC-', $facture->numero)
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_facture_professionnelle_n_ajoute_jamais_un_centime_au_prix`

- **Ligne** : 346
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `magasin()`, `facturerUnProfessionnel()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ PolitiqueDArrondiTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertSame(['8.32', '1.67', '9.99'], [$facture->total_ht, $facture->total_tva, $facture->total_ttc])
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_retour_complet_reprend_exactement_les_montants_de_la_vente`

- **Ligne** : 363
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client` ; aides : `magasin()`, `facturerUnProfessionnel()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->vendreALaCaisse(Client::factory()->create(), $panier)` ; `app(EnregistrerAvoirAction::class)` ; `->handle(self::auteur(), $vente->client, $vente->lignes()->orderBy('ordre')->get()->map(fn (object $ligne): array => ['ligne_facture_id' => $ligne->i…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ PolitiqueDArrondiTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertSame([['20.84', '4.16', '25.00'], ['20.83', '4.17', '25.00'], ['18.96', '1.04', '20.00']], $this->montantsDesLignes($vente))
3. $this->assertSame($this->montantsDesLignes($vente), $this->montantsDesLignes($avoir))
4. $this->assertSame([$vente->total_ht, $vente->total_tva, $vente->total_ttc], [$avoir->total_ht, $avoir->total_tva, $avoir->total_ttc])
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_retours_partiels_soldent_la_ligne_au_centime`

- **Ligne** : 391
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client` ; aides : `magasin()`, `facturerUnProfessionnel()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->vendreALaCaisse(Client::factory()->create(), [[$stylo, 3]])` ; `app(EnregistrerAvoirAction::class)` ; `->handle(self::auteur(), $vente->client, [['ligne_facture_id' => $ligne->id, 'quantite' => 1]], 'Retour')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ PolitiqueDArrondiTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertSame(['2.47', '0.50', '2.97'], [$ligne->montant_ht, $ligne->montant_tva, $ligne->montant_ttc])
3. $this->assertSame([['0.82', '0.17', '0.99'], ['0.82', '0.17', '0.99'], ['0.83', '0.16', '0.99']], $retours)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_cloture_additionne_les_tickets_et_les_avoirs_enregistres`

- **Ligne** : 418
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `magasin()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->vendreALaCaisse($this->comptoir(), [[$tshirt, 2]])` ; `$this->vendreALaCaisse($this->comptoir(), [[$casquette, 2]])` ; `$this->vendreALaCaisse($this->comptoir(), [[$livre, 1]])` ; `app(EnregistrerAvoirAction::class)` ; `->handle(self::auteur(), $this->comptoir(), [['ligne_facture_id' => $premier->lignes->sole()->id, 'quantite' => 1]], 'Retour')` ; `app(CloturerCaisseAction::class)` ; `->handle(self::auteur(), $magasin, Calendrier::deParis()->jourDe($premier->date_emission))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ PolitiqueDArrondiTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertSame([['41.67', '8.33', '50.00'], ['29.17', '5.83', '35.00'], ['9.48', '0.52', '10.00'], ['20.83', '4.17', '25.00']], [[$premier->total_ht, $premier->total_tva, $premier->total_ttc], [$second->total_ht, $second->total_tva, $second->total_ttc], [$troisieme->total_ht, $troisieme->total_tva, $troisieme->total_ttc], [$avoir->total_ht, $avoir->total_tva, $avoir->total_ttc]],)
3. $this->assertSame(['59.49', '10.51', '70.00'], [$cloture->total_ht, $cloture->total_tva, $cloture->total_ttc])
4. $this->assertSame([['taux_tva' => '20.00', 'montant_ht' => '50.01', 'montant_tva' => '9.99', 'montant_ttc' => '60.00'], ['taux_tva' => '5.50', 'montant_ht' => '9.48', 'montant_tva' => '0.52', 'montant_ttc' => '10.00'],], $cloture->ventilation_tva)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_hors_tva_et_franchise_gardent_leur_principe`

- **Ligne** : 448
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Magasin`, `Client`, `Magasin (avecLaSociete)` ; horloge : `$this->travelTo(self::aParis('2026-10-14 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `->set(Magasin::factory()->create(['code' => 'LYON1']))` ; `app(EmettreFactureAction::class)` ; `->handle(self::auteur(), app(CreerFactureAction::class)->handle(self::auteur(), Client::factory()->create(), [['produit_id' => $cable->id, 'quantite'…` ; `app(CreerFactureAction::class)` ; `->handle(self::auteur(), Client::factory()->create(), [['produit_id' => $cable->id, 'quantite' => 2]], [ 'nature_operation' => NatureOperation::Expor…` ; `->set(Magasin::factory()->avecLaSociete(['regime_tva' => RegimeTva::FranchiseEnBase])->create(['code' => 'PARIS1']))` ; `->handle(self::auteur(), app(CreerFactureAction::class)->handle(self::auteur(), Client::factory()->create(), [['produit_id' => $cableEnFranchise->id,…` ….
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertSame(['66.67', '0.00', '66.67'], [$export->total_ht, $export->total_tva, $export->total_ttc])
2. $this->assertSame(['80.00', '0.00', '80.00'], [$franchise->total_ht, $franchise->total_tva, $franchise->total_ttc])
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
