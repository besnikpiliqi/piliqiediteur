# `tests/Feature/Filament/TelechargerLesDocumentsTest.php`

- **Sort du fichier** : adapter
- **Module** : 11 (21)
- **Objet** : Tableau de bord de l'établissement et téléchargements.
- **Tests** : 21 ; **assertions** (développées dans les aides) : 190 ; sorts : adapter 21

## `test_la_page_du_magasin_s_ouvre_au_proprietaire_et_a_qui_il_coche_l_autorisation`

- **Ligne** : 77
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `responsable()`, `membre()`, `administrateur()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-03-10 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ModifierMembreAction::class)` ; `->handle($this->proprietaireDe($this->magasin), $responsable, RoleMagasin::Responsable, [PermissionRegistry::DOCUMENTS_TELECHARGER])` ; `$this->get(TelechargerLesDocuments::getUrl(panel: 'app', tenant: $this->magasin))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertSame($ouvre, TelechargerLesDocuments::canAccess(), $compte->name)
3. $this->assertTrue(TelechargerLesDocuments::canAccess())
4. ->assertOk()
5. ->assertSeeText(['Période et documents', 'Tout sélectionner', 'PDF (ZIP)', 'Récapitulatif (CSV)'])
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_raccourcis_posent_la_periode_dans_le_calendrier_du_magasin_et_de_l_exercice`

- **Ligne** : 95
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-03-10 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(TelechargerLesDocuments::class)` ; `->call('raccourci', $raccourci)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. ->assertSet('du', '2026-03-01')
3. ->assertSet('au', '2026-03-31')
4. ->assertSet('du', $du)
5. ->assertSet('au', $au)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_dans_l_espace_du_cabinet_les_raccourcis_suivent_l_exercice_du_client_et_ses_changements_legaux`

- **Ligne** : 113
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `collaborateurDuCabinetLie()`, `lierLeCabinet()` ; horloge : `$this->travelTo(self::aParis('2026-03-10 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->lierLeCabinet($cabinet, $juin, [...PermissionRegistry::parDefautDuCabinet($juin->societe->type_activite), PermissionRegistry::DOCUMENTS_TELECH…` ; `app(ChangerFinExerciceAction::class)` ; `->handle($this->magasin->societe->fresh(), 6, '2026-06-30', '2026-03-05', OrganeDeLaDecision::AssembleeGeneraleExtraordinaire, 'Claire Martin, Cabine…` ; `Livewire::test(TelechargerLesDocumentsDuCabinet::class)` ; `->set('client', $juin->societe->uuid)` ; `->call('raccourci', 'exercice')` ; `->call('raccourci', 'exercice_precedent')` ; `->set('client', $this->magasin->societe->uuid)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (14) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
5. ->assertSet('du', '2025-07-01')
6. ->assertSet('au', '2026-06-30')
7. ->assertSet('du', '2024-07-01')
8. ->assertSet('au', '2025-06-30')
9. ->assertSet('du', '2026-01-01')
10. ->assertSet('au', '2026-06-30')
11. ->assertSet('du', '2025-01-01')
12. ->assertSet('au', '2025-12-31')
13. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
14. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_seule_marque_piece_manquante_choisit_les_achats_et_passe_a_la_demande`

- **Ligne** : 135
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : préparation : setUp ; fabriques : `Fournisseur` ; aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-03-10 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `Livewire::test(TelechargerLesDocuments::class)` ; `->set('types', [TypeDeDocumentTelechargeable::FacturesAchat->value])` ; `->set('pieceManquanteSeulement', true)` ; `->set('format', FormatDuTelechargement::Csv->value)` ; `->call('toutSelectionner')` ; `->call('telecharger')` ; `->set('pieceManquanteSeulement', false)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. ->assertSeeText(['Seulement ceux dont la pièce du fournisseur manque', $sansPiece->numero, $avecPiece->numero, 'Pièce du fournisseur manquante'])
3. ->assertSeeText(['Documents trouvés : 1', $sansPiece->numero])
4. ->assertDontSeeText($avecPiece->numero)
5. ->assertNotified('Votre fichier est en préparation.')
6. $this->assertSame([true, 1, ['achats:'.$this->magasin->id.':'.$sansPiece->id]], [$telechargement->piece_manquante_seulement, $telechargement->nombre_documents, $telechargement->selection])
7. ->assertSeeText('Documents trouvés : 2')
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_clic_dans_l_espace_de_la_societe_ne_lit_chaque_magasin_qu_une_fois`

- **Ligne** : 158
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `proprietaireDe()`, `ouvrirUnAutreMagasin()` ; horloge : `$this->travelTo(self::aParis('2026-03-10 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(TelechargerLesDocumentsDeLaSociete::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertSame($requetes[3] - $requetes[2], $requetes[4] - $requetes[3])
3. $this->assertLessThanOrEqual(count(TypeDeDocumentTelechargeable::cases()), $requetes[4] - $requetes[3], 'Un magasin de plus : une lecture par type, rien d\'autre.')
4. $this->assertLessThanOrEqual(12 + 2 * count(TypeDeDocumentTelechargeable::cases()), $requetes[2])
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_clic_dans_l_espace_du_cabinet_ne_relit_pas_les_autres_clients`

- **Ligne** : 177
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `collaborateurDuCabinetLie()`, `lierLeCabinet()` ; horloge : `$this->travelTo(self::aParis('2026-03-10 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->lierLeCabinet($cabinet, $client, [...PermissionRegistry::parDefautDuCabinet($client->societe->type_activite), PermissionRegistry::DOCUMENTS_TE…` ; `Livewire::test(TelechargerLesDocumentsDuCabinet::class)` ; `->set('client', $this->magasin->societe->uuid)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
5. $this->assertSame($requetes[2] - $requetes[1], $requetes[3] - $requetes[2])
6. $this->assertLessThanOrEqual(6, $requetes[3] - $requetes[2], 'Un client de plus : seulement la question du téléchargement dans son magasin.')
7. $this->assertLessThanOrEqual(80, $requetes[1])
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_tout_selectionner_prend_tous_les_documents_trouves_au_dela_de_la_page_affichee`

- **Ligne** : 202
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-03-10 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->vendreDesTickets(TelechargerLesDocuments::DOCUMENTS_PAR_PAGE + 2)` ; `Livewire::test(TelechargerLesDocuments::class)` ; `->set('types', [TypeDeDocumentTelechargeable::Ventes->value])` ; `->call('toutSelectionner')` ; `->call('pageSuivante')` ; `->call('toutDeselectionner')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. ->assertSeeText('Documents trouvés : '.count($tickets))
3. ->assertSeeText('Page 1 sur 2')
4. ->assertSeeText('Sélection : '.count($tickets).' documents')
5. $this->assertCount(count($tickets), $page->get('selection'))
6. ->assertSeeText('Page 2 sur 2')
7. ->assertSet('selection', [])
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_telecharger_ne_retient_que_les_documents_et_les_magasins_que_la_page_propose`

- **Ligne** : 218
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-03-10 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->vendreDesTickets(2)` ; `Livewire::test(TelechargerLesDocumentsDeLaSociete::class)` ; `->set('magasinsCoches', [$this->magasin->id, $autre->id, [$autre->id]])` ; `->set('types', [TypeDeDocumentTelechargeable::Ventes->value])` ; `->set('format', FormatDuTelechargement::Csv->value)` ; `->set('selection', ['ventes:'.$this->magasin->id.':'.$tickets[0]->id, 'ventes:'.$autre->id.':'.$tickets[1]->id, 'ventes:'.$this->magasin->id.':999999…` ; `->call('telecharger')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
3. ->assertSet('magasinsCoches', [$this->magasin->id])
4. ->assertNotified('Votre fichier est en préparation.')
5. $this->assertSame([$this->magasin->societe_id, [$this->magasin->id], ['ventes:'.$this->magasin->id.':'.$tickets[0]->id], StatutDuTelechargement::Pret, 1], [(int) $telechargement->societe_id, $telechargement->magasins, $telechargement->selection, $telechargement->statut, $telechargement->nombre_documents,])
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_espace_de_la_societe_propose_les_magasins_de_la_portee_ou_la_personne_telecharge`

- **Ligne** : 240
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `administrateur()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-03-10 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(TelechargerLesDocumentsDeLaSociete::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. ->assertSet('magasinsCoches', [$gare->id, $this->magasin->id])
3. ->assertSeeText(['Boutique de la Gare (GARE)', 'Boutique du Port (PORT)'])
4. ->assertSet('magasinsCoches', [$this->magasin->id])
5. ->assertDontSeeText('Boutique de la Gare (GARE)')
6. $this->assertFalse(TelechargerLesDocumentsDeLaSociete::canAccess())
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_espace_du_cabinet_propose_les_seuls_clients_qui_lui_accordent_le_telechargement`

- **Ligne** : 258
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `collaborateurDuCabinetLie()` ; horloge : `$this->travelTo(self::aParis('2026-03-10 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(TelechargerLesDocumentsDuCabinet::class)` ; `->set('client', $this->ouvrirUneSociete(['nom' => 'Société non liée'])->societe->uuid)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (12) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. $this->assertFalse(TelechargerLesDocumentsDuCabinet::canAccess())
5. $this->assertTrue(TelechargerLesDocumentsDuCabinet::canAccess())
6. ->assertSet('client', $this->magasin->societe->uuid)
7. ->assertSet('magasinsCoches', [$this->magasin->id])
8. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
9. ->assertSet('magasinsCoches', [])
10. ->assertSeeText('Documents trouvés : 0')
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_lien_sert_le_fichier_a_son_auteur_et_le_refuse_a_tout_autre_compte`

- **Ligne** : 276
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `proprietaireDe()`, `responsable()` ; horloge : `$this->travelTo(self::aParis('2026-03-10 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->telechargerEnTantQue($proprietaire, $telechargement->lien())` ; `$this->telechargerEnTantQue($this->responsable($this->magasin), route('filament.app.telechargements-de-documents.telecharger', ['telechargement' => $…` ; `$this->telechargerEnTantQue($this->proprietaireDe($this->ouvrirUneSociete(['nom' => 'Autre société'])), $telechargement->lien())` ; `$this->telechargerEnTantQue($proprietaire, route('filament.societe.telechargements-de-documents.telecharger', ['telechargement' => 'pas-un-uuid']))` ; `$this->get($telechargement->lien())`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (14) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $reponse->assertOk()
3. ->assertDownload('documents-2026-03-01-au-2026-03-31.csv')
4. $this->assertStringStartsWith("\xEF\xBB\xBF", $reponse->streamedContent())
5. $this->assertSame(['text/csv; charset=UTF-8', 'attachment; filename=documents-2026-03-01-au-2026-03-31.csv', 'nosniff', "sandbox; default-src 'none'", 'no-store, private', 'same-origin',], array_map(fn (string $entete): ?string => $reponse->headers->get($entete), ['Content-Type', 'Content-Disposition', 'X-Content-Type-Options', 'Content-Security-Policy', 'Cache-Control', 'Cross-Origin-Resource-Policy']), 'Le fichier, qui peut contenir des pièces reçues, part comme elles : en pièce jointe, dans un bac à sable, jamais gardé en cache.')
6. $this->assertStringContainsString('/societe/telechargements/', $telechargement->lien())
7. ->assertNotFound()
8. ->assertSeeText(TelechargerLesDocumentsController::INTROUVABLE)
9. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
10. ->assertNotFound()
11. ->assertNotFound()
12. ->assertRedirect()
13. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
14. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_lien_est_refuse_expire_en_preparation_ou_quand_les_droits_sont_retires`

- **Ligne** : 302
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `membre()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-03-10 10:00:00'))` ; `$this->travelTo(self::aParis('2026-03-17 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->telechargerEnTantQue($vendeur, $telechargement->lien())` ; `app(ModifierMembreAction::class)` ; `->handle($this->proprietaireDe($this->magasin), $vendeur, RoleMagasin::Vendeur, [PermissionRegistry::FACTURE_VIEW, PermissionRegistry::FACTURE_VIEW_T…` ; `$this->telechargerEnTantQue($vendeur->refresh(), $telechargement->lien())` ; `$this->telechargerEnTantQue($proprietaire, $enPreparation->lien())` ; `$this->telechargerEnTantQue($proprietaire, $this->telechargementDe($proprietaire)->lien())`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (11) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertStringContainsString('/app/telechargements/', $telechargement->lien())
3. ->assertOk()
4. ->assertForbidden()
5. ->assertSeeText(TelechargerLesDocumentsController::SANS_DROIT)
6. ->assertNotFound()
7. ->assertSeeText(TelechargerLesDocumentsController::EN_PREPARATION)
8. ->assertStatus(410)
9. ->assertSeeText(TelechargerLesDocumentsController::EXPIRE)
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_lien_est_refuse_a_qui_ne_voit_plus_les_documents_du_fichier`

- **Ligne** : 321
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `membre()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-03-10 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->telechargerEnTantQue($vendeur, $telechargement->lien())` ; `app(ModifierMembreAction::class)` ; `->handle($proprietaire, $vendeur, RoleMagasin::Vendeur, [PermissionRegistry::FACTURE_VIEW, PermissionRegistry::DOCUMENTS_TELECHARGER])` ; `$this->telechargerEnTantQue($vendeur->refresh(), $telechargement->lien())` ; `->handle($proprietaire, $vendeur, RoleMagasin::Vendeur, [PermissionRegistry::DOCUMENTS_TELECHARGER])` ; `->handle($proprietaire, $vendeur, RoleMagasin::Vendeur, [PermissionRegistry::FACTURE_VIEW, PermissionRegistry::FACTURE_VIEW_TOUTES, PermissionRegistr…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. ->assertOk()
3. ->assertForbidden()
4. ->assertSeeText(TelechargerLesDocumentsController::SANS_DROIT)
5. ->assertForbidden()
6. ->assertSeeText(TelechargerLesDocumentsController::SANS_DROIT)
7. ->assertOk()
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_lien_d_un_compte_du_cabinet_se_ferme_quand_le_client_lui_retire_une_consultation`

- **Ligne** : 338
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `collaborateurDuCabinetLie()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-03-10 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->telechargerEnTantQue($collaborateur, $telechargement->lien())` ; `app(ReglerLesAutorisationsDuCabinetAction::class)` ; `->handle($this->proprietaireDe($this->magasin), $lien, [ ...array_values(array_diff(PermissionRegistry::parDefautDuCabinet($this->magasin->societe->t…` ; `$this->telechargerEnTantQue($collaborateur->refresh(), $telechargement->lien())`.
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
4. ->assertOk()
5. ->assertForbidden()
6. ->assertSeeText(TelechargerLesDocumentsController::SANS_DROIT)
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_lien_d_un_compte_du_cabinet_se_ferme_avec_le_lien_du_client`

- **Ligne** : 352
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `collaborateurDuCabinetLie()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-03-10 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->telechargerEnTantQue($collaborateur, $telechargement->lien())` ; `app(MettreFinAuLienAction::class)` ; `->handle($this->proprietaireDe($this->magasin), $lien)` ; `$this->telechargerEnTantQue($collaborateur->refresh(), $telechargement->lien())`.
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
4. $this->assertStringContainsString('/cabinet/telechargements/', $telechargement->lien())
5. ->assertOk()
6. ->assertForbidden()
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_vos_telechargements_se_relisent_tant_qu_une_demande_est_en_preparation_puis_montrent_le_lien`

- **Ligne** : 369
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-03-10 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->vendreDesTickets(1)` ; `Livewire::test(VosTelechargements::class, ['societe' => (string) $this->magasin->societe->uuid])` ; `Livewire::test(TelechargerLesDocumentsDeLaSociete::class)` ; `->set('types', [TypeDeDocumentTelechargeable::Ventes->value])` ; `->call('toutSelectionner')` ; `->call('telecharger')` ; `->call([new PreparerLeTelechargementDesDocumentsJob($telechargement->id), 'handle'])` ; `app(TenantContext::class)` ….
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (15) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. ->assertSeeText('Aucun téléchargement.')
3. ->assertDontSeeHtml('wire:poll')
4. ->assertDispatched(VosTelechargements::DEMANDE)
5. ->assertSet('types', [TypeDeDocumentTelechargeable::Ventes->value])
6. $this->assertSame(StatutDuTelechargement::EnPreparation, $telechargement->statut)
7. ->assertSeeText('en préparation.')
8. ->assertSeeHtml('wire:poll.5s')
9. ->assertDontSeeText(VosTelechargements::TRAVAILLEUR_ARRETE)
10. ->assertSeeText('prêt, 1 document,')
11. ->assertSeeHtml('href="'.e($telechargement->refresh()->lien()).'"')
12. ->assertSeeText('Télécharger')
13. ->assertDontSeeHtml('wire:poll')
14. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
15. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_demande_encore_en_preparation_apres_deux_minutes_dit_que_le_service_des_taches_doit_tourner`

- **Ligne** : 403
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-03-10 10:00:00'))` ; `$this->travelTo(self::aParis('2026-03-10 10:01:59'))` ; `$this->travelTo(self::aParis('2026-03-10 10:02:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(VosTelechargements::class, ['societe' => (string) $this->magasin->societe->uuid])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. ->assertDontSeeText(VosTelechargements::TRAVAILLEUR_ARRETE)
3. ->assertSeeText(VosTelechargements::TRAVAILLEUR_ARRETE)
4. ->assertSeeHtml('wire:poll.5s')
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_echec_se_dit_avec_sa_cause_et_arrete_la_relecture`

- **Ligne** : 418
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-03-10 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(VosTelechargements::class, ['societe' => (string) $this->magasin->societe->uuid])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. ->assertSeeText('échec : '.PreparerLeTelechargementDesDocumentsJob::MOTIF_ERREUR)
3. ->assertDontSeeHtml('wire:poll')
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_relecture_de_vos_telechargements_ne_lit_que_les_demandes_de_la_personne_en_peu_de_requetes`

- **Ligne** : 430
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `proprietaireDe()`, `administrateur()` ; horloge : `$this->travelTo(self::aParis('2026-03-10 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(VosTelechargements::class, ['societe' => (string) $this->magasin->societe->uuid])` ; `->call('$refresh')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertSame($requetes[1], $requetes[4], 'Le nombre de requêtes ne dépend pas du nombre de demandes.')
3. $this->assertLessThanOrEqual(4, $requetes[4])
4. ->assertSeeText('Aucun téléchargement.')
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_espace_de_la_societe_propose_les_charges_de_toute_la_societe_et_les_prepare`

- **Ligne** : 457
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-03-10 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(DeposerUneChargeAction::class)` ; `->handle($proprietaire, $societe, SaisieDeCharge::duFormulaire(['type' => 'piliqi:loyer', 'fournisseur' => 'SCI des Halles', 'numero_piece' => 'Q-03'…` ; `app(TenantContext::class)` ; `app(ValiderUneChargeAction::class)` ; `->handle($proprietaire, $societe, (string) $loyer->uuid)` ; `Livewire::test(TelechargerLesDocumentsDeLaSociete::class)` ; `->set('types', [TypeDeDocumentTelechargeable::Charges->value])` ; `->set('magasinsCoches', [])` ….
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (12) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. ->assertSeeText(TypeDeDocumentTelechargeable::Charges->getLabel())
3. ->assertSeeText('Toute la société (charges sans magasin)')
4. ->assertSeeText('Les charges se choisissent par leur mois de TVA')
5. ->assertSet('chargesDeLaSociete', true)
6. ->assertSet('etatDesCharges', 'validees')
7. ->assertSeeText('Charge : Loyer, TVA de mars 2026, validée')
8. ->assertSeeText('Documents trouvés : 1')
9. ->assertNotified('Votre fichier est en préparation.')
10. $this->assertSame([[], true, false, StatutDuTelechargement::Pret, 1], [$telechargement->magasins, $telechargement->charges_de_la_societe, $telechargement->toutes_les_charges, $telechargement->statut, $telechargement->nombre_documents])
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_panneau_d_un_magasin_ne_propose_les_charges_de_toute_la_societe_qu_a_l_expert_comptable_declare`

- **Ligne** : 486
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `membre()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-03-10 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(TelechargerLesDocuments::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. ->assertSeeText(TypeDeDocumentTelechargeable::Charges->getLabel())
3. $page->assertSeeText('Aussi les charges de « Toute la société »')
4. ->assertSet('chargesDeLaSociete', true)
5. $page->assertDontSeeText('Aussi les charges de « Toute la société »')
6. ->assertSet('chargesDeLaSociete', false)
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
