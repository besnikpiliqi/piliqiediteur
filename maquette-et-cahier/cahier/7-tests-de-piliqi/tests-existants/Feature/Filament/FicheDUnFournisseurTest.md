# `tests/Feature/Filament/FicheDUnFournisseurTest.php`

- **Sort du fichier** : adapter
- **Module** : 4 (17)
- **Objet** : Écrans des clients, des fournisseurs et des services.
- **Tests** : 17 ; **assertions** (développées dans les aides) : 160 ; sorts : adapter 17

## `test_la_fiche_ne_montre_que_les_achats_et_les_avoirs_du_magasin`

- **Ligne** : 86
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `unFournisseurAcheteDansLesDeuxMagasins()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(ViewFournisseur::class, ['record' => $lus['fournisseur']->getRouteKey()])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. ->assertSuccessful()
4. ->assertSee('Achats dans ce magasin')
5. ->assertSee($lus['deLyon2'])
6. ->assertSee($lus['avoir'])
7. ->assertSee('Brouillon')
8. ->assertDontSee($lus['deLyon1'])
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_fiche_ne_montre_ni_l_auteur_ni_le_magasin_ni_les_dates_de_la_fiche`

- **Ligne** : 105
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `proprietaireDe()`, `fournisseurCreeDans()`, `achatChez()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(GererLesFournisseursDeLaSocieteAction::class)` ; `Livewire::test(ViewFournisseur::class, ['record' => $fournisseur->getRouteKey()])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (11) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. ->assertSuccessful()
4. ->assertSee($fournisseur->nom)
5. ->assertDontSee('Lyon 1')
6. ->assertDontSee($proprietaire->name)
7. ->assertDontSee('Créée')
8. ->assertDontSee('dernière modification')
9. ->assertDontSee('espace de la société')
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_etat_de_la_fiche_ne_garde_ni_les_auteurs_ni_le_magasin_de_ses_ecritures`

- **Ligne** : 133
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `fournisseurCreePar()`, `membre()`, `fournisseurModifiePar()`, `responsable()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(ViewFournisseur::class, ['record' => $fiche->getRouteKey()])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (12) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. ->assertSuccessful()
4. ->assertSee('Grossiste Lyonnais')
5. ->assertSee('04 72 00 00 00')
6. $this->assertSame([], array_values(array_diff(array_map(strval(...), array_keys($valeurs)), $champs)), "L'état « {$propriete} » de la page ne garde que les champs de la fiche.") ⟵ TestCase::assertQueLaPageNeGardeQueLesChampsDuFournisseur()
7. $this->assertNotContains($magasin, $valeurs) ⟵ TestCase::assertQueLaPageNeGardeQueLesChampsDuFournisseur()
8. $this->assertNotContains((string) $magasin, $valeurs) ⟵ TestCase::assertQueLaPageNeGardeQueLesChampsDuFournisseur()
9. $this->assertStringNotContainsString($absent, $html) ⟵ TestCase::assertQueLaPageNeGardeQueLesChampsDuFournisseur()
10. $this->assertQueLaPageNeGardeQueLesChampsDuFournisseur($page, [$this->lyon1->id], ['Odile Marchand', 'Victor Renaud', 'Lyon 1'])
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_fiche_ecrit_le_nom_du_pays`

- **Ligne** : 151
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `fournisseurCreeDans()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(ViewFournisseur::class, ['record' => $francais->getRouteKey()])` ; `Livewire::test(ViewFournisseur::class, ['record' => $belge->getRouteKey()])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. ->assertSuccessful()
4. ->assertSee('France')
5. ->assertSuccessful()
6. ->assertSee('Belgique')
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_total_ne_compte_que_les_achats_valides_et_les_avoirs_emis`

- **Ligne** : 165
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `unFournisseurAcheteDansLesDeuxMagasins()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(ViewFournisseur::class, ['record' => $lus['fournisseur']->getRouteKey()])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (12) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. ->assertSee('Total des achats validés')
4. ->assertSee($this->euros(2000))
5. ->assertSee($this->euros(2400))
6. ->assertSee('Les brouillons ne comptent pas dans le total.')
7. ->assertSee('Total des avoirs émis')
8. ->assertSee($this->euros(1000))
9. ->assertSee($this->euros(1200))
10. ->assertDontSee($this->euros(2700))
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_tableau_des_avoirs_dit_que_les_brouillons_ne_comptent_pas_dans_le_total`

- **Ligne** : 187
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `fournisseurCreeDans()`, `achatChez()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(ViewFournisseur::class, ['record' => $fournisseur->getRouteKey()])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. ->assertSee('Aucun avoir de ce fournisseur dans ce magasin.')
4. ->assertDontSee('Total des avoirs émis')
5. $this->assertSame(1, substr_count($sansAvoir->html(true), 'Les brouillons ne comptent pas dans le total.'))
6. ->assertSeeInOrder(['Avoirs fournisseur dans ce magasin', 'Brouillon', 'Total des avoirs émis', $this->euros(1000), $this->euros(1200), 'Les brouillons ne comptent pas dans le total.'])
7. ->assertDontSee($this->euros(1300))
8. $this->assertSame(2, substr_count($avecAvoirs->html(true), 'Les brouillons ne comptent pas dans le total.'))
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_fiche_additionne_les_ttc_qu_ecrivent_les_factures_du_fournisseur`

- **Ligne** : 218
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `fournisseurCreeDans()`, `achatAuxMontantsDuFournisseur()`, `achatChez()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(ViewFournisseur::class, ['record' => $fournisseur->getRouteKey()])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (12) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. ->assertSeeInOrder([(string) $deuxTaux->numero, $this->euros(1333), $this->euros(1552)])
4. ->assertSeeInOrder([(string) $tvaEcrite->numero, $this->euros(1000), $this->euros(1201)])
5. ->assertSee($this->euros(3))
6. ->assertSee($this->euros(4))
7. ->assertSeeInOrder(['Total des achats validés', $this->euros(2339), $this->euros(2761)])
8. ->assertDontSee($this->euros(1200))
9. ->assertDontSee($this->euros(1551))
10. ->assertDontSee($this->euros(2758))
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_deux_achats_de_trois_centimes_se_totalisent_a_huit_centimes`

- **Ligne** : 242
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `fournisseurCreeDans()`, `achatChez()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(ViewFournisseur::class, ['record' => $fournisseur->getRouteKey()])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. ->assertSeeInOrder(['Total des achats validés', $this->euros(6), $this->euros(8)])
4. ->assertDontSee($this->euros(7))
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_sans_achat_ni_avoir_dans_ce_magasin_la_fiche_le_dit`

- **Ligne** : 258
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `fournisseurCreeDans()`, `achatChez()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(ViewFournisseur::class, ['record' => $fournisseur->getRouteKey()])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. ->assertSee('Aucun achat de ce fournisseur dans ce magasin.')
4. ->assertSee('Aucun avoir de ce fournisseur dans ce magasin.')
5. ->assertDontSee((string) $deLyon1->numero)
6. ->assertDontSee('Total des achats validés')
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_compte_qui_ne_voit_pas_les_achats_n_a_pas_leur_tableau`

- **Ligne** : 275
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `unFournisseurAcheteDansLesDeuxMagasins()`, `membre()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(ViewFournisseur::class, ['record' => $lus['fournisseur']->getRouteKey()])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (12) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. ->assertSuccessful()
4. ->assertSee('Grossiste Lyonnais')
5. ->assertDontSee('Achats dans ce magasin')
6. ->assertDontSee('Avoirs fournisseur dans ce magasin')
7. ->assertDontSee($lus['deLyon2'])
8. ->assertSee('Achats dans ce magasin')
9. ->assertSee($lus['deLyon2'])
10. ->assertDontSee('Avoirs fournisseur dans ce magasin')
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_numero_d_un_achat_mene_a_sa_fiche_pour_qui_peut_la_voir`

- **Ligne** : 299
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `fournisseurCreeDans()`, `achatChez()`, `responsable()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(ViewFournisseur::class, ['record' => $fournisseur->getRouteKey()])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. ->assertSeeHtml('href="'.FactureAchatResource::getUrl('view', ['record' => $achat], panel: 'app', tenant: $this->lyon2).'"')
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_fiche_d_un_fournisseur_d_une_autre_societe_repond_404`

- **Ligne** : 314
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `fournisseurCreeDans()`, `responsable()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : `$this->actingAs($this->responsable($this->lyon2))` ; `$this->actingAs($this->responsable($this->marseille))`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. ->assertSuccessful()
4. ->assertSee('Grossiste Lyonnais')
5. ->assertNotFound()
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_fiche_d_un_fournisseur_archive_n_est_plus_lue_dans_un_magasin`

- **Ligne** : 333
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `fournisseurCreeDans()`, `responsable()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : `$this->actingAs($this->responsable($this->lyon2))`.
- **Geste** : `$this->archiverLeFournisseurDeLaSociete($fournisseur)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. ->assertNotFound()
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_modifier_depuis_la_fiche_selon_les_droits_et_jamais_archiver`

- **Ligne** : 347
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `fournisseurCreeDans()`, `membre()`, `responsable()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(ViewFournisseur::class, ['record' => $fournisseur->getRouteKey()])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. ->assertActionVisible('edit')
4. ->assertActionDoesNotExist('archiver')
5. ->assertActionDoesNotExist('delete')
6. ->assertActionHidden('edit')
7. ->assertActionDoesNotExist('archiver')
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_colonne_dernier_achat_ici_ne_lit_que_le_magasin`

- **Ligne** : 371
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `fournisseurCreeDans()`, `achatChez()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(ListFournisseurs::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. ->assertCanSeeTableRecords([$ailleurs, $ici, $brouillon])
4. ->assertTableColumnStateSet('dernier_achat', null, (string) $ailleurs->getKey())
5. ->assertTableColumnStateSet('dernier_achat', '02/10/2026', (string) $ici->getKey())
6. ->assertTableColumnStateSet('dernier_achat', null, (string) $brouillon->getKey())
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_compte_qui_ne_voit_pas_les_achats_n_a_ni_la_colonne_ni_la_date_du_dernier_achat`

- **Ligne** : 398
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `fournisseurCreeDans()`, `achatChez()`, `membre()`, `collaborateurDuCabinetLie()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(ListFournisseurs::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
  - A8 : aucun compte d'un cabinet n'ouvre un établissement du client ; il lit dans le dossier du client (`cabinets.md`, 07/12/2026).
  - A11 : ce que le test permet au cabinet chez son client hors des huit cases devient refusé ; ses refus restent, sans condition (`cabinets.md`).
- **Assertions** (16) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet()
4. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
5. ->assertSuccessful()
6. ->assertCanSeeTableRecords([$fournisseur])
7. ->assertTableColumnHidden('dernier_achat')
8. ->assertDontSee('Dernier achat ici')
9. ->assertDontSee('02/10/2026')
10. $this->assertSame([], self::lisantLeDernierAchat($requetes))
11. ->assertTableColumnVisible('dernier_achat')
12. ->assertSee('Dernier achat ici')
13. ->assertTableColumnStateSet('dernier_achat', '02/10/2026', (string) $fournisseur->getKey())
14. $this->assertNotSame([], self::lisantLeDernierAchat($requetes))
15. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
16. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_ligne_mene_a_la_fiche_et_la_liste_n_archive_rien`

- **Ligne** : 467
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `fournisseurCreeDans()`, `responsable()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(ListFournisseurs::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. ->assertTableActionExists('view')
4. ->assertTableActionExists('edit')
5. ->assertTableActionDoesNotExist('delete')
6. ->assertTableActionDoesNotExist('restore')
7. $this->assertSame(FournisseurResource::getUrl('view', ['record' => $fournisseur], panel: 'app', tenant: $this->lyon2), $page->instance()->getTable()->getRecordUrl($fournisseur))
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
