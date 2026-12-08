# `tests/Feature/Charges/TvaDeLaPeriodeTest.php`

- **Sort du fichier** : adapter
- **Module** : 10 (7)
- **Objet** : Charges et TVA de la société.
- **Tests** : 7 ; **assertions** (développées dans les aides) : 63 ; sorts : adapter 6, garder 1

## `test_la_tva_de_la_periode_compte_les_charges_validees_et_estime_avec_celles_a_valider`

- **Ligne** : 60
- **Sort** : adapter
- **Module** : 10
- **Clé** : à reprendre par le module 10
- **Données de départ** : aides : `preparer()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (12) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TvaDeLaPeriodeTest::preparer() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TvaDeLaPeriodeTest::preparer() → TestCase::ouvrirUneSociete()
3. $this->assertNotNull($tva)
4. $this->assertSame(2400, $tva->collectee())
5. $this->assertSame(1000, $tva->deductibleDesAchats)
6. $this->assertSame(26000, $tva->deductibleDesChargesValidees)
7. $this->assertSame(7360, $tva->deductibleDesChargesAValider)
8. $this->assertSame(-24600, $tva->reelle())
9. $this->assertSame(-31960, $tva->estimee())
10. $this->assertSame(0, $this->tvaDuProprietaire($magasin->societe()->firstOrFail(), '2026-04')?->estimee())
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_autoliquidation_d_un_fournisseur_hors_de_france_est_sans_effet_sur_la_tva_a_payer`

- **Ligne** : 76
- **Sort** : adapter
- **Module** : 10
- **Clé** : à reprendre par le module 10
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `$this->deposer($proprietaire, $magasin->societe, SaisieDeCharge::duFormulaire(['type' => 'piliqi:abonnements_logiciels', 'fournisseur' => 'Logiciel L…` ; `app(ValiderUneChargeAction::class)` ; `->handle($proprietaire, $magasin->societe, $charge->uuid)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame([10000, 2000, 10000], [$charge->total_ht, $charge->total_tva, $charge->total_ttc])
3. $this->assertSame(2000, $tva?->autoliquideeValidee)
4. $this->assertSame(2000, $tva?->deductibleDesChargesValidees)
5. $this->assertSame(0, $tva?->reelle())
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_societe_en_franchise_n_a_pas_de_tva`

- **Ligne** : 93
- **Sort** : adapter
- **Module** : 10
- **Clé** : à reprendre par le module 10
- **Données de départ** : aides : `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertNull($this->tvaDuProprietaire($magasin->societe()->firstOrFail(), '2026-05'))
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_propositions_de_tva_deductible_et_de_mois`

- **Ligne** : 100
- **Sort** : garder
- **Module** : 10
- **Clé** : à reprendre par le module 10
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (16) :

~~~~~
1. $this->assertSame(1160, PropositionsDeTva::tvaDeductible(TypeDeCharge::Carburant, false, 1450))
2. $this->assertSame(1450, PropositionsDeTva::tvaDeductible(TypeDeCharge::Carburant, true, 1450))
3. $this->assertSame(0, PropositionsDeTva::tvaDeductible(TypeDeCharge::VehiculeDeTourisme, false, 4000))
4. $this->assertSame(0, PropositionsDeTva::tvaDeductible(TypeDeCharge::Hebergement, false, 4000))
5. $this->assertSame(0, PropositionsDeTva::tvaDeductible(TypeDeCharge::TransportDePersonnes, false, 4000))
6. $this->assertSame(0, PropositionsDeTva::tvaDeductible(TypeDeCharge::Cadeaux, false, 4000))
7. $this->assertSame(PropositionsDeTva::CADEAUX, PropositionsDeTva::raisonDeLaDeduction(TypeDeCharge::Cadeaux, false))
8. $this->assertSame(4000, PropositionsDeTva::tvaDeductible(TypeDeCharge::Loyer, false, 4000))
9. $this->assertNull(PropositionsDeTva::raisonDeLaDeduction(TypeDeCharge::Loyer, false))
10. $this->assertSame('2026-05', PropositionsDeTva::moisDeTva(NatureDeCharge::Biens, '2026-05-30', '2026-06-04'))
11. $this->assertSame('2026-06', PropositionsDeTva::moisDeTva(NatureDeCharge::Services, '2026-05-30', '2026-06-04'))
12. $this->assertSame('2026-05', PropositionsDeTva::moisDeTva(NatureDeCharge::Services, '2026-05-30', null))
13. $this->assertTrue(PropositionsDeTva::aConfirmerAuPaiement(NatureDeCharge::Services, null))
14. $this->assertFalse(PropositionsDeTva::aConfirmerAuPaiement(NatureDeCharge::Biens, null))
15. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
16. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_charge_de_services_prend_le_mois_de_son_paiement_et_le_carburant_80_pour_cent`

- **Ligne** : 119
- **Sort** : adapter
- **Module** : 10
- **Clé** : à reprendre par le module 10
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `$this->deposer($proprietaire, $magasin->societe, $this->saisie('piliqi:electricite', '310.00', champs: ['fournisseur' => 'EDF', 'numero_piece' => 'E-…` ; `$this->deposer($proprietaire, $magasin->societe, $this->saisie('piliqi:carburant', '72.50', champs: ['fournisseur' => 'Station', 'numero_piece' => 'T…` ; `$this->deposer($proprietaire, $magasin->societe, $this->saisie('piliqi:vehicule_tourisme', '300.00', champs: ['fournisseur' => 'Loueur', 'numero_piec…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame('2026-06', $electricite->mois_tva)
3. $this->assertSame('2026-05', $carburant->mois_tva)
4. $this->assertSame(1160, $carburant->total_tva_deductible)
5. $this->assertFalse($carburant->vehicule_utilitaire)
6. $this->assertSame(0, $tourisme->total_tva_deductible)
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_tableau_de_bord_montre_la_tva_reelle_et_son_estimation_pour_qui_voit_les_charges`

- **Ligne** : 137
- **Sort** : adapter
- **Module** : 10
- **Clé** : à reprendre par le module 10
- **Données de départ** : aides : `preparer()`, `administrateur()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-05-20 12:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `app(SeriesDesGraphiques::class)` ; `(new CalculDesSeries(app(PerimetreDesGraphiques::class)->deLaSociete($administrateur, $societe), new ReglagesDuTableauDeBord([$carte]), [$carte]))` ; `app(PerimetreDesGraphiques::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TvaDeLaPeriodeTest::preparer() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TvaDeLaPeriodeTest::preparer() → TestCase::ouvrirUneSociete()
3. $this->assertSame(['report' => true, 'periode' => 'mai 2026', 'a_payer' => 0, 'credit_a_reporter' => 24600, 'calcul' => 'TVA du mois -246,00 € − crédit reporté 0,00 € (non déclaré) = 246,00 € de crédit à reporter.', 'collectee' => 2400, 'deductible' => 27000, 'estimation' => -31960, 'avec_les_charges' => true, 'sans_celles_de_la_societe' => false, 'pastille' => ['texte' => 'estimation : crédit de TVA non déclaré', 'couleur' => 'warning'],], $duProprietaire['tva'])
4. $this->assertSame(['report' => false, 'periode' => null, 'a_payer' => -600, 'credit_a_reporter' => 0, 'calcul' => null, 'collectee' => 400, 'deductible' => 1000, 'estimation' => null, 'avec_les_charges' => false, 'sans_celles_de_la_societe' => false, 'pastille' => null], $delAdministrateur['tva'])
5. $this->assertSame(SeriesDesGraphiques::SANS_LES_CHARGES.' '.TextesDuCreditDeTva::SANS_LE_REPORT, $serie->note)
6. $this->assertSame(['TVA collectée', 'TVA déductible', 'TVA à payer'], array_column($serie->jeux, 'libelle'))
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_tva_du_tableau_de_bord_ne_compte_que_les_charges_des_magasins_qu_elle_compte`

- **Ligne** : 181
- **Sort** : adapter
- **Module** : 10
- **Clé** : à reprendre par le module 10
- **Données de départ** : aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `administrateur()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-05-20 12:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `$this->deposer($proprietaire, $societe, $this->saisie(champs: ['numero_piece' => 'P-1', 'magasin' => (string) $paris->uuid]))` ; `$this->deposer($proprietaire, $societe, $this->saisie('piliqi:honoraires', '100.00', champs: ['fournisseur' => 'Avocat', 'numero_piece' => 'H-1']))` ; `$this->deposer($proprietaire, $societe, $this->saisie('piliqi:fournitures', '50.00', champs: ['fournisseur' => 'Papeterie', 'numero_piece' => 'F-1', …` ; `app(SeriesDesGraphiques::class)` ; `(new CalculDesSeries(app(PerimetreDesGraphiques::class)->deLaSociete($administrateur, $societe), new ReglagesDuTableauDeBord([$carte]), [$carte]))` ; `app(PerimetreDesGraphiques::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame([-1000, true, true], [$delAdministrateur['estimation'], $delAdministrateur['avec_les_charges'], $delAdministrateur['sans_celles_de_la_societe']])
3. $this->assertSame([-27000, false], [$duProprietaire['estimation'], $duProprietaire['sans_celles_de_la_societe']])
4. $this->assertStringContainsString(SeriesDesGraphiques::SANS_LES_CHARGES_DE_LA_SOCIETE, (string) $serie->note)
5. $this->assertStringContainsString('1 magasin n\'est pas compté', (string) $serie->note)
6. $this->assertSame(-1000, end($estimation))
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
