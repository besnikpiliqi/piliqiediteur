# `tests/Feature/Facturation/EmettreFactureActionTest.php`

- **Sort du fichier** : adapter
- **Module** : 6 (24)
- **Objet** : Ventes, factures, avoirs, paiements, caisse et clôtures.
- **Tests** : 24 ; **assertions** (développées dans les aides) : 102 ; sorts : adapter 24

## `test_emettre_une_facture_lui_attribue_un_numero_et_change_son_statut`

- **Ligne** : 49
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerFactureAction::class)` ; `->handle(self::auteur(), $client, [ ['produit_id' => $produit->id, 'quantite' => 1], ])` ; `app(EmettreFactureAction::class)` ; `->handle(self::auteur(), $facture)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertSame(StatutFacture::Emise, $facture->statut)
2. $this->assertNotNull($facture->numero)
3. $this->assertNotNull($facture->date_emission)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_emettre_decremente_le_stock_des_produits_suivis`

- **Ligne** : 64
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerFactureAction::class)` ; `->handle(self::auteur(), $client, [ ['produit_id' => $produit->id, 'quantite' => 3], ])` ; `app(EmettreFactureAction::class)` ; `->handle(self::auteur(), $facture)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->assertSame(7, $produit->fresh()->stock_quantite)
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_produit_archive_depuis_le_brouillon_sort_du_stock_a_l_emission_et_y_revient_par_l_avoir`

- **Ligne** : 83
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerFactureAction::class)` ; `->handle(self::auteur(), $client, [ ['produit_id' => $produit->id, 'quantite' => 2], ])` ; `app(EmettreFactureAction::class)` ; `->handle(self::auteur(), $facture)` ; `app(EmettreAvoirAction::class)` ; `->handle(self::auteur(), app(CreerAvoirAction::class)->handle(self::auteur(), $client, [ ['ligne_facture_id' => $facture->lignes->firstOrFail()->id, …` ; `app(CreerAvoirAction::class)` ; `->handle(self::auteur(), $client, [ ['ligne_facture_id' => $facture->lignes->firstOrFail()->id, 'quantite' => 1], ])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertSame(3, $produit->fresh()->stock_quantite)
2. $this->assertDatabaseHas('mouvements_stock', ['produit_id' => $produit->id, 'type' => 'vente', 'quantite' => 2])
3. $this->assertSame(4, $produit->fresh()->stock_quantite)
4. $this->assertDatabaseHas('mouvements_stock', ['produit_id' => $produit->id, 'type' => 'retour_client', 'quantite' => 1])
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_emettre_ne_touche_pas_au_stock_dun_produit_sans_suivi`

- **Ligne** : 105
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerFactureAction::class)` ; `->handle(self::auteur(), $client, [ ['produit_id' => $produit->id, 'quantite' => 3], ])` ; `app(EmettreFactureAction::class)` ; `->handle(self::auteur(), $facture)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->assertSame(10, $produit->fresh()->stock_quantite)
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_vente_a_un_particulier_recoit_un_numero_de_ticket_de_caisse`

- **Ligne** : 124
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerFactureAction::class)` ; `->handle(self::auteur(), $client, [ ['produit_id' => $produit->id, 'quantite' => 1], ])` ; `app(EmettreFactureAction::class)` ; `->handle(self::auteur(), $facture)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->assertStringStartsWith('TK-', $facture->numero)
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_vente_a_un_professionnel_recoit_un_numero_de_facture`

- **Ligne** : 137
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client (professionnel)`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerFactureAction::class)` ; `->handle(self::auteur(), $client, [ ['produit_id' => $produit->id, 'quantite' => 1], ])` ; `app(EmettreFactureAction::class)` ; `->handle(self::auteur(), $facture)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->assertStringStartsWith('FAC-', $facture->numero)
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_serie_se_lit_dans_le_premier_segment_du_numero`

- **Ligne** : 154
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Produit`, `Client`, `Client (professionnel)` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(EmettreFactureAction::class)` ; `->handle(self::auteur(), app(CreerFactureAction::class)->handle(self::auteur(), $client, [['produit_id' => $produit->id, 'quantite' => 1]]) )` ; `app(CreerFactureAction::class)` ; `->handle(self::auteur(), $client, [['produit_id' => $produit->id, 'quantite' => 1]])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertSame(['TK-LYON1-2026-000001', TypeDocument::TicketCaisse], [$ticket->numero, $ticket->serie()])
2. $this->assertSame(['FAC-LYON1-2026-000001', TypeDocument::Facture], [$facture->numero, $facture->serie()])
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_tickets_et_les_factures_ont_des_numerotations_independantes`

- **Ligne** : 169
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client`, `Client (professionnel)`, `Produit` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(EmettreFactureAction::class)` ; `->handle(self::auteur(), app(CreerFactureAction::class)->handle(self::auteur(), $client, [['produit_id' => $produit->id, 'quantite' => 1]]) )` ; `app(CreerFactureAction::class)` ; `->handle(self::auteur(), $client, [['produit_id' => $produit->id, 'quantite' => 1]])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertSame('TK-LYON1-2026-000001', $ticket1->numero)
2. $this->assertSame('FAC-LYON1-2026-000001', $facture1->numero)
3. $this->assertSame('TK-LYON1-2026-000002', $ticket2->numero)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_vente_a_0_h_30_le_1er_janvier_a_paris_est_datee_et_numerotee_sur_la_nouvelle_annee`

- **Ligne** : 193
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client`, `Produit` ; horloge : `$this->travelTo(self::enUtc('2026-12-31 23:30:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerFactureAction::class)` ; `->handle(self::auteur(), $client, [ ['produit_id' => $produit->id, 'quantite' => 1], ])` ; `app(EmettreFactureAction::class)` ; `->handle(self::auteur(), $facture)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertSame('TK-LYON1-2027-000001', $facture->numero)
2. $this->assertSame($enUtc($attendu), $obtenu === null ? null : $enUtc($obtenu), $message) ⟵ TestCase::assertMemeInstant()
3. $this->assertMemeInstant(self::aParis('2027-01-01 00:30'), $facture->fresh()->date_emission)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_facture_qui_ne_coute_rien_est_payee_des_son_emission`

- **Ligne** : 213
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client (professionnel)`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `app(CreerFactureAction::class)` ; `->handle(self::auteur(), $client, [ ['produit_id' => $produit->id, 'quantite' => 1, 'remise_pourcentage' => 100], ])` ; `app(EmettreFactureAction::class)` ; `->handle(self::auteur(), $brouillon)` ; `app(VerificateurIntegrite::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertSame([StatutFacture::Payee, '0.00', 0, 0], [$facture->statut, $facture->total_ttc, $facture->montantPayeEnCentimes(), $facture->montantRestantEnCentimes()])
2. $this->assertSame(0, Paiement::query()->count())
3. $this->assertSame([], app(VerificateurIntegrite::class)->verifier(app(TenantContext::class)->magasin())->anomalies())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_avoir_d_un_client_nomme_ne_regle_jamais_une_vente_comme_bon_d_avoir`

- **Ligne** : 235
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(EnregistrerAvoirAction::class)` ; `->handle(self::auteur(), $martin, [['ligne_facture_id' => $achatRendu->lignes->sole()->id, 'quantite' => 1]], 'Retour')` ; `app(CreerFactureAction::class)` ; `->handle(self::auteur(), Client::factory()->create(), [['produit_id' => Produit::factory()->create(['prix_vente_ttc' => 20, 'taux_tva' => 20, 'suivi_…` ; `app(EmettreFactureAction::class)` ; `->handle(self::auteur(), $brouillon, new ReglementComptant([new PartDeReglement(ModePaiement::Especes, 2000)], [$avoirDeMartin->numero]))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->fail('L\'avoir d\'un client nommé aurait dû être refusé comme bon d\'avoir.')
2. $this->assertSame('Ce bon d\'avoir est introuvable ou déjà utilisé.', $refus->getMessage())
3. $this->assertSame([StatutFacture::Brouillon, null], [$brouillon->fresh()->statut, $brouillon->fresh()->numero])
4. $this->assertSame([1200, 1200], [$avoirDeMartin->fresh()->creditEnCentimes(), $martin->soldeCrediteurEnCentimes()])
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_bon_d_avoir_d_un_autre_magasin_ne_regle_jamais_une_vente`

- **Ligne** : 258
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Produit`, `Client` ; aides : `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `app(EnregistrerAvoirAction::class)` ; `->handle(self::auteur(), $comptoir, [['ligne_facture_id' => $ticket->lignes->sole()->id, 'quantite' => 1]], 'Retour')` ; `->set($magasin)` ; `app(CreerFactureAction::class)` ; `->handle(self::auteur(), Client::factory()->create(), [['produit_id' => Produit::factory()->create(['prix_vente_ttc' => 20, 'taux_tva' => 20, 'suivi_…` ; `app(EmettreFactureAction::class)` ; `->handle(self::auteur(), $brouillon, new ReglementComptant([new PartDeReglement(ModePaiement::Especes, 2000)], [$bonDeLAutreMagasin->numero]))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->fail('Le bon d\'avoir d\'un autre magasin aurait dû être refusé.')
3. $this->assertSame('Ce bon d\'avoir est introuvable ou déjà utilisé.', $refus->getMessage())
4. $this->assertSame([StatutFacture::Brouillon, null], [$brouillon->fresh()->statut, $brouillon->fresh()->numero])
5. $this->assertSame(1200, app(TenantContext::class)->runAs($autreMagasin, fn (): int => $bonDeLAutreMagasin->fresh()->creditEnCentimes()))
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_impossible_demettre_une_facture_sans_lignes`

- **Ligne** : 283
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Facture (for)`, `Client` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(EmettreFactureAction::class)` ; `->handle(self::auteur(), $facture)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->expectException(LogicException::class)
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_impossible_demettre_deux_fois_la_meme_facture`

- **Ligne** : 291
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerFactureAction::class)` ; `->handle(self::auteur(), $client, [ ['produit_id' => $produit->id, 'quantite' => 1], ])` ; `app(EmettreFactureAction::class)` ; `->handle(self::auteur(), $facture)` ; `->handle(self::auteur(), $facture->fresh())`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->expectException(LogicException::class)
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_ticket_est_refuse_apres_la_cloture_de_sa_journee_puis_emis_le_lendemain`

- **Ligne** : 310
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Produit`, `Client` ; horloge : `$this->travelTo(self::aParis('2026-10-09 19:00:00'))` ; `$this->travelTo(self::aParis('2026-10-09 19:30:00'))` ; `$this->travelTo(self::aParis('2026-10-10 00:01:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `app(CloturerCaisseAction::class)` ; `->handle(self::auteur(), $magasin, Calendrier::deParis()->aujourdhui())` ; `app(CreerFactureAction::class)` ; `->handle(self::auteur(), Client::factory()->create(), [ ['produit_id' => $produit->id, 'quantite' => 1], ])` ; `app(EmettreFactureAction::class)` ; `->handle(self::auteur(), $brouillon)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertThrows(fn () => app(EmettreFactureAction::class)->handle(self::auteur(), $brouillon), LogicException::class, 'La journée du 09/10/2026 est clôturée : les ventes reprennent demain.')
2. $this->assertSame([StatutFacture::Brouillon, null], [$brouillon->fresh()->statut, $brouillon->fresh()->numero])
3. $this->assertFalse(SequenceDocument::query()->where('magasin_id', $magasin->id)->where('type_document', TypeDocument::TicketCaisse->value)->exists())
4. $this->assertSame('TK-LYON1-2026-000001', $ticket->numero)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_facture_a_un_professionnel_s_emet_encore_apres_la_cloture_de_la_journee`

- **Ligne** : 336
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Produit`, `Client (professionnel)` ; horloge : `$this->travelTo(self::aParis('2026-10-09 19:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CloturerCaisseAction::class)` ; `->handle(self::auteur(), app(TenantContext::class)->magasin(), Calendrier::deParis()->aujourdhui())` ; `app(TenantContext::class)` ; `app(CreerFactureAction::class)` ; `->handle(self::auteur(), Client::factory()->professionnel()->create(), [ ['produit_id' => $produit->id, 'quantite' => 1], ])` ; `app(EmettreFactureAction::class)` ; `->handle(self::auteur(), $facture)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->assertSame('FAC-LYON1-2026-000001', $facture->numero)
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_refus_apres_la_cloture_se_fonde_sur_la_journee_notee_sous_le_verrou_du_registre`

- **Ligne** : 359
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Produit`, `Client` ; horloge : `$this->travelTo(self::aParis('2026-10-09 19:30:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `(new TeteRegistreFiscal)` ; `app(CreerFactureAction::class)` ; `->handle(self::auteur(), Client::factory()->create(), [ ['produit_id' => $produit->id, 'quantite' => 1], ])` ; `app(EmettreFactureAction::class)` ; `->handle(self::auteur(), $brouillon)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertThrows(fn () => app(EmettreFactureAction::class)->handle(self::auteur(), $brouillon), LogicException::class, 'La journée du 09/10/2026 est clôturée : les ventes reprennent demain.')
2. $this->assertSame([StatutFacture::Brouillon, 0], [$brouillon->fresh()->statut, ClotureCaisse::query()->count()])
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_echeance_est_la_date_d_emission_plus_le_delai_du_client_sinon_celui_du_magasin`

- **Ligne** : 391
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp, DataProvider ; fabriques : `Magasin`, `Client (professionnel)` ; aides : `uneLigne()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `app(EmettreFactureAction::class)` ; `->handle(self::auteur(), app(CreerFactureAction::class)->handle(self::auteur(), $client, $this->uneLigne()))` ; `app(CreerFactureAction::class)` ; `->handle(self::auteur(), $client, $this->uneLigne())`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->assertSame($echeance, $facture->date_echeance)
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_echeance_d_un_brouillon_se_calcule_le_jour_de_son_emission`

- **Ligne** : 407
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client` ; aides : `uneLigne()` ; horloge : `$this->travelTo(self::aParis('2026-10-01 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerFactureAction::class)` ; `->handle(self::auteur(), Client::factory()->create(), $this->uneLigne())` ; `app(EmettreFactureAction::class)` ; `->handle(self::auteur(), $brouillon)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertNull($brouillon->date_echeance)
2. $this->assertSame('2026-11-08', $ticket->date_echeance)
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_facture_a_un_professionnel_attend_l_identite_complete_du_magasin`

- **Ligne** : 425
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client (professionnel)` ; aides : `magasinSansIdentiteLegale()`, `uneLigne()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerFactureAction::class)` ; `->handle(self::auteur(), Client::factory()->professionnel()->create(), $this->uneLigne())` ; `app(EmettreFactureAction::class)` ; `->handle(self::auteur(), $brouillon)` ; `$this->reglerLaSociete($magasin, ['numero_tva' => 'FR88100000009'])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertThrows(fn () => app(EmettreFactureAction::class)->handle(self::auteur(), $brouillon), IdentiteDeLaSocieteIncompleteException::class, 'Pour émettre une facture à un professionnel, complétez d\'abord l\'identité de la société (Administration de la société > Identité) : raison sociale, forme juridique, immatriculation, adresse du siège, n° de TVA intracommunautaire, adresse du magasin, code postal du magasin, ville du magasin.',)
2. $this->assertSame([StatutFacture::Brouillon, null, null], [$brouillon->fresh()->statut, $brouillon->fresh()->numero, $brouillon->fresh()->date_echeance])
3. $this->assertFalse(SequenceDocument::query()->where('magasin_id', $magasin->id)->where('type_document', TypeDocument::Facture->value)->exists())
4. $this->assertSame(0, EnregistrementFiscal::query()->where('chaine', ChaineFiscale::Vente->value)->count())
5. $this->assertSame('FAC-MABOUT-2026-000001', $facture->numero)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_ticket_s_emet_sans_identite_legale_du_magasin`

- **Ligne** : 452
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client` ; aides : `magasinSansIdentiteLegale()`, `uneLigne()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(EmettreFactureAction::class)` ; `->handle(self::auteur(), app(CreerFactureAction::class)->handle(self::auteur(), Client::factory()->create(), $this->uneLigne()))` ; `app(CreerFactureAction::class)` ; `->handle(self::auteur(), Client::factory()->create(), $this->uneLigne())`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->assertSame('TK-MABOUT-2026-000001', $ticket->numero)
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_magasin_en_franchise_sans_numero_de_tva_facture_un_professionnel`

- **Ligne** : 466
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client (professionnel)` ; aides : `uneLigne()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->reglerLaSociete(app(TenantContext::class)->magasin(), ['regime_tva' => RegimeTva::FranchiseEnBase, 'numero_tva' => null])` ; `app(TenantContext::class)` ; `app(EmettreFactureAction::class)` ; `->handle(self::auteur(), app(CreerFactureAction::class)->handle(self::auteur(), Client::factory()->professionnel()->create(), $this->uneLigne()))` ; `app(CreerFactureAction::class)` ; `->handle(self::auteur(), Client::factory()->professionnel()->create(), $this->uneLigne())`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->assertSame('FAC-LYON1-2026-000001', $facture->numero)
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_magasin_redevable_de_la_tva_sans_numero_de_tva_ne_facture_pas_un_professionnel`

- **Ligne** : 476
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client (professionnel)` ; aides : `uneLigne()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->reglerLaSociete(app(TenantContext::class)->magasin(), ['regime_tva' => RegimeTva::ReelNormalMensuel, 'numero_tva' => null])` ; `app(TenantContext::class)` ; `app(CreerFactureAction::class)` ; `->handle(self::auteur(), Client::factory()->professionnel()->create(), $this->uneLigne())` ; `app(EmettreFactureAction::class)` ; `->handle(self::auteur(), $brouillon)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertThrows(fn () => app(EmettreFactureAction::class)->handle(self::auteur(), $brouillon), IdentiteDeLaSocieteIncompleteException::class, 'Pour émettre une facture à un professionnel, complétez d\'abord l\'identité de la société (Administration de la société > Identité) : n° de TVA intracommunautaire.',)
2. $this->assertSame(StatutFacture::Brouillon, $brouillon->fresh()->statut)
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_facture_d_un_professionnel_etabli_en_france_attend_son_siren`

- **Ligne** : 495
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client` ; aides : `uneLigne()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerFactureAction::class)` ; `->handle(self::auteur(), $client, $this->uneLigne())` ; `app(EmettreFactureAction::class)` ; `->handle(self::auteur(), $brouillon)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertThrows(fn () => app(EmettreFactureAction::class)->handle(self::auteur(), $brouillon), LogicException::class, 'Renseignez le SIREN de ce client avant d\'émettre sa facture.',)
2. $this->assertSame([StatutFacture::Brouillon, null], [$brouillon->fresh()->statut, $brouillon->fresh()->numero])
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
