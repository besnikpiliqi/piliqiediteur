# `tests/Feature/Editeur/ProceduresTest.php`

- **Sort du fichier** : adapter
- **Module** : 19 (13)
- **Objet** : Procédures de l'éditeur.
- **Tests** : 13 ; **assertions** (développées dans les aides) : 157 ; sorts : adapter 4, garder 9

## `test_une_procedure_sans_justification_ni_piece_est_refusee`

- **Ligne** : 72
- **Sort** : garder
- **Module** : 19
- **Clé** : à reprendre par le module 19
- **Données de départ** : préparation : setUp ; aides : `inscrireUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->envoyerUnCourrier($societe, ['--justification' => 'Trop court'])` ; `$this->envoyerUnCourrier($societe, ['--piece' => ''])`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (11) :

~~~~~
1. $commande->expectsQuestion('Nom de l\'opérateur', $operateur) ⟵ ProceduresTest::envoyerUnCourrier()
2. ->expectsQuestion('Secret de l\'opérateur', $secret) ⟵ ProceduresTest::envoyerUnCourrier()
3. ->expectsOutputToContain('Une procédure de l\'éditeur exige sa justification')
4. ->assertFailed()
5. $commande->expectsQuestion('Nom de l\'opérateur', $operateur) ⟵ ProceduresTest::envoyerUnCourrier()
6. ->expectsQuestion('Secret de l\'opérateur', $secret) ⟵ ProceduresTest::envoyerUnCourrier()
7. ->expectsOutputToContain('Une procédure de l\'éditeur exige sa justification')
8. ->assertFailed()
9. $this->assertSame($avant, $this->ecritures())
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_procedure_sans_confirmation_est_refusee`

- **Ligne** : 91
- **Sort** : garder
- **Module** : 19
- **Clé** : à reprendre par le module 19
- **Données de départ** : préparation : setUp ; aides : `inscrireUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->envoyerUnCourrier($societe, ['--confirmer' => '000000018'])` ; `$this->envoyerUnCourrier($societe, ['--confirmer' => null])` ; `$this->envoyerUnCourrier($societe, ['--confirmer' => null, '--no-interaction' => true])` ; `$this->envoyerUnCourrier($societe, ['--no-interaction' => true])`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (19) :

~~~~~
1. $commande->expectsQuestion('Nom de l\'opérateur', $operateur) ⟵ ProceduresTest::envoyerUnCourrier()
2. ->expectsQuestion('Secret de l\'opérateur', $secret) ⟵ ProceduresTest::envoyerUnCourrier()
3. ->expectsOutputToContain('Confirmation absente ou différente : rien n\'est fait.')
4. ->assertFailed()
5. $commande->expectsQuestion('Nom de l\'opérateur', $operateur) ⟵ ProceduresTest::envoyerUnCourrier()
6. ->expectsQuestion('Secret de l\'opérateur', $secret) ⟵ ProceduresTest::envoyerUnCourrier()
7. ->expectsQuestion("Retapez le SIREN {$societe->siren} pour confirmer", '000000018')
8. ->assertFailed()
9. $commande->expectsQuestion('Nom de l\'opérateur', $operateur) ⟵ ProceduresTest::envoyerUnCourrier()
10. ->expectsQuestion('Secret de l\'opérateur', $secret) ⟵ ProceduresTest::envoyerUnCourrier()
11. ->expectsOutputToContain('Confirmation absente ou différente : rien n\'est fait.')
12. ->assertFailed()
13. $commande->expectsQuestion('Nom de l\'opérateur', $operateur) ⟵ ProceduresTest::envoyerUnCourrier()
14. ->expectsQuestion('Secret de l\'opérateur', $secret) ⟵ ProceduresTest::envoyerUnCourrier()
15. ->expectsOutputToContain('ne se lance que dans un terminal interactif')
16. ->assertFailed()
17. $this->assertSame($avant, $this->ecritures())
18. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
19. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_operateur_inconnu_ou_un_secret_faux_est_refuse`

- **Ligne** : 116
- **Sort** : garder
- **Module** : 19
- **Clé** : à reprendre par le module 19
- **Données de départ** : préparation : setUp ; aides : `inscrireUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->envoyerUnCourrier($societe, operateur: $nom, secret: $secret)`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (7) :

~~~~~
1. $commande->expectsQuestion('Nom de l\'opérateur', $operateur) ⟵ ProceduresTest::envoyerUnCourrier()
2. ->expectsQuestion('Secret de l\'opérateur', $secret) ⟵ ProceduresTest::envoyerUnCourrier()
3. ->expectsOutputToContain(RegistreDesOperateurs::MESSAGE_REFUS)
4. ->assertFailed()
5. $this->assertSame($avant, $this->ecritures())
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_procedure_refusee_n_ecrit_rien`

- **Ligne** : 139
- **Sort** : garder
- **Module** : 19
- **Clé** : à reprendre par le module 19
- **Données de départ** : préparation : setUp ; aides : `societeAvecUnePiece()`, `inscrireUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `app(ServiceEnvoiRecommande::class)` ; `$this->saisirLeCodeDuCourrier($validee)`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (26) :

~~~~~
1. ->expectsQuestion('Nom de l\'opérateur', 'alice') ⟵ ProceduresTest::procedure()
2. ->expectsQuestion('Secret de l\'opérateur', 'secret-d-alice') ⟵ ProceduresTest::procedure()
3. ->expectsOutputToContain('Motif inconnu.')
4. ->assertFailed()
5. ->expectsQuestion('Nom de l\'opérateur', 'alice') ⟵ ProceduresTest::procedure()
6. ->expectsQuestion('Secret de l\'opérateur', 'secret-d-alice') ⟵ ProceduresTest::procedure()
7. ->assertFailed()
8. ->expectsQuestion('Nom de l\'opérateur', 'alice') ⟵ ProceduresTest::procedure()
9. ->expectsQuestion('Secret de l\'opérateur', 'secret-d-alice') ⟵ ProceduresTest::procedure()
10. ->expectsOutputToContain(CloreLInscriptionAction::MESSAGE_MOTIF_INCONNU)
11. ->assertFailed()
12. $this->assertSame($avant, $this->ecritures())
13. $this->assertNull($piece->effacee_le)
14. ->assertExists((string) $piece->chemin)
15. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
16. ->expectsQuestion('Nom de l\'opérateur', 'alice') ⟵ ProceduresTest::procedure()
17. ->expectsQuestion('Secret de l\'opérateur', 'secret-d-alice') ⟵ ProceduresTest::procedure()
18. ->expectsOutputToContain(CloreLInscriptionAction::MESSAGE_N_ATTEND_PLUS)
19. ->assertFailed()
20. ->expectsQuestion('Nom de l\'opérateur', 'alice') ⟵ ProceduresTest::procedure()
21. ->expectsQuestion('Secret de l\'opérateur', 'secret-d-alice') ⟵ ProceduresTest::procedure()
22. ->expectsOutputToContain(EnvoyerCodeDeConfirmationAction::MESSAGE_N_ATTEND_PLUS)
23. ->assertFailed()
24. $this->assertSame($avant, $this->ecritures())
25. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
26. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_procedure_faite_s_inscrit_au_journal_d_audit_avec_son_origine_et_son_operateur`

- **Ligne** : 185
- **Sort** : garder
- **Module** : 19
- **Clé** : à reprendre par le module 19
- **Données de départ** : préparation : setUp ; aides : `societeAvecUnePiece()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `PIECE`, `JUSTIFICATION`.
- **Geste** : `app(ServiceEnvoiRecommande::class)` ; `app(TenantContext::class)`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (11) :

~~~~~
1. ->expectsQuestion('Nom de l\'opérateur', 'alice') ⟵ ProceduresTest::procedure()
2. ->expectsQuestion('Secret de l\'opérateur', 'secret-d-alice') ⟵ ProceduresTest::procedure()
3. ->expectsOutputToContain('Examen inscrit, pièces effacées ; le courrier recommandé est parti')
4. ->assertSuccessful()
5. $this->assertSame(['nouveau_courrier_apres_examen_des_pieces', 'editeur', $operateur], [$ligne->details['decision'], $ligne->fournisseur, $ligne->operateur])
6. $this->assertSame(['editeur', self::JUSTIFICATION, $operateur], [$entree->origine, $entree->justification, $entree->operateur])
7. $this->assertSame([TypeVerification::SireneUnite->value, 'editeur', self::JUSTIFICATION, $operateur], [$consultation->nouvelles_valeurs['type'], $consultation->origine, $consultation->justification, $consultation->operateur])
8. $this->assertCount($courriers + 1, app(ServiceEnvoiRecommande::class)->envois())
9. $this->assertSame([0, true], [app(TenantContext::class)->runAsSociete($societe, fn (): int => PieceVerification::query()->whereNull('effacee_le')->count()), $societe->fresh()->attendSonCode()])
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_editeur_societe_clore_au_motif_type_errone_clot_l_inscription_et_previent_le_proprietaire`

- **Ligne** : 226
- **Sort** : garder
- **Module** : 19
- **Clé** : à reprendre par le module 19
- **Données de départ** : préparation : setUp ; aides : `inscrireUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `JUSTIFICATION`.
- **Geste** : `app(TenantContext::class)`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (12) :

~~~~~
1. ->expectsQuestion('Nom de l\'opérateur', 'alice') ⟵ ProceduresTest::procedure()
2. ->expectsQuestion('Secret de l\'opérateur', 'secret-d-alice') ⟵ ProceduresTest::procedure()
3. ->expectsOutputToContain('Inscription close : Type d\'activité choisi par erreur, à la demande du propriétaire.')
4. ->assertSuccessful()
5. $this->assertSame([true, MotifCloture::TypeErrone, false], [$close->estClose(), $close->motif_cloture, Societe::sirenPris((string) $societe->siren)])
6. $this->assertSame([MotifCloture::TypeErrone->value, 'editeur', self::JUSTIFICATION], [$cloture->nouvelles_valeurs['motif'], $cloture->origine, $cloture->justification])
7. $this->assertSame('L\'inscription de votre société est close', $avis['title'])
8. $this->assertStringContainsString($reinscription, $avis['body'])
9. $this->assertTrue($mail->hasTo('jeanne@maboutique.fr'))
10. $mail->assertSeeInText($reinscription)
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_editeur_societe_clore_au_motif_type_errone_refuse_une_societe_validee`

- **Ligne** : 255
- **Sort** : adapter
- **Module** : 19
- **Clé** : à reprendre par le module 19
- **Données de départ** : préparation : setUp ; aides : `inscrireUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->saisirLeCodeDuCourrier($validee)`.
- **Ce qui change** :
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (9) :

~~~~~
1. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
2. ->expectsQuestion('Nom de l\'opérateur', 'alice') ⟵ ProceduresTest::procedure()
3. ->expectsQuestion('Secret de l\'opérateur', 'secret-d-alice') ⟵ ProceduresTest::procedure()
4. ->expectsOutputToContain(CloreLInscriptionAction::MESSAGE_N_ATTEND_PLUS)
5. ->assertFailed()
6. $this->assertSame($avant, $this->ecritures())
7. $this->assertSame([true, false, TypeDActivite::Commerce], [$validee->fresh()->estValidee(), $validee->fresh()->estClose(), $validee->fresh()->type_activite])
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_editeur_cabinet_verifier_ordre_exige_justification_piece_siren_et_operateur_et_s_inscrit_a_l_audit`

- **Ligne** : 278
- **Sort** : adapter
- **Module** : 19
- **Clé** : à reprendre par le module 19
- **Données de départ** : préparation : setUp ; aides : `inscrireUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `JUSTIFICATION`, `PIECE`.
- **Geste** : `$this->saisirLeCodeDuCourrier($cabinet)` ; `app(VerifierLOrdreAction::class)` ; `->handle($proprietaire, $cabinet->fresh(), ['numero_ordre' => '75-00042', 'conseil_regional' => 'Paris Île-de-France'])` ; `app(TenantContext::class)` ; `$this->artisan('editeur:cabinet:verifier-ordre', ['societe' => (string) $cabinet->id, ...$options, '--confirmer' => $cabinet->siren])` ; `$this->artisan('editeur:cabinet:verifier-ordre', ['societe' => (string) $cabinet->id, ...$options, '--justification' => self::JUSTIFICATION, '--piece…`.
- **Ce qui change** :
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (18) :

~~~~~
1. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
2. ->assertFailed()
3. ->assertFailed()
4. ->expectsQuestion('Nom de l\'opérateur', 'alice')
5. ->expectsQuestion('Secret de l\'opérateur', 'faux-secret')
6. ->assertFailed()
7. $this->assertSame($avant, $this->ecritures())
8. $this->assertFalse($cabinet->fresh()->estUnCabinetVerifie())
9. ->expectsQuestion('Nom de l\'opérateur', 'alice') ⟵ ProceduresTest::procedure()
10. ->expectsQuestion('Secret de l\'opérateur', 'secret-d-alice') ⟵ ProceduresTest::procedure()
11. ->expectsOutputToContain('Inscription à l\'Ordre vérifiée.')
12. ->assertSuccessful()
13. $this->assertSame(['75-00042', 'Paris Île-de-France', VoieDeVerificationOrdre::Editeur, null], [$verification->numero_ordre, $verification->conseil_regional_ordre, $verification->ordre_voie, $verification->ordre_demande_le])
14. $this->assertTrue($cabinet->fresh()->estUnCabinetVerifie())
15. $this->assertSame(['editeur', self::JUSTIFICATION, ['alice'], 'editeur'], [$entree->origine, $entree->justification, $entree->operateur['operateurs'], $entree->nouvelles_valeurs['voie']])
16. $this->assertContains('L\'éditeur a vérifié l\'inscription de votre cabinet au tableau de l\'Ordre.', $proprietaire->notifications()->get()->pluck('data.body')->all())
17. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
18. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_editeur_cabinet_verifier_ordre_refuse_une_societe_qui_n_est_pas_un_cabinet`

- **Ligne** : 309
- **Sort** : garder
- **Module** : 19
- **Clé** : à reprendre par le module 19
- **Données de départ** : préparation : setUp ; aides : `inscrireUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (8) :

~~~~~
1. ->expectsQuestion('Nom de l\'opérateur', 'alice') ⟵ ProceduresTest::procedure()
2. ->expectsQuestion('Secret de l\'opérateur', 'secret-d-alice') ⟵ ProceduresTest::procedure()
3. ->expectsOutputToContain(ConstaterLInscriptionALOrdreAction::MESSAGE_PAS_UN_CABINET)
4. ->assertFailed()
5. $this->assertSame($avant, $this->ecritures())
6. $this->assertSame(0, DB::table('cabinets')->count())
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_editeur_cabinet_refuser_ordre_previent_le_proprietaire_avec_le_motif`

- **Ligne** : 327
- **Sort** : adapter
- **Module** : 19
- **Clé** : à reprendre par le module 19
- **Données de départ** : préparation : setUp ; aides : `inscrireUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->saisirLeCodeDuCourrier($cabinet)` ; `app(VerifierLOrdreAction::class)` ; `->handle($proprietaire, $cabinet->fresh(), ['numero_ordre' => '75-00042', 'conseil_regional' => 'Paris'])` ; `app(TenantContext::class)`.
- **Ce qui change** :
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (9) :

~~~~~
1. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
2. ->expectsQuestion('Nom de l\'opérateur', 'alice') ⟵ ProceduresTest::procedure()
3. ->expectsQuestion('Secret de l\'opérateur', 'secret-d-alice') ⟵ ProceduresTest::procedure()
4. ->assertSuccessful()
5. $this->assertSame([null, null, $motif], [$verification->ordre_demande_le, $verification->ordre_verifie_le, $verification->ordre_motif_refus])
6. $this->assertSame([['motif' => $motif], 'editeur'], [$entree->nouvelles_valeurs, $entree->origine])
7. Notification::assertSentTo($proprietaire, AvisDuCabinet::class, fn (AvisDuCabinet $avis, array $canaux): bool => $avis->titre === 'Inscription à l\'Ordre refusée' && str_contains($avis->texte, $motif) && $canaux === ['database', 'mail'])
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_radiation_d_un_cabinet_constatee_par_l_editeur_met_fin_a_tous_ses_liens`

- **Ligne** : 355
- **Sort** : adapter
- **Module** : 19
- **Clé** : à reprendre par le module 19
- **Données de départ** : préparation : setUp ; aides : `ouvrirUnCabinet()`, `ouvrirUneSociete()`, `lierLeCabinet()`, `proprietaireDuCabinet()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->lierLeCabinet($cabinet, $premier)` ; `$this->lierLeCabinet($cabinet, $second)` ; `app(TenantContext::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (17) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
4. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
5. ->expectsQuestion('Nom de l\'opérateur', 'alice') ⟵ ProceduresTest::procedure()
6. ->expectsQuestion('Secret de l\'opérateur', 'secret-d-alice') ⟵ ProceduresTest::procedure()
7. ->assertSuccessful()
8. $this->assertNotNull($cabinet->cabinet()->sole()->ordre_retire_le)
9. $this->assertFalse($cabinet->fresh()->estUnCabinetVerifie())
10. $this->assertSame([EtatDuLien::Termine, MotifDeFinDuLien::CabinetPlusVerifie], [$lien->fresh()->etat, $lien->fresh()->motif_fin])
11. $this->assertSame([['motif' => $motif], 'editeur'], [$retrait->nouvelles_valeurs, $retrait->origine])
12. $this->assertSame(['cabinet_plus_verifie', 'editeur'], [$fin->nouvelles_valeurs['motif'], $fin->origine])
13. $this->assertContains('Radiation de l\'Ordre constatée', $this->proprietaireDuCabinet($cabinet)->notifications()->get()->pluck('data.title')->all())
14. $this->assertContains('Lien avec votre cabinet terminé', $this->proprietaireDe($magasin)->notifications()->get()->pluck('data.title')->all())
15. $this->assertNull(collect($this->modificationsDesDroits($magasin))->where('membre.id', $this->proprietaireDuCabinet($cabinet)->id)->last()['apres'])
16. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
17. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_societe_inconnue_est_refusee`

- **Ligne** : 382
- **Sort** : garder
- **Module** : 19
- **Clé** : à reprendre par le module 19
- **Données de départ** : préparation : setUp ; aides : `inscrireUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->artisan('editeur:courrier:envoyer', ['societe' => $inconnue])`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (5) :

~~~~~
1. ->expectsOutputToContain('Société inconnue : donnez son identifiant ou son uuid.')
2. ->assertFailed()
3. $this->assertSame($avant, $this->ecritures())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_texte_qui_n_est_ni_un_identifiant_ni_un_uuid_est_refuse`

- **Ligne** : 396
- **Sort** : garder
- **Module** : 19
- **Clé** : à reprendre par le module 19
- **Données de départ** : préparation : setUp ; aides : `inscrireUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->artisan('editeur:courrier:envoyer', ['societe' => $texte])`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (5) :

~~~~~
1. ->expectsOutputToContain('Société inconnue : donnez son identifiant ou son uuid.')
2. ->assertFailed()
3. $this->assertSame($avant, $this->ecritures())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
