# `tests/Feature/Facturation/ImputerAvoirSurSesFacturesActionTest.php`

- **Sort du fichier** : adapter
- **Module** : 6 (11)
- **Objet** : Ventes, factures, avoirs, paiements, caisse et clôtures.
- **Tests** : 11 ; **assertions** (développées dans les aides) : 74 ; sorts : adapter 11

## `test_un_avoir_reduit_le_reste_a_payer_de_sa_facture_impayee`

- **Ligne** : 121
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client (professionnel)`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFacture($client, $produit, 3)` ; `$this->emettreAvoir($client, [[$facture, 1]])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertSame(StatutFacture::PartiellementPayee, $facture->statut)
2. $this->assertSame(6000, $facture->montantCrediteParAvoirEnCentimes())
3. $this->assertSame(12000, $facture->montantRestantEnCentimes())
4. $this->assertSame(0, $avoir->fresh()->creditEnCentimes())
5. $this->assertSame(0, $client->soldeCrediteurEnCentimes())
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_avoir_partiel_laisse_en_retard_sa_facture_echue`

- **Ligne** : 141
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client (professionnel)`, `Produit` ; horloge : `$this->travelTo(self::aParis('2026-09-01 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-15 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFacture($client, $produit, 3)` ; `$this->emettreAvoir($client, [[$facture, 1]])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertSame(StatutFacture::EnRetard, $facture->statut)
2. $this->assertSame(12000, $facture->montantRestantEnCentimes())
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_seul_l_excedent_sur_le_reste_a_payer_devient_un_credit_pour_le_client`

- **Ligne** : 157
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client (professionnel)`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFacture($client, $produit, 3)` ; `$this->encaisser($facture, 150)` ; `$this->emettreAvoir($client, [[$facture, 1]])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertSame(StatutFacture::Payee, $facture->statut)
2. $this->assertSame(3000, $facture->montantCrediteParAvoirEnCentimes())
3. $this->assertSame(0, $facture->montantRestantEnCentimes())
4. $this->assertSame(3000, $avoir->fresh()->creditEnCentimes())
5. $this->assertSame(3000, $client->soldeCrediteurEnCentimes())
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_part_d_une_facture_deja_reglee_regle_ensuite_les_factures_impayees_du_client`

- **Ligne** : 180
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client (professionnel)`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFacture($client, $ecran, 2)` ; `$this->emettreFacture($client, $coque, 1)` ; `$this->encaisser($factureReglee, 30)` ; `$this->emettreAvoir($client, [[$factureImpayee, 1], [$factureReglee, 1]])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertSame(['90.00'], AvoirAllocation::query()->where('facture_id', $factureImpayee->id)->pluck('montant_alloue')->all())
2. $this->assertSame([9000, 3000, StatutFacture::PartiellementPayee], $this->reglementDe($factureImpayee))
3. $this->assertSame([0, 0, StatutFacture::Payee], $this->reglementDe($factureReglee))
4. $this->assertSame(0, $avoir->fresh()->creditEnCentimes())
5. $this->assertSame(0, $client->soldeCrediteurEnCentimes())
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_avoir_d_une_facture_payee_regle_la_plus_ancienne_facture_impayee_du_client`

- **Ligne** : 202
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client (professionnel)` ; aides : `factureDu()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->encaisser($f0, 100)` ; `app(VerificateurIntegrite::class)` ; `app(TenantContext::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertSame(['83.33', '16.67', '100.00'], [$avoir->total_ht, $avoir->total_tva, $avoir->total_ttc])
2. $this->assertSame([10000, 2000, StatutFacture::PartiellementPayee], $this->reglementDe($f1))
3. $this->assertSame([0, 5000, StatutFacture::Emise], $this->reglementDe($f2))
4. $this->assertSame(0, $dupont->soldeCrediteurEnCentimes())
5. $this->assertSame([['facture_id' => $f1->id, 'numero' => 'FAC-LYON1-2026-000002', 'montant' => 10000]], $this->imputationsSignees($avoir))
6. $this->assertSame([], app(VerificateurIntegrite::class)->verifier(app(TenantContext::class)->magasin())->anomalies())
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_credit_plus_grand_solde_la_plus_ancienne_facture_avant_de_regler_la_suivante`

- **Ligne** : 220
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client (professionnel)` ; aides : `factureDu()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->encaisser($f0, 150)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertSame([12000, 0, StatutFacture::Payee], $this->reglementDe($f1))
2. $this->assertSame([3000, 2000, StatutFacture::PartiellementPayee], $this->reglementDe($f2))
3. $this->assertSame(0, $dupont->soldeCrediteurEnCentimes())
4. $this->assertSame([['facture_id' => $f1->id, 'numero' => 'FAC-LYON1-2026-000002', 'montant' => 12000], ['facture_id' => $f2->id, 'numero' => 'FAC-LYON1-2026-000003', 'montant' => 3000],], $this->imputationsSignees($avoir))
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_avoir_solde_sa_facture_puis_les_suivantes_et_garde_le_reste_en_credit`

- **Ligne** : 239
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client (professionnel)` ; aides : `factureDu()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->encaisser($f1, 100)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertSame([2000, 0, StatutFacture::Payee], $this->reglementDe($f1))
2. $this->assertSame([5000, 0, StatutFacture::Payee], $this->reglementDe($f2))
3. $this->assertSame(5000, $avoir->fresh()->creditEnCentimes())
4. $this->assertSame(5000, $dupont->soldeCrediteurEnCentimes())
5. $this->assertSame([['facture_id' => $f1->id, 'numero' => 'FAC-LYON1-2026-000001', 'montant' => 2000], ['facture_id' => $f2->id, 'numero' => 'FAC-LYON1-2026-000002', 'montant' => 5000],], $this->imputationsSignees($avoir))
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_facture_en_retard_encore_due_apres_l_imputation_reste_en_retard`

- **Ligne** : 262
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client (professionnel)` ; aides : `factureDu()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 09:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->encaisser($f0, 100)` ; `$this->artisan('app:marquer-factures-en-retard')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. ->assertSuccessful()
2. $this->assertSame(StatutFacture::EnRetard, $f1->fresh()->statut)
3. $this->assertSame([10000, 2000, StatutFacture::EnRetard], $this->reglementDe($f1))
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_avoir_d_un_ticket_du_client_comptoir_ne_regle_aucun_autre_ticket_comptoir`

- **Ligne** : 282
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Produit` ; aides : `ouvrirUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `->set($magasin)` ; `$this->emettreFacture($comptoir, Produit::factory()->create(['prix_vente_ttc' => 20, 'taux_tva' => 20, 'suivi_stock' => false]), 1)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame([0, 2000, StatutFacture::Emise], $this->reglementDe($ticketImpaye))
3. $this->assertSame(1200, $avoir->fresh()->creditEnCentimes())
4. $this->assertSame([], $this->imputationsSignees($avoir))
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_credit_ne_regle_jamais_un_brouillon_ni_la_facture_d_un_autre_client`

- **Ligne** : 298
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client (professionnel)`, `Produit` ; aides : `factureDu()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->encaisser($f0, 100)` ; `app(CreerFactureAction::class)` ; `->handle(self::auteur(), $dupont, [['produit_id' => Produit::factory()->create(['prix_vente_ttc' => 120, 'taux_tva' => 20, 'suivi_stock' => false])->…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertSame(StatutFacture::Brouillon, $brouillon->fresh()->statut)
2. $this->assertSame([0, 5000, StatutFacture::Emise], $this->reglementDe($factureDeMartin))
3. $this->assertSame(0, AvoirAllocation::query()->count())
4. $this->assertSame(10000, $avoir->fresh()->creditEnCentimes())
5. $this->assertSame(10000, $dupont->soldeCrediteurEnCentimes())
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_credit_ne_regle_jamais_une_facture_d_un_autre_magasin_meme_avec_un_client_id_force`

- **Ligne** : 324
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client (professionnel)` ; aides : `factureDu()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `$this->encaisser($f0, 100)` ; `->set($magasinB)` ; `DB::table('factures')` ; `$this->retirerLeDeclencheur('factures', GardesDesDocumentsEmis::nom('factures'))` ; `->set($magasinA)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (10) :

~~~~~
1. $this->assertThrows($this->dansUnPointDeSauvegarde($forcerLeClient), QueryException::class, GardesDesDocumentsEmis::refusDeModification('factures'))
2. $this->assertSame('23503', $refus->errorInfo[0] ?? null, $refus->getMessage()) ⟵ TestCase::assertRefuseeParLaCleDuMagasin()
3. $this->assertStringContainsString("\"{$table}_magasin_id_{$colonne}_foreign\"", (string) ($refus->errorInfo[2] ?? '')) ⟵ TestCase::assertRefuseeParLaCleDuMagasin()
4. $this->fail("La clé de {$table}.{$colonne} accepte une ligne d'un autre magasin.") ⟵ TestCase::assertRefuseeParLaCleDuMagasin()
5. $this->assertRefuseeParLaCleDuMagasin($forcerLeClient, 'factures', 'client_id')
6. $this->assertFalse(DB::table('avoir_allocations')->where('facture_id', $factureDeB->id)->exists())
7. $this->assertSame(10000, $avoir->fresh()->creditEnCentimes())
8. $this->assertSame(10000, $dupont->soldeCrediteurEnCentimes())
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
