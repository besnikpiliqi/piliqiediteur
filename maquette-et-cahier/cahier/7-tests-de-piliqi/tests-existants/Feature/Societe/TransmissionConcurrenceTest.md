# `tests/Feature/Societe/TransmissionConcurrenceTest.php`

- **Sort du fichier** : adapter
- **Module** : 1 (4)
- **Objet** : Société, établissements, équipe, comptes et journal d'audit.
- **Tests** : 4 ; **assertions** (développées dans les aides) : 47 ; sorts : adapter 1, garder 3

## `test_accepter_et_annuler_une_transmission_en_meme_temps_ne_donne_qu_un_resultat`

- **Ligne** : 57
- **Sort** : garder
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/TransmettreLaProprieteTest` · `test_transmission_par_un_lien_de_24_heures`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(AnnulerLaTransmissionDeLaProprieteAction::class)` ; `->handle(User::query()->findOrFail($proprietaireId), User::query()->findOrFail($administrateurId))` ; `app(AccepterLaTransmissionDeLaProprieteAction::class)` ; `->handle(User::query()->findOrFail($administrateurId), $jeton, self::MOT_DE_PASSE_CHOISI)` ; `->handle(User::query()->findOrFail($autreAdministrateurId), $autreJeton, self::MOT_DE_PASSE_CHOISI)` ; `->handle(User::query()->findOrFail($autreProprietaireId), User::query()->findOrFail($autreAdministrateurId))`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (18) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TransmissionConcurrenceTest::transmissionDemandee() → TestCase::ouvrirUneSociete()
2. $this->fail("Au bout de {$limite} s, l'autre processus tourne sans attendre de verrou que tient le test : l'opération concurrente ne passerait pas après celle du test.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TransmissionConcurrenceTest::concurrencerDesQueLaDemandeEstVerrouillee() → TestCase::attendreQueLeProcessusAttendeUnVerrou()
3. $this->assertStringContainsString(DemanderLaTransmissionDeLaProprieteAction::MESSAGE_PROPRIETAIRE_SEUL, $this->attendreLEchec($annulation))
4. $this->assertInstanceOf(InvokedProcess::class, $concurrente) ⟵ TransmissionConcurrenceTest::attendreLEchec()
5. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TransmissionConcurrenceTest::attendreLEchec() → TestCase::attendreLeProcessusConcurrent()
6. $this->assertFalse($resultat->successful(), 'L\'opération concurrente aurait dû être refusée.') ⟵ TransmissionConcurrenceTest::attendreLEchec()
7. $this->assertSame([RoleSociete::Proprietaire, RoleSociete::Administrateur], [User::query()->findOrFail($administrateurId)->role_societe, User::query()->findOrFail($proprietaireId)->role_societe])
8. $this->assertSame([true, null], [$demande->acceptee_le !== null, $demande->annulee_le])
9. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TransmissionConcurrenceTest::transmissionDemandee() → TestCase::ouvrirUneSociete()
10. $this->fail("Au bout de {$limite} s, l'autre processus tourne sans attendre de verrou que tient le test : l'opération concurrente ne passerait pas après celle du test.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TransmissionConcurrenceTest::concurrencerDesQueLaDemandeEstVerrouillee() → TestCase::attendreQueLeProcessusAttendeUnVerrou()
11. $this->assertStringContainsString(AccepterLaTransmissionDeLaProprieteAction::MESSAGE_LIEN, $this->attendreLEchec($acceptation))
12. $this->assertInstanceOf(InvokedProcess::class, $concurrente) ⟵ TransmissionConcurrenceTest::attendreLEchec()
13. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TransmissionConcurrenceTest::attendreLEchec() → TestCase::attendreLeProcessusConcurrent()
14. $this->assertFalse($resultat->successful(), 'L\'opération concurrente aurait dû être refusée.') ⟵ TransmissionConcurrenceTest::attendreLEchec()
15. $this->assertSame([RoleSociete::Administrateur, RoleSociete::Proprietaire], [User::query()->findOrFail($autreAdministrateurId)->role_societe, User::query()->findOrFail($autreProprietaireId)->role_societe])
16. $this->assertSame([null, true], [$autreDemande->acceptee_le, $autreDemande->annulee_le !== null])
17. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
18. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_deux_acceptations_simultanees_du_meme_lien_ne_transmettent_qu_une_fois`

- **Ligne** : 92
- **Sort** : garder
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/TransmettreLaProprieteTest` · `test_transmission_par_un_lien_de_24_heures`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(AccepterLaTransmissionDeLaProprieteAction::class)` ; `->handle(User::query()->findOrFail($administrateurId), $jeton, self::MOT_DE_PASSE_CHOISI)`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TransmissionConcurrenceTest::transmissionDemandee() → TestCase::ouvrirUneSociete()
2. $this->fail("Au bout de {$limite} s, l'autre processus tourne sans attendre de verrou que tient le test : l'opération concurrente ne passerait pas après celle du test.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::concurrencerDesQueLeRegistreEstVerrouille() → TestCase::attendreQueLeProcessusAttendeUnVerrou()
3. $this->assertStringContainsString(AccepterLaTransmissionDeLaProprieteAction::MESSAGE_LIEN, $this->attendreLEchec($concurrente))
4. $this->assertInstanceOf(InvokedProcess::class, $concurrente) ⟵ TransmissionConcurrenceTest::attendreLEchec()
5. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TransmissionConcurrenceTest::attendreLEchec() → TestCase::attendreLeProcessusConcurrent()
6. $this->assertFalse($resultat->successful(), 'L\'opération concurrente aurait dû être refusée.') ⟵ TransmissionConcurrenceTest::attendreLEchec()
7. $this->assertSame([RoleSociete::Proprietaire, RoleSociete::Administrateur], [User::query()->findOrFail($administrateurId)->role_societe, User::query()->findOrFail($proprietaireId)->role_societe])
8. $this->assertSame(1, User::query()->where('societe_id', User::query()->findOrFail($administrateurId)->societe_id)->where('role_societe', RoleSociete::Proprietaire->value)->count())
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_acces_redonne_pendant_l_acceptation_d_une_transmission_la_fait_refuser`

- **Ligne** : 115
- **Sort** : garder
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/TransmettreLaProprieteTest` · `test_transmission_par_un_lien_de_24_heures`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(AccepterLaTransmissionDeLaProprieteAction::class)` ; `->handle(User::query()->findOrFail($administrateurId), $jeton, self::MOT_DE_PASSE_CHOISI)` ; `app(RedonnerLAccesAction::class)` ; `->handle(User::query()->findOrFail($proprietaireId), User::query()->findOrFail($administrateurId), false, null, (string) Str::uuid())`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TransmissionConcurrenceTest::transmissionDemandee() → TestCase::ouvrirUneSociete()
2. $this->fail("Au bout de {$limite} s, l'autre processus tourne sans attendre de verrou que tient le test : l'opération concurrente ne passerait pas après celle du test.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::attendreQueLeProcessusAttendeUnVerrou()
3. $this->assertStringContainsString(DemanderLaTransmissionDeLaProprieteAction::MESSAGE_MOT_DE_PASSE, $this->attendreLEchec($acceptation))
4. $this->assertInstanceOf(InvokedProcess::class, $concurrente) ⟵ TransmissionConcurrenceTest::attendreLEchec()
5. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TransmissionConcurrenceTest::attendreLEchec() → TestCase::attendreLeProcessusConcurrent()
6. $this->assertFalse($resultat->successful(), 'L\'opération concurrente aurait dû être refusée.') ⟵ TransmissionConcurrenceTest::attendreLEchec()
7. $this->assertSame([RoleSociete::Administrateur, RoleSociete::Proprietaire], [User::query()->findOrFail($administrateurId)->role_societe, User::query()->findOrFail($proprietaireId)->role_societe])
8. $this->assertNull(TransmissionPropriete::withoutGlobalScopes()->where('destinataire_id', $administrateurId)->sole()->acceptee_le)
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_transmission_acceptee_pendant_la_cloture_de_l_inscription_ne_garde_aucune_adresse_de_connexion`

- **Ligne** : 146
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/TransmettreLaProprieteTest` · `test_transmission_par_un_lien_de_24_heures`
- **Données de départ** : aides : `inscrireUneSociete()`, `administrateurPretAReprendre()`, `creerLeMagasinDuSiege()` ; horloge : `$this->travelTo(self::aParis('2026-10-05 10:00:00'))` ; `$this->travelTo(self::aParis('2026-11-04 09:00:00'))` ; `$this->travelTo(self::aParis('2026-11-04 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->creerLeMagasinDuSiege($societe)` ; `$this->demanderLaTransmission($societe->proprietaire()->sole(), $administrateur, self::MOT_DE_PASSE_CHOISI)` ; `app(TenantContext::class)` ; `app(CloreLInscriptionAction::class)` ; `app(AccepterLaTransmissionDeLaProprieteAction::class)` ; `->handle($administrateur->refresh(), $jeton, self::MOT_DE_PASSE_CHOISI)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (9) :

~~~~~
1. $this->fail("Au bout de {$limite} s, l'autre processus tourne sans attendre de verrou que tient le test : l'opération concurrente ne passerait pas après celle du test.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::attendreQueLeProcessusAttendeUnVerrou()
2. $this->assertInstanceOf(InvokedProcess::class, $cloture)
3. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::attendreLeProcessusConcurrent()
4. $this->assertTrue($resultat->successful(), $resultat->errorOutput())
5. $this->assertTrue(Societe::query()->findOrFail($societeId)->estClose())
6. $this->assertSame([RoleSociete::Proprietaire, null, null], [$nouveau->role_societe, $nouveau->email, $nouveau->email_verified_at])
7. $this->assertNull(FournisseurDesComptes::proprietaireDeLAdresse('repreneur@example.test'))
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
