# `tests/Unit/DessinDeLEcartDesPrixDAchatTest.php`

- **Sort du fichier** : garder
- **Module** : 11 (17)
- **Objet** : Calculs et dessin des cartes du tableau de bord.
- **Tests** : 17 ; **assertions** (développées dans les aides) : 60 ; sorts : garder 17

## `test_l_arbre_est_celui_de_la_maquette_pour_chaque_mois_choisi`

- **Ligne** : 63
- **Sort** : garder
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : préparation : DataProvider ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (2) :

~~~~~
1. $this->assertNull($ecart, 'Premier écart avec le dessin de la maquette : '.$ecart)
2. $this->assertSame($attendu, $obtenu)
~~~~~

## `test_ce_que_le_choix_d_un_mois_change_est_ce_qui_differe_d_un_etat_a_l_autre_de_la_maquette`

- **Ligne** : 81
- **Sort** : garder
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (2) :

~~~~~
1. $this->assertCount(12, $variations)
2. $this->assertSame($attendu, $colonne, "Colonne {$rang}.")
~~~~~

## `test_ce_que_le_choix_change_dans_une_colonne_est_aria_pressed_le_cadre_et_l_etiquette_du_mois`

- **Ligne** : 111
- **Sort** : garder
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (2) :

~~~~~
1. $this->assertSame(['aria-pressed' => ['choisi' => 'true', 'autre' => 'false']], $colonne['a'])
2. $this->assertSame([3 => ['stroke' => ['choisi' => 'var(--texte)', 'autre' => 'transparent']], 5 => ['font-weight' => ['choisi' => '700', 'autre' => '400'], 'fill' => ['choisi' => 'var(--texte)', 'autre' => 'var(--doux)']],], $colonne['f'], 'Le cadre (quatrième élément) et l\'étiquette (sixième) sont les deux seuls éléments qui changent.')
~~~~~

## `test_ecrire_une_seule_colonne_rend_celle_du_dessin_entier_sans_les_graduations`

- **Ligne** : 127
- **Sort** : garder
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (1) :

~~~~~
1. $this->assertSame([$colonnes[$rang]], DessinDeLEcartDesPrixDAchat::noeuds($calcul, $rang, $rang), "Colonne {$rang}.")
~~~~~

## `test_aucun_mois_choisi_ne_met_aucune_colonne_en_valeur`

- **Ligne** : 139
- **Sort** : garder
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (1) :

~~~~~
1. $this->assertSame(array_fill(0, 12, 'false'), array_map(fn (array $colonne): string => $colonne['a']['aria-pressed'], $colonnes))
~~~~~

## `test_les_graduations_de_la_maquette`

- **Ligne** : 147
- **Sort** : garder
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `MOINS`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (7) :

~~~~~
1. $this->assertSame('line', $ligne['t'])
2. $this->assertSame(['x1' => '58', 'x2' => '510', 'y1' => $yLigne, 'y2' => $yLigne, 'stroke' => $couleur, 'stroke-width' => $epaisseur], $ligne['a'])
3. $this->assertSame('text', $legende['t'])
4. $this->assertSame(['x' => '50', 'y' => $yTexte, 'text-anchor' => 'end', 'font-size' => '12', 'fill' => 'var(--doux)'], $legende['a'])
5. $this->assertSame($texte, $legende['x'])
6. $this->assertSame('g', $noeuds[12]['t'])
7. $this->assertCount(12 + 12, $noeuds)
~~~~~

## `test_une_colonne_a_ses_elements_dans_l_ordre_de_la_maquette`

- **Ligne** : 174
- **Sort** : garder
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `INSECABLE`, `MOINS`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (10) :

~~~~~
1. $this->assertSame(['class' => 'colonne', 'tabindex' => '0', 'role' => 'button', 'aria-label' => 'déc. 2025 : hausses +8,65'.self::INSECABLE.'€, baisses '.self::MOINS.'13,22'.self::INSECABLE.'€, total '.self::MOINS.'4,57'.self::INSECABLE.'€', 'aria-pressed' => 'true'], $colonne['a'],)
2. $this->assertNull($colonne['x'])
3. $this->assertSame(['rect', 'rect', 'rect', 'rect', 'polygon', 'text'], array_column($colonne['f'], 't'))
4. $this->assertSame(['x' => '58', 'y' => '14', 'width' => '37.666666666666664', 'height' => '222', 'fill' => 'transparent'], $colonne['f'][0]['a'])
5. $this->assertSame(['x' => '65.91', 'y' => '108.79400000000001', 'width' => '21.846666666666664', 'height' => '38.40599999999998', 'rx' => '3', 'fill' => 'var(--plus)'], $colonne['f'][1]['a'])
6. $this->assertSame(['x' => '65.91', 'y' => '147.2', 'width' => '21.846666666666664', 'height' => '58.696799999999996', 'rx' => '3', 'fill' => 'var(--moins)'], $colonne['f'][2]['a'])
7. $this->assertSame(['class' => 'focus', 'x' => '63.91', 'y' => '106.79400000000001', 'width' => '25.846666666666664', 'height' => '101.10279999999997', 'rx' => '4', 'fill' => 'none', 'stroke' => 'var(--texte)', 'stroke-width' => '2'], $colonne['f'][3]['a'])
8. $this->assertSame(['points' => '76.83333333333333,161.9908 82.33333333333333,167.4908 76.83333333333333,172.9908 71.33333333333333,167.4908', 'fill' => 'var(--texte)', 'stroke' => 'var(--carte)', 'stroke-width' => '1.5'], $colonne['f'][4]['a'])
9. $this->assertSame(['x' => '76.83333333333333', 'y' => '258', 'text-anchor' => 'middle', 'font-size' => '12', 'font-weight' => '700', 'fill' => 'var(--texte)'], $colonne['f'][5]['a'])
10. $this->assertSame('déc.', $colonne['f'][5]['x'])
~~~~~

## `test_seul_le_mois_choisi_a_son_cadre_son_etiquette_en_gras_et_aria_pressed`

- **Ligne** : 194
- **Sort** : garder
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (5) :

~~~~~
1. $this->assertCount(12, $colonnes)
2. $this->assertSame($attendu, $pressees)
3. $this->assertSame($rang === $choisi ? '700' : '400', $etiquette['a']['font-weight'])
4. $this->assertSame($rang === $choisi ? 'var(--texte)' : 'var(--doux)', $etiquette['a']['fill'])
5. $this->assertSame($rang === $choisi ? 'var(--texte)' : 'transparent', $element['a']['stroke'])
~~~~~

## `test_le_mois_sans_achat_a_un_tiret_et_ni_barre_ni_cadre_ni_losange`

- **Ligne** : 220
- **Sort** : garder
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (5) :

~~~~~
1. $this->assertSame('août 2026 : aucun achat', $colonne['a']['aria-label'])
2. $this->assertSame(['rect', 'text', 'text'], array_column($colonne['f'], 't'))
3. $this->assertSame('—', $colonne['f'][1]['x'])
4. $this->assertSame(['x' => '378.1666666666667', 'y' => '139.2', 'text-anchor' => 'middle', 'font-size' => '12', 'fill' => 'var(--doux)'], $colonne['f'][1]['a'])
5. $this->assertSame('août', $colonne['f'][2]['x'])
~~~~~

## `test_un_mois_sans_hausses_n_a_pas_de_barre_orange_et_sans_baisses_pas_de_barre_verte`

- **Ligne** : 231
- **Sort** : garder
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (4) :

~~~~~
1. $this->assertSame([], array_filter($fevrier, fn (array $a): bool => ($a['fill'] ?? '') === 'var(--moins)'))
2. $this->assertCount(1, array_filter($fevrier, fn (array $a): bool => ($a['fill'] ?? '') === 'var(--plus)'))
3. $this->assertSame([], array_filter($mai, fn (array $a): bool => ($a['fill'] ?? '') === 'var(--plus)'))
4. $this->assertCount(1, array_filter($mai, fn (array $a): bool => ($a['fill'] ?? '') === 'var(--moins)'))
~~~~~

## `test_un_mois_ou_l_on_a_achete_sans_achat_comparable_garde_son_libelle_a_zero_et_un_tiret`

- **Ligne** : 244
- **Sort** : garder
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `INSECABLE`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (3) :

~~~~~
1. $this->assertSame('févr. 2026 : hausses 0,00'.self::INSECABLE.'€, baisses 0,00'.self::INSECABLE.'€, total 0,00'.self::INSECABLE.'€', $colonne['a']['aria-label'])
2. $this->assertSame(['rect', 'text', 'text'], array_column($colonne['f'], 't'))
3. $this->assertSame('—', $colonne['f'][1]['x'])
~~~~~

## `test_une_barre_a_au_moins_deux_de_hauteur`

- **Ligne** : 256
- **Sort** : garder
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (2) :

~~~~~
1. $this->assertSame('var(--plus)', $barre['a']['fill'])
2. $this->assertSame('2', $barre['a']['height'])
~~~~~

## `test_un_jeu_sans_hausse_ni_baisse_donne_des_positions_nan_comme_la_maquette`

- **Ligne** : 271
- **Sort** : garder
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (8) :

~~~~~
1. $this->assertSame('line', $noeuds[0]['t'])
2. $this->assertSame(['x1' => '58', 'x2' => '510', 'y1' => 'NaN', 'y2' => 'NaN', 'stroke' => 'var(--doux)', 'stroke-width' => '1.5'], $noeuds[0]['a'])
3. $this->assertSame(['x' => '50', 'y' => 'NaN', 'text-anchor' => 'end', 'font-size' => '12', 'fill' => 'var(--doux)'], $noeuds[1]['a'])
4. $this->assertSame('0 €', $noeuds[1]['x'])
5. $this->assertCount(2 + 12, $noeuds)
6. $this->assertSame('déc. 2025 : aucun achat', $colonne['a']['aria-label'])
7. $this->assertSame('NaN', $colonne['f'][1]['a']['y'])
8. $this->assertSame('déc.', $colonne['f'][2]['x'])
~~~~~

## `test_des_achats_comparables_tous_au_meme_prix_donnent_des_positions_nan_mais_gardent_leur_cadre_et_leur_losange`

- **Ligne** : 287
- **Sort** : garder
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (3) :

~~~~~
1. $this->assertSame(['rect', 'rect', 'polygon', 'text'], array_column($colonne['f'], 't'))
2. $this->assertSame('NaN', $colonne['f'][1]['a']['y'])
3. $this->assertSame('NaN,NaN NaN,NaN NaN,NaN NaN,NaN', preg_replace('/-?\d[\d.]*/', 'NaN', $colonne['f'][2]['a']['points']))
~~~~~

## `test_le_pas_de_l_axe`

- **Ligne** : 334
- **Sort** : garder
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : préparation : DataProvider ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (1) :

~~~~~
1. $this->assertSame($attendu, DessinDeLEcartDesPrixDAchat::pasDeLAxe($etendue))
~~~~~

## `test_un_jeu_de_vingt_mille_euros_d_etendue_a_au_plus_douze_graduations_et_un_pas_de_la_suite`

- **Ligne** : 339
- **Sort** : garder
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (2) :

~~~~~
1. $this->assertLessThanOrEqual(12, count($graduations))
2. $this->assertSame(['0 €', '+5000 €', '+10000 €', '+15000 €', '+20000 €'], array_column($graduations, 'x'))
~~~~~

## `test_aucun_jeu_ne_depasse_douze_graduations`

- **Ligne** : 350
- **Sort** : garder
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (2) :

~~~~~
1. $this->assertLessThanOrEqual(6, $etendue / $pas)
2. $this->assertLessThanOrEqual(12, (int) ceil($etendue / $pas) + 2, 'Étendue '.$etendue.' : trop de graduations.')
~~~~~
