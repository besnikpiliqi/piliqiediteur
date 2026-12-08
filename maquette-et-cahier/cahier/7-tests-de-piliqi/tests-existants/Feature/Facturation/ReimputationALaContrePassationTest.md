# `tests/Feature/Facturation/ReimputationALaContrePassationTest.php`

- **Sort du fichier** : adapter
- **Module** : 6 (8)
- **Objet** : Ventes, factures, avoirs, paiements, caisse et clôtures.
- **Tests** : 8 ; **assertions** (développées dans les aides) : 54 ; sorts : adapter 8

## `test_le_credit_d_avoir_disponible_s_impute_sur_la_facture_rouverte_par_la_contre_passation`

- **Ligne** : 121
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client (professionnel)` ; aides : `magasin()`, `facture()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ReimputationALaContrePassationTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertSame(10000, $client->soldeCrediteurEnCentimes())
3. $this->assertSame([StatutFacture::Payee, 0, 10000, 0], [$facture->statut, $facture->montantPayeEnCentimes(), $facture->montantCrediteParAvoirEnCentimes(), $facture->montantRestantEnCentimes()])
4. $this->assertSame([[$avoir->id, $facture->id, '100.00']], self::creditsImputesPar($contrePassation))
5. $this->assertSame(0, $client->soldeCrediteurEnCentimes())
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_credit_s_impute_de_la_plus_ancienne_a_la_plus_recente`

- **Ligne** : 145
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client (professionnel)` ; aides : `magasin()`, `facture()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ReimputationALaContrePassationTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertSame([[$avoirDe30->id, $f1->id, '30.00'], [$avoirDe50->id, $f1->id, '30.00'], [$avoirDe50->id, $f2->id, '20.00']], self::creditsImputesPar($contrePassation))
3. $this->assertSame([StatutFacture::Payee, 0], [$f1->fresh()->statut, $f1->fresh()->montantRestantEnCentimes()])
4. $this->assertSame([StatutFacture::PartiellementPayee, 2000], [$f2->fresh()->statut, $f2->fresh()->montantRestantEnCentimes()])
5. $this->assertSame(0, $client->soldeCrediteurEnCentimes())
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_imputations_se_relisent_dans_l_ordre_de_leur_enregistrement_quel_que_soit_l_ordre_des_lignes_en_base`

- **Ligne** : 178
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client (professionnel)` ; aides : `magasin()`, `facture()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ReimputationALaContrePassationTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertSame([$f1->id, $f2->id], $virement->allocations()->pluck('facture_id')->all())
3. $this->assertSame(['60.00', '-60.00'], $f1->allocationsPaiement()->pluck('montant_alloue')->all())
4. $this->assertSame([$avoirDe30->id, $avoirDe50->id], $f1->allocationsAvoir()->pluck('avoir_id')->all())
5. $this->assertSame([$f1->id, $f2->id], $avoirDe50->allocations()->pluck('facture_id')->all())
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_credit_s_impute_d_abord_sur_la_facture_rouverte_qu_il_corrige`

- **Ligne** : 206
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client (professionnel)` ; aides : `magasin()`, `facture()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ReimputationALaContrePassationTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertSame(2000, $client->soldeCrediteurEnCentimes())
3. $this->assertSame([[$avoir->id, $f2->id, '20.00']], self::creditsImputesPar($contrePassation))
4. $this->assertSame([StatutFacture::Emise, 6000], [$f1->fresh()->statut, $f1->fresh()->montantRestantEnCentimes()])
5. $this->assertSame([StatutFacture::PartiellementPayee, 2000], [$f2->fresh()->statut, $f2->fresh()->montantRestantEnCentimes()])
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_reimputation_est_signee_avec_la_contre_passation_et_le_verificateur_la_retrouve`

- **Ligne** : 229
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client (professionnel)` ; aides : `magasin()`, `facture()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(VerificateurIntegrite::class)` ; `$this->retirerLeDeclencheur('avoir_allocations', 'avoir_allocations_ajout_seul_update')` ; `DB::table('avoir_allocations')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ReimputationALaContrePassationTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertSame([['avoir_id' => $avoir->id, 'avoir_numero' => 'AV-MABOUT-2026-000001', 'facture_id' => $facture->id, 'facture_numero' => 'FAC-MABOUT-2026-000001', 'montant' => 10000,]], self::donneesSignees($contrePassation)['credits_imputes'])
3. $this->assertSame([], app(VerificateurIntegrite::class)->verifier($magasin)->anomalies())
4. $this->assertContains("Le paiement (identifiant interne {$contrePassation->id}) ne correspond plus à ce qui a été signé à son enregistrement (credits_imputes).", array_map(fn (AnomalieFiscale $anomalie): string => $anomalie->message, app(VerificateurIntegrite::class)->verifier($magasin)->anomalies()),)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_credit_d_un_bon_d_avoir_du_client_comptoir_ne_s_impute_jamais_sur_une_autre_vente`

- **Ligne** : 263
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Produit` ; aides : `magasin()`, `facture()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(VerificateurIntegrite::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ReimputationALaContrePassationTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertSame([2000, 2500], [$bon->fresh()->creditEnCentimes(), $retourPartiel->fresh()->creditEnCentimes()])
3. $this->assertSame([[$retourPartiel->id, $ticket->id, '25.00']], self::creditsImputesPar($contrePassation))
4. $this->assertSame([2000, 0], [$bon->fresh()->creditEnCentimes(), $retourPartiel->fresh()->creditEnCentimes()])
5. $this->assertSame([2500, 3000], [$ticket->fresh()->montantRestantEnCentimes(), $resteDu->fresh()->montantRestantEnCentimes()])
6. $this->assertSame([], app(VerificateurIntegrite::class)->verifier($magasin)->anomalies())
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_contre_passation_sans_credit_disponible_ne_change_rien`

- **Ligne** : 286
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client (professionnel)` ; aides : `magasin()`, `facture()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(VerificateurIntegrite::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ReimputationALaContrePassationTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertSame(0, AvoirAllocation::query()->count())
3. $this->assertSame([], self::donneesSignees($contrePassation)['credits_imputes'])
4. $this->assertSame([StatutFacture::Emise, 10000], [$facture->fresh()->statut, $facture->fresh()->montantRestantEnCentimes()])
5. $this->assertSame([], app(VerificateurIntegrite::class)->verifier($magasin)->anomalies())
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_sans_facture_due_le_credit_du_client_ne_s_impute_nulle_part`

- **Ligne** : 305
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client (professionnel)` ; aides : `magasin()`, `facture()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ImputationDuCredit::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ReimputationALaContrePassationTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertSame([], app(ImputationDuCredit::class)->apresUneContrePassation($client))
3. $this->assertCount(1, DB::getQueryLog(), 'Seules les factures dues du client sont lues.')
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
