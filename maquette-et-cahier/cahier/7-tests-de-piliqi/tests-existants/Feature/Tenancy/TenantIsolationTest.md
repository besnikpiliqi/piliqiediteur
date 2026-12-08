# `tests/Feature/Tenancy/TenantIsolationTest.php`

- **Sort du fichier** : adapter
- **Module** : tests généraux (13)
- **Objet** : Isolation par la base, les modèles et la vérification de nuit.
- **Tests** : 13 ; **assertions** (développées dans les aides) : 62 ; sorts : adapter 13

## `test_chaque_modele_de_magasin_est_liste_ici`

- **Ligne** : 253
- **Sort** : adapter
- **Module** : tests généraux
- **Clé** : `tests/Feature/Tenancy/ModelesEtScopesTest` · `test_chaque_modele_porte_le_trait_de_sa_portee`
- **Données de départ** : préparation : setUp ; fabriques : `Magasin` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `MODELES_AVEC_FABRIQUE`, `MODELES_SANS_FABRIQUE`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->assertSame($this->modelesQuiUtilisentBelongsToMagasin(), $modelesListes)
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_magasin_ne_voit_pas_les_enregistrements_dun_autre`

- **Ligne** : 266
- **Sort** : adapter
- **Module** : tests généraux
- **Clé** : `tests/Feature/Tenancy/ModelesEtScopesTest` · `test_chaque_modele_porte_le_trait_de_sa_portee`
- **Entrée à créer** : `tests/Feature/Tenancy/TenantIsolationTest` · `test_un_etablissement_ne_voit_pas_les_enregistrements_dun_autre` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : préparation : setUp, DataProvider ; fabriques : `Magasin` ; aides : `creerEnregistrement()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `MODELES_AVEC_FABRIQUE`.
- **Geste** : `->set($this->magasinA)` ; `->set($this->magasinB)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertSame([$enregistrementB->getKey()], $ids)
2. $this->assertNull($modelClass::find($enregistrementA->getKey()))
3. $this->expectException(ModelNotFoundException::class)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_magasin_id_est_toujours_force_par_le_contexte_actif`

- **Ligne** : 292
- **Sort** : adapter
- **Module** : tests généraux
- **Clé** : `tests/Feature/Tenancy/ModelesEtScopesTest` · `test_sans_contexte_actif_aucune_ligne_ne_se_lit`
- **Données de départ** : préparation : setUp, DataProvider ; fabriques : `Magasin` ; aides : `creerEnregistrement()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `MODELES_AVEC_FABRIQUE`.
- **Geste** : `->set($this->magasinA)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->assertSame($this->magasinA->id, $enregistrement->fresh()->magasin_id)
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_acces_sans_contexte_tenant_echoue_fermee`

- **Ligne** : 313
- **Sort** : adapter
- **Module** : tests généraux
- **Clé** : `tests/Feature/Tenancy/ModelesEtScopesTest` · `test_sans_contexte_actif_aucune_ligne_ne_se_lit`
- **Données de départ** : préparation : setUp, DataProvider ; fabriques : `Magasin` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `MODELES_AVEC_FABRIQUE`, `MODELES_SANS_FABRIQUE`.
- **Geste** : `app(TenantContext::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->assertThrows(fn () => $modelClass::query()->get(), fn (TenantContextMissingException $refus): bool => str_starts_with($refus->getMessage(), "Tentative d'accès au modèle [{$modelClass}] sans magasin actif.") && str_ends_with($refus->getMessage(), 'passez explicitement par withoutGlobalScope(MagasinScope::class) et filtrez la requête par magasin.'),)
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_retirer_explicitement_magasin_scope_lit_tous_les_magasins_sans_contexte`

- **Ligne** : 330
- **Sort** : adapter
- **Module** : tests généraux
- **Clé** : `tests/Feature/Tenancy/ModelesEtScopesTest` · `test_sans_contexte_actif_aucune_ligne_ne_se_lit`
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `->set($this->magasinA)` ; `->set($this->magasinB)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->assertCount(2, $tous)
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_fiche_archivee_d_un_autre_magasin_reste_invisible`

- **Ligne** : 371
- **Sort** : adapter
- **Module** : tests généraux
- **Clé** : `tests/Feature/Tenancy/ModelesEtScopesTest` · `test_chaque_modele_porte_le_trait_de_sa_portee`
- **Entrée à créer** : `tests/Feature/Tenancy/TenantIsolationTest` · `test_une_fiche_archivee_d_un_autre_etablissement_reste_invisible` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : préparation : setUp, DataProvider ; fabriques : `Magasin`, `Class`, `Class (trashed)` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `->set($this->magasinA)` ; `->set($this->magasinB)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertNull($modelClass::withTrashed()->find($ficheArchiveeA->id))
2. $this->assertSame([$ficheArchiveeB->id], $modelClass::onlyTrashed()->pluck('id')->all())
3. $this->assertFalse($existe($ficheA))
4. $this->assertTrue($existe($ficheB))
5. $this->assertFalse($existe($ficheArchiveeA, $modelClass::withTrashed()))
6. $this->assertTrue($existe($ficheArchiveeB, $modelClass::withTrashed()))
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_magasin_de_la_meme_societe_ne_fait_pas_d_avoir_sur_une_vente_d_un_autre`

- **Ligne** : 396
- **Sort** : adapter
- **Module** : tests généraux
- **Clé** : `tests/Feature/Tenancy/ModelesEtScopesTest` · `test_cles_de_portee_hors_de_fillable`
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client` ; aides : `ouvrirUnAutreMagasin()`, `venteEmise()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `->set($this->magasinA)` ; `->set($memeSociete)` ; `app(CreerAvoirAction::class)` ; `->handle(self::auteur(), Client::factory()->create(), [['ligne_facture_id' => $ligneVendue->id, 'quantite' => 1]])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertThrows(fn () => app(CreerAvoirAction::class)->handle(self::auteur(), Client::factory()->create(), [['ligne_facture_id' => $ligneVendue->id, 'quantite' => 1]]), InvalidArgumentException::class, 'Cette ligne de facture est introuvable.',)
2. $this->assertSame(0, Avoir::query()->withoutGlobalScope(MagasinScope::class)->count())
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_magasin_de_la_meme_societe_n_encaisse_pas_une_vente_d_un_autre`

- **Ligne** : 419
- **Sort** : adapter
- **Module** : tests généraux
- **Clé** : `tests/Feature/Tenancy/ModelesEtScopesTest` · `test_chaque_modele_porte_le_trait_de_sa_portee`
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client` ; aides : `ouvrirUnAutreMagasin()`, `venteEmise()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `->set($this->magasinA)` ; `app(FermerSaCaisseAction::class)` ; `->handle(self::auteur(), self::auteur())` ; `->set($memeSociete)` ; `app(EnregistrerPaiementAction::class)` ; `->handle(self::auteur(), Client::factory()->create(), ['mode_paiement' => ModePaiement::Especes->value, 'montant' => '12.00', 'recu_le' => Calendrier…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertThrows(fn () => app(EnregistrerPaiementAction::class)->handle(self::auteur(), Client::factory()->create(), ['mode_paiement' => ModePaiement::Especes->value, 'montant' => '12.00', 'recu_le' => Calendrier::deParis()->aujourdhui()], [['facture_id' => $vente->id, 'montant' => '12.00']]), ModelNotFoundException::class,)
2. $this->assertSame(0, Paiement::query()->withoutGlobalScope(MagasinScope::class)->count())
3. $this->assertSame(StatutFacture::Emise, $vente->fresh()->statut)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_magasin_de_la_meme_societe_ne_justifie_pas_une_vente_d_un_autre`

- **Ligne** : 443
- **Sort** : adapter
- **Module** : tests généraux
- **Clé** : `tests/Feature/Tenancy/ModelesEtScopesTest` · `test_chaque_modele_porte_le_trait_de_sa_portee`
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Produit`, `Client` ; aides : `ouvrirUnAutreMagasin()`, `venteEmise()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `->set($this->magasinA)` ; `app(EmettreFactureAction::class)` ; `->handle(self::auteur(), app(CreerFactureAction::class)->handle(self::auteur(), Client::factory()->create(), [['produit_id' => $produit->id, 'quantit…` ; `app(CreerFactureAction::class)` ; `->handle(self::auteur(), Client::factory()->create(), [['produit_id' => $produit->id, 'quantite' => 1]], [ 'nature_operation' => NatureOperation::Exp…` ; `->set($memeSociete)` ; `app(AjouterPreuveOperationAction::class)` ; `->handle(self::auteur(), $export, TypePreuve::Mrn, '26FR000000123456E1')` ….
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertThrows(fn () => app(AjouterPreuveOperationAction::class)->handle(self::auteur(), $export, TypePreuve::Mrn, '26FR000000123456E1'), LogicException::class, Facture::REFUS_INTROUVABLE)
2. $this->assertThrows(fn () => app(NoterBordereauDetaxeAction::class)->handle(self::auteur(), $ticket, '2026FR000123456'), LogicException::class, Facture::REFUS_INTROUVABLE)
3. $this->assertSame(0, PreuveOperation::query()->withoutGlobalScope(MagasinScope::class)->count())
4. $this->assertSame(0, BordereauDetaxe::query()->withoutGlobalScope(MagasinScope::class)->count())
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_magasin_de_la_meme_societe_ne_corrige_pas_la_fiche_d_un_autre`

- **Ligne** : 485
- **Sort** : adapter
- **Module** : tests généraux
- **Clé** : `tests/Feature/Tenancy/ModelesEtScopesTest` · `test_chaque_modele_porte_le_trait_de_sa_portee`
- **Entrée à créer** : `tests/Feature/Tenancy/TenantIsolationTest` · `test_un_etablissement_de_la_meme_societe_ne_corrige_pas_la_fiche_d_un_autre` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : préparation : setUp, DataProvider ; fabriques : `Magasin`, `Class` ; aides : `ouvrirUnAutreMagasin()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `->set($this->magasinA)` ; `->set($memeSociete)` ; `app(ModifierUneFicheAction::class)` ; `->handle(self::auteur(), $fiche, $lue, ['nom' => 'Nom corrigé'])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertThrows(fn () => app(ModifierUneFicheAction::class)->handle(self::auteur(), $fiche, $lue, ['nom' => 'Nom corrigé']), LogicException::class, ArchiverUneFicheAction::REFUS_INTROUVABLE,)
2. $this->assertSame('Nom d\'origine', $fiche->fresh()?->getAttribute('nom'))
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_client_d_un_autre_magasin_deja_charge_est_refuse_sans_rien_ecrire`

- **Ligne** : 563
- **Sort** : adapter
- **Module** : tests généraux
- **Clé** : `tests/Feature/Tenancy/ModelesEtScopesTest` · `test_sans_contexte_actif_aucune_ligne_ne_se_lit`
- **Entrée à créer** : `tests/Feature/Tenancy/TenantIsolationTest` · `test_le_client_d_un_autre_etablissement_deja_charge_est_refuse_sans_rien_ecrire` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : préparation : setUp, DataProvider ; fabriques : `Magasin`, `Client`, `Produit` ; aides : `avecUneFicheDUnAutreMagasin()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun ; constantes lues : `TABLES_DES_VENTES`.
- **Geste** : `app(CreerFactureAction::class)` ; `->handle(self::auteur(), $local, $lignes)` ; `app(CreerDevisAction::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertInstanceOf(Model::class, $geste(self::auteur(), $local, $lignes, $brouillon, $devis))
2. $this->assertThrows(fn () => $geste(self::auteur(), $etranger, $lignes, $brouillon, $devis), LogicException::class, Client::REFUS_AUTRE_MAGASIN)
3. $this->assertSame($avant, $this->instantaneDesTables(...self::TABLES_DES_VENTES))
4. $this->assertSame($local->id, $brouillon->fresh()?->client_id)
5. $this->assertSame($local->id, $devis->fresh()?->client_id)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_caisse_l_encaissement_et_l_avoir_refusent_le_client_d_un_autre_magasin`

- **Ligne** : 610
- **Sort** : adapter
- **Module** : tests généraux
- **Clé** : `tests/Feature/Tenancy/ModelesEtScopesTest` · `test_chaque_modele_porte_le_trait_de_sa_portee`
- **Entrée à créer** : `tests/Feature/Tenancy/TenantIsolationTest` · `test_la_caisse_l_encaissement_et_l_avoir_refusent_le_client_d_un_autre_etablissement` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : préparation : setUp, DataProvider ; fabriques : `Magasin`, `Client`, `Produit` ; aides : `avecUneFicheDUnAutreMagasin()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun ; constantes lues : `TABLES_DES_VENTES`.
- **Geste** : `app(EmettreFactureAction::class)` ; `->handle(self::auteur(), app(CreerFactureAction::class)->handle(self::auteur(), $local, [['produit_id' => $produit->id, 'quantite' => 1]]))` ; `app(CreerFactureAction::class)` ; `->handle(self::auteur(), $local, [['produit_id' => $produit->id, 'quantite' => 1]])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertInstanceOf(Model::class, $geste(self::auteur(), $local, $emettre()))
2. $this->assertThrows(fn () => $geste(self::auteur(), $etranger, $ticket), LogicException::class, Client::REFUS_AUTRE_MAGASIN)
3. $this->assertSame($avant, $this->instantaneDesTables(...self::TABLES_DES_VENTES))
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_url_d_un_enregistrement_d_un_autre_magasin_repond_404`

- **Ligne** : 672
- **Sort** : adapter
- **Module** : tests généraux
- **Clé** : `tests/Feature/Tenancy/ModelesEtScopesTest` · `test_chaque_modele_porte_le_trait_de_sa_portee`
- **Entrée à créer** : `tests/Feature/Tenancy/TenantIsolationTest` · `test_l_url_d_un_enregistrement_d_un_autre_etablissement_repond_404` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : préparation : setUp, DataProvider ; fabriques : `Magasin`, `AvoirFournisseur`, `Client`, `ClotureCaisse`, `Devis`, `FactureAchat`, `Facture`, `Fournisseur`, `InventaireOuverture`, `Produit` ; aides : `creerEnregistrement()`, `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($responsableA)` ; `$this->actingAs($responsableB)`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
3. ->assertSuccessful()
4. $reponse->assertNotFound()
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
