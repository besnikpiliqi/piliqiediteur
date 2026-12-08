# `tests/Feature/Cabinets/AccesDuCollaborateurChezLeClientTest.php`

- **Sort du fichier** : adapter
- **Module** : 14 (18)
- **Objet** : Ce que le lien ouvre au cabinet chez son client.
- **Tests** : 18 ; **assertions** (développées dans les aides) : 152 ; sorts : adapter 11, retirer 7

## `test_un_collaborateur_ouvre_les_magasins_des_clients_confies_comme_s_il_y_etait_connecte`

- **Ligne** : 56
- **Sort** : retirer
- **Module** : 14
- **Clé** : —
- **Données de départ** : aides : `collaborateurDUnClient()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($collaborateur)`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Raison du retrait** : le test vérifie qu'un compte d'un cabinet lié, ou l'expert-comptable déclaré, ouvre le panneau d'un établissement de son client : c'est désormais interdit (`cabinets.md`, « Le cabinet hors des établissements de son client (décision du 07/12/2026) »).
- **Ce que les assertions deviennent** : le même compte qui tape l'adresse du panneau d'un établissement de son client reçoit `page.introuvable` (« Page introuvable. », HTTP 404) ; ce qu'il lisait se lit dans le dossier du client, espace du cabinet (« Ventes et achats »), au module 14.
- **Assertions** (8) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ AccesDuCollaborateurChezLeClientTest::collaborateurDUnClient() → TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ AccesDuCollaborateurChezLeClientTest::collaborateurDUnClient() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ AccesDuCollaborateurChezLeClientTest::collaborateurDUnClient() → TestCase::ouvrirUneSociete()
4. ->assertOk()
5. ->assertSeeText($ticket->numero)
6. ->assertOk()
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_collaborateur_ne_voit_pas_un_client_qui_ne_lui_est_pas_confie_et_le_proprietaire_du_cabinet_les_voit_tous`

- **Ligne** : 65
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `collaborateurDUnClient()`, `ouvrirUneSociete()`, `lierLeCabinet()`, `proprietaireDuCabinet()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($collaborateur)`.
- **Geste** : `$this->lierLeCabinet($cabinet, $autre)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
  - A8 : aucun compte d'un cabinet n'ouvre un établissement du client ; il lit dans le dossier du client (`cabinets.md`, 07/12/2026).
- **Assertions** (10) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ AccesDuCollaborateurChezLeClientTest::collaborateurDUnClient() → TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ AccesDuCollaborateurChezLeClientTest::collaborateurDUnClient() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ AccesDuCollaborateurChezLeClientTest::collaborateurDUnClient() → TestCase::ouvrirUneSociete()
4. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
5. $this->assertFalse($collaborateur->fresh()->peutOuvrir($autre))
6. ->assertNotFound()
7. $this->assertEqualsCanonicalizing([$magasin->id, $autre->id], $this->proprietaireDuCabinet($cabinet)->magasinsAccessibles()->modelKeys())
8. $this->assertSame([$magasin->id], $collaborateur->fresh()->magasinsAccessibles()->modelKeys())
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_collaborateur_telecharge_les_pdf_et_exporte_le_journal_a_son_nom_avec_celui_du_cabinet`

- **Ligne** : 77
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `collaborateurDUnClient()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(ViewFacture::class, ['record' => $ticket->getRouteKey()])` ; `->callAction('telecharger_pdf')` ; `Livewire::test(ListEnregistrementsFiscaux::class)` ; `->callAction('exporter_journal', ['du' => Calendrier::deParis()->aujourdhui(), 'au' => Calendrier::deParis()->aujourdhui()])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
  - A8 : aucun compte d'un cabinet n'ouvre un établissement du client ; il lit dans le dossier du client (`cabinets.md`, 07/12/2026).
  - A11 : ce que le test permet au cabinet chez son client hors des huit cases devient refusé ; ses refus restent, sans condition (`cabinets.md`).
- **Assertions** (9) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ AccesDuCollaborateurChezLeClientTest::collaborateurDUnClient() → TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ AccesDuCollaborateurChezLeClientTest::collaborateurDUnClient() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ AccesDuCollaborateurChezLeClientTest::collaborateurDUnClient() → TestCase::ouvrirUneSociete()
4. ->assertFileDownloaded("ticket-{$ticket->numero}.pdf")
5. ->assertFileDownloaded()
6. $this->assertStringStartsWith('%PDF', base64_decode($telechargement->effects['download']['content']))
7. $this->assertSame(['id' => $collaborateur->id, 'nom' => "Paul Lefèvre (cabinet {$cabinet->raison_sociale})"], $export->contenuSigne()['operateur'])
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_deux_collaborateurs_du_meme_cabinet_signent_chacun_leurs_consultations`

- **Ligne** : 91
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `collaborateurDUnClient()`, `collaborateur()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(ListEnregistrementsFiscaux::class)` ; `->callAction('exporter_journal', ['du' => Calendrier::deParis()->aujourdhui(), 'au' => Calendrier::deParis()->aujourdhui()])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
  - A8 : aucun compte d'un cabinet n'ouvre un établissement du client ; il lit dans le dossier du client (`cabinets.md`, 07/12/2026).
- **Assertions** (6) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ AccesDuCollaborateurChezLeClientTest::collaborateurDUnClient() → TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ AccesDuCollaborateurChezLeClientTest::collaborateurDUnClient() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ AccesDuCollaborateurChezLeClientTest::collaborateurDUnClient() → TestCase::ouvrirUneSociete()
4. $this->assertSame([$premier->id, $second->id], $operateurs)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_collaborateur_ne_lit_ni_le_journal_d_audit_ni_les_traces_ip_et_navigateur_du_client`

- **Ligne** : 105
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `collaborateurDUnClient()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($this->proprietaireDe($magasin))`.
- **Geste** : `Livewire::test(ListEnregistrementsFiscaux::class)` ; `->callAction('exporter_journal', ['du' => Calendrier::deParis()->aujourdhui(), 'au' => Calendrier::deParis()->aujourdhui()])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
  - A8 : aucun compte d'un cabinet n'ouvre un établissement du client ; il lit dans le dossier du client (`cabinets.md`, 07/12/2026).
- **Assertions** (9) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ AccesDuCollaborateurChezLeClientTest::collaborateurDUnClient() → TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ AccesDuCollaborateurChezLeClientTest::collaborateurDUnClient() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ AccesDuCollaborateurChezLeClientTest::collaborateurDUnClient() → TestCase::ouvrirUneSociete()
4. ->assertSuccessful()
5. $this->assertStringNotContainsString('Navigateur du propriétaire', $contenu)
6. $this->assertStringNotContainsString('127.0.0.1', $contenu)
7. $this->assertFalse(collect(Filament::getPanel('app')->getResources())->contains(fn (string $ressource): bool => str_contains($ressource, 'Audit')))
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_collaborateur_n_ouvre_ni_l_espace_de_la_societe_du_client_ni_sa_caisse`

- **Ligne** : 119
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `ouvrirUnCabinet()`, `ouvrirUneSociete()`, `lierLeCabinet()`, `collaborateur()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($collaborateur)`.
- **Geste** : `$this->lierLeCabinet($cabinet, $magasin)` ; `Livewire::test(Caisse::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
  - A8 : aucun compte d'un cabinet n'ouvre un établissement du client ; il lit dans le dossier du client (`cabinets.md`, 07/12/2026).
- **Assertions** (8) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
4. ->assertForbidden()
5. $this->assertFalse($collaborateur->canAccessTenant($magasin->societe))
6. ->assertForbidden()
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_collaborateur_n_envoie_aucun_e_mail_au_client_du_magasin`

- **Ligne** : 132
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `collaborateurDUnClient()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(ViewFacture::class, ['record' => $ticket->getRouteKey()])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
  - A8 : aucun compte d'un cabinet n'ouvre un établissement du client ; il lit dans le dossier du client (`cabinets.md`, 07/12/2026).
- **Assertions** (9) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ AccesDuCollaborateurChezLeClientTest::collaborateurDUnClient() → TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ AccesDuCollaborateurChezLeClientTest::collaborateurDUnClient() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ AccesDuCollaborateurChezLeClientTest::collaborateurDUnClient() → TestCase::ouvrirUneSociete()
4. $this->assertTrue($collaborateur->can('view', $ticket))
5. $this->assertFalse($collaborateur->can('envoyer', $ticket))
6. $this->assertFalse($collaborateur->can($envoi))
7. ->assertActionHidden('envoyer_par_email')
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_avec_les_achats_accordes_un_collaborateur_cree_et_valide_une_facture_d_achat_a_son_nom_avec_celui_du_cabinet`

- **Ligne** : 146
- **Sort** : retirer
- **Module** : 14
- **Clé** : —
- **Données de départ** : fabriques : `Produit`, `Fournisseur` ; aides : `ouvrirUnCabinet()`, `ouvrirUneSociete()`, `lierLeCabinet()`, `collaborateur()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->lierLeCabinet($cabinet, $magasin, [...PermissionRegistry::parDefautDuCabinet(TypeDActivite::Commerce), PermissionRegistry::FACTURE_ACHAT_CREER…` ; `app(ValiderFactureAchatAction::class)` ; `->handle($collaborateur, app(CreerFactureAchatAction::class)->handle($collaborateur, Fournisseur::factory()->create(), [ ['produit_id' => $produit->i…` ; `app(CreerFactureAchatAction::class)` ; `->handle($collaborateur, Fournisseur::factory()->create(), [ ['produit_id' => $produit->id, 'quantite' => 3, 'prix_unitaire_ht' => 20], ], ['date_fac…`.
- **Raison du retrait** : le test vérifie qu'un compte d'un cabinet lié, ou l'expert-comptable déclaré, ouvre le panneau d'un établissement de son client : c'est désormais interdit (`cabinets.md`, « Le cabinet hors des établissements de son client (décision du 07/12/2026) »).
- **Ce que les assertions deviennent** : le même compte qui tape l'adresse du panneau d'un établissement de son client reçoit `page.introuvable` (« Page introuvable. », HTTP 404) ; ce qu'il lisait se lit dans le dossier du client, espace du cabinet (« Ventes et achats »), au module 14.
- **Assertions** (7) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
4. $this->assertSame([$collaborateur->id, "Paul Lefèvre (cabinet {$cabinet->raison_sociale})"], [(int) $factureAchat->cree_par, $factureAchat->cree_par_nom])
5. $this->assertSame(StatutFactureAchat::Validee, $factureAchat->fresh()->statut)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_collaborateur_suit_la_lecture_seule_du_client`

- **Ligne** : 163
- **Sort** : retirer
- **Module** : 14
- **Clé** : —
- **Données de départ** : aides : `ouvrirUnCabinet()`, `ouvrirUneSociete()`, `lierLeCabinet()`, `collaborateur()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($collaborateur)`.
- **Geste** : `$this->lierLeCabinet($cabinet, $magasin, [...PermissionRegistry::parDefautDuCabinet(TypeDActivite::Commerce), PermissionRegistry::FACTURE_ACHAT_CREER…` ; `app(TenantContext::class)`.
- **Raison du retrait** : le test vérifie qu'un compte d'un cabinet lié, ou l'expert-comptable déclaré, ouvre le panneau d'un établissement de son client : c'est désormais interdit (`cabinets.md`, « Le cabinet hors des établissements de son client (décision du 07/12/2026) »).
- **Ce que les assertions deviennent** : le même compte qui tape l'adresse du panneau d'un établissement de son client reçoit `page.introuvable` (« Page introuvable. », HTTP 404) ; ce qu'il lisait se lit dans le dossier du client, espace du cabinet (« Ventes et achats »), au module 14.
- **Assertions** (8) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
4. $this->assertTrue($collaborateur->can('viewAny', Facture::class))
5. $this->assertFalse($collaborateur->can(PermissionRegistry::FACTURE_ACHAT_CREER))
6. ->assertOk()
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_base_refuse_une_vente_ou_un_encaissement_au_nom_d_un_compte_de_cabinet`

- **Ligne** : 182
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `collaborateurDUnClient()`, `proprietaireDuCabinet()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `DB::table('factures')` ; `$this->retirerLeDeclencheur('factures', GardesDesDocumentsEmis::nom('factures'))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
  - A8 : aucun compte d'un cabinet n'ouvre un établissement du client ; il lit dans le dossier du client (`cabinets.md`, 07/12/2026).
- **Assertions** (7) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ AccesDuCollaborateurChezLeClientTest::collaborateurDUnClient() → TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ AccesDuCollaborateurChezLeClientTest::collaborateurDUnClient() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ AccesDuCollaborateurChezLeClientTest::collaborateurDUnClient() → TestCase::ouvrirUneSociete()
4. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('factures')->where('id', $brouillon->id)->update(['cree_par' => $collaborateur->id])), QueryException::class, GardesDesDocumentsEmis::refusDeModification('factures'))
5. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('factures')->where('id', $brouillon->id)->update(['cree_par' => $compte->id])), QueryException::class, GardesDeLaVente::MESSAGE)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_proprietaire_du_cabinet_n_a_aucun_droit_de_proprietaire_chez_un_client`

- **Ligne** : 204
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : préparation : DataProvider ; aides : `ouvrirUnCabinet()`, `ouvrirUneSociete()`, `lierLeCabinet()`, `proprietaireDuCabinet()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($proprietaire)`.
- **Geste** : `$this->lierLeCabinet($cabinet, $magasin)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
  - A8 : aucun compte d'un cabinet n'ouvre un établissement du client ; il lit dans le dossier du client (`cabinets.md`, 07/12/2026).
- **Assertions** (9) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
4. $this->assertFalse($proprietaire->can($autorisation), $autorisation)
5. $this->assertFalse($proprietaire->can('viewAny', User::class))
6. $this->assertFalse($proprietaire->canAccessTenant($magasin->societe))
7. ->assertForbidden()
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_selecteur_d_un_collaborateur_ne_montre_que_les_magasins_du_client_ouvert`

- **Ligne** : 220
- **Sort** : retirer
- **Module** : 14
- **Clé** : —
- **Données de départ** : aides : `collaborateurDUnClient()`, `ouvrirUnAutreMagasin()`, `ouvrirUneSociete()`, `lierLeCabinet()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->lierLeCabinet($cabinet, $autre)`.
- **Raison du retrait** : le test vérifie qu'un compte d'un cabinet lié, ou l'expert-comptable déclaré, ouvre le panneau d'un établissement de son client : c'est désormais interdit (`cabinets.md`, « Le cabinet hors des établissements de son client (décision du 07/12/2026) »).
- **Ce que les assertions deviennent** : le même compte qui tape l'adresse du panneau d'un établissement de son client reçoit `page.introuvable` (« Page introuvable. », HTTP 404) ; ce qu'il lisait se lit dans le dossier du client, espace du cabinet (« Ventes et achats »), au module 14.
- **Assertions** (8) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ AccesDuCollaborateurChezLeClientTest::collaborateurDUnClient() → TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ AccesDuCollaborateurChezLeClientTest::collaborateurDUnClient() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ AccesDuCollaborateurChezLeClientTest::collaborateurDUnClient() → TestCase::ouvrirUneSociete()
4. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
5. $this->assertEqualsCanonicalizing([$magasin->id, $second->id], $collaborateur->fresh()->getTenants(Filament::getPanel('app'))->modelKeys())
6. $this->assertSame([$autre->id], $collaborateur->fresh()->getTenants(Filament::getPanel('app'))->modelKeys())
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_compte_de_cabinet_qui_ouvre_app_va_a_l_espace_du_cabinet`

- **Ligne** : 234
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `collaborateurDUnClient()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($collaborateur)`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
  - A8 : aucun compte d'un cabinet n'ouvre un établissement du client ; il lit dans le dossier du client (`cabinets.md`, 07/12/2026).
- **Assertions** (6) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ AccesDuCollaborateurChezLeClientTest::collaborateurDUnClient() → TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ AccesDuCollaborateurChezLeClientTest::collaborateurDUnClient() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ AccesDuCollaborateurChezLeClientTest::collaborateurDUnClient() → TestCase::ouvrirUneSociete()
4. ->assertRedirect(TableauDeBordDuCabinet::getUrl(panel: 'cabinet', tenant: $cabinet))
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_cabinet_qui_n_est_plus_verifie_ou_plus_actif_n_ouvre_plus_aucun_client`

- **Ligne** : 241
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `collaborateurDUnClient()`, `proprietaireDuCabinet()`, `ouvrirUnCabinet()`, `ouvrirUneSociete()`, `lierLeCabinet()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($compte)`.
- **Geste** : `app(TenantContext::class)` ; `$this->get(ClientDuCabinetResource::getUrl('view', ['record' => $lien->uuid], panel: 'cabinet', tenant: $cabinet))` ; `Livewire::test(TableauDeBordDuCabinet::class)` ; `->callAction('mettreFinAuLien', arguments: ['uuid' => $lien->uuid])` ; `$this->lierLeCabinet($actif, $client)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
  - A8 : aucun compte d'un cabinet n'ouvre un établissement du client ; il lit dans le dossier du client (`cabinets.md`, 07/12/2026).
- **Assertions** (16) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ AccesDuCollaborateurChezLeClientTest::collaborateurDUnClient() → TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ AccesDuCollaborateurChezLeClientTest::collaborateurDUnClient() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ AccesDuCollaborateurChezLeClientTest::collaborateurDUnClient() → TestCase::ouvrirUneSociete()
4. $this->assertFalse($compte->fresh()->peutOuvrir($magasin))
5. $this->assertFalse(app(TenantContext::class)->runAs($magasin, fn (): bool => $compte->fresh()->can(PermissionRegistry::FACTURE_VIEW)))
6. ->assertNotFound()
7. ->assertNotFound()
8. $this->assertSame([], $tableau->viewData('clients'))
9. $this->assertSame([$lien->id], $tableau->viewData('liensActifs')->modelKeys())
10. $this->assertSame(EtatDuLien::Termine, $lien->fresh()->etat)
11. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
12. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
13. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
14. $this->assertFalse($this->proprietaireDuCabinet($actif)->peutOuvrir($client))
15. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
16. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_peut_ouvrir_se_lit_sans_contexte_et_dans_le_contexte_d_un_client`

- **Ligne** : 269
- **Sort** : retirer
- **Module** : 14
- **Clé** : —
- **Données de départ** : aides : `collaborateurDUnClient()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)`.
- **Raison du retrait** : le test vérifie qu'un compte d'un cabinet lié, ou l'expert-comptable déclaré, ouvre le panneau d'un établissement de son client : c'est désormais interdit (`cabinets.md`, « Le cabinet hors des établissements de son client (décision du 07/12/2026) »).
- **Ce que les assertions deviennent** : le même compte qui tape l'adresse du panneau d'un établissement de son client reçoit `page.introuvable` (« Page introuvable. », HTTP 404) ; ce qu'il lisait se lit dans le dossier du client, espace du cabinet (« Ventes et achats »), au module 14.
- **Assertions** (9) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ AccesDuCollaborateurChezLeClientTest::collaborateurDUnClient() → TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ AccesDuCollaborateurChezLeClientTest::collaborateurDUnClient() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ AccesDuCollaborateurChezLeClientTest::collaborateurDUnClient() → TestCase::ouvrirUneSociete()
4. $this->assertTrue($collaborateur->fresh()->peutOuvrir($magasin))
5. $this->assertTrue($cabinet->fresh()->estUnCabinetVerifie())
6. $this->assertTrue($collaborateur->fresh()->peutOuvrir($magasin))
7. $this->assertTrue($cabinet->fresh()->estUnCabinetVerifie())
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_collaborateur_ouvre_un_magasin_du_client_par_son_url`

- **Ligne** : 282
- **Sort** : retirer
- **Module** : 14
- **Clé** : —
- **Données de départ** : aides : `collaborateurDUnClient()`, `ouvrirUneSociete()`, `lierLeCabinet()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($collaborateur)`.
- **Geste** : `$this->lierLeCabinet($cabinet, $nonConfie)` ; `$this->get("/app/{$nonConfie->uuid}")`.
- **Raison du retrait** : le test vérifie qu'un compte d'un cabinet lié, ou l'expert-comptable déclaré, ouvre le panneau d'un établissement de son client : c'est désormais interdit (`cabinets.md`, « Le cabinet hors des établissements de son client (décision du 07/12/2026) »).
- **Ce que les assertions deviennent** : le même compte qui tape l'adresse du panneau d'un établissement de son client reçoit `page.introuvable` (« Page introuvable. », HTTP 404) ; ce qu'il lisait se lit dans le dossier du client, espace du cabinet (« Ventes et achats »), au module 14.
- **Assertions** (8) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ AccesDuCollaborateurChezLeClientTest::collaborateurDUnClient() → TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ AccesDuCollaborateurChezLeClientTest::collaborateurDUnClient() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ AccesDuCollaborateurChezLeClientTest::collaborateurDUnClient() → TestCase::ouvrirUneSociete()
4. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
5. ->assertOk()
6. ->assertNotFound()
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_fin_de_session_d_un_collaborateur_s_inscrit_dans_les_magasins_du_client_qu_il_a_ouverts`

- **Ligne** : 292
- **Sort** : retirer
- **Module** : 14
- **Clé** : —
- **Données de départ** : aides : `collaborateurDUnClient()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($collaborateur)`.
- **Geste** : `$this->post(Filament::getPanel('app')->getLogoutUrl())` ; `app(TenantContext::class)`.
- **Raison du retrait** : le test vérifie qu'un compte d'un cabinet lié, ou l'expert-comptable déclaré, ouvre le panneau d'un établissement de son client : c'est désormais interdit (`cabinets.md`, « Le cabinet hors des établissements de son client (décision du 07/12/2026) »).
- **Ce que les assertions deviennent** : le même compte qui tape l'adresse du panneau d'un établissement de son client reçoit `page.introuvable` (« Page introuvable. », HTTP 404) ; ce qu'il lisait se lit dans le dossier du client, espace du cabinet (« Ventes et achats »), au module 14.
- **Assertions** (8) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ AccesDuCollaborateurChezLeClientTest::collaborateurDUnClient() → TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ AccesDuCollaborateurChezLeClientTest::collaborateurDUnClient() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ AccesDuCollaborateurChezLeClientTest::collaborateurDUnClient() → TestCase::ouvrirUneSociete()
4. ->assertOk()
5. $this->assertCount(1, $fin)
6. $this->assertSame($collaborateur->id, $fin->sole()->contenuSigne()['operateur']['id'])
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_cloche_d_un_collaborateur_ne_recoit_jamais_d_alerte_de_stock_du_client`

- **Ligne** : 304
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `ouvrirUnCabinet()`, `ouvrirUneSociete()`, `lierLeCabinet()`, `collaborateur()`, `proprietaireDuCabinet()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->lierLeCabinet($cabinet, $magasin, [...PermissionRegistry::parDefautDuCabinet(TypeDActivite::Commerce), PermissionRegistry::PRODUIT_CREATE])` ; `app(DestinatairesDesAlertes::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
  - A8 : aucun compte d'un cabinet n'ouvre un établissement du client ; il lit dans le dossier du client (`cabinets.md`, 07/12/2026).
- **Assertions** (7) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
4. $this->assertNotContains($collaborateur->id, $destinataires)
5. $this->assertNotContains($this->proprietaireDuCabinet($cabinet)->id, $destinataires)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
