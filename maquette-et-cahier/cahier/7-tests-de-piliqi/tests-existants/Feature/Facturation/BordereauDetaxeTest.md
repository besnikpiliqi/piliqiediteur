# `tests/Feature/Facturation/BordereauDetaxeTest.php`

- **Sort du fichier** : adapter
- **Module** : 7 (20)
- **Objet** : Devis, envois, relances, preuves d'opération et ventes hors de France.
- **Tests** : 20 ; **assertions** (développées dans les aides) : 114 ; sorts : adapter 20

## `test_un_ticket_de_100_euros_est_detaxe_avec_un_avertissement`

- **Ligne** : 126
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : aides : `magasin()`, `venteEmise()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `AVERTISSEMENT`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ BordereauDetaxeTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertSame(['100.00', '16.67'], [$ticket->total_ttc, $ticket->total_tva])
3. $this->assertSame(self::AVERTISSEMENT, $bordereau->avertissement())
4. $this->assertSame([$magasin->id, $ticket->id, '2026FR000123456', $this->proprietaireDe($magasin)->id], [$bordereau->magasin_id, $bordereau->facture_id, $bordereau->numero, $bordereau->note_par])
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_ticket_de_100_euros_01_est_detaxe_sans_avertissement`

- **Ligne** : 139
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : aides : `magasin()`, `venteEmise()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ BordereauDetaxeTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertSame(['100.01', '16.67'], [$ticket->total_ttc, $ticket->total_tva])
3. $this->assertNull($bordereau->avertissement())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_seuil_ne_compte_que_les_biens_taxes_que_le_voyageur_emporte`

- **Ligne** : 175
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : préparation : DataProvider ; aides : `magasin()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `AVERTISSEMENT`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ BordereauDetaxeTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertSame($totalTtc, $ticket->total_ttc)
3. $this->assertSame($avertissement, $bordereau->avertissement())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_noter_le_bordereau_ne_change_pas_le_ticket`

- **Ligne** : 190
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : aides : `magasin()`, `venteEmise()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ BordereauDetaxeTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertSame($avant, $ticket->fresh()->getAttributes())
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_numero_s_enregistre_sans_espaces_et_en_majuscules`

- **Ligne** : 201
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : aides : `magasin()`, `venteEmise()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ BordereauDetaxeTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertSame('2026FR000123456', $bordereau->fresh()->numero)
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_numero_qui_n_a_pas_la_forme_d_un_bordereau_est_refuse`

- **Ligne** : 211
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : aides : `magasin()`, `venteEmise()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ BordereauDetaxeTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => $this->noter($ticket, '2026 FR 0001'), InvalidArgumentException::class, 'Le n° du bordereau de détaxe compte de 4 à 30 lettres, chiffres ou tirets.')
3. $this->assertThrows(fn () => $this->noter($ticket, 'BVE'), InvalidArgumentException::class, 'Le n° du bordereau de détaxe compte de 4 à 30 lettres, chiffres ou tirets.')
4. $this->assertSame(0, BordereauDetaxe::query()->count())
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_facture_a_un_professionnel_ne_se_detaxe_pas`

- **Ligne** : 222
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : fabriques : `Client (professionnel)` ; aides : `magasin()`, `venteEmise()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ BordereauDetaxeTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => $this->noter($facture, '2026FR000123456'), LogicException::class, 'Le bordereau de détaxe se note sur un ticket de caisse émis : la détaxe rembourse un voyageur, jamais un professionnel.',)
3. $this->assertStringStartsWith('FAC-', $facture->numero)
4. $this->assertSame(0, BordereauDetaxe::query()->count())
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_ticket_vendu_en_franchise_en_base_ne_se_detaxe_pas`

- **Ligne** : 237
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : aides : `magasin()`, `venteEmise()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->reglerLaSociete($magasin, ['regime_tva' => RegimeTva::FranchiseEnBase])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ BordereauDetaxeTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => $this->noter($ticket, '2026FR000123456'), LogicException::class, 'Ce ticket a été vendu en franchise en base de TVA : sans TVA facturée, la détaxe n\'a rien à rembourser.',)
3. $this->assertSame(0, BordereauDetaxe::query()->count())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_ticket_sans_bien_taxe_a_emporter_ne_se_detaxe_pas`

- **Ligne** : 276
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : préparation : DataProvider ; aides : `magasin()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ BordereauDetaxeTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => $this->noter($ticket, '2026FR000123456'), LogicException::class, 'Ce ticket ne garde aucun bien taxé à la TVA française, ni les services ni les articles rendus ne comptant : la détaxe ne s\'y applique pas.',)
3. $this->assertSame('250.00', $ticket->total_ttc)
4. $this->assertSame(0, BordereauDetaxe::query()->count())
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_ticket_d_export_ne_se_detaxe_pas`

- **Ligne** : 295
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : aides : `magasin()`, `venteEmise()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ BordereauDetaxeTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => $this->noter($export, '2026FR000123456'), LogicException::class, 'Ce ticket, de nature « Export hors UE expédié par le magasin », ne porte aucune TVA française : la détaxe ne s\'y applique pas.',)
3. $this->assertSame(0, BordereauDetaxe::query()->count())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_brouillon_ne_se_detaxe_pas`

- **Ligne** : 309
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : fabriques : `Client`, `Produit` ; aides : `magasin()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerFactureAction::class)` ; `->handle($this->responsableDeTest($magasin), Client::factory()->create(), [['produit_id' => Produit::factory()->create(['prix_vente_ttc' => '250.00',…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ BordereauDetaxeTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => $this->noter($brouillon, '2026FR000123456'), LogicException::class, 'Le bordereau de détaxe se note sur un ticket de caisse émis : la détaxe rembourse un voyageur, jamais un professionnel.',)
3. $this->assertSame(0, BordereauDetaxe::query()->count())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_magasin_suspendu_note_encore_un_bordereau`

- **Ligne** : 328
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : aides : `magasin()`, `venteEmise()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `->set($magasin->fresh())`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ BordereauDetaxeTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertSame(['2026FR000123456'], BordereauDetaxe::query()->pluck('numero')->all())
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_ticket_d_un_magasin_de_la_martinique_se_detaxe_au_taux_du_departement`

- **Ligne** : 348
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : fabriques : `Produit` ; aides : `ouvrirUneSocieteSituee()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:15:00'))` ; comptes : `$this->actingAs($this->proprietaireDe($magasin))`.
- **Geste** : `$this->emettre([['produit_id' => $sac->id, 'quantite' => 1]])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertInstanceOf(FauxRepertoireSirene::class, $repertoire) ⟵ TestCase::ouvrirUneSocieteSituee() → TestCase::repertoireSireneFactice()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSocieteSituee() → TestCase::ouvrirUneSociete()
3. $this->assertSame(Territoire::Martinique, $magasin->territoire)
4. $this->assertSame(['8.50', '200.00', '17.00', '217.00'], [$ticket->lignes->sole()->taux_tva, $ticket->total_ht, $ticket->total_tva, $ticket->total_ttc])
5. $this->assertNull($bordereau->avertissement())
6. $this->assertSame([$ticket->id, '2026FR000123456'], [$bordereau->refresh()->facture_id, $bordereau->numero])
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_second_numero_fait_foi_et_le_premier_reste`

- **Ligne** : 370
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : aides : `magasin()`, `venteEmise()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ BordereauDetaxeTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertSame('2026FR000123456', $ticket->bordereauDetaxe()->sole()->numero)
3. $this->assertSame(['2026FR000123465', '2026FR000123456'], $ticket->bordereauxDetaxe()->pluck('numero')->all())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_noter_de_nouveau_le_numero_qui_fait_foi_est_refuse`

- **Ligne** : 382
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : aides : `magasin()`, `venteEmise()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ BordereauDetaxeTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => $this->noter($ticket, '2026fr000123456'), LogicException::class, 'Le bordereau n° 2026FR000123456 est déjà celui de ce ticket.')
3. $this->assertSame(1, BordereauDetaxe::query()->count())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_numero_s_affiche_sur_la_fiche_et_pas_sur_le_pdf_du_ticket`

- **Ligne** : 397
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : aides : `magasin()`, `venteEmise()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(ViewFacture::class, ['record' => $ticket->getRouteKey()])` ; `app(FacturePdfGenerator::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ BordereauDetaxeTest::magasin() → TestCase::ouvrirUneSociete()
2. $fiche->assertSeeText('2026FR000123456')
3. ->assertSeeText('2026FR000123465, noté le 09/10/2026 à 10:15')
4. $this->assertStringContainsString($ticket->numero, $pdf)
5. $this->assertStringNotContainsString('2026FR000123456', $pdf)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_noter_le_bordereau_depuis_la_fiche_avertit_sous_le_seuil`

- **Ligne** : 416
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : aides : `magasin()`, `venteEmise()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `AVERTISSEMENT`.
- **Geste** : `Livewire::test(ViewFacture::class, ['record' => $ticket->getRouteKey()])` ; `->callAction('noter_bordereau_detaxe', ['numero' => '2026FR000123456'])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ BordereauDetaxeTest::magasin() → TestCase::ouvrirUneSociete()
2. ->assertHasNoActionErrors()
3. ->assertNotified(Notification::make()->title('Bordereau de détaxe n° 2026FR000123456 noté.')->warning()->body(self::AVERTISSEMENT))
4. ->assertSeeText('2026FR000123456')
5. $this->assertSame('2026FR000123456', BordereauDetaxe::query()->sole()->numero)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_bouton_noter_le_bordereau_est_reserve_a_qui_est_autorise_a_noter_les_preuves_sur_un_ticket_detaxable`

- **Ligne** : 439
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : fabriques : `Client (professionnel)` ; aides : `magasin()`, `venteEmise()`, `collaborateurDuCabinetLie()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($this->membre($magasin, RoleMagasin::Vendeur, self::casesDeLAncienComptable()))` ; `$this->actingAs($collaborateur)`.
- **Geste** : `Livewire::test(ViewFacture::class, ['record' => $ticket->getRouteKey()])` ; `Livewire::test(ViewFacture::class, ['record' => $facture->getRouteKey()])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ BordereauDetaxeTest::magasin() → TestCase::ouvrirUneSociete()
2. ->assertActionVisible('noter_bordereau_detaxe')
3. ->assertActionHidden('noter_bordereau_detaxe')
4. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet()
5. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
6. ->assertActionHidden('noter_bordereau_detaxe')
7. ->assertActionHidden('noter_bordereau_detaxe')
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_noter_un_bordereau_ne_verrouille_aucun_bordereau`

- **Ligne** : 465
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : aides : `magasin()`, `venteEmise()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ BordereauDetaxeTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertSame(['users for no key update', 'factures for update', 'users for no key update', 'factures for update'], array_map(fn (string $sql): string => preg_replace('/^select \* from "(\w+)" .* (for (?:share|no key update|update))$/s', '$1 $2', $sql), $verrous),)
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_bordereau_ne_se_modifie_ni_ne_se_supprime`

- **Ligne** : 485
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : aides : `magasin()`, `venteEmise()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `DB::table('bordereaux_detaxe')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ BordereauDetaxeTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => $bordereau->forceFill(['numero' => '2026FR000999999'])->save(), DonneeFiscaleInalterableException::class, 'Un n° de bordereau de détaxe noté ne se modifie ni ne se supprime : notez le bon n°, le dernier noté fait foi. Modification refusée : numero.',)
3. $this->assertThrows(fn () => $bordereau->delete(), DonneeFiscaleInalterableException::class, 'Un n° de bordereau de détaxe noté ne se modifie ni ne se supprime : notez le bon n°, le dernier noté fait foi. Suppression refusée.',)
4. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('bordereaux_detaxe')->where('id', $bordereau->id)->update(['numero' => 'X'])), QueryException::class, 'bordereaux_detaxe : table en ajout seul, modification refusée')
5. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('bordereaux_detaxe')->where('id', $bordereau->id)->delete()), QueryException::class, 'bordereaux_detaxe : table en ajout seul, suppression refusée')
6. $this->assertSame('2026FR000123456', $bordereau->fresh()->numero)
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
