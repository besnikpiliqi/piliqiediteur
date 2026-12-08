# `tests/Feature/AccueilTest.php`

- **Sort du fichier** : adapter
- **Module** : 1 (1)
- **Objet** : Page d'accueil du site.
- **Tests** : 1 ; **assertions** (développées dans les aides) : 3 ; sorts : adapter 1

## `test_la_racine_du_site_redirige_vers_le_panneau_des_magasins`

- **Ligne** : 9
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Browser/Coquille/OuvrirUnEspaceTest` · `test_passer_de_l_espace_de_la_societe_au_panneau_d_un_etablissement`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->get('/')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $reponse->assertRedirect(route('filament.app.tenant'))
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
