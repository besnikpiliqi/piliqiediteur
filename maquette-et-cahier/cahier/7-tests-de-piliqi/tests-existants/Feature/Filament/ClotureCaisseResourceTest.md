# `tests/Feature/Filament/ClotureCaisseResourceTest.php`

- **Sort du fichier** : adapter
- **Module** : 6 (21)
- **Objet** : Écrans des ventes, paiements, avoirs, caisse et clôtures.
- **Tests** : 21 ; **assertions** (développées dans les aides) : 131 ; sorts : adapter 21

## `test_le_proprietaire_cloture_la_journee_du_jour_depuis_le_panneau`

- **Ligne** : 96
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client` ; aides : `ouvrirLeMagasin()`, `responsableDeTest()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-09 19:00:00'))` ; `$this->travelTo(self::aParis('2026-10-10 00:00:00'))` ; comptes : `$this->actingAs($this->proprietaireDe($magasin))`.
- **Geste** : `$this->emettreFactureParticulier(Client::factory()->create())` ; `app(FermerSaCaisseAction::class)` ; `->handle($this->responsableDeTest($magasin), $this->responsableDeTest($magasin))` ; `Livewire::test(ListClotureCaisses::class)` ; `->callAction('cloturer')` ; `$this->artisan('app:cloturer-caisses-automatiquement')` ; `app(TenantContext::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ClotureCaisseResourceTest::ouvrirLeMagasin() → TestCase::ouvrirUneSociete()
2. ->assertActionHasLabel('cloturer', 'Clôturer la journée du 09/10/2026')
3. ->assertNotified('Journée du 09/10/2026 clôturée')
4. $this->assertSame(['2026-10-09', 'Z-MABOUT-2026-000001', 1, '60.00'], [$cloture->date_cloture, $cloture->numero, $cloture->nombre_ventes, $cloture->total_ttc])
5. $this->assertSame($cloture->id, $facture->fresh()->cloture_caisse_id)
6. ->assertSuccessful()
7. $this->assertSame(1, app(TenantContext::class)->runAs($magasin, fn (): int => ClotureCaisse::query()->count()))
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_modale_annonce_les_ventes_du_jour_et_previent_qu_ensuite_plus_aucune_vente_n_est_possible`

- **Ligne** : 124
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client` ; aides : `ouvrirLeMagasin()`, `responsableDeTest()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFactureParticulier(Client::factory()->create())` ; `app(FermerSaCaisseAction::class)` ; `->handle($this->responsableDeTest($magasin), $this->responsableDeTest($magasin))` ; `Livewire::test(ListClotureCaisses::class)` ; `->mountAction('cloturer')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ClotureCaisseResourceTest::ouvrirLeMagasin() → TestCase::ouvrirUneSociete()
2. ->assertSee('09/10/2026 : 1 vente(s) au comptoir pour un total de 60,00 €.')
3. ->assertSee("Après la clôture, vous ne pourrez plus faire de ventes aujourd'hui.")
4. ->assertSee('Cette action est IRRÉVERSIBLE')
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_modale_annonce_les_ventes_en_cours_a_la_caisse_qu_elle_abandonnera`

- **Ligne** : 142
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client`, `PanierCaisse` ; aides : `ouvrirLeMagasin()`, `responsableDeTest()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFactureParticulier(Client::factory()->create())` ; `app(FermerSaCaisseAction::class)` ; `->handle($this->responsableDeTest($magasin), $this->responsableDeTest($magasin))` ; `Livewire::test(ListClotureCaisses::class)` ; `->mountAction('cloturer')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ClotureCaisseResourceTest::ouvrirLeMagasin() → TestCase::ouvrirUneSociete()
2. ->assertSee('1 vente(s) en cours à la caisse, jamais encaissée(s), sera(ont) abandonnée(s) et inscrite(s) au journal des événements.')
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_modale_annonce_les_avoirs_deduits_et_le_total_net`

- **Ligne** : 155
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client` ; aides : `ouvrirLeMagasin()`, `responsableDeTest()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFactureParticulier($client)` ; `$this->emettreAvoir($client, $this->emettreFactureParticulier($client))` ; `app(FermerSaCaisseAction::class)` ; `->handle($this->responsableDeTest($magasin), $this->responsableDeTest($magasin))` ; `Livewire::test(ListClotureCaisses::class)` ; `->mountAction('cloturer')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ClotureCaisseResourceTest::ouvrirLeMagasin() → TestCase::ouvrirUneSociete()
2. ->assertSee('09/10/2026 : 2 vente(s) au comptoir et 1 avoir(s) déduit(s), pour un total net de 60,00 €.')
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_modale_previent_quand_aucune_vente_au_comptoir_n_est_en_attente`

- **Ligne** : 173
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Produit`, `Client (professionnel)` ; aides : `ouvrirLeMagasin()`, `responsableDeTest()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(EmettreFactureAction::class)` ; `->handle(self::auteur(), app(CreerFactureAction::class)->handle(self::auteur(), Client::factory()->professionnel()->create(), [ ['produit_id' => $pro…` ; `app(CreerFactureAction::class)` ; `->handle(self::auteur(), Client::factory()->professionnel()->create(), [ ['produit_id' => $produit->id, 'quantite' => 1], ])` ; `app(FermerSaCaisseAction::class)` ; `->handle($this->responsableDeTest($magasin), $this->responsableDeTest($magasin))` ; `Livewire::test(ListClotureCaisses::class)` ; `->mountAction('cloturer')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ClotureCaisseResourceTest::ouvrirLeMagasin() → TestCase::ouvrirUneSociete()
2. ->assertSee('09/10/2026 : aucune vente au comptoir, la clôture sera créée à zéro.')
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_journee_oubliee_est_annoncee_puis_cloturee_avant_celle_du_jour`

- **Ligne** : 193
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client` ; aides : `ouvrirLeMagasin()`, `responsableDeTest()` ; horloge : `$this->travelTo(self::aParis('2026-10-08 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-09 19:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFactureParticulier($client)` ; `app(FermerSaCaisseAction::class)` ; `->handle($this->responsableDeTest($magasin), $this->responsableDeTest($magasin))` ; `Livewire::test(ListClotureCaisses::class)` ; `->mountAction('cloturer')` ; `->callMountedAction()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ClotureCaisseResourceTest::ouvrirLeMagasin() → TestCase::ouvrirUneSociete()
2. ->assertSee("Journées clôturées, dans l'ordre : 08/10/2026 (oubliée) et 09/10/2026.")
3. ->assertNotified('Journées du 08/10/2026 et 09/10/2026 clôturées')
4. $this->assertSame([['2026-10-08', 'Z-MABOUT-2026-000001', '60.00'], ['2026-10-09', 'Z-MABOUT-2026-000002', '60.00']], $clotures->map(fn (ClotureCaisse $cloture): array => [$cloture->date_cloture, $cloture->numero, $cloture->total_ttc])->all(),)
5. $this->assertSame([$clotures[0]->id, $clotures[1]->id], [$venteDu8->fresh()->cloture_caisse_id, $venteDu9->fresh()->cloture_caisse_id])
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_bouton_reste_actif_et_la_fenetre_nomme_les_caisses_qui_seront_fermees_automatiquement`

- **Ligne** : 224
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `ouvrirLeMagasin()`, `membre()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-09 19:00:00'))` ; comptes : `$this->actingAs($vendeur)` ; `$this->actingAs($this->proprietaireDe($magasin))`.
- **Geste** : `$this->vendreUnTicket()` ; `Livewire::test(ListClotureCaisses::class)` ; `->mountAction('cloturer')` ; `->callMountedAction()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ClotureCaisseResourceTest::ouvrirLeMagasin() → TestCase::ouvrirUneSociete()
2. ->assertActionEnabled('cloturer')
3. ->assertSee('Caisses personnelles encore ouvertes, qui seront fermées automatiquement : Paul Martin.')
4. ->assertNotified(Notification::make()->title('Journée du 09/10/2026 clôturée')->body('Caisses personnelles fermées automatiquement : Paul Martin.')->success())
5. $this->assertSame([$vendeur->id, ModeFermetureCaisse::Automatique, null, 1, '12.00', self::aParis('2026-10-09 19:00:00')->getTimestamp()], [$releve->vendeur_id, $releve->mode_fermeture, $releve->fermee_par, $releve->nombre_ventes, $releve->total_ttc, $releve->jusqu_au->getTimestamp()],)
6. $this->assertSame(1, ClotureCaisse::query()->count())
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_cloture_ferme_d_office_la_caisse_du_comptable_qui_encaisse`

- **Ligne** : 255
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `ouvrirLeMagasin()`, `responsableDeTest()`, `membre()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : `$this->actingAs($comptable)` ; `$this->actingAs($this->proprietaireDe($magasin))`.
- **Geste** : `$this->vendreUnTicket()` ; `app(FermerSaCaisseAction::class)` ; `->handle($this->responsableDeTest($magasin), $this->responsableDeTest($magasin))` ; `app(EnregistrerPaiementAction::class)` ; `->handle(self::auteur(), $ticket->client, [ 'mode_paiement' => ModePaiement::Especes->value, 'montant' => 12, 'recu_le' => Calendrier::deParis()->auj…` ; `Livewire::test(ListClotureCaisses::class)` ; `->mountAction('cloturer')` ; `->callMountedAction()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ClotureCaisseResourceTest::ouvrirLeMagasin() → TestCase::ouvrirUneSociete()
2. ->assertActionEnabled('cloturer')
3. ->assertSee('Caisses personnelles encore ouvertes, qui seront fermées automatiquement : Claire Compta.')
4. $this->assertSame([ModeFermetureCaisse::Automatique, 0, ['especes' => '12.00']], [$releve->mode_fermeture, $releve->nombre_ventes, $releve->encaissements])
5. $this->assertSame(1, ClotureCaisse::query()->count())
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_bouton_est_absent_tant_que_le_magasin_n_a_rien_vendu`

- **Ligne** : 286
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `ouvrirLeMagasin()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(ListClotureCaisses::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ClotureCaisseResourceTest::ouvrirLeMagasin() → TestCase::ouvrirUneSociete()
2. ->assertActionHidden('cloturer')
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_bouton_disparait_une_fois_la_journee_cloturee`

- **Ligne** : 294
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client` ; aides : `ouvrirLeMagasin()`, `responsableDeTest()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFactureParticulier(Client::factory()->create())` ; `app(FermerSaCaisseAction::class)` ; `->handle($this->responsableDeTest($magasin), $this->responsableDeTest($magasin))` ; `Livewire::test(ListClotureCaisses::class)` ; `->callAction('cloturer')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ClotureCaisseResourceTest::ouvrirLeMagasin() → TestCase::ouvrirUneSociete()
2. ->assertActionHidden('cloturer')
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_confirmation_apres_minuit_ne_cloture_jamais_la_journee_qui_commence`

- **Ligne** : 313
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client` ; aides : `ouvrirLeMagasin()`, `responsableDeTest()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-09 23:59:00'))` ; `$this->travelTo(self::aParis('2026-10-10 00:00:00'))` ; `$this->travelTo(self::aParis('2026-10-10 00:01:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFactureParticulier(Client::factory()->create())` ; `app(FermerSaCaisseAction::class)` ; `->handle($this->responsableDeTest($magasin), $this->responsableDeTest($magasin))` ; `Livewire::test(ListClotureCaisses::class)` ; `->mountAction('cloturer')` ; `$this->artisan('app:cloturer-caisses-automatiquement')` ; `app(TenantContext::class)` ; `->set($magasin)` ….
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ClotureCaisseResourceTest::ouvrirLeMagasin() → TestCase::ouvrirUneSociete()
2. ->assertSuccessful()
3. $this->assertSame(['2026-10-09'], ClotureCaisse::query()->get()->map(fn (ClotureCaisse $cloture): string => $cloture->date_cloture)->all())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_bouton_est_absent_pour_un_vendeur_sans_l_autorisation_de_cloturer`

- **Ligne** : 331
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `ouvrirLeMagasin()`, `responsableDeTest()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($this->membre($magasin, RoleMagasin::Vendeur, [PermissionRegistry::CLOTURE_CAISSE_V…`.
- **Geste** : `$this->vendreUnTicket()` ; `app(FermerSaCaisseAction::class)` ; `->handle($this->responsableDeTest($magasin), $this->responsableDeTest($magasin))` ; `Livewire::test(ListClotureCaisses::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ClotureCaisseResourceTest::ouvrirLeMagasin() → TestCase::ouvrirUneSociete()
2. ->assertActionHidden('cloturer')
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_bouton_apparait_au_vendeur_a_qui_le_proprietaire_coche_l_autorisation`

- **Ligne** : 346
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `ouvrirLeMagasin()`, `responsableDeTest()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($this->membre($magasin, RoleMagasin::Vendeur, [PermissionRegistry::CLOTURE_CAISSE_V…`.
- **Geste** : `$this->vendreUnTicket()` ; `app(FermerSaCaisseAction::class)` ; `->handle($this->responsableDeTest($magasin), $this->responsableDeTest($magasin))` ; `Livewire::test(ListClotureCaisses::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ClotureCaisseResourceTest::ouvrirLeMagasin() → TestCase::ouvrirUneSociete()
2. ->assertActionVisible('cloturer')
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_page_de_detail_affiche_les_factures_agregees`

- **Ligne** : 357
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client` ; aides : `ouvrirLeMagasin()`, `responsableDeTest()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFactureParticulier(Client::factory()->create())` ; `app(FermerSaCaisseAction::class)` ; `->handle($this->responsableDeTest($magasin), $this->responsableDeTest($magasin))` ; `Livewire::test(ListClotureCaisses::class)` ; `->callAction('cloturer')` ; `Livewire::test(ViewClotureCaisse::class, ['record' => $cloture->getRouteKey()])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ClotureCaisseResourceTest::ouvrirLeMagasin() → TestCase::ouvrirUneSociete()
2. ->assertSee($facture->numero)
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_page_de_detail_affiche_les_avoirs_deduits`

- **Ligne** : 371
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client` ; aides : `ouvrirLeMagasin()`, `responsableDeTest()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreAvoir($client, $this->emettreFactureParticulier($client))` ; `$this->emettreFactureParticulier($client)` ; `app(FermerSaCaisseAction::class)` ; `->handle($this->responsableDeTest($magasin), $this->responsableDeTest($magasin))` ; `Livewire::test(ListClotureCaisses::class)` ; `->callAction('cloturer')` ; `Livewire::test(ViewClotureCaisse::class, ['record' => $cloture->getRouteKey()])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ClotureCaisseResourceTest::ouvrirLeMagasin() → TestCase::ouvrirUneSociete()
2. ->assertSee('Avoirs déduits')
3. ->assertSee($avoir->numero)
4. ->assertSee('-60,00')
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_vendeur_ne_voit_que_les_clotures_quil_a_lui_meme_declenchees`

- **Ligne** : 393
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `ouvrirLeMagasin()`, `proprietaireDe()`, `membre()`, `responsableDeTest()` ; horloge : `$this->travelTo(self::aParis('2026-10-08 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-08 19:00:00'))` ; `$this->travelTo(self::aParis('2026-10-09 19:00:00'))` ; comptes : `$this->actingAs($vendeurA)` ; `$this->actingAs($vendeurB)` ; `$this->actingAs($proprietaire)`.
- **Geste** : `$this->vendreUnTicket()` ; `app(FermerSaCaisseAction::class)` ; `->handle($this->responsableDeTest($magasin), $this->responsableDeTest($magasin))` ; `Livewire::test(ListClotureCaisses::class)` ; `->callAction('cloturer')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ClotureCaisseResourceTest::ouvrirLeMagasin() → TestCase::ouvrirUneSociete()
2. ->assertCanSeeTableRecords([$clotureB])
3. ->assertCanNotSeeTableRecords([$clotureA])
4. ->assertCanSeeTableRecords([$clotureA, $clotureB])
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_cloture_ventile_ses_ventes_par_taux_de_tva`

- **Ligne** : 426
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client`, `Produit` ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($responsable)`.
- **Geste** : `app(EmettreFactureAction::class)` ; `->handle(self::auteur(), app(CreerFactureAction::class)->handle(self::auteur(), $client, [ ['produit_id' => $ecran->id, 'quantite' => 2], ['produit_i…` ; `app(CreerFactureAction::class)` ; `->handle(self::auteur(), $client, [ ['produit_id' => $ecran->id, 'quantite' => 2], ['produit_id' => $cable->id, 'quantite' => 1], ])` ; `app(CloturerCaisseAction::class)` ; `->handle(self::auteur(), $magasin, Calendrier::deParis()->jourDe($facture->date_emission))` ; `Livewire::test(ViewClotureCaisse::class, ['record' => $cloture->getRouteKey()])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame(['76.67', '13.33', '90.00'], [$cloture->total_ht, $cloture->total_tva, $cloture->total_ttc])
3. $this->assertSame([['taux_tva' => '20.00', 'montant_ht' => '66.67', 'montant_tva' => '13.33', 'montant_ttc' => '80.00'], ['taux_tva' => '0.00', 'montant_ht' => '10.00', 'montant_tva' => '0.00', 'montant_ttc' => '10.00'],], $cloture->ventilation_tva)
4. ->assertSuccessful()
5. ->assertSee('TVA par taux')
6. ->assertSee('Aperçu de l\'e-reporting (non transmis)')
7. ->assertSee('66,67')
8. ->assertSee('76,67')
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_fiche_montre_l_apercu_de_l_e_reporting_en_francais`

- **Ligne** : 465
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client`, `Produit`, `Service`, `Client (professionnel)` ; aides : `ouvrirLeMagasin()` ; horloge : `$this->travelTo(self::aParis('2026-10-05 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-05 19:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(EmettreFactureAction::class)` ; `->handle(self::auteur(), app(CreerFactureAction::class)->handle(self::auteur(), Client::factory()->professionnel()->create(), [['produit_id' => $cabl…` ; `app(CreerFactureAction::class)` ; `->handle(self::auteur(), Client::factory()->professionnel()->create(), [['produit_id' => $cable->id, 'quantite' => 1]])` ; `app(EnregistrerPaiementAction::class)` ; `->handle(self::auteur(), $facture->client, ['mode_paiement' => ModePaiement::Virement->value, 'montant' => '50.00', 'recu_le' => '2026-10-05'], [['fa…` ; `app(EnregistrerAvoirAction::class)` ; `->handle(self::auteur(), $particulier, [['ligne_facture_id' => $deuxCables->lignes->sole()->id, 'quantite' => 1]], 'Retour')` ….
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ClotureCaisseResourceTest::ouvrirLeMagasin() → TestCase::ouvrirUneSociete()
2. $fiche->assertSeeInOrder(['Aperçu de l\'e-reporting (non transmis)', '05/10/2026', 'Livraisons de biens', '20 %', '83,33 €', '16,67 €', '05/10/2026', 'Livraisons de biens', '5,5 %', '10,00 €', '0,55 €', '05/10/2026', 'Prestations de services', '20 %', '50,00 €', '10,00 €', '143,33 € HT, 27,22 € de TVA', 'Égal au net des ventes aux particuliers de la clôture.', 'Encaissements des prestations de services', '05/10/2026', '20 %', '60,00 €', 'Non transmis : plateforme pas encore raccordée (étape 2).',])
3. $this->assertDoesNotMatchRegularExpression('/\b(TLB1|TPS1|TNT1)\b/', $fiche->html())
4. $fiche->assertDontSee(['LivraisonsDeBiens', 'tax_exclusive_amount', 'category_code', 'taxable_amount'])
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_fiche_affiche_les_encaissements_par_mode_et_la_somme_des_avoirs`

- **Ligne** : 523
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client` ; aides : `ouvrirLeMagasin()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->vendreAuComptantUnTicketDe(60, ModePaiement::Especes)` ; `$this->emettreAvoir($client, $this->vendreAuComptantUnTicketDe(30, ModePaiement::CarteBancaire, $client))` ; `$this->vendreAuComptantUnTicketDe(30, ModePaiement::CarteBancaire, $client)` ; `app(CloturerCaisseAction::class)` ; `->handle(self::auteur(), $magasin, Calendrier::deParis()->aujourdhui())` ; `Livewire::test(ViewClotureCaisse::class, ['record' => $cloture->getRouteKey()])` ; `Livewire::test(ListClotureCaisses::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (12) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ClotureCaisseResourceTest::ouvrirLeMagasin() → TestCase::ouvrirUneSociete()
2. $fiche->assertSeeInOrder(['Ventes aux particuliers (tickets)', '2', '75,00 €', '15,00 €', '90,00 €'])
3. ->assertSeeInOrder(['Avoirs sur des tickets', '1', '-25,00 €', '-5,00 €', '-30,00 €'])
4. ->assertSeeInOrder(['Net des ventes aux particuliers (base de l\'e-reporting)', '50,00 €', '10,00 €', '60,00 €'])
5. ->assertSeeInOrder(['Espèces', '1', '–', '60,00 €', 'Carte bancaire', '1', '–', '30,00 €', 'Chèque', '–', '–', '–'])
6. ->assertSeeInOrder(['Total encaissé', '2', '–', '90,00 €'])
7. ->assertSeeInOrder(['Crédit d\'avoir utilisé (n\'entre pas dans les encaissements)', '–'])
8. ->assertSee('Ventes et encaissements diffèrent quand un client garde un crédit d\'avoir ou paie plus tard.')
9. ->assertSeeInOrder(['Grand total perpétuel réel', '60,00 €', 'Grand total perpétuel absolu', '120,00 €'])
10. ->assertTableColumnStateSet('encaisse', '90,00 €', $cloture)
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_numeros_des_tickets_et_des_avoirs_ouvrent_leur_fiche`

- **Ligne** : 550
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client` ; aides : `ouvrirLeMagasin()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->vendreAuComptantUnTicketDe(30, ModePaiement::Especes, $client)` ; `$this->emettreAvoir($client, $ticket)` ; `app(CloturerCaisseAction::class)` ; `->handle(self::auteur(), $magasin, Calendrier::deParis()->aujourdhui())` ; `Livewire::test(ViewClotureCaisse::class, ['record' => $cloture->getRouteKey()])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ClotureCaisseResourceTest::ouvrirLeMagasin() → TestCase::ouvrirUneSociete()
2. ->assertSeeHtml('href="'.FactureResource::getUrl('view', ['record' => $ticket]).'"')
3. ->assertSeeHtml('href="'.AvoirResource::getUrl('view', ['record' => $avoir]).'"')
4. ->assertSee($ticket->numero)
5. ->assertSee($avoir->numero)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_vendeur_qui_ne_voit_que_ses_ventes_ne_voit_dans_la_cloture_que_le_detail_de_ses_documents`

- **Ligne** : 573
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client` ; aides : `ouvrirLeMagasin()`, `proprietaireDe()`, `membre()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : `$this->actingAs($vendeur)` ; `$this->actingAs($collegue)` ; `$this->actingAs($proprietaire)`.
- **Geste** : `$this->vendreAuComptantUnTicketDe(12, ModePaiement::Especes, Client::factory()->create(['nom' => 'Jeanne Cliente']))` ; `$this->vendreAuComptantUnTicketDe(30, ModePaiement::CarteBancaire, $clientDuCollegue)` ; `$this->emettreAvoir($clientDuCollegue, $ticketDuCollegue)` ; `app(CloturerCaisseAction::class)` ; `->handle($vendeur, $magasin, Calendrier::deParis()->aujourdhui())` ; `Livewire::test(ViewClotureCaisse::class, ['record' => $cloture->getRouteKey()])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ClotureCaisseResourceTest::ouvrirLeMagasin() → TestCase::ouvrirUneSociete()
2. $fiche->assertSeeHtml('href="'.FactureResource::getUrl('view', ['record' => $sonTicket]).'"')
3. ->assertSeeInOrder(['Autres tickets de l\'équipe', '1 ticket, 30,00 € TTC'])
4. ->assertSeeInOrder(['Autres avoirs de l\'équipe', '1 avoir, -30,00 € TTC'])
5. ->assertSeeInOrder(['Net des ventes aux particuliers (base de l\'e-reporting)', '10,00 €', '2,00 €', '12,00 €'])
6. ->assertDontSee($ticketDuCollegue->numero)
7. ->assertDontSee($avoir->numero)
8. ->assertDontSee('Paul Martin')
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
