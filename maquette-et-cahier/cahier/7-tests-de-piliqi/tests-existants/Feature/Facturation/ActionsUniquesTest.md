# `tests/Feature/Facturation/ActionsUniquesTest.php`

- **Sort du fichier** : adapter
- **Module** : tests généraux (15)
- **Objet** : Demandes répétées : jeton unique de chaque geste.
- **Tests** : 15 ; **assertions** (développées dans les aides) : 90 ; sorts : adapter 6, garder 9

## `test_une_emission_repetee_avec_le_meme_jeton_renvoie_la_meme_facture_sans_second_numero`

- **Ligne** : 57
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Feature/Tenancy/DemandesRepeteesTest` · `test_meme_jeton_meme_contenu_rend_le_resultat_enregistre`
- **Données de départ** : aides : `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(EmettreFactureAction::class)` ; `->handle(self::auteur(), $brouillon, jeton: $jeton)`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertTrue($repetee->is($premiere))
3. $this->assertSame($premiere->numero, $repetee->numero)
4. $this->assertSame(1, EnregistrementFiscal::query()->where('chaine', ChaineFiscale::Vente->value)->count())
5. $this->assertSame([[ActionsUniques::EMETTRE_FACTURE, 'facture', $premiere->id]], $this->jetonsInscrits())
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_paiement_repete_n_est_enregistre_qu_une_fois`

- **Ligne** : 72
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Feature/Tenancy/DemandesRepeteesTest` · `test_meme_jeton_meme_contenu_rend_le_resultat_enregistre`
- **Données de départ** : aides : `ouvrirUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(EmettreFactureAction::class)` ; `->handle(self::auteur(), $this->brouillon())`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertTrue($repete->is($premier))
3. $this->assertSame(1, Paiement::query()->count())
4. $this->assertSame(1, EnregistrementFiscal::query()->where('chaine', ChaineFiscale::Encaissement->value)->count())
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_avoir_repete_n_est_emis_qu_une_fois`

- **Ligne** : 87
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Feature/Tenancy/DemandesRepeteesTest` · `test_meme_jeton_meme_contenu_rend_le_resultat_enregistre`
- **Entrée à créer** : `tests/Feature/Facturation/ActionsUniquesTest` · `test_un_avoir_repete_n_est_emis_qu_une_fois` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : fabriques : `Produit`, `Client` ; aides : `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(EmettreFactureAction::class)` ; `->handle(self::auteur(), app(CreerFactureAction::class)->handle(self::auteur(), $client = Client::factory()->create(), [['produit_id' => $cable->id, …` ; `app(CreerFactureAction::class)` ; `->handle(self::auteur(), $client = Client::factory()->create(), [['produit_id' => $cable->id, 'quantite' => 2]])` ; `app(EnregistrerAvoirAction::class)` ; `->handle(self::auteur(), $client, $retour, 'Retour', $jeton)`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertTrue($repete->is($premier))
3. $this->assertSame(1, Avoir::query()->count())
4. $this->assertSame([4, 1], [$cable->fresh()->stock_quantite, MouvementStock::query()->where('type', 'retour_client')->count()])
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_envoi_repete_ne_part_qu_une_fois`

- **Ligne** : 103
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Feature/Tenancy/GestesAJetonTest` · `test_chaque_geste_de_la_liste_porte_son_jeton`
- **Entrée à créer** : `tests/Feature/Facturation/ActionsUniquesTest` · `test_un_envoi_repete_ne_part_qu_une_fois` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : aides : `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(EmettreFactureAction::class)` ; `->handle(self::auteur(), $this->brouillon())` ; `app(EnvoyerDocumentAction::class)` ; `->handle(self::auteur(), $facture, 'client@exemple.fr', null, $jeton)`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertTrue($repete->is($premier))
3. $this->assertSame(1, EnvoiDocument::query()->count())
4. Queue::assertPushed(EnvoyerDocumentJob::class, 1)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_vente_a_la_caisse_repetee_ne_cree_qu_un_ticket_et_un_paiement`

- **Ligne** : 118
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Feature/Tenancy/GestesAJetonTest` · `test_chaque_geste_de_la_liste_porte_son_jeton`
- **Données de départ** : aides : `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->vendreAuComptoir(self::auteur(), $jeton)`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertTrue($repetee->is($premiere))
3. $this->assertSame([1, 1], [Facture::query()->count(), Paiement::query()->count()])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_recharger_la_caisse_apres_une_reponse_perdue_ne_cree_pas_un_second_ticket`

- **Ligne** : 136
- **Sort** : adapter
- **Module** : tests généraux
- **Clé** : `tests/Feature/Tenancy/DemandesRepeteesTest` · `test_rejeu_d_un_auteur_qui_a_perdu_son_droit_recoit_la_reponse_d_une_demande_neuve`
- **Données de départ** : fabriques : `Produit` ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($vendeur)`.
- **Geste** : `Livewire::test(Caisse::class)` ; `->fillForm([ 'client_id' => $comptoir->id, 'mode_paiement' => 'especes', ])` ; `->call('recevoirLesProduitsChoisis', [['produit_id' => $produit->id, 'quantite' => 1]])` ; `->call('encaisser')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame(PanierCaisse::query()->sole()->jeton, $caisse->get('jetonDeLaVente'))
3. ->assertNotified("Vente encaissée : ticket {$ticket->numero}")
4. ->assertFormSet(['lignes' => []])
5. $this->assertSame([1, 1, 0], [Facture::query()->count(), Paiement::query()->count(), PanierCaisse::query()->count()])
6. ->assertFormSet(['lignes' => []])
7. ->assertSeeText("Dernière vente enregistrée : ticket N° {$ticket->numero}")
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_meme_jeton_avec_un_autre_montant_est_refuse`

- **Ligne** : 162
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Feature/Tenancy/DemandesRepeteesTest` · `test_meme_jeton_autre_compte_refuse`
- **Données de départ** : aides : `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(EmettreFactureAction::class)` ; `->handle(self::auteur(), $this->brouillon())`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => $this->payer($facture, '7.00', $jeton), LogicException::class, ActionsUniques::REFUS)
3. $this->assertSame(['5.00'], Paiement::query()->pluck('montant')->all())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_vente_a_la_caisse_et_son_emission_n_utilisent_qu_un_jeton`

- **Ligne** : 174
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Feature/Tenancy/GestesAJetonTest` · `test_chaque_geste_de_la_liste_porte_son_jeton`
- **Données de départ** : aides : `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->vendreAuComptoir(self::auteur(), (string) Str::uuid())`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame([[ActionsUniques::VENDRE_A_LA_CAISSE, 'facture', $ticket->id]], $this->jetonsInscrits())
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_jeton_reutilise_pour_une_autre_action_ou_par_un_autre_compte_est_refuse`

- **Ligne** : 183
- **Sort** : adapter
- **Module** : tests généraux
- **Clé** : `tests/Feature/Tenancy/DemandesRepeteesTest` · `test_meme_jeton_autre_compte_refuse`
- **Données de départ** : aides : `ouvrirUneSociete()`, `responsable()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(EmettreFactureAction::class)` ; `->handle(self::auteur(), $this->brouillon())` ; `app(EnregistrerAvoirAction::class)` ; `->handle(self::auteur(), $facture->client, [['ligne_facture_id' => $facture->lignes->sole()->id, 'quantite' => 1]], 'Retour', $jeton)` ; `app(EnregistrerPaiementAction::class)` ; `->handle($responsable, $facture->client, $this->paiementDe('5.00'), [['facture_id' => $facture->id, 'montant' => '5.00']], $jeton)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => app(EnregistrerAvoirAction::class)->handle(self::auteur(), $facture->client, [['ligne_facture_id' => $facture->lignes->sole()->id, 'quantite' => 1]], 'Retour', $jeton), LogicException::class, ActionsUniques::REFUS)
3. $this->assertThrows(fn () => app(EnregistrerPaiementAction::class)->handle($responsable, $facture->client, $this->paiementDe('5.00'), [['facture_id' => $facture->id, 'montant' => '5.00']], $jeton), LogicException::class, ActionsUniques::REFUS)
4. $this->assertSame([1, 0], [Paiement::query()->count(), Avoir::query()->count()])
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_action_echouee_n_inscrit_pas_son_jeton`

- **Ligne** : 197
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Feature/Tenancy/DemandesRepeteesTest` · `test_un_refus_n_inscrit_pas_son_jeton`
- **Données de départ** : aides : `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(EmettreFactureAction::class)` ; `->handle(self::auteur(), $this->brouillon())`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => $this->payer($facture, '50.00', $jeton), LogicException::class)
3. $this->assertSame(0, ActionTraitee::query()->count())
4. $this->assertSame([[ActionsUniques::ENREGISTRER_PAIEMENT, 'paiement', $paiement->id]], $this->jetonsInscrits())
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_jetons_sont_isoles_par_magasin`

- **Ligne** : 211
- **Sort** : adapter
- **Module** : tests généraux
- **Clé** : `tests/Feature/Tenancy/DemandesRepeteesTest` · `test_jeton_d_un_etablissement_libre_dans_un_autre`
- **Données de départ** : aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->vendreAuComptoir(self::auteur(), $jeton)` ; `app(FermerSaCaisseAction::class)` ; `->handle(self::auteur(), self::auteur())` ; `app(TenantContext::class)` ; `->set($magasin->fresh())`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertFalse($dansB->is($dansA))
3. $this->assertSame([(int) $autre->id], [(int) $dansB->magasin_id])
4. $this->assertSame([[ActionsUniques::VENDRE_A_LA_CAISSE, 'facture', $dansB->id]], $this->jetonsInscrits())
5. $this->assertSame([[ActionsUniques::VENDRE_A_LA_CAISSE, 'facture', $dansA->id]], $this->jetonsInscrits())
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_jetons_de_plus_de_30_jours_sont_effaces`

- **Ligne** : 228
- **Sort** : adapter
- **Module** : tests généraux
- **Clé** : `tests/Feature/Tenancy/GestesAJetonTest` · `test_chaque_geste_de_la_liste_porte_son_jeton`
- **Entrée à créer** : `tests/Feature/Facturation/ActionsUniquesTest` · `test_les_jetons_de_plus_de_30_jours_sont_effaces` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()` ; horloge : `$this->travelTo(self::aParis('2026-10-01 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-20 10:00:00'))` ; `$this->travelTo(self::aParis('2026-11-01 10:00:01'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->vendreAuComptoir(self::auteur(), (string) Str::uuid())` ; `app(FermerSaCaisseAction::class)` ; `->handle(self::auteur(), self::auteur())` ; `app(TenantContext::class)` ; `$this->artisan('app:purger-actions-traitees')` ; `->set($autre->fresh())` ; `->set($magasin->fresh())`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertSuccessful()
3. $this->assertSame([[ActionsUniques::VENDRE_A_LA_CAISSE, 'facture', $recentDeB->id]], $this->jetonsInscrits())
4. $this->assertSame([], $this->jetonsInscrits())
5. $this->assertSame(3, Facture::query()->withoutGlobalScopes()->whereKey([$ancienDeA->id, $ancienDeB->id, $recentDeB->id])->count())
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_cloture_manuelle_repetee_ne_cree_qu_une_cloture`

- **Ligne** : 250
- **Sort** : adapter
- **Module** : tests généraux
- **Clé** : `tests/Feature/Tenancy/GestesAJetonTest` · `test_chaque_geste_de_la_liste_porte_son_jeton`
- **Données de départ** : aides : `ouvrirUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 18:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->vendreAuComptoir(self::auteur(), null)` ; `app(CloturerLesJourneesAction::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame(1, ClotureCaisse::query()->count())
3. $this->assertSame([$premiere['clotures']->sole()->id], $repetee['clotures']->map(fn (ClotureCaisse $cloture): int => $cloture->id)->all())
4. $this->assertTrue($repetee['caisses_fermees']->isEmpty())
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_valider_deux_fois_une_facture_d_achat_n_entre_le_stock_qu_une_fois`

- **Ligne** : 265
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Feature/Tenancy/GestesAJetonTest` · `test_chaque_geste_de_la_liste_porte_son_jeton`
- **Entrée à créer** : `tests/Feature/Facturation/ActionsUniquesTest` · `test_valider_deux_fois_une_facture_d_achat_n_entre_le_stock_qu_une_fois` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : fabriques : `Produit`, `Fournisseur` ; aides : `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerFactureAchatAction::class)` ; `->handle(self::auteur(), Fournisseur::factory()->create(), [['produit_id' => $cable->id, 'quantite' => 5, 'prix_unitaire_ht' => '4.00', 'taux_tva' =>…` ; `app(ValiderFactureAchatAction::class)` ; `->handle(self::auteur(), $achat, $jeton)`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertTrue($repetee->is($premiere))
3. $this->assertSame([5, 1], [$cable->fresh()->stock_quantite, MouvementStock::query()->where('type', 'reception_achat')->count()])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_fermer_deux_fois_un_magasin_dit_deja_fait_sans_rien_refaire`

- **Ligne** : 283
- **Sort** : adapter
- **Module** : tests généraux
- **Clé** : `tests/Feature/Tenancy/DemandesRepeteesTest` · `test_jeton_d_un_etablissement_libre_dans_un_autre`
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(FermerMagasinAction::class)` ; `->handle($proprietaire, $magasin->fresh(), MotifFermeture::Temporaire, 'password')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => app(FermerMagasinAction::class)->handle($proprietaire, $magasin->fresh(), MotifFermeture::Temporaire, 'password'), LogicException::class, FermerMagasinAction::MESSAGE_DEJA_FERME)
3. $this->assertSame(1, $magasin->fresh()->periodes()->whereNotNull('fin')->count())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
