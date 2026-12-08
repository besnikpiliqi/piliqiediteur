# `tests/Feature/Facturation/DateDeLOperationTest.php`

- **Sort du fichier** : adapter
- **Module** : 6 (7)
- **Objet** : Ventes, factures, avoirs, paiements, caisse et clôtures.
- **Tests** : 7 ; **assertions** (développées dans les aides) : 48 ; sorts : adapter 7

## `test_une_facture_note_un_jour_ou_une_periode`

- **Ligne** : 102
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : DataProvider ; aides : `magasin()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertInstanceOf(FauxRepertoireSirene::class, $repertoire) ⟵ DateDeLOperationTest::magasin() → TestCase::ouvrirUneSocieteSituee() → TestCase::repertoireSireneFactice()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ DateDeLOperationTest::magasin() → TestCase::ouvrirUneSocieteSituee() → TestCase::ouvrirUneSociete()
3. $this->assertSame($notee, [$facture->date_operation_debut, $facture->date_operation_fin])
4. $this->assertSame($imprimee, $facture->dateDeLOperation())
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_date_de_l_operation_incoherente_est_refusee_a_l_enregistrement`

- **Ligne** : 135
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : DataProvider ; aides : `magasin()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertInstanceOf(FauxRepertoireSirene::class, $repertoire) ⟵ DateDeLOperationTest::magasin() → TestCase::ouvrirUneSocieteSituee() → TestCase::repertoireSireneFactice()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ DateDeLOperationTest::magasin() → TestCase::ouvrirUneSocieteSituee() → TestCase::ouvrirUneSociete()
3. $this->fail('La date de l\'opération aurait dû être refusée.')
4. $this->assertSame($refus, $refuse->getMessage())
5. $this->assertSame(0, Facture::query()->count())
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_modifier_un_brouillon_sans_sa_date_la_garde_et_la_changer_la_remplace`

- **Ligne** : 150
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `magasin()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ModifierFactureAction::class)` ; `->handle(self::auteur(), $brouillon, $brouillon->client, $lignes, ['notes' => 'Deux articles'])` ; `->handle(self::auteur(), $garde, $garde->client, $lignes, ['date_operation_debut' => null, 'date_operation_fin' => '2026-10-08'])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertInstanceOf(FauxRepertoireSirene::class, $repertoire) ⟵ DateDeLOperationTest::magasin() → TestCase::ouvrirUneSocieteSituee() → TestCase::repertoireSireneFactice()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ DateDeLOperationTest::magasin() → TestCase::ouvrirUneSocieteSituee() → TestCase::ouvrirUneSociete()
3. $this->assertSame(['2026-10-05', '2026-10-07'], [$garde->date_operation_debut, $garde->date_operation_fin])
4. $this->assertSame([null, '2026-10-08'], [$remplacee->date_operation_debut, $remplacee->date_operation_fin])
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_base_refuse_une_periode_dont_le_premier_jour_ne_precede_pas_le_dernier`

- **Ligne** : 182
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : DataProvider ; aides : `magasin()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerDevisAction::class)` ; `->handle(self::auteur(), $facture->client, [['produit_id' => $facture->lignes->sole()->produit_id, 'quantite' => 1]], ['date_validite' => '2026-11-09…` ; `DB::transaction(fn (): bool => $document->forceFill(['date_operation_debut' => $debut, 'date_operation_fin' => $fin])->save())`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertInstanceOf(FauxRepertoireSirene::class, $repertoire) ⟵ DateDeLOperationTest::magasin() → TestCase::ouvrirUneSocieteSituee() → TestCase::repertoireSireneFactice()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ DateDeLOperationTest::magasin() → TestCase::ouvrirUneSocieteSituee() → TestCase::ouvrirUneSociete()
3. $this->fail("La base aurait dû refuser la période ({$contrainte}).")
4. $this->assertStringContainsString($contrainte, $refus->getMessage())
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_facture_imprime_sa_date_seulement_quand_elle_n_est_pas_le_jour_de_son_emission`

- **Ligne** : 205
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `magasin()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettre($brouillon)` ; `app(FacturePdfGenerator::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (10) :

~~~~~
1. $this->assertInstanceOf(FauxRepertoireSirene::class, $repertoire) ⟵ DateDeLOperationTest::magasin() → TestCase::ouvrirUneSocieteSituee() → TestCase::repertoireSireneFactice()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ DateDeLOperationTest::magasin() → TestCase::ouvrirUneSocieteSituee() → TestCase::ouvrirUneSociete()
3. $this->assertContains('Date de la livraison ou de la prestation : 08/10/2026', $this->mentions($veille))
4. $this->assertContains('Date de la livraison ou de la prestation : du 01/10/2026 au 31/10/2026', $this->mentions($periode))
5. $this->assertSame([], array_values(array_filter($pied, fn (string $ligne): bool => Str::startsWith($ligne, 'Date de la livraison'))))
6. $this->assertStringNotContainsString('Date de la livraison', $html)
7. $this->assertContains($attendue, $pied)
8. $this->assertStringContainsString(e($attendue), $html)
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_jour_de_l_emission_est_celui_du_calendrier_du_magasin`

- **Ligne** : 243
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `magasin()` ; horloge : `$this->travelTo(self::aLHeureDe(Territoire::Martinique, '2026-11-16 20:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettre($this->brouillon(['date_operation_fin' => '2026-11-16']))` ; `$this->emettre($this->brouillon(['date_operation_fin' => '2026-11-17']))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertInstanceOf(FauxRepertoireSirene::class, $repertoire) ⟵ DateDeLOperationTest::magasin() → TestCase::ouvrirUneSocieteSituee() → TestCase::repertoireSireneFactice()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ DateDeLOperationTest::magasin() → TestCase::ouvrirUneSocieteSituee() → TestCase::ouvrirUneSociete()
3. $this->assertNotContains('Date de la livraison ou de la prestation : 16/11/2026', $this->mentions($duJour))
4. $this->assertContains('Date de la livraison ou de la prestation : 17/11/2026', $this->mentions($duLendemain))
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_devis_imprime_la_date_prevue_et_la_facture_tiree_du_devis_la_reprend`

- **Ligne** : 260
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Produit`, `Client (professionnel)` ; aides : `magasin()`, `responsableDeTest()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerDevisAction::class)` ; `->handle(self::auteur(), Client::factory()->professionnel()->create(), [['produit_id' => $produit->id, 'quantite' => 1]], [ 'date_validite' => '2026-…` ; `app(EmettreDevisAction::class)` ; `->handle(self::auteur(), $devis, (string) Str::uuid())` ; `app(DevisPdfGenerator::class)` ; `app(AccepterDevisAction::class)` ; `->handle(self::auteur(), $devis)` ; `app(CreerFactureDepuisDevisAction::class)` ….
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertInstanceOf(FauxRepertoireSirene::class, $repertoire) ⟵ DateDeLOperationTest::magasin() → TestCase::ouvrirUneSocieteSituee() → TestCase::repertoireSireneFactice()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ DateDeLOperationTest::magasin() → TestCase::ouvrirUneSocieteSituee() → TestCase::ouvrirUneSociete()
3. $this->assertContains('Date prévue de la livraison ou de la prestation : du 02/11/2026 au 06/11/2026', $this->mentions($devis))
4. $this->assertStringContainsString('Date prévue de la livraison ou de la prestation : du 02/11/2026 au 06/11/2026', app(DevisPdfGenerator::class)->html($devis->load('client', 'lignes', 'magasin')))
5. $this->assertSame(['2026-11-02', '2026-11-06'], [$facture->date_operation_debut, $facture->date_operation_fin])
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
