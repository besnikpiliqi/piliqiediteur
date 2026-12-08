# `tests/Feature/Societe/SeuilDuTrimestrielTest.php`

- **Sort du fichier** : adapter
- **Module** : 3 (4)
- **Objet** : Identité et paramètres fiscaux de la société, régime de TVA.
- **Tests** : 4 ; **assertions** (développées dans les aides) : 36 ; sorts : adapter 3, garder 1

## `test_le_seuil_tout_juste_n_avertit_pas_et_un_centime_de_plus_avertit`

- **Ligne** : 60
- **Sort** : adapter
- **Module** : 3
- **Clé** : à reprendre par le module 3
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `responsableDeTest()` ; horloge : `$this->travelTo(self::aParis('2026-11-05 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->vendre($lyon, 1000, '1320.00')` ; `app(SeuilDuTrimestriel::class)` ; `$this->vendre($paris, 1, '0.01')` ; `app(TenantContext::class)` ; `app(EnregistrerAvoirAction::class)` ; `->handle(self::responsableDeTest($paris), $gomme->client, [['ligne_facture_id' => $gomme->lignes->sole()->id, 'quantite' => 1]], 'Retour')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame(110000000, app(SeuilDuTrimestriel::class)->chiffreDAffaires($societe, 2026))
3. $this->assertNull(app(SeuilDuTrimestriel::class)->anneeASignaler($societe->fresh()))
4. $this->assertSame(110000001, app(SeuilDuTrimestriel::class)->chiffreDAffaires($societe, 2026))
5. $this->assertSame(2026, app(SeuilDuTrimestriel::class)->anneeASignaler($societe->fresh()))
6. $this->assertSame(110000000, app(SeuilDuTrimestriel::class)->chiffreDAffaires($societe, 2026))
7. $this->assertNull(app(SeuilDuTrimestriel::class)->anneeASignaler($societe->fresh()))
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_au_mensuel_ou_en_franchise_jamais_d_avertissement`

- **Ligne** : 85
- **Sort** : garder
- **Module** : 3
- **Clé** : à reprendre par le module 3
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-11-05 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->vendre($lyon, 1000, '1320.00')` ; `$this->vendre($lyon, 1, '0.01')` ; `app(SeuilDuTrimestriel::class)`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertNull(app(SeuilDuTrimestriel::class)->anneeASignaler($societe->fresh()))
3. $this->assertNull($this->ligne($this->proprietaireDe($lyon), $lyon))
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_ligne_se_montre_au_proprietaire_et_a_l_administrateur_qui_regle_la_fiscalite`

- **Ligne** : 102
- **Sort** : adapter
- **Module** : 3
- **Clé** : à reprendre par le module 3
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `administrateur()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-11-05 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->vendre($lyon, 1000, '1320.00')` ; `$this->vendre($lyon, 1, '0.01')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame(['Votre chiffre d\'affaires de l\'année dépasse 1 100 000 € : la déclaration de TVA devient mensuelle. Vérifiez votre régime de TVA.', UrgenceAFaire::Orange, 'Ouvrir les réglages fiscaux', ParametresFiscauxSociete::getUrl(panel: 'societe', tenant: $lyon->societe), '2026-01-01', SeuilDuTrimestriel::PRECISION,], [$ligne?->phrase, $ligne?->urgence, $ligne?->bouton, $ligne?->url, $ligne?->date, $ligne?->precision])
3. $this->assertStringContainsString('PILIQI ne voit ni vos acquisitions taxables ni les ventes faites hors de PILIQI.', SeuilDuTrimestriel::PRECISION)
4. $this->assertNotNull($this->ligne($fiscal, $lyon))
5. $this->assertNull($this->ligne($sansLaFiscalite, $lyon))
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_c_est_verifie_s_inscrit_au_journal_d_audit_une_fois_par_annee`

- **Ligne** : 133
- **Sort** : adapter
- **Module** : 3
- **Clé** : à reprendre par le module 3
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `proprietaireDe()`, `administrateur()`, `membre()` ; horloge : `$this->travelTo(self::aParis('2026-11-05 10:00:00'))` ; `$this->travelTo(self::aParis('2027-02-10 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->verifier($proprietaire, $lyon)` ; `$this->vendre($lyon, 1000, '1320.00')` ; `$this->vendre($lyon, 1, '0.01')` ; `$this->verifier($sansLaFiscalite, $lyon)` ; `$this->verifier($vendeur, $lyon)` ; `Livewire::test(TableauDeBord::class)` ; `->callAction('verifierLeSeuil')` ; `app(SeuilDuTrimestriel::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (15) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => $this->verifier($proprietaire, $lyon), LogicException::class, VerifierLeSeuilDuTrimestrielAction::RIEN_A_VERIFIER)
3. $this->assertThrows(fn () => $this->verifier($sansLaFiscalite, $lyon), AuthorizationException::class, VerifierLeSeuilDuTrimestrielAction::REFUS)
4. $this->assertThrows(fn () => $this->verifier($vendeur, $lyon), AuthorizationException::class, VerifierLeSeuilDuTrimestrielAction::REFUS)
5. ->assertSee(SeuilDuTrimestriel::PHRASE)
6. ->assertNotified('Régime de TVA vérifié pour cette année.')
7. $this->assertCount(1, $entrees)
8. $this->assertSame(['annee' => 2026, 'chiffre_d_affaires_ht' => 110000001, 'regime_tva' => 'reel_normal_trimestriel'], $valeurs)
9. $this->assertNull($this->ligne($proprietaire, $lyon))
10. $this->assertThrows(fn () => $this->verifier($proprietaire, $lyon), LogicException::class, VerifierLeSeuilDuTrimestrielAction::DEJA_VERIFIE)
11. $this->assertNull($this->ligne($proprietaire, $lyon))
12. $this->assertSame(2027, app(SeuilDuTrimestriel::class)->anneeASignaler($societe->fresh()))
13. $this->assertSame('2027-01-01', $this->ligne($proprietaire, $lyon)?->date)
14. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
15. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
