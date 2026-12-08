# `tests/Feature/Demonstration/CartesOuvertesDansLaDemonstrationTest.php`

- **Sort du fichier** : retirer
- **Module** : 19 (1)
- **Objet** : Site de démonstration (copies, bases modèles, lien, messages signés) : supprimé par le premier lot.
- **Tests** : 1 ; **assertions** (développées dans les aides) : 6 ; sorts : retirer 1

## `test_chaque_ecran_de_la_copie_ouvre_toutes_les_cartes_que_le_compte_voit`

- **Ligne** : 28
- **Sort** : retirer
- **Module** : 19
- **Clé** : —
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(OuvertureDUneCopie::class)`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (6) :

~~~~~
1. $this->assertSame(0, Artisan::call('migrate:fresh', ['--database' => 'demo_admin', '--path' => SiteDePiliqiServiceProvider::CHEMIN_DES_MIGRATIONS_DU_REGISTRE, '--force' => true]), Artisan::output()) ⟵ setUp() → DemonstrationTestCase::preparerLeRegistre()
2. $this->assertGreaterThan(4, count($attendues))
3. $this->assertSame($type === TypeDActivite::Commerce, in_array(Graphique::EcartDesPrixDAchat, $attendues, true), 'La carte de l\'écart des prix d\'achat n\'existe que dans une société qui a des articles.')
4. $this->assertSame(array_map(fn (Graphique $graphique): string => $graphique->value, $attendues), array_map(fn (CarteDuTableauDeBord $carte): string => $carte->graphique->value, $cartes), "Copie « {$type->value} », écran {$perimetre->ecran->value} : toutes les cartes permises, dans l'ordre du catalogue.",)
5. $this->assertEquals(array_map(fn (Graphique $graphique): CarteDuTableauDeBord => CarteDuTableauDeBord::parDefaut($graphique), $attendues), $cartes, 'Chacune à son type par défaut.')
6. $this->assertSame([Graphique::ChiffreDAffairesParMois->value], array_map(fn (CarteDuTableauDeBord $carte): string => $carte->graphique->value, ReglagesDuTableauDeBord::lire(['cartes' => [['graphique' => Graphique::ChiffreDAffairesParMois->value, 'type' => 'barres']]], $perimetre)->cartes,), 'Une préférence enregistrée prime : la carte fermée reste fermée.')
~~~~~
