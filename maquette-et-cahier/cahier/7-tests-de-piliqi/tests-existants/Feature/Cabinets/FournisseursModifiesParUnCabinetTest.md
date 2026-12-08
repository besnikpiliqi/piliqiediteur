# `tests/Feature/Cabinets/FournisseursModifiesParUnCabinetTest.php`

- **Sort du fichier** : adapter
- **Module** : 14 (16)
- **Objet** : Ce que le lien ouvre au cabinet chez son client.
- **Tests** : 16 ; **assertions** (développées dans les aides) : 172 ; sorts : adapter 16

## `test_avec_la_case_le_compte_modifie_une_fiche_de_la_societe_dans_chaque_magasin_ouvert`

- **Ligne** : 190
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : préparation : DataProvider ; aides : `avecLaModification()`, `fournisseurCreeDans()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `CABINET`, `EXPERT`.
- **Geste** : `$this->archiverLeFournisseurDeLaSociete($archivee)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
  - A8 : aucun compte d'un cabinet n'ouvre un établissement du client ; il lit dans le dossier du client (`cabinets.md`, 07/12/2026).
  - A11 : ce que le test permet au cabinet chez son client hors des huit cases devient refusé ; ses refus restent, sans condition (`cabinets.md`).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FournisseursModifiesParUnCabinetTest::monde() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FournisseursModifiesParUnCabinetTest::monde() → TestCase::ouvrirUneSociete()
3. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ FournisseursModifiesParUnCabinetTest::monde() → TestCase::ouvrirUnCabinet()
4. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ FournisseursModifiesParUnCabinetTest::monde() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
5. $this->assertTrue($this->peut($monde['compte'], $magasin, 'updateAny', Fournisseur::class), "{$nom} : updateAny")
6. $this->assertTrue($this->peut($monde['compte'], $magasin, 'update', $monde['fiche']), "{$nom} : update")
7. $this->assertFalse($this->peut($monde['compte'], $magasin, 'update', $monde['ficheDeParis']), "{$nom} : la fiche d'une autre société")
8. $this->assertFalse($this->peut($monde['compte'], $magasin, 'update', $archivee), "{$nom} : la fiche archivée")
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_sans_la_case_le_compte_ne_modifie_aucune_fiche`

- **Ligne** : 212
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : préparation : DataProvider ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `CABINET`, `EXPERT`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
  - A8 : aucun compte d'un cabinet n'ouvre un établissement du client ; il lit dans le dossier du client (`cabinets.md`, 07/12/2026).
  - A11 : ce que le test permet au cabinet chez son client hors des huit cases devient refusé ; ses refus restent, sans condition (`cabinets.md`).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FournisseursModifiesParUnCabinetTest::monde() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FournisseursModifiesParUnCabinetTest::monde() → TestCase::ouvrirUneSociete()
3. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ FournisseursModifiesParUnCabinetTest::monde() → TestCase::ouvrirUnCabinet()
4. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ FournisseursModifiesParUnCabinetTest::monde() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
5. $this->assertFalse($this->peut($monde['compte'], $magasin, 'updateAny', Fournisseur::class), "{$nom} : updateAny")
6. $this->assertFalse($this->peut($monde['compte'], $magasin, 'update', $monde['fiche']), "{$nom} : update")
7. $this->assertTrue($this->peut($monde['compte'], $magasin, 'create', Fournisseur::class), "{$nom} : create")
8. $this->assertTrue($this->peut($monde['compte'], $magasin, 'view', $monde['fiche']), "{$nom} : view")
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_avec_la_modification_sans_la_consultation_le_compte_ne_modifie_aucune_fiche`

- **Ligne** : 233
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : préparation : DataProvider ; aides : `avecLaModification()`, `fournisseurModifiePar()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `CABINET`, `EXPERT`.
- **Geste** : `app(TenantContext::class)` ; `app(ModifierUneFicheAction::class)` ; `->handle($monde['compte'], Fournisseur::query()->findOrFail($monde['fiche']->id), $lue, ['telephone' => '0400000000'])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
  - A8 : aucun compte d'un cabinet n'ouvre un établissement du client ; il lit dans le dossier du client (`cabinets.md`, 07/12/2026).
  - A11 : ce que le test permet au cabinet chez son client hors des huit cases devient refusé ; ses refus restent, sans condition (`cabinets.md`).
- **Assertions** (13) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FournisseursModifiesParUnCabinetTest::monde() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FournisseursModifiesParUnCabinetTest::monde() → TestCase::ouvrirUneSociete()
3. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ FournisseursModifiesParUnCabinetTest::monde() → TestCase::ouvrirUnCabinet()
4. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ FournisseursModifiesParUnCabinetTest::monde() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
5. $this->assertFalse($this->peut($monde['compte'], $magasin, 'updateAny', Fournisseur::class), "{$nom} : updateAny")
6. $this->assertFalse($this->peut($monde['compte'], $magasin, 'update', $monde['fiche']), "{$nom} : update")
7. $this->assertFalse($this->peut($monde['compte'], $magasin, 'view', $monde['fiche']), "{$nom} : view")
8. $this->assertThrows(fn (): Fournisseur => $this->fournisseurModifiePar($monde['compte'], $magasin, $monde['fiche'], ['telephone' => '0400000000']), AuthorizationException::class, LecteurDesDroits::REFUS,)
9. $this->assertThrows(fn (): mixed => app(TenantContext::class)->runAs($magasin, fn (): mixed => app(ModifierUneFicheAction::class)->handle($monde['compte'], Fournisseur::query()->findOrFail($monde['fiche']->id), $lue, ['telephone' => '0400000000'])), AuthorizationException::class, LecteurDesDroits::REFUS,)
10. $this->assertSame($avant, $this->instantane())
11. $this->assertSame('0100000000', $this->chargee($monde['lyon1'], $monde['fiche']->id)->telephone)
12. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
13. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_archiver_restaurer_et_supprimer_ne_sont_jamais_permis_meme_avec_toutes_les_cases`

- **Ligne** : 267
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : préparation : DataProvider ; aides : `fournisseurCreeDans()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `CABINET`, `EXPERT`.
- **Geste** : `$this->archiverLeFournisseurDeLaSociete($archivee)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
  - A8 : aucun compte d'un cabinet n'ouvre un établissement du client ; il lit dans le dossier du client (`cabinets.md`, 07/12/2026).
  - A11 : ce que le test permet au cabinet chez son client hors des huit cases devient refusé ; ses refus restent, sans condition (`cabinets.md`).
- **Assertions** (11) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FournisseursModifiesParUnCabinetTest::monde() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FournisseursModifiesParUnCabinetTest::monde() → TestCase::ouvrirUneSociete()
3. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ FournisseursModifiesParUnCabinetTest::monde() → TestCase::ouvrirUnCabinet()
4. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ FournisseursModifiesParUnCabinetTest::monde() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
5. $this->assertTrue($this->peut($monde['compte'], $magasin, 'updateAny', Fournisseur::class), "{$nom} : updateAny")
6. $this->assertFalse($this->peut($monde['compte'], $magasin, 'delete', $monde['fiche']), "{$nom} : delete")
7. $this->assertFalse($this->peut($monde['compte'], $magasin, 'deleteAny', Fournisseur::class), "{$nom} : deleteAny")
8. $this->assertFalse($this->peut($monde['compte'], $magasin, 'restore', $archivee), "{$nom} : restore")
9. $this->assertFalse($this->peut($monde['compte'], $magasin, 'forceDelete', $monde['fiche']), "{$nom} : forceDelete")
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_magasin_hors_de_la_selection_du_client_ne_modifie_rien`

- **Ligne** : 289
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : préparation : DataProvider ; aides : `avecLaModification()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `CABINET`, `EXPERT`.
- **Geste** : `$this->regler($monde['lien'], $monde['lyon1'], [$monde['lyon1']->id])` ; `$this->regler($monde['lien'], $monde['lyon1'], null)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
  - A8 : aucun compte d'un cabinet n'ouvre un établissement du client ; il lit dans le dossier du client (`cabinets.md`, 07/12/2026).
  - A11 : ce que le test permet au cabinet chez son client hors des huit cases devient refusé ; ses refus restent, sans condition (`cabinets.md`).
- **Assertions** (12) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FournisseursModifiesParUnCabinetTest::monde() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FournisseursModifiesParUnCabinetTest::monde() → TestCase::ouvrirUneSociete()
3. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ FournisseursModifiesParUnCabinetTest::monde() → TestCase::ouvrirUnCabinet()
4. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ FournisseursModifiesParUnCabinetTest::monde() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
5. $this->assertTrue($this->peut($monde['compte'], $monde['lyon1'], 'updateAny', Fournisseur::class))
6. $this->assertTrue($this->peut($monde['compte'], $monde['lyon1'], 'update', $monde['fiche']))
7. $this->assertFalse($this->peut($monde['compte'], $monde['lyon2'], 'updateAny', Fournisseur::class))
8. $this->assertFalse($this->peut($monde['compte'], $monde['lyon2'], 'update', $monde['fiche']))
9. $this->assertTrue($this->peut($monde['compte'], $monde['lyon2'], 'updateAny', Fournisseur::class))
10. $this->assertTrue($this->peut($monde['compte'], $monde['lyon2'], 'update', $monde['fiche']))
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_fiche_d_un_client_ne_se_modifie_jamais_depuis_le_magasin_d_un_autre`

- **Ligne** : 314
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : préparation : DataProvider ; aides : `avecLaModification()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `CABINET`, `EXPERT`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
  - A8 : aucun compte d'un cabinet n'ouvre un établissement du client ; il lit dans le dossier du client (`cabinets.md`, 07/12/2026).
  - A11 : ce que le test permet au cabinet chez son client hors des huit cases devient refusé ; ses refus restent, sans condition (`cabinets.md`).
- **Assertions** (12) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FournisseursModifiesParUnCabinetTest::monde() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FournisseursModifiesParUnCabinetTest::monde() → TestCase::ouvrirUneSociete()
3. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ FournisseursModifiesParUnCabinetTest::monde() → TestCase::ouvrirUnCabinet()
4. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ FournisseursModifiesParUnCabinetTest::monde() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
5. $this->assertSame($deParisParLeCabinet, $this->peut($monde['compte'], $monde['paris'], 'updateAny', Fournisseur::class))
6. $this->assertSame($deParisParLeCabinet, $this->peut($monde['compte'], $monde['paris'], 'update', $monde['ficheDeParis']))
7. $this->assertFalse($this->peut($monde['compte'], $monde['paris'], 'update', $monde['fiche']))
8. $this->assertFalse($this->peut($monde['compte'], $monde['lyon1'], 'update', $monde['ficheDeParis']))
9. $this->assertFalse($this->peut($monde['compte'], $monde['lyon2'], 'update', $monde['ficheDeParis']))
10. $this->assertTrue($this->peut($monde['compte'], $monde['lyon1'], 'update', $monde['fiche']))
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_collaborateur_ne_modifie_que_les_fiches_des_clients_qui_lui_sont_confies`

- **Ligne** : 334
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `avecLaModification()`, `collaborateur()`, `proprietaireDuCabinet()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `CABINET`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
  - A8 : aucun compte d'un cabinet n'ouvre un établissement du client ; il lit dans le dossier du client (`cabinets.md`, 07/12/2026).
  - A11 : ce que le test permet au cabinet chez son client hors des huit cases devient refusé ; ses refus restent, sans condition (`cabinets.md`).
- **Assertions** (13) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FournisseursModifiesParUnCabinetTest::monde() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FournisseursModifiesParUnCabinetTest::monde() → TestCase::ouvrirUneSociete()
3. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ FournisseursModifiesParUnCabinetTest::monde() → TestCase::ouvrirUnCabinet()
4. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ FournisseursModifiesParUnCabinetTest::monde() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
5. $this->assertInstanceOf(Societe::class, $cabinet)
6. $this->assertFalse($this->peut($julie, $magasin, 'updateAny', Fournisseur::class), $magasin->nom)
7. $this->assertFalse($this->peut($julie, $magasin, 'update', $monde['fiche']), $magasin->nom)
8. $this->assertTrue($this->peut($proprietaire, $magasin, 'update', $monde['fiche']), $magasin->nom)
9. $this->assertTrue($this->peut($julie, $monde['paris'], 'updateAny', Fournisseur::class))
10. $this->assertTrue($this->peut($julie, $monde['paris'], 'update', $monde['ficheDeParis']))
11. $this->assertTrue($this->peut($proprietaire, $monde['paris'], 'update', $monde['ficheDeParis']))
12. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
13. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_action_refuse_un_compte_sans_la_case_et_n_ecrit_rien`

- **Ligne** : 359
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : préparation : DataProvider ; aides : `fournisseurModifiePar()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `CABINET`, `EXPERT`.
- **Geste** : `app(TenantContext::class)` ; `app(ModifierUneFicheAction::class)` ; `->handle($monde['compte'], Fournisseur::query()->findOrFail($monde['fiche']->id), $lue, ['telephone' => '0400000000'])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
  - A8 : aucun compte d'un cabinet n'ouvre un établissement du client ; il lit dans le dossier du client (`cabinets.md`, 07/12/2026).
  - A11 : ce que le test permet au cabinet chez son client hors des huit cases devient refusé ; ses refus restent, sans condition (`cabinets.md`).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FournisseursModifiesParUnCabinetTest::monde() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FournisseursModifiesParUnCabinetTest::monde() → TestCase::ouvrirUneSociete()
3. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ FournisseursModifiesParUnCabinetTest::monde() → TestCase::ouvrirUnCabinet()
4. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ FournisseursModifiesParUnCabinetTest::monde() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
5. $this->assertThrows(fn (): Fournisseur => $this->fournisseurModifiePar($monde['compte'], $magasin, $monde['fiche'], ['telephone' => '0400000000']), AuthorizationException::class, LecteurDesDroits::REFUS,)
6. $this->assertThrows(fn (): mixed => app(TenantContext::class)->runAs($magasin, fn (): mixed => app(ModifierUneFicheAction::class)->handle($monde['compte'], Fournisseur::query()->findOrFail($monde['fiche']->id), $lue, ['telephone' => '0400000000'])), AuthorizationException::class, LecteurDesDroits::REFUS,)
7. $this->assertSame($avant, $this->instantane())
8. $this->assertSame('0100000000', $this->chargee($monde['lyon1'], $monde['fiche']->id)->telephone)
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_action_refuse_un_magasin_hors_de_la_selection_et_n_ecrit_rien`

- **Ligne** : 389
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : préparation : DataProvider ; aides : `avecLaModification()`, `fournisseurModifiePar()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `CABINET`, `EXPERT`.
- **Geste** : `$this->regler($monde['lien'], $monde['lyon1'], [$monde['lyon1']->id])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
  - A8 : aucun compte d'un cabinet n'ouvre un établissement du client ; il lit dans le dossier du client (`cabinets.md`, 07/12/2026).
  - A11 : ce que le test permet au cabinet chez son client hors des huit cases devient refusé ; ses refus restent, sans condition (`cabinets.md`).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FournisseursModifiesParUnCabinetTest::monde() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FournisseursModifiesParUnCabinetTest::monde() → TestCase::ouvrirUneSociete()
3. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ FournisseursModifiesParUnCabinetTest::monde() → TestCase::ouvrirUnCabinet()
4. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ FournisseursModifiesParUnCabinetTest::monde() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
5. $this->assertThrows(fn (): Fournisseur => $this->fournisseurModifiePar($monde['compte'], $monde['lyon2'], $monde['fiche'], ['telephone' => '0400000000']), AuthorizationException::class, LecteurDesDroits::REFUS,)
6. $this->assertSame($avant, $this->instantane())
7. $this->assertSame('0400000000', $modifiee->telephone)
8. $this->assertCount(1, $this->entreesDAudit($monde['lyon1']->societe, ActionAuditee::FournisseurModifie))
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_action_refuse_la_fiche_d_un_autre_client_deja_chargee_et_n_ecrit_rien`

- **Ligne** : 417
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : préparation : DataProvider ; aides : `avecLaModification()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `CABINET`, `EXPERT`.
- **Geste** : `app(TenantContext::class)` ; `app(ModifierUneFicheAction::class)` ; `->handle($monde['compte'], $deParis, $lueDeParis, ['telephone' => '0400000000'])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
  - A8 : aucun compte d'un cabinet n'ouvre un établissement du client ; il lit dans le dossier du client (`cabinets.md`, 07/12/2026).
  - A11 : ce que le test permet au cabinet chez son client hors des huit cases devient refusé ; ses refus restent, sans condition (`cabinets.md`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FournisseursModifiesParUnCabinetTest::monde() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FournisseursModifiesParUnCabinetTest::monde() → TestCase::ouvrirUneSociete()
3. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ FournisseursModifiesParUnCabinetTest::monde() → TestCase::ouvrirUnCabinet()
4. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ FournisseursModifiesParUnCabinetTest::monde() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
5. $this->assertThrows(fn (): mixed => app(TenantContext::class)->runAs($magasin, fn (): mixed => app(ModifierUneFicheAction::class)->handle($monde['compte'], $deParis, $lueDeParis, ['telephone' => '0400000000'])), LogicException::class, ArchiverUneFicheAction::REFUS_INTROUVABLE,)
6. $this->assertSame($avant, $this->instantane())
7. $this->assertSame('0100000000', $this->chargee($monde['paris'], $monde['ficheDeParis']->id)->telephone)
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_action_refuse_la_fiche_du_premier_client_depuis_le_magasin_du_second`

- **Ligne** : 441
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `avecLaModification()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `CABINET`.
- **Geste** : `app(TenantContext::class)` ; `app(ModifierUneFicheAction::class)` ; `->handle($monde['compte'], $deLyon, $lueDeLyon, ['telephone' => '0400000000'])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A8 : aucun compte d'un cabinet n'ouvre un établissement du client ; il lit dans le dossier du client (`cabinets.md`, 07/12/2026).
  - A11 : ce que le test permet au cabinet chez son client hors des huit cases devient refusé ; ses refus restent, sans condition (`cabinets.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FournisseursModifiesParUnCabinetTest::monde() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FournisseursModifiesParUnCabinetTest::monde() → TestCase::ouvrirUneSociete()
3. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ FournisseursModifiesParUnCabinetTest::monde() → TestCase::ouvrirUnCabinet()
4. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ FournisseursModifiesParUnCabinetTest::monde() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
5. $this->assertThrows(fn (): mixed => app(TenantContext::class)->runAs($monde['paris'], fn (): mixed => app(ModifierUneFicheAction::class)->handle($monde['compte'], $deLyon, $lueDeLyon, ['telephone' => '0400000000'])), LogicException::class, ArchiverUneFicheAction::REFUS_INTROUVABLE,)
6. $this->assertSame($avant, $this->instantane())
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_action_refuse_un_fournisseur_archive_et_n_ecrit_rien`

- **Ligne** : 464
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : préparation : DataProvider ; aides : `avecLaModification()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `CABINET`, `EXPERT`.
- **Geste** : `$this->archiverLeFournisseurDeLaSociete($monde['fiche'])` ; `app(TenantContext::class)` ; `app(ModifierUneFicheAction::class)` ; `->handle($monde['compte'], $archivee, $lue, ['telephone' => '0400000000'])`.
- **Ce qui change** :
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
  - A8 : aucun compte d'un cabinet n'ouvre un établissement du client ; il lit dans le dossier du client (`cabinets.md`, 07/12/2026).
  - A11 : ce que le test permet au cabinet chez son client hors des huit cases devient refusé ; ses refus restent, sans condition (`cabinets.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FournisseursModifiesParUnCabinetTest::monde() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FournisseursModifiesParUnCabinetTest::monde() → TestCase::ouvrirUneSociete()
3. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ FournisseursModifiesParUnCabinetTest::monde() → TestCase::ouvrirUnCabinet()
4. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ FournisseursModifiesParUnCabinetTest::monde() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
5. $this->assertThrows(fn (): mixed => app(TenantContext::class)->runAs($monde['lyon1'], fn (): mixed => app(ModifierUneFicheAction::class)->handle($monde['compte'], $archivee, $lue, ['telephone' => '0400000000'])), LogicException::class, ModifierUneFicheAction::REFUS_FOURNISSEUR_ARCHIVE,)
6. $this->assertSame($avant, $this->instantane())
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_cas_permis_ecrit_la_fiche_et_une_entree_au_journal_d_audit_au_nom_du_compte`

- **Ligne** : 490
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : préparation : DataProvider ; aides : `avecLaModification()`, `fournisseurModifiePar()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `CABINET`, `EXPERT`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
  - A8 : aucun compte d'un cabinet n'ouvre un établissement du client ; il lit dans le dossier du client (`cabinets.md`, 07/12/2026).
  - A11 : ce que le test permet au cabinet chez son client hors des huit cases devient refusé ; ses refus restent, sans condition (`cabinets.md`).
- **Assertions** (17) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FournisseursModifiesParUnCabinetTest::monde() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FournisseursModifiesParUnCabinetTest::monde() → TestCase::ouvrirUneSociete()
3. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ FournisseursModifiesParUnCabinetTest::monde() → TestCase::ouvrirUnCabinet()
4. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ FournisseursModifiesParUnCabinetTest::monde() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
5. $this->assertSame(['0400000000', $compte->id, $compte->nomPourLHistorique(), $monde['lyon1']->id], [$premiere->telephone, $premiere->modifie_par, $premiere->modifie_par_nom, $premiere->modifie_dans_magasin_id])
6. $this->assertSame(['0500000000', $compte->id, $monde['lyon2']->id], [$seconde->telephone, $seconde->modifie_par, $seconde->modifie_dans_magasin_id])
7. $this->assertSame($premiere->cree_dans_magasin_id, $seconde->cree_dans_magasin_id)
8. $this->assertCount(2, $entrees)
9. $this->assertSame([$compte->id, $compte->id], [(int) $entrees[0]->auteur_id, (int) $entrees[1]->auteur_id])
10. $this->assertSame([$compte->nomPourLHistorique(), $compte->nomPourLHistorique()], [$entrees[0]->auteur_libelle, $entrees[1]->auteur_libelle])
11. $this->assertSame([$monde['lyon1']->id, $monde['lyon2']->id], [(int) $entrees[0]->magasin_id, (int) $entrees[1]->magasin_id])
12. $this->assertSame([$monde['fiche']->id, $monde['fiche']->id], [(int) $entrees[0]->cible_id, (int) $entrees[1]->cible_id])
13. $this->assertSame([['telephone' => '0100000000'], ['telephone' => '0400000000']], [$entrees[0]->anciennes_valeurs, $entrees[1]->anciennes_valeurs])
14. $this->assertSame([['telephone' => '0400000000'], ['telephone' => '0500000000']], [$entrees[0]->nouvelles_valeurs, $entrees[1]->nouvelles_valeurs])
15. $this->assertSame([], $this->entreesDAudit($monde['paris']->societe, ActionAuditee::FournisseurModifie))
16. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
17. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_case_retiree_ferme_la_modification_des_la_requete_suivante`

- **Ligne** : 525
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : préparation : DataProvider ; aides : `avecLaModification()`, `fournisseurModifiePar()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `CABINET`, `EXPERT`.
- **Geste** : `$this->regler($monde['lien'], $monde['lyon1'], null, $this->sansLaModification())` ; `$this->regler($monde['lien'], $monde['lyon1'], null, $this->avecLaModification())`.
- **Ce qui change** :
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
  - A8 : aucun compte d'un cabinet n'ouvre un établissement du client ; il lit dans le dossier du client (`cabinets.md`, 07/12/2026).
  - A11 : ce que le test permet au cabinet chez son client hors des huit cases devient refusé ; ses refus restent, sans condition (`cabinets.md`).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FournisseursModifiesParUnCabinetTest::monde() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FournisseursModifiesParUnCabinetTest::monde() → TestCase::ouvrirUneSociete()
3. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ FournisseursModifiesParUnCabinetTest::monde() → TestCase::ouvrirUnCabinet()
4. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ FournisseursModifiesParUnCabinetTest::monde() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
5. $this->assertThrows(fn (): Fournisseur => $this->fournisseurModifiePar($monde['compte'], $monde['lyon1'], $monde['fiche'], ['telephone' => '0500000000']), AuthorizationException::class, LecteurDesDroits::REFUS,)
6. $this->assertSame($avant, $this->instantane())
7. $this->assertFalse($this->peut($monde['compte'], $monde['lyon1'], 'updateAny', Fournisseur::class))
8. $this->assertSame('0500000000', $rouverte->telephone)
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_lien_termine_ferme_la_modification_et_n_ecrit_rien`

- **Ligne** : 552
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `avecLaModification()`, `fournisseurModifiePar()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `CABINET`.
- **Geste** : `app(TenantContext::class)` ; `app(MettreFinAuLienAction::class)` ; `->handle($this->proprietaireDe($monde['lyon1']), LienCabinet::query()->withoutGlobalScopes()->findOrFail($monde['lien']->getKey()))`.
- **Ce qui change** :
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
  - A8 : aucun compte d'un cabinet n'ouvre un établissement du client ; il lit dans le dossier du client (`cabinets.md`, 07/12/2026).
  - A11 : ce que le test permet au cabinet chez son client hors des huit cases devient refusé ; ses refus restent, sans condition (`cabinets.md`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FournisseursModifiesParUnCabinetTest::monde() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FournisseursModifiesParUnCabinetTest::monde() → TestCase::ouvrirUneSociete()
3. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ FournisseursModifiesParUnCabinetTest::monde() → TestCase::ouvrirUnCabinet()
4. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ FournisseursModifiesParUnCabinetTest::monde() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
5. $this->assertThrows(fn (): Fournisseur => $this->fournisseurModifiePar($monde['compte'], $monde['lyon1'], $monde['fiche'], ['telephone' => '0500000000']), AuthorizationException::class, LecteurDesDroits::REFUS,)
6. $this->assertSame($avant, $this->instantane())
7. $this->assertFalse($this->peut($monde['compte'], $monde['lyon1'], 'updateAny', Fournisseur::class))
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_action_refuse_un_collaborateur_a_qui_le_client_n_est_pas_confie_et_n_ecrit_rien`

- **Ligne** : 576
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `avecLaModification()`, `collaborateur()`, `fournisseurModifiePar()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `CABINET`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
  - A8 : aucun compte d'un cabinet n'ouvre un établissement du client ; il lit dans le dossier du client (`cabinets.md`, 07/12/2026).
  - A11 : ce que le test permet au cabinet chez son client hors des huit cases devient refusé ; ses refus restent, sans condition (`cabinets.md`).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FournisseursModifiesParUnCabinetTest::monde() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FournisseursModifiesParUnCabinetTest::monde() → TestCase::ouvrirUneSociete()
3. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ FournisseursModifiesParUnCabinetTest::monde() → TestCase::ouvrirUnCabinet()
4. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ FournisseursModifiesParUnCabinetTest::monde() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
5. $this->assertInstanceOf(Societe::class, $cabinet)
6. $this->assertThrows(fn (): Fournisseur => $this->fournisseurModifiePar($julie, $monde['lyon1'], $monde['fiche'], ['telephone' => '0400000000']), AuthorizationException::class, LecteurDesDroits::REFUS,)
7. $this->assertSame($avant, $this->instantane())
8. $this->assertSame('0400000000', $modifiee->telephone)
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
