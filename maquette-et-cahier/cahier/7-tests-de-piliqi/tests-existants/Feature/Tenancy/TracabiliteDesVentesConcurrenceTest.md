# `tests/Feature/Tenancy/TracabiliteDesVentesConcurrenceTest.php`

- **Sort du fichier** : adapter
- **Module** : 6 (1)
- **Objet** : Traçabilité de chaque vente (établissement, SIRET, compte).
- **Tests** : 1 ; **assertions** (développées dans les aides) : 9 ; sorts : adapter 1

## `test_deux_premieres_ventes_simultanees_du_meme_vendeur_dans_a_et_b_n_en_laissent_passer_qu_une`

- **Ligne** : 38
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Produit`, `Client` ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `administrateur()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `->set($lyon)` ; `->set(Magasin::query()->findOrFail($villeurbanneId))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->fail("Au bout de {$limite} s, l'autre processus tourne sans attendre de verrou que tient le test : l'opération concurrente ne passerait pas après celle du test.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TracabiliteDesVentesConcurrenceTest::concurrencerDesQueLaLigneDuVendeurEstVerrouillee() → TestCase::attendreQueLeProcessusAttendeUnVerrou()
3. $this->assertInstanceOf(InvokedProcess::class, $concurrente)
4. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::attendreLeProcessusConcurrent()
5. $this->assertFalse($resultat->successful(), 'La vente de Villeurbanne aurait dû être refusée.')
6. $this->assertStringContainsString('Fermez d\'abord votre caisse de Lyon : vous n\'encaissez que dans un magasin à la fois.', $resultat->errorOutput())
7. $this->assertSame([[$venteDeLyon->id, $lyon->id]], Facture::withoutGlobalScope(MagasinScope::class)->get()->map(fn (Facture $vente): array => [$vente->id, $vente->magasin_id])->all())
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
