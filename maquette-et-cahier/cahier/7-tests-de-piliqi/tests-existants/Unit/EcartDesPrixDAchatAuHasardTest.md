# `tests/Unit/EcartDesPrixDAchatAuHasardTest.php`

- **Sort du fichier** : garder
- **Module** : 11 (2)
- **Objet** : Calculs et dessin des cartes du tableau de bord.
- **Tests** : 2 ; **assertions** (développées dans les aides) : 6 ; sorts : garder 2

## `test_les_jeux_sont_les_quarante_de_la_graine_trente_six`

- **Ligne** : 39
- **Sort** : garder
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (4) :

~~~~~
1. $this->assertSame(36, $fichier['graine'])
2. $this->assertCount(40, $fichier['jeux'])
3. $this->assertSame(range(0, 11), array_map(fn (array $jeu): int => $jeu['forme'] - 1, array_slice($fichier['jeux'], 0, 12)))
4. $this->assertCount(13, $jeu['empreintes'])
~~~~~

## `test_les_treize_lectures_ont_les_empreintes_de_la_reference`

- **Ligne** : 53
- **Sort** : garder
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : préparation : DataProvider ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (2) :

~~~~~
1. $this->assertSame($jeu['empreintes'][$mois], LectureDesFixtures::empreinte(LectureDesFixtures::avecLesBoutonsDeLaMaquette(TextesDeLEcartDesPrixDAchat::lecture($calcul, TextesDeLEcartDesPrixDAchat::AFFICHAGE_PAR_MOIS, $mois))), "Jeu {$numero}, affichage par mois, mois {$mois} : la lecture diffère de la référence.",)
2. $this->assertSame($jeu['empreintes'][12], LectureDesFixtures::empreinte(LectureDesFixtures::avecLesBoutonsDeLaMaquette(TextesDeLEcartDesPrixDAchat::lecture($calcul, TextesDeLEcartDesPrixDAchat::AFFICHAGE_SUR_DOUZE_MOIS, 11))), "Jeu {$numero}, affichage des 12 mois : la lecture diffère de la référence.",)
~~~~~
