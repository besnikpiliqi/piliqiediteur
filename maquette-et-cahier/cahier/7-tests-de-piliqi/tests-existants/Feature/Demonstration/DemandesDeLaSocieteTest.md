# `tests/Feature/Demonstration/DemandesDeLaSocieteTest.php`

- **Sort du fichier** : retirer
- **Module** : 26 (5)
- **Objet** : Site de démonstration (copies, bases modèles, lien, messages signés) : supprimé par le premier lot.
- **Tests** : 5 ; **assertions** (développées dans les aides) : 30 ; sorts : retirer 5

## `test_le_proprietaire_d_une_autre_societe_ne_voit_ni_ne_touche_la_demonstration`

- **Ligne** : 45
- **Sort** : retirer
- **Module** : 26
- **Clé** : —
- **Données de départ** : préparation : setUp ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `app(RenouvelerLeLienDeLaDemonstrationAction::class)` ; `->handle($second, 'password', null)` ; `app(CarteDeLaDemonstration::class)`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ DemandesDeLaSocieteTest::deuxProprietairesAvecLeurDemonstration() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ DemandesDeLaSocieteTest::deuxProprietairesAvecLeurDemonstration() → TestCase::ouvrirUneSociete()
3. $this->assertSame([$avant->empreinte_du_lien, 1], [$apres->empreinte_du_lien, $apres->generation_du_lien])
4. $this->assertSame(1, app(TenantContext::class)->runAsSociete($second->societe, fn (): int => Demonstration::query()->count()))
5. $this->assertSame($second->societe_id, app(TenantContext::class)->runAsSociete($second->societe, fn (): ?int => Demonstration::query()->value('societe_id')))
6. $this->assertNull(app(CarteDeLaDemonstration::class)->pour($second, $premier->societe))
7. $this->assertStringNotContainsString($avant->repere, (string) json_encode(app(CarteDeLaDemonstration::class)->pour($second, $second->societe)))
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_deux_tables_sont_des_donnees_de_la_societe_controlees_par_l_application`

- **Ligne** : 61
- **Sort** : retirer
- **Module** : 26
- **Clé** : —
- **Données de départ** : préparation : setUp ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (5) :

~~~~~
1. $this->assertSame([ReglesDIsolation::SOCIETE, ReglesDIsolation::SOCIETE], [ReglesDIsolation::porteeDe('demonstrations'), ReglesDIsolation::porteeDe('messages_vers_la_demonstration')])
2. $this->assertSame([], $controles->porteeDesModeles([Demonstration::class, MessageVersLaDemonstration::class])->problemes())
3. $this->assertSame([['Laravel', 'demonstrations', $sansScope::class, 'un modèle sans le scope de sa portée']], $this->problemesDe($controles->porteeDesModeles([$sansScope::class])->problemes()))
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_demande_dont_le_compte_est_d_une_autre_societe_est_signalee_par_la_base`

- **Ligne** : 74
- **Sort** : retirer
- **Module** : 26
- **Clé** : —
- **Données de départ** : préparation : setUp ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `DB::table('demonstrations')`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ DemandesDeLaSocieteTest::deuxProprietairesAvecLeurDemonstration() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ DemandesDeLaSocieteTest::deuxProprietairesAvecLeurDemonstration() → TestCase::ouvrirUneSociete()
3. $this->assertContains(['SQL', 'demonstrations', (string) $demonstration->getKey(), 'un compte de la société n° '.$second->societe_id], $problemes)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_message_dont_la_demande_est_d_une_autre_societe_est_signale_par_la_base`

- **Ligne** : 86
- **Sort** : retirer
- **Module** : 26
- **Clé** : —
- **Données de départ** : préparation : setUp ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `DB::table('messages_vers_la_demonstration')`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ DemandesDeLaSocieteTest::deuxProprietairesAvecLeurDemonstration() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ DemandesDeLaSocieteTest::deuxProprietairesAvecLeurDemonstration() → TestCase::ouvrirUneSociete()
3. $this->assertContains(['SQL', 'messages_vers_la_demonstration', (string) $identifiant, 'société n° '.$second->societe_id.' (ligne de demonstrations)'], $problemes)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_tache_des_fins_n_ecrit_qu_au_journal_de_la_societe_de_chaque_ligne`

- **Ligne** : 98
- **Sort** : retirer
- **Module** : 26
- **Clé** : —
- **Données de départ** : préparation : setUp ; horloge : `$this->travelTo(self::aParis('2026-11-16 10:00:00'))` ; `$this->travelTo(self::aParis('2026-12-17 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->artisan('demonstration:marquer-les-fins')`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ DemandesDeLaSocieteTest::deuxProprietairesAvecLeurDemonstration() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ DemandesDeLaSocieteTest::deuxProprietairesAvecLeurDemonstration() → TestCase::ouvrirUneSociete()
3. ->assertSuccessful()
4. $this->assertSame([$proprietaire->societe_id], $entrees->pluck('societe_id')->map(fn (mixed $id): int => (int) $id)->all())
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
