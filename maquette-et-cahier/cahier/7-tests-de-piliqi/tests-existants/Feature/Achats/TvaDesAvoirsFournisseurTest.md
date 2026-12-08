# `tests/Feature/Achats/TvaDesAvoirsFournisseurTest.php`

- **Sort du fichier** : adapter
- **Module** : 5 (9)
- **Objet** : Achats, avoirs des fournisseurs et stock.
- **Tests** : 9 ; **assertions** (développées dans les aides) : 59 ; sorts : adapter 9

## `test_la_note_d_avoir_du_fournisseur_prime_dans_la_tolerance`

- **Ligne** : 56
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertSame([['40.02', '40.02', '8.01', '48.03']], $this->montantsDesLignes($avoir))
2. $this->assertSame([['20.00', '40.02', '8.01', '8.00', '8.01', null]], $this->montantsDesTaux($avoir))
3. $this->assertSame(['40.02', '8.01', '48.03', false], [$avoir->total_ht, $avoir->total_tva, $avoir->total_ttc, $avoir->tva_a_verifier])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_ecart_au_dela_de_la_tolerance_se_confirme_et_marque_l_avoir`

- **Ligne** : 74
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (11) :

~~~~~
1. $this->fail('Un HT écrit à 5,00 € de la proposition demande une confirmation.')
2. $this->assertSame('« Câble USB-C » : le HT saisi (45,00 €) s\'écarte de 5,00 € de la quantité × le PU HT, remise déduite (40,00 €). Vérifiez la facture. '.ConfirmationDesEcartsRequiseException::CONSIGNE, $refus->getMessage(),)
3. $this->assertSame(0, AvoirFournisseur::query()->count())
4. $this->assertSame([['45.00', '45.00', '9.00', '54.00']], $this->montantsDesLignes($avoir))
5. $this->assertSame([['20.00', '45.00', '9.00', '9.00', null, (int) self::auteur()->id]], $this->montantsDesTaux($avoir))
6. $this->assertTrue($avoir->tva_a_verifier)
7. $this->assertSame([['document' => $document, 'ecarts' => [['base' => 4500, 'ecart' => 0, 'lignes' => [['ecart' => 500, 'ht_calcule' => 4000, 'ht_saisi' => 4500, 'reference' => 'CABLE-USB']], 'taux' => 2000, 'tva_calculee' => 900, 'tva_saisie' => 900,]],]], $this->valeursAuditees(ActionAuditee::EcartsDuFournisseurConfirmes))
8. $this->assertSame([['document' => $document]], $this->valeursAuditees(ActionAuditee::TvaAVerifierPosee))
9. $this->assertSame([true, [['base_ht' => '45.00', 'montant_tva' => '9.00', 'montant_tva_calcule' => '9.00', 'montant_tva_saisi' => null, 'taux_tva' => '20.00']]], [$emis[0]['tva_a_verifier'], $emis[0]['taux']])
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_tva_proposee_suit_le_ht_qu_ecrit_la_note_d_avoir`

- **Ligne** : 122
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertSame([['5.00', '5.00', '1.00', '6.00']], $this->montantsDesLignes($avoir))
2. $this->assertSame([['20.00', '5.00', '1.00', '1.00', null, (int) self::auteur()->id]], $this->montantsDesTaux($avoir))
3. $this->assertSame(['5.00', '1.00', '6.00', true], [$avoir->total_ht, $avoir->total_tva, $avoir->total_ttc, $avoir->tva_a_verifier])
4. $this->assertSame([['95.00', null, '19.00', '114.00']], $this->montantsDesLignes($reste))
5. $this->assertSame(['95.00', '19.00', false], [$reste->total_ht, $reste->total_tva, $reste->tva_a_verifier])
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_avoir_ne_rend_jamais_plus_que_la_tva_restante_du_taux`

- **Ligne** : 145
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->fail('Rendre 12,02 € de TVA quand il en reste 12,00 € est refusé.')
2. $this->assertSame(sprintf(EmettreAvoirFournisseurAction::REFUS_TVA_EN_TROP, '12,02 €', '20 %', '12,00 €', $factureAchat->numero, '0,01 €'), $refus->getMessage(),)
3. $this->assertSame(['60.00', '12.01', false], [$dernier->total_ht, $dernier->total_tva, $dernier->tva_a_verifier])
4. $this->assertSame(['100.00', '19.00', true], [$moins->total_ht, $moins->total_tva, $moins->tva_a_verifier])
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_tva_ecrite_pour_un_taux_sans_ligne_de_l_avoir_est_refusee`

- **Ligne** : 171
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertThrows(fn () => $this->retourner($factureAchat, [['quantite' => 1]], MontantsDuFournisseur::depuisLaSaisie(['taux' => [['taux_tva' => '5.5', 'montant_tva' => '0.22']]])), InvalidArgumentException::class, 'Aucune ligne de la facture n\'est à 5,5 % : sa TVA ne se saisit pas.',)
2. $this->assertSame(0, AvoirFournisseur::query()->count())
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_brouillon_garde_la_note_d_avoir_que_l_emission_retient`

- **Ligne** : 187
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerAvoirFournisseurAction::class)` ; `->handle(self::auteur(), $factureAchat, [ ['ligne_achat_id' => $factureAchat->lignes->sole()->id, 'quantite' => 2, 'montant_ht' => '40.01'], ], 'Prod…` ; `app(EmettreAvoirFournisseurAction::class)` ; `->handle(self::auteur(), $brouillon)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertSame([['40.01', '40.01', '8.01', '48.02']], $this->montantsDesLignes($brouillon))
2. $this->assertSame([['20.00', '40.01', '8.01', '8.00', '8.01', null]], $this->montantsDesTaux($brouillon))
3. $this->assertNotNull($avoir->numero)
4. $this->assertSame([['40.01', '40.01', '8.01', '48.02']], $this->montantsDesLignes($avoir))
5. $this->assertSame(['40.01', '8.01', '48.02'], [$avoir->total_ht, $avoir->total_tva, $avoir->total_ttc])
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_ce_qu_aucune_note_d_avoir_valable_ne_porte_est_refuse`

- **Ligne** : 208
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (9) :

~~~~~
1. $this->fail("Refus attendu : {$message}") ⟵ TvaDesAvoirsFournisseurTest::assertRefus()
2. $this->assertSame($message, $refus->getMessage()) ⟵ TvaDesAvoirsFournisseurTest::assertRefus()
3. $this->assertRefus(CalculateurLigne::REFUS_HT_NEGATIF, fn () => $this->retourner($factureAchat, [['quantite' => 2, 'montant_ht' => '-1.00']]))
4. $this->fail("Refus attendu : {$message}") ⟵ TvaDesAvoirsFournisseurTest::assertRefus()
5. $this->assertSame($message, $refus->getMessage()) ⟵ TvaDesAvoirsFournisseurTest::assertRefus()
6. $this->assertRefus('Le total TTC saisi (48,01 €) ne vaut pas le total HT plus la TVA de la facture (40,00 € + 8,00 € = 48,00 €) : vérifiez les montants saisis.', fn () => $this->retourner($factureAchat, [['quantite' => 2]], MontantsDuFournisseur::depuisLaSaisie(['total_ttc' => '48.01'])),)
7. $this->assertSame(0, AvoirFournisseur::query()->count())
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_lignes_rendues_d_un_meme_taux_s_additionnent_dans_le_taux_et_les_totaux`

- **Ligne** : 225
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Produit`, `Fournisseur` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ValiderFactureAchatAction::class)` ; `->handle(self::auteur(), app(CreerFactureAchatAction::class)->handle(self::auteur(), Fournisseur::factory()->create(), [ ['produit_id' => $cable->id,…` ; `app(CreerFactureAchatAction::class)` ; `->handle(self::auteur(), Fournisseur::factory()->create(), [ ['produit_id' => $cable->id, 'quantite' => 5, 'prix_unitaire_ht' => '20.00'], ['produit_…` ; `app(EnregistrerAvoirFournisseurAction::class)` ; `->handle(self::auteur(), $factureAchat, [ ['ligne_achat_id' => $ligneCable->id, 'quantite' => 2], ['ligne_achat_id' => $ligneChargeur->id, 'quantite'…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertSame([['40.00', null, '8.00', '48.00'], ['15.00', null, '3.00', '18.00']], $this->montantsDesLignes($avoir))
2. $this->assertSame([['20.00', '55.00', '11.00', '11.00', null, null]], $this->montantsDesTaux($avoir))
3. $this->assertSame(['55.00', '11.00', '66.00'], [$avoir->total_ht, $avoir->total_tva, $avoir->total_ttc])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_chiffrage_d_un_avoir_somme_chaque_taux_depuis_ses_lignes`

- **Ligne** : 253
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Produit`, `Fournisseur` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ValiderFactureAchatAction::class)` ; `->handle(self::auteur(), app(CreerFactureAchatAction::class)->handle(self::auteur(), Fournisseur::factory()->create(), [ ['produit_id' => $cable->id,…` ; `app(CreerFactureAchatAction::class)` ; `->handle(self::auteur(), Fournisseur::factory()->create(), [ ['produit_id' => $cable->id, 'quantite' => 5, 'prix_unitaire_ht' => '20.00'], ['produit_…` ; `app(ChiffrageDUnAvoirFournisseur::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertSame(['20.00' => ['montant_ht' => '55.00', 'montant_tva' => '11.00', 'montant_ttc' => '66.00', 'montant_tva_calcule' => '11.00']], $chiffre->parTaux)
2. $this->assertSame(['total_ht' => '55.00', 'total_tva' => '11.00', 'total_ttc' => '66.00'], $chiffre->totaux)
3. $this->assertSame(['20.00' => ['montant_ht' => '55.00', 'montant_tva' => '10.99', 'montant_ttc' => '65.99', 'montant_tva_calcule' => '11.00']], $ecrite->parTaux)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
