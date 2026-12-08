# `tests/Feature/Demonstration/LectureDeLEtatTest.php`

- **Sort du fichier** : retirer
- **Module** : 19 (2)
- **Objet** : Site de démonstration (copies, bases modèles, lien, messages signés) : supprimé par le premier lot.
- **Tests** : 2 ; **assertions** (développées dans les aides) : 10 ; sorts : retirer 2

## `test_chaque_probleme_nouveau_du_jour_devient_une_seule_alerte`

- **Ligne** : 37
- **Sort** : retirer
- **Module** : 19
- **Clé** : —
- **Données de départ** : préparation : setUp ; horloge : `$this->travelTo(self::aParis('2026-11-16 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(LectureDeLEtat::class)`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (4) :

~~~~~
1. $this->assertSame(['La construction du modèle « services » a échoué : disque plein.'], app(LectureDeLEtat::class)->lire())
2. Mail::assertSent(AlerteEditeurMail::class, 1)
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_etat_mal_signe_ou_trop_vieux_est_une_alerte`

- **Ligne** : 47
- **Sort** : retirer
- **Module** : 19
- **Clé** : —
- **Données de départ** : préparation : setUp ; horloge : `$this->travelTo(self::aParis('2026-11-16 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(LectureDeLEtat::class)`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (6) :

~~~~~
1. $this->assertSame(['L\'état du site de démonstration est mal signé ou illisible.'], app(LectureDeLEtat::class)->lire())
2. $this->assertSame(['L\'état du site de démonstration a plus de 2 heures : son planificateur ou ses pages ne tournent plus.'], app(LectureDeLEtat::class)->lire())
3. $this->assertSame([], app(LectureDeLEtat::class)->lire())
4. Mail::assertSent(AlerteEditeurMail::class, 2)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
