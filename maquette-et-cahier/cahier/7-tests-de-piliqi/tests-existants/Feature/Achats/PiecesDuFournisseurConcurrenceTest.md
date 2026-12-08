# `tests/Feature/Achats/PiecesDuFournisseurConcurrenceTest.php`

- **Sort du fichier** : adapter
- **Module** : 5 (2)
- **Objet** : Achats, avoirs des fournisseurs et stock.
- **Tests** : 2 ; **assertions** (développées dans les aides) : 21 ; sorts : adapter 1, garder 1

## `test_deux_depots_simultanes_ne_depassent_jamais_dix_pieces`

- **Ligne** : 63
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `Produit`, `Fournisseur` ; aides : `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `DOSSIER`.
- **Geste** : `app(CreerFactureAchatAction::class)` ; `->handle(self::auteur(), Fournisseur::factory()->create(), [ ['produit_id' => $produit->id, 'quantite' => 1, 'prix_unitaire_ht' => '2.00'], ], ['date…` ; `app(TenantContext::class)` ; `->set($magasin)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (11) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->fail("Au bout de {$limite} s, l'autre processus tourne sans attendre de verrou que tient le test : l'opération concurrente ne passerait pas après celle du test.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::concurrencerDesQueLaLigneEstVerrouillee() → TestCase::attendreQueLeProcessusAttendeUnVerrou()
3. $this->assertInstanceOf(InvokedProcess::class, $concurrente)
4. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::attendreLeProcessusConcurrent()
5. $this->assertTrue($resultat->failed(), $resultat->output())
6. $this->assertStringContainsString(PiecesDuFournisseur::REFUS_TROP_DE_PIECES, $resultat->errorOutput())
7. $this->assertSame(10, PieceDuFournisseur::query()->where('facture_achat_id', $factureId)->count())
8. $this->assertSame(['premiere.pdf'], PieceDuFournisseur::query()->where('nom', 'like', '%e.pdf')->pluck('nom')->all())
9. $this->assertCount(10, Storage::disk(PiecesDuFournisseur::DISQUE)->allFiles())
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_effacement_de_piece_pendant_la_validation_de_sa_facture_l_attend_puis_est_refuse`

- **Ligne** : 102
- **Sort** : garder
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `Produit`, `Fournisseur` ; aides : `ouvrirUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-01-20 10:00:00'))` ; comptes : ceux des aides, ou aucun ; constantes lues : `DOSSIER`.
- **Geste** : `app(CreerFactureAchatAction::class)` ; `->handle(self::auteur(), Fournisseur::factory()->create(), [ ['produit_id' => $produit->id, 'quantite' => 1, 'prix_unitaire_ht' => '2.00'], ], ['date…` ; `DB::table('pieces_fournisseur')` ; `app(ValiderFactureAchatAction::class)` ; `->handle(self::auteur(), $factureAchat)`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->fail("Au bout de {$limite} s, l'autre processus tourne sans attendre de verrou que tient le test : l'opération concurrente ne passerait pas après celle du test.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::concurrencerDesQueLaLigneEstVerrouillee() → TestCase::attendreQueLeProcessusAttendeUnVerrou()
3. $this->assertInstanceOf(InvokedProcess::class, $concurrente)
4. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::attendreLeProcessusConcurrent()
5. $this->assertTrue($refus->failed(), 'L\'effacement, fait pendant la validation, aurait dû l\'attendre puis être refusé.')
6. $this->assertStringContainsString('pieces_fournisseur_effacees_d_un_brouillon_seulement : une pièce du fournisseur ne s\'efface que d\'une facture d\'achat en brouillon', $refus->errorOutput())
7. $this->assertSame(StatutFactureAchat::Validee, $factureAchat->fresh()->statut)
8. $this->assertSame([$pieceId], PieceDuFournisseur::query()->where('facture_achat_id', $factureAchat->id)->pluck('id')->all())
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
