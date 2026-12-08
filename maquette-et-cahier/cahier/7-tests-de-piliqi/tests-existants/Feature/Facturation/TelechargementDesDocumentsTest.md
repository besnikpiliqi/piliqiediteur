# `tests/Feature/Facturation/TelechargementDesDocumentsTest.php`

- **Sort du fichier** : adapter
- **Module** : 11 (26)
- **Objet** : Téléchargement des documents par période.
- **Tests** : 26 ; **assertions** (développées dans les aides) : 328 ; sorts : adapter 26

## `test_le_proprietaire_trouve_chaque_type_de_la_periode_dans_le_calendrier_du_magasin`

- **Ligne** : 125
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `membre()`, `remplir()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-03-09 09:00:00'))` ; `$this->travelTo(self::aParis('2026-03-10 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(AvoirFournisseur::class, $this->documents['avoirFournisseur']) ⟵ setUp() → TelechargementDesDocumentsTest::remplir()
3. $this->assertInstanceOf(Facture::class, $this->documents['ticket']) ⟵ setUp() → TelechargementDesDocumentsTest::remplir()
4. $this->assertInstanceOf(Avoir::class, $this->documents['avoir']) ⟵ setUp() → TelechargementDesDocumentsTest::remplir()
5. $this->assertInstanceOf(ClotureCaisse::class, $this->documents['cloture']) ⟵ setUp() → TelechargementDesDocumentsTest::remplir()
6. $this->assertSame([['ventes', $this->documents['ticket']->numero, '2026-03-09', 'Client comptoir', 1800], ['ventes', $this->documents['facture']->numero, '2026-03-09', 'Hôtel des Pins', 4233], ['avoirs', $this->documents['avoir']->numero, '2026-03-09', 'Client comptoir', 1800], ['achats', $this->documents['achatAvecPiece']->numero, '2026-03-02', 'Grossiste du Nord', 15165], ['achats', $this->documents['achatSansPiece']->numero, '2026-03-05', 'Grossiste du Nord', 3000], ['achats', $this->documents['achatApi']->numero, '2026-03-09', 'Grossiste du Nord', 1200], ['avoirs-fournisseur', $this->documents['avoirFournisseur']->numero, '2026-03-09', 'Grossiste du Nord', 600], ['clotures', $this->documents['cloture']->numero, '2026-03-09', null, 0], ['encaissements', 'Encaissements 2026-03', '2026-03-31', null, 3800],], array_map(fn (DocumentTrouve $document): array => [$document->type->value, $document->numero, $document->jour, $document->tiers, $document->ttc], $trouves))
7. $this->assertSame([SourceFactureAchat::Manuelle->getLabel(), SourceFactureAchat::Manuelle->getLabel(), SourceFactureAchat::Api->getLabel()], array_values(array_map(fn (DocumentTrouve $document): ?string => $document->origine, array_filter($trouves, fn (DocumentTrouve $document): bool => $document->type === TypeDeDocumentTelechargeable::FacturesAchat))))
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_origine_des_achats_et_la_periode_choisissent_les_documents`

- **Ligne** : 143
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `membre()`, `remplir()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-03-09 09:00:00'))` ; `$this->travelTo(self::aParis('2026-03-10 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(DocumentsDeLaPeriode::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (11) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(AvoirFournisseur::class, $this->documents['avoirFournisseur']) ⟵ setUp() → TelechargementDesDocumentsTest::remplir()
3. $this->assertInstanceOf(Facture::class, $this->documents['ticket']) ⟵ setUp() → TelechargementDesDocumentsTest::remplir()
4. $this->assertInstanceOf(Avoir::class, $this->documents['avoir']) ⟵ setUp() → TelechargementDesDocumentsTest::remplir()
5. $this->assertInstanceOf(ClotureCaisse::class, $this->documents['cloture']) ⟵ setUp() → TelechargementDesDocumentsTest::remplir()
6. $this->assertSame([$this->documents['achatAvecPiece']->numero, $this->documents['achatSansPiece']->numero, $this->documents['avoirFournisseur']->numero], $numeros($this->trouver($proprietaire, $achats, OrigineDesAchats::SaisieManuelle)),)
7. $this->assertSame([$this->documents['achatApi']->numero], $numeros($this->trouver($proprietaire, $achats, OrigineDesAchats::ReceptionAutomatique)))
8. $this->assertSame([$this->documents['achatFevrier']->numero], $numeros(app(DocumentsDeLaPeriode::class)->trouver($proprietaire, [$this->magasin], '2026-02-01', '2026-02-28', $achats, OrigineDesAchats::Toutes)),)
9. $this->assertSame([$this->documents['achatSansPiece']->numero], $numeros(app(DocumentsDeLaPeriode::class)->trouver($proprietaire, [$this->magasin], '2026-03-03', '2026-03-05', $achats, OrigineDesAchats::Toutes)),)
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_vendeur_autorise_ne_recoit_que_les_types_qu_il_voit_et_ses_propres_documents`

- **Ligne** : 164
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `membre()`, `remplir()` ; horloge : `$this->travelTo(self::aParis('2026-03-09 09:00:00'))` ; `$this->travelTo(self::aParis('2026-03-10 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(AvoirFournisseur::class, $this->documents['avoirFournisseur']) ⟵ setUp() → TelechargementDesDocumentsTest::remplir()
3. $this->assertInstanceOf(Facture::class, $this->documents['ticket']) ⟵ setUp() → TelechargementDesDocumentsTest::remplir()
4. $this->assertInstanceOf(Avoir::class, $this->documents['avoir']) ⟵ setUp() → TelechargementDesDocumentsTest::remplir()
5. $this->assertInstanceOf(ClotureCaisse::class, $this->documents['cloture']) ⟵ setUp() → TelechargementDesDocumentsTest::remplir()
6. $this->assertSame([TypeDeDocumentTelechargeable::Ventes, TypeDeDocumentTelechargeable::Encaissements], $documents->typesVisibles($vendeur, $this->magasin))
7. $this->assertSame([['ventes', $this->documents['ticket']->numero, 1800], ['encaissements', 'Encaissements 2026-03', 1800]], array_map(fn (DocumentTrouve $document): array => [$document->type->value, $document->numero, $document->ttc], $this->trouver($vendeur)),)
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_seul_le_proprietaire_a_l_autorisation_d_office_et_la_coche_compte_par_compte`

- **Ligne** : 176
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `membre()`, `remplir()`, `proprietaireDe()`, `administrateur()` ; horloge : `$this->travelTo(self::aParis('2026-03-09 09:00:00'))` ; `$this->travelTo(self::aParis('2026-03-10 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ModifierMembreAction::class)` ; `->handle($this->responsable, $this->vendeur, RoleMagasin::Vendeur, [...RoleMagasin::Vendeur->permissionsParDefaut($this->magasin->societe->type_activ…` ; `->handle($proprietaire, $this->responsable, RoleMagasin::Responsable, [PermissionRegistry::DOCUMENTS_TELECHARGER])` ; `->handle($this->responsable, $vendeur, RoleMagasin::Vendeur, [PermissionRegistry::FACTURE_VIEW])` ; `->handle($proprietaire, $this->responsable, RoleMagasin::Responsable, [PermissionRegistry::FACTURE_VIEW])` ; `->handle($proprietaire, $this->responsable, RoleMagasin::Responsable, [])` ; `app(DocumentsDeLaPeriode::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (16) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(AvoirFournisseur::class, $this->documents['avoirFournisseur']) ⟵ setUp() → TelechargementDesDocumentsTest::remplir()
3. $this->assertInstanceOf(Facture::class, $this->documents['ticket']) ⟵ setUp() → TelechargementDesDocumentsTest::remplir()
4. $this->assertInstanceOf(Avoir::class, $this->documents['avoir']) ⟵ setUp() → TelechargementDesDocumentsTest::remplir()
5. $this->assertInstanceOf(ClotureCaisse::class, $this->documents['cloture']) ⟵ setUp() → TelechargementDesDocumentsTest::remplir()
6. $this->assertSame([true, false, false, false], [$documents->peutTelechargerDans($proprietaire, $this->magasin), $documents->peutTelechargerDans($this->responsable, $this->magasin), $documents->peutTelechargerDans($this->vendeur, $this->magasin), $documents->peutTelechargerDans($administrateur, $this->magasin),])
7. $this->assertNotContains(PermissionRegistry::DOCUMENTS_TELECHARGER, RoleMagasin::Vendeur->permissionsParDefaut($this->magasin->societe->type_activite))
8. $this->assertNotContains(PermissionRegistry::DOCUMENTS_TELECHARGER, PermissionRegistry::modeleDeLAdministrateur($this->magasin->societe->type_activite))
9. $this->assertThrows(fn () => app(ModifierMembreAction::class)->handle($this->responsable, $this->vendeur, RoleMagasin::Vendeur, [...RoleMagasin::Vendeur->permissionsParDefaut($this->magasin->societe->type_activite), PermissionRegistry::DOCUMENTS_TELECHARGER]), LogicException::class, PorteeDesDroits::REFUS_AU_DELA,)
10. $this->assertTrue($documents->peutTelechargerDans($this->responsable->refresh(), $this->magasin))
11. $this->assertTrue($documents->peutTelechargerDans($vendeur, $this->magasin))
12. $this->assertEqualsCanonicalizing([PermissionRegistry::DOCUMENTS_TELECHARGER, PermissionRegistry::FACTURE_VIEW], $vendeur->refresh()->autorisationsDans($this->magasin))
13. $this->assertThrows(fn () => app(ModifierMembreAction::class)->handle($proprietaire, $this->responsable, RoleMagasin::Responsable, [PermissionRegistry::FACTURE_VIEW]), LogicException::class, AffectationsDesMembres::MESSAGE_RESPONSABLE_SANS_CASE,)
14. $this->assertFalse(app(DocumentsDeLaPeriode::class)->peutTelechargerDans($this->responsable->refresh(), $this->magasin))
15. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
16. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_magasin_en_lecture_seule_se_telecharge_et_une_societe_non_validee_n_a_aucun_document_reel`

- **Ligne** : 215
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `membre()`, `remplir()`, `proprietaireDe()`, `inscrireUneSociete()`, `creerLeMagasinDuSiege()` ; horloge : `$this->travelTo(self::aParis('2026-03-09 09:00:00'))` ; `$this->travelTo(self::aParis('2026-03-10 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(FermerMagasinAction::class)` ; `->handle($proprietaire, $this->magasin, MotifFermeture::Temporaire, 'password')` ; `$this->creerLeMagasinDuSiege($inscrite)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (12) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(AvoirFournisseur::class, $this->documents['avoirFournisseur']) ⟵ setUp() → TelechargementDesDocumentsTest::remplir()
3. $this->assertInstanceOf(Facture::class, $this->documents['ticket']) ⟵ setUp() → TelechargementDesDocumentsTest::remplir()
4. $this->assertInstanceOf(Avoir::class, $this->documents['avoir']) ⟵ setUp() → TelechargementDesDocumentsTest::remplir()
5. $this->assertInstanceOf(ClotureCaisse::class, $this->documents['cloture']) ⟵ setUp() → TelechargementDesDocumentsTest::remplir()
6. $this->assertTrue($documents->peutTelechargerDans($proprietaire, $this->magasin->refresh()))
7. $this->assertSame($avant, array_values(array_intersect(array_map(fn (DocumentTrouve $document): string => $document->cle(), $apres), $avant)))
8. $this->assertSame([['clotures', '2026-03-10']], array_values(array_map(fn (DocumentTrouve $document): array => [$document->type->value, $document->jour], array_filter($apres, fn (DocumentTrouve $document): bool => ! in_array($document->cle(), $avant, true)))))
9. $this->assertFalse($documents->peutTelechargerDans($inscrite->proprietaire, $reel))
10. $this->assertSame([], $documents->magasinsDeLaSociete($inscrite->proprietaire, $inscrite)->all())
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_recapitulatif_csv_reprend_chaque_taux_tel_qu_enregistre_et_ce_qui_reste_du_a_la_fin_de_la_periode`

- **Ligne** : 233
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `membre()`, `remplir()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-03-09 09:00:00'))` ; `$this->travelTo(self::aParis('2026-03-10 10:00:00'))` ; comptes : ceux des aides, ou aucun ; constantes lues : `SANS_CHARGE`.
- **Geste** : `app(RecapitulatifDesDocuments::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (17) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(AvoirFournisseur::class, $this->documents['avoirFournisseur']) ⟵ setUp() → TelechargementDesDocumentsTest::remplir()
3. $this->assertInstanceOf(Facture::class, $this->documents['ticket']) ⟵ setUp() → TelechargementDesDocumentsTest::remplir()
4. $this->assertInstanceOf(Avoir::class, $this->documents['avoir']) ⟵ setUp() → TelechargementDesDocumentsTest::remplir()
5. $this->assertInstanceOf(ClotureCaisse::class, $this->documents['cloture']) ⟵ setUp() → TelechargementDesDocumentsTest::remplir()
6. $this->assertStringStartsWith("\xEF\xBB\xBF", $csv)
7. $this->assertSame(implode(';', RecapitulatifDesDocuments::COLONNES), $lignes[0])
8. $this->assertContains("Vente;Boutique du Port (PORT);{$facture->numero};09/03/2026;Hôtel des Pins;{$facture->client_siret};;;;20;30,00;6,00;36,00;20,00;22,33".self::SANS_CHARGE, $lignes)
9. $this->assertContains("Vente;Boutique du Port (PORT);{$facture->numero};09/03/2026;Hôtel des Pins;{$facture->client_siret};;;;5,5;6,00;0,33;6,33;;".self::SANS_CHARGE, $lignes)
10. $this->assertContains("Facture d'achat;Boutique du Port (PORT);{$achat->numero};02/03/2026;Grossiste du Nord;;Saisie manuelle;;;20;100,00;20,00;120,00;;".self::SANS_CHARGE, $lignes)
11. $this->assertContains("Facture d'achat;Boutique du Port (PORT);{$achat->numero};02/03/2026;Grossiste du Nord;;Saisie manuelle;;;5,5;30,00;1,65;31,65;;".self::SANS_CHARGE, $lignes)
12. $this->assertContains("Facture d'achat;Boutique du Port (PORT);{$sansPiece->numero};05/03/2026;Grossiste du Nord;;Saisie manuelle;Manquante;;20;25,00;5,00;30,00;;".self::SANS_CHARGE, $lignes)
13. $this->assertContains("Clôture du jour;Boutique du Port (PORT);{$cloture};09/03/2026;;;;;;20;0,00;0,00;0,00;;".self::SANS_CHARGE, $lignes)
14. $this->assertContains('Relevé des encaissements;Boutique du Port (PORT);Encaissements 2026-03;31/03/2026;;;;;Espèces;;;;18,00;;'.self::SANS_CHARGE, $lignes)
15. $this->assertContains('Relevé des encaissements;Boutique du Port (PORT);Encaissements 2026-03;31/03/2026;;;;;Virement;;;;20,00;;'.self::SANS_CHARGE, $lignes)
16. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
17. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_cloture_d_une_journee_sans_operation_tient_une_ligne_a_zero_sans_taux`

- **Ligne** : 260
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `membre()`, `remplir()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-03-09 09:00:00'))` ; `$this->travelTo(self::aParis('2026-03-10 10:00:00'))` ; comptes : ceux des aides, ou aucun ; constantes lues : `SANS_CHARGE`.
- **Geste** : `app(FermerMagasinAction::class)` ; `->handle($proprietaire, $this->magasin, MotifFermeture::Temporaire, 'password')` ; `app(TenantContext::class)` ; `app(RecapitulatifDesDocuments::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(AvoirFournisseur::class, $this->documents['avoirFournisseur']) ⟵ setUp() → TelechargementDesDocumentsTest::remplir()
3. $this->assertInstanceOf(Facture::class, $this->documents['ticket']) ⟵ setUp() → TelechargementDesDocumentsTest::remplir()
4. $this->assertInstanceOf(Avoir::class, $this->documents['avoir']) ⟵ setUp() → TelechargementDesDocumentsTest::remplir()
5. $this->assertInstanceOf(ClotureCaisse::class, $this->documents['cloture']) ⟵ setUp() → TelechargementDesDocumentsTest::remplir()
6. $this->assertContains("Clôture du jour;Boutique du Port (PORT);{$numero};10/03/2026;;;;;;;0,00;0,00;0,00;;".self::SANS_CHARGE, $lignes)
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_nom_qui_commence_comme_une_formule_s_ecrit_desamorce_dans_le_csv`

- **Ligne** : 272
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : préparation : setUp ; fabriques : `Client (professionnel)` ; aides : `ouvrirUneSociete()`, `membre()`, `remplir()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-03-09 09:00:00'))` ; `$this->travelTo(self::aParis('2026-03-10 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `app(EmettreFactureAction::class)` ; `->handle( $this->responsable, app(CreerFactureAction::class)->handle($this->responsable, Client::factory()->professionnel()->create(['nom' => '=HYPER…` ; `app(CreerFactureAction::class)` ; `->handle($this->responsable, Client::factory()->professionnel()->create(['nom' => '=HYPERLIEN("x")']), [['produit_id' => Produit::query()->where('ref…` ; `app(RecapitulatifDesDocuments::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(AvoirFournisseur::class, $this->documents['avoirFournisseur']) ⟵ setUp() → TelechargementDesDocumentsTest::remplir()
3. $this->assertInstanceOf(Facture::class, $this->documents['ticket']) ⟵ setUp() → TelechargementDesDocumentsTest::remplir()
4. $this->assertInstanceOf(Avoir::class, $this->documents['avoir']) ⟵ setUp() → TelechargementDesDocumentsTest::remplir()
5. $this->assertInstanceOf(ClotureCaisse::class, $this->documents['cloture']) ⟵ setUp() → TelechargementDesDocumentsTest::remplir()
6. $this->assertSame(["'=HYPERLIEN(\"x\")"], array_unique(array_column($lignes, 4)))
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_zip_range_chaque_document_par_type_et_par_mois_avec_les_pieces_telles_que_deposees`

- **Ligne** : 286
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `membre()`, `remplir()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-03-09 09:00:00'))` ; `$this->travelTo(self::aParis('2026-03-10 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->demander($this->proprietaireDe($this->magasin), FormatDuTelechargement::Zip)` ; `$this->lireLeZip($telechargement)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (20) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(AvoirFournisseur::class, $this->documents['avoirFournisseur']) ⟵ setUp() → TelechargementDesDocumentsTest::remplir()
3. $this->assertInstanceOf(Facture::class, $this->documents['ticket']) ⟵ setUp() → TelechargementDesDocumentsTest::remplir()
4. $this->assertInstanceOf(Avoir::class, $this->documents['avoir']) ⟵ setUp() → TelechargementDesDocumentsTest::remplir()
5. $this->assertInstanceOf(ClotureCaisse::class, $this->documents['cloture']) ⟵ setUp() → TelechargementDesDocumentsTest::remplir()
6. $this->assertSame(StatutDuTelechargement::Pret, $telechargement->statut)
7. $this->assertTrue($zip->open($chemin)) ⟵ TelechargementDesDocumentsTest::lireLeZip()
8. $this->assertEqualsCanonicalizing(["ventes/2026-03/{$this->documents['ticket']->numero}.pdf", "ventes/2026-03/{$this->documents['facture']->numero}.pdf", "avoirs/2026-03/{$this->documents['avoir']->numero}.pdf", "achats/2026-03/{$achat} - Facture F-812.pdf", "achats/2026-03/{$sansPiece} - saisie PILIQI.pdf", "achats/2026-03/{$this->documents['achatApi']->numero} - saisie PILIQI.pdf", "avoirs-fournisseur/2026-03/{$this->documents['avoirFournisseur']->numero} - saisie PILIQI.pdf", "clotures/2026-03/{$this->documents['cloture']->numero}.pdf", 'encaissements/2026-03/encaissements-PORT-2026-03.pdf',], array_keys($fichiers))
9. $this->assertSame(FichiersDeTest::pdf(), $fichiers["achats/2026-03/{$achat} - Facture F-812.pdf"])
10. $this->assertStringStartsWith('%PDF-', $contenu, $nom)
11. $this->assertStringContainsString('Clôture du jour (ticket Z) | '.$this->documents['cloture']->numero.' | Journée du 09/03/2026', $cloture)
12. $this->assertStringContainsString('Net des ventes aux particuliers (base de l\'e-reporting) | 0,00 € | 0,00 € | 0,00 €', $cloture)
13. $this->assertStringContainsString('dont TVA à 5,5 % | 6,00 € | 0,33 € | 6,33 €', $cloture)
14. $this->assertStringContainsString('Relevé des encaissements | Mars 2026 | Du 01/03/2026 au 31/03/2026', $releve)
15. $this->assertStringContainsString('Espèces | 1 | 0 | 18,00 € | Virement | 1 | 0 | 20,00 € | Total encaissé | 38,00 €', $releve)
16. $this->assertStringStartsWith(FicheDeSaisiePdfGenerator::MARQUE_FACTURE.' | Boutique du Port', $fiche)
17. $this->assertStringContainsString('Facture du 05/03/2026 | Saisie manuelle | FOURNISSEUR | Grossiste du Nord', $fiche)
18. $this->assertStringContainsString('Total TTC | 30,00 €', $fiche)
19. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
20. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_zip_nomme_chaque_piece_par_l_extension_de_son_type_et_saute_une_piece_bloquee`

- **Ligne** : 333
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `membre()`, `remplir()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-03-09 09:00:00'))` ; `$this->travelTo(self::aParis('2026-03-10 10:00:00'))` ; `$this->travelTo(self::aParis('2026-03-11 10:00:01'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `app(JoindreDesPiecesAction::class)` ; `->handle($this->responsable, $achat, [new PieceDeposee('Bon de livraison.bat', $bon)])` ; `$this->lireLeZip($this->demander($proprietaire, FormatDuTelechargement::Zip))` ; `$this->demander($proprietaire, FormatDuTelechargement::Zip)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (17) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(AvoirFournisseur::class, $this->documents['avoirFournisseur']) ⟵ setUp() → TelechargementDesDocumentsTest::remplir()
3. $this->assertInstanceOf(Facture::class, $this->documents['ticket']) ⟵ setUp() → TelechargementDesDocumentsTest::remplir()
4. $this->assertInstanceOf(Avoir::class, $this->documents['avoir']) ⟵ setUp() → TelechargementDesDocumentsTest::remplir()
5. $this->assertInstanceOf(ClotureCaisse::class, $this->documents['cloture']) ⟵ setUp() → TelechargementDesDocumentsTest::remplir()
6. $this->assertTrue($zip->open($chemin)) ⟵ TelechargementDesDocumentsTest::lireLeZip()
7. $this->assertSame(["achats/2026-03/{$achat->numero} - Bon de livraison.pdf"], $pieces)
8. $this->assertSame($bon, $fichiers[$pieces[0]])
9. $this->assertSame($enUtc($attendu), $obtenu === null ? null : $enUtc($obtenu), $message) ⟵ TestCase::assertMemeInstant()
10. $this->assertMemeInstant(self::aParis('2026-03-10 10:00:00'), $bloquee->bloquee_le)
11. $this->assertSame([$proprietaire->id], array_map(fn ($entree): ?int => $entree->auteur_id, $this->entreesDAudit($this->magasin->societe, ActionAuditee::PieceDuFournisseurBloquee)))
12. $this->assertTrue($zip->open($chemin)) ⟵ TelechargementDesDocumentsTest::lireLeZip()
13. $this->assertSame(["achats/2026-03/{$achat->numero} - saisie PILIQI.pdf"], array_values(array_filter(array_keys($fichiers), fn (string $nom): bool => str_starts_with($nom, "achats/2026-03/{$achat->numero} "))),)
14. $this->assertSame(2, PieceDuFournisseur::query()->where('facture_achat_id', $achat->id)->whereNotNull('bloquee_le')->count())
15. Notification::assertSentToTimes($proprietaire, AvisDeLAntivirus::class, 2)
16. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
17. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_antivirus_injoignable_fait_echouer_le_zip_avec_sa_raison`

- **Ligne** : 370
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `membre()`, `remplir()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-03-09 09:00:00'))` ; `$this->travelTo(self::aParis('2026-03-10 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->demander($proprietaire, FormatDuTelechargement::Zip)` ; `$this->demander($proprietaire, FormatDuTelechargement::Csv)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (13) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(AvoirFournisseur::class, $this->documents['avoirFournisseur']) ⟵ setUp() → TelechargementDesDocumentsTest::remplir()
3. $this->assertInstanceOf(Facture::class, $this->documents['ticket']) ⟵ setUp() → TelechargementDesDocumentsTest::remplir()
4. $this->assertInstanceOf(Avoir::class, $this->documents['avoir']) ⟵ setUp() → TelechargementDesDocumentsTest::remplir()
5. $this->assertInstanceOf(ClotureCaisse::class, $this->documents['cloture']) ⟵ setUp() → TelechargementDesDocumentsTest::remplir()
6. $this->fail('La préparation du ZIP échoue quand l\'antivirus ne répond pas.')
7. $this->assertSame([StatutDuTelechargement::Echec, PreparerLeTelechargementDesDocumentsJob::MOTIF_ANTIVIRUS, null], [$echec->statut, $echec->motif_echec, $echec->chemin])
8. $this->assertSame([], Storage::disk(PreparerLeTelechargementDesDocumentsJob::DISQUE)->allFiles())
9. $this->assertSame(0, PieceDuFournisseur::query()->whereNotNull('bloquee_le')->count())
10. Notification::assertSentTo($proprietaire, AvisDuTelechargementDesDocuments::class, fn (AvisDuTelechargementDesDocuments $avis): bool => $avis->telechargement->is($echec))
11. $this->assertSame(StatutDuTelechargement::Pret, $this->demander($proprietaire, FormatDuTelechargement::Csv)->statut)
12. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
13. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_zip_prepare_ne_sert_plus_une_piece_bloquee_depuis_ni_sans_analyse_de_moins_de_24_heures`

- **Ligne** : 409
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `membre()`, `remplir()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-03-09 09:00:00'))` ; `$this->travelTo(self::aParis('2026-03-10 10:00:00'))` ; `$this->travelTo(self::aParis('2026-03-12 12:00:00'))` ; `$this->travelTo(self::aParis('2026-03-11 10:00:01'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->demander($proprietaire, FormatDuTelechargement::Zip)` ; `$this->telechargerEnTantQue($proprietaire, $telechargement->lien())` ; `$this->telechargerEnTantQue($proprietaire, route('filament.app.pieces-du-fournisseur.telecharger', ['tenant' => $this->magasin, 'piece' => $piece->uu…` ; `$this->lireLeZip($redemande)` ; `$this->telechargerEnTantQue($proprietaire, $redemande->lien())` ; `app(TenantContext::class)` ; `app(JoindreDesPiecesAction::class)` ; `->handle($this->responsable, $achat, [new PieceDeposee('Bon de livraison.pdf', $bon)])` ….
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (30) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(AvoirFournisseur::class, $this->documents['avoirFournisseur']) ⟵ setUp() → TelechargementDesDocumentsTest::remplir()
3. $this->assertInstanceOf(Facture::class, $this->documents['ticket']) ⟵ setUp() → TelechargementDesDocumentsTest::remplir()
4. $this->assertInstanceOf(Avoir::class, $this->documents['avoir']) ⟵ setUp() → TelechargementDesDocumentsTest::remplir()
5. $this->assertInstanceOf(ClotureCaisse::class, $this->documents['cloture']) ⟵ setUp() → TelechargementDesDocumentsTest::remplir()
6. $this->assertSame([$piece->id], $telechargement->piecesContenues())
7. ->assertOk()
8. ->assertForbidden()
9. $this->assertNotNull($piece->refresh()->bloquee_le)
10. ->assertForbidden()
11. ->assertSeeText(TelechargerLesDocumentsController::PIECE_BLOQUEE)
12. $this->assertSame([], $redemande->piecesContenues())
13. $this->assertArrayHasKey("achats/2026-03/{$achat->numero} - saisie PILIQI.pdf", $this->lireLeZip($redemande))
14. $this->assertTrue($zip->open($chemin)) ⟵ TelechargementDesDocumentsTest::lireLeZip()
15. ->assertOk()
16. $this->assertSame([$leBon->id], $avecLeBon->piecesContenues())
17. ->assertStatus(503)
18. ->assertHeader('Retry-After', '300')
19. ->assertSeeText(TelechargerUnePieceDuFournisseurController::ANTIVIRUS_INJOIGNABLE)
20. $this->assertNull($leBon->refresh()->bloquee_le)
21. ->assertOk()
22. $this->assertSame($enUtc($attendu), $obtenu === null ? null : $enUtc($obtenu), $message) ⟵ TestCase::assertMemeInstant()
23. $this->assertMemeInstant(self::aParis('2026-03-11 10:00:01'), $leBon->refresh()->analysee_le)
24. ->assertForbidden()
25. ->assertSeeText(TelechargerLesDocumentsController::PIECE_BLOQUEE)
26. $this->assertSame('Pdf.Exploit.Nouveau', $leBon->refresh()->menace)
27. $this->assertSame([$proprietaire->id, $proprietaire->id], array_map(fn ($entree): ?int => $entree->auteur_id, $this->entreesDAudit($this->magasin->societe, ActionAuditee::PieceDuFournisseurBloquee)))
28. Notification::assertSentToTimes($proprietaire, AvisDeLAntivirus::class, 2)
29. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
30. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_preparation_previent_la_personne_et_s_inscrit_au_journal_d_audit_de_la_societe`

- **Ligne** : 455
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `membre()`, `remplir()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-03-09 09:00:00'))` ; `$this->travelTo(self::aParis('2026-03-10 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->demander($proprietaire, FormatDuTelechargement::Csv)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(AvoirFournisseur::class, $this->documents['avoirFournisseur']) ⟵ setUp() → TelechargementDesDocumentsTest::remplir()
3. $this->assertInstanceOf(Facture::class, $this->documents['ticket']) ⟵ setUp() → TelechargementDesDocumentsTest::remplir()
4. $this->assertInstanceOf(Avoir::class, $this->documents['avoir']) ⟵ setUp() → TelechargementDesDocumentsTest::remplir()
5. $this->assertInstanceOf(ClotureCaisse::class, $this->documents['cloture']) ⟵ setUp() → TelechargementDesDocumentsTest::remplir()
6. $this->assertSame([StatutDuTelechargement::Pret, 9], [$telechargement->statut, $telechargement->nombre_documents])
7. Notification::assertSentTo($proprietaire, AvisDuTelechargementDesDocuments::class, fn (AvisDuTelechargementDesDocuments $avis): bool => $avis->telechargement->is($telechargement))
8. $this->assertSame([['au' => '2026-03-31', 'charges_de_la_societe' => false, 'du' => '2026-03-01', 'format' => 'csv', 'magasins' => ['PORT'], 'nombre_documents' => 9, 'origine' => 'toutes', 'piece_manquante_seulement' => false, 'toutes_les_charges' => false, 'types' => ['ventes', 'avoirs', 'achats', 'avoirs-fournisseur', 'clotures', 'encaissements', 'charges'],]], array_map(fn ($entree): array => $entree->nouvelles_valeurs, $this->entreesDAudit($this->magasin->societe, ActionAuditee::DocumentsTelecharges)))
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_lien_ne_sert_que_son_auteur_pendant_sept_jours_puis_s_efface_avec_son_fichier`

- **Ligne** : 478
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `membre()`, `remplir()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-03-09 09:00:00'))` ; `$this->travelTo(self::aParis('2026-03-10 10:00:00'))` ; `$this->travelTo(self::aParis('2026-03-17 09:59:00'))` ; `$this->travelTo(self::aParis('2026-03-17 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->demander($proprietaire, FormatDuTelechargement::Csv)` ; `$this->artisan(EffacerTelechargementsDeDocuments::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (17) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(AvoirFournisseur::class, $this->documents['avoirFournisseur']) ⟵ setUp() → TelechargementDesDocumentsTest::remplir()
3. $this->assertInstanceOf(Facture::class, $this->documents['ticket']) ⟵ setUp() → TelechargementDesDocumentsTest::remplir()
4. $this->assertInstanceOf(Avoir::class, $this->documents['avoir']) ⟵ setUp() → TelechargementDesDocumentsTest::remplir()
5. $this->assertInstanceOf(ClotureCaisse::class, $this->documents['cloture']) ⟵ setUp() → TelechargementDesDocumentsTest::remplir()
6. $this->assertTrue(TelechargementDeDocuments::duLienPour($proprietaire, $telechargement->uuid)->exists())
7. $this->assertFalse(TelechargementDeDocuments::duLienPour($this->responsable, $telechargement->uuid)->exists())
8. $this->assertFalse(TelechargementDeDocuments::duLienPour($proprietaire, 'pas-un-uuid')->exists())
9. $this->assertTrue(Storage::disk(PreparerLeTelechargementDesDocumentsJob::DISQUE)->exists($chemin))
10. ->assertSuccessful()
11. $this->assertFalse($telechargement->refresh()->estExpire())
12. $this->assertTrue($telechargement->estExpire())
13. ->assertSuccessful()
14. $this->assertFalse(TelechargementDeDocuments::query()->withoutGlobalScopes()->whereKey($telechargement->id)->exists())
15. $this->assertFalse(Storage::disk(PreparerLeTelechargementDesDocumentsJob::DISQUE)->exists($chemin))
16. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
17. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_compte_demande_au_plus_dix_telechargements_par_heure`

- **Ligne** : 500
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `membre()`, `remplir()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-03-09 09:00:00'))` ; `$this->travelTo(self::aParis('2026-03-10 10:00:00'))` ; `$this->travelTo(self::aParis('2026-03-10 11:00:01'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->demander($proprietaire, FormatDuTelechargement::Csv)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(AvoirFournisseur::class, $this->documents['avoirFournisseur']) ⟵ setUp() → TelechargementDesDocumentsTest::remplir()
3. $this->assertInstanceOf(Facture::class, $this->documents['ticket']) ⟵ setUp() → TelechargementDesDocumentsTest::remplir()
4. $this->assertInstanceOf(Avoir::class, $this->documents['avoir']) ⟵ setUp() → TelechargementDesDocumentsTest::remplir()
5. $this->assertInstanceOf(ClotureCaisse::class, $this->documents['cloture']) ⟵ setUp() → TelechargementDesDocumentsTest::remplir()
6. $this->assertThrows(fn () => $this->demander($proprietaire, FormatDuTelechargement::Csv), LogicException::class, DemanderLeTelechargementDesDocumentsAction::REFUS_PAR_HEURE)
7. $this->assertSame(StatutDuTelechargement::Pret, $this->demander($proprietaire, FormatDuTelechargement::Csv)->statut)
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_demande_hors_des_droits_est_refusee_et_une_cle_inconnue_n_apporte_rien`

- **Ligne** : 513
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `membre()`, `remplir()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-03-09 09:00:00'))` ; `$this->travelTo(self::aParis('2026-03-10 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(DemanderLeTelechargementDesDocumentsAction::class)` ; `->handle($this->responsable, $this->magasin->societe, [$this->magasin], '2026-03-01', '2026-03-31', [TypeDeDocumentTelechargeable::Ventes], OrigineDe…` ; `->handle($proprietaire, $this->magasin->societe, [$autre], '2026-03-01', '2026-03-31', [TypeDeDocumentTelechargeable::Ventes], OrigineDesAchats::Tout…` ; `->handle($proprietaire, $this->magasin->societe, [$this->magasin], '2026-03-01', '2026-03-31', [TypeDeDocumentTelechargeable::Ventes], OrigineDesAcha…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (12) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(AvoirFournisseur::class, $this->documents['avoirFournisseur']) ⟵ setUp() → TelechargementDesDocumentsTest::remplir()
3. $this->assertInstanceOf(Facture::class, $this->documents['ticket']) ⟵ setUp() → TelechargementDesDocumentsTest::remplir()
4. $this->assertInstanceOf(Avoir::class, $this->documents['avoir']) ⟵ setUp() → TelechargementDesDocumentsTest::remplir()
5. $this->assertInstanceOf(ClotureCaisse::class, $this->documents['cloture']) ⟵ setUp() → TelechargementDesDocumentsTest::remplir()
6. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
7. $this->assertThrows(fn () => app(DemanderLeTelechargementDesDocumentsAction::class)->handle($this->responsable, $this->magasin->societe, [$this->magasin], '2026-03-01', '2026-03-31', [TypeDeDocumentTelechargeable::Ventes], OrigineDesAchats::Toutes, FormatDuTelechargement::Csv, ['ventes:'.$this->magasin->id.':'.$this->documents['ticket']->id]), AuthorizationException::class, DemanderLeTelechargementDesDocumentsAction::REFUS_MAGASINS,)
8. $this->assertThrows(fn () => app(DemanderLeTelechargementDesDocumentsAction::class)->handle($proprietaire, $this->magasin->societe, [$autre], '2026-03-01', '2026-03-31', [TypeDeDocumentTelechargeable::Ventes], OrigineDesAchats::Toutes, FormatDuTelechargement::Csv, ['ventes:'.$autre->id.':1']), AuthorizationException::class, DemanderLeTelechargementDesDocumentsAction::REFUS_MAGASINS,)
9. $this->assertSame([StatutDuTelechargement::Echec, ArchiveDesDocuments::AUCUN_DOCUMENT], [$telechargement->refresh()->statut, $telechargement->motif_echec])
10. $this->assertSame([], $this->entreesDAudit($this->magasin->societe, ActionAuditee::DocumentsTelecharges))
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_autre_societe_ne_trouve_ni_ne_lit_rien_de_ce_magasin`

- **Ligne** : 535
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `membre()`, `remplir()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-03-09 09:00:00'))` ; `$this->travelTo(self::aParis('2026-03-10 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->demander($proprietaire, FormatDuTelechargement::Csv)` ; `app(TenantContext::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (16) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(AvoirFournisseur::class, $this->documents['avoirFournisseur']) ⟵ setUp() → TelechargementDesDocumentsTest::remplir()
3. $this->assertInstanceOf(Facture::class, $this->documents['ticket']) ⟵ setUp() → TelechargementDesDocumentsTest::remplir()
4. $this->assertInstanceOf(Avoir::class, $this->documents['avoir']) ⟵ setUp() → TelechargementDesDocumentsTest::remplir()
5. $this->assertInstanceOf(ClotureCaisse::class, $this->documents['cloture']) ⟵ setUp() → TelechargementDesDocumentsTest::remplir()
6. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
7. $this->assertFalse($documents->peutTelechargerDans($etranger, $this->magasin))
8. $this->assertSame([], $documents->trouver($etranger, [$this->magasin], '2026-03-01', '2026-03-31', TypeDeDocumentTelechargeable::cases(), OrigineDesAchats::Toutes))
9. $this->assertSame([], $documents->magasinsDeLaSociete($etranger, $this->magasin->societe)->all())
10. $this->assertSame([], $documents->magasinsDeLaSociete($proprietaire, $autre->societe)->all())
11. $this->assertSame(0, app(TenantContext::class)->runAsSociete($autre->societe, fn (): int => TelechargementDeDocuments::query()->count()))
12. $this->assertSame([], TelechargementDeDocuments::recentsDe($etranger, $this->magasin->societe)->get()->all())
13. $this->assertFalse(TelechargementDeDocuments::duLienPour($etranger, $telechargement->uuid)->exists())
14. $this->assertSame([$telechargement->id], TelechargementDeDocuments::recentsDe($proprietaire, $this->magasin->societe)->pluck('id')->all())
15. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
16. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_seule_marque_piece_manquante_ne_garde_que_les_achats_saisis_sans_leur_piece`

- **Ligne** : 553
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `membre()`, `remplir()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-03-09 09:00:00'))` ; `$this->travelTo(self::aParis('2026-03-10 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(DocumentsDeLaPeriode::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(AvoirFournisseur::class, $this->documents['avoirFournisseur']) ⟵ setUp() → TelechargementDesDocumentsTest::remplir()
3. $this->assertInstanceOf(Facture::class, $this->documents['ticket']) ⟵ setUp() → TelechargementDesDocumentsTest::remplir()
4. $this->assertInstanceOf(Avoir::class, $this->documents['avoir']) ⟵ setUp() → TelechargementDesDocumentsTest::remplir()
5. $this->assertInstanceOf(ClotureCaisse::class, $this->documents['cloture']) ⟵ setUp() → TelechargementDesDocumentsTest::remplir()
6. $this->assertSame([['ventes', $this->documents['ticket']->numero, false], ['ventes', $this->documents['facture']->numero, false], ['achats', $this->documents['achatSansPiece']->numero, true], ['avoirs-fournisseur', $this->documents['avoirFournisseur']->numero, true],], array_map(fn (DocumentTrouve $document): array => [$document->type->value, $document->numero, $document->pieceManquante], $trouves))
7. $this->assertSame([false, true, false], array_values(array_map(fn (DocumentTrouve $document): bool => $document->pieceManquante, array_filter($this->trouver($proprietaire), fn (DocumentTrouve $document): bool => $document->type === TypeDeDocumentTelechargeable::FacturesAchat))),)
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_demande_retient_la_seule_marque_piece_manquante_et_l_inscrit_au_journal_d_audit`

- **Ligne** : 570
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `membre()`, `remplir()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-03-09 09:00:00'))` ; `$this->travelTo(self::aParis('2026-03-10 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(DemanderLeTelechargementDesDocumentsAction::class)` ; `->handle( $proprietaire, $this->magasin->societe, [$this->magasin], '2026-03-01', '2026-03-31', [TypeDeDocumentTelechargeable::FacturesAchat, TypeDeD…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (11) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(AvoirFournisseur::class, $this->documents['avoirFournisseur']) ⟵ setUp() → TelechargementDesDocumentsTest::remplir()
3. $this->assertInstanceOf(Facture::class, $this->documents['ticket']) ⟵ setUp() → TelechargementDesDocumentsTest::remplir()
4. $this->assertInstanceOf(Avoir::class, $this->documents['avoir']) ⟵ setUp() → TelechargementDesDocumentsTest::remplir()
5. $this->assertInstanceOf(ClotureCaisse::class, $this->documents['cloture']) ⟵ setUp() → TelechargementDesDocumentsTest::remplir()
6. $this->assertSame([true, StatutDuTelechargement::Pret, 2], [$telechargement->piece_manquante_seulement, $telechargement->statut, $telechargement->nombre_documents])
7. $this->assertSame(['achats:'.$this->magasin->id.':'.$this->documents['achatSansPiece']->id, 'avoirs-fournisseur:'.$this->magasin->id.':'.$this->documents['avoirFournisseur']->id], $telechargement->selection)
8. $this->assertSame([true], array_map(fn ($entree): bool => $entree->nouvelles_valeurs['piece_manquante_seulement'], $this->entreesDAudit($this->magasin->societe, ActionAuditee::DocumentsTelecharges)))
9. $this->assertSame(['Manquante'], array_values(array_unique(array_map(fn (string $ligne): string => str_getcsv($ligne, ';', '"', '')[7], array_slice($lignes, 1)))))
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_fichier_ne_compte_que_les_documents_que_le_compte_voit_encore`

- **Ligne** : 594
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `membre()`, `remplir()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-03-09 09:00:00'))` ; `$this->travelTo(self::aParis('2026-03-10 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ModifierMembreAction::class)` ; `->handle($proprietaire, $this->vendeur, RoleMagasin::Vendeur, [PermissionRegistry::FACTURE_VIEW, PermissionRegistry::FACTURE_VIEW_TOUTES, PermissionR…` ; `app(DocumentsDeLaPeriode::class)` ; `->handle($proprietaire, $vendeur, RoleMagasin::Vendeur, [PermissionRegistry::FACTURE_VIEW, PermissionRegistry::PAIEMENT_VIEW, PermissionRegistry::DOC…` ; `->handle($proprietaire, $vendeur, RoleMagasin::Vendeur, [PermissionRegistry::DOCUMENTS_TELECHARGER])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (13) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(AvoirFournisseur::class, $this->documents['avoirFournisseur']) ⟵ setUp() → TelechargementDesDocumentsTest::remplir()
3. $this->assertInstanceOf(Facture::class, $this->documents['ticket']) ⟵ setUp() → TelechargementDesDocumentsTest::remplir()
4. $this->assertInstanceOf(Avoir::class, $this->documents['avoir']) ⟵ setUp() → TelechargementDesDocumentsTest::remplir()
5. $this->assertInstanceOf(ClotureCaisse::class, $this->documents['cloture']) ⟵ setUp() → TelechargementDesDocumentsTest::remplir()
6. $this->assertSame(['ventes:'.$this->magasin->id.':'.$this->documents['ticket']->id, 'ventes:'.$this->magasin->id.':'.$this->documents['facture']->id, 'encaissements:'.$this->magasin->id.':2026-03:'.DocumentTrouve::RELEVE_DE_L_EQUIPE,], $cles)
7. $this->assertSame(3, app(DocumentsDeLaPeriode::class)->nombreEncoreVisibles($vendeur, [$this->magasin], [...$cles, 'ventes:'.$this->magasin->id.':pas-un-nombre', 'inconnu:1:1']))
8. $this->assertSame(1, app(DocumentsDeLaPeriode::class)->nombreEncoreVisibles($vendeur->refresh(), [$this->magasin], $cles))
9. $this->assertSame(['ventes:'.$this->magasin->id.':'.$this->documents['ticket']->id, 'encaissements:'.$this->magasin->id.':2026-03:'.DocumentTrouve::RELEVE_DE_LA_PERSONNE], array_map(fn (DocumentTrouve $document): string => $document->cle(), $this->trouver($vendeur)),)
10. $this->assertSame(0, app(DocumentsDeLaPeriode::class)->nombreEncoreVisibles($vendeur->refresh(), [$this->magasin], ['encaissements:'.$this->magasin->id.':2026-03:'.DocumentTrouve::RELEVE_DE_LA_PERSONNE]))
11. $this->assertSame(1, app(DocumentsDeLaPeriode::class)->nombreEncoreVisibles($proprietaire, [$this->magasin], ['encaissements:'.$this->magasin->id.':2026-03:'.DocumentTrouve::RELEVE_DE_L_EQUIPE]))
12. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
13. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_avoir_client_ne_compte_que_pour_qui_le_voit_encore`

- **Ligne** : 625
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `membre()`, `remplir()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-03-09 09:00:00'))` ; `$this->travelTo(self::aParis('2026-03-10 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ModifierMembreAction::class)` ; `->handle($proprietaire, $this->vendeur, RoleMagasin::Vendeur, [PermissionRegistry::AVOIR_VIEW, PermissionRegistry::FACTURE_VIEW_TOUTES, PermissionReg…` ; `app(DocumentsDeLaPeriode::class)` ; `->handle($proprietaire, $this->vendeur, RoleMagasin::Vendeur, [PermissionRegistry::AVOIR_VIEW, PermissionRegistry::DOCUMENTS_TELECHARGER])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(AvoirFournisseur::class, $this->documents['avoirFournisseur']) ⟵ setUp() → TelechargementDesDocumentsTest::remplir()
3. $this->assertInstanceOf(Facture::class, $this->documents['ticket']) ⟵ setUp() → TelechargementDesDocumentsTest::remplir()
4. $this->assertInstanceOf(Avoir::class, $this->documents['avoir']) ⟵ setUp() → TelechargementDesDocumentsTest::remplir()
5. $this->assertInstanceOf(ClotureCaisse::class, $this->documents['cloture']) ⟵ setUp() → TelechargementDesDocumentsTest::remplir()
6. $this->assertSame(1, app(DocumentsDeLaPeriode::class)->nombreEncoreVisibles($proprietaire, [$this->magasin], [$cle]))
7. $this->assertSame(1, app(DocumentsDeLaPeriode::class)->nombreEncoreVisibles($this->vendeur->refresh(), [$this->magasin], [$cle]))
8. $this->assertSame(0, app(DocumentsDeLaPeriode::class)->nombreEncoreVisibles($this->vendeur->refresh(), [$this->magasin], [$cle]))
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_releve_des_encaissements_ajoute_le_credit_d_avoir_utilise_dans_le_mois`

- **Ligne** : 643
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `membre()`, `remplir()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-03-09 09:00:00'))` ; `$this->travelTo(self::aParis('2026-03-10 10:00:00'))` ; comptes : ceux des aides, ou aucun ; constantes lues : `SANS_CHARGE`.
- **Geste** : `app(TenantContext::class)` ; `app(EnregistrerAvoirAction::class)` ; `->handle( $this->responsable, Client::query()->whereKey($facture->client_id)->sole(), [['ligne_facture_id' => $facture->lignes()->where('quantite', 1…` ; `app(RecapitulatifDesDocuments::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(AvoirFournisseur::class, $this->documents['avoirFournisseur']) ⟵ setUp() → TelechargementDesDocumentsTest::remplir()
3. $this->assertInstanceOf(Facture::class, $this->documents['ticket']) ⟵ setUp() → TelechargementDesDocumentsTest::remplir()
4. $this->assertInstanceOf(Avoir::class, $this->documents['avoir']) ⟵ setUp() → TelechargementDesDocumentsTest::remplir()
5. $this->assertInstanceOf(ClotureCaisse::class, $this->documents['cloture']) ⟵ setUp() → TelechargementDesDocumentsTest::remplir()
6. $this->assertSame([implode(';', RecapitulatifDesDocuments::COLONNES), 'Relevé des encaissements;Boutique du Port (PORT);Encaissements 2026-03;31/03/2026;;;;;Espèces;;;;18,00;;'.self::SANS_CHARGE, 'Relevé des encaissements;Boutique du Port (PORT);Encaissements 2026-03;31/03/2026;;;;;Virement;;;;20,00;;'.self::SANS_CHARGE, 'Relevé des encaissements;Boutique du Port (PORT);Encaissements 2026-03;31/03/2026;;;;;Avoir (crédit utilisé);;;;6,33;;'.self::SANS_CHARGE,], $lignes)
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_recapitulatif_lit_les_documents_d_un_magasin_ensemble_quel_que_soit_leur_nombre`

- **Ligne** : 665
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : préparation : setUp ; fabriques : `Produit` ; aides : `ouvrirUneSociete()`, `membre()`, `remplir()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-03-09 09:00:00'))` ; `$this->travelTo(self::aParis('2026-03-10 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(RecapitulatifDesDocuments::class)` ; `app(TenantContext::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(AvoirFournisseur::class, $this->documents['avoirFournisseur']) ⟵ setUp() → TelechargementDesDocumentsTest::remplir()
3. $this->assertInstanceOf(Facture::class, $this->documents['ticket']) ⟵ setUp() → TelechargementDesDocumentsTest::remplir()
4. $this->assertInstanceOf(Avoir::class, $this->documents['avoir']) ⟵ setUp() → TelechargementDesDocumentsTest::remplir()
5. $this->assertInstanceOf(ClotureCaisse::class, $this->documents['cloture']) ⟵ setUp() → TelechargementDesDocumentsTest::remplir()
6. $this->assertSame($avant, $requetes())
7. $this->assertLessThanOrEqual(20, $avant, 'Le magasin et sa société, puis, type par type, ses documents avec leurs lignes, leurs taux, leurs tiers et leurs règlements.')
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_preparation_passe_par_sa_file_dont_le_delai_de_reprise_depasse_sa_duree`

- **Ligne** : 692
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `membre()`, `remplir()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-03-09 09:00:00'))` ; `$this->travelTo(self::aParis('2026-03-10 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(DemanderLeTelechargementDesDocumentsAction::class)` ; `->handle($proprietaire, $this->magasin->societe, [$this->magasin], '2026-03-01', '2026-03-31', [TypeDeDocumentTelechargeable::Ventes], OrigineDesAcha…` ; `(new PreparerLeTelechargementDesDocumentsJob(1))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (11) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(AvoirFournisseur::class, $this->documents['avoirFournisseur']) ⟵ setUp() → TelechargementDesDocumentsTest::remplir()
3. $this->assertInstanceOf(Facture::class, $this->documents['ticket']) ⟵ setUp() → TelechargementDesDocumentsTest::remplir()
4. $this->assertInstanceOf(Avoir::class, $this->documents['avoir']) ⟵ setUp() → TelechargementDesDocumentsTest::remplir()
5. $this->assertInstanceOf(ClotureCaisse::class, $this->documents['cloture']) ⟵ setUp() → TelechargementDesDocumentsTest::remplir()
6. Queue::assertPushed(PreparerLeTelechargementDesDocumentsJob::class, fn (PreparerLeTelechargementDesDocumentsJob $travail): bool => $travail->connection === PreparerLeTelechargementDesDocumentsJob::CONNEXION)
7. $this->assertSame('telechargements', $connexion['queue'])
8. $this->assertGreaterThan((new PreparerLeTelechargementDesDocumentsJob(1))->timeout, $connexion['retry_after'])
9. $this->assertNotSame(config('queue.connections.database.queue'), $connexion['queue'])
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_effacement_d_un_telechargement_expire_emporte_l_avis_qui_portait_son_lien`

- **Ligne** : 706
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `membre()`, `remplir()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-03-09 09:00:00'))` ; `$this->travelTo(self::aParis('2026-03-10 10:00:00'))` ; `$this->travelTo(self::aParis('2026-03-12 10:00:00'))` ; `$this->travelTo(self::aParis('2026-03-17 11:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->demander($proprietaire, FormatDuTelechargement::Csv)` ; `$this->artisan(EffacerTelechargementsDeDocuments::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(AvoirFournisseur::class, $this->documents['avoirFournisseur']) ⟵ setUp() → TelechargementDesDocumentsTest::remplir()
3. $this->assertInstanceOf(Facture::class, $this->documents['ticket']) ⟵ setUp() → TelechargementDesDocumentsTest::remplir()
4. $this->assertInstanceOf(Avoir::class, $this->documents['avoir']) ⟵ setUp() → TelechargementDesDocumentsTest::remplir()
5. $this->assertInstanceOf(ClotureCaisse::class, $this->documents['cloture']) ⟵ setUp() → TelechargementDesDocumentsTest::remplir()
6. $this->assertSame([$expire->id, $recent->id], $proprietaire->notifications()->get()->map(fn ($avis): int => $avis->data['telechargement_id'])->sort()->values()->all())
7. ->assertSuccessful()
8. $this->assertSame([$recent->id], $proprietaire->notifications()->get()->map(fn ($avis): int => $avis->data['telechargement_id'])->all())
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_cabinet_lie_ne_telecharge_que_si_le_client_le_lui_coche`

- **Ligne** : 720
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `membre()`, `remplir()`, `collaborateurDuCabinetLie()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-03-09 09:00:00'))` ; `$this->travelTo(self::aParis('2026-03-10 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ReglerLesAutorisationsDuCabinetAction::class)` ; `->handle($this->proprietaireDe($this->magasin), $lien, [...PermissionRegistry::parDefautDuCabinet($this->magasin->societe->type_activite), Permission…` ; `app(DocumentsDeLaPeriode::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (13) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(AvoirFournisseur::class, $this->documents['avoirFournisseur']) ⟵ setUp() → TelechargementDesDocumentsTest::remplir()
3. $this->assertInstanceOf(Facture::class, $this->documents['ticket']) ⟵ setUp() → TelechargementDesDocumentsTest::remplir()
4. $this->assertInstanceOf(Avoir::class, $this->documents['avoir']) ⟵ setUp() → TelechargementDesDocumentsTest::remplir()
5. $this->assertInstanceOf(ClotureCaisse::class, $this->documents['cloture']) ⟵ setUp() → TelechargementDesDocumentsTest::remplir()
6. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet()
7. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
8. $this->assertFalse($documents->peutTelechargerDans($collaborateur, $this->magasin))
9. $this->assertNotContains(PermissionRegistry::DOCUMENTS_TELECHARGER, PermissionRegistry::parDefautDuCabinet($this->magasin->societe->type_activite))
10. $this->assertTrue(app(DocumentsDeLaPeriode::class)->peutTelechargerDans($collaborateur->refresh(), $this->magasin))
11. $this->assertSame(9, count($this->trouver($collaborateur)))
12. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
13. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
