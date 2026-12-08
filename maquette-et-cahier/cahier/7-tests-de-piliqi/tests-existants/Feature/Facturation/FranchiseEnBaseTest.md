# `tests/Feature/Facturation/FranchiseEnBaseTest.php`

- **Sort du fichier** : adapter
- **Module** : 6 (14)
- **Objet** : Ventes, factures, avoirs, paiements, caisse et clôtures.
- **Tests** : 14 ; **assertions** (développées dans les aides) : 77 ; sorts : adapter 14

## `test_un_ticket_en_franchise_est_a_zero_pour_cent_au_meme_prix_ttc_avec_la_mention`

- **Ligne** : 51
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `magasin()`, `produitA12Euros()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `MENTION`.
- **Geste** : `$this->encaisser($this->produitA12Euros(), 3)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertSame(['0.00', '12.000000', '12.00'], [$ligne->taux_tva, $ligne->prix_unitaire_ht, $ligne->prix_unitaire_ttc])
2. $this->assertSame(['36.00', '0.00', '36.00'], [$ticket->total_ht, $ticket->total_tva, $ticket->total_ttc])
3. $this->assertTrue($ticket->franchise_en_base)
4. $this->assertStringContainsString(self::MENTION, $this->pdfDeLaFacture($ticket))
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_meme_ticket_au_reel_coute_le_meme_prix_ttc_sans_la_mention`

- **Ligne** : 68
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `magasin()`, `produitA12Euros()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `MENTION`.
- **Geste** : `$this->encaisser($this->produitA12Euros(), 3)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertSame('20.00', $ticket->lignes->sole()->taux_tva)
2. $this->assertSame(['30.00', '6.00', '36.00'], [$ticket->total_ht, $ticket->total_tva, $ticket->total_ttc])
3. $this->assertFalse($ticket->franchise_en_base)
4. $this->assertStringNotContainsString(self::MENTION, $this->pdfDeLaFacture($ticket))
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_en_franchise_une_ligne_remisee_et_son_retour_coutent_le_meme_prix_a_tout_client`

- **Ligne** : 99
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : DataProvider ; fabriques : `Client (professionnel)`, `Client`, `Produit` ; aides : `magasin()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(EmettreFactureAction::class)` ; `->handle(self::auteur(), app(CreerFactureAction::class)->handle(self::auteur(), $client, [ ['produit_id' => $produit->id, 'quantite' => 3, 'remise_po…` ; `app(CreerFactureAction::class)` ; `->handle(self::auteur(), $client, [ ['produit_id' => $produit->id, 'quantite' => 3, 'remise_pourcentage' => 50], ])` ; `app(EnregistrerAvoirAction::class)` ; `->handle(self::auteur(), $client, [['ligne_facture_id' => $facture->lignes->sole()->id, 'quantite' => 1]])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertSame(['14.98', '0.00', '14.98'], [$facture->total_ht, $facture->total_tva, $facture->total_ttc])
2. $this->assertSame(['4.99', '0.00', '4.99'], [$avoir->total_ht, $avoir->total_tva, $avoir->total_ttc])
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_ligne_de_service_saisie_a_10_pour_cent_est_enregistree_a_zero_en_franchise`

- **Ligne** : 114
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client`, `Service` ; aides : `magasin()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerFactureAction::class)` ; `->handle(self::auteur(), Client::factory()->create(), [ ['service_id' => Service::factory()->create()->id, 'prix_unitaire_ttc' => '25.00', 'taux_tva'…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->assertSame(['0.00', '25.000000', '25.00', '0.00', '25.00'], [$ligne->taux_tva, $ligne->prix_unitaire_ht, $ligne->montant_ht, $ligne->montant_tva, $ligne->montant_ttc])
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_avoir_sur_un_ticket_en_franchise_reprend_la_franchise_et_sa_mention`

- **Ligne** : 126
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `magasin()`, `produitA12Euros()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `MENTION`.
- **Geste** : `$this->encaisser($this->produitA12Euros(), 3)` ; `app(EnregistrerAvoirAction::class)` ; `->handle(self::auteur(), $ticket->client, [['ligne_facture_id' => $ticket->lignes->sole()->id, 'quantite' => 1]])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertSame(['12.00', '0.00', '12.00'], [$avoir->total_ht, $avoir->total_tva, $avoir->total_ttc])
2. $this->assertSame('0.00', $avoir->lignes->sole()->taux_tva)
3. $this->assertTrue($avoir->franchise_en_base)
4. $this->assertStringContainsString(self::MENTION, $this->pdfDeLAvoir($avoir))
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_brouillon_enregistre_au_reel_ne_s_emet_plus_une_fois_le_magasin_en_franchise`

- **Ligne** : 139
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client` ; aides : `magasin()`, `produitA12Euros()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerFactureAction::class)` ; `->handle(self::auteur(), Client::factory()->create(), [['produit_id' => $this->produitA12Euros()->id, 'quantite' => 3]])` ; `$this->reglerLaSociete($magasin, ['regime_tva' => RegimeTva::FranchiseEnBase])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (9) :

~~~~~
1. $this->fail('L\'émission aurait dû être refusée.') ⟵ FranchiseEnBaseTest::assertEmissionRefusee()
2. $this->assertSame(self::REFUS_REGIME_CHANGE, $refus->getMessage()) ⟵ FranchiseEnBaseTest::assertEmissionRefusee()
3. $this->assertEmissionRefusee($brouillon)
4. $this->assertSame([StatutFacture::Brouillon, null, false], [$brouillon->statut, $brouillon->numero, $brouillon->franchise_en_base])
5. $this->assertSame(['30.00', '6.00', '36.00'], [$brouillon->total_ht, $brouillon->total_tva, $brouillon->total_ttc])
6. $this->assertSame('20.00', $brouillon->lignes->sole()->taux_tva)
7. $this->assertSame(0, EnregistrementFiscal::query()->where('document_type', $brouillon->getMorphClass())->count())
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_brouillon_enregistre_en_franchise_ne_s_emet_plus_une_fois_le_magasin_sorti_de_la_franchise`

- **Ligne** : 154
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client` ; aides : `magasin()`, `produitA12Euros()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerFactureAction::class)` ; `->handle(self::auteur(), Client::factory()->create(), [['produit_id' => $this->produitA12Euros()->id, 'quantite' => 3]])` ; `$this->reglerLaSociete($magasin, ['regime_tva' => RegimeTva::ReelNormalMensuel])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->fail('L\'émission aurait dû être refusée.') ⟵ FranchiseEnBaseTest::assertEmissionRefusee()
2. $this->assertSame(self::REFUS_REGIME_CHANGE, $refus->getMessage()) ⟵ FranchiseEnBaseTest::assertEmissionRefusee()
3. $this->assertEmissionRefusee($brouillon)
4. $this->assertSame([StatutFacture::Brouillon, null, true], [$brouillon->statut, $brouillon->numero, $brouillon->franchise_en_base])
5. $this->assertSame(['36.00', '0.00', '36.00'], [$brouillon->total_ht, $brouillon->total_tva, $brouillon->total_ttc])
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_brouillon_reenregistre_apres_le_passage_en_franchise_s_emet_a_zero_pour_cent`

- **Ligne** : 172
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client` ; aides : `magasin()`, `produitA12Euros()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:15:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerFactureAction::class)` ; `->handle(self::auteur(), $client, [['produit_id' => $produit->id, 'quantite' => 3]])` ; `$this->reglerLaSociete($magasin, ['regime_tva' => RegimeTva::FranchiseEnBase])` ; `app(EmettreFactureAction::class)` ; `->handle(self::auteur(), app(ModifierFactureAction::class)->handle(self::auteur(), $brouillon, $client, [['produit_id' => $produit->id, 'quantite' =>…` ; `app(ModifierFactureAction::class)` ; `->handle(self::auteur(), $brouillon, $client, [['produit_id' => $produit->id, 'quantite' => 3]])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->fail('L\'émission aurait dû être refusée.') ⟵ FranchiseEnBaseTest::assertEmissionRefusee()
2. $this->assertSame(self::REFUS_REGIME_CHANGE, $refus->getMessage()) ⟵ FranchiseEnBaseTest::assertEmissionRefusee()
3. $this->assertEmissionRefusee($brouillon)
4. $this->assertSame('TK-LYON1-2026-000001', $ticket->numero)
5. $this->assertSame(['36.00', '0.00', '36.00'], [$ticket->total_ht, $ticket->total_tva, $ticket->total_ttc])
6. $this->assertTrue($ticket->franchise_en_base)
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_ticket_emis_en_franchise_garde_sa_mention_apres_la_sortie_de_la_franchise`

- **Ligne** : 189
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `magasin()`, `produitA12Euros()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `MENTION`.
- **Geste** : `$this->encaisser($this->produitA12Euros(), 1)` ; `$this->reglerLaSociete($magasin, ['regime_tva' => RegimeTva::ReelNormalMensuel])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->assertStringContainsString(self::MENTION, $this->pdfDeLaFacture($ticket->fresh()))
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_devis_en_franchise_est_a_zero_pour_cent_avec_la_mention`

- **Ligne** : 199
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client` ; aides : `magasin()`, `produitA12Euros()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `MENTION`.
- **Geste** : `app(CreerDevisAction::class)` ; `->handle(self::auteur(), Client::factory()->create(), [['produit_id' => $this->produitA12Euros()->id, 'quantite' => 3]])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertSame('0.00', $devis->lignes->sole()->taux_tva)
2. $this->assertSame(['36.00', '0.00', '36.00'], [$devis->total_ht, $devis->total_tva, $devis->total_ttc])
3. $this->assertStringContainsString(self::MENTION, $this->pdfDuDevis($devis))
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_devis_ne_s_envoie_plus_une_fois_le_regime_du_magasin_change`

- **Ligne** : 230
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : DataProvider ; fabriques : `Client` ; aides : `magasin()`, `produitA12Euros()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `REFUS_REGIME_CHANGE`.
- **Geste** : `app(CreerDevisAction::class)` ; `->handle(self::auteur(), Client::factory()->create(), [['produit_id' => $this->produitA12Euros()->id, 'quantite' => 3]])` ; `$this->reglerLaSociete($magasin, ['regime_tva' => $regimeALEnvoi])` ; `app(EmettreDevisAction::class)` ; `->handle(self::auteur(), $devis)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->fail('L\'envoi aurait dû être refusé.')
2. $this->assertSame(self::REFUS_REGIME_CHANGE, $refus->getMessage())
3. $this->assertSame([StatutDevis::Brouillon, null, null], [$devis->statut, $devis->numero, $devis->date_emission])
4. $this->assertSame($totauxEnregistres, [$devis->total_ht, $devis->total_tva, $devis->total_ttc])
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_devis_au_reel_ne_porte_aucune_mention_de_franchise`

- **Ligne** : 248
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client` ; aides : `magasin()`, `produitA12Euros()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `MENTION`.
- **Geste** : `app(CreerDevisAction::class)` ; `->handle(self::auteur(), Client::factory()->create(), [['produit_id' => $this->produitA12Euros()->id, 'quantite' => 3]])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertSame(['30.00', '6.00', '36.00'], [$devis->total_ht, $devis->total_tva, $devis->total_ttc])
2. $this->assertStringNotContainsString(self::MENTION, $this->pdfDuDevis($devis))
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_facture_tiree_d_un_devis_en_franchise_reprend_la_franchise`

- **Ligne** : 262
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client (professionnel)` ; aides : `magasin()`, `produitA12Euros()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `MENTION`.
- **Geste** : `app(CreerDevisAction::class)` ; `->handle(self::auteur(), Client::factory()->professionnel()->create(), [['produit_id' => $this->produitA12Euros()->id, 'quantite' => 3]])` ; `app(AccepterDevisAction::class)` ; `->handle(self::auteur(), app(EmettreDevisAction::class)->handle(self::auteur(), $devis))` ; `app(EmettreDevisAction::class)` ; `->handle(self::auteur(), $devis)` ; `app(EmettreFactureAction::class)` ; `->handle(self::auteur(), app(CreerFactureDepuisDevisAction::class)->handle(self::auteur(), $devis->fresh()))` ….
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertTrue($facture->franchise_en_base)
2. $this->assertSame(['36.00', '0.00', '36.00'], [$facture->total_ht, $facture->total_tva, $facture->total_ttc])
3. $this->assertStringContainsString(self::MENTION, $this->pdfDeLaFacture($facture))
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_avoir_ne_melange_pas_des_factures_emises_en_franchise_et_d_autres`

- **Ligne** : 275
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client` ; aides : `magasin()`, `produitA12Euros()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->encaisser($produit, 1, $client)` ; `$this->reglerLaSociete($magasin, ['regime_tva' => RegimeTva::FranchiseEnBase])` ; `app(CreerAvoirAction::class)` ; `->handle(self::auteur(), $client, [ ['ligne_facture_id' => $ticketAuReel->lignes->sole()->id, 'quantite' => 1], ['ligne_facture_id' => $ticketEnFranc…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->fail('L\'avoir aurait dû être refusé.')
2. $this->assertSame('Un avoir ne mélange pas des factures émises en franchise de TVA et d\'autres : faites deux avoirs.', $refus->getMessage())
3. $this->assertSame(0, Avoir::query()->count())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
