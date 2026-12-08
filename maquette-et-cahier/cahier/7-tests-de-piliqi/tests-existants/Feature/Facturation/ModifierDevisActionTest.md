# `tests/Feature/Facturation/ModifierDevisActionTest.php`

- **Sort du fichier** : adapter
- **Module** : 7 (8)
- **Objet** : Devis, envois, relances, preuves d'opération et ventes hors de France.
- **Tests** : 8 ; **assertions** (développées dans les aides) : 37 ; sorts : adapter 8

## `test_des_conditions_de_paiement_de_plus_de_500_caracteres_sont_refusees_a_la_creation_comme_a_la_modification`

- **Ligne** : 40
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerDevisAction::class)` ; `->handle(self::auteur(), $client, $lignes, ['conditions_paiement' => str_repeat('a', 500)])` ; `->handle(self::auteur(), $client, $lignes, ['conditions_paiement' => str_repeat('a', 501)])` ; `app(ModifierDevisAction::class)` ; `->handle(self::auteur(), $devis, $client, $lignes, ['conditions_paiement' => str_repeat('a', 501)])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertThrows(fn () => app(CreerDevisAction::class)->handle(self::auteur(), $client, $lignes, ['conditions_paiement' => str_repeat('a', 501)]), InvalidArgumentException::class, $refus)
2. $this->assertThrows(fn () => app(ModifierDevisAction::class)->handle(self::auteur(), $devis, $client, $lignes, ['conditions_paiement' => str_repeat('a', 501)]), InvalidArgumentException::class, $refus)
3. $this->assertSame([str_repeat('a', 500)], Devis::query()->pluck('conditions_paiement')->all())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_devis_brouillon_est_modifiable`

- **Ligne** : 53
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerDevisAction::class)` ; `->handle(self::auteur(), $client, [ ['produit_id' => $produit->id, 'quantite' => 1], ])` ; `app(ModifierDevisAction::class)` ; `->handle(self::auteur(), $devis, $autreClient, [ ['produit_id' => $produit->id, 'quantite' => 3], ])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertSame($autreClient->id, $devis->client_id)
2. $this->assertSame('150.00', $devis->total_ht)
3. $this->assertSame(1, $devis->lignes()->count())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_devis_envoye_modifie_repasse_en_brouillon_et_repart_sous_son_numero`

- **Ligne** : 79
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client`, `Produit` ; horloge : `$this->travelTo(self::aParis('2026-10-05 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-07 15:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->envoyerUnDevis($client, $produit)` ; `app(ModifierDevisAction::class)` ; `->handle(self::auteur(), $devis, $client, [['produit_id' => $produit->id, 'quantite' => 2]])` ; `app(EmettreDevisAction::class)` ; `->handle(self::auteur(), $modifie)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertSame(['DEV-MABOUT-2026-000003', StatutDevis::Brouillon, self::aParis('2026-10-05 10:00')->getTimestamp()], [$modifie->numero, $modifie->statut, $modifie->date_emission->getTimestamp()])
2. $this->assertSame(['100.00', '20.00', '120.00'], [$modifie->total_ht, $modifie->total_tva, $modifie->total_ttc])
3. $this->assertSame(['DEV-MABOUT-2026-000003', StatutDevis::Envoye, self::aParis('2026-10-07 15:00')->getTimestamp()], [$renvoye->numero, $renvoye->statut, $renvoye->date_emission->getTimestamp()])
4. $this->assertSame('DEV-MABOUT-2026-000004', $suivant->numero)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_devis_accepte_modifie_repasse_en_brouillon_et_perd_son_acceptation`

- **Ligne** : 107
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(AccepterDevisAction::class)` ; `->handle(self::auteur(), $this->envoyerUnDevis($client, $produit))` ; `$this->envoyerUnDevis($client, $produit)` ; `app(ModifierDevisAction::class)` ; `->handle(self::auteur(), $devis, $client, [['produit_id' => $produit->id, 'quantite' => 2]])` ; `app(CreerFactureDepuisDevisAction::class)` ; `->handle(self::auteur(), $modifie)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertSame([StatutDevis::Brouillon, $devis->numero, '120.00', null], [$modifie->statut, $modifie->numero, $modifie->total_ttc, $modifie->accepte_le])
2. $this->assertThrows(fn () => app(CreerFactureDepuisDevisAction::class)->handle(self::auteur(), $modifie), LogicException::class, 'Seul un devis accepté se transforme en facture : ce devis est « Brouillon ».',)
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_devis_refuse_n_est_plus_modifiable`

- **Ligne** : 127
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(RefuserDevisAction::class)` ; `->handle(self::auteur(), $this->envoyerUnDevis($client, $produit))` ; `$this->envoyerUnDevis($client, $produit)` ; `app(ModifierDevisAction::class)` ; `->handle(self::auteur(), $devis, $client, [['produit_id' => $produit->id, 'quantite' => 4]])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertThrows(fn () => app(ModifierDevisAction::class)->handle(self::auteur(), $devis, $client, [['produit_id' => $produit->id, 'quantite' => 4]]), LogicException::class, 'Ce devis ne peut plus être modifié : un devis refusé reste tel quel, établissez-en un nouveau.',)
2. $this->assertSame([StatutDevis::Refuse, '60.00', 1], [$devis->statut, $devis->total_ttc, $devis->lignes->sole()->quantite])
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_devis_expire_n_est_plus_modifiable`

- **Ligne** : 143
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client`, `Produit` ; horloge : `$this->travelTo(self::aParis('2026-10-05 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-09 00:30:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->envoyerUnDevis($client, $produit, '2026-10-08')` ; `$this->artisan(ExpirerDevis::class)` ; `app(TenantContext::class)` ; `->set($devis->magasin)` ; `app(ModifierDevisAction::class)` ; `->handle(self::auteur(), $devis, $client, [['produit_id' => $produit->id, 'quantite' => 4]], ['date_validite' => '2026-11-30'])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. ->assertSuccessful()
2. $this->assertThrows(fn () => app(ModifierDevisAction::class)->handle(self::auteur(), $devis, $client, [['produit_id' => $produit->id, 'quantite' => 4]], ['date_validite' => '2026-11-30']), LogicException::class, 'Ce devis ne peut plus être modifié : un devis expiré reste tel quel, établissez-en un nouveau.',)
3. $this->assertSame([StatutDevis::Expire, '2026-10-08', '60.00'], [$devis->statut, $devis->date_validite, $devis->total_ttc])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_devis_envoye_a_la_validite_depassee_n_est_plus_modifiable_avant_meme_son_expiration`

- **Ligne** : 167
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client`, `Produit` ; horloge : `$this->travelTo(self::aParis('2026-10-05 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-09 00:10:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->envoyerUnDevis($client, $produit, '2026-10-08')` ; `app(ModifierDevisAction::class)` ; `->handle(self::auteur(), $devis, $client, [['produit_id' => $produit->id, 'quantite' => 4]], ['date_validite' => '2026-11-30'])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertThrows(fn () => app(ModifierDevisAction::class)->handle(self::auteur(), $devis, $client, [['produit_id' => $produit->id, 'quantite' => 4]], ['date_validite' => '2026-11-30']), LogicException::class, 'Ce devis ne peut plus être modifié : un devis expiré reste tel quel, établissez-en un nouveau.',)
2. $this->assertSame([StatutDevis::Envoye, '2026-10-08', '60.00'], [$devis->statut, $devis->date_validite, $devis->total_ttc])
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_devis_deja_converti_en_facture_nest_plus_modifiable`

- **Ligne** : 189
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(AccepterDevisAction::class)` ; `->handle(self::auteur(), $this->envoyerUnDevis($client, $produit))` ; `$this->envoyerUnDevis($client, $produit)` ; `app(CreerFactureDepuisDevisAction::class)` ; `->handle(self::auteur(), $devis)` ; `app(ModifierDevisAction::class)` ; `->handle(self::auteur(), $devis, $client, [['produit_id' => $produit->id, 'quantite' => 9]])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertThrows(fn () => app(ModifierDevisAction::class)->handle(self::auteur(), $devis, $client, [['produit_id' => $produit->id, 'quantite' => 9]]), LogicException::class, 'Ce devis ne peut plus être modifié : il a déjà été transformé en facture.',)
2. $this->assertSame([StatutDevis::Converti, '60.00'], [$devis->statut, $devis->total_ttc])
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
