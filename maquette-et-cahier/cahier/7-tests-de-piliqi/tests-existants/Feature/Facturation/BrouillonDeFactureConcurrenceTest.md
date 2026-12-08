# `tests/Feature/Facturation/BrouillonDeFactureConcurrenceTest.php`

- **Sort du fichier** : adapter
- **Module** : 6 (1)
- **Objet** : Ventes, factures, avoirs, paiements, caisse et clôtures.
- **Tests** : 1 ; **assertions** (développées dans les aides) : 13 ; sorts : adapter 1

## `test_deux_gestes_simultanes_sur_un_brouillon_de_facture_passent_l_un_apres_l_autre`

- **Ligne** : 61
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : DataProvider ; fabriques : `Produit`, `Client` ; aides : `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerFactureAction::class)` ; `->handle(self::auteur(), Client::factory()->create(), [['produit_id' => $produit->id, 'quantite' => 2]])` ; `app(TenantContext::class)` ; `->set($magasin)` ; `app(VerificateurIntegrite::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (13) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->fail("Au bout de {$limite} s, l'autre processus tourne sans attendre de verrou que tient le test : l'opération concurrente ne passerait pas après celle du test.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::concurrencerDesQueLeRegistreEstVerrouille() → TestCase::attendreQueLeProcessusAttendeUnVerrou()
3. $this->assertInstanceOf(InvokedProcess::class, $concurrente)
4. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::attendreLeProcessusConcurrent()
5. $this->assertSame($refus !== null, $resultat->failed(), $resultat->errorOutput())
6. $this->assertStringContainsString($refus, $resultat->errorOutput())
7. $this->assertSame($supprime ? 1 : 0, $this->nombreDAbandons())
8. $this->assertNull($facture)
9. $this->assertSame(StatutFacture::Emise, $facture->statut)
10. $this->assertSame($premier === 'modifier' ? 1 : 2, $facture->lignes()->sole()->quantite)
11. $this->assertSame([], app(VerificateurIntegrite::class)->verifier($magasin)->anomalies())
12. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
13. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
