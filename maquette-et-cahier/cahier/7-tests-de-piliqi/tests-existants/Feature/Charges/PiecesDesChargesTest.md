# `tests/Feature/Charges/PiecesDesChargesTest.php`

- **Sort du fichier** : adapter
- **Module** : 10 (6)
- **Objet** : Charges et TVA de la société.
- **Tests** : 6 ; **assertions** (développées dans les aides) : 68 ; sorts : adapter 3, garder 3

## `test_un_pdf_actif_est_refuse_avant_toute_ecriture_et_son_refus_s_inscrit_au_journal_d_audit`

- **Ligne** : 65
- **Sort** : garder
- **Module** : 10
- **Clé** : à reprendre par le module 10
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-05-20 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->deposerLaPiece(new PieceDeposee('quittance.pdf', $actif))` ; `(new PieceDeposee('quittance.pdf', $actif))`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (12) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->fail("Refus attendu : {$raison->value}") ⟵ PiecesDesChargesTest::assertRefus()
3. $this->assertSame($raison, $refus->raison) ⟵ PiecesDesChargesTest::assertRefus()
4. $this->assertRefus(RaisonDuRefus::PdfActif, fn () => $this->deposerLaPiece(new PieceDeposee('quittance.pdf', $actif)))
5. $this->assertSame([0, 0], [$this->nombre(Charge::class), $this->nombre(PieceDeCharge::class)])
6. $this->assertSame([], Storage::disk(PiecesDesCharges::DISQUE)->allFiles())
7. $this->assertCount(1, $entrees)
8. $this->assertSame(['charge' => null, 'detail' => ['javascript', 'action_automatique'], 'empreinte_recue' => hash('sha256', $actif), 'nom_recu' => 'quittance.pdf', 'raison' => 'pdf_actif', 'taille_recue' => strlen($actif),], $entrees[0]->nouvelles_valeurs)
9. $this->assertSame($this->proprietaire->id, $entrees[0]->auteur_id)
10. Notification::assertNothingSent()
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_refus_d_une_piece_deposee_par_le_cabinet_s_inscrit_au_journal_du_client`

- **Ligne** : 92
- **Sort** : adapter
- **Module** : 10
- **Clé** : à reprendre par le module 10
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `proprietaireDe()`, `collaborateurDuCabinetLie()` ; horloge : `$this->travelTo(self::aParis('2026-05-20 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(DeposerUneChargeAction::class)` ; `->handle($collaborateur, $this->societe, $this->saisie(), new PieceDeposee('quittance.pdf', $actif))`.
- **Ce qui change** :
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. $this->fail("Refus attendu : {$raison->value}") ⟵ PiecesDesChargesTest::assertRefus()
5. $this->assertSame($raison, $refus->raison) ⟵ PiecesDesChargesTest::assertRefus()
6. $this->assertRefus(RaisonDuRefus::PdfActif, fn () => app(DeposerUneChargeAction::class)->handle($collaborateur, $this->societe, $this->saisie(), new PieceDeposee('quittance.pdf', $actif)))
7. $this->assertSame([$collaborateur->id], array_map(fn ($entree): ?int => $entree->auteur_id, $this->entreesDAudit($this->societe, ActionAuditee::PieceDeChargeRefusee)))
8. $this->assertSame([], $this->entreesDAudit($cabinet, ActionAuditee::PieceDeChargeRefusee))
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_photo_est_reenregistree_sans_ses_metadonnees_sous_l_extension_de_son_type`

- **Ligne** : 105
- **Sort** : garder
- **Module** : 10
- **Clé** : à reprendre par le module 10
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-05-20 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->deposerLaPiece(new PieceDeposee('quittance.png', $photo))` ; `(new PieceDeposee('quittance.png', $photo))`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertContains(0xE1, FichiersDeTest::segmentsJpeg($photo))
3. $this->assertSame(['quittance.jpg', 'image/jpeg'], [$piece->nom, $piece->type_mime])
4. $this->assertNotContains(0xE1, FichiersDeTest::segmentsJpeg($enregistree))
5. $this->assertStringNotContainsString('Exif', $enregistree)
6. $this->assertSame(hash('sha256', $enregistree), $piece->empreinte)
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_menace_au_depot_est_refusee_et_previent_le_proprietaire`

- **Ligne** : 120
- **Sort** : garder
- **Module** : 10
- **Clé** : à reprendre par le module 10
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-05-20 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->deposerLaPiece(new PieceDeposee('quittance.pdf', AntivirusFactice::fichierDeTest()))` ; `(new PieceDeposee('quittance.pdf', AntivirusFactice::fichierDeTest()))`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->fail("Refus attendu : {$raison->value}") ⟵ PiecesDesChargesTest::assertRefus()
3. $this->assertSame($raison, $refus->raison) ⟵ PiecesDesChargesTest::assertRefus()
4. $this->assertRefus(RaisonDuRefus::Menace, fn () => $this->deposerLaPiece(new PieceDeposee('quittance.pdf', AntivirusFactice::fichierDeTest())))
5. $this->assertSame([0, 0], [$this->nombre(Charge::class), $this->nombre(PieceDeCharge::class)])
6. $this->assertSame(['menace', AntivirusFactice::MENACE], [$valeurs['raison'], $valeurs['detail']])
7. Notification::assertSentTo($this->proprietaire, AvisDeLAntivirus::class, fn (AvisDeLAntivirus $avis): bool => str_contains($avis->texte, AntivirusFactice::MENACE) && str_contains($avis->texte, 'pour une charge'))
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_piece_reconnue_plus_tard_comme_une_menace_est_bloquee_gardee_et_ne_se_telecharge_plus`

- **Ligne** : 131
- **Sort** : adapter
- **Module** : 10
- **Clé** : à reprendre par le module 10
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-05-20 10:00:00'))` ; `$this->travelTo(self::aParis('2026-05-21 10:00:01'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->deposer($this->proprietaire, $this->societe)` ; `Livewire::test(PageDesCharges::class, ['ecran' => PageDesCharges::SOCIETE])` ; `->callTableAction('voirLaPiece', $charge)` ; `app(TenantContext::class)` ; `app(PiecesDesCharges::class)`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (13) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. ->assertNotified('Cette pièce ne se télécharge pas')
3. ->assertNoFileDownloaded()
4. ->assertTableActionHidden('voirLaPiece', $charge)
5. $this->assertSame('Pdf.Exploit.Nouveau', $bloquee->menace)
6. $this->assertSame($enUtc($attendu), $obtenu === null ? null : $enUtc($obtenu), $message) ⟵ TestCase::assertMemeInstant()
7. $this->assertMemeInstant(self::aParis('2026-05-21 10:00:01'), $bloquee->bloquee_le)
8. ->assertExists($bloquee->chemin)
9. $this->assertCount(1, $this->entreesDAudit($this->societe, ActionAuditee::PieceDeChargeBloquee))
10. Notification::assertSentToTimes($this->proprietaire, AvisDeLAntivirus::class, 1)
11. $this->assertThrows(fn () => app(TenantContext::class)->runAsSociete($this->societe, fn (): string => app(PiecesDesCharges::class)->contenuServable($this->proprietaire, $bloquee)), PieceBloqueeException::class)
12. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
13. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_cabinet_lie_telecharge_la_piece_en_piece_jointe_et_son_analyse_s_ecrit_chez_le_client`

- **Ligne** : 175
- **Sort** : adapter
- **Module** : 10
- **Clé** : à reprendre par le module 10
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `proprietaireDe()`, `collaborateurDuCabinetLie()` ; horloge : `$this->travelTo(self::aParis('2026-05-20 10:00:00'))` ; `$this->travelTo(self::aParis('2026-05-21 10:00:01'))` ; `$this->travelTo(self::aParis('2026-05-22 10:00:02'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->deposer($this->proprietaire, $this->societe)` ; `Livewire::test(PageDesCharges::class, ['ecran' => PageDesCharges::CABINET, 'lien' => (string) $lien->uuid])` ; `->callTableAction('voirLaPiece', $charge)`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (16) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. $this->assertInstanceOf(StreamedResponse::class, $reponse)
5. $this->assertSame(array_keys(EnTetesDesFichiers::fichierRecu('quittance.pdf', 'application/pdf')), ['Content-Type', 'Content-Disposition', 'X-Content-Type-Options', 'Content-Security-Policy', 'Cache-Control', 'Cross-Origin-Resource-Policy'])
6. $this->assertSame(['application/pdf', 'attachment; filename=quittance.pdf', 'nosniff', "sandbox; default-src 'none'", 'no-store, private', 'same-origin',], array_map(fn (string $entete): ?string => $reponse->headers->get($entete), array_keys(EnTetesDesFichiers::fichierRecu('quittance.pdf', 'application/pdf'))), 'La pièce part comme toute pièce reçue : en pièce jointe, dans un bac à sable, jamais gardée en cache.')
7. $this->assertSame(FichiersDeTest::pdf('Quittance de loyer'), ob_get_clean())
8. $this->assertSame($enUtc($attendu), $obtenu === null ? null : $enUtc($obtenu), $message) ⟵ TestCase::assertMemeInstant()
9. $this->assertMemeInstant(self::aParis('2026-05-21 10:00:01'), PieceDeCharge::query()->withoutGlobalScopes()->findOrFail($piece->getKey())->analysee_le)
10. ->assertNotified('Cette pièce ne se télécharge pas')
11. ->assertNoFileDownloaded()
12. $this->assertNotNull(PieceDeCharge::query()->withoutGlobalScopes()->findOrFail($piece->getKey())->bloquee_le)
13. $this->assertSame([$collaborateur->id], array_map(fn ($entree): ?int => $entree->auteur_id, $this->entreesDAudit($this->societe, ActionAuditee::PieceDeChargeBloquee)))
14. $this->assertSame([], $this->entreesDAudit($cabinet, ActionAuditee::PieceDeChargeBloquee))
15. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
16. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
