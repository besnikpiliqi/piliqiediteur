# `tests/Feature/Achats/FactureAchatActionsTest.php`

- **Sort du fichier** : adapter
- **Module** : 5 (82)
- **Objet** : Achats, avoirs des fournisseurs et stock.
- **Tests** : 82 ; **assertions** (développées dans les aides) : 394 ; sorts : adapter 82

## `test_creer_une_facture_dachat_calcule_les_lignes_et_les_totaux`

- **Ligne** : 54
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Fournisseur`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerFactureAchatAction::class)` ; `->handle(self::auteur(), $fournisseur, [ ['produit_id' => $produit->id, 'quantite' => 5], ], ['date_facture' => '2026-01-15'])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertSame(StatutFactureAchat::Brouillon, $factureAchat->statut)
2. $this->assertNull($factureAchat->numero)
3. $this->assertSame('100.00', $factureAchat->total_ht)
4. $this->assertSame('120.00', $factureAchat->total_ttc)
5. $this->assertSame(0, $produit->fresh()->stock_quantite, 'Un brouillon ne doit avoir aucun impact sur le stock.')
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_achat_part_toujours_du_pu_ht`

- **Ligne** : 76
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Fournisseur`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerFactureAchatAction::class)` ; `->handle(self::auteur(), $fournisseur, [ ['produit_id' => $produit->id, 'quantite' => 3, 'prix_unitaire_ht' => 8.33], ['produit_id' => $jamaisAchete-…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertSame(['8.33', '24.99', '5.00', '29.99'], [$ligneSaisie->prix_unitaire_ht, $ligneSaisie->montant_ht, $ligneSaisie->montant_tva, $ligneSaisie->montant_ttc])
2. $this->assertSame(['5.00', '5.00', '1.00', '6.00'], [$ligneCatalogue->prix_unitaire_ht, $ligneCatalogue->montant_ht, $ligneCatalogue->montant_tva, $ligneCatalogue->montant_ttc])
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_nouveau_produit_sans_pu_ht_est_refuse`

- **Ligne** : 93
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Fournisseur` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `(new InvalidArgumentException('Une ligne d\'achat doit fournir prix_unitaire_ht.'))` ; `app(CreerFactureAchatAction::class)` ; `->handle(self::auteur(), Fournisseur::factory()->create(), [ ['produit' => ['nom' => 'Coque', 'taux_tva' => 20], 'quantite' => 1], ], ['date_facture'…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->expectExceptionObject(new InvalidArgumentException('Une ligne d\'achat doit fournir prix_unitaire_ht.'))
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_tva_dune_ligne_au_prix_ht_se_calcule_sur_son_total_ht`

- **Ligne** : 107
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Fournisseur`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerFactureAchatAction::class)` ; `->handle(self::auteur(), $fournisseur, [ ['produit_id' => $coque->id, 'quantite' => 10, 'prix_unitaire_ht' => '1.18'], ['produit_id' => $ecran->id, '…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertSame(['11.80', '2.36', '14.16'], [$coques->montant_ht, $coques->montant_tva, $coques->montant_ttc])
2. $this->assertSame(['168.25', '33.65', '201.90'], [$ecrans->montant_ht, $ecrans->montant_tva, $ecrans->montant_ttc])
3. $this->assertSame(['180.05', '36.01', '216.06'], [$factureAchat->total_ht, $factureAchat->total_tva, $factureAchat->total_ttc])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_ligne_sans_produit_est_refusee`

- **Ligne** : 125
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Fournisseur` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `(new InvalidArgumentException('Chaque ligne d\'une facture d\'achat doit référencer un produit du catalogue, existant ou nouveau.'))` ; `app(CreerFactureAchatAction::class)` ; `->handle(self::auteur(), $fournisseur, [ ['quantite' => 5], ], ['date_facture' => '2026-01-15'])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->expectExceptionObject(new InvalidArgumentException('Chaque ligne d\'une facture d\'achat doit référencer un produit du catalogue, existant ou nouveau.'))
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_facture_d_achat_sans_ligne_est_refusee`

- **Ligne** : 139
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Fournisseur`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerFactureAchatAction::class)` ; `->handle(self::auteur(), $fournisseur, [], ['date_facture' => '2026-01-15'])` ; `->handle(self::auteur(), $fournisseur, [ ['produit_id' => Produit::factory()->create(['taux_tva' => 20])->id, 'quantite' => 1, 'prix_unitaire_ht' => …` ; `app(ModifierFactureAchatAction::class)` ; `->handle(self::auteur(), $brouillon, $fournisseur, [], ['date_facture' => '2026-01-15'])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertThrows(fn () => app(CreerFactureAchatAction::class)->handle(self::auteur(), $fournisseur, [], ['date_facture' => '2026-01-15']), InvalidArgumentException::class, 'Une facture d\'achat doit contenir au moins une ligne.',)
2. $this->assertSame(0, FactureAchat::query()->count())
3. $this->assertThrows(fn () => app(ModifierFactureAchatAction::class)->handle(self::auteur(), $brouillon, $fournisseur, [], ['date_facture' => '2026-01-15']), InvalidArgumentException::class, 'Une facture d\'achat doit contenir au moins une ligne.',)
4. $this->assertSame(1, $brouillon->lignes()->count())
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_brouillon_ne_cree_aucun_produit`

- **Ligne** : 167
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Fournisseur` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerFactureAchatAction::class)` ; `->handle(self::auteur(), Fournisseur::factory()->create(), [$this->ligneDuCableUsbC()], ['date_facture' => '2026-01-15'])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertSame(0, Produit::withTrashed()->count())
2. $this->assertNull($ligne->produit_id)
3. $this->assertSame(['Câble USB-C', 'CBL-USBC', '0.47', '1.41', '0.28', '1.69'], [$ligne->description, $ligne->reference, $ligne->prix_unitaire_ht, $ligne->montant_ht, $ligne->montant_tva, $ligne->montant_ttc])
4. $this->assertSame(['reference' => 'CBL-USBC', 'nom' => 'Câble USB-C', 'prix_vente_ttc' => '10.00', 'taux_tva' => '20.00', 'suivi_stock' => true, 'seuil_alerte' => 2], $ligne->nouveau_produit,)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_validation_cree_le_nouveau_produit_chez_le_fournisseur_de_la_facture`

- **Ligne** : 187
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Fournisseur` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerFactureAchatAction::class)` ; `->handle(self::auteur(), $fournisseur, [$this->ligneDuCableUsbC()], ['date_facture' => '2026-01-15'])` ; `app(ValiderFactureAchatAction::class)` ; `->handle(self::auteur(), $factureAchat)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertSame(['Câble USB-C', 'CBL-USBC', $fournisseur->id, 2], [$produit->nom, $produit->reference, $produit->fournisseur_id, $produit->seuil_alerte])
2. $this->assertSame(['0.4700', '10.00', 3], [$produit->cmup_ht, $produit->prix_vente_ttc, $produit->stock_quantite])
3. $this->assertSame([$produit->id, 'CBL-USBC', null], [$ligne->produit_id, $ligne->reference, $ligne->nouveau_produit])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_brouillon_supprime_ne_laisse_aucun_produit`

- **Ligne** : 205
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Fournisseur` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerFactureAchatAction::class)` ; `->handle(self::auteur(), Fournisseur::factory()->create(), [ ['produit' => ['nom' => 'Coque', 'prix_vente_ttc' => 15, 'taux_tva' => 20], 'quantite' =…` ; `app(TenantContext::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertSame([0, 0], [Produit::withTrashed()->count(), LigneAchat::query()->count()])
2. $this->assertFalse(SequenceDocument::query()->where('magasin_id', app(TenantContext::class)->id())->exists())
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_brouillon_lu_avant_sa_validation_ne_se_supprime_plus_une_fois_valide`

- **Ligne** : 224
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Fournisseur` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerFactureAchatAction::class)` ; `->handle(self::auteur(), Fournisseur::factory()->create(), [ ['produit' => ['nom' => 'Coque', 'prix_vente_ttc' => 15, 'taux_tva' => 20], 'quantite' =…` ; `app(ValiderFactureAchatAction::class)` ; `->handle(self::auteur(), $factureAchat)` ; `app(SupprimerFactureAchatAction::class)` ; `->handle(self::auteur(), $copie)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertThrows(fn () => app(SupprimerFactureAchatAction::class)->handle(self::auteur(), $copie), LogicException::class, FactureAchat::REFUS_VALIDEE)
2. $this->assertThrows(fn () => $copie->delete(), LogicException::class, FactureAchat::REFUS_VALIDEE)
3. $this->assertSame(StatutFactureAchat::Validee, $validee->statut)
4. $this->assertNotNull($validee->numero)
5. $this->assertSame(1, LigneAchat::query()->where('facture_achat_id', $validee->id)->count())
6. $this->assertSame(2, Produit::query()->where('nom', 'Coque')->sole()->stock_quantite)
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_brouillon_deja_supprime_est_refuse_par_chaque_geste`

- **Ligne** : 247
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Fournisseur` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerFactureAchatAction::class)` ; `->handle(self::auteur(), $fournisseur, [ ['produit' => ['nom' => 'Coque', 'prix_vente_ttc' => 15, 'taux_tva' => 20], 'quantite' => 2, 'prix_unitaire_…` ; `app(SupprimerFactureAchatAction::class)` ; `->handle(self::auteur(), $factureAchat)` ; `->handle(self::auteur(), $copie)` ; `app(ModifierFactureAchatAction::class)` ; `->handle(self::auteur(), $copie, $fournisseur, [['produit' => ['nom' => 'Coque', 'prix_vente_ttc' => 15, 'taux_tva' => 20], 'quantite' => 3, 'prix_un…` ; `app(ValiderFactureAchatAction::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertThrows(fn () => app(SupprimerFactureAchatAction::class)->handle(self::auteur(), $copie), LogicException::class, FactureAchat::REFUS_INTROUVABLE)
2. $this->assertThrows(fn () => $copie->delete(), LogicException::class, FactureAchat::REFUS_INTROUVABLE)
3. $this->assertThrows(fn () => app(ModifierFactureAchatAction::class)->handle(self::auteur(), $copie, $fournisseur, [['produit' => ['nom' => 'Coque', 'prix_vente_ttc' => 15, 'taux_tva' => 20], 'quantite' => 3, 'prix_unitaire_ht' => 2]]), LogicException::class, FactureAchat::REFUS_INTROUVABLE)
4. $this->assertThrows(fn () => app(ValiderFactureAchatAction::class)->handle(self::auteur(), $copie), LogicException::class, FactureAchat::REFUS_INTROUVABLE)
5. $this->assertSame([0, 0, 0], [FactureAchat::query()->count(), Produit::withTrashed()->count(), MouvementStock::query()->count()])
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_nouveau_produit_sans_prix_de_vente_prend_celui_du_bareme`

- **Ligne** : 272
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Fournisseur` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `app(CreerFactureAchatAction::class)` ; `->handle(self::auteur(), Fournisseur::factory()->create(), [ ['produit' => ['nom' => 'Coque', 'taux_tva' => 20], 'quantite' => 1, 'prix_unitaire_ht' …` ; `app(ValiderFactureAchatAction::class)` ; `->handle(self::auteur(), $factureAchat)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertSame('42.00', $factureAchat->lignes->sole()->nouveau_produit['prix_vente_ttc'])
2. $this->assertSame('42.00', Produit::query()->sole()->prix_vente_ttc)
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_nouveau_produit_sans_prix_au_brouillon_prend_le_bareme_active_avant_sa_validation`

- **Ligne** : 290
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Fournisseur` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerFactureAchatAction::class)` ; `->handle(self::auteur(), Fournisseur::factory()->create(), [ ['produit' => ['nom' => 'Coque', 'taux_tva' => 20], 'quantite' => 1, 'prix_unitaire_ht' …` ; `app(TenantContext::class)` ; `app(ValiderFactureAchatAction::class)` ; `->handle(self::auteur(), $factureAchat)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertNull($factureAchat->lignes->sole()->nouveau_produit['prix_vente_ttc'] ?? null)
2. $this->assertSame('42.00', Produit::query()->sole()->prix_vente_ttc)
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_chaque_formule_d_arrondi_donne_le_prix_de_vente_d_un_nouveau_produit`

- **Ligne** : 323
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp, DataProvider ; fabriques : `Magasin`, `Fournisseur` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `app(CreerFactureAchatAction::class)` ; `->handle(self::auteur(), Fournisseur::factory()->create(), [ ['produit' => ['nom' => 'Coque', 'taux_tva' => 20], 'quantite' => 1, 'prix_unitaire_ht' …` ; `app(ValiderFactureAchatAction::class)` ; `->handle(self::auteur(), $factureAchat)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertSame([$prixDeLaCoque, $prixDuCable], $factureAchat->lignes()->orderBy('ordre')->get()->map(fn (LigneAchat $ligne): mixed => $ligne->nouveau_produit['prix_vente_ttc'])->all())
2. $this->assertSame(['Coque' => $prixDeLaCoque, 'Câble' => $prixDuCable], Produit::query()->pluck('prix_vente_ttc', 'nom')->all())
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_nouveau_produit_sans_suivi_de_stock_nait_chez_le_fournisseur_a_son_cout_avec_sa_reference`

- **Ligne** : 347
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Fournisseur` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerFactureAchatAction::class)` ; `->handle(self::auteur(), $fournisseur, [ ['produit' => ['nom' => 'Abonnement', 'prix_vente_ttc' => 12, 'taux_tva' => 20, 'suivi_stock' => false], 'qu…` ; `app(ValiderFactureAchatAction::class)` ; `->handle(self::auteur(), $factureAchat)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertNotNull($produit->reference)
2. $this->assertSame([$fournisseur->id, '3.5000', $produit->reference], [$produit->fournisseur_id, $produit->cmup_ht, $factureAchat->lignes()->sole()->reference])
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_lignes_d_achat_se_rangent_dans_leur_ordre_quelles_que_soient_leurs_cles`

- **Ligne** : 365
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Fournisseur` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerFactureAchatAction::class)` ; `->handle(self::auteur(), Fournisseur::factory()->create(), [ 'z9' => ['produit' => ['nom' => 'Livre', 'prix_vente_ttc' => 12, 'taux_tva' => 20], 'qua…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->assertSame([['Livre', 0], ['Coque', 1]], $factureAchat->lignes()->orderBy('ordre')->get()->map(fn ($ligne): array => [$ligne->description, $ligne->ordre])->all())
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_nouveau_produit_sans_taux_prend_celui_de_sa_ligne_sinon_celui_du_magasin`

- **Ligne** : 379
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Fournisseur` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerFactureAchatAction::class)` ; `->handle(self::auteur(), Fournisseur::factory()->create(), [ ['produit' => ['nom' => 'Livre', 'prix_vente_ttc' => 12], 'quantite' => 1, 'prix_unitair…` ; `app(ValiderFactureAchatAction::class)` ; `->handle(self::auteur(), $factureAchat)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->assertSame(['Coque' => '20.00', 'Livre' => '5.50'], Produit::query()->orderBy('nom')->pluck('taux_tva', 'nom')->all())
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_bareme_part_du_cout_exact_sans_larrondir`

- **Ligne** : 397
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Fournisseur` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `app(CreerFactureAchatAction::class)` ; `->handle(self::auteur(), Fournisseur::factory()->create(), [ ['produit' => ['nom' => 'Câble', 'taux_tva' => 20], 'quantite' => 1, 'prix_unitaire_ht' …` ; `app(ValiderFactureAchatAction::class)` ; `->handle(self::auteur(), $factureAchat)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertSame('14.40', $factureAchat->lignes->sole()->nouveau_produit['prix_vente_ttc'])
2. $this->assertSame('14.40', Produit::query()->sole()->prix_vente_ttc)
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_nouveau_produit_sans_prix_de_vente_bloque_la_validation`

- **Ligne** : 416
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Fournisseur` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerFactureAchatAction::class)` ; `->handle(self::auteur(), Fournisseur::factory()->create(), [ ['produit' => ['nom' => 'Coque', 'taux_tva' => 20], 'quantite' => 1, 'prix_unitaire_ht' …` ; `app(ValiderFactureAchatAction::class)` ; `->handle(self::auteur(), $factureAchat)` ; `app(TenantContext::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertThrows(fn () => app(ValiderFactureAchatAction::class)->handle(self::auteur(), $factureAchat), LogicException::class, 'Indiquez le prix de vente TTC du nouveau produit « Coque » avant de valider la facture d\'achat.',)
2. $this->assertSame([StatutFactureAchat::Brouillon, null], [$factureAchat->fresh()->statut, $factureAchat->fresh()->numero])
3. $this->assertSame(0, Produit::withTrashed()->count())
4. $this->assertFalse(SequenceDocument::query()->where('magasin_id', app(TenantContext::class)->id())->exists())
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_reference_prise_entre_temps_bloque_la_validation`

- **Ligne** : 438
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Fournisseur`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerFactureAchatAction::class)` ; `->handle(self::auteur(), Fournisseur::factory()->create(), [ ['produit' => ['nom' => 'Câble', 'reference' => 'CBL-1', 'prix_vente_ttc' => 10, 'taux_t…` ; `app(ValiderFactureAchatAction::class)` ; `->handle(self::auteur(), $factureAchat)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertThrows(fn () => app(ValiderFactureAchatAction::class)->handle(self::auteur(), $factureAchat), InvalidArgumentException::class, 'La référence « CBL-1 » est déjà celle d\'un autre produit.',)
2. $this->assertSame([$produitDeLEntreTemps->id], Produit::withTrashed()->pluck('id')->all())
3. $this->assertSame([StatutFactureAchat::Brouillon, null], [$factureAchat->fresh()->statut, $factureAchat->lignes()->sole()->produit_id])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_nouveau_produit_ne_reprend_pas_une_reference_deja_prise`

- **Ligne** : 459
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Produit (trashed)`, `Fournisseur` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerFactureAchatAction::class)` ; `->handle(self::auteur(), Fournisseur::factory()->create(), [ ['produit' => ['nom' => 'Câble', 'reference' => 'cbl-1', 'prix_vente_ttc' => 10, 'taux_t…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertThrows(fn () => app(CreerFactureAchatAction::class)->handle(self::auteur(), Fournisseur::factory()->create(), [['produit' => ['nom' => 'Câble', 'reference' => 'cbl-1', 'prix_vente_ttc' => 10, 'taux_tva' => 20], 'quantite' => 3, 'prix_unitaire_ht' => 1],], ['date_facture' => '2026-01-15']), InvalidArgumentException::class, 'La référence « cbl-1 » est déjà celle d\'un autre produit.',)
2. $this->assertSame(0, FactureAchat::query()->count())
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_deux_nouveaux_produits_d_une_facture_ne_portent_pas_la_meme_reference`

- **Ligne** : 474
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Fournisseur` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerFactureAchatAction::class)` ; `->handle(self::auteur(), Fournisseur::factory()->create(), [ ['produit' => ['nom' => 'Câble noir', 'reference' => 'CBL-1', 'prix_vente_ttc' => 10, 't…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertThrows(fn () => app(CreerFactureAchatAction::class)->handle(self::auteur(), Fournisseur::factory()->create(), [['produit' => ['nom' => 'Câble noir', 'reference' => 'CBL-1', 'prix_vente_ttc' => 10, 'taux_tva' => 20], 'quantite' => 3, 'prix_unitaire_ht' => 1], ['produit' => ['nom' => 'Câble blanc', 'reference' => 'cbl-1', 'prix_vente_ttc' => 10, 'taux_tva' => 20], 'quantite' => 3, 'prix_unitaire_ht' => 1],], ['date_facture' => '2026-01-15']), InvalidArgumentException::class, 'Deux nouveaux produits de cette facture d\'achat ont la même référence « cbl-1 ».',)
2. $this->assertSame(0, FactureAchat::query()->count())
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_nouveau_produit_ne_prend_pas_la_reference_donnee_a_un_produit_existant_de_la_facture`

- **Ligne** : 496
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp, DataProvider ; fabriques : `Magasin`, `Produit`, `Fournisseur` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerFactureAchatAction::class)` ; `->handle(self::auteur(), Fournisseur::factory()->create(), $nouveauProduitDAbord ? $lignes : array_reverse($lignes), ['date_facture' => '2026-01-15'])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertThrows(fn () => app(CreerFactureAchatAction::class)->handle(self::auteur(), Fournisseur::factory()->create(), $nouveauProduitDAbord ? $lignes : array_reverse($lignes), ['date_facture' => '2026-01-15']), InvalidArgumentException::class, 'La référence « X-1 » est déjà celle d\'un autre produit.',)
2. $this->assertSame('OLD-1', $existant->fresh()->reference)
3. $this->assertSame(0, FactureAchat::query()->count())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_references_automatiques_suivent_l_ordre_des_validations`

- **Ligne** : 529
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Fournisseur` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerFactureAchatAction::class)` ; `->handle(self::auteur(), $fournisseur, [ ['produit' => ['nom' => 'Coque', 'prix_vente_ttc' => 15, 'taux_tva' => 20], 'quantite' => 1, 'prix_unitaire_…` ; `->handle(self::auteur(), $fournisseur, [ ['produit' => ['nom' => 'Câble', 'prix_vente_ttc' => 10, 'taux_tva' => 20], 'quantite' => 1, 'prix_unitaire_…` ; `app(ValiderFactureAchatAction::class)` ; `->handle(self::auteur(), $secondBrouillon)` ; `->handle(self::auteur(), $premierBrouillon)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->assertSame(['PRD-000001', 'PRD-000002'], [Produit::query()->where('nom', 'Câble')->value('reference'), Produit::query()->where('nom', 'Coque')->value('reference')],)
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_facture_dachat_refusee_ne_laisse_aucun_produit_derriere_elle`

- **Ligne** : 548
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Fournisseur` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerFactureAchatAction::class)` ; `->handle(self::auteur(), $fournisseur, [ ['produit' => ['nom' => 'Câble USB-C', 'prix_vente_ttc' => 10, 'taux_tva' => 20], 'quantite' => 3, 'prix_uni…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->fail('Une quantité nulle doit être refusée.')
2. $this->assertSame(0, Produit::query()->count())
3. $this->assertSame(0, FactureAchat::query()->count())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_ligne_corrige_la_fiche_de_son_produit`

- **Ligne** : 568
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Fournisseur`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerFactureAchatAction::class)` ; `->handle(self::auteur(), $fournisseur, [ ['produit_id' => $produit->id, 'produit' => ['nom' => 'Écran OLED', 'reference' => null, 'prix_vente_ttc' =>…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->assertSame(['Écran OLED', 'ECR-1', '120.00'], [$produit->nom, $produit->reference, $produit->prix_vente_ttc])
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_fiche_dun_produit_recu_par_api_garde_ce_que_son_fournisseur_en_dit`

- **Ligne** : 587
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Fournisseur`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerFactureAchatAction::class)` ; `->handle(self::auteur(), $fournisseur, [['produit_id' => $produit->id, 'quantite' => 1]], ['source' => SourceFactureAchat::Api])` ; `->handle(self::auteur(), $fournisseur, [ ['produit_id' => $produit->id, 'produit' => ['nom' => 'Ecran', 'prix_vente_ttc' => 110], 'quantite' => 1], ]…` ; `->handle(self::auteur(), $fournisseur, [ ['produit_id' => $produit->id, 'produit' => ['nom' => 'Écran (nom du fournisseur)'], 'quantite' => 1], ], ['…` ; `(new LogicException('Le produit « Écran (nom du fournisseur) » vient d\'une facture d\'achat récupérée automatiquement : ses informations fournisseur…` ; `->handle(self::auteur(), $fournisseur, [ ['produit_id' => $produit->id, 'produit' => ['nom' => 'Écran renommé'], 'quantite' => 1], ], ['date_facture'…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertSame('110.00', $produit->fresh()->prix_vente_ttc)
2. $this->assertSame('Écran (nom du fournisseur)', $produit->fresh()->nom, 'La source elle-même peut encore corriger le produit.')
3. $this->expectExceptionObject(new LogicException('Le produit « Écran (nom du fournisseur) » vient d\'une facture d\'achat récupérée automatiquement : ses informations fournisseur ne se modifient pas.'))
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_sans_droit_de_modifier_les_produits_une_ligne_ne_corrige_pas_leur_fiche`

- **Ligne** : 615
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Produit`, `Fournisseur` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterUnMembreQuiSaisitLesAchats([PermissionRegistry::PRODUIT_CREATE])`.
- **Geste** : `app(CreerFactureAchatAction::class)` ; `->handle(self::auteur(), Fournisseur::factory()->create(), [ ['produit_id' => $produit->id, 'produit' => ['prix_vente_ttc' => '1.00'], 'quantite' => …`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FactureAchatActionsTest::connecterUnMembreQuiSaisitLesAchats() → TestCase::ouvrirUneSociete()
2. $this->fail('La fiche du produit ne doit pas être corrigée sans le droit de la modifier.')
3. $this->assertSame('Vous ne pouvez pas modifier la fiche du produit « Écran iPhone 13 » : seule la ligne se modifie ici.', $exception->getMessage())
4. $this->assertSame('150.00', $produit->fresh()->prix_vente_ttc)
5. $this->assertSame(0, FactureAchat::query()->count())
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_sans_droit_de_creer_des_produits_une_ligne_ne_cree_pas_de_produit`

- **Ligne** : 637
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Fournisseur` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterUnMembreQuiSaisitLesAchats([PermissionRegistry::PRODUIT_UPDATE])`.
- **Geste** : `app(CreerFactureAchatAction::class)` ; `->handle(self::auteur(), Fournisseur::factory()->create(), [ ['produit' => ['nom' => 'Câble USB-C', 'prix_vente_ttc' => 10, 'taux_tva' => 20], 'quant…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FactureAchatActionsTest::connecterUnMembreQuiSaisitLesAchats() → TestCase::ouvrirUneSociete()
2. $this->fail('Aucun produit ne doit être créé sans le droit d\'en créer.')
3. $this->assertSame('Vous ne pouvez pas créer de produit : « Câble USB-C » ne peut être saisi que par une personne autorisée à créer des produits.', $exception->getMessage())
4. $this->assertSame(0, Produit::query()->count())
5. $this->assertSame(0, FactureAchat::query()->count())
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_sans_droit_de_creer_des_produits_un_membre_corrige_le_brouillon_qui_garde_le_nouveau_produit_d_un_collegue_sans_pouvoir_le_valider`

- **Ligne** : 663
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin` ; aides : `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ModifierFactureAchatAction::class)` ; `->handle(self::auteur(), $brouillon, $fournisseur, $lignes)` ; `app(ValiderFactureAchatAction::class)` ; `->handle(self::auteur(), $brouillon)` ; `->handle($this->proprietaireDe($brouillon->magasin), $brouillon)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FactureAchatActionsTest::brouillonDuProprietaireAvecUnNouveauProduitPuisUnMembreSansDroitDeCreer() → TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => app(ValiderFactureAchatAction::class)->handle(self::auteur(), $brouillon), AuthorizationException::class, 'Valider cette facture crée de nouveaux produits : il faut aussi le droit de créer des produits.',)
3. $this->assertSame([StatutFactureAchat::Brouillon, null, 0], [$brouillon->fresh()->statut, $brouillon->fresh()->numero, $existant->fresh()->stock_quantite])
4. $this->assertSame(0, Produit::query()->where('nom', 'Coque')->count())
5. $this->assertSame([$fournisseur->id, '3.0000', '15.00', 4], [$coque->fournisseur_id, $coque->cmup_ht, $coque->prix_vente_ttc, $coque->stock_quantite])
6. $this->assertSame(2, $existant->fresh()->stock_quantite)
7. $this->assertSame(['16.00', '3.20', '19.20'], [$brouillon->total_ht, $brouillon->total_tva, $brouillon->total_ttc])
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_sans_droit_de_creer_des_produits_une_fiche_nouvelle_ou_changee_est_refusee`

- **Ligne** : 694
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp, DataProvider ; fabriques : `Magasin` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ModifierFactureAchatAction::class)` ; `->handle(self::auteur(), $brouillon, $fournisseur, $modification($lignes))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FactureAchatActionsTest::brouillonDuProprietaireAvecUnNouveauProduitPuisUnMembreSansDroitDeCreer() → TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => app(ModifierFactureAchatAction::class)->handle(self::auteur(), $brouillon, $fournisseur, $modification($lignes)), LogicException::class, 'Vous ne pouvez pas créer de produit : « Coque » ne peut être saisi que par une personne autorisée à créer des produits.',)
3. $this->assertSame([[1, null], [4, '15.00']], $brouillon->lignes()->orderBy('ordre')->get()->map(fn (LigneAchat $ligne): array => [$ligne->quantite, $ligne->nouveau_produit['prix_vente_ttc'] ?? null])->all(),)
4. $this->assertSame(1, Produit::query()->count())
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_valider_une_facture_qui_cree_des_produits_exige_le_droit_de_creer_des_produits`

- **Ligne** : 728
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Fournisseur` ; aides : `ouvrirUneSociete()`, `proprietaireDe()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerFactureAchatAction::class)` ; `->handle($this->proprietaireDe($magasin), Fournisseur::factory()->create(), [ ['produit' => ['nom' => 'Câble USB-C', 'prix_vente_ttc' => 10, 'taux_tv…` ; `app(ValiderFactureAchatAction::class)` ; `->handle($membre, $brouillon)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => app(ValiderFactureAchatAction::class)->handle($membre, $brouillon), AuthorizationException::class, 'Valider cette facture crée de nouveaux produits : il faut aussi le droit de créer des produits.',)
3. $this->assertSame([StatutFactureAchat::Brouillon, null], [$brouillon->fresh()->statut, $brouillon->fresh()->numero])
4. $this->assertSame(0, Produit::query()->count())
5. $this->assertSame(0, MouvementStock::query()->count())
6. $this->assertFalse(SequenceDocument::query()->where('magasin_id', $magasin->id)->exists())
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_valider_une_facture_sans_nouveau_produit_n_exige_pas_le_droit_de_creer_des_produits`

- **Ligne** : 753
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Produit`, `Fournisseur` ; aides : `ouvrirUneSociete()`, `proprietaireDe()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerFactureAchatAction::class)` ; `->handle($this->proprietaireDe($magasin), Fournisseur::factory()->create(), [ ['produit_id' => $produit->id, 'quantite' => 3, 'prix_unitaire_ht' => 2…` ; `app(ValiderFactureAchatAction::class)` ; `->handle($membre, $brouillon)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame(StatutFactureAchat::Validee, $brouillon->fresh()->statut)
3. $this->assertSame(3, $produit->fresh()->stock_quantite)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_quantite_achetee_non_entiere_est_refusee`

- **Ligne** : 768
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Fournisseur`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerFactureAchatAction::class)` ; `->handle(self::auteur(), $fournisseur, [ ['produit_id' => $produit->id, 'quantite' => '2.5'], ], ['date_facture' => '2026-01-15'])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->expectException(InvalidArgumentException::class)
2. $this->expectExceptionMessage("La quantité doit être un nombre entier d'articles, au moins 1.")
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_valider_une_facture_dachat_lui_attribue_un_numero_et_incremente_le_stock`

- **Ligne** : 781
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Fournisseur`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerFactureAchatAction::class)` ; `->handle(self::auteur(), $fournisseur, [ ['produit_id' => $produit->id, 'quantite' => 5], ], ['date_facture' => '2026-01-15'])` ; `app(ValiderFactureAchatAction::class)` ; `->handle(self::auteur(), $factureAchat)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertSame(StatutFactureAchat::Validee, $factureAchat->statut)
2. $this->assertNotNull($factureAchat->numero)
3. $this->assertNotNull($factureAchat->date_validation)
4. $this->assertSame(8, $produit->fresh()->stock_quantite)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_chaque_reception_recalcule_le_cout_moyen_pondere_du_stock`

- **Ligne** : 802
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Fournisseur`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ValiderFactureAchatAction::class)` ; `->handle(self::auteur(), app(CreerFactureAchatAction::class)->handle(self::auteur(), $fournisseur, [ ['produit_id' => $produit->id, 'quantite' => 10,…` ; `app(CreerFactureAchatAction::class)` ; `->handle(self::auteur(), $fournisseur, [ ['produit_id' => $produit->id, 'quantite' => 10, 'prix_unitaire_ht' => 7], ], ['date_facture' => '2026-01-15…` ; `->handle(self::auteur(), app(CreerFactureAchatAction::class)->handle(self::auteur(), $fournisseur, [ ['produit_id' => $produit->id, 'quantite' => 20,…` ; `->handle(self::auteur(), $fournisseur, [ ['produit_id' => $produit->id, 'quantite' => 20, 'prix_unitaire_ht' => 7.6], ], ['date_facture' => '2026-01-…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertSame('6.0000', $produit->fresh()->cmup_ht)
2. $this->assertSame(['6.8000', 40], [$produit->fresh()->cmup_ht, $produit->fresh()->stock_quantite])
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_sans_stock_a_ponderer_le_cmup_est_le_cout_de_la_reception`

- **Ligne** : 825
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Fournisseur`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ValiderFactureAchatAction::class)` ; `->handle(self::auteur(), app(CreerFactureAchatAction::class)->handle(self::auteur(), $fournisseur, [ ['produit_id' => $venduAvantDEtreRecu->id, 'quan…` ; `app(CreerFactureAchatAction::class)` ; `->handle(self::auteur(), $fournisseur, [ ['produit_id' => $venduAvantDEtreRecu->id, 'quantite' => 4, 'prix_unitaire_ht' => 8], ['produit_id' => $sans…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertSame(['8.0000', 2], [$venduAvantDEtreRecu->fresh()->cmup_ht, $venduAvantDEtreRecu->fresh()->stock_quantite])
2. $this->assertSame('9.0000', $sansSuiviDeStock->fresh()->cmup_ht)
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_valider_une_facture_dachat_rattache_le_produit_a_son_fournisseur`

- **Ligne** : 846
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Fournisseur`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerFactureAchatAction::class)` ; `->handle(self::auteur(), $fournisseur, [ ['produit_id' => $produit->id, 'quantite' => 1], ], ['date_facture' => '2026-01-15'])` ; `app(ValiderFactureAchatAction::class)` ; `->handle(self::auteur(), $factureAchat)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertSame($ancienFournisseur->id, $produit->fresh()->fournisseur_id, 'Un brouillon ne change rien au produit.')
2. $this->assertSame($fournisseur->id, $produit->fresh()->fournisseur_id)
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_valider_une_facture_dachat_remisee_retient_le_cout_apres_remise`

- **Ligne** : 866
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Fournisseur`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerFactureAchatAction::class)` ; `->handle(self::auteur(), $fournisseur, [ ['produit_id' => $produit->id, 'quantite' => 3, 'prix_unitaire_ht' => 100, 'remise_pourcentage' => 10], ], […` ; `app(ValiderFactureAchatAction::class)` ; `->handle(self::auteur(), $factureAchat)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->assertSame('90.0000', $produit->fresh()->cmup_ht)
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_cmup_retient_le_cout_exact_sans_larrondir_au_centime`

- **Ligne** : 884
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Produit`, `Fournisseur` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerFactureAchatAction::class)` ; `->handle(self::auteur(), Fournisseur::factory()->create(), [ ['produit_id' => $produit->id, 'quantite' => 3, 'prix_unitaire_ht' => '1.18', 'remise_po…` ; `app(ValiderFactureAchatAction::class)` ; `->handle(self::auteur(), $factureAchat)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertSame('1.0030', $produit->fresh()->cmup_ht)
2. $this->assertSame('3.01', $factureAchat->fresh()->total_ht)
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_lescompte_de_la_facture_baisse_le_cout_dachat_sans_changer_ses_totaux`

- **Ligne** : 902
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Fournisseur`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerFactureAchatAction::class)` ; `->handle(self::auteur(), $fournisseur, [ ['produit_id' => $produit->id, 'quantite' => 3, 'prix_unitaire_ht' => 100, 'remise_pourcentage' => 10], ], […` ; `app(ValiderFactureAchatAction::class)` ; `->handle(self::auteur(), $factureAchat)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertSame('88.2000', $produit->fresh()->cmup_ht)
2. $this->assertSame('270.00', $factureAchat->fresh()->total_ht)
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_escompte_hors_de_0_a_100_pourcent_est_refuse`

- **Ligne** : 916
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Fournisseur`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `(new InvalidArgumentException('L\'escompte doit être compris entre 0 et 100 %.'))` ; `app(CreerFactureAchatAction::class)` ; `->handle(self::auteur(), $fournisseur, [ ['produit_id' => $produit->id, 'quantite' => 1], ], ['date_facture' => '2026-01-15', 'escompte_pourcentage' …`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->expectExceptionObject(new InvalidArgumentException('L\'escompte doit être compris entre 0 et 100 %.'))
2. $this->assertSame(0, FactureAchat::query()->count())
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_impossible_de_valider_deux_fois_la_meme_facture_dachat`

- **Ligne** : 932
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Fournisseur`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerFactureAchatAction::class)` ; `->handle(self::auteur(), $fournisseur, [ ['produit_id' => $produit->id, 'quantite' => 5], ], ['date_facture' => '2026-01-15'])` ; `app(ValiderFactureAchatAction::class)` ; `->handle(self::auteur(), $factureAchat)` ; `->handle(self::auteur(), $factureAchat->fresh())`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->expectException(LogicException::class)
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_brouillon_reste_modifiable_lignes_comprises`

- **Ligne** : 946
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Fournisseur`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerFactureAchatAction::class)` ; `->handle(self::auteur(), $fournisseur, [ ['produit_id' => $produitInitial->id, 'quantite' => 5], ], ['date_facture' => '2026-01-15'])` ; `app(ModifierFactureAchatAction::class)` ; `->handle(self::auteur(), $factureAchat, $fournisseur, [ ['produit_id' => $nouveauProduit->id, 'quantite' => 2], ])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertSame(1, $factureAchat->lignes()->count())
2. $this->assertSame($nouveauProduit->id, $factureAchat->lignes->first()->produit_id)
3. $this->assertSame('20.00', $factureAchat->total_ht)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_facture_dachat_validee_saisie_manuellement_reste_modifiable_et_recalcule_le_stock`

- **Ligne** : 972
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Fournisseur`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerFactureAchatAction::class)` ; `->handle(self::auteur(), $fournisseur, [ ['produit_id' => $produit->id, 'quantite' => 5, 'prix_unitaire_ht' => 20], ], ['date_facture' => '2026-01-15…` ; `app(ValiderFactureAchatAction::class)` ; `->handle(self::auteur(), $factureAchat)` ; `app(ModifierFactureAchatAction::class)` ; `->handle(self::auteur(), $factureAchat, $fournisseur, [ ['produit_id' => $produit->id, 'quantite' => 8, 'prix_unitaire_ht' => 22], ])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertSame(SourceFactureAchat::Manuelle, $factureAchat->source)
2. $this->assertTrue($factureAchat->estModifiable())
3. $this->assertSame(8, $produit->fresh()->stock_quantite)
4. $this->assertSame(8, $factureAchat->lignes->first()->quantite)
5. $this->assertSame(11, $produit->fresh()->stock_quantite, '3 (stock avant réception) + 8 (quantité corrigée) = 11.')
6. $this->assertSame('21.4545', $produit->fresh()->cmup_ht, '(3 x 20,00 € + 8 x 22,00 €) / 11.')
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_corriger_une_reception_deja_en_partie_vendue_ne_revalorise_que_le_stock_restant`

- **Ligne** : 1003
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Fournisseur`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ValiderFactureAchatAction::class)` ; `->handle(self::auteur(), app(CreerFactureAchatAction::class)->handle(self::auteur(), $fournisseur, [ ['produit_id' => $produit->id, 'quantite' => 10,…` ; `app(CreerFactureAchatAction::class)` ; `->handle(self::auteur(), $fournisseur, [ ['produit_id' => $produit->id, 'quantite' => 10, 'prix_unitaire_ht' => 5], ], ['date_facture' => '2026-01-15…` ; `app(ModifierFactureAchatAction::class)` ; `->handle(self::auteur(), $factureAchat, $fournisseur, [ ['produit_id' => $produit->id, 'quantite' => 10, 'prix_unitaire_ht' => 6], ])` ; `->handle(self::auteur(), $factureAchat, $fournisseur, [ ['produit_id' => $produit->id, 'quantite' => 12, 'prix_unitaire_ht' => 6], ])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertSame(['6.0000', 1], [$produit->fresh()->cmup_ht, $produit->fresh()->stock_quantite])
2. $this->assertSame(['6.0000', 3], [$produit->fresh()->cmup_ht, $produit->fresh()->stock_quantite])
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_produit_sans_suivi_de_stock_retire_d_une_facture_reprend_le_cout_de_son_dernier_achat`

- **Ligne** : 1028
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Fournisseur`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ValiderFactureAchatAction::class)` ; `->handle(self::auteur(), app(CreerFactureAchatAction::class)->handle(self::auteur(), $fournisseur, [ ['produit_id' => $sansSuivi->id, 'quantite' => 1…` ; `app(CreerFactureAchatAction::class)` ; `->handle(self::auteur(), $fournisseur, [ ['produit_id' => $sansSuivi->id, 'quantite' => 1, 'prix_unitaire_ht' => 4], ], ['date_facture' => '2026-01-1…` ; `->handle(self::auteur(), $fournisseur, [ ['produit_id' => $sansSuivi->id, 'quantite' => 1, 'prix_unitaire_ht' => 9], ], ['date_facture' => '2026-01-1…` ; `app(ModifierFactureAchatAction::class)` ; `->handle(self::auteur(), $factureAchat, $fournisseur, [ ['produit_id' => $autre->id, 'quantite' => 1, 'prix_unitaire_ht' => 2], ])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertSame('9.0000', $sansSuivi->fresh()->cmup_ht)
2. $this->assertSame('4.0000', $sansSuivi->fresh()->cmup_ht)
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_dernier_prix_dachat_est_celui_de_la_facture_la_plus_recente`

- **Ligne** : 1053
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Fournisseur`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerFactureAchatAction::class)` ; `->handle(self::auteur(), $fournisseur, [ ['produit_id' => $produit->id, 'quantite' => 1, 'prix_unitaire_ht' => 5], ], ['date_facture' => '2026-01-15'…` ; `->handle(self::auteur(), $fournisseur, [ ['produit_id' => $produit->id, 'quantite' => 1, 'prix_unitaire_ht' => 6], ], ['date_facture' => '2026-01-15'…` ; `app(ModifierFactureAchatAction::class)` ; `->handle(self::auteur(), $ancienne, $fournisseur, [ ['produit_id' => $produit->id, 'quantite' => 1, 'prix_unitaire_ht' => 5.5], ])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->assertSame('6.00', $produit->fresh()->dernierPrixDAchatHt())
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_corriger_lescompte_dune_facture_dachat_validee_recalcule_le_cout_dachat`

- **Ligne** : 1071
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Fournisseur`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ValiderFactureAchatAction::class)` ; `->handle(self::auteur(), app(CreerFactureAchatAction::class)->handle(self::auteur(), $fournisseur, [ ['produit_id' => $produit->id, 'quantite' => 2, …` ; `app(CreerFactureAchatAction::class)` ; `->handle(self::auteur(), $fournisseur, [ ['produit_id' => $produit->id, 'quantite' => 2, 'prix_unitaire_ht' => 50], ], ['date_facture' => '2026-01-15…` ; `app(ModifierFactureAchatAction::class)` ; `->handle(self::auteur(), $factureAchat, $fournisseur, [ ['produit_id' => $produit->id, 'quantite' => 2, 'prix_unitaire_ht' => 50], ], ['escompte_pour…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->assertSame('48.5000', $produit->fresh()->cmup_ht)
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_facture_dachat_qui_a_un_avoir_fournisseur_en_brouillon_n_est_plus_modifiable`

- **Ligne** : 1092
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Fournisseur`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerAvoirFournisseurAction::class)` ; `->handle(self::auteur(), $factureAchat, [ ['ligne_achat_id' => $factureAchat->lignes->sole()->id, 'quantite' => 2], ])` ; `app(ModifierFactureAchatAction::class)` ; `->handle(self::auteur(), $factureAchat->fresh(), $fournisseur, [ ['produit_id' => $produit->id, 'quantite' => 1, 'prix_unitaire_ht' => 2], ])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($factureAchat->fresh()->estModifiable())
2. $this->assertThrows(fn () => app(ModifierFactureAchatAction::class)->handle(self::auteur(), $factureAchat->fresh(), $fournisseur, [['produit_id' => $produit->id, 'quantite' => 1, 'prix_unitaire_ht' => 2],]), LogicException::class, 'Cette facture d\'achat n\'est plus modifiable.')
3. $this->assertSame([5, 5], [$factureAchat->lignes()->sole()->quantite, $produit->fresh()->stock_quantite])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_facture_dachat_recuperee_par_api_nest_jamais_modifiable`

- **Ligne** : 1108
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Fournisseur`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerFactureAchatAction::class)` ; `->handle(self::auteur(), $fournisseur, [ ['produit_id' => $produit->id, 'quantite' => 5], ], ['source' => SourceFactureAchat::Api])` ; `app(ModifierFactureAchatAction::class)` ; `->handle(self::auteur(), $factureAchat, $fournisseur, [ ['produit_id' => $produit->id, 'quantite' => 1], ])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($factureAchat->estModifiable(), 'Même en brouillon, une facture API ne doit jamais être modifiable.')
2. $this->expectException(LogicException::class)
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_facture_dachat_deja_retournee_au_fournisseur_nest_plus_modifiable`

- **Ligne** : 1125
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Fournisseur`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerFactureAchatAction::class)` ; `->handle(self::auteur(), $fournisseur, [ ['produit_id' => $produit->id, 'quantite' => 5], ], ['date_facture' => '2026-01-15'])` ; `app(ValiderFactureAchatAction::class)` ; `->handle(self::auteur(), $factureAchat)` ; `app(CreerAvoirFournisseurAction::class)` ; `->handle(self::auteur(), $factureAchat, [ ['ligne_achat_id' => $ligneAchat->id, 'quantite' => 2], ], 'Produit défectueux')` ; `app(EmettreAvoirFournisseurAction::class)` ; `->handle(self::auteur(), $avoir)` ….
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($factureAchat->fresh()->estModifiable())
2. $this->expectException(LogicException::class)
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_corriger_une_reception_sur_un_stock_deja_melange_rejoue_le_cmup`

- **Ligne** : 1156
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Fournisseur`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ModifierFactureAchatAction::class)` ; `->handle(self::auteur(), $seconde, $fournisseur, [ ['produit_id' => $produit->id, 'quantite' => 10, 'prix_unitaire_ht' => 5], ])` ; `->handle(self::auteur(), $seconde, $fournisseur, [ ['produit_id' => $produit->id, 'quantite' => 10, 'prix_unitaire_ht' => 1], ])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertSame(['6.0000', 10], [$produit->fresh()->cmup_ht, $produit->fresh()->stock_quantite])
2. $this->assertSame(['3.5000', 10], [$produit->fresh()->cmup_ht, $produit->fresh()->stock_quantite])
3. $this->assertSame(['1.5000', 10], [$produit->fresh()->cmup_ht, $produit->fresh()->stock_quantite])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_reception_corrigee_a_cout_nul_donne_un_cmup_nul`

- **Ligne** : 1180
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Fournisseur`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ModifierFactureAchatAction::class)` ; `->handle(self::auteur(), $factureAchat, $fournisseur, [ ['produit_id' => $produit->id, 'quantite' => 10, 'prix_unitaire_ht' => 0], ])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->assertSame(['0.0000', 10], [$produit->fresh()->cmup_ht, $produit->fresh()->stock_quantite])
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_produit_sans_suivi_reprend_le_cout_de_l_achat_valide_le_plus_recemment`

- **Ligne** : 1199
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Fournisseur`, `Produit` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-09 10:01:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerFactureAchatAction::class)` ; `->handle(self::auteur(), $fournisseur, [['produit_id' => $produit->id, 'quantite' => 1, 'prix_unitaire_ht' => 8]], ['date_facture' => '2026-01-15'])` ; `->handle(self::auteur(), $fournisseur, [['produit_id' => $produit->id, 'quantite' => 1, 'prix_unitaire_ht' => 5]], ['date_facture' => '2026-01-15'])` ; `app(ValiderFactureAchatAction::class)` ; `->handle(self::auteur(), $f2)` ; `->handle(self::auteur(), $f1)` ; `app(ModifierFactureAchatAction::class)` ; `->handle(self::auteur(), $f1, $fournisseur, [ ['produit_id' => $produit->id, 'quantite' => 1, 'prix_unitaire_ht' => 9], ])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertSame('8.0000', $produit->fresh()->cmup_ht)
2. $this->assertSame('9.0000', $produit->fresh()->cmup_ht)
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_dernier_achat_reste_le_plus_recemment_valide_quand_deux_validations_tombent_dans_la_meme_seconde`

- **Ligne** : 1228
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Fournisseur`, `Produit` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerFactureAchatAction::class)` ; `->handle(self::auteur(), $chezB, [['produit_id' => $produit->id, 'quantite' => 1, 'prix_unitaire_ht' => 8]], ['date_facture' => '2026-01-15'])` ; `->handle(self::auteur(), $chezA, [['produit_id' => $produit->id, 'quantite' => 1, 'prix_unitaire_ht' => 5]], ['date_facture' => '2026-01-15'])` ; `app(ValiderFactureAchatAction::class)` ; `->handle(self::auteur(), $f2)` ; `->handle(self::auteur(), $f1)` ; `app(ModifierFactureAchatAction::class)` ; `->handle(self::auteur(), $f1, $chezB, [ ['produit_id' => $produit->id, 'quantite' => 1, 'prix_unitaire_ht' => 9], ])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertEquals($f1->date_validation, $f2->date_validation)
2. $this->assertSame([1, 2], [$f2->fresh()->rang_validation, $f1->fresh()->rang_validation])
3. $this->assertSame(['9.0000', $chezB->id], [$produit->fresh()->cmup_ht, $produit->fresh()->fournisseur_id])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_dernier_achat_reste_le_plus_recemment_valide_quand_l_heure_de_paris_se_repete`

- **Ligne** : 1257
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Fournisseur`, `Produit` ; horloge : `$this->travelTo(self::enUtc('2026-10-25 00:59:30'))` ; `$this->travelTo(self::enUtc('2026-10-25 01:00:30'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerFactureAchatAction::class)` ; `->handle(self::auteur(), $chezB, [['produit_id' => $produit->id, 'quantite' => 1, 'prix_unitaire_ht' => 8]], ['date_facture' => '2026-01-15'])` ; `->handle(self::auteur(), $chezA, [['produit_id' => $produit->id, 'quantite' => 1, 'prix_unitaire_ht' => 5]], ['date_facture' => '2026-01-15'])` ; `app(ValiderFactureAchatAction::class)` ; `->handle(self::auteur(), $f2)` ; `->handle(self::auteur(), $f1)` ; `app(ModifierFactureAchatAction::class)` ; `->handle(self::auteur(), $f1, $chezB, [ ['produit_id' => $produit->id, 'quantite' => 1, 'prix_unitaire_ht' => 9], ])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertSame(['9.0000', $chezB->id], [$produit->fresh()->cmup_ht, $produit->fresh()->fournisseur_id])
2. $this->assertSame(['2026-10-25 02:59:30 +02:00', '2026-10-25 02:00:30 +01:00'], [Calendrier::deParis()->afficher($f2->fresh()->date_validation, 'Y-m-d H:i:s P'), Calendrier::deParis()->afficher($f1->fresh()->date_validation, 'Y-m-d H:i:s P')])
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_corriger_une_reception_part_de_ce_qu_elle_a_fait_entrer_en_stock`

- **Ligne** : 1284
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Fournisseur`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ModifierFactureAchatAction::class)` ; `->handle(self::auteur(), $factureAchat, $fournisseur, [ ['produit_id' => $produit->id, 'quantite' => 5, 'prix_unitaire_ht' => 4], ])` ; `->handle(self::auteur(), $factureAchat, $fournisseur, [ ['produit_id' => $produit->id, 'quantite' => 7, 'prix_unitaire_ht' => 4], ])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertSame(5, $produit->fresh()->stock_quantite)
2. $this->assertSame(['4.0000', 7], [$produit->fresh()->cmup_ht, $produit->fresh()->stock_quantite])
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_decocher_le_suivi_en_corrigeant_une_reception_corrige_son_stock_au_cout_du_dernier_achat`

- **Ligne** : 1311
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Fournisseur`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ModifierFactureAchatAction::class)` ; `->handle(self::auteur(), $seconde, $fournisseur, [ ['produit_id' => $produit->id, 'produit' => ['suivi_stock' => false], 'quantite' => 5, 'prix_unita…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($produit->suivi_stock)
2. $this->assertSame(['6.0000', 15], [$produit->cmup_ht, $produit->stock_quantite])
3. $this->assertSame([['ajustement_sortie', 5, $seconde->id]], $produit->mouvementsStock()->whereNot('type', TypeMouvementStock::ReceptionAchat)->get()->map(fn (MouvementStock $mouvement): array => [$mouvement->type->value, $mouvement->quantite, $mouvement->source_id])->all(),)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_activer_le_suivi_en_corrigeant_une_reception_jamais_entree_en_stock_ne_cree_aucun_ajustement`

- **Ligne** : 1337
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Fournisseur`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ModifierFactureAchatAction::class)` ; `->handle(self::auteur(), $factureAchat, $fournisseur, [ ['produit_id' => $produit->id, 'produit' => ['suivi_stock' => true], 'quantite' => 5, 'prix_u…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertTrue($produit->suivi_stock)
2. $this->assertSame(['3.0000', 0], [$produit->cmup_ht, $produit->stock_quantite])
3. $this->assertSame(0, $produit->mouvementsStock()->count())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_stock_se_recalcule_depuis_le_grand_livre_apres_chaque_correction`

- **Ligne** : 1359
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Fournisseur`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ModifierFactureAchatAction::class)` ; `->handle(self::auteur(), $factureAchat, $fournisseur, [ ['produit_id' => $produit->id, 'quantite' => 5, 'prix_unitaire_ht' => 4], ])` ; `->handle(self::auteur(), $factureAchat, $fournisseur, [ ['produit_id' => $produit->id, 'quantite' => 15, 'prix_unitaire_ht' => 4], ])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertSame([['reception_achat', 10, $factureAchat->id], ['ajustement_sortie', 5, $factureAchat->id], ['ajustement_entree', 10, $factureAchat->id], ['vente', 4, $vente->source_id]], $grandLivre->map(fn (MouvementStock $mouvement): array => [$mouvement->type->value, $mouvement->quantite, $mouvement->source_id])->all(),)
2. $this->assertSame(11, $grandLivre->sum(fn (MouvementStock $mouvement): int => $mouvement->type->variation($mouvement->quantite)))
3. $this->assertSame(11, $produit->fresh()->stock_quantite)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_produit_ajoute_a_une_reception_validee_entre_en_stock`

- **Ligne** : 1386
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Fournisseur`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ModifierFactureAchatAction::class)` ; `->handle(self::auteur(), $factureAchat, $fournisseur, [ ['produit_id' => $recu->id, 'quantite' => 10, 'prix_unitaire_ht' => 2], ['produit_id' => $ajo…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertSame(['3.0000', 4], [$ajoute->fresh()->cmup_ht, $ajoute->fresh()->stock_quantite])
2. $this->assertSame(['2.0000', 10], [$recu->fresh()->cmup_ht, $recu->fresh()->stock_quantite])
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_produit_ajoute_dont_la_ligne_active_le_suivi_entre_en_stock`

- **Ligne** : 1407
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Fournisseur`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ModifierFactureAchatAction::class)` ; `->handle(self::auteur(), $factureAchat, $fournisseur, [ ['produit_id' => $recu->id, 'quantite' => 10, 'prix_unitaire_ht' => 2], ['produit_id' => $ajo…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertTrue($ajoute->suivi_stock)
2. $this->assertSame(['3.0000', 4], [$ajoute->cmup_ht, $ajoute->stock_quantite])
3. $this->assertSame([['ajustement_entree', 4, $factureAchat->id]], $ajoute->mouvementsStock()->get()->map(fn (MouvementStock $mouvement): array => [$mouvement->type->value, $mouvement->quantite, $mouvement->source_id])->all(),)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_produit_ajoute_dont_la_ligne_desactive_le_suivi_n_entre_pas_en_stock`

- **Ligne** : 1432
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Fournisseur`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ModifierFactureAchatAction::class)` ; `->handle(self::auteur(), $factureAchat, $fournisseur, [ ['produit_id' => $recu->id, 'quantite' => 10, 'prix_unitaire_ht' => 2], ['produit_id' => $ajo…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($ajoute->suivi_stock)
2. $this->assertSame(['3.0000', 0], [$ajoute->cmup_ht, $ajoute->stock_quantite])
3. $this->assertSame(0, $ajoute->mouvementsStock()->count())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_nouveau_produit_ajoute_a_une_reception_validee_nait_et_entre_en_stock`

- **Ligne** : 1455
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Fournisseur`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ModifierFactureAchatAction::class)` ; `->handle(self::auteur(), $factureAchat, $fournisseur, [ ['produit_id' => $recu->id, 'quantite' => 10, 'prix_unitaire_ht' => 2], ['produit' => ['nom' …`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertSame([$fournisseur->id, '3.0000', '15.00', 4], [$coque->fournisseur_id, $coque->cmup_ht, $coque->prix_vente_ttc, $coque->stock_quantite])
2. $this->assertSame([[$recu->id, null], [$coque->id, null]], $factureAchat->lignes()->get()->map(fn (LigneAchat $ligne): array => [$ligne->produit_id, $ligne->nouveau_produit])->all())
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_achat_saisi_a_la_main_donne_son_fournisseur_a_un_produit_recu_par_api`

- **Ligne** : 1477
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Fournisseur`, `Produit` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-09 10:01:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ValiderFactureAchatAction::class)` ; `->handle(self::auteur(), app(CreerFactureAchatAction::class)->handle(self::auteur(), $fournisseurDeLaFactureRecue, [ ['produit_id' => $produit->id, '…` ; `app(CreerFactureAchatAction::class)` ; `->handle(self::auteur(), $fournisseurDeLaFactureRecue, [ ['produit_id' => $produit->id, 'quantite' => 2, 'prix_unitaire_ht' => 40], ], ['source' => S…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertSame($fournisseurDeLaFactureRecue->id, $produit->fresh()->fournisseur_id)
2. $this->assertSame([$dernierFournisseur->id, 'Écran (nom du fournisseur)'], [$produit->fresh()->fournisseur_id, $produit->fresh()->nom])
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_corriger_une_reception_rejoue_les_retours_au_fournisseur_a_leur_cout`

- **Ligne** : 1501
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Fournisseur`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(EmettreAvoirFournisseurAction::class)` ; `->handle(self::auteur(), app(CreerAvoirFournisseurAction::class)->handle(self::auteur(), $factureB, [ ['ligne_achat_id' => $factureB->lignes->sole()-…` ; `app(CreerAvoirFournisseurAction::class)` ; `->handle(self::auteur(), $factureB, [ ['ligne_achat_id' => $factureB->lignes->sole()->id, 'quantite' => 5], ], 'Produit défectueux')` ; `app(ModifierFactureAchatAction::class)` ; `->handle(self::auteur(), $factureA, $fournisseur, [ ['produit_id' => $produit->id, 'quantite' => 10, 'prix_unitaire_ht' => 3], ])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertSame(['4.6667', 15], [$produit->fresh()->cmup_ht, $produit->fresh()->stock_quantite])
2. $this->assertSame(['5.3333', 15], [$produit->fresh()->cmup_ht, $produit->fresh()->stock_quantite])
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_corriger_une_ancienne_facture_garde_le_fournisseur_du_dernier_achat`

- **Ligne** : 1524
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Fournisseur`, `Produit` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-09 10:01:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ModifierFactureAchatAction::class)` ; `->handle(self::auteur(), $ancienneFacture, $ancien, [ ['produit_id' => $produit->id, 'quantite' => 1, 'prix_unitaire_ht' => 5.5], ], ['notes' => 'Pri…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->assertSame($dernier->id, $produit->fresh()->fournisseur_id)
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_produit_retire_de_sa_derniere_facture_reprend_le_fournisseur_de_l_achat_d_avant_ou_aucun`

- **Ligne** : 1546
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Fournisseur`, `Produit` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-09 10:01:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ModifierFactureAchatAction::class)` ; `->handle(self::auteur(), $derniereFacture, $dernier, [ ['produit_id' => $autre->id, 'quantite' => 1, 'prix_unitaire_ht' => 2], ])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertSame($ancien->id, $produit->fresh()->fournisseur_id)
2. $this->assertNull($seulAchat->fresh()->fournisseur_id)
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_nouveau_produit_retire_de_sa_seule_facture_validee_n_a_plus_de_fournisseur`

- **Ligne** : 1574
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Fournisseur`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ModifierFactureAchatAction::class)` ; `->handle(self::auteur(), $factureAchat, $fournisseur, [ ['produit_id' => $autre->id, 'quantite' => 1, 'prix_unitaire_ht' => 2], ])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertSame([$fournisseur->id, 4], [$coque->fournisseur_id, $coque->stock_quantite])
2. $this->assertSame([null, 0, 0], [$coque->fournisseur_id, $coque->stock_quantite, $coque->achatsValides()->count()])
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_valider_une_facture_dachat_dont_un_produit_est_archive_est_refuse`

- **Ligne** : 1597
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Produit`, `Fournisseur` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerFactureAchatAction::class)` ; `->handle(self::auteur(), Fournisseur::factory()->create(), [ ['produit_id' => $produit->id, 'quantite' => 5, 'prix_unitaire_ht' => 2], ], ['date_fact…` ; `app(ValiderFactureAchatAction::class)` ; `->handle(self::auteur(), $factureAchat)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertThrows(fn () => app(ValiderFactureAchatAction::class)->handle(self::auteur(), $factureAchat), LogicException::class, 'Le produit « Câble USB-C » a été archivé : restaurez-le depuis le catalogue, ou retirez-le de la facture, avant de la valider.',)
2. $this->assertSame(StatutFactureAchat::Brouillon, $factureAchat->fresh()->statut)
3. $this->assertSame(0, Produit::withTrashed()->find($produit->id)->stock_quantite)
4. $this->assertSame(0, MouvementStock::query()->count())
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_valider_une_facture_dachat_dont_le_fournisseur_est_archive_est_refuse`

- **Ligne** : 1622
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Fournisseur`, `Produit` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerFactureAchatAction::class)` ; `->handle(self::auteur(), $fournisseur, [ ['produit_id' => $produit->id, 'quantite' => 5, 'prix_unitaire_ht' => 2], ], ['date_facture' => '2026-01-15'…` ; `$this->archiverLeFournisseurDeLaSociete($fournisseur)` ; `app(ValiderFactureAchatAction::class)` ; `->handle(self::auteur(), $factureAchat)` ; `app(TenantContext::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertThrows(fn () => app(ValiderFactureAchatAction::class)->handle(self::auteur(), $factureAchat), LogicException::class, 'Le fournisseur « Grossiste fermé » a été archivé : sa restauration se demande dans l\'espace de la société avant de valider cette facture d\'achat.',)
2. $this->assertSame([StatutFactureAchat::Brouillon, null], [$factureAchat->fresh()->statut, $factureAchat->fresh()->numero])
3. $this->assertSame(0, $produit->fresh()->stock_quantite)
4. $this->assertSame('FA-'.app(TenantContext::class)->magasin()->code.'-2026-000001', $validee->numero)
5. $this->assertSame(5, $produit->fresh()->stock_quantite)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_fournisseur_archive_ne_recoit_pas_de_nouveau_produit_avant_sa_restauration`

- **Ligne** : 1656
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Fournisseur`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerFactureAchatAction::class)` ; `->handle(self::auteur(), $fournisseur, [ ['produit_id' => $produit->id, 'quantite' => 5, 'prix_unitaire_ht' => 2], ], ['date_facture' => '2026-01-15'…` ; `$this->archiverLeFournisseurDeLaSociete($fournisseur)` ; `app(ModifierFactureAchatAction::class)` ; `->handle(self::auteur(), $brouillon, $fournisseur, [ ['produit_id' => $produit->id, 'quantite' => 5, 'prix_unitaire_ht' => 2], ['produit' => ['nom' =…` ; `app(ValiderFactureAchatAction::class)` ; `->handle(self::auteur(), $brouillon)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertSame(['22.00', 0], [$brouillon->fresh()->total_ht, Produit::withTrashed()->where('reference', 'CAB-1')->count()])
2. $this->assertThrows(fn () => app(ValiderFactureAchatAction::class)->handle(self::auteur(), $brouillon), LogicException::class, 'Le fournisseur « Grossiste fermé » a été archivé : sa restauration se demande dans l\'espace de la société avant de valider cette facture d\'achat.',)
3. $this->assertSame(0, Produit::withTrashed()->where('reference', 'CAB-1')->count())
4. $this->assertSame([$fournisseur->id, 3], [Produit::query()->where('reference', 'CAB-1')->sole()->fournisseur_id, Produit::query()->where('reference', 'CAB-1')->sole()->stock_quantite])
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_corriger_une_facture_dachat_validee_dont_le_fournisseur_est_archive_est_refuse`

- **Ligne** : 1690
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Fournisseur`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->archiverLeFournisseurDeLaSociete($fournisseur)` ; `app(ModifierFactureAchatAction::class)` ; `->handle(self::auteur(), $factureAchat, $fournisseur, [ ['produit_id' => $produitA->id, 'quantite' => 5, 'prix_unitaire_ht' => 2], ['produit_id' => $…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertThrows(fn () => app(ModifierFactureAchatAction::class)->handle(self::auteur(), $factureAchat, $fournisseur, [['produit_id' => $produitA->id, 'quantite' => 5, 'prix_unitaire_ht' => 2], ['produit_id' => $produitB->id, 'quantite' => 3, 'prix_unitaire_ht' => 4],]), LogicException::class, 'Le fournisseur « Grossiste fermé » a été archivé : sa restauration se demande dans l\'espace de la société avant de corriger cette facture d\'achat.',)
2. $this->assertSame([$produitA->id], $factureAchat->fresh()->lignes->pluck('produit_id')->all())
3. $this->assertSame([5, 0], [$produitA->fresh()->stock_quantite, $produitB->fresh()->stock_quantite])
4. $this->assertNull($produitB->fresh()->fournisseur_id)
5. $this->assertSame(1, MouvementStock::query()->count())
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_corriger_une_facture_dachat_validee_vers_un_fournisseur_archive_depuis_sa_lecture_est_refuse`

- **Ligne** : 1719
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Fournisseur`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->archiverLeFournisseurDeLaSociete($nouveauLu)` ; `app(ModifierFactureAchatAction::class)` ; `->handle(self::auteur(), $factureAchat, $nouveauLu, [ ['produit_id' => $produit->id, 'quantite' => 5, 'prix_unitaire_ht' => 2], ])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertThrows(fn () => app(ModifierFactureAchatAction::class)->handle(self::auteur(), $factureAchat, $nouveauLu, [['produit_id' => $produit->id, 'quantite' => 5, 'prix_unitaire_ht' => 2],]), LogicException::class, 'Le fournisseur « Nouveau grossiste » a été archivé : sa restauration se demande dans l\'espace de la société avant de corriger cette facture d\'achat.',)
2. $this->assertSame([$ancien->id, $ancien->id], [$factureAchat->fresh()->fournisseur_id, $produit->fresh()->fournisseur_id])
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_ligne_d_achat_ou_d_avoir_fournisseur_sans_produit_est_refusee`

- **Ligne** : 1744
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Produit`, `Fournisseur` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerAvoirFournisseurAction::class)` ; `->handle(self::auteur(), $factureAchat, [ ['ligne_achat_id' => $factureAchat->lignes->sole()->id, 'quantite' => 1], ])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertThrows(fn () => $factureAchat->lignes->sole()->replicate()->forceFill(['produit_id' => null])->save(), InvalidArgumentException::class, $message)
2. $this->assertThrows(fn () => $factureAchat->lignes->sole()->replicate()->forceFill(['nouveau_produit' => ['nom' => 'Coque']])->save(), InvalidArgumentException::class, $message)
3. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => $avoir->lignes->sole()->replicate()->forceFill(['produit_id' => null])->save()), QueryException::class)
4. $this->assertSame([1, 1], [$factureAchat->lignes()->count(), $avoir->lignes()->count()])
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_corriger_une_facture_dachat_validee_dont_un_produit_est_archive_est_refuse`

- **Ligne** : 1765
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Fournisseur`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ModifierFactureAchatAction::class)` ; `->handle(self::auteur(), $factureAchat, $fournisseur, [ ['produit_id' => $autre->id, 'quantite' => 1, 'prix_unitaire_ht' => 2], ])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertThrows(fn () => app(ModifierFactureAchatAction::class)->handle(self::auteur(), $factureAchat, $fournisseur, [['produit_id' => $autre->id, 'quantite' => 1, 'prix_unitaire_ht' => 2],]), LogicException::class, 'Le produit « Câble USB-C » a été archivé : restaurez-le depuis le catalogue avant de corriger cette facture d\'achat.',)
2. $this->assertSame([$produit->id], $factureAchat->fresh()->lignes->pluck('produit_id')->all())
3. $this->assertSame(0, $autre->fresh()->stock_quantite)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_brouillon_ne_garde_pas_un_produit_archive_mais_peut_le_retirer`

- **Ligne** : 1789
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Fournisseur`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerFactureAchatAction::class)` ; `->handle(self::auteur(), $fournisseur, [ ['produit_id' => $produit->id, 'quantite' => 5, 'prix_unitaire_ht' => 2], ], ['date_facture' => '2026-01-15'…` ; `app(ModifierFactureAchatAction::class)` ; `->handle(self::auteur(), $brouillon, $fournisseur, [ ['produit_id' => $produit->id, 'quantite' => 6, 'prix_unitaire_ht' => 2], ])` ; `->handle(self::auteur(), $brouillon, $fournisseur, [ ['produit_id' => $autre->id, 'quantite' => 1, 'prix_unitaire_ht' => 2], ])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertThrows(fn () => app(ModifierFactureAchatAction::class)->handle(self::auteur(), $brouillon, $fournisseur, [['produit_id' => $produit->id, 'quantite' => 6, 'prix_unitaire_ht' => 2],]), LogicException::class, 'Le produit « Câble USB-C » a été archivé : restaurez-le depuis le catalogue, ou retirez-le de la facture.',)
2. $this->assertSame(5, $brouillon->fresh()->lignes->sole()->quantite)
3. $this->assertSame([$autre->id], $brouillon->fresh()->lignes->pluck('produit_id')->all())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_facture_dachat_qui_change_un_taux_de_tva_verrouille_d_abord_le_registre_fiscal`

- **Ligne** : 1822
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Fournisseur`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerFactureAchatAction::class)` ; `->handle(self::auteur(), $fournisseur, [ ['produit_id' => $corrige->id, 'produit' => ['prix_vente_ttc' => 12], 'quantite' => 1, 'prix_unitaire_ht' =>…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (9) :

~~~~~
1. $this->fail("Aucune requête ne contient {$extrait}.") ⟵ FactureAchatActionsTest::rangDeLaPremiere()
2. $this->assertLessThan($this->rangDeLaPremiere($requetes, 'insert into "factures_achat"'), $verrouDuRegistre)
3. $this->fail("Aucune requête ne contient {$extrait}.") ⟵ FactureAchatActionsTest::rangDeLaPremiere()
4. $this->assertLessThan($this->rangDeLaPremiere($requetes, 'update "produits"'), $verrouDuRegistre)
5. $this->fail("Aucune requête ne contient {$extrait}.") ⟵ FactureAchatActionsTest::rangDeLaPremiere()
6. $this->assertSame(['12.00', '5.50'], [$corrige->fresh()->prix_vente_ttc, $livre->fresh()->taux_tva])
7. $this->assertSame(['parametre' => 'taux_tva', 'produit' => ['id' => $livre->id, 'reference' => 'LIV-01', 'nom' => 'Livre'], 'ancienne_valeur' => '20.00', 'nouvelle_valeur' => '5.50',], EnregistrementFiscal::query()->where('type', (string) CodeEvenement::ParametreDeConformite->value)->sole()->contenuSigne()['donnees']['details'])
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_corriger_un_taux_de_tva_depuis_une_facture_dachat_verrouille_le_registre_avant_la_facture`

- **Ligne** : 1845
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Fournisseur`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerFactureAchatAction::class)` ; `->handle(self::auteur(), $fournisseur, [ ['produit_id' => $livre->id, 'quantite' => 1, 'prix_unitaire_ht' => 5], ], ['date_facture' => '2026-01-15'])` ; `app(ModifierFactureAchatAction::class)` ; `->handle(self::auteur(), $factureAchat, $fournisseur, [ ['produit_id' => $livre->id, 'produit' => ['taux_tva' => '5.5'], 'quantite' => 1, 'prix_unita…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertLessThan($this->rangDeLaPremiere($requetes, '"factures_achat"'), $this->rangDeLaPremiere($requetes, '"tetes_registre_fiscal"'))
2. $this->fail("Aucune requête ne contient {$extrait}.") ⟵ FactureAchatActionsTest::rangDeLaPremiere()
3. $this->fail("Aucune requête ne contient {$extrait}.") ⟵ FactureAchatActionsTest::rangDeLaPremiere()
4. $this->assertSame('5.50', $livre->fresh()->taux_tva)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_facture_dachat_qui_ne_change_aucun_taux_s_enregistre_sans_le_registre_fiscal`

- **Ligne** : 1867
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Fournisseur`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->retirerLaCleDeSignature()` ; `app(CreerFactureAchatAction::class)` ; `->handle(self::auteur(), $fournisseur, [ ['produit_id' => $livre->id, 'produit' => ['prix_vente_ttc' => 12, 'taux_tva' => '20'], 'quantite' => 1, 'pr…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertModelExists($factureAchat)
2. $this->assertSame('12.00', $livre->fresh()->prix_vente_ttc)
3. $this->assertSame(0, EnregistrementFiscal::query()->count())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_sans_cle_de_signature_une_facture_dachat_qui_change_un_taux_est_refusee_tout_entiere`

- **Ligne** : 1882
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Fournisseur`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->retirerLaCleDeSignature()` ; `app(CreerFactureAchatAction::class)` ; `->handle(self::auteur(), $fournisseur, [ ['produit_id' => $livre->id, 'produit' => ['prix_vente_ttc' => 12, 'taux_tva' => '5.5'], 'quantite' => 1, 'p…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertThrows(fn () => app(CreerFactureAchatAction::class)->handle(self::auteur(), $fournisseur, [['produit_id' => $livre->id, 'produit' => ['prix_vente_ttc' => 12, 'taux_tva' => '5.5'], 'quantite' => 1, 'prix_unitaire_ht' => 5],], ['date_facture' => '2026-01-15']), ModuleFiscalNonConfigureException::class)
2. $this->assertSame(['10.00', '20.00'], [$livre->fresh()->prix_vente_ttc, $livre->fresh()->taux_tva])
3. $this->assertSame(0, FactureAchat::query()->count())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
