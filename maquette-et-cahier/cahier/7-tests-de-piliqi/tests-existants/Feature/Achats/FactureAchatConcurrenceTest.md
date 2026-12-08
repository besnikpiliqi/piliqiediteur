# `tests/Feature/Achats/FactureAchatConcurrenceTest.php`

- **Sort du fichier** : adapter
- **Module** : 5 (1)
- **Objet** : Achats, avoirs des fournisseurs et stock.
- **Tests** : 1 ; **assertions** (développées dans les aides) : 14 ; sorts : adapter 1

## `test_une_suppression_simultanee_passe_avant_ou_apres_la_validation_d_une_facture_d_achat`

- **Ligne** : 52
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : DataProvider ; fabriques : `Fournisseur` ; aides : `ouvrirUneSociete()`, `valider()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerFactureAchatAction::class)` ; `->handle(self::auteur(), Fournisseur::factory()->create(), [ ['produit' => ['nom' => 'Coque', 'reference' => 'COQUE', 'prix_vente_ttc' => 15, 'taux_t…` ; `app(TenantContext::class)` ; `->set($magasin)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (14) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->fail("Au bout de {$limite} s, l'autre processus tourne sans attendre de verrou que tient le test : l'opération concurrente ne passerait pas après celle du test.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::concurrencerDesQueLaLigneEstVerrouillee() → TestCase::attendreQueLeProcessusAttendeUnVerrou()
3. $this->assertInstanceOf(InvokedProcess::class, $concurrente)
4. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::attendreLeProcessusConcurrent()
5. $this->assertTrue($resultat->failed(), $resultat->output())
6. $this->assertStringContainsString(FactureAchat::REFUS_VALIDEE, $resultat->errorOutput())
7. $this->assertSame(StatutFactureAchat::Validee, $validee->statut)
8. $this->assertNotNull($validee->numero)
9. $this->assertSame(1, LigneAchat::query()->where('facture_achat_id', $factureAchatId)->count())
10. $this->assertSame([2, 1], [Produit::query()->where('reference', 'COQUE')->sole()->stock_quantite, MouvementStock::query()->count()])
11. $this->assertStringContainsString(FactureAchat::REFUS_INTROUVABLE, $resultat->errorOutput())
12. $this->assertSame([0, 0, 0, 0], [FactureAchat::query()->count(), LigneAchat::query()->count(), Produit::withTrashed()->count(), MouvementStock::query()->count()],)
13. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
14. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
