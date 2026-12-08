# `tests/Feature/Filament/EReportingResourceTest.php`

- **Sort du fichier** : adapter
- **Module** : 9 (5)
- **Objet** : Écran de l'e-reporting.
- **Tests** : 5 ; **assertions** (développées dans les aides) : 37 ; sorts : adapter 5

## `test_la_liste_montre_chaque_journee_ayant_des_operations_avec_son_apercu`

- **Ligne** : 70
- **Sort** : adapter
- **Module** : 9
- **Clé** : à reprendre par le module 9
- **Données de départ** : fabriques : `Produit`, `Service` ; aides : `ouvrirLeMagasin()` ; horloge : `$this->travelTo(self::aParis('2026-10-05 09:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(ListEReporting::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ EReportingResourceTest::ouvrirLeMagasin() → TestCase::ouvrirUneSociete()
2. $liste->assertCanSeeTableRecords([$duSept, $duCinq], inOrder: true)
3. ->assertCanNotSeeTableRecords([$duSix])
4. ->assertSee('Livraisons de biens, 20 % : 10,00 € HT, 2,00 € de TVA')
5. ->assertSee('Prestations de services, 20 % : 50,00 € HT, 10,00 € de TVA')
6. ->assertSee('Prestations de services encaissées le 07/10/2026 à 20 % : 60,00 €')
7. ->assertDontSee('à confirmer')
8. ->assertSee('Non transmis : plateforme pas encore raccordée (étape 2).')
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_reglement_partiel_s_affiche_reparti_entre_les_taux`

- **Ligne** : 95
- **Sort** : adapter
- **Module** : 9
- **Clé** : à reprendre par le module 9
- **Données de départ** : fabriques : `Client`, `Produit`, `Service` ; aides : `ouvrirLeMagasin()`, `responsableDeTest()` ; horloge : `$this->travelTo(self::aParis('2026-10-05 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-05 19:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(EmettreFactureAction::class)` ; `->handle($responsable, app(CreerFactureAction::class)->handle($responsable, $client, [ ['produit_id' => Produit::factory()->create(['prix_vente_ttc' …` ; `app(CreerFactureAction::class)` ; `->handle($responsable, $client, [ ['produit_id' => Produit::factory()->create(['prix_vente_ttc' => 10.55, 'taux_tva' => 5.5, 'suivi_stock' => false])…` ; `app(EnregistrerPaiementAction::class)` ; `->handle($responsable, $client, ['mode_paiement' => ModePaiement::Especes->value, 'montant' => 30, 'recu_le' => '2026-10-05'], [['facture_id' => $mix…` ; `app(CloturerCaisseAction::class)` ; `->handle(self::auteur(), $magasin, '2026-10-05')` ….
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ EReportingResourceTest::ouvrirLeMagasin() → TestCase::ouvrirUneSociete()
2. ->assertSeeInOrder(['Encaissements des prestations de services', '05/10/2026', '20 %', '25,51 €'])
3. ->assertDontSee('Encaissements à répartir')
4. ->assertDontSee('à répartir')
5. ->assertSee('Prestations de services encaissées le 05/10/2026 à 20 % : 25,51 €')
6. ->assertDontSee('Encaissement à répartir')
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_fiche_d_une_journee_montre_son_apercu`

- **Ligne** : 121
- **Sort** : adapter
- **Module** : 9
- **Clé** : à reprendre par le module 9
- **Données de départ** : fabriques : `Produit` ; aides : `ouvrirLeMagasin()` ; horloge : `$this->travelTo(self::aParis('2026-10-05 09:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(ViewEReporting::class, ['record' => $cloture->getRouteKey()])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ EReportingResourceTest::ouvrirLeMagasin() → TestCase::ouvrirUneSociete()
2. $fiche->assertSee('E-reporting du 05/10/2026')
3. ->assertSee($cloture->numero)
4. ->assertSeeInOrder(['Aperçu de l\'e-reporting (non transmis)', 'Livraisons de biens', '20 %', '10,00 €', '2,00 €', 'Égal au net des ventes aux particuliers de la clôture.'])
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_numero_de_la_cloture_ne_mene_a_sa_fiche_que_pour_qui_peut_l_ouvrir`

- **Ligne** : 141
- **Sort** : adapter
- **Module** : 9
- **Clé** : à reprendre par le module 9
- **Données de départ** : fabriques : `Produit` ; aides : `ouvrirLeMagasin()`, `membre()` ; horloge : `$this->travelTo(self::aParis('2026-10-05 09:00:00'))` ; comptes : `$this->actingAs($this->membre($magasin, RoleMagasin::Observateur, [PermissionRegistry::CLOTURE_CAIS…`.
- **Geste** : `Livewire::test(ViewEReporting::class, ['record' => $cloture->getRouteKey()])` ; `Livewire::test(ViewClotureCaisse::class, ['record' => $cloture->getRouteKey()])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ EReportingResourceTest::ouvrirLeMagasin() → TestCase::ouvrirUneSociete()
2. ->assertSee($cloture->numero)
3. ->assertDontSee($ficheDeLaCloture)
4. ->assertForbidden()
5. ->assertSee($ficheDeLaCloture)
6. ->assertOk()
7. ->assertSee($cloture->numero)
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_vendeur_qui_ne_voit_que_ses_clotures_n_a_pas_la_page`

- **Ligne** : 165
- **Sort** : adapter
- **Module** : 9
- **Clé** : à reprendre par le module 9
- **Données de départ** : aides : `ouvrirUneSociete()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($vendeur)`.
- **Geste** : `$this->get(EReportingResource::getUrl('index'))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $reponse->assertForbidden()
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
