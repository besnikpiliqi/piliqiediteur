# `tests/Feature/Fichiers/EnvoisTemporairesTest.php`

- **Sort du fichier** : adapter
- **Module** : 1 (4)
- **Objet** : Fichiers reçus et PDF produits par PILIQI.
- **Tests** : 4 ; **assertions** (développées dans les aides) : 23 ; sorts : adapter 2, garder 2

## `test_les_envois_temporaires_restent_sur_le_disque_prive_jamais_servi`

- **Ligne** : 33
- **Sort** : garder
- **Module** : 1
- **Clé** : `tests/Feature/Fichiers/FichiersRecusTest` · `test_type_lu_dans_le_contenu_et_nom_reecrit`
- **Entrée à créer** : `tests/Feature/Fichiers/EnvoisTemporairesTest` · `test_les_envois_temporaires_restent_sur_le_disque_prive_jamais_servi` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (6) :

~~~~~
1. $this->assertSame('local', config('livewire.temporary_file_upload.disk'))
2. $this->assertSame([storage_path('app/private'), false], [config('filesystems.disks.local.root'), config('filesystems.disks.local.serve')])
3. $this->assertFalse(Route::has('storage.local'), 'Aucune adresse ne sert le disque privé.')
4. $this->assertFalse(Route::has('storage.local.upload'), 'Aucune adresse n\'écrit sur le disque privé.')
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_serveur_refuse_un_envoi_qui_n_est_ni_un_pdf_ni_une_photo`

- **Ligne** : 46
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Fichiers/FichiersRecusTest` · `test_pdf_actif_refuse_avec_un_message`
- **Données de départ** : aides : `membre()`, `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($this->membre($this->ouvrirUneSociete(), RoleMagasin::Responsable))`.
- **Geste** : `$this->envoyer([$this->fichier($nom, $contenu)])` ; `$this->envoyer([ $this->fichier('facture.pdf', FichiersDeTest::pdf()), $this->fichier('photo.jpg', FichiersDeTest::jpeg()), $this->fichier('photo.png…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertUnprocessable()
3. ->assertJsonValidationErrors(['files.0'])
4. $this->assertSame([], Storage::disk(FileUploadConfiguration::disk())->allFiles())
5. ->assertOk()
6. ->assertJsonCount(3, 'paths')
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_serveur_refuse_un_envoi_de_plus_de_10_mo`

- **Ligne** : 70
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Fichiers/FichiersRecusTest` · `test_pdf_actif_refuse_avec_un_message`
- **Données de départ** : aides : `membre()`, `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($this->membre($this->ouvrirUneSociete(), RoleMagasin::Responsable))`.
- **Geste** : `$this->envoyer([$this->fichier('facture.pdf', FichiersDeTest::pdfDeTaille(10 * 1024 * 1024 + 1024))])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertUnprocessable()
3. ->assertJsonValidationErrors(['files.0'])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_apercu_n_est_servi_que_pour_une_photo`

- **Ligne** : 84
- **Sort** : garder
- **Module** : 1
- **Clé** : `tests/Feature/Fichiers/FichiersRecusTest` · `test_photo_de_facture_rangee_dans_un_pdf`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `(new TemporaryUploadedFile('photo.png', FileUploadConfiguration::disk()))` ; `(new TemporaryUploadedFile('photo.jpg', FileUploadConfiguration::disk()))`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (4) :

~~~~~
1. $this->assertSame([false, true, true], [$pdf->isPreviewable(), (new TemporaryUploadedFile('photo.png', FileUploadConfiguration::disk()))->isPreviewable(), (new TemporaryUploadedFile('photo.jpg', FileUploadConfiguration::disk()))->isPreviewable(),])
2. $this->expectException(FileNotPreviewableException::class)
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
