# `tests/Feature/Authorization/ActionsHorsEcranTest.php`

- **Sort du fichier** : adapter
- **Module** : 1 (4)
- **Objet** : Rôles, autorisations et contrôle des droits.
- **Tests** : 4 ; **assertions** (développées dans les aides) : 67 ; sorts : adapter 4

## `test_chaque_action_refuse_un_auteur_sans_le_droit_sans_rien_ecrire`

- **Ligne** : 200
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/AutorisationsDesGestesTest` · `test_geste_sans_son_autorisation_refuse`
- **Données de départ** : préparation : setUp, DataProvider ; aides : `ouvrirUneSociete()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (12) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ ActionsHorsEcranTest::geste() → TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ ActionsHorsEcranTest::geste() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. $this->fail('Le geste aurait dû être refusé.') ⟵ ActionsHorsEcranTest::assertRefuseSansRienEcrire()
5. $this->assertContains($refus->getMessage(), self::REFUS_DES_DROITS, $refus::class.' : '.$refus->getMessage()) ⟵ ActionsHorsEcranTest::assertRefuseSansRienEcrire()
6. $this->assertSame($avant, $this->empreinteDeLaBase()) ⟵ ActionsHorsEcranTest::assertRefuseSansRienEcrire()
7. Mail::assertNothingOutgoing() ⟵ ActionsHorsEcranTest::assertRefuseSansRienEcrire()
8. Notification::assertNothingSent() ⟵ ActionsHorsEcranTest::assertRefuseSansRienEcrire()
9. Queue::assertNothingPushed() ⟵ ActionsHorsEcranTest::assertRefuseSansRienEcrire()
10. $this->assertRefuseSansRienEcrire($geste, $sansDroit)
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_chaque_action_refuse_un_auteur_d_une_autre_societe_sans_rien_ecrire`

- **Ligne** : 220
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/AutorisationsDesGestesTest` · `test_geste_sans_son_autorisation_refuse`
- **Données de départ** : préparation : setUp, DataProvider ; aides : `ouvrirUneSociete()`, `administrateurQuiVendChezLui()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `VENTES`.
- **Geste** : `app(TenantContext::class)` ; `->set($magasin)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (14) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ ActionsHorsEcranTest::geste() → TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ ActionsHorsEcranTest::geste() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
5. $this->assertTrue(app(TenantContext::class)->runAs($chezLui, fn (): bool => Gate::forUser($administrateur)->allows($autorisation)), "L'administrateur d'ailleurs devrait avoir « {$autorisation} » dans son magasin.",) ⟵ ActionsHorsEcranTest::administrateurQuiVendChezLui()
6. $this->fail('Le geste aurait dû être refusé.') ⟵ ActionsHorsEcranTest::assertRefuseSansRienEcrire()
7. $this->assertContains($refus->getMessage(), self::REFUS_DES_DROITS, $refus::class.' : '.$refus->getMessage()) ⟵ ActionsHorsEcranTest::assertRefuseSansRienEcrire()
8. $this->assertSame($avant, $this->empreinteDeLaBase()) ⟵ ActionsHorsEcranTest::assertRefuseSansRienEcrire()
9. Mail::assertNothingOutgoing() ⟵ ActionsHorsEcranTest::assertRefuseSansRienEcrire()
10. Notification::assertNothingSent() ⟵ ActionsHorsEcranTest::assertRefuseSansRienEcrire()
11. Queue::assertNothingPushed() ⟵ ActionsHorsEcranTest::assertRefuseSansRienEcrire()
12. $this->assertRefuseSansRienEcrire($geste, $attaquant)
13. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
14. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_chaque_action_refuse_un_auteur_suspendu_ou_retire_sans_rien_ecrire`

- **Ligne** : 234
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/AutorisationsDesGestesTest` · `test_geste_sans_son_autorisation_refuse`
- **Données de départ** : préparation : setUp, DataProvider ; aides : `ouvrirUneSociete()`, `proprietaireDe()`, `responsable()`, `administrateur()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ChangerStatutCompteAction::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (19) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ ActionsHorsEcranTest::geste() → TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ ActionsHorsEcranTest::geste() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. $this->fail('Le geste aurait dû être refusé.') ⟵ ActionsHorsEcranTest::assertRefuseSansRienEcrire()
5. $this->assertContains($refus->getMessage(), self::REFUS_DES_DROITS, $refus::class.' : '.$refus->getMessage()) ⟵ ActionsHorsEcranTest::assertRefuseSansRienEcrire()
6. $this->assertSame($avant, $this->empreinteDeLaBase()) ⟵ ActionsHorsEcranTest::assertRefuseSansRienEcrire()
7. Mail::assertNothingOutgoing() ⟵ ActionsHorsEcranTest::assertRefuseSansRienEcrire()
8. Notification::assertNothingSent() ⟵ ActionsHorsEcranTest::assertRefuseSansRienEcrire()
9. Queue::assertNothingPushed() ⟵ ActionsHorsEcranTest::assertRefuseSansRienEcrire()
10. $this->assertRefuseSansRienEcrire($geste, $suspendu)
11. $this->fail('Le geste aurait dû être refusé.') ⟵ ActionsHorsEcranTest::assertRefuseSansRienEcrire()
12. $this->assertContains($refus->getMessage(), self::REFUS_DES_DROITS, $refus::class.' : '.$refus->getMessage()) ⟵ ActionsHorsEcranTest::assertRefuseSansRienEcrire()
13. $this->assertSame($avant, $this->empreinteDeLaBase()) ⟵ ActionsHorsEcranTest::assertRefuseSansRienEcrire()
14. Mail::assertNothingOutgoing() ⟵ ActionsHorsEcranTest::assertRefuseSansRienEcrire()
15. Notification::assertNothingSent() ⟵ ActionsHorsEcranTest::assertRefuseSansRienEcrire()
16. Queue::assertNothingPushed() ⟵ ActionsHorsEcranTest::assertRefuseSansRienEcrire()
17. $this->assertRefuseSansRienEcrire($geste, $retire)
18. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
19. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_compte_de_cabinet_n_ecrit_que_ce_que_le_client_autorise_meme_par_l_action`

- **Ligne** : 258
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/AutorisationsDesGestesTest` · `test_geste_sans_son_autorisation_refuse`
- **Données de départ** : préparation : setUp, DataProvider ; aides : `ouvrirUneSociete()`, `collaborateurDuCabinetLie()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `ACHATS`, `CONSULTATIONS`.
- **Geste** : `app(ReglerLesAutorisationsDuCabinetAction::class)` ; `->handle($this->proprietaireDe($magasin), $lien, [...PermissionRegistry::parDefautDuCabinet(TypeDActivite::Commerce), ...PermissionRegistry::ajoutabl…` ; `app(TenantContext::class)` ; `->set($magasin)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
  - A8 : aucun compte d'un cabinet n'ouvre un établissement du client ; il lit dans le dossier du client (`cabinets.md`, 07/12/2026).
  - A11 : ce que le test permet au cabinet chez son client hors des huit cases devient refusé ; ses refus restent, sans condition (`cabinets.md`).
- **Assertions** (22) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ ActionsHorsEcranTest::geste() → TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ ActionsHorsEcranTest::geste() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet()
5. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
6. $this->fail('Le geste aurait dû être refusé.') ⟵ ActionsHorsEcranTest::assertRefuseSansRienEcrire()
7. $this->assertContains($refus->getMessage(), self::REFUS_DES_DROITS, $refus::class.' : '.$refus->getMessage()) ⟵ ActionsHorsEcranTest::assertRefuseSansRienEcrire()
8. $this->assertSame($avant, $this->empreinteDeLaBase()) ⟵ ActionsHorsEcranTest::assertRefuseSansRienEcrire()
9. Mail::assertNothingOutgoing() ⟵ ActionsHorsEcranTest::assertRefuseSansRienEcrire()
10. Notification::assertNothingSent() ⟵ ActionsHorsEcranTest::assertRefuseSansRienEcrire()
11. Queue::assertNothingPushed() ⟵ ActionsHorsEcranTest::assertRefuseSansRienEcrire()
12. $this->assertRefuseSansRienEcrire($geste, $collaborateur)
13. $this->fail('Le geste aurait dû être refusé.') ⟵ ActionsHorsEcranTest::assertRefuseSansRienEcrire()
14. $this->assertContains($refus->getMessage(), self::REFUS_DES_DROITS, $refus::class.' : '.$refus->getMessage()) ⟵ ActionsHorsEcranTest::assertRefuseSansRienEcrire()
15. $this->assertSame($avant, $this->empreinteDeLaBase()) ⟵ ActionsHorsEcranTest::assertRefuseSansRienEcrire()
16. Mail::assertNothingOutgoing() ⟵ ActionsHorsEcranTest::assertRefuseSansRienEcrire()
17. Notification::assertNothingSent() ⟵ ActionsHorsEcranTest::assertRefuseSansRienEcrire()
18. Queue::assertNothingPushed() ⟵ ActionsHorsEcranTest::assertRefuseSansRienEcrire()
19. $this->assertRefuseSansRienEcrire($geste, $collaborateur)
20. $this->assertNotSame($avant, $this->empreinteDeLaBase())
21. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
22. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
