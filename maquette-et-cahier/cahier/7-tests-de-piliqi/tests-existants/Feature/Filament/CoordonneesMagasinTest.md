# `tests/Feature/Filament/CoordonneesMagasinTest.php`

- **Sort du fichier** : adapter
- **Module** : 1 (7)
- **Objet** : Écrans du socle : établissement, équipe, notifications, panneaux.
- **Tests** : 7 ; **assertions** (développées dans les aides) : 49 ; sorts : adapter 7

## `test_le_responsable_regle_l_e_mail_et_le_telephone_du_magasin`

- **Ligne** : 30
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Browser/Etablissements/FicheDUnEtablissementTest` · `test_enregistrer_l_etablissement`
- **Données de départ** : aides : `ouvrirUneSociete()`, `responsable()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(CoordonneesMagasin::class)` ; `->fillForm(['email' => 'lyon@boutique.test', 'telephone' => '04 72 00 00 00', 'references_acheteur' => ['CLI-4521', ' CLI-4521 ', 'ACH-9']])` ; `->call('save')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A10 : le texte vérifié devient le message du catalogue de la maquette, celui de l'entrée du cahier (`messages-fr.json`).
- **Assertions** (12) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertSeeText(['Ma Boutique', (string) $magasin->siret])
3. ->assertFormFieldDoesNotExist('nom')
4. ->assertFormFieldDoesNotExist('siret')
5. ->assertHasNoFormErrors()
6. ->assertNotified('Coordonnées du magasin enregistrées')
7. ->assertFormSet(['references_acheteur' => ['CLI-4521', 'ACH-9']])
8. $this->assertSame(['lyon@boutique.test', '04 72 00 00 00', ['CLI-4521', 'ACH-9'], 'Ma Boutique'], [$regle->email, $regle->telephone, $regle->references_acheteur, $regle->nom])
9. $this->assertSame(['lyon@boutique.test', '04 72 00 00 00'], [Emetteur::duMagasin($regle)->email, Emetteur::duMagasin($regle)->telephone])
10. $this->assertSame($societe->getAttributes(), $societe->fresh()->getAttributes())
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_reference_d_acheteur_trop_longue_est_refusee`

- **Ligne** : 52
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/ModifierUnEtablissementTest` · `test_qui_modifie_quoi`
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(CoordonneesMagasin::class)` ; `->fillForm(['references_acheteur' => [str_repeat('A', 101)]])` ; `->call('save')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertHasFormErrors(['references_acheteur.0'])
3. $this->assertNull($magasin->fresh()->references_acheteur)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_vendeur_n_y_accede_pas`

- **Ligne** : 65
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/ModifierUnEtablissementTest` · `test_qui_modifie_quoi`
- **Entrée à créer** : `tests/Feature/Filament/CoordonneesEtablissementTest` · `test_un_vendeur_n_y_accede_pas` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : aides : `ouvrirUneSociete()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(CoordonneesMagasin::class)` ; `$this->get(CoordonneesMagasin::getUrl(tenant: $magasin))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertForbidden()
3. ->assertForbidden()
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_vendeur_a_qui_le_responsable_coche_les_parametres_y_accede`

- **Ligne** : 75
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/ModifierUnEtablissementTest` · `test_parametres_dans_le_panneau_et_dans_l_espace_de_la_societe`
- **Données de départ** : aides : `ouvrirUneSociete()`, `responsable()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `app(CreerMembreAction::class)` ; `->handle($responsable, $magasin, ['name' => 'Paul Martin'], RoleMagasin::Vendeur, [...RoleMagasin::Vendeur->permissionsParDefaut(TypeDActivite::Comme…` ; `Livewire::test(CoordonneesMagasin::class)` ; `->fillForm(['telephone' => '04 72 11 11 11'])` ; `->call('save')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertHasNoFormErrors()
3. $this->assertSame('04 72 11 11 11', $magasin->fresh()->telephone)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_coordonnees_restent_celles_du_magasin_actif`

- **Ligne** : 94
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/ModifierUnEtablissementTest` · `test_code_d_un_autre_etablissement`
- **Données de départ** : aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(CoordonneesMagasin::class)` ; `->fillForm(['telephone' => '04 72 00 00 00', 'references_acheteur' => ['CLI-LYON']])` ; `->call('save')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertFormSet(['email' => 'villeurbanne@boutique.test', 'telephone' => null, 'references_acheteur' => []])
3. ->assertSeeText('Villeurbanne')
4. ->assertDontSeeText('CLI-LYON')
5. $this->assertSame(['04 72 00 00 00', ['CLI-LYON']], [$lyon->fresh()->telephone, $lyon->fresh()->references_acheteur])
6. $this->assertSame([null, null], [$villeurbanne->fresh()->telephone, $villeurbanne->fresh()->references_acheteur])
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_ni_un_compte_de_cabinet_ni_un_magasin_ferme_ne_reglent_les_coordonnees`

- **Ligne** : 119
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/ModifierUnEtablissementTest` · `test_etablissement_ferme_en_lecture_seule`
- **Données de départ** : aides : `ouvrirUneSociete()`, `collaborateurDuCabinetLie()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(CoordonneesMagasin::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
  - A8 : aucun compte d'un cabinet n'ouvre un établissement du client ; il lit dans le dossier du client (`cabinets.md`, 07/12/2026).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. ->assertForbidden()
5. ->assertForbidden()
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_page_ouverte_avant_la_correction_d_une_autre_personne_ne_l_efface_pas`

- **Ligne** : 138
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/ModifierUnEtablissementTest` · `test_demenagement_dans_un_autre_territoire`
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(CoordonneesMagasin::class)` ; `->fillForm(['telephone' => '04 72 00 00 00'])` ; `->call('save')` ; `->fillForm(['references_acheteur' => ['ACH-9']])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertNotified(CoordonneesMagasin::AUTRES_PARAMETRES_CHANGES)
3. ->assertFormSet(['references_acheteur' => ['CLI-4521']])
4. ->assertNotified(ModifierLesParametresDuMagasinAction::REFUS_PERIMES)
5. $this->assertSame(['04 72 00 00 00', ['CLI-4521']], [$magasin->fresh()->telephone, $magasin->fresh()->references_acheteur])
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
