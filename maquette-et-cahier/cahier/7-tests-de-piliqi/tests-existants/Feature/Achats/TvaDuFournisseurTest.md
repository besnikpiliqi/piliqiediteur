# `tests/Feature/Achats/TvaDuFournisseurTest.php`

- **Sort du fichier** : adapter
- **Module** : 5 (13)
- **Objet** : Achats, avoirs des fournisseurs et stock.
- **Tests** : 13 ; **assertions** (développées dans les aides) : 123 ; sorts : adapter 13

## `test_sans_montant_ecrit_la_facture_garde_le_calcul_de_piliqi`

- **Ligne** : 58
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin` ; aides : `creer()`, `societe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->creer([ $this->ligne('COQUE-1', 1, '10.01'), $this->ligne('COQUE-2', 1, '10.01'), $this->ligne('COQUE-3', 1, '10.01'), ])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertSame([['10.01', null, '2.00'], ['10.01', null, '2.00'], ['10.01', null, '2.01']], $this->montantsDesLignes($factureAchat))
2. $this->assertSame([['20.00', '30.03', '6.01', '6.01', null, null]], $this->montantsDesTaux($factureAchat))
3. $this->assertSame(['30.03', '6.01', '36.04', false], [$factureAchat->total_ht, $factureAchat->total_tva, $factureAchat->total_ttc, $factureAchat->tva_a_verifier])
4. $this->assertSame([], $this->entreesDAudit($this->societe(), ActionAuditee::EcartsDuFournisseurConfirmes))
5. $this->assertSame([], $this->entreesDAudit($this->societe(), ActionAuditee::TvaAVerifierLevee))
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_pu_ht_a_six_decimales_se_garde_tel_quel_et_fait_le_cout_moyen`

- **Ligne** : 80
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Produit` ; aides : `creer()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->creer([ ['produit_id' => $vis->id, 'quantite' => 1000, 'prix_unitaire_ht' => '0.1234'], ['produit_id' => $ecrous->id, 'quantite' => 3, 'prix_u…` ; `app(ValiderFactureAchatAction::class)` ; `->handle(self::auteur(), $factureAchat)` ; `$this->creer([['produit_id' => $vis->id, 'quantite' => 1, 'prix_unitaire_ht' => '0.1234567']])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (9) :

~~~~~
1. $this->assertSame([['0.1234', '123.40', '24.68'], ['8.333333', '25.00', '5.00']], $factureAchat->lignes()->orderBy('ordre')->get()->map(fn (LigneAchat $ligne): array => [$ligne->prix_unitaire_ht, $ligne->montant_ht, $ligne->montant_tva])->all(),)
2. $this->assertSame([1000, '0.1234'], [$vis->fresh()->stock_quantite, $vis->fresh()->cmup_ht])
3. $this->assertSame([3, '8.3333'], [$ecrous->fresh()->stock_quantite, $ecrous->fresh()->cmup_ht])
4. $this->fail("Refus attendu : {$message}") ⟵ TvaDuFournisseurTest::assertRefus()
5. $this->assertSame($message, $refus->getMessage()) ⟵ TvaDuFournisseurTest::assertRefus()
6. $this->assertRefus(SaisieDecimale::REFUS_PRIX_D_ACHAT_TROP_PRECIS, fn () => $this->creer([['produit_id' => $vis->id, 'quantite' => 1, 'prix_unitaire_ht' => '0.1234567']]))
7. $this->assertSame(1, FactureAchat::query()->count())
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_ht_de_ligne_s_accepte_jusqu_a_deux_centimes_d_ecart`

- **Ligne** : 108
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin` ; aides : `creer()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->creer([[...$this->ligne('COQUE-16', 3, '10.01'), 'montant_ht' => '30.05']])` ; `$this->creer([[...$this->ligne('COQUE-16', 3, '10.01'), 'montant_ht' => '30.06']])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertSame([['30.05', '30.05', '6.01']], $this->montantsDesLignes($dansLaTolerance))
2. $this->assertSame([['20.00', '30.05', '6.01', '6.01', null, null]], $this->montantsDesTaux($dansLaTolerance))
3. $this->assertFalse($dansLaTolerance->tva_a_verifier)
4. $this->fail('Un HT écrit à 0,03 € de la proposition demande une confirmation.')
5. $this->assertSame('« Coque COQUE-16 » : le HT saisi (30,06 €) s\'écarte de 0,03 € de la quantité × le PU HT, remise déduite (30,03 €). Vérifiez la facture. '.ConfirmationDesEcartsRequiseException::CONSIGNE, $refus->getMessage(),)
6. $this->assertSame(1, FactureAchat::query()->count(), 'Sans la confirmation, rien ne s\'enregistre.')
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_tva_s_accepte_jusqu_a_un_centime_par_ligne_du_taux`

- **Ligne** : 135
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin` ; aides : `creer()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->creer($lignes, $this->tva(['20' => '4.02']))` ; `$this->creer($lignes, $this->tva(['20' => '4.03']))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (9) :

~~~~~
1. $this->assertSame([['10.00', null, '2.01'], ['10.00', null, '2.01']], $this->montantsDesLignes($dansLaTolerance))
2. $this->assertSame([['20.00', '20.00', '4.02', '4.00', '4.02', null]], $this->montantsDesTaux($dansLaTolerance))
3. $this->assertSame(['20.00', '4.02', '24.02', false], [$dansLaTolerance->total_ht, $dansLaTolerance->total_tva, $dansLaTolerance->total_ttc, $dansLaTolerance->tva_a_verifier])
4. $this->fail('Une TVA à 3 centimes du calcul, pour 2 lignes, demande une confirmation.')
5. $this->assertSame('À 20 % : la TVA saisie (4,03 €) s\'écarte de 0,03 € de la base × taux (4,00 €). Vérifiez la facture. Si sa TVA est fausse, demandez une facture rectificative au fournisseur : une TVA facturée à tort n\'est pas déductible. '.ConfirmationDesEcartsRequiseException::CONSIGNE, $refus->getMessage(),)
6. $this->assertSame([['taux' => 2000, 'base' => 2000, 'tva_saisie' => 403, 'tva_calculee' => 400, 'ecart' => 3, 'lignes' => []]], array_map(fn (EcartsDUnTaux $ecart): array => $ecart->enTableau(), $refus->ecarts))
7. $this->assertSame(1, FactureAchat::query()->count())
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_ecart_confirme_s_enregistre_marque_la_facture_et_s_inscrit_au_journal_d_audit`

- **Ligne** : 165
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin` ; aides : `creer()`, `societe()` ; horloge : `$this->travelTo(self::aParis('2026-11-03 10:15:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->creer( [$this->ligne('COQUE-1', 1, '10.00'), [...$this->ligne('COQUE-2', 1, '10.00'), 'montant_ht' => '10.05']], $this->tva(['20' => '4.03'], …`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (10) :

~~~~~
1. $this->assertSame([['10.00', null, '2.01'], ['10.05', '10.05', '2.02']], $this->montantsDesLignes($factureAchat))
2. $this->assertSame([['20.00', '20.05', '4.03', '4.01', '4.03', (int) self::auteur()->id]], $this->montantsDesTaux($factureAchat))
3. $this->assertTrue($factureAchat->tva_a_verifier)
4. $this->assertSame([self::auteur()->name, self::aParis('2026-11-03 10:15:00')->getTimestamp()], [$taux->ecart_confirme_par_nom, $taux->ecart_confirme_le->getTimestamp()])
5. $this->assertCount(1, $confirmations)
6. $this->assertSame(['document' => $document, 'ecarts' => [['base' => 2005, 'ecart' => 2, 'lignes' => [['ecart' => 5, 'ht_calcule' => 1000, 'ht_saisi' => 1005, 'reference' => 'COQUE-2']], 'taux' => 2000, 'tva_calculee' => 401, 'tva_saisie' => 403,]],], $confirmations[0]->nouvelles_valeurs)
7. $this->assertSame([(int) self::auteur()->id, $factureAchat->getMorphClass(), (int) $factureAchat->id], [(int) $confirmations[0]->auteur_id, $confirmations[0]->cible_type, (int) $confirmations[0]->cible_id])
8. $this->assertSame([['document' => $document]], array_map(fn ($entree): array => $entree->nouvelles_valeurs, $marques))
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_meme_ecart_ne_se_reconfirme_pas_et_la_marque_se_leve_dans_la_tolerance`

- **Ligne** : 208
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin` ; aides : `creer()`, `societe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->creer($lignes, $this->tva(['20' => '4.10'], confirmation: true))` ; `$this->modifier($factureAchat, $lignes, $this->tva(['20' => '4.10']))` ; `$this->modifier($factureAchat, $lignes, $this->tva(['20' => '4.20']))` ; `$this->modifier($factureAchat, $lignes, $this->tva(['20' => '4.20'], confirmation: true))` ; `$this->modifier($factureAchat, $lignes, $this->tva(['20' => '4.01']))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (14) :

~~~~~
1. $this->assertTrue($factureAchat->tva_a_verifier)
2. $this->assertNotNull($factureAchat->taux()->sole()->ecart_confirme_empreinte)
3. $this->assertCount(1, $this->entreesDAudit($this->societe(), ActionAuditee::EcartsDuFournisseurConfirmes))
4. $this->fail('Une confirmation était attendue.') ⟵ TvaDuFournisseurTest::assertRefusDeConfirmation()
5. $this->assertNotSame([], $refus->ecarts) ⟵ TvaDuFournisseurTest::assertRefusDeConfirmation()
6. $this->assertRefusDeConfirmation(fn () => $this->modifier($factureAchat, $lignes, $this->tva(['20' => '4.20'])))
7. $this->assertCount(2, $this->entreesDAudit($this->societe(), ActionAuditee::EcartsDuFournisseurConfirmes))
8. $this->assertFalse($corrigee->tva_a_verifier)
9. $this->assertSame([['20.00', '20.00', '4.01', '4.00', '4.01', null]], $this->montantsDesTaux($corrigee))
10. $this->assertNull($corrigee->taux()->sole()->ecart_confirme_empreinte)
11. $this->assertCount(1, $this->entreesDAudit($this->societe(), ActionAuditee::TvaAVerifierPosee))
12. $this->assertCount(1, $this->entreesDAudit($this->societe(), ActionAuditee::TvaAVerifierLevee))
13. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
14. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_tva_retenue_se_repartit_sans_ligne_negative_ni_au_dela_de_son_ht`

- **Ligne** : 237
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin` ; aides : `creer()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->creer($lignes, $this->tva(['20' => '29.00'], confirmation: true))` ; `$this->creer($lignes, $this->tva(['20' => '150.01'], confirmation: true))` ; `$this->creer($lignes, $this->tva(['20' => '0.00'], confirmation: true))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertSame([['100.00', null, '19.33'], ['0.01', null, '0.00'], ['50.00', null, '9.67']], $this->montantsDesLignes($moins))
2. $this->assertSame('29.00', $moins->total_tva)
3. $this->assertSame([['100.00', null, '100.00'], ['0.01', null, '0.01'], ['50.00', null, '50.00']], $this->montantsDesLignes($egaleALaBase))
4. $this->assertSame([['100.00', null, '0.00'], ['0.01', null, '0.00'], ['50.00', null, '0.00']], $this->montantsDesLignes($nulle))
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_montants_qu_aucune_facture_valable_ne_porte_sont_refuses`

- **Ligne** : 259
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin` ; aides : `creer()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->creer($vingt, $this->tva(['20' => '-0.01']))` ; `$this->creer($zero, $this->tva(['0' => '0.50']))` ; `$this->creer($vingt, $this->tva(['20' => '10.01'], confirmation: true))` ; `$this->creer($vingt, $this->tva(['5.5' => '0.55']))` ; `$this->creer($vingt, $this->tva(['20' => '2.005']))` ; `$this->creer([[...$this->ligne('A', 1, '10.00'), 'montant_ht' => '10.001']])` ; `$this->creer($vingt, MontantsDuFournisseur::depuisLaSaisie(['total_ttc' => '12.01']))` ; `$this->creer($vingt, MontantsDuFournisseur::depuisLaSaisie(['taux' => [['taux_tva' => '20', 'base_ht' => '10.01', 'montant_tva' => '2.00']]]), ['sour…` ….
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (31) :

~~~~~
1. $this->fail("Refus attendu : {$message}") ⟵ TvaDuFournisseurTest::assertRefus()
2. $this->assertSame($message, $refus->getMessage()) ⟵ TvaDuFournisseurTest::assertRefus()
3. $this->assertRefus('La TVA à 20 % ne peut pas être négative.', fn () => $this->creer($vingt, $this->tva(['20' => '-0.01'])))
4. $this->fail("Refus attendu : {$message}") ⟵ TvaDuFournisseurTest::assertRefus()
5. $this->assertSame($message, $refus->getMessage()) ⟵ TvaDuFournisseurTest::assertRefus()
6. $this->assertRefus('Une ligne à 0 % n\'a pas de TVA : la TVA à 0 % vaut 0,00 €.', fn () => $this->creer($zero, $this->tva(['0' => '0.50'])))
7. $this->fail("Refus attendu : {$message}") ⟵ TvaDuFournisseurTest::assertRefus()
8. $this->assertSame($message, $refus->getMessage()) ⟵ TvaDuFournisseurTest::assertRefus()
9. $this->assertRefus('La TVA à 20 % (10,01 €) ne peut pas dépasser sa base (10,00 €).', fn () => $this->creer($vingt, $this->tva(['20' => '10.01'], confirmation: true)))
10. $this->fail("Refus attendu : {$message}") ⟵ TvaDuFournisseurTest::assertRefus()
11. $this->assertSame($message, $refus->getMessage()) ⟵ TvaDuFournisseurTest::assertRefus()
12. $this->assertRefus('Aucune ligne de la facture n\'est à 5,5 % : sa TVA ne se saisit pas.', fn () => $this->creer($vingt, $this->tva(['5.5' => '0.55'])))
13. $this->fail("Refus attendu : {$message}") ⟵ TvaDuFournisseurTest::assertRefus()
14. $this->assertSame($message, $refus->getMessage()) ⟵ TvaDuFournisseurTest::assertRefus()
15. $this->assertRefus(SaisieDecimale::REFUS_MONTANT_TROP_PRECIS, fn () => $this->creer($vingt, $this->tva(['20' => '2.005'])))
16. $this->fail("Refus attendu : {$message}") ⟵ TvaDuFournisseurTest::assertRefus()
17. $this->assertSame($message, $refus->getMessage()) ⟵ TvaDuFournisseurTest::assertRefus()
18. $this->assertRefus(SaisieDecimale::REFUS_MONTANT_TROP_PRECIS, fn () => $this->creer([[...$this->ligne('A', 1, '10.00'), 'montant_ht' => '10.001']]))
19. $this->fail("Refus attendu : {$message}") ⟵ TvaDuFournisseurTest::assertRefus()
20. $this->assertSame($message, $refus->getMessage()) ⟵ TvaDuFournisseurTest::assertRefus()
21. $this->assertRefus('Le total TTC saisi (12,01 €) ne vaut pas le total HT plus la TVA de la facture (10,00 € + 2,00 € = 12,00 €) : vérifiez les montants saisis.', fn () => $this->creer($vingt, MontantsDuFournisseur::depuisLaSaisie(['total_ttc' => '12.01'])),)
22. $this->fail("Refus attendu : {$message}") ⟵ TvaDuFournisseurTest::assertRefus()
23. $this->assertSame($message, $refus->getMessage()) ⟵ TvaDuFournisseurTest::assertRefus()
24. $this->assertRefus('La base à 20 % écrite sur la facture (10,01 €) n\'est pas la somme des HT de ses lignes (10,00 €) : saisissez le HT de chaque ligne tel que la facture l\'écrit.', fn () => $this->creer($vingt, MontantsDuFournisseur::depuisLaSaisie(['taux' => [['taux_tva' => '20', 'base_ht' => '10.01', 'montant_tva' => '2.00']]]), ['source' => SourceFactureAchat::Api]),)
25. $this->fail("Refus attendu : {$message}") ⟵ TvaDuFournisseurTest::assertRefus()
26. $this->assertSame($message, $refus->getMessage()) ⟵ TvaDuFournisseurTest::assertRefus()
27. $this->assertRefus('La base à 5,5 % écrite sur la facture (3,00 €) n\'est pas la somme des HT de ses lignes (0,00 €) : saisissez le HT de chaque ligne tel que la facture l\'écrit.', fn () => $this->creer($vingt, MontantsDuFournisseur::depuisLaSaisie(['taux' => [['taux_tva' => '5.5', 'base_ht' => '3.00']]]), ['source' => SourceFactureAchat::Api]),)
28. $this->assertSame(0, FactureAchat::query()->count())
29. $this->assertSame(0, TauxFactureAchat::query()->count())
30. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
31. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_api_recopie_les_montants_du_fournisseur_et_recoit_une_erreur_422_sans_confirmation`

- **Ligne** : 293
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin` ; aides : `creer()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->creer($lignes, MontantsDuFournisseur::depuisLaSaisie([ 'taux' => [['taux_tva' => '20.00', 'base_ht' => '30.03', 'montant_tva' => '6.01']], 'to…` ; `$this->creer($lignes, MontantsDuFournisseur::depuisLaSaisie($ecrite), ['source' => SourceFactureAchat::Api])` ; `$this->creer($lignes, MontantsDuFournisseur::depuisLaSaisie([...$ecrite, 'confirmation' => true]), ['source' => SourceFactureAchat::Api])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertSame([['20.00', '30.03', '6.01', '6.01', '6.01', null]], $this->montantsDesTaux($recue))
2. $this->fail('Une TVA reçue au-delà de la tolérance demande une confirmation.')
3. $this->assertSame(422, $reponse?->getStatusCode())
4. $this->assertSame(['message' => $refus->getMessage(), 'ecarts' => [['taux' => 2000, 'base' => 3003, 'tva_saisie' => 650, 'tva_calculee' => 601, 'ecart' => 49, 'lignes' => []]],], $reponse->getData(true))
5. $this->assertNull($refus->render(Request::create('/app')), 'Hors de l\'API, l\'écran dit le refus.')
6. $this->assertSame(['6.50', '36.53', true], [$confirmee->total_tva, $confirmee->total_ttc, $confirmee->tva_a_verifier])
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_validation_d_une_facture_d_achat_s_inscrit_au_journal_d_audit`

- **Ligne** : 327
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin` ; aides : `creer()`, `societe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ValiderFactureAchatAction::class)` ; `->handle(self::auteur(), $this->creer( [$this->ligne('COQUE-16', 3, '10.01')], attributs: ['numero_fournisseur' => 'F-2026-118', 'notes' => 'Livraiso…` ; `$this->creer( [$this->ligne('COQUE-16', 3, '10.01')], attributs: ['numero_fournisseur' => 'F-2026-118', 'notes' => 'Livraison partielle'], )`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertCount(1, $entrees)
2. $this->assertSame([null, ['facture_achat' => $factureAchat->numero, 'lignes' => [self::ligneAuditee('30.03', null, '6.01')], 'numero_fournisseur' => 'F-2026-118', 'taux' => [['base_ht' => '30.03', 'montant_tva' => '6.01', 'montant_tva_calcule' => '6.01', 'montant_tva_saisi' => null, 'taux_tva' => '20.00']], 'total_ht' => '30.03', 'total_ttc' => '36.04', 'total_tva' => '6.01', 'tva_a_verifier' => false,]], [$entrees[0]->anciennes_valeurs, $entrees[0]->nouvelles_valeurs])
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_correction_d_une_facture_d_achat_validee_s_inscrit_avec_ses_anciennes_et_nouvelles_valeurs`

- **Ligne** : 354
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin` ; aides : `creer()`, `societe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ValiderFactureAchatAction::class)` ; `->handle(self::auteur(), $this->creer($lignes))` ; `$this->creer($lignes)` ; `$this->modifier($factureAchat, [[...$lignes[0], 'montant_ht' => '30.04']], $this->tva(['20' => '6.01']))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertCount(1, $entrees)
2. $this->assertSame(['lignes' => [self::ligneAuditee('30.03', null, '6.01')], 'taux' => [['base_ht' => '30.03', 'montant_tva' => '6.01', 'montant_tva_calcule' => '6.01', 'montant_tva_saisi' => null, 'taux_tva' => '20.00']], 'total_ht' => '30.03', 'total_ttc' => '36.04',], $entrees[0]->anciennes_valeurs)
3. $this->assertSame(['lignes' => [self::ligneAuditee('30.04', '30.04', '6.01')], 'taux' => [['base_ht' => '30.04', 'montant_tva' => '6.01', 'montant_tva_calcule' => '6.01', 'montant_tva_saisi' => '6.01', 'taux_tva' => '20.00']], 'total_ht' => '30.04', 'total_ttc' => '36.05',], $entrees[0]->nouvelles_valeurs)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_cout_d_un_inventaire_d_ouverture_se_garde_a_six_decimales`

- **Ligne** : 384
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ValiderInventaireOuvertureAction::class)` ; `->handle(self::auteur(), app(CreerInventaireOuvertureAction::class)->handle(self::auteur(), [$ligne]))` ; `app(CreerInventaireOuvertureAction::class)` ; `->handle(self::auteur(), [$ligne])` ; `->handle(self::auteur(), [[...$ligne, 'cout_unitaire_ht' => '0.1234567']])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertSame(['0.123456', '1.23'], [$inventaire->lignes->sole()->cout_unitaire_ht, $inventaire->valeur_ht])
2. $this->assertSame('0.1235', Produit::query()->where('reference', 'RONDELLE')->sole()->cmup_ht)
3. $this->fail("Refus attendu : {$message}") ⟵ TvaDuFournisseurTest::assertRefus()
4. $this->assertSame($message, $refus->getMessage()) ⟵ TvaDuFournisseurTest::assertRefus()
5. $this->assertRefus(SaisieDecimale::REFUS_PRIX_D_ACHAT_TROP_PRECIS, fn () => app(CreerInventaireOuvertureAction::class)->handle(self::auteur(), [[...$ligne, 'cout_unitaire_ht' => '0.1234567']]))
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_chaque_taux_garde_sa_tva_dans_son_ordre_et_le_taux_disparu_s_efface`

- **Ligne** : 407
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Produit` ; aides : `creer()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->creer([$coque, $livre], $this->tva(['20' => '2.10', '5.5' => '0.65'], confirmation: true))` ; `$this->modifier($factureAchat, [$coque], $this->tva([]))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertSame([['20.00', '10.00', '2.10', '2.00', '2.10', $auteur], ['5.50', '10.00', '0.65', '0.55', '0.65', $auteur]], $this->montantsDesTaux($factureAchat))
2. $this->assertSame([0, 1], $factureAchat->taux()->orderBy('ordre')->pluck('ordre')->all())
3. $this->assertSame([['20.00', '10.00', '2.00', '2.00', null, null]], $this->montantsDesTaux($corrigee))
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
