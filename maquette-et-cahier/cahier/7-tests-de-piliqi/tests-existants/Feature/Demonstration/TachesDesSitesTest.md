# `tests/Feature/Demonstration/TachesDesSitesTest.php`

- **Sort du fichier** : retirer
- **Module** : 26 (1)
- **Objet** : Site de démonstration (copies, bases modèles, lien, messages signés) : supprimé par le premier lot.
- **Tests** : 1 ; **assertions** (développées dans les aides) : 12 ; sorts : retirer 1

## `test_le_site_reel_planifie_exactement_ses_taches_rangees`

- **Ligne** : 20
- **Sort** : retirer
- **Module** : 26
- **Clé** : —
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->artisan('schedule:list')`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (12) :

~~~~~
1. ->assertSuccessful()
2. self::assertInstanceOf(Command::class, $commande) ⟵ TachesDesSitesTest::nomsDes()
3. $this->assertSame($rangees, $planifiees, 'Chaque tâche planifiée du site réel est rangée dans TachesDesSites, et chaque tâche rangée y est planifiée.')
4. self::assertInstanceOf(Command::class, $commande) ⟵ TachesDesSitesTest::nomsDes()
5. self::assertInstanceOf(Command::class, $commande) ⟵ TachesDesSitesTest::nomsDes()
6. $this->assertNotContains($tache, $planifiees, "{$tache} ne passe que sur le site de démonstration.")
7. $this->assertSame([], array_diff(self::nomsDes(TachesDesSites::DE_LA_NUIT_DES_COPIES), $rangees))
8. self::assertInstanceOf(Command::class, $commande) ⟵ TachesDesSitesTest::nomsDes()
9. $this->assertSame([], array_diff(self::nomsDes(TachesDesSites::DE_LA_CONSTRUCTION_D_UN_MODELE), $rangees))
10. self::assertInstanceOf(Command::class, $commande) ⟵ TachesDesSitesTest::nomsDes()
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
