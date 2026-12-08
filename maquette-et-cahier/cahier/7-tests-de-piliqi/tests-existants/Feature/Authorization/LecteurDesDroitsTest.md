# `tests/Feature/Authorization/LecteurDesDroitsTest.php`

- **Sort du fichier** : adapter
- **Module** : 1 (11)
- **Objet** : Rôles, autorisations et contrôle des droits.
- **Tests** : 11 ; **assertions** (développées dans les aides) : 77 ; sorts : adapter 11

## `test_une_action_sans_auteur_est_refusee`

- **Ligne** : 79
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/CocherLesAutorisationsTest` · `test_qui_coche_quoi`
- **Entrée à créer** : `tests/Feature/Authorization/LecteurDesDroitsTest` · `test_une_action_sans_auteur_est_refusee` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(EmettreFactureAction::class)` ; `->handle(null, $brouillon)` ; `->handle(new User, $brouillon)` ; `(new User, $brouillon)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => app(EmettreFactureAction::class)->handle(null, $brouillon), TypeError::class)
3. $this->assertThrows(fn () => app(EmettreFactureAction::class)->handle(new User, $brouillon), AuthorizationException::class, LecteurDesDroits::REFUS)
4. $this->assertSame([StatutFacture::Brouillon, null], [$brouillon->fresh()->statut, $brouillon->fresh()->numero])
5. $this->assertSame(0, EnregistrementFiscal::query()->where('chaine', ChaineFiscale::Vente)->count())
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_contexte_absent_ou_d_un_autre_magasin_est_refuse`

- **Ligne** : 91
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/DroitsDesRolesTest` · `test_responsable_a_tous_les_droits_de_son_etablissement_jamais_de_la_societe`
- **Données de départ** : aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `->set($villeurbanne)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => $lecteur->exiger($proprietaire, 'create', $lyon, Facture::class), LogicException::class, 'Une action d\'un magasin ne se contrôle que dans le contexte de ce magasin.')
3. $this->assertThrows(fn () => $lecteur->exigerSousVerrou($proprietaire, 'create', $lyon, Facture::class), LogicException::class, 'Une action d\'un magasin ne se contrôle que dans le contexte de ce magasin.')
4. $this->assertThrows(fn () => $lecteur->exiger($proprietaire, 'create', $lyon, Facture::class), LogicException::class, 'Une action d\'un magasin ne se contrôle que dans le contexte de ce magasin.')
5. $this->assertThrows(fn () => $lecteur->exigerDansLaSociete($proprietaire, 'update', $lyon->societe, $lyon->societe), LogicException::class, 'Un geste de la société ne se contrôle que dans le contexte de cette société.')
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_autorisation_retiree_entre_l_ecran_et_le_verrou_du_registre_refuse_l_emission`

- **Ligne** : 108
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/AutorisationsDesGestesTest` · `test_geste_sans_son_autorisation_refuse`
- **Données de départ** : aides : `ouvrirUneSociete()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->retirerLAutorisation($vendeur, $magasin, PermissionRegistry::FACTURE_EMETTRE)` ; `app(EmettreFactureAction::class)` ; `->handle($vendeur, $brouillon)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertTrue($vendeur->can('emettre', $brouillon), 'L\'écran a vu le droit d\'émettre.')
3. $this->assertSame(1, DB::table('autorisations_affectations')->where('affectation_id', $affectation->id)->where('autorisation', $autorisation)->delete()) ⟵ LecteurDesDroitsTest::retirerLAutorisation()
4. $this->assertThrows(fn () => app(EmettreFactureAction::class)->handle($vendeur, $brouillon), AuthorizationException::class, LecteurDesDroits::REFUS)
5. $this->assertSame([StatutFacture::Brouillon, null], [$brouillon->fresh()->statut, $brouillon->fresh()->numero])
6. $this->assertSame(0, EnregistrementFiscal::query()->where('chaine', ChaineFiscale::Vente)->count())
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_autorisation_retiree_entre_l_ecran_et_le_verrou_refuse_la_cloture_manuelle`

- **Ligne** : 122
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/AutorisationsDesGestesTest` · `test_geste_sans_son_autorisation_refuse`
- **Données de départ** : aides : `ouvrirUneSociete()`, `responsableDeTest()`, `membre()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-09 19:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->vendreUnTicket($this->responsableDeTest($magasin))` ; `$this->retirerLAutorisation($membre, $magasin, PermissionRegistry::CLOTURE_CAISSE_GERER)` ; `app(CloturerLesJourneesAction::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertTrue($membre->can('cloturer', ClotureCaisse::class), 'L\'écran a vu le droit de clôturer.')
3. $this->assertSame(1, DB::table('autorisations_affectations')->where('affectation_id', $affectation->id)->where('autorisation', $autorisation)->delete()) ⟵ LecteurDesDroitsTest::retirerLAutorisation()
4. $this->assertThrows(fn () => app(CloturerLesJourneesAction::class)->parUnePersonne($membre, $magasin, Calendrier::deParis()->aujourdhui()), AuthorizationException::class, LecteurDesDroits::REFUS)
5. $this->assertSame(0, ClotureCaisse::query()->count())
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_autorisation_retiree_avant_le_verrou_refuse_la_validation_d_un_achat`

- **Ligne** : 143
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/AutorisationsDesGestesTest` · `test_geste_sans_son_autorisation_refuse`
- **Données de départ** : fabriques : `Produit`, `Fournisseur` ; aides : `ouvrirUneSociete()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerFactureAchatAction::class)` ; `->handle($acheteur, Fournisseur::factory()->create(), [['produit_id' => $produit->id, 'quantite' => 3, 'prix_unitaire_ht' => 20]], ['date_facture' =>…` ; `$this->retirerLAutorisation($acheteur, $magasin, PermissionRegistry::FACTURE_ACHAT_VALIDER)` ; `app(ValiderFactureAchatAction::class)` ; `->handle($compteDeLEcran, $factureAchat)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertTrue($compteDeLEcran->can('valider', $factureAchat))
3. $this->assertSame(1, DB::table('autorisations_affectations')->where('affectation_id', $affectation->id)->where('autorisation', $autorisation)->delete()) ⟵ LecteurDesDroitsTest::retirerLAutorisation()
4. $this->assertThrows(fn () => app(ValiderFactureAchatAction::class)->handle($compteDeLEcran, $factureAchat), AuthorizationException::class, LecteurDesDroits::REFUS)
5. $this->assertSame([StatutFactureAchat::Brouillon, null], [$factureAchat->fresh()->statut, $factureAchat->fresh()->numero])
6. $this->assertSame(0, $produit->fresh()->stock_quantite)
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_paiement_l_avoir_la_contre_passation_la_cloture_la_caisse_la_fermeture_de_la_caisse_d_un_autre_et_l_avoir_fournisseur_relisent_l_auteur_sous_le_verrou`

- **Ligne** : 244
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/DroitsDesRolesTest` · `test_proprietaire_a_tous_les_droits_sous_les_regles_communes`
- **Données de départ** : préparation : DataProvider ; fabriques : `Produit`, `Client`, `Fournisseur` ; aides : `ouvrirUneSociete()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->retirerLAutorisation($membre, $magasin, $autorisation)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertTrue($membre->can($autorisation), 'L\'écran a vu le droit.')
3. $this->assertSame(1, DB::table('autorisations_affectations')->where('affectation_id', $affectation->id)->where('autorisation', $autorisation)->delete()) ⟵ LecteurDesDroitsTest::retirerLAutorisation()
4. $this->assertThrows($geste, AuthorizationException::class, LecteurDesDroits::REFUS)
5. $this->assertSame($avant, $compter())
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_operateur_signe_et_l_auteur_enregistre_sont_l_auteur_passe_a_l_action`

- **Ligne** : 263
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/DroitsDesRolesTest` · `test_proprietaire_a_tous_les_droits_sous_les_regles_communes`
- **Données de départ** : fabriques : `Produit`, `Client` ; aides : `ouvrirUneSociete()`, `membre()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($this->proprietaireDe($magasin))`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame([$vendeuse->id, 'Zoé Lefèvre'], [$ticket->cree_par, $ticket->cree_par_nom])
3. $this->assertSame([$vendeuse->id, 'Zoé Lefèvre'], [$paiement->cree_par, $paiement->cree_par_nom])
4. $this->assertSame(['id' => $vendeuse->id, 'nom' => 'Zoé Lefèvre'], $enregistrement->contenuSigne()['operateur'])
5. $this->assertSame($vendeuse->id, $enregistrement->operateur_id)
6. $this->assertSame($vendeuse->id, $enregistrement->contenuSigne()['donnees']['document']['cree_par'] ?? $enregistrement->contenuSigne()['donnees']['paiement']['cree_par'])
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_actions_de_la_societe_inscrivent_leurs_evenements_au_nom_de_l_auteur_passe_a_l_action`

- **Ligne** : 306
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/DroitsDesRolesTest` · `test_responsable_a_tous_les_droits_de_son_etablissement_jamais_de_la_societe`
- **Données de départ** : préparation : DataProvider ; fabriques : `User` ; aides : `inscrireUneSociete()`, `ouvrirUneSociete()`, `creerLeMagasinDuSiege()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs(User::factory()->create())`.
- **Geste** : `$this->creerLeMagasinDuSiege($societe)` ; `app(TenantContext::class)` ; `app(ModifierParametresFiscauxSocieteAction::class)` ; `->handle($proprietaire, $societe, ['option_debits_tva' => true])` ; `app(ModifierIdentiteSocieteAction::class)` ; `->handle($proprietaire, $societe, ['numero_tva' => '', 'capital_social' => '1000'])` ; `app(CreerEtablissementAction::class)` ; `->handle($proprietaire, $societe, ['nom' => 'Villeurbanne', 'nic' => MagasinFactory::nicLibre($societe)])` ….
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertContains((string) $attendu->value, $inscrits->pluck('type')->map(fn (mixed $type): string => (string) $type)->all())
3. $this->assertSame([(int) $proprietaire->id], $inscrits->pluck('operateur_id')->map(fn (mixed $id): int => (int) $id)->unique()->values()->all())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_cloture_manuelle_enregistre_et_signe_son_auteur`

- **Ligne** : 337
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/CocherLesAutorisationsTest` · `test_qui_coche_quoi`
- **Entrée à créer** : `tests/Feature/Authorization/LecteurDesDroitsTest` · `test_la_cloture_manuelle_enregistre_et_signe_son_auteur` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : fabriques : `PanierCaisse` ; aides : `ouvrirUneSociete()`, `responsable()`, `membre()` ; horloge : `$this->travelTo(self::aParis('2026-10-08 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-09 19:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->vendreUnTicket($vendeur)` ; `app(CloturerLesJourneesAction::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame([['2026-10-08', $responsable->id, 'Claire Martin'], ['2026-10-09', $responsable->id, 'Claire Martin']], $clotures->map(fn (ClotureCaisse $cloture): array => [$cloture->date_cloture, $cloture->cree_par, $cloture->cree_par_nom])->all(),)
3. $this->assertSame(['id' => $responsable->id, 'nom' => 'Claire Martin'], $abandon->contenuSigne()['operateur'])
4. $this->assertSame([ModeFermetureCaisse::Automatique, null, null, 'Fermée automatiquement'], [$releve->mode_fermeture, $releve->fermee_par, $releve->fermee_par_nom, $releve->libelleDeFermeture()])
5. $this->assertSame([$releve->id], $caissesFermees->modelKeys())
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_entree_du_systeme_appelee_pendant_une_requete_authentifiee_signe_un_operateur_nul`

- **Ligne** : 368
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/CocherLesAutorisationsTest` · `test_proprietaire_coche_et_decoche_les_cases_d_un_vendeur`
- **Entrée à créer** : `tests/Feature/Authorization/LecteurDesDroitsTest` · `test_une_entree_du_systeme_appelee_pendant_une_requete_authentifiee_signe_un_operateur_nul` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : fabriques : `PanierCaisse` ; aides : `ouvrirUneSociete()`, `proprietaireDe()`, `responsableDeTest()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-10 00:05:00'))` ; comptes : `$this->actingAs($proprietaire)`.
- **Geste** : `$this->vendreUnTicket($responsable)` ; `app(CloturerLesJourneesAction::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertNull($abandon->contenuSigne()['operateur'])
3. $this->assertNull($abandon->operateur_id)
4. $this->assertNull(ClotureCaisse::query()->sole()->cree_par)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_operation_inscrite_au_registre_sans_operateur_pose_est_refusee`

- **Ligne** : 392
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/DroitsDesRolesTest` · `test_proprietaire_a_tous_les_droits_sous_les_regles_communes`
- **Entrée à créer** : `tests/Feature/Authorization/LecteurDesDroitsTest` · `test_une_operation_inscrite_au_registre_sans_operateur_pose_est_refusee` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($this->proprietaireDe($magasin))`.
- **Geste** : `app(OperateurCourant::class)` ; `DB::transaction(fn () => app(RegistreFiscal::class)->enregistrerVente('ticket', 1200, ['total_ttc_centimes' => 1200]))` ; `app(RegistreFiscal::class)` ; `DB::transaction(fn () => app(RegistreFiscal::class)->enregistrer(ChaineFiscale::Encaissement, 'paiement', ['montant' => 1200]))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertFalse(app(OperateurCourant::class)->estPose())
3. $this->assertThrows(fn () => DB::transaction(fn () => app(RegistreFiscal::class)->enregistrerVente('ticket', 1200, ['total_ttc_centimes' => 1200])), LogicException::class, 'Une vente, un avoir ou un encaissement ne s\'inscrit qu\'au nom de l\'auteur contrôlé par son action, ou du système.',)
4. $this->assertThrows(fn () => DB::transaction(fn () => app(RegistreFiscal::class)->enregistrer(ChaineFiscale::Encaissement, 'paiement', ['montant' => 1200])), LogicException::class, 'Une vente, un avoir ou un encaissement ne s\'inscrit qu\'au nom de l\'auteur contrôlé par son action, ou du système.',)
5. $this->assertSame(0, EnregistrementFiscal::query()->where('chaine', '!=', ChaineFiscale::Evenement)->count())
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
