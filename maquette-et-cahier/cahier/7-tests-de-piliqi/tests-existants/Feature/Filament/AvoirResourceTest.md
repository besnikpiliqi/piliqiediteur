# `tests/Feature/Filament/AvoirResourceTest.php`

- **Sort du fichier** : adapter
- **Module** : 6 (36)
- **Objet** : Écrans des ventes, paiements, avoirs, caisse et clôtures.
- **Tests** : 36 ; **assertions** (développées dans les aides) : 218 ; sorts : adapter 36

## `test_laction_avoir_depuis_la_liste_des_factures_cree_et_emet_un_avoir_total`

- **Ligne** : 55
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client` ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($responsable)`.
- **Geste** : `$this->emettreFactureDepuisLePanneau($client)` ; `Livewire::test(ListFactures::class)` ; `->callTableAction('avoir', $facture, data: ['motif' => 'Retour client'])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame(7, $facture->lignes->first()->produit->fresh()->stock_quantite)
3. $this->assertSame(StatutAvoir::Emise, $avoir->statut)
4. $this->assertNotNull($avoir->numero)
5. $this->assertSame($facture->total_ttc, $avoir->total_ttc)
6. $this->assertSame(10, $facture->lignes->first()->produit->fresh()->stock_quantite)
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_laction_avoir_nest_plus_visible_une_fois_toutes_les_lignes_integralement_creditees`

- **Ligne** : 76
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client` ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($responsable)`.
- **Geste** : `$this->emettreFactureDepuisLePanneau($client)` ; `Livewire::test(ListFactures::class)` ; `->callTableAction('avoir', $facture, data: ['motif' => 'Retour client'])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertTableActionHidden('avoir', $facture->fresh())
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_laction_avoir_reste_visible_apres_un_avoir_partiel`

- **Ligne** : 97
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client` ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($responsable)`.
- **Geste** : `$this->emettreFactureDepuisLePanneau($client)` ; `Livewire::test(ListFactures::class)` ; `->mountTableAction('avoir', $facture)` ; `->fillForm([ 'lignes' => [['ligne_facture_id' => $ligneFacture->id, 'quantite' => 1]], 'motif' => 'Retour partiel', ], 'mountedTableActionForm')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertTableActionVisible('avoir', $facture->fresh())
3. $this->assertSame(2, $ligneFacture->fresh()->quantiteCreditableRestante())
4. $this->assertSame(8, $facture->lignes->first()->produit->fresh()->stock_quantite)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_creer_un_avoir_sur_une_ligne_dune_facture_brouillon_affiche_une_notification`

- **Ligne** : 136
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client`, `Produit` ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($responsable)`.
- **Geste** : `Livewire::test(CreateFacture::class)` ; `->fillForm(['client_id' => $client->id])` ; `->call('recevoirLesProduitsChoisis', [['produit_id' => $produit->id, 'quantite' => 1]])` ; `->call('create')` ; `Livewire::test(CreateAvoir::class)` ; `->fillForm([ 'lignes' => [ ['ligne_facture_id' => $ligneFacture->id, 'facture_numero' => $facture->numero, 'description' => $ligneFacture->descriptio…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame(StatutFacture::Brouillon, $facture->statut)
3. ->assertNotified("Impossible de créditer une ligne d'une facture au statut [brouillon].")
4. $this->assertSame(0, Avoir::query()->count())
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_telecharger_le_pdf_dun_avoir_emis`

- **Ligne** : 170
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client` ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($responsable)`.
- **Geste** : `$this->emettreFactureDepuisLePanneau($client)` ; `Livewire::test(ListFactures::class)` ; `->callTableAction('avoir', $facture, data: ['motif' => 'Retour client'])` ; `Livewire::test(ListAvoirs::class)` ; `->callTableAction('telecharger_pdf', $avoir)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertFileDownloaded("avoir-{$avoir->numero}.pdf")
3. $this->assertStringStartsWith('%PDF', base64_decode($telechargement->effects['download']['content']))
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_refus_a_l_emission_depuis_le_formulaire_ne_laisse_aucun_brouillon_d_avoir`

- **Ligne** : 196
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client` ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($responsable)`.
- **Geste** : `$this->emettreFactureDepuisLePanneau($client)` ; `Livewire::test(CreateAvoir::class)` ; `->fillForm([ 'lignes' => [['ligne_facture_id' => $ligneFacture->id, 'quantite' => 1]], 'motif' => 'Retour client', ])` ; `->call('create')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertNotified('Émission impossible.')
3. $this->assertSame(0, Avoir::query()->count())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_refus_a_l_emission_depuis_la_liste_des_factures_ne_laisse_aucun_brouillon_d_avoir`

- **Ligne** : 217
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client` ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($responsable)`.
- **Geste** : `$this->emettreFactureDepuisLePanneau(Client::factory()->create())` ; `Livewire::test(ListFactures::class)` ; `->callTableAction('avoir', $facture, data: ['motif' => 'Retour client'])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertNotified('Émission impossible.')
3. $this->assertSame(0, Avoir::query()->count())
4. $this->assertSame(7, $facture->lignes->firstOrFail()->produit->fresh()->stock_quantite)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_creer_un_avoir_couvrant_deux_factures_differentes_du_meme_client`

- **Ligne** : 239
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client` ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($responsable)`.
- **Geste** : `$this->emettreFactureDepuisLePanneau($client)` ; `Livewire::test(CreateAvoir::class)` ; `->set('data.lignes', [ ['ligne_facture_id' => $ligneA->id, 'quantite' => 1], ['ligne_facture_id' => $ligneB->id, 'quantite' => 2], ])` ; `->fillForm(['motif' => 'Retour de deux achats différents'])` ; `->call('create')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame([[$ligneA->id, 3], [$ligneB->id, 3]], $this->lignesProposees($formulaire))
3. ->assertHasNoFormErrors()
4. $this->assertSame(StatutAvoir::Emise, $avoir->statut)
5. $this->assertSame(2, $avoir->lignes()->count())
6. $this->assertSame('150.00', $avoir->total_ht)
7. $this->assertCount(2, $avoir->facturesConcernees())
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_client_archive_recoit_un_avoir_couvrant_deux_de_ses_factures`

- **Ligne** : 276
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client` ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : `$this->travelTo(self::aParis('2026-10-17 10:32:00'))` ; comptes : `$this->actingAs($responsable)`.
- **Geste** : `$this->emettreFactureDepuisLePanneau($client)` ; `Livewire::test(CreateAvoir::class)` ; `->set('data.lignes', [ ['ligne_facture_id' => $ligneA->id, 'quantite' => 1], ['ligne_facture_id' => $ligneB->id, 'quantite' => 2], ])` ; `->fillForm(['motif' => 'Retour de deux achats'])` ; `->call('create')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertSee('Société Archivée — ticket TK-MABOUT-2026-000001 du 17/10/2026 à 10 h 32, ticket TK-MABOUT-2026-000002 du 17/10/2026 à 10 h 32')
3. ->assertHasNoFormErrors()
4. $this->assertSame([$client->id, StatutAvoir::Emise], [$avoir->client_id, $avoir->statut])
5. $this->assertSame(['150.00', '30.00', '180.00'], [$avoir->total_ht, $avoir->total_tva, $avoir->total_ttc])
6. $this->assertCount(2, $avoir->facturesConcernees())
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_client_archive_sans_rien_a_crediter_n_est_ni_propose_ni_accepte`

- **Ligne** : 308
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client` ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($responsable)`.
- **Geste** : `$this->emettreFactureDepuisLePanneau($client)` ; `Livewire::test(ListFactures::class)` ; `->callTableAction('avoir', $facture, data: ['motif' => 'Retour complet'])` ; `Livewire::test(CreateAvoir::class)` ; `->fillForm(['lignes' => [['ligne_facture_id' => $ligne->id, 'quantite' => 1]], 'motif' => 'Second retour'])` ; `->call('create')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame(["Le ticket {$facture->numero} est déjà entièrement crédité : il n'a plus rien à rendre."], $this->refusSousLeChamp($formulaire))
3. $formulaire ->assertSet('data.lignes', [])
4. ->assertHasFormErrors(['lignes.0.quantite' => 'max'])
5. $this->assertSame(1, Avoir::query()->count())
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_formulaire_ne_propose_que_les_lignes_du_document_cherche`

- **Ligne** : 337
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client` ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($responsable)`.
- **Geste** : `$this->emettreFactureDepuisLePanneau($clientA)` ; `$this->emettreFactureDepuisLePanneau($clientB)` ; `Livewire::test(CreateAvoir::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame([[$factureDeA->lignes->firstOrFail()->id, 3]], $this->lignesProposees($formulaire), 'Seule la ligne du document cherché doit être proposée.')
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_ajouter_une_facture_a_un_avoir_de_tickets_est_refuse`

- **Ligne** : 362
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client` ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($responsable)`.
- **Geste** : `$this->emettreFactureDepuisLePanneau($client)` ; `Livewire::test(CreateAvoir::class)` ; `->fillForm(['motif' => 'Retour du ticket'])` ; `->call('create')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame(['Un avoir ne mélange jamais des tickets de caisse et des factures : faites un avoir pour les tickets, et un autre pour les factures.'], $this->refusSousLeChamp($formulaire))
3. $formulaire->assertSet('data.recherche', $facture->numero)
4. $this->assertSame([[$ticket->lignes->firstOrFail()->id, 3]], $this->lignesProposees($formulaire))
5. ->assertHasNoFormErrors()
6. $this->assertSame([$ticket->id], Avoir::query()->firstOrFail()->facturesConcernees()->pluck('id')->all())
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_ligne_d_un_autre_magasin_forgee_dans_le_formulaire_est_refusee`

- **Ligne** : 387
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($responsable)`.
- **Geste** : `$this->emettreUnTicketDansLeMagasin($autreMagasin)` ; `Livewire::test(CreateAvoir::class)` ; `->fillForm(['lignes' => [['ligne_facture_id' => $ligneDUnAutreMagasin->id, 'quantite' => 1]], 'motif' => 'Retour'])` ; `->call('create')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
3. ->assertNotified('Cette ligne de facture est introuvable.')
4. $this->assertSame(0, Avoir::withoutGlobalScope(MagasinScope::class)->count())
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_vendeur_sans_vue_totale_ne_voit_que_ses_propres_avoirs`

- **Ligne** : 408
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `User` ; aides : `ouvrirUneSociete()`, `vendeurQuiFaitDesAvoirs()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreUnAvoirEnTantQue($vendeurA)` ; `$this->emettreUnAvoirEnTantQue($vendeurB)` ; `Livewire::test(ListAvoirs::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $liste->assertCanSeeTableRecords([$avoirDeB])
3. ->assertCanNotSeeTableRecords([$avoirDeA])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_formulaire_d_un_vendeur_ne_propose_que_les_lignes_de_ses_ventes`

- **Ligne** : 429
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `clientDesDeuxVendeurs()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($vendeurB)`.
- **Geste** : `Livewire::test(CreateAvoir::class)`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ AvoirResourceTest::clientDesDeuxVendeurs() → TestCase::ouvrirUneSociete()
2. $this->assertSame([[$venteDeB->lignes->sole()->id, 1]], $this->lignesProposees($formulaire))
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_ligne_d_un_collegue_forgee_dans_le_formulaire_est_refusee`

- **Ligne** : 444
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `clientDesDeuxVendeurs()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($vendeurB)`.
- **Geste** : `Livewire::test(CreateAvoir::class)` ; `->fillForm(['lignes' => [['ligne_facture_id' => $venteDeA->lignes->sole()->id, 'quantite' => 1]], 'motif' => 'Retour'])` ; `->call('create')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ AvoirResourceTest::clientDesDeuxVendeurs() → TestCase::ouvrirUneSociete()
2. $formulaire->assertForbidden()
3. $this->assertSame(0, Avoir::query()->count())
4. $this->assertSame(1, $venteDeA->lignes->sole()->quantiteCreditableRestante())
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_ligne_d_un_collegue_forgee_dans_l_action_avoir_est_refusee`

- **Ligne** : 462
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `clientDesDeuxVendeurs()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($vendeurB)`.
- **Geste** : `Livewire::test(ListFactures::class)` ; `->mountTableAction('avoir', $venteDeB)` ; `->call('callMountedTableAction')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ AvoirResourceTest::clientDesDeuxVendeurs() → TestCase::ouvrirUneSociete()
2. $liste->assertForbidden()
3. $this->assertSame(0, Avoir::query()->count())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_formulaire_annonce_ce_que_devient_le_credit_de_l_avoir`

- **Ligne** : 531
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client`, `Produit` ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($responsable)`.
- **Geste** : `$this->emettreFactureDepuisLePanneau(Client::factory()->create())` ; `Livewire::test(CreateAvoir::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $avoirAuClient->assertSee('L\'avoir réduit d\'abord ce qui reste dû des documents qu\'il corrige. Le crédit restant est imputé sur les factures impayées du client, de la plus ancienne à la plus récente.')
3. $avoirAuComptoir->assertSee('L\'avoir réduit d\'abord ce qui reste dû des tickets qu\'il corrige ; son crédit restant vaut bon d\'avoir : son numéro le fait utiliser lors d\'une prochaine vente à la caisse, quel qu\'en soit le client, ou, avec au moins une part payée, sur un ticket du client comptoir resté dû.')
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_retour_se_cherche_par_le_numero_du_document_et_affiche_son_client`

- **Ligne** : 553
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client` ; aides : `ouvrirLeMagasinDuProprietaire()` ; horloge : `$this->travelTo(self::aParis('2026-10-17 10:32:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFactureDepuisLePanneau($client)` ; `Livewire::test(CreateAvoir::class)` ; `->fillForm(['motif' => 'Retour'])` ; `->call('create')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (11) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ AvoirResourceTest::ouvrirLeMagasinDuProprietaire() → TestCase::ouvrirUneSociete()
2. $formulaire ->assertHasNoFormErrors()
3. ->assertSee('Mme Durand — ticket TK-MABOUT-2026-000001 du 17/10/2026 à 10 h 32')
4. ->assertDontSee('Mme Durand-Martin')
5. ->assertSet('data.recherche', null)
6. ->assertFormFieldExists('recherche', fn (TextInput $champ): bool => $champ->getLabel() === 'Ajouter un autre ticket ou une autre facture')
7. $this->assertSame([[$ticket->lignes->sole()->id, 3]], $this->lignesProposees($formulaire))
8. ->assertHasNoFormErrors()
9. $this->assertSame([$magasin->id, $client->id, 'Mme Durand', '180.00'], [$avoir->magasin_id, $avoir->client_id, $avoir->client_nom, $avoir->total_ttc])
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_avec_le_client_comptoir_seul_le_ticket_cherche_est_propose`

- **Ligne** : 581
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `ouvrirLeMagasinDuProprietaire()` ; horloge : `$this->travelTo(self::aParis('2026-10-17 09:15:00'))` ; `$this->travelTo(self::aParis('2026-10-17 10:32:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreUnTicketDansLeMagasin($magasin, $comptoir)` ; `Livewire::test(CreateAvoir::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ AvoirResourceTest::ouvrirLeMagasinDuProprietaire() → TestCase::ouvrirUneSociete()
2. $formulaire->assertSee('Client comptoir — ticket TK-MABOUT-2026-000002 du 17/10/2026 à 10 h 32')
3. $this->assertSame([[$ticketCherche->lignes->sole()->id, 1]], $this->lignesProposees($formulaire))
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_client_sans_achat_n_est_jamais_propose`

- **Ligne** : 596
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client` ; aides : `ouvrirLeMagasinDuProprietaire()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFactureDepuisLePanneau(Client::factory()->create(['nom' => 'Marc Acheteur']))` ; `Livewire::test(CreateAvoir::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ AvoirResourceTest::ouvrirLeMagasinDuProprietaire() → TestCase::ouvrirUneSociete()
2. $formulaire->assertDontSee('Jeanne Sansachat')
3. ->assertDontSee('Marc Acheteur')
4. ->assertSet('data.lignes', [])
5. $this->assertSame([AvoirResource::DOCUMENT_INTROUVABLE], $this->refusSousLeChamp($formulaire))
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_ecran_n_a_plus_de_champ_client`

- **Ligne** : 609
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `ouvrirLeMagasinDuProprietaire()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(CreateAvoir::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ AvoirResourceTest::ouvrirLeMagasinDuProprietaire() → TestCase::ouvrirUneSociete()
2. $formulaire ->assertFormFieldDoesNotExist('client_id')
3. ->assertFormFieldDoesNotExist('serie')
4. ->assertFormFieldExists('recherche', fn (TextInput $champ): bool => $champ->getLabel() === 'N° du ticket ou de la facture')
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_ajouter_un_document_d_un_autre_client_est_refuse`

- **Ligne** : 621
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client` ; aides : `ouvrirLeMagasinDuProprietaire()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFactureDepuisLePanneau(Client::factory()->create())` ; `Livewire::test(CreateAvoir::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ AvoirResourceTest::ouvrirLeMagasinDuProprietaire() → TestCase::ouvrirUneSociete()
2. $this->assertSame(["Le ticket {$ticketDeB->numero} est celui d'un autre client : un avoir ne corrige que les documents d'un même client."], $this->refusSousLeChamp($formulaire))
3. $this->assertSame([[$ticketDeA->lignes->sole()->id, 3]], $this->lignesProposees($formulaire))
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_document_deja_dans_l_avoir_n_y_entre_pas_deux_fois`

- **Ligne** : 633
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client` ; aides : `ouvrirLeMagasinDuProprietaire()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFactureDepuisLePanneau(Client::factory()->create())` ; `Livewire::test(CreateAvoir::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ AvoirResourceTest::ouvrirLeMagasinDuProprietaire() → TestCase::ouvrirUneSociete()
2. $this->assertSame(["Le ticket {$ticket->numero} est déjà dans l'avoir, avec toutes ses lignes à rendre."], $this->refusSousLeChamp($formulaire))
3. $this->assertSame([[$ticket->lignes->sole()->id, 3]], $this->lignesProposees($formulaire))
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_ligne_retiree_revient_en_cherchant_de_nouveau_son_document`

- **Ligne** : 649
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `ouvrirLeMagasinDuProprietaire()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreUnTicketDeDeuxLignesDansLeMagasin($magasin)` ; `Livewire::test(CreateAvoir::class)` ; `->set('data.lignes', [$cleDeLaPremiere => [...$lignes[$cleDeLaPremiere], 'quantite' => 1]])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ AvoirResourceTest::ouvrirLeMagasinDuProprietaire() → TestCase::ouvrirUneSociete()
2. $formulaire->assertHasNoFormErrors()
3. $this->assertSame([[$premiere->id, 1], [$seconde->id, 1]], $this->lignesProposees($formulaire))
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_numero_saisi_sans_les_zeros_de_son_rang_est_retrouve`

- **Ligne** : 669
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client` ; aides : `ouvrirLeMagasinDuProprietaire()` ; horloge : `$this->travelTo(self::aParis('2026-10-17 10:32:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFactureDepuisLePanneau(Client::factory()->create())` ; `Livewire::test(CreateAvoir::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ AvoirResourceTest::ouvrirLeMagasinDuProprietaire() → TestCase::ouvrirUneSociete()
2. $formulaire->assertHasNoFormErrors()
3. $this->assertSame('TK-MABOUT-2026-000001', $ticket->numero)
4. $this->assertSame([[$ticket->lignes->sole()->id, 3]], $this->lignesProposees($formulaire))
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_client_affiche_est_celui_que_l_avoir_fige_quand_il_corrige_plusieurs_documents`

- **Ligne** : 687
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client` ; aides : `ouvrirLeMagasinDuProprietaire()` ; horloge : `$this->travelTo(self::aParis('2026-10-10 09:00:00'))` ; `$this->travelTo(self::aParis('2026-10-17 10:32:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFactureDepuisLePanneau($client)` ; `Livewire::test(CreateAvoir::class)` ; `->fillForm(['motif' => 'Retour'])` ; `->call('create')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ AvoirResourceTest::ouvrirLeMagasinDuProprietaire() → TestCase::ouvrirUneSociete()
2. $formulaire ->assertHasNoFormErrors()
3. ->assertSee('Mme Martin — ticket TK-MABOUT-2026-000001 du 10/10/2026 à 09 h 00, ticket TK-MABOUT-2026-000002 du 17/10/2026 à 10 h 32')
4. ->assertDontSee('Mme Durand')
5. ->assertHasNoFormErrors()
6. $this->assertSame('Mme Martin', Avoir::query()->sole()->client_nom)
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_vendeur_ne_retrouve_que_ses_documents`

- **Ligne** : 712
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `clientDesDeuxVendeurs()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($vendeurB)`.
- **Geste** : `Livewire::test(CreateAvoir::class)`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ AvoirResourceTest::clientDesDeuxVendeurs() → TestCase::ouvrirUneSociete()
2. $this->assertSame([AvoirResource::DOCUMENT_INTROUVABLE], $this->refusSousLeChamp($formulaire))
3. $formulaire->assertSet('data.lignes', [])
4. ->assertHasNoFormErrors()
5. $this->assertSame([[$venteDeB->lignes->sole()->id, 1]], $this->lignesProposees($formulaire))
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_numero_d_un_autre_magasin_est_introuvable`

- **Ligne** : 731
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-10-17 10:32:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreUnTicketDansLeMagasin($this->ouvrirUnAutreMagasin($lyon, ['nom' => 'Villeurbanne', 'code' => 'VILL1']))` ; `$this->emettreUnTicketDansLeMagasin($this->ouvrirUneSociete(['nom' => 'Lyon', 'code' => 'LYON1']))` ; `Livewire::test(CreateAvoir::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
3. $this->assertSame(['TK-VILL1-2026-000001', 'TK-LYON1-2026-000001'], [$ticketDeVilleurbanne->numero, $ticketDUneAutreSociete->numero])
4. $this->assertSame([[AvoirResource::DOCUMENT_INTROUVABLE], [AvoirResource::DOCUMENT_INTROUVABLE]], [$refusPourVilleurbanne, $refusPourLAutreSociete])
5. $formulaire->assertSet('data.lignes', [])
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_document_entierement_credite_n_est_plus_propose`

- **Ligne** : 752
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client (professionnel)` ; aides : `ouvrirLeMagasinDuProprietaire()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFactureDepuisLePanneau(Client::factory()->professionnel()->create())` ; `Livewire::test(ListFactures::class)` ; `->callTableAction('avoir', $facture, data: ['motif' => 'Retour complet'])` ; `Livewire::test(CreateAvoir::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ AvoirResourceTest::ouvrirLeMagasinDuProprietaire() → TestCase::ouvrirUneSociete()
2. $this->assertSame(["La facture {$facture->numero} est déjà entièrement créditée : elle n'a plus rien à rendre."], $this->refusSousLeChamp($formulaire))
3. $formulaire->assertSet('data.lignes', [])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_client_forge_dans_la_requete_est_refuse`

- **Ligne** : 771
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client` ; aides : `ouvrirLeMagasinDuProprietaire()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFactureDepuisLePanneau($clientA)` ; `$this->emettreFactureDepuisLePanneau($clientB)` ; `Livewire::test(CreateAvoir::class)` ; `->fillForm(['motif' => 'Retour'])` ; `->set('data.client_id', $clientB->id)` ; `->set('data.lignes', [ ['ligne_facture_id' => $ticketDeA->lignes->sole()->id, 'quantite' => 1], ['ligne_facture_id' => $ticketDeB->lignes->sole()->id…` ; `->call('create')` ; `->set('data.lignes', [['ligne_facture_id' => $ticketDeA->lignes->sole()->id, 'quantite' => 1]])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ AvoirResourceTest::ouvrirLeMagasinDuProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertNotified("Cette ligne appartient à une facture d'un autre client.")
3. $this->assertSame(0, Avoir::query()->count())
4. ->assertHasNoFormErrors()
5. $this->assertSame($clientA->id, Avoir::query()->sole()->client_id)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_nom_du_client_s_affiche_echappe`

- **Ligne** : 801
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client` ; aides : `ouvrirLeMagasinDuProprietaire()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFactureDepuisLePanneau(Client::factory()->create(['nom' => "<script>alert('x')</script> Dupont"]))` ; `Livewire::test(CreateAvoir::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ AvoirResourceTest::ouvrirLeMagasinDuProprietaire() → TestCase::ouvrirUneSociete()
2. $formulaire ->assertSeeHtml('&lt;script&gt;')
3. ->assertDontSeeHtml("<script>alert('x')</script>")
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_action_avoir_de_la_fiche_ouvre_la_recherche_sur_son_document`

- **Ligne** : 817
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client` ; aides : `ouvrirLeMagasinDuProprietaire()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFactureDepuisLePanneau(Client::factory()->create())` ; `Livewire::test(ViewFacture::class, ['record' => $ticket->getRouteKey()])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ AvoirResourceTest::ouvrirLeMagasinDuProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertActionHasUrl('avoir', AvoirResource::getUrl('create', ['document' => $ticket->numero]))
3. $formulaire->assertHasNoFormErrors()
4. $this->assertSame([[$ticket->lignes->sole()->id, 3]], $this->lignesProposees($formulaire))
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_vendeur_qui_cree_des_avoirs_sans_pouvoir_les_voir_n_a_pas_le_bouton_avoir_de_la_fiche`

- **Ligne** : 836
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client` ; aides : `ouvrirUneSociete()`, `membre()`, `vendeurQuiFaitDesAvoirs()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreUnTicketEnTantQue($sansVoirLesAvoirs, Client::factory()->create())` ; `$this->emettreUnTicketEnTantQue($avecLesAvoirs, Client::factory()->create())` ; `Livewire::test(ViewFacture::class, ['record' => $ticketSansVoirLesAvoirs->getRouteKey()])` ; `$this->get(AvoirResource::getUrl('create', ['document' => $ticketSansVoirLesAvoirs->numero]))` ; `Livewire::test(ViewFacture::class, ['record' => $ticketAvecLesAvoirs->getRouteKey()])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertActionHidden('avoir')
3. ->assertForbidden()
4. ->assertActionVisible('avoir')
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_action_avoir_de_la_fiche_disparait_quand_rien_ne_reste_a_crediter`

- **Ligne** : 851
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client` ; aides : `ouvrirLeMagasinDuProprietaire()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFactureDepuisLePanneau(Client::factory()->create())` ; `Livewire::test(ListFactures::class)` ; `->callTableAction('avoir', $ticket, data: ['motif' => 'Retour complet'])` ; `Livewire::test(ViewFacture::class, ['record' => $ticket->getRouteKey()])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ AvoirResourceTest::ouvrirLeMagasinDuProprietaire() → TestCase::ouvrirUneSociete()
2. $fiche->assertActionHidden('avoir')
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_numero_passe_dans_l_adresse_que_la_personne_ne_peut_pas_corriger_est_refuse_sous_le_champ`

- **Ligne** : 867
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `clientDesDeuxVendeurs()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($vendeurB)`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ AvoirResourceTest::clientDesDeuxVendeurs() → TestCase::ouvrirUneSociete()
2. $this->assertSame([AvoirResource::DOCUMENT_INTROUVABLE], $this->refusSousLeChamp($formulaire))
3. $formulaire ->assertSet('data.recherche', $venteDeA->numero)
4. ->assertSet('data.lignes', [])
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
