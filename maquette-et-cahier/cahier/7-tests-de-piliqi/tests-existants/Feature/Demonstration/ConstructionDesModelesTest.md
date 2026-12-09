# `tests/Feature/Demonstration/ConstructionDesModelesTest.php`

- **Sort du fichier** : retirer
- **Module** : 26 (11)
- **Objet** : Site de démonstration (copies, bases modèles, lien, messages signés) : supprimé par le premier lot.
- **Tests** : 11 ; **assertions** (développées dans les aides) : 78 ; sorts : retirer 11

## `test_une_construction_reussie_met_un_modele_ferme_en_service_avec_son_empreinte_et_son_mot_de_passe`

- **Ligne** : 45
- **Sort** : retirer
- **Module** : 26
- **Clé** : —
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (8) :

~~~~~
1. $this->assertSame(0, Artisan::call('migrate:fresh', ['--database' => 'demo_admin', '--path' => SiteDePiliqiServiceProvider::CHEMIN_DES_MIGRATIONS_DU_REGISTRE, '--force' => true]), Artisan::output()) ⟵ setUp() → DemonstrationTestCase::preparerLeRegistre()
2. $this->assertSame(EtatDUnModele::EnService, $modele->etat)
3. $this->assertMatchesRegularExpression(BasesDeLaDemonstration::MOTIF_D_UNE_BASE_DE_TRAVAIL, $modele->nom_de_la_base)
4. $this->assertSame(EmpreinteDuSchema::duCode(), $modele->empreinte_du_schema)
5. $this->assertMatchesRegularExpression('/^Demo-[a-z0-9]{6}-[0-9]{2}$/', $modele->mot_de_passe)
6. $this->assertNotNull($base)
7. $this->assertTrue((bool) $base->datistemplate, 'Le modèle se ferme en modèle (IS_TEMPLATE).')
8. $this->assertFalse((bool) $base->datallowconn, 'Plus aucune connexion n\'ouvre le modèle.')
~~~~~

## `test_une_etape_qui_echoue_garde_l_ancien_modele_en_service_et_supprime_la_base_de_travail`

- **Ligne** : 59
- **Sort** : retirer
- **Module** : 26
- **Clé** : —
- **Données de départ** : horloge : `$this->travelTo(self::aParis('2026-11-17 01:10:00')->addMinutes(self::jeton()))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ConstruireUnModele::class)` ; `app(BasesDeLaDemonstration::class)`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (6) :

~~~~~
1. $this->assertSame(0, Artisan::call('migrate:fresh', ['--database' => 'demo_admin', '--path' => SiteDePiliqiServiceProvider::CHEMIN_DES_MIGRATIONS_DU_REGISTRE, '--force' => true]), Artisan::output()) ⟵ setUp() → DemonstrationTestCase::preparerLeRegistre()
2. $this->fail('La construction devait échouer.')
3. $this->assertStringContainsString('Le semis s\'est arrêté net.', $echec->getMessage())
4. $this->assertStringContainsString('Le semis s\'est arrêté net.', (string) $rate->cause_de_l_echec)
5. $this->assertFalse(app(BasesDeLaDemonstration::class)->existe($rate->nom_de_la_base), 'La base de travail d\'une construction ratée est supprimée.')
6. $this->assertSame($ancien->nom_de_la_base, Modele::on('demo_admin')->where('type', 'services')->where('etat', EtatDUnModele::EnService)->sole()->nom_de_la_base)
~~~~~

## `test_une_construction_sans_qpdf_s_arrete_d_entree_en_disant_quoi_ecrire`

- **Ligne** : 92
- **Sort** : retirer
- **Module** : 26
- **Clé** : —
- **Données de départ** : horloge : `$this->travelTo(self::aParis('2026-11-17 01:10:00')->addMinutes(self::jeton()))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ConstruireUnModele::class)` ; `app(BasesDeLaDemonstration::class)`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (9) :

~~~~~
1. $this->assertSame(0, Artisan::call('migrate:fresh', ['--database' => 'demo_admin', '--path' => SiteDePiliqiServiceProvider::CHEMIN_DES_MIGRATIONS_DU_REGISTRE, '--force' => true]), Artisan::output()) ⟵ setUp() → DemonstrationTestCase::preparerLeRegistre()
2. $this->fail('La construction devait échouer.')
3. $this->assertStringContainsString('qpdf ne se lance pas (/chemin/qui/n/existe/pas/qpdf)', $echec->getMessage())
4. $this->assertStringContainsString('QPDF_BINAIRE', $echec->getMessage())
5. $this->assertStringNotContainsString('réessayez dans quelques minutes', $echec->getMessage())
6. $this->assertStringNotContainsString('Le semis ne devait pas démarrer', $echec->getMessage())
7. $this->assertStringContainsString('QPDF_BINAIRE', (string) $rate->cause_de_l_echec)
8. $this->assertFalse(app(BasesDeLaDemonstration::class)->existe($rate->nom_de_la_base), 'Aucune base de travail n\'a été créée.')
9. $this->assertSame($ancien->nom_de_la_base, Modele::on('demo_admin')->where('type', 'services')->where('etat', EtatDUnModele::EnService)->sole()->nom_de_la_base)
~~~~~

## `test_un_modele_dont_l_isolation_n_est_pas_a_zero_n_est_jamais_mis_en_service`

- **Ligne** : 125
- **Sort** : retirer
- **Module** : 26
- **Clé** : —
- **Données de départ** : horloge : `$this->travelTo(self::aParis('2026-11-18 01:10:00')->addMinutes(self::jeton()))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `DB::statement('create table registre_parallele (id bigint primary key, societe_id bigint)')` ; `app(ConstruireUnModele::class)`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (3) :

~~~~~
1. $this->assertSame(0, Artisan::call('migrate:fresh', ['--database' => 'demo_admin', '--path' => SiteDePiliqiServiceProvider::CHEMIN_DES_MIGRATIONS_DU_REGISTRE, '--force' => true]), Artisan::output()) ⟵ setUp() → DemonstrationTestCase::preparerLeRegistre()
2. $this->expectException(ConstructionEnEchec::class)
3. $this->assertFalse(Modele::on('demo_admin')->where('etat', EtatDUnModele::EnService)->exists())
~~~~~

## `test_un_modele_dont_une_chaine_du_journal_d_audit_est_cassee_n_est_jamais_mis_en_service`

- **Ligne** : 152
- **Sort** : retirer
- **Module** : 26
- **Clé** : —
- **Données de départ** : aides : `semerLeModeleDeTest()` ; horloge : `$this->travelTo(self::aParis('2026-11-21 01:10:00')->addMinutes(self::jeton()))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `DB::statement('alter table journal_audit disable trigger user')` ; `DB::table('journal_audit')` ; `DB::statement('alter table journal_audit enable trigger user')` ; `app(ConstruireUnModele::class)` ; `app(BasesDeLaDemonstration::class)`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (12) :

~~~~~
1. $this->assertSame(0, Artisan::call('migrate:fresh', ['--database' => 'demo_admin', '--path' => SiteDePiliqiServiceProvider::CHEMIN_DES_MIGRATIONS_DU_REGISTRE, '--force' => true]), Artisan::output()) ⟵ setUp() → DemonstrationTestCase::preparerLeRegistre()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ DemonstrationTestCase::semerLeModeleDeTest() → DemonstrationTestCase::comptesDuModeleDeCommerce() → TestCase::ouvrirUneSociete()
3. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ DemonstrationTestCase::semerLeModeleDeTest() → DemonstrationTestCase::comptesDuModeleDeServices() → TestCase::ouvrirUneSociete()
4. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ DemonstrationTestCase::semerLeModeleDeTest() → DemonstrationTestCase::comptesDuModeleDeCabinet() → TestCase::ouvrirUnCabinet()
5. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ DemonstrationTestCase::semerLeModeleDeTest() → DemonstrationTestCase::comptesDuModeleDeCabinet() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
6. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ DemonstrationTestCase::semerLeModeleDeTest() → DemonstrationTestCase::comptesDuModeleDeCabinet() → TestCase::ouvrirUneSociete()
7. $this->assertNotNull($derniere, 'Le semis du modèle de test écrit au journal d\'audit.')
8. $this->fail('La construction devait échouer.')
9. $this->assertStringContainsString('La vérification du journal d\'audit du modèle', $echec->getMessage())
10. $this->assertStringContainsString('altérée ou hors de sa place dans la chaîne', $echec->getMessage())
11. $this->assertFalse(app(BasesDeLaDemonstration::class)->existe($rate->nom_de_la_base), 'La base de travail est supprimée.')
12. $this->assertSame($ancien->nom_de_la_base, Modele::on('demo_admin')->where('type', 'services')->where('etat', EtatDUnModele::EnService)->sole()->nom_de_la_base, 'L\'ancien modèle reste en service.')
~~~~~

## `test_la_bascule_rend_l_ancien_modele_precedent_puis_supprime_celui_d_avant`

- **Ligne** : 190
- **Sort** : retirer
- **Module** : 26
- **Clé** : —
- **Données de départ** : horloge : `$this->travelTo(self::aParis('2026-11-19 01:10:00')->addMinutes(self::jeton()))` ; `$this->travelTo(self::aParis('2026-11-20 01:10:00')->addMinutes(self::jeton()))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ConstruireUnModele::class)`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (4) :

~~~~~
1. $this->assertSame(0, Artisan::call('migrate:fresh', ['--database' => 'demo_admin', '--path' => SiteDePiliqiServiceProvider::CHEMIN_DES_MIGRATIONS_DU_REGISTRE, '--force' => true]), Artisan::output()) ⟵ setUp() → DemonstrationTestCase::preparerLeRegistre()
2. $this->assertSame([$premier->nom_de_la_base => 'supprime', $deuxieme->nom_de_la_base => 'precedent', $troisieme->nom_de_la_base => 'en_service',], $etats)
3. $this->assertTrue($bases->existe($deuxieme->nom_de_la_base), 'Le modèle précédent reste jusqu\'à la construction réussie suivante.')
4. $this->assertTrue($bases->existe($troisieme->nom_de_la_base))
~~~~~

## `test_la_construction_et_le_nettoyage_ne_sont_planifies_que_sur_le_site_de_demonstration_la_nuit_sur_un_seul_serveur`

- **Ligne** : 214
- **Sort** : retirer
- **Module** : 26
- **Clé** : —
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->artisan('schedule:list')` ; `app(Schedule::class)`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (7) :

~~~~~
1. $this->assertSame(0, Artisan::call('migrate:fresh', ['--database' => 'demo_admin', '--path' => SiteDePiliqiServiceProvider::CHEMIN_DES_MIGRATIONS_DU_REGISTRE, '--force' => true]), Artisan::output()) ⟵ setUp() → DemonstrationTestCase::preparerLeRegistre()
2. ->assertSuccessful()
3. $this->assertArrayHasKey($commande, $taches->all())
4. $this->assertSame($horaire, $taches[$commande]->expression)
5. $this->assertTrue($taches[$commande]->onOneServer, $commande.' tourne sur un seul serveur.')
6. $this->assertSame(Calendrier::deParis()->fuseau(), (string) $taches[$commande]->timezone)
7. $this->assertArrayNotHasKey('demonstration:lire-l-etat', $taches->all(), 'Les tâches du site réel ne tournent pas sur le site de démonstration.')
~~~~~

## `test_le_nettoyage_archive_puis_supprime_une_copie_orpheline_et_ne_touche_rien_hors_du_motif_exact`

- **Ligne** : 229
- **Sort** : retirer
- **Module** : 26
- **Clé** : —
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(NettoyageDeLaDemonstration::class)`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (10) :

~~~~~
1. $this->assertSame(0, Artisan::call('migrate:fresh', ['--database' => 'demo_admin', '--path' => SiteDePiliqiServiceProvider::CHEMIN_DES_MIGRATIONS_DU_REGISTRE, '--force' => true]), Artisan::output()) ⟵ setUp() → DemonstrationTestCase::preparerLeRegistre()
2. $this->assertContains($orpheline, $listees)
3. $this->assertNotContains($horsDuMotif, $listees, 'Le nettoyage ne lit que les bases du motif exact de la démonstration.')
4. $this->assertNull($resultat['refus'])
5. $this->assertSame([$orpheline], $resultat['supprimees'])
6. $this->assertFalse($bases->existe($orpheline))
7. $this->assertTrue(DB::connection('demo_admin')->table('pg_database')->where('datname', $horsDuMotif)->exists(), 'Une base hors du motif exact n\'est jamais touchée.')
8. $this->assertTrue($bases->existe($modele->nom_de_la_base), 'Le modèle en service reste.')
9. $this->assertSame('nettoyage', $archive->motif)
10. $this->assertFileExists($archive->chemin)
~~~~~

## `test_le_nettoyage_refuse_d_agir_quand_le_registre_est_vide_alors_que_des_copies_existent`

- **Ligne** : 259
- **Sort** : retirer
- **Module** : 26
- **Clé** : —
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(NettoyageDeLaDemonstration::class)` ; `app(BasesDeLaDemonstration::class)` ; `app(EtatDuSite::class)`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (4) :

~~~~~
1. $this->assertSame(0, Artisan::call('migrate:fresh', ['--database' => 'demo_admin', '--path' => SiteDePiliqiServiceProvider::CHEMIN_DES_MIGRATIONS_DU_REGISTRE, '--force' => true]), Artisan::output()) ⟵ setUp() → DemonstrationTestCase::preparerLeRegistre()
2. $this->assertSame(sprintf(NettoyageDeLaDemonstration::MESSAGE_REGISTRE_VIDE, 1), app(NettoyageDeLaDemonstration::class)->nettoyer([$base])['refus'])
3. $this->assertTrue(app(BasesDeLaDemonstration::class)->existe($base), 'Un registre vide ne fait rien disparaître.')
4. $this->assertContains(sprintf(NettoyageDeLaDemonstration::MESSAGE_REGISTRE_VIDE, 1), app(EtatDuSite::class)->construire()['problemes'])
~~~~~

## `test_le_nettoyage_refuse_quand_plus_de_dix_pour_cent_des_copies_vivantes_seraient_supprimees`

- **Ligne** : 274
- **Sort** : retirer
- **Module** : 26
- **Clé** : —
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(NettoyageDeLaDemonstration::class)`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (3) :

~~~~~
1. $this->assertSame(0, Artisan::call('migrate:fresh', ['--database' => 'demo_admin', '--path' => SiteDePiliqiServiceProvider::CHEMIN_DES_MIGRATIONS_DU_REGISTRE, '--force' => true]), Artisan::output()) ⟵ setUp() → DemonstrationTestCase::preparerLeRegistre()
2. $this->assertSame(sprintf(NettoyageDeLaDemonstration::MESSAGE_TROP_D_ORPHELINES, 1, 10, 9), $resultat['refus'])
3. $this->assertTrue($bases->existe($orpheline))
~~~~~

## `test_le_nettoyage_refait_une_copie_perdue_et_supprime_les_bases_de_travail_abandonnees`

- **Ligne** : 292
- **Sort** : retirer
- **Module** : 26
- **Clé** : —
- **Données de départ** : horloge : `$this->travelTo(self::aParis('2026-11-18 12:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(NettoyageDeLaDemonstration::class)`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (12) :

~~~~~
1. $this->assertSame(0, Artisan::call('migrate:fresh', ['--database' => 'demo_admin', '--path' => SiteDePiliqiServiceProvider::CHEMIN_DES_MIGRATIONS_DU_REGISTRE, '--force' => true]), Artisan::output()) ⟵ setUp() → DemonstrationTestCase::preparerLeRegistre()
2. $this->assertSame([$copie->reference], $resultat['perdues'])
3. $this->assertSame(EtatDUneCopie::Prete, $refaite->etat, 'Une copie perdue est refaite aussitôt depuis le modèle (E.7).')
4. $this->assertNotSame($perdue, $refaite->nom_de_la_base)
5. $this->assertTrue($bases->existe((string) $refaite->nom_de_la_base))
6. $this->assertSame($copie->fin->getTimestamp(), $refaite->fin->getTimestamp(), 'Même fin.')
7. $this->assertSame(FinDesCopies::MOTIF_PERDUE, $refaite->motif_du_message)
8. $this->assertSame('Votre démonstration a dû être refaite le 18/11/2026 ; votre lien reste le même.', $refaite->message)
9. $this->assertNull(Temoin::on('demo_admin')->where('copie_id', $copie->id)->sole()->compte_choisi, 'Le compte choisi en dernier désigne un compte de la base perdue : il est effacé.')
10. $this->assertFalse($bases->existe($abandonnee), 'Une base de travail de plus de 6 heures est supprimée.')
11. $this->assertTrue($bases->existe($recente), 'Une base de travail de moins de 6 heures reste : sa construction peut tourner encore.')
12. $this->assertTrue($bases->existe($modele->nom_de_la_base), 'Un modèle en service reste, quel que soit son âge.')
~~~~~
