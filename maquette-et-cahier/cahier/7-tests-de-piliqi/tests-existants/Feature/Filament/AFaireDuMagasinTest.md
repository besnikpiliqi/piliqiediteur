# `tests/Feature/Filament/AFaireDuMagasinTest.php`

- **Sort du fichier** : adapter
- **Module** : 11 (20)
- **Objet** : Tableau de bord de l'établissement et téléchargements.
- **Tests** : 20 ; **assertions** (développées dans les aides) : 155 ; sorts : adapter 20

## `test_la_preuve_d_export_est_en_orange_jusqu_au_30e_jour_puis_en_rouge_a_partir_du_31e`

- **Ligne** : 80
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : aides : `magasin()`, `responsableDeTest()`, `venteALExport()` ; horloge : `$this->travelTo(self::aParis('2026-10-02 10:00:00'))` ; `$this->travelTo(self::aParis('2026-11-01 23:30:00'))` ; `$this->travelTo(self::aParis('2026-11-02 00:30:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `app(AjouterPreuveOperationAction::class)` ; `->handle($responsable, $export, TypePreuve::Mrn, '26FR000000123456E1', '2026-10-05', 'Douane')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ AFaireDuMagasinTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertSame([UrgenceAFaire::Orange, 1, false, 'Ajouter la preuve', FactureResource::getUrl('view', ['record' => $export]), '2026-10-02'], [$chose?->urgence, $chose?->nombre, $chose?->aSurveiller, $chose?->bouton, $chose?->url, $chose?->date])
3. $this->assertStringContainsString('MRN', (string) $chose?->precision)
4. $this->assertSame(UrgenceAFaire::Rouge, $this->chose($responsable, $magasin, 'preuves')?->urgence)
5. $this->assertNull($this->chose($responsable, $magasin, 'preuves'))
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_preuve_d_un_export_se_note_encore_apres_la_fermeture_du_magasin`

- **Ligne** : 106
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : fabriques : `Client`, `Produit` ; aides : `magasin()`, `responsableDeTest()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-10-20 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-25 18:00:00'))` ; `$this->travelTo(self::aParis('2026-10-28 09:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(EmettreFactureAction::class)` ; `->handle($responsable, app(CreerFactureAction::class)->handle($responsable, $client, [['produit_id' => $produit->id, 'quantite' => 1]], [ 'nature_ope…` ; `app(CreerFactureAction::class)` ; `->handle($responsable, $client, [['produit_id' => $produit->id, 'quantite' => 1]], [ 'nature_operation' => NatureOperation::ExportHorsUe, 'livraison_…` ; `app(FermerMagasinAction::class)` ; `->handle($this->proprietaireDe($magasin), Magasin::query()->findOrFail($magasin->id), MotifFermeture::Temporaire, 'password')` ; `app(AjouterPreuveOperationAction::class)` ; `->handle($responsable, $export, TypePreuve::Mrn, '26FR000000123456E1', '2026-10-27', 'Douane')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ AFaireDuMagasinTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertSame('500.00', (string) $export->total_ht)
3. $this->assertSame([true, 'Ajouter la preuve', false], [$magasin->fresh()->estEnLectureSeule(), $chose?->bouton, $chose?->aSurveiller])
4. $this->assertNull($this->chose($responsable, $magasin, 'preuves'))
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_plusieurs_preuves_menent_a_la_liste_filtree_qui_montre_exactement_ces_factures`

- **Ligne** : 135
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : aides : `magasin()`, `responsableDeTest()`, `venteALExport()`, `facture()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(ListFactures::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ AFaireDuMagasinTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertSame([2, FactureResource::urlDesPreuvesAFournir()], [$chose?->nombre, $chose?->url])
3. ->assertCanSeeTableRecords([$premiere, $seconde])
4. ->assertCanNotSeeTableRecords([$enFrance])
5. ->assertTableColumnStateSet('a_faire', ['À encaisser', 'Preuve à fournir'], $premiere)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_brouillon_de_facture_entre_dans_l_a_faire_des_sa_creation`

- **Ligne** : 161
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : fabriques : `Client (professionnel)` ; aides : `magasin()`, `membre()`, `produit()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-10-21 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerFactureAction::class)` ; `->handle($vendeur, Client::factory()->professionnel()->create(), [['produit_id' => $this->produit()->id, 'quantite' => 1]])` ; `$this->get((string) $pourLeVendeur?->url)` ; `Livewire::test(ViewFacture::class, ['record' => $brouillon->getRouteKey()])` ; `->callAction('emettre')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ AFaireDuMagasinTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertSame(['1 brouillon de facture pas encore émis, du 21/10/2026.', false, 'Émettre', FactureResource::getUrl('view', ['record' => $brouillon]), '2026-10-21'], [$pourLeVendeur?->phrase, $pourLeVendeur?->aSurveiller, $pourLeVendeur?->bouton, $pourLeVendeur?->url, $pourLeVendeur?->date])
3. $this->assertSame([true, 'Voir', FactureResource::getUrl('view', ['record' => $brouillon])], [$pourLeProprietaire?->aSurveiller, $pourLeProprietaire?->bouton, $pourLeProprietaire?->url])
4. ->assertOk()
5. ->assertHasNoActionErrors()
6. $this->assertNotNull($brouillon->fresh()?->numero)
7. $this->assertNull($this->chose($vendeur, $magasin, 'brouillons_de_facture'))
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_qui_emet_sans_creer_les_factures_ouvre_la_fiche_du_brouillon_et_l_emet`

- **Ligne** : 191
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : fabriques : `Client (professionnel)` ; aides : `magasin()`, `responsableDeTest()`, `membre()`, `produit()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerFactureAction::class)` ; `->handle($responsable, Client::factory()->professionnel()->create(), [['produit_id' => $this->produit()->id, 'quantite' => 1]])` ; `$this->get((string) $chose?->url)` ; `$this->get(FactureResource::getUrl('edit', ['record' => $brouillon]))` ; `Livewire::test(ViewFacture::class, ['record' => $brouillon->getRouteKey()])` ; `->callAction('emettre')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ AFaireDuMagasinTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertSame([false, 'Émettre', FactureResource::getUrl('view', ['record' => $brouillon])], [$chose?->aSurveiller, $chose?->bouton, $chose?->url])
3. ->assertOk()
4. ->assertForbidden()
5. ->assertActionHidden('edit')
6. ->assertHasNoActionErrors()
7. $this->assertNotNull($brouillon->fresh()?->numero)
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_devis_en_brouillon_seul_s_envoie_depuis_la_fiche_ou_mene_l_a_faire`

- **Ligne** : 217
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : fabriques : `Client` ; aides : `magasin()`, `responsableDeTest()`, `produit()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerDevisAction::class)` ; `->handle($responsable, Client::factory()->create(), [['produit_id' => $this->produit()->id, 'quantite' => 1]])` ; `$this->get((string) $chose?->url)` ; `Livewire::test(ViewDevis::class, ['record' => $devis->getRouteKey()])` ; `->callAction('envoyer')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (11) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ AFaireDuMagasinTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertSame(['Envoyer', DevisResource::getUrl('view', ['record' => $devis])], [$chose?->bouton, $chose?->url])
3. ->assertOk()
4. ->assertActionVisible('envoyer_par_email')
5. ->assertActionHasUrl('edit', DevisResource::getUrl('edit', ['record' => $devis]))
6. ->assertHasNoActionErrors()
7. ->assertActionHidden('envoyer')
8. $this->assertSame(StatutDevis::Envoye, $devis->fresh()?->statut)
9. $this->assertNull($this->chose($responsable, $magasin, 'brouillons_de_devis'))
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_devis_envoye_entre_sept_jours_avant_la_fin_de_sa_validite`

- **Ligne** : 244
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : aides : `magasin()`, `responsableDeTest()` ; horloge : `$this->travelTo(self::aParis('2026-10-01 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-23 12:00:00'))` ; `$this->travelTo(self::aParis('2026-10-24 08:00:00'))` ; `$this->travelTo(self::aParis('2026-10-27 08:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(ListDevis::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ AFaireDuMagasinTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertNull($this->chose($responsable, $magasin, 'devis_qui_expirent'))
3. $this->assertSame(["Le devis {$devis->numero} expire le 31/10/2026 sans réponse du client.", DevisResource::getUrl('view', ['record' => $devis])], [$seul?->phrase, $seul?->url])
4. $this->assertSame([2, DevisResource::urlDesDevisQuiExpirent()], [$this->chose($responsable, $magasin, 'devis_qui_expirent')?->nombre, $this->chose($responsable, $magasin, 'devis_qui_expirent')?->url])
5. ->assertCanSeeTableRecords([$devis, $autre])
6. ->assertCanNotSeeTableRecords([$lointain])
7. ->assertTableColumnStateSet('a_faire', ['Expire le 31/10/2026'], $devis)
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_devis_accepte_entre_tout_de_suite_et_se_transforme_par_qui_cree_les_factures`

- **Ligne** : 276
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : aides : `magasin()`, `responsableDeTest()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(AccepterDevisAction::class)` ; `->handle($responsable, $this->devisEnvoye($responsable, null))` ; `Livewire::test(ListDevis::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ AFaireDuMagasinTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertSame([false, 'Transformer en facture', DevisResource::getUrl('view', ['record' => $devis])], [$pourLeResponsable?->aSurveiller, $pourLeResponsable?->bouton, $pourLeResponsable?->url])
3. $this->assertSame([true, 'Voir'], [$pourLeProprietaire?->aSurveiller, $pourLeProprietaire?->bouton])
4. ->assertCanSeeTableRecords([$devis])
5. ->assertTableColumnStateSet('a_faire', ['À transformer en facture'], $devis)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_achats_et_l_inventaire_en_brouillon_attendent_leur_validation`

- **Ligne** : 300
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : fabriques : `Fournisseur` ; aides : `magasin()`, `responsableDeTest()`, `produit()`, `facture()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerFactureAchatAction::class)` ; `->handle($responsable, Fournisseur::factory()->create(['nom' => 'Grossiste Dupont']), [ ['produit_id' => $this->produit()->id, 'quantite' => 5, 'prix…` ; `app(CreerInventaireOuvertureAction::class)` ; `->handle($responsable, [ ['produit' => ['nom' => 'Carnet A5', 'reference' => 'CARNET-A5', 'prix_vente_ttc' => '4.90', 'taux_tva' => '20'], 'quantite'…` ; `$this->get((string) $achats?->url)` ; `Livewire::test(ViewFactureAchat::class, ['record' => $achat->getRouteKey()])` ; `->callAction('valider')` ; `$this->get((string) $inventaires?->url)` ….
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (19) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ AFaireDuMagasinTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertSame(['Valider', FactureAchatResource::getUrl('view', ['record' => $achat])], [$achats?->bouton, $achats?->url])
3. $this->assertStringContainsString('Validez-le avant la première vente.', (string) $this->chose($responsable, $magasin, 'inventaires_en_brouillon')?->phrase)
4. ->assertOk()
5. ->assertHasNoActionErrors()
6. ->assertActionHidden('valider')
7. $this->assertSame(StatutFactureAchat::Validee, $achat->fresh()?->statut)
8. $this->assertNull($this->chose($responsable, $magasin, 'achats_en_brouillon'))
9. $this->assertSame(['Supprimer', InventaireOuvertureResource::getUrl('view', ['record' => $inventaire])], [$inventaires?->bouton, $inventaires?->url])
10. $this->assertStringContainsString('le magasin a déjà vendu', (string) $inventaires?->phrase)
11. ->assertOk()
12. ->assertActionHidden('valider')
13. ->assertActionHidden('edit')
14. ->assertHasNoActionErrors()
15. ->assertRedirect(InventaireOuvertureResource::getUrl('index'))
16. $this->assertSame(0, InventaireOuverture::query()->count())
17. $this->assertNull($this->chose($responsable, $magasin, 'inventaires_en_brouillon'))
18. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
19. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_stock_negatif_et_le_stock_bas_de_plusieurs_produits_menent_a_leur_liste_filtree`

- **Ligne** : 343
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : fabriques : `Produit` ; aides : `magasin()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(ListProduits::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ AFaireDuMagasinTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertSame([UrgenceAFaire::Rouge, 2, ProduitResource::urlDuStock(ProduitResource::STOCK_NEGATIF)], [$this->chose($responsable, $magasin, 'stock_negatif')?->urgence, $this->chose($responsable, $magasin, 'stock_negatif')?->nombre, $this->chose($responsable, $magasin, 'stock_negatif')?->url])
3. $this->assertSame([2, ProduitResource::urlDuStock(ProduitResource::STOCK_BAS)], [$this->chose($responsable, $magasin, 'stock_bas')?->nombre, $this->chose($responsable, $magasin, 'stock_bas')?->url])
4. ->assertCanSeeTableRecords([$bas, $autreBas])
5. ->assertCanNotSeeTableRecords([$negatif, $autreNegatif, $assez])
6. ->assertSee('À réapprovisionner')
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_seul_produit_en_stock_negatif_ou_bas_mene_a_sa_fiche`

- **Ligne** : 375
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : fabriques : `Produit` ; aides : `magasin()`, `responsableDeTest()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->get((string) $this->chose($responsable, $magasin, 'stock_negatif')?->url)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ AFaireDuMagasinTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertSame([1, ProduitResource::getUrl('edit', ['record' => $negatif])], [$this->chose($responsable, $magasin, 'stock_negatif')?->nombre, $this->chose($responsable, $magasin, 'stock_negatif')?->url])
3. $this->assertSame([1, ProduitResource::getUrl('edit', ['record' => $bas])], [$this->chose($responsable, $magasin, 'stock_bas')?->nombre, $this->chose($responsable, $magasin, 'stock_bas')?->url])
4. ->assertOk()
5. $this->assertSame([false, ProduitResource::urlDuStock(ProduitResource::STOCK_NEGATIF)], [$this->chose($vendeur, $magasin, 'stock_negatif')?->aSurveiller, $this->chose($vendeur, $magasin, 'stock_negatif')?->url])
6. $this->assertSame(ProduitResource::urlDuStock(ProduitResource::STOCK_BAS), $this->chose($vendeur, $magasin, 'stock_bas')?->url)
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_reapprovisionner_exige_de_creer_et_de_voir_les_factures_d_achat`

- **Ligne** : 402
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : fabriques : `Produit` ; aides : `magasin()`, `responsableDeTest()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ AFaireDuMagasinTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertNull($this->chose($sansVoir, $magasin, 'stock_bas'))
3. $this->assertNull($this->chose($voirSeulement, $magasin, 'stock_bas'))
4. $this->assertSame(['Réapprovisionner', false], [$this->chose($avecVoir, $magasin, 'stock_bas')?->bouton, $this->chose($avecVoir, $magasin, 'stock_bas')?->aSurveiller])
5. $this->assertSame('Réapprovisionner', $this->chose($responsable, $magasin, 'stock_bas')?->bouton)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_ce_qui_se_fera_tout_seul_est_en_gris_apres_le_reste`

- **Ligne** : 422
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : aides : `magasin()`, `responsable()`, `facture()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ AFaireDuMagasinTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertSame(['a_encaisser', 'journee_du_jour', 'ma_caisse'], array_values(array_intersect($cles, ['a_encaisser', 'ma_caisse', 'journee_du_jour'])))
3. $this->assertSame([UrgenceAFaire::Gris, UrgenceAFaire::Gris], [$this->chose($responsable, $magasin, 'ma_caisse')?->urgence, $this->chose($responsable, $magasin, 'journee_du_jour')?->urgence])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_e_mail_en_echec_reste_tant_qu_aucun_envoi_plus_recent_n_a_reussi`

- **Ligne** : 441
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : fabriques : `EnvoiDocument (enEchec, for)`, `EnvoiDocument (envoye, for)` ; aides : `magasin()`, `responsableDeTest()`, `facture()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ AFaireDuMagasinTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertSame([1, 'Renvoyer', FactureResource::getUrl('view', ['record' => $facture]), 'compta@atelier-martin.test'], [$chose?->nombre, $chose?->bouton, $chose?->url, $chose?->lignes[0]['description'] ?? null])
3. $this->assertNull($this->chose($vendeur, $magasin, 'emails_en_echec'))
4. $this->assertNull($this->chose($responsable, $magasin, 'emails_en_echec'))
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_e_mail_en_echec_d_un_recu_de_paiement_mene_a_la_facture_qu_il_regle`

- **Ligne** : 464
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : fabriques : `EnvoiDocument (enEchec, for)` ; aides : `magasin()`, `responsableDeTest()`, `facture()` ; horloge : `$this->travelTo(self::aParis('2026-10-08 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->encaisser($responsable, $premiere)` ; `$this->encaisser($responsable, $seconde)` ; `$this->get('/app/'.$magasin->uuid)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ AFaireDuMagasinTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertSame([1, 'Renvoyer', FactureResource::getUrl('view', ['record' => $premiere])], [$chose?->nombre, $chose?->bouton, $chose?->url])
3. $this->assertStringStartsWith('Reçu de paiement RP-', (string) ($chose?->lignes[0]['libelle'] ?? ''))
4. $this->assertSame([2, null, [FactureResource::getUrl('view', ['record' => $premiere]), FactureResource::getUrl('view', ['record' => $seconde])]], [$chose?->nombre, $chose?->url, array_column($chose?->lignes ?? [], 'url')])
5. ->assertOk()
6. ->assertSee('2 e-mails ne sont pas partis')
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_mot_de_passe_encore_identifiant_et_aucun_poste_reconnu`

- **Ligne** : 493
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : aides : `magasin()`, `responsable()`, `ouvrirUnAutreMagasin()`, `compteAuMotDePasseIdentifiant()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ AFaireDuMagasinTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertNull($this->chose($this->proprietaireDe($magasin), $magasin, 'aucun_poste_reconnu'), 'Le vendeur d\'un autre magasin ne compte pas ici.')
3. $this->assertSame(['Choisir mon mot de passe', Filament::getProfileUrl()], [$this->chose($vendeur, $magasin, 'mon_mot_de_passe')?->bouton, $this->chose($vendeur, $magasin, 'mon_mot_de_passe')?->url])
4. $this->assertTrue($this->chose($responsable, $magasin, 'mots_de_passe_de_l_equipe')?->aSurveiller)
5. $this->assertSame([UrgenceAFaire::Rouge, false], [$this->chose($responsable, $magasin, 'aucun_poste_reconnu')?->urgence, $this->chose($responsable, $magasin, 'aucun_poste_reconnu')?->aSurveiller])
6. $this->assertNull($this->chose($vendeur, $magasin, 'aucun_poste_reconnu'))
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_dans_une_societe_de_services_aucune_ligne_de_stock_d_achat_ni_de_preuve`

- **Ligne** : 514
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame([], array_intersect($cles, ['preuves', 'achats_en_brouillon', 'pieces_des_achats', 'pieces_des_avoirs_fournisseur', 'inventaires_en_brouillon', 'stock_negatif', 'stock_bas']))
3. $this->assertSame('Aucun service n\'est au catalogue : rien ne peut se vendre.', $this->chose($proprietaire, $magasin, 'catalogue_vide')?->phrase)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_a_faire_ne_lit_que_le_magasin_actif`

- **Ligne** : 531
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : aides : `magasin()`, `proprietaireDe()`, `ouvrirUnAutreMagasin()`, `facture()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `Livewire::test(AFaireApercu::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ AFaireDuMagasinTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ AFaireDuMagasinTest::magasin() → TestCase::ouvrirUneSociete()
3. $this->assertSame([], array_intersect($this->cles($proprietaire, $lyon), ['a_encaisser', 'brouillons_de_facture']))
4. ->assertDontSee(['Client de Paris', 'Client d\'ailleurs'])
5. $this->expectException(LogicException::class)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_rien_a_faire_le_dit`

- **Ligne** : 551
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : aides : `magasin()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(AFaireApercu::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ AFaireDuMagasinTest::magasin() → TestCase::ouvrirUneSociete()
2. ->assertSee('Rien à faire pour le moment.')
3. ->assertDontSee('À surveiller')
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_aucun_menu_n_affiche_de_nombre`

- **Ligne** : 564
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : aides : `magasin()`, `responsableDeTest()`, `venteALExport()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ AFaireDuMagasinTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertNull($item->getBadge(), "Le menu « {$item->getLabel()} » affiche un nombre.")
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
