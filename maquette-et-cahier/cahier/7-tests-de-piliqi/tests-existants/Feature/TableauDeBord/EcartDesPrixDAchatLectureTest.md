# `tests/Feature/TableauDeBord/EcartDesPrixDAchatLectureTest.php`

- **Sort du fichier** : adapter
- **Module** : 11 (16)
- **Objet** : Tableau de bord et graphiques.
- **Tests** : 16 ; **assertions** (développées dans les aides) : 107 ; sorts : adapter 16

## `test_les_achats_de_la_maquette_donnent_sa_lecture_pour_chacun_des_24_etats`

- **Ligne** : 59
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : fabriques : `Fournisseur` ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : `$this->travelTo(self::aParis('2026-11-13 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame(array_column(LectureDesFixtures::verite()['jeu']['produits'], 'nom'), array_keys($produits))
3. $this->assertSame(array_values($produits), collect($produits)->sort()->values()->all(), 'Les produits naissent dans l\'ordre de la maquette : leur identifiant croît avec lui.')
4. $this->assertNotNull($calcul)
5. $this->assertNull($ecart, "Affichage {$affichage}, mois {$mois} : premier écart avec la maquette : {$ecart}")
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_achat_date_du_31_janvier_et_valide_le_1er_fevrier_compte_en_janvier`

- **Ligne** : 90
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : aides : `ouvrirUneSociete()`, `produit()` ; horloge : `$this->travelTo(self::aParis('2026-02-01 12:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame([['Lampe', 31, 3, 600, 300]], $this->comparaisons($serie, 10), 'Janvier est le onzième mois des douze derniers mois de février 2026.')
3. $this->assertNotNull($calcul) ⟵ EcartDesPrixDAchatLectureTest::comparaisons()
4. $this->assertSame([], $this->comparaisons($serie, 11))
5. $this->assertNotNull($calcul) ⟵ EcartDesPrixDAchatLectureTest::comparaisons()
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_achat_sans_date_valide_a_23_h_30_en_martinique_le_31_janvier_compte_en_janvier`

- **Ligne** : 110
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : aides : `ouvrirUneSocieteSituee()`, `produit()` ; horloge : `$this->travelTo(self::aLHeureDe(Territoire::Martinique, '2026-01-31 23:30:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertInstanceOf(FauxRepertoireSirene::class, $repertoire) ⟵ TestCase::ouvrirUneSocieteSituee() → TestCase::repertoireSireneFactice()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSocieteSituee() → TestCase::ouvrirUneSociete()
3. $this->assertSame([['Lampe', 31, 2, 800, 600]], $this->comparaisons($serie, 10))
4. $this->assertNotNull($calcul) ⟵ EcartDesPrixDAchatLectureTest::comparaisons()
5. $this->assertSame([], $this->comparaisons($serie, 11))
6. $this->assertNotNull($calcul) ⟵ EcartDesPrixDAchatLectureTest::comparaisons()
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_achat_d_avant_la_periode_n_est_jamais_le_prix_de_depart`

- **Ligne** : 129
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : aides : `ouvrirUneSociete()`, `produit()` ; horloge : `$this->travelTo(self::aParis('2026-11-13 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertNotNull($calcul)
3. $this->assertSame(['Lampe'], $calcul['produits'])
4. $this->assertSame(500, $calcul['calculDeLaPeriode']['lignes'][0]['ref']['c'])
5. $this->assertSame([300, 0], [$calcul['calculDeLaPeriode']['hausses'], $calcul['calculDeLaPeriode']['baisses']])
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_achat_date_d_un_mois_a_venir_compte_dans_l_annee_en_cours_et_pas_dans_les_douze_derniers_mois`

- **Ligne** : 151
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : aides : `ouvrirUneSociete()`, `produit()` ; horloge : `$this->travelTo(self::aParis('2026-11-13 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame([['Lampe', 20, 2, 800, 600]], $this->comparaisons($anneeEnCours, 11))
3. $this->assertNotNull($calcul) ⟵ EcartDesPrixDAchatLectureTest::comparaisons()
4. $this->assertSame([], $douzeMois->ecartDesPrixDAchat['produits'] ?? null)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_prix_d_un_achat_se_calcule_en_centimes_avec_un_seul_arrondi`

- **Ligne** : 176
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : aides : `ouvrirUneSociete()`, `produit()` ; horloge : `$this->travelTo(self::aParis('2026-11-13 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertNotNull($calcul) ⟵ EcartDesPrixDAchatLectureTest::comparaisons()
3. $this->assertSame(array_map(fn (string $nom, array $cas): array => [$nom, $cas[1]], array_keys($cas), array_values($cas)), $obtenus)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_brouillon_un_avoir_fournisseur_et_un_inventaire_d_ouverture_ne_comptent_pas`

- **Ligne** : 209
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : aides : `ouvrirUneSociete()`, `produit()`, `responsableDeTest()` ; horloge : `$this->travelTo(self::aParis('2026-11-13 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `app(EmettreAvoirFournisseurAction::class)` ; `->handle($auteur, app(CreerAvoirFournisseurAction::class)->handle($auteur, $achat, [['ligne_achat_id' => $achat->lignes->sole()->getKey(), 'quantite'…` ; `app(CreerAvoirFournisseurAction::class)` ; `->handle($auteur, $achat, [['ligne_achat_id' => $achat->lignes->sole()->getKey(), 'quantite' => 2]], 'Produit défectueux')` ; `app(ValiderInventaireOuvertureAction::class)` ; `->handle($auteur, app(CreerInventaireOuvertureAction::class)->handle($auteur, [['produit' => ['nom' => 'Théière', 'reference' => 'THEIERE', 'prix_ven…` ; `app(CreerInventaireOuvertureAction::class)` ….
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertNotNull($calcul)
3. $this->assertSame(['Lampe'], $calcul['produits'], 'L\'inventaire d\'ouverture et son produit ne comptent pas.')
4. $this->assertSame([['Lampe', 5, 4, 600, 400]], array_map(fn (array $pas): array => ['Lampe', $pas['e']['j'], $pas['e']['q'], $pas['e']['c'], $pas['ecart']], $calcul['calculs'][11]['pas']))
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_deux_achats_du_meme_jour_se_depart_agent_par_le_rang_de_validation`

- **Ligne** : 236
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : aides : `ouvrirUneSociete()`, `produit()`, `responsableDeTest()` ; horloge : `$this->travelTo(self::aParis('2026-11-13 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `app(ValiderFactureAchatAction::class)` ; `->handle($auteur, $economique, (string) Str::uuid())` ; `->handle($auteur, $cherte, (string) Str::uuid())`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame([['Lampe', 4, 1, 800, 300]], $this->comparaisons($serie, 11))
3. $this->assertNotNull($calcul) ⟵ EcartDesPrixDAchatLectureTest::comparaisons()
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_facture_validee_corrigee_apres_coup_donne_son_prix_corrige`

- **Ligne** : 259
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : aides : `ouvrirUneSociete()`, `produit()`, `responsableDeTest()` ; horloge : `$this->travelTo(self::aParis('2026-11-13 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `app(ModifierFactureAchatAction::class)` ; `->handle($auteur, $achat, $achat->fournisseur()->firstOrFail(), [['produit_id' => $lampe->getKey(), 'quantite' => 2, 'prix_unitaire_ht' => '7.50', 't…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame([['Lampe', 5, 2, 600, 200]], $this->comparaisons($this->serie($perimetre), 11))
3. $this->assertNotNull($calcul) ⟵ EcartDesPrixDAchatLectureTest::comparaisons()
4. $this->assertSame([['Lampe', 5, 2, 750, 500]], $this->comparaisons($this->serie($perimetre), 11))
5. $this->assertNotNull($calcul) ⟵ EcartDesPrixDAchatLectureTest::comparaisons()
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_produit_renomme_porte_son_nom_actuel_et_un_produit_archive_reste_nomme`

- **Ligne** : 282
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : aides : `ouvrirUneSociete()`, `produit()` ; horloge : `$this->travelTo(self::aParis('2026-11-13 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertNotNull($calcul)
3. $this->assertSame(['Lampe de chevet en bois', 'Bougie'], $calcul['produits'])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_deux_magasins_ne_melangent_jamais_leurs_prix_et_le_nom_dit_le_magasin`

- **Ligne** : 307
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `produit()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-11-13 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `app(PerimetreDesGraphiques::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertNotNull($deLaSociete)
3. $this->assertNotNull($duMagasin)
4. $this->assertSame(['Lampe · Lyon Centre', 'Lampe · Villeurbanne'], $deLaSociete['produits'])
5. $this->assertSame([100, 200, 300], [$deLaSociete['calculs'][11]['pas'][0]['ecart'], $deLaSociete['calculs'][11]['pas'][1]['ecart'], $deLaSociete['calculs'][11]['ecart']])
6. $this->assertSame(['Lampe'], $duMagasin['produits'])
7. $this->assertSame(200, $duMagasin['calculs'][11]['ecart'])
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_achat_d_une_autre_societe_ne_change_rien_et_un_magasin_hors_du_perimetre_est_refuse`

- **Ligne** : 338
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `produit()`, `administrateur()` ; horloge : `$this->travelTo(self::aParis('2026-11-13 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `app(PerimetreDesGraphiques::class)` ; `app(AchatsDuTableauDeBord::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
3. $this->assertSame($avant, $this->serie($this->perimetreDuProprietaire($lyon))->ecartDesPrixDAchat, 'Les achats d\'une autre société ne changent aucun nombre.')
4. $this->fail('Une lecture hors du périmètre doit être refusée.')
5. $this->assertSame(PerimetreDesGraphiques::REFUS, $refus->getMessage())
6. $this->assertSame(0, $this->requetesSur('lignes_achat'), 'Un magasin refusé ne fait rien lire.')
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_magasin_ou_l_on_ne_voit_pas_les_achats_sort_du_calcul_sans_etre_nomme`

- **Ligne** : 376
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `produit()`, `administrateur()` ; horloge : `$this->travelTo(self::aParis('2026-11-13 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `app(PerimetreDesGraphiques::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame(['Lampe'], $serie->ecartDesPrixDAchat['produits'] ?? null, 'Villeurbanne sort du calcul : les prix de Lyon seuls sont comptés, et avec un seul magasin compté le nom ne dit pas le magasin.')
3. $this->assertSame('1 magasin n\'est pas compté : vous n\'y voyez pas les achats.', $serie->note)
4. $this->assertStringNotContainsString('Villeurbanne', (string) $serie->note)
5. $this->assertNotNull($serie->ecartDesPrixDAchat, 'La phrase grise ne fait pas disparaître le calcul de la carte.')
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_societe_de_services_n_a_pas_la_carte`

- **Ligne** : 407
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : aides : `ouvrirUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-11-13 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertFalse($perimetre->voit(Graphique::EcartDesPrixDAchat))
3. $this->assertNotContains(Graphique::EcartDesPrixDAchat, $perimetre->graphiquesVisibles())
4. $this->assertThrows(fn () => $this->serie($perimetre), AuthorizationException::class, PerimetreDesGraphiques::REFUS)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_lecture_des_lignes_est_une_seule_requete_quel_que_soit_le_nombre_de_magasins`

- **Ligne** : 423
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `produit()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-11-13 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame([1, 1], [$unMagasin, $troisMagasins])
3. $this->assertNotNull($serie->ecartDesPrixDAchat)
4. $this->assertCount(3, $serie->ecartDesPrixDAchat['produits'])
5. $this->assertIsArray($requete)
6. $this->assertStringContainsString($filtre, (string) $requete['query'])
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_magasin_sans_achat_valide_ne_rend_aucune_ligne`

- **Ligne** : 463
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : aides : `ouvrirUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-11-13 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame([], $serie->ecartDesPrixDAchat['produits'] ?? null)
3. $this->assertSame([], $serie->jeux)
4. $this->assertCount(12, $serie->etiquettes)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
