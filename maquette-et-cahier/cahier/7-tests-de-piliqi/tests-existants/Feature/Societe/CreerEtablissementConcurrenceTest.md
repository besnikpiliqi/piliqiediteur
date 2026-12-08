# `tests/Feature/Societe/CreerEtablissementConcurrenceTest.php`

- **Sort du fichier** : adapter
- **Module** : 1 (1)
- **Objet** : Société, établissements, équipe, comptes et journal d'audit.
- **Tests** : 1 ; **assertions** (développées dans les aides) : 8 ; sorts : adapter 1

## `test_deux_creations_simultanees_du_meme_code_ou_du_meme_siret_n_en_retiennent_qu_une`

- **Ligne** : 48
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/CreerUnEtablissementConcurrenceTest` · `test_deux_creations_du_meme_code`
- **Données de départ** : préparation : DataProvider ; aides : `inscrireUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerEtablissementAction::class)` ; `->handle($societe->proprietaire()->firstOrFail(), $societe, $concurrente)` ; `app(TenantContext::class)` ; `->handle($societe->proprietaire()->firstOrFail(), $societe, ['nom' => 'Paris', 'code' => 'PARIS', 'nic' => $nicDuTest])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->fail("Au bout de {$limite} s, l'autre processus tourne sans attendre de verrou que tient le test : l'opération concurrente ne passerait pas après celle du test.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::attendreQueLeProcessusAttendeUnVerrou()
2. $this->assertInstanceOf(InvokedProcess::class, $processus)
3. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::attendreLeProcessusConcurrent()
4. $this->assertTrue($resultat->failed())
5. $this->assertSame(ValidationException::class.' : '.$message, self::erreurDuProcessus($resultat))
6. $this->assertSame([$magasin->id], Magasin::query()->where('societe_id', $societeId)->pluck('id')->all())
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
