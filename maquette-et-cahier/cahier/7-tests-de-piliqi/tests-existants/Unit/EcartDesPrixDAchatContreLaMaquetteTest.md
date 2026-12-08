# `tests/Unit/EcartDesPrixDAchatContreLaMaquetteTest.php`

- **Sort du fichier** : garder
- **Module** : 11 (7)
- **Objet** : Calculs et dessin des cartes du tableau de bord.
- **Tests** : 7 ; **assertions** (développées dans les aides) : 25 ; sorts : garder 7

## `test_la_lecture_est_celle_de_la_maquette`

- **Ligne** : 42
- **Sort** : garder
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : préparation : DataProvider ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (2) :

~~~~~
1. $this->assertNull($ecart, 'Premier écart avec la maquette : '.$ecart)
2. $this->assertSame($attendu, $obtenu)
~~~~~

## `test_les_libelles_et_la_periode_sont_ceux_de_la_maquette`

- **Ligne** : 55
- **Sort** : garder
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (4) :

~~~~~
1. $this->assertSame($verite['jeu']['mois'], $calcul['mois'])
2. $this->assertSame($verite['jeu']['court'], $calcul['courts'])
3. $this->assertSame($verite['jeu']['periode'], $calcul['periode'])
4. $this->assertSame(array_column($verite['jeu']['produits'], 'nom'), $calcul['produits'])
~~~~~

## `test_l_exemple_de_l_editeur_donne_ses_lignes_et_sa_note`

- **Ligne** : 66
- **Sort** : garder
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (3) :

~~~~~
1. $this->assertSame($statique['lignesExemple'], $exemple['lignes'])
2. $this->assertSame($statique['noteExemple'], $exemple['note'])
3. $this->assertStringStartsWith("Résultat : +14,00\u{00A0}€ payés en plus", $exemple['note'])
~~~~~

## `test_les_neuf_regles_et_les_textes_de_la_page_sont_ceux_de_la_maquette`

- **Ligne** : 77
- **Sort** : garder
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (8) :

~~~~~
1. $this->assertCount(9, TextesDeLaPageDeLaMaquette::REGLES)
2. $this->assertSame($statique['regles'], TextesDeLaPageDeLaMaquette::REGLES)
3. $this->assertSame($statique['titreRegles'], TextesDeLaPageDeLaMaquette::TITRE_DES_REGLES)
4. $this->assertSame($statique['titrePage'], TextesDeLaPageDeLaMaquette::TITRE_DE_LA_PAGE)
5. $this->assertSame($statique['introduction'], TextesDeLaPageDeLaMaquette::INTRODUCTION_DE_LA_PAGE)
6. $this->assertSame($statique['titreExemple'], TextesDeLaPageDeLaMaquette::TITRE_DE_L_EXEMPLE)
7. $this->assertSame($statique['introExemple'], TextesDeLaPageDeLaMaquette::INTRODUCTION_DE_L_EXEMPLE)
8. $this->assertSame($statique['enteteExemple'], TextesDeLaPageDeLaMaquette::ENTETE_DE_L_EXEMPLE)
~~~~~

## `test_l_etat_de_depart_est_le_dernier_mois_par_mois`

- **Ligne** : 91
- **Sort** : garder
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (6) :

~~~~~
1. $this->assertSame(TextesDeLEcartDesPrixDAchat::AFFICHAGE_PAR_MOIS, $initial['mode'])
2. $this->assertSame(11, $initial['choisi'])
3. $this->assertSame($initial['moisChoisi'], $lecture['moisChoisi'])
4. $this->assertSame($initial['grand'], $lecture['grand']['texte'])
5. $this->assertSame('Écart total du mois : nov. 2026', $lecture['moisChoisi'])
6. $this->assertSame("\u{2212}1,85\u{00A0}€", $lecture['grand']['texte'])
~~~~~

## `test_un_affichage_ou_un_mois_inconnu_est_refuse`

- **Ligne** : 108
- **Sort** : garder
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (1) :

~~~~~
1. $this->expectException(InvalidArgumentException::class)
~~~~~

## `test_un_mois_choisi_hors_de_zero_a_onze_est_refuse`

- **Ligne** : 116
- **Sort** : garder
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (1) :

~~~~~
1. $this->expectException(InvalidArgumentException::class)
~~~~~
