# `tests/Feature/Filament/EnvoieLesDocumentsTest.php`

- **Sort du fichier** : adapter
- **Module** : 7 (19)
- **Objet** : Écrans des devis, des envois et des relances.
- **Tests** : 19 ; **assertions** (développées dans les aides) : 133 ; sorts : adapter 19

## `test_la_modale_propose_l_adresse_du_client_et_envoie_a_l_adresse_choisie`

- **Ligne** : 51
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : fabriques : `Client (professionnel)` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `$this->emettreFacture(Client::factory()->professionnel()->create(['email' => 'compta@client.fr']))` ; `Livewire::test(ListFactures::class)` ; `->mountTableAction('envoyer_par_email', $facture)`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ EnvoieLesDocumentsTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertTableActionDataSet(['destinataire' => 'compta@client.fr'])
3. ->assertHasNoTableActionErrors()
4. ->assertNotified('Envoi à direction@client.fr demandé : il part dans quelques secondes ; son résultat s\'affiche dans « Envois »')
5. Mail::assertSent(DocumentMail::class, fn (DocumentMail $mail): bool => $mail->hasTo('direction@client.fr'))
6. $this->assertSame(StatutFacture::Envoyee, $facture->fresh()->statut)
7. $this->assertSame('Merci de votre confiance.', $facture->envois()->sole()->message)
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_modale_refuse_une_adresse_invalide`

- **Ligne** : 70
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : fabriques : `Client` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `$this->emettreFacture(Client::factory()->create())` ; `Livewire::test(ListFactures::class)` ; `->callTableAction('envoyer_par_email', $facture, data: ['destinataire' => 'pas-une-adresse'])`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ EnvoieLesDocumentsTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertHasTableActionErrors(['destinataire' => 'Cette adresse e-mail n\'est pas valide.'])
3. $this->assertSame(0, EnvoiDocument::query()->count())
4. Mail::assertNothingSent()
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_modale_refuse_une_adresse_que_le_serveur_d_envoi_refuserait`

- **Ligne** : 88
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : fabriques : `Client` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `$this->emettreFacture(Client::factory()->create())` ; `Livewire::test(ListFactures::class)` ; `->callTableAction('envoyer_par_email', $facture, data: ['destinataire' => 'jean(bureau)@client.fr'])`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ EnvoieLesDocumentsTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertHasTableActionErrors(['destinataire' => 'Cette adresse e-mail n\'est pas valide.'])
3. $this->assertSame(StatutFacture::Emise, $facture->fresh()->statut)
4. Mail::assertNothingSent()
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_facture_d_un_client_archive_se_relance_depuis_sa_fiche`

- **Ligne** : 106
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : fabriques : `Client` ; horloge : `$this->travelTo(self::aParis('2026-10-15 10:00:00'))` ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `$this->emettreFactureEchueLe($client, '2026-10-01')` ; `Livewire::test(ViewFacture::class, ['record' => $facture->getRouteKey()])` ; `->mountAction('relancer')` ; `->callMountedAction()`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ EnvoieLesDocumentsTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertActionDataSet(['destinataire' => 'archive@exemple.fr'])
3. ->assertHasNoActionErrors()
4. Mail::assertSent(DocumentMail::class, fn (DocumentMail $mail): bool => $mail->hasTo('archive@exemple.fr'))
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_facture_brouillon_n_a_ni_envoi_ni_pdf`

- **Ligne** : 124
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : fabriques : `Client` ; aides : `responsableDeTest()`, `produit()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `app(CreerFactureAction::class)` ; `->handle($this->responsableDeTest($magasin), Client::factory()->create(), [['produit_id' => $this->produit()->id, 'quantite' => 1]])` ; `Livewire::test(ListFactures::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ EnvoieLesDocumentsTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertTableActionHidden('envoyer_par_email', $brouillon)
3. ->assertTableActionHidden('telecharger_pdf', $brouillon)
4. ->assertTableActionHidden('relancer', $brouillon)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_fiche_de_la_facture_envoie_et_montre_ses_envois`

- **Ligne** : 138
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : fabriques : `Client` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `$this->emettreFacture(Client::factory()->create(['email' => 'client@exemple.fr']))` ; `Livewire::test(ViewFacture::class, ['record' => $facture->getRouteKey()])` ; `->callAction('envoyer_par_email', data: ['destinataire' => 'client@exemple.fr'])`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ EnvoieLesDocumentsTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertDontSee('Envois')
3. ->assertDontSee('Envoyée')
4. ->assertDontSee('client@exemple.fr')
5. ->assertHasNoActionErrors()
6. ->assertSee('Envoyée')
7. ->assertSee('client@exemple.fr')
8. ->assertSeeInOrder(['Envois', 'client@exemple.fr', 'Envoi', 'Envoyé'])
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_fiche_montre_l_echec_d_un_envoi`

- **Ligne** : 159
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : fabriques : `Client`, `EnvoiDocument (for, enEchec)` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `$this->emettreFacture(Client::factory()->create())` ; `Livewire::test(ViewFacture::class, ['record' => $facture->getRouteKey()])`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ EnvoieLesDocumentsTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertSeeInOrder(['Envois', 'ancien@client.fr', 'Échec', 'Le serveur d&#039;envoi des e-mails n&#039;a pas accepté le message.'], escape: false)
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_fiche_se_relit_seule_tant_qu_un_envoi_attend`

- **Ligne** : 175
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : fabriques : `Client`, `EnvoiDocument (for)` ; aides : `produit()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `$this->emettreFacture(Client::factory()->create())` ; `app(CreerDevisAction::class)` ; `->handle(self::auteur(), Client::factory()->create(), [['produit_id' => $this->produit()->id, 'quantite' => 1]])` ; `app(EmettreAvoirAction::class)` ; `->handle(self::auteur(), app(CreerAvoirAction::class)->handle(self::auteur(), $facture->client, [['ligne_facture_id' => $facture->lignes->first()->id…` ; `app(CreerAvoirAction::class)` ; `->handle(self::auteur(), $facture->client, [['ligne_facture_id' => $facture->lignes->first()->id, 'quantite' => 1]])` ; `Livewire::test(ViewDevis::class, ['record' => $devis->getRouteKey()])` ….
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ EnvoieLesDocumentsTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertSeeHtml('wire:poll.5s')
3. ->assertSeeHtml('wire:poll.5s')
4. ->assertSeeHtml('wire:poll.5s')
5. ->assertSeeInOrder(['Envois', 'client@exemple.fr', 'En attente'])
6. ->assertDontSeeHtml('wire:poll')
7. ->assertSeeHtmlInOrder(['Envois', 'client@exemple.fr', 'Envoyé'])
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_fiche_dit_la_cause_d_une_tentative_ratee_et_l_heure_de_la_suivante`

- **Ligne** : 201
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : fabriques : `Client`, `EnvoiDocument (for)` ; horloge : `$this->travelTo(self::aParis('2026-11-12 10:00:00'))` ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `$this->emettreFacture(Client::factory()->create())` ; `Livewire::test(ViewFacture::class, ['record' => $facture->getRouteKey()])`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ EnvoieLesDocumentsTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertSeeInOrder(['En attente', 'Le serveur d&#039;envoi ne répond pas, nouvelle tentative vers 10:02.'], escape: false)
3. ->assertDontSee(EnvoiDocument::MESSAGE_ATTENTE_PROLONGEE)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_envoi_qui_attend_depuis_plus_de_deux_minutes_le_dit_sur_la_fiche`

- **Ligne** : 219
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : fabriques : `Client`, `EnvoiDocument (for)` ; horloge : `$this->travelTo(self::aParis('2026-11-12 10:00:00'))` ; `$this->travelTo(self::aParis('2026-11-12 10:01:59'))` ; `$this->travelTo(self::aParis('2026-11-12 10:02:01'))` ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `$this->emettreFacture(Client::factory()->create())` ; `Livewire::test(ViewFacture::class, ['record' => $facture->getRouteKey()])`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ EnvoieLesDocumentsTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertDontSeeHtml($avis)
3. ->assertSeeHtml($avis)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_relancer_une_facture_echue_depuis_sa_fiche`

- **Ligne** : 233
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : fabriques : `Client` ; horloge : `$this->travelTo(self::aParis('2026-10-15 10:00:00'))` ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `$this->emettreFactureEchueLe(Client::factory()->create(['email' => 'client@exemple.fr']), '2026-10-01')` ; `Livewire::test(ViewFacture::class, ['record' => $facture->getRouteKey()])` ; `->mountAction('relancer')` ; `->callMountedAction()` ; `Livewire::test(ListFactures::class)` ; `->mountTableAction('relancer', $facture)`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ EnvoieLesDocumentsTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertActionDataSet(['destinataire' => 'client@exemple.fr'])
3. ->assertSee("Relance n°1 : Ticket de caisse {$facture->numero}")
4. ->assertHasNoActionErrors()
5. $this->assertSame([NatureEnvoi::Relance, 1], [$relance->nature, $relance->niveau_relance])
6. ->assertSeeInOrder(['Envois', 'client@exemple.fr', 'Relance', 'n°1'])
7. ->assertSee("Relance n°2 : Ticket de caisse {$facture->numero}")
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_ticket_du_client_comptoir_ne_propose_pas_de_relancer`

- **Ligne** : 264
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : fabriques : `Client` ; horloge : `$this->travelTo(self::aParis('2026-10-01 10:00:00'))` ; `$this->travelTo(self::aParis('2026-11-02 10:00:00'))` ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `$this->emettreFacture(Client::query()->where('est_comptoir', true)->sole())` ; `$this->emettreFacture(Client::factory()->create(['nom' => 'Lucie Martin', 'email' => 'lucie@exemple.fr']))` ; `Livewire::test(ListFactures::class)` ; `Livewire::test(ViewFacture::class, ['record' => $duComptoir->getRouteKey()])` ; `Livewire::test(ViewFacture::class, ['record' => $duClientNomme->getRouteKey()])`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ EnvoieLesDocumentsTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. $this->assertTrue($duComptoir->fresh()?->estEchueEtImpayee())
3. ->assertTableActionHidden('relancer', $duComptoir)
4. ->assertTableActionVisible('envoyer_par_email', $duComptoir)
5. ->assertTableActionVisible('relancer', $duClientNomme)
6. ->assertActionHidden('relancer')
7. ->assertActionVisible('envoyer_par_email')
8. ->assertActionVisible('relancer')
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_facture_pas_encore_echue_ne_se_relance_pas`

- **Ligne** : 284
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : fabriques : `Client` ; horloge : `$this->travelTo(self::aParis('2026-10-15 10:00:00'))` ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `$this->emettreFacture(Client::factory()->create(['delai_paiement_jours' => 16]))` ; `Livewire::test(ListFactures::class)` ; `Livewire::test(ViewFacture::class, ['record' => $facture->getRouteKey()])`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ EnvoieLesDocumentsTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertTableActionHidden('relancer', $facture)
3. ->assertActionHidden('relancer')
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_envoyer_un_devis_brouillon_depuis_sa_fiche`

- **Ligne** : 298
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : fabriques : `Client` ; aides : `produit()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `app(CreerDevisAction::class)` ; `->handle(self::auteur(), Client::factory()->create(['email' => 'client@exemple.fr']), [['produit_id' => $this->produit()->id, 'quantite' => 1]])` ; `Livewire::test(ViewDevis::class, ['record' => $devis->getRouteKey()])` ; `->mountAction('envoyer_par_email')` ; `->callMountedAction()` ; `Livewire::test(ListDevis::class)` ; `->callTableAction('telecharger_pdf', $devis)`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (11) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ EnvoieLesDocumentsTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertActionHidden('telecharger_pdf')
3. ->assertSee('Ce devis reçoit son numéro en partant')
4. ->assertActionDataSet(['destinataire' => 'client@exemple.fr'])
5. ->assertHasNoActionErrors()
6. $this->assertSame(StatutDevis::Envoye, $devis->statut)
7. Mail::assertSent(DocumentMail::class, fn (DocumentMail $mail): bool => $mail->hasTo('client@exemple.fr'))
8. ->assertTableActionVisible('telecharger_pdf', $devis)
9. ->assertFileDownloaded("devis-{$devis->numero}.pdf", contentType: 'application/pdf')
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_devis_sans_lignes_ne_part_pas_et_le_magasin_le_sait`

- **Ligne** : 321
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : fabriques : `Client` ; aides : `produit()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `app(CreerDevisAction::class)` ; `->handle(self::auteur(), Client::factory()->create(), [['produit_id' => $this->produit()->id, 'quantite' => 1]])` ; `Livewire::test(ListDevis::class)` ; `->callTableAction('envoyer_par_email', $devis, data: ['destinataire' => 'client@exemple.fr'])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ EnvoieLesDocumentsTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertNotified('Impossible d\'envoyer un devis sans lignes.')
3. $this->assertSame(StatutDevis::Brouillon, $devis->fresh()->statut)
4. Mail::assertNothingSent()
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_envoyer_un_avoir_depuis_la_liste_et_depuis_sa_fiche`

- **Ligne** : 336
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : fabriques : `Client` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `$this->emettreFacture(Client::factory()->create(['email' => 'client@exemple.fr']))` ; `app(EmettreAvoirAction::class)` ; `->handle(self::auteur(), app(CreerAvoirAction::class)->handle(self::auteur(), $facture->client, [['ligne_facture_id' => $facture->lignes->first()->id…` ; `app(CreerAvoirAction::class)` ; `->handle(self::auteur(), $facture->client, [['ligne_facture_id' => $facture->lignes->first()->id, 'quantite' => 1]])` ; `Livewire::test(ListAvoirs::class)` ; `->callTableAction('envoyer_par_email', $avoir, data: ['destinataire' => 'client@exemple.fr'])` ; `Livewire::test(ViewAvoir::class, ['record' => $avoir->getRouteKey()])` ….
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ EnvoieLesDocumentsTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertHasNoTableActionErrors()
3. ->assertHasNoActionErrors()
4. ->assertActionVisible('telecharger_pdf')
5. Mail::assertSent(DocumentMail::class, 2)
6. ->assertSee('autre@exemple.fr')
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_pdf_d_un_document_numerote_sans_enregistrement_signe_ne_se_telecharge_pas`

- **Ligne** : 361
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : fabriques : `Client` ; aides : `responsableDeTest()`, `produit()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `app(CreerFactureAction::class)` ; `->handle($this->responsableDeTest($magasin), Client::factory()->create(), [['produit_id' => $this->produit()->id, 'quantite' => 1]])` ; `DB::table('factures')` ; `Livewire::test(ListFactures::class)` ; `->callTableAction('telecharger_pdf', $brouillon->fresh())`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ EnvoieLesDocumentsTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertNotified('Le ticket TK-MABOUT-2026-000009 n\'a aucun enregistrement signé au registre fiscal : son PDF n\'est pas produit. Lancez la vérification de l\'intégrité (Ventes > Caisse sécurisée) et contactez le support.')
3. ->assertNoFileDownloaded()
4. Exceptions::assertReported(DocumentSansEnregistrementSigneException::class)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_sans_la_permission_d_envoyer_les_actions_d_envoi_n_apparaissent_pas`

- **Ligne** : 380
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : fabriques : `Client` ; aides : `ouvrirUneSociete()`, `membre()` ; horloge : `$this->travelTo(self::aParis('2026-10-01 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-15 10:00:00'))` ; comptes : `$this->actingAs($vendeur)`.
- **Geste** : `app(TenantContext::class)` ; `->set($magasin)` ; `$this->emettreFacture(Client::factory()->create(['delai_paiement_jours' => 0]), $vendeur)` ; `Livewire::test(ListFactures::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertTableActionVisible('telecharger_pdf', $facture)
3. ->assertTableActionHidden('envoyer_par_email', $facture)
4. ->assertTableActionHidden('relancer', $facture)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_facture_d_un_autre_magasin_et_ses_envois_sont_introuvables`

- **Ligne** : 402
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : fabriques : `Client`, `EnvoiDocument (for, envoye)`, `User` ; aides : `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()` ; `$this->actingAs($proprietaireB)`.
- **Geste** : `$this->emettreFacture(Client::factory()->create())`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ EnvoieLesDocumentsTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
3. ->assertNotFound()
4. ->assertDontSee('secret@client-a.fr')
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
