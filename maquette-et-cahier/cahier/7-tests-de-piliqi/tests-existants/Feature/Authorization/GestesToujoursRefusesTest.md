# `tests/Feature/Authorization/GestesToujoursRefusesTest.php`

- **Sort du fichier** : adapter
- **Module** : 6 (1)
- **Objet** : Gestes que personne ne fait sur un document émis.
- **Tests** : 1 ; **assertions** (développées dans les aides) : 4 ; sorts : adapter 1

## `test_aucun_compte_pas_meme_le_proprietaire_ne_fait_ce_geste`

- **Ligne** : 94
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : DataProvider ; aides : `ouvrirUneSociete()`, `proprietaireDe()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `(new ReflectionMethod($politique, $methode))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A6 : le propriétaire vend là où il a coché « Je vends moi-même ici », le refus reste ailleurs (`comptes-et-equipe.md`).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertFalse(app($politique)->{$methode}($compte, ...$fiches), "{$compte->role_societe?->value} : ".class_basename($politique)."::{$methode}")
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
