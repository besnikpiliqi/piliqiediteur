# `tests/Feature/Filament/EnregistrementFiscalResourceTest.php`

- **Sort du fichier** : adapter
- **Module** : 6 (27)
- **Objet** : Écrans des ventes, paiements, avoirs, caisse et clôtures.
- **Tests** : 27 ; **assertions** (développées dans les aides) : 186 ; sorts : adapter 27

## `test_ce_membre_consulte_la_caisse_securisee`

- **Ligne** : 121
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : DataProvider ; fabriques : `User` ; aides : `magasinDe()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($membre)`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ EnregistrementFiscalResourceTest::magasinDe() → TestCase::ouvrirUneSociete()
2. $reponse->assertSee('130 – Modification des droits d\'un utilisateur')
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_vendeur_n_ouvre_pas_la_caisse_securisee`

- **Ligne** : 131
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `User` ; aides : `magasinDe()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($vendeur)`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ EnregistrementFiscalResourceTest::magasinDe() → TestCase::ouvrirUneSociete()
2. $reponse->assertForbidden()
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_proprietaire_voit_le_registre_de_son_magasin_et_pas_celui_d_un_autre`

- **Ligne** : 141
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `User` ; aides : `magasinDe()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterProprietaire()`.
- **Geste** : `$this->vendre()` ; `Livewire::test(ListEnregistrementsFiscaux::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ EnregistrementFiscalResourceTest::magasinDe() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ EnregistrementFiscalResourceTest::connecterProprietaire() → EnregistrementFiscalResourceTest::magasinDe() → TestCase::ouvrirUneSociete()
3. $composant->assertCanSeeTableRecords($enregistrements)
4. ->assertCanNotSeeTableRecords([$evenementDeLAutre])
5. ->assertCountTableRecords(3)
6. ->assertSee('260 – Initialisation du registre fiscal du magasin')
7. ->assertSee('Paiement')
8. ->assertSee('Ticket')
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_caisse_securisee_ne_se_cree_ne_se_modifie_ni_ne_se_supprime`

- **Ligne** : 159
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : `$this->connecterProprietaire()`.
- **Geste** : `Livewire::test(ListEnregistrementsFiscaux::class)` ; `Livewire::test(ViewEnregistrementFiscal::class, ['record' => $evenement->getRouteKey()])` ; `$this->get(EnregistrementFiscalResource::getUrl('index', ['tenant' => $magasin])."/{$evenement->getRouteKey()}/edit")`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (11) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ EnregistrementFiscalResourceTest::connecterProprietaire() → EnregistrementFiscalResourceTest::magasinDe() → TestCase::ouvrirUneSociete()
2. ->assertActionDoesNotExist('create')
3. ->assertTableActionExists('view')
4. ->assertTableActionDoesNotExist('edit')
5. ->assertTableActionDoesNotExist('delete')
6. ->assertTableBulkActionDoesNotExist('delete')
7. ->assertActionDoesNotExist('edit')
8. ->assertActionDoesNotExist('delete')
9. ->assertNotFound()
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_fiche_montre_le_contenu_signe_mis_en_forme_et_echappe`

- **Ligne** : 177
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Produit` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterProprietaire()`.
- **Geste** : `Livewire::test(ViewEnregistrementFiscal::class, ['record' => $evenement->getRouteKey()])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (11) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ EnregistrementFiscalResourceTest::connecterProprietaire() → EnregistrementFiscalResourceTest::magasinDe() → TestCase::ouvrirUneSociete()
2. $composant->assertSee('270 – Modification d\'un paramètre ayant un impact sur la conformité')
3. ->assertSee('"parametre": "taux_tva"')
4. ->assertSee('"ancienne_valeur": "5.50"')
5. ->assertSee('"nouvelle_valeur": "20.00"')
6. ->assertSee('Produit (identifiant interne '.$produit->id.')')
7. ->assertSee($evenement->signature)
8. ->assertSee('&lt;script&gt;alert(', false)
9. ->assertDontSee('<script>alert(', false)
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_colonne_document_donne_le_numero_legal_d_une_vente_et_l_identifiant_interne_du_reste`

- **Ligne** : 201
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Produit`, `Client` ; aides : `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterProprietaire()`.
- **Geste** : `app(TenantContext::class)` ; `Livewire::test(ListEnregistrementsFiscaux::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ EnregistrementFiscalResourceTest::connecterProprietaire() → EnregistrementFiscalResourceTest::magasinDe() → TestCase::ouvrirUneSociete()
2. $composant->assertSee("Ticket {$ticket->numero}")
3. ->assertSee("Paiement (identifiant interne {$paiement->id})")
4. ->assertDontSee("facture n° {$ticket->id}")
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_evenement_de_cloture_nomme_son_ticket_z`

- **Ligne** : 220
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : `$this->connecterProprietaire()`.
- **Geste** : `app(CloturerCaisseAction::class)` ; `->handle(self::auteur(), $magasin, Calendrier::deParis()->aujourdhui())` ; `Livewire::test(ListEnregistrementsFiscaux::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ EnregistrementFiscalResourceTest::connecterProprietaire() → EnregistrementFiscalResourceTest::magasinDe() → TestCase::ouvrirUneSociete()
2. $composant->assertSee('50 – Clôture de période (journée)')
3. ->assertSee("Clôture {$cloture->numero}")
4. ->assertDontSee("(identifiant interne {$cloture->id})")
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_fiche_d_une_vente_donne_le_texte_exact_qu_elle_signe`

- **Ligne** : 238
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : `$this->connecterProprietaire()`.
- **Geste** : `$this->vendre()` ; `Livewire::test(ViewEnregistrementFiscal::class, ['record' => $vente->getRouteKey()])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ EnregistrementFiscalResourceTest::connecterProprietaire() → EnregistrementFiscalResourceTest::magasinDe() → TestCase::ouvrirUneSociete()
2. $composant->assertSee('Texte exact signé')
3. ->assertSee($vente->contenu)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_horodatages_s_affichent_a_l_heure_de_paris`

- **Ligne** : 250
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : `$this->travelTo(self::enUtc('2026-10-20 08:15:30'))` ; comptes : `$this->connecterProprietaire()`.
- **Geste** : `Livewire::test(ViewEnregistrementFiscal::class, ['record' => $evenement->getRouteKey()])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ EnregistrementFiscalResourceTest::connecterProprietaire() → EnregistrementFiscalResourceTest::magasinDe() → TestCase::ouvrirUneSociete()
2. ->assertSee('20/10/2026 à 10:15:30')
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_filtre_par_chaine_ne_garde_que_ses_enregistrements`

- **Ligne** : 260
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : `$this->connecterProprietaire()`.
- **Geste** : `$this->vendre()` ; `Livewire::test(ListEnregistrementsFiscaux::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ EnregistrementFiscalResourceTest::connecterProprietaire() → EnregistrementFiscalResourceTest::magasinDe() → TestCase::ouvrirUneSociete()
2. ->assertCanSeeTableRecords($ventes)
3. ->assertCanNotSeeTableRecords($autres)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_filtre_par_code_ne_garde_que_les_evenements_de_ce_code`

- **Ligne** : 273
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : `$this->connecterProprietaire()`.
- **Geste** : `$this->vendre()` ; `Livewire::test(ListEnregistrementsFiscaux::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ EnregistrementFiscalResourceTest::connecterProprietaire() → EnregistrementFiscalResourceTest::magasinDe() → TestCase::ouvrirUneSociete()
2. ->assertCanSeeTableRecords([$export])
3. ->assertCanNotSeeTableRecords($autres)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_filtre_par_periode_compte_les_jours_a_l_heure_de_paris`

- **Ligne** : 291
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : `$this->travelTo(self::aParis('2026-10-20 23:30:00'))` ; `$this->travelTo(self::aParis('2026-10-21 00:30:00'))` ; comptes : `$this->connecterProprietaire()`.
- **Geste** : `Livewire::test(ListEnregistrementsFiscaux::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ EnregistrementFiscalResourceTest::connecterProprietaire() → EnregistrementFiscalResourceTest::magasinDe() → TestCase::ouvrirUneSociete()
2. ->assertCanSeeTableRecords([$leVingtEtUn])
3. ->assertCanNotSeeTableRecords([$leVingt, $initialisation])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_export_csv_du_journal_contient_les_colonnes_attendues_et_s_inscrit_au_journal`

- **Ligne** : 306
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : `$this->travelTo(self::aParis('2026-10-20 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-22 09:30:00'))` ; comptes : `$this->connecterProprietaire()`.
- **Geste** : `$this->vendre()` ; `Livewire::test(ListEnregistrementsFiscaux::class)` ; `->callAction('exporter_journal', ['du' => '2026-10-20', 'au' => '2026-10-22'])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (12) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ EnregistrementFiscalResourceTest::connecterProprietaire() → EnregistrementFiscalResourceTest::magasinDe() → TestCase::ouvrirUneSociete()
2. $composant->assertFileDownloaded('journal-des-evenements-du-2026-10-20-au-2026-10-22.csv', contentType: 'text/csv; charset=UTF-8')
3. $this->assertStringStartsWith("\u{FEFF}", $contenu) ⟵ EnregistrementFiscalResourceTest::lignesDuCsv()
4. $this->assertSame(ExporterJournalDesEvenementsAction::colonnes(Calendrier::deParis()), $lignes[0])
5. $this->assertSame('Horodatage (heure de Paris)', $lignes[0][1])
6. $this->assertSame(['1', '2', '3'], array_column(array_slice($lignes, 1), 0))
7. $this->assertSame(['260', '270', '110'], array_column(array_slice($lignes, 1), 3))
8. $this->assertSame(['export' => 'journal_des_evenements', 'format' => 'csv', 'du' => '2026-10-20', 'au' => '2026-10-22'], $export->contenuSigne()['donnees']['details'])
9. $this->assertSame(['3', '22/10/2026 09:30:00', '20261022073000Z', '110', 'Export de données', auth()->user()->name.' (n° '.auth()->id().')', '{"export":"journal_des_evenements","format":"csv","du":"2026-10-20","au":"2026-10-22"}', '127.0.0.1', 'Symfony', '', EnregistrementFiscal::query()->where('type', '270')->sole()->signature, $export->signature, 'ES256', $export->cle_id, '3.0', $export->contenu,], $lignes[3])
10. $this->assertSame(1, openssl_verify($lignes[3][15], base64_decode(strtr($lignes[3][11], '-_', '+/')), $clePublique, OPENSSL_ALGO_SHA256))
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_export_csv_ne_laisse_aucune_formule_venue_de_l_utilisateur`

- **Ligne** : 353
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `User` ; aides : `magasinDe()` ; horloge : `$this->travelTo(self::aParis('2026-10-20 10:00:00'))` ; comptes : `$this->actingAs($proprietaire)`.
- **Geste** : `Livewire::test(ListEnregistrementsFiscaux::class)` ; `->callAction('exporter_journal', ['du' => '2026-10-20', 'au' => '2026-10-20'])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ EnregistrementFiscalResourceTest::magasinDe() → TestCase::ouvrirUneSociete()
2. ->assertSuccessful()
3. $this->assertStringStartsWith("\u{FEFF}", $contenu) ⟵ EnregistrementFiscalResourceTest::lignesDuCsv()
4. $this->assertSame('80', $ouverture[3])
5. $this->assertSame("'@SOMME(A1:A9) (n° {$proprietaire->id})", $ouverture[5])
6. $this->assertSame("'{$navigateur}", $ouverture[8])
7. $this->assertSame(EnregistrementFiscal::query()->where('type', '80')->sole()->contenu, $ouverture[15])
8. $this->assertStringNotContainsString('HYPERLINK', $ouverture[15])
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_seul_le_proprietaire_lit_l_adresse_ip_et_le_navigateur_d_un_evenement`

- **Ligne** : 381
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `User` ; aides : `magasinDe()`, `membre()`, `collaborateurDuCabinetLie()` ; horloge : `$this->travelTo(self::aParis('2026-10-20 10:00:00'))` ; comptes : `$this->actingAs($proprietaire)` ; `actingAs($proprietaire)` ; `actingAs($comptable)` ; `actingAs($this->collaborateurDuCabinetLie($magasin))`.
- **Geste** : `Livewire::actingAs($proprietaire)` ; `Livewire::actingAs($comptable)` ; `->callAction('exporter_journal', ['du' => '2026-10-20', 'au' => '2026-10-20'])` ; `Livewire::actingAs($this->collaborateurDuCabinetLie($magasin))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (18) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ EnregistrementFiscalResourceTest::magasinDe() → TestCase::ouvrirUneSociete()
2. ->assertSuccessful()
3. $vueDuProprietaire->assertSee('Trace technique')
4. ->assertSee('Navigateur du propriétaire')
5. $vueDuComptable->assertSee('80 – Ouverture de session dans le magasin')
6. ->assertDontSee('Trace technique')
7. ->assertDontSee('Navigateur du propriétaire')
8. $this->assertStringStartsWith("\u{FEFF}", $contenu) ⟵ EnregistrementFiscalResourceTest::lignesDuCsv()
9. $this->assertSame(['260', '130', '80', '110'], array_column($lignes, 3))
10. $this->assertSame([['', ''], ['', ''], ['', ''], ['', '']], array_map(static fn (array $ligne): array => [$ligne[7], $ligne[8]], $lignes))
11. $this->assertDatabaseCount('traces_evenements', 2)
12. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet()
13. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
14. ->assertSee('80 – Ouverture de session dans le magasin')
15. ->assertDontSee('Trace technique')
16. ->assertDontSee('Navigateur du propriétaire')
17. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
18. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_fiche_annonce_la_duree_de_conservation_reglee_des_traces`

- **Ligne** : 410
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `User` ; aides : `magasinDe()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($proprietaire)`.
- **Geste** : `Livewire::test(ViewEnregistrementFiscal::class, ['record' => $ouverture->getRouteKey()])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ EnregistrementFiscalResourceTest::magasinDe() → TestCase::ouvrirUneSociete()
2. ->assertSuccessful()
3. ->assertSee('Hors du contenu signé, effacée 6 mois après l\'événement.')
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_export_du_journal_ne_contient_aucun_evenement_d_un_autre_magasin_de_la_societe`

- **Ligne** : 428
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `ouvrirUnAutreMagasin()` ; horloge : `$this->travelTo(self::aParis('2026-10-20 10:00:00'))` ; comptes : `$this->connecterProprietaire()`.
- **Geste** : `app(TenantContext::class)` ; `->set($lyon)` ; `Livewire::test(ListEnregistrementsFiscaux::class)` ; `->callAction('exporter_journal', ['du' => '2026-10-20', 'au' => '2026-10-20'])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ EnregistrementFiscalResourceTest::connecterProprietaire() → EnregistrementFiscalResourceTest::magasinDe() → TestCase::ouvrirUneSociete()
2. $this->assertStringStartsWith("\u{FEFF}", $contenu) ⟵ EnregistrementFiscalResourceTest::lignesDuCsv()
3. $this->assertSame(EnregistrementFiscal::query()->where('chaine', ChaineFiscale::Evenement->value)->orderBy('sequence')->pluck('signature')->all(), array_column($lignes, 11))
4. $this->assertSame($lyon->uuid, json_decode($ligne[15], true, flags: JSON_THROW_ON_ERROR)['magasin']['uuid'])
5. $this->assertTrue(app(TenantContext::class)->runAs($villeurbanne, fn (): bool => EnregistrementFiscal::query()->where('type', '270')->exists()))
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_export_ne_reprend_que_les_evenements_de_la_periode`

- **Ligne** : 449
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : `$this->travelTo(self::aParis('2026-10-20 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-21 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-22 10:00:00'))` ; comptes : `$this->connecterProprietaire()`.
- **Geste** : `Livewire::test(ListEnregistrementsFiscaux::class)` ; `->callAction('exporter_journal', ['du' => '2026-10-21', 'au' => '2026-10-21'])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ EnregistrementFiscalResourceTest::connecterProprietaire() → EnregistrementFiscalResourceTest::magasinDe() → TestCase::ouvrirUneSociete()
2. $this->assertSame(['270'], array_column(array_slice($this->lignesDuCsv($composant), 1), 3))
3. $this->assertStringStartsWith("\u{FEFF}", $contenu) ⟵ EnregistrementFiscalResourceTest::lignesDuCsv()
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_periode_qui_finit_avant_de_commencer_est_refusee`

- **Ligne** : 464
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : `$this->connecterProprietaire()`.
- **Geste** : `Livewire::test(ListEnregistrementsFiscaux::class)` ; `->callAction('exporter_journal', ['du' => '2026-10-09', 'au' => '2026-10-08'])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ EnregistrementFiscalResourceTest::connecterProprietaire() → EnregistrementFiscalResourceTest::magasinDe() → TestCase::ouvrirUneSociete()
2. ->assertHasActionErrors(['au' => 'after_or_equal'])
3. ->assertNoFileDownloaded()
4. $this->assertSame([], $this->types())
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_action_refuse_une_periode_a_l_envers_ou_une_date_mal_ecrite_sans_rien_journaliser`

- **Ligne** : 480
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterProprietaire()`.
- **Geste** : `app(TenantContext::class)` ; `->set($magasin)` ; `app(ExporterJournalDesEvenementsAction::class)` ; `->handle($proprietaire, $du, $au)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ EnregistrementFiscalResourceTest::connecterProprietaire() → EnregistrementFiscalResourceTest::magasinDe() → TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => $exporter('2026-10-09', '2026-10-08'), InvalidArgumentException::class, 'La période de l\'export se termine au plus tôt le jour où elle commence.')
3. $this->assertThrows(fn () => $exporter('2026-10-09', '2026-02-30'), InvalidArgumentException::class, '« 2026-02-30 » n\'est pas une date de période valide (AAAA-MM-JJ attendu).')
4. $this->assertThrows(fn () => $exporter('9 octobre', '2026-10-09'), InvalidArgumentException::class, '« 9 octobre » n\'est pas une date de période valide (AAAA-MM-JJ attendu).')
5. $this->assertSame([], $this->types())
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_sans_cle_de_signature_l_export_est_refuse_et_l_ecran_dit_pourquoi`

- **Ligne** : 493
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : `$this->connecterProprietaire()`.
- **Geste** : `Livewire::test(ListEnregistrementsFiscaux::class)` ; `->callAction('exporter_journal', ['du' => '2026-10-01', 'au' => '2026-10-09'])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ EnregistrementFiscalResourceTest::connecterProprietaire() → EnregistrementFiscalResourceTest::magasinDe() → TestCase::ouvrirUneSociete()
2. ->assertNotified('Caisse sécurisée non configurée : la clé privée de signature (CAISSE_SECURISEE_CLE_PRIVEE) est absente.')
3. ->assertNoFileDownloaded()
4. $this->assertSame([], $this->types())
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_verifier_l_integrite_depuis_l_ecran_inscrit_le_controle_et_le_dit`

- **Ligne** : 507
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : `$this->connecterProprietaire()`.
- **Geste** : `$this->vendre()` ; `Livewire::test(ListEnregistrementsFiscaux::class)` ; `->callAction('verifier_integrite', ['complet' => true])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ EnregistrementFiscalResourceTest::connecterProprietaire() → EnregistrementFiscalResourceTest::magasinDe() → TestCase::ouvrirUneSociete()
2. ->assertNotified('Intégrité vérifiée : aucune anomalie')
3. $this->assertSame(auth()->id(), $controle->operateur_id)
4. $this->assertSame(['verification' => 'complete', 'declenchement' => 'ecran', 'resultat' => 'conforme'], Arr::only($controle->contenuSigne()['donnees']['details'], ['verification', 'declenchement', 'resultat']),)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_ecran_affiche_les_anomalies_relevees_par_la_verification`

- **Ligne** : 524
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : `$this->connecterProprietaire()`.
- **Geste** : `$this->vendre()` ; `DB::table('sequences_documents')` ; `Livewire::test(ListEnregistrementsFiscaux::class)` ; `->callAction('verifier_integrite', ['complet' => true])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ EnregistrementFiscalResourceTest::connecterProprietaire() → EnregistrementFiscalResourceTest::magasinDe() → TestCase::ouvrirUneSociete()
2. ->assertNotified('Intégrité : 1 anomalie(s) relevée(s)')
3. $this->assertSame(['95', '280'], EnregistrementFiscal::query()->whereIn('type', ['90', '95', '280'])->orderBy('id')->pluck('type')->all())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_sans_cle_de_signature_la_verification_est_refusee_et_l_ecran_dit_pourquoi`

- **Ligne** : 537
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : `$this->connecterProprietaire()`.
- **Geste** : `Livewire::test(ListEnregistrementsFiscaux::class)` ; `->callAction('verifier_integrite', ['complet' => false])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ EnregistrementFiscalResourceTest::connecterProprietaire() → EnregistrementFiscalResourceTest::magasinDe() → TestCase::ouvrirUneSociete()
2. ->assertNotified('Caisse sécurisée non configurée : la clé privée de signature (CAISSE_SECURISEE_CLE_PRIVEE) est absente.')
3. $this->assertSame(0, EnregistrementFiscal::query()->where('type', '280')->count())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_widget_conformite_montre_la_derniere_verification`

- **Ligne** : 550
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : `$this->travelTo(self::aParis('2026-10-20 03:00:00'))` ; comptes : `$this->connecterProprietaire()`.
- **Geste** : `Livewire::test(ConformiteApercu::class)` ; `Livewire::test(ListEnregistrementsFiscaux::class)` ; `->callAction('verifier_integrite', ['complet' => true])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ EnregistrementFiscalResourceTest::connecterProprietaire() → EnregistrementFiscalResourceTest::magasinDe() → TestCase::ouvrirUneSociete()
2. ->assertSee('Jamais')
3. ->assertSeeInOrder(['Dernière vérification', 'Conforme', 'Vérification complète du 20/10/2026 à 03:00:00'])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_widget_conformite_montre_la_version_la_cle_et_les_grands_totaux_de_la_derniere_vente`

- **Ligne** : 562
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client`, `Produit` ; aides : `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterProprietaire()`.
- **Geste** : `app(TenantContext::class)` ; `app(EnregistrerAvoirAction::class)` ; `->handle(self::auteur(), $client, [['ligne_facture_id' => $ticket->lignes->sole()->id, 'quantite' => 1]], 'Retour')` ; `Livewire::test(ConformiteApercu::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ EnregistrementFiscalResourceTest::connecterProprietaire() → EnregistrementFiscalResourceTest::magasinDe() → TestCase::ouvrirUneSociete()
2. ->assertSee('Version 3.0')
3. ->assertSee('Article 286, I, 3° bis du code général des impôts')
4. ->assertSee('Empreinte SHA-256 : '.$cleId)
5. ->assertSeeInOrder(['Grand total perpétuel réel', '12,00 €', 'Grand total perpétuel absolu', '36,00 €'])
6. ->assertSee('Signé par la vente n° 2')
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_sans_cle_de_signature_le_widget_le_dit`

- **Ligne** : 580
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : `$this->connecterProprietaire()`.
- **Geste** : `Livewire::test(ConformiteApercu::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ EnregistrementFiscalResourceTest::connecterProprietaire() → EnregistrementFiscalResourceTest::magasinDe() → TestCase::ouvrirUneSociete()
2. ->assertSee('Non configurée')
3. ->assertSee('Aucune vente enregistrée')
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
