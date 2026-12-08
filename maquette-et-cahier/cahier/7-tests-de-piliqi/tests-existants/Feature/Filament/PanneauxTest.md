# `tests/Feature/Filament/PanneauxTest.php`

- **Sort du fichier** : adapter
- **Module** : 1 (1)
- **Objet** : Écrans du socle : établissement, équipe, notifications, panneaux.
- **Tests** : 1 ; **assertions** (développées dans les aides) : 7 ; sorts : adapter 1

## `test_aucune_ressource_n_est_ouverte_a_la_recherche_globale`

- **Ligne** : 21
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Browser/Coquille/MenuEtPaletteTest` · `test_menu_selon_les_autorisations_et_les_activites`
- **Entrée à créer** : `tests/Feature/Filament/PanneauxTest` · `test_aucune_ressource_n_est_ouverte_a_la_recherche_globale` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertFalse($ressource::canGloballySearch(), "{$ressource} s'ouvre à la recherche globale.")
3. $this->assertFalse($ressource::canGloballySearch(), "{$ressource} s'ouvre à la recherche globale.")
4. $this->assertContains(EquipeDuMagasinResource::class, $ressources)
5. $this->assertContains(MembreResource::class, $ressources)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
