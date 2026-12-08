# `tests/Feature/Filament/FacturesApercuWidgetTest.php`

- **Sort du fichier** : adapter
- **Module** : 11 (9)
- **Objet** : Tableau de bord de l'établissement et téléchargements.
- **Tests** : 9 ; **assertions** (développées dans les aides) : 47 ; sorts : adapter 9

## `test_le_widget_additionne_le_chiffre_daffaires_de_la_periode_en_ht`

- **Ligne** : 34
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : fabriques : `Client`, `Produit` ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : `$this->travelTo(self::aParis('2026-10-14 10:00:00'))` ; comptes : `$this->actingAs($responsable)`.
- **Geste** : `Livewire::test(CreateFacture::class)` ; `->fillForm(['client_id' => $client->id])` ; `->call('recevoirLesProduitsChoisis', [['produit_id' => $produit->id, 'quantite' => 1]])` ; `->call('create')` ; `Livewire::test(ListFactures::class)` ; `->callTableAction('emettre', $facture)` ; `Livewire::test(FacturesApercu::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $widget->assertSee('Chiffre d\'affaires')
3. ->assertSeeInOrder(['Cette semaine', '200,00 € HT', '240,00 € TTC · 2 factures', 'Ce mois-ci', '200,00 € HT', 'Cette année', '200,00 € HT'])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_brouillon_ne_compte_pas_dans_le_chiffre_daffaires`

- **Ligne** : 57
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : fabriques : `Produit`, `Client` ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($responsable)`.
- **Geste** : `app(CreerFactureAction::class)` ; `->handle(self::auteur(), Client::factory()->create(), [ ['produit_id' => $produit->id, 'quantite' => 1], ])` ; `Livewire::test(FacturesApercu::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $widget->assertSee('0,00 € HT')
3. ->assertSee('0,00 € TTC · 0 facture')
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_vente_du_lundi_apres_minuit_a_paris_compte_dans_la_semaine`

- **Ligne** : 79
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : fabriques : `Produit`, `Client` ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : `$this->travelTo(self::enUtc('2026-10-11 22:30:00'))` ; comptes : `$this->actingAs($responsable)`.
- **Geste** : `app(EmettreFactureAction::class)` ; `->handle(self::auteur(), app(CreerFactureAction::class)->handle(self::auteur(), Client::factory()->create(), [ ['produit_id' => $produit->id, 'quanti…` ; `app(CreerFactureAction::class)` ; `->handle(self::auteur(), Client::factory()->create(), [ ['produit_id' => $produit->id, 'quantite' => 1], ])` ; `Livewire::test(FacturesApercu::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $widget->assertSeeInOrder(['Cette semaine', '100,00 € HT', '120,00 € TTC · 1 facture', 'Ce mois-ci'])
3. ->assertDontSee('0 facture')
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_chiffre_d_affaires_du_magasin_est_net_des_avoirs`

- **Ligne** : 104
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : aides : `ventesDuVendeurEtDuProprietaire()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($proprietaire)`.
- **Geste** : `Livewire::test(FacturesApercu::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FacturesApercuWidgetTest::ventesDuVendeurEtDuProprietaire() → TestCase::ouvrirUneSociete()
2. $widget->assertSee('Chiffre d\'affaires')
3. ->assertDontSee('Mes ventes')
4. ->assertSeeInOrder(['Ce mois-ci', '133,34 € HT', '160,00 € TTC · 2 factures, 1 avoir', 'Cette année'])
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_vendeur_ne_lit_que_ses_ventes`

- **Ligne** : 122
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : aides : `ventesDuVendeurEtDuProprietaire()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($vendeur)`.
- **Geste** : `Livewire::test(FacturesApercu::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FacturesApercuWidgetTest::ventesDuVendeurEtDuProprietaire() → TestCase::ouvrirUneSociete()
2. $widget->assertSee('Mes ventes')
3. ->assertDontSee('Chiffre d\'affaires')
4. ->assertSeeInOrder(['Ce mois-ci', '100,00 € HT', '120,00 € TTC · 1 facture', 'Cette année'])
5. ->assertDontSee('avoir')
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_avoir_du_proprietaire_sur_la_vente_d_un_vendeur_reduit_les_ventes_du_vendeur`

- **Ligne** : 142
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : aides : `ventesDuVendeurEtDuProprietaire()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($proprietaire)` ; `$this->actingAs($vendeur)`.
- **Geste** : `app(EnregistrerAvoirAction::class)` ; `->handle(self::auteur(), $f1->client, [['ligne_facture_id' => $f1->lignes->sole()->id, 'quantite' => 1]], 'Retour complet')` ; `Livewire::test(FacturesApercu::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FacturesApercuWidgetTest::ventesDuVendeurEtDuProprietaire() → TestCase::ouvrirUneSociete()
2. $widgetDuVendeur->assertSeeInOrder(['Ce mois-ci', '0,00 € HT', '0,00 € TTC · 1 facture, 1 avoir', 'Cette année'])
3. $widgetDuMagasin->assertSeeInOrder(['Ce mois-ci', '33,34 € HT', '40,00 € TTC · 2 factures, 2 avoirs', 'Cette année'])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_avoir_compte_dans_la_periode_de_son_emission`

- **Ligne** : 164
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : fabriques : `User`, `Client` ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : `$this->travelTo(self::aParis('2026-10-20 10:00:00'))` ; `$this->travelTo(self::aParis('2026-11-02 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreUnTicket($this->responsableDeTest($magasin), Client::factory()->create(), 120.0, 1)` ; `app(EnregistrerAvoirAction::class)` ; `->handle(self::auteur(), $vente->client, [['ligne_facture_id' => $vente->lignes->sole()->id, 'quantite' => 1]], 'Retour')` ; `Livewire::test(FacturesApercu::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $widget->assertSeeInOrder(['Cette semaine', '-100,00 € HT', '-120,00 € TTC · 0 facture, 1 avoir', 'Ce mois-ci', '-100,00 € HT', '-120,00 € TTC · 0 facture, 1 avoir', 'Cette année', '0,00 € HT', '0,00 € TTC · 1 facture, 1 avoir',])
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_ventes_d_un_autre_magasin_ne_comptent_jamais`

- **Ligne** : 183
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : fabriques : `Client`, `User` ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : `$this->travelTo(self::aParis('2026-10-14 10:00:00'))` ; comptes : `$this->actingAs($proprietaireA)`.
- **Geste** : `$this->emettreUnTicket($this->responsableDeTest($magasinB), Client::factory()->create(), 120.0, 1)` ; `Livewire::test(FacturesApercu::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
3. $widget->assertSeeInOrder(['Cette année', '0,00 € HT', '0,00 € TTC · 0 facture'])
4. ->assertDontSee('100,00 €')
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_membre_sans_acces_aux_factures_ne_voit_pas_le_widget`

- **Ligne** : 199
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : aides : `ouvrirUneSociete()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($membre)`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertFalse(FacturesApercu::canView())
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
