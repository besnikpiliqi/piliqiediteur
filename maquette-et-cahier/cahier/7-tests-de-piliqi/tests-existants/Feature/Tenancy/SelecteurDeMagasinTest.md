# `tests/Feature/Tenancy/SelecteurDeMagasinTest.php`

- **Sort du fichier** : adapter
- **Module** : 1 (3)
- **Objet** : Sociétés, établissements, panneaux et isolation.
- **Tests** : 3 ; **assertions** (développées dans les aides) : 17 ; sorts : adapter 3

## `test_un_compte_de_membre_n_a_qu_un_magasin`

- **Ligne** : 28
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/OuvrirUnEspaceTest` · `test_ouvre_les_espaces_du_compte`
- **Données de départ** : aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `responsable()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($responsable)`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame([[$lyon->id], [$villeurbanne->id]], [$responsable->getTenants(Filament::getPanel('app'))->modelKeys(), $observateur->getTenants(Filament::getPanel('app'))->modelKeys()])
3. $this->assertFalse($responsable->canAccessTenant($villeurbanne))
4. $this->assertFalse(Filament::getPanel('app')->hasTenantMenu())
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_vendeur_d_un_seul_magasin_ne_voit_que_lui`

- **Ligne** : 42
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Browser/Coquille/OuvrirUnEspaceTest` · `test_passer_de_l_espace_de_la_societe_au_panneau_d_un_etablissement`
- **Données de départ** : aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame([$villeurbanne->id], $vendeur->getTenants(Filament::getPanel('app'))->modelKeys())
3. $this->assertFalse($vendeur->canAccessTenant($lyon))
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_proprietaire_voit_tous_les_magasins_de_sa_societe`

- **Ligne** : 52
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Browser/Coquille/OuvrirUnEspaceTest` · `test_passer_de_l_espace_de_la_societe_au_panneau_d_un_etablissement`
- **Données de départ** : fabriques : `User` ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
3. $this->assertEqualsCanonicalizing([$lyon->id, $villeurbanne->id], $proprietaire->getTenants(Filament::getPanel('app'))->modelKeys())
4. $this->assertFalse($proprietaire->canAccessTenant($ailleurs))
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
