# `tests/Feature/Facturation/LignesUniquesTest.php`

- **Sort du fichier** : adapter
- **Module** : 6 (8)
- **Objet** : Ventes, factures, avoirs, paiements, caisse et clôtures.
- **Tests** : 8 ; **assertions** (développées dans les aides) : 49 ; sorts : adapter 8

## `test_une_facture_avec_deux_lignes_du_meme_produit_est_refusee_meme_a_des_conditions_differentes`

- **Ligne** : 62
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Client` ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : `$this->travelTo(self::aParis('2026-10-27 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerFactureAction::class)` ; `->handle(self::auteur(), Client::factory()->create(), [ ['produit_id' => $cable->id, 'quantite' => 1, 'remise_pourcentage' => '10'], ['produit_id' =>…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => app(CreerFactureAction::class)->handle(self::auteur(), Client::factory()->create(), [['produit_id' => $cable->id, 'quantite' => 1, 'remise_pourcentage' => '10'], ['produit_id' => $cable->id, 'quantite' => 1],]), InvalidArgumentException::class, '« Câble » figure sur deux lignes : un produit n\'a qu\'une ligne, faites-en une seule de la quantité totale.',)
3. $this->assertSame(0, Facture::query()->count())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_brouillon_et_un_devis_modifies_avec_deux_lignes_du_meme_produit_sont_refuses`

- **Ligne** : 82
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Client` ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : `$this->travelTo(self::aParis('2026-10-27 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerFactureAction::class)` ; `->handle(self::auteur(), $client, [['produit_id' => $cable->id, 'quantite' => 1]])` ; `app(CreerDevisAction::class)` ; `app(ModifierFactureAction::class)` ; `->handle(self::auteur(), $brouillon, $client, $enDouble)` ; `app(ModifierDevisAction::class)` ; `->handle(self::auteur(), $devis, $client, $enDouble)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => app(ModifierFactureAction::class)->handle(self::auteur(), $brouillon, $client, $enDouble), InvalidArgumentException::class, 'figure sur deux lignes')
3. $this->assertThrows(fn () => app(ModifierDevisAction::class)->handle(self::auteur(), $devis, $client, $enDouble), InvalidArgumentException::class, 'figure sur deux lignes')
4. $this->assertSame([1], $brouillon->fresh()->lignes()->pluck('quantite')->all())
5. $this->assertSame([1], $devis->fresh()->lignes()->pluck('quantite')->all())
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_service_n_a_qu_une_ligne_par_prix_et_par_taux`

- **Ligne** : 103
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Service`, `Client` ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : `$this->travelTo(self::aParis('2026-10-27 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerDevisAction::class)` ; `->handle(self::auteur(), $client, [ ['service_id' => $reparation->id, 'quantite' => 1, 'prix_unitaire_ttc' => '60.00', 'taux_tva' => '20'], ['service…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => app(CreerDevisAction::class)->handle(self::auteur(), $client, [['service_id' => $reparation->id, 'quantite' => 1, 'prix_unitaire_ttc' => '60.00', 'taux_tva' => '20'], ['service_id' => $reparation->id, 'quantite' => 1, 'prix_unitaire_ttc' => '60.00', 'taux_tva' => '20', 'remise_pourcentage' => '5'],]), InvalidArgumentException::class, '« Réparation » figure sur deux lignes au même prix et au même taux : faites-en une seule ligne de la quantité totale.',)
3. $this->assertSame(0, Devis::query()->count())
4. $this->assertSame([['60.00', '20.00'], ['80.00', '20.00'], ['60.00', '10.00']], $devis->lignes()->orderBy('ordre')->get()->map(fn (object $ligne): array => [$ligne->prix_unitaire_ttc, $ligne->taux_tva])->all())
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_vente_a_la_caisse_refusee_pour_une_ligne_en_double_ne_consomme_pas_son_jeton`

- **Ligne** : 132
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : `$this->travelTo(self::aParis('2026-10-27 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ActionsUniques::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => self::vendreAuComptant(self::auteur(), $comptoir, [['produit_id' => $cable->id, 'quantite' => 1], ['produit_id' => $cable->id, 'quantite' => 1]], jeton: $jeton), InvalidArgumentException::class, 'figure sur deux lignes',)
3. $this->assertFalse(app(ActionsUniques::class)->aServi($jeton))
4. $this->assertSame(['16.67', '3.33', '20.00'], [$ticket->total_ht, $ticket->total_tva, $ticket->total_ttc])
5. $this->assertTrue(app(ActionsUniques::class)->aServi($jeton))
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_retour_article_par_article_d_une_ligne_de_deux_rend_les_montants_de_deux_lignes`

- **Ligne** : 157
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Produit`, `Client (professionnel)` ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : `$this->travelTo(self::aParis('2026-10-27 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(EmettreFactureAction::class)` ; `->handle(self::auteur(), app(CreerFactureAction::class)->handle(self::auteur(), $client, [['produit_id' => $tshirt->id, 'quantite' => 2]]))` ; `app(CreerFactureAction::class)` ; `->handle(self::auteur(), $client, [['produit_id' => $tshirt->id, 'quantite' => 2]])` ; `app(EnregistrerAvoirAction::class)` ; `->handle(self::auteur(), $client, [['ligne_facture_id' => $ligne->id, 'quantite' => 1]])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertSame(['41.67', '8.33', '50.00'], [$ligne->montant_ht, $ligne->montant_tva, $ligne->montant_ttc])
3. $this->assertSame(['20.83', '4.17', '25.00'], [$premier->total_ht, $premier->total_tva, $premier->total_ttc])
4. $this->assertSame(['20.84', '4.16', '25.00'], [$second->total_ht, $second->total_tva, $second->total_ttc])
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_facture_d_achat_avec_deux_lignes_du_meme_produit_est_refusee`

- **Ligne** : 178
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Fournisseur` ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : `$this->travelTo(self::aParis('2026-10-27 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerFactureAchatAction::class)` ; `->handle(self::auteur(), $fournisseur, [ ['produit_id' => $cable->id, 'quantite' => 10, 'prix_unitaire_ht' => '4.00'], ['produit_id' => (string) $cab…` ; `->handle(self::auteur(), $fournisseur, [ ['produit_id' => $cable->id, 'quantite' => 12, 'prix_unitaire_ht' => '3.333333'], ], ['date_facture' => '202…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => app(CreerFactureAchatAction::class)->handle(self::auteur(), $fournisseur, [['produit_id' => $cable->id, 'quantite' => 10, 'prix_unitaire_ht' => '4.00'], ['produit_id' => (string) $cable->id, 'quantite' => 2, 'prix_unitaire_ht' => '0.00'],], ['date_facture' => '2026-10-26']), InvalidArgumentException::class, '« Câble » figure sur deux lignes : une facture d\'achat n\'a qu\'une ligne par produit. Faites-en une seule ligne de la quantité totale, au prix moyen si le fournisseur le facture à deux prix.',)
3. $this->assertSame(0, FactureAchat::query()->count())
4. $this->assertSame('40.00', $achat->total_ht)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_identifiant_ecrit_autrement_designe_le_meme_produit_d_une_facture_d_achat`

- **Ligne** : 207
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp, DataProvider ; fabriques : `Fournisseur` ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : `$this->travelTo(self::aParis('2026-10-27 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerFactureAchatAction::class)` ; `->handle(self::auteur(), Fournisseur::factory()->create(), [ ['produit_id' => $cable->id, 'quantite' => 5, 'prix_unitaire_ht' => '4.00'], ['produit_i…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => app(CreerFactureAchatAction::class)->handle(self::auteur(), Fournisseur::factory()->create(), [['produit_id' => $cable->id, 'quantite' => 5, 'prix_unitaire_ht' => '4.00'], ['produit_id' => $prefixe.$cable->id, 'quantite' => 5, 'prix_unitaire_ht' => '4.00'],], ['date_facture' => '2026-10-26']), InvalidArgumentException::class, '« Câble » figure sur deux lignes : une facture d\'achat n\'a qu\'une ligne par produit.',)
3. $this->assertSame(0, FactureAchat::query()->count())
4. $this->assertSame(0, LigneAchat::query()->count())
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_produit_d_un_autre_magasin_n_est_jamais_compare_ni_vendu`

- **Ligne** : 241
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Client` ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : `$this->travelTo(self::aParis('2026-10-27 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `app(CreerFactureAction::class)` ; `->handle(self::auteur(), Client::factory()->create(), [ ['produit_id' => $cableAilleurs->id, 'quantite' => 1], ['produit_id' => $cableAilleurs->id, '…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
3. $this->assertThrows(fn () => app(CreerFactureAction::class)->handle(self::auteur(), Client::factory()->create(), [['produit_id' => $cableAilleurs->id, 'quantite' => 1], ['produit_id' => $cableAilleurs->id, 'quantite' => 1],]), ModelNotFoundException::class,)
4. $this->assertSame(0, Facture::query()->count())
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
