# `tests/Feature/Authorization/FactureAchatPolicyTest.php`

- **Sort du fichier** : adapter
- **Module** : 5 (5)
- **Objet** : Autorisations des produits et des achats.
- **Tests** : 5 ; **assertions** (développées dans les aides) : 33 ; sorts : adapter 5

## `test_sans_droit_de_valider_seul_un_brouillon_se_modifie`

- **Ligne** : 32
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : aides : `ouvrirUneSociete()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ValiderFactureAchatAction::class)` ; `->handle(self::auteur(), $this->brouillon())`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertTrue($vendeur->can('update', $brouillon))
3. $this->assertFalse($vendeur->can('update', $validee))
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_avec_le_droit_de_valider_une_facture_validee_se_corrige`

- **Ligne** : 43
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : aides : `ouvrirUneSociete()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ValiderFactureAchatAction::class)` ; `->handle(self::auteur(), $this->brouillon())`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertTrue($vendeur->can('update', $validee))
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_facture_qu_on_ne_voit_pas_ou_recuperee_par_api_ne_se_modifie_pas`

- **Ligne** : 58
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : aides : `ouvrirUneSociete()`, `membre()`, `ouvrirUnAutreMagasin()`, `responsable()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ValiderFactureAchatAction::class)` ; `->handle(self::auteur(), $this->brouillon(['source' => SourceFactureAchat::Api]))` ; `app(TenantContext::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertFalse($sansLaVue->can('update', $brouillon))
3. $this->assertTrue($tousLesDroits->can('update', $brouillon))
4. $this->assertFalse($tousLesDroits->can('update', $recupereeParApi))
5. $this->assertFalse($responsableDeLAutre->can('update', $brouillon))
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_creer_une_facture_d_achat_exige_de_voir_et_de_creer`

- **Ligne** : 99
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : DataProvider ; fabriques : `Fournisseur`, `Produit` ; aides : `ouvrirUneSociete()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerFactureAchatAction::class)` ; `->handle($membre, $fournisseur, [ ['produit_id' => $produit->id, 'quantite' => 2, 'prix_unitaire_ht' => 5], ], ['date_facture' => '2026-01-15'])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame($permis, $membre->can('create', FactureAchat::class))
3. $this->assertSame($permis, $membre->can('deleteAny', FactureAchat::class))
4. $this->assertSame(StatutFactureAchat::Brouillon, $creer()->statut)
5. $this->assertThrows($creer, AuthorizationException::class, LecteurDesDroits::REFUS)
6. $this->assertSame($avant, $this->instantaneDesTables('factures_achat', 'lignes_achat', 'taux_factures_achat', 'pieces_fournisseur', 'journal_audit'))
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_voir_et_creer_dans_un_magasin_ne_creent_rien_ailleurs`

- **Ligne** : 130
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `Fournisseur`, `Produit` ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `app(CreerFactureAchatAction::class)` ; `->handle($membre, $fournisseur, [ ['produit_id' => $produit->id, 'quantite' => 2, 'prix_unitaire_ht' => 5], ], ['date_facture' => '2026-01-15'])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
3. $this->assertTrue($membre->can('create', FactureAchat::class))
4. $this->assertFalse($membre->can('create', FactureAchat::class), $contexte->nom)
5. $this->assertFalse($membre->can('deleteAny', FactureAchat::class), $contexte->nom)
6. $this->assertThrows(fn () => app(CreerFactureAchatAction::class)->handle($membre, $fournisseur, [['produit_id' => $produit->id, 'quantite' => 2, 'prix_unitaire_ht' => 5],], ['date_facture' => '2026-01-15']), AuthorizationException::class,)
7. $this->assertSame($avant, $this->instantaneDesTables('factures_achat', 'lignes_achat', 'taux_factures_achat', 'pieces_fournisseur', 'journal_audit'))
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
