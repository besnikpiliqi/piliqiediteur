# `tests/Feature/Authorization/AutorisationsSelonLeTypeTest.php`

- **Sort du fichier** : adapter
- **Module** : 1 (9)
- **Objet** : Rôles, autorisations et contrôle des droits.
- **Tests** : 9 ; **assertions** (développées dans les aides) : 82 ; sorts : adapter 9

## `test_chaque_autorisation_est_dans_une_seule_famille_et_le_referentiel_en_base_porte_la_sienne`

- **Ligne** : 59
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/ReferentielDesAutorisationsTest` · `test_referentiels_ecrits_par_leur_migration`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `ARTICLES`.
- **Geste** : `DB::table('referentiel_autorisations_magasin')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (15) :

~~~~~
1. $this->assertEqualsCanonicalizing(self::ARTICLES, PermissionRegistry::articles())
2. $this->assertSame([50, 17, 33], [count(PermissionRegistry::toutes()), count(PermissionRegistry::articles()), count($communes)])
3. $this->assertContains(PermissionRegistry::DOCUMENTS_TELECHARGER, $communes)
4. $this->assertContains(PermissionRegistry::GRAPHIQUES_VOIR, $communes)
5. $this->assertContains(PermissionRegistry::CHARGES_AJOUTER, $communes)
6. $this->assertContains(PermissionRegistry::CHARGES_VALIDER, $communes)
7. $this->assertSame([], array_values(array_diff(PermissionRegistry::articles(), PermissionRegistry::toutes())))
8. $this->assertContains(PermissionRegistry::SERVICE_VIEW, $communes)
9. $this->assertContains(PermissionRegistry::SERVICE_CREATE, $communes)
10. $this->assertContains(PermissionRegistry::SERVICE_UPDATE, $communes)
11. $this->assertEqualsCanonicalizing(PermissionRegistry::toutes(), array_keys($familles))
12. $this->assertSame(in_array($cle, self::ARTICLES, true) ? 'articles' : 'commune', $familles[$cle], $cle)
13. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('referentiel_autorisations_magasin')->where('cle', PermissionRegistry::CLIENT_VIEW)->update(['famille' => 'autre'])), QueryException::class)
14. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
15. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_sans_articles_aucun_role_n_a_d_autorisation_d_articles`

- **Ligne** : 88
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/CocherLesAutorisationsTest` · `test_modele_du_role_precoche`
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()`, `responsable()`, `administrateur()`, `membre()`, `collaborateurDuCabinetLie()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `ARTICLES`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. $this->assertSame([], array_values(array_intersect($autorisations, self::ARTICLES)), $role)
5. $this->assertContains(PermissionRegistry::SERVICE_VIEW, $autorisations, $role)
6. $this->assertFalse($compte->fresh()->can(PermissionRegistry::PRODUIT_VIEW), $role)
7. $this->assertEqualsCanonicalizing(array_values(array_diff(PermissionRegistry::toutes(), self::ARTICLES, PermissionRegistry::deVente(), [PermissionRegistry::CHARGES_VALIDER])), $comptes['propriétaire']->autorisationsDans($magasin))
8. $this->assertEqualsCanonicalizing(array_values(array_diff(PermissionRegistry::toutes(), self::ARTICLES, [PermissionRegistry::DOCUMENTS_TELECHARGER, PermissionRegistry::GRAPHIQUES_VOIR, PermissionRegistry::CHARGES_AJOUTER, PermissionRegistry::CHARGES_VALIDER])), $comptes['responsable']->fresh()->autorisationsDans($magasin))
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_cases_proposees_cochables_et_precochees_sont_celles_du_type`

- **Ligne** : 119
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/CocherLesAutorisationsTest` · `test_proprietaire_coche_et_decoche_les_cases_d_un_vendeur`
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `ARTICLES`.
- **Geste** : `app(PorteeDesDroits::class)` ; `Livewire::test(ListEquipeDuMagasin::class)` ; `->mountAction('creerUnCompte')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (12) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame($duType, app(PorteeDesDroits::class)->autorisationsCochables($proprietaire, $services))
3. $this->assertSame([], array_values(array_intersect(RoleMagasin::Vendeur->permissionsParDefaut(TypeDActivite::Services), self::ARTICLES)))
4. $this->assertSame([], array_values(array_intersect(RoleMagasin::Observateur->permissionsParDefaut(TypeDActivite::Services), self::ARTICLES)))
5. $this->assertSame([PermissionRegistry::CLIENT_VIEW, PermissionRegistry::SERVICE_VIEW, PermissionRegistry::DEVIS_VIEW, PermissionRegistry::FACTURE_VIEW], RoleMagasin::Observateur->permissionsParDefaut(TypeDActivite::Services))
6. $this->assertSame([], array_values(array_intersect(PermissionRegistry::modeleDeLAdministrateur(TypeDActivite::Services), self::ARTICLES)))
7. $this->assertSame([], PermissionRegistry::pourLeType(TypeDActivite::Cabinet))
8. $equipe->assertFormFieldExists($champ, 'mountedActionForm', function (CheckboxList $cases) use (&$options): bool { $options = [...$options, ...$cases->getOptions()]; return true; })
9. $this->assertEqualsCanonicalizing($duType, array_keys($options))
10. $this->assertSame([], array_values(array_intersect([...$modele['autorisations_magasin'], ...$modele['autorisations_magasin_vente']], self::ARTICLES)))
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_dans_une_societe_de_services_le_changement_de_role_la_reintegration_et_la_transmission_n_ecrivent_que_les_autorisations_du_type`

- **Ligne** : 157
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/CocherLesAutorisationsTest` · `test_autorisation_de_societe_jamais_en_double`
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()`, `membre()`, `administrateurPretAReprendre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `ARTICLES`.
- **Geste** : `app(ChangerLeRoleDeSocieteAction::class)` ; `app(ChangerStatutCompteAction::class)` ; `$this->demanderLaTransmission($proprietaire, $repreneur)` ; `app(TenantContext::class)` ; `app(AccepterLaTransmissionDeLaProprieteAction::class)` ; `->handle($repreneur, $jeton, self::MOT_DE_PASSE_CHOISI)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertEqualsCanonicalizing(RoleMagasin::Observateur->permissionsParDefaut(TypeDActivite::Services), $this->casesDe($promu))
3. $this->assertEqualsCanonicalizing(RoleMagasin::Vendeur->permissionsParDefaut(TypeDActivite::Services), $this->casesDe($retire))
4. $this->assertEqualsCanonicalizing(PermissionRegistry::duProprietaire(TypeDActivite::Services), $this->casesDe($proprietaire))
5. $this->assertSame([], array_values(array_intersect($this->casesDe($proprietaire), self::ARTICLES)))
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_dans_une_societe_de_services_les_cases_d_un_administrateur_ne_prennent_que_les_autorisations_du_type`

- **Ligne** : 203
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/CocherLesAutorisationsTest` · `test_autorisation_de_societe_jamais_en_double`
- **Données de départ** : préparation : DataProvider ; aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `ARTICLES`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => $ecrire($this, $magasin, $proprietaire, [...$modele, PermissionRegistry::PRODUIT_VIEW]), InvalidArgumentException::class, 'Autorisation qui n\'existe pas pour une société « Services, sans vente d\'articles » : Produits : voir')
3. $this->assertSame(0, DB::table('autorisations_affectations')->whereIn('autorisation', self::ARTICLES)->count())
4. $this->assertGreaterThan(0, DB::table('autorisations_affectations')->where('autorisation', PermissionRegistry::SERVICE_CREATE)->count())
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_base_refuse_une_case_d_articles_dans_une_societe_sans_articles`

- **Ligne** : 221
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/CocherLesAutorisationsTest` · `test_case_d_articles_sans_revente_d_articles`
- **Données de départ** : aides : `ouvrirUneSociete()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `ARTICLES`.
- **Geste** : `DB::table('autorisations_affectations')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('autorisations_affectations')->insert(['affectation_id' => $affectation->id, 'autorisation' => $article])), QueryException::class, 'une autorisation de la famille des articles n\'existe pas dans une société sans articles')
3. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('autorisations_affectations')->where('affectation_id', $affectation->id)->where('autorisation', PermissionRegistry::FACTURE_VIEW)->update(['autorisation' => PermissionRegistry::PRODUIT_CREATE])), QueryException::class)
4. $this->assertThrows(fn () => $affectation->cocher([PermissionRegistry::FACTURE_VIEW, PermissionRegistry::PRODUIT_CREATE]), InvalidArgumentException::class)
5. $this->assertContains(PermissionRegistry::AVOIR_VIEW, $affectation->autorisations())
6. $this->assertSame([], array_values(array_intersect($affectation->autorisations(), self::ARTICLES)))
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_services_se_voient_se_creent_et_se_modifient_par_leurs_propres_autorisations`

- **Ligne** : 243
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/CocherLesAutorisationsTest` · `test_ni_ses_propres_droits_ni_ceux_du_proprietaire`
- **Données de départ** : fabriques : `Service` ; aides : `ouvrirUneSociete()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TrouverOuCreerServiceAction::class)` ; `->handle($deProduits, 'Pose de verre trempé')` ; `->handle($deServices, 'Pose de verre trempé')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame([false, false, false, false], [$deProduits->can('viewAny', Service::class), $deProduits->can('view', $service), $deProduits->can('create', Service::class), $deProduits->can('update', $service)])
3. $this->assertSame([true, true, true, true], [$deServices->can('viewAny', Service::class), $deServices->can('view', $service), $deServices->can('create', Service::class), $deServices->can('update', $service)])
4. $this->assertThrows(fn () => app(TrouverOuCreerServiceAction::class)->handle($deProduits, 'Pose de verre trempé'), AuthorizationException::class)
5. $this->assertSame('Pose de verre trempé', app(TrouverOuCreerServiceAction::class)->handle($deServices, 'Pose de verre trempé')->nom)
6. $this->assertSame(['Services : voir', 'Services : créer', 'Services : modifier', 'Produits : voir'], [PermissionRegistry::libelles()[PermissionRegistry::SERVICE_VIEW], PermissionRegistry::libelles()[PermissionRegistry::SERVICE_CREATE], PermissionRegistry::libelles()[PermissionRegistry::SERVICE_UPDATE], PermissionRegistry::libelles()[PermissionRegistry::PRODUIT_VIEW],])
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_jet_130_ne_liste_que_les_autorisations_du_type`

- **Ligne** : 269
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/CocherLesAutorisationsTest` · `test_autorisation_de_societe_jamais_en_double`
- **Données de départ** : aides : `inscrireUneSociete()`, `creerLeMagasinDuSiege()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `ARTICLES`.
- **Geste** : `$this->creerLeMagasinDuSiege($societe)` ; `$this->saisirLeCodeDuCourrier($societe)` ; `app(TenantContext::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
2. $this->assertSame(PermissionRegistry::duProprietaire(TypeDActivite::Services), $duProprietaire['apres']['permissions'])
3. $this->assertSame([], array_values(array_intersect($duProprietaire['apres']['permissions'], self::ARTICLES)))
4. $this->assertSame([], array_values(array_intersect($duVendeur['apres']['permissions'], self::ARTICLES)))
5. $this->assertContains(PermissionRegistry::SERVICE_VIEW, $duVendeur['apres']['permissions'])
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_commerce_garde_toutes_les_autorisations_d_aujourd_hui`

- **Ligne** : 298
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/CocherLesAutorisationsTest` · `test_autorisation_de_societe_jamais_en_double`
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()`, `responsable()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame(array_values(array_diff(PermissionRegistry::toutes(), [PermissionRegistry::CHARGES_VALIDER])), PermissionRegistry::pourLeType(TypeDActivite::Commerce))
3. $this->assertEqualsCanonicalizing(array_values(array_diff(PermissionRegistry::toutes(), PermissionRegistry::deVente(), [PermissionRegistry::CHARGES_VALIDER])), $this->proprietaireDe($magasin)->autorisationsDans($magasin))
4. $this->assertSame(array_values(array_diff($toutes, [PermissionRegistry::DOCUMENTS_TELECHARGER, PermissionRegistry::GRAPHIQUES_VOIR, PermissionRegistry::CHARGES_AJOUTER, PermissionRegistry::CHARGES_VALIDER])), $this->responsable($magasin)->autorisationsDans($magasin))
5. $this->assertContains(PermissionRegistry::PRODUIT_VIEW, RoleMagasin::Vendeur->permissionsParDefaut(TypeDActivite::Commerce))
6. $this->assertContains(PermissionRegistry::FACTURE_JUSTIFIER, RoleMagasin::Vendeur->permissionsParDefaut(TypeDActivite::Commerce))
7. $this->assertEqualsCanonicalizing(array_values(array_diff(PermissionRegistry::toutes(), [PermissionRegistry::PARAMETRES_GERER, PermissionRegistry::DOCUMENTS_TELECHARGER, PermissionRegistry::GRAPHIQUES_VOIR, PermissionRegistry::CHARGES_AJOUTER, PermissionRegistry::CHARGES_VALIDER], PermissionRegistry::deVente())), PermissionRegistry::modeleDeLAdministrateur(TypeDActivite::Commerce))
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
