# `tests/Feature/Facturation/CorrectionParAvoirTest.php`

- **Sort du fichier** : adapter
- **Module** : 6 (2)
- **Objet** : Ventes, factures, avoirs, paiements, caisse et clôtures.
- **Tests** : 2 ; **assertions** (développées dans les aides) : 16 ; sorts : adapter 2

## `test_un_avoir_total_corrige_un_ticket_impaye_sans_le_faire_disparaitre`

- **Ligne** : 40
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(EmettreFactureAction::class)` ; `->handle(self::auteur(), app(CreerFactureAction::class)->handle(self::auteur(), $client, [ ['produit_id' => $produit->id, 'quantite' => 3], ]))` ; `app(CreerFactureAction::class)` ; `->handle(self::auteur(), $client, [ ['produit_id' => $produit->id, 'quantite' => 3], ])` ; `app(EnregistrerAvoirAction::class)` ; `->handle(self::auteur(), $client, [ ['ligne_facture_id' => $ligne->id, 'quantite' => 3], ], 'Erreur de saisie')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (11) :

~~~~~
1. $this->assertSame(StatutAvoir::Emise, $avoir->fresh()->statut)
2. $this->assertSame('180.00', $avoir->fresh()->total_ttc)
3. $this->assertSame(StatutFacture::Payee, $ticketCorrige->statut)
4. $this->assertSame($ticket->numero, $ticketCorrige->numero)
5. $this->assertSame($enUtc($attendu), $obtenu === null ? null : $enUtc($obtenu), $message) ⟵ TestCase::assertMemeInstant()
6. $this->assertMemeInstant($ticket->date_emission, $ticketCorrige->date_emission)
7. $this->assertSame('180.00', $ticketCorrige->total_ttc)
8. $this->assertSame(0, $ticketCorrige->montantRestantEnCentimes())
9. $this->assertSame(10, $produit->fresh()->stock_quantite)
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_supprimer_un_brouillon_ne_touche_pas_au_stock`

- **Ligne** : 68
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerFactureAction::class)` ; `->handle(self::auteur(), $client, [ ['produit_id' => $produit->id, 'quantite' => 4], ])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertModelMissing($brouillon)
2. $this->assertSame(10, $produit->fresh()->stock_quantite)
3. $this->assertSame($mouvementsAvant, $produit->mouvementsStock()->count())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
