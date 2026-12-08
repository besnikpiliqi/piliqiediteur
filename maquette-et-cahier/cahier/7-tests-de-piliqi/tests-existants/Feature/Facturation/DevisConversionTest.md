# `tests/Feature/Facturation/DevisConversionTest.php`

- **Sort du fichier** : adapter
- **Module** : 7 (14)
- **Objet** : Devis, envois, relances, preuves d'opération et ventes hors de France.
- **Tests** : 14 ; **assertions** (développées dans les aides) : 68 ; sorts : adapter 14

## `test_accepter_un_devis_envoye_change_son_statut`

- **Ligne** : 46
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->envoyerDevis($client, $produit)` ; `app(AccepterDevisAction::class)` ; `->handle(self::auteur(), $devis)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->assertSame(StatutDevis::Accepte, $devis->statut)
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_refuser_un_devis_envoye_change_son_statut`

- **Ligne** : 57
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->envoyerDevis($client, $produit)` ; `app(RefuserDevisAction::class)` ; `->handle(self::auteur(), $devis)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->assertSame(StatutDevis::Refuse, $devis->statut)
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_devis_dont_la_validite_est_depassee_ne_s_accepte_plus`

- **Ligne** : 73
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Produit`, `Client` ; horloge : `$this->travelTo(self::aParis('2026-10-05 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(EmettreDevisAction::class)` ; `->handle(self::auteur(), app(CreerDevisAction::class)->handle(self::auteur(), Client::factory()->create(), [ ['produit_id' => $produit->id, 'quantite…` ; `app(CreerDevisAction::class)` ; `->handle(self::auteur(), Client::factory()->create(), [ ['produit_id' => $produit->id, 'quantite' => 1], ], ['date_validite' => '2026-10-08'])` ; `app(AccepterDevisAction::class)` ; `->handle(self::auteur(), $devis)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertThrows(fn () => app(AccepterDevisAction::class)->handle(self::auteur(), $devis), LogicException::class, 'La date de validité de ce devis est dépassée (08/10/2026) : il ne peut plus être accepté.',)
2. $this->assertSame(StatutDevis::Envoye, $devis->fresh()->statut)
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_devis_s_accepte_encore_le_dernier_jour_de_sa_validite`

- **Ligne** : 91
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Produit`, `Client` ; horloge : `$this->travelTo(self::aParis('2026-10-05 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-08 23:59:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(EmettreDevisAction::class)` ; `->handle(self::auteur(), app(CreerDevisAction::class)->handle(self::auteur(), Client::factory()->create(), [ ['produit_id' => $produit->id, 'quantite…` ; `app(CreerDevisAction::class)` ; `->handle(self::auteur(), Client::factory()->create(), [ ['produit_id' => $produit->id, 'quantite' => 1], ], ['date_validite' => '2026-10-08'])` ; `app(AccepterDevisAction::class)` ; `->handle(self::auteur(), $devis)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->assertSame(StatutDevis::Accepte, $devis->statut)
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_devis_dont_la_validite_est_depassee_ne_part_pas`

- **Ligne** : 110
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Produit`, `Client` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerDevisAction::class)` ; `->handle(self::auteur(), Client::factory()->create(), [ ['produit_id' => $produit->id, 'quantite' => 1], ], ['date_validite' => '2026-10-08'])` ; `app(EmettreDevisAction::class)` ; `->handle(self::auteur(), $devis)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertThrows(fn () => app(EmettreDevisAction::class)->handle(self::auteur(), $devis), LogicException::class, 'La date de validité de ce devis est dépassée (08/10/2026) : changez-la avant de l\'envoyer.',)
2. $this->assertSame([StatutDevis::Brouillon, null, null], [$devis->statut, $devis->numero, $devis->date_emission])
3. $this->assertDatabaseCount('sequences_documents', 0)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_impossible_daccepter_un_devis_encore_en_brouillon`

- **Ligne** : 129
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerDevisAction::class)` ; `->handle(self::auteur(), $client, [ ['produit_id' => $produit->id, 'quantite' => 1], ])` ; `app(AccepterDevisAction::class)` ; `->handle(self::auteur(), $devis)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->expectException(LogicException::class)
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_devis_dont_le_client_a_change_de_type_ne_part_qu_une_fois_reenregistre`

- **Ligne** : 150
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerDevisAction::class)` ; `->handle(self::auteur(), $client, $lignes)` ; `app(EmettreDevisAction::class)` ; `->handle(self::auteur(), $devis)` ; `->handle(self::auteur(), app(ModifierDevisAction::class)->handle(self::auteur(), $devis, $client->fresh(), $lignes))` ; `app(ModifierDevisAction::class)` ; `->handle(self::auteur(), $devis, $client->fresh(), $lignes)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (9) :

~~~~~
1. $this->assertThrows(fn () => app(EmettreDevisAction::class)->handle(self::auteur(), $devis), LogicException::class, "Ce client est devenu professionnel depuis l'enregistrement du brouillon : ouvrez-le et enregistrez-le de nouveau.",)
2. $this->assertSame([StatutDevis::Brouillon, null, null, TypeClient::Particulier], [$devis->statut, $devis->numero, $devis->date_emission, $devis->type_client])
3. $this->assertSame(['833.33', '166.67', '1000.00'], [$devis->total_ht, $devis->total_tva, $devis->total_ttc])
4. $this->assertDatabaseCount('sequences_documents', 0)
5. $this->assertSame([StatutDevis::Envoye, TypeClient::Professionnel], [$envoye->statut, $envoye->type_client])
6. $this->assertStringEndsWith('-000001', $envoye->numero)
7. $this->assertSame(['833.33', '166.67', '1000.00'], [$envoye->total_ht, $envoye->total_tva, $envoye->total_ttc])
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_facture_tiree_du_devis_prend_son_type_de_client_et_son_emission_signale_le_changement`

- **Ligne** : 180
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(AccepterDevisAction::class)` ; `->handle(self::auteur(), $this->envoyerDevis($client, Produit::factory()->create(['prix_vente_ttc' => 60, 'taux_tva' => 20])))` ; `$this->envoyerDevis($client, Produit::factory()->create(['prix_vente_ttc' => 60, 'taux_tva' => 20]))` ; `app(CreerFactureDepuisDevisAction::class)` ; `->handle(self::auteur(), $devis)` ; `app(EmettreFactureAction::class)` ; `->handle(self::auteur(), $facture)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertSame([TypeClient::Particulier, TypeClient::Particulier], [$devis->type_client, $facture->type_client])
2. $this->assertThrows(fn () => app(EmettreFactureAction::class)->handle(self::auteur(), $facture), LogicException::class, "Ce client est devenu professionnel depuis l'enregistrement du brouillon : ouvrez-le et enregistrez-le de nouveau.",)
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_convertir_un_devis_accepte_copie_ses_lignes_dans_une_facture_brouillon`

- **Ligne** : 196
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->envoyerDevis($client, $produit)` ; `app(AccepterDevisAction::class)` ; `->handle(self::auteur(), $devis)` ; `app(CreerFactureDepuisDevisAction::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (12) :

~~~~~
1. $this->assertSame(StatutFacture::Brouillon, $facture->statut)
2. $this->assertSame($devis->id, $facture->devis_id)
3. $this->assertSame($devis->total_ht, $facture->total_ht)
4. $this->assertSame($devis->total_tva, $facture->total_tva)
5. $this->assertSame($devis->total_ttc, $facture->total_ttc)
6. $this->assertSame($ligneDevis->produit_id, $ligneFacture->produit_id)
7. $this->assertSame($ligneDevis->quantite, $ligneFacture->quantite)
8. $this->assertSame($ligneDevis->montant_ttc, $ligneFacture->montant_ttc)
9. $this->assertSame($ligneDevis->prix_unitaire_ttc, $ligneFacture->prix_unitaire_ttc)
10. $this->assertSame('60.00', $ligneFacture->prix_unitaire_ttc)
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_devis_professionnel_converti_garde_ses_montants_et_s_emet`

- **Ligne** : 226
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client (professionnel)`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerDevisAction::class)` ; `->handle(self::auteur(), $client, [ ['produit_id' => $sacoche->id, 'quantite' => 2], ['produit_id' => $livre->id, 'quantite' => 3], ])` ; `app(AccepterDevisAction::class)` ; `->handle(self::auteur(), app(EmettreDevisAction::class)->handle(self::auteur(), $devis))` ; `app(EmettreDevisAction::class)` ; `->handle(self::auteur(), $devis)` ; `app(EmettreFactureAction::class)` ; `->handle(self::auteur(), app(CreerFactureDepuisDevisAction::class)->handle(self::auteur(), $devis))` ….
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertSame(['95.11', '17.29', '112.40'], [$devis->total_ht, $devis->total_tva, $devis->total_ttc])
2. $this->assertSame(TypeClient::Professionnel, $facture->type_client)
3. $this->assertStringStartsWith('FAC-', $facture->numero)
4. $this->assertSame([['83.17', '16.63', '99.80'], ['11.94', '0.66', '12.60']], $facture->lignes->map(fn (LigneFacture $ligne): array => [$ligne->montant_ht, $ligne->montant_tva, $ligne->montant_ttc])->all())
5. $this->assertSame(['95.11', '17.29', '112.40'], [$facture->total_ht, $facture->total_tva, $facture->total_ttc])
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_facture_tiree_d_un_devis_prend_son_echeance_a_son_emission`

- **Ligne** : 251
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Produit`, `Client (professionnel)` ; horloge : `$this->travelTo(self::aParis('2026-10-05 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(AccepterDevisAction::class)` ; `->handle(self::auteur(), $this->envoyerDevis(Client::factory()->professionnel()->create(), $produit))` ; `$this->envoyerDevis(Client::factory()->professionnel()->create(), $produit)` ; `app(CreerFactureDepuisDevisAction::class)` ; `->handle(self::auteur(), $devis)` ; `app(EmettreFactureAction::class)` ; `->handle(self::auteur(), $brouillon)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertNull($brouillon->date_echeance)
2. $this->assertSame('2026-11-08', $facture->date_echeance)
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_convertir_un_devis_garde_le_service_de_chaque_ligne_de_service`

- **Ligne** : 265
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client`, `Service` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerDevisAction::class)` ; `->handle(self::auteur(), $client, [ ['service_id' => $service->id, 'prix_unitaire_ttc' => 15, 'taux_tva' => 20, 'quantite' => 1], ])` ; `app(AccepterDevisAction::class)` ; `->handle(self::auteur(), app(EmettreDevisAction::class)->handle(self::auteur(), $devis))` ; `app(EmettreDevisAction::class)` ; `->handle(self::auteur(), $devis)` ; `app(CreerFactureDepuisDevisAction::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertSame($service->id, $ligne->service_id)
2. $this->assertNull($ligne->produit_id)
3. $this->assertSame('Remplacement écran', $ligne->description)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_impossible_de_convertir_un_devis_pas_encore_accepte`

- **Ligne** : 282
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->envoyerDevis($client, $produit)` ; `app(CreerFactureDepuisDevisAction::class)` ; `->handle(self::auteur(), $devis)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->expectException(LogicException::class)
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_impossible_de_convertir_deux_fois_le_meme_devis`

- **Ligne** : 292
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->envoyerDevis($client, $produit)` ; `app(AccepterDevisAction::class)` ; `->handle(self::auteur(), $devis)` ; `app(CreerFactureDepuisDevisAction::class)` ; `->handle(self::auteur(), $devis->fresh())`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->expectException(LogicException::class)
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
