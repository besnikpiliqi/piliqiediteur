# `tests/Feature/Societe/ValiderLaSocieteConcurrenceTest.php`

- **Sort du fichier** : adapter
- **Module** : 2 (2)
- **Objet** : Inscription, vérification de la société et connexion du propriétaire.
- **Tests** : 2 ; **assertions** (développées dans les aides) : 24 ; sorts : adapter 2

## `test_deux_saisies_simultanees_du_bon_code_ne_valident_qu_une_fois`

- **Ligne** : 43
- **Sort** : adapter
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : aides : `inscrireUneSociete()`, `creerLeMagasinDuSiege()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->creerLeMagasinDuSiege($societe)` ; `app(SaisirCodeDeConfirmationAction::class)` ; `->handle($siren, $code, 'autre@exemple.fr', 'un-mot-de-passe-sur', 'un-mot-de-passe-sur', '192.0.2.20')` ; `app(TenantContext::class)` ; `->handle($siren, $code, (string) $inscrit->email, self::MOT_DE_PASSE_CHOISI, '', '192.0.2.10')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (12) :

~~~~~
1. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::codeDuCourrier()
2. $this->fail("Au bout de {$limite} s, l'autre processus tourne sans attendre de verrou que tient le test : l'opération concurrente ne passerait pas après celle du test.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::attendreQueLeProcessusAttendeUnVerrou()
3. $this->assertInstanceOf(InvokedProcess::class, $concurrente)
4. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::attendreLeProcessusConcurrent()
5. $this->assertFalse($resultat->successful())
6. $this->assertStringContainsString(SaisirCodeDeConfirmationAction::MESSAGE_CODE_FAUX, $resultat->errorOutput())
7. $this->assertTrue($proprietaire->is($inscrit))
8. $this->assertTrue($societe->fresh()->estValidee())
9. $this->assertSame([[$inscrit->id, RoleSociete::Proprietaire->value, 'actif']], User::query()->where('societe_id', $societe->id)->orderBy('id')->get()->map(fn (User $compte): array => [$compte->id, $compte->role_societe->value, $compte->statut->value])->all())
10. $this->assertSame(1, app(TenantContext::class)->runAsSociete($societe, fn (): int => EntreeAudit::query()->where('action', ActionAuditee::SocieteValidee->value)->count()))
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_magasin_cree_pendant_la_validation_de_la_societe_est_mis_en_activite`

- **Ligne** : 83
- **Sort** : adapter
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : aides : `inscrireUneSociete()`, `creerLeMagasinDuSiege()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->creerLeMagasinDuSiege($societe)` ; `app(SaisirCodeDeConfirmationAction::class)` ; `->handle($siren, $code, $email, $motDePasse, '', '192.0.2.10')` ; `app(TenantContext::class)` ; `app(CreerEtablissementAction::class)` ; `->handle($societe->proprietaire, $societe, ['nom' => 'Nouveau magasin', 'nic' => MagasinFactory::nicLibre($societe)])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (12) :

~~~~~
1. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::codeDuCourrier()
2. $this->fail("Au bout de {$limite} s, l'autre processus tourne sans attendre de verrou que tient le test : l'opération concurrente ne passerait pas après celle du test.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::attendreQueLeProcessusAttendeUnVerrou()
3. $this->assertInstanceOf(InvokedProcess::class, $concurrente)
4. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::attendreLeProcessusConcurrent()
5. $this->assertTrue($resultat->successful(), $resultat->errorOutput())
6. $this->assertTrue($societe->fresh()->estValidee())
7. $this->assertCount(2, $magasins)
8. $this->assertSame($magasins, SiretMagasin::query()->orderBy('magasin_id')->pluck('magasin_id')->all())
9. $this->assertSame($magasins, PeriodeActivite::query()->whereNull('fin')->orderBy('magasin_id')->pluck('magasin_id')->all())
10. $this->assertTrue($nouveau->fresh()->peutVendre())
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
