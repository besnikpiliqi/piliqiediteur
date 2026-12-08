# `tests/Feature/TableauDeBord/EcartDesPrixDAchatGrilleTest.php`

- **Sort du fichier** : adapter
- **Module** : 11 (12)
- **Objet** : Tableau de bord et graphiques.
- **Tests** : 12 ; **assertions** (développées dans les aides) : 142 ; sorts : adapter 12

## `test_la_page_rendue_avec_les_achats_de_la_maquette_est_le_releve_de_la_maquette_pour_chaque_affichage_et_chaque_mois`

- **Ligne** : 70
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : fabriques : `Fournisseur` ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : `$this->travelTo(self::aParis('2026-11-13 10:00:00'))` ; comptes : ceux des aides, ou aucun ; constantes lues : `CARTE`.
- **Geste** : `->call('changerLAffichage', self::CARTE, 'debut')` ; `->call('changerLAffichage', self::CARTE, 'avant')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (17) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertNull($ecart, "{$message} Premier écart avec la maquette : {$ecart}") ⟵ EcartDesPrixDAchatGrilleTest::assertConforme()
3. $this->assertConforme($grille, 'avant', 11, 'Au départ : le dernier mois de la période, nov. 2026.')
4. $this->assertNull($ecart, "Le mois {$mois}, écrit dans la page dès son affichage. Premier écart avec la maquette : {$ecart}")
5. $this->assertSame(24, substr_count($html, 'data-ecart-mois="'), 'Douze lectures du mois et douze calculs, écrits dans la page.')
6. $this->assertSame('avant', $cachee['mode'], 'Le menu dit « un total par mois » : les douze mois sont écrits, cachés.')
7. $this->assertStringContainsString('Écart des prix d’achat cumulé sur 12 mois', $grille->html(), 'Le titre des douze mois est dans la page : le menu le choisit sans le serveur.')
8. $this->assertNull(LectureDeLaPage::premierEcartAvecLaMaquette([...$cachee, 'mode' => 'debut', 'valeurMenu' => 'debut', 'titreCarte' => 'Écart des prix d’achat cumulé sur 12 mois'], 'debut', 11), 'Les douze mois, déjà écrits dans la page par mois, sont ceux de la maquette.')
9. ->assertNotNotified()
10. $this->assertArrayNotHasKey('html', $grille->effects, 'Le menu « Afficher : » ne redessine pas la grille.')
11. $this->assertNull($ecart, "{$message} Premier écart avec la maquette : {$ecart}") ⟵ EcartDesPrixDAchatGrilleTest::assertConforme()
12. $this->assertConforme($rouverte, 'debut', 11, 'Les douze mois, retenus, que la page montre.')
13. $this->assertSame('debut', $this->lecture($rouverte)['mode'], 'La page rouverte montre les douze mois sans autre geste.')
14. $this->assertSame('debut', $this->lecture($rouverte, 'avant')['mode'], 'Par mois, caché, est lu dans la même page.')
15. $this->assertSame('avant', $this->lecture($this->grilleRouverte($rouverte))['mode'], 'De nouveau par mois.')
16. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
17. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_page_ecrit_les_deux_affichages_et_les_douze_mois_une_seule_fois_ce_qui_ne_change_pas_et_aucun_appel_du_serveur_pour_un_mois`

- **Ligne** : 117
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (23) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ EcartDesPrixDAchatGrilleTest::deuxMagasinsAvecDesAchats() → TestCase::ouvrirUneSociete()
2. $this->assertSame(13, substr_count($page, 'data-ecart="mois-choisi"'), 'Douze lectures du mois et celle des douze mois.')
3. $this->assertSame(13, substr_count($page, 'data-ecart="calcul-titre"'))
4. $this->assertSame(2, substr_count($page, 'data-ecart-affichage="'), 'Les deux affichages sont dans la page.')
5. $this->assertStringContainsString('Écart total du mois : sept. 2026', $page)
6. $this->assertStringContainsString('Comment sept. 2026 est calculé, achat par achat', $page)
7. $this->assertStringContainsString('Prix de départ de l’année', $page)
8. $this->assertSame(1, substr_count($page, 'data-ecart="graphique"'), 'Le dessin est le même d\'un mois à l\'autre : écrit une fois.')
9. $this->assertSame(1, substr_count($page, 'data-ecart="legende-plus"'))
10. $this->assertSame(1, substr_count($page, 'data-ecart="chiffres"'))
11. $this->assertSame(1, substr_count($page, 'data-ecart="stat-base"'))
12. $this->assertSame(0, substr_count($page, '<tr><td'), 'Les lignes du calcul achat par achat ne sont pas écrites en HTML : elles sont en JSON, dans la page.')
13. $this->assertSame(1, substr_count($page, 'data-ecart="calculs"'))
14. $this->assertStringContainsString('x-data="{ mois: 11 }"', $page)
15. $this->assertSame(['nov. 2026'], $this->moisMontres($page), 'Un seul mois est montré au départ, le dernier de la période.')
16. $this->assertSame(1, preg_match('/<section\b[^>]*data-graphique="'.self::CARTE.'".*?<\/section>/s', $grille->html(), $carte)) ⟵ EcartDesPrixDAchatGrilleTest::carte()
17. $this->assertSame(0, substr_count($carte, 'wire:click'), 'Aucun geste de la carte n\'est un clic du serveur.')
18. $this->assertSame(0, preg_match('/choisirLeMois|wire:change/', $carte), 'Choisir un mois, comme le menu « Afficher : », n\'est pas un geste de la grille.')
19. $this->assertSame(12, substr_count($carte, 'x-on:click="mois = '), 'Les douze colonnes placent `mois` dans la page.')
20. $this->assertStringContainsString('$wire.changerLAffichage(', $carte, 'Le menu « Afficher : » retient son choix en arrière-plan.')
21. $this->assertMatchesRegularExpression('/data-ecart-affichage="debut"\s+x-show="affichage === \'debut\'"\s+x-cloak/', $carte, 'Les douze mois sont cachés tant que le menu ne les choisit pas.')
22. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
23. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_json_des_calculs_ecrit_chaque_classe_une_fois_avec_son_prefixe_et_les_lignes_n_en_donnent_que_le_rang`

- **Ligne** : 156
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : fabriques : `Fournisseur` ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : `$this->travelTo(self::aParis('2026-11-13 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame(1, preg_match('#<script type="application/json" data-ecart="calculs">(.*?)</script>#s', $page, $json))
3. $this->assertSame('', $table[0], 'Le rang 0 est « aucune classe ».')
4. $this->assertSame(count($table), count(array_unique($table)), 'Chaque classe est écrite une seule fois.')
5. $this->assertSame(count($table) - 1, substr_count($json[1], LectureDeLaPage::PREFIXE_DES_CLASSES), 'Le préfixe n\'est écrit que dans la table, une fois par classe : jamais dans une ligne ni une cellule.')
6. $this->assertEqualsCanonicalizing(['mention', 'moins', 'plus', 'soustotal', 'tiret', 'total', 'vide'], array_map(fn (string $classe): string => substr($classe, strlen(LectureDeLaPage::PREFIXE_DES_CLASSES)), array_slice($table, 1)), 'La table porte les classes des lignes et des cellules de la maquette, avec le préfixe.',)
7. $this->assertContainsOnly('int', $rangs)
8. $this->assertEqualsCanonicalizing(array_keys($table), array_values(array_unique($rangs)), 'Chaque classe de la table sert, et aucun rang ne sort de la table.')
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_affichage_choisi_est_retenu_en_base_le_mois_choisi_non_et_le_type_ne_le_remet_pas_au_defaut`

- **Ligne** : 199
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : aides : `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `CARTE`, `ECRAN`.
- **Geste** : `->call('changerLAffichage', self::CARTE, 'debut')` ; `->call('changerLeType', self::CARTE, 'barres')` ; `Livewire::test(GrilleDesGraphiques::class, self::ECRAN)` ; `->call('changerLAffichage', self::CARTE, 'avant')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ EcartDesPrixDAchatGrilleTest::deuxMagasinsAvecDesAchats() → TestCase::ouvrirUneSociete()
2. ->assertReturned(['ordre' => [self::CARTE], 'cartes' => [self::CARTE => ['type' => 'barres', 'affichage' => 'debut']]])
3. ->assertNotNotified()
4. $this->assertEquals([['graphique' => self::CARTE, 'type' => 'barres', 'affichage' => 'debut']], $reglages['cartes'], 'Le mois choisi, qui vit dans la page, n\'est jamais écrit en base.')
5. $this->assertSame('debut', $this->lecture($rouvert)['valeurMenu'])
6. $this->assertSame(['nov. 2026'], $this->moisMontres($rouvert->html()), 'Le mois de départ de la vue est le dernier mois de la période : un mois choisi ne survit pas à la page.')
7. $this->assertSame('avant', $this->reglagesDuCompte($proprietaire)->carte(Graphique::EcartDesPrixDAchat)?->affichage)
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_geste_forge_est_refuse_et_rien_n_est_ecrit`

- **Ligne** : 226
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : aides : `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `CARTE`.
- **Geste** : `->call($geste, ...$valeurs)` ; `->call('retirerLeGraphique', self::CARTE)` ; `->call('changerLAffichage', self::CARTE, 'debut')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ EcartDesPrixDAchatGrilleTest::deuxMagasinsAvecDesAchats() → TestCase::ouvrirUneSociete()
2. ->assertNotified(GrilleDesGraphiques::REFUS_DE_LA_VALEUR)
3. ->assertReturned(null)
4. $this->assertSame($avant, PreferencesDuTableauDeBord::query()->withoutGlobalScope(SocieteScope::class)->where('user_id', $proprietaire->id)->sole()->reglages)
5. ->assertNotified(GrilleDesGraphiques::REFUS_DE_LA_VALEUR)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_mois_de_depart_et_la_cle_de_la_vue_changent_avec_la_periode_et_le_magasin`

- **Ligne** : 256
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `CARTE`.
- **Geste** : `->call('comparer', true)` ; `->call('changerLAffichage', self::CARTE, 'debut')` ; `->call('changerLAffichage', self::CARTE, 'avant')` ; `->call('choisirLaPeriode', PeriodeDuTableauDeBord::AnneeEnCours->value)` ; `->call('choisirLeMagasin', (string) $villeurbanne->uuid)` ; `->call('choisirLaPeriode', PeriodeDuTableauDeBord::AnneePrecedente->value)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (19) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ EcartDesPrixDAchatGrilleTest::deuxMagasinsAvecDesAchats() → TestCase::ouvrirUneSociete()
2. $this->assertSame(1, preg_match('/wire:key="ecart-vues-([^"]*)"[^>]*x-data="\{ mois: (\d+) \}"/', $html, $vue)) ⟵ EcartDesPrixDAchatGrilleTest::cleEtDepart()
3. $this->assertSame(11, $depart['depart'])
4. $this->assertSame(['nov. 2026'], $this->moisMontres($grille->html()))
5. $this->assertSame($depart['cle'], $this->cleEtDepart($grille)['cle'], 'La comparaison et le menu « Afficher : » gardent la vue, donc le mois choisi dans la page.')
6. $this->assertSame(1, preg_match('/wire:key="ecart-vues-([^"]*)"[^>]*x-data="\{ mois: (\d+) \}"/', $html, $vue)) ⟵ EcartDesPrixDAchatGrilleTest::cleEtDepart()
7. $this->assertSame(1, preg_match('/wire:key="ecart-vues-([^"]*)"[^>]*x-data="\{ mois: (\d+) \}"/', $html, $vue)) ⟵ EcartDesPrixDAchatGrilleTest::cleEtDepart()
8. $this->assertSame(10, $anneeEnCours['depart'], 'Année civile en cours : le mois en cours, pas décembre, encore à venir.')
9. $this->assertNotSame($depart['cle'], $anneeEnCours['cle'], 'Une autre période : une autre vue, le mois revient au départ.')
10. $this->assertSame(['nov. 2026'], $this->moisMontres($grille->html()))
11. $this->assertSame(1, preg_match('/wire:key="ecart-vues-([^"]*)"[^>]*x-data="\{ mois: (\d+) \}"/', $html, $vue)) ⟵ EcartDesPrixDAchatGrilleTest::cleEtDepart()
12. $this->assertSame(10, $unMagasin['depart'])
13. $this->assertNotSame($anneeEnCours['cle'], $unMagasin['cle'], 'Un autre magasin : une autre vue, le mois revient au départ.')
14. $this->assertStringContainsString((string) $villeurbanne->uuid, $unMagasin['cle'])
15. $this->assertSame(11, $this->cleEtDepart($grille)['depart'], 'Une période toute passée : son dernier mois.')
16. $this->assertSame(1, preg_match('/wire:key="ecart-vues-([^"]*)"[^>]*x-data="\{ mois: (\d+) \}"/', $html, $vue)) ⟵ EcartDesPrixDAchatGrilleTest::cleEtDepart()
17. $this->assertSame(['déc. 2025'], $this->moisMontres($grille->html()))
18. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
19. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_mois_a_venir_est_un_mois_sans_achat_sauf_pour_un_achat_qui_y_est_date`

- **Ligne** : 290
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : aides : `ouvrirUneSociete()`, `produit()` ; horloge : `$this->travelTo(self::aParis('2026-11-13 10:00:00'))` ; comptes : ceux des aides, ou aucun ; constantes lues : `CARTE`.
- **Geste** : `->call('choisirLaPeriode', PeriodeDuTableauDeBord::AnneeEnCours->value)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame('Écart total du mois : déc. 2026', $lecture['moisChoisi'])
3. $this->assertSame('+6,00 €', str_replace("\u{00A0}", ' ', $lecture['grand']['texte']))
4. $this->assertSame('Écart total du mois : nov. 2026', $lecture['moisChoisi'])
5. $this->assertSame('—', $lecture['grand']['texte'])
6. $this->assertSame('Aucun achat ce mois-ci', $lecture['pastille']['texte'])
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_sans_aucun_achat_la_carte_dit_aucun_achat_et_le_dessin_n_a_aucun_nan`

- **Ligne** : 318
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : aides : `ouvrirUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-11-13 10:00:00'))` ; comptes : ceux des aides, ou aucun ; constantes lues : `CARTE`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (12) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame('—', $lecture['grand']['texte'])
3. $this->assertSame('Aucun achat ce mois-ci', $lecture['pastille']['texte'])
4. $this->assertSame('Rien n’a été acheté : pas d’écart à calculer.', $lecture['detail'])
5. $this->assertStringNotContainsString('NaN', $grille->html())
6. $this->assertCount(12, array_filter($lecture['dessin']['enfants'], fn (array $noeud): bool => $noeud['t'] === 'g'))
7. $this->assertSame(12, substr_count($grille->html(), 'x-on:click="mois = '), 'Les douze colonnes placent le mois choisi dans la page.')
8. $this->assertSame(13, substr_count($grille->html(), 'data-ecart="mois-choisi"'), 'Les douze mois et les douze mois cumulés sont écrits, sans achat comme avec.')
9. $this->assertSame('0,00 €', str_replace("\u{00A0}", ' ', $lecture['grand']['texte']))
10. $this->assertSame('Prix inchangés', $lecture['pastille']['texte'])
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_carte_n_est_montree_ni_a_un_vendeur_ni_a_un_observateur_ni_a_une_societe_de_services_ni_a_un_responsable_sans_la_case`

- **Ligne** : 343
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : aides : `membre()`, `proprietaireDe()`, `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `CARTE`, `ECRAN`.
- **Geste** : `app(TenantContext::class)` ; `Livewire::test(GrilleDesGraphiques::class, ['ecran' => 'magasin'])` ; `->call('ajouterUnGraphique', self::CARTE)` ; `Livewire::test(GrilleDesGraphiques::class, self::ECRAN)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (11) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ EcartDesPrixDAchatGrilleTest::deuxMagasinsAvecDesAchats() → TestCase::ouvrirUneSociete()
2. ->assertForbidden()
3. ->assertSeeHtml('<option value="'.self::CARTE.'"')
4. ->assertNotNotified()
5. ->assertSeeHtml('data-graphique="'.self::CARTE.'"')
6. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
7. ->assertDontSeeHtml('<option value="'.self::CARTE.'"')
8. ->assertNotified(GrilleDesGraphiques::REFUS_DE_LA_VALEUR)
9. ->assertDontSeeHtml('data-graphique="'.self::CARTE.'"')
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_panneau_d_un_magasin_ne_nomme_aucun_magasin_et_la_societe_qui_en_compte_deux_les_distingue`

- **Ligne** : 378
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : aides : `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `ECRAN`.
- **Geste** : `app(PreferencesDesGraphiques::class)` ; `Livewire::test(GrilleDesGraphiques::class, ['ecran' => 'magasin'])` ; `Livewire::test(GrilleDesGraphiques::class, self::ECRAN)` ; `->call('choisirLeMagasin', (string) $villeurbanne->uuid)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (12) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ EcartDesPrixDAchatGrilleTest::deuxMagasinsAvecDesAchats() → TestCase::ouvrirUneSociete()
2. $this->assertStringContainsString('Lampe', $html)
3. $this->assertStringNotContainsString('Villeurbanne', $html)
4. $this->assertStringNotContainsString('Lampe ·', $html)
5. $this->assertStringNotContainsString('data-filtre="magasin"', $html)
6. $this->assertStringNotContainsString('pas compté', $html)
7. $this->assertStringContainsString('Lampe · Lyon Centre', $societe->html())
8. $this->assertStringContainsString('Lampe · Villeurbanne', $societe->html())
9. $this->assertStringContainsString('Lampe', $societe->html())
10. $this->assertStringNotContainsString('Lampe · ', $societe->html(), 'Un seul magasin compté : le nom du produit seul.')
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_phrase_grise_des_magasins_non_comptes_est_sous_le_paragraphe_de_methode_sans_nommer_le_magasin`

- **Ligne** : 409
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : aides : `administrateur()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `ECRAN`.
- **Geste** : `app(TenantContext::class)` ; `app(PreferencesDesGraphiques::class)` ; `Livewire::test(GrilleDesGraphiques::class, self::ECRAN)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ EcartDesPrixDAchatGrilleTest::deuxMagasinsAvecDesAchats() → TestCase::ouvrirUneSociete()
2. $this->assertSame(1, preg_match('/<section\b[^>]*data-graphique="'.self::CARTE.'".*?<\/section>/s', $grille->html(), $carte)) ⟵ EcartDesPrixDAchatGrilleTest::carte()
3. $grille->assertSee('1 magasin n\'est pas compté : vous n\'y voyez pas les achats.')
4. $this->assertStringNotContainsString('Villeurbanne', $html)
5. $this->assertMatchesRegularExpression('/data-ecart="methode".*data-ecart="note"/s', $html, 'La phrase grise est sous le paragraphe de méthode.')
6. $this->assertStringContainsString('Lampe', $html)
7. $this->assertStringNotContainsString('Lampe · ', $html, 'Un seul magasin compté : le nom du produit seul.')
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_achats_d_une_autre_societe_ne_changent_aucun_nombre_de_la_page`

- **Ligne** : 434
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : aides : `ouvrirUneSociete()`, `produit()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `ECRAN`.
- **Geste** : `Livewire::test(GrilleDesGraphiques::class, self::ECRAN)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ EcartDesPrixDAchatGrilleTest::deuxMagasinsAvecDesAchats() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
3. $this->assertSame($avant, $this->lecture(Livewire::test(GrilleDesGraphiques::class, self::ECRAN)))
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
