# `tests/Feature/Societe/RenouvellementDAccesTest.php`

- **Sort du fichier** : adapter
- **Module** : 1 (19)
- **Objet** : Société, établissements, équipe, comptes et journal d'audit.
- **Tests** : 19 ; **assertions** (développées dans les aides) : 163 ; sorts : adapter 19

## `test_le_responsable_redonne_l_acces_d_un_vendeur_de_son_magasin`

- **Ligne** : 58
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/RedonnerLAccesTest` · `test_qui_redonne_l_acces_a_qui`
- **Données de départ** : aides : `ouvrirUneSociete()`, `responsable()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(ListEquipeDuMagasin::class)` ; `->callTableAction('redonner_l_acces', $saLigne, ['mode' => 'absent'])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertHasNoTableActionErrors()
3. ->assertNotified("Accès redonné. Son identifiant, qui est de nouveau son mot de passe : {$vendeur->identifiantDeConnexion()}. Remettez-le-lui en main propre.")
4. $this->assertTrue(Hash::check((string) $vendeur->identifiantDeConnexion(), $vendeur->password))
5. $this->assertSame([true, ModeDAccesRedonne::Absence, (int) $responsable->id], [$vendeur->mot_de_passe_est_l_identifiant, $vendeur->acces_redonne_mode, (int) $vendeur->acces_redonne_par])
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_responsable_ne_redonne_l_acces_ni_d_un_autre_responsable_ni_d_un_compte_d_un_autre_magasin`

- **Ligne** : 76
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/RedonnerLAccesTest` · `test_qui_redonne_l_acces_a_qui`
- **Données de départ** : aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `responsable()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(RedonnerLAccesAction::class)` ; `->handle($responsable, $cible, false)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertFalse($responsable->can('redonnerLAcces', $cible), $cible->name)
3. $this->assertThrows(fn () => app(RedonnerLAccesAction::class)->handle($responsable, $cible, false), AuthorizationException::class)
4. $this->assertNull($cible->refresh()->acces_redonne_le)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_administrateur_autorise_a_nommer_les_responsables_redonne_l_acces_d_un_responsable_de_sa_portee`

- **Ligne** : 91
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/RedonnerLAccesTest` · `test_qui_redonne_l_acces_a_qui`
- **Données de départ** : aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `administrateur()`, `responsable()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `NOUVEAU_MOT_DE_PASSE`.
- **Geste** : `app(RedonnerLAccesAction::class)` ; `->handle($administrateur, $responsable, true, self::NOUVEAU_MOT_DE_PASSE, (string) Str::uuid())` ; `->handle($administrateur, $responsableHorsPortee, false)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertTrue(app(RedonnerLAccesAction::class)->handle($administrateur, $responsable, true, self::NOUVEAU_MOT_DE_PASSE, (string) Str::uuid()))
3. $this->assertTrue(Hash::check(self::NOUVEAU_MOT_DE_PASSE, $responsable->refresh()->password))
4. $this->assertThrows(fn () => app(RedonnerLAccesAction::class)->handle($administrateur, $responsableHorsPortee, false), AuthorizationException::class)
5. $this->assertNull($responsableHorsPortee->refresh()->acces_redonne_le)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_administrateur_autorise_par_le_proprietaire_redonne_l_acces_d_un_vendeur_de_sa_portee_et_ne_fait_rien_d_autre_sur_ce_compte`

- **Ligne** : 112
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/RedonnerLAccesTest` · `test_qui_redonne_l_acces_a_qui`
- **Données de départ** : aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `administrateur()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(RedonnerLAccesAction::class)` ; `->handle($administrateur, $vendeur, false)` ; `app(ModifierMembreAction::class)` ; `->handle($administrateur, $vendeur, RoleMagasin::Observateur)` ; `app(ChangerStatutCompteAction::class)` ; `->handle($administrateur, $vendeurHorsPortee, false)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (11) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertTrue(app(RedonnerLAccesAction::class)->handle($administrateur, $vendeur, false))
3. $this->assertTrue($vendeur->refresh()->mot_de_passe_est_l_identifiant)
4. $this->assertFalse($administrateur->can($geste, $vendeur), $geste)
5. $this->assertThrows(fn () => app(ModifierMembreAction::class)->handle($administrateur, $vendeur, RoleMagasin::Observateur), AuthorizationException::class)
6. $this->assertThrows(fn () => app(ChangerStatutCompteAction::class)->suspendre($administrateur, $vendeur), AuthorizationException::class)
7. $this->assertThrows(fn () => app(ChangerStatutCompteAction::class)->retirer($administrateur, $vendeur), AuthorizationException::class)
8. $this->assertSame([RoleMagasin::Vendeur, true], [Affectation::query()->where('user_id', $vendeur->id)->sole()->role, $vendeur->refresh()->estActif()])
9. $this->assertThrows(fn () => app(RedonnerLAccesAction::class)->handle($administrateur, $vendeurHorsPortee, false), AuthorizationException::class)
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_administrateur_qui_n_a_que_redonner_l_acces_voit_les_vendeurs_de_sa_portee_et_rien_d_autre`

- **Ligne** : 140
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/RedonnerLAccesTest` · `test_qui_redonne_l_acces_a_qui`
- **Données de départ** : aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `administrateur()`, `membre()`, `responsable()`, `collaborateurDuCabinetLie()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(ListMembres::class)` ; `Livewire::test(FicheDuMembre::class, ['record' => $vendeur->getRouteKey()])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (16) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. ->assertCanSeeTableRecords([$vendeur, $observateur])
5. ->assertCanNotSeeTableRecords($invisibles)
6. ->assertTableColumnHidden('identifiant')
7. ->assertTableColumnHidden('signaux')
8. ->assertActionHidden('creerUnMembre')
9. ->assertActionHidden('nommerUnResponsable')
10. ->assertActionHidden('creerUnAdministrateur')
11. $fiche->assertActionVisible('redonnerLAcces')
12. ->assertActionVisible('afficherLIdentifiant')
13. ->assertDontSee((string) $vendeur->identifiantDeConnexion())
14. $fiche->assertActionHidden($geste)
15. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
16. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_il_ne_cree_aucun_compte_meme_par_une_action_livewire_forgee`

- **Ligne** : 177
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/RedonnerLAccesTest` · `test_qui_redonne_l_acces_a_qui`
- **Données de départ** : aides : `ouvrirUneSociete()`, `administrateur()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(ListMembres::class)` ; `Livewire::test(FicheDuMembre::class, ['record' => $vendeur->getRouteKey()])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame($comptes, User::query()->count())
3. $this->assertFalse(User::query()->where('name', 'Intrus')->exists())
4. $this->assertTrue($vendeur->refresh()->estActif())
5. $this->assertSame([PermissionRegistry::FACTURE_VIEW], $vendeur->autorisationsDans($magasin))
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_administrateur_ne_voit_l_identifiant_que_par_une_action_tracee_et_le_proprietaire_en_est_prevenu`

- **Ligne** : 204
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/RedonnerLAccesTest` · `test_absent_le_mot_de_passe_redevient_l_identifiant`
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()`, `administrateur()`, `compteAuMotDePasseIdentifiant()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(FicheDuMembre::class, ['record' => $vendeur->getRouteKey()])` ; `->callAction('afficherLIdentifiant')` ; `Livewire::test(FicheDuMembre::class, ['record' => $prudent->getRouteKey()])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (11) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertDontSee($identifiant)
3. ->assertNotified("Identifiant de {$vendeur->name} : {$identifiant}")
4. $this->assertCount(1, $entrees)
5. $this->assertSame((int) $vendeur->id, (int) $entrees[0]->nouvelles_valeurs['compte']['id'])
6. $this->assertStringNotContainsString($identifiant, json_encode($entrees[0]->toArray(), JSON_THROW_ON_ERROR))
7. Notification::assertSentTo($proprietaire, AvisDeLEquipe::class, fn (AvisDeLEquipe $avis): bool => $avis->titre === 'Identifiant affiché à un administrateur' && $avis->via($proprietaire) === ['database', 'mail'] && ! str_contains($avis->texte, $identifiant))
8. Notification::assertSentToTimes($proprietaire, AvisDeLEquipe::class, 1)
9. $this->assertCount(2, $this->entreesDAudit($magasin->societe, ActionAuditee::IdentifiantConsulte))
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_fenetre_du_compte_cree_ne_montre_que_le_compte_que_la_page_vient_de_creer`

- **Ligne** : 239
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/RedonnerLAccesTest` · `test_qui_redonne_l_acces_a_qui`
- **Données de départ** : aides : `ouvrirUneSociete()`, `administrateur()`, `compteAuMotDePasseIdentifiant()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(ListMembres::class)` ; `->call('mountAction', 'compteCree', ['compte' => $compte->id])` ; `->set('compteCreeId', $vendeur->id)` ; `->mountAction('nommerUnResponsable')` ; `->callMountedAction()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A10 : le texte vérifié devient le message du catalogue de la maquette, celui de l'entrée du cahier (`messages-fr.json`).
- **Assertions** (14) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertActionNotMounted('compteCree')
3. ->assertDontSee($identifiantDuVendeur)
4. ->assertDontSee($identifiantDuResponsable)
5. $this->assertThrows(fn () => Livewire::test(ListMembres::class)->set('compteCreeId', $vendeur->id), CannotUpdateLockedPropertyException::class)
6. $this->assertCount(0, $this->entreesDAudit($magasin->societe, ActionAuditee::IdentifiantConsulte))
7. Notification::assertNothingSent()
8. ->assertHasNoActionErrors()
9. ->assertActionMounted('compteCree')
10. $page->assertSee("Identifiant : {$chef->identifiantDeConnexion()}")
11. ->assertSee('poste reconnu du magasin, où la personne choisira son propre mot de passe à sa première connexion')
12. ->assertDontSee($identifiantDuVendeur)
13. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
14. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_administrateur_sans_autorisation_ne_redonne_aucun_acces`

- **Ligne** : 272
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/RedonnerLAccesTest` · `test_qui_redonne_l_acces_a_qui`
- **Données de départ** : aides : `ouvrirUneSociete()`, `administrateur()`, `membre()`, `responsable()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(RedonnerLAccesAction::class)` ; `->handle($administrateur, $cible, false)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertFalse($administrateur->can('redonnerLAcces', $cible), $cible->name)
3. $this->assertThrows(fn () => app(RedonnerLAccesAction::class)->handle($administrateur, $cible, false), AuthorizationException::class)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_seul_le_proprietaire_redonne_l_acces_d_un_administrateur`

- **Ligne** : 283
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/RedonnerLAccesTest` · `test_acces_du_proprietaire_ne_se_redonne_pas_ici`
- **Données de départ** : aides : `ouvrirUneSociete()`, `administrateur()`, `responsable()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(RedonnerLAccesAction::class)` ; `->handle($auteur, $cible, false)` ; `->handle($this->proprietaireDe($magasin), $cible, false)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => app(RedonnerLAccesAction::class)->handle($auteur, $cible, false), AuthorizationException::class)
3. $this->assertTrue(app(RedonnerLAccesAction::class)->handle($this->proprietaireDe($magasin), $cible, false))
4. $this->assertTrue($cible->refresh()->mot_de_passe_est_l_identifiant)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_personne_ne_redonne_l_acces_du_proprietaire`

- **Ligne** : 297
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/RedonnerLAccesTest` · `test_acces_du_proprietaire_ne_se_redonne_pas_ici`
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()`, `administrateur()`, `responsable()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `NOUVEAU_MOT_DE_PASSE`.
- **Geste** : `app(RedonnerLAccesAction::class)` ; `->handle($auteur, $proprietaire, true, self::NOUVEAU_MOT_DE_PASSE, (string) Str::uuid())`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertFalse($auteur->can('redonnerLAcces', $proprietaire), $auteur->name)
3. $this->assertThrows(fn () => app(RedonnerLAccesAction::class)->handle($auteur, $proprietaire, true, self::NOUVEAU_MOT_DE_PASSE, (string) Str::uuid()), AuthorizationException::class)
4. $this->assertSame([$motDePasse, null], [$proprietaire->refresh()->password, $proprietaire->acces_redonne_le])
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_en_presence_la_personne_choisit_son_mot_de_passe_et_il_suit_la_regle`

- **Ligne** : 317
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/RedonnerLAccesTest` · `test_mot_de_passe_choisi_en_presence_seulement`
- **Données de départ** : aides : `ouvrirUneSociete()`, `membre()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `NOUVEAU_MOT_DE_PASSE`.
- **Geste** : `app(RedonnerLAccesAction::class)` ; `->handle($this->proprietaireDe($magasin), $vendeur, true, (string) $motDePasse, (string) Str::uuid())` ; `->handle($this->proprietaireDe($magasin), $vendeur, true, self::NOUVEAU_MOT_DE_PASSE, (string) Str::uuid())`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->fail("Le mot de passe « {$motDePasse} » est accepté.")
3. $this->assertContains($message, $refus->errors()['mot_de_passe'], (string) $motDePasse)
4. $this->assertNull($vendeur->refresh()->acces_redonne_le)
5. $this->assertTrue(Hash::check(self::NOUVEAU_MOT_DE_PASSE, $vendeur->password))
6. $this->assertSame([false, ModeDAccesRedonne::Presence], [$vendeur->mot_de_passe_est_l_identifiant, $vendeur->acces_redonne_mode])
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_acces_redonne_en_presence_repete_ne_s_inscrit_qu_une_fois`

- **Ligne** : 352
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/RedonnerLAccesTest` · `test_qui_redonne_l_acces_a_qui`
- **Données de départ** : aides : `ouvrirUneSociete()`, `administrateur()`, `membre()`, `ouvrirUneSessionAilleurs()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `NOUVEAU_MOT_DE_PASSE`.
- **Geste** : `app(RedonnerLAccesAction::class)` ; `->handle($administrateur, $vendeur, true, self::NOUVEAU_MOT_DE_PASSE, $jeton)` ; `->handle($administrateur, $vendeur->refresh(), true, 'un-autre-mot-de-passe', (string) Str::uuid())`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (12) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertTrue(app(RedonnerLAccesAction::class)->handle($administrateur, $vendeur, true, self::NOUVEAU_MOT_DE_PASSE, $jeton))
3. $this->assertFalse(app(RedonnerLAccesAction::class)->handle($administrateur, $vendeur, true, self::NOUVEAU_MOT_DE_PASSE, $jeton))
4. $this->assertCount(1, $this->entreesDAudit($magasin->societe, ActionAuditee::AccesRedonne))
5. Notification::assertSentToTimes($this->proprietaireDe($magasin), AvisDeLEquipe::class, 1)
6. $this->assertTrue(DB::table('sessions')->where('id', $session)->exists())
7. $this->assertTrue(app(RedonnerLAccesAction::class)->handle($administrateur, $vendeur->refresh(), true, 'un-autre-mot-de-passe', (string) Str::uuid()))
8. $this->assertSame(0, DB::table('sessions')->where('user_id', $compte->getKey())->count(), 'Une session de ce compte reste ouverte.') ⟵ TestCase::assertSessionsFermees()
9. $this->assertNotSame('jeton-de-l-autre-appareil', $compte->refresh()->getRememberToken(), 'Le « se souvenir de moi » de ce compte vaut toujours.') ⟵ TestCase::assertSessionsFermees()
10. $this->assertSessionsFermees($vendeur)
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_en_absence_le_mot_de_passe_redevient_l_identifiant`

- **Ligne** : 371
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/RedonnerLAccesTest` · `test_absent_le_mot_de_passe_redevient_l_identifiant`
- **Données de départ** : aides : `ouvrirUneSociete()`, `membre()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(RedonnerLAccesAction::class)` ; `->handle($this->proprietaireDe($magasin), $vendeur, false)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertTrue(app(RedonnerLAccesAction::class)->handle($this->proprietaireDe($magasin), $vendeur, false))
3. $this->assertTrue(Hash::check((string) $vendeur->identifiantDeConnexion(), $vendeur->password))
4. $this->assertFalse(Hash::check(self::MOT_DE_PASSE_CHOISI, $vendeur->password))
5. $this->assertSame([true, ModeDAccesRedonne::Absence, null], [$vendeur->mot_de_passe_est_l_identifiant, $vendeur->acces_redonne_mode, $vendeur->jeton_acces_redonne])
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_en_absence_un_mot_de_passe_deja_egal_a_l_identifiant_est_refuse`

- **Ligne** : 384
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/RedonnerLAccesTest` · `test_absent_le_mot_de_passe_redevient_l_identifiant`
- **Données de départ** : aides : `ouvrirUneSociete()`, `compteAuMotDePasseIdentifiant()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `NOUVEAU_MOT_DE_PASSE`.
- **Geste** : `app(RedonnerLAccesAction::class)` ; `->handle($proprietaire, $vendeur, false)` ; `->handle($proprietaire, $vendeur, true, self::NOUVEAU_MOT_DE_PASSE, (string) Str::uuid())`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => app(RedonnerLAccesAction::class)->handle($proprietaire, $vendeur, false), LogicException::class, RedonnerLAccesAction::MESSAGE_DEJA_L_IDENTIFIANT)
3. $this->assertNull($vendeur->refresh()->acces_redonne_le)
4. $this->assertTrue(app(RedonnerLAccesAction::class)->handle($proprietaire, $vendeur, true, self::NOUVEAU_MOT_DE_PASSE, (string) Str::uuid()))
5. $this->assertFalse($vendeur->refresh()->mot_de_passe_est_l_identifiant)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_acces_d_un_compte_suspendu_ne_se_redonne_pas`

- **Ligne** : 397
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/RedonnerLAccesTest` · `test_qui_redonne_l_acces_a_qui`
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ChangerStatutCompteAction::class)` ; `app(RedonnerLAccesAction::class)` ; `->handle($proprietaire, $cible, false)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire->can('redonnerLAcces', $cible->refresh()), $cible->name)
3. $this->assertThrows(fn () => app(RedonnerLAccesAction::class)->handle($proprietaire, $cible, false), LogicException::class, RedonnerLAccesAction::MESSAGE_INACTIF)
4. $this->assertNull($cible->refresh()->acces_redonne_le)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_redonner_l_acces_ferme_les_sessions_coupe_le_rappel_et_s_inscrit_au_journal_d_audit`

- **Ligne** : 413
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/RedonnerLAccesTest` · `test_qui_redonne_l_acces_a_qui`
- **Données de départ** : aides : `ouvrirUneSociete()`, `responsable()`, `membre()`, `ouvrirUneSessionAilleurs()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(RedonnerLAccesAction::class)` ; `->handle($responsable, $vendeur, false)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame(0, DB::table('sessions')->where('user_id', $compte->getKey())->count(), 'Une session de ce compte reste ouverte.') ⟵ TestCase::assertSessionsFermees()
3. $this->assertNotSame('jeton-de-l-autre-appareil', $compte->refresh()->getRememberToken(), 'Le « se souvenir de moi » de ce compte vaut toujours.') ⟵ TestCase::assertSessionsFermees()
4. $this->assertSessionsFermees($vendeur)
5. $this->assertCount(1, $entrees)
6. $this->assertSame((int) $responsable->id, (int) $entrees[0]->auteur_id)
7. $this->assertSame(['compte' => ['id' => $vendeur->id, 'nom' => 'Paul Martin'], 'mode' => 'absence'], $entrees[0]->nouvelles_valeurs)
8. $this->assertStringNotContainsString((string) $vendeur->identifiantDeConnexion(), json_encode($entrees[0]->toArray(), JSON_THROW_ON_ERROR))
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_proprietaire_est_prevenu_d_un_acces_redonne_par_un_autre_puis_du_premier_mot_de_passe_choisi_ensuite`

- **Ligne** : 436
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/RedonnerLAccesTest` · `test_mot_de_passe_choisi_en_presence_seulement`
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()`, `responsable()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `NOUVEAU_MOT_DE_PASSE`.
- **Geste** : `app(RedonnerLAccesAction::class)` ; `->handle($responsable, $vendeur, false)` ; `app(ChangerSonMotDePasseAction::class)` ; `->handle($vendeur, self::NOUVEAU_MOT_DE_PASSE)` ; `->handle($vendeur->refresh(), 'encore-un-autre-mot-de-passe')` ; `->handle($proprietaire, $vendeur, false)` ; `->handle($vendeur->refresh(), self::NOUVEAU_MOT_DE_PASSE)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. Notification::assertSentTo($proprietaire, AvisDeLEquipe::class, fn (AvisDeLEquipe $avis): bool => $avis->titre === 'Accès redonné' && str_contains($avis->texte, "{$responsable->name} a redonné l'accès de Paul Martin, en son absence") && $avis->via($proprietaire) === ['database', 'mail'])
3. $this->assertTrue($vendeur->refresh()->signaler_le_prochain_mot_de_passe)
4. Notification::assertSentToTimes($proprietaire, AvisDeLEquipe::class, 2)
5. Notification::assertSentTo($proprietaire, AvisDeLEquipe::class, fn (AvisDeLEquipe $avis): bool => $avis->titre === 'Mot de passe choisi' && str_contains($avis->texte, 'Paul Martin'))
6. $this->assertFalse($vendeur->refresh()->signaler_le_prochain_mot_de_passe)
7. Notification::assertSentToTimes($proprietaire, AvisDeLEquipe::class, 2)
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_personne_voit_l_acces_redonne_et_sa_derniere_connexion_a_sa_connexion_suivante`

- **Ligne** : 468
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/RedonnerLAccesTest` · `test_qui_redonne_l_acces_a_qui`
- **Données de départ** : aides : `ouvrirUneSociete()`, `membre()` ; horloge : `$this->travelTo(self::aParis('2026-10-12 09:15:00'))` ; `$this->travelTo(self::aParis('2026-10-13 18:20:00'))` ; `$this->travelTo(self::aParis('2026-10-14 08:05:00'))` ; `$this->travelTo(self::aParis('2026-10-15 08:00:00'))` ; comptes : `$this->seConnecter($identifiant, self::MOT_DE_PASSE_CHOISI)` ; `$this->seConnecter($identifiant, self::NOUVEAU_MOT_DE_PASSE)` ; constantes lues : `NOUVEAU_MOT_DE_PASSE`.
- **Geste** : `app(RedonnerLAccesAction::class)` ; `->handle($responsable, $vendeur->refresh(), true, self::NOUVEAU_MOT_DE_PASSE, (string) Str::uuid())`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertHasNoErrors()
3. ->assertHasNoErrors()
4. $this->assertSame(['Votre connexion précédente : le 12/10/2026 à 09:15', 'Votre accès a été redonné le 13/10/2026 à 18:20 par Julie Morel, en votre présence.'], $this->titresDesAvisALaPersonne())
5. ->assertHasNoErrors()
6. $this->assertSame(['Votre connexion précédente : le 14/10/2026 à 08:05'], $this->titresDesAvisALaPersonne())
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
