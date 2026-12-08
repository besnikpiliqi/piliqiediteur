# `tests/Feature/Facturation/FermerSaCaisseActionConcurrenceTest.php`

- **Sort du fichier** : adapter
- **Module** : 6 (1)
- **Objet** : Ventes, factures, avoirs, paiements, caisse et clôtures.
- **Tests** : 1 ; **assertions** (développées dans les aides) : 11 ; sorts : adapter 1

## `test_deux_fermetures_simultanees_du_meme_vendeur_se_suivent_sans_compter_deux_fois_ses_ventes_ni_ses_paiements`

- **Ligne** : 35
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Magasin`, `Produit`, `Client` ; aides : `vendeurDeLaPremiereHeure()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($vendeur)`.
- **Geste** : `app(TenantContext::class)` ; `->set($magasin)` ; `->set(Magasin::query()->findOrFail($magasinId))` ; `app(FermerSaCaisseAction::class)` ; `->handle(User::query()->findOrFail($vendeurId), User::query()->findOrFail($vendeurId))` ; `->handle($vendeur, $vendeur)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (11) :

~~~~~
1. $this->fail("Au bout de {$limite} s, l'autre processus tourne sans attendre de verrou que tient le test : l'opération concurrente ne passerait pas après celle du test.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::attendreQueLeProcessusAttendeUnVerrou()
2. $this->assertInstanceOf(InvokedProcess::class, $concurrente)
3. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::attendreLeProcessusConcurrent()
4. $this->assertTrue($resultat->successful(), $resultat->errorOutput())
5. $this->assertSame([1, 0], [$premiere->fresh()->nombre_ventes, $seconde->nombre_ventes])
6. $this->assertSame($enUtc($attendu), $obtenu === null ? null : $enUtc($obtenu), $message) ⟵ TestCase::assertMemeInstant()
7. $this->assertMemeInstant($premiere->fresh()->jusqu_au, $seconde->periode_debut)
8. $this->assertSame(1, DB::table('clotures_caisse_personnelles_factures')->count())
9. $this->assertSame(1, DB::table('clotures_caisse_personnelles_paiements')->count())
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
