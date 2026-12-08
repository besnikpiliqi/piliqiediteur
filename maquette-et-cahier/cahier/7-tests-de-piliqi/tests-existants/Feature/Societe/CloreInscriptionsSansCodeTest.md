# `tests/Feature/Societe/CloreInscriptionsSansCodeTest.php`

- **Sort du fichier** : garder
- **Module** : 2 (1)
- **Objet** : Inscription, vérification de la société et connexion du propriétaire.
- **Tests** : 1 ; **assertions** (développées dans les aides) : 7 ; sorts : garder 1

## `test_l_echec_d_une_cloture_est_signale_sans_arreter_les_suivantes`

- **Ligne** : 24
- **Sort** : garder
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : aides : `inscrireUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-10-05 10:00:00'))` ; `$this->travelTo(self::aParis('2026-11-04 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `$this->artisan('app:clore-inscriptions-sans-code')`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (7) :

~~~~~
1. $clore->shouldReceive('cloreSansCode')->twice()->andReturnUsing(function (Societe $societe) use ($premiere, $panne, &$closes): bool { if ($societe->is($premiere)) { throw $panne; } $closes[] = $societe->id; return true; })
2. ->expectsOutput('1 inscription(s) close(s).')
3. ->assertFailed()
4. $this->assertSame([$seconde->id], $closes)
5. Exceptions::assertReported(fn (RuntimeException $erreur): bool => $erreur === $panne)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
