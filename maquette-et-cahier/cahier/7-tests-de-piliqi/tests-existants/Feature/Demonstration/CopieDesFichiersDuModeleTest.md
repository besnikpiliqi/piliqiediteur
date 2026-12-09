# `tests/Feature/Demonstration/CopieDesFichiersDuModeleTest.php`

- **Sort du fichier** : retirer
- **Module** : 26 (6)
- **Objet** : Site de démonstration (copies, bases modèles, lien, messages signés) : supprimé par le premier lot.
- **Tests** : 6 ; **assertions** (développées dans les aides) : 52 ; sorts : retirer 6

## `test_les_fichiers_du_modele_se_recopient_avec_leur_contenu_leurs_droits_et_leurs_sous_dossiers`

- **Ligne** : 42
- **Sort** : retirer
- **Module** : 26
- **Clé** : —
- **Données de départ** : préparation : setUp ; aides : `poserLeModele()`, `poserUneAncienneCopie()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `BASE`, `REFERENCE`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (12) :

~~~~~
1. $this->assertSame("%PDF-1.7\nune pièce du modèle\n", File::get($copie.'/local/pieces/facture.pdf')) ⟵ CopieDesFichiersDuModeleTest::assertCopieConforme()
2. $this->assertSame('une note privée', File::get($copie.'/local/note.txt')) ⟵ CopieDesFichiersDuModeleTest::assertCopieConforme()
3. $this->assertSame('à la racine', File::get($copie.'/racine.txt')) ⟵ CopieDesFichiersDuModeleTest::assertCopieConforme()
4. $this->assertDirectoryExists($copie.'/local/vide') ⟵ CopieDesFichiersDuModeleTest::assertCopieConforme()
5. $this->assertFileDoesNotExist($copie.'/local/ancien.txt') ⟵ CopieDesFichiersDuModeleTest::assertCopieConforme()
6. $this->assertSame(fileperms($modele.'/'.$fichier) & 0777, fileperms($copie.'/'.$fichier) & 0777, "Les droits de « {$fichier} » sont ceux du modèle.") ⟵ CopieDesFichiersDuModeleTest::assertCopieConforme()
7. $this->assertSame(self::aParis('2026-11-10 08:30:00')->getTimestamp(), filemtime($copie.'/racine.txt')) ⟵ CopieDesFichiersDuModeleTest::assertCopieConforme()
8. $this->assertSame('une note privée', File::get($modele.'/local/note.txt')) ⟵ CopieDesFichiersDuModeleTest::assertCopieConforme()
9. $this->assertFileExists($modele.'/racine.txt') ⟵ CopieDesFichiersDuModeleTest::assertCopieConforme()
10. $this->assertCopieConforme()
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_sans_cp_la_copie_se_fait_en_php_avec_les_memes_fichiers`

- **Ligne** : 68
- **Sort** : retirer
- **Module** : 26
- **Clé** : —
- **Données de départ** : préparation : setUp, DataProvider ; aides : `poserLeModele()`, `poserUneAncienneCopie()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `BASE`, `REFERENCE`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (12) :

~~~~~
1. $this->assertSame("%PDF-1.7\nune pièce du modèle\n", File::get($copie.'/local/pieces/facture.pdf')) ⟵ CopieDesFichiersDuModeleTest::assertCopieConforme()
2. $this->assertSame('une note privée', File::get($copie.'/local/note.txt')) ⟵ CopieDesFichiersDuModeleTest::assertCopieConforme()
3. $this->assertSame('à la racine', File::get($copie.'/racine.txt')) ⟵ CopieDesFichiersDuModeleTest::assertCopieConforme()
4. $this->assertDirectoryExists($copie.'/local/vide') ⟵ CopieDesFichiersDuModeleTest::assertCopieConforme()
5. $this->assertFileDoesNotExist($copie.'/local/ancien.txt') ⟵ CopieDesFichiersDuModeleTest::assertCopieConforme()
6. $this->assertSame(fileperms($modele.'/'.$fichier) & 0777, fileperms($copie.'/'.$fichier) & 0777, "Les droits de « {$fichier} » sont ceux du modèle.") ⟵ CopieDesFichiersDuModeleTest::assertCopieConforme()
7. $this->assertSame(self::aParis('2026-11-10 08:30:00')->getTimestamp(), filemtime($copie.'/racine.txt')) ⟵ CopieDesFichiersDuModeleTest::assertCopieConforme()
8. $this->assertSame('une note privée', File::get($modele.'/local/note.txt')) ⟵ CopieDesFichiersDuModeleTest::assertCopieConforme()
9. $this->assertFileExists($modele.'/racine.txt') ⟵ CopieDesFichiersDuModeleTest::assertCopieConforme()
10. $this->assertCopieConforme()
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_copie_ne_demande_aucun_programme_au_systeme`

- **Ligne** : 84
- **Sort** : retirer
- **Module** : 26
- **Clé** : —
- **Données de départ** : préparation : setUp ; aides : `poserLeModele()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `BASE`, `REFERENCE`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (12) :

~~~~~
1. $this->assertSame("%PDF-1.7\nune pièce du modèle\n", File::get($copie.'/local/pieces/facture.pdf')) ⟵ CopieDesFichiersDuModeleTest::assertCopieConforme()
2. $this->assertSame('une note privée', File::get($copie.'/local/note.txt')) ⟵ CopieDesFichiersDuModeleTest::assertCopieConforme()
3. $this->assertSame('à la racine', File::get($copie.'/racine.txt')) ⟵ CopieDesFichiersDuModeleTest::assertCopieConforme()
4. $this->assertDirectoryExists($copie.'/local/vide') ⟵ CopieDesFichiersDuModeleTest::assertCopieConforme()
5. $this->assertFileDoesNotExist($copie.'/local/ancien.txt') ⟵ CopieDesFichiersDuModeleTest::assertCopieConforme()
6. $this->assertSame(fileperms($modele.'/'.$fichier) & 0777, fileperms($copie.'/'.$fichier) & 0777, "Les droits de « {$fichier} » sont ceux du modèle.") ⟵ CopieDesFichiersDuModeleTest::assertCopieConforme()
7. $this->assertSame(self::aParis('2026-11-10 08:30:00')->getTimestamp(), filemtime($copie.'/racine.txt')) ⟵ CopieDesFichiersDuModeleTest::assertCopieConforme()
8. $this->assertSame('une note privée', File::get($modele.'/local/note.txt')) ⟵ CopieDesFichiersDuModeleTest::assertCopieConforme()
9. $this->assertFileExists($modele.'/racine.txt') ⟵ CopieDesFichiersDuModeleTest::assertCopieConforme()
10. $this->assertCopieConforme()
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_modele_sans_dossier_donne_une_copie_vide`

- **Ligne** : 99
- **Sort** : retirer
- **Module** : 26
- **Clé** : —
- **Données de départ** : préparation : setUp ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `BASE`, `REFERENCE`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (4) :

~~~~~
1. $this->assertDirectoryExists(DossiersDeLaDemonstration::dUneCopie(self::REFERENCE))
2. $this->assertSame([], File::allFiles(DossiersDeLaDemonstration::dUneCopie(self::REFERENCE)))
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_lien_symbolique_dans_le_modele_est_refuse_avant_toute_copie`

- **Ligne** : 118
- **Sort** : retirer
- **Module** : 26
- **Clé** : —
- **Données de départ** : préparation : setUp, DataProvider ; aides : `poserLeModele()`, `poserUnLienSymbolique()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `BASE`, `REFERENCE`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (6) :

~~~~~
1. $this->markTestSkipped('Les liens symboliques ne se créent pas sans droits d\'administrateur sous Windows : le test de leur refus ne se rejoue pas.') ⟵ CopieDesFichiersDuModeleTest::poserUnLienSymbolique()
2. $this->fail('Un modèle qui porte un lien symbolique ne se recopie pas.')
3. $this->assertSame(sprintf(DossiersDeLaDemonstration::MESSAGE_LIEN_DANS_LE_MODELE, str_replace('/', DIRECTORY_SEPARATOR, $place)), $refus->getMessage())
4. $this->assertDirectoryDoesNotExist(DossiersDeLaDemonstration::dUneCopie(self::REFERENCE))
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_dossier_de_modele_qui_est_un_lien_symbolique_est_refuse`

- **Ligne** : 142
- **Sort** : retirer
- **Module** : 26
- **Clé** : —
- **Données de départ** : préparation : setUp ; aides : `poserUnLienSymbolique()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `BASE`, `REFERENCE`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (6) :

~~~~~
1. $this->markTestSkipped('Les liens symboliques ne se créent pas sans droits d\'administrateur sous Windows : le test de leur refus ne se rejoue pas.') ⟵ CopieDesFichiersDuModeleTest::poserUnLienSymbolique()
2. $this->fail('Un dossier de modèle qui est un lien symbolique ne se recopie pas.')
3. $this->assertSame(sprintf(DossiersDeLaDemonstration::MESSAGE_LIEN_DANS_LE_MODELE, self::BASE), $refus->getMessage())
4. $this->assertDirectoryDoesNotExist(DossiersDeLaDemonstration::dUneCopie(self::REFERENCE))
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
