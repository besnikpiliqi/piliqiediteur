# `tests/Feature/Charges/DroitsSurLesChargesTest.php`

- **Sort du fichier** : adapter
- **Module** : 10 (14)
- **Objet** : Charges et TVA de la société.
- **Tests** : 14 ; **assertions** (développées dans les aides) : 126 ; sorts : adapter 14

## `test_le_proprietaire_sans_comptable_voit_tout_ajoute_et_valide_lui_meme`

- **Ligne** : 72
- **Sort** : adapter
- **Module** : 10
- **Clé** : à reprendre par le module 10
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(DroitsSurLesCharges::class)` ; `$this->deposer($this->proprietaire, $this->societe)` ; `app(ValiderUneChargeAction::class)` ; `->handle($this->proprietaire, $this->societe, $charge->uuid)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (12) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertNotNull($acces)
3. $this->assertTrue($acces->chargesDeLaSociete)
4. $this->assertNull($acces->magasins)
5. $this->assertSame(ValideePar::Proprietaire, $acces->valideComme)
6. $this->assertSame(EtatDeLaCharge::AValider, $charge->etat)
7. $this->assertSame(OrigineDeLaCharge::Client, $charge->origine)
8. $this->assertSame(EtatDeLaCharge::Validee, $validee->etat)
9. $this->assertSame(ValideePar::Proprietaire, $validee->validee_par)
10. $this->assertSame('Validée par le propriétaire', $validee->validee_par->getLabel())
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_proprietaire_dont_le_cabinet_est_lie_ne_valide_pas`

- **Ligne** : 91
- **Sort** : adapter
- **Module** : 10
- **Clé** : à reprendre par le module 10
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `proprietaireDe()`, `collaborateurDuCabinetLie()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `$this->deposer($this->proprietaire, $this->societe)` ; `app(DroitsSurLesCharges::class)` ; `app(ValiderUneChargeAction::class)` ; `->handle($this->proprietaire, $this->societe, $charge->uuid)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. $this->assertNull(app(DroitsSurLesCharges::class)->pour($this->proprietaire, $this->societe)?->valideComme)
5. $this->assertThrows(fn () => app(ValiderUneChargeAction::class)->handle($this->proprietaire, $this->societe, $charge->uuid), AuthorizationException::class, ValiderUneChargeAction::REFUS_DROIT)
6. $this->assertSame(EtatDeLaCharge::AValider, $charge->fresh()?->etat)
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_proprietaire_valide_lui_meme_quand_son_cabinet_n_a_plus_les_charges`

- **Ligne** : 102
- **Sort** : adapter
- **Module** : 10
- **Clé** : à reprendre par le module 10
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `proprietaireDe()`, `collaborateurDuCabinetLie()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `app(ReglerLesAutorisationsDuCabinetAction::class)` ; `->handle($this->proprietaire, $lien, PermissionRegistry::casesDuCabinet(array_values(array_diff(PermissionRegistry::parDefautDuCabinet($this->societe…` ; `app(DroitsSurLesCharges::class)` ; `$this->deposer($collaborateur, $this->societe)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. $this->assertNull(app(DroitsSurLesCharges::class)->pour($collaborateur->fresh() ?? $collaborateur, $this->societe))
5. $this->assertSame(ValideePar::Proprietaire, app(DroitsSurLesCharges::class)->pour($this->proprietaire, $this->societe)?->valideComme)
6. $this->assertThrows(fn () => $this->deposer($collaborateur, $this->societe), AuthorizationException::class, GestesSurLesCharges::REFUS)
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_administrateur_coche_voit_la_societe_et_ses_magasins_coches_sans_jamais_valider`

- **Ligne** : 115
- **Sort** : adapter
- **Module** : 10
- **Clé** : à reprendre par le module 10
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `proprietaireDe()`, `administrateur()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `$this->deposer($this->proprietaire, $this->societe)` ; `$this->deposer($this->proprietaire, $this->societe, $this->saisie(champs: ['magasin' => $this->lyon->uuid, 'numero_piece' => 'L-1']))` ; `$this->deposer($this->proprietaire, $this->societe, $this->saisie(champs: ['magasin' => $this->paris->uuid, 'numero_piece' => 'P-1']))` ; `app(DroitsSurLesCharges::class)` ; `app(ChargesDeLaSociete::class)` ; `$this->deposer($administrateur, $this->societe, $this->saisie(champs: ['magasin' => $this->lyon->uuid, 'numero_piece' => 'L-2']))` ; `$this->deposer($administrateur, $this->societe, $this->saisie(champs: ['magasin' => $this->paris->uuid, 'numero_piece' => 'P-2']))` ….
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertNotNull($acces)
3. $this->assertFalse($acces->valide())
4. $this->assertEqualsCanonicalizing([$deLaSociete->getKey(), $deLyon->getKey()], app(ChargesDeLaSociete::class)->visibles($acces)->pluck('id')->all())
5. $this->assertFalse($acces->voit($deParis))
6. $this->assertSame(EtatDeLaCharge::AValider, $ajoutee->etat)
7. $this->assertThrows(fn () => $this->deposer($administrateur, $this->societe, $this->saisie(champs: ['magasin' => $this->paris->uuid, 'numero_piece' => 'P-2'])), InvalidArgumentException::class, EcritureDUneCharge::REFUS_MAGASIN)
8. $this->assertThrows(fn () => app(ValiderUneChargeAction::class)->handle($administrateur, $this->societe, $ajoutee->uuid), AuthorizationException::class, ValiderUneChargeAction::REFUS_DROIT)
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_administrateur_sans_la_case_n_a_aucun_acces`

- **Ligne** : 135
- **Sort** : adapter
- **Module** : 10
- **Clé** : à reprendre par le module 10
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `proprietaireDe()`, `administrateur()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `app(DroitsSurLesCharges::class)` ; `$this->deposer($administrateur, $this->societe)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertNotContains(PermissionRegistry::CHARGES_AJOUTER, PermissionRegistry::modeleDeLAdministrateur($this->societe->type_activite))
3. $this->assertNull(app(DroitsSurLesCharges::class)->pour($administrateur, $this->societe))
4. $this->assertThrows(fn () => $this->deposer($administrateur, $this->societe), AuthorizationException::class, GestesSurLesCharges::REFUS)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_responsable_coche_ne_voit_que_les_charges_de_son_magasin`

- **Ligne** : 145
- **Sort** : adapter
- **Module** : 10
- **Clé** : à reprendre par le module 10
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `proprietaireDe()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `$this->deposer($this->proprietaire, $this->societe)` ; `$this->deposer($this->proprietaire, $this->societe, $this->saisie(champs: ['magasin' => $this->paris->uuid, 'numero_piece' => 'P-1']))` ; `$this->deposer($responsable, $this->societe, $this->saisie(champs: ['numero_piece' => 'L-1']))` ; `app(DroitsSurLesCharges::class)` ; `app(ChargesDeLaSociete::class)` ; `$this->deposer($responsable, $this->societe, $this->saisie(champs: ['magasin' => $this->paris->uuid, 'numero_piece' => 'P-2']))` ; `app(ValiderUneChargeAction::class)` ….
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertSame($this->lyon->getKey(), $ajoutee->magasin_id)
3. $this->assertNotNull($acces)
4. $this->assertFalse($acces->chargesDeLaSociete)
5. $this->assertSame([$ajoutee->getKey()], app(ChargesDeLaSociete::class)->visibles($acces)->pluck('id')->all())
6. $this->assertNull(app(ChargesDeLaSociete::class)->trouver($acces, $deParis->uuid))
7. $this->assertThrows(fn () => $this->deposer($responsable, $this->societe, $this->saisie(champs: ['magasin' => $this->paris->uuid, 'numero_piece' => 'P-2'])), InvalidArgumentException::class, EcritureDUneCharge::REFUS_MAGASIN)
8. $this->assertThrows(fn () => app(ValiderUneChargeAction::class)->handle($responsable, $this->societe, $ajoutee->uuid), AuthorizationException::class, ValiderUneChargeAction::REFUS_DROIT)
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_responsable_sans_la_case_n_a_aucun_acces`

- **Ligne** : 164
- **Sort** : adapter
- **Module** : 10
- **Clé** : à reprendre par le module 10
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `proprietaireDe()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `app(DroitsSurLesCharges::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertNotContains(PermissionRegistry::CHARGES_AJOUTER, $responsable->autorisationsDans($this->lyon))
3. $this->assertNull(app(DroitsSurLesCharges::class)->pour($responsable, $this->societe))
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_vendeur_n_a_jamais_les_charges`

- **Ligne** : 173
- **Sort** : adapter
- **Module** : 10
- **Clé** : à reprendre par le module 10
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `proprietaireDe()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `app(DroitsSurLesCharges::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertNull(app(DroitsSurLesCharges::class)->pour($vendeur, $this->societe))
3. $this->assertThrows(fn () => $this->membre($this->lyon, RoleMagasin::Vendeur, [PermissionRegistry::CHARGES_AJOUTER]), LogicException::class, AffectationsDesMembres::MESSAGE_REFUSEES_AUX_VENDEURS)
4. $this->assertThrows(fn () => $this->membre($this->lyon, RoleMagasin::Observateur, [PermissionRegistry::CHARGES_AJOUTER]), LogicException::class, AffectationsDesMembres::MESSAGE_REFUSEES_AUX_VENDEURS)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_validation_des_charges_ne_se_coche_jamais_a_un_compte_de_la_societe`

- **Ligne** : 183
- **Sort** : adapter
- **Module** : 10
- **Clé** : à reprendre par le module 10
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `proprietaireDe()`, `administrateur()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `DB::table('autorisations_affectations')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertNotContains(PermissionRegistry::CHARGES_VALIDER, PermissionRegistry::pourLeType($this->societe->type_activite))
3. $this->assertNotContains(PermissionRegistry::CHARGES_VALIDER, PermissionRegistry::duProprietaire($this->societe->type_activite))
4. $this->assertContains(PermissionRegistry::CHARGES_VALIDER, PermissionRegistry::parDefautDuCabinet($this->societe->type_activite))
5. $this->assertThrows(fn () => $this->administrateur($this->lyon, autorisationsMagasin: [PermissionRegistry::CHARGES_VALIDER]), InvalidArgumentException::class)
6. $this->assertThrows(fn () => DB::table('autorisations_affectations')->insert(['affectation_id' => $affectation, 'autorisation' => PermissionRegistry::CHARGES_VALIDER]), QueryException::class, 'la validation des charges ne s\'accorde qu\'au cabinet lié')
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_collaborateur_confie_ajoute_et_valide_et_celui_qui_ne_l_est_pas_rien`

- **Ligne** : 195
- **Sort** : adapter
- **Module** : 10
- **Clé** : à reprendre par le module 10
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `proprietaireDe()`, `collaborateurDuCabinetLie()`, `collaborateur()`, `proprietaireDuCabinet()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(DroitsSurLesCharges::class)` ; `$this->deposer($confie, $this->societe)` ; `$this->deposer($confie, $this->societe, $this->saisie(champs: ['numero_piece' => 'Q-2']), avecLaPiece: false)` ; `$this->deposer($nonConfie, $this->societe)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (17) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. $this->assertNotNull($acces)
5. $this->assertSame(ValideePar::Cabinet, $acces->valideComme)
6. $this->assertTrue($acces->estComptable())
7. $this->assertNotNull(app(DroitsSurLesCharges::class)->pour($proprietaireDuCabinet, $this->societe))
8. $this->assertNull(app(DroitsSurLesCharges::class)->pour($nonConfie, $this->societe))
9. $this->assertSame(EtatDeLaCharge::Validee, $ajoutee->etat)
10. $this->assertSame(OrigineDeLaCharge::Comptable, $ajoutee->origine)
11. $this->assertSame(ValideePar::Cabinet, $ajoutee->validee_par)
12. $this->assertStringContainsString($cabinet->getFilamentName(), (string) $ajoutee->validee_par_nom)
13. $this->assertSame($this->societe->getKey(), $ajoutee->societe_id)
14. $this->assertThrows(fn () => $this->deposer($confie, $this->societe, $this->saisie(champs: ['numero_piece' => 'Q-2']), avecLaPiece: false), InvalidArgumentException::class, DeposerUneChargeAction::REFUS_COMPTABLE_SANS_PIECE)
15. $this->assertThrows(fn () => $this->deposer($nonConfie, $this->societe), AuthorizationException::class, GestesSurLesCharges::REFUS)
16. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
17. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_expert_comptable_declare_ajoute_et_valide`

- **Ligne** : 220
- **Sort** : adapter
- **Module** : 10
- **Clé** : à reprendre par le module 10
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->deposer($this->proprietaire, $this->societe)` ; `app(DroitsSurLesCharges::class)` ; `app(ValiderUneChargeAction::class)` ; `->handle($expert, $this->societe, $charge->uuid)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertNotNull($acces)
3. $this->assertSame(ValideePar::ExpertComptable, $acces->valideComme)
4. $this->assertNull(app(DroitsSurLesCharges::class)->pour($this->proprietaire, $this->societe)?->valideComme)
5. $this->assertSame(ValideePar::ExpertComptable, $validee->validee_par)
6. $this->assertSame(1, Charge::query()->withoutGlobalScopes()->where('etat', EtatDeLaCharge::Validee->value)->count())
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_cabinet_d_expertise_comptable_n_a_pas_de_charges`

- **Ligne** : 235
- **Sort** : adapter
- **Module** : 10
- **Clé** : à reprendre par le module 10
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `proprietaireDe()`, `ouvrirUnCabinet()`, `proprietaireDuCabinet()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(DroitsSurLesCharges::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. $this->assertNull(app(DroitsSurLesCharges::class)->pour($this->proprietaireDuCabinet($cabinet), $cabinet))
5. $this->assertNull(app(DroitsSurLesCharges::class)->pour($this->proprietaire, $cabinet))
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_ni_le_cabinet_ni_l_expert_comptable_ne_touchent_aux_types_de_la_societe`

- **Ligne** : 249
- **Sort** : adapter
- **Module** : 10
- **Clé** : à reprendre par le module 10
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `proprietaireDe()`, `collaborateurDuCabinetLie()`, `administrateur()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(GererLesTypesDeChargeAction::class)` ; `app(TenantContext::class)` ; `app(DroitsSurLesCharges::class)` ; `app(TypesDeCharge::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (15) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. $this->assertFalse(app(DroitsSurLesCharges::class)->pour($collaborateur, $this->societe)?->gereLesTypes)
5. $this->assertThrows(fn () => app(GererLesTypesDeChargeAction::class)->choisirLesHabituels($collaborateur, $this->societe, [TypeDeCharge::Gaz]), AuthorizationException::class, GererLesTypesDeChargeAction::REFUS_DROIT)
6. $this->assertThrows(fn () => app(GererLesTypesDeChargeAction::class)->ajouter($collaborateur, $this->societe, 'Jardinage', NatureDeCharge::Services), AuthorizationException::class, GererLesTypesDeChargeAction::REFUS_DROIT)
7. $this->assertThrows(fn () => app(GererLesTypesDeChargeAction::class)->archiver($collaborateur, $this->societe, (string) $type->uuid, true), AuthorizationException::class, GererLesTypesDeChargeAction::REFUS_DROIT)
8. $this->assertThrows(fn () => app(GererLesTypesDeChargeAction::class)->supprimer($collaborateur, $this->societe, (string) $type->uuid), AuthorizationException::class, GererLesTypesDeChargeAction::REFUS_DROIT)
9. $this->assertSame([TypeDeCharge::Loyer, TypeDeCharge::Electricite], app(TypesDeCharge::class)->habituels($this->societe))
10. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
11. $this->assertFalse(app(DroitsSurLesCharges::class)->pour($expert, $autre->societe)?->gereLesTypes)
12. $this->assertThrows(fn () => app(GererLesTypesDeChargeAction::class)->choisirLesHabituels($expert, $autre->societe, [TypeDeCharge::Gaz]), AuthorizationException::class, GererLesTypesDeChargeAction::REFUS_DROIT)
13. $this->assertSame([TypeDeCharge::Gaz], app(TypesDeCharge::class)->habituels($this->societe))
14. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
15. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_type_de_la_societe_jamais_utilise_se_supprime_et_un_type_utilise_s_archive`

- **Ligne** : 279
- **Sort** : adapter
- **Module** : 10
- **Clé** : à reprendre par le module 10
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(GererLesTypesDeChargeAction::class)` ; `app(TenantContext::class)` ; `$this->deposer($this->proprietaire, $this->societe, $this->saisie('societe:'.$utilise->uuid, champs: ['fournisseur' => 'Nettoyage Pro', 'numero_piece…` ; `app(TypesDeCharge::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => app(GererLesTypesDeChargeAction::class)->supprimer($this->proprietaire, $this->societe, (string) $utilise->uuid), LogicException::class, GererLesTypesDeChargeAction::REFUS_UTILISE)
3. $this->assertSame(['Ménage'], app(TypesDeCharge::class)->tousDeLaSociete($this->societe)->pluck('nom')->all())
4. $this->assertSame('Ménnage', $entree->anciennes_valeurs['type'] ?? null)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
