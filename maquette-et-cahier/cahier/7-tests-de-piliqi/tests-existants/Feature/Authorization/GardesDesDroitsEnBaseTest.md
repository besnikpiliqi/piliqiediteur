# `tests/Feature/Authorization/GardesDesDroitsEnBaseTest.php`

- **Sort du fichier** : adapter
- **Module** : 1 (18)
- **Objet** : Rôles, autorisations et contrôle des droits.
- **Tests** : 18 ; **assertions** (développées dans les aides) : 178 ; sorts : adapter 17, garder 1

## `test_la_migration_pose_chaque_garde_telle_que_poser_l_ecrit`

- **Ligne** : 73
- **Sort** : garder
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/ReglesDeLaBase/IdentifiantTest` · `test_garde_identifiants`
- **Données de départ** : préparation : setUp ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `GARDES`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (5) :

~~~~~
1. $this->assertSame($reposees, $this->gardesDesMigrations)
2. $this->assertNotContains([], array_column($reposees, 'declencheurs'))
3. $this->assertNotContains(null, array_column($reposees, 'fonction'))
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_base_refuse_une_affectation_au_proprietaire`

- **Ligne** : 82
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/ReglesDeLaBase/AffectationTest` · `test_affectations_societe_id_etablissement_id_foreign`
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `GARDES`.
- **Geste** : `DB::table('affectations')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertStringContainsString($refus, $refusDeLaBase->getMessage(), $cas) ⟵ GardesDesDroitsEnBaseTest::refusee()
3. $this->fail("La base aurait dû refuser cette écriture ({$refus}). {$cas}") ⟵ GardesDesDroitsEnBaseTest::refusee()
4. $this->assertStringContainsString($refus, $refusDeLaBase->getMessage(), $cas) ⟵ GardesDesDroitsEnBaseTest::refusee()
5. $this->fail("La base aurait dû refuser cette écriture ({$refus}). {$cas}") ⟵ GardesDesDroitsEnBaseTest::refusee()
6. $this->assertSame(0, Affectation::query()->where('user_id', $proprietaire->id)->count())
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_base_refuse_un_role_de_magasin_inconnu`

- **Ligne** : 97
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/ReglesDeLaBase/UserTest` · `test_users_role_coherent_avec_les_droits`
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `GARDES`.
- **Geste** : `DB::table('affectations')` ; `DB::table('users')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (11) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertStringContainsString($refus, $refusDeLaBase->getMessage(), $cas) ⟵ GardesDesDroitsEnBaseTest::refusee()
3. $this->fail("La base aurait dû refuser cette écriture ({$refus}). {$cas}") ⟵ GardesDesDroitsEnBaseTest::refusee()
4. $this->assertStringContainsString($refus, $refusDeLaBase->getMessage(), $cas) ⟵ GardesDesDroitsEnBaseTest::refusee()
5. $this->fail("La base aurait dû refuser cette écriture ({$refus}). {$cas}") ⟵ GardesDesDroitsEnBaseTest::refusee()
6. $this->assertStringContainsString($refus, $refusDeLaBase->getMessage(), $cas) ⟵ GardesDesDroitsEnBaseTest::refusee()
7. $this->fail("La base aurait dû refuser cette écriture ({$refus}). {$cas}") ⟵ GardesDesDroitsEnBaseTest::refusee()
8. $this->assertSame(RoleMagasin::Vendeur, $affectation->fresh()->role)
9. $this->assertSame(RoleSociete::Membre, $vendeur->refresh()->role_societe)
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_base_refuse_une_affectation_globale_ou_sans_role_a_un_membre`

- **Ligne** : 115
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/ReglesDeLaBase/AffectationTest` · `test_affectations_un_etablissement_par_membre`
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `GARDES`.
- **Geste** : `DB::table('affectations')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertStringContainsString($refus, $refusDeLaBase->getMessage(), $cas) ⟵ GardesDesDroitsEnBaseTest::refusee()
3. $this->fail("La base aurait dû refuser cette écriture ({$refus}). {$cas}") ⟵ GardesDesDroitsEnBaseTest::refusee()
4. $this->assertStringContainsString($refus, $refusDeLaBase->getMessage(), $cas) ⟵ GardesDesDroitsEnBaseTest::refusee()
5. $this->fail("La base aurait dû refuser cette écriture ({$refus}). {$cas}") ⟵ GardesDesDroitsEnBaseTest::refusee()
6. $this->assertStringContainsString($refus, $refusDeLaBase->getMessage(), $cas) ⟵ GardesDesDroitsEnBaseTest::refusee()
7. $this->fail("La base aurait dû refuser cette écriture ({$refus}). {$cas}") ⟵ GardesDesDroitsEnBaseTest::refusee()
8. $this->assertSame([$magasin->id], Affectation::query()->where('user_id', $vendeur->id)->pluck('magasin_id')->all())
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_base_refuse_une_affectation_avec_role_a_un_administrateur`

- **Ligne** : 128
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/ReglesDeLaBase/AffectationTest` · `test_affectations_coherentes_avec_le_role`
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `administrateur()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `GARDES`.
- **Geste** : `DB::table('affectations')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertStringContainsString($refus, $refusDeLaBase->getMessage(), $cas) ⟵ GardesDesDroitsEnBaseTest::refusee()
3. $this->fail("La base aurait dû refuser cette écriture ({$refus}). {$cas}") ⟵ GardesDesDroitsEnBaseTest::refusee()
4. $this->assertStringContainsString($refus, $refusDeLaBase->getMessage(), $cas) ⟵ GardesDesDroitsEnBaseTest::refusee()
5. $this->fail("La base aurait dû refuser cette écriture ({$refus}). {$cas}") ⟵ GardesDesDroitsEnBaseTest::refusee()
6. $this->assertNull($sonAffectation->fresh()->role)
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_base_refuse_qu_un_administrateur_ait_a_la_fois_tous_les_magasins_et_une_selection`

- **Ligne** : 146
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/ReglesDeLaBase/UserTest` · `test_users_administrateur_avec_une_portee`
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `administrateur()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `GARDES`.
- **Geste** : `DB::table('affectations')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertStringContainsString($refus, $refusDeLaBase->getMessage(), $cas) ⟵ GardesDesDroitsEnBaseTest::refusee()
3. $this->fail("La base aurait dû refuser cette écriture ({$refus}). {$cas}") ⟵ GardesDesDroitsEnBaseTest::refusee()
4. $this->assertStringContainsString($refus, $refusDeLaBase->getMessage(), $cas) ⟵ GardesDesDroitsEnBaseTest::refusee()
5. $this->fail("La base aurait dû refuser cette écriture ({$refus}). {$cas}") ⟵ GardesDesDroitsEnBaseTest::refusee()
6. $this->assertSame([$magasin->id], Affectation::query()->where('user_id', $deLaSelection->id)->pluck('magasin_id')->all())
7. $this->assertSame([null], Affectation::query()->where('user_id', $deTous->id)->pluck('magasin_id')->all())
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_garde_compare_une_affectation_d_administrateur_a_ses_autres_affectations_jamais_a_elle_meme`

- **Ligne** : 167
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/ReglesDeLaBase/AffectationTest` · `test_affectations_portee_de_l_administrateur`
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `administrateur()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `GARDES`.
- **Geste** : `DB::table('affectations')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertStringContainsString($refus, $refusDeLaBase->getMessage(), $cas) ⟵ GardesDesDroitsEnBaseTest::refusee()
3. $this->fail("La base aurait dû refuser cette écriture ({$refus}). {$cas}") ⟵ GardesDesDroitsEnBaseTest::refusee()
4. $this->assertSame($autre->id, $versUnSeul)
5. $this->assertNull($saSeuleAffectation->fresh()->magasin_id)
6. $this->assertEqualsCanonicalizing([$magasin->id, $autre->id], Affectation::query()->where('user_id', $deDeux->id)->pluck('magasin_id')->all())
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_base_refuse_une_case_sur_une_affectation_de_responsable`

- **Ligne** : 190
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/ReglesDeLaBase/AutorisationAffectationTest` · `test_autorisations_affectations_sans_responsable`
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `responsable()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `GARDES`.
- **Geste** : `DB::table('autorisations_affectations')` ; `DB::table('affectations')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertStringContainsString($refus, $refusDeLaBase->getMessage(), $cas) ⟵ GardesDesDroitsEnBaseTest::refusee()
3. $this->fail("La base aurait dû refuser cette écriture ({$refus}). {$cas}") ⟵ GardesDesDroitsEnBaseTest::refusee()
4. $this->assertStringContainsString($refus, $refusDeLaBase->getMessage(), $cas) ⟵ GardesDesDroitsEnBaseTest::refusee()
5. $this->fail("La base aurait dû refuser cette écriture ({$refus}). {$cas}") ⟵ GardesDesDroitsEnBaseTest::refusee()
6. $this->assertSame([], $affectationDuResponsable->autorisations())
7. $this->assertSame(RoleMagasin::Vendeur, $affectationDuVendeur->fresh()->role)
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_base_refuse_la_case_des_graphiques_a_un_vendeur_ou_a_un_observateur`

- **Ligne** : 212
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/CocherLesAutorisationsTest` · `test_cases_jamais_au_vendeur_ni_a_l_observateur`
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `GARDES`.
- **Geste** : `DB::table('autorisations_affectations')` ; `DB::table('affectations')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertStringContainsString($refus, $refusDeLaBase->getMessage(), $cas) ⟵ GardesDesDroitsEnBaseTest::refusee()
3. $this->fail("La base aurait dû refuser cette écriture ({$refus}). {$cas}") ⟵ GardesDesDroitsEnBaseTest::refusee()
4. $this->assertStringContainsString($refus, $refusDeLaBase->getMessage(), $cas) ⟵ GardesDesDroitsEnBaseTest::refusee()
5. $this->fail("La base aurait dû refuser cette écriture ({$refus}). {$cas}") ⟵ GardesDesDroitsEnBaseTest::refusee()
6. $this->assertSame([PermissionRegistry::FACTURE_VIEW], $affectationDuVendeur->autorisations())
7. $this->assertSame(RoleMagasin::Responsable, $affectationDuResponsable->fresh()->role)
8. $this->assertSame([PermissionRegistry::GRAPHIQUES_VOIR], $affectationDuResponsable->autorisations())
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_base_refuse_les_cases_des_charges_hors_des_comptes_permis`

- **Ligne** : 237
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/ReglesDeLaBase/AffectationTest` · `test_affectations_coherentes_avec_le_role`
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `membre()`, `administrateur()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `GARDES`.
- **Geste** : `DB::table('autorisations_affectations')` ; `DB::table('affectations')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (14) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertStringContainsString($refus, $refusDeLaBase->getMessage(), $cas) ⟵ GardesDesDroitsEnBaseTest::refusee()
3. $this->fail("La base aurait dû refuser cette écriture ({$refus}). {$cas}") ⟵ GardesDesDroitsEnBaseTest::refusee()
4. $this->assertStringContainsString($refus, $refusDeLaBase->getMessage(), $cas) ⟵ GardesDesDroitsEnBaseTest::refusee()
5. $this->fail("La base aurait dû refuser cette écriture ({$refus}). {$cas}") ⟵ GardesDesDroitsEnBaseTest::refusee()
6. $this->assertStringContainsString($refus, $refusDeLaBase->getMessage(), $cas) ⟵ GardesDesDroitsEnBaseTest::refusee()
7. $this->fail("La base aurait dû refuser cette écriture ({$refus}). {$cas}") ⟵ GardesDesDroitsEnBaseTest::refusee()
8. $this->assertStringContainsString($refus, $refusDeLaBase->getMessage(), $cas) ⟵ GardesDesDroitsEnBaseTest::refusee()
9. $this->fail("La base aurait dû refuser cette écriture ({$refus}). {$cas}") ⟵ GardesDesDroitsEnBaseTest::refusee()
10. $this->assertSame([PermissionRegistry::FACTURE_VIEW], $affectationDuVendeur->autorisations())
11. $this->assertSame([PermissionRegistry::CHARGES_AJOUTER], $affectationDuResponsable->fresh()->autorisations())
12. $this->assertNotContains(PermissionRegistry::CHARGES_VALIDER, $affectationDeLAdministrateur->autorisations())
13. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
14. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_modele_refuse_une_affectation_incoherente_avant_la_base`

- **Ligne** : 265
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/ReglesDeLaBase/AffectationTest` · `test_affectations_coherentes_avec_le_role`
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `administrateur()`, `membre()`, `responsable()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `GARDES`.
- **Geste** : `(new Affectation)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => $affectation->save(), LogicException::class, $message)
3. $this->assertThrows(fn () => Affectation::query()->where('user_id', $responsable->id)->sole()->cocher([PermissionRegistry::FACTURE_VIEW]), LogicException::class, AffectationsDesMembres::MESSAGE_RESPONSABLE_SANS_CASE,)
4. $this->assertSame($avant, Affectation::query()->orderBy('id')->get(['id', 'user_id', 'magasin_id', 'role'])->toArray())
5. $this->assertSame([], Affectation::query()->where('user_id', $responsable->id)->sole()->autorisations())
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_base_refuse_une_autorisation_de_societe_a_qui_n_est_pas_administrateur`

- **Ligne** : 295
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/ReglesDeLaBase/AutorisationSocieteTest` · `test_autorisations_societe_administrateur_seul`
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `proprietaireDe()`, `responsable()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `GARDES`.
- **Geste** : `DB::table('autorisations_societe')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertStringContainsString($refus, $refusDeLaBase->getMessage(), $cas) ⟵ GardesDesDroitsEnBaseTest::refusee()
3. $this->fail("La base aurait dû refuser cette écriture ({$refus}). {$cas}") ⟵ GardesDesDroitsEnBaseTest::refusee()
4. $this->assertSame(0, DB::table('autorisations_societe')->count())
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_base_refuse_de_retrograder_un_administrateur_qui_garde_une_affectation_globale_ou_une_autorisation_de_societe`

- **Ligne** : 309
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/ReglesDeLaBase/AutorisationSocieteTest` · `test_autorisations_societe_administrateur_seul`
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `administrateur()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `GARDES`.
- **Geste** : `DB::table('affectations')` ; `DB::table('users')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertStringContainsString($refus, $refusDeLaBase->getMessage(), $cas) ⟵ GardesDesDroitsEnBaseTest::refusee()
3. $this->fail("La base aurait dû refuser cette écriture ({$refus}). {$cas}") ⟵ GardesDesDroitsEnBaseTest::refusee()
4. $this->assertStringContainsString($refus, $refusDeLaBase->getMessage(), $cas) ⟵ GardesDesDroitsEnBaseTest::refusee()
5. $this->fail("La base aurait dû refuser cette écriture ({$refus}). {$cas}") ⟵ GardesDesDroitsEnBaseTest::refusee()
6. $this->assertSame([RoleSociete::Administrateur, RoleSociete::Administrateur], [$deTous->refresh()->role_societe, $autorise->refresh()->role_societe])
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_base_refuse_de_rendre_proprietaire_ou_collaborateur_hors_d_un_cabinet_un_compte_qui_garde_des_droits`

- **Ligne** : 327
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/ReglesDeLaBase/UserTest` · `test_users_role_coherent_avec_les_droits`
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `membre()`, `administrateur()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `GARDES`.
- **Geste** : `DB::table('affectations')` ; `DB::table('users')` ; `$this->retirerLeDeclencheur('users', GardesDesCabinets::EXPERT_COMPTABLE_DE_SA_DECLARATION)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertStringContainsString($refus, $refusDeLaBase->getMessage(), $cas) ⟵ GardesDesDroitsEnBaseTest::refusee()
3. $this->fail("La base aurait dû refuser cette écriture ({$refus}). {$cas}") ⟵ GardesDesDroitsEnBaseTest::refusee()
4. $this->assertStringContainsString($refus, $refusDeLaBase->getMessage(), $cas) ⟵ GardesDesDroitsEnBaseTest::refusee()
5. $this->fail("La base aurait dû refuser cette écriture ({$refus}). {$cas}") ⟵ GardesDesDroitsEnBaseTest::refusee()
6. $this->assertSame(RoleSociete::Membre, $vendeur->refresh()->role_societe)
7. $this->assertSame(RoleSociete::Administrateur, $administrateur->refresh()->role_societe)
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_base_refuse_une_affectation_de_membre_hors_du_magasin_de_son_identifiant`

- **Ligne** : 359
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/ReglesDeLaBase/AffectationTest` · `test_affectations_un_etablissement_par_membre`
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `GARDES`.
- **Geste** : `DB::table('affectations')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertStringContainsString($refus, $refusDeLaBase->getMessage(), $cas) ⟵ GardesDesDroitsEnBaseTest::refusee()
3. $this->fail("La base aurait dû refuser cette écriture ({$refus}). {$cas}") ⟵ GardesDesDroitsEnBaseTest::refusee()
4. $this->assertStringContainsString($refus, $refusDeLaBase->getMessage(), $cas) ⟵ GardesDesDroitsEnBaseTest::refusee()
5. $this->fail("La base aurait dû refuser cette écriture ({$refus}). {$cas}") ⟵ GardesDesDroitsEnBaseTest::refusee()
6. $this->assertSame([$magasin->id], Affectation::query()->where('user_id', $vendeur->id)->pluck('magasin_id')->all())
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_base_refuse_un_role_de_societe_que_la_societe_ou_le_compte_contredit`

- **Ligne** : 381
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/ReglesDeLaBase/UserTest` · `test_users_role_coherent_avec_les_droits`
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `membre()`, `administrateur()`, `collaborateur()`, `ouvrirUnCabinet()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `GARDES`.
- **Geste** : `DB::table('affectations')` ; `DB::table('users')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (16) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. $this->assertStringContainsString($refus, $refusDeLaBase->getMessage(), $cas) ⟵ GardesDesDroitsEnBaseTest::refusee()
5. $this->fail("La base aurait dû refuser cette écriture ({$refus}). {$cas}") ⟵ GardesDesDroitsEnBaseTest::refusee()
6. $this->assertStringContainsString($refus, $refusDeLaBase->getMessage(), $cas) ⟵ GardesDesDroitsEnBaseTest::refusee()
7. $this->fail("La base aurait dû refuser cette écriture ({$refus}). {$cas}") ⟵ GardesDesDroitsEnBaseTest::refusee()
8. $this->assertStringContainsString($refus, $refusDeLaBase->getMessage(), $cas) ⟵ GardesDesDroitsEnBaseTest::refusee()
9. $this->fail("La base aurait dû refuser cette écriture ({$refus}). {$cas}") ⟵ GardesDesDroitsEnBaseTest::refusee()
10. $this->assertStringContainsString($refus, $refusDeLaBase->getMessage(), $cas) ⟵ GardesDesDroitsEnBaseTest::refusee()
11. $this->fail("La base aurait dû refuser cette écriture ({$refus}). {$cas}") ⟵ GardesDesDroitsEnBaseTest::refusee()
12. $this->assertStringContainsString($refus, $refusDeLaBase->getMessage(), $cas) ⟵ GardesDesDroitsEnBaseTest::refusee()
13. $this->fail("La base aurait dû refuser cette écriture ({$refus}). {$cas}") ⟵ GardesDesDroitsEnBaseTest::refusee()
14. $this->assertSame([RoleSociete::Membre, RoleSociete::Administrateur, RoleSociete::Collaborateur], [$vendeur->refresh()->role_societe, $sansDroits->refresh()->role_societe, $collaborateur->refresh()->role_societe])
15. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
16. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_transitions_permises_passent`

- **Ligne** : 409
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/ReglesDeLaBase/UserTest` · `test_users_role_coherent_avec_les_droits`
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `proprietaireDe()`, `membre()`, `administrateur()`, `ouvrirUnCabinet()`, `proprietaireDuCabinet()`, `collaborateur()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `GARDES`.
- **Geste** : `app(ModifierMembreAction::class)` ; `->handle($proprietaire, $vendeur, RoleMagasin::Responsable)` ; `app(ChangerLeRoleDeSocieteAction::class)` ; `DB::transaction(function () use ($proprietaire, $nouveauProprietaire, $magasin): void { DB::table('affectations')->where('user_id', $nouveauProprieta…` ; `DB::table('affectations')` ; `DB::table('autorisations_societe')` ; `DB::table('users')` ; `app(ChangerStatutCompteAction::class)` ….
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (16) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame([RoleMagasin::Responsable, []], [Affectation::query()->where('user_id', $vendeur->id)->sole()->role, Affectation::query()->where('user_id', $vendeur->id)->sole()->autorisations()])
3. $this->assertTrue($futurAdministrateur->refresh()->estAdministrateur())
4. $this->assertTrue($futurAdministrateur->refresh()->estMembre())
5. $this->assertSame([], $futurAdministrateur->autorisationsDeSociete())
6. $this->assertTrue($nouveauProprietaire->refresh()->estProprietaire())
7. $this->assertTrue($proprietaire->refresh()->estAdministrateur())
8. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
9. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
10. $this->assertSame([true, true], [$collaborateur->refresh()->estCollaborateur(), $collaborateur->estRetire()])
11. $this->assertSame([true, true], [$collaborateur->refresh()->estCollaborateur(), $collaborateur->estActif()])
12. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
13. $this->assertSame([true, true], [$expert->refresh()->estExpertComptable(), $expert->estSuspendu()])
14. $this->assertSame([true, true], [$expert->refresh()->estExpertComptable(), $expert->estRetire()])
15. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
16. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_base_refuse_un_expert_comptable_dans_un_cabinet_avec_une_affectation_une_autorisation_de_societe_ou_son_identifiant_pour_mot_de_passe`

- **Ligne** : 465
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/ReglesDeLaBase/AutorisationSocieteTest` · `test_autorisations_societe_administrateur_seul`
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnCabinet()`, `collaborateur()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `GARDES`.
- **Geste** : `$this->declarerSonExpertComptable($magasin)` ; `DB::table('affectations')` ; `DB::table('autorisations_societe')` ; `DB::table('users')` ; `$this->retirerLeDeclencheur('users', GardesDesCabinets::EXPERT_COMPTABLE_DE_SA_DECLARATION)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (16) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertStringContainsString($refus, $refusDeLaBase->getMessage(), $cas) ⟵ GardesDesDroitsEnBaseTest::refusee()
3. $this->fail("La base aurait dû refuser cette écriture ({$refus}). {$cas}") ⟵ GardesDesDroitsEnBaseTest::refusee()
4. $this->assertStringContainsString($refus, $refusDeLaBase->getMessage(), $cas) ⟵ GardesDesDroitsEnBaseTest::refusee()
5. $this->fail("La base aurait dû refuser cette écriture ({$refus}). {$cas}") ⟵ GardesDesDroitsEnBaseTest::refusee()
6. $this->assertStringContainsString($refus, $refusDeLaBase->getMessage(), $cas) ⟵ GardesDesDroitsEnBaseTest::refusee()
7. $this->fail("La base aurait dû refuser cette écriture ({$refus}). {$cas}") ⟵ GardesDesDroitsEnBaseTest::refusee()
8. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
9. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
10. $this->assertStringContainsString($refus, $refusDeLaBase->getMessage(), $cas) ⟵ GardesDesDroitsEnBaseTest::refusee()
11. $this->fail("La base aurait dû refuser cette écriture ({$refus}). {$cas}") ⟵ GardesDesDroitsEnBaseTest::refusee()
12. $this->assertSame(0, DB::table('affectations')->where('user_id', $expert->id)->count())
13. $this->assertSame([RoleSociete::ExpertComptable, false], [$expert->refresh()->role_societe, (bool) $expert->mot_de_passe_est_l_identifiant])
14. $this->assertSame(RoleSociete::Collaborateur, $collaborateur->refresh()->role_societe)
15. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
16. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
