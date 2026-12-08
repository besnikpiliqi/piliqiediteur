# `tests/Feature/TableauDeBord/SvgDeLEcartDesPrixDAchatTest.php`

- **Sort du fichier** : garder
- **Module** : 11 (8)
- **Objet** : Tableau de bord et graphiques.
- **Tests** : 8 ; **assertions** (développées dans les aides) : 44 ; sorts : garder 8

## `test_chaque_colonne_porte_le_clic_entree_et_espace_qui_placent_son_rang_sans_appeler_le_serveur`

- **Ligne** : 29
- **Sort** : garder
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (10) :

~~~~~
1. $this->assertCount(12, $colonnes)
2. $this->assertSame("mois = {$rang}", $colonne->getAttribute('x-on:click'))
3. $this->assertSame("mois = {$rang}", $colonne->getAttribute('x-on:keydown.enter.prevent'))
4. $this->assertSame("mois = {$rang}", $colonne->getAttribute('x-on:keydown.space.prevent'))
5. $this->assertSame('button', $colonne->getAttribute('role'))
6. $this->assertSame('0', $colonne->getAttribute('tabindex'))
7. $this->assertSame($rang === 5 ? 'true' : 'false', $colonne->getAttribute('aria-pressed'), 'Le dessin est écrit pour le mois de départ.')
8. $this->assertSame(12, substr_count($svg, 'x-on:click='), 'Seules les douze colonnes sont des gestes.')
9. $this->assertStringNotContainsString('wire:', $svg, 'Choisir un mois n\'appelle jamais le serveur.')
10. $this->assertStringNotContainsString('$wire', $svg)
~~~~~

## `test_chaque_attribut_que_le_choix_du_mois_change_est_lie_au_rang_de_sa_colonne`

- **Ligne** : 56
- **Sort** : garder
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (8) :

~~~~~
1. $this->assertSame($choisi."'true' : 'false'", $colonne->getAttribute('x-bind:aria-pressed'))
2. $this->assertCount(1, $etiquette)
3. $this->assertSame($choisi."'700' : '400'", $etiquette[0]->getAttribute('x-bind:font-weight'))
4. $this->assertSame($choisi."'var(--texte)' : 'var(--doux)'", $etiquette[0]->getAttribute('x-bind:fill'))
5. $this->assertSame($rang === 5 ? '700' : '400', $etiquette[0]->getAttribute('font-weight'))
6. $this->assertSame($choisi."'var(--texte)' : 'transparent'", $focus[0]->getAttribute('x-bind:stroke'))
7. $this->assertSame($rang === 5 ? 'var(--texte)' : 'transparent', $focus[0]->getAttribute('stroke'))
8. $this->assertSame($liees, substr_count($svg, 'x-bind:'), 'Aucun autre attribut n\'est lié au choix du mois.')
~~~~~

## `test_une_valeur_liee_est_une_chaine_javascript_protegee`

- **Ligne** : 90
- **Sort** : garder
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (3) :

~~~~~
1. $this->assertStringNotContainsString('<c>', $svg)
2. $this->assertSame("mois === 0 ? 'l\\'un\\\\' : 'b\"<c>'", $this->elements($svg, '//g')[0]->getAttribute('x-bind:data-nom'))
3. $this->assertSame("mois === 0 ? 'a' : 'b'", $this->elements($svg, '//g/rect')[0]->getAttribute('x-bind:stroke'))
~~~~~

## `test_le_cadre_le_role_et_le_libelle_du_dessin_sont_ceux_de_la_maquette`

- **Ligne** : 104
- **Sort** : garder
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (5) :

~~~~~
1. $this->assertSame('0 0 520 270', $racine->getAttribute('viewBox') ?: $racine->getAttribute('viewbox'))
2. $this->assertSame('group', $racine->getAttribute('role'))
3. $this->assertSame('Écart des prix d\'achat sur douze mois', $racine->getAttribute('aria-label'))
4. $this->assertSame('graphique', $racine->getAttribute('data-ecart'))
5. $this->assertSame(SvgDeLEcartDesPrixDAchat::CLASSE, $racine->getAttribute('class'))
~~~~~

## `test_un_jeu_sans_aucun_ecart_n_ecrit_aucun_nan_et_garde_les_colonnes_et_les_etiquettes`

- **Ligne** : 123
- **Sort** : garder
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (7) :

~~~~~
1. $this->assertStringContainsString('NaN', json_encode($arbre, JSON_THROW_ON_ERROR), 'Le dessin de la maquette a bien des positions illisibles.')
2. $this->assertStringNotContainsString('NaN', $svg)
3. $this->assertCount(0, $this->elements($svg, '//line'))
4. $this->assertCount(0, $this->elements($svg, '//polygon'))
5. $this->assertCount(12, $this->elements($svg, '//g'))
6. $this->assertCount(12, $this->elements($svg, '//g/rect[@fill="transparent"]'), 'La zone cliquable de chaque colonne n\'a aucune position illisible.')
7. $this->assertSame(['déc.', 'janv.', 'févr.', 'mars', 'avr.', 'mai', 'juin', 'juil.', 'août', 'sept.', 'oct.', 'nov.'], array_map(fn (DOMElement $texte): string => (string) $texte->textContent, $this->elements($svg, '//g/text[@font-size="12"][@text-anchor="middle"][@y="258"]')),)
~~~~~

## `test_chaque_attribut_et_chaque_texte_sont_echappes`

- **Ligne** : 148
- **Sort** : garder
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (5) :

~~~~~
1. $this->assertStringNotContainsString('<script', $svg)
2. $this->assertStringContainsString('data-nom="&quot;&gt;&lt;script&gt;alert(1)&lt;/script&gt;"', $svg)
3. $this->assertStringContainsString('&lt;/text&gt;&lt;script&gt;alert(2)&lt;/script&gt; &amp; « x »</text>', $svg)
4. $this->assertStringContainsString('aria-label="Écart &quot;des&quot; &lt;prix&gt; d&#039;achat"', $svg)
5. $this->assertCount(1, $this->elements($svg, '//text'))
~~~~~

## `test_un_element_dont_un_attribut_est_illisible_n_est_pas_ecrit_avec_ses_enfants`

- **Ligne** : 167
- **Sort** : garder
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (5) :

~~~~~
1. $this->assertCount(0, $this->elements($svg, '//line'))
2. $this->assertCount(0, $this->elements($svg, '//polygon'))
3. $this->assertCount(1, $this->elements($svg, '//g'))
4. $this->assertCount(1, $this->elements($svg, '//g/rect'))
5. $this->assertSame('mois = 1', $this->elements($svg, '//g')[0]->getAttribute('x-on:click'), 'Le rang d\'une colonne est celui de son mois, même quand la colonne qui la précède n\'est pas écrite.')
~~~~~

## `test_les_attributs_de_la_maquette_precedent_ceux_de_la_grille`

- **Ligne** : 189
- **Sort** : garder
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (1) :

~~~~~
1. $this->assertSame(['class', 'tabindex', 'role', 'aria-label', 'aria-pressed', 'x-on:click', 'x-on:keydown.enter.prevent', 'x-on:keydown.space.prevent', 'x-bind:aria-pressed'], array_keys(iterator_to_array($colonne->attributes ?? [])))
~~~~~
