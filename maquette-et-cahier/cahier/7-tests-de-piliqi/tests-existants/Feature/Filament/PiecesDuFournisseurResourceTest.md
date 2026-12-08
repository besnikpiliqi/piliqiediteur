# `tests/Feature/Filament/PiecesDuFournisseurResourceTest.php`

- **Sort du fichier** : adapter
- **Module** : 5 (10)
- **Objet** : Écrans des produits, des achats et du stock.
- **Tests** : 10 ; **assertions** (développées dans les aides) : 102 ; sorts : adapter 10

## `test_le_formulaire_exige_la_date_et_joint_les_pieces_deposees`

- **Ligne** : 67
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Produit`, `Fournisseur` ; aides : `ouvrirUneSociete()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($this->responsable)`.
- **Geste** : `Livewire::test(CreateFactureAchat::class)` ; `->fillForm($formulaire)` ; `->call('create')` ; `->fillForm([...$formulaire, 'date_facture' => '2026-02-27', 'pieces' => [UploadedFile::fake()->createWithContent('facture-812.pdf', FichiersDeTest::p…` ; `Livewire::test(EditFactureAchat::class, ['record' => $factureAchat->getRouteKey()])` ; `->fillForm(['pieces' => [UploadedFile::fake()->createWithContent('page-2.jpg', FichiersDeTest::jpeg())]])` ; `->call('save')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. ->assertHasFormErrors(['date_facture' => 'required'])
3. $this->assertSame(0, FactureAchat::query()->count())
4. ->assertHasNoFormErrors()
5. $this->assertSame(['2026-02-27', false], [$factureAchat->date_facture, $factureAchat->piece_manquante])
6. $this->assertSame(['facture-812.pdf', hash('sha256', FichiersDeTest::pdf())], [$factureAchat->pieces()->sole()->nom, $factureAchat->pieces()->sole()->empreinte])
7. ->assertHasNoFormErrors()
8. $this->assertSame(['facture-812.pdf', 'page-2.jpg'], $factureAchat->pieces()->pluck('nom')->all())
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_fichier_refuse_garde_la_saisie_et_ne_cree_rien`

- **Ligne** : 95
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Produit`, `Fournisseur` ; aides : `ouvrirUneSociete()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($this->responsable)`.
- **Geste** : `Livewire::test(CreateFactureAchat::class)` ; `->fillForm([ 'fournisseur_id' => Fournisseur::factory()->create()->id, 'date_facture' => '2026-02-27', 'lignes' => [['produit_id' => $produit->id, 'd…` ; `->call('create')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. ->assertNotified(RaisonDuRefus::Type->message('facture.pdf'))
3. $this->assertSame([0, 0], [FactureAchat::query()->count(), PieceDuFournisseur::query()->count()])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_liste_marque_et_filtre_les_pieces_manquantes_et_a_faire_les_rappelle`

- **Ligne** : 112
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($this->responsable)` ; `$this->actingAs($vendeur)`.
- **Geste** : `$this->saisir([])` ; `$this->saisir([new PieceDeposee('facture.pdf', FichiersDeTest::pdf())])` ; `Livewire::test(ListFacturesAchat::class)` ; `Livewire::test(AFaireApercu::class)` ; `app(ValiderFactureAchatAction::class)` ; `->handle($this->responsable, $avecPiece)` ; `Livewire::test(ListAvoirsFournisseur::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (15) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. ->assertCanSeeTableRecords([$sansPiece, $avecPiece])
3. ->assertTableColumnStateSet('pieces_count', 'Manquante', $sansPiece->getKey())
4. ->assertTableColumnStateSet('pieces_count', '1 pièce', $avecPiece->getKey())
5. ->assertCanSeeTableRecords([$sansPiece])
6. ->assertCanNotSeeTableRecords([$avecPiece])
7. ->assertSeeText('À faire')
8. ->assertSeeText('1 facture d\'achat attend la pièce du fournisseur.')
9. ->assertSee(FactureAchatResource::getUrl('view', ['record' => $sansPiece]), false)
10. ->assertCanSeeTableRecords([$avoir])
11. ->assertSeeText('1 avoir fournisseur attend la note d\'avoir du fournisseur.')
12. ->assertDontSeeText('pièce du fournisseur')
13. ->assertDontSeeText('note d\'avoir du fournisseur')
14. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
15. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_fiche_ajoute_une_piece_et_sur_un_brouillon_la_remplace_ou_la_retire`

- **Ligne** : 139
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($this->responsable)`.
- **Geste** : `$this->saisir([new PieceDeposee('mauvaise.pdf', FichiersDeTest::pdf())])` ; `Livewire::test(ViewFactureAchat::class, ['record' => $brouillon->getRouteKey()])` ; `->callAction('remplacer_une_piece', ['piece' => $piece->uuid, 'pieces' => [UploadedFile::fake()->createWithContent('bonne.jpg', FichiersDeTest::jpeg(…` ; `->callAction('retirer_une_piece', ['piece' => $brouillon->pieces()->sole()->uuid])` ; `app(ValiderFactureAchatAction::class)` ; `->handle($this->responsable, $brouillon)` ; `Livewire::test(ViewFactureAchat::class, ['record' => $validee->getRouteKey()])` ; `->callAction('ajouter_des_pieces', ['pieces' => [UploadedFile::fake()->createWithContent('facture.pdf', FichiersDeTest::pdf())]])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (14) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. ->assertSeeText('mauvaise.pdf')
3. ->assertSee(FactureAchatResource::adresseDeLaPiece($piece), false)
4. ->assertNotified('Pièce remplacée.')
5. $this->assertSame(['bonne.jpg'], $brouillon->pieces()->pluck('nom')->all())
6. ->assertNotified('Pièce retirée.')
7. $this->assertTrue($brouillon->refresh()->piece_manquante)
8. ->assertSeeText(FactureAchatResource::PIECE_MANQUANTE)
9. ->assertActionHidden('retirer_une_piece')
10. ->assertActionHidden('remplacer_une_piece')
11. ->assertNotified('Pièce jointe.')
12. $this->assertFalse($validee->refresh()->piece_manquante)
13. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
14. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_fenetre_de_l_avoir_joint_sa_note_et_la_fiche_de_l_avoir_en_ajoute`

- **Ligne** : 166
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($this->responsable)`.
- **Geste** : `app(ValiderFactureAchatAction::class)` ; `->handle($this->responsable, $this->saisir([new PieceDeposee('facture.pdf', FichiersDeTest::pdf())]))` ; `$this->saisir([new PieceDeposee('facture.pdf', FichiersDeTest::pdf())])` ; `Livewire::test(ViewFactureAchat::class, ['record' => $factureAchat->getRouteKey()])` ; `->mountAction('creer_avoir_fournisseur')` ; `->set('mountedActionsData.0.lignes.'.array_key_first($fiche->get('mountedActionsData.0.lignes')).'.quantite', 1)` ; `->callMountedAction()` ; `Livewire::test(ViewAvoirFournisseur::class, ['record' => $avoir->getRouteKey()])` ….
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. ->assertHasNoActionErrors()
3. $this->assertSame([false, ['note-av9.jpg']], [$avoir->piece_manquante, $avoir->pieces()->pluck('nom')->all()])
4. ->assertSeeText('note-av9.jpg')
5. ->assertNotified('Pièce jointe.')
6. $this->assertSame(2, $avoir->pieces()->count())
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_fenetre_de_l_avoir_renvoyee_avec_sa_note_apres_une_reponse_perdue_rend_l_avoir_deja_emis`

- **Ligne** : 186
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($this->responsable)`.
- **Geste** : `app(ValiderFactureAchatAction::class)` ; `->handle($this->responsable, $this->saisir([new PieceDeposee('facture.pdf', FichiersDeTest::pdf())]))` ; `$this->saisir([new PieceDeposee('facture.pdf', FichiersDeTest::pdf())])` ; `Livewire::test(ViewFactureAchat::class, ['record' => $factureAchat->getRouteKey()])` ; `->mountAction('creer_avoir_fournisseur')` ; `->set('mountedActionsData.0.lignes.'.array_key_first($fiche->get('mountedActionsData.0.lignes')).'.quantite', 1)` ; `->callMountedAction()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. ->assertHasNoActionErrors()
3. $fiche->assertNotified("Avoir fournisseur {$avoir->numero} émis.")
4. ->assertHasNoActionErrors()
5. ->assertNotified("Avoir fournisseur {$avoir->numero} émis.")
6. $this->assertSame(1, AvoirFournisseur::query()->count())
7. $this->assertSame(['note-av9.jpg'], $avoir->pieces()->pluck('nom')->all())
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_gestes_de_la_fiche_ne_s_offrent_qu_a_qui_saisit_les_achats`

- **Ligne** : 205
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($this->responsable)` ; `$this->actingAs($this->membre($this->magasin, RoleMagasin::Vendeur, [PermissionRegistry::FACTURE_AC…`.
- **Geste** : `$this->saisir([new PieceDeposee('facture.pdf', FichiersDeTest::pdf())])` ; `Livewire::test(ViewFactureAchat::class, ['record' => $brouillon->getRouteKey()])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. ->assertSeeText('facture.pdf')
3. ->assertActionHidden('ajouter_des_pieces')
4. ->assertActionHidden('retirer_une_piece')
5. ->assertActionHidden('remplacer_une_piece')
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_piece_se_telecharge_telle_que_deposee_pour_qui_voit_son_document`

- **Ligne** : 223
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($this->responsable)`.
- **Geste** : `$this->saisir([new PieceDeposee('Facture Grossiste.bat', FichiersDeTest::pdf())])` ; `$this->get(FactureAchatResource::adresseDeLaPiece($piece))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $reponse->assertOk()
3. ->assertDownload('Facture Grossiste.pdf')
4. $this->assertSame(FichiersDeTest::pdf(), $reponse->getContent())
5. $this->assertSame(['application/pdf', 'nosniff'], [$reponse->headers->get('Content-Type'), $reponse->headers->get('X-Content-Type-Options')])
6. $this->assertStringContainsString('no-store', (string) $reponse->headers->get('Cache-Control'))
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_piece_telechargee_porte_les_en_tetes_d_un_fichier_recu`

- **Ligne** : 242
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($this->responsable)`.
- **Geste** : `$this->saisir([new PieceDeposee('photo.jpg', FichiersDeTest::jpeg())])` ; `$this->get(FactureAchatResource::adresseDeLaPiece($piece))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (12) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $reponse->assertOk()
3. ->assertHeader('Content-Type', 'image/jpeg')
4. ->assertHeader('Content-Disposition', 'attachment; filename=photo.jpg')
5. ->assertHeader('X-Content-Type-Options', 'nosniff')
6. ->assertHeader('Content-Security-Policy', "sandbox; default-src 'none'")
7. ->assertHeader('Cache-Control', 'no-store, private')
8. ->assertHeader('Cross-Origin-Resource-Policy', 'same-origin')
9. ->assertHeader('X-Frame-Options', 'DENY')
10. ->assertHeader('Cross-Origin-Opener-Policy', 'same-origin')
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_adresse_d_une_piece_est_refusee_hors_de_son_magasin_ou_sans_le_droit_de_voir_les_achats`

- **Ligne** : 259
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `membre()`, `ouvrirUnAutreMagasin()`, `proprietaireDe()`, `collaborateurDuCabinetLie()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($this->responsable)`.
- **Geste** : `$this->saisir([new PieceDeposee('facture.pdf', FichiersDeTest::pdf())])` ; `$this->telechargerEnTantQue($proprietaire, route('filament.app.pieces-du-fournisseur.telecharger', ['tenant' => $autre, 'piece' => $piece]))` ; `$this->telechargerEnTantQue($proprietaire, route('filament.app.pieces-du-fournisseur.telecharger', ['tenant' => $this->magasin, 'piece' => 'a3c8f0c4-…` ; `$this->telechargerEnTantQue($proprietaire, route('filament.app.pieces-du-fournisseur.telecharger', ['tenant' => $this->magasin, 'piece' => '1']))` ; `$this->telechargerEnTantQue($this->membre($autre, RoleMagasin::Responsable), $adresse)` ; `$this->telechargerEnTantQue($this->membre($this->magasin, RoleMagasin::Vendeur), $adresse)` ; `$this->telechargerEnTantQue($this->proprietaireDe($etranger), $adresse)` ; `app(TenantContext::class)` ….
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (14) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. ->assertNotFound()
3. ->assertNotFound()
4. ->assertNotFound()
5. ->assertNotFound()
6. ->assertForbidden()
7. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
8. ->assertNotFound()
9. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet()
10. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
11. ->assertOk()
12. ->assertOk()
13. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
14. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
