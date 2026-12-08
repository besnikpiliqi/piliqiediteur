# `tests/Feature/Fichiers/PiecesDeVerificationTest.php`

- **Sort du fichier** : garder
- **Module** : 2 (4)
- **Objet** : Pièces de la vérification de la société.
- **Tests** : 4 ; **assertions** (développées dans les aides) : 63 ; sorts : garder 4

## `test_un_refus_de_securite_s_inscrit_au_journal_d_audit_sans_rien_enregistrer`

- **Ligne** : 67
- **Sort** : garder
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : préparation : setUp ; aides : `societeDontLesCourriersNeSontPasParvenus()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->deposer(TypePiece::Kbis, new PieceDeposee('kbis.pdf', $actif))` ; `$this->deposer(TypePiece::Identite, new PieceDeposee("carte\u{202E}gpj.exe", $eicar))` ; `$this->deposer(TypePiece::Autre, new PieceDeposee('vide.pdf', ''))` ; `app(TenantContext::class)`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (17) :

~~~~~
1. $this->fail("Refus attendu : {$raison->value}") ⟵ PiecesDeVerificationTest::assertRefus()
2. $this->assertSame($raison, $refus->raison) ⟵ PiecesDeVerificationTest::assertRefus()
3. $this->assertRefus(RaisonDuRefus::PdfActif, fn () => $this->deposer(TypePiece::Kbis, new PieceDeposee('kbis.pdf', $actif)))
4. $this->fail("Refus attendu : {$raison->value}") ⟵ PiecesDeVerificationTest::assertRefus()
5. $this->assertSame($raison, $refus->raison) ⟵ PiecesDeVerificationTest::assertRefus()
6. $this->assertRefus(RaisonDuRefus::Menace, fn () => $this->deposer(TypePiece::Identite, new PieceDeposee("carte\u{202E}gpj.exe", $eicar)))
7. $this->fail("Refus attendu : {$raison->value}") ⟵ PiecesDeVerificationTest::assertRefus()
8. $this->assertSame($raison, $refus->raison) ⟵ PiecesDeVerificationTest::assertRefus()
9. $this->assertRefus(RaisonDuRefus::Vide, fn () => $this->deposer(TypePiece::Autre, new PieceDeposee('vide.pdf', '')))
10. $this->assertSame(0, app(TenantContext::class)->runAsSociete($this->societe, fn (): int => PieceVerification::query()->count()))
11. $this->assertSame([], Storage::disk(PiecesDeVerification::DISQUE)->allFiles())
12. $this->assertSame([['detail' => ['javascript', 'action_automatique'], 'empreinte_recue' => hash('sha256', $actif), 'nom_recu' => 'kbis.pdf', 'raison' => 'pdf_actif', 'taille_recue' => strlen($actif), 'type_piece' => 'kbis',], ['detail' => AntivirusFactice::MENACE, 'empreinte_recue' => hash('sha256', $eicar), 'nom_recu' => "carte\u{202E}gpj.exe", 'raison' => 'menace', 'taille_recue' => strlen($eicar), 'type_piece' => 'identite',],], array_map(fn ($entree): ?array => $entree->nouvelles_valeurs, $this->entreesDAudit($this->societe, ActionAuditee::PieceDeVerificationRefusee)))
13. $this->assertSame([$this->proprietaire->id], array_values(array_unique(array_map(fn ($entree): ?int => $entree->auteur_id, $this->entreesDAudit($this->societe, ActionAuditee::PieceDeVerificationRefusee)))))
14. Notification::assertSentToTimes($this->proprietaire, AvisDeLAntivirus::class, 1)
15. Notification::assertSentTo($this->proprietaire, AvisDeLAntivirus::class, fn (AvisDeLAntivirus $avis): bool => $avis->titre === 'Fichier refusé par l\'antivirus' && str_contains($avis->texte, AntivirusFactice::MENACE) && ! str_contains($avis->texte, "\u{202E}"))
16. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
17. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_piece_acceptee_porte_le_nom_de_son_type_et_l_audit_le_fichier_recu`

- **Ligne** : 109
- **Sort** : garder
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : préparation : setUp ; aides : `societeDontLesCourriersNeSontPasParvenus()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->deposer(TypePiece::Identite, new PieceDeposee('photo.bat', $photo))`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (5) :

~~~~~
1. $this->assertSame(['photo.jpg', 'image/jpeg'], [$piece->nom, $piece->type_mime])
2. $this->assertNotSame(hash('sha256', $photo), $piece->empreinte)
3. $this->assertSame(['empreinte' => $piece->empreinte, 'empreinte_recue' => hash('sha256', $photo), 'nom' => 'photo.jpg', 'nom_recu' => 'photo.bat', 'taille_recue' => strlen($photo), 'type_piece' => 'identite',], $this->entreesDAudit($this->societe, ActionAuditee::PieceDeposee)[0]->nouvelles_valeurs)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_consultation_bloque_une_piece_reconnue_comme_une_menace_et_n_ecrit_que_les_autres`

- **Ligne** : 137
- **Sort** : garder
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : préparation : setUp ; aides : `societeDontLesCourriersNeSontPasParvenus()` ; horloge : `$this->travelTo(self::aParis('2026-10-21 10:00:01'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->deposer(TypePiece::Kbis, new PieceDeposee('Kbis.exe', FichiersDeTest::pdf('Extrait Kbis')))` ; `$this->deposer(TypePiece::Identite, new PieceDeposee('cni.bat', FichiersDeTest::jpeg()))` ; `app(DeposerUnePieceAction::class)` ; `->handle($autre->proprietaire()->sole(), $autre, TypePiece::Kbis, new PieceDeposee('kbis.pdf', FichiersDeTest::pdf('Extrait Kbis')))` ; `app(TenantContext::class)`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (30) :

~~~~~
1. ->shouldReceive('put')->andReturnUsing(function (string $chemin, string $contenu) use ($ecrits): int|false { $ecrits->fichiers[basename($chemin)] = $contenu; return file_put_contents($chemin, $contenu); }) ⟵ PiecesDeVerificationTest::fichiersEcrits()
2. ->expectsQuestion('Nom de l\'opérateur', 'alice') ⟵ PiecesDeVerificationTest::consulter()
3. ->expectsQuestion('Secret de l\'opérateur', 'secret-d-alice') ⟵ PiecesDeVerificationTest::consulter()
4. ->expectsOutputToContain('Pièce kbis bloquée par l\'antivirus')
5. ->expectsQuestion('Appuyez sur Entrée une fois l\'examen terminé : le dossier sera effacé', '')
6. ->assertSuccessful()
7. $this->assertSame(["piece-{$identite->id}-identite.jpg"], array_keys($ecrits->fichiers))
8. $this->assertSame($identite->empreinte, hash('sha256', $ecrits->fichiers["piece-{$identite->id}-identite.jpg"]))
9. $this->assertSame(2, $antivirus->analyses)
10. $this->assertSame('Pdf.Exploit.Nouveau', $kbis->menace)
11. $this->assertSame($enUtc($attendu), $obtenu === null ? null : $enUtc($obtenu), $message) ⟵ TestCase::assertMemeInstant()
12. $this->assertMemeInstant(self::aParis('2026-10-21 10:00:01'), $kbis->bloquee_le)
13. ->assertExists((string) $kbis->chemin)
14. $this->assertSame($enUtc($attendu), $obtenu === null ? null : $enUtc($obtenu), $message) ⟵ TestCase::assertMemeInstant()
15. $this->assertMemeInstant(self::aParis('2026-10-21 10:00:01'), $this->relire($identite)->analysee_le)
16. $this->assertSame([['empreinte' => $kbis->empreinte, 'menace' => 'Pdf.Exploit.Nouveau', 'nom' => 'Kbis.pdf', 'type_piece' => 'kbis',]], array_map(fn ($entree): ?array => $entree->nouvelles_valeurs, $bloquee))
17. $this->assertNull($bloquee[0]->auteur_id)
18. $this->assertSame(['identite'], $this->entreesDAudit($this->societe, ActionAuditee::PiecesConsultees)[0]->nouvelles_valeurs['pieces'])
19. Notification::assertSentToTimes($this->proprietaire, AvisDeLAntivirus::class, 1)
20. $this->assertSame($enUtc($attendu), $obtenu === null ? null : $enUtc($obtenu), $message) ⟵ TestCase::assertMemeInstant()
21. $this->assertMemeInstant(self::aParis('2026-10-20 10:00:00'), app(TenantContext::class)->runAsSociete($autre, fn () => PieceVerification::query()->findOrFail($piecesDeLAutre->id)->analysee_le))
22. ->expectsQuestion('Nom de l\'opérateur', 'alice') ⟵ PiecesDeVerificationTest::consulter()
23. ->expectsQuestion('Secret de l\'opérateur', 'secret-d-alice') ⟵ PiecesDeVerificationTest::consulter()
24. ->expectsOutputToContain('Pièce kbis bloquée par l\'antivirus')
25. ->expectsQuestion('Appuyez sur Entrée une fois l\'examen terminé : le dossier sera effacé', '')
26. ->assertSuccessful()
27. $this->assertSame(2, $antivirus->analyses, 'Une pièce bloquée, ou analysée il y a moins de 24 heures, ne repasse pas par l\'antivirus.')
28. Notification::assertSentToTimes($this->proprietaire, AvisDeLAntivirus::class, 1)
29. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
30. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_antivirus_injoignable_arrete_l_examen`

- **Ligne** : 185
- **Sort** : garder
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : préparation : setUp ; aides : `societeDontLesCourriersNeSontPasParvenus()` ; horloge : `$this->travelTo(self::aParis('2026-10-21 10:00:01'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->deposer(TypePiece::Kbis, new PieceDeposee('kbis.pdf', FichiersDeTest::pdf('Extrait Kbis')))`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (11) :

~~~~~
1. ->shouldReceive('put')->andReturnUsing(function (string $chemin, string $contenu) use ($ecrits): int|false { $ecrits->fichiers[basename($chemin)] = $contenu; return file_put_contents($chemin, $contenu); }) ⟵ PiecesDeVerificationTest::fichiersEcrits()
2. ->expectsQuestion('Nom de l\'opérateur', 'alice') ⟵ PiecesDeVerificationTest::consulter()
3. ->expectsQuestion('Secret de l\'opérateur', 'secret-d-alice') ⟵ PiecesDeVerificationTest::consulter()
4. ->expectsOutputToContain('L\'antivirus ne répond pas')
5. ->assertFailed()
6. $this->assertSame([], $ecrits->fichiers)
7. $this->assertSame([], PiecesDeVerification::dossiersDExamen())
8. $this->assertNull($this->relire($kbis)->bloquee_le)
9. $this->assertSame([], $this->entreesDAudit($this->societe, ActionAuditee::PiecesConsultees))
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
