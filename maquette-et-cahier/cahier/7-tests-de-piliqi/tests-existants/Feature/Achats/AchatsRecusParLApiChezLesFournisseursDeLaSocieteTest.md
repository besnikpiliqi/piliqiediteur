# `tests/Feature/Achats/AchatsRecusParLApiChezLesFournisseursDeLaSocieteTest.php`

- **Sort du fichier** : adapter
- **Module** : 5 (2)
- **Objet** : Achats, avoirs des fournisseurs et stock.
- **Tests** : 2 ; **assertions** (développées dans les aides) : 14 ; sorts : adapter 2

## `test_un_achat_recu_par_l_api_chez_un_fournisseur_cree_dans_un_autre_magasin_de_la_societe_se_valide`

- **Ligne** : 54
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Produit` ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `fournisseurCreeDans()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `->set($this->lyon2)` ; `app(CreerFactureAchatAction::class)` ; `->handle(self::auteur(), $fournisseur, [['produit_id' => $produit->id, 'quantite' => 2, 'prix_unitaire_ht' => 5]], ['source' => SourceFactureAchat::A…` ; `app(ValiderFactureAchatAction::class)` ; `->handle(self::auteur(), $achat)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. $this->assertSame([$fournisseur->id, $this->lyon2->id, SourceFactureAchat::Api], [$achat->fournisseur_id, $achat->magasin_id, $achat->source])
4. $this->assertSame(StatutFactureAchat::Validee, $validee->statut)
5. $this->assertSame($fournisseur->id, $produit->fresh()?->fournisseur_id)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_achat_recu_par_l_api_chez_le_fournisseur_d_une_autre_societe_est_refuse_sans_rien_ecrire`

- **Ligne** : 74
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Produit` ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `fournisseurCreeDans()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun ; constantes lues : `TABLES_DES_ACHATS`.
- **Geste** : `app(TenantContext::class)` ; `->set($this->lyon1)` ; `app(CreerFactureAchatAction::class)` ; `->handle(self::auteur(), $fournisseur, $lignes, ['source' => SourceFactureAchat::Api])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. $this->assertThrows(fn () => $creer($etranger), LogicException::class, Fournisseur::REFUS_AUTRE_SOCIETE)
4. $this->assertThrows(fn () => $creer($etranger), LogicException::class, Fournisseur::REFUS_AUTRE_SOCIETE)
5. $this->assertSame($avant, $this->instantaneDesTables(...self::TABLES_DES_ACHATS))
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
