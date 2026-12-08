# `tests/Feature/Filament/PaiementResourceTest.php`

- **Sort du fichier** : adapter
- **Module** : 6 (37)
- **Objet** : Écrans des ventes, paiements, avoirs, caisse et clôtures.
- **Tests** : 37 ; **assertions** (développées dans les aides) : 228 ; sorts : adapter 37

## `test_enregistrer_un_paiement_complet_depuis_le_panneau_passe_la_facture_a_payee`

- **Ligne** : 89
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client` ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($responsable)`.
- **Geste** : `$this->emettreFactureDepuisLePanneau($client)` ; `Livewire::test(CreatePaiement::class)` ; `->fillForm([ 'client_id' => $client->id, 'mode_paiement' => ModePaiement::Virement->value, 'montant' => 120, 'recu_le' => Calendrier::deParis()->aujo…` ; `->call('create')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertHasNoFormErrors()
3. $this->assertSame(1, Paiement::query()->count())
4. $this->assertSame(StatutFacture::Payee, $facture->fresh()->statut)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_horloge_qui_recule_refuse_le_paiement_avec_un_message`

- **Ligne** : 122
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client` ; horloge : `$this->travelTo(self::enUtc('2026-10-09 08:00:05'))` ; `$this->travelTo(self::enUtc('2026-10-09 08:00:04'))` ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `$this->emettreFactureDepuisLePanneau($client)` ; `Livewire::test(CreatePaiement::class)` ; `->fillForm([ 'client_id' => $client->id, 'mode_paiement' => ModePaiement::Virement->value, 'montant' => 120, 'recu_le' => '2026-10-09', 'allocations'…` ; `->call('create')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ PaiementResourceTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertNotified("L'horloge du serveur a reculé : il est 09/10/2026 08:00:04 UTC, mais le registre fiscal du magasin n°{$magasin->id} a déjà été verrouillé à 09/10/2026 08:00:05 UTC. Aucune opération fiscale n'est enregistrée tant que l'horloge n'est pas corrigée.")
3. Exceptions::assertReported(HorlogeRegressiveException::class)
4. $this->assertSame([0, StatutFacture::Emise], [Paiement::query()->count(), $facture->fresh()->statut])
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_paiement_aux_identifiants_envoyes_en_chaines_regle_la_facture_du_client`

- **Ligne** : 154
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client` ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($responsable)`.
- **Geste** : `$this->emettreFactureDepuisLePanneau($client)` ; `Livewire::test(CreatePaiement::class)` ; `->fillForm([ 'client_id' => (string) $client->id, 'mode_paiement' => ModePaiement::Virement->value, 'montant' => '120', 'recu_le' => Calendrier::dePa…` ; `->call('create')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertHasNoFormErrors()
3. ->assertNotNotified()
4. $this->assertSame($client->id, Paiement::query()->sole()->client_id)
5. $this->assertSame(StatutFacture::Payee, $facture->fresh()->statut)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_client_d_un_autre_magasin_est_refuse`

- **Ligne** : 181
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client` ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($responsable)`.
- **Geste** : `Livewire::test(CreatePaiement::class)` ; `->fillForm([ 'client_id' => $clientDUnAutreMagasin->id, 'mode_paiement' => ModePaiement::Virement->value, 'montant' => 120, 'recu_le' => Calendrier::…` ; `->call('create')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
3. ->assertHasFormErrors(['client_id' => 'exists'])
4. $this->assertSame(0, Paiement::query()->count())
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_repartir_un_paiement_sur_plusieurs_factures_depuis_le_panneau`

- **Ligne** : 203
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client` ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($responsable)`.
- **Geste** : `$this->emettreFactureDepuisLePanneau($client, 120)` ; `$this->emettreFactureDepuisLePanneau($client, 50)` ; `Livewire::test(CreatePaiement::class)` ; `->fillForm([ 'client_id' => $client->id, 'mode_paiement' => ModePaiement::Virement->value, 'montant' => 170, 'recu_le' => Calendrier::deParis()->aujo…` ; `->call('create')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertHasNoFormErrors()
3. $this->assertSame(StatutFacture::Payee, $factureA->fresh()->statut)
4. $this->assertSame(StatutFacture::Payee, $factureB->fresh()->statut)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_laction_rapide_encaisser_depuis_la_liste_des_factures`

- **Ligne** : 232
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client` ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($responsable)`.
- **Geste** : `$this->emettreFactureDepuisLePanneau($client)` ; `$this->encaisserDepuisLaListe($facture, ['mode' => ModePaiement::CarteBancaire->value, 'montant' => 120], Calendrier::deParis()->aujourdhui())`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame(StatutFacture::Payee, $facture->fresh()->statut)
3. $this->assertSame(1, Paiement::query()->count())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_laction_rapide_encaisser_accepte_un_montant_partiel`

- **Ligne** : 248
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client` ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($responsable)`.
- **Geste** : `$this->emettreFactureDepuisLePanneau($client)` ; `$this->encaisserDepuisLaListe($facture, ['mode' => ModePaiement::Especes->value, 'montant' => 50], Calendrier::deParis()->aujourdhui())`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertHasNoTableActionErrors()
3. $this->assertSame(StatutFacture::PartiellementPayee, $facture->fresh()->statut)
4. $this->assertSame(7000, $facture->fresh()->montantRestantEnCentimes())
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_laction_rapide_encaisser_bloque_un_montant_superieur_au_restant_du`

- **Ligne** : 271
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client` ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($responsable)`.
- **Geste** : `$this->emettreFactureDepuisLePanneau($client)` ; `$this->encaisserDepuisLaListe($facture, ['mode' => ModePaiement::Especes->value, 'montant' => 150], Calendrier::deParis()->aujourdhui())`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertHasTableActionErrors(['parts'])
3. ->assertSee('Les parts du règlement (150,00 €) dépassent ce qui reste dû (120,00 €).')
4. $this->assertSame(0, Paiement::query()->count())
5. $this->assertSame(StatutFacture::Emise, $facture->fresh()->statut)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_ecart_du_reglement_d_une_facture_ne_s_affiche_qu_une_fois_avant_comme_apres_le_clic`

- **Ligne** : 295
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client` ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($this->responsableDeTest($magasin))`.
- **Geste** : `$this->emettreFactureDepuisLePanneau(Client::factory()->create())` ; `Livewire::test(ListFactures::class)` ; `->mountTableAction('encaisser', $facture)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame(1, substr_count($liste->html(), $ecart))
3. ->assertHasTableActionErrors(['parts'])
4. $this->assertSame(1, substr_count($liste->html(), $ecart))
5. $this->assertSame(0, substr_count($liste->html(), 'dépassent ce qui reste dû'))
6. ->assertHasNoTableActionErrors()
7. $this->assertSame(StatutFacture::Payee, $facture->fresh()->statut)
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_laction_rapide_encaisser_accepte_une_date_de_reception_passee`

- **Ligne** : 322
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `$this->emettreFactureDepuisLePanneau($client)` ; `$this->encaisserDepuisLaListe($facture, ['mode' => ModePaiement::Virement->value, 'montant' => 120], '2026-10-08')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ PaiementResourceTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertHasNoTableActionErrors()
3. $this->assertSame('2026-10-08', Paiement::query()->sole()->recu_le)
4. $this->assertSame(StatutFacture::Payee, $facture->fresh()->statut)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_laction_rapide_encaisser_refuse_une_date_de_reception_future`

- **Ligne** : 339
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `$this->emettreFactureDepuisLePanneau($client)` ; `$this->encaisserDepuisLaListe($facture, ['mode' => ModePaiement::Especes->value, 'montant' => 120], '2026-10-10')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ PaiementResourceTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertHasTableActionErrors(['recu_le' => 'before_or_equal'])
3. ->assertSee('Un paiement ne peut pas être reçu à une date future.')
4. $this->assertSame(0, Paiement::query()->count())
5. $this->assertSame(StatutFacture::Emise, $facture->fresh()->statut)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_laction_rapide_encaisser_refuse_une_reference_de_plus_de_100_caracteres`

- **Ligne** : 358
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `$this->emettreFactureDepuisLePanneau($client)` ; `Livewire::test(ListFactures::class)` ; `->mountTableAction('encaisser', $facture)`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ PaiementResourceTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertHasTableActionErrors(["parts.{$part}.reference" => 'max'])
3. ->assertSee('Le champ référence ne doit pas dépasser 100 caractères.')
4. $this->assertSame(0, Paiement::query()->count())
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_impossible_dallouer_plus_que_le_restant_du_depuis_le_panneau`

- **Ligne** : 383
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client` ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($responsable)`.
- **Geste** : `$this->emettreFactureDepuisLePanneau($client)` ; `Livewire::test(CreatePaiement::class)` ; `->fillForm([ 'client_id' => $client->id, 'mode_paiement' => ModePaiement::Virement->value, 'montant' => 150, 'recu_le' => Calendrier::deParis()->aujo…` ; `->call('create')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertHasFormErrors(['allocations.0.montant'])
3. $this->assertSame(0, Paiement::query()->count())
4. $this->assertSame(StatutFacture::Emise, $facture->fresh()->statut)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_formulaire_des_paiements_accepte_une_date_de_reception_passee`

- **Ligne** : 414
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `$this->emettreFactureDepuisLePanneau($client)` ; `Livewire::test(CreatePaiement::class)` ; `->fillForm([ 'client_id' => $client->id, 'mode_paiement' => ModePaiement::Virement->value, 'montant' => 120, 'recu_le' => '2026-10-08', 'allocations'…` ; `->call('create')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ PaiementResourceTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertHasNoFormErrors()
3. $this->assertSame('2026-10-08', Paiement::query()->sole()->recu_le)
4. $this->assertSame(StatutFacture::Payee, $facture->fresh()->statut)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_formulaire_des_paiements_refuse_une_date_de_reception_future`

- **Ligne** : 438
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `$this->emettreFactureDepuisLePanneau($client)` ; `Livewire::test(CreatePaiement::class)` ; `->fillForm([ 'client_id' => $client->id, 'mode_paiement' => ModePaiement::Virement->value, 'montant' => 120, 'recu_le' => '2026-10-10', 'allocations'…` ; `->call('create')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ PaiementResourceTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertHasFormErrors(['recu_le' => 'before_or_equal'])
3. ->assertSee('Un paiement ne peut pas être reçu à une date future.')
4. $this->assertSame(0, Paiement::query()->count())
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_formulaire_des_paiements_refuse_une_reference_de_plus_de_100_caracteres`

- **Ligne** : 462
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `$this->emettreFactureDepuisLePanneau($client)` ; `Livewire::test(CreatePaiement::class)` ; `->fillForm([ 'client_id' => $client->id, 'mode_paiement' => ModePaiement::Cheque->value, 'montant' => 120, 'reference' => str_repeat('A', 101), 'recu…` ; `->call('create')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ PaiementResourceTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertHasFormErrors(['reference' => 'max'])
3. ->assertSee('Le champ référence ne doit pas dépasser 100 caractères.')
4. $this->assertSame(0, Paiement::query()->count())
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_vendeur_sans_vue_totale_ne_voit_que_ses_propres_paiements`

- **Ligne** : 486
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client` ; aides : `ouvrirUneSociete()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($vendeurB)`.
- **Geste** : `Livewire::test(ListPaiements::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertCanSeeTableRecords([$paiementB])
3. ->assertCanNotSeeTableRecords([$paiementA])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_vendeur_ne_se_voit_proposer_que_ses_factures`

- **Ligne** : 514
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `clientQuiDoitAuxDeuxVendeurs()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($vendeurB)`.
- **Geste** : `Livewire::test(CreatePaiement::class)` ; `->fillForm(['client_id' => $client->id, 'allocations' => [['facture_id' => null]]])`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ PaiementResourceTest::clientQuiDoitAuxDeuxVendeurs() → TestCase::ouvrirUneSociete()
2. $formulaire->assertFormFieldExists('allocations.0.facture_id', fn (Select $champ): bool => collect($champ->getOptions())->all() === [$factureDeB->id => "{$factureDeB->numero} — restant : 50,00 €",])
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_sans_voir_ses_factures_aucune_facture_n_est_proposee`

- **Ligne** : 532
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client`, `Produit` ; aides : `ouvrirUneSociete()`, `membre()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($membre)`.
- **Geste** : `app(CreerFactureAction::class)` ; `->handle($membre, $client, [['produit_id' => $produit->id, 'quantite' => 1]])` ; `app(EmettreFactureAction::class)` ; `->handle($this->responsableDeTest($magasin), $brouillon)` ; `Livewire::test(CreatePaiement::class)` ; `->fillForm(['client_id' => $client->id, 'allocations' => [['facture_id' => null]]])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $formulaire->assertFormFieldExists('allocations.0.facture_id', fn (Select $champ): bool => collect($champ->getOptions())->isEmpty())
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_responsable_se_voit_proposer_les_factures_de_toute_l_equipe`

- **Ligne** : 556
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `clientQuiDoitAuxDeuxVendeurs()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($this->responsableDeTest($magasin))`.
- **Geste** : `Livewire::test(CreatePaiement::class)` ; `->fillForm(['client_id' => $client->id, 'allocations' => [['facture_id' => null]]])` ; `->keys()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ PaiementResourceTest::clientQuiDoitAuxDeuxVendeurs() → TestCase::ouvrirUneSociete()
2. $formulaire->assertFormFieldExists('allocations.0.facture_id', fn (Select $champ): bool => collect($champ->getOptions())->keys()->sort()->values()->all() === [$factureDeA->id, $factureDeB->id])
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_facture_d_un_collegue_forgee_est_refusee_sans_rien_enregistrer`

- **Ligne** : 571
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `clientQuiDoitAuxDeuxVendeurs()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($vendeurB)`.
- **Geste** : `Livewire::test(CreatePaiement::class)` ; `->fillForm([ 'client_id' => $client->id, 'mode_paiement' => ModePaiement::Especes->value, 'montant' => 120, 'recu_le' => Calendrier::deParis()->aujou…` ; `->call('create')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ PaiementResourceTest::clientQuiDoitAuxDeuxVendeurs() → TestCase::ouvrirUneSociete()
2. $formulaire->assertForbidden()
3. $this->assertSame(0, Paiement::query()->count())
4. $this->assertSame([StatutFacture::Emise, 12000], [$factureDeA->fresh()->statut, $factureDeA->fresh()->montantRestantEnCentimes()])
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_client_archive_reste_affiche_sur_ses_paiements_sans_etre_propose`

- **Ligne** : 640
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client` ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($responsable)`.
- **Geste** : `Livewire::test(ListPaiements::class)` ; `Livewire::test(CreatePaiement::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertTableColumnStateSet('client.nom', 'Jeanne Archivée', $paiement)
3. ->assertFormFieldExists('client_id', fn (Select $champ): bool => ! array_key_exists($client->id, $champ->getOptions()))
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_client_archive_regle_deux_factures_en_un_seul_paiement`

- **Ligne** : 667
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `$this->emettreFactureDepuisLePanneau($client, 120)` ; `$this->emettreFactureDepuisLePanneau($client, 50)` ; `Livewire::test(CreatePaiement::class)` ; `->fillForm([ 'client_id' => $client->id, 'mode_paiement' => ModePaiement::Virement->value, 'montant' => 170, 'recu_le' => Calendrier::deParis()->aujo…` ; `->call('create')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ PaiementResourceTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertFormFieldExists('client_id', fn (Select $champ): bool => ($champ->getOptions()[$client->id] ?? null) === 'Société Archivée')
3. ->assertHasNoFormErrors()
4. $this->assertSame([$client->id, '170.00'], [$paiement->client_id, $paiement->montant])
5. $this->assertSame([StatutFacture::Payee, 0], [$factureA->fresh()->statut, $factureA->fresh()->montantRestantEnCentimes()])
6. $this->assertSame([StatutFacture::Payee, 0], [$factureB->fresh()->statut, $factureB->fresh()->montantRestantEnCentimes()])
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_client_archive_qui_ne_doit_plus_rien_est_refuse`

- **Ligne** : 700
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `$this->emettreFactureDepuisLePanneau($client, 120)` ; `$this->encaisserDepuisLaListe($facture, ['mode' => ModePaiement::Especes->value, 'montant' => 120], Calendrier::deParis()->aujourdhui())` ; `Livewire::test(CreatePaiement::class)` ; `->fillForm([ 'client_id' => $client->id, 'mode_paiement' => ModePaiement::Virement->value, 'montant' => 120, 'recu_le' => Calendrier::deParis()->aujo…` ; `->call('create')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ PaiementResourceTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertHasFormErrors(['client_id' => 'exists'])
3. $this->assertSame(['120.00'], Paiement::query()->pluck('montant')->all())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_formulaire_refuse_un_montant_recu_different_du_total_impute`

- **Ligne** : 728
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `$this->emettreFactureDepuisLePanneau($client)` ; `Livewire::test(CreatePaiement::class)` ; `->fillForm([ 'client_id' => $client->id, 'mode_paiement' => ModePaiement::Virement->value, 'montant' => 200, 'recu_le' => Calendrier::deParis()->aujo…` ; `->call('create')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ PaiementResourceTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertHasFormErrors(['montant'])
3. ->assertSee('Le montant reçu (200,00 €) doit être égal au total imputé sur les factures (120,00 €).')
4. $this->assertSame([0, StatutFacture::Emise], [Paiement::query()->count(), $facture->fresh()->statut])
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_reste_a_imputer_suit_la_saisie`

- **Ligne** : 751
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `$this->emettreFactureDepuisLePanneau($client)` ; `Livewire::test(CreatePaiement::class)` ; `->fillForm([ 'client_id' => $client->id, 'montant' => 150, 'allocations' => [ ['facture_id' => $facture->id, 'montant' => 120], ], ])`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ PaiementResourceTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertSee('30,00 €')
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_mode_de_paiement_prefere_du_client_est_preselectionne`

- **Ligne** : 771
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `Livewire::test(CreatePaiement::class)` ; `->fillForm(['client_id' => $client->id])`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ PaiementResourceTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertFormSet(['mode_paiement' => ModePaiement::Cheque->value])
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_contre_passer_un_paiement_depuis_la_liste_rouvre_sa_facture`

- **Ligne** : 781
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `$this->emettreFactureDepuisLePanneau($client)` ; `$this->encaisserDepuisLaListe($facture, ['mode' => ModePaiement::Especes->value, 'montant' => 120], Calendrier::deParis()->aujourdhui())` ; `Livewire::test(ListPaiements::class)` ; `->callTableAction('contre_passer', $errone, data: ['motif' => 'Saisi sur le mauvais client'])` ; `Livewire::test(ViewFacture::class, ['record' => $facture->getRouteKey()])`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (12) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ PaiementResourceTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertHasNoTableActionErrors()
3. $this->assertSame([$errone->id, '-120.00', 'Saisi sur le mauvais client'], [$contrePassation->contre_passe_paiement_id, $contrePassation->montant, $contrePassation->notes])
4. $this->assertSame([StatutFacture::Emise, 12000], [$facture->fresh()->statut, $facture->fresh()->montantRestantEnCentimes()])
5. ->assertTableColumnStateSet('correction', 'Contre-passé', $errone->getKey())
6. ->assertTableColumnStateSet('correction', 'Contre-passation', $contrePassation->getKey())
7. ->assertTableActionHidden('contre_passer', $errone->getKey())
8. ->assertTableActionHidden('contre_passer', $contrePassation->getKey())
9. ->assertSee('Contre-passation')
10. ->assertSee("-120,00\u{00A0}€")
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_contre_passer_sans_motif_est_refuse`

- **Ligne** : 806
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `$this->emettreFactureDepuisLePanneau($client)` ; `$this->encaisserDepuisLaListe($facture, ['mode' => ModePaiement::Especes->value, 'montant' => 120], Calendrier::deParis()->aujourdhui())` ; `Livewire::test(ListPaiements::class)` ; `->callTableAction('contre_passer', Paiement::query()->sole(), data: ['motif' => ''])`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ PaiementResourceTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertHasTableActionErrors(['motif' => 'required'])
3. $this->assertSame([1, StatutFacture::Payee], [Paiement::query()->count(), $facture->fresh()->statut])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_choisir_un_client_sans_mode_prefere_garde_le_mode_deja_choisi`

- **Ligne** : 824
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `Livewire::test(CreatePaiement::class)` ; `->fillForm(['mode_paiement' => ModePaiement::Virement->value])` ; `->fillForm(['client_id' => $client->id])`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ PaiementResourceTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertFormSet(['mode_paiement' => ModePaiement::Virement->value])
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_encaisser_montre_le_credit_deja_impute_et_propose_ce_qui_reste_du`

- **Ligne** : 871
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `clientDontLeCreditSImputeALaContrePassation()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `Livewire::test(ListFactures::class)` ; `->mountTableAction('encaisser', $facture)`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ PaiementResourceTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. $this->assertSame(0, $client->soldeCrediteurEnCentimes())
3. $liste ->assertTableActionDataSet(["parts.{$part}.mode" => ModePaiement::Especes->value, "parts.{$part}.montant" => '84.00'])
4. ->assertSee('Avoir (crédit déjà imputé)')
5. ->assertSee('36,00 €')
6. ->assertHasNoTableActionErrors()
7. $this->assertSame([StatutFacture::Payee, 8400, 3600, 0], [$facture->statut, $facture->montantPayeEnCentimes(), $facture->montantCrediteParAvoirEnCentimes(), $facture->montantRestantEnCentimes()])
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_facture_que_le_credit_solde_a_la_contre_passation_n_est_plus_a_encaisser`

- **Ligne** : 895
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `clientDontLeCreditSImputeALaContrePassation()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `Livewire::test(ListFactures::class)`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ PaiementResourceTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertTableActionHidden('encaisser', $facture)
3. $this->assertSame([StatutFacture::Payee, 0, 3000], [$facture->fresh()->statut, $facture->fresh()->montantPayeEnCentimes(), $facture->fresh()->montantCrediteParAvoirEnCentimes()])
4. $this->assertSame(600, $client->soldeCrediteurEnCentimes())
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_choisir_une_facture_propose_son_reste_du_le_credit_etant_deja_impute`

- **Ligne** : 912
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `clientDontLeCreditSImputeALaContrePassation()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `Livewire::test(CreatePaiement::class)` ; `->fillForm(['client_id' => $client->id, 'mode_paiement' => ModePaiement::Virement->value, 'montant' => 204, 'recu_le' => Calendrier::deParis()->aujou…` ; `->fillForm(['allocations' => [['facture_id' => $premiere->id]]])` ; `->fillForm(['allocations' => [['facture_id' => $premiere->id, 'montant' => 84.0], ['facture_id' => $seconde->id]]])` ; `->call('create')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ PaiementResourceTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertDontSee('Crédit disponible pour ce client')
3. ->assertFormSet(['allocations.0.montant' => 84.0])
4. ->assertFormSet(['allocations.1.montant' => 120.0])
5. ->assertHasNoFormErrors()
6. $this->assertSame([], $paiement->creditsImputes->all())
7. $this->assertSame([StatutFacture::Payee, 8400, 3600], [$premiere->fresh()->statut, $premiere->fresh()->montantPayeEnCentimes(), $premiere->fresh()->montantCrediteParAvoirEnCentimes()])
8. $this->assertSame([StatutFacture::Payee, 12000, 0], [$seconde->fresh()->statut, $seconde->fresh()->montantPayeEnCentimes(), $seconde->fresh()->montantCrediteParAvoirEnCentimes()])
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_montant_recu_hors_limites_est_refuse_par_un_message`

- **Ligne** : 939
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `$this->emettreFactureDepuisLePanneau($client)` ; `Livewire::test(CreatePaiement::class)` ; `->fillForm([ 'client_id' => $client->id, 'mode_paiement' => ModePaiement::Virement->value, 'montant' => '10000000000000', 'recu_le' => Calendrier::de…` ; `->call('create')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ PaiementResourceTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertHasFormErrors(['montant' => 'max', 'allocations.0.montant' => 'max'])
3. $this->assertSame([0, StatutFacture::Emise], [Paiement::query()->count(), $facture->fresh()->statut])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_encaisser_refuse_des_la_saisie_un_bon_d_avoir_sans_part_payee`

- **Ligne** : 1004
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : DataProvider ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `Livewire::test(ListFactures::class)` ; `->mountTableAction('encaisser', $ticket)`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ PaiementResourceTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertHasTableActionErrors([$champEnErreur === 'bon' ? "parts.{$cle}.bon" : 'parts'])
3. ->assertSee(Avoir::BON_D_AVOIR_SANS_PART_PAYEE)
4. $this->assertSame([$paiementsAvant, (int) ($montantDuBon * 100)], [Paiement::query()->count(), $bon->fresh()->creditEnCentimes()])
5. $this->assertSame([StatutFacture::Emise, 2000], [$ticket->fresh()->statut, $ticket->fresh()->montantRestantEnCentimes()])
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_encaisser_regle_un_ticket_du_client_comptoir_avec_un_bon_d_avoir_et_une_part_payee`

- **Ligne** : 1028
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `Livewire::test(ListFactures::class)` ; `->mountTableAction('encaisser', $ticket)`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ PaiementResourceTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertSee(FactureResource::BON_SIGNE_PAR_LA_PREMIERE_PART)
3. ->assertHasNoTableActionErrors()
4. $this->assertSame([StatutFacture::Payee, 1000, 1000], [$ticket->fresh()->statut, $ticket->fresh()->montantPayeEnCentimes(), $ticket->fresh()->montantCrediteParAvoirEnCentimes()])
5. $this->assertSame(0, $bon->fresh()->creditEnCentimes())
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_fenetre_de_contre_passation_annonce_le_bon_d_avoir_qu_elle_rend`

- **Ligne** : 1056
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `app(EncaisserEnPlusieursModesAction::class)` ; `->handle(self::auteur(), $ticket, [new PartDeReglement(ModePaiement::CarteBancaire, 3000), new PartDeReglement(ModePaiement::Especes, 1000)], [$bon->…` ; `Livewire::test(ListPaiements::class)` ; `->mountTableAction('contre_passer', $carte)` ; `->mountTableAction('contre_passer', $especes)`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ PaiementResourceTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertSee("Le bon d'avoir {$bon->numero} (10,00 €), présenté avec lui, retrouvera le crédit qu'il y avait imputé, que le ticket devra de nouveau : son numéro pourra resservir.")
3. ->assertSee('Les avoirs qui corrigent les tickets rouverts s\'y imputeront aussitôt.')
4. ->assertDontSee('Le crédit d\'avoir disponible du client')
5. ->assertDontSee($bon->numero)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
