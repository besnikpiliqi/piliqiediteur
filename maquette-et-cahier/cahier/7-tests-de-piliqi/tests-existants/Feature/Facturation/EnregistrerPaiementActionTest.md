# `tests/Feature/Facturation/EnregistrerPaiementActionTest.php`

- **Sort du fichier** : adapter
- **Module** : 6 (16)
- **Objet** : Ventes, factures, avoirs, paiements, caisse et clôtures.
- **Tests** : 16 ; **assertions** (développées dans les aides) : 72 ; sorts : adapter 16

## `test_un_paiement_integral_passe_la_facture_au_statut_payee`

- **Ligne** : 50
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFactureDe($client, 120)` ; `app(EnregistrerPaiementAction::class)` ; `->handle(self::auteur(), $client, [ 'mode_paiement' => ModePaiement::Virement->value, 'montant' => 120, 'recu_le' => Calendrier::deParis()->aujourdhu…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertSame('120.00', (string) $paiement->montant)
2. $this->assertSame(StatutFacture::Payee, $facture->statut)
3. $this->assertSame(0, $facture->montantRestantEnCentimes())
4. $this->assertSame(12000, $facture->montantPayeEnCentimes())
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_paiement_partiel_passe_la_facture_au_statut_partiellement_payee_puis_payee_au_complement`

- **Ligne** : 71
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFactureDe($client, 120)` ; `app(EnregistrerPaiementAction::class)` ; `->handle(self::auteur(), $client, [ 'mode_paiement' => ModePaiement::Especes->value, 'montant' => 50, 'recu_le' => Calendrier::deParis()->aujourdhui(…` ; `->handle(self::auteur(), $client, [ 'mode_paiement' => ModePaiement::Virement->value, 'montant' => 70, 'recu_le' => Calendrier::deParis()->aujourdhui…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertSame(StatutFacture::PartiellementPayee, $facture->statut)
2. $this->assertSame(7000, $facture->montantRestantEnCentimes())
3. $this->assertSame(StatutFacture::Payee, $facture->statut)
4. $this->assertSame(0, $facture->montantRestantEnCentimes())
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_paiement_peut_regler_plusieurs_factures_du_meme_client_a_la_fois`

- **Ligne** : 101
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFactureDe($client, 100)` ; `$this->emettreFactureDe($client, 20)` ; `app(EnregistrerPaiementAction::class)` ; `->handle(self::auteur(), $client, [ 'mode_paiement' => ModePaiement::Virement->value, 'montant' => 120, 'recu_le' => Calendrier::deParis()->aujourdhu…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertSame(StatutFacture::Payee, $factureA->fresh()->statut)
2. $this->assertSame(StatutFacture::Payee, $factureB->fresh()->statut)
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_montant_recu_superieur_au_total_impute_est_refuse`

- **Ligne** : 124
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFactureDe($client, 120)` ; `app(EnregistrerPaiementAction::class)` ; `->handle(self::auteur(), $client, [ 'mode_paiement' => ModePaiement::Virement->value, 'montant' => '200.00', 'recu_le' => Calendrier::deParis()->aujo…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertThrows(fn () => app(EnregistrerPaiementAction::class)->handle(self::auteur(), $client, ['mode_paiement' => ModePaiement::Virement->value, 'montant' => '200.00', 'recu_le' => Calendrier::deParis()->aujourdhui(),], [['facture_id' => $facture->id, 'montant' => '120.00']]), LogicException::class, 'Le montant reçu (200,00 €) doit être égal au total imputé sur les factures (120,00 €).',)
2. $this->assertSame([0, 0, $registreAvant], [Paiement::query()->count(), PaiementAllocation::query()->count(), EnregistrementFiscal::query()->count()])
3. $this->assertSame([StatutFacture::Emise, 12000], [$facture->fresh()->statut, $facture->fresh()->montantRestantEnCentimes()])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_montant_recu_egal_au_total_impute_sur_deux_factures_les_regle_toutes_les_deux`

- **Ligne** : 144
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFactureDe($client, 120)` ; `$this->emettreFactureDe($client, 50)` ; `app(EnregistrerPaiementAction::class)` ; `->handle(self::auteur(), $client, [ 'mode_paiement' => ModePaiement::Virement->value, 'montant' => '170.00', 'recu_le' => Calendrier::deParis()->aujo…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertSame('170.00', $paiement->montant)
2. $this->assertSame([StatutFacture::Payee, 0], [$premiere->fresh()->statut, $premiere->fresh()->montantRestantEnCentimes()])
3. $this->assertSame([StatutFacture::Payee, 0], [$seconde->fresh()->statut, $seconde->fresh()->montantRestantEnCentimes()])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_paiement_sans_aucune_facture_est_refuse`

- **Ligne** : 164
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(EnregistrerPaiementAction::class)` ; `->handle(self::auteur(), $client, [ 'mode_paiement' => ModePaiement::Especes->value, 'montant' => '50.00', 'recu_le' => Calendrier::deParis()->aujour…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertThrows(fn () => app(EnregistrerPaiementAction::class)->handle(self::auteur(), $client, ['mode_paiement' => ModePaiement::Especes->value, 'montant' => '50.00', 'recu_le' => Calendrier::deParis()->aujourdhui(),], []), LogicException::class, 'Un paiement règle au moins une facture.',)
2. $this->assertSame(0, Paiement::query()->count())
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_montant_recu_negatif_est_refuse`

- **Ligne** : 181
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFactureDe($client, 120)` ; `app(EnregistrerPaiementAction::class)` ; `->handle(self::auteur(), $client, [ 'mode_paiement' => ModePaiement::Especes->value, 'montant' => '-20.00', 'recu_le' => Calendrier::deParis()->aujou…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertThrows(fn () => app(EnregistrerPaiementAction::class)->handle(self::auteur(), $client, ['mode_paiement' => ModePaiement::Especes->value, 'montant' => '-20.00', 'recu_le' => Calendrier::deParis()->aujourdhui(),], [['facture_id' => $facture->id, 'montant' => '20.00']]), LogicException::class, 'Le montant reçu doit être strictement positif.',)
2. $this->assertSame([0, StatutFacture::Emise], [Paiement::query()->count(), $facture->fresh()->statut])
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_facture_imputee_deux_fois_dans_le_meme_paiement_est_refusee`

- **Ligne** : 199
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFactureDe($client, 120)` ; `app(EnregistrerPaiementAction::class)` ; `->handle(self::auteur(), $client, [ 'mode_paiement' => ModePaiement::Especes->value, 'montant' => '100.00', 'recu_le' => Calendrier::deParis()->aujou…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertThrows(fn () => app(EnregistrerPaiementAction::class)->handle(self::auteur(), $client, ['mode_paiement' => ModePaiement::Especes->value, 'montant' => '100.00', 'recu_le' => Calendrier::deParis()->aujourdhui(),], [['facture_id' => $facture->id, 'montant' => '60.00'], ['facture_id' => $facture->id, 'montant' => '40.00']]), LogicException::class, 'Une facture ne s\'impute qu\'une fois par paiement.',)
2. $this->assertSame([0, StatutFacture::Emise], [Paiement::query()->count(), $facture->fresh()->statut])
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_paiement_d_un_ticket_du_client_comptoir_n_impute_aucun_credit`

- **Ligne** : 222
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin` ; aides : `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFactureDe($comptoir, 120)` ; `app(EnregistrerPaiementAction::class)` ; `->handle(self::auteur(), $comptoir, ['mode_paiement' => ModePaiement::Especes->value, 'montant' => '120.00', 'recu_le' => Calendrier::deParis()->aujo…` ; `app(EnregistrerAvoirAction::class)` ; `->handle(self::auteur(), $comptoir, [['ligne_facture_id' => $ticketRetourne->lignes()->sole()->id, 'quantite' => 1]])` ; `->handle(self::auteur(), $comptoir, ['mode_paiement' => ModePaiement::Especes->value, 'montant' => '10.00', 'recu_le' => Calendrier::deParis()->aujou…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame(0, $paiement->creditsImputes()->count())
3. $this->assertSame([StatutFacture::PartiellementPayee, 11000], [$ticket->fresh()->statut, $ticket->fresh()->montantRestantEnCentimes()])
4. $this->assertSame(12000, $avoir->fresh()->creditEnCentimes())
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_impossible_dallouer_plus_que_le_solde_restant_dune_facture`

- **Ligne** : 238
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFactureDe($client, 120)` ; `app(EnregistrerPaiementAction::class)` ; `->handle(self::auteur(), $client, [ 'mode_paiement' => ModePaiement::Virement->value, 'montant' => 200, 'recu_le' => Calendrier::deParis()->aujourdhu…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->expectException(LogicException::class)
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_impossible_dallouer_plus_que_le_montant_du_paiement_sur_plusieurs_factures`

- **Ligne** : 254
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFactureDe($client, 120)` ; `app(EnregistrerPaiementAction::class)` ; `->handle(self::auteur(), $client, [ 'mode_paiement' => ModePaiement::Virement->value, 'montant' => 100, 'recu_le' => Calendrier::deParis()->aujourdhu…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->fail('Une LogicException était attendue.')
2. $this->assertSame(0, PaiementAllocation::query()->count())
3. $this->assertSame(StatutFacture::Emise, $factureA->fresh()->statut)
4. $this->assertSame(StatutFacture::Emise, $factureB->fresh()->statut)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_impossible_dallouer_un_paiement_a_la_facture_dun_autre_client`

- **Ligne** : 279
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFactureDe($autreClient, 120)` ; `app(EnregistrerPaiementAction::class)` ; `->handle(self::auteur(), $clientPayeur, [ 'mode_paiement' => ModePaiement::Virement->value, 'montant' => 50, 'recu_le' => Calendrier::deParis()->aujo…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->expectException(LogicException::class)
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_impossible_dencaisser_une_facture_encore_en_brouillon`

- **Ligne** : 296
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerFactureAction::class)` ; `->handle(self::auteur(), $client, [ ['produit_id' => $produit->id, 'quantite' => 1], ])` ; `app(EnregistrerPaiementAction::class)` ; `->handle(self::auteur(), $client, [ 'mode_paiement' => ModePaiement::Virement->value, 'montant' => 50, 'recu_le' => Calendrier::deParis()->aujourdhui…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->expectException(LogicException::class)
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_paiement_recu_a_une_date_future_est_refuse`

- **Ligne** : 320
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client` ; horloge : `$this->travelTo(self::aParis('2026-10-09 23:30:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFactureDe($client, 120)` ; `app(EnregistrerPaiementAction::class)` ; `->handle(self::auteur(), $client, [ 'mode_paiement' => ModePaiement::Virement->value, 'montant' => 120, 'recu_le' => '2026-10-10', ], [['facture_id' …`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->fail('Un paiement reçu à une date future aurait dû être refusé.')
2. $this->assertSame('Un paiement ne peut pas être reçu à une date future.', $exception->getMessage())
3. $this->assertSame(0, Paiement::query()->count())
4. $this->assertSame(StatutFacture::Emise, $facture->fresh()->statut)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_paiement_recu_a_une_date_passee_est_enregistre`

- **Ligne** : 341
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client` ; horloge : `$this->travelTo(self::aParis('2026-10-09 00:30:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFactureDe($client, 120)` ; `app(EnregistrerPaiementAction::class)` ; `->handle(self::auteur(), $client, [ 'mode_paiement' => ModePaiement::Virement->value, 'montant' => 120, 'recu_le' => '2026-10-08', ], [['facture_id' …`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertSame('2026-10-08', $paiement->fresh()->recu_le)
2. $this->assertSame(StatutFacture::Payee, $facture->fresh()->statut)
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_solde_d_une_facture_en_retard_la_passe_payee`

- **Ligne** : 362
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFactureDe($client, 120)` ; `app(EnregistrerPaiementAction::class)` ; `->handle(self::auteur(), $client, [ 'mode_paiement' => ModePaiement::Virement->value, 'montant' => 120, 'recu_le' => Calendrier::deParis()->aujourdhu…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->assertSame(StatutFacture::Payee, $facture->fresh()->statut)
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
