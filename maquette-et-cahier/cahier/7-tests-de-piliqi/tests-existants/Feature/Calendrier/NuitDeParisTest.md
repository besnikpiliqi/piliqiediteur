# `tests/Feature/Calendrier/NuitDeParisTest.php`

- **Sort du fichier** : adapter
- **Module** : 1 (20)
- **Objet** : Calendrier de chaque établissement et contenu signé.
- **Tests** : 20 ; **assertions** (développées dans les aides) : 104 ; sorts : adapter 20

## `test_une_vente_apres_minuit_a_paris_appartient_a_la_journee_de_paris`

- **Ligne** : 92
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Unit/Calendrier/CalendrierDesTerritoiresTest` · `test_minuit_de_chaque_territoire`
- **Données de départ** : préparation : DataProvider ; aides : `magasinActif()` ; horloge : `$this->travelTo($soir)` ; `$this->travelTo($nuit)` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->vendre(12)` ; `$this->vendre(30)` ; `app(CloturerCaisseAction::class)` ; `->handle(self::auteur(), $magasin, $veille)` ; `->handle(self::auteur(), $magasin, $jour)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ NuitDeParisTest::magasinActif() → TestCase::ouvrirUneSociete()
2. $this->assertSame([1, '12.00', 1, '30.00'], [$clotureDeLaVeille->nombre_ventes, $clotureDeLaVeille->total_ttc, $clotureDuJour->nombre_ventes, $clotureDuJour->total_ttc])
3. $this->assertSame([$clotureDeLaVeille->id, $clotureDuJour->id], [$venteDuSoir->fresh()->cloture_caisse_id, $venteDeLaNuit->fresh()->cloture_caisse_id])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_caisse_refuse_une_vente_apres_la_cloture_du_jour_de_paris`

- **Ligne** : 108
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Unit/Calendrier/CalendrierDesTerritoiresTest` · `test_minuit_de_chaque_territoire`
- **Données de départ** : préparation : DataProvider ; aides : `magasinActif()` ; horloge : `$this->travelTo($soir)` ; `$this->travelTo($nuit)` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->vendre(12)` ; `app(CloturerCaisseAction::class)` ; `->handle(self::auteur(), $magasin, $veille)` ; `->handle(self::auteur(), $magasin, $jour)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ NuitDeParisTest::magasinActif() → TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => $this->vendre(12), LogicException::class, 'La journée du '.Calendrier::afficherJour($jour, 'd/m/Y').' est clôturée : les ventes reprennent demain.')
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_cloture_automatique_clot_la_journee_de_paris_qui_vient_de_finir`

- **Ligne** : 123
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Unit/Calendrier/CalendrierDesTerritoiresTest` · `test_societe_et_journal_a_l_heure_de_paris`
- **Données de départ** : préparation : DataProvider ; aides : `magasinActif()` ; horloge : `$this->travelTo($soir)` ; `$this->travelTo($nuit)` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->vendre(12)` ; `$this->artisan('app:cloturer-caisses-automatiquement')` ; `app(TenantContext::class)` ; `->set($magasin)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ NuitDeParisTest::magasinActif() → TestCase::ouvrirUneSociete()
2. ->assertSuccessful()
3. $this->assertSame([$veille], ClotureCaisse::query()->get()->map(fn (ClotureCaisse $cloture): string => $cloture->date_cloture)->all())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_magasin_ferme_la_nuit_cloture_la_journee_de_paris`

- **Ligne** : 142
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Unit/Calendrier/CalendrierDesTerritoiresTest` · `test_societe_et_journal_a_l_heure_de_paris`
- **Données de départ** : préparation : DataProvider ; aides : `magasinActif()`, `proprietaireDe()` ; horloge : `$this->travelTo($soir)` ; `$this->travelTo($nuit)` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->vendre(12)` ; `$this->vendre(30)` ; `app(FermerMagasinAction::class)` ; `->handle($this->proprietaireDe($magasin), $magasin->fresh(), MotifFermeture::Temporaire, 'password')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ NuitDeParisTest::magasinActif() → TestCase::ouvrirUneSociete()
2. $this->assertSame([$veille, $jour], $clotures->map(fn (ClotureCaisse $cloture): string => $cloture->date_cloture)->all())
3. $this->assertSame($clotures->last()->id, $venteDeLaNuit->fresh()->cloture_caisse_id)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_caisse_personnelle_fermee_d_office_couvre_la_journee_de_paris`

- **Ligne** : 164
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Unit/Calendrier/CalendrierDesTerritoiresTest` · `test_societe_et_journal_a_l_heure_de_paris`
- **Données de départ** : aides : `magasinActif()`, `membre()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-10-25 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-25 23:59:59'))` ; `$this->travelTo(self::aParis('2026-10-26 00:00:00'))` ; `$this->travelTo(self::aParis('2026-10-26 00:01:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->vendre(12, $paul)` ; `$this->vendre(30, $paul)` ; `$this->artisan('app:cloturer-caisses-automatiquement')` ; `app(TenantContext::class)` ; `->set($magasin)` ; `Livewire::test(LesCaisses::class)` ; `->set('jour', '2026-10-26')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ NuitDeParisTest::magasinActif() → TestCase::ouvrirUneSociete()
2. ->assertSuccessful()
3. $this->assertSame([[$duJour->id], '12.00', ['especes' => '12.00']], [$releve->factures->modelKeys(), $releve->total_ttc, $releve->encaissements])
4. $this->assertSame($enUtc($attendu), $obtenu === null ? null : $enUtc($obtenu), $message) ⟵ TestCase::assertMemeInstant()
5. $this->assertMemeInstant(self::enUtc('2026-10-25 22:59:59'), $releve->jusqu_au)
6. $this->assertTrue(Facture::query()->nonFermeesParLeVendeur($paul->id)->whereKey($duLendemain->id)->exists())
7. ->assertSee('→ 25/10/2026 23:59')
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_paiement_recu_le_jour_de_paris_est_accepte_la_nuit`

- **Ligne** : 190
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Unit/Calendrier/CalendrierDesTerritoiresTest` · `test_societe_et_journal_a_l_heure_de_paris`
- **Données de départ** : préparation : DataProvider ; fabriques : `Client` ; aides : `magasinActif()` ; horloge : `$this->travelTo($soir)` ; `$this->travelTo($nuit)` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreUneFacture(Client::factory()->create(), 120)` ; `app(EnregistrerPaiementAction::class)` ; `->handle(self::auteur(), $facture->client, [ 'mode_paiement' => ModePaiement::Virement->value, 'montant' => 60, 'recu_le' => $recuLe, ], [['facture_i…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ NuitDeParisTest::magasinActif() → TestCase::ouvrirUneSociete()
2. $this->assertSame($jour, $paiement->recu_le)
3. $this->assertThrows(fn () => $payer($lendemain), LogicException::class, 'Un paiement ne peut pas être reçu à une date future.')
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_echeance_et_le_retard_se_comptent_en_jours_de_paris`

- **Ligne** : 215
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Unit/Calendrier/CalendrierDesTerritoiresTest` · `test_societe_et_journal_a_l_heure_de_paris`
- **Données de départ** : préparation : DataProvider ; fabriques : `Client` ; aides : `magasinActif()` ; horloge : `$this->travelTo($nuit)` ; `$this->travelTo(self::aParis("{$echeance} 23:30:00"))` ; `$this->travelTo(self::aParis(Calendrier::ajouterJours($echeance, 1).' 00:30:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreUneFacture(Client::factory()->create(['delai_paiement_jours' => 30]), 120)` ; `$this->artisan('app:marquer-factures-en-retard')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ NuitDeParisTest::magasinActif() → TestCase::ouvrirUneSociete()
2. $this->assertSame($echeance, $facture->date_echeance)
3. ->assertSuccessful()
4. $this->assertSame(StatutFacture::Emise, $facture->fresh()->statut)
5. ->assertSuccessful()
6. $this->assertSame(StatutFacture::EnRetard, $facture->fresh()->statut)
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_relances_comptent_les_jours_depuis_la_derniere_relance_en_jours_de_paris`

- **Ligne** : 238
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Unit/Calendrier/CalendrierDesTerritoiresTest` · `test_societe_et_journal_a_l_heure_de_paris`
- **Données de départ** : préparation : DataProvider ; fabriques : `Client` ; aides : `magasinActif()` ; horloge : `$this->travelTo(self::aParis("{$veille} 10:00:00"))` ; `$this->travelTo($nuit)` ; `$this->travelTo(self::aParis(Calendrier::ajouterJours($jour, 6).' 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreUneFacture(Client::factory()->create(['email' => 'client@exemple.fr', 'delai_paiement_jours' => 0]), 120)` ; `app(EnvoyerDocumentAction::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ NuitDeParisTest::magasinActif() → TestCase::ouvrirUneSociete()
2. $this->assertSame(6, $facture->fresh()->joursDepuisLaDerniereRelance())
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_devis_expire_le_lendemain_de_sa_validite_a_paris`

- **Ligne** : 257
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Unit/Calendrier/CalendrierDesTerritoiresTest` · `test_societe_et_journal_a_l_heure_de_paris`
- **Données de départ** : préparation : DataProvider ; fabriques : `Produit`, `Client` ; aides : `magasinActif()` ; horloge : `$this->travelTo(self::aParis("{$veille} 10:00:00"))` ; `$this->travelTo($soir)` ; `$this->travelTo($nuit)` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(EmettreDevisAction::class)` ; `->handle(self::auteur(), app(CreerDevisAction::class)->handle(self::auteur(), Client::factory()->create(), [['produit_id' => $produit->id, 'quantite'…` ; `app(CreerDevisAction::class)` ; `->handle(self::auteur(), Client::factory()->create(), [['produit_id' => $produit->id, 'quantite' => 1]], ['date_validite' => $veille])` ; `$this->artisan('app:expirer-devis')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ NuitDeParisTest::magasinActif() → TestCase::ouvrirUneSociete()
2. ->assertSuccessful()
3. $this->assertSame(StatutDevis::Envoye, $devis->fresh()->statut)
4. ->assertSuccessful()
5. $this->assertSame(StatutDevis::Expire, $devis->fresh()->statut)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_huit_series_de_numeros_prennent_l_annee_de_paris`

- **Ligne** : 279
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Unit/Calendrier/CalendrierDesTerritoiresTest` · `test_societe_et_journal_a_l_heure_de_paris`
- **Données de départ** : fabriques : `Produit`, `Fournisseur`, `Client (professionnel)` ; aides : `magasinActif()` ; horloge : `$this->travelTo(self::enUtc('2026-12-31 23:30:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ValiderInventaireOuvertureAction::class)` ; `->handle(self::auteur(), app(CreerInventaireOuvertureAction::class)->handle(self::auteur(), [ ['produit' => ['nom' => 'Carnet A5', 'reference' => 'CA…` ; `app(CreerInventaireOuvertureAction::class)` ; `->handle(self::auteur(), [ ['produit' => ['nom' => 'Carnet A5', 'reference' => 'CARNET-A5', 'prix_vente_ttc' => '4.90', 'taux_tva' => '20'], 'quantit…` ; `app(ValiderFactureAchatAction::class)` ; `->handle(self::auteur(), app(CreerFactureAchatAction::class)->handle(self::auteur(), Fournisseur::factory()->create(), [ ['produit_id' => $produit->i…` ; `app(CreerFactureAchatAction::class)` ; `->handle(self::auteur(), Fournisseur::factory()->create(), [ ['produit_id' => $produit->id, 'quantite' => 5, 'prix_unitaire_ht' => 10], ], ['date_fac…` ….
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ NuitDeParisTest::magasinActif() → TestCase::ouvrirUneSociete()
2. $this->assertSame(['INV-LYON1-2027-000001', 'FA-LYON1-2027-000001', 'AF-LYON1-2027-000001', 'TK-LYON1-2027-000001', 'FAC-LYON1-2027-000001', 'AV-LYON1-2027-000001', 'DEV-LYON1-2027-000001', 'Z-LYON1-2027-000001'], [$inventaire->numero, $factureAchat->numero, $avoirFournisseur->numero, $ticket->numero, $facture->numero, $avoir->numero, $devis->numero, $cloture->numero],)
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_pied_des_e_mails_porte_l_annee_de_paris`

- **Ligne** : 308
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Unit/Calendrier/CalendrierDesTerritoiresTest` · `test_societe_et_journal_a_l_heure_de_paris`
- **Données de départ** : horloge : `$this->travelTo(self::enUtc('2026-12-31 23:30:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (6) :

~~~~~
1. $mail->assertSeeInHtml('© 2027')
2. ->assertSeeInText('© 2027')
3. ->assertDontSeeInHtml('© 2026')
4. ->assertDontSeeInText('© 2026')
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_consultation_vies_compte_pour_son_jour_de_paris`

- **Ligne** : 322
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Unit/Calendrier/CalendrierDesTerritoiresTest` · `test_societe_et_journal_a_l_heure_de_paris`
- **Données de départ** : préparation : DataProvider ; fabriques : `Client (etranger)` ; aides : `magasinActif()` ; horloge : `$this->travelTo($nuit)` ; `$this->travelTo(self::aParis("{$jour} 10:00:00"))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreUneLivraisonIntracommunautaire($allemand, $jour)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ NuitDeParisTest::magasinActif() → TestCase::ouvrirUneSociete()
2. $this->assertSame([[], [$consultation->id]], [ConsultationVies::query()->duJour(Calendrier::deParis(), $veille)->pluck('id')->all(), ConsultationVies::query()->duJour(Calendrier::deParis(), $jour)->pluck('id')->all()])
3. $this->assertSame($consultation->id, $facture->consultation_vies_id)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_delai_des_preuves_d_exoneration_se_compte_en_jours_de_paris`

- **Ligne** : 341
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Unit/Calendrier/CalendrierDesTerritoiresTest` · `test_societe_et_journal_a_l_heure_de_paris`
- **Données de départ** : fabriques : `Client (etranger)` ; aides : `magasinActif()` ; horloge : `$this->travelTo(self::aParis('2026-10-12 10:00:00'))` ; `$this->travelTo(self::enUtc('2026-11-10 22:30:00'))` ; `$this->travelTo(self::enUtc('2026-11-10 23:30:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreUneLivraisonIntracommunautaire($allemand, '2026-10-12')` ; `app(PreuvesRequises::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ NuitDeParisTest::magasinActif() → TestCase::ouvrirUneSociete()
2. $this->assertStringEndsWith('attendue au plus tard le 10/11/2026', $attestation())
3. $this->assertStringEndsWith('attendue au plus tard le 10/11/2026 : délai dépassé', $attestation())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_apercus_de_la_semaine_du_mois_et_de_l_annee_commencent_a_minuit_de_paris`

- **Ligne** : 375
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Unit/Calendrier/CalendrierDesTerritoiresTest` · `test_minuit_de_chaque_territoire`
- **Données de départ** : préparation : DataProvider ; aides : `magasinActif()`, `responsableDeTest()` ; horloge : `$this->travelTo($soir)` ; `$this->travelTo($nuit)` ; comptes : `$this->actingAs(self::responsableDeTest($magasin))`.
- **Geste** : `$this->vendre(12)` ; `$this->vendre(30)` ; `Livewire::test(FacturesApercu::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A10 : le texte vérifié devient le message du catalogue de la maquette, celui de l'entrée du cahier (`messages-fr.json`).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ NuitDeParisTest::magasinActif() → TestCase::ouvrirUneSociete()
2. ->assertSeeInOrder([$periode, '25,00 € HT', '30,00 € TTC · 1 facture'])
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_filtre_du_journal_des_evenements_compte_les_jours_de_paris`

- **Ligne** : 393
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Unit/Calendrier/CalendrierDesTerritoiresTest` · `test_societe_et_journal_a_l_heure_de_paris`
- **Données de départ** : préparation : DataProvider ; aides : `magasinActif()`, `proprietaireDe()` ; horloge : `$this->travelTo($soir)` ; `$this->travelTo($nuit)` ; comptes : `$this->actingAs($this->proprietaireDe($magasin))`.
- **Geste** : `DB::transaction(fn (): EnregistrementFiscal => app(RegistreFiscal::class)->journaliser(CodeEvenement::ExportDeDonnees))` ; `app(RegistreFiscal::class)` ; `Livewire::test(ListEnregistrementsFiscaux::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ NuitDeParisTest::magasinActif() → TestCase::ouvrirUneSociete()
2. ->assertCanSeeTableRecords([$deLaNuit])
3. ->assertCanNotSeeTableRecords([$duSoir])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_limite_de_comptes_crees_par_jour_compte_les_jours_de_paris`

- **Ligne** : 414
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Unit/Calendrier/CalendrierDesTerritoiresTest` · `test_societe_et_journal_a_l_heure_de_paris`
- **Données de départ** : préparation : DataProvider ; fabriques : `User (membreDe)` ; aides : `magasinActif()`, `proprietaireDe()` ; horloge : `$this->travelTo($soir)` ; `$this->travelTo($nuit)` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerMembreAction::class)` ; `->handle($proprietaire, $magasin, ['name' => 'De trop'], RoleMagasin::Vendeur)` ; `->handle($proprietaire, $magasin, ['name' => 'Après minuit'], RoleMagasin::Vendeur)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ NuitDeParisTest::magasinActif() → TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => app(CreerMembreAction::class)->handle($proprietaire, $magasin, ['name' => 'De trop'], RoleMagasin::Vendeur), ValidationException::class, CreationDesComptes::messageDeLaLimite($limite))
3. $this->assertTrue(app(CreerMembreAction::class)->handle($proprietaire, $magasin, ['name' => 'Après minuit'], RoleMagasin::Vendeur)->exists)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_e_reporting_et_les_periodes_d_activite_comptent_les_jours_de_paris`

- **Ligne** : 435
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Unit/Calendrier/CalendrierDesTerritoiresTest` · `test_societe_et_journal_a_l_heure_de_paris`
- **Données de départ** : préparation : DataProvider ; fabriques : `Service`, `Client` ; aides : `magasinActif()`, `proprietaireDe()` ; horloge : `$this->travelTo($nuit)` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CloturerCaisseAction::class)` ; `->handle(self::auteur(), $magasin, $jour)` ; `app(EReportingDesParticuliers::class)` ; `app(FermerMagasinAction::class)` ; `->handle($this->proprietaireDe($magasin), $magasin->fresh(), MotifFermeture::Temporaire, 'password')` ; `app(PeriodesDActivite::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ NuitDeParisTest::magasinActif() → TestCase::ouvrirUneSociete()
2. $this->assertSame([$jour, [$jour]], [$apercu->journee, array_column($apercu->encaissementsDeServices, 'date')])
3. $this->assertSame([['2026-01-01', $jour]], app(PeriodesDActivite::class)->jours($magasin))
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_pdf_d_une_vente_a_0_h_30_a_paris_porte_la_date_de_paris`

- **Ligne** : 451
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Unit/Calendrier/CalendrierDesTerritoiresTest` · `test_societe_et_journal_a_l_heure_de_paris`
- **Données de départ** : préparation : DataProvider ; aides : `magasinActif()` ; horloge : `$this->travelTo($nuit)` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->vendre(12)` ; `app(FacturePdfGenerator::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ NuitDeParisTest::magasinActif() → TestCase::ouvrirUneSociete()
2. $this->assertStringContainsString('Émise le '.Calendrier::afficherJour($jour, 'd/m/Y'), $html)
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_choix_de_date_proposent_le_jour_de_paris`

- **Ligne** : 467
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Unit/Calendrier/CalendrierDesTerritoiresTest` · `test_societe_et_journal_a_l_heure_de_paris`
- **Données de départ** : préparation : DataProvider ; aides : `magasinActif()`, `responsableDeTest()` ; horloge : `$this->travelTo($nuit)` ; comptes : `$this->actingAs(self::responsableDeTest($magasin))`.
- **Geste** : `Livewire::test(CreatePaiement::class)` ; `->fillForm(['recu_le' => Calendrier::ajouterJours($jour, 1)])` ; `->call('create')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ NuitDeParisTest::magasinActif() → TestCase::ouvrirUneSociete()
2. ->assertFormSet(['recu_le' => $jour])
3. ->assertHasFormErrors(['recu_le' => 'before_or_equal'])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_dernier_achat_d_un_client_s_affiche_au_jour_de_paris`

- **Ligne** : 486
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Unit/Calendrier/CalendrierDesTerritoiresTest` · `test_societe_et_journal_a_l_heure_de_paris`
- **Données de départ** : préparation : DataProvider ; fabriques : `Client`, `Produit` ; aides : `magasinActif()`, `responsableDeTest()` ; horloge : `$this->travelTo($nuit)` ; comptes : `$this->actingAs(self::responsableDeTest($magasin))`.
- **Geste** : `Livewire::test(SelecteurDeClients::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ NuitDeParisTest::magasinActif() → TestCase::ouvrirUneSociete()
2. ->assertTableColumnFormattedStateSet('factures_max_date_emission', Calendrier::afficherJour($jour, 'd/m/Y'), $client->getKey())
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
