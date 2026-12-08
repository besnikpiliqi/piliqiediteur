# `tests/Feature/Demonstration/CopiesDUnMemeModeleTest.php`

- **Sort du fichier** : retirer
- **Module** : 19 (2)
- **Objet** : Site de démonstration (copies, bases modèles, lien, messages signés) : supprimé par le premier lot.
- **Tests** : 2 ; **assertions** (développées dans les aides) : 12 ; sorts : retirer 2

## `test_deux_copies_du_meme_modele_n_ecrivent_chacune_que_dans_sa_base`

- **Ligne** : 34
- **Sort** : retirer
- **Module** : 19
- **Clé** : —
- **Données de départ** : horloge : `$this->travelTo(self::aParis('2026-11-20 15:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->vendreDansLaCopie($premiere, 'Les Halles')`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (6) :

~~~~~
1. $this->assertSame(0, Artisan::call('migrate:fresh', ['--database' => 'demo_admin', '--path' => SiteDePiliqiServiceProvider::CHEMIN_DES_MIGRATIONS_DU_REGISTRE, '--force' => true]), Artisan::output()) ⟵ setUp() → DemonstrationTestCase::preparerLeRegistre()
2. $this->assertSame($premiere->modele_id, $seconde->modele_id, 'Les deux copies partent du même modèle.')
3. $this->assertNotSame($premiere->nom_de_la_base, $seconde->nom_de_la_base)
4. $this->assertContains($facture->numero, $this->etatDeLaCopie($premiere)['factures'])
5. $this->assertNotContains($facture->numero, $this->etatDeLaCopie($seconde)['factures'])
6. $this->assertSame($secondeAvant, $this->etatDeLaCopie($seconde), 'Rien de ce que la première copie écrit n\'arrive dans la seconde.')
~~~~~

## `test_la_reconstruction_des_modeles_laisse_chaque_copie_existante_intacte`

- **Ligne** : 50
- **Sort** : retirer
- **Module** : 19
- **Clé** : —
- **Données de départ** : horloge : `$this->travelTo(self::aParis('2026-11-20 15:00:00'))` ; `$this->travelTo(self::aParis('2026-11-21 01:10:00')->addMinutes(self::jeton()))` ; `$this->travelTo(self::aParis('2026-11-22 01:10:00')->addMinutes(self::jeton()))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->vendreDansLaCopie($copie, 'Les Halles')` ; `app(ConstruireUnModele::class)`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (6) :

~~~~~
1. $this->assertSame(0, Artisan::call('migrate:fresh', ['--database' => 'demo_admin', '--path' => SiteDePiliqiServiceProvider::CHEMIN_DES_MIGRATIONS_DU_REGISTRE, '--force' => true]), Artisan::output()) ⟵ setUp() → DemonstrationTestCase::preparerLeRegistre()
2. $this->assertSame(EtatDUnModele::Supprime, $modeleDOrigine->refresh()->etat)
3. $this->assertFalse($bases->existe((string) $modeleDOrigine->nom_de_la_base))
4. $this->assertTrue($bases->existe((string) $copie->nom_de_la_base), 'La copie garde sa base.')
5. $this->assertSame($copieAvant, Copie::on('demo_admin')->whereKey($copie->id)->sole()->getAttributes(), 'La ligne de la copie au registre ne change pas.')
6. $this->assertSame($etatAvant, $this->etatDeLaCopie($copie), 'La copie garde les mêmes lignes et la même empreinte de son registre fiscal.')
~~~~~
