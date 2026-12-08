# `tests/Feature/Stock/GrandLivreEnBaseTest.php`

- **Sort du fichier** : adapter
- **Module** : 5 (5)
- **Objet** : Achats, avoirs des fournisseurs et stock.
- **Tests** : 5 ; **assertions** (développées dans les aides) : 32 ; sorts : adapter 5

## `test_la_base_refuse_de_reecrire_ou_de_supprimer_un_mouvement_du_grand_livre`

- **Ligne** : 107
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp, DataProvider ; fabriques : `Magasin`, `Fournisseur`, `Produit` ; aides : `produitRecu()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `DB::table('mouvements_stock')` ; `DB::statement('SET CONSTRAINTS ALL IMMEDIATE')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('mouvements_stock')->where('id', $mouvement->id)->update([$colonne => $nouvelleValeur])), QueryException::class, 'mouvements_stock : table en ajout seul, modification refusée')
2. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('mouvements_stock')->where('id', $mouvement->id)->delete()), QueryException::class, 'mouvements_stock : table en ajout seul, suppression refusée')
3. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('mouvements_stock')->truncate()), QueryException::class, 'mouvements_stock : table en ajout seul, vidage refusé')
4. $this->assertSame($avant, self::ligne('mouvements_stock', $mouvement->id))
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_stock_d_un_produit_ne_change_que_par_un_mouvement_du_grand_livre`

- **Ligne** : 127
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Fournisseur`, `Client` ; aides : `produitRecu()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `DB::table('produits')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertSame([10, MouvementStock::query()->where('produit_id', $produit->id)->sole()->id], [$produit->stock_quantite, $compte])
2. $this->assertThrows($reecrire($colonnes), QueryException::class, GardesDuStock::REFUS_STOCK_SANS_MOUVEMENT)
3. $this->assertSame($avant, self::ligne('produits', $produit->id))
4. $this->assertSame([10, -3], $variations->all())
5. $this->assertSame([7, MouvementStock::query()->where('produit_id', $produit->id)->max('id')], [$produit->fresh()?->stock_quantite, $produit->fresh()?->getAttribute('dernier_mouvement_stock_id')])
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_base_refuse_un_mouvement_mal_forme`

- **Ligne** : 180
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp, DataProvider ; fabriques : `Magasin`, `Fournisseur` ; aides : `produitRecu()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->retirerLeDeclencheur('mouvements_stock', 'mouvements_stock_justifies')` ; `DB::table('mouvements_stock')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->fail("Le mouvement mal formé est accepté ({$contrainte}).")
2. $this->assertSame('23514', $refus->errorInfo[0] ?? null, $refus->getMessage())
3. $this->assertStringContainsString("\"{$contrainte}\"", (string) ($refus->errorInfo[2] ?? ''))
4. $this->assertSame($avant, $this->instantaneDesTables('mouvements_stock', 'produits'))
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_ligne_de_document_porte_au_moins_un_article`

- **Ligne** : 208
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Fournisseur`, `Client` ; aides : `produitRecu()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerInventaireOuvertureAction::class)` ; `->handle(self::auteur(), [['produit' => ['nom' => 'Carnet A5', 'reference' => 'CARNET-A5', 'prix_vente_ttc' => '4.90', 'taux_tva' => '20'], 'quantite…` ; `app(CreerFactureAction::class)` ; `->handle(self::auteur(), $client, [['produit_id' => $produit->id, 'quantite' => 1]])` ; `app(CreerDevisAction::class)` ; `app(CreerAvoirAction::class)` ; `->handle(self::auteur(), $client, [['ligne_facture_id' => $ticket->lignes->sole()->id, 'quantite' => 1]])` ; `app(CreerFactureAchatAction::class)` ….
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->fail("{$table} accepte une ligne de {$quantite} article(s).")
2. $this->assertSame('23514', $refus->errorInfo[0] ?? null, $refus->getMessage())
3. $this->assertStringContainsString("\"{$table}_quantite_au_moins_1\"", (string) ($refus->errorInfo[2] ?? ''))
4. $this->assertSame($avant, $this->instantaneDesTables(...array_keys($lignes)))
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_ligne_d_un_achat_valide_ne_se_reecrit_pas_sans_son_stock`

- **Ligne** : 253
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Fournisseur`, `Produit` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `DB::statement('SET CONSTRAINTS '.GardesDuStock::COHERENCE_DES_LIGNES.', '.GardesDuStock::COHERENCE_DES_MOUVEMENTS." {$mode}")` ; `DB::table('lignes_achat')` ; `app(ModifierFactureAchatAction::class)` ; `->handle(self::auteur(), $achat->fresh() ?? $achat, $this->fournisseur, [ ['produit_id' => $produit->id, 'quantite' => 8, 'prix_unitaire_ht' => 2], ])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertTrue($controler())
2. $this->assertThrows($this->dansUnPointDeSauvegarde(function () use ($ligne, $controler): void { DB::table('lignes_achat')->where('id', $ligne->id)->update(['quantite' => 50]); $controler(); }), QueryException::class, GardesDuStock::REFUS_ACHAT_SANS_SON_STOCK)
3. $this->assertSame([5, 5], [(int) DB::table('lignes_achat')->where('id', $ligne->id)->value('quantite'), $produit->fresh()?->stock_quantite])
4. $this->assertTrue($controler())
5. $this->assertSame(8, $produit->fresh()?->stock_quantite)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
