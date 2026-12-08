# `tests/Unit/EmpreintesDesFixturesTest.php`

- **Sort du fichier** : garder
- **Module** : 11 (2)
- **Objet** : Calculs et dessin des cartes du tableau de bord.
- **Tests** : 2 ; **assertions** (développées dans les aides) : 2 ; sorts : garder 2

## `test_le_releve_de_la_maquette_est_fige`

- **Ligne** : 23
- **Sort** : garder
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `EMPREINTE_DE_LA_VERITE`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (1) :

~~~~~
1. $this->assertSame(self::EMPREINTE_DE_LA_VERITE, hash_file('sha256', LectureDesFixtures::chemin('verite.json')), 'Une fixture de la carte a changé : la maquette validée et ses jeux sont figés.')
~~~~~

## `test_les_jeux_au_hasard_sont_figes`

- **Ligne** : 28
- **Sort** : garder
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `EMPREINTE_DES_JEUX_AU_HASARD`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (1) :

~~~~~
1. $this->assertSame(self::EMPREINTE_DES_JEUX_AU_HASARD, hash_file('sha256', LectureDesFixtures::chemin('jeux-au-hasard.json')), 'Une fixture de la carte a changé : la maquette validée et ses jeux sont figés.')
~~~~~
