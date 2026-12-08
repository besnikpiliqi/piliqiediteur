# `tests/Feature/Qualite/OutilDeQualiteTest.php`

- **Sort du fichier** : garder
- **Module** : tests généraux (30)
- **Objet** : Câblage, qualité, recherche et styles communs.
- **Tests** : 30 ; **assertions** (développées dans les aides) : 122 ; sorts : garder 30

## `test_un_depot_monte_sous_app_range_chaque_fichier_dans_sa_partie`

- **Ligne** : 64
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Unit/Qualite/CodeCompletTest` · `test_aucun_raccourci_ni_fonction_vide`
- **Entrée à créer** : `tests/Feature/Qualite/OutilDeQualiteTest` · `test_un_depot_monte_sous_app_range_chaque_fichier_dans_sa_partie` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : préparation : setUp ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->lancer('couverture', $clover)`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (4) :

~~~~~
1. $this->assertSame(0, $code, $sortie)
2. $this->assertStringContainsString('| calculs | 2 | 2 | 100.0 % | 100.0 % |', $sortie)
3. $this->assertStringContainsString('| droits_et_isolation | 2 | 1 | 50.0 % | 50.0 % |', $sortie)
4. $this->assertStringNotContainsString('ecrans_et_socle', $sortie)
~~~~~

## `test_une_partie_qui_a_un_seuil_sans_aucune_ligne_mesuree_fait_echouer_le_controle`

- **Ligne** : 79
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Unit/Qualite/QualiteTest` · `test_seuils_refuse_un_seuil_qui_baisse`
- **Données de départ** : préparation : setUp ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->lancer('couverture', $clover)`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (3) :

~~~~~
1. $this->assertSame(1, $code, $sortie)
2. $this->assertStringContainsString('| droits_et_isolation | 0 | 0 | non mesurée | 50.0 % |', $sortie)
3. $this->assertStringContainsString('non mesurée', $sortie)
~~~~~

## `test_un_rapport_venu_d_un_autre_depot_est_refuse`

- **Ligne** : 92
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Unit/Qualite/QualiteTest` · `test_resume_des_tests_refuse_un_test_saute`
- **Données de départ** : préparation : setUp ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->lancer('couverture', $clover)`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (2) :

~~~~~
1. $this->assertSame(1, $code, $sortie)
2. $this->assertStringContainsString('Fichier hors du dépôt', $sortie)
~~~~~

## `test_le_nouveau_code_d_un_depot_monte_sous_app_retrouve_ses_lignes_changees`

- **Ligne** : 104
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Unit/Qualite/CodeCompletTest` · `test_aucun_raccourci_ni_fonction_vide`
- **Entrée à créer** : `tests/Feature/Qualite/OutilDeQualiteTest` · `test_le_nouveau_code_d_un_depot_monte_sous_app_retrouve_ses_lignes_changees` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : préparation : setUp ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->lancer('nouveau-code', $clover, 'HEAD')`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (2) :

~~~~~
1. $this->assertSame(1, $code, $sortie)
2. $this->assertStringContainsString('app/Domain/Exemple.php:5', $sortie)
~~~~~

## `test_les_fichiers_sensibles_changes_se_nomment_depuis_la_racine_du_depot`

- **Ligne** : 126
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Unit/Qualite/QualiteTest` · `test_seuils_refuse_un_type_en_ligne_ou_un_silence`
- **Entrée à créer** : `tests/Feature/Qualite/OutilDeQualiteTest` · `test_les_fichiers_sensibles_changes_se_nomment_depuis_la_racine_du_depot` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : préparation : setUp ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->lancer('sensibles-changes', 'HEAD~1')`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (2) :

~~~~~
1. $this->assertSame(0, $code, $sortie)
2. $this->assertSame("app/Domain/Facturation/Services/CalculateurLigne.php\napp/Models/User.php\napp/Policies/FacturesPolicy.php\n", $sortie)
~~~~~

## `test_la_ci_donne_a_infection_les_chemins_des_fichiers_sensibles_changes`

- **Ligne** : 156
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Unit/Qualite/QualiteTest` · `test_seuils_refuse_un_type_en_ligne_ou_un_silence`
- **Données de départ** : préparation : setUp ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `CI`.
- **Geste** : `(new RunCommand)`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (4) :

~~~~~
1. $this->assertStringContainsString('fichiers=$(php tests/Qualite/qualite.php sensibles-changes "$BASE")', $etape['run'])
2. $this->assertSame($fichiers, $arguments->getArgument('paths'))
3. $this->assertNull($arguments->getOption('git-diff-filter'))
4. $this->assertFalse($arguments->getOption('git-diff-lines'))
~~~~~

## `test_l_analyse_statique_et_l_analyse_des_flux_passent_a_chaque_envoi`

- **Ligne** : 182
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Unit/Qualite/QualiteTest` · `test_seuils_refuse_un_seuil_qui_baisse`
- **Entrée à créer** : `tests/Feature/Qualite/OutilDeQualiteTest` · `test_l_analyse_statique_et_l_analyse_des_flux_passent_a_chaque_envoi` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : préparation : setUp ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `CI`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (11) :

~~~~~
1. $this->assertArrayHasKey('push', $ci['on'])
2. $this->assertArrayNotHasKey('pull_request', $ci['on'])
3. $this->assertSame([], self::conditionsDesAnalyses((string) file_get_contents(self::CI)))
4. $this->assertStringContainsString('vendor/bin/phpstan analyse', $commandes('analyse'))
5. $this->assertStringContainsString('php tests/Qualite/qualite.php seuils', $commandes('analyse'))
6. $this->assertSame('${{ github.event.before }}', $seuils['env']['BASE'])
7. $this->assertStringContainsString('git cat-file -e "$BASE:tests/Qualite/seuils.json"', $seuils['run'])
8. $this->assertStringContainsString('psalm --taint-analysis', $commandes('flux'))
9. $this->assertStringContainsString('php tests/Qualite/qualite.php flux storage/qualite/psalm.json', $commandes('flux'))
10. $this->assertStringContainsString('php tests/Qualite/qualite.php flux-temoin storage/qualite/psalm-temoin.json', $commandes('flux'))
11. $this->assertSame("github.event_name == 'workflow_dispatch'", $ci['jobs']['couverture']['if'])
~~~~~

## `test_une_condition_ou_un_echec_permis_sur_les_analyses_est_refuse`

- **Ligne** : 209
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Unit/Qualite/QualiteTest` · `test_seuils_refuse_un_seuil_qui_baisse`
- **Données de départ** : préparation : setUp ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `CI`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (7) :

~~~~~
1. $this->assertSame(1, substr_count($ci, $ancre), $ancre)
2. $this->assertSame(["{$tache}, étape « {$etape} » : if"], self::conditionsDesAnalyses($avecUneLigneApres(" - name: {$etape}\n", " if: github.event_name == 'workflow_dispatch'\n")))
3. $this->assertSame(["{$tache}, étape « {$etape} » : continue-on-error"], self::conditionsDesAnalyses($avecUneLigneApres(" - name: {$etape}\n", " continue-on-error: true\n")))
4. $this->assertSame(["{$tache} : if"], self::conditionsDesAnalyses($avecUneLigneApres(" {$tache}:\n", " if: github.event_name == 'workflow_dispatch'\n")))
5. $this->assertSame(["{$tache} : continue-on-error"], self::conditionsDesAnalyses($avecUneLigneApres(" {$tache}:\n", " continue-on-error: true\n")))
6. $this->assertSame(1, substr_count($ci, $cle))
7. $this->assertSame(['flux, étape « Generate app key » : if'], self::conditionsDesAnalyses(str_replace($cle, " - name: Generate app key\n if: false\n run: php artisan key:generate\n\n - name: Psalm\n", $ci)))
~~~~~

## `test_le_temoin_de_l_analyse_des_flux_exige_exactement_les_chemins_qu_il_annonce`

- **Ligne** : 233
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Unit/Qualite/QualiteTest` · `test_seuils_refuse_un_seuil_qui_baisse`
- **Entrée à créer** : `tests/Feature/Qualite/OutilDeQualiteTest` · `test_le_temoin_de_l_analyse_des_flux_exige_exactement_les_chemins_qu_il_annonce` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : préparation : setUp ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `DB::select(\$y)` ; `$this->lancer('flux-temoin', $this->ecrire('psalm-temoin.json', json_encode($tous, JSON_THROW_ON_ERROR)))` ; `$this->lancer('flux-temoin', $this->ecrire('psalm-temoin.json', json_encode(array_slice($tous, 0, 2), JSON_THROW_ON_ERROR)))` ; `$this->lancer('flux-temoin', $this->ecrire('psalm-temoin.json', json_encode([...$tous, $chemin(2, 'TaintedSql')], JSON_THROW_ON_ERROR)))`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (5) :

~~~~~
1. $this->assertSame(0, $code, $sortie)
2. $this->assertSame(1, $code, $sortie)
3. $this->assertStringContainsString('chemin non vu : tests/Qualite/Psalm/Temoin/Temoin.php:4 TaintedSql', $sortie)
4. $this->assertSame(1, $code, $sortie)
5. $this->assertStringContainsString('chemin en trop : tests/Qualite/Psalm/Temoin/Temoin.php:2 TaintedSql', $sortie)
~~~~~

## `test_le_controle_des_flux_ne_compte_que_les_chemins_de_securite`

- **Ligne** : 256
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Unit/Qualite/QualiteTest` · `test_seuils_refuse_un_seuil_qui_baisse`
- **Entrée à créer** : `tests/Feature/Qualite/OutilDeQualiteTest` · `test_le_controle_des_flux_ne_compte_que_les_chemins_de_securite` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : préparation : setUp ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->lancer('flux', $this->ecrire('psalm.json', json_encode([$autre, $chemin], JSON_THROW_ON_ERROR)))` ; `$this->lancer('flux', $this->ecrire('psalm.json', json_encode([$autre], JSON_THROW_ON_ERROR)))`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (5) :

~~~~~
1. $this->assertSame(1, $code, $sortie)
2. $this->assertStringContainsString($this->depot.'/app/Requete.php:4 TaintedSql : saisie dans une requête', $sortie)
3. $this->assertStringNotContainsString('MixedArgument', $sortie)
4. $this->assertSame(0, $code, $sortie)
5. $this->assertStringContainsString('Aucun chemin', $sortie)
~~~~~

## `test_le_controle_de_la_mutation_lit_chaque_mutant_du_journal_d_infection`

- **Ligne** : 276
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Unit/Qualite/QualiteTest` · `test_seuils_refuse_un_seuil_qui_baisse`
- **Entrée à créer** : `tests/Feature/Qualite/OutilDeQualiteTest` · `test_le_controle_de_la_mutation_lit_chaque_mutant_du_journal_d_infection` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : préparation : setUp ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->lancer('mutation', $this->ecrire('infection.json', json_encode([ 'killed' => [$mutant('app/Domain/Facturation/Services/CalculateurLigne.php', …` ; `$this->lancer('mutation', $this->ecrire('infection.json', json_encode(['killed' => [['processOutput' => '']]], JSON_THROW_ON_ERROR)))`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (6) :

~~~~~
1. $this->assertSame(0, $code, $sortie)
2. $this->assertStringContainsString('| calculs | 1 | 0 | 0 | 0 | 0 | 100.0 % | — |', $sortie)
3. $this->assertStringContainsString('| droits_et_isolation | 0 | 0 | 1 | 1 | 0 | 0.0 % | — |', $sortie)
4. $this->assertStringContainsString("- app/Policies/FacturePolicy.php:30 Minus\n- app/Policies/FacturePolicy.php:31 Identical", $sortie)
5. $this->assertSame(1, $code, $sortie)
6. $this->assertStringContainsString('Échec : Le mutateur d\'un mutant « killed » du journal d\'Infection n\'est pas un tableau : null.', $sortie)
~~~~~

## `test_les_seuils_avec_plus_d_un_ancien_fichier_ecrivent_l_usage_et_sortent_avec_le_code_2`

- **Ligne** : 295
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Unit/Qualite/QualiteTest` · `test_seuils_refuse_un_seuil_qui_baisse`
- **Données de départ** : préparation : setUp ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->lancer('seuils', 'un.json', 'deux.json')`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (2) :

~~~~~
1. $this->assertSame(2, $code, $sortie)
2. $this->assertStringContainsString('php tests/Qualite/qualite.php seuils [<ancien seuils.json>]', $sortie)
~~~~~

## `test_sans_commande_ou_avec_une_commande_inconnue_l_outil_ecrit_l_usage_et_sort_avec_le_code_2`

- **Ligne** : 303
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Unit/Qualite/QualiteTest` · `test_seuils_refuse_un_type_en_ligne_ou_un_silence`
- **Données de départ** : préparation : setUp ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->lancer(...$arguments)`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (2) :

~~~~~
1. $this->assertSame(2, $code, $sortie)
2. $this->assertStringContainsString('php tests/Qualite/qualite.php seuils [<ancien seuils.json>]', $sortie)
~~~~~

## `test_les_seuils_sans_argument_se_comparent_a_la_branche_suivie_ou_a_eux_memes`

- **Ligne** : 321
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Unit/Qualite/QualiteTest` · `test_seuils_refuse_un_seuil_qui_baisse`
- **Données de départ** : préparation : setUp ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->lancer('seuils')`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (6) :

~~~~~
1. $this->assertSame(0, $code, $sortie)
2. $this->assertStringContainsString("Ancien seuils.json : seuils.json lui-même (aucune branche suivie n'en a).", $sortie)
3. $this->assertStringContainsString('Aucun seuil ne baisse', $sortie)
4. $this->assertSame(1, $code, $sortie)
5. $this->assertStringContainsString('Ancien seuils.json : celui de la branche suivie (git @{upstream}).', $sortie)
6. $this->assertStringContainsString("niveau de l'analyse statique : 7 → 6", $sortie)
~~~~~

## `test_une_analyse_reglee_comme_seuils_json_l_enregistre_est_acceptee`

- **Ligne** : 348
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Unit/Qualite/QualiteTest` · `test_seuils_refuse_un_seuil_qui_baisse`
- **Données de départ** : préparation : setUp ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->lancerLesSeuils($this->seuilsDeLAnalyse())` ; `$this->lancerLesSeuils(['analyse_statique' => ['niveau' => 6], 'couverture' => [], 'mutation' => []])`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (3) :

~~~~~
1. $this->assertSame(0, $code, $sortie)
2. $this->assertSame(0, $code, $sortie)
3. $this->assertStringContainsString('Aucun seuil ne baisse', $sortie)
~~~~~

## `test_un_niveau_qui_baisse_est_refuse`

- **Ligne** : 360
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Unit/Qualite/QualiteTest` · `test_seuils_refuse_un_seuil_qui_baisse`
- **Données de départ** : préparation : setUp ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->lancerLesSeuils($this->seuilsDeLAnalyse())`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (2) :

~~~~~
1. $this->assertSame(1, $code, $sortie)
2. $this->assertStringContainsString("niveau de l'analyse statique : 7 → 6", $sortie)
~~~~~

## `test_un_phpstan_neon_qui_ne_regle_pas_l_analyse_comme_seuils_json_est_refuse`

- **Ligne** : 375
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Unit/Qualite/QualiteTest` · `test_seuils_refuse_un_seuil_qui_baisse`
- **Données de départ** : préparation : setUp ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->lancerLesSeuils($this->seuilsDeLAnalyse())`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (5) :

~~~~~
1. $this->assertSame(1, $code, $sortie)
2. $this->assertStringContainsString('phpstan.neon analyse au niveau 8, seuils.json enregistre le niveau 7', $sortie)
3. $this->assertStringContainsString('chemins : phpstan.neon donne ["app"], seuils.json enregistre ["app","tests/Qualite"]', $sortie)
4. $this->assertStringContainsString('exclusions : phpstan.neon donne [], seuils.json enregistre ["tests/Qualite/Psalm"]', $sortie)
5. $this->assertStringContainsString('option parseModelCastsMethod : phpstan.neon donne false, seuils.json enregistre true', $sortie)
~~~~~

## `test_un_chemin_qui_n_est_plus_analyse_est_refuse`

- **Ligne** : 389
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Unit/Qualite/QualiteTest` · `test_seuils_refuse_un_seuil_qui_baisse`
- **Données de départ** : préparation : setUp ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->lancerLesSeuils($this->seuilsDeLAnalyse())`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (2) :

~~~~~
1. $this->assertSame(1, $code, $sortie)
2. $this->assertStringContainsString("le chemin tests/Qualite n'est plus analysé", $sortie)
~~~~~

## `test_une_option_qui_disparait_ou_change_de_valeur_est_refusee`

- **Ligne** : 399
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Unit/Qualite/QualiteTest` · `test_seuils_refuse_un_seuil_qui_baisse`
- **Entrée à créer** : `tests/Feature/Qualite/OutilDeQualiteTest` · `test_une_option_qui_disparait_ou_change_de_valeur_est_refusee` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : préparation : setUp ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->lancerLesSeuils($this->seuilsDeLAnalyse(options: ['parseModelCastsMethod' => true]))` ; `$this->lancerLesSeuils($this->seuilsDeLAnalyse(options: ['parseModelCastsMethod' => false]))` ; `$this->lancerLesSeuils($this->seuilsDeLAnalyse(options: ['reportUnsafeArrayStringKeyCasting' => 'prevent']))`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (6) :

~~~~~
1. $this->assertSame(1, $code, $sortie)
2. $this->assertStringContainsString("l'option parseModelCastsMethod disparaît", $sortie)
3. $this->assertSame(1, $code, $sortie)
4. $this->assertStringContainsString("l'option parseModelCastsMethod change de valeur : false → true", $sortie)
5. $this->assertSame(1, $code, $sortie)
6. $this->assertStringContainsString("l'option reportUnsafeArrayStringKeyCasting change de valeur : \"prevent\" → \"detect\"", $sortie)
~~~~~

## `test_une_exclusion_un_stub_ou_une_regle_desactivee_qui_apparait_est_refuse`

- **Ligne** : 422
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Unit/Qualite/QualiteTest` · `test_seuils_refuse_un_type_en_ligne_ou_un_silence`
- **Données de départ** : préparation : setUp ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->lancerLesSeuils($this->seuilsDeLAnalyse(stubs: [], regles: []))`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (4) :

~~~~~
1. $this->assertSame(1, $code, $sortie)
2. $this->assertStringContainsString('nouvelle exclusion : tests/Qualite/Temoins', $sortie)
3. $this->assertStringContainsString('nouveau stub : tests/Qualite/macros.stub', $sortie)
4. $this->assertStringContainsString('nouvelle règle désactivée : strictRules.dynamicCallOnStaticMethod', $sortie)
~~~~~

## `test_une_exclusion_une_option_un_stub_ou_une_regle_hors_du_cahier_est_refuse`

- **Ligne** : 438
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Unit/Qualite/QualiteTest` · `test_seuils_refuse_un_seuil_qui_baisse`
- **Données de départ** : préparation : setUp ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->lancerLesSeuils(['couverture' => [], 'mutation' => []])`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (6) :

~~~~~
1. $this->assertSame(1, $code, $sortie)
2. $this->assertStringContainsString('exclusion non permise : app', $sortie)
3. $this->assertStringContainsString('option checkUninitializedProperties : false n\'est pas sa valeur stricte (true)', $sortie)
4. $this->assertStringContainsString('option non permise : inferPrivatePropertyTypeFromConstructor', $sortie)
5. $this->assertStringContainsString('stub non permis : tests/Qualite/autre.stub', $sortie)
6. $this->assertStringContainsString('règle qui ne se désactive pas : noModelMake', $sortie)
~~~~~

## `test_un_controle_relache_dans_phpstan_neon_est_refuse`

- **Ligne** : 457
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Unit/Qualite/QualiteTest` · `test_seuils_refuse_un_seuil_qui_baisse`
- **Données de départ** : préparation : setUp ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->lancerLesSeuils($this->seuilsDeLAnalyse())`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (3) :

~~~~~
1. $this->assertSame(1, $code, $sortie)
2. $this->assertStringContainsString('checkMissingTypehints vaut false au lieu de true', $sortie)
3. $this->assertStringContainsString('noModelMake vaut false au lieu de true', $sortie)
~~~~~

## `test_un_fichier_inclus_autre_que_l_extension_de_larastan_est_refuse_avec_chaque_relachement`

- **Ligne** : 475
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Unit/Qualite/QualiteTest` · `test_seuils_refuse_un_seuil_qui_baisse`
- **Données de départ** : préparation : setUp ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->lancerLesSeuils($this->seuilsDeLAnalyse(niveau: 8))`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (5) :

~~~~~
1. $this->assertSame(1, $code, $sortie)
2. $this->assertStringContainsString('fichier inclus non permis : tests/Qualite/relache.neon', $sortie)
3. $this->assertStringContainsString('checkNullables vaut false au lieu de true', $sortie)
4. $this->assertStringContainsString('stubs : phpstan.neon donne ["'.$horsDuDepot.'","tests/Qualite/autre.stub","tests/Qualite/macros.stub"], seuils.json enregistre ["tests/Qualite/macros.stub"]', $sortie)
5. $this->assertStringContainsString('universalObjectCratesClasses ajoute App\\Models\\User', $sortie)
~~~~~

## `test_un_stub_que_phpstan_neon_charge_sans_que_seuils_json_l_enregistre_ou_l_inverse_est_refuse`

- **Ligne** : 496
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Unit/Qualite/QualiteTest` · `test_seuils_refuse_un_seuil_qui_baisse`
- **Données de départ** : préparation : setUp ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->lancerLesSeuils($this->seuilsDeLAnalyse())` ; `$this->lancerLesSeuils($this->seuilsDeLAnalyse(stubs: []))`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (4) :

~~~~~
1. $this->assertSame(1, $code, $sortie)
2. $this->assertStringContainsString('stubs : phpstan.neon donne [], seuils.json enregistre ["tests/Qualite/macros.stub"]', $sortie)
3. $this->assertSame(1, $code, $sortie)
4. $this->assertStringContainsString('stubs : phpstan.neon donne ["tests/Qualite/macros.stub"], seuils.json enregistre []', $sortie)
~~~~~

## `test_une_regle_que_seuils_json_enregistre_desactivee_sans_que_phpstan_neon_la_desactive_est_refusee`

- **Ligne** : 517
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Unit/Qualite/QualiteTest` · `test_seuils_refuse_un_seuil_qui_baisse`
- **Données de départ** : préparation : setUp ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->lancerLesSeuils($this->seuilsDeLAnalyse(regles: ['strictRules.dynamicCallOnStaticMethod']))`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (2) :

~~~~~
1. $this->assertSame(1, $code, $sortie)
2. $this->assertStringContainsString('règle strictRules.dynamicCallOnStaticMethod : seuils.json l\'enregistre désactivée, phpstan.neon donne null', $sortie)
~~~~~

## `test_une_erreur_ignoree_ou_une_classe_aux_proprietes_libres_est_refusee`

- **Ligne** : 527
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Unit/Qualite/QualiteTest` · `test_seuils_refuse_un_type_en_ligne_ou_un_silence`
- **Entrée à créer** : `tests/Feature/Qualite/OutilDeQualiteTest` · `test_une_erreur_ignoree_ou_une_classe_aux_proprietes_libres_est_refusee` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : préparation : setUp ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->lancerLesSeuils($this->seuilsDeLAnalyse())`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (4) :

~~~~~
1. $this->assertSame(1, $code, $sortie)
2. $this->assertStringContainsString('ignoreErrors cache des erreurs', $sortie)
3. $this->assertStringContainsString('universalObjectCratesClasses ajoute App\\Models\\User', $sortie)
4. $this->assertStringContainsString('reportUnmatchedIgnoredErrors ne passe jamais à false', $sortie)
~~~~~

## `test_les_types_des_phpdoc_restent_tenus_pour_certains`

- **Ligne** : 539
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Unit/Qualite/QualiteTest` · `test_seuils_refuse_un_seuil_qui_baisse`
- **Entrée à créer** : `tests/Feature/Qualite/OutilDeQualiteTest` · `test_les_types_des_phpdoc_restent_tenus_pour_certains` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : préparation : setUp ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->lancerLesSeuils($this->seuilsDeLAnalyse())`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (2) :

~~~~~
1. $this->assertSame(1, $code, $sortie)
2. $this->assertStringContainsString('treatPhpDocTypesAsCertain ne passe jamais à false', $sortie)
~~~~~

## `test_un_commentaire_qui_fait_taire_phpstan_est_refuse`

- **Ligne** : 554
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Unit/Qualite/QualiteTest` · `test_seuils_refuse_un_type_en_ligne_ou_un_silence`
- **Données de départ** : préparation : setUp ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->lancerLesSeuils($this->seuilsDeLAnalyse())`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (5) :

~~~~~
1. $this->assertSame(0, $code, $sortie)
2. $this->assertSame(1, $code, $sortie)
3. $this->assertStringContainsString('commentaire qui fait taire PHPStan : app/Tait.php:3', $sortie)
4. $this->assertStringNotContainsString('app/Cite.php', $sortie)
5. $this->assertStringNotContainsString('Exclu.php', $sortie)
~~~~~

## `test_un_type_donne_en_ligne_par_un_commentaire_est_refuse`

- **Ligne** : 580
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Unit/Qualite/QualiteTest` · `test_seuils_refuse_un_type_en_ligne_ou_un_silence`
- **Données de départ** : préparation : setUp ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->lancerLesSeuils($this->seuilsDeLAnalyse())`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (5) :

~~~~~
1. $this->assertSame(0, $code, $sortie)
2. $this->assertSame(1, $code, $sortie)
3. $this->assertStringContainsString("type donné en ligne par un commentaire : app/EnLigne.php:{$ligne}", $sortie)
4. $this->assertStringNotContainsString('Declarations.php', $sortie)
5. $this->assertStringNotContainsString('Exclu.php', $sortie)
~~~~~

## `test_un_seuil_de_couverture_ou_de_mutation_qui_baisse_est_refuse`

- **Ligne** : 602
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Unit/Qualite/QualiteTest` · `test_seuils_refuse_un_seuil_qui_baisse`
- **Données de départ** : préparation : setUp ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->lancerLesSeuils([...$this->seuilsDeLAnalyse(), 'couverture' => ['calculs' => 100], 'mutation' => ['droits_et_isolation' => 99.9]])`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (3) :

~~~~~
1. $this->assertSame(1, $code, $sortie)
2. $this->assertStringContainsString('couverture de calculs : 100 → 99.9', $sortie)
3. $this->assertStringContainsString('mutation de droits_et_isolation : 99.9 → retiré', $sortie)
~~~~~
