# `tests/Feature/Cabinets/CabinetSuspenduTest.php`

- **Sort du fichier** : adapter
- **Module** : 13 (3)
- **Objet** : Cabinets, leur équipe et le lien avec le client.
- **Tests** : 3 ; **assertions** (développées dans les aides) : 37 ; sorts : adapter 2, garder 1

## `test_l_invitation_d_un_cabinet_suspendu_ne_s_accepte_pas_mais_se_refuse`

- **Ligne** : 44
- **Sort** : adapter
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : aides : `ouvrirUnCabinet()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->inviterUneEntreprise($cabinet, SocieteFactory::sirenFictif(), 'dirigeant@entreprise.test')` ; `$this->get(route('cabinets.invitation.afficher', ['jeton' => $jeton]))` ; `$this->post(route('cabinets.invitation.accepter', ['jeton' => $jeton]), [ 'password' => self::MOT_DE_PASSE_CHOISI, 'password_confirmation' => self::M…` ; `$this->accepterLInvitation($jeton)` ; `$this->post(route('cabinets.invitation.refuser', ['jeton' => $jeton]))`.
- **Ce qui change** :
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (15) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. ->assertStatus(422)
4. ->assertSeeText(AccepterLInvitationAction::MESSAGE_CABINET_SUSPENDU)
5. ->assertDontSee('name="password"', false)
6. ->assertSee(route('cabinets.invitation.refuser', ['jeton' => $jeton]), false)
7. ->assertSeeText(AccepterLInvitationAction::MESSAGE_CABINET_SUSPENDU)
8. $this->assertThrows(fn () => $this->accepterLInvitation($jeton), LogicException::class, AccepterLInvitationAction::MESSAGE_CABINET_SUSPENDU)
9. $this->assertSame($societes, Societe::query()->count())
10. $this->assertGuest()
11. ->assertOk()
12. ->assertSeeText(AccepterLInvitationDuCabinetController::MESSAGE_REFUSEE)
13. $this->assertSame(EtatInvitation::Refusee, InvitationCabinet::query()->withoutGlobalScopes()->sole()->etat)
14. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
15. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_demande_de_lien_d_un_cabinet_suspendu_ne_s_accepte_pas_mais_se_refuse`

- **Ligne** : 76
- **Sort** : adapter
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : aides : `ouvrirUnCabinet()`, `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->demanderLeRattachement($cabinet, $client, 'dirigeant@cliente.test')` ; `app(AccepterLaDemandeDeLienAction::class)` ; `->handle($proprietaire, $demande)` ; `->handle($proprietaire, $demande, [])` ; `Livewire::test(RattachementDUnCabinet::class, ['lien' => $demande->uuid])` ; `->callAction('refuser')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (13) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
4. $this->assertThrows(fn () => app(AccepterLaDemandeDeLienAction::class)->handle($proprietaire, $demande), LogicException::class, AccepterLaDemandeDeLienAction::MESSAGE_CABINET_SUSPENDU)
5. $this->assertThrows(fn () => app(AccepterLaDemandeDeLienAction::class)->handle($proprietaire, $demande, []), LogicException::class, AccepterLaDemandeDeLienAction::MESSAGE_CABINET_SUSPENDU)
6. $this->assertSame(EtatDuLien::DemandeParLeCabinet, $demande->fresh()->etat)
7. ->assertSeeText(AccepterLaDemandeDeLienAction::MESSAGE_CABINET_SUSPENDU)
8. ->assertActionHidden('accepterParDefaut')
9. ->assertActionHidden('accepterEnAjustant')
10. ->assertActionVisible('refuser')
11. $this->assertSame(EtatDuLien::Refuse, $demande->fresh()->etat)
12. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
13. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_cabinet_suspendu_n_invite_ni_n_accepte_aucune_demande`

- **Ligne** : 104
- **Sort** : garder
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : aides : `ouvrirUnCabinet()`, `ouvrirUneSociete()`, `proprietaireDuCabinet()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(DesignerUnCabinetAction::class)` ; `->handle($client->proprietaire()->firstOrFail(), $client, $cabinet)` ; `app(TenantContext::class)` ; `app(InviterUneEntrepriseAction::class)` ; `->handle($proprietaireDuCabinet, $cabinet->fresh(), SocieteFactory::sirenFictif(), 'dirigeant@autre.test', self::MOT_DE_PASSE_CHOISI)` ; `app(AccepterLaDemandeDeLienAction::class)` ; `->handle($proprietaireDuCabinet, $designation)`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (9) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
4. $this->assertThrows(fn () => app(InviterUneEntrepriseAction::class)->handle($proprietaireDuCabinet, $cabinet->fresh(), SocieteFactory::sirenFictif(), 'dirigeant@autre.test', self::MOT_DE_PASSE_CHOISI), CabinetNonVerifieException::class)
5. $this->assertThrows(fn () => app(AccepterLaDemandeDeLienAction::class)->handle($proprietaireDuCabinet, $designation), LogicException::class, AccepterLaDemandeDeLienAction::MESSAGE_CABINET_NON_LIABLE)
6. $this->assertSame(EtatDuLien::DemandeParLeClient, $designation->fresh()->etat)
7. $this->assertSame(0, InvitationCabinet::query()->withoutGlobalScopes()->count())
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
