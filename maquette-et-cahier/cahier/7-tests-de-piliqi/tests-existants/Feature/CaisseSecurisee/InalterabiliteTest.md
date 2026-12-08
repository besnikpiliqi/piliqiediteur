# `tests/Feature/CaisseSecurisee/InalterabiliteTest.php`

- **Sort du fichier** : adapter
- **Module** : 6 (18)
- **Objet** : Caisse sécurisée : registre, signature, JET, intégrité.
- **Tests** : 18 ; **assertions** (développées dans les aides) : 96 ; sorts : adapter 18

## `test_une_facture_emise_ne_se_modifie_plus`

- **Ligne** : 102
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp, DataProvider ; fabriques : `Magasin`, `Client` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettre(Client::factory()->create())`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertThrows(fn () => $facture->forceFill($attributs)->save(), DonneeFiscaleInalterableException::class, "Une facture ou un ticket émis ne se modifie plus : seul son statut de règlement évolue, et une correction passe par un avoir. Modification refusée : {$colonne}.",)
2. $this->assertSame($avant, $this->ligneEnBase('factures', $facture->id))
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_copie_chargee_avant_l_emission_ne_reecrit_pas_la_facture_emise`

- **Ligne** : 122
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client` ; aides : `produit()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerFactureAction::class)` ; `->handle(self::auteur(), Client::factory()->create(), [['produit_id' => $this->produit()->id, 'quantite' => 1]])` ; `app(EmettreFactureAction::class)` ; `->handle(self::auteur(), $brouillon)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertThrows(fn () => $copieDuBrouillon->forceFill(['notes' => 'Réécrite après coup'])->save(), DonneeFiscaleInalterableException::class, 'Modification refusée : notes.')
2. $this->assertNull($brouillon->fresh()->notes)
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_facture_emise_ne_se_supprime_pas`

- **Ligne** : 133
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettre(Client::factory()->create())`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertThrows(fn () => $facture->delete(), DonneeFiscaleInalterableException::class, 'Une facture ou un ticket émis ne se modifie plus : seul son statut de règlement évolue, et une correction passe par un avoir. Suppression refusée.')
2. $this->assertModelExists($facture)
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_lignes_d_une_facture_emise_ne_se_modifient_ni_ne_se_suppriment_ni_ne_s_ajoutent`

- **Ligne** : 170
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp, DataProvider ; fabriques : `Magasin`, `Client` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettre(Client::factory()->create())`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertThrows(fn () => $ecriture($facture), DonneeFiscaleInalterableException::class, "Les lignes d'une facture ou d'un ticket émis ne se modifient plus : une correction passe par un avoir. {$refus}")
2. $this->assertEquals($avant, DB::table('lignes_facture')->get()->all())
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_avoir_emis_et_ses_lignes_ne_se_modifient_ni_ne_se_suppriment`

- **Ligne** : 197
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp, DataProvider ; fabriques : `Magasin`, `Client` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettre($client)` ; `app(EnregistrerAvoirAction::class)` ; `->handle(self::auteur(), $client, [['ligne_facture_id' => $facture->lignes->sole()->id, 'quantite' => 1]], 'Article abîmé')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertThrows(fn () => $ecriture($avoir), DonneeFiscaleInalterableException::class, $refus)
2. $this->assertEquals($avant, [DB::table('avoirs')->get()->all(), DB::table('lignes_avoir')->get()->all()])
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_base_refuse_de_reecrire_une_facture_emise`

- **Ligne** : 233
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp, DataProvider ; fabriques : `Magasin`, `Client` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettre(Client::factory()->create())` ; `DB::table('factures')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('factures')->where('id', $facture->id)->update([$colonne => $valeur])), QueryException::class, GardesDesDocumentsEmis::refusDeModification('factures'))
2. $this->assertSame($avant, $this->ligneEnBase('factures', $facture->id))
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_base_refuse_de_supprimer_une_facture_emise_ou_de_toucher_a_ses_lignes`

- **Ligne** : 248
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettre(Client::factory()->create())` ; `DB::table('factures')` ; `DB::table('lignes_facture')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('factures')->where('id', $facture->id)->delete()), QueryException::class, GardesDesDocumentsEmis::refusDeSuppression('factures'))
2. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('lignes_facture')->where('id', $ligne->id)->delete()), QueryException::class, $refusSurUneLigne)
3. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('lignes_facture')->where('id', $ligne->id)->update(['montant_ttc' => '600.00'])), QueryException::class, $refusSurUneLigne)
4. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('lignes_facture')->where('id', $ligne->id)->update(['quantite' => 30])), QueryException::class, $refusSurUneLigne)
5. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('lignes_facture')->insert(Arr::except((array) DB::table('lignes_facture')->where('id', $ligne->id)->first(), ['id']))), QueryException::class, $refusSurUneLigne)
6. $this->assertSame($avant, $this->instantaneDesTables('factures', 'lignes_facture'))
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_base_refuse_de_supprimer_ou_de_reecrire_un_avoir_emis_et_ses_lignes`

- **Ligne** : 268
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client` ; aides : `produit()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(EnregistrerAvoirAction::class)` ; `->handle(self::auteur(), $client, [['ligne_facture_id' => $ticket->lignes->sole()->id, 'quantite' => 1]], 'Article abîmé')` ; `DB::table('avoirs')` ; `DB::table('lignes_avoir')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertSame(0, DB::table('avoir_allocations')->where('avoir_id', $avoir->id)->count())
2. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('avoirs')->where('id', $avoir->id)->delete()), QueryException::class, GardesDesDocumentsEmis::refusDeSuppression('avoirs'))
3. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('avoirs')->where('id', $avoir->id)->update(['motif' => 'Réécrit après coup'])), QueryException::class, GardesDesDocumentsEmis::refusDeModification('avoirs'))
4. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('lignes_avoir')->where('id', $ligne->id)->update(['montant_ttc' => '1.00'])), QueryException::class, $refusSurUneLigne)
5. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('lignes_avoir')->where('id', $ligne->id)->delete()), QueryException::class, $refusSurUneLigne)
6. $this->assertSame($avant, $this->instantaneDesTables('avoirs', 'lignes_avoir'))
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_base_laisse_evoluer_le_statut_d_un_document_emis_et_ecrire_un_brouillon`

- **Ligne** : 292
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client (professionnel)`, `Client` ; aides : `produit()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettre(Client::factory()->professionnel()->create())` ; `app(CreerFactureAction::class)` ; `->handle(self::auteur(), Client::factory()->create(), [['produit_id' => $this->produit()->id, 'quantite' => 1]])` ; `DB::table('factures')` ; `DB::table('lignes_facture')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertSame(StatutFacture::EnRetard, $facture->fresh()?->statut)
2. $this->assertModelMissing($brouillon)
3. $this->assertSame(0, DB::table('lignes_facture')->where('facture_id', $brouillon->id)->count())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_base_refuse_de_modifier_ou_de_supprimer_une_cloture_faite`

- **Ligne** : 356
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp, DataProvider ; fabriques : `Magasin` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->cloturerLaJourneeDu9Octobre()` ; `DB::table('clotures_caisse')` ; `DB::statement('SET CONSTRAINTS '.GardesDesClotures::DECLENCHEUR.' IMMEDIATE')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('clotures_caisse')->where('id', $cloture->id)->update([$colonne => $nouvelleValeur])), QueryException::class, 'clotures_caisse : table en ajout seul, modification refusée')
2. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('clotures_caisse')->where('id', $cloture->id)->delete()), QueryException::class, 'clotures_caisse : table en ajout seul, suppression refusée')
3. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('clotures_caisse')->truncate()), QueryException::class, 'clotures_caisse : table en ajout seul, vidage refusé')
4. $this->assertSame($avant, $this->ligneEnBase('clotures_caisse', $cloture->id))
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_base_refuse_qu_un_document_sorte_de_son_ticket_z`

- **Ligne** : 377
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client` ; aides : `produit()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-10 08:00:00'))` ; `$this->travelTo(self::aParis('2026-10-11 08:00:00'))` ; `$this->travelTo(self::aParis('2026-10-11 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `app(EnregistrerAvoirAction::class)` ; `->handle(self::auteur(), $client, [['ligne_facture_id' => $ticket->lignes->sole()->id, 'quantite' => 1]], 'Article abîmé')` ; `app(CloturerCaisseAction::class)` ; `->handle(self::auteur(), $magasin, '2026-10-09')` ; `->handle(self::auteur(), $magasin, '2026-10-10')` ; `DB::table($table)` ; `DB::table('factures')` ….
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (11) :

~~~~~
1. $this->assertSame([$zDu9->id, $zDu9->id, null], [$ticket->fresh()?->cloture_caisse_id, $avoir->fresh()?->cloture_caisse_id, $ticketOuvert->fresh()?->cloture_caisse_id])
2. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table($table)->where('id', $id)->update(['cloture_caisse_id' => $autreTicketZ])), QueryException::class, "{$table}.cloture_caisse_id : valeur figée, changement refusé")
3. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('factures')->where('id', $ticketOuvert->id)->update(['cloture_caisse_id' => $zDu9->id])), QueryException::class, 'factures.cloture_caisse_id : valeur refusée sur cette ligne')
4. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('factures')->where('id', $ticketOuvert->id)->update(['cloture_caisse_id' => $zDAilleurs])), QueryException::class, 'factures.cloture_caisse_id : valeur refusée sur cette ligne')
5. $this->assertSame($avant, $this->instantaneDesTables('factures', 'avoirs'))
6. $this->assertSame('23503', $refus->errorInfo[0] ?? null, $refus->getMessage()) ⟵ TestCase::assertRefuseeParLaCleDuMagasin()
7. $this->assertStringContainsString("\"{$table}_magasin_id_{$colonne}_foreign\"", (string) ($refus->errorInfo[2] ?? '')) ⟵ TestCase::assertRefuseeParLaCleDuMagasin()
8. $this->fail("La clé de {$table}.{$colonne} accepte une ligne d'un autre magasin.") ⟵ TestCase::assertRefuseeParLaCleDuMagasin()
9. $this->assertRefuseeParLaCleDuMagasin(fn () => DB::table('factures')->where('id', $ticketOuvert->id)->update(['cloture_caisse_id' => $zDAilleurs]), 'factures', 'cloture_caisse_id')
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_base_refuse_un_ticket_z_sans_sa_cloture_signee`

- **Ligne** : 415
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `DB::statement('SET CONSTRAINTS clotures_caisse_signee IMMEDIATE')` ; `$this->cloturerLaJourneeDu9Octobre()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertThrows($this->dansUnPointDeSauvegarde(function () use ($magasin, $verifierMaintenant): void { $this->insererUnFauxTicketZ($magasin, '2026-10-09', 'Z-LYON1-2026-000001', self::aParis('2026-10-09 21:00:00')); $verifierMaintenant(); }), QueryException::class, GardesDesClotures::REFUS_SANS_CLOTURE_SIGNEE)
2. $this->assertTrue($verifierMaintenant())
3. $this->assertSame(1, ClotureCaisse::query()->count())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_statut_de_reglement_d_une_facture_emise_evolue_encore`

- **Ligne** : 436
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client (professionnel)` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-08 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettre($client)` ; `app(EnregistrerPaiementAction::class)` ; `->handle(self::auteur(), $client, ['mode_paiement' => ModePaiement::Virement->value, 'montant' => $montant, 'recu_le' => Calendrier::deParis()->aujou…` ; `$this->artisan('app:marquer-factures-en-retard')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. ->assertSuccessful()
2. $this->assertSame([StatutFacture::PartiellementPayee, StatutFacture::EnRetard, StatutFacture::Payee], [$partiellementPayee, $enRetard, $facture->fresh()->statut])
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_brouillon_se_modifie_et_se_supprime`

- **Ligne** : 464
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client` ; aides : `produit()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerFactureAction::class)` ; `->handle(self::auteur(), Client::factory()->create(), [['produit_id' => $this->produit()->id, 'quantite' => 1]])` ; `app(ModifierFactureAction::class)` ; `->handle(self::auteur(), $brouillon, $autreClient, [['produit_id' => $this->produit()->id, 'quantite' => 4]], ['notes' => 'Quatre articles'])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertSame([$autreClient->id, 'Quatre articles', 4], [$modifie->client_id, $modifie->notes, $modifie->lignes->sole()->quantite])
2. $this->assertModelMissing($brouillon)
3. $this->assertDatabaseCount('lignes_facture', 0)
4. $this->assertSame([['evenement', '260'], ['evenement', '323'], ['evenement', '320']], EnregistrementFiscal::query()->orderBy('id')->get()->map(fn (EnregistrementFiscal $enregistrement): array => [$enregistrement->chaine->value, $enregistrement->type])->all(),)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_modele_refuse_de_modifier_ou_de_supprimer_un_paiement_ou_une_imputation`

- **Ligne** : 514
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp, DataProvider ; fabriques : `Magasin` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->reglerEtCorrigerUneFacture()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertThrows(fn () => $donnee->forceFill([$montant => '1.00'])->save(), DonneeFiscaleInalterableException::class, "{$regle} Modification refusée : {$montant}.")
2. $this->assertThrows(fn () => $modele::query()->sole()->delete(), DonneeFiscaleInalterableException::class, "{$regle} Suppression refusée.")
3. $this->assertSame($avant, $this->ligneEnBase($table, $donnee->id))
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_base_refuse_de_modifier_ou_de_supprimer_un_paiement_ou_une_imputation`

- **Ligne** : 538
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp, DataProvider ; fabriques : `Magasin` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->reglerEtCorrigerUneFacture()` ; `DB::table($table)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table($table)->where('id', $id)->update([$montant => '1.00'])), QueryException::class, "{$table} : table en ajout seul, modification refusée")
2. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table($table)->where('id', $id)->delete()), QueryException::class, "{$table} : table en ajout seul, suppression refusée")
3. $this->assertSame($avant, $this->ligneEnBase($table, $id))
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_aucune_cle_ne_propage_ni_n_efface_la_suppression_d_un_magasin_ou_d_un_compte`

- **Ligne** : 562
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `DB::select(<<<'SQL' select s.relname as table_source, c.conname as nom, c.confdeltype as suppression, t.relname as cible from pg_constraint c join pg…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertGreaterThan(90, count($cles), 'Le catalogue doit décrire les clés vers les magasins et les comptes.')
2. $this->assertSame([], $permissives, 'Ces clés propagent ou effacent la suppression d\'un magasin ou d\'un compte.')
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_fiche_que_reference_une_facture_emise_ne_se_supprime_pas_definitivement`

- **Ligne** : 600
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp, DataProvider ; fabriques : `Magasin`, `Service (auPrixDe)`, `Client` ; aides : `membre()`, `produit()`, `responsableDeTest()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `app(CreerFactureAction::class)` ; `->handle($this->membre($magasin, RoleMagasin::Vendeur), Client::factory()->create(), [ ['produit_id' => $this->produit()->id, 'quantite' => 1], ['ser…` ; `app(EmettreFactureAction::class)` ; `->handle($this->responsableDeTest($magasin), $brouillon)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => $referencee->newQueryWithoutScopes()->whereKey($referencee->getKey())->delete()), QueryException::class)
2. $this->assertModelExists($referencee)
3. $this->assertSame($facture->numero, $facture->fresh()->numero)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
