# `tests/Feature/Demonstration/PortesFermeesTest.php`

- **Sort du fichier** : retirer
- **Module** : 26 (1)
- **Objet** : Site de démonstration (copies, bases modèles, lien, messages signés) : supprimé par le premier lot.
- **Tests** : 1 ; **assertions** (développées dans les aides) : 3 ; sorts : retirer 1

## `test_sans_temoin_chaque_route_de_l_application_repond_introuvable`

- **Ligne** : 21
- **Sort** : retirer
- **Module** : 26
- **Clé** : —
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->call($methode, '/'.$adresse)` ; `->call($methode, '/'.$adresse)`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (3) :

~~~~~
1. $this->assertSame(0, Artisan::call('migrate:fresh', ['--database' => 'demo_admin', '--path' => SiteDePiliqiServiceProvider::CHEMIN_DES_MIGRATIONS_DU_REGISTRE, '--force' => true]), Artisan::output()) ⟵ setUp() → DemonstrationTestCase::preparerLeRegistre()
2. $this->assertGreaterThan(100, $essais, 'Le balayage passe par toutes les routes des trois panneaux et des pages publiques.')
3. $this->assertSame([], $ouvertes, 'Sans témoin, ces routes répondent autre chose que la page introuvable.')
~~~~~
