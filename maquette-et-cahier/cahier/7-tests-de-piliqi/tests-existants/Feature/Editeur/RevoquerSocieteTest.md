# `tests/Feature/Editeur/RevoquerSocieteTest.php`

- **Sort du fichier** : adapter
- **Module** : 19 (19)
- **Objet** : Procédures de l'éditeur.
- **Tests** : 19 ; **assertions** (développées dans les aides) : 235 ; sorts : adapter 11, garder 8

## `test_la_revocation_exige_le_code_du_courrier_saisi_une_societe_validee_et_deux_operateurs`

- **Ligne** : 109
- **Sort** : adapter
- **Module** : 19
- **Clé** : à reprendre par le module 19
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `inscrireUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-11-02 10:00:00'))` ; comptes : ceux des aides, ou aucun ; constantes lues : `JUSTIFICATION`, `PIECE`.
- **Geste** : `app(RevoquerSocieteAction::class)` ; `->handle($societe, $this->editeur())` ; `->handle($enAttente, $this->editeur())` ; `->handle($societe, new InterventionDeLEditeur(self::JUSTIFICATION, self::PIECE, ['alice']))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (21) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => app(RevoquerSocieteAction::class)->handle($societe, $this->editeur()), VerificationRefuseeException::class, RevoquerSocieteAction::MESSAGE_SANS_CODE)
3. $this->assertThrows(fn () => app(RevoquerSocieteAction::class)->handle($enAttente, $this->editeur()), VerificationRefuseeException::class, RevoquerSocieteAction::MESSAGE_PAS_VALIDEE)
4. $this->assertSame($avant, $this->ecritures())
5. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ RevoquerSocieteTest::prouverLaRemiseDuCourrierDeRevocation() → TestCase::codeDuCourrier()
6. $this->assertThrows(fn () => app(RevoquerSocieteAction::class)->handle($societe, new InterventionDeLEditeur(self::JUSTIFICATION, self::PIECE, ['alice'])), VerificationRefuseeException::class, RevoquerSocieteAction::MESSAGE_DEUX_OPERATEURS)
7. ->expectsQuestion('Nom de l\'opérateur (premier)', $premier) ⟵ RevoquerSocieteTest::revoquerParLaCommande()
8. ->expectsQuestion('Secret de l\'opérateur (premier)', $secrets[$premier]) ⟵ RevoquerSocieteTest::revoquerParLaCommande()
9. $commande->expectsQuestion('Nom de l\'opérateur (second)', $second) ⟵ RevoquerSocieteTest::revoquerParLaCommande()
10. ->expectsQuestion('Secret de l\'opérateur (second)', $secrets[$second]) ⟵ RevoquerSocieteTest::revoquerParLaCommande()
11. ->expectsOutputToContain('Cette procédure exige deux opérateurs distincts : rien n\'est fait.')
12. ->assertFailed()
13. ->expectsQuestion('Nom de l\'opérateur (premier)', $premier) ⟵ RevoquerSocieteTest::revoquerParLaCommande()
14. ->expectsQuestion('Secret de l\'opérateur (premier)', $secrets[$premier]) ⟵ RevoquerSocieteTest::revoquerParLaCommande()
15. $commande->expectsQuestion('Nom de l\'opérateur (second)', $second) ⟵ RevoquerSocieteTest::revoquerParLaCommande()
16. ->expectsQuestion('Secret de l\'opérateur (second)', $secrets[$second]) ⟵ RevoquerSocieteTest::revoquerParLaCommande()
17. ->assertFailed()
18. $this->assertSame($avant, $this->ecritures())
19. $this->assertSame(StatutSociete::Active, $societe->fresh()->statut)
20. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
21. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_revocation_libere_le_siren_et_les_siret_sans_toucher_aux_documents`

- **Ligne** : 140
- **Sort** : adapter
- **Module** : 19
- **Clé** : à reprendre par le module 19
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-11-02 10:00:00'))` ; comptes : ceux des aides, ou aucun ; constantes lues : `JUSTIFICATION`.
- **Geste** : `$this->vendre($magasin)` ; `app(TenantContext::class)` ; `app(VerificateurIntegrite::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (23) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ RevoquerSocieteTest::prouverLaRemiseDuCourrierDeRevocation() → TestCase::codeDuCourrier()
3. ->expectsQuestion('Nom de l\'opérateur (premier)', $premier) ⟵ RevoquerSocieteTest::revoquerParLaCommande()
4. ->expectsQuestion('Secret de l\'opérateur (premier)', $secrets[$premier]) ⟵ RevoquerSocieteTest::revoquerParLaCommande()
5. $commande->expectsQuestion('Nom de l\'opérateur (second)', $second) ⟵ RevoquerSocieteTest::revoquerParLaCommande()
6. ->expectsQuestion('Secret de l\'opérateur (second)', $secrets[$second]) ⟵ RevoquerSocieteTest::revoquerParLaCommande()
7. ->expectsOutputToContain("Société révoquée : son SIREN est libéré, ainsi que les SIRET {$magasin->siret}.")
8. ->assertSuccessful()
9. $this->assertSame(StatutSociete::Revoquee, $revoquee->statut)
10. $this->assertFalse(Societe::sirenPris((string) $societe->siren))
11. $this->assertFalse(SiretsDesMagasins::estReserve((string) $magasin->siret))
12. $this->assertSame($signatures, array_intersect_key($this->signatures($magasin), $signatures))
13. $this->assertSame([$ticket->numero, '12.00'], [$ticket->fresh()->numero, $ticket->fresh()->total_ttc])
14. $this->assertTrue(app(TenantContext::class)->runAs($magasin->fresh(), fn (): bool => app(VerificateurIntegrite::class)->verifier($magasin->fresh())->estConforme()))
15. $this->assertSame(1, ClotureCaisse::query()->count())
16. $this->assertSame(MotifFermeture::RevocationSociete, $periode->motif_fin)
17. $this->assertContains(['parametre' => 'statut_societe', 'ancienne_valeur' => 'active', 'nouvelle_valeur' => 'revoquee'], $this->parametresJournalises($magasin))
18. $this->assertSame(['editeur', self::JUSTIFICATION, ['alice', 'bruno']], [$entree->origine, $entree->justification, $entree->operateur['operateurs']])
19. $this->assertSame(['sirets_liberes' => [$magasin->siret], 'statut' => 'revoquee'], $entree->nouvelles_valeurs)
20. $this->assertSame(1, User::query()->where('societe_id', $societe->id)->where('role_societe', RoleSociete::Proprietaire->value)->where('statut', StatutCompte::Actif->value)->count())
21. $this->assertContains('Votre société est révoquée', $this->proprietaireDe($magasin)->notifications()->get()->pluck('data.title')->all())
22. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
23. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_magasin_cree_pendant_la_revocation_est_revoque_avec_les_autres`

- **Ligne** : 179
- **Sort** : adapter
- **Module** : 19
- **Clé** : à reprendre par le module 19
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-11-02 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerEtablissementAction::class)` ; `->handle($proprietaire, $societe, ['nom' => 'Ouvert pendant la révocation', 'code' => null, 'email' => null, 'nic' => MagasinFactory::nicLibre($socie…` ; `app(RevoquerSocieteAction::class)` ; `->handle($societe->fresh(), $this->editeur())` ; `app(TenantContext::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ RevoquerSocieteTest::prouverLaRemiseDuCourrierDeRevocation() → TestCase::codeDuCourrier()
3. $this->assertInstanceOf(Magasin::class, $nouveau)
4. $this->assertEqualsCanonicalizing([(string) $magasin->siret, (string) $nouveau->siret], $revocation['sirets'])
5. $this->assertSame(StatutSociete::Revoquee, $societe->fresh()->statut)
6. $this->assertFalse(SiretsDesMagasins::estReserve((string) $revoque->siret), $revoque->nom)
7. $this->assertSame(MotifFermeture::RevocationSociete, $periode->motif_fin, $revoque->nom)
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_comptes_de_la_societe_revoquee_consultent_mais_ne_modifient_plus_rien`

- **Ligne** : 213
- **Sort** : adapter
- **Module** : 19
- **Clé** : à reprendre par le module 19
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-11-02 10:00:00'))` ; comptes : `$this->actingAs($proprietaire)`.
- **Geste** : `$this->vendre($magasin->fresh())` ; `app(ModifierIdentiteSocieteAction::class)` ; `->handle($proprietaire, $societe->fresh(), ['raison_sociale' => 'Nouveau nom'])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ RevoquerSocieteTest::revoquer() → RevoquerSocieteTest::prouverLaRemiseDuCourrierDeRevocation() → TestCase::codeDuCourrier()
3. ->assertOk()
4. $this->assertThrows(fn () => $this->vendre($magasin->fresh()), VenteNonAutoriseeException::class, 'Ce magasin est en lecture seule, votre société étant révoquée')
5. $this->assertThrows(fn () => app(ModifierIdentiteSocieteAction::class)->handle($proprietaire, $societe->fresh(), ['raison_sociale' => 'Nouveau nom']), LogicException::class, ModifierIdentiteSocieteAction::MESSAGE_SANS_AUTORISATION)
6. $this->assertFalse(Gate::forUser($proprietaire)->allows('create', User::class))
7. $this->assertTrue(Gate::forUser($proprietaire)->allows('viewAny', EntreeAudit::class))
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_vrai_titulaire_s_inscrit_apres_la_revocation_sans_reprendre_un_code_de_l_usurpatrice`

- **Ligne** : 235
- **Sort** : adapter
- **Module** : 19
- **Clé** : à reprendre par le module 19
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `inscrireUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-11-02 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->vendre($magasin)` ; `$this->saisirLeCodeDuCourrier($titulaire)` ; `app(TenantContext::class)` ; `app(CreerEtablissementAction::class)` ; `->handle($proprietaire, $titulaire->fresh(), ['nom' => 'Lyon Centre', 'code' => null, 'email' => null, 'nic' => substr((string) $magasin->siret, 9)])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ RevoquerSocieteTest::revoquer() → RevoquerSocieteTest::prouverLaRemiseDuCourrierDeRevocation() → TestCase::codeDuCourrier()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. $this->assertTrue($titulaire->fresh()->estValidee())
5. $this->assertSame((string) $magasin->siret, (string) $nouveau->siret)
6. $this->assertNotSame('LYON', $nouveau->code)
7. $this->assertTrue(SiretsDesMagasins::estReserve((string) $magasin->siret))
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_revocation_fixe_la_fin_de_la_conservation_des_donnees_de_verification_et_les_efface_cinq_ans_apres`

- **Ligne** : 260
- **Sort** : garder
- **Module** : 19
- **Clé** : à reprendre par le module 19
- **Données de départ** : préparation : setUp ; aides : `inscrireUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-11-02 10:00:00'))` ; `$this->travelTo(self::aParis('2019-03-04 10:00:00'))` ; `$this->travelTo(self::aParis('2024-03-05 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->saisirLeCodeDuCourrier($societe)` ; `app(RevoquerSocieteAction::class)` ; `->handle($societe->fresh(), $this->editeur())` ; `app(TenantContext::class)` ; `$this->artisan('app:purger-verifications')` ; `$this->artisan('app:purger-journal-audit')` ; `app(VerificateurJournalAudit::class)` ; `DB::table('societes')`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (18) :

~~~~~
1. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ RevoquerSocieteTest::prouverLaRemiseDuCourrierDeRevocation() → TestCase::codeDuCourrier()
3. $this->assertSame($enUtc($attendu), $obtenu === null ? null : $enUtc($obtenu), $message) ⟵ TestCase::assertMemeInstant()
4. $this->assertMemeInstant(self::aParis('2024-03-04 10:00:00'), $revoquee->verification_conservee_jusqu_au)
5. $this->assertNotSame(0, CodeConfirmation::query()->count())
6. $this->assertSame(0, CodeConfirmation::query()->whereNull('conserver_jusqu_au')->count())
7. $this->assertNotSame(0, VerificationSociete::query()->count())
8. $this->assertNotSame(0, $operations)
9. ->assertSuccessful()
10. ->assertSuccessful()
11. $this->assertSame(0, CodeConfirmation::query()->count())
12. $this->assertSame(0, VerificationSociete::query()->count())
13. $this->assertSame(0, EntreeAudit::query()->where('categorie', CategorieAudit::Verification->value)->count())
14. $this->assertSame($operations, EntreeAudit::query()->where('categorie', CategorieAudit::Operations->value)->count())
15. $this->assertSame([], app(VerificateurJournalAudit::class)->verifier($revoquee))
16. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('societes')->where('id', $revoquee->id)->update(['verification_conservee_jusqu_au' => self::enUtc('2020-01-01 00:00:00')->format('Y-m-d H:i:s')])), QueryException::class, 'societes.verification_conservee_jusqu_au : valeur figée, changement refusé')
17. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
18. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_sans_fin_de_la_relation_les_donnees_de_verification_ne_s_effacent_pas`

- **Ligne** : 297
- **Sort** : garder
- **Module** : 19
- **Clé** : à reprendre par le module 19
- **Données de départ** : préparation : setUp ; aides : `inscrireUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-11-02 10:00:00'))` ; `$this->travelTo(self::aParis('2014-03-04 10:00:00'))` ; `$this->travelTo(self::aParis('2025-03-05 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->saisirLeCodeDuCourrier($societe)` ; `$this->artisan('app:purger-verifications')` ; `$this->artisan('app:purger-journal-audit')` ; `app(TenantContext::class)` ; `DB::table('verifications_societe')`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (8) :

~~~~~
1. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
2. ->assertSuccessful()
3. ->assertSuccessful()
4. $this->assertNotSame(0, VerificationSociete::query()->count())
5. $this->assertNotSame(0, EntreeAudit::query()->where('categorie', CategorieAudit::Verification->value)->count())
6. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('verifications_societe')->where('societe_id', $societe->id)->delete()), QueryException::class, 'verifications_societe : suppression refusée avant expiration')
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_revocation_annule_la_transmission_de_la_propriete_en_attente`

- **Ligne** : 319
- **Sort** : adapter
- **Module** : 19
- **Clé** : à reprendre par le module 19
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `administrateurPretAReprendre()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-11-02 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->demanderLaTransmission($this->proprietaireDe($magasin), $administrateur)` ; `app(TenantContext::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ RevoquerSocieteTest::revoquer() → RevoquerSocieteTest::prouverLaRemiseDuCourrierDeRevocation() → TestCase::codeDuCourrier()
3. $this->assertNotNull(app(TenantContext::class)->runAsSociete($societe->fresh(), fn () => TransmissionPropriete::query()->where('destinataire_id', $administrateur->id)->sole()->annulee_le))
4. $this->assertSame(['editeur', ['destinataire' => ['id' => $administrateur->id, 'nom' => $administrateur->name]]], [$annulation->origine, $annulation->nouvelles_valeurs])
5. $this->assertContains('Transmission de la propriété annulée', $administrateur->notifications()->get()->pluck('data.title')->all())
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_revocation_d_un_cabinet_met_fin_a_tous_ses_liens_et_previent_clients_et_cabinet`

- **Ligne** : 340
- **Sort** : adapter
- **Module** : 19
- **Clé** : à reprendre par le module 19
- **Données de départ** : préparation : setUp ; aides : `ouvrirUnCabinet()`, `ouvrirUneSociete()`, `lierLeCabinet()`, `proprietaireDe()`, `proprietaireDuCabinet()` ; horloge : `$this->travelTo(self::aParis('2026-11-02 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->lierLeCabinet($cabinet, $premier)` ; `$this->lierLeCabinet($cabinet, $second)` ; `app(TenantContext::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (12) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
4. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
5. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ RevoquerSocieteTest::revoquer() → RevoquerSocieteTest::prouverLaRemiseDuCourrierDeRevocation() → TestCase::codeDuCourrier()
6. $this->assertSame([EtatDuLien::Termine, MotifDeFinDuLien::SocieteRevoquee], [$lien->fresh()->etat, $lien->fresh()->motif_fin])
7. $this->assertFalse($cabinet->fresh()->estUnCabinetVerifie())
8. $this->assertContains('Lien avec votre cabinet terminé', $this->proprietaireDe($magasin)->notifications()->get()->pluck('data.title')->all())
9. $this->assertContains('Votre société est révoquée', $this->proprietaireDuCabinet($cabinet)->notifications()->get()->pluck('data.title')->all())
10. $this->assertSame(['societe_revoquee', 'editeur'], [$fin->nouvelles_valeurs['motif'], $fin->origine])
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_revocation_d_un_cabinet_retire_ses_demandes_et_ses_invitations_ouvertes`

- **Ligne** : 368
- **Sort** : garder
- **Module** : 19
- **Clé** : à reprendre par le module 19
- **Données de départ** : préparation : setUp ; aides : `ouvrirUnCabinet()`, `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-11-02 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `app(DesignerUnCabinetAction::class)` ; `->handle($this->proprietaireDe($designant), $designant->societe, $cabinet)` ; `$this->demanderLeRattachement($cabinet, $rattachee->societe, 'proprietaire@rattachee.test')` ; `$this->inviterUneEntreprise($cabinet, SocieteFactory::sirenFictif(), 'futur@client.test')`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (12) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
4. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
5. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ RevoquerSocieteTest::revoquer() → RevoquerSocieteTest::prouverLaRemiseDuCourrierDeRevocation() → TestCase::codeDuCourrier()
6. $this->assertSame([EtatDuLien::Retire, EtatDuLien::Retire], $demandes->pluck('etat')->all())
7. $this->assertSame([null, null], $demandes->pluck('jeton_hache')->all())
8. $this->assertSame([EtatInvitation::Retiree], InvitationCabinet::query()->withoutGlobalScopes()->where('societe_id', $cabinet->id)->pluck('etat')->all())
9. $this->assertSame(EtatDuLien::Retire, $designation->fresh()->etat)
10. $this->assertContains('Demande de lien retirée', $this->proprietaireDe($designant)->notifications()->get()->pluck('data.title')->all())
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_revocation_d_un_client_met_fin_a_son_lien_et_previent_le_cabinet`

- **Ligne** : 394
- **Sort** : adapter
- **Module** : 19
- **Clé** : à reprendre par le module 19
- **Données de départ** : préparation : setUp ; aides : `ouvrirUnCabinet()`, `ouvrirUneSociete()`, `lierLeCabinet()`, `proprietaireDuCabinet()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-11-02 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->lierLeCabinet($cabinet, $magasin)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (10) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
4. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ RevoquerSocieteTest::revoquer() → RevoquerSocieteTest::prouverLaRemiseDuCourrierDeRevocation() → TestCase::codeDuCourrier()
5. $this->assertSame([EtatDuLien::Termine, MotifDeFinDuLien::SocieteRevoquee], [$lien->fresh()->etat, $lien->fresh()->motif_fin])
6. $this->assertContains('Lien terminé', $this->proprietaireDuCabinet($cabinet)->notifications()->get()->pluck('data.title')->all())
7. $this->assertNotContains('Lien avec votre cabinet terminé', $this->proprietaireDe($magasin)->notifications()->get()->pluck('data.title')->all())
8. $this->assertNull(collect($this->modificationsDesDroits($magasin))->where('membre.id', $this->proprietaireDuCabinet($cabinet)->id)->last()['apres'])
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_messagerie_en_panne_n_arrete_pas_la_revocation_d_un_cabinet`

- **Ligne** : 417
- **Sort** : garder
- **Module** : 19
- **Clé** : à reprendre par le module 19
- **Données de départ** : préparation : setUp ; aides : `ouvrirUnCabinet()`, `ouvrirUneSociete()`, `lierLeCabinet()`, `mettreLaMessagerieEnPanne()`, `proprietaireDuCabinet()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-11-02 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->lierLeCabinet($cabinet, $premier)` ; `$this->lierLeCabinet($cabinet, $second)` ; `$this->demanderLeRattachement($cabinet, $rattachee->societe, 'proprietaire@rattachee.test')` ; `$this->inviterUneEntreprise($cabinet, SocieteFactory::sirenFictif(), 'futur@client.test')` ; `app(RevoquerSocieteAction::class)` ; `->handle($cabinet->fresh(), $this->editeur())`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (16) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
4. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
5. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
6. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ RevoquerSocieteTest::prouverLaRemiseDuCourrierDeRevocation() → TestCase::codeDuCourrier()
7. $this->assertSame(['sirets' => [], 'reprise' => false, 'en_echec' => 0], $revocation)
8. $this->assertSame([EtatDuLien::Termine, MotifDeFinDuLien::SocieteRevoquee], [$lien->fresh()->etat, $lien->fresh()->motif_fin])
9. $this->assertSame([EtatDuLien::Retire], LienCabinet::query()->withoutGlobalScopes()->where('societe_id', $rattachee->societe_id)->pluck('etat')->all())
10. $this->assertSame([EtatInvitation::Retiree], InvitationCabinet::query()->withoutGlobalScopes()->where('societe_id', $cabinet->id)->pluck('etat')->all())
11. $this->assertNull(collect($this->modificationsDesDroits($second))->where('membre.id', $this->proprietaireDuCabinet($cabinet)->id)->last()['apres'])
12. $this->assertContains('Lien avec votre cabinet terminé', $this->proprietaireDe($second)->notifications()->get()->pluck('data.title')->all())
13. $this->assertContains('Votre société est révoquée', $this->proprietaireDuCabinet($cabinet)->notifications()->get()->pluck('data.title')->all())
14. Log::shouldHaveReceived('critical')->withArgs(fn (string $message): bool => str_starts_with($message, 'L\'e-mail de la notification '))->atLeast()->once()
15. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
16. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_messagerie_en_panne_n_arrete_pas_les_suites_de_la_revocation_d_un_client`

- **Ligne** : 451
- **Sort** : adapter
- **Module** : 19
- **Clé** : à reprendre par le module 19
- **Données de départ** : préparation : setUp ; aides : `ouvrirUnCabinet()`, `ouvrirUneSociete()`, `lierLeCabinet()`, `mettreLaMessagerieEnPanne()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-11-02 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->lierLeCabinet($cabinet, $magasin)` ; `$this->vendre($magasin)` ; `app(RevoquerSocieteAction::class)` ; `->handle($magasin->societe->fresh(), $this->editeur())` ; `app(TenantContext::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (10) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
4. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ RevoquerSocieteTest::prouverLaRemiseDuCourrierDeRevocation() → TestCase::codeDuCourrier()
5. $this->assertSame(EtatDuLien::Termine, $lien->fresh()->etat)
6. $this->assertSame(1, app(TenantContext::class)->runAs($magasin->fresh(), fn (): int => ClotureCaissePersonnelle::query()->count()))
7. $this->assertContains('Votre société est révoquée', $this->proprietaireDe($magasin)->notifications()->get()->pluck('data.title')->all())
8. Log::shouldHaveReceived('critical')->withArgs(fn (string $message): bool => str_starts_with($message, 'L\'e-mail de la notification '))->atLeast()->once()
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_revocation_d_un_cabinet_interrompue_se_termine_quand_on_la_relance`

- **Ligne** : 477
- **Sort** : garder
- **Module** : 19
- **Clé** : à reprendre par le module 19
- **Données de départ** : préparation : setUp ; aides : `ouvrirUnCabinet()`, `lierLeCabinet()`, `ouvrirUneSociete()`, `proprietaireDuCabinet()` ; horloge : `$this->travelTo(self::aParis('2026-11-02 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->lierLeCabinet($cabinet, $this->ouvrirUneSociete(['nom' => 'Première cliente']))` ; `$this->lierLeCabinet($cabinet, $this->ouvrirUneSociete(['nom' => 'Seconde cliente']))`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (29) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
4. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
5. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ RevoquerSocieteTest::prouverLaRemiseDuCourrierDeRevocation() → TestCase::codeDuCourrier()
6. ->expectsQuestion('Nom de l\'opérateur (premier)', $premier) ⟵ RevoquerSocieteTest::revoquerParLaCommande()
7. ->expectsQuestion('Secret de l\'opérateur (premier)', $secrets[$premier]) ⟵ RevoquerSocieteTest::revoquerParLaCommande()
8. $commande->expectsQuestion('Nom de l\'opérateur (second)', $second) ⟵ RevoquerSocieteTest::revoquerParLaCommande()
9. ->expectsQuestion('Secret de l\'opérateur (second)', $secrets[$second]) ⟵ RevoquerSocieteTest::revoquerParLaCommande()
10. ->expectsOutputToContain('Société révoquée, mais 1 lien(s), demande(s) ou invitation(s) de ce cabinet n\'ont pas pu prendre fin')
11. ->assertFailed()
12. $this->assertSame([StatutSociete::Revoquee, EtatDuLien::Actif, EtatDuLien::Termine], [$cabinet->fresh()->statut, $premier->fresh()->etat, $second->fresh()->etat])
13. ->expectsQuestion('Nom de l\'opérateur (premier)', $premier) ⟵ RevoquerSocieteTest::revoquerParLaCommande()
14. ->expectsQuestion('Secret de l\'opérateur (premier)', $secrets[$premier]) ⟵ RevoquerSocieteTest::revoquerParLaCommande()
15. $commande->expectsQuestion('Nom de l\'opérateur (second)', $second) ⟵ RevoquerSocieteTest::revoquerParLaCommande()
16. ->expectsQuestion('Secret de l\'opérateur (second)', $secrets[$second]) ⟵ RevoquerSocieteTest::revoquerParLaCommande()
17. ->expectsOutputToContain('Révocation terminée : les liens, demandes et invitations qui restaient à ce cabinet ont pris fin.')
18. ->assertSuccessful()
19. $this->assertSame([EtatDuLien::Termine, MotifDeFinDuLien::SocieteRevoquee], [$premier->fresh()->etat, $premier->fresh()->motif_fin])
20. ->expectsQuestion('Nom de l\'opérateur (premier)', $premier) ⟵ RevoquerSocieteTest::revoquerParLaCommande()
21. ->expectsQuestion('Secret de l\'opérateur (premier)', $secrets[$premier]) ⟵ RevoquerSocieteTest::revoquerParLaCommande()
22. $commande->expectsQuestion('Nom de l\'opérateur (second)', $second) ⟵ RevoquerSocieteTest::revoquerParLaCommande()
23. ->expectsQuestion('Secret de l\'opérateur (second)', $secrets[$second]) ⟵ RevoquerSocieteTest::revoquerParLaCommande()
24. ->expectsOutputToContain(RevoquerSocieteAction::MESSAGE_DEJA_REVOQUEE)
25. ->assertFailed()
26. $this->assertCount(1, $this->entreesDAudit($cabinet, ActionAuditee::SocieteRevoquee))
27. $this->assertSame(1, $this->proprietaireDuCabinet($cabinet)->notifications()->get()->where('data.title', 'Votre société est révoquée')->count())
28. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
29. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_cabinet_n_apprend_pas_la_revocation_d_une_societe_qu_il_ne_connait_que_par_son_siren`

- **Ligne** : 519
- **Sort** : adapter
- **Module** : 19
- **Clé** : à reprendre par le module 19
- **Données de départ** : préparation : setUp ; aides : `ouvrirUnCabinet()`, `ouvrirUneSociete()`, `proprietaireDuCabinet()` ; horloge : `$this->travelTo(self::aParis('2026-11-02 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->demanderLeRattachement($cabinet, $magasin->societe, 'proprietaire@usurpatrice.test')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
4. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ RevoquerSocieteTest::revoquer() → RevoquerSocieteTest::prouverLaRemiseDuCourrierDeRevocation() → TestCase::codeDuCourrier()
5. $this->assertSame("La demande de lien avec le SIREN {$magasin->societe->siren} a pris fin.", $avis->data['body'])
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_justification_d_une_revocation_ne_s_inscrit_qu_au_journal_de_la_societe_revoquee`

- **Ligne** : 537
- **Sort** : garder
- **Module** : 19
- **Clé** : à reprendre par le module 19
- **Données de départ** : préparation : setUp ; aides : `ouvrirUnCabinet()`, `ouvrirUneSociete()`, `lierLeCabinet()` ; horloge : `$this->travelTo(self::aParis('2026-11-02 10:00:00'))` ; comptes : ceux des aides, ou aucun ; constantes lues : `JUSTIFICATION`.
- **Geste** : `$this->lierLeCabinet($cabinet, $client)` ; `$this->lierLeCabinet($autreCabinet, $autreClient)`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (12) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
4. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
5. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
6. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
7. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ RevoquerSocieteTest::revoquer() → RevoquerSocieteTest::prouverLaRemiseDuCourrierDeRevocation() → TestCase::codeDuCourrier()
8. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ RevoquerSocieteTest::revoquer() → RevoquerSocieteTest::prouverLaRemiseDuCourrierDeRevocation() → TestCase::codeDuCourrier()
9. $this->assertSame(['editeur', null, null], [$fin->origine, $fin->justification, $fin->operateur])
10. $this->assertSame(['editeur', self::JUSTIFICATION, ['alice', 'bruno']], [$finChezLaRevoquee->origine, $finChezLaRevoquee->justification, $finChezLaRevoquee->operateur['operateurs']])
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_courrier_envoye_apres_la_fin_de_la_relation_s_efface_avec_les_donnees_de_verification`

- **Ligne** : 563
- **Sort** : garder
- **Module** : 19
- **Clé** : à reprendre par le module 19
- **Données de départ** : préparation : setUp ; aides : `inscrireUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-11-02 10:00:00'))` ; `$this->travelTo(self::aParis('2019-03-04 10:00:00'))` ; `$this->travelTo(self::aParis('2019-03-05 10:00:00'))` ; `$this->travelTo(self::aParis('2024-03-05 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->saisirLeCodeDuCourrier($societe)` ; `app(EnvoyerCodeDeConfirmationAction::class)` ; `$this->artisan('app:purger-verifications')`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (8) :

~~~~~
1. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ RevoquerSocieteTest::revoquer() → RevoquerSocieteTest::prouverLaRemiseDuCourrierDeRevocation() → TestCase::codeDuCourrier()
3. $this->assertSame($enUtc($attendu), $obtenu === null ? null : $enUtc($obtenu), $message) ⟵ TestCase::assertMemeInstant()
4. $this->assertMemeInstant(self::aParis('2024-03-04 10:00:00'), $courrier->conserver_jusqu_au)
5. ->assertSuccessful()
6. $this->assertFalse(CodeConfirmation::withoutGlobalScopes()->whereKey($courrier->id)->exists())
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_code_de_revocation_ne_vaut_que_trente_jours_et_une_fois`

- **Ligne** : 583
- **Sort** : adapter
- **Module** : 19
- **Clé** : à reprendre par le module 19
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-11-02 10:00:00'))` ; `$this->travelTo(self::aParis('2026-12-02 10:00:01'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(RevoquerSocieteAction::class)` ; `->handle($societe->fresh(), $this->editeur())` ; `app(TenantContext::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ RevoquerSocieteTest::prouverLaRemiseDuCourrierDeRevocation() → TestCase::codeDuCourrier()
3. $this->assertThrows(fn () => app(RevoquerSocieteAction::class)->handle($societe->fresh(), $this->editeur()), VerificationRefuseeException::class, RevoquerSocieteAction::MESSAGE_SANS_CODE)
4. $this->assertSame(StatutSociete::Active, $societe->fresh()->statut)
5. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ RevoquerSocieteTest::prouverLaRemiseDuCourrierDeRevocation() → TestCase::codeDuCourrier()
6. $this->assertSame([false, true], $preuves->map(fn (CodeConfirmation $code): bool => $code->procedure_faite_le !== null)->all())
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_fin_de_la_conservation_ne_se_pose_pas_sur_une_societe_active`

- **Ligne** : 606
- **Sort** : garder
- **Module** : 19
- **Clé** : à reprendre par le module 19
- **Données de départ** : préparation : setUp ; aides : `inscrireUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-11-02 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->saisirLeCodeDuCourrier($societe)` ; `DB::table('societes')` ; `DB::table('journal_audit')` ; `DB::table('verifications_societe')`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (7) :

~~~~~
1. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
2. $this->assertThrows($this->dansUnPointDeSauvegarde(fn (): int => DB::table('societes')->where('id', $societe->id)->update(['verification_conservee_jusqu_au' => self::enUtc('2000-01-01 00:00:00')->format('Y-m-d H:i:s')])), QueryException::class, 'societes.verification_conservee_jusqu_au : valeur refusée sur cette ligne')
3. $this->assertNull($societe->fresh()->verification_conservee_jusqu_au)
4. $this->assertThrows($this->dansUnPointDeSauvegarde(fn (): int => DB::table('journal_audit')->where('societe_id', $societe->id)->where('categorie', CategorieAudit::Verification->value)->delete()), QueryException::class, 'journal_audit : suppression refusée avant expiration')
5. $this->assertThrows($this->dansUnPointDeSauvegarde(fn (): int => DB::table('verifications_societe')->where('societe_id', $societe->id)->delete()), QueryException::class, 'verifications_societe : suppression refusée avant expiration')
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
