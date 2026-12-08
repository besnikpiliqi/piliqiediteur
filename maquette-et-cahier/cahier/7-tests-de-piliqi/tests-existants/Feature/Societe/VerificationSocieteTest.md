# `tests/Feature/Societe/VerificationSocieteTest.php`

- **Sort du fichier** : adapter
- **Module** : 2 (37)
- **Objet** : Inscription, vérification de la société et connexion du propriétaire.
- **Tests** : 37 ; **assertions** (développées dans les aides) : 364 ; sorts : adapter 14, garder 23

## `test_le_courrier_part_au_representant_legal_du_registre_a_l_adresse_officielle_du_siege`

- **Ligne** : 127
- **Sort** : garder
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : aides : `inscrireUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-10-05 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-20 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `app(EnvoyerCodeDeConfirmationAction::class)`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (9) :

~~~~~
1. $this->assertSame(['Jeanne DUPONT', "ENTREPRISE {$siren}", '1 RUE DE LA REPUBLIQUE', '75001 PARIS'], collect($this->envois()->envois())->sole()['destinataire']->lignes())
2. $this->assertSame(['Claire LEROY', "ENTREPRISE {$siren}", '1 RUE DE LA REPUBLIQUE', '75001 PARIS'], $envoi['destinataire']->lignes())
3. $this->assertSame($envoi['destinataire']->enTableau(), $second->destinataire)
4. $this->assertTrue($envoi['remise_en_personne'])
5. $this->assertStringContainsString('Claire LEROY', $texte)
6. $this->assertStringNotContainsString($saisi, $texte)
7. $this->assertStringNotContainsString($saisi, json_encode(DB::table('codes_confirmation')->get(), JSON_THROW_ON_ERROR | JSON_UNESCAPED_UNICODE))
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_personne_morale_dirigeante_recoit_le_courrier_a_l_attention_de_son_representant`

- **Ligne** : 159
- **Sort** : garder
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : aides : `inscrireUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (5) :

~~~~~
1. $this->assertSame(['HOLDING DUPONT', DestinataireDuCourrier::A_L_ATTENTION_DE_SON_REPRESENTANT, "ENTREPRISE {$siren}", '1 RUE DE LA REPUBLIQUE', '75001 PARIS'], $envoi['destinataire']->lignes())
2. $this->assertStringContainsString(DestinataireDuCourrier::A_L_ATTENTION_DE_SON_REPRESENTANT, $this->texteDuPdf($envoi['pdf']))
3. $this->assertSame('HOLDING DUPONT', $societe->proprietaire->name)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_sans_adresse_au_registre_le_courrier_part_au_siege_du_repertoire_et_sinon_aucun_ne_part`

- **Ligne** : 179
- **Sort** : garder
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : aides : `inscrireUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (6) :

~~~~~
1. $this->assertSame([AdressePostale::SOURCE_SIRENE, ['Jeanne DUPONT', "SOCIETE FICTIVE {$siren}", '1 RUE DE LA REPUBLIQUE', '75001 PARIS']], [$destinataire->adresse->source, $destinataire->lignes()])
2. $this->assertThrows(fn () => $this->inscrireUneSociete($partielle), fn (ValidationException $refus): bool => $refus->errors() === ['siren' => [DestinataireOfficiel::MESSAGE_AUCUNE_ADRESSE]],)
3. $this->assertCount(1, $this->envois()->envois())
4. $this->assertFalse(Societe::sirenPris($partielle))
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_courrier_est_une_page_a4_avec_le_code_l_adresse_courte_et_un_qr_code_qui_n_ouvre_que_la_page`

- **Ligne** : 206
- **Sort** : garder
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : aides : `inscrireUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-10-05 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CourrierDeCode::class)`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (10) :

~~~~~
1. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::codeDuCourrier()
2. $this->assertSame(['0.000 0.000 595.280 841.890'], array_column($this->pagesDuPdf($envoi['pdf']), 'format'))
3. $this->assertStringContainsString($attendu, $texte)
4. $this->assertSame(rtrim((string) config('app.url'), '/')."/code/{$siren}", $adresse)
5. $this->assertSame(rtrim(preg_replace('#^https?://#', '', (string) config('app.url')), '/').'/code', CourrierDeCode::adresseCourte())
6. $this->assertStringContainsString('src="'.QrCode::uriDeDonnees($adresse).'"', $html)
7. $this->assertSame(QrCode::svg($adresse), base64_decode(substr(QrCode::uriDeDonnees($adresse), strlen('data:image/svg+xml;base64,')), true))
8. $this->assertStringNotContainsString(str_replace('-', '', $code), $adresse)
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_code_vaut_jusqu_au_jour_et_a_l_heure_que_le_courrier_imprime`

- **Ligne** : 234
- **Sort** : garder
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : aides : `inscrireUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-10-05 10:00:00'))` ; `$this->travelTo(self::aParis('2026-11-04 09:59:59'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CourrierDeCode::class)` ; `$this->saisirCommeLInscrit($societe, $code)`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (7) :

~~~~~
1. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::codeDuCourrier()
2. $this->assertStringContainsString('Ce code est valable jusqu\'au 04/11/2026 à 10:00 (heure de Paris) et ne sert qu\'une fois.', $html)
3. $this->assertStringContainsString('Sans code saisi d\'ici là, l\'inscription sera close.', $html)
4. $this->assertSame(1, substr_count($html, '04/11/2026'))
5. $this->assertTrue($societe->fresh()->estValidee())
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_code_est_hache_unique_valable_trente_jours_et_a_usage_unique`

- **Ligne** : 260
- **Sort** : garder
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : aides : `inscrireUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-10-05 10:00:00'))` ; `$this->travelTo(self::aParis('2026-11-04 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `$this->saisirCommeLInscrit($societe, $code)` ; `$this->saisirCommeLInscrit($autre, strtolower(str_replace('-', ' ', $codeDeLAutre)))` ; `$this->saisirCommeLInscrit($autre, $codeDeLAutre)`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (15) :

~~~~~
1. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::codeDuCourrier()
2. $this->assertMatchesRegularExpression('/^[0-9A-HJKMNP-TV-Z]{4}-[0-9A-HJKMNP-TV-Z]{4}-[0-9A-HJKMNP-TV-Z]{4}$/', $code)
3. $this->assertStringNotContainsString(str_replace('-', '', $code), $base)
4. $this->assertStringNotContainsString($code, $base)
5. $this->assertTrue(Hash::check(str_replace('-', '', $code), $actif->code_hache))
6. $this->assertSame($enUtc($attendu), $obtenu === null ? null : $enUtc($obtenu), $message) ⟵ TestCase::assertMemeInstant()
7. $this->assertMemeInstant(self::aParis('2026-11-04 10:00:00'), $actif->expire_le)
8. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => app(TenantContext::class)->runAsSociete($societe, fn (): bool => $actif->replicate()->save())), UniqueConstraintViolationException::class)
9. $this->assertThrows(fn () => $this->saisirCommeLInscrit($societe, $code), fn (ValidationException $refus): bool => $refus->errors() === ['code' => [SaisirCodeDeConfirmationAction::MESSAGE_CODE_FAUX]])
10. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::codeDuCourrier()
11. $this->assertTrue($autre->fresh()->estValidee())
12. $this->assertThrows(fn () => $this->saisirCommeLInscrit($autre, $codeDeLAutre), fn (ValidationException $refus): bool => $refus->errors() === ['code' => [SaisirCodeDeConfirmationAction::MESSAGE_CODE_FAUX]])
13. $this->assertSame(1, $this->lignes($autre, TypeVerification::Courrier)->count())
14. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
15. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_code_de_courrier_ne_s_efface_qu_apres_la_fin_de_sa_conservation`

- **Ligne** : 291
- **Sort** : garder
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : aides : `inscrireUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `DB::table('codes_confirmation')`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (7) :

~~~~~
1. $this->assertThrows($effacer, QueryException::class, 'codes_confirmation : suppression refusée avant la fin de la conservation')
2. $this->assertSame(1, $conserverJusquAu($this->maintenantSelonLaBase()->addHours(24)))
3. $this->assertThrows($effacer, QueryException::class, 'codes_confirmation : suppression refusée avant la fin de la conservation')
4. $this->assertSame(1, $conserverJusquAu($this->maintenantSelonLaBase()->subMinute()))
5. $this->assertSame(1, $effacer())
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_page_du_code_limite_les_saisies_par_adresse_ip`

- **Ligne** : 310
- **Sort** : garder
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : aides : `inscrireUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->saisirCommeLInscrit($societe, self::codeFaux($code), '203.0.113.7')` ; `$this->saisirCommeLInscrit($societe, $code, '203.0.113.7')` ; `$this->saisirCommeLInscrit($societe, $code, '198.51.100.4')`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (7) :

~~~~~
1. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::codeDuCourrier()
2. $this->assertThrows(fn () => $this->saisirCommeLInscrit($societe, self::codeFaux($code), '203.0.113.7'), fn (ValidationException $refus): bool => $refus->errors() === ['code' => [SaisirCodeDeConfirmationAction::MESSAGE_CODE_FAUX]])
3. $this->assertThrows(fn () => $this->saisirCommeLInscrit($societe, $code, '203.0.113.7'), fn (ValidationException $refus): bool => $refus->errors() === ['code' => [SaisirCodeDeConfirmationAction::MESSAGE_TROP_DE_SAISIES]])
4. $this->assertFalse($societe->fresh()->estValidee())
5. $this->assertTrue($societe->fresh()->estValidee())
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_code_faux_se_compte_et_s_inscrit_sans_jamais_annuler_le_courrier`

- **Ligne** : 332
- **Sort** : garder
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : aides : `inscrireUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->saisirCommeLInscrit($societe, self::codeFaux($code))` ; `$this->saisirCommeLInscrit($societe, $code)`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (8) :

~~~~~
1. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::codeDuCourrier()
2. $this->assertThrows(fn () => $this->saisirCommeLInscrit($societe, self::codeFaux($code)), ValidationException::class)
3. $this->assertSame([3, null, null], [$actif->tentatives, $actif->annule_le, $actif->utilise_le])
4. $this->assertSame([['faux', 1], ['faux', 2], ['faux', 3]], $this->audit($societe, ActionAuditee::CodeSaisi)->map(fn (EntreeAudit $entree): array => [$entree->nouvelles_valeurs['resultat'], $entree->nouvelles_valeurs['tentatives']])->all())
5. $this->assertTrue($societe->fresh()->estValidee())
6. $this->assertSame(['juste', 4], [$this->audit($societe, ActionAuditee::CodeSaisi)->last()->nouvelles_valeurs['resultat'], $this->audit($societe, ActionAuditee::CodeSaisi)->last()->nouvelles_valeurs['tentatives']])
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_siren_inconnu_sans_courrier_ou_mal_forme_recoit_la_meme_reponse_qu_un_code_faux`

- **Ligne** : 356
- **Sort** : garder
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : aides : `inscrireUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `NOUVEAU_MOT_DE_PASSE`.
- **Geste** : `$this->saisirCommeLInscrit($validee, $codeDeLaValidee)` ; `app(TenantContext::class)` ; `$this->refuserParLEditeur($close)` ; `app(SaisirCodeDeConfirmationAction::class)` ; `->handle($siren, $saisie, 'quelquun@exemple.fr', self::NOUVEAU_MOT_DE_PASSE, self::NOUVEAU_MOT_DE_PASSE, '192.0.2.10')`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (7) :

~~~~~
1. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::codeDuCourrier()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::codeDuCourrier()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::codeDuCourrier()
4. $this->assertThrows(fn () => app(SaisirCodeDeConfirmationAction::class)->handle($siren, $saisie, 'quelquun@exemple.fr', self::NOUVEAU_MOT_DE_PASSE, self::NOUVEAU_MOT_DE_PASSE, '192.0.2.10'), $memeReponse)
5. $this->assertSame([false, true, false], [$enCours->fresh()->estValidee(), $validee->fresh()->estValidee(), $close->fresh()->estValidee()])
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_personne_inscrite_qui_saisit_le_code_valide_la_societe_et_garde_ses_comptes`

- **Ligne** : 382
- **Sort** : adapter
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : aides : `inscrireUneSociete()`, `creerLeMagasinDuSiege()`, `administrateur()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->creerLeMagasinDuSiege($societe)` ; `$this->saisirLeCodeDuCourrier($societe)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (10) :

~~~~~
1. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
2. $this->assertTrue($proprietaire->is($inscrit))
3. $this->assertTrue($societe->fresh()->estValidee())
4. $this->assertSame(StatutCompte::Actif, $compte->refresh()->statut)
5. $this->assertSame([ResultatVerification::Concluante, 'recommande', ['siren', 'envoi_id', 'motif', 'source_adresse', 'reference_envoi']], [$courrier->resultat, $courrier->fournisseur, array_keys($courrier->details)])
6. $this->assertSame(['code_du_courrier', $inscrit->id, [$magasin->siret]], [$validation->nouvelles_valeurs['preuve'], $validation->nouvelles_valeurs['proprietaire']['id'], $validation->nouvelles_valeurs['sirets']])
7. $this->assertTrue($inscrit->refresh()->signeLesAttestationsDansLApplication())
8. $this->assertSame('Votre société est validée', $inscrit->notifications()->sole()->data['title'])
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_autre_personne_qui_saisit_le_code_devient_proprietaire_et_les_comptes_d_avant_sont_retires`

- **Ligne** : 415
- **Sort** : adapter
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : aides : `inscrireUneSociete()`, `creerLeMagasinDuSiege()`, `administrateur()`, `membre()`, `ouvrirUneSessionAilleurs()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `NOUVEAU_MOT_DE_PASSE`.
- **Geste** : `$this->creerLeMagasinDuSiege($societe)` ; `app(TenantContext::class)` ; `app(SaisirCodeDeConfirmationAction::class)` ; `->handle((string) $societe->siren, $code, 'Representante@Exemple.FR', self::NOUVEAU_MOT_DE_PASSE, self::NOUVEAU_MOT_DE_PASSE, '127.0.0.1')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (17) :

~~~~~
1. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::codeDuCourrier()
2. $this->assertSame([null, 'representante@exemple.fr', RoleSociete::Proprietaire, 'Jeanne DUPONT', StatutCompte::Actif], [$nouveau->email, $nouveau->nouvelle_adresse, $nouveau->role_societe, $nouveau->name, $nouveau->statut])
3. $this->assertNotSame($inscrit->id, $nouveau->id)
4. $this->assertMatchesRegularExpression('/^[1-9][0-9]{7}$/D', (string) $nouveau->identifiantDeConnexion())
5. $this->assertTrue(Hash::check(self::NOUVEAU_MOT_DE_PASSE, $nouveau->password))
6. $this->assertTrue($societe->fresh()->estValidee())
7. $this->assertTrue($nouveau->signeLesAttestationsDansLApplication())
8. $this->assertSame([StatutCompte::Retire, $nouveau->id], [$compte->statut, (int) $compte->statut_change_par])
9. $this->assertSame(0, DB::table('sessions')->where('user_id', $compte->getKey())->count(), 'Une session de ce compte reste ouverte.') ⟵ TestCase::assertSessionsFermees()
10. $this->assertNotSame('jeton-de-l-autre-appareil', $compte->refresh()->getRememberToken(), 'Le « se souvenir de moi » de ce compte vaut toujours.') ⟵ TestCase::assertSessionsFermees()
11. $this->assertSessionsFermees($compte)
12. $this->assertSame([RoleSociete::Administrateur, null], [$inscrit->role_societe, $inscrit->email_verified_at])
13. $this->assertSame([$nouveau->id], User::query()->where('societe_id', $societe->id)->where('role_societe', RoleSociete::Proprietaire->value)->pluck('id')->all())
14. $this->assertCount(1, $this->audit($societe, ActionAuditee::ProprieteReprise))
15. $this->assertSame($nouveau->id, $this->audit($societe, ActionAuditee::SocieteValidee)->sole()->nouvelles_valeurs['proprietaire']['id'])
16. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
17. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_adresse_de_l_inscription_avec_un_autre_mot_de_passe_est_refusee_sans_rien_changer`

- **Ligne** : 452
- **Sort** : garder
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : aides : `inscrireUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `app(SaisirCodeDeConfirmationAction::class)` ; `->handle((string) $societe->siren, $code, (string) $inscrit->email, 'devine-au-hasard', 'devine-au-hasard', '127.0.0.1')`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (6) :

~~~~~
1. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::codeDuCourrier()
2. $this->assertThrows(fn () => app(SaisirCodeDeConfirmationAction::class)->handle((string) $societe->siren, $code, (string) $inscrit->email, 'devine-au-hasard', 'devine-au-hasard', '127.0.0.1'), fn (ValidationException $refus): bool => $refus->errors() === ['password' => [SaisirCodeDeConfirmationAction::MESSAGE_MOT_DE_PASSE_DE_L_INSCRIPTION]],)
3. $this->assertSame([false, null, 0], [$societe->fresh()->estValidee(), $actif->utilise_le, $actif->tentatives])
4. $this->assertSame([$inscrit->id], User::query()->where('societe_id', $societe->id)->pluck('id')->all())
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_autre_personne_choisit_un_mot_de_passe_conforme_et_une_adresse_libre`

- **Ligne** : 475
- **Sort** : garder
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : aides : `inscrireUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `NOUVEAU_MOT_DE_PASSE`.
- **Geste** : `app(TenantContext::class)` ; `app(SaisirCodeDeConfirmationAction::class)` ; `->handle((string) $societe->siren, $code, $email, $motDePasse, $confirmation, '127.0.0.1')`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (8) :

~~~~~
1. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::codeDuCourrier()
2. $this->assertThrows($saisir('nouvelle@exemple.fr', '12345678', '12345678'), fn (ValidationException $refus): bool => array_keys($refus->errors()) === ['password'])
3. $this->assertThrows($saisir('nouvelle@exemple.fr', self::NOUVEAU_MOT_DE_PASSE, 'un-autre-mot-de-passe'), fn (ValidationException $refus): bool => array_keys($refus->errors()) === ['password'])
4. $this->assertThrows($saisir((string) $autreProprietaire->email, self::NOUVEAU_MOT_DE_PASSE, self::NOUVEAU_MOT_DE_PASSE), fn (ValidationException $refus): bool => $refus->errors() === ['email' => [CreerSocieteAction::MESSAGE_ADRESSE_INUTILISABLE]])
5. $this->assertSame([false, null], [$societe->fresh()->estValidee(), $actif->utilise_le])
6. $this->assertSame(1, User::query()->where('societe_id', $societe->id)->count())
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_page_du_code_marque_d_un_asterisque_chaque_champ_obligatoire`

- **Ligne** : 497
- **Sort** : garder
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->get(route('code.afficher'))`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (7) :

~~~~~
1. ->assertOk()
2. $this->assertMatchesRegularExpression('/'.preg_quote(e($libelle), '/').$asterisque.'/u', $html, "Le champ « {$libelle} » ne porte pas l'astérisque des champs obligatoires.") ⟵ TestCase::assertAsterisquesDesChamps()
3. $this->assertStringContainsString(e($libelle), $html, "Le champ « {$libelle} » n'est pas sur la page.") ⟵ TestCase::assertAsterisquesDesChamps()
4. $this->assertDoesNotMatchRegularExpression('/'.preg_quote(e($libelle), '/').$asterisque.'/u', $html, "Le champ facultatif « {$libelle} » porte l'astérisque des champs obligatoires.") ⟵ TestCase::assertAsterisquesDesChamps()
5. $this->assertAsterisquesDesChamps($page->getContent(), ['SIREN', 'Code du courrier (XXXX-XXXX-XXXX)', 'Adresse e-mail', 'Mot de passe'], ['Confirmation du mot de passe (si vous le choisissez maintenant)'])
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_page_du_code_s_ouvre_par_le_qr_code_avec_le_siren_rempli_et_connecte_le_proprietaire`

- **Ligne** : 511
- **Sort** : adapter
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : aides : `inscrireUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `$this->get(CourrierDeCode::adresseDeLaPage((string) $societe->siren))` ; `$this->post(route('code.saisir'), ['siren' => $societe->siren, 'code' => self::codeFaux($code), 'email' => $proprietaire->email, 'password' => self::…` ; `$this->post(route('code.saisir'), ['siren' => $societe->siren, 'code' => $code, 'email' => $proprietaire->email, 'password' => self::MOT_DE_PASSE_CHO…`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (14) :

~~~~~
1. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::codeDuCourrier()
2. ->assertOk()
3. ->assertHeader('Referrer-Policy', 'no-referrer')
4. ->assertSee('value="'.$societe->siren.'"', false)
5. ->assertRedirect(route('code.afficher'))
6. ->assertSessionHasErrors(['code' => SaisirCodeDeConfirmationAction::MESSAGE_CODE_FAUX])
7. $this->assertSame(['siren', 'email'], array_keys(session('_old_input')))
8. $this->assertGuest()
9. ->assertRedirect(TableauDeBord::getUrl(panel: 'societe', tenant: $societe))
10. ->assertHeader('Referrer-Policy', 'no-referrer')
11. $this->assertAuthenticatedAs($proprietaire)
12. $this->assertTrue($societe->fresh()->estValidee())
13. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
14. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_code_d_un_courrier_de_l_editeur_se_saisit_sur_la_page_de_son_motif_et_previent_l_editeur`

- **Ligne** : 546
- **Sort** : garder
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : aides : `inscrireUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->saisirLeCodeDuCourrier($societe)` ; `app(TenantContext::class)` ; `app(EnvoyerCodeDeConfirmationAction::class)` ; `app(CourrierDeCode::class)` ; `$this->post(route('code.saisir'), ['siren' => $siren, 'code' => $code, 'email' => $proprietaire->email, 'password' => self::MOT_DE_PASSE_CHOISI])` ; `$this->get($adresse)` ; `$this->post(route('code.procedure.saisir', $objet), ['siren' => $siren, 'code' => self::codeFaux($code)])` ; `$this->post(route('code.procedure.saisir', $objet), ['siren' => $siren, 'code' => $code])`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (28) :

~~~~~
1. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::codeDuCourrier()
3. $this->assertSame(rtrim((string) config('app.url'), '/')."/code/recuperation/{$siren}", $adresse)
4. $this->assertStringContainsString(CourrierDeCode::adresseCourte(MotifCode::Recuperation), $this->texteDuPdf($this->envois()->envois()[$courrier->reference_envoi]['pdf']))
5. $this->assertStringContainsString('src="'.QrCode::uriDeDonnees($adresse).'"', $html)
6. $this->assertStringContainsString('Une fois ce code saisi, l\'éditeur poursuit la procédure et vous contacte.', $html)
7. $this->assertStringNotContainsString('devient propriétaire', $html)
8. ->assertRedirect(route('code.afficher'))
9. ->assertSessionHasErrors(['code' => SaisirCodeDeConfirmationAction::MESSAGE_CODE_FAUX])
10. $this->assertSame([0, null], [$relu()->tentatives, $relu()->utilise_le])
11. ->assertOk()
12. ->assertSee(MotifCode::Recuperation->getLabel())
13. ->assertSee('value="'.$siren.'"', false)
14. ->assertDontSee('name="email"', false)
15. ->assertRedirect(route('code.procedure.afficher', $objet))
16. ->assertSessionHasErrors(['code' => SaisirCodeDeConfirmationAction::MESSAGE_CODE_FAUX])
17. $this->assertSame(1, $relu()->tentatives)
18. ->assertRedirect(route('code.procedure.afficher', $objet))
19. ->assertSessionHas('code_reconnu', true)
20. $this->assertGuest()
21. $this->assertNotNull($relu()->utilise_le)
22. $this->assertSame([ResultatVerification::Concluante, MotifCode::Recuperation->value, $courrier->reference_envoi], [$ligne->resultat, $ligne->details['motif'], $ligne->reference])
23. $this->assertSame([MotifCode::Recuperation->value, 'juste', 2], array_values(collect($this->audit($societe, ActionAuditee::CodeSaisi)->last()->nouvelles_valeurs)->only(['motif', 'resultat', 'tentatives'])->all()))
24. Mail::assertSent(AlerteEditeurMail::class, fn (AlerteEditeurMail $mail): bool => $mail->objet === 'Code d\'un courrier de l\'éditeur saisi')
25. $this->assertSame([[$proprietaire->id, RoleSociete::Proprietaire, StatutCompte::Actif]], User::query()->where('societe_id', $societe->id)->get()->map(fn (User $compte): array => [$compte->id, $compte->role_societe, $compte->statut])->all())
26. ->assertSessionHasErrors(['code' => SaisirCodeDeConfirmationAction::MESSAGE_CODE_FAUX])
27. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
28. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_validation_s_inscrit_aux_journaux_des_evenements_au_nom_du_systeme`

- **Ligne** : 602
- **Sort** : adapter
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : aides : `inscrireUneSociete()`, `creerLeMagasinDuSiege()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($societe->proprietaire)`.
- **Geste** : `$this->creerLeMagasinDuSiege($societe)` ; `$this->saisirLeCodeDuCourrier($societe)` ; `->select('id')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
2. $this->assertTrue($societe->fresh()->estValidee())
3. $this->assertContains((string) CodeEvenement::ModificationDesDroits->value, $inscrits->pluck('type')->map(fn (mixed $type): string => (string) $type)->all())
4. $this->assertSame([null], $inscrits->pluck('operateur_id')->unique()->values()->all())
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_validation_met_en_activite_les_magasins_actifs_et_un_etablissement_a_confirmer_ne_vend_qu_apres`

- **Ligne** : 631
- **Sort** : adapter
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : aides : `inscrireUneSociete()`, `creerLeMagasinDuSiege()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->creerLeMagasinDuSiege($societe)` ; `app(CreerEtablissementAction::class)` ; `->handle($societe->proprietaire, $societe, ['nom' => 'Second magasin', 'nic' => MagasinFactory::nicLibre($societe)])` ; `app(TenantContext::class)` ; `$this->saisirLeCodeDuCourrier($societe)` ; `app(ReverificationSirene::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (10) :

~~~~~
1. $this->assertSame([0, 0], [SiretMagasin::query()->count(), PeriodeActivite::query()->count()])
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertTrue($societe->fresh()->estValidee())
4. $this->assertEqualsCanonicalizing($magasins->map(fn (Magasin $magasin): array => [$magasin->id, $magasin->siret])->all(), SiretMagasin::query()->where('societe_id', $societe->id)->whereNull('retire_le')->whereNull('libere_le')->get()->map(fn (SiretMagasin $reserve): array => [$reserve->magasin_id, $reserve->siret])->all(),)
5. $this->assertNull(PeriodeActivite::query()->where('magasin_id', $magasin->id)->sole()->fin)
6. $this->assertSame(1, EnregistrementFiscal::withoutGlobalScope(MagasinScope::class)->where('magasin_id', $magasin->id)->where('chaine', ChaineFiscale::Evenement->value)->where('type', (string) CodeEvenement::ModificationDesDroits->value)->count())
7. $this->assertSame([true, false], [$premier->fresh()->peutVendre(), $aConfirmer->fresh()->peutVendre()])
8. $this->assertTrue($aConfirmer->fresh()->peutVendre())
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_societe_se_valide_sans_aucun_magasin_et_ne_vend_rien_avant_son_premier_magasin`

- **Ligne** : 667
- **Sort** : adapter
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : aides : `inscrireUneSociete()`, `creerLeMagasinDuSiege()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->saisirLeCodeDuCourrier($societe)` ; `$this->creerLeMagasinDuSiege($societe->fresh())`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A12 : la part d'une société sans aucun établissement sort de l'assertion (`societe-et-etablissements.md`, 08/12/2026).
- **Assertions** (11) :

~~~~~
1. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
2. $this->assertTrue($societe->fresh()->estValidee())
3. $this->assertSame([0, 0, 0], [$societe->magasins()->count(), SiretMagasin::query()->count(), PeriodeActivite::query()->count()])
4. $this->assertSame([], $proprietaire->refresh()->magasinsAccessibles()->all())
5. $this->assertSame([$premier->id], SiretMagasin::query()->pluck('magasin_id')->all())
6. $this->assertNull(PeriodeActivite::query()->where('magasin_id', $premier->id)->sole()->fin)
7. $this->assertSame(Magasin::REFUS_REGIME_A_DEMANDER, $premier->fresh()->refusDeVente())
8. $this->assertSame(Magasin::REFUS_REGIME_A_CHOISIR, $premier->fresh()->refusDeVente($proprietaire))
9. $this->assertTrue($premier->fresh()->peutVendre())
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_magasin_ferme_avant_la_validation_n_est_ni_reserve_ni_ouvert`

- **Ligne** : 694
- **Sort** : adapter
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : aides : `inscrireUneSociete()`, `creerLeMagasinDuSiege()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->creerLeMagasinDuSiege($societe)` ; `app(CreerEtablissementAction::class)` ; `->handle($societe->proprietaire, $societe, ['nom' => 'Fermé', 'nic' => MagasinFactory::nicLibre($societe)])` ; `app(TenantContext::class)` ; `$this->saisirLeCodeDuCourrier($societe)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
2. $this->assertTrue($societe->fresh()->estValidee())
3. $this->assertSame([$ouvert->id], SiretMagasin::query()->pluck('magasin_id')->all())
4. $this->assertSame(0, PeriodeActivite::query()->where('magasin_id', $ferme->id)->count())
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_sans_code_trente_jours_apres_le_courrier_l_inscription_se_clot_et_libere_le_siren`

- **Ligne** : 716
- **Sort** : adapter
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : aides : `inscrireUneSociete()`, `creerLeMagasinDuSiege()` ; horloge : `$this->travelTo(self::aParis('2026-10-05 10:00:00'))` ; `$this->travelTo(self::aParis('2026-11-04 09:59:00'))` ; `$this->travelTo(self::aParis('2026-11-04 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->creerLeMagasinDuSiege($societe)` ; `$this->artisan('app:clore-inscriptions-sans-code')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (13) :

~~~~~
1. ->expectsOutput('0 inscription(s) close(s).')
2. ->assertSuccessful()
3. $this->assertTrue($societe->fresh()->attendSonCode())
4. ->expectsOutput('1 inscription(s) close(s).')
5. ->assertSuccessful()
6. $this->assertSame([true, MotifCloture::DelaiExpire, false], [$close->estClose(), $close->motif_cloture, $close->estValidee()])
7. $this->assertFalse(Societe::sirenPris((string) $societe->siren))
8. $this->assertNotNull($this->codeDuSiren($societe)->annule_le)
9. $this->assertTrue($magasin->fresh()->estEnLectureSeule())
10. $this->assertSame('L\'inscription de votre société est close', $societe->proprietaire->notifications()->sole()->data['title'])
11. $this->assertSame(['motif' => 'delai_expire'], $this->audit($societe, ActionAuditee::InscriptionClose)->sole()->nouvelles_valeurs)
12. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
13. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_nouveau_courrier_repousse_la_cloture_a_trente_jours_apres_lui`

- **Ligne** : 742
- **Sort** : garder
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : aides : `inscrireUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-10-05 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-20 10:00:00'))` ; `$this->travelTo(self::aParis('2026-11-19 09:00:00'))` ; `$this->travelTo(self::aParis('2026-11-19 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(EnvoyerCodeDeConfirmationAction::class)` ; `$this->artisan('app:clore-inscriptions-sans-code')`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (6) :

~~~~~
1. ->assertSuccessful()
2. $this->assertTrue($societe->fresh()->attendSonCode())
3. ->assertSuccessful()
4. $this->assertTrue($societe->fresh()->estClose())
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_cloture_sans_code_ne_touche_que_les_inscriptions_echues_de_chaque_societe`

- **Ligne** : 764
- **Sort** : garder
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : aides : `inscrireUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-10-01 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-25 10:00:00'))` ; `$this->travelTo(self::aParis('2026-11-01 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->saisirLeCodeDuCourrier($validee)` ; `$this->artisan('app:clore-inscriptions-sans-code')`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (9) :

~~~~~
1. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
2. ->expectsOutput('1 inscription(s) close(s).')
3. ->assertSuccessful()
4. $this->assertSame([true, false, false], [$echue->fresh()->estClose(), $validee->fresh()->estClose(), $recente->fresh()->estClose()])
5. $this->assertSame([true, true], [$validee->fresh()->estValidee(), $recente->fresh()->attendSonCode()])
6. $this->assertSame([1, 0, 0], [$this->audit($echue, ActionAuditee::InscriptionClose)->count(), $this->audit($validee, ActionAuditee::InscriptionClose)->count(), $this->audit($recente, ActionAuditee::InscriptionClose)->count()])
7. $this->assertNull($this->codeActif($recente)->annule_le)
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_seul_nouveau_courrier_au_plus_tot_quinze_jours_apres_le_premier`

- **Ligne** : 788
- **Sort** : garder
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : aides : `inscrireUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-10-05 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-20 09:59:59'))` ; `$this->travelTo(self::aParis('2026-10-20 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(EnvoyerCodeDeConfirmationAction::class)` ; `$this->saisirCommeLInscrit($societe, $premierCode)` ; `app(TenantContext::class)` ; `$this->saisirLeCodeDuCourrier($societe)`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (12) :

~~~~~
1. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::codeDuCourrier()
2. $this->assertThrows($nouvelEnvoi, VerificationRefuseeException::class, sprintf(EnvoyerCodeDeConfirmationAction::MESSAGE_PAS_ENCORE, '20/10/2026 à 10:00'))
3. $this->assertCount(1, $this->envois()->envois())
4. $this->assertCount(2, $this->envois()->envois())
5. $this->assertThrows(fn () => $this->saisirCommeLInscrit($societe, $premierCode), ValidationException::class)
6. $this->assertThrows($nouvelEnvoi, VerificationRefuseeException::class, EnvoyerCodeDeConfirmationAction::MESSAGE_PLUS_DE_NOUVEL_ENVOI)
7. $this->assertCount(3, $this->envois()->envois())
8. $this->assertSame(1, app(TenantContext::class)->runAsSociete($societe, fn (): int => CodeConfirmation::query()->whereNull('annule_le')->count()))
9. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
10. $this->assertTrue($societe->fresh()->estValidee())
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_nouveau_courrier_ne_part_que_pour_une_entreprise_encore_active_au_repertoire`

- **Ligne** : 824
- **Sort** : garder
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : aides : `inscrireUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-10-05 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-20 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(EnvoyerCodeDeConfirmationAction::class)` ; `app(CourriersDeVerification::class)`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (8) :

~~~~~
1. $this->assertThrows($nouvelEnvoi, VerificationRefuseeException::class, EnvoyerCodeDeConfirmationAction::MESSAGE_REPERTOIRE_INDISPONIBLE)
2. $this->assertThrows($nouvelEnvoi, VerificationRefuseeException::class, ControleSirene::MOTIF_ENTREPRISE_CESSEE)
3. $this->assertThrows(fn () => app(EnvoyerCodeDeConfirmationAction::class)->parLEditeur($societe->fresh(), MotifCode::Verification, self::editeur()), VerificationRefuseeException::class, ControleSirene::MOTIF_ENTREPRISE_CESSEE)
4. $this->assertCount(1, $this->envois()->envois())
5. $this->assertSame([ResultatVerification::Concluante, ResultatVerification::Negative, ResultatVerification::Negative], $this->lignes($societe, TypeVerification::SireneUnite)->pluck('resultat')->all())
6. $this->assertFalse(app(CourriersDeVerification::class)->nouvelEnvoiPossibleLe($societe->fresh())->isFuture())
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_page_de_la_verification_montre_le_courrier_et_ne_propose_un_nouveau_courrier_qu_au_quinzieme_jour`

- **Ligne** : 853
- **Sort** : adapter
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : aides : `inscrireUneSociete()`, `creerLeMagasinDuSiege()`, `administrateur()`, `ouvrirLaPageDeVerification()` ; horloge : `$this->travelTo(self::aParis('2026-10-05 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-20 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->creerLeMagasinDuSiege($societe)` ; `$this->ouvrirLaPageDeVerification($societe, $proprietaire)` ; `Livewire::test(PageDeVerification::class)` ; `$this->ouvrirLaPageDeVerification($societe, $administrateur)` ; `->callAction('demanderUnNouveauCourrier')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (13) :

~~~~~
1. ->assertSeeText(['Jeanne DUPONT', '1 RUE DE LA REPUBLIQUE', 'Son code est valable jusqu\'au 04/11/2026 à 10:00 et ne sert qu\'une fois ; sans code saisi d\'ici là, l\'inscription sera close et le SIREN libéré.', 'Un nouveau courrier pourra être demandé à partir du 20/10/2026 à 10:00.'], false)
2. ->assertSee(CourrierDeCode::adresseDeLaPage((string) $societe->siren), false)
3. ->assertActionHidden('demanderUnNouveauCourrier')
4. ->assertActionHidden('deposerUnePiece')
5. ->assertActionHidden('demanderUnNouveauCourrier')
6. ->assertActionVisible('demanderUnNouveauCourrier')
7. ->assertNotified('Le nouveau courrier est parti.')
8. ->assertActionHidden('demanderUnNouveauCourrier')
9. ->assertActionVisible('deposerUnePiece')
10. ->assertSeeText('Le nouveau courrier est parti.')
11. $this->assertCount(2, $this->envois()->envois())
12. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
13. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_pieces_ne_se_deposent_qu_apres_le_nouveau_courrier`

- **Ligne** : 889
- **Sort** : garder
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : aides : `inscrireUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-10-05 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-20 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(DeposerUnePieceAction::class)` ; `->handle($proprietaire, $societe, TypePiece::Kbis, new PieceDeposee('kbis.pdf', FichiersDeTest::pdf('Extrait Kbis')))` ; `app(EnvoyerCodeDeConfirmationAction::class)` ; `->handle($proprietaire, $societe->fresh(), TypePiece::Kbis, new PieceDeposee('kbis.pdf', FichiersDeTest::pdf('Extrait Kbis')))` ; `app(TenantContext::class)`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (4) :

~~~~~
1. $this->assertThrows(fn () => app(DeposerUnePieceAction::class)->handle($proprietaire, $societe, TypePiece::Kbis, new PieceDeposee('kbis.pdf', FichiersDeTest::pdf('Extrait Kbis'))), VerificationRefuseeException::class, DeposerUnePieceAction::MESSAGE_PAS_ENCORE)
2. $this->assertSame(1, app(TenantContext::class)->runAsSociete($societe, fn (): int => PieceVerification::query()->count()))
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_pieces_deposees_sont_chiffrees_et_effacees_a_la_decision`

- **Ligne** : 912
- **Sort** : garder
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : aides : `societeDontLesCourriersNeSontPasParvenus()` ; horloge : `$this->travelTo(self::aParis('2026-11-20 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(DeposerUnePieceAction::class)` ; `->handle($societe->proprietaire, $societe, TypePiece::Kbis, new PieceDeposee('Kbis.exe', $contenu))` ; `$this->saisirLeCodeDuCourrier($societe)` ; `->handle($autre->proprietaire, $autre, TypePiece::Identite, new PieceDeposee('identite.jpg', FichiersDeTest::jpeg()))` ; `$this->artisan('app:effacer-pieces-verification')` ; `app(TenantContext::class)`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (24) :

~~~~~
1. $this->assertStringNotContainsString('Kbis', $chiffre)
2. $this->assertSame(['Kbis.pdf', 'application/pdf', strlen($contenu)], [$piece->nom, $piece->type_mime, $piece->taille])
3. $this->assertSame($contenu, Crypt::decryptString($chiffre))
4. $this->assertSame(hash('sha256', $contenu), $piece->empreinte)
5. ->expectsQuestion('Nom de l\'opérateur', 'alice') ⟵ VerificationSocieteTest::procedureDeLEditeur()
6. ->expectsQuestion('Secret de l\'opérateur', 'secret-d-alice') ⟵ VerificationSocieteTest::procedureDeLEditeur()
7. ->expectsQuestion('Appuyez sur Entrée une fois l\'examen terminé : le dossier sera effacé', '')
8. ->assertSuccessful()
9. $this->assertSame([], PiecesDeVerification::dossiersDExamen())
10. $this->assertSame(['kbis'], $this->audit($societe, ActionAuditee::PiecesConsultees)->sole()->nouvelles_valeurs['pieces'])
11. ->expectsQuestion('Nom de l\'opérateur', 'alice') ⟵ VerificationSocieteTest::procedureDeLEditeur()
12. ->expectsQuestion('Secret de l\'opérateur', 'secret-d-alice') ⟵ VerificationSocieteTest::procedureDeLEditeur()
13. ->assertSuccessful()
14. $this->assertSame([null, true, false], [$piece->chemin, $piece->effacee_le !== null, $societe->fresh()->estValidee()])
15. ->assertMissing($chemin)
16. $this->assertSame(PiecesDeVerification::MOTIF_DECISION, $this->audit($societe, ActionAuditee::PieceEffacee)->sole()->nouvelles_valeurs['motif'])
17. $this->assertCount(3, $this->envois()->envois())
18. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
19. $this->assertTrue($societe->fresh()->estValidee())
20. ->assertSuccessful()
21. ->assertMissing((string) $oubliee->chemin)
22. $this->assertNotNull(app(TenantContext::class)->runAsSociete($autre, fn () => $oubliee->fresh()->effacee_le))
23. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
24. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_depot_accepte_ou_refuse_ne_laisse_aucun_fichier_temporaire`

- **Ligne** : 960
- **Sort** : adapter
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : aides : `societeDontLesCourriersNeSontPasParvenus()`, `figerALHeureDesFichiers()`, `ouvrirLaPageDeVerification()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->ouvrirLaPageDeVerification($societe, $societe->proprietaire)` ; `Livewire::test(PageDeVerification::class)` ; `->callAction('deposerUnePiece', data: ['type' => TypePiece::Identite->value, 'fichier' => UploadedFile::fake()->createWithContent('cni.pdf', Fichiers…` ; `app(DeposerUnePieceAction::class)` ; `->handle($societe->proprietaire, $societe, TypePiece::Autre, new PieceDeposee("piece-{$rang}.pdf", FichiersDeTest::pdf("Pièce {$rang}")))` ; `app(TenantContext::class)`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. ->assertHasNoActionErrors()
2. ->assertNotified('Pièce déposée : l\'éditeur est prévenu.')
3. $this->assertSame([], $envois->allFiles(FileUploadConfiguration::path()))
4. ->assertNotified(DeposerUnePieceAction::MESSAGE_TROP_DE_PIECES)
5. $this->assertSame([], $envois->allFiles(FileUploadConfiguration::path()))
6. $this->assertSame(DeposerUnePieceAction::PIECES_EN_ATTENTE_AU_PLUS, app(TenantContext::class)->runAsSociete($societe, fn (): int => PieceVerification::query()->count()))
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_refus_de_l_editeur_clot_l_inscription_efface_les_pieces_et_libere_le_siren`

- **Ligne** : 991
- **Sort** : garder
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : aides : `societeDontLesCourriersNeSontPasParvenus()`, `inscrireUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(DeposerUnePieceAction::class)` ; `->handle($societe->proprietaire, $societe, TypePiece::Kbis, new PieceDeposee('kbis.pdf', FichiersDeTest::pdf('Extrait Kbis')))` ; `app(TenantContext::class)`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (10) :

~~~~~
1. ->expectsQuestion('Nom de l\'opérateur', 'alice') ⟵ VerificationSocieteTest::procedureDeLEditeur()
2. ->expectsQuestion('Secret de l\'opérateur', 'secret-d-alice') ⟵ VerificationSocieteTest::procedureDeLEditeur()
3. ->expectsOutputToContain('Inscription close : Refus de l\'éditeur.')
4. ->assertSuccessful()
5. $this->assertSame([true, MotifCloture::Refus], [$close->estClose(), $close->motif_cloture])
6. ->assertMissing((string) $piece->chemin)
7. $this->assertSame(0, app(TenantContext::class)->runAsSociete($societe, fn (): int => CodeConfirmation::query()->whereNull('annule_le')->whereNull('utilise_le')->count()))
8. $this->assertTrue($nouvelle->attendSonCode())
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_courrier_revenu_annule_son_code_et_previent_le_proprietaire`

- **Ligne** : 1014
- **Sort** : garder
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : aides : `inscrireUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(SuivreLesEnvoisAction::class)` ; `$this->saisirCommeLInscrit($revenu, $codeRevenu)` ; `$this->saisirLeCodeDuCourrier($remis)`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (11) :

~~~~~
1. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::codeDuCourrier()
2. $this->assertSame(2, app(SuivreLesEnvoisAction::class)->suivreTout())
3. $this->assertSame(0, app(SuivreLesEnvoisAction::class)->suivreTout())
4. $this->assertSame([true, true], [$courrierRevenu->retourne_le !== null, $courrierRevenu->annule_le !== null])
5. $this->assertSame('Votre courrier recommandé est revenu', $revenu->proprietaire->notifications()->sole()->data['title'])
6. $this->assertThrows(fn () => $this->saisirCommeLInscrit($revenu, $codeRevenu), ValidationException::class)
7. $this->assertNotNull($this->codeActif($remis)->remis_le)
8. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
9. $this->assertTrue($remis->fresh()->estValidee())
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_avis_d_un_courrier_revenu_dit_ce_que_le_proprietaire_peut_encore_faire`

- **Ligne** : 1041
- **Sort** : adapter
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : aides : `inscrireUneSociete()`, `ouvrirLaPageDeVerification()` ; horloge : `$this->travelTo(self::aParis('2026-10-05 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-06 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-21 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(SuivreLesEnvoisAction::class)` ; `$this->ouvrirLaPageDeVerification($tot, $tot->proprietaire)` ; `Livewire::test(PageDeVerification::class)` ; `app(EnvoyerCodeDeConfirmationAction::class)`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertSame([$revenu.'Un nouveau courrier pourra être demandé depuis la page de la vérification à partir du 20/10/2026 à 10:00.'], $avis($tot))
2. ->assertSeeText('Ce courrier est revenu sans avoir été retiré au bureau de poste : son code ne vaut plus. Sans nouveau courrier, l\'inscription sera close le 04/11/2026 à 10:00 et le SIREN libéré.', false)
3. ->assertDontSeeText('Son code est valable')
4. $this->assertSame([$revenu.'Demandez un nouveau courrier depuis la page de la vérification.'], $avis($tard))
5. $this->assertSame($revenu.'Déposez des pièces depuis la page de la vérification pour que l\'éditeur traite votre demande, ou contactez-le.', collect($avis($tot))->last())
6. $this->assertCount(2, $avis($tot))
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_rappel_du_prestataire_mal_signe_ou_rejoue_est_refuse`

- **Ligne** : 1079
- **Sort** : adapter
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : aides : `inscrireUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `SECRET_DES_RAPPELS_D_ENVOI`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (10) :

~~~~~
1. ->assertUnauthorized()
2. ->assertUnauthorized()
3. ->assertUnauthorized()
4. $this->assertSame([null, null], [$this->codeActif($societe)->retourne_le, $this->codeActif($societe)->annule_le])
5. ->assertOk()
6. ->assertOk()
7. $this->assertSame([true, null, null], [$actif->remis_le !== null, $actif->retourne_le, $actif->annule_le])
8. ->assertUnauthorized()
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_prestataire_factice_garde_ses_courriers_d_une_requete_a_l_autre`

- **Ligne** : 1106
- **Sort** : garder
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : aides : `inscrireUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->saisirLeCodeDuCourrier($societe)`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (6) :

~~~~~
1. $this->assertInstanceOf(FauxServiceEnvoiRecommande::class, $this->envois())
2. $this->assertCount(1, $this->envois()->envois())
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. $this->assertTrue($societe->fresh()->estValidee())
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_seul_le_proprietaire_qui_a_saisi_le_code_signe_les_attestations_dans_l_application`

- **Ligne** : 1125
- **Sort** : adapter
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : aides : `inscrireUneSociete()`, `creerLeMagasinDuSiege()`, `administrateurPretAReprendre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->creerLeMagasinDuSiege($societe)` ; `$this->saisirLeCodeDuCourrier($societe)` ; `$this->demanderLaTransmission($proprietaire, $repreneur, self::MOT_DE_PASSE_CHOISI)` ; `app(AccepterLaTransmissionDeLaProprieteAction::class)` ; `->handle($repreneur, $jeton, self::MOT_DE_PASSE_CHOISI)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire->signeLesAttestationsDansLApplication())
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertSame([true, false], [$proprietaire->refresh()->signeLesAttestationsDansLApplication(), $repreneur->signeLesAttestationsDansLApplication()])
4. $this->assertSame([RoleSociete::Proprietaire, false], [$repreneur->refresh()->role_societe, $repreneur->signeLesAttestationsDansLApplication()])
5. $this->assertSame([RoleSociete::Administrateur, false, null], [$proprietaire->refresh()->role_societe, $proprietaire->signeLesAttestationsDansLApplication(), $proprietaire->code_du_courrier_saisi_le])
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_reverification_negative_n_arrete_ni_les_ventes_ni_les_paiements`

- **Ligne** : 1150
- **Sort** : adapter
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : fabriques : `Produit`, `Client` ; aides : `ouvrirUneSociete()`, `proprietaireDe()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($this->responsableDeTest($magasin))`.
- **Geste** : `$this->artisan('app:reverifier-sirene', ['--toutes' => true])` ; `app(TenantContext::class)` ; `->set($magasin->fresh())` ; `app(EmettreFactureAction::class)` ; `->handle(self::auteur(), app(CreerFactureAction::class)->handle(self::auteur(), Client::factory()->create(), [['produit_id' => $produit->id, 'quantit…` ; `app(CreerFactureAction::class)` ; `->handle(self::auteur(), Client::factory()->create(), [['produit_id' => $produit->id, 'quantite' => 2]])` ; `app(EnregistrerPaiementAction::class)` ….
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (11) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertSuccessful()
3. $this->assertSame(ResultatVerification::Negative, $this->lignes($societe, TypeVerification::SireneUnite)->last()->resultat)
4. $this->assertSame(ResultatVerification::Negative, $this->lignes($societe, TypeVerification::SireneEtablissement)->last()->resultat)
5. $this->assertSame([true, false], [$societe->fresh()->estValidee(), $societe->fresh()->estClose()])
6. $this->assertNotNull($magasin->fresh()->etablissement_verifie_le)
7. Mail::assertSent(AlerteEditeurMail::class, fn (AlerteEditeurMail $mail): bool => str_contains($mail->objet, 'Revérification Sirene négative'))
8. $this->assertContains('Écart au répertoire Sirene', $proprietaire->notifications()->get()->pluck('data.title')->all())
9. $this->assertSame([StatutFacture::Payee, StatutFacture::Payee], [$ticket->fresh()->statut, $facture->fresh()->statut])
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
