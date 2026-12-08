# `tests/Feature/Cabinets/InvitationsTest.php`

- **Sort du fichier** : adapter
- **Module** : 13 (26)
- **Objet** : Cabinets, leur équipe et le lien avec le client.
- **Tests** : 26 ; **assertions** (développées dans les aides) : 238 ; sorts : adapter 11, garder 15

## `test_le_proprietaire_du_cabinet_invite_un_siren_libre_et_actif_en_redonnant_son_mot_de_passe`

- **Ligne** : 58
- **Sort** : garder
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : aides : `ouvrirUnCabinet()` ; horloge : `$this->travelTo(self::aParis('2026-10-12 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->inviterUneEntreprise($cabinet, $siren, 'Dirigeant@Entreprise.test')` ; `app(TenantContext::class)`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (10) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. Mail::assertSent(InvitationDuCabinetMail::class, fn (InvitationDuCabinetMail $mail): bool => $mail->hasTo('dirigeant@entreprise.test'))
4. $this->assertSame([$siren, 'dirigeant@entreprise.test', EtatInvitation::Ouverte, hash('sha256', $jeton)], [$invitation->siren, $invitation->email, $invitation->etat, DB::table('invitations_cabinet')->value('jeton_hache')])
5. $this->assertSame($enUtc($attendu), $obtenu === null ? null : $enUtc($obtenu), $message) ⟵ TestCase::assertMemeInstant()
6. $this->assertMemeInstant(self::aParis('2026-10-19 10:00:00'), $invitation->expire_le)
7. $this->assertSame(['siren' => $siren], $entree->nouvelles_valeurs)
8. $this->assertStringNotContainsString('entreprise.test', json_encode($entree->getAttributes(), JSON_THROW_ON_ERROR))
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_e_mail_d_invitation_nomme_le_cabinet_et_le_siren_invite`

- **Ligne** : 75
- **Sort** : garder
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : aides : `ouvrirUnCabinet()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->inviterUneEntreprise($cabinet, $siren, 'dirigeant@entreprise.test')`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (6) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertStringContainsString((string) $cabinet->raison_sociale, $mail->envelope()->subject)
4. $this->assertStringContainsString($texte, html_entity_decode($rendu, ENT_QUOTES))
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_cabinet_n_invite_que_par_un_siren`

- **Ligne** : 90
- **Sort** : adapter
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : aides : `ouvrirUnCabinet()`, `proprietaireDuCabinet()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(InviterUneEntrepriseAction::class)` ; `->handle($this->proprietaireDuCabinet($cabinet), $cabinet, $saisie, 'a@b.test', self::MOT_DE_PASSE_CHOISI)` ; `Livewire::test(InvitationsEtDemandes::class)` ; `->callAction('inviter', ['siren' => 'Boulangerie Martin', 'email' => 'a@b.test', 'mot_de_passe' => self::MOT_DE_PASSE_CHOISI])`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertThrows(fn () => app(InviterUneEntrepriseAction::class)->handle($this->proprietaireDuCabinet($cabinet), $cabinet, $saisie, 'a@b.test', self::MOT_DE_PASSE_CHOISI), ValidationException::class)
4. ->assertHasActionErrors(['siren'])
5. Mail::assertNothingSent()
6. $this->assertSame(0, DB::table('invitations_cabinet')->count())
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_inviter_un_client_depuis_l_espace_du_cabinet_dit_ce_que_le_geste_a_fait`

- **Ligne** : 114
- **Sort** : adapter
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : aides : `ouvrirUnCabinet()`, `ouvrirUneSociete()`, `proprietaireDuCabinet()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(InvitationsEtDemandes::class)` ; `->callAction('inviter', ['siren' => $siren, 'email' => 'dirigeant@entreprise.test', 'mot_de_passe' => self::MOT_DE_PASSE_CHOISI])` ; `->callAction('inviter', ['siren' => (string) $cabinet->siren, 'email' => 'dirigeant@entreprise.test', 'mot_de_passe' => self::MOT_DE_PASSE_CHOISI])`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (11) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
4. ->assertHasNoActionErrors()
5. ->assertNotified($resultat->message('dirigeant@entreprise.test'))
6. ->assertNotified(InviterUneEntrepriseAction::MESSAGE_SOI_MEME)
7. Mail::assertSent(InvitationDuCabinetMail::class, 1)
8. Mail::assertSent(DemandeDeRattachementMail::class, 1)
9. $this->assertSame(1, DB::table('invitations_cabinet')->count())
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_mot_de_passe_faux_n_envoie_aucune_invitation`

- **Ligne** : 143
- **Sort** : garder
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : aides : `ouvrirUnCabinet()`, `proprietaireDuCabinet()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(InviterUneEntrepriseAction::class)` ; `->handle($this->proprietaireDuCabinet($cabinet), $cabinet, SocieteFactory::sirenFictif(), 'a@b.test', 'pas-le-bon')`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (7) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertThrows(fn () => app(InviterUneEntrepriseAction::class)->handle($this->proprietaireDuCabinet($cabinet), $cabinet, SocieteFactory::sirenFictif(), 'a@b.test', 'pas-le-bon'), LogicException::class, MotDePasseRedemande::MESSAGE)
4. Mail::assertNothingSent()
5. $this->assertSame(0, DB::table('invitations_cabinet')->count())
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_entreprise_cessee_ou_inconnue_n_est_pas_invitee`

- **Ligne** : 154
- **Sort** : garder
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : aides : `ouvrirUnCabinet()`, `proprietaireDuCabinet()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(InviterUneEntrepriseAction::class)` ; `->handle($this->proprietaireDuCabinet($cabinet), $cabinet, $siren, 'a@b.test', self::MOT_DE_PASSE_CHOISI)`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (7) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertThrows(fn () => app(InviterUneEntrepriseAction::class)->handle($this->proprietaireDuCabinet($cabinet), $cabinet, $siren, 'a@b.test', self::MOT_DE_PASSE_CHOISI), ValidationException::class)
4. Mail::assertNothingSent()
5. $this->assertSame(0, DB::table('invitations_cabinet')->count())
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_siren_pris_envoie_a_l_adresse_saisie_une_demande_de_rattachement_qui_nomme_le_cabinet`

- **Ligne** : 167
- **Sort** : garder
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : aides : `ouvrirUnCabinet()`, `ouvrirUneSociete()`, `proprietaireDuCabinet()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(InviterUneEntrepriseAction::class)` ; `->handle($this->proprietaireDuCabinet($cabinet), $cabinet, (string) $client->siren, 'compta@cliente.test', self::MOT_DE_PASSE_CHOISI)`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (16) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
4. $this->assertSame(ResultatDInvitation::DemandeEnvoyee, $resultat)
5. Mail::assertNotSent(InvitationDuCabinetMail::class)
6. $this->assertTrue($mail->hasTo('compta@cliente.test'))
7. $this->assertStringContainsString((string) $client->siren, $rendu)
8. $this->assertStringContainsString((string) $cabinet->raison_sociale, $mail->envelope()->subject)
9. $this->assertStringNotContainsString('BOULANGERIE SECRETE', $rendu)
10. $this->assertSame(0, DB::table('invitations_cabinet')->count())
11. $this->assertSame([EtatDuLien::DemandeParLeCabinet, OrigineDuLien::DemandeDuCabinet, $client->id], [$lien->etat, $lien->origine, (int) $lien->societe_id])
12. $this->assertSame(hash('sha256', Str::afterLast($mail->lien, '/')), DB::table('liens_cabinet')->value('jeton_hache'))
13. $this->assertStringNotContainsString('cliente.test', json_encode(DB::table('liens_cabinet')->get()->all(), JSON_THROW_ON_ERROR))
14. $this->assertStringNotContainsString('cliente.test', json_encode(DB::table('journal_audit')->get()->all(), JSON_THROW_ON_ERROR))
15. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
16. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_proprietaire_de_la_societe_inscrite_voit_la_demande_dans_son_espace_sans_second_e_mail`

- **Ligne** : 191
- **Sort** : adapter
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : aides : `ouvrirUnCabinet()`, `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->demanderLeRattachement($cabinet, $magasin->societe, 'compta@cliente.test')` ; `Livewire::test(TableauDeBord::class)` ; `Livewire::test(CabinetComptable::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (10) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
4. Mail::assertNotSent(DemandeDeRattachementMail::class, fn ($mail): bool => $mail->hasTo('patron@cliente.test'))
5. $this->assertSame('Demande d\'un cabinet comptable', $avis->data['title'])
6. $this->assertStringContainsString('rattachement-cabinet/', $avis->data['actions'][0]['url'])
7. ->assertSeeText($cabinet->raison_sociale.' demande à suivre votre société')
8. ->assertSeeText('demande à suivre votre société')
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_siren_tenu_par_un_cabinet_est_refuse_par_un_message_neutre`

- **Ligne** : 209
- **Sort** : garder
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : aides : `ouvrirUnCabinet()`, `proprietaireDuCabinet()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(InviterUneEntrepriseAction::class)` ; `->handle($this->proprietaireDuCabinet($cabinet), $cabinet, (string) $autre->siren, 'a@b.test', self::MOT_DE_PASSE_CHOISI)`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (10) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
4. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
5. $this->assertSame(InviterUneEntrepriseAction::MESSAGE_SIREN_NEUTRE, $refus)
6. $this->assertStringNotContainsStringIgnoringCase('cabinet d\'expertise', (string) $refus)
7. $this->assertSame([0, 0], [DB::table('invitations_cabinet')->count(), DB::table('liens_cabinet')->count()])
8. Mail::assertNothingSent()
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_siren_tenu_par_un_cabinet_qui_attend_son_code_est_refuse_par_le_meme_message`

- **Ligne** : 234
- **Sort** : adapter
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : aides : `ouvrirUnCabinet()`, `inscrireUneSociete()`, `proprietaireDuCabinet()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(RepertoireSirene::class)` ; `app(InviterUneEntrepriseAction::class)` ; `->handle($this->proprietaireDuCabinet($cabinet), $cabinet, (string) $enAttente->siren, 'a@b.test', self::MOT_DE_PASSE_CHOISI)`.
- **Ce qui change** :
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertNull($enAttente->validee_le)
4. $this->assertSame(InviterUneEntrepriseAction::MESSAGE_SIREN_NEUTRE, $refus)
5. $this->assertSame([0, 0], [DB::table('invitations_cabinet')->count(), DB::table('liens_cabinet')->count()])
6. Mail::assertNothingSent()
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_avant_le_lien_actif_le_cabinet_ne_voit_que_le_siren_qu_il_a_saisi`

- **Ligne** : 255
- **Sort** : adapter
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : aides : `ouvrirUnCabinet()`, `ouvrirUneSociete()`, `proprietaireDuCabinet()` ; horloge : `$this->travelTo(self::aParis('2026-10-12 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->demanderLeRattachement($cabinet, $client, 'compta@cliente.test')` ; `Livewire::test(InvitationsEtDemandes::class)` ; `app(TenantContext::class)` ; `app(RefuserLaDemandeDeLienAction::class)` ; `->handle($client->proprietaire()->sole(), $demande)`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (10) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
4. ->assertSeeText((string) $client->siren)
5. ->assertDontSeeText(['BOULANGERIE SECRETE', 'Villesecrete'])
6. $this->assertStringNotContainsString('BOULANGERIE SECRETE', json_encode($proprietaire->notifications()->get()->pluck('data')->all(), JSON_THROW_ON_ERROR))
7. $this->assertStringNotContainsString('BOULANGERIE SECRETE', $journal)
8. $this->assertStringNotContainsString('Villesecrete', $journal)
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_demandes_envoyees_montrent_leur_etat_tant_qu_elles_empechent_une_nouvelle_demande`

- **Ligne** : 283
- **Sort** : adapter
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : aides : `ouvrirUnCabinet()`, `ouvrirUneSociete()`, `proprietaireDuCabinet()` ; horloge : `$this->travelTo(self::aParis('2026-10-12 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-13 09:00:00'))` ; `$this->travelTo(self::aParis('2026-10-20 09:00:01'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->demanderLeRattachement($cabinet, $client, 'compta@cliente.test')` ; `app(TenantContext::class)` ; `app(RefuserLaDemandeDeLienAction::class)` ; `->handle($refusee->proprietaire()->sole(), $demandeDe($refusee))` ; `app(RetirerLaDemandeDeLienAction::class)` ; `->handle($proprietaire, $demandeDe($retiree))` ; `Livewire::test(InvitationsEtDemandes::class)`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (13) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
4. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
5. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
6. $this->assertEqualsCanonicalizing([[(string) $refusee->siren, 'Refusée', false], [(string) $retiree->siren, 'Retirée', false], [(string) $enCours->siren, 'En cours', true],], $page->instance()->demandesEnvoyees()->map(fn (array $demande): array => [$demande['siren'], $demande['etat'], $demande['en_cours']])->all())
7. $page->assertSeeText(['Refusée le 13/10/2026', 'Retirée le 13/10/2026', 'expire le 19/10/2026 · En cours'])
8. $this->assertSame(1, substr_count($page->html(), 'Retirer'))
9. $this->assertSame([[(string) $enCours->siren, 'Expirée', false]], $page->instance()->demandesEnvoyees()->map(fn (array $demande): array => [$demande['siren'], $demande['etat'], $demande['en_cours']])->all())
10. $page->assertSeeText('Expirée le 19/10/2026')
11. $this->assertSame(0, substr_count($page->html(), 'Retirer'))
12. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
13. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_demande_compte_dans_les_cinquante_par_jour_et_ne_se_renouvelle_pas_avant_sept_jours`

- **Ligne** : 318
- **Sort** : garder
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : aides : `ouvrirUnCabinet()`, `ouvrirUneSociete()`, `proprietaireDuCabinet()` ; horloge : `$this->travelTo(self::aParis('2026-10-12 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-19 10:01:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->demanderLeRattachement($cabinet, $client, 'compta@cliente.test')` ; `app(RetirerLaDemandeDeLienAction::class)` ; `->handle($proprietaire, LienCabinet::query()->withoutGlobalScopes()->sole())` ; `app(InviterUneEntrepriseAction::class)` ; `->handle($proprietaire, $cabinet, (string) $client->siren, 'compta@cliente.test', self::MOT_DE_PASSE_CHOISI)`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (8) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
4. $this->assertSame(1, RateLimiter::attempts("emails:personne:{$proprietaire->id}"))
5. $this->assertThrows(fn () => app(InviterUneEntrepriseAction::class)->handle($proprietaire, $cabinet, (string) $client->siren, 'compta@cliente.test', self::MOT_DE_PASSE_CHOISI), LogicException::class, InviterUneEntrepriseAction::MESSAGE_DEMANDE_RECENTE)
6. $this->assertSame(ResultatDInvitation::DemandeEnvoyee, app(InviterUneEntrepriseAction::class)->handle($proprietaire, $cabinet, (string) $client->siren, 'compta@cliente.test', self::MOT_DE_PASSE_CHOISI))
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_inviter_de_nouveau_apres_l_echeance_expire_la_demande_perimee_sans_attendre_la_tache_horaire`

- **Ligne** : 341
- **Sort** : garder
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : aides : `ouvrirUnCabinet()`, `ouvrirUneSociete()`, `proprietaireDuCabinet()` ; horloge : `$this->travelTo(self::aParis('2026-10-12 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-19 10:30:00'))` ; `$this->travelTo(self::aParis('2026-10-26 10:00:01'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->demanderLeRattachement($cabinet, $client, 'compta@cliente.test')` ; `app(InviterUneEntrepriseAction::class)` ; `->handle($proprietaire, $cabinet, (string) $client->siren, 'compta@cliente.test', self::MOT_DE_PASSE_CHOISI)`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (12) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
4. $this->assertThrows(fn () => app(InviterUneEntrepriseAction::class)->handle($proprietaire, $cabinet, (string) $client->siren, 'compta@cliente.test', self::MOT_DE_PASSE_CHOISI), LogicException::class, InviterUneEntrepriseAction::MESSAGE_DEMANDE_RECENTE)
5. $this->assertSame(EtatDuLien::DemandeParLeCabinet, $demande->fresh()->etat)
6. $this->assertSame(1, LienCabinet::query()->withoutGlobalScopes()->count())
7. $this->assertSame(ResultatDInvitation::DemandeEnvoyee, app(InviterUneEntrepriseAction::class)->handle($proprietaire, $cabinet, (string) $client->siren, 'compta@cliente.test', self::MOT_DE_PASSE_CHOISI))
8. $this->assertSame([EtatDuLien::Expire, null], [$demande->fresh()->etat, $demande->fresh()->jeton_hache])
9. $this->assertSame(2, LienCabinet::query()->withoutGlobalScopes()->count())
10. $this->assertCount(1, $this->entreesDAudit($cabinet, ActionAuditee::DemandeDeLienExpiree))
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_invitation_repetee_a_la_meme_adresse_ne_cree_ni_ne_renvoie_rien`

- **Ligne** : 364
- **Sort** : garder
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : aides : `ouvrirUnCabinet()`, `proprietaireDuCabinet()`, `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->inviterUneEntreprise($cabinet, $siren, 'a@b.test')` ; `app(InviterUneEntrepriseAction::class)` ; `->handle($proprietaire, $cabinet, $siren, 'A@B.test', self::MOT_DE_PASSE_CHOISI)` ; `$this->demanderLeRattachement($cabinet, $client, 'compta@cliente.test')` ; `->handle($proprietaire, $cabinet, (string) $client->siren, $adresse, self::MOT_DE_PASSE_CHOISI)`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (11) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertSame(ResultatDInvitation::InvitationDejaEnvoyee, app(InviterUneEntrepriseAction::class)->handle($proprietaire, $cabinet, $siren, 'A@B.test', self::MOT_DE_PASSE_CHOISI))
4. Mail::assertSent(InvitationDuCabinetMail::class, 1)
5. $this->assertSame(1, DB::table('invitations_cabinet')->count())
6. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
7. $this->assertSame(ResultatDInvitation::DemandeDejaEnvoyee, app(InviterUneEntrepriseAction::class)->handle($proprietaire, $cabinet, (string) $client->siren, $adresse, self::MOT_DE_PASSE_CHOISI))
8. Mail::assertSent(DemandeDeRattachementMail::class, 1)
9. $this->assertSame(1, DB::table('liens_cabinet')->count())
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_invitation_refusee_ne_se_renouvelle_pas_avant_sept_jours`

- **Ligne** : 384
- **Sort** : garder
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : aides : `ouvrirUnCabinet()`, `proprietaireDuCabinet()` ; horloge : `$this->travelTo(self::aParis('2026-10-12 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-19 10:01:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(RefuserLInvitationAction::class)` ; `->handle($this->inviterUneEntreprise($cabinet, $siren, 'a@b.test'))` ; `$this->inviterUneEntreprise($cabinet, $siren, 'a@b.test')` ; `app(InviterUneEntrepriseAction::class)` ; `->handle($this->proprietaireDuCabinet($cabinet), $cabinet, $siren, 'a@b.test', self::MOT_DE_PASSE_CHOISI)`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (6) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertThrows(fn () => app(InviterUneEntrepriseAction::class)->handle($this->proprietaireDuCabinet($cabinet), $cabinet, $siren, 'a@b.test', self::MOT_DE_PASSE_CHOISI), LogicException::class, InviterUneEntrepriseAction::MESSAGE_INVITATION_REFUSEE)
4. $this->assertSame(ResultatDInvitation::InvitationEnvoyee, app(InviterUneEntrepriseAction::class)->handle($this->proprietaireDuCabinet($cabinet), $cabinet, $siren, 'a@b.test', self::MOT_DE_PASSE_CHOISI))
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_seconde_invitation_du_meme_siren_a_une_autre_adresse_est_refusee_tant_que_la_premiere_est_ouverte`

- **Ligne** : 397
- **Sort** : garder
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : aides : `ouvrirUnCabinet()`, `proprietaireDuCabinet()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->inviterUneEntreprise($cabinet, $siren, 'a@b.test')` ; `app(InviterUneEntrepriseAction::class)` ; `->handle($this->proprietaireDuCabinet($cabinet), $cabinet, $siren, 'autre@b.test', self::MOT_DE_PASSE_CHOISI)`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (6) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertThrows(fn () => app(InviterUneEntrepriseAction::class)->handle($this->proprietaireDuCabinet($cabinet), $cabinet, $siren, 'autre@b.test', self::MOT_DE_PASSE_CHOISI), LogicException::class, InviterUneEntrepriseAction::MESSAGE_INVITATION_OUVERTE)
4. $this->assertSame(1, DB::table('invitations_cabinet')->count())
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_cabinet_retire_une_invitation_ouverte_et_son_lien_ne_vaut_plus`

- **Ligne** : 407
- **Sort** : garder
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : aides : `ouvrirUnCabinet()`, `proprietaireDuCabinet()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->inviterUneEntreprise($cabinet, SocieteFactory::sirenFictif(), 'a@b.test')` ; `app(RetirerLInvitationAction::class)` ; `->handle($this->proprietaireDuCabinet($cabinet), $invitation)` ; `$this->accepterLInvitation($jeton)` ; `$this->get(route('cabinets.invitation.afficher', ['jeton' => $jeton]))`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (10) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertSame([EtatInvitation::Retiree, $this->proprietaireDuCabinet($cabinet)->id, 'Claire Martin (cabinet '.$cabinet->raison_sociale.')'], [$relue->etat, (int) $relue->retiree_par, $relue->retiree_par_nom])
4. $this->assertNotNull($relue->close_le)
5. $this->assertCount(1, $this->entreesDAudit($cabinet, ActionAuditee::InvitationRetiree))
6. $this->assertThrows(fn () => $this->accepterLInvitation($jeton), InvitationInvalideException::class)
7. ->assertStatus(410)
8. ->assertSeeText(InvitationInvalideException::MESSAGE)
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_proprietaire_du_cabinet_retire_une_invitation_et_une_demande_depuis_son_espace`

- **Ligne** : 428
- **Sort** : adapter
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : aides : `ouvrirUnCabinet()`, `ouvrirUneSociete()`, `proprietaireDuCabinet()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->inviterUneEntreprise($cabinet, SocieteFactory::sirenFictif(), 'dirigeant@libre.test')` ; `$this->demanderLeRattachement($cabinet, $inscrite, 'dirigeant@inscrite.test')` ; `Livewire::test(InvitationsEtDemandes::class)` ; `->callAction('retirerLInvitation', arguments: ['uuid' => $invitation->uuid])` ; `->callAction('retirerLaDemande', arguments: ['uuid' => $demande->uuid])`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (10) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
4. ->assertNotified('L\'invitation est retirée.')
5. ->assertNotified('La demande est retirée.')
6. $this->assertSame([EtatInvitation::Retiree, EtatDuLien::Retire], [$invitation->fresh()->etat, $demande->fresh()->etat])
7. $this->assertCount(1, $this->entreesDAudit($cabinet, ActionAuditee::InvitationRetiree))
8. $this->assertCount(1, $this->entreesDAudit($cabinet, ActionAuditee::DemandeDeLienRetiree))
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_cabinet_suspendu_ou_resilie_retire_ses_invitations_et_ses_demandes_ouvertes`

- **Ligne** : 456
- **Sort** : adapter
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : aides : `ouvrirUnCabinet()`, `collaborateur()`, `ouvrirUneSociete()`, `proprietaireDuCabinet()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->inviterUneEntreprise($cabinet, SocieteFactory::sirenFictif(), "libre{$rang}@b.test")` ; `$this->demanderLeRattachement($cabinet, $inscrite, "inscrite{$rang}@b.test")` ; `app(RetirerLInvitationAction::class)` ; `->handle($collaborateur, $invitation)` ; `app(RetirerLaDemandeDeLienAction::class)` ; `->handle($collaborateur, $demande)` ; `->handle($this->proprietaireDuCabinet($cabinet), $invitation)` ; `->handle($this->proprietaireDuCabinet($cabinet), $demande)` ….
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (14) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
4. $this->assertThrows(fn () => app(RetirerLInvitationAction::class)->handle($collaborateur, $invitation), AuthorizationException::class)
5. $this->assertThrows(fn () => app(RetirerLaDemandeDeLienAction::class)->handle($collaborateur, $demande), AuthorizationException::class)
6. $this->assertSame([EtatInvitation::Ouverte, EtatDuLien::DemandeParLeCabinet], [$invitation->fresh()->etat, $demande->fresh()->etat])
7. $this->assertSame([EtatInvitation::Retiree, EtatDuLien::Retire], [$invitation->fresh()->etat, $demande->fresh()->etat], $statut->value)
8. $this->assertCount(1, $this->entreesDAudit($cabinet, ActionAuditee::InvitationRetiree))
9. $this->assertCount(1, $this->entreesDAudit($cabinet, ActionAuditee::DemandeDeLienRetiree))
10. ->assertStatus(410)
11. ->assertSeeText(InvitationInvalideException::MESSAGE)
12. $this->assertSame([], Livewire::test(CabinetComptable::class)->instance()->demandesRecues()->all())
13. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
14. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_invitation_expire_apres_sept_jours`

- **Ligne** : 485
- **Sort** : garder
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : aides : `ouvrirUnCabinet()` ; horloge : `$this->travelTo(self::aParis('2026-10-12 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-19 10:00:01'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->inviterUneEntreprise($cabinet, SocieteFactory::sirenFictif(), 'a@b.test')` ; `$this->artisan('app:expirer-invitations-cabinets')` ; `$this->accepterLInvitation($jeton)`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (7) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. ->assertSuccessful()
4. $this->assertSame(EtatInvitation::Expiree, InvitationCabinet::query()->withoutGlobalScopes()->sole()->etat)
5. $this->assertThrows(fn () => $this->accepterLInvitation($jeton), InvitationInvalideException::class)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_cabinet_n_envoie_pas_plus_de_cinquante_invitations_par_jour`

- **Ligne** : 502
- **Sort** : garder
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : aides : `ouvrirUnCabinet()`, `proprietaireDuCabinet()` ; horloge : `$this->travelTo(self::aParis('2026-10-12 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-12 23:58:00'))` ; `$this->travelTo(self::aParis('2026-10-13 00:00:01'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->inviterUneEntreprise($cabinet, SocieteFactory::sirenFictif(), "client{$numero}@b.test")` ; `app(InviterUneEntrepriseAction::class)` ; `->handle($this->proprietaireDuCabinet($cabinet), $cabinet, SocieteFactory::sirenFictif(), 'client4@b.test', self::MOT_DE_PASSE_CHOISI)` ; `$this->inviterUneEntreprise($cabinet, SocieteFactory::sirenFictif(), 'client4@b.test')`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (8) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertThrows(fn () => app(InviterUneEntrepriseAction::class)->handle($this->proprietaireDuCabinet($cabinet), $cabinet, SocieteFactory::sirenFictif(), 'client4@b.test', self::MOT_DE_PASSE_CHOISI), LogicException::class, 'Votre cabinet a déjà envoyé 3 invitations ou demandes aujourd\'hui : réessayez demain.')
4. $this->assertSame(3, DB::table('invitations_cabinet')->count())
5. $this->assertSame(50, (require config_path('cabinets.php'))['invitations_par_jour'])
6. $this->assertSame(4, DB::table('invitations_cabinet')->count())
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_invitation_ne_part_pas_si_le_cabinet_n_est_plus_verifie_au_moment_de_l_envoi`

- **Ligne** : 522
- **Sort** : garder
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : aides : `ouvrirUnCabinet()`, `proprietaireDuCabinet()`, `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->inviterUneEntreprise($cabinet, SocieteFactory::sirenFictif(), 'a@b.test')` ; `app(EnvoiDesLiensDesCabinets::class)` ; `$this->demanderLeRattachement($cabinet, $client, 'compta@cliente.test')` ; `app(RetirerLaDemandeDeLienAction::class)` ; `->handle($this->proprietaireDuCabinet($cabinet), $demande)`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (8) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. Mail::assertNothingSent()
4. $this->assertContains('E-mail non envoyé', $this->proprietaireDuCabinet($cabinet)->notifications()->get()->pluck('data.title')->all())
5. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
6. Mail::assertNothingSent()
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_collaborateur_n_invite_pas`

- **Ligne** : 546
- **Sort** : adapter
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : aides : `ouvrirUnCabinet()`, `collaborateur()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(InviterUneEntrepriseAction::class)` ; `->handle($collaborateur, $cabinet, SocieteFactory::sirenFictif(), 'a@b.test', self::MOT_DE_PASSE_CHOISI)` ; `$this->get(InvitationsEtDemandes::getUrl(panel: 'cabinet', tenant: $cabinet))`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (7) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertThrows(fn () => app(InviterUneEntrepriseAction::class)->handle($collaborateur, $cabinet, SocieteFactory::sirenFictif(), 'a@b.test', self::MOT_DE_PASSE_CHOISI), AuthorizationException::class)
4. ->assertForbidden()
5. Mail::assertNothingSent()
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_deux_cabinets_peuvent_inviter_le_meme_siren_sans_rien_apprendre_l_un_de_l_autre`

- **Ligne** : 558
- **Sort** : adapter
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : aides : `ouvrirUnCabinet()`, `proprietaireDuCabinet()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->inviterUneEntreprise($premier, $siren, 'a@b.test')` ; `$this->inviterUneEntreprise($second, $siren, 'c@d.test')` ; `Livewire::test(InvitationsEtDemandes::class)`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (9) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
4. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
5. $this->assertSame(2, DB::table('invitations_cabinet')->where('siren', $siren)->count())
6. ->assertSeeText('c@d.test')
7. ->assertDontSeeText(['a@b.test', (string) $premier->raison_sociale])
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_cabinet_non_verifie_n_invite_pas`

- **Ligne** : 572
- **Sort** : adapter
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : aides : `ouvrirUnCabinet()`, `proprietaireDuCabinet()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(InviterUneEntrepriseAction::class)` ; `->handle($this->proprietaireDuCabinet($cabinet), $cabinet, SocieteFactory::sirenFictif(), 'a@b.test', self::MOT_DE_PASSE_CHOISI)` ; `Livewire::test(InvitationsEtDemandes::class)`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertThrows(fn () => app(InviterUneEntrepriseAction::class)->handle($this->proprietaireDuCabinet($cabinet), $cabinet, SocieteFactory::sirenFictif(), 'a@b.test', self::MOT_DE_PASSE_CHOISI), CabinetNonVerifieException::class)
4. ->assertActionDisabled('inviter')
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
