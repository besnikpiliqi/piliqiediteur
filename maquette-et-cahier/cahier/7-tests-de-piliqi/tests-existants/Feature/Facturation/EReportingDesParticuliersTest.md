# `tests/Feature/Facturation/EReportingDesParticuliersTest.php`

- **Sort du fichier** : adapter
- **Module** : 9 (36)
- **Objet** : Facture électronique et e-reporting.
- **Tests** : 36 ; **assertions** (développées dans les aides) : 158 ; sorts : adapter 36

## `test_une_journee_donne_une_ligne_par_categorie_et_par_taux`

- **Ligne** : 154
- **Sort** : adapter
- **Module** : 9
- **Clé** : à reprendre par le module 9
- **Données de départ** : préparation : setUp ; fabriques : `Magasin` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertSame([['categorie' => CategorieEReporting::LivraisonsDeBiens, 'taux' => 2000, 'ht' => 8333, 'tva' => 1667, 'motif' => null], ['categorie' => CategorieEReporting::LivraisonsDeBiens, 'taux' => 550, 'ht' => 1000, 'tva' => 55, 'motif' => null], ['categorie' => CategorieEReporting::PrestationsDeServices, 'taux' => 2000, 'ht' => 5000, 'tva' => 1000, 'motif' => null],], $apercu->transactions)
2. $this->assertSame('2026-10-05', $apercu->journee)
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_apercu_egale_le_net_de_la_cloture`

- **Ligne** : 174
- **Sort** : adapter
- **Module** : 9
- **Clé** : à reprendre par le module 9
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client` ; aides : `produit()` ; horloge : `$this->travelTo(self::aParis('2026-10-05 09:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(EReportingDesParticuliers::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertSame([CategorieEReporting::LivraisonsDeBiens, 2000, 12499, 2501], self::totaux($apercu)[0])
2. $this->assertSame([18499, 3556], [$apercu->totalHt(), $apercu->totalTva()])
3. $this->assertSame(['184.99', '35.56'], [$cloture->total_ht, $cloture->total_tva])
4. $this->assertTrue(app(EReportingDesParticuliers::class)->egaleLeNetDe($apercu, $cloture))
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_avoir_du_jour_se_deduit_de_sa_categorie_et_de_son_taux`

- **Ligne** : 195
- **Sort** : adapter
- **Module** : 9
- **Clé** : à reprendre par le module 9
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client` ; aides : `produit()` ; horloge : `$this->travelTo(self::aParis('2026-10-05 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(EnregistrerAvoirAction::class)` ; `->handle(self::auteur(), $client, [['ligne_facture_id' => $vente->lignes->firstWhere('produit_id', $ecran->id)->id, 'quantite' => 1]], 'Retour')` ; `$this->cloturer('2026-10-05')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->assertSame([[CategorieEReporting::LivraisonsDeBiens, 2000, 5000, 1000], [CategorieEReporting::LivraisonsDeBiens, 550, 1000, 55],], self::totaux($apercu))
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_journee_qui_n_a_que_des_avoirs_donne_des_montants_negatifs`

- **Ligne** : 211
- **Sort** : adapter
- **Module** : 9
- **Clé** : à reprendre par le module 9
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client` ; aides : `produit()` ; horloge : `$this->travelTo(self::aParis('2026-10-05 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-06 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->cloturer('2026-10-05')` ; `app(EnregistrerAvoirAction::class)` ; `->handle(self::auteur(), $client, [['ligne_facture_id' => $vente->lignes->sole()->id, 'quantite' => 1]], 'Retour')` ; `$this->cloturer('2026-10-06')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertSame([[CategorieEReporting::LivraisonsDeBiens, 2000, -5000, -1000]], self::totaux($apercu))
2. $this->assertTrue($apercu->aDeclarer())
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_facture_a_un_professionnel_n_entre_jamais_dans_l_apercu`

- **Ligne** : 231
- **Sort** : adapter
- **Module** : 9
- **Clé** : à reprendre par le module 9
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client (professionnel)`, `Client` ; aides : `produit()` ; horloge : `$this->travelTo(self::aParis('2026-10-05 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettre($professionnel, [$this->reparation(60)])` ; `app(EnregistrerAvoirAction::class)` ; `->handle(self::auteur(), $professionnel, [['ligne_facture_id' => $facture->lignes->sole()->id, 'quantite' => 1]], 'Retour')` ; `$this->cloturer('2026-10-05')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertSame([[CategorieEReporting::LivraisonsDeBiens, 2000, 1000, 200]], self::totaux($apercu))
2. $this->assertSame([], $apercu->encaissementsDeServices)
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_journee_sans_operation_n_a_rien_a_declarer`

- **Ligne** : 251
- **Sort** : adapter
- **Module** : 9
- **Clé** : à reprendre par le module 9
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client` ; aides : `produit()` ; horloge : `$this->travelTo(self::aParis('2026-10-05 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-06 19:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->cloturer('2026-10-05')` ; `$this->cloturer('2026-10-06')` ; `app(EReportingDesParticuliers::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($this->apercu($aZero)->aDeclarer())
2. $this->assertSame([], $this->apercu($aZero)->transactions)
3. $this->assertSame([$avecVente->id], app(EReportingDesParticuliers::class)->journeesADeclarer($this->magasin)->pluck('id')->all())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_vente_sans_tva_francaise_se_range_dans_les_operations_non_soumises_au_taux_zero`

- **Ligne** : 273
- **Sort** : adapter
- **Module** : 9
- **Clé** : à reprendre par le module 9
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client` ; aides : `produit()` ; horloge : `$this->travelTo(self::aParis('2026-10-05 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettre(Client::factory()->create(), [['produit_id' => $ecran->id, 'quantite' => 1]], [ 'nature_operation' => NatureOperation::ExportHorsUe, '…` ; `$this->emettre(Client::factory()->create(), [['produit_id' => $ecran->id, 'quantite' => 1]], [ 'nature_operation' => NatureOperation::LivraisonDom, '…` ; `$this->cloturer('2026-10-05')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->assertSame([['categorie' => CategorieEReporting::NonSoumisesALaTvaEnFrance, 'taux' => 0, 'ht' => 1000, 'tva' => 0, 'motif' => 'Export hors UE expédié par le magasin'], ['categorie' => CategorieEReporting::NonSoumisesALaTvaEnFrance, 'taux' => 0, 'ht' => 1000, 'tva' => 0, 'motif' => NatureOperation::LivraisonDom->getLabel()],], $apercu->transactions)
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_vente_en_franchise_en_base_se_range_par_la_nature_de_sa_ligne`

- **Ligne** : 298
- **Sort** : adapter
- **Module** : 9
- **Clé** : à reprendre par le module 9
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client` ; aides : `produit()` ; horloge : `$this->travelTo(self::aParis('2026-10-05 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->reglerLaSociete($this->magasin, ['regime_tva' => RegimeTva::FranchiseEnBase])` ; `$this->cloturer('2026-10-05')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->assertSame([['categorie' => CategorieEReporting::LivraisonsDeBiens, 'taux' => 0, 'ht' => 1200, 'tva' => 0, 'motif' => 'Franchise en base de TVA (art. 293 B du CGI)'], ['categorie' => CategorieEReporting::PrestationsDeServices, 'taux' => 0, 'ht' => 3000, 'tva' => 0, 'motif' => 'Franchise en base de TVA (art. 293 B du CGI)'],], $apercu->transactions)
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_vente_en_france_a_zero_pour_cent_se_range_par_la_nature_de_sa_ligne`

- **Ligne** : 319
- **Sort** : adapter
- **Module** : 9
- **Clé** : à reprendre par le module 9
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client` ; aides : `produit()` ; horloge : `$this->travelTo(self::aParis('2026-10-05 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->cloturer('2026-10-05')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertSame([['categorie' => CategorieEReporting::LivraisonsDeBiens, 'taux' => 0, 'ht' => 1000, 'tva' => 0, 'motif' => 'Vente en France à 0 %'], ['categorie' => CategorieEReporting::PrestationsDeServices, 'taux' => 0, 'ht' => 2500, 'tva' => 0, 'motif' => 'Vente en France à 0 %'],], $apercu->transactions)
2. $this->assertSame([], $apercu->encaissementsDeServices)
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_encaissement_d_un_service_est_ventile_par_taux`

- **Ligne** : 339
- **Sort** : adapter
- **Module** : 9
- **Clé** : à reprendre par le module 9
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client` ; aides : `produit()` ; horloge : `$this->travelTo(self::aParis('2026-10-05 10:00:00'))` ; comptes : `$this->actingAs(self::auteur())`.
- **Geste** : `$this->cloturer('2026-10-05')` ; `Livewire::test(ViewClotureCaisse::class, ['record' => $cloture->getRouteKey()])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertSame([['date' => '2026-10-05', 'taux' => 2000, 'montant' => 6000], ['date' => '2026-10-05', 'taux' => 1000, 'montant' => 3000],], $apercu->encaissementsDeServices)
2. ->assertSeeInOrder(['Encaissements des prestations de services', e(EReportingDesParticuliers::MENTION_ENCAISSEMENTS), '05/10/2026', '20 %', '60,00 €', '05/10/2026', '10 %', '30,00 €'], false)
3. $this->assertSame('Encaissements des prestations de services payées par des particuliers, déclarés par jour et par taux de TVA. Un crédit d\'avoir compte à la date où il est utilisé, sauf la part qui annule les lignes que son avoir corrige sur ce ticket ; l\'avoir d\'une prestation déjà encaissée se déduit à la date où son crédit règle une autre vente.', EReportingDesParticuliers::MENTION_ENCAISSEMENTS)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_service_regle_par_un_credit_d_avoir_compte_parmi_les_encaissements_a_la_date_de_son_utilisation`

- **Ligne** : 367
- **Sort** : adapter
- **Module** : 9
- **Clé** : à reprendre par le module 9
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client` ; aides : `produit()` ; horloge : `$this->travelTo(self::aParis('2026-10-05 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-06 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettre($client, [$this->reparation(80)])` ; `$this->cloturer('2026-10-05')` ; `app(EnregistrerAvoirAction::class)` ; `->handle(self::auteur(), $client, [['ligne_facture_id' => $ecran->lignes->sole()->id, 'quantite' => 1]], 'Retour')` ; `$this->cloturer('2026-10-06')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertSame([], $this->apercu($duCinq)->encaissementsDeServices)
2. $this->assertSame([['date' => '2026-10-06', 'taux' => 2000, 'montant' => 5000]], $this->apercu($duSix)->encaissementsDeServices)
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_avoir_d_une_prestation_deja_encaissee_se_deduit_a_l_utilisation_de_son_credit`

- **Ligne** : 391
- **Sort** : adapter
- **Module** : 9
- **Clé** : à reprendre par le module 9
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client` ; horloge : `$this->travelTo(self::aParis('2026-11-03 10:00:00'))` ; `$this->travelTo(self::aParis('2026-11-05 10:00:00'))` ; `$this->travelTo(self::aParis('2026-11-10 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->cloturer('2026-11-03')` ; `$this->cloturer('2026-11-04')` ; `app(EnregistrerAvoirAction::class)` ; `->handle(self::auteur(), $client, [['ligne_facture_id' => $payee->lignes->sole()->id, 'quantite' => 1]], 'Annulée')` ; `$this->cloturer('2026-11-05')` ; `$this->cloturer($journee)` ; `$this->cloturer('2026-11-10')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertSame(StatutFacture::Payee, $reglee->fresh()->statut)
2. $this->assertSame([['date' => '2026-11-03', 'taux' => 2000, 'montant' => 12000]], $this->apercu($duTrois)->encaissementsDeServices)
3. $this->assertSame([], $this->apercu($duCinq)->encaissementsDeServices)
4. $this->assertSame([], $this->apercu($duDix)->encaissementsDeServices)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_credit_jamais_utilise_d_une_prestation_annulee_ne_deduit_rien`

- **Ligne** : 421
- **Sort** : adapter
- **Module** : 9
- **Clé** : à reprendre par le module 9
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client` ; horloge : `$this->travelTo(self::aParis('2026-11-03 10:00:00'))` ; `$this->travelTo(self::aParis('2026-11-05 10:00:00'))` ; `$this->travelTo(self::aParis('2026-11-10 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->cloturer('2026-11-03')` ; `$this->cloturer('2026-11-04')` ; `app(EnregistrerAvoirAction::class)` ; `->handle(self::auteur(), $client, [['ligne_facture_id' => $payee->lignes->sole()->id, 'quantite' => 1]], 'Annulée')` ; `$this->cloturer('2026-11-05')` ; `$this->cloturer($journee)` ; `$this->cloturer('2026-11-10')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertSame([['date' => '2026-11-03', 'taux' => 2000, 'montant' => 12000]], $this->apercu($duTrois)->encaissementsDeServices)
2. $this->assertSame([], $this->apercu($duCinq)->encaissementsDeServices)
3. $this->assertSame([['date' => '2026-11-10', 'taux' => 2000, 'montant' => 12000]], $this->apercu($duDix)->encaissementsDeServices)
4. $this->assertSame(12000, $client->fresh()->soldeCrediteurEnCentimes())
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_ticket_mixte_paye_en_une_fois_ne_declare_que_la_part_du_service`

- **Ligne** : 451
- **Sort** : adapter
- **Module** : 9
- **Clé** : à reprendre par le module 9
- **Données de départ** : préparation : setUp ; fabriques : `Magasin` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->assertSame([['date' => '2026-10-05', 'taux' => 2000, 'montant' => 6000]], $apercu->encaissementsDeServices)
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_credit_d_un_avoir_impute_sur_le_ticket_qu_il_corrige_n_est_pas_un_encaissement`

- **Ligne** : 466
- **Sort** : adapter
- **Module** : 9
- **Clé** : à reprendre par le module 9
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client` ; horloge : `$this->travelTo(self::aParis('2026-10-05 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-06 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettre($client, [$this->reparation(60)])` ; `$this->cloturer('2026-10-05')` ; `app(EnregistrerAvoirAction::class)` ; `->handle(self::auteur(), $client, [['ligne_facture_id' => $reparation->lignes->sole()->id, 'quantite' => 1]], 'Annulée')` ; `$this->cloturer('2026-10-06')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertSame([[CategorieEReporting::PrestationsDeServices, 2000, -5000, -1000]], self::totaux($apercu))
2. $this->assertSame([], $apercu->encaissementsDeServices)
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_credit_d_un_avoir_sur_deux_tickets_ne_retire_des_encaissements_que_ce_qu_il_corrige_du_ticket_regle`

- **Ligne** : 487
- **Sort** : adapter
- **Module** : 9
- **Clé** : à reprendre par le module 9
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client` ; aides : `produit()` ; horloge : `$this->travelTo(self::aParis('2026-10-05 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-06 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettre($client, [[...$this->reparation(10), 'quantite' => 6]])` ; `$this->cloturer('2026-10-05')` ; `app(EnregistrerAvoirAction::class)` ; `->handle(self::auteur(), $client, [ ['ligne_facture_id' => $ecran->lignes->sole()->id, 'quantite' => 1], ['ligne_facture_id' => $heures->lignes->sole…` ; `$this->cloturer('2026-10-06')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertSame([['date' => '2026-10-06', 'taux' => 2000, 'montant' => 5000]], $apercu->encaissementsDeServices)
2. $this->assertSame(StatutFacture::Payee, $heures->fresh()->statut)
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_credit_reimpute_apres_une_contre_passation_compte_au_dela_de_ce_qu_il_corrige`

- **Ligne** : 514
- **Sort** : adapter
- **Module** : 9
- **Clé** : à reprendre par le module 9
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client` ; aides : `produit()` ; horloge : `$this->travelTo(self::aParis('2026-10-05 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-06 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-07 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->cloturer('2026-10-05')` ; `app(EnregistrerAvoirAction::class)` ; `->handle(self::auteur(), $client, [ ['ligne_facture_id' => $ecran->lignes->sole()->id, 'quantite' => 1], ['ligne_facture_id' => $reparations->lignes-…` ; `$this->cloturer('2026-10-06')` ; `app(ContrePasserPaiementAction::class)` ; `->handle(self::auteur(), $reparations->allocationsPaiement()->sole()->paiement, 'Carte refusée')` ; `$this->cloturer('2026-10-07')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertSame([], $this->apercu($duSix)->encaissementsDeServices)
2. $this->assertSame([['date' => '2026-10-07', 'taux' => 2000, 'montant' => -8000]], $this->apercu($duSept)->encaissementsDeServices)
3. $this->assertSame(2000, $reparations->fresh()->resteDuEnCentimes())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_reglement_partiel_d_un_ticket_mixte_se_repartit_au_prorata`

- **Ligne** : 545
- **Sort** : adapter
- **Module** : 9
- **Clé** : à reprendre par le module 9
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client` ; aides : `produit()` ; horloge : `$this->travelTo(self::aParis('2026-10-05 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettre(Client::factory()->create(), [['produit_id' => $this->produit(10.55, 5.5)->id, 'quantite' => 1], $this->reparation(60)])` ; `$this->cloturer('2026-10-05')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->assertSame([['date' => '2026-10-05', 'taux' => 2000, 'montant' => 2551]], $apercu->encaissementsDeServices)
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_acompte_se_repartit_entre_les_taux_de_services_au_prorata`

- **Ligne** : 563
- **Sort** : adapter
- **Module** : 9
- **Clé** : à reprendre par le module 9
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client` ; horloge : `$this->travelTo(self::aParis('2026-10-05 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-06 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettre($client, [$this->reparation(120), $this->reparation(40, 10)])` ; `$this->cloturer('2026-10-05')` ; `$this->cloturer('2026-10-06')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertSame([['date' => '2026-10-05', 'taux' => 2000, 'montant' => 3750], ['date' => '2026-10-05', 'taux' => 1000, 'montant' => 1250],], $this->apercu($duCinq)->encaissementsDeServices)
2. $this->assertSame([['date' => '2026-10-06', 'taux' => 2000, 'montant' => 3752], ['date' => '2026-10-06', 'taux' => 1000, 'montant' => 1250],], $this->apercu($duSix)->encaissementsDeServices)
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_des_paiements_successifs_se_repartissent_sur_l_encaisse_cumule`

- **Ligne** : 596
- **Sort** : adapter
- **Module** : 9
- **Clé** : à reprendre par le module 9
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client` ; horloge : `$this->travelTo(self::aParis('2026-10-05 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-06 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-07 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettre(Client::factory()->create(), [$this->reparation(51), $this->reparation(49.01, 10)])` ; `$this->cloturer('2026-10-05')` ; `$this->cloturer('2026-10-06')` ; `$this->cloturer('2026-10-07')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertSame([['date' => '2026-10-05', 'taux' => 2000, 'montant' => 1530], ['date' => '2026-10-05', 'taux' => 1000, 'montant' => 1470]], $this->apercu($duCinq)->encaissementsDeServices)
2. $this->assertSame([['date' => '2026-10-06', 'taux' => 2000, 'montant' => 3569], ['date' => '2026-10-06', 'taux' => 1000, 'montant' => 3431]], $this->apercu($duSix)->encaissementsDeServices)
3. $this->assertSame([['date' => '2026-10-07', 'taux' => 2000, 'montant' => 1]], $this->apercu($duSept)->encaissementsDeServices)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_acompte_se_repartit_sur_le_ttc_restant_apres_un_avoir`

- **Ligne** : 622
- **Sort** : adapter
- **Module** : 9
- **Clé** : à reprendre par le module 9
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client` ; horloge : `$this->travelTo(self::aParis('2026-10-05 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-06 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-07 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettre($client, [$this->reparation(120), $this->reparation(40, 10)])` ; `$this->cloturer('2026-10-05')` ; `app(EnregistrerAvoirAction::class)` ; `->handle(self::auteur(), $client, [['ligne_facture_id' => $ticket->lignes->firstWhere('taux_tva', '10.00')->id, 'quantite' => 1]], 'Cours annulé')` ; `$this->cloturer('2026-10-06')` ; `$this->cloturer('2026-10-07')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertSame([], $this->apercu($duSix)->encaissementsDeServices)
2. $this->assertSame([['date' => '2026-10-07', 'taux' => 2000, 'montant' => 5000]], $this->apercu($duSept)->encaissementsDeServices)
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_credit_d_avoir_utilise_se_repartit_comme_un_paiement`

- **Ligne** : 647
- **Sort** : adapter
- **Module** : 9
- **Clé** : à reprendre par le module 9
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client` ; aides : `produit()` ; horloge : `$this->travelTo(self::aParis('2026-10-05 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-06 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettre($client, [$this->reparation(120), $this->reparation(40, 10)])` ; `$this->cloturer('2026-10-05')` ; `app(EnregistrerAvoirAction::class)` ; `->handle(self::auteur(), $client, [['ligne_facture_id' => $ecran->lignes->sole()->id, 'quantite' => 1]], 'Retour')` ; `$this->cloturer('2026-10-06')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->assertSame([['date' => '2026-10-06', 'taux' => 2000, 'montant' => 3750], ['date' => '2026-10-06', 'taux' => 1000, 'montant' => 1250],], $this->apercu($duSix)->encaissementsDeServices)
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_contre_passation_d_un_acompte_reparti_se_deduit_des_memes_parts`

- **Ligne** : 670
- **Sort** : adapter
- **Module** : 9
- **Clé** : à reprendre par le module 9
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client` ; horloge : `$this->travelTo(self::aParis('2026-10-05 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-06 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettre(Client::factory()->create(), [$this->reparation(120), $this->reparation(40, 10)])` ; `$this->cloturer('2026-10-05')` ; `app(ContrePasserPaiementAction::class)` ; `->handle(self::auteur(), $acompte, 'Carte refusée')` ; `$this->cloturer('2026-10-06')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->assertSame([['date' => '2026-10-06', 'taux' => 2000, 'montant' => -3750], ['date' => '2026-10-06', 'taux' => 1000, 'montant' => -1250],], $this->apercu($duSix)->encaissementsDeServices)
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_societe_qui_a_opte_pour_les_debits_ne_declare_aucun_encaissement_de_services`

- **Ligne** : 691
- **Sort** : adapter
- **Module** : 9
- **Clé** : à reprendre par le module 9
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client` ; horloge : `$this->travelTo(self::aParis('2026-10-05 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->reglerLaSociete($this->magasin, ['option_debits_tva' => true])` ; `$this->cloturer('2026-10-05')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertSame([[CategorieEReporting::PrestationsDeServices, 2000, 5000, 1000]], self::totaux($apercu))
2. $this->assertSame([], $apercu->encaissementsDeServices)
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_apercu_d_une_journee_passee_ne_change_pas_quand_la_societe_prend_l_option_pour_les_debits`

- **Ligne** : 713
- **Sort** : adapter
- **Module** : 9
- **Clé** : à reprendre par le module 9
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client` ; horloge : `$this->travelTo(self::aParis('2026-10-05 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-06 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettre($client, [$this->reparation(40)])` ; `$this->cloturer('2026-10-05')` ; `$this->reglerLaSociete($this->magasin, ['option_debits_tva' => true])` ; `$this->cloturer('2026-10-06')` ; `app(EReportingDesParticuliers::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertSame([['date' => '2026-10-05', 'taux' => 2000, 'montant' => 6000]], $this->apercu($duCinq)->encaissementsDeServices)
2. $this->assertSame([['date' => '2026-10-05', 'taux' => 2000, 'montant' => 6000]], $this->apercu($duCinq->fresh())->encaissementsDeServices)
3. $this->assertSame([['date' => '2026-10-06', 'taux' => 2000, 'montant' => 4000]], $this->apercu($duSix)->encaissementsDeServices)
4. $this->assertSame([$duCinq->id, $duSix->id], app(EReportingDesParticuliers::class)->journeesADeclarer($this->magasin->fresh())->orderBy('id')->pluck('id')->all())
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_apercu_d_une_journee_passee_ne_change_pas_quand_la_societe_quitte_l_option_pour_les_debits`

- **Ligne** : 742
- **Sort** : adapter
- **Module** : 9
- **Clé** : à reprendre par le module 9
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client` ; horloge : `$this->travelTo(self::aParis('2026-10-05 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-06 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->reglerLaSociete($this->magasin, ['option_debits_tva' => true])` ; `$this->emettre($client, [$this->reparation(40)])` ; `$this->cloturer('2026-10-05')` ; `$this->reglerLaSociete($this->magasin, ['option_debits_tva' => false])` ; `$this->cloturer('2026-10-06')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertSame([], $this->apercu($duCinq)->encaissementsDeServices)
2. $this->assertSame([], $this->apercu($duCinq->fresh())->encaissementsDeServices)
3. $this->assertSame([['date' => '2026-10-06', 'taux' => 2000, 'montant' => 3000]], $this->apercu($duSix)->encaissementsDeServices)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_avoir_d_un_bien_impute_sur_son_ticket_reporte_l_encaisse_sur_le_service`

- **Ligne** : 772
- **Sort** : adapter
- **Module** : 9
- **Clé** : à reprendre par le module 9
- **Données de départ** : préparation : setUp ; fabriques : `Magasin` ; horloge : `$this->travelTo(self::aParis('2026-10-06 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(EnregistrerAvoirAction::class)` ; `->handle(self::auteur(), $ticket->client, [['ligne_facture_id' => $ticket->lignes->firstWhere('produit_id', '!=', null)->id, 'quantite' => 1]], 'Reto…` ; `$this->cloturer('2026-10-06')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertSame([['date' => '2026-10-05', 'taux' => 2000, 'montant' => intdiv($centimesRecus * 60, 100)]], $this->apercu($this->cloturer('2026-10-05'))->encaissementsDeServices) ⟵ EReportingDesParticuliersTest::ticketMixtePayeEnPartieLeCinq()
2. $this->assertSame(3000, $ticket->fresh()->resteDuEnCentimes())
3. $this->assertSame([['date' => '2026-10-06', 'taux' => 2000, 'montant' => 1200]], $this->apercu($duSix)->encaissementsDeServices)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_avoir_d_un_service_impute_sur_son_ticket_deduit_sa_part_encaissee`

- **Ligne** : 791
- **Sort** : adapter
- **Module** : 9
- **Clé** : à reprendre par le module 9
- **Données de départ** : préparation : setUp ; fabriques : `Magasin` ; horloge : `$this->travelTo(self::aParis('2026-10-06 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(EnregistrerAvoirAction::class)` ; `->handle(self::auteur(), $ticket->client, [['ligne_facture_id' => $ticket->lignes->firstWhere('service_id', '!=', null)->id, 'quantite' => 1]], 'Annu…` ; `$this->cloturer('2026-10-06')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertSame([['date' => '2026-10-05', 'taux' => 2000, 'montant' => intdiv($centimesRecus * 60, 100)]], $this->apercu($this->cloturer('2026-10-05'))->encaissementsDeServices) ⟵ EReportingDesParticuliersTest::ticketMixtePayeEnPartieLeCinq()
2. $this->assertSame([1000, 0], [$ticket->fresh()->resteDuEnCentimes(), $ticket->client->fresh()->soldeCrediteurEnCentimes()])
3. $this->assertSame([['date' => '2026-10-06', 'taux' => 2000, 'montant' => -1800]], $this->apercu($duSix)->encaissementsDeServices)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_seule_la_part_du_credit_absorbee_par_son_ticket_se_deduit_le_jour_de_l_avoir`

- **Ligne** : 812
- **Sort** : adapter
- **Module** : 9
- **Clé** : à reprendre par le module 9
- **Données de départ** : préparation : setUp ; fabriques : `Magasin` ; horloge : `$this->travelTo(self::aParis('2026-10-06 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-07 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(EnregistrerAvoirAction::class)` ; `->handle(self::auteur(), $ticket->client, [['ligne_facture_id' => $ticket->lignes->firstWhere('service_id', '!=', null)->id, 'quantite' => 1]], 'Annu…` ; `$this->cloturer('2026-10-06')` ; `$this->emettre($ticket->client, [$this->reparation(10)])` ; `$this->cloturer('2026-10-07')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertSame([['date' => '2026-10-05', 'taux' => 2000, 'montant' => intdiv($centimesRecus * 60, 100)]], $this->apercu($this->cloturer('2026-10-05'))->encaissementsDeServices) ⟵ EReportingDesParticuliersTest::ticketMixtePayeEnPartieLeCinq()
2. $this->assertSame([0, 1000], [$ticket->fresh()->resteDuEnCentimes(), $ticket->client->fresh()->soldeCrediteurEnCentimes()])
3. $this->assertSame(StatutFacture::Payee, $autre->fresh()->statut)
4. $this->assertSame([['date' => '2026-10-06', 'taux' => 2000, 'montant' => -2000]], $this->apercu($duSix)->encaissementsDeServices)
5. $this->assertSame([], $this->apercu($duSept)->encaissementsDeServices)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_contre_passation_d_un_paiement_de_service_se_deduit_a_sa_date`

- **Ligne** : 834
- **Sort** : adapter
- **Module** : 9
- **Clé** : à reprendre par le module 9
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client` ; horloge : `$this->travelTo(self::aParis('2026-10-05 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-06 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->cloturer('2026-10-05')` ; `app(ContrePasserPaiementAction::class)` ; `->handle(self::auteur(), $ticket->allocationsPaiement()->sole()->paiement, 'Carte refusée')` ; `$this->cloturer('2026-10-06')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertSame([['date' => '2026-10-05', 'taux' => 2000, 'montant' => 6000]], $this->apercu($duCinq)->encaissementsDeServices)
2. $this->assertSame([['date' => '2026-10-06', 'taux' => 2000, 'montant' => -6000]], $this->apercu($duSix)->encaissementsDeServices)
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_contre_passation_du_reglement_d_un_ticket_mixte_solde_en_une_fois_rend_la_part_du_service`

- **Ligne** : 853
- **Sort** : adapter
- **Module** : 9
- **Clé** : à reprendre par le module 9
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client` ; aides : `produit()` ; horloge : `$this->travelTo(self::aParis('2026-10-05 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-06 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->cloturer('2026-10-05')` ; `app(ContrePasserPaiementAction::class)` ; `->handle(self::auteur(), $ticket->allocationsPaiement()->sole()->paiement, 'Carte refusée')` ; `$this->cloturer('2026-10-06')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->assertSame([['date' => '2026-10-06', 'taux' => 2000, 'montant' => -6000]], $apercu->encaissementsDeServices)
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_ticket_mixte_solde_en_un_seul_reglement_apres_son_emission_declare_la_part_du_service`

- **Ligne** : 871
- **Sort** : adapter
- **Module** : 9
- **Clé** : à reprendre par le module 9
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client` ; aides : `produit()` ; horloge : `$this->travelTo(self::aParis('2026-10-05 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-06 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettre(Client::factory()->create(), [['produit_id' => $this->produit(10.55, 5.5)->id, 'quantite' => 1], $this->reparation(60)])` ; `$this->cloturer('2026-10-05')` ; `$this->cloturer('2026-10-06')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->assertSame([['date' => '2026-10-06', 'taux' => 2000, 'montant' => 6000]], $apercu->encaissementsDeServices)
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_journee_dont_seul_l_avoir_d_un_professionnel_regle_une_prestation_d_un_particulier_est_a_declarer`

- **Ligne** : 891
- **Sort** : adapter
- **Module** : 9
- **Clé** : à reprendre par le module 9
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client` ; aides : `produit()` ; horloge : `$this->travelTo(self::aParis('2026-10-05 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-06 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-07 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettre($client, [$this->reparation(60)])` ; `$this->cloturer('2026-10-05')` ; `$this->emettre($client->fresh(), [['produit_id' => $this->produit(40)->id, 'quantite' => 1]])` ; `$this->cloturer('2026-10-06')` ; `app(EnregistrerAvoirAction::class)` ; `->handle(self::auteur(), $client->fresh(), [['ligne_facture_id' => $facture->lignes->sole()->id, 'quantite' => 1]], 'Retour')` ; `$this->cloturer('2026-10-07')` ; `app(EReportingDesParticuliers::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertSame([['date' => '2026-10-07', 'taux' => 2000, 'montant' => 4000]], $this->apercu($duSept)->encaissementsDeServices)
2. $this->assertSame([$duCinq->id, $duSept->id], app(EReportingDesParticuliers::class)->journeesADeclarer($this->magasin)->orderBy('date_cloture')->pluck('id')->all())
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_journee_dont_le_paiement_d_une_prestation_est_contre_passe_le_jour_meme_n_est_pas_a_declarer`

- **Ligne** : 916
- **Sort** : adapter
- **Module** : 9
- **Clé** : à reprendre par le module 9
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client` ; horloge : `$this->travelTo(self::aParis('2026-10-05 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-06 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettre(Client::factory()->create(), [$this->reparation(60)])` ; `$this->cloturer('2026-10-05')` ; `app(ContrePasserPaiementAction::class)` ; `->handle(self::auteur(), $paiement, 'Saisie en double')` ; `$this->cloturer('2026-10-06')` ; `app(EReportingDesParticuliers::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($this->apercu($duSix)->aDeclarer())
2. $this->assertSame([$duCinq->id], app(EReportingDesParticuliers::class)->journeesADeclarer($this->magasin)->pluck('id')->all())
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_journee_qui_n_encaisse_qu_un_service_est_a_declarer_mais_pas_celle_qui_n_encaisse_qu_un_bien`

- **Ligne** : 937
- **Sort** : adapter
- **Module** : 9
- **Clé** : à reprendre par le module 9
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client` ; aides : `produit()` ; horloge : `$this->travelTo(self::aParis('2026-10-05 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-06 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-07 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettre($client, [$this->reparation(60)])` ; `$this->emettre($client, [['produit_id' => $this->produit(12)->id, 'quantite' => 1]])` ; `$this->cloturer('2026-10-05')` ; `$this->cloturer('2026-10-06')` ; `$this->cloturer('2026-10-07')` ; `app(EReportingDesParticuliers::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertSame([$duCinq->id, $duSix->id], app(EReportingDesParticuliers::class)->journeesADeclarer($this->magasin)->orderBy('date_cloture')->pluck('id')->all())
2. $this->assertSame([['date' => '2026-10-06', 'taux' => 2000, 'montant' => 6000]], $this->apercu($duSix)->encaissementsDeServices)
3. $this->assertFalse($this->apercu($duSept)->aDeclarer())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_apercu_ne_lit_que_les_documents_du_magasin_de_la_cloture`

- **Ligne** : 964
- **Sort** : adapter
- **Module** : 9
- **Clé** : à reprendre par le module 9
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client` ; aides : `produit()` ; horloge : `$this->travelTo(self::aParis('2026-10-05 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `->set($autreMagasin)` ; `app(CloturerCaisseAction::class)` ; `->handle(self::auteur(), $autreMagasin, '2026-10-05')` ; `->set($this->magasin)` ; `$this->cloturer('2026-10-05')` ; `app(EReportingDesParticuliers::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertSame([[CategorieEReporting::PrestationsDeServices, 2000, 5000, 1000]], self::totaux($apercu))
2. $this->assertSame([['date' => '2026-10-05', 'taux' => 2000, 'montant' => 6000]], $apercu->encaissementsDeServices)
3. $this->assertSame([$cloture->id], $journees)
4. $this->assertGreaterThan(0, $lecturesDeLApercu)
5. $this->assertGreaterThan($lecturesDeLApercu, count($lectures))
6. $this->assertTrue(self::limiteLeRegistreAuMagasin($lecture, $this->magasin->id), $lecture->sql)
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
