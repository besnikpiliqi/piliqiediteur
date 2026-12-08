# `tests/Unit/MatriceDesDecisionsTest.php`

- **Sort du fichier** : remplacer
- **Module** : tests généraux (8)
- **Objet** : Contrôle de la matrice des décisions : le registre de `cahier/7` et son test (`CahierDesTestsTest`) le reprennent.
- **Tests** : 8 ; **assertions** (développées dans les aides) : 34 ; sorts : remplacer 8

## `test_chaque_partie_de_claude_md_a_ses_regles_et_chaque_regle_nomme_une_partie_qui_existe`

- **Ligne** : 76
- **Sort** : remplacer
- **Module** : tests généraux
- **Clé** : `tests/Unit/Qualite/CahierDesTestsTest` · `test_chaque_entree_d_un_lot_fait_est_ecrite`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `AUTRES_PARTIES`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Reprise** : l'entrée `tests/Unit/Qualite/CahierDesTestsTest` · `test_chaque_entree_d_un_lot_fait_est_ecrite` reprend ce test ; ses assertions y sont portées, ou listées au compte rendu de l'état des lieux pour y être écrites.
- **Assertions** (2) :

~~~~~
1. $this->assertSame([], array_values(array_diff($parties, $nommees)), 'Parties de CLAUDE.md sans règle dans la matrice.')
2. $this->assertSame([], array_values(array_diff($nommees, $parties)), 'Règles qui nomment une partie absente de CLAUDE.md.')
~~~~~

## `test_chaque_regle_nomme_au_moins_un_test_et_chaque_test_nomme_existe`

- **Ligne** : 86
- **Sort** : remplacer
- **Module** : tests généraux
- **Clé** : `tests/Unit/Qualite/CahierDesTestsTest` · `test_chaque_entree_d_un_lot_fait_est_ecrite`
- **Entrée à créer** : `tests/Unit/MatriceDesDecisionsTest` · `test_chaque_regle_nomme_au_moins_un_test_et_chaque_test_nomme_existe` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Reprise** : l'entrée `tests/Unit/Qualite/CahierDesTestsTest` · `test_chaque_entree_d_un_lot_fait_est_ecrite` reprend ce test ; ses assertions y sont portées, ou listées au compte rendu de l'état des lieux pour y être écrites.
- **Assertions** (1) :

~~~~~
1. $this->assertSame([], $fautes)
~~~~~

## `test_chaque_decision_renvoie_a_ses_regles_ou_dit_pourquoi_aucun_test_ne_la_porte`

- **Ligne** : 109
- **Sort** : remplacer
- **Module** : tests généraux
- **Clé** : `tests/Unit/Qualite/CahierDesTestsTest` · `test_chaque_test_a_son_entree_dans_le_cahier`
- **Entrée à créer** : `tests/Unit/MatriceDesDecisionsTest` · `test_chaque_decision_renvoie_a_ses_regles_ou_dit_pourquoi_aucun_test_ne_la_porte` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `SOURCE_DE_L_ONGLET`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Reprise** : l'entrée `tests/Unit/Qualite/CahierDesTestsTest` · `test_chaque_test_a_son_entree_dans_le_cahier` reprend ce test ; ses assertions y sont portées, ou listées au compte rendu de l'état des lieux pour y être écrites.
- **Assertions** (1) :

~~~~~
1. $this->assertSame([], $fautes)
~~~~~

## `test_les_decisions_de_claude_de_l_onglet_y_sont_toutes_et_aucune_n_attend`

- **Ligne** : 129
- **Sort** : remplacer
- **Module** : tests généraux
- **Clé** : `tests/Unit/Qualite/CahierDesTestsTest` · `test_chaque_test_a_son_entree_dans_le_cahier`
- **Entrée à créer** : `tests/Unit/MatriceDesDecisionsTest` · `test_les_decisions_de_claude_de_l_onglet_y_sont_toutes_et_aucune_n_attend` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `SOURCE_DE_L_ONGLET`, `QUESTION_A_TRANCHER`, `DECISIONS_DE_L_ONGLET`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Reprise** : l'entrée `tests/Unit/Qualite/CahierDesTestsTest` · `test_chaque_test_a_son_entree_dans_le_cahier` reprend ce test ; ses assertions y sont portées, ou listées au compte rendu de l'état des lieux pour y être écrites.
- **Assertions** (4) :

~~~~~
1. $this->assertCount(self::DECISIONS_DE_L_ONGLET, $decisions)
2. $this->assertSame([], array_values($malNumerotees))
3. $this->assertSame([], array_keys($quiAttendent))
4. $this->assertSame([], array_keys($sansEtapeNiLot))
~~~~~

## `test_une_decision_remplacee_en_partie_garde_ses_regles_et_une_question_a_trancher_se_dit`

- **Ligne** : 148
- **Sort** : remplacer
- **Module** : tests généraux
- **Clé** : `tests/Unit/Qualite/CahierDesTestsTest` · `test_chaque_test_a_son_entree_dans_le_cahier`
- **Entrée à créer** : `tests/Unit/MatriceDesDecisionsTest` · `test_une_decision_remplacee_en_partie_garde_ses_regles_et_une_question_a_trancher_se_dit` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Reprise** : l'entrée `tests/Unit/Qualite/CahierDesTestsTest` · `test_chaque_test_a_son_entree_dans_le_cahier` reprend ce test ; ses assertions y sont portées, ou listées au compte rendu de l'état des lieux pour y être écrites.
- **Assertions** (14) :

~~~~~
1. $this->assertSame([], $controler(['regles' => ['une.regle']]))
2. $this->assertSame([], $controler(['a_venir' => 'Étape 2.']))
3. $this->assertSame([], $controler(['regles' => ['une.regle'], 'remplacee' => 'Remplacée en partie par B7.']))
4. $this->assertSame([], $controler(['regles' => ['une.regle'], 'remplacee' => 'Remplacée en partie par B7.', 'a_trancher' => 'Question proposée à l\'éditeur.']))
5. $this->assertSame([], $controler(['a_trancher' => 'Question proposée à l\'éditeur.']))
6. $this->assertSame(['source › 1 : seule une décision remplacée en partie garde des règles avec une raison sans test'], $controler(['regles' => ['une.regle'], 'a_venir' => 'Étape 2.']))
7. $this->assertSame(['source › 1 : il faut des règles, une raison sans test ou une question à trancher'], $controler([]))
8. $this->assertSame(['source › 1 : plusieurs raisons sans test'], $controler(['remplacee' => 'Par B7.', 'a_venir' => 'Étape 2.']))
9. $this->assertSame(['source › 1 : raison « a_trancher » sans texte'], $controler(['regles' => ['une.regle'], 'a_trancher' => ' ']))
10. $this->assertSame(['source › 1 : règle inconnue « une.autre »'], $controler(['regles' => ['une.autre']]))
11. $this->assertSame([], $controlerDansLOnglet(['regles' => ['une.regle'], 'a_venir' => 'Étape 2 : la part qui reste.']))
12. $this->assertSame([], $controlerDansLOnglet(['regles' => ['une.regle'], 'remplacee' => 'Remplacée en partie par T2.']))
13. $this->assertSame(['onglet › T1 : seule une décision remplacée ou appliquée en partie garde des règles avec une raison sans test'], $controlerDansLOnglet(['regles' => ['une.regle'], 'hors_logiciel' => 'Une démarche.']))
14. $this->assertSame(['onglet › T1 : seule une décision remplacée ou appliquée en partie garde des règles avec une raison sans test', 'onglet › T1 : plusieurs raisons sans test'], $controlerDansLOnglet(['regles' => ['une.regle'], 'remplacee' => 'Par T2.', 'a_venir' => 'Étape 2.']))
~~~~~

## `test_la_lecture_des_references_trouve_les_tests_et_refuse_ceux_qui_n_existent_pas`

- **Ligne** : 175
- **Sort** : remplacer
- **Module** : tests généraux
- **Clé** : `tests/Unit/Qualite/CahierDesTestsTest` · `test_chaque_test_a_son_entree_dans_le_cahier`
- **Entrée à créer** : `tests/Unit/MatriceDesDecisionsTest` · `test_la_lecture_des_references_trouve_les_tests_et_refuse_ceux_qui_n_existent_pas` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Reprise** : l'entrée `tests/Unit/Qualite/CahierDesTestsTest` · `test_chaque_test_a_son_entree_dans_le_cahier` reprend ce test ; ses assertions y sont portées, ou listées au compte rendu de l'état des lieux pour y être écrites.
- **Assertions** (7) :

~~~~~
1. $this->assertTrue(self::referenceExiste('tests/Unit/MatriceDesDecisionsTest.php::test_chaque_regle_nomme_au_moins_un_test_et_chaque_test_nomme_existe'))
2. $this->assertTrue(self::referenceExiste('tests/Browser/InventaireDesActionsTest.php › chaque action déclarée dans le code figure dans l’inventaire'))
3. $this->assertFalse(self::referenceExiste('tests/Unit/MatriceDesDecisionsTest.php::test_qui_n_existe_pas'))
4. $this->assertFalse(self::referenceExiste('tests/Unit/MatriceDesDecisionsTest.php::test_chaque_regle'))
5. $this->assertFalse(self::referenceExiste('tests/Browser/InventaireDesActionsTest.php › un test qui n’existe pas'))
6. $this->assertFalse(self::referenceExiste('tests/Unit/FichierAbsentTest.php::test_quelque_chose'))
7. $this->assertFalse(self::referenceExiste('tests/Unit/MatriceDesDecisionsTest.php'))
~~~~~

## `test_la_lecture_de_claude_md_trouve_chaque_puce_des_decisions_de_l_editeur`

- **Ligne** : 190
- **Sort** : remplacer
- **Module** : tests généraux
- **Clé** : `tests/Unit/Qualite/CahierDesTestsTest` · `test_chaque_test_a_son_entree_dans_le_cahier`
- **Entrée à créer** : `tests/Unit/MatriceDesDecisionsTest` · `test_la_lecture_de_claude_md_trouve_chaque_puce_des_decisions_de_l_editeur` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Reprise** : l'entrée `tests/Unit/Qualite/CahierDesTestsTest` · `test_chaque_test_a_son_entree_dans_le_cahier` reprend ce test ; ses assertions y sont portées, ou listées au compte rendu de l'état des lieux pour y être écrites.
- **Assertions** (2) :

~~~~~
1. $this->assertSame(['Comptes et équipe', 'Facture électronique (SUPER PDP)'], self::pucesDesDecisions($texte))
2. $this->assertContains('Comptes et équipe', self::pucesDesConsignes())
~~~~~

## `test_aucune_regle_ne_distingue_un_magasin_reel`

- **Ligne** : 218
- **Sort** : remplacer
- **Module** : tests généraux
- **Clé** : `tests/Unit/Qualite/CahierDesTestsTest` · `test_chaque_test_a_son_entree_dans_le_cahier`
- **Entrée à créer** : `tests/Unit/MatriceDesDecisionsTest` · `test_aucune_regle_ne_distingue_un_etablissement_reel` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Reprise** : l'entrée `tests/Unit/Qualite/CahierDesTestsTest` · `test_chaque_test_a_son_entree_dans_le_cahier` reprend ce test ; ses assertions y sont portées, ou listées au compte rendu de l'état des lieux pour y être écrites.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->assertSame(1, preg_match($magasinReel, "dans aucun magasin\n réel :"))
2. $this->assertSame(0, preg_match($magasinReel, 'le magasin réellement ouvert'))
3. $this->assertSame([], $fautes)
~~~~~
