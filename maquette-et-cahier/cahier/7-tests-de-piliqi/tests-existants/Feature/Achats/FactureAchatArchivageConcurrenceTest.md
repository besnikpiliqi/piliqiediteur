# `tests/Feature/Achats/FactureAchatArchivageConcurrenceTest.php`

- **Sort du fichier** : adapter
- **Module** : 5 (3)
- **Objet** : Achats, avoirs des fournisseurs et stock.
- **Tests** : 3 ; **assertions** (développées dans les aides) : 31 ; sorts : adapter 3

## `test_un_produit_archive_juste_avant_le_verrou_de_ses_produits_fait_refuser_la_validation`

- **Ligne** : 47
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerFactureAchatAction::class)` ; `->handle(self::auteur(), $fournisseur, [['produit_id' => $produit->id, 'quantite' => 5, 'prix_unitaire_ht' => '2.00']], ['date_facture' => '2026-01-1…` ; `app(ValiderFactureAchatAction::class)` ; `->handle(self::auteur(), $brouillon)` ; `app(TenantContext::class)` ; `->set($magasin)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FactureAchatArchivageConcurrenceTest::leMagasinSonFournisseurEtSonProduit() → TestCase::ouvrirUneSociete()
2. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::attendreLeProcessusConcurrent()
3. $this->assertThrows(fn () => app(ValiderFactureAchatAction::class)->handle(self::auteur(), $brouillon), LogicException::class, 'Le produit « Câble USB-C » a été archivé : restaurez-le depuis le catalogue, ou retirez-le de la facture, avant de la valider.',)
4. $this->assertNotNull($archivage)
5. $this->assertTrue($archivage->successful(), $archivage->errorOutput())
6. $this->assertSame([StatutFactureAchat::Brouillon, null], [$brouillon->fresh()->statut, $brouillon->fresh()->numero])
7. $this->assertSame([true, 0, null], [Produit::withTrashed()->findOrFail($produitId)->trashed(), Produit::withTrashed()->findOrFail($produitId)->stock_quantite, Produit::withTrashed()->findOrFail($produitId)->fournisseur_id])
8. $this->assertSame(0, MouvementStock::query()->count())
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_archivage_du_fournisseur_attend_la_fin_du_geste_qui_lui_rattache_ses_produits`

- **Ligne** : 92
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : DataProvider ; fabriques : `Fournisseur` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerFactureAchatAction::class)` ; `->handle(self::auteur(), $fournisseur, [['produit_id' => $produit->id, 'quantite' => 5, 'prix_unitaire_ht' => '2.00']], ['date_facture' => '2026-01-1…` ; `app(ValiderFactureAchatAction::class)` ; `->handle(self::auteur(), $factureAchat)` ; `app(ModifierFactureAchatAction::class)` ; `->handle(self::auteur(), $factureAchat, $rattache, [['produit_id' => $produit->id, 'quantite' => 5, 'prix_unitaire_ht' => '2.00']])` ; `app(TenantContext::class)` ; `->set($magasin)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FactureAchatArchivageConcurrenceTest::leMagasinSonFournisseurEtSonProduit() → TestCase::ouvrirUneSociete()
2. $this->fail("Au bout de {$limite} s, l'autre processus tourne sans attendre de verrou que tient le test : l'opération concurrente ne passerait pas après celle du test.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::attendreQueLeProcessusAttendeUnVerrou()
3. $this->assertInstanceOf(InvokedProcess::class, $archivage)
4. $this->assertTrue($enAttente, 'L\'archivage du fournisseur n\'a pas attendu la fin du geste.')
5. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::attendreLeProcessusConcurrent()
6. $this->assertTrue($resultat->successful(), $resultat->errorOutput())
7. $this->assertTrue(Fournisseur::withTrashed()->findOrFail($rattacheId)->trashed())
8. $this->assertSame([$rattacheId, $rattacheId, 5], [$factureAchat->fresh()->fournisseur_id, $produit->fresh()->fournisseur_id, $produit->fresh()->stock_quantite])
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_produit_de_la_reception_ne_s_archive_qu_apres_sa_correction`

- **Ligne** : 147
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : DataProvider ; fabriques : `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ValiderFactureAchatAction::class)` ; `->handle(self::auteur(), app(CreerFactureAchatAction::class)->handle(self::auteur(), $fournisseur, [['produit_id' => $produit->id, 'quantite' => 5, '…` ; `app(CreerFactureAchatAction::class)` ; `->handle(self::auteur(), $fournisseur, [['produit_id' => $produit->id, 'quantite' => 5, 'prix_unitaire_ht' => '2.00']], ['date_facture' => '2026-01-1…` ; `app(ModifierFactureAchatAction::class)` ; `->handle(self::auteur(), $factureAchat, $fournisseur, $retire ? [['produit_id' => $coque->id, 'quantite' => 1, 'prix_unitaire_ht' => '3.00']] : [['pr…` ; `app(TenantContext::class)` ; `->set($magasin)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (11) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FactureAchatArchivageConcurrenceTest::leMagasinSonFournisseurEtSonProduit() → TestCase::ouvrirUneSociete()
2. $this->fail("Au bout de {$limite} s, l'autre processus tourne sans attendre de verrou que tient le test : l'opération concurrente ne passerait pas après celle du test.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::attendreQueLeProcessusAttendeUnVerrou()
3. $this->assertInstanceOf(InvokedProcess::class, $archivage)
4. $this->assertTrue($enAttente, 'L\'archivage du produit n\'a pas attendu la fin de la correction.')
5. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::attendreLeProcessusConcurrent()
6. $this->assertTrue($resultat->successful(), $resultat->errorOutput())
7. $this->assertSame([true, $retire ? 0 : 8], [$archive->trashed(), $archive->stock_quantite])
8. $this->assertSame([$retire ? 1 : 0], [$coque->fresh()->stock_quantite])
9. $this->assertSame([$retire ? $coque->id : $produitId], $factureAchat->fresh()->lignes->pluck('produit_id')->all())
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
