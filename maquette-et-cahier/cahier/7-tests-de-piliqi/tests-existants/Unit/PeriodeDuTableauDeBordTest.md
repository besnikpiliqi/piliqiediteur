# `tests/Unit/PeriodeDuTableauDeBordTest.php`

- **Sort du fichier** : garder
- **Module** : 11 (2)
- **Objet** : Calculs et dessin des cartes du tableau de bord.
- **Tests** : 2 ; **assertions** (développées dans les aides) : 5 ; sorts : garder 2

## `test_le_menu_depend_du_mois_de_fin_d_exercice`

- **Ligne** : 49
- **Sort** : garder
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : préparation : DataProvider ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (1) :

~~~~~
1. $this->assertSame($attendu, array_combine(array_map(fn (PeriodeDuTableauDeBord $periode): string => $periode->value, $menu), array_map(fn (PeriodeDuTableauDeBord $periode): string => $periode->libelle($aujourdhui, $moisDeFin), $menu),))
~~~~~

## `test_un_exercice_retenu_d_une_societe_qui_cloture_en_decembre_se_lit_comme_l_annee_de_la_meme_periode`

- **Ligne** : 59
- **Sort** : garder
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (4) :

~~~~~
1. $this->assertSame($annee, $exercice->pourLaSociete(12))
2. $this->assertSame($exercice->bornes('2026-11-15', 12), $annee->bornes('2026-11-15', 12))
3. $this->assertSame($exercice, $exercice->pourLaSociete(6))
4. $this->assertSame(PeriodeDuTableauDeBord::DouzeDerniersMois, PeriodeDuTableauDeBord::DouzeDerniersMois->pourLaSociete(12))
~~~~~
