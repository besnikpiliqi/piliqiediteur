# `tests/Feature/Achats/AvoirFournisseurActionsTest.php`

- **Sort du fichier** : adapter
- **Module** : 5 (23)
- **Objet** : Achats, avoirs des fournisseurs et stock.
- **Tests** : 23 ; **assertions** (développées dans les aides) : 114 ; sorts : adapter 23

## `test_creer_un_avoir_fournisseur_total_reprend_la_ligne_et_les_totaux`

- **Ligne** : 56
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Fournisseur`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerAvoirFournisseurAction::class)` ; `->handle(self::auteur(), $factureAchat, [ ['ligne_achat_id' => $ligneAchat->id, 'quantite' => 5], ], 'Marchandise non conforme')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertSame(StatutAvoirFournisseur::Brouillon, $avoir->statut)
2. $this->assertSame('Marchandise non conforme', $avoir->motif)
3. $this->assertSame($factureAchat->total_ht, $avoir->total_ht)
4. $this->assertSame(SourceAvoirFournisseur::Manuelle, $avoir->source, 'Cette action ne crée aujourd\'hui que des avoirs saisis manuellement.')
5. $this->assertSame($ligneAchat->id, $ligneAvoir->ligne_achat_id)
6. $this->assertSame($ligneAchat->produit_id, $ligneAvoir->produit_id)
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_emettre_un_avoir_fournisseur_lui_attribue_un_numero_et_decremente_le_stock`

- **Ligne** : 77
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Fournisseur`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerAvoirFournisseurAction::class)` ; `->handle(self::auteur(), $factureAchat, [ ['ligne_achat_id' => $ligneAchat->id, 'quantite' => 2], ])` ; `app(EmettreAvoirFournisseurAction::class)` ; `->handle(self::auteur(), $avoir)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertSame(5, $produit->fresh()->stock_quantite)
2. $this->assertSame(StatutAvoirFournisseur::Emise, $avoir->statut)
3. $this->assertNotNull($avoir->numero)
4. $this->assertSame(3, $produit->fresh()->stock_quantite)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_retour_sort_du_stock_au_cout_de_sa_ligne_et_recalcule_le_cmup`

- **Ligne** : 105
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Fournisseur`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ValiderFactureAchatAction::class)` ; `->handle(self::auteur(), app(CreerFactureAchatAction::class)->handle(self::auteur(), $fournisseur, [ ['produit_id' => $produit->id, 'quantite' => 8, …` ; `app(CreerFactureAchatAction::class)` ; `->handle(self::auteur(), $fournisseur, [ ['produit_id' => $produit->id, 'quantite' => 8, 'prix_unitaire_ht' => 9], ], ['date_facture' => '2026-01-15'…` ; `->handle(self::auteur(), app(CreerFactureAchatAction::class)->handle(self::auteur(), $fournisseur, [ ['produit_id' => $produit->id, 'quantite' => 12,…` ; `->handle(self::auteur(), $fournisseur, [ ['produit_id' => $produit->id, 'quantite' => 12, 'prix_unitaire_ht' => '12.50', 'remise_pourcentage' => 10],…` ; `app(EmettreAvoirFournisseurAction::class)` ; `->handle(self::auteur(), app(CreerAvoirFournisseurAction::class)->handle(self::auteur(), $factureAchat, [ ['ligne_achat_id' => $factureAchat->lignes-…` ….
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertSame('9.0000', $produit->fresh()->cmup_ht)
2. $this->assertSame('10.2150', $produit->fresh()->cmup_ht)
3. $this->assertSame(['56.25', '11.25', '67.50'], [$avoir->total_ht, $avoir->total_tva, $avoir->total_ttc])
4. $this->assertSame([15, '9.9450'], [$produit->fresh()->stock_quantite, $produit->fresh()->cmup_ht])
5. $this->assertSame('11.0250', $produit->mouvementsStock()->where('type', TypeMouvementStock::RetourFournisseur)->sole()->cout_unitaire_ht)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_avoir_fournisseur_sort_du_stock_un_produit_archive_depuis_sa_reception`

- **Ligne** : 131
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Produit`, `Fournisseur` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(EmettreAvoirFournisseurAction::class)` ; `->handle(self::auteur(), app(CreerAvoirFournisseurAction::class)->handle(self::auteur(), $factureAchat, [ ['ligne_achat_id' => $factureAchat->lignes-…` ; `app(CreerAvoirFournisseurAction::class)` ; `->handle(self::auteur(), $factureAchat, [ ['ligne_achat_id' => $factureAchat->lignes->firstOrFail()->id, 'quantite' => 2], ])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertSame(StatutAvoirFournisseur::Emise, $avoir->statut)
2. $this->assertSame(3, $produit->fresh()->stock_quantite)
3. $this->assertDatabaseHas('mouvements_stock', ['produit_id' => $produit->id, 'type' => TypeMouvementStock::RetourFournisseur->value, 'quantite' => 2])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_retour_d_un_produit_archive_reste_plafonne_a_son_stock`

- **Ligne** : 150
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Produit`, `Fournisseur` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerAvoirFournisseurAction::class)` ; `->handle(self::auteur(), $factureAchat, [ ['ligne_achat_id' => $factureAchat->lignes->firstOrFail()->id, 'quantite' => 4], ])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertThrows(fn () => app(CreerAvoirFournisseurAction::class)->handle(self::auteur(), $factureAchat, [['ligne_achat_id' => $factureAchat->lignes->firstOrFail()->id, 'quantite' => 4],]), LogicException::class, 'La ligne "Câble USB-C" ne peut pas être retournée au-delà de la quantité disponible (3) : elle a déjà été vendue ou déjà retournée.',)
2. $this->assertSame(0, AvoirFournisseur::query()->count())
3. $this->assertSame(3, $produit->fresh()->stock_quantite)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_impossible_de_creer_un_avoir_fournisseur_sur_une_facture_dachat_en_brouillon`

- **Ligne** : 169
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Fournisseur`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerFactureAchatAction::class)` ; `->handle(self::auteur(), $fournisseur, [ ['produit_id' => $produit->id, 'quantite' => 5], ], ['date_facture' => '2026-01-15'])` ; `app(CreerAvoirFournisseurAction::class)` ; `->handle(self::auteur(), $factureAchat, [ ['ligne_achat_id' => $factureAchat->lignes->first()->id, 'quantite' => 1], ])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->expectException(LogicException::class)
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_produit_deja_vendu_ne_peut_pas_etre_inclus_dans_lavoir_fournisseur`

- **Ligne** : 191
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Fournisseur`, `Client`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerFactureAction::class)` ; `->handle(self::auteur(), $client, [ ['produit_id' => $produit->id, 'quantite' => 3], ])` ; `app(EmettreFactureAction::class)` ; `->handle(self::auteur(), $facture)` ; `app(CreerAvoirFournisseurAction::class)` ; `->handle(self::auteur(), $factureAchat->fresh(), [ ['ligne_achat_id' => $ligneAchat->id, 'quantite' => 5], ])` ; `->handle(self::auteur(), $factureAchat->fresh(), [ ['ligne_achat_id' => $ligneAchat->id, 'quantite' => 2], ])` ; `app(EmettreAvoirFournisseurAction::class)` ….
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertSame(2, $produit->fresh()->stock_quantite)
2. $this->assertSame(2, $ligneAchat->fresh()->quantiteRetournableRestante())
3. $this->fail('Une LogicException était attendue.')
4. $this->assertSame(0, $produit->fresh()->stock_quantite)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_ligne_ne_retourne_pas_plus_que_le_stock_restant_apres_des_ventes`

- **Ligne** : 239
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerAvoirFournisseurAction::class)` ; `->handle(self::auteur(), $factureAchat, [ ['ligne_achat_id' => $factureAchat->lignes->sole()->id, 'quantite' => 10], ])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertThrows(fn () => app(CreerAvoirFournisseurAction::class)->handle(self::auteur(), $factureAchat, [['ligne_achat_id' => $factureAchat->lignes->sole()->id, 'quantite' => 10],]), LogicException::class,)
2. $this->assertSame(0, AvoirFournisseur::query()->count())
3. $this->assertSame(6, $produit->fresh()->stock_quantite)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_retour_est_reverifie_contre_le_stock_a_l_emission`

- **Ligne** : 261
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerAvoirFournisseurAction::class)` ; `->handle(self::auteur(), $factureAchat, [ ['ligne_achat_id' => $factureAchat->lignes->sole()->id, 'quantite' => 6], ])` ; `app(EmettreAvoirFournisseurAction::class)` ; `->handle(self::auteur(), $avoir)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertThrows(fn () => app(EmettreAvoirFournisseurAction::class)->handle(self::auteur(), $avoir), LogicException::class, 'La ligne "Câble USB-C" a été retournée ou vendue entre-temps : il ne reste que 4 article(s) à retourner.',)
2. $this->assertSame(StatutAvoirFournisseur::Brouillon, $avoir->fresh()->statut)
3. $this->assertSame(4, $produit->fresh()->stock_quantite)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_total_retourne_d_un_produit_ne_depasse_jamais_son_stock_meme_sur_deux_lignes_d_achat`

- **Ligne** : 289
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Produit`, `Fournisseur` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerFactureAchatAction::class)` ; `->handle(self::auteur(), Fournisseur::factory()->create(), [ ['produit_id' => $produit->id, 'quantite' => 5, 'prix_unitaire_ht' => 20], ], ['date_fac…` ; `app(ValiderFactureAchatAction::class)` ; `->handle(self::auteur(), $brouillon->fresh())` ; `app(CreerAvoirFournisseurAction::class)` ; `->handle(self::auteur(), $factureAchat->fresh(), [ ['ligne_achat_id' => $premiere->id, 'quantite' => 5], ['ligne_achat_id' => $seconde->id, 'quantite…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertSame(10, $produit->fresh()->stock_quantite)
2. $this->assertThrows(fn () => app(CreerAvoirFournisseurAction::class)->handle(self::auteur(), $factureAchat->fresh(), [['ligne_achat_id' => $premiere->id, 'quantite' => 5], ['ligne_achat_id' => $seconde->id, 'quantite' => 5],]), LogicException::class, '« Câble USB-C » : l\'avoir en retourne 10, mais il n\'en reste que 6 en stock',)
3. $this->assertSame(0, AvoirFournisseur::query()->count())
4. $this->assertSame(6, $produit->fresh()->stock_quantite)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_impossible_de_retourner_plus_que_la_quantite_recue`

- **Ligne** : 323
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Fournisseur`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerAvoirFournisseurAction::class)` ; `->handle(self::auteur(), $factureAchat, [ ['ligne_achat_id' => $ligneAchat->id, 'quantite' => 4], ])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->expectException(LogicException::class)
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_ligne_qui_nappartient_pas_a_la_facture_dachat_est_refusee`

- **Ligne** : 336
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Fournisseur`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerAvoirFournisseurAction::class)` ; `->handle(self::auteur(), $factureAchatA, [ ['ligne_achat_id' => $factureAchatB->lignes->first()->id, 'quantite' => 1], ])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->expectException(InvalidArgumentException::class)
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_avoir_fournisseur_exige_de_voir_la_facture_d_achat_creditee`

- **Ligne** : 356
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Produit`, `Fournisseur` ; aides : `membre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `app(EnregistrerAvoirFournisseurAction::class)` ; `->handle($vendeur, $factureAchat, [ ['ligne_achat_id' => $factureAchat->lignes->sole()->id, 'quantite' => 2], ], 'Requête forgée', 'AV-2026-0017', (s…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertThrows(fn () => app(EnregistrerAvoirFournisseurAction::class)->handle($vendeur, $factureAchat, [['ligne_achat_id' => $factureAchat->lignes->sole()->id, 'quantite' => 2],], 'Requête forgée', 'AV-2026-0017', (string) Str::uuid()), AuthorizationException::class, LecteurDesDroits::REFUS,)
2. $this->assertSame(0, AvoirFournisseur::query()->count())
3. $this->assertSame(5, $produit->fresh()->stock_quantite)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_second_avoir_fournisseur_peut_retourner_le_reliquat`

- **Ligne** : 374
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Fournisseur`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerAvoirFournisseurAction::class)` ; `->handle(self::auteur(), $factureAchat, [ ['ligne_achat_id' => $ligneAchat->id, 'quantite' => 2], ])` ; `app(EmettreAvoirFournisseurAction::class)` ; `->handle(self::auteur(), $premierAvoir)` ; `->handle(self::auteur(), $factureAchat->fresh(), [ ['ligne_achat_id' => $ligneAchat->id, 'quantite' => 3], ])` ; `->handle(self::auteur(), $secondAvoir)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertSame(3, $ligneAchat->fresh()->quantiteRetournableRestante())
2. $this->assertSame(0, $ligneAchat->fresh()->quantiteRetournableRestante())
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_des_retours_fournisseur_un_par_un_retombent_exactement_sur_la_ligne`

- **Ligne** : 411
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(EmettreAvoirFournisseurAction::class)` ; `->handle(self::auteur(), app(CreerAvoirFournisseurAction::class)->handle(self::auteur(), $factureAchat->fresh(), [ ['ligne_achat_id' => $ligneAchat->…` ; `app(CreerAvoirFournisseurAction::class)` ; `->handle(self::auteur(), $factureAchat->fresh(), [ ['ligne_achat_id' => $ligneAchat->id, 'quantite' => 1], ])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertSame(['0.03', '0.02', '0.03', '0.02', '0.03', '0.03', '0.02', '0.03', '0.02', '0.03'], $tvaParRetour)
2. $this->assertSame(['1.30', '0.26', '1.56'], [$factureAchat->total_ht, $factureAchat->total_tva, $factureAchat->total_ttc])
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_second_retour_fournisseur_dune_ligne_remisee_vaut_le_reste_de_la_ligne`

- **Ligne** : 433
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(EmettreAvoirFournisseurAction::class)` ; `->handle(self::auteur(), app(CreerAvoirFournisseurAction::class)->handle(self::auteur(), $factureAchat, [ ['ligne_achat_id' => $ligneAchat->id, 'quan…` ; `app(CreerAvoirFournisseurAction::class)` ; `->handle(self::auteur(), $factureAchat, [ ['ligne_achat_id' => $ligneAchat->id, 'quantite' => 1], ])` ; `->handle(self::auteur(), app(CreerAvoirFournisseurAction::class)->handle(self::auteur(), $factureAchat->fresh(), [ ['ligne_achat_id' => $ligneAchat->…` ; `->handle(self::auteur(), $factureAchat->fresh(), [ ['ligne_achat_id' => $ligneAchat->id, 'quantite' => 1], ])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertSame(['59.99', '12.00', '71.99'], [$factureAchat->total_ht, $factureAchat->total_tva, $factureAchat->total_ttc])
2. $this->assertSame(['30.00', '6.00', '36.00'], [$premier->total_ht, $premier->total_tva, $premier->total_ttc])
3. $this->assertSame(['29.99', '6.00', '35.99'], [$second->total_ht, $second->total_tva, $second->total_ttc])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_deux_brouillons_simultanes_sont_arretes_a_lemission`

- **Ligne** : 457
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerAvoirFournisseurAction::class)` ; `->handle(self::auteur(), $factureAchat, $selection)` ; `app(EmettreAvoirFournisseurAction::class)` ; `->handle(self::auteur(), $brouillonA)` ; `->handle(self::auteur(), $brouillonB)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertSame(['2.36', '0.47', '2.83'], [$factureAchat->total_ht, $factureAchat->total_tva, $factureAchat->total_ttc])
2. $this->assertSame(['1.18', '0.24', '1.42'], [$avoirA->total_ht, $avoirA->total_tva, $avoirA->total_ttc])
3. $this->assertSame(['1.18', '0.23', '1.41'], [$avoirB->total_ht, $avoirB->total_tva, $avoirB->total_ttc])
4. $this->assertSame(['1.18', '0.23', '1.41'], [$avoirB->lignes->sole()->montant_ht, $avoirB->lignes->sole()->montant_tva, $avoirB->lignes->sole()->montant_ttc])
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_brouillon_dont_la_ligne_a_ete_retournee_entre_temps_ne_peut_pas_etre_emis`

- **Ligne** : 475
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerAvoirFournisseurAction::class)` ; `->handle(self::auteur(), $factureAchat, $selection)` ; `app(EmettreAvoirFournisseurAction::class)` ; `->handle(self::auteur(), $brouillonA)` ; `->handle(self::auteur(), $brouillonB)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->expectException(LogicException::class)
2. $this->expectExceptionMessage('a été retournée ou vendue entre-temps : il ne reste que 0 article(s) à retourner.')
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_quantite_a_retourner_non_entiere_est_refusee`

- **Ligne** : 490
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Fournisseur`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerAvoirFournisseurAction::class)` ; `->handle(self::auteur(), $factureAchat, [ ['ligne_achat_id' => $factureAchat->lignes->firstOrFail()->id, 'quantite' => '1.5'], ])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->expectException(InvalidArgumentException::class)
2. $this->expectExceptionMessage("La quantité à retourner doit être un nombre entier d'articles, au moins 1.")
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_meme_ligne_deux_fois_dans_un_avoir_fournisseur_est_refusee`

- **Ligne** : 504
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Fournisseur`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerAvoirFournisseurAction::class)` ; `->handle(self::auteur(), $factureAchat, [ ['ligne_achat_id' => $ligneAchatId, 'quantite' => 2], ['ligne_achat_id' => $ligneAchatId, 'quantite' => 2],…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->expectException(InvalidArgumentException::class)
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_ligne_d_avoir_fournisseur_sans_ligne_d_achat_est_refusee_par_la_base`

- **Ligne** : 524
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Produit`, `Fournisseur` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerAvoirFournisseurAction::class)` ; `->handle(self::auteur(), $factureAchat, [ ['ligne_achat_id' => $ligneAchat->id, 'quantite' => 2], ])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => $avoir->lignes->sole()->replicate()->forceFill(['ligne_achat_id' => null])->save()), QueryException::class)
2. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => LigneAchat::query()->whereKey($ligneAchat->id)->delete()), QueryException::class)
3. $this->assertSame([1, (int) $ligneAchat->id], [$avoir->lignes()->count(), (int) $avoir->lignes()->sole()->ligne_achat_id])
4. $this->assertModelExists($ligneAchat)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_numero_de_l_avoir_du_fournisseur_s_enregistre`

- **Ligne** : 545
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Produit`, `Fournisseur` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerAvoirFournisseurAction::class)` ; `->handle(self::auteur(), $factureAchat, $ligne, 'Erreur de livraison', ' AV-2026-0017 ')` ; `->handle(self::auteur(), $factureAchat, $ligne, 'Erreur de livraison', ' ')` ; `->handle(self::auteur(), $factureAchat, $ligne, 'Erreur de livraison', str_repeat('7', 61))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertSame(['AV-2026-0017', null], [$avecNumero->fresh()->numero_fournisseur, $sansNumero->fresh()->numero_fournisseur])
2. $this->assertThrows(fn () => app(CreerAvoirFournisseurAction::class)->handle(self::auteur(), $factureAchat, $ligne, 'Erreur de livraison', str_repeat('7', 61)), InvalidArgumentException::class, 'Le n° de l\'avoir du fournisseur ne dépasse pas 60 caractères.',)
3. $this->assertSame(2, AvoirFournisseur::query()->count())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_emission_d_un_avoir_fournisseur_s_inscrit_au_journal_d_audit`

- **Ligne** : 570
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Produit`, `Fournisseur` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `app(CreerAvoirFournisseurAction::class)` ; `->handle(self::auteur(), $factureAchat, [ ['ligne_achat_id' => $factureAchat->lignes->sole()->id, 'quantite' => 2], ], 'Produit défectueux', 'AV-2026…` ; `app(EmettreAvoirFournisseurAction::class)` ; `->handle(self::auteur(), $brouillon)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertSame([], $this->entreesDAudit($magasin->societe, ActionAuditee::AvoirFournisseurEmis))
2. $this->assertCount(1, $entrees)
3. $this->assertSame([(int) $magasin->id, (int) self::auteur()->id, CategorieAudit::Operations, $avoir->getMorphClass(), (int) $avoir->id, null], [(int) $entrees[0]->magasin_id, (int) $entrees[0]->auteur_id, $entrees[0]->categorie, $entrees[0]->cible_type, (int) $entrees[0]->cible_id, $entrees[0]->anciennes_valeurs],)
4. $this->assertSame(['avoir' => $avoir->numero, 'facture_achat' => $factureAchat->numero, 'lignes' => [['quantite' => 2, 'reference' => 'CABLE-USB']], 'numero_fournisseur' => 'AV-2026-0017', 'taux' => [['base_ht' => '40.00', 'montant_tva' => '8.00', 'montant_tva_calcule' => '8.00', 'montant_tva_saisi' => null, 'taux_tva' => '20.00']], 'total_ht' => '40.00', 'total_ttc' => '48.00', 'total_tva' => '8.00', 'tva_a_verifier' => false,], $entrees[0]->nouvelles_valeurs)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
