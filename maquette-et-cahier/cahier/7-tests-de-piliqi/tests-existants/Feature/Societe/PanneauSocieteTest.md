# `tests/Feature/Societe/PanneauSocieteTest.php`

- **Sort du fichier** : adapter
- **Module** : 1 (16)
- **Objet** : Société, établissements, équipe, comptes et journal d'audit.
- **Tests** : 16 ; **assertions** (développées dans les aides) : 169 ; sorts : adapter 16

## `test_chaque_ressource_et_page_du_panneau_societe_a_une_policy_complete`

- **Ligne** : 97
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Browser/Coquille/PagesDuModule1Test` · `test_ecran_non_ouvert_de_l_espace_courant`
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()`, `membre()`, `responsable()`, `collaborateurDuCabinetLie()`, `administrateur()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `(new ReflectionMethod($page, 'canAccess'))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (16) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
5. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
6. $this->assertNotEmpty($pages)
7. $this->assertInstanceOf(SocietePolicy::class, Gate::getPolicyFor(Societe::class))
8. $this->assertSame($page, (new ReflectionMethod($page, 'canAccess'))->getDeclaringClass()->getName(), $page)
9. $this->assertSame(['proprietaire' => true, 'administrateur' => ! in_array($page, [...$pagesDesParametres, ...$pagesDuProprietaire, ...$pagesDesCasesDuProprietaire], true), 'administrateur_des_parametres' => ! in_array($page, [...$pagesDuProprietaire, ...$pagesDesCasesDuProprietaire], true), 'responsable' => false, 'vendeur' => false, 'collaborateur_du_cabinet_lie' => false, 'autre_societe' => false, 'sans_connexion' => false,], ['proprietaire' => $this->ouvre($page, $proprietaire, $magasin->societe), 'administrateur' => $this->ouvre($page, $administrateur, $magasin->societe), 'administrateur_des_parametres' => $this->ouvre($page, $administrateurDesParametres, $magasin->societe), 'responsable' => $this->ouvre($page, $responsable, $magasin->societe), 'vendeur' => $this->ouvre($page, $vendeur, $magasin->societe), 'collaborateur_du_cabinet_lie' => $this->ouvre($page, $collaborateur, $magasin->societe), 'autre_societe' => $this->ouvre($page, $proprietaireDUneAutre, $magasin->societe), 'sans_connexion' => $this->ouvre($page, null, $magasin->societe),], $page,)
10. $this->assertFalse($this->ouvre($page, $suspendu, $suspendu->societe), $page)
11. $this->assertTrue(is_subclass_of($ressource, RessourceDuPanneauSociete::class), $ressource)
12. $this->assertFalse($ressource::shouldCheckPolicyExistence(), $ressource)
13. $this->assertNotNull(Gate::getPolicyFor($ressource::getModel()), $ressource)
14. $this->assertFalse(RessourceDuPanneauSociete::shouldCheckPolicyExistence())
15. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
16. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_ni_un_membre_ni_un_compte_de_cabinet_n_ouvrent_l_espace_societe`

- **Ligne** : 190
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/OuvrirUnEspaceTest` · `test_espace_qui_n_est_pas_celui_du_compte`
- **Données de départ** : préparation : DataProvider ; aides : `ouvrirUneSociete()`, `responsable()`, `membre()`, `collaborateurDuCabinetLie()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($visiteur)`.
- **Geste** : `$this->get(TableauDeBord::getUrl(panel: 'societe', tenant: $visiteur->societe))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (12) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet()
5. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
6. $this->assertFalse($visiteur->canAccessPanel(Filament::getPanel('societe')))
7. $this->assertSame([], $visiteur->getTenants(Filament::getPanel('societe'))->modelKeys())
8. ->assertForbidden()
9. $reponse->assertForbidden()
10. $reponse->assertRedirect(TableauDeBordDuCabinet::getUrl(panel: 'cabinet', tenant: $visiteur->societe))
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_administrateur_avec_parametres_ouvre_l_identite`

- **Ligne** : 216
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/OuvrirUnEspaceTest` · `test_ouvre_les_espaces_du_compte`
- **Données de départ** : aides : `ouvrirUneSociete()`, `administrateur()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($administrateur)`.
- **Geste** : `$this->get(IdentiteSociete::getUrl(panel: 'societe', tenant: $magasin->societe))` ; `$this->get(ParametresFiscauxSociete::getUrl(panel: 'societe', tenant: $magasin->societe))` ; `app(TenantContext::class)` ; `app(ModifierIdentiteSocieteAction::class)` ; `->handle($administrateur, $magasin->societe, ['capital_social' => '5000'])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertOk()
3. ->assertOk()
4. $this->assertSame('5000.00', (string) $magasin->societe->fresh()->capital_social)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_administrateur_sans_parametres_n_ouvre_ni_l_identite_ni_la_fiscalite`

- **Ligne** : 235
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/OuvrirUnEspaceTest` · `test_ouvre_les_espaces_du_compte`
- **Données de départ** : aides : `ouvrirUneSociete()`, `administrateur()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($administrateur)`.
- **Geste** : `$this->get(TableauDeBord::getUrl(panel: 'societe', tenant: $magasin->societe))` ; `$this->get(IdentiteSociete::getUrl(panel: 'societe', tenant: $magasin->societe))` ; `$this->get(ParametresFiscauxSociete::getUrl(panel: 'societe', tenant: $magasin->societe))` ; `app(TenantContext::class)` ; `app(ModifierIdentiteSocieteAction::class)` ; `->handle($administrateur, $magasin->societe, ['capital_social' => '5000'])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertOk()
3. ->assertForbidden()
4. ->assertForbidden()
5. $this->assertThrows(fn () => app(ModifierIdentiteSocieteAction::class)->handle($administrateur, $magasin->societe, ['capital_social' => '5000']), LogicException::class, ModifierIdentiteSocieteAction::MESSAGE_SANS_AUTORISATION)
6. $this->assertSame($capital, $magasin->societe->fresh()->capital_social)
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_options_des_formulaires_et_filtres_se_limitent_a_la_societe_et_a_la_portee`

- **Ligne** : 262
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Browser/Coquille/TableauDeBordDeLaSocieteTest` · `test_membres_et_etablissements_limites_a_la_portee`
- **Données de départ** : aides : `ouvrirUneSociete()`, `membre()`, `ouvrirUnAutreMagasin()`, `administrateur()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(PorteeDesDroits::class)` ; `Livewire::test(ListMembres::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (12) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
3. $this->assertEqualsCanonicalizing([$magasin->id, $horsPortee->id], array_keys(MembreResource::magasinsDeLaPortee()))
4. $this->assertSame([$magasin->id], array_keys(MembreResource::magasinsDeLaPortee()))
5. $this->assertSame([$vendeur->id], array_map(intval(...), $candidats))
6. $this->assertSame([], app(PorteeDesDroits::class)->candidatsResponsables($administrateur, $horsPortee)->pluck('users.id')->all())
7. $this->assertNotContains($vendeurDAilleurs->id, MembreResource::getEloquentQuery()->pluck('users.id')->all())
8. $this->assertNotContains($vendeurHorsPortee->id, MembreResource::getEloquentQuery()->pluck('users.id')->all())
9. $this->assertSame(RoleMagasin::Vendeur, Affectation::query()->where('user_id', $vendeurHorsPortee->id)->sole()->role)
10. $this->assertSame(RoleMagasin::Vendeur, Affectation::query()->where('user_id', $vendeurDAilleurs->id)->sole()->role)
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_societe_suspendue_garde_son_espace_consultable_mais_ne_cree_rien`

- **Ligne** : 295
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Browser/Coquille/PagesDuModule1Test` · `test_ecran_non_ouvert_de_l_espace_courant`
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($proprietaire)`.
- **Geste** : `$this->get(TableauDeBord::getUrl(panel: 'societe', tenant: $societe))` ; `$this->get(IdentiteSociete::getUrl(panel: 'societe', tenant: $societe))` ; `$this->get(MembreResource::getUrl('index', panel: 'societe', tenant: $societe))` ; `app(TenantContext::class)` ; `app(CreerEtablissementAction::class)` ; `->handle($proprietaire, $societe, ['nom' => 'Lyon 2', 'nic' => MagasinFactory::nicLibre($societe)])` ; `app(ModifierIdentiteSocieteAction::class)` ; `->handle($proprietaire, $societe, ['capital_social' => '5000'])` ….
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertOk()
3. ->assertOk()
4. ->assertOk()
5. $this->assertThrows(fn () => app(CreerEtablissementAction::class)->handle($proprietaire, $societe, ['nom' => 'Lyon 2', 'nic' => MagasinFactory::nicLibre($societe)]), LogicException::class, CreerEtablissementAction::MESSAGE_SANS_AUTORISATION)
6. $this->assertThrows(fn () => app(ModifierIdentiteSocieteAction::class)->handle($proprietaire, $societe, ['capital_social' => '5000']), LogicException::class, ModifierIdentiteSocieteAction::MESSAGE_SANS_AUTORISATION)
7. $this->assertSame($magasins, Magasin::query()->where('societe_id', $societe->id)->count())
8. $this->assertTrue($compte->exists)
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_societe_revoquee_ne_gere_plus_son_equipe`

- **Ligne** : 323
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Browser/Coquille/PagesDuModule1Test` · `test_ecran_non_ouvert_de_l_espace_courant`
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()`, `responsable()`, `membre()`, `administrateurPretAReprendre()`, `ouvrirUnCabinet()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ChangerStatutCompteAction::class)` ; `app(TenantContext::class)` ; `app(CreerMembreAction::class)` ; `->handle($proprietaire, $magasin, ['name' => 'Paul'], RoleMagasin::Vendeur)` ; `->handle($responsable, $magasin, ['name' => 'Jean'], RoleMagasin::Vendeur)` ; `app(ModifierMembreAction::class)` ; `->handle($proprietaire, $vendeur, RoleMagasin::Responsable)` ; `app(ChangerLeRoleDeSocieteAction::class)` ….
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (15) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. $this->assertThrows($geste, AuthorizationException::class)
5. $this->assertSame($avant, User::query()->where('societe_id', $societe->id)->orderBy('id')->get(['id', 'role_societe', 'statut'])->toArray())
6. $this->assertSame($affectations, Affectation::query()->where('societe_id', $societe->id)->count())
7. $this->assertSame(0, LienCabinet::query()->withoutGlobalScopes()->where('societe_id', $societe->id)->count())
8. ->assertActionHidden('creerUnCompte')
9. ->assertCanSeeTableRecords([$vendeur])
10. ->assertActionHidden('creerUnMembre')
11. ->assertActionHidden('creerUnAdministrateur')
12. ->assertActionHidden('transmettreLaPropriete')
13. Mail::assertNothingOutgoing()
14. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
15. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_tableau_de_bord_d_un_administrateur_d_une_selection_ne_montre_que_ses_magasins`

- **Ligne** : 374
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Browser/Coquille/TableauDeBordDeLaSocieteTest` · `test_membres_et_etablissements_limites_a_la_portee`
- **Données de départ** : aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `administrateur()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($administrateur)` ; `$this->actingAs($this->proprietaireDe($magasin))`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A10 : le texte vérifié devient le message du catalogue de la maquette, celui de l'entrée du cahier (`messages-fr.json`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertOk()
3. ->assertSeeText('Lyon Centre')
4. ->assertDontSeeText('Villeurbanne Gratte-Ciel')
5. ->assertOk()
6. ->assertSeeText('Lyon Centre')
7. ->assertSeeText('Villeurbanne Gratte-Ciel')
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_tableau_de_bord_de_la_societe_dit_bonjour_avec_le_role`

- **Ligne** : 399
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Browser/Coquille/TableauDeBordDeLaSocieteTest` · `test_membres_et_etablissements_limites_a_la_portee`
- **Données de départ** : fabriques : `User` ; aides : `ouvrirUneSociete()`, `administrateur()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($this->proprietaireDe($magasin))` ; `$this->actingAs($autorise)` ; `$this->actingAs($nonAutorise)`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A10 : le texte vérifié devient le message du catalogue de la maquette, celui de l'entrée du cahier (`messages-fr.json`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertSeeTextInOrder(['Bonjour Jeanne Dupont', 'Propriétaire de Ma Boutique SAS', 'Vos magasins'])
3. ->assertDontSeeText('Nommer un responsable')
4. ->assertSeeTextInOrder(['Bonjour '.$autorise->name, 'Administrateur', 'Nommer un responsable : Comptes'])
5. ->assertSee(htmlspecialchars(MembreResource::getUrl('index', panel: 'societe', tenant: $magasin->societe)), escape: false)
6. ->assertSeeTextInOrder(['Bonjour '.$nonAutorise->name, 'Administrateur'])
7. ->assertDontSeeText('Nommer un responsable')
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_tableau_de_bord_coche_chaque_premiere_etape_faite`

- **Ligne** : 433
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Browser/Coquille/TableauDeBordDeLaSocieteTest` · `test_membres_et_etablissements_limites_a_la_portee`
- **Données de départ** : aides : `inscrireUneSociete()`, `creerLeMagasinDuSiege()` ; horloge : `$this->travelTo(self::aParis('2026-11-03 10:00:00'))` ; `$this->travelTo(self::aParis('2026-12-02 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerAdministrateurAction::class)` ; `->handle($proprietaire, $societe, ['name' => 'Alice Martin'], null, PermissionRegistry::modeleDeLAdministrateur(TypeDActivite::Commerce), [])` ; `Livewire::test(TableauDeBord::class)` ; `$this->creerLeMagasinDuSiege($societe)` ; `$this->get(TableauDeBord::getUrl(panel: 'societe', tenant: $societe))` ; `$this->saisirLeCodeDuCourrier($societe->fresh())` ; `$this->reglerLeSiteDeDemonstration()` ; `app(TenantContext::class)` ….
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
  - A9 : la part du site de démonstration sort de l'assertion (`demonstration.md`).
  - A10 : le texte vérifié devient le message du catalogue de la maquette, celui de l'entrée du cahier (`messages-fr.json`).
- **Assertions** (16) :

~~~~~
1. $this->assertSame([TableauDeBord::ETAPE_CODE_DU_COURRIER => [false, VerificationSociete::getUrl(panel: 'societe', tenant: $societe)], TableauDeBord::ETAPE_REGIME_DE_TVA => [false, ParametresFiscauxSociete::getUrl(panel: 'societe', tenant: $societe)], TableauDeBord::ETAPE_PREMIER_MAGASIN => [false, MagasinResource::getUrl('create', panel: 'societe', tenant: $societe)], TableauDeBord::ETAPE_EQUIPE => [true, MembreResource::getUrl('index', panel: 'societe', tenant: $societe)], CarteDeLaDemonstration::ETAPE => [false, TableauDeBord::getUrl(panel: 'societe', tenant: $societe).'#ma-demonstration'],], $etapes($proprietaire))
2. $this->assertSame([], $etapes($administrateur))
3. $this->assertSame([[false, VerificationSociete::getUrl(panel: 'societe', tenant: $societe)], [true, MagasinResource::getUrl('create', panel: 'societe', tenant: $societe)]], array_values(array_intersect_key($etapes($proprietaire), array_flip([TableauDeBord::ETAPE_CODE_DU_COURRIER, TableauDeBord::ETAPE_AJOUTER_UN_MAGASIN]))),)
4. ->assertSeeText('Vos premières étapes')
5. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
6. $this->assertSame([TableauDeBord::ETAPE_CODE_DU_COURRIER => true, TableauDeBord::ETAPE_REGIME_DE_TVA => false, TableauDeBord::ETAPE_AJOUTER_UN_MAGASIN => true, TableauDeBord::ETAPE_EQUIPE => true, CarteDeLaDemonstration::ETAPE => false], array_map(fn (array $etape): bool => $etape[0], $etapes($proprietaire)))
7. $this->assertSame([TableauDeBord::ETAPE_CODE_DU_COURRIER => true, TableauDeBord::ETAPE_REGIME_DE_TVA => false, TableauDeBord::ETAPE_AJOUTER_UN_MAGASIN => true, TableauDeBord::ETAPE_EQUIPE => true, CarteDeLaDemonstration::ETAPE => true], array_map(fn (array $etape): bool => $etape[0], $etapes($proprietaire)))
8. $this->assertSame([TableauDeBord::ETAPE_CODE_DU_COURRIER => true, TableauDeBord::ETAPE_REGIME_DE_TVA => true, TextesDuCreditDeTva::TITRE_DE_L_ETAPE => false, TableauDeBord::ETAPE_AJOUTER_UN_MAGASIN => true, TableauDeBord::ETAPE_EQUIPE => true, CarteDeLaDemonstration::ETAPE => true], array_map(fn (array $etape): bool => $etape[0], $etapes($proprietaire)))
9. ->assertOk()
10. ->assertSeeText('Vos premières étapes')
11. $this->assertSame([TableauDeBord::ETAPE_CODE_DU_COURRIER => true, TableauDeBord::ETAPE_REGIME_DE_TVA => true, TextesDuCreditDeTva::TITRE_DE_L_ETAPE => true, TableauDeBord::ETAPE_AJOUTER_UN_MAGASIN => true, TableauDeBord::ETAPE_EQUIPE => true, CarteDeLaDemonstration::ETAPE => true], array_map(fn (array $etape): bool => $etape[0], $etapes($proprietaire)))
12. ->assertOk()
13. ->assertDontSeeText('Vos premières étapes')
14. ->assertSeeText($magasin->nom)
15. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
16. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_etape_des_magasins_dit_creer_votre_premier_magasin_puis_ajouter_un_magasin`

- **Ligne** : 490
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Browser/Coquille/TableauDeBordDeLaSocieteTest` · `test_membres_et_etablissements_limites_a_la_portee`
- **Données de départ** : aides : `inscrireUneSociete()`, `creerLeMagasinDuSiege()`, `ouvrirUnAutreMagasin()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($proprietaire)`.
- **Geste** : `Livewire::test(TableauDeBord::class)` ; `$this->creerLeMagasinDuSiege($societe)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A10 : le texte vérifié devient le message du catalogue de la maquette, celui de l'entrée du cahier (`messages-fr.json`).
- **Assertions** (7) :

~~~~~
1. $this->assertSame(['titre' => TableauDeBord::ETAPE_PREMIER_MAGASIN, 'faite' => false, 'etat' => 'Choisissez son établissement dans la liste de ceux de votre SIREN.', 'url' => $creation], $etapeDesMagasins())
2. $this->assertSame(['titre' => TableauDeBord::ETAPE_AJOUTER_UN_MAGASIN, 'faite' => true, 'etat' => '1 magasin', 'url' => $creation], $etapeDesMagasins())
3. ->assertSeeTextInOrder(['Vos premières étapes', 'Ajouter un magasin', '1 magasin'])
4. ->assertDontSeeText(TableauDeBord::ETAPE_PREMIER_MAGASIN)
5. $this->assertSame(['titre' => TableauDeBord::ETAPE_AJOUTER_UN_MAGASIN, 'faite' => true, 'etat' => '3 magasins', 'url' => $creation], $etapeDesMagasins())
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_declaration_seule_ne_coche_pas_l_etape_de_l_equipe`

- **Ligne** : 519
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/OuvrirUnEspaceTest` · `test_ouvre_les_espaces_du_compte`
- **Entrée à créer** : `tests/Feature/Societe/PanneauSocieteTest` · `test_une_declaration_seule_ne_coche_pas_l_etape_de_l_equipe` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->declarerSonExpertComptable($magasin)` ; `Livewire::test(TableauDeBord::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertFalse($etapeDeLEquipe()['faite'])
3. $this->assertSame([true, '1 compte en plus du vôtre'], [$etapeDeLEquipe()['faite'], $etapeDeLEquipe()['etat']])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_societe_validee_par_l_invitation_de_son_cabinet_ne_voit_pas_l_etape_du_courrier`

- **Ligne** : 545
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/OuvrirUnEspaceTest` · `test_ouvre_les_espaces_du_compte`
- **Données de départ** : aides : `ouvrirUnCabinet()`, `inscrireUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-11-03 10:00:00'))` ; comptes : `$this->actingAs($proprietaire)` ; `$this->actingAs($sonProprietaire)`.
- **Geste** : `$this->accepterLInvitation($this->inviterUneEntreprise($this->ouvrirUnCabinet(), SocieteFactory::sirenFictif(), 'dirigeant@entreprise.test'))` ; `$this->inviterUneEntreprise($this->ouvrirUnCabinet(), SocieteFactory::sirenFictif(), 'dirigeant@entreprise.test')` ; `Livewire::test(TableauDeBord::class)` ; `$this->get(VerificationSociete::getUrl(panel: 'societe', tenant: $invitee))` ; `$this->saisirLeCodeDuCourrier($inscrite->fresh())`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A9 : la part du site de démonstration sort de l'assertion (`demonstration.md`).
  - A10 : le texte vérifié devient le message du catalogue de la maquette, celui de l'entrée du cahier (`messages-fr.json`).
- **Assertions** (19) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertSame([TableauDeBord::ETAPE_REGIME_DE_TVA, TableauDeBord::ETAPE_PREMIER_MAGASIN, TableauDeBord::ETAPE_EQUIPE, CarteDeLaDemonstration::ETAPE], array_column($page->instance()->etapes(), 'titre'))
4. ->assertOk()
5. ->assertSeeText(['Vos premières étapes', TableauDeBord::ETAPE_PREMIER_MAGASIN, TableauDeBord::ETAPE_EQUIPE, $phrase])
6. ->assertDontSeeText($absents)
7. ->assertDontSee(route('code.afficher'))
8. ->assertOk()
9. ->assertSeeText($phrase)
10. ->assertDontSeeText(['courrier', 'code'])
11. ->assertDontSee(route('code.afficher'))
12. $this->assertSame([TableauDeBord::ETAPE_CODE_DU_COURRIER, TableauDeBord::ETAPE_REGIME_DE_TVA, TableauDeBord::ETAPE_PREMIER_MAGASIN, TableauDeBord::ETAPE_EQUIPE, CarteDeLaDemonstration::ETAPE], array_column(Livewire::test(TableauDeBord::class)->instance()->etapes(), 'titre'))
13. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
14. $this->assertSame([TableauDeBord::ETAPE_CODE_DU_COURRIER, TableauDeBord::ETAPE_REGIME_DE_TVA, TableauDeBord::ETAPE_PREMIER_MAGASIN, TableauDeBord::ETAPE_EQUIPE, CarteDeLaDemonstration::ETAPE], array_column(Livewire::test(TableauDeBord::class)->instance()->etapes(), 'titre'))
15. ->assertOk()
16. ->assertSeeText('Votre société est validée depuis le 03/11/2026.')
17. ->assertDontSeeText('par l\'invitation de votre cabinet')
18. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
19. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_premieres_etapes_ne_montrent_a_un_administrateur_aucun_nombre_hors_de_sa_portee`

- **Ligne** : 588
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Browser/Coquille/TableauDeBordDeLaSocieteTest` · `test_membres_et_etablissements_limites_a_la_portee`
- **Données de départ** : aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `membre()`, `administrateur()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($administrateur)` ; `$this->actingAs($this->proprietaireDe($lyon))`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A10 : le texte vérifié devient le message du catalogue de la maquette, celui de l'entrée du cahier (`messages-fr.json`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertOk()
3. ->assertSeeText('Lyon Centre')
4. ->assertDontSeeText(['Vos premières étapes', 'Paris Bastille', '2 magasins', 'en plus du vôtre'])
5. ->assertOk()
6. ->assertSeeText(['Vos premières étapes', '2 magasins', '3 comptes en plus du vôtre'])
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_ressources_du_panneau_magasin_gardent_le_controle_d_existence_des_policies`

- **Ligne** : 614
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/OuvrirUnEspaceTest` · `test_etablissement_non_ouvrable_introuvable`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertNotEmpty($ressources)
2. $this->assertFalse(is_subclass_of($ressource, RessourceDuPanneauSociete::class), $ressource)
3. $this->assertTrue($ressource::shouldCheckPolicyExistence(), $ressource)
4. $this->assertTrue(Resource::shouldCheckPolicyExistence())
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_options_du_panneau_magasin_ne_sont_pas_touchees_par_les_gardes_du_panneau_societe`

- **Ligne** : 636
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Browser/Coquille/TableauDeBordDeLaSocieteTest` · `test_membres_et_etablissements_limites_a_la_portee`
- **Données de départ** : aides : `ouvrirUneSociete()`, `magasinEtSesComptes()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `->set($magasin)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (11) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
3. $this->assertSame([], Select::make('operateur')->model(EnregistrementFiscal::class)->relationship('operateur', 'name')->getExtraAttributes())
4. $this->assertSame([], CheckboxList::make('vendeurs')->model($this->magasinEtSesComptes($magasin))->relationship('comptes', 'name')->getExtraAttributes())
5. $this->assertSame([], Select::make('magasin')->model($magasin->societe)->relationship('magasins', 'nom')->getExtraAttributes())
6. $this->assertSame([], Select::make('membre')->model($magasin->societe)->relationship('membres', 'name')->getExtraAttributes())
7. $this->assertThrows(fn () => Select::make('operateur')->model(EnregistrementFiscal::class)->relationship('operateur', 'name')->getExtraAttributes(), LogicException::class, 'Le champ « operateur » de l\'espace société propose des magasins ou des comptes sans passer par une relation de la société.',)
8. $this->assertThrows(fn () => CheckboxList::make('vendeurs')->model($this->magasinEtSesComptes($magasin))->relationship('comptes', 'name')->getExtraAttributes(), LogicException::class,)
9. $this->assertThrows(fn () => Select::make('magasin')->model($autreSociete)->relationship('magasins', 'nom')->getExtraAttributes(), LogicException::class,)
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
