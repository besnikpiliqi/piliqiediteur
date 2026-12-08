# `tests/Feature/Facturation/MarquerFacturesEnRetardTest.php`

- **Sort du fichier** : adapter
- **Module** : 7 (13)
- **Objet** : Devis, envois, relances, preuves d'opération et ventes hors de France.
- **Tests** : 13 ; **assertions** (développées dans les aides) : 77 ; sorts : adapter 13

## `test_une_facture_emise_dont_lecheance_est_depassee_passe_en_retard`

- **Ligne** : 48
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : fabriques : `Magasin` ; horloge : `$this->travelTo(self::aParis('2026-10-01 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-06 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFacture($magasin, 0)` ; `$this->artisan('app:marquer-factures-en-retard')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. ->assertSuccessful()
2. $this->assertSame(StatutFacture::EnRetard, $facture->fresh()->statut)
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_facture_partiellement_payee_dont_lecheance_est_depassee_passe_en_retard`

- **Ligne** : 60
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : fabriques : `Magasin` ; horloge : `$this->travelTo(self::aParis('2026-10-01 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-02 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFacture($magasin, 0)` ; `app(EnregistrerPaiementAction::class)` ; `->handle(self::auteur(), $facture->client, [ 'mode_paiement' => ModePaiement::Especes->value, 'montant' => 50, 'recu_le' => Calendrier::deParis()->au…` ; `app(TenantContext::class)` ; `$this->artisan('app:marquer-factures-en-retard')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertSame(StatutFacture::PartiellementPayee, $facture->fresh()->statut)
2. ->assertSuccessful()
3. $this->assertSame(StatutFacture::EnRetard, $facture->fresh()->statut)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_facture_dont_l_echeance_est_aujourd_hui_n_est_en_retard_que_le_lendemain`

- **Ligne** : 85
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : fabriques : `Magasin` ; horloge : `$this->travelTo(self::aParis('2026-10-09 00:15:00'))` ; `$this->travelTo(self::aParis('2026-10-10 00:15:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFacture($magasin, 0)` ; `app(TenantContext::class)` ; `$this->artisan('app:marquer-factures-en-retard')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. ->assertSuccessful()
2. $this->assertSame(StatutFacture::Emise, $facture->fresh()->statut)
3. ->assertSuccessful()
4. $this->assertSame(['2026-10-09', StatutFacture::EnRetard], [$facture->fresh()->date_echeance, $facture->fresh()->statut])
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_facture_dont_lecheance_nest_pas_encore_passee_nest_pas_touchee`

- **Ligne** : 101
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : fabriques : `Magasin` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFacture($magasin, 10)` ; `$this->artisan('app:marquer-factures-en-retard')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. ->assertSuccessful()
2. $this->assertSame(StatutFacture::Emise, $facture->fresh()->statut)
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_facture_deja_payee_nest_pas_touchee_meme_echue`

- **Ligne** : 111
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : fabriques : `Magasin` ; horloge : `$this->travelTo(self::aParis('2026-10-01 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-04 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFacture($magasin, 0)` ; `app(TenantContext::class)` ; `->set($magasin)` ; `$this->artisan('app:marquer-factures-en-retard')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. ->assertSuccessful()
2. $this->assertSame(StatutFacture::Payee, $facture->fresh()->statut)
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_facture_qui_ne_doit_rien_ne_passe_jamais_en_retard`

- **Ligne** : 132
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : fabriques : `Magasin`, `Produit`, `Client` ; horloge : `$this->travelTo(self::aParis('2026-09-01 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-15 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `->set($magasin)` ; `app(EmettreFactureAction::class)` ; `->handle(self::auteur(), app(CreerFactureAction::class)->handle(self::auteur(), Client::factory()->create(), [ ['produit_id' => $produit->id, 'quanti…` ; `app(CreerFactureAction::class)` ; `->handle(self::auteur(), Client::factory()->create(), [ ['produit_id' => $produit->id, 'quantite' => 1, 'remise_pourcentage' => 100], ])` ; `$this->artisan('app:marquer-factures-en-retard')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. ->assertSuccessful()
2. $this->assertSame([StatutFacture::Payee, '0.00'], [$facture->fresh()->statut, $facture->fresh()->total_ttc])
3. Notification::assertNothingSent()
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_magasin_suspendu_est_traite`

- **Ligne** : 155
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : fabriques : `Magasin` ; horloge : `$this->travelTo(self::aParis('2026-10-01 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-03 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFacture($magasin, 0)` ; `$this->artisan('app:marquer-factures-en-retard')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. ->assertSuccessful()
2. $this->assertSame(StatutFacture::EnRetard, $facture->fresh()->statut)
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_proprietaire_est_prevenu_des_factures_de_son_magasin_passees_en_retard`

- **Ligne** : 174
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : fabriques : `User` ; aides : `ouvrirUneSociete()`, `membre()` ; horloge : `$this->travelTo(self::aParis('2026-10-01 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-06 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFacture($magasinA, 0)` ; `$this->emettreFacture($magasinA, 4)` ; `$this->emettreFacture($magasinA, 6)` ; `$this->emettreFacture($magasinB, 3)` ; `$this->artisan('app:marquer-factures-en-retard')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (13) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
3. ->assertSuccessful()
4. $this->assertSame(FacturesPasseesEnRetard::class, $notification->type)
5. $this->assertSame('Boutique A : 2 factures passées en retard', $notification->data['title'])
6. $this->assertSame("Échéance dépassée sans règlement complet : {$factureA1->numero}, {$factureA2->numero}.", $notification->data['body'])
7. $this->assertSame($magasinA->id, $notification->data['magasin_id'])
8. $this->assertSame(FactureResource::getUrl('index', ['tableFilters' => ['statut' => ['value' => 'en_retard']]], panel: 'app', tenant: $magasinA), $notification->data['actions'][0]['url'],)
9. $this->assertSame(0, $vendeurA->notifications()->count())
10. $this->assertSame('Boutique B : 1 facture passée en retard', $notificationDeB->data['title'])
11. $this->assertSame("Échéance dépassée sans règlement complet : {$factureB->numero}.", $notificationDeB->data['body'])
12. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
13. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_aucune_notification_quand_aucune_facture_ne_passe_en_retard`

- **Ligne** : 205
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : fabriques : `User` ; aides : `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFacture($magasin, 3)` ; `$this->artisan('app:marquer-factures-en-retard')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertSuccessful()
3. ->assertSuccessful()
4. $this->assertSame(0, $proprietaire->notifications()->count())
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_facture_en_retard_payee_en_partie_reste_en_retard_sans_nouvelle_notification`

- **Ligne** : 222
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : fabriques : `User` ; aides : `ouvrirUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-10-01 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-02 00:15:00'))` ; `$this->travelTo(self::aParis('2026-10-02 15:00:00'))` ; `$this->travelTo(self::aParis('2026-10-03 00:15:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFacture($magasin, 0)` ; `$this->artisan('app:marquer-factures-en-retard')` ; `app(TenantContext::class)` ; `->set($magasin)` ; `app(EnregistrerPaiementAction::class)` ; `->handle(self::auteur(), $facture->client, [ 'mode_paiement' => ModePaiement::Especes, 'montant' => 20, 'recu_le' => Calendrier::deParis()->aujourdhu…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertSuccessful()
3. $this->assertSame(StatutFacture::EnRetard, $facture->fresh()->statut)
4. ->assertSuccessful()
5. $this->assertSame(1, $proprietaire->notifications()->count())
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_notification_nomme_les_dix_premieres_factures_et_compte_les_autres`

- **Ligne** : 251
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : fabriques : `User` ; aides : `ouvrirUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-10-01 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-04 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFacture($magasin, 0)` ; `$this->artisan('app:marquer-factures-en-retard')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertSuccessful()
3. $this->assertSame('Ma Boutique : 11 factures passées en retard', $notification->data['title'])
4. $this->assertSame('Échéance dépassée sans règlement complet : '.$numeros->take(10)->implode(', ').' et 1 autre(s).', $notification->data['body'])
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_facture_payee_pendant_le_passage_en_retard_n_est_pas_annoncee`

- **Ligne** : 273
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : fabriques : `User` ; aides : `ouvrirUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-10-01 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-06 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFacture($magasin, 0)` ; `app(TenantContext::class)` ; `$this->artisan('app:marquer-factures-en-retard')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->expectsOutput('1 facture(s) passée(s) au statut en_retard.')
3. ->assertSuccessful()
4. $this->assertSame([StatutFacture::Payee, StatutFacture::EnRetard], [$payee->fresh()->statut, $enRetard->fresh()->statut])
5. $this->assertSame('Ma Boutique : 1 facture passée en retard', $notification->data['title'])
6. $this->assertSame("Échéance dépassée sans règlement complet : {$enRetard->numero}.", $notification->data['body'])
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_traite_plusieurs_magasins_independamment`

- **Ligne** : 294
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : fabriques : `Magasin` ; horloge : `$this->travelTo(self::aParis('2026-10-01 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-02 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFacture($magasinA, 0)` ; `$this->emettreFacture($magasinB, 0)` ; `$this->artisan('app:marquer-factures-en-retard')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. ->assertSuccessful()
2. $this->assertSame(StatutFacture::EnRetard, $factureA->fresh()->statut)
3. $this->assertSame(StatutFacture::EnRetard, $factureB->fresh()->statut)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
