# `tests/Feature/Cabinets/AccepterLInvitationTest.php`

- **Sort du fichier** : adapter
- **Module** : 13 (27)
- **Objet** : Cabinets, leur équipe et le lien avec le client.
- **Tests** : 27 ; **assertions** (développées dans les aides) : 224 ; sorts : adapter 8, garder 18, retirer 1

## `test_accepter_l_invitation_cree_la_societe_validee_sans_courrier_avec_la_preuve_de_l_invitation_du_cabinet`

- **Ligne** : 63
- **Sort** : adapter
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : préparation : DataProvider ; aides : `ouvrirUnCabinet()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(RepertoireSirene::class)` ; `$this->inviterUneEntreprise($cabinet, $siren, 'dirigeant@entreprise.test')` ; `app(ServiceEnvoiRecommande::class)` ; `$this->accepterLInvitation($jeton, $type)`.
- **Ce qui change** :
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (17) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertSame([$type, $siren, 'dirigeant@entreprise.test', RoleSociete::Proprietaire, true], [$client->type_activite, $client->siren, $proprietaire->email, $proprietaire->role_societe, $client->estValidee()])
4. $this->assertNotNull($proprietaire->email_verified_at)
5. $this->assertSame(0, DB::table('codes_confirmation')->where('societe_id', $client->id)->count())
6. $this->assertSame($envoisAvant, count(app(ServiceEnvoiRecommande::class)->envois()))
7. $this->assertSame([$type->value, '47.42Z', 'invitation'], [$inscription->nouvelles_valeurs['type_activite'], $inscription->nouvelles_valeurs['code_activite'], $inscription->nouvelles_valeurs['origine']])
8. $this->assertSame(['invitation_cabinet', ['id' => $cabinet->id, 'raison_sociale' => $cabinet->raison_sociale, 'siren' => $cabinet->siren]], [$validation->nouvelles_valeurs['preuve'], $validation->nouvelles_valeurs['cabinet']])
9. $this->assertSame([EtatDuLien::Actif, OrigineDuLien::Invitation, $cabinet->id, $client->id], [$lien->etat, $lien->origine, (int) $lien->cabinet_id, (int) $lien->societe_id])
10. $this->assertSame(PermissionRegistry::parDefautDuCabinet($type), $lien->autorisations())
11. $this->assertSame([], array_intersect($lien->autorisations(), PermissionRegistry::articles()))
12. $this->assertSame(EtatInvitation::Acceptee, InvitationCabinet::query()->withoutGlobalScopes()->sole()->etat)
13. $this->assertCount(1, $this->entreesDAudit($cabinet, ActionAuditee::InvitationAcceptee))
14. $this->assertCount(1, $this->entreesDAudit($cabinet, ActionAuditee::LienActive))
15. $this->assertCount(1, $this->entreesDAudit($client, ActionAuditee::LienActive))
16. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
17. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_identite_de_la_societe_est_lue_au_registre_national_a_l_acceptation`

- **Ligne** : 109
- **Sort** : garder
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : préparation : DataProvider ; aides : `ouvrirUnCabinet()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->inviterUneEntreprise($cabinet, $siren, 'dirigeant@entreprise.test')` ; `$this->accepterLInvitation($jeton)`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (9) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertInstanceOf(FauxRne::class, $rne)
4. $this->assertSame(["ENTREPRISE {$siren}", FormeJuridique::Sas, '10000.00', 'RCS Paris', '1 RUE DE LA REPUBLIQUE', '75001', 'PARIS'], [$client->raison_sociale, $client->forme_juridique, (string) $client->capital_social, $client->immatriculation, $client->siege_adresse, $client->siege_code_postal, $client->siege_ville])
5. $this->assertSame(IdentifiantsInsee::numeroTvaPropose($siren), $client->numero_tva)
6. $this->assertSame($nomAttendu, $proprietaire->name)
7. $this->assertStringStartsWith($nomAttendu.', ', (string) $client->representant_legal)
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_registre_national_injoignable_refuse_l_acceptation_sans_rien_creer_et_l_invitation_reste_ouverte`

- **Ligne** : 127
- **Sort** : garder
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : aides : `ouvrirUnCabinet()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->inviterUneEntreprise($cabinet, SocieteFactory::sirenFictif(), 'dirigeant@entreprise.test')` ; `app(RegistreNationalDesEntreprises::class)` ; `$this->accepterLInvitation($jeton)`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (7) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertThrows(fn () => $this->accepterLInvitation($jeton), LogicException::class, AccepterLInvitationAction::MESSAGE_REGISTRE_INDISPONIBLE)
4. $this->assertSame($societes, Societe::query()->count())
5. $this->assertSame(EtatInvitation::Ouverte, InvitationCabinet::query()->withoutGlobalScopes()->sole()->etat)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_siren_inconnu_du_registre_ou_sans_representant_legal_s_accepte_avec_l_identite_du_repertoire_sirene`

- **Ligne** : 149
- **Sort** : garder
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : préparation : DataProvider ; aides : `ouvrirUnCabinet()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(RepertoireSirene::class)` ; `$this->inviterUneEntreprise($cabinet, $siren, 'dirigeant@entreprise.test')` ; `$this->accepterLInvitation($jeton)`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (9) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertTrue($client->estValidee())
4. $this->assertNull($client->representant_legal)
5. $this->assertSame('BOULANGERIE DU PORT', $proprietaire->name)
6. $this->assertSame($inconnu ? 'BOULANGERIE DU PORT' : "ENTREPRISE {$siren}", $client->raison_sociale)
7. $this->assertSame(EtatDuLien::Actif, LienCabinet::query()->withoutGlobalScopes()->sole()->etat)
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_nouveau_proprietaire_est_connecte_et_mene_a_l_espace_de_sa_societe`

- **Ligne** : 168
- **Sort** : adapter
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : aides : `ouvrirUnCabinet()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->inviterUneEntreprise($cabinet, SocieteFactory::sirenFictif(), 'dirigeant@entreprise.test')` ; `$this->post(route('cabinets.invitation.accepter', ['jeton' => $jeton]), [ 'password' => self::MOT_DE_PASSE_CHOISI, 'password_confirmation' => self::M…`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $reponse->assertRedirect(TableauDeBord::getUrl(panel: 'societe', tenant: $proprietaire->societe))
4. $this->assertAuthenticatedAs($proprietaire)
5. $this->assertNotNull($proprietaire->fresh()->derniere_connexion_le)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_lien_d_une_invitation_ne_sert_qu_une_fois`

- **Ligne** : 186
- **Sort** : garder
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : aides : `ouvrirUnCabinet()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->inviterUneEntreprise($cabinet, SocieteFactory::sirenFictif(), 'dirigeant@entreprise.test')` ; `$this->accepterLInvitation($jeton)`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (6) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertThrows(fn () => $this->accepterLInvitation($jeton), InvitationInvalideException::class, InvitationInvalideException::MESSAGE)
4. $this->assertSame(1, Societe::query()->where('siren', InvitationCabinet::query()->withoutGlobalScopes()->value('siren'))->count())
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_invitation_expiree_ou_retiree_ne_s_accepte_pas`

- **Ligne** : 196
- **Sort** : garder
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : aides : `ouvrirUnCabinet()`, `proprietaireDuCabinet()` ; horloge : `$this->travelTo(self::aParis('2026-10-12 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-19 10:00:01'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->inviterUneEntreprise($cabinet, SocieteFactory::sirenFictif(), 'a@b.test')` ; `$this->inviterUneEntreprise($cabinet, SocieteFactory::sirenFictif(), 'c@d.test')` ; `app(RetirerLInvitationAction::class)` ; `->handle($this->proprietaireDuCabinet($cabinet), InvitationCabinet::query()->withoutGlobalScopes()->where('email', 'c@d.test')->sole())` ; `$this->accepterLInvitation($jeton)`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (5) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertThrows(fn () => $this->accepterLInvitation($jeton), InvitationInvalideException::class, InvitationInvalideException::MESSAGE)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_adresse_deja_adresse_de_connexion_d_un_proprietaire_ne_s_accepte_pas_et_rien_n_est_cree`

- **Ligne** : 211
- **Sort** : garder
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : aides : `ouvrirUnCabinet()`, `proprietaireDe()`, `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->inviterUneEntreprise($cabinet, SocieteFactory::sirenFictif(), 'prise@exemple.test')` ; `$this->accepterLInvitation($jeton)`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (8) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
4. $this->assertThrows(fn () => $this->accepterLInvitation($jeton), LogicException::class, AccepterLInvitationAction::MESSAGE_ADRESSE_PRISE)
5. $this->assertSame($societes, Societe::query()->count())
6. $this->assertSame(EtatInvitation::Ouverte, InvitationCabinet::query()->withoutGlobalScopes()->sole()->etat)
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_formulaire_d_acceptation_demande_le_mot_de_passe_et_le_type_d_activite_sans_cabinet_avec_la_case_du_choix_definitif`

- **Ligne** : 224
- **Sort** : adapter
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : aides : `ouvrirUnCabinet()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->inviterUneEntreprise($cabinet, SocieteFactory::sirenFictif(), 'dirigeant@entreprise.test')` ; `$this->get(route('cabinets.invitation.afficher', ['jeton' => $jeton]))`.
- **Ce qui change** :
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (14) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. ->assertOk()
4. $page->assertSee('name="password"', false)
5. ->assertSee('name="password_confirmation"', false)
6. ->assertSee('name="choix_definitif"', false)
7. $page->assertSee('value="'.TypeDActivite::Commerce->value.'"', false)
8. ->assertSee('value="'.TypeDActivite::Services->value.'"', false)
9. $page->assertDontSee('value="'.TypeDActivite::Cabinet->value.'"', false)
10. ->assertDontSee('checked', false)
11. $page->assertSeeText([TypeDActivite::Commerce->aide(), TypeDActivite::Services->aide(), 'J\'ai compris que ce type d\'activité ne pourra plus changer.'])
12. $this->assertSame(['password', 'password_confirmation', 'type_activite', 'choix_definitif'], array_values(array_unique(array_filter(preg_match_all('/name="([a-z_]+)"/', $page->getContent(), $champs) ? array_diff($champs[1], ['_token', 'referrer', 'viewport']) : []))))
13. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
14. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_page_de_l_invitation_marque_d_un_asterisque_chaque_champ_obligatoire`

- **Ligne** : 243
- **Sort** : garder
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : aides : `ouvrirUnCabinet()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->inviterUneEntreprise($this->ouvrirUnCabinet(), SocieteFactory::sirenFictif(), 'dirigeant@entreprise.test')` ; `$this->get(route('cabinets.invitation.afficher', ['jeton' => $jeton]))`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (9) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. ->assertOk()
4. $this->assertMatchesRegularExpression('/'.preg_quote(e($libelle), '/').$asterisque.'/u', $html, "Le champ « {$libelle} » ne porte pas l'astérisque des champs obligatoires.") ⟵ TestCase::assertAsterisquesDesChamps()
5. $this->assertStringContainsString(e($libelle), $html, "Le champ « {$libelle} » n'est pas sur la page.") ⟵ TestCase::assertAsterisquesDesChamps()
6. $this->assertDoesNotMatchRegularExpression('/'.preg_quote(e($libelle), '/').$asterisque.'/u', $html, "Le champ facultatif « {$libelle} » porte l'astérisque des champs obligatoires.") ⟵ TestCase::assertAsterisquesDesChamps()
7. $this->assertAsterisquesDesChamps($page->getContent(), ['Votre mot de passe', 'Confirmez votre mot de passe', 'Votre activité', AccepterLInvitationDuCabinetController::CASE_DU_CHOIX_DEFINITIF])
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_acceptation_sans_type_avec_le_type_cabinet_ou_sans_la_case_ne_cree_rien`

- **Ligne** : 252
- **Sort** : adapter
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : aides : `ouvrirUnCabinet()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->inviterUneEntreprise($cabinet, SocieteFactory::sirenFictif(), 'dirigeant@entreprise.test')` ; `app(AccepterLInvitationAction::class)` ; `->handle($jeton, $donnees)`.
- **Ce qui change** :
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertThrows(fn () => app(AccepterLInvitationAction::class)->handle($jeton, $donnees), ValidationException::class)
4. $this->assertSame($societes, Societe::query()->count())
5. $this->assertSame(EtatInvitation::Ouverte, InvitationCabinet::query()->withoutGlobalScopes()->sole()->etat)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_formulaire_d_acceptation_refuse_se_reaffiche_avec_son_erreur_et_le_type_choisi`

- **Ligne** : 272
- **Sort** : adapter
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : aides : `ouvrirUnCabinet()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->inviterUneEntreprise($cabinet, SocieteFactory::sirenFictif(), 'dirigeant@entreprise.test')` ; `$this->post(route('cabinets.invitation.accepter', ['jeton' => $jeton]), [ 'password' => self::MOT_DE_PASSE_CHOISI, 'password_confirmation' => 'un-aut…`.
- **Ce qui change** :
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (10) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. ->assertOk()
4. ->assertSeeText('La confirmation du champ mot de passe ne correspond pas.')
5. ->assertSee('value="'.TypeDActivite::Services->value.'" checked', false)
6. $this->assertGuest()
7. $this->assertSame($societes, Societe::query()->count())
8. $this->assertSame(EtatInvitation::Ouverte, InvitationCabinet::query()->withoutGlobalScopes()->sole()->etat)
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_page_d_acceptation_montre_les_avertissements_du_code_lu_au_repertoire`

- **Ligne** : 306
- **Sort** : adapter
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : préparation : DataProvider ; aides : `ouvrirUnCabinet()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(RepertoireSirene::class)` ; `$this->inviterUneEntreprise($cabinet, $siren, 'dirigeant@entreprise.test')` ; `$this->get(route('cabinets.invitation.afficher', ['jeton' => $jeton]))`.
- **Ce qui change** :
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. ->assertOk()
4. $page->assertSeeText($avertissement)
5. ->assertSee('name="password"', false)
6. $page->assertDontSeeText('choisissez « '.TypeDActivite::Cabinet->getLabel().' »')
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_repertoire_injoignable_a_l_ouverture_du_lien_ne_montre_pas_le_formulaire`

- **Ligne** : 319
- **Sort** : garder
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : aides : `ouvrirUnCabinet()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->inviterUneEntreprise($cabinet, SocieteFactory::sirenFictif(), 'dirigeant@entreprise.test')` ; `app(RepertoireSirene::class)` ; `$this->get(route('cabinets.invitation.afficher', ['jeton' => $jeton]))`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (6) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. ->assertSeeText(AccepterLInvitationAction::MESSAGE_REPERTOIRE_INDISPONIBLE)
4. ->assertDontSee('name="password"', false)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_personne_invitee_refuse_l_invitation_et_le_cabinet_est_prevenu`

- **Ligne** : 330
- **Sort** : garder
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : aides : `ouvrirUnCabinet()`, `proprietaireDuCabinet()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->inviterUneEntreprise($cabinet, SocieteFactory::sirenFictif(), 'dirigeant@entreprise.test')` ; `$this->post(route('cabinets.invitation.refuser', ['jeton' => $jeton]))` ; `$this->accepterLInvitation($jeton)`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (14) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. ->assertOk()
4. ->assertSeeText('Vous avez refusé l\'invitation. Aucune société n\'a été créée.')
5. $this->assertSame(EtatInvitation::Refusee, $invitation->etat)
6. $this->assertNotNull($invitation->close_le)
7. $this->assertCount(1, $this->entreesDAudit($cabinet, ActionAuditee::InvitationRefusee))
8. $this->assertContains('Invitation refusée', $this->proprietaireDuCabinet($cabinet)->notifications()->get()->pluck('data.title')->all())
9. $this->assertSame($societes, Societe::query()->count())
10. ->assertStatus(410)
11. ->assertSeeText(InvitationInvalideException::MESSAGE)
12. $this->assertThrows(fn () => $this->accepterLInvitation($jeton), InvitationInvalideException::class)
13. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
14. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_personne_invitee_ne_laisse_aucune_trace_au_journal_du_cabinet`

- **Ligne** : 354
- **Sort** : adapter
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : aides : `ouvrirUnCabinet()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->inviterUneEntreprise($cabinet, SocieteFactory::sirenFictif(), 'refus@entreprise.test')` ; `$this->inviterUneEntreprise($cabinet, SocieteFactory::sirenFictif(), 'accord@entreprise.test')` ; `$this->post(route('cabinets.invitation.refuser', ['jeton' => $refusee]))` ; `$this->post(route('cabinets.invitation.accepter', ['jeton' => $acceptee]), [ 'password' => self::MOT_DE_PASSE_CHOISI, 'password_confirmation' => self…`.
- **Ce qui change** :
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (10) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. ->assertOk()
4. ->assertRedirect()
5. $this->assertCount(3, $entreesDuCabinet)
6. $this->assertSame(0, DB::table('traces_audit')->whereIn('entree_audit_id', $entreesDuCabinet)->count())
7. $this->assertSame(0, DB::table('traces_audit')->where('societe_id', $cabinet->id)->count())
8. $this->assertSame(['203.0.113.77', 'NavigateurDuClient/1.0', (int) $client->id], [$trace?->ip, $trace?->agent_utilisateur, (int) $trace?->societe_id])
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_entreprise_cessee_entre_l_invitation_et_l_acceptation_ne_s_accepte_pas`

- **Ligne** : 383
- **Sort** : garder
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : aides : `ouvrirUnCabinet()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->inviterUneEntreprise($cabinet, $siren, 'dirigeant@entreprise.test')` ; `app(RepertoireSirene::class)` ; `$this->accepterLInvitation($jeton)`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (6) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertThrows(fn () => $this->accepterLInvitation($jeton), LogicException::class, AccepterLInvitationAction::MESSAGE_ENTREPRISE_INACTIVE)
4. $this->assertSame($societes, Societe::query()->count())
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_cabinet_qui_n_est_plus_verifie_ne_fait_plus_accepter_ses_invitations`

- **Ligne** : 395
- **Sort** : garder
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : aides : `ouvrirUnCabinet()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->inviterUneEntreprise($cabinet, SocieteFactory::sirenFictif(), 'dirigeant@entreprise.test')` ; `$this->accepterLInvitation($jeton)`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (6) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertThrows(fn () => $this->accepterLInvitation($jeton), LogicException::class, AccepterLInvitationAction::MESSAGE_CABINET_NE_PEUT_PLUS)
4. $this->assertSame($societes, Societe::query()->count())
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_siren_inscrit_entre_temps_rend_l_invitation_caduque_et_previent_le_cabinet`

- **Ligne** : 406
- **Sort** : garder
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : aides : `ouvrirUnCabinet()`, `inscrireUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->inviterUneEntreprise($cabinet, $siren, 'dirigeant@entreprise.test')` ; `$this->accepterLInvitation($jeton)`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (8) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertThrows(fn () => $this->accepterLInvitation($jeton), LogicException::class, AccepterLInvitationAction::MESSAGE_SIREN_INSCRIT)
4. $this->assertSame(EtatInvitation::Caduque, InvitationCabinet::query()->withoutGlobalScopes()->sole()->etat)
5. $this->assertSame(['raison' => 'siren_pris', 'siren' => $siren], $this->entreesDAudit($cabinet, ActionAuditee::InvitationCaduque)[0]->nouvelles_valeurs)
6. $this->assertSame(1, Societe::query()->where('siren', $siren)->count())
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_acceptation_rend_caduques_les_invitations_des_autres_cabinets_pour_ce_siren`

- **Ligne** : 420
- **Sort** : garder
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : aides : `ouvrirUnCabinet()`, `inscrireUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->inviterUneEntreprise($premier, $siren, 'a@b.test')` ; `$this->inviterUneEntreprise($second, $siren, 'c@d.test')` ; `$this->accepterLInvitation($jeton)` ; `$this->inviterUneEntreprise($second, $autreSiren, 'e@f.test')` ; `$this->artisan('app:expirer-invitations-cabinets')`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (11) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
4. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
5. $this->assertSame(EtatInvitation::Caduque, InvitationCabinet::query()->withoutGlobalScopes()->where('societe_id', $second->id)->sole()->etat)
6. $this->assertCount(1, $this->entreesDAudit($second, ActionAuditee::InvitationCaduque))
7. $this->assertCount(0, $this->entreesDAudit($premier, ActionAuditee::InvitationCaduque))
8. ->assertSuccessful()
9. $this->assertSame(EtatInvitation::Caduque, InvitationCabinet::query()->withoutGlobalScopes()->where('siren', $autreSiren)->sole()->etat)
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_invitation_deja_close_quand_le_travail_la_relit_ne_devient_pas_caduque`

- **Ligne** : 447
- **Sort** : garder
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : aides : `ouvrirUnCabinet()`, `proprietaireDuCabinet()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->inviterUneEntreprise($cabinet, $siren, 'a@b.test')` ; `app(RetirerLInvitationAction::class)` ; `->handle($this->proprietaireDuCabinet($cabinet), $invitation)` ; `app(TenantContext::class)` ; `(new RendreCaduquesLesInvitationsDuSiren($siren, 0))`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (7) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertSame(EtatInvitation::Retiree, $invitation->fresh()->etat)
4. $this->assertSame([], $this->entreesDAudit($cabinet, ActionAuditee::InvitationCaduque))
5. $this->assertSame($avisAvant, $this->proprietaireDuCabinet($cabinet)->notifications()->count())
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_acceptation_d_une_societe_sans_magasin_ne_verrouille_aucun_registre_et_active_le_lien`

- **Ligne** : 464
- **Sort** : retirer
- **Module** : 13
- **Clé** : —
- **Données de départ** : aides : `ouvrirUnCabinet()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->inviterUneEntreprise($cabinet, SocieteFactory::sirenFictif(), 'dirigeant@entreprise.test')` ; `(new TeteRegistreFiscal)` ; `$this->accepterLInvitation($jeton)`.
- **Raison du retrait** : le test part d'une société inscrite sans aucun établissement : cet état n'existe plus (`societe-et-etablissements.md`, « Société et établissements » : « naît avec au moins un établissement (décision du 08/12/2026) » ; module 1, `tests/Feature/Inscription/PremierEtablissementTest` · `test_etablissements_choisis_a_l_inscription` (« au moins un »)).
- **Ce que les assertions deviennent** : l'inscription crée le ou les établissements cochés (module 1, `PremierEtablissementTest`) ; aucun écran ni aucune redirection « aucun établissement » ne sert à une société ; le cas réel qui reste, un compte sans établissement actif (tous fermés, ou aucun dans sa portée), est celui des tests « sans établissement actif ».
- **Assertions** (7) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertSame([], $verrous)
4. $this->assertSame(0, Societe::query()->findOrFail($proprietaire->societe_id)->magasins()->count())
5. $this->assertSame(EtatDuLien::Actif, LienCabinet::query()->withoutGlobalScopes()->sole()->etat)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_ouverture_du_lien_ne_change_rien`

- **Ligne** : 482
- **Sort** : garder
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : aides : `ouvrirUnCabinet()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->inviterUneEntreprise($cabinet, SocieteFactory::sirenFictif(), 'dirigeant@entreprise.test')` ; `$this->get(route('cabinets.invitation.afficher', ['jeton' => $jeton]))`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (7) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. ->assertOk()
4. ->assertOk()
5. $this->assertEquals($avant, [Societe::query()->count(), DB::table('invitations_cabinet')->get()->all(), DB::table('journal_audit')->count()])
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_proprietaire_valide_par_une_invitation_signe_les_attestations_a_la_main`

- **Ligne** : 494
- **Sort** : garder
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : aides : `ouvrirUnCabinet()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->accepterLInvitation($this->inviterUneEntreprise($cabinet, SocieteFactory::sirenFictif(), 'dirigeant@entreprise.test'))` ; `$this->inviterUneEntreprise($cabinet, SocieteFactory::sirenFictif(), 'dirigeant@entreprise.test')`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (6) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertNull($proprietaire->fresh()->code_du_courrier_saisi_le)
4. $this->assertFalse($proprietaire->fresh()->signeLesAttestationsDansLApplication())
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_societe_nee_d_une_invitation_ne_change_jamais_de_type`

- **Ligne** : 503
- **Sort** : adapter
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : aides : `ouvrirUnCabinet()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->accepterLInvitation($this->inviterUneEntreprise($cabinet, SocieteFactory::sirenFictif(), 'dirigeant@entreprise.test'), TypeDActivite::Services)` ; `$this->inviterUneEntreprise($cabinet, SocieteFactory::sirenFictif(), 'dirigeant@entreprise.test')` ; `DB::table('societes')` ; `(new Societe)`.
- **Ce qui change** :
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('societes')->where('id', $proprietaire->societe_id)->update(['type_activite' => TypeDActivite::Commerce->value])), QueryException::class)
4. $this->assertNotContains('type_activite', (new Societe)->getFillable())
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_page_d_acceptation_ne_montre_rien_d_un_autre_cabinet`

- **Ligne** : 512
- **Sort** : garder
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : aides : `ouvrirUnCabinet()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->inviterUneEntreprise($premier, $siren, 'a@b.test')` ; `$this->inviterUneEntreprise($second, $siren, 'c@d.test')` ; `$this->get(route('cabinets.invitation.afficher', ['jeton' => $jeton]))`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (9) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
4. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
5. ->assertOk()
6. ->assertSeeText((string) $premier->raison_sociale)
7. ->assertDontSeeText([(string) $second->raison_sociale, 'c@d.test'])
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_compte_ne_change_rien_a_l_invitation_avant_son_lien`

- **Ligne** : 526
- **Sort** : garder
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : aides : `ouvrirUnCabinet()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->inviterUneEntreprise($cabinet, SocieteFactory::sirenFictif(), 'dirigeant@entreprise.test')` ; `app(RefuserLInvitationAction::class)` ; `->handle($jeton)` ; `app(TenantContext::class)`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (5) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertSame(0, app(TenantContext::class)->runAsSociete($cabinet, fn (): int => LienCabinet::query()->duCabinet($cabinet)->count()))
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
