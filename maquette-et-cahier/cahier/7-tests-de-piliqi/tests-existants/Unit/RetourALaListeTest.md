# `tests/Unit/RetourALaListeTest.php`

- **Sort du fichier** : garder
- **Module** : 1 (2)
- **Objet** : Retour à la liste après chaque enregistrement.
- **Tests** : 2 ; **assertions** (développées dans les aides) : 3 ; sorts : garder 2

## `test_chaque_page_de_creation_ou_de_modification_revient_a_la_liste_de_sa_ressource`

- **Ligne** : 18
- **Sort** : garder
- **Module** : 1
- **Clé** : `tests/Browser/Coquille/RetourALaListeTest` · `test_apres_chaque_enregistrement_retour_a_la_liste`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (2) :

~~~~~
1. $this->assertNotEmpty($pages, 'Aucune page de création ni de modification trouvée.')
2. $this->assertSame([], $fautes)
~~~~~

## `test_revenir_a_la_liste_mene_a_l_index_de_la_ressource`

- **Ligne** : 47
- **Sort** : garder
- **Module** : 1
- **Clé** : `tests/Browser/Coquille/RetourALaListeTest` · `test_apres_chaque_enregistrement_retour_a_la_liste`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (1) :

~~~~~
1. $this->assertMatchesRegularExpression('/function getRedirectUrl\(\): string\s*\{\s*return [^;]*static::getResource\(\)::getUrl\(\'index\'\)/s', $code)
~~~~~
