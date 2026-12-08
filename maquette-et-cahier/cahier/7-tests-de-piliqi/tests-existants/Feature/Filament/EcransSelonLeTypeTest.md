# `tests/Feature/Filament/EcransSelonLeTypeTest.php`

- **Sort du fichier** : adapter
- **Module** : 1 (7)
- **Objet** : Écrans du socle : établissement, équipe, notifications, panneaux.
- **Tests** : 7 ; **assertions** (développées dans les aides) : 52 ; sorts : adapter 7

## `test_sans_articles_la_navigation_n_a_ni_produits_ni_achats_ni_fournisseurs_ni_inventaire_ni_prix_de_vente`

- **Ligne** : 79
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/CocherLesActivitesTest` · `test_objets_d_occasion_sans_revente_d_articles`
- **Données de départ** : préparation : DataProvider ; aides : `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->get(Dashboard::getUrl(panel: 'app', tenant: $magasin))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertOk()
3. $page->assertSee($adresse, false)
4. $page->assertDontSee($adresse, false)
5. $page->assertSee(ServiceResource::getUrl('index', panel: 'app', tenant: $magasin), false)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_sans_articles_les_adresses_des_ecrans_d_articles_repondent_403`

- **Ligne** : 96
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/CocherLesActivitesTest` · `test_objets_d_occasion_sans_revente_d_articles`
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->get($adresse)` ; `$this->get(ServiceResource::getUrl('index', panel: 'app', tenant: $services))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertForbidden()
3. ->assertOk()
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_sans_articles_les_apercus_de_stock_n_apparaissent_pas`

- **Ligne** : 114
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/CocherLesActivitesTest` · `test_objets_d_occasion_sans_revente_d_articles`
- **Données de départ** : fabriques : `Produit` ; aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame([false, false, false], [$proprietaireDesServices->can(PermissionRegistry::PRODUIT_VIEW), self::aLaChose($proprietaireDesServices, $services, 'stock_negatif'), ValeurStockApercu::canView()])
3. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
4. $this->assertSame([true, true, true], [$proprietaireDuCommerce->can(PermissionRegistry::PRODUIT_VIEW), self::aLaChose($proprietaireDuCommerce, $commerce, 'stock_negatif'), ValeurStockApercu::canView()])
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_sans_articles_la_caisse_les_devis_et_les_factures_n_ajoutent_que_des_services`

- **Ligne** : 148
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/CocherLesActivitesTest` · `test_aucune_activite_permise`
- **Données de départ** : fabriques : `Service (auPrixDe)` ; aides : `ouvrirUneSociete()`, `responsable()` ; horloge : `$this->travelTo(self::aParis('2026-11-16 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(Caisse::class)` ; `Livewire::test($page)` ; `Livewire::test(SelecteurDeProduits::class)` ; `app(CloturerCaisseAction::class)` ; `->handle($responsable, $services, '2026-11-16')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
  - A10 : le texte vérifié devient le message du catalogue de la maquette, celui de l'entrée du cahier (`messages-fr.json`).
- **Assertions** (11) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertSeeText(['Services', 'Ajouter un service'])
3. ->assertDontSeeText(['Produits et services', 'Ajouter un produit', 'Scanner ou taper une référence'])
4. ->assertSeeText('Ajouter un service')
5. ->assertDontSeeText(['Ajouter un produit', 'Scanner ou taper une référence'])
6. ->assertSet('data.lignes', [])
7. ->assertForbidden()
8. $this->assertSame(['144.00', 'payee'], [$ticket->total_ttc, $ticket->statut->value])
9. $this->assertSame([1, '120.00', '24.00', '144.00'], [$cloture->nombre_ventes, $cloture->total_ht, $cloture->total_tva, $cloture->total_ttc])
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_sans_articles_seules_les_natures_sans_biens_sont_proposees_et_acceptees_au_brouillon`

- **Ligne** : 180
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/CocherLesActivitesTest` · `test_objets_d_occasion_sans_revente_d_articles`
- **Données de départ** : fabriques : `Service (auPrixDe)`, `Client`, `Client (professionnel)` ; aides : `ouvrirUneSociete()`, `responsable()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerFactureAction::class)` ; `->handle($responsable, $professionnel, [['service_id' => $conseil->id, 'quantite' => 1]], ['nature_operation' => $nature])` ; `app(CreerDevisAction::class)` ; `->handle($responsable, $professionnel, [['service_id' => $conseil->id, 'quantite' => 1]], ['nature_operation' => NatureOperation::PrestationHorsUe])` ; `Livewire::test(CreateFacture::class)` ; `->fillForm(['client_id' => $particulier->id])` ; `->fillForm(['client_id' => $professionnel->id])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame([NatureOperation::VenteEnFrance], NatureOperation::proposees(false, false, TypeDActivite::Services))
3. $this->assertSame([NatureOperation::VenteEnFrance, NatureOperation::PrestationUeAutoliquidation, NatureOperation::PrestationHorsUe], NatureOperation::proposees(true, false, TypeDActivite::Services))
4. $this->assertSame(NatureOperation::cases(), NatureOperation::proposees(true, false, TypeDActivite::Commerce))
5. $this->assertThrows(fn () => app(CreerFactureAction::class)->handle($responsable, $professionnel, [['service_id' => $conseil->id, 'quantite' => 1]], ['nature_operation' => $nature]), LogicException::class, "Impossible d'enregistrer en « {$nature->getLabel()} » : votre société, inscrite comme « Services, sans vente d'articles », ne vend pas de biens. Choisissez une autre nature.",)
6. $this->assertSame(NatureOperation::PrestationHorsUe, $devis->nature_operation)
7. ->assertFormFieldIsHidden('nature_operation')
8. ->assertFormFieldIsVisible('nature_operation')
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_sans_articles_le_service_n_a_pas_la_case_frais_accessoires`

- **Ligne** : 216
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/CocherLesActivitesTest` · `test_objets_d_occasion_sans_revente_d_articles`
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(ManageServices::class)` ; `->mountAction('create')` ; `app(TrouverOuCreerServiceAction::class)` ; `->handle($proprietaire, 'Atelier')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
  - A10 : le texte vérifié devient le message du catalogue de la maquette, celui de l'entrée du cahier (`messages-fr.json`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertDontSeeText('Frais de livraison ou accessoires')
3. $this->assertSame([false, false], [$cree->fresh()->frais_accessoires, $tape->fresh()->frais_accessoires])
4. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
5. ->assertSeeText('Frais de livraison ou accessoires')
6. $this->assertTrue(Service::query()->create(['nom' => 'Port', 'frais_accessoires' => true])->fresh()->frais_accessoires)
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_sans_articles_l_etat_de_la_verification_ne_parle_pas_d_achats`

- **Ligne** : 240
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/CocherLesActivitesTest` · `test_objets_d_occasion_sans_revente_d_articles`
- **Données de départ** : aides : `inscrireUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(TableauDeBord::class)`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
  - A10 : le texte vérifié devient le message du catalogue de la maquette, celui de l'entrée du cahier (`messages-fr.json`).
- **Assertions** (5) :

~~~~~
1. $this->assertStringNotContainsString('achats', $etats[TypeDActivite::Services->value])
2. $this->assertStringContainsString('catalogue, équipe et paramètres', $etats[TypeDActivite::Services->value])
3. $this->assertStringContainsString('catalogue, équipe, paramètres et achats', $etats[TypeDActivite::Commerce->value])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
