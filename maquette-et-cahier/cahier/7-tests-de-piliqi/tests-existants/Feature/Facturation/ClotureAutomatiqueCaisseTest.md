# `tests/Feature/Facturation/ClotureAutomatiqueCaisseTest.php`

- **Sort du fichier** : adapter
- **Module** : 6 (15)
- **Objet** : Ventes, factures, avoirs, paiements, caisse et clôtures.
- **Tests** : 15 ; **assertions** (développées dans les aides) : 82 ; sorts : adapter 14, garder 1

## `test_cloture_la_veille_pour_un_magasin_qui_ne_la_pas_fait_lui_meme`

- **Ligne** : 107
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Magasin` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFactureHier($magasin)` ; `$this->artisan('app:cloturer-caisses-automatiquement')` ; `app(TenantContext::class)` ; `->set($magasin)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. ->assertSuccessful()
2. $this->assertSame(1, ClotureCaisse::query()->count())
3. $this->assertNotNull($facture->fresh()->cloture_caisse_id)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_cloture_meme_si_le_vendeur_na_pas_ferme_sa_caisse_personnelle`

- **Ligne** : 127
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Magasin`, `Client`, `Produit` ; aides : `vendeurDeLaPremiereHeure()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 15:00:00'))` ; `$this->travelTo(self::aParis('2026-10-08 15:00:00'))` ; comptes : `$this->actingAs($vendeur)`.
- **Geste** : `app(TenantContext::class)` ; `->set($magasin)` ; `app(CreerFactureAction::class)` ; `->handle(self::auteur(), $client, [ ['produit_id' => $produit->id, 'quantite' => 1], ])` ; `app(EmettreFactureAction::class)` ; `->handle(self::auteur(), $facture)` ; `app(VerificateurCaissesPersonnelles::class)` ; `$this->artisan('app:cloturer-caisses-automatiquement')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertTrue(app(VerificateurCaissesPersonnelles::class)->vendeursAvecCaisseOuverte('2026-10-08')->contains('id', $vendeur->id))
2. ->assertSuccessful()
3. $this->assertSame(1, ClotureCaisse::query()->count())
4. $this->assertNotNull($facture->fresh()->cloture_caisse_id)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_ne_reclôture_pas_un_magasin_deja_cloture_manuellement`

- **Ligne** : 157
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Magasin` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFactureHier($magasin)` ; `app(TenantContext::class)` ; `->set($magasin)` ; `app(CloturerCaisseAction::class)` ; `->handle(self::auteur(), $magasin, '2026-10-08')` ; `$this->artisan('app:cloturer-caisses-automatiquement')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. ->assertSuccessful()
2. $this->assertSame(1, ClotureCaisse::query()->count(), 'Une seule clôture doit exister pour la veille.')
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_ne_cloture_jamais_le_jour_meme`

- **Ligne** : 171
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Magasin` ; horloge : `$this->travelTo(self::aParis('2026-10-08 15:00:00'))` ; `$this->travelTo(self::aParis('2026-10-09 15:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreUneVente($magasin)` ; `$this->artisan('app:cloturer-caisses-automatiquement')` ; `app(TenantContext::class)` ; `->set($magasin)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. ->assertSuccessful()
2. $this->assertSame(['2026-10-08', 1], [$cloture->date_cloture, $cloture->nombre_ventes])
3. $this->assertSame($cloture->id, $venteDHier->fresh()->cloture_caisse_id)
4. $this->assertNull($venteDuJour->fresh()->cloture_caisse_id, 'La vente du jour même ne doit pas être incluse dans la clôture de la veille.')
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_aucune_journee_n_est_cloturee_avant_la_premiere_vente`

- **Ligne** : 194
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Magasin` ; horloge : `$this->travelTo(self::aParis('2026-10-09 15:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreUneVente($magasinVendantAujourdHui)` ; `$this->artisan('app:cloturer-caisses-automatiquement')` ; `app(TenantContext::class)` ; `->set($magasin)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. ->assertSuccessful()
2. $this->assertSame(0, ClotureCaisse::query()->count())
3. $this->assertFalse(SequenceDocument::query()->where('magasin_id', $magasin->id)->where('type_document', TypeDocument::ClotureCaisse->value)->exists())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_a_minuit_heure_de_paris_cloture_la_journee_qui_vient_de_finir`

- **Ligne** : 215
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Magasin`, `Client`, `Produit` ; horloge : `$this->travelTo(self::enUtc('2026-07-14 21:30:00'))` ; `$this->travelTo(self::enUtc('2026-07-14 22:00:30'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `->set($magasin)` ; `app(CreerFactureAction::class)` ; `->handle(self::auteur(), $client, [ ['produit_id' => $produit->id, 'quantite' => 1], ])` ; `app(EmettreFactureAction::class)` ; `->handle(self::auteur(), $facture)` ; `$this->artisan('app:cloturer-caisses-automatiquement')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. ->assertSuccessful()
2. $this->assertSame('2026-07-14', $cloture->date_cloture)
3. $this->assertSame($cloture->id, $facture->fresh()->cloture_caisse_id)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_cloture_automatique_part_a_minuit_heure_de_paris`

- **Ligne** : 236
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : `$this->travelTo(self::enUtc('2026-07-14 22:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->artisan('schedule:list')` ; `app(Schedule::class)`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (4) :

~~~~~
1. ->assertSuccessful()
2. $this->assertTrue($evenementsDus->contains(fn (Event $evenement): bool => str_contains((string) $evenement->command, 'app:cloturer-caisses-automatiquement')))
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_magasin_suspendu_est_cloture`

- **Ligne** : 252
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Magasin` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFactureHier($magasin)` ; `$this->artisan('app:cloturer-caisses-automatiquement')` ; `app(TenantContext::class)` ; `->set($magasin)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. ->assertSuccessful()
2. $this->assertSame(1, ClotureCaisse::query()->count())
3. $this->assertNotNull($facture->fresh()->cloture_caisse_id)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_traite_plusieurs_magasins_independamment`

- **Ligne** : 265
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Magasin` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFactureHier($magasinA)` ; `$this->emettreFactureHier($magasinB)` ; `$this->artisan('app:cloturer-caisses-automatiquement')` ; `app(TenantContext::class)` ; `->set($magasinA)` ; `->set($magasinB)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. ->assertSuccessful()
2. $this->assertSame(1, ClotureCaisse::query()->count())
3. $this->assertSame(1, ClotureCaisse::query()->count())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_cloture_du_31_decembre_est_numerotee_dans_la_serie_de_son_annee`

- **Ligne** : 286
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Magasin` ; horloge : `$this->travelTo(self::aParis('2026-12-31 18:00:00'))` ; `$this->travelTo(self::aParis('2027-01-01 00:00:00'))` ; `$this->travelTo(self::aParis('2027-01-02 00:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->vendreUnTicketDe12Euros($magasin)` ; `$this->artisan('app:cloturer-caisses-automatiquement')` ; `app(TenantContext::class)` ; `->set($magasin)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. ->assertSuccessful()
2. ->assertSuccessful()
3. $this->assertSame([['2026-12-31', 'Z-MABOUT-2026-000001', '12.00'], ['2027-01-01', 'Z-MABOUT-2027-000001', '0.00']], ClotureCaisse::query()->orderBy('date_cloture')->get()->map(fn (ClotureCaisse $cloture): array => [$cloture->date_cloture, $cloture->numero, $cloture->total_ttc])->all(),)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_rattrape_dans_l_ordre_les_journees_que_la_commande_a_manquees`

- **Ligne** : 309
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Magasin` ; horloge : `$this->travelTo(self::aParis('2026-10-05 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-06 00:00:00'))` ; `$this->travelTo(self::aParis('2026-10-07 15:00:00'))` ; `$this->travelTo(self::aParis('2026-10-09 00:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->vendreUnTicketDe12Euros($magasin)` ; `$this->artisan('app:cloturer-caisses-automatiquement')` ; `app(TenantContext::class)` ; `->set($magasin)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. ->assertSuccessful()
2. ->expectsOutputToContain('3 clôture(s) automatique(s) effectuée(s).')
3. ->assertSuccessful()
4. $this->assertSame([['2026-10-05', 'Z-MABOUT-2026-000001', '12.00'], ['2026-10-06', 'Z-MABOUT-2026-000002', '0.00'], ['2026-10-07', 'Z-MABOUT-2026-000003', '12.00'], ['2026-10-08', 'Z-MABOUT-2026-000004', '0.00']], $clotures->map(fn (ClotureCaisse $cloture): array => [$cloture->date_cloture, $cloture->numero, $cloture->total_ttc])->all(),)
5. $this->assertSame($clotures[2]->id, $venteDu7->fresh()->cloture_caisse_id)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_cloture_de_minuit_inscrit_l_evenement_50_sans_operateur`

- **Ligne** : 337
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Magasin` ; horloge : `$this->travelTo(self::aParis('2026-10-08 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-09 00:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->vendreUnTicketDe12Euros($magasin)` ; `$this->artisan('app:cloturer-caisses-automatiquement')` ; `app(TenantContext::class)` ; `->set($magasin)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. ->assertSuccessful()
2. $this->assertNull($evenement->contenuSigne()['operateur'])
3. $this->assertSame(['2026-10-08', 1, 1200], [$evenement->contenuSigne()['donnees']['details']['journee'], $evenement->contenuSigne()['donnees']['details']['nombre_ventes'], $evenement->contenuSigne()['donnees']['details']['total_ttc'],])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_chaque_journee_rattrapee_inscrit_son_evenement_50`

- **Ligne** : 360
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Magasin` ; horloge : `$this->travelTo(self::aParis('2026-10-05 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-08 00:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->vendreUnTicketDe12Euros($magasin)` ; `$this->artisan('app:cloturer-caisses-automatiquement')` ; `app(TenantContext::class)` ; `->set($magasin)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. ->assertSuccessful()
2. $this->assertSame([['2026-10-05', 'Z-MABOUT-2026-000001', 1200], ['2026-10-06', 'Z-MABOUT-2026-000002', 0], ['2026-10-07', 'Z-MABOUT-2026-000003', 0]], self::evenementsDeCloture()->map(fn (EnregistrementFiscal $evenement): array => [$evenement->contenuSigne()['donnees']['details']['journee'], $evenement->contenuSigne()['donnees']['details']['numero'], $evenement->contenuSigne()['donnees']['details']['total_ttc'],])->all(),)
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_clotures_commencent_le_jour_de_la_premiere_vente`

- **Ligne** : 385
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Magasin` ; horloge : `$this->travelTo(self::aParis('2026-10-01 09:00:00'))` ; `$this->travelTo(self::aParis("{$jour} 00:00:00"))` ; `$this->travelTo(self::aParis('2026-10-05 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-06 00:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->artisan('app:cloturer-caisses-automatiquement')` ; `app(TenantContext::class)` ; `->set($magasin)` ; `$this->vendreUnTicketDe12Euros($magasin)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. ->assertSuccessful()
2. ->assertSuccessful()
3. $this->assertSame(0, $avantLaPremiereVente)
4. $this->assertSame(['2026-10-05'], ClotureCaisse::query()->get()->map(fn (ClotureCaisse $cloture): string => $cloture->date_cloture)->all())
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_panne_d_un_magasin_n_empeche_pas_de_cloturer_les_autres`

- **Ligne** : 411
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Magasin` ; horloge : `$this->travelTo(self::aParis('2026-10-08 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-09 00:00:00'))` ; `$this->travelTo(self::aParis('2026-10-10 00:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->vendreUnTicketDe12Euros($magasinEnPanne)` ; `$this->vendreUnTicketDe12Euros($autreMagasin)` ; `$this->artisan('app:cloturer-caisses-automatiquement')` ; `app(TenantContext::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (10) :

~~~~~
1. ->expectsOutputToContain('1 clôture(s) automatique(s) effectuée(s).')
2. ->expectsOutputToContain('1 magasin(s) en échec, repris au prochain passage.')
3. ->assertFailed()
4. Exceptions::assertReported(RuntimeException::class)
5. $this->assertSame(1, app(TenantContext::class)->runAs($autreMagasin, fn (): int => ClotureCaisse::query()->count()))
6. $this->assertSame(0, app(TenantContext::class)->runAs($magasinEnPanne, fn (): int => ClotureCaisse::query()->count()))
7. ->assertSuccessful()
8. $this->assertSame(['2026-10-08', '2026-10-09'], app(TenantContext::class)->runAs($magasinEnPanne, fn (): array => ClotureCaisse::query()->orderBy('date_cloture')->get()->map(fn (ClotureCaisse $cloture): string => $cloture->date_cloture)->all()),)
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
