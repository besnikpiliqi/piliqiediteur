# `tests/Feature/Facturation/PreuvesOperationTest.php`

- **Sort du fichier** : adapter
- **Module** : 7 (23)
- **Objet** : Devis, envois, relances, preuves d'opération et ventes hors de France.
- **Tests** : 23 ; **assertions** (développées dans les aides) : 131 ; sorts : adapter 23

## `test_un_export_avec_sa_declaration_d_export_est_complet`

- **Ligne** : 146
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : aides : `magasin()`, `venteEmise()`, `ajouter()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `DECLARATION`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ PreuvesOperationTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertSame([self::DECLARATION], $manquaitAvant)
3. $this->assertSame([], $this->manquantes($export))
4. $this->assertSame([$magasin->id, $export->id, TypePreuve::Mrn, '26FR000000123456E1', '2026-10-09', 'Bureau de douane de Lyon', $this->proprietaireDe($magasin)->id], [$preuve->magasin_id, $preuve->facture_id, $preuve->type, $preuve->reference, $preuve->date_document, $preuve->emetteur, $preuve->note_par],)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_livraison_vers_un_dom_avec_un_seul_cn23_attend_un_document_de_transport`

- **Ligne** : 163
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : aides : `magasin()`, `venteEmise()`, `ajouter()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `DOCUMENT_DE_TRANSPORT`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ PreuvesOperationTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertSame([self::DOCUMENT_DE_TRANSPORT], $this->manquantes($livraisonDom))
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_livraison_intracommunautaire_avec_un_seul_document_de_transport_attend_une_seconde_preuve`

- **Ligne** : 173
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : aides : `magasin()`, `venteEmise()`, `ajouter()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `SECOND_DOCUMENT`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ PreuvesOperationTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertSame([self::SECOND_DOCUMENT], $avecUnDocument)
3. $this->assertSame([], $this->manquantes($livraison))
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_livraison_enlevee_par_le_client_attend_son_attestation_au_10_du_mois_suivant`

- **Ligne** : 190
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : aides : `magasin()`, `venteEmise()`, `ajouter()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ PreuvesOperationTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertSame(['Attestation de réception de l\'acquéreur, attendue au plus tard le 10/11/2026'], $this->manquantes($livraison))
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_attestation_attendue_depuis_un_jour_passe_est_signalee_en_retard`

- **Ligne** : 201
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : aides : `magasin()`, `venteEmise()`, `ajouter()` ; horloge : `$this->travelTo(self::aParis('2026-11-11 08:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ PreuvesOperationTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertSame(['Attestation de réception de l\'acquéreur, attendue au plus tard le 10/11/2026 : délai dépassé'], $this->manquantes($livraison))
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_fiche_et_le_filtre_disent_la_meme_chose_des_preuves`

- **Ligne** : 238
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : préparation : DataProvider ; aides : `magasin()`, `venteEmise()`, `ajouter()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ PreuvesOperationTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertSame($complete, $manquantes === [])
3. $this->assertSame($complete ? [] : [$facture->id], $listees)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_filtre_preuves_a_fournir_ne_liste_que_les_factures_incompletes_et_l_a_faire_les_compte_sans_nombre_au_menu`

- **Ligne** : 259
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : aides : `magasin()`, `venteEmise()`, `ajouter()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(ListFactures::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ PreuvesOperationTest::magasin() → TestCase::ouvrirUneSociete()
2. $liste->assertCanSeeTableRecords([$incomplete])
3. ->assertCanNotSeeTableRecords([$complete, $enFrance])
4. ->assertTableColumnStateSet('a_faire', ['À encaisser', 'Preuve à fournir'], $incomplete)
5. $this->assertSame([1, FactureResource::getUrl('view', ['record' => $incomplete])], [$preuves?->nombre, $preuves?->url])
6. $this->assertNull(FactureResource::getNavigationBadge())
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_a_faire_ne_compte_pas_les_preuves_des_factures_qu_un_vendeur_ne_voit_pas`

- **Ligne** : 280
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : aides : `magasin()`, `venteEmise()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($vendeur)`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ PreuvesOperationTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertNull(collect(ChosesAFaireDuMagasin::pour($vendeur, $magasin)['a_faire'])->firstWhere('cle', 'preuves'))
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_vente_entierement_corrigee_par_un_avoir_ne_demande_plus_de_preuve`

- **Ligne** : 294
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : aides : `magasin()`, `venteEmise()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(EnregistrerAvoirAction::class)` ; `->handle(self::auteur(), $export->client, [['ligne_facture_id' => $export->lignes->sole()->id, 'quantite' => 10]], 'Commande annulée avant l\'expédit…` ; `Livewire::test(ViewFacture::class, ['record' => $export->getRouteKey()])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ PreuvesOperationTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertSame([], $this->manquantes($export))
3. $this->assertSame([], Facture::query()->preuvesAFournir()->pluck('id')->all())
4. ->assertSeeText('Aucune preuve à fournir : la vente est entièrement corrigée par des avoirs')
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_preuve_sur_une_vente_en_france_est_refusee`

- **Ligne** : 307
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : aides : `magasin()`, `venteEmise()`, `ajouter()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ PreuvesOperationTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => $this->ajouter($enFrance, TypePreuve::Mrn, '26FR000000123456E1'), LogicException::class, 'Une vente de nature « Vente en France » ne demande aucune preuve d\'exonération.',)
3. $this->assertSame(0, PreuveOperation::query()->count())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_type_de_preuve_que_la_nature_n_admet_pas_est_refuse`

- **Ligne** : 321
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : aides : `magasin()`, `venteEmise()`, `ajouter()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ PreuvesOperationTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => $this->ajouter($livraison, TypePreuve::Mrn, '26FR000000123456E1'), LogicException::class, 'Ce type de preuve ne concerne pas une vente de nature « Livraison intracommunautaire à un professionnel ».',)
3. $this->assertSame(0, PreuveOperation::query()->count())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_meme_preuve_ne_s_enregistre_qu_une_fois_sur_une_facture`

- **Ligne** : 339
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : aides : `magasin()`, `venteEmise()`, `ajouter()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `SECOND_DOCUMENT`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ PreuvesOperationTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => $this->ajouter($livraison, TypePreuve::TransportA, ' CMR-2026-0042 '), LogicException::class, 'La preuve « CMR-2026-0042 » est déjà enregistrée sur cette facture.',)
3. $this->assertSame(1, PreuveOperation::query()->count())
4. $this->assertSame([self::SECOND_DOCUMENT], $this->manquantes($livraison))
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_meme_document_ne_compte_qu_une_fois_quels_que_soient_son_type_et_sa_casse`

- **Ligne** : 374
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : préparation : DataProvider ; aides : `magasin()`, `venteEmise()`, `ajouter()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `SECOND_DOCUMENT`, `DOCUMENT_DE_TRANSPORT`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ PreuvesOperationTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => $this->ajouter($facture, $secondType, $memeReference), LogicException::class, "La preuve « {$reference} » est déjà enregistrée sur cette facture.",)
3. $this->assertSame(1, PreuveOperation::query()->count())
4. $this->assertSame([$manquante], $this->manquantes($facture))
5. $this->assertSame([$facture->id], Facture::query()->preuvesAFournir()->pluck('id')->all())
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_preuve_ne_s_enregistre_pas_sur_un_brouillon`

- **Ligne** : 391
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : fabriques : `Client`, `Produit` ; aides : `magasin()`, `responsableDeTest()`, `ajouter()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerFactureAction::class)` ; `->handle($this->responsableDeTest($magasin), Client::factory()->create(), [['produit_id' => Produit::factory()->create(['prix_vente_ttc' => '12.00', …`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ PreuvesOperationTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => $this->ajouter($brouillon, TypePreuve::Cn23, 'CN23-0001'), LogicException::class, 'Une preuve s\'enregistre sur une facture émise : émettez d\'abord ce brouillon.',)
3. $this->assertSame(0, PreuveOperation::query()->count())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_preuve_datee_du_futur_ou_sans_reference_est_refusee`

- **Ligne** : 407
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : aides : `magasin()`, `venteEmise()`, `ajouter()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ PreuvesOperationTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => $this->ajouter($export, TypePreuve::Mrn, '26FR000000123456E1', '2026-10-10'), InvalidArgumentException::class, 'La date du document ne peut pas être dans le futur.')
3. $this->assertThrows(fn () => $this->ajouter($export, TypePreuve::Mrn, ' '), InvalidArgumentException::class, 'Indiquez la référence de la preuve, en 100 caractères au plus.')
4. $this->assertSame(0, PreuveOperation::query()->count())
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_magasin_suspendu_enregistre_encore_une_preuve`

- **Ligne** : 423
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : aides : `magasin()`, `venteEmise()`, `ajouter()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `->set($magasin->fresh())`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ PreuvesOperationTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertSame(['26FR000000123456E1'], PreuveOperation::query()->pluck('reference')->all())
3. $this->assertSame($export->id, $preuve->facture_id)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_preuve_notee_apres_la_cession_du_magasin_justifie_encore_l_export`

- **Ligne** : 442
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : aides : `magasin()`, `venteEmise()`, `proprietaireDe()`, `ajouter()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(FermerMagasinAction::class)` ; `->handle($this->proprietaireDe($magasin), $magasin->fresh() ?? $magasin, MotifFermeture::Cession, 'password', $magasin->nom)` ; `app(TenantContext::class)` ; `->set($cede)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ PreuvesOperationTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertSame([MotifFermeture::Cession, []], [$cede->motif_fermeture, $this->manquantes($export)])
3. $this->assertFalse($cede->peutVendre())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_preuve_ne_se_modifie_ni_ne_se_supprime_par_le_modele`

- **Ligne** : 456
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : aides : `magasin()`, `ajouter()`, `venteEmise()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ PreuvesOperationTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => $preuve->forceFill(['reference' => '26FR999999999999E9'])->save(), DonneeFiscaleInalterableException::class, 'Une preuve d\'exonération enregistrée ne se modifie ni ne se supprime. Modification refusée : reference.',)
3. $this->assertThrows(fn () => $preuve->delete(), DonneeFiscaleInalterableException::class, 'Une preuve d\'exonération enregistrée ne se modifie ni ne se supprime. Suppression refusée.',)
4. $this->assertSame('26FR000000123456E1', $preuve->fresh()->reference)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_base_refuse_de_modifier_ou_de_supprimer_une_preuve`

- **Ligne** : 475
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : aides : `magasin()`, `ajouter()`, `venteEmise()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `DB::table('preuves_operation')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ PreuvesOperationTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('preuves_operation')->where('id', $id)->update(['reference' => 'X'])), QueryException::class, 'preuves_operation : table en ajout seul, modification refusée')
3. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('preuves_operation')->where('id', $id)->delete()), QueryException::class, 'preuves_operation : table en ajout seul, suppression refusée')
4. $this->assertSame(1, DB::table('preuves_operation')->where('id', $id)->where('reference', '26FR000000123456E1')->count())
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_enregistrer_une_preuve_ne_verrouille_aucune_preuve`

- **Ligne** : 495
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : aides : `magasin()`, `venteEmise()`, `ajouter()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ PreuvesOperationTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertSame(['users for no key update', 'factures for update', 'users for no key update', 'factures for update'], array_map(fn (string $sql): string => preg_replace('/^select \* from "(\w+)" .* (for (?:share|no key update|update))$/s', '$1 $2', $sql), $verrous),)
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_ajouter_une_preuve_depuis_la_fiche_l_enregistre_et_l_affiche`

- **Ligne** : 519
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : aides : `magasin()`, `venteEmise()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `DECLARATION`, `DOCUMENT_DE_TRANSPORT`.
- **Geste** : `Livewire::test(ViewFacture::class, ['record' => $livraison->getRouteKey()])` ; `->callAction('ajouter_preuve', ['type' => TypePreuve::Cn23->value, 'reference' => 'CN23-0001', 'date_document' => '2026-10-09', 'emetteur' => 'La Pos…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (11) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ PreuvesOperationTest::magasin() → TestCase::ouvrirUneSociete()
2. ->assertSeeText('À fournir : '.self::DECLARATION)
3. ->assertHasNoActionErrors()
4. ->assertNotified('Preuve enregistrée.')
5. ->assertSeeText('CN23-0001')
6. ->assertSeeText('La Poste')
7. ->assertSeeText('À fournir : '.self::DOCUMENT_DE_TRANSPORT)
8. ->assertDontSeeText('À fournir : '.self::DECLARATION)
9. $this->assertSame(TypePreuve::Cn23, PreuveOperation::query()->sole()->type)
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_type_de_preuve_hors_de_la_liste_est_une_erreur_du_formulaire`

- **Ligne** : 554
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : préparation : DataProvider ; aides : `magasin()`, `venteEmise()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(ViewFacture::class, ['record' => $livraison->getRouteKey()])` ; `->callAction('ajouter_preuve', ['type' => $type, 'reference' => 'CMR-2026-0042'])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ PreuvesOperationTest::magasin() → TestCase::ouvrirUneSociete()
2. ->assertHasActionErrors(['type' => 'in'])
3. $this->assertSame(0, PreuveOperation::query()->count())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_bouton_ajouter_une_preuve_est_reserve_a_qui_est_autorise_a_noter_les_preuves_d_une_vente_exoneree`

- **Ligne** : 574
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : aides : `magasin()`, `venteEmise()`, `collaborateurDuCabinetLie()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($this->membre($magasin, RoleMagasin::Vendeur, self::casesDeLAncienComptable()))` ; `$this->actingAs($collaborateur)`.
- **Geste** : `Livewire::test(ViewFacture::class, ['record' => $export->getRouteKey()])` ; `Livewire::test(ViewFacture::class, ['record' => $enFrance->getRouteKey()])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ PreuvesOperationTest::magasin() → TestCase::ouvrirUneSociete()
2. ->assertActionVisible('ajouter_preuve')
3. ->assertActionHidden('ajouter_preuve')
4. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet()
5. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
6. ->assertActionHidden('ajouter_preuve')
7. ->assertActionHidden('ajouter_preuve')
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
