# `tests/Feature/Filament/FactureEnRetardTest.php`

- **Sort du fichier** : adapter
- **Module** : 7 (4)
- **Objet** : Écrans des devis, des envois et des relances.
- **Tests** : 4 ; **assertions** (développées dans les aides) : 32 ; sorts : adapter 4

## `test_une_facture_payee_en_entier_apres_son_echeance_n_est_plus_en_retard`

- **Ligne** : 41
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : aides : `factureDe120EurosEchueLe31Octobre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FactureEnRetardTest::factureDe120EurosEchueLe31Octobre() → FactureEnRetardTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertTrue($facture->estEchue()) ⟵ FactureEnRetardTest::factureDe120EurosEchueLe31Octobre()
3. $this->assertSame(StatutFacture::Payee, $facture->fresh()?->statut)
4. ->assertTableColumnStateSet('a_faire', null, $facture->getKey()) ⟵ FactureEnRetardTest::assertPlusEnRetard()
5. ->assertCanNotSeeTableRecords([$facture]) ⟵ FactureEnRetardTest::assertPlusEnRetard()
6. $this->assertNull($this->aEncaisser($compte, $magasin)) ⟵ FactureEnRetardTest::assertPlusEnRetard()
7. $this->assertPlusEnRetard($magasin, $responsable, $facture)
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_facture_soldee_par_un_avoir_apres_son_echeance_n_est_plus_en_retard`

- **Ligne** : 51
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : aides : `factureDe120EurosEchueLe31Octobre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(EnregistrerAvoirAction::class)` ; `->handle($responsable, $facture->client, $facture->lignes->map(fn (LigneFacture $ligne): array => [ 'ligne_facture_id' => $ligne->id, 'quantite' => $…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FactureEnRetardTest::factureDe120EurosEchueLe31Octobre() → FactureEnRetardTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertTrue($facture->estEchue()) ⟵ FactureEnRetardTest::factureDe120EurosEchueLe31Octobre()
3. $this->assertSame(StatutFacture::Payee, $facture->fresh()?->statut)
4. ->assertTableColumnStateSet('a_faire', null, $facture->getKey()) ⟵ FactureEnRetardTest::assertPlusEnRetard()
5. ->assertCanNotSeeTableRecords([$facture]) ⟵ FactureEnRetardTest::assertPlusEnRetard()
6. $this->assertNull($this->aEncaisser($compte, $magasin)) ⟵ FactureEnRetardTest::assertPlusEnRetard()
7. $this->assertPlusEnRetard($magasin, $responsable, $facture)
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_facture_payee_en_partie_apres_son_echeance_reste_en_retard`

- **Ligne** : 64
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : aides : `factureDe120EurosEchueLe31Octobre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(ListFactures::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FactureEnRetardTest::factureDe120EurosEchueLe31Octobre() → FactureEnRetardTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertTrue($facture->estEchue()) ⟵ FactureEnRetardTest::factureDe120EurosEchueLe31Octobre()
3. $this->assertSame(StatutFacture::EnRetard, $facture->fresh()?->statut)
4. ->assertTableColumnStateSet('a_faire', ['À encaisser', 'En retard'], $facture->getKey())
5. ->assertCanSeeTableRecords([$facture])
6. $this->assertSame('70,00 € restant dû, dont 1 en retard (70,00 €).', $chose?->precision)
7. $this->assertTrue($chose->lignes[0]['date_en_rouge'])
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_ticket_paye_a_la_caisse_n_est_pas_en_retard_apres_son_echeance`

- **Ligne** : 86
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : fabriques : `Produit` ; aides : `magasin()`, `responsableDeTest()` ; horloge : `$this->travelTo(self::aParis('2026-10-01 10:00:00'))` ; `$this->travelTo(self::aParis('2026-11-02 09:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(ListFactures::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FactureEnRetardTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertTrue($ticket->fresh()?->estEchue())
3. ->assertTableColumnStateSet('a_faire', null, $ticket->getKey())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
