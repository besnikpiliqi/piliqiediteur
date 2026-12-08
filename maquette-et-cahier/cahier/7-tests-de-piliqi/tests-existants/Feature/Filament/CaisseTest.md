# `tests/Feature/Filament/CaisseTest.php`

- **Sort du fichier** : adapter
- **Module** : 6 (90)
- **Objet** : Écrans des ventes, paiements, avoirs, caisse et clôtures.
- **Tests** : 90 ; **assertions** (développées dans les aides) : 605 ; sorts : adapter 90

## `test_le_formulaire_propose_le_client_comptoir_par_defaut`

- **Ligne** : 60
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($responsable)`.
- **Geste** : `Livewire::test(Caisse::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertFormSet(['client_id' => $clientComptoir->id])
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_vendeur_encaisse_une_vente_comptoir_depuis_la_caisse`

- **Ligne** : 73
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Produit` ; aides : `ouvrirUneSociete()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($this->membre($magasin, RoleMagasin::Vendeur))`.
- **Geste** : `Livewire::test(Caisse::class)` ; `->fillForm([ 'client_id' => $clientComptoir->id, 'mode_paiement' => 'especes', ])` ; `->call('recevoirLesProduitsChoisis', [['produit_id' => $produit->id, 'quantite' => 2]])` ; `->call('encaisser')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame(StatutFacture::Payee, $facture->statut)
3. $this->assertSame('48.00', $facture->total_ttc)
4. $this->assertSame(8, $produit->fresh()->stock_quantite)
5. $this->assertDatabaseHas('paiements', ['client_id' => $clientComptoir->id, 'mode_paiement' => 'especes', 'montant' => 48,])
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_vendeur_avec_les_permissions_par_defaut_peut_encaisser_une_vente`

- **Ligne** : 109
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `User`, `Produit` ; aides : `ouvrirUneSociete()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($vendeur)`.
- **Geste** : `Livewire::test(Caisse::class)` ; `->fillForm([ 'client_id' => $clientComptoir->id, 'mode_paiement' => 'especes', ])` ; `->call('recevoirLesProduitsChoisis', [['produit_id' => $produit->id, 'quantite' => 1]])` ; `->call('encaisser')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertTrue(Caisse::canAccess())
3. $this->assertSame(StatutFacture::Payee, $facture->statut)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_caisse_est_refusee_sans_l_une_de_ses_trois_permissions`

- **Ligne** : 154
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : DataProvider ; aides : `ouvrirUneSociete()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($observateur)`.
- **Geste** : `Livewire::test(Caisse::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertForbidden()
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_encaisser_est_refuse_des_que_le_vendeur_perd_une_permission_de_la_caisse`

- **Ligne** : 178
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Produit` ; aides : `ouvrirUneSociete()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($vendeur)`.
- **Geste** : `Livewire::test(Caisse::class)` ; `->fillForm(['mode_paiement' => ModePaiement::CarteBancaire->value])` ; `->call('recevoirLesProduitsChoisis', [['produit_id' => $produit->id, 'quantite' => 1]])` ; `$this->retirerUneCase($magasin, $vendeur, PermissionRegistry::FACTURE_EMETTRE)` ; `->call('encaisser')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertForbidden()
3. $this->assertSame(0, Facture::query()->count())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_encaisser_reverifie_les_permissions_de_la_caisse_sans_dependre_de_filament`

- **Ligne** : 202
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Produit` ; aides : `ouvrirUneSociete()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($vendeur)`.
- **Geste** : `Livewire::test(Caisse::class)` ; `->fillForm(['mode_paiement' => ModePaiement::CarteBancaire->value])` ; `->call('recevoirLesProduitsChoisis', [['produit_id' => $produit->id, 'quantite' => 1]])` ; `$this->retirerUneCase($magasin, $vendeur, PermissionRegistry::FACTURE_EMETTRE)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => $caisse->encaisser(), fn (HttpException $exception): bool => $exception->getStatusCode() === 403,)
3. $this->assertSame(0, Facture::query()->count())
4. $this->assertSame(0, Paiement::query()->count())
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_horloge_qui_recule_refuse_la_vente_avec_un_message_sans_rien_enregistrer`

- **Ligne** : 230
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Produit` ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : `$this->travelTo(self::enUtc('2026-10-09 08:00:05'))` ; `$this->travelTo(self::enUtc('2026-10-09 08:00:04'))` ; comptes : `$this->actingAs($responsable)`.
- **Geste** : `Livewire::test(Caisse::class)` ; `->fillForm([ 'client_id' => $clientComptoir->id, 'mode_paiement' => 'especes', ])` ; `->call('recevoirLesProduitsChoisis', [['produit_id' => $produit->id, 'quantite' => 1]])` ; `->call('encaisser')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertNotified("L'horloge du serveur a reculé : il est 09/10/2026 08:00:04 UTC, mais le registre fiscal du magasin n°{$magasin->id} a déjà été verrouillé à 09/10/2026 08:00:05 UTC. Aucune opération fiscale n'est enregistrée tant que l'horloge n'est pas corrigée.")
3. Exceptions::assertReported(HorlogeRegressiveException::class)
4. $this->assertSame([1, 1], [Facture::query()->count(), Paiement::query()->count()])
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_encaisser_sans_aucune_ligne_est_refuse`

- **Ligne** : 256
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($responsable)`.
- **Geste** : `Livewire::test(Caisse::class)` ; `->fillForm([ 'client_id' => $clientComptoir->id, 'lignes' => [], ])` ; `->call('encaisser')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertHasFormErrors(['lignes'])
3. $this->assertDatabaseCount('factures', 0)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_total_a_payer_correspond_exactement_a_la_somme_des_lignes_affichees`

- **Ligne** : 285
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Produit` ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($responsable)`.
- **Geste** : `Livewire::test(Caisse::class)` ; `->fillForm([ 'client_id' => $clientComptoir->id, 'lignes' => [ ['produit_id' => $produit->id, 'description' => $produit->nom, 'quantite' => 1, 'prix_…` ; `->set("data.parts.{$this->premierePart($caisse)}.montant_recu", 25)` ; `->call('encaisser')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertSeeHtml('20,00 €')
3. ->assertSeeHtml('5,00 €')
4. $this->assertSame('20.00', $facture->total_ttc)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_article_a_40_euros_ttc_vendu_par_2_encaisse_exactement_80_euros`

- **Ligne** : 321
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Produit` ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($responsable)`.
- **Geste** : `Livewire::test(Caisse::class)` ; `->call('recevoirLesProduitsChoisis', [['produit_id' => $produit->id, 'quantite' => 1]])` ; `->set("data.lignes.{$cle}.quantite", '2')` ; `->set("data.parts.{$this->premierePart($component)}.montant_recu", '100')` ; `->call('encaisser')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertSeeHtml('80,00 €')
3. ->assertSeeHtml('20,00 €')
4. ->assertDontSeeHtml('79,99 €')
5. $this->assertSame('80.00', $facture->total_ttc)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_caisse_deduit_le_credit_davoir_du_client_du_total_et_de_la_monnaie_a_rendre`

- **Ligne** : 355
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client`, `Produit` ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($responsable)`.
- **Geste** : `app(EmettreAvoirAction::class)` ; `->handle(self::auteur(), app(CreerAvoirAction::class)->handle(self::auteur(), $client, [ ['ligne_facture_id' => $venteInitiale->lignes->firstOrFail()…` ; `app(CreerAvoirAction::class)` ; `->handle(self::auteur(), $client, [ ['ligne_facture_id' => $venteInitiale->lignes->firstOrFail()->id, 'quantite' => 1], ])` ; `Livewire::test(Caisse::class)` ; `->set('data.client_id', $client->id)` ; `->call('recevoirLesProduitsChoisis', [['produit_id' => $produit->id, 'quantite' => 1]])` ; `->set("data.parts.{$part}.montant_recu", '60')` ….
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (12) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame(1000, $client->soldeCrediteurEnCentimes())
3. $component ->assertFormSet(["parts.{$part}.mode" => ModePaiement::Especes->value, "parts.{$part}.montant" => '40.00'])
4. ->assertSee('Avoir (crédit du client)')
5. ->assertSee('Imputé d\'office sur la vente.')
6. ->assertSeeHtml('20,00 €')
7. $this->assertSame(StatutFacture::Payee, $facture->statut)
8. $this->assertSame(1000, $facture->montantCrediteParAvoirEnCentimes())
9. $this->assertSame(4000, $facture->montantPayeEnCentimes())
10. $this->assertSame(0, $client->soldeCrediteurEnCentimes())
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_saisir_le_prix_ttc_dune_ligne_calcule_automatiquement_le_prix_ht`

- **Ligne** : 398
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Produit` ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($responsable)`.
- **Geste** : `Livewire::test(Caisse::class)` ; `->fillForm(['client_id' => $clientComptoir->id])` ; `->call('recevoirLesProduitsChoisis', [['produit_id' => $produit->id, 'quantite' => 1]])` ; `->set("data.lignes.{$cle}.prix_unitaire_ttc", '12')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame(10.0, (float) $component->get("data.lignes.{$cle}.prix_unitaire_ht"))
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_creer_un_nouveau_client_a_la_volee_depuis_la_caisse`

- **Ligne** : 419
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($responsable)`.
- **Geste** : `Livewire::test(Caisse::class)` ; `->callFormComponentAction('client_id', 'createOption', data: [ 'nom' => 'Client fidèle', 'type_client' => 'particulier', ])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertHasNoFormComponentActionErrors()
3. $this->assertDatabaseHas('clients', ['nom' => 'Client fidèle'])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_caisse_refuse_de_creer_un_professionnel_etabli_en_france_sans_siren`

- **Ligne** : 440
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($responsable)`.
- **Geste** : `Livewire::test(Caisse::class)` ; `->callFormComponentAction('client_id', 'createOption', data: [ 'nom' => 'Garage Martin', 'type_client' => 'professionnel', ])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertHasFormComponentActionErrors(['siren' => 'Le SIREN (ou le SIRET) est obligatoire pour un client professionnel établi en France.'])
3. $this->assertDatabaseMissing('clients', ['nom' => 'Garage Martin'])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_montant_recu_insuffisant_est_refuse`

- **Ligne** : 462
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Produit` ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($responsable)`.
- **Geste** : `Livewire::test(Caisse::class)` ; `->call('recevoirLesProduitsChoisis', [['produit_id' => $produit->id, 'quantite' => 1]])` ; `->set("data.parts.{$part}.montant_recu", '30')` ; `->call('encaisser')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertHasFormErrors(["parts.{$part}.montant_recu" => 'min'])
3. $this->assertSame(0, Facture::query()->count())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_caisse_montre_les_totaux_de_la_vente_calcules_comme_la_facture`

- **Ligne** : 490
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Produit` ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($responsable)`.
- **Geste** : `Livewire::test(Caisse::class)` ; `->call('recevoirLesProduitsChoisis', [['produit_id' => $produit->id, 'quantite' => 1]])` ; `->set("data.lignes.{$cle}.quantite", '2')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertSee('Total HT 66,67 € · TVA 13,33 € · Total TTC 80,00 €')
3. ->assertDontSee('€ HT +')
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_ecran_de_la_caisse_affiche_les_montants_qui_seront_enregistres`

- **Ligne** : 514
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Produit` ; aides : `ouvrirLaCaisseDUnMagasin()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(Caisse::class)` ; `->call('recevoirLesProduitsChoisis', [['produit_id' => $tshirt->id, 'quantite' => 2]])` ; `->call('encaisser')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ CaisseTest::ouvrirLaCaisseDUnMagasin() → TestCase::ouvrirUneSociete()
2. ->assertSee('Total HT 41,67 € · TVA 8,33 € · Total TTC 50,00 €')
3. ->assertHasNoFormErrors()
4. $this->assertSame(['41.67', '8.33', '50.00'], [$ticket->total_ht, $ticket->total_tva, $ticket->total_ttc])
5. $this->assertSame(['41.67', '8.33', '50.00'], [$ticket->lignes->sole()->montant_ht, $ticket->lignes->sole()->montant_tva, $ticket->lignes->sole()->montant_ttc])
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_pu_ht_d_une_ligne_s_affiche_au_centime_et_le_ticket_garde_le_millionieme`

- **Ligne** : 540
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Produit` ; aides : `ouvrirLaCaisseDUnMagasin()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(Caisse::class)` ; `->call('recevoirLesProduitsChoisis', [['produit_id' => $ecran->id, 'quantite' => 4]])` ; `->call('encaisser')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (11) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ CaisseTest::ouvrirLaCaisseDUnMagasin() → TestCase::ouvrirUneSociete()
2. $component ->assertFormFieldIsDisabled("lignes.{$cle}.prix_unitaire_ht")
3. ->assertSet("data.lignes.{$cle}.prix_unitaire_ht", '54.17')
4. ->assertSet("data.lignes.{$cle}.prix_unitaire_ttc", '65.00')
5. ->assertSee('Total HT 216,67 € · TVA 43,33 € · Total TTC 260,00 €')
6. ->assertHasNoFormErrors()
7. $this->assertSame(['216.67', '43.33', '260.00'], [$ticket->total_ht, $ticket->total_tva, $ticket->total_ttc])
8. $this->assertSame(['65.00', '54.166667'], [$ticket->lignes->sole()->prix_unitaire_ttc, $ticket->lignes->sole()->prix_unitaire_ht])
9. $this->assertSame([54166667], array_column($signe['lignes'], 'prix_unitaire_ht'))
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_a_la_caisse_le_pu_ht_est_celui_d_un_article_pour_tout_client`

- **Ligne** : 577
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client (professionnel)`, `Produit` ; aides : `ouvrirLaCaisseDUnMagasin()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(Caisse::class)` ; `->call('recevoirLesProduitsChoisis', [['produit_id' => $ecran->id, 'quantite' => 4]])` ; `->set('data.client_id', $professionnel->id)` ; `->call('recevoirLesProduitsChoisis', [['produit_id' => $cable->id, 'quantite' => 3]])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ CaisseTest::ouvrirLaCaisseDUnMagasin() → TestCase::ouvrirUneSociete()
2. $this->assertSame(['54.17', '8.32'], array_values(array_column($caisse->get('data.lignes'), 'prix_unitaire_ht')))
3. $caisse->assertSee('Total HT 241,64 € · TVA 48,33 € · Total TTC 289,97 €')
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_aucun_total_ne_s_affiche_sous_une_ligne`

- **Ligne** : 599
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Produit` ; aides : `ouvrirLaCaisseDUnMagasin()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(Caisse::class)` ; `->call('recevoirLesProduitsChoisis', [['produit_id' => $tshirt->id, 'quantite' => 1], ['produit_id' => $casquette->id, 'quantite' => 1]])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ CaisseTest::ouvrirLaCaisseDUnMagasin() → TestCase::ouvrirUneSociete()
2. $this->assertCount(2, $component->get('data.lignes'))
3. $component ->assertSee('Total HT 41,67 € · TVA 8,33 € · Total TTC 50,00 €')
4. ->assertDontSee('25,00 €')
5. ->assertDontSee('20,83 €')
6. ->assertDontSee('20,84 €')
7. ->assertDontSee('Total TTC 25')
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_vente_a_un_professionnel_affiche_ses_taux_et_encaisse_le_total_de_la_facture`

- **Ligne** : 624
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client (professionnel)`, `Produit` ; aides : `ouvrirLaCaisseDUnMagasin()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(Caisse::class)` ; `->fillForm([ 'client_id' => $professionnel->id, 'lignes' => [ ['produit_id' => $sacoche->id, 'description' => $sacoche->nom, 'quantite' => 2, 'prix_u…` ; `->set("data.parts.{$this->premierePart($caisse)}.montant_recu", 120)` ; `->call('encaisser')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ CaisseTest::ouvrirLaCaisseDUnMagasin() → TestCase::ouvrirUneSociete()
2. ->assertSee('À 20 % : 83,17 € HT + 16,63 € de TVA = 99,80 € TTC')
3. ->assertSee('À 5,5 % : 11,94 € HT + 0,66 € de TVA = 12,60 € TTC')
4. ->assertSee('Total HT 95,11 € · TVA 17,29 € · Total TTC 112,40 €')
5. ->assertSee('7,60 €')
6. ->assertHasNoFormErrors()
7. $this->assertSame(['95.11', '17.29', '112.40'], [$facture->total_ht, $facture->total_tva, $facture->total_ttc])
8. $this->assertSame(11240, $facture->montantPayeEnCentimes())
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_montant_recu_absurde_ne_fait_pas_planter_la_caisse`

- **Ligne** : 658
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Produit` ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($responsable)`.
- **Geste** : `Livewire::test(Caisse::class)` ; `->call('recevoirLesProduitsChoisis', [['produit_id' => $produit->id, 'quantite' => 1]])` ; `->set("data.parts.{$part}.montant_recu", '100000000000000000')` ; `->call('encaisser')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertSuccessful()
3. ->assertHasFormErrors(["parts.{$part}.montant_recu" => 'max'])
4. $this->assertSame(0, Facture::query()->count())
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_pu_ttc_negatif_est_refuse`

- **Ligne** : 685
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Produit` ; aides : `ouvrirLaCaisseDUnMagasin()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(Caisse::class)` ; `->call('recevoirLesProduitsChoisis', [['produit_id' => $produit->id, 'quantite' => 1]])` ; `->set("data.lignes.{$cle}.prix_unitaire_ttc", '-50')` ; `->call('encaisser')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ CaisseTest::ouvrirLaCaisseDUnMagasin() → TestCase::ouvrirUneSociete()
2. ->assertHasFormErrors(["lignes.{$cle}.prix_unitaire_ttc" => 'min'])
3. ->assertSee('Le champ PU TTC doit être supérieur ou égal à 0.')
4. $this->assertSame(0, Facture::query()->count())
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_ajouter_un_produit_ouvre_le_tableau_des_produits_sans_ajouter_de_ligne`

- **Ligne** : 707
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `ouvrirLaCaisseDUnMagasin()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(Caisse::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ CaisseTest::ouvrirLaCaisseDUnMagasin() → TestCase::ouvrirUneSociete()
2. ->assertFormComponentActionMounted('ajouterUnProduitAction', 'ajouterUnProduit')
3. ->assertSeeLivewire(SelecteurDeProduits::class)
4. $this->assertSame([], $component->get('data.lignes'))
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_scanner_un_code_barres_ajoute_le_produit_sans_ouvrir_le_tableau`

- **Ligne** : 727
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Produit` ; aides : `ouvrirLaCaisseDUnMagasin()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(Caisse::class)` ; `->set('data.douchette', '3456789012345')` ; `->call('scannerUneReference')` ; `->set('data.douchette', 'cab-usb')` ; `->set('data.douchette', '0000000000000')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (13) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ CaisseTest::ouvrirLaCaisseDUnMagasin() → TestCase::ouvrirUneSociete()
2. ->assertFormComponentActionNotMounted('ajouterUnProduitAction', 'ajouterUnProduit')
3. ->assertSet('data.douchette', null)
4. $this->assertCount(1, $lignes) ⟵ CaisseTest::seuleLigne()
5. $this->assertSame([$cable->id, 1, '12.50'], [$ligne['produit_id'], $ligne['quantite'], $ligne['prix_unitaire_ttc']])
6. $this->assertSame(2, $this->seuleLigne($caisse)['quantite'])
7. $this->assertCount(1, $lignes) ⟵ CaisseTest::seuleLigne()
8. ->assertNotified('Aucun produit du magasin n\'a le code-barres ni la référence « 0000000000000 ».')
9. ->assertSet('data.douchette', '0000000000000')
10. $this->assertSame(2, $this->seuleLigne($caisse)['quantite'])
11. $this->assertCount(1, $lignes) ⟵ CaisseTest::seuleLigne()
12. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
13. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_long_code_inconnu_reste_dans_la_douchette_sans_bloquer_l_encaissement`

- **Ligne** : 755
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Produit` ; aides : `ouvrirLaCaisseDUnMagasin()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(Caisse::class)` ; `->call('recevoirLesProduitsChoisis', [['produit_id' => $cable->id, 'quantite' => 1]])` ; `->set('data.douchette', $code)` ; `->call('scannerUneReference')` ; `->call('encaisser')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ CaisseTest::ouvrirLaCaisseDUnMagasin() → TestCase::ouvrirUneSociete()
2. ->assertNotified("Aucun produit du magasin n'a le code-barres ni la référence « {$code} ».")
3. ->assertSet('data.douchette', $code)
4. ->assertHasNoFormErrors()
5. $this->assertGreaterThan(60, strlen($code))
6. $this->assertSame('12.50', Facture::query()->where('client_id', $comptoir->id)->sole()->total_ttc)
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_en_franchise_le_taux_d_un_produit_est_desactive_et_vaut_zero`

- **Ligne** : 780
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Produit` ; aides : `ouvrirLaCaisseDUnMagasin()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->reglerLaSociete($magasin, ['regime_tva' => RegimeTva::FranchiseEnBase])` ; `Livewire::test(Caisse::class)` ; `->call('recevoirLesProduitsChoisis', [['produit_id' => $produit->id, 'quantite' => 1]])` ; `->call('encaisser')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ CaisseTest::ouvrirLaCaisseDUnMagasin() → TestCase::ouvrirUneSociete()
2. $component ->assertFormFieldIsDisabled("lignes.{$cle}.taux_tva")
3. ->assertSet("data.lignes.{$cle}.taux_tva", '0')
4. ->assertSet("data.lignes.{$cle}.prix_unitaire_ht", '12.00')
5. ->assertSee('TVA non applicable')
6. ->assertHasNoFormErrors()
7. $this->assertSame(['12.00', '0.00', '12.00'], [$ticket->total_ht, $ticket->total_tva, $ticket->total_ttc])
8. $this->assertSame('0.00', $ticket->lignes->sole()->taux_tva)
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_service_coche_devient_une_ligne_de_service_sans_produit_ni_pu_ht`

- **Ligne** : 802
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Service` ; aides : `ouvrirLaCaisseDUnMagasin()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(Caisse::class)` ; `->callFormComponentAction('ajouterUnServiceAction', 'ajouterUnService', data: ['services' => [$service->id]])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (13) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ CaisseTest::ouvrirLaCaisseDUnMagasin() → TestCase::ouvrirUneSociete()
2. ->assertHasNoFormComponentActionErrors()
3. $this->assertCount(1, $lignes) ⟵ CaisseTest::seuleLigne()
4. $this->assertSame($service->id, $ligne['service_id'])
5. $this->assertSame('Remplacement écran', $ligne['description'])
6. $this->assertSame(1, $ligne['quantite'])
7. $this->assertNull($ligne['prix_unitaire_ttc'])
8. $this->assertNull($ligne['produit_id'])
9. $component ->assertFormFieldIsHidden("lignes.{$cle}.prix_unitaire_ht")
10. ->assertFormFieldIsVisible("lignes.{$cle}.prix_unitaire_ttc")
11. ->assertFormFieldIsVisible("lignes.{$cle}.taux_tva")
12. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
13. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_vente_avec_un_service_enregistre_sa_ligne_depuis_le_ttc_saisi`

- **Ligne** : 830
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Produit`, `Service` ; aides : `ouvrirLaCaisseDUnMagasin()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(Caisse::class)` ; `->call('recevoirLesProduitsChoisis', [['produit_id' => $ecran->id, 'quantite' => 1]])` ; `->callFormComponentAction('ajouterUnServiceAction', 'ajouterUnService', data: ['services' => [$mainDOeuvre->id]])` ; `->set("data.lignes.{$cleService}.prix_unitaire_ttc", '15.03')` ; `->call('encaisser')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (16) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ CaisseTest::ouvrirLaCaisseDUnMagasin() → TestCase::ouvrirUneSociete()
2. ->assertSee('Total HT 54,19 € · TVA 10,84 € · Total TTC 65,03 €')
3. ->assertHasNoFormErrors()
4. $this->assertSame(StatutFacture::Payee, $facture->statut)
5. $this->assertSame('65.03', $facture->total_ttc)
6. $this->assertSame(NatureLigne::Bien, $facture->lignes->firstWhere('produit_id', $ecran->id)->nature)
7. $this->assertSame(NatureLigne::Service, $ligneService->nature)
8. $this->assertNull($ligneService->produit_id)
9. $this->assertSame('Main-d\'œuvre', $ligneService->description)
10. $this->assertSame('12.52', $ligneService->montant_ht)
11. $this->assertSame('2.51', $ligneService->montant_tva)
12. $this->assertSame('15.03', $ligneService->montant_ttc)
13. $this->assertSame(2, $ecran->fresh()->stock_quantite)
14. $this->assertSame($magasin->id, $ligneService->magasin_id)
15. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
16. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_service_absent_de_la_liste_est_cree_et_propose_en_case_a_cocher_la_fois_suivante`

- **Ligne** : 862
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `ouvrirLaCaisseDUnMagasin()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(Caisse::class)` ; `->callFormComponentAction('ajouterUnServiceAction', 'ajouterUnService', data: ['nouveau_service' => ' Remplacement batterie '])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (11) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ CaisseTest::ouvrirLaCaisseDUnMagasin() → TestCase::ouvrirUneSociete()
2. ->assertHasNoFormComponentActionErrors()
3. ->assertNotified('Service « Remplacement batterie » ajouté à la liste')
4. $this->assertSame('Remplacement batterie', $service->nom)
5. $this->assertTrue($service->actif)
6. $this->assertCount(1, $lignes) ⟵ CaisseTest::seuleLigne()
7. $this->assertSame($service->id, $ligne['service_id'])
8. $this->assertSame('Remplacement batterie', $ligne['description'])
9. ->assertSee('Remplacement batterie')
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_service_deja_cree_sous_une_autre_ecriture_n_est_pas_cree_en_double`

- **Ligne** : 883
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Service` ; aides : `ouvrirLaCaisseDUnMagasin()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(Caisse::class)` ; `->callFormComponentAction('ajouterUnServiceAction', 'ajouterUnService', data: [ 'services' => [$service->id], 'nouveau_service' => ' MAIN d’oeuvre', …`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ CaisseTest::ouvrirLaCaisseDUnMagasin() → TestCase::ouvrirUneSociete()
2. ->assertNotNotified('Service « Main d\'œuvre » ajouté à la liste')
3. $this->assertSame(1, Service::query()->count())
4. $this->assertCount(1, $lignes) ⟵ CaisseTest::seuleLigne()
5. $this->assertSame($service->id, $ligne['service_id'])
6. $this->assertSame('Main d\'œuvre', $ligne['description'])
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_chaque_service_coche_devient_une_ligne_dans_l_ordre_des_cases_cochees`

- **Ligne** : 901
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Service` ; aides : `ouvrirLaCaisseDUnMagasin()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(Caisse::class)` ; `->callFormComponentAction('ajouterUnServiceAction', 'ajouterUnService', data: ['services' => [$diagnostic->id, $nettoyage->id]])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ CaisseTest::ouvrirLaCaisseDUnMagasin() → TestCase::ouvrirUneSociete()
2. $this->assertSame(['Diagnostic', 'Nettoyage'], array_values(array_column($component->get('data.lignes'), 'description')),)
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_fenetre_refuse_de_valider_sans_service_coche_ni_nouveau_nom`

- **Ligne** : 916
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Service` ; aides : `ouvrirLaCaisseDUnMagasin()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(Caisse::class)` ; `->callFormComponentAction('ajouterUnServiceAction', 'ajouterUnService', data: ['services' => [], 'nouveau_service' => ''])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ CaisseTest::ouvrirLaCaisseDUnMagasin() → TestCase::ouvrirUneSociete()
2. ->assertHasFormComponentActionErrors(['services' => ['Cochez au moins un service, ou écrivez le nom d\'un nouveau service.']])
3. $this->assertSame([], $component->get('data.lignes'))
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_sans_aucun_service_cree_le_nom_du_premier_service_est_demande`

- **Ligne** : 928
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `ouvrirLaCaisseDUnMagasin()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(Caisse::class)` ; `->callFormComponentAction('ajouterUnServiceAction', 'ajouterUnService', data: ['nouveau_service' => ''])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ CaisseTest::ouvrirLaCaisseDUnMagasin() → TestCase::ouvrirUneSociete()
2. ->assertHasFormComponentActionErrors(['nouveau_service' => 'required'])
3. $this->assertSame(0, Service::query()->count())
4. $this->assertSame([], $component->get('data.lignes'))
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_service_archive_n_est_plus_propose_a_la_caisse`

- **Ligne** : 940
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Service`, `Service (archive)` ; aides : `ouvrirLaCaisseDUnMagasin()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(Caisse::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ CaisseTest::ouvrirLaCaisseDUnMagasin() → TestCase::ouvrirUneSociete()
2. ->assertSee('Désoxydation')
3. ->assertDontSee('Flashage ancien modèle')
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_services_d_un_autre_magasin_ne_sont_jamais_proposes`

- **Ligne** : 952
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `User`, `Service` ; aides : `ouvrirUneSociete()`, `ouvrirLaCaisseDUnMagasin()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(Caisse::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ CaisseTest::ouvrirLaCaisseDUnMagasin() → TestCase::ouvrirUneSociete()
3. ->assertDontSee('Service de la concurrence')
4. ->assertSee('Nom du service')
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_recherche_d_un_service_ignore_la_casse_et_les_accents`

- **Ligne** : 970
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `User`, `Service` ; aides : `ouvrirUneSociete()`, `ouvrirLaCaisseDUnMagasin()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(Caisse::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ CaisseTest::ouvrirLaCaisseDUnMagasin() → TestCase::ouvrirUneSociete()
3. ->assertSee('Remplacement écran')
4. ->assertDontSee('Diagnostic')
5. ->assertDontSee('Écran de la concurrence')
6. ->assertDontSee('Aucun service ne correspond.')
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_service_coche_reste_propose_quand_la_recherche_ne_le_trouve_plus`

- **Ligne** : 992
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Service` ; aides : `ouvrirLaCaisseDUnMagasin()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(Caisse::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (11) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ CaisseTest::ouvrirLaCaisseDUnMagasin() → TestCase::ouvrirUneSociete()
2. ->assertSee('Aucun service ne correspond.')
3. ->assertDontSee('Diagnostic')
4. ->assertDontSee('Nettoyage')
5. ->assertSee('Diagnostic')
6. ->assertSee('Nettoyage')
7. ->assertHasNoFormComponentActionErrors()
8. $this->assertSame($diagnostic->id, $this->seuleLigne($component)['service_id'])
9. $this->assertCount(1, $lignes) ⟵ CaisseTest::seuleLigne()
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_vendeur_avec_les_permissions_par_defaut_ne_cree_pas_de_service_depuis_la_caisse`

- **Ligne** : 1022
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `User`, `Service (auPrixDe)` ; aides : `ouvrirUneSociete()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($vendeur)`.
- **Geste** : `Livewire::test(Caisse::class)` ; `app(TrouverOuCreerServiceAction::class)` ; `->handle($vendeur, 'Pose de verre trempé')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertSee('Diagnostic')
3. ->assertDontSee('Le service n\'est pas dans la liste ?')
4. $this->assertThrows(fn () => app(TrouverOuCreerServiceAction::class)->handle($vendeur, 'Pose de verre trempé'), AuthorizationException::class, LecteurDesDroits::REFUS)
5. $this->assertSame(['Diagnostic'], Service::query()->pluck('nom')->all())
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_vendeur_autorise_a_creer_des_services_cree_un_service_depuis_la_caisse`

- **Ligne** : 1042
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `User` ; aides : `ouvrirUneSociete()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($vendeur)`.
- **Geste** : `Livewire::test(Caisse::class)` ; `->callFormComponentAction('ajouterUnServiceAction', 'ajouterUnService', data: ['nouveau_service' => 'Pose de verre trempé'])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertHasNoFormComponentActionErrors()
3. $this->assertSame('Pose de verre trempé', Service::query()->sole()->nom)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_nouveau_service_tape_s_ajoute_apres_les_services_coches`

- **Ligne** : 1059
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Service` ; aides : `ouvrirLaCaisseDUnMagasin()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(Caisse::class)` ; `->callFormComponentAction('ajouterUnServiceAction', 'ajouterUnService', data: [ 'services' => [$diagnostic->id], 'nouveau_service' => 'nettoyage', ])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ CaisseTest::ouvrirLaCaisseDUnMagasin() → TestCase::ouvrirUneSociete()
2. $this->assertSame(['Diagnostic', 'Nettoyage'], array_values(array_column($component->get('data.lignes'), 'description')),)
3. $this->assertSame($nettoyage->id, array_values($component->get('data.lignes'))[1]['service_id'])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_retaper_un_service_archive_le_repropose_a_la_caisse`

- **Ligne** : 1078
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Service (archive)` ; aides : `ouvrirLaCaisseDUnMagasin()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(Caisse::class)` ; `->callFormComponentAction('ajouterUnServiceAction', 'ajouterUnService', data: ['nouveau_service' => 'desoxydation'])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ CaisseTest::ouvrirLaCaisseDUnMagasin() → TestCase::ouvrirUneSociete()
2. ->assertNotified('Service « Désoxydation » de nouveau proposé à la caisse')
3. ->assertNotNotified('Service « Désoxydation » ajouté à la liste')
4. $this->assertTrue($service->fresh()->actif)
5. $this->assertSame(1, Service::query()->count())
6. $this->assertSame($service->id, $this->seuleLigne($component)['service_id'])
7. $this->assertCount(1, $lignes) ⟵ CaisseTest::seuleLigne()
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_nom_de_service_fait_seulement_d_espaces_insecables_est_refuse`

- **Ligne** : 1097
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `ouvrirLaCaisseDUnMagasin()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(Caisse::class)` ; `->callFormComponentAction('ajouterUnServiceAction', 'ajouterUnService', data: ['nouveau_service' => "\u{00A0}\u{00A0}"])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ CaisseTest::ouvrirLaCaisseDUnMagasin() → TestCase::ouvrirUneSociete()
2. ->assertHasFormComponentActionErrors(['nouveau_service' => ['Le nom du service ne peut pas être fait seulement d\'espaces.']])
3. $this->assertSame(0, Service::query()->count())
4. $this->assertSame([], $component->get('data.lignes'))
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_service_d_un_autre_magasin_envoye_par_la_fenetre_n_ajoute_aucune_ligne`

- **Ligne** : 1109
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `User`, `Service` ; aides : `ouvrirUneSociete()`, `ouvrirLaCaisseDUnMagasin()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(Caisse::class)` ; `->callFormComponentAction('ajouterUnServiceAction', 'ajouterUnService', data: ['services' => [$serviceAutreMagasin->id]])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ CaisseTest::ouvrirLaCaisseDUnMagasin() → TestCase::ouvrirUneSociete()
3. $this->assertSame([], $component->get('data.lignes'))
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_effacer_le_prix_ttc_d_un_service_remet_les_totaux_a_zero`

- **Ligne** : 1123
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Service` ; aides : `ouvrirLaCaisseDUnMagasin()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(Caisse::class)` ; `->callFormComponentAction('ajouterUnServiceAction', 'ajouterUnService', data: ['services' => [$service->id]])` ; `->set("data.lignes.{$cle}.prix_unitaire_ttc", '15.03')` ; `->set("data.lignes.{$cle}.prix_unitaire_ttc", '')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ CaisseTest::ouvrirLaCaisseDUnMagasin() → TestCase::ouvrirUneSociete()
2. ->assertSee('Total HT 0,00 € · TVA 0,00 € · Total TTC 0,00 €')
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_client_d_un_autre_magasin_est_refuse_a_l_encaissement`

- **Ligne** : 1137
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client`, `Produit` ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($responsable)`.
- **Geste** : `Livewire::test(Caisse::class)` ; `->fillForm([ 'client_id' => $clientDUnAutreMagasin->id, 'mode_paiement' => ModePaiement::CarteBancaire->value, ])` ; `->call('recevoirLesProduitsChoisis', [['produit_id' => $produit->id, 'quantite' => 1]])` ; `->call('encaisser')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
3. ->assertHasFormErrors(['client_id' => 'exists'])
4. $this->assertSame(0, Facture::query()->count())
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_client_archive_n_est_plus_propose_a_la_caisse`

- **Ligne** : 1163
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client`, `Client (trashed)` ; aides : `ouvrirLaCaisseDUnMagasin()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(Caisse::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ CaisseTest::ouvrirLaCaisseDUnMagasin() → TestCase::ouvrirUneSociete()
2. ->assertFormFieldExists('client_id', fn (Select $champ): bool => $champ->getSearchResults('Martin') === [$proposable->id => 'Martin proposé'])
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_credit_d_un_client_archive_reste_annonce_et_deduit_du_reste_a_payer`

- **Ligne** : 1180
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client`, `Produit` ; aides : `ouvrirLaCaisseDUnMagasin()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(EmettreAvoirAction::class)` ; `->handle(self::auteur(), app(CreerAvoirAction::class)->handle(self::auteur(), $client, [ ['ligne_facture_id' => $venteInitiale->lignes->firstOrFail()…` ; `app(CreerAvoirAction::class)` ; `->handle(self::auteur(), $client, [ ['ligne_facture_id' => $venteInitiale->lignes->firstOrFail()->id, 'quantite' => 1], ])` ; `Livewire::test(Caisse::class)` ; `->set('data.client_id', $client->id)` ; `->call('recevoirLesProduitsChoisis', [['produit_id' => $produit->id, 'quantite' => 1]])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ CaisseTest::ouvrirLaCaisseDUnMagasin() → TestCase::ouvrirUneSociete()
2. $component ->assertSee('Crédit disponible pour ce client : 10,00 € (sera appliqué automatiquement).')
3. ->assertSee('Avoir (crédit du client)')
4. ->assertFormSet(["parts.{$this->premierePart($component)}.montant" => '40.00'])
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_client_archive_est_refuse_a_l_encaissement`

- **Ligne** : 1200
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client (trashed)`, `Produit` ; aides : `ouvrirLaCaisseDUnMagasin()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(Caisse::class)` ; `->fillForm([ 'client_id' => $archive->id, 'mode_paiement' => ModePaiement::CarteBancaire->value, ])` ; `->call('recevoirLesProduitsChoisis', [['produit_id' => $produit->id, 'quantite' => 1]])` ; `->call('encaisser')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ CaisseTest::ouvrirLaCaisseDUnMagasin() → TestCase::ouvrirUneSociete()
2. ->assertHasFormErrors(['client_id' => 'exists'])
3. $this->assertSame(0, Facture::query()->count())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_client_comptoir_reste_propose_par_defaut_car_il_ne_s_archive_jamais`

- **Ligne** : 1223
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `ouvrirLaCaisseDUnMagasin()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(Caisse::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ CaisseTest::ouvrirLaCaisseDUnMagasin() → TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => $comptoir->delete(), LogicException::class, 'Le client comptoir ne s\'archive jamais.')
3. ->assertFormSet(['client_id' => $comptoir->id])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_apres_la_cloture_de_la_journee_la_caisse_n_encaisse_plus_jusqu_a_minuit`

- **Ligne** : 1240
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Produit` ; aides : `ouvrirLaCaisseDUnMagasin()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 19:30:00'))` ; `$this->travelTo(self::aParis('2026-10-10 00:01:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CloturerCaisseAction::class)` ; `->handle(self::auteur(), $magasin, Calendrier::deParis()->aujourdhui())` ; `Livewire::test(Caisse::class)` ; `->fillForm($vente)` ; `->call('encaisser')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ CaisseTest::ouvrirLaCaisseDUnMagasin() → TestCase::ouvrirUneSociete()
2. ->assertSee('La journée du 09/10/2026 est clôturée : les ventes reprennent demain.')
3. ->assertSeeHtml('disabled="disabled" type="submit"')
4. ->assertNotified('La journée du 09/10/2026 est clôturée : les ventes reprennent demain.')
5. $this->assertSame(0, Facture::query()->count())
6. ->assertDontSee('est clôturée')
7. ->assertDontSeeHtml('disabled="disabled" type="submit"')
8. $this->assertSame('TK-MABOUT-2026-000001', Facture::query()->sole()->numero)
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_ticket_z_inconnu_du_registre_ne_ferme_pas_la_caisse`

- **Ligne** : 1274
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `ouvrirLaCaisseDUnMagasin()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(Caisse::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ CaisseTest::ouvrirLaCaisseDUnMagasin() → TestCase::ouvrirUneSociete()
2. ->assertDontSee('est clôturée')
3. $this->assertNull($caisse->instance()->journeeCloturee())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_caisse_d_un_magasin_qui_ne_peut_pas_vendre_ne_s_ouvre_pas_et_n_encaisse_pas`

- **Ligne** : 1289
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Produit`, `Client` ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($responsable)`.
- **Geste** : `$this->get(Caisse::getUrl(tenant: $magasin))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertForbidden()
3. $this->assertThrows(fn () => self::vendreAuComptant(self::auteur(), Client::factory()->create(), [['produit_id' => $produit->id, 'quantite' => 1]], ModePaiement::Especes), VenteNonAutoriseeException::class, 'Votre société est en cours de vérification : la vente, les e-mails aux clients, les PDF et les transmissions sont désactivés jusqu\'à sa validation.',)
4. $this->assertSame([0, 0], [Facture::query()->count(), Paiement::query()->count()])
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_abandonner_la_vente_l_inscrit_au_journal_et_vide_le_panier`

- **Ligne** : 1311
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Produit` ; aides : `ouvrirLaCaisseDUnMagasin()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(Caisse::class)` ; `->fillForm(['lignes' => [ ['produit_id' => $ecran->id, 'description' => $ecran->nom, 'quantite' => 1, 'prix_unitaire_ttc' => 12, 'taux_tva' => 20, 'r…` ; `->callAction('abandonnerLaVente')` ; `app(VerificateurIntegrite::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ CaisseTest::ouvrirLaCaisseDUnMagasin() → TestCase::ouvrirUneSociete()
2. $this->assertSame([], $caisse->get('data.lignes'))
3. $this->assertSame([['260', []], ['320', ['origine' => 'caisse', 'nombre_lignes' => 2, 'nombre_articles' => 3, 'total_ttc' => 7200]],], $this->journalDesEvenements($magasin))
4. $this->assertSame(0, Facture::query()->count())
5. $this->assertTrue(app(VerificateurIntegrite::class)->verifier($magasin)->estConforme())
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_fenetre_d_abandon_dit_ce_qui_est_inscrit_au_journal`

- **Ligne** : 1336
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Produit` ; aides : `ouvrirLaCaisseDUnMagasin()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(Caisse::class)` ; `->fillForm(['lignes' => [ ['produit_id' => $ecran->id, 'description' => $ecran->nom, 'quantite' => 1, 'prix_unitaire_ttc' => 12, 'taux_tva' => 20, 'r…` ; `->mountAction('abandonnerLaVente')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ CaisseTest::ouvrirLaCaisseDUnMagasin() → TestCase::ouvrirUneSociete()
2. $caisse->assertSee('Abandonner la vente ?')
3. ->assertSee('Les lignes saisies sont effacées. Pour la sécurité de la caisse, l\'abandon est inscrit au journal des événements avec votre nom, le nombre d\'articles et le montant.')
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_abandon_compte_une_ligne_dont_le_produit_a_ete_archive_depuis`

- **Ligne** : 1355
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Produit` ; aides : `ouvrirLaCaisseDUnMagasin()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(Caisse::class)` ; `->fillForm(['lignes' => [ ['produit_id' => $ecran->id, 'description' => $ecran->nom, 'quantite' => 1, 'prix_unitaire_ttc' => 12, 'taux_tva' => 20, 'r…` ; `->callAction('abandonnerLaVente')` ; `app(VerificateurIntegrite::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ CaisseTest::ouvrirLaCaisseDUnMagasin() → TestCase::ouvrirUneSociete()
2. $this->assertSame([['260', []], ['320', ['origine' => 'caisse', 'nombre_lignes' => 2, 'nombre_articles' => 3, 'total_ttc' => 7200]],], $this->journalDesEvenements($magasin))
3. $this->assertTrue(app(VerificateurIntegrite::class)->verifier($magasin)->estConforme())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_ligne_de_quantite_absurde_ne_remet_a_zero_ni_l_ecran_ni_le_total_de_l_abandon`

- **Ligne** : 1380
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Produit` ; aides : `ouvrirLaCaisseDUnMagasin()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(Caisse::class)` ; `->fillForm(['lignes' => [ ['produit_id' => $ecran->id, 'description' => $ecran->nom, 'quantite' => 1, 'prix_unitaire_ttc' => 12, 'taux_tva' => 20, 'r…` ; `->callAction('abandonnerLaVente')` ; `app(VerificateurIntegrite::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ CaisseTest::ouvrirLaCaisseDUnMagasin() → TestCase::ouvrirUneSociete()
2. $caisse->assertSee('Total HT 60,00 € · TVA 12,00 € · Total TTC 72,00 €')
3. $this->assertSame([['260', []], ['320', ['origine' => 'caisse', 'nombre_lignes' => 3, 'nombre_articles' => 1000000000002, 'total_ttc' => 7200]],], $this->journalDesEvenements($magasin))
4. $this->assertTrue(app(VerificateurIntegrite::class)->verifier($magasin)->estConforme())
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_retirer_une_ligne_renseignee_du_panier_l_inscrit_au_journal`

- **Ligne** : 1401
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Produit` ; aides : `ouvrirLaCaisseDUnMagasin()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(Caisse::class)` ; `->fillForm(['lignes' => [ ['produit_id' => $ecran->id, 'description' => $ecran->nom, 'quantite' => 2, 'prix_unitaire_ttc' => '12.50', 'taux_tva' => 2…` ; `->callFormComponentAction('lignes', 'delete', arguments: ['item' => array_key_first($caisse->get('data.lignes'))])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ CaisseTest::ouvrirLaCaisseDUnMagasin() → TestCase::ouvrirUneSociete()
2. $this->assertSame([], $caisse->get('data.lignes'))
3. $this->assertSame([['260', []], ['323', ['origine' => 'caisse', 'produit_id' => $ecran->id, 'service_id' => null, 'description' => 'Écran iPhone 11', 'quantite' => 2, 'prix_unitaire_ttc' => 1250]],], $this->journalDesEvenements($magasin))
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_panier_vide_n_inscrit_rien_au_journal`

- **Ligne** : 1423
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `ouvrirLaCaisseDUnMagasin()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(Caisse::class)` ; `->fillForm(['lignes' => [['produit_id' => null, 'quantite' => 1]]])` ; `->callFormComponentAction('lignes', 'delete', arguments: ['item' => array_key_first($caisse->get('data.lignes'))])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ CaisseTest::ouvrirLaCaisseDUnMagasin() → TestCase::ouvrirUneSociete()
2. ->assertActionHidden('abandonnerLaVente')
3. $this->assertSame([], $caisse->get('data.lignes'))
4. $this->assertSame([], $this->journalDesEvenements($magasin))
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_sans_cle_de_signature_la_ligne_reste_dans_le_panier`

- **Ligne** : 1440
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Produit` ; aides : `ouvrirLaCaisseDUnMagasin()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(Caisse::class)` ; `->fillForm(['lignes' => [ ['produit_id' => $ecran->id, 'description' => $ecran->nom, 'quantite' => 1, 'prix_unitaire_ttc' => 12, 'taux_tva' => 20, 'r…` ; `->callFormComponentAction('lignes', 'delete', arguments: ['item' => array_key_first($caisse->get('data.lignes'))])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ CaisseTest::ouvrirLaCaisseDUnMagasin() → TestCase::ouvrirUneSociete()
2. ->assertNotified('Caisse sécurisée non configurée : la clé privée de signature (CAISSE_SECURISEE_CLE_PRIVEE) est absente.')
3. $this->assertCount(1, $caisse->get('data.lignes'))
4. $this->assertSame([], $this->journalDesEvenements($magasin))
5. Exceptions::assertReported(ModuleFiscalNonConfigureException::class)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_abandon_d_une_vente_ne_s_inscrit_que_dans_le_journal_du_magasin`

- **Ligne** : 1463
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Produit` ; aides : `ouvrirUneSociete()`, `ouvrirLaCaisseDUnMagasin()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(Caisse::class)` ; `->fillForm(['lignes' => [['produit_id' => $ecran->id, 'description' => $ecran->nom, 'quantite' => 1, 'prix_unitaire_ttc' => 12, 'taux_tva' => 20, 're…` ; `->callAction('abandonnerLaVente')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ CaisseTest::ouvrirLaCaisseDUnMagasin() → TestCase::ouvrirUneSociete()
3. $this->assertSame(['260', '320'], array_column($this->journalDesEvenements($magasin), 0))
4. $this->assertSame([], $this->journalDesEvenements($autreMagasin))
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_recharger_la_page_reprend_la_vente_commencee`

- **Ligne** : 1482
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Produit` ; aides : `ouvrirLaCaisseDUnMagasin()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(Caisse::class)` ; `->fillForm(['lignes' => [ ['produit_id' => $ecran->id, 'description' => $ecran->nom, 'quantite' => 3, 'prix_unitaire_ttc' => '120.00', 'taux_tva' => …`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ CaisseTest::ouvrirLaCaisseDUnMagasin() → TestCase::ouvrirUneSociete()
2. $reprise->assertNotified('Vente en cours reprise')
3. $this->assertCount(1, $lignes) ⟵ CaisseTest::seuleLigne()
4. $this->assertSame([$ecran->id, 3, '120.00'], [$ligne['produit_id'], $ligne['quantite'], $ligne['prix_unitaire_ttc']])
5. $this->assertSame([], $this->journalDesEvenements($magasin))
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_vente_encaissee_ne_se_reprend_pas`

- **Ligne** : 1503
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Produit` ; aides : `ouvrirLaCaisseDUnMagasin()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(Caisse::class)` ; `->fillForm([ 'lignes' => [['produit_id' => $ecran->id, 'description' => $ecran->nom, 'quantite' => 1, 'prix_unitaire_ttc' => 12, 'taux_tva' => 20, 'r…` ; `->call('encaisser')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ CaisseTest::ouvrirLaCaisseDUnMagasin() → TestCase::ouvrirUneSociete()
2. $reprise->assertNotNotified('Vente en cours reprise')
3. $this->assertSame([], $reprise->get('data.lignes'))
4. $this->assertSame('TK-MABOUT-2026-000001', Facture::query()->sole()->numero)
5. $this->assertSame([['260', []]], $this->journalDesEvenements($magasin))
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_remplacer_le_produit_d_une_ligne_inscrit_le_produit_retire_au_journal`

- **Ligne** : 1526
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Produit` ; aides : `ouvrirLaCaisseDUnMagasin()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(Caisse::class)` ; `->fillForm(['lignes' => [ ['produit_id' => $ecran->id, 'description' => $ecran->nom, 'quantite' => 3, 'prix_unitaire_ttc' => '120.00', 'taux_tva' => …` ; `->fillForm(['lignes' => [ ['produit_id' => $cable->id, 'description' => $cable->nom, 'quantite' => 1, 'prix_unitaire_ttc' => '5.00', 'taux_tva' => 20…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ CaisseTest::ouvrirLaCaisseDUnMagasin() → TestCase::ouvrirUneSociete()
2. $this->assertSame([['260', []], ['323', ['origine' => 'caisse', 'produit_id' => $ecran->id, 'service_id' => null, 'description' => 'Écran iPhone 11', 'quantite' => 3, 'prix_unitaire_ttc' => 12000]],], $this->journalDesEvenements($magasin))
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_baisser_la_quantite_d_une_ligne_inscrit_les_articles_retires_au_journal`

- **Ligne** : 1550
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Produit` ; aides : `ouvrirLaCaisseDUnMagasin()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(Caisse::class)` ; `->fillForm(['lignes' => [ ['produit_id' => $ecran->id, 'description' => $ecran->nom, 'quantite' => 3, 'prix_unitaire_ttc' => '120.00', 'taux_tva' => …` ; `->set($quantite, '')` ; `->set($quantite, '1')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ CaisseTest::ouvrirLaCaisseDUnMagasin() → TestCase::ouvrirUneSociete()
2. $this->assertSame([], $this->journalDesEvenements($magasin))
3. $this->assertSame([['260', []], ['323', ['origine' => 'caisse', 'produit_id' => $ecran->id, 'service_id' => null, 'description' => 'Écran iPhone 11', 'quantite' => 2, 'prix_unitaire_ttc' => 12000]],], $this->journalDesEvenements($magasin))
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_baisser_le_prix_d_une_ligne_du_panier_l_inscrit_au_journal`

- **Ligne** : 1575
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Produit` ; aides : `ouvrirLaCaisseDUnMagasin()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(Caisse::class)` ; `->fillForm(['lignes' => [ ['produit_id' => $ecran->id, 'description' => $ecran->nom, 'quantite' => 2, 'prix_unitaire_ttc' => '120.00', 'taux_tva' => …` ; `->set($prix, '130.00')` ; `->call('$refresh')` ; `->set($prix, '100.00')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ CaisseTest::ouvrirLaCaisseDUnMagasin() → TestCase::ouvrirUneSociete()
2. $this->assertSame([], $this->journalDesEvenements($magasin))
3. $this->assertSame([['260', []], ['323', ['origine' => 'caisse', 'produit_id' => $ecran->id, 'service_id' => null, 'description' => 'Écran iPhone 11', 'quantite' => 2, 'prix_unitaire_ttc' => 13000, 'prix_unitaire_ttc_apres' => 10000]],], $this->journalDesEvenements($magasin))
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_vider_le_prix_puis_le_baisser_l_inscrit_au_journal`

- **Ligne** : 1601
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Produit` ; aides : `ouvrirLaCaisseDUnMagasin()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(Caisse::class)` ; `->fillForm(['lignes' => [ ['produit_id' => $ecran->id, 'description' => $ecran->nom, 'quantite' => 1, 'prix_unitaire_ttc' => '120.00', 'taux_tva' => …` ; `->set($prix, '')` ; `->set($prix, '10.00')` ; `->call('encaisser')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ CaisseTest::ouvrirLaCaisseDUnMagasin() → TestCase::ouvrirUneSociete()
2. $this->assertSame(['TK-MABOUT-2026-000001', '10.00'], [Facture::query()->sole()->numero, Facture::query()->sole()->total_ttc])
3. $this->assertSame([['260', []], ['323', ['origine' => 'caisse', 'produit_id' => $ecran->id, 'service_id' => null, 'description' => 'Écran iPhone 11', 'quantite' => 1, 'prix_unitaire_ttc' => 12000, 'prix_unitaire_ttc_apres' => 1000]],], $this->journalDesEvenements($magasin))
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_taper_un_prix_plus_bas_chiffre_par_chiffre_inscrit_une_seule_baisse_jusqu_au_prix_final`

- **Ligne** : 1626
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Produit` ; aides : `ouvrirLaCaisseDUnMagasin()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(Caisse::class)` ; `->fillForm(['lignes' => [ ['produit_id' => $ecran->id, 'description' => $ecran->nom, 'quantite' => 1, 'prix_unitaire_ttc' => '120.00', 'taux_tva' => …` ; `->set($prix, '1')` ; `->set($prix, '10')` ; `->set($prix, '100')` ; `->call('encaisser')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ CaisseTest::ouvrirLaCaisseDUnMagasin() → TestCase::ouvrirUneSociete()
2. $this->assertSame('100.00', Facture::query()->sole()->total_ttc)
3. $this->assertSame([['260', []], ['323', ['origine' => 'caisse', 'produit_id' => $ecran->id, 'service_id' => null, 'description' => 'Écran iPhone 11', 'quantite' => 1, 'prix_unitaire_ttc' => 12000, 'prix_unitaire_ttc_apres' => 10000]],], $this->journalDesEvenements($magasin))
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_retaper_un_prix_plus_haut_chiffre_par_chiffre_n_inscrit_aucune_baisse`

- **Ligne** : 1650
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Produit` ; aides : `ouvrirLaCaisseDUnMagasin()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(Caisse::class)` ; `->fillForm(['lignes' => [ ['produit_id' => $ecran->id, 'description' => $ecran->nom, 'quantite' => 1, 'prix_unitaire_ttc' => '120.00', 'taux_tva' => …` ; `->set($prix, '1')` ; `->set($prix, '13')` ; `->set($prix, '130')` ; `->call('encaisser')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ CaisseTest::ouvrirLaCaisseDUnMagasin() → TestCase::ouvrirUneSociete()
2. $this->assertSame('130.00', Facture::query()->sole()->total_ttc)
3. $this->assertSame([['260', []]], $this->journalDesEvenements($magasin))
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_abandonner_la_vente_juste_apres_une_baisse_de_prix_inscrit_la_baisse_puis_l_abandon`

- **Ligne** : 1670
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Produit` ; aides : `ouvrirLaCaisseDUnMagasin()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(Caisse::class)` ; `->fillForm(['lignes' => [ ['produit_id' => $ecran->id, 'description' => $ecran->nom, 'quantite' => 2, 'prix_unitaire_ttc' => '120.00', 'taux_tva' => …` ; `->set('data.lignes.'.array_key_first($caisse->get('data.lignes')).'.prix_unitaire_ttc', '90.00')` ; `->callAction('abandonnerLaVente')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ CaisseTest::ouvrirLaCaisseDUnMagasin() → TestCase::ouvrirUneSociete()
2. $this->assertSame([['260', []], ['323', ['origine' => 'caisse', 'produit_id' => $ecran->id, 'service_id' => null, 'description' => 'Écran iPhone 11', 'quantite' => 2, 'prix_unitaire_ttc' => 12000, 'prix_unitaire_ttc_apres' => 9000]], ['320', ['origine' => 'caisse', 'nombre_lignes' => 1, 'nombre_articles' => 2, 'total_ttc' => 18000]],], $this->journalDesEvenements($magasin))
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_des_quantites_dont_la_somme_deborderait_sont_refusees_et_l_abandon_signe_le_nombre_exact_d_articles`

- **Ligne** : 1693
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Produit` ; aides : `ouvrirLaCaisseDUnMagasin()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(Caisse::class)` ; `->fillForm(['lignes' => [$ligne(2)]])` ; `->fillForm(['lignes' => [$ligne(PHP_INT_MAX), $ligne(PHP_INT_MAX)]])` ; `->callAction('abandonnerLaVente')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ CaisseTest::ouvrirLaCaisseDUnMagasin() → TestCase::ouvrirUneSociete()
2. $caisse->assertNotified(PanierDeCaisse::TROP_D_ARTICLES)
3. $this->assertSame(2, $this->seuleLigne($caisse)['quantite'])
4. $this->assertCount(1, $lignes) ⟵ CaisseTest::seuleLigne()
5. $this->assertSame([['260', []], ['320', ['origine' => 'caisse', 'nombre_lignes' => 1, 'nombre_articles' => 2, 'total_ttc' => 1000]],], $this->journalDesEvenements($magasin))
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_apres_la_cloture_un_appel_direct_a_encaisser_est_refuse_meme_pour_un_professionnel`

- **Ligne** : 1716
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client (professionnel)`, `Produit` ; aides : `ouvrirLaCaisseDUnMagasin()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 19:30:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CloturerCaisseAction::class)` ; `->handle(self::auteur(), $magasin, Calendrier::deParis()->aujourdhui())` ; `Livewire::test(Caisse::class)` ; `->fillForm([ 'client_id' => $professionnel->id, 'lignes' => [['produit_id' => $ecran->id, 'description' => $ecran->nom, 'quantite' => 1, 'prix_unitai…` ; `->call('encaisser')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ CaisseTest::ouvrirLaCaisseDUnMagasin() → TestCase::ouvrirUneSociete()
2. ->assertNotified('La journée du 09/10/2026 est clôturée : les ventes reprennent demain.')
3. $this->assertSame(0, Facture::query()->count())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_vente_a_un_professionnel_est_refusee_tant_que_l_identite_de_la_societe_est_incomplete`

- **Ligne** : 1743
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client (professionnel)`, `Client`, `Produit` ; aides : `ouvrirLaCaisseDUnMagasin()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(Caisse::class)` ; `->fillForm(['client_id' => $particulier->id])` ; `->fillForm([ 'client_id' => $professionnel->id, 'lignes' => [['produit_id' => $produit->id, 'description' => $produit->nom, 'quantite' => 1, 'prix_un…` ; `->call('encaisser')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ CaisseTest::ouvrirLaCaisseDUnMagasin() → TestCase::ouvrirUneSociete()
2. ->assertDontSee($refus, escape: true)
3. ->assertSee($refus, escape: true)
4. ->assertNotified('Pour émettre une facture à un professionnel, complétez d\'abord l\'identité de la société (Administration de la société > Identité) : capital social, immatriculation.')
5. $this->assertSame([0, 0], [Facture::query()->count(), Paiement::query()->count()])
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_choisir_un_client_preselectionne_son_mode_de_paiement_prefere`

- **Ligne** : 1771
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client` ; aides : `ouvrirLaCaisseDUnMagasin()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(Caisse::class)` ; `->fillForm(['client_id' => $carte->id])` ; `->fillForm(['client_id' => $sansPreference->id])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ CaisseTest::ouvrirLaCaisseDUnMagasin() → TestCase::ouvrirUneSociete()
2. $caisse ->assertFormSet(["parts.{$part}.mode" => ModePaiement::Especes->value])
3. ->assertFormSet(["parts.{$part}.mode" => ModePaiement::CarteBancaire->value])
4. ->assertFormSet(["parts.{$part}.mode" => ModePaiement::Especes->value])
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_caisse_s_ouvre_sur_le_mode_de_paiement_prefere_du_client_comptoir`

- **Ligne** : 1792
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `ouvrirLaCaisseDUnMagasin()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(Caisse::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ CaisseTest::ouvrirLaCaisseDUnMagasin() → TestCase::ouvrirUneSociete()
2. $caisse->assertFormSet(["parts.{$this->premierePart($caisse)}.mode" => ModePaiement::CarteBancaire->value])
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_bon_d_avoir_d_un_ticket_comptoir_regle_une_partie_de_la_vente_comptoir_suivante`

- **Ligne** : 1809
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Produit` ; aides : `ouvrirLaCaisseDUnMagasin()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(Caisse::class)` ; `->fillForm(['lignes' => [['produit_id' => $produit->id, 'description' => $produit->nom, 'quantite' => 1, 'prix_unitaire_ttc' => 20, 'taux_tva' => 20,…` ; `->set("data.parts.{$especes}.montant_recu", '10')` ; `->call('encaisser')` ; `app(VerificateurIntegrite::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (13) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ CaisseTest::ouvrirLaCaisseDUnMagasin() → TestCase::ouvrirUneSociete()
2. $caisse ->assertSee('12,00 €')
3. ->assertFormSet(["parts.{$especes}.montant" => '8.00'])
4. ->assertFormFieldExists("parts.{$especes}.montant_recu", fn (TextInput $champ): bool => $champ->getMinValue() === '8.00')
5. ->assertHasNoFormErrors()
6. ->assertNotified('Vente encaissée : ticket TK-MABOUT-2026-000002')
7. $this->assertSame([StatutFacture::Payee, 1200, 800, 0], [$ticket->statut, $ticket->montantCrediteParAvoirEnCentimes(), $ticket->montantPayeEnCentimes(), $ticket->montantRestantEnCentimes()])
8. $this->assertSame([[ModePaiement::Especes, '8.00']], $ticket->allocationsPaiement->map(fn ($allocation): array => [$allocation->paiement->mode_paiement, $allocation->montant_alloue])->all())
9. $this->assertSame(0, $bon->fresh()->creditEnCentimes())
10. $this->assertSame([['avoir_id' => $bon->id, 'numero' => 'AV-MABOUT-2026-000001', 'montant' => 1200]], $ticket->enregistrementDeVente()->firstOrFail()->contenuSigne()['donnees']['contexte']['credits_avoir'])
11. $this->assertSame([], app(VerificateurIntegrite::class)->verifier($magasin)->anomalies())
12. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
13. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_bon_d_avoir_deja_utilise_est_refuse`

- **Ligne** : 1837
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Produit` ; aides : `ouvrirLaCaisseDUnMagasin()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(Caisse::class)` ; `->call('encaisser')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ CaisseTest::ouvrirLaCaisseDUnMagasin() → TestCase::ouvrirUneSociete()
2. $caisse ->assertSee('Ce bon d\'avoir est introuvable ou déjà utilisé.')
3. ->assertHasFormErrors(["parts.{$part}.bon" => ['Ce bon d\'avoir est introuvable ou déjà utilisé.']])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_avoir_d_un_client_nomme_ne_vaut_pas_bon_d_avoir`

- **Ligne** : 1857
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client`, `Produit` ; aides : `ouvrirLaCaisseDUnMagasin()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(EnregistrerAvoirAction::class)` ; `->handle(self::auteur(), $martin, [['ligne_facture_id' => $vente->lignes->sole()->id, 'quantite' => 1]], 'Retour')` ; `Livewire::test(Caisse::class)` ; `->call('encaisser')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ CaisseTest::ouvrirLaCaisseDUnMagasin() → TestCase::ouvrirUneSociete()
2. $this->assertSame(1200, $martin->soldeCrediteurEnCentimes())
3. ->assertHasFormErrors(["parts.{$part}.bon" => ['Ce bon d\'avoir est introuvable ou déjà utilisé.']])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_bon_d_avoir_d_un_autre_magasin_est_introuvable`

- **Ligne** : 1873
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `ouvrirUneSociete()`, `ouvrirLaCaisseDUnMagasin()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `Livewire::test(Caisse::class)` ; `->call('encaisser')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ CaisseTest::ouvrirLaCaisseDUnMagasin() → TestCase::ouvrirUneSociete()
3. ->assertHasFormErrors(["parts.{$part}.bon" => ['Ce bon d\'avoir est introuvable ou déjà utilisé.']])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_retirer_le_bon_d_avoir_rend_tout_le_total_a_payer`

- **Ligne** : 1887
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Produit` ; aides : `ouvrirLaCaisseDUnMagasin()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(Caisse::class)` ; `->fillForm(['lignes' => [['produit_id' => $produit->id, 'description' => $produit->nom, 'quantite' => 1, 'prix_unitaire_ttc' => 20, 'taux_tva' => 20,…` ; `->callFormComponentAction('parts', 'delete', arguments: ['item' => $avoir])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ CaisseTest::ouvrirLaCaisseDUnMagasin() → TestCase::ouvrirUneSociete()
2. $caisse->assertFormSet(["parts.{$especes}.montant" => '8.00'])
3. $caisse ->assertFormSet(["parts.{$especes}.montant" => '20.00'])
4. ->assertFormFieldExists("parts.{$especes}.montant_recu", fn (TextInput $champ): bool => $champ->getMinValue() === '20.00')
5. $this->assertSame([$especes], array_keys($caisse->get('data.parts')))
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_bon_d_avoir_utilise_entre_temps_par_une_autre_caisse_est_refuse_a_l_encaissement`

- **Ligne** : 1910
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Produit` ; aides : `ouvrirLaCaisseDUnMagasin()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(Caisse::class)` ; `->fillForm(['lignes' => [['produit_id' => $produit->id, 'description' => $produit->nom, 'quantite' => 1, 'prix_unitaire_ttc' => 20, 'taux_tva' => 20,…` ; `->set("data.parts.{$part}.reference", null)` ; `->call('encaisser')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ CaisseTest::ouvrirLaCaisseDUnMagasin() → TestCase::ouvrirUneSociete()
2. ->assertSee('Ce bon d\'avoir est introuvable ou déjà utilisé.')
3. ->assertHasFormErrors(["parts.{$part}.bon" => ['Ce bon d\'avoir est introuvable ou déjà utilisé.']])
4. $this->assertSame([2, 2], [Facture::query()->count(), Paiement::query()->count()])
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_bon_d_avoir_regle_la_vente_d_un_client_nomme_apres_son_propre_credit`

- **Ligne** : 1938
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client`, `Produit` ; aides : `ouvrirLaCaisseDUnMagasin()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(EnregistrerAvoirAction::class)` ; `->handle(self::auteur(), $martin, [['ligne_facture_id' => $achatRendu->lignes->sole()->id, 'quantite' => 1]], 'Retour')` ; `Livewire::test(Caisse::class)` ; `->fillForm(['client_id' => $martin->id, 'lignes' => [['produit_id' => $produit->id, 'description' => $produit->nom, 'quantite' => 1, 'prix_unitaire_t…` ; `->call('encaisser')` ; `app(VerificateurIntegrite::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (14) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ CaisseTest::ouvrirLaCaisseDUnMagasin() → TestCase::ouvrirUneSociete()
2. $caisse ->assertSee('Avoir (crédit du client)')
3. ->assertSee('5,00 €')
4. ->assertFormSet(["parts.{$especes}.montant" => null])
5. ->assertHasNoFormErrors()
6. ->assertNotified(Notification::make()->title('Vente encaissée : ticket TK-MABOUT-2026-000003')->body('Réglée par 10,00 € du crédit d\'avoir AV-MABOUT-2026-000002 et 5,00 € du bon d\'avoir AV-MABOUT-2026-000001.')->success())
7. $this->assertSame([$martin->id, 'Mme Martin'], [(int) $ticket->client_id, $ticket->client_nom])
8. $this->assertSame([StatutFacture::Payee, 1500, 0, 0], [$ticket->statut, $ticket->montantCrediteParAvoirEnCentimes(), $ticket->montantPayeEnCentimes(), $ticket->montantRestantEnCentimes()])
9. $this->assertSame([700, 0], [$bon->fresh()->creditEnCentimes(), $martin->soldeCrediteurEnCentimes()])
10. $this->assertSame(2, Paiement::query()->count())
11. $this->assertSame([['avoir_id' => $avoirDeMartin->id, 'numero' => 'AV-MABOUT-2026-000002', 'montant' => 1000], ['avoir_id' => $bon->id, 'numero' => 'AV-MABOUT-2026-000001', 'montant' => 500]], $ticket->enregistrementDeVente()->firstOrFail()->contenuSigne()['donnees']['contexte']['credits_avoir'],)
12. $this->assertSame([], app(VerificateurIntegrite::class)->verifier($magasin)->anomalies())
13. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
14. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_changer_de_client_garde_le_bon_d_avoir_saisi`

- **Ligne** : 1976
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client` ; aides : `ouvrirLaCaisseDUnMagasin()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(Caisse::class)` ; `->fillForm(['client_id' => $martin->id])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ CaisseTest::ouvrirLaCaisseDUnMagasin() → TestCase::ouvrirUneSociete()
2. $caisse->assertFormSet(["parts.{$part}.mode" => Caisse::PART_AVOIR, "parts.{$part}.bon" => 'AV-MABOUT-2026-000001'])
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_caisse_propose_le_mode_avoir_et_demande_le_numero_du_bon`

- **Ligne** : 1994
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `ouvrirLaCaisseDUnMagasin()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(Caisse::class)` ; `->set("data.parts.{$part}.mode", Caisse::PART_AVOIR)` ; `->call('encaisser')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ CaisseTest::ouvrirLaCaisseDUnMagasin() → TestCase::ouvrirUneSociete()
2. $caisse->assertFormFieldExists("parts.{$part}.mode", fn (Select $champ): bool => $champ->getOptions() === ['especes' => 'Espèces', 'carte_bancaire' => 'Carte bancaire', 'cheque' => 'Chèque', 'virement' => 'Virement', 'avoir' => 'Avoir',])
3. $caisse ->assertFormFieldIsVisible("parts.{$part}.bon")
4. ->assertFormFieldIsHidden("parts.{$part}.montant")
5. ->assertFormFieldIsHidden("parts.{$part}.reference")
6. ->assertHasFormErrors(["parts.{$part}.bon" => 'required'])
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_ajouter_un_autre_mode_preremplit_ce_qui_reste`

- **Ligne** : 2023
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Produit` ; aides : `ouvrirLaCaisseDUnMagasin()`, `ajouterUnePart()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(Caisse::class)` ; `->fillForm(['lignes' => [['produit_id' => $produit->id, 'description' => $produit->nom, 'quantite' => 2, 'prix_unitaire_ttc' => 40, 'taux_tva' => 20,…` ; `->set("data.parts.{$especes}.montant", '50')` ; `->call('encaisser')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ CaisseTest::ouvrirLaCaisseDUnMagasin() → TestCase::ouvrirUneSociete()
2. $caisse->assertFormSet(["parts.{$especes}.montant" => '80.00'])
3. $caisse->assertSee('Il reste 30,00 € à répartir.')
4. $caisse ->assertFormSet(["parts.{$carte}.mode" => ModePaiement::CarteBancaire->value, "parts.{$carte}.montant" => '30.00', "parts.{$especes}.montant" => '50'])
5. ->assertDontSee('à répartir')
6. ->assertHasNoFormErrors()
7. $this->assertSame([[ModePaiement::Especes, '50.00'], [ModePaiement::CarteBancaire, '30.00']], $ticket->allocationsPaiement()->with('paiement')->orderBy('id')->get()->map(fn ($allocation): array => [$allocation->paiement->mode_paiement, $allocation->montant_alloue])->all(),)
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_ce_qu_il_reste_a_repartir_ne_s_affiche_qu_une_fois_avant_comme_apres_le_clic`

- **Ligne** : 2054
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Produit` ; aides : `ouvrirLaCaisseDUnMagasin()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(Caisse::class)` ; `->fillForm(['lignes' => [$ligne]])` ; `->set("data.parts.{$especes}.montant", '50')` ; `->call('encaisser')` ; `->fillForm(['lignes' => [[...$ligne, 'quantite' => 3]]])` ; `->set("data.parts.{$especes}.montant", '120')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (11) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ CaisseTest::ouvrirLaCaisseDUnMagasin() → TestCase::ouvrirUneSociete()
2. $this->assertSame(1, substr_count($caisse->html(), 'Il reste 30,00 € à répartir.'))
3. ->assertHasFormErrors(['parts'])
4. $this->assertSame(1, substr_count($caisse->html(), 'Il reste 30,00 € à répartir.'))
5. $this->assertSame(0, substr_count($caisse->html(), 'Il reste 30,00 € à répartir.'))
6. $this->assertSame(1, substr_count($caisse->html(), 'Il reste 70,00 € à répartir.'))
7. $this->assertSame(0, substr_count($caisse->html(), 'à répartir'))
8. ->assertHasNoFormErrors()
9. $this->assertSame(1, Facture::query()->count())
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_refus_d_un_bon_d_avoir_s_efface_quand_le_panier_le_rend_faux`

- **Ligne** : 2086
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Produit` ; aides : `ouvrirLaCaisseDUnMagasin()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(Caisse::class)` ; `->fillForm(['lignes' => [$ligne]])` ; `->call('encaisser')` ; `->fillForm(['lignes' => [[...$ligne, 'quantite' => 2]]])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (11) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ CaisseTest::ouvrirLaCaisseDUnMagasin() → TestCase::ouvrirUneSociete()
2. ->assertHasFormErrors(["parts.{$partDuSecond}.bon"])
3. $this->assertSame([$refus], $caisse->errors()->get("data.parts.{$partDuSecond}.bon"))
4. $this->assertSame(1, substr_count($caisse->html(), e($refus)))
5. $this->assertSame(0, substr_count($caisse->html(), 'n&#039;a plus rien à régler'))
6. $caisse->assertHasNoFormErrors()
7. ->assertHasNoFormErrors()
8. $this->assertSame([StatutFacture::Payee, 2400], [$ticket->statut, $ticket->montantCrediteParAvoirEnCentimes()])
9. $this->assertSame([0, 0], [$premier->fresh()->creditEnCentimes(), $second->fresh()->creditEnCentimes()])
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_prelevement_n_est_pas_propose_a_la_caisse`

- **Ligne** : 2116
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Produit` ; aides : `ouvrirLaCaisseDUnMagasin()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(Caisse::class)` ; `->fillForm(['lignes' => [['produit_id' => $produit->id, 'description' => $produit->nom, 'quantite' => 1, 'prix_unitaire_ttc' => 40, 'taux_tva' => 20,…` ; `->set("data.parts.{$part}.mode", ModePaiement::Prelevement->value)` ; `->call('encaisser')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ CaisseTest::ouvrirLaCaisseDUnMagasin() → TestCase::ouvrirUneSociete()
2. $caisse->assertFormFieldExists("parts.{$part}.mode", fn (Select $champ): bool => ! array_key_exists(ModePaiement::Prelevement->value, $champ->getOptions()))
3. ->assertHasFormErrors(["parts.{$part}.mode" => 'in'])
4. $this->assertSame([0, 0], [Facture::query()->count(), Paiement::query()->count()])
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_bouton_retour_d_un_ticket_ouvre_la_recherche_par_numero`

- **Ligne** : 2147
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `ouvrirLaCaisseDUnMagasin()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(Caisse::class)` ; `Livewire::test(CreateAvoir::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ CaisseTest::ouvrirLaCaisseDUnMagasin() → TestCase::ouvrirUneSociete()
2. $caisse->assertActionHasUrl('retourDUnTicket', AvoirResource::getUrl('create'))
3. ->assertFormFieldExists('recherche', fn (TextInput $champ): bool => $champ->getLabel() === 'N° du ticket ou de la facture')
4. ->assertFormFieldDoesNotExist('client_id')
5. ->assertActionHidden('retourDUnTicket')
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_bouton_retour_d_un_ticket_n_apparait_qu_a_qui_peut_ouvrir_la_recherche_et_y_trouver_ses_tickets`

- **Ligne** : 2168
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `ouvrirLaCaisseDUnMagasin()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(Caisse::class)` ; `$this->get(AvoirResource::getUrl('create'))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ CaisseTest::ouvrirLaCaisseDUnMagasin() → TestCase::ouvrirUneSociete()
2. ->assertActionHidden('retourDUnTicket')
3. ->assertForbidden()
4. ->assertActionHidden('retourDUnTicket')
5. ->assertActionVisible('retourDUnTicket')
6. ->assertOk()
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
