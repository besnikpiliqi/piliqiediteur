# `tests/Feature/Cabinets/CabinetInscriptionTest.php`

- **Sort du fichier** : adapter
- **Module** : 13 (10)
- **Objet** : Cabinets, leur équipe et le lien avec le client.
- **Tests** : 10 ; **assertions** (développées dans les aides) : 101 ; sorts : adapter 9, garder 1

## `test_un_cabinet_inscrit_a_sa_ligne_cabinets_avec_le_code_lu_et_son_activite_controlee`

- **Ligne** : 57
- **Sort** : adapter
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : aides : `inscrireUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-10-05 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(RepertoireSirene::class)`.
- **Ce qui change** :
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertSame(['69.20Z', 'NAFRev2'], [$verification->code_activite, $verification->nomenclature_activite])
2. $this->assertSame($enUtc($attendu), $obtenu === null ? null : $enUtc($obtenu), $message) ⟵ TestCase::assertMemeInstant()
3. $this->assertMemeInstant(self::aParis('2026-10-05 10:00:00'), $verification->activite_controlee_le)
4. $this->assertSame([null, null, null], [$verification->ordre_verifie_le, $verification->ordre_demande_le, $verification->numero_ordre])
5. $this->assertSame(['code_activite' => '69.20Z', 'nomenclature' => 'NAFRev2', 'resultat' => 'concluant'], $controle->nouvelles_valeurs)
6. $this->assertSame('inscription', $inscrite->nouvelles_valeurs['origine'])
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_nomenclature_inconnue_laisse_l_activite_a_controler_par_l_editeur`

- **Ligne** : 79
- **Sort** : adapter
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : aides : `inscrireUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(RepertoireSirene::class)` ; `$this->saisirLeCodeDuCourrier($cabinet)` ; `$this->artisan('editeur:cabinet:verifier-ordre', [ 'societe' => (string) $cabinet->id, '--numero' => '75-01234', '--conseil' => 'Île-de-France', '--a…`.
- **Ce qui change** :
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (12) :

~~~~~
1. $this->assertSame(['69.20', 'NAF2025', null], [$verification->code_activite, $verification->nomenclature_activite, $verification->activite_controlee_le])
2. $this->assertSame('a_controler', $this->entreesDAudit($cabinet, ActionAuditee::ActiviteDuCabinetControlee)[0]->nouvelles_valeurs['resultat'])
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. $this->assertFalse($cabinet->fresh()->estUnCabinetVerifie())
5. ->expectsQuestion('Nom de l\'opérateur', 'alice')
6. ->expectsQuestion('Secret de l\'opérateur', 'secret-d-alice')
7. ->assertSuccessful()
8. $this->assertNotNull($cabinet->cabinet()->sole()->activite_controlee_le)
9. $this->assertSame(['a_controler', 'controle_par_l_editeur'], array_map(fn ($entree): string => $entree->nouvelles_valeurs['resultat'], $this->entreesDAudit($cabinet, ActionAuditee::ActiviteDuCabinetControlee)))
10. $this->assertTrue($cabinet->fresh()->estUnCabinetVerifie())
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_societe_qui_n_est_pas_un_cabinet_n_a_jamais_de_ligne_cabinets`

- **Ligne** : 123
- **Sort** : adapter
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : préparation : DataProvider ; aides : `inscrireUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `DB::table('cabinets')`.
- **Ce qui change** :
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertSame(0, DB::table('cabinets')->count())
2. $this->assertSame([], $this->entreesDAudit($societe, ActionAuditee::ActiviteDuCabinetControlee))
3. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('cabinets')->insert(['societe_id' => $societe->id, 'created_at' => now(), 'updated_at' => now()])), QueryException::class, 'seul un cabinet d\'expertise comptable a une vérification de cabinet')
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_lien_d_une_societe_vers_l_inscription_preselectionne_le_cabinet`

- **Ligne** : 138
- **Sort** : adapter
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `ADRESSE`.
- **Geste** : `app(RepertoireSirene::class)` ; `Livewire::test(InscriptionSociete::class)` ; `->fillForm([ 'siren' => FauxRepertoireSirene::SIREN_CABINET, 'email' => self::ADRESSE, 'password' => self::MOT_DE_PASSE_CHOISI, 'passwordConfirmation…` ; `->call('register')` ; `$this->get($mail->lien)`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (8) :

~~~~~
1. ->assertSet('data.type_activite', null)
2. ->assertSet('data.type_activite', TypeDActivite::Cabinet->value)
3. ->assertOk()
4. ->assertSee('name="type_activite"', false)
5. ->assertSee('name="choix_definitif"', false)
6. ->assertSeeText([TypeDActivite::Commerce->getLabel(), TypeDActivite::Services->getLabel(), TypeDActivite::Cabinet->getLabel()])
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_proprietaire_d_un_cabinet_arrive_dans_l_espace_du_cabinet_et_jamais_dans_l_espace_societe`

- **Ligne** : 170
- **Sort** : adapter
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : aides : `proprietaireDuCabinet()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `ADRESSE`.
- **Geste** : `app(RepertoireSirene::class)` ; `Livewire::test(InscriptionSociete::class)` ; `->fillForm([ 'siren' => FauxRepertoireSirene::SIREN_CABINET, 'type_activite' => TypeDActivite::Cabinet->value, 'email' => self::ADRESSE, 'password' =…` ; `->call('register')` ; `$this->post(Mail::sent(DemandeInscriptionMail::class)->sole()->lien, ['type_activite' => TypeDActivite::Cabinet->value, 'choix_definitif' => '1'])` ; `$this->get(TableauDeBordDuCabinet::getUrl(panel: 'cabinet', tenant: $cabinet))` ; `$this->get(TableauDeBord::getUrl(panel: 'societe', tenant: $cabinet))` ; `$this->get(route('filament.app.tenant'))`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (11) :

~~~~~
1. $reponse->assertRedirect(TableauDeBordDuCabinet::getUrl(panel: 'cabinet', tenant: $cabinet))
2. $this->assertAuthenticatedAs($proprietaire)
3. $this->assertSame([true, false, true], [$proprietaire->canAccessPanel(Filament::getPanel('cabinet')), $proprietaire->canAccessPanel(Filament::getPanel('societe')), $proprietaire->canAccessPanel(Filament::getPanel('app')),])
4. $this->assertSame([$cabinet->id], $proprietaire->getTenants(Filament::getPanel('cabinet'))->modelKeys())
5. $this->assertSame([], $proprietaire->getTenants(Filament::getPanel('societe'))->modelKeys())
6. ->assertOk()
7. ->assertSeeText([TableauDeBordDuCabinet::ETAPE_CODE_DU_COURRIER, TableauDeBordDuCabinet::ETAPE_ORDRE, 'Propriétaire du cabinet'])
8. ->assertRedirect(TableauDeBordDuCabinet::getUrl(panel: 'cabinet', tenant: $cabinet))
9. ->assertRedirect(TableauDeBordDuCabinet::getUrl(panel: 'cabinet', tenant: $cabinet))
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_apres_la_saisie_du_code_le_proprietaire_d_un_cabinet_arrive_dans_l_espace_du_cabinet_avec_l_avis_de_son_adresse`

- **Ligne** : 212
- **Sort** : adapter
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : aides : `inscrireUneSociete()`, `proprietaireDuCabinet()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `ADRESSE`.
- **Geste** : `app(RepertoireSirene::class)` ; `app(TenantContext::class)` ; `$this->post(route('code.saisir'), ['siren' => $cabinet->siren, 'code' => $code, 'email' => self::ADRESSE, 'password' => self::MOT_DE_PASSE_CHOISI, 'p…` ; `$this->get(TableauDeBordDuCabinet::getUrl(panel: 'cabinet', tenant: $cabinet))`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (10) :

~~~~~
1. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::codeDuCourrier()
2. $reponse->assertRedirect(TableauDeBordDuCabinet::getUrl(panel: 'cabinet', tenant: $cabinet))
3. ->assertHeader('Referrer-Policy', 'no-referrer')
4. $this->assertAuthenticatedAs($proprietaire)
5. $this->assertSame('Confirmez votre adresse de connexion', $avis['title'])
6. $this->assertStringContainsString(self::ADRESSE, $avis['body'])
7. $this->assertStringContainsString((string) $proprietaire->identifiantDeConnexion(), $avis['body'])
8. ->assertOk()
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_reverification_mensuelle_relit_l_activite_d_un_cabinet_et_alerte_sans_rien_bloquer`

- **Ligne** : 237
- **Sort** : garder
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : aides : `ouvrirUnCabinet()`, `proprietaireDuCabinet()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(RepertoireSirene::class)` ; `app(ReverificationSirene::class)`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (7) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertTrue($cabinet->fresh()->estUnCabinetVerifie())
4. Mail::assertSent(AlerteEditeurMail::class, fn (AlerteEditeurMail $mail): bool => str_contains(implode(' ', $mail->lignes), '70.22Z'))
5. $this->assertContains('Le code d\'activité de votre cabinet au répertoire Sirene est désormais 70.22Z, et non plus 69.20Z (activités comptables). Vos ventes continuent ; l\'éditeur, prévenu, pourra vous contacter.', $this->proprietaireDuCabinet($cabinet)->notifications()->get()->pluck('data.body')->all(),)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_liste_d_etapes_du_cabinet_ne_parle_pas_de_magasins_et_finit_par_sa_demonstration`

- **Ligne** : 261
- **Sort** : adapter
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : aides : `inscrireUneSociete()`, `proprietaireDuCabinet()`, `ouvrirUnCabinet()`, `collaborateur()`, `lierLeCabinet()`, `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(RepertoireSirene::class)` ; `Livewire::test(TableauDeBordDuCabinet::class)` ; `$this->lierLeCabinet($verifie, $this->ouvrirUneSociete(['nom' => 'Boutique cliente']))` ; `$this->reglerLeSiteDeDemonstration()` ; `app(TenantContext::class)` ; `app(DemanderUneDemonstrationAction::class)` ; `->handle($this->proprietaireDuCabinet($verifie), null, null)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
  - A7 : le cabinet a ses propres établissements (`CLAUDE.md`, « Produit »).
  - A9 : la part du site de démonstration sort de l'assertion (`demonstration.md`).
- **Assertions** (16) :

~~~~~
1. $this->assertSame([TableauDeBordDuCabinet::ETAPE_CODE_DU_COURRIER, TableauDeBordDuCabinet::ETAPE_ACTIVITE, TableauDeBordDuCabinet::ETAPE_ORDRE, TableauDeBordDuCabinet::ETAPE_COLLABORATEURS, TableauDeBordDuCabinet::ETAPE_CLIENTS, CarteDeLaDemonstration::ETAPE], array_column($etapes, 'titre'))
2. $this->assertSame([false, true, false, false, false, false], array_column($etapes, 'faite'))
3. $this->assertSame('Votre cabinet attend le code de son courrier recommandé.', $tableau->instance()->etatDeLaVerification())
4. $this->assertStringNotContainsStringIgnoringCase('magasin', $texte)
5. $this->assertStringNotContainsStringIgnoringCase('société fictive', $texte)
6. $tableau->assertSeeText(TableauDeBordDuCabinet::ETAPE_ORDRE)
7. ->assertDontSeeText('magasin')
8. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
9. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
10. $this->assertTrue(Livewire::test(TableauDeBordDuCabinet::class)->instance()->resteDesEtapes())
11. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
12. $this->assertTrue(Livewire::test(TableauDeBordDuCabinet::class)->instance()->resteDesEtapes())
13. $this->assertFalse(Livewire::test(TableauDeBordDuCabinet::class)->instance()->resteDesEtapes())
14. $this->assertSame([], Livewire::test(TableauDeBordDuCabinet::class)->instance()->etapes())
15. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
16. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_verification_du_cabinet_rappelle_son_type_et_ne_parle_ni_de_magasins_ni_de_demonstration`

- **Ligne** : 305
- **Sort** : adapter
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : aides : `inscrireUneSociete()`, `proprietaireDuCabinet()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(RepertoireSirene::class)` ; `$this->get(VerificationDuCabinet::getUrl(panel: 'cabinet', tenant: $cabinet))` ; `app(TenantContext::class)` ; `app(CloreLInscriptionAction::class)` ; `$this->get(VerificationDuCabinet::getUrl(panel: 'cabinet', tenant: $close))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
  - A7 : le cabinet a ses propres établissements (`CLAUDE.md`, « Produit »).
  - A9 : la part du site de démonstration sort de l'assertion (`demonstration.md`).
- **Assertions** (13) :

~~~~~
1. ->assertOk()
2. ->assertSeeText([$rappel, 'Votre cabinet attend le code de son courrier recommandé.', 'Cabinet en attente du code de son courrier recommandé.', 'Le courrier recommandé', 'Code d\'activité', 'Inscription au tableau de l\'Ordre des experts-comptables'])
3. $this->assertStringNotContainsStringIgnoringCase('magasin', $texte) ⟵ CabinetInscriptionTest::assertSansMagasinNiDemonstration()
4. $this->assertStringNotContainsStringIgnoringCase('démonstration', $texte) ⟵ CabinetInscriptionTest::assertSansMagasinNiDemonstration()
5. $this->assertSansMagasinNiDemonstration($page->getContent())
6. ->assertOk()
7. ->assertSeeText('L\'inscription de votre cabinet est close (Refus de l\'éditeur) : son espace reste consultable, en lecture seule.')
8. ->assertDontSeeText($rappel)
9. $this->assertStringNotContainsStringIgnoringCase('magasin', $texte) ⟵ CabinetInscriptionTest::assertSansMagasinNiDemonstration()
10. $this->assertStringNotContainsStringIgnoringCase('démonstration', $texte) ⟵ CabinetInscriptionTest::assertSansMagasinNiDemonstration()
11. $this->assertSansMagasinNiDemonstration($page->getContent())
12. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
13. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_identite_du_cabinet_montre_son_type_sans_bloc_d_assurance`

- **Ligne** : 335
- **Sort** : adapter
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : aides : `ouvrirUnCabinet()`, `proprietaireDuCabinet()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->get(IdentiteDuCabinet::getUrl(panel: 'cabinet', tenant: $cabinet))` ; `Livewire::test(IdentiteDuCabinet::class)` ; `->fillForm(['assurance_assureur' => 'Mutuelle du Bâtiment', 'capital_social' => '5000', 'immatriculation' => 'RCS Paris'])` ; `->call('save')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (11) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. ->assertOk()
4. ->assertSeeText(['Identité du cabinet', 'Identité légale', 'Type d\'activité', TypeDActivite::Cabinet->getLabel(), (string) $cabinet->siren])
5. ->assertDontSeeText(['Assurance professionnelle', 'Assureur ou garant', 'pour facturer un professionnel'])
6. ->assertFormFieldIsHidden('assurance_assureur')
7. ->assertFormFieldDoesNotExist('type_activite')
8. ->assertHasNoFormErrors()
9. $this->assertSame(['immatriculation' => 'RCS Paris', 'assurance_assureur' => null, 'assurance_adresse' => null, 'assurance_contrat' => null, 'assurance_couverture' => null], $cabinet->fresh()->only(['immatriculation', ...ModifierIdentiteSocieteAction::CHAMPS_DE_L_ASSURANCE]))
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
