# `tests/Feature/Societe/ChangementDeRoleTest.php`

- **Sort du fichier** : adapter
- **Module** : 1 (10)
- **Objet** : Société, établissements, équipe, comptes et journal d'audit.
- **Tests** : 10 ; **assertions** (développées dans les aides) : 73 ; sorts : adapter 10

## `test_un_vendeur_devient_responsable_de_son_magasin_avec_le_meme_compte_et_le_meme_identifiant`

- **Ligne** : 45
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/ModifierUnCompteTest` · `test_vendeur_ne_devient_pas_administrateur_dans_un_etablissement_ferme`
- **Données de départ** : aides : `ouvrirUneSociete()`, `membre()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ModifierMembreAction::class)` ; `->handle($this->proprietaireDe($magasin), $vendeur, RoleMagasin::Responsable)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame([$identifiant, true], [$vendeur->refresh()->identifiantDeConnexion(), $vendeur->estResponsableDe($magasin)])
3. $this->assertSame([(int) $affectation->id, RoleMagasin::Responsable], [(int) Affectation::query()->where('user_id', $vendeur->id)->sole()->id, $affectation->fresh()->role])
4. $this->assertSame(1, User::query()->where('societe_id', $magasin->societe_id)->where('role_societe', RoleSociete::Membre->value)->where('id', $vendeur->id)->count())
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_vendeur_devient_administrateur_avec_le_meme_compte_sans_aucune_autorisation_de_vente`

- **Ligne** : 64
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/ModifierUnCompteTest` · `test_vendeur_ne_devient_pas_administrateur_dans_un_etablissement_ferme`
- **Données de départ** : aides : `ouvrirUneSociete()`, `membre()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(FicheDuMembre::class, ['record' => $vendeur->getRouteKey()])` ; `->mountAction('changerLeRoleDeSociete')` ; `->callMountedAction()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame([], $page->get('mountedActionsData.0.autorisations_magasin_vente'))
3. ->assertHasNoActionErrors()
4. $this->assertSame([RoleSociete::Administrateur, $identifiant, (int) $magasin->id], [$vendeur->role_societe, $vendeur->identifiantDeConnexion(), (int) $vendeur->magasinDeSonIdentifiant()?->id])
5. $this->assertSame([], array_values(array_intersect(PermissionRegistry::deVente(), $vendeur->autorisationsDans($magasin))))
6. $this->assertFalse($vendeur->tientUneCaisseDans($magasin))
7. $this->assertSame(0, Affectation::query()->where('user_id', $vendeur->id)->whereNotNull('role')->count())
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_administrateur_ne_redevient_membre_que_dans_le_magasin_de_son_identifiant`

- **Ligne** : 86
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/ModifierUnCompteTest` · `test_membre_reste_dans_l_etablissement_de_son_identifiant`
- **Données de départ** : aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `proprietaireDe()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ChangerLeRoleDeSocieteAction::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame([[(int) $magasin->id, RoleMagasin::Observateur]], Affectation::query()->where('user_id', $vendeur->id)->get()->map(fn (Affectation $affectation): array => [(int) $affectation->magasin_id, $affectation->role])->all())
3. $this->assertFalse($vendeur->refresh()->peutOuvrir($autre))
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_compte_ne_sans_magasin_recoit_son_magasin_une_seule_fois_a_sa_premiere_retrogradation`

- **Ligne** : 106
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/ModifierUnCompteTest` · `test_membre_reste_dans_l_etablissement_de_son_identifiant`
- **Données de départ** : aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `proprietaireDe()`, `administrateur()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(FermerMagasinAction::class)` ; `->handle($proprietaire, $ferme->fresh(), MotifFermeture::Temporaire, 'password')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => $action->versMembre($proprietaire, $administrateur, RoleMagasin::Vendeur), LogicException::class, ChangerLeRoleDeSocieteAction::MESSAGE_MAGASIN_A_CHOISIR)
3. $this->assertThrows(fn () => $action->versMembre($proprietaire, $administrateur, RoleMagasin::Vendeur, null, $ferme->id), LogicException::class, ChangerLeRoleDeSocieteAction::MESSAGE_MAGASIN_A_CHOISIR)
4. $this->assertSame([RoleSociete::Administrateur, null], [$administrateur->refresh()->role_societe, $administrateur->magasinDeSonIdentifiant()])
5. $this->assertSame((int) $magasin->id, (int) $administrateur->refresh()->magasinDeSonIdentifiant()?->id)
6. $this->assertSame([(int) $magasin->id], Affectation::query()->where('user_id', $administrateur->id)->pluck('magasin_id')->map(fn ($id): int => (int) $id)->all())
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_changement_de_role_s_inscrit_au_journal_d_audit_avec_l_ancien_et_le_nouveau_role_la_date_et_l_auteur`

- **Ligne** : 132
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/ModifierUnCompteTest` · `test_changement_de_role_garde_le_compte_et_s_inscrit_au_journal`
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()`, `membre()` ; horloge : `$this->travelTo(self::aParis('2026-10-12 09:30:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ChangerLeRoleDeSocieteAction::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame([RoleSociete::Membre->value, RoleSociete::Administrateur->value], [$entree->anciennes_valeurs['droits'][$vendeur->id]['role_societe'], $entree->nouvelles_valeurs['droits'][$vendeur->id]['role_societe']])
3. $this->assertSame(['Paul', (int) $proprietaire->id, true], [$entree->nouvelles_valeurs['droits'][$vendeur->id]['nom'], (int) $entree->auteur_id, $entree->created_at->equalTo(now())])
4. $this->assertSame([$vendeur->id, 'membre', 'administrateur'], [$dernier['membre']['id'], $dernier['avant']['role_societe'], $dernier['apres']['role_societe']])
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_ventes_passees_restent_au_nom_du_compte_apres_un_changement_de_role`

- **Ligne** : 148
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/ModifierUnCompteTest` · `test_changement_de_role_garde_le_compte_et_s_inscrit_au_journal`
- **Données de départ** : fabriques : `Client`, `Produit` ; aides : `ouvrirUneSociete()`, `membre()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ChangerLeRoleDeSocieteAction::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame([(int) $vendeur->id, 'Paul Vendeur'], [(int) $vente->cree_par, $vente->cree_par_nom])
3. $this->assertSame((int) $vendeur->id, (int) $vente->enregistrementDeVente()->firstOrFail()->operateur_id)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_seul_le_proprietaire_change_le_role_de_societe_d_un_compte`

- **Ligne** : 167
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/ModifierUnCompteTest` · `test_seul_le_proprietaire_change_un_responsable_ou_un_administrateur`
- **Données de départ** : aides : `ouvrirUneSociete()`, `administrateur()`, `responsable()`, `membre()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ChangerLeRoleDeSocieteAction::class)` ; `Livewire::test(FicheDuMembre::class, ['record' => $responsableNomme->getRouteKey()])` ; `Livewire::test(FicheDuMembre::class, ['record' => $expert->getRouteKey()])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (12) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => app(ChangerLeRoleDeSocieteAction::class)->versAdministrateur($auteur, $vendeur, null, [], []), AuthorizationException::class)
3. $this->assertThrows(fn () => app(ChangerLeRoleDeSocieteAction::class)->versMembre($auteur, $this->administrateur($magasin), RoleMagasin::Vendeur, null, $magasin->id), AuthorizationException::class)
4. ->assertActionHidden('changerLeRoleDeSociete')
5. $this->assertSame([RoleSociete::Membre, RoleSociete::Membre], [$vendeur->refresh()->role_societe, $responsableNomme->refresh()->role_societe])
6. $this->assertThrows(fn () => app(ChangerLeRoleDeSocieteAction::class)->versAdministrateur($proprietaire, $expert->fresh(), null, [], []), Throwable::class)
7. $this->assertThrows(fn () => app(ChangerLeRoleDeSocieteAction::class)->versMembre($proprietaire, $expert->fresh(), RoleMagasin::Vendeur, null, $magasin->id), Throwable::class)
8. ->assertActionHidden('changerLeRoleDeSociete')
9. $this->assertSame(RoleSociete::ExpertComptable, $expert->refresh()->role_societe)
10. $this->assertSame([], $this->entreesDAudit($magasin->societe, ActionAuditee::RoleDeSocieteChange))
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_compte_retire_garde_son_role_et_se_reintegre_dans_ce_role`

- **Ligne** : 201
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/ModifierUnCompteTest` · `test_changement_de_role_garde_le_compte_et_s_inscrit_au_journal`
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()`, `membre()`, `administrateur()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ChangerLeRoleDeSocieteAction::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame([RoleSociete::Membre, RoleSociete::Administrateur], [$vendeur->refresh()->role_societe, $administrateur->refresh()->role_societe])
3. $this->assertThrows(fn () => app(ChangerLeRoleDeSocieteAction::class)->versAdministrateur($proprietaire, $vendeur, null, [], []), AuthorizationException::class)
4. $this->assertSame([StatutCompte::Actif, RoleMagasin::Observateur, (int) $magasin->id], [$vendeur->refresh()->statut, Affectation::query()->where('user_id', $vendeur->id)->sole()->role, (int) Affectation::query()->where('user_id', $vendeur->id)->sole()->magasin_id])
5. $this->assertSame([StatutCompte::Actif, RoleSociete::Administrateur, true], [$administrateur->refresh()->statut, $administrateur->role_societe, $administrateur->administreLeMagasin($magasin)])
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_promouvoir_un_compte_dont_le_mot_de_passe_est_l_identifiant_avertit_sans_bloquer`

- **Ligne** : 228
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/ModifierUnCompteTest` · `test_membre_reste_dans_l_etablissement_de_son_identifiant`
- **Données de départ** : aides : `ouvrirUneSociete()`, `compteAuMotDePasseIdentifiant()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(FicheDuMembre::class, ['record' => $absent->getRouteKey()])` ; `->mountAction('changerLeRoleDeSociete')` ; `->callMountedAction()` ; `Livewire::test(FicheDuMembre::class, ['record' => $present->getRouteKey()])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertSee(ListMembres::AVERTISSEMENT_IDENTIFIANT)
3. ->assertHasNoActionErrors()
4. ->assertHasNoActionErrors()
5. $this->assertSame([RoleSociete::Administrateur, true], [$absent->refresh()->role_societe, $absent->mot_de_passe_est_l_identifiant])
6. $this->assertSame([RoleSociete::Administrateur, false], [$present->refresh()->role_societe, $present->mot_de_passe_est_l_identifiant])
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_administrateur_n_est_jamais_retrograde_dans_un_magasin_ferme_ou_cede`

- **Ligne** : 256
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/ModifierUnCompteTest` · `test_vendeur_ne_devient_pas_administrateur_dans_un_etablissement_ferme`
- **Données de départ** : aides : `inscrireUneSociete()`, `creerLeMagasinDuSiege()`, `ouvrirUnAutreMagasin()`, `administrateur()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->creerLeMagasinDuSiege($societe)` ; `$this->saisirLeCodeDuCourrier($societe)` ; `app(FermerMagasinAction::class)` ; `->handle($proprietaire, $ferme->fresh(), MotifFermeture::Temporaire, 'mot-de-passe-sur')` ; `->handle($proprietaire, $cede->fresh(), MotifFermeture::Cession, 'mot-de-passe-sur', 'Boutique cédée')` ; `Livewire::test(FicheDuMembre::class, ['record' => $administrateur->getRouteKey()])` ; `->mountAction('changerLeRoleDeSociete')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
2. ->assertFormFieldExists('magasin_id', 'mountedActionForm', fn (Select $choix): bool => array_keys($choix->getOptions()) === [(int) $reel->id])
3. $this->assertThrows(fn () => $action->versMembre($proprietaire, $administrateur, RoleMagasin::Vendeur, null, $magasin->id), LogicException::class, ChangerLeRoleDeSocieteAction::MESSAGE_MAGASIN_A_CHOISIR)
4. $this->assertThrows(fn () => $action->versMembre($proprietaire, $ancienVendeur->refresh(), RoleMagasin::Vendeur), LogicException::class, ChangerLeRoleDeSocieteAction::MESSAGE_MAGASIN_FERME)
5. $this->assertSame([RoleSociete::Administrateur, null], [$administrateur->refresh()->role_societe, $administrateur->magasinDeSonIdentifiant()])
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
