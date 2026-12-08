# `tests/Feature/Fichiers/PiecesRecuesTest.php`

- **Sort du fichier** : adapter
- **Module** : 1 (9)
- **Objet** : Fichiers reçus et PDF produits par PILIQI.
- **Tests** : 9 ; **assertions** (développées dans les aides) : 111 ; sorts : adapter 9

## `test_un_refus_de_securite_s_inscrit_au_journal_d_audit_sans_rien_enregistrer`

- **Ligne** : 81
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Fichiers/FichiersRecusTest` · `test_chaque_refus_au_journal_d_audit`
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `membre()` ; horloge : `$this->travelTo(self::aParis('2026-03-02 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->saisir([])` ; `app(JoindreDesPiecesAction::class)` ; `->handle($this->responsable, $factureAchat, [new PieceDeposee("facture\u{202E}fdp.exe", $actif)])` ; `->handle($this->responsable, $factureAchat, [new PieceDeposee('vide.pdf', '')])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (15) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->fail("Refus attendu : {$raison->value}") ⟵ PiecesRecuesTest::assertRefus()
3. $this->assertSame($raison, $refus->raison) ⟵ PiecesRecuesTest::assertRefus()
4. $this->assertRefus(RaisonDuRefus::PdfActif, fn () => app(JoindreDesPiecesAction::class)->handle($this->responsable, $factureAchat, [new PieceDeposee("facture\u{202E}fdp.exe", $actif)]))
5. $this->assertSame(0, PieceDuFournisseur::query()->count())
6. $this->assertSame([], Storage::disk(PiecesDuFournisseur::DISQUE)->allFiles())
7. $this->assertSame(['detail' => ['javascript', 'action_automatique'], 'document' => ['nature' => 'facture_achat', 'numero' => null, 'numero_fournisseur' => 'F-812'], 'empreinte_recue' => hash('sha256', $actif), 'nom_recu' => "facture\u{202E}fdp.exe", 'raison' => 'pdf_actif', 'taille_recue' => strlen($actif),], $entree->nouvelles_valeurs)
8. $this->assertSame([$this->magasin->id, $this->responsable->id], [$entree->magasin_id, $entree->auteur_id])
9. $this->fail("Refus attendu : {$raison->value}") ⟵ PiecesRecuesTest::assertRefus()
10. $this->assertSame($raison, $refus->raison) ⟵ PiecesRecuesTest::assertRefus()
11. $this->assertRefus(RaisonDuRefus::Vide, fn () => app(JoindreDesPiecesAction::class)->handle($this->responsable, $factureAchat, [new PieceDeposee('vide.pdf', '')]))
12. $this->assertCount(1, $this->entreesDAudit($this->magasin->societe, ActionAuditee::PieceDuFournisseurRefusee), 'Un fichier vide n\'est pas un refus de sécurité.')
13. Notification::assertNothingSent()
14. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
15. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_menace_au_depot_est_refusee_et_previent_le_proprietaire`

- **Ligne** : 112
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Fichiers/FichiersRecusTest` · `test_antivirus_au_depot_et_au_telechargement`
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `membre()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-03-02 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->saisir([new PieceDeposee('facture.pdf', AntivirusFactice::fichierDeTest())])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->fail("Refus attendu : {$raison->value}") ⟵ PiecesRecuesTest::assertRefus()
3. $this->assertSame($raison, $refus->raison) ⟵ PiecesRecuesTest::assertRefus()
4. $this->assertRefus(RaisonDuRefus::Menace, fn () => $this->saisir([new PieceDeposee('facture.pdf', AntivirusFactice::fichierDeTest())]))
5. $this->assertSame([0, 0], [FactureAchat::query()->count(), PieceDuFournisseur::query()->count()])
6. $this->assertSame([null, 'menace', AntivirusFactice::MENACE], [$valeurs['document'], $valeurs['raison'], $valeurs['detail']])
7. Notification::assertSentTo($this->proprietaireDe($this->magasin), AvisDeLAntivirus::class, fn (AvisDeLAntivirus $avis): bool => $avis->titre === 'Boutique du Port : Fichier refusé par l\'antivirus' && str_contains($avis->texte, 'Rose Martin') && str_contains($avis->texte, AntivirusFactice::MENACE))
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_ecran_dit_le_refus_et_comment_obtenir_une_copie_propre`

- **Ligne** : 128
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Fichiers/FichiersRecusTest` · `test_pdf_actif_refuse_avec_un_message`
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `membre()` ; horloge : `$this->travelTo(self::aParis('2026-03-02 10:00:00'))` ; comptes : `$this->actingAs($this->responsable)`.
- **Geste** : `$this->saisir([])` ; `Livewire::test(ViewFactureAchat::class, ['record' => $factureAchat->getRouteKey()])` ; `->callAction('ajouter_des_pieces', ['pieces' => [UploadedFile::fake()->createWithContent('facture.pdf', FichiersDeTest::pdf('x', '', ['<< /Type /Anno…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. ->assertNotified(RaisonDuRefus::PdfActif->message('facture.pdf', [ContenuActif::LancementDeProgramme]))
3. $this->assertSame(0, $factureAchat->pieces()->count())
4. $this->assertCount(1, $this->entreesDAudit($this->magasin->societe, ActionAuditee::PieceDuFournisseurRefusee))
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_piece_se_relit_au_telechargement_quand_sa_derniere_analyse_a_plus_de_24_heures`

- **Ligne** : 147
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Fichiers/FichiersRecusTest` · `test_piece_toujours_en_piece_jointe_sauf_la_copie_nettoyee`
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `membre()` ; horloge : `$this->travelTo(self::aParis('2026-03-02 10:00:00'))` ; `$this->travelTo(self::aParis('2026-03-03 09:59:59'))` ; `$this->travelTo(self::aParis('2026-03-03 10:00:01'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->saisir([new PieceDeposee('facture.pdf', FichiersDeTest::pdf())])` ; `$this->telecharger($this->responsable, $piece)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. ->assertOk()
3. $this->assertSame(0, $antivirus->analyses)
4. ->assertOk()
5. ->assertDownload('facture.pdf')
6. $this->assertSame(1, $antivirus->analyses)
7. $this->assertSame($enUtc($attendu), $obtenu === null ? null : $enUtc($obtenu), $message) ⟵ TestCase::assertMemeInstant()
8. $this->assertMemeInstant(self::aParis('2026-03-03 10:00:01'), $piece->fresh()?->analysee_le)
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_piece_reconnue_plus_tard_comme_une_menace_est_bloquee_et_gardee`

- **Ligne** : 168
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Fichiers/FichiersRecusTest` · `test_piece_toujours_en_piece_jointe_sauf_la_copie_nettoyee`
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `membre()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-03-02 10:00:00'))` ; `$this->travelTo(self::aParis('2026-03-04 10:00:00'))` ; comptes : `$this->actingAs($this->responsable)`.
- **Geste** : `$this->saisir([new PieceDeposee('facture.pdf', FichiersDeTest::pdf())])` ; `$this->telecharger($this->responsable, $piece)` ; `$this->telecharger($this->proprietaireDe($this->magasin), $piece)` ; `Livewire::test(ViewFactureAchat::class, ['record' => $factureAchat->getRouteKey()])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
  - A10 : le texte vérifié devient le message du catalogue de la maquette, celui de l'entrée du cahier (`messages-fr.json`).
- **Assertions** (14) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. ->assertForbidden()
3. ->assertSee('l&#039;antivirus y a trouvé une menace', false)
4. ->assertForbidden()
5. $this->assertSame('Pdf.Exploit.Nouveau', $bloquee->menace)
6. $this->assertSame($enUtc($attendu), $obtenu === null ? null : $enUtc($obtenu), $message) ⟵ TestCase::assertMemeInstant()
7. $this->assertMemeInstant(self::aParis('2026-03-04 10:00:00'), $bloquee->bloquee_le)
8. ->assertExists($bloquee->chemin)
9. $this->assertSame([['document' => ['nature' => 'facture_achat', 'numero' => null, 'numero_fournisseur' => 'F-812'], 'empreinte' => $piece->empreinte, 'menace' => 'Pdf.Exploit.Nouveau', 'nom' => 'facture.pdf',]], array_map(fn ($entree): ?array => $entree->nouvelles_valeurs, $this->entreesDAudit($this->magasin->societe, ActionAuditee::PieceDuFournisseurBloquee)))
10. Notification::assertSentToTimes($this->proprietaireDe($this->magasin), AvisDeLAntivirus::class, 1)
11. ->assertSee('Bloquée par l\'antivirus')
12. ->assertDontSee(FactureAchatResource::adresseDeLaPiece($bloquee))
13. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
14. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_clic_sur_la_piece_dans_la_fiche_la_telecharge_ou_dit_pourquoi_elle_ne_se_sert_pas`

- **Ligne** : 205
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Fichiers/FichiersRecusTest` · `test_piece_toujours_en_piece_jointe_sauf_la_copie_nettoyee`
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `membre()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-03-02 10:00:00'))` ; `$this->travelTo(self::aParis('2026-03-04 10:00:00'))` ; comptes : `$this->actingAs($this->responsable)` ; `$this->actingAs($this->membre($this->magasin, RoleMagasin::Vendeur))`.
- **Geste** : `$this->saisir([new PieceDeposee('Facture Grossiste.bat', FichiersDeTest::pdf())])` ; `$this->saisir([new PieceDeposee('autre.pdf', FichiersDeTest::pdf('autre'))])` ; `Livewire::test(ViewFactureAchat::class, ['record' => $factureAchat->getRouteKey()])` ; `->call('telechargerUnePiece', $piece->uuid)` ; `->call('telechargerUnePiece', $autre->uuid)` ; `->call('telechargerUnePiece', 'pas-un-uuid')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
  - A10 : le texte vérifié devient le message du catalogue de la maquette, celui de l'entrée du cahier (`messages-fr.json`).
- **Assertions** (18) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. ->assertFileDownloaded('Facture Grossiste.pdf', FichiersDeTest::pdf(), 'application/pdf')
3. ->assertNoFileDownloaded()
4. ->assertNotified($refus(ViewFactureAchat::PIECE_INTROUVABLE))
5. ->assertNoFileDownloaded()
6. ->assertNotified($refus(ViewFactureAchat::PIECE_INTROUVABLE))
7. ->assertNoFileDownloaded()
8. ->assertNotified($refus(TelechargerUnePieceDuFournisseurController::ANTIVIRUS_INJOIGNABLE))
9. $this->assertNull($piece->refresh()->bloquee_le)
10. ->assertNoFileDownloaded()
11. ->assertNotified($refus(PieceBloqueeException::MESSAGE))
12. ->assertSee('Bloquée par l\'antivirus')
13. ->assertDontSee(FactureAchatResource::adresseDeLaPiece($piece))
14. $this->assertSame('Pdf.Exploit.Nouveau', $piece->refresh()->menace)
15. Notification::assertSentToTimes($this->proprietaireDe($this->magasin), AvisDeLAntivirus::class, 1)
16. ->assertForbidden()
17. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
18. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_antivirus_injoignable_fait_reessayer_le_telechargement`

- **Ligne** : 255
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Fichiers/FichiersRecusTest` · `test_antivirus_au_depot_et_au_telechargement`
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `membre()` ; horloge : `$this->travelTo(self::aParis('2026-03-02 10:00:00'))` ; `$this->travelTo(self::aParis('2026-03-04 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->saisir([new PieceDeposee('facture.pdf', FichiersDeTest::pdf())])` ; `$this->telecharger($this->responsable, $piece)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A10 : le texte vérifié devient le message du catalogue de la maquette, celui de l'entrée du cahier (`messages-fr.json`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. ->assertStatus(503)
3. ->assertHeader('Retry-After', '300')
4. ->assertSee('Réessayez dans quelques minutes')
5. $this->assertNull($relue->bloquee_le)
6. $this->assertSame($enUtc($attendu), $obtenu === null ? null : $enUtc($obtenu), $message) ⟵ TestCase::assertMemeInstant()
7. $this->assertMemeInstant(self::aParis('2026-03-02 10:00:00'), $relue->analysee_le)
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_autre_magasin_ne_touche_ni_la_piece_ni_son_analyse`

- **Ligne** : 284
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Fichiers/FichiersRecusTest` · `test_piece_toujours_en_piece_jointe_sauf_la_copie_nettoyee`
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `membre()`, `ouvrirUnAutreMagasin()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-03-02 10:00:00'))` ; `$this->travelTo(self::aParis('2026-03-04 10:00:00'))` ; comptes : `$this->actingAs($this->proprietaireDe($this->magasin))`.
- **Geste** : `$this->saisir([new PieceDeposee('facture.pdf', FichiersDeTest::pdf())])` ; `$this->telecharger($this->membre($autre, RoleMagasin::Responsable), $piece)` ; `app(TenantContext::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. ->assertNotFound()
3. ->assertNotFound()
4. $this->assertSame(0, $antivirus->analyses)
5. $this->assertNull(PieceDuFournisseur::query()->findOrFail($piece->id)->bloquee_le)
6. $this->assertSame(0, PieceDuFournisseur::query()->count())
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_base_ne_laisse_changer_que_l_analyse_et_le_blocage_une_fois`

- **Ligne** : 307
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Fichiers/FichiersRecusTest` · `test_type_lu_dans_le_contenu_et_nom_reecrit`
- **Entrée à créer** : `tests/Feature/Fichiers/PiecesRecuesTest` · `test_la_base_ne_laisse_changer_que_l_analyse_et_le_blocage_une_fois` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `membre()` ; horloge : `$this->travelTo(self::aParis('2026-03-02 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->saisir([new PieceDeposee('facture.pdf', FichiersDeTest::pdf())])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (22) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->fail('La base refuse la modification.') ⟵ PiecesRecuesTest::assertRefusDeLaBase()
3. $this->assertStringContainsString('pieces_fournisseur_jamais_modifiees', $refus->getMessage()) ⟵ PiecesRecuesTest::assertRefusDeLaBase()
4. $this->assertRefusDeLaBase(fn () => $ligne()->update(['analysee_le' => Instant::enBase(self::aParis('2026-03-01 09:00:00'))]))
5. $this->fail('La base refuse la modification.') ⟵ PiecesRecuesTest::assertRefusDeLaBase()
6. $this->assertStringContainsString('pieces_fournisseur_jamais_modifiees', $refus->getMessage()) ⟵ PiecesRecuesTest::assertRefusDeLaBase()
7. $this->assertRefusDeLaBase(fn () => $ligne()->update(['bloquee_le' => Instant::enBase(self::aParis('2026-03-03 09:00:00'))]))
8. $this->fail('La base refuse la modification.') ⟵ PiecesRecuesTest::assertRefusDeLaBase()
9. $this->assertStringContainsString('pieces_fournisseur_jamais_modifiees', $refus->getMessage()) ⟵ PiecesRecuesTest::assertRefusDeLaBase()
10. $this->assertRefusDeLaBase(fn () => $ligne()->update(['bloquee_le' => null, 'menace' => null]))
11. $this->fail('La base refuse la modification.') ⟵ PiecesRecuesTest::assertRefusDeLaBase()
12. $this->assertStringContainsString('pieces_fournisseur_jamais_modifiees', $refus->getMessage()) ⟵ PiecesRecuesTest::assertRefusDeLaBase()
13. $this->assertRefusDeLaBase(fn () => $ligne()->update(['menace' => 'Autre']))
14. $this->fail('La base refuse la modification.') ⟵ PiecesRecuesTest::assertRefusDeLaBase()
15. $this->assertStringContainsString('pieces_fournisseur_jamais_modifiees', $refus->getMessage()) ⟵ PiecesRecuesTest::assertRefusDeLaBase()
16. $this->assertRefusDeLaBase(fn () => $ligne()->update(['chemin' => 'magasin-1/autre.pdf']))
17. $this->fail('La base refuse la modification.') ⟵ PiecesRecuesTest::assertRefusDeLaBase()
18. $this->assertStringContainsString('pieces_fournisseur_jamais_modifiees', $refus->getMessage()) ⟵ PiecesRecuesTest::assertRefusDeLaBase()
19. $this->assertRefusDeLaBase(fn () => $ligne()->update(['nom' => 'facture.bat']))
20. $this->assertSame(['facture.pdf', 'Pdf.Exploit.Nouveau'], [$ligne()->value('nom'), $ligne()->value('menace')])
21. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
22. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
