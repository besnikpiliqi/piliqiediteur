# `tests/Feature/Facturation/CaissesPersonnellesFermeesDOfficeTest.php`

- **Sort du fichier** : adapter
- **Module** : 6 (12)
- **Objet** : Ventes, factures, avoirs, paiements, caisse et clôtures.
- **Tests** : 12 ; **assertions** (développées dans les aides) : 89 ; sorts : adapter 12

## `test_la_cloture_du_jour_n_est_jamais_bloquee_et_ferme_d_office_les_caisses_personnelles_ouvertes`

- **Ligne** : 94
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `ouvrirLeMagasin()`, `vendeur()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-09 19:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->vendreUnTicket($paul)` ; `$this->vendreUnTicket($lea)` ; `app(FermerSaCaisseAction::class)` ; `->handle($lea, $lea)` ; `$this->cloturerLaJourneeDepuisLePanneau()` ; `app(VerificateurCaissesPersonnelles::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ CaissesPersonnellesFermeesDOfficeTest::ouvrirLeMagasin() → TestCase::ouvrirUneSociete()
2. ->assertActionEnabled('cloturer') ⟵ CaissesPersonnellesFermeesDOfficeTest::cloturerLaJourneeDepuisLePanneau()
3. $this->assertSame(1, ClotureCaisse::query()->count())
4. $this->assertSame([ModeFermetureCaisse::Automatique, null, [$ticketDePaul->id], '12.00', self::aParis('2026-10-09 19:00:00')->getTimestamp()], [$releveDePaul->mode_fermeture, $releveDePaul->fermee_par, $releveDePaul->factures->modelKeys(), $releveDePaul->total_ttc, $releveDePaul->jusqu_au->getTimestamp()],)
5. $this->assertSame([$releveDeLea->id], ClotureCaissePersonnelle::query()->where('vendeur_id', $lea->id)->pluck('id')->all())
6. $this->assertTrue(app(VerificateurCaissesPersonnelles::class)->vendeursAvecCaisseOuverte(Calendrier::deParis()->aujourdhui())->isEmpty())
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_releve_ferme_d_office_porte_la_mention_fermee_automatiquement`

- **Ligne** : 117
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `ouvrirLeMagasin()`, `vendeur()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-09 19:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->vendreUnTicket($paul)` ; `$this->vendreUnTicket($lea)` ; `app(FermerSaCaisseAction::class)` ; `->handle($lea, $lea)` ; `$this->cloturerLaJourneeDepuisLePanneau()` ; `Livewire::test(ListClotureCaissePersonnelles::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ CaissesPersonnellesFermeesDOfficeTest::ouvrirLeMagasin() → TestCase::ouvrirUneSociete()
2. ->assertActionEnabled('cloturer') ⟵ CaissesPersonnellesFermeesDOfficeTest::cloturerLaJourneeDepuisLePanneau()
3. $liste->assertTableColumnStateSet('mode_fermeture', 'Fermée automatiquement', $releveDePaul)
4. ->assertTableColumnStateSet('mode_fermeture', 'Fermée par le vendeur', $releveDeLea)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_minuit_ferme_les_caisses_personnelles_restees_ouvertes_meme_apres_une_cloture_manuelle`

- **Ligne** : 142
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `ouvrirLeMagasin()`, `vendeur()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-09 19:00:00'))` ; `$this->travelTo(self::aParis('2026-10-09 20:00:00'))` ; `$this->travelTo(self::aParis('2026-10-10 00:00:00'))` ; comptes : `$this->actingAs($paul)`.
- **Geste** : `$this->vendreUnTicket($paul)` ; `$this->cloturerLaJourneeDepuisLePanneau()` ; `app(EnregistrerPaiementAction::class)` ; `->handle(self::auteur(), $ticket->client, [ 'mode_paiement' => ModePaiement::Especes->value, 'montant' => 12, 'recu_le' => '2026-10-09', ], [['factur…` ; `$this->artisan('app:cloturer-caisses-automatiquement')` ; `app(TenantContext::class)` ; `->set($magasin)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ CaissesPersonnellesFermeesDOfficeTest::ouvrirLeMagasin() → TestCase::ouvrirUneSociete()
2. ->assertActionEnabled('cloturer') ⟵ CaissesPersonnellesFermeesDOfficeTest::cloturerLaJourneeDepuisLePanneau()
3. ->expectsOutputToContain('1 caisse(s) personnelle(s) fermée(s) automatiquement.')
4. ->assertSuccessful()
5. $this->assertSame(1, ClotureCaisse::query()->count())
6. $this->assertSame([ModeFermetureCaisse::Automatique, 0, ['especes' => '12.00'], self::aParis('2026-10-09 23:59:59')->getTimestamp()], [$releveDeMinuit->mode_fermeture, $releveDeMinuit->nombre_ventes, $releveDeMinuit->encaissements, $releveDeMinuit->jusqu_au->getTimestamp()],)
7. $this->assertSame(2, ClotureCaissePersonnelle::query()->where('vendeur_id', $paul->id)->count())
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_responsable_ferme_la_caisse_d_un_vendeur`

- **Ligne** : 173
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `ouvrirLeMagasin()`, `vendeur()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-09 18:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->vendreUnTicket($paul)` ; `Livewire::test(ListClotureCaissePersonnelles::class)` ; `->callAction('fermer_la_caisse_d_un_vendeur', ['vendeur_id' => $paul->id])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ CaissesPersonnellesFermeesDOfficeTest::ouvrirLeMagasin() → TestCase::ouvrirUneSociete()
2. ->assertActionVisible('fermer_la_caisse_d_un_vendeur')
3. ->assertHasNoActionErrors()
4. ->assertNotified('Caisse de Paul Martin fermée')
5. $this->assertSame([$paul->id, ModeFermetureCaisse::Responsable, $this->proprietaireDe($magasin)->id, [$ticket->id], 'Fermée par Alice Martin'], [$releve->vendeur_id, $releve->mode_fermeture, $releve->fermee_par, $releve->factures->modelKeys(), $releve->libelleDeFermeture()],)
6. ->assertTableColumnStateSet('mode_fermeture', 'Fermée par Alice Martin', $releve)
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_responsable_qui_ne_vend_ni_n_encaisse_ferme_la_caisse_d_un_vendeur`

- **Ligne** : 201
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `ouvrirLeMagasin()`, `vendeur()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($responsable)`.
- **Geste** : `$this->vendreUnTicket($paul)` ; `$this->get(ClotureCaissePersonnelleResource::getUrl('index', ['tenant' => $magasin]))` ; `Livewire::test(ListClotureCaissePersonnelles::class)` ; `->callAction('fermer_la_caisse_d_un_vendeur', ['vendeur_id' => $paul->id])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ CaissesPersonnellesFermeesDOfficeTest::ouvrirLeMagasin() → TestCase::ouvrirUneSociete()
2. ->assertOk()
3. ->assertActionHidden('fermer_ma_caisse')
4. ->assertNotified('Caisse de Paul Martin fermée')
5. $this->assertSame([$paul->id, ModeFermetureCaisse::Responsable, $responsable->id, [$ticket->id]], [$releve->vendeur_id, $releve->mode_fermeture, $releve->fermee_par, $releve->factures->modelKeys()],)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_seul_qui_voit_les_releves_de_l_equipe_voit_les_montants_de_la_caisse_qu_il_ferme`

- **Ligne** : 230
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `ouvrirLeMagasin()`, `vendeur()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($gerant)`.
- **Geste** : `$this->vendreUnTicket($paul)` ; `Livewire::test(ListClotureCaissePersonnelles::class)` ; `->mountAction('fermer_la_caisse_d_un_vendeur')` ; `->callMountedAction()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ CaissesPersonnellesFermeesDOfficeTest::ouvrirLeMagasin() → TestCase::ouvrirUneSociete()
2. ->assertSee('TTC vendu : 12,00 € (1 vente)')
3. ->assertSee('Reste dû : 12,00 €')
4. $fenetreDuGerant->assertSee('Son relevé ne vous sera pas montré')
5. ->assertDontSee('TTC vendu')
6. ->assertDontSee('12,00')
7. ->assertNotified('Caisse de Paul Martin fermée')
8. $this->assertSame(ModeFermetureCaisse::Responsable, ClotureCaissePersonnelle::query()->sole()->mode_fermeture)
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_responsable_ferme_la_caisse_d_un_vendeur_retire_de_l_equipe`

- **Ligne** : 261
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `ouvrirLeMagasin()`, `vendeur()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->vendreUnTicket($paul)` ; `app(ChangerStatutCompteAction::class)` ; `Livewire::test(ListClotureCaissePersonnelles::class)` ; `->callAction('fermer_la_caisse_d_un_vendeur', ['vendeur_id' => $paul->id])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ CaissesPersonnellesFermeesDOfficeTest::ouvrirLeMagasin() → TestCase::ouvrirUneSociete()
2. ->assertNotified('Caisse de Paul Martin fermée')
3. $this->assertSame([$ticket->id], ClotureCaissePersonnelle::query()->where('vendeur_id', $paul->id)->sole()->factures->modelKeys())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_responsable_ne_ferme_jamais_la_caisse_d_un_compte_d_un_autre_magasin`

- **Ligne** : 280
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `ouvrirLeMagasin()`, `proprietaireDe()`, `ouvrirUneSociete()`, `vendeur()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->vendreUnTicket($bob)` ; `app(TenantContext::class)` ; `->set($magasin)` ; `app(FermerSaCaisseAction::class)` ; `->handle($alice, $bob)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ CaissesPersonnellesFermeesDOfficeTest::ouvrirLeMagasin() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
3. $this->assertFalse($alice->can('fermerLaCaisseDe', [ClotureCaissePersonnelle::class, $bob]))
4. $this->assertThrows(fn () => app(FermerSaCaisseAction::class)->handle($alice, $bob), AuthorizationException::class)
5. $this->assertDatabaseCount('clotures_caisse_personnelles', 0)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_base_refuse_un_releve_dont_l_auteur_contredit_le_mode_de_fermeture`

- **Ligne** : 311
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : DataProvider ; fabriques : `ClotureCaissePersonnelle` ; aides : `ouvrirLeMagasin()`, `vendeur()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ CaissesPersonnellesFermeesDOfficeTest::ouvrirLeMagasin() → TestCase::ouvrirUneSociete()
2. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => ClotureCaissePersonnelle::factory()->create(['vendeur_id' => $paul->id, 'mode_fermeture' => $mode, 'fermee_par' => $avecAuteur ? $this->proprietaireDe($magasin)->id : null,])), QueryException::class, 'ccp_auteur_selon_le_mode',)
3. $this->assertDatabaseCount('clotures_caisse_personnelles', 0)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_vendeur_ne_ferme_pas_la_caisse_d_un_autre`

- **Ligne** : 333
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `ouvrirLeMagasin()`, `vendeur()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($lea)`.
- **Geste** : `$this->vendreUnTicket($paul)` ; `Livewire::test(ListClotureCaissePersonnelles::class)` ; `app(FermerSaCaisseAction::class)` ; `->handle($lea, $paul)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ CaissesPersonnellesFermeesDOfficeTest::ouvrirLeMagasin() → TestCase::ouvrirUneSociete()
2. ->assertActionVisible('fermer_ma_caisse')
3. ->assertActionHidden('fermer_la_caisse_d_un_vendeur')
4. $this->assertThrows(fn () => app(FermerSaCaisseAction::class)->handle($lea, $paul), AuthorizationException::class)
5. $this->assertDatabaseCount('clotures_caisse_personnelles', 0)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_operation_posterieure_a_la_borne_n_est_pas_comptee`

- **Ligne** : 354
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `ouvrirLeMagasin()`, `vendeur()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 18:00:00'))` ; `$this->travelTo(self::aParis('2026-10-10 00:00:30'))` ; `$this->travelTo(self::aParis('2026-10-10 00:01:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->vendreUnTicket($paul)` ; `$this->artisan('app:cloturer-caisses-automatiquement')` ; `app(TenantContext::class)` ; `->set($magasin)` ; `app(VerificateurCaissesPersonnelles::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ CaissesPersonnellesFermeesDOfficeTest::ouvrirLeMagasin() → TestCase::ouvrirUneSociete()
2. ->assertSuccessful()
3. $this->assertSame([[$ticketDeLaVeille->id], '12.00', self::aParis('2026-10-09 23:59:59')->getTimestamp()], [$releve->factures->modelKeys(), $releve->total_ttc, $releve->jusqu_au->getTimestamp()],)
4. $this->assertTrue(Facture::query()->nonFermeesParLeVendeur($paul->id)->whereKey($ticketDApresMinuit->id)->exists())
5. $this->assertSame([$paul->id], app(VerificateurCaissesPersonnelles::class)->vendeursAvecCaisseOuverte('2026-10-10')->pluck('id')->all())
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_echec_de_fermeture_d_office_laisse_la_cloture_du_jour_faite`

- **Ligne** : 382
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `ouvrirLeMagasin()`, `vendeur()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-09 19:00:00'))` ; `$this->travelTo(self::aParis('2026-10-10 00:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->vendreUnTicket($paul)` ; `(new RuntimeException('Panne simulée'))` ; `Livewire::test(ListClotureCaisses::class)` ; `->callAction('cloturer')` ; `$this->artisan('app:cloturer-caisses-automatiquement')` ; `app(TenantContext::class)` ; `->set($magasin)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ CaissesPersonnellesFermeesDOfficeTest::ouvrirLeMagasin() → TestCase::ouvrirUneSociete()
2. ->shouldReceive('fermerDOffice')->andThrow(new RuntimeException('Panne simulée'))
3. ->assertNotified('Journée du 09/10/2026 clôturée')
4. Exceptions::assertReported(RuntimeException::class)
5. $this->assertSame(1, ClotureCaisse::query()->count())
6. $this->assertDatabaseCount('clotures_caisse_personnelles', 0)
7. ->assertSuccessful()
8. $this->assertSame(ModeFermetureCaisse::Automatique, ClotureCaissePersonnelle::query()->where('vendeur_id', $paul->id)->sole()->mode_fermeture)
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
