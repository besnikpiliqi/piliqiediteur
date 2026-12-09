# `tests/Feature/Demonstration/AdresseConfirmeeTest.php`

- **Sort du fichier** : retirer
- **Module** : 26 (5)
- **Objet** : Site de démonstration (copies, bases modèles, lien, messages signés) : supprimé par le premier lot.
- **Tests** : 5 ; **assertions** (développées dans les aides) : 44 ; sorts : retirer 5

## `test_sans_adresse_confirmee_le_bouton_est_inactif_et_l_action_forgee_est_refusee_sans_rien_envoyer`

- **Ligne** : 52
- **Sort** : retirer
- **Module** : 26
- **Clé** : —
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($proprietaire)`.
- **Geste** : `app(CarteDeLaDemonstration::class)` ; `Livewire::test(MaDemonstration::class, ['societe' => $magasin->societe])` ; `app(TenantContext::class)` ; `app(DemanderUneDemonstrationAction::class)` ; `->handle($proprietaire->fresh() ?? $proprietaire, null, null)`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (11) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame(CarteDeLaDemonstration::ADRESSE_A_CONFIRMER, $carte['etat'] ?? null)
3. $this->assertFalse($carte['peut_creer'] ?? true)
4. ->assertSee(ConditionsDeLaDemonstration::MESSAGE_ADRESSE_A_CONFIRMER)
5. ->assertSee('Renvoyer le lien de confirmation')
6. ->assertDontSeeHtml("mountAction('creer')")
7. $this->assertThrows(fn () => app(DemanderUneDemonstrationAction::class)->handle($proprietaire->fresh() ?? $proprietaire, null, null), LogicException::class, ConditionsDeLaDemonstration::MESSAGE_ADRESSE_A_CONFIRMER)
8. $this->assertSame(0, Demonstration::query()->withoutGlobalScopes()->count())
9. Bus::assertNotDispatched(EnvoyerLeLienDeLaDemonstration::class)
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_societe_non_validee_et_sans_magasin_demande_sa_copie`

- **Ligne** : 75
- **Sort** : retirer
- **Module** : 26
- **Clé** : —
- **Données de départ** : préparation : setUp ; aides : `inscrireUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(DemanderUneDemonstrationAction::class)` ; `->handle($proprietaire, null, null)`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($societe->estValidee())
2. $this->assertSame(0, $societe->magasins()->count())
3. $this->assertNotNull($resultat->lien)
4. $this->assertFalse($this->messagesRecus()[0]['validee'])
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_cloture_la_revocation_et_un_nouveau_proprietaire_suppriment_la_copie`

- **Ligne** : 101
- **Sort** : retirer
- **Module** : 26
- **Clé** : —
- **Données de départ** : préparation : setUp, DataProvider ; aides : `ouvrirUneSociete()`, `inscrireUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(DemanderUneDemonstrationAction::class)` ; `->handle($proprietaire, null, null)` ; `app(TenantContext::class)` ; `app(CloreLInscriptionAction::class)` ; `$this->saisirLeCodeCommeUneAutrePersonne($societe, 'repreneuse@exemple-de-test.fr')` ; `app(CarteDeLaDemonstration::class)`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertTrue(app(CloreLInscriptionAction::class)->cloreSansCode($societe, CarbonImmutable::now()->addMinute()))
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::revoquerLaSociete() → TestCase::codeDuCourrier()
4. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::saisirLeCodeCommeUneAutrePersonne() → TestCase::codeDuCourrier()
5. $this->assertSame(EtatDeLaDemonstration::Supprimee, $relue->etat)
6. $this->assertSame($cause, $relue->cause_de_la_fin)
7. $this->assertSame('supprimer', collect($this->messagesRecus())->last()['quoi'] ?? null)
8. $this->assertNull(app(CarteDeLaDemonstration::class)->pour($proprietaire->fresh(), $societe->fresh() ?? $societe))
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_societe_suspendue_ou_resiliee_garde_sa_copie_l_ouvre_et_en_renouvelle_le_lien_sans_en_creer_ni_la_remettre_a_zero`

- **Ligne** : 133
- **Sort** : retirer
- **Module** : 26
- **Clé** : —
- **Données de départ** : préparation : setUp, DataProvider ; aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(DemanderUneDemonstrationAction::class)` ; `->handle($proprietaire, null, null)` ; `app(TenantContext::class)` ; `app(OuvrirLaDemonstrationAction::class)` ; `->handle($proprietaire)` ; `app(RenouvelerLeLienDeLaDemonstrationAction::class)` ; `->handle($proprietaire, 'password', null)` ; `app(RecommencerLaDemonstrationAction::class)` ….
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertNotEmpty(app(OuvrirLaDemonstrationAction::class)->handle($proprietaire)['signature'])
3. $this->assertNotNull(app(RenouvelerLeLienDeLaDemonstrationAction::class)->handle($proprietaire, 'password', null)->lien)
4. $this->assertThrows(fn () => app(RecommencerLaDemonstrationAction::class)->handle($proprietaire, null), LogicException::class, ConditionsDeLaDemonstration::MESSAGE_SOCIETE_SUSPENDUE)
5. $this->assertThrows(fn () => app(DemanderUneDemonstrationAction::class)->handle($proprietaire, null, null), LogicException::class, ConditionsDeLaDemonstration::MESSAGE_SOCIETE_SUSPENDUE)
6. $this->assertSame(EtatDeLaDemonstration::Prete, Demonstration::query()->withoutGlobalScopes()->findOrFail($demonstration->getKey())->etat)
7. $this->assertSame([true, true, false], [$carte['peut_ouvrir'] ?? null, $carte['peut_renouveler'] ?? null, $carte['peut_recommencer'] ?? null])
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_transmission_de_la_propriete_garde_la_copie_et_le_renouvellement_du_nouveau_proprietaire_coupe_l_ancien`

- **Ligne** : 154
- **Sort** : retirer
- **Module** : 26
- **Clé** : —
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `proprietaireDe()`, `administrateurPretAReprendre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(DemanderUneDemonstrationAction::class)` ; `->handle($ancien, null, null)` ; `app(TenantContext::class)` ; `app(AccepterLaTransmissionDeLaProprieteAction::class)` ; `->handle($administrateur, $this->demanderLaTransmission($ancien, $administrateur), self::MOT_DE_PASSE_CHOISI)` ; `$this->demanderLaTransmission($ancien, $administrateur)` ; `app(CarteDeLaDemonstration::class)` ; `app(RenouvelerLeLienDeLaDemonstrationAction::class)` ….
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame(CarteDeLaDemonstration::PRETE, $carte['etat'] ?? null)
3. $this->assertContains(CarteDeLaDemonstration::PHRASE_ANCIEN_PROPRIETAIRE, $carte['notes'] ?? [])
4. $this->assertNull(app(CarteDeLaDemonstration::class)->pour($ancien->fresh(), $societe))
5. $this->assertNotContains(CarteDeLaDemonstration::PHRASE_ANCIEN_PROPRIETAIRE, app(CarteDeLaDemonstration::class)->pour($nouveau, $societe)['notes'] ?? [])
6. $this->assertSame(2, collect($this->messagesRecus())->firstWhere('quoi', 'renouveler_le_lien')['generation'] ?? null)
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
