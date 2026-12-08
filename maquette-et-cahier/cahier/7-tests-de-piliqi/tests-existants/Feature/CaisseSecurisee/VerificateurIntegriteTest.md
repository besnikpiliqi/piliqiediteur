# `tests/Feature/CaisseSecurisee/VerificateurIntegriteTest.php`

- **Sort du fichier** : adapter
- **Module** : 6 (66)
- **Objet** : Caisse sécurisée : registre, signature, JET, intégrité.
- **Tests** : 66 ; **assertions** (développées dans les aides) : 275 ; sorts : adapter 66

## `test_un_registre_intact_ne_presente_aucune_anomalie`

- **Ligne** : 231
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `magasinActif()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->verifier()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertSame([], $this->anomalies($rapport))
2. $this->assertTrue($rapport->complet)
3. $this->assertSame(['vente' => 5, 'encaissement' => 3, 'evenement' => 2], $rapport->enregistrementsVerifies())
4. $this->assertSame(['vente' => ['sequence' => 5, 'signature' => $this->enregistrement(ChaineFiscale::Vente, 5)->signature], 'encaissement' => ['sequence' => 3, 'signature' => $this->enregistrement(ChaineFiscale::Encaissement, 3)->signature], 'evenement' => ['sequence' => 2, 'signature' => $this->enregistrement(ChaineFiscale::Evenement, 2)->signature],], $rapport->pointsDeReprise())
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_facture_professionnelle_et_ses_retours_partiels_ne_presentent_aucune_anomalie`

- **Ligne** : 254
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client (professionnel)` ; aides : `magasinActif()`, `produit()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(EmettreFactureAction::class)` ; `->handle(self::auteur(), app(CreerFactureAction::class)->handle(self::auteur(), $professionnel, [['produit_id' => $this->produit('VIS', 1)->id, 'quan…` ; `app(CreerFactureAction::class)` ; `->handle(self::auteur(), $professionnel, [['produit_id' => $this->produit('VIS', 1)->id, 'quantite' => 1000]])` ; `app(EnregistrerAvoirAction::class)` ; `->handle(self::auteur(), $professionnel, [['ligne_facture_id' => $ligne->id, 'quantite' => 500]])` ; `$this->verifier()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertSame([], $this->anomalies($rapport))
2. $this->assertSame(['vente' => 3, 'encaissement' => 0, 'evenement' => 1], $rapport->enregistrementsVerifies())
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_pu_ht_modifie_d_un_millionieme_en_base_est_detecte`

- **Ligne** : 274
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client (professionnel)` ; aides : `magasinActif()`, `produit()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(EmettreFactureAction::class)` ; `->handle(self::auteur(), app(CreerFactureAction::class)->handle(self::auteur(), Client::factory()->professionnel()->create(), [['produit_id' => $this…` ; `app(CreerFactureAction::class)` ; `->handle(self::auteur(), Client::factory()->professionnel()->create(), [['produit_id' => $this->produit('VIS', 1)->id, 'quantite' => 1000]])` ; `DB::table('lignes_facture')` ; `$this->verifier()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->fail("La garde des documents émis de {$table} accepte cette écriture.") ⟵ TestCase::falsifierMalgreLaGardeDesDocumentsEmis()
2. $this->assertSame('P0001', $refus->errorInfo[0] ?? null, $refus->getMessage()) ⟵ TestCase::falsifierMalgreLaGardeDesDocumentsEmis()
3. $this->assertStringContainsString(GardesDesDocumentsEmis::nom($table).'()', $refus->getMessage()) ⟵ TestCase::falsifierMalgreLaGardeDesDocumentsEmis()
4. $this->assertSame([[90, "La facture {$facture->numero} ne correspond plus à ce qui a été signé à son émission (lignes)."],], $this->anomalies($this->verifier()))
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_ligne_de_ticket_modifiee_en_base_est_detectee`

- **Ligne** : 286
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `magasinActif()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `DB::table('lignes_facture')` ; `$this->verifier()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->fail("La garde des documents émis de {$table} accepte cette écriture.") ⟵ TestCase::falsifierMalgreLaGardeDesDocumentsEmis()
2. $this->assertSame('P0001', $refus->errorInfo[0] ?? null, $refus->getMessage()) ⟵ TestCase::falsifierMalgreLaGardeDesDocumentsEmis()
3. $this->assertStringContainsString(GardesDesDocumentsEmis::nom($table).'()', $refus->getMessage()) ⟵ TestCase::falsifierMalgreLaGardeDesDocumentsEmis()
4. $this->assertSame([[90, 'Le ticket TK-LYON1-2026-000001 ne correspond plus à ce qui a été signé à son émission (lignes, ventilation).'],], $this->anomalies($this->verifier()))
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_fiche_client_modifiee_apres_l_emission_ne_presente_aucune_anomalie`

- **Ligne** : 303
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `magasinActif()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->verifier()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->assertSame([], $this->anomalies($this->verifier()))
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_client_fige_modifie_en_base_est_detecte`

- **Ligne** : 314
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `magasinActif()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `DB::table('factures')` ; `$this->verifier()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->fail("La garde des documents émis de {$table} accepte cette écriture.") ⟵ TestCase::falsifierMalgreLaGardeDesDocumentsEmis()
2. $this->assertSame('P0001', $refus->errorInfo[0] ?? null, $refus->getMessage()) ⟵ TestCase::falsifierMalgreLaGardeDesDocumentsEmis()
3. $this->assertStringContainsString(GardesDesDocumentsEmis::nom($table).'()', $refus->getMessage()) ⟵ TestCase::falsifierMalgreLaGardeDesDocumentsEmis()
4. $this->assertSame([[90, 'La facture FAC-LYON1-2026-000001 ne correspond plus à ce qui a été signé à son émission (client).'],], $this->anomalies($this->verifier()))
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_franchise_de_tva_reecrite_en_base_est_detectee`

- **Ligne** : 331
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `magasinActif()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `DB::table('factures')` ; `$this->verifier()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->fail("La garde des documents émis de {$table} accepte cette écriture.") ⟵ TestCase::falsifierMalgreLaGardeDesDocumentsEmis()
2. $this->assertSame('P0001', $refus->errorInfo[0] ?? null, $refus->getMessage()) ⟵ TestCase::falsifierMalgreLaGardeDesDocumentsEmis()
3. $this->assertStringContainsString(GardesDesDocumentsEmis::nom($table).'()', $refus->getMessage()) ⟵ TestCase::falsifierMalgreLaGardeDesDocumentsEmis()
4. $this->assertSame([[90, 'La facture FAC-LYON1-2026-000001 ne correspond plus à ce qui a été signé à son émission (franchise_en_base).'],], $this->anomalies($this->verifier()))
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_client_d_un_autre_magasin_reecrit_en_base_est_detecte_sans_interrompre_la_verification`

- **Ligne** : 351
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Magasin`, `Client (professionnel)` ; aides : `magasinActif()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `DB::table('factures')` ; `DB::table('avoirs')` ; `$this->retirerLeDeclencheur($table, GardesDesDocumentsEmis::nom($table))` ; `$this->verifier()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertThrows($this->dansUnPointDeSauvegarde($reecrire), QueryException::class, GardesDesDocumentsEmis::refusDeModification($table))
2. $this->assertSame('23503', $refus->errorInfo[0] ?? null, $refus->getMessage()) ⟵ TestCase::assertRefuseeParLaCleDuMagasin()
3. $this->assertStringContainsString("\"{$table}_magasin_id_{$colonne}_foreign\"", (string) ($refus->errorInfo[2] ?? '')) ⟵ TestCase::assertRefuseeParLaCleDuMagasin()
4. $this->fail("La clé de {$table}.{$colonne} accepte une ligne d'un autre magasin.") ⟵ TestCase::assertRefuseeParLaCleDuMagasin()
5. $this->assertRefuseeParLaCleDuMagasin($reecrire, $table, 'client_id')
6. $this->assertSame([[90, 'La facture FAC-LYON1-2026-000001 ne correspond plus à ce qui a été signé à son émission (client).'], [90, 'L\'avoir AV-LYON1-2026-000002 ne correspond plus à ce qui a été signé à son émission (client).'],], $this->anomalies($this->verifier()))
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_paiement_dont_le_client_est_reecrit_vers_un_autre_magasin_est_signale_sans_interrompre_la_verification`

- **Ligne** : 382
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Magasin`, `Client (professionnel)` ; aides : `magasinActif()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `DB::table('paiements')` ; `$this->retirerLeDeclencheur('paiements', 'paiements_ajout_seul_update')` ; `$this->verifier()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertSame('23503', $refus->errorInfo[0] ?? null, $refus->getMessage()) ⟵ TestCase::assertRefuseeParLaCleDuMagasin()
2. $this->assertStringContainsString("\"{$table}_magasin_id_{$colonne}_foreign\"", (string) ($refus->errorInfo[2] ?? '')) ⟵ TestCase::assertRefuseeParLaCleDuMagasin()
3. $this->fail("La clé de {$table}.{$colonne} accepte une ligne d'un autre magasin.") ⟵ TestCase::assertRefuseeParLaCleDuMagasin()
4. $this->assertRefuseeParLaCleDuMagasin($reecrire, 'paiements', 'client_id')
5. $this->assertSame([[90, "Le paiement (identifiant interne {$documents['virement']->id}) ne se relit plus en base : Une valeur requise manque : le client du paiement."],], $this->anomalies($this->verifier()))
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_date_d_emission_effacee_en_base_est_detectee_sans_interrompre_la_verification`

- **Ligne** : 403
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `magasinActif()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `DB::table('factures')` ; `$this->verifier()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->fail("La garde des documents émis de {$table} accepte cette écriture.") ⟵ TestCase::falsifierMalgreLaGardeDesDocumentsEmis()
2. $this->assertSame('P0001', $refus->errorInfo[0] ?? null, $refus->getMessage()) ⟵ TestCase::falsifierMalgreLaGardeDesDocumentsEmis()
3. $this->assertStringContainsString(GardesDesDocumentsEmis::nom($table).'()', $refus->getMessage()) ⟵ TestCase::falsifierMalgreLaGardeDesDocumentsEmis()
4. $this->assertSame([[90, 'La facture FAC-LYON1-2026-000001 ne correspond plus à ce qui a été signé à son émission (date_emission).'], [90, 'La facture FAC-LYON1-2026-000001 porte la date d\'émission illisible, qui n\'est pas l\'instant de sa signature (09/10/2026 à 10:00:00).'], [90, 'L\'avoir AV-LYON1-2026-000002 ne correspond plus à ce qui a été signé à son émission (documents_corriges).'],], $this->anomalies($this->verifier()))
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_date_d_emission_modifiee_en_base_n_est_plus_l_instant_de_la_signature`

- **Ligne** : 417
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `magasinActif()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `DB::table('factures')` ; `$this->verifier()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->fail("La garde des documents émis de {$table} accepte cette écriture.") ⟵ TestCase::falsifierMalgreLaGardeDesDocumentsEmis()
2. $this->assertSame('P0001', $refus->errorInfo[0] ?? null, $refus->getMessage()) ⟵ TestCase::falsifierMalgreLaGardeDesDocumentsEmis()
3. $this->assertStringContainsString(GardesDesDocumentsEmis::nom($table).'()', $refus->getMessage()) ⟵ TestCase::falsifierMalgreLaGardeDesDocumentsEmis()
4. $this->assertSame([[90, 'La facture FAC-LYON1-2026-000001 ne correspond plus à ce qui a été signé à son émission (date_emission).'], [90, 'La facture FAC-LYON1-2026-000001 porte la date d\'émission du 09/10/2026 à 10:00:01, qui n\'est pas l\'instant de sa signature (09/10/2026 à 10:00:00).'],], $this->anomalies($this->verifier()))
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_enregistrement_supprime_rompt_la_sequence_de_sa_chaine`

- **Ligne** : 434
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `magasinActif()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->retirerLeDeclencheur('enregistrements_fiscaux', 'enregistrements_fiscaux_ajout_seul_delete')` ; `DB::table('enregistrements_fiscaux')` ; `$this->verifier()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->assertSame([[95, 'Rupture de séquence de la chaîne des ventes : l\'enregistrement n° 2 manque avant l\'enregistrement n° 3.'], [90, 'L\'avoir AV-LYON1-2026-000001 n\'a aucun enregistrement de la chaîne des ventes.'],], $this->anomalies($this->verifier()))
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_contenu_signe_modifie_ne_se_verifie_plus_avec_sa_signature`

- **Ligne** : 449
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `magasinActif()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->verifier()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->assertSame([[90, 'Enregistrement n° 1 de la chaîne des encaissements : sa signature ne correspond pas à son contenu signé.'], [90, "Le paiement (identifiant interne {$encaissement->document_id}) ne correspond plus à ce qui a été signé à son enregistrement (mode)."],], $this->anomalies($this->verifier()))
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_assurance_signee_dans_l_emetteur_se_verifie_et_sa_reecriture_est_detectee`

- **Ligne** : 470
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client (professionnel)` ; aides : `magasinActif()`, `produit()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->reglerLaSociete($magasin, [ 'assurance_assureur' => 'Mutuelle du Littoral', 'assurance_adresse' => '4 rue Paradis, 13001 Marseille', 'assuranc…` ; `app(EmettreFactureAction::class)` ; `->handle(self::auteur(), app(CreerFactureAction::class)->handle(self::auteur(), Client::factory()->professionnel()->create(), [['produit_id' => $this…` ; `app(CreerFactureAction::class)` ; `->handle(self::auteur(), Client::factory()->professionnel()->create(), [['produit_id' => $this->produit('VIS', 1)->id, 'quantite' => 10]])` ; `$this->verifier()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertSame('3.0', $contenu['version_module'])
2. $this->assertSame(['assureur' => 'Mutuelle du Littoral', 'adresse' => '4 rue Paradis, 13001 Marseille', 'contrat' => 'RC-2026-118', 'couverture' => 'France métropolitaine'], $contenu['donnees']['contexte']['emetteur']['assurance'])
3. $this->assertSame([], $this->anomalies($this->verifier()))
4. $this->assertSame([[90, 'Enregistrement n° 1 de la chaîne des ventes : sa signature ne correspond pas à son contenu signé.'],], $this->anomalies($this->verifier()))
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_enregistrement_re_signe_avec_une_cle_non_epinglee_est_rejete`

- **Ligne** : 498
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `magasinActif()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->verifier()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->assertSame([[90, "Enregistrement n° 1 de la chaîne des ventes : signé avec une clé qui n'est pas épinglée ({$paireDuFaussaire['cle_id']})."], [90, 'Enregistrement n° 2 de la chaîne des ventes : sa signature précédente n\'est pas la signature de l\'enregistrement n° 1.'],], $this->anomalies($this->verifier()))
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_des_grands_totaux_qui_n_avancent_pas_du_montant_de_la_vente_sont_detectes`

- **Ligne** : 520
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `magasinActif()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->verifier()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->assertSame([[90, 'Enregistrement n° 3 de la chaîne des ventes : grands totaux perpétuels de 51,50 € (réel) et 65,50 € (absolu), au lieu de 41,50 € et 65,50 €.'], [90, 'Enregistrement n° 4 de la chaîne des ventes : sa signature précédente n\'est pas la signature de l\'enregistrement n° 3.'], [90, 'Enregistrement n° 4 de la chaîne des ventes : grands totaux perpétuels de 101,50 € (réel) et 125,50 € (absolu), au lieu de 111,50 € et 125,50 €.'],], $this->anomalies($this->verifier()))
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_colonne_qui_ne_correspond_plus_a_l_en_tete_signe_est_detectee`

- **Ligne** : 535
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `magasinActif()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->retirerLeDeclencheur('enregistrements_fiscaux', 'enregistrements_fiscaux_ajout_seul_update')` ; `DB::table('enregistrements_fiscaux')` ; `$this->verifier()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->assertSame([[90, 'Enregistrement n° 1 du journal des événements : l\'en-tête signé diffère de ses colonnes (horodatage).'],], $this->anomalies($this->verifier()))
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_horodatage_anterieur_a_l_enregistrement_precedent_est_detecte`

- **Ligne** : 554
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `magasinActif()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-09 11:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `DB::transaction(fn () => app(RegistreFiscal::class)->journaliser(CodeEvenement::ExportDeDonnees))` ; `app(RegistreFiscal::class)` ; `$this->verifier()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->assertSame([[90, 'Enregistrement n° 3 du journal des événements : horodaté le 09/10/2026 à 09:59:59, avant l\'enregistrement précédent (09/10/2026 à 10:00:00).'], [90, 'Enregistrement n° 4 du journal des événements : sa signature précédente n\'est pas la signature de l\'enregistrement n° 3.'],], $this->anomalies($this->verifier()))
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_enregistrement_insere_avant_le_premier_de_sa_chaine_est_releve`

- **Ligne** : 582
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `magasinActif()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->verifier()` ; `DB::table('enregistrements_fiscaux')` ; `$this->verifier($pointsDeReprise)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertSame($anomalies, $this->anomalies($this->verifier()))
2. $this->assertSame($anomalies, $this->anomalies($this->verifier($pointsDeReprise)))
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_enregistrement_dans_une_chaine_inconnue_est_detecte`

- **Ligne** : 600
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `magasinActif()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `DB::table('enregistrements_fiscaux')` ; `$this->verifier()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->assertSame([[90, '1 enregistrement(s) dans une chaîne inconnue du registre (« remises »).'],], $this->anomalies($this->verifier()))
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_ticket_enregistre_comme_une_facture_est_detecte`

- **Ligne** : 617
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `magasinActif()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->verifier()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->assertSame([[90, 'Enregistrement n° 2 de la chaîne des ventes : sa signature précédente n\'est pas la signature de l\'enregistrement n° 1.'], [90, 'Le ticket TK-LYON1-2026-000001 est enregistré comme « facture » alors que son numéro le place dans la série des tickets.'],], $this->anomalies($this->verifier()))
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_ligne_de_tete_qui_ne_note_plus_la_suite_du_registre_est_detectee`

- **Ligne** : 679
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : DataProvider ; aides : `magasinActif()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `DB::table('tetes_registre_fiscal')` ; `$this->verifier()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->assertSame([[90, $anomalie]], $this->anomalies($this->verifier()))
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_registre_sans_ligne_de_tete_est_detecte`

- **Ligne** : 690
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `magasinActif()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `DB::table('tetes_registre_fiscal')` ; `$this->verifier()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->assertSame([[90, 'Le registre a des enregistrements, mais aucune ligne de tête ne note leur suite.'],], $this->anomalies($this->verifier()))
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_enregistrement_qui_designe_un_document_introuvable_est_detecte`

- **Ligne** : 708
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `magasinActif()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->verifier()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->assertSame([[90, 'Enregistrement n° 1 de la chaîne des encaissements : l\'en-tête signé diffère de ses colonnes (document).'], [90, "Le paiement (identifiant interne {$paiement->id}) n'a aucun enregistrement de la chaîne des encaissements."], [90, 'Enregistrement n° 1 de la chaîne des encaissements : il désigne un paiement introuvable (identifiant interne 999999).'], [90, "L'imputation du paiement (identifiant interne {$paiement->id}) sur le ticket TK-LYON1-2026-000001 (29,50 €) ne figure dans aucun contenu signé."],], $this->anomalies($this->verifier()))
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_enregistrement_de_vente_qui_ne_designe_pas_un_document_de_son_type_est_detecte`

- **Ligne** : 739
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : DataProvider ; aides : `magasinActif()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->verifier()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->assertSame([[90, "Enregistrement n° 1 de la chaîne des ventes : l'en-tête signé diffère de ses colonnes ({$ecart})."], [90, $anomalie], [90, 'Le ticket TK-LYON1-2026-000001 n\'a aucun enregistrement de la chaîne des ventes.'],], $this->anomalies($this->verifier()))
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_contenu_signe_qui_n_est_pas_du_json_est_detecte`

- **Ligne** : 753
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `magasinActif()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->verifier()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->assertSame([[90, 'Enregistrement n° 2 du journal des événements : sa signature ne correspond pas à son contenu signé.'], [90, 'Enregistrement n° 2 du journal des événements : son contenu signé n\'est pas un JSON lisible.'],], $this->anomalies($this->verifier()))
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_des_grands_totaux_illisibles_ou_d_un_autre_montant_sont_detectes`

- **Ligne** : 794
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : DataProvider ; aides : `magasinActif()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->verifier()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->assertSame([...array_map(static fn (string $anomalie): array => [90, $anomalie], $anomaliesDeLaVente), [90, 'Enregistrement n° 4 de la chaîne des ventes : sa signature précédente n\'est pas la signature de l\'enregistrement n° 3.'],], $this->anomalies($this->verifier()))
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_document_numerote_sans_enregistrement_est_detecte`

- **Ligne** : 811
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client` ; aides : `magasinActif()`, `produit()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerFactureAction::class)` ; `->handle(self::auteur(), Client::factory()->create(), [['produit_id' => $this->produit('THE', 8)->id, 'quantite' => 1]])` ; `DB::table('factures')` ; `$this->verifier()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->assertSame([[90, 'Le ticket TK-LYON1-2026-000003 n\'a aucun enregistrement de la chaîne des ventes.'], [95, 'Série TK-LYON1-2026- : TK-LYON1-2026-000003 hors des numéros qu\'elle a attribués (de TK-LYON1-2026-000001 à TK-LYON1-2026-000002).'],], $this->anomalies($this->verifier()))
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_document_enregistre_deux_fois_est_detecte`

- **Ligne** : 846
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : DataProvider ; aides : `magasinActif()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `DB::table('enregistrements_fiscaux')` ; `$this->verifier()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->assertContains([90, sprintf($anomalie, $documents[$document]->getKey())], $this->anomalies($this->verifier()))
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_numeros_manquants_au_milieu_d_une_serie_sont_decomptes_et_enumeres`

- **Ligne** : 862
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `magasinActif()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `DB::table('factures')` ; `DB::table('sequences_documents')` ; `$this->verifier()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->fail("La garde des documents émis de {$table} accepte cette écriture.") ⟵ TestCase::falsifierMalgreLaGardeDesDocumentsEmis()
2. $this->assertSame('P0001', $refus->errorInfo[0] ?? null, $refus->getMessage()) ⟵ TestCase::falsifierMalgreLaGardeDesDocumentsEmis()
3. $this->assertStringContainsString(GardesDesDocumentsEmis::nom($table).'()', $refus->getMessage()) ⟵ TestCase::falsifierMalgreLaGardeDesDocumentsEmis()
4. $this->assertContains([95, "Série TK-LYON1-2026- : 23 numéro(s) attribué(s) sans document : {$enumeres}…."], $this->anomalies($this->verifier()))
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_numero_qu_aucune_serie_n_a_attribue_rompt_la_numerotation`

- **Ligne** : 886
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : DataProvider ; fabriques : `Client` ; aides : `magasinActif()`, `produit()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerFactureAction::class)` ; `->handle(self::auteur(), Client::factory()->create(), [['produit_id' => $this->produit('THE', 8)->id, 'quantite' => 1]])` ; `DB::table('factures')` ; `$this->verifier()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->assertSame([95, $anomalie], $this->anomalies($this->verifier())[1])
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_numero_de_ticket_manquant_rompt_la_numerotation`

- **Ligne** : 901
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `magasinActif()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `DB::table('sequences_documents')` ; `$this->verifier()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->assertSame([[95, 'Série TK-LYON1-2026- : 1 numéro(s) attribué(s) sans document : TK-LYON1-2026-000003.'],], $this->anomalies($this->verifier()))
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_imputation_qu_aucun_contenu_signe_ne_porte_est_detectee`

- **Ligne** : 913
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `magasinActif()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `DB::table('avoir_allocations')` ; `$this->verifier()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->assertSame([[90, 'L\'imputation de l\'avoir AV-LYON1-2026-000001 sur la facture FAC-LYON1-2026-000001 (1,00 €) ne figure dans aucun contenu signé.'], [90, 'La facture FAC-LYON1-2026-000001 : 61,00 € imputés (paiements et crédits d\'avoir) pour un total TTC de 60,00 €, soit 1,00 € de trop.'], [90, 'L\'avoir AV-LYON1-2026-000001 : 13,00 € crédités de factures pour un total TTC de 12,00 €, soit 1,00 € de trop.'],], $this->anomalies($this->verifier()))
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_imputation_ajoutee_a_un_paiement_est_detectee`

- **Ligne** : 938
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `magasinActif()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `DB::table('paiement_allocations')` ; `$this->verifier()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->assertSame([[90, "Le paiement (identifiant interne {$documents['virement']->id}) ne correspond plus à ce qui a été signé à son enregistrement (allocations)."], [90, "L'imputation du paiement (identifiant interne {$documents['virement']->id}) sur le ticket TK-LYON1-2026-000001 (1,00 €) ne figure dans aucun contenu signé."], [90, 'Le ticket TK-LYON1-2026-000001 : 30,50 € imputés (paiements et crédits d\'avoir) pour un total TTC de 29,50 €, soit 1,00 € de trop.'],], $this->anomalies($this->verifier()))
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_imputation_au_montant_illisible_est_detectee`

- **Ligne** : 963
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `magasinActif()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `DB::table('avoir_allocations')` ; `$this->verifier()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->assertSame([[90, 'L\'imputation de l\'avoir AV-LYON1-2026-000002 sur le ticket TK-LYON1-2026-000001 (montant illisible) ne figure dans aucun contenu signé.'],], $this->anomalies($this->verifier()))
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_imputation_signee_pour_un_autre_montant_est_detectee`

- **Ligne** : 986
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `magasinActif()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->verifier()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->assertSame([[90, 'Enregistrement n° 4 de la chaîne des ventes : sa signature précédente n\'est pas la signature de l\'enregistrement n° 3.'], [90, 'L\'imputation de l\'avoir AV-LYON1-2026-000001 sur le ticket TK-LYON1-2026-000002 : 12,00 € en base, 11,00 € dans son contenu signé.'],], $this->anomalies($this->verifier()))
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_imputation_signee_disparue_de_la_base_est_detectee`

- **Ligne** : 1002
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `magasinActif()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->retirerLeDeclencheur('avoir_allocations', 'avoir_allocations_ajout_seul_delete')` ; `DB::table('avoir_allocations')` ; `$this->verifier()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->assertSame([[90, 'L\'imputation de l\'avoir AV-LYON1-2026-000001 sur le ticket TK-LYON1-2026-000002, signée, est introuvable en base.'],], $this->anomalies($this->verifier()))
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_numero_hors_de_l_annee_d_emission_de_son_document_est_detecte`

- **Ligne** : 1020
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `magasinActif()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `DB::table('factures')` ; `$this->verifier()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->fail("La garde des documents émis de {$table} accepte cette écriture.") ⟵ TestCase::falsifierMalgreLaGardeDesDocumentsEmis()
2. $this->assertSame('P0001', $refus->errorInfo[0] ?? null, $refus->getMessage()) ⟵ TestCase::falsifierMalgreLaGardeDesDocumentsEmis()
3. $this->assertStringContainsString(GardesDesDocumentsEmis::nom($table).'()', $refus->getMessage()) ⟵ TestCase::falsifierMalgreLaGardeDesDocumentsEmis()
4. $this->assertSame([[90, 'Le ticket TK-LYON1-2026-000001 ne correspond plus à ce qui a été signé à son émission (date_emission).'], [90, 'Le ticket TK-LYON1-2026-000001 porte la date d\'émission du 31/12/2025 à 13:00:00, qui n\'est pas l\'instant de sa signature (09/10/2026 à 10:00:00).'], [90, 'L\'avoir AV-LYON1-2026-000001 ne correspond plus à ce qui a été signé à son émission (documents_corriges).'], [90, 'Le ticket TK-LYON1-2026-000001 est numéroté dans l\'année 2026 mais émis le 31/12/2025 à 13:00:00.'],], $this->anomalies($this->verifier()))
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_reprise_ne_verifie_que_les_enregistrements_inscrits_depuis_ses_points_de_reprise`

- **Ligne** : 1040
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client` ; aides : `magasinActif()`, `produit()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->verifier()` ; `DB::table('lignes_facture')` ; `$this->encaisser(Client::factory()->create(), [[$this->produit('THE', 8), 1]], ModePaiement::Especes)` ; `$this->verifier($pointsDeReprise)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (10) :

~~~~~
1. $this->fail("La garde des documents émis de {$table} accepte cette écriture.") ⟵ TestCase::falsifierMalgreLaGardeDesDocumentsEmis()
2. $this->assertSame('P0001', $refus->errorInfo[0] ?? null, $refus->getMessage()) ⟵ TestCase::falsifierMalgreLaGardeDesDocumentsEmis()
3. $this->assertStringContainsString(GardesDesDocumentsEmis::nom($table).'()', $refus->getMessage()) ⟵ TestCase::falsifierMalgreLaGardeDesDocumentsEmis()
4. $this->assertSame([], $this->anomalies($reprise))
5. $this->assertFalse($reprise->complet)
6. $this->assertSame(['vente' => 1, 'encaissement' => 1, 'evenement' => 0], $reprise->enregistrementsVerifies())
7. $this->assertSame([6, 4, 2], array_values(Arr::map($reprise->pointsDeReprise(), static fn (array $pointDeReprise): int => $pointDeReprise['sequence'])),)
8. $this->assertSame([[90, 'Le ticket TK-LYON1-2026-000001 ne correspond plus à ce qui a été signé à son émission (lignes, ventilation).'],], $this->anomalies($this->verifier()))
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_memoire_d_une_reprise_ne_grandit_pas_avec_le_registre`

- **Ligne** : 1083
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client` ; aides : `magasinActif()`, `produit()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->encaisser($client, [[$the, 1]], ModePaiement::Especes)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->assertLessThan(200_000, $this->memoireDUneRepriseSansNouvelEnregistrement() - $memoireAvecDixVentes)
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_point_de_reprise_disparu_depuis_la_verification_precedente_rompt_la_sequence`

- **Ligne** : 1097
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client` ; aides : `magasinActif()`, `produit()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->verifier()` ; `$this->encaisser(Client::factory()->create(), [[$this->produit('THE', 8), 1]], ModePaiement::Especes)` ; `$this->retirerLeDeclencheur('enregistrements_fiscaux', 'enregistrements_fiscaux_ajout_seul_delete')` ; `DB::table('enregistrements_fiscaux')` ; `$this->verifier($pointsDeReprise)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->assertSame([[95, 'L\'enregistrement n° 5 de la chaîne des ventes, dernier vérifié par la vérification précédente, a disparu.'], [90, 'L\'avoir AV-LYON1-2026-000002 n\'a aucun enregistrement de la chaîne des ventes.'],], $this->anomalies($this->verifier($pointsDeReprise)))
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_point_de_reprise_modifie_depuis_la_verification_precedente_est_detecte`

- **Ligne** : 1113
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `magasinActif()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->verifier()` ; `$this->verifier($pointsDeReprise)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->assertSame([[90, 'L\'enregistrement n° 5 de la chaîne des ventes a changé depuis la vérification précédente : il n\'est plus celui qu\'elle a vérifié.'],], $this->anomalies($this->verifier($pointsDeReprise)))
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_enregistrement_a_la_signature_invalide_n_est_jamais_un_point_de_reprise`

- **Ligne** : 1132
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `magasinActif()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->verifier()` ; `$this->verifier($complete->pointsDeReprise())`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertSame($anomalies, $this->anomalies($complete))
2. $this->assertSame(['sequence' => 4, 'signature' => $this->enregistrement(ChaineFiscale::Vente, 4)->signature], $complete->pointsDeReprise()['vente'])
3. $this->assertSame($anomalies, $this->anomalies($reprise))
4. $this->assertSame(['vente' => 1, 'encaissement' => 0, 'evenement' => 0], $reprise->enregistrementsVerifies())
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_point_de_reprise_dont_la_cle_n_est_plus_epinglee_est_signale_sans_etre_dit_modifie`

- **Ligne** : 1159
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `magasinActif()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->verifier()` ; `$this->verifier($pointsDeReprise)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertSame([[90, "L'enregistrement n° 5 de la chaîne des ventes, dernier vérifié par la vérification précédente, est signé avec une clé qui n'est pas épinglée ({$ancienneCle})."], [90, "L'enregistrement n° 3 de la chaîne des encaissements, dernier vérifié par la vérification précédente, est signé avec une clé qui n'est pas épinglée ({$ancienneCle})."], [90, "L'enregistrement n° 2 du journal des événements, dernier vérifié par la vérification précédente, est signé avec une clé qui n'est pas épinglée ({$ancienneCle})."],], $this->anomalies($reprise))
2. $this->assertSame([], $reprise->pointsDeReprise())
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_enregistrement_et_un_document_de_deux_magasins_ne_se_correspondent_jamais`

- **Ligne** : 1186
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client` ; aides : `magasinActif()`, `produit()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->encaisser(Client::factory()->create(), [[$this->produit('THE', 8), 1]], ModePaiement::Especes)` ; `$this->retirerLeDeclencheur('enregistrements_fiscaux', 'enregistrements_fiscaux_ajout_seul_update')` ; `DB::table('enregistrements_fiscaux')` ; `$this->verifier()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->assertSame([[90, 'Enregistrement n° 1 de la chaîne des ventes : l\'en-tête signé diffère de ses colonnes (document).'], [90, 'Le ticket TK-LYON1-2026-000001 n\'a aucun enregistrement de la chaîne des ventes.'], [90, "Enregistrement n° 1 de la chaîne des ventes : il désigne une facture introuvable ou jamais numérotée (identifiant interne {$ticketDeB->id})."],], $this->anomalies($this->verifier()))
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_contre_passation_le_credit_qu_elle_impute_et_le_bon_paiement_ne_presentent_aucune_anomalie`

- **Ligne** : 1207
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `magasinActif()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->verifier()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertSame([], $this->anomalies($rapport))
2. $this->assertSame(['vente' => 3, 'encaissement' => 4, 'evenement' => 1], $rapport->enregistrementsVerifies())
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_contre_passation_enregistree_comme_un_paiement_est_detectee`

- **Ligne** : 1222
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `magasinActif()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->verifier()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->assertSame([[90, 'Enregistrement n° 4 de la chaîne des encaissements : sa signature précédente n\'est pas la signature de l\'enregistrement n° 3.'], [90, "Le paiement (identifiant interne {$documents['contrePassation']->id}) est enregistré comme « paiement » alors qu'il contre-passe le paiement (identifiant interne {$documents['errone']->id})."],], $this->anomalies($this->verifier()))
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_paiement_enregistre_comme_une_contre_passation_est_detecte`

- **Ligne** : 1243
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `magasinActif()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->verifier()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->assertSame([[90, 'La ligne de tête de la chaîne des encaissements note la séquence 4, alors que son dernier enregistrement est le n° 4, d\'une autre signature.'], [90, "Le paiement (identifiant interne {$documents['bon']->id}) est enregistré comme « contre_passation » alors qu'il ne contre-passe aucun paiement."],], $this->anomalies($this->verifier()))
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_paiement_signe_qui_impute_plus_que_le_reste_du_est_detecte`

- **Ligne** : 1267
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client` ; aides : `magasinActif()`, `produit()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->encaisser($client, [[$this->produit('ART', 100), 1]], ModePaiement::CarteBancaire)` ; `app(OperateurCourant::class)` ; `DB::transaction(function () use ($magasin, $client, $ticket): void { app(RegistreFiscal::class)->verrouiller($magasin); $second = Paiement::create(['…` ; `app(RegistreFiscal::class)` ; `app(ContenuFiscal::class)` ; `$this->verifier()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertSame(10000, $ticket->montantPayeEnCentimes())
2. $this->assertSame([[90, 'Le ticket TK-LYON1-2026-000001 : 120,00 € imputés (paiements et crédits d\'avoir) pour un total TTC de 100,00 €, soit 20,00 € de trop.'],], $this->anomalies($this->verifier()))
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_ticket_dont_les_imputations_deviennent_negatives_est_detecte`

- **Ligne** : 1292
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `magasinActif()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `DB::table('paiement_allocations')` ; `$this->verifier()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->assertSame([[90, "Le paiement (identifiant interne {$documents['virement']->id}) ne correspond plus à ce qui a été signé à son enregistrement (allocations)."], [90, "L'imputation du paiement (identifiant interne {$documents['virement']->id}) sur le ticket TK-LYON1-2026-000001 (-30,00 €) ne figure dans aucun contenu signé."], [90, 'Le ticket TK-LYON1-2026-000001 : -0,50 € imputés (paiements et crédits d\'avoir), un montant négatif : on y a retiré plus qu\'on n\'y avait imputé.'],], $this->anomalies($this->verifier()))
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_credit_ajoute_a_un_paiement_est_detecte`

- **Ligne** : 1319
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `magasinActif()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `DB::table('avoir_allocations')` ; `$this->verifier()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->assertSame([[90, "Le paiement (identifiant interne {$documents['bon']->id}) ne correspond plus à ce qui a été signé à son enregistrement (credits_imputes)."], [90, "Le crédit de l'avoir AV-LYON1-2026-000001 imputé par le paiement (identifiant interne {$documents['bon']->id}) sur la facture FAC-LYON1-2026-000002 (1,00 €) ne figure dans aucun contenu signé."], [90, 'La facture FAC-LYON1-2026-000002 : 61,00 € imputés (paiements et crédits d\'avoir) pour un total TTC de 60,00 €, soit 1,00 € de trop.'], [90, 'L\'avoir AV-LYON1-2026-000001 : 51,00 € crédités de factures pour un total TTC de 50,00 €, soit 1,00 € de trop.'],], $this->anomalies($this->verifier()))
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_credit_signe_par_un_paiement_disparu_de_la_base_est_detecte`

- **Ligne** : 1342
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `magasinActif()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->retirerLeDeclencheur('avoir_allocations', 'avoir_allocations_ajout_seul_delete')` ; `DB::table('avoir_allocations')` ; `$this->verifier()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->assertSame([[90, "Le paiement (identifiant interne {$documents['contrePassation']->id}) ne correspond plus à ce qui a été signé à son enregistrement (credits_imputes)."], [90, "Le crédit de l'avoir AV-LYON1-2026-000001 imputé par le paiement (identifiant interne {$documents['contrePassation']->id}) sur la facture FAC-LYON1-2026-000002, signée, est introuvable en base."],], $this->anomalies($this->verifier()))
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_verification_d_un_magasin_n_inspecte_jamais_le_registre_d_un_autre`

- **Ligne** : 1361
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client` ; aides : `magasinActif()`, `produit()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `DB::table('lignes_facture')` ; `DB::table('sequences_documents')` ; `$this->encaisser(Client::factory()->create(), [[$this->produit('THE', 8), 1]], ModePaiement::Especes)` ; `app(VerificateurIntegrite::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->fail("La garde des documents émis de {$table} accepte cette écriture.") ⟵ TestCase::falsifierMalgreLaGardeDesDocumentsEmis()
2. $this->assertSame('P0001', $refus->errorInfo[0] ?? null, $refus->getMessage()) ⟵ TestCase::falsifierMalgreLaGardeDesDocumentsEmis()
3. $this->assertStringContainsString(GardesDesDocumentsEmis::nom($table).'()', $refus->getMessage()) ⟵ TestCase::falsifierMalgreLaGardeDesDocumentsEmis()
4. $this->assertSame([], $this->anomalies($rapport))
5. $this->assertSame(['vente' => 1, 'encaissement' => 1, 'evenement' => 1], $rapport->enregistrementsVerifies())
6. $this->assertThrows(fn () => app(VerificateurIntegrite::class)->verifier($magasinB), LogicException::class, 'La vérification de l\'intégrité ne porte que sur le registre du magasin actif.',)
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_des_journees_closes_ne_presentent_aucune_anomalie`

- **Ligne** : 1417
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client` ; aides : `magasinActif()`, `produit()` ; horloge : `$this->travelTo(self::aParis('2026-10-10 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-11 08:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->encaisser(Client::factory()->create(), [[$this->produit('THE', 4), 1]], ModePaiement::Especes)` ; `app(CloturerCaisseAction::class)` ; `->handle(self::auteur(), $magasin, '2026-10-10')` ; `$this->verifier()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->assertSame([], $this->anomalies($this->verifier()))
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_ticket_z_reecrit_malgre_son_declencheur_est_detecte`

- **Ligne** : 1433
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `magasinActif()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->verifier()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertThrows($this->dansUnPointDeSauvegarde($reecrire), QueryException::class, 'clotures_caisse : table en ajout seul, modification refusée') ⟵ VerificateurIntegriteTest::falsifierLeTicketZ()
2. $this->assertSame([[90, 'Le ticket Z Z-LYON1-2026-000001 du 09/10/2026 ne correspond plus à sa clôture signée au journal des événements : nombre_ventes, total_ttc.'],], $this->anomalies($this->verifier()))
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_chaque_champ_d_un_ticket_z_reecrit_seul_est_detecte`

- **Ligne** : 1473
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : DataProvider ; aides : `magasinActif()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->verifier()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertThrows($this->dansUnPointDeSauvegarde($reecrire), QueryException::class, 'clotures_caisse : table en ajout seul, modification refusée') ⟵ VerificateurIntegriteTest::falsifierLeTicketZ()
2. $this->assertSame([[90, "Le ticket Z Z-LYON1-2026-000001 du 09/10/2026 ne correspond plus à sa clôture signée au journal des événements : {$champ}."],], $this->anomalies($this->verifier()))
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_ticket_z_supprime_est_detecte`

- **Ligne** : 1490
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `magasinActif()` ; horloge : `$this->travelTo(self::aParis('2026-10-11 08:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CloturerCaisseAction::class)` ; `->handle(self::auteur(), $magasin, '2026-10-10')` ; `DB::table('clotures_caisse')` ; `$this->retirerLeDeclencheur('clotures_caisse', 'clotures_caisse_ajout_seul_delete')` ; `$this->verifier()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertThrows($this->dansUnPointDeSauvegarde($supprimer), QueryException::class, 'clotures_caisse : table en ajout seul, suppression refusée')
2. $this->assertSame([[90, "La clôture signée n° {$evenement->sequence} du journal des événements désigne un ticket Z introuvable (Z-LYON1-2026-000002)."], [95, 'Série Z-LYON1-2026- : 1 numéro(s) attribué(s) sans document : Z-LYON1-2026-000002.'],], $this->anomalies($this->verifier()))
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_reference_polymorphe_qui_sort_de_son_magasin_est_relevee`

- **Ligne** : 1517
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client`, `EnvoiDocument`, `Magasin`, `Facture` ; aides : `magasinActif()`, `produit()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `->set($magasin)` ; `$this->verifier()` ; `DB::table('transmissions_pdp')` ; `DB::table('envois_documents')` ; `DB::table('actions_traitees')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertSame([], $this->anomalies($this->verifier()))
2. $this->assertSame([[90, "La transmission n° {$transmission->id} à la plateforme agréée désigne « facture » #{$factureDAilleurs->id}, qui n'est pas un document de ce magasin."], [90, "L'envoi n° {$envoi->id} désigne « inconnu » #{$facture->id}, qui n'est pas un document d'un magasin."], [90, "La demande déjà traitée n° {$action->id} désigne « facture » #{$factureDAilleurs->id}, qui n'est pas un document de ce magasin."],], $this->anomalies($this->verifier()))
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_ticket_z_ajoute_par_une_requete_directe_est_detecte`

- **Ligne** : 1544
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `magasinActif()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->verifier()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->assertSame([[90, 'Le ticket Z Z-LYON1-2026-000002 du 10/10/2026 n\'a été signé par aucune clôture du journal des événements : il n\'a pas été écrit par la clôture de sa journée.'], [95, 'Série Z-LYON1-2026- : Z-LYON1-2026-000002 hors des numéros qu\'elle a attribués (de Z-LYON1-2026-000001 à Z-LYON1-2026-000001).'],], $this->anomalies($this->verifier()))
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_ticket_detache_de_son_ticket_z_est_detecte`

- **Ligne** : 1562
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `magasinActif()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `DB::table('factures')` ; `$this->retirerLeDeclencheur('factures', 'factures_cloture_caisse_id_figee')` ; `$this->verifier()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertThrows($this->dansUnPointDeSauvegarde($detacher), QueryException::class, 'factures.cloture_caisse_id : valeur figée, changement refusé')
2. $this->assertSame([[90, 'Le ticket TK-LYON1-2026-000001 n\'est rattaché à aucun ticket Z, alors que le ticket Z Z-LYON1-2026-000001, signé, le compte.'],], $this->anomalies($this->verifier()))
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_stock_qui_ne_correspond_plus_a_son_grand_livre_est_releve`

- **Ligne** : 1612
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `magasinActif()`, `produitRecu()` ; horloge : `$this->travelTo(self::aParis('2026-10-10 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->verifier()` ; `DB::table('produits')` ; `$this->retirerLeDeclencheur('produits', 'produits_stock_par_le_grand_livre')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertSame([], $this->anomalies($this->verifier()))
2. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('produits')->where('id', $produit->id)->update(['stock_quantite' => 50])), QueryException::class, GardesDuStock::REFUS_STOCK_SANS_MOUVEMENT)
3. $this->assertSame(['Le stock du produit CARNET (Carnet) est de 50 article(s), au lieu des 5 de son grand livre.'], $this->ecartsDuStock())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_achat_valide_sans_son_entree_au_journal_d_audit_est_releve`

- **Ligne** : 1634
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `magasinActif()`, `produitRecu()` ; horloge : `$this->travelTo(self::aParis('2026-10-10 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(StockLedgerService::class)` ; `$this->retirerLeDeclencheur('journal_audit', 'journal_audit_effacement_apres_expiration_delete')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertSame(1, $entree()->count())
2. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => $entree()->delete()), QueryException::class, 'journal_audit : suppression refusée avant expiration')
3. $this->assertSame(["La facture d'achat {$achat->getAttribute('numero')} a fait bouger le stock sans son entrée au journal d'audit : elle n'a pas été écrite par PILIQI."], $this->ecartsDuStock())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_achat_dont_l_entree_d_audit_a_expire_et_a_ete_effacee_n_est_pas_releve`

- **Ligne** : 1659
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `magasinActif()`, `produitRecu()` ; horloge : `$this->travelTo(self::aParis('2014-03-10 10:00:00'))` ; `$this->travelTo(self::aParis('2025-01-02 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->artisan('app:purger-journal-audit')` ; `app(StockLedgerService::class)` ; `$this->retirerLeDeclencheur('journal_audit', 'journal_audit_effacement_apres_expiration_delete')` ; `DB::table('journal_audit')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertSame([], $this->ecartsDuStock())
2. ->assertSuccessful()
3. $this->assertSame(0, DB::table('journal_audit')->where('cible_type', $achat->getMorphClass())->where('cible_id', $achat->getKey())->count())
4. $this->assertSame([], $this->ecartsDuStock())
5. $this->assertSame(["La facture d'achat {$recent->getAttribute('numero')} a fait bouger le stock sans son entrée au journal d'audit : elle n'a pas été écrite par PILIQI."], $this->ecartsDuStock())
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_ligne_d_achat_valide_reecrite_est_relevee`

- **Ligne** : 1687
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `magasinActif()`, `produitRecu()` ; horloge : `$this->travelTo(self::aParis('2026-10-10 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `DB::table('lignes_achat')` ; `DB::statement('SET CONSTRAINTS '.GardesDuStock::COHERENCE_DES_LIGNES.' IMMEDIATE')` ; `DB::statement('SET CONSTRAINTS '.GardesDuStock::COHERENCE_DES_LIGNES.' DEFERRED')` ; `$this->retirerLeDeclencheur('lignes_achat', GardesDuStock::COHERENCE_DES_LIGNES)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertThrows($this->dansUnPointDeSauvegarde(function () use ($ligne): void { DB::table('lignes_achat')->where('id', $ligne->id)->update(['quantite' => 50]); DB::statement('SET CONSTRAINTS '.GardesDuStock::COHERENCE_DES_LIGNES.' IMMEDIATE'); }), QueryException::class, GardesDuStock::REFUS_ACHAT_SANS_SON_STOCK)
2. $this->assertSame(["Les mouvements du produit #{$ligne->produit_id} venus de la facture d'achat #{$achat->id} font 5 article(s), au lieu des 50 de ses lignes.", "Les lignes de la facture d'achat {$achat->numero} ne sont plus celles que le journal d'audit a inscrites : elles ont été réécrites en dehors de PILIQI.",], $this->ecartsDuStock())
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_cout_moyen_et_le_fournisseur_reecrits_sont_releves`

- **Ligne** : 1714
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Fournisseur` ; aides : `magasinActif()`, `produitRecu()` ; horloge : `$this->travelTo(self::aParis('2026-10-10 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `DB::table('produits')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->assertSame(['Le coût moyen du produit CARNET (Carnet) est de 0,0100 € au lieu de 2,0000 € que rejouent son grand livre et ses achats.', "Le fournisseur du produit CARNET (Carnet) est #{$autre->id} au lieu de #{$achat->fournisseur_id}, celui de son dernier achat validé.",], $this->ecartsDuStock())
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_parcours_legitimes_du_stock_ne_presentent_aucun_ecart`

- **Ligne** : 1741
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Produit` ; aides : `magasinActif()`, `produitRecu()` ; horloge : `$this->travelTo(self::aParis('2026-10-10 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerInventaireOuvertureAction::class)` ; `->handle(self::auteur(), [['produit' => ['nom' => 'Stylo', 'reference' => 'STYLO', 'prix_vente_ttc' => '2.40', 'taux_tva' => '20'], 'quantite' => 6, …` ; `app(ValiderInventaireOuvertureAction::class)` ; `->handle(self::auteur(), $inventaire)` ; `app(ModifierFactureAchatAction::class)` ; `->handle(self::auteur(), $achat, $fournisseur, [['produit_id' => $produit->id, 'quantite' => 10, 'prix_unitaire_ht' => '3']])` ; `app(CreerAvoirFournisseurAction::class)` ; `->handle(self::auteur(), $achat, [['ligne_achat_id' => $achat->lignes()->sole()->id, 'quantite' => 2]], 'Abîmé')` ….
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertSame([0, '3.0000'], [$retire->fresh()?->stock_quantite, $produit->fresh()?->cmup_ht])
2. $this->assertSame([[20, '3.0000'], [20, '5.0000'], [2, '7.0000'], [15, '6.0000']], [[$suiviCoupe->fresh()?->stock_quantite, $suiviCoupe->fresh()?->cmup_ht], [$suiviRetabli->fresh()?->stock_quantite, $suiviRetabli->fresh()?->cmup_ht], [$sansSuivi->fresh()?->stock_quantite, $sansSuivi->fresh()?->cmup_ht], [$decocheALaCorrection->fresh()?->stock_quantite, $decocheALaCorrection->fresh()?->cmup_ht],])
3. $this->assertSame([], $this->ecartsDuStock())
4. $this->assertSame('5.0000', $suiviRetabli->fresh()?->cmup_ht)
5. $this->assertSame([], $this->ecartsDuStock())
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
