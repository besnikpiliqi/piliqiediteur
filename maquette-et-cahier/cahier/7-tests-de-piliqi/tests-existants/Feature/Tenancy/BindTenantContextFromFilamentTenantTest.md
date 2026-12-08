# `tests/Feature/Tenancy/BindTenantContextFromFilamentTenantTest.php`

- **Sort du fichier** : adapter
- **Module** : 1 (1)
- **Objet** : Sociétés, établissements, panneaux et isolation.
- **Tests** : 1 ; **assertions** (développées dans les aides) : 6 ; sorts : adapter 1

## `test_la_requete_lit_les_donnees_du_magasin_de_son_url`

- **Ligne** : 20
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/OuvrirUnEspaceTest` · `test_etablissement_non_ouvrable_introuvable`
- **Données de départ** : fabriques : `User`, `Client` ; aides : `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($proprietaireA)`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A10 : le texte vérifié devient le message du catalogue de la maquette, celui de l'entrée du cahier (`messages-fr.json`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
3. $reponse->assertSee('Client de la boutique A')
4. ->assertDontSee('Client de la boutique B')
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
