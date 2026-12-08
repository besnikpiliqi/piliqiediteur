# `tests/Feature/Facturation/RemisesEtPrixTest.php`

- **Sort du fichier** : adapter
- **Module** : 6 (15)
- **Objet** : Ventes, factures, avoirs, paiements, caisse et clôtures.
- **Tests** : 15 ; **assertions** (développées dans les aides) : 109 ; sorts : adapter 15

## `test_un_vendeur_n_accorde_aucune_remise_meme_par_requete_forgee`

- **Ligne** : 64
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client` ; aides : `ouvrirUneSociete()`, `membre()`, `produit()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($vendeur)`.
- **Geste** : `app(CreerFactureAction::class)` ; `->handle($vendeur, Client::factory()->create(), [['produit_id' => $cable->id, 'quantite' => 1, 'remise_pourcentage' => 10]])` ; `Livewire::test(CreateFacture::class)` ; `->fillForm([ 'client_id' => Client::factory()->create()->id, 'lignes' => [['produit_id' => $cable->id, 'quantite' => 1, 'prix_unitaire_ttc' => '12.00…` ; `->call('create')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => app(CreerFactureAction::class)->handle($vendeur, Client::factory()->create(), [['produit_id' => $cable->id, 'quantite' => 1, 'remise_pourcentage' => 10]]), AuthorizationException::class, 'Accorder une remise de 10 % sur « Câble USB » '.DerogationsDePrix::AUTORISATION.'.',)
3. $this->assertSame(0, Facture::query()->count())
4. ->assertFormFieldIsDisabled('lignes.0.remise_pourcentage')
5. ->assertFormFieldIsDisabled('lignes.0.prix_unitaire_ttc')
6. ->assertNotified('Accorder une remise de 25 % sur « Câble USB » '.DerogationsDePrix::AUTORISATION.'.')
7. $this->assertSame(0, Facture::query()->count())
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_responsable_accorde_une_remise`

- **Ligne** : 91
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client` ; aides : `ouvrirUneSociete()`, `responsable()`, `produit()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerFactureAction::class)` ; `->handle($responsable, Client::factory()->create(), [['produit_id' => $cable->id, 'quantite' => 1, 'remise_pourcentage' => 10]])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame(['10.00', '10.80'], [$facture->lignes->sole()->remise_pourcentage, $facture->total_ttc])
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_seul_un_membre_autorise_vend_un_produit_a_un_autre_prix_que_celui_de_sa_fiche`

- **Ligne** : 108
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client` ; aides : `ouvrirUneSociete()`, `membre()`, `produit()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerFactureAction::class)` ; `->handle($vendeur, Client::factory()->create(), [['produit_id' => $cable->id, 'quantite' => 1]])` ; `->handle($vendeur, Client::factory()->create(), [['produit_id' => $cable->id, 'quantite' => 1, 'prix_unitaire_ttc' => '9.00']])` ; `->handle($this->responsableDeTest($magasin), Client::factory()->create(), [['produit_id' => $cable->id, 'quantite' => 1, 'prix_unitaire_ttc' => '9.00…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => app(CreerFactureAction::class)->handle($vendeur, Client::factory()->create(), [['produit_id' => $cable->id, 'quantite' => 1, 'prix_unitaire_ttc' => '9.00']]), AuthorizationException::class, 'Vendre « Câble USB » à 9,00 € au lieu de 12,00 €, le prix de sa fiche, '.DerogationsDePrix::AUTORISATION.'.',)
3. $this->assertSame(['12.00', '9.00'], [$auPrixDeLaFiche->total_ttc, $auPrixDuResponsable->total_ttc])
4. $this->assertSame(2, Facture::query()->count())
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_vendeur_vend_un_service_a_son_prix_de_reference_sans_pouvoir_le_changer`

- **Ligne** : 126
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Service (auPrixDe)`, `Client` ; aides : `ouvrirUneSociete()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerFactureAction::class)` ; `->handle($vendeur, Client::factory()->create(), [['service_id' => $pose->id, 'quantite' => 1]])` ; `->handle($vendeur, Client::factory()->create(), [['service_id' => $pose->id, 'quantite' => 1, 'prix_unitaire_ttc' => '25.00', 'taux_tva' => '20']])` ; `->handle($vendeur, Client::factory()->create(), [['service_id' => $pose->id, 'quantite' => 1, 'prix_unitaire_ttc' => '30.00', 'taux_tva' => '10']])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame(['30.00', '20.00'], [$facture->lignes->sole()->prix_unitaire_ttc, $facture->lignes->sole()->taux_tva])
3. $this->assertThrows(fn () => app(CreerFactureAction::class)->handle($vendeur, Client::factory()->create(), [['service_id' => $pose->id, 'quantite' => 1, 'prix_unitaire_ttc' => '25.00', 'taux_tva' => '20']]), AuthorizationException::class, 'Vendre « Pose de verre trempé » à 25,00 € au lieu de 30,00 €, son prix de référence, '.DerogationsDePrix::AUTORISATION.'.',)
4. $this->assertThrows(fn () => app(CreerFactureAction::class)->handle($vendeur, Client::factory()->create(), [['service_id' => $pose->id, 'quantite' => 1, 'prix_unitaire_ttc' => '30.00', 'taux_tva' => '10']]), AuthorizationException::class, 'Vendre « Pose de verre trempé » à 10 % de TVA au lieu de 20 %, le taux de son prix de référence, '.DerogationsDePrix::AUTORISATION.'.',)
5. $this->assertSame(1, Facture::query()->count())
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_service_sans_prix_de_reference_ne_se_vend_pas_par_un_vendeur`

- **Ligne** : 148
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Service (auPrixDe)`, `Service`, `Client` ; aides : `ouvrirUneSociete()`, `membre()`, `responsable()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($vendeur)`.
- **Geste** : `app(CreerFactureAction::class)` ; `->handle($vendeur, Client::factory()->create(), [['service_id' => $reparation->id, 'quantite' => 1]])` ; `->handle($vendeur, Client::factory()->create(), [['service_id' => $reparation->id, 'quantite' => 1, 'prix_unitaire_ttc' => '40.00', 'taux_tva' => '20…` ; `Livewire::test(Caisse::class)` ; `->handle($this->responsable($magasin), Client::factory()->create(), [['service_id' => $reparation->id, 'quantite' => 1, 'prix_unitaire_ttc' => '40.00…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => app(CreerFactureAction::class)->handle($vendeur, Client::factory()->create(), [['service_id' => $reparation->id, 'quantite' => 1]]), InvalidArgumentException::class, 'Le prix du service « Réparation » n\'est pas fixé : demandez à un responsable.',)
3. $this->assertThrows(fn () => app(CreerFactureAction::class)->handle($vendeur, Client::factory()->create(), [['service_id' => $reparation->id, 'quantite' => 1, 'prix_unitaire_ttc' => '40.00', 'taux_tva' => '20']]), AuthorizationException::class, 'Le prix du service « Réparation » n\'est pas fixé : demandez à un responsable.',)
4. $this->assertSame(0, Facture::query()->count())
5. ->assertSee('Diagnostic')
6. ->assertDontSee('Réparation')
7. $this->assertSame('40.00', $facture->total_ttc)
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_seul_un_membre_autorise_fixe_le_prix_de_reference_d_un_service`

- **Ligne** : 184
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Service` ; aides : `ouvrirUneSociete()`, `membre()`, `responsable()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($catalogue)` ; `$this->actingAs($responsable)`.
- **Geste** : `Livewire::test(ManageServices::class)` ; `->mountTableAction('edit', $diagnostic)` ; `app(TrouverOuCreerServiceAction::class)` ; `->handle($catalogue, 'Pose de verre trempé', '25.00', '20')` ; `->callTableAction('edit', $diagnostic, ['prix_ttc' => '50.00', 'taux_tva' => '20'])` ; `->handle($responsable, 'Pose de verre trempé', '25.00', '20')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertTableActionDataSet(['prix_ttc' => null])
3. $this->assertSame(['Diagnostic complet', null, null], [$diagnostic->fresh()->nom, $diagnostic->fresh()->prix_ttc, $diagnostic->fresh()->taux_tva])
4. $this->assertThrows(fn () => app(TrouverOuCreerServiceAction::class)->handle($catalogue, 'Pose de verre trempé', '25.00', '20'), AuthorizationException::class, LecteurDesDroits::REFUS)
5. $this->assertSame(0, Service::query()->where('nom', 'Pose de verre trempé')->count())
6. $this->assertSame(['50.00', '20.00'], [$diagnostic->fresh()->prix_ttc, $diagnostic->fresh()->taux_tva])
7. $this->assertSame(['25.00', '20.00'], [$pose->prix_ttc, $pose->taux_tva])
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_convertir_un_devis_remise_par_un_responsable_reste_permis_au_vendeur`

- **Ligne** : 216
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client` ; aides : `ouvrirUneSociete()`, `responsable()`, `membre()`, `produit()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerDevisAction::class)` ; `->handle($responsable, Client::factory()->create(), [['produit_id' => $cable->id, 'quantite' => 2, 'remise_pourcentage' => 10]])` ; `app(AccepterDevisAction::class)` ; `->handle($responsable, app(EmettreDevisAction::class)->handle($responsable, $devis))` ; `app(EmettreDevisAction::class)` ; `->handle($responsable, $devis)` ; `app(EmettreFactureAction::class)` ; `->handle($vendeur, app(CreerFactureDepuisDevisAction::class)->handle($vendeur, $devis->fresh()))` ….
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame([StatutFacture::Emise, '10.00', '21.60'], [$facture->statut, $facture->lignes->sole()->remise_pourcentage, $facture->total_ttc])
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_modifier_une_autre_ligne_d_un_brouillon_garde_la_remise_accordee`

- **Ligne** : 230
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client` ; aides : `ouvrirUneSociete()`, `responsable()`, `membre()`, `produit()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerFactureAction::class)` ; `->handle($responsable, $client, [ ['produit_id' => $cable->id, 'quantite' => 1, 'remise_pourcentage' => 10], ['produit_id' => $chargeur->id, 'quantit…` ; `app(ModifierFactureAction::class)` ; `->handle($vendeur, $brouillon, $client, [ ...$this->lignesTellesQuelles($brouillon, 0), ['produit_id' => $chargeur->id, 'quantite' => 3], ])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame([['10.00', 1], ['0.00', 3]], $modifie->lignes->sortBy('ordre')->map(fn (LigneFacture $ligne): array => [$ligne->remise_pourcentage, $ligne->quantite])->values()->all())
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_chaque_ligne_derogatoire_deja_enregistree_ne_couvre_qu_une_ligne`

- **Ligne** : 258
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `ouvrirUneSociete()`, `produit()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame([1 => $demande('10')], $derogations->introduites([$remisee], [$remisee, $remisee], $contexte))
3. $this->assertSame([], $derogations->introduites([$remisee, $remisee], [$remisee, $remisee], $contexte))
4. $this->assertSame([1 => $demande('12,5')], $derogations->introduites([$remisee], [$remisee, $autreRemise], $contexte))
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_changer_le_produit_ou_la_quantite_d_une_ligne_remisee_exige_l_autorisation`

- **Ligne** : 273
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client` ; aides : `ouvrirUneSociete()`, `responsable()`, `membre()`, `produit()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerFactureAction::class)` ; `->handle($responsable, $client, [['produit_id' => $cable->id, 'quantite' => 1, 'remise_pourcentage' => 10]])` ; `app(CreerDevisAction::class)` ; `app(ModifierFactureAction::class)` ; `->handle($vendeur, $brouillon, $client, [['produit_id' => $cable->id, 'quantite' => 2, 'remise_pourcentage' => 10]])` ; `->handle($vendeur, $brouillon, $client, [['produit_id' => $chargeur->id, 'quantite' => 1, 'remise_pourcentage' => 10]])` ; `app(ModifierDevisAction::class)` ; `->handle($vendeur, $devis, $client, [['produit_id' => $cable->id, 'quantite' => 5, 'remise_pourcentage' => 10]])` ….
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => app(ModifierFactureAction::class)->handle($vendeur, $brouillon, $client, [['produit_id' => $cable->id, 'quantite' => 2, 'remise_pourcentage' => 10]]), AuthorizationException::class)
3. $this->assertThrows(fn () => app(ModifierFactureAction::class)->handle($vendeur, $brouillon, $client, [['produit_id' => $chargeur->id, 'quantite' => 1, 'remise_pourcentage' => 10]]), AuthorizationException::class)
4. $this->assertThrows(fn () => app(ModifierDevisAction::class)->handle($vendeur, $devis, $client, [['produit_id' => $cable->id, 'quantite' => 5, 'remise_pourcentage' => 10]]), AuthorizationException::class)
5. $this->assertSame([[(int) $cable->id, 1, '10.00']], $brouillon->fresh()->lignes->map(fn (LigneFacture $ligne): array => [(int) $ligne->produit_id, $ligne->quantite, $ligne->remise_pourcentage])->all())
6. $this->assertSame(5, app(ModifierDevisAction::class)->handle($responsable, $devis, $client, [['produit_id' => $cable->id, 'quantite' => 5, 'remise_pourcentage' => 10]])->lignes->sole()->quantite)
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_proprietaire_et_le_responsable_ont_toujours_remises_et_prix_le_modele_de_l_administrateur_la_precoche_et_aucun_autre_modele`

- **Ligne** : 298
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()`, `responsable()`, `administrateur()`, `membre()`, `collaborateurDuCabinetLie()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ReglerLesAutorisationsDuCabinetAction::class)` ; `->handle($this->proprietaireDe($magasin), $lien, [PermissionRegistry::VENTE_REMISES_ET_PRIX])` ; `DB::table('autorisations_cabinet')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (17) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertTrue($this->proprietaireDe($magasin)->can(PermissionRegistry::VENTE_REMISES_ET_PRIX))
3. $this->assertTrue($this->responsable($magasin)->can(PermissionRegistry::VENTE_REMISES_ET_PRIX))
4. $this->assertTrue($this->administrateur($magasin)->can(PermissionRegistry::VENTE_REMISES_ET_PRIX))
5. $this->assertContains(PermissionRegistry::VENTE_REMISES_ET_PRIX, PermissionRegistry::modeleDeLAdministrateur(TypeDActivite::Commerce))
6. $this->assertNotContains(PermissionRegistry::VENTE_REMISES_ET_PRIX, RoleMagasin::Vendeur->permissionsParDefaut(TypeDActivite::Commerce))
7. $this->assertNotContains(PermissionRegistry::VENTE_REMISES_ET_PRIX, RoleMagasin::Observateur->permissionsParDefaut(TypeDActivite::Commerce))
8. $this->assertFalse($this->membre($magasin, RoleMagasin::Vendeur)->can(PermissionRegistry::VENTE_REMISES_ET_PRIX))
9. $this->assertFalse($this->membre($magasin, RoleMagasin::Observateur)->can(PermissionRegistry::VENTE_REMISES_ET_PRIX))
10. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet()
11. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
12. $this->assertFalse($collaborateur->can(PermissionRegistry::VENTE_REMISES_ET_PRIX))
13. $this->assertThrows(fn () => app(ReglerLesAutorisationsDuCabinetAction::class)->handle($this->proprietaireDe($magasin), $lien, [PermissionRegistry::VENTE_REMISES_ET_PRIX]), InvalidArgumentException::class)
14. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('autorisations_cabinet')->insert(['societe_id' => $magasin->societe_id, 'lien_id' => $lien->id, 'autorisation' => PermissionRegistry::VENTE_REMISES_ET_PRIX])), QueryException::class, GardesDesCabinets::AUTORISATIONS)
15. $this->assertFalse($collaborateur->fresh()->can(PermissionRegistry::VENTE_REMISES_ET_PRIX))
16. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
17. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_vendeur_a_qui_le_responsable_coche_remises_et_prix_accorde_une_remise`

- **Ligne** : 319
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client` ; aides : `ouvrirUneSociete()`, `responsable()`, `membre()`, `produit()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ModifierMembreAction::class)` ; `->handle($responsable, $vendeur, RoleMagasin::Vendeur, [...RoleMagasin::Vendeur->permissionsParDefaut(TypeDActivite::Commerce), PermissionRegistry::V…` ; `app(TenantContext::class)` ; `->set(Magasin::query()->findOrFail($magasin->id))` ; `app(CreerFactureAction::class)` ; `->handle($vendeur, Client::factory()->create(), [['produit_id' => $cable->id, 'quantite' => 1, 'remise_pourcentage' => 10]])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame('10.80', $facture->total_ttc)
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_vendeur_encaisse_aux_nouveaux_prix_du_catalogue_la_vente_reprise_apres_leur_changement`

- **Ligne** : 339
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Service (auPrixDe)` ; aides : `ouvrirUneSociete()`, `membre()`, `produit()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($vendeur)`.
- **Geste** : `Livewire::test(Caisse::class)` ; `->fillForm(['lignes' => [ ['produit_id' => $cable->id, 'quantite' => 1], ['service_id' => $pose->id, 'description' => 'Pose de verre trempé', 'quanti…` ; `->call('encaisser')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertHasNoFormErrors()
3. $this->assertSame([['Câble USB', '15.00', '20.00'], ['Pose de verre trempé', '35.00', '10.00']], $facture->lignes->sortBy('ordre')->map(fn (LigneFacture $ligne): array => [$ligne->description, $ligne->prix_unitaire_ttc, $ligne->taux_tva])->values()->all())
4. $this->assertSame([StatutFacture::Payee, '50.00'], [$facture->statut, $facture->total_ttc])
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_vendeur_rouvre_un_brouillon_sans_perdre_les_prix_accordes_et_vend_au_prix_du_jour_la_ligne_dont_il_change_la_quantite`

- **Ligne** : 367
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client` ; aides : `ouvrirUneSociete()`, `responsable()`, `membre()`, `produit()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($vendeur)`.
- **Geste** : `app(CreerFactureAction::class)` ; `->handle($responsable, Client::factory()->create(), [ ['produit_id' => $cable->id, 'quantite' => 1], ['produit_id' => $chargeur->id, 'quantite' => 1,…` ; `Livewire::test(EditFacture::class, ['record' => $brouillon->getRouteKey()])` ; `->set("data.lignes.{$ligneDuCable}.quantite", 2)` ; `->call('save')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $page->assertSet("data.lignes.{$ligneDuCable}.prix_unitaire_ttc", '12.00')
3. ->assertSet("data.lignes.{$ligneDuChargeur}.prix_unitaire_ttc", '18.00')
4. ->assertSet("data.lignes.{$ligneDuCable}.prix_unitaire_ttc", '15.00')
5. ->assertHasNoFormErrors()
6. $this->assertSame([[2, '15.00', '0.00'], [1, '18.00', '10.00']], $brouillon->fresh()->lignes->sortBy('ordre')->map(fn (LigneFacture $ligne): array => [$ligne->quantite, $ligne->prix_unitaire_ttc, $ligne->remise_pourcentage])->values()->all())
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_vendeur_lit_pourquoi_le_prix_la_remise_et_le_taux_d_un_service_sont_verrouilles`

- **Ligne** : 398
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Service (auPrixDe)` ; aides : `ouvrirUneSociete()`, `produit()`, `membre()`, `responsable()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($this->membre($magasin, RoleMagasin::Vendeur))` ; `$this->actingAs($this->responsable($magasin))`.
- **Geste** : `Livewire::test(CreateFacture::class)` ; `->fillForm($lignes)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertSee('Prix de la fiche du produit. Un autre prix '.DerogationsDePrix::AUTORISATION.' : demandez à un responsable.')
3. ->assertSee('Prix de référence du service. Un autre prix '.DerogationsDePrix::AUTORISATION.' : demandez à un responsable.')
4. ->assertSee('Taux du prix de référence du service. Un autre taux '.DerogationsDePrix::AUTORISATION.' : demandez à un responsable.')
5. ->assertSee('Une remise '.DerogationsDePrix::AUTORISATION.' : demandez à un responsable.')
6. ->assertDontSee(DerogationsDePrix::AUTORISATION)
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
