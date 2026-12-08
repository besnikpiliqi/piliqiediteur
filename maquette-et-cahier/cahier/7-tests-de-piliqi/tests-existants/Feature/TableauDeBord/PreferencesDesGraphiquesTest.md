# `tests/Feature/TableauDeBord/PreferencesDesGraphiquesTest.php`

- **Sort du fichier** : adapter
- **Module** : 11 (10)
- **Objet** : Tableau de bord et graphiques.
- **Tests** : 10 ; **assertions** (développées dans les aides) : 102 ; sorts : adapter 10

## `test_ajout_retrait_type_ordre_et_filtres_sont_retenus_apres_une_nouvelle_connexion`

- **Ligne** : 43
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : aides : `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(GrilleDesGraphiques::class, ['ecran' => EcranDuTableauDeBord::Societe->value])` ; `->call('ajouterUnGraphique', Graphique::VentesParTauxDeTva->value)` ; `->call('changerLeType', Graphique::VentesParTauxDeTva->value, TypeDeGraphique::Camembert->value)` ; `->call('monter', Graphique::VentesParTauxDeTva->value)` ; `->call('retirerLeGraphique', Graphique::TvaAPayerParMois->value)` ; `->call('choisirLaPeriode', PeriodeDuTableauDeBord::AnneePrecedente->value)` ; `->call('choisirLeMagasin', (string) $villeurbanne->uuid)` ; `->call('comparer', true)` ….
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ PreferencesDesGraphiquesTest::deuxMagasins() → TestCase::ouvrirUneSociete()
2. ->assertHasNoErrors()
3. $this->assertSame(['cartes' => [['graphique' => Graphique::VentesEtAchatsParMois->value, 'type' => 'barres'], ['graphique' => Graphique::ChiffreDAffairesParMois->value, 'type' => 'barres'], ['graphique' => Graphique::VentesParTauxDeTva->value, 'type' => 'camembert'], ['graphique' => Graphique::ChiffreDAffairesParMagasin->value, 'type' => 'anneau'],], 'periode' => 'annee_precedente', 'magasin' => (string) $villeurbanne->uuid, 'comparer' => true,], $reglages->versTableau())
4. ->assertSeeInOrder(['Ventes et achats HT par mois', 'Chiffre d\'affaires HT par mois', 'Ventes par taux de TVA', 'Chiffre d\'affaires par magasin'])
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_valeur_forgee_est_refusee_et_rien_ne_change`

- **Ligne** : 85
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(GrilleDesGraphiques::class, ['ecran' => EcranDuTableauDeBord::Societe->value])` ; `->call($geste, ...$valeurs)` ; `->call('choisirLeMagasin', (string) $autre->uuid)` ; `Livewire::test(GrilleDesGraphiques::class, ['ecran' => EcranDuTableauDeBord::Magasin->value])` ; `->call('choisirLeMagasin', (string) $lyon->uuid)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ PreferencesDesGraphiquesTest::deuxMagasins() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
3. ->assertNotified(GrilleDesGraphiques::REFUS_DE_LA_VALEUR)
4. ->assertNotified(PerimetreDesGraphiques::REFUS)
5. $this->assertSame(0, PreferencesDuTableauDeBord::query()->withoutGlobalScope(SocieteScope::class)->count())
6. ->assertNotified(GrilleDesGraphiques::REFUS_DE_LA_VALEUR)
7. $this->assertSame(0, PreferencesDuTableauDeBord::query()->withoutGlobalScope(SocieteScope::class)->count())
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_menu_ajouter_revient_sur_choisir_ignore_la_valeur_vide_et_ne_propose_que_les_graphiques_non_affiches`

- **Ligne** : 123
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : aides : `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(GrilleDesGraphiques::class, ['ecran' => EcranDuTableauDeBord::Societe->value])` ; `->call('ajouterUnGraphique', '')` ; `->call('ajouterUnGraphique', Graphique::VentesParTauxDeTva->value)` ; `->call('ajouterUnGraphique', 'inconnu')` ; `->call('retirerLeGraphique', Graphique::VentesParTauxDeTva->value)` ; `->call('ajouterUnGraphique', $graphique->value)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (22) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ PreferencesDesGraphiquesTest::deuxMagasins() → TestCase::ouvrirUneSociete()
2. ->assertNotNotified()
3. ->assertSeeHtml($option(Graphique::VentesParTauxDeTva))
4. ->assertSeeHtmlInOrder([$option(Graphique::ArticlesEtServices), $option(Graphique::EcartDesPrixDAchat)])
5. $this->assertContains(Graphique::VentesParTauxDeTva->value, $proposes($grille->html()))
6. $this->assertSame(Graphique::EcartDesPrixDAchat, Graphique::cases()[count(Graphique::cases()) - 1], 'La carte de l\'écart des prix d\'achat est la dernière du menu.')
7. $this->assertSame(0, PreferencesDuTableauDeBord::query()->withoutGlobalScope(SocieteScope::class)->count(), 'La valeur vide n\'enregistre rien.')
8. ->assertNotNotified()
9. ->assertSeeHtml('selected x-text="aAjouter.length === 0 ? \'Tous les graphiques sont affichés\' : \'— Choisir —\'">— Choisir —</option>', false)
10. $this->assertNotContains(Graphique::VentesParTauxDeTva->value, $proposes($grille->html()), 'Le graphique affiché n\'est plus proposé.')
11. $this->assertContains(Graphique::MeilleursProduits->value, $proposes($grille->html()))
12. ->assertNotNotified()
13. ->assertNotified(GrilleDesGraphiques::REFUS_DE_LA_VALEUR)
14. $this->assertSame($reglages, PreferencesDuTableauDeBord::query()->withoutGlobalScope(SocieteScope::class)->sole()->reglages)
15. $this->assertContains(Graphique::VentesParTauxDeTva->value, $proposes(Livewire::test(GrilleDesGraphiques::class, ['ecran' => EcranDuTableauDeBord::Societe->value])->html()), 'Le graphique retiré est de nouveau proposé à la page suivante.')
16. $grille->assertSeeHtml('>Tous les graphiques sont affichés</option>')
17. ->assertDontSeeHtml('>— Choisir —</option>')
18. ->assertSeeHtml('data-graphique="'.Graphique::ArticlesEtServices->value.'"')
19. ->assertSeeHtml('data-graphique="'.Graphique::EcartDesPrixDAchat->value.'"')
20. $this->assertSame([], $proposes($grille->html()))
21. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
22. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_menu_periode_n_a_pas_d_exercice_quand_l_exercice_finit_en_decembre`

- **Ligne** : 175
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : aides : `proprietaireDe()`, `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(GrilleDesGraphiques::class, ['ecran' => EcranDuTableauDeBord::Societe->value])` ; `->call('choisirLaPeriode', PeriodeDuTableauDeBord::ExerciceEnCours->value)` ; `app(TenantContext::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (12) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ PreferencesDesGraphiquesTest::deuxMagasins() → TestCase::ouvrirUneSociete()
2. ->assertSeeHtmlInOrder(['>12 derniers mois</option>', '>Année 2026 (exercice en cours)</option>', '>Année 2025 (exercice précédent)</option>'])
3. ->assertDontSeeHtml('value="exercice_en_cours"')
4. ->assertDontSee('Exercice en cours')
5. ->assertNotified(GrilleDesGraphiques::REFUS_DE_LA_VALEUR)
6. $this->assertSame(0, PreferencesDuTableauDeBord::query()->withoutGlobalScope(SocieteScope::class)->count())
7. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
8. ->assertSeeHtmlInOrder(['>12 derniers mois</option>', '>Année 2026</option>', '>Année 2025</option>', '>Exercice en cours (juil. 2026 à juin 2027)</option>', '>Exercice précédent (juil. 2025 à juin 2026)</option>'])
9. ->assertNotNotified()
10. ->assertSeeHtml('<option value="exercice_en_cours" selected>')
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_exercice_retenu_d_une_societe_qui_cloture_en_decembre_se_lit_comme_l_annee`

- **Ligne** : 205
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : aides : `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(PreferencesDesGraphiques::class)` ; `app(PerimetreDesGraphiques::class)` ; `Livewire::test(GrilleDesGraphiques::class, ['ecran' => EcranDuTableauDeBord::Societe->value])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ PreferencesDesGraphiquesTest::deuxMagasins() → TestCase::ouvrirUneSociete()
2. $this->assertSame(PeriodeDuTableauDeBord::AnneePrecedente, $reglages->periode)
3. ->assertNotNotified()
4. ->assertSeeHtml('<option value="annee_precedente" selected>Année 2025 (exercice précédent)</option>')
5. ->assertSee('Chiffre d\'affaires HT (exercice)')
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_preference_illisible_en_base_reprend_le_defaut`

- **Ligne** : 231
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : aides : `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(PerimetreDesGraphiques::class)` ; `app(PreferencesDesGraphiques::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ PreferencesDesGraphiquesTest::deuxMagasins() → TestCase::ouvrirUneSociete()
2. $this->assertEquals(ReglagesDuTableauDeBord::parDefaut($perimetre)->versTableau(), $illisible->versTableau())
3. $this->assertSame(ReglagesDuTableauDeBord::parDefaut($perimetre)->versTableau()['cartes'], $enDouble->versTableau()['cartes'])
4. $this->assertSame(['annee_en_cours', true], [$enDouble->periode->value, $enDouble->comparer])
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_affichage_de_la_carte_de_l_ecart_des_prix_d_achat_est_retenu_et_survit_au_changement_de_type`

- **Ligne** : 258
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : aides : `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(PerimetreDesGraphiques::class)` ; `app(PreferencesDesGraphiques::class)` ; `Livewire::test(GrilleDesGraphiques::class, ['ecran' => EcranDuTableauDeBord::Societe->value])` ; `->call('changerLeType', Graphique::EcartDesPrixDAchat->value, TypeDeGraphique::Barres->value)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (12) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ PreferencesDesGraphiquesTest::deuxMagasins() → TestCase::ouvrirUneSociete()
2. $this->assertSame(['avant', false, ['graphique' => 'ecart_des_prix_d_achat', 'type' => 'barres', 'affichage' => 'avant']], [$defaut->affichage, $defaut->surDouzeMois(), $defaut->versTableau()])
3. $this->assertSame(['graphique' => 'meilleurs_produits', 'type' => 'barres_couchees', 'mesure' => 'ca'], CarteDuTableauDeBord::parDefaut(Graphique::MeilleursProduits)->versTableau(), 'L\'affichage ne s\'écrit que pour la carte de l\'écart des prix d\'achat.')
4. $this->assertSame(['graphique' => 'ca_par_mois', 'type' => 'barres'], CarteDuTableauDeBord::parDefaut(Graphique::ChiffreDAffairesParMois)->versTableau())
5. $this->assertNotNull($carte)
6. $this->assertTrue($carte->surDouzeMois())
7. $this->assertSame('debut', $carte->affichage)
8. ->assertHasNoErrors()
9. ->assertNotNotified()
10. $this->assertSame('debut', $apres?->affichage, 'Changer le type de la carte ne remet pas son affichage au défaut.')
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_valeur_forgee_de_l_affichage_est_refusee_et_une_preference_illisible_reprend_le_defaut`

- **Ligne** : 295
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : aides : `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(PerimetreDesGraphiques::class)` ; `app(PreferencesDesGraphiques::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (12) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ PreferencesDesGraphiquesTest::deuxMagasins() → TestCase::ouvrirUneSociete()
2. $this->assertNull(CarteDuTableauDeBord::lire([...$ecart, 'affichage' => 'annuel']))
3. $this->assertNull(CarteDuTableauDeBord::lire([...$ecart, 'affichage' => 12]))
4. $this->assertNull(CarteDuTableauDeBord::lire(['graphique' => 'ca_par_mois', 'type' => 'barres', 'affichage' => 'avant']))
5. $this->assertNull(CarteDuTableauDeBord::lire([...$ecart, 'mesure' => 'quantite']))
6. $this->assertNull(CarteDuTableauDeBord::lire([...$ecart, 'mode' => 'avant']))
7. $this->assertSame('debut', CarteDuTableauDeBord::lire([...$ecart, 'affichage' => 'debut'])?->affichage)
8. $this->assertSame('avant', CarteDuTableauDeBord::lire($ecart)?->affichage, 'Sans la clé, la carte prend le défaut.')
9. $this->assertSame(ReglagesDuTableauDeBord::parDefaut($perimetre)->versTableau()['cartes'], app(PreferencesDesGraphiques::class)->lire($proprietaire, $perimetre)->versTableau()['cartes'])
10. $this->assertSame([[...$ecart, 'affichage' => 'debut'], ['graphique' => 'ca_par_mois', 'type' => 'barres']], app(PreferencesDesGraphiques::class)->lire($proprietaire, $perimetre)->versTableau()['cartes'])
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_reglage_d_un_compte_ne_touche_jamais_celui_d_un_autre`

- **Ligne** : 329
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : aides : `proprietaireDe()`, `administrateur()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(GrilleDesGraphiques::class, ['ecran' => EcranDuTableauDeBord::Societe->value])` ; `->call('retirerLeGraphique', Graphique::VentesEtAchatsParMois->value)` ; `->call('retirerLeGraphique', Graphique::TvaAPayerParMois->value)` ; `app(PreferencesDesGraphiques::class)` ; `app(PerimetreDesGraphiques::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ PreferencesDesGraphiquesTest::deuxMagasins() → TestCase::ouvrirUneSociete()
2. $this->assertSame([Graphique::ChiffreDAffairesParMois, Graphique::ChiffreDAffairesParMagasin], $this->graphiquesDe($proprietaire, $lyon))
3. $this->assertSame([Graphique::VentesEtAchatsParMois, Graphique::TvaAPayerParMois, Graphique::ChiffreDAffairesParMois, Graphique::ChiffreDAffairesParMagasin], $this->graphiquesDe($administrateur, $lyon))
4. $this->assertSame([Graphique::VentesEtAchatsParMois, Graphique::TvaAPayerParMois, Graphique::ChiffreDAffairesParMois], array_map(fn (CarteDuTableauDeBord $carte): Graphique => $carte->graphique, $reglagesDuMagasin->cartes))
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_monter_et_descendre_deplacent_la_carte_parmi_celles_que_la_grille_montre`

- **Ligne** : 354
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : aides : `administrateur()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(PreferencesDesGraphiques::class)` ; `Livewire::test(GrilleDesGraphiques::class, ['ecran' => EcranDuTableauDeBord::Societe->value])` ; `->call('monter', Graphique::AvoirsParMois->value)` ; `->call('descendre', Graphique::AvoirsParMois->value)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ PreferencesDesGraphiquesTest::deuxMagasins() → TestCase::ouvrirUneSociete()
2. $grille->assertViewHas('cartes', fn (array $cartes): bool => array_column(array_column($cartes, 'carte'), 'graphique') === [Graphique::ChiffreDAffairesParMois, Graphique::AvoirsParMois])
3. ->assertHasNoErrors()
4. ->assertReturned(['ordre' => [Graphique::AvoirsParMois->value, Graphique::ChiffreDAffairesParMois->value], 'cartes' => [Graphique::AvoirsParMois->value => ['type' => 'barres'], Graphique::ChiffreDAffairesParMois->value => ['type' => 'barres'],]])
5. $this->assertSame([Graphique::AvoirsParMois, Graphique::VentesEtAchatsParMois, Graphique::ChiffreDAffairesParMois], $this->graphiquesDe($administrateur, $lyon))
6. ->assertHasNoErrors()
7. ->assertReturned(['ordre' => [Graphique::ChiffreDAffairesParMois->value, Graphique::AvoirsParMois->value], 'cartes' => [Graphique::ChiffreDAffairesParMois->value => ['type' => 'barres'], Graphique::AvoirsParMois->value => ['type' => 'barres'],]])
8. $this->assertSame([Graphique::ChiffreDAffairesParMois, Graphique::VentesEtAchatsParMois, Graphique::AvoirsParMois], $this->graphiquesDe($administrateur, $lyon))
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
