# `tests/Feature/Calendrier/HeureRepeteeTest.php`

- **Sort du fichier** : adapter
- **Module** : 1 (13)
- **Objet** : Calendrier de chaque établissement et contenu signé.
- **Tests** : 13 ; **assertions** (développées dans les aides) : 81 ; sorts : adapter 8, garder 5

## `test_un_lien_mot_de_passe_oublie_cree_au_premier_passage_expire_apres_exactement_60_minutes`

- **Ligne** : 75
- **Sort** : garder
- **Module** : 1
- **Clé** : `tests/Unit/Calendrier/CalendrierDesTerritoiresTest` · `test_saint_pierre_et_miquelon_change_d_heure_aux_dates_de_l_amerique_du_nord`
- **Entrée à créer** : `tests/Feature/Calendrier/HeureRepeteeTest` · `test_un_lien_mot_de_passe_oublie_cree_au_premier_passage_expire_apres_exactement_60_minutes` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : aides : `proprietaire()` ; horloge : `$this->travelTo(self::enUtc('2026-10-25 00:30:00'))` ; `$this->travelTo(self::enUtc('2026-10-25 00:30:59'))` ; `$this->travelTo(self::enUtc('2026-10-25 01:29:59'))` ; `$this->travelTo(self::enUtc('2026-10-25 01:30:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(JetonsDuLien::class)`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ HeureRepeteeTest::proprietaire() → TestCase::ouvrirUneSociete()
2. $this->assertSame(Password::RESET_THROTTLED, $demande())
3. $this->assertTrue(app(JetonsDuLien::class)->estValable($proprietaire, $jeton))
4. $this->assertFalse(app(JetonsDuLien::class)->estValable($proprietaire, $jeton))
5. $this->assertSame(Password::RESET_LINK_SENT, $demande())
6. $this->assertFalse(app(JetonsDuLien::class)->estValable($proprietaire, $nouveau))
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_lien_d_inscription_demande_au_premier_passage_expire_24_heures_plus_tard`

- **Ligne** : 100
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Unit/Calendrier/CalendrierDesTerritoiresTest` · `test_saint_pierre_et_miquelon_change_d_heure_aux_dates_de_l_amerique_du_nord`
- **Entrée à créer** : `tests/Feature/Calendrier/HeureRepeteeTest` · `test_un_lien_d_inscription_demande_au_premier_passage_expire_24_heures_plus_tard` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : horloge : `$this->travelTo(self::enUtc('2026-10-25 00:30:00'))` ; `$this->travelTo(self::enUtc('2026-10-26 00:29:59'))` ; `$this->travelTo(self::enUtc('2026-10-26 00:30:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(InscriptionSociete::class)` ; `->fillForm(['siren' => SocieteFactory::sirenFictif(), 'type_activite' => TypeDActivite::Commerce->value, 'email' => 'nouvelle@exemple.fr', 'password'…` ; `->call('register')` ; `$this->get($mail->lien)`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertSame($enUtc($attendu), $obtenu === null ? null : $enUtc($obtenu), $message) ⟵ TestCase::assertMemeInstant()
2. $this->assertMemeInstant(self::enUtc('2026-10-26 00:30:00'), DemandeInscription::query()->sole()->expire_le)
3. $this->assertSame($enUtc($attendu), $obtenu === null ? null : $enUtc($obtenu), $message) ⟵ TestCase::assertMemeInstant()
4. $this->assertMemeInstant(self::enUtc('2026-10-26 00:30:00'), $mail->expireLe)
5. ->assertOk()
6. ->assertStatus(410)
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_lien_expire_au_premier_passage_est_refuse_pendant_le_second`

- **Ligne** : 122
- **Sort** : garder
- **Module** : 1
- **Clé** : `tests/Unit/Calendrier/CalendrierDesTerritoiresTest` · `test_saint_pierre_et_miquelon_change_d_heure_aux_dates_de_l_amerique_du_nord`
- **Entrée à créer** : `tests/Feature/Calendrier/HeureRepeteeTest` · `test_un_lien_expire_au_premier_passage_est_refuse_pendant_le_second` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : horloge : `$this->travelTo(self::enUtc('2026-10-25 00:39:59'))` ; `$this->travelTo(self::enUtc('2026-10-25 01:20:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `(new DemandeInscription)` ; `$this->get(InscriptionSociete::lienDeConfirmation($jeton))`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (4) :

~~~~~
1. ->assertOk()
2. ->assertStatus(410)
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_transmission_de_la_propriete_et_une_nouvelle_adresse_expirent_a_leur_instant`

- **Ligne** : 145
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Audit/HeureRepeteeTest` · `test_mention_dans_les_journaux_et_nulle_part_ailleurs`
- **Entrée à créer** : `tests/Feature/Calendrier/HeureRepeteeTest` · `test_une_transmission_de_la_propriete_et_une_nouvelle_adresse_expirent_a_leur_instant` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()`, `administrateurPretAReprendre()` ; horloge : `$this->travelTo(self::enUtc('2026-10-25 00:30:00'))` ; `$this->travelTo(self::enUtc('2026-10-26 00:29:59'))` ; `$this->travelTo(self::enUtc('2026-10-26 00:30:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->demanderLaTransmission($proprietaire, $this->administrateurPretAReprendre($magasin))` ; `app(DemanderUneNouvelleAdresseAction::class)` ; `->handle($proprietaire, 'nouvelle@boutique.test')` ; `app(TenantContext::class)` ; `app(ConfirmerNouvelleAdresseAction::class)` ; `->handle($jeton, $proprietaire->fresh())`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(ConfirmationNouvelleAdresseMail::class, $mail, "Aucun lien de confirmation n'est parti à {$adresse}.") ⟵ TestCase::jetonDeLAdresseEnAttente()
3. $this->assertTrue($transmission()->estValable())
4. $this->assertFalse($transmission()->estValable())
5. $this->assertThrows(fn () => app(ConfirmerNouvelleAdresseAction::class)->handle($jeton, $proprietaire->fresh()), AuthorizationException::class)
6. $this->assertSame('nouvelle@boutique.test', app(ConfirmerNouvelleAdresseAction::class)->handle($jeton, $proprietaire->fresh())->email)
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_code_de_courrier_expire_trente_jours_apres_son_envoi_a_la_meme_heure_de_paris`

- **Ligne** : 170
- **Sort** : garder
- **Module** : 1
- **Clé** : `tests/Unit/Calendrier/CalendrierDesTerritoiresTest` · `test_societe_et_journal_a_l_heure_de_paris`
- **Données de départ** : aides : `inscrireUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-10-20 10:00:00'))` ; `$this->travelTo(self::aParis('2026-11-19 09:59:59'))` ; `$this->travelTo(self::aParis('2026-11-19 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (6) :

~~~~~
1. $this->assertSame($enUtc($attendu), $obtenu === null ? null : $enUtc($obtenu), $message) ⟵ TestCase::assertMemeInstant()
2. $this->assertMemeInstant(self::aParis('2026-11-19 10:00:00'), $code()->expire_le)
3. $this->assertTrue($code()->estActif())
4. $this->assertFalse($code()->estActif())
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_acces_redonne_apres_une_connexion_du_premier_passage_est_signale`

- **Ligne** : 188
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Unit/Calendrier/CalendrierDesTerritoiresTest` · `test_saint_pierre_et_miquelon_change_d_heure_aux_dates_de_l_amerique_du_nord`
- **Entrée à créer** : `tests/Feature/Calendrier/HeureRepeteeTest` · `test_un_acces_redonne_apres_une_connexion_du_premier_passage_est_signale` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : aides : `ouvrirUneSociete()`, `membre()` ; horloge : `$this->travelTo(self::enUtc('2026-10-25 00:50:00'))` ; `$this->travelTo(self::enUtc('2026-10-25 01:10:00'))` ; `$this->travelTo(self::enUtc('2026-10-25 01:20:00'))` ; comptes : `$this->seConnecter($identifiant, self::MOT_DE_PASSE_CHOISI)` ; `$this->seConnecter($identifiant, 'nouveau-mot-de-passe-1')`.
- **Geste** : `app(RedonnerLAccesAction::class)` ; `->handle($responsable, $vendeur->refresh(), true, 'nouveau-mot-de-passe-1', (string) Str::uuid())`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertHasNoErrors()
3. ->assertHasNoErrors()
4. $this->assertSame(['Votre connexion précédente : le 25/10/2026 à 02:50', 'Votre accès a été redonné le 25/10/2026 à 02:10 par Julie Morel, en votre présence.'], collect(session('filament.notifications', []))->pluck('title')->values()->all(),)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_devis_emis_au_premier_passage_part_quand_l_envoi_est_demande_au_second`

- **Ligne** : 213
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Audit/HeureRepeteeTest` · `test_mention_dans_les_journaux_et_nulle_part_ailleurs`
- **Données de départ** : fabriques : `Client` ; aides : `ouvrirUneSociete()`, `proprietaireDe()`, `produit()` ; horloge : `$this->travelTo(self::enUtc('2026-10-25 00:50:00'))` ; `$this->travelTo(self::enUtc('2026-10-25 01:10:00'))` ; comptes : `$this->actingAs($this->proprietaireDe($magasin))`.
- **Geste** : `app(CreerDevisAction::class)` ; `->handle(self::auteur(), Client::factory()->create(), [['produit_id' => $this->produit()->id, 'quantite' => 1]], ['date_validite' => '2026-10-31'])` ; `app(EnvoyerDocumentAction::class)` ; `->handle(self::auteur(), $devis, 'client@exemple.fr', null)` ; `(new EnvoyerDocumentJob($magasin->id, $premier->id))` ; `->handle()` ; `->handle(self::auteur(), $devis->fresh(), 'client@exemple.fr', null)` ; `(new EnvoyerDocumentJob($magasin->id, $second->id))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame([StatutEnvoi::Envoye, StatutEnvoi::Envoye], [$premier->fresh()->statut, $second->fresh()->statut])
3. $this->assertSame([$premier->id, $second->id], Mail::sent(DocumentMail::class)->map(fn (DocumentMail $mail): int => $mail->envoi->id)->all())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_demande_d_envoi_anterieure_a_une_nouvelle_emission_n_envoie_pas_la_nouvelle_version`

- **Ligne** : 237
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Audit/HeureRepeteeTest` · `test_mention_dans_les_journaux_et_nulle_part_ailleurs`
- **Entrée à créer** : `tests/Feature/Calendrier/HeureRepeteeTest` · `test_une_demande_d_envoi_anterieure_a_une_nouvelle_emission_n_envoie_pas_la_nouvelle_version` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : fabriques : `Client` ; aides : `ouvrirUneSociete()`, `proprietaireDe()`, `produit()` ; horloge : `$this->travelTo(self::enUtc('2026-10-25 00:50:00'))` ; `$this->travelTo(self::enUtc('2026-10-25 01:10:00'))` ; comptes : `$this->actingAs($this->proprietaireDe($magasin))`.
- **Geste** : `app(CreerDevisAction::class)` ; `->handle(self::auteur(), Client::factory()->create(), [['produit_id' => $produit->id, 'quantite' => 1]], ['date_validite' => '2026-10-31'])` ; `app(EnvoyerDocumentAction::class)` ; `->handle(self::auteur(), $devis, 'client@exemple.fr', null)` ; `app(ModifierDevisAction::class)` ; `->handle(self::auteur(), $devis->fresh(), $devis->client, [['produit_id' => $produit->id, 'quantite' => 5]])` ; `->handle(self::auteur(), $modifie, 'client@exemple.fr', null)` ; `(new EnvoyerDocumentJob($magasin->id, $premier->id))` ….
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame([StatutEnvoi::Echec, StatutEnvoi::Envoye], [$premier->fresh()->statut, $second->fresh()->statut])
3. $this->assertSame([$second->id], Mail::sent(DocumentMail::class)->map(fn (DocumentMail $mail): int => $mail->envoi->id)->all())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_inscription_creee_au_premier_passage_se_clot_sans_code_et_libere_son_siren`

- **Ligne** : 262
- **Sort** : garder
- **Module** : 1
- **Clé** : `tests/Unit/Calendrier/CalendrierDesTerritoiresTest` · `test_saint_pierre_et_miquelon_change_d_heure_aux_dates_de_l_amerique_du_nord`
- **Entrée à créer** : `tests/Feature/Calendrier/HeureRepeteeTest` · `test_une_inscription_creee_au_premier_passage_se_clot_sans_code_et_libere_son_siren` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : aides : `inscrireUneSociete()` ; horloge : `$this->travelTo(self::enUtc('2026-10-25 00:30:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CloreLInscriptionAction::class)`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (5) :

~~~~~
1. $this->assertTrue(app(CloreLInscriptionAction::class)->cloreSansCode($societe, CarbonImmutable::now()))
2. $this->assertNotNull($societe->fresh()->close_le)
3. $this->assertSame($siren, $this->inscrireUneSociete($siren, 'seconde@exemple.fr')->siren)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_essais_de_connexion_du_premier_passage_comptent_dans_la_fenetre_d_une_heure`

- **Ligne** : 282
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Unit/Calendrier/CalendrierDesTerritoiresTest` · `test_saint_pierre_et_miquelon_change_d_heure_aux_dates_de_l_amerique_du_nord`
- **Données de départ** : aides : `membre()`, `ouvrirUneSociete()` ; horloge : `$this->travelTo(self::enUtc('2026-10-25 00:50:00'))` ; `$this->travelTo(self::enUtc('2026-10-25 01:10:00'))` ; `$this->travelTo(self::enUtc('2026-10-25 01:50:00'))` ; comptes : `$this->seConnecter("inconnu-{$rang}@exemple.fr", 'pas-le-bon')` ; `$this->seConnecter($identifiant, self::MOT_DE_PASSE_CHOISI)`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame(Connexion::MESSAGE_ECHEC, $this->erreur($this->seConnecter("inconnu-{$rang}@exemple.fr", 'pas-le-bon')), "échec {$rang}")
3. $this->assertSame(LimitationDesConnexions::message(LimitationDesConnexions::ATTENTE), $this->erreur($this->seConnecter($identifiant, self::MOT_DE_PASSE_CHOISI)))
4. $this->assertNull($this->erreur($this->seConnecter($identifiant, self::MOT_DE_PASSE_CHOISI)))
5. $this->assertAuthenticatedAs($vendeur)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_vente_au_premier_passage_et_une_au_second_signent_leur_decalage_et_le_verificateur_ne_signale_rien`

- **Ligne** : 310
- **Sort** : garder
- **Module** : 1
- **Clé** : `tests/Unit/Calendrier/CalendrierDesTerritoiresTest` · `test_saint_pierre_et_miquelon_change_d_heure_aux_dates_de_l_amerique_du_nord`
- **Entrée à créer** : `tests/Feature/Calendrier/HeureRepeteeTest` · `test_une_vente_au_premier_passage_et_une_au_second_signent_leur_decalage_et_le_verificateur_ne_signale_rien` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : fabriques : `Produit`, `Client` ; aides : `ouvrirUneSociete()` ; horloge : `$this->travelTo(self::enUtc('2026-10-25 00:30:00'))` ; `$this->travelTo(self::enUtc('2026-10-25 01:30:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->artisan('caisse:verifier')`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame([['20261025003000Z', '2026-10-25T02:30:00+02:00'], ['20261025013000Z', '2026-10-25T02:30:00+01:00']], [[$signe($premiere)['horodatage'], $signe($premiere)['donnees']['document']['date_emission']], [$signe($seconde)['horodatage'], $signe($seconde)['donnees']['document']['date_emission']]],)
3. ->expectsOutputToContain('Intégrité de la caisse sécurisée vérifiée : aucune anomalie.')
4. ->assertSuccessful()
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_releves_et_les_journaux_se_trient_dans_l_ordre_reel_des_deux_passages`

- **Ligne** : 335
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Audit/HeureRepeteeTest` · `test_mention_dans_les_journaux_et_nulle_part_ailleurs`
- **Données de départ** : fabriques : `Produit`, `Client` ; aides : `ouvrirUneSociete()`, `membre()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::enUtc('2026-10-25 00:50:00'))` ; `$this->travelTo(self::enUtc('2026-10-25 01:10:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(FermerSaCaisseAction::class)` ; `->handle($paul, $paul, (string) Str::uuid())` ; `->handle($julie, $julie, (string) Str::uuid())` ; `app(CaissesDeLaSociete::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame(['Julie', 'Paul'], $caisses['releves']->pluck('vendeur_nom')->all())
3. $this->assertSame(['25/10/2026 02:10', '25/10/2026 02:50'], $caisses['releves']->map(fn ($releve): string => Calendrier::deParis()->afficher($releve->cloturee_a, 'd/m/Y H:i'))->all(),)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_journal_des_evenements_dit_l_heure_d_ete_ou_d_hiver_pendant_l_heure_repetee`

- **Ligne** : 365
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Unit/Calendrier/CalendrierDesTerritoiresTest` · `test_saint_pierre_et_miquelon_change_d_heure_aux_dates_de_l_amerique_du_nord`
- **Données de départ** : fabriques : `Produit`, `Client` ; aides : `ouvrirUneSociete()`, `proprietaireDe()`, `responsableDeTest()` ; horloge : `$this->travelTo(self::enUtc('2026-10-25 00:30:00'))` ; `$this->travelTo(self::enUtc('2026-10-25 01:30:00'))` ; comptes : `$this->actingAs($this->proprietaireDe($magasin))`.
- **Geste** : `DB::transaction(fn (): EnregistrementFiscal => app(RegistreFiscal::class)->journaliser(CodeEvenement::ParametreDeConformite, ['parametre' => 'regime_…` ; `app(RegistreFiscal::class)` ; `Livewire::test(ListEnregistrementsFiscaux::class)` ; `Livewire::test(ViewEnregistrementFiscal::class, ['record' => $premier->getRouteKey()])` ; `Livewire::test(ConformiteApercu::class)` ; `->callAction('exporter_journal', ['du' => '2026-10-25', 'au' => '2026-10-25'])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertSeeInOrder(["25/10/2026 02:30:00 (heure d'hiver)", "25/10/2026 02:30:00 (heure d'été)"])
3. ->assertSee("25/10/2026 à 02:30:00 (heure d'été)")
4. ->assertSee('25/10/2026 à 02:30:00')
5. ->assertDontSee('(heure d')
6. $this->assertSame([["25/10/2026 02:30:00 (heure d'été)", '20261025003000Z'], ["25/10/2026 02:30:00 (heure d'hiver)", '20261025013000Z']], array_map(fn (array $ligne): array => [$ligne[1], $ligne[2]], $lignes),)
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
