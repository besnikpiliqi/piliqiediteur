# `tests/Feature/Achats/PiecesDuFournisseurTest.php`

- **Sort du fichier** : adapter
- **Module** : 5 (18)
- **Objet** : Achats, avoirs des fournisseurs et stock.
- **Tests** : 18 ; **assertions** (développées dans les aides) : 166 ; sorts : adapter 18

## `test_une_facture_saisie_a_la_main_exige_la_date_de_la_facture_du_fournisseur`

- **Ligne** : 66
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->saisir([], ['date_facture' => null])` ; `$this->saisir([], ['source' => SourceFactureAchat::Api, 'date_facture' => null])` ; `$this->saisir([], ['date_facture' => '2026-02-27'])` ; `app(ModifierFactureAchatAction::class)` ; `->handle(self::auteur(), $saisie, $saisie->fournisseur, [$this->ligne()], ['date_facture' => null])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->fail('Une facture saisie à la main sans la date de la facture du fournisseur est refusée.')
3. $this->assertSame(FactureAchat::REFUS_SANS_DATE, $refus->getMessage())
4. $this->assertSame(0, FactureAchat::query()->count())
5. $this->assertNull($parLApi->date_facture)
6. $this->assertSame('2026-02-27', $saisie->date_facture)
7. $this->expectExceptionMessage(FactureAchat::REFUS_SANS_DATE)
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_piece_pdf_se_joint_a_la_saisie_rangee_par_magasin_avec_son_nom_reecrit_et_son_empreinte`

- **Ligne** : 91
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->saisir([new PieceDeposee('C:\\Factures\\Grossiste du Nord n°812.PDF', FichiersDeTest::pdf())])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertSame(['Grossiste du Nord n°812.pdf', 'application/pdf', strlen(FichiersDeTest::pdf()), hash('sha256', FichiersDeTest::pdf())], [$piece->nom, $piece->type_mime, $piece->taille, $piece->empreinte])
3. $this->assertMatchesRegularExpression('#^magasin-'.$this->magasin->id.'/[0-9a-f]{32}\.pdf$#', $piece->chemin)
4. $this->assertSame(FichiersDeTest::pdf(), Storage::disk(PiecesDuFournisseur::DISQUE)->get($piece->chemin))
5. $this->assertSame(self::auteur()->id, (int) $piece->ajoutee_par)
6. $this->assertFalse($factureAchat->piece_manquante)
7. $this->assertSame([['document' => ['nature' => 'facture_achat', 'numero' => null, 'numero_fournisseur' => 'F-812'], 'empreinte' => hash('sha256', FichiersDeTest::pdf()), 'empreinte_recue' => hash('sha256', FichiersDeTest::pdf()), 'nom' => 'Grossiste du Nord n°812.pdf', 'nom_recu' => 'C:\\Factures\\Grossiste du Nord n°812.PDF', 'taille_recue' => strlen(FichiersDeTest::pdf()),]], $this->valeursAuditees(ActionAuditee::PieceDuFournisseurJointe))
8. $this->assertSame([], $this->valeursAuditees(ActionAuditee::PieceDuFournisseurManquantePosee))
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_sans_piece_la_facture_s_enregistre_et_se_valide_marquee_jusqu_a_l_ajout_de_la_premiere`

- **Ligne** : 112
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Produit` ; aides : `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->saisir([], [], ['produit_id' => $produit->id, 'quantite' => 4, 'prix_unitaire_ht' => '2.50'])` ; `app(ValiderFactureAchatAction::class)` ; `->handle(self::auteur(), $factureAchat)` ; `app(JoindreDesPiecesAction::class)` ; `->handle(self::auteur(), $validee, [new PieceDeposee('photo.jpg', FichiersDeTest::jpeg())])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertTrue($factureAchat->piece_manquante)
3. $this->assertTrue($validee->refresh()->piece_manquante)
4. $this->assertSame(4, $produit->refresh()->stock_quantite)
5. $this->assertFalse($validee->refresh()->piece_manquante)
6. $this->assertSame([['document' => ['nature' => 'facture_achat', 'numero' => null, 'numero_fournisseur' => 'F-812']]], $this->valeursAuditees(ActionAuditee::PieceDuFournisseurManquantePosee))
7. $this->assertSame([['document' => $designation]], $this->valeursAuditees(ActionAuditee::PieceDuFournisseurManquanteLevee))
8. $this->assertSame('image/jpeg', $validee->pieces()->sole()->type_mime)
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_seuls_un_pdf_une_photo_jpeg_ou_png_sont_admis_d_apres_leur_contenu`

- **Ligne** : 131
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->saisir([new PieceDeposee('scan.jpg', FichiersDeTest::jpeg()), new PieceDeposee('capture.png', FichiersDeTest::png()), new PieceDeposee('factur…` ; `app(JoindreDesPiecesAction::class)` ; `->handle(self::auteur(), $factureAchat, [new PieceDeposee('facture.pdf', 'MZ un programme qui se dit PDF')])` ; `->handle(self::auteur(), $factureAchat, [new PieceDeposee('page.html', '<html><body>%PDF-</body>')])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (12) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertSame(['image/jpeg', 'image/png', 'application/pdf'], $factureAchat->pieces()->pluck('type_mime')->all())
3. $this->assertSame(['jpg', 'png', 'pdf'], $factureAchat->pieces()->get()->map(fn (PieceDuFournisseur $piece): string => pathinfo($piece->chemin, PATHINFO_EXTENSION))->all())
4. $this->fail("Refus attendu : {$message}") ⟵ PiecesDuFournisseurTest::assertRefus()
5. $this->assertSame($message, $refus->getMessage()) ⟵ PiecesDuFournisseurTest::assertRefus()
6. $this->assertRefus(RaisonDuRefus::Type->message('facture.pdf'), fn () => app(JoindreDesPiecesAction::class)->handle(self::auteur(), $factureAchat, [new PieceDeposee('facture.pdf', 'MZ un programme qui se dit PDF')]))
7. $this->fail("Refus attendu : {$message}") ⟵ PiecesDuFournisseurTest::assertRefus()
8. $this->assertSame($message, $refus->getMessage()) ⟵ PiecesDuFournisseurTest::assertRefus()
9. $this->assertRefus(RaisonDuRefus::Type->message('page.html'), fn () => app(JoindreDesPiecesAction::class)->handle(self::auteur(), $factureAchat, [new PieceDeposee('page.html', '<html><body>%PDF-</body>')]))
10. $this->assertSame(3, $factureAchat->pieces()->count())
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_piece_vide_ou_de_plus_de_10_mo_est_refusee_et_rien_ne_reste`

- **Ligne** : 143
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->saisir([new PieceDeposee('vide.pdf', '')])` ; `$this->saisir([new PieceDeposee('bonne.pdf', FichiersDeTest::pdf()), new PieceDeposee('enorme.pdf', FichiersDeTest::pdf().str_repeat('x', ControleDes…` ; `$this->saisir([new PieceDeposee('pile.pdf', FichiersDeTest::pdfDeTaille(ControleDesFichiers::TAILLE_MAXIMALE_EN_OCTETS))])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (12) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->fail("Refus attendu : {$message}") ⟵ PiecesDuFournisseurTest::assertRefus()
3. $this->assertSame($message, $refus->getMessage()) ⟵ PiecesDuFournisseurTest::assertRefus()
4. $this->assertRefus(RaisonDuRefus::Vide->message('vide.pdf'), fn () => $this->saisir([new PieceDeposee('vide.pdf', '')]))
5. $this->fail("Refus attendu : {$message}") ⟵ PiecesDuFournisseurTest::assertRefus()
6. $this->assertSame($message, $refus->getMessage()) ⟵ PiecesDuFournisseurTest::assertRefus()
7. $this->assertRefus(RaisonDuRefus::TropGros->message('enorme.pdf'), fn () => $this->saisir([new PieceDeposee('bonne.pdf', FichiersDeTest::pdf()), new PieceDeposee('enorme.pdf', FichiersDeTest::pdf().str_repeat('x', ControleDesFichiers::TAILLE_MAXIMALE_EN_OCTETS))]))
8. $this->assertSame([0, 0], [FactureAchat::query()->count(), PieceDuFournisseur::query()->count()])
9. $this->assertSame([], Storage::disk(PiecesDuFournisseur::DISQUE)->allFiles())
10. $this->assertSame(ControleDesFichiers::TAILLE_MAXIMALE_EN_OCTETS, $tout->pieces()->sole()->taille)
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_document_porte_au_plus_dix_pieces_et_un_meme_fichier_une_seule_fois`

- **Ligne** : 155
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->saisir(array_map(fn (int $page): PieceDeposee => new PieceDeposee("page-{$page}.pdf", FichiersDeTest::pdf("page {$page}")), range(1, 9)))` ; `app(JoindreDesPiecesAction::class)` ; `->handle(self::auteur(), $factureAchat, [new PieceDeposee('encore.pdf', FichiersDeTest::pdf('page 3'))])` ; `->handle(self::auteur(), $factureAchat, [new PieceDeposee('a.pdf', FichiersDeTest::pdf('a')), new PieceDeposee('b.pdf', FichiersDeTest::pdf('b'))])` ; `->handle(self::auteur(), $factureAchat, [new PieceDeposee('dixieme.pdf', FichiersDeTest::pdf('page 10'))])` ; `->handle(self::auteur(), $factureAchat, [new PieceDeposee('onzieme.pdf', FichiersDeTest::pdf('page 11'))])` ; `$this->saisir([new PieceDeposee('simple.pdf', FichiersDeTest::pdf()), new PieceDeposee('double.pdf', FichiersDeTest::pdf())])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (17) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->fail("Refus attendu : {$message}") ⟵ PiecesDuFournisseurTest::assertRefus()
3. $this->assertSame($message, $refus->getMessage()) ⟵ PiecesDuFournisseurTest::assertRefus()
4. $this->assertRefus(sprintf(PiecesDuFournisseur::REFUS_DEJA_JOINTE, 'encore.pdf'), fn () => app(JoindreDesPiecesAction::class)->handle(self::auteur(), $factureAchat, [new PieceDeposee('encore.pdf', FichiersDeTest::pdf('page 3'))]))
5. $this->fail("Refus attendu : {$message}") ⟵ PiecesDuFournisseurTest::assertRefus()
6. $this->assertSame($message, $refus->getMessage()) ⟵ PiecesDuFournisseurTest::assertRefus()
7. $this->assertRefus(PiecesDuFournisseur::REFUS_TROP_DE_PIECES, fn () => app(JoindreDesPiecesAction::class)->handle(self::auteur(), $factureAchat, [new PieceDeposee('a.pdf', FichiersDeTest::pdf('a')), new PieceDeposee('b.pdf', FichiersDeTest::pdf('b'))]))
8. $this->fail("Refus attendu : {$message}") ⟵ PiecesDuFournisseurTest::assertRefus()
9. $this->assertSame($message, $refus->getMessage()) ⟵ PiecesDuFournisseurTest::assertRefus()
10. $this->assertRefus(PiecesDuFournisseur::REFUS_TROP_DE_PIECES, fn () => app(JoindreDesPiecesAction::class)->handle(self::auteur(), $factureAchat, [new PieceDeposee('onzieme.pdf', FichiersDeTest::pdf('page 11'))]))
11. $this->assertSame(10, $factureAchat->pieces()->count())
12. $this->assertCount(10, Storage::disk(PiecesDuFournisseur::DISQUE)->allFiles())
13. $this->fail("Refus attendu : {$message}") ⟵ PiecesDuFournisseurTest::assertRefus()
14. $this->assertSame($message, $refus->getMessage()) ⟵ PiecesDuFournisseurTest::assertRefus()
15. $this->assertRefus(sprintf(PiecesDuFournisseur::REFUS_DEJA_JOINTE, 'double.pdf'), fn () => $this->saisir([new PieceDeposee('simple.pdf', FichiersDeTest::pdf()), new PieceDeposee('double.pdf', FichiersDeTest::pdf())]))
16. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
17. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_piece_se_retire_ou_se_remplace_d_un_brouillon_et_son_fichier_s_efface`

- **Ligne** : 169
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->saisir([new PieceDeposee('mauvaise.pdf', FichiersDeTest::pdf('mauvaise')), new PieceDeposee('bonne.jpg', FichiersDeTest::jpeg())])` ; `app(RetirerUnePieceAction::class)` ; `->handle(self::auteur(), $mauvaise, new PieceDeposee('corrigee.png', FichiersDeTest::png()))` ; `->handle(self::auteur(), $bonne)` ; `->handle(self::auteur(), $factureAchat->pieces()->sole())`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (12) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertSame(['bonne.jpg', 'corrigee.png'], $factureAchat->pieces()->pluck('nom')->all())
3. ->assertMissing($mauvaise->chemin)
4. $this->assertFalse($factureAchat->refresh()->piece_manquante)
5. $this->assertSame([], $this->valeursAuditees(ActionAuditee::PieceDuFournisseurManquantePosee))
6. $this->assertSame(0, $factureAchat->pieces()->count())
7. $this->assertSame([], Storage::disk(PiecesDuFournisseur::DISQUE)->allFiles())
8. $this->assertTrue($factureAchat->refresh()->piece_manquante)
9. $this->assertSame(['mauvaise.pdf', 'bonne.jpg', 'corrigee.png'], array_column($this->valeursAuditees(ActionAuditee::PieceDuFournisseurRetiree), 'nom'))
10. $this->assertCount(1, $this->valeursAuditees(ActionAuditee::PieceDuFournisseurManquantePosee))
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_piece_d_une_facture_validee_ou_d_un_avoir_emis_ne_se_retire_jamais`

- **Ligne** : 191
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ValiderFactureAchatAction::class)` ; `->handle(self::auteur(), $this->saisir([new PieceDeposee('facture.pdf', FichiersDeTest::pdf())]))` ; `$this->saisir([new PieceDeposee('facture.pdf', FichiersDeTest::pdf())])` ; `app(RetirerUnePieceAction::class)` ; `->handle(self::auteur(), $piece)` ; `app(PiecesDuFournisseur::class)` ; `DB::table('pieces_fournisseur')` ; `app(JoindreDesPiecesAction::class)` ….
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (12) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->fail('Une pièce d\'un document validé ne se retire pas.')
3. $this->assertTrue(PieceDuFournisseur::query()->whereKey($piece->id)->exists())
4. $this->fail('Une pièce d\'un document validé ne se retire pas, même sans l\'écran.')
5. $this->assertSame(PiecesDuFournisseur::REFUS_RETRAIT, $refus->getMessage())
6. $this->fail("La base refuse : {$garde}") ⟵ PiecesDuFournisseurTest::assertRefusDeLaBase()
7. $this->assertStringContainsString($garde, $refus->getMessage()) ⟵ PiecesDuFournisseurTest::assertRefusDeLaBase()
8. $this->assertRefusDeLaBase(fn () => DB::table('pieces_fournisseur')->where('id', $piece->id)->delete(), 'pieces_fournisseur_effacees_d_un_brouillon_seulement')
9. ->assertExists($piece->chemin)
10. $this->assertSame(2, $factureAchat->pieces()->count())
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_base_refuse_une_piece_modifiee_ou_jointe_a_deux_documents_ou_a_aucun`

- **Ligne** : 219
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `AvoirFournisseur` ; aides : `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->saisir([new PieceDeposee('facture.pdf', FichiersDeTest::pdf())])` ; `DB::table('pieces_fournisseur')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (13) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->fail("La base refuse : {$garde}") ⟵ PiecesDuFournisseurTest::assertRefusDeLaBase()
3. $this->assertStringContainsString($garde, $refus->getMessage()) ⟵ PiecesDuFournisseurTest::assertRefusDeLaBase()
4. $this->assertRefusDeLaBase(fn () => DB::table('pieces_fournisseur')->where('id', $piece->id)->update(['nom' => 'autre.pdf']), 'pieces_fournisseur_jamais_modifiees')
5. $this->fail("La base refuse : {$garde}") ⟵ PiecesDuFournisseurTest::assertRefusDeLaBase()
6. $this->assertStringContainsString($garde, $refus->getMessage()) ⟵ PiecesDuFournisseurTest::assertRefusDeLaBase()
7. $this->assertRefusDeLaBase(fn () => DB::table('pieces_fournisseur')->insert([...$ligne, 'facture_achat_id' => $factureAchat->id, 'avoir_fournisseur_id' => $avoir->id]), 'pieces_fournisseur_un_seul_document')
8. $this->fail("La base refuse : {$garde}") ⟵ PiecesDuFournisseurTest::assertRefusDeLaBase()
9. $this->assertStringContainsString($garde, $refus->getMessage()) ⟵ PiecesDuFournisseurTest::assertRefusDeLaBase()
10. $this->assertRefusDeLaBase(fn () => DB::table('pieces_fournisseur')->insert($ligne), 'pieces_fournisseur_un_seul_document')
11. $this->assertSame('facture.pdf', $piece->refresh()->nom)
12. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
13. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_achat_recu_par_l_api_n_est_jamais_marque_et_peut_recevoir_une_piece`

- **Ligne** : 232
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->saisir([], ['source' => SourceFactureAchat::Api])` ; `app(JoindreDesPiecesAction::class)` ; `->handle(self::auteur(), $factureAchat, [new PieceDeposee('facturx.pdf', FichiersDeTest::pdf())])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($factureAchat->piece_manquante)
3. $this->assertSame(1, $factureAchat->pieces()->count())
4. $this->assertSame([], [...$this->valeursAuditees(ActionAuditee::PieceDuFournisseurManquantePosee), ...$this->valeursAuditees(ActionAuditee::PieceDuFournisseurManquanteLevee)])
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_avoir_fournisseur_porte_sa_note_d_avoir_ou_en_est_marque_a_son_emission`

- **Ligne** : 243
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ValiderFactureAchatAction::class)` ; `->handle(self::auteur(), $this->saisir([new PieceDeposee('facture.pdf', FichiersDeTest::pdf())], [], ['quantite' => 5]))` ; `$this->saisir([new PieceDeposee('facture.pdf', FichiersDeTest::pdf())], [], ['quantite' => 5])` ; `app(JoindreDesPiecesAction::class)` ; `->handle(self::auteur(), $sansSaNote, [new PieceDeposee('note-recue.jpg', FichiersDeTest::jpeg())])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertSame([false, true], [$avecSaNote->piece_manquante, $sansSaNote->refresh()->piece_manquante])
3. $this->assertSame(['note.pdf'], $avecSaNote->pieces()->pluck('nom')->all())
4. $this->assertSame([['document' => ['nature' => 'avoir_fournisseur', 'numero' => $sansSaNote->numero, 'numero_fournisseur' => 'AV-12']]], $this->valeursAuditees(ActionAuditee::PieceDuFournisseurManquantePosee))
5. $this->assertFalse($sansSaNote->refresh()->piece_manquante)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_demande_d_avoir_repetee_ne_joint_pas_deux_fois_sa_note_et_un_autre_fichier_est_refuse`

- **Ligne** : 258
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ValiderFactureAchatAction::class)` ; `->handle(self::auteur(), $this->saisir([], [], ['quantite' => 5]))` ; `$this->saisir([], [], ['quantite' => 5])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertTrue($premier->is($repete))
3. $this->assertSame([1, 1], [AvoirFournisseur::query()->count(), PieceDuFournisseur::query()->whereNotNull('avoir_fournisseur_id')->count()])
4. $this->expectException(LogicException::class)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_brouillon_supprime_retire_ses_pieces_et_leurs_fichiers`

- **Ligne** : 272
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->saisir([new PieceDeposee('facture.pdf', FichiersDeTest::pdf())])` ; `app(SupprimerFactureAchatAction::class)` ; `->handle(self::auteur(), $brouillon)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertSame([0, 0], [FactureAchat::query()->count(), PieceDuFournisseur::query()->count()])
3. $this->assertSame([], Storage::disk(PiecesDuFournisseur::DISQUE)->allFiles())
4. $this->assertSame(['facture.pdf'], array_column($this->valeursAuditees(ActionAuditee::PieceDuFournisseurRetiree), 'nom'))
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_joindre_exige_de_saisir_les_achats_et_retirer_un_brouillon`

- **Ligne** : 283
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->saisir([])` ; `app(JoindreDesPiecesAction::class)` ; `->handle($consultant, $factureAchat, [new PieceDeposee('facture.pdf', FichiersDeTest::pdf())])` ; `->handle($acheteur, $factureAchat, [new PieceDeposee('facture.pdf', FichiersDeTest::pdf())])` ; `app(RetirerUnePieceAction::class)` ; `->handle($consultant, $piece)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->fail('Sans le droit de saisir les achats, aucune pièce ne se joint.')
3. $this->assertSame(0, PieceDuFournisseur::query()->count())
4. $this->assertSame($acheteur->id, (int) $piece->ajoutee_par)
5. $this->expectException(AuthorizationException::class)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_joindre_a_un_avoir_emis_exige_de_creer_les_avoirs_fournisseur`

- **Ligne** : 303
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ValiderFactureAchatAction::class)` ; `->handle(self::auteur(), $this->saisir([]))` ; `$this->saisir([])` ; `app(JoindreDesPiecesAction::class)` ; `->handle($consultant, $avoir, [new PieceDeposee('note.pdf', FichiersDeTest::pdf())])` ; `->handle($retourneur, $avoir, [new PieceDeposee('note.pdf', FichiersDeTest::pdf())])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->fail('Sans le droit de créer les avoirs fournisseur, aucune pièce ne se joint à un avoir.')
3. $this->assertSame(0, $avoir->pieces()->count())
4. $this->assertSame(1, $avoir->pieces()->count())
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_cabinet_lie_joint_une_piece_s_il_saisit_les_achats_du_client`

- **Ligne** : 320
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `collaborateurDuCabinetLie()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->saisir([])` ; `app(JoindreDesPiecesAction::class)` ; `->handle($consultation, $factureAchat, [new PieceDeposee('facture.pdf', FichiersDeTest::pdf())])` ; `->handle($saisisseur, $saisie, [new PieceDeposee('facture.pdf', FichiersDeTest::pdf())])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
  - A8 : aucun compte d'un cabinet n'ouvre un établissement du client ; il lit dans le dossier du client (`cabinets.md`, 07/12/2026).
  - A11 : ce que le test permet au cabinet chez son client hors des huit cases devient refusé ; ses refus restent, sans condition (`cabinets.md`).
- **Assertions** (12) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. $this->fail('Le cabinet qui consulte seulement ne joint aucune pièce.')
5. $this->assertSame(0, PieceDuFournisseur::query()->count())
6. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
7. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet()
8. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
9. $this->assertStringContainsString('Lucie Moreau', (string) $piece->ajoutee_par_nom)
10. $this->assertFalse($saisie->refresh()->piece_manquante)
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_magasin_en_lecture_seule_ne_recoit_plus_de_piece`

- **Ligne** : 342
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ValiderFactureAchatAction::class)` ; `->handle(self::auteur(), $this->saisir([]))` ; `$this->saisir([])` ; `app(FermerMagasinAction::class)` ; `->handle($this->proprietaireDe($this->magasin), $this->magasin->fresh(), MotifFermeture::Temporaire, 'password')` ; `(new LogicException('Ce magasin est fermé : seules la consultation et les téléchargements restent possibles.'))` ; `app(JoindreDesPiecesAction::class)` ; `->handle(self::auteur(), $factureAchat->refresh(), [new PieceDeposee('facture.pdf', FichiersDeTest::pdf())])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->expectExceptionObject(new LogicException('Ce magasin est fermé : seules la consultation et les téléchargements restent possibles.'))
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_piece_d_un_magasin_est_introuvable_dans_un_autre`

- **Ligne** : 351
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->saisir([new PieceDeposee('facture.pdf', FichiersDeTest::pdf())])` ; `app(TenantContext::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertNull(PieceDuFournisseur::query()->parUuid($piece->uuid)->first())
3. $this->assertSame(0, PieceDuFournisseur::query()->count())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
