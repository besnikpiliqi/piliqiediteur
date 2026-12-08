# `tests/Feature/Filament/TvaDesAchatsResourceTest.php`

- **Sort du fichier** : adapter
- **Module** : 5 (9)
- **Objet** : Écrans des produits, des achats et du stock.
- **Tests** : 9 ; **assertions** (développées dans les aides) : 81 ; sorts : adapter 9

## `test_la_tva_du_fournisseur_se_saisit_par_taux_dans_la_tolerance`

- **Ligne** : 48
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : aides : `factureDeDeuxCoques()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `->set("data.taux.{$cle}.montant_tva", '4.01')` ; `->call('create')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TvaDesAchatsResourceTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertSee('TVA de la facture du fournisseur')
3. ->assertSee('Base HT 20,00 € · calcul depuis les lignes : 4,00 €. Laissez vide pour le garder.')
4. $this->assertSame(['taux_tva' => '20.00', 'montant_tva' => null], $page->get("data.taux.{$cle}"))
5. ->assertFormFieldIsHidden('confirmer_les_ecarts')
6. ->assertHasNoFormErrors()
7. $this->assertSame(['4.01', '24.01', false], [$factureAchat->total_tva, $factureAchat->total_ttc, $factureAchat->tva_a_verifier])
8. $this->assertSame('4.01', $factureAchat->taux()->sole()->montant_tva_saisi)
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_au_dela_de_la_tolerance_la_case_de_confirmation_est_exigee`

- **Ligne** : 73
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : aides : `factureDeDeuxCoques()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `->set("data.taux.{$cle}.montant_tva", '4.50')` ; `->call('create')` ; `->set('data.confirmer_les_ecarts', true)`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TvaDesAchatsResourceTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertSee('À 20 % : la TVA saisie (4,50 €) s&#039;écarte de 0,50 € de la base × taux (4,00 €).', false)
3. ->assertFormFieldIsVisible('confirmer_les_ecarts')
4. ->assertHasFormErrors(['confirmer_les_ecarts' => 'accepted'])
5. $this->assertSame(0, FactureAchat::query()->count())
6. ->assertHasNoFormErrors()
7. $this->assertSame(['4.50', true], [FactureAchat::query()->sole()->total_tva, FactureAchat::query()->sole()->tva_a_verifier])
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_marque_se_filtre_dans_la_liste_et_se_lit_sur_la_fiche`

- **Ligne** : 97
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : aides : `facture()` ; horloge : `$this->travelTo(self::aParis('2026-11-03 10:15:00'))` ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `Livewire::test(ListFacturesAchat::class)` ; `Livewire::test(ViewFactureAchat::class, ['record' => $marquee->getRouteKey()])` ; `Livewire::test(ViewFactureAchat::class, ['record' => $conforme->getRouteKey()])`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (14) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TvaDesAchatsResourceTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertCanSeeTableRecords([$marquee, $conforme])
3. ->assertTableColumnStateSet('tva_a_verifier', FactureAchatResource::TVA_A_VERIFIER, $marquee)
4. ->assertCanSeeTableRecords([$marquee])
5. ->assertCanNotSeeTableRecords([$conforme])
6. ->assertSee(FactureAchatResource::TVA_A_VERIFIER)
7. ->assertSee('TVA du fournisseur')
8. ->assertSee('4,50 €')
9. ->assertSee('Calcul depuis les lignes : 4,00 €')
10. ->assertSee('Confirmé par '.auth()->user()->name.' le 03/11/2026')
11. ->assertDontSee(FactureAchatResource::TVA_A_VERIFIER)
12. ->assertSee('Dans la tolérance')
13. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
14. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_pu_ht_d_achat_se_saisit_a_six_decimales_et_le_ht_de_la_ligne_se_recopie`

- **Ligne** : 128
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `Produit`, `Fournisseur` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `Livewire::test(CreateFactureAchat::class)` ; `->fillForm(['fournisseur_id' => Fournisseur::factory()->create()->id, 'date_facture' => '2026-01-15'])` ; `->callFormComponentAction('ajouterUnProduitAction', 'ajouterUnProduit', data: ['produit_id' => $vis->id, 'quantite' => 1, 'prix_unitaire_ht' => '0.12…` ; `->callFormComponentAction('ajouterUnProduitAction', 'ajouterUnProduit', data: ['produit_id' => $vis->id, 'quantite' => 1000, 'prix_unitaire_ht' => '0…` ; `->call('create')` ; `Livewire::test(ViewFactureAchat::class, ['record' => FactureAchat::query()->sole()->getRouteKey()])`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (11) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TvaDesAchatsResourceTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertHasFormComponentActionErrors(['prix_unitaire_ht' => SaisieDecimale::REFUS_PRIX_D_ACHAT_TROP_PRECIS])
3. ->assertHasNoFormComponentActionErrors()
4. ->assertSee('1000 x 0,1234 € HT = 123,40 € HT ; HT de la facture : 123,41 €')
5. ->assertHasNoFormErrors()
6. $this->assertSame(['0.1234', '123.41', '123.41'], [$ligne->prix_unitaire_ht, $ligne->montant_ht_saisi, $ligne->montant_ht])
7. ->assertSee('0,1234 €')
8. ->assertSee('HT de la facture du fournisseur ; calcul depuis le PU : 123,40 €')
9. $page->assertOk()
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_modification_rouvre_la_tva_saisie_sans_redemander_un_ecart_deja_confirme`

- **Ligne** : 160
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : aides : `facture()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `Livewire::test(EditFactureAchat::class, ['record' => $factureAchat->getRouteKey()])` ; `->call('save')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TvaDesAchatsResourceTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. $this->assertSame([['taux_tva' => '20.00', 'montant_tva' => '4.50']], array_values($page->get('data.taux')))
3. $this->assertNull($page->get('data.total_ttc_controle'))
4. $page->assertFormFieldIsHidden('confirmer_les_ecarts')
5. ->assertHasNoFormErrors()
6. $this->assertSame(['4.50', true], [$factureAchat->fresh()->total_tva, $factureAchat->fresh()->tva_a_verifier])
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_avoir_fournisseur_recopie_sa_note_d_avoir_et_confirme_ses_ecarts`

- **Ligne** : 183
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : aides : `facture()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `app(ValiderFactureAchatAction::class)` ; `->handle(self::auteur(), $this->facture(null))` ; `Livewire::test(ViewFactureAchat::class, ['record' => $factureAchat->getRouteKey()])` ; `->mountAction('creer_avoir_fournisseur')` ; `->set("mountedActionsData.0.lignes.{$ligne}.quantite", 1)` ; `->set("mountedActionsData.0.taux.{$taux}.montant_tva", '2.50')` ; `->callMountedAction()` ; `Livewire::test(ListAvoirsFournisseur::class)` ….
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (11) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TvaDesAchatsResourceTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. $this->assertSame([$taux], array_keys($page->get('mountedActionsData.0.taux')))
3. ->assertHasActionErrors(['confirmer_les_ecarts' => 'accepted'])
4. $this->assertSame(0, AvoirFournisseur::query()->count())
5. ->assertHasNoActionErrors()
6. $this->assertSame(['2.50', true], [$avoir->total_tva, $avoir->tva_a_verifier])
7. ->assertCanSeeTableRecords([$avoir])
8. ->assertSee(FactureAchatResource::TVA_A_VERIFIER)
9. ->assertSee('Calcul depuis les lignes : 2,00 €')
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_tva_proposee_par_la_fenetre_de_l_avoir_suit_le_ht_de_sa_note_d_avoir`

- **Ligne** : 221
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : aides : `facture()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `app(ValiderFactureAchatAction::class)` ; `->handle(self::auteur(), $this->facture(null))` ; `Livewire::test(ViewFactureAchat::class, ['record' => $factureAchat->getRouteKey()])` ; `->mountAction('creer_avoir_fournisseur')` ; `->set("mountedActionsData.0.lignes.{$ligne}.montant_ht", '2.00')` ; `->callMountedAction()`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TvaDesAchatsResourceTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertSee('Base HT 2,00 € · proposition de PILIQI : 0,40 €. Laissez vide pour la garder.')
3. ->assertSee('« Coque » : le HT saisi (2,00 €) s&#039;écarte de 18,00 € de la quantité × le PU HT, remise déduite (20,00 €).', false)
4. ->assertHasNoActionErrors()
5. $this->assertSame(['2.00', '0.40', '2.40', true], [$avoir->total_ht, $avoir->total_tva, $avoir->total_ttc, $avoir->tva_a_verifier])
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_montants_recopies_du_fournisseur_ne_sont_jamais_reecrits_pendant_la_frappe`

- **Ligne** : 249
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `Produit` ; aides : `factureDeDeuxCoques()`, `facture()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `Livewire::test(CreateFactureAchat::class)` ; `app(ValiderFactureAchatAction::class)` ; `->handle(self::auteur(), $this->facture(null))` ; `Livewire::test(ViewFactureAchat::class, ['record' => $factureAchat->getRouteKey()])` ; `->mountAction('creer_avoir_fournisseur')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TvaDesAchatsResourceTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. $this->assertMatchesRegularExpression($protege('data\.taux\.[^"]+\.montant_tva'), $facture)
3. $this->assertMatchesRegularExpression($protege('data\.total_ttc_controle'), $facture)
4. $this->assertMatchesRegularExpression($protege('mountedFormComponentActionsData\.0\.montant_ht'), $ligne)
5. $this->assertMatchesRegularExpression($protege('mountedActionsData\.0\.'.$champ), $fenetre)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_cout_d_un_inventaire_d_ouverture_refuse_une_septieme_decimale`

- **Ligne** : 275
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `Livewire::test(CreateInventaireOuverture::class)` ; `->fillForm(['lignes' => ['une' => ['produit' => ['nom' => 'Rondelle', 'prix_vente_ttc' => '0.50', 'taux_tva' => '20'], 'quantite' => 10, 'cout_unitai…` ; `->call('create')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TvaDesAchatsResourceTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertHasFormErrors(['lignes.une.cout_unitaire_ht' => SaisieDecimale::REFUS_PRIX_D_ACHAT_TROP_PRECIS])
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
