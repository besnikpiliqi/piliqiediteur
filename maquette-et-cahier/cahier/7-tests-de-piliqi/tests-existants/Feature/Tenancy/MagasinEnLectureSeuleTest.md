# `tests/Feature/Tenancy/MagasinEnLectureSeuleTest.php`

- **Sort du fichier** : adapter
- **Module** : 1 (22)
- **Objet** : Sociétés, établissements, panneaux et isolation.
- **Tests** : 22 ; **assertions** (développées dans les aides) : 148 ; sorts : adapter 22

## `test_le_magasin_reste_consultable_et_l_annonce`

- **Ligne** : 111
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/ModifierUnEtablissementTest` · `test_etablissement_ferme_en_lecture_seule`
- **Données de départ** : préparation : DataProvider ; aides : `ouvrirLeMagasin()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->vendreUnTicket()` ; `$this->passerEn($magasin, $situation)` ; `$this->get(FactureResource::getUrl('index'))` ; `$this->get(FactureResource::getUrl('view', ['record' => $ticket]))` ; `$this->get(ProduitResource::getUrl('index'))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A10 : le texte vérifié devient le message du catalogue de la maquette, celui de l'entrée du cahier (`messages-fr.json`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ MagasinEnLectureSeuleTest::ouvrirLeMagasin() → TestCase::ouvrirUneSociete()
2. $this->assertSame($magasin, app(TenantContext::class)->magasin()) ⟵ MagasinEnLectureSeuleTest::passerEn()
3. ->assertSee($ticket->numero)
4. ->assertSee("{$motif} : consultation et téléchargements seulement.")
5. ->assertSee('Les clôtures de caisse et les déclarations continuent.')
6. ->assertSee($ticket->numero)
7. ->assertSee('Coque rouge')
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_magasin_actif_n_annonce_aucune_lecture_seule`

- **Ligne** : 125
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/ModifierUnEtablissementTest` · `test_etablissement_ferme_en_lecture_seule`
- **Données de départ** : aides : `ouvrirLeMagasin()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->get(FactureResource::getUrl('index'))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A10 : le texte vérifié devient le message du catalogue de la maquette, celui de l'entrée du cahier (`messages-fr.json`).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ MagasinEnLectureSeuleTest::ouvrirLeMagasin() → TestCase::ouvrirUneSociete()
2. ->assertDontSee('consultation et téléchargements seulement')
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_aucune_saisie_n_est_possible`

- **Ligne** : 133
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/ModifierUnEtablissementTest` · `test_champ_inconnu_saisie_forgee`
- **Données de départ** : préparation : DataProvider ; fabriques : `Produit` ; aides : `ouvrirLeMagasin()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->passerEn($magasin, $situation)` ; `$this->get(Caisse::getUrl())` ; `$this->get(FactureResource::getUrl('create'))` ; `$this->get(ProduitResource::getUrl('edit', ['record' => $produit]))` ; `$this->get(ParametresFactures::getUrl())`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ MagasinEnLectureSeuleTest::ouvrirLeMagasin() → TestCase::ouvrirUneSociete()
2. $this->assertSame($magasin, app(TenantContext::class)->magasin()) ⟵ MagasinEnLectureSeuleTest::passerEn()
3. ->assertForbidden()
4. ->assertForbidden()
5. ->assertForbidden()
6. ->assertForbidden()
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_pdf_d_une_vente_emise_se_telecharge_mais_ne_s_envoie_plus`

- **Ligne** : 146
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/SocieteQuiNEstPlusActiveTest` · `test_rien_ne_se_cree_ni_ne_se_rouvre`
- **Entrée à créer** : `tests/Feature/Tenancy/EtablissementEnLectureSeuleTest` · `test_le_pdf_d_une_vente_emise_se_telecharge_mais_ne_s_envoie_plus` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : préparation : DataProvider ; aides : `ouvrirLeMagasin()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->vendreUnTicket()` ; `$this->passerEn($magasin, $situation)` ; `Livewire::test(ViewFacture::class, ['record' => $ticket->getRouteKey()])` ; `->callAction('telecharger_pdf')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ MagasinEnLectureSeuleTest::ouvrirLeMagasin() → TestCase::ouvrirUneSociete()
2. $this->assertSame($magasin, app(TenantContext::class)->magasin()) ⟵ MagasinEnLectureSeuleTest::passerEn()
3. ->assertActionHidden('envoyer_par_email')
4. ->assertFileDownloaded("ticket-{$ticket->numero}.pdf")
5. $this->assertStringStartsWith('%PDF', base64_decode($telechargement->effects['download']['content']))
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_journee_se_cloture_toujours_a_la_main`

- **Ligne** : 161
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/ModifierUnEtablissementTest` · `test_champ_inconnu_saisie_forgee`
- **Entrée à créer** : `tests/Feature/Tenancy/EtablissementEnLectureSeuleTest` · `test_la_journee_se_cloture_toujours_a_la_main` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : préparation : DataProvider ; aides : `ouvrirLeMagasin()` ; horloge : `$this->travelTo(self::aParis('2026-10-05 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->vendreUnTicket()` ; `app(FermerSaCaisseAction::class)` ; `->handle(self::auteur(), self::auteur())` ; `$this->passerEn($magasin, $situation)` ; `Livewire::test(ListClotureCaisses::class)` ; `->callAction('cloturer')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ MagasinEnLectureSeuleTest::ouvrirLeMagasin() → TestCase::ouvrirUneSociete()
2. $this->assertSame($magasin, app(TenantContext::class)->magasin()) ⟵ MagasinEnLectureSeuleTest::passerEn()
3. $this->assertSame(['2026-10-05', 1, '12.00'], [$cloture->date_cloture, $cloture->nombre_ventes, $cloture->total_ttc])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_vendeur_ferme_toujours_sa_caisse`

- **Ligne** : 181
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/ModifierUnEtablissementTest` · `test_etablissement_ferme_en_lecture_seule`
- **Données de départ** : préparation : DataProvider ; aides : `ouvrirLeMagasin()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($vendeur)`.
- **Geste** : `$this->vendreUnTicket()` ; `$this->passerEn($magasin, $situation)` ; `Livewire::test(ListClotureCaissePersonnelles::class)` ; `->callAction('fermer_ma_caisse')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ MagasinEnLectureSeuleTest::ouvrirLeMagasin() → TestCase::ouvrirUneSociete()
2. $this->assertSame($magasin, app(TenantContext::class)->magasin()) ⟵ MagasinEnLectureSeuleTest::passerEn()
3. $this->assertSame([$vendeur->id, 1, '12.00'], [$releve->vendeur_id, $releve->nombre_ventes, $releve->total_ttc])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_vente_ne_s_emet_plus`

- **Ligne** : 196
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/FermerUnEtablissementTest` · `test_proprietaire_ferme_temporairement_ou_pour_cessation`
- **Entrée à créer** : `tests/Feature/Tenancy/EtablissementEnLectureSeuleTest` · `test_une_vente_ne_s_emet_plus` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : préparation : DataProvider ; fabriques : `Client` ; aides : `ouvrirLeMagasin()`, `produit()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerFactureAction::class)` ; `->handle(self::auteur(), Client::factory()->create(), [['produit_id' => $this->produit()->id, 'quantite' => 1]])` ; `$this->passerEn($magasin, $situation)` ; `app(EmettreFactureAction::class)` ; `->handle(self::auteur(), $brouillon)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ MagasinEnLectureSeuleTest::ouvrirLeMagasin() → TestCase::ouvrirUneSociete()
2. $this->assertSame($magasin, app(TenantContext::class)->magasin()) ⟵ MagasinEnLectureSeuleTest::passerEn()
3. $this->assertThrows(fn () => app(EmettreFactureAction::class)->handle(self::auteur(), $brouillon), LogicException::class, $this->refus($motif))
4. $this->assertSame([StatutFacture::Brouillon, null], [$brouillon->statut, $brouillon->numero])
5. $this->assertSame(0, EnregistrementFiscal::query()->where('chaine', ChaineFiscale::Vente)->count())
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_brouillon_ne_s_emet_ni_ne_s_encaisse_plus`

- **Ligne** : 215
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/FermerUnEtablissementTest` · `test_proprietaire_ferme_temporairement_ou_pour_cessation`
- **Entrée à créer** : `tests/Feature/Tenancy/EtablissementEnLectureSeuleTest` · `test_un_brouillon_ne_s_emet_ni_ne_s_encaisse_plus` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : préparation : DataProvider ; fabriques : `Client` ; aides : `ouvrirLeMagasin()`, `produit()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerFactureAction::class)` ; `->handle(self::auteur(), Client::factory()->create(), [['produit_id' => $this->produit()->id, 'quantite' => 1]])` ; `$this->passerEn($magasin, $situation)` ; `app(EmettreFactureAction::class)` ; `->handle(self::auteur(), $brouillon, ReglementComptant::horsDeLaCaisse([new PartDeReglement(ModePaiement::CarteBancaire, 1200)]))` ; `Livewire::test(ViewFacture::class, ['record' => $brouillon->getRouteKey()])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ MagasinEnLectureSeuleTest::ouvrirLeMagasin() → TestCase::ouvrirUneSociete()
2. $this->assertSame($magasin, app(TenantContext::class)->magasin()) ⟵ MagasinEnLectureSeuleTest::passerEn()
3. $this->assertThrows(fn () => app(EmettreFactureAction::class)->handle(self::auteur(), $brouillon, ReglementComptant::horsDeLaCaisse([new PartDeReglement(ModePaiement::CarteBancaire, 1200)])), LogicException::class, $this->refus($motif))
4. $this->assertSame([StatutFacture::Brouillon, null, 0], [$brouillon->fresh()->statut, $brouillon->fresh()->numero, Paiement::query()->count()])
5. ->assertActionHidden('emettre')
6. ->assertActionHidden('emettre_et_encaisser')
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_paiement_ne_s_encaisse_plus`

- **Ligne** : 230
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/ModifierUnEtablissementTest` · `test_delai_de_paiement_aux_bornes`
- **Données de départ** : préparation : DataProvider ; aides : `ouvrirLeMagasin()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->vendreUnTicket()` ; `$this->passerEn($magasin, $situation)` ; `app(EnregistrerPaiementAction::class)` ; `->handle(self::auteur(), $ticket->client, [ 'mode_paiement' => ModePaiement::Especes->value, 'montant' => 12, 'recu_le' => Calendrier::deParis()->auj…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ MagasinEnLectureSeuleTest::ouvrirLeMagasin() → TestCase::ouvrirUneSociete()
2. $this->assertSame($magasin, app(TenantContext::class)->magasin()) ⟵ MagasinEnLectureSeuleTest::passerEn()
3. $this->assertThrows(fn () => app(EnregistrerPaiementAction::class)->handle(self::auteur(), $ticket->client, ['mode_paiement' => ModePaiement::Especes->value, 'montant' => 12, 'recu_le' => Calendrier::deParis()->aujourdhui(),], [['facture_id' => $ticket->id, 'montant' => 12]]), LogicException::class, $this->refus($motif))
4. $this->assertSame(0, Paiement::query()->count())
5. $this->assertSame(StatutFacture::Emise, $ticket->fresh()->statut)
6. $this->assertSame(0, EnregistrementFiscal::query()->where('chaine', ChaineFiscale::Encaissement)->count())
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_avoir_ne_s_emet_plus`

- **Ligne** : 248
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/FermerUnEtablissementTest` · `test_proprietaire_ferme_temporairement_ou_pour_cessation`
- **Entrée à créer** : `tests/Feature/Tenancy/EtablissementEnLectureSeuleTest` · `test_un_avoir_ne_s_emet_plus` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : préparation : DataProvider ; aides : `ouvrirLeMagasin()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->vendreUnTicket()` ; `app(CreerAvoirAction::class)` ; `->handle(self::auteur(), $ticket->client, [['ligne_facture_id' => $ticket->lignes->sole()->id, 'quantite' => 1]])` ; `$this->passerEn($magasin, $situation)` ; `app(EmettreAvoirAction::class)` ; `->handle(self::auteur(), $avoir)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ MagasinEnLectureSeuleTest::ouvrirLeMagasin() → TestCase::ouvrirUneSociete()
2. $this->assertSame($magasin, app(TenantContext::class)->magasin()) ⟵ MagasinEnLectureSeuleTest::passerEn()
3. $this->assertThrows(fn () => app(EmettreAvoirAction::class)->handle(self::auteur(), $avoir), LogicException::class, $this->refus($motif))
4. $this->assertSame([StatutAvoir::Brouillon, null], [$avoir->statut, $avoir->numero])
5. $this->assertSame(1, EnregistrementFiscal::query()->where('chaine', ChaineFiscale::Vente)->count())
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_facture_d_achat_ne_se_valide_plus`

- **Ligne** : 263
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/FermerUnEtablissementTest` · `test_proprietaire_ferme_temporairement_ou_pour_cessation`
- **Entrée à créer** : `tests/Feature/Tenancy/EtablissementEnLectureSeuleTest` · `test_une_facture_d_achat_ne_se_valide_plus` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : préparation : DataProvider ; fabriques : `Produit`, `Fournisseur` ; aides : `ouvrirLeMagasin()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerFactureAchatAction::class)` ; `->handle(self::auteur(), Fournisseur::factory()->create(), [ ['produit_id' => $produit->id, 'quantite' => 3, 'prix_unitaire_ht' => 20], ], ['date_fac…` ; `$this->passerEn($magasin, $situation)` ; `app(ValiderFactureAchatAction::class)` ; `->handle(self::auteur(), $factureAchat)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ MagasinEnLectureSeuleTest::ouvrirLeMagasin() → TestCase::ouvrirUneSociete()
2. $this->assertSame($magasin, app(TenantContext::class)->magasin()) ⟵ MagasinEnLectureSeuleTest::passerEn()
3. $this->assertThrows(fn () => app(ValiderFactureAchatAction::class)->handle(self::auteur(), $factureAchat), LogicException::class, $this->refus($motif))
4. $this->assertSame([StatutFactureAchat::Brouillon, null], [$factureAchat->statut, $factureAchat->numero])
5. $this->assertSame(0, $produit->fresh()->stock_quantite)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_avoir_fournisseur_ne_s_emet_plus`

- **Ligne** : 280
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/FermerUnEtablissementTest` · `test_proprietaire_ferme_temporairement_ou_pour_cessation`
- **Entrée à créer** : `tests/Feature/Tenancy/EtablissementEnLectureSeuleTest` · `test_un_avoir_fournisseur_ne_s_emet_plus` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : préparation : DataProvider ; fabriques : `Produit`, `Fournisseur` ; aides : `ouvrirLeMagasin()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ValiderFactureAchatAction::class)` ; `->handle(self::auteur(), app(CreerFactureAchatAction::class)->handle(self::auteur(), Fournisseur::factory()->create(), [ ['produit_id' => $produit->i…` ; `app(CreerFactureAchatAction::class)` ; `->handle(self::auteur(), Fournisseur::factory()->create(), [ ['produit_id' => $produit->id, 'quantite' => 3, 'prix_unitaire_ht' => 20], ], ['date_fac…` ; `app(CreerAvoirFournisseurAction::class)` ; `->handle(self::auteur(), $factureAchat, [['ligne_achat_id' => $factureAchat->lignes->sole()->id, 'quantite' => 1]])` ; `$this->passerEn($magasin, $situation)` ; `app(EmettreAvoirFournisseurAction::class)` ….
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ MagasinEnLectureSeuleTest::ouvrirLeMagasin() → TestCase::ouvrirUneSociete()
2. $this->assertSame($magasin, app(TenantContext::class)->magasin()) ⟵ MagasinEnLectureSeuleTest::passerEn()
3. $this->assertThrows(fn () => app(EmettreAvoirFournisseurAction::class)->handle(self::auteur(), $avoir), LogicException::class, $this->refus($motif))
4. $this->assertSame([StatutAvoirFournisseur::Brouillon, null], [$avoir->statut, $avoir->numero])
5. $this->assertSame(3, $produit->fresh()->stock_quantite)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_devis_ne_se_numerote_plus`

- **Ligne** : 298
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/ModifierUnEtablissementTest` · `test_demenagement_dans_un_autre_territoire`
- **Entrée à créer** : `tests/Feature/Tenancy/EtablissementEnLectureSeuleTest` · `test_un_devis_ne_se_numerote_plus` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : préparation : DataProvider ; fabriques : `Client` ; aides : `ouvrirLeMagasin()`, `produit()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerDevisAction::class)` ; `->handle(self::auteur(), Client::factory()->create(), [['produit_id' => $this->produit()->id, 'quantite' => 1]])` ; `$this->passerEn($magasin, $situation)` ; `app(EmettreDevisAction::class)` ; `->handle(self::auteur(), $devis)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ MagasinEnLectureSeuleTest::ouvrirLeMagasin() → TestCase::ouvrirUneSociete()
2. $this->assertSame($magasin, app(TenantContext::class)->magasin()) ⟵ MagasinEnLectureSeuleTest::passerEn()
3. $this->assertThrows(fn () => app(EmettreDevisAction::class)->handle(self::auteur(), $devis), LogicException::class, $this->refus($motif))
4. $this->assertSame([StatutDevis::Brouillon, null], [$devis->statut, $devis->numero])
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_aucun_document_ne_s_envoie_plus`

- **Ligne** : 311
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/ModifierUnEtablissementTest` · `test_code_definitif_des_le_premier_document`
- **Données de départ** : préparation : DataProvider ; aides : `ouvrirLeMagasin()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->vendreUnTicket()` ; `$this->passerEn($magasin, $situation)` ; `app(EnvoyerDocumentAction::class)` ; `->handle($this->proprietaireDe($magasin), $ticket, 'client@exemple.fr', null)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ MagasinEnLectureSeuleTest::ouvrirLeMagasin() → TestCase::ouvrirUneSociete()
2. $this->assertSame($magasin, app(TenantContext::class)->magasin()) ⟵ MagasinEnLectureSeuleTest::passerEn()
3. $this->assertThrows(fn () => app(EnvoyerDocumentAction::class)->handle($this->proprietaireDe($magasin), $ticket, 'client@exemple.fr', null), LogicException::class, $this->refus($motif))
4. Queue::assertNotPushed(EnvoyerDocumentJob::class)
5. $this->assertSame(0, EnvoiDocument::query()->count())
6. $this->assertSame(StatutFacture::Emise, $ticket->fresh()->statut)
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_aucune_facture_ne_se_relance_plus_a_la_main`

- **Ligne** : 326
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/ModifierUnEtablissementTest` · `test_delais_de_relance_aux_bornes`
- **Données de départ** : préparation : DataProvider ; aides : `ouvrirLeMagasin()`, `factureEchueAujourdhui()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-10-01 09:00:00'))` ; `$this->travelTo(self::aParis('2026-10-20 09:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->passerEn($magasin, $situation)` ; `app(EnvoyerDocumentAction::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ MagasinEnLectureSeuleTest::ouvrirLeMagasin() → TestCase::ouvrirUneSociete()
2. $this->assertSame($magasin, app(TenantContext::class)->magasin()) ⟵ MagasinEnLectureSeuleTest::passerEn()
3. $this->assertThrows(fn () => app(EnvoyerDocumentAction::class)->relancer($this->proprietaireDe($magasin), $facture, 'client@exemple.fr'), LogicException::class, $this->refus($motif))
4. Queue::assertNotPushed(EnvoyerDocumentJob::class)
5. $this->assertSame(0, EnvoiDocument::query()->count())
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_cloture_automatique_traite_le_magasin`

- **Ligne** : 342
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/ModifierUnEtablissementTest` · `test_etablissement_ferme_en_lecture_seule`
- **Données de départ** : préparation : DataProvider ; aides : `ouvrirLeMagasin()` ; horloge : `$this->travelTo(self::aParis('2026-10-04 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-05 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->vendreUnTicket()` ; `$this->passerEn($magasin, $situation)` ; `$this->artisan('app:cloturer-caisses-automatiquement')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ MagasinEnLectureSeuleTest::ouvrirLeMagasin() → TestCase::ouvrirUneSociete()
2. $this->assertSame($magasin, app(TenantContext::class)->magasin()) ⟵ MagasinEnLectureSeuleTest::passerEn()
3. ->assertSuccessful()
4. $this->assertSame([1, '12.00'], [$cloture->nombre_ventes, $cloture->total_ttc])
5. $this->assertSame($cloture->id, $ticket->fresh()->cloture_caisse_id)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_dernieres_ventes_sont_declarees`

- **Ligne** : 363
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/ModifierUnEtablissementTest` · `test_parametres_dans_le_panneau_et_dans_l_espace_de_la_societe`
- **Entrée à créer** : `tests/Feature/Tenancy/EtablissementEnLectureSeuleTest` · `test_les_dernieres_ventes_sont_declarees` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : préparation : DataProvider ; aides : `ouvrirLeMagasin()` ; horloge : `$this->travelTo(self::aParis('2026-10-05 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-06 00:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->vendreUnTicket()` ; `$this->passerEn($magasin, $situation)` ; `$this->artisan('app:cloturer-caisses-automatiquement')` ; `app(EReportingDesParticuliers::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ MagasinEnLectureSeuleTest::ouvrirLeMagasin() → TestCase::ouvrirUneSociete()
2. $this->assertSame($magasin, app(TenantContext::class)->magasin()) ⟵ MagasinEnLectureSeuleTest::passerEn()
3. ->assertSuccessful()
4. $this->assertSame('2026-10-05', $cloture->date_cloture)
5. $this->assertSame([[CategorieEReporting::LivraisonsDeBiens, 2000, 1000, 200]], array_map(fn (array $transaction): array => [$transaction['categorie'], $transaction['taux'], $transaction['ht'], $transaction['tva']], $transactions))
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_factures_en_retard_sont_marquees`

- **Ligne** : 380
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/ModifierUnEtablissementTest` · `test_qui_modifie_quoi`
- **Entrée à créer** : `tests/Feature/Tenancy/EtablissementEnLectureSeuleTest` · `test_les_factures_en_retard_sont_marquees` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : préparation : DataProvider ; aides : `ouvrirLeMagasin()`, `factureEchueAujourdhui()` ; horloge : `$this->travelTo(self::aParis('2026-10-01 09:00:00'))` ; `$this->travelTo(self::aParis('2026-10-03 00:15:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->passerEn($magasin, $situation)` ; `$this->artisan('app:marquer-factures-en-retard')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ MagasinEnLectureSeuleTest::ouvrirLeMagasin() → TestCase::ouvrirUneSociete()
2. $this->assertSame($magasin, app(TenantContext::class)->magasin()) ⟵ MagasinEnLectureSeuleTest::passerEn()
3. ->assertSuccessful()
4. $this->assertSame(StatutFacture::EnRetard, $facture->fresh()->statut)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_aucune_relance_automatique_n_est_envoyee`

- **Ligne** : 394
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/ModifierUnEtablissementTest` · `test_delais_de_relance_aux_bornes`
- **Données de départ** : préparation : DataProvider ; aides : `ouvrirLeMagasin()`, `factureEchueAujourdhui()` ; horloge : `$this->travelTo(self::aParis('2026-10-01 09:00:00'))` ; `$this->travelTo(self::aParis('2026-10-20 09:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->passerEn($magasin, $situation)` ; `$this->artisan('app:relancer-factures-impayees')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ MagasinEnLectureSeuleTest::ouvrirLeMagasin() → TestCase::ouvrirUneSociete()
2. $this->assertSame($magasin, app(TenantContext::class)->magasin()) ⟵ MagasinEnLectureSeuleTest::passerEn()
3. ->assertSuccessful()
4. Mail::assertNothingSent()
5. $this->assertSame(0, EnvoiDocument::query()->count())
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_verification_d_integrite_continue_sans_anomalie`

- **Ligne** : 415
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/ModifierUnEtablissementTest` · `test_champ_inconnu_saisie_forgee`
- **Entrée à créer** : `tests/Feature/Tenancy/EtablissementEnLectureSeuleTest` · `test_la_verification_d_integrite_continue_sans_anomalie` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : préparation : DataProvider ; aides : `ouvrirLeMagasin()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->vendreUnTicket()` ; `$this->passerEn($magasin, $situation)` ; `app(VerifierIntegriteAction::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ MagasinEnLectureSeuleTest::ouvrirLeMagasin() → TestCase::ouvrirUneSociete()
2. $this->assertSame($magasin, app(TenantContext::class)->magasin()) ⟵ MagasinEnLectureSeuleTest::passerEn()
3. $this->assertTrue($rapport->estConforme())
4. $this->assertSame(1, EnregistrementFiscal::query()->where('chaine', ChaineFiscale::Evenement)->where('type', (string) CodeEvenement::OperationDeControle->value)->count())
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_envoi_en_file_ne_part_pas_si_la_societe_a_ete_suspendue_entre_temps`

- **Ligne** : 432
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/ModifierUnEtablissementTest` · `test_parametres_dans_le_panneau_et_dans_l_espace_de_la_societe`
- **Données de départ** : aides : `ouvrirLeMagasin()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->vendreUnTicket()` ; `app(EnvoyerDocumentAction::class)` ; `->handle(self::auteur(), $ticket, 'client@exemple.fr', null)` ; `(new EnvoyerDocumentJob($magasin->id, $envoi->id))` ; `->handle()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ MagasinEnLectureSeuleTest::ouvrirLeMagasin() → TestCase::ouvrirUneSociete()
2. Mail::assertNothingSent()
3. $this->assertSame([StatutEnvoi::Echec, 'Le magasin est en lecture seule, votre société étant suspendue : il n\'écrit plus à ses clients, l\'e-mail n\'est pas parti.'], [$envoi->statut, $envoi->erreur],)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_aucune_relance_automatique_pour_une_societe_suspendue_ou_non_validee`

- **Ligne** : 456
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/ModifierUnEtablissementTest` · `test_parametres_dans_le_panneau_et_dans_l_espace_de_la_societe`
- **Données de départ** : aides : `ouvrirLeMagasin()`, `factureEchueAujourdhui()` ; horloge : `$this->travelTo(self::aParis('2026-10-01 09:00:00'))` ; `$this->travelTo(self::aParis('2026-10-20 09:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->artisan('app:relancer-factures-impayees')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ MagasinEnLectureSeuleTest::ouvrirLeMagasin() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ MagasinEnLectureSeuleTest::ouvrirLeMagasin() → TestCase::ouvrirUneSociete()
3. ->assertSuccessful()
4. Mail::assertNothingSent()
5. $this->assertSame(0, EnvoiDocument::query()->withoutGlobalScopes()->count())
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
