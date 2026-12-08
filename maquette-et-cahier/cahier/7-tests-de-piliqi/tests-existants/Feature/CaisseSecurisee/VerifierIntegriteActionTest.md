# `tests/Feature/CaisseSecurisee/VerifierIntegriteActionTest.php`

- **Sort du fichier** : adapter
- **Module** : 6 (9)
- **Objet** : Caisse sécurisée : registre, signature, JET, intégrité.
- **Tests** : 9 ; **assertions** (développées dans les aides) : 50 ; sorts : adapter 9

## `test_une_verification_conforme_inscrit_l_operation_de_controle_et_ses_points_de_reprise`

- **Ligne** : 102
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `magasinActif()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->vendre()` ; `$this->verifier(complet: true)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertTrue($rapport->estConforme())
2. $this->assertSame([[1, '260'], [2, '280']], $this->journal())
3. $this->assertSame(['verification' => 'complete', 'declenchement' => 'commande', 'resultat' => 'conforme', 'nombre_anomalies' => 0, 'enregistrements_verifies' => ['vente' => 1, 'encaissement' => 1, 'evenement' => 1], 'points_de_reprise' => ['vente' => ['sequence' => 1, 'signature' => $this->signatureDe(ChaineFiscale::Vente, 1)], 'encaissement' => ['sequence' => 1, 'signature' => $this->signatureDe(ChaineFiscale::Encaissement, 1)], 'evenement' => ['sequence' => 1, 'signature' => $this->signatureDe(ChaineFiscale::Evenement, 1)],],], $this->detailsDuDernierControle())
4. Log::shouldNotHaveReceived('critical')
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_chaque_anomalie_s_inscrit_au_journal_avant_l_operation_de_controle_et_est_signalee`

- **Ligne** : 132
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `magasinActif()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->vendre()` ; `DB::table('lignes_facture')` ; `DB::table('sequences_documents')` ; `$this->verifier(complet: true)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (10) :

~~~~~
1. $this->fail("La garde des documents émis de {$table} accepte cette écriture.") ⟵ TestCase::falsifierMalgreLaGardeDesDocumentsEmis()
2. $this->assertSame('P0001', $refus->errorInfo[0] ?? null, $refus->getMessage()) ⟵ TestCase::falsifierMalgreLaGardeDesDocumentsEmis()
3. $this->assertStringContainsString(GardesDesDocumentsEmis::nom($table).'()', $refus->getMessage()) ⟵ TestCase::falsifierMalgreLaGardeDesDocumentsEmis()
4. $this->assertCount(2, $rapport->anomalies())
5. $this->assertSame([[1, '260'], [2, '90'], [3, '95'], [4, '280']], $this->journal())
6. $this->assertSame([['controle' => 'document', 'message' => 'Le ticket TK-LYON1-2026-000001 ne correspond plus à ce qui a été signé à son émission (lignes).', 'chaine' => 'vente', 'sequence' => 1, 'document' => 'facture', 'document_id' => $ticket->id], ['controle' => 'numerotation', 'message' => 'Série TK-LYON1-2026- : 1 numéro(s) attribué(s) sans document : TK-LYON1-2026-000002.', 'serie' => 'TK-LYON1-2026-'],], $anomalies)
7. $this->assertSame(['resultat' => 'anomalies', 'nombre_anomalies' => 2], Arr::only($this->detailsDuDernierControle(), ['resultat', 'nombre_anomalies']))
8. Log::shouldHaveReceived('critical')->once()->withArgs(static fn (string $message, array $contexte): bool => $contexte['magasin_id'] === $magasin->id && $contexte['nombre_anomalies'] === 2 && $contexte['anomalies'][1] === '[95] Série TK-LYON1-2026- : 1 numéro(s) attribué(s) sans document : TK-LYON1-2026-000002.')
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_verification_incrementale_reprend_apres_la_derniere_operation_de_controle`

- **Ligne** : 162
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `magasinActif()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->vendre()` ; `$this->verifier(complet: true)` ; `$this->vendre(20)` ; `$this->verifier(complet: false)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($rapport->complet)
2. $this->assertSame(['verification' => 'incrementale', 'enregistrements_verifies' => ['vente' => 1, 'encaissement' => 1, 'evenement' => 1]], Arr::only($this->detailsDuDernierControle(), ['verification', 'enregistrements_verifies']))
3. $this->assertSame(['vente' => 2, 'encaissement' => 2, 'evenement' => 2], Arr::map($this->detailsDuDernierControle()['points_de_reprise'], static fn (array $pointDeReprise): int => $pointDeReprise['sequence']),)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_sans_operation_de_controle_precedente_la_verification_reprend_tout_le_registre`

- **Ligne** : 179
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `magasinActif()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->vendre()` ; `$this->verifier(complet: false)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertTrue($rapport->complet)
2. $this->assertSame('complete', $this->detailsDuDernierControle()['verification'])
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_apres_une_operation_de_controle_sans_point_de_reprise_la_verification_est_complete`

- **Ligne** : 195
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `magasinActif()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->verifier(complet: true)` ; `$this->verifier(complet: false)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertTrue($rapport->complet)
2. $this->assertSame(['verification' => 'complete', 'enregistrements_verifies' => ['vente' => 0, 'encaissement' => 0, 'evenement' => 2]], Arr::only($this->detailsDuDernierControle(), ['verification', 'enregistrements_verifies']),)
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_operation_de_controle_falsifiee_fait_verifier_tout_le_registre`

- **Ligne** : 214
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `magasinActif()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->vendre()` ; `$this->verifier(complet: true)` ; `$this->retirerLeDeclencheur('enregistrements_fiscaux', 'enregistrements_fiscaux_ajout_seul_update')` ; `DB::table('enregistrements_fiscaux')` ; `$this->verifier(complet: false)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertTrue($rapport->complet)
2. $this->assertSame(['Enregistrement n° 2 du journal des événements : sa signature ne correspond pas à son contenu signé.'], array_map(static fn (AnomalieFiscale $anomalie): string => $anomalie->message, $rapport->anomalies(),))
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_rapport_et_le_journal_ne_retiennent_que_les_cent_premieres_anomalies_d_une_verification`

- **Ligne** : 239
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `magasinActif()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `DB::transaction(function (): void { foreach (range(1, 104) as $export) { app(RegistreFiscal::class)->journaliser(CodeEvenement::ExportDeDonnees, ['ex…` ; `app(RegistreFiscal::class)` ; `$this->verifier(complet: true)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertSame(105, $rapport->nombreDAnomalies())
2. $this->assertCount(100, $rapport->anomalies())
3. $this->assertSame(100, EnregistrementFiscal::query()->where('type', '90')->count())
4. $this->assertSame(105, $this->detailsDuDernierControle()['nombre_anomalies'])
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_sans_cle_de_signature_la_verification_est_refusee_sans_rien_inscrire`

- **Ligne** : 262
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `magasinActif()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->vendre()` ; `$this->verifier(complet: true)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertThrows(fn () => $this->verifier(complet: true), ModuleFiscalNonConfigureException::class, 'Caisse sécurisée non configurée : la clé privée de signature (CAISSE_SECURISEE_CLE_PRIVEE) est absente.',)
2. $this->assertSame([[1, '260']], $this->journal())
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_ecart_dans_le_stock_previent_le_proprietaire_sans_rien_bloquer`

- **Ligne** : 284
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Produit` ; aides : `magasinActif()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->retirerLeDeclencheur('produits', 'produits_stock_par_le_grand_livre')` ; `DB::table('produits')` ; `$this->verifier(true)` ; `$this->vendre()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($rapport->estConforme())
2. Log::shouldHaveReceived('critical')->once()
3. $this->assertSame(EcartDansLeStock::class, $notification->type)
4. $this->assertSame("{$magasin->nom} : Écart dans le stock", $notification->data['title'])
5. $this->assertSame(1, Facture::query()->whereNotNull('numero')->count())
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
