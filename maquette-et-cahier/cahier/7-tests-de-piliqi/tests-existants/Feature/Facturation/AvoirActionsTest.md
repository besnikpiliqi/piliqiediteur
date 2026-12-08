# `tests/Feature/Facturation/AvoirActionsTest.php`

- **Sort du fichier** : adapter
- **Module** : 6 (38)
- **Objet** : Ventes, factures, avoirs, paiements, caisse et clôtures.
- **Tests** : 38 ; **assertions** (développées dans les aides) : 188 ; sorts : adapter 38

## `test_creer_un_avoir_total_reprend_toutes_les_lignes_et_totaux_de_la_facture`

- **Ligne** : 49
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFacture($client, $produit, 3)` ; `app(CreerAvoirAction::class)` ; `->handle(self::auteur(), $client, [ ['ligne_facture_id' => $ligneFacture->id, 'quantite' => 3], ], 'Produit défectueux')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (12) :

~~~~~
1. $this->assertSame(StatutAvoir::Brouillon, $avoir->statut)
2. $this->assertSame($client->id, $avoir->client_id)
3. $this->assertSame('Produit défectueux', $avoir->motif)
4. $this->assertSame($facture->total_ht, $avoir->total_ht)
5. $this->assertSame($facture->total_tva, $avoir->total_tva)
6. $this->assertSame($facture->total_ttc, $avoir->total_ttc)
7. $this->assertSame($ligneFacture->id, $ligneAvoir->ligne_facture_id)
8. $this->assertSame($ligneFacture->produit_id, $ligneAvoir->produit_id)
9. $this->assertSame($ligneFacture->quantite, $ligneAvoir->quantite)
10. $this->assertSame($ligneFacture->montant_ttc, $ligneAvoir->montant_ttc)
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_creer_un_avoir_couvrant_deux_factures_differentes_du_meme_client`

- **Ligne** : 78
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFacture($client, $produitA, 2)` ; `$this->emettreFacture($client, $produitB, 1)` ; `app(CreerAvoirAction::class)` ; `->handle(self::auteur(), $client, [ ['ligne_facture_id' => $factureA->lignes->firstOrFail()->id, 'quantite' => 2], ['ligne_facture_id' => $factureB->…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertSame('130.00', $avoir->total_ht)
2. $this->assertCount(2, $avoir->lignes)
3. $this->assertCount(2, $avoir->facturesConcernees())
4. $this->assertTrue($avoir->facturesConcernees()->contains('id', $factureA->id))
5. $this->assertTrue($avoir->facturesConcernees()->contains('id', $factureB->id))
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_impossible_dinclure_une_ligne_dune_facture_dun_autre_client`

- **Ligne** : 102
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFacture($clientB, $produit)` ; `app(CreerAvoirAction::class)` ; `->handle(self::auteur(), $clientA, [ ['ligne_facture_id' => $factureDeB->lignes->firstOrFail()->id, 'quantite' => 1], ])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->expectException(InvalidArgumentException::class)
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_creer_un_avoir_partiel_ne_credite_que_la_quantite_demandee`

- **Ligne** : 121
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFacture($client, $produit, 3)` ; `app(CreerAvoirAction::class)` ; `->handle(self::auteur(), $client, [ ['ligne_facture_id' => $ligneFacture->id, 'quantite' => 1], ], 'Retour partiel')` ; `app(EmettreAvoirAction::class)` ; `->handle(self::auteur(), $avoir)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertSame(1, $ligneAvoir->quantite)
2. $this->assertSame('50.00', $ligneAvoir->montant_ht)
3. $this->assertSame('50.00', $avoir->total_ht)
4. $this->assertSame(3, $ligneFacture->quantiteCreditableRestante())
5. $this->assertSame(2, $ligneFacture->fresh()->quantiteCreditableRestante())
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_creer_un_avoir_ne_touche_pas_encore_au_stock`

- **Ligne** : 145
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFacture($client, $produit, 3)` ; `app(CreerAvoirAction::class)` ; `->handle(self::auteur(), $client, $this->toutesLesLignes($facture))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertSame(7, $produit->fresh()->stock_quantite)
2. $this->assertSame(7, $produit->fresh()->stock_quantite)
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_emettre_un_avoir_lui_attribue_un_numero_et_restaure_le_stock`

- **Ligne** : 157
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFacture($client, $produit, 3)` ; `app(CreerAvoirAction::class)` ; `->handle(self::auteur(), $client, $this->toutesLesLignes($facture))` ; `app(EmettreAvoirAction::class)` ; `->handle(self::auteur(), $avoir)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertSame(StatutAvoir::Emise, $avoir->statut)
2. $this->assertNotNull($avoir->numero)
3. $this->assertNotNull($avoir->date_emission)
4. $this->assertSame(10, $produit->fresh()->stock_quantite)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_emettre_un_avoir_restaure_le_stock_d_un_produit_archive_depuis_la_vente`

- **Ligne** : 176
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFacture($client, $produit, 3)` ; `app(EmettreAvoirAction::class)` ; `->handle(self::auteur(), app(CreerAvoirAction::class)->handle(self::auteur(), $client, $this->toutesLesLignes($facture)))` ; `app(CreerAvoirAction::class)` ; `->handle(self::auteur(), $client, $this->toutesLesLignes($facture))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertSame(10, $produit->fresh()->stock_quantite)
2. $this->assertDatabaseHas('mouvements_stock', ['produit_id' => $produit->id, 'type' => 'retour_client', 'quantite' => 3])
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_emettre_un_avoir_partiel_ne_restaure_que_la_quantite_creditee`

- **Ligne** : 193
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFacture($client, $produit, 3)` ; `app(CreerAvoirAction::class)` ; `->handle(self::auteur(), $client, [ ['ligne_facture_id' => $ligneFacture->id, 'quantite' => 1], ])` ; `app(EmettreAvoirAction::class)` ; `->handle(self::auteur(), $avoir)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->assertSame(8, $produit->fresh()->stock_quantite)
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_emettre_un_avoir_ne_touche_pas_au_stock_dun_produit_sans_suivi`

- **Ligne** : 208
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFacture($client, $produit, 3)` ; `app(CreerAvoirAction::class)` ; `->handle(self::auteur(), $client, $this->toutesLesLignes($facture))` ; `app(EmettreAvoirAction::class)` ; `->handle(self::auteur(), $avoir)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->assertSame(10, $produit->fresh()->stock_quantite)
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_retour_d_un_article_vendu_sans_suivi_du_stock_ne_le_fait_pas_entrer`

- **Ligne** : 225
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFacture($client, $produit, 3)` ; `app(EmettreAvoirAction::class)` ; `->handle(self::auteur(), app(CreerAvoirAction::class)->handle(self::auteur(), $client, $this->toutesLesLignes($facture)))` ; `app(CreerAvoirAction::class)` ; `->handle(self::auteur(), $client, $this->toutesLesLignes($facture))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertSame(0, $produit->fresh()->stock_quantite)
2. $this->assertSame(0, $produit->mouvementsStock()->count())
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_des_retours_successifs_rendent_au_stock_ce_que_la_vente_en_a_sorti`

- **Ligne** : 243
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFacture($client, $produit, 3)` ; `app(EmettreAvoirAction::class)` ; `->handle(self::auteur(), app(CreerAvoirAction::class)->handle(self::auteur(), $client, [['ligne_facture_id' => $ligneFacture->id, 'quantite' => 1]]))` ; `app(CreerAvoirAction::class)` ; `->handle(self::auteur(), $client, [['ligne_facture_id' => $ligneFacture->id, 'quantite' => 1]])` ; `->handle(self::auteur(), app(CreerAvoirAction::class)->handle(self::auteur(), $client, [['ligne_facture_id' => $ligneFacture->id, 'quantite' => 2]]))` ; `->handle(self::auteur(), $client, [['ligne_facture_id' => $ligneFacture->id, 'quantite' => 2]])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertSame(3, $produit->fresh()->stock_quantite)
2. $this->assertSame(0, $facture->quantiteSortieDuStock($produit))
3. $this->assertSame([[$premier->lignes->sole()->id, 1], [$second->lignes->sole()->id, 2]], $produit->mouvementsStock()->where('type', 'retour_client')->orderBy('id')->get()->map(fn ($mouvement): array => [$mouvement->source_id, $mouvement->quantite])->all(),)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_impossible_de_creer_un_avoir_sur_une_facture_en_brouillon`

- **Ligne** : 261
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerFactureAction::class)` ; `->handle(self::auteur(), $client, [ ['produit_id' => $produit->id, 'quantite' => 1], ])` ; `app(CreerAvoirAction::class)` ; `->handle(self::auteur(), $client, $this->toutesLesLignes($facture))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->expectException(LogicException::class)
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_impossible_de_creer_un_avoir_sur_une_facture_deja_corrigee_par_un_avoir_total`

- **Ligne** : 277
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFacture($client, $produit)` ; `app(EnregistrerAvoirAction::class)` ; `->handle(self::auteur(), $client, $this->toutesLesLignes($facture), 'Erreur de saisie')` ; `(new LogicException("La ligne \"{$produit->nom}\" ne peut pas être créditée au-delà de la quantité restante (0)."))` ; `app(CreerAvoirAction::class)` ; `->handle(self::auteur(), $client, $this->toutesLesLignes($facture))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->expectExceptionObject(new LogicException("La ligne \"{$produit->nom}\" ne peut pas être créditée au-delà de la quantité restante (0)."))
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_avoir_melangeant_ticket_et_facture_est_refuse`

- **Ligne** : 295
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFacture($client, $produit)` ; `$this->emettreFacture($client->fresh(), $produit)` ; `(new InvalidArgumentException('Un avoir ne mélange jamais des tickets de caisse et des factures : faites un avoir pour les tickets, et un autre pour …` ; `app(CreerAvoirAction::class)` ; `->handle(self::auteur(), $client, [ ['ligne_facture_id' => $ticket->lignes->firstOrFail()->id, 'quantite' => 1], ['ligne_facture_id' => $facture->lig…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->expectExceptionObject(new InvalidArgumentException('Un avoir ne mélange jamais des tickets de caisse et des factures : faites un avoir pour les tickets, et un autre pour les factures.'))
2. $this->assertSame(0, Avoir::query()->count())
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_impossible_de_crediter_plus_que_la_quantite_facturee`

- **Ligne** : 320
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFacture($client, $produit, 3)` ; `app(CreerAvoirAction::class)` ; `->handle(self::auteur(), $client, [ ['ligne_facture_id' => $ligneFacture->id, 'quantite' => 4], ])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->expectException(LogicException::class)
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_second_avoir_peut_crediter_le_reliquat_dune_ligne_deja_partiellement_creditee`

- **Ligne** : 338
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFacture($client, $produit, 3)` ; `app(CreerAvoirAction::class)` ; `->handle(self::auteur(), $client, [ ['ligne_facture_id' => $ligneFacture->id, 'quantite' => 1], ])` ; `app(EmettreAvoirAction::class)` ; `->handle(self::auteur(), $premierAvoir)` ; `->handle(self::auteur(), $client, [ ['ligne_facture_id' => $ligneFacture->id, 'quantite' => 3], ])` ; `->handle(self::auteur(), $client, [ ['ligne_facture_id' => $ligneFacture->id, 'quantite' => 2], ])` ; `->handle(self::auteur(), $secondAvoir)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertSame(2, $ligneFacture->fresh()->quantiteCreditableRestante())
2. $this->fail('Une LogicException était attendue.')
3. $this->assertSame(0, $ligneFacture->fresh()->quantiteCreditableRestante())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_avoir_encore_en_brouillon_nempeche_pas_den_creer_un_nouveau`

- **Ligne** : 370
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFacture($client, $produit)` ; `app(CreerAvoirAction::class)` ; `->handle(self::auteur(), $client, $this->toutesLesLignes($facture))` ; `->handle(self::auteur(), $client, $this->toutesLesLignes($facture->fresh()))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->assertNotNull($second)
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_impossible_demettre_deux_fois_le_meme_avoir`

- **Ligne** : 386
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFacture($client, $produit)` ; `app(CreerAvoirAction::class)` ; `->handle(self::auteur(), $client, $this->toutesLesLignes($facture))` ; `app(EmettreAvoirAction::class)` ; `->handle(self::auteur(), $avoir)` ; `->handle(self::auteur(), $avoir->fresh())`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->expectException(LogicException::class)
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_brouillon_d_avoir_sans_lignes_ne_s_emet_pas`

- **Ligne** : 404
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(EmettreAvoirAction::class)` ; `->handle(self::auteur(), $brouillon)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertThrows(fn () => app(EmettreAvoirAction::class)->handle(self::auteur(), $brouillon), LogicException::class, 'Impossible d\'émettre un avoir sans lignes : il ne corrige aucun document.',)
2. $this->assertSame([StatutAvoir::Brouillon, null], [$brouillon->fresh()->statut, $brouillon->fresh()->numero])
3. $this->assertDatabaseCount('sequences_documents', 0)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_avoir_ne_credite_jamais_une_ligne_creditee_entre_temps_par_un_autre`

- **Ligne** : 425
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFacture($client, $produit, 1)` ; `app(CreerAvoirAction::class)` ; `->handle(self::auteur(), $client, $this->toutesLesLignes($facture))` ; `app(EmettreAvoirAction::class)` ; `->handle(self::auteur(), $premier)` ; `(new LogicException("La ligne \"{$produit->nom}\" a été créditée entre-temps par un autre avoir : il ne reste que 0 article(s) à créditer."))` ; `->handle(self::auteur(), $second)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->expectExceptionObject(new LogicException("La ligne \"{$produit->nom}\" a été créditée entre-temps par un autre avoir : il ne reste que 0 article(s) à créditer."))
2. $this->assertSame(StatutAvoir::Brouillon, $second->fresh()->statut)
3. $this->assertSame(10, $produit->fresh()->stock_quantite)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_dernier_avoir_emis_sur_une_ligne_en_credite_le_solde_exact_meme_saisi_avant`

- **Ligne** : 452
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(EmettreFactureAction::class)` ; `->handle(self::auteur(), app(CreerFactureAction::class)->handle(self::auteur(), $client, [ ['produit_id' => $produit->id, 'quantite' => 2], ]))` ; `app(CreerFactureAction::class)` ; `->handle(self::auteur(), $client, [ ['produit_id' => $produit->id, 'quantite' => 2], ])` ; `app(CreerAvoirAction::class)` ; `->handle(self::auteur(), $client, [ ['ligne_facture_id' => $ligneFacture->id, 'quantite' => 1], ])` ; `app(EmettreAvoirAction::class)` ; `->handle(self::auteur(), $premier)` ….
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertSame(['33.33', '6.67', '40.00'], [$premier->total_ht, $premier->total_tva, $premier->total_ttc])
2. $this->assertSame(['33.34', '6.66', '40.00'], [$dernier->total_ht, $dernier->total_tva, $dernier->total_ttc])
3. $this->assertSame(['33.34', '6.66', '40.00'], [$ligneAvoir->montant_ht, $ligneAvoir->montant_tva, $ligneAvoir->montant_ttc])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_brouillon_d_avoir_ne_s_emet_plus_apres_la_correction_totale_de_sa_facture`

- **Ligne** : 483
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFacture($client, $produit, 1)` ; `app(CreerAvoirAction::class)` ; `->handle(self::auteur(), $client, $this->toutesLesLignes($facture))` ; `app(EnregistrerAvoirAction::class)` ; `->handle(self::auteur(), $client, $this->toutesLesLignes($facture), 'Erreur de saisie')` ; `(new LogicException("La ligne \"{$produit->nom}\" a été créditée entre-temps par un autre avoir : il ne reste que 0 article(s) à créditer."))` ; `app(EmettreAvoirAction::class)` ; `->handle(self::auteur(), $brouillon)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->expectExceptionObject(new LogicException("La ligne \"{$produit->nom}\" a été créditée entre-temps par un autre avoir : il ne reste que 0 article(s) à créditer."))
2. $this->assertSame(StatutAvoir::Brouillon, $brouillon->fresh()->statut)
3. $this->assertSame(10, $produit->fresh()->stock_quantite)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_enregistrer_un_avoir_le_cree_et_l_emet_d_un_seul_geste`

- **Ligne** : 501
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFacture($client, $produit, 3)` ; `app(EnregistrerAvoirAction::class)` ; `->handle(self::auteur(), $client, $this->toutesLesLignes($facture), 'Produit défectueux')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertSame(StatutAvoir::Emise, $avoir->statut)
2. $this->assertStringStartsWith('AV-', $avoir->numero)
3. $this->assertSame('Produit défectueux', $avoir->motif)
4. $this->assertSame('180.00', $avoir->total_ttc)
5. $this->assertSame(10, $produit->fresh()->stock_quantite)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_echec_d_emission_ne_laisse_aucun_brouillon_d_avoir`

- **Ligne** : 523
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client`, `Produit` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFacture($client, $produit, 3)` ; `app(EnregistrerAvoirAction::class)` ; `->handle(self::auteur(), $client, $this->toutesLesLignes($facture), 'Produit défectueux')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (9) :

~~~~~
1. $this->fail("L'émission aurait dû échouer.")
2. $this->assertSame('Émission impossible.', $exception->getMessage())
3. $this->assertSame(0, Avoir::query()->count())
4. $this->assertSame(0, LigneAvoir::query()->count())
5. $this->assertSame(7, $produit->fresh()->stock_quantite)
6. $this->assertSame(0, $produit->mouvementsStock()->where('type', 'retour_client')->count())
7. $this->assertSame('AV-LYON1-2026-000001', app(EnregistrerAvoirAction::class)->handle(self::auteur(), $client, $this->toutesLesLignes($facture), 'Produit défectueux')->numero)
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_retours_partiels_dun_article_a_40_euros_ttc_creditent_exactement_la_ligne_vendue`

- **Ligne** : 556
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFacture($client, $produit, 2)` ; `app(CreerAvoirAction::class)` ; `->handle(self::auteur(), $client, [ ['ligne_facture_id' => $ligneFacture->id, 'quantite' => 1], ])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertSame('80.00', $facture->total_ttc)
2. $this->assertSame('40.00', $premierRetour->total_ttc)
3. $this->assertSame('33.33', $premierRetour->total_ht)
4. $this->assertSame('6.67', $premierRetour->total_tva)
5. $this->assertSame('40.00', $premierRetour->lignes->firstOrFail()->prix_unitaire_ttc)
6. $this->assertSame(80.0, (float) $premierRetour->total_ttc + (float) $secondRetour->total_ttc)
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_dernier_retour_dune_ligne_ttc_en_credite_le_solde_exact`

- **Ligne** : 584
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFacture($client, $produit, 2)` ; `app(EmettreAvoirAction::class)` ; `->handle(self::auteur(), app(CreerAvoirAction::class)->handle(self::auteur(), $client, [ ['ligne_facture_id' => $ligneFacture->id, 'quantite' => 1], …` ; `app(CreerAvoirAction::class)` ; `->handle(self::auteur(), $client, [ ['ligne_facture_id' => $ligneFacture->id, 'quantite' => 1], ])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertSame(['66.67', '13.33', '80.00'], [$ligneFacture->montant_ht, $ligneFacture->montant_tva, $ligneFacture->montant_ttc])
2. $this->assertSame(['33.33', '6.67', '40.00'], [$premier->total_ht, $premier->total_tva, $premier->total_ttc])
3. $this->assertSame(['33.34', '6.66', '40.00'], [$dernier->total_ht, $dernier->total_tva, $dernier->total_ttc])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_dernier_retour_dune_ligne_remisee_en_credite_le_solde_exact`

- **Ligne** : 613
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(EmettreFactureAction::class)` ; `->handle(self::auteur(), app(CreerFactureAction::class)->handle(self::auteur(), $client, [ ['produit_id' => $produit->id, 'quantite' => 2, 'remise_po…` ; `app(CreerFactureAction::class)` ; `->handle(self::auteur(), $client, [ ['produit_id' => $produit->id, 'quantite' => 2, 'remise_pourcentage' => 15], ])` ; `app(EmettreAvoirAction::class)` ; `->handle(self::auteur(), app(CreerAvoirAction::class)->handle(self::auteur(), $client, [ ['ligne_facture_id' => $ligneFacture->id, 'quantite' => 1], …` ; `app(CreerAvoirAction::class)` ; `->handle(self::auteur(), $client, [ ['ligne_facture_id' => $ligneFacture->id, 'quantite' => 1], ])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertSame(['14.15', '2.83', '16.98'], [$facture->total_ht, $facture->total_tva, $facture->total_ttc])
2. $this->assertSame(['7.07', '1.42', '8.49'], [$premier->total_ht, $premier->total_tva, $premier->total_ttc])
3. $this->assertSame(['7.08', '1.41', '8.49'], [$dernier->total_ht, $dernier->total_tva, $dernier->total_ttc])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_deux_retours_de_la_moitie_d_une_facture_professionnelle_creditent_chacun_la_moitie`

- **Ligne** : 642
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client (professionnel)`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFacture($client, $produit, 1000)` ; `app(EnregistrerAvoirAction::class)` ; `->handle(self::auteur(), $client, [['ligne_facture_id' => $ligneFacture->id, 'quantite' => 500]])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertSame(['833.33', '166.67', '1000.00'], [$facture->total_ht, $facture->total_tva, $facture->total_ttc])
2. $this->assertSame(['416.67', '83.33', '500.00'], [$premier->total_ht, $premier->total_tva, $premier->total_ttc])
3. $this->assertSame(['416.66', '83.34', '500.00'], [$second->total_ht, $second->total_tva, $second->total_ttc])
4. $this->assertSame(0, $facture->fresh()->montantRestantEnCentimes())
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_chaque_article_a_40_euros_rendu_par_un_professionnel_credite_40_euros`

- **Ligne** : 663
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client (professionnel)`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFacture($client, $produit, 2)` ; `app(EnregistrerAvoirAction::class)` ; `->handle(self::auteur(), $client, [['ligne_facture_id' => $ligneFacture->id, 'quantite' => 1]])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertSame(['66.67', '13.33', '80.00'], [$ligneFacture->montant_ht, $ligneFacture->montant_tva, $ligneFacture->montant_ttc])
2. $this->assertSame(['33.33', '6.67', '40.00'], [$premier->total_ht, $premier->total_tva, $premier->total_ttc])
3. $this->assertSame(['33.34', '6.66', '40.00'], [$second->total_ht, $second->total_tva, $second->total_ttc])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_retour_d_une_ligne_ajustee_credite_exactement_ses_montants`

- **Ligne** : 685
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client (professionnel)`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(EmettreFactureAction::class)` ; `->handle(self::auteur(), app(CreerFactureAction::class)->handle(self::auteur(), $client, $produits ->map(fn (Produit $produit): array => ['produit_id…` ; `app(CreerFactureAction::class)` ; `->handle(self::auteur(), $client, $produits ->map(fn (Produit $produit): array => ['produit_id' => $produit->id, 'quantite' => 1]) ->all())` ; `app(EnregistrerAvoirAction::class)` ; `->handle(self::auteur(), $client, [['ligne_facture_id' => $facture->lignes->sortBy('ordre')->firstOrFail()->id, 'quantite' => 1]])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertSame(['0.09', '0.01', '0.10'], [$avoir->total_ht, $avoir->total_tva, $avoir->total_ttc])
2. $this->assertSame(['0.09', '0.01', '0.10'], [$avoir->lignes->sole()->montant_ht, $avoir->lignes->sole()->montant_tva, $avoir->lignes->sole()->montant_ttc])
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_des_avoirs_successifs_d_une_ligne_ne_reportent_pas_leurs_centimes_sur_celui_qui_la_solde`

- **Ligne** : 709
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client (professionnel)`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(EmettreFactureAction::class)` ; `->handle(self::auteur(), app(CreerFactureAction::class)->handle(self::auteur(), $client, [ ['produit_id' => $sachet->id, 'quantite' => 7], ['produit_…` ; `app(CreerFactureAction::class)` ; `->handle(self::auteur(), $client, [ ['produit_id' => $sachet->id, 'quantite' => 7], ['produit_id' => $pile->id, 'quantite' => 6, 'remise_pourcentage'…` ; `app(EnregistrerAvoirAction::class)` ; `->handle(self::auteur(), $client, [['ligne_facture_id' => $ligneId, 'quantite' => 1]])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertSame([['1.65', '0.17', '1.82'], ['11.73', '0.64', '12.37']], [[$sachets->montant_ht, $sachets->montant_tva, $sachets->montant_ttc], [$piles->montant_ht, $piles->montant_tva, $piles->montant_ttc],])
2. $this->assertSame([['0.24', '0.02', '0.26'], ['0.24', '0.02', '0.26'], ['0.23', '0.03', '0.26'], ['0.24', '0.02', '0.26'], ['0.24', '0.02', '0.26'], ['0.23', '0.03', '0.26'], ['0.23', '0.03', '0.26'],], $avoirsDesSachets)
3. $this->assertSame([['1.95', '0.11', '2.06'], ['1.95', '0.11', '2.06'], ['1.95', '0.11', '2.06'], ['1.96', '0.10', '2.06'], ['1.95', '0.11', '2.06'], ['1.97', '0.10', '2.07'],], $avoirsDesPiles)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_quantite_a_crediter_non_entiere_est_refusee`

- **Ligne** : 742
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFacture($client, $produit, 3)` ; `app(CreerAvoirAction::class)` ; `->handle(self::auteur(), $client, [ ['ligne_facture_id' => $ligneFacture->id, 'quantite' => 1.5], ])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->expectException(InvalidArgumentException::class)
2. $this->expectExceptionMessage("La quantité à créditer doit être un nombre entier d'articles, au moins 1.")
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_meme_ligne_deux_fois_dans_un_avoir_est_refusee`

- **Ligne** : 771
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFacture($client, $produit, 2)` ; `app(CreerAvoirAction::class)` ; `->handle(self::auteur(), $client, [ ['ligne_facture_id' => $ligneFacture->id, 'quantite' => 2], ['ligne_facture_id' => $ligneFacture->id, 'quantite' …`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->expectException(InvalidArgumentException::class)
2. $this->expectExceptionMessage("Une même ligne de facture ne peut apparaître qu'une fois dans un avoir.")
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_avoir_sur_un_ticket_est_refuse_apres_la_cloture_de_sa_journee_puis_emis_le_lendemain`

- **Ligne** : 790
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client`, `Produit` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-09 19:00:00'))` ; `$this->travelTo(self::aParis('2026-10-10 00:01:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFacture($client, Produit::factory()->create(['prix_vente_ttc' => 12, 'taux_tva' => 20, 'suivi_stock' => false]))` ; `app(CloturerCaisseAction::class)` ; `->handle(self::auteur(), app(TenantContext::class)->magasin(), Calendrier::deParis()->aujourdhui())` ; `app(TenantContext::class)` ; `app(EnregistrerAvoirAction::class)` ; `->handle(self::auteur(), $client, $retour)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertThrows(fn () => app(EnregistrerAvoirAction::class)->handle(self::auteur(), $client, $retour), LogicException::class, 'La journée du 09/10/2026 est clôturée : les ventes reprennent demain.')
2. $this->assertSame(0, Avoir::query()->count())
3. $this->assertSame(['AV-LYON1-2026-000001', '12.00'], [$avoir->numero, $avoir->total_ttc])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_avoir_sur_une_facture_a_un_professionnel_s_emet_encore_apres_la_cloture_de_la_journee`

- **Ligne** : 808
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client (professionnel)`, `Produit` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-09 19:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFacture($professionnel, Produit::factory()->create(['prix_vente_ttc' => 12, 'taux_tva' => 20, 'suivi_stock' => false]))` ; `app(CloturerCaisseAction::class)` ; `->handle(self::auteur(), app(TenantContext::class)->magasin(), Calendrier::deParis()->aujourdhui())` ; `app(TenantContext::class)` ; `app(EnregistrerAvoirAction::class)` ; `->handle(self::auteur(), $professionnel, [['ligne_facture_id' => $facture->lignes->sole()->id, 'quantite' => 1]])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->assertSame('AV-LYON1-2026-000001', $avoir->numero)
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_avoir_sur_une_facture_reste_hors_des_clotures_meme_si_le_client_devient_particulier`

- **Ligne** : 827
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client (professionnel)`, `Produit` ; horloge : `$this->travelTo(self::aParis('2026-10-08 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-08 19:00:00'))` ; `$this->travelTo(self::aParis('2026-10-09 18:00:00'))` ; `$this->travelTo(self::aParis('2026-10-09 19:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `$this->emettreFacture($client, Produit::factory()->create(['prix_vente_ttc' => 120, 'taux_tva' => 20, 'suivi_stock' => false]))` ; `app(CloturerCaisseAction::class)` ; `->handle(self::auteur(), $magasin, Calendrier::deParis()->aujourdhui())` ; `app(EnregistrerAvoirAction::class)` ; `->handle(self::auteur(), $client, [['ligne_facture_id' => $facture->lignes->sole()->id, 'quantite' => 1]])` ; `->handle(self::auteur(), $magasin, '2026-10-10')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertSame(['FAC-LYON1-2026-000001', 'AV-LYON1-2026-000001', '120.00'], [$facture->numero, $avoir->numero, $avoir->total_ttc])
2. $this->assertSame(0, Avoir::query()->enAttenteDeCloture($magasin->calendrier(), '2026-10-09')->count())
3. $this->assertSame([0, '0.00'], [$cloture->nombre_avoirs, $cloture->total_ttc])
4. $this->assertNull($avoir->fresh()->cloture_caisse_id)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_ticket_dont_le_client_devient_professionnel_reste_dans_sa_cloture_et_son_avoir_attend_le_lendemain`

- **Ligne** : 856
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client`, `Produit` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-09 15:00:00'))` ; `$this->travelTo(self::aParis('2026-10-09 19:00:00'))` ; `$this->travelTo(self::aParis('2026-10-09 19:30:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFacture($client, Produit::factory()->create(['prix_vente_ttc' => 12, 'taux_tva' => 20, 'suivi_stock' => false]))` ; `app(CloturerCaisseAction::class)` ; `->handle(self::auteur(), app(TenantContext::class)->magasin(), Calendrier::deParis()->aujourdhui())` ; `app(TenantContext::class)` ; `app(EnregistrerAvoirAction::class)` ; `->handle(self::auteur(), $client, [['ligne_facture_id' => $ticket->lignes->sole()->id, 'quantite' => 1]])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertSame(['TK-LYON1-2026-000001', 1, '12.00'], [$ticket->numero, $cloture->nombre_ventes, $cloture->total_ttc])
2. $this->assertThrows(fn () => app(EnregistrerAvoirAction::class)->handle(self::auteur(), $client, [['ligne_facture_id' => $ticket->lignes->sole()->id, 'quantite' => 1]]), LogicException::class, 'La journée du 09/10/2026 est clôturée : les ventes reprennent demain.',)
3. $this->assertSame(0, Avoir::query()->count())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_avoir_d_une_facture_professionnelle_attend_l_identite_complete_du_magasin`

- **Ligne** : 883
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Produit`, `Client (professionnel)`, `Client` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFacture($professionnel, $produit)` ; `$this->emettreFacture($particulier, $produit)` ; `$this->reglerLaSociete(app(TenantContext::class)->magasin(), ['raison_sociale' => null, 'immatriculation' => null])` ; `app(TenantContext::class)` ; `app(EnregistrerAvoirAction::class)` ; `->handle(self::auteur(), $professionnel, [['ligne_facture_id' => $facture->lignes->sole()->id, 'quantite' => 1]])` ; `->handle(self::auteur(), $particulier, [['ligne_facture_id' => $ticket->lignes->sole()->id, 'quantite' => 1]])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertThrows(fn () => app(EnregistrerAvoirAction::class)->handle(self::auteur(), $professionnel, [['ligne_facture_id' => $facture->lignes->sole()->id, 'quantite' => 1]]), IdentiteDeLaSocieteIncompleteException::class, 'Pour émettre une facture à un professionnel, complétez d\'abord l\'identité de la société (Administration de la société > Identité) : raison sociale, immatriculation.',)
2. $this->assertSame(0, Avoir::query()->count())
3. $this->assertSame(['AV-LYON1-2026-000001', '12.00'], [$avoir->numero, $avoir->total_ttc])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
