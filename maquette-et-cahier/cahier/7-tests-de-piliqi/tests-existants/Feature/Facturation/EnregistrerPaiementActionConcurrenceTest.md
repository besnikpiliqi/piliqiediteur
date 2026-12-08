# `tests/Feature/Facturation/EnregistrerPaiementActionConcurrenceTest.php`

- **Sort du fichier** : adapter
- **Module** : 6 (3)
- **Objet** : Ventes, factures, avoirs, paiements, caisse et clôtures.
- **Tests** : 3 ; **assertions** (développées dans les aides) : 33 ; sorts : adapter 3

## `test_deux_paiements_simultanes_de_60_euros_sur_un_ticket_de_100_euros_n_en_acceptent_qu_un`

- **Ligne** : 70
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `->set(Magasin::query()->findOrFail($magasinId))` ; `app(VerificateurIntegrite::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (11) :

~~~~~
1. $this->fail("Au bout de {$limite} s, l'autre processus tourne sans attendre de verrou que tient le test : l'opération concurrente ne passerait pas après celle du test.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::concurrencerDesQueLeRegistreEstVerrouille() → TestCase::attendreQueLeProcessusAttendeUnVerrou()
2. $this->assertInstanceOf(InvokedProcess::class, $concurrente)
3. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::attendreLeProcessusConcurrent()
4. $this->assertFalse($resultat->successful())
5. $this->assertStringContainsString("Le montant imputé sur la facture {$ticket->numero} (60,00 €) dépasse ce qui en reste dû (40,00 €).", $resultat->errorOutput())
6. $this->assertSame([$premier->id], Paiement::query()->pluck('id')->all())
7. $this->assertSame(['60.00'], PaiementAllocation::query()->where('facture_id', $factureId)->pluck('montant_alloue')->all())
8. $this->assertSame([StatutFacture::PartiellementPayee, 6000, 4000], [$ticket->fresh()->statut, $ticket->fresh()->montantPayeEnCentimes(), $ticket->fresh()->montantRestantEnCentimes()])
9. $this->assertSame([], app(VerificateurIntegrite::class)->verifier(app(TenantContext::class)->magasin())->anomalies())
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_deux_contre_passations_simultanees_du_meme_paiement_n_en_acceptent_qu_une`

- **Ligne** : 94
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `->set(Magasin::query()->findOrFail($magasinId))` ; `app(ContrePasserPaiementAction::class)` ; `->handle(self::auteur(), Paiement::query()->findOrFail($paiementId), 'Saisi deux fois')` ; `->handle(self::auteur(), $errone, 'Saisi deux fois')` ; `app(VerificateurIntegrite::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (10) :

~~~~~
1. $this->fail("Au bout de {$limite} s, l'autre processus tourne sans attendre de verrou que tient le test : l'opération concurrente ne passerait pas après celle du test.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::concurrencerDesQueLeRegistreEstVerrouille() → TestCase::attendreQueLeProcessusAttendeUnVerrou()
2. $this->assertInstanceOf(InvokedProcess::class, $concurrente)
3. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::attendreLeProcessusConcurrent()
4. $this->assertFalse($resultat->successful())
5. $this->assertStringContainsString('Ce paiement a déjà été contre-passé.', $resultat->errorOutput())
6. $this->assertSame(['-60.00', '60.00'], Paiement::query()->orderBy('montant')->pluck('montant')->all())
7. $this->assertSame([StatutFacture::Emise, 10000], [$ticket->fresh()->statut, $ticket->fresh()->montantRestantEnCentimes()])
8. $this->assertSame([], app(VerificateurIntegrite::class)->verifier(app(TenantContext::class)->magasin())->anomalies())
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_contre_passation_et_une_facture_emise_au_meme_instant_n_imputent_le_credit_qu_une_fois`

- **Ligne** : 124
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Magasin`, `Client`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `->set($magasin)` ; `app(EnregistrerAvoirAction::class)` ; `->handle(self::auteur(), $client, [['ligne_facture_id' => $reprise->lignes()->sole()->id, 'quantite' => 1]], 'Retour')` ; `->set(Magasin::query()->findOrFail($magasinId))` ; `app(ContrePasserPaiementAction::class)` ; `->handle(self::auteur(), $paiementErrone, 'Saisi sur la mauvaise facture')` ; `app(VerificateurIntegrite::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (12) :

~~~~~
1. $this->assertSame([0, 1200], [$rouverte->fresh()->montantRestantEnCentimes(), $client->soldeCrediteurEnCentimes()])
2. $this->fail("Au bout de {$limite} s, l'autre processus tourne sans attendre de verrou que tient le test : l'opération concurrente ne passerait pas après celle du test.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::concurrencerDesQueLeRegistreEstVerrouille() → TestCase::attendreQueLeProcessusAttendeUnVerrou()
3. $this->assertInstanceOf(InvokedProcess::class, $concurrente)
4. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::attendreLeProcessusConcurrent()
5. $this->assertTrue($resultat->successful(), $resultat->errorOutput())
6. $this->assertSame([[$rouverte->id, $contrePassation->id, '12.00']], AvoirAllocation::query()->where('avoir_id', $avoir->id)->get()->map(fn (AvoirAllocation $credit): array => [$credit->facture_id, $credit->paiement_id, $credit->montant_alloue])->all(),)
7. $this->assertSame([StatutFacture::PartiellementPayee, 0, 1200, 8800], [$rouverte->fresh()->statut, $rouverte->fresh()->montantPayeEnCentimes(), $rouverte->fresh()->montantCrediteParAvoirEnCentimes(), $rouverte->fresh()->montantRestantEnCentimes()])
8. $this->assertSame([StatutFacture::Emise, 0, 2000], [$nouvelle->statut, $nouvelle->montantCrediteParAvoirEnCentimes(), $nouvelle->montantRestantEnCentimes()])
9. $this->assertSame(0, $client->soldeCrediteurEnCentimes())
10. $this->assertSame([], app(VerificateurIntegrite::class)->verifier($magasin)->anomalies())
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
