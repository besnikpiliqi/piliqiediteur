# `tests/Feature/Tenancy/TracabiliteDesVentesTest.php`

- **Sort du fichier** : adapter
- **Module** : 6 (9)
- **Objet** : Traçabilité de chaque vente (établissement, SIRET, compte).
- **Tests** : 9 ; **assertions** (développées dans les aides) : 67 ; sorts : adapter 9

## `test_une_vente_enregistre_le_magasin_de_l_adresse_et_son_siret_jamais_un_autre_magasin_du_vendeur`

- **Ligne** : 61
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `administrateurVendeurDesDeuxMagasins()`, `ouvrirLaCaisse()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->encaisserDepuisLaPage($vendeur, $this->villeurbanne, $this->ouvrirLaCaisse($vendeur, $this->villeurbanne))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. ->assertOk() ⟵ TracabiliteDesVentesTest::encaisserDepuisLaPage()
3. $this->assertSame($avant + 1, Facture::withoutGlobalScope(MagasinScope::class)->where('magasin_id', $magasin->id)->count()) ⟵ TracabiliteDesVentesTest::encaisserDepuisLaPage()
4. ->assertOk() ⟵ TracabiliteDesVentesTest::ouvrirLaCaisse()
5. $this->fail("Aucun composant {$nomDuComposant} dans la page.") ⟵ TracabiliteDesVentesTest::ouvrirLaCaisse() → TestCase::instantaneLivewire()
6. $this->assertSame([$this->villeurbanne->id, $this->villeurbanne->siret, $vendeur->id], [$vente->magasin_id, $this->siretEmetteurDe($vente), $vente->cree_par])
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_contenu_signe_porte_le_siret_du_magasin_et_l_operateur`

- **Ligne** : 71
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `administrateurVendeurDesDeuxMagasins()`, `ouvrirLaCaisse()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->encaisserDepuisLaPage($vendeur, $this->villeurbanne, $this->ouvrirLaCaisse($vendeur, $this->villeurbanne))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. ->assertOk() ⟵ TracabiliteDesVentesTest::encaisserDepuisLaPage()
3. $this->assertSame($avant + 1, Facture::withoutGlobalScope(MagasinScope::class)->where('magasin_id', $magasin->id)->count()) ⟵ TracabiliteDesVentesTest::encaisserDepuisLaPage()
4. ->assertOk() ⟵ TracabiliteDesVentesTest::ouvrirLaCaisse()
5. $this->fail("Aucun composant {$nomDuComposant} dans la page.") ⟵ TracabiliteDesVentesTest::ouvrirLaCaisse() → TestCase::instantaneLivewire()
6. $this->assertSame(['uuid' => $this->villeurbanne->uuid, 'siren' => $this->villeurbanne->societe->siren, 'siret' => $this->villeurbanne->siret], $contenu['magasin'])
7. $this->assertSame(['id' => $vendeur->id, 'nom' => $vendeur->name], $contenu['operateur'])
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_administrateur_vendeur_n_encaisse_dans_b_que_s_il_y_a_acces_au_moment_de_la_vente`

- **Ligne** : 83
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `administrateurVendeurDe()`, `donnerLaPortee()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `->set($this->villeurbanne)` ; `$this->vendre($vendeur, $this->villeurbanne)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => $this->vendre($vendeur, $this->villeurbanne), AuthorizationException::class, LecteurDesDroits::REFUS)
3. $this->assertSame(0, Facture::withoutGlobalScope(MagasinScope::class)->count())
4. $this->assertSame($this->villeurbanne->id, $this->vendre($vendeur, $this->villeurbanne)->magasin_id)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_retirer_le_vendeur_de_b_pendant_qu_un_onglet_est_ouvert_refuse_la_vente_suivante_dans_b`

- **Ligne** : 96
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `administrateurVendeurDesDeuxMagasins()`, `ouvrirLaCaisse()`, `donnerLaPortee()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($vendeur)`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. ->assertOk() ⟵ TracabiliteDesVentesTest::ouvrirLaCaisse()
3. $this->fail("Aucun composant {$nomDuComposant} dans la page.") ⟵ TracabiliteDesVentesTest::ouvrirLaCaisse() → TestCase::instantaneLivewire()
4. ->assertNotFound()
5. $this->assertSame(0, Facture::withoutGlobalScope(MagasinScope::class)->count())
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_deux_onglets_de_deux_magasins_n_echangent_jamais_leur_magasin`

- **Ligne** : 112
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `administrateurVendeurDesDeuxMagasins()`, `ouvrirLaCaisse()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->encaisserDepuisLaPage($vendeur, $this->lyon, $ongletDeLyon)` ; `app(TenantContext::class)` ; `app(FermerSaCaisseAction::class)` ; `->handle($vendeur, $vendeur)` ; `$this->encaisserDepuisLaPage($vendeur, $this->villeurbanne, $ongletDeVilleurbanne)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (12) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. ->assertOk() ⟵ TracabiliteDesVentesTest::ouvrirLaCaisse()
3. $this->fail("Aucun composant {$nomDuComposant} dans la page.") ⟵ TracabiliteDesVentesTest::ouvrirLaCaisse() → TestCase::instantaneLivewire()
4. ->assertOk() ⟵ TracabiliteDesVentesTest::ouvrirLaCaisse()
5. $this->fail("Aucun composant {$nomDuComposant} dans la page.") ⟵ TracabiliteDesVentesTest::ouvrirLaCaisse() → TestCase::instantaneLivewire()
6. ->assertOk() ⟵ TracabiliteDesVentesTest::encaisserDepuisLaPage()
7. $this->assertSame($avant + 1, Facture::withoutGlobalScope(MagasinScope::class)->where('magasin_id', $magasin->id)->count()) ⟵ TracabiliteDesVentesTest::encaisserDepuisLaPage()
8. ->assertOk() ⟵ TracabiliteDesVentesTest::encaisserDepuisLaPage()
9. $this->assertSame($avant + 1, Facture::withoutGlobalScope(MagasinScope::class)->where('magasin_id', $magasin->id)->count()) ⟵ TracabiliteDesVentesTest::encaisserDepuisLaPage()
10. $this->assertSame([[$this->lyon->id, $this->lyon->siret], [$this->villeurbanne->id, $this->villeurbanne->siret]], Facture::withoutGlobalScope(MagasinScope::class)->orderBy('id')->get()->map(fn (Facture $vente): array => [$vente->magasin_id, $this->siretEmetteurDe($vente)])->all(),)
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_vendeur_n_encaisse_dans_b_qu_apres_avoir_ferme_sa_caisse_de_a`

- **Ligne** : 128
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `administrateurVendeurDesDeuxMagasins()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->vendre($vendeur, $this->lyon)` ; `$this->vendre($vendeur, $this->villeurbanne)` ; `app(TenantContext::class)` ; `app(FermerSaCaisseAction::class)` ; `->handle($vendeur, $vendeur)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => $this->vendre($vendeur, $this->villeurbanne), LogicException::class, 'Fermez d\'abord votre caisse de Lyon : vous n\'encaissez que dans un magasin à la fois.')
3. $this->assertSame(0, Facture::query()->count())
4. $this->assertSame($this->villeurbanne->id, $this->vendre($vendeur, $this->villeurbanne)->magasin_id)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_administrateur_autorise_a_vendre_dans_deux_magasins_n_encaisse_que_dans_un_a_la_fois`

- **Ligne** : 147
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Client` ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `administrateurVendeurDesDeuxMagasins()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `->set($this->villeurbanne)` ; `app(EmettreFactureAction::class)` ; `->handle($responsable, app(CreerFactureAction::class)->handle($responsable, Client::factory()->create(), $this->lignes()))` ; `app(CreerFactureAction::class)` ; `->handle($responsable, Client::factory()->create(), $this->lignes())` ; `app(FermerSaCaisseAction::class)` ; `->handle($responsable, $responsable)` ….
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => $this->vendre($responsable, $this->villeurbanne), LogicException::class, $refus)
3. $this->assertThrows(fn () => app(EmettreFactureAction::class)->handle($responsable, $brouillon), LogicException::class, $refus)
4. $this->assertThrows(fn () => $this->payer($responsable, $this->vendreParLeResponsableDeTest($this->villeurbanne)), LogicException::class, $refus)
5. $this->assertThrows(fn () => app(ContrePasserPaiementAction::class)->handle($responsable, $paiement, 'Erreur de saisie'), LogicException::class, $refus)
6. $this->assertSame($this->villeurbanne->id, $this->vendre($responsable, $this->villeurbanne)->magasin_id)
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_deux_premieres_ventes_simultanees_du_meme_vendeur_dans_a_et_b_n_en_laissent_passer_qu_une`

- **Ligne** : 177
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Client` ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `administrateurVendeurDesDeuxMagasins()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `$this->vendre($vendeur, $this->lyon)` ; `->set($this->villeurbanne)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => self::vendreAuComptant($vendeur, $client, $lignes, ModePaiement::Especes), LogicException::class, 'Fermez d\'abord votre caisse de Lyon : vous n\'encaissez que dans un magasin à la fois.',)
3. $this->assertSame(0, Facture::withoutGlobalScope(MagasinScope::class)->where('magasin_id', $this->villeurbanne->id)->count())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_meme_personne_avec_deux_comptes_peut_avoir_une_caisse_ouverte_avec_chacun`

- **Ligne** : 198
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->vendre($aLyon, $this->lyon)` ; `$this->vendre($aVilleurbanne, $this->villeurbanne)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertNotSame($aLyon->identifiantDeConnexion(), $aVilleurbanne->identifiantDeConnexion())
3. $this->assertSame([[$this->lyon->id, $aLyon->id], [$this->villeurbanne->id, $aVilleurbanne->id]], [[$venteDeLyon->magasin_id, $venteDeLyon->cree_par], [$venteDeVilleurbanne->magasin_id, $venteDeVilleurbanne->cree_par]])
4. $this->assertSame([[$this->lyon->id], [$this->villeurbanne->id]], [$aLyon->magasinsAccessibles()->modelKeys(), $aVilleurbanne->magasinsAccessibles()->modelKeys()])
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
