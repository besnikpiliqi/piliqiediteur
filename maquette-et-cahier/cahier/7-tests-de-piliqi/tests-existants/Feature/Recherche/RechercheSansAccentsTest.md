# `tests/Feature/Recherche/RechercheSansAccentsTest.php`

- **Sort du fichier** : adapter
- **Module** : 1 (7)
- **Objet** : Recherche sans casse ni accents.
- **Tests** : 7 ; **assertions** (développées dans les aides) : 27 ; sorts : adapter 7

## `test_la_recherche_ignore_la_casse_et_les_accents`

- **Ligne** : 45
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/IdentifiantDeConnexionTest` · `test_recherche_nom_ou_identifiant_ne_trouve_que_ce_que_le_lecteur_lit`
- **Données de départ** : préparation : setUp, DataProvider ; fabriques : `Magasin`, `Client` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->assertSame([$cremeBrulee->id, $cremerie->id], $trouves)
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_ligatures_et_lettres_barrees_se_cherchent_sans_accents`

- **Ligne** : 75
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Browser/Coquille/ListesTest` · `test_filtrer_trier_chercher_sans_appel`
- **Données de départ** : préparation : setUp, DataProvider ; fabriques : `Magasin`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->assertSame([$trouve->id], RechercheSansAccents::appliquer(Produit::query(), $terme, ['nom'])->pluck('id')->all())
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_symbole_se_cherche_tel_qu_il_s_ecrit`

- **Ligne** : 104
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Browser/Coquille/ListesTest` · `test_filtrer_trier_chercher_sans_appel`
- **Données de départ** : préparation : setUp, DataProvider ; fabriques : `Magasin`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->assertSame($attendus, RechercheSansAccents::appliquer(Produit::query(), $terme, ['nom'])->orderBy('id')->pluck('nom')->all())
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_base_plie_chaque_caractere_selon_unicode`

- **Ligne** : 126
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/IdentifiantDeConnexionTest` · `test_recherche_nom_ou_identifiant_ne_trouve_que_ce_que_le_lecteur_lit`
- **Entrée à créer** : `tests/Feature/Recherche/RechercheSansAccentsTest` · `test_la_base_plie_chaque_caractere_selon_unicode` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : préparation : setUp ; fabriques : `Magasin` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `DB::selectOne('select '.RechercheSansAccents::FONCTION_SQL.'(?) as pliage', [$texte])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertCount(count($caracteres), $pliesSelonUnicode)
2. $this->assertCount(count($caracteres), $pliesParLaBase)
3. $this->assertSame(array_combine(array_keys($caracteres), $pliesSelonUnicode), array_combine(array_keys($caracteres), $pliesParLaBase),)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_aucun_accent_ne_reste_une_fois_plie_hors_des_marques_qui_n_en_sont_pas`

- **Ligne** : 165
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/IdentifiantDeConnexionTest` · `test_identifiant_montre_seulement_a_qui_le_lit`
- **Entrée à créer** : `tests/Feature/Recherche/RechercheSansAccentsTest` · `test_aucun_accent_ne_reste_une_fois_plie_hors_des_marques_qui_n_en_sont_pas` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : préparation : setUp ; fabriques : `Magasin` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `DB::selectOne('select '.RechercheSansAccents::FONCTION_SQL.'(?) as pliage', [implode("\n", $caracteres)])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertSame(['e', 'ω', 'ж', ''], [$plies[0x00C9], $plies[0x1FFC], $plies[0x04C1], $plies[0x0301]])
2. $this->assertContains(0x0483, $gardentUneMarque)
3. $this->assertSame("\u{05E9}\u{05C1}", $plies[0xFB2A])
4. $this->assertSame([], $horsDesMarquesVoulues)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_colonne_d_une_fiche_liee_se_cherche_de_meme`

- **Ligne** : 190
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Browser/Coquille/ListesTest` · `test_filtrer_trier_chercher_sans_appel`
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Produit`, `Fournisseur` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->assertSame([$fromage->id], $trouves)
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_caracteres_joker_tapes_se_cherchent_tels_quels`

- **Ligne** : 206
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Browser/Coquille/ListesTest` · `test_filtrer_trier_chercher_sans_appel`
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertSame([$remise->id], RechercheSansAccents::appliquer(Produit::query(), '50%', ['nom'])->pluck('id')->all())
2. $this->assertSame([$reference->id], RechercheSansAccents::appliquer(Produit::query(), 'a_b', ['reference'])->pluck('id')->all())
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
