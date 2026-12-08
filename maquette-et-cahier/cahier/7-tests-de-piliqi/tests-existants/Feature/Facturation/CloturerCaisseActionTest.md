# `tests/Feature/Facturation/CloturerCaisseActionTest.php`

- **Sort du fichier** : adapter
- **Module** : 6 (37)
- **Objet** : Ventes, factures, avoirs, paiements, caisse et clôtures.
- **Tests** : 37 ; **assertions** (développées dans les aides) : 165 ; sorts : adapter 37

## `test_agrege_uniquement_les_ventes_a_des_clients_particuliers`

- **Ligne** : 152
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client`, `Client (professionnel)` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFacturePour($particulier, 120)` ; `$this->emettreFacturePour($professionnel, 60)` ; `app(CloturerCaisseAction::class)` ; `->handle(self::auteur(), $this->magasin, Calendrier::deParis()->aujourdhui())`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertSame(1, $cloture->nombre_ventes)
2. $this->assertSame('120.00', $cloture->total_ttc)
3. $this->assertSame($cloture->id, $factureParticulier->fresh()->cloture_caisse_id)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_exclut_les_brouillons_et_deduit_une_vente_corrigee_par_un_avoir_total`

- **Ligne** : 172
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client`, `Produit` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerFactureAction::class)` ; `->handle(self::auteur(), $client, [ ['produit_id' => $produit->id, 'quantite' => 1], ])` ; `$this->emettreFacturePour($client)` ; `app(EnregistrerAvoirAction::class)` ; `->handle(self::auteur(), $client, [ ['ligne_facture_id' => $venteCorrigee->lignes->firstOrFail()->id, 'quantite' => 1], ], 'Erreur de saisie')` ; `app(CloturerCaisseAction::class)` ; `->handle(self::auteur(), $this->magasin, Calendrier::deParis()->aujourdhui())`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertSame(1, $cloture->nombre_ventes)
2. $this->assertSame(1, $cloture->nombre_avoirs)
3. $this->assertSame('0.00', $cloture->total_ttc)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_avoir_se_deduit_des_ventes_du_jour_de_son_emission`

- **Ligne** : 199
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-08 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFacturePour($client, 60)` ; `app(CloturerCaisseAction::class)` ; `->handle(self::auteur(), $this->magasin, Calendrier::deParis()->aujourdhui())` ; `$this->emettreFacturePour($client, 120)` ; `app(EmettreAvoirAction::class)` ; `->handle(self::auteur(), app(CreerAvoirAction::class)->handle(self::auteur(), $client, [ ['ligne_facture_id' => $venteDHier->lignes->firstOrFail()->i…` ; `app(CreerAvoirAction::class)` ; `->handle(self::auteur(), $client, [ ['ligne_facture_id' => $venteDHier->lignes->firstOrFail()->id, 'quantite' => 1], ])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertSame(1, $cloture->nombre_ventes)
2. $this->assertSame(1, $cloture->nombre_avoirs)
3. $this->assertSame(['50.00', '10.00', '60.00'], [$cloture->total_ht, $cloture->total_tva, $cloture->total_ttc])
4. $this->assertSame([['taux_tva' => '20.00', 'montant_ht' => '50.00', 'montant_tva' => '10.00', 'montant_ttc' => '60.00'],], $cloture->ventilation_tva)
5. $this->assertSame($cloture->id, $avoir->fresh()->cloture_caisse_id)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_journee_de_caisse_va_de_minuit_a_minuit_a_paris`

- **Ligne** : 228
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; `$this->travelTo(self::enUtc('2026-07-14 21:30:00'))` ; `$this->travelTo(self::enUtc('2026-07-14 22:30:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFacturePour($client, 60)` ; `$this->emettreFacturePour($client, 120)` ; `app(EnregistrerAvoirAction::class)` ; `->handle(self::auteur(), $client, [ ['ligne_facture_id' => $venteDu14->lignes->firstOrFail()->id, 'quantite' => 1], ])` ; `app(CloturerCaisseAction::class)` ; `->handle(self::auteur(), $this->magasin, '2026-07-14')` ; `->handle(self::auteur(), $this->magasin, '2026-07-15')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertSame([1, 0, '60.00'], [$clotureDu14->nombre_ventes, $clotureDu14->nombre_avoirs, $clotureDu14->total_ttc])
2. $this->assertSame([1, 1, '60.00'], [$clotureDu15->nombre_ventes, $clotureDu15->nombre_avoirs, $clotureDu15->total_ttc])
3. $this->assertSame([$clotureDu14->id, $clotureDu15->id, $clotureDu15->id], [$venteDu14->fresh()->cloture_caisse_id, $venteDu15->fresh()->cloture_caisse_id, $avoirDu15->fresh()->cloture_caisse_id],)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_cloture_separe_les_biens_et_les_services`

- **Ligne** : 256
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client`, `Produit`, `Service` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(EmettreFactureAction::class)` ; `->handle(self::auteur(), app(CreerFactureAction::class)->handle(self::auteur(), $client, [ ['produit_id' => $ecran->id, 'quantite' => 2], ['service_i…` ; `app(CreerFactureAction::class)` ; `->handle(self::auteur(), $client, [ ['produit_id' => $ecran->id, 'quantite' => 2], ['service_id' => $pose->id, 'prix_unitaire_ttc' => 30, 'taux_tva' …` ; `app(EmettreAvoirAction::class)` ; `->handle(self::auteur(), app(CreerAvoirAction::class)->handle(self::auteur(), $client, [ ['ligne_facture_id' => $vente->lignes->firstWhere('produit_i…` ; `app(CreerAvoirAction::class)` ; `->handle(self::auteur(), $client, [ ['ligne_facture_id' => $vente->lignes->firstWhere('produit_id', $ecran->id)->id, 'quantite' => 1], ])` ….
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->assertSame([['categorie' => CategorieEReporting::LivraisonsDeBiens, 'taux' => 2000, 'ht' => 5000, 'tva' => 1000, 'motif' => null], ['categorie' => CategorieEReporting::PrestationsDeServices, 'taux' => 2000, 'ht' => 2500, 'tva' => 500, 'motif' => null],], app(EReportingDesParticuliers::class)->apercu($cloture)->transactions)
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_ventes_et_les_retours_d_un_client_archive_restent_dans_la_cloture`

- **Ligne** : 281
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFacturePour($client, 120)` ; `$this->emettreFacturePour($client, 60)` ; `app(EmettreAvoirAction::class)` ; `->handle(self::auteur(), app(CreerAvoirAction::class)->handle(self::auteur(), $client, [ ['ligne_facture_id' => $venteRendue->lignes->firstOrFail()->…` ; `app(CreerAvoirAction::class)` ; `->handle(self::auteur(), $client, [ ['ligne_facture_id' => $venteRendue->lignes->firstOrFail()->id, 'quantite' => 1], ])` ; `app(CloturerCaisseAction::class)` ; `->handle(self::auteur(), $this->magasin, Calendrier::deParis()->aujourdhui())`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertSame(2, $cloture->nombre_ventes)
2. $this->assertSame(1, $cloture->nombre_avoirs)
3. $this->assertSame('120.00', $cloture->total_ttc)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_avoir_a_un_professionnel_nest_jamais_deduit_de_la_cloture`

- **Ligne** : 298
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client (professionnel)` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFacturePour($professionnel, 60)` ; `app(EmettreAvoirAction::class)` ; `->handle(self::auteur(), app(CreerAvoirAction::class)->handle(self::auteur(), $professionnel, [ ['ligne_facture_id' => $facture->lignes->firstOrFail(…` ; `app(CreerAvoirAction::class)` ; `->handle(self::auteur(), $professionnel, [ ['ligne_facture_id' => $facture->lignes->firstOrFail()->id, 'quantite' => 1], ])` ; `app(CloturerCaisseAction::class)` ; `->handle(self::auteur(), $this->magasin, Calendrier::deParis()->aujourdhui())`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertSame(0, $cloture->nombre_avoirs)
2. $this->assertSame('0.00', $cloture->total_ttc)
3. $this->assertNull($avoir->fresh()->cloture_caisse_id)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_numerote_la_cloture`

- **Ligne** : 313
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CloturerCaisseAction::class)` ; `->handle(self::auteur(), $this->magasin, Calendrier::deParis()->aujourdhui())`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertNotNull($cloture->numero)
2. $this->assertNotNull($cloture->cloturee_a)
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_journee_deja_cloturee_ne_peut_pas_letre_deux_fois`

- **Ligne** : 321
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-09 19:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CloturerCaisseAction::class)` ; `->handle(self::auteur(), $this->magasin, Calendrier::deParis()->aujourdhui())`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->assertThrows(fn () => app(CloturerCaisseAction::class)->handle(self::auteur(), $this->magasin, Calendrier::deParis()->aujourdhui()), LogicException::class, 'La journée du 09/10/2026 est déjà clôturée.')
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_deux_journees_differentes_peuvent_chacune_etre_cloturees`

- **Ligne** : 329
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CloturerCaisseAction::class)` ; `->handle(self::auteur(), $this->magasin, $hier)` ; `->handle(self::auteur(), $this->magasin, $aujourdhui)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->assertNotSame($clotureHier->id, $clotureAujourdhui->id)
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_journee_dont_la_veille_n_est_pas_cloturee_est_refusee`

- **Ligne** : 344
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-08 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-09 19:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFacturePour(Client::factory()->create())` ; `app(CloturerCaisseAction::class)` ; `->handle(self::auteur(), $this->magasin, '2026-10-09')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertThrows(fn () => app(CloturerCaisseAction::class)->handle(self::auteur(), $this->magasin, '2026-10-09'), LogicException::class, "Clôturez d'abord la journée du 08/10/2026.")
2. $this->assertSame(0, ClotureCaisse::query()->count())
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_journee_hors_des_periodes_d_activite_est_refusee_et_ne_retient_pas_la_suivante`

- **Ligne** : 359
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-06 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-08 19:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFacturePour(Client::factory()->create())` ; `app(CloturerCaisseAction::class)` ; `->handle(self::auteur(), $this->magasin, '2026-10-06')` ; `(new PeriodeActivite)` ; `->handle(self::auteur(), $this->magasin, '2026-10-07')` ; `->handle(self::auteur(), $this->magasin, '2026-10-08')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertThrows(fn () => app(CloturerCaisseAction::class)->handle(self::auteur(), $this->magasin, '2026-10-07'), LogicException::class, "Le magasin était fermé le 07/10/2026 : cette journée n'a pas de clôture.")
2. $this->assertSame('2026-10-08', app(CloturerCaisseAction::class)->handle(self::auteur(), $this->magasin, '2026-10-08')->date_cloture)
3. $this->assertSame(2, ClotureCaisse::query()->count())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_journee_pas_encore_commencee_est_refusee`

- **Ligne** : 373
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-09 19:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CloturerCaisseAction::class)` ; `->handle(self::auteur(), $this->magasin, '2026-10-10')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertThrows(fn () => app(CloturerCaisseAction::class)->handle(self::auteur(), $this->magasin, '2026-10-10'), LogicException::class, "La journée du 10/10/2026 n'est pas encore commencée.")
2. $this->assertSame(0, ClotureCaisse::query()->count())
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_journee_mal_ecrite_est_refusee`

- **Ligne** : 385
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-09 19:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CloturerCaisseAction::class)` ; `->handle(self::auteur(), $this->magasin, $journee)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertThrows(fn () => app(CloturerCaisseAction::class)->handle(self::auteur(), $this->magasin, $journee), LogicException::class, "« {$journee} » n'est pas une journée : une journée s'écrit AAAA-MM-JJ.")
2. $this->assertSame(0, ClotureCaisse::query()->count())
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_journee_anterieure_a_la_derniere_journee_cloturee_est_refusee`

- **Ligne** : 396
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-09 19:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CloturerCaisseAction::class)` ; `->handle(self::auteur(), $this->magasin, '2026-10-09')` ; `->handle(self::auteur(), $this->magasin, '2026-10-07')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertThrows(fn () => app(CloturerCaisseAction::class)->handle(self::auteur(), $this->magasin, '2026-10-07'), LogicException::class, "La journée du 07/10/2026 précède la dernière journée clôturée, celle du 09/10/2026 : les journées se clôturent dans l'ordre.")
2. $this->assertSame(1, ClotureCaisse::query()->count())
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_cloture_abandonne_les_ventes_restees_ouvertes_a_la_caisse_ce_jour_la`

- **Ligne** : 412
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `User`, `Produit`, `PanierCaisse (avecLeProduit)`, `PanierCaisse` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-09 18:00:00'))` ; `$this->travelTo(self::aParis('2026-10-10 00:00:30'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CloturerCaisseAction::class)` ; `->handle(self::auteur(), $this->magasin, '2026-10-09')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertSame(['260', '320', '50'], $evenements->pluck('type')->all())
2. $this->assertSame(['origine' => 'cloture', 'journee' => '2026-10-09', 'vendeur_id' => $vendeur->id, 'nombre_lignes' => 1, 'nombre_articles' => 3, 'total_ttc' => 36000], $evenements[1]->contenuSigne()['donnees']['details'],)
3. $this->assertSame([$vendeurDeNuit->id], PanierCaisse::query()->pluck('user_id')->all())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_cloture_inscrit_la_baisse_d_un_prix_pas_encore_arrete_avant_d_abandonner_la_vente`

- **Ligne** : 439
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Produit` ; aides : `responsableDeTest()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-09 18:00:00'))` ; `$this->travelTo(self::aParis('2026-10-09 19:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(PanierDeCaisse::class)` ; `app(CloturerCaisseAction::class)` ; `->handle(self::auteur(), $this->magasin, '2026-10-09')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertSame(['260', '323', '320', '50'], $evenements->pluck('type')->all())
2. $this->assertSame(['origine' => 'cloture', 'journee' => '2026-10-09', 'vendeur_id' => $vendeur->id, 'produit_id' => $ecran->id, 'service_id' => null, 'description' => 'Écran iPhone 11', 'quantite' => 3, 'prix_unitaire_ttc' => 15000, 'prix_unitaire_ttc_apres' => 12000], $evenements[1]->contenuSigne()['donnees']['details'],)
3. $this->assertSame(0, PanierCaisse::query()->count())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_chaque_cloture_inscrit_l_evenement_50_avec_son_numero_et_ses_totaux`

- **Ligne** : 467
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CloturerCaisseAction::class)` ; `->handle(self::auteur(), $this->magasin, '2026-10-05')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertSame(['numero' => "Z-{$this->magasin->code}-2026-000001", 'journee' => '2026-10-05', 'nombre_ventes' => 3, 'nombre_avoirs' => 1, 'total_ht' => 14333, 'total_tva' => 2722, 'total_ttc' => 17055, 'encaissements' => ['especes' => 10000, 'carte_bancaire' => 12055, 'cheque' => 0, 'virement' => 5000, 'prelevement' => 0], 'credit_avoir_impute' => 0, 'grands_totaux' => ['perpetuel_reel' => 22055, 'perpetuel_absolu' => 32055], 'recapitulatif' => $cloture->fresh()?->recapitulatif, 'derniere_sequence_vente' => 5, 'derniere_sequence_encaissement' => 4,], $evenement->contenuSigne()['donnees']['details'])
2. $this->assertSame(['type' => 'cloture_caisse', 'id' => $cloture->id], $evenement->contenuSigne()['document'])
3. $this->assertSame(['id' => self::auteur()->id, 'nom' => self::auteur()->name], $evenement->contenuSigne()['operateur'])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_evenement_50_signe_tout_le_recapitulatif_et_les_sequences`

- **Ligne** : 499
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-06 08:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CloturerCaisseAction::class)` ; `->handle(self::auteur(), $this->magasin, '2026-10-05')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertSame($ticketZ?->recapitulatif, $details['recapitulatif'])
2. $this->assertSame([2000, 550], array_column($details['recapitulatif']['ventes_particuliers']['par_taux'], 'taux'))
3. $this->assertSame(1, $details['recapitulatif']['factures_professionnels']['nombre'])
4. $this->assertSame([5, 4], [$details['derniere_sequence_vente'], $details['derniere_sequence_encaissement']])
5. $this->assertSame([$ticketZ?->derniere_sequence_vente, $ticketZ?->derniere_sequence_encaissement], [$details['derniere_sequence_vente'], $details['derniere_sequence_encaissement']])
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_cloture_a_zero_inscrit_aussi_l_evenement_50`

- **Ligne** : 519
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-09 19:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CloturerCaisseAction::class)` ; `->handle(self::auteur(), $this->magasin, '2026-10-09')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->assertSame(['numero' => "Z-{$this->magasin->code}-2026-000001", 'journee' => '2026-10-09', 'nombre_ventes' => 0, 'nombre_avoirs' => 0, 'total_ht' => 0, 'total_tva' => 0, 'total_ttc' => 0, 'encaissements' => ['especes' => 0, 'carte_bancaire' => 0, 'cheque' => 0, 'virement' => 0, 'prelevement' => 0], 'credit_avoir_impute' => 0, 'grands_totaux' => ['perpetuel_reel' => 0, 'perpetuel_absolu' => 0], 'recapitulatif' => RecapitulatifDeCloture::vide(), 'derniere_sequence_vente' => null, 'derniere_sequence_encaissement' => null,], self::evenementsDeCloture()->sole()->contenuSigne()['donnees']['details'])
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_evenement_50_porte_les_grands_totaux_perpetuels_du_registre`

- **Ligne** : 548
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CloturerCaisseAction::class)` ; `->handle(self::auteur(), $this->magasin, '2026-10-05')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertSame(['perpetuel_reel' => 22055, 'perpetuel_absolu' => 32055], $grandsTotaux)
2. $this->assertSame([$derniereVente->contenuSigne()['gt']['perpetuel_reel'], $derniereVente->contenuSigne()['gt']['perpetuel_absolu']], array_values($grandsTotaux))
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_cloture_refusee_n_inscrit_aucun_evenement`

- **Ligne** : 563
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-09 19:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CloturerCaisseAction::class)` ; `->handle(self::auteur(), $this->magasin, '2026-10-10')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertThrows(fn () => app(CloturerCaisseAction::class)->handle(self::auteur(), $this->magasin, '2026-10-10'), LogicException::class, "La journée du 10/10/2026 n'est pas encore commencée.")
2. $this->assertSame(0, ClotureCaisse::query()->count())
3. $this->assertSame(0, EnregistrementFiscal::query()->where('chaine', ChaineFiscale::Evenement->value)->count())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_cloture_totalise_les_encaissements_de_la_journee_par_mode_de_paiement`

- **Ligne** : 578
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CloturerCaisseAction::class)` ; `->handle(self::auteur(), $this->magasin, '2026-10-05')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertSame(['especes' => [1, 0, 10000], 'carte_bancaire' => [2, 0, 12055], 'cheque' => [0, 0, 0], 'virement' => [1, 0, 5000], 'prelevement' => [0, 0, 0],], self::encaissementsDe($cloture))
2. $this->assertSame(27055, $cloture->fresh()->totalEncaisseEnCentimes())
3. $this->assertSame('170.55', $cloture->fresh()->total_ttc)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_contre_passation_se_deduit_du_mode_du_paiement_contre_passe`

- **Ligne** : 599
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client (professionnel)` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-09 19:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFacturePour(Client::factory()->professionnel()->create(), 50)` ; `app(ContrePasserPaiementAction::class)` ; `->handle(self::auteur(), $virementErrone, 'Virement saisi deux fois')` ; `app(CloturerCaisseAction::class)` ; `->handle(self::auteur(), $this->magasin, '2026-10-09')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->assertSame(['especes' => [0, 0, 0], 'carte_bancaire' => [0, 0, 0], 'cheque' => [1, 0, 5000], 'virement' => [1, 1, 0], 'prelevement' => [0, 0, 0],], self::encaissementsDe($cloture))
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_paiement_enregistre_apres_la_cloture_compte_dans_la_cloture_suivante`

- **Ligne** : 623
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client (professionnel)` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-09 18:00:00'))` ; `$this->travelTo(self::aParis('2026-10-09 19:00:00'))` ; `$this->travelTo(self::aParis('2026-10-10 19:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFacturePour(Client::factory()->professionnel()->create(), 50)` ; `app(CloturerCaisseAction::class)` ; `->handle(self::auteur(), $this->magasin, '2026-10-09')` ; `->handle(self::auteur(), $this->magasin, '2026-10-10')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertSame([0, 0, 0], self::encaissementsDe($clotureDuJour)['virement'])
2. $this->assertSame([1, 0, 5000], self::encaissementsDe($clotureDuLendemain)['virement'])
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_paiement_ne_compte_jamais_dans_deux_clotures`

- **Ligne** : 643
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-09 19:00:00'))` ; `$this->travelTo(self::aParis('2026-10-10 19:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->vendreUnTicket(Client::factory()->create(), 12, ModePaiement::CarteBancaire)` ; `app(CloturerCaisseAction::class)` ; `->handle(self::auteur(), $this->magasin, '2026-10-09')` ; `->handle(self::auteur(), $this->magasin, '2026-10-10')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertSame([1, 0, 1200], self::encaissementsDe($premiere)['carte_bancaire'])
2. $this->assertSame([0, 0, 0], self::encaissementsDe($seconde)['carte_bancaire'])
3. $this->assertSame([1, 1], [$premiere->fresh()->derniere_sequence_encaissement, $seconde->fresh()->derniere_sequence_encaissement])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_paiement_date_d_un_jour_deja_cloture_compte_le_jour_de_son_enregistrement`

- **Ligne** : 663
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client (professionnel)` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-09 19:00:00'))` ; `$this->travelTo(self::aParis('2026-10-10 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-10 19:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFacturePour(Client::factory()->professionnel()->create(), 50)` ; `app(CloturerCaisseAction::class)` ; `->handle(self::auteur(), $this->magasin, '2026-10-09')` ; `->handle(self::auteur(), $this->magasin, '2026-10-10')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertSame([0, 0, 0], self::encaissementsDe($clotureDuJour)['cheque'])
2. $this->assertSame([1, 0, 5000], self::encaissementsDe($clotureDuLendemain)['cheque'])
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_credit_d_avoir_impute_se_montre_a_part_des_encaissements_par_mode`

- **Ligne** : 685
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-09 19:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->vendreUnTicket($client, 50)` ; `app(EnregistrerAvoirAction::class)` ; `->handle(self::auteur(), $client, [['ligne_facture_id' => $rendu->lignes->sole()->id, 'quantite' => 1]], 'Retour')` ; `$this->vendreUnTicket($client, 80, ModePaiement::CarteBancaire)` ; `app(CloturerCaisseAction::class)` ; `->handle(self::auteur(), $this->magasin, '2026-10-09')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertSame(['especes' => [1, 0, 5000], 'carte_bancaire' => [1, 0, 3000], 'cheque' => [0, 0, 0], 'virement' => [0, 0, 0], 'prelevement' => [0, 0, 0],], self::encaissementsDe($cloture))
2. $this->assertSame(5000, $cloture->fresh()->recapitulatif['credit_avoir_impute'])
3. $this->assertSame('80.00', $cloture->fresh()->total_ttc)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_cloture_separe_les_ventes_et_les_avoirs_par_taux`

- **Ligne** : 712
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client`, `Produit` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(EnregistrerAvoirAction::class)` ; `->handle(self::auteur(), $client, [['ligne_facture_id' => $vente->lignes->firstWhere('produit_id', $livre->id)->id, 'quantite' => 1]], 'Retour')` ; `app(CloturerCaisseAction::class)` ; `->handle(self::auteur(), $this->magasin, Calendrier::deParis()->aujourdhui())`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertSame(['nombre' => 1, 'ht' => 6000, 'tva' => 1055, 'ttc' => 7055, 'par_taux' => [['taux' => 2000, 'ht' => 5000, 'tva' => 1000, 'ttc' => 6000], ['taux' => 550, 'ht' => 1000, 'tva' => 55, 'ttc' => 1055],]], $recapitulatif['ventes_particuliers'])
2. $this->assertSame(['nombre' => 1, 'ht' => -1000, 'tva' => -55, 'ttc' => -1055, 'par_taux' => [['taux' => 550, 'ht' => -1000, 'tva' => -55, 'ttc' => -1055],]], $recapitulatif['avoirs_particuliers'])
3. $this->assertSame(['50.00', '10.00', '60.00'], [$cloture->total_ht, $cloture->total_tva, $cloture->total_ttc])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_factures_aux_professionnels_sont_dans_le_recapitulatif_mais_pas_dans_le_net_declare`

- **Ligne** : 738
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client (professionnel)`, `Client` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFacturePour(Client::factory()->create(), 120)` ; `$this->emettreFacturePour($professionnel, 60)` ; `app(EnregistrerAvoirAction::class)` ; `->handle(self::auteur(), $professionnel, [['ligne_facture_id' => $facture->lignes->sole()->id, 'quantite' => 1]], 'Retour')` ; `app(CloturerCaisseAction::class)` ; `->handle(self::auteur(), $this->magasin, Calendrier::deParis()->aujourdhui())`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertSame(['nombre' => 1, 'ht' => 5000, 'tva' => 1000, 'ttc' => 6000, 'par_taux' => [['taux' => 2000, 'ht' => 5000, 'tva' => 1000, 'ttc' => 6000]]], $recapitulatif['factures_professionnels'])
2. $this->assertSame(['nombre' => 1, 'ht' => -5000, 'tva' => -1000, 'ttc' => -6000, 'par_taux' => [['taux' => 2000, 'ht' => -5000, 'tva' => -1000, 'ttc' => -6000]]], $recapitulatif['avoirs_professionnels'])
3. $this->assertSame([1, 0, '120.00'], [$cloture->nombre_ventes, $cloture->nombre_avoirs, $cloture->total_ttc])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_cloture_reprend_les_montants_enregistres_sans_rien_recalculer`

- **Ligne** : 759
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->vendreUnTicket($client, 25)` ; `app(CloturerCaisseAction::class)` ; `->handle(self::auteur(), $this->magasin, Calendrier::deParis()->aujourdhui())`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertSame(['nombre' => 2, 'ht' => 4166, 'tva' => 834, 'ttc' => 5000, 'par_taux' => [['taux' => 2000, 'ht' => 4166, 'tva' => 834, 'ttc' => 5000],]], $cloture->fresh()->recapitulatif['ventes_particuliers'])
2. $this->assertSame(['41.66', '8.34', '50.00'], [$cloture->total_ht, $cloture->total_tva, $cloture->total_ttc])
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_recapitulatif_reprend_les_grands_totaux_du_registre`

- **Ligne** : 778
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-09 19:00:00'))` ; `$this->travelTo(self::aParis('2026-10-10 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-10 19:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->vendreUnTicket($client, 12)` ; `app(CloturerCaisseAction::class)` ; `->handle(self::auteur(), $this->magasin, '2026-10-09')` ; `app(EnregistrerAvoirAction::class)` ; `->handle(self::auteur(), $client, [['ligne_facture_id' => $ticket->lignes->sole()->id, 'quantite' => 1]], 'Retour')` ; `->handle(self::auteur(), $this->magasin, '2026-10-10')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertSame(['perpetuel_reel' => 1200, 'perpetuel_absolu' => 1200], $veille->fresh()->recapitulatif['grands_totaux'])
2. $this->assertSame(['perpetuel_reel' => 0, 'perpetuel_absolu' => 2400], $lendemain->fresh()->recapitulatif['grands_totaux'])
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_cloture_rattrapee_garde_les_grands_totaux_et_les_paiements_de_sa_journee`

- **Ligne** : 800
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-10 09:00:00'))` ; `$this->travelTo(self::aParis('2026-10-10 09:30:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->vendreUnTicket($client, 12)` ; `$this->vendreUnTicket($client, 30, ModePaiement::CarteBancaire)` ; `app(CloturerCaisseAction::class)` ; `->handle(self::auteur(), $this->magasin, '2026-10-09')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertSame(['perpetuel_reel' => 1200, 'perpetuel_absolu' => 1200], $rattrapee->fresh()->recapitulatif['grands_totaux'])
2. $this->assertSame([[1, 0, 1200], [0, 0, 0]], [self::encaissementsDe($rattrapee)['especes'], self::encaissementsDe($rattrapee)['carte_bancaire']])
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_facture_a_un_professionnel_emise_apres_la_cloture_compte_dans_la_cloture_suivante`

- **Ligne** : 820
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client (professionnel)` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-09 18:00:00'))` ; `$this->travelTo(self::aParis('2026-10-09 19:00:00'))` ; `$this->travelTo(self::aParis('2026-10-10 19:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CloturerCaisseAction::class)` ; `->handle(self::auteur(), $this->magasin, '2026-10-09')` ; `$this->emettreFacturePour(Client::factory()->professionnel()->create(), 60)` ; `->handle(self::auteur(), $this->magasin, '2026-10-10')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertSame(0, $clotureDuJour->fresh()->recapitulatif['factures_professionnels']['nombre'])
2. $this->assertSame([1, 6000], [$clotureDuLendemain->fresh()->recapitulatif['factures_professionnels']['nombre'], $clotureDuLendemain->fresh()->recapitulatif['factures_professionnels']['ttc']])
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_ticket_paye_en_deux_modes_compte_dans_chacun`

- **Ligne** : 838
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Produit`, `Client` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(EnregistrerVenteCaisseAction::class)` ; `->handle(self::auteur(), Client::factory()->create(), [['produit_id' => $produit->id, 'quantite' => 2]], new ReglementComptant([ new PartDeReglement(…` ; `app(CloturerCaisseAction::class)` ; `->handle(self::auteur(), $this->magasin, Calendrier::deParis()->aujourdhui())`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->assertSame([[1, 0, 4000], [1, 0, 4000]], [self::encaissementsDe($cloture)['especes'], self::encaissementsDe($cloture)['carte_bancaire']])
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_deux_magasins_ne_melangent_jamais_leurs_encaissements`

- **Ligne** : 855
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->vendreUnTicket(Client::factory()->create(), 12)` ; `app(TenantContext::class)` ; `->set($autreMagasin)` ; `$this->vendreUnTicket(Client::factory()->create(), 60, ModePaiement::CarteBancaire)` ; `app(CloturerCaisseAction::class)` ; `->handle(self::auteur(), $autreMagasin, Calendrier::deParis()->aujourdhui())` ; `->set($this->magasin)` ; `->handle(self::auteur(), $this->magasin, Calendrier::deParis()->aujourdhui())`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertSame([[1, 0, 1200], [0, 0, 0]], [self::encaissementsDe($cloture)['especes'], self::encaissementsDe($cloture)['carte_bancaire']])
2. $this->assertSame(['perpetuel_reel' => 1200, 'perpetuel_absolu' => 1200], $cloture->fresh()->recapitulatif['grands_totaux'])
3. $this->assertSame([[0, 0, 0], [1, 0, 6000]], app(TenantContext::class)->runAs($autreMagasin, fn (): array => [self::encaissementsDe($clotureAutre)['especes'], self::encaissementsDe($clotureAutre)['carte_bancaire']]))
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_cloture_faite_ne_se_modifie_plus_ni_ne_se_supprime`

- **Ligne** : 875
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CloturerCaisseAction::class)` ; `->handle(self::auteur(), $this->magasin, Calendrier::deParis()->aujourdhui())`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertThrows(fn () => $cloture->fresh()->forceFill(['recapitulatif' => ['credit_avoir_impute' => 1]])->save(), DonneeFiscaleInalterableException::class, 'Une clôture de caisse ne se modifie plus : son récapitulatif et ses totaux s\'écrivent une seule fois, à la clôture. Modification refusée : recapitulatif.',)
2. $this->assertThrows(fn () => $cloture->fresh()->delete(), DonneeFiscaleInalterableException::class, 'Suppression refusée.')
3. $this->assertSame(0, $cloture->fresh()->recapitulatif['credit_avoir_impute'])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
