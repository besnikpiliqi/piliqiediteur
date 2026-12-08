# `tests/Feature/Authorization/PorteeDesDroitsTest.php`

- **Sort du fichier** : adapter
- **Module** : 1 (6)
- **Objet** : Rôles, autorisations et contrôle des droits.
- **Tests** : 6 ; **assertions** (développées dans les aides) : 112 ; sorts : adapter 6

## `test_un_responsable_retire_du_magasin_pendant_que_son_formulaire_est_ouvert_ne_cree_ni_ne_coche_plus_rien`

- **Ligne** : 73
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/CocherLesAutorisationsTest` · `test_responsable_ne_coche_que_ses_propres_cases`
- **Données de départ** : aides : `ouvrirUneSociete()`, `responsable()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `DB::table('affectations')` ; `app(CreerMembreAction::class)` ; `->handle($responsable, $magasin, ['name' => 'Paul'], RoleMagasin::Vendeur)` ; `app(ModifierMembreAction::class)` ; `->handle($responsable, $vendeur, RoleMagasin::Vendeur, self::toutesCellesDUnVendeur())`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => app(CreerMembreAction::class)->handle($responsable, $magasin, ['name' => 'Paul'], RoleMagasin::Vendeur), AuthorizationException::class)
3. $this->assertThrows(fn () => app(ModifierMembreAction::class)->handle($responsable, $vendeur, RoleMagasin::Vendeur, self::toutesCellesDUnVendeur()), AuthorizationException::class)
4. $this->assertFalse(User::query()->where('name', 'Paul')->exists())
5. $this->assertSame([PermissionRegistry::FACTURE_VIEW], Affectation::query()->where('user_id', $vendeur->id)->sole()->autorisations())
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_administrateur_prive_de_nommer_les_responsables_pendant_que_son_formulaire_est_ouvert_n_en_nomme_plus`

- **Ligne** : 95
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/DroitsDesRolesTest` · `test_responsable_a_tous_les_droits_de_son_etablissement_jamais_de_la_societe`
- **Données de départ** : aides : `ouvrirUneSociete()`, `administrateur()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `DB::table('autorisations_societe')` ; `app(ModifierMembreAction::class)` ; `->handle($administrateur, $vendeur, RoleMagasin::Responsable)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => app(ModifierMembreAction::class)->handle($administrateur, $vendeur, RoleMagasin::Responsable), AuthorizationException::class)
3. $this->assertSame(RoleMagasin::Vendeur, Affectation::query()->where('user_id', $vendeur->id)->sole()->role)
4. $this->assertNull(Affectation::query()->where('user_id', $vendeur->id)->sole()->nomme_par)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_auteur_suspendu_pendant_sa_requete_ne_modifie_aucun_compte`

- **Ligne** : 112
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/PorteeDUnAdministrateurTest` · `test_compte_qui_n_est_pas_administrateur`
- **Données de départ** : aides : `ouvrirUneSociete()`, `responsable()`, `membre()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ChangerStatutCompteAction::class)` ; `app(RedonnerLAccesAction::class)` ; `->handle($instanceDeLaRequete, $vendeur, false)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertTrue($instanceDeLaRequete->estActif())
3. $this->assertThrows(fn () => app(ChangerStatutCompteAction::class)->suspendre($instanceDeLaRequete, $vendeur), AuthorizationException::class)
4. $this->assertThrows(fn () => app(ChangerStatutCompteAction::class)->retirer($instanceDeLaRequete, $vendeur), AuthorizationException::class)
5. $this->assertThrows(fn () => app(RedonnerLAccesAction::class)->handle($instanceDeLaRequete, $vendeur, false), AuthorizationException::class)
6. $this->assertSame(StatutCompte::Actif, $vendeur->refresh()->statut)
7. $this->assertSame(1, Affectation::query()->where('user_id', $vendeur->id)->count())
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_compte_suspendu_par_le_proprietaire_ne_se_retire_pas_par_un_autre`

- **Ligne** : 137
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/PorteeDUnAdministrateurTest` · `test_seul_le_proprietaire_change_la_portee`
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()`, `responsable()`, `administrateur()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerMembreAction::class)` ; `->handle($administrateur, $magasin, ['name' => 'Nina'], RoleMagasin::Responsable)` ; `app(ChangerStatutCompteAction::class)` ; `app(AnnulerUneNominationAction::class)` ; `->handle($administrateur, $nomination)` ; `->handle($proprietaire, $nomination)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows($geste, AuthorizationException::class, PorteeDesDroits::REFUS)
3. $this->assertSame(StatutCompte::Suspendu, $compte->refresh()->statut)
4. $this->assertSame(1, Affectation::query()->where('user_id', $compte->id)->count())
5. Mail::assertNothingOutgoing()
6. $this->assertSame(StatutCompte::Retire, $nomme->refresh()->statut)
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_decisions_du_proprietaire_tiennent_apres_la_transmission_de_la_propriete`

- **Ligne** : 176
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/PorteeDUnAdministrateurTest` · `test_seul_le_proprietaire_change_la_portee`
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()`, `responsable()`, `administrateurPretAReprendre()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ChangerStatutCompteAction::class)` ; `$this->demanderLaTransmission($proprietaire, $successeur)` ; `app(AccepterLaTransmissionDeLaProprieteAction::class)` ; `->handle($successeur, $jeton, self::MOT_DE_PASSE_CHOISI)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows($geste, AuthorizationException::class, PorteeDesDroits::REFUS)
3. $this->assertSame([StatutCompte::Suspendu, StatutCompte::Retire], [$suspendu->refresh()->statut, $retire->refresh()->statut])
4. $this->assertSame([StatutCompte::Actif, StatutCompte::Actif], [$suspendu->refresh()->statut, $retire->refresh()->statut])
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_regles_de_la_matrice_sont_respectees_geste_par_geste`

- **Ligne** : 336
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/DroitsDesRolesTest` · `test_proprietaire_a_tous_les_droits_sous_les_regles_communes`
- **Données de départ** : préparation : DataProvider ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `poserLeContexteDuGeste()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->faire($geste, $auteur, $compte)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (76) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ PorteeDesDroitsTest::acteur() → PorteeDesDroitsTest::cabinet() → TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ PorteeDesDroitsTest::acteur() → PorteeDesDroitsTest::cabinet() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ PorteeDesDroitsTest::acteur() → PorteeDesDroitsTest::collaborateurQuiSuitM() → PorteeDesDroitsTest::cabinet() → TestCase::ouvrirUnCabinet()
5. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ PorteeDesDroitsTest::acteur() → PorteeDesDroitsTest::collaborateurQuiSuitM() → PorteeDesDroitsTest::cabinet() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
6. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ PorteeDesDroitsTest::acteur() → PorteeDesDroitsTest::collaborateurQuiSuitM() → PorteeDesDroitsTest::cabinet() → TestCase::ouvrirUnCabinet()
7. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ PorteeDesDroitsTest::acteur() → PorteeDesDroitsTest::collaborateurQuiSuitM() → PorteeDesDroitsTest::cabinet() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
8. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ PorteeDesDroitsTest::cible() → PorteeDesDroitsTest::acteur() → PorteeDesDroitsTest::cabinet() → TestCase::ouvrirUnCabinet()
9. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ PorteeDesDroitsTest::cible() → PorteeDesDroitsTest::acteur() → PorteeDesDroitsTest::cabinet() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
10. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ PorteeDesDroitsTest::cible() → PorteeDesDroitsTest::acteur() → PorteeDesDroitsTest::collaborateurQuiSuitM() → PorteeDesDroitsTest::cabinet() → TestCase::ouvrirUnCabinet()
11. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ PorteeDesDroitsTest::cible() → PorteeDesDroitsTest::acteur() → PorteeDesDroitsTest::collaborateurQuiSuitM() → PorteeDesDroitsTest::cabinet() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
12. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ PorteeDesDroitsTest::cible() → PorteeDesDroitsTest::acteur() → PorteeDesDroitsTest::collaborateurQuiSuitM() → PorteeDesDroitsTest::cabinet() → TestCase::ouvrirUnCabinet()
13. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ PorteeDesDroitsTest::cible() → PorteeDesDroitsTest::acteur() → PorteeDesDroitsTest::collaborateurQuiSuitM() → PorteeDesDroitsTest::cabinet() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
14. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ PorteeDesDroitsTest::cible() → PorteeDesDroitsTest::collaborateurPretAReprendre() → PorteeDesDroitsTest::collaborateurQuiSuitM() → PorteeDesDroitsTest::cabinet() → TestCase::ouvrirUnCabinet()
15. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ PorteeDesDroitsTest::cible() → PorteeDesDroitsTest::collaborateurPretAReprendre() → PorteeDesDroitsTest::collaborateurQuiSuitM() → PorteeDesDroitsTest::cabinet() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
16. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ PorteeDesDroitsTest::cible() → PorteeDesDroitsTest::collaborateurQuiSuitM() → PorteeDesDroitsTest::cabinet() → TestCase::ouvrirUnCabinet()
17. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ PorteeDesDroitsTest::cible() → PorteeDesDroitsTest::collaborateurQuiSuitM() → PorteeDesDroitsTest::cabinet() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
18. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ PorteeDesDroitsTest::cible() → PorteeDesDroitsTest::acteur() → PorteeDesDroitsTest::cabinet() → TestCase::ouvrirUnCabinet()
19. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ PorteeDesDroitsTest::cible() → PorteeDesDroitsTest::acteur() → PorteeDesDroitsTest::cabinet() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
20. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ PorteeDesDroitsTest::cible() → PorteeDesDroitsTest::acteur() → PorteeDesDroitsTest::collaborateurQuiSuitM() → PorteeDesDroitsTest::cabinet() → TestCase::ouvrirUnCabinet()
21. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ PorteeDesDroitsTest::cible() → PorteeDesDroitsTest::acteur() → PorteeDesDroitsTest::collaborateurQuiSuitM() → PorteeDesDroitsTest::cabinet() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
22. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ PorteeDesDroitsTest::cible() → PorteeDesDroitsTest::acteur() → PorteeDesDroitsTest::collaborateurQuiSuitM() → PorteeDesDroitsTest::cabinet() → TestCase::ouvrirUnCabinet()
23. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ PorteeDesDroitsTest::cible() → PorteeDesDroitsTest::acteur() → PorteeDesDroitsTest::collaborateurQuiSuitM() → PorteeDesDroitsTest::cabinet() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
24. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ PorteeDesDroitsTest::cible() → PorteeDesDroitsTest::acteur() → PorteeDesDroitsTest::cabinet() → TestCase::ouvrirUnCabinet()
25. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ PorteeDesDroitsTest::cible() → PorteeDesDroitsTest::acteur() → PorteeDesDroitsTest::cabinet() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
26. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ PorteeDesDroitsTest::cible() → PorteeDesDroitsTest::acteur() → PorteeDesDroitsTest::collaborateurQuiSuitM() → PorteeDesDroitsTest::cabinet() → TestCase::ouvrirUnCabinet()
27. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ PorteeDesDroitsTest::cible() → PorteeDesDroitsTest::acteur() → PorteeDesDroitsTest::collaborateurQuiSuitM() → PorteeDesDroitsTest::cabinet() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
28. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ PorteeDesDroitsTest::cible() → PorteeDesDroitsTest::acteur() → PorteeDesDroitsTest::collaborateurQuiSuitM() → PorteeDesDroitsTest::cabinet() → TestCase::ouvrirUnCabinet()
29. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ PorteeDesDroitsTest::cible() → PorteeDesDroitsTest::acteur() → PorteeDesDroitsTest::collaborateurQuiSuitM() → PorteeDesDroitsTest::cabinet() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
30. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ PorteeDesDroitsTest::cible() → PorteeDesDroitsTest::acteur() → PorteeDesDroitsTest::cabinet() → TestCase::ouvrirUnCabinet()
31. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ PorteeDesDroitsTest::cible() → PorteeDesDroitsTest::acteur() → PorteeDesDroitsTest::cabinet() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
32. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ PorteeDesDroitsTest::cible() → PorteeDesDroitsTest::acteur() → PorteeDesDroitsTest::collaborateurQuiSuitM() → PorteeDesDroitsTest::cabinet() → TestCase::ouvrirUnCabinet()
33. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ PorteeDesDroitsTest::cible() → PorteeDesDroitsTest::acteur() → PorteeDesDroitsTest::collaborateurQuiSuitM() → PorteeDesDroitsTest::cabinet() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
34. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ PorteeDesDroitsTest::cible() → PorteeDesDroitsTest::acteur() → PorteeDesDroitsTest::collaborateurQuiSuitM() → PorteeDesDroitsTest::cabinet() → TestCase::ouvrirUnCabinet()
35. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ PorteeDesDroitsTest::cible() → PorteeDesDroitsTest::acteur() → PorteeDesDroitsTest::collaborateurQuiSuitM() → PorteeDesDroitsTest::cabinet() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
36. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ PorteeDesDroitsTest::cible() → PorteeDesDroitsTest::acteur() → PorteeDesDroitsTest::cabinet() → TestCase::ouvrirUnCabinet()
37. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ PorteeDesDroitsTest::cible() → PorteeDesDroitsTest::acteur() → PorteeDesDroitsTest::cabinet() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
38. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ PorteeDesDroitsTest::cible() → PorteeDesDroitsTest::acteur() → PorteeDesDroitsTest::collaborateurQuiSuitM() → PorteeDesDroitsTest::cabinet() → TestCase::ouvrirUnCabinet()
39. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ PorteeDesDroitsTest::cible() → PorteeDesDroitsTest::acteur() → PorteeDesDroitsTest::collaborateurQuiSuitM() → PorteeDesDroitsTest::cabinet() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
40. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ PorteeDesDroitsTest::cible() → PorteeDesDroitsTest::acteur() → PorteeDesDroitsTest::collaborateurQuiSuitM() → PorteeDesDroitsTest::cabinet() → TestCase::ouvrirUnCabinet()
41. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ PorteeDesDroitsTest::cible() → PorteeDesDroitsTest::acteur() → PorteeDesDroitsTest::collaborateurQuiSuitM() → PorteeDesDroitsTest::cabinet() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
42. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ PorteeDesDroitsTest::cible() → PorteeDesDroitsTest::acteur() → PorteeDesDroitsTest::cabinet() → TestCase::ouvrirUnCabinet()
43. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ PorteeDesDroitsTest::cible() → PorteeDesDroitsTest::acteur() → PorteeDesDroitsTest::cabinet() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
44. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ PorteeDesDroitsTest::cible() → PorteeDesDroitsTest::acteur() → PorteeDesDroitsTest::collaborateurQuiSuitM() → PorteeDesDroitsTest::cabinet() → TestCase::ouvrirUnCabinet()
45. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ PorteeDesDroitsTest::cible() → PorteeDesDroitsTest::acteur() → PorteeDesDroitsTest::collaborateurQuiSuitM() → PorteeDesDroitsTest::cabinet() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
46. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ PorteeDesDroitsTest::cible() → PorteeDesDroitsTest::acteur() → PorteeDesDroitsTest::collaborateurQuiSuitM() → PorteeDesDroitsTest::cabinet() → TestCase::ouvrirUnCabinet()
47. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ PorteeDesDroitsTest::cible() → PorteeDesDroitsTest::acteur() → PorteeDesDroitsTest::collaborateurQuiSuitM() → PorteeDesDroitsTest::cabinet() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
48. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ PorteeDesDroitsTest::cible() → PorteeDesDroitsTest::poserLeContexteDuGeste() → PorteeDesDroitsTest::cabinet() → TestCase::ouvrirUnCabinet()
49. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ PorteeDesDroitsTest::cible() → PorteeDesDroitsTest::poserLeContexteDuGeste() → PorteeDesDroitsTest::cabinet() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
50. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ PorteeDesDroitsTest::poserLeContexteDuGeste() → PorteeDesDroitsTest::cabinet() → TestCase::ouvrirUnCabinet()
51. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ PorteeDesDroitsTest::poserLeContexteDuGeste() → PorteeDesDroitsTest::cabinet() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
52. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ PorteeDesDroitsTest::acteur() → PorteeDesDroitsTest::cabinet() → TestCase::ouvrirUnCabinet()
53. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ PorteeDesDroitsTest::acteur() → PorteeDesDroitsTest::cabinet() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
54. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ PorteeDesDroitsTest::acteur() → PorteeDesDroitsTest::collaborateurQuiSuitM() → PorteeDesDroitsTest::cabinet() → TestCase::ouvrirUnCabinet()
55. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ PorteeDesDroitsTest::acteur() → PorteeDesDroitsTest::collaborateurQuiSuitM() → PorteeDesDroitsTest::cabinet() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
56. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ PorteeDesDroitsTest::acteur() → PorteeDesDroitsTest::collaborateurQuiSuitM() → PorteeDesDroitsTest::cabinet() → TestCase::ouvrirUnCabinet()
57. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ PorteeDesDroitsTest::acteur() → PorteeDesDroitsTest::collaborateurQuiSuitM() → PorteeDesDroitsTest::cabinet() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
58. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ PorteeDesDroitsTest::faire() → PorteeDesDroitsTest::cabinet() → TestCase::ouvrirUnCabinet()
59. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ PorteeDesDroitsTest::faire() → PorteeDesDroitsTest::cabinet() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
60. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ PorteeDesDroitsTest::faire() → PorteeDesDroitsTest::secondCollaborateur() → PorteeDesDroitsTest::cabinet() → TestCase::ouvrirUnCabinet()
61. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ PorteeDesDroitsTest::faire() → PorteeDesDroitsTest::secondCollaborateur() → PorteeDesDroitsTest::cabinet() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
62. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ PorteeDesDroitsTest::faire() → PorteeDesDroitsTest::secondCollaborateur() → PorteeDesDroitsTest::poserLeContexteDuGeste() → PorteeDesDroitsTest::cabinet() → TestCase::ouvrirUnCabinet()
63. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ PorteeDesDroitsTest::faire() → PorteeDesDroitsTest::secondCollaborateur() → PorteeDesDroitsTest::poserLeContexteDuGeste() → PorteeDesDroitsTest::cabinet() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
64. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ PorteeDesDroitsTest::faire() → PorteeDesDroitsTest::secondCollaborateur() → PorteeDesDroitsTest::acteur() → PorteeDesDroitsTest::cabinet() → TestCase::ouvrirUnCabinet()
65. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ PorteeDesDroitsTest::faire() → PorteeDesDroitsTest::secondCollaborateur() → PorteeDesDroitsTest::acteur() → PorteeDesDroitsTest::cabinet() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
66. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ PorteeDesDroitsTest::faire() → PorteeDesDroitsTest::secondCollaborateur() → PorteeDesDroitsTest::acteur() → PorteeDesDroitsTest::collaborateurQuiSuitM() → PorteeDesDroitsTest::cabinet() → TestCase::ouvrirUnCabinet()
67. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ PorteeDesDroitsTest::faire() → PorteeDesDroitsTest::secondCollaborateur() → PorteeDesDroitsTest::acteur() → PorteeDesDroitsTest::collaborateurQuiSuitM() → PorteeDesDroitsTest::cabinet() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
68. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ PorteeDesDroitsTest::faire() → PorteeDesDroitsTest::secondCollaborateur() → PorteeDesDroitsTest::acteur() → PorteeDesDroitsTest::collaborateurQuiSuitM() → PorteeDesDroitsTest::cabinet() → TestCase::ouvrirUnCabinet()
69. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ PorteeDesDroitsTest::faire() → PorteeDesDroitsTest::secondCollaborateur() → PorteeDesDroitsTest::acteur() → PorteeDesDroitsTest::collaborateurQuiSuitM() → PorteeDesDroitsTest::cabinet() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
70. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ PorteeDesDroitsTest::faire() → PorteeDesDroitsTest::secondCollaborateur() → PorteeDesDroitsTest::cabinet() → TestCase::ouvrirUnCabinet()
71. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ PorteeDesDroitsTest::faire() → PorteeDesDroitsTest::secondCollaborateur() → PorteeDesDroitsTest::cabinet() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
72. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ PorteeDesDroitsTest::faire() → PorteeDesDroitsTest::cabinet() → TestCase::ouvrirUnCabinet()
73. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ PorteeDesDroitsTest::faire() → PorteeDesDroitsTest::cabinet() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
74. $this->assertSame($attendu, $reussi)
75. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
76. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
