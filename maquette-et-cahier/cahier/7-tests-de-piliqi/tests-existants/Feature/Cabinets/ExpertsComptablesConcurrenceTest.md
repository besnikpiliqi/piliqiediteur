# `tests/Feature/Cabinets/ExpertsComptablesConcurrenceTest.php`

- **Sort du fichier** : adapter
- **Module** : 14 (22)
- **Objet** : Expert-comptable déclaré de la société et ses lectures.
- **Tests** : 22 ; **assertions** (développées dans les aides) : 290 ; sorts : adapter 13, garder 7, retirer 2

## `test_la_saisie_du_code_et_la_verification_de_l_ordre_simultanees_rattachent_la_declaration_une_seule_fois`

- **Ligne** : 86
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `ouvrirUneSociete()`, `inscrireLeCabinetDuSiren()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ConstaterLInscriptionALOrdreAction::class)` ; `->handle(Societe::query()->findOrFail($cabinetId), self::editeur(), '75-'.substr(FauxRepertoireSirene::SIREN_CABINET, -5), FauxAnnuaireDeLOrdre::CONS…` ; `$this->saisirLeCodeDuCourrier($cabinet)` ; `app(TenantContext::class)` ; `$this->rattacherCeQueLaTacheHoraireRattraperait()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (12) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertTrue($this->attendre($concurrente)->successful())
4. $this->assertInstanceOf(InvokedProcess::class, $concurrente) ⟵ ExpertsComptablesConcurrenceTest::attendre()
5. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ ExpertsComptablesConcurrenceTest::attendre() → TestCase::attendreLeProcessusConcurrent()
6. $this->fail($erreur->getMessage()) ⟵ ExpertsComptablesConcurrenceTest::attendre()
7. ->assertSuccessful() ⟵ ExpertsComptablesConcurrenceTest::rattacherCeQueLaTacheHoraireRattraperait()
8. $this->assertSame([EtatDuLien::Actif, $cabinetId], [$declaration->etat, (int) $declaration->cabinet_id])
9. $this->assertCount(1, $this->entreesDAudit($magasin->societe, ActionAuditee::ExpertComptableRattache))
10. $this->assertCount(1, $this->entreesDAudit($cabinet->fresh(), ActionAuditee::LienActive))
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_declaration_pendant_la_verification_de_l_ordre_du_cabinet_de_ce_siren_finit_rattachee_ou_refusee_jamais_en_attente`

- **Ligne** : 108
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `ouvrirUneSociete()`, `inscrireLeCabinetDuSiren()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->saisirLeCodeDuCourrier($cabinet)` ; `app(ConstaterLInscriptionALOrdreAction::class)` ; `->handle(Societe::query()->findOrFail($cabinetId), self::editeur(), '75-'.substr(FauxRepertoireSirene::SIREN_CABINET, -5), FauxAnnuaireDeLOrdre::CONS…` ; `$this->declarerSonExpertComptable($magasin)` ; `app(TenantContext::class)` ; `$this->rattacherCeQueLaTacheHoraireRattraperait()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (13) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertSame([DeclarerSonExpertComptableAction::MESSAGE_CABINET_SUR_PILIQI], $refus->errors()['siren'] ?? [])
4. $this->assertTrue($this->attendre($concurrente)->successful())
5. $this->assertInstanceOf(InvokedProcess::class, $concurrente) ⟵ ExpertsComptablesConcurrenceTest::attendre()
6. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ ExpertsComptablesConcurrenceTest::attendre() → TestCase::attendreLeProcessusConcurrent()
7. $this->fail($erreur->getMessage()) ⟵ ExpertsComptablesConcurrenceTest::attendre()
8. ->assertSuccessful() ⟵ ExpertsComptablesConcurrenceTest::rattacherCeQueLaTacheHoraireRattraperait()
9. $this->assertSame(0, LienCabinet::query()->withoutGlobalScopes()->where('societe_id', $magasin->societe_id)->where('etat', EtatDuLien::Declare->value)->count())
10. $this->assertTrue($liens->every(fn (LienCabinet $lien): bool => $lien->etat === EtatDuLien::Actif && (int) $lien->cabinet_id === $cabinetId))
11. $this->assertSame(0, User::query()->where('societe_id', $magasin->societe_id)->where('role_societe', 'expert_comptable')->where('statut', 'actif')->count())
12. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
13. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_verification_d_un_cabinet_pendant_que_le_proprietaire_change_de_siren_declare_ne_rattache_que_le_siren_en_vigueur`

- **Ligne** : 135
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `ouvrirUneSociete()`, `inscrireLeCabinetDuSiren()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->saisirLeCodeDuCourrier($cabinet)` ; `app(ConstaterLInscriptionALOrdreAction::class)` ; `->handle(Societe::query()->findOrFail($cabinetId), self::editeur(), '75-'.substr(FauxRepertoireSirene::SIREN_CABINET, -5), FauxAnnuaireDeLOrdre::CONS…` ; `$this->declarerSonExpertComptable($magasin, siren: '000000927', nom: 'Léa Blanc', email: 'lea.blanc@blanc-expertise.test', remplacer: true)` ; `app(TenantContext::class)` ; `$this->rattacherCeQueLaTacheHoraireRattraperait()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (11) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertStringContainsString(DeclarerSonExpertComptableAction::MESSAGE_LIENS_CHANGES, $refus->getMessage())
4. $this->assertTrue($this->attendre($concurrente)->successful())
5. $this->assertInstanceOf(InvokedProcess::class, $concurrente) ⟵ ExpertsComptablesConcurrenceTest::attendre()
6. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ ExpertsComptablesConcurrenceTest::attendre() → TestCase::attendreLeProcessusConcurrent()
7. $this->fail($erreur->getMessage()) ⟵ ExpertsComptablesConcurrenceTest::attendre()
8. ->assertSuccessful() ⟵ ExpertsComptablesConcurrenceTest::rattacherCeQueLaTacheHoraireRattraperait()
9. $this->assertTrue(($enCours->etat === EtatDuLien::Declare && $enCours->siren_cabinet === '000000927') || ($enCours->etat === EtatDuLien::Actif && (int) $enCours->cabinet_id === $cabinetId && $enCours->siren_cabinet === FauxRepertoireSirene::SIREN_CABINET), "Lien en cours inattendu : {$enCours->etat->value}, SIREN {$enCours->siren_cabinet}.")
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_deux_rattachements_simultanes_de_la_meme_declaration_n_en_font_qu_un`

- **Ligne** : 165
- **Sort** : garder
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(RattacherUneDeclarationAction::class)` ; `->handle($declarationId, $cabinetId)`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (15) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ExpertsComptablesConcurrenceTest::declarationEtCabinetVerifie() → TestCase::ouvrirUneSociete()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ ExpertsComptablesConcurrenceTest::declarationEtCabinetVerifie() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ ExpertsComptablesConcurrenceTest::declarationEtCabinetVerifie() → ExpertsComptablesConcurrenceTest::ouvrirLeCabinetSansRattachement() → TestCase::ouvrirUnCabinet()
4. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ ExpertsComptablesConcurrenceTest::declarationEtCabinetVerifie() → ExpertsComptablesConcurrenceTest::ouvrirLeCabinetSansRattachement() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
5. $this->fail("Au bout de {$limite} s, l'autre processus tourne sans attendre de verrou que tient le test : l'opération concurrente ne passerait pas après celle du test.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::concurrencerDesQueLaLigneEstVerrouillee() → TestCase::attendreQueLeProcessusAttendeUnVerrou()
6. $this->assertTrue(app(RattacherUneDeclarationAction::class)->handle($declarationId, $cabinetId))
7. $this->assertTrue($this->attendre($concurrente)->successful())
8. $this->assertInstanceOf(InvokedProcess::class, $concurrente) ⟵ ExpertsComptablesConcurrenceTest::attendre()
9. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ ExpertsComptablesConcurrenceTest::attendre() → TestCase::attendreLeProcessusConcurrent()
10. $this->fail($erreur->getMessage()) ⟵ ExpertsComptablesConcurrenceTest::attendre()
11. $this->assertSame([EtatDuLien::Actif, $cabinetId], [$declaration->fresh()->etat, (int) $declaration->fresh()->cabinet_id])
12. $this->assertCount(1, $this->entreesDAudit($client, ActionAuditee::ExpertComptableRattache))
13. $this->assertCount(1, $this->entreesDAudit($cabinet->fresh(), ActionAuditee::LienActive))
14. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
15. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_rattachement_et_le_retrait_de_la_declaration_simultanes_ne_laissent_qu_une_issue`

- **Ligne** : 191
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : préparation : DataProvider ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(MettreFinAuLienAction::class)` ; `->handle(User::query()->findOrFail($proprietaireId), LienCabinet::query()->withoutGlobalScopes()->findOrFail($declarationId))` ; `app(RattacherUneDeclarationAction::class)` ; `->handle($declarationId, (int) $cabinet->getKey())`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (14) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ExpertsComptablesConcurrenceTest::declarationEtCabinetVerifie() → TestCase::ouvrirUneSociete()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ ExpertsComptablesConcurrenceTest::declarationEtCabinetVerifie() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ ExpertsComptablesConcurrenceTest::declarationEtCabinetVerifie() → ExpertsComptablesConcurrenceTest::ouvrirLeCabinetSansRattachement() → TestCase::ouvrirUnCabinet()
4. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ ExpertsComptablesConcurrenceTest::declarationEtCabinetVerifie() → ExpertsComptablesConcurrenceTest::ouvrirLeCabinetSansRattachement() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
5. $this->fail("Au bout de {$limite} s, l'autre processus tourne sans attendre de verrou que tient le test : l'opération concurrente ne passerait pas après celle du test.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::concurrencerDesQueLaLigneEstVerrouillee() → TestCase::attendreQueLeProcessusAttendeUnVerrou()
6. $this->assertTrue($this->attendre($concurrente)->successful())
7. $this->assertInstanceOf(InvokedProcess::class, $concurrente) ⟵ ExpertsComptablesConcurrenceTest::attendre()
8. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ ExpertsComptablesConcurrenceTest::attendre() → TestCase::attendreLeProcessusConcurrent()
9. $this->fail($erreur->getMessage()) ⟵ ExpertsComptablesConcurrenceTest::attendre()
10. $this->assertSame(EtatDuLien::Termine, $declaration->fresh()->etat)
11. $this->assertSame(0, LienCabinet::query()->withoutGlobalScopes()->where('societe_id', $client->id)->whereIn('etat', [EtatDuLien::Actif->value, EtatDuLien::Declare->value])->count())
12. $this->assertSame(StatutCompte::Retire, $marc->fresh()->statut)
13. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
14. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_rattachement_et_la_reactivation_d_un_compte_d_expert_comptable_simultanes_laissent_le_compte_retire`

- **Ligne** : 208
- **Sort** : garder
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `ajouterUnExpertComptable()`, `ouvrirLeCabinetSansRattachement()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ChangerStatutCompteAction::class)` ; `app(RattacherUneDeclarationAction::class)` ; `->handle((int) $declaration->getKey(), (int) $cabinet->getKey())`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (16) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ExpertsComptablesConcurrenceTest::declarationEtCabinetVerifie() → TestCase::ouvrirUneSociete()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ ExpertsComptablesConcurrenceTest::declarationEtCabinetVerifie() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ ExpertsComptablesConcurrenceTest::declarationEtCabinetVerifie() → ExpertsComptablesConcurrenceTest::ouvrirLeCabinetSansRattachement() → TestCase::ouvrirUnCabinet()
4. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ ExpertsComptablesConcurrenceTest::declarationEtCabinetVerifie() → ExpertsComptablesConcurrenceTest::ouvrirLeCabinetSansRattachement() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
5. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ ExpertsComptablesConcurrenceTest::ouvrirLeCabinetSansRattachement() → TestCase::ouvrirUnCabinet()
6. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ ExpertsComptablesConcurrenceTest::ouvrirLeCabinetSansRattachement() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
7. $this->fail("Au bout de {$limite} s, l'autre processus tourne sans attendre de verrou que tient le test : l'opération concurrente ne passerait pas après celle du test.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::concurrencerDesQueLaLigneEstVerrouillee() → TestCase::attendreQueLeProcessusAttendeUnVerrou()
8. $this->assertTrue(app(RattacherUneDeclarationAction::class)->handle((int) $declaration->getKey(), (int) $cabinet->getKey()))
9. $this->assertInstanceOf(InvokedProcess::class, $concurrente) ⟵ ExpertsComptablesConcurrenceTest::attendre()
10. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ ExpertsComptablesConcurrenceTest::attendre() → TestCase::attendreLeProcessusConcurrent()
11. $this->fail($erreur->getMessage()) ⟵ ExpertsComptablesConcurrenceTest::attendre()
12. $this->assertSame(EtatDuLien::Actif, $declaration->fresh()->etat)
13. $this->assertSame(StatutCompte::Retire, $ines->fresh()->statut)
14. $this->assertSame(0, User::query()->where('societe_id', $client->id)->where('role_societe', 'expert_comptable')->where('statut', '<>', StatutCompte::Retire->value)->count())
15. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
16. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_rattachement_et_le_reglage_des_autorisations_simultanes_ne_perdent_aucun_reglage`

- **Ligne** : 229
- **Sort** : garder
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ReglerLesAutorisationsDuCabinetAction::class)` ; `->handle(User::query()->findOrFail($proprietaireId), LienCabinet::query()->withoutGlobalScopes()->findOrFail($declarationId), [PermissionRegistry::FA…` ; `app(RattacherUneDeclarationAction::class)` ; `->handle($declarationId, (int) $cabinet->getKey())` ; `app(TenantContext::class)`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (15) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ExpertsComptablesConcurrenceTest::declarationEtCabinetVerifie() → TestCase::ouvrirUneSociete()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ ExpertsComptablesConcurrenceTest::declarationEtCabinetVerifie() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ ExpertsComptablesConcurrenceTest::declarationEtCabinetVerifie() → ExpertsComptablesConcurrenceTest::ouvrirLeCabinetSansRattachement() → TestCase::ouvrirUnCabinet()
4. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ ExpertsComptablesConcurrenceTest::declarationEtCabinetVerifie() → ExpertsComptablesConcurrenceTest::ouvrirLeCabinetSansRattachement() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
5. $this->fail("Au bout de {$limite} s, l'autre processus tourne sans attendre de verrou que tient le test : l'opération concurrente ne passerait pas après celle du test.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::concurrencerDesQueLaLigneEstVerrouillee() → TestCase::attendreQueLeProcessusAttendeUnVerrou()
6. $this->assertTrue(app(RattacherUneDeclarationAction::class)->handle($declarationId, (int) $cabinet->getKey()))
7. $this->assertTrue($this->attendre($concurrente)->successful())
8. $this->assertInstanceOf(InvokedProcess::class, $concurrente) ⟵ ExpertsComptablesConcurrenceTest::attendre()
9. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ ExpertsComptablesConcurrenceTest::attendre() → TestCase::attendreLeProcessusConcurrent()
10. $this->fail($erreur->getMessage()) ⟵ ExpertsComptablesConcurrenceTest::attendre()
11. $this->assertSame(EtatDuLien::Actif, $declaration->fresh()->etat)
12. $this->assertSame([PermissionRegistry::FACTURE_VIEW, PermissionRegistry::FACTURE_VIEW_TOUTES, PermissionRegistry::FACTURE_ACHAT_CREER], app(TenantContext::class)->runAsSociete($client, fn (): array => $declaration->fresh()->autorisations()))
13. $this->assertCount(1, $this->entreesDAudit($client, ActionAuditee::AutorisationsDuCabinetModifiees))
14. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
15. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_ajout_d_une_personne_pendant_le_rattachement_ne_laisse_aucun_compte_d_expert_comptable_ouvert`

- **Ligne** : 246
- **Sort** : garder
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(AjouterUnExpertComptableAction::class)` ; `->handle(User::query()->findOrFail($proprietaireId), LienCabinet::query()->withoutGlobalScopes()->findOrFail($declarationId), ['name' => 'Inès Garnie…` ; `app(RattacherUneDeclarationAction::class)` ; `->handle($declarationId, (int) $cabinet->getKey())`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (15) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ExpertsComptablesConcurrenceTest::declarationEtCabinetVerifie() → TestCase::ouvrirUneSociete()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ ExpertsComptablesConcurrenceTest::declarationEtCabinetVerifie() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ ExpertsComptablesConcurrenceTest::declarationEtCabinetVerifie() → ExpertsComptablesConcurrenceTest::ouvrirLeCabinetSansRattachement() → TestCase::ouvrirUnCabinet()
4. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ ExpertsComptablesConcurrenceTest::declarationEtCabinetVerifie() → ExpertsComptablesConcurrenceTest::ouvrirLeCabinetSansRattachement() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
5. $this->fail("Au bout de {$limite} s, l'autre processus tourne sans attendre de verrou que tient le test : l'opération concurrente ne passerait pas après celle du test.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::concurrencerDesQueLaLigneEstVerrouillee() → TestCase::attendreQueLeProcessusAttendeUnVerrou()
6. $this->assertTrue(app(RattacherUneDeclarationAction::class)->handle($declarationId, (int) $cabinet->getKey()))
7. $this->assertFalse($this->attendre($concurrente)->successful())
8. $this->assertInstanceOf(InvokedProcess::class, $concurrente) ⟵ ExpertsComptablesConcurrenceTest::attendre()
9. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ ExpertsComptablesConcurrenceTest::attendre() → TestCase::attendreLeProcessusConcurrent()
10. $this->fail($erreur->getMessage()) ⟵ ExpertsComptablesConcurrenceTest::attendre()
11. $this->assertSame(EtatDuLien::Actif, $declaration->fresh()->etat)
12. $this->assertSame(0, User::query()->where('societe_id', $client->id)->where('role_societe', 'expert_comptable')->where('statut', '<>', StatutCompte::Retire->value)->count())
13. $this->assertFalse(User::query()->where('name', 'Inès Garnier')->exists())
14. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
15. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_lien_du_mot_de_passe_suivi_pendant_le_rattachement_ne_rouvre_pas_le_compte`

- **Ligne** : 263
- **Sort** : garder
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `ajouterUnExpertComptable()`, `ouvrirLeCabinetSansRattachement()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `AUTRE_MOT_DE_PASSE`.
- **Geste** : `app(ChoisirLeMotDePasseDeLExpertComptableAction::class)` ; `->handle($jeton, self::AUTRE_MOT_DE_PASSE, self::AUTRE_MOT_DE_PASSE)` ; `app(RattacherUneDeclarationAction::class)` ; `->handle((int) $declaration->getKey(), (int) $cabinet->getKey())`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (16) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ExpertsComptablesConcurrenceTest::declarationEtCabinetVerifie() → TestCase::ouvrirUneSociete()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ ExpertsComptablesConcurrenceTest::declarationEtCabinetVerifie() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ ExpertsComptablesConcurrenceTest::declarationEtCabinetVerifie() → ExpertsComptablesConcurrenceTest::ouvrirLeCabinetSansRattachement() → TestCase::ouvrirUnCabinet()
4. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ ExpertsComptablesConcurrenceTest::declarationEtCabinetVerifie() → ExpertsComptablesConcurrenceTest::ouvrirLeCabinetSansRattachement() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
5. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ ExpertsComptablesConcurrenceTest::ouvrirLeCabinetSansRattachement() → TestCase::ouvrirUnCabinet()
6. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ ExpertsComptablesConcurrenceTest::ouvrirLeCabinetSansRattachement() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
7. $this->fail("Au bout de {$limite} s, l'autre processus tourne sans attendre de verrou que tient le test : l'opération concurrente ne passerait pas après celle du test.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::concurrencerDesQueLaLigneEstVerrouillee() → TestCase::attendreQueLeProcessusAttendeUnVerrou()
8. $this->assertTrue(app(RattacherUneDeclarationAction::class)->handle((int) $declaration->getKey(), (int) $cabinet->getKey()))
9. $this->assertInstanceOf(InvokedProcess::class, $concurrente) ⟵ ExpertsComptablesConcurrenceTest::attendre()
10. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ ExpertsComptablesConcurrenceTest::attendre() → TestCase::attendreLeProcessusConcurrent()
11. $this->fail($erreur->getMessage()) ⟵ ExpertsComptablesConcurrenceTest::attendre()
12. $this->assertSame(EtatDuLien::Actif, $declaration->fresh()->etat)
13. $this->assertSame(StatutCompte::Retire, $ines->fresh()->statut)
14. $this->assertNull(CompteExpertComptable::query()->withoutGlobalScopes()->where('user_id', $ines->id)->sole()->jeton_expire_le)
15. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
16. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_meme_lien_suivi_deux_fois_en_meme_temps_ne_sert_qu_une_fois`

- **Ligne** : 282
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `AUTRE_MOT_DE_PASSE`.
- **Geste** : `$this->declarerSonExpertComptable($magasin)` ; `app(ChoisirLeMotDePasseDeLExpertComptableAction::class)` ; `->handle($jeton, self::AUTRE_MOT_DE_PASSE, self::AUTRE_MOT_DE_PASSE)` ; `->handle($jeton, self::MOT_DE_PASSE_CHOISI, self::MOT_DE_PASSE_CHOISI)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (11) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->fail("Au bout de {$limite} s, l'autre processus tourne sans attendre de verrou que tient le test : l'opération concurrente ne passerait pas après celle du test.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::concurrencerDesQueLaLigneEstVerrouillee() → TestCase::attendreQueLeProcessusAttendeUnVerrou()
3. $this->assertInstanceOf(InvokedProcess::class, $concurrente) ⟵ ExpertsComptablesConcurrenceTest::attendre()
4. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ ExpertsComptablesConcurrenceTest::attendre() → TestCase::attendreLeProcessusConcurrent()
5. $this->fail($erreur->getMessage()) ⟵ ExpertsComptablesConcurrenceTest::attendre()
6. $this->assertFalse($resultat->successful())
7. $this->assertStringContainsString('LienDeLExpertComptableInvalideException', $resultat->errorOutput())
8. $this->assertTrue(Hash::check(self::MOT_DE_PASSE_CHOISI, $marc->fresh()->password))
9. $this->assertFalse(Hash::check(self::AUTRE_MOT_DE_PASSE, $marc->fresh()->password))
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_renvoi_du_lien_pendant_que_la_personne_suit_l_ancien_ne_laisse_qu_un_mot_de_passe`

- **Ligne** : 301
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->declarerSonExpertComptable($magasin)` ; `app(RedonnerLAccesAction::class)` ; `app(ChoisirLeMotDePasseDeLExpertComptableAction::class)` ; `->handle($jeton, self::MOT_DE_PASSE_CHOISI, self::MOT_DE_PASSE_CHOISI)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->fail("Au bout de {$limite} s, l'autre processus tourne sans attendre de verrou que tient le test : l'opération concurrente ne passerait pas après celle du test.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::concurrencerDesQueLaLigneEstVerrouillee() → TestCase::attendreQueLeProcessusAttendeUnVerrou()
3. $this->assertTrue($this->attendre($concurrente)->successful())
4. $this->assertInstanceOf(InvokedProcess::class, $concurrente) ⟵ ExpertsComptablesConcurrenceTest::attendre()
5. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ ExpertsComptablesConcurrenceTest::attendre() → TestCase::attendreLeProcessusConcurrent()
6. $this->fail($erreur->getMessage()) ⟵ ExpertsComptablesConcurrenceTest::attendre()
7. $this->assertTrue($choisiValable xor $nouveauLien, 'Le mot de passe choisi et un nouveau lien ne valent jamais ensemble.')
8. $this->assertTrue($nouveauLien)
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_correction_de_l_adresse_pendant_que_la_personne_choisit_son_mot_de_passe_passe_avant_ou_apres`

- **Ligne** : 321
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->declarerSonExpertComptable($magasin)` ; `app(CorrigerLAdresseDeLExpertComptableAction::class)` ; `->handle(User::query()->findOrFail($proprietaireId), User::query()->findOrFail($marcId), 'marc@petit-associes.test', 'marc@petit-associes.test', 'pas…` ; `app(ChoisirLeMotDePasseDeLExpertComptableAction::class)` ; `->handle($jeton, self::MOT_DE_PASSE_CHOISI, self::MOT_DE_PASSE_CHOISI)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (11) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->fail("Au bout de {$limite} s, l'autre processus tourne sans attendre de verrou que tient le test : l'opération concurrente ne passerait pas après celle du test.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::concurrencerDesQueLaLigneEstVerrouillee() → TestCase::attendreQueLeProcessusAttendeUnVerrou()
3. $this->assertInstanceOf(InvokedProcess::class, $concurrente) ⟵ ExpertsComptablesConcurrenceTest::attendre()
4. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ ExpertsComptablesConcurrenceTest::attendre() → TestCase::attendreLeProcessusConcurrent()
5. $this->fail($erreur->getMessage()) ⟵ ExpertsComptablesConcurrenceTest::attendre()
6. $this->assertFalse($resultat->successful())
7. $this->assertStringContainsString(CorrigerLAdresseDeLExpertComptableAction::MESSAGE_MOT_DE_PASSE_DEJA_CHOISI, $resultat->errorOutput())
8. $this->assertSame('marc.petit@petit-associes.test', $marc->fresh()->email)
9. $this->assertTrue(Hash::check(self::MOT_DE_PASSE_CHOISI, $marc->fresh()->password))
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_correction_de_l_adresse_pendant_le_rattachement_passe_avant_ou_apres_sans_interblocage`

- **Ligne** : 350
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : préparation : DataProvider ; aides : `ouvrirLeCabinetSansRattachement()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CorrigerLAdresseDeLExpertComptableAction::class)` ; `->handle(User::query()->findOrFail($proprietaireId), User::query()->findOrFail($marcId), 'marc@petit-associes.test', 'marc@petit-associes.test', 'pas…` ; `app(RattacherUneDeclarationAction::class)` ; `->handle((int) $declaration->getKey(), (int) $cabinet->getKey())`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (16) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ExpertsComptablesConcurrenceTest::declarationSansMotDePasseChoisi() → TestCase::ouvrirUneSociete()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ ExpertsComptablesConcurrenceTest::declarationSansMotDePasseChoisi() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ ExpertsComptablesConcurrenceTest::ouvrirLeCabinetSansRattachement() → TestCase::ouvrirUnCabinet()
4. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ ExpertsComptablesConcurrenceTest::ouvrirLeCabinetSansRattachement() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
5. $this->fail("Au bout de {$limite} s, l'autre processus tourne sans attendre de verrou que tient le test : l'opération concurrente ne passerait pas après celle du test.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::concurrencerDesQueLaLigneEstVerrouillee() → TestCase::attendreQueLeProcessusAttendeUnVerrou()
6. $this->assertTrue(app(RattacherUneDeclarationAction::class)->handle((int) $declaration->getKey(), (int) $cabinet->getKey()))
7. $this->assertInstanceOf(InvokedProcess::class, $concurrente) ⟵ ExpertsComptablesConcurrenceTest::attendre()
8. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ ExpertsComptablesConcurrenceTest::attendre() → TestCase::attendreLeProcessusConcurrent()
9. $this->fail($erreur->getMessage()) ⟵ ExpertsComptablesConcurrenceTest::attendre()
10. $this->assertStringNotContainsString('40P01', $resultat->errorOutput().$resultat->output())
11. $this->assertFalse($resultat->successful())
12. $this->assertSame(EtatDuLien::Actif, $declaration->fresh()->etat)
13. $this->assertSame(StatutCompte::Retire, $marc->fresh()->statut)
14. $this->assertSame('marc.petit@petit-associes.test', $marc->fresh()->email)
15. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
16. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_deux_retraits_simultanes_des_deux_dernieres_personnes_mettent_fin_a_la_declaration`

- **Ligne** : 371
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `ouvrirUneSociete()`, `ajouterUnExpertComptable()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->declarerSonExpertComptable($magasin)` ; `app(ChangerStatutCompteAction::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->fail("Au bout de {$limite} s, l'autre processus tourne sans attendre de verrou que tient le test : l'opération concurrente ne passerait pas après celle du test.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::concurrencerDesQueLaLigneEstVerrouillee() → TestCase::attendreQueLeProcessusAttendeUnVerrou()
3. $this->assertTrue($this->attendre($concurrente)->successful())
4. $this->assertInstanceOf(InvokedProcess::class, $concurrente) ⟵ ExpertsComptablesConcurrenceTest::attendre()
5. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ ExpertsComptablesConcurrenceTest::attendre() → TestCase::attendreLeProcessusConcurrent()
6. $this->fail($erreur->getMessage()) ⟵ ExpertsComptablesConcurrenceTest::attendre()
7. $this->assertSame([StatutCompte::Retire, StatutCompte::Retire], [$marc->fresh()->statut, $ines->fresh()->statut])
8. $this->assertSame(EtatDuLien::Termine, $declaration->fresh()->etat)
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_declaration_et_l_acceptation_de_la_demande_d_un_autre_cabinet_simultanees_ne_laissent_qu_un_lien_en_cours`

- **Ligne** : 390
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `ouvrirUnCabinet()`, `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->demanderLeRattachement($cabinet, $magasin->societe, 'compta@cliente.test')` ; `app(AccepterLaDemandeDeLienAction::class)` ; `->handle(User::query()->findOrFail($proprietaireId), LienCabinet::query()->withoutGlobalScopes()->findOrFail($demandeId))` ; `$this->declarerSonExpertComptable($magasin, siren: '000000927')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (10) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
4. $this->fail("Au bout de {$limite} s, l'autre processus tourne sans attendre de verrou que tient le test : l'opération concurrente ne passerait pas après celle du test.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::concurrencerDesQueLaLigneEstVerrouillee() → TestCase::attendreQueLeProcessusAttendeUnVerrou()
5. $this->assertInstanceOf(InvokedProcess::class, $concurrente) ⟵ ExpertsComptablesConcurrenceTest::attendre()
6. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ ExpertsComptablesConcurrenceTest::attendre() → TestCase::attendreLeProcessusConcurrent()
7. $this->fail($erreur->getMessage()) ⟵ ExpertsComptablesConcurrenceTest::attendre()
8. $this->assertSame(1, LienCabinet::query()->withoutGlobalScopes()->where('societe_id', $magasin->societe_id)->whereIn('etat', [EtatDuLien::Actif->value, EtatDuLien::Declare->value])->count())
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_revocation_du_client_pendant_le_rattachement_ne_laisse_aucun_lien_actif_ni_compte_ouvert`

- **Ligne** : 409
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : préparation : DataProvider ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(RevoquerSocieteAction::class)` ; `->handle(Societe::query()->findOrFail($clientId), self::editeur())` ; `app(RattacherUneDeclarationAction::class)` ; `->handle((int) $declaration->getKey(), (int) $cabinet->getKey())`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (15) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ExpertsComptablesConcurrenceTest::declarationEtCabinetVerifie() → TestCase::ouvrirUneSociete()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ ExpertsComptablesConcurrenceTest::declarationEtCabinetVerifie() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ ExpertsComptablesConcurrenceTest::declarationEtCabinetVerifie() → ExpertsComptablesConcurrenceTest::ouvrirLeCabinetSansRattachement() → TestCase::ouvrirUnCabinet()
4. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ ExpertsComptablesConcurrenceTest::declarationEtCabinetVerifie() → ExpertsComptablesConcurrenceTest::ouvrirLeCabinetSansRattachement() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
5. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ ExpertsComptablesConcurrenceTest::prouverLaRemiseDuCourrierDeRevocation() → TestCase::codeDuCourrier()
6. $this->fail("Au bout de {$limite} s, l'autre processus tourne sans attendre de verrou que tient le test : l'opération concurrente ne passerait pas après celle du test.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::concurrencerDesQueLaLigneEstVerrouillee() → TestCase::attendreQueLeProcessusAttendeUnVerrou()
7. $this->assertTrue($this->attendre($concurrente)->successful())
8. $this->assertInstanceOf(InvokedProcess::class, $concurrente) ⟵ ExpertsComptablesConcurrenceTest::attendre()
9. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ ExpertsComptablesConcurrenceTest::attendre() → TestCase::attendreLeProcessusConcurrent()
10. $this->fail($erreur->getMessage()) ⟵ ExpertsComptablesConcurrenceTest::attendre()
11. $this->assertSame(StatutSociete::Revoquee, $client->fresh()->statut)
12. $this->assertSame(0, LienCabinet::query()->withoutGlobalScopes()->where('societe_id', $clientId)->whereIn('etat', [EtatDuLien::Actif->value, EtatDuLien::Declare->value])->count())
13. $this->assertSame(StatutCompte::Retire, $marc->fresh()->statut)
14. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
15. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_revocation_du_cabinet_pendant_un_rattachement_ne_laisse_aucun_lien_actif`

- **Ligne** : 432
- **Sort** : garder
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(RevoquerSocieteAction::class)` ; `->handle(Societe::query()->findOrFail($cabinetId), self::editeur())` ; `app(RattacherUneDeclarationAction::class)` ; `->handle((int) $declaration->getKey(), $cabinetId)`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (14) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ExpertsComptablesConcurrenceTest::declarationEtCabinetVerifie() → TestCase::ouvrirUneSociete()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ ExpertsComptablesConcurrenceTest::declarationEtCabinetVerifie() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ ExpertsComptablesConcurrenceTest::declarationEtCabinetVerifie() → ExpertsComptablesConcurrenceTest::ouvrirLeCabinetSansRattachement() → TestCase::ouvrirUnCabinet()
4. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ ExpertsComptablesConcurrenceTest::declarationEtCabinetVerifie() → ExpertsComptablesConcurrenceTest::ouvrirLeCabinetSansRattachement() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
5. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ ExpertsComptablesConcurrenceTest::prouverLaRemiseDuCourrierDeRevocation() → TestCase::codeDuCourrier()
6. $this->fail("Au bout de {$limite} s, l'autre processus tourne sans attendre de verrou que tient le test : l'opération concurrente ne passerait pas après celle du test.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::concurrencerDesQueLaLigneEstVerrouillee() → TestCase::attendreQueLeProcessusAttendeUnVerrou()
7. $this->assertTrue($this->attendre($concurrente)->successful())
8. $this->assertInstanceOf(InvokedProcess::class, $concurrente) ⟵ ExpertsComptablesConcurrenceTest::attendre()
9. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ ExpertsComptablesConcurrenceTest::attendre() → TestCase::attendreLeProcessusConcurrent()
10. $this->fail($erreur->getMessage()) ⟵ ExpertsComptablesConcurrenceTest::attendre()
11. $this->assertSame(StatutSociete::Revoquee, $cabinet->fresh()->statut)
12. $this->assertSame(0, LienCabinet::query()->withoutGlobalScopes()->where('societe_id', $client->id)->where('etat', EtatDuLien::Actif->value)->count())
13. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
14. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_retrait_de_l_ordre_pendant_un_rattachement_ne_s_interbloque_pas_et_ne_laisse_aucun_lien_actif`

- **Ligne** : 449
- **Sort** : garder
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(RetirerLInscriptionALOrdreAction::class)` ; `->handle(Societe::query()->findOrFail($cabinetId), new InterventionDeLEditeur('Radiation publiée au tableau de l\'Ordre.', 'DOSSIER-2026-0101', ['ali…` ; `app(RattacherUneDeclarationAction::class)` ; `->handle((int) $declaration->getKey(), $cabinetId)`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (13) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ExpertsComptablesConcurrenceTest::declarationEtCabinetVerifie() → TestCase::ouvrirUneSociete()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ ExpertsComptablesConcurrenceTest::declarationEtCabinetVerifie() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ ExpertsComptablesConcurrenceTest::declarationEtCabinetVerifie() → ExpertsComptablesConcurrenceTest::ouvrirLeCabinetSansRattachement() → TestCase::ouvrirUnCabinet()
4. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ ExpertsComptablesConcurrenceTest::declarationEtCabinetVerifie() → ExpertsComptablesConcurrenceTest::ouvrirLeCabinetSansRattachement() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
5. $this->fail("Au bout de {$limite} s, l'autre processus tourne sans attendre de verrou que tient le test : l'opération concurrente ne passerait pas après celle du test.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::concurrencerDesQueLaLigneEstVerrouillee() → TestCase::attendreQueLeProcessusAttendeUnVerrou()
6. $this->assertTrue($this->attendre($concurrente)->successful())
7. $this->assertInstanceOf(InvokedProcess::class, $concurrente) ⟵ ExpertsComptablesConcurrenceTest::attendre()
8. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ ExpertsComptablesConcurrenceTest::attendre() → TestCase::attendreLeProcessusConcurrent()
9. $this->fail($erreur->getMessage()) ⟵ ExpertsComptablesConcurrenceTest::attendre()
10. $this->assertSame(0, LienCabinet::query()->withoutGlobalScopes()->where('societe_id', $client->id)->where('etat', EtatDuLien::Actif->value)->count())
11. $this->assertSame(EtatDuLien::Termine, $declaration->fresh()->etat)
12. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
13. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_deux_ajouts_de_la_meme_personne_avec_le_meme_jeton_ne_creent_qu_un_compte`

- **Ligne** : 465
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->declarerSonExpertComptable($magasin)` ; `app(AjouterUnExpertComptableAction::class)` ; `->handle(User::query()->findOrFail($proprietaireId), LienCabinet::query()->withoutGlobalScopes()->findOrFail($declarationId), $personne, 'password', …` ; `->handle($this->proprietaireDe($magasin), $declaration, $personne, 'password', $jeton)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->fail("Au bout de {$limite} s, l'autre processus tourne sans attendre de verrou que tient le test : l'opération concurrente ne passerait pas après celle du test.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::concurrencerDesQueLaLigneEstVerrouillee() → TestCase::attendreQueLeProcessusAttendeUnVerrou()
3. $this->assertTrue($this->attendre($concurrente)->successful())
4. $this->assertInstanceOf(InvokedProcess::class, $concurrente) ⟵ ExpertsComptablesConcurrenceTest::attendre()
5. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ ExpertsComptablesConcurrenceTest::attendre() → TestCase::attendreLeProcessusConcurrent()
6. $this->fail($erreur->getMessage()) ⟵ ExpertsComptablesConcurrenceTest::attendre()
7. $this->assertSame([$compte->id], User::query()->where('name', 'Inès Garnier')->pluck('id')->all())
8. $this->assertCount(1, $this->entreesDAudit($magasin->societe, ActionAuditee::ExpertComptableCree))
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_suspendre_un_expert_comptable_pendant_qu_il_valide_un_achat_passe_avant_ou_apres`

- **Ligne** : 485
- **Sort** : retirer
- **Module** : 14
- **Clé** : —
- **Données de départ** : aides : `unAchatSaisiParLExpertComptable()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `->set(Magasin::query()->findOrFail($magasinId))` ; `app(ValiderFactureAchatAction::class)` ; `->handle(User::query()->findOrFail($marcId), FactureAchat::query()->findOrFail($factureId))` ; `app(ChangerStatutCompteAction::class)`.
- **Raison du retrait** : le test vérifie qu'un compte d'un cabinet lié, ou l'expert-comptable déclaré, écrit ou lit dans un établissement de son client ce que la règle lui interdit : une fiche de fournisseur, un achat, une pièce, un inventaire, les fiches des fournisseurs, les chiffres clés ou les graphiques du client (`cabinets.md`, « Le cabinet hors des établissements de son client (décision du 07/12/2026) » : « Ils ne voient ni les fiches des clients, des fournisseurs, des produits ou des services… », « Ils ne saisissent rien dans un établissement (ni vente, ni achat, ni fournisseur, ni inventaire, ni produit, ni réglage), et la base le refuse », « Ni le cabinet lié ni l'expert-comptable déclaré ne voient les chiffres clés ni les graphiques du tableau de bord de leur client »).
- **Ce que les assertions deviennent** : le même geste est refusé : la base refuse l'écriture au nom d'un compte d'un cabinet ou de l'expert-comptable déclaré, et le panneau de l'établissement du client rend `page.introuvable` ; le cabinet ne lit que les pièces des huit cases, dans le dossier du client (« Ventes et achats »), au module 14.
- **Assertions** (12) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ExpertsComptablesConcurrenceTest::unAchatSaisiParLExpertComptable() → TestCase::ouvrirUneSociete()
2. $this->fail("Au bout de {$limite} s, l'autre processus tourne sans attendre de verrou que tient le test : l'opération concurrente ne passerait pas après celle du test.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::concurrencerDesQueLeRegistreEstVerrouille() → TestCase::attendreQueLeProcessusAttendeUnVerrou()
3. $this->assertSame(StatutCompte::Suspendu, $marc->fresh()->statut)
4. $this->assertSame('brouillon', $statut, $validation->errorOutput()) ⟵ ExpertsComptablesConcurrenceTest::assertPasseAvantOuApres()
5. $this->assertSame('validee', $statut) ⟵ ExpertsComptablesConcurrenceTest::assertPasseAvantOuApres()
6. $this->assertLessThan(collect($this->entreesDAudit($societe, $retrait))->last()->id, $validee->id) ⟵ ExpertsComptablesConcurrenceTest::assertPasseAvantOuApres()
7. $this->assertPasseAvantOuApres($this->attendre($concurrente), $magasin->societe, $factureId, ActionAuditee::CompteSuspendu)
8. $this->assertInstanceOf(InvokedProcess::class, $concurrente) ⟵ ExpertsComptablesConcurrenceTest::attendre()
9. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ ExpertsComptablesConcurrenceTest::attendre() → TestCase::attendreLeProcessusConcurrent()
10. $this->fail($erreur->getMessage()) ⟵ ExpertsComptablesConcurrenceTest::attendre()
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_facture_d_achat_validee_par_l_expert_comptable_pendant_le_retrait_de_cette_autorisation_passe_avant_ou_apres`

- **Ligne** : 501
- **Sort** : retirer
- **Module** : 14
- **Clé** : —
- **Données de départ** : aides : `unAchatSaisiParLExpertComptable()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `->set(Magasin::query()->findOrFail($magasinId))` ; `app(ValiderFactureAchatAction::class)` ; `->handle(User::query()->findOrFail($marcId), FactureAchat::query()->findOrFail($factureId))` ; `app(ReglerLesAutorisationsDuCabinetAction::class)` ; `->handle($this->proprietaireDe($magasin), $this->declarationDe($magasin->societe), [PermissionRegistry::FACTURE_ACHAT_VIEW, PermissionRegistry::FACTU…`.
- **Raison du retrait** : le test vérifie qu'un compte d'un cabinet lié, ou l'expert-comptable déclaré, écrit ou lit dans un établissement de son client ce que la règle lui interdit : une fiche de fournisseur, un achat, une pièce, un inventaire, les fiches des fournisseurs, les chiffres clés ou les graphiques du client (`cabinets.md`, « Le cabinet hors des établissements de son client (décision du 07/12/2026) » : « Ils ne voient ni les fiches des clients, des fournisseurs, des produits ou des services… », « Ils ne saisissent rien dans un établissement (ni vente, ni achat, ni fournisseur, ni inventaire, ni produit, ni réglage), et la base le refuse », « Ni le cabinet lié ni l'expert-comptable déclaré ne voient les chiffres clés ni les graphiques du tableau de bord de leur client »).
- **Ce que les assertions deviennent** : le même geste est refusé : la base refuse l'écriture au nom d'un compte d'un cabinet ou de l'expert-comptable déclaré, et le panneau de l'établissement du client rend `page.introuvable` ; le cabinet ne lit que les pièces des huit cases, dans le dossier du client (« Ventes et achats »), au module 14.
- **Assertions** (12) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ExpertsComptablesConcurrenceTest::unAchatSaisiParLExpertComptable() → TestCase::ouvrirUneSociete()
2. $this->fail("Au bout de {$limite} s, l'autre processus tourne sans attendre de verrou que tient le test : l'opération concurrente ne passerait pas après celle du test.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::concurrencerDesQueLeRegistreEstVerrouille() → TestCase::attendreQueLeProcessusAttendeUnVerrou()
3. $this->assertNotContains(PermissionRegistry::FACTURE_ACHAT_VALIDER, $marc->fresh()->autorisationsDans($magasin))
4. $this->assertSame('brouillon', $statut, $validation->errorOutput()) ⟵ ExpertsComptablesConcurrenceTest::assertPasseAvantOuApres()
5. $this->assertSame('validee', $statut) ⟵ ExpertsComptablesConcurrenceTest::assertPasseAvantOuApres()
6. $this->assertLessThan(collect($this->entreesDAudit($societe, $retrait))->last()->id, $validee->id) ⟵ ExpertsComptablesConcurrenceTest::assertPasseAvantOuApres()
7. $this->assertPasseAvantOuApres($this->attendre($concurrente), $magasin->societe, $factureId, ActionAuditee::AutorisationsDuCabinetModifiees)
8. $this->assertInstanceOf(InvokedProcess::class, $concurrente) ⟵ ExpertsComptablesConcurrenceTest::attendre()
9. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ ExpertsComptablesConcurrenceTest::attendre() → TestCase::attendreLeProcessusConcurrent()
10. $this->fail($erreur->getMessage()) ⟵ ExpertsComptablesConcurrenceTest::attendre()
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_rattachement_pendant_l_export_du_journal_par_l_expert_comptable_passe_tout_entier_avant_ou_apres`

- **Ligne** : 538
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `ouvrirUneSociete()`, `ouvrirLeCabinetSansRattachement()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(RattacherUneDeclarationAction::class)` ; `->handle($declarationDeLyon, $cabinetId)` ; `app(TenantContext::class)` ; `app(ExporterJournalDesEvenementsAction::class)` ; `->handle($marc->fresh(), $jour, $jour)` ; `->handle(User::query()->findOrFail($leaId), $jour, $jour)` ; `->handle((int) $this->declarationDe($paris->societe)->getKey(), $cabinetId)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (19) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
3. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ ExpertsComptablesConcurrenceTest::ouvrirLeCabinetSansRattachement() → TestCase::ouvrirUnCabinet()
4. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ ExpertsComptablesConcurrenceTest::ouvrirLeCabinetSansRattachement() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
5. $this->fail("Au bout de {$limite} s, l'autre processus tourne sans attendre de verrou que tient le test : l'opération concurrente ne passerait pas après celle du test.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::concurrencerDesQueLeRegistreEstVerrouille() → TestCase::attendreQueLeProcessusAttendeUnVerrou()
6. $this->assertTrue($this->attendre($concurrente)->successful())
7. $this->assertInstanceOf(InvokedProcess::class, $concurrente) ⟵ ExpertsComptablesConcurrenceTest::attendre()
8. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ ExpertsComptablesConcurrenceTest::attendre() → TestCase::attendreLeProcessusConcurrent()
9. $this->fail($erreur->getMessage()) ⟵ ExpertsComptablesConcurrenceTest::attendre()
10. $this->assertSame([(string) CodeEvenement::ExportDeDonnees->value, (string) CodeEvenement::ModificationDesDroits->value, (string) CodeEvenement::ModificationDesDroits->value], array_slice($evenements, -3))
11. $this->fail("Au bout de {$limite} s, l'autre processus tourne sans attendre de verrou que tient le test : l'opération concurrente ne passerait pas après celle du test.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::concurrencerDesQueLeRegistreEstVerrouille() → TestCase::attendreQueLeProcessusAttendeUnVerrou()
12. $this->assertInstanceOf(InvokedProcess::class, $concurrente) ⟵ ExpertsComptablesConcurrenceTest::attendre()
13. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ ExpertsComptablesConcurrenceTest::attendre() → TestCase::attendreLeProcessusConcurrent()
14. $this->fail($erreur->getMessage()) ⟵ ExpertsComptablesConcurrenceTest::attendre()
15. $this->assertFalse($resultat->successful())
16. $this->assertStringContainsString('AuthorizationException', $resultat->errorOutput())
17. $this->assertSame(0, $exports())
18. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
19. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
