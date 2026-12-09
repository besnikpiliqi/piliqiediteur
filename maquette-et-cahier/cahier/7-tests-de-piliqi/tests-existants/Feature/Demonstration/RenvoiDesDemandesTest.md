# `tests/Feature/Demonstration/RenvoiDesDemandesTest.php`

- **Sort du fichier** : retirer
- **Module** : 26 (2)
- **Objet** : Site de démonstration (copies, bases modèles, lien, messages signés) : supprimé par le premier lot.
- **Tests** : 2 ; **assertions** (développées dans les aides) : 23 ; sorts : retirer 2

## `test_chaque_demande_en_cours_repart_identique_et_une_demonstration_terminee_non`

- **Ligne** : 36
- **Sort** : retirer
- **Module** : 26
- **Clé** : —
- **Données de départ** : préparation : setUp ; aides : `proprietaireDe()`, `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `app(DemanderUneDemonstrationAction::class)` ; `->handle($proprietaire, null, null)` ; `app(TerminerLaDemonstrationAction::class)` ; `->handle($terminee->societe()->firstOrFail(), CauseDeLaFin::TrenteJours)` ; `$this->artisan('demonstration:renvoyer-les-demandes')`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (12) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
3. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
4. ->assertSuccessful()
5. ->expectsOutputToContain('2 demande(s) renvoyée(s)')
6. ->assertSuccessful()
7. $this->assertCount(4, $renvoyes, 'Deux démonstrations en cours, deux passages : quatre « creer ».')
8. $this->assertContains($sansEnvoi($renvoye), $attendus, 'Le « creer » renvoyé est celui de la demande : même référence, même repère, même lien, même fin.')
9. $this->assertNotContains($termineeReference, array_column($renvoyes, 'reference'), 'Une démonstration terminée ne repart pas.')
10. $this->assertSame(3, Demonstration::query()->withoutGlobalScopes()->count(), 'Aucune démonstration nouvelle.')
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_apres_un_renouvellement_le_creer_renvoye_porte_le_lien_en_cours_jamais_l_ancien`

- **Ligne** : 69
- **Sort** : retirer
- **Module** : 26
- **Clé** : —
- **Données de départ** : préparation : setUp ; aides : `proprietaireDe()`, `ouvrirUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-11-18 10:30:00'))` ; `$this->travelTo(self::aParis('2026-11-18 10:42:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(DemanderUneDemonstrationAction::class)` ; `->handle($proprietaire, null, null)` ; `app(TenantContext::class)` ; `app(RenouvelerLeLienDeLaDemonstrationAction::class)` ; `->handle($proprietaire, 'password', null)` ; `$this->artisan('demonstration:renvoyer-les-demandes')`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (11) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertSuccessful()
3. $this->assertCount(1, $renvoyes)
4. $this->assertSame('creer', $renvoyes[0]['quoi'])
5. $this->assertSame($creee->demonstration->reference, $renvoyes[0]['reference'])
6. $this->assertSame(Demonstration::empreinteDuLien((string) $renouvelee->lien), $renvoyes[0]['empreinte_du_lien'], 'Le lien en cours, jamais celui que le renouvellement a coupé.')
7. $this->assertNotSame($creee->demonstration->empreinte_du_lien, $renvoyes[0]['empreinte_du_lien'])
8. $this->assertSame(2, $renvoyes[0]['generation'])
9. $this->assertSame($creee->demonstration->repere, $renvoyes[0]['repere'], 'Même repère.')
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
