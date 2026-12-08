# `tests/Feature/Societe/FournisseursDeLaSocietePageTest.php`

- **Sort du fichier** : adapter
- **Module** : 4 (41)
- **Objet** : Page des fournisseurs de la société.
- **Tests** : 41 ; **assertions** (développées dans les aides) : 411 ; sorts : adapter 41

## `test_le_proprietaire_voit_toutes_les_fiches_de_la_societe_et_jamais_celles_d_une_autre`

- **Ligne** : 172
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `fournisseurCreeDans()`, `proprietaire()`, `societe()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->archiverLeFournisseurDeLaSociete($archivee)` ; `Livewire::test(ListFournisseursDeLaSociete::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (12) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. ->assertSuccessful()
4. ->assertCanSeeTableRecords([$deLyon1, $deLyon2, $deLaSociete])
5. ->assertCanNotSeeTableRecords([$archivee, $deMarseille])
6. ->assertCountTableRecords(3)
7. ->assertCanSeeTableRecords([$deLyon1, $deLyon2, $deLaSociete, $archivee])
8. ->assertCanNotSeeTableRecords([$deMarseille])
9. ->assertCanSeeTableRecords([$archivee])
10. ->assertCanNotSeeTableRecords([$deLyon1, $deLyon2, $deLaSociete, $deMarseille])
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_proprietaire_d_une_autre_societe_ne_voit_que_ses_fiches`

- **Ligne** : 198
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `fournisseurCreeDans()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(ListFournisseursDeLaSociete::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. ->assertCanSeeTableRecords([$deMarseille])
4. ->assertCanNotSeeTableRecords([$deLyon])
5. ->assertCountTableRecords(1)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_colonne_creee_dans_ne_nomme_que_les_magasins_de_la_portee`

- **Ligne** : 216
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `fournisseurCreeDans()`, `proprietaire()`, `societe()`, `administrateurQuiGere()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(ListFournisseursDeLaSociete::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (13) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. ->assertTableColumnStateSet('cree_dans', 'Lyon 1', $this->cle($deLyon1))
4. ->assertTableColumnStateSet('cree_dans', 'Lyon 2', $this->cle($deLyon2))
5. ->assertTableColumnStateSet('cree_dans', 'La société', $this->cle($deLaSociete))
6. ->assertSee('Lyon 2')
7. ->assertTableColumnStateSet('cree_dans', 'Lyon 1', $this->cle($deLyon1))
8. ->assertTableColumnStateSet('cree_dans', '—', $this->cle($deLyon2))
9. ->assertTableColumnStateSet('cree_dans', 'La société', $this->cle($deLaSociete))
10. ->assertSee('Lyon 1')
11. ->assertDontSee('Lyon 2')
12. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
13. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_colonne_des_achats_valides_ne_compte_que_les_magasins_de_la_portee`

- **Ligne** : 244
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `unFournisseurAcheteDansLesDeuxMagasins()`, `fournisseurCreeDans()`, `achatChez()`, `proprietaire()`, `administrateurQuiGere()`, `societe()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(ListFournisseursDeLaSociete::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. ->assertTableColumnStateSet('achats_valides', $attendu, $this->cle($fournisseur))
4. ->assertTableColumnStateSet('achats_valides', 0, $this->cle($sansAchat))
5. ->assertCanNotSeeTableRecords([$deMarseille])
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_recherche_ignore_la_casse_et_les_accents`

- **Ligne** : 269
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `fournisseurCreeDans()`, `societe()`, `proprietaire()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(ListFournisseursDeLaSociete::class)` ; `->searchTable('CREME')` ; `->searchTable('98765432100019')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. ->assertCanSeeTableRecords([$creme])
4. ->assertCanNotSeeTableRecords([$autre, $deMarseille])
5. ->assertCanSeeTableRecords([$autre])
6. ->assertCanNotSeeTableRecords([$creme, $deMarseille])
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_liste_vide_le_dit`

- **Ligne** : 288
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `societe()`, `proprietaire()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(ListFournisseursDeLaSociete::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. ->assertSee('Aucun fournisseur pour le moment')
4. ->assertSee('Créez le premier fournisseur de la société ici')
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_seuls_le_proprietaire_et_l_administrateur_coche_ouvrent_les_pages`

- **Ligne** : 305
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `fournisseurCreeDans()`, `collaborateurDuCabinetLie()`, `proprietaireDuCabinet()`, `administrateur()`, `responsable()`, `membre()`, `proprietaire()`, `administrateurQuiGere()`, `societe()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->archiverLeFournisseurDeLaSociete($archivee)` ; `Livewire::test(ListFournisseursDeLaSociete::class)` ; `Livewire::test(VoirFournisseurDeLaSociete::class, ['record' => $fiche->getRouteKey()])` ; `Livewire::test(ModifierFournisseurDeLaSociete::class, ['record' => $fiche->getRouteKey()])` ; `Livewire::test(VoirFournisseurDeLaSociete::class, ['record' => $archivee->getRouteKey()])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (15) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet()
4. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
5. $this->assertTrue(FournisseurDeLaSocieteResource::canViewAny())
6. ->assertSuccessful()
7. ->assertSuccessful()
8. ->assertSuccessful()
9. $this->assertFalse(FournisseurDeLaSocieteResource::canViewAny(), $nom)
10. ->assertForbidden()
11. ->assertForbidden()
12. ->assertForbidden()
13. ->assertForbidden()
14. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
15. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_expert_comptable_de_la_societe_n_ouvre_aucune_page`

- **Ligne** : 343
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `fournisseurCreeDans()`, `societe()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(ListFournisseursDeLaSociete::class)` ; `Livewire::test(VoirFournisseurDeLaSociete::class, ['record' => $fiche->getRouteKey()])` ; `Livewire::test(ModifierFournisseurDeLaSociete::class, ['record' => $fiche->getRouteKey()])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. $this->assertFalse(FournisseurDeLaSocieteResource::canViewAny())
4. ->assertForbidden()
5. ->assertForbidden()
6. ->assertForbidden()
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_adresses_des_pages_repondent_403_a_un_compte_sans_le_droit`

- **Ligne** : 359
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `fournisseurCreeDans()`, `societe()`, `administrateur()`, `responsable()`, `proprietaire()`, `administrateurQuiGere()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : `$this->actingAs($compte)`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. ->assertForbidden()
4. ->assertOk()
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_fiche_d_une_autre_societe_repond_404`

- **Ligne** : 386
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `fournisseurCreeDans()`, `proprietaire()`, `societe()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : `$this->actingAs($this->proprietaire())` ; `$this->actingAs($this->proprietaireDe($this->marseille))`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. ->assertNotFound()
4. ->assertNotFound()
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_societe_de_services_ou_sans_magasin_n_a_pas_la_page`

- **Ligne** : 408
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `inscrireUneSociete()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(ListFournisseursDeLaSociete::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
  - A7 : le cabinet a ses propres établissements (`CLAUDE.md`, « Produit »).
  - A12 : la part d'une société sans aucun établissement sort de l'assertion (`societe-et-etablissements.md`, 08/12/2026).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
4. $this->assertFalse(FournisseurDeLaSocieteResource::canViewAny())
5. ->assertForbidden()
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_menu_ne_montre_a_l_administrateur_que_ce_que_ses_autorisations_ouvrent`

- **Ligne** : 431
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `fournisseurCreeDans()`, `societe()`, `proprietaire()`, `administrateurQuiGere()`, `administrateur()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (14) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. ->assertOk()
4. ->assertSee($fournisseurs, false)
5. ->assertSee($journal, false)
6. ->assertOk()
7. ->assertSee($fournisseurs, false)
8. ->assertDontSee($journal, false)
9. ->assertDontSee($cabinet, false)
10. ->assertOk()
11. ->assertDontSee($fournisseurs, false)
12. ->assertDontSee($journal, false)
13. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
14. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_phrase_de_la_fiche_ne_nomme_que_les_magasins_de_la_portee`

- **Ligne** : 480
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `proprietaire()`, `fournisseurCreeDans()`, `societe()`, `administrateurQuiGere()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-12 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-14 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(VoirFournisseurDeLaSociete::class, ['record' => $deLyon1->getRouteKey()])` ; `Livewire::test(VoirFournisseurDeLaSociete::class, ['record' => $deLyon2->getRouteKey()])` ; `Livewire::test(VoirFournisseurDeLaSociete::class, ['record' => $deLaSociete->getRouteKey()])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (17) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. ->assertSee('Créée le 09/10/2026 dans le magasin Lyon 1 ; dernière modification le 09/10/2026 dans le magasin Lyon 1.')
4. ->assertSee('Créée le 12/10/2026 dans le magasin Lyon 2 ; dernière modification le 12/10/2026 dans le magasin Lyon 2.')
5. ->assertSee('Créée le 14/10/2026 dans l\'espace de la société par '.$proprietaire->name.' ; dernière modification le 14/10/2026 dans l\'espace de la société par '.$proprietaire->name.'.')
6. ->assertSee('Créée le 09/10/2026 dans le magasin Lyon 1 ; dernière modification le 09/10/2026 dans le magasin Lyon 1.')
7. ->assertSuccessful()
8. ->assertSee('Grossiste Bêta')
9. ->assertDontSee('Créée le')
10. ->assertDontSee('ernière modification')
11. ->assertDontSee('Lyon 2')
12. ->assertDontSee('dans le magasin')
13. $this->assertStringNotContainsString($forme, $html, "La page ne dit pas le jour {$jour} d'une écriture hors de la portée.") ⟵ FournisseursDeLaSocietePageTest::assertQueLaPageNeDitPasCeJour()
14. $this->assertQueLaPageNeDitPasCeJour($page, '2026-10-12')
15. ->assertSee('Créée le 14/10/2026 dans l\'espace de la société par '.$proprietaire->name.' ; dernière modification le 14/10/2026 dans l\'espace de la société par '.$proprietaire->name.'.')
16. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
17. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_phrase_de_la_fiche_ne_dit_ni_le_magasin_ni_l_auteur_d_une_ecriture_hors_de_la_portee`

- **Ligne** : 524
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `proprietaire()`, `membre()`, `fournisseurCreePar()`, `fournisseurModifiePar()`, `societe()`, `administrateurQuiGere()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-10 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-11 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-12 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(VoirFournisseurDeLaSociete::class, ['record' => $fiche->getRouteKey()])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (15) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. ->assertSuccessful()
4. ->assertSee($phrase)
5. ->assertSuccessful()
6. ->assertSee($fiche->nom)
7. ->assertDontSee($partiesAbsentes)
8. ->assertDontSee('Lyon 2')
9. ->assertDontSee('Odile Marchand')
10. ->assertDontSee('Victor Renaud')
11. $page->assertSee($phrase)
12. $this->assertStringNotContainsString($forme, $html, "La page ne dit pas le jour {$jour} d'une écriture hors de la portée.") ⟵ FournisseursDeLaSocietePageTest::assertQueLaPageNeDitPasCeJour()
13. $this->assertQueLaPageNeDitPasCeJour($page, $jour)
14. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
15. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_tri_force_sur_une_date_d_ecriture_ne_change_pas_l_ordre_de_la_liste`

- **Ligne** : 597
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `fournisseurCreeDans()`, `membre()`, `fournisseurModifiePar()`, `proprietaire()`, `administrateurQuiGere()`, `societe()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-10 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-11 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-12 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(ListFournisseursDeLaSociete::class)` ; `->sortTable($colonne, 'asc')` ; `->sortTable($colonne, 'desc')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. ->assertCanSeeTableRecords([$alpha, $bravo, $charlie], inOrder: true)
4. ->assertCanSeeTableRecords([$alpha, $bravo, $charlie], inOrder: true)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_tableau_des_achats_par_magasin_montre_les_totaux_de_chaque_magasin`

- **Ligne** : 628
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `unFournisseurAcheteDansLesDeuxMagasins()`, `societe()`, `proprietaire()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(VoirFournisseurDeLaSociete::class, ['record' => $fournisseur->getRouteKey()])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (14) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. ->assertSee('Achats par magasin')
4. ->assertSeeInOrder(['Lyon 1', $this->euros(10000), 'Lyon 2', $this->euros(2000), 'Total', $this->euros(12000), $this->euros(1000), $this->euros(11000)])
5. ->assertSee('01/10/2026')
6. ->assertSee('02/10/2026')
7. ->assertDontSee('03/10/2026')
8. ->assertSee('Seuls les achats validés et les avoirs émis comptent ; les brouillons ne comptent pas.')
9. ->assertDontSee('Marseille')
10. ->assertSee(FournisseurResource::getUrl('view', ['record' => $fournisseur], panel: 'app', tenant: $this->lyon1), false)
11. ->assertSee(FournisseurResource::getUrl('view', ['record' => $fournisseur], panel: 'app', tenant: $this->lyon2), false)
12. ->assertDontSee(FournisseurResource::getUrl('view', ['record' => $fournisseur], panel: 'app', tenant: $this->marseille), false)
13. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
14. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_magasin_sans_achat_a_sa_ligne_a_zero`

- **Ligne** : 650
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `fournisseurCreeDans()`, `societe()`, `proprietaire()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(VoirFournisseurDeLaSociete::class, ['record' => $fournisseur->getRouteKey()])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. ->assertSeeInOrder(['Lyon 1', '–', 'Lyon 2', '–', 'Total'])
4. ->assertDontSee($this->euros(100))
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_tableau_d_un_administrateur_ne_compte_que_les_magasins_de_sa_portee`

- **Ligne** : 665
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `unFournisseurAcheteDansLesDeuxMagasins()`, `societe()`, `administrateurQuiGere()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(VoirFournisseurDeLaSociete::class, ['record' => $fournisseur->getRouteKey()])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (15) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. ->assertSeeInOrder(['Lyon 1', $this->euros(10000), 'Total', $this->euros(10000)])
4. ->assertDontSee('Lyon 2')
5. ->assertDontSee($this->euros(12000))
6. ->assertDontSee($this->euros(11000))
7. ->assertDontSee('02/10/2026')
8. ->assertSee(FournisseurResource::getUrl('view', ['record' => $fournisseur], panel: 'app', tenant: $this->lyon1), false)
9. ->assertDontSee(FournisseurResource::getUrl('view', ['record' => $fournisseur], panel: 'app', tenant: $this->lyon2), false)
10. ->assertSeeInOrder(['Lyon 2', $this->euros(2000), $this->euros(1000), 'Total', $this->euros(2000), $this->euros(1000), $this->euros(1000)])
11. ->assertDontSee('Lyon 1')
12. ->assertDontSee($this->euros(10000))
13. ->assertDontSee('01/10/2026')
14. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
15. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_fiche_archivee_garde_ses_totaux_sans_lien_vers_les_magasins`

- **Ligne** : 692
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `unFournisseurAcheteDansLesDeuxMagasins()`, `societe()`, `proprietaire()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->archiverLeFournisseurDeLaSociete($fournisseur)` ; `Livewire::test(VoirFournisseurDeLaSociete::class, ['record' => $fournisseur->getRouteKey()])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. ->assertSeeInOrder(['Lyon 1', $this->euros(10000), 'Lyon 2', $this->euros(2000), 'Total', $this->euros(12000)])
4. ->assertDontSee(FournisseurResource::getUrl('view', ['record' => $fournisseur], panel: 'app', tenant: $this->lyon1), false)
5. ->assertDontSee(FournisseurResource::getUrl('view', ['record' => $fournisseur], panel: 'app', tenant: $this->lyon2), false)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_nom_d_un_magasin_n_est_un_lien_que_si_le_compte_y_voit_les_fournisseurs`

- **Ligne** : 709
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `unFournisseurAcheteDansLesDeuxMagasins()`, `societe()`, `administrateur()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(VoirFournisseurDeLaSociete::class, ['record' => $fournisseur->getRouteKey()])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. $this->assertNotContains(PermissionRegistry::FOURNISSEUR_VIEW, $administrateur->autorisationsDans($this->lyon1))
4. ->assertSeeInOrder(['Lyon 1', $this->euros(10000), 'Lyon 2', $this->euros(2000), 'Total', $this->euros(12000)])
5. ->assertDontSee(FournisseurResource::getUrl('view', ['record' => $fournisseur], panel: 'app', tenant: $this->lyon1), false)
6. ->assertDontSee(FournisseurResource::getUrl('view', ['record' => $fournisseur], panel: 'app', tenant: $this->lyon2), false)
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_achats_d_un_autre_fournisseur_et_d_une_autre_societe_ne_comptent_pas`

- **Ligne** : 731
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `fournisseurCreeDans()`, `achatChez()`, `societe()`, `proprietaire()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(VoirFournisseurDeLaSociete::class, ['record' => $fournisseur->getRouteKey()])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. ->assertSeeInOrder(['Total', $this->euros(1000)])
4. ->assertDontSee($this->euros(50000))
5. ->assertDontSee($this->euros(90000))
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_tableau_additionne_les_ht_enregistres_de_plusieurs_taux_au_centime`

- **Ligne** : 755
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `fournisseurCreeDans()`, `achatAuxMontantsDuFournisseur()`, `achatChez()`, `societe()`, `proprietaire()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(VoirFournisseurDeLaSociete::class, ['record' => $fournisseur->getRouteKey()])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. ->assertSeeInOrder(['Lyon 1', $this->euros(1006), 'Lyon 2', $this->euros(1333), 'Total', $this->euros(2339)])
4. ->assertSee('03/10/2026')
5. ->assertSee('04/10/2026')
6. ->assertDontSee($this->euros(1201))
7. ->assertDontSee($this->euros(1552))
8. ->assertDontSee($this->euros(2761))
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_proprietaire_cree_une_fiche_dans_la_fenetre`

- **Ligne** : 783
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `proprietaire()`, `societe()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(ListFournisseursDeLaSociete::class)` ; `->callAction('create', ['nom' => 'Grossiste de la société', 'siret' => '73282932000074', 'pays' => 'FR'])` ; `app(TenantContext::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (11) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. ->assertActionVisible('create')
4. ->assertHasNoActionErrors()
5. ->assertNotified('Fournisseur créé.')
6. $this->assertSame([$this->societe()->id, '73282932000074', null, null, $proprietaire->id], [$fiche->societe_id, $fiche->siret, $fiche->cree_dans_magasin_id, $fiche->modifie_dans_magasin_id, $fiche->cree_par],)
7. $this->assertCount(1, $this->entreesDAudit($this->societe(), ActionAuditee::FournisseurCree))
8. $this->assertSame([$fiche->id], app(TenantContext::class)->runAs($magasin, fn (): array => array_values(array_map(intval(...), Fournisseur::query()->pluck('id')->all()))))
9. $this->assertSame([], app(TenantContext::class)->runAs($this->marseille, fn (): array => Fournisseur::query()->pluck('id')->all()))
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_administrateur_coche_cree_une_fiche_dans_la_fenetre`

- **Ligne** : 812
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `administrateurQuiGere()`, `societe()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(ListFournisseursDeLaSociete::class)` ; `->callAction('create', ['nom' => 'Grossiste de l\'administrateur', 'pays' => 'FR'])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. ->assertHasNoActionErrors()
4. $this->assertSame([$administrateur->id, null], [$fiche->cree_par, $fiche->cree_dans_magasin_id])
5. $this->assertCount(1, $this->entreesDAudit($this->societe(), ActionAuditee::FournisseurCree))
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_nom_est_obligatoire`

- **Ligne** : 830
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `societe()`, `proprietaire()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(ListFournisseursDeLaSociete::class)` ; `->callAction('create', ['nom' => '', 'pays' => 'FR'])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. ->assertHasActionErrors(['nom' => 'required'])
4. $this->assertSame(0, Fournisseur::withTrashed()->count())
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_siret_deja_pris_dans_la_societe_est_refuse_et_celui_d_une_autre_societe_accepte`

- **Ligne** : 847
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `fournisseurCreeDans()`, `proprietaire()`, `societe()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->archiverLeFournisseurDeLaSociete($archive)` ; `Livewire::test(ListFournisseursDeLaSociete::class)` ; `->callAction('create', ['nom' => 'Doublon', 'siret' => $siret, 'pays' => 'FR'])` ; `->callAction('create', ['nom' => 'Grossiste Lyonnais', 'siret' => '73282932000074', 'pays' => 'FR'])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. ->assertHasActionErrors(['siret' => self::siretPris()])
4. $this->assertSame(2, Fournisseur::withTrashed()->count())
5. ->assertHasNoActionErrors()
6. $this->assertSame(1, Fournisseur::query()->where('siret', '73282932000074')->count())
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_siret_pris_entre_la_validation_et_l_ecriture_est_refuse_par_une_notification`

- **Ligne** : 875
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `societe()`, `proprietaire()`, `fournisseurCreeDans()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(ListFournisseursDeLaSociete::class)` ; `->callAction('create', ['nom' => 'Grossiste', 'siret' => '73282932000074', 'pays' => 'FR'])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. ->assertNotified(FournisseurDeLaSocieteResource::SIRET_PRIS)
4. $this->assertNotSame(DoublonDUneFiche::SIRET_PRIS, FournisseurDeLaSocieteResource::SIRET_PRIS)
5. $this->assertSame(0, Fournisseur::withTrashed()->count())
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_fiche_ecrit_le_nom_du_pays`

- **Ligne** : 901
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `fournisseurCreeDans()`, `societe()`, `proprietaire()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(VoirFournisseurDeLaSociete::class, ['record' => $francais->getRouteKey()])` ; `Livewire::test(VoirFournisseurDeLaSociete::class, ['record' => $belge->getRouteKey()])`.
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

## `test_le_refus_du_siret_se_reconnait_a_son_type_et_non_a_son_message`

- **Ligne** : 917
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `societe()`, `proprietaire()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. $this->assertThrows(fn () => FournisseurDeLaSocieteResource::avecLeRefusDeLaSociete(fn () => throw $refus), SiretDeFournisseurDejaPris::class, FournisseurDeLaSocieteResource::SIRET_PRIS)
4. $this->assertThrows(fn () => FournisseurDeLaSocieteResource::avecLeRefusDeLaSociete(fn () => throw new LogicException(DoublonDUneFiche::SIRET_PRIS)), LogicException::class, DoublonDUneFiche::SIRET_PRIS)
5. $this->assertThrows(fn () => FournisseurDeLaSocieteResource::avecLeRefusDeLaSociete(fn () => throw new LogicException('Autre refus.')), LogicException::class, 'Autre refus.')
6. $this->assertSame('Ce SIRET est déjà celui d\'un autre fournisseur de la société, peut-être archivé : affichez les fournisseurs archivés pour le restaurer.', FournisseurDeLaSocieteResource::SIRET_PRIS)
7. $this->assertSame(DoublonDUneFiche::SIRET_PRIS, $refus->getMessage())
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_proprietaire_modifie_une_fiche_et_revient_a_la_liste`

- **Ligne** : 937
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `proprietaire()`, `fournisseurCreeDans()`, `societe()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(ModifierFournisseurDeLaSociete::class, ['record' => $fiche->getRouteKey()])` ; `->fillForm(['telephone' => '04 72 00 00 00'])` ; `->call('save')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. ->assertSee('Modifier Grossiste Lyonnais')
4. ->assertHasNoFormErrors()
5. ->assertRedirect(FournisseurDeLaSocieteResource::getUrl('index'))
6. $this->assertSame(['04 72 00 00 00', $this->lyon2->id, null, $proprietaire->id], [$relue->telephone, $relue->cree_dans_magasin_id, $relue->modifie_dans_magasin_id, $relue->modifie_par])
7. $this->assertCount(1, $this->entreesDAudit($this->societe(), ActionAuditee::FournisseurModifie))
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_page_de_modification_ne_garde_ni_les_auteurs_ni_les_magasins_des_ecritures_de_la_fiche`

- **Ligne** : 965
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `fournisseurCreePar()`, `membre()`, `fournisseurModifiePar()`, `administrateurQuiGere()`, `proprietaire()`, `societe()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(ModifierFournisseurDeLaSociete::class, ['record' => $fiche->getRouteKey()])` ; `->fillForm(['ville' => 'Villeurbanne'])` ; `->call('save')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (13) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. ->assertSuccessful()
4. ->assertFormSet(['nom' => 'Grossiste Lyonnais', 'telephone' => '04 72 00 00 00'])
5. $this->assertSame([], array_values(array_diff(array_map(strval(...), array_keys($valeurs)), $champs)), "L'état « {$propriete} » de la page ne garde que les champs de la fiche.") ⟵ TestCase::assertQueLaPageNeGardeQueLesChampsDuFournisseur()
6. $this->assertNotContains($magasin, $valeurs) ⟵ TestCase::assertQueLaPageNeGardeQueLesChampsDuFournisseur()
7. $this->assertNotContains((string) $magasin, $valeurs) ⟵ TestCase::assertQueLaPageNeGardeQueLesChampsDuFournisseur()
8. $this->assertStringNotContainsString($absent, $html) ⟵ TestCase::assertQueLaPageNeGardeQueLesChampsDuFournisseur()
9. $this->assertQueLaPageNeGardeQueLesChampsDuFournisseur($page, [$this->lyon2->id], ['Odile Marchand', 'Victor Renaud', 'Lyon 2'])
10. ->assertHasNoFormErrors()
11. $this->assertSame(['Villeurbanne', 'Grossiste Lyonnais', '04 72 00 00 00', $this->lyon2->id, null, $administrateur->id], [$relue->ville, $relue->nom, $relue->telephone, $relue->cree_dans_magasin_id, $relue->modifie_dans_magasin_id, $relue->modifie_par],)
12. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
13. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_modification_refuse_un_siret_pris_par_une_autre_fiche`

- **Ligne** : 994
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `fournisseurCreeDans()`, `societe()`, `proprietaire()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->archiverLeFournisseurDeLaSociete($archive)` ; `Livewire::test(ModifierFournisseurDeLaSociete::class, ['record' => $fiche->getRouteKey()])` ; `->fillForm(['siret' => '98765432100019'])` ; `->call('save')` ; `->fillForm(['siret' => '12121212000012', 'ville' => 'Lyon'])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. ->assertHasFormErrors(['siret' => self::siretPris()])
4. ->assertHasNoFormErrors()
5. $this->assertSame('12121212000012', $this->relue($fiche)->siret)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_correction_sur_un_attribut_change_entre_temps_est_refusee`

- **Ligne** : 1019
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `proprietaire()`, `fournisseurCreeDans()`, `societe()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(ModifierFournisseurDeLaSociete::class, ['record' => $fiche->getRouteKey()])` ; `->fillForm(['email' => 'contact@grossiste.test', 'telephone' => '04 72 00 00 00'])` ; `->call('save')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. ->assertNotified(GererLesFournisseursDeLaSocieteAction::REFUS_PERIMEE)
4. $this->assertSame(['commandes@grossiste.test', '01 02 03 04 05'], [$relue->email, $relue->telephone])
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_fiche_archivee_se_modifie_depuis_la_page_et_reste_archivee`

- **Ligne** : 1043
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `fournisseurCreeDans()`, `proprietaire()`, `administrateurQuiGere()`, `societe()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->archiverLeFournisseurDeLaSociete($fiche)` ; `Livewire::test(VoirFournisseurDeLaSociete::class, ['record' => $fiche->getRouteKey()])` ; `Livewire::test(ListFournisseursDeLaSociete::class)` ; `Livewire::test(ModifierFournisseurDeLaSociete::class, ['record' => $fiche->getRouteKey()])` ; `->fillForm(['telephone' => $telephone])` ; `->call('save')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (18) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. ->assertActionVisible('edit')
4. ->assertActionVisible('restaurer')
5. ->assertActionHidden('archiver')
6. ->assertTableActionVisible('view', $this->cle($fiche))
7. ->assertTableActionVisible('edit', $this->cle($fiche))
8. ->assertTableActionVisible('restaurer', $this->cle($fiche))
9. ->assertTableActionHidden('archiver', $this->cle($fiche))
10. ->assertSuccessful()
11. ->assertSee('Modifier Grossiste Lyonnais')
12. ->assertHasNoFormErrors()
13. ->assertRedirect(FournisseurDeLaSocieteResource::getUrl('index'))
14. $this->assertSame([true, $telephone, $compte->id, null], [$relue->trashed(), $relue->telephone, $relue->modifie_par, $relue->modifie_dans_magasin_id], $compte->name)
15. $this->assertCount(2, $this->entreesDAudit($this->societe(), ActionAuditee::FournisseurModifie))
16. $this->assertCount(0, $this->entreesDAudit($this->societe(), ActionAuditee::FournisseurRestaure))
17. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
18. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_page_de_modification_restee_ouverte_enregistre_une_fiche_archivee_entre_temps`

- **Ligne** : 1082
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `fournisseurCreeDans()`, `societe()`, `proprietaire()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(ModifierFournisseurDeLaSociete::class, ['record' => $fiche->getRouteKey()])` ; `$this->archiverLeFournisseurDeLaSociete($fiche)` ; `->fillForm(['telephone' => '04 72 00 00 00'])` ; `->call('save')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. ->assertHasNoFormErrors()
4. ->assertRedirect(FournisseurDeLaSocieteResource::getUrl('index'))
5. $this->assertSame([true, '04 72 00 00 00'], [$this->relue($fiche)->trashed(), $this->relue($fiche)->telephone])
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_archiver_et_restaurer_depuis_la_liste`

- **Ligne** : 1105
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `proprietaire()`, `administrateurQuiGere()`, `fournisseurCreeDans()`, `societe()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `Livewire::test(ListFournisseursDeLaSociete::class)` ; `->callTableAction('archiver', $this->cle($fiche))` ; `->callTableAction('restaurer', $this->cle($fiche))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (20) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. ->assertTableActionVisible('archiver', $this->cle($fiche))
4. ->assertTableActionHidden('restaurer', $this->cle($fiche))
5. ->assertNotified('Fournisseur archivé.')
6. ->assertCanNotSeeTableRecords([$fiche])
7. ->assertCanSeeTableRecords([$autre])
8. $this->assertTrue($this->relue($fiche)->trashed())
9. $this->assertFalse($this->relue($autre)->trashed())
10. $this->assertSame([$autre->id], $identifiantsVusDansLyon2())
11. $this->assertCount(1, $this->entreesDAudit($this->societe(), ActionAuditee::FournisseurArchive))
12. ->assertTableColumnStateSet('etat', 'Archivé', $this->cle($fiche))
13. ->assertTableActionHidden('archiver', $this->cle($fiche))
14. ->assertTableActionVisible('restaurer', $this->cle($fiche))
15. ->assertNotified('Fournisseur restauré.')
16. $this->assertFalse($this->relue($fiche)->trashed())
17. $this->assertEqualsCanonicalizing([$fiche->id, $autre->id], $identifiantsVusDansLyon2())
18. $this->assertCount(1, $this->entreesDAudit($this->societe(), ActionAuditee::FournisseurRestaure))
19. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
20. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_archiver_et_restaurer_depuis_la_fiche`

- **Ligne** : 1146
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `fournisseurCreeDans()`, `societe()`, `proprietaire()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(VoirFournisseurDeLaSociete::class, ['record' => $fiche->getRouteKey()])` ; `->callAction('archiver')` ; `->callAction('restaurer')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (16) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. ->assertActionVisible('archiver')
4. ->assertActionHidden('restaurer')
5. ->assertNotified('Fournisseur archivé.')
6. ->assertRedirect(FournisseurDeLaSocieteResource::getUrl('index'))
7. $this->assertTrue($this->relue($fiche)->trashed())
8. ->assertActionHidden('archiver')
9. ->assertActionVisible('restaurer')
10. ->assertNotified('Fournisseur restauré.')
11. ->assertActionVisible('archiver')
12. ->assertActionHidden('restaurer')
13. $this->assertFalse($this->relue($fiche)->trashed())
14. $this->assertFalse($page->instance()->record->trashed())
15. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
16. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_archivage_ou_une_restauration_devenu_sans_objet_est_refuse`

- **Ligne** : 1177
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `fournisseurCreeDans()`, `societe()`, `proprietaire()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->archiverLeFournisseurDeLaSociete($fiche)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. $this->assertFalse(FournisseurDeLaSocieteResource::archiver($this->relue($fiche)))
4. $this->assertCount(1, $this->entreesDAudit($this->societe(), ActionAuditee::FournisseurArchive))
5. $this->assertFalse(FournisseurDeLaSocieteResource::restaurer($this->relue($fiche)))
6. $this->assertCount(1, $this->entreesDAudit($this->societe(), ActionAuditee::FournisseurRestaure))
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_societe_en_lecture_seule_se_consulte_sans_aucun_bouton_d_ecriture`

- **Ligne** : 1237
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : préparation : setUp, DataProvider ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `societesEnLectureSeule()`, `proprietaire()`, `administrateurQuiGere()`, `fournisseurCreeDans()`, `societe()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->archiverLeFournisseurDeLaSociete($archivee)` ; `$this->passerLaSocieteEnLectureSeule($situation)` ; `Livewire::test(ListFournisseursDeLaSociete::class)` ; `Livewire::test(VoirFournisseurDeLaSociete::class, ['record' => $fiche->getRouteKey()])` ; `Livewire::test(VoirFournisseurDeLaSociete::class, ['record' => $archivee->getRouteKey()])` ; `Livewire::test(ModifierFournisseurDeLaSociete::class, ['record' => $fiche->getRouteKey()])` ; `Livewire::test(ModifierFournisseurDeLaSociete::class, ['record' => $archivee->getRouteKey()])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (24) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. ->assertSuccessful()
4. ->assertActionHidden('create')
5. ->assertCanSeeTableRecords([$fiche])
6. ->assertTableActionVisible('view', $this->cle($fiche))
7. ->assertTableActionHidden('edit', $this->cle($fiche))
8. ->assertTableActionHidden('archiver', $this->cle($fiche))
9. ->assertCanSeeTableRecords([$archivee])
10. ->assertTableActionVisible('view', $this->cle($archivee))
11. ->assertTableActionHidden('edit', $this->cle($archivee))
12. ->assertTableActionHidden('restaurer', $this->cle($archivee))
13. ->assertSuccessful()
14. ->assertSee('Grossiste Lyonnais')
15. ->assertActionHidden('edit')
16. ->assertActionHidden('archiver')
17. ->assertSuccessful()
18. ->assertActionHidden('edit')
19. ->assertActionHidden('restaurer')
20. ->assertForbidden()
21. ->assertForbidden()
22. $this->assertSame($avant, $this->instantaneDesTables('fournisseurs', 'journal_audit'))
23. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
24. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_societe_en_lecture_seule_refuse_chaque_geste_avec_son_message`

- **Ligne** : 1290
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : préparation : setUp, DataProvider ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `proprietaire()`, `administrateurQuiGere()`, `fournisseurCreeDans()`, `societe()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->archiverLeFournisseurDeLaSociete($archivee)` ; `$this->passerLaSocieteEnLectureSeule($situation)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. $this->assertThrows($geste, LogicException::class, $message)
4. $this->assertSame($avant, $this->instantaneDesTables('fournisseurs', 'journal_audit'))
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_case_est_proposee_et_jamais_precochee`

- **Ligne** : 1322
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `societe()`, `proprietaire()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(ListMembres::class)` ; `->mountAction('creerUnAdministrateur')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. ->assertSee(AutorisationsSociete::libelles()[AutorisationsSociete::FOURNISSEURS_GERER])
4. $this->assertNotContains(AutorisationsSociete::FOURNISSEURS_GERER, $page->get('mountedActionsData.0.autorisations_societe'))
5. $this->assertNotContains(AutorisationsSociete::FOURNISSEURS_GERER, AutorisationsSociete::modeleDeLAdministrateur())
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
