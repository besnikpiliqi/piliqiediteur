# `tests/Feature/Charges/PagesDesChargesTest.php`

- **Sort du fichier** : adapter
- **Module** : 10 (23)
- **Objet** : Charges et TVA de la société.
- **Tests** : 23 ; **assertions** (développées dans les aides) : 191 ; sorts : adapter 23

## `test_le_proprietaire_ouvre_la_page_et_ajoute_une_charge_avec_sa_piece_a_valider`

- **Ligne** : 69
- **Sort** : adapter
- **Module** : 10
- **Clé** : à reprendre par le module 10
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-05-20 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->get(Charges::getUrl(panel: 'societe', tenant: $this->societe))` ; `Livewire::test(PageDesCharges::class, ['ecran' => PageDesCharges::SOCIETE])` ; `->callTableAction('ajouterUneCharge', data: [ 'piece' => [UploadedFile::fake()->createWithContent('quittance-mai.pdf', FichiersDeTest::pdf('Quittance…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. ->assertOk()
3. ->assertSee('Ce qui est déjà saisi')
4. ->assertHasNoTableActionErrors()
5. ->assertSee('Loyer')
6. ->assertSeeHtml('data-case="a_valider"')
7. $this->assertSame([EtatDeLaCharge::AValider, OrigineDeLaCharge::Client, '2026-05', 120000, 24000, 144000, null], [$charge->etat, $charge->origine, $charge->mois_tva, $charge->total_ht, $charge->total_tva, $charge->total_ttc, $charge->magasin_id])
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_sans_comptable_le_proprietaire_valide_lui_meme_et_la_case_devient_verte`

- **Ligne** : 92
- **Sort** : adapter
- **Module** : 10
- **Clé** : à reprendre par le module 10
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-05-20 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->deposer($this->proprietaire, $this->societe)` ; `Livewire::test(PageDesCharges::class, ['ecran' => PageDesCharges::SOCIETE])` ; `->callTableAction('valider', $charge)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. ->assertTableActionVisible('valider', $charge)
3. ->assertTableActionHidden('renvoyer', $charge)
4. ->assertSeeHtml('data-case="validee"')
5. ->assertSee('Validée par le propriétaire')
6. ->assertTableActionHidden('supprimer', $charge->fresh())
7. $this->assertSame(ValideePar::Proprietaire, $charge->fresh()?->validee_par)
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_comptable_du_cabinet_voit_la_page_du_client_valide_renvoie_et_ajoute_une_charge_validee`

- **Ligne** : 108
- **Sort** : adapter
- **Module** : 10
- **Clé** : à reprendre par le module 10
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `proprietaireDe()`, `collaborateurDuCabinetLie()` ; horloge : `$this->travelTo(self::aParis('2026-05-20 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->deposer($this->proprietaire, $this->societe)` ; `$this->deposer($this->proprietaire, $this->societe, $this->saisie(champs: ['numero_piece' => 'Q-2']))` ; `$this->get(ClientDuCabinetResource::getUrl('charges', ['record' => $lien], panel: 'cabinet', tenant: $cabinet))` ; `Livewire::test(PageDesCharges::class, ['ecran' => PageDesCharges::CABINET, 'lien' => (string) $lien->uuid])` ; `->callTableAction('valider', $aValider)` ; `->callTableAction('renvoyer', $aRenvoyer, data: ['mot' => 'Pièce illisible'])` ; `->callTableAction('ajouterUneCharge', data: [ 'piece' => [UploadedFile::fake()->createWithContent('edf.pdf', FichiersDeTest::pdf('Facture EDF'))], 't…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (12) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. ->assertOk()
5. ->assertSee('Ce qui est déjà saisi')
6. ->assertHasNoTableActionErrors()
7. $this->assertSame(EtatDeLaCharge::Validee, $aValider->fresh()?->etat)
8. $this->assertSame(ValideePar::Cabinet, $aValider->fresh()?->validee_par)
9. $this->assertSame([EtatDeLaCharge::Renvoyee, 'Pièce illisible'], [$aRenvoyer->fresh()?->etat, $aRenvoyer->fresh()?->motif_renvoi])
10. $this->assertSame([EtatDeLaCharge::Validee, OrigineDeLaCharge::Comptable, $this->lyon->getKey()], [$ajoutee->etat, $ajoutee->origine, $ajoutee->magasin_id])
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_ecrire_les_chiffres_et_corriger_ouvrent_leur_fenetre_remplie_des_lignes_de_la_charge`

- **Ligne** : 147
- **Sort** : adapter
- **Module** : 10
- **Clé** : à reprendre par le module 10
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `proprietaireDe()`, `collaborateurDuCabinetLie()` ; horloge : `$this->travelTo(self::aParis('2026-05-20 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->deposer($this->proprietaire, $this->societe, $this->saisie(taux: 550, champs: ['numero_piece' => 'Q-1']))` ; `$this->deposer($collaborateur, $this->societe, $this->saisie(champs: ['numero_piece' => 'Q-2']))` ; `Livewire::test(PageDesCharges::class, ['ecran' => PageDesCharges::CABINET, 'lien' => (string) $lien->uuid])` ; `->callTableAction('renvoyer', $aRenvoyer, data: ['mot' => 'Mauvais taux'])` ; `->mountTableAction('corriger', $aCorriger)` ; `->set('mountedTableActionsData.0.lignes', [['taux' => '2000', 'ht' => '1100,00', 'tva' => '220,00', 'ttc' => '1320,00', 'tva_deductible' => '220,00']…` ; `Livewire::test(PageDesCharges::class, ['ecran' => PageDesCharges::SOCIETE])` ; `->mountTableAction('ecrireLesChiffres', $aRenvoyer)` ….
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (13) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. ->assertHasNoTableActionErrors()
5. ->assertTableActionDataSet(fn (array $donnees): bool => array_column(array_values($donnees['lignes']), 'taux') === ['2000'] && array_column(array_values($donnees['lignes']), 'ht') === ['1200,00'])
6. ->assertHasNoTableActionErrors()
7. ->assertHasNoTableActionErrors()
8. ->assertTableActionDataSet(fn (array $donnees): bool => array_column(array_values($donnees['lignes']), 'taux') === ['550'] && $donnees['fournisseur'] === 'SCI des Halles')
9. ->assertHasNoTableActionErrors()
10. $this->assertSame([110000, 1], [$aCorriger->fresh()?->total_ht, $aCorriger->fresh()?->corrections])
11. $this->assertSame([EtatDeLaCharge::AValider, 24000], [$aRenvoyer->fresh()?->etat, $aRenvoyer->fresh()?->total_tva])
12. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
13. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_case_du_fournisseur_hors_de_france_recalcule_le_ttc_des_lignes_sur_leur_ht`

- **Ligne** : 185
- **Sort** : adapter
- **Module** : 10
- **Clé** : à reprendre par le module 10
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-05-20 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(PageDesCharges::class, ['ecran' => PageDesCharges::SOCIETE])` ; `->mountTableAction('ajouterUneCharge')` ; `->set('mountedTableActionsData.0.lignes', ['ligne' => ['taux' => '2000', 'ht' => '100,00', 'tva' => '20,00', 'ttc' => '120,00']])` ; `->set('mountedTableActionsData.0.fournisseur_hors_france', true)` ; `->set('mountedTableActionsData.0.fournisseur_hors_france', false)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. ->assertSet('mountedTableActionsData.0.lignes.ligne.tva', '20,00')
3. ->assertSet('mountedTableActionsData.0.lignes.ligne.ttc', '100,00')
4. ->assertSet('mountedTableActionsData.0.lignes.ligne.ttc', '120,00')
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_cabinet_a_qui_le_client_retire_les_charges_ni_un_collaborateur_non_confie_n_ouvrent_la_page`

- **Ligne** : 199
- **Sort** : adapter
- **Module** : 10
- **Clé** : à reprendre par le module 10
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `proprietaireDe()`, `collaborateurDuCabinetLie()` ; horloge : `$this->travelTo(self::aParis('2026-05-20 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->get(ClientDuCabinetResource::getUrl('charges', ['record' => $lien], panel: 'cabinet', tenant: $cabinet))` ; `$this->get(ClientDuCabinetResource::getUrl('index', panel: 'cabinet', tenant: $cabinet))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. ->assertForbidden()
5. ->assertOk()
6. ->assertDontSee(ClientDuCabinetResource::getUrl('charges', ['record' => $lien], panel: 'cabinet', tenant: $cabinet))
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_expert_comptable_declare_valide_sur_sa_page`

- **Ligne** : 210
- **Sort** : adapter
- **Module** : 10
- **Clé** : à reprendre par le module 10
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-05-20 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->deposer($this->proprietaire, $this->societe)` ; `$this->get(ChargesDeLaSociete::getUrl(panel: 'app', tenant: $this->lyon))` ; `Livewire::test(PageDesCharges::class, ['ecran' => PageDesCharges::EXPERT_COMPTABLE])` ; `->callTableAction('valider', $charge)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. ->assertOk()
3. ->assertSee('Ce qui est déjà saisi')
4. $this->assertSame(ValideePar::ExpertComptable, $charge->fresh()?->validee_par)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_responsable_coche_ajoute_une_charge_de_son_magasin_sans_voir_celles_de_la_societe`

- **Ligne** : 223
- **Sort** : adapter
- **Module** : 10
- **Clé** : à reprendre par le module 10
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `proprietaireDe()`, `membre()` ; horloge : `$this->travelTo(self::aParis('2026-05-20 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->deposer($this->proprietaire, $this->societe, $this->saisie(champs: ['fournisseur' => 'Assureur', 'numero_piece' => 'A-1', 'type' => 'piliqi:as…` ; `$this->deposer($this->proprietaire, $this->societe, $this->saisie(champs: ['fournisseur' => 'Bailleur de Paris', 'numero_piece' => 'P-1', 'magasin' =…` ; `$this->get(ChargesDuMagasin::getUrl(panel: 'app', tenant: $this->lyon))` ; `Livewire::test(PageDesCharges::class, ['ecran' => PageDesCharges::MAGASIN])` ; `->callTableAction('ajouterUneCharge', data: [ 'type' => 'piliqi:fournitures', 'fournisseur' => 'Papeterie du centre', 'date_piece' => '2026-05-12', '…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. ->assertOk()
3. ->assertCanNotSeeTableRecords([$deLaSociete, $deParis])
4. ->assertDontSee('Assureur')
5. ->assertDontSee('Bailleur de Paris')
6. ->assertHasNoTableActionErrors()
7. ->assertTableActionHidden('valider', Charge::query()->withoutGlobalScopes()->where('fournisseur', 'Papeterie du centre')->sole())
8. $this->assertSame($this->lyon->getKey(), Charge::query()->withoutGlobalScopes()->where('fournisseur', 'Papeterie du centre')->sole()->magasin_id)
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_vendeur_et_un_responsable_non_coche_n_ont_pas_la_page`

- **Ligne** : 249
- **Sort** : adapter
- **Module** : 10
- **Clé** : à reprendre par le module 10
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `proprietaireDe()`, `membre()`, `responsable()` ; horloge : `$this->travelTo(self::aParis('2026-05-20 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->get(ChargesDuMagasin::getUrl(panel: 'app', tenant: $this->lyon))` ; `$this->get(ChargesDeLaSociete::getUrl(panel: 'app', tenant: $this->lyon))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. ->assertForbidden()
3. ->assertForbidden()
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_administrateur_coche_ajoute_sans_valider_et_celui_sans_la_case_n_a_pas_la_page`

- **Ligne** : 261
- **Sort** : adapter
- **Module** : 10
- **Clé** : à reprendre par le module 10
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `proprietaireDe()`, `administrateur()` ; horloge : `$this->travelTo(self::aParis('2026-05-20 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->deposer($this->proprietaire, $this->societe)` ; `$this->get(Charges::getUrl(panel: 'societe', tenant: $this->societe))` ; `Livewire::test(PageDesCharges::class, ['ecran' => PageDesCharges::SOCIETE])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. ->assertForbidden()
3. ->assertOk()
4. ->assertCanSeeTableRecords([$charge])
5. ->assertTableActionHidden('valider', $charge)
6. ->assertTableActionHidden('corriger', $charge)
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_avertissement_dit_qu_une_charge_de_ce_type_est_deja_saisie_pour_ce_mois`

- **Ligne** : 278
- **Sort** : adapter
- **Module** : 10
- **Clé** : à reprendre par le module 10
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-05-20 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->deposer($this->proprietaire, $this->societe, $this->saisie(champs: ['numero_piece' => 'Q-AVRIL']))` ; `Livewire::test(PageDesCharges::class, ['ecran' => PageDesCharges::SOCIETE])` ; `->mountTableAction('ajouterUneCharge')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. ->assertSee('Une charge de ce type est déjà saisie pour mai 2026')
3. ->assertSee('Q-AVRIL')
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_doublon_probable_demande_une_confirmation_puis_s_enregistre`

- **Ligne** : 290
- **Sort** : adapter
- **Module** : 10
- **Clé** : à reprendre par le module 10
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-05-20 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->deposer($this->proprietaire, $this->societe)` ; `Livewire::test(PageDesCharges::class, ['ecran' => PageDesCharges::SOCIETE])` ; `->callTableAction('ajouterUneCharge', data: $donnees)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. ->assertSet('confirmationDemandee', 'doublon')
3. $this->assertSame(1, Charge::query()->withoutGlobalScopes()->where('societe_id', $this->societe->getKey())->count())
4. ->assertHasNoTableActionErrors()
5. $this->assertSame(2, Charge::query()->withoutGlobalScopes()->where('societe_id', $this->societe->getKey())->count())
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_piece_se_telecharge_en_piece_jointe`

- **Ligne** : 305
- **Sort** : adapter
- **Module** : 10
- **Clé** : à reprendre par le module 10
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-05-20 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->deposer($this->proprietaire, $this->societe)` ; `Livewire::test(PageDesCharges::class, ['ecran' => PageDesCharges::SOCIETE])` ; `->callTableAction('voirLaPiece', $charge)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. ->assertFileDownloaded('quittance.pdf')
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_autre_societe_ne_voit_jamais_ces_charges`

- **Ligne** : 315
- **Sort** : adapter
- **Module** : 10
- **Clé** : à reprendre par le module 10
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-05-20 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->deposer($this->proprietaire, $this->societe)` ; `Livewire::test(PageDesCharges::class, ['ecran' => PageDesCharges::SOCIETE])` ; `app(DroitsSurLesCharges::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
3. ->assertCanNotSeeTableRecords([$charge])
4. ->assertDontSee('SCI des Halles')
5. $this->assertNull(app(\App\Domain\Charges\Services\ChargesDeLaSociete::class)->trouver(app(DroitsSurLesCharges::class)->pour($this->proprietaireDe($autre), $autre->societe) ?? throw new \LogicException, (string) $charge->uuid))
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_comptable_ecrit_les_chiffres_d_une_charge_qui_a_les_siens_et_la_valide`

- **Ligne** : 332
- **Sort** : adapter
- **Module** : 10
- **Clé** : à reprendre par le module 10
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `proprietaireDe()`, `collaborateurDuCabinetLie()` ; horloge : `$this->travelTo(self::aParis('2026-05-20 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->deposer($this->proprietaire, $this->societe, $this->saisie('piliqi:cadeaux', '50.00', champs: ['fournisseur' => 'Chocolatier', 'numero_piece' …` ; `Livewire::test(PageDesCharges::class, ['ecran' => PageDesCharges::CABINET, 'lien' => (string) $lien->uuid])` ; `->mountTableAction('ecrireLesChiffres', $cadeau)` ; `->set('mountedTableActionsData.0.lignes', ['ligne' => ['taux' => '2000', 'ht' => '50,00', 'tva' => '10,00', 'ttc' => '60,00', 'tva_deductible' => '10…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. ->assertHasNoTableActionErrors()
5. $this->assertSame([EtatDeLaCharge::Validee, ValideePar::Cabinet, 1000], [$cadeau->fresh()?->etat, $cadeau->fresh()?->validee_par, $cadeau->fresh()?->total_tva_deductible])
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_tva_deductible_et_le_mois_de_tva_se_recalculent_en_direct`

- **Ligne** : 353
- **Sort** : adapter
- **Module** : 10
- **Clé** : à reprendre par le module 10
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `proprietaireDe()`, `collaborateurDuCabinetLie()` ; horloge : `$this->travelTo(self::aParis('2026-05-20 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->deposer($collaborateur, $this->societe, $this->saisie(ht: '1000.00', champs: ['numero_piece' => 'Q-1']))` ; `$this->deposer($this->proprietaire, $this->societe, $this->saisie('piliqi:electricite', null))` ; `Livewire::test(PageDesCharges::class, ['ecran' => PageDesCharges::CABINET, 'lien' => (string) $lien->uuid])` ; `->mountTableAction('corriger', $loyer)` ; `->set('mountedTableActionsData.0.lignes', ['ligne' => ['taux' => '2000', 'ht' => '1000,00', 'tva' => '200,00', 'ttc' => '1200,00', 'tva_deductible' =…` ; `->set('mountedTableActionsData.0.lignes.ligne.ht', '1200,00')` ; `->mountTableAction('ecrireLesChiffres', $electricite)` ; `->set('mountedTableActionsData.0.lignes', ['ligne' => ['taux' => '2000', 'ht' => '100,00', 'tva' => '20,00', 'ttc' => '120,00', 'tva_deductible' => '…` ….
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (12) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. ->assertSet('mountedTableActionsData.0.lignes.ligne.tva', '240,00')
5. ->assertSet('mountedTableActionsData.0.lignes.ligne.tva_deductible', '240,00')
6. ->assertHasNoTableActionErrors()
7. ->assertSet('mountedTableActionsData.0.mois_tva', '2026-05')
8. ->assertSet('mountedTableActionsData.0.mois_tva', '2026-06')
9. ->assertSet('mountedTableActionsData.0.lignes.ligne.tva_deductible', '15,00')
10. $this->assertSame([144000, 24000, 24000], [$loyer->fresh()?->total_ttc, $loyer->fresh()?->total_tva, $loyer->fresh()?->total_tva_deductible])
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_ecart_de_tva_et_un_doublon_probable_se_confirment_l_un_apres_l_autre`

- **Ligne** : 388
- **Sort** : adapter
- **Module** : 10
- **Clé** : à reprendre par le module 10
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-05-20 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->deposer($this->proprietaire, $this->societe, $this->saisie('piliqi:electricite', '100.00', champs: ['fournisseur' => 'EDF']))` ; `Livewire::test(PageDesCharges::class, ['ecran' => PageDesCharges::SOCIETE])` ; `->callTableAction('ajouterUneCharge', data: $donnees)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. ->assertSet('confirmationDemandee', 'ecarts')
3. ->assertSet('confirmationDemandee', 'doublon')
4. ->assertSet('mountedTableActionsData.0.confirmer', false)
5. $this->assertSame(1, Charge::query()->withoutGlobalScopes()->where('societe_id', $this->societe->getKey())->count())
6. ->assertHasNoTableActionErrors()
7. $this->assertSame(2, Charge::query()->withoutGlobalScopes()->where('societe_id', $this->societe->getKey())->count())
8. $this->assertSame([true, 'edf.pdf'], [$ajoutee->tva_a_verifier, PieceDeCharge::query()->withoutGlobalScopes()->where('charge_id', $ajoutee->getKey())->value('nom')])
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_tableau_suit_le_filtre_et_la_vue_a_valider_montre_les_pieces_sans_chiffres`

- **Ligne** : 412
- **Sort** : adapter
- **Module** : 10
- **Clé** : à reprendre par le module 10
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-05-20 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->deposer($this->proprietaire, $this->societe, $this->saisie(champs: ['numero_piece' => 'L-1', 'magasin' => (string) $this->lyon->uuid]))` ; `$this->deposer($this->proprietaire, $this->societe, $this->saisie('piliqi:eau', null))` ; `Livewire::test(PageDesCharges::class, ['ecran' => PageDesCharges::SOCIETE])` ; `->set('magasinFiltre', 'societe')` ; `->set('magasinFiltre', '')` ; `->set('vue', 'a_valider')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. ->assertCanNotSeeTableRecords([$deLyon])
3. ->assertDontSeeHtml('data-case="a_valider"')
4. ->assertSeeHtml('data-case="piece_sans_chiffres"')
5. ->assertCanSeeTableRecords([$deLyon, $piece])
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_client_voit_le_mois_et_la_deductible_proposes_et_les_fournisseurs_de_la_societe`

- **Ligne** : 433
- **Sort** : adapter
- **Module** : 10
- **Clé** : à reprendre par le module 10
- **Données de départ** : préparation : setUp ; fabriques : `Fournisseur` ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `proprietaireDe()`, `collaborateurDuCabinetLie()` ; horloge : `$this->travelTo(self::aParis('2026-05-20 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `Livewire::test(PageDesCharges::class, ['ecran' => PageDesCharges::SOCIETE])` ; `->mountTableAction('ajouterUneCharge')` ; `->set('mountedTableActionsData.0.lignes', ['ligne' => ['taux' => '2000', 'ht' => '50,00']])` ; `->set('mountedTableActionsData.0.lignes.ligne.ht', '72,50')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (11) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. ->assertSet('mountedTableActionsData.0.mois_tva', '2026-05')
5. ->assertSet('mountedTableActionsData.0.lignes.ligne.tva_deductible', '11,60')
6. ->assertSee('Mois de TVA proposé')
7. ->assertSee('TVA déductible proposée')
8. ->assertSee('Grossiste Est')
9. $this->assertSame(1, Fournisseur::query()->withoutGlobalScopes()->count())
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_fournisseurs_proposes_sont_ceux_de_la_societe_et_jamais_d_une_autre`

- **Ligne** : 460
- **Sort** : adapter
- **Module** : 10
- **Clé** : à reprendre par le module 10
- **Données de départ** : préparation : setUp ; fabriques : `Fournisseur` ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `proprietaireDe()`, `fournisseurCreeDans()`, `administrateur()` ; horloge : `$this->travelTo(self::aParis('2026-05-20 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `$this->archiverLeFournisseurDeLaSociete($this->fournisseurCreeDans($this->lyon, ['nom' => 'Grossiste fermé']))` ; `$this->deposer($this->proprietaire, $this->societe, $this->saisie(champs: ['fournisseur' => 'Bailleur de Lyon', 'numero_piece' => 'L-1']))` ; `Livewire::test(PageDesCharges::class, ['ecran' => PageDesCharges::SOCIETE])` ; `->mountTableAction('ajouterUneCharge')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
3. ->assertSee('Grossiste Est')
4. ->assertSee('Grossiste Sud')
5. ->assertSee('Bailleur de Lyon')
6. ->assertDontSee('Grossiste fermé')
7. ->assertDontSee('Grossiste Marseillais')
8. ->assertSee('Texte libre, ou un fournisseur de la société ou de vos charges')
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_page_montre_la_tva_du_mois`

- **Ligne** : 490
- **Sort** : adapter
- **Module** : 10
- **Clé** : à reprendre par le module 10
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `proprietaireDe()`, `administrateur()` ; horloge : `$this->travelTo(self::aParis('2026-05-20 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->deposer($this->proprietaire, $this->societe, $this->saisie(champs: ['numero_piece' => 'Q-1']))` ; `Livewire::test(PageDesCharges::class, ['ecran' => PageDesCharges::SOCIETE])` ; `->set('moisDeLaTva', '2026-04')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. ->assertSeeHtml('data-tva-du-mois="complete"')
3. ->assertSet('moisDeLaTva', '2026-05')
4. ->assertSee('-240,00')
5. ->assertSee('avec 0,00')
6. ->assertSeeHtml('data-tva-du-mois="charges"')
7. ->assertSee('TVA déductible des charges à valider')
8. ->assertSee('240,00')
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_menu_des_periodes_elide_le_mois_qui_ouvre_l_exercice`

- **Ligne** : 515
- **Sort** : adapter
- **Module** : 10
- **Clé** : à reprendre par le module 10
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-05-20 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `DB::table('societes')` ; `Livewire::test(PageDesCharges::class, ['ecran' => PageDesCharges::SOCIETE])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertSame(['civile:2026' => 'Année 2026', 'civile:2025' => 'Année 2025', 'exercice:2027' => 'Exercice d\'avril 2026 à mars 2027', 'exercice:2026' => 'Exercice d\'avril 2025 à mars 2026',], Livewire::test(PageDesCharges::class, ['ecran' => PageDesCharges::SOCIETE])->instance()->periodes(),)
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_proprietaire_supprime_un_type_inutilise_et_le_comptable_n_a_pas_les_types`

- **Ligne** : 536
- **Sort** : adapter
- **Module** : 10
- **Clé** : à reprendre par le module 10
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `proprietaireDe()`, `collaborateurDuCabinetLie()` ; horloge : `$this->travelTo(self::aParis('2026-05-20 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(GererLesTypesDeChargeAction::class)` ; `Livewire::test(PageDesCharges::class, ['ecran' => PageDesCharges::CABINET, 'lien' => (string) $lien->uuid])` ; `Livewire::test(PageDesCharges::class, ['ecran' => PageDesCharges::SOCIETE])` ; `->callTableAction('supprimerUnType', data: ['type' => (string) $type->uuid])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (11) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. ->assertTableActionHidden('typesDeCharge')
5. ->assertTableActionHidden('ajouterUnType')
6. ->assertTableActionHidden('supprimerUnType')
7. ->assertHasNoTableActionErrors()
8. ->assertTableActionHidden('supprimerUnType')
9. $this->assertNull(TypeDeChargeDeLaSociete::query()->withoutGlobalScopes()->find($type->getKey()))
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
