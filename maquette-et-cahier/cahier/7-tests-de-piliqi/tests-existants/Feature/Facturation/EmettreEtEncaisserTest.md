# `tests/Feature/Facturation/EmettreEtEncaisserTest.php`

- **Sort du fichier** : adapter
- **Module** : 6 (15)
- **Objet** : Ventes, factures, avoirs, paiements, caisse et clôtures.
- **Tests** : 15 ; **assertions** (développées dans les aides) : 107 ; sorts : adapter 14, garder 1

## `test_une_facture_s_emet_et_s_encaisse_d_un_seul_geste_dans_un_seul_mode`

- **Ligne** : 105
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client (professionnel)` ; aides : `magasin()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(VerificateurIntegrite::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ EmettreEtEncaisserTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertSame([StatutFacture::Payee, 'FAC-LYON1-2026-000001', 0], [$facture->statut, $facture->numero, $facture->montantRestantEnCentimes()])
3. $this->assertSame([['virement', '100.00', 'VIR-1', '2026-10-09']], self::paiementsDe($facture))
4. $this->assertSame([['mode' => 'virement', 'reference' => 'VIR-1', 'montant' => 10000]], self::reglementsSignes($facture))
5. $this->assertSame([], app(VerificateurIntegrite::class)->verifier($magasin)->anomalies())
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_brouillon_s_encaisse_en_plusieurs_modes_prelevement_compris`

- **Ligne** : 123
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client (professionnel)` ; aides : `magasin()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(VerificateurIntegrite::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ EmettreEtEncaisserTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertSame(StatutFacture::Payee, $facture->statut)
3. $this->assertSame([['especes', '20.00', null, '2026-10-09'], ['carte_bancaire', '30.00', 'CB-778899', '2026-10-09'], ['prelevement', '50.00', 'SEPA-42', '2026-10-09'],], self::paiementsDe($facture))
4. $this->assertSame(3, Paiement::query()->count())
5. $this->assertSame([], app(VerificateurIntegrite::class)->verifier($magasin)->anomalies())
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_paiement_partiel_laisse_le_reste_du_avec_l_echeance_de_la_facture`

- **Ligne** : 150
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client (professionnel)` ; aides : `magasin()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(FacturePdfGenerator::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ EmettreEtEncaisserTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertSame([StatutFacture::PartiellementPayee, 6000, '2026-11-08'], [$facture->statut, $facture->montantRestantEnCentimes(), $facture->date_echeance])
3. $this->assertStringContainsString('<td class="mode">Chèque</td>', $html)
4. $this->assertStringContainsString('Restant dû à l\'émission', $html)
5. $this->assertStringContainsString('60,00 €', $html)
6. $this->assertStringContainsString('Échéance le 08/11/2026', $html)
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_credit_d_avoir_du_client_s_impute_d_abord_et_les_parts_ne_depassent_jamais_le_reste`

- **Ligne** : 171
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client (professionnel)` ; aides : `magasin()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(EnregistrerAvoirAction::class)` ; `->handle(self::auteur(), $client, [['ligne_facture_id' => $premiere->lignes->sole()->id, 'quantite' => 1]], 'Retour')` ; `app(VerificateurIntegrite::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ EmettreEtEncaisserTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => self::emettreEtEncaisser($brouillon, [new PartDeReglement(ModePaiement::CarteBancaire, 7100)]), LogicException::class, sprintf(EncaisserEnPlusieursModesAction::PARTS_EN_TROP, '71,00 €', '70,00 €'),)
3. $this->assertSame([StatutFacture::Brouillon, null], [$brouillon->fresh()->statut, $brouillon->fresh()->numero])
4. $this->assertSame(['FAC-LYON1-2026-000002', StatutFacture::Payee, 7000, 3000], [$facture->numero, $facture->statut, $facture->montantPayeEnCentimes(), $facture->montantCrediteParAvoirEnCentimes()])
5. $this->assertSame([['mode' => 'carte_bancaire', 'reference' => null, 'montant' => 7000]], self::reglementsSignes($facture))
6. $this->assertSame([['numero' => Avoir::query()->sole()->numero, 'montant' => 3000]], array_map(fn (array $credit): array => array_intersect_key($credit, array_flip(['numero', 'montant'])), $facture->enregistrementDeVente()->firstOrFail()->contenuSigne()['donnees']['contexte']['credits_avoir'],))
7. $this->assertSame([], app(VerificateurIntegrite::class)->verifier($magasin)->anomalies())
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_sans_aucune_part_le_geste_revient_a_emettre`

- **Ligne** : 201
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client` ; aides : `magasin()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ EmettreEtEncaisserTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertSame([StatutFacture::Emise, 3000, 0], [$ticket->statut, $ticket->montantRestantEnCentimes(), Paiement::query()->count()])
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_aucun_bon_d_avoir_ne_regle_un_brouillon_hors_de_la_caisse`

- **Ligne** : 215
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (3) :

~~~~~
1. $this->assertThrows(fn () => new ReglementComptant([new PartDeReglement(ModePaiement::Especes, 1000)], ['AV-LYON1-2026-000001'], false), LogicException::class, Avoir::BON_D_AVOIR_HORS_DE_LA_CAISSE,)
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_geste_est_refuse_a_qui_ne_peut_pas_emettre_et_encaisser`

- **Ligne** : 243
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : DataProvider ; fabriques : `Client` ; aides : `magasin()`, `membre()`, `proprietaireDe()`, `collaborateurDuCabinetLie()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `->set($magasin->fresh())`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ EmettreEtEncaisserTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. $this->assertThrows(fn () => self::emettreEtEncaisser($brouillon, [new PartDeReglement(ModePaiement::Especes, 3000)], $auteur), AuthorizationException::class)
5. $this->assertFalse($auteur->can('emettreEtEncaisser', $brouillon))
6. $this->assertSame([StatutFacture::Brouillon, 0], [$brouillon->fresh()->statut, Paiement::query()->count()])
7. $this->assertTrue(self::responsableDeTest($magasin)->can('emettreEtEncaisser', $brouillon))
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_vendeur_n_emet_et_n_encaisse_que_ses_brouillons`

- **Ligne** : 265
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client` ; aides : `magasin()`, `membre()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `->set($magasin->fresh())`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ EmettreEtEncaisserTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => self::emettreEtEncaisser($celuiDuResponsable, [new PartDeReglement(ModePaiement::Especes, 3000)], $vendeur), AuthorizationException::class, LecteurDesDroits::REFUS)
3. $this->assertSame([StatutFacture::Brouillon, StatutFacture::Payee], [$celuiDuResponsable->fresh()->statut, $ticket->statut])
4. $this->assertSame([$vendeur->id], Paiement::query()->pluck('cree_par')->map(fn (mixed $id): int => (int) $id)->all())
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_meme_demande_repetee_n_emet_et_n_encaisse_qu_une_fois`

- **Ligne** : 285
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client (professionnel)` ; aides : `magasin()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ EmettreEtEncaisserTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertTrue($premiere->is($repetee))
3. $this->assertSame([1, 2], [Facture::query()->whereNotNull('numero')->count(), Paiement::query()->count()])
4. $this->assertThrows(fn () => self::emettreEtEncaisser($brouillon, [new PartDeReglement(ModePaiement::Especes, 10000)], jeton: $jeton), LogicException::class, ActionsUniques::REFUS)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_document_deja_emis_et_paye_ne_s_emet_plus`

- **Ligne** : 307
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client` ; aides : `magasin()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ EmettreEtEncaisserTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => self::emettreEtEncaisser($brouillon, [new PartDeReglement(ModePaiement::Especes, 3000)]), LogicException::class, sprintf(EmettreFactureAction::REFUS_DEJA_EMISE, $ticket->numero),)
3. $this->assertSame([1, 1], [Facture::query()->whereNotNull('numero')->count(), Paiement::query()->count()])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_paiements_recus_a_l_emission_comptent_dans_la_cloture_du_jour`

- **Ligne** : 326
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client` ; aides : `magasin()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CloturerCaisseAction::class)` ; `->handle(self::auteur(), $magasin, '2026-10-09')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ EmettreEtEncaisserTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertSame([1, 4000], [$encaissements['especes']['paiements'], $encaissements['especes']['montant']])
3. $this->assertSame([1, 6000], [$encaissements['carte_bancaire']['paiements'], $encaissements['carte_bancaire']['montant']])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_responsable_emet_et_encaisse_depuis_la_liste_des_factures`

- **Ligne** : 346
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client (professionnel)` ; aides : `magasin()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($responsable)`.
- **Geste** : `Livewire::test(ListFactures::class)` ; `->mountTableAction('emettre_et_encaisser', $brouillon)` ; `->set('mountedTableActionsData.0.parts', [ $premiere => [...$liste->get("mountedTableActionsData.0.parts.{$premiere}"), 'montant' => '60', 'reference…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ EmettreEtEncaisserTest::magasin() → TestCase::ouvrirUneSociete()
2. ->assertTableActionVisible('emettre', $brouillon)
3. $this->assertSame([ModePaiement::Virement->value, '100.00'], [$liste->get("mountedTableActionsData.0.parts.{$premiere}.mode"), $liste->get("mountedTableActionsData.0.parts.{$premiere}.montant")])
4. ->assertHasNoTableActionErrors()
5. $this->assertSame(StatutFacture::Payee, $brouillon->fresh()->statut)
6. $this->assertSame([['virement', '60.00', 'VIR-60', '2026-10-09'], ['cheque', '40.00', null, '2026-10-09']], self::paiementsDe($brouillon->fresh()))
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_fiche_d_un_brouillon_l_emet_et_l_encaisse_en_partie`

- **Ligne** : 376
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client (professionnel)` ; aides : `magasin()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($responsable)`.
- **Geste** : `Livewire::test(ViewFacture::class, ['record' => $brouillon->getRouteKey()])` ; `->mountAction('emettre_et_encaisser')` ; `->set("mountedActionsData.0.parts.{$premiere}.montant", '100.01')` ; `->callMountedAction()` ; `->set("mountedActionsData.0.parts.{$premiere}.mode", ModePaiement::CarteBancaire->value)` ; `->set("mountedActionsData.0.parts.{$premiere}.montant", '25')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ EmettreEtEncaisserTest::magasin() → TestCase::ouvrirUneSociete()
2. ->assertActionVisible('emettre')
3. ->assertHasActionErrors(['parts'])
4. $this->assertSame(StatutFacture::Brouillon, $brouillon->fresh()->statut)
5. ->assertHasNoActionErrors()
6. ->assertSee('Partiellement payée')
7. $this->assertSame([StatutFacture::PartiellementPayee, 7500], [$brouillon->fresh()->statut, $brouillon->fresh()->montantRestantEnCentimes()])
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_montant_a_zero_emet_le_brouillon_sans_l_encaisser`

- **Ligne** : 408
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client (professionnel)` ; aides : `magasin()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($responsable)`.
- **Geste** : `Livewire::test(ViewFacture::class, ['record' => $depuisLaFiche->getRouteKey()])` ; `->mountAction('emettre_et_encaisser')` ; `->set("mountedActionsData.0.parts.{$part}.montant", '-1')` ; `->callMountedAction()` ; `->set("mountedActionsData.0.parts.{$part}.montant", '0')` ; `Livewire::test(ListFactures::class)` ; `->mountTableAction('emettre_et_encaisser', $depuisLaListe)` ; `->set("mountedTableActionsData.0.parts.{$part}.montant", '0.00')` ….
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (13) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ EmettreEtEncaisserTest::magasin() → TestCase::ouvrirUneSociete()
2. ->assertHasActionErrors(["parts.{$part}.montant" => 'min'])
3. ->assertSee(FactureResource::MONTANT_NEGATIF)
4. $this->assertSame(StatutFacture::Brouillon, $depuisLaFiche->fresh()->statut)
5. ->assertHasNoActionErrors()
6. ->assertSee('Émise')
7. $this->assertSame([StatutFacture::Emise, 10000, []], [$depuisLaFiche->fresh()->statut, $depuisLaFiche->fresh()->montantRestantEnCentimes(), self::paiementsDe($depuisLaFiche->fresh())])
8. ->assertHasNoTableActionErrors()
9. $this->assertSame([StatutFacture::Emise, 3000, []], [$depuisLaListe->fresh()->statut, $depuisLaListe->fresh()->montantRestantEnCentimes(), self::paiementsDe($depuisLaListe->fresh())])
10. ->assertHasActionErrors(["parts.{$part}.montant" => 'min'])
11. $this->assertSame([], self::paiementsDe($depuisLaListe->fresh()))
12. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
13. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_seul_qui_peut_emettre_et_encaisser_voit_l_action`

- **Ligne** : 466
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : DataProvider ; fabriques : `Client` ; aides : `magasin()`, `responsableDeTest()`, `membre()`, `proprietaireDe()`, `collaborateurDuCabinetLie()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($auteur)`.
- **Geste** : `app(TenantContext::class)` ; `->set($magasin->fresh())` ; `app(EmettreFactureAction::class)` ; `->handle(self::responsableDeTest($magasin), $this->brouillon(Client::factory()->create(), 30, auteur: self::responsableDeTest($magasin)))` ; `Livewire::test(ListFactures::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ EmettreEtEncaisserTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. $liste->assertTableActionVisible('emettre_et_encaisser', $brouillon)
5. $liste->assertTableActionHidden('emettre_et_encaisser', $brouillon)
6. $liste->assertTableActionHidden('emettre_et_encaisser', $emise)
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
