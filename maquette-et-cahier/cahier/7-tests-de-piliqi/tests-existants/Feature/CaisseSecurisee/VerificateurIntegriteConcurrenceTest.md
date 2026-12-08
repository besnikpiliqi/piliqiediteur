# `tests/Feature/CaisseSecurisee/VerificateurIntegriteConcurrenceTest.php`

- **Sort du fichier** : adapter
- **Module** : 6 (1)
- **Objet** : Caisse sécurisée : registre, signature, JET, intégrité.
- **Tests** : 1 ; **assertions** (développées dans les aides) : 7 ; sorts : adapter 1

## `test_une_vente_validee_pendant_la_verification_n_y_parait_pas_a_moitie`

- **Ligne** : 33
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Magasin`, `Produit`, `Client` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `->set($magasin)` ; `->set(Magasin::query()->findOrFail($magasinId))` ; `app(VerificateurIntegrite::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::attendreLeProcessusConcurrent()
2. $this->assertTrue($venteConcurrente?->successful(), $venteConcurrente?->errorOutput() ?? 'La vente concurrente n\'a pas été lancée.')
3. $this->assertSame(2, Facture::query()->count())
4. $this->assertSame([], $pendantLaVente->anomalies())
5. $this->assertTrue(app(VerificateurIntegrite::class)->verifier($magasin)->estConforme())
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
