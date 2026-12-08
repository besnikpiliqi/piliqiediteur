# `tests/Feature/Facturation/CaissesPersonnellesFermeesDOfficeConcurrenceTest.php`

- **Sort du fichier** : adapter
- **Module** : 6 (1)
- **Objet** : Ventes, factures, avoirs, paiements, caisse et clôtures.
- **Tests** : 1 ; **assertions** (développées dans les aides) : 9 ; sorts : adapter 1

## `test_une_fermeture_du_vendeur_et_une_fermeture_d_office_simultanees_ne_comptent_rien_deux_fois`

- **Ligne** : 36
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Magasin`, `Produit`, `Client` ; aides : `vendeurDeLaPremiereHeure()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($vendeur)`.
- **Geste** : `app(TenantContext::class)` ; `->set($magasin)` ; `app(FermerLesCaissesPersonnellesAction::class)` ; `->handle($magasin, Calendrier::deParis()->bornesDuJour(Calendrier::deParis()->aujourdhui())[1]->subSecond())` ; `app(FermerSaCaisseAction::class)` ; `->handle($vendeur, $vendeur)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (9) :

~~~~~
1. $this->fail("Au bout de {$limite} s, l'autre processus tourne sans attendre de verrou que tient le test : l'opération concurrente ne passerait pas après celle du test.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::attendreQueLeProcessusAttendeUnVerrou()
2. $this->assertInstanceOf(InvokedProcess::class, $concurrente)
3. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::attendreLeProcessusConcurrent()
4. $this->assertTrue($resultat->successful(), $resultat->errorOutput())
5. $this->assertSame([$releveDuVendeur->id, ModeFermetureCaisse::Vendeur, 1, ['especes' => '12.00']], [$releve->id, $releve->mode_fermeture, $releve->nombre_ventes, $releve->encaissements],)
6. $this->assertSame(1, DB::table('clotures_caisse_personnelles_factures')->count())
7. $this->assertSame(1, DB::table('clotures_caisse_personnelles_paiements')->count())
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
