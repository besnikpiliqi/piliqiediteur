# `tests/Feature/Societe/InscriptionSocieteTest.php`

- **Sort du fichier** : adapter
- **Module** : 2 (29), 1 (3)
- **Objet** : Inscription, vérification de la société et connexion du propriétaire.
- **Tests** : 32 ; **assertions** (développées dans les aides) : 230 ; sorts : adapter 22, garder 10

## `test_la_demande_envoie_un_lien_et_ne_cree_rien_avant_sa_confirmation`

- **Ligne** : 90
- **Sort** : adapter
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->demander()` ; `app(ServiceEnvoiRecommande::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (10) :

~~~~~
1. ->assertHasNoFormErrors()
2. ->assertSet('demandeEnvoyee', true)
3. ->assertSee(InscriptionSociete::MESSAGE_NEUTRE)
4. Mail::assertSent(DemandeInscriptionMail::class, fn (DemandeInscriptionMail $mail): bool => $mail->hasTo('jeanne@maboutique.fr') && str_starts_with($mail->lien, rtrim((string) config('app.url'), '/').'/inscription/'))
5. $this->assertSame(1, DemandeInscription::query()->count())
6. $this->assertSame([0, 0, 0], [Societe::query()->count(), User::query()->count(), Magasin::query()->count()])
7. $this->assertSame([], app(ServiceEnvoiRecommande::class)->envois())
8. $this->assertGuest()
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_demande_ne_demande_que_le_siren_le_type_d_activite_l_adresse_et_le_mot_de_passe`

- **Ligne** : 113
- **Sort** : adapter
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->demander()` ; `->keys()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (12) :

~~~~~
1. ->assertFormFieldExists('siren')
2. ->assertFormFieldExists('type_activite')
3. ->assertFormFieldExists('email')
4. ->assertFormFieldExists('password')
5. ->assertFormFieldExists('passwordConfirmation')
6. ->assertFormFieldDoesNotExist('name')
7. ->assertFormFieldDoesNotExist('nom_magasin')
8. ->assertFormFieldDoesNotExist('code')
9. ->assertFormFieldDoesNotExist('nic')
10. $this->assertSame(['code_activite', 'mot_de_passe', 'nomenclature_activite', 'siren', 'type_activite'], collect(DemandeInscription::query()->sole()->donnees)->keys()->sort()->values()->all())
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_confirmation_cree_la_societe_qui_attend_son_code_et_envoie_le_courrier`

- **Ligne** : 140
- **Sort** : adapter
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : horloge : `$this->travelTo(self::aParis('2026-10-12 10:00:00'))` ; comptes : ceux des aides, ou aucun ; constantes lues : `CONFIRMATION`, `SIREN`.
- **Geste** : `$this->demander()` ; `$this->post($lien, self::CONFIRMATION)` ; `app(ServiceEnvoiRecommande::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (12) :

~~~~~
1. $reponse->assertRedirect(TableauDeBord::getUrl(panel: 'societe', tenant: $societe))
2. ->assertHeader('Referrer-Policy', 'no-referrer')
3. $this->assertSame([self::SIREN, false, true], [$societe->siren, $societe->estValidee(), $societe->attendSonCode()])
4. $this->assertSame(['Jeanne DUPONT', 'jeanne@maboutique.fr', RoleSociete::Proprietaire, $societe->id], [$proprietaire->name, $proprietaire->email, $proprietaire->role_societe, (int) $proprietaire->societe_id],)
5. $this->assertNotNull($proprietaire->email_verified_at)
6. $this->assertSame([['Jeanne DUPONT', 'ENTREPRISE 100000009', '1 RUE DE LA REPUBLIQUE', '75001 PARIS'], true], [$envoi['destinataire']->lignes(), $envoi['remise_en_personne']],)
7. $this->assertSame([(int) $societe->id, self::SIREN, MotifCode::Verification, self::aParis('2026-10-12 10:00:00')->getTimestamp(), self::aParis('2026-11-11 10:00:00')->getTimestamp(), null, null], [(int) $code->societe_id, $code->siren, $code->motif, $code->envoye_le->getTimestamp(), $code->expire_le->getTimestamp(), $code->utilise_le, $code->annule_le],)
8. $this->assertSame([0, 0, 0, 0, 0], [Magasin::query()->count(), SiretMagasin::query()->count(), EnregistrementFiscal::withoutGlobalScopes()->count(), SequenceDocument::withoutGlobalScopes()->count(), PeriodeActivite::query()->count()],)
9. $this->assertAuthenticatedAs($proprietaire)
10. $this->assertNotNull(DemandeInscription::query()->sole()->consommee_le)
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_mot_de_passe_de_l_inscription_porte_l_asterisque_des_champs_obligatoires`

- **Ligne** : 181
- **Sort** : adapter
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(InscriptionSociete::class)`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertMatchesRegularExpression('/'.preg_quote(e($libelle), '/').$asterisque.'/u', $html, "Le champ « {$libelle} » ne porte pas l'astérisque des champs obligatoires.") ⟵ TestCase::assertAsterisquesDesChamps()
2. $this->assertStringContainsString(e($libelle), $html, "Le champ « {$libelle} » n'est pas sur la page.") ⟵ TestCase::assertAsterisquesDesChamps()
3. $this->assertDoesNotMatchRegularExpression('/'.preg_quote(e($libelle), '/').$asterisque.'/u', $html, "Le champ facultatif « {$libelle} » porte l'astérisque des champs obligatoires.") ⟵ TestCase::assertAsterisquesDesChamps()
4. $this->assertAsterisquesDesChamps($page->html(), ['Votre mot de passe', 'Confirmer le mot de passe'])
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_apres_le_lien_le_proprietaire_arrive_sur_la_liste_de_ses_premieres_etapes`

- **Ligne** : 195
- **Sort** : adapter
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : horloge : `$this->travelTo(self::aParis('2026-10-12 10:00:00'))` ; comptes : ceux des aides, ou aucun ; constantes lues : `CONFIRMATION`.
- **Geste** : `$this->demander()` ; `$this->followingRedirects()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (6) :

~~~~~
1. ->assertOk()
2. ->assertSeeTextInOrder(['Vos premières étapes', TableauDeBord::ETAPE_CODE_DU_COURRIER, TableauDeBord::ETAPE_PREMIER_MAGASIN, TableauDeBord::ETAPE_EQUIPE])
3. ->assertSee([PageDeVerification::getUrl(panel: 'societe', tenant: Societe::query()->sole()), MagasinResource::getUrl('create', panel: 'societe', tenant: Societe::query()->sole())], false)
4. ->assertSeeText('Le courrier recommandé est parti au représentant légal de votre entreprise, à l\'adresse de son siège : saisissez son code avant le 11/11/2026.')
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_identite_et_l_adresse_du_siege_sont_preremplies_depuis_sirene`

- **Ligne** : 208
- **Sort** : adapter
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `CONFIRMATION`.
- **Geste** : `$this->demander()` ; `$this->post($this->lienEnvoye(), self::CONFIRMATION)` ; `app(TenantContext::class)`.
- **Ce qui change** :
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (4) :

~~~~~
1. $this->assertSame(['raison_sociale' => 'SOCIETE FICTIVE 100000009', 'categorie_juridique_insee' => '5710', 'forme_juridique' => FormeJuridique::Sas, 'numero_tva' => 'FR88100000009', 'siege_adresse' => '1 RUE DE LA REPUBLIQUE', 'siege_code_postal' => '75001', 'siege_ville' => 'PARIS', 'capital_social' => null, 'immatriculation' => null,], $societe->only(['raison_sociale', 'categorie_juridique_insee', 'forme_juridique', 'numero_tva', 'siege_adresse', 'siege_code_postal', 'siege_ville', 'capital_social', 'immatriculation']))
2. $this->assertSame([[TypeVerification::SireneUnite, ResultatVerification::Concluante]], app(TenantContext::class)->runAsSociete($societe, fn (): array => VerificationSociete::query()->orderBy('id')->get()->map(fn (VerificationSociete $verification): array => [$verification->type, $verification->resultat])->all()),)
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_entreprise_cessee_ou_un_numero_inconnu_est_refuse`

- **Ligne** : 249
- **Sort** : garder
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : préparation : DataProvider ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->demander(['siren' => $siren])`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (5) :

~~~~~
1. ->assertHasFormErrors(['siren' => fn (array $reglesEnEchec, array $messages): bool => $messages === [$motif]])
2. $this->assertSame(0, DemandeInscription::query()->count())
3. Mail::assertNothingSent()
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_confirmation_sans_courrier_possible_ne_cree_rien_et_garde_le_lien`

- **Ligne** : 285
- **Sort** : adapter
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : préparation : DataProvider ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `CONFIRMATION`, `SIREN`.
- **Geste** : `$this->demander()` ; `$this->post($this->lienEnvoye(), self::CONFIRMATION)` ; `app(ServiceEnvoiRecommande::class)`.
- **Ce qui change** :
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (9) :

~~~~~
1. ->assertHasNoFormErrors()
2. ->assertOk()
3. ->assertSee($motif)
4. $this->assertSame([0, 0, 0], [Societe::query()->count(), User::query()->count(), CodeConfirmation::withoutGlobalScopes()->count()])
5. $this->assertSame([], app(ServiceEnvoiRecommande::class)->envois())
6. $this->assertNull(DemandeInscription::query()->sole()->consommee_le)
7. $this->assertGuest()
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_lien_garde_pendant_une_panne_inscrit_la_societe_une_fois_le_repertoire_revenu`

- **Ligne** : 305
- **Sort** : adapter
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `CONFIRMATION`.
- **Geste** : `$this->demander()` ; `$this->post($lien, self::CONFIRMATION)` ; `app(ServiceEnvoiRecommande::class)`.
- **Ce qui change** :
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (8) :

~~~~~
1. ->assertHasNoFormErrors()
2. ->assertOk()
3. ->assertSee(CreerSocieteAction::MESSAGE_REPERTOIRE_INDISPONIBLE)
4. ->assertRedirect()
5. $this->assertSame(['SOCIETE FICTIVE 100000009', FormeJuridique::Sas, '1 RUE DE LA REPUBLIQUE', true], [$societe->raison_sociale, $societe->forme_juridique, $societe->siege_adresse, $societe->attendSonCode()])
6. $this->assertCount(1, app(ServiceEnvoiRecommande::class)->envois())
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_ecran_repond_pareil_que_l_adresse_soit_libre_ou_non`

- **Ligne** : 340
- **Sort** : garder
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : préparation : DataProvider ; fabriques : `User` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `$this->demander()`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (6) :

~~~~~
1. ->assertHasNoFormErrors()
2. ->assertSet('demandeEnvoyee', true)
3. ->assertSee(InscriptionSociete::MESSAGE_NEUTRE)
4. ->assertDontSee(['déjà', 'ne peut pas être utilisé'])
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_siren_deja_pris_est_refuse_par_le_seul_message_qui_ne_revele_rien`

- **Ligne** : 374
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Inscription/InscrireUneSocieteTest` · `test_siren_deja_pris_refuse_sans_rien_dire_d_autre`
- **Données de départ** : préparation : DataProvider ; fabriques : `Societe`, `Magasin (avecLaSociete)` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `SIREN`.
- **Geste** : `app(TenantContext::class)` ; `$this->demander()` ; `app(ServiceEnvoiRecommande::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. ->assertHasFormErrors(['siren' => fn (array $reglesEnEchec, array $messages): bool => $messages === [CreerSocieteAction::MESSAGE_SIREN_PRIS]])
2. ->assertDontSee(['LES DELICES DE JEANNE', $gardien->created_at->format('d/m/Y'), 'validée', 'attend'])
3. $this->assertSame(0, DemandeInscription::query()->count())
4. Mail::assertNothingSent()
5. $this->assertSame([], app(ServiceEnvoiRecommande::class)->envois())
6. $this->assertSame([1, (int) $gardien->id], [Societe::query()->count(), (int) Societe::query()->sole()->id])
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_inscription_close_ou_une_societe_revoquee_libere_le_siren`

- **Ligne** : 410
- **Sort** : adapter
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : préparation : DataProvider ; aides : `inscrireUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun ; constantes lues : `SIREN`, `CONFIRMATION`.
- **Geste** : `app(TenantContext::class)` ; `$this->demander()` ; `$this->post($this->lienEnvoye(), self::CONFIRMATION)` ; `app(ServiceEnvoiRecommande::class)`.
- **Ce qui change** :
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (6) :

~~~~~
1. ->assertHasNoFormErrors()
2. ->assertRedirect()
3. $this->assertSame([self::SIREN, true, false], [$nouvelle->siren, $nouvelle->attendSonCode(), $avant->fresh()->attendSonCode()])
4. $this->assertCount(2, app(ServiceEnvoiRecommande::class)->envois())
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_base_refuse_une_seconde_societe_du_meme_siren_tant_que_la_premiere_le_garde`

- **Ligne** : 432
- **Sort** : garder
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/ReglesDeLaBase/SocieteTest` · `test_societes_siren_unique`
- **Données de départ** : fabriques : `Societe`, `Societe (validee)` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `SIREN`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (6) :

~~~~~
1. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => Societe::factory()->create(['siren' => self::SIREN])), UniqueConstraintViolationException::class)
2. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => Societe::factory()->validee()->create(['siren' => self::SIREN])), UniqueConstraintViolationException::class)
3. $this->assertSame([self::SIREN, self::SIREN], Societe::query()->orderBy('id')->pluck('siren')->all())
4. $this->assertTrue($seconde->attendSonCode())
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_confirmation_d_un_siren_pris_depuis_la_demande_est_refusee_sans_rien_reveler`

- **Ligne** : 452
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Inscription/InscrireUneSocieteTest` · `test_siren_deja_pris_refuse_sans_rien_dire_d_autre`
- **Données de départ** : fabriques : `Societe` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `SIREN`, `CONFIRMATION`.
- **Geste** : `$this->demander()` ; `$this->post($lien, self::CONFIRMATION)` ; `app(ServiceEnvoiRecommande::class)`.
- **Ce qui change** :
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (8) :

~~~~~
1. ->assertOk()
2. ->assertSee(CreerSocieteAction::MESSAGE_SIREN_PRIS)
3. ->assertDontSee('LES DELICES DE JEANNE')
4. $this->assertSame([(int) $gardien->id], Societe::query()->pluck('id')->map(intval(...))->all())
5. $this->assertSame([0, []], [User::query()->count(), app(ServiceEnvoiRecommande::class)->envois()])
6. $this->assertNull(DemandeInscription::query()->sole()->consommee_le)
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_adresse_deja_utilisee_recoit_un_e_mail_et_aucune_demande`

- **Ligne** : 473
- **Sort** : adapter
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : fabriques : `User` ; aides : `ouvrirUneSociete()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `$this->demander(['email' => 'Jeanne@MaBoutique.FR'])` ; `$this->demander(['email' => 'paul@maboutique.fr'])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (13) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertHasNoFormErrors()
3. ->assertSee(InscriptionSociete::MESSAGE_NEUTRE)
4. Mail::assertSent(CompteExistantMail::class, fn (CompteExistantMail $mail): bool => $mail->hasTo('jeanne@maboutique.fr') && $mail->urlDeConnexion === rtrim((string) config('app.url'), '/').'/app/login')
5. Mail::assertNotSent(DemandeInscriptionMail::class)
6. $this->assertSame(0, DemandeInscription::query()->count())
7. ->assertHasNoFormErrors()
8. ->assertSee(InscriptionSociete::MESSAGE_NEUTRE)
9. Mail::assertSent(DemandeInscriptionMail::class, fn (DemandeInscriptionMail $mail): bool => $mail->hasTo('paul@maboutique.fr'))
10. Mail::assertNotSent(CompteExistantMail::class, fn (CompteExistantMail $mail): bool => $mail->hasTo('paul@maboutique.fr'))
11. $this->assertSame(1, DemandeInscription::query()->count())
12. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
13. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_adresse_d_une_inscription_close_recoit_le_lien_d_une_nouvelle_inscription`

- **Ligne** : 504
- **Sort** : adapter
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : aides : `inscrireUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun ; constantes lues : `SIREN`, `CONFIRMATION`.
- **Geste** : `app(TenantContext::class)` ; `app(CloreLInscriptionAction::class)` ; `$this->demander()` ; `$this->post($this->lienEnvoye(), self::CONFIRMATION)`.
- **Ce qui change** :
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (7) :

~~~~~
1. ->assertHasNoFormErrors()
2. ->assertSee(InscriptionSociete::MESSAGE_NEUTRE)
3. Mail::assertNotSent(CompteExistantMail::class)
4. $this->assertSame([self::SIREN, true, 'jeanne@maboutique.fr'], [$nouvelle->siren, $nouvelle->attendSonCode(), $nouvelle->proprietaire()->sole()->email])
5. $this->assertNull($close->proprietaire()->sole()->email)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_proprietaire_inscrit_par_son_lien_peut_agir_des_son_inscription`

- **Ligne** : 528
- **Sort** : adapter
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : aides : `inscrireUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertTrue($proprietaire->peutAgir())
2. $this->assertNotNull($proprietaire->email_verified_at)
3. $this->assertMatchesRegularExpression('/^[1-9][0-9]{7}$/', (string) $proprietaire->identifiantDeConnexion())
4. $this->assertTrue($proprietaire->canAccessPanel(Filament::getPanel('societe')))
5. $this->assertTrue($proprietaire->can('creerUnMagasin', $societe))
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_liens_de_l_e_mail_d_un_compte_existant_viennent_d_app_url_jamais_de_la_requete`

- **Ligne** : 547
- **Sort** : garder
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : fabriques : `User` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->demander()`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (5) :

~~~~~
1. ->assertHasNoFormErrors()
2. Mail::assertSent(CompteExistantMail::class, fn (CompteExistantMail $mail): bool => $mail->urlDeConnexion === "{$racine}/app/login" && $mail->urlMotDePasseOublie === "{$racine}/app/password-reset/request")
3. $this->assertStringNotContainsString('pirate.example', Mail::sent(CompteExistantMail::class)->sole()->render())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_seul_l_hote_d_app_url_est_un_hote_de_confiance`

- **Ligne** : 567
- **Sort** : garder
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TrustHosts::class)` ; `app(Kernel::class)`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (4) :

~~~~~
1. $this->assertTrue(app(Kernel::class)->hasMiddleware(TrustHosts::class))
2. $this->assertSame([true, false], [$estDeConfiance((string) parse_url((string) config('app.url'), PHP_URL_HOST)), $estDeConfiance('pirate.example')])
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_entrees_d_audit_de_l_inscription_ont_le_proprietaire_pour_auteur`

- **Ligne** : 582
- **Sort** : adapter
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `CONFIRMATION`.
- **Geste** : `$this->demander()` ; `$this->post($this->lienEnvoye(), self::CONFIRMATION)` ; `app(TenantContext::class)`.
- **Ce qui change** :
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (3) :

~~~~~
1. $this->assertSame([['verification_enregistree', 'membre', $proprietaire->id, 'Jeanne DUPONT'], ['societe_inscrite', 'membre', $proprietaire->id, 'Jeanne DUPONT'], ['code_envoye', 'membre', $proprietaire->id, 'Jeanne DUPONT'],], app(TenantContext::class)->runAsSociete($societe, fn (): array => EntreeAudit::query()->orderBy('id')->get() ->map(fn (EntreeAudit $entree): array => [$entree->action->value, $entree->origine, (int) $entree->auteur_id, $entree->auteur_libelle])->all()),)
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_sas_que_le_repertoire_nomme_avec_le_mot_ei_s_inscrit_et_complete_son_identite`

- **Ligne** : 608
- **Sort** : adapter
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `SIREN`, `CONFIRMATION`.
- **Geste** : `app(RepertoireSirene::class)` ; `$this->demander()` ; `$this->post($this->lienEnvoye(), self::CONFIRMATION)` ; `app(TenantContext::class)` ; `app(ModifierIdentiteSocieteAction::class)` ; `->handle($societe->proprietaire, $societe, ['capital_social' => '1000', 'immatriculation' => 'RCS Paris'])` ; `->handle($societe->proprietaire, $societe->fresh(), ['raison_sociale' => 'EI CONSEIL'])`.
- **Ce qui change** :
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (6) :

~~~~~
1. ->assertRedirect()
2. $this->assertSame(['EI SOLUTIONS', FormeJuridique::Sas], [$societe->raison_sociale, $societe->forme_juridique])
3. $this->assertSame(['EI SOLUTIONS', '1000.00', []], [$societe->fresh()->raison_sociale, $societe->fresh()->capital_social, $societe->fresh()->mentionsLegalesManquantes()])
4. $this->assertThrows(fn () => app(ModifierIdentiteSocieteAction::class)->handle($societe->proprietaire, $societe->fresh(), ['raison_sociale' => 'EI CONSEIL']), fn (ValidationException $refus): bool => $refus->errors() === ['raison_sociale' => [ModifierIdentiteSocieteAction::MESSAGE_MENTION_EI]],)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_seule_des_deux_demandes_du_meme_siren_devient_une_inscription`

- **Ligne** : 633
- **Sort** : adapter
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; `$this->travel(61)` ; comptes : ceux des aides, ou aucun ; constantes lues : `CONFIRMATION`, `SIREN`.
- **Geste** : `$this->demander()` ; `$this->demander(['email' => 'paul@autre.fr'])` ; `$this->post($premierLien, self::CONFIRMATION)` ; `$this->post($secondLien, self::CONFIRMATION)` ; `app(ServiceEnvoiRecommande::class)`.
- **Ce qui change** :
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (8) :

~~~~~
1. ->assertRedirect()
2. ->assertOk()
3. ->assertSee(CreerSocieteAction::MESSAGE_SIREN_PRIS)
4. $this->assertSame([self::SIREN], Societe::query()->pluck('siren')->all())
5. $this->assertSame(['jeanne@maboutique.fr'], User::query()->pluck('email')->all())
6. $this->assertCount(1, app(ServiceEnvoiRecommande::class)->envois())
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_au_dela_de_cinq_courriers_par_jour_depuis_une_adresse_ip_la_confirmation_attend`

- **Ligne** : 658
- **Sort** : adapter
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : horloge : `$this->travelTo(self::aParis('2026-10-12 10:00:00'))` ; `$this->travel(61)` ; `$this->travelTo(self::aParis('2026-10-13 10:03:00'))` ; comptes : ceux des aides, ou aucun ; constantes lues : `CONFIRMATION`.
- **Geste** : `$this->demander(['siren' => SocieteFactory::sirenFictif(), 'email' => "societe{$rang}@exemple.fr"])` ; `$this->post($this->lienEnvoye(), self::CONFIRMATION)` ; `$this->demander(['email' => 'sixieme@exemple.fr'])` ; `$this->post($lien, self::CONFIRMATION)` ; `app(ServiceEnvoiRecommande::class)`.
- **Ce qui change** :
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (11) :

~~~~~
1. ->assertHasNoFormErrors()
2. ->assertRedirect()
3. ->assertHasNoFormErrors()
4. ->assertOk()
5. ->assertSee(ConfirmerInscriptionController::MESSAGE_TROP_DE_COURRIERS)
6. $this->assertSame([5, 5], [Societe::query()->count(), count(app(ServiceEnvoiRecommande::class)->envois())])
7. $this->assertNull(DemandeInscription::query()->where('email', 'sixieme@exemple.fr')->sole()->consommee_le)
8. ->assertRedirect()
9. $this->assertSame([6, 6], [Societe::query()->count(), count(app(ServiceEnvoiRecommande::class)->envois())])
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_lien_expire_apres_24_heures`

- **Ligne** : 684
- **Sort** : adapter
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; `$this->travel(24)` ; `$this->travel(1)` ; comptes : ceux des aides, ou aucun ; constantes lues : `CONFIRMATION`.
- **Geste** : `$this->demander()` ; `$this->get($lien)` ; `$this->post($lien, self::CONFIRMATION)`.
- **Ce qui change** :
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (8) :

~~~~~
1. ->assertStatus(410)
2. ->assertSee(ConfirmerInscriptionController::MESSAGE_LIEN_INVALIDE)
3. ->assertStatus(410)
4. ->assertSee(ConfirmerInscriptionController::MESSAGE_LIEN_INVALIDE)
5. $this->assertSame(0, Societe::query()->count())
6. $this->assertGuest()
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_lien_ne_sert_qu_une_fois_et_l_ouverture_seule_ne_le_consomme_pas`

- **Ligne** : 705
- **Sort** : adapter
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `CONFIRMATION`.
- **Geste** : `$this->demander()` ; `$this->get($lien)` ; `$this->post($lien, self::CONFIRMATION)`.
- **Ce qui change** :
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (11) :

~~~~~
1. ->assertOk()
2. ->assertSeeText('Confirmer l\'inscription')
3. ->assertHeader('Referrer-Policy', 'no-referrer')
4. ->assertOk()
5. $this->assertSame([0, null], [Societe::query()->count(), DemandeInscription::query()->sole()->consommee_le])
6. ->assertRedirect()
7. ->assertStatus(410)
8. ->assertSee(ConfirmerInscriptionController::MESSAGE_LIEN_INVALIDE)
9. $this->assertSame(1, Societe::query()->count())
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_jeton_n_est_jamais_stocke_en_clair`

- **Ligne** : 726
- **Sort** : garder
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `SIREN`.
- **Geste** : `$this->demander()`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (7) :

~~~~~
1. $this->assertSame(hash('sha256', $jeton), $ligne['jeton_hache'])
2. $this->assertStringNotContainsString($jeton, implode('|', array_map(strval(...), $ligne)))
3. $this->assertStringNotContainsString(self::SIREN, $ligne['donnees'])
4. $this->assertStringNotContainsString('mot-de-passe-sur', $ligne['donnees'])
5. $this->assertNotSame('mot-de-passe-sur', DemandeInscription::query()->sole()->donnees['mot_de_passe'])
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_quatrieme_essai_dans_l_heure_pour_un_meme_siren_et_une_meme_adresse_est_refuse`

- **Ligne** : 745
- **Sort** : garder
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; `$this->travel(61)` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->demander()`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (7) :

~~~~~
1. ->assertHasNoFormErrors()
2. ->assertHasNoFormErrors()
3. ->assertSee(InscriptionSociete::MESSAGE_NEUTRE)
4. $this->assertSame(3, DemandeInscription::query()->count())
5. Mail::assertSent(DemandeInscriptionMail::class, 3)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_tiers_ne_sature_pas_le_siren_d_une_entreprise`

- **Ligne** : 766
- **Sort** : garder
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; `$this->travel(61)` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->demander(['email' => 'tiers@ailleurs.fr'])` ; `$this->demander(['email' => 'jeanne@maboutique.fr'])`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (5) :

~~~~~
1. ->assertHasNoFormErrors()
2. Mail::assertSent(DemandeInscriptionMail::class, fn (DemandeInscriptionMail $mail): bool => $mail->hasTo('jeanne@maboutique.fr'))
3. $this->assertSame(1, DemandeInscription::query()->where('email', 'jeanne@maboutique.fr')->count())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_siren_a_cle_invalide_ou_fait_de_zeros_est_refuse`

- **Ligne** : 796
- **Sort** : garder
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : préparation : DataProvider ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->demander(['siren' => $siren])`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (4) :

~~~~~
1. ->assertHasFormErrors(['siren' => fn (array $reglesEnEchec, array $messages): bool => in_array(SirenValide::MESSAGE, $messages, true)])
2. $this->assertSame(0, DemandeInscription::query()->count())
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_confirmation_refusee_ne_laisse_ni_societe_ni_compte`

- **Ligne** : 811
- **Sort** : adapter
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; `$this->travel(61)` ; comptes : ceux des aides, ou aucun ; constantes lues : `CONFIRMATION`.
- **Geste** : `$this->demander()` ; `$this->demander(['siren' => '200000008'])` ; `$this->post($premierLien, self::CONFIRMATION)` ; `$this->post($secondLien, self::CONFIRMATION)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (7) :

~~~~~
1. ->assertOk()
2. ->assertSee('Cette adresse e-mail ne peut pas être utilisée.')
3. $this->assertSame([1, 1, 0], [Societe::query()->count(), User::query()->count(), Magasin::query()->count()])
4. $this->assertNull(DemandeInscription::query()->where('jeton_hache', DemandeInscription::empreinte(basename(parse_url($secondLien, PHP_URL_PATH))))->sole()->consommee_le)
5. $this->assertGuest()
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_panneau_societe_n_a_aucune_inscription`

- **Ligne** : 830
- **Sort** : adapter
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (4) :

~~~~~
1. $this->assertSame([false, false], [$panneau->hasRegistration(), $panneau->hasTenantRegistration()])
2. $this->assertSame([false, false], [Route::has('filament.societe.auth.register'), Route::has('filament.societe.tenant.registration')])
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_demandes_expirees_sont_purgees`

- **Ligne** : 842
- **Sort** : garder
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : horloge : `$this->travelTo(self::aParis('2026-10-09 12:00:00'))` ; comptes : ceux des aides, ou aucun ; constantes lues : `SIREN`.
- **Geste** : `(new DemandeInscription)` ; `$this->artisan('app:purger-demandes-inscription')`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (7) :

~~~~~
1. ->expectsOutput('2 demande(s) d\'inscription effacée(s).')
2. ->assertSuccessful()
3. $this->assertSame([$expireeDepuis47Heures->id, $valable->id], DemandeInscription::query()->orderBy('id')->pluck('id')->all())
4. $this->assertModelMissing($expireeDepuis49Heures)
5. $this->assertModelMissing($confirmeeEtExpireeDepuis49Heures)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
