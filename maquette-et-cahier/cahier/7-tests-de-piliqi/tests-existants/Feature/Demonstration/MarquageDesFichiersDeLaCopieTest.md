# `tests/Feature/Demonstration/MarquageDesFichiersDeLaCopieTest.php`

- **Sort du fichier** : retirer
- **Module** : 19 (1)
- **Objet** : Site de démonstration (copies, bases modèles, lien, messages signés) : supprimé par le premier lot.
- **Tests** : 1 ; **assertions** (développées dans les aides) : 5 ; sorts : retirer 1

## `test_l_etat_des_charges_le_recapitulatif_et_le_zip_portent_demonstration_sans_valeur`

- **Ligne** : 25
- **Sort** : retirer
- **Module** : 19
- **Clé** : —
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `(new TelechargementDeDocuments)` ; `app(OuvertureDUneCopie::class)` ; `app(RecapitulatifDesDocuments::class)`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (5) :

~~~~~
1. $this->assertSame(0, Artisan::call('migrate:fresh', ['--database' => 'demo_admin', '--path' => SiteDePiliqiServiceProvider::CHEMIN_DES_MIGRATIONS_DU_REGISTRE, '--force' => true]), Artisan::output()) ⟵ setUp() → DemonstrationTestCase::preparerLeRegistre()
2. $this->assertSame('Démonstration — sans valeur · ', ContenuDeLEtat::marqueDeLaDemonstration(' · '))
3. $this->assertSame("demonstration-sans-valeur-documents-2026-10-01-au-2026-10-31.{$format->value}", $telechargement->nomDuFichier())
4. $this->assertSame([RecapitulatifDesDocuments::DEMONSTRATION], $lignes[0], 'La première ligne du récapitulatif dit « Démonstration — sans valeur ».')
5. $this->assertSame(RecapitulatifDesDocuments::COLONNES, $lignes[1])
~~~~~
