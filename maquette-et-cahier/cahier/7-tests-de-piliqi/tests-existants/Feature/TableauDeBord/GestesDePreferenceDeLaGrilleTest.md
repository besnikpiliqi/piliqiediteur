# `tests/Feature/TableauDeBord/GestesDePreferenceDeLaGrilleTest.php`

- **Sort du fichier** : garder
- **Module** : 11 (7)
- **Objet** : Tableau de bord et graphiques.
- **Tests** : 7 ; **assertions** (développées dans les aides) : 82 ; sorts : garder 7

## `test_chaque_geste_de_preference_retient_son_choix_sans_redessiner_la_grille_et_rend_ce_que_le_serveur_a_retenu`

- **Ligne** : 52
- **Sort** : garder
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `CA`, `PRODUITS`, `ECART`.
- **Geste** : `->call('changerLeType', self::CA, TypeDeGraphique::Lignes->value)` ; `->call('changerLaMesure', self::PRODUITS, CarteDuTableauDeBord::PAR_QUANTITE)` ; `->call('changerLAffichage', self::ECART, CarteDuTableauDeBord::AFFICHAGE_SUR_DOUZE_MOIS)` ; `->call('monter', self::PRODUITS)` ; `->call('descendre', self::PRODUITS)` ; `->call('retirerLeGraphique', self::CA)`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (25) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ GestesDePreferenceDeLaGrilleTest::grilleDeTroisCartes() → TestCase::ouvrirUneSociete()
2. ->assertNotNotified()
3. ->assertReturned($etat([self::CA, self::PRODUITS, self::ECART], [self::CA => ['type' => 'lignes'], self::PRODUITS => ['type' => 'barres_couchees', 'mesure' => 'ca'], self::ECART => ['type' => 'barres', 'affichage' => 'avant'],]))
4. $this->assertArrayNotHasKey('html', $grille->effects, "{$geste} ne redessine pas la grille.") ⟵ GestesDePreferenceDeLaGrilleTest::assertSansRedessin()
5. $this->assertSansRedessin($grille, 'le type')
6. ->assertNotNotified()
7. $this->assertArrayNotHasKey('html', $grille->effects, "{$geste} ne redessine pas la grille.") ⟵ GestesDePreferenceDeLaGrilleTest::assertSansRedessin()
8. $this->assertSansRedessin($grille, 'la mesure')
9. $this->assertSame('quantite', $this->cartesDuCompte($proprietaire, $lyon)[self::PRODUITS]->mesure)
10. ->assertNotNotified()
11. $this->assertArrayNotHasKey('html', $grille->effects, "{$geste} ne redessine pas la grille.") ⟵ GestesDePreferenceDeLaGrilleTest::assertSansRedessin()
12. $this->assertSansRedessin($grille, 'l\'affichage')
13. $this->assertSame('debut', $this->cartesDuCompte($proprietaire, $lyon)[self::ECART]->affichage)
14. ->assertReturned($etat([self::PRODUITS, self::CA, self::ECART], [self::PRODUITS => ['type' => 'barres_couchees', 'mesure' => 'quantite'], self::CA => ['type' => 'lignes'], self::ECART => ['type' => 'barres', 'affichage' => 'debut'],]))
15. $this->assertArrayNotHasKey('html', $grille->effects, "{$geste} ne redessine pas la grille.") ⟵ GestesDePreferenceDeLaGrilleTest::assertSansRedessin()
16. $this->assertSansRedessin($grille, '« Monter »')
17. ->assertReturned($etat([self::CA, self::PRODUITS, self::ECART], [self::CA => ['type' => 'lignes'], self::PRODUITS => ['type' => 'barres_couchees', 'mesure' => 'quantite'], self::ECART => ['type' => 'barres', 'affichage' => 'debut'],]))
18. $this->assertArrayNotHasKey('html', $grille->effects, "{$geste} ne redessine pas la grille.") ⟵ GestesDePreferenceDeLaGrilleTest::assertSansRedessin()
19. $this->assertSansRedessin($grille, '« Descendre »')
20. ->assertReturned($etat([self::PRODUITS, self::ECART], [self::PRODUITS => ['type' => 'barres_couchees', 'mesure' => 'quantite'], self::ECART => ['type' => 'barres', 'affichage' => 'debut'],]))
21. $this->assertArrayNotHasKey('html', $grille->effects, "{$geste} ne redessine pas la grille.") ⟵ GestesDePreferenceDeLaGrilleTest::assertSansRedessin()
22. $this->assertSansRedessin($grille, 'la croix')
23. $this->assertSame([self::PRODUITS, self::ECART], array_keys($this->cartesDuCompte($proprietaire, $lyon)))
24. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
25. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_geste_de_preference_refuse_rend_null_dit_pourquoi_et_n_ecrit_rien`

- **Ligne** : 103
- **Sort** : garder
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `CA`, `PRODUITS`, `ECART`.
- **Geste** : `->call($geste, ...$valeurs)`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ GestesDePreferenceDeLaGrilleTest::grilleDeTroisCartes() → TestCase::ouvrirUneSociete()
2. ->assertNotified(GrilleDesGraphiques::REFUS_DE_LA_VALEUR)
3. ->assertReturned(null)
4. $this->assertArrayNotHasKey('html', $grille->effects, "{$geste} ne redessine pas la grille.") ⟵ GestesDePreferenceDeLaGrilleTest::assertSansRedessin()
5. $this->assertSansRedessin($grille, "{$geste} refusé")
6. $this->assertSame($avant, $this->reglagesEnBase($proprietaire))
7. $this->assertSame([self::CA, self::PRODUITS, self::ECART], array_keys($this->cartesDuCompte($proprietaire, $lyon)))
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_monter_la_premiere_carte_ne_change_rien_et_rend_l_ordre_retenu`

- **Ligne** : 132
- **Sort** : garder
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `CA`, `PRODUITS`, `ECART`.
- **Geste** : `->call('monter', self::CA)` ; `->call('descendre', self::ECART)`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ GestesDePreferenceDeLaGrilleTest::grilleDeTroisCartes() → TestCase::ouvrirUneSociete()
2. ->assertNotNotified()
3. ->assertReturned(fn (array $etat): bool => $etat['ordre'] === [self::CA, self::PRODUITS, self::ECART])
4. ->assertNotNotified()
5. ->assertReturned(fn (array $etat): bool => $etat['ordre'] === [self::CA, self::PRODUITS, self::ECART])
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_geste_de_preference_et_un_geste_qui_redessine_dans_la_meme_requete_redessinent_la_grille_dans_les_deux_ordres`

- **Ligne** : 147
- **Sort** : garder
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `PRODUITS`, `CA`, `ECART`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (16) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ GestesDePreferenceDeLaGrilleTest::grilleDeTroisCartes() → TestCase::ouvrirUneSociete()
2. $this->assertArrayHasKey('html', $grille->effects, 'Un geste de préférence avant la période n\'empêche pas le dessin.')
3. $this->assertSame([self::PRODUITS, self::CA, self::ECART], array_keys($this->cartesDuCompte($proprietaire, $lyon)))
4. $this->assertSame(PeriodeDuTableauDeBord::AnneeEnCours, $this->reglagesDuCompte($proprietaire, $lyon)->periode)
5. $this->assertStringContainsString('value="annee_en_cours" selected', $grille->html())
6. $this->assertArrayHasKey('html', $grille->effects, 'Un geste de préférence après la période n\'empêche pas le dessin.')
7. $this->assertSame([self::CA, self::PRODUITS, self::ECART], array_keys($this->cartesDuCompte($proprietaire, $lyon)))
8. $this->assertSame(PeriodeDuTableauDeBord::DouzeDerniersMois, $this->reglagesDuCompte($proprietaire, $lyon)->periode)
9. $this->assertStringContainsString('value="douze_derniers_mois" selected', $grille->html())
10. $this->assertArrayHasKey('html', $grille->effects)
11. $this->assertTrue($this->reglagesDuCompte($proprietaire, $lyon)->comparer)
12. $this->assertSame(TypeDeGraphique::Aires, $this->cartesDuCompte($proprietaire, $lyon)[self::CA]->type)
13. $this->assertArrayHasKey('html', $grille->effects, 'Ajouter un graphique redessine la grille.')
14. $this->assertStringContainsString('data-graphique="'.Graphique::AvoirsParMois->value.'"', $grille->html())
15. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
16. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_page_ecrit_les_deux_classements_des_meilleurs_produits_et_cache_celui_qui_n_est_pas_retenu`

- **Ligne** : 182
- **Sort** : garder
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (11) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ GestesDePreferenceDeLaGrilleTest::grilleDeTroisCartes() → TestCase::ouvrirUneSociete()
2. $grille->assertViewHas('cartes', function (array $cartes): bool { $produits = array_values(array_filter($cartes, fn (array $carte): bool => $carte['carte']->graphique === Graphique::MeilleursProduits))[0]; return array_keys($produits['faces']) === ['ca', 'quantite'] && $produits['faces']['ca']['config']['jeux'][0]['libelle'] === 'Chiffre d\'affaires HT' && $produits['faces']['quantite']['config']['jeux'][0]['libelle'] === 'Quantité vendue'; })
3. $this->assertSame(1, preg_match('/data-face="ca"\s*>/', $html), 'Le classement retenu n\'est pas caché.')
4. $this->assertSame(1, preg_match('/x-show="mesure === \'quantite\'"\s+x-cloak\s+data-face="quantite"/', $html), 'L\'autre classement est caché.')
5. $this->assertSame(1, preg_match('/data-mesure="ca"/', $html))
6. $this->assertSame(1, preg_match('/x-on:change="appliquer\(\(valeur\) => mesure = valeur, \(valeur\) => \$wire\.changerLaMesure\(/', $html), 'Classer par change la page, puis s\'enregistre.')
7. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ GestesDePreferenceDeLaGrilleTest::grille() → GestesDePreferenceDeLaGrilleTest::grilleDeTroisCartes() → TestCase::ouvrirUneSociete()
8. $this->assertSame(1, preg_match('/data-face="quantite"\s*>/', $parQuantite->html()))
9. $this->assertSame(1, preg_match('/x-show="mesure === \'ca\'"\s+x-cloak\s+data-face="ca"/', $parQuantite->html()))
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_page_ecrit_ce_que_le_serveur_a_retenu_pour_que_la_page_le_relise_apres_un_redessin`

- **Ligne** : 208
- **Sort** : garder
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `CA`, `ECART`.
- **Geste** : `->call('changerLeType', self::CA, 'aires')` ; `->call('changerLAffichage', self::ECART, 'debut')` ; `->call('comparer', true)`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ GestesDePreferenceDeLaGrilleTest::grilleDeTroisCartes() → TestCase::ouvrirUneSociete()
2. $this->assertMatchesRegularExpression('/data-graphique="ca_par_mois"\s+data-type="aires"/', $html)
3. $this->assertMatchesRegularExpression('/data-graphique="meilleurs_produits"\s+data-type="barres_couchees"\s+data-mesure="ca"/', $html)
4. $this->assertMatchesRegularExpression('/data-graphique="ecart_des_prix_d_achat"\s+data-type="barres"\s+data-affichage="debut"/', $html)
5. $this->assertMatchesRegularExpression('/<div x-data="piliqiGrille\(\)" data-disponibles="[^"]*ca_par_mois[^"]*"/', $html)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_gestes_ne_touchent_que_les_preferences_du_compte_dans_sa_societe`

- **Ligne** : 227
- **Sort** : garder
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `CA`, `PRODUITS`.
- **Geste** : `app(TenantContext::class)` ; `->call('retirerLeGraphique', self::CA)` ; `->call('changerLeType', self::PRODUITS, 'camembert')`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ GestesDePreferenceDeLaGrilleTest::grilleDeTroisCartes() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
3. $this->assertSame(0, PreferencesDuTableauDeBord::query()->withoutGlobalScope(SocieteScope::class)->where('user_id', $autreProprietaire->id)->count())
4. $this->assertSame(1, PreferencesDuTableauDeBord::query()->withoutGlobalScope(SocieteScope::class)->where('societe_id', $lyon->societe_id)->where('user_id', $proprietaire->id)->count())
5. $this->assertSame(0, PreferencesDuTableauDeBord::query()->withoutGlobalScope(SocieteScope::class)->where('societe_id', $autre->societe_id)->count())
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
