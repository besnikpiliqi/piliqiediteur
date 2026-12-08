# `tests/Feature/Charges/AFaireDesChargesTest.php`

- **Sort du fichier** : adapter
- **Module** : 10 (6)
- **Objet** : Charges et TVA de la société.
- **Tests** : 6 ; **assertions** (développées dans les aides) : 57 ; sorts : adapter 6

## `test_sans_comptable_le_proprietaire_a_ses_charges_a_valider_menant_a_la_liste_filtree`

- **Ligne** : 63
- **Sort** : adapter
- **Module** : 10
- **Clé** : à reprendre par le module 10
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-05-20 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->deposer($this->proprietaire, $this->societe)` ; `$this->deposer($this->proprietaire, $this->societe, $this->saisie(champs: ['numero_piece' => 'Q-2', 'magasin' => (string) $this->paris->uuid]))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertNotNull($chose)
3. $this->assertSame([2, UrgenceAFaire::Orange, 'Valider'], [$chose->nombre, $chose->urgence, $chose->bouton])
4. $this->assertStringStartsWith('2 charges à valider', $chose->phrase)
5. $this->assertSame(Charges::getUrl(['vue' => 'a_valider'], panel: 'societe', tenant: $this->societe), $chose->url)
6. $this->assertNull($this->choseDeLaSociete($this->proprietaire, 'charges_renvoyees'))
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_avec_un_cabinet_lie_le_proprietaire_et_l_administrateur_coche_n_ont_que_les_charges_renvoyees`

- **Ligne** : 77
- **Sort** : adapter
- **Module** : 10
- **Clé** : à reprendre par le module 10
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `proprietaireDe()`, `collaborateurDuCabinetLie()`, `administrateur()` ; horloge : `$this->travelTo(self::aParis('2026-05-20 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->deposer($this->proprietaire, $this->societe)` ; `$this->deposer($this->proprietaire, $this->societe, $this->saisie(champs: ['numero_piece' => 'Q-2']))` ; `app(ChosesAFaireDeLaSociete::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (13) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. $this->assertNull($this->choseDeLaSociete($this->proprietaire, 'charges_a_valider'))
5. $this->assertNull($this->choseDeLaSociete($this->proprietaire, 'charges_renvoyees'))
6. $this->assertNotNull($chose, $compte->name)
7. $this->assertSame([1, UrgenceAFaire::Rouge, 'Corriger'], [$chose->nombre, $chose->urgence, $chose->bouton])
8. $this->assertStringStartsWith('1 charge renvoyée par votre comptable', $chose->phrase)
9. $this->assertSame(Charges::getUrl(['vue' => 'renvoyees'], panel: 'societe', tenant: $this->societe), $chose->url)
10. $this->assertNull($this->choseDeLaSociete($compte, 'charges_a_valider'), $compte->name)
11. $this->assertSame([], app(ChosesAFaireDeLaSociete::class)->delaSociete($collaborateur, $this->societe))
12. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
13. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_responsable_coche_n_a_que_les_charges_renvoyees_de_son_magasin_et_le_responsable_non_coche_rien`

- **Ligne** : 100
- **Sort** : adapter
- **Module** : 10
- **Clé** : à reprendre par le module 10
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `proprietaireDe()`, `collaborateurDuCabinetLie()`, `membre()`, `responsable()` ; horloge : `$this->travelTo(self::aParis('2026-05-20 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->deposer($coche, $this->societe, $this->saisie(champs: ['magasin' => (string) $this->lyon->uuid]))` ; `$this->deposer($this->proprietaire, $this->societe, $this->saisie(champs: ['numero_piece' => 'P-1', 'magasin' => (string) $this->paris->uuid]))` ; `$this->deposer($this->proprietaire, $this->societe, $this->saisie(champs: ['numero_piece' => 'S-1']))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. $this->assertNotNull($chose)
5. $this->assertSame([1, UrgenceAFaire::Rouge], [$chose->nombre, $chose->urgence])
6. $this->assertSame(ChargesDuMagasin::getUrl(['vue' => 'renvoyees'], panel: 'app', tenant: $this->lyon), $chose->url)
7. $this->assertNull($this->choseDuMagasin($coche, 'charges_a_valider'))
8. $this->assertNull($this->choseDuMagasin($nonCoche, 'charges_renvoyees'))
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_colonne_charges_du_tableau_de_bord_du_cabinet_ne_compte_que_les_clients_qui_les_lui_accordent`

- **Ligne** : 124
- **Sort** : adapter
- **Module** : 10
- **Clé** : à reprendre par le module 10
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `proprietaireDe()`, `collaborateurDuCabinetLie()`, `lierLeCabinet()`, `proprietaireDuCabinet()` ; horloge : `$this->travelTo(self::aParis('2026-05-20 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->lierLeCabinet($cabinet, $sansLesCharges, array_values(array_diff(PermissionRegistry::parDefautDuCabinet($sansLesCharges->societe->type_activit…` ; `$this->deposer($this->proprietaire, $this->societe)` ; `$this->deposer($this->proprietaire, $this->societe, $this->saisie(champs: ['numero_piece' => 'L-1', 'magasin' => (string) $this->lyon->uuid]))` ; `$this->deposer($this->proprietaire, $this->societe, $this->saisie(champs: ['numero_piece' => 'R-1']))` ; `$this->deposer($this->proprietaireDe($sansLesCharges), $sansLesCharges->societe)` ; `app(TableauDeBordDesClients::class)` ; `Livewire::test(TableauDeBordDuCabinet::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (11) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
5. $this->assertSame(2, $lignes[$this->societe->getKey()]['charges_a_valider'])
6. $this->assertSame(0, $lignes[$sansLesCharges->societe_id]['charges_a_valider'])
7. ->assertSeeHtml('data-charges-a-valider="2"')
8. ->assertSeeHtml('data-charges-a-valider="0"')
9. ->assertSeeText('2 charges à valider')
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_expert_comptable_declare_voit_ses_charges_a_valider_sur_sa_page`

- **Ligne** : 146
- **Sort** : adapter
- **Module** : 10
- **Clé** : à reprendre par le module 10
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-05-20 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->deposer($this->proprietaire, $this->societe)` ; `$this->get(TableauDeBordDeLaSociete::getUrl(panel: 'app', tenant: $this->lyon))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. ->assertOk()
3. ->assertSee('data-charges-a-valider="1"', false)
4. ->assertSeeText('1 charge à valider')
5. $this->assertNull($this->choseDuMagasin($expert, 'charges_a_valider'))
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_pieces_sans_chiffres_comptent_dans_les_charges_a_valider_du_comptable`

- **Ligne** : 187
- **Sort** : adapter
- **Module** : 10
- **Clé** : à reprendre par le module 10
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `proprietaireDe()`, `collaborateurDuCabinetLie()` ; horloge : `$this->travelTo(self::aParis('2026-05-20 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->deposer($this->proprietaire, $this->societe, $this->saisie('piliqi:honoraires', null))` ; `$this->deposer($this->proprietaire, $this->societe, $this->saisie('piliqi:eau', null))` ; `$this->deposer($this->proprietaire, $this->societe, $this->saisie(champs: ['numero_piece' => 'Q-1']))` ; `app(DroitsSurLesCharges::class)` ; `app(ChargesAFaire::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. $this->assertSame(['a_valider' => 3, 'pieces_sans_chiffres' => 2, 'renvoyees' => 0], app(ChargesAFaire::class)->compter($acces))
5. $this->assertStringStartsWith('3 charges à valider, dont 2 pièces sans chiffres à saisir', $chose->phrase)
6. $this->assertSame([$this->societe->getKey() => 3], app(ChargesAFaire::class)->aValiderParClient($collaborateur, [$this->societe->getKey()]))
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
