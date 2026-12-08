# `tests/Feature/Facturation/RelancerFacturesImpayeesTest.php`

- **Sort du fichier** : adapter
- **Module** : 7 (13)
- **Objet** : Devis, envois, relances, preuves d'opération et ventes hors de France.
- **Tests** : 13 ; **assertions** (développées dans les aides) : 109 ; sorts : adapter 13

## `test_chaque_niveau_echu_part_une_seule_fois`

- **Ligne** : 46
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : aides : `factureImpayee()`, `magasinQuiRelance()` ; horloge : `$this->travelTo(self::aParis('2026-10-01 09:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (16) :

~~~~~
1. ->assertSuccessful() ⟵ RelancerFacturesImpayeesTest::relancerLe() → RelancerFacturesImpayeesTest::relancerMaintenant()
2. $this->assertSame([], $this->niveauxRelances($facture))
3. ->assertSuccessful() ⟵ RelancerFacturesImpayeesTest::relancerLe() → RelancerFacturesImpayeesTest::relancerMaintenant()
4. ->assertSuccessful() ⟵ RelancerFacturesImpayeesTest::relancerLe() → RelancerFacturesImpayeesTest::relancerMaintenant()
5. ->assertSuccessful() ⟵ RelancerFacturesImpayeesTest::relancerLe() → RelancerFacturesImpayeesTest::relancerMaintenant()
6. $this->assertSame([1], $this->niveauxRelances($facture))
7. ->assertSuccessful() ⟵ RelancerFacturesImpayeesTest::relancerLe() → RelancerFacturesImpayeesTest::relancerMaintenant()
8. ->assertSuccessful() ⟵ RelancerFacturesImpayeesTest::relancerLe() → RelancerFacturesImpayeesTest::relancerMaintenant()
9. $this->assertSame([1, 2], $this->niveauxRelances($facture))
10. ->assertSuccessful() ⟵ RelancerFacturesImpayeesTest::relancerLe() → RelancerFacturesImpayeesTest::relancerMaintenant()
11. ->assertSuccessful() ⟵ RelancerFacturesImpayeesTest::relancerLe() → RelancerFacturesImpayeesTest::relancerMaintenant()
12. $this->assertSame([1, 2, 3], $this->niveauxRelances($facture))
13. Mail::assertSent(DocumentMail::class, 3)
14. Mail::assertSent(DocumentMail::class, fn (DocumentMail $mail): bool => $mail->hasTo('client@exemple.fr') && $mail->hasSubject("Relance n°3 : Ticket de caisse {$facture->numero} — {$facture->magasin->nom}"))
15. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
16. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_facture_deja_tres_en_retard_recoit_les_relances_dans_l_ordre_et_au_rythme_des_delais`

- **Ligne** : 79
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : aides : `magasinQuiRelance()`, `factureImpayee()` ; horloge : `$this->travelTo(self::aParis('2026-10-01 09:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (12) :

~~~~~
1. ->assertSuccessful() ⟵ RelancerFacturesImpayeesTest::relancerLe() → RelancerFacturesImpayeesTest::relancerMaintenant()
2. ->assertSuccessful() ⟵ RelancerFacturesImpayeesTest::relancerLe() → RelancerFacturesImpayeesTest::relancerMaintenant()
3. ->assertSuccessful() ⟵ RelancerFacturesImpayeesTest::relancerLe() → RelancerFacturesImpayeesTest::relancerMaintenant()
4. $this->assertSame([1], $this->niveauxRelances($facture))
5. ->assertSuccessful() ⟵ RelancerFacturesImpayeesTest::relancerLe() → RelancerFacturesImpayeesTest::relancerMaintenant()
6. ->assertSuccessful() ⟵ RelancerFacturesImpayeesTest::relancerLe() → RelancerFacturesImpayeesTest::relancerMaintenant()
7. $this->assertSame([1, 2], $this->niveauxRelances($facture))
8. ->assertSuccessful() ⟵ RelancerFacturesImpayeesTest::relancerLe() → RelancerFacturesImpayeesTest::relancerMaintenant()
9. $this->assertSame([1, 2, 3], $this->niveauxRelances($facture))
10. Mail::assertSent(DocumentMail::class, 3)
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_relance_manuelle_n_est_jamais_redoublee`

- **Ligne** : 106
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : aides : `factureImpayee()`, `magasinQuiRelance()` ; horloge : `$this->travelTo(self::aParis('2026-10-01 09:00:00'))` ; `$this->travelTo(self::aParis('2026-10-10 14:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `->set($facture->magasin)` ; `app(EnvoyerDocumentAction::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. ->assertSuccessful() ⟵ RelancerFacturesImpayeesTest::relancerLe() → RelancerFacturesImpayeesTest::relancerMaintenant()
2. ->assertSuccessful() ⟵ RelancerFacturesImpayeesTest::relancerLe() → RelancerFacturesImpayeesTest::relancerMaintenant()
3. ->assertSuccessful() ⟵ RelancerFacturesImpayeesTest::relancerLe() → RelancerFacturesImpayeesTest::relancerMaintenant()
4. $this->assertSame([1, 2], $this->niveauxRelances($facture))
5. ->assertSuccessful() ⟵ RelancerFacturesImpayeesTest::relancerLe() → RelancerFacturesImpayeesTest::relancerMaintenant()
6. $this->assertSame([1, 2, 3], $this->niveauxRelances($facture))
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_relance_en_echec_repart_le_lendemain`

- **Ligne** : 129
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : aides : `factureImpayee()`, `magasinQuiRelance()` ; horloge : `$this->travelTo(self::aParis('2026-10-01 09:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. ->assertSuccessful() ⟵ RelancerFacturesImpayeesTest::relancerLe() → RelancerFacturesImpayeesTest::relancerMaintenant()
2. ->assertSuccessful() ⟵ RelancerFacturesImpayeesTest::relancerLe() → RelancerFacturesImpayeesTest::relancerMaintenant()
3. $this->assertSame([1], $this->niveauxRelances($facture))
4. $this->assertSame([StatutEnvoi::Envoye, null], [$relance->fresh()->statut, $relance->fresh()->erreur])
5. Mail::assertSent(DocumentMail::class, 2)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_facture_d_un_client_archive_est_relancee`

- **Ligne** : 149
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : aides : `factureImpayee()`, `magasinQuiRelance()` ; horloge : `$this->travelTo(self::aParis('2026-10-01 09:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. ->assertSuccessful() ⟵ RelancerFacturesImpayeesTest::relancerLe() → RelancerFacturesImpayeesTest::relancerMaintenant()
2. $this->assertSame([1], $this->niveauxRelances($facture))
3. Mail::assertSent(DocumentMail::class, fn (DocumentMail $mail): bool => $mail->hasTo('archive@exemple.fr'))
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_factures_reglees_corrigees_par_un_avoir_ou_sans_adresse_ne_sont_pas_relancees`

- **Ligne** : 162
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : fabriques : `Client` ; aides : `magasinQuiRelance()`, `factureImpayee()`, `produit()` ; horloge : `$this->travelTo(self::aParis('2026-10-01 09:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(EnregistrerAvoirAction::class)` ; `->handle(self::auteur(), $corrigeeParAvoir->client, [['ligne_facture_id' => $corrigeeParAvoir->lignes->first()->id, 'quantite' => 1]], 'Erreur')` ; `app(CreerFactureAction::class)` ; `->handle(self::auteur(), Client::factory()->create(['delai_paiement_jours' => 0]), [['produit_id' => $this->produit()->id, 'quantite' => 1]])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. ->assertSuccessful() ⟵ RelancerFacturesImpayeesTest::relancerLe() → RelancerFacturesImpayeesTest::relancerMaintenant()
2. Mail::assertSent(DocumentMail::class, 1)
3. Mail::assertSent(DocumentMail::class, fn (DocumentMail $mail): bool => $mail->hasTo('partielle@exemple.fr'))
4. $this->assertSame([], $this->niveauxRelances($facture))
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_ticket_sans_enregistrement_signe_ne_bloque_pas_les_autres_relances`

- **Ligne** : 191
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : fabriques : `Client` ; aides : `magasinQuiRelance()`, `produit()`, `factureImpayee()` ; horloge : `$this->travelTo(self::aParis('2026-10-01 09:00:00'))` ; `$this->travelTo(self::aParis('2026-10-08 09:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `->set($magasin)` ; `app(CreerFactureAction::class)` ; `->handle(self::auteur(), Client::factory()->create(['email' => 'anomalie@exemple.fr', 'delai_paiement_jours' => 0]), [['produit_id' => $this->produit…` ; `DB::table('factures')` ; `$this->artisan('app:relancer-factures-impayees')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (9) :

~~~~~
1. ->expectsOutputToContain('Facture TK-RELANCE-2026-000009 non relancée : Le ticket TK-RELANCE-2026-000009 n\'a aucun enregistrement signé au registre fiscal')
2. ->assertSuccessful()
3. $this->assertSame([], $this->niveauxRelances($sansEnregistrement))
4. $this->assertSame([1], $this->niveauxRelances($facture))
5. Mail::assertSent(DocumentMail::class, fn (DocumentMail $mail): bool => $mail->hasTo('client@exemple.fr'))
6. Mail::assertNotSent(DocumentMail::class, fn (DocumentMail $mail): bool => $mail->hasTo('anomalie@exemple.fr'))
7. Exceptions::assertReported(DocumentSansEnregistrementSigneException::class)
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_magasin_aux_relances_desactivees_ne_relance_rien`

- **Ligne** : 216
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : aides : `magasinQuiRelance()`, `factureImpayee()` ; horloge : `$this->travelTo(self::aParis('2026-10-01 09:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. ->assertSuccessful() ⟵ RelancerFacturesImpayeesTest::relancerLe() → RelancerFacturesImpayeesTest::relancerMaintenant()
2. Mail::assertNothingSent()
3. $this->assertSame([], $this->niveauxRelances($facture))
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_magasin_suspendu_ne_relance_rien`

- **Ligne** : 230
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : aides : `magasinQuiRelance()`, `factureImpayee()` ; horloge : `$this->travelTo(self::aParis('2026-10-01 09:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. ->assertSuccessful() ⟵ RelancerFacturesImpayeesTest::relancerLe() → RelancerFacturesImpayeesTest::relancerMaintenant()
2. $this->assertSame([], $this->niveauxRelances($facture))
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_chaque_magasin_relance_selon_ses_reglages_et_ses_factures`

- **Ligne** : 247
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : fabriques : `Magasin` ; aides : `magasinQuiRelance()`, `factureImpayee()` ; horloge : `$this->travelTo(self::aParis('2026-10-01 09:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (9) :

~~~~~
1. ->assertSuccessful() ⟵ RelancerFacturesImpayeesTest::relancerLe() → RelancerFacturesImpayeesTest::relancerMaintenant()
2. $this->assertSame([], $this->niveauxRelances($factureDeA))
3. $this->assertSame([1], $this->niveauxRelances($factureDeB))
4. $this->assertSame([], $this->niveauxRelances($factureDeC))
5. $this->assertSame([$magasinB->id], EnvoiDocument::query()->withoutGlobalScopes()->pluck('magasin_id')->all())
6. Mail::assertSent(DocumentMail::class, fn (DocumentMail $mail): bool => $mail->hasTo('b@exemple.fr'))
7. Mail::assertNotSent(DocumentMail::class, fn (DocumentMail $mail): bool => $mail->hasTo('a@exemple.fr') || $mail->hasTo('c@exemple.fr'))
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_relances_partent_chaque_matin_a_9_heures_heure_de_paris`

- **Ligne** : 277
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : aides : `factureImpayee()`, `magasinQuiRelance()` ; horloge : `$this->travelTo(self::aParis('2026-10-01 09:00:00'))` ; `$this->travelTo($instant)` ; `$this->travelTo(self::aParis('2026-10-08 11:30:00'))` ; `$this->travelTo(self::aParis('2026-10-08 12:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->artisan('schedule:list')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (10) :

~~~~~
1. ->assertSuccessful()
2. $this->assertTrue($this->relanceDue(), $instant->toIso8601String())
3. ->assertSuccessful() ⟵ RelancerFacturesImpayeesTest::relancerMaintenant()
4. $this->assertSame($niveaux, $this->niveauxRelances($facture), $instant->toIso8601String())
5. ->assertSuccessful() ⟵ RelancerFacturesImpayeesTest::relancerMaintenant()
6. $this->assertSame([], $this->niveauxRelances($factureTardive))
7. ->assertSuccessful() ⟵ RelancerFacturesImpayeesTest::relancerMaintenant()
8. $this->assertSame([1], $this->niveauxRelances($factureTardive))
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_seuls_les_professionnels_sont_relances_sauf_si_le_magasin_relance_aussi_les_particuliers`

- **Ligne** : 315
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `factureImpayee()`, `produit()` ; horloge : `$this->travelTo(self::aParis('2026-10-01 09:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(EmettreFactureAction::class)` ; `->handle(self::auteur(), app(CreerFactureAction::class)->handle(self::auteur(), $comptoir, [['produit_id' => $this->produit()->id, 'quantite' => 1]]))` ; `app(CreerFactureAction::class)` ; `->handle(self::auteur(), $comptoir, [['produit_id' => $this->produit()->id, 'quantite' => 1]])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertSuccessful() ⟵ RelancerFacturesImpayeesTest::relancerLe() → RelancerFacturesImpayeesTest::relancerMaintenant()
3. $this->assertSame([[1], [], [], []], $niveaux())
4. ->assertSuccessful() ⟵ RelancerFacturesImpayeesTest::relancerLe() → RelancerFacturesImpayeesTest::relancerMaintenant()
5. $this->assertSame([[1], [1], [], []], $niveaux())
6. Mail::assertSent(DocumentMail::class, 2)
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_relance_a_un_particulier_ne_parle_ni_de_penalites_ni_de_l_indemnite`

- **Ligne** : 348
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : aides : `factureImpayee()`, `magasinQuiRelance()`, `responsableDeTest()` ; horloge : `$this->travelTo(self::aParis('2026-10-01 09:00:00'))` ; `$this->travelTo(self::aParis('2026-10-09 09:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `->set($facture->magasin)` ; `app(EnvoyerDocumentAction::class)` ; `app(FacturePdfGenerator::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (10) :

~~~~~
1. ->assertSuccessful() ⟵ RelancerFacturesImpayeesTest::relancerLe() → RelancerFacturesImpayeesTest::relancerMaintenant()
2. $this->assertSame([1, 2], $this->niveauxRelances($facture))
3. Mail::assertSent(DocumentMail::class, function (DocumentMail $mail) use (&$textes): bool { $textes[] = html_entity_decode($mail->render(), ENT_QUOTES); return true; })
4. $this->assertCount(4, $textes)
5. $this->assertStringNotContainsStringIgnoringCase('pénalité', $texte)
6. $this->assertStringNotContainsStringIgnoringCase('indemnité forfaitaire', $texte)
7. $this->assertStringNotContainsString('40,00 €', $texte)
8. $this->assertStringNotContainsString('40 €', $texte)
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
