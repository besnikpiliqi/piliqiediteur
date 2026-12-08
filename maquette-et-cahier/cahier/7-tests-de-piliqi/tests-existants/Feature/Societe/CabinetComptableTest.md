# `tests/Feature/Societe/CabinetComptableTest.php`

- **Sort du fichier** : adapter
- **Module** : 13 (21)
- **Objet** : Page « Cabinet comptable » du client : désigner son cabinet, répondre aux demandes, régler le lien.
- **Tests** : 21 ; **assertions** (développées dans les aides) : 228 ; sorts : adapter 21

## `test_seul_le_proprietaire_ouvre_la_page_cabinet_comptable_et_la_page_de_rattachement`

- **Ligne** : 45
- **Sort** : adapter
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : aides : `ouvrirUnCabinet()`, `ouvrirUneSociete()`, `administrateur()`, `responsable()`, `proprietaireDuCabinet()`, `proprietaireDe()`, `inscrireUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($compte)` ; `$this->actingAs($this->proprietaireDe($magasin))` ; `$this->actingAs($close->proprietaire()->sole())`.
- **Geste** : `$this->demanderLeRattachement($cabinet, $magasin->societe, 'compta@cliente.test')` ; `$this->declarerSonExpertComptable($magasin, siren: '000000927')` ; `app(CloreLInscriptionAction::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (10) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
4. ->assertForbidden()
5. ->assertForbidden()
6. ->assertOk()
7. ->assertOk()
8. ->assertForbidden()
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_page_designe_repond_regle_et_met_fin_au_lien`

- **Ligne** : 69
- **Sort** : adapter
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : aides : `ouvrirUnCabinet()`, `ouvrirUneSociete()`, `proprietaireDe()`, `proprietaireDuCabinet()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->demanderLeRattachement($autreCabinet, $magasin->societe, 'compta@cliente.test')` ; `Livewire::test(CabinetComptable::class)` ; `->set('recherche', (string) $cabinet->siren)` ; `->callAction('demanderLeLien', arguments: ['uuid' => $cabinet->uuid])` ; `app(AccepterLaDemandeDeLienAction::class)` ; `->handle($this->proprietaireDuCabinet($cabinet), $designation)` ; `->set('data.consultations', [PermissionRegistry::FACTURE_VIEW])` ; `->set('data.achats', [PermissionRegistry::FACTURE_ACHAT_CREER])` ….
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (13) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
4. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
5. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
6. ->assertSee(RattachementDUnCabinet::getUrl(['lien' => $demandeRecue->uuid], panel: 'societe', tenant: $magasin->societe))
7. ->assertSeeText((string) $cabinet->raison_sociale)
8. $this->assertSame(EtatDuLien::DemandeParLeClient, $designation->etat)
9. $this->assertSame([PermissionRegistry::FACTURE_VIEW, PermissionRegistry::FACTURE_VIEW_TOUTES, PermissionRegistry::FACTURE_ACHAT_CREER], $designation->fresh()->autorisations())
10. $this->assertSame(EtatDuLien::Termine, $designation->fresh()->etat)
11. $this->assertNotNull($page)
12. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
13. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_page_retire_une_demande_de_lien_et_invite_l_expert_a_creer_son_espace`

- **Ligne** : 104
- **Sort** : adapter
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : aides : `ouvrirUnCabinet()`, `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `app(DesignerUnCabinetAction::class)` ; `->handle($this->proprietaireDe($magasin), $magasin->societe, $cabinet)` ; `Livewire::test(CabinetComptable::class)` ; `->callAction('retirerLaDemande', arguments: ['uuid' => $designation->uuid])` ; `->callAction('inviterSonExpert', ['email' => 'expert@cabinet.test'])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (10) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
4. ->assertNotified('Votre demande est retirée.')
5. ->assertHasNoActionErrors()
6. ->assertNotified('L\'invitation est envoyée.')
7. $this->assertSame(EtatDuLien::Retire, $designation->fresh()->etat)
8. Mail::assertSent(InvitationACreerUnEspaceMail::class, fn (InvitationACreerUnEspaceMail $mail): bool => $mail->hasTo('expert@cabinet.test'))
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_page_ne_propose_que_les_autorisations_du_cabinet_en_deux_groupes`

- **Ligne** : 124
- **Sort** : adapter
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : aides : `ouvrirUnCabinet()`, `ouvrirUneSociete()`, `lierLeCabinet()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->lierLeCabinet($cabinet, $magasin)` ; `Livewire::test(CabinetComptable::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
  - A8 : aucun compte d'un cabinet n'ouvre un établissement du client ; il lit dans le dossier du client (`cabinets.md`, 07/12/2026).
- **Assertions** (10) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
4. ->assertFormFieldIsVisible('consultations')
5. ->assertFormFieldIsVisible('achats')
6. ->assertSeeText(['Consulter', 'Achats et stock', CabinetComptable::TEXTE_JAMAIS])
7. $page->assertSeeHtml('value="'.$autorisation.'"')
8. $page->assertDontSeeHtml('value="'.$autorisation.'"')
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_proprietaire_choisit_les_magasins_que_voit_son_cabinet`

- **Ligne** : 147
- **Sort** : adapter
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : aides : `ouvrirUnCabinet()`, `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `lierLeCabinet()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->lierLeCabinet($cabinet, $lyon1)` ; `app(TenantContext::class)` ; `Livewire::test(CabinetComptable::class)` ; `->set('data.portee', CabinetComptable::SELECTION_DE_MAGASINS)` ; `->set('data.magasins', [])` ; `->callAction('enregistrerLesAutorisations')` ; `->set('data.magasins', [(string) $lyon2->id])` ; `->set('data.portee', CabinetComptable::TOUS_LES_MAGASINS)` ….
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A8 : aucun compte d'un cabinet n'ouvre un établissement du client ; il lit dans le dossier du client (`cabinets.md`, 07/12/2026).
- **Assertions** (17) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
4. ->assertSeeText(['Magasins que voit votre cabinet', 'Tous les magasins, présents et futurs'])
5. ->assertFormFieldIsHidden('magasins')
6. ->assertFormFieldIsVisible('magasins')
7. ->assertSeeText(['Lyon 1', 'Lyon 2'])
8. ->assertNotified(LienCabinet::MESSAGE_SELECTION_VIDE)
9. $this->assertTrue($lien->fresh()->tous_les_magasins)
10. $this->assertSame([false, [$lyon2->id]], [$lien->fresh()->tous_les_magasins, $lien->fresh()->magasinsChoisis()])
11. ->assertSet('data.portee', CabinetComptable::SELECTION_DE_MAGASINS)
12. ->assertSet('data.magasins', [(string) $lyon2->id])
13. $this->assertSame([true, []], [$lien->fresh()->tous_les_magasins, $lien->fresh()->magasinsChoisis()])
14. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
15. $this->assertSame([false, [$autre2->id]], [$demande->fresh()->tous_les_magasins, $demande->fresh()->magasinsChoisis()])
16. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
17. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_factures_et_les_clotures_n_ont_qu_une_case_pour_le_cabinet_qui_accorde_ou_retire_leur_paire`

- **Ligne** : 193
- **Sort** : adapter
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : aides : `ouvrirUnCabinet()`, `ouvrirUneSociete()`, `lierLeCabinet()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->lierLeCabinet($cabinet, $magasin)` ; `$this->demanderLeRattachement($cabinet, $autre, 'dirigeant@autre.test')` ; `$this->inviterUneEntreprise($cabinet, SocieteFactory::sirenFictif(), 'dirigeant@libre.test')` ; `$this->get(route('cabinets.invitation.afficher', ['jeton' => $jeton]))` ; `Livewire::test(RattachementDUnCabinet::class, ['lien' => $demande->uuid])` ; `->mountAction('accepterEnAjustant')` ; `Livewire::test(CabinetComptable::class)` ; `->set('data.consultations', [PermissionRegistry::CLIENT_VIEW, PermissionRegistry::CLOTURE_CAISSE_VIEW])` ….
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A8 : aucun compte d'un cabinet n'ouvre un établissement du client ; il lit dans le dossier du client (`cabinets.md`, 07/12/2026).
- **Assertions** (28) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
4. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
5. ->assertSeeInText($cases[0])
6. ->assertSeeInText($cases[1])
7. ->assertDontSeeInText($absents[0])
8. ->assertDontSeeInText($absents[1])
9. ->assertSeeInText($cases[0])
10. ->assertDontSeeInText($absents[0])
11. ->assertDontSeeInText($absents[1])
12. ->assertOk()
13. ->assertSeeText($cases)
14. ->assertDontSeeText($absents)
15. ->assertSeeText($cases)
16. ->assertDontSeeText($absents)
17. ->assertSeeHtml('value="'.PermissionRegistry::FACTURE_VIEW.'"')
18. ->assertDontSeeHtml('value="'.PermissionRegistry::FACTURE_VIEW_TOUTES.'"')
19. ->assertSeeText($cases)
20. ->assertDontSeeText($absents)
21. ->assertDontSeeHtml('value="'.PermissionRegistry::FACTURE_VIEW_TOUTES.'"')
22. ->assertDontSeeHtml('value="'.PermissionRegistry::CLOTURE_CAISSE_VIEW_TOUTES.'"')
23. $this->assertContains(PermissionRegistry::FACTURE_VIEW, $page->get('data.consultations'))
24. $this->assertNotContains(PermissionRegistry::FACTURE_VIEW_TOUTES, $page->get('data.consultations'))
25. $this->assertSame([PermissionRegistry::CLIENT_VIEW, PermissionRegistry::CLOTURE_CAISSE_VIEW, PermissionRegistry::CLOTURE_CAISSE_VIEW_TOUTES], $lien->fresh()->autorisations())
26. $this->assertSame([PermissionRegistry::FACTURE_VIEW, PermissionRegistry::FACTURE_VIEW_TOUTES], $lien->fresh()->autorisations())
27. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
28. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_requete_forgee_ne_designe_pas_une_societe_qui_n_est_pas_un_cabinet_ou_un_cabinet_non_verifie`

- **Ligne** : 230
- **Sort** : adapter
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : aides : `ouvrirUnCabinet()`, `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(CabinetComptable::class)` ; `->set('recherche', (string) $cible->siren)` ; `->callAction('demanderLeLien', arguments: ['uuid' => $cible->uuid])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
4. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
5. ->assertNotified()
6. $this->assertSame(0, LienCabinet::query()->withoutGlobalScopes()->count())
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_page_cabinet_comptable_d_une_societe_de_services_n_a_que_le_groupe_consulter`

- **Ligne** : 245
- **Sort** : adapter
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : aides : `ouvrirUnCabinet()`, `ouvrirUneSociete()`, `lierLeCabinet()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->lierLeCabinet($cabinet, $magasin)` ; `Livewire::test(CabinetComptable::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
  - A8 : aucun compte d'un cabinet n'ouvre un établissement du client ; il lit dans le dossier du client (`cabinets.md`, 07/12/2026).
- **Assertions** (8) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
4. ->assertFormFieldIsVisible('consultations')
5. ->assertFormFieldIsHidden('achats')
6. ->assertDontSeeText('Achats et stock')
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_proprietaire_declare_son_expert_comptable_depuis_la_page_et_lit_son_identifiant`

- **Ligne** : 255
- **Sort** : adapter
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-11-05 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(RepertoireSirene::class)` ; `Livewire::test(CabinetComptable::class)` ; `->mountAction('declarer')` ; `->callMountedAction()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (13) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertSeeText(CabinetComptable::TEXTE_DE_LA_DECLARATION)
3. ->assertNotified('Les deux adresses ne sont pas les mêmes.')
4. ->assertActionMounted('declarer')
5. ->assertActionMounted(['declarer', 'confirmerLaDeclaration'])
6. ->assertSeeHtml('<strong>marc.petit@petit-associes.test</strong>')
7. ->assertHasNoActionErrors()
8. $this->assertSame('Marc Petit', $marc->name)
9. ->assertSeeText(['Votre expert-comptable (sans espace', 'CABINET PETIT ET ASSOCIES', 'Marc Petit', (string) $marc->identifiantDeConnexion(), 'Lien valable jusqu\'au 12/11/2026 à 10:00', CabinetComptable::TEXTE_EN_ATTENTE])
10. ->assertActionVisible('ajouterUnePersonne')
11. ->assertActionHasLabel('mettreFin', 'Retirer votre expert-comptable')
12. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
13. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_societe_qui_attend_son_code_lit_pourquoi_elle_ne_declare_pas_et_peut_designer_ou_inviter`

- **Ligne** : 292
- **Sort** : adapter
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : aides : `inscrireUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(CabinetComptable::class)`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. ->assertSeeText(DeclarerSonExpertComptableAction::MESSAGE_SOCIETE_NON_VALIDEE)
2. ->assertActionHidden('declarer')
3. ->assertActionVisible('inviterSonExpert')
4. ->assertSeeText('Désigner votre cabinet')
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_proprietaire_ajoute_une_personne_et_retire_son_expert_comptable_depuis_la_page`

- **Ligne** : 305
- **Sort** : adapter
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->declarerSonExpertComptable($magasin)` ; `Livewire::test(CabinetComptable::class)` ; `->callAction('ajouterUnePersonne', ['name' => 'Sophie Lenoir', 'email' => 'sophie.lenoir@petit-associes.test', 'email_confirmation' => 'sophie.lenoir…` ; `->callMountedAction()` ; `->callAction('mettreFin')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (13) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertActionMounted(['ajouterUnePersonne', 'confirmerLAjout'])
3. ->assertSeeHtml('<strong>sophie.lenoir@petit-associes.test</strong>')
4. ->assertHasNoActionErrors()
5. ->assertNotified()
6. $this->assertSame('expert_comptable', $sophie->role_societe->value)
7. ->assertSeeText(['Marc Petit', 'Sophie Lenoir'])
8. ->assertNotified('Votre expert-comptable n\'est plus déclaré : ses comptes sont retirés.')
9. $this->assertSame([StatutCompte::Retire, StatutCompte::Retire], [$marc->fresh()->statut, $sophie->fresh()->statut])
10. ->assertDontSeeText('Votre expert-comptable (sans espace')
11. ->assertActionHasLabel('declarer', 'Déclarer votre expert-comptable')
12. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
13. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_page_declare_un_expert_comptable_avec_ses_autorisations_en_deux_groupes`

- **Ligne** : 336
- **Sort** : adapter
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(RepertoireSirene::class)` ; `Livewire::test(CabinetComptable::class)` ; `->mountAction('declarer')` ; `->callMountedAction()` ; `app(TenantContext::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (11) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertSeeText(['Consulter', 'Achats et stock', CabinetComptable::TEXTE_JAMAIS])
3. $page->assertSeeHtml('value="'.$autorisation.'"')
4. $page->assertDontSeeHtml('value="'.$autorisation.'"')
5. ->assertActionMounted(['declarer', 'confirmerLaDeclaration'])
6. ->assertHasNoActionErrors()
7. $this->assertContains(PermissionRegistry::FACTURE_ACHAT_CREER, $accordees)
8. $this->assertNotContains(PermissionRegistry::DEVIS_VIEW, $accordees)
9. $this->assertSame([], array_values(array_diff($accordees, PermissionRegistry::duCabinet(TypeDActivite::Commerce))))
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_page_montre_l_expert_comptable_declare_ses_personnes_et_l_etat_de_leurs_liens`

- **Ligne** : 374
- **Sort** : adapter
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : aides : `ouvrirUneSociete()`, `ajouterUnExpertComptable()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-11-05 10:00:00'))` ; comptes : `$this->actingAs($this->proprietaireDe($magasin))`.
- **Geste** : `app(RepertoireSirene::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertOk()
3. ->assertSeeText(['Votre expert-comptable (sans espace', 'CABINET PETIT ET ASSOCIES', 'Marc Petit', (string) $marc->identifiantDeConnexion(), 'Sophie Lenoir', (string) $sophie->identifiantDeConnexion(), 'Lien valable jusqu\'au 12/11/2026 à 10:00', CabinetComptable::TEXTE_EN_ATTENTE])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_requete_forgee_ne_declare_ni_n_ajoute_pour_une_autre_societe`

- **Ligne** : 393
- **Sort** : adapter
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($this->proprietaireDe($magasin))`.
- **Geste** : `$this->declarerSonExpertComptable($autre, siren: '000000927', email: 'luc.moreau@audit-conseil.test')` ; `app(RepertoireSirene::class)` ; `Livewire::test(CabinetComptable::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
3. ->assertNotFound()
4. $this->assertSame(0, User::query()->withoutGlobalScopes()->where('name', 'Intrus')->count())
5. $this->assertSame(1, LienCabinet::query()->withoutGlobalScopes()->where('societe_id', $autre->societe_id)->count())
6. $this->assertSame(0, LienCabinet::query()->withoutGlobalScopes()->where('societe_id', $magasin->societe_id)->count())
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_siren_d_un_cabinet_verifie_se_refuse_et_lui_demander_le_lien_fait_la_designation`

- **Ligne** : 417
- **Sort** : adapter
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : aides : `ouvrirUnCabinet()`, `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(CabinetComptable::class)` ; `->mountAction('declarer')` ; `->callMountedAction()` ; `->call('mountAction', 'luiDemanderLeLien')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (14) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
4. ->assertDontSeeText('Lui demander le lien')
5. ->assertSeeText([DeclarerSonExpertComptableAction::MESSAGE_CABINET_SUR_PILIQI, 'Lui demander le lien'])
6. ->assertNotified(DeclarerSonExpertComptableAction::MESSAGE_CABINET_SUR_PILIQI)
7. ->assertActionMounted('declarer')
8. ->assertNotified('Votre demande est envoyée au cabinet.')
9. ->assertSet('mountedActions', [])
10. $this->assertSame(EtatDuLien::DemandeParLeClient, LienCabinet::query()->withoutGlobalScopes()->where('cabinet_id', $cabinet->id)->sole()->etat)
11. $this->assertSame(0, User::query()->where('role_societe', 'expert_comptable')->count())
12. $this->assertSame(0, LienCabinet::query()->withoutGlobalScopes()->where('etat', EtatDuLien::Declare->value)->count())
13. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
14. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_confirmation_repete_l_adresse_en_gras_et_corriger_ramene_a_la_saisie`

- **Ligne** : 447
- **Sort** : adapter
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(RepertoireSirene::class)` ; `Livewire::test(CabinetComptable::class)` ; `->mountAction('declarer')` ; `->callMountedAction()` ; `->call('unmountAction', false, false)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (15) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertActionMounted(['declarer', 'confirmerLaDeclaration'])
3. ->assertSeeText('Vérifiez l\'adresse avant l\'envoi')
4. ->assertSeeHtml('<strong>marc.petit@petit-associes.test</strong>')
5. ->assertActionMounted('declarer')
6. ->assertActionDataSet(['name' => 'Marc Petit', 'email' => 'Marc.Petit@Petit-Associes.test'])
7. ->assertNotified(MotDePasseRedemande::MESSAGE)
8. ->assertActionMounted('declarer')
9. $this->assertSame(0, User::query()->where('role_societe', 'expert_comptable')->count())
10. Mail::assertNothingOutgoing()
11. ->assertHasNoActionErrors()
12. ->assertSet('mountedActions', [])
13. $this->assertSame('marc.petit@petit-associes.test', User::query()->where('role_societe', 'expert_comptable')->sole()->email)
14. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
15. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_confirmation_forgee_ne_declare_rien_dans_une_societe_qui_attend_son_code`

- **Ligne** : 485
- **Sort** : adapter
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : aides : `inscrireUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(RepertoireSirene::class)` ; `Livewire::test(CabinetComptable::class)` ; `->set('mountedActions', ['declarer', 'confirmerLaDeclaration'])` ; `->set('mountedActionsArguments', [[], []])` ; `->set('mountedActionsData', [['siren' => FauxRepertoireSirene::SIREN_CABINET, 'name' => 'Marc Petit', 'email' => 'marc.petit@petit-associes.test', 'e…` ; `->call('callMountedAction')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (4) :

~~~~~
1. $this->assertSame(0, User::query()->where('role_societe', 'expert_comptable')->count())
2. $this->assertSame(0, LienCabinet::query()->withoutGlobalScopes()->count())
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_declarer_avec_une_demande_envoyee_exige_la_case_qui_la_retire`

- **Ligne** : 507
- **Sort** : adapter
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : aides : `ouvrirUnCabinet()`, `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(DesignerUnCabinetAction::class)` ; `->handle($this->proprietaireDe($magasin), $magasin->societe, $cabinet)` ; `app(TenantContext::class)` ; `app(RepertoireSirene::class)` ; `Livewire::test(CabinetComptable::class)` ; `->mountAction('declarer')` ; `->callMountedAction()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (11) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
4. ->assertSeeText('Je retire ma demande à '.$cabinet->raison_sociale)
5. ->assertNotified('Cochez la case pour retirer votre demande à '.$cabinet->raison_sociale.'.')
6. ->assertActionMounted('declarer')
7. ->assertHasNoActionErrors()
8. $this->assertSame(EtatDuLien::Retire, LienCabinet::query()->withoutGlobalScopes()->findOrFail($demande->id)->etat)
9. $this->assertSame(1, User::query()->where('role_societe', 'expert_comptable')->count())
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_enregistrer_ne_confirme_que_sans_aucune_autorisation_et_parle_de_l_expert_comptable_declare`

- **Ligne** : 540
- **Sort** : adapter
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(CabinetComptable::class)` ; `->set('data.consultations', $sansClients)` ; `->mountAction('enregistrerLesAutorisations')` ; `app(TenantContext::class)` ; `->set('data.consultations', [])` ; `->set('data.achats', [])` ; `->set('data.telechargements', [])` ; `->callMountedAction()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (11) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertNotified('Les autorisations de votre expert-comptable sont enregistrées.')
3. ->assertSet('mountedActions', [])
4. $this->assertNotContains(PermissionRegistry::CLIENT_VIEW, $accordees)
5. $this->assertContains(PermissionRegistry::DEVIS_VIEW, $accordees)
6. ->assertActionMounted('enregistrerLesAutorisations')
7. ->assertSeeText('Sans aucune autorisation, les comptes de votre expert-comptable déclaré voient votre identité')
8. ->assertDontSeeText('votre cabinet reste lié')
9. $this->assertSame([], app(TenantContext::class)->runAsSociete($magasin->societe, fn (): array => $declaration->fresh()->autorisations()))
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_en_tete_de_la_declaration_nomme_qui_l_a_declaree`

- **Ligne** : 573
- **Sort** : adapter
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-11-05 10:00:00'))` ; comptes : `$this->actingAs($proprietaire)`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertOk()
3. ->assertSeeText('déclaré le 05/11/2026 par Julie Bernard')
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_designer_le_cabinet_declare_annonce_le_rattachement_et_les_comptes_fermes`

- **Ligne** : 592
- **Sort** : adapter
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : aides : `ouvrirUneSociete()`, `ouvrirUnCabinet()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(CabinetComptable::class)` ; `->set('recherche', (string) $cabinet->siren)` ; `->callAction('demanderLeLien', arguments: ['uuid' => $cabinet->uuid])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. ->assertNotified('Votre expert-comptable déclaré est désormais relié à votre société par son cabinet : les comptes de Marc Petit sont fermés.')
5. $this->assertSame(EtatDuLien::Actif, LienCabinet::query()->withoutGlobalScopes()->where('cabinet_id', $cabinet->id)->sole()->etat)
6. $this->assertSame(StatutCompte::Retire, $marc->fresh()->statut)
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
