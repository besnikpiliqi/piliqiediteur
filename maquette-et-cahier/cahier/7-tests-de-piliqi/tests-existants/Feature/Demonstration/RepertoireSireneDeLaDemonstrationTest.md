# `tests/Feature/Demonstration/RepertoireSireneDeLaDemonstrationTest.php`

- **Sort du fichier** : retirer
- **Module** : 19 (2)
- **Objet** : Site de démonstration (copies, bases modèles, lien, messages signés) : supprimé par le premier lot.
- **Tests** : 2 ; **assertions** (développées dans les aides) : 11 ; sorts : retirer 2

## `test_seuls_les_siren_fictifs_du_semis_et_leurs_etablissements_sont_connus`

- **Ligne** : 22
- **Sort** : retirer
- **Module** : 19
- **Clé** : —
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (8) :

~~~~~
1. $this->assertSame(0, Artisan::call('migrate:fresh', ['--database' => 'demo_admin', '--path' => SiteDePiliqiServiceProvider::CHEMIN_DES_MIGRATIONS_DU_REGISTRE, '--force' => true]), Artisan::output()) ⟵ setUp() → DemonstrationTestCase::preparerLeRegistre()
2. $this->assertInstanceOf(FauxRepertoireSirene::class, $repertoire)
3. $this->assertNotNull($repertoire->unite($fictif))
4. $this->assertNotNull($repertoire->etablissement(IdentifiantsInsee::avecSaCle($fictif.'0004')), 'Un établissement de la plage réservée, encore libre, est connu.')
5. $this->assertCount(2, $repertoire->etablissementsActifs($fictif)->etablissements)
6. $this->assertNull($repertoire->unite($autre), 'Un SIREN hors du semis est inconnu sur le site de démonstration.')
7. $this->assertNull($repertoire->etablissement(IdentifiantsInsee::avecSaCle($autre.'0001')))
8. $this->assertSame([], $repertoire->etablissementsActifs($autre)->etablissements)
~~~~~

## `test_chaque_siren_du_semis_est_connu_du_repertoire_du_site_de_demonstration`

- **Ligne** : 37
- **Sort** : retirer
- **Module** : 19
- **Clé** : —
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `(new ReflectionClass($classe))`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (3) :

~~~~~
1. $this->assertSame(0, Artisan::call('migrate:fresh', ['--database' => 'demo_admin', '--path' => SiteDePiliqiServiceProvider::CHEMIN_DES_MIGRATIONS_DU_REGISTRE, '--force' => true]), Artisan::output()) ⟵ setUp() → DemonstrationTestCase::preparerLeRegistre()
2. $this->assertGreaterThan(20, count($sirens))
3. $this->assertSame([], array_values(array_diff(array_keys($sirens), FauxRepertoireSirene::SIREN_DU_SEMIS)), 'Chaque SIREN fictif du semis est connu du répertoire factice du site de démonstration.')
~~~~~
