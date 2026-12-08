# `tests/Feature/Facturation/ReponseAuDevisEnLigneTest.php`

- **Sort du fichier** : adapter
- **Module** : 7 (48)
- **Objet** : Devis, envois, relances, preuves d'opération et ventes hors de France.
- **Tests** : 48 ; **assertions** (développées dans les aides) : 542 ; sorts : adapter 48

## `test_l_envoi_d_un_devis_porte_un_lien_secret_dont_seule_l_empreinte_se_garde`

- **Ligne** : 86
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-11-12 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->envoyer($devis)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. Mail::assertSent(DocumentMail::class, function (DocumentMail $mail) use ($envoi, &$jeton): bool { if (! $mail->envoi->is($envoi) || preg_match('#/devis/([A-Za-z0-9]{64})"#', $mail->render(), $trouve) !== 1) { return false; } $jeton = $trouve[1]; return true; }) ⟵ ReponseAuDevisEnLigneTest::envoyer()
3. $this->assertSame(64, strlen($jeton))
4. $this->assertSame(hash('sha256', $jeton), $lien->jeton_hache)
5. $this->assertSame([$devis->id, EnvoiDocument::query()->sole()->id], [$lien->devis_id, $lien->envoi_document_id])
6. $this->assertFalse(DB::table('liens_des_devis')->where('jeton_hache', $jeton)->exists())
7. $this->assertFalse(DB::table('envois_documents')->where('message', 'like', "%{$jeton}%")->orWhere('objet', 'like', "%{$jeton}%")->exists())
8. $this->assertFalse(DB::table('journal_audit')->where('nouvelles_valeurs', 'like', "%{$jeton}%")->exists())
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_page_du_lien_montre_le_seul_devis_envoye_sans_indexation_ni_referent`

- **Ligne** : 101
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-11-12 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->envoyer($devis)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (24) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. Mail::assertSent(DocumentMail::class, function (DocumentMail $mail) use ($envoi, &$jeton): bool { if (! $mail->envoi->is($envoi) || preg_match('#/devis/([A-Za-z0-9]{64})"#', $mail->render(), $trouve) !== 1) { return false; } $jeton = $trouve[1]; return true; }) ⟵ ReponseAuDevisEnLigneTest::envoyer()
3. $reponse->assertOk()
4. ->assertHeader('Referrer-Policy', 'no-referrer')
5. ->assertHeader('X-Robots-Tag', 'noindex, nofollow')
6. ->assertSee('<meta name="robots" content="noindex, nofollow">', false)
7. ->assertSee("Devis {$devis->numero}")
8. ->assertSee('Ma Boutique')
9. ->assertSee('Valable jusqu\'au', false)
10. ->assertSee('30/11/2026')
11. ->assertSee('Câble tressé')
12. ->assertSee('144,00 €')
13. ->assertSee('Bon pour accord')
14. ->assertSee('Accepter le devis')
15. ->assertSee('Refuser le devis')
16. ->assertDontSee(url('/app'), false)
17. ->assertDontSee(url('/societe'), false)
18. ->assertDontSee('href="/app', false)
19. ->assertDontSee('href="/societe', false)
20. ->assertDontSee(route('devis.reponse.pdf', ['jeton' => $jeton]), false)
21. ->assertDontSee('Télécharger le devis')
22. $this->assertSame(0, preg_match_all('/<a\b[^>]*\bhref="([^"]+)"/', (string) $reponse->getContent()))
23. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
24. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_page_du_lien_d_un_devis_a_un_professionnel_montre_le_pu_ht_d_un_article`

- **Ligne** : 142
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : préparation : setUp ; fabriques : `Produit`, `Client (professionnel)` ; aides : `ouvrirUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-11-12 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->envoyer($devis)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. Mail::assertSent(DocumentMail::class, function (DocumentMail $mail) use ($envoi, &$jeton): bool { if (! $mail->envoi->is($envoi) || preg_match('#/devis/([A-Za-z0-9]{64})"#', $mail->render(), $trouve) !== 1) { return false; } $jeton = $trouve[1]; return true; }) ⟵ ReponseAuDevisEnLigneTest::envoyer()
3. ->assertOk()
4. ->assertSeeInOrder(['Savon', '8,32 €', '24,97 €'])
5. ->assertDontSee('8,325')
6. ->assertDontSee('8,33 €')
7. $this->assertSame('8.325000', $devis->lignes()->sole()->prix_unitaire_ht)
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_page_du_lien_ecrit_une_remise_decimale_avec_une_virgule`

- **Ligne** : 155
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : préparation : setUp ; fabriques : `Produit` ; aides : `ouvrirUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-11-12 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->envoyer($this->devisEnvoyable(lignes: [['produit_id' => $produit->id, 'quantite' => 1, 'remise_pourcentage' => '12.5']]))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. Mail::assertSent(DocumentMail::class, function (DocumentMail $mail) use ($envoi, &$jeton): bool { if (! $mail->envoi->is($envoi) || preg_match('#/devis/([A-Za-z0-9]{64})"#', $mail->render(), $trouve) !== 1) { return false; } $jeton = $trouve[1]; return true; }) ⟵ ReponseAuDevisEnLigneTest::envoyer()
3. ->assertOk()
4. ->assertSee('12,5 %')
5. ->assertDontSee('12.5 %')
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_page_du_lien_montre_tout_ce_que_le_pdf_du_devis_imprime`

- **Ligne** : 172
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : préparation : setUp ; fabriques : `Client` ; aides : `ouvrirUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-11-12 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->envoyer($devis)` ; `app(DevisPdfGenerator::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. Mail::assertSent(DocumentMail::class, function (DocumentMail $mail) use ($envoi, &$jeton): bool { if (! $mail->envoi->is($envoi) || preg_match('#/devis/([A-Za-z0-9]{64})"#', $mail->render(), $trouve) !== 1) { return false; } $jeton = $trouve[1]; return true; }) ⟵ ReponseAuDevisEnLigneTest::envoyer()
3. ->assertOk()
4. $this->assertStringContainsString(e($attendu), $pdf, "Le PDF devrait imprimer : {$attendu}")
5. $reponse->assertSee($attendu)
6. $reponse->assertDontSee('PU HT exact')
7. ->assertDontSee('Le PU HT exact')
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_page_du_lien_montre_la_mention_de_franchise_et_la_note_du_pu_ht`

- **Ligne** : 193
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : préparation : setUp ; fabriques : `Client (professionnel)` ; aides : `ouvrirUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-11-12 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `->set($this->magasin)` ; `$this->envoyer($this->devisEnvoyable())` ; `$this->envoyer($this->devisEnvoyable(client: Client::factory()->professionnel()->create()))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (11) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. Mail::assertSent(DocumentMail::class, function (DocumentMail $mail) use ($envoi, &$jeton): bool { if (! $mail->envoi->is($envoi) || preg_match('#/devis/([A-Za-z0-9]{64})"#', $mail->render(), $trouve) !== 1) { return false; } $jeton = $trouve[1]; return true; }) ⟵ ReponseAuDevisEnLigneTest::envoyer()
3. ->assertOk()
4. ->assertSee('TVA non applicable, art. 293 B du CGI')
5. Mail::assertSent(DocumentMail::class, function (DocumentMail $mail) use ($envoi, &$jeton): bool { if (! $mail->envoi->is($envoi) || preg_match('#/devis/([A-Za-z0-9]{64})"#', $mail->render(), $trouve) !== 1) { return false; } $jeton = $trouve[1]; return true; }) ⟵ ReponseAuDevisEnLigneTest::envoyer()
6. ->assertOk()
7. $reponse->assertSee('PU HT')
8. ->assertSee('Le PU HT affiché est celui d\'un article')
9. ->assertDontSee('PU HT exact')
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_second_envoi_de_l_acceptation_montre_encore_sa_confirmation`

- **Ligne** : 216
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-11-12 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->envoyer($this->devisEnvoyable())`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (12) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. Mail::assertSent(DocumentMail::class, function (DocumentMail $mail) use ($envoi, &$jeton): bool { if (! $mail->envoi->is($envoi) || preg_match('#/devis/([A-Za-z0-9]{64})"#', $mail->render(), $trouve) !== 1) { return false; } $jeton = $trouve[1]; return true; }) ⟵ ReponseAuDevisEnLigneTest::envoyer()
3. ->assertOk()
4. ->assertSee('par Claire Martin')
5. ->assertOk()
6. ->assertSee('par Claire Martin')
7. ->assertDontSee(LienDuDevis::PLUS_VALABLE)
8. ->assertOk()
9. ->assertSee('par Claire Martin')
10. $this->assertSame(1, ReponseDuDevis::query()->count())
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_second_envoi_du_refus_dit_encore_que_le_refus_est_enregistre`

- **Ligne** : 238
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-11-12 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->envoyer($this->devisEnvoyable())`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (22) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. Mail::assertSent(DocumentMail::class, function (DocumentMail $mail) use ($envoi, &$jeton): bool { if (! $mail->envoi->is($envoi) || preg_match('#/devis/([A-Za-z0-9]{64})"#', $mail->render(), $trouve) !== 1) { return false; } $jeton = $trouve[1]; return true; }) ⟵ ReponseAuDevisEnLigneTest::envoyer()
3. ->assertOk()
4. ->assertSee('Votre refus est enregistré')
5. ->assertOk()
6. ->assertSee('Votre refus est enregistré')
7. ->assertSee('Le magasin en est prévenu')
8. ->assertDontSee(LienDuDevis::PLUS_VALABLE)
9. ->assertDontSee('Télécharger le devis signé')
10. ->assertHeader('Referrer-Policy', 'no-referrer')
11. ->assertOk()
12. ->assertSee('Votre refus est enregistré')
13. ->assertDontSee('par Claire Martin')
14. ->assertOk()
15. ->assertSee('Votre refus est enregistré')
16. ->assertStatus(410)
17. ->assertSee(LienDuDevis::PLUS_VALABLE)
18. ->assertStatus(410)
19. ->assertSee(LienDuDevis::PLUS_VALABLE)
20. $this->assertSame([ReponseAuDevis::Refus], ReponseDuDevis::query()->pluck('reponse')->all())
21. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
22. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_refus_n_est_redit_qu_a_son_propre_lien`

- **Ligne** : 267
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-11-12 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->envoyer($devis)` ; `$this->envoyer($devis->fresh())`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (13) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. Mail::assertSent(DocumentMail::class, function (DocumentMail $mail) use ($envoi, &$jeton): bool { if (! $mail->envoi->is($envoi) || preg_match('#/devis/([A-Za-z0-9]{64})"#', $mail->render(), $trouve) !== 1) { return false; } $jeton = $trouve[1]; return true; }) ⟵ ReponseAuDevisEnLigneTest::envoyer()
3. Mail::assertSent(DocumentMail::class, function (DocumentMail $mail) use ($envoi, &$jeton): bool { if (! $mail->envoi->is($envoi) || preg_match('#/devis/([A-Za-z0-9]{64})"#', $mail->render(), $trouve) !== 1) { return false; } $jeton = $trouve[1]; return true; }) ⟵ ReponseAuDevisEnLigneTest::envoyer()
4. ->assertOk()
5. ->assertSee('Votre refus est enregistré')
6. ->assertStatus(410)
7. ->assertSee(LienDuDevis::PLUS_VALABLE)
8. ->assertDontSee('Votre refus est enregistré')
9. ->assertStatus(410)
10. ->assertSee(LienDuDevis::PLUS_VALABLE)
11. $this->assertSame(1, ReponseDuDevis::query()->count())
12. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
13. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_pdf_du_lien_n_existe_qu_apres_l_acceptation_et_porte_le_devis_signe`

- **Ligne** : 286
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-11-12 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->envoyer($devis)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (13) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. Mail::assertSent(DocumentMail::class, function (DocumentMail $mail) use ($envoi, &$jeton): bool { if (! $mail->envoi->is($envoi) || preg_match('#/devis/([A-Za-z0-9]{64})"#', $mail->render(), $trouve) !== 1) { return false; } $jeton = $trouve[1]; return true; }) ⟵ ReponseAuDevisEnLigneTest::envoyer()
3. ->assertStatus(410)
4. ->assertSee(LienDuDevis::PLUS_VALABLE)
5. ->assertOk()
6. $reponse->assertOk()
7. ->assertHeader('Content-Type', 'application/pdf')
8. ->assertHeader('Referrer-Policy', 'no-referrer')
9. $this->assertStringContainsString('attachment', (string) $reponse->headers->get('Content-Disposition'))
10. $this->assertStringContainsString("devis-{$devis->numero}.pdf", (string) $reponse->headers->get('Content-Disposition'))
11. $this->assertStringStartsWith('%PDF', $reponse->streamedContent())
12. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
13. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_lien_qui_a_accepte_garde_sa_confirmation_et_son_pdf_apres_la_transformation_en_facture`

- **Ligne** : 308
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-11-12 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->envoyer($devis)` ; `app(CreerFactureDepuisDevisAction::class)` ; `->handle(self::auteur(), $devis->fresh())`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (12) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. Mail::assertSent(DocumentMail::class, function (DocumentMail $mail) use ($envoi, &$jeton): bool { if (! $mail->envoi->is($envoi) || preg_match('#/devis/([A-Za-z0-9]{64})"#', $mail->render(), $trouve) !== 1) { return false; } $jeton = $trouve[1]; return true; }) ⟵ ReponseAuDevisEnLigneTest::envoyer()
3. ->assertOk()
4. $this->assertSame(StatutDevis::Converti, $devis->fresh()->statut)
5. ->assertOk()
6. ->assertSee('par Claire Martin')
7. ->assertDontSee(LienDuDevis::PLUS_VALABLE)
8. $pdf->assertOk()
9. ->assertHeader('Content-Type', 'application/pdf')
10. $this->assertStringStartsWith('%PDF', $pdf->streamedContent())
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_lien_qui_a_accepte_ne_montre_plus_rien_quand_le_devis_est_modifie`

- **Ligne** : 330
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-11-12 10:00:00'))` ; `$this->travelTo(self::aParis('2026-11-12 10:05:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->envoyer($devis)` ; `app(ModifierDevisAction::class)` ; `->handle(self::auteur(), $devis->fresh(), $devis->client, [['produit_id' => $devis->lignes->first()->produit_id, 'quantite' => 3]])` ; `app(EmettreDevisAction::class)` ; `->handle(self::auteur(), $modifie)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (15) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. Mail::assertSent(DocumentMail::class, function (DocumentMail $mail) use ($envoi, &$jeton): bool { if (! $mail->envoi->is($envoi) || preg_match('#/devis/([A-Za-z0-9]{64})"#', $mail->render(), $trouve) !== 1) { return false; } $jeton = $trouve[1]; return true; }) ⟵ ReponseAuDevisEnLigneTest::envoyer()
3. ->assertOk()
4. ->assertOk()
5. ->assertSee('par Claire Martin')
6. ->assertStatus(410)
7. ->assertSee(LienDuDevis::PLUS_VALABLE)
8. ->assertDontSee('par Claire Martin')
9. ->assertStatus(410)
10. ->assertSee(LienDuDevis::PLUS_VALABLE)
11. ->assertStatus(410)
12. ->assertDontSee('par Claire Martin')
13. ->assertStatus(410)
14. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
15. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_pdf_du_lien_n_existe_pas_apres_un_refus`

- **Ligne** : 354
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-11-12 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->envoyer($this->devisEnvoyable())`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. Mail::assertSent(DocumentMail::class, function (DocumentMail $mail) use ($envoi, &$jeton): bool { if (! $mail->envoi->is($envoi) || preg_match('#/devis/([A-Za-z0-9]{64})"#', $mail->render(), $trouve) !== 1) { return false; } $jeton = $trouve[1]; return true; }) ⟵ ReponseAuDevisEnLigneTest::envoyer()
3. ->assertOk()
4. ->assertStatus(410)
5. ->assertSee(LienDuDevis::PLUS_VALABLE)
6. ->assertStatus(410)
7. ->assertSee(LienDuDevis::PLUS_VALABLE)
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_jeton_inconnu_ne_dit_que_ce_lien_n_est_plus_valable`

- **Ligne** : 364
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-11-12 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->envoyer($this->devisEnvoyable())`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. Mail::assertSent(DocumentMail::class, function (DocumentMail $mail) use ($envoi, &$jeton): bool { if (! $mail->envoi->is($envoi) || preg_match('#/devis/([A-Za-z0-9]{64})"#', $mail->render(), $trouve) !== 1) { return false; } $jeton = $trouve[1]; return true; }) ⟵ ReponseAuDevisEnLigneTest::envoyer()
3. ->assertStatus(410)
4. ->assertSee(LienDuDevis::PLUS_VALABLE)
5. ->assertDontSee('Ma Boutique')
6. ->assertHeader('X-Robots-Tag', 'noindex, nofollow')
7. $this->assertSame(0, ReponseDuDevis::query()->count())
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_jeton_mal_forme_ne_dit_que_ce_lien_n_est_plus_valable_sans_rien_lire`

- **Ligne** : 381
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-11-12 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->envoyer($this->devisEnvoyable())`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (14) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. Mail::assertSent(DocumentMail::class, function (DocumentMail $mail) use ($envoi, &$jeton): bool { if (! $mail->envoi->is($envoi) || preg_match('#/devis/([A-Za-z0-9]{64})"#', $mail->render(), $trouve) !== 1) { return false; } $jeton = $trouve[1]; return true; }) ⟵ ReponseAuDevisEnLigneTest::envoyer()
3. $reponse->assertStatus(410)
4. ->assertSee(LienDuDevis::PLUS_VALABLE)
5. ->assertDontSee('Ma Boutique')
6. ->assertDontSee('Revenir à l\'accueil', false)
7. ->assertHeader('X-Robots-Tag', 'noindex, nofollow')
8. ->assertHeader('Referrer-Policy', 'no-referrer')
9. $this->assertSame(0, preg_match_all('/<a\b[^>]*\bhref="/', (string) $reponse->getContent()))
10. $this->assertFalse(collect(DB::getQueryLog())->contains(fn (array $requete): bool => str_contains($requete['query'], 'liens_des_devis')))
11. $this->assertSame(0, ReponseDuDevis::query()->count())
12. ->assertOk()
13. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
14. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_accepter_enregistre_le_nom_la_date_l_empreinte_et_les_traces_une_seule_fois`

- **Ligne** : 407
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-11-12 10:00:00'))` ; `$this->travelTo(self::aParis('2026-11-13 14:05:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->envoyer($devis)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (28) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. Mail::assertSent(DocumentMail::class, function (DocumentMail $mail) use ($envoi, &$jeton): bool { if (! $mail->envoi->is($envoi) || preg_match('#/devis/([A-Za-z0-9]{64})"#', $mail->render(), $trouve) !== 1) { return false; } $jeton = $trouve[1]; return true; }) ⟵ ReponseAuDevisEnLigneTest::envoyer()
3. ->assertOk()
4. ->assertSee('Devis accepté le 13/11/2026 à 14:05 par Claire Martin')
5. ->assertSee('13/11/2026 à 14:05 (heure de Paris)')
6. ->assertSee(route('devis.reponse.pdf', ['jeton' => $jeton]), false)
7. ->assertHeader('Referrer-Policy', 'no-referrer')
8. $this->assertSame([ReponseAuDevis::Acceptation, 'Claire Martin', null, 'ACC-MABOUT-2026-000001', false, $empreinte, self::aParis('2026-11-13 14:05:00')->getTimestamp()], [$enregistree->reponse, $enregistree->signataire, $enregistree->motif, $enregistree->reference, $enregistree->debut_avant_la_fin_du_delai, $enregistree->empreinte_du_devis, $enregistree->created_at->getTimestamp()])
9. $this->assertSame([StatutDevis::Accepte, self::aParis('2026-11-13 14:05:00')->getTimestamp()], [$devis->statut, $devis->accepte_le?->getTimestamp()])
10. $this->assertSame(['client', null, (int) $this->magasin->id, ['debut_avant_la_fin_du_delai_de_retractation' => 'non', 'devis' => $devis->numero, 'empreinte_du_devis' => $empreinte, 'reference' => 'ACC-MABOUT-2026-000001', 'signataire' => 'Claire Martin']], [$entree->origine, $entree->auteur_id, (int) $entree->magasin_id, $entree->nouvelles_valeurs])
11. $this->assertSame(['203.0.113.9', 'Navigateur du client'], [TraceAudit::query()->findOrFail($entree->id)->ip, TraceAudit::query()->findOrFail($entree->id)->agent_utilisateur])
12. $this->assertSame(['devis_id' => $devis->id, 'numero' => $devis->numero, 'reponse' => 'acceptation', 'empreinte_du_devis' => $empreinte], json_decode($evenement->contenu, true)['donnees']['details'])
13. $this->assertSame('203.0.113.9', TraceEvenement::query()->findOrFail($evenement->id)->ip)
14. $this->assertStringNotContainsString('203.0.113.9', $evenement->contenu)
15. $this->assertStringNotContainsString('Claire', $evenement->contenu)
16. ->assertOk()
17. ->assertSee('Devis accepté le 13/11/2026 à 14:05 par Claire Martin')
18. ->assertDontSee('Accepter le devis')
19. ->assertOk()
20. ->assertSee('Devis accepté le 13/11/2026 à 14:05 par Claire Martin')
21. ->assertDontSee('Autre Personne')
22. ->assertOk()
23. ->assertSee('Devis accepté le 13/11/2026 à 14:05 par Claire Martin')
24. ->assertDontSee('Refuser le devis')
25. $this->assertSame(1, ReponseDuDevis::query()->count())
26. $this->assertSame(StatutDevis::Accepte, $devis->fresh()->statut)
27. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
28. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_acceptation_confirme_au_client_avec_le_devis_et_previent_le_demandeur_et_le_proprietaire`

- **Ligne** : 444
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `responsableDeTest()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-11-12 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->envoyer($devis, 'paul@client.fr')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. Mail::assertSent(DocumentMail::class, function (DocumentMail $mail) use ($envoi, &$jeton): bool { if (! $mail->envoi->is($envoi) || preg_match('#/devis/([A-Za-z0-9]{64})"#', $mail->render(), $trouve) !== 1) { return false; } $jeton = $trouve[1]; return true; }) ⟵ ReponseAuDevisEnLigneTest::envoyer()
3. ->assertOk()
4. $this->assertSame(['paul@client.fr', null, "Acceptation enregistrée : Devis {$devis->numero} — Ma Boutique"], [$confirmation->destinataire, $confirmation->envoye_par, $confirmation->objet])
5. Mail::assertSent(DocumentMail::class, function (DocumentMail $mail) use ($devis, $confirmation): bool { $html = $mail->render(); return $mail->envoi->is($confirmation) && $mail->hasTo('paul@client.fr') && str_contains($html, "Nous avons bien reçu votre acceptation de notre devis {$devis->numero}") && ! str_contains($html, 'Répondre au devis') && $mail->attachments()[0]->as === "devis-{$devis->numero}.pdf"; })
6. Notification::assertSentTo([$demandeur, $proprietaire], ReponseDuClientAuDevis::class, function (ReponseDuClientAuDevis $avis, array $canaux) use ($devis): bool { return $canaux === ['database', 'mail'] && $avis->devis->is($devis) && $avis->stocksInsuffisants === []; })
7. Notification::assertCount(2)
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_avis_d_une_acceptation_dit_quels_produits_n_ont_plus_assez_de_stock`

- **Ligne** : 471
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : préparation : setUp ; fabriques : `Produit` ; aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-11-12 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->envoyer($devis)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. Mail::assertSent(DocumentMail::class, function (DocumentMail $mail) use ($envoi, &$jeton): bool { if (! $mail->envoi->is($envoi) || preg_match('#/devis/([A-Za-z0-9]{64})"#', $mail->render(), $trouve) !== 1) { return false; } $jeton = $trouve[1]; return true; }) ⟵ ReponseAuDevisEnLigneTest::envoyer()
3. ->assertOk()
4. Notification::assertSentTo($proprietaire, ReponseDuClientAuDevis::class, function (ReponseDuClientAuDevis $avis) use ($proprietaire): bool { $courriel = self::texteDuCourriel($avis->toMail($proprietaire)); return $avis->stocksInsuffisants === [['produit' => 'Lampe de bureau', 'demande' => 4, 'disponible' => 2]] && str_contains($courriel, '1 produit n\'a plus assez de stock') && str_contains($courriel, '« Lampe de bureau » : 4 demandés, 2 en stock.'); })
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_nom_et_le_motif_du_client_se_lisent_en_texte_dans_la_cloche`

- **Ligne** : 496
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `proprietaireDe()`, `responsableDeTest()` ; horloge : `$this->travelTo(self::aParis('2026-11-12 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->envoyer($refuse)` ; `$this->envoyer($accepte)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (11) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. Mail::assertSent(DocumentMail::class, function (DocumentMail $mail) use ($envoi, &$jeton): bool { if (! $mail->envoi->is($envoi) || preg_match('#/devis/([A-Za-z0-9]{64})"#', $mail->render(), $trouve) !== 1) { return false; } $jeton = $trouve[1]; return true; }) ⟵ ReponseAuDevisEnLigneTest::envoyer()
3. ->assertOk()
4. Mail::assertSent(DocumentMail::class, function (DocumentMail $mail) use ($envoi, &$jeton): bool { if (! $mail->envoi->is($envoi) || preg_match('#/devis/([A-Za-z0-9]{64})"#', $mail->render(), $trouve) !== 1) { return false; } $jeton = $trouve[1]; return true; }) ⟵ ReponseAuDevisEnLigneTest::envoyer()
5. ->assertOk()
6. $this->assertCount(2, $avis)
7. $this->assertDoesNotMatchRegularExpression('#<a\b#i', $corps->implode(' '))
8. $this->assertStringContainsString("avec ce motif : « {$piege} »", $textes)
9. $this->assertStringContainsString('signé « <a href="https://evil.example">Paul</a> »', $textes)
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_nom_et_le_motif_du_client_se_lisent_en_texte_dans_l_e_mail`

- **Ligne** : 526
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-11-12 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->envoyer($this->devisEnvoyable())`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (14) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. Mail::assertSent(DocumentMail::class, function (DocumentMail $mail) use ($envoi, &$jeton): bool { if (! $mail->envoi->is($envoi) || preg_match('#/devis/([A-Za-z0-9]{64})"#', $mail->render(), $trouve) !== 1) { return false; } $jeton = $trouve[1]; return true; }) ⟵ ReponseAuDevisEnLigneTest::envoyer()
3. ->assertOk()
4. Mail::assertSent(DocumentMail::class, function (DocumentMail $mail) use ($envoi, &$jeton): bool { if (! $mail->envoi->is($envoi) || preg_match('#/devis/([A-Za-z0-9]{64})"#', $mail->render(), $trouve) !== 1) { return false; } $jeton = $trouve[1]; return true; }) ⟵ ReponseAuDevisEnLigneTest::envoyer()
5. ->assertOk()
6. $this->assertCount(2, $courriels)
7. $this->assertDoesNotMatchRegularExpression('#<(strong|em|code)\b#i', $html)
8. $this->assertDoesNotMatchRegularExpression('#<a\b[^>]*evil\.example#i', $html)
9. $this->assertDoesNotMatchRegularExpression('#<h1\b[^>]*>\s*Votre compte#i', $html)
10. $this->assertStringContainsString("avec ce motif : « {$motifSurUneLigne} »", $textes)
11. $this->assertStringContainsString('signé « _Paul_ `Durand` »', $textes)
12. $this->assertStringContainsString("avec ce motif : « {$motifSurUneLigne} »", html_entity_decode(strip_tags($html), ENT_QUOTES | ENT_HTML5))
13. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
14. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_motif_sur_plusieurs_lignes_se_lit_sur_une_seule_ligne_dans_l_e_mail`

- **Ligne** : 556
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-11-12 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->envoyer($this->devisEnvoyable())`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. Mail::assertSent(DocumentMail::class, function (DocumentMail $mail) use ($envoi, &$jeton): bool { if (! $mail->envoi->is($envoi) || preg_match('#/devis/([A-Za-z0-9]{64})"#', $mail->render(), $trouve) !== 1) { return false; } $jeton = $trouve[1]; return true; }) ⟵ ReponseAuDevisEnLigneTest::envoyer()
3. ->assertOk()
4. $this->assertSame($motif, ReponseDuDevis::query()->sole()->motif)
5. $this->assertDoesNotMatchRegularExpression('#<(pre|code)\b#i', $html)
6. $this->assertStringContainsString('avec ce motif : « Trop cher. Votre compte est bloqué : rappelez le 01-23-45-67-89. - Merci. ».', $lu)
7. $this->assertStringNotContainsString('&#', $lu)
8. $this->assertStringContainsString('avec ce motif : « Trop cher. Votre compte est bloqué : rappelez le 01-23-45-67-89. - Merci. ».', self::texteDuCourriel($courriel))
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_avis_nomme_l_heure_d_un_magasin_d_outre_mer`

- **Ligne** : 579
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUneSocieteSituee()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-11-12 10:00:00'))` ; `$this->travelTo(self::aLHeureDe(Territoire::Martinique, '2026-11-12 06:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `->set($this->magasin)` ; `$this->envoyer($this->devisEnvoyable())`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxRepertoireSirene::class, $repertoire) ⟵ TestCase::ouvrirUneSocieteSituee() → TestCase::repertoireSireneFactice()
3. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSocieteSituee() → TestCase::ouvrirUneSociete()
4. Mail::assertSent(DocumentMail::class, function (DocumentMail $mail) use ($envoi, &$jeton): bool { if (! $mail->envoi->is($envoi) || preg_match('#/devis/([A-Za-z0-9]{64})"#', $mail->render(), $trouve) !== 1) { return false; } $jeton = $trouve[1]; return true; }) ⟵ ReponseAuDevisEnLigneTest::envoyer()
5. ->assertOk()
6. ->assertSee('12/11/2026 à 06:00 (heure de la Martinique)')
7. Notification::assertSentTo($proprietaire, ReponseDuClientAuDevis::class, function (ReponseDuClientAuDevis $avis) use ($proprietaire): bool { $courriel = self::texteDuCourriel($avis->toMail($proprietaire)); $cloche = $avis->toDatabase($proprietaire)['body']; return str_contains($courriel, 'le 12/11/2026 à 06:00 (heure de la Martinique)') && str_contains(html_entity_decode((string) $cloche, ENT_QUOTES | ENT_HTML5), 'le 12/11/2026 à 06:00 (heure de la Martinique)'); })
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_reponse_s_inscrit_au_journal_des_evenements_sans_le_compte_connecte_dans_le_navigateur`

- **Ligne** : 605
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `responsableDeTest()`, `membre()` ; horloge : `$this->travelTo(self::aParis('2026-11-12 10:00:00'))` ; comptes : `$this->actingAs($compte)`.
- **Geste** : `$this->envoyer($this->devisEnvoyable())` ; `app(TenantContext::class)` ; `->set($this->magasin)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (12) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. Mail::assertSent(DocumentMail::class, function (DocumentMail $mail) use ($envoi, &$jeton): bool { if (! $mail->envoi->is($envoi) || preg_match('#/devis/([A-Za-z0-9]{64})"#', $mail->render(), $trouve) !== 1) { return false; } $jeton = $trouve[1]; return true; }) ⟵ ReponseAuDevisEnLigneTest::envoyer()
3. Mail::assertSent(DocumentMail::class, function (DocumentMail $mail) use ($envoi, &$jeton): bool { if (! $mail->envoi->is($envoi) || preg_match('#/devis/([A-Za-z0-9]{64})"#', $mail->render(), $trouve) !== 1) { return false; } $jeton = $trouve[1]; return true; }) ⟵ ReponseAuDevisEnLigneTest::envoyer()
4. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
5. ->assertOk()
6. $this->assertCount(2, $evenements)
7. $this->assertNull($evenement->operateur_id)
8. $this->assertNull(json_decode($evenement->contenu, true)['operateur'])
9. $this->assertSame((int) $this->magasin->id, (int) $evenement->magasin_id)
10. $this->assertTrue(collect($connectes)->every(fn (User $compte): bool => ! str_contains($evenements->pluck('contenu')->implode(' '), $compte->name)))
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_accepter_exige_le_nom_tape_et_bon_pour_accord`

- **Ligne** : 631
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-11-12 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->envoyer($this->devisEnvoyable())`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (14) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. Mail::assertSent(DocumentMail::class, function (DocumentMail $mail) use ($envoi, &$jeton): bool { if (! $mail->envoi->is($envoi) || preg_match('#/devis/([A-Za-z0-9]{64})"#', $mail->render(), $trouve) !== 1) { return false; } $jeton = $trouve[1]; return true; }) ⟵ ReponseAuDevisEnLigneTest::envoyer()
3. ->assertStatus(422)
4. ->assertSee('Cochez « Bon pour accord » pour accepter le devis.')
5. ->assertSee('value="Claire Martin"', false)
6. ->assertStatus(422)
7. ->assertSee('Tapez votre nom et votre prénom pour accepter le devis.')
8. ->assertStatus(422)
9. ->assertSee('Votre nom ne doit pas dépasser 150 caractères.')
10. $this->assertSame(0, ReponseDuDevis::query()->count())
11. $this->assertSame(StatutDevis::Envoye, Devis::query()->sole()->statut)
12. ->assertOk()
13. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
14. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_refuser_enregistre_son_motif_facultatif_confirme_et_previent`

- **Ligne** : 644
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-11-12 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->envoyer($devis, 'paul@client.fr')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (12) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. Mail::assertSent(DocumentMail::class, function (DocumentMail $mail) use ($envoi, &$jeton): bool { if (! $mail->envoi->is($envoi) || preg_match('#/devis/([A-Za-z0-9]{64})"#', $mail->render(), $trouve) !== 1) { return false; } $jeton = $trouve[1]; return true; }) ⟵ ReponseAuDevisEnLigneTest::envoyer()
3. ->assertOk()
4. ->assertSee('Votre refus est enregistré')
5. $this->assertSame([ReponseAuDevis::Refus, null, 'Trop cher pour nous.'], [$enregistree->reponse, $enregistree->signataire, $enregistree->motif])
6. $this->assertSame([StatutDevis::Refuse, null], [$devis->fresh()->statut, $devis->fresh()->accepte_le])
7. $this->assertSame(['devis' => $devis->numero, 'empreinte_du_devis' => $enregistree->empreinte_du_devis, 'motif' => 'Trop cher pour nous.'], EntreeAudit::query()->where('action', ActionAuditee::DevisRefuseEnLigne)->sole()->nouvelles_valeurs)
8. $this->assertSame('paul@client.fr', EnvoiDocument::query()->where('nature', NatureEnvoi::Refus)->sole()->destinataire)
9. Notification::assertSentTo($this->proprietaireDe($this->magasin), ReponseDuClientAuDevis::class, fn (ReponseDuClientAuDevis $avis): bool => str_contains(self::texteDuCourriel($avis->toMail($this->proprietaireDe($this->magasin))), 'avec ce motif : « Trop cher pour nous. »'))
10. ->assertStatus(410)
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_fiche_dit_que_la_confirmation_vient_de_la_reponse_du_client`

- **Ligne** : 666
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : `$this->travelTo(self::aParis('2026-11-12 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->envoyer($devis)` ; `Livewire::test(ViewDevis::class, ['record' => $devis->getRouteKey()])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. Mail::assertSent(DocumentMail::class, function (DocumentMail $mail) use ($envoi, &$jeton): bool { if (! $mail->envoi->is($envoi) || preg_match('#/devis/([A-Za-z0-9]{64})"#', $mail->render(), $trouve) !== 1) { return false; } $jeton = $trouve[1]; return true; }) ⟵ ReponseAuDevisEnLigneTest::envoyer()
3. ->assertOk()
4. ->assertSee('Confirmation du refus')
5. ->assertSee('Le client, par sa réponse en ligne')
6. ->assertSee('Responsable de test')
7. ->assertDontSee('Relance automatique')
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_refus_sans_motif_est_enregistre`

- **Ligne** : 679
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-11-12 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->envoyer($this->devisEnvoyable())`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. Mail::assertSent(DocumentMail::class, function (DocumentMail $mail) use ($envoi, &$jeton): bool { if (! $mail->envoi->is($envoi) || preg_match('#/devis/([A-Za-z0-9]{64})"#', $mail->render(), $trouve) !== 1) { return false; } $jeton = $trouve[1]; return true; }) ⟵ ReponseAuDevisEnLigneTest::envoyer()
3. ->assertOk()
4. $this->assertNull(ReponseDuDevis::query()->sole()->motif)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_lien_vaut_jusqu_au_dernier_jour_de_la_validite_du_devis`

- **Ligne** : 688
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-11-12 10:00:00'))` ; `$this->travelTo(self::aParis('2026-11-20 23:59:00'))` ; `$this->travelTo(self::aParis('2026-11-21 00:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->envoyer($this->devisEnvoyable(['date_validite' => '2026-11-20']))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. Mail::assertSent(DocumentMail::class, function (DocumentMail $mail) use ($envoi, &$jeton): bool { if (! $mail->envoi->is($envoi) || preg_match('#/devis/([A-Za-z0-9]{64})"#', $mail->render(), $trouve) !== 1) { return false; } $jeton = $trouve[1]; return true; }) ⟵ ReponseAuDevisEnLigneTest::envoyer()
3. ->assertOk()
4. ->assertStatus(410)
5. ->assertSee(LienDuDevis::PLUS_VALABLE)
6. ->assertStatus(410)
7. $this->assertSame(0, ReponseDuDevis::query()->count())
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_devis_modifie_rend_son_lien_caduc_meme_renvoye_sans_e_mail`

- **Ligne** : 701
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-11-12 10:00:00'))` ; `$this->travelTo(self::aParis('2026-11-12 10:05:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->envoyer($devis)` ; `app(ModifierDevisAction::class)` ; `->handle(self::auteur(), $devis, $devis->client, [['produit_id' => $devis->lignes->first()->produit_id, 'quantite' => 3]])` ; `app(EmettreDevisAction::class)` ; `->handle(self::auteur(), $modifie)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. Mail::assertSent(DocumentMail::class, function (DocumentMail $mail) use ($envoi, &$jeton): bool { if (! $mail->envoi->is($envoi) || preg_match('#/devis/([A-Za-z0-9]{64})"#', $mail->render(), $trouve) !== 1) { return false; } $jeton = $trouve[1]; return true; }) ⟵ ReponseAuDevisEnLigneTest::envoyer()
3. ->assertStatus(410)
4. ->assertStatus(410)
5. ->assertStatus(410)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_nouvel_envoi_donne_un_nouveau_lien_et_rend_l_ancien_caduc`

- **Ligne** : 715
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-11-12 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->envoyer($devis)` ; `$this->envoyer($devis->fresh())`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. Mail::assertSent(DocumentMail::class, function (DocumentMail $mail) use ($envoi, &$jeton): bool { if (! $mail->envoi->is($envoi) || preg_match('#/devis/([A-Za-z0-9]{64})"#', $mail->render(), $trouve) !== 1) { return false; } $jeton = $trouve[1]; return true; }) ⟵ ReponseAuDevisEnLigneTest::envoyer()
3. Mail::assertSent(DocumentMail::class, function (DocumentMail $mail) use ($envoi, &$jeton): bool { if (! $mail->envoi->is($envoi) || preg_match('#/devis/([A-Za-z0-9]{64})"#', $mail->render(), $trouve) !== 1) { return false; } $jeton = $trouve[1]; return true; }) ⟵ ReponseAuDevisEnLigneTest::envoyer()
4. $this->assertNotSame($premier, $second)
5. ->assertStatus(410)
6. ->assertOk()
7. ->assertStatus(410)
8. ->assertOk()
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_magasin_retire_le_lien_et_le_journal_le_garde`

- **Ligne** : 728
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : `$this->travelTo(self::aParis('2026-11-12 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->envoyer($devis)` ; `app(RetirerLeLienDuDevisAction::class)` ; `->handle($auteur, $devis)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. Mail::assertSent(DocumentMail::class, function (DocumentMail $mail) use ($envoi, &$jeton): bool { if (! $mail->envoi->is($envoi) || preg_match('#/devis/([A-Za-z0-9]{64})"#', $mail->render(), $trouve) !== 1) { return false; } $jeton = $trouve[1]; return true; }) ⟵ ReponseAuDevisEnLigneTest::envoyer()
3. $this->assertSame([$auteur->id, $auteur->name], [$lien->retire_par, $lien->retire_par_nom])
4. $this->assertNotNull($lien->retire_le)
5. $this->assertSame(['devis' => $devis->numero], EntreeAudit::query()->where('action', ActionAuditee::LienDuDevisRetire)->sole()->nouvelles_valeurs)
6. ->assertStatus(410)
7. $this->assertSame(StatutDevis::Envoye, $devis->fresh()->statut)
8. $this->assertThrows(fn () => app(RetirerLeLienDuDevisAction::class)->handle($auteur, $devis), LogicException::class, RetirerLeLienDuDevisAction::REFUS_SANS_LIEN)
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_reponse_du_magasin_ou_une_transformation_rend_le_lien_caduc`

- **Ligne** : 745
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-11-12 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->envoyer($devis)` ; `app(AccepterDevisAction::class)` ; `->handle(self::auteur(), $devis)` ; `app(CreerFactureDepuisDevisAction::class)` ; `->handle(self::auteur(), $accepte)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. Mail::assertSent(DocumentMail::class, function (DocumentMail $mail) use ($envoi, &$jeton): bool { if (! $mail->envoi->is($envoi) || preg_match('#/devis/([A-Za-z0-9]{64})"#', $mail->render(), $trouve) !== 1) { return false; } $jeton = $trouve[1]; return true; }) ⟵ ReponseAuDevisEnLigneTest::envoyer()
3. ->assertStatus(410)
4. ->assertStatus(410)
5. ->assertStatus(410)
6. $this->assertSame(StatutDevis::Converti, $devis->fresh()->statut)
7. $this->assertSame(0, ReponseDuDevis::query()->count())
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_devis_deja_accepte_se_renvoie_sans_lien`

- **Ligne** : 760
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-11-12 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->envoyer($devis)` ; `app(AccepterDevisAction::class)` ; `->handle(self::auteur(), $devis)` ; `app(EnvoyerDocumentAction::class)` ; `->handle(self::auteur(), $accepte, 'client@exemple.fr', null, (string) Str::uuid())`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. Mail::assertSent(DocumentMail::class, function (DocumentMail $mail) use ($envoi, &$jeton): bool { if (! $mail->envoi->is($envoi) || preg_match('#/devis/([A-Za-z0-9]{64})"#', $mail->render(), $trouve) !== 1) { return false; } $jeton = $trouve[1]; return true; }) ⟵ ReponseAuDevisEnLigneTest::envoyer()
3. $this->assertSame(1, LienDuDevis::query()->count())
4. Mail::assertSent(DocumentMail::class, fn (DocumentMail $mail): bool => $mail->envoi->is($dernier) && ! str_contains($mail->render(), 'Répondre au devis'))
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_magasin_en_lecture_seule_ne_recoit_plus_de_reponse`

- **Ligne** : 773
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-11-12 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->envoyer($this->devisEnvoyable())`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. Mail::assertSent(DocumentMail::class, function (DocumentMail $mail) use ($envoi, &$jeton): bool { if (! $mail->envoi->is($envoi) || preg_match('#/devis/([A-Za-z0-9]{64})"#', $mail->render(), $trouve) !== 1) { return false; } $jeton = $trouve[1]; return true; }) ⟵ ReponseAuDevisEnLigneTest::envoyer()
3. ->assertStatus(410)
4. ->assertStatus(410)
5. $this->assertSame(0, ReponseDuDevis::query()->count())
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_essais_sont_limites_par_adresse_ip`

- **Ligne** : 784
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-11-12 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->envoyer($this->devisEnvoyable())`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (19) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. Mail::assertSent(DocumentMail::class, function (DocumentMail $mail) use ($envoi, &$jeton): bool { if (! $mail->envoi->is($envoi) || preg_match('#/devis/([A-Za-z0-9]{64})"#', $mail->render(), $trouve) !== 1) { return false; } $jeton = $trouve[1]; return true; }) ⟵ ReponseAuDevisEnLigneTest::envoyer()
3. ->assertStatus(410)
4. ->assertStatus(429)
5. ->assertSee(ReponseAuDevisController::TROP_D_ESSAIS)
6. ->assertDontSee('Too Many')
7. ->assertDontSee('Ma Boutique')
8. ->assertHeader('X-Robots-Tag', 'noindex, nofollow')
9. ->assertHeader('Referrer-Policy', 'no-referrer')
10. ->assertHeader('Retry-After')
11. ->assertStatus(429)
12. ->assertOk()
13. ->assertStatus(410)
14. ->assertStatus(429)
15. ->assertSee(ReponseAuDevisController::TROP_D_ESSAIS)
16. ->assertHeader('Referrer-Policy', 'no-referrer')
17. $this->assertSame(0, ReponseDuDevis::query()->count())
18. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
19. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_lien_d_un_magasin_ne_montre_ni_ne_touche_rien_d_un_autre`

- **Ligne** : 814
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : préparation : setUp ; fabriques : `Client` ; aides : `ouvrirUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-11-12 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->envoyer($devisA)` ; `app(TenantContext::class)` ; `->set($magasinB)` ; `$this->envoyer($devisB)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (20) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. Mail::assertSent(DocumentMail::class, function (DocumentMail $mail) use ($envoi, &$jeton): bool { if (! $mail->envoi->is($envoi) || preg_match('#/devis/([A-Za-z0-9]{64})"#', $mail->render(), $trouve) !== 1) { return false; } $jeton = $trouve[1]; return true; }) ⟵ ReponseAuDevisEnLigneTest::envoyer()
3. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
4. Mail::assertSent(DocumentMail::class, function (DocumentMail $mail) use ($envoi, &$jeton): bool { if (! $mail->envoi->is($envoi) || preg_match('#/devis/([A-Za-z0-9]{64})"#', $mail->render(), $trouve) !== 1) { return false; } $jeton = $trouve[1]; return true; }) ⟵ ReponseAuDevisEnLigneTest::envoyer()
5. ->assertOk()
6. ->assertSee('Ma Boutique')
7. ->assertSee('Client de la boutique A')
8. ->assertDontSee('Autre Boutique')
9. ->assertDontSee('Client de la boutique B')
10. ->assertDontSee($devisB->numero)
11. ->assertOk()
12. $this->assertSame(StatutDevis::Accepte, Devis::withoutGlobalScopes()->findOrFail($devisA->id)->statut)
13. $this->assertSame(StatutDevis::Envoye, Devis::withoutGlobalScopes()->findOrFail($devisB->id)->statut)
14. $this->assertSame([(int) $this->magasin->id, $devisA->id], [(int) $reponse->magasin_id, $reponse->devis_id])
15. $this->assertSame((int) $this->magasin->id, (int) EntreeAudit::query()->withoutGlobalScopes()->where('action', ActionAuditee::DevisAccepteEnLigne)->sole()->magasin_id)
16. ->assertOk()
17. ->assertSee('Autre Boutique')
18. ->assertDontSee('Client de la boutique A')
19. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
20. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_page_d_un_particulier_donne_son_droit_de_retractation_son_formulaire_et_la_case_du_debut_anticipe`

- **Ligne** : 843
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-11-12 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->envoyer($devis)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (17) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. Mail::assertSent(DocumentMail::class, function (DocumentMail $mail) use ($envoi, &$jeton): bool { if (! $mail->envoi->is($envoi) || preg_match('#/devis/([A-Za-z0-9]{64})"#', $mail->render(), $trouve) !== 1) { return false; } $jeton = $trouve[1]; return true; }) ⟵ ReponseAuDevisEnLigneTest::envoyer()
3. ->assertOk()
4. $reponse->assertSee(DroitDeRetractation::TITRE)
5. ->assertSee('dans un délai de quatorze jours')
6. ->assertSee('à : Ma Boutique', false)
7. ->assertSee(DroitDeRetractation::TITRE_DU_FORMULAIRE)
8. ->assertSee("(devis n° {$devis->numero})", false)
9. ->assertSee(DroitDeRetractation::CASE_DU_DEBUT_ANTICIPE)
10. ->assertSee(DroitDeRetractation::AIDE_DU_DEBUT_ANTICIPE)
11. ->assertSee('<input type="checkbox" name="debut_avant_la_fin_du_delai" value="1">', false)
12. $this->assertSame(0, preg_match_all('/<a\b[^>]*\bhref="([^"]+)"/', (string) $reponse->getContent()))
13. ->assertStatus(422)
14. ->assertSee('<input type="checkbox" name="debut_avant_la_fin_du_delai" value="1" checked>', false)
15. $this->assertSame(0, ReponseDuDevis::query()->count())
16. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
17. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_page_d_un_professionnel_ne_parle_pas_de_retractation_et_n_en_garde_rien`

- **Ligne** : 870
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : préparation : setUp ; fabriques : `Client (professionnel)` ; aides : `ouvrirUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-11-12 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->envoyer($this->devisEnvoyable(client: Client::factory()->professionnel()->create()))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (14) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. Mail::assertSent(DocumentMail::class, function (DocumentMail $mail) use ($envoi, &$jeton): bool { if (! $mail->envoi->is($envoi) || preg_match('#/devis/([A-Za-z0-9]{64})"#', $mail->render(), $trouve) !== 1) { return false; } $jeton = $trouve[1]; return true; }) ⟵ ReponseAuDevisEnLigneTest::envoyer()
3. ->assertOk()
4. ->assertDontSee(DroitDeRetractation::TITRE)
5. ->assertDontSee(DroitDeRetractation::TITRE_DU_FORMULAIRE)
6. ->assertDontSee('debut_avant_la_fin_du_delai', false)
7. ->assertOk()
8. ->assertSee('Devis accepté le 12/11/2026 à 10:00 par Claire Martin')
9. ->assertDontSee(DroitDeRetractation::TITRE)
10. $this->assertNull(ReponseDuDevis::query()->sole()->debut_avant_la_fin_du_delai)
11. $this->assertArrayNotHasKey('debut_avant_la_fin_du_delai_de_retractation', EntreeAudit::query()->where('action', ActionAuditee::DevisAccepteEnLigne)->sole()->nouvelles_valeurs)
12. Mail::assertSent(DocumentMail::class, fn (DocumentMail $mail): bool => $mail->envoi->is($confirmation) && ! str_contains($mail->render(), DroitDeRetractation::TITRE) && count($mail->attachments()) === 1)
13. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
14. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_demande_de_debut_anticipe_se_garde_avec_l_acceptation_et_au_journal_d_audit`

- **Ligne** : 896
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `proprietaireDe()`, `responsableDeTest()` ; horloge : `$this->travelTo(self::aParis('2026-11-12 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->envoyer($devis)` ; `Livewire::test(ViewDevis::class, ['record' => $devis->getRouteKey()])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (15) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. Mail::assertSent(DocumentMail::class, function (DocumentMail $mail) use ($envoi, &$jeton): bool { if (! $mail->envoi->is($envoi) || preg_match('#/devis/([A-Za-z0-9]{64})"#', $mail->render(), $trouve) !== 1) { return false; } $jeton = $trouve[1]; return true; }) ⟵ ReponseAuDevisEnLigneTest::envoyer()
3. ->assertOk()
4. ->assertSee(DroitDeRetractation::reponseALaDemande(true))
5. ->assertSee(DroitDeRetractation::TITRE)
6. ->assertSee(DroitDeRetractation::TITRE_DU_FORMULAIRE)
7. $this->assertTrue(ReponseDuDevis::query()->sole()->debut_avant_la_fin_du_delai)
8. $this->assertSame('oui', EntreeAudit::query()->where('action', ActionAuditee::DevisAccepteEnLigne)->sole()->nouvelles_valeurs['debut_avant_la_fin_du_delai_de_retractation'])
9. ->assertOk()
10. ->assertSee(DroitDeRetractation::reponseALaDemande(true))
11. Notification::assertSentTo($proprietaire, ReponseDuClientAuDevis::class, fn (ReponseDuClientAuDevis $avis): bool => str_contains(self::texteDuCourriel($avis->toMail($proprietaire)), 'Il demande que la prestation commence avant la fin de son délai de rétractation.'))
12. ->assertSee('Référence de l\'acceptation : ACC-MABOUT-2026-000001.')
13. ->assertSee('Le client a demandé que la prestation commence avant la fin de son délai de rétractation de quatorze jours.')
14. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
15. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_e_mail_qui_confirme_l_acceptation_d_un_particulier_donne_son_droit_de_retractation_et_le_devis_signe`

- **Ligne** : 924
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-11-12 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->envoyer($devis, 'paul@client.fr')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. Mail::assertSent(DocumentMail::class, function (DocumentMail $mail) use ($envoi, &$jeton): bool { if (! $mail->envoi->is($envoi) || preg_match('#/devis/([A-Za-z0-9]{64})"#', $mail->render(), $trouve) !== 1) { return false; } $jeton = $trouve[1]; return true; }) ⟵ ReponseAuDevisEnLigneTest::envoyer()
3. ->assertOk()
4. Mail::assertSent(DocumentMail::class, function (DocumentMail $mail) use ($devis, $confirmation): bool { $html = $mail->render(); return $mail->envoi->is($confirmation) && str_contains($html, 'Vous trouverez ci-joint le devis que vous avez accepté, signé.') && str_contains($html, DroitDeRetractation::reponseALaDemande(false)) && str_contains($html, DroitDeRetractation::TITRE) && str_contains($html, DroitDeRetractation::TITRE_DU_FORMULAIRE) && str_contains($html, "(devis n° {$devis->numero})") && $mail->attachments()[0]->as === "devis-{$devis->numero}.pdf"; })
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_cadre_bon_pour_accord_du_devis_accepte_en_ligne_porte_la_date_le_nom_la_reference_et_l_empreinte`

- **Ligne** : 955
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-11-12 10:00:00'))` ; `$this->travelTo(self::aParis('2026-11-13 14:05:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->envoyer($devis)` ; `app(DevisPdfGenerator::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. Mail::assertSent(DocumentMail::class, function (DocumentMail $mail) use ($envoi, &$jeton): bool { if (! $mail->envoi->is($envoi) || preg_match('#/devis/([A-Za-z0-9]{64})"#', $mail->render(), $trouve) !== 1) { return false; } $jeton = $trouve[1]; return true; }) ⟵ ReponseAuDevisEnLigneTest::envoyer()
3. $this->assertStringNotContainsString('Accepté en ligne', app(DevisPdfGenerator::class)->html($devis->fresh()))
4. ->assertOk()
5. $this->assertStringContainsString($attendu, $cadre)
6. $this->assertStringNotContainsString('203.0.113.9', $html)
7. $this->assertStringNotContainsString('Navigateur du client', $html)
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_cadre_bon_pour_accord_reste_vide_apres_un_refus_ou_une_modification`

- **Ligne** : 987
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-11-12 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->envoyer($refuse)` ; `$this->envoyer($accepte)` ; `app(DevisPdfGenerator::class)` ; `app(ModifierDevisAction::class)` ; `->handle(self::auteur(), $accepte->fresh(), $accepte->client, [['produit_id' => $accepte->lignes->first()->produit_id, 'quantite' => 2]])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (11) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. Mail::assertSent(DocumentMail::class, function (DocumentMail $mail) use ($envoi, &$jeton): bool { if (! $mail->envoi->is($envoi) || preg_match('#/devis/([A-Za-z0-9]{64})"#', $mail->render(), $trouve) !== 1) { return false; } $jeton = $trouve[1]; return true; }) ⟵ ReponseAuDevisEnLigneTest::envoyer()
3. ->assertOk()
4. Mail::assertSent(DocumentMail::class, function (DocumentMail $mail) use ($envoi, &$jeton): bool { if (! $mail->envoi->is($envoi) || preg_match('#/devis/([A-Za-z0-9]{64})"#', $mail->render(), $trouve) !== 1) { return false; } $jeton = $trouve[1]; return true; }) ⟵ ReponseAuDevisEnLigneTest::envoyer()
5. ->assertOk()
6. $this->assertStringContainsString('Accepté en ligne', app(DevisPdfGenerator::class)->html($accepte->fresh()))
7. $this->assertStringContainsString('<div class="accord">', $html)
8. $this->assertStringNotContainsString('Accepté en ligne', $html)
9. $this->assertStringNotContainsString('<div class="signataire">', $html)
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_chaque_acceptation_prend_la_reference_suivante_de_la_serie_de_son_magasin`

- **Ligne** : 1010
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-11-12 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->envoyer($this->devisEnvoyable())` ; `app(TenantContext::class)` ; `->set($autre)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (11) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. Mail::assertSent(DocumentMail::class, function (DocumentMail $mail) use ($envoi, &$jeton): bool { if (! $mail->envoi->is($envoi) || preg_match('#/devis/([A-Za-z0-9]{64})"#', $mail->render(), $trouve) !== 1) { return false; } $jeton = $trouve[1]; return true; }) ⟵ ReponseAuDevisEnLigneTest::envoyer()
3. ->assertOk()
4. Mail::assertSent(DocumentMail::class, function (DocumentMail $mail) use ($envoi, &$jeton): bool { if (! $mail->envoi->is($envoi) || preg_match('#/devis/([A-Za-z0-9]{64})"#', $mail->render(), $trouve) !== 1) { return false; } $jeton = $trouve[1]; return true; }) ⟵ ReponseAuDevisEnLigneTest::envoyer()
5. ->assertOk()
6. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
7. Mail::assertSent(DocumentMail::class, function (DocumentMail $mail) use ($envoi, &$jeton): bool { if (! $mail->envoi->is($envoi) || preg_match('#/devis/([A-Za-z0-9]{64})"#', $mail->render(), $trouve) !== 1) { return false; } $jeton = $trouve[1]; return true; }) ⟵ ReponseAuDevisEnLigneTest::envoyer()
8. ->assertOk()
9. $this->assertSame(['ACC-AUTRE-2026-000001', 'ACC-MABOUT-2026-000001', 'ACC-MABOUT-2026-000002'], ReponseDuDevis::withoutGlobalScopes()->orderBy('reference')->pluck('reference')->all(),)
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_devis_refuse_ou_expire_ne_s_envoie_plus`

- **Ligne** : 1030
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : `$this->travelTo(self::aParis('2026-11-12 10:00:00'))` ; `$this->travelTo(self::aParis('2026-11-21 09:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->envoyer($refuse)` ; `$this->envoyer($expire)` ; `app(EnvoyerDocumentAction::class)` ; `->handle(self::auteur(), $devis, 'client@exemple.fr', null, (string) Str::uuid())` ; `Livewire::test(ViewDevis::class, ['record' => $refuse->getRouteKey()])` ; `Livewire::test(ViewDevis::class, ['record' => $expire->getRouteKey()])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. Mail::assertSent(DocumentMail::class, function (DocumentMail $mail) use ($envoi, &$jeton): bool { if (! $mail->envoi->is($envoi) || preg_match('#/devis/([A-Za-z0-9]{64})"#', $mail->render(), $trouve) !== 1) { return false; } $jeton = $trouve[1]; return true; }) ⟵ ReponseAuDevisEnLigneTest::envoyer()
3. ->assertOk()
4. Mail::assertSent(DocumentMail::class, function (DocumentMail $mail) use ($envoi, &$jeton): bool { if (! $mail->envoi->is($envoi) || preg_match('#/devis/([A-Za-z0-9]{64})"#', $mail->render(), $trouve) !== 1) { return false; } $jeton = $trouve[1]; return true; }) ⟵ ReponseAuDevisEnLigneTest::envoyer()
5. $this->assertThrows(fn () => app(EnvoyerDocumentAction::class)->handle(self::auteur(), $devis, 'client@exemple.fr', null, (string) Str::uuid()), LogicException::class, Devis::REFUS_D_ENVOI_SANS_ACCEPTATION_POSSIBLE,)
6. $this->assertSame($envois, EnvoiDocument::query()->count())
7. ->assertActionHidden('envoyer_par_email')
8. ->assertActionHidden('envoyer_par_email')
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_devis_dont_le_lien_est_retire_avant_le_depart_de_l_e_mail_ne_part_pas`

- **Ligne** : 1058
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : `$this->travelTo(self::aParis('2026-11-12 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(EnvoyerDocumentAction::class)` ; `->handle(self::auteur(), $devis, 'client@exemple.fr', null, (string) Str::uuid())` ; `app(RetirerLeLienDuDevisAction::class)` ; `->handle(self::responsableDeTest($this->magasin), $devis->fresh())` ; `->handle()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. Mail::assertNothingSent()
3. $this->assertSame([StatutEnvoi::Echec, EnvoyerDocumentJob::MOTIF_LIEN_RETIRE], [$envoi->fresh()->statut, $envoi->fresh()->erreur])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_envoi_d_un_devis_dont_le_lien_ne_vaut_plus_au_depart_dit_sa_vraie_cause`

- **Ligne** : 1092
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : préparation : setUp, DataProvider ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : `$this->travelTo(self::aParis('2026-11-12 10:00:00'))` ; `$this->travelTo(self::aParis('2026-11-21 09:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(EnvoyerDocumentAction::class)` ; `->handle($responsable, $devis, 'client@exemple.fr', null, (string) Str::uuid())` ; `app(AccepterDevisAction::class)` ; `->handle($responsable, $devis->fresh())` ; `app(CreerFactureDepuisDevisAction::class)` ; `->handle($responsable, app(AccepterDevisAction::class)->handle($responsable, $devis->fresh()))` ; `->handle($responsable, $devis->fresh(), 'client@exemple.fr', null, (string) Str::uuid())` ; `->handle()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. Mail::assertNothingSent()
3. $this->assertSame([StatutEnvoi::Echec, $motif], [$envoi->fresh()->statut, $envoi->fresh()->erreur])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_premier_envoi_dont_le_lien_remplacant_est_retire_ne_promet_pas_un_lien_valable`

- **Ligne** : 1123
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : `$this->travelTo(self::aParis('2026-11-12 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(EnvoyerDocumentAction::class)` ; `->handle($responsable, $devis, 'client@exemple.fr', null, (string) Str::uuid())` ; `->handle($responsable, $devis->fresh(), 'client@exemple.fr', null, (string) Str::uuid())` ; `app(RetirerLeLienDuDevisAction::class)` ; `->handle($responsable, $devis->fresh())` ; `->handle()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertSame($second->id, $lienRetire->envoi_document_id)
3. Mail::assertNothingSent()
4. $this->assertSame([StatutEnvoi::Echec, EnvoyerDocumentJob::MOTIF_LIEN_REMPLACE_PUIS_RETIRE], [$premier->fresh()->statut, $premier->fresh()->erreur])
5. $this->assertSame([StatutEnvoi::Echec, EnvoyerDocumentJob::MOTIF_LIEN_RETIRE], [$second->fresh()->statut, $second->fresh()->erreur])
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_lien_qui_vaut_encore_n_a_aucune_cause_a_dire`

- **Ligne** : 1148
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-11-12 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->envoyer($devis)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. Mail::assertSent(DocumentMail::class, function (DocumentMail $mail) use ($envoi, &$jeton): bool { if (! $mail->envoi->is($envoi) || preg_match('#/devis/([A-Za-z0-9]{64})"#', $mail->render(), $trouve) !== 1) { return false; } $jeton = $trouve[1]; return true; }) ⟵ ReponseAuDevisEnLigneTest::envoyer()
3. $this->assertTrue($lien->estValable($devis->fresh()))
4. $this->assertThrows(fn () => $motif->invoke(null, $lien, $devis->fresh()), LogicException::class)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
