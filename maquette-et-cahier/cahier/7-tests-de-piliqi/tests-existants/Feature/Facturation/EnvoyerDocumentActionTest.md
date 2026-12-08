# `tests/Feature/Facturation/EnvoyerDocumentActionTest.php`

- **Sort du fichier** : adapter
- **Module** : 7 (24)
- **Objet** : Devis, envois, relances, preuves d'opération et ventes hors de France.
- **Tests** : 24 ; **assertions** (développées dans les aides) : 120 ; sorts : adapter 24

## `test_envoyer_une_facture_emise_la_passe_envoyee_et_programme_l_envoi`

- **Ligne** : 48
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : fabriques : `Client (professionnel)` ; aides : `magasin()`, `responsable()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFacture(Client::factory()->professionnel()->create())` ; `app(EnvoyerDocumentAction::class)` ; `->handle($expediteur, $facture, ' compta@client.fr ', 'Merci de votre confiance.')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertSame(StatutFacture::Envoyee, $facture->fresh()->statut)
2. $this->assertSame(['compta@client.fr', "Facture {$facture->numero} — Ma Boutique", 'Merci de votre confiance.', NatureEnvoi::Envoi, null, StatutEnvoi::EnAttente, $expediteur->id, $magasin->id], [$envoi->destinataire, $envoi->objet, $envoi->message, $envoi->nature, $envoi->niveau_relance, $envoi->fresh()->statut, $envoi->envoye_par, $envoi->magasin_id],)
3. $this->assertTrue($envoi->document->is($facture))
4. Queue::assertPushed(EnvoyerDocumentJob::class, fn (EnvoyerDocumentJob $job): bool => $job->magasinId === $magasin->id && $job->envoiId === $envoi->id)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_e_mail_ne_part_qu_apres_la_validation_de_la_transaction`

- **Ligne** : 70
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : fabriques : `Client` ; aides : `magasin()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFacture(Client::factory()->create())` ; `DB::transaction(function () use ($facture) { $envoi = app(EnvoyerDocumentAction::class)->handle(self::auteur(), $facture, 'client@exemple.fr', null);…` ; `app(EnvoyerDocumentAction::class)` ; `->handle(self::auteur(), $facture, 'client@exemple.fr', null)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. Mail::assertNothingSent()
2. Mail::assertSent(DocumentMail::class, 1)
3. $this->assertSame(StatutEnvoi::Envoye, $envoi->fresh()->statut)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_facture_partiellement_payee_garde_son_statut_en_partant`

- **Ligne** : 87
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : fabriques : `Client` ; aides : `magasin()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFacture(Client::factory()->create())` ; `app(EnvoyerDocumentAction::class)` ; `->handle(self::auteur(), $facture, 'client@exemple.fr', null)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->assertSame(StatutFacture::PartiellementPayee, $facture->fresh()->statut)
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_facture_brouillon_ne_part_pas`

- **Ligne** : 99
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : fabriques : `Client` ; aides : `magasin()`, `produit()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerFactureAction::class)` ; `->handle(self::auteur(), Client::factory()->create(), [['produit_id' => $this->produit()->id, 'quantite' => 1]])` ; `app(EnvoyerDocumentAction::class)` ; `->handle(self::auteur(), $facture, 'client@exemple.fr', null)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertThrows(fn () => app(EnvoyerDocumentAction::class)->handle(self::auteur(), $facture, 'client@exemple.fr', null), LogicException::class, 'Impossible d\'envoyer ce document au statut « Brouillon ».',)
2. $this->assertSame(0, EnvoiDocument::query()->count())
3. Queue::assertNotPushed(EnvoyerDocumentJob::class)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_facture_corrigee_par_un_avoir_total_part_toujours`

- **Ligne** : 120
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : fabriques : `Client` ; aides : `magasin()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFacture(Client::factory()->create())` ; `app(EnregistrerAvoirAction::class)` ; `->handle(self::auteur(), $facture->client, [['ligne_facture_id' => $facture->lignes->first()->id, 'quantite' => 1]], 'Erreur de client')` ; `app(EnvoyerDocumentAction::class)` ; `->handle(self::auteur(), $facture->fresh(), 'client@exemple.fr', null)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertTrue($envoi->document->is($facture))
2. $this->assertSame(StatutFacture::Payee, $facture->fresh()->statut)
3. Queue::assertPushed(EnvoyerDocumentJob::class, 1)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_avoir_emis_part_sans_changer_de_statut`

- **Ligne** : 134
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : aides : `magasin()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreAvoir()` ; `app(EnvoyerDocumentAction::class)` ; `->handle(self::auteur(), $avoir, 'client@exemple.fr', null)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertSame(StatutAvoir::Emise, $avoir->fresh()->statut)
2. $this->assertSame("Avoir {$avoir->numero} — Ma Boutique", $envoi->objet)
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_avoir_brouillon_ne_part_pas`

- **Ligne** : 146
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : fabriques : `Client` ; aides : `magasin()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFacture(Client::factory()->create())` ; `app(CreerAvoirAction::class)` ; `->handle(self::auteur(), $facture->client, [['ligne_facture_id' => $facture->lignes->first()->id, 'quantite' => 1]])` ; `app(EnvoyerDocumentAction::class)` ; `->handle(self::auteur(), $avoir, 'client@exemple.fr', null)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertThrows(fn () => app(EnvoyerDocumentAction::class)->handle(self::auteur(), $avoir, 'client@exemple.fr', null), LogicException::class, 'Impossible d\'envoyer ce document au statut « Brouillon ».',)
2. $this->assertSame(0, EnvoiDocument::query()->count())
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_document_numerote_sans_enregistrement_signe_ne_part_pas`

- **Ligne** : 169
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : fabriques : `Client` ; aides : `magasin()`, `produit()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerFactureAction::class)` ; `->handle(self::auteur(), Client::factory()->create(), [['produit_id' => $this->produit()->id, 'quantite' => 1]])` ; `DB::table('factures')` ; `app(EnvoyerDocumentAction::class)` ; `->handle(self::auteur(), $brouillon->fresh(), 'client@exemple.fr', null)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertThrows(fn () => app(EnvoyerDocumentAction::class)->handle(self::auteur(), $brouillon->fresh(), 'client@exemple.fr', null), DocumentSansEnregistrementSigneException::class, 'Le ticket TK-ENVOI-2026-000009 n\'a aucun enregistrement signé au registre fiscal : son PDF n\'est pas produit.',)
2. $this->assertSame(0, EnvoiDocument::query()->count())
3. $this->assertSame(StatutFacture::Emise, $brouillon->fresh()->statut)
4. Queue::assertNotPushed(EnvoyerDocumentJob::class)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_devis_brouillon_recoit_son_numero_en_partant`

- **Ligne** : 187
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : fabriques : `Client` ; aides : `magasin()`, `produit()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerDevisAction::class)` ; `->handle(self::auteur(), Client::factory()->create(), [['produit_id' => $this->produit()->id, 'quantite' => 1]])` ; `app(EnvoyerDocumentAction::class)` ; `->handle(self::auteur(), $devis, 'client@exemple.fr', null)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertSame(StatutDevis::Envoye, $devis->statut)
2. $this->assertNotNull($devis->numero)
3. $this->assertNotNull($devis->date_emission)
4. $this->assertSame("Devis {$devis->numero} — Ma Boutique", $envoi->objet)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_devis_deja_accepte_se_renvoie_sans_changer_de_statut`

- **Ligne** : 202
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : fabriques : `Client` ; aides : `magasin()`, `produit()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerDevisAction::class)` ; `->handle(self::auteur(), Client::factory()->create(), [['produit_id' => $this->produit()->id, 'quantite' => 1]])` ; `app(EnvoyerDocumentAction::class)` ; `->handle(self::auteur(), $devis, 'client@exemple.fr', null)` ; `app(AccepterDevisAction::class)` ; `->handle(self::auteur(), $devis)` ; `->handle(self::auteur(), $devis, 'client@exemple.fr', 'Le voici à nouveau.')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertSame(StatutDevis::Accepte, $devis->fresh()->statut)
2. $this->assertSame(2, $devis->envois()->count())
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_adresse_e_mail_invalide_est_refusee`

- **Ligne** : 216
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : fabriques : `Client` ; aides : `magasin()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFacture(Client::factory()->create())` ; `app(EnvoyerDocumentAction::class)` ; `->handle(self::auteur(), $facture, 'pas-une-adresse', null)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertThrows(fn () => app(EnvoyerDocumentAction::class)->handle(self::auteur(), $facture, 'pas-une-adresse', null), InvalidArgumentException::class, 'L\'adresse e-mail « pas-une-adresse » n\'est pas valide.',)
2. $this->assertSame(StatutFacture::Emise, $facture->fresh()->statut)
3. $this->assertSame(0, EnvoiDocument::query()->count())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_adresse_que_le_serveur_d_envoi_refuserait_est_refusee`

- **Ligne** : 237
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : fabriques : `Client` ; aides : `magasin()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFacture(Client::factory()->create())` ; `app(EnvoyerDocumentAction::class)` ; `->handle(self::auteur(), $facture, $adresse, null)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertThrows(fn () => app(EnvoyerDocumentAction::class)->handle(self::auteur(), $facture, $adresse, null), InvalidArgumentException::class, "L'adresse e-mail « {$adresse} » n'est pas valide.",)
2. $this->assertSame(0, EnvoiDocument::query()->count())
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_document_d_un_autre_magasin_est_introuvable`

- **Ligne** : 254
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : fabriques : `Client` ; aides : `magasin()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFacture(Client::factory()->create())` ; `app(EnvoyerDocumentAction::class)` ; `->handle(self::auteur(), $factureDuMagasinA, 'client@exemple.fr', null)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertThrows(fn () => app(EnvoyerDocumentAction::class)->handle(self::auteur(), $factureDuMagasinA, 'client@exemple.fr', null), LogicException::class, EnvoyerDocumentAction::REFUS_INTROUVABLE,)
2. $this->assertSame(0, EnvoiDocument::query()->withoutGlobalScopes()->count())
3. $this->assertSame(StatutFacture::Emise, Facture::query()->withoutGlobalScopes()->findOrFail($factureDuMagasinA->id)->statut)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_relancer_une_facture_echue_rappelle_son_montant_son_echeance_et_son_reste`

- **Ligne** : 271
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : fabriques : `Client (professionnel)` ; aides : `magasin()` ; horloge : `$this->travelTo(self::aParis('2026-10-15 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFactureEchueLe(Client::factory()->professionnel()->create(), '2026-09-30')` ; `app(EnvoyerDocumentAction::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertSame([NatureEnvoi::Relance, 1, "Relance n°1 : Facture {$facture->numero} — Ma Boutique"], [$relance->nature, $relance->niveau_relance, $relance->objet],)
2. $this->assertStringContainsString("la facture {$facture->numero} d'un montant de 120,00 € TTC, arrivée à échéance le 30/09/2026, n'est pas entièrement réglée : il reste 70,00 € à payer.", $relance->message)
3. $this->assertStringContainsString("Si vous l'avez réglée entre-temps", $relance->message)
4. $this->assertSame(StatutFacture::EnRetard, $facture->fresh()->statut)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_relance_d_un_ticket_de_caisse_parle_du_ticket`

- **Ligne** : 295
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : fabriques : `Client` ; aides : `magasin()` ; horloge : `$this->travelTo(self::aParis('2026-10-15 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFactureEchueLe(Client::factory()->create(), '2026-09-30')` ; `app(EnvoyerDocumentAction::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertSame("Relance n°1 : Ticket de caisse {$facture->numero} — Ma Boutique", $relance->objet)
2. $this->assertStringContainsString("le ticket de caisse {$facture->numero} d'un montant de 120,00 € TTC, arrivé à échéance le 30/09/2026, n'est pas entièrement réglé : il reste 120,00 € à payer.", $relance->message)
3. $this->assertStringContainsString("Si vous l'avez réglé entre-temps", $relance->message)
4. $this->assertStringNotContainsString('facture', $relance->message)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_relance_manuelle_suit_la_derniere`

- **Ligne** : 310
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : fabriques : `Client` ; aides : `magasin()` ; horloge : `$this->travelTo(self::aParis('2026-10-15 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-16 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFactureEchueLe(Client::factory()->create(), '2026-09-30')` ; `app(EnvoyerDocumentAction::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertSame(2, $relance->niveau_relance)
2. $this->assertSame([1, 2], $facture->envois()->orderBy('niveau_relance')->pluck('niveau_relance')->all())
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_facture_ne_se_relance_qu_une_fois_par_jour`

- **Ligne** : 329
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : fabriques : `Client` ; aides : `magasin()` ; horloge : `$this->travelTo(self::aParis('2026-10-15 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-15 23:59:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFactureEchueLe(Client::factory()->create(), '2026-09-30')` ; `app(EnvoyerDocumentAction::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertThrows(fn () => app(EnvoyerDocumentAction::class)->relancer(self::auteur(), $facture, 'client@exemple.fr'), LogicException::class, "La facture {$facture->numero} a déjà été relancée aujourd'hui : la relance suivante pourra partir demain.",)
2. $this->assertSame(1, $facture->envois()->count())
3. Queue::assertPushed(EnvoyerDocumentJob::class, 1)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_relance_en_echec_repart_a_son_niveau_vers_l_adresse_corrigee`

- **Ligne** : 353
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : fabriques : `Client` ; aides : `magasin()`, `responsable()` ; horloge : `$this->travelTo(self::aParis('2026-10-15 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-15 16:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFactureEchueLe(Client::factory()->create(), '2026-09-30')` ; `(new UnexpectedResponseException('Expected response code "250/251/252" but got code "550", with message "550 5.1.1 Mailbox unavailable".', 550))` ; `app(EnvoyerDocumentAction::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (10) :

~~~~~
1. Mail::shouldReceive('to')->andThrow(new UnexpectedResponseException('Expected response code "250/251/252" but got code "550", with message "550 5.1.1 Mailbox unavailable".', 550))
2. $this->assertSame(StatutEnvoi::Echec, $enEchec->statut)
3. $this->assertSame(0, $facture->fresh()->niveauDeRelanceAtteint())
4. $this->assertTrue($relance->is($enEchec))
5. $this->assertSame([1, 'client@exemple.fr', StatutEnvoi::Envoye, null, $expediteur->id, self::aParis('2026-10-15 16:00:00')->getTimestamp()], [$relance->niveau_relance, $relance->destinataire, $relance->statut, $relance->erreur, $relance->envoye_par, $relance->created_at->getTimestamp()],)
6. $this->assertSame(1, $facture->envois()->count())
7. Mail::assertSent(DocumentMail::class, fn (DocumentMail $mail): bool => $mail->hasTo('client@exemple.fr') && $mail->hasSubject("Relance n°1 : Ticket de caisse {$facture->numero} — {$facture->magasin->nom}"))
8. $this->assertSame(1, $facture->fresh()->niveauDeRelanceAtteint())
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_facture_d_un_client_archive_s_envoie_et_se_relance`

- **Ligne** : 388
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : fabriques : `Client (professionnel)` ; aides : `magasin()` ; horloge : `$this->travelTo(self::aParis('2026-10-15 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFactureEchueLe($client, '2026-09-30')` ; `app(EnvoyerDocumentAction::class)` ; `->handle(self::auteur(), $facture->fresh(), 'client@exemple.fr', null)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertSame("Facture {$facture->numero} — Ma Boutique", $envoi->objet)
2. $this->assertSame("Relance n°1 : Facture {$facture->numero} — Ma Boutique", $relance->objet)
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_membre_envoie_au_plus_60_e_mails_par_heure`

- **Ligne** : 409
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : fabriques : `Client` ; aides : `responsable()`, `magasin()` ; horloge : `$this->travelTo(self::aParis('2026-10-15 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-15 11:00:01'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFacture(Client::factory()->create())` ; `app(EnvoyerDocumentAction::class)` ; `->handle($membre, $facture, "client{$numero}@exemple.fr", null)` ; `->handle($membre, $facture, 'client@exemple.fr', null)` ; `->handle(self::auteur(), $facture, 'client@exemple.fr', null)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertThrows(fn () => app(EnvoyerDocumentAction::class)->handle($membre, $facture, 'client@exemple.fr', null), LogicException::class, 'Trop d\'e-mails envoyés en une heure : réessayez dans 60 minute(s).',)
2. $this->assertSame(60, $facture->envois()->count())
3. $this->assertSame(62, $facture->envois()->count())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_magasin_envoie_au_plus_200_e_mails_par_heure`

- **Ligne** : 439
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : fabriques : `Client` ; aides : `magasin()`, `responsable()` ; horloge : `$this->travelTo(self::aParis('2026-10-15 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFacture(Client::factory()->create())` ; `app(EnvoyerDocumentAction::class)` ; `->handle($membres[$numero % 4], $facture, 'client@exemple.fr', null)` ; `->handle($membres[4], $facture, 'client@exemple.fr', null)` ; `->handle($this->responsable($autreMagasin), $factureDUnAutreMagasin, 'client@exemple.fr', null)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertThrows(fn () => app(EnvoyerDocumentAction::class)->handle($membres[4], $facture, 'client@exemple.fr', null), LogicException::class, 'Trop d\'e-mails envoyés en une heure',)
2. $this->assertSame(1, $factureDUnAutreMagasin->envois()->count())
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_facture_pas_encore_echue_ne_se_relance_pas`

- **Ligne** : 463
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : fabriques : `Client` ; aides : `magasin()` ; horloge : `$this->travelTo(self::aParis('2026-10-15 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFactureEchueLe(Client::factory()->create(), '2026-10-15')` ; `app(EnvoyerDocumentAction::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertThrows(fn () => app(EnvoyerDocumentAction::class)->relancer(self::auteur(), $facture, 'client@exemple.fr'), LogicException::class, "La facture {$facture->numero} n'est pas une facture échue et impayée : elle ne se relance pas.",)
2. $this->assertSame(0, EnvoiDocument::query()->count())
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_ticket_du_client_comptoir_ne_se_relance_pas`

- **Ligne** : 484
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : aides : `ouvrirUneSociete()`, `responsableDeTest()`, `produit()` ; horloge : `$this->travelTo(self::aParis('2026-10-01 10:00:00'))` ; `$this->travelTo(self::aParis('2026-11-02 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(EmettreFactureAction::class)` ; `->handle($responsable, app(CreerFactureAction::class)->handle($responsable, Client::query()->where('est_comptoir', true)->sole(), [ ['produit_id' => …` ; `app(CreerFactureAction::class)` ; `->handle($responsable, Client::query()->where('est_comptoir', true)->sole(), [ ['produit_id' => $this->produit()->id, 'quantite' => 1], ])` ; `app(EnvoyerDocumentAction::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertTrue($ticket->estEchueEtImpayee())
3. $this->assertThrows(fn () => app(EnvoyerDocumentAction::class)->relancer($responsable, $ticket, 'client@exemple.fr'), LogicException::class, 'Un ticket du client comptoir ne se relance pas : le client comptoir est anonyme.',)
4. $this->assertSame(0, EnvoiDocument::query()->count())
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_facture_echue_mais_payee_ne_se_relance_pas`

- **Ligne** : 505
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : fabriques : `Client` ; aides : `magasin()` ; horloge : `$this->travelTo(self::aParis('2026-10-15 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFactureEchueLe(Client::factory()->create(), '2026-09-30')` ; `app(EnvoyerDocumentAction::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertThrows(fn () => app(EnvoyerDocumentAction::class)->relancer(self::auteur(), $facture, 'client@exemple.fr'), LogicException::class,)
2. $this->assertSame(0, EnvoiDocument::query()->count())
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
