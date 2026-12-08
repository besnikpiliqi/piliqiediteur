# `tests/Unit/CouleursLisiblesTest.php`

- **Sort du fichier** : adapter
- **Module** : tests généraux (3)
- **Objet** : Contraste AA des couleurs des écrans.
- **Tests** : 3 ; **assertions** (développées dans les aides) : 16 ; sorts : adapter 1, garder 2

## `test_chaque_couleur_d_un_panneau_se_lit_dans_les_deux_modes`

- **Ligne** : 39
- **Sort** : adapter
- **Module** : tests généraux
- **Clé** : `tests/Unit/Ecrans/CouleursLisiblesTest` · `test_chaque_couleur_passe_le_contraste_aa`
- **Données de départ** : préparation : DataProvider ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `BLANC`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertSame([50, 100, 200, 300, 400, 500, 600, 700, 800, 900, 950], array_keys($palette), $nom)
2. $this->assertGreaterThanOrEqual(CouleursLisibles::SEUIL, CouleursLisibles::rapport($palette[500], self::BLANC), $nom.' : texte blanc sur la teinte 500')
3. $this->assertGreaterThanOrEqual(CouleursLisibles::SEUIL, CouleursLisibles::rapport($palette[600], self::BLANC), $nom.' : texte blanc sur la teinte 600')
4. $this->assertGreaterThanOrEqual(CouleursLisibles::SEUIL, CouleursLisibles::rapport($palette[600], $palette[50]), $nom.' : teinte 600 sur la teinte 50')
5. $this->assertGreaterThanOrEqual(CouleursLisibles::SEUIL, CouleursLisibles::rapport($palette[600], Color::Zinc[100]), $nom.' : teinte 600 sur le gris 100')
6. $this->assertGreaterThanOrEqual(CouleursLisibles::SEUIL, CouleursLisibles::rapport($palette[400], Color::Zinc[900]), $nom.' : teinte 400 sur le gris 900 du mode sombre')
7. $this->assertGreaterThanOrEqual(CouleursLisibles::SEUIL, CouleursLisibles::rapport($palette[400], CouleursLisibles::dessus($palette[400], 0.1, Color::Zinc[800])), $nom.' : teinte 400 sur sa pastille du mode sombre')
~~~~~

## `test_une_palette_garde_ses_teintes_et_change_seulement_les_teintes_400_500_et_600_qui_ne_se_lisent_pas`

- **Ligne** : 56
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Unit/Ecrans/CouleursLisiblesTest` · `test_chaque_couleur_passe_le_contraste_aa`
- **Entrée à créer** : `tests/Unit/CouleursLisiblesTest` · `test_une_palette_garde_ses_teintes_et_change_seulement_les_teintes_400_500_et_600_qui_ne_se_lisent_pas` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (6) :

~~~~~
1. $this->assertSame([Color::Emerald[700], Color::Emerald[700]], [$vert[500], $vert[600]])
2. $this->assertSame([Color::Indigo[600], Color::Indigo[600]], [$indigo[500], $indigo[600]])
3. $this->assertSame(Color::Emerald[400], $vert[400])
4. $this->assertSame(Color::Indigo[300], $indigo[400])
5. $this->assertSame(Color::Emerald[50], $vert[50])
6. $this->assertSame(Color::Emerald[700], $vert[700])
~~~~~

## `test_le_rapport_de_contraste_suit_wcag`

- **Ligne** : 69
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Unit/Ecrans/CouleursLisiblesTest` · `test_chaque_couleur_passe_le_contraste_aa`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `BLANC`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (3) :

~~~~~
1. $this->assertSame(21.0, round(CouleursLisibles::rapport('0, 0, 0', self::BLANC), 2))
2. $this->assertSame(1.0, CouleursLisibles::rapport(self::BLANC, self::BLANC))
3. $this->assertSame(4.54, round(CouleursLisibles::rapport('118, 118, 118', self::BLANC), 2))
~~~~~
