# `tests/Feature/Facturation/ReglementEnPlusieursModesTest.php`

- **Sort du fichier** : adapter
- **Module** : 6 (18)
- **Objet** : Ventes, factures, avoirs, paiements, caisse et clôtures.
- **Tests** : 18 ; **assertions** (développées dans les aides) : 117 ; sorts : adapter 17, garder 1

## `test_un_ticket_se_regle_moitie_en_especes_moitie_par_carte`

- **Ligne** : 111
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `magasin()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(VerificateurIntegrite::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ReglementEnPlusieursModesTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertSame([StatutFacture::Payee, '80.00'], [$ticket->statut, $ticket->total_ttc])
3. $this->assertSame([['especes', '40.00'], ['carte_bancaire', '40.00']], self::paiementsDe($ticket))
4. $this->assertSame(2, Paiement::query()->count())
5. $this->assertSame([['mode' => 'especes', 'reference' => null, 'montant' => 4000], ['mode' => 'carte_bancaire', 'reference' => 'CB-123', 'montant' => 4000],], array_map(fn (array $reglement): array => array_intersect_key($reglement, array_flip(['mode', 'reference', 'montant'])), $ticket->enregistrementDeVente()->firstOrFail()->contenuSigne()['donnees']['contexte']['reglements']))
6. $this->assertSame([], app(VerificateurIntegrite::class)->verifier($magasin)->anomalies())
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_somme_des_parts_doit_egaler_le_reste_a_payer`

- **Ligne** : 139
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : DataProvider ; aides : `magasin()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ReglementEnPlusieursModesTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => self::vendre($this->comptoir(), $lignes, [new PartDeReglement(ModePaiement::CarteBancaire, $carte)]), LogicException::class, $refus)
3. $this->assertSame([0, 0], [Facture::query()->count(), Paiement::query()->count()])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_bon_d_avoir_et_deux_modes_reglent_un_meme_ticket`

- **Ligne** : 153
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `magasin()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(VerificateurIntegrite::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ReglementEnPlusieursModesTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertSame([StatutFacture::Payee, 6000, 2000], [$ticket->statut, $ticket->montantPayeEnCentimes(), $ticket->montantCrediteParAvoirEnCentimes()])
3. $this->assertSame([['especes', '30.00'], ['carte_bancaire', '30.00']], self::paiementsDe($ticket))
4. $this->assertSame(0, $bon->fresh()->creditEnCentimes())
5. $this->assertSame([['avoir_id' => $bon->id, 'numero' => 'AV-MABOUT-2026-000001', 'montant' => 2000]], $ticket->enregistrementDeVente()->firstOrFail()->contenuSigne()['donnees']['contexte']['credits_avoir'])
6. $this->assertSame([], app(VerificateurIntegrite::class)->verifier($magasin)->anomalies())
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_deux_bons_d_avoir_reglent_une_meme_vente`

- **Ligne** : 172
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client` ; aides : `magasin()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(VerificateurIntegrite::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ReglementEnPlusieursModesTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertSame([StatutFacture::Payee, 0, 2500], [$ticket->statut, $ticket->montantPayeEnCentimes(), $ticket->montantCrediteParAvoirEnCentimes()])
3. $this->assertSame([[$premier->id, '12.00'], [$second->id, '13.00']], $ticket->allocationsAvoir()->orderBy('id')->get()->map(fn (AvoirAllocation $allocation): array => [$allocation->avoir_id, $allocation->montant_alloue])->all())
4. $this->assertSame([0, 700], [$premier->fresh()->creditEnCentimes(), $second->fresh()->creditEnCentimes()])
5. $this->assertSame([], app(VerificateurIntegrite::class)->verifier($magasin)->anomalies())
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_credit_du_client_s_affiche_comme_avoir_et_s_impute_d_office`

- **Ligne** : 191
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client` ; aides : `magasin()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(EnregistrerAvoirAction::class)` ; `->handle(self::auteur(), $martin, [['ligne_facture_id' => $achatRendu->lignes->sole()->id, 'quantite' => 1]], 'Retour')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ReglementEnPlusieursModesTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertSame([8000, 2000, 6000], [$apercu->total, $apercu->creditDuClient, $apercu->resteARepartir])
3. $this->assertSame([StatutFacture::Payee, 6000, 2000], [$ticket->statut, $ticket->montantPayeEnCentimes(), $ticket->montantCrediteParAvoirEnCentimes()])
4. $this->assertSame([['avoir_id' => $avoir->id, 'numero' => 'AV-MABOUT-2026-000001', 'montant' => 2000]], $ticket->enregistrementDeVente()->firstOrFail()->contenuSigne()['donnees']['contexte']['credits_avoir'])
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_credit_consomme_entre_l_ecran_et_la_validation_refuse_la_vente_sans_rien_enregistrer`

- **Ligne** : 212
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client` ; aides : `magasin()`, `factureDue()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(EnregistrerAvoirAction::class)` ; `->handle(self::auteur(), $martin, [['ligne_facture_id' => $achatRendu->lignes->sole()->id, 'quantite' => 1]], 'Retour')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ReglementEnPlusieursModesTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => self::vendre($martin, self::article(80), [new PartDeReglement(ModePaiement::Especes, $partAffichee)]), LogicException::class, 'Le total à payer a changé (crédit d\'avoir du client) : 20,00 € à répartir.',)
3. $this->assertSame([$factures, $paiements], [Facture::query()->count(), Paiement::query()->count()])
4. $this->assertSame(2000, $autreVente->fresh()->montantCrediteParAvoirEnCentimes())
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_seule_la_part_en_especes_rend_la_monnaie`

- **Ligne** : 236
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Produit` ; aides : `magasin()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($this->responsableDeTest($magasin))`.
- **Geste** : `Livewire::test(Caisse::class)` ; `->fillForm(['lignes' => [['produit_id' => $produit->id, 'description' => $produit->nom, 'quantite' => 1, 'prix_unitaire_ttc' => 80, 'taux_tva' => 20,…` ; `->set("data.parts.{$carte}.mode", ModePaiement::CarteBancaire->value)` ; `->set("data.parts.{$carte}.montant", '30')` ; `->callFormComponentAction('parts', 'add')` ; `->set("data.parts.{$especes}.mode", ModePaiement::Especes->value)` ; `->set("data.parts.{$especes}.montant_recu", '60')` ; `->call('encaisser')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ReglementEnPlusieursModesTest::magasin() → TestCase::ouvrirUneSociete()
2. $caisse ->assertFormSet(["parts.{$especes}.montant" => '50.00'])
3. ->assertFormFieldIsHidden("parts.{$carte}.montant_recu")
4. ->assertFormFieldIsVisible("parts.{$especes}.montant_recu")
5. ->assertSee('10,00 €')
6. ->assertHasNoFormErrors()
7. $this->assertSame([['carte_bancaire', '30.00'], ['especes', '50.00']], self::paiementsDe(Facture::query()->where('numero', 'TK-MABOUT-2026-000001')->sole()))
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_facture_s_encaisse_en_deux_modes_d_un_seul_geste`

- **Ligne** : 263
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client` ; aides : `magasin()`, `factureDue()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(EncaisserEnPlusieursModesAction::class)` ; `->handle(self::auteur(), $facture, [new PartDeReglement(ModePaiement::Especes, 4000), new PartDeReglement(ModePaiement::CarteBancaire, 6000, 'CB-9')]…` ; `app(VerificateurIntegrite::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ReglementEnPlusieursModesTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertSame([['especes', '40.00'], ['carte_bancaire', '60.00']], self::paiementsDe($facture))
3. $this->assertSame(['2026-10-08', '2026-10-08'], Paiement::query()->orderBy('id')->get()->map(fn (Paiement $paiement): string => $paiement->recu_le)->all())
4. $this->assertSame([StatutFacture::Payee, 0], [$facture->fresh()->statut, $facture->fresh()->montantRestantEnCentimes()])
5. $this->assertSame([], app(VerificateurIntegrite::class)->verifier($magasin)->anomalies())
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_parts_d_une_facture_ne_depassent_jamais_ce_qui_reste_du`

- **Ligne** : 280
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client` ; aides : `magasin()`, `factureDue()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(EncaisserEnPlusieursModesAction::class)` ; `->handle(self::auteur(), $facture, [new PartDeReglement(ModePaiement::Especes, 4000), new PartDeReglement(ModePaiement::Cheque, 6001)], [], '2026-10-…` ; `->handle(self::auteur(), $facture, [new PartDeReglement(ModePaiement::Cheque, 3000)], [], '2026-10-09')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ReglementEnPlusieursModesTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => app(EncaisserEnPlusieursModesAction::class)->handle(self::auteur(), $facture, [new PartDeReglement(ModePaiement::Especes, 4000), new PartDeReglement(ModePaiement::Cheque, 6001)], [], '2026-10-09'), LogicException::class, 'Les parts du règlement (100,01 €) dépassent ce qui reste dû (100,00 €).',)
3. $this->assertSame([StatutFacture::PartiellementPayee, 7000, 1], [$facture->fresh()->statut, $facture->fresh()->montantRestantEnCentimes(), Paiement::query()->count()])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_vendeur_n_encaisse_en_plusieurs_modes_que_ses_factures`

- **Ligne** : 299
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client` ; aides : `magasin()`, `membre()`, `factureDue()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(EncaisserEnPlusieursModesAction::class)` ; `->handle($vendeur, $factureDuProprietaire, $parts, [], '2026-10-09')` ; `->handle($vendeur, $saFacture, $parts, [], '2026-10-09')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ReglementEnPlusieursModesTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => app(EncaisserEnPlusieursModesAction::class)->handle($vendeur, $factureDuProprietaire, $parts, [], '2026-10-09'), AuthorizationException::class, LecteurDesDroits::REFUS)
3. $this->assertSame([StatutFacture::Emise, StatutFacture::Payee], [$factureDuProprietaire->fresh()->statut, $saFacture->fresh()->statut])
4. $this->assertSame([$vendeur->id, $vendeur->id], Paiement::query()->pluck('cree_par')->map(fn (mixed $id): int => (int) $id)->all())
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_meme_demande_rejouee_avec_le_meme_jeton_ne_cree_pas_de_second_paiement`

- **Ligne** : 320
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client` ; aides : `magasin()`, `factureDue()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(EncaisserEnPlusieursModesAction::class)` ; `->handle(self::auteur(), $facture, $parts, [], '2026-10-09', $jetonDeLEncaissement)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ReglementEnPlusieursModesTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertSame($ticket->id, $rejoue->id)
3. $this->assertSame(1, Facture::query()->whereKeyNot($facture->getKey())->count())
4. $this->assertSame(4, Paiement::query()->count())
5. $this->assertSame([StatutFacture::PartiellementPayee, 2000], [$facture->fresh()->statut, $facture->fresh()->montantRestantEnCentimes()])
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_meme_jeton_avec_d_autres_parts_est_refuse`

- **Ligne** : 344
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `magasin()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ReglementEnPlusieursModesTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => self::vendre($this->comptoir(), $lignes, [new PartDeReglement(ModePaiement::Especes, 4000), new PartDeReglement(ModePaiement::CarteBancaire, 4000)], jeton: $jeton), LogicException::class, ActionsUniques::REFUS)
3. $this->assertSame([1, 1], [Facture::query()->where('numero', 'like', 'TK-%')->count(), Paiement::query()->count()])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_reglement_par_avoir_ne_cree_aucun_paiement_d_un_mode`

- **Ligne** : 360
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `magasin()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(VerificateurIntegrite::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ReglementEnPlusieursModesTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertSame([StatutFacture::Payee, 0, 3000], [$ticket->statut, $ticket->montantPayeEnCentimes(), $ticket->montantCrediteParAvoirEnCentimes()])
3. $this->assertSame($paiementsAvant, Paiement::query()->count())
4. $this->assertSame([[null, '30.00']], $ticket->allocationsAvoir()->get()->map(fn (AvoirAllocation $allocation): array => [$allocation->paiement_id, $allocation->montant_alloue])->all())
5. $this->assertSame([], $ticket->enregistrementDeVente()->firstOrFail()->contenuSigne()['donnees']['contexte']['reglements'])
6. $this->assertSame([], app(VerificateurIntegrite::class)->verifier($magasin)->anomalies())
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_reglement_mal_forme_est_refuse`

- **Ligne** : 399
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : DataProvider ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (3) :

~~~~~
1. $this->assertThrows($reglement, LogicException::class, $refus)
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_ticket_du_client_comptoir_reste_du_se_regle_avec_un_bon_d_avoir_et_une_part`

- **Ligne** : 409
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `magasin()`, `factureDue()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(EncaisserEnPlusieursModesAction::class)` ; `->handle(self::auteur(), $ticket, [new PartDeReglement(ModePaiement::CarteBancaire, 3000)], [' av-mabout-2026-000001 '], '2026-10-09')` ; `app(VerificateurIntegrite::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ReglementEnPlusieursModesTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertSame([StatutFacture::Payee, 3000, 2000], [$ticket->fresh()->statut, $ticket->fresh()->montantPayeEnCentimes(), $ticket->fresh()->montantCrediteParAvoirEnCentimes()])
3. $this->assertSame([[$bon->id, $paiement->id, '20.00']], $ticket->allocationsAvoir()->get()->map(fn (AvoirAllocation $allocation): array => [$allocation->avoir_id, $allocation->paiement_id, $allocation->montant_alloue])->all())
4. $this->assertSame(0, $bon->fresh()->creditEnCentimes())
5. $this->assertSame([], app(VerificateurIntegrite::class)->verifier($magasin)->anomalies())
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_bon_d_avoir_ne_regle_hors_de_la_caisse_qu_un_ticket_du_client_comptoir_avec_une_part_payee`

- **Ligne** : 431
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client` ; aides : `magasin()`, `factureDue()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(EncaisserEnPlusieursModesAction::class)` ; `->handle(self::auteur(), $facture, [new PartDeReglement(ModePaiement::Especes, 3000)], [$bon->numero], '2026-10-09')` ; `->handle(self::auteur(), $ticket, [], [$bon->numero], '2026-10-09')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ReglementEnPlusieursModesTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => app(EncaisserEnPlusieursModesAction::class)->handle(self::auteur(), $facture, [new PartDeReglement(ModePaiement::Especes, 3000)], [$bon->numero], '2026-10-09'), LogicException::class, Avoir::BON_D_AVOIR_HORS_DE_LA_CAISSE)
3. $this->assertThrows(fn () => app(EncaisserEnPlusieursModesAction::class)->handle(self::auteur(), $ticket, [], [$bon->numero], '2026-10-09'), LogicException::class, Avoir::BON_D_AVOIR_SANS_PART_PAYEE)
4. $this->assertSame([$paiementsAvant, 2000], [Paiement::query()->count(), $bon->fresh()->creditEnCentimes()])
5. $this->assertSame([5000, 5000], [$facture->fresh()->montantRestantEnCentimes(), $ticket->fresh()->montantRestantEnCentimes()])
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_bon_qui_couvre_tout_ce_que_doit_un_ticket_deja_emis_est_refuse_sans_rien_enregistrer`

- **Ligne** : 468
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : DataProvider ; aides : `magasin()`, `factureDue()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(EncaisserEnPlusieursModesAction::class)` ; `->handle(self::auteur(), $ticket, array_map(fn (int $montant): PartDeReglement => new PartDeReglement(ModePaiement::Especes, $montant), $especes), [$…` ; `app(VerificateurIntegrite::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ReglementEnPlusieursModesTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => app(EncaisserEnPlusieursModesAction::class)->handle(self::auteur(), $ticket, array_map(fn (int $montant): PartDeReglement => new PartDeReglement(ModePaiement::Especes, $montant), $especes), [$bon->numero], '2026-10-09'), LogicException::class, Avoir::BON_D_AVOIR_SANS_PART_PAYEE,)
3. $this->assertSame([$paiementsAvant, (int) ($montantDuBon * 100)], [Paiement::query()->count(), $bon->fresh()->creditEnCentimes()])
4. $this->assertSame([StatutFacture::Emise, 2000], [$ticket->fresh()->statut, $ticket->fresh()->montantRestantEnCentimes()])
5. $this->assertSame([], app(VerificateurIntegrite::class)->verifier($magasin)->anomalies())
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_contre_passer_la_part_qui_signe_le_bon_le_rend_et_contre_passer_une_autre_part_le_laisse_impute`

- **Ligne** : 507
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : DataProvider ; aides : `magasin()`, `factureDue()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(EncaisserEnPlusieursModesAction::class)` ; `->handle(self::auteur(), $ticket, [new PartDeReglement(ModePaiement::CarteBancaire, 2000), new PartDeReglement(ModePaiement::Especes, 1000)], [$bon->…` ; `app(ContrePasserPaiementAction::class)` ; `->handle(self::auteur(), $paiementErrone, 'Saisi dans le mauvais mode')` ; `app(VerificateurIntegrite::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ReglementEnPlusieursModesTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertSame([StatutFacture::Payee, 0], [$ticket->fresh()->statut, $bon->fresh()->creditEnCentimes()])
3. $this->assertSame([$resteDu, $creditDuBon], [$ticket->fresh()->montantRestantEnCentimes(), $bon->fresh()->creditEnCentimes()])
4. $this->assertSame([], app(VerificateurIntegrite::class)->verifier($magasin)->anomalies())
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
