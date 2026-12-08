# `tests/Feature/Cabinets/PanneauCabinetTest.php`

- **Sort du fichier** : adapter
- **Module** : 13 (7)
- **Objet** : Cabinets, leur équipe et le lien avec le client.
- **Tests** : 7 ; **assertions** (développées dans les aides) : 74 ; sorts : adapter 6, retirer 1

## `test_chaque_page_et_ressource_du_panneau_cabinet_declare_son_acces_et_a_une_policy`

- **Ligne** : 72
- **Sort** : adapter
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : aides : `ouvrirUnCabinet()`, `proprietaireDuCabinet()`, `ouvrirUneSociete()`, `proprietaireDe()`, `administrateur()`, `lierLeCabinet()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->lierLeCabinet($cabinet, $this->ouvrirUneSociete(['nom' => 'Client qui accorde le téléchargement']), [...PermissionRegistry::parDefautDuCabinet…` ; `(new ReflectionMethod($page, 'canAccess'))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (17) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
4. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
5. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
6. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
7. $this->assertContains(TableauDeBordDuCabinet::class, $pages)
8. $this->assertSame($page, (new ReflectionMethod($page, 'canAccess'))->getDeclaringClass()->getName(), $page)
9. $this->assertSame(['proprietaire' => true, 'autre_cabinet' => false, 'commerce' => false, 'administrateur' => false, 'suspendu' => false, 'sans_connexion' => false], ['proprietaire' => $this->ouvre($page, $proprietaire, $cabinet), 'autre_cabinet' => $this->ouvre($page, $this->proprietaireDuCabinet($this->ouvrirUnCabinet(SocieteFactory::sirenFictif())), $cabinet), 'commerce' => $this->ouvre($page, $proprietaireDUnCommerce, $magasin->societe), 'administrateur' => $this->ouvre($page, $administrateur, $magasin->societe), 'suspendu' => $this->ouvre($page, $suspendu->fresh(), $autreCabinet), 'sans_connexion' => $this->ouvre($page, null, $cabinet),], $page,)
10. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
11. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
12. $this->assertTrue(is_subclass_of($ressource, RessourceDuPanneauCabinet::class), $ressource)
13. $this->assertFalse($ressource::shouldCheckPolicyExistence(), $ressource)
14. $this->assertNotNull(Gate::getPolicyFor($ressource::getModel()), $ressource)
15. $this->assertFalse(RessourceDuPanneauCabinet::shouldCheckPolicyExistence())
16. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
17. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_compte_d_une_societe_qui_n_est_pas_un_cabinet_n_ouvre_jamais_le_panneau_cabinet`

- **Ligne** : 142
- **Sort** : adapter
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : préparation : DataProvider ; aides : `ouvrirUnCabinet()`, `ouvrirUneSociete()`, `proprietaireDe()`, `administrateur()`, `responsable()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($compte)`.
- **Geste** : `app(TenantContext::class)` ; `$this->get(TableauDeBordDuCabinet::getUrl(panel: 'cabinet', tenant: $magasin->societe))` ; `$this->get(TableauDeBordDuCabinet::getUrl(panel: 'cabinet', tenant: $cabinet))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (10) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
4. $this->assertFalse($compte->canAccessPanel(Filament::getPanel('cabinet')))
5. $this->assertSame([], $compte->getTenants(Filament::getPanel('cabinet'))->modelKeys())
6. $this->assertFalse($compte->canAccessTenant($cabinet))
7. ->assertForbidden()
8. ->assertForbidden()
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_adresse_de_l_espace_societe_de_son_cabinet_mene_au_tableau_de_bord_du_cabinet`

- **Ligne** : 168
- **Sort** : adapter
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : préparation : DataProvider ; aides : `ouvrirUnCabinet()`, `proprietaireDuCabinet()`, `collaborateur()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($compte)`.
- **Geste** : `$this->get(TableauDeBord::getUrl(panel: 'societe', tenant: $cabinet))` ; `$this->get(MagasinResource::getUrl('index', panel: 'societe', tenant: $cabinet))` ; `$this->get(route('filament.societe.tenant'))` ; `$this->get($accueil)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (8) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. ->assertRedirect($accueil)
4. ->assertRedirect($accueil)
5. ->assertRedirect($accueil)
6. ->assertOk()
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_espace_societe_d_une_autre_societe_reste_refuse_a_un_compte_de_cabinet_sans_rien_reveler`

- **Ligne** : 188
- **Sort** : adapter
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : préparation : DataProvider ; aides : `ouvrirUnCabinet()`, `ouvrirUneSociete()`, `lierLeCabinet()`, `proprietaireDuCabinet()`, `collaborateur()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($compte)`.
- **Geste** : `$this->lierLeCabinet($cabinet, $magasin)` ; `$this->get(TableauDeBord::getUrl(panel: 'societe', tenant: $magasin->societe))` ; `$this->get('/societe/'.Str::uuid())`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (7) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
4. ->assertForbidden()
5. ->assertForbidden()
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_proprietaire_d_une_autre_societe_ne_trouve_pas_l_espace_societe_sous_le_uuid_d_un_cabinet`

- **Ligne** : 204
- **Sort** : adapter
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : aides : `ouvrirUnCabinet()`, `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($this->proprietaireDe($magasin))`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
4. $reponse->assertNotFound()
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_collaborateur_voit_les_pages_du_cabinet_sans_les_actions_du_proprietaire`

- **Ligne** : 230
- **Sort** : adapter
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : aides : `ouvrirUnCabinet()`, `ouvrirUneSociete()`, `lierLeCabinet()`, `collaborateur()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->lierLeCabinet($cabinet, $magasin)` ; `$this->get(InvitationsEtDemandes::getUrl(panel: 'cabinet', tenant: $cabinet))` ; `Livewire::test(ListClientsDuCabinet::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (14) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
4. $this->assertSame(! in_array($page, [InvitationsEtDemandes::class, TelechargerLesDocumentsDuCabinet::class], true), $this->ouvre($page, $collaborateur, $cabinet), $page)
5. ->assertForbidden()
6. ->assertCanSeeTableRecords([$lien])
7. ->assertTableActionHidden('confier', $lien)
8. ->assertTableActionHidden('mettreFin', $lien)
9. $this->assertFalse($collaborateur->can('creerUnCollaborateur', User::class))
10. $this->assertSame(0, CollaborateurResource::getEloquentQuery()->count())
11. $this->assertFalse($collaborateur->can('modifierLesParametres', $cabinet))
12. $this->assertFalse($collaborateur->can('verifierLOrdre', $cabinet->cabinet()->sole()))
13. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
14. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_chaque_ressource_et_page_du_panneau_app_a_une_reponse_attendue_pour_un_compte_de_cabinet`

- **Ligne** : 261
- **Sort** : retirer
- **Module** : 13
- **Clé** : —
- **Données de départ** : aides : `ouvrirUnCabinet()`, `ouvrirUneSociete()`, `lierLeCabinet()`, `collaborateur()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->lierLeCabinet($cabinet, $magasin, PermissionRegistry::duCabinet(TypeDActivite::Commerce))`.
- **Raison du retrait** : le test vérifie qu'un compte d'un cabinet lié, ou l'expert-comptable déclaré, ouvre le panneau d'un établissement de son client : c'est désormais interdit (`cabinets.md`, « Le cabinet hors des établissements de son client (décision du 07/12/2026) »).
- **Ce que les assertions deviennent** : le même compte qui tape l'adresse du panneau d'un établissement de son client reçoit `page.introuvable` (« Page introuvable. », HTTP 404) ; ce qu'il lisait se lit dans le dossier du client, espace du cabinet (« Ventes et achats »), au module 14.
- **Assertions** (12) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
4. $this->assertEqualsCanonicalizing(array_keys($attendu), array_values($panneau->getResources()))
5. $this->assertEqualsCanonicalizing(array_keys($pagesAttendues), $pages)
6. $this->assertSame($reponse, ['consulter' => $ressource::canViewAny(), 'creer' => $ressource::canCreate()], $ressource)
7. $this->assertSame($reponse, $page::canAccess(), $page)
8. $this->assertNotEmpty(ControleDesDroits::GESTES_D_UN_CABINET[$geste])
9. $this->assertFalse($collaborateur->can('create', Service::class))
10. $this->assertFalse($collaborateur->can('viewAny', User::class))
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
