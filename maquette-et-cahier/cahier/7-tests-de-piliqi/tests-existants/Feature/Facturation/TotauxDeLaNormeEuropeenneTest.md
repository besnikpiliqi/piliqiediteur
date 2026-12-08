# `tests/Feature/Facturation/TotauxDeLaNormeEuropeenneTest.php`

- **Sort du fichier** : adapter
- **Module** : 9 (6)
- **Objet** : Facture électronique et e-reporting.
- **Tests** : 6 ; **assertions** (développées dans les aides) : 65 ; sorts : adapter 6

## `test_une_facture_a_un_professionnel_tient_les_totaux_de_la_norme`

- **Ligne** : 78
- **Sort** : adapter
- **Module** : 9
- **Clé** : à reprendre par le module 9
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Produit`, `Client (professionnel)` ; horloge : `$this->travelTo(self::aParis('2026-11-10 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettre(Client::factory()->professionnel()->create())`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (9) :

~~~~~
1. $this->assertCount($nombreDeTaux, $ventilation) ⟵ TotauxDeLaNormeEuropeenneTest::assertTotauxDeLaNorme()
2. $this->assertSame($centimes($document->total_ht), $document->lignes->sum(fn (LigneFacture|LigneAvoir|LigneDevis $ligne): int => $centimes($ligne->montant_ht)), "{$nom} : BR-CO-10, HT différent de la somme de ses lignes.") ⟵ TotauxDeLaNormeEuropeenneTest::assertTotauxDeLaNorme()
3. $this->assertSame($centimes($document->total_tva), array_sum(array_map(fn (array $taux): int => $centimes($taux['montant_tva']), $ventilation)), "{$nom} : BR-CO-14, TVA différente de la somme de ses taux.") ⟵ TotauxDeLaNormeEuropeenneTest::assertTotauxDeLaNorme()
4. $this->assertSame($centimes($document->total_ht) + $centimes($document->total_tva), $centimes($document->total_ttc), "{$nom} : BR-CO-15, TTC différent de HT + TVA.") ⟵ TotauxDeLaNormeEuropeenneTest::assertTotauxDeLaNorme()
5. $this->assertLessThanOrEqual(1, abs($centimes($taux['montant_tva']) - $tvaDeLaBase), "{$nom} : BR-CO-17, la TVA à {$taux['taux_tva']} % s'écarte de plus d'un centime de sa base x taux.") ⟵ TotauxDeLaNormeEuropeenneTest::assertTotauxDeLaNorme()
6. $this->assertSame($ecartDeLaTvaDUnTaux, abs($centimes($taux['montant_tva']) - $tvaDeLaBase), "{$nom} : BR-CO-17, écart de la TVA à {$taux['taux_tva']} % et de sa base x taux.") ⟵ TotauxDeLaNormeEuropeenneTest::assertTotauxDeLaNorme()
7. $this->assertTotauxDeLaNorme($this->emettre(Client::factory()->professionnel()->create()), 3)
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_ticket_a_un_particulier_tient_les_totaux_de_la_norme`

- **Ligne** : 83
- **Sort** : adapter
- **Module** : 9
- **Clé** : à reprendre par le module 9
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Produit`, `Client` ; horloge : `$this->travelTo(self::aParis('2026-11-10 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettre(Client::factory()->create())`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (9) :

~~~~~
1. $this->assertCount($nombreDeTaux, $ventilation) ⟵ TotauxDeLaNormeEuropeenneTest::assertTotauxDeLaNorme()
2. $this->assertSame($centimes($document->total_ht), $document->lignes->sum(fn (LigneFacture|LigneAvoir|LigneDevis $ligne): int => $centimes($ligne->montant_ht)), "{$nom} : BR-CO-10, HT différent de la somme de ses lignes.") ⟵ TotauxDeLaNormeEuropeenneTest::assertTotauxDeLaNorme()
3. $this->assertSame($centimes($document->total_tva), array_sum(array_map(fn (array $taux): int => $centimes($taux['montant_tva']), $ventilation)), "{$nom} : BR-CO-14, TVA différente de la somme de ses taux.") ⟵ TotauxDeLaNormeEuropeenneTest::assertTotauxDeLaNorme()
4. $this->assertSame($centimes($document->total_ht) + $centimes($document->total_tva), $centimes($document->total_ttc), "{$nom} : BR-CO-15, TTC différent de HT + TVA.") ⟵ TotauxDeLaNormeEuropeenneTest::assertTotauxDeLaNorme()
5. $this->assertLessThanOrEqual(1, abs($centimes($taux['montant_tva']) - $tvaDeLaBase), "{$nom} : BR-CO-17, la TVA à {$taux['taux_tva']} % s'écarte de plus d'un centime de sa base x taux.") ⟵ TotauxDeLaNormeEuropeenneTest::assertTotauxDeLaNorme()
6. $this->assertSame($ecartDeLaTvaDUnTaux, abs($centimes($taux['montant_tva']) - $tvaDeLaBase), "{$nom} : BR-CO-17, écart de la TVA à {$taux['taux_tva']} % et de sa base x taux.") ⟵ TotauxDeLaNormeEuropeenneTest::assertTotauxDeLaNorme()
7. $this->assertTotauxDeLaNorme($this->emettre(Client::factory()->create()), 3)
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_devis_tient_les_totaux_de_la_norme`

- **Ligne** : 88
- **Sort** : adapter
- **Module** : 9
- **Clé** : à reprendre par le module 9
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Produit`, `Client (professionnel)` ; horloge : `$this->travelTo(self::aParis('2026-11-10 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerDevisAction::class)` ; `->handle(self::auteur(), Client::factory()->professionnel()->create(), $this->panier)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (9) :

~~~~~
1. $this->assertCount($nombreDeTaux, $ventilation) ⟵ TotauxDeLaNormeEuropeenneTest::assertTotauxDeLaNorme()
2. $this->assertSame($centimes($document->total_ht), $document->lignes->sum(fn (LigneFacture|LigneAvoir|LigneDevis $ligne): int => $centimes($ligne->montant_ht)), "{$nom} : BR-CO-10, HT différent de la somme de ses lignes.") ⟵ TotauxDeLaNormeEuropeenneTest::assertTotauxDeLaNorme()
3. $this->assertSame($centimes($document->total_tva), array_sum(array_map(fn (array $taux): int => $centimes($taux['montant_tva']), $ventilation)), "{$nom} : BR-CO-14, TVA différente de la somme de ses taux.") ⟵ TotauxDeLaNormeEuropeenneTest::assertTotauxDeLaNorme()
4. $this->assertSame($centimes($document->total_ht) + $centimes($document->total_tva), $centimes($document->total_ttc), "{$nom} : BR-CO-15, TTC différent de HT + TVA.") ⟵ TotauxDeLaNormeEuropeenneTest::assertTotauxDeLaNorme()
5. $this->assertLessThanOrEqual(1, abs($centimes($taux['montant_tva']) - $tvaDeLaBase), "{$nom} : BR-CO-17, la TVA à {$taux['taux_tva']} % s'écarte de plus d'un centime de sa base x taux.") ⟵ TotauxDeLaNormeEuropeenneTest::assertTotauxDeLaNorme()
6. $this->assertSame($ecartDeLaTvaDUnTaux, abs($centimes($taux['montant_tva']) - $tvaDeLaBase), "{$nom} : BR-CO-17, écart de la TVA à {$taux['taux_tva']} % et de sa base x taux.") ⟵ TotauxDeLaNormeEuropeenneTest::assertTotauxDeLaNorme()
7. $this->assertTotauxDeLaNorme(app(CreerDevisAction::class)->handle(self::auteur(), Client::factory()->professionnel()->create(), $this->panier), 3)
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_vente_sans_tva_francaise_tient_les_totaux_de_la_norme`

- **Ligne** : 98
- **Sort** : adapter
- **Module** : 9
- **Clé** : à reprendre par le module 9
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Produit`, `Client` ; horloge : `$this->travelTo(self::aParis('2026-11-10 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettre(Client::factory()->create(), [ 'nature_operation' => NatureOperation::ExportHorsUe, 'livraison_adresse' => '1 Main Street', 'livraison…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (10) :

~~~~~
1. $this->assertSame(['0.00'], array_column($export->ventilation_tva, 'montant_tva'))
2. $this->assertCount($nombreDeTaux, $ventilation) ⟵ TotauxDeLaNormeEuropeenneTest::assertTotauxDeLaNorme()
3. $this->assertSame($centimes($document->total_ht), $document->lignes->sum(fn (LigneFacture|LigneAvoir|LigneDevis $ligne): int => $centimes($ligne->montant_ht)), "{$nom} : BR-CO-10, HT différent de la somme de ses lignes.") ⟵ TotauxDeLaNormeEuropeenneTest::assertTotauxDeLaNorme()
4. $this->assertSame($centimes($document->total_tva), array_sum(array_map(fn (array $taux): int => $centimes($taux['montant_tva']), $ventilation)), "{$nom} : BR-CO-14, TVA différente de la somme de ses taux.") ⟵ TotauxDeLaNormeEuropeenneTest::assertTotauxDeLaNorme()
5. $this->assertSame($centimes($document->total_ht) + $centimes($document->total_tva), $centimes($document->total_ttc), "{$nom} : BR-CO-15, TTC différent de HT + TVA.") ⟵ TotauxDeLaNormeEuropeenneTest::assertTotauxDeLaNorme()
6. $this->assertLessThanOrEqual(1, abs($centimes($taux['montant_tva']) - $tvaDeLaBase), "{$nom} : BR-CO-17, la TVA à {$taux['taux_tva']} % s'écarte de plus d'un centime de sa base x taux.") ⟵ TotauxDeLaNormeEuropeenneTest::assertTotauxDeLaNorme()
7. $this->assertSame($ecartDeLaTvaDUnTaux, abs($centimes($taux['montant_tva']) - $tvaDeLaBase), "{$nom} : BR-CO-17, écart de la TVA à {$taux['taux_tva']} % et de sa base x taux.") ⟵ TotauxDeLaNormeEuropeenneTest::assertTotauxDeLaNorme()
8. $this->assertTotauxDeLaNorme($export, 1)
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_avoirs_tiennent_les_totaux_de_la_norme`

- **Ligne** : 116
- **Sort** : adapter
- **Module** : 9
- **Clé** : à reprendre par le module 9
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Produit`, `Client (professionnel)` ; horloge : `$this->travelTo(self::aParis('2026-11-10 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettre($client)` ; `app(EnregistrerAvoirAction::class)` ; `->handle(self::auteur(), $client, [ ['ligne_facture_id' => $lignes[0]->getKey(), 'quantite' => 37], ['ligne_facture_id' => $lignes[3]->getKey(), 'qua…` ; `->handle(self::auteur(), $client, [ ['ligne_facture_id' => $lignes[2]->getKey(), 'quantite' => 1], ['ligne_facture_id' => $lignes[4]->getKey(), 'quan…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (16) :

~~~~~
1. $this->assertCount($nombreDeTaux, $ventilation) ⟵ TotauxDeLaNormeEuropeenneTest::assertTotauxDeLaNorme()
2. $this->assertSame($centimes($document->total_ht), $document->lignes->sum(fn (LigneFacture|LigneAvoir|LigneDevis $ligne): int => $centimes($ligne->montant_ht)), "{$nom} : BR-CO-10, HT différent de la somme de ses lignes.") ⟵ TotauxDeLaNormeEuropeenneTest::assertTotauxDeLaNorme()
3. $this->assertSame($centimes($document->total_tva), array_sum(array_map(fn (array $taux): int => $centimes($taux['montant_tva']), $ventilation)), "{$nom} : BR-CO-14, TVA différente de la somme de ses taux.") ⟵ TotauxDeLaNormeEuropeenneTest::assertTotauxDeLaNorme()
4. $this->assertSame($centimes($document->total_ht) + $centimes($document->total_tva), $centimes($document->total_ttc), "{$nom} : BR-CO-15, TTC différent de HT + TVA.") ⟵ TotauxDeLaNormeEuropeenneTest::assertTotauxDeLaNorme()
5. $this->assertLessThanOrEqual(1, abs($centimes($taux['montant_tva']) - $tvaDeLaBase), "{$nom} : BR-CO-17, la TVA à {$taux['taux_tva']} % s'écarte de plus d'un centime de sa base x taux.") ⟵ TotauxDeLaNormeEuropeenneTest::assertTotauxDeLaNorme()
6. $this->assertSame($ecartDeLaTvaDUnTaux, abs($centimes($taux['montant_tva']) - $tvaDeLaBase), "{$nom} : BR-CO-17, écart de la TVA à {$taux['taux_tva']} % et de sa base x taux.") ⟵ TotauxDeLaNormeEuropeenneTest::assertTotauxDeLaNorme()
7. $this->assertTotauxDeLaNorme($partiel, 3)
8. $this->assertCount($nombreDeTaux, $ventilation) ⟵ TotauxDeLaNormeEuropeenneTest::assertTotauxDeLaNorme()
9. $this->assertSame($centimes($document->total_ht), $document->lignes->sum(fn (LigneFacture|LigneAvoir|LigneDevis $ligne): int => $centimes($ligne->montant_ht)), "{$nom} : BR-CO-10, HT différent de la somme de ses lignes.") ⟵ TotauxDeLaNormeEuropeenneTest::assertTotauxDeLaNorme()
10. $this->assertSame($centimes($document->total_tva), array_sum(array_map(fn (array $taux): int => $centimes($taux['montant_tva']), $ventilation)), "{$nom} : BR-CO-14, TVA différente de la somme de ses taux.") ⟵ TotauxDeLaNormeEuropeenneTest::assertTotauxDeLaNorme()
11. $this->assertSame($centimes($document->total_ht) + $centimes($document->total_tva), $centimes($document->total_ttc), "{$nom} : BR-CO-15, TTC différent de HT + TVA.") ⟵ TotauxDeLaNormeEuropeenneTest::assertTotauxDeLaNorme()
12. $this->assertLessThanOrEqual(1, abs($centimes($taux['montant_tva']) - $tvaDeLaBase), "{$nom} : BR-CO-17, la TVA à {$taux['taux_tva']} % s'écarte de plus d'un centime de sa base x taux.") ⟵ TotauxDeLaNormeEuropeenneTest::assertTotauxDeLaNorme()
13. $this->assertSame($ecartDeLaTvaDUnTaux, abs($centimes($taux['montant_tva']) - $tvaDeLaBase), "{$nom} : BR-CO-17, écart de la TVA à {$taux['taux_tva']} % et de sa base x taux.") ⟵ TotauxDeLaNormeEuropeenneTest::assertTotauxDeLaNorme()
14. $this->assertTotauxDeLaNorme($complet, 3)
15. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
16. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_avoir_de_lignes_entieres_d_un_meme_taux_additionne_leurs_ecarts`

- **Ligne** : 149
- **Sort** : adapter
- **Module** : 9
- **Clé** : à reprendre par le module 9
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Produit`, `Client (professionnel)` ; horloge : `$this->travelTo(self::aParis('2026-11-10 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(EmettreFactureAction::class)` ; `->handle(self::auteur(), app(CreerFactureAction::class)->handle(self::auteur(), $client, $produits ->map(fn (Produit $produit): array => ['produit_id…` ; `app(CreerFactureAction::class)` ; `->handle(self::auteur(), $client, $produits ->map(fn (Produit $produit): array => ['produit_id' => $produit->getKey(), 'quantite' => 1]) ->all())` ; `app(EnregistrerAvoirAction::class)` ; `->handle(self::auteur(), $client, $lignes->take(3) ->map(fn (LigneFacture $ligne): array => ['ligne_facture_id' => $ligne->getKey(), 'quantite' => 1]…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (12) :

~~~~~
1. $this->assertSame(['187.50', '37.50', '225.00'], [$facture->total_ht, $facture->total_tva, $facture->total_ttc])
2. $this->assertSame([...array_fill(0, 3, ['20.84', '4.16']), ...array_fill(0, 6, ['20.83', '4.17'])], $lignes->map(fn (LigneFacture $ligne): array => [$ligne->montant_ht, $ligne->montant_tva])->all())
3. $this->assertSame(['62.52', '12.48', '75.00'], [$avoir->total_ht, $avoir->total_tva, $avoir->total_ttc])
4. $this->assertCount($nombreDeTaux, $ventilation) ⟵ TotauxDeLaNormeEuropeenneTest::assertTotauxDeLaNorme()
5. $this->assertSame($centimes($document->total_ht), $document->lignes->sum(fn (LigneFacture|LigneAvoir|LigneDevis $ligne): int => $centimes($ligne->montant_ht)), "{$nom} : BR-CO-10, HT différent de la somme de ses lignes.") ⟵ TotauxDeLaNormeEuropeenneTest::assertTotauxDeLaNorme()
6. $this->assertSame($centimes($document->total_tva), array_sum(array_map(fn (array $taux): int => $centimes($taux['montant_tva']), $ventilation)), "{$nom} : BR-CO-14, TVA différente de la somme de ses taux.") ⟵ TotauxDeLaNormeEuropeenneTest::assertTotauxDeLaNorme()
7. $this->assertSame($centimes($document->total_ht) + $centimes($document->total_tva), $centimes($document->total_ttc), "{$nom} : BR-CO-15, TTC différent de HT + TVA.") ⟵ TotauxDeLaNormeEuropeenneTest::assertTotauxDeLaNorme()
8. $this->assertLessThanOrEqual(1, abs($centimes($taux['montant_tva']) - $tvaDeLaBase), "{$nom} : BR-CO-17, la TVA à {$taux['taux_tva']} % s'écarte de plus d'un centime de sa base x taux.") ⟵ TotauxDeLaNormeEuropeenneTest::assertTotauxDeLaNorme()
9. $this->assertSame($ecartDeLaTvaDUnTaux, abs($centimes($taux['montant_tva']) - $tvaDeLaBase), "{$nom} : BR-CO-17, écart de la TVA à {$taux['taux_tva']} % et de sa base x taux.") ⟵ TotauxDeLaNormeEuropeenneTest::assertTotauxDeLaNorme()
10. $this->assertTotauxDeLaNorme($avoir, 1, ecartDeLaTvaDUnTaux: 2)
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
