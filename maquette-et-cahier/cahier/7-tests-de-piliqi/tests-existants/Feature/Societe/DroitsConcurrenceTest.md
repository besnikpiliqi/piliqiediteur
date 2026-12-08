# `tests/Feature/Societe/DroitsConcurrenceTest.php`

- **Sort du fichier** : adapter
- **Module** : 1 (7)
- **Objet** : Société, établissements, équipe, comptes et journal d'audit.
- **Tests** : 7 ; **assertions** (développées dans les aides) : 66 ; sorts : adapter 7

## `test_deux_responsables_modifiant_le_meme_vendeur_se_suivent_et_le_jet_130_reste_coherent`

- **Ligne** : 73
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/DroitsDansLaTransactionConcurrenceTest` · `test_case_decochee_entre_le_controle_et_l_ecriture_refuse`
- **Données de départ** : aides : `ouvrirUneSociete()`, `responsable()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ModifierMembreAction::class)` ; `->handle(User::query()->findOrFail($secondId), User::query()->findOrFail($vendeurId), RoleMagasin::Vendeur, [PermissionRegistry::PRODUIT_VIEW])` ; `->handle($premier, $vendeur, RoleMagasin::Vendeur, [PermissionRegistry::FACTURE_VIEW])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->fail("Au bout de {$limite} s, l'autre processus tourne sans attendre de verrou que tient le test : l'opération concurrente ne passerait pas après celle du test.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::concurrencerDesQueLeRegistreEstVerrouille() → TestCase::attendreQueLeProcessusAttendeUnVerrou()
3. $this->assertInstanceOf(InvokedProcess::class, $concurrente) ⟵ DroitsConcurrenceTest::attendreLaReussite()
4. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ DroitsConcurrenceTest::attendreLaReussite() → TestCase::attendreLeProcessusConcurrent()
5. $this->assertTrue($resultat->successful(), $resultat->errorOutput()) ⟵ DroitsConcurrenceTest::attendreLaReussite()
6. $this->assertSame([[null, [PermissionRegistry::CLIENT_VIEW]], [[PermissionRegistry::CLIENT_VIEW], [PermissionRegistry::FACTURE_VIEW]], [[PermissionRegistry::FACTURE_VIEW], [PermissionRegistry::PRODUIT_VIEW]],], array_map(fn (array $details): array => [$details['avant']['permissions'] ?? null, $details['apres']['permissions']], $siens))
7. $this->assertSame([PermissionRegistry::PRODUIT_VIEW], Affectation::query()->where('user_id', $vendeur->id)->sole()->autorisations())
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_deux_creations_simultanees_du_meme_jeton_pour_deux_demandes_n_en_retiennent_qu_une`

- **Ligne** : 103
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/CreerUnCompteConcurrenceTest` · `test_demande_repetee_ne_cree_qu_un_compte`
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `app(CreerMembreAction::class)` ; `->handle(User::query()->findOrFail($proprietaireId), $magasin, ['name' => 'Copie'], RoleMagasin::Observateur, null, $jeton)` ; `->handle($proprietaire, $magasin, ['name' => 'Paul'], RoleMagasin::Vendeur, null, $jeton)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->fail("Au bout de {$limite} s, l'autre processus tourne sans attendre de verrou que tient le test : l'opération concurrente ne passerait pas après celle du test.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::concurrencerDesQueLeRegistreEstVerrouille() → TestCase::attendreQueLeProcessusAttendeUnVerrou()
3. $this->assertInstanceOf(InvokedProcess::class, $concurrente) ⟵ DroitsConcurrenceTest::attendreLEchec()
4. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ DroitsConcurrenceTest::attendreLEchec() → TestCase::attendreLeProcessusConcurrent()
5. $this->assertFalse($resultat->successful(), 'L\'opération concurrente aurait dû être refusée.') ⟵ DroitsConcurrenceTest::attendreLEchec()
6. $this->assertStringContainsString(CreationDesComptes::MESSAGE_DEMANDE_DEJA_SERVIE, $resultat)
7. $this->assertSame(['Paul'], User::query()->where('societe_id', $magasin->societe_id)->whereIn('name', ['Paul', 'Copie'])->pluck('name')->all())
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_retrait_des_droits_d_un_responsable_et_sa_modification_d_un_vendeur_simultanes_ne_donnent_jamais_un_droit_retire`

- **Ligne** : 127
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/DroitsDansLaTransactionConcurrenceTest` · `test_case_decochee_entre_le_controle_et_l_ecriture_refuse`
- **Données de départ** : aides : `ouvrirUneSociete()`, `responsable()`, `membre()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ModifierMembreAction::class)` ; `->handle(User::query()->findOrFail($responsableId), User::query()->findOrFail($vendeurId), RoleMagasin::Vendeur, self::toutesCellesDUnCompteDeLaSocie…` ; `->handle($this->proprietaireDe($magasin), $responsable, RoleMagasin::Vendeur)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->fail("Au bout de {$limite} s, l'autre processus tourne sans attendre de verrou que tient le test : l'opération concurrente ne passerait pas après celle du test.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::concurrencerDesQueLeRegistreEstVerrouille() → TestCase::attendreQueLeProcessusAttendeUnVerrou()
3. $this->assertStringContainsString(PorteeDesDroits::REFUS, $this->attendreLEchec($concurrente))
4. $this->assertInstanceOf(InvokedProcess::class, $concurrente) ⟵ DroitsConcurrenceTest::attendreLEchec()
5. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ DroitsConcurrenceTest::attendreLEchec() → TestCase::attendreLeProcessusConcurrent()
6. $this->assertFalse($resultat->successful(), 'L\'opération concurrente aurait dû être refusée.') ⟵ DroitsConcurrenceTest::attendreLEchec()
7. $this->assertSame([PermissionRegistry::CLIENT_VIEW], Affectation::query()->where('user_id', $vendeur->id)->sole()->autorisations())
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_retrait_de_l_autorisation_de_nommer_et_une_nomination_simultanees_ne_nomment_jamais_apres_le_retrait`

- **Ligne** : 149
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/DroitsDansLaTransactionConcurrenceTest` · `test_case_decochee_entre_le_controle_et_l_ecriture_refuse`
- **Données de départ** : aides : `ouvrirUneSociete()`, `administrateur()`, `membre()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ModifierMembreAction::class)` ; `->handle(User::query()->findOrFail($administrateurId), User::query()->findOrFail($vendeurId), RoleMagasin::Responsable)` ; `app(ModifierAdministrateurAction::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->fail("Au bout de {$limite} s, l'autre processus tourne sans attendre de verrou que tient le test : l'opération concurrente ne passerait pas après celle du test.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::concurrencerDesQueLeRegistreEstVerrouille() → TestCase::attendreQueLeProcessusAttendeUnVerrou()
3. $this->assertStringContainsString(PorteeDesDroits::REFUS, $this->attendreLEchec($concurrente))
4. $this->assertInstanceOf(InvokedProcess::class, $concurrente) ⟵ DroitsConcurrenceTest::attendreLEchec()
5. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ DroitsConcurrenceTest::attendreLEchec() → TestCase::attendreLeProcessusConcurrent()
6. $this->assertFalse($resultat->successful(), 'L\'opération concurrente aurait dû être refusée.') ⟵ DroitsConcurrenceTest::attendreLEchec()
7. $this->assertSame(RoleMagasin::Vendeur, Affectation::query()->where('user_id', $vendeur->id)->sole()->role)
8. $this->assertSame([], $administrateur->refresh()->autorisationsDeSociete())
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_retrait_d_autorisation_et_une_emission_simultanes_dans_le_meme_magasin_ne_laissent_jamais_passer_une_vente_non_autorisee`

- **Ligne** : 192
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/DroitsDansLaTransactionConcurrenceTest` · `test_case_decochee_entre_le_controle_et_l_ecriture_refuse`
- **Données de départ** : préparation : DataProvider ; aides : `ouvrirUneSociete()`, `membre()`, `preparerLeGeste()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `->set(Magasin::query()->findOrFail($magasinId))` ; `app(ModifierMembreAction::class)` ; `->handle($this->proprietaireDe($magasin), $vendeur, RoleMagasin::Vendeur, array_values(array_diff(self::toutesCellesDUnVendeur(), [$autorisation])))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->fail("Au bout de {$limite} s, l'autre processus tourne sans attendre de verrou que tient le test : l'opération concurrente ne passerait pas après celle du test.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::concurrencerDesQueLeRegistreEstVerrouille() → TestCase::attendreQueLeProcessusAttendeUnVerrou()
3. $this->assertStringContainsString(LecteurDesDroits::REFUS, $this->attendreLEchec($concurrente))
4. $this->assertInstanceOf(InvokedProcess::class, $concurrente) ⟵ DroitsConcurrenceTest::attendreLEchec()
5. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ DroitsConcurrenceTest::attendreLEchec() → TestCase::attendreLeProcessusConcurrent()
6. $this->assertFalse($resultat->successful(), 'L\'opération concurrente aurait dû être refusée.') ⟵ DroitsConcurrenceTest::attendreLEchec()
7. $this->assertSame($avant, $compter())
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_retrait_de_valider_et_une_validation_d_achat_simultanes_ne_valident_jamais_apres_le_retrait`

- **Ligne** : 217
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/DroitsDansLaTransactionConcurrenceTest` · `test_case_decochee_entre_le_controle_et_l_ecriture_refuse`
- **Entrée à créer** : `tests/Feature/Societe/DroitsConcurrenceTest` · `test_un_retrait_de_valider_et_une_validation_d_achat_simultanes_ne_valident_jamais_apres_le_retrait` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : fabriques : `Produit`, `Fournisseur` ; aides : `ouvrirUneSociete()`, `membre()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerFactureAchatAction::class)` ; `->handle($acheteur, Fournisseur::factory()->create(), [['produit_id' => $produit->id, 'quantite' => 3, 'prix_unitaire_ht' => 20]], ['date_facture' =>…` ; `app(TenantContext::class)` ; `->set(Magasin::query()->findOrFail($magasinId))` ; `app(ValiderFactureAchatAction::class)` ; `->handle(User::query()->findOrFail($acheteurId), FactureAchat::query()->findOrFail($factureAchatId))` ; `app(ModifierMembreAction::class)` ; `->handle($this->proprietaireDe($magasin), $acheteur, RoleMagasin::Vendeur, [PermissionRegistry::FACTURE_ACHAT_VIEW, PermissionRegistry::FACTURE_ACHAT…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->fail("Au bout de {$limite} s, l'autre processus tourne sans attendre de verrou que tient le test : l'opération concurrente ne passerait pas après celle du test.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ DroitsConcurrenceTest::concurrencerDesQueLesComptesSontVerrouilles() → TestCase::attendreQueLeProcessusAttendeUnVerrou()
3. $this->assertStringContainsString(LecteurDesDroits::REFUS, $this->attendreLEchec($concurrente))
4. $this->assertInstanceOf(InvokedProcess::class, $concurrente) ⟵ DroitsConcurrenceTest::attendreLEchec()
5. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ DroitsConcurrenceTest::attendreLEchec() → TestCase::attendreLeProcessusConcurrent()
6. $this->assertFalse($resultat->successful(), 'L\'opération concurrente aurait dû être refusée.') ⟵ DroitsConcurrenceTest::attendreLEchec()
7. $this->assertSame([StatutFactureAchat::Brouillon, null, 0], [$factureAchat->fresh()->statut, $factureAchat->fresh()->numero, $produit->fresh()->stock_quantite])
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_deux_ventes_sans_stock_dans_deux_magasins_ne_se_bloquent_pas_sur_la_societe`

- **Ligne** : 246
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/CreerUnCompteConcurrenceTest` · `test_demande_repetee_ne_cree_qu_un_compte`
- **Données de départ** : aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `responsable()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `->set($lyon)` ; `->set(Magasin::query()->findOrFail($parisId))` ; `app(VerificateurJournalAudit::class)` ; `->set($magasin)` ; `app(VerificateurIntegrite::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (11) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertTrue($termineeSansAttendre, 'La vente de Paris a attendu un verrou que tenait la vente de Lyon.')
3. $this->assertInstanceOf(InvokedProcess::class, $concurrente) ⟵ DroitsConcurrenceTest::attendreLaReussite()
4. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ DroitsConcurrenceTest::attendreLaReussite() → TestCase::attendreLeProcessusConcurrent()
5. $this->assertTrue($resultat->successful(), $resultat->errorOutput()) ⟵ DroitsConcurrenceTest::attendreLaReussite()
6. $this->assertEqualsCanonicalizing([(int) $lyon->id, (int) $paris->id], array_map(fn (EntreeAudit $entree): int => (int) $entree->magasin_id, $this->entreesDAudit($lyon->societe, ActionAuditee::VenteSansStock)))
7. $this->assertSame([], app(VerificateurJournalAudit::class)->verifier($lyon->societe))
8. $this->assertSame([-1, 1], [Produit::query()->sole()->stock_quantite, Facture::query()->whereNotNull('numero')->count()])
9. $this->assertSame([], app(VerificateurIntegrite::class)->verifier($magasin)->anomalies())
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
