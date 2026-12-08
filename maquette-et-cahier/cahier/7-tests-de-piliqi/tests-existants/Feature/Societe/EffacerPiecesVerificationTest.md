# `tests/Feature/Societe/EffacerPiecesVerificationTest.php`

- **Sort du fichier** : garder
- **Module** : 2 (3)
- **Objet** : Inscription, vérification de la société et connexion du propriétaire.
- **Tests** : 3 ; **assertions** (développées dans les aides) : 17 ; sorts : garder 3

## `test_une_piece_s_efface_au_dernier_passage_avant_ses_trente_jours`

- **Ligne** : 38
- **Sort** : garder
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : aides : `inscrireUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-10-18 10:00:00'))` ; `$this->travelTo(self::aParis('2026-11-02 10:00:00'))` ; `$this->travelTo(self::aParis('2026-12-02 08:00:00'))` ; `$this->travelTo(self::aParis('2026-12-02 09:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(EnvoyerCodeDeConfirmationAction::class)` ; `app(DeposerUnePieceAction::class)` ; `->handle($societe->proprietaire, $societe->fresh(), TypePiece::Identite, new PieceDeposee('carte.pdf', FichiersDeTest::pdf('Carte d\'identité de Jean…` ; `$this->artisan('app:effacer-pieces-verification')` ; `app(TenantContext::class)`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (7) :

~~~~~
1. ->assertSuccessful()
2. ->assertExists($chemin)
3. ->assertSuccessful()
4. ->assertMissing($chemin)
5. $this->assertSame([null, self::aParis('2026-12-02 09:00:00')->getTimestamp()], [$piece->chemin, $piece->effacee_le->getTimestamp()])
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_toutes_les_pieces_echues_s_effacent_en_un_passage_meme_au_dela_d_un_lot`

- **Ligne** : 64
- **Sort** : garder
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : aides : `inscrireUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-12-02 09:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `DB::table('pieces_verification')` ; `$this->artisan('app:effacer-pieces-verification')`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (4) :

~~~~~
1. ->assertSuccessful()
2. $this->assertSame(0, PieceVerification::withoutGlobalScope(SocieteScope::class)->whereNull('effacee_le')->count())
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_envois_abandonnes_et_les_dossiers_d_examen_restes_s_effacent_apres_une_heure`

- **Ligne** : 104
- **Sort** : garder
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : aides : `figerALHeureDesFichiers()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->artisan('app:effacer-pieces-verification')`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (6) :

~~~~~
1. ->assertSuccessful()
2. $this->assertSame([false, true], [File::exists($abandonne), File::exists($envoiEnCours)])
3. $this->assertSame([false, true], [File::isDirectory($reste), File::isDirectory($examenEnCours)])
4. $this->assertSame([$examenEnCours], PiecesDeVerification::dossiersDExamen())
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
