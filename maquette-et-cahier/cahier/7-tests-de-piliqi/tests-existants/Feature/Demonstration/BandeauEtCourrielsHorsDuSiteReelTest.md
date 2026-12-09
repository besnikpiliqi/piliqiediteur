# `tests/Feature/Demonstration/BandeauEtCourrielsHorsDuSiteReelTest.php`

- **Sort du fichier** : retirer
- **Module** : 26 (3)
- **Objet** : Site de démonstration (copies, bases modèles, lien, messages signés) : supprimé par le premier lot.
- **Tests** : 3 ; **assertions** (développées dans les aides) : 22 ; sorts : retirer 3

## `test_le_bandeau_et_le_changement_de_compte_sont_impossibles_au_site_reel`

- **Ligne** : 32
- **Sort** : retirer
- **Module** : 26
- **Clé** : —
- **Données de départ** : aides : `ouvrirUneSociete()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->get('/choisir')` ; `$this->get('/demonstration/courriels')` ; `$this->post('/demonstration/changer-de-compte', ['compte' => $vendeur->getKey()])` ; `app(ChangerDeCompteAction::class)` ; `->executer(Request::create('/'), new Temoin, (int) $vendeur->getKey())`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (11) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertFalse(Route::has($route), "La route {$route} n'existe que sur le site de démonstration.")
3. ->assertNotFound()
4. ->assertNotFound()
5. ->assertNotFound()
6. $this->assertGuest()
7. $this->assertNull(BandeauDeLaDemonstration::enCours($vendeur))
8. $this->assertThrows(fn () => app(ChangerDeCompteAction::class)->executer(Request::create('/'), new Temoin, (int) $vendeur->getKey()), SiteMalConfigureException::class,)
9. $this->assertGuest()
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_site_reel_ne_marque_jamais_ses_fichiers_demonstration`

- **Ligne** : 53
- **Sort** : retirer
- **Module** : 26
- **Clé** : —
- **Données de départ** : aides : `ouvrirUneSociete()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `(new TelechargementDeDocuments)` ; `app(RecapitulatifDesDocuments::class)`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame('', ContenuDeLEtat::marqueDeLaDemonstration(' · '))
3. $this->assertSame('documents-2026-10-01-au-2026-10-31.zip', $telechargement->nomDuFichier())
4. $this->assertStringNotContainsString('Démonstration', app(RecapitulatifDesDocuments::class)->ecrire($compte, [], '2026-10-01', '2026-10-31'))
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_tables_de_la_demonstration_sont_absentes_et_son_transport_refuse_d_ecrire`

- **Ligne** : 64
- **Sort** : retirer
- **Module** : 26
- **Clé** : —
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse(Schema::hasTable('courriels_de_la_demonstration'))
2. $this->assertFalse(Schema::hasTable('comptes_du_bandeau'))
3. $this->assertThrows(fn () => Mail::mailer('demonstration')->raw('Essai', fn ($message) => $message->to('client@exemple.test')->subject('Essai')), SiteMalConfigureException::class,)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
