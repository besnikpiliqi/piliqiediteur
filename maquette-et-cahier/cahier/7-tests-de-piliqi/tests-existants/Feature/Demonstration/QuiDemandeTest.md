# `tests/Feature/Demonstration/QuiDemandeTest.php`

- **Sort du fichier** : retirer
- **Module** : 19 (5)
- **Objet** : Site de démonstration (copies, bases modèles, lien, messages signés) : supprimé par le premier lot.
- **Tests** : 5 ; **assertions** (développées dans les aides) : 39 ; sorts : retirer 5

## `test_le_proprietaire_d_une_societe_cree_la_demonstration_de_son_type_sans_choix`

- **Ligne** : 58
- **Sort** : retirer
- **Module** : 19
- **Clé** : —
- **Données de départ** : préparation : setUp, DataProvider ; aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(DemanderUneDemonstrationAction::class)` ; `->handle($proprietaire, null, null)` ; `app(CarteDeLaDemonstration::class)`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame($type, $resultat->demonstration->type_d_activite)
3. $this->assertSame(EtatDeLaDemonstration::EnPreparation, $resultat->demonstration->fresh()?->etat)
4. $this->assertSame([$type->value], array_column($this->messagesRecus(), 'type'))
5. $this->assertNotNull(app(CarteDeLaDemonstration::class)->pour($proprietaire, $magasin->societe))
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_carte_decrit_la_societe_modele_de_son_type`

- **Ligne** : 76
- **Sort** : retirer
- **Module** : 19
- **Clé** : —
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CarteDeLaDemonstration::class)`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (8) :

~~~~~
1. $this->assertStringContainsString('plusieurs magasins, toute l\'équipe, treize mois de ventes, d\'achats et de clôtures', CarteDeLaDemonstration::phraseACreer(TypeDActivite::Commerce))
2. $this->assertStringContainsString('un magasin, toute l\'équipe, treize mois de ventes et de clôtures', CarteDeLaDemonstration::phraseACreer(TypeDActivite::Services))
3. $this->assertStringNotContainsString('plusieurs magasins', CarteDeLaDemonstration::phraseACreer(TypeDActivite::Services))
4. $this->assertStringNotContainsString('achats', CarteDeLaDemonstration::phraseACreer(TypeDActivite::Services))
5. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
6. $this->assertContains(CarteDeLaDemonstration::phraseACreer(TypeDActivite::Services), $carte['phrases'] ?? [])
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_proprietaire_d_un_cabinet_cree_la_demonstration_d_un_cabinet`

- **Ligne** : 88
- **Sort** : retirer
- **Module** : 19
- **Clé** : —
- **Données de départ** : préparation : setUp ; aides : `ouvrirUnCabinet()`, `proprietaireDuCabinet()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(DemanderUneDemonstrationAction::class)` ; `->handle($proprietaire, null, null)` ; `app(CarteDeLaDemonstration::class)`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (7) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertSame(TypeDActivite::Cabinet, $resultat->demonstration->type_d_activite)
4. $this->assertSame('cabinet', $this->messagesRecus()[0]['type'])
5. $this->assertSame(CarteDeLaDemonstration::EN_PREPARATION, app(CarteDeLaDemonstration::class)->pour($proprietaire, $cabinet)['etat'] ?? null)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_tout_autre_compte_est_refuse_sans_rien_ecrire_ni_rien_envoyer`

- **Ligne** : 117
- **Sort** : retirer
- **Module** : 19
- **Clé** : —
- **Données de départ** : préparation : setUp, DataProvider ; aides : `ouvrirUneSociete()`, `proprietaireDe()`, `compte()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(DemanderUneDemonstrationAction::class)` ; `->handle($this->proprietaireDe($magasin), null, null)` ; `->handle($compte, null, null)` ; `app(RenouvelerLeLienDeLaDemonstrationAction::class)` ; `->handle($compte, 'password', null)` ; `app(RecommencerLaDemonstrationAction::class)` ; `->handle($compte, null)` ; `app(OuvrirLaDemonstrationAction::class)` ….
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ QuiDemandeTest::compte() → TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ QuiDemandeTest::compte() → TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. $this->fail('Compte disparu') ⟵ QuiDemandeTest::compte() → QuiDemandeTest::compteRetireQuiEtaitProprietaire()
5. $this->fail('Compte inconnu') ⟵ QuiDemandeTest::compte()
6. $this->assertThrows($geste, AuthorizationException::class, ConditionsDeLaDemonstration::REFUS)
7. $this->assertSame($avant, [DB::table('demonstrations')->count(), DB::table('messages_vers_la_demonstration')->count(), DB::table('journal_audit')->count(), count($this->messagesRecus())])
8. $this->assertNull(app(CarteDeLaDemonstration::class)->pour($compte, $magasin->societe))
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_carte_ne_propose_jamais_de_m_envoyer_le_lien_par_e_mail_et_seul_le_proprietaire_la_voit`

- **Ligne** : 138
- **Sort** : retirer
- **Module** : 19
- **Clé** : —
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `proprietaireDe()`, `administrateur()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($proprietaire)` ; `$this->actingAs($administrateur)`.
- **Geste** : `Livewire::test(MaDemonstration::class, ['societe' => $magasin->societe])`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertSee('Créer ma démonstration')
3. ->assertDontSee('M\'envoyer le lien par e-mail')
4. ->assertDontSee('Ma démonstration')
5. ->assertDontSee('Créer ma démonstration')
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
