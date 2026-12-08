# `tests/Feature/CaisseSecurisee/RegistreFiscalTest.php`

- **Sort du fichier** : adapter
- **Module** : 6 (29)
- **Objet** : Caisse sécurisée : registre, signature, JET, intégrité.
- **Tests** : 29 ; **assertions** (développées dans les aides) : 180 ; sorts : adapter 29

## `test_chaque_chaine_suit_sa_propre_sequence_depuis_1_dans_chaque_magasin`

- **Ligne** : 152
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `magasinActif()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->enregistrer(ChaineFiscale::Vente)` ; `$this->enregistrer(ChaineFiscale::Encaissement, 'paiement')` ; `app(TenantContext::class)` ; `->set($magasinA)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertSame([['evenement', 1, '260'], ['vente', 1, 'ticket'],], $this->registre())
2. $this->assertNull($premiereVenteDeB->signature_precedente)
3. $this->assertSame([['evenement', 1, '260'], ['vente', 1, 'ticket'], ['encaissement', 1, 'paiement'], ['vente', 2, 'ticket'], ['encaissement', 2, 'paiement'], ['vente', 3, 'ticket'],], $this->registre())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_chaque_enregistrement_signe_la_signature_du_precedent_de_sa_chaine`

- **Ligne** : 181
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `magasinActif()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->enregistrer(ChaineFiscale::Vente)` ; `$this->enregistrer(ChaineFiscale::Encaissement, 'paiement')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertNull($premiereVente->signature_precedente)
2. $this->assertNull($premierEncaissement->signature_precedente)
3. $this->assertSame($premiereVente->signature, $deuxiemeVente->signature_precedente)
4. $this->assertSame($premierEncaissement->signature, $deuxiemeEncaissement->signature_precedente)
5. $this->assertSame($premiereVente->signature, $this->contenu($deuxiemeVente)['signature_precedente'])
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_contenu_signe_se_verifie_tel_quel_et_reprend_l_en_tete_de_l_enregistrement`

- **Ligne** : 197
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Magasin (avecLaSociete)`, `User (responsableDeTest)`, `Facture` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:15:30'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `->set($magasin)` ; `app(OperateurCourant::class)` ; `DB::transaction( fn (): EnregistrementFiscal => app(RegistreFiscal::class)->enregistrerVente('facture', 12000, ['numero' => 'FAC-LYON1-2026-000001', …` ; `app(RegistreFiscal::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (14) :

~~~~~
1. $this->assertSame(['format' => 1, 'magasin' => ['uuid' => $magasin->uuid, 'siren' => '100000009', 'siret' => '10000000900017'], 'caisse' => $magasin->uuid, 'chaine' => 'vente', 'sequence' => 1, 'type' => 'facture', 'horodatage' => '20261009081530Z', 'operateur' => ['id' => $vendeuse->id, 'nom' => 'Zoé Lefèvre'], 'version_module' => ModuleFiscal::VERSION, 'cle_id' => $cleId, 'signature_precedente' => null, 'gt' => ['montant' => 12000, 'perpetuel_reel' => 12000, 'perpetuel_absolu' => 12000], 'document' => ['type' => 'facture', 'id' => $facture->id], 'donnees' => ['numero' => 'FAC-LYON1-2026-000001', 'total_ttc_centimes' => 12000, 'acompte' => null, 'professionnel' => true],], $this->contenu($enregistrement))
2. $this->assertStringContainsString('"nom":"Zoé Lefèvre"', $enregistrement->contenu)
3. $this->assertSame(1, openssl_verify($enregistrement->contenu, base64_decode(strtr($enregistrement->signature, '-_', '+/')), $this->clePubliqueDeTest(), OPENSSL_ALGO_SHA256))
4. $this->assertSame(1, openssl_verify($initialisation->contenu, base64_decode(strtr($initialisation->signature, '-_', '+/')), $this->clePubliqueDeTest(), OPENSSL_ALGO_SHA256))
5. $this->assertSame('2026-10-09T08:15:30+00:00', $enregistrement->horodatage->toIso8601String())
6. $this->assertSame(Instant::enBase(self::enUtc('2026-10-09 08:15:30')), DB::table('enregistrements_fiscaux')->where('id', $enregistrement->id)->value('horodatage'))
7. $this->assertSame('facture', $enregistrement->document_type)
8. $this->assertTrue($enregistrement->document->is($facture))
9. $this->assertTrue($enregistrement->operateur->is($vendeuse))
10. $this->assertSame('ES256', $enregistrement->algorithme)
11. $this->assertSame($cleId, $enregistrement->cle_id)
12. $this->assertSame(ModuleFiscal::VERSION, $enregistrement->version_module)
13. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
14. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_ecritures_d_une_transaction_portent_toutes_l_instant_de_son_verrou`

- **Ligne** : 247
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `magasinActif()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:15:30'))` ; `$this->travel(5)` ; comptes : ceux des aides, ou aucun.
- **Geste** : `DB::transaction(function () use ($magasin): array { $registre = app(RegistreFiscal::class); [$instant, $vente] = DB::transaction(function () use ($re…` ; `DB::transaction(function () use ($registre, $magasin): array { $instant = $registre->verrouiller($magasin); $this->travel(5)->seconds(); return [$ins…` ; `DB::transaction(fn (): array => [$instant, $registre->verrouiller($magasin), $vente, $encaissement, $registre->journaliser(CodeEvenement::ParametreDe…` ; `$this->enregistrer(ChaineFiscale::Vente)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertSame('2026-10-09T08:15:30+00:00', $instant->utc->toIso8601String())
2. $this->assertSame($instant, $redonne)
3. $this->assertSame('20261009081530Z', $this->contenu($vente)['horodatage'])
4. $this->assertSame('20261009081530Z', $this->contenu($encaissement)['horodatage'])
5. $this->assertSame('20261009081530Z', $this->contenu($evenement)['horodatage'])
6. $this->assertSame('20261009081540Z', $this->contenu($suivante)['horodatage'])
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_point_de_sauvegarde_annule_ne_laisse_ni_ses_enregistrements_ni_un_instant_oublie`

- **Ligne** : 281
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `magasinActif()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:15:30'))` ; `$this->travel(5)` ; `$this->travelTo(self::aParis('2026-10-09 10:15:29'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `DB::transaction(function (): EnregistrementFiscal { $registre = app(RegistreFiscal::class); rescue(fn () => DB::transaction(function () use ($registr…` ; `DB::transaction(function () use ($registre): never { $registre->enregistrerVente('ticket', 0, []); throw new RuntimeException('Vente abandonnée.'); })` ; `$this->enregistrer()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertSame([['evenement', 1, '260'], ['vente', 1, 'ticket']], $this->registre())
2. $this->assertNull($vente->signature_precedente)
3. $this->assertSame('20261009081530Z', $this->contenu($vente)['horodatage'])
4. $this->assertThrows(fn () => $this->enregistrer(), HorlogeRegressiveException::class, 'a déjà été verrouillé à 09/10/2026 08:15:30 UTC')
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_etat_des_chaines_se_lit_sur_la_ligne_de_tete_verrouillee_et_non_sur_une_photo_du_registre`

- **Ligne** : 315
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `magasinActif()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->enregistrer(ChaineFiscale::Vente)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertSame([['vente', 5, 'ticket']], $this->registre())
2. $this->assertSame('signature-de-la-quatrieme-vente', $vente->signature_precedente)
3. $this->assertSame('signature-de-la-quatrieme-vente', $this->contenu($vente)['signature_precedente'])
4. $this->assertSame(['montant' => 1250, 'perpetuel_reel' => 51250, 'perpetuel_absolu' => 71250], $this->contenu($vente)['gt'])
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_chaque_vente_fait_avancer_les_grands_totaux_reel_et_absolu_du_magasin`

- **Ligne** : 340
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `magasinActif()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->enregistrer(ChaineFiscale::Vente, 'facture', ['total_ttc_centimes' => 12000])` ; `$this->enregistrer(ChaineFiscale::Encaissement, 'paiement', ['montant' => 12000])` ; `$this->enregistrer(ChaineFiscale::Vente, 'ticket', ['total_ttc_centimes' => 5000])` ; `$this->enregistrer(ChaineFiscale::Vente, 'avoir', ['total_ttc_centimes' => -2000])` ; `$this->enregistrer(ChaineFiscale::Vente, 'ticket', ['total_ttc_centimes' => 700])` ; `app(TenantContext::class)` ; `->set($magasinA)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertSame(['montant' => 700, 'perpetuel_reel' => 700, 'perpetuel_absolu' => 700], $this->contenu($premiereDeB)['gt'])
2. $this->assertSame(['montant' => 12000, 'perpetuel_reel' => 12000, 'perpetuel_absolu' => 12000], $this->contenu($premiere)['gt'])
3. $this->assertSame(['montant' => 5000, 'perpetuel_reel' => 17000, 'perpetuel_absolu' => 17000], $this->contenu($deuxieme)['gt'])
4. $this->assertSame(['montant' => -2000, 'perpetuel_reel' => 15000, 'perpetuel_absolu' => 19000], $this->contenu($avoir)['gt'])
5. $this->assertArrayNotHasKey('gt', $this->contenu($encaissement))
6. $this->assertSame(['sequence' => 3, 'signature' => $avoir->signature, 'gt_reel' => 15000, 'gt_absolu' => 19000], TeteRegistreFiscal::query()->sole()->chaines['vente'])
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_registre_refuse_d_ecrire_hors_transaction`

- **Ligne** : 360
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `magasinActif()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(RegistreFiscal::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertThrows(fn () => $this->auNomDuSysteme(fn () => app(RegistreFiscal::class)->enregistrerVente('ticket', 0, [])), LogicException::class, 'Le registre fiscal ne se verrouille que dans une transaction',)
2. $this->assertDatabaseCount('tetes_registre_fiscal', 0)
3. $this->assertDatabaseCount('enregistrements_fiscaux', 0)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_registre_ne_se_verrouille_que_pour_le_magasin_actif`

- **Ligne** : 374
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Magasin` ; aides : `magasinActif()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertThrows(fn () => $this->auNomDuSysteme(fn () => $appel(app(RegistreFiscal::class))), $exception, $message) ⟵ RegistreFiscalTest::assertRefuseSansRienEcrire() → RegistreFiscalTest::assertRefuseAvantDEcrire()
2. $this->assertRefuseAvantDEcrire($appel, $exception, $message, function (): void { $this->assertDatabaseCount('tetes_registre_fiscal', 0); $this->assertDatabaseCount('enregistrements_fiscaux', 0); }) ⟵ RegistreFiscalTest::assertRefuseSansRienEcrire()
3. $this->assertDatabaseCount('tetes_registre_fiscal', 0) ⟵ RegistreFiscalTest::assertRefuseSansRienEcrire()
4. $this->assertDatabaseCount('enregistrements_fiscaux', 0) ⟵ RegistreFiscalTest::assertRefuseSansRienEcrire()
5. $this->assertRefuseSansRienEcrire(fn (RegistreFiscal $registre) => $registre->verrouiller($autreMagasin), LogicException::class, 'Le registre fiscal ne se verrouille que pour le magasin actif.',)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_registre_d_un_magasin_d_une_autre_societe_ne_se_verrouille_jamais_avec_ceux_de_la_societe_active`

- **Ligne** : 386
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Magasin` ; aides : `magasinActif()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `(new Collection([$magasin, $autreMagasin]), fn (): bool => true)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertNotSame((int) $magasin->societe_id, (int) $autreMagasin->societe_id)
2. $this->assertThrows(fn () => $this->auNomDuSysteme(fn () => $appel(app(RegistreFiscal::class))), $exception, $message) ⟵ RegistreFiscalTest::assertRefuseSansRienEcrire() → RegistreFiscalTest::assertRefuseAvantDEcrire()
3. $this->assertRefuseAvantDEcrire($appel, $exception, $message, function (): void { $this->assertDatabaseCount('tetes_registre_fiscal', 0); $this->assertDatabaseCount('enregistrements_fiscaux', 0); }) ⟵ RegistreFiscalTest::assertRefuseSansRienEcrire()
4. $this->assertDatabaseCount('tetes_registre_fiscal', 0) ⟵ RegistreFiscalTest::assertRefuseSansRienEcrire()
5. $this->assertDatabaseCount('enregistrements_fiscaux', 0) ⟵ RegistreFiscalTest::assertRefuseSansRienEcrire()
6. $this->assertRefuseSansRienEcrire(fn (RegistreFiscal $registre) => $registre->sousVerrouDesMagasins(new Collection([$magasin, $autreMagasin]), fn (): bool => true), LogicException::class, 'Le registre fiscal d\'un magasin ne se verrouille que dans le contexte de sa société.',)
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_hors_de_sa_societe_le_registre_ne_se_verrouille_que_pour_un_client_du_cabinet`

- **Ligne** : 399
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Magasin`, `Societe` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertThrows(fn () => $this->auNomDuSysteme(fn () => $appel(app(RegistreFiscal::class))), $exception, $message) ⟵ RegistreFiscalTest::assertRefuseSansRienEcrire() → RegistreFiscalTest::assertRefuseAvantDEcrire()
2. $this->assertRefuseAvantDEcrire($appel, $exception, $message, function (): void { $this->assertDatabaseCount('tetes_registre_fiscal', 0); $this->assertDatabaseCount('enregistrements_fiscaux', 0); }) ⟵ RegistreFiscalTest::assertRefuseSansRienEcrire()
3. $this->assertDatabaseCount('tetes_registre_fiscal', 0) ⟵ RegistreFiscalTest::assertRefuseSansRienEcrire()
4. $this->assertDatabaseCount('enregistrements_fiscaux', 0) ⟵ RegistreFiscalTest::assertRefuseSansRienEcrire()
5. $this->assertRefuseSansRienEcrire(fn (RegistreFiscal $registre) => $registre->sousVerrouDesMagasinsDesClients($cabinet, new Collection([$magasin]), fn (): bool => true), LogicException::class, 'Le registre fiscal d\'un magasin ne se verrouille, hors de sa société, que pour un client du cabinet.',)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_sans_cle_de_signature_le_registre_ne_se_verrouille_pas`

- **Ligne** : 411
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `magasinActif()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertThrows(fn () => $this->auNomDuSysteme(fn () => $appel(app(RegistreFiscal::class))), $exception, $message) ⟵ RegistreFiscalTest::assertRefuseSansRienEcrire() → RegistreFiscalTest::assertRefuseAvantDEcrire()
2. $this->assertRefuseAvantDEcrire($appel, $exception, $message, function (): void { $this->assertDatabaseCount('tetes_registre_fiscal', 0); $this->assertDatabaseCount('enregistrements_fiscaux', 0); }) ⟵ RegistreFiscalTest::assertRefuseSansRienEcrire()
3. $this->assertDatabaseCount('tetes_registre_fiscal', 0) ⟵ RegistreFiscalTest::assertRefuseSansRienEcrire()
4. $this->assertDatabaseCount('enregistrements_fiscaux', 0) ⟵ RegistreFiscalTest::assertRefuseSansRienEcrire()
5. $this->assertRefuseSansRienEcrire(fn (RegistreFiscal $registre) => $registre->verrouiller($magasin), ModuleFiscalNonConfigureException::class, 'la clé privée de signature (CAISSE_SECURISEE_CLE_PRIVEE) est absente',)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_horloge_qui_recule_est_refusee_et_signalee`

- **Ligne** : 423
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `magasinActif()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:05'))` ; `$this->travelTo(self::aParis('2026-10-09 10:00:04'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->enregistrer()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertThrows(fn () => $this->auNomDuSysteme(fn () => $appel(app(RegistreFiscal::class))), $exception, $message) ⟵ RegistreFiscalTest::assertRefuseAvantDEcrire()
2. $this->assertRefuseAvantDEcrire(fn (RegistreFiscal $registre) => $registre->enregistrerVente('ticket', 0, []), HorlogeRegressiveException::class, "L'horloge du serveur a reculé : il est 09/10/2026 08:00:04 UTC, mais le registre fiscal du magasin n°{$magasin->id} a déjà été verrouillé à 09/10/2026 08:00:05 UTC.", fn () => $this->assertSame([['evenement', 1, '260'], ['vente', 1, 'ticket']], $this->registre()),)
3. $this->assertSame([['evenement', 1, '260'], ['vente', 1, 'ticket']], $this->registre())
4. Log::shouldHaveReceived('critical')->once()
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_deux_serveurs_decales_de_300_ms_a_cheval_sur_une_seconde_refusent_la_seconde_ecriture`

- **Ligne** : 448
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `magasinActif()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00')->addMilliseconds(100))` ; `$this->travelTo(self::aParis('2026-10-09 09:59:59')->addMilliseconds(800))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->enregistrer()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->assertThrows(fn () => $this->enregistrer(), HorlogeRegressiveException::class, 'a déjà été verrouillé à 09/10/2026 08:00:00 UTC')
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_verrou_sans_ecriture_fixe_aussi_l_heure_sous_laquelle_l_horloge_ne_recule_plus`

- **Ligne** : 458
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `magasinActif()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:05'))` ; `$this->travelTo(self::aParis('2026-10-09 10:00:04'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `DB::transaction(fn (): InstantFiscal => app(RegistreFiscal::class)->verrouiller($magasin))` ; `app(RegistreFiscal::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertThrows(fn () => $this->auNomDuSysteme(fn () => $appel(app(RegistreFiscal::class))), $exception, $message) ⟵ RegistreFiscalTest::assertRefuseAvantDEcrire()
2. $this->assertRefuseAvantDEcrire(fn (RegistreFiscal $registre) => $registre->enregistrerVente('ticket', 0, []), HorlogeRegressiveException::class, "le registre fiscal du magasin n°{$magasin->id} a déjà été verrouillé à 09/10/2026 08:00:05 UTC.", fn () => $this->assertDatabaseCount('enregistrements_fiscaux', 0),)
3. $this->assertDatabaseCount('enregistrements_fiscaux', 0)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_premier_enregistrement_du_magasin_est_precede_de_l_initialisation_et_elle_seule`

- **Ligne** : 473
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `magasinActif()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->enregistrer()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertSame([['evenement', 1, '260'], ['vente', 1, 'ticket'], ['vente', 2, 'ticket']], $this->registre())
2. $this->assertSame(['code' => 260, 'libelle' => 'Initialisation du registre fiscal du magasin', 'details' => [],], $this->contenu($initialisation)['donnees'])
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_changement_de_version_du_module_est_journalise_avant_l_enregistrement`

- **Ligne** : 501
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : DataProvider ; aides : `magasinActif()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->enregistrer()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertSame([['evenement', 1, '260'], ['vente', 1, 'ticket'], ['evenement', 2, (string) $code->value], ['vente', 2, 'ticket']], $this->registre())
2. $this->assertSame(['ancienne_valeur' => '1.0', 'nouvelle_valeur' => $nouvelleVersion], $this->contenu($changement)['donnees']['details'])
3. $this->assertSame($nouvelleVersion, $changement->version_module)
4. $this->assertSame($nouvelleVersion, $vente->version_module)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_changement_de_cle_de_signature_est_journalise_avant_l_enregistrement`

- **Ligne** : 517
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `magasinActif()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->enregistrer()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertSame([['evenement', 1, '260'], ['vente', 1, 'ticket'], ['evenement', 2, '270'], ['vente', 2, 'ticket']], $this->registre())
2. $this->assertSame(['parametre' => 'cle_id', 'ancienne_valeur' => $ancienneCleId, 'nouvelle_valeur' => $nouvellePaire['cle_id']], $this->contenu($changement)['donnees']['details'])
3. $this->assertSame($nouvellePaire['cle_id'], $changement->cle_id)
4. $this->assertSame($nouvellePaire['cle_id'], $vente->cle_id)
5. $this->assertSame(1, openssl_verify($vente->contenu, base64_decode(strtr($vente->signature, '-_', '+/')), $nouvellePaire['cle_publique'], OPENSSL_ALGO_SHA256))
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_journaliser_inscrit_le_code_le_libelle_et_les_details_de_l_evenement`

- **Ligne** : 539
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `magasinActif()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `DB::transaction(fn (): EnregistrementFiscal => app(RegistreFiscal::class)->journaliser(CodeEvenement::ParametreDeConformite, $details))` ; `app(RegistreFiscal::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertSame([['evenement', 1, '260'], ['evenement', 2, '270']], $this->registre())
2. $this->assertSame($evenement->signature_precedente, EnregistrementFiscal::query()->where('type', '260')->value('signature'))
3. $this->assertSame(['code' => 270, 'libelle' => 'Modification d\'un paramètre ayant un impact sur la conformité', 'details' => $details,], $this->contenu($evenement)['donnees'])
4. $this->assertDatabaseCount('traces_evenements', 0)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_journaliser_range_l_adresse_ip_et_le_navigateur_dans_la_trace`

- **Ligne** : 562
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `magasinActif()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `->set($magasin)` ; `DB::transaction(fn (): int => app(RegistreFiscal::class)->journaliser(CodeEvenement::ParametreDeConformite)->id)` ; `app(RegistreFiscal::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertSame(['code', 'libelle', 'details'], array_keys($this->contenu($evenement)['donnees']))
2. $this->assertSame(['203.0.113.7', 'Mozilla/5.0 (Navigateur de test)', self::enUtc('2027-10-09 08:00:00')->getTimestamp()], [$evenement->trace->ip, $evenement->trace->agent_utilisateur, $evenement->trace->expire_le->getTimestamp()],)
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_aucun_contenu_signe_ne_contient_d_adresse_ip_ni_de_navigateur`

- **Ligne** : 589
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `magasinActif()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `->set($magasin)` ; `DB::transaction(fn (): EnregistrementFiscal => app(RegistreFiscal::class)->journaliser(CodeEvenement::ParametreDeConformite))` ; `app(RegistreFiscal::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. ->assertSee('ok')
2. $this->assertSame([['evenement', 1, '260'], ['evenement', 2, '270']], $this->registre())
3. $this->assertStringNotContainsString('203.0.113.7', $evenement->contenu)
4. $this->assertStringNotContainsString('Navigateur de test', $evenement->contenu)
5. $this->assertSame($evenements->modelKeys(), TraceEvenement::query()->orderBy('enregistrement_fiscal_id')->pluck('enregistrement_fiscal_id')->all())
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_evenement_technique_ne_s_inscrit_que_par_journaliser`

- **Ligne** : 613
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `magasinActif()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertThrows(fn () => $this->auNomDuSysteme(fn () => $appel(app(RegistreFiscal::class))), $exception, $message) ⟵ RegistreFiscalTest::assertRefuseSansRienEcrire() → RegistreFiscalTest::assertRefuseAvantDEcrire()
2. $this->assertRefuseAvantDEcrire($appel, $exception, $message, function (): void { $this->assertDatabaseCount('tetes_registre_fiscal', 0); $this->assertDatabaseCount('enregistrements_fiscaux', 0); }) ⟵ RegistreFiscalTest::assertRefuseSansRienEcrire()
3. $this->assertDatabaseCount('tetes_registre_fiscal', 0) ⟵ RegistreFiscalTest::assertRefuseSansRienEcrire()
4. $this->assertDatabaseCount('enregistrements_fiscaux', 0) ⟵ RegistreFiscalTest::assertRefuseSansRienEcrire()
5. $this->assertRefuseSansRienEcrire(fn (RegistreFiscal $registre) => $registre->enregistrer(ChaineFiscale::Evenement, '270', []), LogicException::class, 'journaliser()',)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_vente_ne_s_inscrit_qu_avec_son_montant`

- **Ligne** : 624
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `magasinActif()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertThrows(fn () => $this->auNomDuSysteme(fn () => $appel(app(RegistreFiscal::class))), $exception, $message) ⟵ RegistreFiscalTest::assertRefuseSansRienEcrire() → RegistreFiscalTest::assertRefuseAvantDEcrire()
2. $this->assertRefuseAvantDEcrire($appel, $exception, $message, function (): void { $this->assertDatabaseCount('tetes_registre_fiscal', 0); $this->assertDatabaseCount('enregistrements_fiscaux', 0); }) ⟵ RegistreFiscalTest::assertRefuseSansRienEcrire()
3. $this->assertDatabaseCount('tetes_registre_fiscal', 0) ⟵ RegistreFiscalTest::assertRefuseSansRienEcrire()
4. $this->assertDatabaseCount('enregistrements_fiscaux', 0) ⟵ RegistreFiscalTest::assertRefuseSansRienEcrire()
5. $this->assertRefuseSansRienEcrire(fn (RegistreFiscal $registre) => $registre->enregistrer(ChaineFiscale::Vente, 'ticket', ['total_ttc_centimes' => 1250]), LogicException::class, 'Une vente s\'inscrit par enregistrerVente(), avec son montant',)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_donnee_qui_ne_se_relit_pas_a_l_identique_est_refusee_sans_rien_ecrire`

- **Ligne** : 651
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : DataProvider ; aides : `magasinActif()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertThrows(fn () => $this->auNomDuSysteme(fn () => $appel(app(RegistreFiscal::class))), $exception, $message) ⟵ RegistreFiscalTest::assertRefuseSansRienEcrire() → RegistreFiscalTest::assertRefuseAvantDEcrire()
2. $this->assertRefuseAvantDEcrire($appel, $exception, $message, function (): void { $this->assertDatabaseCount('tetes_registre_fiscal', 0); $this->assertDatabaseCount('enregistrements_fiscaux', 0); }) ⟵ RegistreFiscalTest::assertRefuseSansRienEcrire()
3. $this->assertDatabaseCount('tetes_registre_fiscal', 0) ⟵ RegistreFiscalTest::assertRefuseSansRienEcrire()
4. $this->assertDatabaseCount('enregistrements_fiscaux', 0) ⟵ RegistreFiscalTest::assertRefuseSansRienEcrire()
5. $this->assertRefuseSansRienEcrire(fn (RegistreFiscal $registre) => $registre->enregistrerVente('ticket', 0, $donnees), InvalidArgumentException::class, $message,)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_document_d_un_autre_magasin_est_refuse`

- **Ligne** : 662
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Facture` ; aides : `magasinActif()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertThrows(fn () => $this->auNomDuSysteme(fn () => $appel(app(RegistreFiscal::class))), $exception, $message) ⟵ RegistreFiscalTest::assertRefuseSansRienEcrire() → RegistreFiscalTest::assertRefuseAvantDEcrire()
2. $this->assertRefuseAvantDEcrire($appel, $exception, $message, function (): void { $this->assertDatabaseCount('tetes_registre_fiscal', 0); $this->assertDatabaseCount('enregistrements_fiscaux', 0); }) ⟵ RegistreFiscalTest::assertRefuseSansRienEcrire()
3. $this->assertDatabaseCount('tetes_registre_fiscal', 0) ⟵ RegistreFiscalTest::assertRefuseSansRienEcrire()
4. $this->assertDatabaseCount('enregistrements_fiscaux', 0) ⟵ RegistreFiscalTest::assertRefuseSansRienEcrire()
5. $this->assertRefuseSansRienEcrire(fn (RegistreFiscal $registre) => $registre->enregistrerVente('facture', 0, [], $factureDUnAutreMagasin), LogicException::class, 'Le registre fiscal n\'enregistre qu\'un document déjà enregistré du magasin actif.',)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_modele_refuse_de_modifier_un_enregistrement`

- **Ligne** : 675
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `magasinActif()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->enregistrer()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertThrows(fn () => $enregistrement->forceFill(['contenu' => '{}'])->save(), DonneeFiscaleInalterableException::class)
2. $this->assertSame($contenu, DB::table('enregistrements_fiscaux')->where('id', $enregistrement->id)->value('contenu'))
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_modele_refuse_de_supprimer_un_enregistrement`

- **Ligne** : 686
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `magasinActif()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->enregistrer()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertThrows(fn () => $enregistrement->delete(), DonneeFiscaleInalterableException::class)
2. $this->assertModelExists($enregistrement)
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_base_refuse_de_modifier_un_enregistrement`

- **Ligne** : 711
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : DataProvider ; aides : `magasinActif()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->enregistrer()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => $modifier($enregistrement->id)), QueryException::class, 'enregistrements_fiscaux : table en ajout seul, modification refusée')
2. $this->assertSame($enregistrement->contenu, DB::table('enregistrements_fiscaux')->where('id', $enregistrement->id)->value('contenu'))
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_base_refuse_de_supprimer_un_enregistrement`

- **Ligne** : 736
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : DataProvider ; aides : `magasinActif()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->enregistrer()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => $supprimer($enregistrement->id)), QueryException::class, 'enregistrements_fiscaux : table en ajout seul, suppression refusée')
2. $this->assertModelExists($enregistrement)
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
