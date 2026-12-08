# `tests/Feature/Facturation/TransformerUnDevisEnFactureTest.php`

- **Sort du fichier** : adapter
- **Module** : 7 (12)
- **Objet** : Devis, envois, relances, preuves d'opération et ventes hors de France.
- **Tests** : 12 ; **assertions** (développées dans les aides) : 91 ; sorts : adapter 12

## `test_la_facture_reprend_les_lignes_du_devis_accepte_et_dit_d_ou_elle_vient`

- **Ligne** : 65
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-11-12 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerFactureDepuisDevisAction::class)` ; `->handle(self::auteur(), $devis)` ; `app(EmettreFactureAction::class)` ; `->handle(self::auteur(), $facture)` ; `app(FacturePdfGenerator::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertSame([$devis->id, $devis->numero, '2026-11-12'], [$facture->devis_id, $facture->devis_numero, $facture->devis_accepte_le])
3. $this->assertSame($devis->lignes->map(fn ($ligne): array => $ligne->only(['produit_id', 'quantite', 'prix_unitaire_ht', 'prix_unitaire_ttc', 'taux_tva', 'remise_pourcentage', 'montant_ht', 'montant_tva', 'montant_ttc']))->all(), $facture->lignes->map(fn (LigneFacture $ligne): array => $ligne->only(['produit_id', 'quantite', 'prix_unitaire_ht', 'prix_unitaire_ttc', 'taux_tva', 'remise_pourcentage', 'montant_ht', 'montant_tva', 'montant_ttc']))->all(),)
4. $this->assertSame(StatutDevis::Converti, $devis->fresh()->statut)
5. $this->assertSame("Établie d'après le devis n° {$devis->numero} accepté le 12/11/2026", $facture->mentionDuDevis())
6. $this->assertStringContainsString("Établie d'après le devis n° {$devis->numero} accepté le 12/11/2026", html_entity_decode(app(FacturePdfGenerator::class)->html($emise), ENT_QUOTES | ENT_HTML5))
7. $this->assertSame(StatutDevis::Converti, $devis->fresh()->statut)
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_devis_ne_se_transforme_qu_une_fois`

- **Ligne** : 85
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-11-12 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerFactureDepuisDevisAction::class)` ; `->handle(self::auteur(), $devis)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => app(CreerFactureDepuisDevisAction::class)->handle(self::auteur(), $devis), LogicException::class, CreerFactureDepuisDevisAction::REFUS_DEJA_TRANSFORME)
3. $this->assertSame(1, Facture::query()->count())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_supprimer_le_brouillon_rend_au_devis_son_statut_accepte`

- **Ligne** : 94
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-11-12 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerFactureDepuisDevisAction::class)` ; `->handle(self::auteur(), $devis)` ; `app(SupprimerFactureAction::class)` ; `->handle(self::auteur(), $facture)` ; `->handle(self::auteur(), $devis->fresh())`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertSame(StatutDevis::Accepte, $devis->fresh()->statut)
3. $this->assertSame($devis->numero, app(CreerFactureDepuisDevisAction::class)->handle(self::auteur(), $devis->fresh())->devis_numero)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_lignes_reprises_du_devis_ne_se_modifient_qu_avec_l_autorisation_des_remises_et_des_prix`

- **Ligne** : 105
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : préparation : setUp ; fabriques : `Produit` ; aides : `ouvrirUneSociete()`, `membre()`, `responsableDeTest()` ; horloge : `$this->travelTo(self::aParis('2026-11-12 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerFactureDepuisDevisAction::class)` ; `->handle($vendeur, $devis)` ; `app(ModifierFactureAction::class)` ; `->handle($vendeur, $facture, $facture->client, [['produit_id' => $ligne->produit_id, 'quantite' => 5]])` ; `->handle($vendeur, $facture, $facture->client, [['produit_id' => $nouveau->id, 'quantite' => 1]])` ; `->handle($vendeur, $facture, $facture->client, [$repris, ['produit_id' => $nouveau->id, 'quantite' => 1]])` ; `->handle(self::responsableDeTest($this->magasin), $ajoutee, $facture->client, [['produit_id' => $ligne->produit_id, 'quantite' => 5]])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => app(ModifierFactureAction::class)->handle($vendeur, $facture, $facture->client, [['produit_id' => $ligne->produit_id, 'quantite' => 5]]), AuthorizationException::class, "Modifier ou retirer la ligne « Câble tressé », reprise du devis {$devis->numero} accepté par le client, demande l'autorisation « accorder des remises et fixer le prix d'un service ».",)
3. $this->assertThrows(fn () => app(ModifierFactureAction::class)->handle($vendeur, $facture, $facture->client, [['produit_id' => $nouveau->id, 'quantite' => 1]]), AuthorizationException::class,)
4. $this->assertSame([2, 1], [$ajoutee->lignes->first()->quantite, $ajoutee->lignes->count() - 1])
5. $this->assertSame(5, $modifiee->lignes->sole()->quantite)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_responsable_transforme_depuis_la_fiche_et_arrive_sur_la_facture_qui_mene_au_devis`

- **Ligne** : 131
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : `$this->travelTo(self::aParis('2026-11-12 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(ViewDevis::class, ['record' => $devis->getRouteKey()])` ; `->callAction('convertir')` ; `Livewire::test(ViewFacture::class, ['record' => $facture->getRouteKey()])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. ->assertActionVisible('convertir')
3. ->assertActionEnabled('convertir')
4. $page->assertRedirect(FactureResource::getUrl('view', ['record' => $facture]))
5. ->assertSee("Établie d'après le devis n° {$devis->numero} accepté le 12/11/2026")
6. ->assertSee('Transformé en facture')
7. ->assertSee('Facture brouillon')
8. ->assertActionHidden('convertir')
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_vendeur_autorise_transforme_depuis_la_liste`

- **Ligne** : 151
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `membre()` ; horloge : `$this->travelTo(self::aParis('2026-11-12 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(ListDevis::class)` ; `->callTableAction('convertir', $devis)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. ->assertTableActionEnabled('convertir', $devis)
3. $this->assertSame([$devis->id, $vendeur->id], [Facture::query()->sole()->devis_id, Facture::query()->sole()->cree_par])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_bouton_reste_visible_desactive_et_explique_pour_qui_ne_peut_pas_creer_de_facture`

- **Ligne** : 182
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : préparation : setUp, DataProvider ; aides : `ouvrirUneSociete()`, `proprietaireDe()`, `membre()` ; horloge : `$this->travelTo(self::aParis('2026-11-12 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(ViewDevis::class, ['record' => $devis->getRouteKey()])` ; `->callAction('convertir')` ; `Livewire::test(ListDevis::class)` ; `->mountTableAction('convertir', $devis)` ; `app(CreerFactureDepuisDevisAction::class)` ; `->handle($connecte, $devis)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (12) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. ->assertActionVisible('convertir')
3. ->assertActionDisabled('convertir')
4. ->assertSee(CreerFactureDepuisDevisAction::EXPLICATION_SANS_DROIT)
5. ->assertTableActionVisible('convertir', $devis)
6. ->assertSee(CreerFactureDepuisDevisAction::EXPLICATION_SANS_DROIT)
7. $this->assertNull($liste->instance()->getMountedTableAction()?->getModalSubmitAction())
8. $this->assertSame(0, Facture::query()->count())
9. $this->assertSame(StatutDevis::Accepte, $devis->fresh()->statut)
10. $this->assertThrows(fn () => app(CreerFactureDepuisDevisAction::class)->handle($connecte, $devis), AuthorizationException::class)
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_devis_montre_le_stock_de_chaque_produit_et_avertit_quand_il_ne_suffit_pas`

- **Ligne** : 207
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : préparation : setUp ; fabriques : `Produit`, `Client` ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : `$this->travelTo(self::aParis('2026-11-12 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(CreateDevis::class)` ; `->fillForm(['client_id' => Client::factory()->create()->id])` ; `->call('recevoirLesProduitsChoisis', [['produit_id' => $produit->id, 'quantite' => 1]])` ; `->call('recevoirLesProduitsChoisis', [['produit_id' => $produit->id, 'quantite' => 3]])` ; `app(CreerDevisAction::class)` ; `->handle(self::auteur(), Client::factory()->create(), [['produit_id' => $produit->id, 'quantite' => 4]])` ; `Livewire::test(ViewDevis::class, ['record' => $devis->getRouteKey()])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. ->assertSee('Stock disponible : 2.')
3. ->assertDontSee('La quantité dépasse le stock')
4. ->assertSee('Stock disponible : 2. La quantité dépasse le stock : le devis ne réserve rien, la facture le contrôlera.')
5. ->assertSee('Stock disponible : 2. La quantité dépasse le stock : le devis ne réserve rien, la facture le contrôlera.')
6. $this->assertSame([['produit' => 'Lampe de bureau', 'demande' => 4, 'disponible' => 2]], $devis->stocksInsuffisants())
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_fiche_du_devis_montre_le_stock_de_chaque_ligne_de_produit_avant_et_apres_l_envoi`

- **Ligne** : 234
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : préparation : setUp ; fabriques : `Produit`, `Client` ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : `$this->travelTo(self::aParis('2026-11-12 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerDevisAction::class)` ; `->handle(self::auteur(), Client::factory()->create(), [['produit_id' => $lampe->id, 'quantite' => 2], ['produit_id' => $cable->id, 'quantite' => 1]])` ; `Livewire::test(ViewDevis::class, ['record' => $devis->getRouteKey()])` ; `app(EmettreDevisAction::class)` ; `->handle(self::auteur(), $devis)` ; `Livewire::test(ViewDevis::class, ['record' => $envoye->getRouteKey()])` ; `app(AccepterDevisAction::class)` ; `->handle(self::auteur(), $envoye)` ….
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. ->assertSeeText('Stock disponible : 10.')
3. ->assertDontSee('dépasse le stock')
4. $this->assertSame(1, substr_count($brouillon->html(), 'Stock disponible'))
5. ->assertSeeText('Stock disponible : 10.')
6. ->assertSeeText('Stock disponible : 10.')
7. ->assertSeeText('Stock disponible : 10.')
8. ->assertDontSee('Stock disponible')
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_produit_choisi_deux_fois_n_a_qu_une_ligne_comparee_au_stock`

- **Ligne** : 262
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : préparation : setUp ; fabriques : `Produit`, `Client` ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : `$this->travelTo(self::aParis('2026-11-12 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(CreateDevis::class)` ; `->fillForm(['client_id' => Client::factory()->create()->id])` ; `->call('recevoirLesProduitsChoisis', [['produit_id' => $lampe->id, 'quantite' => 2]])` ; `app(CreerDevisAction::class)` ; `->handle(self::auteur(), Client::factory()->create(), [['produit_id' => $lampe->id, 'quantite' => 2], ['produit_id' => $lampe->id, 'quantite' => 2]])` ; `->handle(self::auteur(), Client::factory()->create(), [['produit_id' => $lampe->id, 'quantite' => 4]])` ; `Livewire::test(ViewDevis::class, ['record' => $devis->getRouteKey()])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. ->assertSee($avertissement)
3. $this->assertSame([4], array_column(array_values($formulaire->get('data.lignes')), 'quantite'))
4. $this->assertThrows(fn () => app(CreerDevisAction::class)->handle(self::auteur(), Client::factory()->create(), [['produit_id' => $lampe->id, 'quantite' => 2], ['produit_id' => $lampe->id, 'quantite' => 2]]), InvalidArgumentException::class, '« Lampe de bureau » figure sur deux lignes',)
5. ->assertSee($avertissement)
6. $this->assertSame([['produit' => 'Lampe de bureau', 'demande' => 4, 'disponible' => 3]], $devis->stocksInsuffisants())
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_stock_d_une_ligne_ne_se_montre_que_sur_un_devis_et_se_lit_une_fois_pour_toutes_ses_lignes`

- **Ligne** : 293
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : préparation : setUp ; fabriques : `Produit`, `Client` ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : `$this->travelTo(self::aParis('2026-11-12 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerFactureAction::class)` ; `->handle(self::auteur(), Client::factory()->create(), [['produit_id' => $produit->id, 'quantite' => 1]])` ; `Livewire::test(EditFacture::class, ['record' => $brouillon->getRouteKey()])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. ->assertDontSee('Stock disponible')
3. $this->assertSame($this->lecturesDuCatalogueDUneFrappeDansUnDevisDe(1), $this->lecturesDuCatalogueDUneFrappeDansUnDevisDe(20))
4. ->assertSee('Stock disponible : 5.') ⟵ TransformerUnDevisEnFactureTest::lecturesDuCatalogueDUneFrappeDansUnDevisDe()
5. ->assertSee('Stock disponible : 5.') ⟵ TransformerUnDevisEnFactureTest::lecturesDuCatalogueDUneFrappeDansUnDevisDe()
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_acceptation_par_le_magasin_dit_quels_produits_n_ont_plus_assez_de_stock`

- **Ligne** : 305
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : préparation : setUp ; fabriques : `Produit`, `Client` ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : `$this->travelTo(self::aParis('2026-11-12 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(EmettreDevisAction::class)` ; `->handle(self::auteur(), app(CreerDevisAction::class)->handle(self::auteur(), Client::factory()->create(), [['produit_id' => $produit->id, 'quantite'…` ; `app(CreerDevisAction::class)` ; `->handle(self::auteur(), Client::factory()->create(), [['produit_id' => $produit->id, 'quantite' => 3]])` ; `Livewire::test(ListDevis::class)` ; `->callTableAction('accepter', $devis)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. ->assertNotified("Le devis {$devis->numero} est accepté, mais 1 produit n'a plus assez de stock.")
3. $this->assertSame(StatutDevis::Accepte, $devis->fresh()->statut)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
