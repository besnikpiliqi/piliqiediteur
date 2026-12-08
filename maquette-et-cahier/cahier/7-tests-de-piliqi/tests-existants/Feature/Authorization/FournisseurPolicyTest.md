# `tests/Feature/Authorization/FournisseurPolicyTest.php`

- **Sort du fichier** : adapter
- **Module** : 4 (7)
- **Objet** : Autorisations du catalogue (clients, fournisseurs, services).
- **Tests** : 7 ; **assertions** (développées dans les aides) : 54 ; sorts : adapter 7

## `test_un_magasin_n_archive_aucun_fournisseur_quel_que_soit_le_role`

- **Ligne** : 52
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : préparation : DataProvider ; fabriques : `Fournisseur` ; aides : `ouvrirUneSociete()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertFalse($membre->can('deleteAny', Fournisseur::class))
3. $this->assertFalse($membre->can('delete', $fournisseur))
4. $this->assertFalse($membre->can('forceDelete', $fournisseur))
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_magasin_ne_restaure_aucun_fournisseur_quel_que_soit_le_role`

- **Ligne** : 67
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : préparation : DataProvider ; aides : `ouvrirUneSociete()`, `membre()`, `fournisseurArchive()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertFalse($membre->can('restore', $fournisseur))
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_proprietaire_n_archive_ni_ne_restaure_dans_un_magasin`

- **Ligne** : 80
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : fabriques : `User`, `Fournisseur` ; aides : `ouvrirUneSociete()`, `fournisseurArchive()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire->can('delete', $fournisseur))
3. $this->assertFalse($proprietaire->can('deleteAny', Fournisseur::class))
4. $this->assertFalse($proprietaire->can('restore', $archive))
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_fournisseur_archive_ne_se_modifie_pas_dans_un_magasin_et_ne_s_efface_jamais`

- **Ligne** : 98
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : fabriques : `User`, `Fournisseur` ; aides : `ouvrirUneSociete()`, `fournisseurArchive()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertTrue($proprietaire->can('update', $fournisseur))
3. $this->assertFalse($proprietaire->can('update', $archive))
4. $this->assertFalse($proprietaire->can('forceDelete', $archive))
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_modifier_une_fiche_dans_un_magasin_exige_de_voir_et_de_modifier`

- **Ligne** : 133
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : préparation : DataProvider ; fabriques : `Fournisseur` ; aides : `ouvrirUneSociete()`, `membre()`, `fournisseurModifiePar()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame($permis, $membre->can('updateAny', Fournisseur::class))
3. $this->assertSame($permis, $membre->can('update', $fournisseur))
4. $this->assertSame('0400000000', $modifier()->telephone)
5. $this->assertThrows($modifier, AuthorizationException::class, LecteurDesDroits::REFUS)
6. $this->assertSame($avant, $this->instantaneDesTables('fournisseurs', 'journal_audit'))
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_voir_et_modifier_dans_un_magasin_ne_modifient_rien_ailleurs`

- **Ligne** : 162
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `membre()`, `fournisseurCreeDans()`, `fournisseurModifiePar()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ModifierUneFicheAction::class)` ; `->handle($membre, $ficheDAilleurs, FicheLue::de($ficheDAilleurs)->valeurs(), ['telephone' => '0400000000'])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (12) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
3. $this->assertTrue(Gate::forUser($membre)->allows('updateAny', Fournisseur::class))
4. $this->assertTrue(Gate::forUser($membre)->allows('update', $fiche))
5. $this->assertFalse(Gate::forUser($membre)->allows('update', $ficheDAilleurs))
6. $this->assertFalse(Gate::forUser($membre)->allows('updateAny', Fournisseur::class), $lieu->nom)
7. $this->assertFalse(Gate::forUser($membre)->allows('update', $fiche), $lieu->nom)
8. $this->assertThrows(fn (): Fournisseur => $this->fournisseurModifiePar($membre, $autre, $fiche, ['telephone' => '0400000000']), AuthorizationException::class, LecteurDesDroits::REFUS,)
9. $this->assertThrows(fn (): mixed => $contexte->runAs($magasin, fn (): mixed => app(ModifierUneFicheAction::class)->handle($membre, $ficheDAilleurs, FicheLue::de($ficheDAilleurs)->valeurs(), ['telephone' => '0400000000'])), LogicException::class, ArchiverUneFicheAction::REFUS_INTROUVABLE,)
10. $this->assertSame($avant, $this->instantaneDesTables('fournisseurs', 'journal_audit'))
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_ancienne_case_d_archivage_des_fournisseurs_n_existe_plus`

- **Ligne** : 208
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : aides : `ouvrirUneSociete()`, `membre()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ModifierMembreAction::class)` ; `->handle($this->proprietaireDe($magasin), $vendeur, RoleMagasin::Vendeur, [PermissionRegistry::FOURNISSEUR_VIEW, $ancienne])` ; `DB::table('autorisations_affectations')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (12) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertNotContains($ancienne, PermissionRegistry::toutes())
3. $this->assertArrayNotHasKey($ancienne, PermissionRegistry::libelles())
4. $this->assertNotContains($ancienne, PermissionRegistry::modeleDeLAdministrateur(TypeDActivite::Commerce))
5. $this->assertNotContains($ancienne, PermissionRegistry::duCabinet(TypeDActivite::Commerce))
6. $this->assertNotContains($ancienne, $role->permissionsParDefaut(TypeDActivite::Commerce), $role->value)
7. $this->assertFalse(DB::table('referentiel_autorisations_magasin')->where('cle', $ancienne)->exists())
8. $this->assertThrows(fn () => app(ModifierMembreAction::class)->handle($this->proprietaireDe($magasin), $vendeur, RoleMagasin::Vendeur, [PermissionRegistry::FOURNISSEUR_VIEW, $ancienne]), InvalidArgumentException::class, 'Autorisation inconnue : '.$ancienne,)
9. $this->assertThrows($this->dansUnPointDeSauvegarde(fn (): bool => DB::table('autorisations_affectations')->insert(['affectation_id' => $affectation->id, 'autorisation' => $ancienne])), QueryException::class, 'autorisations_affectations_autorisation_foreign',)
10. $this->assertSame([PermissionRegistry::FOURNISSEUR_VIEW], $affectation->autorisations())
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
