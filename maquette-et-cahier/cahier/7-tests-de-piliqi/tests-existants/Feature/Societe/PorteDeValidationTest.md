# `tests/Feature/Societe/PorteDeValidationTest.php`

- **Sort du fichier** : adapter
- **Module** : 2 (8)
- **Objet** : Inscription, vérification de la société et connexion du propriétaire.
- **Tests** : 8 ; **assertions** (développées dans les aides) : 61 ; sorts : adapter 7, garder 1

## `test_une_societe_a_verifier_n_emet_ni_ticket_ni_facture_ni_avoir_ni_devis_numerote`

- **Ligne** : 54
- **Sort** : adapter
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : fabriques : `Client`, `Client (professionnel)` ; aides : `magasinDUneSocieteAVerifier()`, `produit()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `REFUS`.
- **Geste** : `app(CreerFactureAction::class)` ; `->handle(self::auteur(), Client::factory()->create(), [['produit_id' => $produit->id, 'quantite' => 1]])` ; `->handle(self::auteur(), Client::factory()->professionnel()->create(), [['produit_id' => $produit->id, 'quantite' => 1]])` ; `app(CreerDevisAction::class)` ; `app(EmettreFactureAction::class)` ; `->handle(self::auteur(), $ticket)` ; `->handle(self::auteur(), $facture)` ; `app(EmettreDevisAction::class)` ….
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (12) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ PorteDeValidationTest::magasinDUneSocieteAVerifier() → TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => app(EmettreFactureAction::class)->handle(self::auteur(), $ticket), VenteNonAutoriseeException::class, self::REFUS)
3. $this->assertThrows(fn () => app(EmettreFactureAction::class)->handle(self::auteur(), $facture), VenteNonAutoriseeException::class, self::REFUS)
4. $this->assertThrows(fn () => app(EmettreDevisAction::class)->handle(self::auteur(), $devis), VenteNonAutoriseeException::class, self::REFUS)
5. $this->assertSame([StatutFacture::Brouillon, StatutFacture::Brouillon], [$ticket->fresh()->statut, $facture->fresh()->statut])
6. $this->assertSame([StatutDevis::Brouillon, null], [$devis->fresh()->statut, $devis->fresh()->numero])
7. $this->assertFalse(SequenceDocument::query()->where('magasin_id', $magasin->id)->exists())
8. $this->assertSame(0, EnregistrementFiscal::query()->where('chaine', '!=', ChaineFiscale::Evenement->value)->count())
9. $this->assertFalse($this->proprietaireDe($magasin)->can(PermissionRegistry::AVOIR_CREER))
10. $this->assertFalse($this->proprietaireDe($magasin)->can(PermissionRegistry::FACTURE_EMETTRE))
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_societe_a_verifier_n_enregistre_aucun_paiement_et_n_ecrit_a_aucun_client`

- **Ligne** : 74
- **Sort** : adapter
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : fabriques : `Client` ; aides : `magasinDUneSocieteAVerifier()`, `produit()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `REFUS`.
- **Geste** : `app(CreerDevisAction::class)` ; `->handle(self::auteur(), Client::factory()->create(['email' => 'client@example.test']), [['produit_id' => $this->produit()->id, 'quantite' => 1]])` ; `app(EnvoyerDocumentAction::class)` ; `->handle($proprietaire, $devis, 'client@example.test', null)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ PorteDeValidationTest::magasinDUneSocieteAVerifier() → TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => app(EnvoyerDocumentAction::class)->handle($proprietaire, $devis, 'client@example.test', null), VenteNonAutoriseeException::class, self::REFUS)
3. $this->assertFalse($proprietaire->can(PermissionRegistry::PAIEMENT_CREER))
4. $this->assertFalse($proprietaire->can(PermissionRegistry::DEVIS_ENVOYER))
5. $this->assertSame(0, EnvoiDocument::query()->count())
6. Mail::assertNothingSent()
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_societe_a_verifier_se_configure_catalogue_equipe_parametres_et_achats`

- **Ligne** : 95
- **Sort** : adapter
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : fabriques : `Client`, `Service`, `Fournisseur` ; aides : `magasinDUneSocieteAVerifier()`, `proprietaireDe()`, `membre()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($proprietaire)`.
- **Geste** : `app(ValiderFactureAchatAction::class)` ; `->handle(self::auteur(), app(CreerFactureAchatAction::class)->handle(self::auteur(), Fournisseur::factory()->create(), [[ 'produit' => ['nom' => 'Câb…` ; `app(CreerFactureAchatAction::class)` ; `->handle(self::auteur(), Fournisseur::factory()->create(), [[ 'produit' => ['nom' => 'Câble USB-C', 'reference' => 'CBL-USBC', 'prix_vente_ttc' => 10…` ; `app(CreerFactureAction::class)` ; `->handle($this->responsableDeTest($magasin), $client, [['service_id' => $service->id, 'prix_unitaire_ttc' => 30, 'taux_tva' => 20, 'quantite' => 1]])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (12) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ PorteDeValidationTest::magasinDUneSocieteAVerifier() → TestCase::ouvrirUneSociete()
2. $this->assertSame(3, Produit::query()->sole()->stock_quantite)
3. $this->assertSame(StatutFactureAchat::Validee, $achat->fresh()->statut)
4. $this->assertTrue($vendeur->peutOuvrir($magasin))
5. $this->assertSame(45, $magasin->fresh()->delai_paiement_jours)
6. $this->assertSame(StatutFacture::Brouillon, $brouillon->fresh()->statut)
7. $this->assertTrue($vendeur->can(PermissionRegistry::FACTURE_CREATE))
8. $this->assertTrue($this->responsableDeTest($magasin)->can(PermissionRegistry::VENTE_REMISES_ET_PRIX))
9. $this->assertFalse($proprietaire->can(PermissionRegistry::FACTURE_CREATE))
10. $this->assertTrue($proprietaire->can(PermissionRegistry::PRODUIT_CREATE))
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_registre_refuse_toute_vente_d_un_magasin_dont_la_societe_n_est_pas_validee`

- **Ligne** : 129
- **Sort** : adapter
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : aides : `magasinDUneSocieteAVerifier()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `REFUS`.
- **Geste** : `DB::transaction(fn () => $registre->enregistrerVente('ticket', 1200, ['numero' => 'TK-X-2026-000001']))` ; `DB::transaction(fn () => $registre->enregistrer(ChaineFiscale::Encaissement, 'paiement', ['montant' => 1200]))` ; `DB::transaction(fn () => $registre->journaliser(CodeEvenement::ExportDeDonnees))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ PorteDeValidationTest::magasinDUneSocieteAVerifier() → TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => $operateur->pendantLeSysteme(fn () => DB::transaction(fn () => $registre->enregistrerVente('ticket', 1200, ['numero' => 'TK-X-2026-000001']))), VenteNonAutoriseeException::class, self::REFUS)
3. $this->assertThrows(fn () => $operateur->pendantLeSysteme(fn () => DB::transaction(fn () => $registre->enregistrer(ChaineFiscale::Encaissement, 'paiement', ['montant' => 1200]))), VenteNonAutoriseeException::class, self::REFUS)
4. $this->assertSame([ChaineFiscale::Evenement, ChaineFiscale::Evenement], EnregistrementFiscal::query()->orderBy('id')->pluck('chaine')->all())
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_magasin_dont_l_etablissement_n_est_pas_verifie_ne_vend_pas`

- **Ligne** : 146
- **Sort** : adapter
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : fabriques : `Client` ; aides : `ouvrirUneSociete()`, `produit()` ; horloge : `$this->travelTo(self::aParis('2026-10-05 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerFactureAction::class)` ; `->handle(self::auteur(), Client::factory()->create(), [['produit_id' => $this->produit()->id, 'quantite' => 1]])` ; `app(EmettreFactureAction::class)` ; `->handle(self::auteur(), $ticket)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A6 : le propriétaire vend là où il a coché « Je vends moi-même ici », le refus reste ailleurs (`comptes-et-equipe.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => app(EmettreFactureAction::class)->handle(self::auteur(), $ticket), VenteNonAutoriseeException::class, "L'établissement de ce magasin (SIRET {$magasin->siret}) n'est pas encore confirmé par le répertoire Sirene de l'INSEE : aucune vente avant sa confirmation.",)
3. $this->assertSame(StatutFacture::Brouillon, $ticket->fresh()->statut)
4. $this->assertSame('TK-MABOUT-2026-000001', app(EmettreFactureAction::class)->handle(self::auteur(), $ticket)->numero)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_siren_ne_change_jamais_ni_avant_ni_apres_la_validation`

- **Ligne** : 170
- **Sort** : adapter
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : aides : `magasinDUneSocieteAVerifier()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ PorteDeValidationTest::magasinDUneSocieteAVerifier() → TestCase::ouvrirUneSociete()
2. $this->assertThrows($changer, LogicException::class, 'Le SIREN d\'une société ne change jamais')
3. $this->assertThrows($changer, LogicException::class, 'Le SIREN d\'une société ne change jamais')
4. $this->assertSame($siren, $societe->fresh()->siren)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_societe_n_est_jamais_a_la_fois_validee_et_close`

- **Ligne** : 185
- **Sort** : garder
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : fabriques : `Societe (validee)` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (5) :

~~~~~
1. $this->assertThrows(fn () => $societe->forceFill(['close_le' => now(), 'motif_cloture' => MotifCloture::Refus])->save(), LogicException::class, 'Une société n\'est jamais à la fois validée et close.')
2. $this->assertNull($societe->fresh()->close_le)
3. $this->assertThrows(fn () => Societe::factory()->validee()->create(['close_le' => now(), 'motif_cloture' => MotifCloture::Refus]), LogicException::class, 'Une société n\'est jamais à la fois validée et close.')
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_aucun_pdf_d_un_magasin_ne_se_telecharge_avant_la_validation`

- **Ligne** : 200
- **Sort** : adapter
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : fabriques : `Client` ; aides : `magasinDUneSocieteAVerifier()`, `produit()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `REFUS`.
- **Geste** : `app(CreerFactureAction::class)` ; `->handle(self::auteur(), Client::factory()->create(), [['produit_id' => $produit->id, 'quantite' => 1]])` ; `app(CreerDevisAction::class)` ; `app(FacturePdfGenerator::class)` ; `app(DevisPdfGenerator::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ PorteDeValidationTest::magasinDUneSocieteAVerifier() → TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => app(FacturePdfGenerator::class)->generer($brouillon), VenteNonAutoriseeException::class, self::REFUS)
3. $this->assertThrows(fn () => app(DevisPdfGenerator::class)->generer($devis), VenteNonAutoriseeException::class, self::REFUS)
4. $this->assertThrows(fn () => app(FacturePdfGenerator::class)->html($brouillon), VenteNonAutoriseeException::class, self::REFUS)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
