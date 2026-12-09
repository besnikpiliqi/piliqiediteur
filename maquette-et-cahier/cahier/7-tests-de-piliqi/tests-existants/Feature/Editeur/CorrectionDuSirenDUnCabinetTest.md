# `tests/Feature/Editeur/CorrectionDuSirenDUnCabinetTest.php`

- **Sort du fichier** : adapter
- **Module** : 25 (10)
- **Objet** : Procédures de l'éditeur.
- **Tests** : 10 ; **assertions** (développées dans les aides) : 127 ; sorts : adapter 10

## `test_d_ici_sa_nouvelle_verification_le_cabinet_n_ouvre_aucun_client_et_ses_invitations_et_demandes_ne_s_acceptent_pas`

- **Ligne** : 76
- **Sort** : adapter
- **Module** : 25
- **Clé** : à reprendre par le module 25
- **Données de départ** : préparation : setUp ; aides : `ouvrirUnCabinet()`, `ouvrirUneSociete()`, `lierLeCabinet()`, `collaborateur()`, `proprietaireDuCabinet()` ; horloge : `$this->travelTo(self::aParis('2026-11-02 10:00:00'))` ; comptes : `$this->actingAs($compte)`.
- **Geste** : `$this->lierLeCabinet($cabinet, $magasin)` ; `$this->inviterUneEntreprise($cabinet, $sirenInvite, 'invitee@example.test')` ; `$this->demanderLeRattachement($cabinet, $inscrite, 'inscrite@example.test')` ; `app(TenantContext::class)` ; `app(DesignerUnCabinetAction::class)` ; `->handle($designante->proprietaire()->sole(), $designante, $cabinet->fresh())` ; `$this->get(ClientDuCabinetResource::getUrl('view', ['record' => $lien->uuid], panel: 'cabinet', tenant: $cabinet))` ; `app(InviterUneEntrepriseAction::class)` ….
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (20) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
4. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
5. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
6. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
7. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::corrigerLeSirenParLEditeur() → TestCase::codeDuCourrier()
8. $this->assertFalse($compte->fresh()->peutOuvrir($magasin))
9. ->assertNotFound()
10. ->assertNotFound()
11. $this->assertThrows(fn () => app(InviterUneEntrepriseAction::class)->handle($this->proprietaireDuCabinet($cabinet), $cabinet->fresh(), SocieteFactory::sirenFictif(), 'nouvelle@example.test', self::MOT_DE_PASSE_CHOISI), CabinetNonVerifieException::class)
12. $this->assertThrows(fn () => $this->accepterLInvitation($jetonDeLInvitation), LogicException::class, AccepterLInvitationAction::MESSAGE_CABINET_NE_PEUT_PLUS)
13. $this->assertThrows(fn () => app(AccepterLaDemandeDeLienAction::class)->handle($inscrite->proprietaire()->sole(), $demande), LogicException::class, AccepterLaDemandeDeLienAction::MESSAGE_CABINET_NON_LIABLE)
14. $this->assertThrows(fn () => app(AccepterLaDemandeDeLienAction::class)->handle($this->proprietaireDuCabinet($cabinet), $designation), LogicException::class, AccepterLaDemandeDeLienAction::MESSAGE_CABINET_NON_LIABLE)
15. $this->assertThrows(fn () => app(DesignerUnCabinetAction::class)->handle($autre->proprietaire()->sole(), $autre, $cabinet->fresh()), LogicException::class, DesignerUnCabinetAction::MESSAGE_CABINET_NON_LIABLE)
16. $this->assertSame([EtatDuLien::Actif, EtatDuLien::DemandeParLeCabinet, EtatDuLien::DemandeParLeClient], [$lien->fresh()->etat, $demande->fresh()->etat, $designation->fresh()->etat])
17. $this->assertSame(0, LienCabinet::query()->withoutGlobalScopes()->where('societe_id', $autre->id)->count())
18. $this->assertFalse(Societe::query()->where('siren', $sirenInvite)->exists())
19. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
20. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_d_ici_la_le_proprietaire_du_cabinet_met_encore_fin_a_son_lien`

- **Ligne** : 117
- **Sort** : adapter
- **Module** : 25
- **Clé** : à reprendre par le module 25
- **Données de départ** : préparation : setUp ; aides : `ouvrirUnCabinet()`, `ouvrirUneSociete()`, `lierLeCabinet()`, `proprietaireDuCabinet()` ; horloge : `$this->travelTo(self::aParis('2026-11-02 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->lierLeCabinet($cabinet, $magasin)` ; `Livewire::test(TableauDeBordDuCabinet::class)` ; `->callAction('mettreFinAuLien', arguments: ['uuid' => $lien->uuid])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (9) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
4. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::corrigerLeSirenParLEditeur() → TestCase::codeDuCourrier()
5. $this->assertSame([], $tableau->viewData('clients'))
6. $this->assertSame([$lien->id], $tableau->viewData('liensActifs')->modelKeys())
7. $this->assertSame(EtatDuLien::Termine, $lien->fresh()->etat)
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_session_ouverte_d_un_compte_du_cabinet_perd_l_acces_des_sa_requete_suivante`

- **Ligne** : 138
- **Sort** : adapter
- **Module** : 25
- **Clé** : à reprendre par le module 25
- **Données de départ** : préparation : setUp ; aides : `ouvrirUnCabinet()`, `ouvrirUneSociete()`, `lierLeCabinet()`, `collaborateur()` ; horloge : `$this->travelTo(self::aParis('2026-11-02 10:00:00'))` ; comptes : `$this->actingAs($collaborateur)`.
- **Geste** : `$this->lierLeCabinet($cabinet, $magasin)` ; `app(ComponentRegistry::class)` ; `$this->get(FactureResource::getUrl('index', tenant: $magasin))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (12) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
4. $this->fail("Aucun composant {$nomDuComposant} dans la page.") ⟵ TestCase::instantaneLivewire()
5. ->assertOk()
6. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::corrigerLeSirenParLEditeur() → TestCase::codeDuCourrier()
7. ->assertNotFound()
8. $this->assertContains($this->requeteLivewire($instantane, [], '$refresh')->status(), [403, 404])
9. $this->assertTrue($this->isAuthenticated())
10. $this->assertTrue($collaborateur->fresh()->ouvreLEspaceDuCabinet())
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_proprietaire_du_cabinet_et_ceux_de_ses_clients_lies_sont_prevenus`

- **Ligne** : 160
- **Sort** : adapter
- **Module** : 25
- **Clé** : à reprendre par le module 25
- **Données de départ** : préparation : setUp ; aides : `ouvrirUnCabinet()`, `ouvrirUneSociete()`, `lierLeCabinet()`, `proprietaireDuCabinet()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-11-02 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->lierLeCabinet($cabinet, $premier)` ; `$this->lierLeCabinet($cabinet, $second)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (13) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
4. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
5. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::corrigerLeSirenParLEditeur() → TestCase::codeDuCourrier()
6. $this->assertNotNull($avis)
7. $this->assertStringContainsString("désormais {$sirenCorrect}", $avis->data['body'])
8. $this->assertStringContainsString('n\'ouvre plus aucun client', $avis->data['body'])
9. $this->assertCount(1, $suspendu)
10. $this->assertSame("L'accès du cabinet {$cabinet->fresh()->getFilamentName()} à votre société est suspendu jusqu'à sa nouvelle vérification.", $suspendu->sole()->data['body'])
11. $this->assertStringNotContainsString('SIREN', $suspendu->sole()->data['body'])
12. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
13. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_acces_revient_apres_la_verification_a_l_ordre_sous_le_nouveau_siren_et_les_clients_en_sont_prevenus`

- **Ligne** : 189
- **Sort** : adapter
- **Module** : 25
- **Clé** : à reprendre par le module 25
- **Données de départ** : préparation : setUp ; aides : `ouvrirUnCabinet()`, `ouvrirUneSociete()`, `lierLeCabinet()`, `collaborateur()`, `proprietaireDuCabinet()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-11-02 10:00:00'))` ; comptes : `$this->actingAs($collaborateur)`.
- **Geste** : `$this->lierLeCabinet($cabinet, $magasin)` ; `app(AnnuaireDeLOrdre::class)` ; `app(VerifierLOrdreAction::class)` ; `->handle($this->proprietaireDuCabinet($cabinet), $cabinet->fresh(), ['numero_ordre' => '75-00042', 'conseil_regional' => FauxAnnuaireDeLOrdre::CONSEI…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (12) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
4. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::corrigerLeSirenParLEditeur() → TestCase::codeDuCourrier()
5. $this->assertFalse($collaborateur->fresh()->peutOuvrir($magasin))
6. $this->assertTrue($cabinet->fresh()->estUnCabinetVerifie())
7. $this->assertTrue($collaborateur->fresh()->peutOuvrir($magasin))
8. ->assertOk()
9. $this->assertCount(1, $retabli)
10. $this->assertSame("Le cabinet {$cabinet->fresh()->getFilamentName()} accède de nouveau à votre société, selon les autorisations que vous lui accordez.", $retabli->sole()->data['body'])
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_code_absent_se_controle_par_l_editeur_avec_l_ordre_et_l_acces_revient`

- **Ligne** : 216
- **Sort** : adapter
- **Module** : 25
- **Clé** : à reprendre par le module 25
- **Données de départ** : préparation : setUp ; aides : `ouvrirUnCabinet()`, `ouvrirUneSociete()`, `lierLeCabinet()`, `proprietaireDuCabinet()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-11-02 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->lierLeCabinet($cabinet, $magasin)` ; `app(RepertoireSirene::class)` ; `app(ConstaterLInscriptionALOrdreAction::class)` ; `->handle($cabinet->fresh(), $this->editeur(), '75-00042', FauxAnnuaireDeLOrdre::CONSEIL_DU_CABINET_DE_TEST, true)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (11) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
4. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::corrigerLeSirenParLEditeur() → TestCase::codeDuCourrier()
5. $this->assertSame(['code_activite' => null, 'nomenclature' => null, 'resultat' => 'a_controler'], $activite->nouvelles_valeurs)
6. $this->assertFalse($cabinet->cabinet()->sole()->aSonActiviteControlee())
7. $this->assertTrue($cabinet->fresh()->estUnCabinetVerifie())
8. $this->assertTrue($this->proprietaireDuCabinet($cabinet)->peutOuvrir($magasin))
9. $this->assertCount(1, $this->proprietaireDe($magasin)->notifications()->get()->where('data.title', PrevenirLesClientsDuCabinet::TITRE_RETABLI))
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_autre_activite_laisse_le_cabinet_non_verifie_et_ne_se_controle_pas`

- **Ligne** : 243
- **Sort** : adapter
- **Module** : 25
- **Clé** : à reprendre par le module 25
- **Données de départ** : préparation : setUp ; aides : `ouvrirUnCabinet()`, `ouvrirUneSociete()`, `lierLeCabinet()`, `proprietaireDuCabinet()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-11-02 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->lierLeCabinet($cabinet, $magasin)` ; `app(AnnuaireDeLOrdre::class)` ; `app(VerifierLOrdreAction::class)` ; `->handle($this->proprietaireDuCabinet($cabinet), $cabinet->fresh(), ['numero_ordre' => '75-00042', 'conseil_regional' => FauxAnnuaireDeLOrdre::CONSEI…` ; `app(ConstaterLInscriptionALOrdreAction::class)` ; `->handle($cabinet->fresh(), $this->editeur(), '75-00042', FauxAnnuaireDeLOrdre::CONSEIL_DU_CABINET_DE_TEST, true)` ; `$this->get(TableauDeBordDuCabinet::getUrl(panel: 'cabinet', tenant: $cabinet))` ; `$this->get(VerificationDuCabinet::getUrl(panel: 'cabinet', tenant: $cabinet))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (16) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
4. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::corrigerLeSirenParLEditeur() → TestCase::codeDuCourrier()
5. $this->assertThrows(fn () => app(ConstaterLInscriptionALOrdreAction::class)->handle($cabinet->fresh(), $this->editeur(), '75-00042', FauxAnnuaireDeLOrdre::CONSEIL_DU_CABINET_DE_TEST, true), LogicException::class, ConstaterLInscriptionALOrdreAction::MESSAGE_AUTRE_ACTIVITE)
6. $this->assertSame($avant, Arr::only($verification->getRawOriginal(), ['code_activite', 'activite_controlee_le', 'ordre_verifie_le', 'ordre_voie', 'updated_at']))
7. $this->assertSame([FauxRepertoireSirene::ACTIVITE_PAR_DEFAUT, true, false], [$verification->code_activite, $verification->aUneAutreActivite(), $cabinet->fresh()->estUnCabinetVerifie()])
8. $this->assertSame('autre_activite', collect($this->entreesDAudit($cabinet, ActionAuditee::ActiviteDuCabinetControlee))->last()->nouvelles_valeurs['resultat'])
9. $this->assertFalse($this->proprietaireDuCabinet($cabinet)->peutOuvrir($magasin))
10. $this->assertCount(0, $this->proprietaireDe($magasin)->notifications()->get()->where('data.title', PrevenirLesClientsDuCabinet::TITRE_RETABLI))
11. ->assertOk()
12. ->assertSeeText('qui n\'est pas 69.20Z (activités comptables) : il ne peut pas être vérifié.')
13. ->assertOk()
14. ->assertSeeText('Ce code n\'est pas 69.20Z (activités comptables) : votre cabinet ne peut pas être vérifié.')
15. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
16. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_correction_ne_touche_aucun_autre_cabinet_ni_client`

- **Ligne** : 273
- **Sort** : adapter
- **Module** : 25
- **Clé** : à reprendre par le module 25
- **Données de départ** : préparation : setUp ; aides : `ouvrirUnCabinet()`, `ouvrirUneSociete()`, `lierLeCabinet()`, `collaborateur()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-11-02 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->lierLeCabinet($cabinet, $magasin)` ; `$this->lierLeCabinet($autreCabinet, $autreClient)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (14) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
4. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
5. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
6. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
7. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::corrigerLeSirenParLEditeur() → TestCase::codeDuCourrier()
8. $this->assertTrue($autreCabinet->fresh()->estUnCabinetVerifie())
9. $this->assertTrue($collaborateurDeLAutre->fresh()->peutOuvrir($autreClient))
10. $this->assertSame($notificationsDeLAutreClient, $this->proprietaireDe($autreClient)->notifications()->count())
11. $this->assertSame([], $this->entreesDAudit($autreCabinet, ActionAuditee::OrdreARefaire))
12. $this->assertSame($identiteDuClient, $magasin->societe->fresh()->only(['siren', 'numero_tva', 'raison_sociale']))
13. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
14. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_avis_aux_clients_partent_par_un_job_en_file_d_attente_qui_ne_dit_que_le_vrai`

- **Ligne** : 303
- **Sort** : adapter
- **Module** : 25
- **Clé** : à reprendre par le module 25
- **Données de départ** : préparation : setUp ; aides : `ouvrirUnCabinet()`, `ouvrirUneSociete()`, `lierLeCabinet()`, `proprietaireDuCabinet()` ; horloge : `$this->travelTo(self::aParis('2026-11-02 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->lierLeCabinet($cabinet, $magasin)` ; `app(AnnuaireDeLOrdre::class)` ; `app(VerifierLOrdreAction::class)` ; `->handle($this->proprietaireDuCabinet($cabinet), $cabinet->fresh(), ['numero_ordre' => '75-00042', 'conseil_regional' => FauxAnnuaireDeLOrdre::CONSEI…` ; `->handle(app(AccesDesCabinets::class))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (9) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
4. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::corrigerLeSirenParLEditeur() → TestCase::codeDuCourrier()
5. $this->assertSame([[$cabinet->id, false], [$cabinet->id, true]], $avis->map(fn (PrevenirLesClientsDuCabinet $job): array => [$job->cabinetId, $job->accesRetabli])->all())
6. $this->assertSame(0, $this->avisDuCabinet($magasin)->count())
7. $this->assertSame([PrevenirLesClientsDuCabinet::TITRE_RETABLI], $this->avisDuCabinet($magasin)->pluck('data.title')->all())
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_job_previent_le_proprietaire_de_chaque_client_lie_en_lisant_ses_destinataires_d_un_coup`

- **Ligne** : 328
- **Sort** : adapter
- **Module** : 25
- **Clé** : à reprendre par le module 25
- **Données de départ** : préparation : setUp ; aides : `ouvrirUnCabinet()`, `ouvrirUneSociete()`, `lierLeCabinet()`, `proprietaireDuCabinet()` ; horloge : `$this->travelTo(self::aParis('2026-11-02 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->lierLeCabinet($cabinet, $clients[0])` ; `$this->lierLeCabinet($autreCabinet, $clientDeLAutre)` ; `$this->lierLeCabinet($cabinet, $clients[1])` ; `$this->lierLeCabinet($cabinet, $clients[2])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (11) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
4. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
5. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
6. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
7. $this->assertSame($lecturesPourUnClient, $lecturesPourTroisClients)
8. $this->assertSame([2, 1, 1, 0], [...$clients->map(fn (Magasin $magasin): int => $this->avisDuCabinet($magasin)->count())->all(), $this->avisDuCabinet($clientDeLAutre)->count()])
9. $this->assertSame(0, $this->proprietaireDuCabinet($cabinet)->notifications()->get()->where('data.title', PrevenirLesClientsDuCabinet::TITRE_RETABLI)->count())
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
