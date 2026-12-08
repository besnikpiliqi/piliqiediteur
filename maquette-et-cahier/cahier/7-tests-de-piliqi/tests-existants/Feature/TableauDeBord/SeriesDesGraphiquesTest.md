# `tests/Feature/TableauDeBord/SeriesDesGraphiquesTest.php`

- **Sort du fichier** : adapter
- **Module** : 11 (21)
- **Objet** : Tableau de bord et graphiques.
- **Tests** : 21 ; **assertions** (développées dans les aides) : 142 ; sorts : adapter 20, garder 1

## `test_chaque_graphique_compte_les_montants_enregistres_des_documents_emis`

- **Ligne** : 147
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : préparation : DataProvider ; aides : `preparer()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `AOUT`, `SEPTEMBRE`, `OCTOBRE`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ SeriesDesGraphiquesTest::preparer() → TestCase::ouvrirUneSociete()
2. $this->assertSame($jeux, $this->valeurs($serie))
3. $this->assertSame($etiquettes ?? self::douzeMois(), $serie->etiquettes)
4. $this->assertSame($infoBulles, $serie->infoBulles)
5. $this->assertSame($note, $serie->note, 'Le propriétaire voit tout : aucun magasin n\'est écarté.')
6. $this->assertSame($graphique === Graphique::EcartDesPrixDAchat, $serie->ecartDesPrixDAchat !== null, 'Seule la carte de l\'écart des prix d\'achat porte son calcul.')
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_chiffres_cles_sont_ceux_du_mois_en_cours`

- **Ligne** : 169
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : aides : `preparer()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ SeriesDesGraphiquesTest::preparer() → TestCase::ouvrirUneSociete()
2. $this->assertSame(['ca' => ['valeur' => 7000, 'variation' => null], 'achats' => ['valeur' => 0, 'variation' => null], 'tva' => ['report' => true, 'periode' => 'octobre 2026', 'a_payer' => 1000, 'credit_a_reporter' => 0, 'calcul' => 'TVA du mois 14,00 € − crédit reporté 4,00 € = 10,00 € à payer.', 'collectee' => 1400, 'deductible' => 0, 'estimation' => null, 'avec_les_charges' => true, 'sans_celles_de_la_societe' => false, 'pastille' => ['texte' => 'estimation : crédit de TVA non déclaré', 'couleur' => 'warning'],], 'restant_du' => ['valeur' => 7600, 'en_retard' => 2400],], $chiffres)
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_variation_compare_le_meme_mois_un_an_plus_tot`

- **Ligne** : 200
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : fabriques : `Produit`, `Client` ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : `$this->travelTo(self::aParis('2025-09-10 10:00:00'))` ; `$this->travelTo(self::aParis('2026-09-10 10:00:00'))` ; `$this->travelTo(self::aParis('2026-09-20 10:00:00'))` ; comptes : `$this->actingAs($responsable)`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame(['valeur' => 3000, 'variation' => '+50,0 % sur un an'], $chiffres['ca'])
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_comparaison_ajoute_la_meme_periode_un_an_plus_tot`

- **Ligne** : 223
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : fabriques : `Produit`, `Client` ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : `$this->travelTo(self::aParis('2025-09-10 10:00:00'))` ; `$this->travelTo(self::aParis('2026-09-10 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-15 12:00:00'))` ; comptes : `$this->actingAs($responsable)` ; constantes lues : `SEPTEMBRE`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame(['Chiffre d\'affaires HT' => $cetteAnnee, 'Chiffre d\'affaires HT (un an plus tôt)' => $anneePrecedente], $this->valeurs($serie))
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_brouillon_n_est_jamais_compte`

- **Ligne** : 247
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : aides : `preparer()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `OCTOBRE`.
- **Geste** : `app(TenantContext::class)` ; `->set($magasin)` ; `app(EmettreFactureAction::class)` ; `->handle(self::responsableDeTest($magasin), Facture::query()->where('statut', 'brouillon')->sole())`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ SeriesDesGraphiquesTest::preparer() → TestCase::ouvrirUneSociete()
2. $this->assertSame(7000, $avant->jeux[0]['valeurs'][self::OCTOBRE])
3. $this->assertSame(9000, $apres->jeux[0]['valeurs'][self::OCTOBRE])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_magasin_hors_de_la_portee_n_est_jamais_compte`

- **Ligne** : 265
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `administrateur()` ; horloge : `$this->travelTo(self::aParis('2026-10-01 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->vendreUneLampe($lyon, '24.00')` ; `$this->vendreUneLampe($villeurbanne, '120.00')` ; `app(TenantContext::class)` ; `app(PerimetreDesGraphiques::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame([$lyon->id], $perimetre->magasins()->modelKeys())
3. $this->assertSame(['Lyon Centre'], $series[Graphique::ChiffreDAffairesParMagasin->value]->etiquettes)
4. $this->assertSame([2000], $series[Graphique::ChiffreDAffairesParMagasin->value]->jeux[0]['valeurs'])
5. $this->assertSame(2000, array_sum($series[Graphique::ChiffreDAffairesParMois->value]->jeux[0]['valeurs']))
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_magasin_ou_l_on_ne_voit_qu_une_partie_des_ventes_sort_du_graphique_sans_etre_nomme`

- **Ligne** : 290
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `administrateur()` ; horloge : `$this->travelTo(self::aParis('2026-10-01 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->vendreUneLampe($lyon, '24.00')` ; `$this->vendreUneLampe($villeurbanne, '120.00')` ; `app(TenantContext::class)` ; `app(PerimetreDesGraphiques::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame(['Lyon Centre'], $serie->etiquettes)
3. $this->assertSame([2000], $serie->jeux[0]['valeurs'])
4. $this->assertSame('1 magasin n\'est pas compté : vous n\'y voyez pas toutes les ventes.', $serie->note)
5. $this->assertStringNotContainsString('Villeurbanne', (string) $serie->note)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_autre_societe_n_est_jamais_comptee`

- **Ligne** : 316
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : aides : `ouvrirUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-10-01 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->vendreUneLampe($magasin, '24.00')` ; `$this->vendreUneLampe($autre, '480.00')` ; `app(TenantContext::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
3. $this->assertSame([$magasin->id], $perimetre->magasins()->modelKeys())
4. $this->assertSame(2000, array_sum($series[Graphique::ChiffreDAffairesParMois->value]->jeux[0]['valeurs']))
5. $this->assertSame(['Ma Boutique'], $series[Graphique::ChiffreDAffairesParMagasin->value]->etiquettes)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_garde_refuse_un_magasin_ou_une_source_hors_du_perimetre`

- **Ligne** : 338
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `administrateur()` ; horloge : `$this->travelTo(self::aParis('2026-10-01 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `app(PerimetreDesGraphiques::class)` ; `app(VentesDuTableauDeBord::class)` ; `app(AchatsDuTableauDeBord::class)` ; `(new Collection([$lyon]), SourceDesGraphiques::Clients)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
3. $this->fail('Une lecture hors du périmètre doit être refusée.')
4. $this->assertSame(PerimetreDesGraphiques::REFUS, $refus->getMessage())
5. $this->fail('Une lecture des lignes d\'achat hors du périmètre doit être refusée.')
6. $this->assertSame(PerimetreDesGraphiques::REFUS, $refus->getMessage())
7. $this->expectException(AuthorizationException::class)
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_lignes_d_achat_ne_se_lisent_pas_sans_voir_les_achats`

- **Ligne** : 374
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : aides : `ouvrirUneSociete()`, `administrateur()` ; horloge : `$this->travelTo(self::aParis('2026-10-01 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `app(PerimetreDesGraphiques::class)` ; `app(AchatsDuTableauDeBord::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertNotContains(Graphique::EcartDesPrixDAchat, $perimetre->graphiquesVisibles())
3. $this->assertThrows(fn () => app(AchatsDuTableauDeBord::class)->lignes($perimetre, new Collection([$lyon]), '2026-01-01', '2026-12-31'), AuthorizationException::class, PerimetreDesGraphiques::REFUS)
4. $this->assertThrows(fn () => $this->series($perimetre, [Graphique::EcartDesPrixDAchat]), AuthorizationException::class, PerimetreDesGraphiques::REFUS)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_vente_a_23_h_30_en_martinique_le_31_janvier_compte_en_janvier`

- **Ligne** : 392
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : aides : `ouvrirUneSocieteSituee()` ; horloge : `$this->travelTo(self::aLHeureDe(Territoire::Martinique, '2026-01-31 23:30:00'))` ; `$this->travelTo(self::aParis('2026-03-10 12:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->vendreUneLampe($magasin, '24.00')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertInstanceOf(FauxRepertoireSirene::class, $repertoire) ⟵ TestCase::ouvrirUneSocieteSituee() → TestCase::repertoireSireneFactice()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSocieteSituee() → TestCase::ouvrirUneSociete()
3. $this->assertSame([2212, 0, 0], array_slice($serie->jeux[0]['valeurs'], 0, 3))
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_exercice_decale_a_juin_compte_par_exercice`

- **Ligne** : 411
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : aides : `ouvrirUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-05-10 10:00:00'))` ; `$this->travelTo(self::aParis('2026-08-10 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-15 12:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->vendreUneLampe($magasin, '24.00')` ; `$this->vendreUneLampe($magasin, '48.00')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertCount(12, $parMois->etiquettes)
3. $this->assertSame(array_replace(array_fill(0, 12, null), [0 => 0, 1 => 4000, 2 => 0, 3 => 0]), $parMois->jeux[0]['valeurs'], 'De juillet 2026 à juin 2027 : les mois à venir n\'ont pas de valeur.')
4. $this->assertSame(['Exercice 2025-2026', 'Exercice 2026-2027'], $series[Graphique::ChiffreDAffairesParAn->value]->etiquettes)
5. $this->assertSame([2000, 4000], $series[Graphique::ChiffreDAffairesParAn->value]->jeux[0]['valeurs'])
6. $this->assertSame('Chiffre d\'affaires HT', $series[Graphique::ChiffreDAffairesParAn->value]->jeux[0]['libelle'], 'Un exercice décalé se dit dans les étiquettes, pas dans la légende.')
7. $this->assertSame('Exercice en cours (juil. 2026 à juin 2027)', PeriodeDuTableauDeBord::ExerciceEnCours->libelle('2026-10-15', 6))
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_exercice_qui_finit_en_decembre_compte_par_annee_avec_exercice_dans_la_legende`

- **Ligne** : 438
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : aides : `ouvrirUneSociete()` ; horloge : `$this->travelTo(self::aParis('2025-11-10 10:00:00'))` ; `$this->travelTo(self::aParis('2026-08-10 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-15 12:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->vendreUneLampe($magasin, '24.00')` ; `$this->vendreUneLampe($magasin, '48.00')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame(['2025', '2026'], $serie->etiquettes)
3. $this->assertSame([['Chiffre d\'affaires HT (exercice)', [2000, 4000]]], array_map(fn (array $jeu): array => [$jeu['libelle'], $jeu['valeurs']], $serie->jeux))
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_periode_declaree_n_a_ni_credit_reporte_ni_tva_a_payer_connus`

- **Ligne** : 463
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : aides : `preparer()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-11-15 12:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(DeclarerUnCreditDeTvaAction::class)` ; `->handle($this->proprietaireDe($magasin), $magasin->societe()->firstOrFail(), '2026-10', -5000)` ; `app(TenantContext::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ SeriesDesGraphiquesTest::preparer() → TestCase::ouvrirUneSociete()
2. $this->assertSame([-400, 0, 0, 400], $duMois(9), 'Septembre laisse 4,00 € de crédit à reporter.')
3. $this->assertSame([1400, null, null, 5000], $duMois(10), 'Octobre, déclaré : ni crédit reporté ni TVA à payer connus, 50,00 € de crédit déclaré.')
4. $this->assertSame([0, 5000, 0, 5000], $duMois(11), 'Novembre part du crédit déclaré.')
5. $this->assertSame('octobre 2026, crédit déclaré : '.TextesDuCreditDeTva::euros(5000), $serie->infoBulles[10] ?? null)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_franchise_en_base_n_a_pas_de_tva_a_estimer`

- **Ligne** : 492
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : aides : `ouvrirUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-10-01 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->reglerLaSociete($magasin, ['regime_tva' => RegimeTva::FranchiseEnBase])` ; `$this->vendreUneLampe($magasin, '24.00')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertFalse($perimetre->voit(Graphique::TvaAPayerParMois))
3. $this->assertNull($chiffres['tva'])
4. $this->assertSame(['valeur' => 2400, 'variation' => null], $chiffres['ca'], 'À 0 %, la lampe se vend 24,00 € HT.')
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_societe_de_services_n_a_ni_achats_ni_marge_ni_stock`

- **Ligne** : 513
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : fabriques : `Client`, `Service (auPrixDe)` ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : `$this->travelTo(self::aParis('2026-10-01 10:00:00'))` ; comptes : `$this->actingAs($responsable)` ; constantes lues : `OCTOBRE`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertNotContains($absent, $visibles, $absent->getLabel())
3. $this->assertNull($chiffres['achats'])
4. $this->assertSame(['report' => true, 'periode' => 'octobre 2026', 'a_payer' => 1000, 'credit_a_reporter' => 0, 'calcul' => 'TVA du mois 10,00 € − crédit reporté 0,00 € (non déclaré).', 'collectee' => 1000, 'deductible' => 0, 'estimation' => null, 'avec_les_charges' => true, 'sans_celles_de_la_societe' => false, 'pastille' => ['texte' => 'estimation : crédit de TVA non déclaré', 'couleur' => 'warning']], $chiffres['tva'])
5. $this->assertSame(['TVA à payer', 1000], [$tva->jeux[5]['libelle'], $tva->jeux[5]['valeurs'][self::OCTOBRE]])
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_exoneration_regularisee_corrige_la_marge_du_mois_de_sa_regularisation`

- **Ligne** : 546
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : fabriques : `Produit`, `Fournisseur`, `Client` ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : `$this->travelTo(self::aParis('2026-10-01 09:00:00'))` ; `$this->travelTo(self::aParis('2026-10-02 10:00:00'))` ; `$this->travelTo(self::aParis('2027-03-01 09:00:00'))` ; `$this->travelTo(self::aParis('2027-03-15 12:00:00'))` ; comptes : `$this->actingAs($responsable)`.
- **Geste** : `app(ValiderFactureAchatAction::class)` ; `->handle($responsable, app(CreerFactureAchatAction::class)->handle($responsable, Fournisseur::factory()->create(['nom' => 'Grossiste Est']), [ ['prod…` ; `app(CreerFactureAchatAction::class)` ; `->handle($responsable, Fournisseur::factory()->create(['nom' => 'Grossiste Est']), [ ['produit_id' => $lampe->id, 'quantite' => 5, 'prix_unitaire_ht'…` ; `app(EmettreFactureAction::class)` ; `->handle($responsable, app(CreerFactureAction::class)->handle($responsable, $client, [['produit_id' => $lampe->id, 'quantite' => 1]], [ 'nature_opera…` ; `app(CreerFactureAction::class)` ; `->handle($responsable, $client, [['produit_id' => $lampe->id, 'quantite' => 1]], [ 'nature_operation' => NatureOperation::ExportHorsUe, 'livraison_ad…` ….
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame(['500.00', '416.67'], [(string) $export->total_ht, (string) $rectificative->total_ht])
3. $this->assertSame([44722, -8333], [$marge['oct. 2026'], $marge['mars 2027']])
4. $this->assertSame(36389, array_sum($marge))
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_fournisseur_de_deux_magasins_n_a_qu_une_barre_sans_nom_de_magasin`

- **Ligne** : 582
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : fabriques : `Produit` ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `fournisseurCreeDans()`, `responsableDeTest()` ; horloge : `$this->travelTo(self::aParis('2026-10-10 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-15 12:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `app(ValiderFactureAchatAction::class)` ; `->handle($responsable, app(CreerFactureAchatAction::class)->handle($responsable, $grossiste, [ ['produit_id' => $cable->id, 'quantite' => $quantite, …` ; `app(CreerFactureAchatAction::class)` ; `->handle($responsable, $grossiste, [ ['produit_id' => $cable->id, 'quantite' => $quantite, 'prix_unitaire_ht' => $prix, 'taux_tva' => 20], ], ['date_…` ; `$this->vendreUneLampe($lyon, '24.00')` ; `$this->vendreUneLampe($villeurbanne, '36.00')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame(['Grossiste Est'], $series[Graphique::AchatsParFournisseur->value]->etiquettes)
3. $this->assertSame(['Achats HT' => [8001]], $this->valeurs($series[Graphique::AchatsParFournisseur->value]))
4. $this->assertSame(['Lampe · Villeurbanne', 'Lampe · Lyon Centre'], $series[Graphique::MeilleursProduits->value]->etiquettes)
5. $this->assertSame(['Chiffre d\'affaires HT' => [3000, 2000]], $this->valeurs($series[Graphique::MeilleursProduits->value]))
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_barre_d_un_fournisseur_additionne_les_magasins_nets_des_avoirs_dans_la_portee`

- **Ligne** : 622
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `fournisseurCreeDans()`, `achatChez()`, `achatAuxMontantsDuFournisseur()`, `administrateur()` ; horloge : `$this->travelTo(self::aParis('2026-10-10 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-15 12:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `app(PerimetreDesGraphiques::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (11) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame('10.00', $avoir->total_ht)
3. $this->assertSame('30.01', $deVilleurbanne->total_ht)
4. $this->assertSame(['Grossiste Est'], $duProprietaire->etiquettes)
5. $this->assertSame(['Achats HT' => [7001]], $this->valeurs($duProprietaire))
6. $this->assertSame([$lyon->id], $perimetre->magasins()->modelKeys())
7. $this->assertSame(['Grossiste Est'], $deLAdministrateur->etiquettes)
8. $this->assertSame(['Achats HT' => [5000]], $this->valeurs($deLAdministrateur))
9. $this->assertStringNotContainsString('Villeurbanne', (string) $deLAdministrateur->note)
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_noms_des_fournisseurs_ne_sortent_jamais_de_la_societe`

- **Ligne** : 657
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `fournisseurCreeDans()` ; horloge : `$this->travelTo(self::aParis('2026-10-10 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(AchatsDuTableauDeBord::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
3. $this->assertEquals([$deLyon->id => 'Grossiste Est', $deVilleurbanne->id => 'Grossiste de Villeurbanne'], $noms)
4. $this->assertSame([], app(AchatsDuTableauDeBord::class)->nomsDesFournisseurs($perimetre, new Collection([$lyon]), [$deMarseille->id]))
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_meilleurs_produits_portent_leurs_deux_classements_et_aucun_autre_graphique`

- **Ligne** : 765
- **Sort** : garder
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : aides : `preparer()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(SeriesDesGraphiques::class)` ; `(new CalculDesSeries($perimetre, new ReglagesDuTableauDeBord($cartes), $cartes))`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (12) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ SeriesDesGraphiquesTest::preparer() → TestCase::ouvrirUneSociete()
2. $this->assertSame(['Chiffre d\'affaires HT' => [5000, 4000, 3000]], $this->valeurs($parChiffreDAffaires))
3. $this->assertSame(['Réparation', 'Lampe', 'Câble'], $parChiffreDAffaires->etiquettes)
4. $this->assertNotNull($parChiffreDAffaires->autreClassement)
5. $this->assertSame(['Quantité vendue' => [3, 2, 1]], $this->valeurs($parChiffreDAffaires->autreClassement))
6. $this->assertSame(['Câble', 'Lampe', 'Réparation'], $parChiffreDAffaires->autreClassement->etiquettes)
7. $this->assertSame(SerieDuGraphique::NOMBRE, $parChiffreDAffaires->autreClassement->jeux[0]['unite'])
8. $this->assertSame(['Quantité vendue' => [3, 2, 1]], $this->valeurs($parQuantite))
9. $this->assertSame(['Chiffre d\'affaires HT' => [5000, 4000, 3000]], $this->valeurs($parQuantite->autreClassement ?? throw new \LogicException('Les meilleurs produits portent leurs deux classements.')))
10. $this->assertNull($this->series($perimetre, [Graphique::ChiffreDAffairesParMois])[Graphique::ChiffreDAffairesParMois->value]->autreClassement)
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
