# `tests/Feature/Demonstration/RenouvellementTest.php`

- **Sort du fichier** : retirer
- **Module** : 26 (2)
- **Objet** : Site de démonstration (copies, bases modèles, lien, messages signés) : supprimé par le premier lot.
- **Tests** : 2 ; **assertions** (développées dans les aides) : 22 ; sorts : retirer 2

## `test_le_renouvellement_change_l_empreinte_et_la_generation_sans_changer_la_fin_et_attend_l_accuse`

- **Ligne** : 37
- **Sort** : retirer
- **Module** : 26
- **Clé** : —
- **Données de départ** : préparation : setUp ; aides : `proprietaireDe()`, `ouvrirUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-11-18 10:30:00'))` ; `$this->travelTo(self::aParis('2026-11-18 10:42:00'))` ; `$this->travelTo(self::aParis('2026-11-18 10:43:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(DemanderUneDemonstrationAction::class)` ; `->handle($proprietaire, null, null)` ; `app(TenantContext::class)` ; `app(RenouvelerLeLienDeLaDemonstrationAction::class)` ; `->handle($proprietaire, 'password', null)` ; `$this->artisan('demonstration:relancer-les-messages')`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (12) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertNotSame($creee->demonstration->empreinte_du_lien, $relue->empreinte_du_lien)
3. $this->assertSame(Demonstration::empreinteDuLien((string) $renouvelee->lien), $relue->empreinte_du_lien)
4. $this->assertSame([2, null], [$relue->generation_du_lien, $relue->generation_confirmee])
5. $this->assertSame($enUtc($attendu), $obtenu === null ? null : $enUtc($obtenu), $message) ⟵ TestCase::assertMemeInstant()
6. $this->assertMemeInstant($creee->demonstration->fin_le, $relue->fin_le)
7. $this->assertContains(CarteDeLaDemonstration::PHRASE_COUPURE_EN_COURS, $this->notes($proprietaire))
8. ->assertSuccessful()
9. $this->assertNotContains(CarteDeLaDemonstration::PHRASE_COUPURE_EN_COURS, $notes)
10. $this->assertContains('Ancien lien coupé le 18/11/2026 à 10:43.', $notes)
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_sans_accuse_en_quinze_minutes_l_editeur_est_prevenu_une_fois_et_la_carte_le_dit`

- **Ligne** : 63
- **Sort** : retirer
- **Module** : 26
- **Clé** : —
- **Données de départ** : préparation : setUp ; aides : `proprietaireDe()`, `ouvrirUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-11-18 10:30:00'))` ; `$this->travelTo(self::aParis('2026-11-18 10:44:00'))` ; `$this->travelTo(self::aParis('2026-11-18 10:46:00'))` ; `$this->travelTo(self::aParis('2026-11-18 10:51:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(DemanderUneDemonstrationAction::class)` ; `->handle($proprietaire, null, null)` ; `app(TenantContext::class)` ; `app(RenouvelerLeLienDeLaDemonstrationAction::class)` ; `->handle($proprietaire, 'password', null)` ; `$this->artisan('demonstration:relancer-les-messages')`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertSuccessful()
3. Mail::assertNotSent(AlerteEditeurMail::class)
4. $this->assertNotContains('Ancien lien coupé le 18/11/2026 à 10:44.', $this->notes($proprietaire))
5. ->assertSuccessful()
6. ->assertSuccessful()
7. Mail::assertSent(AlerteEditeurMail::class, 1)
8. $this->assertContains(CarteDeLaDemonstration::PHRASE_COUPURE_EN_RETARD, $this->notes($proprietaire))
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
