# `tests/Feature/Filament/FichesAUneCleIllisibleTest.php`

- **Sort du fichier** : adapter
- **Module** : tests généraux (4)
- **Objet** : Désignation des fiches, pages refusées, ressources servies par PILIQI.
- **Tests** : 4 ; **assertions** (développées dans les aides) : 22 ; sorts : adapter 4

## `test_chaque_fiche_du_magasin_a_une_cle_illisible_repond_404`

- **Ligne** : 33
- **Sort** : adapter
- **Module** : tests généraux
- **Clé** : `tests/Feature/Socle/PagesRefuseesTest` · `test_fiche_d_un_autre_etablissement_page_introuvable`
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->essayerChaqueFiche('app')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame(13, $this->essayerChaqueFiche('app'))
3. $this->assertSame(404, $reponse->status(), "{$ressource} avec la clé « {$cle} » : {$reponse->status()}") ⟵ FichesAUneCleIllisibleTest::essayerChaqueFiche()
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_chaque_fiche_de_l_espace_de_la_societe_a_une_cle_illisible_repond_404`

- **Ligne** : 41
- **Sort** : adapter
- **Module** : tests généraux
- **Clé** : `tests/Feature/Socle/PagesRefuseesTest` · `test_locataire_d_une_autre_societe_comme_un_locataire_inexistant`
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->essayerChaqueFiche('societe')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame(4, $this->essayerChaqueFiche('societe'))
3. $this->assertSame(404, $reponse->status(), "{$ressource} avec la clé « {$cle} » : {$reponse->status()}") ⟵ FichesAUneCleIllisibleTest::essayerChaqueFiche()
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_chaque_fiche_de_l_espace_du_cabinet_a_une_cle_illisible_repond_404`

- **Ligne** : 50
- **Sort** : adapter
- **Module** : tests généraux
- **Clé** : `tests/Feature/Socle/PagesRefuseesTest` · `test_fiche_d_un_autre_etablissement_page_introuvable`
- **Données de départ** : aides : `ouvrirUnCabinet()`, `proprietaireDuCabinet()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->essayerChaqueFiche('cabinet')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertSame(3, $this->essayerChaqueFiche('cabinet'))
4. $this->assertSame(404, $reponse->status(), "{$ressource} avec la clé « {$cle} » : {$reponse->status()}") ⟵ FichesAUneCleIllisibleTest::essayerChaqueFiche()
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_cle_lisible_ouvre_la_fiche_et_celle_d_une_autre_societe_reste_introuvable`

- **Ligne** : 63
- **Sort** : adapter
- **Module** : tests généraux
- **Clé** : `tests/Feature/Socle/PagesRefuseesTest` · `test_fiche_d_un_autre_etablissement_page_introuvable`
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->get(MembreResource::getUrl('view', ['record' => $proprietaire]))` ; `$this->get(MembreResource::getUrl('view', ['record' => $this->proprietaireDe($ailleurs)]))`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
3. ->assertOk()
4. ->assertNotFound()
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
