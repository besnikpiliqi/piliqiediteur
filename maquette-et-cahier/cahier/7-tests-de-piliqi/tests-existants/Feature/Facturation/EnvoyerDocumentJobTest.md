# `tests/Feature/Facturation/EnvoyerDocumentJobTest.php`

- **Sort du fichier** : adapter
- **Module** : 7 (35)
- **Objet** : Devis, envois, relances, preuves d'opération et ventes hors de France.
- **Tests** : 35 ; **assertions** (développées dans les aides) : 221 ; sorts : adapter 34, garder 1

## `test_la_facture_part_au_destinataire_avec_son_pdf_au_nom_du_magasin`

- **Ligne** : 64
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : fabriques : `Client (professionnel)` ; aides : `magasin()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFacture(Client::factory()->professionnel()->create())` ; `app(EnvoyerDocumentAction::class)` ; `->handle(self::auteur(), $facture, 'compta@client.fr', "Bonjour Paul,\nVoici la facture de la réparation.")`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. Mail::assertSent(DocumentMail::class, function (DocumentMail $mail) use ($facture): bool { $pdf = $mail->attachments()[0]; return $mail->hasTo('compta@client.fr') && $mail->hasFrom(config('mail.from.address'), 'Ma Boutique') && $mail->hasReplyTo('contact@ma-boutique.fr', 'Ma Boutique') && $mail->hasSubject("Facture {$facture->numero} — Ma Boutique") && [$pdf->as, $pdf->mime] === ["facture-{$facture->numero}.pdf", 'application/pdf'] && str_starts_with($this->contenuDe($pdf), '%PDF'); })
2. $this->assertSame(StatutEnvoi::Envoye, $envoi->statut)
3. $this->assertNotNull($envoi->envoye_le)
4. $this->assertNull($envoi->erreur)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_e_mail_presente_le_document_puis_le_message_de_l_expediteur`

- **Ligne** : 92
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : fabriques : `Client (professionnel)`, `EnvoiDocument (for)` ; aides : `magasin()` ; horloge : `$this->travelTo(self::aParis('2026-10-31 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFacture(Client::factory()->professionnel()->create())`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $mail->assertSeeInOrderInHtml(['Ma Boutique', "Veuillez trouver ci-joint notre facture {$facture->numero} d'un montant de 120,00 € TTC, à régler au plus tard le 30/11/2026.", 'Bonjour Paul,', 'Voici la facture de la réparation.', 'Cordialement,', 'Tél. 01 23 45 67 89',], escape: false)
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_e_mail_d_une_facture_reglee_a_son_emission_ne_demande_pas_de_la_regler`

- **Ligne** : 116
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : fabriques : `Client (professionnel)`, `EnvoiDocument (for)` ; aides : `magasin()`, `produit()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(EmettreFactureAction::class)` ; `->handle(self::auteur(), app(CreerFactureAction::class)->handle(self::auteur(), Client::factory()->professionnel()->create(), [['produit_id' => $this…` ; `app(CreerFactureAction::class)` ; `->handle(self::auteur(), Client::factory()->professionnel()->create(), [['produit_id' => $this->produit()->id, 'quantite' => 1]])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $mail->assertSeeInHtml("Veuillez trouver ci-joint notre facture {$facture->numero} d'un montant de 120,00 € TTC, déjà réglée.", escape: false)
2. $mail->assertDontSeeInHtml('à régler')
3. $this->assertSame(['2026-11-08', 0], [$facture->date_echeance, $facture->montantRestantEnCentimes()])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_message_de_l_expediteur_n_est_jamais_interprete`

- **Ligne** : 137
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : fabriques : `Client`, `EnvoiDocument (for)` ; aides : `magasin()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFacture(Client::factory()->create())`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $mail->assertDontSeeInHtml('<script>alert(1)</script>', escape: false)
2. $mail->assertSeeInHtml('<script>alert(1)</script>')
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_message_de_l_expediteur_n_est_jamais_mis_en_forme`

- **Ligne** : 156
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : fabriques : `Client`, `EnvoiDocument (for)` ; aides : `magasin()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFacture(Client::factory()->create())`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $mail->assertDontSeeInHtml($balise, escape: false)
2. $mail->assertSeeInOrderInHtml(['# Urgent', 'Réglez ici : [payer](https://pirate.example/payer)', 'merci *beaucoup*', '1. vite', 'Boutique *étoilée*'], escape: false)
3. $mail->assertSeeInOrderInText(['# Urgent', 'Réglez ici : [payer](https://pirate.example/payer)', 'merci *beaucoup*', '1. vite', 'Cordialement,'])
4. $mail->assertDontSeeInText('<p>')
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_devis_part_sans_pdf_et_dit_qu_il_attend_en_ligne`

- **Ligne** : 178
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : fabriques : `Client` ; aides : `magasin()`, `produit()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerDevisAction::class)` ; `->handle(self::auteur(), Client::factory()->create(), [['produit_id' => $this->produit()->id, 'quantite' => 1]], ['date_validite' => '2026-12-31'])` ; `app(EnvoyerDocumentAction::class)` ; `->handle(self::auteur(), $devis, 'client@exemple.fr', null)` ; `(new DocumentMail($devis->envois()->firstOrFail(), '%PDF', 'devis.pdf'))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. Mail::assertSent(DocumentMail::class, fn (DocumentMail $mail): bool => $mail->attachments() === [] && str_contains($mail->render(), 'Répondre au devis'))
2. $this->assertStringContainsString("Votre devis {$devis->numero} d'un montant de 120,00 € TTC vous attend en ligne : vous pouvez le lire, puis l'accepter ou le refuser.", (new DocumentMail($devis->envois()->firstOrFail(), '%PDF', 'devis.pdf'))->render(),)
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_avoir_part_avec_son_pdf`

- **Ligne** : 195
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : fabriques : `Client` ; aides : `magasin()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFacture(Client::factory()->create())` ; `app(EmettreAvoirAction::class)` ; `->handle(self::auteur(), app(CreerAvoirAction::class)->handle(self::auteur(), $facture->client, [['ligne_facture_id' => $facture->lignes->first()->id…` ; `app(CreerAvoirAction::class)` ; `->handle(self::auteur(), $facture->client, [['ligne_facture_id' => $facture->lignes->first()->id, 'quantite' => 1]])` ; `app(EnvoyerDocumentAction::class)` ; `->handle(self::auteur(), $avoir, 'client@exemple.fr', null)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. Mail::assertSent(DocumentMail::class, fn (DocumentMail $mail): bool => $mail->attachments()[0]->as === "avoir-{$avoir->numero}.pdf" && str_starts_with($this->contenuDe($mail->attachments()[0]), '%PDF'))
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_relance_part_avec_son_rappel_et_la_facture`

- **Ligne** : 212
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : fabriques : `Client` ; aides : `magasin()` ; horloge : `$this->travelTo(self::aParis('2026-10-15 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFactureEchueLe(Client::factory()->create(), '2026-09-30')` ; `app(EnvoyerDocumentAction::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. Mail::assertSent(DocumentMail::class, function (DocumentMail $mail) use ($facture): bool { $html = $mail->render(); return $mail->attachments()[0]->as === "ticket-{$facture->numero}.pdf" && str_contains($html, 'il reste 120,00 € à payer') && ! str_contains($html, 'Veuillez trouver ci-joint'); })
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_envoi_deja_envoye_ne_repart_jamais`

- **Ligne** : 230
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : fabriques : `EnvoiDocument (for, envoye)`, `Client` ; aides : `magasin()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFacture(Client::factory()->create())` ; `(new EnvoyerDocumentJob($magasin->id, $envoi->id))` ; `->handle()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. Mail::assertNothingSent()
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_relance_ne_part_pas_si_la_facture_a_ete_reglee_entre_temps`

- **Ligne** : 246
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : fabriques : `Client` ; aides : `magasinAvecProprietaire()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-10-15 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFactureEchueLe(Client::factory()->create(), '2026-09-30')` ; `app(EnvoyerDocumentAction::class)` ; `(new EnvoyerDocumentJob($magasin->id, $relance->id))` ; `->handle()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ EnvoyerDocumentJobTest::magasinAvecProprietaire() → TestCase::ouvrirUneSociete()
2. Mail::assertNothingSent()
3. $this->assertSame([StatutEnvoi::Echec, 'La facture a été réglée ou soldée par un avoir entre-temps : la relance n\'est pas partie.'], [$relance->statut, $relance->erreur])
4. $this->assertSame(1, $this->proprietaireDe($magasin)->notifications()->count())
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_envoi_ne_part_pas_si_le_magasin_a_ete_suspendu_entre_temps`

- **Ligne** : 269
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : fabriques : `Client` ; aides : `magasinAvecProprietaire()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFacture(Client::factory()->create())` ; `app(EnvoyerDocumentAction::class)` ; `->handle($this->proprietaireDe($magasin), $facture, 'client@exemple.fr', null)` ; `(new EnvoyerDocumentJob($magasin->id, $envoi->id))` ; `->handle()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ EnvoyerDocumentJobTest::magasinAvecProprietaire() → TestCase::ouvrirUneSociete()
2. Mail::assertNothingSent()
3. $this->assertSame([StatutEnvoi::Echec, 'Le magasin est suspendu : il n\'écrit plus à ses clients, l\'e-mail n\'est pas parti.'], [$envoi->statut, $envoi->erreur])
4. $this->assertSame(1, $this->proprietaireDe($magasin)->notifications()->count())
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_rappel_d_une_relance_dit_ce_qu_il_reste_a_payer_quand_elle_part`

- **Ligne** : 290
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : fabriques : `Client` ; aides : `magasin()` ; horloge : `$this->travelTo(self::aParis('2026-10-15 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFactureEchueLe(Client::factory()->create(), '2026-09-30')` ; `app(EnvoyerDocumentAction::class)` ; `(new EnvoyerDocumentJob($magasin->id, $relance->id))` ; `->handle()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. Mail::assertSent(DocumentMail::class, fn (DocumentMail $mail): bool => str_contains($mail->render(), 'il reste 70,00 € à payer'))
2. $this->assertStringContainsString('il reste 70,00 € à payer', $relance->fresh()->message)
3. $this->assertSame(StatutEnvoi::Envoye, $relance->fresh()->statut)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_facture_corrigee_par_un_avoir_entre_temps_part_quand_meme`

- **Ligne** : 312
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : fabriques : `Client` ; aides : `magasin()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFacture(Client::factory()->create())` ; `app(EnvoyerDocumentAction::class)` ; `->handle(self::auteur(), $facture, 'client@exemple.fr', null)` ; `app(EnregistrerAvoirAction::class)` ; `->handle(self::auteur(), $facture->client, [['ligne_facture_id' => $facture->lignes->first()->id, 'quantite' => 1]], 'Erreur de client')` ; `(new EnvoyerDocumentJob($magasin->id, $envoi->id))` ; `->handle()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. Mail::assertSent(DocumentMail::class, fn (DocumentMail $mail): bool => $mail->hasTo('client@exemple.fr') && $mail->attachments()[0]->as === "ticket-{$facture->numero}.pdf")
2. $this->assertSame(StatutEnvoi::Envoye, $envoi->fresh()->statut)
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_adresse_refusee_par_le_composant_d_envoi_echoue_sans_nouvelle_tentative`

- **Ligne** : 334
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : fabriques : `EnvoiDocument (for)`, `Client` ; aides : `magasinAvecProprietaire()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFacture(Client::factory()->create())` ; `(new EnvoyerDocumentJob($magasin->id, $envoi->id))` ; `->handle()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ EnvoyerDocumentJobTest::magasinAvecProprietaire() → TestCase::ouvrirUneSociete()
2. $this->assertSame(StatutEnvoi::Echec, $envoi->statut)
3. $this->assertSame('Une adresse e-mail n\'est pas valide (celle du destinataire, ou celle du magasin, à laquelle le client répond) : corrigez-la, puis renvoyez-le.', $envoi->erreur)
4. $this->assertSame(1, $this->proprietaireDe($magasin)->notifications()->count())
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_document_numerote_sans_enregistrement_signe_ne_part_pas`

- **Ligne** : 355
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : fabriques : `Client`, `EnvoiDocument (for)` ; aides : `magasinAvecProprietaire()`, `produit()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerFactureAction::class)` ; `->handle(self::auteur(), Client::factory()->create(), [['produit_id' => $this->produit()->id, 'quantite' => 1]])` ; `DB::table('factures')` ; `(new EnvoyerDocumentJob($magasin->id, $envoi->id))` ; `->handle()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ EnvoyerDocumentJobTest::magasinAvecProprietaire() → TestCase::ouvrirUneSociete()
2. Mail::assertNothingSent()
3. $this->assertSame(StatutEnvoi::Echec, $envoi->statut)
4. $this->assertSame('Le ticket TK-MABOUT-2026-000009 n\'a aucun enregistrement signé au registre fiscal : son PDF n\'est pas produit. Lancez la vérification de l\'intégrité (Ventes > Caisse sécurisée) et contactez le support. L\'e-mail n\'est pas parti.', $envoi->erreur)
5. $this->assertSame(1, $this->proprietaireDe($magasin)->notifications()->count())
6. Exceptions::assertReported(DocumentSansEnregistrementSigneException::class)
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_envoi_dont_le_document_n_existe_plus_echoue_sans_nouvelle_tentative`

- **Ligne** : 382
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : fabriques : `Client`, `EnvoiDocument (for)` ; aides : `magasinAvecProprietaire()`, `produit()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerDevisAction::class)` ; `->handle(self::auteur(), Client::factory()->create(), [['produit_id' => $this->produit()->id, 'quantite' => 1]])` ; `::dispatchSync($magasin->id, $envoi->id)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ EnvoyerDocumentJobTest::magasinAvecProprietaire() → TestCase::ouvrirUneSociete()
2. Mail::assertNothingSent()
3. $this->assertSame([StatutEnvoi::Echec, 'Ce document n\'existe pas, ou plus, dans ce magasin. L\'e-mail n\'est pas parti.'], [$envoi->statut, $envoi->erreur])
4. $this->assertSame(['Ma Boutique : Échec de l\'envoi : document supprimé', 'L\'e-mail à client@exemple.fr n\'est pas parti. Ce document n\'existe pas, ou plus, dans ce magasin. L\'e-mail n\'est pas parti.'], [$notification->data['title'], $notification->data['body']])
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_envoi_d_un_document_qui_ne_s_envoie_pas_est_refuse`

- **Ligne** : 406
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : fabriques : `Client`, `EnvoiDocument (for)` ; aides : `magasinAvecProprietaire()`, `produit()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerDevisAction::class)` ; `->handle(self::auteur(), Client::factory()->create(), [['produit_id' => $this->produit()->id, 'quantite' => 1]])` ; `DB::table('envois_documents')` ; `(new EnvoyerDocumentJob($magasin->id, $envoi->id))` ; `->handle()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ EnvoyerDocumentJobTest::magasinAvecProprietaire() → TestCase::ouvrirUneSociete()
2. $this->fail('L\'envoi d\'un document qui ne s\'envoie pas aurait dû être refusé.')
3. $this->assertSame('Un envoi porte sur un document qui ne s\'envoie pas : '.Produit::class.'.', $refus->getMessage())
4. Mail::assertNothingSent()
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_echec_passe_l_envoi_en_echec_et_previent_l_expediteur`

- **Ligne** : 433
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : fabriques : `Client (professionnel)`, `EnvoiDocument (for)` ; aides : `magasinAvecProprietaire()`, `membre()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($vendeur)`.
- **Geste** : `$this->emettreFacture(Client::factory()->professionnel()->create())` ; `->handle()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (12) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ EnvoyerDocumentJobTest::magasinAvecProprietaire() → TestCase::ouvrirUneSociete()
2. Mail::shouldReceive('to')->andThrow(self::identifiantsRefuses())
3. $this->assertSame(StatutEnvoi::Echec, $envoi->statut)
4. $this->assertSame('L\'e-mail n\'est pas parti : le serveur d\'envoi a refusé les identifiants de la plateforme, un incident de la plateforme, sans rapport avec l\'adresse du destinataire. Prévenez l\'éditeur ; une fois le service rétabli, renvoyez-le.', $envoi->erreur)
5. $this->assertSame(EnvoiDocumentEchoue::class, $notification->type)
6. $this->assertSame("Ma Boutique : Échec de l'envoi : Facture {$facture->numero}", $notification->data['title'])
7. $this->assertStringContainsString('L\'e-mail à compta@client.fr n\'est pas parti.', $notification->data['body'])
8. $this->assertStringNotContainsString('smtp-user', $notification->data['body'])
9. $this->assertSame($magasin->id, $notification->data['magasin_id'])
10. $this->assertSame($notification->data['body'], $this->proprietaireDe($magasin)->notifications()->sole()->data['body'])
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_chaque_refus_du_serveur_se_dit_par_sa_cause_sans_l_identifiant`

- **Ligne** : 465
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : préparation : DataProvider ; fabriques : `EnvoiDocument (for)`, `Client` ; aides : `magasinAvecProprietaire()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($vendeur)`.
- **Geste** : `$this->emettreFacture(Client::factory()->create())` ; `(new EnvoyerDocumentJob($magasin->id, $envoi->id))` ; `->handle()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ EnvoyerDocumentJobTest::magasinAvecProprietaire() → TestCase::ouvrirUneSociete()
2. Mail::shouldReceive('to')->andThrow($refus())
3. $job->assertNotReleased()
4. $this->assertSame(StatutEnvoi::Echec, $envoi->statut)
5. $this->assertSame($erreur, $envoi->erreur)
6. $this->assertStringContainsString($erreur, $vendeur->notifications()->sole()->data['body'])
7. $this->assertStringNotContainsString('smtp-user', (string) $envoi->erreur)
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_serveur_muet_fait_trois_tentatives_a_trente_secondes_puis_deux_minutes_d_ecart`

- **Ligne** : 507
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : fabriques : `EnvoiDocument (for)`, `Client` ; aides : `magasinAvecProprietaire()`, `membre()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-11-12 10:00:00'))` ; `$this->travelTo($suivante)` ; comptes : `$this->actingAs($vendeur)`.
- **Geste** : `$this->emettreFacture(Client::factory()->create())` ; `(new TransportException('Connection to "sandbox.smtp.mailtrap.io:2525" timed out.'))` ; `(new EnvoyerDocumentJob($magasin->id, $envoi->id))` ; `->handle()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (16) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ EnvoyerDocumentJobTest::magasinAvecProprietaire() → TestCase::ouvrirUneSociete()
2. Mail::shouldReceive('to')->andThrow(new TransportException('Connection to "sandbox.smtp.mailtrap.io:2525" timed out.'))
3. $job->assertReleased($delai)
4. $this->assertSame(StatutEnvoi::EnAttente, $envoi->statut)
5. $this->assertSame($tentative, $envoi->tentatives)
6. $this->assertSame('le serveur d\'envoi ne répond pas', $envoi->derniere_erreur)
7. $this->assertEquals($suivante, $envoi->prochaine_tentative_le)
8. $this->assertSame(0, $vendeur->notifications()->count())
9. $this->assertSame(StatutEnvoi::Echec, $envoi->statut)
10. $this->assertSame(3, $envoi->tentatives)
11. $this->assertNull($envoi->prochaine_tentative_le)
12. $this->assertStringStartsWith('L\'e-mail n\'est pas parti : le serveur d\'envoi ne répond pas', (string) $envoi->erreur)
13. $this->assertSame(1, $vendeur->notifications()->count())
14. $this->assertSame(1, $this->proprietaireDe($magasin)->notifications()->count())
15. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
16. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_avec_la_file_sync_un_serveur_muet_fait_echouer_l_envoi_aussitot_et_previent`

- **Ligne** : 550
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : fabriques : `Client` ; aides : `magasinAvecProprietaire()`, `membre()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-11-12 10:00:00'))` ; comptes : `$this->actingAs($vendeur)`.
- **Geste** : `$this->emettreFacture(Client::factory()->create())` ; `app(EnvoyerDocumentAction::class)` ; `->handle($vendeur, $facture, 'client@exemple.fr', null)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ EnvoyerDocumentJobTest::magasinAvecProprietaire() → TestCase::ouvrirUneSociete()
2. $this->assertSame(StatutEnvoi::Echec, $envoi->statut)
3. $this->assertSame(1, $envoi->tentatives)
4. $this->assertNull($envoi->prochaine_tentative_le)
5. $this->assertSame('L\'e-mail n\'est pas parti : le serveur d\'envoi ne répond pas. Plus tard, renvoyez-le ; si cela se répète, prévenez l\'éditeur.', $envoi->erreur)
6. $this->assertSame(EnvoiDocumentEchoue::class, $vendeur->notifications()->sole()->type)
7. $this->assertSame(EnvoiDocumentEchoue::class, $this->proprietaireDe($magasin)->notifications()->sole()->type)
8. $this->assertSame([0, 0], [DB::table('jobs')->count(), DB::table('failed_jobs')->count()])
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_chaque_tentative_de_l_envoi_d_un_devis_porte_le_meme_lien`

- **Ligne** : 592
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : fabriques : `Client` ; aides : `magasinAvecProprietaire()`, `produit()` ; horloge : `$this->travelTo(self::aParis('2026-11-12 10:00:00'))` ; `$this->travel(31)` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerDevisAction::class)` ; `->handle(self::auteur(), Client::factory()->create(), [['produit_id' => $this->produit()->id, 'quantite' => 1]], ['date_validite' => '2026-12-31'])` ; `app(EnvoyerDocumentAction::class)` ; `->handle(self::auteur(), $devis, 'client@exemple.fr', null)` ; `$this->artisan('queue:work', ['connection' => 'database', '--once' => true])` ; `app(TenantContext::class)` ; `$this->get(route('devis.reponse.afficher', ['jeton' => $jetons[0]]))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (13) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ EnvoyerDocumentJobTest::magasinAvecProprietaire() → TestCase::ouvrirUneSociete()
2. $this->assertSame(1, DB::table('jobs')->count())
3. $this->assertSame(StatutEnvoi::EnAttente, $envoi->fresh()->statut)
4. $this->assertSame(StatutEnvoi::Envoye, $envoi->fresh()->statut)
5. $this->assertCount(2, $transport->corps)
6. $this->assertSame(64, strlen($jetons[0]))
7. $this->assertSame($jetons[0], $jetons[1])
8. $this->assertStringNotContainsString($jetons[0], $file)
9. $this->assertSame(LienDuDevis::empreinte($jetons[0]), DB::table('liens_des_devis')->where('envoi_document_id', $envoi->id)->value('jeton_hache'))
10. ->assertOk()
11. ->assertSee("Devis {$devis->numero}")
12. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
13. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_envoi_en_echec_ne_repart_pas_quand_sa_tache_est_rejouee`

- **Ligne** : 644
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : fabriques : `EnvoiDocument (for)`, `Client` ; aides : `magasinAvecProprietaire()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFacture(Client::factory()->create())` ; `(new EnvoyerDocumentJob($magasin->id, $envoi->id))` ; `->handle()` ; `(new TransportException('Connection to "127.0.0.1:2525" timed out.'))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ EnvoyerDocumentJobTest::magasinAvecProprietaire() → TestCase::ouvrirUneSociete()
2. Mail::assertNothingSent()
3. $this->assertSame(StatutEnvoi::Echec, $envoi->statut)
4. $this->assertSame('Le serveur d\'envoi ne répond pas.', $envoi->erreur)
5. $this->assertSame(0, $this->proprietaireDe($magasin)->notifications()->count())
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_tentative_dure_plus_que_le_delai_d_envoi_et_moins_que_la_file_d_attente`

- **Ligne** : 666
- **Sort** : garder
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (5) :

~~~~~
1. $this->assertGreaterThan(config('mail.mailers.smtp.timeout'), $job->timeout)
2. $this->assertLessThan(60, $job->timeout)
3. $this->assertLessThan(config('queue.connections.database.retry_after'), $job->timeout)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_echec_d_une_relance_automatique_previent_le_proprietaire`

- **Ligne** : 679
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : fabriques : `Client`, `EnvoiDocument (for, relance)` ; aides : `magasinAvecProprietaire()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFacture(Client::factory()->create())` ; `(new EnvoyerDocumentJob($magasin->id, $envoi->id))` ; `(new MaxAttemptsExceededException(EnvoyerDocumentJob::class.' has been attempted too many times.'))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ EnvoyerDocumentJobTest::magasinAvecProprietaire() → TestCase::ouvrirUneSociete()
2. $this->assertStringContainsString('La relance n°2 à client@exemple.fr n\'est pas partie.', $notification->data['body'])
3. $this->assertSame(StatutEnvoi::Echec, $envoi->statut)
4. $this->assertSame('L\'e-mail n\'est pas parti : l\'envoi a été interrompu avant d\'aboutir, à chaque tentative. Plus tard, relancez la facture (la relance n°2 repartira) ; si cela se répète, prévenez l\'éditeur.', $envoi->erreur)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_expediteur_qui_a_quitte_le_magasin_n_est_pas_prevenu`

- **Ligne** : 698
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : fabriques : `User`, `EnvoiDocument (for)`, `Client` ; aides : `magasinAvecProprietaire()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFacture(Client::factory()->create())` ; `(new EnvoyerDocumentJob($magasin->id, $envoi->id))` ; `(new TransportException('Connexion refusée'))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ EnvoyerDocumentJobTest::magasinAvecProprietaire() → TestCase::ouvrirUneSociete()
2. $this->assertSame(0, $ancienMembre->notifications()->count())
3. $this->assertSame(1, $this->proprietaireDe($magasin)->notifications()->count())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_envoi_demande_par_un_membre_retire_ou_suspendu_entre_temps_ne_part_pas_et_le_proprietaire_est_prevenu`

- **Ligne** : 730
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : préparation : DataProvider ; fabriques : `Client` ; aides : `magasinAvecProprietaire()`, `proprietaireDe()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFacture(Client::factory()->create())` ; `app(EnvoyerDocumentAction::class)` ; `->handle($vendeur, $facture, 'client@exemple.fr', null)` ; `app(ChangerStatutCompteAction::class)` ; `app(ModifierMembreAction::class)` ; `->handle($proprietaire, $vendeur, RoleMagasin::Vendeur, array_values(array_diff($cases, [PermissionRegistry::FACTURE_ENVOYER])))` ; `->handle($proprietaire, $vendeur, RoleMagasin::Vendeur, RoleMagasin::Vendeur->permissionsParDefaut(TypeDActivite::Commerce))` ; `(new EnvoyerDocumentJob($magasin->id, $envoi->id))` ….
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ EnvoyerDocumentJobTest::magasinAvecProprietaire() → TestCase::ouvrirUneSociete()
2. Mail::assertNothingSent()
3. $this->assertSame([StatutEnvoi::Echec, EnvoyerDocumentJob::MOTIF_EXPEDITEUR_SANS_DROIT], [$envoi->statut, $envoi->erreur])
4. $this->assertSame(1, $proprietaire->notifications()->where('type', EnvoiDocumentEchoue::class)->count())
5. $this->assertSame(0, $vendeur->notifications()->where('type', EnvoiDocumentEchoue::class)->count())
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_relance_manuelle_d_un_membre_suspendu_entre_temps_ne_part_pas`

- **Ligne** : 762
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : fabriques : `Client` ; aides : `magasinAvecProprietaire()`, `vendeurDeLaPremiereHeure()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-10-15 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFactureEchueLe(Client::factory()->create(), '2026-09-30')` ; `app(EnvoyerDocumentAction::class)` ; `app(ChangerStatutCompteAction::class)` ; `(new EnvoyerDocumentJob($magasin->id, $relance->id))` ; `->handle()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ EnvoyerDocumentJobTest::magasinAvecProprietaire() → TestCase::ouvrirUneSociete()
2. Mail::assertNothingSent()
3. $this->assertSame([StatutEnvoi::Echec, EnvoyerDocumentJob::MOTIF_EXPEDITEUR_SANS_DROIT], [$relance->refresh()->statut, $relance->erreur])
4. $this->assertSame(1, $this->proprietaireDe($magasin)->notifications()->where('type', EnvoiDocumentEchoue::class)->count())
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_relance_automatique_ne_depend_d_aucun_auteur`

- **Ligne** : 784
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : fabriques : `Client`, `EnvoiDocument (for, relance)` ; aides : `magasinAvecProprietaire()`, `vendeurDeLaPremiereHeure()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-10-15 10:00:00'))` ; comptes : `$this->actingAs($vendeur)`.
- **Geste** : `$this->emettreFactureEchueLe(Client::factory()->create(), '2026-09-30')` ; `app(ChangerStatutCompteAction::class)` ; `(new EnvoyerDocumentJob($magasin->id, $envoi->id))` ; `->handle()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ EnvoyerDocumentJobTest::magasinAvecProprietaire() → TestCase::ouvrirUneSociete()
2. Mail::assertSent(DocumentMail::class, fn (DocumentMail $mail): bool => $mail->hasTo('client@exemple.fr'))
3. $this->assertSame(StatutEnvoi::Envoye, $envoi->refresh()->statut)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_echec_d_un_envoi_d_un_administrateur_le_previent_lui`

- **Ligne** : 807
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : fabriques : `Client`, `EnvoiDocument (for)` ; aides : `magasinAvecProprietaire()`, `administrateur()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFacture(Client::factory()->create())` ; `(new UnexpectedResponseException('Expected response code "250/251/252" but got code "550", with message "550 5.1.1 User unknown".', 550))` ; `(new EnvoyerDocumentJob($magasin->id, $envoi->id))` ; `->handle()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ EnvoyerDocumentJobTest::magasinAvecProprietaire() → TestCase::ouvrirUneSociete()
2. Mail::shouldReceive('to')->andThrow(new UnexpectedResponseException('Expected response code "250/251/252" but got code "550", with message "550 5.1.1 User unknown".', 550))
3. $this->assertSame(EnvoiDocumentEchoue::class, $administrateur->notifications()->sole()->type)
4. $this->assertSame(0, $this->proprietaireDe($magasin)->notifications()->count())
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_devis_qui_attend_le_depart_de_son_envoi_ne_se_supprime_pas_et_l_envoi_part`

- **Ligne** : 826
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : fabriques : `Client`, `EnvoiDocument (for)` ; aides : `magasinAvecProprietaire()`, `produit()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerDevisAction::class)` ; `->handle(self::auteur(), Client::factory()->create(), [['produit_id' => $this->produit()->id, 'quantite' => 1]])` ; `app(EmettreDevisAction::class)` ; `->handle(self::auteur(), $devis)` ; `::dispatchSync($magasin->id, $envoi->id)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ EnvoyerDocumentJobTest::magasinAvecProprietaire() → TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => $devis->delete(), LogicException::class, 'Ce devis ne peut pas être supprimé : seul un brouillon jamais envoyé se supprime, un devis numéroté reste.')
3. Mail::assertSent(DocumentMail::class, fn (DocumentMail $mail): bool => $mail->hasTo('client@exemple.fr'))
4. $this->assertSame(StatutEnvoi::Envoye, $envoi->fresh()->statut)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_devis_modifie_avant_le_depart_de_son_envoi_ne_part_pas`

- **Ligne** : 847
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : fabriques : `Client` ; aides : `magasinAvecProprietaire()`, `proprietaireDe()`, `produit()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : `$this->actingAs($this->proprietaireDe($magasin))`.
- **Geste** : `app(CreerDevisAction::class)` ; `->handle(self::auteur(), Client::factory()->create(), [['produit_id' => $produit->id, 'quantite' => 1]], ['date_validite' => '2026-10-31'])` ; `app(EnvoyerDocumentAction::class)` ; `->handle(self::auteur(), $devis, 'client@exemple.fr', null)` ; `app(ModifierDevisAction::class)` ; `->handle(self::auteur(), $devis, $devis->client, [['produit_id' => $produit->id, 'quantite' => 5]])` ; `(new EnvoyerDocumentJob($magasin->id, $envoi->id))` ; `->handle()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ EnvoyerDocumentJobTest::magasinAvecProprietaire() → TestCase::ouvrirUneSociete()
2. Mail::assertNothingSent()
3. $this->assertSame([StatutEnvoi::Echec, 'Le devis a été modifié depuis cette demande d\'envoi : l\'e-mail n\'est pas parti, envoyez sa nouvelle version à votre client si ce n\'est pas déjà fait.'], [$envoi->statut, $envoi->erreur])
4. $this->assertSame(1, $this->proprietaireDe($magasin)->notifications()->count())
5. $this->assertSame([StatutDevis::Brouillon, '600.00'], [$devis->statut, $devis->total_ttc])
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_devis_modifie_puis_renvoye_ne_part_qu_avec_son_dernier_envoi`

- **Ligne** : 874
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : fabriques : `Client` ; aides : `magasinAvecProprietaire()`, `produit()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-09 10:20:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerDevisAction::class)` ; `->handle(self::auteur(), Client::factory()->create(), [['produit_id' => $produit->id, 'quantite' => 1]], ['date_validite' => '2026-10-31'])` ; `app(EnvoyerDocumentAction::class)` ; `->handle(self::auteur(), $devis, 'client@exemple.fr', 'Voici le devis pour un article.')` ; `app(ModifierDevisAction::class)` ; `->handle(self::auteur(), $devis, $devis->client, [['produit_id' => $produit->id, 'quantite' => 5]])` ; `->handle(self::auteur(), $modifie, 'client@exemple.fr', 'Voici le devis pour cinq articles.')` ; `(new EnvoyerDocumentJob($magasin->id, $premier->id))` ….
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ EnvoyerDocumentJobTest::magasinAvecProprietaire() → TestCase::ouvrirUneSociete()
2. $this->assertSame([$second->id], Mail::sent(DocumentMail::class)->map(fn (DocumentMail $mail): int => $mail->envoi->id)->all())
3. $this->assertSame([StatutEnvoi::Echec, 'Le devis a été modifié depuis cette demande d\'envoi : l\'e-mail n\'est pas parti, envoyez sa nouvelle version à votre client si ce n\'est pas déjà fait.'], [$premier->fresh()->statut, $premier->fresh()->erreur],)
4. $this->assertSame(StatutEnvoi::Envoye, $second->fresh()->statut)
5. $this->assertStringContainsString("Votre devis {$modifie->numero} d'un montant de 600,00 € TTC vous attend en ligne", (new DocumentMail($second->fresh(), '%PDF', 'devis.pdf'))->render())
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_job_envoie_dans_le_magasin_de_l_envoi_quel_que_soit_le_contexte`

- **Ligne** : 899
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : fabriques : `EnvoiDocument (for)`, `Client` ; aides : `magasin()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFacture(Client::factory()->create())` ; `(new EnvoyerDocumentJob($magasinB->id, $envoiDeB->id))` ; `->handle()` ; `app(TenantContext::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. Mail::assertSent(DocumentMail::class, fn (DocumentMail $mail): bool => $mail->hasFrom(config('mail.from.address'), 'Boutique B'))
2. $this->assertSame($magasinB->id, app(TenantContext::class)->id())
3. $this->assertSame(StatutEnvoi::Envoye, $envoiDeB->fresh()->statut)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_job_qui_designe_l_envoi_d_un_autre_magasin_ne_l_envoie_pas`

- **Ligne** : 913
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : fabriques : `EnvoiDocument (for)`, `Client` ; aides : `magasin()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFacture(Client::factory()->create())` ; `(new EnvoyerDocumentJob($magasinA->id, $envoiDeB->id))` ; `->handle()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertThrows(fn () => (new EnvoyerDocumentJob($magasinA->id, $envoiDeB->id))->handle(), ModelNotFoundException::class)
2. Mail::assertNothingSent()
3. $this->assertSame(StatutEnvoi::EnAttente, $envoiDeB->fresh()->statut)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
