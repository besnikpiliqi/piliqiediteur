# `tests/Feature/Facturation/ContrePasserPaiementActionTest.php`

- **Sort du fichier** : adapter
- **Module** : 6 (17)
- **Objet** : Ventes, factures, avoirs, paiements, caisse et clôtures.
- **Tests** : 17 ; **assertions** (développées dans les aides) : 95 ; sorts : adapter 17

## `test_la_contre_passation_annule_le_paiement_errone_et_rouvre_la_facture`

- **Ligne** : 113
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client (professionnel)` ; aides : `responsable()`, `magasinActif()`, `facture()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : `$this->actingAs($operateur)`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertSame([$client->id, ModePaiement::Especes, '-100.00', 'CAISSE-7', 'Erreur de saisie : 10 € reçus', '2026-10-09', $operateur->id, $errone->id], [$contrePassation->client_id, $contrePassation->mode_paiement, $contrePassation->montant, $contrePassation->reference, $contrePassation->notes, $contrePassation->recu_le, $contrePassation->cree_par, $contrePassation->contre_passe_paiement_id],)
2. $this->assertSame([[$facture->id, '-100.00']], $contrePassation->allocations->map(fn ($allocation): array => [$allocation->facture_id, $allocation->montant_alloue])->all())
3. $this->assertSame(['83.33', '16.67', '100.00'], [$facture->total_ht, $facture->total_tva, $facture->total_ttc])
4. $this->assertSame([StatutFacture::Emise, 0, 10000], [$facture->statut, $facture->montantPayeEnCentimes(), $facture->montantRestantEnCentimes()])
5. $this->assertSame(['100.00', null], [$errone->fresh()->montant, $errone->fresh()->contre_passe_paiement_id])
6. $this->assertTrue($errone->fresh()->contrePassation->is($contrePassation))
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_bon_paiement_saisi_apres_la_contre_passation_laisse_la_facture_partiellement_payee`

- **Ligne** : 136
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client (professionnel)` ; aides : `magasinActif()`, `facture()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->assertSame([StatutFacture::PartiellementPayee, 1000, 9000], [$facture->statut, $facture->montantPayeEnCentimes(), $facture->montantRestantEnCentimes()])
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_facture_echue_rouverte_par_la_contre_passation_est_en_retard`

- **Ligne** : 149
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client (professionnel)` ; aides : `magasinActif()`, `facture()` ; horloge : `$this->travelTo(self::aParis('2026-09-01 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->assertSame([StatutFacture::EnRetard, 10000], [$facture->fresh()->statut, $facture->fresh()->montantRestantEnCentimes()])
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_facture_envoyee_au_client_rouverte_par_la_contre_passation_redevient_envoyee`

- **Ligne** : 163
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client (professionnel)` ; aides : `magasinActif()`, `facture()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(EnvoyerDocumentAction::class)` ; `->handle(self::auteur(), $facture, 'compta@client.fr', null)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->assertSame([StatutFacture::Envoyee, 10000], [$facture->fresh()->statut, $facture->fresh()->montantRestantEnCentimes()])
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_paiement_reparti_sur_deux_factures_les_rouvre_toutes_les_deux`

- **Ligne** : 177
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client (professionnel)` ; aides : `magasinActif()`, `facture()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertSame([[$premiere->id, '-60.00'], [$seconde->id, '-40.00']], $contrePassation->allocations->sortBy('id')->map(fn ($allocation): array => [$allocation->facture_id, $allocation->montant_alloue])->values()->all())
2. $this->assertSame([StatutFacture::Emise, 6000], [$premiere->fresh()->statut, $premiere->fresh()->montantRestantEnCentimes()])
3. $this->assertSame([StatutFacture::Emise, 4000], [$seconde->fresh()->statut, $seconde->fresh()->montantRestantEnCentimes()])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_paiement_ne_se_contre_passe_qu_une_fois`

- **Ligne** : 192
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client (professionnel)` ; aides : `magasinActif()`, `facture()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertThrows(fn () => $this->contrePasser($errone), LogicException::class, 'Ce paiement a déjà été contre-passé.')
2. $this->assertSame(2, Paiement::query()->count())
3. $this->assertSame(10000, $facture->fresh()->montantRestantEnCentimes())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_contre_passation_ne_se_contre_passe_pas`

- **Ligne** : 206
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client (professionnel)` ; aides : `magasinActif()`, `facture()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertThrows(fn () => $this->contrePasser($contrePassation), LogicException::class, 'Une contre-passation ne se contre-passe pas.')
2. $this->assertSame(2, Paiement::query()->count())
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_contre_passation_sans_motif_est_refusee`

- **Ligne** : 218
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client (professionnel)` ; aides : `magasinActif()`, `facture()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertThrows(fn () => $this->contrePasser($errone, ' '), LogicException::class, 'Indiquez le motif de la contre-passation.')
2. $this->assertSame([1, StatutFacture::Payee], [Paiement::query()->count(), $facture->fresh()->statut])
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_contre_passation_attend_le_lendemain_d_une_journee_cloturee`

- **Ligne** : 235
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client (professionnel)` ; aides : `magasinActif()`, `facture()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 18:00:00'))` ; `$this->travelTo(self::aParis('2026-10-10 09:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CloturerCaisseAction::class)` ; `->handle(self::auteur(), $magasin, Calendrier::deParis()->aujourdhui())`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertThrows(fn () => $this->contrePasser($errone), LogicException::class, 'La journée du 09/10/2026 est clôturée : la contre-passation pourra être faite demain.')
2. $this->assertSame('2026-10-10', $contrePassation->recu_le)
3. $this->assertSame(StatutFacture::Emise, $facture->fresh()->statut)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_contre_passation_est_signee_dans_la_chaine_des_encaissements`

- **Ligne** : 258
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client (professionnel)` ; aides : `magasinActif()`, `facture()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(VerificateurIntegrite::class)` ; `app(TenantContext::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (10) :

~~~~~
1. $this->assertSame([[1, 'paiement', $errone->id], [2, 'contre_passation', $contrePassation->id], [3, 'paiement', $bon->id]], $chaine->map(fn (EnregistrementFiscal $enregistrement): array => [$enregistrement->sequence, $enregistrement->type, (int) $enregistrement->document_id])->all(),)
2. $this->assertSame('Contre-passation', $chaine[1]->libelleDuType())
3. $this->assertSame(['mode' => 'especes', 'montant' => -10000, 'notes' => 'Erreur de saisie : 10 € reçus'], Arr::only($donnees['paiement'], ['mode', 'montant', 'notes']))
4. $this->assertSame(['paiement_id' => $errone->id, 'sequence' => 1], $donnees['contre_passe'])
5. $this->assertSame([['facture_id' => $facture->id, 'numero' => 'FAC-LYON1-2026-000001', 'montant' => -10000]], $donnees['allocations'])
6. $this->assertNull($this->donneesSignees($bon)['contre_passe'])
7. $this->assertSame(1, openssl_verify($enregistrement->contenu, base64_decode(strtr($enregistrement->signature, '-_', '+/')), $clePublique, OPENSSL_ALGO_SHA256))
8. $this->assertSame([], app(VerificateurIntegrite::class)->verifier(app(TenantContext::class)->magasin())->anomalies())
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_paiement_contre_passe_reste_inalterable_en_base`

- **Ligne** : 285
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client (professionnel)` ; aides : `magasinActif()`, `facture()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `DB::table('paiements')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('paiements')->where('magasin_id', $magasin->id)->where('id', $errone->id)->update(['montant' => '10.00'])), QueryException::class)
2. $this->assertSame('100.00', $errone->fresh()->montant)
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_paiement_d_un_autre_magasin_est_introuvable`

- **Ligne** : 298
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client (professionnel)` ; aides : `magasinActif()`, `facture()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertThrows(fn () => $this->contrePasser($paiementDeB), ModelNotFoundException::class)
2. $this->assertSame(1, Paiement::query()->withoutGlobalScope(MagasinScope::class)->count())
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_bon_paiement_ne_regle_que_ce_que_le_credit_impute_a_la_contre_passation_laisse_du`

- **Ligne** : 317
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client (professionnel)` ; aides : `magasinActif()`, `facture()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(EnregistrerAvoirAction::class)` ; `->handle(self::auteur(), $client, [['ligne_facture_id' => $dejaPayee->lignes()->sole()->id, 'quantite' => 1]], 'Retour')` ; `app(VerificateurIntegrite::class)` ; `app(TenantContext::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (9) :

~~~~~
1. $this->assertSame(9000, $client->soldeCrediteurEnCentimes())
2. $this->assertSame([StatutFacture::Payee, 1000, 9000, 0], [$facture->statut, $facture->montantPayeEnCentimes(), $facture->montantCrediteParAvoirEnCentimes(), $facture->montantRestantEnCentimes()])
3. $this->assertSame([[$avoir->id, $facture->id, '90.00']], $contrePassation->creditsImputes->map(fn ($credit): array => [$credit->avoir_id, $credit->facture_id, $credit->montant_alloue])->all())
4. $this->assertSame([], $bon->creditsImputes->all())
5. $this->assertSame(0, $client->soldeCrediteurEnCentimes())
6. $this->assertSame([['avoir_id' => $avoir->id, 'avoir_numero' => 'AV-LYON1-2026-000001', 'facture_id' => $facture->id, 'facture_numero' => 'FAC-LYON1-2026-000002', 'montant' => 9000,]], $this->donneesSignees($contrePassation)['credits_imputes'])
7. $this->assertSame([], app(VerificateurIntegrite::class)->verifier(app(TenantContext::class)->magasin())->anomalies())
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_contre_passation_rend_le_credit_que_le_paiement_errone_avait_impute`

- **Ligne** : 375
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(VerificateurIntegrite::class)` ; `app(TenantContext::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ContrePasserPaiementActionTest::paiementErroneQuiImputeDuCredit() → TestCase::ouvrirUneSociete()
2. $this->assertSame([StatutFacture::Payee, 0], [$ticket->fresh()->statut, $bon->fresh()->creditEnCentimes()])
3. $this->assertSame([[$bon->id, $ticket->id, '-20.00']], $contrePassation->creditsImputes->map(fn ($credit): array => [$credit->avoir_id, $credit->facture_id, $credit->montant_alloue])->all())
4. $this->assertSame([['avoir_id' => $bon->id, 'avoir_numero' => 'AV-MABOUT-2026-000001', 'facture_id' => $ticket->id, 'facture_numero' => 'TK-MABOUT-2026-000002', 'montant' => -2000,]], $this->donneesSignees($contrePassation)['credits_imputes'])
5. $this->assertSame([StatutFacture::Emise, 0, 0, 5000], [$ticket->statut, $ticket->montantPayeEnCentimes(), $ticket->montantCrediteParAvoirEnCentimes(), $ticket->montantRestantEnCentimes()])
6. $this->assertSame(2000, $bon->fresh()->creditEnCentimes())
7. $this->assertSame([], app(VerificateurIntegrite::class)->verifier(app(TenantContext::class)->magasin())->anomalies())
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_aucune_requete_ne_verrouille_une_ligne_d_une_table_en_ajout_seul`

- **Ligne** : 406
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `DB::select("select distinct c.relname as nom from pg_trigger t join pg_class c on c.oid = t.tgrelid where t.tgname like '%\\_ajout\\_seul\\_update'")` ; `app(EncaisserEnPlusieursModesAction::class)` ; `->handle(self::auteur(), $ticket, [new PartDeReglement(ModePaiement::CarteBancaire, 3000)], [$bon->numero], Calendrier::deParis()->aujourdhui())` ; `app(CloturerCaisseAction::class)` ; `->handle(self::auteur(), app(TenantContext::class)->magasin(), Calendrier::deParis()->aujourdhui())` ; `app(TenantContext::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertSame(['avoir_allocations', 'bordereaux_detaxe', 'changements_fin_exercice', 'clotures_caisse', 'clotures_caisse_personnelles', 'clotures_caisse_personnelles_factures', 'clotures_caisse_personnelles_paiements', 'consultations_vies', 'enregistrements_fiscaux', 'lignes_recu_paiement', 'mouvements_stock', 'paiement_allocations', 'paiements', 'preuves_operation', 'recus_paiement', 'reponses_des_devis', 'visas_detaxe'], $tablesEnAjoutSeul)
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ContrePasserPaiementActionTest::paiementErroneQuiImputeDuCredit() → TestCase::ouvrirUneSociete()
3. $this->assertSame(9 - 1 - 3 + 1, app(TenantContext::class)->runAs($magasin, fn (): ?int => $carnet->fresh()?->stock_quantite)) ⟵ ContrePasserPaiementActionTest::parcoursDuStockDUnAutreMagasin()
4. $this->assertSame([], $verrous)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_credit_d_un_avoir_deja_impute_sur_la_facture_s_y_impute_de_nouveau_a_la_contre_passation`

- **Ligne** : 482
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client (professionnel)`, `Produit` ; aides : `magasinActif()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(EmettreFactureAction::class)` ; `->handle(self::auteur(), app(CreerFactureAction::class)->handle(self::auteur(), $client, [['produit_id' => $produit->id, 'quantite' => 2]]))` ; `app(CreerFactureAction::class)` ; `->handle(self::auteur(), $client, [['produit_id' => $produit->id, 'quantite' => 2]])` ; `app(EnregistrerAvoirAction::class)` ; `->handle(self::auteur(), $client, [['ligne_facture_id' => $facture->lignes()->sole()->id, 'quantite' => 1]])` ; `app(VerificateurIntegrite::class)` ; `app(TenantContext::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertSame([StatutFacture::Payee, 3000], [$facture->fresh()->statut, $avoir->fresh()->creditEnCentimes()])
2. $this->assertSame([[null, '20.00'], [$contrePassation->id, '30.00']], $avoir->allocations()->orderBy('id')->get()->map(fn ($allocation): array => [$allocation->paiement_id, $allocation->montant_alloue])->all(),)
3. $this->assertSame([], $bon->creditsImputes->all())
4. $this->assertSame([StatutFacture::Payee, 0, 0], [$facture->fresh()->statut, $facture->fresh()->montantRestantEnCentimes(), $avoir->fresh()->creditEnCentimes()])
5. $this->assertSame([], app(VerificateurIntegrite::class)->verifier(app(TenantContext::class)->magasin())->anomalies())
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_credit_solde_d_abord_la_facture_la_plus_ancienne_avec_l_avoir_le_plus_ancien`

- **Ligne** : 510
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client (professionnel)` ; aides : `magasinActif()`, `facture()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(EnregistrerAvoirAction::class)` ; `->handle(self::auteur(), $client, [['ligne_facture_id' => $retourneeA->lignes()->sole()->id, 'quantite' => 1]])` ; `->handle(self::auteur(), $client, [['ligne_facture_id' => $retourneeB->lignes()->sole()->id, 'quantite' => 1]])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertSame([[$avoirAncien->id, $ancienne->id, '30.00'], [$avoirRecent->id, $ancienne->id, '30.00'], [$avoirRecent->id, $recente->id, '20.00']], $contrePassation->creditsImputes->sortBy('id')->map(fn ($credit): array => [$credit->avoir_id, $credit->facture_id, $credit->montant_alloue])->values()->all(),)
2. $this->assertSame([], $bon->creditsImputes->all())
3. $this->assertSame([StatutFacture::Payee, StatutFacture::Payee], [$ancienne->fresh()->statut, $recente->fresh()->statut])
4. $this->assertSame(0, $client->soldeCrediteurEnCentimes())
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
