# `tests/Feature/Editeur/SirenErroneTest.php`

- **Sort du fichier** : adapter
- **Module** : 19 (16)
- **Objet** : Procédures de l'éditeur.
- **Tests** : 16 ; **assertions** (développées dans les aides) : 203 ; sorts : adapter 15, garder 1

## `test_l_examen_liste_les_documents_concernes_sans_en_modifier_aucun`

- **Ligne** : 90
- **Sort** : adapter
- **Module** : 19
- **Clé** : à reprendre par le module 19
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-11-02 10:00:00'))` ; `$this->travelTo(self::aParis('2026-11-02 09:55:00'))` ; comptes : ceux des aides, ou aucun ; constantes lues : `JUSTIFICATION`, `PIECE`.
- **Geste** : `$this->vendre($magasin)` ; `app(ExaminerSirenAction::class)` ; `->handle($societe, $sirenCorrect, DecisionExamenSiren::Erreur, $this->editeur(['alice']))` ; `$this->artisan('editeur:societe:examiner-siren', [ 'societe' => (string) $societe->id, '--siren-correct' => $sirenCorrect, '--decision' => 'erreur', …`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (14) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => app(ExaminerSirenAction::class)->handle($societe, $sirenCorrect, DecisionExamenSiren::Erreur, $this->editeur(['alice'])), VerificationRefuseeException::class, ExaminerSirenAction::MESSAGE_SANS_CODE)
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ SirenErroneTest::prouverLaRemiseDuCourrierDExamen() → TestCase::codeDuCourrier()
4. ->expectsQuestion('Nom de l\'opérateur', 'alice')
5. ->expectsQuestion('Secret de l\'opérateur', 'secret-d-alice')
6. ->expectsOutputToContain("LYON · ticket {$ticket->numero} du {$jour} · {$ticket->client_nom} · 12,00 € TTC, dont 12,00 € réglés · SIREN signé {$societe->siren}")
7. ->expectsOutputToContain('Examen inscrit : 1 document(s) concerné(s), décision « SIREN saisi par erreur, à corriger ».')
8. ->assertSuccessful()
9. $this->assertSame(['decision' => 'erreur', 'documents' => [['dernier' => $ticket->numero, 'magasin' => 'LYON', 'nombre' => 1, 'premier' => $ticket->numero, 'type' => 'ticket']], 'documents_emis_avant' => self::enUtc('2026-11-02 09:00:00')->format('Y-m-d H:i:s'), 'empreinte_des_documents' => hash('sha256', "LYON\tticket\t{$ticket->numero}\n"), 'siren_correct' => $sirenCorrect,], $examen->nouvelles_valeurs)
10. $this->assertSame(['editeur', ['alice']], [$examen->origine, $examen->operateur['operateurs']])
11. $this->assertSame($signatures, $this->signatures($magasin))
12. $this->assertSame((string) $societe->siren, $societe->fresh()->siren)
13. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
14. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_commande_d_examen_refuse_sans_confirmation_ni_operateur_authentifie_ni_code`

- **Ligne** : 137
- **Sort** : adapter
- **Module** : 19
- **Clé** : à reprendre par le module 19
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-11-02 10:00:00'))` ; comptes : ceux des aides, ou aucun ; constantes lues : `JUSTIFICATION`, `PIECE`.
- **Geste** : `$this->vendre($magasin)` ; `$this->lancerUneProcedureDeLEditeur('editeur:societe:examiner-siren', $societe, $parametres, [['alice', 'secret-d-alice']])` ; `$this->lancerUneProcedureDeLEditeur('editeur:societe:examiner-siren', $societe, [...$parametres, '--confirmer' => '000000018'], [])` ; `$this->lancerUneProcedureDeLEditeur('editeur:societe:examiner-siren', $societe, [...$parametres, '--confirmer' => null, '--no-interaction' => true], …` ; `$this->lancerUneProcedureDeLEditeur('editeur:societe:examiner-siren', $societe, [...$parametres, '--no-interaction' => true], [])` ; `$this->lancerUneProcedureDeLEditeur('editeur:societe:examiner-siren', $societe, $parametres, [$operateur])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (28) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $pendante->expectsQuestion("Nom de l'opérateur{$suffixe}", $nom) ⟵ TestCase::lancerUneProcedureDeLEditeur()
3. ->expectsQuestion("Secret de l'opérateur{$suffixe}", $secret) ⟵ TestCase::lancerUneProcedureDeLEditeur()
4. ->expectsOutputToContain(ExaminerSirenAction::MESSAGE_SANS_CODE)
5. ->assertFailed()
6. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ SirenErroneTest::prouverLaRemiseDuCourrierDExamen() → TestCase::codeDuCourrier()
7. $pendante->expectsQuestion("Nom de l'opérateur{$suffixe}", $nom) ⟵ TestCase::lancerUneProcedureDeLEditeur()
8. ->expectsQuestion("Secret de l'opérateur{$suffixe}", $secret) ⟵ TestCase::lancerUneProcedureDeLEditeur()
9. ->expectsOutputToContain('Confirmation absente ou différente : rien n\'est fait.')
10. ->assertFailed()
11. $pendante->expectsQuestion("Nom de l'opérateur{$suffixe}", $nom) ⟵ TestCase::lancerUneProcedureDeLEditeur()
12. ->expectsQuestion("Secret de l'opérateur{$suffixe}", $secret) ⟵ TestCase::lancerUneProcedureDeLEditeur()
13. ->expectsOutputToContain('Confirmation absente ou différente : rien n\'est fait.')
14. ->assertFailed()
15. $pendante->expectsQuestion("Nom de l'opérateur{$suffixe}", $nom) ⟵ TestCase::lancerUneProcedureDeLEditeur()
16. ->expectsQuestion("Secret de l'opérateur{$suffixe}", $secret) ⟵ TestCase::lancerUneProcedureDeLEditeur()
17. ->expectsOutputToContain('ne se lance que dans un terminal interactif')
18. ->assertFailed()
19. $pendante->expectsQuestion("Nom de l'opérateur{$suffixe}", $nom) ⟵ TestCase::lancerUneProcedureDeLEditeur()
20. ->expectsQuestion("Secret de l'opérateur{$suffixe}", $secret) ⟵ TestCase::lancerUneProcedureDeLEditeur()
21. ->expectsOutputToContain(RegistreDesOperateurs::MESSAGE_REFUS)
22. ->assertFailed()
23. $this->assertSame([], $this->entreesDAudit($societe, ActionAuditee::SirenExamine))
24. $this->assertSame($signatures, $this->signaturesDuRegistre($magasin))
25. $this->assertSame(1, User::query() ->where('societe_id', $societe->id) ->where('role_societe', RoleSociete::Proprietaire->value) ->where('statut', StatutCompte::Actif->value) ->count()) ⟵ TestCase::assertUnSeulProprietaireActif()
26. $this->assertUnSeulProprietaireActif($societe)
27. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
28. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_correction_exige_un_examen_concluant_a_une_erreur_et_deux_operateurs`

- **Ligne** : 176
- **Sort** : adapter
- **Module** : 19
- **Clé** : à reprendre par le module 19
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-11-02 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CorrigerSirenAction::class)` ; `->handle($societe->fresh(), $sirenCorrect, $sirets, null, $this->editeur(['alice']))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (18) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => $this->corriger($societe, $sirenCorrect, $sirets), VerificationRefuseeException::class, CorrigerSirenAction::MESSAGE_SANS_EXAMEN)
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ SirenErroneTest::prouverLaRemiseDuCourrierDExamen() → TestCase::codeDuCourrier()
4. $this->assertThrows(fn () => $this->corriger($societe, $sirenCorrect, $sirets), VerificationRefuseeException::class, CorrigerSirenAction::MESSAGE_SANS_EXAMEN)
5. $this->assertThrows(fn () => $this->corriger($societe, SocieteFactory::sirenFictif(), $sirets), VerificationRefuseeException::class, CorrigerSirenAction::MESSAGE_SANS_EXAMEN)
6. $this->assertThrows(fn () => app(CorrigerSirenAction::class)->handle($societe->fresh(), $sirenCorrect, $sirets, null, $this->editeur(['alice'])), VerificationRefuseeException::class, CorrigerSirenAction::MESSAGE_DEUX_OPERATEURS)
7. $this->assertThrows(fn () => $this->corriger($societe, $sirenCorrect, []), VerificationRefuseeException::class, CorrigerSirenAction::MESSAGE_SIRETS)
8. ->expectsQuestion('Nom de l\'opérateur (premier)', $premier) ⟵ SirenErroneTest::corrigerParLaCommande()
9. ->expectsQuestion('Secret de l\'opérateur (premier)', $secrets[$premier]) ⟵ SirenErroneTest::corrigerParLaCommande()
10. ->expectsQuestion('Nom de l\'opérateur (second)', $second) ⟵ SirenErroneTest::corrigerParLaCommande()
11. ->expectsQuestion('Secret de l\'opérateur (second)', $secrets[$second]) ⟵ SirenErroneTest::corrigerParLaCommande()
12. ->expectsOutputToContain('Cette procédure exige deux opérateurs distincts : rien n\'est fait.')
13. ->assertFailed()
14. $this->assertSame((string) $magasin->siret, (string) $magasin->fresh()->siret)
15. $this->assertNotSame($sirenCorrect, $societe->fresh()->siren)
16. $this->assertSame([], $this->entreesDAudit($societe, ActionAuditee::SirenCorrige))
17. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
18. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_correction_journalise_dans_chaque_magasin_et_garde_les_anciens_siret_reserves`

- **Ligne** : 209
- **Sort** : adapter
- **Module** : 19
- **Clé** : à reprendre par le module 19
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-11-02 10:00:00'))` ; comptes : ceux des aides, ou aucun ; constantes lues : `JUSTIFICATION`.
- **Geste** : `app(FermerMagasinAction::class)` ; `->handle($this->proprietaireDe($lyon), $bron->fresh(), MotifFermeture::Cessation, 'password')` ; `app(TenantContext::class)` ; `app(VerificateurIntegrite::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (24) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ SirenErroneTest::prouverLaRemiseDuCourrierDExamen() → TestCase::codeDuCourrier()
3. ->expectsQuestion('Nom de l\'opérateur (premier)', $premier) ⟵ SirenErroneTest::corrigerParLaCommande()
4. ->expectsQuestion('Secret de l\'opérateur (premier)', $secrets[$premier]) ⟵ SirenErroneTest::corrigerParLaCommande()
5. ->expectsQuestion('Nom de l\'opérateur (second)', $second) ⟵ SirenErroneTest::corrigerParLaCommande()
6. ->expectsQuestion('Secret de l\'opérateur (second)', $secrets[$second]) ⟵ SirenErroneTest::corrigerParLaCommande()
7. ->expectsOutputToContain("SIREN corrigé : {$sirenCorrect} ; les documents émis gardent l'ancien.")
8. ->assertSuccessful()
9. $this->assertSame([$sirenCorrect, IdentifiantsInsee::numeroTvaPropose($sirenCorrect)], [$corrigee->siren, $corrigee->numero_tva])
10. $this->assertSame([$nouveaux['LYON'], $nouveaux['VILL'], (string) $bron->siret], [(string) $lyon->fresh()->siret, (string) $villeurbanne->fresh()->siret, (string) $bron->fresh()->siret])
11. $this->assertTrue(SiretsDesMagasins::estReserve($siret), $siret)
12. $this->assertContains(['parametre' => 'siren', 'ancienne_valeur' => $ancienSiren, 'nouvelle_valeur' => $sirenCorrect], $parametres)
13. $this->assertContains(['parametre' => 'numero_tva', 'ancienne_valeur' => IdentifiantsInsee::numeroTvaPropose($ancienSiren), 'nouvelle_valeur' => IdentifiantsInsee::numeroTvaPropose($sirenCorrect)], $parametres)
14. $this->assertContains(['parametre' => 'siret', 'ancienne_valeur' => $anciens[$code], 'nouvelle_valeur' => $nouveaux[$code]], $parametres)
15. $this->assertTrue(app(TenantContext::class)->runAs($magasin->fresh(), fn (): bool => app(VerificateurIntegrite::class)->verifier($magasin->fresh())->estConforme()))
16. $this->assertContains(['parametre' => 'siren', 'ancienne_valeur' => $ancienSiren, 'nouvelle_valeur' => $sirenCorrect], $this->parametresJournalises($bron))
17. $this->assertNotContains('siret', array_column($this->parametresJournalises($bron), 'parametre'))
18. $this->assertSame(['editeur', self::JUSTIFICATION, ['alice', 'bruno']], [$correction->origine, $correction->justification, $correction->operateur['operateurs']])
19. $this->assertSame(['numero_tva' => IdentifiantsInsee::numeroTvaPropose($ancienSiren), 'siren' => $ancienSiren, 'sirets' => $anciens], $correction->anciennes_valeurs)
20. $this->assertSame(['numero_tva' => IdentifiantsInsee::numeroTvaPropose($sirenCorrect), 'siren' => $sirenCorrect, 'sirets' => $nouveaux], $correction->nouvelles_valeurs)
21. $this->assertSame(1, User::query()->where('societe_id', $societe->id)->where('role_societe', RoleSociete::Proprietaire->value)->where('statut', StatutCompte::Actif->value)->count())
22. $this->assertContains('Le SIREN de votre société est corrigé', $this->proprietaireDe($lyon)->notifications()->get()->pluck('data.title')->all())
23. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
24. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_aucun_document_emis_ne_change`

- **Ligne** : 256
- **Sort** : adapter
- **Module** : 19
- **Clé** : à reprendre par le module 19
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-11-02 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->vendre($magasin)` ; `app(TenantContext::class)` ; `->set($magasin->fresh())`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ SirenErroneTest::prouverLaRemiseDuCourrierDExamen() → TestCase::codeDuCourrier()
3. $this->assertSame($signatures, array_intersect_key($this->signatures($magasin), $signatures))
4. $this->assertSame([$ticket->numero, '12.00', $ancienSiren, (string) $magasin->siret], [$relu->numero, $relu->total_ttc, $relu->emetteur()->siren, $relu->emetteur()->siret])
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_numero_de_tva_qui_n_etait_pas_celui_de_l_ancien_siren_exige_le_nouveau_ou_la_confirmation_assujetti_unique`

- **Ligne** : 280
- **Sort** : adapter
- **Module** : 19
- **Clé** : à reprendre par le module 19
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-11-02 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->reglerLaSociete($magasin, ['numero_tva' => 'FR32123456789'])` ; `app(TenantContext::class)` ; `app(CorrigerSirenAction::class)` ; `->handle($societe->fresh(), $sirenCorrect, $sirets, null, $this->editeur(), assujettiUnique: true)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ SirenErroneTest::prouverLaRemiseDuCourrierDExamen() → TestCase::codeDuCourrier()
3. $this->assertThrows(fn () => $this->corriger($societe, $sirenCorrect, $sirets), VerificationRefuseeException::class, sprintf(CorrigerSirenAction::MESSAGE_NUMERO_TVA_A_CONFIRMER, 'FR32123456789'))
4. $this->assertNotSame($sirenCorrect, $societe->fresh()->siren)
5. $this->assertSame([$sirenCorrect, 'FR32123456789'], [$societe->fresh()->siren, $societe->fresh()->numero_tva])
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_numero_de_tva_donne_par_l_editeur_se_controle_et_se_normalise`

- **Ligne** : 305
- **Sort** : adapter
- **Module** : 19
- **Clé** : à reprendre par le module 19
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-11-02 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CorrigerSirenAction::class)` ; `->handle($societe->fresh(), $sirenCorrect, $sirets, $numeroTva, $this->editeur(), $assujettiUnique)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ SirenErroneTest::prouverLaRemiseDuCourrierDExamen() → TestCase::codeDuCourrier()
3. $this->assertThrows(fn () => $corriger('XX-1'), VerificationRefuseeException::class, NumeroTvaAuFormat::MESSAGE)
4. $this->assertThrows(fn () => $corriger('FR12345678901', true), VerificationRefuseeException::class, CorrigerSirenAction::MESSAGE_NUMERO_TVA_OU_ASSUJETTI)
5. $this->assertNotSame($sirenCorrect, $societe->fresh()->siren)
6. $this->assertSame([$sirenCorrect, 'FR12345678901'], [$societe->fresh()->siren, $societe->fresh()->numero_tva])
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_courrier_d_examen_montre_son_destinataire_et_fait_retaper_son_siren`

- **Ligne** : 330
- **Sort** : adapter
- **Module** : 19
- **Clé** : à reprendre par le module 19
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-11-02 10:00:00'))` ; comptes : ceux des aides, ou aucun ; constantes lues : `JUSTIFICATION`, `PIECE`.
- **Geste** : `$this->lancerUneProcedureDeLEditeur('editeur:courrier:envoyer', $societe, [...$parametres, '--confirmer' => $societe->siren], [])` ; `$this->lancerUneProcedureDeLEditeur('editeur:courrier:envoyer', $societe, $parametres, [])` ; `app(TenantContext::class)` ; `$this->lancerUneProcedureDeLEditeur('editeur:courrier:envoyer', $societe, [...$parametres, '--confirmer' => $sirenCorrect], [['alice', 'secret-d-alic…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (18) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $pendante->expectsQuestion("Nom de l'opérateur{$suffixe}", $nom) ⟵ TestCase::lancerUneProcedureDeLEditeur()
3. ->expectsQuestion("Secret de l'opérateur{$suffixe}", $secret) ⟵ TestCase::lancerUneProcedureDeLEditeur()
4. ->expectsOutputToContain("Il part à l'entreprise de SIREN {$sirenCorrect}, et non à la société ; destinataire officiel : Jeanne DUPONT, ENTREPRISE {$sirenCorrect}, 1 RUE DE LA REPUBLIQUE, 75001 PARIS.")
5. ->expectsOutputToContain('Confirmation absente ou différente : rien n\'est fait.')
6. ->assertFailed()
7. $pendante->expectsQuestion("Nom de l'opérateur{$suffixe}", $nom) ⟵ TestCase::lancerUneProcedureDeLEditeur()
8. ->expectsQuestion("Secret de l'opérateur{$suffixe}", $secret) ⟵ TestCase::lancerUneProcedureDeLEditeur()
9. ->expectsQuestion("Retapez le SIREN destinataire {$sirenCorrect} pour confirmer", (string) $societe->siren)
10. ->assertFailed()
11. $this->assertSame(0, app(TenantContext::class)->runAsSociete($societe, fn (): int => CodeConfirmation::query()->where('motif', MotifCode::ExamenSiren->value)->count()))
12. $pendante->expectsQuestion("Nom de l'opérateur{$suffixe}", $nom) ⟵ TestCase::lancerUneProcedureDeLEditeur()
13. ->expectsQuestion("Secret de l'opérateur{$suffixe}", $secret) ⟵ TestCase::lancerUneProcedureDeLEditeur()
14. ->expectsOutputToContain('Courrier parti')
15. ->assertSuccessful()
16. $this->assertSame($sirenCorrect, $courrier->siren)
17. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
18. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_code_d_examen_ne_vaut_que_trente_jours_apres_sa_saisie`

- **Ligne** : 359
- **Sort** : adapter
- **Module** : 19
- **Clé** : à reprendre par le module 19
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-11-02 10:00:00'))` ; `$this->travelTo(self::aParis('2026-12-02 09:59:59'))` ; `$this->travelTo(self::aParis('2026-12-02 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ SirenErroneTest::prouverLaRemiseDuCourrierDExamen() → TestCase::codeDuCourrier()
3. $this->assertThrows(fn () => $this->examiner($magasin->societe, $sirenCorrect, DecisionExamenSiren::RienARegulariser), VerificationRefuseeException::class, ExaminerSirenAction::MESSAGE_SANS_CODE)
4. $this->assertSame(['usurpation', 'erreur'], array_map(fn ($examen): string => $examen->nouvelles_valeurs['decision'], $this->entreesDAudit($magasin->societe, ActionAuditee::SirenExamine)))
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_siren_deja_valide_par_une_autre_societe_est_refuse`

- **Ligne** : 374
- **Sort** : adapter
- **Module** : 19
- **Clé** : à reprendre par le module 19
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-11-02 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ SirenErroneTest::prouverLaRemiseDuCourrierDExamen() → TestCase::codeDuCourrier()
4. $this->assertThrows(fn () => $this->corriger($magasin->societe, $sirenPris, ['LYON' => IdentifiantsInsee::avecSaCle($sirenPris.'0003')]), VerificationRefuseeException::class, CorrigerSirenAction::MESSAGE_SIREN_PRIS)
5. $this->assertNotSame($sirenPris, $magasin->societe->fresh()->siren)
6. $this->assertSame([], $this->entreesDAudit($magasin->societe, ActionAuditee::SirenCorrige))
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_apres_la_correction_le_titulaire_de_l_ancien_siren_ne_reprend_aucun_code_de_la_societe_corrigee`

- **Ligne** : 394
- **Sort** : adapter
- **Module** : 19
- **Clé** : à reprendre par le module 19
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `inscrireUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-11-02 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->vendre($magasin)` ; `$this->saisirLeCodeDuCourrier($titulaire)` ; `app(TenantContext::class)` ; `app(CreerEtablissementAction::class)` ; `->handle($proprietaire, $titulaire->fresh(), ['nom' => 'Lyon', 'code' => 'LYON', 'email' => null, 'nic' => $nic])` ; `->handle($proprietaire, $titulaire->fresh(), ['nom' => 'Lyon', 'code' => null, 'email' => null, 'nic' => $nic])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ SirenErroneTest::prouverLaRemiseDuCourrierDExamen() → TestCase::codeDuCourrier()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. $this->assertThrows(fn () => app(CreerEtablissementAction::class)->handle($proprietaire, $titulaire->fresh(), ['nom' => 'Lyon', 'code' => 'LYON', 'email' => null, 'nic' => $nic]), fn (ValidationException $refus): bool => $refus->errors() === ['code' => [CodeMagasinLibre::MESSAGE_DEJA_UTILISE]],)
5. $this->assertSame('LYON2', $nouveau->code)
6. $this->assertTrue($titulaire->fresh()->estValidee())
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_apres_la_correction_le_titulaire_de_l_ancien_siren_recoit_le_courrier_de_liberation_de_son_etablissement`

- **Ligne** : 427
- **Sort** : adapter
- **Module** : 19
- **Clé** : à reprendre par le module 19
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `inscrireUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-11-02 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->saisirLeCodeDuCourrier($titulaire)` ; `app(TenantContext::class)` ; `app(CreerEtablissementAction::class)` ; `->handle($proprietaire, $titulaire->fresh(), ['nom' => 'Lyon Centre', 'code' => null, 'email' => null, 'nic' => substr($ancienSiret, 9)])` ; `app(EnvoyerCodeDeConfirmationAction::class)` ; `app(SaisirCodeDeConfirmationAction::class)` ; `app(LibererUnSiretSaisiParErreurAction::class)` ; `->handle($societe->fresh(), $ancienSiret, $this->editeur())`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ SirenErroneTest::prouverLaRemiseDuCourrierDExamen() → TestCase::codeDuCourrier()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. $this->assertThrows($creerLeMagasin, fn (ValidationException $refus): bool => $refus->errors() === ['nic' => [SiretsDesMagasins::MESSAGE_SIRET_RESERVE]])
5. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::codeDuCourrier()
6. $this->assertSame([$ancienSiren, $ancienSiret, "ENTREPRISE {$ancienSiren}"], [$courrier->siren, $courrier->siret, $courrier->destinataire['adresse']['denomination']])
7. $this->assertSame($ancienSiret, (string) $creerLeMagasin()->siret)
8. $this->assertSame($sirenCorrect, (string) $societe->fresh()->siren)
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_correction_vers_un_siren_dont_une_societe_revoquee_a_numerote_le_meme_code_est_refusee`

- **Ligne** : 459
- **Sort** : adapter
- **Module** : 19
- **Clé** : à reprendre par le module 19
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-11-02 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->vendre($revoquee)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ SirenErroneTest::revoquer() → TestCase::codeDuCourrier()
3. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
4. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ SirenErroneTest::prouverLaRemiseDuCourrierDExamen() → TestCase::codeDuCourrier()
5. $this->assertThrows(fn () => $this->corriger($magasin->societe, $sirenCorrect, ['LYON' => IdentifiantsInsee::avecSaCle($sirenCorrect.'0002')]), VerificationRefuseeException::class, sprintf(CorrigerSirenAction::MESSAGE_CODE_DEJA_EMIS, 'LYON'))
6. $this->assertNotSame($sirenCorrect, $magasin->societe->fresh()->siren)
7. $this->assertSame([], $this->entreesDAudit($magasin->societe, ActionAuditee::SirenCorrige))
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_correction_est_refusee_quand_une_facture_a_ete_emise_depuis_l_examen`

- **Ligne** : 480
- **Sort** : adapter
- **Module** : 19
- **Clé** : à reprendre par le module 19
- **Données de départ** : préparation : setUp ; fabriques : `Client (professionnel)`, `Produit` ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : `$this->travelTo(self::aParis('2026-11-02 10:00:00'))` ; `$this->travelTo(self::aParis('2026-11-02 10:05:00'))` ; `$this->travelTo(self::aParis('2026-11-02 10:10:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `->set($magasin->fresh())` ; `app(EmettreFactureAction::class)` ; `->handle($responsable, app(CreerFactureAction::class)->handle($responsable, $client, [['produit_id' => Produit::factory()->create(['prix_vente_ttc' =…` ; `app(CreerFactureAction::class)` ; `->handle($responsable, $client, [['produit_id' => Produit::factory()->create(['prix_vente_ttc' => 12, 'taux_tva' => 20, 'suivi_stock' => false])->id,…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ SirenErroneTest::prouverLaRemiseDuCourrierDExamen() → TestCase::codeDuCourrier()
3. $this->assertThrows(fn () => $this->corriger($societe, $sirenCorrect, $sirets), VerificationRefuseeException::class, CorrigerSirenAction::MESSAGE_FACTURES_DEPUIS_L_EXAMEN)
4. $this->assertNotSame($sirenCorrect, $societe->fresh()->siren)
5. $this->assertSame($sirenCorrect, $societe->fresh()->siren)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_facture_emise_dans_la_seconde_de_l_examen_n_est_pas_de_sa_liste_et_attend_un_nouvel_examen`

- **Ligne** : 513
- **Sort** : adapter
- **Module** : 19
- **Clé** : à reprendre par le module 19
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `facturerUnProfessionnel()` ; horloge : `$this->travelTo(self::aParis('2026-11-02 10:00:00'))` ; `$this->travelTo(self::aParis('2026-11-02 09:50:00'))` ; `$this->travelTo(self::aParis('2026-11-02 09:59:59'))` ; `$this->travelTo(self::aParis('2026-11-02 10:00:01'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `->set($magasin->fresh())` ; `app(RegularisationDUneFacture::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ SirenErroneTest::prouverLaRemiseDuCourrierDExamen() → TestCase::codeDuCourrier()
3. $this->assertSame([['dernier' => $avant->numero, 'magasin' => 'LYON', 'nombre' => 1, 'premier' => $avant->numero, 'type' => 'facture']], $examen->nouvelles_valeurs['documents'])
4. $this->assertThrows(fn () => $this->corriger($societe, $sirenCorrect, $sirets), VerificationRefuseeException::class, CorrigerSirenAction::MESSAGE_FACTURES_DEPUIS_L_EXAMEN)
5. $this->assertSame([['dernier' => $dansLaSecondeApres->numero, 'magasin' => 'LYON', 'nombre' => 3, 'premier' => $avant->numero, 'type' => 'facture']], $nouvelExamen->nouvelles_valeurs['documents'])
6. $this->assertSame([true, true, true, false], array_map(fn (Facture $facture): bool => app(RegularisationDUneFacture::class)->estDesignee($facture->fresh()), [$avant, $dansLaSecondeAvant, $dansLaSecondeApres, $apresLaCorrection]))
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_siren_d_un_cabinet_se_corrige_et_remet_a_faire_son_controle_69_20z_et_sa_verification_a_l_ordre`

- **Ligne** : 551
- **Sort** : garder
- **Module** : 19
- **Clé** : à reprendre par le module 19
- **Données de départ** : préparation : setUp ; aides : `ouvrirUnCabinet()`, `lierLeCabinet()`, `ouvrirUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-11-02 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->lierLeCabinet($cabinet, $this->ouvrirUneSociete(['nom' => 'Cliente']))` ; `app(RepertoireSirene::class)`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (24) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
4. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ SirenErroneTest::prouverLaRemiseDuCourrierDExamen() → TestCase::codeDuCourrier()
5. ->expectsQuestion('Nom de l\'opérateur (premier)', $premier) ⟵ SirenErroneTest::corrigerParLaCommande()
6. ->expectsQuestion('Secret de l\'opérateur (premier)', $secrets[$premier]) ⟵ SirenErroneTest::corrigerParLaCommande()
7. ->expectsQuestion('Nom de l\'opérateur (second)', $second) ⟵ SirenErroneTest::corrigerParLaCommande()
8. ->expectsQuestion('Secret de l\'opérateur (second)', $secrets[$second]) ⟵ SirenErroneTest::corrigerParLaCommande()
9. ->expectsOutputToContain('Cabinet d\'expertise comptable : son code d\'activité et son inscription à l\'Ordre se vérifieront de nouveau sous ce SIREN ; d\'ici là, il garde ses liens mais n\'ouvre aucun client.')
10. ->expectsOutputToContain("SIREN corrigé : {$sirenCorrect} ; les documents émis gardent l'ancien.")
11. ->assertSuccessful()
12. $this->assertSame([$sirenCorrect, IdentifiantsInsee::numeroTvaPropose($sirenCorrect)], [$corrige->siren, $corrige->numero_tva])
13. $this->assertSame(['69.20Z', 'NAFRev2', true], [$verification->code_activite, $verification->nomenclature_activite, $verification->aSonActiviteControlee()])
14. $this->assertSame([null, null, null, null], [$verification->ordre_verifie_le, $verification->ordre_voie, $verification->ordre_demande_le, $verification->ordre_refuse_le])
15. $this->assertFalse($corrige->estUnCabinetVerifie())
16. $this->assertSame(EtatDuLien::Actif, $lien->fresh()->etat)
17. $this->assertCount(1, $this->entreesDAudit($cabinet, ActionAuditee::OrdreVerifie))
18. $this->assertSame(['editeur', ['code_activite' => '69.20Z', 'nomenclature' => 'NAFRev2', 'resultat' => 'concluant']], [$activite->origine, $activite->nouvelles_valeurs])
19. $this->assertSame(['editeur', ['motif' => CorrigerSirenAction::MOTIF_ORDRE_A_REFAIRE]], [$aRefaire->origine, $aRefaire->nouvelles_valeurs])
20. $this->assertCount(1, $this->entreesDAudit($cabinet, ActionAuditee::SirenCorrige))
21. $this->assertSame(1, User::query() ->where('societe_id', $societe->id) ->where('role_societe', RoleSociete::Proprietaire->value) ->where('statut', StatutCompte::Actif->value) ->count()) ⟵ TestCase::assertUnSeulProprietaireActif()
22. $this->assertUnSeulProprietaireActif($cabinet)
23. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
24. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
