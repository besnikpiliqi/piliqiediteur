# `tests/Feature/Achats/FicheProduitPendantUneFactureAchatConcurrenceTest.php`

- **Sort du fichier** : adapter
- **Module** : 5 (2)
- **Objet** : Achats, avoirs des fournisseurs et stock.
- **Tests** : 2 ; **assertions** (développées dans les aides) : 22 ; sorts : adapter 2

## `test_une_fiche_modifiee_pendant_l_enregistrement_garde_la_modification_du_collegue`

- **Ligne** : 75
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : DataProvider ; aides : `factureDAchatQuiAchete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `->call('create')` ; `app(TenantContext::class)` ; `->set($magasin)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (11) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FicheProduitPendantUneFactureAchatConcurrenceTest::laBoutiqueEtSaCoque() → TestCase::ouvrirUneSociete()
2. ->assertHasNoFormComponentActionErrors() ⟵ FicheProduitPendantUneFactureAchatConcurrenceTest::factureDAchatQuiAchete()
3. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::attendreLeProcessusConcurrent()
4. ->assertHasNoFormErrors()
5. $this->assertInstanceOf(ProcessResult::class, $collegue)
6. $this->assertTrue($collegue->successful(), $collegue->errorOutput())
7. $this->assertSame([$produitId], FactureAchat::query()->sole()->lignes->pluck('produit_id')->all())
8. $this->assertSame($ficheAttendue, array_values(Produit::query()->findOrFail($produitId)->only(['nom', 'prix_vente_ttc', 'taux_tva', 'suivi_stock'])))
9. $this->assertSame(array_key_exists('taux_tva', $modification) ? [['20.00', '5.50']] : [], $this->changementsDeTauxJournalises())
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_modification_qui_attend_la_facture_garde_les_deux_corrections`

- **Ligne** : 104
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : aides : `factureDAchatQuiAchete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `->call('create')` ; `app(TenantContext::class)` ; `->set($magasin)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (11) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FicheProduitPendantUneFactureAchatConcurrenceTest::laBoutiqueEtSaCoque() → TestCase::ouvrirUneSociete()
2. ->assertHasNoFormComponentActionErrors() ⟵ FicheProduitPendantUneFactureAchatConcurrenceTest::factureDAchatQuiAchete()
3. $this->fail("Au bout de {$limite} s, l'autre processus tourne sans attendre de verrou que tient le test : l'opération concurrente ne passerait pas après celle du test.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::attendreQueLeProcessusAttendeUnVerrou()
4. ->assertHasNoFormErrors()
5. $this->assertInstanceOf(InvokedProcess::class, $collegue)
6. $this->assertTrue($enAttente, 'La modification du collègue n\'a pas attendu la fin de la facture.')
7. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::attendreLeProcessusConcurrent()
8. $this->assertTrue($resultat->successful(), $resultat->errorOutput())
9. $this->assertSame(['Coque iPhone 15 noire', '18.00'], array_values(Produit::query()->findOrFail($produitId)->only(['nom', 'prix_vente_ttc'])))
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
