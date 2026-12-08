# `tests/Feature/Filament/LiensVersLesDocumentsTest.php`

- **Sort du fichier** : adapter
- **Module** : 19 (6)
- **Objet** : Écrans communs (fenêtres de sélection, liens, tableaux des fiches).
- **Tests** : 6 ; **assertions** (développées dans les aides) : 38 ; sorts : adapter 6

## `test_sur_la_fiche_de_l_avoir_chaque_document_est_un_lien_pour_qui_peut_le_voir`

- **Ligne** : 78
- **Sort** : adapter
- **Module** : 19
- **Clé** : à reprendre par le module 19
- **Données de départ** : préparation : setUp ; fabriques : `Client`, `Produit` ; aides : `ouvrirUneSociete()`, `responsable()`, `membre()` ; horloge : `$this->travelTo(self::aParis('2026-03-10 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(ViewAvoir::class, ['record' => $this->avoir->getRouteKey()])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. ->assertSee('Crédit appliqué')
3. ->assertSee('Documents crédités')
4. ->assertSee(FactureResource::getUrl('view', ['record' => $this->ticketDuResponsable]))
5. ->assertSee(FactureResource::getUrl('view', ['record' => $this->ticketDuVendeur]))
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_vendeur_ne_recoit_pas_de_lien_vers_un_document_qu_il_ne_voit_pas`

- **Ligne** : 94
- **Sort** : adapter
- **Module** : 19
- **Clé** : à reprendre par le module 19
- **Données de départ** : préparation : setUp ; fabriques : `Client`, `Produit` ; aides : `ouvrirUneSociete()`, `responsable()`, `membre()` ; horloge : `$this->travelTo(self::aParis('2026-03-10 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(ViewAvoir::class, ['record' => $this->avoir->getRouteKey()])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. ->assertSee($this->ticketDuResponsable->numero)
3. ->assertDontSee(FactureResource::getUrl('view', ['record' => $this->ticketDuResponsable]))
4. ->assertSee(FactureResource::getUrl('view', ['record' => $this->ticketDuVendeur]))
5. ->assertSeeText('Ticket '.$this->ticketDuVendeur->numero)
6. $this->assertStringNotContainsString('Facture</', $fiche->html())
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_sur_la_fiche_du_ticket_l_avoir_est_un_lien_pour_qui_voit_les_avoirs`

- **Ligne** : 112
- **Sort** : adapter
- **Module** : 19
- **Clé** : à reprendre par le module 19
- **Données de départ** : préparation : setUp ; fabriques : `Client`, `Produit` ; aides : `ouvrirUneSociete()`, `responsable()`, `membre()` ; horloge : `$this->travelTo(self::aParis('2026-03-10 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(ViewFacture::class, ['record' => $this->ticketDuResponsable->getRouteKey()])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. ->assertSee(AvoirResource::getUrl('view', ['record' => $this->avoir]))
3. ->assertSee($this->avoir->numero)
4. ->assertDontSee(AvoirResource::getUrl('view', ['record' => $this->avoir]))
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_fiche_d_un_document_est_titree_selon_ce_qu_il_est`

- **Ligne** : 131
- **Sort** : adapter
- **Module** : 19
- **Clé** : à reprendre par le module 19
- **Données de départ** : préparation : setUp ; fabriques : `Client`, `Produit`, `Client (professionnel)` ; aides : `ouvrirUneSociete()`, `responsable()`, `membre()` ; horloge : `$this->travelTo(self::aParis('2026-03-10 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `app(EmettreFactureAction::class)` ; `->handle($this->responsable, app(CreerFactureAction::class)->handle($this->responsable, $hotel, $lignes))` ; `app(CreerFactureAction::class)` ; `->handle($this->responsable, $hotel, $lignes)` ; `Livewire::test(ViewFacture::class, ['record' => $document->getRouteKey()])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertSame(['Ticket '.$this->ticketDuResponsable->numero, 'Facture '.$facture->numero, 'Facture (brouillon)'], $titres)
3. $this->assertStringStartsWith('FAC-', (string) $facture->numero)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_liste_des_avoirs_titre_ce_qu_ils_creditent_documents_credites`

- **Ligne** : 158
- **Sort** : adapter
- **Module** : 19
- **Clé** : à reprendre par le module 19
- **Données de départ** : préparation : setUp ; fabriques : `Client`, `Produit` ; aides : `ouvrirUneSociete()`, `responsable()`, `membre()` ; horloge : `$this->travelTo(self::aParis('2026-03-10 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(ListAvoirs::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. ->assertCanSeeTableRecords([$this->avoir])
3. ->assertSee('Documents crédités')
4. ->assertDontSee('Factures créditées')
5. ->assertSee($this->ticketDuVendeur->numero)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_liste_des_paiements_donne_chaque_document_regle_en_lien`

- **Ligne** : 173
- **Sort** : adapter
- **Module** : 19
- **Clé** : à reprendre par le module 19
- **Données de départ** : préparation : setUp ; fabriques : `Client`, `Produit` ; aides : `ouvrirUneSociete()`, `responsable()`, `membre()` ; horloge : `$this->travelTo(self::aParis('2026-03-10 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(ListPaiements::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. ->assertSee('Documents réglés')
3. ->assertSee(FactureResource::getUrl('view', ['record' => $this->ticketDuVendeur]))
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
