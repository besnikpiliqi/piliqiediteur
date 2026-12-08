# `tests/Feature/Catalogue/FicheProduitConcurrenceTest.php`

- **Sort du fichier** : adapter
- **Module** : 5 (1)
- **Objet** : Produits.
- **Tests** : 1 ; **assertions** (développées dans les aides) : 11 ; sorts : adapter 1

## `test_une_fiche_produit_enregistree_pendant_une_vente_ou_un_achat_passe_avant_ou_apres_sans_interblocage`

- **Ligne** : 73
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : DataProvider ; fabriques : `Produit`, `Client`, `Fournisseur` ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : `$this->travelTo(self::aParis('2026-10-05 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerFactureAction::class)` ; `->handle($responsable, Client::factory()->create(), [['produit_id' => $produit->id, 'quantite' => 1]])` ; `app(CreerFactureAchatAction::class)` ; `->handle($responsable, Fournisseur::factory()->create(), [['produit_id' => $produit->id, 'quantite' => 5, 'prix_unitaire_ht' => '2.00']], ['date_fact…` ; `app(ModifierUneFicheAction::class)` ; `->handle(User::query()->whereKey($magasin->societe->proprietaire()->value('id'))->firstOrFail(), Produit::query()->findOrFail($produitId), $ficheLue,…` ; `app(EmettreFactureAction::class)` ; `->handle($responsable, Facture::query()->findOrFail($documentId))` ….
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (11) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->fail("Au bout de {$limite} s, l'autre processus tourne sans attendre de verrou que tient le test : l'opération concurrente ne passerait pas après celle du test.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ FicheProduitConcurrenceTest::croiser() → TestCase::concurrencerDesQueLeRegistreEstVerrouille() → TestCase::attendreQueLeProcessusAttendeUnVerrou()
3. $this->fail("Au bout de {$limite} s, l'autre processus tourne sans attendre de verrou que tient le test : l'opération concurrente ne passerait pas après celle du test.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ FicheProduitConcurrenceTest::croiser() → TestCase::concurrencerDesQueLaLigneEstVerrouillee() → TestCase::attendreQueLeProcessusAttendeUnVerrou()
4. $this->assertInstanceOf(InvokedProcess::class, $concurrente)
5. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::attendreLeProcessusConcurrent()
6. $this->assertTrue($resultat->successful(), $resultat->errorOutput())
7. $this->assertSame($saisie === ['nom' => 'Coque bleue'] ? ['Coque bleue', '20.00'] : ['Coque rouge', '5.50'], array_values(Produit::query()->findOrFail($produitId)->only(['nom', 'taux_tva'])))
8. $this->assertTrue($geste === 'emettre' ? Facture::query()->findOrFail($documentId)->numero !== null : FactureAchat::query()->findOrFail($documentId)->statut === StatutFactureAchat::Validee)
9. $this->assertSame([], app(VerificateurIntegrite::class)->verifier($magasin)->anomalies())
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
