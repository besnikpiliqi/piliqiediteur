# `tests/Feature/Cabinets/VerificationOrdreTest.php`

- **Sort du fichier** : adapter
- **Module** : 13 (6)
- **Objet** : Cabinets, leur équipe et le lien avec le client.
- **Tests** : 6 ; **assertions** (développées dans les aides) : 73 ; sorts : adapter 4, garder 2

## `test_avec_l_annuaire_automatique_l_ordre_se_verifie_au_meme_siren`

- **Ligne** : 42
- **Sort** : adapter
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : aides : `cabinetValide()`, `proprietaireDuCabinet()` ; horloge : `$this->travelTo(self::aParis('2026-10-06 09:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(VerificationDuCabinet::class)` ; `->callAction('verifierLOrdre', ['numero_ordre' => '99-99999', 'conseil_regional' => 'Autre'])`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (13) :

~~~~~
1. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ VerificationOrdreTest::cabinetValide() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
2. ->assertActionVisible('verifierLOrdre')
3. ->assertHasNoActionErrors()
4. ->assertActionHidden('verifierLOrdre')
5. $this->assertSame([FauxAnnuaireDeLOrdre::NUMERO_DU_CABINET_DE_TEST, FauxAnnuaireDeLOrdre::CONSEIL_DU_CABINET_DE_TEST, VoieDeVerificationOrdre::Annuaire], [$verification->numero_ordre, $verification->conseil_regional_ordre, $verification->ordre_voie])
6. $this->assertSame($enUtc($attendu), $obtenu === null ? null : $enUtc($obtenu), $message) ⟵ TestCase::assertMemeInstant()
7. $this->assertMemeInstant(self::aParis('2026-10-06 09:00:00'), $verification->ordre_verifie_le)
8. $this->assertTrue($cabinet->fresh()->estUnCabinetVerifie())
9. $this->assertSame(['conseil_regional' => FauxAnnuaireDeLOrdre::CONSEIL_DU_CABINET_DE_TEST, 'numero_ordre' => FauxAnnuaireDeLOrdre::NUMERO_DU_CABINET_DE_TEST, 'voie' => 'annuaire'], $entree->nouvelles_valeurs)
10. $this->assertSame((int) $proprietaire->id, (int) $entree->auteur_id)
11. $this->assertContains('Inscription à l\'Ordre vérifiée', $proprietaire->notifications()->get()->pluck('data.title')->all())
12. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
13. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_inscription_absente_ou_radiee_de_l_annuaire_est_refusee_sans_rien_verifier`

- **Ligne** : 65
- **Sort** : garder
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : aides : `cabinetValide()`, `proprietaireDuCabinet()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `DONNEES`.
- **Geste** : `app(AnnuaireDeLOrdre::class)` ; `app(VerifierLOrdreAction::class)` ; `->handle($this->proprietaireDuCabinet($cabinet), $cabinet, self::DONNEES)` ; `->handle($this->proprietaireDuCabinet($inconnu), $inconnu, self::DONNEES)`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (11) :

~~~~~
1. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ VerificationOrdreTest::cabinetValide() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ VerificationOrdreTest::cabinetValide() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertThrows(fn () => app(VerifierLOrdreAction::class)->handle($this->proprietaireDuCabinet($cabinet), $cabinet, self::DONNEES), VerificationRefuseeException::class, VerifierLOrdreAction::MESSAGE_INTROUVABLE,)
4. $this->assertNull($verification->ordre_verifie_le)
5. $this->assertSame(VerifierLOrdreAction::MESSAGE_INTROUVABLE, $verification->ordre_motif_refus)
6. $this->assertSame(['motif' => VerifierLOrdreAction::MESSAGE_INTROUVABLE], $this->entreesDAudit($cabinet, ActionAuditee::OrdreRefuse)[0]->nouvelles_valeurs)
7. $this->assertFalse($cabinet->fresh()->estUnCabinetVerifie())
8. $this->assertThrows(fn () => app(VerifierLOrdreAction::class)->handle($this->proprietaireDuCabinet($inconnu), $inconnu, self::DONNEES), VerificationRefuseeException::class, 'L\'annuaire de l\'Ordre des experts-comptables ne répond pas')
9. $this->assertCount(1, $this->entreesDAudit($inconnu, ActionAuditee::OrdreRefuse))
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_sans_annuaire_automatique_la_demande_alerte_l_editeur_et_attend_sa_procedure`

- **Ligne** : 95
- **Sort** : adapter
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : aides : `cabinetValide()`, `proprietaireDuCabinet()` ; horloge : `$this->travelTo(self::aParis('2026-10-06 09:00:00'))` ; comptes : ceux des aides, ou aucun ; constantes lues : `DONNEES`.
- **Geste** : `Livewire::test(VerificationDuCabinet::class)` ; `->callAction('verifierLOrdre', self::DONNEES)` ; `$this->get(VerificationDuCabinet::getUrl(panel: 'cabinet', tenant: $cabinet))`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (13) :

~~~~~
1. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ VerificationOrdreTest::cabinetValide() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
2. ->assertActionHasLabel('verifierLOrdre', 'Demander la vérification de mon inscription à l\'Ordre')
3. ->assertHasNoActionErrors()
4. $this->assertSame(['01-23456', 'Île-de-France', null], [$verification->numero_ordre, $verification->conseil_regional_ordre, $verification->ordre_verifie_le])
5. $this->assertSame($enUtc($attendu), $obtenu === null ? null : $enUtc($obtenu), $message) ⟵ TestCase::assertMemeInstant()
6. $this->assertMemeInstant(self::aParis('2026-10-06 09:00:00'), $verification->ordre_demande_le)
7. $this->assertFalse($cabinet->fresh()->estUnCabinetVerifie())
8. $this->assertSame(['conseil_regional' => 'Île-de-France', 'numero_ordre' => '01-23456'], $this->entreesDAudit($cabinet, ActionAuditee::OrdreDemande)[0]->nouvelles_valeurs)
9. Mail::assertSent(AlerteEditeurMail::class, fn (AlerteEditeurMail $mail): bool => $mail->hasTo('alertes@editeur.test') && str_contains(implode(' ', $mail->lignes), '01-23456'))
10. ->assertOk()
11. ->assertSeeText('Demandée le 06/10/2026 : l\'éditeur vérifie votre inscription au tableau de l\'Ordre et vous prévient.')
12. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
13. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_seul_le_proprietaire_du_cabinet_demande_la_verification_de_l_ordre`

- **Ligne** : 128
- **Sort** : adapter
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : aides : `cabinetValide()`, `collaborateur()`, `proprietaireDe()`, `ouvrirUneSociete()`, `proprietaireDuCabinet()`, `ouvrirUnCabinet()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `DONNEES`.
- **Geste** : `$this->get(VerificationDuCabinet::getUrl(panel: 'cabinet', tenant: $cabinet))` ; `Livewire::test(VerificationDuCabinet::class)` ; `app(VerifierLOrdreAction::class)` ; `->handle($collaborateur, $cabinet, self::DONNEES)` ; `app(TenantContext::class)` ; `->handle($autre, $cabinet, self::DONNEES)` ; `->handle($proprietaireDUnAutreCabinet, $cabinet, self::DONNEES)` ; `->handle($proprietaire, $cabinet, self::DONNEES)`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (18) :

~~~~~
1. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ VerificationOrdreTest::cabinetValide() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
2. ->assertOk()
3. ->assertActionHidden('verifierLOrdre')
4. $this->assertThrows(fn () => app(VerifierLOrdreAction::class)->handle($collaborateur, $cabinet, self::DONNEES), AuthorizationException::class, VerifierLOrdreAction::MESSAGE_PROPRIETAIRE_SEUL)
5. $this->assertSame([], $this->entreesDAudit($cabinet, ActionAuditee::OrdreVerifie))
6. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
7. $this->assertThrows(fn () => app(VerifierLOrdreAction::class)->handle($autre, $cabinet, self::DONNEES), AuthorizationException::class, VerifierLOrdreAction::MESSAGE_PROPRIETAIRE_SEUL)
8. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
9. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
10. $this->assertFalse($proprietaireDUnAutreCabinet->can('verifierLOrdre', $cabinet->cabinet()->sole()))
11. $this->assertThrows(fn () => app(VerifierLOrdreAction::class)->handle($proprietaireDUnAutreCabinet, $cabinet, self::DONNEES), AuthorizationException::class, VerifierLOrdreAction::MESSAGE_PROPRIETAIRE_SEUL)
12. $this->assertFalse($proprietaire->can('verifierLOrdre', $cabinet->cabinet()->sole()))
13. $this->assertThrows(fn () => app(VerifierLOrdreAction::class)->handle($proprietaire, $cabinet, self::DONNEES), AuthorizationException::class)
14. $this->assertNull($cabinet->cabinet()->sole()->ordre_verifie_le)
15. $this->assertThrows(fn () => app(VerifierLOrdreAction::class)->handle($proprietaire, $cabinet, self::DONNEES), AuthorizationException::class)
16. $this->assertCount(1, $this->entreesDAudit($cabinet, ActionAuditee::OrdreVerifie))
17. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
18. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_tant_que_le_cabinet_n_est_pas_verifie_il_n_invite_ni_ne_lie_aucun_client`

- **Ligne** : 163
- **Sort** : adapter
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : aides : `inscrireUneSociete()`, `cabinetValide()`, `ouvrirUnCabinet()`, `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `DONNEES`.
- **Geste** : `app(RepertoireSirene::class)` ; `app(AnnuaireDeLOrdre::class)` ; `app(VerifierLOrdreAction::class)` ; `->handle($this->saisirLeCodeDuCourrier($sansActivite), $sansActivite->fresh(), self::DONNEES)` ; `$this->saisirLeCodeDuCourrier($sansActivite)`.
- **Ce qui change** :
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (11) :

~~~~~
1. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ VerificationOrdreTest::cabinetValide() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
4. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
5. $this->assertSame([false, false, false, true], [$sansCode->fresh()->estUnCabinetVerifie(), $sansActivite->fresh()->estUnCabinetVerifie(), $sansOrdre->fresh()->estUnCabinetVerifie(), $verifie->fresh()->estUnCabinetVerifie(),])
6. $this->assertNotNull($sansActivite->cabinet()->sole()->ordre_verifie_le)
7. $this->assertFalse($verifie->fresh()->estUnCabinetVerifie())
8. $this->assertFalse($this->ouvrirUneSociete()->societe->estUnCabinetVerifie())
9. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_essais_automatiques_sont_limites_a_cinq_par_heure`

- **Ligne** : 188
- **Sort** : garder
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : aides : `cabinetValide()`, `proprietaireDuCabinet()` ; horloge : `$this->travelTo(self::aParis('2026-10-06 09:00:00'))` ; `$this->travelTo(self::aParis('2026-10-06 10:00:01'))` ; comptes : ceux des aides, ou aucun ; constantes lues : `DONNEES`.
- **Geste** : `app(VerifierLOrdreAction::class)` ; `->handle($proprietaire, $cabinet, self::DONNEES)` ; `app(AnnuaireDeLOrdre::class)`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (7) :

~~~~~
1. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ VerificationOrdreTest::cabinetValide() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
2. $this->assertThrows(fn () => app(VerifierLOrdreAction::class)->handle($proprietaire, $cabinet, self::DONNEES), VerificationRefuseeException::class, VerifierLOrdreAction::MESSAGE_INTROUVABLE)
3. $this->assertThrows(fn () => app(VerifierLOrdreAction::class)->handle($proprietaire, $cabinet, self::DONNEES), VerificationRefuseeException::class, VerifierLOrdreAction::MESSAGE_TROP_D_ESSAIS)
4. $this->assertCount(VerifierLOrdreAction::ESSAIS_PAR_HEURE, $this->entreesDAudit($cabinet, ActionAuditee::OrdreRefuse))
5. $this->assertTrue($cabinet->fresh()->estUnCabinetVerifie())
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
