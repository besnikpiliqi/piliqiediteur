# `tests/Feature/Facturation/RegularisationDUneFactureTest.php`

- **Sort du fichier** : adapter
- **Module** : 25 (41)
- **Objet** : Régularisation après la correction du SIREN par l'éditeur.
- **Tests** : 41 ; **assertions** (développées dans les aides) : 355 ; sorts : adapter 41

## `test_l_avoir_de_regularisation_porte_l_emetteur_choisi_par_l_editeur`

- **Ligne** : 122
- **Sort** : adapter
- **Module** : 25
- **Clé** : à reprendre par le module 25
- **Données de départ** : préparation : setUp ; aides : `factureDUneSocieteCorrigee()`, `proprietaireDe()`, `responsableDeTest()` ; horloge : `$this->travelTo(self::aParis('2026-10-15 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(FaireLAvoirDeRegularisationAction::class)` ; `->handle($this->proprietaireDe($magasin), $facture)` ; `app(EmettreLaFactureRectificativeAction::class)` ; `->handle(self::responsableDeTest($magasin), $facture->fresh())` ; `app(VerificateurIntegrite::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (18) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ RegularisationDUneFactureTest::factureDUneSocieteCorrigee() → RegularisationDUneFactureTest::factureDuMagasinDeLyon() → RegularisationDUneFactureTest::magasinDeLyon() → TestCase::ouvrirUneSociete()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ RegularisationDUneFactureTest::factureDUneSocieteCorrigee() → RegularisationDUneFactureTest::corrigerLeSirenDeLaSociete() → RegularisationDUneFactureTest::examiner() → TestCase::codeDuCourrier()
3. $this->assertSame([true, $ancienSiren, $ancienSiret, $mention], [$avoir->estUneRegularisation(), $avoir->emetteur()->siren, $avoir->emetteur()->siret, $avoir->mentionDeRegularisation()])
4. $this->assertContains($mention, PiedDePage::pour($avoir, $avoir->emetteur())->lignes)
5. $this->assertSame('Régularisation de la facture FAC-LYON-2026-000001 après la correction du SIREN du vendeur', $avoir->motif)
6. $this->assertSame([$sirenCorrect, (string) $magasin->fresh()->siret], [$rectificative->emetteur()->siren, $rectificative->emetteur()->siret])
7. $this->assertNotSame($ancienSiret, (string) $magasin->fresh()->siret)
8. $this->assertSame([$facture->id, '2026-10-15', 'FAC-LYON-2026-000002'], [$rectificative->facture_rectifiee_id, $rectificative->date_operation_fin, $rectificative->numero])
9. $this->assertContains('Facture rectificative de la facture n° FAC-LYON-2026-000001 du 15/10/2026', $piedDeLaRectificative)
10. $this->assertContains('Date de la livraison ou de la prestation d\'origine : 15/10/2026', $piedDeLaRectificative)
11. $this->assertSame($facture->id, $signeDeLaRectificative['document']['facture_rectifiee_id'])
12. $this->assertSame([sprintf(MentionsFiscales::RECTIFICATIVE, 'FAC-LYON-2026-000001', '15/10/2026'), sprintf(MentionsFiscales::DATE_DE_L_OPERATION_D_ORIGINE, '15/10/2026')], array_slice($signeDeLaRectificative['contexte']['mentions'], 0, 2))
13. $this->assertSame([true, $ancienSiren, $mention], [$signeDeLAvoir['document']['regularisation'], $signeDeLAvoir['contexte']['emetteur']['siren'], $signeDeLAvoir['contexte']['regularisation']])
14. $this->assertSame([], app(VerificateurIntegrite::class)->verifier($magasin->fresh())->anomalies())
15. $this->assertSame(['avoir' => $avoir->numero, 'facture' => 'FAC-LYON-2026-000001', 'siren_correct' => $sirenCorrect, 'total_ttc' => 24000], $audit->nouvelles_valeurs)
16. $this->assertSame(['facture' => 'FAC-LYON-2026-000002', 'facture_rectifiee' => 'FAC-LYON-2026-000001', 'total_ttc' => 24000], $auditDeLaRectificative->nouvelles_valeurs)
17. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
18. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_regularisation_ne_fait_aucun_mouvement_de_stock`

- **Ligne** : 160
- **Sort** : adapter
- **Module** : 25
- **Clé** : à reprendre par le module 25
- **Données de départ** : préparation : setUp ; aides : `factureDUneSocieteCorrigee()`, `proprietaireDe()`, `responsableDeTest()` ; horloge : `$this->travelTo(self::aParis('2026-10-15 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(FaireLAvoirDeRegularisationAction::class)` ; `->handle($this->proprietaireDe($magasin), $facture)` ; `app(EmettreLaFactureRectificativeAction::class)` ; `->handle(self::responsableDeTest($magasin), $facture->fresh())`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ RegularisationDUneFactureTest::factureDUneSocieteCorrigee() → RegularisationDUneFactureTest::factureDuMagasinDeLyon() → RegularisationDUneFactureTest::magasinDeLyon() → TestCase::ouvrirUneSociete()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ RegularisationDUneFactureTest::factureDUneSocieteCorrigee() → RegularisationDUneFactureTest::corrigerLeSirenDeLaSociete() → RegularisationDUneFactureTest::examiner() → TestCase::codeDuCourrier()
3. $this->assertSame([0, $mouvements, 2], [$produit->fresh()->stock_quantite, MouvementStock::query()->count(), $facture->fresh()->quantiteSortieDuStock($produit)])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_rectificative_d_une_livraison_intracommunautaire_garde_sa_verification_vies_et_sa_livraison`

- **Ligne** : 179
- **Sort** : adapter
- **Module** : 25
- **Clé** : à reprendre par le module 25
- **Données de départ** : préparation : setUp ; fabriques : `Client (etranger)`, `Produit` ; aides : `magasinDeLyon()`, `facturer()` ; horloge : `$this->travelTo(self::aParis('2026-10-15 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(MentionsFiscales::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ RegularisationDUneFactureTest::magasinDeLyon() → TestCase::ouvrirUneSociete()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ RegularisationDUneFactureTest::corrigerLeSirenDeLaSociete() → RegularisationDUneFactureTest::examiner() → TestCase::codeDuCourrier()
3. $this->assertSame([$consultation->id, NatureOperation::LivraisonIntracommunautaire, '2026-10-12', 'Berlin', TransportPar::Acquereur], [$rectificative->consultation_vies_id, $rectificative->nature_operation, $rectificative->date_operation_fin, $rectificative->livraison_ville, $rectificative->transport_par])
4. $this->assertSame(['250.00', '0.00', '250.00'], [$rectificative->total_ht, $rectificative->total_tva, $rectificative->total_ttc])
5. $this->assertContains(NatureOperation::LivraisonIntracommunautaire->mention(), $mentions)
6. $this->assertContains('Date de la livraison ou de la prestation d\'origine : 12/10/2026', $mentions)
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_rectificative_d_une_prestation_de_plusieurs_jours_en_reprend_la_periode`

- **Ligne** : 216
- **Sort** : adapter
- **Module** : 25
- **Clé** : à reprendre par le module 25
- **Données de départ** : préparation : setUp ; fabriques : `Client (professionnel)` ; aides : `magasinDeLyon()`, `facturer()` ; horloge : `$this->travelTo(self::aParis('2026-10-15 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(VerificateurIntegrite::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ RegularisationDUneFactureTest::magasinDeLyon() → TestCase::ouvrirUneSociete()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ RegularisationDUneFactureTest::corrigerLeSirenDeLaSociete() → RegularisationDUneFactureTest::examiner() → TestCase::codeDuCourrier()
3. $this->assertSame(['2026-10-06', '2026-10-09'], [$rectificative->date_operation_debut, $rectificative->date_operation_fin])
4. $this->assertSame(['debut' => '2026-10-06', 'fin' => '2026-10-09'], $this->contenuSigne($rectificative)['donnees']['document']['date_operation'])
5. $this->assertContains('Date de la livraison ou de la prestation d\'origine : du 06/10/2026 au 09/10/2026', $mentions)
6. $this->assertNotContains('Date de la livraison ou de la prestation : du 06/10/2026 au 09/10/2026', $mentions)
7. $this->assertSame([], app(VerificateurIntegrite::class)->verifier($magasin->fresh())->anomalies())
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_rectificative_reprend_le_client_fige_par_la_facture_meme_si_sa_fiche_a_change`

- **Ligne** : 239
- **Sort** : adapter
- **Module** : 25
- **Clé** : à reprendre par le module 25
- **Données de départ** : préparation : setUp ; aides : `factureDUneSocieteCorrigee()` ; horloge : `$this->travelTo(self::aParis('2026-10-15 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ RegularisationDUneFactureTest::factureDUneSocieteCorrigee() → RegularisationDUneFactureTest::factureDuMagasinDeLyon() → RegularisationDUneFactureTest::magasinDeLyon() → TestCase::ouvrirUneSociete()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ RegularisationDUneFactureTest::factureDUneSocieteCorrigee() → RegularisationDUneFactureTest::corrigerLeSirenDeLaSociete() → RegularisationDUneFactureTest::examiner() → TestCase::codeDuCourrier()
3. $this->assertSame([TypeClient::Professionnel, 'Dupont SAS'], [$rectificative->type_client, $rectificative->client_nom])
4. $this->assertSame($facture->copieClient()->enTableau(), $rectificative->copieClient()->enTableau())
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_regularisation_ne_fait_jamais_payer_deux_fois`

- **Ligne** : 257
- **Sort** : adapter
- **Module** : 25
- **Clé** : à reprendre par le module 25
- **Données de départ** : préparation : setUp ; aides : `factureDUneSocieteCorrigee()` ; horloge : `$this->travelTo(self::aParis('2026-10-15 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ RegularisationDUneFactureTest::factureDUneSocieteCorrigee() → RegularisationDUneFactureTest::factureDuMagasinDeLyon() → RegularisationDUneFactureTest::magasinDeLyon() → TestCase::ouvrirUneSociete()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ RegularisationDUneFactureTest::factureDUneSocieteCorrigee() → RegularisationDUneFactureTest::corrigerLeSirenDeLaSociete() → RegularisationDUneFactureTest::examiner() → TestCase::codeDuCourrier()
3. $this->assertSame([[$facture->id, '140.00'], [$rectificative->id, '100.00']], $this->imputationsDe($avoir))
4. $this->assertSame([StatutFacture::Payee, StatutFacture::PartiellementPayee, 0, 14000], [$facture->fresh()->statut, $rectificative->fresh()->statut, $avoir->fresh()->creditEnCentimes(), $rectificative->fresh()->resteDuEnCentimes()])
5. $this->assertSame([StatutFacture::Payee, ['100.00', '140.00']], [$rectificative->fresh()->statut, Paiement::query()->orderBy('id')->pluck('montant')->all()])
6. $this->assertSame(0, $client->fresh()->soldeCrediteurEnCentimes())
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_regularisation_ne_declare_aucun_encaissement_supplementaire`

- **Ligne** : 277
- **Sort** : adapter
- **Module** : 25
- **Clé** : à reprendre par le module 25
- **Données de départ** : préparation : setUp ; aides : `factureDUneSocieteCorrigee()`, `proprietaireDe()`, `responsableDeTest()` ; horloge : `$this->travelTo(self::aParis('2026-10-15 10:00:00'))` ; `$this->travelTo(self::aParis('2026-11-02 09:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(FaireLAvoirDeRegularisationAction::class)` ; `->handle($this->proprietaireDe($magasin), $facture->fresh())` ; `app(EmettreLaFactureRectificativeAction::class)` ; `->handle(self::responsableDeTest($magasin), $facture->fresh())` ; `app(CloturerCaisseAction::class)` ; `->handle(self::responsableDeTest($magasin), $magasin->fresh(), '2026-11-02')` ; `app(EReportingDesParticuliers::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ RegularisationDUneFactureTest::factureDUneSocieteCorrigee() → RegularisationDUneFactureTest::factureDuMagasinDeLyon() → RegularisationDUneFactureTest::magasinDeLyon() → TestCase::ouvrirUneSociete()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ RegularisationDUneFactureTest::factureDUneSocieteCorrigee() → RegularisationDUneFactureTest::corrigerLeSirenDeLaSociete() → RegularisationDUneFactureTest::examiner() → TestCase::codeDuCourrier()
3. $this->assertSame([StatutFacture::Payee, 1, $encaissements], [$rectificative->fresh()->statut, Paiement::query()->count(), EnregistrementFiscal::query()->where('chaine', ChaineFiscale::Encaissement->value)->count()])
4. $this->assertSame([24000, false, [], []], [$cloture->totalEncaisseEnCentimes(), $apercu->aDeclarer(), $apercu->transactions, $apercu->encaissementsDeServices])
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_seules_les_factures_listees_par_l_examen_se_regularisent`

- **Ligne** : 300
- **Sort** : adapter
- **Module** : 25
- **Clé** : à reprendre par le module 25
- **Données de départ** : préparation : setUp ; fabriques : `Client (professionnel)` ; aides : `magasinDeLyon()`, `facturer()`, `proprietaireDe()`, `responsableDeTest()` ; horloge : `$this->travelTo(self::aParis('2026-10-15 10:00:00'))` ; `$this->travelTo(self::aParis('2026-11-02 10:00:00'))` ; `$this->travelTo(self::aParis('2026-11-02 10:05:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `->set($magasin->fresh())` ; `app(RegularisationDUneFacture::class)` ; `app(FaireLAvoirDeRegularisationAction::class)` ; `->handle($this->proprietaireDe($magasin), $nonDesignee->fresh())` ; `app(EmettreLaFactureRectificativeAction::class)` ; `->handle(self::responsableDeTest($magasin), $nonDesignee->fresh())`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (11) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ RegularisationDUneFactureTest::magasinDeLyon() → TestCase::ouvrirUneSociete()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ RegularisationDUneFactureTest::examiner() → TestCase::codeDuCourrier()
3. $this->assertSame([RegularisationDUneFacture::REFUS_NON_DESIGNEE, null], [$avantLaCorrection, $regularisation->refusDeLAvoir($designee->fresh())])
4. $this->assertSame([RegularisationDUneFacture::REFUS_NON_DESIGNEE, RegularisationDUneFacture::REFUS_NON_DESIGNEE], [$regularisation->refusDeLAvoir($nonDesignee->fresh()), $regularisation->refusDeLaRectificative($nonDesignee->fresh())])
5. $this->assertThrows(fn () => app(FaireLAvoirDeRegularisationAction::class)->handle($this->proprietaireDe($magasin), $nonDesignee->fresh()), LogicException::class, RegularisationDUneFacture::REFUS_NON_DESIGNEE)
6. $this->assertThrows(fn () => app(EmettreLaFactureRectificativeAction::class)->handle(self::responsableDeTest($magasin), $nonDesignee->fresh()), LogicException::class, RegularisationDUneFacture::REFUS_NON_DESIGNEE)
7. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ RegularisationDUneFactureTest::examiner() → TestCase::codeDuCourrier()
8. $this->assertSame(RegularisationDUneFacture::REFUS_NON_DESIGNEE, $regularisation->refusDeLAvoir($designee->fresh()))
9. $this->assertSame([0, 3], [Avoir::query()->count(), Facture::query()->count()])
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_facture_regularisee_et_sa_rectificative_menent_l_une_a_l_autre_pour_qui_les_voit`

- **Ligne** : 335
- **Sort** : adapter
- **Module** : 25
- **Clé** : à reprendre par le module 25
- **Données de départ** : préparation : setUp ; aides : `factureDUneSocieteCorrigee()`, `responsableDeTest()`, `membre()` ; horloge : `$this->travelTo(self::aParis('2026-10-15 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(ViewFacture::class, ['record' => $facture->getRouteKey()])` ; `Livewire::test(ViewFacture::class, ['record' => $rectificative->getRouteKey()])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ RegularisationDUneFactureTest::factureDUneSocieteCorrigee() → RegularisationDUneFactureTest::factureDuMagasinDeLyon() → RegularisationDUneFactureTest::magasinDeLyon() → TestCase::ouvrirUneSociete()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ RegularisationDUneFactureTest::factureDUneSocieteCorrigee() → RegularisationDUneFactureTest::corrigerLeSirenDeLaSociete() → RegularisationDUneFactureTest::examiner() → TestCase::codeDuCourrier()
3. ->assertSee(FactureResource::getUrl('view', ['record' => $rectificative]))
4. ->assertSee(FactureResource::getUrl('view', ['record' => $facture]))
5. $this->assertNull(FicheDUnDocument::adresse($rectificative), 'Le vendeur ne voit pas la rectificative du responsable : aucun lien ne doit y mener.')
6. $this->assertNull(FicheDUnDocument::adresse($facture))
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_facture_deja_regularisee_ne_se_regularise_plus`

- **Ligne** : 359
- **Sort** : adapter
- **Module** : 25
- **Clé** : à reprendre par le module 25
- **Données de départ** : préparation : setUp ; aides : `factureDUneSocieteCorrigee()`, `responsableDeTest()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-10-15 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(EmettreLaFactureRectificativeAction::class)` ; `->handle($responsable, $facture->fresh())` ; `app(EnregistrerAvoirAction::class)` ; `->handle($responsable, $client, [['ligne_facture_id' => $facture->lignes()->sole()->id, 'quantite' => 1]], 'Retour')` ; `Livewire::test(ViewFacture::class, ['record' => $facture->getRouteKey()])` ; `Livewire::test(CreateAvoir::class)` ; `->fillForm(['recherche' => $facture->numero])` ; `->callFormComponentAction('recherche', 'chercher')` ….
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ RegularisationDUneFactureTest::factureDUneSocieteCorrigee() → RegularisationDUneFactureTest::factureDuMagasinDeLyon() → RegularisationDUneFactureTest::magasinDeLyon() → TestCase::ouvrirUneSociete()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ RegularisationDUneFactureTest::factureDUneSocieteCorrigee() → RegularisationDUneFactureTest::corrigerLeSirenDeLaSociete() → RegularisationDUneFactureTest::examiner() → TestCase::codeDuCourrier()
3. $this->assertThrows(fn () => app(EmettreLaFactureRectificativeAction::class)->handle($responsable, $facture->fresh()), LogicException::class, RegularisationDUneFacture::REFUS_RECTIFICATIVE_DEJA_EMISE)
4. $this->assertThrows(fn () => app(EnregistrerAvoirAction::class)->handle($responsable, $client, [['ligne_facture_id' => $facture->lignes()->sole()->id, 'quantite' => 1]], 'Retour'), LogicException::class, sprintf(RegularisationDUneFacture::REFUS_FACTURE_RECTIFIEE, 'FAC-LYON-2026-000001'))
5. ->assertActionHidden('avoir')
6. $this->assertSame([sprintf(RegularisationDUneFacture::REFUS_FACTURE_RECTIFIEE, 'FAC-LYON-2026-000001')], $recherche->errors()->get('data.recherche'))
7. $this->assertThrows(fn () => app(FaireLAvoirDeRegularisationAction::class)->handle($this->proprietaireDe($magasin), $facture->fresh()), LogicException::class, RegularisationDUneFacture::REFUS_AVOIR_DEJA_EMIS)
8. $this->assertSame([1, 2], [Avoir::query()->count(), Facture::query()->count()])
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_retour_fait_avant_la_regularisation_reste_hors_de_l_avoir_et_de_la_rectificative`

- **Ligne** : 384
- **Sort** : adapter
- **Module** : 25
- **Clé** : à reprendre par le module 25
- **Données de départ** : préparation : setUp ; aides : `factureDuMagasinDeLyon()`, `responsableDeTest()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-10-15 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(EnregistrerAvoirAction::class)` ; `->handle($responsable, $client, [['ligne_facture_id' => $facture->lignes()->sole()->id, 'quantite' => 1]], 'Retour')` ; `app(FaireLAvoirDeRegularisationAction::class)` ; `->handle($this->proprietaireDe($magasin), $facture->fresh())` ; `app(EmettreLaFactureRectificativeAction::class)` ; `->handle($responsable, $facture->fresh())`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ RegularisationDUneFactureTest::factureDuMagasinDeLyon() → RegularisationDUneFactureTest::magasinDeLyon() → TestCase::ouvrirUneSociete()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ RegularisationDUneFactureTest::corrigerLeSirenDeLaSociete() → RegularisationDUneFactureTest::examiner() → TestCase::codeDuCourrier()
3. $this->assertSame([2, '240.00', '200.00', '40.00'], [$avoir->lignes()->sole()->quantite, $avoir->total_ttc, $avoir->total_ht, $avoir->total_tva])
4. $this->assertSame([2, '240.00', '200.00', '40.00'], [$rectificative->lignes()->sole()->quantite, $rectificative->total_ttc, $rectificative->total_ht, $rectificative->total_tva])
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_facture_de_plusieurs_lignes_a_deux_taux_se_regularise_ligne_par_ligne_au_centime`

- **Ligne** : 407
- **Sort** : adapter
- **Module** : 25
- **Clé** : à reprendre par le module 25
- **Données de départ** : préparation : setUp ; fabriques : `Client (professionnel)`, `Produit` ; aides : `magasinDeLyon()`, `facturer()`, `responsableDeTest()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-10-15 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(EnregistrerAvoirAction::class)` ; `->handle($responsable, $client, [['ligne_facture_id' => $facture->lignes()->orderBy('ordre')->first()->id, 'quantite' => 1]], 'Retour')` ; `app(FaireLAvoirDeRegularisationAction::class)` ; `->handle($this->proprietaireDe($magasin), $facture->fresh())` ; `app(EmettreLaFactureRectificativeAction::class)` ; `->handle($responsable, $facture->fresh())`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ RegularisationDUneFactureTest::magasinDeLyon() → TestCase::ouvrirUneSociete()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ RegularisationDUneFactureTest::corrigerLeSirenDeLaSociete() → RegularisationDUneFactureTest::examiner() → TestCase::codeDuCourrier()
3. $this->assertSame($attendues, $avoir->lignes()->orderBy('id')->get()->map(fn ($ligne): array => [$ligne->quantite, $ligne->montant_ht, $ligne->montant_tva, $ligne->montant_ttc])->all())
4. $this->assertSame(['51.67', '8.88', '60.55'], [$avoir->total_ht, $avoir->total_tva, $avoir->total_ttc])
5. $this->assertSame([['LAMPE', '25.00', 1, '20.84', '4.16', '25.00'], ['THE', '10.55', 1, '10.00', '0.55', '10.55'], ['VASE', '25.00', 1, '20.83', '4.17', '25.00']], $rectificative->lignes()->orderBy('ordre')->get()->map(fn ($ligne): array => [$ligne->reference, $ligne->prix_unitaire_ttc, $ligne->quantite, $ligne->montant_ht, $ligne->montant_tva, $ligne->montant_ttc])->all())
6. $this->assertSame(['51.67', '8.88', '60.55'], [$rectificative->total_ht, $rectificative->total_tva, $rectificative->total_ttc])
7. $this->assertTrue($avoir->factureRegularisee()->is($facture))
8. $this->assertSame([StatutFacture::Payee, 6055], [$facture->fresh()->statut, $rectificative->fresh()->resteDuEnCentimes()])
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_rectificative_reprend_sans_recalcul_le_reste_des_lignes_rendues_par_plusieurs_avoirs`

- **Ligne** : 451
- **Sort** : adapter
- **Module** : 25
- **Clé** : à reprendre par le module 25
- **Données de départ** : préparation : setUp ; fabriques : `Client (professionnel)`, `Produit` ; aides : `magasinDeLyon()`, `facturer()`, `responsableDeTest()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-10-15 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(EnregistrerAvoirAction::class)` ; `->handle($responsable, $client, [['ligne_facture_id' => $ligne->id, 'quantite' => 2]], 'Retour')` ; `app(FaireLAvoirDeRegularisationAction::class)` ; `->handle($this->proprietaireDe($magasin), $facture->fresh())` ; `app(EmettreLaFactureRectificativeAction::class)` ; `->handle($responsable, $facture->fresh())`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ RegularisationDUneFactureTest::magasinDeLyon() → TestCase::ouvrirUneSociete()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ RegularisationDUneFactureTest::corrigerLeSirenDeLaSociete() → RegularisationDUneFactureTest::examiner() → TestCase::codeDuCourrier()
3. $this->assertSame(['5.07', '1.02', '6.09'], [$facture->total_ht, $facture->total_tva, $facture->total_ttc])
4. $this->assertSame([['VIS', 1, '0.83', '0.17', '1.00'], ['ECROU', 1, '0.85', '0.18', '1.03']], $rectificative->lignes()->orderBy('ordre')->get()->map(fn ($ligne): array => [$ligne->reference, $ligne->quantite, $ligne->montant_ht, $ligne->montant_tva, $ligne->montant_ttc])->all())
5. $this->assertSame(['1.68', '0.35', '2.03'], [$rectificative->total_ht, $rectificative->total_tva, $rectificative->total_ttc])
6. $this->assertTrue(BigDecimal::of($rectificative->total_ht)->multipliedBy('0.20')->minus($rectificative->total_tva)->abs()->isEqualTo('0.014'), 'La TVA de la rectificative s\'écarte de 1,4 centime de sa base × 20 %.')
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_proprietaire_fait_l_avoir_de_regularisation_mais_jamais_la_facture_rectificative`

- **Ligne** : 481
- **Sort** : adapter
- **Module** : 25
- **Clé** : à reprendre par le module 25
- **Données de départ** : préparation : setUp ; aides : `factureDUneSocieteCorrigee()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-10-15 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(ViewFacture::class, ['record' => $facture->getRouteKey()])` ; `app(EmettreLaFactureRectificativeAction::class)` ; `->handle($proprietaire, $facture->fresh())` ; `DB::table('factures')` ; `app(FaireLAvoirDeRegularisationAction::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ RegularisationDUneFactureTest::factureDUneSocieteCorrigee() → RegularisationDUneFactureTest::factureDuMagasinDeLyon() → RegularisationDUneFactureTest::magasinDeLyon() → TestCase::ouvrirUneSociete()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ RegularisationDUneFactureTest::factureDUneSocieteCorrigee() → RegularisationDUneFactureTest::corrigerLeSirenDeLaSociete() → RegularisationDUneFactureTest::examiner() → TestCase::codeDuCourrier()
3. ->assertActionVisible('faireLAvoirDeRegularisation')
4. ->assertActionHidden('emettreLaFactureRectificative')
5. $this->assertThrows(fn () => app(EmettreLaFactureRectificativeAction::class)->handle($proprietaire, $facture->fresh()), AuthorizationException::class)
6. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('factures')->insert(['magasin_id' => $magasin->id, 'client_id' => $facture->client_id, 'type_client' => 'professionnel', 'cree_par' => $proprietaire->id, 'facture_rectifiee_id' => $facture->id, 'created_at' => now(), 'updated_at' => now(),])), QueryException::class, GardesDeLaVente::MESSAGE)
7. $this->assertSame(0, Facture::query()->whereNotNull('facture_rectifiee_id')->count())
8. $this->assertSame([$proprietaire->id, true], [$avoir->cree_par, $avoir->estUneRegularisation()])
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_compte_d_un_cabinet_lie_ne_fait_ni_l_avoir_ni_la_rectificative`

- **Ligne** : 514
- **Sort** : adapter
- **Module** : 25
- **Clé** : à reprendre par le module 25
- **Données de départ** : préparation : setUp ; aides : `factureDUneSocieteCorrigee()`, `collaborateurDuCabinetLie()` ; horloge : `$this->travelTo(self::aParis('2026-10-15 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(ViewFacture::class, ['record' => $facture->getRouteKey()])` ; `app(FaireLAvoirDeRegularisationAction::class)` ; `->handle($collaborateur, $facture->fresh())` ; `app(EmettreLaFactureRectificativeAction::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (11) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ RegularisationDUneFactureTest::factureDUneSocieteCorrigee() → RegularisationDUneFactureTest::factureDuMagasinDeLyon() → RegularisationDUneFactureTest::magasinDeLyon() → TestCase::ouvrirUneSociete()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ RegularisationDUneFactureTest::factureDUneSocieteCorrigee() → RegularisationDUneFactureTest::corrigerLeSirenDeLaSociete() → RegularisationDUneFactureTest::examiner() → TestCase::codeDuCourrier()
3. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet()
4. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
5. ->assertActionHidden('faireLAvoirDeRegularisation')
6. ->assertActionHidden('emettreLaFactureRectificative')
7. $this->assertThrows(fn () => app(FaireLAvoirDeRegularisationAction::class)->handle($collaborateur, $facture->fresh()), AuthorizationException::class)
8. $this->assertThrows(fn () => app(EmettreLaFactureRectificativeAction::class)->handle($collaborateur, $facture->fresh()), AuthorizationException::class)
9. $this->assertSame([0, 1], [Avoir::query()->count(), Facture::query()->count()])
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_vendeur_ne_regularise_que_les_factures_qu_il_voit`

- **Ligne** : 536
- **Sort** : adapter
- **Module** : 25
- **Clé** : à reprendre par le module 25
- **Données de départ** : préparation : setUp ; aides : `factureDUneSocieteCorrigee()`, `membre()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-10-15 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(FaireLAvoirDeRegularisationAction::class)` ; `->handle($sesVentes, $facture->fresh())` ; `app(EmettreLaFactureRectificativeAction::class)` ; `->handle($this->proprietaireDe($magasin), $facture->fresh())` ; `->handle($toutes, $facture->fresh())`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ RegularisationDUneFactureTest::factureDUneSocieteCorrigee() → RegularisationDUneFactureTest::factureDuMagasinDeLyon() → RegularisationDUneFactureTest::magasinDeLyon() → TestCase::ouvrirUneSociete()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ RegularisationDUneFactureTest::factureDUneSocieteCorrigee() → RegularisationDUneFactureTest::corrigerLeSirenDeLaSociete() → RegularisationDUneFactureTest::examiner() → TestCase::codeDuCourrier()
3. $this->assertThrows(fn () => app(FaireLAvoirDeRegularisationAction::class)->handle($sesVentes, $facture->fresh()), AuthorizationException::class)
4. $this->assertThrows(fn () => app(EmettreLaFactureRectificativeAction::class)->handle($sesVentes, $facture->fresh()), AuthorizationException::class)
5. $this->assertSame([0, 1], [Avoir::query()->count(), Facture::query()->count()])
6. $this->assertSame([$toutes->id, $facture->id], [$rectificative->cree_par, $rectificative->facture_rectifiee_id])
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_credit_reserve_d_un_avoir_de_regularisation_figure_parmi_les_avoirs_non_utilises`

- **Ligne** : 558
- **Sort** : adapter
- **Module** : 25
- **Clé** : à reprendre par le module 25
- **Données de départ** : préparation : setUp ; aides : `factureDUneSocieteCorrigee()`, `proprietaireDe()`, `responsableDeTest()` ; horloge : `$this->travelTo(self::aParis('2026-10-15 10:00:00'))` ; `$this->travelTo(self::aParis('2026-11-02 10:05:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(FaireLAvoirDeRegularisationAction::class)` ; `->handle($proprietaire, $facture->fresh())` ; `app(EmettreLaFactureRectificativeAction::class)` ; `->handle(self::responsableDeTest($magasin), $facture->fresh())`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ RegularisationDUneFactureTest::factureDUneSocieteCorrigee() → RegularisationDUneFactureTest::factureDuMagasinDeLyon() → RegularisationDUneFactureTest::magasinDeLyon() → TestCase::ouvrirUneSociete()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ RegularisationDUneFactureTest::factureDUneSocieteCorrigee() → RegularisationDUneFactureTest::corrigerLeSirenDeLaSociete() → RegularisationDUneFactureTest::examiner() → TestCase::codeDuCourrier()
3. $this->assertSame(['240,00 €', 'Réservé à la facture rectificative de la facture n° '.$facture->numero, 'Avoirs '.$avoir->numero], [$ligne['montant'] ?? null, $ligne['badge'] ?? null, $ligne['description'] ?? null])
4. $this->assertNull($credits())
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_tant_que_la_rectificative_manque_le_credit_lui_reste_reserve`

- **Ligne** : 589
- **Sort** : adapter
- **Module** : 25
- **Clé** : à reprendre par le module 25
- **Données de départ** : préparation : setUp ; aides : `factureDUneSocieteCorrigee()`, `facturer()`, `proprietaireDe()`, `responsableDeTest()` ; horloge : `$this->travelTo(self::aParis('2026-10-15 10:00:00'))` ; `$this->travelTo(self::aParis('2026-11-02 10:05:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(FaireLAvoirDeRegularisationAction::class)` ; `->handle($this->proprietaireDe($magasin), $facture->fresh())` ; `app(ContrePasserPaiementAction::class)` ; `->handle($this->proprietaireDe($magasin), $paiementRejete, 'Virement rejeté par la banque')` ; `Livewire::test(ViewAvoir::class, ['record' => $avoir->getRouteKey()])` ; `app(EmettreLaFactureRectificativeAction::class)` ; `->handle(self::responsableDeTest($magasin), $facture->fresh())`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ RegularisationDUneFactureTest::factureDUneSocieteCorrigee() → RegularisationDUneFactureTest::factureDuMagasinDeLyon() → RegularisationDUneFactureTest::magasinDeLyon() → TestCase::ouvrirUneSociete()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ RegularisationDUneFactureTest::factureDUneSocieteCorrigee() → RegularisationDUneFactureTest::corrigerLeSirenDeLaSociete() → RegularisationDUneFactureTest::examiner() → TestCase::codeDuCourrier()
3. $this->assertSame([24000, 0, 12000, 12000], [$avoir->fresh()->creditEnCentimes(), $client->fresh()->soldeCrediteurEnCentimes(), $autreDue->fresh()->resteDuEnCentimes(), $emiseEnsuite->fresh()->resteDuEnCentimes()])
4. $this->assertFalse(Client::query()->avecUnCreditDAvoir()->exists())
5. ->assertSee(['Crédit réservé à sa facture rectificative', '240,00', 'Lignes régularisées, sans retour en stock', $avoir->fresh()->mentionDeRegularisation()])
6. ->assertDontSee(['Crédit encore disponible', 'Produits retournés'])
7. $this->assertSame([[$rectificative->id, '240.00']], $this->imputationsDe($avoir))
8. $this->assertSame([StatutFacture::Payee, 0], [$rectificative->fresh()->statut, $avoir->fresh()->creditEnCentimes()])
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_rectificative_signe_le_credit_reserve_de_l_avoir_de_regularisation`

- **Ligne** : 618
- **Sort** : adapter
- **Module** : 25
- **Clé** : à reprendre par le module 25
- **Données de départ** : préparation : setUp ; aides : `factureDUneSocieteCorrigee()` ; horloge : `$this->travelTo(self::aParis('2026-10-15 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(VerificateurIntegrite::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ RegularisationDUneFactureTest::factureDUneSocieteCorrigee() → RegularisationDUneFactureTest::factureDuMagasinDeLyon() → RegularisationDUneFactureTest::magasinDeLyon() → TestCase::ouvrirUneSociete()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ RegularisationDUneFactureTest::factureDUneSocieteCorrigee() → RegularisationDUneFactureTest::corrigerLeSirenDeLaSociete() → RegularisationDUneFactureTest::examiner() → TestCase::codeDuCourrier()
3. $this->assertSame([[$rectificative->id, '240.00']], $this->imputationsDe($avoir))
4. $this->assertSame([StatutFacture::Payee, 0], [$rectificative->fresh()->statut, $avoir->fresh()->creditEnCentimes()])
5. $this->assertSame([[['avoir_id' => $avoir->id, 'numero' => $avoir->numero, 'montant' => 24000]], []], [$this->contenuSigne($rectificative)['donnees']['contexte']['credits_avoir'], $this->contenuSigne($avoir)['donnees']['contexte']['imputations']],)
6. $this->assertSame([], app(VerificateurIntegrite::class)->verifier($magasin->fresh())->anomalies())
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_client_garde_son_autre_credit`

- **Ligne** : 641
- **Sort** : adapter
- **Module** : 25
- **Clé** : à reprendre par le module 25
- **Données de départ** : préparation : setUp ; aides : `factureDuMagasinDeLyon()`, `facturer()`, `responsableDeTest()` ; horloge : `$this->travelTo(self::aParis('2026-10-15 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(EnregistrerAvoirAction::class)` ; `->handle(self::responsableDeTest($magasin), $client, [['ligne_facture_id' => $autre->lignes()->sole()->id, 'quantite' => 1]], 'Retour')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ RegularisationDUneFactureTest::factureDuMagasinDeLyon() → RegularisationDUneFactureTest::magasinDeLyon() → TestCase::ouvrirUneSociete()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ RegularisationDUneFactureTest::corrigerLeSirenDeLaSociete() → RegularisationDUneFactureTest::examiner() → TestCase::codeDuCourrier()
3. $this->assertSame([[$rectificative->id, '240.00']], $this->imputationsDe($avoir))
4. $this->assertSame([], $this->imputationsDe($retour))
5. $this->assertSame([StatutFacture::Payee, 0, 12000], [$rectificative->fresh()->statut, $avoir->fresh()->creditEnCentimes(), $client->fresh()->soldeCrediteurEnCentimes()])
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_avoir_fait_entre_les_deux_gestes_ne_regle_pas_la_rectificative`

- **Ligne** : 665
- **Sort** : adapter
- **Module** : 25
- **Clé** : à reprendre par le module 25
- **Données de départ** : préparation : setUp ; aides : `factureDUneSocieteCorrigee()`, `facturer()`, `responsableDeTest()` ; horloge : `$this->travelTo(self::aParis('2026-10-15 10:00:00'))` ; `$this->travelTo(self::aParis('2026-11-02 10:05:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(EnregistrerAvoirAction::class)` ; `->handle(self::responsableDeTest($magasin), $client, [['ligne_facture_id' => $autre->lignes()->sole()->id, 'quantite' => 1]], 'Retour')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ RegularisationDUneFactureTest::factureDUneSocieteCorrigee() → RegularisationDUneFactureTest::factureDuMagasinDeLyon() → RegularisationDUneFactureTest::magasinDeLyon() → TestCase::ouvrirUneSociete()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ RegularisationDUneFactureTest::factureDUneSocieteCorrigee() → RegularisationDUneFactureTest::corrigerLeSirenDeLaSociete() → RegularisationDUneFactureTest::examiner() → TestCase::codeDuCourrier()
3. $this->assertSame([[$rectificative->id, '240.00']], $this->imputationsDe($avoir))
4. $this->assertSame([], $this->imputationsDe($retour))
5. $this->assertSame([StatutFacture::Payee, 0, 12000], [$rectificative->fresh()->statut, $avoir->fresh()->creditEnCentimes(), $client->fresh()->soldeCrediteurEnCentimes()])
6. $this->assertThrows(fn () => $this->payer($rectificative->fresh(), '240.00'), LogicException::class, 'Impossible d\'encaisser un paiement sur une facture au statut [payee].')
7. $this->assertSame(['240.00', '120.00'], Paiement::query()->orderBy('id')->pluck('montant')->all())
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_rectificative_ne_s_emet_qu_apres_l_avoir_de_regularisation`

- **Ligne** : 693
- **Sort** : adapter
- **Module** : 25
- **Clé** : à reprendre par le module 25
- **Données de départ** : préparation : setUp ; aides : `factureDUneSocieteCorrigee()`, `responsableDeTest()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-10-15 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(RegularisationDUneFacture::class)` ; `app(EmettreLaFactureRectificativeAction::class)` ; `->handle($responsable, $facture->fresh())` ; `Livewire::test(ViewFacture::class, ['record' => $facture->getRouteKey()])` ; `app(FaireLAvoirDeRegularisationAction::class)` ; `->handle($this->proprietaireDe($magasin), $facture->fresh())`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (12) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ RegularisationDUneFactureTest::factureDUneSocieteCorrigee() → RegularisationDUneFactureTest::factureDuMagasinDeLyon() → RegularisationDUneFactureTest::magasinDeLyon() → TestCase::ouvrirUneSociete()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ RegularisationDUneFactureTest::factureDUneSocieteCorrigee() → RegularisationDUneFactureTest::corrigerLeSirenDeLaSociete() → RegularisationDUneFactureTest::examiner() → TestCase::codeDuCourrier()
3. $this->assertSame($refus, app(RegularisationDUneFacture::class)->refusDeLaRectificative($facture->fresh()))
4. $this->assertThrows(fn () => app(EmettreLaFactureRectificativeAction::class)->handle($responsable, $facture->fresh()), LogicException::class, $refus)
5. ->assertActionVisible('faireLAvoirDeRegularisation')
6. ->assertActionHidden('emettreLaFactureRectificative')
7. $this->assertSame([0, 1], [Avoir::query()->count(), Facture::query()->count()])
8. $this->assertNull(app(RegularisationDUneFacture::class)->refusDeLaRectificative($facture->fresh()))
9. ->assertActionHidden('faireLAvoirDeRegularisation')
10. ->assertActionVisible('emettreLaFactureRectificative')
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_contre_passation_avant_la_rectificative_se_regle_sur_le_credit_reserve`

- **Ligne** : 725
- **Sort** : adapter
- **Module** : 25
- **Clé** : à reprendre par le module 25
- **Données de départ** : préparation : setUp ; aides : `factureDuMagasinDeLyon()`, `facturer()`, `responsableDeTest()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-10-15 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(EnregistrerAvoirAction::class)` ; `->handle(self::responsableDeTest($magasin), $client, [['ligne_facture_id' => $autre->lignes()->sole()->id, 'quantite' => 1]], 'Retour')` ; `app(FaireLAvoirDeRegularisationAction::class)` ; `->handle($this->proprietaireDe($magasin), $facture->fresh())` ; `app(ContrePasserPaiementAction::class)` ; `->handle($this->proprietaireDe($magasin), $paiement->fresh(), 'Virement rejeté par la banque')` ; `app(EmettreLaFactureRectificativeAction::class)` ; `->handle(self::responsableDeTest($magasin), $facture->fresh())` ….
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ RegularisationDUneFactureTest::factureDuMagasinDeLyon() → RegularisationDUneFactureTest::magasinDeLyon() → TestCase::ouvrirUneSociete()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ RegularisationDUneFactureTest::corrigerLeSirenDeLaSociete() → RegularisationDUneFactureTest::examiner() → TestCase::codeDuCourrier()
3. $this->assertSame([[[$facture->id, '240.00']], [], StatutFacture::Payee, 0, 12000], [$this->imputationsDe($avoir), $this->imputationsDe($retour), $facture->fresh()->statut, $avoir->fresh()->creditEnCentimes(), $client->fresh()->soldeCrediteurEnCentimes()])
4. $this->assertSame([[$rectificative->id, '120.00']], $this->imputationsDe($retour))
5. $this->assertSame([StatutFacture::PartiellementPayee, 12000, 0], [$rectificative->fresh()->statut, $rectificative->fresh()->resteDuEnCentimes(), $client->fresh()->soldeCrediteurEnCentimes()])
6. $this->assertSame([], app(VerificateurIntegrite::class)->verifier($magasin->fresh())->anomalies())
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_retour_sur_la_rectificative_rend_au_stock_ce_que_la_vente_d_origine_a_sorti`

- **Ligne** : 754
- **Sort** : adapter
- **Module** : 25
- **Clé** : à reprendre par le module 25
- **Données de départ** : préparation : setUp ; aides : `factureDuMagasinDeLyon()`, `responsableDeTest()` ; horloge : `$this->travelTo(self::aParis('2026-10-15 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(EnregistrerAvoirAction::class)` ; `->handle($responsable, $client, [['ligne_facture_id' => $facture->lignes()->sole()->id, 'quantite' => 1]], 'Retour avant la correction')` ; `->handle($responsable, $client, [['ligne_facture_id' => $ligne->id, 'quantite' => 1]], 'Retour')` ; `(new LigneAvoir)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ RegularisationDUneFactureTest::factureDuMagasinDeLyon() → RegularisationDUneFactureTest::magasinDeLyon() → TestCase::ouvrirUneSociete()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ RegularisationDUneFactureTest::corrigerLeSirenDeLaSociete() → RegularisationDUneFactureTest::examiner() → TestCase::codeDuCourrier()
3. $this->assertSame(8, $produit->fresh()->stock_quantite)
4. $this->assertSame([9, 10, $coutMoyen], [$stockApresLePremier, $produit->fresh()->stock_quantite, $produit->fresh()->cmup_ht])
5. $this->assertSame([[1, $avantLaCorrection->lignes()->sole()->id], [1, $premier->lignes()->sole()->id], [1, $second->lignes()->sole()->id]], MouvementStock::query()->where('type', TypeMouvementStock::RetourClient->value)->where('source_type', (new LigneAvoir)->getMorphClass())->orderBy('id')->get() ->map(fn (MouvementStock $mouvement): array => [$mouvement->quantite, (int) $mouvement->source_id])->all(),)
6. $this->assertSame([0, 0], [$facture->fresh()->quantiteSortieDuStock($produit), $rectificative->fresh()->quantiteSortieDuStock($produit)])
7. $this->assertThrows(fn () => app(EnregistrerAvoirAction::class)->handle($responsable, $client, [['ligne_facture_id' => $ligne->id, 'quantite' => 1]], 'Retour'), LogicException::class, 'ne peut pas être créditée au-delà de la quantité restante (0)')
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_retour_sur_la_rectificative_ne_rend_jamais_plus_que_ce_que_la_vente_a_sorti`

- **Ligne** : 785
- **Sort** : adapter
- **Module** : 25
- **Clé** : à reprendre par le module 25
- **Données de départ** : préparation : setUp ; fabriques : `Client (professionnel)`, `Produit` ; aides : `magasinDeLyon()`, `facturer()`, `responsableDeTest()` ; horloge : `$this->travelTo(self::aParis('2026-10-15 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(EnregistrerAvoirAction::class)` ; `->handle(self::responsableDeTest($magasin), $client, [['ligne_facture_id' => $rectificative->lignes()->sole()->id, 'quantite' => 2]], 'Retour')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ RegularisationDUneFactureTest::magasinDeLyon() → TestCase::ouvrirUneSociete()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ RegularisationDUneFactureTest::corrigerLeSirenDeLaSociete() → RegularisationDUneFactureTest::examiner() → TestCase::codeDuCourrier()
3. $this->assertSame([0, 0], [$produit->fresh()->stock_quantite, MouvementStock::query()->count()])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_entre_la_correction_et_la_regularisation_une_facture_designee_ne_recoit_pas_d_avoir_ordinaire`

- **Ligne** : 809
- **Sort** : adapter
- **Module** : 25
- **Clé** : à reprendre par le module 25
- **Données de départ** : préparation : setUp ; aides : `factureDUneSocieteCorrigee()`, `responsableDeTest()` ; horloge : `$this->travelTo(self::aParis('2026-10-15 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(EnregistrerAvoirAction::class)` ; `->handle($responsable, $client, [['ligne_facture_id' => $facture->lignes()->sole()->id, 'quantite' => 1]], 'Retour')` ; `Livewire::test(ListFactures::class)` ; `Livewire::test(ViewFacture::class, ['record' => $facture->getRouteKey()])` ; `Livewire::test(CreateAvoir::class)` ; `->fillForm(['recherche' => $facture->numero])` ; `->callFormComponentAction('recherche', 'chercher')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ RegularisationDUneFactureTest::factureDUneSocieteCorrigee() → RegularisationDUneFactureTest::factureDuMagasinDeLyon() → RegularisationDUneFactureTest::magasinDeLyon() → TestCase::ouvrirUneSociete()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ RegularisationDUneFactureTest::factureDUneSocieteCorrigee() → RegularisationDUneFactureTest::corrigerLeSirenDeLaSociete() → RegularisationDUneFactureTest::examiner() → TestCase::codeDuCourrier()
3. $this->assertThrows(fn () => app(EnregistrerAvoirAction::class)->handle($responsable, $client, [['ligne_facture_id' => $facture->lignes()->sole()->id, 'quantite' => 1]], 'Retour'), LogicException::class, $refus)
4. ->assertTableActionHidden('avoir', $facture)
5. ->assertActionHidden('avoir')
6. ->assertActionVisible('faireLAvoirDeRegularisation')
7. $this->assertSame([$refus], $recherche->errors()->get('data.recherche'))
8. $this->assertSame([0, 3], [Avoir::query()->count(), $facture->fresh()->lignes()->sole()->quantiteCreditableRestante()])
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_facture_designee_deja_entierement_creditee_n_a_plus_rien_a_rendre`

- **Ligne** : 837
- **Sort** : adapter
- **Module** : 25
- **Clé** : à reprendre par le module 25
- **Données de départ** : préparation : setUp ; aides : `factureDuMagasinDeLyon()`, `responsableDeTest()`, `facturer()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-10-15 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(EnregistrerAvoirAction::class)` ; `->handle($responsable, $client, [['ligne_facture_id' => $facture->lignes()->sole()->id, 'quantite' => 2]], 'Retour')` ; `app(FaireLAvoirDeRegularisationAction::class)` ; `->handle($this->proprietaireDe($magasin), $enAttente->fresh())` ; `Livewire::test(ViewFacture::class, ['record' => $facture->getRouteKey()])` ; `Livewire::test(CreateAvoir::class)` ; `->fillForm(['recherche' => $facture->numero])` ; `->callFormComponentAction('recherche', 'chercher')` ….
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ RegularisationDUneFactureTest::factureDuMagasinDeLyon() → RegularisationDUneFactureTest::magasinDeLyon() → TestCase::ouvrirUneSociete()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ RegularisationDUneFactureTest::corrigerLeSirenDeLaSociete() → RegularisationDUneFactureTest::examiner() → TestCase::codeDuCourrier()
3. $this->assertSame([true, RegularisationDUneFacture::REFUS_RIEN_A_REGULARISER, RegularisationDUneFacture::REFUS_RIEN_A_REGULARISER, null], [$regularisation->estDesignee($facture), $regularisation->refusDeLAvoir($facture), $regularisation->refusDeLaRectificative($facture), $regularisation->refusDUnAvoirOrdinaire($facture)],)
4. ->assertActionHidden('faireLAvoirDeRegularisation')
5. ->assertActionHidden('emettreLaFactureRectificative')
6. ->assertActionHidden('avoir')
7. $this->assertSame(['La facture FAC-LYON-2026-000001 est déjà entièrement créditée : elle n\'a plus rien à rendre.'], $recherche->errors()->get('data.recherche'))
8. $this->assertSame([sprintf(RegularisationDUneFacture::REFUS_RETOUR_AVANT_REGULARISATION, $enAttente->numero)], $recherche->errors()->get('data.recherche'))
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_liste_des_factures_lit_une_seule_fois_la_derniere_decision_d_examen`

- **Ligne** : 869
- **Sort** : adapter
- **Module** : 25
- **Clé** : à reprendre par le module 25
- **Données de départ** : préparation : setUp ; fabriques : `Client (professionnel)` ; aides : `magasinDeLyon()`, `facturer()`, `responsableDeTest()` ; horloge : `$this->travelTo(self::aParis('2026-10-15 10:00:00'))` ; `$this->travelTo(self::aParis('2026-11-02 10:05:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(ListFactures::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ RegularisationDUneFactureTest::magasinDeLyon() → TestCase::ouvrirUneSociete()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ RegularisationDUneFactureTest::corrigerLeSirenDeLaSociete() → RegularisationDUneFactureTest::examiner() → TestCase::codeDuCourrier()
3. $this->assertSame(1, $lecturesDuJournal)
4. $liste->assertTableActionHidden('avoir', (string) $facture->getKey())
5. $liste->assertTableActionVisible('avoir', (string) $emiseEnsuite->getKey())
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_retour_se_fait_sur_la_rectificative_sous_l_identite_corrigee`

- **Ligne** : 897
- **Sort** : adapter
- **Module** : 25
- **Clé** : à reprendre par le module 25
- **Données de départ** : préparation : setUp ; aides : `factureDUneSocieteCorrigee()`, `responsableDeTest()` ; horloge : `$this->travelTo(self::aParis('2026-10-15 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(ViewFacture::class, ['record' => $rectificative->getRouteKey()])` ; `app(EnregistrerAvoirAction::class)` ; `->handle($responsable, $client, [['ligne_facture_id' => $rectificative->lignes()->sole()->id, 'quantite' => 1]], 'Retour')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ RegularisationDUneFactureTest::factureDUneSocieteCorrigee() → RegularisationDUneFactureTest::factureDuMagasinDeLyon() → RegularisationDUneFactureTest::magasinDeLyon() → TestCase::ouvrirUneSociete()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ RegularisationDUneFactureTest::factureDUneSocieteCorrigee() → RegularisationDUneFactureTest::corrigerLeSirenDeLaSociete() → RegularisationDUneFactureTest::examiner() → TestCase::codeDuCourrier()
3. $this->assertSame([StatutFacture::Emise, 36000, [[$facture->id, '360.00']]], [$rectificative->fresh()->statut, $rectificative->fresh()->resteDuEnCentimes(), $this->imputationsDe($avoirDeRegularisation)])
4. ->assertActionVisible('avoir')
5. $this->assertSame([(string) $magasin->societe->fresh()->siren, (string) $magasin->societe->fresh()->siren], [(string) $retour->emetteur()->siren, (string) $rectificative->emetteur()->siren])
6. $this->assertSame([3, '360.00'], [$avoirDeRegularisation->lignes()->sole()->quantite, $avoirDeRegularisation->total_ttc])
7. $this->assertSame([[$rectificative->id, '120.00']], $this->imputationsDe($retour))
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_demande_repetee_ne_regularise_qu_une_fois`

- **Ligne** : 918
- **Sort** : adapter
- **Module** : 25
- **Clé** : à reprendre par le module 25
- **Données de départ** : préparation : setUp ; aides : `factureDUneSocieteCorrigee()`, `responsableDeTest()` ; horloge : `$this->travelTo(self::aParis('2026-10-15 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(FaireLAvoirDeRegularisationAction::class)` ; `->handle($responsable, $facture, $jetonDeLAvoir)` ; `->handle($responsable, $facture->fresh(), $jetonDeLAvoir)` ; `app(EmettreLaFactureRectificativeAction::class)` ; `->handle($responsable, $facture->fresh(), $jetonDeLaRectificative)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ RegularisationDUneFactureTest::factureDUneSocieteCorrigee() → RegularisationDUneFactureTest::factureDuMagasinDeLyon() → RegularisationDUneFactureTest::magasinDeLyon() → TestCase::ouvrirUneSociete()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ RegularisationDUneFactureTest::factureDUneSocieteCorrigee() → RegularisationDUneFactureTest::corrigerLeSirenDeLaSociete() → RegularisationDUneFactureTest::examiner() → TestCase::codeDuCourrier()
3. $this->assertSame([$avoir->id, $rectificative->id], [$repetition->id, $repetitionDeLaRectificative->id])
4. $this->assertSame([1, 2], [Avoir::query()->count(), Facture::query()->count()])
5. $this->assertThrows(fn () => app(EmettreLaFactureRectificativeAction::class)->handle($responsable, $facture->fresh(), $jetonDeLAvoir), LogicException::class)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_fiche_d_une_facture_designee_propose_les_deux_gestes_a_qui_peut_les_faire`

- **Ligne** : 945
- **Sort** : adapter
- **Module** : 25
- **Clé** : à reprendre par le module 25
- **Données de départ** : préparation : setUp ; aides : `factureDUneSocieteCorrigee()`, `facturer()`, `responsableDeTest()` ; horloge : `$this->travelTo(self::aParis('2026-10-15 10:00:00'))` ; `$this->travelTo(self::aParis('2026-11-02 10:05:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(ViewFacture::class, ['record' => $nonDesignee->getRouteKey()])` ; `Livewire::test(ViewFacture::class, ['record' => $facture->getRouteKey()])` ; `->callAction('faireLAvoirDeRegularisation')` ; `->callAction('emettreLaFactureRectificative')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (17) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ RegularisationDUneFactureTest::factureDUneSocieteCorrigee() → RegularisationDUneFactureTest::factureDuMagasinDeLyon() → RegularisationDUneFactureTest::magasinDeLyon() → TestCase::ouvrirUneSociete()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ RegularisationDUneFactureTest::factureDUneSocieteCorrigee() → RegularisationDUneFactureTest::corrigerLeSirenDeLaSociete() → RegularisationDUneFactureTest::examiner() → TestCase::codeDuCourrier()
3. ->assertActionHidden('faireLAvoirDeRegularisation')
4. ->assertActionHidden('emettreLaFactureRectificative')
5. ->assertActionHidden('emettreLaFactureRectificative')
6. ->assertHasNoActionErrors()
7. ->assertRedirect(AvoirResource::getUrl('view', ['record' => Avoir::query()->sole()]))
8. ->assertActionHidden('faireLAvoirDeRegularisation')
9. ->assertHasNoActionErrors()
10. $fiche->assertRedirect(FactureResource::getUrl('view', ['record' => $rectificative]))
11. ->assertActionHidden('emettreLaFactureRectificative')
12. ->assertActionHidden('avoir')
13. ->assertSee([$rectificative->numero, 'Lignes régularisées, sans retour en stock'])
14. ->assertDontSee('Produits retournés')
15. $this->assertSame([$facture->id, StatutFacture::Emise], [$rectificative->facture_rectifiee_id, $rectificative->statut])
16. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
17. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_regularisation_reste_dans_son_magasin_et_dans_sa_societe`

- **Ligne** : 981
- **Sort** : adapter
- **Module** : 25
- **Clé** : à reprendre par le module 25
- **Données de départ** : préparation : setUp ; fabriques : `Client (professionnel)` ; aides : `magasinDeLyon()`, `ouvrirUnAutreMagasin()`, `facturer()`, `ouvrirUneSociete()`, `proprietaireDe()`, `responsableDeTest()` ; horloge : `$this->travelTo(self::aParis('2026-10-15 10:00:00'))` ; `$this->travelTo(self::aParis('2026-11-02 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `->set($lyon->fresh())` ; `app(FaireLAvoirDeRegularisationAction::class)` ; `->handle($this->proprietaireDe($lyon), $factureDeVilleurbanne)` ; `app(EmettreLaFactureRectificativeAction::class)` ; `->handle(self::responsableDeTest($lyon), $factureDeVilleurbanne)` ; `->set($autre->fresh())` ; `app(RegularisationDUneFacture::class)` ….
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (11) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ RegularisationDUneFactureTest::magasinDeLyon() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ RegularisationDUneFactureTest::examiner() → TestCase::codeDuCourrier()
4. $this->assertThrows(fn () => app(FaireLAvoirDeRegularisationAction::class)->handle($this->proprietaireDe($lyon), $factureDeVilleurbanne), LogicException::class, Facture::REFUS_INTROUVABLE)
5. $this->assertThrows(fn () => app(EmettreLaFactureRectificativeAction::class)->handle(self::responsableDeTest($lyon), $factureDeVilleurbanne), LogicException::class, Facture::REFUS_INTROUVABLE)
6. $this->assertFalse(app(RegularisationDUneFacture::class)->estDesignee($factureDUneAutreSociete->fresh()))
7. $this->assertTrue(app(RegularisationDUneFacture::class)->estDesignee($factureDeVilleurbanne->fresh()))
8. $this->assertSame(0, Avoir::query()->withoutGlobalScopes()->count())
9. $this->assertSame(0, Facture::query()->withoutGlobalScopes()->whereNotNull('facture_rectifiee_id')->count())
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_avoir_ordinaire_ne_regularise_aucune_facture`

- **Ligne** : 1010
- **Sort** : adapter
- **Module** : 25
- **Clé** : à reprendre par le module 25
- **Données de départ** : préparation : setUp ; aides : `factureDuMagasinDeLyon()`, `responsableDeTest()` ; horloge : `$this->travelTo(self::aParis('2026-10-15 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(EnregistrerAvoirAction::class)` ; `->handle(self::responsableDeTest($magasin), $client, [['ligne_facture_id' => $facture->lignes()->sole()->id, 'quantite' => 1]], 'Retour')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ RegularisationDUneFactureTest::factureDuMagasinDeLyon() → RegularisationDUneFactureTest::magasinDeLyon() → TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => $retour->factureRegularisee(), LogicException::class, "L'avoir {$retour->numero} n'est pas un avoir de régularisation.")
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_facture_payee_en_entier_se_rectifie_sans_rien_de_du`

- **Ligne** : 1025
- **Sort** : adapter
- **Module** : 25
- **Clé** : à reprendre par le module 25
- **Données de départ** : préparation : setUp ; aides : `factureDUneSocieteCorrigee()` ; horloge : `$this->travelTo(self::aParis('2026-10-15 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(FacturePdfGenerator::class)` ; `app(VerificateurIntegrite::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (11) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ RegularisationDUneFactureTest::factureDUneSocieteCorrigee() → RegularisationDUneFactureTest::factureDuMagasinDeLyon() → RegularisationDUneFactureTest::magasinDeLyon() → TestCase::ouvrirUneSociete()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ RegularisationDUneFactureTest::factureDUneSocieteCorrigee() → RegularisationDUneFactureTest::corrigerLeSirenDeLaSociete() → RegularisationDUneFactureTest::examiner() → TestCase::codeDuCourrier()
3. $this->assertSame([[$rectificative->id, '600.00']], $this->imputationsDe($avoir))
4. $this->assertSame([StatutFacture::Payee, 0, StatutFacture::Payee, 0], [$facture->fresh()->statut, $facture->fresh()->resteDuEnCentimes(), $rectificative->fresh()->statut, $rectificative->fresh()->resteDuEnCentimes()])
5. $this->assertStringContainsString('Règlements', $html)
6. $this->assertStringContainsString($avoir->numero, $html)
7. $this->assertStringContainsString('600,00 €', $html)
8. $this->assertMatchesRegularExpression('/Restant dû à l\'émission.*?0,00 €/s', $html)
9. $this->assertSame([], app(VerificateurIntegrite::class)->verifier($magasin->fresh())->anomalies())
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_facture_payee_en_partie_laisse_son_reste_du_a_la_rectificative`

- **Ligne** : 1048
- **Sort** : adapter
- **Module** : 25
- **Clé** : à reprendre par le module 25
- **Données de départ** : préparation : setUp ; aides : `factureDUneSocieteCorrigee()` ; horloge : `$this->travelTo(self::aParis('2026-10-15 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ RegularisationDUneFactureTest::factureDUneSocieteCorrigee() → RegularisationDUneFactureTest::factureDuMagasinDeLyon() → RegularisationDUneFactureTest::magasinDeLyon() → TestCase::ouvrirUneSociete()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ RegularisationDUneFactureTest::factureDUneSocieteCorrigee() → RegularisationDUneFactureTest::corrigerLeSirenDeLaSociete() → RegularisationDUneFactureTest::examiner() → TestCase::codeDuCourrier()
3. $this->assertSame([[$facture->id, '400.00'], [$rectificative->id, '200.00']], $this->imputationsDe($avoir))
4. $this->assertSame([StatutFacture::Payee, StatutFacture::PartiellementPayee, 40000, 0], [$facture->fresh()->statut, $rectificative->fresh()->statut, $rectificative->fresh()->resteDuEnCentimes(), $client->fresh()->soldeCrediteurEnCentimes()])
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_contre_passation_d_un_paiement_de_la_facture_regularisee_rouvre_le_du_sur_la_rectificative`

- **Ligne** : 1069
- **Sort** : adapter
- **Module** : 25
- **Clé** : à reprendre par le module 25
- **Données de départ** : préparation : setUp ; aides : `factureDUneSocieteCorrigee()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-10-15 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ContrePasserPaiementAction::class)` ; `->handle($this->proprietaireDe($magasin), $cinqCents->fresh(), 'Chèque impayé')` ; `app(VerificateurIntegrite::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ RegularisationDUneFactureTest::factureDUneSocieteCorrigee() → RegularisationDUneFactureTest::factureDuMagasinDeLyon() → RegularisationDUneFactureTest::magasinDeLyon() → TestCase::ouvrirUneSociete()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ RegularisationDUneFactureTest::factureDUneSocieteCorrigee() → RegularisationDUneFactureTest::corrigerLeSirenDeLaSociete() → RegularisationDUneFactureTest::examiner() → TestCase::codeDuCourrier()
3. $this->assertSame([[$rectificative->id, '600.00'], [$rectificative->id, '-500.00'], [$facture->id, '500.00']], $this->imputationsDe($avoir))
4. $this->assertSame([$contrePassation->id, $contrePassation->id], array_slice(AvoirAllocation::query()->where('avoir_id', $avoir->id)->orderBy('id')->pluck('paiement_id')->map(fn (mixed $id): int => (int) $id)->all(), 1))
5. $this->assertSame([StatutFacture::Payee, 0, StatutFacture::PartiellementPayee, 50000, 0], [$facture->fresh()->statut, $facture->fresh()->resteDuEnCentimes(), $rectificative->fresh()->statut, $rectificative->fresh()->resteDuEnCentimes(), $avoir->fresh()->creditEnCentimes()])
6. $this->assertSame([$rectificative->id], Facture::query()->aEncaisser()->where('client_id', $client->id)->pluck('id')->all())
7. $this->assertSame([], app(VerificateurIntegrite::class)->verifier($magasin->fresh())->anomalies())
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_contre_passation_d_un_paiement_de_la_facture_regularisee_se_dit_dans_sa_fenetre_et_son_a_faire`

- **Ligne** : 1095
- **Sort** : adapter
- **Module** : 25
- **Clé** : à reprendre par le module 25
- **Données de départ** : préparation : setUp ; aides : `factureDUneSocieteCorrigee()`, `proprietaireDe()`, `responsableDeTest()` ; horloge : `$this->travelTo(self::aParis('2026-10-15 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(ListPaiements::class)` ; `->mountTableAction('contre_passer', $cinqCents)` ; `app(ContrePasserPaiementAction::class)` ; `->handle($proprietaire, $cinqCents->fresh(), 'Chèque impayé')` ; `app(CalculateurLigne::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ RegularisationDUneFactureTest::factureDUneSocieteCorrigee() → RegularisationDUneFactureTest::factureDuMagasinDeLyon() → RegularisationDUneFactureTest::magasinDeLyon() → TestCase::ouvrirUneSociete()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ RegularisationDUneFactureTest::factureDUneSocieteCorrigee() → RegularisationDUneFactureTest::corrigerLeSirenDeLaSociete() → RegularisationDUneFactureTest::examiner() → TestCase::codeDuCourrier()
3. ->assertSee("La facture {$facture->numero}, régularisée par l'avoir {$avoir->numero}, restera soldée : ce que ce paiement y réglait deviendra dû sur sa facture rectificative {$rectificative->numero}.")
4. ->assertDontSee('redeviendront dues')
5. $this->assertInstanceOf(ChoseAFaire::class, $aEncaisser)
6. $this->assertSame([UrgenceAFaire::Rouge, app(CalculateurLigne::class)->enEuros(50000).' restant dû, dont 1 dont un paiement a été contre-passé.', [(string) $rectificative->numero], ['Paiement contre-passé']], [$aEncaisser->urgence, $aEncaisser->precision, array_column($aEncaisser->lignes, 'libelle'), array_column($aEncaisser->lignes, 'badge')],)
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_fenetre_de_la_contre_passation_distingue_la_facture_regularisee_des_autres`

- **Ligne** : 1126
- **Sort** : adapter
- **Module** : 25
- **Clé** : à reprendre par le module 25
- **Données de départ** : préparation : setUp ; aides : `factureDuMagasinDeLyon()`, `facturer()`, `responsableDeTest()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-10-15 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(EnregistrerPaiementAction::class)` ; `->handle(self::responsableDeTest($magasin), $client, [ 'mode_paiement' => ModePaiement::Virement->value, 'montant' => '240.00', 'recu_le' => $magasin…` ; `Livewire::test(ListPaiements::class)` ; `->mountTableAction('contre_passer', $paiement)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ RegularisationDUneFactureTest::factureDuMagasinDeLyon() → RegularisationDUneFactureTest::magasinDeLyon() → TestCase::ouvrirUneSociete()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ RegularisationDUneFactureTest::corrigerLeSirenDeLaSociete() → RegularisationDUneFactureTest::examiner() → TestCase::codeDuCourrier()
3. ->assertSee('daté d\'aujourd\'hui, et les autres factures qu\'il réglait redeviendront dues.')
4. ->assertSee("La facture {$facture->numero}, régularisée par l'avoir {$avoir->numero}, restera soldée : ce que ce paiement y réglait deviendra dû sur sa facture rectificative {$rectificative->numero}.")
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_liste_des_factures_lit_avec_sa_page_si_chaque_facture_est_regularisee`

- **Ligne** : 1151
- **Sort** : adapter
- **Module** : 25
- **Clé** : à reprendre par le module 25
- **Données de départ** : préparation : setUp ; fabriques : `Client (professionnel)` ; aides : `magasinDeLyon()`, `responsableDeTest()`, `facturer()` ; horloge : `$this->travelTo(self::aParis('2026-10-15 10:00:00'))` ; `$this->travelTo(self::aParis('2026-12-01 10:00:00'))` ; `$this->travelTo(self::aParis('2027-02-01 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(ListFactures::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ RegularisationDUneFactureTest::magasinDeLyon() → TestCase::ouvrirUneSociete()
2. $liste->assertTableActionVisible('relancer', ValeurSimple::enTexte($id))
3. $this->assertSame([1, 1], [$pourDeux, $lectures()])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_contre_passation_du_seul_paiement_rouvre_toute_la_rectificative`

- **Ligne** : 1183
- **Sort** : adapter
- **Module** : 25
- **Clé** : à reprendre par le module 25
- **Données de départ** : préparation : setUp ; aides : `factureDUneSocieteCorrigee()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-10-15 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ContrePasserPaiementAction::class)` ; `->handle($this->proprietaireDe($magasin), $paiement->fresh(), 'Virement rejeté par la banque')` ; `app(VerificateurIntegrite::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ RegularisationDUneFactureTest::factureDUneSocieteCorrigee() → RegularisationDUneFactureTest::factureDuMagasinDeLyon() → RegularisationDUneFactureTest::magasinDeLyon() → TestCase::ouvrirUneSociete()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ RegularisationDUneFactureTest::factureDUneSocieteCorrigee() → RegularisationDUneFactureTest::corrigerLeSirenDeLaSociete() → RegularisationDUneFactureTest::examiner() → TestCase::codeDuCourrier()
3. $this->assertSame([[$facture->id, '400.00'], [$rectificative->id, '200.00'], [$rectificative->id, '-200.00'], [$facture->id, '200.00']], $this->imputationsDe($avoir))
4. $this->assertSame([StatutFacture::Payee, 0, StatutFacture::Emise, 60000], [$facture->fresh()->statut, $facture->fresh()->resteDuEnCentimes(), $rectificative->fresh()->statut, $rectificative->fresh()->resteDuEnCentimes()])
5. $this->assertSame([], app(VerificateurIntegrite::class)->verifier($magasin->fresh())->anomalies())
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_facture_regularisee_ne_se_relance_jamais_et_sa_rectificative_se_relance`

- **Ligne** : 1206
- **Sort** : adapter
- **Module** : 25
- **Clé** : à reprendre par le module 25
- **Données de départ** : préparation : setUp ; aides : `factureDuMagasinDeLyon()`, `facturer()`, `responsableDeTest()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-10-15 10:00:00'))` ; `$this->travelTo(self::aParis('2026-12-10 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(EnregistrerAvoirAction::class)` ; `->handle($responsable, $client, [['ligne_facture_id' => $facture->lignes()->sole()->id, 'quantite' => 1]], 'Retour')` ; `app(ContrePasserPaiementAction::class)` ; `->handle($this->proprietaireDe($magasin), $paiement->fresh(), 'Virement rejeté par la banque')` ; `$this->artisan('app:marquer-factures-en-retard')` ; `$this->artisan('app:relancer-factures-impayees')` ; `app(EnvoyerDocumentAction::class)` ; `Livewire::test(ViewFacture::class, ['record' => $facture->getRouteKey()])` ….
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (12) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ RegularisationDUneFactureTest::factureDuMagasinDeLyon() → RegularisationDUneFactureTest::magasinDeLyon() → TestCase::ouvrirUneSociete()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ RegularisationDUneFactureTest::corrigerLeSirenDeLaSociete() → RegularisationDUneFactureTest::examiner() → TestCase::codeDuCourrier()
3. $this->assertSame([[[$autre->id, '120.00']], 12000, 12000], [$this->imputationsDe($retour), $facture->fresh()->resteDuEnCentimes(), $rectificative->fresh()->resteDuEnCentimes()])
4. ->assertSuccessful()
5. ->assertSuccessful()
6. $this->assertSame([0, 1], [$facture->fresh()->relancesComptees()->count(), $rectificative->fresh()->relancesComptees()->count()])
7. $this->assertThrows(fn () => app(EnvoyerDocumentAction::class)->relancer($responsable, $facture->fresh(), (string) $client->email), LogicException::class, $refus)
8. ->assertActionHidden('relancer')
9. ->assertActionVisible('relancer')
10. $this->assertSame([0, 1], [$facture->fresh()->relancesComptees()->count(), $rectificative->fresh()->relancesComptees()->count()])
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
