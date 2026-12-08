# `tests/Feature/Filament/RequetesRefuseesTest.php`

- **Sort du fichier** : adapter
- **Module** : tests généraux (13)
- **Objet** : Désignation des fiches, pages refusées, ressources servies par PILIQI.
- **Tests** : 13 ; **assertions** (développées dans les aides) : 80 ; sorts : adapter 13

## `test_chaque_panneau_pose_l_avis_en_francais_des_requetes_refusees`

- **Ligne** : 63
- **Sort** : adapter
- **Module** : tests généraux
- **Clé** : `tests/Feature/Socle/ErreursMetierTest` · `test_refus_metier_en_alerte_francaise_dans_chaque_panneau`
- **Données de départ** : préparation : DataProvider ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->get($adresse)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ RequetesRefuseesTest::dansUnMagasin() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ RequetesRefuseesTest::dansLEspaceDUneSociete() → TestCase::ouvrirUneSociete()
3. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ RequetesRefuseesTest::dansLEspaceDUnCabinet() → TestCase::ouvrirUnCabinet()
4. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ RequetesRefuseesTest::dansLEspaceDUnCabinet() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
5. $this->assertStringContainsString(view('filament.requete-refusee')->render(), $page->assertOk()->getContent())
6. $page->assertOk()
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_avis_ne_prend_jamais_le_focus_ni_ne_recharge_la_page_et_reste_tel_quel`

- **Ligne** : 83
- **Sort** : adapter
- **Module** : tests généraux
- **Clé** : `tests/Feature/Socle/PagesRefuseesTest` · `test_fiche_d_un_autre_etablissement_page_introuvable`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `TITRE_404`, `TITRE_419`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->markTestSkipped('Node.js est absent : le script de l\'avis ne se rejoue pas.') ⟵ RequetesRefuseesTest::rejouerLAvis()
2. $this->assertTrue($rejeu->successful(), $rejeu->errorOutput()) ⟵ RequetesRefuseesTest::rejouerLAvis()
3. $this->assertSame(['empeche' => true, 'avis' => 1, 'place' => 'page', 'titre' => self::TITRE_404, 'boutons' => ['Recharger la page', 'Fermer'], 'focus' => 'champ', 'rechargements' => 0,], Arr::except($constats[0], 'numero'))
4. $this->assertSame([1, $constats[0]['numero'], self::TITRE_404, 'champ', 0], [$constats[1]['avis'], $constats[1]['numero'], $constats[1]['titre'], $constats[1]['focus'], $constats[1]['rechargements']])
5. $this->assertSame([1, $constats[0]['numero'], self::TITRE_419, 'champ', 0], [$constats[2]['avis'], $constats[2]['numero'], $constats[2]['titre'], $constats[2]['focus'], $constats[2]['rechargements']])
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_avis_ferme_ne_revient_que_pour_un_autre_motif_ou_un_geste_de_la_personne`

- **Ligne** : 110
- **Sort** : adapter
- **Module** : tests généraux
- **Clé** : `tests/Feature/Socle/PagesRefuseesTest` · `test_locataire_d_une_autre_societe_comme_un_locataire_inexistant`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `TITRE_404`, `TITRE_419`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->markTestSkipped('Node.js est absent : le script de l\'avis ne se rejoue pas.') ⟵ RequetesRefuseesTest::rejouerLAvis()
2. $this->assertTrue($rejeu->successful(), $rejeu->errorOutput()) ⟵ RequetesRefuseesTest::rejouerLAvis()
3. $this->assertSame([[1, self::TITRE_404], [0, null], [0, null], [1, self::TITRE_419], [0, null], [0, null], [1, self::TITRE_419]], array_map(fn (array $constat): array => [$constat['avis'], $constat['titre']], $constats),)
4. $this->assertTrue($constats[2]['empeche'])
5. $this->assertTrue($constats[5]['empeche'])
6. $this->assertSame(['champ'], array_values(array_unique(array_column($constats, 'focus'))))
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_dans_une_fenetre_ouverte_l_avis_se_place_sous_son_verrou_de_focus`

- **Ligne** : 137
- **Sort** : adapter
- **Module** : tests généraux
- **Clé** : `tests/Feature/Socle/PagesRefuseesTest` · `test_locataire_d_une_autre_societe_comme_un_locataire_inexistant`
- **Entrée à créer** : `tests/Feature/Filament/RequetesRefuseesTest` · `test_dans_une_fenetre_ouverte_l_avis_se_place_sous_son_verrou_de_focus` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->markTestSkipped('Node.js est absent : le script de l\'avis ne se rejoue pas.') ⟵ RequetesRefuseesTest::rejouerLAvis()
2. $this->assertTrue($rejeu->successful(), $rejeu->errorOutput()) ⟵ RequetesRefuseesTest::rejouerLAvis()
3. $this->assertSame([1, 'fenetre', 'ligne de la fenêtre'], [$constats[1]['avis'], $constats[1]['place'], $constats[1]['focus']])
4. $this->assertSame([1, 'page', 'champ', $constats[1]['numero']], [$constats[3]['avis'], $constats[3]['place'], $constats[3]['focus'], $constats[3]['numero']])
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_autre_erreur_garde_le_comportement_de_livewire`

- **Ligne** : 154
- **Sort** : adapter
- **Module** : tests généraux
- **Clé** : `tests/Feature/Socle/ErreursMetierTest` · `test_erreur_technique_jamais_montree`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->markTestSkipped('Node.js est absent : le script de l\'avis ne se rejoue pas.') ⟵ RequetesRefuseesTest::rejouerLAvis()
2. $this->assertTrue($rejeu->successful(), $rejeu->errorOutput()) ⟵ RequetesRefuseesTest::rejouerLAvis()
3. $this->assertSame([false, 0], [$constats[0]['empeche'], $constats[0]['avis']])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_formulaire_au_jeton_perime_montre_la_page_expiree_en_francais_qui_recharge_le_formulaire`

- **Ligne** : 163
- **Sort** : adapter
- **Module** : tests généraux
- **Clé** : `tests/Feature/Socle/ErreursMetierTest` · `test_refus_metier_en_alerte_francaise_dans_chaque_panneau`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `JETON_PERIME`.
- **Geste** : `$this->get(route('code.afficher'))` ; `$this->post(route('code.saisir'), ['_token' => self::JETON_PERIME, 'siren' => '732829320', 'code' => 'ABCD-EFGH-JKLM'])`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (9) :

~~~~~
1. ->assertOk()
2. $reponse->assertStatus(419)
3. ->assertSee('Page expirée')
4. ->assertSee('votre envoi n\'a pas été enregistré')
5. ->assertSee('<a class="bouton" href="'.route('code.afficher').'">Recharger la page</a>', false)
6. ->assertDontSee('Page Expired')
7. Log::shouldNotHaveReceived('warning')
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_formulaire_envoye_sous_la_page_qui_l_affiche_recharge_cette_page`

- **Ligne** : 179
- **Sort** : adapter
- **Module** : tests généraux
- **Clé** : `tests/Feature/Socle/PagesRefuseesTest` · `test_fiche_d_un_autre_etablissement_page_introuvable`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `JETON_PERIME`.
- **Geste** : `$this->post(route('cabinets.invitation.refuser', ['jeton' => $jeton]), ['_token' => self::JETON_PERIME])`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (4) :

~~~~~
1. $reponse->assertStatus(419)
2. ->assertSee('<a class="bouton" href="'.route('cabinets.invitation.afficher', ['jeton' => $jeton]).'">Recharger la page</a>', false)
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_envoi_sans_aucune_page_sur_son_chemin_renvoie_a_l_accueil`

- **Ligne** : 190
- **Sort** : adapter
- **Module** : tests généraux
- **Clé** : `tests/Feature/Socle/PagesRefuseesTest` · `test_fiche_d_un_autre_etablissement_page_introuvable`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `JETON_PERIME`.
- **Geste** : `$this->post('/livewire/update', ['_token' => self::JETON_PERIME])`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (4) :

~~~~~
1. $reponse->assertStatus(419)
2. ->assertSee('<a class="bouton" href="'.url('/').'">Recharger la page</a>', false)
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_419_de_livewire_s_inscrit_au_journal_avec_le_nom_de_ses_composants`

- **Ligne** : 205
- **Sort** : adapter
- **Module** : tests généraux
- **Clé** : `tests/Feature/Socle/ErreursMetierTest` · `test_erreur_technique_jamais_montree`
- **Données de départ** : aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($this->responsableDeTest($magasin))`.
- **Geste** : `app(ComponentRegistry::class)` ; `$this->get(DevisResource::getUrl('create', tenant: $magasin))` ; `$this->withHeaders(['X-Livewire' => 'true'])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->fail("Aucun composant {$nomDuComposant} dans la page.") ⟵ TestCase::instantaneLivewire()
3. $reponse->assertStatus(419)
4. Log::shouldHaveReceived('warning')->once()->with(ReponseAUnePageExpiree::MESSAGE_DU_JOURNAL, ['classe' => LivewireReleaseTokenMismatchException::class, 'cause' => null, 'nombre_de_composants' => 2, 'composants' => [$page, '?'],])
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_refus_du_jeton_d_une_requete_livewire_s_inscrit_au_journal_avec_sa_cause`

- **Ligne** : 233
- **Sort** : adapter
- **Module** : tests généraux
- **Clé** : `tests/Feature/Socle/ErreursMetierTest` · `test_refus_metier_en_alerte_francaise_dans_chaque_panneau`
- **Données de départ** : aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($this->responsableDeTest($magasin))`.
- **Geste** : `app(ComponentRegistry::class)` ; `$this->get(DevisResource::getUrl('create', tenant: $magasin))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->fail("Aucun composant {$nomDuComposant} dans la page.") ⟵ TestCase::instantaneLivewire()
3. $reponse->assertStatus(419)
4. Log::shouldHaveReceived('warning')->once()->with(ReponseAUnePageExpiree::MESSAGE_DU_JOURNAL, ['classe' => HttpException::class, 'cause' => TokenMismatchException::class, 'nombre_de_composants' => 1, 'composants' => [$page],])
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_instantane_qui_n_est_pas_une_chaine_garde_le_refus_et_s_inscrit_sans_nom`

- **Ligne** : 258
- **Sort** : adapter
- **Module** : tests généraux
- **Clé** : `tests/Feature/Socle/ErreursMetierTest` · `test_refus_metier_en_alerte_francaise_dans_chaque_panneau`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `JETON_PERIME`.
- **Geste** : `$this->withHeaders(['X-Livewire' => 'true'])`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (4) :

~~~~~
1. $reponse->assertStatus(419)
2. Log::shouldHaveReceived('warning')->once()->with(ReponseAUnePageExpiree::MESSAGE_DU_JOURNAL, ['classe' => HttpException::class, 'cause' => TokenMismatchException::class, 'nombre_de_composants' => 4, 'composants' => ['?'],])
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_journal_d_un_419_de_livewire_reste_borne_quel_que_soit_le_nombre_de_composants`

- **Ligne** : 284
- **Sort** : adapter
- **Module** : tests généraux
- **Clé** : `tests/Feature/Socle/ErreursMetierTest` · `test_erreur_technique_jamais_montree`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `JETON_PERIME`.
- **Geste** : `$this->withHeaders(['X-Livewire' => 'true'])`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (4) :

~~~~~
1. $reponse->assertStatus(419)
2. Log::shouldHaveReceived('warning')->once()->with(ReponseAUnePageExpiree::MESSAGE_DU_JOURNAL, ['classe' => HttpException::class, 'cause' => TokenMismatchException::class, 'nombre_de_composants' => 1000, 'composants' => ['composant-0', 'composant-1', 'composant-2', 'composant-3', 'composant-4'],])
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_page_d_un_magasin_que_le_compte_connecte_n_ouvre_pas_reste_introuvable_en_francais`

- **Ligne** : 310
- **Sort** : adapter
- **Module** : tests généraux
- **Clé** : `tests/Feature/Socle/PagesRefuseesTest` · `test_fiche_d_un_autre_etablissement_page_introuvable`
- **Données de départ** : aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($this->responsableDeTest($second))`.
- **Geste** : `$this->get(DevisResource::getUrl('create', tenant: $premier))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
3. $reponse->assertNotFound()
4. ->assertSee('Page introuvable')
5. ->assertSee('<a class="bouton" href="'.url('/').'">Revenir à l\'accueil</a>', false)
6. ->assertDontSee('Ma Boutique')
7. ->assertDontSee('Not Found')
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
