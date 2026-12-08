# `tests/Feature/Societe/InscriptionConcurrenceTest.php`

- **Sort du fichier** : adapter
- **Module** : 1 (1)
- **Objet** : Inscription, vérification de la société et connexion du propriétaire.
- **Tests** : 1 ; **assertions** (développées dans les aides) : 10 ; sorts : adapter 1

## `test_deux_inscriptions_simultanees_du_meme_siren_n_en_creent_qu_une`

- **Ligne** : 35
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Inscription/InscrireUneSocieteConcurrenceTest` · `test_deux_inscriptions_du_meme_siren`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerSocieteAction::class)` ; `->handle($siren, TypeDActivite::Commerce, 'seconde@exemple.fr', 'un-mot-de-passe-sur')` ; `->handle($siren, TypeDActivite::Commerce, 'premiere@exemple.fr', 'un-mot-de-passe-sur')`.
- **Ce qui change** :
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (10) :

~~~~~
1. $this->fail("Au bout de {$limite} s, l'autre processus tourne sans attendre de verrou que tient le test : l'opération concurrente ne passerait pas après celle du test.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::attendreQueLeProcessusAttendeUnVerrou()
2. $this->assertInstanceOf(InvokedProcess::class, $concurrente)
3. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::attendreLeProcessusConcurrent()
4. $this->assertFalse($resultat->successful())
5. $this->assertStringContainsString(CreerSocieteAction::MESSAGE_SIREN_PRIS, $resultat->errorOutput())
6. $this->assertSame([$premiere->id], Societe::query()->where('siren', $siren)->pluck('id')->all())
7. $this->assertSame(['premiere@exemple.fr'], User::query()->pluck('email')->all())
8. $this->assertSame([$premiere->id], CodeConfirmation::withoutGlobalScopes()->pluck('societe_id')->map(intval(...))->all())
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
