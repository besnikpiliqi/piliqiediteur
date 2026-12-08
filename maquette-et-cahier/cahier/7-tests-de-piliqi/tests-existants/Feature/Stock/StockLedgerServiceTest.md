# `tests/Feature/Stock/StockLedgerServiceTest.php`

- **Sort du fichier** : adapter
- **Module** : 5 (23)
- **Objet** : Achats, avoirs des fournisseurs et stock.
- **Tests** : 23 ; **assertions** (développées dans les aides) : 103 ; sorts : adapter 23

## `test_une_reception_dachat_augmente_le_stock`

- **Ligne** : 42
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(StockLedgerService::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->assertSame(10, $produit->fresh()->stock_quantite)
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_vente_diminue_le_stock`

- **Ligne** : 52
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(StockLedgerService::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->assertSame(7, $produit->fresh()->stock_quantite)
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_retour_fournisseur_diminue_le_stock`

- **Ligne** : 62
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(StockLedgerService::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->assertSame(6, $produit->fresh()->stock_quantite)
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_retour_fournisseur_sort_au_cout_de_sa_ligne_d_achat`

- **Ligne** : 79
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin` ; aides : `produitRecuDeuxFois()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertSame([10, '2.0000'], [$tousRetournes->fresh()->stock_quantite, $tousRetournes->fresh()->cmup_ht])
2. $this->assertSame([TypeMouvementStock::RetourFournisseur, 10, '10.0000'], [$mouvement->type, $mouvement->quantite, $mouvement->fresh()->cout_unitaire_ht])
3. $this->assertSame([16, '5.0000'], [$quatreRetournes->fresh()->stock_quantite, $quatreRetournes->fresh()->cmup_ht])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_cmup_apres_un_retour_s_arrondit_une_seule_fois`

- **Ligne** : 102
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertSame('1.5714', $produit->fresh()->cmup_ht)
2. $this->assertSame([6, '1.5000'], [$produit->fresh()->stock_quantite, $produit->fresh()->cmup_ht])
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_retour_de_tout_le_stock_garde_le_cmup`

- **Ligne** : 125
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(StockLedgerService::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->assertSame([0, '3.0000'], [$produit->fresh()->stock_quantite, $produit->fresh()->cmup_ht])
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_retour_qui_rendrait_la_valeur_du_stock_negative_la_ramene_a_zero`

- **Ligne** : 142
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin` ; aides : `produitRecuDeuxFois()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(StockLedgerService::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->assertSame([1, '0.0000'], [$produit->fresh()->stock_quantite, $produit->fresh()->cmup_ht])
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_retour_fournisseur_ne_s_enregistre_pas_comme_un_mouvement_ordinaire`

- **Ligne** : 158
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(StockLedgerService::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertThrows(fn () => app(StockLedgerService::class)->enregistrer($produit, TypeMouvementStock::RetourFournisseur, 4, $this->justificatifDuStock(TypeMouvementStock::RetourFournisseur, $produit, 4)), InvalidArgumentException::class, 'Un retour fournisseur passe par retournerAuFournisseur(), avec le coût de sa ligne d\'achat.',)
2. $this->assertSame([10, $mouvementsAvant], [$produit->fresh()->stock_quantite, $produit->mouvementsStock()->count()])
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_retour_client_augmente_le_stock`

- **Ligne** : 176
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(StockLedgerService::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertSame(5, $produit->fresh()->stock_quantite)
2. $this->assertSame(7, $produit->fresh()->stock_quantite)
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_chaque_mouvement_est_trace_dans_le_ledger`

- **Ligne** : 187
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(StockLedgerService::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->assertSame(2, $produit->mouvementsStock()->count())
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_ajustement_calcule_le_delta_depuis_la_quantite_cible`

- **Ligne** : 205
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->assertSame(7, $produit->fresh()->stock_quantite)
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_ajustement_enregistre_son_sens_dans_le_grand_livre`

- **Ligne** : 219
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertSame([TypeMouvementStock::AjustementSortie, 3], [$sortie->type, $sortie->quantite])
2. $this->assertSame([TypeMouvementStock::AjustementEntree, 5], [$entree->type, $entree->quantite])
3. $this->assertSame(12, $produit->mouvementsStock()->get()->sum(fn (MouvementStock $mouvement): int => $mouvement->type->variation($mouvement->quantite)))
4. $this->assertSame(12, $produit->fresh()->stock_quantite)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_quantite_negative_ou_nulle_est_refusee`

- **Ligne** : 235
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(StockLedgerService::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->expectException(InvalidArgumentException::class)
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_passage_au_seuil_d_alerte_previent_ceux_qui_gerent_le_stock`

- **Ligne** : 248
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `User`, `Produit` ; aides : `ouvrirUneSociete()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(StockLedgerService::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (11) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
3. $this->assertSame(StockSousLeSeuilDAlerte::class, $notification->type)
4. $this->assertSame('Ma Boutique : Stock bas : Câble USB-C', $notification->data['title'])
5. $this->assertSame('Plus que 5 article(s) en stock (référence CAB-USBC, seuil d\'alerte : 5).', $notification->data['body'])
6. $this->assertSame(ProduitResource::getUrl('edit', ['record' => $produit], panel: 'app', tenant: $magasin), $notification->data['actions'][0]['url'])
7. $this->assertSame($magasin->id, $notification->data['magasin_id'])
8. $this->assertSame(0, $vendeur->notifications()->count())
9. $this->assertSame(0, $proprietaireAutreMagasin->notifications()->count())
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_alerte_previent_les_membres_a_qui_la_gestion_du_stock_est_cochee`

- **Ligne** : 276
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Produit` ; aides : `ouvrirUneSociete()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(StockLedgerService::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame(1, $administrateur->notifications()->count())
3. $this->assertSame(1, $vendeurQuiGereLeStock->notifications()->count())
4. $this->assertSame(0, $vendeur->notifications()->count())
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_alerte_de_stock_va_au_proprietaire_et_aux_personnes_autorisees_du_magasin`

- **Ligne** : 301
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Produit` ; aides : `proprietaireDe()`, `ouvrirUneSociete()`, `administrateur()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(StockLedgerService::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
3. $this->assertSame([1, 1, 1, 0, 0], [$this->proprietaireDe($magasin)->notifications()->count(), $administrateur->notifications()->count(), $vendeurQuiGereLeStock->notifications()->count(), $vendeur->notifications()->count(), $proprietaireDAilleurs->notifications()->count()],)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_alerte_de_stock_va_aux_responsables_du_magasin_sans_case`

- **Ligne** : 323
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Produit` ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `responsable()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `->set($magasin)` ; `app(StockLedgerService::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame([1, 1, 0], [$responsable->notifications()->count(), $coResponsable->notifications()->count(), $responsableDAilleurs->notifications()->count()])
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_alerte_de_stock_ne_va_ni_a_un_compte_suspendu_ni_retire_ni_a_un_administrateur_hors_de_sa_selection_ni_a_un_compte_du_cabinet_lie`

- **Ligne** : 339
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Produit` ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `proprietaireDe()`, `responsable()`, `administrateur()`, `collaborateurDuCabinetLie()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ChangerStatutCompteAction::class)` ; `app(TenantContext::class)` ; `->set($magasin)` ; `app(StockLedgerService::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. $this->assertSame([(int) $proprietaire->id], $destinataires)
5. $this->assertSame([0, 0, 0], [$suspendu->notifications()->count(), $retire->notifications()->count(), $administrateurDAilleurs->notifications()->count()])
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_stock_deja_bas_ne_previent_pas_a_chaque_mouvement`

- **Ligne** : 367
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `User`, `Produit` ; aides : `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame(0, $proprietaire->notifications()->count())
3. $this->assertSame('Plus aucun article en stock (référence '.$produit->reference.', seuil d\'alerte : 5).', $proprietaire->notifications()->sole()->data['body'])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_alerte_donne_le_stock_restant_apres_toute_la_transaction`

- **Ligne** : 392
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `User`, `Produit` ; aides : `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `DB::transaction(function () use ($produit, $vente) { app(StockLedgerService::class)->enregistrer($produit, TypeMouvementStock::Vente, 2, $vente); app…` ; `app(StockLedgerService::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame('Plus que 1 article(s) en stock (référence CAB-USBC, seuil d\'alerte : 5).', $proprietaire->notifications()->sole()->data['body'])
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_stock_remonte_au_dessus_du_seuil_dans_la_transaction_ne_previent_personne`

- **Ligne** : 412
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `User`, `Produit` ; aides : `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `DB::transaction(function () use ($produit, $vente, $achat) { app(StockLedgerService::class)->enregistrer($produit, TypeMouvementStock::Vente, 3, $ven…` ; `app(StockLedgerService::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame(13, $produit->fresh()->stock_quantite)
3. $this->assertSame(0, $proprietaire->notifications()->count())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_mouvement_annule_par_sa_transaction_ne_previent_personne`

- **Ligne** : 430
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `User`, `Produit` ; aides : `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `DB::transaction(function () use ($produit, $vente) { app(StockLedgerService::class)->enregistrer($produit, TypeMouvementStock::Vente, 3, $vente); thr…` ; `app(StockLedgerService::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => $this->commeAuteurDuDocument(fn () => DB::transaction(function () use ($produit, $vente) { app(StockLedgerService::class)->enregistrer($produit, TypeMouvementStock::Vente, 3, $vente); throw new RuntimeException('Vente abandonnée'); })), RuntimeException::class)
3. $this->assertSame(6, $produit->fresh()->stock_quantite)
4. $this->assertSame(0, $proprietaire->notifications()->count())
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_produit_sans_suivi_de_stock_refuse_tout_mouvement`

- **Ligne** : 448
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(StockLedgerService::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->expectException(\LogicException::class)
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
